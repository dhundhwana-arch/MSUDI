# Non-Functional Requirements (NFR) — MSU DI

- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.2.0` (Phase 02 P1 Harmonization — `COR-07`)
- **Date:** `2027-01-01`
- **Status:** Harmonized Specification (Runtime Targets Unverified — Planned; Baseline Not Yet Frozen)

> **Verification Honesty Notice:** All runtime performance, scalability, availability, recovery, and SLO figures below are explicitly designated **`Proposed Design Target — Unverified (Planned)`**. Zero production deployment, load testing, or chaos testing has occurred. Only `NFR-PORT-001` and `NFR-MAINT-001` are currently `Implemented & Tested` for the foundation tooling.

## 1. Baseline Non-Functional Requirements Catalog (Preserved IDs)

| Req ID | Category | Specification | Verification Method | Status |
| :--- | :--- | :--- | :--- | :--- |
| `NFR-SEC-001` | Security | All external traffic encrypted via TLS 1.3; passwords hashed with Argon2id; restricted PII fields encrypted with AES-256-GCM at rest | Security config audit & unit tests | Planned |
| `NFR-SEC-002` | Security | Tamper-evident append-only Tier 1 audit log (`MOD-19` `audit` schema) for auth, RBAC, grade, fee, and administrative mutations | Automated audit-chain integrity tests | Planned |
| `NFR-SEC-003` | Security | OWASP ASVS Level 2 aligned controls: CSRF protection, strict Pydantic schema validation, rate limiting, and zero SQL string concatenation | SAST/DAST & security test suite | Planned |
| `NFR-PERF-001` | Performance | **Proposed Design Target — Unverified (Planned):** P95 API response time `<= 300 ms` for standard authenticated read endpoints under synthetic baseline load | Load/performance test harness | Planned |
| `NFR-SCALE-001` | Scalability | **Proposed Design Target — Unverified (Planned):** Architecture must support `50,000+` synthetic student accounts and burst reads during exam result publication via read replicas/caching | Synthetic load benchmark | Planned |
| `NFR-AVAIL-001` | Availability | **Proposed Design Target — Unverified (Planned):** `99.5%` planned operational availability for core academic services; graceful degradation for non-critical AI/analytics | Availability monitoring & chaos tests | Planned |
| `NFR-REL-001` | Reliability | **Proposed Design Target — Unverified (Planned):** Daily automated encrypted backups with tested restore procedure (`RPO <= 1 hour`, `RTO <= 4 hours` baseline; refined by tier in Section 2) | Scheduled backup-restore drill | Planned |
| `NFR-ACCESS-001` | Accessibility | WCAG 2.1 Level AA compliance for all future web portal pages (semantic HTML, keyboard navigation, ARIA, contrast) | Automated axe/Lighthouse + manual audit | Planned |
| `NFR-L10N-001` | Localization | Full UTF-8 support for English, Gujarati, and Hindi content across APIs, database, and future UI | Multilingual encoding & rendering tests | Planned |
| `NFR-PORT-001` | Portability | Foundation scripts and prototype tests run on Android Termux (Python `3.10+`, stdlib/SQLite) without requiring Docker | Execution on Termux & Linux | Implemented & Tested |
| `NFR-MAINT-001` | Maintainability | Automated repository validation, JSON Schema validation, and modular monolith boundary checks | `tools/project_validator.py` & `unittest` | Implemented & Tested |
| `NFR-PRIV-001` | Privacy | Purpose limitation, data minimization, and PII anonymization (`k >= 5`) prior to `MOD-18` analytics or `SUB-AI-01` RAG indexing | Privacy review & automated PII-leak tests | Planned |

## 2. Three-Tier Institutional SLO Matrix (`COR-07` / `AUD-FND-014`)

To reconcile numeric availability, latency, and recovery targets across `MOD-01`–`MOD-20` and `SUB-AI-01`, MSU DI defines three operational service tiers. **Every numeric figure in this matrix is a `Proposed Design Target — Unverified (Planned)` and requires empirical benchmarking in future implementation phases.**

| Service Tier | Assigned Modules / Subsystems | Availability Target | P95 Read Latency | P95 Write Latency | Recovery Point Objective (RPO) | Recovery Time Objective (RTO) | Verification Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tier 0 — Critical Institutional Core** | `MOD-01` (IAM), `MOD-04` (Exams — peak windows), `MOD-05` (Finance), `MOD-19` (Security/Audit), `MOD-20` (API Gateway & Outbox) | `99.9%` | `<= 200 ms` | `<= 400 ms` | `<= 15 min` | `<= 1 hour` | `Proposed Design Target — Unverified (Planned)` |
| **Tier 1 — Core Academic & Operations** | `MOD-02` (Admissions), `MOD-03` (Academic), `MOD-06` (Attendance), `MOD-07` (Faculty Portal), `MOD-08` (Department), `MOD-09` (Welfare), `MOD-10` (Hostel/Campus), `MOD-11` (Library), `MOD-13` (Notifications) | `99.5%` | `<= 300 ms` | `<= 500 ms` | `<= 1 hour` | `<= 4 hours` | `Proposed Design Target — Unverified (Planned)` |
| **Tier 2 — Standard Services, Analytics & AI** | `MOD-12` (Help Desk), `MOD-14` (Events), `MOD-15` (Research), `MOD-16` (Alumni/Placement), `MOD-17` (Governance), `MOD-18` (Analytics), `SUB-AI-01` (AI/RAG Assistant) | `99.0%` | `<= 500 ms` (`SUB-AI-01` RAG streaming first token `<= 2,500 ms`) | `<= 800 ms` | `<= 4 hours` | `<= 8 hours` | `Proposed Design Target — Unverified (Planned)` |

## 3. Uniform API Error & Observability Baseline

- **Error Contract (`AUD-FND-011`):** Every HTTP error across `MOD-01`–`MOD-20` and `SUB-AI-01` MUST return IETF RFC 9457 (`application/problem+json`) with a unique `correlation_id` and zero raw stack traces or internal SQL details.
- **Correlation Propagation:** Every inbound request entering `MOD-20` receives or propagates an `X-Correlation-ID` (`UUIDv7`), recorded in application logs, Tier 2 domain ledgers, and Tier 1 `MOD-19` audit events.
