# Phase 07B — Staging & PostgreSQL Readiness Plan

- **Project:** MSU DI — MSU Digital Infrastructure
- **Repository:** `https://github.com/dhundhwana-arch/MSUDI`
- **Base Commit:** `d7a3bd505bf68f4f062699a98ca0bd115c5eb226` (Phase 07A Immediate Hardening)
- **Previous Backend Milestone:** `v0.5.0-backend-prototype` (`4583c73`)
- **Frozen Requirements Baseline:** `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`, untouched)
- **Date:** `2027-01-01`

## 1. Objective & Scope Boundary

Phase 07B establishes an evidence-backed **PostgreSQL 15/16+ compatibility layer** and an **isolated, reproducible staging architecture** while resolving or transparently bounding the five Phase 06 audit findings assigned to this phase (`P6-FND-005`, `P6-FND-006`, `P6-FND-008`, `P6-FND-009`, `P6-FND-010`).

Strictly preserved boundaries:
- Zero changes to frozen requirements (`MSU-DI-REQ-BL-2.0.0`) or historical Git tags.
- Zero regressions to zero-dependency Termux/local SQLite execution.
- Zero rewriting of historical migrations `V001`–`V005` (all new indexes delivered in forward-only `V006`).
- Zero real credentials, zero live MSU integrations, zero production readiness claims.

## 2. Finding-to-Remediation Mapping

| Finding ID | Severity | Original Audit Summary | Phase 07B Engineering Action | Target Closure Status |
| :--- | :---: | :--- | :--- | :---: |
| **`P6-FND-005`** | P1 | SQLite single-writer contention & potential `prev_hash` race in `audit__audit_events` under multi-worker concurrency | Added connection-scoped `threading.RLock` (`get_connection_lock`), `PRAGMA busy_timeout=5000`, `timeout=10.0` in `connection.py`; wrapped `record_tier1_audit()` in `audit.py`; verified via 8-worker / 40-event `ThreadPoolExecutor` stress test | **RESOLVED** |
| **`P6-FND-006`** | P2 | FastAPI OpenAPI 3.1 adapter exposed generic untyped endpoints lacking `BearerAuth` security scheme, RFC 9457 error schemas, and module tags | Added `SuccessEnvelope` and `ProblemDetailsResponse` Pydantic models, module tags across all 20 modules + `SUB-AI-01`, RFC 9457 error responses, and `components.securitySchemes.BearerAuth` attached to all protected routes in `fastapi_app.py` | **RESOLVED** |
| **`P6-FND-008`** | P2 | Missing secondary FK indexes across `V002`–`V004` tables and `3` correlated subqueries per row in `MOD-18` `department_metrics()` | Added forward-only `V006` creating `14` secondary FK/analytics indexes; rewrote `MOD-18` `department_metrics()` to pre-aggregated `LEFT JOIN` subqueries verified via `EXPLAIN QUERY PLAN` | **PARTIALLY RESOLVED** *(table-rebuild FK retrofit deferred to PG baseline)* |
| **`P6-FND-009`** | P2 | In-memory ephemeral JWT key ring lost on restart; missing PostgreSQL/staging config abstractions | Added `MSU_DI_JWT_KEYS_JSON` externalized multi-key loading in `config.py`, `security.py`, and `iam_routes.py`; added `MSU_DI_DB_BACKEND`, `MSU_DI_DATABASE_URL`, `MSU_DI_DB_SSL_MODE`, and staging TLS validation | **PARTIALLY RESOLVED** *(live KMS/RS256, Redis, pgvector remain infra prerequisites)* |
| **`P6-FND-010`** | P2 | `IMPLEMENTATION_TRACKER.md` marked all `20` modules `Complete` without distinguishing Full Prototype Cores from Vertical Slices | Added explicit `Implementation Depth` column and Module Depth Register to `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md` | **RESOLVED** |

## 3. Execution Architecture

```mermaid
flowchart TD
    A["Phase 07A Baseline (d7a3bd5)"] --> B["Database Compatibility Layer (postgres_compat.py + V006)"]
    A --> C["Concurrency & Config Hardening (connection.py, audit.py, config.py, security.py)"]
    A --> D["OpenAPI 3.1 Contract Enrichment (fastapi_app.py)"]
    B --> E["Dual-Track CI (.github/workflows/ci.yml)"]
    C --> E
    D --> E
    E --> F["Track 1: SQLite + FastAPI (Local & CI)"]
    E --> G["Track 2: Live PostgreSQL 16 Service Container (CI)"]
```
