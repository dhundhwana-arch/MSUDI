# MSU DI — Phase 07A Findings Closure Register

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P7A-CLOSE-001` |
| **Target Findings** | `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004`, `P6-FND-007` |
| **Deferred / Out-of-Scope Phase 06 Findings** | `P6-FND-005`, `006`, `008`, `009`, `010` (Phase 07B); `P6-FND-011`, `012` (Phase 07C) |

---

## 1. Phase 07A Finding Closure Matrix

| Finding ID | Orig. Sev | Closure Status | Verification Evidence | Remaining Prototype Caveats |
| :--- | :---: | :---: | :--- | :--- |
| **`P6-FND-001`** | **P1** | **`RESOLVED`** | Runbook Section 5 Option B updated to `build_fastapi_app`; `create_fastapi_app = build_fastapi_app` alias exported; verified by `test_01_p6_fnd_001_runbook_and_fastapi_factory_alignment` + `test_fastapi_openapi_adapter_end_to_end`. | None. |
| **`P6-FND-002`** | **P1** | **`RESOLVED`** | All `5` previously unreferenced tables (`finance__fee_structures`, `faculty__academic_activities`, `welfare__grievances`, `events__registrations`, `alumni_placement__alumni`) wired with `POST` + `GET` endpoints; `15` `GET` list endpoints added across `MOD-02`–`MOD-16` (`123` total routes, `0` collisions); verified by `test_02_p6_fnd_002_five_tables_wired_and_read_endpoints_zero_collisions`. | Pagination/filtering on `MOD-02`–`MOD-16` list endpoints can be extended in Phase 07B alongside Pydantic OpenAPI models (`P6-FND-006`). |
| **`P6-FND-003`** | **P1** | **`RESOLVED`** | `MOD-20` `POST /api/v1/integration/outbox/dispatch` (`IntegrationGatewayService.dispatch_outbox_events`) idempotently consumes all `11` emitted outbox event types, emits local in-app notifications (`INSERT OR IGNORE`), and writes Tier-1 `MOD-20` audit logs; verified by `test_03_p6_fnd_003_outbox_dispatcher_consumes_all_11_event_types_idempotently`. | Local prototype dispatcher is triggered on-demand via API; production staging will require an automated background worker + dead-letter queue retry policy. |
| **`P6-FND-004`** | **P1** | **`RESOLVED`** | `ai_rag/service.py` now has zero direct SQL queries to `governance__policies` or `events__items`; reads flow through `MOD-20` `export_public_ai_sources()` backed by `DatabaseManager.open_readonly_connection()` (`mode=ro` + `PRAGMA query_only=ON` + SELECT-only SQLite authorizer); verified on both `:memory:` and file-backed SQLite DBs by `test_04_p6_fnd_004_sub_ai_01_readonly_facade_and_db_isolation`. | When migrating to PostgreSQL (Phase 07B), provision a dedicated `SELECT`-only PostgreSQL database role for the `MOD-20` AI export facade. |
| **`P6-FND-007`** | **P2** | **`RESOLVED`** | Seeded `faculty:workspace:read` (`FACULTY`, `SYS_ADMIN`) and `placements:apply` (`STUDENT`); enforced on `GET /api/v1/faculty/me/workspace` and `POST /api/v1/placements/opportunities/{opportunity_id}/apply`; verified by negative cross-role `403` tests in `test_05_p6_fnd_007_explicit_rbac_guards_reject_unauthorized_roles`. | None. |

---

## 2. Out-of-Scope Phase 06 Findings (Unchanged — Scheduled for Phase 07B / 07C)

The following findings were intentionally left untouched in Phase 07A to prevent scope creep:
- **Phase 07B (Staging & PostgreSQL Readiness):** `P6-FND-005` (SQLite concurrency / `audit_logs` write serialization), `P6-FND-006` (Pydantic OpenAPI schemas), `P6-FND-008` (physical FKs, secondary indexes, `MOD-18` query tuning), `P6-FND-009` (KMS JWT keys, Redis rate limiting, `pgvector`), `P6-FND-010` (tracker depth framing), `P6-OBS-002` (concurrency/load benchmarks).
- **Phase 07C (Codebase & Ops Polish):** `P6-FND-011` (per-module `repository.py` extraction), `P6-FND-012` (migration checksums & `down` scripts).
