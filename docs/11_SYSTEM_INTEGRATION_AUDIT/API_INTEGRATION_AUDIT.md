# MSU DI — API & Integration Audit (Phase 06)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-API-001` |
| **Audit Scope** | Internal Router (`router.py`), FastAPI/OpenAPI Adapter (`fastapi_app.py`), `MOD-20` Integration Hub |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Zero API or routing modifications |

---

## 1. Executive Summary

The MSU DI API layer exposes **97 RESTful routes** under `/api/v1/*` (plus `/health`) via a zero-dependency internal router (`backend/msudi/api/router.py`) bridged to an optional ASGI/OpenAPI adapter (`backend/msudi/api/fastapi_app.py`). Route registration is collision-free (`0` duplicate method+path pairs), error envelopes are consistent, and `MOD-20` provides a structured Integration Hub with API client credentials, HMAC-signed webhook subscriptions, delivery logs, and sync job tracking.

Three API/integration gaps were confirmed during Phase 06:
1. **`P6-FND-002` (P1 — Missing Read Surface on `MOD-02`–`MOD-16`):** Globally, `69` routes are `POST` vs. only `26` `GET` (`1` `PATCH`, `1` `DELETE`). Most `MOD-02`–`MOD-16` vertical slices expose creation/mutation endpoints without corresponding list/detail `GET` endpoints, and `5` database tables have zero route exposure.
2. **`P6-FND-003` (P1 — Unconsumed Outbox Events):** `9` of `11` emitted outbox event types have no active consumer workers, leaving cross-module integrations (e.g., Admissions -> IAM/Academic, Welfare -> Finance) manual rather than event-driven.
3. **`P6-FND-006` (P2 — Generic OpenAPI Contract):** `fastapi_app.py:32-58` dynamically wraps every route as `async def endpoint(request: FastAPIRequest) -> JSONResponse` without Pydantic request/response models or OpenAPI `HTTPBearer` security schemes.

---

## 2. Route Distribution & HTTP Method Breakdown

| HTTP Method | Route Count | Share | Audit Observation |
| :--- | :---: | :---: | :--- |
| **`POST`** | `69` | `71.1%` | Dominates across `MOD-01`–`MOD-20` and `SUB-AI-01` action/create endpoints. |
| **`GET`** | `26` | `26.8%` | Concentrated in `MOD-01`, `MOD-17`–`MOD-20`, `SUB-AI-01`, and `/health`; sparse in `MOD-02`–`MOD-16`. |
| **`PATCH`** | `1` | `1.0%` | Limited partial-update coverage across domain resources. |
| **`DELETE`** | `1` | `1.0%` | Soft-delete/archive semantics preferred, though explicit lifecycle transition routes are sparse in `MOD-02`–`MOD-16`. |
| **Total** | **`97`** | **`100%`** | **0 route collisions; consistent `/api/v1/` versioning prefix.** |

---

## 3. FastAPI / OpenAPI Adapter Assessment (`P6-FND-006`)

Inspected `backend/msudi/api/fastapi_app.py`:
- **Factory Function Name (`P6-FND-001`):** Line `19` defines `def build_fastapi_app(...)`, whereas `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md` Section 5 Option B instructs operators to run `uvicorn backend.msudi.api.fastapi_app:create_fastapi_app --factory`, which fails immediately with `AttributeError`.
- **OpenAPI Schema Completeness (`P6-FND-006`):** Because `fastapi_app.py:32-58` dynamically registers generic `FastAPIRequest -> JSONResponse` closures:
  - `/openapi.json` accurately enumerates all `97` paths and HTTP methods (verified by `test_fastapi_openapi_adapter_end_to_end`).
  - However, `requestBody` schemas, typed `responses` models, query-parameter metadata, and `components.securitySchemes` (`BearerAuth`) are absent.
  - **Impact:** Frontend teams (Next.js/TypeScript) and external integrators cannot auto-generate strongly typed SDK clients or validate payloads interactively in Swagger UI (`/docs`) until Pydantic schemas are attached.

---

## 4. Event Outbox & `MOD-20` Integration Hub Audit (`P6-FND-003`)

### 4.1 Outbox Event Producer vs. Consumer Matrix
| # | Emitted Outbox Event Type | Producer Module | Active Consumer? | Integration Status |
| :---: | :--- | :--- | :---: | :--- |
| 1 | `notifications.helpdesk.ticket_created` | `MOD-13` | **Yes** (`MOD-13` dispatcher) | Active |
| 2 | `notifications.helpdesk.ticket_resolved` | `MOD-13` | **Yes** (`MOD-13` dispatcher) | Active |
| 3 | `admissions.seat.allotted` | `MOD-03` | **No** | Gap (`P6-FND-003`): Should trigger `MOD-01`/`MOD-02` onboarding |
| 4 | `academic.enrollment.created` | `MOD-02` | **No** | Gap (`P6-FND-003`): Should notify `MOD-07` LMS & `MOD-08` Attendance |
| 5 | `finance.receipt.issued` | `MOD-05` | **No** | Gap (`P6-FND-003`): Should notify student & unlock clearance |
| 6 | `welfare.scholarship.sanctioned` | `MOD-11` | **No** | Gap (`P6-FND-003`): Should post credit adjustment in `MOD-05` |
| 7 | `governance.policy.published` | `MOD-17` | **No** | Gap (`P6-FND-003`): Should trigger `SUB-AI-01` incremental re-index |
| 8 | `iam.session.revoked` | `MOD-01` | **No** | Gap (`P6-FND-003`): Audit/security telemetry subscriber |
| 9 | `iam.user.role_revoked` | `MOD-01` | **No** | Gap (`P6-FND-003`): Downstream cache/access invalidation |
| 10 | `iam.user.sessions_revoked_all` | `MOD-01` | **No** | Gap (`P6-FND-003`): Security incident correlation |
| 11 | `notifications.password_reset.requested` | `MOD-01` | **No** | Gap (`P6-FND-003`): Email/SMS delivery worker |

### 4.2 `MOD-20` Integration Hub Controls
- **Verified Capabilities:** Integration client registration with hashed secrets, webhook subscription management, HMAC-SHA256 webhook payload signing, delivery status tracking (`integration__webhook_deliveries`), and sync job audit logs (`integration__sync_jobs`).
- **Missing Production Controls:** Outbound webhook retry backoff queue, dead-letter queue (DLQ) replay worker, and SSRF allowlist validation for webhook target URLs (currently prototype-local dispatch).
