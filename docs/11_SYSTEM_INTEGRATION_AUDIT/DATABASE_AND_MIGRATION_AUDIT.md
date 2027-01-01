# MSU DI — Database & Migration Audit (Phase 06)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-DB-001` |
| **Audit Scope** | Migrations `V001`–`V005`, `backend/msudi/db/`, Schema & Query Integrity |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Zero schema or migration modifications |

---

## 1. Executive Summary

The MSU DI backend prototype implements a disciplined, modular SQLite-first database layer (`backend/msudi/db/migrations.py`, `881` lines; `backend/msudi/db/connection.py`) spanning **5 versioned migrations (`V001`–`V005`)** that provision **69 physical tables** (`68` domain/system tables + `schema_migrations`) and **15 explicit secondary indexes**. All tables adhere to strict module-prefixed naming conventions (`iam__*`, `academic__*`, `admissions__*`, `finance__*`, `governance__*`, `security__*`, `integration__*`, `ai__*`, etc.) and SQLite-to-PostgreSQL portable data types (`TEXT`, `INTEGER`, `REAL`).

However, the audit identified **four structural gaps** that must be addressed before multi-user staging or PostgreSQL migration:
1. **Unreferenced Schema Tables (`P6-FND-002` — P1):** `5` tables created in `V002`–`V003` have zero service or API route references.
2. **Missing Physical Foreign Keys & Sparse Indexing (`P6-FND-008` — P2):** `64` `*_id` columns lack physical `REFERENCES` constraints, only `15` secondary indexes exist across `69` tables, and `MOD-18` analytics executes correlated subqueries over unindexed foreign-key columns.
3. **Single Shared SQLite Connection Without Serialization (`P6-FND-005` — P2):** `connection.py:23` uses a single `sqlite3.connect(..., check_same_thread=False)` connection without a mutex/pool, risking write contention and `audit_logs` hash-chain race conditions under concurrent ASGI requests.
4. **No Rollback Scripts or Migration Checksums (`P6-FND-012` — P3):** `migrations.py` tracks version numbers in `schema_migrations` without SHA-256 content checksums or `down` migration scripts.

---

## 2. Migration Inventory (`V001`–`V005`)

| Version | Scope | Modules Covered | Key Tables Provisioned | Status |
| :--- | :--- | :--- | :--- | :--- |
| **`V001`** | Core Infrastructure & IAM | Core, `MOD-01` | `schema_migrations`, `audit_logs`, `event_outbox`, `iam__users`, `iam__roles`, `iam__permissions`, `iam__role_permissions`, `iam__user_roles`, `iam__sessions`, `iam__mfa_challenges`, `iam__password_resets`, `iam__api_keys` | Verified |
| **`V002`** | Academic Core | `MOD-02`–`MOD-08` | `academic__faculties`, `academic__departments`, `academic__programs`, `academic__courses`, `academic__student_profiles`, `academic__enrollments`, `admissions__cycles`, `admissions__applications`, `admissions__seat_allotments`, `exam__schedules`, `exam__results`, `finance__fee_structures`, `finance__invoices`, `finance__receipts`, `faculty__profiles`, `faculty__academic_activities`, `lms__courses`, `lms__submissions`, `attendance__records` | Verified (2 unreferenced tables) |
| **`V003`** | Campus Services & Welfare | `MOD-09`–`MOD-16` | `library__items`, `library__loans`, `hostel__rooms`, `hostel__allocations`, `welfare__scholarships`, `welfare__grievances`, `research__projects`, `research__publications`, `helpdesk__tickets`, `helpdesk__notifications`, `events__items`, `events__registrations`, `alumni_placement__alumni`, `alumni_placement__opportunities`, `alumni_placement__applications`, `assets__items`, `assets__maintenance_logs` | Verified (3 unreferenced tables) |
| **`V004`** | Institutional Governance & Infrastructure | `MOD-17`–`MOD-20` | `governance__bodies`, `governance__policies`, `governance__meetings`, `governance__resolutions`, `analytics__snapshots`, `analytics__kpi_targets`, `security__policies`, `security__incidents`, `security__access_reviews`, `integration__clients`, `integration__webhooks`, `integration__webhook_deliveries`, `integration__sync_jobs` | Verified |
| **`V005`** | AI/RAG Knowledge & Telemetry | `SUB-AI-01` | `ai__documents`, `ai__chunks`, `ai__embeddings`, `ai__query_logs`, `ai__sync_runs` | Verified |

---

## 3. Schema Integrity & Referential Analysis

### 3.1 Unreferenced Schema Tables (`P6-FND-002`)
Static AST and SQL string analysis across all `35` Python files in `backend/` confirmed that the following `5` tables are created by migrations but have **zero `SELECT`, `INSERT`, `UPDATE`, or `DELETE` references** in any service, repository, or API handler:

| Table Name | Migration | Owning Module | Impact |
| :--- | :--- | :--- | :--- |
| `finance__fee_structures` | `V002` | `MOD-05` | Fee schedule definitions cannot be configured or queried; invoices rely on ad-hoc amounts. |
| `faculty__academic_activities` | `V002` | `MOD-06` | Faculty research/teaching activity logs are persisted nowhere via API. |
| `welfare__grievances` | `V003` | `MOD-11` | Student grievance filing and tracking workflow has no service/route exposure. |
| `events__registrations` | `V003` | `MOD-14` | Event attendance/RSVP registration is unimplemented despite `events__items` existing. |
| `alumni_placement__alumni` | `V003` | `MOD-15` | Alumni directory records have no CRUD or verification endpoints. |

### 3.2 Foreign Keys & Secondary Indexes (`P6-FND-008`)
- **Physical Foreign Key Coverage:** `64` columns matching `*_id` across `V001`–`V005` do not declare `REFERENCES parent_table(id)`. While SQLite `PRAGMA foreign_keys = ON` is enabled in `connection.py`, missing `REFERENCES` clauses allow orphaned records (e.g., an enrollment pointing to a nonexistent `student_id` or `course_id`) if application-level checks are bypassed.
- **Secondary Index Coverage:** Only `15` explicit secondary indexes exist across `69` tables.
- **Observed Query Bottleneck:** `MOD-18` `department_metrics` (`backend/msudi/modules/institutional_core/services.py:512-527`) executes **3 correlated subqueries per department row** against `academic__programs(department_id)`, `academic__courses(program_id)`, and `academic__student_profiles(program_id)` — none of which currently have secondary indexes. At university scale (`50+` departments, `50,000+` students), this degrades into repeated full-table scans (`O(D * N)`).

### 3.3 SQL Injection & Parameterization Audit
- All SQL statements across `backend/` were scanned for string interpolation (`f"..."`, `.format()`, `%`).
- Exactly `8` f-string `execute()` calls were found, all located in `backend/msudi/modules/institutional_core/services.py`.
- Manual inspection confirmed every single one interpolates **only** a statically constructed `{where}` clause built from allowlisted column expressions with `?` positional parameter binding for all user values.
- **Result:** **0 SQL injection vulnerabilities** detected.

---

## 4. Concurrency, Transactions & Audit Chain Integrity (`P6-FND-005`)

- **Connection Model (`backend/msudi/db/connection.py:23`):** Creates a single shared `sqlite3.connect(db_path, check_same_thread=False)` connection instance attached to `app.db.connection`.
- **Risk Under Concurrent ASGI Execution:** While single-threaded `unittest` execution passes cleanly (`36/36`), FastAPI/Uvicorn with threadpool workers executes synchronous handlers concurrently on the same `sqlite3.Connection` object without a `threading.RLock` or connection pool.
- **Audit Log Hash-Chain Race (`backend/msudi/core/audit.py:72-93`):** `append_audit_log()` reads the latest `entry_hash` (`SELECT entry_hash FROM audit_logs ORDER BY seq DESC LIMIT 1`), computes `SHA-256(prev_hash || payload)`, and inserts the new row without wrapping the read-compute-insert sequence in `BEGIN IMMEDIATE` or a write lock. Under concurrent writes, two transactions can read the same `prev_hash`, causing a fork or broken hash-chain verification (`verify_audit_chain()`).

---

## 5. SQLite-to-PostgreSQL Compatibility Assessment

Reviewed against `docs/04_DATABASE/SQLITE_POSTGRESQL_COMPATIBILITY.md`:
- **Compliant:** UUIDs stored as `TEXT`, ISO-8601 UTC timestamps stored as `TEXT`, booleans as `INTEGER` (`0`/`1`), JSON payloads as `TEXT` (cleanly mappable to `JSONB`), and no SQLite-proprietary `WITHOUT ROWID` or `AUTOINCREMENT` anti-patterns in domain tables.
- **Migration Prerequisites for PostgreSQL:**
  1. Replace `?` placeholders with driver-agnostic parameterization (`psycopg` `%s` or SQLAlchemy Core).
  2. Add physical `REFERENCES` constraints and missing secondary indexes before data migration.
  3. Replace `SQLiteVectorStore` JSON-blob cosine scans with `pgvector` (`HNSW` / `IVFFlat`) for `ai__embeddings`.
  4. Introduce migration checksums and reversible `down` migration scripts (`P6-FND-012`), or adopt Alembic for PostgreSQL staging.
