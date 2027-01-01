# Integration Architecture — MSU DI

## 1. Integration Boundary Principle

MSU DI treats every external system as an **untrusted, fault-prone boundary**. All third-party or institutional integrations must be isolated behind an **Anti-Corruption Layer (ACL)** using typed Python `Protocol` interfaces so internal domain models never depend on external vendor schemas.

## 2. Institutional Authorization Gate

> **STRICT POLICY:** During independent research and prototype development, **NO** live institutional, banking, telecom, or government integrations are permitted. Every external connector below operates exclusively via a deterministic **Synthetic Mock Adapter** until formal written institutional authorization is obtained.

## 3. External Integration Catalog

| Integration | Purpose | Protocol / Pattern | Prototype Mode | Live Status |
|---|---|---|---|---|
| **Institutional SSO / IdP** | Federated university login | OIDC / SAML 2.0 Adapter | Local Argon2id + Mock OIDC | Requires Institutional Authorization |
| **Payment Gateway** | Tuition, exam, and hostel fee collection | Signed Webhook + Reconcile API | Deterministic Mock Payment Adapter | Requires Institutional Authorization |
| **Email & SMS Gateway** | OTPs, alerts, circular notifications | Async Queue + SMTP/REST Adapter | Local Console / File Sink Adapter | Requires Institutional Authorization |
| **NAD / ABC / DigiLocker** | Verified academic credits & degree records | Official Government API Adapter | Not Connected (Interface Spec Only) | Requires Institutional Authorization |
| **Legacy University ERP** | Phased data migration or coexistence | Batch ETL / CSV Staging Adapter | Synthetic CSV Fixtures Only | Requires Institutional Authorization |
| **LLM / Embedding Provider** | Multilingual RAG & document indexing | Pluggable Inference Adapter | Local/Mock or User-Configured API | Planned (Phase 9) |

## 4. Resilience & Security Controls on Integrations

1. **Webhook Verification:** All incoming webhooks (e.g., future payment callbacks) must verify HMAC cryptographic signatures and reject replayed timestamps (`> 5 minutes` skew).
2. **Timeouts & Circuit Breakers:** Outbound HTTP calls enforce strict connect/read timeouts (`<= 5s` default) and exponential backoff with jitter via background workers.
3. **Outbox Pattern:** Critical cross-boundary events (e.g., fee receipt -> notification) are written to a transactional outbox table inside the same database commit, preventing lost messages.
4. **Zero Credential Leakage:** Adapter credentials are injected solely through environment variables or a secret manager — never committed to source control.
