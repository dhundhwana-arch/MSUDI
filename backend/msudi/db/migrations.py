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
