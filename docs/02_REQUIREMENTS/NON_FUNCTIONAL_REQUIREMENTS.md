# Non-Functional Requirements Catalog — MSU DI

Non-functional requirements (NFRs) define the measurable engineering quality attributes of MSU DI. All performance and availability numbers below are **design targets (`Planned`)** and must not be interpreted as measured benchmarks until verified by executed load tests.

## 1. Security (`NFR-SEC`)

- **`NFR-SEC-001` — Encryption Standards** (`Priority: Critical` | `Status: Planned`)
  - All external and internal service-to-service traffic must use TLS 1.3 (minimum TLS 1.2 where constrained). Restricted database fields and backups must be encrypted using AES-256-GCM.
- **`NFR-SEC-002` — Tamper-Evident Audit Logging** (`Priority: Critical` | `Status: Planned`)
  - All authentication events, RBAC changes, grade mutations, financial ledger entries, and administrative overrides must emit structured, append-only audit logs with actor ID, timestamp (UTC), action, target resource, and correlation ID.
- **`NFR-SEC-003` — Input Validation & OWASP Alignment** (`Priority: Critical` | `Status: Planned`)
  - All API inputs must be validated against strict Pydantic schemas; parameterized queries (ORM/bound parameters) are mandatory to prevent SQL injection; API responses must enforce security headers and strict CORS policies.

## 2. Performance & Scalability (`NFR-PERF`, `NFR-SCALE`)

- **`NFR-PERF-001` — API Latency Targets** (`Priority: High` | `Status: Planned`)
  - Target P95 response latency `<= 300 ms` for standard transactional read endpoints and `<= 600 ms` for write endpoints under baseline synthetic concurrency.
- **`NFR-SCALE-001` — Peak Event Resilience** (`Priority: High` | `Status: Planned`)
  - Architecture must support read-heavy traffic spikes (such as exam result publication or admission merit release) via caching, read replicas, or service extraction without degrading core transactional integrity.

## 3. Reliability & Availability (`NFR-AVAIL`, `NFR-REL`)

- **`NFR-AVAIL-001` — Operational Availability Target** (`Priority: High` | `Status: Planned`)
  - Target `99.5%` planned availability for core academic portals in future institutional deployment, excluding scheduled maintenance windows.
- **`NFR-REL-001` — Recoverability Targets** (`Priority: High` | `Status: Planned`)
  - Planned Recovery Point Objective (RPO) `<= 15 minutes` via PostgreSQL WAL archiving and planned Recovery Time Objective (RTO) `<= 4 hours` for core database restoration.

## 4. Accessibility & Localization (`NFR-ACCESS`, `NFR-L10N`)

- **`NFR-ACCESS-001` — WCAG 2.1 Level AA** (`Priority: High` | `Status: Planned`)
  - All future web interfaces must meet WCAG 2.1 Level AA standards, including keyboard navigation, screen-reader semantics, and accessible form validation.
- **`NFR-L10N-001` — Multilingual Readiness** (`Priority: Medium` | `Status: Planned`)
  - Full UTF-8 support across database, API, and UI layers for English, Gujarati (`gu`), and Hindi (`hi`) content, notices, and AI/RAG queries.

## 5. Portability, Maintainability & Privacy (`NFR-PORT`, `NFR-MAINT`, `NFR-PRIV`)

- **`NFR-PORT-001` — Mobile / Termux Development Compatibility** (`Priority: High` | `Status: Implemented & Tested`)
  - Foundation scripts, schemas, and automated unit tests must run using standard Python 3 on Android Termux without requiring Docker, x86-only binaries, or paid services.
- **`NFR-MAINT-001` — Automated Structural Verification** (`Priority: High` | `Status: Implemented & Tested`)
  - Repository structure, required files, non-empty documents, JSON schemas, and Markdown integrity must be continuously verifiable via `tools/project_validator.py`.
- **`NFR-PRIV-001` — Privacy by Design & DPDP Readiness** (`Priority: Critical` | `Status: Planned`)
  - Enforce data minimization, explicit purpose tagging, automated log PII redaction, and strict separation between operational PII tables and analytics/AI pipelines.
