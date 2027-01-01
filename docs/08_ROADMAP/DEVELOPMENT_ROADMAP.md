# Development Roadmap — MSU DI

This 13-phase roadmap sequences MSU DI from independent engineering foundation (`v1.0.0`) through modular prototype development to independent technical evaluation. Each phase specifies dependencies, deliverables, and objective exit criteria.

> **Important:** Phases 4–13 are **`Planned`** (not yet implemented). No institutional production deployment occurs without formal university authorization.

---

## Phase Overview

| Phase | Name | Current Status | Depends On | Primary Exit Gate |
|---|---|---|---|---|
| **01** | Research | Partially Implemented (Baseline Complete; Ongoing) | None | Research methodology, source verification, and open questions established |
| **02** | Requirements | Implemented (v1.0.0 Baseline) | Phase 01 | Master SRS, FR/NFR catalogs, roles, RTM, and JSON Schema validated |
| **03** | Architecture | Implemented (v1.0.0 Baseline) | Phase 02 | System, App, API, Integration architectures & ADRs reviewed |
| **04** | Authentication | Planned | Phases 02–03 | Working Argon2id auth, rotating sessions, RBAC/ABAC, TOTP MFA & tests |
| **05** | Database | Planned | Phases 03–04 | Alembic migrations, SQLite/PostgreSQL parity, synthetic data generator |
| **06** | Core Backend | Planned | Phases 04–05 | FastAPI modular monolith core (Academic, Student, Faculty, Audit, Notify) |
| **07** | Frontend | Blocked (Awaiting Owner UI/UX Spec) | Phases 03, 06 + Owner Design | Next.js/TS/Tailwind PWA implementing owner-supplied UI/UX & WCAG AA |
| **08** | Portals | Planned | Phases 06–07 | Domain workflows for Exam, Admissions, Finance, Library, Hostel, Welfare, Analytics |
| **09** | AI | Planned | Phases 06, 08 | Isolated multilingual (EN/GU/HI) citation-backed RAG service (zero PII) |
| **10** | Cybersecurity | Planned | Phases 04–09 | SAST/DAST, STRIDE verification, SoD negative tests, audit-chain verification |
| **11** | Testing | Planned | Phases 04–10 | Full integration, accessibility, and synthetic load test reports |
| **12** | Deployment | Planned | Phases 10–11 | Reproducible Docker/Linux staging deployment, monitoring, verified restore drill |
| **13** | Technical Evaluation | Planned (Institutional Collaboration Requires Authorization) | Phase 12 | Independent architect audit package & readiness dossier for formal review |

---

## Detailed Phase Breakdown

### Phase 01 — Research (`Partially Implemented` — Ongoing)
- **Deliverables:** `docs/09_RESEARCH/*`, public-domain university workflow analysis, open-source SIS/ERP pattern review.
- **Exit Criteria:** Clear separation between verified public facts and synthetic modeling assumptions; zero unauthorized institutional data.

### Phase 02 — Requirements (`Implemented` — Baseline v1.0.0)
- **Deliverables:** `docs/02_REQUIREMENTS/*`, `schemas/requirements.schema.json`.
- **Exit Criteria:** Every requirement has a unique ID, status, priority, acceptance criteria, and RTM entry; schema parses cleanly.

### Phase 03 — Architecture (`Implemented` — Baseline v1.0.0)
- **Deliverables:** `docs/03_ARCHITECTURE/*`, `docs/04_DATABASE/*`, `docs/05_SECURITY/*`.
- **Exit Criteria:** Modular monolith boundaries, PostgreSQL strategy, STRIDE threat model, and ADRs 001–007 internally consistent and validated.

### Phase 04 — Authentication (`Planned`)
- **Dependencies:** Phases 02–03.
- **Deliverables:** `identity_auth` and `audit_log` FastAPI modules, Argon2id hashing, JWT + rotating refresh tokens, scoped RBAC middleware, TOTP MFA, automated security tests.
- **Exit Criteria:** 100% pass on auth, MFA, token-reuse revocation, and unauthorized-access (`401`/`403`) test suites on Termux and CI.

### Phase 05 — Database (`Planned`)
- **Dependencies:** Phases 03–04.
- **Deliverables:** SQLAlchemy models, Alembic migrations for core schemas, deterministic synthetic data generator (`SYN-*`), CI PostgreSQL migration test.
- **Exit Criteria:** Clean `upgrade`/`downgrade` cycles on SQLite and PostgreSQL with foreign-key and append-only ledger constraints verified.

### Phase 06 — Core Backend (`Planned`)
- **Dependencies:** Phases 04–05.
- **Deliverables:** FastAPI modules for Academic Structure, Student Lifecycle, Faculty Services, University Circulars, and Mock Notification Adapter with OpenAPI 3.1 contract.
- **Exit Criteria:** All core API endpoints pass contract, validation, and RBAC boundary tests.

### Phase 07 — Frontend (`Blocked` — Pending Owner UI/UX Specification)
- **Dependencies:** Phase 06 + Owner-provided approved UI/UX visual design (colors, layouts, typography, navigation).
- **Deliverables:** Next.js + TypeScript + Tailwind CSS PWA scaffold, OpenAPI-generated typed client, `en`/`gu`/`hi` i18n wiring, WCAG 2.1 AA landmarks.
- **Exit Criteria:** Frontend builds cleanly, authenticates securely against backend prototype, and passes automated accessibility checks.

### Phase 08 — Portals (`Planned`)
- **Dependencies:** Phases 06–07.
- **Deliverables:** Examination (3-stage SoD), Admissions, Immutable Finance Ledger (mock payment adapter), Library, Hostel, Student Welfare, and Anonymized Analytics modules.
- **Exit Criteria:** End-to-end synthetic user journeys pass for all modeled roles without cross-tenant data leakage.

### Phase 09 — AI (`Planned`)
- **Dependencies:** Phases 06, 08.
- **Deliverables:** Isolated RAG indexing pipeline for public/synthetic circulars and syllabi, multilingual query support (English, Gujarati, Hindi), mandatory citation enforcement, automated PII exclusion filter.
- **Exit Criteria:** RAG evaluation suite verifies citation accuracy, refusal on unsupported queries, and zero Tier-3/Tier-4 PII ingestion.

### Phase 10 — Cybersecurity (`Planned`)
- **Dependencies:** Phases 04–09.
- **Deliverables:** Automated SAST (`bandit`), dependency audit (`pip-audit`), secret scanning, STRIDE threat-control verification matrix, audit-chain integrity verifier.
- **Exit Criteria:** Zero open Critical/High vulnerabilities; all STRIDE mitigations mapped to passing automated tests.

### Phase 11 — Testing (`Planned`)
- **Dependencies:** Phases 04–10.
- **Deliverables:** Full regression suite, WCAG 2.1 AA audit report, synthetic load-test report against `NFR-PERF-001` targets.
- **Exit Criteria:** Actual measured test results published honestly in repository; all critical defects resolved.

### Phase 12 — Deployment (`Planned`)
- **Dependencies:** Phases 10–11.
- **Deliverables:** Server-side Dockerfiles/Compose, reverse-proxy TLS configuration, Prometheus/health monitoring, automated PostgreSQL backup and tested restore drill.
- **Exit Criteria:** Clean staging deployment on synthetic data with documented successful restore drill.

### Phase 13 — Technical Evaluation (`Planned` — Collaboration `Requires Institutional Authorization`)
- **Dependencies:** Phase 12.
- **Deliverables:** Executive architecture brief, independent reviewer evaluation guide, security & privacy audit dossier.
- **Exit Criteria:** Independent technical review completed; formal written institutional authorization required before any university pilot or live integration.
