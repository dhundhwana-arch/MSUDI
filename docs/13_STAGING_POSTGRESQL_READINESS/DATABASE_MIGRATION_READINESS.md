# Database Migration Readiness (`V001`–`V006`)

- **Migration Engine:** `backend/msudi/db/migrations.py` (SQLite) & `backend/msudi/db/postgres_compat.py` (PostgreSQL 15/16+)
- **Migration Policy:** Strictly forward-only, idempotent, checksum-tracked in `schema_migrations`
- **Historical Preservation:** `V001`–`V005` remain unmodified byte-for-byte.

## 1. Migration Inventory

| Version | Scope | Objects Created | Historical Integrity | PostgreSQL Translation |
| :---: | :--- | :--- | :---: | :---: |
| **`V001`** | Core IAM, Org Hierarchy, Tier 1 Audit (`MOD-01`, `MOD-19`) | `14` core tables + `schema_migrations` | Preserved unchanged | `AUTOINCREMENT` -> `BIGSERIAL PRIMARY KEY` |
| **`V002`** | Academic Core (`MOD-02`–`MOD-08`) | `26` tables | Preserved unchanged | Standard SQL DDL |
| **`V003`** | Campus Services (`MOD-09`–`MOD-16`) | `20` tables | Preserved unchanged | Standard SQL DDL |
| **`V004`** | Institutional Core (`MOD-17`–`MOD-20`) | `17` tables | Preserved unchanged | Standard SQL DDL |
| **`V005`** | AI/RAG Subsystem (`SUB-AI-01`) | `6` `ai_rag__*` tables | Preserved unchanged | Standard SQL DDL |
| **`V006`** | **Phase 07B Performance & FK Indexing (`P6-FND-008`)** | **`14` secondary B-Tree indexes** | **New forward-only migration** | Native PostgreSQL `CREATE INDEX IF NOT EXISTS` |

## 2. `V006` Secondary Index Catalog (`14` Indexes)

| Index Name | Table | Column(s) | Primary Query Path Accelerated |
| :--- | :--- | :--- | :--- |
| `idx_academic_programs_dept` | `academic__programs` | `(department_id)` | `MOD-02` program lookup & `MOD-18` department aggregation |
| `idx_academic_courses_prog` | `academic__courses` | `(program_id)` | `MOD-02` course catalog & `MOD-18` course counts |
| `idx_academic_students_prog` | `academic__student_profiles` | `(program_id)` | `MOD-08` cohort lookup & `MOD-18` student k-anonymity counts |
| `idx_academic_enrollments_student` | `academic__enrollments` | `(student_id)` | `MOD-08` student transcript & enrollment lookup |
| `idx_academic_enrollments_course` | `academic__enrollments` | `(course_id)` | `MOD-02`/`MOD-04` class roster & grading |
| `idx_admissions_apps_cycle` | `admissions__applications` | `(cycle_id)` | `MOD-03` cycle application listing |
| `idx_admissions_apps_prog` | `admissions__applications` | `(program_id)` | `MOD-03` program merit & seat allocation |
| `idx_finance_invoices_student` | `finance__invoices` | `(student_id)` | `MOD-05` student ledger & fee balance |
| `idx_finance_fee_structures_prog` | `finance__fee_structures` | `(program_id)` | `MOD-05` fee structure lookup |
| `idx_faculty_profiles_dept` | `faculty__profiles` | `(department_id)` | `MOD-07` department faculty directory |
| `idx_faculty_activities_emp` | `faculty__academic_activities` | `(faculty_profile_id)` | `MOD-07` activity & workload history |
| `idx_events_registrations_event` | `events__registrations` | `(event_id)` | `MOD-12` event attendance & capacity check |
| `idx_welfare_grievances_student` | `welfare__grievances` | `(student_id)` | `MOD-14` student grievance tracking |
| `idx_helpdesk_tickets_requester` | `helpdesk__tickets` | `(requester_user_id)` | `MOD-15` user ticket history |

## 3. Rollback & Recovery Procedure

```mermaid
flowchart LR
    A["Pre-Migration Snapshot (pg_dump / SQLite online backup)"] --> B["Apply Forward Migration (V006)"]
    B --> C{"Schema & Checksum Valid?"}
    C -->|Yes| D["Run Smoke & Integrity Verification"]
    C -->|No| E["Abort Transaction & Restore Verified Snapshot"]
```

- **SQLite:** Every migration runs inside a transaction; online backup with SHA-256 verification (`backend/msudi/db/backup.py`) is taken prior to upgrading a persistent file database.
- **PostgreSQL 15/16+:** PostgreSQL supports transactional DDL; any failure inside `apply_postgres_migrations(conn)` rolls back the failing migration atomically without leaving partial objects.
