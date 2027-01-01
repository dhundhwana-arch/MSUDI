# Phase 07B — Findings Closure Register

- **Audit Baseline:** Phase 06 Full System Integration & Architecture Audit (`5d5b3a2`)
- **Phase 07A Prior Closures:** `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004`, `P6-FND-007` (all **RESOLVED** in `d7a3bd5`)
- **Phase 07B Target Findings:** `P6-FND-005`, `P6-FND-006`, `P6-FND-008`, `P6-FND-009`, `P6-FND-010`

## 1. Phase 07B Closure Table

| Finding ID | Severity | Status After Phase 07B | Concrete Code / Doc Evidence | Automated Verification | Residual Scope (If Partial) |
| :--- | :---: | :---: | :--- | :--- | :--- |
| **`P6-FND-005`** | P1 | **RESOLVED** | `backend/msudi/db/connection.py` (connection-scoped `RLock`, `busy_timeout=5000`, `timeout=10.0`), `backend/msudi/core/audit.py` (`record_tier1_audit` wrapped in `get_connection_lock`) | `test_p6_fnd_005_multithreaded_audit_chain_serialization` (`40` concurrent events across `8` threads; `valid=True`, `checked_count=40`) | Multi-container PostgreSQL staging requires `pg_advisory_xact_lock` (documented in `POSTGRESQL_COMPATIBILITY_ASSESSMENT.md`) |
| **`P6-FND-006`** | P2 | **RESOLVED** | `backend/msudi/api/fastapi_app.py` (`SuccessEnvelope`, `ProblemDetailsResponse`, RFC 9457 error responses, module tags, `components.securitySchemes.BearerAuth` on protected routes) | `test_p6_fnd_006_openapi_security_scheme_and_problem_details` + `test_fastapi_openapi_adapter_end_to_end` | None for prototype OpenAPI contract |
| **`P6-FND-008`** | P2 | **PARTIALLY RESOLVED** | `backend/msudi/db/migrations.py` (forward-only `V006` with `14` secondary FK/analytics indexes), `backend/msudi/modules/institutional_core/services.py` (`MOD-18` `department_metrics` rewritten to pre-aggregated `LEFT JOIN`s) | `test_p6_fnd_008_v006_indexes_idempotency_and_mod18_query_plan` (`14/14` indexes verified + `EXPLAIN QUERY PLAN` check) | Retrofitting physical `REFERENCES` clauses onto frozen `V001`–`V005` SQLite tables requires table rebuilds and is deferred to PostgreSQL baseline cutover |
| **`P6-FND-009`** | P2 | **PARTIALLY RESOLVED** | `backend/msudi/core/config.py` (`MSU_DI_JWT_KEYS_JSON`, `MSU_DI_DB_BACKEND`, `MSU_DI_DATABASE_URL`, `MSU_DI_DB_SSL_MODE`), `backend/msudi/core/security.py` (`additional_keys`), `backend/msudi/api/iam_routes.py` | `test_p6_fnd_009_externalized_jwt_keys_persist_across_restart` + `test_staging_postgresql_config_requires_ssl_dsn` | Live KMS/RS256 signing, Redis cluster rate limiting, and `pgvector` HNSW remain external staging/production infrastructure prerequisites |
| **`P6-FND-010`** | P2 | **RESOLVED** | `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md` (`Implementation Depth` column + Section 2 Module Depth Register separating Full Prototype Cores from Vertical Slices) | `tools/project_validator.py --strict-clean` | None |

## 2. Cumulative Phase 06 Findings Posture (`12` Total Findings)

| Status | Count | Finding IDs |
| :--- | :---: | :--- |
| **RESOLVED** | `8` | `P6-FND-001`, `P6-FND-002`, `P6-FND-003`, `P6-FND-004`, `P6-FND-005`, `P6-FND-006`, `P6-FND-007`, `P6-FND-010` |
| **PARTIALLY RESOLVED (Infra-Bounded)** | `2` | `P6-FND-008`, `P6-FND-009` |
| **DEFERRED (P3 / Out of Phase 07 Scope)** | `2` | `P6-FND-011`, `P6-FND-012` |
