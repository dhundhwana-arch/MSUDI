"""Forward-only versioned database migration runner for MSU DI (WS-02).

All tables use immutable RFC 9562 UUIDv7 surrogate primary keys (`TEXT` in SQLite,
native `UUID` in PostgreSQL) and follow `<schema>__<plural_table>` naming.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Migration:
    version: str
    description: str
    sql: str


MIGRATIONS: tuple[Migration, ...] = (
    Migration(
        version="V001",
        description="Core IAM (MOD-01), Tier 1 Audit (MOD-19), and Transactional Outbox (MOD-20)",
        sql="""
        CREATE TABLE IF NOT EXISTS iam__users (
            id TEXT PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            full_name TEXT NOT NULL,
            user_type TEXT NOT NULL,
            prn TEXT UNIQUE,
            employee_code TEXT UNIQUE,
            academic_faculty_id TEXT,
            department_id TEXT,
            password_hash TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'LOCKED', 'SUSPENDED', 'DEACTIVATED')),
            mfa_enabled INTEGER NOT NULL DEFAULT 0,
            mfa_secret TEXT,
            failed_login_attempts INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            deleted_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__roles (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            requires_mfa INTEGER NOT NULL DEFAULT 0,
            is_system INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__permissions (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            module_id TEXT NOT NULL,
            description TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__role_permissions (
            role_id TEXT NOT NULL REFERENCES iam__roles(id) ON DELETE CASCADE,
            permission_id TEXT NOT NULL REFERENCES iam__permissions(id) ON DELETE CASCADE,
            PRIMARY KEY (role_id, permission_id)
        );

        CREATE TABLE IF NOT EXISTS iam__user_role_assignments (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            role_id TEXT NOT NULL REFERENCES iam__roles(id) ON DELETE CASCADE,
            scope_academic_faculty_id TEXT,
            scope_department_id TEXT,
            assigned_by TEXT REFERENCES iam__users(id),
            assigned_at TEXT NOT NULL,
            revoked_at TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_iam_assignments_user
            ON iam__user_role_assignments(user_id, revoked_at);

        CREATE TABLE IF NOT EXISTS iam__sod_policy_rules (
            id TEXT PRIMARY KEY,
            role_code_a TEXT NOT NULL,
            role_code_b TEXT NOT NULL,
            reason TEXT NOT NULL,
            UNIQUE (role_code_a, role_code_b)
        );

        CREATE TABLE IF NOT EXISTS iam__sessions (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            refresh_token_hash TEXT NOT NULL UNIQUE,
            mfa_verified INTEGER NOT NULL DEFAULT 0,
            issued_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            revoked_at TEXT,
            replaced_by_session_id TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_iam_sessions_user
            ON iam__sessions(user_id, revoked_at);

        CREATE TABLE IF NOT EXISTS iam__mfa_challenges (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            expires_at TEXT NOT NULL,
            consumed_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__password_reset_tokens (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            token_hash TEXT NOT NULL UNIQUE,
            expires_at TEXT NOT NULL,
            consumed_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__delegated_access_grants (
            id TEXT PRIMARY KEY,
            grantor_user_id TEXT NOT NULL REFERENCES iam__users(id),
            grantee_user_id TEXT NOT NULL REFERENCES iam__users(id),
            permission_code TEXT NOT NULL,
            scope_department_id TEXT,
            reason TEXT NOT NULL,
            starts_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            revoked_at TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__service_accounts (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            owner_module TEXT NOT NULL,
            allowed_permissions_json TEXT NOT NULL,
            api_key_hash TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'REVOKED')),
            created_by TEXT REFERENCES iam__users(id),
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS audit__audit_events (
            seq_no INTEGER PRIMARY KEY AUTOINCREMENT,
            id TEXT NOT NULL UNIQUE,
            occurred_at TEXT NOT NULL,
            actor_user_id TEXT,
            module_id TEXT NOT NULL,
            action TEXT NOT NULL,
            resource_type TEXT NOT NULL,
            resource_id TEXT,
            outcome TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            details_json TEXT NOT NULL,
            prev_hash TEXT NOT NULL,
            entry_hash TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_audit_events_module_action
            ON audit__audit_events(module_id, action, occurred_at);

        CREATE TABLE IF NOT EXISTS integration__outbox_events (
            id TEXT PRIMARY KEY,
            source_module TEXT NOT NULL,
            event_type TEXT NOT NULL,
            aggregate_id TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'DISPATCHED', 'FAILED')),
            created_at TEXT NOT NULL,
            dispatched_at TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_outbox_status
            ON integration__outbox_events(status, created_at);
        """,
    ),
    Migration(
        version="V002",
        description="Core Domain Schemas: MOD-02 admissions, MOD-03 academic, MOD-04 exam, MOD-05 finance, MOD-06 attendance, MOD-07 faculty, MOD-08 org",
        sql="""
        -- MOD-08: org (Authoritative Organizational Hierarchy & Workload Owner)
        CREATE TABLE IF NOT EXISTS org__academic_faculties (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            dean_employee_id TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS org__departments (
            id TEXT PRIMARY KEY,
            academic_faculty_id TEXT NOT NULL REFERENCES org__academic_faculties(id),
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            hod_employee_id TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS org__timetables (
            id TEXT PRIMARY KEY,
            department_id TEXT NOT NULL REFERENCES org__departments(id),
            course_id TEXT NOT NULL,
            employee_id TEXT NOT NULL,
            day_of_week TEXT NOT NULL,
            start_time TEXT NOT NULL,
            end_time TEXT NOT NULL,
            room_code TEXT NOT NULL,
            academic_term TEXT NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS org__workload_allocations (
            id TEXT PRIMARY KEY,
            department_id TEXT NOT NULL REFERENCES org__departments(id),
            employee_id TEXT NOT NULL,
            course_id TEXT NOT NULL,
            academic_term TEXT NOT NULL,
            weekly_hours TEXT NOT NULL,
            allocated_by TEXT NOT NULL,
            created_at TEXT NOT NULL,
            UNIQUE (employee_id, course_id, academic_term)
        );

        -- MOD-02: admissions
        CREATE TABLE IF NOT EXISTS admissions__cycles (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            academic_year TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN' CHECK (status IN ('DRAFT', 'OPEN', 'CLOSED')),
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS admissions__applications (
            id TEXT PRIMARY KEY,
            application_no TEXT NOT NULL UNIQUE,
            cycle_id TEXT NOT NULL REFERENCES admissions__cycles(id),
            applicant_user_id TEXT NOT NULL,
            program_id TEXT NOT NULL,
            merit_score TEXT NOT NULL,
            document_status TEXT NOT NULL DEFAULT 'PENDING' CHECK (document_status IN ('PENDING', 'VERIFIED', 'REJECTED')),
            status TEXT NOT NULL DEFAULT 'SUBMITTED' CHECK (status IN ('SUBMITTED', 'VERIFIED', 'ALLOTTED', 'CONFIRMED', 'REJECTED')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        -- MOD-03: academic
        CREATE TABLE IF NOT EXISTS academic__programs (
            id TEXT PRIMARY KEY,
            department_id TEXT NOT NULL,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            degree_level TEXT NOT NULL,
            total_credits INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS academic__courses (
            id TEXT PRIMARY KEY,
            program_id TEXT NOT NULL REFERENCES academic__programs(id),
            course_code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            credits INTEGER NOT NULL,
            semester INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS academic__student_profiles (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL UNIQUE,
            prn TEXT NOT NULL UNIQUE,
            program_id TEXT NOT NULL REFERENCES academic__programs(id),
            academic_faculty_id TEXT NOT NULL,
            department_id TEXT NOT NULL,
            admission_year INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'GRADUATED', 'SUSPENDED', 'WITHDRAWN')),
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS academic__enrollments (
            id TEXT PRIMARY KEY,
            student_id TEXT NOT NULL REFERENCES academic__student_profiles(id),
            course_id TEXT NOT NULL REFERENCES academic__courses(id),
            academic_term TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ENROLLED' CHECK (status IN ('ENROLLED', 'DROPPED', 'COMPLETED')),
            enrolled_at TEXT NOT NULL,
            UNIQUE (student_id, course_id, academic_term)
        );

        -- MOD-06: attendance (Tier 2 immutable versioned marking history)
        CREATE TABLE IF NOT EXISTS attendance__sessions (
            id TEXT PRIMARY KEY,
            course_id TEXT NOT NULL,
            employee_id TEXT NOT NULL,
            session_date TEXT NOT NULL,
            weight TEXT NOT NULL DEFAULT '1.00',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS attendance__records (
            id TEXT PRIMARY KEY,
            session_id TEXT NOT NULL REFERENCES attendance__sessions(id),
            student_id TEXT NOT NULL,
            status TEXT NOT NULL CHECK (status IN ('PRESENT', 'ABSENT', 'EXEMPT')),
            version INTEGER NOT NULL DEFAULT 1,
            previous_version_id TEXT,
            is_current INTEGER NOT NULL DEFAULT 1,
            marked_by TEXT NOT NULL,
            reason TEXT,
            recorded_at TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_attendance_current
            ON attendance__records(student_id, session_id, is_current);

        CREATE TABLE IF NOT EXISTS attendance__eligibility_snapshots (
            id TEXT PRIMARY KEY,
            student_id TEXT NOT NULL,
            course_id TEXT NOT NULL,
            academic_term TEXT NOT NULL,
            attended_weight TEXT NOT NULL,
            total_weight TEXT NOT NULL,
            percentage TEXT NOT NULL,
            eligible INTEGER NOT NULL,
            generated_at TEXT NOT NULL
        );

        -- MOD-04: exam (SoD grade entry vs approval + Tier 2 moderation history)
        CREATE TABLE IF NOT EXISTS exam__sessions (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            academic_term TEXT NOT NULL,
            min_attendance_pct TEXT NOT NULL DEFAULT '75.00',
            status TEXT NOT NULL DEFAULT 'SCHEDULED' CHECK (status IN ('SCHEDULED', 'OPEN', 'PUBLISHED')),
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS exam__registrations (
            id TEXT PRIMARY KEY,
            exam_session_id TEXT NOT NULL REFERENCES exam__sessions(id),
            student_id TEXT NOT NULL,
            course_id TEXT NOT NULL,
            seat_number TEXT NOT NULL UNIQUE,
            attendance_pct TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'REGISTERED',
            registered_at TEXT NOT NULL,
            UNIQUE (exam_session_id, student_id, course_id)
        );

        CREATE TABLE IF NOT EXISTS exam__grade_entries (
            id TEXT PRIMARY KEY,
            registration_id TEXT NOT NULL REFERENCES exam__registrations(id),
            marks_obtained TEXT NOT NULL,
            max_marks TEXT NOT NULL,
            letter_grade TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ENTERED' CHECK (status IN ('ENTERED', 'APPROVED', 'PUBLISHED')),
            entered_by TEXT NOT NULL,
            approved_by TEXT,
            entered_at TEXT NOT NULL,
            approved_at TEXT
        );

        -- MOD-05: finance (Tier 2 immutable double-entry Decimal ledger)
        CREATE TABLE IF NOT EXISTS finance__fee_structures (
            id TEXT PRIMARY KEY,
            program_id TEXT NOT NULL,
            academic_term TEXT NOT NULL,
            fee_head TEXT NOT NULL,
            amount TEXT NOT NULL,
            currency TEXT NOT NULL DEFAULT 'INR',
            created_at TEXT NOT NULL,
            UNIQUE (program_id, academic_term, fee_head)
        );

        CREATE TABLE IF NOT EXISTS finance__invoices (
            id TEXT PRIMARY KEY,
            invoice_no TEXT NOT NULL UNIQUE,
            student_id TEXT NOT NULL,
            academic_term TEXT NOT NULL,
            total_amount TEXT NOT NULL,
            paid_amount TEXT NOT NULL DEFAULT '0.00',
            status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'PARTIAL', 'PAID', 'CANCELLED')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS finance__ledger_entries (
            id TEXT PRIMARY KEY,
            invoice_id TEXT NOT NULL REFERENCES finance__invoices(id),
            student_id TEXT NOT NULL,
            entry_type TEXT NOT NULL CHECK (entry_type IN ('DEBIT', 'CREDIT')),
            amount TEXT NOT NULL,
            currency TEXT NOT NULL DEFAULT 'INR',
            reference_code TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            posted_by TEXT NOT NULL,
            posted_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS finance__receipts (
            id TEXT PRIMARY KEY,
            receipt_no TEXT NOT NULL UNIQUE,
            invoice_id TEXT NOT NULL REFERENCES finance__invoices(id),
            ledger_entry_id TEXT NOT NULL REFERENCES finance__ledger_entries(id),
            amount TEXT NOT NULL,
            payment_mode TEXT NOT NULL,
            issued_at TEXT NOT NULL
        );

        -- MOD-07: faculty (Operational workspace; consumes MOD-08 org read-only)
        CREATE TABLE IF NOT EXISTS faculty__profiles (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL UNIQUE,
            employee_code TEXT NOT NULL UNIQUE,
            academic_faculty_id TEXT NOT NULL,
            department_id TEXT NOT NULL,
            designation TEXT NOT NULL,
            specialization TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS faculty__academic_activities (
            id TEXT PRIMARY KEY,
            employee_id TEXT NOT NULL REFERENCES faculty__profiles(id),
            activity_type TEXT NOT NULL,
            title TEXT NOT NULL,
            activity_date TEXT NOT NULL,
            created_at TEXT NOT NULL
        );
        """,
    ),
    Migration(
        version="V003",
        description="Campus, Welfare, Library, Help Desk, Notifications, Events, Research & Alumni Schemas (MOD-09..MOD-16)",
        sql="""
        -- MOD-09: welfare (Scholarships & Student Welfare; handoff to MOD-05 for disbursement)
        CREATE TABLE IF NOT EXISTS welfare__schemes (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            max_award_amount TEXT NOT NULL,
            academic_year TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS welfare__awards (
            id TEXT PRIMARY KEY,
            scheme_id TEXT NOT NULL REFERENCES welfare__schemes(id),
            student_id TEXT NOT NULL,
            sanctioned_amount TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'SANCTIONED' CHECK (status IN ('SANCTIONED', 'SETTLED', 'CANCELLED')),
            sanctioned_by TEXT NOT NULL,
            disbursement_ref TEXT,
            sanctioned_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS welfare__grievances (
            id TEXT PRIMARY KEY,
            ticket_no TEXT NOT NULL UNIQUE,
            student_user_id TEXT NOT NULL,
            category TEXT NOT NULL,
            summary TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'IN_REVIEW', 'RESOLVED')),
            created_at TEXT NOT NULL
        );

        -- MOD-10: campus (Hostels, Rooms, Allotments, Maintenance)
        CREATE TABLE IF NOT EXISTS campus__hostels (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            gender_policy TEXT NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS campus__rooms (
            id TEXT PRIMARY KEY,
            hostel_id TEXT NOT NULL REFERENCES campus__hostels(id),
            room_number TEXT NOT NULL,
            capacity INTEGER NOT NULL,
            occupied_count INTEGER NOT NULL DEFAULT 0,
            UNIQUE (hostel_id, room_number)
        );

        CREATE TABLE IF NOT EXISTS campus__allotments (
            id TEXT PRIMARY KEY,
            room_id TEXT NOT NULL REFERENCES campus__rooms(id),
            student_id TEXT NOT NULL,
            academic_year TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ACTIVE',
            allotted_at TEXT NOT NULL,
            UNIQUE (student_id, academic_year)
        );

        -- MOD-11: library (Catalog & Circulation)
        CREATE TABLE IF NOT EXISTS library__books (
            id TEXT PRIMARY KEY,
            isbn TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            total_copies INTEGER NOT NULL,
            available_copies INTEGER NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS library__loans (
            id TEXT PRIMARY KEY,
            book_id TEXT NOT NULL REFERENCES library__books(id),
            borrower_user_id TEXT NOT NULL,
            issued_at TEXT NOT NULL,
            due_date TEXT NOT NULL,
            returned_at TEXT,
            status TEXT NOT NULL DEFAULT 'ISSUED' CHECK (status IN ('ISSUED', 'RETURNED'))
        );

        -- MOD-12: helpdesk (Tickets & Knowledge Base; emits to MOD-13 outbox)
        CREATE TABLE IF NOT EXISTS helpdesk__tickets (
            id TEXT PRIMARY KEY,
            ticket_no TEXT NOT NULL UNIQUE,
            requester_user_id TEXT NOT NULL,
            category TEXT NOT NULL,
            subject TEXT NOT NULL,
            priority TEXT NOT NULL DEFAULT 'NORMAL',
            status TEXT NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'IN_PROGRESS', 'RESOLVED', 'CLOSED')),
            resolution_note TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        -- MOD-13: notifications (Local-Safe In-App & Mock Channel Delivery; zero external sends)
        CREATE TABLE IF NOT EXISTS notifications__messages (
            id TEXT PRIMARY KEY,
            recipient_user_id TEXT NOT NULL,
            channel TEXT NOT NULL DEFAULT 'IN_APP' CHECK (channel IN ('IN_APP', 'MOCK_EMAIL', 'MOCK_SMS')),
            subject TEXT NOT NULL,
            body TEXT NOT NULL,
            source_event_id TEXT UNIQUE,
            status TEXT NOT NULL DEFAULT 'DELIVERED_LOCAL',
            created_at TEXT NOT NULL
        );

        -- MOD-14: events (Campus Events & Campus Opportunities — /api/v1/events/opportunities)
        CREATE TABLE IF NOT EXISTS events__items (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            venue TEXT NOT NULL,
            event_date TEXT NOT NULL,
            capacity INTEGER NOT NULL,
            source_research_project_id TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS events__opportunities (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            opportunity_type TEXT NOT NULL,
            deadline_date TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS events__registrations (
            id TEXT PRIMARY KEY,
            event_id TEXT NOT NULL REFERENCES events__items(id),
            user_id TEXT NOT NULL,
            registered_at TEXT NOT NULL,
            UNIQUE (event_id, user_id)
        );

        -- MOD-15: research (Projects & Publications)
        CREATE TABLE IF NOT EXISTS research__projects (
            id TEXT PRIMARY KEY,
            project_code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            pi_employee_id TEXT NOT NULL,
            grant_amount TEXT NOT NULL,
            ethics_status TEXT NOT NULL DEFAULT 'PENDING' CHECK (ethics_status IN ('PENDING', 'APPROVED', 'EXEMPT')),
            status TEXT NOT NULL DEFAULT 'ACTIVE',
            created_at TEXT NOT NULL
        );

        -- MOD-16: alumni_placement (/api/v1/alumni/* & /api/v1/placements/opportunities)
        CREATE TABLE IF NOT EXISTS alumni_placement__alumni (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL UNIQUE,
            prn TEXT NOT NULL UNIQUE,
            graduation_year INTEGER NOT NULL,
            degree_program TEXT NOT NULL,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS alumni_placement__opportunities (
            id TEXT PRIMARY KEY,
            opportunity_code TEXT NOT NULL UNIQUE,
            employer_name TEXT NOT NULL,
            role_title TEXT NOT NULL,
            min_cgpa TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN',
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS alumni_placement__applications (
            id TEXT PRIMARY KEY,
            opportunity_id TEXT NOT NULL REFERENCES alumni_placement__opportunities(id),
            student_user_id TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'APPLIED' CHECK (status IN ('APPLIED', 'SHORTLISTED', 'OFFERED', 'REJECTED')),
            applied_at TEXT NOT NULL,
            UNIQUE (opportunity_id, student_user_id)
        );
        """,
    ),
    Migration(
        version="V004",
        description="MOD-17..MOD-20 institutional governance, analytics, security/privacy, and integration gateway schemas",
        sql="""
        -- MOD-17: governance (Institutional Bodies, Policies, Decisions & Tier 2 History)
        CREATE TABLE IF NOT EXISTS governance__bodies (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            body_type TEXT NOT NULL CHECK (body_type IN ('BOARD', 'SENATE', 'COMMITTEE', 'COUNCIL', 'OFFICE')),
            parent_body_id TEXT REFERENCES governance__bodies(id),
            chair_user_id TEXT,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'SUSPENDED', 'DISSOLVED')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS governance__policies (
            id TEXT PRIMARY KEY,
            policy_code TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            category TEXT NOT NULL,
            version_number INTEGER NOT NULL DEFAULT 1 CHECK (version_number >= 1),
            owner_body_id TEXT NOT NULL REFERENCES governance__bodies(id),
            status TEXT NOT NULL DEFAULT 'DRAFT' CHECK (status IN ('DRAFT', 'IN_REVIEW', 'APPROVED', 'PUBLISHED', 'SUPERSEDED', 'RETIRED')),
            content_summary TEXT NOT NULL,
            effective_date TEXT,
            created_by TEXT NOT NULL,
            approved_by TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS governance__decisions (
            id TEXT PRIMARY KEY,
            decision_no TEXT NOT NULL UNIQUE,
            body_id TEXT NOT NULL REFERENCES governance__bodies(id),
            policy_id TEXT REFERENCES governance__policies(id),
            title TEXT NOT NULL,
            decision_type TEXT NOT NULL CHECK (decision_type IN ('RESOLUTION', 'CIRCULAR', 'DIRECTIVE', 'APPROVAL')),
            status TEXT NOT NULL DEFAULT 'PROPOSED' CHECK (status IN ('PROPOSED', 'UNDER_REVIEW', 'APPROVED', 'REJECTED', 'IMPLEMENTED', 'WITHDRAWN')),
            proposed_by TEXT NOT NULL,
            reviewed_by TEXT,
            approved_by TEXT,
            rationale TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS governance__history (
            id TEXT PRIMARY KEY,
            entity_type TEXT NOT NULL CHECK (entity_type IN ('BODY', 'POLICY', 'DECISION')),
            entity_id TEXT NOT NULL,
            from_status TEXT,
            to_status TEXT NOT NULL,
            actor_user_id TEXT NOT NULL,
            note TEXT NOT NULL,
            occurred_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_gov_history_entity ON governance__history(entity_type, entity_id);

        -- MOD-18: analytics (Aggregated Institutional Reports & Snapshots — zero PII)
        CREATE TABLE IF NOT EXISTS analytics__report_runs (
            id TEXT PRIMARY KEY,
            report_type TEXT NOT NULL CHECK (report_type IN ('INSTITUTIONAL_OVERVIEW', 'ACADEMIC_SUMMARY', 'DEPARTMENT_METRICS', 'ADMIN_COMPLIANCE')),
            requested_by TEXT NOT NULL,
            scope_department_id TEXT,
            k_anonymity_threshold INTEGER NOT NULL DEFAULT 5 CHECK (k_anonymity_threshold >= 5),
            synthetic_data_disclaimer TEXT NOT NULL,
            summary_json TEXT NOT NULL,
            generated_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_analytics_reports_type ON analytics__report_runs(report_type, generated_at);

        -- MOD-19: security (Classifications, Retention Policies & DPDP Privacy Requests)
        CREATE TABLE IF NOT EXISTS security__classifications (
            id TEXT PRIMARY KEY,
            category_code TEXT NOT NULL UNIQUE,
            severity TEXT NOT NULL CHECK (severity IN ('LOW', 'MEDIUM', 'HIGH', 'CRITICAL')),
            retention_days INTEGER NOT NULL CHECK (retention_days >= 1),
            pii_redaction_required INTEGER NOT NULL DEFAULT 1,
            description TEXT NOT NULL,
            updated_by TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS security__privacy_requests (
            id TEXT PRIMARY KEY,
            request_no TEXT NOT NULL UNIQUE,
            subject_user_id TEXT NOT NULL,
            request_type TEXT NOT NULL CHECK (request_type IN ('CONSENT_GRANT', 'CONSENT_WITHDRAW', 'ACCESS_EXPORT', 'CORRECTION', 'ERASURE_REVIEW')),
            purpose TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'OPEN' CHECK (status IN ('OPEN', 'IN_REVIEW', 'COMPLETED', 'REJECTED')),
            handled_by TEXT,
            notes TEXT,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_sec_privacy_subject ON security__privacy_requests(subject_user_id, status);

        -- MOD-20: integration (Mock Connector Registry, API Versions & Safe Request Logs)
        CREATE TABLE IF NOT EXISTS integration__connectors (
            id TEXT PRIMARY KEY,
            connector_code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            adapter_type TEXT NOT NULL CHECK (adapter_type IN ('MOCK_EXTERNAL', 'INTERNAL_MODULE', 'SYNTHETIC_WEBHOOK')),
            api_version TEXT NOT NULL,
            base_endpoint TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'REGISTERED' CHECK (status IN ('REGISTERED', 'ACTIVE', 'SUSPENDED', 'RETIRED')),
            is_mock_only INTEGER NOT NULL DEFAULT 1 CHECK (is_mock_only = 1),
            owner_module TEXT NOT NULL,
            created_by TEXT NOT NULL,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS integration__api_versions (
            id TEXT PRIMARY KEY,
            api_version TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL CHECK (status IN ('CURRENT', 'SUPPORTED', 'DEPRECATED', 'RETIRED')),
            release_date TEXT NOT NULL,
            sunset_date TEXT,
            notes TEXT NOT NULL,
            updated_by TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS integration__request_logs (
            id TEXT PRIMARY KEY,
            connector_id TEXT NOT NULL REFERENCES integration__connectors(id),
            correlation_id TEXT NOT NULL,
            actor_user_id TEXT NOT NULL,
            operation TEXT NOT NULL,
            status TEXT NOT NULL CHECK (status IN ('SUCCESS', 'VALIDATION_ERROR', 'ADAPTER_ERROR', 'SUSPENDED_BLOCKED')),
            latency_ms INTEGER NOT NULL CHECK (latency_ms >= 0),
            error_code TEXT,
            created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_int_req_logs_corr ON integration__request_logs(correlation_id);
        """,
    ),
    Migration(
        version="V005",
        description="SUB-AI-01 isolated read-only AI/RAG schema (6 canonical ai_rag metadata entities)",
        sql="""
        -- SUB-AI-01: ai_rag (Isolated Read-Only RAG Metadata, Chunks, Query Logs, Citations & Guardrails)
        CREATE TABLE IF NOT EXISTS ai_rag__knowledge_collections (
            id TEXT PRIMARY KEY,
            collection_code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            source_module TEXT NOT NULL,
            description TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'PAUSED')),
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS ai_rag__indexed_document_refs (
            id TEXT PRIMARY KEY,
            collection_id TEXT NOT NULL REFERENCES ai_rag__knowledge_collections(id),
            source_module TEXT NOT NULL,
            canonical_object_id TEXT NOT NULL,
            title TEXT NOT NULL,
            language TEXT NOT NULL DEFAULT 'en' CHECK (language IN ('en', 'gu', 'hi', 'multi')),
            visibility_tier TEXT NOT NULL CHECK (visibility_tier IN ('PUBLIC', 'STUDENT', 'FACULTY', 'STAFF', 'ADMIN')),
            allowed_roles_json TEXT NOT NULL,
            content_sha256 TEXT NOT NULL,
            metadata_json TEXT NOT NULL,
            is_published INTEGER NOT NULL DEFAULT 1 CHECK (is_published = 1),
            indexed_at TEXT NOT NULL,
            UNIQUE (source_module, canonical_object_id)
        );
        CREATE INDEX IF NOT EXISTS idx_ai_rag_docs_visibility ON ai_rag__indexed_document_refs(visibility_tier, language);

        CREATE TABLE IF NOT EXISTS ai_rag__embedding_chunk_meta (
            id TEXT PRIMARY KEY,
            doc_ref_id TEXT NOT NULL REFERENCES ai_rag__indexed_document_refs(id) ON DELETE CASCADE,
            chunk_index INTEGER NOT NULL CHECK (chunk_index >= 0),
            chunk_text TEXT NOT NULL,
            char_start INTEGER NOT NULL CHECK (char_start >= 0),
            char_end INTEGER NOT NULL CHECK (char_end >= char_start),
            language TEXT NOT NULL DEFAULT 'en',
            allowed_roles_json TEXT NOT NULL,
            embedding_json TEXT NOT NULL,
            created_at TEXT NOT NULL,
            UNIQUE (doc_ref_id, chunk_index)
        );
        CREATE INDEX IF NOT EXISTS idx_ai_rag_chunks_doc ON ai_rag__embedding_chunk_meta(doc_ref_id);

        CREATE TABLE IF NOT EXISTS ai_rag__rag_query_logs (
            id TEXT PRIMARY KEY,
            correlation_id TEXT NOT NULL,
            actor_user_id TEXT NOT NULL,
            actor_roles_json TEXT NOT NULL,
            language TEXT NOT NULL,
            redacted_query_hash TEXT NOT NULL,
            redacted_query_preview TEXT NOT NULL,
            retrieved_chunk_count INTEGER NOT NULL CHECK (retrieved_chunk_count >= 0),
            top_confidence REAL NOT NULL,
            outcome TEXT NOT NULL CHECK (outcome IN (
                'ANSWERED', 'REFUSED_UNSUPPORTED', 'REFUSED_LOW_CONFIDENCE',
                'REFUSED_SAFETY', 'REFUSED_EMPTY', 'PROVIDER_ERROR'
            )),
            latency_ms INTEGER NOT NULL CHECK (latency_ms >= 0),
            created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_ai_rag_qlogs_actor ON ai_rag__rag_query_logs(actor_user_id, created_at);
        CREATE INDEX IF NOT EXISTS idx_ai_rag_qlogs_corr ON ai_rag__rag_query_logs(correlation_id);

        CREATE TABLE IF NOT EXISTS ai_rag__citation_references (
            id TEXT PRIMARY KEY,
            query_log_id TEXT NOT NULL REFERENCES ai_rag__rag_query_logs(id) ON DELETE CASCADE,
            doc_ref_id TEXT NOT NULL REFERENCES ai_rag__indexed_document_refs(id),
            chunk_id TEXT NOT NULL REFERENCES ai_rag__embedding_chunk_meta(id),
            citation_label TEXT NOT NULL,
            relevance_score REAL NOT NULL,
            created_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_ai_rag_citations_qlog ON ai_rag__citation_references(query_log_id);

        CREATE TABLE IF NOT EXISTS ai_rag__safety_guardrail_events (
            id TEXT PRIMARY KEY,
            query_log_id TEXT REFERENCES ai_rag__rag_query_logs(id),
            correlation_id TEXT NOT NULL,
            actor_user_id TEXT NOT NULL,
            guardrail_type TEXT NOT NULL CHECK (guardrail_type IN (
                'PROMPT_INJECTION', 'DOC_INJECTION', 'PII_REDACTED',
                'SECRET_EXFIL_BLOCKED', 'WRITE_INTENT_BLOCKED', 'UNSUPPORTED_REFUSAL'
            )),
            action_taken TEXT NOT NULL,
            details_json TEXT NOT NULL,
            occurred_at TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_ai_rag_guardrails_type ON ai_rag__safety_guardrail_events(guardrail_type, occurred_at);
        """,
    ),
    Migration(
        version="V006",
        description="Secondary Foreign-Key & Analytics Performance Indexes (Phase 07B / P6-FND-008)",
        sql="""
        CREATE INDEX IF NOT EXISTS idx_academic_programs_dept
            ON academic__programs(department_id);
        CREATE INDEX IF NOT EXISTS idx_academic_courses_prog
            ON academic__courses(program_id);
        CREATE INDEX IF NOT EXISTS idx_academic_students_prog
            ON academic__student_profiles(program_id);
        CREATE INDEX IF NOT EXISTS idx_academic_enrollments_student
            ON academic__enrollments(student_id);
        CREATE INDEX IF NOT EXISTS idx_academic_enrollments_course
            ON academic__enrollments(course_id);
        CREATE INDEX IF NOT EXISTS idx_admissions_apps_cycle
            ON admissions__applications(cycle_id);
        CREATE INDEX IF NOT EXISTS idx_admissions_apps_prog
            ON admissions__applications(program_id);
        CREATE INDEX IF NOT EXISTS idx_finance_invoices_student
            ON finance__invoices(student_id);
        CREATE INDEX IF NOT EXISTS idx_finance_fee_structures_prog
            ON finance__fee_structures(program_id);
        CREATE INDEX IF NOT EXISTS idx_faculty_profiles_dept
            ON faculty__profiles(department_id);
        CREATE INDEX IF NOT EXISTS idx_faculty_activities_emp
            ON faculty__academic_activities(employee_id);
        CREATE INDEX IF NOT EXISTS idx_events_registrations_event
            ON events__registrations(event_id);
        CREATE INDEX IF NOT EXISTS idx_welfare_grievances_student
            ON welfare__grievances(student_user_id);
        CREATE INDEX IF NOT EXISTS idx_helpdesk_tickets_requester
            ON helpdesk__tickets(requester_user_id);
        """,
    ),
)


def apply_migrations(conn: sqlite3.Connection) -> list[str]:
    """Apply all pending forward-only migrations idempotently."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            description TEXT NOT NULL,
            applied_at TEXT NOT NULL
        );
        """
    )
    applied_rows = conn.execute("SELECT version FROM schema_migrations").fetchall()
    already_applied = {r["version"] for r in applied_rows}

    newly_applied: list[str] = []
    for mig in MIGRATIONS:
        if mig.version in already_applied:
            continue
        conn.executescript(mig.sql)
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute(
            "INSERT INTO schema_migrations (version, description, applied_at) VALUES (?, ?, ?)",
            (mig.version, mig.description, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
        )
        conn.commit()
        newly_applied.append(mig.version)
    return newly_applied
