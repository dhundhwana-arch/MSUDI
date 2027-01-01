# MSU DI — Phase 06 Audit Findings Register

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-REG-001` |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Total Findings** | `12` Findings (`0` P0, `4` P1, `6` P2, `2` P3) + `3` Observations (`OBS`) |
| **Overall Verdict** | **`PASS WITH FINDINGS`** (Prototype milestone verified; remediation required prior to staging/production) |

---

## 1. Severity Distribution Summary

| Severity | Count | Finding IDs | Remediation Gate |
| :--- | :---: | :--- | :--- |
| **P0 (Critical Blocker)** | `0` | *None* | — |
| **P1 (High — Functional / Security / Integration Gap)** | `4` | `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004` | Must resolve in **Phase 07A (Immediate Hardening)** before pilot/UI integration |
| **P2 (Medium — Concurrency / Contract / Scale / Docs)** | `6` | `P6-FND-005`, `P6-FND-006`, `P6-FND-007`, `P6-FND-008`, `P6-FND-009`, `P6-FND-010` | Must resolve in **Phase 07B (Staging & PostgreSQL Readiness)** |
| **P3 (Low — Maintainability / Operations)** | `2` | `P6-FND-011`, `P6-FND-012` | Schedule in **Phase 07C (Codebase & Ops Polish)** |
| **OBS (Informational Observation)** | `3` | `P6-OBS-001`, `P6-OBS-002`, `P6-OBS-003` | Tracked for visibility; no defect |

---

## 2. Detailed Findings Register (`P6-FND-001` – `P6-FND-012`)

### `P6-FND-001` — Runbook ASGI Startup Command References Nonexistent Factory Function
- **Finding ID:** `P6-FND-001`
- **Severity:** `P1` (Confirmed Defect)
- **Category:** Operations / Documentation
- **Affected Files / Modules:** `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md` (Section 5 Option B), `backend/msudi/api/fastapi_app.py:19`
- **Evidence:** Runbook Section 5 Option B specifies `uvicorn backend.msudi.api.fastapi_app:create_fastapi_app --factory`, whereas `fastapi_app.py:19` defines `def build_fastapi_app(...)`.
- **Root Cause:** Function naming drift between the Batch 01 FastAPI adapter implementation and the Batch 05 runbook.
- **Risk / Impact:** Developers and administrators following the official runbook encounter an immediate `AttributeError` on server startup.
- **Recommended Fix:** Update the runbook command to `build_fastapi_app`, optionally export a compatibility alias `create_fastapi_app = build_fastapi_app`, and add a CI import smoke test.
- **Target Phase:** Phase 07A (Immediate Hardening)
- **Status:** Open (Read-Only Audit)

### `P6-FND-002` — Five Unreferenced Schema Tables & Missing Read (`GET`) Surface Across `MOD-02`–`MOD-16`
- **Finding ID:** `P6-FND-002`
- **Severity:** `P1` (Confirmed Integration Gap)
- **Category:** Module Completeness / Database & API Integration
- **Affected Files / Modules:** `backend/msudi/db/migrations.py` (`V002`–`V003`), `backend/msudi/modules/academic_core/`, `backend/msudi/modules/campus_services/` (`MOD-02`–`MOD-16`)
- **Evidence:** Static analysis confirmed `5` provisioned tables (`finance__fee_structures`, `faculty__academic_activities`, `welfare__grievances`, `events__registrations`, `alumni_placement__alumni`) have zero SQL/service/route references. Globally, `69` routes are `POST` vs. only `26` `GET` (`1` `PATCH`, `1` `DELETE`).
- **Root Cause:** Batches 02 and 03 implemented write-heavy vertical slices to prove domain persistence without full CRUD/query surfaces.
- **Risk / Impact:** Frontend portals cannot list/display student grievances, fee schedules, event registrations, faculty activities, or alumni profiles without backend expansion.
- **Recommended Fix:** Implement paginated `GET` endpoints and service methods for `MOD-02`–`MOD-16` and expose CRUD workflows for all `5` currently unreferenced tables.
- **Target Phase:** Phase 07A (Immediate Hardening)
- **Status:** Open (Read-Only Audit)

### `P6-FND-003` — Nine of Eleven Emitted Outbox Events Have No Active Consumers
- **Finding ID:** `P6-FND-003`
- **Severity:** `P1` (Confirmed Integration Gap)
- **Category:** Event-Driven Integration / End-to-End Workflows
- **Affected Files / Modules:** `event_outbox`, `MOD-01`, `MOD-02`, `MOD-03`, `MOD-05`, `MOD-11`, `MOD-17`, `MOD-20`
- **Evidence:** `11` distinct outbox event types are emitted across modules, but only `2` (`notifications.helpdesk.ticket_created`, `notifications.helpdesk.ticket_resolved`) are actively consumed (`MOD-13`). Critical lifecycle events (`admissions.seat.allotted`, `welfare.scholarship.sanctioned`, `governance.policy.published`, `notifications.password_reset.requested`, `finance.receipt.issued`, `academic.enrollment.created`, and `iam.*` revocation events) remain unconsumed.
- **Root Cause:** Outbox emission was implemented uniformly across modules, while consumer workers beyond `MOD-13` were deferred out of prototype scope.
- **Risk / Impact:** Cross-module workflows (Admissions -> IAM/Academic onboarding, Scholarship -> Finance ledger credit, Policy publication -> AI re-index) require manual orchestration and `event_outbox` accumulates unprocessed rows.
- **Recommended Fix:** Implement an idempotent outbox dispatcher (`MOD-20` / background worker) with handlers for the remaining `9` event types and dead-letter tracking.
- **Target Phase:** Phase 07A (Immediate Hardening)
- **Status:** Open (Read-Only Audit)

### `P6-FND-004` — `SUB-AI-01` Shares Writable Database Connection & Directly Queries Domain Tables
- **Finding ID:** `P6-FND-004`
- **Severity:** `P1` (Confirmed Architectural / Security Boundary Gap)
- **Category:** AI Security / Architectural Isolation (`FR-AI-001`)
- **Affected Files / Modules:** `backend/msudi/modules/ai_rag/service.py` (`sync_public_sources`)
- **Evidence:** `SUB-AI-01` operates on the shared writable `app.db.connection` and directly executes `SELECT` queries against `governance__policies` and `events__items` rather than using a DB-enforced read-only connection (`mode=ro`) or a `MOD-20` read-only service facade.
- **Root Cause:** Convenience reuse of the monolithic prototype `Database` instance during Batch 05.
- **Risk / Impact:** Violates defense-in-depth for `FR-AI-001`; while application code is currently read-only for non-AI tables, a future bug or code injection in `ai_rag` could mutate core university tables.
- **Recommended Fix:** Route cross-module reads in `sync_public_sources` through a `MOD-20` read-only facade and enforce a separate `mode=ro` SQLite connection (and `SELECT`-only PostgreSQL role in staging/production) for non-AI tables.
- **Target Phase:** Phase 07A (Immediate Hardening)
- **Status:** Open (Read-Only Audit)

### `P6-FND-005` — Unsynchronized Shared SQLite Connection & `audit_logs` Hash-Chain Concurrency Race
- **Finding ID:** `P6-FND-005`
- **Severity:** `P2` (Confirmed Concurrency Risk)
- **Category:** Reliability / Security Integrity
- **Affected Files / Modules:** `backend/msudi/db/connection.py:23`, `backend/msudi/core/audit.py:72-93`
- **Evidence:** `connection.py:23` opens a single shared `sqlite3.connect(..., check_same_thread=False)` without a lock/pool, and `audit.py:72-93` reads `prev_hash` and inserts the next `audit_logs` row without `BEGIN IMMEDIATE` serialization.
- **Root Cause:** Prototype designed and tested for single-threaded `unittest` execution.
- **Risk / Impact:** Concurrent FastAPI/Uvicorn worker threads can raise SQLite locking errors or read identical `prev_hash` values, breaking `verify_audit_chain()`.
- **Recommended Fix:** Guard SQLite writes with a `threading.RLock` + `BEGIN IMMEDIATE` for `audit_logs` in the prototype, and migrate to PostgreSQL connection pooling with advisory/row locking for staging.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-006` — Generic FastAPI/OpenAPI Wrapper Lacks Pydantic Models & Security Schemes
- **Finding ID:** `P6-FND-006`
- **Severity:** `P2` (Confirmed API Contract Gap)
- **Category:** API Integration / Developer Experience
- **Affected Files / Modules:** `backend/msudi/api/fastapi_app.py:32-58`
- **Evidence:** Dynamic route wrapping binds every endpoint to a generic `FastAPIRequest -> JSONResponse` closure with no Pydantic request/response schemas or OpenAPI `HTTPBearer` security definitions.
- **Root Cause:** Minimal-dependency bridge built to expose the internal router without duplicating schema definitions in Batch 01.
- **Risk / Impact:** Prevents automated frontend TypeScript SDK generation and interactive Swagger UI (`/docs`) payload validation.
- **Recommended Fix:** Attach declarative Pydantic request/response schemas and `HTTPBearer` OpenAPI security metadata to route descriptors.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-007` — Missing Explicit RBAC Permission Guards on Two Authenticated Domain Routes
- **Finding ID:** `P6-FND-007`
- **Severity:** `P2` (Confirmed Authorization Boundary Gap)
- **Category:** IAM / Least-Privilege Authorization
- **Affected Files / Modules:** `backend/msudi/modules/academic_core/routes.py`, `backend/msudi/modules/campus_services/routes.py`
- **Evidence:** `GET /api/v1/faculty/me/workspace` and `POST /api/v1/placements/opportunities/{opportunity_id}/apply` enforce `auth_required=True` without explicit RBAC permission checks (`faculty:workspace:read`, `placements:apply`).
- **Root Cause:** Route definitions relied on authentication presence rather than explicit role-scoped permission strings.
- **Risk / Impact:** Any authenticated user regardless of role (e.g., student calling faculty workspace, or faculty/admin submitting placement applications) can invoke these routes.
- **Recommended Fix:** Require `faculty:workspace:read` and `placements:apply` permissions on the respective routes, seed them in `MOD-01` default role mappings, and add negative RBAC tests.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-008` — Missing Physical Foreign Keys (`64` Columns), Sparse Indexing (`15` Indexes), and Unindexed Analytics Subqueries
- **Finding ID:** `P6-FND-008`
- **Severity:** `P2` (Confirmed Database / Query Gap)
- **Category:** Database Integrity & Query Performance
- **Affected Files / Modules:** `backend/msudi/db/migrations.py` (`V001`–`V005`), `backend/msudi/modules/institutional_core/services.py:512-527`
- **Evidence:** `64` `*_id` columns lack physical `REFERENCES` constraints; only `15` secondary indexes exist across `69` tables; `MOD-18` `department_metrics` runs `3` correlated subqueries per department row over unindexed `academic__programs(department_id)`, `academic__courses(program_id)`, and `academic__student_profiles(program_id)`.
- **Root Cause:** Rapid schema prototyping prioritized portable DDL over exhaustive referential constraints and query-plan tuning.
- **Risk / Impact:** Potential orphaned rows if service checks are bypassed, plus `O(D * N)` full-table scan degradation in analytics as data grows.
- **Recommended Fix:** Add migration `V006` introducing secondary indexes on high-cardinality FK columns, rewrite `department_metrics` using `LEFT JOIN` + `GROUP BY`, and enforce physical `REFERENCES` in the PostgreSQL schema.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-009` — In-Memory JWT Keys / Rate Limiter & `O(N)` Python Vector Scan
- **Finding ID:** `P6-FND-009`
- **Severity:** `P2` (Confirmed Prototype Security / Scale Limit)
- **Category:** Security Architecture & Scalability
- **Affected Files / Modules:** `backend/msudi/core/security.py:105-119`, `backend/msudi/modules/ai_rag/providers.py:92-132`
- **Evidence:** HS256 rotating keys and login rate-limit buckets are stored in Python process memory; `SQLiteVectorStore.search()` deserializes JSON embeddings and computes cosine similarity via a full-table Python scan.
- **Root Cause:** Intentional zero-dependency prototype design for Termux/local execution.
- **Risk / Impact:** Process restarts invalidate active sessions and reset brute-force lockouts; multi-worker deployment is unsafe; AI retrieval latency grows linearly with corpus size.
- **Recommended Fix:** Adopt KMS-backed RS256/EdDSA signing keys, Redis-backed rate limiting, and `pgvector` (`HNSW`) for staging/production while retaining the local adapter for offline dev/CI.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-010` — Implementation Tracker Labels `WS-05` as `"Complete (20/20 Modules)"` Without Depth Distinction
- **Finding ID:** `P6-FND-010`
- **Severity:** `P2` (Confirmed Documentation Framing Gap)
- **Category:** Governance & Traceability
- **Affected Files / Modules:** `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md`
- **Evidence:** `WS-05` is marked `"Complete (20/20 Modules)"` without distinguishing full prototype cores (`MOD-01`, `MOD-17`–`20`, `SUB-AI-01`) from vertical slices (`MOD-02`–`16`).
- **Root Cause:** Milestone tracker summarized batch completion rather than per-module SRS FR coverage depth.
- **Risk / Impact:** Stakeholders may misinterpret prototype vertical slices as full production-complete SRS implementations.
- **Recommended Fix:** Add an explicit **Implementation Depth** column (`Full Prototype Core` vs. `Vertical Slice`) and link open Phase 06 findings.
- **Target Phase:** Phase 07B (Staging & PostgreSQL Readiness)
- **Status:** Open (Read-Only Audit)

### `P6-FND-011` — Monolithic Multi-Module Service Files Lack Dedicated Repository Layer Outside `MOD-01`
- **Finding ID:** `P6-FND-011`
- **Severity:** `P3` (Confirmed Maintainability Improvement)
- **Category:** Code Architecture & Maintainability
- **Affected Files / Modules:** `backend/msudi/modules/institutional_core/services.py` (`1,318` lines), `academic_core/services.py` (`607` lines), `campus_services/services.py` (`412` lines)
- **Evidence:** Only `MOD-01` separates SQL access into `repository.py`; `MOD-02`–`MOD-20` mix business logic and inline SQL across 3 large multi-module service files.
- **Root Cause:** Accelerated batch delivery prioritized rapid cross-module prototyping over per-module repository decomposition.
- **Risk / Impact:** Increases cognitive load, merge-conflict probability, and SQLite-to-PostgreSQL dialect refactoring effort.
- **Recommended Fix:** Extract per-module packages (`repository.py` + `service.py` + `routes.py`) incrementally during PostgreSQL migration.
- **Target Phase:** Phase 07C (Codebase & Ops Polish)
- **Status:** Open (Read-Only Audit)

### `P6-FND-012` — Migration Runner Lacks Rollback (`down`) Scripts and SHA-256 Checksum Verification
- **Finding ID:** `P6-FND-012`
- **Severity:** `P3` (Confirmed Operational Improvement)
- **Category:** Database Operations
- **Affected Files / Modules:** `backend/msudi/db/migrations.py` (`881` lines)
- **Evidence:** `schema_migrations` records applied version numbers only, without storing migration-content SHA-256 checksums or supporting reversible `down` migrations.
- **Root Cause:** Minimalist forward-only prototype runner.
- **Risk / Impact:** Silent edits to already-applied migrations would go undetected, and staging deployment rollbacks require manual SQL recovery.
- **Recommended Fix:** Record SHA-256 checksums in `schema_migrations` and adopt reversible migrations (or Alembic) before staging cutover.
- **Target Phase:** Phase 07C (Codebase & Ops Polish)
- **Status:** Open (Read-Only Audit)

---

## 3. Informational Observations (`P6-OBS-001` – `P6-OBS-003`)

- **`P6-OBS-001` (Phase 01 Baseline Continuity):** Preserved Phase 01 open P2 findings (`AUD-FND-012`, `015`/`COR-08` deferred, `016`) and `2` observations (`AUD-FND-018`, `019`) remain cleanly tracked and untouched across all Batches 01–05.
- **`P6-OBS-002` (Absence of Load / Concurrency Benchmarks):** Zero automated concurrency or load benchmarks exist yet (`36/36` tests are single-threaded functional/security tests); a benchmark suite and staging PostgreSQL environment are required before any SLO or production-readiness sign-off.
- **`P6-OBS-003` (CI Log Visibility vs. Local Reproduction):** Unauthenticated GitHub Actions API confirmed `completed / success` across all jobs and steps on Run #1 (`53130784271` / `164526591796`), while raw step stdout requires authenticated GitHub view; exact `36/36` (`0` skipped) execution was independently reproduced in the Phase 06 sandbox (Python 3.11 + FastAPI/httpx), and Termux stdlib-only execution reproduced `35` passed / `1` skipped (`test_fastapi_openapi_adapter_end_to_end`).
