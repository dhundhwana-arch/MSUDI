# MSU DI — Phase 07A Remediation Plan (Immediate Hardening)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P7A-PLAN-001` |
| **Baseline Commit** | `5d5b3a2` (`v0.5.0-backend-prototype` + Phase 06 Audit) |
| **Frozen Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Targeted Scope** | `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004`, `P6-FND-007` (zero unrelated scope expansion) |

---

## 1. Internal Remediation Mapping

| Finding | Confirmed Root Cause | Affected Files | Required Fix | Verification |
| :--- | :--- | :--- | :--- | :--- |
| **`P6-FND-001`** (P1) | Factory function naming drift (`create_fastapi_app` in runbook vs `build_fastapi_app` in `fastapi_app.py:19`). | `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md`, `backend/msudi/api/fastapi_app.py` | Update runbook Section 5 Option B to `build_fastapi_app` and export backward-compatible `create_fastapi_app = build_fastapi_app` alias. | `test_01_p6_fnd_001_runbook_and_fastapi_factory_alignment` |
| **`P6-FND-002`** (P1) | Batches 02–03 prioritized write-heavy vertical slices, leaving `5` tables unreferenced and `MOD-02`–`MOD-16` without `GET` read endpoints. | `backend/msudi/modules/academic_core/services.py`, `backend/msudi/api/academic_core_routes.py`, `backend/msudi/modules/campus_services/services.py`, `backend/msudi/api/campus_services_routes.py` | Wire `POST` + `GET` for all `5` tables (`finance__fee_structures`, `faculty__academic_activities`, `welfare__grievances`, `events__registrations`, `alumni_placement__alumni`) and add `GET` list endpoints across `MOD-02`–`MOD-16`. | `test_02_p6_fnd_002_five_tables_wired_and_read_endpoints_zero_collisions` |
| **`P6-FND-003`** (P1) | Outbox consumer workers beyond `MOD-13` were deferred out of prototype scope, leaving `9/11` event types unconsumed. | `backend/msudi/modules/institutional_core/services.py`, `backend/msudi/api/institutional_core_routes.py` | Implement idempotent `IntegrationGatewayService.dispatch_outbox_events()` covering all `11` emitted event types via `POST /api/v1/integration/outbox/dispatch`. | `test_03_p6_fnd_003_outbox_dispatcher_consumes_all_11_event_types_idempotently` |
| **`P6-FND-004`** (P1) | `SUB-AI-01` reused the shared writable `app.db.connection` and executed direct SQL against `governance__policies` and `events__items`. | `backend/msudi/db/connection.py`, `backend/msudi/modules/institutional_core/services.py`, `backend/msudi/api/institutional_core_routes.py`, `backend/msudi/modules/ai_rag/service.py`, `backend/msudi/api/ai_rag_routes.py` | Add `DatabaseManager.open_readonly_connection()` (`mode=ro` + `PRAGMA query_only=ON` + SELECT-only SQLite authorizer), expose `MOD-20` `export_public_ai_sources()`, and remove all direct domain-table SQL from `ai_rag/service.py`. | `test_04_p6_fnd_004_sub_ai_01_readonly_facade_and_db_isolation` |
| **`P6-FND-007`** (P2) | Two domain routes relied on `auth_required=True` instead of explicit least-privilege RBAC permission strings. | `backend/msudi/db/seed.py`, `backend/msudi/api/academic_core_routes.py`, `backend/msudi/api/campus_services_routes.py` | Seed `faculty:workspace:read` (`FACULTY`, `SYS_ADMIN`) and `placements:apply` (`STUDENT`), and enforce them on the respective routes. | `test_05_p6_fnd_007_explicit_rbac_guards_reject_unauthorized_roles` |

---

## 2. Detailed Per-Finding Remediation Specifications

### `P6-FND-001` (Severity: P1 — Operations / Documentation)
- **Original Audit Evidence:** Runbook Section 5 Option B instructed `uvicorn backend.msudi.api.fastapi_app:create_fastapi_app --factory`, causing `AttributeError` against `fastapi_app.py:19` (`build_fastapi_app`).
- **Affected Modules:** FastAPI HTTP Adapter (`WS-04`), Developer/Admin Runbook (`WS-11`).
- **Proposed Technical Correction:** Correct the runbook command to `build_fastapi_app` and export `create_fastapi_app = build_fastapi_app` as a backward-compatible alias.
- **Regression Risks:** Low — alias preserves compatibility for any external script referencing the legacy name.
- **Acceptance Criteria:** Runbook specifies `build_fastapi_app`; both symbols reference the same callable; FastAPI adapter test passes.

### `P6-FND-002` (Severity: P1 — Module & Schema Integration)
- **Original Audit Evidence:** `5` provisioned tables (`finance__fee_structures`, `faculty__academic_activities`, `welfare__grievances`, `events__registrations`, `alumni_placement__alumni`) had zero SQL/service/route references; `MOD-02`–`MOD-16` lacked `GET` endpoints.
- **Affected Modules:** `MOD-02`–`MOD-16` (`academic_core`, `campus_services`).
- **Proposed Technical Correction:** Implement `POST` + `GET` service methods and routes for all `5` tables, enrich `FacultyPortalService.get_workspace()` with `academic_activities`, and add `GET` list endpoints across `MOD-02`–`MOD-16`.
- **Regression Risks:** Potential route collisions or SQL column typos against `V002`–`V003` schemas.
- **Acceptance Criteria:** Zero route collisions across all routes; live `POST` + `GET` roundtrips pass for all `5` tables; all new `GET` endpoints return `200 OK`; zero unreferenced tables remain among the `5`.

### `P6-FND-003` (Severity: P1 — Event-Driven Integration)
- **Original Audit Evidence:** `9` of `11` emitted outbox event types had no active consumer workers.
- **Affected Modules:** `MOD-20` Integration Gateway, `MOD-13` Notifications, `MOD-01`/`02`/`03`/`05`/`09`/`12`/`17` producers.
- **Proposed Technical Correction:** Add `IntegrationGatewayService.dispatch_outbox_events()` and `POST /api/v1/integration/outbox/dispatch` (`integration:manage`) to idempotently process all `11` event types, create local notifications where applicable (`INSERT OR IGNORE`), log Tier-1 `MOD-20` audit events, and mark rows `DISPATCHED`.
- **Regression Risks:** Duplicate notification creation on replay or interference with `MOD-13` `process_outbox_notifications`.
- **Acceptance Criteria:** All `11` event types transition `PENDING -> DISPATCHED`; `remaining_pending == 0`; second invocation dispatches `0` events (strict idempotency); existing `MOD-13` tests remain green.

### `P6-FND-004` (Severity: P1 — AI Security / Architectural Isolation)
- **Original Audit Evidence:** `backend/msudi/modules/ai_rag/service.py:308-347` directly executed `SELECT` on `governance__policies` and `events__items` using the shared writable `app.db.connection`.
- **Affected Modules:** `WS-02` DB Manager, `MOD-20` Integration Gateway, `SUB-AI-01` (`ai_rag`).
- **Proposed Technical Correction:** Add `DatabaseManager.open_readonly_connection()` with engine-level SELECT-only SQLite authorizer (`mode=ro` + `PRAGMA query_only=ON` for file-backed DBs), expose `IntegrationGatewayService.export_public_ai_sources()`, and inject that read-only facade into `AIRagService.sync_public_sources()`.
- **Regression Risks:** Breaking `:memory:` tests if separate URI connections were attempted on in-memory SQLite.
- **Acceptance Criteria:** Zero direct references to `governance__policies` or `events__items` in `ai_rag/service.py`; `open_readonly_connection()` blocks `INSERT`/`UPDATE`/`DELETE` on both `:memory:` and file-backed DBs; `POST /api/v1/ai/index/sync` succeeds via `MOD-20` facade.

### `P6-FND-007` (Severity: P2 — IAM / Least-Privilege Authorization)
- **Original Audit Evidence:** `GET /api/v1/faculty/me/workspace` and `POST /api/v1/placements/opportunities/{opportunity_id}/apply` enforced `auth_required=True` without explicit RBAC permissions.
- **Affected Modules:** `MOD-01` IAM Seed, `MOD-07` Faculty Portal, `MOD-16` Placements.
- **Proposed Technical Correction:** Seed `faculty:workspace:read` (granted to `FACULTY`, `SYS_ADMIN`) and `placements:apply` (granted to `STUDENT`), and require them on the respective routes.
- **Regression Risks:** Breaking existing Batch 02/03 tests if role mappings omitted the new permissions.
- **Acceptance Criteria:** `STUDENT` denied (`403`) on faculty workspace; `FACULTY` and `SYS_ADMIN` denied (`403`) on placement apply; authorized roles succeed (`200`/`201`); all existing tests remain green.
