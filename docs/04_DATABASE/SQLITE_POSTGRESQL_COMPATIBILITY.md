# SQLite Prototype & PostgreSQL Compatibility Strategy — MSU DI

- **Project:** MSU DI (MSU Digital Infrastructure)
- **Frozen Requirements Baseline:** `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`)
- **Workstream:** `WS-02` (Database Engineering)
- **Date:** `2027-01-01`

> **Engineering Honesty Notice:** SQLite and PostgreSQL are **not** automatically interchangeable. MSU DI uses SQLite `3.35+` for zero-daemon Termux/local prototyping while preserving a documented, tested migration path to PostgreSQL `15+` for future server deployments.

## 1. Tested Compatibility & Explicit Dialect Differences

| Capability | SQLite Prototype (`backend/msudi/db/`) | PostgreSQL `15+` Target (Future Server) | Migration & Compatibility Rule |
| :--- | :--- | :--- | :--- |
| **Logical Schema Isolation (`21` Schemas)** | Table prefix `<schema>__<plural_table>` (e.g., `iam__users`, `audit__audit_events`) via `db/registry.py` | Native PostgreSQL schemas (`iam.users`, `audit.audit_events`) | All SQL queries reference canonical names through `physical_table_name(schema, table, dialect)`. |
| **Primary Keys (`UUIDv7` RFC 9562)** | `TEXT` (`36`-char lowercase hyphenated UUIDv7) | Native `UUID` (`16` bytes) | Application generates RFC 9562 UUIDv7 in `core/ids.py`; zero DB extensions required. |
| **Timestamps** | UTC ISO-8601 `TEXT` (`YYYY-MM-DDTHH:MM:SS.ffffffZ`) | `TIMESTAMPTZ` | Lexicographically sortable in SQLite; parsed/formatted strictly in UTC. |
| **Decimal / Currency (`MOD-05`, `MOD-06`)** | Exact stringified `Decimal` / integer minor units | `NUMERIC(12, 2)` / `NUMERIC(5, 2)` | Floating-point (`REAL`/`FLOAT`) strictly prohibited for currency and attendance percentages. |
| **JSON Metadata** | `TEXT` (`*_json` columns) | `JSONB` with GIN indexes | Serialized canonically with `sort_keys=True`. |
| **Concurrency & Locking** | Single-writer WAL mode (suitable for Termux & unit/integration tests) | MVCC multi-writer cluster + read replicas | Do not extrapolate SQLite write throughput to PostgreSQL production SLOs. |
| **Row-Level Security (RLS)** | Enforced in application service/repository layer | Application layer + optional PostgreSQL RLS policies | Server-side ABAC checks (`academic_faculty_id`, `department_id`) remain mandatory in both engines. |

## 2. Backup, Restore & Integrity Verification

- Local SQLite prototype backups use `sqlite3.Connection.backup()` (`backend/msudi/db/backup.py`) with SHA-256 verification and `PRAGMA integrity_check;` on restore, verified by automated tests in `tests/test_core_and_database.py`.
- Future PostgreSQL deployments will use `pg_dump`/`pg_basebackup` + WAL archiving with encrypted off-host storage (`docs/07_OPERATIONS/BACKUP_AND_RECOVERY.md`).
