# System Architecture — MSU DI

## 1. Architecture Principles

1. **Modular Monolith First:** Core university domains execute within a single deployable Python/FastAPI backend organized into strictly bounded domain modules, eliminating premature distributed-transaction overhead while preserving clear extraction seams.
2. **Explicit Service Boundaries:** Modules communicate via typed internal service interfaces or transactional outbox events — never by reaching directly into another module's private database tables.
3. **Zero Trust & Defense in Depth:** Every request crosses an authenticated API boundary, passes RBAC/ABAC policy enforcement, validates against strict schemas, and emits structured audit records.
4. **Data Sovereignty & Synthetic Isolation:** Production-grade PostgreSQL modeling with SQLite compatibility for local Termux prototype tests using strictly synthetic data.
5. **Graceful Degradation:** Non-critical subsystems (AI/RAG assistant, analytics, asynchronous notifications) must fail independently without disrupting core academic or examination transactions.

## 2. Modular Monolith vs. Future Independent Services

| Component | Initial Architecture (Phases 4–8) | Future Extraction Candidate? | Rationale |
|---|---|---|---|
| Identity, Auth & RBAC (`identity_auth`) | Core Modular Monolith | Possible (Dedicated IdP later) | Tightly coupled to every request initially; OIDC-ready interface allows future institutional SSO swap |
| Academic, Student, Faculty, Dept, Admin | Core Modular Monolith | No (Keep Cohesive) | High relational coupling (enrollments, courses, terms); benefits from single ACID transactions |
| Admissions, Finance Ledger, Library, Hostel, Welfare | Core Modular Monolith | Selective (Finance/Admissions if needed) | Shared identity and ledger consistency outweigh microservices overhead at early scale |
| Examination Management (`examination`) | Core Modular Monolith | Yes (Read-heavy Result Publication Edge) | Result publication creates bursty read spikes; result read-replicas/static edge cache isolate load |
| Notification Dispatcher (`notification_service`) | Async Worker Module | Yes (Independent Worker Service) | External SMTP/SMS retries and rate limits should not block HTTP request threads |
| AI / RAG & Multilingual Engine (`ai_rag_service`) | Isolated Service / Worker | Yes (Independent Service from Day 1 of Phase 9) | Distinct GPU/CPU compute profile, vector index lifecycle, and strict PII isolation boundary |
| Institutional Analytics (`analytics_engine`) | Read-Replica / Batch Module | Yes (Analytical Pipeline) | Heavy aggregation queries must never contend with transactional OLTP tables |

## 3. High-Level System Architecture Diagram

```mermaid
flowchart TB
    subgraph Clients["Client Layer (Future PWA - Visual UI Deferred)"]
        PWA["Next.js / TypeScript PWA"]
        Reviewer["Independent Reviewer / API Client"]
    end

    subgraph Edge["Edge & Security Layer"]
        Proxy["Reverse Proxy / TLS 1.3 / Rate Limiter"]
    end

    subgraph Core["MSU DI Core Backend (Python / FastAPI Modular Monolith)"]
        Gateway["API Router (/api/v1) + Pydantic Validation"]
        Auth["Identity, RBAC, MFA & Session Module"]
        Acad["Academic, Student & Faculty Modules"]
        Exam["Examination & Admissions Modules"]
        Ops["Finance Ledger, Library, Hostel & Welfare"]
        Audit["Append-Only Audit Logging Module"]
    end

    subgraph Isolated["Isolated / Extractable Services (Future Phases)"]
        Notify["Async Notification Worker"]
        AI["Multilingual AI / RAG Service (Public/Authorized Docs Only)"]
        Analytics["Anonymized Analytics Pipeline"]
    end

    subgraph Data["Data & Storage Layer"]
        PG["PostgreSQL Primary (Logical Module Schemas)"]
        Obj["Object Storage (Encrypted Documents / Backups)"]
        Vec["Document & Vector Index (Non-PII Only)"]
    end

    PWA --> Proxy
    Reviewer --> Proxy
    Proxy --> Gateway
    Gateway --> Auth
    Gateway --> Acad
    Gateway --> Exam
    Gateway --> Ops
    Auth --> Audit
    Acad --> Audit
    Exam --> Audit
    Ops --> Audit
    Acad --> PG
    Exam --> PG
    Ops --> PG
    Audit --> PG
    Ops --> Obj
    Core --> Notify
    Core --> Analytics
    AI --> Vec
    Gateway --> AI
```

## 4. Communication Flow & Authentication Architecture

```mermaid
sequenceDiagram
    participant U as User Client (PWA)
    participant P as TLS Reverse Proxy
    participant A as FastAPI API Router
    participant S as Auth & RBAC Service
    participant M as Domain Module
    participant D as PostgreSQL / Audit Log

    U->>P: HTTPS Request + Access Token
    P->>A: Forward Request + Correlation ID
    A->>S: Verify Token Signature, Expiry & MFA Claim
    S->>S: Evaluate RBAC Role + Org Scope (ABAC)
    alt Unauthorized
        S->>D: Write Denied-Access Audit Event
        S-->>U: HTTP 401 / 403 (RFC 9457 Error)
    else Authorized
        A->>M: Invoke Typed Service Method (Validated DTO)
        M->>D: Execute ACID Transaction + Append Audit Row
        D-->>M: Commit Confirmation
        M-->>U: HTTP 200 / 201 JSON Response
    end
```

## 5. Database Interactions

- Each domain module owns its logical PostgreSQL schema (e.g., `auth`, `academic`, `exam`, `finance`, `audit`).
- Cross-module references use immutable UUID foreign keys or published read-only service contracts rather than ad-hoc cross-schema writes.
- Local Termux prototypes use SQLite with schema-prefix emulation for unit and integration tests. See [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md).

## 6. Integration Boundaries

All external integrations (payment gateways, SMS/email providers, UGC/NAD/ABC, institutional SSO) sit behind an **Anti-Corruption Layer (ACL)** using Python abstract interfaces (`Protocol`). During independent development, only deterministic **synthetic mock adapters** are enabled. Live institutional adapters remain `Requires Institutional Authorization`. See [Integration Architecture](INTEGRATION_ARCHITECTURE.md).

## 7. Scalability & Reliability

- **Stateless API Tier:** FastAPI workers store zero in-memory session state, enabling horizontal scaling behind a load balancer.
- **Peak Load Protection:** Rate limiting, read caching for public circulars and published results, and asynchronous job queues for bulk notifications/PDF generation.
- **Fault Isolation:** Circuit breakers and strict timeouts around external adapters and the AI/RAG subsystem.
