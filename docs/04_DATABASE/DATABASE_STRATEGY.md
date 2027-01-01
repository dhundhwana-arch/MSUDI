# Database Strategy — MSU DI

- **Primary Production Target:** PostgreSQL `15+` (Planned)
- **Isolated Early Prototype & Local Test Engine:** SQLite `3.35+` (Planned for Phases 4–6 on Termux/Android)
- **Status:** Architectural Strategy Defined (No Operational Database Deployed in v1.0.0)

---

## 1. PostgreSQL Architecture

PostgreSQL is selected as the canonical relational engine for MSU DI because university records demand strict ACID guarantees, complex relational constraints, concurrent transactional safety, and enterprise-grade point-in-time recovery (PITR).

- **Logical Schema Isolation:** Inside a single PostgreSQL cluster, each domain module owns a dedicated schema (`auth`, `academic`, `student`, `faculty`, `exam`, `admissions`, `finance`, `campus`, `audit`).
- **Connection Pooling:** Future deployments will place PgBouncer (transaction pooling mode) between FastAPI workers and PostgreSQL to protect database memory during high-concurrency events (admissions, exam results).
- **Read Replicas (Future):** Read-heavy workloads (`analytics_engine`, exam result publication queries) will target a streaming read replica to avoid locking primary OLTP tables.

## 2. Relational Modelling Strategy

1. **Third Normal Form (3NF) Core:** Core institutional entities (Faculties, Departments, Programs, Terms, Students, Enrollments, Courses, Grades, Fee Ledgers) follow strict 3NF to eliminate update anomalies.
2. **Surrogate UUIDv7 / UUIDv4 Primary Keys:** Internal primary keys use UUIDs to prevent sequential enumeration attacks, paired with unique natural institutional codes (e.g., synthetic `enrollment_no`, `course_code`).
3. **Controlled Semi-Structured Metadata:** PostgreSQL `JSONB` is permitted only for non-transactional, extensible attributes (e.g., form metadata or audit diffs) with explicit Pydantic validation prior to write.
4. **Temporal & Soft-Delete Policy:** Core academic, examination, and financial records are **never physically deleted**. Historical state uses explicit `effective_from` / `effective_to` columns or append-only revision rows.

## 3. Data Ownership & Referential Integrity

- **Single Writer per Schema:** Only the owning module's repository layer may execute `INSERT`, `UPDATE`, or `DELETE` on its schema.
- **Database-Enforced Constraints:** `NOT NULL`, `UNIQUE`, `CHECK` (e.g., `marks >= 0 AND marks <= max_marks`), and `FOREIGN KEY` constraints (`ON DELETE RESTRICT` by default) are enforced at the database engine level, never solely in application code.
- **Append-Only Enforcement:** `finance.ledger_entries` and `audit.security_events` disallow `UPDATE` and `DELETE` via database role privileges and triggers.

## 4. Indexing Strategy

- B-Tree composite indexes aligned with real query access patterns (e.g., `(department_id, academic_term_id, student_id)`).
- Partial indexes for active records (e.g., `WHERE status = 'ACTIVE'`).
- GIN indexes only on curated JSONB/full-text columns where measured query plans justify write amplification.
- Zero speculative over-indexing; every production index must be backed by `EXPLAIN ANALYZE` verification in Phase 11.

## 5. Migration Strategy

- All schema changes are managed strictly via versioned **Alembic** migration scripts committed to Git.
- Every migration must define both `upgrade()` and `downgrade()` paths (or document irreversible data transformations).
- Production rollouts follow **expand-and-contract** zero-downtime migrations (add nullable column -> backfill -> switch reads/writes -> enforce constraint -> drop legacy column).
- Manual ad-hoc DDL execution on staging/production databases is prohibited.

## 6. SQLite Prototype Parity & Data Isolation

To support Android/Termux development without running a heavy database daemon:

- Early prototype unit and integration tests run against ephemeral SQLite databases (`:memory:` or temporary files excluded via `.gitignore`) with `PRAGMA foreign_keys = ON;`.
- PostgreSQL-specific features (e.g., `JSONB`, schemas, row-level security) must be abstracted cleanly in SQLAlchemy and verified in CI against a real PostgreSQL container before staging promotion.

## 7. Backup Strategy Summary

- Daily encrypted full logical/physical snapshots (`pg_basebackup` / `pg_dump`) plus continuous WAL archiving for planned RPO `<= 15 minutes`.
- Encrypted off-site copies following the 3-2-1 rule and scheduled automated restore drills. See [Backup and Recovery](../07_OPERATIONS/BACKUP_AND_RECOVERY.md).

## 8. Synthetic Testing Data Policy

- **Absolute Prohibition:** No real student, faculty, or university database dumps may ever be imported into development, test, or prototype environments.
- **Synthetic Generators:** Phase 5 will provide deterministic Python synthetic data generators producing clearly prefixed identifiers (e.g., `SYN-STU-2027-0001`, `syn.student001@example.invalid`) using RFC 2606 reserved domains (`.invalid` / `.example`).
