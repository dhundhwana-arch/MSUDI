# MSU DI — Phase 06 Full System Integration & Architecture Audit Plan

- **Project:** MSU DI — MSU Digital Infrastructure (*ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*)
- **Project Owner & Developer:** Divyesh Bambhaniya
- **Repository:** `https://github.com/dhundhwana-arch/MSUDI`
- **Audited Commit SHA:** `4583c7397e1d10a1fc71063aeabec5d01d92c1b0` (`origin/main`)
- **Audited Backend Milestone Tag:** `v0.5.0-backend-prototype` (tag object `1e5b52a33d1f5b239a7c64f2979b63a90f0d1d20`)
- **Frozen Requirements Baseline:** `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`, commit `901df971dc747e16af4068539174490613dde0ba`)
- **Audit Mode:** **STRICTLY READ-ONLY AUDIT** — zero modifications to application source code, database migrations, tests, CI workflow, or frozen requirements.

## 1. Audit Objectives

1. Verify structural, architectural, and dependency integrity of the modular-monolith backend across `MOD-01` through `MOD-20` and `SUB-AI-01`.
2. Trace actual executable code paths for all four institutional lifecycles (Student, Faculty, Administrative, and Student Services) using synthetic data only.
3. Audit database migrations `V001`–`V005`, referential integrity, SQLite/PostgreSQL parity, and index coverage.
4. Assess IAM, RBAC, MFA, Separation of Duties, audit hash-chain integrity, secret handling, PII redaction, and `SUB-AI-01` read-only RAG isolation.
5. Verify API contract consistency, GitHub Actions CI execution evidence, documentation accuracy, and performance/concurrency risks prior to any UI or deployment phase.

## 2. Scope & Evidence Boundaries

| Boundary | Policy Applied in Phase 06 |
| :--- | :--- |
| **Source Code & Migrations** | Read-only static AST inspection + local in-memory synthetic unit test execution (`python3 -B`) |
| **Frozen Baseline (`MSU-DI-REQ-BL-2.0.0`)** | Preserved 100% untouched; historical tags `v1.0.0`, `v1.1.0-mod02`, `v2.0.0-requirements-baseline`, `v0.5.0-backend-prototype` untouched |
| **Live Systems & Real Data** | Zero access to real MSU systems; 100% synthetic test fixtures only |
| **Claim Verification Rule** | Every finding backed by exact file path, code reference, or reproducible command output; confirmed defects separated from suspected risks |

## 3. Audit Execution Methodology & Deliverables Map

```mermaid
flowchart LR
    IN["Inputs: Commit 4583c73 + Baseline v2.0.0 + CI Run 53130784271"] --> A1["Static AST & Route Audit"]
    IN --> A2["Schema V001-V005 & FK Audit"]
    IN --> A3["Security, IAM & SUB-AI-01 Audit"]
    IN --> A4["Workflow, Docs & CI Audit"]
    A1 --> REG["PHASE_06_AUDIT_FINDINGS_REGISTER.md"]
    A2 --> REG
    A3 --> REG
    A4 --> REG
    REG --> FINAL["PHASE_06_FINAL_AUDIT_REPORT.md"]
```

| # | Audit Document | Primary Focus |
| :---: | :--- | :--- |
| 01 | `PHASE_06_AUDIT_PLAN.md` | Scope, governance rules, methodology, and evidence standards |
| 02 | `SYSTEM_ARCHITECTURE_ASSESSMENT.md` | Modular monolith boundaries, import graph, Mermaid dependency map, coupling |
| 03 | `MODULE_INTEGRATION_MATRIX.md` | 10-dimension audit of all 20 domains (`MOD-01`–`MOD-20`) |
| 04 | `END_TO_END_WORKFLOW_AUDIT.md` | Code-path trace of Student, Faculty, Admin, and Student Services lifecycles |
| 05 | `DATABASE_AND_MIGRATION_AUDIT.md` | `V001`–`V005`, `69` tables, `15` indexes, FKs, SQLite vs PostgreSQL compatibility |
| 06 | `IAM_SECURITY_AUDIT.md` | Auth, scrypt, TOTP MFA, JWT, RBAC/SoD, SQL parameterization, audit chain |
| 07 | `AI_RAG_SECURITY_AUDIT.md` | `SUB-AI-01` ingestion, RBAC retrieval, citations, PII, prompt/doc injection, EN/GU |
| 08 | `API_INTEGRATION_AUDIT.md` | `97` routes, HTTP methods, RFC 9457, OpenAPI adapter, outbox & integration contracts |
| 09 | `TESTING_AND_CI_AUDIT.md` | `36` unit tests, validator, GitHub Actions Run `53130784271`, coverage gaps |
| 10 | `DOCUMENTATION_CONSISTENCY_AUDIT.md` | Cross-check of SRS, Tracker, Runbook (`build_fastapi_app` defect), and code |
| 11 | `PERFORMANCE_RELIABILITY_ASSESSMENT.md` | Query patterns, N+1 subqueries, SQLite concurrency, `O(N)` vector scan, benchmarks |
| 12 | `PHASE_06_AUDIT_FINDINGS_REGISTER.md` | Full P0/P1/P2/P3/OBS register (`P6-FND-001` through `P6-OBS-003`) |
| 13 | `PHASE_06_FINAL_AUDIT_REPORT.md` | Executive summary, overall verdict (`PASS WITH FINDINGS`), and Phase 07 roadmap |
