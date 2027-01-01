# MSU DI — MODULE 20: INTEGRATION, INTEROPERABILITY & API GATEWAY MANAGEMENT SPECIFICATION

> **Independent Research, Planning & Honesty Notice:** MSU DI (MSU Digital Infrastructure) is an independent research, planning, and prototype-development project contextualized for The Maharaja Sayajirao University of Baroda. This specification is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. All integration scenarios, external provider adapters, and test fixtures described herein operate strictly in **100% synthetic mock mode** during research and prototype phases. Zero live university systems, government portals, payment gateways, or real personal records have been accessed, probed, or connected. Any future live external connection requires formal written institutional authorization, security review, and privacy sign-off.

## 1. Document Control

| Attribute | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Project Tagline** | ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE. |
| **Module Identifier** | `MOD-20` — Integration, Interoperability & API Gateway Management |
| **Development ID** | `MSU-DI-DEV-020` |
| **Series Position** | Final Module (`20 of 20`) in the MSU DI Functional Requirements Specification Series |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` |
| **Document Version** | `1.1.0` (Phase 02 Harmonized — `COR-01`/`COR-03`/`COR-04`) |
| **Document Status** | Baseline Requirements Specification (`Planned` — Design Phase) |
| **Effective Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (branch `main`) |
| **Target Schema** | `integration` logical schema (PostgreSQL `15+` primary; SQLite `3.35+` local Termux parity) |
| **Primary Dependencies** | `MOD-01` (IAM), `MOD-13` (Notifications), `MOD-17` (Governance), `MOD-18` (Analytics), `MOD-19` (Security, Privacy & Audit), plus all domain modules `MOD-02`–`MOD-16` and isolated `SUB-AI-01` (`ai_rag_service`) |
| **UI/UX Status** | Strictly deferred — zero UI mockups, visual designs, color palettes, wireframes, or frontend code specified |

## 2. Executive Summary

`MOD-20` (**Integration, Interoperability & API Gateway Management**) completes the 20-module MSU DI requirements specification series by defining the central API gateway, internal module-to-module contract governance, asynchronous event-driven interoperability plane, Anti-Corruption Layer (ACL) for external connectors, outbound webhook delivery engine, declarative data-transformation pipeline, and integration resilience/observability framework.

Rather than forcing premature microservices sprawl, `MOD-20` is explicitly engineered to uphold `ADR-001` (**Modular Monolith First**): within the primary Python/FastAPI Modular Monolith, modules communicate through versioned, JSON-serializable internal contracts and transactional outbox events with zero direct cross-schema database access, while isolated services (such as `ai_rag_service`, `notification_service`, and future high-scale read workloads) and authorized external systems traverse the unified API Gateway and ACL connector boundaries.

Key deliverables defined in this specification:
- **100 Functional Requirements (`FR-INT-001`–`FR-INT-100`)** spanning gateway routing, rate limiting, OpenAPI `3.1.1` contract lifecycle, internal interoperability, event outbox/DLQ, external ACL connectors, signed webhooks, data transformation, circuit breaking, security/privacy, observability, developer catalog, and local Termux parity.
- **39 Conceptual Data Entities (`ENT-INT-01`–`ENT-INT-39`)** in the `integration` logical schema with strict zero-duplication of operational domain tables and zero plaintext secret storage.
- **50 Conceptual REST API Endpoints** (`/api/v1/integration/*`) across 18 functional categories with RFC 9457 error envelopes, W3C Trace Context propagation, and least-privilege scopes.
- **28 End-to-End Workflows (`WF-INT-01`–`WF-INT-28`)**, **12 Architecture & Lifecycle Mermaid Diagrams**, **12 Non-Functional Requirements (`NFR-INT-01`–`NFR-INT-12`)**, and complete **20-Module Ownership, Dependency, Event, and Traceability Matrices**.

## 3. Purpose and Vision

| Objective ID | Purpose & Strategic Objective | Measurable Verification Target |
| :--- | :--- | :--- |
| `OBJ-INT-01` | Provide a single, secure, standards-based API Gateway ingress and contract enforcement boundary for all 20 MSU DI modules. | `100%` of external/partner APIs routed through `MOD-20` with TLS 1.3, `MOD-01` auth, rate limits, and RFC 9457 errors. |
| `OBJ-INT-02` | Enforce strict Modular Monolith boundaries (`ADR-001`) so modules collaborate via versioned contracts and events with zero cross-schema SQL coupling. | `ModuleOwnershipRegistry` covers `MOD-01`–`MOD-20`; CI contract checks block unregistered cross-module dependencies. |
| `OBJ-INT-03` | Isolate all external integrations behind typed Anti-Corruption Layer (ACL) adapters defaulting to `SYNTHETIC_ONLY` mock mode until formally authorized. | `0` live external calls in prototype/test mode; `100%` external connectors require dual-control `AUTHORIZED` promotion. |
| `OBJ-INT-04` | Guarantee resilient, observable, and auditable asynchronous interoperability via transactional outbox, idempotent consumers, circuit breakers, DLQ replay, and `MOD-19` audit trails. | Zero silent message loss under broker faults; `<= 5s` emergency kill-switch propagation; full `correlation_id` tracing. |

## 4. Institutional Context and Interoperability Problem Statement

A comprehensive public state university ecosystem like The Maharaja Sayajirao University of Baroda spans dozens of faculties, institutes, administrative offices, examination divisions, hostels, libraries, research centers, placement cells, and external regulatory touchpoints (e.g., Academic Bank of Credits, National Academic Depository, DigiLocker, AISHE, scholarship portals, payment gateways, and messaging providers). Without a disciplined interoperability layer, large university platforms routinely suffer from five structural failures:

1. **Tight Database Coupling & Shadow Scripts:** Ad-hoc scripts reading across module tables break whenever a schema evolves and bypass authorization and audit controls.
2. **Inconsistent API Contracts & Silent Breaking Changes:** Undocumented endpoints, ad-hoc error formats, and unannounced schema changes break mobile clients, portals, and partner integrations.
3. **Vendor Lock-In & Brittle External Integrations:** Embedding payment, SMS, or legacy ERP vendor SDKs directly inside core academic or finance logic makes provider replacement expensive and spreads vendor outages into core student workflows.
4. **Cascading Outages During University Peaks:** Annual admission deadlines, fee payment cutoffs, and exam result releases create extreme traffic spikes (`10x–50x` baseline) where one slow external dependency or bulk analytics job can exhaust threads and take down critical academic services.
5. **Uncontrolled Personal Data Leakage & Shadow Credentials:** Hardcoded API keys, unverified webhooks, and unredacted data exports create severe security and DPDP Act 2023 compliance risks.

`MOD-20` eliminates these structural risks by centralizing gateway enforcement, contract registries, event mediation, ACL adapters, resilience patterns, and telemetry while preserving strict domain ownership across `MOD-01`–`MOD-19`.

## 5. Module Scope — In Scope vs. Out of Scope

| Dimension | Strictly In Scope (`MOD-20`) | Explicitly Out of Scope (Owned Elsewhere) |
| :--- | :--- | :--- |
| **API Gateway & Routing** | Centralized ingress routing, TLS termination, token/scope verification (via `MOD-01` keys), rate limiting, quotas, CORS, payload guardrails, RFC 9457 error normalization, W3C Trace Context propagation. | User login UI, password hashing, MFA enrollment, and identity lifecycle (`MOD-01`). |
| **Contracts & Schemas** | OpenAPI `3.1.1` registry, JSON Schema `2020-12` registry, automated breaking-change detection, URI versioning, deprecation/Sunset headers, `ModuleOwnershipRegistry`. | Authoring domain business logic inside `MOD-02`–`MOD-19`. |
| **Internal Interoperability** | Typed internal service contracts (`IN_PROCESS` / `HTTP_INTERNAL`), transactional outbox relay, event catalog, at-least-once dispatcher, deduplication ledgers, DLQ & replay, SSE push streams. | Domain database schemas (`admissions`, `academic`, `exam`, `finance`, `hr`, `research`, etc.). |
| **External Connectors & Webhooks** | Anti-Corruption Layer (ACL) connector registry, `SYNTHETIC_ONLY` mock adapters, inbound signature verification, outbound signed webhooks with SSRF defense and backoff, declarative `DataMappingSpec`, batch jobs, reconciliation. | Executing live unapproved connections to real university/government systems; storing raw PCI card/PAN/CVV data; executing direct payment ledger accounting (`MOD-09`). |
| **Resilience & Observability** | Retry policies, retry budgets, per-dependency circuit breakers, bulkheads, peak traffic shaping, golden-signals metrics, structured JSON logs, distributed traces, integration incidents. | Enterprise security incident case management, vulnerability scanning, immutable master audit store, and privacy DSAR governance (`MOD-19`); BI dashboards and predictive analytics (`MOD-18`). |
| **UI / Visual Design** | Machine-readable API catalog endpoints and developer documentation contracts. | Any UI mockups, portal screen layouts, color themes, wireframes, or frontend code. |

## 6. Architectural Alignment with MSU DI Repository Baseline

`MOD-20` directly operationalizes the repository's existing architectural decisions (`docs/03_ARCHITECTURE/`):

| Repository Baseline Document | Governing Principle / Decision | How `MOD-20` Implements & Enforces It |
| :--- | :--- | :--- |
| `ARCHITECTURE_DECISIONS.md` (`ADR-001`) | **Modular Monolith First** — single deployable Python/FastAPI backend with strict module boundaries; isolate only `ai_rag_service`, `notification_service`, and heavy read workloads. | `InternalServiceContract` supports `IN_PROCESS` typed `Protocol` bindings inside the monolith and `HTTP_INTERNAL` for isolated services, preventing premature microservices while preserving clean extraction paths (`FR-INT-024`, `FR-INT-028`). |
| `ARCHITECTURE_DECISIONS.md` (`ADR-002`) | **Python `3.11+` + FastAPI + Pydantic** with native OpenAPI `3.1` generation and Termux compatibility. | Native Pydantic/JSON Schema `2020-12` validation, FastAPI router registration, and zero-external-broker local Termux prototype mode (`FR-INT-016`, `FR-INT-100`). |
| `ARCHITECTURE_DECISIONS.md` (`ADR-003`) | **PostgreSQL `15+` primary + SQLite `3.35+` local parity**. | Logical `integration` schema with standard SQL types, transactional outbox table, and SQLite-compatible unit/contract testing. |
| `API_ARCHITECTURE.md` | HTTPS (TLS 1.3), URI major versioning (`/api/v1/<domain>/<resource>`), plural kebab-case nouns, OpenAPI 3.1 CI breaking-change checks, `{data, meta}` pagination. | Enforced automatically via `FR-INT-001`, `FR-INT-016`–`FR-INT-020`, and `FR-INT-088`. |
| `INTEGRATION_ARCHITECTURE.md` | Anti-Corruption Layer (`Protocol` interfaces), strict synthetic mock-adapter-only prototype policy, explicit written authorization before any live external connection. | Enforced via `ExternalConnector` (`authorization_status = SYNTHETIC_ONLY` default), `ConnectorApprovalRecord` SoD gate, and `SyntheticMockAdapter` suite (`FR-INT-037`–`FR-INT-045`). |

## 7. Cross-Module Numbering & AI Services Boundary Reconciliation

During mandatory repository inspection, a historical naming evolution was identified across earlier planning artifacts and must be documented transparently without modifying any existing files:

- In `docs/01_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (line 191), `MOD-20` was initially titled *"Integration Hub, Analytics & AI Services"*.
- As the 20-module specification series matured, **Analytics & Institutional Intelligence** was separated into its own dedicated specification (`MOD-18`), **Security, Privacy & Audit Management** became `MOD-19`, and several earlier specifications (`MOD-14` through `MOD-19`) referenced `MOD-20` when referring to the **AI University Assistant / AI Services & Integration** layer.
- Under the finalized 20-module baseline (`MSU-DI-DEV-020`), `MOD-20` is definitively **Integration, Interoperability & API Gateway Management**.
- Consistent with `docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md`, the **AI/RAG Assistant (`ai_rag_service`)** operates as an **isolated downstream service** that integrates with core MSU DI modules (`MOD-03`, `MOD-04`, `MOD-06`, `MOD-11`, `MOD-14`, `MOD-15`, `MOD-16`, `MOD-18`) strictly through `MOD-20`'s API Gateway, scoped read-only contracts, rate limits, PII redaction rules, and `MOD-19` audit trails (`FR-INT-027`). This reconciliation is formally tracked in Section 40 (`ASM-INT-01`) and Section 42 (`ORQ-INT-001`).

## 8. Stakeholders, Actors and Roles

| Role / Actor | Primary Responsibilities in `MOD-20` | Key Permissions | Separation of Duties (SoD) Constraint |
| :--- | :--- | :--- | :--- |
| **Platform API Architect** | Defines API standards, reviews OpenAPI `3.1.1` contracts, governs breaking changes and `ModuleOwnershipRegistry`. | `integration:contracts:approve`, `integration:schemas:write` | Cannot self-approve contracts they authored (`FR-INT-070`). |
| **Integration Administrator** | Manages routes, rate-limit policies, quotas, client onboarding, configuration snapshots, and maintenance windows. | `integration:routes:write`, `integration:clients:write`, `integration:config:admin` | Cannot self-approve production external connector activation. |
| **Module Developer (`MOD-01`–`MOD-19`)** | Authors module OpenAPI contracts, event schemas, internal `Protocol` bindings, and synthetic contract tests. | `integration:contracts:write`, `integration:events:write` | Read-only in production control plane; mutations require CI + approval. |
| **Integration SRE / Operator** | Monitors golden signals, manages circuit-breaker overrides, inspects traces, resolves incidents, and executes DLQ replays. | `integration:health:read`, `integration:dlq:replay`, `integration:incidents:write` | Cannot view raw secrets or bypass `MOD-19` audit logging. |
| **Security & Privacy Admin (`MOD-19`)** | Reviews external connectors, manages kill switches, pushes IP/token revocations, audits PII redaction and consent compliance. | `integration:killswitch:execute`, `integration:connectors:approve`, `integration:audit:export` | Independent oversight role; cannot alter domain business data. |
| **Institutional Governance Authority (`MOD-17`)** | Grants formal written authorization for live external university/government system integrations and partner offboarding. | `integration:connectors:approve` (governance sign-off) | Required before any connector leaves `SYNTHETIC_ONLY`. |
| **External Partner Administrator** | Registers sandbox/partner webhooks, rotates signing secrets, monitors own quota and webhook delivery logs. | `integration:webhooks:write` (self-scoped), `integration:quotas:read` (self-scoped) | Strictly isolated to own `client_id`; zero access to internal routes. |
| **Automated Systems (Gateway, Workers, `ai_rag_service`)** | Executes runtime routing, outbox relay, webhook signing, circuit breaking, and telemetry emission. | Scoped machine identities (`MOD-01`) | Least-privilege machine tokens with automated rotation. |

## 9. Overall Integration Architecture & Design Principles

`MOD-20` is organized into five cohesive architectural planes:

1. **Ingress & Edge Enforcement Plane (API Gateway):** Terminates TLS 1.3, validates identity tokens (`MOD-01`), enforces scopes, CORS, payload guardrails, idempotency, rate limits, quotas, and W3C Trace Context propagation, and normalizes all errors to RFC 9457.
2. **Contract & Registry Control Plane:** Houses `ModuleOwnershipRegistry`, OpenAPI `3.1.1` `ApiContractVersion`, JSON Schema `2020-12` `SchemaDefinition`, `InternalServiceContract`, `EventTypeDefinition`, and `ConfigSnapshot` rollback governance.
3. **Asynchronous Event & Streaming Plane:** Implements transactional outbox relay, schema-validated canonical event envelopes, at-least-once delivery with consumer deduplication, DLQ isolation and audited replay, and authenticated SSE push streams.
4. **External Anti-Corruption Layer (ACL) & Transformation Plane:** Wraps every external system behind typed `Protocol` adapters defaulting to `SYNTHETIC_ONLY` mocks, verifies inbound provider webhooks, delivers HMAC-signed outbound webhooks with SSRF defense, and runs declarative `DataMappingSpec` pipelines and cross-system reconciliations.
5. **Resilience, Security & Observability Plane:** Provides per-dependency circuit breakers, bulkheads, retry budgets, peak traffic shaping, emergency kill switches synced with `MOD-19`, golden-signal metrics exported to `MOD-18`, and distributed trace correlation.

## 10. Integration & Interoperability Governance Standards

- **Contract-First Engineering:** No external or cross-module API may be deployed without a linted OpenAPI `3.1.1` contract and JSON Schema `2020-12` payloads.
- **Single Authoritative Owner:** Every URI prefix, database schema, canonical entity, and domain event namespace has exactly one owning module (`ModuleOwnershipRegistry`).
- **Fail-Closed Security Defaults:** Unknown routes, invalid JWTs, missing scopes, unverified webhook signatures, SSRF targets, and unauthorized live connectors fail closed immediately.
- **Synthetic-First Prototyping:** Every external connector ships with a deterministic `SyntheticMockAdapter` so full regression testing runs offline in local/Termux environments.
- **Zero Plaintext Secrets & Privacy Minimization:** Only opaque `secret_ref` URIs and salted hashes exist in `MOD-20` tables; outbound payloads enforce field projections and `MOD-19` consent checks.

## 11. Visual Architecture & Lifecycle Diagrams (12 Mermaid Diagrams)

### Diagram 11.1 — Overall MSU DI Integration Architecture
```mermaid
flowchart TB
    EXT["External Consumers (Web, Mobile, Partners, Govt)"] --> GW["MOD-20 API Gateway (TLS 1.3, Auth, Rate Limit, Trace)"]
    GW --> MONO["MSU DI Modular Monolith (MOD-01 to MOD-19)"]
    GW --> AIRAG["Isolated AI/RAG Service (ai_rag_service)"]
    GW --> NOTIF["Isolated Notification Service (MOD-13)"]
    MONO --> OUTBOX["Transactional Outbox & Event Bus"]
    OUTBOX --> MONO
    OUTBOX --> WH["Outbound Webhook Worker (HMAC + SSRF Guard)"]
    OUTBOX --> NOTIF
    MONO --> ACL["MOD-20 External ACL Connectors (Synthetic Mock Default)"]
    ACL --> EXTPROV["Authorized External Providers (SSO, Payment, SMS, NAD/ABC)"]
    GW --> OBS["Observability & Telemetry (Metrics to MOD-18)"]
    GW --> SEC["Security & Audit Plane (MOD-19)"]
```

### Diagram 11.2 — API Gateway Request Lifecycle
```mermaid
sequenceDiagram
    participant C as API Client
    participant GW as MOD-20 API Gateway
    participant IAM as MOD-01 IAM Keys
    participant LIM as Rate Limit & Quota Store
    participant MOD as Owning Module Handler
    participant AUD as MOD-19 Audit/Security
    C->>GW: HTTPS Request (TLS 1.3 + Bearer Token)
    GW->>GW: Payload/CORS Guard + W3C Trace ID
    GW->>IAM: Verify JWT Signature, Exp, Aud, Revocation
    IAM-->>GW: Verified Principal & Scopes
    GW->>LIM: Check Rate Limit & Consumer Quota
    LIM-->>GW: Allowed (Remaining Budget)
    GW->>MOD: Forward Request (Signed Context + Deadline)
    MOD-->>GW: Canonical JSON Response
    GW-->>C: Response + Trace & RateLimit Headers
    GW->>AUD: Async Telemetry & Denial Audit (if 401/403)
```

### Diagram 11.3 — Internal Module-to-Module Integration Boundary
```mermaid
flowchart LR
    MODA["Consumer Module (e.g., MOD-04 Exam)"] -->|"Typed Protocol / HTTP_INTERNAL"| CONTRACT["MOD-20 InternalServiceContract"]
    CONTRACT -->|"Schema + Context Check"| MODB["Provider Module (e.g., MOD-03 Academic)"]
    MODB -->|"Owns Schema Exclusively"| DBB["PostgreSQL Schema: academic"]
    MODA -.->|"STRICTLY FORBIDDEN: Direct Cross-Schema SQL"| DBB
```

### Diagram 11.4 — Event-Driven Architecture & Outbox-DLQ Pipeline
```mermaid
flowchart LR
    PROD["Owning Module Transaction"] -->|"Atomic Commit"| OUT["OutboxEventRecord (PENDING)"]
    OUT --> RELAY["Outbox Relay Worker"]
    RELAY -->|"Validate Schema"| BUS["Event Bus / Async Dispatcher"]
    BUS --> CONS["Subscribed Consumer Module"]
    CONS --> DEDUP["ConsumerDeduplicationEntry"]
    DEDUP -->|"Unseen Event"| HANDLER["Idempotent Domain Handler"]
    BUS -->|"Retries Exhausted"| DLQ["DeadLetterRecord (Encrypted DLQ)"]
    DLQ -->|"Audited Operator Replay"| BUS
```

### Diagram 11.5 — External Provider Integration & Anti-Corruption Layer (ACL)
```mermaid
flowchart LR
    DOM["Core Domain Module (e.g., MOD-05 Finance)"] --> PORT["Canonical Python Protocol Interface"]
    PORT --> GATE{"Connector Status Check"}
    GATE -->|"SYNTHETIC_ONLY (Default)"| MOCK["SyntheticMockAdapter (Deterministic Offline)"]
    GATE -->|"AUTHORIZED (Dual-Control + Written Auth)"| LIVE["Live Provider Adapter (Egress Allowlist + Vault Secret)"]
    LIVE -->|"Normalized Response / Error"| PORT
    MOCK -->|"Normalized Synthetic Response"| PORT
```

### Diagram 11.6 — API Contract & Version Lifecycle State Machine
```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> REVIEW: Submit OpenAPI 3.1.1 + Lint
    REVIEW --> APPROVED: Breaking-Change Check + SoD Approval
    REVIEW --> DRAFT: Revisions Requested
    APPROVED --> PUBLISHED: Snapshot + Route Activation
    PUBLISHED --> DEPRECATED: Deprecation Notice (>= 90d Sunset)
    DEPRECATED --> RETIRED: Sunset Reached (410 Gone)
    RETIRED --> [*]
```

### Diagram 11.7 — Outbound Webhook Delivery & Auto-Pause Lifecycle
```mermaid
flowchart TB
    EV["Domain Event Published"] --> PROJ["Apply Privacy Field Projection"]
    PROJ --> SIGN["Sign HMAC-SHA256 (Timestamp + Raw Body)"]
    SIGN --> SSRF{"DNS & SSRF IP Check"}
    SSRF -->|"Private/Blocked IP"| BLOCK["Block + Security Alert (MOD-19)"]
    SSRF -->|"Verified Public IP"| POST["HTTPS POST (5000 ms Timeout)"]
    POST -->|"HTTP 2xx"| OK["Record DELIVERED"]
    POST -->|"5xx / 429 / Timeout"| RETRY{"Retries Remaining?"}
    RETRY -->|"Yes"| BACKOFF["Exponential Backoff + Jitter"]
    BACKOFF --> POST
    RETRY -->|"No / 20 Consecutive Fails"| PAUSE["Move to DLQ + AUTO_PAUSED + Notify Partner"]
```

### Diagram 11.8 — Multi-Stage Data Transformation & Ingestion Pipeline
```mermaid
flowchart LR
    S1["1. INGEST (Checksum + UTF-8)"] --> S2["2. SAFE PARSE (JSON/CSV/XXE-Safe XML)"]
    S2 --> S3["3. VALIDATE SCHEMA (JSON Schema 2020-12)"]
    S3 --> S4["4. TRANSFORM (DataMappingSpec + Code Cross-Walk)"]
    S4 --> S5["5. REDACT PII (MOD-19 Classification)"]
    S5 --> S6["6. DEDUPLICATE & DISPATCH (Owning Module)"]
    S6 --> S7["7. RECONCILE (Exact Row Accounting)"]
    S3 -->|"Invalid Row"| Q["TransformationErrorRecord (Quarantine)"]
    S4 -->|"Unmapped Code"| Q
```

### Diagram 11.9 — Retry, Budget & Circuit-Breaker Resilience Flow
```mermaid
stateDiagram-v2
    [*] --> CLOSED
    CLOSED --> OPEN: Error/Timeout Rate > Threshold
    OPEN --> HALF_OPEN: Open Duration Elapsed
    HALF_OPEN --> CLOSED: Probe Calls Succeed
    HALF_OPEN --> OPEN: Probe Call Fails
    CLOSED --> FORCED_OPEN: SRE/Security Manual Override
    OPEN --> FORCED_OPEN: SRE/Security Manual Override
    FORCED_OPEN --> CLOSED: Authorized Incident Recovery
```

### Diagram 11.10 — Integration Monitoring, Alerting & Incident Flow
```mermaid
flowchart LR
    TRAFFIC["Gateway, Connectors & Workers"] --> MET["Golden Signals (Rate, Errors, p95/p99, Saturation)"]
    MET --> RULES["IntegrationAlertRule Evaluator"]
    RULES -->|"SLO Breach / Circuit Open / DLQ Spike"| ALERT["Deduplicated IntegrationAlertEvent"]
    ALERT -->|"Operational Alert"| N13["MOD-13 Notifications (SRE)"]
    ALERT -->|"Security Anomaly"| S19["MOD-19 Security Case"]
    ALERT --> INC["IntegrationIncident Record"]
    MET -->|"Anonymized Rollups"| A18["MOD-18 Analytics Dashboard"]
```

### Diagram 11.11 — Integration Security & Privacy Trust Boundaries
```mermaid
flowchart TB
    subgraph UNTRUSTED["Untrusted External Zone"]
        U1["Public Clients & Partner Apps"]
        U2["External Provider Webhooks"]
    end
    subgraph EDGE["MOD-20 DMZ / Gateway Enforcement Zone"]
        E1["TLS 1.3 + CORS + Payload Guard"]
        E2["MOD-01 Token & Scope Check"]
        E3["Inbound HMAC + Nonce Verifier"]
        E4["Outbound SSRF + Egress Allowlist"]
    end
    subgraph TRUSTED["Trusted MSU DI Internal Zone"]
        T1["Owning Modules (MOD-01 to MOD-19)"]
        T2["MOD-19 Vault Secrets, Consent & Audit"]
    end
    U1 --> E1 --> E2 --> T1
    U2 --> E3 --> T1
    T1 --> E4 --> U2
    E2 -.-> T2
    E3 -.-> T2
```

### Diagram 11.12 — Cross-Module Ownership & Mediation Map
```mermaid
flowchart TB
    M20["MOD-20: Integration, Interoperability & API Gateway"]
    M01["MOD-01: IAM & Auth Trust"] -->|"Keys & Revocation"| M20
    M19["MOD-19: Security, Privacy & Audit"] <-->|"Policies, Consent, Kill Switch, Audit"| M20
    M17["MOD-17: Governance"] -->|"Live Connector Approvals"| M20
    M20 -->|"Aggregated Telemetry"| M18["MOD-18: Analytics"]
    M20 <-->|"Domain APIs & Events"| CORE["MOD-02 to MOD-16 Core University Modules"]
    M20 <-->|"Scoped Read-Only Gateway"| AI["Isolated ai_rag_service"]
```

## 12. Technology Evaluation & Selection Guidance

In accordance with `ADR-001` (Modular Monolith First), `ADR-002` (Python `3.11+` / FastAPI), and `ADR-003` (PostgreSQL `15+` / SQLite parity), `MOD-20` separates **mandatory open standards** from **phased infrastructure choices** so MSU DI starts lightweight (runnable on a single server or local Termux lab) and scales cleanly without architectural rewrites.

### 12.1 Core Standards & Runtime Stack Evaluation

| Component | Recommended Standard / Tool | Phase Adoption | Rationale & Trade-Offs |
| :--- | :--- | :--- | :--- |
| **API Style** | **REST over HTTPS (TLS 1.3)** | Phase 1 (Core) | Universal browser/mobile/government compatibility, cacheable semantics, low operational complexity vs. gRPC/GraphQL. |
| **Contract Spec** | **OpenAPI `3.1.1`** + **JSON Schema `2020-12`** | Phase 1 (Core) | Native FastAPI/Pydantic alignment; unified schema standard across REST APIs and async event envelopes. |
| **Error Format** | **RFC 9457 (`application/problem+json`)** | Phase 1 (Core) | Eliminates ad-hoc error JSON shapes across 20 modules and external partners. |
| **Observability** | **W3C Trace Context** + Structured JSON Logs + OpenTelemetry | Phase 1 (Core) | Vendor-neutral distributed tracing without locking into a proprietary APM. |
| **Backend Framework** | **FastAPI (Python `3.11+`) + Pydantic v2** | Phase 1 (Core) | Directly aligns with `ADR-002`; async I/O handles gateway/webhook concurrency cleanly on modest hardware. |
| **Primary Data Store** | **PostgreSQL `15+`** (SQLite `3.35+` local parity) | Phase 1 (Core) | Supports transactional outbox atomicity, logical schema isolation (`integration`), and JSONB metadata. |
| **Real-Time Push** | **Server-Sent Events (SSE)** | Phase 1–2 | Standard HTTP unidirectional streaming for job/notification updates; far simpler through university firewalls than raw WebSockets. |
| **Webhooks** | **HTTPS POST + Timestamped HMAC-SHA256** | Phase 1–2 | Industry standard for partner and payment reconciliation; requires strict SSRF and replay protection. |
| **Cache & Rate-Limit Store** | **In-Memory (Phase 1) -> Redis (Phase 2+)** | Phased | Avoids mandatory Redis dependency in single-node/Termux prototyping; Redis unlocks multi-node distributed rate limits and pub/sub in production. |
| **Message Queue / Broker** | **DB Outbox + Async Worker (Phase 1) -> Redis Streams / RabbitMQ (Phase 2+)** | Phased | Transactional outbox guarantees zero event loss from Day 1; dedicated broker added only when throughput demands horizontal consumer scaling (Kafka is explicitly deferred unless campus scale warrants it). |
| **Containerization** | **Docker / OCI Containers** | Phase 2 (Staging/Prod) | Reproducible deployment packaging for staging/production while keeping local bare-metal Python/Termux dev frictionless. |

### 12.2 API Gateway Options Comparison (Do Not Deploy Multiple Simultaneously)

| Gateway Option | Architectural Fit | Strengths | Limitations / Risks | MSU DI Recommendation |
| :--- | :--- | :--- | :--- | :--- |
| **Embedded FastAPI Middleware + NGINX** | Phase 1 (Prototype / Early Pilot) | Zero extra control-plane database; tiny RAM footprint; native Python/Pydantic integration; NGINX handles TLS 1.3 and static buffering. | Distributed rate-limit/plugin ecosystem is simpler than dedicated enterprise gateways. | **Recommended for Phase 1–2** (Modular Monolith baseline). |
| **Traefik** | Phase 2 (Containerized Pilot) | Lightweight Go binary, automatic TLS/ACME, simple Docker/Kubernetes routing, low memory overhead. | Fewer built-in API product/developer-portal governance plugins than Kong/APISIX. | **Strong Phase 2 Option** if deploying containerized services quickly. |
| **Apache APISIX** | Phase 3 (Multi-Service Campus Scale) | High performance (OpenResty/NGINX), dynamic hot-reload without restarts, rich rate-limit/OIDC/WAF plugins, Apache 2.0 open source. | Requires `etcd` cluster in production, adding operational overhead. | **Recommended Phase 3 Scale Option** if traffic or external partner volume outgrows NGINX. |
| **Kong Gateway (OSS)** | Phase 3 (Enterprise API Platform) | Mature plugin ecosystem, declarative DB-less mode, strong OIDC/rate-limit support. | Several advanced enterprise features (developer portal, advanced RBAC) are gated behind commercial licenses. | **Viable Phase 3 Alternative** if DB-less OSS plugins cover needs; watch license boundaries. |

## 13. API Gateway Architecture & Request Processing Pipeline

The `MOD-20` API Gateway serves as the single logical entry point for all external web/mobile clients, authorized partner applications, and inter-service calls to isolated components. Every inbound request traverses a deterministic, ordered middleware pipeline:

1. **Transport & Edge Guard:** TLS 1.3 termination, strict host validation, `Content-Length` / JSON depth guard (`FR-INT-009`), and allowlist CORS handling (`FR-INT-008`).
2. **Trace & Correlation Initialization:** Validates incoming W3C `traceparent`/`tracestate` headers or mints fresh trace and `X-Correlation-Id` values (`FR-INT-006`).
3. **Authentication & Header Scrubbing:** Verifies JWT/OAuth2 tokens against `MOD-01` public keys or validates hashed API keys (`ClientCredential`), strips any untrusted client-injected internal headers, and binds verified principal context (`FR-INT-004`).
4. **Coarse-Grained Authorization & Policy Check:** Enforces route scopes, `MOD-19` IP/client blocklists, and kill-switch status (`FR-INT-005`, `FR-INT-066`, `FR-INT-069`).
5. **Rate Limiting, Quotas & Traffic Shaping:** Applies token-bucket/sliding-window limits, consumer quota metering, and peak priority classes (`FR-INT-011`–`FR-INT-014`).
6. **Idempotency & Circuit Breaker Guard:** Enforces `Idempotency-Key` deduplication on mutating routes (`FR-INT-015`) and checks downstream circuit state (`FR-INT-059`).
7. **Routing, Deadline Propagation & Error Normalization:** Forwards to the authoritative owning module with remaining timeout budget (`FR-INT-010`) and normalizes all error responses into RFC 9457 (`FR-INT-007`).

## 14. API Lifecycle, Versioning & Contract Governance

- **URI Major Versioning:** All routes use `/api/v<major>/<domain>/<resource>` (e.g., `/api/v1/integration/routes`). Minor and patch updates must remain strictly backward-compatible within the active major version.
- **OpenAPI `3.1.1` & JSON Schema `2020-12`:** Every module publishes machine-readable contracts validated automatically in CI against breaking-change rules (`FR-INT-016`, `FR-INT-017`).
- **Parallel Operation & Sunset:** At least two consecutive major versions (`v1`, `v2`) can run concurrently during migration windows. Retiring versions emit standard `Deprecation` and `Sunset` headers for a minimum `90-day` notice period (`FR-INT-018`, `FR-INT-019`).
- **Dual-Control Publication:** Contract promotion from `APPROVED` to `PUBLISHED` enforces Separation of Duties (`approver_id != submitter_id`) and snapshots prior configuration (`FR-INT-070`, `FR-INT-083`).

## 15. Internal Module-to-Module Interoperability Framework

To preserve `ADR-001` (Modular Monolith First) without devolving into a tightly coupled monolith:
- **Zero Cross-Schema Database Reads/Writes:** Each module (`MOD-01`–`MOD-20`) exclusively owns its logical PostgreSQL schema. Cross-module data access is permitted only through registered `InternalServiceContract` interfaces or subscribed domain events (`FR-INT-024`).
- **Transport-Agnostic Typed Interfaces:** Internal synchronous contracts use typed Python `Protocol` interfaces with Pydantic/JSON-Schema DTOs (`IN_PROCESS`) that can flip seamlessly to `HTTP_INTERNAL` if a module is extracted later (`FR-INT-025`, `FR-INT-028`).
- **Canonical Opaque Identifiers:** Modules exchange immutable UUID/URN references (`student_id`, `employee_id`, `course_id`, `receipt_id`) rather than mutable natural keys (`FR-INT-026`).
- **Isolated `SUB-AI-01` (`ai_rag_service`) Governance:** The AI/RAG assistant connects exclusively via `MOD-20` read-only scoped routes with PII stripping and rate limits, never holding direct database write access (`FR-INT-027`).

## 16. Event-Driven Architecture & Asynchronous Messaging

Asynchronous interoperability decouples side effects (notifications, analytics ingestion, search indexing, alumni transition, audit logging) from synchronous user transactions:
- **Canonical Event Envelope:** Standardized metadata (`event_id`, `event_type`, `schema_version`, `source_module`, `occurred_at`, `correlation_id`, `causation_id`, `subject_id`, `data_classification`, `payload`) validated against JSON Schema `2020-12` (`FR-INT-029`).
- **Transactional Outbox:** Producing modules persist `OutboxEventRecord` inside the same database transaction as the domain mutation, eliminating dual-write race conditions (`FR-INT-030`).
- **At-Least-Once + Consumer Deduplication:** Every consumer maintains a `ConsumerDeduplicationEntry` ledger (`>= 7-day` retention) so duplicate deliveries are safely ignored (`FR-INT-032`).
- **DLQ Isolation & Audited Replay:** Exhausted or poison messages isolate into encrypted `DeadLetterRecord` storage without blocking healthy traffic, supporting rate-throttled audited operator replay (`FR-INT-033`, `FR-INT-034`).
- **Server-Sent Events (SSE):** Authenticated, unidirectional HTTP streams provide real-time progress and status updates with `Last-Event-ID` resume (`FR-INT-036`).

## 17. External System Connectors & Anti-Corruption Layer (ACL)

Every external integration category is encapsulated behind a typed ACL connector (`FR-INT-037`–`FR-INT-045`):

| Connector Category | Connected MSU DI Modules | Prototype / Current State | Future Live Prerequisites |
| :--- | :--- | :--- | :--- |
| **Institutional SSO (OIDC / SAML 2.0)** | `MOD-01` (IAM) | `SYNTHETIC_ONLY` mock IdP | Written institutional authorization, verified IdP metadata/JWKS, `MOD-19` security sign-off. |
| **Payment Gateway** | `MOD-05` (Fee & Financial Management) | `SYNTHETIC_ONLY` mock checkout & webhook | Written institutional authorization, bank/aggregator agreement, PCI-scoped hosted flow, HMAC verification. |
| **Email / SMS / Push Providers** | `MOD-13` (Notifications) | `SYNTHETIC_ONLY` mock dispatchers | Written institutional authorization, DLT/sender registration (India SMS), outbound call budget cap. |
| **National Academic & Govt Portals (NAD / ABC / DigiLocker / AISHE)** | `MOD-02`, `MOD-04`, `MOD-17`, `MOD-18` | `SYNTHETIC_ONLY` schema-validated mock | Written institutional authorization, official API onboarding, student consent verification (`MOD-19`), mTLS/signing. |
| **Legacy Campus Systems & File Bridges** | `MOD-02`–`MOD-16` | `SYNTHETIC_ONLY` CSV/JSON staging mock | Approved `DataMappingSpec`, checksum validation, reconciliation sign-off. |
| **AI / LLM & Embedding Providers** | Isolated `SUB-AI-01` (`ai_rag_service`) | `SYNTHETIC_ONLY` mock provider | Written institutional authorization, strict PII scrubbing (`MOD-19`), outbound token/cost budget cap. |

## 18. Outbound Webhooks & Inbound Callback Management

- **Inbound Provider Callbacks (`/api/v1/integration/inbound/{connector_code}`):** Enforce raw-body HMAC or asymmetric signature validation, timestamp freshness (`<= 300 seconds`), `provider_event_id` deduplication, and IP allowlisting (`FR-INT-045`).
- **Outbound Partner Webhooks:** Require HTTPS, DNS-level SSRF protection blocking private/loopback/metadata IPs (`FR-INT-046`, `FR-INT-063`), synchronous ownership challenge verification, privacy field projection (`FR-INT-050`), timestamped HMAC-SHA256 signing (`FR-INT-047`), dual-signature secret rotation (`FR-INT-049`), and exponential backoff with automatic pausing of chronically failing endpoints (`FR-INT-048`).

## 19. Data Mapping, Transformation & Batch Interoperability

Declarative `DataMappingSpec` artifacts and `ReferenceCodeMapping` cross-walk tables govern all structural translations between external payloads and canonical MSU DI schemas (`FR-INT-051`–`FR-INT-057`):
- **Safe Multi-Format Parsing:** Primary UTF-8 JSON (preserving English, Gujarati, and Hindi Unicode cleanly), RFC 4180 CSV with formula-injection neutralization, and XXE-hardened XML parsing (`FR-INT-055`, `FR-INT-089`).
- **Claim-Check Binary Pattern:** Large attachments (transcripts, certificates, PDFs) exchange via opaque references, SHA-256 checksums, and short-lived pre-signed URLs (`<= 15 minutes`) rather than bloating JSON payloads or event queues (`FR-INT-091`).
- **Chunked Batch Jobs & Reconciliation:** Bounded chunk processing (`500` rows/chunk), row-level quarantine (`TransformationErrorRecord`), and scheduled cross-system count/checksum reconciliation (`ReconciliationReport`) (`FR-INT-054`, `FR-INT-056`).

## 20. Resilience, Fault Tolerance & Peak Traffic Management

- **Idempotent Retries & Retry Budgets:** Exponential backoff with full jitter strictly for retryable errors (`408`, `429`, `502`, `503`, `504`) and idempotent operations, capped by a `<= 20%` retry budget to prevent retry storms (`FR-INT-058`, `FR-INT-062`).
- **Circuit Breakers & Bulkheads:** Isolated per-dependency circuit breakers (`CLOSED`, `OPEN`, `HALF_OPEN`, `FORCED_OPEN`) and bounded concurrency pools prevent a single slow external vendor from cascading into core academic workflows (`FR-INT-059`, `FR-INT-060`).
- **University Peak Shaping:** Priority traffic classes (`CRITICAL_ACADEMIC` > `STANDARD` > `BULK_ANALYTICS`) ensure student admission, exam, and fee workflows remain available during annual university traffic spikes (`FR-INT-013`).
- **Graceful Degradation & Draining:** Approved non-critical reads may serve bounded stale caches (`X-MSUDI-Data-Freshness: STALE`), while financial/exam/auth routes strictly fail closed; `SIGTERM` triggers clean in-flight draining (`FR-INT-061`, `FR-INT-099`).

## 21. Integration Security, Privacy & Governance Controls

`MOD-20` enforces security and privacy controls defined in `MOD-19` across every integration boundary:
- **Zero Plaintext Secrets:** Only vault `secret_ref` URIs and salted credential hashes exist in `integration` tables (`FR-INT-064`).
- **Egress Allowlisting & SSRF Defense:** DNS-resolved IP verification at connect time blocks all private/loopback/metadata destinations (`FR-INT-063`).
- **DPDP Act 2023 Consent & Purpose Gating:** Outbound external transfers of personal data verify active `MOD-19` consent tokens and apply classification-driven PII redaction (`FR-INT-057`, `FR-INT-067`).
- **Rapid Containment & SoD:** `MOD-19` kill-switch directives and credential revocations propagate within `<= 5 seconds`; production route/connector promotions enforce `approver_id != submitter_id` (`FR-INT-066`, `FR-INT-069`, `FR-INT-070`).

## 22. Observability, Telemetry, Alerting & Incident Coordination

- **Golden Signals:** Rate, `4xx`/`5xx` error ratios, `p50`/`p95`/`p99` latency, saturation, outbox lag, and DLQ depth collected per route, connector, and topic with zero PII labels (`FR-INT-071`).
- **Redacted Structured JSON Logs & W3C Traces:** Automatic scrubbing of tokens, passwords, OTPs, PANs, and government IDs; end-to-end transaction reconstruction by `correlation_id` (`FR-INT-072`, `FR-INT-076`).
- **Health Probes & SLO Alerting:** `/health/live` and `/health/ready` probes, deduplicated cooldown-governed alerts routed to `MOD-13` (SRE) and `MOD-19` (security anomalies), and anonymized SLA rollups exported to `MOD-18` (`FR-INT-073`–`FR-INT-077`).

## 23. Business Rules (`BR-INT-001` to `BR-INT-020`)

| Rule ID | Business Rule Statement | Enforcing Component |
| :--- | :--- | :--- |
| `BR-INT-001` | Every API route, database schema, and domain event namespace must have exactly one authoritative owning module in `ModuleOwnershipRegistry`. | Contract & Route Validator |
| `BR-INT-002` | Direct cross-schema SQL queries between MSU DI modules are strictly prohibited. | CI Governance & Architecture |
| `BR-INT-003` | All external connectors default to `SYNTHETIC_ONLY` and cannot target live endpoints without written institutional authorization and SoD approval. | `ExternalConnector` Gate |
| `BR-INT-004` | Breaking changes to a published API contract require a new major URI version (`/api/v<N+1>/...`); in-place breaking edits are blocked. | OpenAPI Diff Validator |
| `BR-INT-005` | Deprecated API versions must provide a minimum `90-day` notice period with `Deprecation` and `Sunset` headers prior to retirement. | Lifecycle Engine |
| `BR-INT-006` | Plaintext API keys, OAuth secrets, and webhook signing keys must never be stored in the `integration` schema or emitted in logs. | Vault & Log Scrubber |
| `BR-INT-007` | All mutating financial, admission-commit, and batch-trigger APIs must require an `Idempotency-Key` header. | API Gateway |
| `BR-INT-008` | Outbound webhooks must target verified `https://` public IPs only; private, loopback, link-local, and metadata IPs are permanently blocked. | SSRF Guard |
| `BR-INT-009` | Inbound external callbacks must pass cryptographic signature verification and timestamp freshness (`<= 300s`) before internal dispatch. | Inbound Gateway |
| `BR-INT-010` | No non-idempotent outbound request without an idempotency key may be automatically retried. | Retry Engine |
| `BR-INT-011` | Outbound retries per dependency must stay within a `<= 20%` retry budget to prevent outage amplification. | Retry Budget Guard |
| `BR-INT-012` | Sensitive routes (authentication, payments, exam marks, admin mutations) must fail closed on rate-limit store outage or circuit open. | Gateway & Circuit Breaker |
| `BR-INT-013` | External personal-data transfers require an active `MOD-19` consent token and approved purpose code. | Privacy/Consent Gate |
| `BR-INT-014` | Raw payment card numbers (PAN), CVV, or banking PINs must never enter `MOD-20` payloads, queues, or storage. | Payment ACL Contract |
| `BR-INT-015` | The engineer submitting a production connector or contract promotion cannot be the same individual approving it (`approver != submitter`). | SoD Enforcement |
| `BR-INT-016` | Emergency kill-switch suspensions and credential revocations must take effect across gateway instances within `<= 5 seconds`. | Security Sync Channel |
| `BR-INT-017` | Every batch transformation job must satisfy exact record accounting (`total == processed + quarantined + skipped`). | Transformation Pipeline |
| `BR-INT-018` | Cross-system reconciliation drift on financial or academic records must trigger human review and never auto-mutate master records. | Reconciliation Engine |
| `BR-INT-019` | Every control-plane mutation and security denial must emit a tamper-evident audit event to `MOD-19`. | Audit Outbox |
| `BR-INT-020` | The isolated `SUB-AI-01` (`ai_rag_service`) may only invoke explicitly whitelisted, read-only, PII-scrubbed contracts through `MOD-20`. | AI Gateway Policy |

## 24. Functional Requirements (`FR-INT-001` to `FR-INT-100`)

All **100** functional requirements below are uniquely numbered, implementation-ready, testable, and aligned with MSU DI's Modular Monolith First baseline (`ADR-001`), Python/FastAPI stack (`ADR-002`), PostgreSQL/SQLite parity (`ADR-003`), and zero-live-probing research policy.

### 24.1 API Gateway Routing, Enforcement & Request Lifecycle

#### `FR-INT-001` — Centralized API Route Registration (`Must Have`)
- **Description:** Register logical API routes in the central API Gateway registry with owning module, upstream target, HTTP methods, version prefix, and active lifecycle state.
- **Actor / Component:** Integration Admin / Platform API Architect
- **Preconditions:** Owning module (`MOD-01`–`MOD-20`) is registered and OpenAPI contract exists.
- **Expected Behaviour:** Gateway stores immutable route metadata, validates path collision absence, and activates routing rules upon approval.
- **Validation Rules:** Route path must start with `/api/v<major>/`; owning module must match module ownership matrix; duplicate method+path pairs rejected.
- **Exception Handling:** Returns `409 Conflict` on route collision or `422 Unprocessable Entity` on malformed path pattern.
- **Testable Acceptance Criteria:** Route creation succeeds with unique `route_id`; overlapping active route registration is rejected with `409`.

#### `FR-INT-002` — TLS 1.3 Ingress & Strict Transport Enforcement (`Must Have`)
- **Description:** Enforce HTTPS with TLS 1.3 (minimum TLS 1.2 fallback only if explicitly authorized) on all external and internal gateway ingress endpoints.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Valid institutional TLS certificate chain is provisioned in secret manager.
- **Expected Behaviour:** Terminates TLS at gateway edge, rejects plaintext HTTP with `308`/`403` policy, and attaches HSTS headers.
- **Validation Rules:** Cipher suites restricted to AEAD algorithms; expired or self-signed production certificates rejected.
- **Exception Handling:** Logs TLS handshake failure metrics without exposing private key or internal stack details.
- **Testable Acceptance Criteria:** Plaintext requests to protected APIs fail closed; valid TLS 1.3 requests proceed to auth pipeline.

#### `FR-INT-003` — Upstream Request Routing & Service Resolution (`Must Have`)
- **Description:** Route validated requests to the authoritative owning module handler within the Modular Monolith or an isolated service (e.g., `ai_rag_service`, `notification_service`).
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Active `GatewayRoute` exists and target service health status is `HEALTHY` or `DEGRADED`.
- **Expected Behaviour:** Resolves target handler, strips untrusted hop-by-hop headers, injects verified identity and trace headers, and forwards payload.
- **Validation Rules:** Target module must match registered `ApiOwnership`; request body size must not exceed route maximum.
- **Exception Handling:** Returns `503 Service Unavailable` with RFC 9457 payload if target is circuit-open or unreachable.
- **Testable Acceptance Criteria:** 100% of synthetic requests route to the declared owning module with verified headers intact.

#### `FR-INT-004` — Token Validation & Identity Context Propagation (`Must Have`)
- **Description:** Validate bearer JWT/OAuth2 access tokens and service credentials via `MOD-01` public keys/introspection before forwarding requests downstream.
- **Actor / Component:** API Gateway Runtime & `MOD-01`
- **Preconditions:** Client supplies `Authorization: Bearer <token>` or registered API key header.
- **Expected Behaviour:** Verifies signature, expiry (`exp`), issuer (`iss`), audience (`aud`), and revocation status; injects signed internal principal context.
- **Validation Rules:** Rejects expired, tampered, missing, or wrong-audience tokens; strips any client-supplied internal identity headers.
- **Exception Handling:** Returns `401 Unauthorized` (RFC 9457) and emits security telemetry event to `MOD-19`.
- **Testable Acceptance Criteria:** Spoofed `X-Internal-User-Id` headers are stripped; invalid JWTs never reach downstream domain handlers.

#### `FR-INT-005` — Scope, Role & Policy-Based Route Authorization (`Must Have`)
- **Description:** Enforce coarse-grained OAuth2 scopes, client tier entitlements, and `MOD-19` security policies at the gateway prior to module-level fine-grained RBAC/ABAC.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Caller identity is authenticated under `FR-INT-004`.
- **Expected Behaviour:** Evaluates required route scopes and IP/environment allowlists; permits or denies forwarding.
- **Validation Rules:** All required scopes for the endpoint must be present in verified token claims.
- **Exception Handling:** Returns `403 Forbidden` with correlation ID and logs authorization denial to `MOD-19`.
- **Testable Acceptance Criteria:** Caller lacking `integration:routes:write` receives `403` on route mutation endpoints.

#### `FR-INT-006` — Distributed Correlation & W3C Trace Context Propagation (`Must Have`)
- **Description:** Generate or validate W3C `traceparent`/`tracestate` and `X-Correlation-Id` headers on every inbound and outbound integration call.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Request arrives at gateway or internal event/adapter call initiates.
- **Expected Behaviour:** Preserves valid incoming trace IDs, generates UUIDv4/128-bit trace IDs when absent, and echoes `X-Correlation-Id` in responses.
- **Validation Rules:** Header format must conform to W3C Trace Context specification; malformed external headers are replaced and logged.
- **Exception Handling:** Never fails business request solely due to missing client trace header; auto-generates compliant trace ID.
- **Testable Acceptance Criteria:** Every response and downstream log entry across modules carries identical `correlation_id` and `trace_id`.

#### `FR-INT-007` — RFC 9457 Standardized Error Envelope Normalization (`Must Have`)
- **Description:** Normalize all gateway and unhandled upstream errors into RFC 9457 (`application/problem+json`) responses with `type`, `title`, `status`, `detail`, `instance`, and `correlation_id`.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** An error condition occurs at gateway or downstream boundary.
- **Expected Behaviour:** Maps internal exceptions to safe external error codes without leaking stack traces, SQL queries, or internal hostnames.
- **Validation Rules:** `Content-Type` must be `application/problem+json`; `status` must match HTTP status code.
- **Exception Handling:** Falls back to sanitized `500 Internal Server Error` envelope if downstream returns malformed non-JSON body.
- **Testable Acceptance Criteria:** Simulated upstream stack trace is redacted into compliant RFC 9457 JSON with valid `correlation_id`.

#### `FR-INT-008` — Request & Response Header Sanitization & CORS Control (`Must Have`)
- **Description:** Apply strict allowlist-based CORS policies and strip sensitive internal or server-fingerprinting headers (`Server`, `X-Powered-By`, internal debug headers).
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Route CORS policy is configured per environment.
- **Expected Behaviour:** Handles `OPTIONS` preflight requests against registered origins and attaches security headers (`X-Content-Type-Options: nosniff`, `Cache-Control`).
- **Validation Rules:** Wildcard `*` origin is prohibited on credentialed endpoints.
- **Exception Handling:** Rejects disallowed origins without emitting `Access-Control-Allow-Origin`.
- **Testable Acceptance Criteria:** Unlisted origin fails CORS check; credentialed route rejects wildcard configuration at save time.

#### `FR-INT-009` — Payload Size, Content-Type & Depth Guardrails (`Must Have`)
- **Description:** Enforce per-route maximum payload size, allowed `Content-Type` media types, and JSON nesting depth limits at the gateway edge.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Route defines `max_payload_bytes` and `allowed_media_types`.
- **Expected Behaviour:** Inspects `Content-Length` and streaming body size before parsing; rejects oversized or deeply nested JSON payloads.
- **Validation Rules:** Default maximum JSON payload `1 MB` (configurable per route); maximum nesting depth `20` levels.
- **Exception Handling:** Returns `413 Content Too Large` or `415 Unsupported Media Type`.
- **Testable Acceptance Criteria:** Oversized payload is terminated early without exhausting worker memory.

#### `FR-INT-010` — Timeout Budget & Deadline Propagation (`Must Have`)
- **Description:** Enforce per-route connect, read, and total request timeouts and propagate remaining deadline budgets to downstream handlers.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Route specifies `timeout_ms` (default `5000 ms` for synchronous APIs).
- **Expected Behaviour:** Cancels hung upstream calls when budget expires and returns `504 Gateway Timeout`.
- **Validation Rules:** Timeout must be between `200 ms` and `30000 ms` for standard synchronous routes.
- **Exception Handling:** Emits timeout metric and slow-request trace span to observability store.
- **Testable Acceptance Criteria:** Simulated upstream delay exceeding `timeout_ms` reliably terminates with `504` within `+50 ms` tolerance.

### 24.2 Rate Limiting, Quotas & Traffic Management

#### `FR-INT-011` — Multi-Dimensional Rate Limiting (`Must Have`)
- **Description:** Enforce configurable token-bucket or sliding-window rate limits per API client, user principal, IP/subnet, and route.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** `RateLimitPolicy` is attached to route or consumer tier.
- **Expected Behaviour:** Evaluates counters (in-memory or Redis-backed), allows compliant traffic, and attaches `RateLimit-Limit`, `RateLimit-Remaining`, and `RateLimit-Reset` headers.
- **Validation Rules:** Window and burst values must be positive integers; tier overrides follow explicit precedence.
- **Exception Handling:** Returns `429 Too Many Requests` with `Retry-After` header and logs throttling event.
- **Testable Acceptance Criteria:** Burst exceeding configured limit returns `429` with accurate `Retry-After` seconds.

#### `FR-INT-012` — Consumer Quota Allocation & Usage Metering (`Must Have`)
- **Description:** Track daily and monthly API call quotas per registered internal service and external partner client.
- **Actor / Component:** API Platform Admin / Gateway Runtime
- **Preconditions:** Consumer has an active `QuotaAllocation` record.
- **Expected Behaviour:** Increments metered usage counters asynchronously without adding blocking latency to hot paths; triggers soft-warning at `80%` and hard cap at `100%`.
- **Validation Rules:** Quota period must be `DAILY`, `WEEKLY`, or `MONTHLY`; hard cap requires explicit approval to override.
- **Exception Handling:** Returns `429 Too Many Requests` with `quota_exhausted` error code when hard cap is reached.
- **Testable Acceptance Criteria:** Client reaching `80%` triggers alert event; reaching `100%` blocks subsequent non-exempt calls.

#### `FR-INT-013` — Exam-Peak & Admission-Peak Priority Traffic Shaping (`Should Have`)
- **Description:** Support configurable priority classes (`CRITICAL_ACADEMIC`, `STANDARD`, `BULK_ANALYTICS`) so non-critical bulk syncs shed load before student/exam/admission APIs degrade.
- **Actor / Component:** Platform SRE / Integration Admin
- **Preconditions:** Traffic shaping policy is defined for peak university windows (`MOD-02`, `MOD-04`).
- **Expected Behaviour:** During saturation, sheds `BULK_ANALYTICS` and low-priority batch traffic first while preserving reserved capacity for `CRITICAL_ACADEMIC` routes.
- **Validation Rules:** Priority class must be one of approved enum values; reserved capacity percentage must sum to `<= 100%`.
- **Exception Handling:** Returns `503 Service Unavailable` with `Retry-After` for shed low-priority calls.
- **Testable Acceptance Criteria:** Load test confirms `CRITICAL_ACADEMIC` endpoints sustain SLO while `BULK_ANALYTICS` calls shed gracefully.

#### `FR-INT-014` — Graceful Rate-Limit Store Fallback Mode (`Must Have`)
- **Description:** Define explicit fail-open vs. fail-closed behavior per route sensitivity when the distributed rate-limit counter store (e.g., Redis) is temporarily unreachable.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Route specifies `limiter_fallback_mode` (`FAIL_CLOSED` for auth/payment/admin; `LOCAL_FALLBACK` for read-only public APIs).
- **Expected Behaviour:** Switches to per-instance conservative local memory limits or rejects sensitive endpoints while raising a `HIGH` health alert.
- **Validation Rules:** Sensitive security/financial routes cannot be configured as unrestricted `FAIL_OPEN`.
- **Exception Handling:** Emits `IntegrationHealthMetric` degradation event and alert to SRE.
- **Testable Acceptance Criteria:** Simulated Redis outage triggers local fallback on read routes and fail-closed on payment/auth routes.

#### `FR-INT-015` — Idempotency Key Enforcement for Mutating APIs (`Must Have`)
- **Description:** Support `Idempotency-Key` headers on designated mutating gateway endpoints (e.g., fee payment initiation, external sync triggers, webhook registrations).
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Route has `idempotency_required = true`.
- **Expected Behaviour:** Stores request fingerprint and response hash for configured TTL (`24 hours` default); replays cached response on exact duplicate key or rejects mismatched payload.
- **Validation Rules:** `Idempotency-Key` must be `16–128` printable ASCII characters.
- **Exception Handling:** Returns `409 Conflict` if same key is reused with different payload hash, or `400 Bad Request` if missing.
- **Testable Acceptance Criteria:** Duplicate submission with identical key returns original response without executing downstream mutation twice.

### 24.3 API Lifecycle, Versioning & Contract Registry

#### `FR-INT-016` — Central OpenAPI 3.1.1 Contract Registry (`Must Have`)
- **Description:** Maintain a versioned registry of OpenAPI `3.1.1` specifications for every module and external integration boundary.
- **Actor / Component:** Module Developer / API Architect
- **Preconditions:** OpenAPI specification document passes syntax linting.
- **Expected Behaviour:** Stores contract document, semantic version, SHA-256 checksum, owning module, and publication status.
- **Validation Rules:** Must conform to OpenAPI `3.1.1` and JSON Schema `2020-12`; every endpoint must declare security schemes and error responses.
- **Exception Handling:** Rejects publication with structured lint violation report if required metadata or schemas are missing.
- **Testable Acceptance Criteria:** Valid OpenAPI `3.1.1` spec registers with checksum; spec missing security definition is rejected.

#### `FR-INT-017` — Automated Breaking-Change Contract Detection (`Must Have`)
- **Description:** Compare candidate API contract versions against the currently active major version to detect backward-incompatible changes before approval.
- **Actor / Component:** CI Pipeline / API Contract Validator
- **Preconditions:** Active baseline contract exists for the target API.
- **Expected Behaviour:** Detects removed paths/fields, narrowed types, new required request fields, or altered status codes; blocks minor/patch release if breaking changes exist.
- **Validation Rules:** Breaking changes require a new major URI version (`/api/v2/...`) and formal deprecation plan.
- **Exception Handling:** Returns detailed diff report listing exact JSON paths of breaking changes.
- **Testable Acceptance Criteria:** Removing a required response field fails minor-version check and succeeds only as a new major version.

#### `FR-INT-018` — URI Major Versioning & Parallel Version Support (`Must Have`)
- **Description:** Support simultaneous operation of at least two consecutive major API versions (`/api/v1/...` and `/api/v2/...`) during migration windows.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Both `v1` and `v2` routes are registered and approved.
- **Expected Behaviour:** Routes traffic cleanly by URI major prefix and tracks per-version consumer adoption metrics.
- **Validation Rules:** Minor/patch updates must remain backward-compatible within the same major prefix.
- **Exception Handling:** Returns `404 Not Found` or `410 Gone` for retired versions.
- **Testable Acceptance Criteria:** Clients on `v1` and `v2` operate concurrently without cross-version schema contamination.

#### `FR-INT-019` — API Deprecation Headers & Sunset Governance (`Must Have`)
- **Description:** Attach RFC-compliant `Deprecation` and `Sunset` HTTP response headers and notify registered consumers when an API version enters deprecation.
- **Actor / Component:** API Platform Admin / Gateway Runtime
- **Preconditions:** `ApiDeprecationNotice` is approved with minimum `90-day` notice window (configurable by tier).
- **Expected Behaviour:** Injects `Deprecation` and `Sunset` headers on matching responses and dispatches migration notices via `MOD-13`.
- **Validation Rules:** Sunset date must be strictly in the future and satisfy minimum notice period.
- **Exception Handling:** Blocks retirement transition if active critical consumers have not acknowledged migration unless emergency override is signed off.
- **Testable Acceptance Criteria:** Deprecated route emits `Deprecation` and `Sunset` headers and logs consumer usage for migration tracking.

#### `FR-INT-020` — API Contract Lifecycle State Machine (`Must Have`)
- **Description:** Enforce controlled lifecycle transitions (`DRAFT` -> `REVIEW` -> `APPROVED` -> `PUBLISHED` -> `DEPRECATED` -> `RETIRED`) for all registered API versions.
- **Actor / Component:** API Architect / Integration Admin
- **Preconditions:** Contract record exists in registry.
- **Expected Behaviour:** Validates transition preconditions, records approver identity and timestamp, and emits audit events to `MOD-19`.
- **Validation Rules:** Direct transition from `DRAFT` to `PUBLISHED` without `APPROVED` is forbidden.
- **Exception Handling:** Returns `409 Conflict` on invalid state transition.
- **Testable Acceptance Criteria:** Unauthorized jump from `DRAFT` to `PUBLISHED` fails; valid progression records full audit trail.

#### `FR-INT-021` — Schema Registry & Payload Compatibility Validation (`Must Have`)
- **Description:** Maintain reusable JSON Schema `2020-12` definitions for canonical domain entities and integration events with compatibility modes (`BACKWARD`, `FORWARD`, `FULL`).
- **Actor / Component:** Integration Architect
- **Preconditions:** Schema namespace and owning module are registered.
- **Expected Behaviour:** Versions schemas immutably and validates candidate payloads against active schema versions.
- **Validation Rules:** Published schema versions are immutable; edits require a new version increment.
- **Exception Handling:** Returns `422 Unprocessable Entity` listing exact schema validation errors.
- **Testable Acceptance Criteria:** Modifying a published schema in place is blocked; new compatible version registers cleanly.

#### `FR-INT-022` — API Client Application & Credential Onboarding (`Must Have`)
- **Description:** Register internal services and authorized external client applications with scoped permissions, owner metadata, environment tag, and credential lifecycle rules.
- **Actor / Component:** Integration Admin / Partner Admin
- **Preconditions:** Approved integration onboarding request exists (`MOD-17` / `MOD-19`).
- **Expected Behaviour:** Creates `IntegrationClient`, issues opaque/JWT client credentials (stored hashed only), and links allowed scopes.
- **Validation Rules:** Client secret/API key is displayed once at issuance and never stored in plaintext.
- **Exception Handling:** Rejects registration if owner contact or purpose is missing.
- **Testable Acceptance Criteria:** Database inspection confirms only salted cryptographic hash of API key is persisted.

#### `FR-INT-023` — Zero-Downtime Client Credential Rotation & Revocation (`Must Have`)
- **Description:** Support dual-active grace windows (`up to 72 hours`) during API key/client secret rotation and immediate emergency revocation.
- **Actor / Component:** Integration Admin / Security Admin (`MOD-19`)
- **Preconditions:** Active `IntegrationClient` exists.
- **Expected Behaviour:** Issues secondary credential alongside primary during rotation; invalidates old credential on expiry or immediately upon revocation.
- **Validation Rules:** At most 2 active credentials per client simultaneously; revoked credentials cannot be reactivated.
- **Exception Handling:** Emits immediate revocation event to gateway cache and `MOD-19` audit log.
- **Testable Acceptance Criteria:** Both old and new keys succeed during grace window; emergency revoke blocks compromised key within `<= 5 seconds`.

### 24.4 Internal Module-to-Module Interoperability

#### `FR-INT-024` — Strict Module Boundary & Zero Cross-Schema Direct DB Access (`Must Have`)
- **Description:** Enforce architectural and contract governance prohibiting any module from querying another module's PostgreSQL schema directly; all cross-module reads/writes must traverse versioned internal service interfaces, REST APIs, or domain events.
- **Actor / Component:** All Modules (`MOD-01`–`MOD-20`)
- **Preconditions:** Module interface contract is registered in `MOD-20`.
- **Expected Behaviour:** Registers explicit internal contracts (`InternalServiceContract`) and validates cross-module dependencies in CI and runtime.
- **Validation Rules:** Every cross-module call must reference a registered contract ID and owning module.
- **Exception Handling:** Flags unregistered cross-module calls as contract violations in CI and audit telemetry.
- **Testable Acceptance Criteria:** Dependency matrix reconciles 100% of cross-module interactions against registered contracts.

#### `FR-INT-025` — Internal Synchronous Service-to-Service Contract Invocation (`Must Have`)
- **Description:** Provide a standardized internal invocation pattern (in-process typed Python `Protocol` within the Modular Monolith, or authenticated HTTP/JSON for isolated services) with uniform timeouts and error mapping.
- **Actor / Component:** Internal Module Services
- **Preconditions:** Caller and callee modules have an approved `InternalServiceContract`.
- **Expected Behaviour:** Validates request DTOs via Pydantic/JSON Schema, propagates `correlation_id` and principal context, and returns typed responses.
- **Validation Rules:** Internal calls must not bypass authorization context unless explicitly designated as system-scoped.
- **Exception Handling:** Maps callee domain exceptions into standardized internal error codes.
- **Testable Acceptance Criteria:** In-process and out-of-process invocations obey identical contract schemas and error semantics.

#### `FR-INT-026` — Canonical Identifier & Cross-Module Reference Resolution (`Must Have`)
- **Description:** Define canonical immutable reference formats (e.g., `student_id`, `employee_id`, `course_id`, `receipt_id`, `tenant_unit_id`) so modules exchange stable opaque IDs rather than mutable natural keys.
- **Actor / Component:** Integration Architect / All Modules
- **Preconditions:** Canonical identifier registry is maintained.
- **Expected Behaviour:** Validates cross-module payload references against canonical ID patterns and owning-module rules.
- **Validation Rules:** No module may treat another module's mutable display name or roll number as a foreign key without canonical ID.
- **Exception Handling:** Rejects payloads containing unmapped or malformed cross-module identifier formats.
- **Testable Acceptance Criteria:** All cross-module event and API payloads reference verified canonical UUID/URN identifiers.

#### `FR-INT-027` — Isolated AI/RAG Service (`ai_rag_service`) Gateway Mediation (`Must Have`)
- **Description:** Mediate all interactions between core MSU DI modules and the isolated `SUB-AI-01` (`ai_rag_service`) (per `SYSTEM_ARCHITECTURE.md`) through `MOD-20` contracts, rate limits, PII scrubbing checks, and audit trails.
- **Actor / Component:** API Gateway & `ai_rag_service`
- **Preconditions:** `ai_rag_service` is registered as an isolated internal consumer/provider with strict scope boundaries.
- **Expected Behaviour:** Routes authorized RAG queries, enforces read-only scoped retrieval permissions, strips prohibited PII fields, and logs model/latency metadata.
- **Validation Rules:** `ai_rag_service` cannot hold direct write privileges to core academic, exam, or financial tables.
- **Exception Handling:** Returns `403 Forbidden` if AI service attempts write-scoped or unauthorized PII endpoints.
- **Testable Acceptance Criteria:** Simulated AI query against restricted `MOD-04` raw exam-paper endpoint is blocked at gateway.

#### `FR-INT-028` — Modular Monolith to Service Extraction Readiness (`Should Have`)
- **Description:** Ensure every internal contract is transport-agnostic so a module extracted from the Modular Monolith into a standalone service requires configuration updates in `MOD-20` rather than caller rewrites.
- **Actor / Component:** Platform Architect
- **Preconditions:** Internal contract adheres to JSON-serializable DTOs with zero shared mutable memory.
- **Expected Behaviour:** Allows switching a module binding from `IN_PROCESS` to `HTTP_INTERNAL` in route/contract metadata.
- **Validation Rules:** Contract payloads must pass JSON Schema serialization round-trip tests.
- **Exception Handling:** Blocks contract registration if non-serializable ORM model objects leak across module boundaries.
- **Testable Acceptance Criteria:** Switching a synthetic module from `IN_PROCESS` to `HTTP_INTERNAL` passes contract tests with zero caller code changes.

### 24.5 Event-Driven Architecture & Asynchronous Messaging

#### `FR-INT-029` — Standardized Domain Event Envelope (`Must Have`)
- **Description:** Require every asynchronous domain event to conform to a canonical envelope (`event_id`, `event_type`, `schema_version`, `source_module`, `occurred_at`, `correlation_id`, `causation_id`, `subject_id`, `data_classification`, `payload`).
- **Actor / Component:** Event Producers (`MOD-01`–`MOD-20`)
- **Preconditions:** Event type is registered in `EventCatalog`.
- **Expected Behaviour:** Validates envelope and payload against JSON Schema `2020-12` prior to broker publication.
- **Validation Rules:** `event_id` must be UUIDv4; `occurred_at` must be UTC ISO-8601; `source_module` must match registered producer.
- **Exception Handling:** Rejects non-conforming events at publish boundary and logs producer contract error.
- **Testable Acceptance Criteria:** Event missing `correlation_id` or failing payload schema is rejected before entering queue.

#### `FR-INT-030` — Transactional Outbox Pattern for Reliable Event Publishing (`Must Have`)
- **Description:** Support a transactional outbox table per producing module (or shared outbox relay contract) so database state changes and domain event creation commit atomically.
- **Actor / Component:** Producing Modules & Outbox Relay Worker
- **Preconditions:** Module performs a state-changing database transaction.
- **Expected Behaviour:** Writes event record inside the same DB transaction; asynchronous relay worker publishes pending rows to message broker and marks them `PUBLISHED`.
- **Validation Rules:** Outbox rows must be processed in causal order per aggregate key where required.
- **Exception Handling:** Retries transient broker failures with exponential backoff; alerts if outbox lag exceeds SLA threshold.
- **Testable Acceptance Criteria:** Simulated broker outage during DB commit preserves 100% of events in outbox and publishes upon recovery.

#### `FR-INT-031` — Event Catalog & Producer-Consumer Subscription Governance (`Must Have`)
- **Description:** Maintain a central registry of event topics, authorized producer modules, subscribed consumer modules, delivery semantics, and retention windows.
- **Actor / Component:** Integration Admin / Module Owners
- **Preconditions:** Event schema is approved in schema registry.
- **Expected Behaviour:** Registers `EventSubscription` bindings, enforces least-privilege topic ACLs, and prevents unauthorized modules from subscribing to restricted events.
- **Validation Rules:** Only the authoritative owning module may publish a given `event_type`.
- **Exception Handling:** Denies publication from unauthorized module with `403` and logs security event.
- **Testable Acceptance Criteria:** Non-owning module attempting to emit `exam.result.published` is rejected.

#### `FR-INT-032` — At-Least-Once Delivery & Consumer Idempotency Enforcement (`Must Have`)
- **Description:** Guarantee at-least-once event delivery and provide a standardized consumer deduplication ledger (`processed_event_id` + `consumer_module`) so duplicate deliveries never corrupt state.
- **Actor / Component:** Event Consumers & Event Dispatcher
- **Preconditions:** Consumer subscribes to an active event topic.
- **Expected Behaviour:** Checks deduplication store before executing side effects; skips already-processed `event_id` values cleanly.
- **Validation Rules:** Deduplication retention window must exceed maximum retry + replay window (minimum `7 days`).
- **Exception Handling:** Logs duplicate delivery count metric without raising false failure alerts.
- **Testable Acceptance Criteria:** Re-delivering the same `event_id` three times produces exactly one downstream state mutation.

#### `FR-INT-033` — Dead-Letter Queue (DLQ) Capture & Poison-Message Isolation (`Must Have`)
- **Description:** Route events that exhaust maximum delivery retries or fail non-retryable validation into an isolated `DeadLetterRecord` queue without blocking healthy traffic.
- **Actor / Component:** Event Dispatcher / Queue Worker
- **Preconditions:** Event fails delivery beyond configured `max_retries`.
- **Expected Behaviour:** Persists failed event envelope, error code, sanitized failure reason, retry count, and timestamps in DLQ; emits alert.
- **Validation Rules:** Sensitive payload fields in DLQ must be encrypted at rest and masked in operational views.
- **Exception Handling:** Alerts integration operations when DLQ depth exceeds threshold.
- **Testable Acceptance Criteria:** Poison message moves to DLQ after `N` retries while subsequent valid events continue processing unhindered.

#### `FR-INT-034` — Controlled DLQ Inspection & Audited Event Replay (`Must Have`)
- **Description:** Allow authorized Integration Operators to inspect sanitized DLQ metadata and trigger targeted or batch replay of resolved events with full audit logging.
- **Actor / Component:** Integration Operator / Admin
- **Preconditions:** Root cause is resolved and operator holds `integration:dlq:replay` permission.
- **Expected Behaviour:** Re-enqueues selected `DeadLetterRecord` items with a new `replay_batch_id` while preserving original `event_id` and `correlation_id`.
- **Validation Rules:** Bulk replay above `1000` events requires secondary approval or explicit rate throttling.
- **Exception Handling:** Marks record `REPLAY_FAILED` if replay fails again without creating infinite loops.
- **Testable Acceptance Criteria:** Replaying a resolved DLQ item updates status to `REPLAYED` and writes audit event to `MOD-19`.

#### `FR-INT-035` — Event Ordering & Partition Key Support (`Should Have`)
- **Description:** Support optional aggregate partition keys (e.g., `student_id`, `invoice_id`) so ordered state transitions for the same entity process sequentially.
- **Actor / Component:** Event Dispatcher
- **Preconditions:** Event type declares `ordering_required = true` and `partition_key_path`.
- **Expected Behaviour:** Routes events sharing the same partition key to the same ordered consumer lane/partition.
- **Validation Rules:** Events lacking declared partition key are rejected on ordered topics.
- **Exception Handling:** Pauses only the affected partition lane on transient failure if strict ordering is configured.
- **Testable Acceptance Criteria:** Sequence `CREATED -> PAID -> SETTLED` for one invoice is processed strictly in order.

#### `FR-INT-036` — Server-Sent Events (SSE) Real-Time Push Stream Governance (`Should Have`)
- **Description:** Provide governed, authenticated Server-Sent Events (SSE) endpoints for unidirectional real-time status updates (e.g., batch import progress, notification badges, queue job status).
- **Actor / Component:** API Gateway & Event Stream Service
- **Preconditions:** Caller holds valid bearer token and topic read scope.
- **Expected Behaviour:** Establishes HTTPS SSE stream with heartbeat keep-alives, `Last-Event-ID` resume support, and per-user concurrent connection limits.
- **Validation Rules:** Max concurrent SSE connections per user defaults to `3`; idle timeout enforces clean reconnect.
- **Exception Handling:** Terminates stream gracefully on token expiry or revocation.
- **Testable Acceptance Criteria:** Client reconnecting with `Last-Event-ID` receives missed events within buffer window without duplication.

### 24.6 External System Connectors & Anti-Corruption Layer (ACL)

#### `FR-INT-037` — External Connector Registry & Authorization Gate (`Must Have`)
- **Description:** Maintain a central registry of all external integration connectors (`ExternalConnector`) with explicit `authorization_status` (`SYNTHETIC_ONLY`, `PENDING_APPROVAL`, `AUTHORIZED`, `SUSPENDED`).
- **Actor / Component:** Integration Admin & Institutional Authority (`MOD-17`)
- **Preconditions:** External system integration proposal is documented.
- **Expected Behaviour:** Enforces that connectors default to `SYNTHETIC_ONLY` (mock adapter) and cannot switch to live endpoints without signed institutional authorization.
- **Validation Rules:** Live external endpoint URLs are rejected unless `authorization_status == AUTHORIZED` and `environment == PRODUCTION`.
- **Exception Handling:** Blocks live outbound connection attempts and logs policy violation to `MOD-19`.
- **Testable Acceptance Criteria:** Attempt to activate live external connector in prototype mode fails closed with `403`.

#### `FR-INT-038` — Anti-Corruption Layer (ACL) Protocol Adapter Pattern (`Must Have`)
- **Description:** Isolate every external provider behind a typed adapter interface (`Protocol` contract) that translates external schemas, error codes, and semantics into MSU DI canonical models.
- **Actor / Component:** Integration Engineer / Connector Runtime
- **Preconditions:** Canonical domain port interface is defined.
- **Expected Behaviour:** Ensures domain modules (`MOD-01`–`MOD-19`) depend only on internal interfaces and never import vendor-specific SDKs or external payloads directly.
- **Validation Rules:** Every external connector must provide both a `SyntheticMockAdapter` and a contract test suite.
- **Exception Handling:** Maps vendor-specific HTTP/SOAP/XML errors into standardized MSU DI `ConnectorError` categories.
- **Testable Acceptance Criteria:** Swapping payment or SMS provider mock adapters requires zero changes to `MOD-05` or `MOD-13`.

#### `FR-INT-039` — Synthetic Sandbox & Mock Adapter Enforcement Mode (`Must Have`)
- **Description:** Provide deterministic synthetic mock adapters for all external categories (SSO, Payment, Email/SMS, DigiLocker/NAD/ABC, Legacy ERP, AI/LLM) for development, testing, and Termux validation.
- **Actor / Component:** Developer / QA Engineer
- **Preconditions:** Environment flag `INTEGRATION_MODE=SYNTHETIC` is active.
- **Expected Behaviour:** Simulates success, timeout, rate-limit, malformed-payload, and partial-failure scenarios deterministically without making live external network calls.
- **Validation Rules:** Zero real credentials, real student PII, or live university endpoints permitted in synthetic mode.
- **Exception Handling:** Any accidental outbound HTTP call to non-allowlisted hosts in test mode is blocked and fails the test.
- **Testable Acceptance Criteria:** Full end-to-end integration test suite runs offline with 100% deterministic mock adapters.

#### `FR-INT-040` — Institutional SSO / OIDC / SAML Identity Connector Contract (`Must Have`)
- **Description:** Define a standardized connector contract between `MOD-01` (IAM) and external identity providers (OIDC/OAuth2/SAML 2.0) mediated by `MOD-20` secret and health governance.
- **Actor / Component:** API Gateway / `MOD-01`
- **Preconditions:** Approved IdP metadata and JWKS URI are configured.
- **Expected Behaviour:** Validates IdP assertions, maps approved claims to canonical `MOD-01` attributes, and enforces strict clock-skew and nonce checks.
- **Validation Rules:** Rejects unsigned assertions or unverified issuer URLs.
- **Exception Handling:** Falls back to safe error response and logs IdP outage without locking out emergency local break-glass accounts (`MOD-19`).
- **Testable Acceptance Criteria:** Synthetic OIDC mock IdP login completes claim mapping and fails closed on altered signature.

#### `FR-INT-041` — Payment Gateway Connector Contract (MOD-05 Mediation) (`Must Have`)
- **Description:** Provide a PCI-conscious connector boundary for `MOD-05` (Fee & Financial Management) supporting hosted checkout initiation, signed webhook reconciliation, refund status sync, and settlement polling—never storing raw card/PAN/CVV data.
- **Actor / Component:** `MOD-05` & Payment Connector
- **Preconditions:** Authorized payment provider configuration exists (or synthetic mock).
- **Expected Behaviour:** Signs outbound initiation requests, enforces idempotency keys, verifies inbound webhook HMAC signatures, and forwards canonical settlement events to `MOD-05`.
- **Validation Rules:** Raw PAN, CVV, or banking PINs must never enter `MOD-20` logs, queues, or storage.
- **Exception Handling:** Routes mismatched webhook signatures to security alert queue (`MOD-19`) and rejects with `401`.
- **Testable Acceptance Criteria:** Duplicate payment webhook updates `MOD-05` exactly once; tampered signature is rejected and audited.

#### `FR-INT-042` — Communication Channel Connector Contract (Email, SMS, Push) (`Must Have`)
- **Description:** Mediate outbound Email (SMTP/API), SMS gateway, and Push notification delivery for `MOD-13` with provider failover, bounce/delivery receipt ingestion, and per-provider rate caps.
- **Actor / Component:** `MOD-13` & Messaging Connectors
- **Preconditions:** Provider credentials and templates are configured.
- **Expected Behaviour:** Dispatches notifications asynchronously, tracks provider message IDs, and normalizes delivery receipts back to `MOD-13`.
- **Validation Rules:** Respects DND/opt-out flags provided by `MOD-13`; masks OTP/secret content in logs.
- **Exception Handling:** Fails over to secondary mock/configured provider when primary circuit opens.
- **Testable Acceptance Criteria:** Simulated primary SMS outage automatically routes to secondary adapter and records failover metric.

#### `FR-INT-043` — National Academic & Government Interoperability Connector (NAD / ABC / DigiLocker / AISHE) (`Should Have`)
- **Description:** Define governed, consent-aware connector contracts for future authorized integration with Indian higher-education registries (Academic Bank of Credits, National Academic Depository, DigiLocker, AISHE, Scholarship Portals).
- **Actor / Component:** `MOD-02`, `MOD-04`, `MOD-17`, `MOD-18`
- **Preconditions:** Explicit written institutional authorization, student consent record (`MOD-19`), and regulatory API credentials exist.
- **Expected Behaviour:** Transforms verified MSU DI academic records into standard XML/JSON exchange formats, validates schema compliance, and logs every data-transfer receipt.
- **Validation Rules:** Consent verification token from `MOD-19` is mandatory for student-level personal academic transfers.
- **Exception Handling:** Rejects transfer if consent is revoked or schema validation fails; queues retryable network errors.
- **Testable Acceptance Criteria:** Synthetic ABC/NAD export passes schema validation and blocks transfer when consent flag is absent.

#### `FR-INT-044` — Legacy Campus System & File-Drop Bridge Connector (`Should Have`)
- **Description:** Support controlled coexistence with legacy university databases or file-based exports via scheduled SFTP/CSV/JSON ingestion bridges with staging validation and reconciliation.
- **Actor / Component:** Integration Operator / Legacy Systems
- **Preconditions:** Approved `DataMappingSpec` and staging schema exist.
- **Expected Behaviour:** Ingests batch files, computes checksums, validates rows in staging, quarantines malformed records, and invokes owning-module APIs.
- **Validation Rules:** Rejects files with invalid encoding, missing mandatory columns, or duplicate file checksums.
- **Exception Handling:** Generates row-level error report without aborting valid rows when partial-commit mode is configured.
- **Testable Acceptance Criteria:** Synthetic legacy student CSV import processes valid rows and isolates malformed rows into error report.

#### `FR-INT-045` — External Webhook & Callback Inbound Verification Gateway (`Must Have`)
- **Description:** Provide a dedicated inbound callback endpoint (`/api/v1/integration/inbound/{connector_code}`) that verifies provider cryptographic signatures, timestamps, replay nonces, and IP allowlists.
- **Actor / Component:** External Providers & Inbound Gateway
- **Preconditions:** Connector has configured `webhook_secret_ref` and signature algorithm.
- **Expected Behaviour:** Validates HMAC/asymmetric signature over raw request body, checks timestamp freshness (`<= 300 seconds`), deduplicates provider event IDs, and dispatches internally.
- **Validation Rules:** Rejects unsigned, expired-timestamp, or replayed inbound callbacks.
- **Exception Handling:** Returns `401 Unauthorized` on bad signature and alerts `MOD-19` on repeated forgery attempts.
- **Testable Acceptance Criteria:** Replayed callback older than `300 seconds` is rejected; valid signed callback dispatches once.

### 24.7 Outbound Webhooks & Partner Event Subscriptions

#### `FR-INT-046` — Outbound Webhook Endpoint Registration & Verification Challenge (`Must Have`)
- **Description:** Allow authorized partner/internal consumers to register HTTPS webhook target URLs and verify endpoint ownership via a synchronous cryptographic challenge handshake.
- **Actor / Component:** Partner Admin / Integration Admin
- **Preconditions:** Consumer client is active and permitted to subscribe to target event types.
- **Expected Behaviour:** Sends challenge token to target HTTPS URL; activates `WebhookSubscription` only after exact challenge echo.
- **Validation Rules:** Target URL must use `https://`, resolve to non-private/non-link-local IP (SSRF protection), and exclude localhost/metadata IPs.
- **Exception Handling:** Blocks registration if URL fails SSRF check or challenge times out.
- **Testable Acceptance Criteria:** Webhook targeting `http://169.254.169.254` or private RFC 1918 IP is rejected with `422`.

#### `FR-INT-047` — Signed Outbound Webhook Delivery with Timestamped HMAC (`Must Have`)
- **Description:** Sign every outbound webhook HTTP POST with HMAC-SHA256 using the subscription's per-endpoint secret over `<timestamp>.<raw_payload>` and include `X-MSUDI-Signature`, `X-MSUDI-Timestamp`, and `X-MSUDI-Event-Id`.
- **Actor / Component:** Webhook Delivery Worker
- **Preconditions:** `WebhookSubscription` is `ACTIVE`.
- **Expected Behaviour:** Serializes filtered payload, computes signature, sends POST with strict timeout (`5000 ms`), and records `WebhookDeliveryAttempt`.
- **Validation Rules:** Payload must exclude fields outside the subscription's approved data-minimization projection.
- **Exception Handling:** Treats non-2xx responses and timeouts as failed deliveries eligible for retry.
- **Testable Acceptance Criteria:** Receiver verifies HMAC signature cleanly; response status and latency are logged per attempt.

#### `FR-INT-048` — Webhook Exponential Backoff, Auto-Disable & Recovery (`Must Have`)
- **Description:** Retry failed outbound webhook deliveries using exponential backoff with jitter (e.g., `1m, 5m, 15m, 1h, 6h, 24h`) and auto-pause chronically failing endpoints.
- **Actor / Component:** Webhook Delivery Worker
- **Preconditions:** Delivery attempt failed with `5xx`, `429`, or network timeout.
- **Expected Behaviour:** Schedules next retry; after consecutive failure threshold (e.g., `20` failures or `72 hours` continuous failure), transitions subscription to `AUTO_PAUSED` and notifies owner.
- **Validation Rules:** `4xx` client errors (except `408`/`429`) are treated as non-retryable after 1 diagnostic check.
- **Exception Handling:** Moves exhausted deliveries to webhook DLQ for manual inspection/replay.
- **Testable Acceptance Criteria:** Simulated endpoint returning `500` follows backoff schedule and auto-pauses at configured threshold.

#### `FR-INT-049` — Webhook Secret Rotation with Dual-Signature Transition (`Should Have`)
- **Description:** Support zero-downtime webhook signing secret rotation by emitting dual signatures (`v1` primary + `v1_prev` previous) during a configurable transition window.
- **Actor / Component:** Partner Admin / Webhook Delivery Worker
- **Preconditions:** Active `WebhookSubscription` requests secret rotation.
- **Expected Behaviour:** Generates new secret, signs outbound payloads with both active and previous secrets for up to `24 hours`, then retires previous secret.
- **Validation Rules:** Rotation action is audited in `MOD-19`.
- **Exception Handling:** Allows immediate retirement of compromised secret without waiting for grace period.
- **Testable Acceptance Criteria:** Receiver validating against either key succeeds during transition and rejects old key post-expiry.

#### `FR-INT-050` — Webhook Payload Minimization & Privacy Filtering (`Must Have`)
- **Description:** Apply subscription-level field projection rules so outbound webhooks carry minimal canonical identifiers or explicitly authorized attributes rather than full personal records.
- **Actor / Component:** Webhook Delivery Worker & Privacy Policy (`MOD-19`)
- **Preconditions:** Subscription has an approved `field_projection` policy.
- **Expected Behaviour:** Strips unapproved attributes prior to signing and delivery.
- **Validation Rules:** Restricted PII/sensitive fields cannot be added to external webhook projections without `MOD-19` privacy sign-off.
- **Exception Handling:** Blocks delivery and raises compliance alert if projection configuration is missing.
- **Testable Acceptance Criteria:** External webhook payload contains only whitelisted fields and zero unapproved PII attributes.

### 24.8 Data Mapping, Transformation & Batch Interoperability

#### `FR-INT-051` — Declarative Schema Mapping & Transformation Specifications (`Must Have`)
- **Description:** Define versioned, declarative `DataMappingSpec` records describing field-to-field mappings, type coercions, code-table lookups, default values, and normalization rules between external and canonical models.
- **Actor / Component:** Integration Architect
- **Preconditions:** Source and target schemas are registered in schema registry.
- **Expected Behaviour:** Executes deterministic transformations without arbitrary unsandboxed code execution.
- **Validation Rules:** All mandatory target fields must be mapped or explicitly defaulted.
- **Exception Handling:** Returns `422` during mapping validation if required target fields remain unmapped.
- **Testable Acceptance Criteria:** Dry-run transformation against synthetic fixture produces schema-valid canonical output.

#### `FR-INT-052` — Controlled Lookup & Reference Code Translation Tables (`Must Have`)
- **Description:** Maintain canonical cross-walk tables (`ReferenceCodeMapping`) translating external code sets (e.g., university category codes, state/country ISO codes, NAD degree codes, payment status codes) to MSU DI enums.
- **Actor / Component:** Integration Admin / Domain Owners
- **Preconditions:** Canonical enum is owned by an authoritative module.
- **Expected Behaviour:** Translates inbound/outbound codes deterministically and flags unmapped external codes.
- **Validation Rules:** Effective date ranges supported for historical code transitions.
- **Exception Handling:** Routes records with unmapped codes to quarantine/exception queue instead of silently defaulting.
- **Testable Acceptance Criteria:** Unrecognized external degree code triggers explicit `UNMAPPED_CODE` quarantine record.

#### `FR-INT-053` — Multi-Stage Data Ingestion & Transformation Pipeline (`Must Have`)
- **Description:** Execute inbound batch and stream transformations through explicit stages: `INGEST -> PARSE -> VALIDATE_SCHEMA -> TRANSFORM -> ENRICH_REF -> DEDUPLICATE -> DISPATCH -> RECONCILE`.
- **Actor / Component:** Transformation Pipeline Engine
- **Preconditions:** Active `IntegrationJob` and `DataMappingSpec` exist.
- **Expected Behaviour:** Records per-stage counts (received, valid, transformed, quarantined, dispatched) and persists immutable stage checkpoints.
- **Validation Rules:** Pipeline must support restart from last successful checkpoint without duplicating committed records.
- **Exception Handling:** Quarantines failed records into `TransformationErrorRecord` with exact field path and reason.
- **Testable Acceptance Criteria:** Pipeline run reports exact accounting (`received == dispatched + quarantined + skipped`).

#### `FR-INT-054` — Batch Import/Export Job Lifecycle & Progress Tracking (`Must Have`)
- **Description:** Manage asynchronous batch integration jobs (`QUEUED`, `RUNNING`, `PARTIAL_SUCCESS`, `COMPLETED`, `FAILED`, `CANCELLED`) with resumable chunking and downloadable error summaries.
- **Actor / Component:** Integration Operator / Owning Module
- **Preconditions:** Authorized user or scheduled job submits batch integration request.
- **Expected Behaviour:** Processes records in bounded chunks (e.g., `500` rows/chunk), updates progress metrics, and emits completion event.
- **Validation Rules:** File size and row count must stay within configured job limits; concurrent duplicate jobs on same dataset key are prevented.
- **Exception Handling:** Allows graceful cancellation between chunks without leaving half-written transactions.
- **Testable Acceptance Criteria:** 10,000-row synthetic batch completes in chunks with exact progress percentages and error report.

#### `FR-INT-055` — Data Format Neutrality (JSON, CSV, XML) with Safe Parsing (`Must Have`)
- **Description:** Support JSON (primary), RFC 4180 CSV, and strictly hardened XML (for government/legacy connectors) with XXE/entity-expansion and CSV formula-injection defenses.
- **Actor / Component:** Transformation Pipeline Engine
- **Preconditions:** Connector declares expected media type and schema.
- **Expected Behaviour:** Parses XML with DTD and external entities disabled (`defusedxml`-equivalent rules); neutralizes CSV cells starting with `=`, `+`, `-`, `@` on export.
- **Validation Rules:** UTF-8 encoding enforced; BOM handled cleanly.
- **Exception Handling:** Rejects malformed XML/XXE payloads with `400 Bad Request` and security telemetry event.
- **Testable Acceptance Criteria:** Synthetic XXE payload is rejected safely without reading local files or making network calls.

#### `FR-INT-056` — Cross-System Reconciliation & Drift Detection (`Must Have`)
- **Description:** Compare record counts, totals, and checksums between MSU DI owning modules and external systems (e.g., payment settlements, NAD uploads, legacy syncs) to detect synchronization drift.
- **Actor / Component:** Integration Operator / `MOD-05` / `MOD-17`
- **Preconditions:** Completed batch or daily sync window exists.
- **Expected Behaviour:** Produces `ReconciliationReport` highlighting missing, extra, or mismatched records without auto-mutating authoritative state.
- **Validation Rules:** Financial/exam discrepancies above zero trigger mandatory human review workflow.
- **Exception Handling:** Creates discrepancy ticket/alert if drift exceeds tolerance threshold.
- **Testable Acceptance Criteria:** Injecting 2 synthetic mismatched settlement records produces accurate `ReconciliationReport`.

#### `FR-INT-057` — PII Masking & Field Redaction During Transformation (`Must Have`)
- **Description:** Enforce field-level masking, hashing, or omission rules during outbound/analytics transformations based on `MOD-19` data classification tags.
- **Actor / Component:** Transformation Pipeline Engine
- **Preconditions:** Target contract specifies allowed data classification level.
- **Expected Behaviour:** Automatically strips or pseudonymizes restricted PII fields (e.g., Aadhaar/government IDs, phone, personal email) when destination lacks clearance.
- **Validation Rules:** Classification tags (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED_PII`) are mandatory on schema fields.
- **Exception Handling:** Aborts export job if unclassified sensitive fields are detected in restricted dataset.
- **Testable Acceptance Criteria:** Outbound analytics export strips `RESTRICTED_PII` fields automatically and logs redaction count.

### 24.9 Resilience, Retry, Circuit Breaking & Fault Tolerance

#### `FR-INT-058` — Configurable Retry Policies with Exponential Backoff & Jitter (`Must Have`)
- **Description:** Apply per-connector and per-route `RetryPolicy` rules defining retryable status codes (`408`, `429`, `502`, `503`, `504`), max attempts, base delay, cap delay, and full jitter.
- **Actor / Component:** API Gateway & Connector Runtime
- **Preconditions:** Outbound or async operation encounters transient error.
- **Expected Behaviour:** Retries only idempotent operations or operations carrying a verified idempotency key; respects upstream `Retry-After` headers.
- **Validation Rules:** Never retries non-idempotent POST requests lacking an idempotency key or `400`/`401`/`403`/`404`/`422` errors.
- **Exception Handling:** Escalates to fallback or DLQ once retry budget is exhausted.
- **Testable Acceptance Criteria:** Transient `503` succeeds on retry #2; non-idempotent POST without key does not auto-retry.

#### `FR-INT-059` — Per-Dependency Circuit Breaker State Machine (`Must Have`)
- **Description:** Implement isolated circuit breakers (`CLOSED`, `OPEN`, `HALF_OPEN`) per external connector and isolated internal service to prevent cascading failures.
- **Actor / Component:** Connector Runtime & Gateway
- **Preconditions:** `CircuitBreakerPolicy` defines failure-rate threshold, minimum call volume, open duration, and half-open probe count.
- **Expected Behaviour:** Opens circuit when error/timeout ratio breaches threshold, fast-fails calls during `OPEN`, and probes recovery in `HALF_OPEN`.
- **Validation Rules:** Circuit state transitions must emit metrics and operational alerts.
- **Exception Handling:** Returns `503 Service Unavailable` with `dependency_circuit_open` code while open.
- **Testable Acceptance Criteria:** Injecting 60% failure rate trips breaker to `OPEN`, fast-fails traffic, and closes after healthy probes.

#### `FR-INT-060` — Bulkhead Concurrency Isolation (`Must Have`)
- **Description:** Enforce bounded concurrency semaphores/worker pools per external connector and heavy internal endpoint so one slow dependency cannot exhaust shared platform threads.
- **Actor / Component:** API Gateway & Connector Runtime
- **Preconditions:** Connector defines `max_concurrent_calls` and `max_queue_depth`.
- **Expected Behaviour:** Rejects excess concurrent calls immediately with `503` once bulkhead capacity is full.
- **Validation Rules:** Bulkhead limits must be tuned below total worker pool capacity.
- **Exception Handling:** Logs bulkhead saturation events for capacity planning.
- **Testable Acceptance Criteria:** Saturating slow external SMS mock does not increase latency on unrelated `MOD-03` academic routes.

#### `FR-INT-061` — Graceful Degradation & Fallback Response Policies (`Should Have`)
- **Description:** Allow non-critical read integrations to serve bounded stale cache or structured degraded responses when an external dependency is unavailable.
- **Actor / Component:** Connector Runtime
- **Preconditions:** Route or connector explicitly enables `degraded_fallback_mode`.
- **Expected Behaviour:** Returns cached response annotated with `X-MSUDI-Data-Freshness: STALE` and `stale_since` timestamp, or safe partial payload.
- **Validation Rules:** Strict transactional workflows (fees, exam marks, auth, governance approvals) must never use stale fallback.
- **Exception Handling:** Fails closed with `503` if cache TTL exceeds maximum staleness bound.
- **Testable Acceptance Criteria:** Non-critical weather/holiday/external feed degrades gracefully; exam/fee routes fail closed.

#### `FR-INT-062` — Retry Budget & Storm Prevention (`Should Have`)
- **Description:** Enforce a global per-dependency retry budget (e.g., retries <= `20%` of active request volume) to prevent retry storms from amplifying outages.
- **Actor / Component:** Connector Runtime
- **Preconditions:** Dependency experiences elevated error rates.
- **Expected Behaviour:** Suppresses additional retries once retry budget is exceeded and fast-fails until error rate stabilizes.
- **Validation Rules:** Retry budget percentage configurable between `5%` and `25%`.
- **Exception Handling:** Emits `retry_budget_exhausted` metric.
- **Testable Acceptance Criteria:** Under sustained outage, total outbound load stays bounded at `<= 1.2x` baseline traffic.

### 24.10 Security, Privacy & Governance Controls for Integrations

#### `FR-INT-063` — Outbound Egress Allowlisting & SSRF Protection (`Must Have`)
- **Description:** Restrict all outbound connector and webhook HTTP calls to explicitly registered, DNS-validated public hostnames/CIDRs, blocking loopback, private RFC 1918, link-local, and cloud metadata addresses.
- **Actor / Component:** Connector Runtime & Webhook Worker
- **Preconditions:** Outbound call targets an external URL.
- **Expected Behaviour:** Resolves DNS at connection time (preventing DNS rebinding), verifies resolved IP against deny/allow lists, and rejects disallowed targets.
- **Validation Rules:** HTTP redirects (`3xx`) on outbound webhooks are disabled or re-validated against SSRF rules.
- **Exception Handling:** Blocks request, logs `SSRF_BLOCKED` security event to `MOD-19`, and returns safe error.
- **Testable Acceptance Criteria:** Synthetic redirect to `127.0.0.1` or `169.254.169.254` is blocked before socket connect.

#### `FR-INT-064` — Secret Reference Abstraction (Zero Plaintext Secrets in Config/DB) (`Must Have`)
- **Description:** Store only opaque secret references (`secret_ref` URIs) in `MOD-20` configuration tables; resolve actual API keys, OAuth secrets, and signing keys at runtime from the approved secret store (`MOD-19`).
- **Actor / Component:** Integration Admin & Runtime
- **Preconditions:** Secret is provisioned in institutional secret manager or environment vault.
- **Expected Behaviour:** Fetches secret into memory on demand with short TTL cache and redacts secret values from all logs, traces, and API responses.
- **Validation Rules:** API responses must never echo raw secret values after initial creation.
- **Exception Handling:** Fails connector initialization cleanly if referenced secret is missing or expired.
- **Testable Acceptance Criteria:** Full dump of `integration` schema tables contains zero plaintext credentials.

#### `FR-INT-065` — Mutual TLS (mTLS) Support for High-Trust Integrations (`Should Have`)
- **Description:** Support client-certificate mutual TLS (`mTLS`) for high-trust inter-service, banking, and government interoperability channels when required by partner policy.
- **Actor / Component:** API Gateway & External Connectors
- **Preconditions:** Client/server certificates are issued and pinned in trust store.
- **Expected Behaviour:** Validates peer certificate chain, Subject Alternative Name (SAN), expiry, and CRL/OCSP status.
- **Validation Rules:** Alerts `30 days` and `7 days` prior to certificate expiration.
- **Exception Handling:** Rejects expired or unpinned certificates with `403`/TLS alert and notifies `MOD-19`.
- **Testable Acceptance Criteria:** Connector with expired test client certificate is rejected during handshake.

#### `FR-INT-066` — Integration Security Policy Synchronization with MOD-19 (`Must Have`)
- **Description:** Consume active IP blocklists, revoked token/client lists, and emergency kill-switch directives from `MOD-19` with near-real-time propagation.
- **Actor / Component:** API Gateway & `MOD-19`
- **Preconditions:** `MOD-19` publishes a security policy update or incident containment event.
- **Expected Behaviour:** Applies blocklist/revocation within `<= 5 seconds` across gateway instances and confirms enforcement receipt.
- **Validation Rules:** Policy updates must be signed/authenticated from `MOD-19`.
- **Exception Handling:** Retains last known good security policy if sync channel briefly drops and alerts SRE.
- **Testable Acceptance Criteria:** `MOD-19` client suspension blocks gateway access within `5 seconds`.

#### `FR-INT-067` — Consent & Purpose Verification for External Personal Data Sharing (`Must Have`)
- **Description:** Verify active purpose authorization and user consent tokens via `MOD-19` before transmitting personal data to any external system (e.g., placement partners, NAD/ABC, external exam agencies).
- **Actor / Component:** External Connectors & `MOD-19`
- **Preconditions:** Outbound payload is tagged with personal data classification.
- **Expected Behaviour:** Queries or validates signed consent assertion from `MOD-19`; blocks transmission if consent is absent, expired, or purpose mismatches.
- **Validation Rules:** Every external PII transfer records `consent_ref_id`, `purpose_code`, and `data_categories` in audit log.
- **Exception Handling:** Returns `403 Consent Required` and skips record in batch transfer.
- **Testable Acceptance Criteria:** External transfer without valid `MOD-19` consent token is blocked and audited.

#### `FR-INT-068` — Immutable Integration Audit Trail Emission to MOD-19 (`Must Have`)
- **Description:** Emit structured, tamper-evident audit events to `MOD-19` for all administrative mutations (route changes, credential issuance/revocation, connector activation, DLQ replay, kill-switch toggles) and security denials.
- **Actor / Component:** All `MOD-20` Control Plane Components
- **Preconditions:** Auditable control-plane action or security event occurs.
- **Expected Behaviour:** Publishes canonical `AuditEvent` with actor ID, role, source IP, correlation ID, before/after state diff (redacted), and outcome.
- **Validation Rules:** Control-plane mutations must not silently succeed if audit emission cannot be durably queued.
- **Exception Handling:** Uses transactional outbox for audit events when `MOD-19` ingestion endpoint is temporarily unreachable.
- **Testable Acceptance Criteria:** 100% of route, client, and connector mutations produce matching immutable `MOD-19` audit entries.

#### `FR-INT-069` — Emergency Connector & Route Kill Switch (`Must Have`)
- **Description:** Provide an immediate administrative kill switch allowing authorized Security/Integration Admins to suspend a specific external connector, webhook subscription, or API route during an active incident.
- **Actor / Component:** Security Admin (`MOD-19`) / Integration Admin
- **Preconditions:** Active incident or suspected credential compromise.
- **Expected Behaviour:** Immediately transitions target status to `SUSPENDED`, halts outbound dispatch/inbound routing, and returns `503`.
- **Validation Rules:** Requires MFA-authenticated privileged session and mandatory incident reason code.
- **Exception Handling:** Logs high-priority audit record and notifies owning module leads via `MOD-13`.
- **Testable Acceptance Criteria:** Activating kill switch halts traffic on target connector within `<= 5 seconds` without impacting other connectors.

#### `FR-INT-070` — Separation of Duties (SoD) for Production Connector Activation (`Must Have`)
- **Description:** Enforce dual-control approval so the engineer who configures an external connector or API route cannot self-approve its promotion to `AUTHORIZED` / `PUBLISHED` in production.
- **Actor / Component:** Integration Admin & Governance/Security Approver
- **Preconditions:** Connector or route promotion request is submitted.
- **Expected Behaviour:** Validates `approver_id != submitter_id` and confirms required security/privacy review sign-off.
- **Validation Rules:** Self-approval is strictly rejected at API and database constraint levels.
- **Exception Handling:** Returns `403 SoD Violation` and logs attempt to `MOD-19`.
- **Testable Acceptance Criteria:** Submitter attempting to approve own connector promotion receives `403`.

### 24.11 Monitoring, Observability, Alerting & Incident Support

#### `FR-INT-071` — Golden Signals Telemetry Collection (`Must Have`)
- **Description:** Collect structured real-time metrics for every route, internal contract, event topic, and external connector: request rate, error rate (`4xx`/`5xx`), latency percentiles (`p50`, `p95`, `p99`), and saturation.
- **Actor / Component:** API Gateway & Connector Runtime
- **Preconditions:** Traffic flows through `MOD-20` components.
- **Expected Behaviour:** Aggregates time-series metrics in `IntegrationHealthMetric` and exports Prometheus/OpenTelemetry-compatible telemetry.
- **Validation Rules:** Metric labels must exclude high-cardinality PII values (never use raw student IDs or emails as metric labels).
- **Exception Handling:** Drops telemetry export errors gracefully without degrading primary request latency.
- **Testable Acceptance Criteria:** Synthetic traffic generates accurate `p95` latency and error-rate rollups per route.

#### `FR-INT-072` — Structured JSON Access & Integration Logging with PII Redaction (`Must Have`)
- **Description:** Emit structured JSON logs for gateway ingress, outbound connector calls, and webhook deliveries containing `timestamp`, `correlation_id`, `trace_id`, `route_id`, `client_id`, `status`, and `duration_ms`.
- **Actor / Component:** API Gateway & Workers
- **Preconditions:** Logging pipeline is active.
- **Expected Behaviour:** Applies automatic regex/field-name scrubbing for `Authorization`, `Cookie`, `password`, `token`, `otp`, `pan`, and `aadhaar` before writing logs.
- **Validation Rules:** Raw request/response bodies are disabled in standard production logs.
- **Exception Handling:** Falls back to stderr JSON logging if central log shipper is unreachable.
- **Testable Acceptance Criteria:** Log inspection verifies zero bearer tokens or passwords appear in emitted JSON logs.

#### `FR-INT-073` — Connector & Dependency Health Checks (Liveness & Readiness) (`Must Have`)
- **Description:** Expose standardized `/health/live`, `/health/ready`, and per-connector synthetic health probe endpoints reporting `HEALTHY`, `DEGRADED`, or `UNAVAILABLE`.
- **Actor / Component:** Platform SRE / Orchestrator
- **Preconditions:** Connectors and broker connections are initialized.
- **Expected Behaviour:** Runs non-intrusive periodic health checks (respecting external provider rate limits) and updates connector health status.
- **Validation Rules:** Health endpoints expose minimal status publicly and detailed diagnostics only to authenticated SRE roles.
- **Exception Handling:** Marks dependency `DEGRADED` on elevated latency and `UNAVAILABLE` on consecutive probe failures.
- **Testable Acceptance Criteria:** Unauthenticated call to `/health/ready` returns status only; authenticated SRE view shows per-connector breakdown.

#### `FR-INT-074` — Threshold-Based Integration Alerting & Escalation (`Must Have`)
- **Description:** Evaluate configurable SLO alert rules (error-rate spike, latency breach, circuit open, DLQ growth, outbox lag, certificate expiry) and dispatch alerts via `MOD-13` and `MOD-19`.
- **Actor / Component:** Monitoring Engine
- **Preconditions:** `AlertRule` is active.
- **Expected Behaviour:** Deduplicates flapping alerts using cooldown windows and routes security-related anomalies to `MOD-19` and operational faults to Integration SRE.
- **Validation Rules:** Each alert rule must define severity (`INFO`, `WARN`, `HIGH`, `CRITICAL`), evaluation window, and owner group.
- **Exception Handling:** Suppresses duplicate alerts within cooldown period while incrementing occurrence count.
- **Testable Acceptance Criteria:** Simulated circuit-open event fires exactly one `HIGH` alert within `60 seconds`.

#### `FR-INT-075` — Integration Incident Record & Post-Incident Correlation (`Should Have`)
- **Description:** Create and track `IntegrationIncident` records linking affected routes/connectors, root-cause category, impacted modules, correlated DLQ batches, and resolution timeline.
- **Actor / Component:** Integration SRE / Incident Commander
- **Preconditions:** Critical alert triggers or operator opens an incident.
- **Expected Behaviour:** Associates telemetry snapshots and `MOD-19` security incident references (if security-related) without duplicating `MOD-19` security case management.
- **Validation Rules:** Resolution requires root-cause classification and remediation summary.
- **Exception Handling:** Prevents closure of `CRITICAL` incident while linked circuit breaker remains manually locked open without justification.
- **Testable Acceptance Criteria:** Incident links affected connector, timeline events, and recovery verification cleanly.

#### `FR-INT-076` — End-to-End Distributed Request Trace Inspection (`Should Have`)
- **Description:** Allow authorized operators to query an end-to-end timeline of an integration transaction by `correlation_id` across gateway ingress, internal module hops, events, and outbound calls.
- **Actor / Component:** Integration Operator / Support Engineer
- **Preconditions:** Valid `correlation_id` exists in trace/log index.
- **Expected Behaviour:** Returns sanitized chronological span list (component, duration, status code, retry count) with zero sensitive payload leakage.
- **Validation Rules:** Access requires `integration:traces:read` permission and is audited.
- **Exception Handling:** Returns `404 Not Found` if `correlation_id` is expired or unknown.
- **Testable Acceptance Criteria:** Querying a test `correlation_id` reconstructs gateway -> module -> event -> webhook sequence.

#### `FR-INT-077` — Integration SLA / SLO Compliance Reporting to MOD-18 (`Should Have`)
- **Description:** Publish aggregated, anonymized integration availability, latency, volume, and reliability summaries to `MOD-18` (Analytics) for executive platform health dashboards.
- **Actor / Component:** `MOD-20` & `MOD-18`
- **Preconditions:** Daily/hourly metric rollups exist.
- **Expected Behaviour:** Exposes read-only aggregated telemetry feeds to `MOD-18` without exposing raw client credentials or personal data.
- **Validation Rules:** Aggregates must contain zero PII or sensitive payload fragments.
- **Exception Handling:** Queues metric export retry if `MOD-18` ingestion pipeline is temporarily paused.
- **Testable Acceptance Criteria:** `MOD-18` receives hourly availability and error-budget rollups for all 20 modules.

### 24.12 Developer Portal Governance, Sandbox & Testing Support

#### `FR-INT-078` — Machine-Readable API Catalog & OpenAPI Discovery Endpoint (`Must Have`)
- **Description:** Expose authenticated API catalog metadata endpoints returning published OpenAPI `3.1.1` specs, schemas, deprecation dates, and rate-limit tiers for authorized developers and partners.
- **Actor / Component:** Module Developer / Authorized Partner
- **Preconditions:** API version is in `PUBLISHED` or `DEPRECATED` state.
- **Expected Behaviour:** Filters catalog visibility by caller scope (`INTERNAL_ONLY`, `PARTNER_RESTRICTED`, `PUBLIC_METADATA`).
- **Validation Rules:** `INTERNAL_ONLY` contracts are never exposed to external partner credentials.
- **Exception Handling:** Returns `403` if external client requests internal-only contract spec.
- **Testable Acceptance Criteria:** External partner lists only partner-scoped APIs; internal engineer sees full module catalog.

#### `FR-INT-079` — Isolated Integration Sandbox Environment & Synthetic Test Fixtures (`Must Have`)
- **Description:** Provide an isolated sandbox mode where authorized internal and partner developers can test API contracts, webhook signatures, and error scenarios against 100% synthetic fixtures.
- **Actor / Component:** Developer / Partner QA
- **Preconditions:** Sandbox client credentials are issued.
- **Expected Behaviour:** Routes sandbox keys strictly to synthetic mock handlers and clearly tags responses with `X-MSUDI-Environment: SANDBOX`.
- **Validation Rules:** Sandbox credentials cannot authenticate against production routes.
- **Exception Handling:** Returns `401` if a sandbox credential is presented to production ingress.
- **Testable Acceptance Criteria:** Sandbox key succeeds on synthetic test route and fails closed on production ingress.

#### `FR-INT-080` — Contract-Driven Automated Smoke & Regression Verification (`Must Have`)
- **Description:** Support automated verification tests validating every registered OpenAPI contract against live/sandbox module handlers for status codes, schema conformance, and error envelopes.
- **Actor / Component:** CI/CD Pipeline / QA Engineer
- **Preconditions:** Contract and handler are deployed in test environment.
- **Expected Behaviour:** Runs schema validation checks across positive and negative test cases and publishes pass/fail verification status.
- **Validation Rules:** Production contract promotion requires passing contract verification.
- **Exception Handling:** Blocks deployment pipeline on schema drift between implementation and OpenAPI spec.
- **Testable Acceptance Criteria:** Intentional response field mismatch fails CI contract verification test.

#### `FR-INT-081` — Webhook Test-Ping & Signature Diagnostic Tooling (`Should Have`)
- **Description:** Provide an API endpoint enabling authorized partners to trigger a synthetic `integration.webhook.ping` event to verify their receiver's TLS, reachability, and HMAC verification logic.
- **Actor / Component:** Partner Admin / Integration Admin
- **Preconditions:** `WebhookSubscription` is registered.
- **Expected Behaviour:** Sends signed synthetic ping event and returns HTTP status, latency, and verification diagnostics without exposing signing secret.
- **Validation Rules:** Rate-limited to prevent abuse (`max 10 pings/hour/subscription`).
- **Exception Handling:** Returns sanitized connection/TLS/HTTP error diagnostics if receiver fails.
- **Testable Acceptance Criteria:** Ping request returns receiver HTTP `200` and latency in milliseconds.

### 24.13 Configuration Management, Multi-Environment & Administration

#### `FR-INT-082` — Environment-Isolated Configuration Profiles (`Must Have`)
- **Description:** Maintain strictly separated integration configurations across `LOCAL_TERMUX`, `DEV`, `SANDBOX`, `STAGING`, and `PRODUCTION` environments.
- **Actor / Component:** Platform Engineer / Integration Admin
- **Preconditions:** Environment profile is initialized.
- **Expected Behaviour:** Prevents cross-environment credential or endpoint leakage by binding routes, connectors, and clients to explicit `environment` tags.
- **Validation Rules:** Production configuration imports must validate environment tag alignment.
- **Exception Handling:** Rejects configuration apply if `STAGING` or `SANDBOX` URL is referenced in `PRODUCTION`.
- **Testable Acceptance Criteria:** Cross-environment config mismatch fails validation before activation.

#### `FR-INT-083` — Versioned Configuration Snapshots & Safe Rollback (`Must Have`)
- **Description:** Capture immutable versioned snapshots of gateway routes, rate-limit policies, and mapping specs prior to every change so faulty updates can be rolled back atomically.
- **Actor / Component:** Integration Admin
- **Preconditions:** Configuration mutation is approved.
- **Expected Behaviour:** Assigns monotonic `config_version`, stores checksummed snapshot, and supports one-command rollback to a prior verified snapshot.
- **Validation Rules:** Rollback itself creates a new audit-logged configuration version rather than erasing history.
- **Exception Handling:** Aborts rollback if target snapshot fails current schema compatibility checks.
- **Testable Acceptance Criteria:** Rolling back a broken route config restores prior routing within `<= 10 seconds` with full audit trail.

#### `FR-INT-084` — Dry-Run Configuration Validation Before Activation (`Must Have`)
- **Description:** Provide a `/validate` dry-run mode for route, rate-limit, schema, and mapping updates that detects conflicts, syntax errors, and policy violations prior to committing changes.
- **Actor / Component:** Integration Admin / CI Pipeline
- **Preconditions:** Candidate configuration payload is submitted.
- **Expected Behaviour:** Executes full static, security, and collision checks without mutating live gateway state.
- **Validation Rules:** Validation output must list all errors deterministically.
- **Exception Handling:** Returns `200 OK` with `valid: false` and structured error array when issues exist.
- **Testable Acceptance Criteria:** Dry-run detects route collision and invalid regex without affecting active traffic.

#### `FR-INT-085` — Scheduled Maintenance Window & Controlled Drain Mode (`Should Have`)
- **Description:** Allow Integration Admins to schedule maintenance windows for specific connectors or routes, pausing outbound batch jobs and returning `503` with `Retry-After` during active windows.
- **Actor / Component:** Integration Admin / Platform SRE
- **Preconditions:** Approved maintenance window is scheduled.
- **Expected Behaviour:** Drains in-flight batch chunks cleanly, pauses new connector dispatches, and auto-resumes or awaits operator confirmation on completion.
- **Validation Rules:** Start time must precede end time; overlapping windows on same connector require confirmation.
- **Exception Handling:** Notifies subscribed consumers via `MOD-13` prior to maintenance start.
- **Testable Acceptance Criteria:** During maintenance window, connector pauses cleanly and resumes queued events afterward.

#### `FR-INT-086` — Connector Timeout, Rate & Quota Override Governance (`Should Have`)
- **Description:** Allow temporary time-bound overrides of connector rate limits or timeouts (e.g., during MSU Baroda annual admission or convocation peaks) with automatic expiration.
- **Actor / Component:** Integration Admin
- **Preconditions:** Base policy exists and change ticket reference is provided.
- **Expected Behaviour:** Applies override with explicit `expires_at` timestamp and reverts automatically to baseline policy upon expiration.
- **Validation Rules:** Override duration capped at `14 days` unless renewed; cannot disable authentication or audit logging.
- **Exception Handling:** Emits audit event on both activation and automatic reversion.
- **Testable Acceptance Criteria:** Temporary peak quota override auto-reverts at `expires_at` without manual intervention.

### 24.14 Interoperability Governance, Compliance & Cross-Module Continuity

#### `FR-INT-087` — Cross-Module Ownership Conflict Prevention (`Must Have`)
- **Description:** Enforce the authoritative Data & API Ownership Matrix in the registry so no two modules can register conflicting write authority over the same canonical entity or URI namespace.
- **Actor / Component:** API Architect / Registry Validator
- **Preconditions:** Module ownership table is loaded.
- **Expected Behaviour:** Validates every new route, event producer, and schema owner against the 20-module ownership matrix.
- **Validation Rules:** Only the authoritative owning module may publish primary write APIs and domain events for its entities.
- **Exception Handling:** Rejects conflicting registration with `409 Ownership Conflict`.
- **Testable Acceptance Criteria:** Attempt by `MOD-18` to register a write route under `/api/v1/finance/*` is rejected.

#### `FR-INT-088` — Standardized Pagination, Filtering & Sorting Contract (`Must Have`)
- **Description:** Enforce consistent cursor-based or bounded page-based pagination (`{data, meta}` envelope) and query parameter conventions across all collection APIs routed through the gateway.
- **Actor / Component:** All Modules & API Contract Linter
- **Preconditions:** Endpoint returns a resource collection.
- **Expected Behaviour:** Validates `limit` bounds (default `20`, max `100`), deterministic sort keys, and standard `meta` fields (`total`, `next_cursor`, `has_more`).
- **Validation Rules:** Unbounded list endpoints without pagination limits are rejected by contract linter.
- **Exception Handling:** Returns `400 Bad Request` if caller requests `limit > max_limit`.
- **Testable Acceptance Criteria:** Collection endpoint requesting `limit=5000` is rejected with `400`.

#### `FR-INT-089` — Content Negotiation & Character Encoding Standardization (`Must Have`)
- **Description:** Standardize UTF-8 JSON (`application/json; charset=utf-8`) as default wire representation, supporting multilingual Unicode text (English, Gujarati, Hindi) cleanly across all integrations.
- **Actor / Component:** API Gateway & Connectors
- **Preconditions:** Client sends `Accept` and `Content-Type` headers.
- **Expected Behaviour:** Preserves full UTF-8 Unicode normalization (`NFC`) without corrupting Gujarati/Devanagari names or institutional titles.
- **Validation Rules:** Rejects invalid UTF-8 byte sequences with `400 Bad Request`.
- **Exception Handling:** Returns `406 Not Acceptable` if unsupported `Accept` media type is required.
- **Testable Acceptance Criteria:** Gujarati and Hindi strings round-trip through gateway, event bus, and webhook delivery bit-for-bit.

#### `FR-INT-090` — UTC Timestamp & ISO-8601 Temporal Interoperability (`Must Have`)
- **Description:** Require all API payloads, event envelopes, and webhook signatures to transmit timestamps in UTC ISO-8601 (`YYYY-MM-DDTHH:MM:SSZ`) while documenting local IST (`Asia/Kolkata`, `UTC+05:30`) display conversion at presentation layers.
- **Actor / Component:** All Modules & Connectors
- **Preconditions:** Payload contains timestamp fields.
- **Expected Behaviour:** Normalizes timezone-aware ISO-8601 inputs to UTC and rejects ambiguous naive timestamps in integration contracts.
- **Validation Rules:** Schema validator enforces RFC 3339 / ISO-8601 `date-time` format.
- **Exception Handling:** Returns `422 Unprocessable Entity` on naive or malformed date-time strings.
- **Testable Acceptance Criteria:** Timestamp without timezone offset fails contract validation; `Z` and `+05:30` normalize to UTC.

#### `FR-INT-091` — File Attachment & Signed Object-Storage Exchange Pattern (`Must Have`)
- **Description:** Enforce claim-check / pre-signed URL patterns for binary document exchanges (e.g., admission certificates, transcripts, research PDFs) so large binary files never transit through JSON APIs or event queues.
- **Actor / Component:** `MOD-02`, `MOD-04`, `MOD-15`, `MOD-20`
- **Preconditions:** Binary object is stored in authorized object store with checksum and malware scan status.
- **Expected Behaviour:** Exchanges only opaque `document_ref_id`, SHA-256 checksum, MIME type, size, and short-lived signed URLs (`<= 15 minutes` TTL) in integration payloads.
- **Validation Rules:** Rejects base64-encoded binary blobs exceeding `256 KB` inside event envelopes.
- **Exception Handling:** Returns `413` or `422` if oversized inline binary is submitted to event bus.
- **Testable Acceptance Criteria:** Document transfer event carries checksum and reference ID rather than raw PDF bytes.

#### `FR-INT-092` — Data Retention & Archival Policy for Integration Telemetry & Logs (`Must Have`)
- **Description:** Enforce bounded retention periods for integration delivery logs, webhook attempts, DLQ records, and metric rollups aligned with `MOD-19` privacy and audit retention schedules.
- **Actor / Component:** Retention Scheduler & `MOD-19`
- **Preconditions:** Retention policy is configured per table.
- **Expected Behaviour:** Purges or archives expired operational delivery logs (e.g., `90 days` hot webhook logs, `365 days` incident/reconciliation summaries) while preserving immutable `MOD-19` security audit hashes.
- **Validation Rules:** Never deletes active unresolved DLQ items or legal-hold records flagged by `MOD-17`/`MOD-19`.
- **Exception Handling:** Logs purge summary count to `MOD-19` audit stream.
- **Testable Acceptance Criteria:** Expired operational delivery logs purge cleanly while legal-hold records remain protected.

#### `FR-INT-093` — Integration Partner Offboarding & Clean Decommissioning (`Must Have`)
- **Description:** Provide an atomic offboarding workflow that revokes client credentials, pauses/retires webhook subscriptions, suspends external connectors, and archives configuration history when a partner integration ends.
- **Actor / Component:** Integration Admin & Institutional Authority
- **Preconditions:** Approved offboarding request exists.
- **Expected Behaviour:** Executes revocation, drains/cancels pending outbound retries, and generates a decommissioning verification certificate.
- **Validation Rules:** Offboarded client credentials cannot be re-enabled.
- **Exception Handling:** Alerts operator if active internal modules still depend on the retiring connector.
- **Testable Acceptance Criteria:** Offboarded partner client immediately receives `401` and stops receiving webhooks.

#### `FR-INT-094` — External API Quota & Cost Guardrail Protection (`Must Have`)
- **Description:** Enforce outbound call budgets per external metered provider (e.g., SMS gateway, paid verification API, LLM API) so bugs or loops cannot cause runaway external charges.
- **Actor / Component:** Connector Runtime & Finance/Admin
- **Preconditions:** Outbound provider has configured daily/monthly call budget.
- **Expected Behaviour:** Tracks outbound calls per connector, alerts at `75%` and `90%`, and trips protective throttle at `100%` unless emergency override is granted.
- **Validation Rules:** Budget caps must be positive integers with explicit alert recipients.
- **Exception Handling:** Queues non-urgent messages or returns `429 Outbound Quota Exceeded` when cap triggers.
- **Testable Acceptance Criteria:** Runaway synthetic loop is halted at 100% SMS mock budget with alert emitted.

#### `FR-INT-095` — Multi-Campus / Faculty Tenant Context Propagation (`Should Have`)
- **Description:** Propagate optional institutional unit headers/claims (`faculty_id`, `department_id`, `campus_id`) cleanly across internal APIs and events to support MSU Baroda's multi-faculty federated administration.
- **Actor / Component:** API Gateway & Internal Modules
- **Preconditions:** Authenticated principal has scoped faculty/department claims from `MOD-01`.
- **Expected Behaviour:** Forwards verified scope claims in internal context so owning modules enforce faculty-level data isolation.
- **Validation Rules:** Client-supplied faculty override headers are ignored unless verified against token claims.
- **Exception Handling:** Returns `403` when caller attempts cross-faculty mutation outside authorized scope.
- **Testable Acceptance Criteria:** Faculty A admin token cannot mutate Faculty B integration records.

#### `FR-INT-096` — Connector Compliance & Security Review Expiry Tracking (`Should Have`)
- **Description:** Track periodic security/privacy review dates (`next_review_due_at`) for every active external connector and partner client, alerting `30 days` prior to expiry.
- **Actor / Component:** Integration Admin & `MOD-19`
- **Preconditions:** External connector is `AUTHORIZED`.
- **Expected Behaviour:** Emits renewal reminders to `MOD-17`/`MOD-19` and flags overdue connectors as `REVIEW_OVERDUE` (with optional policy-driven suspension).
- **Validation Rules:** Maximum review cycle for external PII connectors is `365 days`.
- **Exception Handling:** Logs overdue compliance warning in governance dashboard (`MOD-17`).
- **Testable Acceptance Criteria:** Connector passing review due date transitions to `REVIEW_OVERDUE` and triggers alert.

#### `FR-INT-097` — Structured Export of Integration Inventory for Institutional Audits (`Should Have`)
- **Description:** Generate read-only, machine-readable JSON/CSV inventories of active APIs, external connectors, data flows, and ownership mappings for `MOD-17` governance and `MOD-19` security audits.
- **Actor / Component:** Integration Admin / Auditor (`MOD-19`)
- **Preconditions:** Caller holds `integration:audit:export` permission.
- **Expected Behaviour:** Exports current registry snapshot with checksums, excluding all secret values and personal data.
- **Validation Rules:** Export action is logged to `MOD-19`.
- **Exception Handling:** Returns `403` to unauthorized roles.
- **Testable Acceptance Criteria:** Audit inventory export contains 100% of registered routes/connectors and zero secrets.

#### `FR-INT-098` — Protocol & Encoding Upgrade Compatibility (HTTP/2 & Compression) (`Could Have`)
- **Description:** Support HTTP/1.1 and HTTP/2 ingress with safe response compression (`gzip`/`br`) for compressible payloads while defending against compression side-channel attacks on secret-bearing responses.
- **Actor / Component:** API Gateway Runtime
- **Preconditions:** Client negotiates HTTP/2 or `Accept-Encoding`.
- **Expected Behaviour:** Compresses large JSON list responses (`> 1 KB`) while disabling compression on token-issuance or sensitive secret-bearing endpoints.
- **Validation Rules:** Compression ratio limits enforced on inbound compressed requests to prevent zip-bomb DoS.
- **Exception Handling:** Rejects inbound decompression bomb with `413 Content Too Large`.
- **Testable Acceptance Criteria:** Oversized compressed payload is terminated safely; standard catalog responses compress cleanly.

#### `FR-INT-099` — Graceful Shutdown & In-Flight Request Draining (`Must Have`)
- **Description:** Drain active HTTP requests, outbox relay batches, and webhook workers cleanly on `SIGTERM` before process exit so zero transactions are half-processed during deployments.
- **Actor / Component:** API Gateway & Background Workers
- **Preconditions:** Orchestrator or deployment script issues `SIGTERM`.
- **Expected Behaviour:** Stops accepting new connections, completes in-flight requests up to `drain_timeout_sec` (`30s`), checkpoints workers, and exits cleanly.
- **Validation Rules:** Readiness probe flips to `NOT_READY` immediately upon drain initiation.
- **Exception Handling:** Logs any forcibly terminated long-running request with `correlation_id` after timeout.
- **Testable Acceptance Criteria:** Rolling restart under synthetic load yields zero dropped requests and zero lost outbox events.

#### `FR-INT-100` — Local Termux & Single-Node Prototype Compatibility (`Must Have`)
- **Description:** Ensure the entire `MOD-20` control plane, API gateway routing layer, in-process event dispatcher, and synthetic mock connectors run cleanly in a lightweight single-node Python/FastAPI + SQLite/PostgreSQL environment (including Android Termux) without requiring heavy cloud-only dependencies.
- **Actor / Component:** Developer / Project Owner
- **Preconditions:** Python `3.11+` runtime is available.
- **Expected Behaviour:** Provides zero-external-broker fallback (SQLite/PostgreSQL outbox + in-process async dispatcher) while preserving identical external interfaces for future Redis/broker/Kong/APISIX deployment.
- **Validation Rules:** All core unit and contract tests must pass with zero external network dependencies.
- **Exception Handling:** Logs clear capability banner indicating `PROTOTYPE_SINGLE_NODE` vs `DISTRIBUTED` mode.
- **Testable Acceptance Criteria:** All `MOD-20` synthetic contract tests pass locally on single-node Termux environment.

## 25. Non-Functional Requirements (`NFR-INT-01` to `NFR-INT-12`)

| NFR ID | Category | Target Requirement | Verification Method |
| :--- | :--- | :--- | :--- |
| `NFR-INT-01` | **Gateway Latency Overhead** | `MOD-20` gateway middleware overhead (excluding downstream handler time) `<= 15 ms` at `p95` and `<= 35 ms` at `p99` under nominal load. | Synthetic benchmark load test. |
| `NFR-INT-02` | **Availability Target** | Control-plane/gateway target availability `>= 99.9%` during academic periods and `>= 99.95%` during exam/admission peak windows (aspirational production target once deployed). | Readiness probe uptime + incident logs. |
| `NFR-INT-03` | **Throughput & Peak Scaling** | Handle `>= 500 req/sec` per gateway worker instance and shed low-priority traffic gracefully without crashing under `10x` burst spikes. | Synthetic stress & traffic-shaping test. |
| `NFR-INT-04` | **Event Delivery Reliability** | `0%` silent event loss on committed transactions (transactional outbox) with `p95` outbox-to-consumer relay latency `<= 2 seconds` under normal load. | Fault-injection broker outage test. |
| `NFR-INT-05` | **Security Propagation Latency** | Emergency kill-switch activation and credential revocation enforce across gateway nodes within `<= 5 seconds`. | Integration security sync test. |
| `NFR-INT-06` | **Data Integrity & Encoding** | `100%` lossless UTF-8 (`NFC`) preservation for English, Gujarati, and Hindi text and UTC ISO-8601 timestamps across all boundaries. | Multilingual round-trip contract tests. |
| `NFR-INT-07` | **Secret & PII Zero-Leakage** | `0` plaintext secrets in database dumps and `0` unredacted tokens/passwords/PANs in structured logs or DLQ operational views. | Automated secret-scan & log-audit test. |
| `NFR-INT-08` | **Audit Completeness** | `100%` of control-plane mutations, approvals, replays, and security denials emit correlated `AuditEvent` records to `MOD-19`. | Control-plane audit coverage test. |
| `NFR-INT-09` | **Resilience Recovery Time** | Circuit breaker fast-fails within `<= 5 ms` when `OPEN` and probes recovery cleanly within configured `open_state_duration_sec`. | Chaos/fault-injection test suite. |
| `NFR-INT-10` | **Configuration Rollback Speed** | Atomic rollback to a verified `ConfigSnapshot` completes within `<= 10 seconds` with zero dropped active connections. | Rollback drill in staging. |
| `NFR-INT-11` | **Maintainability & Contract Parity** | `100%` of published APIs pass automated OpenAPI `3.1.1` linting and breaking-change CI gates before merge. | CI contract test pipeline. |
| `NFR-INT-12` | **Local Termux Portability** | Entire `MOD-20` synthetic test suite and single-node prototype run offline on Python `3.11+` + SQLite with `<= 256 MB` RAM. | Local Termux validation run. |

## 26. Conceptual Data Model (`integration` Logical Schema — 39 Entities)

`MOD-20` owns the logical `integration` PostgreSQL schema (with SQLite local Termux parity per `ADR-003`). It strictly **does not** duplicate student, academic, exam, finance, HR, or security-audit master tables owned by `MOD-01`–`MOD-19`. Every entity below defines its purpose, primary identifier, key attributes, relationships, ownership, validation rules, lifecycle, and privacy classification.

| # | Entity | Primary Identifier | Owner | Lifecycle | Privacy Classification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | **`GatewayRoute`** | `route_id` (UUID) | `MOD-20` | `DRAFT -> APPROVED -> ACTIVE -> DEPRECATED -> RETIRED` | Internal Operational |
| `02` | **`ApiContract`** | `contract_id` (UUID) | `MOD-20` | `ACTIVE -> DEPRECATED -> RETIRED` | Internal Operational |
| `03` | **`ApiContractVersion`** | `contract_version_id` (UUID) | `MOD-20` | `DRAFT -> REVIEW -> APPROVED -> PUBLISHED -> DEPRECATED -> RETIRED` | Internal Operational |
| `04` | **`ApiDeprecationNotice`** | `deprecation_id` (UUID) | `MOD-20` | `SCHEDULED -> ACTIVE -> COMPLETED` | Internal Operational |
| `05` | **`SchemaDefinition`** | `schema_id` (UUID) | `MOD-20` | `DRAFT -> PUBLISHED -> DEPRECATED` | Internal Operational |
| `06` | **`IntegrationClient`** | `client_id` (UUID) | `MOD-20` (identity trust linked to `MOD-01`) | `PENDING -> ACTIVE -> SUSPENDED -> OFFBOARDED` | Confidential (Partner Metadata) |
| `07` | **`ClientCredential`** | `credential_id` (UUID) | `MOD-20` (secret vault managed with `MOD-19`) | `ACTIVE -> ROTATING -> EXPIRED / REVOKED` | Restricted Security |
| `08` | **`RateLimitPolicy`** | `rate_limit_policy_id` (UUID) | `MOD-20` | `ACTIVE -> ARCHIVED` | Internal Operational |
| `09` | **`QuotaAllocation`** | `quota_id` (UUID) | `MOD-20` | `ACTIVE -> EXHAUSTED -> RESET` | Internal Operational |
| `10` | **`IdempotencyRecord`** | `idempotency_record_id` (UUID) | `MOD-20` | `IN_PROGRESS -> COMPLETED -> EXPIRED` | Internal Operational |
| `11` | **`InternalServiceContract`** | `internal_contract_id` (UUID) | `MOD-20` | `ACTIVE -> DEPRECATED -> RETIRED` | Internal Operational |
| `12` | **`EventTypeDefinition`** | `event_type_id` (UUID) | `MOD-20` | `DRAFT -> ACTIVE -> DEPRECATED -> RETIRED` | Internal Operational |
| `13` | **`EventSubscription`** | `subscription_id` (UUID) | `MOD-20` | `ACTIVE -> PAUSED -> RETIRED` | Internal Operational |
| `14` | **`OutboxEventRecord`** | `outbox_id` (UUID) | Producing Module / `MOD-20` Relay | `PENDING -> PUBLISHED -> PURGED` (or `FAILED`) | Matches Event Classification |
| `15` | **`EventDeliveryAttempt`** | `delivery_attempt_id` (UUID) | `MOD-20` | `RECORDED -> PURGED` | Internal Operational |
| `16` | **`ConsumerDeduplicationEntry`** | `dedup_id` (UUID) | `MOD-20` / Consuming Module | `ACTIVE -> EXPIRED` | Internal Operational |
| `17` | **`DeadLetterRecord`** | `dlq_id` (UUID) | `MOD-20` | `OPEN -> REPLAYING -> REPLAYED / DISCARDED` | Confidential (Redacted/Encrypted) |
| `18` | **`ExternalConnector`** | `connector_id` (UUID) | `MOD-20` (approved via `MOD-17`/`MOD-19`) | `SYNTHETIC_ONLY -> PENDING_APPROVAL -> AUTHORIZED -> SUSPENDED -> RETIRED` | Confidential Operational |
| `19` | **`ConnectorApprovalRecord`** | `approval_id` (UUID) | `MOD-20` (coordinated with `MOD-17`/`MOD-19`) | `PENDING -> APPROVED / REJECTED` | Internal Governance |
| `20` | **`ConnectorCallLog`** | `call_log_id` (UUID) | `MOD-20` | `RECORDED -> ARCHIVED -> PURGED` | Internal Operational |
| `21` | **`InboundCallbackReceipt`** | `receipt_id` (UUID) | `MOD-20` | `RECEIVED -> VERIFIED -> DISPATCHED` (or `REJECTED`) | Internal Operational |
| `22` | **`WebhookSubscription`** | `webhook_id` (UUID) | `MOD-20` | `PENDING_VERIFY -> ACTIVE -> AUTO_PAUSED / SUSPENDED -> RETIRED` | Confidential Operational |
| `23` | **`WebhookDeliveryAttempt`** | `webhook_attempt_id` (UUID) | `MOD-20` | `DELIVERED / RETRYING / FAILED_DLQ` | Internal Operational |
| `24` | **`DataMappingSpec`** | `mapping_id` (UUID) | `MOD-20` | `DRAFT -> VALIDATED -> ACTIVE -> DEPRECATED` | Internal Operational |
| `25` | **`ReferenceCodeMapping`** | `code_map_id` (UUID) | `MOD-20` (semantics owned by respective domain module) | `ACTIVE -> EXPIRED` | Internal Reference |
| `26` | **`IntegrationJob`** | `job_id` (UUID) | `MOD-20` | `QUEUED -> RUNNING -> COMPLETED / PARTIAL_SUCCESS / FAILED / CANCELLED` | Internal Operational |
| `27` | **`TransformationErrorRecord`** | `transform_error_id` (UUID) | `MOD-20` | `OPEN -> RESOLVED / IGNORED` | Confidential (Redacted) |
| `28` | **`ReconciliationReport`** | `reconciliation_id` (UUID) | `MOD-20` (domain sign-off by owning module) | `GENERATED -> DRIFT_DETECTED / MATCHED -> REVIEWED` | Internal Governance |
| `29` | **`RetryPolicy`** | `retry_policy_id` (UUID) | `MOD-20` | `ACTIVE -> ARCHIVED` | Internal Operational |
| `30` | **`CircuitBreakerPolicy`** | `cb_policy_id` (UUID) | `MOD-20` | `ACTIVE -> ARCHIVED` | Internal Operational |
| `31` | **`CircuitBreakerState`** | `cb_state_id` (UUID) | `MOD-20` | `CLOSED <-> OPEN <-> HALF_OPEN` (or `FORCED_OPEN`) | Internal Operational |
| `32` | **`IntegrationHealthMetric`** | `metric_id` (UUID) | `MOD-20` (consumed by `MOD-18`) | `RECORDED -> ARCHIVED -> PURGED` | Internal Operational |
| `33` | **`IntegrationAlertRule`** | `alert_rule_id` (UUID) | `MOD-20` | `ENABLED <-> DISABLED` | Internal Operational |
| `34` | **`IntegrationAlertEvent`** | `alert_event_id` (UUID) | `MOD-20` | `OPEN -> ACKNOWLEDGED -> RESOLVED` | Internal Operational |
| `35` | **`IntegrationIncident`** | `incident_id` (UUID) | `MOD-20` (security incidents owned by `MOD-19`) | `OPEN -> MITIGATING -> RESOLVED -> POSTMORTEM_CLOSED` | Internal Operational |
| `36` | **`ConfigSnapshot`** | `snapshot_id` (UUID) | `MOD-20` | `ACTIVE -> SUPERSEDED` | Internal Operational |
| `37` | **`MaintenanceWindow`** | `window_id` (UUID) | `MOD-20` | `SCHEDULED -> ACTIVE -> COMPLETED / CANCELLED` | Internal Operational |
| `38` | **`OutboundBudgetPolicy`** | `budget_policy_id` (UUID) | `MOD-20` | `ACTIVE -> WARNING -> THROTTLED -> RESET` | Internal Operational |
| `39` | **`ModuleOwnershipRegistry`** | `ownership_id` (UUID) | `MOD-20` (governed with `MOD-17`) | `ACTIVE -> UPDATED` | Internal Governance |

### Detailed Entity Specifications

#### `ENT-INT-01` — `GatewayRoute`
- **Purpose:** Authoritative routing rule mapping external/internal URI patterns to an owning module or isolated service.
- **Primary Identifier:** `route_id` (UUID)
- **Important Attributes:** `path_pattern`, `http_methods[]`, `api_version`, `owning_module`, `target_binding_type` (`IN_PROCESS`/`HTTP_INTERNAL`), `target_uri`, `auth_mode`, `required_scopes[]`, `timeout_ms`, `max_payload_bytes`, `priority_class`, `status`
- **Relationships:** References `ApiContractVersion`, `RateLimitPolicy`, `CircuitBreakerPolicy`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique active `(path_pattern, http_method)`; path must match `/api/v<N>/...`.
- **Lifecycle:** `DRAFT -> APPROVED -> ACTIVE -> DEPRECATED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-02` — `ApiContract`
- **Purpose:** Top-level logical API family owned by a module (e.g., `admissions-api`, `finance-api`).
- **Primary Identifier:** `contract_id` (UUID)
- **Important Attributes:** `contract_code`, `title`, `owning_module`, `visibility_tier` (`INTERNAL_ONLY`/`PARTNER_RESTRICTED`/`PUBLIC_METADATA`), `owner_team`, `status`
- **Relationships:** Has many `ApiContractVersion` records.
- **Ownership:** `MOD-20`
- **Validation Rules:** `contract_code` unique kebab-case; `owning_module` verified against ownership matrix.
- **Lifecycle:** `ACTIVE -> DEPRECATED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-03` — `ApiContractVersion`
- **Purpose:** Immutable versioned OpenAPI `3.1.1` contract document and checksum.
- **Primary Identifier:** `contract_version_id` (UUID)
- **Important Attributes:** `contract_id`, `major_version`, `semantic_version`, `openapi_spec_json`, `spec_sha256`, `breaking_change_flag`, `approved_by`, `published_at`
- **Relationships:** Belongs to `ApiContract`; referenced by `GatewayRoute`, `ApiDeprecationNotice`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Valid OpenAPI `3.1.1`; immutable once `PUBLISHED`.
- **Lifecycle:** `DRAFT -> REVIEW -> APPROVED -> PUBLISHED -> DEPRECATED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-04` — `ApiDeprecationNotice`
- **Purpose:** Formal deprecation and sunset governance record for a retiring API version.
- **Primary Identifier:** `deprecation_id` (UUID)
- **Important Attributes:** `contract_version_id`, `deprecated_at`, `sunset_at`, `migration_guide_url`, `replacement_version_id`, `approved_by`, `notice_sent_at`
- **Relationships:** Belongs to `ApiContractVersion`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `sunset_at > deprecated_at`; minimum notice window enforced.
- **Lifecycle:** `SCHEDULED -> ACTIVE -> COMPLETED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-05` — `SchemaDefinition`
- **Purpose:** Reusable JSON Schema `2020-12` artifact for API payloads and domain events.
- **Primary Identifier:** `schema_id` (UUID)
- **Important Attributes:** `schema_name`, `namespace`, `version`, `owning_module`, `compatibility_mode`, `schema_json`, `schema_sha256`, `data_classification`
- **Relationships:** Referenced by `EventTypeDefinition`, `DataMappingSpec`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Valid JSON Schema `2020-12`; immutable once published.
- **Lifecycle:** `DRAFT -> PUBLISHED -> DEPRECATED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-06` — `IntegrationClient`
- **Purpose:** Registered internal service or external partner application consuming MSU DI APIs.
- **Primary Identifier:** `client_id` (UUID)
- **Important Attributes:** `client_code`, `display_name`, `client_type` (`INTERNAL_SERVICE`/`EXTERNAL_PARTNER`/`SANDBOX_DEV`), `environment`, `owner_contact`, `allowed_scopes[]`, `status`
- **Relationships:** Has many `ClientCredential`, `QuotaAllocation`, `WebhookSubscription`.
- **Ownership:** `MOD-20` (identity trust linked to `MOD-01`)
- **Validation Rules:** `client_code` unique per environment; external clients require governance approval.
- **Lifecycle:** `PENDING -> ACTIVE -> SUSPENDED -> OFFBOARDED`
- **Privacy Classification:** Confidential (Partner Metadata)

#### `ENT-INT-07` — `ClientCredential`
- **Purpose:** Hashed API key, OAuth client secret reference, or mTLS certificate thumbprint for an `IntegrationClient`.
- **Primary Identifier:** `credential_id` (UUID)
- **Important Attributes:** `client_id`, `credential_type` (`API_KEY`/`OAUTH_CLIENT`/`MTLS_CERT`), `key_prefix`, `secret_hash_or_ref`, `issued_at`, `expires_at`, `revoked_at`, `status`
- **Relationships:** Belongs to `IntegrationClient`.
- **Ownership:** `MOD-20` (secret vault managed with `MOD-19`)
- **Validation Rules:** Zero plaintext secrets stored; max 2 active credentials per client.
- **Lifecycle:** `ACTIVE -> ROTATING -> EXPIRED / REVOKED`
- **Privacy Classification:** Restricted Security

#### `ENT-INT-08` — `RateLimitPolicy`
- **Purpose:** Reusable rate-limiting policy governing request bursts and sustained rates.
- **Primary Identifier:** `rate_limit_policy_id` (UUID)
- **Important Attributes:** `policy_name`, `dimension` (`CLIENT`/`USER`/`IP`/`ROUTE`), `algorithm` (`TOKEN_BUCKET`/`SLIDING_WINDOW`), `requests_per_window`, `window_seconds`, `burst_limit`, `fallback_mode`
- **Relationships:** Attached to `GatewayRoute` or `IntegrationClient`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Positive integer limits; sensitive routes forbid unrestricted `FAIL_OPEN`.
- **Lifecycle:** `ACTIVE -> ARCHIVED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-09` — `QuotaAllocation`
- **Purpose:** Daily/monthly metered request quota assigned to an `IntegrationClient`.
- **Primary Identifier:** `quota_id` (UUID)
- **Important Attributes:** `client_id`, `period_type` (`DAILY`/`MONTHLY`), `max_requests`, `warning_threshold_pct`, `current_usage`, `period_start_at`, `period_end_at`, `override_expires_at`
- **Relationships:** Belongs to `IntegrationClient`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `warning_threshold_pct` between `50` and `95`; `max_requests > 0`.
- **Lifecycle:** `ACTIVE -> EXHAUSTED -> RESET`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-10` — `IdempotencyRecord`
- **Purpose:** Short-lived ledger preventing duplicate execution of mutating gateway requests.
- **Primary Identifier:** `idempotency_record_id` (UUID)
- **Important Attributes:** `client_id`, `route_id`, `idempotency_key`, `request_payload_sha256`, `response_status`, `response_body_hash`, `expires_at`
- **Relationships:** References `IntegrationClient`, `GatewayRoute`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique `(client_id, route_id, idempotency_key)`; TTL `<= 72h`.
- **Lifecycle:** `IN_PROGRESS -> COMPLETED -> EXPIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-11` — `InternalServiceContract`
- **Purpose:** Formal contract governing internal module-to-module synchronous calls within the Modular Monolith or isolated services.
- **Primary Identifier:** `internal_contract_id` (UUID)
- **Important Attributes:** `provider_module`, `consumer_module`, `operation_name`, `transport_mode` (`IN_PROCESS`/`HTTP_INTERNAL`), `request_schema_id`, `response_schema_id`, `timeout_ms`, `status`
- **Relationships:** References `SchemaDefinition`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `provider_module` must own the target resource.
- **Lifecycle:** `ACTIVE -> DEPRECATED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-12` — `EventTypeDefinition`
- **Purpose:** Catalog entry defining an authoritative domain event type, schema, and producer.
- **Primary Identifier:** `event_type_id` (UUID)
- **Important Attributes:** `event_type` (e.g., `admission.application.approved`), `producer_module`, `schema_id`, `ordering_required`, `partition_key_path`, `retention_days`, `data_classification`, `status`
- **Relationships:** References `SchemaDefinition`; has many `EventSubscription`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique `event_type`; only `producer_module` may emit.
- **Lifecycle:** `DRAFT -> ACTIVE -> DEPRECATED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-13` — `EventSubscription`
- **Purpose:** Authorized binding between an `EventTypeDefinition` and an internal consumer module.
- **Primary Identifier:** `subscription_id` (UUID)
- **Important Attributes:** `event_type_id`, `consumer_module`, `delivery_mode` (`IN_PROCESS`/`QUEUE_ASYNC`/`SSE`), `retry_policy_id`, `dlq_enabled`, `max_concurrency`, `status`
- **Relationships:** Belongs to `EventTypeDefinition`; references `RetryPolicy`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique `(event_type_id, consumer_module)`; consumer must be authorized for event classification.
- **Lifecycle:** `ACTIVE -> PAUSED -> RETIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-14` — `OutboxEventRecord`
- **Purpose:** Transactional outbox entry ensuring atomic DB state commit and asynchronous event publication.
- **Primary Identifier:** `outbox_id` (UUID)
- **Important Attributes:** `event_id`, `event_type`, `source_module`, `aggregate_key`, `correlation_id`, `payload_json`, `status`, `retry_count`, `created_at`, `published_at`
- **Relationships:** References `EventTypeDefinition`.
- **Ownership:** Producing Module / `MOD-20` Relay
- **Validation Rules:** `event_id` unique UUIDv4; payload validated prior to relay.
- **Lifecycle:** `PENDING -> PUBLISHED -> PURGED` (or `FAILED`)
- **Privacy Classification:** Matches Event Classification

#### `ENT-INT-15` — `EventDeliveryAttempt`
- **Purpose:** Operational trace of each asynchronous event delivery attempt to a consumer.
- **Primary Identifier:** `delivery_attempt_id` (UUID)
- **Important Attributes:** `event_id`, `subscription_id`, `attempt_number`, `status` (`SUCCEEDED`/`RETRYABLE_FAIL`/`FATAL_FAIL`), `error_code`, `duration_ms`, `attempted_at`
- **Relationships:** References `EventSubscription`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `attempt_number >= 1`; sanitized error messages only.
- **Lifecycle:** `RECORDED -> PURGED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-16` — `ConsumerDeduplicationEntry`
- **Purpose:** Idempotency ledger preventing duplicate side effects on at-least-once event consumers.
- **Primary Identifier:** `dedup_id` (UUID)
- **Important Attributes:** `consumer_module`, `event_id`, `processed_at`, `expires_at`
- **Relationships:** Scoped per consumer module.
- **Ownership:** `MOD-20` / Consuming Module
- **Validation Rules:** Unique `(consumer_module, event_id)`; retention `>= 7 days`.
- **Lifecycle:** `ACTIVE -> EXPIRED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-17` — `DeadLetterRecord`
- **Purpose:** Isolated record of an event or webhook that exhausted retries or failed non-retryable validation.
- **Primary Identifier:** `dlq_id` (UUID)
- **Important Attributes:** `source_type` (`EVENT`/`WEBHOOK`/`BATCH`), `original_event_id`, `subscription_or_connector_id`, `correlation_id`, `sanitized_payload_enc`, `failure_reason`, `retry_count`, `status`, `replayed_by`, `replayed_at`
- **Relationships:** References `EventSubscription` or `WebhookSubscription`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Encrypted at rest; replay requires `integration:dlq:replay`.
- **Lifecycle:** `OPEN -> REPLAYING -> REPLAYED / DISCARDED`
- **Privacy Classification:** Confidential (Redacted/Encrypted)

#### `ENT-INT-18` — `ExternalConnector`
- **Purpose:** Registry entry for an external system adapter (SSO, Payment, SMS, NAD/ABC, Legacy ERP, AI/LLM).
- **Primary Identifier:** `connector_id` (UUID)
- **Important Attributes:** `connector_code`, `display_name`, `category`, `environment`, `authorization_status` (`SYNTHETIC_ONLY`/`PENDING_APPROVAL`/`AUTHORIZED`/`SUSPENDED`), `base_url`, `auth_type`, `secret_ref`, `egress_allowlist[]`, `next_review_due_at`
- **Relationships:** References `RetryPolicy`, `CircuitBreakerPolicy`, `DataMappingSpec`.
- **Ownership:** `MOD-20` (approved via `MOD-17`/`MOD-19`)
- **Validation Rules:** Live `base_url` forbidden unless `AUTHORIZED`; SoD approval required.
- **Lifecycle:** `SYNTHETIC_ONLY -> PENDING_APPROVAL -> AUTHORIZED -> SUSPENDED -> RETIRED`
- **Privacy Classification:** Confidential Operational

#### `ENT-INT-19` — `ConnectorApprovalRecord`
- **Purpose:** Dual-control governance record authorizing an external connector or production route promotion.
- **Primary Identifier:** `approval_id` (UUID)
- **Important Attributes:** `target_type`, `target_id`, `submitted_by`, `approved_by`, `security_review_ref`, `privacy_review_ref`, `decision`, `decided_at`, `notes`
- **Relationships:** References `ExternalConnector` or `ApiContractVersion`.
- **Ownership:** `MOD-20` (coordinated with `MOD-17`/`MOD-19`)
- **Validation Rules:** `approved_by != submitted_by` (SoD constraint).
- **Lifecycle:** `PENDING -> APPROVED / REJECTED`
- **Privacy Classification:** Internal Governance

#### `ENT-INT-20` — `ConnectorCallLog`
- **Purpose:** Sanitized outbound call telemetry log for external connector invocations.
- **Primary Identifier:** `call_log_id` (UUID)
- **Important Attributes:** `connector_id`, `correlation_id`, `operation_name`, `http_status`, `duration_ms`, `retry_attempt`, `circuit_state`, `outcome`, `logged_at`
- **Relationships:** Belongs to `ExternalConnector`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Zero raw request/response secrets or PII stored.
- **Lifecycle:** `RECORDED -> ARCHIVED -> PURGED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-21` — `InboundCallbackReceipt`
- **Purpose:** Deduplication and signature-verification record for inbound external webhooks.
- **Primary Identifier:** `receipt_id` (UUID)
- **Important Attributes:** `connector_id`, `provider_event_id`, `signature_verified`, `received_at`, `payload_sha256`, `dispatched_event_id`, `status`
- **Relationships:** Belongs to `ExternalConnector`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique `(connector_id, provider_event_id)`; timestamp freshness enforced.
- **Lifecycle:** `RECEIVED -> VERIFIED -> DISPATCHED` (or `REJECTED`)
- **Privacy Classification:** Internal Operational

#### `ENT-INT-22` — `WebhookSubscription`
- **Purpose:** Partner or internal registration for signed outbound HTTP event webhooks.
- **Primary Identifier:** `webhook_id` (UUID)
- **Important Attributes:** `client_id`, `target_url`, `subscribed_event_types[]`, `secret_ref`, `previous_secret_ref`, `secret_rotation_expires_at`, `field_projection_json`, `challenge_verified`, `consecutive_failures`, `status`
- **Relationships:** Belongs to `IntegrationClient`; has many `WebhookDeliveryAttempt`.
- **Ownership:** `MOD-20`
- **Validation Rules:** HTTPS only; SSRF-safe public IP; challenge verification required before `ACTIVE`.
- **Lifecycle:** `PENDING_VERIFY -> ACTIVE -> AUTO_PAUSED / SUSPENDED -> RETIRED`
- **Privacy Classification:** Confidential Operational

#### `ENT-INT-23` — `WebhookDeliveryAttempt`
- **Purpose:** Immutable log of each outbound webhook HTTP dispatch attempt.
- **Primary Identifier:** `webhook_attempt_id` (UUID)
- **Important Attributes:** `webhook_id`, `event_id`, `correlation_id`, `attempt_number`, `http_status`, `duration_ms`, `next_retry_at`, `error_summary`, `attempted_at`
- **Relationships:** Belongs to `WebhookSubscription`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Redacts secrets and restricted PII.
- **Lifecycle:** `DELIVERED / RETRYING / FAILED_DLQ`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-24` — `DataMappingSpec`
- **Purpose:** Declarative field-mapping and transformation specification between external and canonical schemas.
- **Primary Identifier:** `mapping_id` (UUID)
- **Important Attributes:** `mapping_code`, `version`, `source_schema_id`, `target_schema_id`, `mapping_rules_json`, `redaction_policy_json`, `status`, `created_by`
- **Relationships:** References `SchemaDefinition`.
- **Ownership:** `MOD-20`
- **Validation Rules:** All mandatory target fields mapped; zero arbitrary eval code.
- **Lifecycle:** `DRAFT -> VALIDATED -> ACTIVE -> DEPRECATED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-25` — `ReferenceCodeMapping`
- **Purpose:** Cross-walk table translating external code sets into canonical MSU DI enumeration values.
- **Primary Identifier:** `code_map_id` (UUID)
- **Important Attributes:** `code_set_name`, `external_system`, `external_code`, `canonical_code`, `effective_from`, `effective_to`, `status`
- **Relationships:** Referenced by `DataMappingSpec`.
- **Ownership:** `MOD-20` (semantics owned by respective domain module)
- **Validation Rules:** Unique active `(code_set_name, external_system, external_code)`.
- **Lifecycle:** `ACTIVE -> EXPIRED`
- **Privacy Classification:** Internal Reference

#### `ENT-INT-26` — `IntegrationJob`
- **Purpose:** Asynchronous batch import, export, or sync job managed by `MOD-20`.
- **Primary Identifier:** `job_id` (UUID)
- **Important Attributes:** `job_type` (`IMPORT`/`EXPORT`/`SYNC`/`RECONCILE`), `connector_id`, `mapping_id`, `initiated_by`, `input_file_sha256`, `total_records`, `processed_records`, `quarantined_records`, `status`, `started_at`, `completed_at`
- **Relationships:** References `ExternalConnector`, `DataMappingSpec`; has many `TransformationErrorRecord`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `total_records == processed_records + quarantined_records + skipped_records` on completion.
- **Lifecycle:** `QUEUED -> RUNNING -> COMPLETED / PARTIAL_SUCCESS / FAILED / CANCELLED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-27` — `TransformationErrorRecord`
- **Purpose:** Quarantined row-level validation or mapping error from a batch or stream transformation.
- **Primary Identifier:** `transform_error_id` (UUID)
- **Important Attributes:** `job_id`, `record_sequence`, `error_code`, `field_path`, `error_message`, `redacted_sample`, `created_at`
- **Relationships:** Belongs to `IntegrationJob`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `redacted_sample` strips restricted PII.
- **Lifecycle:** `OPEN -> RESOLVED / IGNORED`
- **Privacy Classification:** Confidential (Redacted)

#### `ENT-INT-28` — `ReconciliationReport`
- **Purpose:** Cross-system count, sum, and checksum comparison report detecting synchronization drift.
- **Primary Identifier:** `reconciliation_id` (UUID)
- **Important Attributes:** `connector_id`, `owning_module`, `window_start`, `window_end`, `source_count`, `target_count`, `mismatch_count`, `discrepancy_summary_json`, `status`, `reviewed_by`
- **Relationships:** References `ExternalConnector`.
- **Ownership:** `MOD-20` (domain sign-off by owning module)
- **Validation Rules:** Non-zero mismatch sets `status = DRIFT_DETECTED`.
- **Lifecycle:** `GENERATED -> DRIFT_DETECTED / MATCHED -> REVIEWED`
- **Privacy Classification:** Internal Governance

#### `ENT-INT-29` — `RetryPolicy`
- **Purpose:** Declarative retry configuration specifying backoff, jitter, retryable codes, and retry budget.
- **Primary Identifier:** `retry_policy_id` (UUID)
- **Important Attributes:** `policy_name`, `max_attempts`, `initial_delay_ms`, `max_delay_ms`, `backoff_multiplier`, `jitter_mode`, `retryable_status_codes[]`, `retry_budget_pct`
- **Relationships:** Referenced by `ExternalConnector`, `EventSubscription`, `WebhookSubscription`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `max_attempts` `0..10`; `retry_budget_pct` `5..25`.
- **Lifecycle:** `ACTIVE -> ARCHIVED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-30` — `CircuitBreakerPolicy`
- **Purpose:** Threshold configuration governing circuit breaker tripping and half-open recovery.
- **Primary Identifier:** `cb_policy_id` (UUID)
- **Important Attributes:** `policy_name`, `failure_rate_threshold_pct`, `slow_call_duration_ms`, `min_calls_in_window`, `open_state_duration_sec`, `half_open_probe_count`
- **Relationships:** Referenced by `GatewayRoute`, `ExternalConnector`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Threshold `1..100`; `open_state_duration_sec >= 5`.
- **Lifecycle:** `ACTIVE -> ARCHIVED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-31` — `CircuitBreakerState`
- **Purpose:** Live runtime state snapshot of an active circuit breaker per dependency.
- **Primary Identifier:** `cb_state_id` (UUID)
- **Important Attributes:** `target_type`, `target_id`, `state` (`CLOSED`/`OPEN`/`HALF_OPEN`/`FORCED_OPEN`), `failure_rate_pct`, `last_transition_at`, `next_probe_at`
- **Relationships:** References `CircuitBreakerPolicy`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Unique `(target_type, target_id)`.
- **Lifecycle:** `CLOSED <-> OPEN <-> HALF_OPEN` (or `FORCED_OPEN`)
- **Privacy Classification:** Internal Operational

#### `ENT-INT-32` — `IntegrationHealthMetric`
- **Purpose:** Time-bucketed golden-signals telemetry rollup (requests, errors, latency percentiles, saturation).
- **Primary Identifier:** `metric_id` (UUID)
- **Important Attributes:** `target_type`, `target_id`, `bucket_start`, `bucket_interval_sec`, `request_count`, `error_4xx_count`, `error_5xx_count`, `latency_p50_ms`, `latency_p95_ms`, `latency_p99_ms`
- **Relationships:** Aggregated per route, connector, or event topic.
- **Ownership:** `MOD-20` (consumed by `MOD-18`)
- **Validation Rules:** Zero PII labels; non-negative counters.
- **Lifecycle:** `RECORDED -> ARCHIVED -> PURGED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-33` — `IntegrationAlertRule`
- **Purpose:** Configurable SLO and anomaly alerting rule for integration infrastructure.
- **Primary Identifier:** `alert_rule_id` (UUID)
- **Important Attributes:** `rule_name`, `target_scope`, `metric_expression`, `threshold_value`, `evaluation_window_sec`, `severity`, `cooldown_sec`, `notification_channel_ref`, `enabled`
- **Relationships:** Triggers `IntegrationAlertEvent`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `cooldown_sec >= 60`; valid severity enum.
- **Lifecycle:** `ENABLED <-> DISABLED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-34` — `IntegrationAlertEvent`
- **Purpose:** Fired operational alert instance linked to a rule breach and deduplication window.
- **Primary Identifier:** `alert_event_id` (UUID)
- **Important Attributes:** `alert_rule_id`, `target_id`, `severity`, `triggered_at`, `resolved_at`, `occurrence_count`, `dispatched_notification_id`, `status`
- **Relationships:** Belongs to `IntegrationAlertRule`; optionally links to `IntegrationIncident`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Deduplicates within rule cooldown window.
- **Lifecycle:** `OPEN -> ACKNOWLEDGED -> RESOLVED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-35` — `IntegrationIncident`
- **Purpose:** Operational incident record tracking integration outages, root causes, and recovery actions.
- **Primary Identifier:** `incident_id` (UUID)
- **Important Attributes:** `title`, `severity`, `affected_targets[]`, `root_cause_category`, `security_incident_ref` (`MOD-19`), `opened_by`, `opened_at`, `resolved_at`, `summary`
- **Relationships:** Links to `IntegrationAlertEvent`, `DeadLetterRecord`.
- **Ownership:** `MOD-20` (security incidents owned by `MOD-19`)
- **Validation Rules:** Closure requires `root_cause_category` and `summary`.
- **Lifecycle:** `OPEN -> MITIGATING -> RESOLVED -> POSTMORTEM_CLOSED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-36` — `ConfigSnapshot`
- **Purpose:** Immutable versioned snapshot of gateway routes, policies, and mappings for safe rollback.
- **Primary Identifier:** `snapshot_id` (UUID)
- **Important Attributes:** `environment`, `config_version`, `snapshot_sha256`, `payload_json`, `created_by`, `created_at`, `rollback_source_version`
- **Relationships:** Captures state across `GatewayRoute`, `RateLimitPolicy`, `DataMappingSpec`.
- **Ownership:** `MOD-20`
- **Validation Rules:** Monotonic `config_version` per environment; immutable.
- **Lifecycle:** `ACTIVE -> SUPERSEDED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-37` — `MaintenanceWindow`
- **Purpose:** Scheduled downtime or drain window for a specific connector or route.
- **Primary Identifier:** `window_id` (UUID)
- **Important Attributes:** `target_type`, `target_id`, `starts_at`, `ends_at`, `drain_mode`, `reason`, `approved_by`, `status`
- **Relationships:** References `ExternalConnector` or `GatewayRoute`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `ends_at > starts_at`.
- **Lifecycle:** `SCHEDULED -> ACTIVE -> COMPLETED / CANCELLED`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-38` — `OutboundBudgetPolicy`
- **Purpose:** Daily/monthly outbound call cap protecting metered external connectors from runaway cost/usage.
- **Primary Identifier:** `budget_policy_id` (UUID)
- **Important Attributes:** `connector_id`, `period_type`, `max_calls`, `current_calls`, `warn_pct_1`, `warn_pct_2`, `enforcement_action`, `period_reset_at`
- **Relationships:** Belongs to `ExternalConnector`.
- **Ownership:** `MOD-20`
- **Validation Rules:** `0 < warn_pct_1 < warn_pct_2 < 100`.
- **Lifecycle:** `ACTIVE -> WARNING -> THROTTLED -> RESET`
- **Privacy Classification:** Internal Operational

#### `ENT-INT-39` — `ModuleOwnershipRegistry`
- **Purpose:** Authoritative machine-readable registry mapping all 20 MSU DI modules to their owned URI prefixes, schemas, and event namespaces.
- **Primary Identifier:** `ownership_id` (UUID)
- **Important Attributes:** `module_code` (`MOD-01`..`MOD-20`), `module_name`, `uri_prefix`, `db_schema_name`, `event_namespace`, `owner_role`, `status`
- **Relationships:** Referenced by `GatewayRoute`, `ApiContract`, `EventTypeDefinition`.
- **Ownership:** `MOD-20` (governed with `MOD-17`)
- **Validation Rules:** Unique `module_code`, `uri_prefix`, and `event_namespace`.
- **Lifecycle:** `ACTIVE -> UPDATED`
- **Privacy Classification:** Internal Governance

## 27. Conceptual REST API Specification (`/api/v1/integration/*` — 50 Endpoints)

All **50** conceptual endpoints adhere to `docs/03_ARCHITECTURE/API_ARCHITECTURE.md`: HTTPS (TLS 1.3), URI major versioning (`/api/v1/integration/...`), plural kebab-case nouns, OpenAPI `3.1.1` / JSON Schema `2020-12` contracts, `{data, meta}` pagination envelopes, W3C `traceparent` / `X-Correlation-Id` headers, and RFC 9457 (`application/problem+json`) error payloads.

| # | Category | Method | Path | Purpose | Permission | Ownership |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | API Gateway Routes | `POST` | `/api/v1/integration/routes` | Register a new API gateway route | `integration:routes:write` | `MOD-20` |
| `02` | API Gateway Routes | `GET` | `/api/v1/integration/routes` | List registered routes with filtering & pagination | `integration:routes:read` | `MOD-20` |
| `03` | API Gateway Routes | `PATCH` | `/api/v1/integration/routes/{route_id}` | Update mutable route timeouts, policies, or status | `integration:routes:write` | `MOD-20` |
| `04` | API Gateway Routes | `POST` | `/api/v1/integration/routes/{route_id}/suspend` | Emergency kill-switch suspension of a gateway route | `integration:killswitch:execute` + MFA | `MOD-20` / `MOD-19` |
| `05` | API Contracts & Versions | `POST` | `/api/v1/integration/contracts` | Create top-level API contract family | `integration:contracts:write` | `MOD-20` |
| `06` | API Contracts & Versions | `POST` | `/api/v1/integration/contracts/{contract_id}/versions` | Submit a new OpenAPI `3.1.1` contract version | `integration:contracts:write` | `MOD-20` |
| `07` | API Contracts & Versions | `POST` | `/api/v1/integration/contracts/{contract_id}/versions/{version_id}/publish` | Approve and publish a reviewed contract version | `integration:contracts:approve` | `MOD-20` |
| `08` | API Contracts & Versions | `POST` | `/api/v1/integration/contracts/{contract_id}/versions/{version_id}/deprecate` | Schedule deprecation and Sunset headers for an API version | `integration:contracts:approve` | `MOD-20` |
| `09` | Schema Registry | `POST` | `/api/v1/integration/schemas` | Register a versioned JSON Schema `2020-12` definition | `integration:schemas:write` | `MOD-20` |
| `10` | Schema Registry | `GET` | `/api/v1/integration/schemas/{schema_id}` | Retrieve a registered schema definition and checksum | `integration:schemas:read` | `MOD-20` |
| `11` | Schema Registry | `POST` | `/api/v1/integration/schemas/{schema_id}/validate` | Validate a sample JSON payload against a registered schema | `integration:schemas:read` | `MOD-20` |
| `12` | Integration Clients & Credentials | `POST` | `/api/v1/integration/clients` | Onboard an internal service or external partner client | `integration:clients:write` | `MOD-20` |
| `13` | Integration Clients & Credentials | `POST` | `/api/v1/integration/clients/{client_id}/credentials` | Issue or rotate client credential with grace window | `integration:credentials:write` + MFA | `MOD-20` |
| `14` | Integration Clients & Credentials | `POST` | `/api/v1/integration/clients/{client_id}/credentials/{credential_id}/revoke` | Immediately revoke a client credential | `integration:credentials:revoke` | `MOD-20` / `MOD-19` |
| `15` | Integration Clients & Credentials | `POST` | `/api/v1/integration/clients/{client_id}/offboard` | Atomically offboard a partner client and retire subscriptions | `integration:clients:admin` + MFA | `MOD-20` |
| `16` | Rate Limits & Quotas | `POST` | `/api/v1/integration/rate-limit-policies` | Create a reusable rate-limiting policy | `integration:policies:write` | `MOD-20` |
| `17` | Rate Limits & Quotas | `GET` | `/api/v1/integration/clients/{client_id}/quota` | Inspect current quota usage and remaining allowance | `integration:quotas:read` | `MOD-20` |
| `18` | Rate Limits & Quotas | `POST` | `/api/v1/integration/clients/{client_id}/quota/override` | Apply a time-bound peak quota override (max 14 days) | `integration:quotas:write` | `MOD-20` |
| `19` | Internal Contracts & Ownership | `POST` | `/api/v1/integration/internal-contracts` | Register a module-to-module synchronous service contract | `integration:contracts:write` | `MOD-20` |
| `20` | Internal Contracts & Ownership | `GET` | `/api/v1/integration/ownership-matrix` | Retrieve authoritative 20-module URI, schema, and event ownership registry | `integration:catalog:read` | `MOD-20` |
| `21` | Event Catalog & Publishing | `POST` | `/api/v1/integration/events/types` | Register a canonical domain event type and schema | `integration:events:write` | `MOD-20` |
| `22` | Event Catalog & Publishing | `POST` | `/api/v1/integration/events/subscriptions` | Subscribe an internal consumer module to an event type | `integration:events:subscribe` | `MOD-20` |
| `23` | Event Catalog & Publishing | `POST` | `/api/v1/integration/events/publish` | Publish a schema-validated domain event (for out-of-process producers) | `integration:events:publish` | `MOD-20` |
| `24` | Event Catalog & Publishing | `GET` | `/api/v1/integration/events/stream` | Open authenticated Server-Sent Events (SSE) push stream | `integration:events:stream` | `MOD-20` |
| `25` | Dead-Letter Queue & Replay | `GET` | `/api/v1/integration/dlq` | List dead-lettered events/webhooks with sanitized metadata | `integration:dlq:read` | `MOD-20` |
| `26` | Dead-Letter Queue & Replay | `POST` | `/api/v1/integration/dlq/{dlq_id}/replay` | Replay a single resolved dead-letter record | `integration:dlq:replay` | `MOD-20` |
| `27` | Dead-Letter Queue & Replay | `POST` | `/api/v1/integration/dlq/replay-batch` | Replay a filtered batch of DLQ records with throttling | `integration:dlq:replay` | `MOD-20` |
| `28` | External Connectors | `POST` | `/api/v1/integration/connectors` | Register a new external system connector (defaults to `SYNTHETIC_ONLY`) | `integration:connectors:write` | `MOD-20` |
| `29` | External Connectors | `POST` | `/api/v1/integration/connectors/{connector_id}/authorize` | Approve promotion of a connector from `SYNTHETIC_ONLY`/`PENDING_APPROVAL` to `AUTHORIZED` | `integration:connectors:approve` + MFA | `MOD-20` / `MOD-17` |
| `30` | External Connectors | `POST` | `/api/v1/integration/connectors/{connector_id}/suspend` | Immediately suspend an external connector (kill switch) | `integration:killswitch:execute` + MFA | `MOD-20` / `MOD-19` |
| `31` | External Connectors | `POST` | `/api/v1/integration/connectors/{connector_id}/test-synthetic` | Execute deterministic synthetic mock adapter self-test | `integration:connectors:test` | `MOD-20` |
| `32` | Inbound External Callbacks | `POST` | `/api/v1/integration/inbound/{connector_code}` | Receive and verify signed external provider webhook/callback | Provider HMAC/mTLS + IP allowlist | `MOD-20` |
| `33` | Outbound Webhooks | `POST` | `/api/v1/integration/webhooks` | Register an outbound webhook subscription and initiate challenge | `integration:webhooks:write` | `MOD-20` |
| `34` | Outbound Webhooks | `POST` | `/api/v1/integration/webhooks/{webhook_id}/ping` | Send a signed synthetic ping event to test receiver | `integration:webhooks:write` | `MOD-20` |
| `35` | Outbound Webhooks | `POST` | `/api/v1/integration/webhooks/{webhook_id}/rotate-secret` | Rotate webhook signing secret with dual-signature grace period | `integration:webhooks:write` + MFA | `MOD-20` |
| `36` | Outbound Webhooks | `GET` | `/api/v1/integration/webhooks/{webhook_id}/deliveries` | Inspect recent outbound webhook delivery attempts | `integration:webhooks:read` | `MOD-20` |
| `37` | Data Mapping & Transformation | `POST` | `/api/v1/integration/mappings` | Create a declarative `DataMappingSpec` | `integration:mappings:write` | `MOD-20` |
| `38` | Data Mapping & Transformation | `POST` | `/api/v1/integration/mappings/{mapping_id}/dry-run` | Execute a non-mutating transformation dry-run on synthetic input | `integration:mappings:read` | `MOD-20` |
| `39` | Data Mapping & Transformation | `PUT` | `/api/v1/integration/code-mappings/{code_set_name}` | Upsert external-to-canonical reference code cross-walk entries | `integration:mappings:write` | `MOD-20` |
| `40` | Batch Jobs & Reconciliation | `POST` | `/api/v1/integration/jobs` | Submit an asynchronous batch import/export/sync job | `integration:jobs:write` | `MOD-20` |
| `41` | Batch Jobs & Reconciliation | `GET` | `/api/v1/integration/jobs/{job_id}` | Check batch job progress, counts, and quarantined error summary | `integration:jobs:read` | `MOD-20` |
| `42` | Batch Jobs & Reconciliation | `POST` | `/api/v1/integration/reconciliations` | Trigger cross-system count and checksum reconciliation | `integration:reconcile:execute` | `MOD-20` |
| `43` | Resilience & Circuit Breakers | `GET` | `/api/v1/integration/circuit-breakers` | Inspect current circuit breaker states across dependencies | `integration:health:read` | `MOD-20` |
| `44` | Resilience & Circuit Breakers | `POST` | `/api/v1/integration/circuit-breakers/{target_id}/override` | Manually force-open or reset a circuit breaker during incident handling | `integration:resilience:admin` + MFA | `MOD-20` |
| `45` | Health, Telemetry & Traces | `GET` | `/api/v1/integration/health/ready` | Check gateway, broker/outbox, and connector readiness status | Public minimal / `integration:health:read` detailed | `MOD-20` |
| `46` | Health, Telemetry & Traces | `GET` | `/api/v1/integration/metrics/summary` | Retrieve aggregated golden-signals telemetry for SLO/MOD-18 reporting | `integration:metrics:read` | `MOD-20` |
| `47` | Health, Telemetry & Traces | `GET` | `/api/v1/integration/traces/{correlation_id}` | Inspect sanitized end-to-end distributed spans for a `correlation_id` | `integration:traces:read` | `MOD-20` |
| `48` | Alerts & Incidents | `POST` | `/api/v1/integration/incidents` | Create or update an operational `IntegrationIncident` record | `integration:incidents:write` | `MOD-20` |
| `49` | Configuration & Maintenance | `POST` | `/api/v1/integration/config/rollback` | Roll back gateway/mapping configuration to a verified historical snapshot | `integration:config:admin` + MFA | `MOD-20` |
| `50` | Developer Catalog & Audit Export | `GET` | `/api/v1/integration/audit/inventory` | Export sanitized machine-readable inventory of routes, connectors, and ownership mappings | `integration:audit:export` | `MOD-20` |

### Endpoint Contract Details (Parameters, Responses, Validation & Errors)

| # | Method & Path | Request Params / Payload | Response | Validation Rules | Error Cases |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | `POST /api/v1/integration/routes` | `path_pattern`, `http_methods`, `owning_module`, `contract_version_id`, `timeout_ms` | `201` `GatewayRoute` | Path prefix `/api/v<N>/`; no active collision; owner matches matrix | `400`, `401`, `403`, `409`, `422` |
| `02` | `GET /api/v1/integration/routes` | Query: `owning_module`, `status`, `api_version`, `limit`, `cursor` | `200` `{data[], meta}` | `limit <= 100`; valid status enum | `400`, `401`, `403` |
| `03` | `PATCH /api/v1/integration/routes/{route_id}` | `timeout_ms`, `rate_limit_policy_id`, `cb_policy_id`, `status` | `200` updated `GatewayRoute` | Valid lifecycle transition; immutable `owning_module` | `400`, `401`, `403`, `404`, `409` |
| `04` | `POST /api/v1/integration/routes/{route_id}/suspend` | `incident_ref`, `reason` | `200` `SUSPENDED` route state | Non-empty `reason`; privileged session required | `401`, `403`, `404`, `422` |
| `05` | `POST /api/v1/integration/contracts` | `contract_code`, `title`, `owning_module`, `visibility_tier` | `201` `ApiContract` | Unique `contract_code`; valid `owning_module` | `400`, `403`, `409`, `422` |
| `06` | `POST /api/v1/integration/contracts/{contract_id}/versions` | `semantic_version`, `openapi_spec_json` | `201` `ApiContractVersion` + breaking-change diff | OpenAPI `3.1.1` lint passes; breaking changes require major bump | `400`, `403`, `409`, `422` |
| `07` | `POST /api/v1/integration/contracts/{contract_id}/versions/{version_id}/publish` | `approval_notes` | `200` `PUBLISHED` contract version | SoD: `approver != submitter`; status must be `APPROVED` | `401`, `403`, `404`, `409` |
| `08` | `POST /api/v1/integration/contracts/{contract_id}/versions/{version_id}/deprecate` | `sunset_at`, `replacement_version_id`, `migration_guide_url` | `201` `ApiDeprecationNotice` | `sunset_at` meets minimum `90-day` notice policy | `400`, `403`, `404`, `422` |
| `09` | `POST /api/v1/integration/schemas` | `schema_name`, `namespace`, `version`, `owning_module`, `compatibility_mode`, `schema_json` | `201` `SchemaDefinition` | Valid JSON Schema `2020-12`; compatibility check passes | `400`, `403`, `409`, `422` |
| `10` | `GET /api/v1/integration/schemas/{schema_id}` | Path: `schema_id` | `200` `SchemaDefinition` | Valid UUID | `401`, `403`, `404` |
| `11` | `POST /api/v1/integration/schemas/{schema_id}/validate` | `payload` | `200` `{valid, violations[]}` | Payload size `<= 1 MB` | `400`, `404`, `413` |
| `12` | `POST /api/v1/integration/clients` | `client_code`, `display_name`, `client_type`, `environment`, `allowed_scopes[]` | `201` `IntegrationClient` | Unique `client_code`; external clients require approval ref | `400`, `403`, `409`, `422` |
| `13` | `POST /api/v1/integration/clients/{client_id}/credentials` | `credential_type`, `expires_in_days`, `grace_hours` | `201` metadata + one-time secret value | Max 2 active credentials per client | `401`, `403`, `404`, `409` |
| `14` | `POST /api/v1/integration/clients/{client_id}/credentials/{credential_id}/revoke` | `reason` | `200` `REVOKED` credential record | Non-empty reason; propagates to gateway cache `<= 5s` | `401`, `403`, `404` |
| `15` | `POST /api/v1/integration/clients/{client_id}/offboard` | `approval_ref`, `reason` | `200` offboarding summary | Checks active dependencies before retiring | `401`, `403`, `404`, `409` |
| `16` | `POST /api/v1/integration/rate-limit-policies` | `policy_name`, `dimension`, `algorithm`, `requests_per_window`, `window_seconds`, `burst_limit`, `fallback_mode` | `201` `RateLimitPolicy` | Positive integers; safe `fallback_mode` | `400`, `403`, `409`, `422` |
| `17` | `GET /api/v1/integration/clients/{client_id}/quota` | Path: `client_id` | `200` `QuotaAllocation` | Client exists | `401`, `403`, `404` |
| `18` | `POST /api/v1/integration/clients/{client_id}/quota/override` | `max_requests`, `expires_at`, `change_ticket_ref` | `200` updated `QuotaAllocation` | `expires_at <= now + 14d` | `400`, `403`, `404`, `422` |
| `19` | `POST /api/v1/integration/internal-contracts` | `provider_module`, `consumer_module`, `operation_name`, `transport_mode`, `request_schema_id`, `response_schema_id` | `201` `InternalServiceContract` | `provider_module` owns target domain | `400`, `403`, `409`, `422` |
| `20` | `GET /api/v1/integration/ownership-matrix` | Query: `module_code` (optional) | `200` `{data[]}` | Valid `MOD-01`..`MOD-20` filter | `400`, `401` |
| `21` | `POST /api/v1/integration/events/types` | `event_type`, `producer_module`, `schema_id`, `ordering_required`, `data_classification` | `201` `EventTypeDefinition` | Unique `event_type`; producer matches ownership matrix | `400`, `403`, `409`, `422` |
| `22` | `POST /api/v1/integration/events/subscriptions` | `event_type_id`, `consumer_module`, `delivery_mode`, `retry_policy_id` | `201` `EventSubscription` | Consumer cleared for event `data_classification` | `400`, `403`, `409`, `422` |
| `23` | `POST /api/v1/integration/events/publish` | Canonical event envelope + `Idempotency-Key` | `202` `{event_id, status: ACCEPTED}` | Caller matches `producer_module`; payload passes schema | `400`, `401`, `403`, `422` |
| `24` | `GET /api/v1/integration/events/stream` | Query: `topics[]`; Header: `Last-Event-ID` | `200` `text/event-stream` | Max 3 concurrent streams/user; authorized topics only | `401`, `403`, `429` |
| `25` | `GET /api/v1/integration/dlq` | Query: `source_type`, `status`, `from`, `to`, `limit` | `200` `{data[], meta}` | Restricted PII masked in listing | `400`, `401`, `403` |
| `26` | `POST /api/v1/integration/dlq/{dlq_id}/replay` | `reason` | `202` `{dlq_id, replay_batch_id, status}` | Record must be in `OPEN` state | `401`, `403`, `404`, `409` |
| `27` | `POST /api/v1/integration/dlq/replay-batch` | `dlq_ids[]`, `rate_per_sec`, `reason`, `secondary_approval_ref` | `202` `{replay_batch_id, count}` | Batches `> 1000` require secondary approval | `400`, `403`, `422` |
| `28` | `POST /api/v1/integration/connectors` | `connector_code`, `category`, `environment`, `egress_allowlist[]`, `secret_ref` | `201` `ExternalConnector` | Defaults to `SYNTHETIC_ONLY`; SSRF-safe allowlist | `400`, `403`, `409`, `422` |
| `29` | `POST /api/v1/integration/connectors/{connector_id}/authorize` | `security_review_ref`, `privacy_review_ref`, `written_auth_ref` | `200` `AUTHORIZED` connector | SoD: `approver != submitter`; written institutional auth required | `401`, `403`, `404`, `409` |
| `30` | `POST /api/v1/integration/connectors/{connector_id}/suspend` | `incident_ref`, `reason` | `200` `SUSPENDED` connector | Halts outbound calls within `<= 5s` | `401`, `403`, `404` |
| `31` | `POST /api/v1/integration/connectors/{connector_id}/test-synthetic` | `scenario` (`SUCCESS`/`TIMEOUT`/`RATE_LIMIT`/`BAD_PAYLOAD`) | `200` synthetic test diagnostics | Allowed only on `SYNTHETIC_ONLY` or sandbox connectors | `400`, `403`, `404` |
| `32` | `POST /api/v1/integration/inbound/{connector_code}` | Raw provider payload + provider signature & timestamp headers | `202` `{receipt_id, status}` | Valid signature, fresh timestamp `<= 300s`, deduplicated `provider_event_id` | `400`, `401`, `403`, `409`, `429` |
| `33` | `POST /api/v1/integration/webhooks` | `client_id`, `target_url`, `subscribed_event_types[]`, `field_projection_json` | `201` `WebhookSubscription` | HTTPS only; SSRF check; approved projection | `400`, `403`, `422` |
| `34` | `POST /api/v1/integration/webhooks/{webhook_id}/ping` | `{}` | `200` `{http_status, latency_ms, verified}` | Max `10 pings/hour/subscription` | `403`, `404`, `429`, `502` |
| `35` | `POST /api/v1/integration/webhooks/{webhook_id}/rotate-secret` | `grace_hours` (`0..24`) | `200` rotation metadata + one-time new secret | Audited in `MOD-19` | `401`, `403`, `404`, `422` |
| `36` | `GET /api/v1/integration/webhooks/{webhook_id}/deliveries` | Query: `status`, `limit`, `cursor` | `200` `{data[], meta}` | Sanitized response headers/status only | `401`, `403`, `404` |
| `37` | `POST /api/v1/integration/mappings` | `mapping_code`, `source_schema_id`, `target_schema_id`, `mapping_rules_json`, `redaction_policy_json` | `201` `DataMappingSpec` | All mandatory target fields mapped | `400`, `403`, `422` |
| `38` | `POST /api/v1/integration/mappings/{mapping_id}/dry-run` | `sample_payload` | `200` `{transformed_payload, redactions[], warnings[]}` | Sample size `<= 256 KB` | `400`, `404`, `413`, `422` |
| `39` | `PUT /api/v1/integration/code-mappings/{code_set_name}` | `external_system`, `entries[]` | `200` updated code mapping set | Canonical codes must exist in owning module enum | `400`, `403`, `422` |
| `40` | `POST /api/v1/integration/jobs` | `job_type`, `connector_id`, `mapping_id`, `input_object_ref`, `input_file_sha256` + `Idempotency-Key` | `202` `IntegrationJob` | Checksum verified; no concurrent duplicate job | `400`, `403`, `409`, `422` |
| `41` | `GET /api/v1/integration/jobs/{job_id}` | Path: `job_id` | `200` `IntegrationJob` + stage metrics | Valid UUID | `401`, `403`, `404` |
| `42` | `POST /api/v1/integration/reconciliations` | `connector_id`, `owning_module`, `window_start`, `window_end` | `201` `ReconciliationReport` | Valid UTC ISO-8601 window | `400`, `403`, `422` |
| `43` | `GET /api/v1/integration/circuit-breakers` | Query: `state`, `target_type` | `200` `{data[]}` | Valid enum filters | `401`, `403` |
| `44` | `POST /api/v1/integration/circuit-breakers/{target_id}/override` | `target_state` (`FORCED_OPEN`/`CLOSED`), `incident_ref`, `reason` | `200` `CircuitBreakerState` | Requires `incident_ref` and audit reason | `401`, `403`, `404`, `422` |
| `45` | `GET /api/v1/integration/health/ready` | None | `200`/`503` readiness summary (detailed breakdown if authenticated SRE) | Zero internal secrets or hostnames in public response | `503` |
| `46` | `GET /api/v1/integration/metrics/summary` | Query: `target_type`, `target_id`, `from`, `to`, `interval` | `200` `{data[]}` | Max query span `31 days`; zero PII | `400`, `401`, `403` |
| `47` | `GET /api/v1/integration/traces/{correlation_id}` | Path: `correlation_id` | `200` ordered span timeline | Access audited in `MOD-19`; payload bodies excluded | `401`, `403`, `404` |
| `48` | `POST /api/v1/integration/incidents` | `title`, `severity`, `affected_targets[]`, `root_cause_category`, `security_incident_ref` | `201` `IntegrationIncident` | Valid severity and target references | `400`, `403`, `422` |
| `49` | `POST /api/v1/integration/config/rollback` | `environment`, `target_config_version`, `reason` | `200` new active `ConfigSnapshot` | Snapshot checksum verified; creates new versioned audit entry | `400`, `401`, `403`, `404`, `409` |
| `50` | `GET /api/v1/integration/audit/inventory` | Query: `environment`, `format` (`json`/`csv`) | `200` inventory document + SHA-256 header | Excludes all secrets and PII; export audited in `MOD-19` | `401`, `403`, `422` |

## 28. Detailed Integration & Gateway Workflows (`WF-INT-01` to `WF-INT-28`)

The **28** operational and governance workflows below cover inbound gateway routing, API lifecycle, internal contracts, event outbox/DLQ, external ACL connectors, signed webhooks, data transformation, resilience, peak traffic shaping, reconciliation, security containment, and offboarding.

### `WF-INT-01` — Inbound API Gateway Request Processing & Routing
- **Trigger:** External or internal client sends an HTTPS API request to gateway ingress.
- **Actor / Component:** API Client & API Gateway Runtime
- **Preconditions:** Active `GatewayRoute` exists and TLS 1.3 certificate is valid.
- **Main Steps:** 1. Terminate TLS 1.3 and enforce payload/header guardrails (`FR-INT-002`, `FR-INT-009`). 2. Extract/generate W3C `traceparent` and `X-Correlation-Id`. 3. Validate JWT/API key via `MOD-01` keys and strip spoofed internal headers. 4. Check route scopes, IP/CORS rules, and rate-limit/quota buckets. 5. Check circuit breaker and forward request to owning module with deadline budget. 6. Normalize response headers and emit golden-signal metrics.
- **Alternative Paths:** Unauthenticated public metadata endpoints skip step 3 token validation while retaining rate limiting and CORS enforcement.
- **Failure Paths:** Invalid token returns `401`; missing scope returns `403`; exceeded rate limit returns `429`; circuit open returns `503`; all formatted as RFC 9457.
- **Result:** Authorized request completes at owning module with full end-to-end trace continuity.
- **Audit Requirements:** Log structured access entry; emit security denial events to `MOD-19` on `401`/`403`.

### `WF-INT-02` — API Contract Registration, Linting & Breaking-Change Check
- **Trigger:** Module engineer submits a new OpenAPI `3.1.1` contract version via CI or admin API.
- **Actor / Component:** Module Developer & API Contract Validator
- **Preconditions:** Top-level `ApiContract` exists for the owning module.
- **Main Steps:** 1. Validate OpenAPI `3.1.1` and JSON Schema `2020-12` syntax. 2. Verify URI namespace against `ModuleOwnershipRegistry`. 3. Diff candidate against active major version for breaking changes. 4. Persist `ApiContractVersion` in `REVIEW` state with SHA-256 checksum.
- **Alternative Paths:** If breaking changes are detected, engineer increments major URI prefix (`/api/v2/...`) and submits as new major track.
- **Failure Paths:** Lint or ownership violation rejects submission with `422`/`409` and structured JSON-path diagnostics.
- **Result:** Verified contract version enters approval queue ready for SoD sign-off.
- **Audit Requirements:** Emit `integration.contract.submitted` audit record to `MOD-19`.

### `WF-INT-03` — Dual-Control API Version Publication & Route Activation
- **Trigger:** API Architect approves a reviewed contract version for publication.
- **Actor / Component:** API Architect & Integration Admin
- **Preconditions:** `ApiContractVersion` is in `APPROVED` state; automated contract tests passed.
- **Main Steps:** 1. Verify `approver_id != submitter_id` (SoD). 2. Capture pre-change `ConfigSnapshot`. 3. Transition contract to `PUBLISHED` and activate linked `GatewayRoute` rules. 4. Publish updated metadata to developer catalog.
- **Alternative Paths:** Dry-run validation (`/validate`) may be executed first without mutating live routing.
- **Failure Paths:** SoD breach returns `403`; route collision aborts transaction cleanly without partial activation.
- **Result:** New API version serves traffic cleanly with rollback snapshot preserved.
- **Audit Requirements:** Record approver, diff hash, and snapshot version in `MOD-19` audit log.

### `WF-INT-04` — API Deprecation, Consumer Notification & Sunset Retirement
- **Trigger:** Platform team initiates deprecation of an older major API version.
- **Actor / Component:** API Platform Admin
- **Preconditions:** Replacement API version is `PUBLISHED` and active.
- **Main Steps:** 1. Create `ApiDeprecationNotice` with `sunset_at >= now + 90d`. 2. Enable `Deprecation` and `Sunset` response headers on retiring routes. 3. Dispatch migration notices to active consumers via `MOD-13`. 4. Track consumer traffic decay until sunset date; transition route to `RETIRED` (`410 Gone`).
- **Alternative Paths:** If critical internal consumer still sends traffic near sunset, extend window with governance approval.
- **Failure Paths:** Attempting to set sunset shorter than policy minimum fails with `422`.
- **Result:** Clean, zero-surprise retirement of legacy API version.
- **Audit Requirements:** Audit deprecation scheduling, consumer notices, and final retirement event.

### `WF-INT-05` — Integration Client Onboarding & Scoped Credential Issuance
- **Trigger:** Internal service or approved external partner requests API credentials.
- **Actor / Component:** Integration Admin & Partner Admin
- **Preconditions:** Written approval reference exists for external partners (`MOD-17`/`MOD-19`).
- **Main Steps:** 1. Register `IntegrationClient` with environment tag and least-privilege scopes. 2. Attach `QuotaAllocation` and `RateLimitPolicy`. 3. Generate credential, persist salted cryptographic hash/vault ref only, and return secret once.
- **Alternative Paths:** Sandbox developer onboarding issues `SANDBOX`-only credentials routed strictly to mock adapters.
- **Failure Paths:** Missing governance approval or overly broad wildcard scopes reject onboarding with `403`/`422`.
- **Result:** Client is ready to authenticate within its exact scope and quota boundaries.
- **Audit Requirements:** Emit client creation and credential issuance events (zero secret values) to `MOD-19`.

### `WF-INT-06` — Zero-Downtime Credential Rotation & Emergency Revocation
- **Trigger:** Scheduled key rotation approaches or security team reports suspected key compromise.
- **Actor / Component:** Integration Admin / Security Admin (`MOD-19`)
- **Preconditions:** Active `ClientCredential` exists.
- **Main Steps:** 1. For planned rotation, issue secondary credential (`grace_hours <= 72`) while primary remains valid. 2. Partner switches to new credential; primary auto-expires. 3. For compromise, invoke `/revoke` immediately to invalidate key and broadcast revocation to gateway cache within `<= 5s`.
- **Alternative Paths:** Partner may explicitly revoke old key early once migration is confirmed.
- **Failure Paths:** Issuing a third concurrent active key is rejected with `409 Conflict`.
- **Result:** Credentials rotate without downtime or revoke within seconds during incidents.
- **Audit Requirements:** Mandatory MFA audit log in `MOD-19` for both rotation and revocation.

### `WF-INT-07` — Idempotent Mutating Request Handling
- **Trigger:** Client submits a mutating request (e.g., fee checkout or batch job) with `Idempotency-Key`.
- **Actor / Component:** API Client & API Gateway Runtime
- **Preconditions:** Route has `idempotency_required = true`.
- **Main Steps:** 1. Compute SHA-256 hash of canonical request payload. 2. Insert `IdempotencyRecord` (`IN_PROGRESS`). 3. Forward to owning module, capture response, update record to `COMPLETED`. 4. On retry with same key and matching hash, return stored response without re-executing mutation.
- **Alternative Paths:** If initial request is still `IN_PROGRESS`, return `409 Conflict` (`Retry-After: 2`) to prevent race conditions.
- **Failure Paths:** Same key reused with a different payload hash returns `409 Idempotency Mismatch`.
- **Result:** Network retries never create duplicate financial charges or duplicate jobs.
- **Audit Requirements:** Log idempotency cache hit/mismatch telemetry with `correlation_id`.

### `WF-INT-08` — Internal Module-to-Module Synchronous Contract Call
- **Trigger:** One MSU DI module (e.g., `MOD-04` Examination) queries another owning module (e.g., `MOD-03` Academic) via internal contract.
- **Actor / Component:** Consumer Module & Provider Module
- **Preconditions:** `InternalServiceContract` is active.
- **Main Steps:** 1. Validate request DTO against registered JSON Schema. 2. Propagate `correlation_id` and verified principal context. 3. Execute in-process typed `Protocol` call (or `HTTP_INTERNAL` if extracted). 4. Validate response DTO and return to caller.
- **Alternative Paths:** Isolated `SUB-AI-01` (`ai_rag_service`) traverses authenticated `HTTP_INTERNAL` gateway route with read-only scope.
- **Failure Paths:** Timeout or validation failure returns standardized typed `InternalContractError`.
- **Result:** Zero direct cross-schema SQL access; clean decoupling across all 20 modules.
- **Audit Requirements:** Emit internal span latency and error metrics; audit cross-module privileged reads.

### `WF-INT-09` — Transactional Outbox Domain Event Publishing
- **Trigger:** Owning module commits a business state transition (e.g., `MOD-02` approves admission).
- **Actor / Component:** Owning Module & Outbox Relay Worker
- **Preconditions:** `EventTypeDefinition` is `ACTIVE`.
- **Main Steps:** 1. Module writes business row and `OutboxEventRecord` (`PENDING`) inside one atomic DB transaction. 2. Relay worker polls pending outbox rows, validates envelope schema, publishes to event bus/dispatcher, and marks `PUBLISHED`.
- **Alternative Paths:** In single-node Termux prototype mode, in-process async dispatcher consumes directly from SQLite/PostgreSQL outbox.
- **Failure Paths:** Transient broker outage keeps rows `PENDING` with exponential backoff; alerts trigger if lag breaches SLA.
- **Result:** Zero lost events even if process crashes immediately after DB commit.
- **Audit Requirements:** Track `event_id` and `correlation_id` from outbox commit through delivery.

### `WF-INT-10` — At-Least-Once Event Consumption & Deduplication
- **Trigger:** Event dispatcher delivers a domain event to a subscribed consumer module.
- **Actor / Component:** Event Dispatcher & Consumer Module
- **Preconditions:** `EventSubscription` is `ACTIVE`.
- **Main Steps:** 1. Consumer checks `ConsumerDeduplicationEntry` for `(consumer_module, event_id)`. 2. If unseen, executes idempotent handler inside transaction and records `ConsumerDeduplicationEntry`. 3. Acknowledges delivery to dispatcher.
- **Alternative Paths:** If `event_id` already exists in deduplication ledger, consumer immediately acknowledges and increments duplicate-skipped metric.
- **Failure Paths:** Transient failure triggers retry schedule; fatal schema/business error routes event to DLQ.
- **Result:** Exactly-once effective business outcome under at-least-once transport.
- **Audit Requirements:** Record `EventDeliveryAttempt` status, duration, and `correlation_id`.

### `WF-INT-11` — Poison-Message Isolation into Dead-Letter Queue (DLQ)
- **Trigger:** An event or webhook fails delivery beyond `max_attempts` or hits a non-retryable error.
- **Actor / Component:** Event Dispatcher / Webhook Worker
- **Preconditions:** `dlq_enabled = true` on subscription.
- **Main Steps:** 1. Encrypt sensitive payload fields and create `DeadLetterRecord` (`OPEN`) with sanitized failure summary. 2. Remove poison message from active queue partition. 3. Trigger operational alert via `IntegrationAlertRule`.
- **Alternative Paths:** If strict ordering is enabled on a partition, pause only the affected aggregate key lane.
- **Failure Paths:** If DLQ persistence itself fails, halt worker consumption and emit `CRITICAL` alert to prevent data loss.
- **Result:** Healthy events continue flowing while failed item is preserved safely for investigation.
- **Audit Requirements:** Emit DLQ capture metric and alert notification to Integration SRE.

### `WF-INT-12` — Audited Dead-Letter Queue Inspection & Controlled Replay
- **Trigger:** Integration Operator resolves a downstream bug and initiates replay of dead-lettered events.
- **Actor / Component:** Integration Operator
- **Preconditions:** Operator holds `integration:dlq:replay`; root cause is confirmed fixed.
- **Main Steps:** 1. Inspect sanitized DLQ metadata and failure reason. 2. Submit single or rate-throttled batch replay with `reason` (and secondary approval if `> 1000` items). 3. Transition records to `REPLAYING`, re-enqueue with original `event_id` and `correlation_id`, and mark `REPLAYED` upon success.
- **Alternative Paths:** Obsolete/invalid events may be explicitly marked `DISCARDED` with documented justification.
- **Failure Paths:** If replay fails again, record returns to `OPEN` with incremented `replay_attempts` (no infinite loop).
- **Result:** Backlogged events reconcile cleanly without duplicate processing.
- **Audit Requirements:** Mandatory `MOD-19` audit entry capturing operator ID, batch ID, item count, and reason.

### `WF-INT-13` — External Connector Onboarding in Synthetic-Only Mode
- **Trigger:** Architect registers a new external integration (e.g., Payment Gateway or NAD/ABC).
- **Actor / Component:** Integration Architect
- **Preconditions:** Domain requirements and canonical ACL interface exist.
- **Main Steps:** 1. Register `ExternalConnector` with `authorization_status = SYNTHETIC_ONLY`. 2. Bind `SyntheticMockAdapter`, `DataMappingSpec`, `RetryPolicy`, and `CircuitBreakerPolicy`. 3. Run automated synthetic self-tests (`SUCCESS`, `TIMEOUT`, `RATE_LIMIT`, `BAD_PAYLOAD`).
- **Alternative Paths:** None — live endpoints are strictly prohibited at initial registration.
- **Failure Paths:** Attempting to specify a live production URL while `SYNTHETIC_ONLY` fails with `422`.
- **Result:** Connector is fully testable offline with zero external network risk.
- **Audit Requirements:** Log connector registration and synthetic verification results.

### `WF-INT-14` — Formal Institutional Authorization for Live External Connector
- **Trigger:** University administration grants written authorization to connect a live external system.
- **Actor / Component:** Integration Admin, Security Lead (`MOD-19`) & Institutional Authority (`MOD-17`)
- **Preconditions:** Connector passed synthetic tests, security review, and privacy review.
- **Main Steps:** 1. Submit promotion request attaching `written_auth_ref`, `security_review_ref`, and `privacy_review_ref`. 2. Independent approver (`approver != submitter`) approves via MFA. 3. Provision live `secret_ref` in vault and transition connector to `AUTHORIZED` with `next_review_due_at`.
- **Alternative Paths:** If external partner requires mTLS, pin and validate client/server certificate chain prior to activation.
- **Failure Paths:** Missing written authorization, SoD breach, or SSRF allowlist violation blocks activation (`403`/`422`).
- **Result:** Live connector operates under strict egress, quota, and audit governance.
- **Audit Requirements:** Immutable `ConnectorApprovalRecord` and `MOD-19` high-priority audit event.

### `WF-INT-15` — Payment Gateway Checkout & Signed Webhook Reconciliation (MOD-05)
- **Trigger:** Student initiates fee payment in `MOD-05` or payment provider posts settlement webhook.
- **Actor / Component:** `MOD-05` (Finance), Payment Connector & External Provider
- **Preconditions:** Payment connector is active (synthetic mock in prototype).
- **Main Steps:** 1. `MOD-05` invokes ACL interface with `Idempotency-Key` (zero raw card data). 2. Connector signs outbound request and returns hosted checkout reference. 3. On callback, `/inbound/{connector_code}` verifies HMAC signature, timestamp `<= 300s`, and `provider_event_id`. 4. Publishes canonical `finance.payment.settled` event to `MOD-05`.
- **Alternative Paths:** Periodic reconciliation job (`WF-INT-22`) catches any missed provider webhooks.
- **Failure Paths:** Invalid HMAC returns `401` and fires `MOD-19` security alert; duplicate callback returns `200` idempotently.
- **Result:** Authoritative financial ledger in `MOD-05` updates accurately with zero PCI scope creep.
- **Audit Requirements:** Record `InboundCallbackReceipt`, `ConnectorCallLog`, and `MOD-19` financial audit correlation.

### `WF-INT-16` — Consent-Gated National Academic Data Exchange (NAD / ABC / DigiLocker)
- **Trigger:** Authorized export of verified student academic credentials or ABC credits is triggered.
- **Actor / Component:** `MOD-04` (Exams), `MOD-19` (Privacy) & Academic Registry Connector
- **Preconditions:** Connector is `AUTHORIZED` (or synthetic mock in dev) and student consent exists.
- **Main Steps:** 1. Verify active student consent token and purpose code via `MOD-19`. 2. Transform canonical transcript data using `DataMappingSpec` and `ReferenceCodeMapping`. 3. Validate output against national XML/JSON schema. 4. Transmit via signed/mTLS channel and store receipt checksum.
- **Alternative Paths:** Records lacking valid student consent are skipped and logged as `CONSENT_MISSING` without failing consented batch rows.
- **Failure Paths:** Schema validation error quarantines record; provider outage triggers exponential retry.
- **Result:** Legally compliant, consent-verified academic interoperability.
- **Audit Requirements:** Log `consent_ref_id`, `purpose_code`, transfer checksum, and receipt ID in `MOD-19`.

### `WF-INT-17` — Outbound Webhook Registration, SSRF Validation & Challenge Handshake
- **Trigger:** Authorized partner registers an HTTPS webhook endpoint for MSU DI events.
- **Actor / Component:** Partner Admin & Webhook Service
- **Preconditions:** `IntegrationClient` is active and permitted for requested event types.
- **Main Steps:** 1. Validate `https://` scheme, resolve DNS, and verify IP is non-private/non-link-local (SSRF defense). 2. Validate `field_projection_json` against privacy rules. 3. Send synchronous challenge token to target URL and verify exact echo. 4. Issue per-endpoint signing secret and activate subscription.
- **Alternative Paths:** Partner may trigger `/ping` (`WF-INT-18`) afterward to test production signature verification.
- **Failure Paths:** SSRF block, TLS error, or failed challenge keeps subscription `PENDING_VERIFY` or rejects with `422`.
- **Result:** Verified, privacy-minimized webhook subscription is active.
- **Audit Requirements:** Audit subscription creation and SSRF check outcomes in `MOD-19`.

### `WF-INT-18` — Signed Outbound Webhook Dispatch, Backoff & Auto-Pause
- **Trigger:** Subscribed domain event is published and matched to an active `WebhookSubscription`.
- **Actor / Component:** Webhook Delivery Worker
- **Preconditions:** `WebhookSubscription` is `ACTIVE`.
- **Main Steps:** 1. Apply `field_projection_json` to strip unapproved attributes. 2. Compute HMAC-SHA256 over `<timestamp>.<raw_body>` (dual-signed if rotating). 3. Re-validate resolved IP against SSRF rules and POST with `5000 ms` timeout. 4. Record `WebhookDeliveryAttempt` (`DELIVERED`).
- **Alternative Paths:** On `5xx`/`429`/timeout, schedule exponential backoff with jitter (`1m..24h`).
- **Failure Paths:** After `20` consecutive failures or `72h` outage, move failed items to DLQ, set subscription `AUTO_PAUSED`, and notify partner via `MOD-13`.
- **Result:** Reliable, tamper-evident outbound event delivery without blocking internal services.
- **Audit Requirements:** Log every delivery attempt status/latency; audit auto-pause state changes.

### `WF-INT-19` — Declarative Data Transformation & Safe Parsing Pipeline
- **Trigger:** Inbound legacy file or external payload enters a multi-stage transformation pipeline.
- **Actor / Component:** Transformation Pipeline Engine
- **Preconditions:** Active `DataMappingSpec` and `SchemaDefinition` exist.
- **Main Steps:** 1. Ingest and verify UTF-8 encoding and SHA-256 checksum. 2. Parse safely (XXE disabled for XML; strict RFC 4180 for CSV). 3. Validate source schema, apply field mappings and `ReferenceCodeMapping` cross-walks. 4. Apply `MOD-19` PII redaction rules. 5. Deduplicate and dispatch canonical payloads to owning module.
- **Alternative Paths:** Dry-run mode executes steps 1–4 without dispatching to owning module.
- **Failure Paths:** Malformed rows or unmapped codes quarantine into `TransformationErrorRecord` without aborting valid chunks.
- **Result:** Clean canonical data arrives at owning module with exact row-level accounting.
- **Audit Requirements:** Persist `IntegrationJob` counts, checksums, and error summary.

### `WF-INT-20` — Circuit Breaker Tripping, Fast-Fail & Half-Open Recovery
- **Trigger:** An external provider or isolated service experiences elevated failures or timeouts.
- **Actor / Component:** Connector Runtime & Circuit Breaker Engine
- **Preconditions:** `CircuitBreakerPolicy` is bound to target dependency.
- **Main Steps:** 1. Monitor rolling window error/timeout rate. 2. When threshold breaches above `min_calls_in_window`, transition `CLOSED -> OPEN` and emit `HIGH` alert. 3. Fast-fail calls with `503` (or approved stale fallback for non-critical reads). 4. After `open_state_duration_sec`, transition to `HALF_OPEN` and send bounded probe requests. 5. Close circuit if probes succeed, or re-open on failure.
- **Alternative Paths:** SRE may force-open a circuit manually during planned vendor outages (`FR-INT-044`).
- **Failure Paths:** Persistent probe failures keep circuit open and escalate incident severity.
- **Result:** MSU DI core platform remains responsive despite external provider outages.
- **Audit Requirements:** Log every circuit state transition with timestamp and error-rate snapshot.

### `WF-INT-21` — Peak-Window Traffic Shaping & Priority Load Shedding
- **Trigger:** Concurrent traffic spikes sharply during MSU Baroda exam result publication or admission deadlines.
- **Actor / Component:** API Gateway Runtime & Platform SRE
- **Preconditions:** Priority classes (`CRITICAL_ACADEMIC`, `STANDARD`, `BULK_ANALYTICS`) are configured.
- **Main Steps:** 1. Detect worker saturation or queue depth approaching threshold. 2. Throttle `BULK_ANALYTICS` and non-urgent batch sync jobs first (`503` + `Retry-After`). 3. Preserve reserved capacity for student exam/admission routes. 4. Auto-relax shedding once saturation normalizes.
- **Alternative Paths:** SRE may apply a time-bound quota override (`<= 14d`) for critical partner feeds if needed.
- **Failure Paths:** If even `CRITICAL_ACADEMIC` exceeds hardware capacity, enforce fair per-user rate limits rather than crashing workers.
- **Result:** High-priority student and exam workflows stay available during campus-wide traffic surges.
- **Audit Requirements:** Record shedding duration, shed request counts, and peak latency metrics.

### `WF-INT-22` — Scheduled Cross-System Reconciliation & Drift Handling
- **Trigger:** Daily reconciliation schedule or operator triggers comparison between MSU DI and external system.
- **Actor / Component:** Reconciliation Engine, `MOD-05`/`MOD-04` & Operator
- **Preconditions:** External settlement or sync summary is available.
- **Main Steps:** 1. Fetch authoritative count/checksum summary from owning module and external connector. 2. Compare totals and individual reference IDs. 3. Generate `ReconciliationReport` (`MATCHED` or `DRIFT_DETECTED`). 4. If drift is detected, emit alert and route to owning module operator for manual resolution.
- **Alternative Paths:** Never auto-mutates financial or academic records without owning-module approval.
- **Failure Paths:** Missing external summary retries on schedule and raises `WARN` alert.
- **Result:** Silent synchronization drift is detected within 24 hours.
- **Audit Requirements:** Preserve immutable `ReconciliationReport` and reviewer sign-off in audit log.

### `WF-INT-23` — Emergency Security Kill Switch & MOD-19 Policy Sync
- **Trigger:** `MOD-19` detects an active breach, credential leak, or anomalous scraping against an integration.
- **Actor / Component:** Security Admin (`MOD-19`) & API Gateway
- **Preconditions:** Active `MOD-19` security policy sync channel.
- **Main Steps:** 1. Security Admin activates kill switch on affected client, route, or connector via MFA. 2. `MOD-20` propagates `SUSPENDED` state and IP/token blocklist to all gateway instances within `<= 5s`. 3. In-flight outbound dispatches halt; inbound calls return `403`/`503`. 4. Link action to `IntegrationIncident` and `MOD-19` security case.
- **Alternative Paths:** Targeted revocation of a single compromised credential avoids disrupting unrelated partners.
- **Failure Paths:** If secondary gateway node fails sync heartbeat, node fails closed on sensitive routes.
- **Result:** Rapid containment of integration-layer security threats.
- **Audit Requirements:** High-priority immutable audit entry in `MOD-19` with incident ID and actor.

### `WF-INT-24` — Configuration Snapshot, Dry-Run Validation & Atomic Rollback
- **Trigger:** Admin prepares a gateway route or mapping update, or needs to revert a faulty change.
- **Actor / Component:** Integration Admin
- **Preconditions:** Historical `ConfigSnapshot` records exist.
- **Main Steps:** 1. Run `/validate` dry-run against candidate configuration. 2. On apply, persist new checksummed `ConfigSnapshot` (`config_version + 1`). 3. If post-deploy telemetry shows regressions, invoke `/config/rollback` to restore a prior verified snapshot atomically.
- **Alternative Paths:** Automated canary checks may trigger rollback recommendation alerts.
- **Failure Paths:** Checksum mismatch on target snapshot aborts rollback safely.
- **Result:** Zero-fear configuration changes with deterministic recovery.
- **Audit Requirements:** Audit both configuration apply and rollback events with version diffs.

### `WF-INT-25` — Outbound Metered Provider Quota & Cost Guardrail Enforcement
- **Trigger:** Outbound calls to a metered external provider (e.g., SMS or LLM API) approach daily cap.
- **Actor / Component:** Connector Runtime & Integration Admin
- **Preconditions:** `OutboundBudgetPolicy` is active on connector.
- **Main Steps:** 1. Increment atomic outbound call counter per dispatch. 2. Emit `WARN` alert at `75%` and `HIGH` alert at `90%`. 3. At `100%`, throttle non-critical outbound calls (`429 Outbound Quota Exceeded`) while optionally preserving emergency/OTP priority lane if configured.
- **Alternative Paths:** Admin may grant a time-bound budget override with finance/governance reference.
- **Failure Paths:** Counter store outage falls back to conservative local per-worker cap.
- **Result:** Runaway loops cannot incur unbounded external provider charges.
- **Audit Requirements:** Log threshold breaches, throttled counts, and any manual override.

### `WF-INT-26` — Real-Time SSE Status Stream Connection & Resume
- **Trigger:** Authorized frontend or internal client opens `/api/v1/integration/events/stream` for live job/notification updates.
- **Actor / Component:** Authenticated Client & SSE Stream Service
- **Preconditions:** Client holds valid bearer token and topic read scope.
- **Main Steps:** 1. Validate token, topic scopes, and per-user concurrent stream cap (`<= 3`). 2. If `Last-Event-ID` is supplied, replay missed events within buffer window. 3. Stream JSON events with periodic keep-alive comments. 4. Close stream cleanly on token expiry or client disconnect.
- **Alternative Paths:** If `Last-Event-ID` is older than buffer retention, emit `resync_required` control event instructing client to perform standard REST refresh.
- **Failure Paths:** Exceeding concurrent connection cap returns `429 Too Many Requests`.
- **Result:** Lightweight, standards-based real-time updates without WebSocket complexity.
- **Audit Requirements:** Log stream open/close metadata and auth denials.

### `WF-INT-27` — Scheduled Maintenance Window & Graceful Drain Execution
- **Trigger:** Approved maintenance window begins for an external connector or gateway deployment.
- **Actor / Component:** Integration Admin & Orchestrator
- **Preconditions:** `MaintenanceWindow` is `SCHEDULED`.
- **Main Steps:** 1. Notify subscribed modules/partners via `MOD-13` ahead of window. 2. At `starts_at`, flip readiness probe to `NOT_READY` (for node deploy) or pause target connector dispatch. 3. Drain in-flight requests/chunks up to `drain_timeout_sec`. 4. Queue incoming async events safely until `ends_at`, then resume.
- **Alternative Paths:** Admin may end window early once verification passes.
- **Failure Paths:** In-flight chunk failing to finish within drain timeout checkpoints cleanly for idempotent restart.
- **Result:** Planned upgrades complete with zero lost events or corrupted batches.
- **Audit Requirements:** Audit maintenance start, drain completion, and resumption.

### `WF-INT-28` — Partner Integration Offboarding & Clean Decommissioning
- **Trigger:** External partner relationship ends or legacy system is retired.
- **Actor / Component:** Integration Admin & Institutional Authority (`MOD-17`)
- **Preconditions:** Approved offboarding request exists.
- **Main Steps:** 1. Check `InternalServiceContract` and active job dependencies. 2. Revoke all `ClientCredential` records immediately (`<= 5s`). 3. Cancel pending webhook retries and transition `WebhookSubscription` and `ExternalConnector` to `RETIRED`. 4. Archive metadata and emit decommissioning summary.
- **Alternative Paths:** If internal modules still reference the retiring connector, block offboarding until migration completes.
- **Failure Paths:** Partial failure during revocation retries atomically and alerts Security Admin (`MOD-19`).
- **Result:** Zero orphaned credentials, dangling webhooks, or shadow external connections.
- **Audit Requirements:** Emit signed decommissioning audit record to `MOD-19` and `MOD-17`.

## 29. Error Handling, Failure Modes & Recovery Matrix

| Failure Scenario | HTTP / Internal Code | Automated System Behavior | Operator / Recovery Action |
| :--- | :--- | :--- | :--- |
| **Invalid / Expired JWT or API Key** | `401 Unauthorized` (RFC 9457) | Reject at gateway edge; log denial to `MOD-19`. | Client refreshes token or rotates expired credential. |
| **Insufficient Scope / SoD Breach** | `403 Forbidden` (RFC 9457) | Reject at gateway/control plane; emit security event. | Request scoped authorization or independent approver. |
| **Rate Limit or Quota Exhausted** | `429 Too Many Requests` + `Retry-After` | Throttle caller cleanly; emit warning at `80%` quota. | Caller backs off; admin may grant temporary `<= 14d` override. |
| **Payload Oversized / Bad Schema** | `413` / `415` / `422` (RFC 9457) | Terminate early; return exact JSON-path validation errors. | Caller fixes payload format or switches to claim-check URL. |
| **Idempotency Payload Mismatch** | `409 Conflict` | Reject without executing mutation; preserve original record. | Client mints a new `Idempotency-Key` for distinct request. |
| **Upstream Timeout / Circuit Open** | `504` / `503` (`dependency_circuit_open`) | Cancel hung call, trip breaker if threshold breached, serve approved stale fallback if read-only non-critical. | Wait for `HALF_OPEN` recovery or investigate external provider. |
| **Rate-Limit Store (Redis) Outage** | `503` (sensitive) / Local Limit (public) | Fail closed on auth/finance/admin; switch public reads to conservative local memory limits; fire `HIGH` alert. | Restore Redis store; verify automatic re-sync. |
| **Event Consumer Failure / Poison Pill** | `DLQ_CAPTURED` | Retry with backoff; isolate to encrypted `DeadLetterRecord`; fire alert. | Fix consumer bug; execute audited replay (`WF-INT-12`). |
| **Inbound Webhook Bad Signature** | `401 Unauthorized` | Drop payload; increment forgery counter; alert `MOD-19`. | Verify webhook secret alignment or block hostile source IP. |
| **Outbound Webhook SSRF Target** | `422` / `SSRF_BLOCKED` | Block socket connect; log `MOD-19` security alert. | Reject hostile URL; audit partner account. |
| **Reconciliation Drift Detected** | `DRIFT_DETECTED` | Persist `ReconciliationReport`; notify owning module; freeze auto-mutation. | Owning module operator reconciles discrepancies manually. |

## 30. Cross-Module Dependency Matrix (`MOD-01` to `MOD-20` + `SUB-AI-01`)

| Module | Module Name | Relationship to `MOD-20` | Primary Integration Pattern |
| :--- | :--- | :--- | :--- |
| `MOD-01` | Foundation Identity, Auth & Access Control | **Upstream Trust Provider** | JWT/JWKS validation, OIDC/SAML SSO connector, client principal scopes & `<= 5s` revocations. |
| `MOD-02` | Admission Management | **Gateway & External Consumer** | Public admission APIs, peak traffic shaping, document claim-check, fee & notification events. |
| `MOD-03` | Academic Management | **Core Canonical Provider** | Authoritative `student_id`/programme/course contracts and `academic.*` events. |
| `MOD-04` | Examination Management | **High-Criticality Consumer** | `CRITICAL_ACADEMIC` peak shaping, strict fail-closed auth, NAD/ABC academic export connector. |
| `MOD-05` | Fee & Financial Management | **High-Criticality Connector User** | Payment gateway ACL, idempotent checkout, signed settlement webhooks, daily reconciliation. |
| `MOD-06` | Attendance Management | **Event Producer/Consumer** | High-frequency classroom APIs, attendance eligibility events feeding `MOD-04`/`MOD-13`/`MOD-18`. |
| `MOD-07` | Faculty & Professor Portal | **Gateway & Orchestration Consumer** | Scoped faculty workspace APIs consuming `MOD-03`/`MOD-04`/`MOD-06`/`MOD-08`. |
| `MOD-08` | Department Management | **Core Org Provider** | Authoritative `academic_faculty_id` & `department_id` org contracts and workload allocation. |
| `MOD-09` | Scholarship & Student Welfare | **Domain Producer/Consumer** | Scholarship eligibility APIs, award approval events triggering `MOD-05` ledger disbursements. |
| `MOD-10` | Hostel & Campus Management | **Standard Domain Consumer** | Fee-payment event subscription (`MOD-05`), hostel/campus operations APIs, notification triggers. |
| `MOD-11` | Library Management | **Standard Domain Consumer** | Scoped `/api/v1/library/*` APIs, overdue fine events (`MOD-05`), read-only discovery feed. |
| `MOD-12` | Student Help Desk | **Horizontal Support Consumer** | Scoped `/api/v1/helpdesk/*` ticket/KB APIs, notification events (`MOD-13`), optional `SUB-AI-01` assist. |
| `MOD-13` | Notifications & Communication | **Async Channel Consumer** | Consumes `MOD-20` domain/alert events; uses Email/SMS/Push ACL connectors with failover. |
| `MOD-14` | Events & Opportunities | **Domain & Discovery Provider** | Scoped `/api/v1/events/*` & `/api/v1/events/opportunities/*` APIs, partner webhooks, `SUB-AI-01` feed. |
| `MOD-15` | Research & Innovation | **Domain & Discovery Provider** | Scoped `/api/v1/research/*` APIs, external scholarly connector contract, claim-check PDFs. |
| `MOD-16` | Alumni & Placement | **Partner Gateway Consumer** | Scoped `/api/v1/alumni/*` & `/api/v1/placements/*` APIs, partner quotas, consent-gated webhooks. |
| `MOD-17` | Governance & Institutional Administration | **Governance Approver** | Dual-control approval for live external connectors, offboarding sign-off, audit inventory consumer. |
| `MOD-18` | Analytics & Institutional Intelligence | **Read-Only Telemetry Consumer** | Consumes anonymized `MOD-20` golden-signal rollups and cross-module domain events. |
| `MOD-19` | Security, Privacy & Audit Management | **Security & Audit Authority** | Receives all `MOD-20` immutable audit events; pushes IP/token blocklists, kill switches, and consent checks. |
| `MOD-20` | Integration, Interoperability & API Gateway | **Platform Interoperability Plane** | Owns gateway routing, contracts, schemas, event bus/DLQ, external ACL connectors, webhooks, and telemetry. |
| `SUB-AI-01` | Supporting AI/RAG University Assistant (`ai_rag_service`) | **Isolated Read-Only Consumer** | Mediated strictly via `/api/v1/ai/*` with read-only scopes, `MOD-19` PII scrubbing, and outbound token caps. |

## 31. Authoritative Data Ownership Matrix (`MOD-01` to `MOD-20` + `SUB-AI-01`)

| Module | Logical DB Schema | Authoritative Entities Owned | Strict Non-Duplication Rule for `MOD-20` |
| :--- | :--- | :--- | :--- |
| `MOD-01` | `iam` | `UserAccount`, `Role`, `Permission`, `RefreshTokenSession`, `MfaFactor`, `SigningKeyMetadata` | `MOD-20` stores only client registrations and cached JWKS public keys—never user passwords or sessions. |
| `MOD-02` | `admissions` | Applicants, Applications, Merit Lists, Seat Allotments | `MOD-20` relays events/files only; never stores applicant master records. |
| `MOD-03` | `academic` | Students, Enrollments, Programmes, Courses, Syllabi, Academic Terms | `MOD-20` never persists copies of student PII tables; references canonical `student_id` UUIDs only. |
| `MOD-04` | `exam` | Examinations, Schedules, Marks, Grades, Results, Transcripts | `MOD-20` enforces fail-closed security and consent-gated NAD/ABC transformation only. |
| `MOD-05` | `finance` | Fee Structures, Invoices, Receipts, `ledger_entries` (append-only) | `MOD-20` never stores financial ledgers or raw card data; reconciles checksums only. |
| `MOD-06` | `attendance` | Class Sessions, Attendance Logs, Eligibility Thresholds | `MOD-20` routes APIs and relays events only. |
| `MOD-07` | `faculty` | Faculty Member Profiles, Teaching Workspace, Academic Advisories | `MOD-20` propagates `employee_id` claims only. |
| `MOD-08` | `org` | Academic Faculties, Departments, Teaching Workload Allocations | `MOD-20` propagates `academic_faculty_id`/`department_id` claims only. |
| `MOD-09` | `welfare` | Scholarship Schemes, Applications, Welfare Grants, Awards | `MOD-20` relays award events to `MOD-05` for financial posting only. |
| `MOD-10` | `campus` | Hostels, Rooms, Allocations, Mess & Campus Facility Operations | `MOD-20` routes APIs and events only. |
| `MOD-11` | `library` | Catalog Items, Memberships, Circulation Loans, Fines | `MOD-20` routes APIs and events only. |
| `MOD-12` | `helpdesk` | Support Tickets, SLAs, Knowledge Base, Service Catalogue | `MOD-20` routes APIs and events only. |
| `MOD-13` | `notifications` | Templates, User Preferences, Delivery Campaigns, Announcements | `MOD-20` provides underlying Email/SMS/Push ACL connectors and event transport. |
| `MOD-14` | `events` | Campus Events, Registrations, `CampusOpportunity` Listings | `MOD-20` routes APIs and partner webhooks only. |
| `MOD-15` | `research` | Grants, Projects, Publications, Patents/IP, Datasets | `MOD-20` routes APIs and external scholarly connectors only. |
| `MOD-16` | `alumni_placement` | Alumni Profiles, Mentorships, Employers, `PlacementOpportunity` Drives | `MOD-20` mediates partner credentials and consent-gated webhooks only. |
| `MOD-17` | `governance` | Policies, Committees, Delegations, Resolutions | `MOD-20` consumes approval references only. |
| `MOD-18` | `analytics` | KPI Definitions, Aggregated Marts, Institutional Reports | `MOD-20` exports anonymized health rollups; never runs BI queries on operational schemas. |
| `MOD-19` | `security`, `audit` | Security Policies, Consent Records, Master Hash-Chained Audit Log, Incidents | `MOD-20` emits audit events to `MOD-19` and consumes policy/consent checks; never replaces `MOD-19` audit store. |
| `MOD-20` | `integration` | Routes, Contracts, Schemas, Clients, Outbox/DLQ, Connectors, Webhooks, Mappings, Metrics | Exclusively owned by `MOD-20`; other modules interact via `/api/v1/integration/*` or internal SDK. |
| `SUB-AI-01` | `ai_rag` | Index Metadata, Citation Logs, Guardrail Events (Zero Master PII) | Mediated strictly via `MOD-20` `/api/v1/ai/*` read-only contracts. |

## 32. API Ownership Matrix (`/api/v1/*` — Harmonized Zero-Collision Registry)

| URI Namespace Prefix | Authoritative Owning Module | Exposure Tier | Special Gateway Policy |
| :--- | :--- | :--- | :--- |
| `/api/v1/auth/*`, `/api/v1/iam/*` | `MOD-01` | External + Internal | Strict brute-force rate limit, fail-closed, zero compression on token endpoints. |
| `/api/v1/admissions/*` | `MOD-02` | Public + Authenticated | Peak traffic shaping (`CRITICAL_ACADEMIC`), claim-check uploads. |
| `/api/v1/academic/*` | `MOD-03` | Public Metadata + Authenticated | Cacheable catalog reads, faculty-scope propagation, UTF-8 multilingual support. |
| `/api/v1/exam/*` | `MOD-04` | Authenticated + High Trust | `CRITICAL_ACADEMIC` priority, strict fail-closed, zero stale fallback. |
| `/api/v1/finance/*` | `MOD-05` | Authenticated + High Trust | Mandatory `Idempotency-Key`, strict fail-closed, PCI-free boundaries. |
| `/api/v1/attendance/*` | `MOD-06` | Authenticated | High-frequency burst allowance during class start windows. |
| `/api/v1/faculty/*` | `MOD-07` | Authenticated + Staff | Faculty-scoped RBAC/ABAC. |
| `/api/v1/org/*`, `/api/v1/departments/*` | `MOD-08` | Internal + Staff | Organizational hierarchy & workload governance. |
| `/api/v1/scholarships/*`, `/api/v1/welfare/*` | `MOD-09` | Authenticated | Eligibility checks & welfare workflows; disbursement delegates to `MOD-05`. |
| `/api/v1/campus/*`, `/api/v1/campuses/*` | `MOD-10` | Authenticated | Standard tier. |
| `/api/v1/library/*` (incl. `/library/catalogue/*`) | `MOD-11` | Authenticated | Cacheable catalog reads (`COR-03` scoped). |
| `/api/v1/helpdesk/*` (incl. `/knowledge-base/*`, `/service-catalogue/*`, `/handoffs/*`) | `MOD-12` | Authenticated | Standard tier (`COR-03` scoped). |
| `/api/v1/notifications/*` (incl. `/announcements/*`, `/channels/*`, `/events/*`, `/templates/*`) | `MOD-13` | Authenticated + Internal | Async dispatch, SSE badge stream (`COR-03` scoped). |
| `/api/v1/events/*` (incl. `/events/opportunities/*`, `/events/organizers/*`) | `MOD-14` | Public + Authenticated | Standard tier + partner webhook events (`COR-03` collision resolved). |
| `/api/v1/research/*` (incl. `/datasets/*`, `/ip/*`, `/innovation/*`, `/collaborations/*`) | `MOD-15` | Authenticated | Claim-check PDFs, external scholarly connector mediation (`COR-03` scoped). |
| `/api/v1/alumni/*`, `/api/v1/placements/*` (incl. `/placements/opportunities/*`, `/applications/*`, `/eligibility/*`, `/employers/*`) | `MOD-16` | Authenticated + Partner | Partner client quotas, consent-gated external feeds (`COR-03` collision resolved). |
| `/api/v1/governance/*` | `MOD-17` | Internal + Leadership | MFA-enforced approvals, immutable audit emission. |
| `/api/v1/analytics/*` | `MOD-18` | Internal + Leadership | `BULK_ANALYTICS` sheddable priority during exam peaks. |
| `/api/v1/security/*`, `/api/v1/audit/*` | `MOD-19` | Security / Privileged | Strict MFA, IP allowlist, fail-closed, zero public exposure. |
| `/api/v1/integration/*` | `MOD-20` | Admin / Partner / Internal | SoD approval gates, SSRF protection, kill-switch enforcement. |
| `/api/v1/ai/*` | `SUB-AI-01` (mediated by `MOD-20`) | Authenticated | Strict rate limit, PII scrubbing, read-only downstream scopes, outbound token budget cap. |

## 33. Event Producer-Consumer Matrix

| Event Namespace / Example Event | Authoritative Producer | Subscribed Consumers | Delivery & Privacy Rules |
| :--- | :--- | :--- | :--- |
| `iam.user.role_changed`, `iam.token.revoked` | `MOD-01` | `MOD-19`, `MOD-20` (Gateway cache) | High priority (`<= 5s`), zero credentials in payload. |
| `admission.enrollment.approved` | `MOD-02` | `MOD-03`, `MOD-05`, `MOD-13`, `MOD-18` | Transactional outbox, canonical `applicant_id`. |
| `academic.course.published`, `academic.student.enrolled` | `MOD-03` | `MOD-04`, `MOD-06`, `MOD-07`, `MOD-10`, `MOD-11`, `MOD-18`, `SUB-AI-01` | Ordered per `student_id`, minimal PII. |
| `exam.result.published`, `exam.graduation.confirmed` | `MOD-04` | `MOD-01`, `MOD-03`, `MOD-13`, `MOD-16`, `MOD-18`, `MOD-20` (NAD/ABC) | High integrity, consent-gated for external NAD/ABC. |
| `finance.payment.settled`, `finance.disbursement.settled` | `MOD-05` (via `MOD-20` ACL) | `MOD-02`, `MOD-09`, `MOD-10`, `MOD-11`, `MOD-13`, `MOD-18`, `MOD-19` | Strict idempotency, zero PAN/CVV fields. |
| `attendance.eligibility.updated` | `MOD-06` | `MOD-04`, `MOD-07`, `MOD-13`, `MOD-18` | Threshold alert triggers; zero raw biometric payloads. |
| `welfare.scholarship.approved` | `MOD-09` | `MOD-05` (Disbursement), `MOD-13`, `MOD-18` | Triggers `MOD-05` ledger posting; no duplicate accounting. |
| `notification.delivery.failed` | `MOD-13` | `MOD-20` (Connector health), `MOD-18` | Sanitized bounce codes, zero message body PII. |
| `research.grant.awarded` | `MOD-15` | `MOD-05`, `MOD-17`, `MOD-18` | Internal governance classification. |
| `placement.offer.verified` | `MOD-16` | `MOD-13`, `MOD-18`, Partner Webhooks | Privacy field projection applied for external webhooks. |
| `governance.policy.enacted` | `MOD-17` | `MOD-13`, `MOD-19`, `MOD-20`, `SUB-AI-01` (Published only) | Immutable audit correlation required. |
| `security.killswitch.activated` | `MOD-19` | `MOD-20` (Gateway & Connectors), `MOD-13` | Highest priority (`<= 5s`), MFA-signed directive. |
| `integration.circuit.opened`, `integration.dlq.alert` | `MOD-20` | `MOD-13` (SRE alerts), `MOD-18`, `MOD-19` | Operational telemetry, zero payload secrets. |

## 34. Responsibility & RACI Matrix (Integration Governance)

| Governance Activity | Platform API Architect | Integration Admin | Module Owner | Integration SRE | Security/Privacy (`MOD-19`) | Institutional Authority (`MOD-17`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| OpenAPI `3.1.1` Contract Authoring | C | I | **R** | I | I | I |
| Breaking-Change & Ownership Approval | **A / R** | C | C | I | I | I |
| Gateway Route & Rate-Limit Config | C | **R** | C | C | I | I |
| Live External Connector Authorization | C | R | C | I | **R** (Review) | **A** (Written Sign-off) |
| Credential Rotation & Offboarding | I | **R** | I | I | **A** (Oversight) | C |
| Emergency Kill-Switch Execution | I | R | I | R | **A / R** | I |
| DLQ Inspection & Audited Replay | I | C | C | **R** | **A** (Audit) | I |
| Reconciliation Drift Resolution | I | I | **A / R** | C | I | I |

## 35. Security & Privacy Dependency Matrix (`MOD-20` <-> `MOD-19`)

| Control Domain | `MOD-20` Enforcement Responsibility | `MOD-19` Governance Authority |
| :--- | :--- | :--- |
| **Authentication & Revocation** | Enforces JWT/API key validation and `<= 5s` revocation cache sync. | Owns security policy, threat detection, and emergency revocation triggers. |
| **Secrets & Signing Keys** | Stores opaque `secret_ref` URIs only; loads keys into memory with TTL. | Governs secret vault standards, rotation intervals, and key compromise response. |
| **Personal Data & Consent** | Applies field projections, log scrubbing, and calls consent check before external transfer. | Owns `PrivacyPurpose`, `PrivacyConsentReference`, DSAR workflows, and DPDP Act 2023 compliance. |
| **Audit Logging** | Emits structured control-plane and denial `AuditEvent`s via transactional outbox. | Owns append-only, hash-chained `audit` schema (`AuditIntegrityRecord`). |
| **Incident Management** | Tracks operational outages (`IntegrationIncident`), circuit breakers, and DLQ replays. | Owns formal cybersecurity incident cases, forensic evidence, and CERT-In reporting. |

## 36. Testing, Verification & Quality Assurance Strategy

| Test Layer | Scope & Objectives | Synthetic / Offline Requirement | Pass Criterion |
| :--- | :--- | :--- | :--- |
| **Unit Tests** | Route matching, RFC 9457 formatting, HMAC signing/verification, SSRF IP classifier, schema/mapping engines, circuit-breaker state machine. | 100% offline in Python `unittest`/`pytest` (Termux compatible). | `100%` pass rate; `>= 90%` branch coverage on security/resilience paths. |
| **Contract & Schema Tests** | OpenAPI `3.1.1` linting, JSON Schema `2020-12` validation, breaking-change diff detection, `{data, meta}` pagination checks. | Synthetic fixtures; zero external calls. | `0` schema drift or breaking-change violations. |
| **Security & Negative Tests** | Expired/tampered JWTs, spoofed internal headers, SSRF private/metadata IP redirects, XXE payloads, CSV formula injection, SoD self-approval, replay attacks (`> 300s`). | 100% synthetic local harness. | `100%` of negative attack simulations fail closed and emit `MOD-19` events. |
| **Resilience & Chaos Tests** | Simulated upstream `503`/timeouts, Redis outage fallback, broker outage during outbox commit, poison-message DLQ isolation, retry-budget cap. | Deterministic `SyntheticMockAdapter` fault modes. | Zero lost outbox events; circuit opens and recovers cleanly; retry volume `<= 1.2x`. |
| **Peak & Performance Tests** | Simulated exam/admission bursts verifying `CRITICAL_ACADEMIC` SLO preservation while `BULK_ANALYTICS` sheds gracefully. | Local/staging synthetic load generator. | Gateway overhead `<= 15 ms` (`p95`); zero worker crashes. |

## 37. Phased Implementation & Rollout Roadmap

| Phase | Scope & Deliverables | Infrastructure Profile | Exit Gate |
| :--- | :--- | :--- | :--- |
| **Phase 1 — Foundation & Synthetic Core** | Embedded FastAPI gateway middleware, OpenAPI `3.1.1` registry, `ModuleOwnershipRegistry`, RFC 9457 errors, W3C tracing, SQLite/PostgreSQL transactional outbox, `SyntheticMockAdapter` suite. | Single-node Python `3.11+` + SQLite/PostgreSQL (Termux & local dev). | All unit, contract, security, and offline Termux tests pass. |
| **Phase 2 — Operational Resilience & Partner Webhooks** | Redis-backed distributed rate limiting & quotas, circuit breakers, bulkheads, outbound HMAC webhooks with SSRF guard, declarative `DataMappingSpec` batch pipeline, SSE streams, `MOD-18`/`MOD-19` telemetry & audit sync. | Modular Monolith + PostgreSQL + Redis + NGINX/Traefik (Docker staging). | Chaos/resilience, reconciliation, and `<= 5s` kill-switch drills pass. |
| **Phase 3 — Authorized Live Institutional Integrations** | Formal institutional approval (`MOD-17`/`MOD-19`) to activate live SSO (OIDC/SAML), Payment Gateway (`MOD-09`), Email/SMS (`MOD-13`), and National Academic connectors (NAD/ABC/DigiLocker). | High-availability production + optional Apache APISIX / dedicated message broker if scale demands. | Signed institutional authorization, independent security assessment, and live reconciliation sign-off. |

## 38. Requirements Traceability Matrix (Summary)

| Objective ID | Governing Requirements (`FR-INT-*`) | Supporting Entities | Supporting Workflows | Verification Target |
| :--- | :--- | :--- | :--- | :--- |
| `OBJ-INT-01` (Gateway & Security Edge) | `FR-INT-001`–`015`, `FR-INT-063`–`070`, `FR-INT-098`–`099` | `GatewayRoute`, `IntegrationClient`, `ClientCredential`, `RateLimitPolicy`, `QuotaAllocation`, `IdempotencyRecord` | `WF-INT-01`, `WF-INT-05`–`07`, `WF-INT-21`, `WF-INT-23` | `NFR-INT-01`, `NFR-INT-05`, `NFR-INT-07` |
| `OBJ-INT-02` (Contracts & Modular Monolith) | `FR-INT-016`–`028`, `FR-INT-078`–`088`, `FR-INT-089`–`090`, `FR-INT-100` | `ApiContract`, `ApiContractVersion`, `SchemaDefinition`, `InternalServiceContract`, `ModuleOwnershipRegistry`, `ConfigSnapshot` | `WF-INT-02`–`04`, `WF-INT-08`, `WF-INT-24` | `NFR-INT-06`, `NFR-INT-11`, `NFR-INT-12` |
| `OBJ-INT-03` (External ACL & Data Exchange) | `FR-INT-037`–`057`, `FR-INT-091`–`097` | `ExternalConnector`, `ConnectorApprovalRecord`, `WebhookSubscription`, `DataMappingSpec`, `ReferenceCodeMapping`, `IntegrationJob`, `ReconciliationReport`, `OutboundBudgetPolicy` | `WF-INT-13`–`19`, `WF-INT-22`, `WF-INT-25`, `WF-INT-28` | `NFR-INT-07`, `NFR-INT-08` |
| `OBJ-INT-04` (Events, Resilience & Observability) | `FR-INT-029`–`036`, `FR-INT-058`–`062`, `FR-INT-071`–`077` | `EventTypeDefinition`, `EventSubscription`, `OutboxEventRecord`, `DeadLetterRecord`, `RetryPolicy`, `CircuitBreakerPolicy`, `IntegrationHealthMetric`, `IntegrationIncident` | `WF-INT-09`–`12`, `WF-INT-20`, `WF-INT-26`, `WF-INT-27` | `NFR-INT-02`, `NFR-INT-04`, `NFR-INT-09` |

## 39. Official Standards, References & Verification Sources

All external technical standards cited in this specification were verified against official primary sources:

1. **OpenAPI Initiative — OpenAPI Specification v3.1.1 (24 October 2024):** [OpenAPI 3.1.1 Specification](https://spec.openapis.org/oas/v3.1.1.html)
2. **JSON Schema — Draft 2020-12 Core & Validation (16 June 2022):** [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12)
3. **IETF RFC 9110 (STD 97) — HTTP Semantics (June 2022):** [IETF RFC 9110](https://datatracker.ietf.org/doc/rfc9110/history/)
4. **IETF RFC 9457 — Problem Details for HTTP APIs (July 2023):** [IETF RFC 9457](https://datatracker.ietf.org/doc/rfc9457/)
5. **W3C Recommendation — Trace Context Level 1 (23 November 2021) & Working Draft Level 2 (28 March 2024):** [W3C Trace Context](https://www.w3.org/TR/trace-context/) and [W3C Trace Context Level 2](https://www.w3.org/TR/trace-context-2/)
6. **OWASP — API Security Top 10:2023:** [OWASP API Security Top 10:2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
7. **OWASP — Application Security Verification Standard (ASVS) v5.0.0 (30 May 2025):** [OWASP ASVS](https://asvs.owasp.org/)
8. **NIST — Cybersecurity Framework (CSF) 2.0 (NIST CSWP 29, 26 February 2024):** [NIST CSF 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf)
9. **Ministry of Electronics and Information Technology (MeitY), Government of India — Digital Personal Data Protection (DPDP) Act, 2023:** [DPDP Act 2023 PDF](https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf)
10. **MSU DI Project Repository (`E4`):** [MSU DI GitHub Repository](https://github.com/dhundhwana-arch/MSUDI)

## 40. Assumptions (`ASM-INT-01` to `ASM-INT-06`)

| Assumption ID | Statement | Impact if Changed |
| :--- | :--- | :--- |
| `ASM-INT-01` | `MOD-20` is definitively **Integration, Interoperability & API Gateway Management**, while the isolated `SUB-AI-01` (`ai_rag_service`) connects as a governed downstream consumer/service via `MOD-20` contracts (reconciling earlier references in `MOD-14`–`MOD-19` and `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`). | Requires updating cross-reference notes in future v1.1 maintenance pass of `MOD-14`–`MOD-19`. |
| `ASM-INT-02` | All development and prototype validation runs exclusively against `SYNTHETIC_ONLY` mock adapters until formal written institutional authorization is obtained. | Live connector tests remain blocked until Phase 3 authorization. |
| `ASM-INT-03` | `MOD-01` provides standards-compliant JWT/JWKS signing keys and revocation events for gateway token validation. | Gateway falls back to opaque token introspection if asymmetric JWTs are unavailable. |
| `ASM-INT-04` | `MOD-19` provides the authoritative secret vault reference standard, consent verification API, and immutable master audit store. | `MOD-20` queues audit events in local outbox during transient `MOD-19` unavailability. |
| `ASM-INT-05` | Phase 1 operates as a Modular Monolith (`ADR-001`) on PostgreSQL/SQLite without requiring Kafka or Kubernetes. | Distributed broker/gateway components are introduced only in Phase 2/3 when measured load justifies them. |
| `ASM-INT-06` | All UI/developer-portal visual designs remain deferred to a separate UX/frontend phase; `MOD-20` provides machine-readable catalog APIs only. | Frontend portal consumes `/api/v1/integration/*` catalog endpoints without changing backend contracts. |

## 41. Risks and Mitigations (`RSK-INT-01` to `RSK-INT-08`)

| Risk ID | Risk Description | Likelihood / Impact | Concrete Mitigation in `MOD-20` |
| :--- | :--- | :--- | :--- |
| `RSK-INT-01` | Accidental connection to a live university or government endpoint during prototype testing. | Low / Critical | Default `SYNTHETIC_ONLY` gate, egress allowlist, and offline mock test enforcement (`FR-INT-037`, `FR-INT-039`, `FR-INT-063`). |
| `RSK-INT-02` | SSRF attack via malicious partner webhook URL targeting internal cloud metadata or campus intranet. | Medium / High | Connect-time DNS resolution IP check blocking all private/loopback/link-local CIDRs and disabling unsafe redirects (`FR-INT-046`, `FR-INT-063`). |
| `RSK-INT-03` | Cascading outage during MSU Baroda exam result or admission peak caused by slow external SMS/payment vendor. | High / High | Per-dependency circuit breakers, bulkheads, retry budgets, and `CRITICAL_ACADEMIC` priority traffic shaping (`FR-INT-013`, `FR-INT-059`–`062`). |
| `RSK-INT-04` | Silent cross-schema SQL coupling eroding Modular Monolith boundaries over time. | Medium / High | `ModuleOwnershipRegistry`, `InternalServiceContract`, and automated CI boundary checks (`FR-INT-024`, `FR-INT-087`). |
| `RSK-INT-05` | Unauthorized personal data leakage through verbose logs, DLQ dumps, or over-broad partner webhooks. | Medium / Critical | Automated log redaction, encrypted DLQ, privacy field projections, and `MOD-19` consent verification (`FR-INT-050`, `FR-INT-057`, `FR-INT-067`, `FR-INT-072`). |
| `RSK-INT-06` | Duplicate financial charges or duplicate batch imports caused by network retries. | Medium / High | Mandatory `Idempotency-Key` enforcement, transactional outbox, and consumer deduplication ledgers (`FR-INT-015`, `FR-INT-030`, `FR-INT-032`). |
| `RSK-INT-07` | Runaway loop exhausting metered external SMS or LLM provider budgets. | Medium / Medium | Atomic `OutboundBudgetPolicy` caps with `75%`/`90%` alerts and `100%` protective throttling (`FR-INT-094`). |
| `RSK-INT-08` | Premature microservices or heavy infrastructure sprawl stalling single-developer Termux progress. | High / Medium | Strict `ADR-001` Modular Monolith baseline with zero-external-broker Phase 1 local compatibility (`FR-INT-100`). |

## 42. Open Questions & Future Decisions (`ORQ-INT-001` to `ORQ-INT-006`)

| Question ID | Open Question / Decision Point | Owner | Target Resolution Phase |
| :--- | :--- | :--- | :--- |
| `ORQ-INT-001` | Should earlier cross-references to `MOD-20` (AI Services) in `MOD-14`–`MOD-19` and `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be harmonized in a dedicated v1.1 cross-spec editorial pass? | Project Owner | Post-Series v1.1 Cleanup |
| `ORQ-INT-002` | Which Phase 3 production API Gateway (NGINX + FastAPI, Traefik, or Apache APISIX) best fits institutional hosting infrastructure once deployment hardware is confirmed? | Platform Architect | Phase 2 -> Phase 3 Transition |
| `ORQ-INT-003` | Which specific Indian payment aggregator and DLT-registered SMS provider will be authorized by the university for Phase 3 live pilots? | Institutional Authority (`MOD-17`) | Phase 3 Procurement |
| `ORQ-INT-004` | What exact API version and onboarding timeline apply for live NAD / Academic Bank of Credits (ABC) / DigiLocker institutional credentials? | Institutional Authority & `MOD-04` | Phase 3 Regulatory Onboarding |
| `ORQ-INT-005` | Will MSU Baroda require mTLS client certificates for all external placement/alumni partner integrations or only for banking and government connectors? | Security Admin (`MOD-19`) | Phase 2 Security Review |
| `ORQ-INT-006` | What maximum retention window (e.g., `90` vs. `180` days) should apply to hot operational `WebhookDeliveryAttempt` and `ConnectorCallLog` records? | Privacy & Audit Lead (`MOD-19`) | Phase 2 Governance Sign-Off |

## 43. Glossary of Integration & Interoperability Terms

| Term | Definition |
| :--- | :--- |
| **ACL (Anti-Corruption Layer)** | A dedicated translation layer (`Protocol` + adapter) isolating internal domain models from external vendor schemas, quirks, and failures. |
| **Bulkhead** | A concurrency isolation pattern capping parallel calls per dependency so one slow external service cannot starve unrelated platform threads. |
| **Circuit Breaker** | A resilience state machine (`CLOSED`, `OPEN`, `HALF_OPEN`) that fast-fails calls to a failing dependency to prevent cascading outages. |
| **Claim-Check Pattern** | Exchanging opaque object references, checksums, and short-lived pre-signed URLs instead of embedding large binary files in JSON APIs or event queues. |
| **Dead-Letter Queue (DLQ)** | An isolated storage queue capturing events or webhooks that exhausted retries or failed non-retryable validation for inspection and audited replay. |
| **Idempotency Key** | A client-supplied unique token ensuring retried mutating HTTP requests execute at most once and return the original response. |
| **Modular Monolith (`ADR-001`)** | A single deployable application organized into strictly isolated domain modules communicating through explicit contracts rather than shared database tables. |
| **RFC 9457** | IETF standard defining `application/problem+json` structured error responses for HTTP APIs. |
| **SSRF (Server-Side Request Forgery)** | An attack tricking a server into making outbound HTTP requests to internal/private network or cloud metadata addresses. |
| **Transactional Outbox** | A pattern writing domain state changes and outbound event records in the same atomic database transaction to guarantee zero lost events. |
| **W3C Trace Context** | Standard HTTP headers (`traceparent`, `tracestate`) propagating distributed trace identifiers across services. |

## 44. 20-Module Series Completion Statement

With the completion of `MOD-20` (**Integration, Interoperability & API Gateway Management**), all **20 functional requirements specifications** (`MOD-01` through `MOD-20`) of the **MSU DI — MSU Digital Infrastructure** baseline series are fully specified. Together, `MOD-01`–`MOD-20` establish a cohesive, standards-aligned, zero-duplication enterprise blueprint spanning identity, admissions, academics, students, HR, attendance, LMS, examinations, finance, hostels, library, operations, notifications, events, research, alumni/placement, governance, analytics, security/privacy/audit, and integration/API gateway management—ready to transition from requirements engineering into architecture refinement and Phase 1 synthetic prototype implementation.

## 45. Document Revision History

| Version | Date | Author | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete, implementation-ready requirements specification for `MOD-20: Integration, Interoperability & API Gateway Management` (`MSU-DI-DEV-020`), completing the 20-module MSU DI requirements specification series. |
| `1.1.0` | `2027-01-01` | Divyesh Bambhaniya | Phase 02 Harmonization (`COR-01`, `COR-03`, `COR-04`): realigned `MOD-04`–`MOD-12` module identities, schemas, and API ownership matrices to repository ground truth; updated isolated AI/RAG references to `SUB-AI-01`. |
