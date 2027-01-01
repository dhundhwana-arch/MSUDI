# Database Strategy — MSU DI

- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.2.0` (Phase 02 P1 Harmonization — `COR-05`, `COR-06`)
- **Date:** `2027-01-01`
- **Status:** Harmonized Specification (Runtime Schema Planned; Baseline Not Yet Frozen)

> **Independent Engineering Notice:** This database strategy defines the planned relational architecture for MSU DI's independent research and prototype development. All prototype databases strictly use 100% synthetic datasets.

## 1. Engine Strategy

| Environment | Database Engine | Purpose |
| :--- | :--- | :--- |
| **Production / Staging (Planned)** | PostgreSQL `15+` | Primary ACID relational store with logical schema isolation, row-level security (RLS) options, JSONB, and native `UUID` indexing |
| **Local Development / Termux Prototype (Planned)** | SQLite `3.35+` | Lightweight, zero-daemon local development and automated unit/integration testing on Android Termux |
| **Analytical / Read Replicas (Future)** | PostgreSQL Read Replicas / Materialized Views | Isolated executive reporting and `MOD-18` institutional analytics (`k >= 5` anonymized marts) |

## 2. Canonical PostgreSQL Schema Registry (`MOD-01`–`MOD-20` + `SUB-AI-01`)

Within the modular monolith PostgreSQL cluster, every module owns its logical schema exclusively. Direct cross-schema `INSERT`/`UPDATE`/`DELETE` statements are prohibited; cross-module reads use versioned `MOD-20` internal service contracts, read-only database views where explicitly authorized, or transactional outbox projections.

| Module / Subsystem | Authoritative Name | Canonical PostgreSQL Schema | Primary Data Ownership Scope |
| :--- | :--- | :--- | :--- |
| `MOD-01` | Foundation, Identity & Access Management | `iam` | Users, credentials, MFA factors, sessions, RBAC/ABAC roles, organizational scope grants |
| `MOD-02` | Admission Management | `admissions` | Admission cycles, applications, document verification, merit lists, seat allotment |
| `MOD-03` | Academic Management | `academic` | Academic calendar, programs, curricula, courses, student profiles, enrollments |
| `MOD-04` | Examination Management | `exam` | Exam schedules, registrations, hall tickets, SoD grade entry, moderation, results |
| `MOD-05` | Fee & Financial Management | `finance` | Fee structures, invoices, immutable double-entry `ledger_entries`, receipts, refunds, disbursements |
| `MOD-06` | Attendance Management | `attendance` | Class sessions, attendance markings, versioned correction history, exemptions, eligibility snapshots |
| `MOD-07` | Faculty & Professor Portal | `faculty` | Faculty operational workspace, academic activities, research profile view, document vault |
| `MOD-08` | Department Management | `org` | Academic faculties, departments, timetables, teaching workload allocation, departmental queues |
| `MOD-09` | Scholarship & Student Welfare | `welfare` | Scholarship schemes, eligibility reviews, award approvals, grievances, counseling requests |
| `MOD-10` | Hostel & Campus Management | `campus` | Hostels, rooms, allotments, mess billing linkage, campus facility & maintenance tickets |
| `MOD-11` | Library Management | `library` | Bibliographic catalog, holdings, circulation (issue/return/renewal), fine assessment events |
| `MOD-12` | Student Help Desk | `helpdesk` | Support tickets, SLA queues, escalation workflows, internal knowledge base articles |
| `MOD-13` | Notifications & Communication | `notifications` | Notification templates, user channel preferences, outbound dispatch queue, delivery logs |
| `MOD-14` | Events & Opportunities | `events` | Campus events, registrations, venues, campus opportunities, attendance check-ins |
| `MOD-15` | Research & Innovation | `research` | Research projects, grants, publications, ethics reviews, intellectual property records |
| `MOD-16` | Alumni & Placement Management | `alumni_placement` | Alumni directory, employer registry, placement opportunities, applications, offers |
| `MOD-17` | Governance & Institutional Administration | `governance` | Circulars, policy registry, committees, statutory governance records, leave/HR reference master |
| `MOD-18` | Analytics & Institutional Intelligence | `analytics` | Read-only anonymized/aggregated analytical marts (`k >= 5`), institutional KPI snapshots |
| `MOD-19` | Security, Privacy & Audit Management | `security`, `audit` | Security policies, DPDP consent/DSAR records (`security`); Tier 1 centralized hash-chained audit store (`audit`) |
| `MOD-20` | Integration, Interoperability & API Gateway | `integration` | API ownership registry, internal service contracts, transactional outbox/inbox, external adapter logs |
| `SUB-AI-01` | Supporting AI / RAG University Assistant | `ai_rag` | Public/authorized document chunks, citation indexes, multilingual retrieval metadata, query telemetry |

## 3. Single Canonical Primary-Key & Identifier Standard (`COR-05`)

To eliminate primary-key fragmentation across `MOD-01`–`MOD-20` and `SUB-AI-01` (`AUD-FND-007`), MSU DI standardizes on **one single immutable surrogate primary-key format**: **`UUIDv7` (IETF RFC 9562)**. `UUIDv4` is retired for database surrogate primary keys so no conflicting identifier standards coexist.

### 3.1 Technical Justification for `UUIDv7` (RFC 9562)

1. **Sequential B-Tree Index Locality:** `UUIDv7` embeds a 48-bit Unix epoch millisecond timestamp in its most significant bits, preserving monotonically increasing sort order. On high-write tables (`attendance.attendance_records`, `finance.ledger_entries`, `audit.audit_events`, `integration.outbox_events`), this prevents the random B-tree page splits and write amplification caused by random `UUIDv4` keys.
2. **Zero-Extension Portability (PostgreSQL + SQLite + Termux):** `UUIDv7` is generated in the application layer using a deterministic RFC 9562 generator in Python `3.11–3.13` (and native `uuid.uuid7()` in Python `3.14+`), requiring zero PostgreSQL extensions (`pgcrypto`/`uuid-ossp`) and maintaining 100% parity with SQLite `TEXT(36)` (canonical lowercase hyphenated string) or `BLOB(16)` on Android Termux.
3. **Opaque Security Token Boundary:** Because `UUIDv7` encodes creation time, `UUIDv7` MUST NEVER be used for bearer tokens, refresh tokens, password-reset tokens, API keys, or session secrets. All security secrets use cryptographically secure random tokens (`secrets.token_urlsafe(32)` or equivalent `>= 256`-bit CSPRNG).

### 3.2 Separation of Surrogate Primary Keys and Natural Business Identifiers

- Every persistent table uses an immutable `UUIDv7` surrogate primary key (`id` or `<entity>_id`).
- Institutional natural business identifiers — including Student **PRN** (`prn`), `application_no`, `receipt_no`, `employee_code`, `seat_number`, `course_code`, `ticket_no`, and `circular_no` — MUST be stored strictly as separate, indexed `UNIQUE` business attributes (never as primary keys or cross-module foreign keys). This ensures corrections to administrative codes never cascade-mutate foreign keys.

### 3.3 Cross-Module Foreign-Key Compatibility Rules

- **Intra-Schema Integrity:** Tables within the same module schema enforce native SQL `FOREIGN KEY` constraints referencing `UUIDv7` primary keys.
- **Cross-Schema References:** Tables referencing entities owned by another module store the owning module's immutable `UUIDv7` key (e.g., `student_id`, `employee_id`, `academic_faculty_id`, `department_id`, `course_id`, `program_id`) as an indexed `UUID` column validated through `MOD-20` internal service contracts or outbox events rather than cross-schema DDL `FOREIGN KEY` constraints, preserving independent schema migration and future service extraction.
- **MSU Baroda Faculty Disambiguation Rule:** Because MSU Baroda uses "Faculty" to denote major academic units (e.g., Faculty of Science, Faculty of Technology & Engineering), all schemas and APIs MUST strictly separate:
  - `academic_faculty_id` (`UUIDv7`, owned by `MOD-08` `org` schema) -> Institutional Academic Faculty unit.
  - `employee_id` (`UUIDv7`, owned by `MOD-07`/`MOD-17`) -> Teaching faculty member / university staff member.

## 4. Global Naming Conventions (`AUD-FND-013`)

| Layer | Convention | Examples |
| :--- | :--- | :--- |
| **Conceptual Domain Entities & Pydantic Models** | `PascalCase` (singular) | `StudentProfile`, `LedgerEntry`, `AuditEvent`, `PlacementOpportunity` |
| **Physical PostgreSQL / SQLite Tables** | `snake_case` (plural) | `student_profiles`, `ledger_entries`, `audit_events`, `placement_opportunities` |
| **Database Columns & JSON API Fields** | `snake_case` (singular) | `student_id`, `academic_faculty_id`, `created_at`, `correlation_id` |
| **REST API URI Path Segments** | `kebab-case` (plural resources) | `/api/v1/placements/opportunities`, `/api/v1/events/opportunities` |
| **Timestamps & Money** | UTC `TIMESTAMPTZ` / `NUMERIC(12, 2)` | Never floating-point (`FLOAT`/`REAL`) for currency or attendance percentages (`Decimal`) |

## 5. Two-Tier Audit Persistence Boundary (`COR-06`)

To eliminate redundant audit tables across modules (`AUD-FND-009`), MSU DI enforces a strict Two-Tier Audit Architecture:

- **Tier 1 — Centralized Security & Compliance Audit (`MOD-19`, `audit` schema):** Single authoritative, append-only, hash-chained store (`audit.audit_events`, `audit.audit_integrity_records`) capturing all authentication, RBAC/ABAC, separation-of-duties (SoD), administrative approval, DPDP privacy/consent, configuration, and security events asynchronously via `MOD-20`'s transactional outbox.
- **Tier 2 — Domain Business Ledgers & Operational Version History (Owning Module Schema):** Strictly limited to immutable financial or academic state histories required for domain correctness — specifically `MOD-05` `finance.ledger_entries`, `MOD-06` `attendance` marking/correction version chains, and `MOD-04` `exam` grade moderation history. Every Tier 2 record carries the shared `correlation_id` linking it to its corresponding Tier 1 `MOD-19` audit event.

## 6. Migration & Governance Rules

- All schema changes are managed via versioned, forward-only migration scripts (Alembic planned for Phase 4).
- Destructive drops of columns/tables require a two-release deprecation cycle and an Architecture Decision Record (ADR).
- Soft deletion (`deleted_at` + audit event) is enforced for academic, financial, and compliance records; physical erasure is permitted only under approved DPDP retention/erasure workflows with anonymization of historical ledgers.
- Schema validation tests run against SQLite on Termux in CI/local runs and against PostgreSQL in staging pipelines.
