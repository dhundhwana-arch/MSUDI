# PostgreSQL 15/16+ Compatibility Assessment

- **Target Database Engine:** PostgreSQL `15` / `16+` (verified in CI against `postgres:16-alpine`)
- **Local Development Engine:** SQLite `3.x` (zero-dependency Termux/desktop preserved)
- **Compatibility Module:** `backend/msudi/db/postgres_compat.py`

## 1. Dialect & Schema Compatibility Matrix

| Feature / Construct | SQLite Prototype Implementation | PostgreSQL 15/16+ Equivalent | Translation / Handling Mechanism | Status |
| :--- | :--- | :--- | :--- | :---: |
| **Auto-incrementing PK** | `INTEGER PRIMARY KEY AUTOINCREMENT` (`audit__audit_events.seq_id`) | `BIGSERIAL PRIMARY KEY` | `translate_sqlite_ddl_to_postgres()` regex translation | **Verified** |
| **Session Pragmas** | `PRAGMA foreign_keys = ON;`, `PRAGMA journal_mode = WAL;`, `PRAGMA busy_timeout = 5000;` | Native FK enforcement, MVCC, `lock_timeout` / `statement_timeout` | Stripped automatically by `translate_sqlite_ddl_to_postgres()` | **Verified** |
| **UUID Primary Keys** | `TEXT PRIMARY KEY` (RFC 9562 `UUIDv7` strings) | `TEXT PRIMARY KEY` (portable across both engines; native `UUID` optional in v1.0) | Identical DDL across `V001`–`V006` | **Verified** |
| **Timestamps** | `TEXT NOT NULL` (ISO-8601 UTC `YYYY-MM-DDTHH:MM:SSZ`) | `TEXT NOT NULL` (portable; `TIMESTAMPTZ` upgrade path documented) | Identical DDL across `V001`–`V006` | **Verified** |
| **JSON Payloads** | `TEXT` serialized JSON | `TEXT` (portable; `JSONB` upgrade path for staging analytics) | Identical DDL across `V001`–`V006` | **Verified** |
| **CHECK Constraints** | `CHECK (is_mock_only = 1)`, `CHECK (k_anonymity_threshold >= 5)`, `CHECK (is_published = 1)` | Native PostgreSQL `CHECK` constraints | Preserved verbatim | **Verified** |
| **Bind Parameters** | Qmark (`?`) | Pyformat (`%s`) for `psycopg` v3 | `translate_qmark_to_pyformat()` quote-aware parser | **Verified** |
| **Secondary Indexes** | `V006` (`14` `CREATE INDEX IF NOT EXISTS`) | Native PostgreSQL B-Tree `CREATE INDEX IF NOT EXISTS` | Executed directly in `apply_postgres_migrations()` | **Verified** |
| **Read-Only AI Access** | SQLite `file:<path>?mode=ro` (`DatabaseManager.open_readonly_connection`) | Dedicated `MSU_DI_READONLY_DATABASE_URL` (`msudi_ai_ro` role with `SELECT`-only grants) | Configured in `AppConfig.readonly_database_url` | **Designed & Configured** |
| **Vector Search (`SUB-AI-01`)** | Deterministic local sparse embeddings | `pgvector` extension (`HNSW` index) | Replaceable `VectorStore` interface in `ai_rag/providers.py` | **Deferred to Staging Infra** |
| **Row-Level Security (RLS)** | Application-layer RBAC + scope filters | PostgreSQL `ENABLE ROW LEVEL SECURITY` policies | Planned for staging database role provisioning | **Deferred to Staging Infra** |

## 2. Known Dialect Gaps & Mitigations

1. **Historical Foreign Key Constraints (`P6-FND-008`):** Migrations `V001`–`V005` were intentionally frozen without table rebuilds. While `V006` adds `14` secondary B-Tree indexes covering high-traffic foreign-key and analytics join paths, adding missing physical `REFERENCES` clauses to early SQLite tables without data loss requires either SQLite table recreation or a dedicated PostgreSQL cutover migration (`V007` when transitioning exclusively to PostgreSQL).
2. **Audit Chain Serialization (`P6-FND-005`):** On SQLite, `record_tier1_audit()` uses a process-wide connection-scoped `threading.RLock` plus `PRAGMA busy_timeout = 5000`. In multi-instance PostgreSQL staging deployments, concurrent audit writes across containers MUST additionally acquire a PostgreSQL advisory lock (`SELECT pg_advisory_xact_lock(hashtext('msudi_tier1_audit_chain'))`) inside the transaction before reading `MAX(seq_id)`.
3. **Boolean Representation:** SQLite stores booleans as `INTEGER` (`0`/`1`), which PostgreSQL accepts identically in `INTEGER` columns (`CHECK (col IN (0, 1))`). No boolean type mismatch occurs during `V001`–`V006` migration execution.
