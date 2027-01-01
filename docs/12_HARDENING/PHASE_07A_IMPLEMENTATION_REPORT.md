# MSU DI — Phase 07A Implementation Report

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P7A-IMPL-001` |
| **Baseline Commit** | `5d5b3a2` (`v0.5.0-backend-prototype` + Phase 06 Audit) |
| **Frozen Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (untouched) |
| **Scope Implemented** | `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004`, `P6-FND-007` |

---

## 1. Summary of Changes

All five targeted Phase 06 immediate hardening findings were implemented cleanly without altering `V001`–`V005` database migrations, frozen requirements (`MSU-DI-REQ-BL-2.0.0`), external dependencies, or existing module boundaries. Registered API routes increased from `97` to **`123`** (`46` `GET`, `75` `POST`, `1` `PATCH`, `1` `DELETE`) with **0 route collisions**.

---

## 2. Files Modified & Created

| File | Change Type | Finding(s) Addressed | Technical Summary |
| :--- | :---: | :---: | :--- |
| `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md` | Modified | `P6-FND-001` | Updated Section 5 Option B `uvicorn` command from `create_fastapi_app` to `build_fastapi_app`. |
| `backend/msudi/api/fastapi_app.py` | Modified | `P6-FND-001` | Exported backward-compatible `create_fastapi_app = build_fastapi_app` alias. |
| `backend/msudi/db/connection.py` | Modified | `P6-FND-004` | Added `DatabaseManager.open_readonly_connection()` enforcing a SELECT-only SQLite engine authorizer (`sqlite3.SQLITE_DENY` for all write/DDL ops) plus `mode=ro` URI and `PRAGMA query_only = ON` on file-backed DBs. |
| `backend/msudi/db/seed.py` | Modified | `P6-FND-007` | Seeded `faculty:workspace:read` (`MOD-07`, granted to `FACULTY` & `SYS_ADMIN`) and `placements:apply` (`MOD-16`, granted to `STUDENT`). |
| `backend/msudi/modules/academic_core/services.py` | Modified | `P6-FND-002` | Wired `finance__fee_structures` (`create_fee_structure`, `list_fee_structures`) and `faculty__academic_activities` (`record_activity`, `list_activities`, enriched `get_workspace`), plus `GET` list methods across `MOD-02`–`MOD-08`. |
| `backend/msudi/api/academic_core_routes.py` | Modified | `P6-FND-002`, `P6-FND-007` | Registered new `POST`/`GET` routes for `MOD-02`–`MOD-08` and enforced `required_permission="faculty:workspace:read"` on `GET /api/v1/faculty/me/workspace`. |
| `backend/msudi/modules/campus_services/services.py` | Modified | `P6-FND-002` | Wired `welfare__grievances` (`submit_grievance`, `list_grievances`), `events__registrations` (`register_for_event`, `list_event_registrations`), and `alumni_placement__alumni` (`register_alumni`, `list_alumni`), plus `GET` list methods across `MOD-09`–`MOD-16`. |
| `backend/msudi/api/campus_services_routes.py` | Modified | `P6-FND-002`, `P6-FND-007` | Registered new `POST`/`GET` routes for `MOD-09`–`MOD-16` and enforced `required_permission="placements:apply"` on `POST /api/v1/placements/opportunities/{opportunity_id}/apply`. |
| `backend/msudi/modules/institutional_core/services.py` | Modified | `P6-FND-003`, `P6-FND-004` | Added `IntegrationGatewayService.export_public_ai_sources()` (MOD-20 read-only facade using `open_readonly_connection`) and `IntegrationGatewayService.dispatch_outbox_events()` (idempotent consumer for all `11` emitted outbox event types). |
| `backend/msudi/api/institutional_core_routes.py` | Modified | `P6-FND-003`, `P6-FND-004` | Passed `db_manager=app.db` to `IntegrationGatewayService`, exposed `app.integration_gateway`, and registered `POST /api/v1/integration/outbox/dispatch` (`integration:manage`). |
| `backend/msudi/modules/ai_rag/service.py` | Modified | `P6-FND-004` | Injected `public_source_provider` facade into `AIRagService`; removed all direct SQL queries against `governance__policies` and `events__items` from `sync_public_sources()`. |
| `backend/msudi/api/ai_rag_routes.py` | Modified | `P6-FND-004` | Wired `app.integration_gateway.export_public_ai_sources` into `AIRagService`. |
| `tests/test_phase07a_hardening.py` | Created | All 5 Findings | Added `5` dedicated regression tests covering every acceptance criterion for `P6-FND-001`, `002`, `003`, `004`, and `007`. |
| `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md` | Modified | Governance | Recorded Phase 06 audit (`5d5b3a2`) and Phase 07A hardening closure status. |
| `docs/12_HARDENING/PHASE_07A_*.md` (`4` files) | Created | Governance | Created Phase 07A Remediation Plan, Implementation Report, Regression Test Report, and Findings Closure Register. |

---

## 3. Architectural & Baseline Preservation Verification

- **Frozen Baseline (`MSU-DI-REQ-BL-2.0.0`):** Zero files modified under frozen requirements directories.
- **Database Migrations (`V001`–`V005`):** Zero schema or migration modifications required; all `5` newly wired tables used existing `V002`–`V003` schemas verbatim.
- **Zero New Dependencies:** All corrections run natively on Python 3.10+ standard library (Termux-safe).
