# MSU DI — SECURITY & PRIVACY CROSS-MODULE REVIEW (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. Security Responsibility Boundaries (`MOD-01` vs. `MOD-19` vs. `MOD-20`)

### Diagram 6 — Security & Privacy Responsibility Boundaries
```mermaid
flowchart TB
    subgraph M01["MOD-01: Identity & Access Provider (Needs MODULE_01.md)"]
        I1["User Accounts, Passwords (Argon2id), MFA"]
        I2["JWT / OAuth2 Token Issuance & JWKS"]
        I3["Role & Permission Catalog (RBAC/ABAC)"]
    end
    subgraph M19["MOD-19: Security, Privacy & Audit Governance"]
        S1["Security Policies & Controls (CTL-SEC-001..030)"]
        S2["DPDP Privacy Purposes, Consent & DSARs"]
        S3["Immutable Hash-Chained Master Audit Store (audit)"]
        S4["Security Incidents, Threat Monitoring & Kill-Switch Authority"]
    end
    subgraph M20["MOD-20: API Gateway & External Integration Enforcement"]
        G1["TLS 1.3, Edge JWT Verification, Scope & Rate-Limit Checks"]
        G2["SSRF Protection, Egress Allowlist & Inbound HMAC Verification"]
        G3["Vault secret_ref Loading & <= 5s Kill-Switch Enforcement"]
    end
    M01 -->|"JWKS & Revocations"| M20
    M19 -->|"Policies, Consent Checks & Kill Switches"| M20
    M20 -->|"Control-Plane & Denial AuditEvents"| M19
    M01 -->|"Auth & Privilege AuditEvents"| M19
```

## 2. Authentication, Authorization & Privileged Access Review

| Security Domain | Current Specification Posture | Confirmed Gaps / Risks | Required Remediation |
| :--- | :--- | :--- | :--- |
| **Authentication & Sessions** | `SECURITY_ARCHITECTURE.md` and `REQUIREMENTS_TRACEABILITY.md` specify Argon2id, rotating refresh tokens, and MFA. | `MOD-01` has no standalone module specification defining session tables, token claim schemas, or `/api/v1/auth/*` endpoints (`AUD-FND-002`). | Author `MODULE_01_FOUNDATION_IDENTITY_ACCESS.md`. |
| **RBAC / ABAC & SoD** | Every module (`MOD-02`–`MOD-20`) defines explicit roles and `3`–`6` Separation of Duties (SoD) constraints. | Role IDs (`RL-V01`, `RL-A01`, etc.) are module-local and not yet mapped into one unified `MOD-01` enterprise RBAC catalog. | Consolidate a master role-to-permission registry in `MOD-01`. |
| **Audit Trail Integrity** | `MOD-19` defines central hash-chained `audit` schema; `MOD-20` (`FR-INT-068`) emits via transactional outbox. | Earlier modules (`MOD-06`, `MOD-08`–`MOD-17`) specify module-local audit/hash tables (`AUD-FND-009`). | Enforce single central `MOD-19` `audit` store; keep only business ledgers locally. |
| **Third-Party Integration Security** | `MOD-20` enforces `SYNTHETIC_ONLY` default, dual-control `AUTHORIZED` promotion, zero plaintext secrets, SSRF IP blocking, and `<= 5s` kill switch. | `MOD-20` payment/exam routing references wrong module IDs (`AUD-FND-001`), which could misapply fail-closed security profiles. | Realign `MOD-20` Sections `30`–`33` immediately. |
| **AI/RAG Security Boundary** | `MOD-12`–`MOD-19` and `MOD-20` (`FR-INT-027`) strictly prohibit AI write access and PII leakage. | `ai_rag_service` lacks its own specification defining prompt-injection defenses, citation grounding, and multilingual safety tests (`AUD-FND-003`). | Create dedicated `ai_rag_service` specification. |

## 3. Privacy & Data Governance Review (DPDP Act 2023 Alignment Considerations)

- **Classification Uniformity:** `DATA_CLASSIFICATION.md`, `MOD-19`, and `MOD-20` align on four tiers (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED_PII`). However, `MOD-02`–`MOD-08` do not uniformly tag every entity attribute with these four exact enum labels.
- **Consent & Purpose Limitation:** `MOD-19` (`PrivacyPurpose`, `PrivacyConsentReference`, `PrivacyRequest`) and `MOD-20` (`FR-INT-067`) establish strong consent gating for external personal-data transfers (e.g., NAD/ABC, placement partners).
- **Retention & Deletion (DSAR):** Operational retention windows vary across modules (`90 days` operational logs to `permanent` academic transcripts). A unified cross-module retention & legal-hold schedule in `MOD-19` / `DATA_GOVERNANCE.md` is recommended before Phase 1 implementation.
- **Legal Honesty:** No formal legal compliance certification is claimed; all DPDP Act 2023 references represent engineering design considerations pending institutional legal review.
