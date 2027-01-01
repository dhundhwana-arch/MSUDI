# MSU DI — MODULE 19: SECURITY, PRIVACY & AUDIT MANAGEMENT SPECIFICATION

> **Independent Research, Planning & Honesty Notice:** MSU DI (MSU Digital Infrastructure) is an independent research, planning, and prototype-development project contextualized for The Maharaja Sayajirao University of Baroda. This specification is **not** officially approved, commissioned, endorsed, or deployed by The Maharaja Sayajirao University of Baroda, nor does it evaluate or demonstrate the security posture of any existing university infrastructure. Documenting security controls does not make an unbuilt system secure; every control herein requires future implementation, automated verification, and independent assessment on project-owned synthetic environments. Zero live MSU systems, portals, or personal data have been accessed or tested.

## 1. Document Control

| Attribute | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Project Tagline** | ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE. |
| **Module Identifier** | `MOD-19` — Security, Privacy & Audit Management |
| **Development ID** | `MSU-DI-DEV-019` |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_19_SECURITY_PRIVACY_AUDIT.md` |
| **Document Version** | `1.0.0` |
| **Document Status** | Baseline Requirements Specification (`Planned` — Design Phase) |
| **Effective Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (branch `main`) |
| **Target Schema** | `security` and `audit` logical schemas (PostgreSQL primary; SQLite local Termux parity) |
| **Primary Dependencies** | `MOD-01` (Foundation IAM), `MOD-02`–`MOD-18`, `SUB-AI-01` (AI/RAG Subsystem) |
| **UI/UX Status** | Strictly deferred — zero UI mockups, color palettes, typography, or frontend code specified |

### Revision History

| Version | Date | Author | Description |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete defensive security, privacy, audit, monitoring, incident, vulnerability, threat-modeling, API, data-model, and testing specification for `MOD-19`. |

## 2. Executive Summary

`MOD-19` (**Security, Privacy & Audit Management**) establishes the central security-policy, privacy-governance, security-monitoring, incident-coordination, vulnerability-management, and immutable audit-logging architecture for the entire MSU DI ecosystem (`MOD-01` through `MOD-20`). Across `MOD-02`–`MOD-18`, individual domain specifications document local authorization boundaries, PII scrubbing, and audit emission requirements; `MOD-19` unifies those controls into one authoritative governance and enforcement plane without duplicating `MOD-01`'s identity provider or operational business schemas.

Key specification deliverables in this document:
- **105 Functional Requirements (`FR-SEC-001`–`FR-SEC-105`), 25 Business Rules (`BR-SEC-001`–`BR-SEC-025`), 30 Measurable Security Controls (`CTL-SEC-001`–`CTL-SEC-030`), and 24 Security Workflows (`WF-SEC-01`–`WF-SEC-24`).**
- **46 Conceptual Entities** (`security`/`audit` logical schemas) and **50 Conceptual REST API Endpoints** (`/api/v1/security/*`) with zero raw credential or unrestricted evidence exposure.
- **Standards-Aligned Defensive Baseline:** Mapped to **OWASP ASVS 5.0.0** (May 2025), **OWASP Top 10:2025**, **OWASP API Security Top 10:2023**, **NIST CSF 2.0**, **NIST SP 800-53 Rev. 5**, **NIST SP 800-61 Rev. 3** (April 2025), **NIST SP 800-63-4** (August 2025), **NIST SP 800-207**, **ISO/IEC 27001:2022 & 27002:2022**, **ISO/IEC 27701:2025**, **India's DPDP Act 2023**, and **CERT-In Cyber Security Directions (28 April 2022)**—explicitly distinguishing mandatory legal provisions from voluntary technical benchmarks and never claiming formal certification.

## 3. Purpose and Objectives

| Objective ID | Objective Statement | Verification Measure |
| :--- | :--- | :--- |
| `OBJ-SEC-01` | Establish a single, consistent security-policy and authorization-governance framework integrated with `MOD-01` across all 20 MSU DI modules. | `30` mapped controls (`CTL-SEC-001`–`030`) & `12` roles with `6` SoD constraints. |
| `OBJ-SEC-02` | Centralize append-only, tamper-evident audit logging (`audit` schema) so operational modules publish through one contract instead of building competing audit stores. | Unified `AuditEvent` ingestion contract + cryptographic `AuditIntegrityRecord` hash chaining. |
| `OBJ-SEC-03` | Protect personal data across its full lifecycle via Privacy-by-Design controls, purpose registries, consent references, DSAR workflows, and DPDP Act 2023 alignment considerations. | Complete `PrivacyPurpose`, `PrivacyConsentReference`, `PrivacyRequest`, and `PrivacyImpactAssessment` lifecycle. |
| `OBJ-SEC-04` | Govern privileged and emergency access strictly through time-bound approvals, MFA, session auditing, and mandatory post-use reviews. | `PrivilegedAccessRequest`, `PrivilegedAccessAssignment`, and `SoD-SEC-01`–`06`. |
| `OBJ-SEC-05` | Provide structured security monitoring, NIST SP 800-61 Rev. 3 incident response (`8`-state lifecycle), CVSS + business-risk vulnerability management, and STRIDE threat modeling. | `11` monitoring rules, `10` STRIDE scenarios, `8`-state incident workflow, and `14` security metrics. |
| `OBJ-SEC-06` | Secure backups, disaster recovery, third-party integrations, and the SSDLC without introducing unjustified operational complexity for a modular monolith. | `BackupSecurityRecord`, `RecoveryTestRecord`, `ThirdPartyIntegration`, and release-readiness gates. |

## 4. Scope

`MOD-19` governs **17 core security, privacy, and audit domains** across MSU DI:
1. Identity and access security policy integration (with `MOD-01`).
2. Role, permission, ABAC/RLS/SoD governance, and periodic access reviews.
3. Privileged Access Management (PAM) and emergency break-glass governance.
4. Ecosystem-wide application and REST API defensive security controls.
5. Four-tier information classification, encryption, key management, and data masking.
6. Privacy management, consent references, DSARs, PIAs, and DPDP Act 2023 technical alignment.
7. Centralized, tamper-evident audit event ingestion, search, verification, and archival.
8. Security monitoring, anomaly detection, and alert triage (`Event → Alert → Suspected → Confirmed`).
9. Controlled 8-stage security incident response and evidence-reference preservation.
10. Vulnerability registration, risk scoring, remediation SLAs, and governed risk exceptions.
11. Secure Software Development Lifecycle (SSDLC) and release-readiness checklists.
12. STRIDE threat modeling, trust boundaries, and data-flow verification.
13. Backup encryption, WORM/immutability, restore authorization, and RPO/RTO verification.
14. Third-party and inter-module integration security and credential lifecycle governance.
15. Security metrics (`MET-SEC-01`–`14`) and authorized reporting fed to `MOD-18`.
16. Fail-closed security error handling and escalation.
17. Synthetic-environment security testing and acceptance verification.

## 5. Out-of-Scope Items

1. **Primary Identity Provider & Credential Storage:** `MOD-01` owns user accounts, password hashing (`Argon2id`), MFA seed storage, and OAuth2/OIDC token issuance; `MOD-19` governs policies and monitors events without storing passwords or tokens.
2. **Operational Business Records:** `MOD-19` never stores academic marks, fee ledgers, hostel allocations, or institutional governance resolutions—only opaque resource references and audit metadata.
3. **Institutional Legal Decisions & Official Certification:** `MOD-19` provides technical controls and compliance evidence artifacts; formal legal interpretation (DPDP/CERT-In) and ISO/IEC 27001 certification require qualified institutional legal counsel and accredited external auditors.
4. **Offensive Security Tooling or Live Target Testing:** Exploit payloads, attack replication scripts, and scanning or probing any real MSU Baroda infrastructure are strictly prohibited.
5. **UI/UX Visual Design & Frontend Code:** Security portal screens, alert dashboards, color palettes, typography, and frontend implementations are excluded and deferred to the dedicated UI/UX design phase.

## 6. Repository and Architecture Context

### 6.1 Mandatory Repository Inspection Summary

Inspection of `docs/01_PROJECT_FOUNDATION/` through `docs/09_RESEARCH/` and `MOD-02`–`MOD-18` confirms:
- **Existing Documented Architecture (`docs/05_SECURITY/*`, `docs/04_DATABASE/*`, `docs/07_OPERATIONS/BACKUP_AND_RECOVERY.md`):** Establishes 4-tier `DATA_CLASSIFICATION.md` (`Tier 1 Public`–`Tier 4 Restricted`), `ACCESS_CONTROL_POLICY.md` (deny-by-default, least privilege, SoD), `PRIVACY_POLICY_DESIGN.md` (7 Privacy-by-Design controls, no raw PII in AI/RAG), `THREAT_MODEL.md` (`AST-01`–`AST-07`), `INCIDENT_RESPONSE_PLAN.md` (`SEV-1`–`SEV-4`), and `BACKUP_AND_RECOVERY.md` (`3-2-1` WORM backups, `RPO <= 15m`, `RTO <= 4h` planned).
- **Proposed Security Architecture (`MOD-19`):** Operationalizes those high-level foundation policies into concrete entities (`46`), REST APIs (`50`), workflows (`24`), monitoring rules (`11`), controls (`30`), and cross-module audit/evidence contracts.
- **Required Future Implementation:** **Zero** runtime security middleware, database tables, IAM providers, or audit pipelines are deployed yet; all modules (`MOD-01`–`MOD-19`) are currently in the specification phase.

### 6.2 Cross-Module Security Gaps & Inconsistencies Identified

| Gap ID | Observed Across Modules | Architectural Gap / Inconsistency | `MOD-19` Resolution |
| :--- | :--- | :--- | :--- |
| `GAP-SEC-01` | `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` vs. `MOD-02`–`MOD-18` | Research Register L189 historically numbered Cybersecurity/Privacy/Audit as `MOD-18`; finalized specs assign `MOD-18` to Analytics and `MOD-19` to Security, Privacy & Audit. | Preserve Research Register unmodified; standardize `MOD-19` as canonical Security/Privacy/Audit module (`ASM-SEC-01`). |
| `GAP-SEC-02` | `MOD-04`, `MOD-05`, `MOD-06`, `MOD-12`–`MOD-18` | Multiple modules defined local hash-chained audit tables (`PlacementAuditEvent`, `GovernanceAuditReference`, etc.) without a unified central ingestion schema or shared verification cadence. | `MOD-19` defines the canonical `AuditEvent` ingestion API (`POST /api/v1/security/audit-events`) and central `AuditIntegrityRecord` chaining; domain modules emit via this single contract (`BR-SEC-010`). |
| `GAP-SEC-03` | `docs/05_SECURITY/INCIDENT_RESPONSE_PLAN.md` vs. `MOD-19` | Foundation IRP referenced 2012 NIST SP 800-61 Rev. 2 four-phase model and lacked formal evidence-access restrictions. | Upgrade to **NIST SP 800-61 Rev. 3** (April 2025) CSF 2.0 alignment with explicit 8-state lifecycle and strict need-to-know `IncidentEvidenceReference` ACLs. |
| `GAP-SEC-04` | `MOD-07`, `MOD-12`–`MOD-18` | Password/MFA policies were mentioned informally without aligning to **NIST SP 800-63-4** (August 2025) or defining PAM emergency break-glass governance. | Codify NIST SP 800-63-4 authentication policy baselines and time-bound PAM/break-glass workflows (`Section 11–12`). |
| `GAP-SEC-05` | `MOD-09`, `MOD-15`, `MOD-17`, `MOD-18` | Several modules referenced a `MOD-19` encrypted document/evidence vault and CERT-In 180-day log retention without formal retention/integrity rules. | Define `AuditRetentionPolicy` (`>= 180` days hot minimum aligned with CERT-In guidance, `7` years cold archive) and `IncidentEvidenceReference` hash-verified storage pointers. |

## 7. Security Architecture Principles

`MOD-19` enforces ten non-negotiable architectural principles across the MSU DI modular monolith:
1. **Security Integrated Into Every Module:** Security controls are embedded into every module's service layer and database schema, never bolted on solely at the perimeter.
2. **Backend & Data-Access Enforcement:** All authentication, RBAC/ABAC, RLS, validation, and SoD checks execute server-side and at the data-access layer.
3. **Frontend Is Never an Authorization Boundary:** Hiding links, buttons, or columns in future UI layers provides zero security; every API endpoint enforces authorization independently.
4. **Deny-by-Default & Least Privilege:** Every actor and service starts with zero access and receives only the minimum scoped permissions required.
5. **Auditable Sensitive Operations:** Every authentication, authorization failure, privilege change, sensitive read/export, and governance/financial mutation produces an immutable `AuditEvent`.
6. **Central Security Observability:** Security telemetry from `MOD-01`–`MOD-18` and `MOD-20` flows into `MOD-19`'s central `SecurityEvent` and `SecurityAlert` pipeline.
7. **Full-Lifecycle Personal Data Protection:** Collection, storage, processing, export, and deletion enforce minimization, classification, encryption, and purpose limitation.
8. **Restricted & Traceable Administration:** Administrative and system privileges are time-bound, MFA-gated, non-shared, and strictly separated from institutional governance decisions (`BR-SEC-004`).
9. **Testable & Verifiable Controls:** Every security control (`CTL-SEC-001`–`030`) maps to concrete automated or manual verification criteria (`Section 33`).
10. **Proportionate Modular-Monolith Complexity:** Controls run natively within FastAPI + PostgreSQL (with SQLite local parity) without requiring premature distributed SIEM/Kubernetes clusters, while preserving clean interfaces for future scale.

```mermaid
flowchart LR
    EXT["External Users & Integrations (Untrusted Zone)"] -->|"TLS 1.3 + Rate Limit + WAF"| GW["API Gateway / FastAPI Edge (DMZ Boundary)"]
    GW -->|"JWT + Session Verify"| M01["MOD-01 Identity Provider (AuthN)"]
    GW -->|"Authorized Requests"| APP["Domain Modules (MOD-02 to MOD-18, MOD-20)"]
    APP -->|"Policy Check + Audit + Security Events"| M19["MOD-19 Security, Privacy & Audit Core"]
    M01 -.->|"AuthN & Lockout Events"| M19
    M19 -->|"Append-Only Hash Chain"| AUD["Isolated audit & security Schemas"]
    M19 -->|"Alert Dispatch"| M13["MOD-13 Notifications"]
    M19 -->|"Aggregated Security KPIs"| M18["MOD-18 Analytics"]
```

## 8. Security Stakeholders and Actors

| Stakeholder Group | Mapped Roles (`Section 26`) | Core Responsibilities | Trust & Access Boundary |
| :--- | :--- | :--- | :--- |
| **Security Leadership & Governance** | `RL-S01`, `RL-S09` | Policy authoring, control governance, privileged access recertification, risk oversight. | Cannot self-approve exceptions or alter immutable audit logs (`SoD-SEC-01`, `SoD-SEC-03`). |
| **Security Operations & Incident Response** | `RL-S02`, `RL-S07`, `RL-S08` | Alert triage, incident coordination, vulnerability tracking, remediation follow-up. | Need-to-know incident evidence access only (`BR-SEC-014`). |
| **Privacy & Data Protection** | `RL-S03`, `RL-S04` | Personal-data inventory, consent governance, DSAR processing, PIAs, privacy incidents. | Scoped to privacy metadata & authorized DSAR records; zero unilateral policy bypass. |
| **Audit & Independent Assurance** | `RL-S05`, `RL-S06` | Audit pipeline health, integrity verification, independent compliance & forensic review. | `RL-S06` (Internal Auditor) strictly read-only across all logs and evidence (`SoD-SEC-04`). |
| **Department & Platform Operations** | `RL-S10`, `RL-S11`, `RL-S12` | Departmental remediation contact, encrypted backups/infra patching, executive security view. | `RL-S11` (SysAdmin) has zero governance decision authority and zero audit-log mutation rights (`SoD-SEC-05`). |

## 9. Terminology and Definitions

| Term | Operational Definition in `MOD-19` |
| :--- | :--- |
| **Security Event** | Any raw security-relevant log or telemetry record emitted by a module (`SecurityEvent`), such as a failed login or policy update. |
| **Security Alert** | An automated notification (`SecurityAlert`) generated when one or more `SecurityEvent` records satisfy a `SecurityAlertRule`. An alert is **not** automatically a confirmed incident. |
| **Suspected Incident** | A triaged alert or user report indicating probable unauthorized activity or control failure under active investigation (`Triage`/`Investigating`). |
| **Confirmed Incident** | A verified security or privacy compromise requiring formal containment, recovery, evidence preservation, and post-incident review (`SecurityIncident`). |
| **Tamper-Evident Hash Chain** | Cryptographic linking (`SHA-256`) of sequential `AuditEvent` batches via `AuditIntegrityRecord` so any deletion or modification breaks chain verification. |
| **Break-Glass (Emergency) Access** | Time-limited, justification-mandated, MFA-verified emergency privilege elevation logged at `SEV-1` visibility and subject to mandatory post-incident review. |
| **DSAR** | Data Subject / Data Principal Access, Correction, Export, or Erasure Request (`PrivacyRequest`). |
| **High-Water-Mark Classification** | Rule ensuring any composite asset or export inherits the highest sensitivity tier (`Tier 1`–`Tier 4`) of its constituent fields. |

## 10. Security Module Overview

`MOD-19` operates as an isolated, high-assurance governance domain within MSU DI (`security` and `audit` schemas) organized into **six internal subsystems**:
1. **Policy, Access & PAM Governance Engine:** Manages `SecurityPolicy`, `SecurityControl`, `DataAccessReview`, `PrivilegedAccessRequest`, and `PrivilegedAccessAssignment` while integrating with `MOD-01` for token enforcement.
2. **Privacy & Data Protection Manager:** Manages `DataClassification`, `DataAssetRegistry`, `PrivacyPurpose`, `PrivacyConsentReference`, `PrivacyRequest`, `PrivacyImpactAssessment`, and `DataRetentionRule`.
3. **Central Immutable Audit Service:** Receives normalized `AuditEvent` streams from `MOD-01`–`MOD-18` and `MOD-20`, enforces PII/secret scrubbing, computes `AuditIntegrityRecord` hash chains, and enforces `AuditRetentionPolicy`.
4. **Security Monitoring & Incident Response Hub:** Evaluates `SecurityAlertRule` logic on `SecurityEvent` streams, manages `SecurityAlert` triage, and orchestrates the 8-state `SecurityIncident` lifecycle with need-to-know `IncidentEvidenceReference` isolation.
5. **Vulnerability, Risk & Threat Management Register:** Tracks `ThreatModel`, `ThreatScenario`, `SecurityFinding`, `VulnerabilityRecord`, `RemediationAction`, `SecurityException`, and `RiskAcceptance`.
6. **Backup, Integration & Assurance Tracker:** Records `BackupSecurityRecord`, `RecoveryTestRecord`, `ThirdPartyIntegration`, `IntegrationSecurityAssessment`, and `SecurityTrainingRecord`, exporting aggregated `MET-SEC-01`–`14` metrics to `MOD-18`.

## 11. Identity and Access Security

### 11.1 Integration Boundary with `MOD-01`
`MOD-01` owns master user accounts, credential verification, MFA enrollment, and OAuth2/OIDC JWT issuance. `MOD-19` **never stores raw passwords, password hashes, MFA secrets, or active session tokens** (`BR-SEC-001`). Instead, `MOD-19` publishes enforceable policy parameters to `MOD-01`, ingests authentication/session telemetry via `SecurityEvent`, and governs periodic access reviews.

### 11.2 Authentication & Session Security Policy (Aligned with NIST SP 800-63-4)
- **Password Governance (`SRC-SEC-007`):** Minimum `15` characters for single-factor accounts (`>= 8` characters when paired with MFA), up to `64+` characters supported; mandatory screening against breached-password blocklists; **no** arbitrary forced complexity rules, periodic forced rotation (rotate only on suspected compromise), password hints, or knowledge-based security questions; `Argon2id` hashing in `MOD-01`.
- **Multi-Factor Authentication (MFA):** Mandatory phishing-resistant MFA (FIDO2/WebAuthn passkeys preferred; TOTP authenticator fallback; SMS disallowed for privileged accounts) for all administrative, faculty, examination, finance, governance, analytics, and security roles (`RL-S01`–`RL-S12`).
- **Session & Device Security:** Short-lived access tokens (`<= 15 min`), rotating refresh tokens bound to device/session fingerprint, idle timeout (`30 min` standard, `15 min` privileged), absolute session cap (`12h` standard, `4h` privileged), instant server-side revocation on logout/password-change/role-revocation, and active device-session listing for users.
- **Lockout, Recovery & Suspicious Auth Detection:** Progressive rate limiting and temporary lockout (`15 min` after `5` consecutive failures per account/IP bucket) without enabling permanent account-lockout DoS; out-of-band verified recovery workflow with post-recovery session invalidation; automated detection of impossible travel, credential stuffing, and off-hours privileged logins (`MON-SEC-01`, `MON-SEC-02`).

### 11.3 Access Control Model Evaluation

| Access Control Model | When Appropriate in MSU DI | Unnecessary Complexity Boundary |
| :--- | :--- | :--- |
| **RBAC (Role-Based Access Control)** | Default baseline across all 20 modules (`MOD-01`–`MOD-20`) mapping institutional roles to permission bundles. | Sufficient alone for coarse module/feature access; avoid over-proliferating one-off roles. |
| **RLS (Row-Level Security / Org Scoping)** | Mandatory for department, faculty, hostel, and course-scoped roles (`org_unit_id`, `hostel_id`, `course_offering_id`). | Apply via standardized query middleware; do not hand-code ad-hoc SQL per endpoint. |
| **ABAC / Context-Aware Authorization** | Used selectively where decisions depend on resource state/classification/time (e.g., unreleased exam papers `MOD-04`, `Tier 4` confidentiality in `MOD-17`/`MOD-19`, active exam window). | Do not replace simple RBAC with complex policy DSLs for routine CRUD endpoints. |
| **Resource-Level Permissions & Ownership** | Mandatory for owner-scoped records (student viewing own marks/fees/tickets, researcher viewing own draft proposal) to prevent IDOR. | Always enforce server-side ownership checks (`actor_id == owner_id`). |
| **Separation of Duties (SoD)** | Mandatory on high-risk workflows: exam marks/publish (`MOD-04`), finance approvals (`MOD-05`), KPI approval (`MOD-18`), PAM/exception approval (`MOD-19`). | Reserve dual-control SoD for high-impact mutations to avoid operational bottlenecks. |

## 12. Privileged Access Management

`MOD-19` enforces strict **Just-In-Time (JIT)** and least-privilege governance over all elevated technical and administrative roles:
1. **Privileged Role & Account Registry:** All elevated roles (`SysAdmin`, `DBA`, `SecAdmin`, `AuditAdmin`, `ExamController`, `FinanceApprover`) are tagged `is_privileged = true`. **Shared administrative accounts are strictly prohibited** (`BR-SEC-003`).
2. **Request, Approval & Time-Bound Assignment (`WF-SEC-01`):** Elevated access requires a `PrivilegedAccessRequest` stating business justification, target scope, and duration (default `<= 4` hours for technical tasks, `<= 24` hours max), independently approved by `RL-S09` (Privileged Access Reviewer) — **zero self-approval** (`SoD-SEC-01`).
3. **Automatic Expiry & Instant Revocation:** `PrivilegedAccessAssignment` automatically revokes upon `expires_at` and propagates immediate session/token revocation to `MOD-01` (`ERR-SEC-05`).
4. **Administrative Action & Session Logging:** Every API call or DB administrative action performed under a privileged session generates a high-priority `AuditEvent` tagged `is_privileged_action = true` and triggers `MON-SEC-03` / `MON-SEC-06`.
5. **Controlled Emergency Break-Glass Procedure (`WF-SEC-02`):** Permitted strictly during `SEV-1` outages when standard approvers are unreachable; requires MFA + incident ID + written justification, auto-expires in `<= 2` hours, emits an immediate `CRITICAL` alert to `RL-S01`, `RL-S06`, and `RL-S09`, and mandates a formal post-use review within `24` hours.
6. **Periodic Recertification:** Quarterly `DataAccessReview` campaigns require managers and `RL-S09` to recertify or revoke all standing privileged and departmental roles (`MET-SEC-02`).
7. **Governance Authority Boundary:** System administrators (`RL-S11`) hold **zero** authority to approve institutional policies, alter exam results, modify financial ledgers, or close governance resolutions (`BR-SEC-004`).

```mermaid
stateDiagram-v2
    [*] --> REQUESTED: Submit PrivilegedAccessRequest
    REQUESTED --> REJECTED: Reviewer Denies
    REQUESTED --> APPROVED: Independent RL-S09 Approval (SoD)
    APPROVED --> ACTIVE: MFA Verified & Time-Bound Grant Issued
    ACTIVE --> EXPIRED: Auto-Revoke at expires_at
    ACTIVE --> REVOKED: Manual or Policy Revocation
    REQUESTED --> BREAK_GLASS_ACTIVE: SEV-1 Emergency Override (<=2h + Alert)
    BREAK_GLASS_ACTIVE --> POST_USE_REVIEW: Auto-Revoke & Mandatory 24h Audit
    POST_USE_REVIEW --> CLOSED: RL-S06 & RL-S09 Sign-Off
    EXPIRED --> CLOSED
    REVOKED --> CLOSED
    REJECTED --> [*]
    CLOSED --> [*]
```

## 13. Application and API Security

Aligned with **OWASP Top 10:2025** (`SRC-SEC-002`), **OWASP API Security Top 10:2023** (`SRC-SEC-003`), and **OWASP ASVS 5.0.0** (`SRC-SEC-001`), every MSU DI backend service must implement the following verifiable defensive controls (zero exploit payloads included):

| Security Area | Mandatory Defensive Requirement | Verification Method |
| :--- | :--- | :--- |
| **Server-Side AuthZ & IDOR Prevention** (`API1:2023`, `A01:2025`) | Enforce centralized RBAC/RLS/ownership middleware on every route; use opaque UUIDv4/v7 identifiers; deny-by-default on missing policy decorators. | Automated cross-tenant & cross-role authorization matrix tests (`TS-SEC-002`, `TS-SEC-006`). |
| **Input Validation & Injection Prevention** (`A05:2025`) | Strict Pydantic/JSON Schema allowlist validation (type, length, enum, regex); parameterized ORM/SQL queries exclusively (zero string-interpolated SQL/shell commands). | SAST taint checks + boundary/malformed-input unit test suites. |
| **Output Encoding & Safe Error Handling** (`A10:2025`, `RFC 9457`) | Context-appropriate encoding on all serialized outputs; RFC 9457 Problem Details returning generic client errors without stack traces, SQL fragments, or internal hostnames. | Negative API tests verifying zero stack-trace/secret leakage (`TS-SEC-018`). |
| **CSRF, CORS & HTTP Security Headers** (`A02:2025`) | Strict allowlisted CORS origins (never `*` with credentials); `SameSite=Lax/Strict` + anti-CSRF tokens for cookie flows; `Strict-Transport-Security`, `Content-Security-Policy`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`. | Automated HTTP response header & CORS preflight integration tests. |
| **Rate Limiting & Request-Size Caps** (`API4:2023`) | Per-IP and per-actor sliding-window rate limits (stricter on auth, search, and export endpoints); request body cap (`<= 1 MB` JSON; endpoint-specific caps for file uploads) and query timeout enforcement. | Load/throttle tests verifying `429 Too Many Requests` & `413 Payload Too Large`. |
| **Secure File Uploads & Access Control** | Allowlisted MIME + magic-byte verification, max size cap, randomized storage keys outside webroot, malware-scan hook interface, and short-lived pre-signed authorized downloads (never public unauthenticated URLs for `Tier 3/4`). | Negative upload tests (disallowed extension/magic-byte mismatch) & IDOR download tests. |
| **Safe Deserialization & Supply Chain** (`A03:2025`, `A08:2025`) | Strict JSON parsing only (prohibit Python `pickle`/`yaml.load` on untrusted input); pinned lockfiles, automated SCA dependency scanning, and SBOM generation in CI. | CI dependency vulnerability & secret-scanning gates (`Section 20`). |
| **API Versioning & Inventory** (`API9:2023`) | Explicit `/api/v1/` path versioning, OpenAPI 3.1 contract validation, and formal deprecation/retirement tracking to prevent shadow/zombie endpoints. | Automated route-to-OpenAPI spec drift checks in CI. |

## 14. Data Security and Classification

Extending `docs/04_DATABASE/DATA_CLASSIFICATION.md`, `MOD-19` enforces a uniform 4-tier classification lifecycle across all institutional domains (student, academic, exam, finance, faculty, alumni, placement, research, governance, authentication, and security logs):

| Tier | Meaning & Examples | Permitted Users | Access & Storage Requirements | Transmission & Export | Retention & Secure Disposal |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Tier 1 — Public** | Approved public information: university notices, course catalogs, public admission brochures, public policies. | Public / All authenticated users | Standard volume encryption at rest; integrity protection against unauthorized defacement. | TLS 1.3; unrestricted export (`Tier 1`). | Per institutional archive policy; standard deletion. |
| **Tier 2 — Internal** | Operational non-personal data: timetables, work directories, anonymized aggregate KPIs (`k`-safe), non-sensitive circulars. | Authenticated institutional roles (scoped) | Volume encryption at rest + RBAC enforcement. | TLS 1.3; standard logged export. | 3–7 years per domain rule; logical purge + backup expiry. |
| **Tier 3 — Confidential** | Personal & operational records: student/faculty/alumni profiles, academic & exam results, attendance, fee histories, placement records, research grants, security audit logs. | Owner + explicitly authorized scoped roles (RLS/ABAC) | Volume encryption + strict RBAC/RLS/ownership checks + data masking in non-owner views; **excluded** from AI/RAG indexing. | TLS 1.3; approval-gated watermarked export + `MOD-19` audit. | 7–10 years (statutory/academic); cryptographic erasure / secure purge upon expiry. |
| **Tier 4 — Restricted** | High-sensitivity secrets & protected records: `MOD-01` auth hashes/MFA seeds, unreleased exam papers, welfare/counseling/grievance notes, govt IDs, bank/payment tokens, confidential IP disclosures, restricted governance/incident evidence. | Strictly named need-to-know roles + MFA + JIT PAM where applicable | Volume encryption + **application-level AES-256-GCM field encryption**; **strictly prohibited** in logs, non-prod environments, or AI/RAG. | TLS 1.3 + mTLS/signed payloads; export prohibited or dual-approved with encryption + watermark. | Minimum legally required period; cryptographic key destruction / verified secure wipe. |

### Key Management, Masking & Data Integrity Controls
- **Encryption & Key Management:** TLS 1.3 mandatory for all external and internal service links; AES-256-GCM for `Tier 4` field encryption with envelope encryption (DEKs wrapped by KMS/vault KEKs, annual KEK rotation, immediate rotation on suspected compromise; **zero hardcoded keys or secrets** in code, docs, or Git).
- **Data Masking & Minimization:** Partial masking on display (e.g., last 4 digits only where verification requires it), zero raw `Tier 4` fields in application logs or crash dumps, and strict synthetic-only fixtures in development/test environments.

## 15. Privacy Management

> **Legal Boundary Notice:** This section specifies **proposed technical Privacy-by-Design controls** informed by India's **Digital Personal Data Protection (DPDP) Act, 2023** (`SRC-SEC-011`) and **ISO/IEC 27701:2025** (`SRC-SEC-010`). It is **not** legal advice and makes **no** claim of legal compliance; any future live university deployment requires formal legal counsel review of statutory exemptions, consent notices, Data Fiduciary obligations, and notified DPDP Rules.

### 15.1 Privacy Governance Capabilities
1. **Personal-Data Inventory (`DataAssetRegistry`):** Maps every personal data field across `MOD-01`–`MOD-18` (covering students, alumni, faculty, administrative employees, employers, and registered external users) to its owner, tier, and retention rule.
2. **Purpose Registry & Limitation (`PrivacyPurpose`):** Every processing workflow must reference an approved purpose code (e.g., `ADMISSION_PROCESSING`, `ACADEMIC_RECORDKEEPING`, `WELFARE_SUPPORT`, `STATUTORY_REPORTING`); secondary reuse requires a new purpose entry and governance review.
3. **Consent Reference & Withdrawal (`PrivacyConsentReference`):** Stores versioned privacy-notice acknowledgments and explicit opt-in/withdrawal timestamps for voluntary workflows (e.g., alumni directory visibility `MOD-16`, non-mandatory event communications `MOD-13`/`MOD-14`, parent portal access `MOD-05`), distinguishing statutory/legitimate academic processing from consent-based processing.
4. **Data Principal Requests (`PrivacyRequest` — DSAR):** Supports verifiable **Access**, **Correction**, **Export (Portability)**, and **Erasure/Deletion** requests with identity verification, legal-hold checks (e.g., mandatory academic transcript or financial ledger retention overrides deletion with transparent explanation), SLA tracking (`MET-SEC-13`), and audit logging.
5. **Privacy Impact Assessments (`PrivacyImpactAssessment`):** Mandatory before launching any new module, third-party integration, or high-risk analytical feed involving `Tier 3`/`Tier 4` personal data; reviewed and approved by `RL-S03` (Privacy Officer).
6. **Third-Party Sharing & Privacy Incidents:** Tracks every authorized external data-sharing contract (`ThirdPartyIntegration`) and routes suspected personal-data breaches into `SecurityIncident` with `is_privacy_breach = true` for `RL-S03` and institutional leadership notification assessment.

```mermaid
flowchart TD
    P1["Data Principal Submits PrivacyRequest (Access / Correction / Export / Deletion)"] --> P2["Verify Actor Identity via MOD-01"]
    P2 -->|"Unverified"| P9["Reject & Log Verification Failure"]
    P2 -->|"Verified"| P3["RL-S04 Classifies Request & Locates DataAssetRegistry Map"]
    P3 --> P4{"Deletion Request with Statutory / Academic Retention Hold?"}
    P4 -->|"Yes"| P5["Apply Retention Hold & Return Transparent Legal-Basis Notice"]
    P4 -->|"No"| P6["Execute Scoped Action (Export / Correction / Erasure) Across Owning Modules"]
    P6 --> P7["RL-S03 Privacy Officer Verification & Closure"]
    P5 --> P7
    P7 --> P8["Record Immutable AuditEvent (Zero Raw PII in Log)"]
```

## 16. Central Audit Management

`MOD-19` is the **sole authoritative central audit platform** (`audit` schema) for MSU DI. Domain modules (`MOD-01`–`MOD-18`, `MOD-20`) emit normalized audit events to `MOD-19` via a shared internal contract rather than operating independent, siloed audit silos (`BR-SEC-010`).

### 16.1 Mandatory Audit Event Coverage & Schema
Every `AuditEvent` records: `audit_event_id` (UUIDv7), `occurred_at_utc` (NTP-synchronized), `source_module`, `category_code`, `actor_id` (opaque UUID), `actor_role`, `target_resource_type`, `target_resource_id`, `action_type`, `result_status` (`SUCCESS`/`DENIED`/`FAILURE`), `correlation_id`, `source_ip_hash`, `is_privileged_action`, and `sanitized_metadata_json` (strictly scrubbed of passwords, tokens, raw `Tier 4` payloads, and full confidential documents).

Mandatory event categories: Authentication (`AUTH`), Authorization Failure (`AUTHZ_DENY`), Account Lifecycle (`ACCT`), Role & Privilege Changes (`PAM`/`RBAC`), Administrative Operations (`ADMIN`), Sensitive Data Access (`SENSITIVE_READ`), Data Modifications (`DATA_MUT`), Document Access (`DOC_ACCESS`), Data Exports (`EXPORT`), Financial Operations (`FIN_OPS`), Policy & Governance Approvals (`GOV_DECISION`), and Security Configuration Changes (`SEC_CFG`).

### 16.2 Tamper-Evidence, Retention & Controlled Access
- **Append-Only Enforcement:** Database role permissions for the audit writer allow `INSERT` only (`UPDATE` and `DELETE` revoked at DB role level; `BR-SEC-011`).
- **Cryptographic Hash Chaining (`AuditIntegrityRecord`):** Periodic sealing batches (`every 5 min` or `1,000` events) compute `batch_hash = SHA256(prev_batch_hash || canonical_sorted_event_hashes)` and store the chain checkpoint; automated verification jobs detect any gap, deletion, or mutation and fire a `SEV-1` `AUDIT_INTEGRITY` alert (`MON-SEC-10`).
- **Time Consistency & Retention:** All hosts synchronize clocks via authoritative NTP sources (aligned with NIC/STQC NTP guidance under CERT-In 2022 Directions for future Indian deployment). `AuditRetentionPolicy` enforces a minimum **`180`-day hot queryable retention** (configurable upward to `7` years cold immutable archive).
- **Controlled Access:** Only `RL-S05` (Audit Admin — operational management), `RL-S06` (Internal Auditor — read-only search/export), and `RL-S02`/`RL-S07` (scoped incident investigation) may query `AuditEvent`; every audit search itself is logged.

```mermaid
flowchart TD
    EM["MOD-01..18 & MOD-20 Event Emitters"] -->|"Normalized AuditEvent + Correlation ID"| ING["MOD-19 Audit Ingestion & PII/Secret Scrubber"]
    ING -->|"Scrubbed Event"| DB["Append-Only audit.audit_events (INSERT-Only Role)"]
    DB -->|"Every 5m / 1000 Events"| SEAL["Hash-Chain Sealer (SHA-256 prev_hash || batch)"]
    SEAL --> INT["audit.audit_integrity_records"]
    VER["Scheduled Chain Verifier"] -->|"Check Continuity"| INT
    VER -->|"Mismatch Detected"| SEV1["SEV-1 Alert & Incident (AUDIT_INTEGRITY)"]
    DB -->|"180d Hot -> 7y Cold WORM"| ARC["Immutable Archive Storage"]
```

## 17. Security Monitoring and Alerting

`MOD-19` strictly distinguishes four operational states: **Security Event** (raw telemetry) → **Security Alert** (rule match requiring triage) → **Suspected Incident** (probable compromise under investigation) → **Confirmed Incident** (verified breach/compromise). Severity levels: `Informational`, `Low`, `Medium`, `High`, `Critical`.

| Rule ID | Purpose | Event Sources | Detection Condition | Severity | False-Positive Considerations | Alert Destination | Response Owner | Escalation | Audit Req |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MON-SEC-01` | Repeated authentication failures / brute force | `MOD-01` | `>= 5` failed logins on 1 account in `10m` OR `>= 25` from 1 IP in `5m`. | `Medium` / `High` | Campus NAT shared IPs during exam/admission peaks; tune per-account threshold. | Alert Queue + `MOD-13` | `RL-S02` | `RL-S07` if credential stuffing confirmed | Alert + triage log |
| `MON-SEC-02` | Unusual account activity | `MOD-01`, `MOD-02`–`18` | Impossible geo-velocity, new device + immediate sensitive export, or dormant account activation. | `Medium` | VPN usage by traveling faculty; verify device history before lockout. | Alert Queue | `RL-S02` | `RL-S07` on suspected takeover | Alert + session log |
| `MON-SEC-03` | Privilege or role elevation | `MOD-01`, `MOD-19` | Any grant of `is_privileged = true` role without matching approved `PrivilegedAccessRequest`. | `Critical` | None (unapproved elevation is always anomalous). | Immediate `MOD-13` + `RL-S01`/`RL-S09` | `RL-S07` | Immediate `SEV-1` incident | Immutable `AuditEvent` |
| `MON-SEC-04` | Unauthorized access / IDOR probing | `MOD-02`–`MOD-18` | `>= 10` HTTP `403` responses by 1 actor across distinct resource IDs in `5m`. | `High` | Stale cached client bookmarks after role change; check distinct UUID spread. | Alert Queue | `RL-S02` | `RL-S07` if systematic probing | `SecurityAlert` + audit |
| `MON-SEC-05` | Suspicious data exports | `MOD-05`, `MOD-18`, `MOD-19` | Bulk `Tier 3/4` export outside business hours, unapproved download attempt, or `> 3` exports in `1h`. | `High` | Month-end finance/accreditation cycles; cross-check approved `AnalyticsExportRequest`. | Alert Queue + `RL-S03` | `RL-S02` | `RL-S03` + `RL-S07` if unauthorized | Export + alert log |
| `MON-SEC-06` | Unusual administrative / break-glass activity | `MOD-19`, `MOD-17` | Any break-glass activation OR off-hours schema/policy/backup-policy modification. | `Critical` | Planned maintenance windows (suppress alert only with approved change ticket). | Immediate `RL-S01`/`RL-S06`/`RL-S09` | `RL-S07` | Mandatory 24h post-use review | Full session audit |
| `MON-SEC-07` | Unexpected security configuration change | `MOD-19`, `MOD-01` | Change to CORS, rate limits, MFA requirement, k-anonymity floor, or retention rule. | `High` | Approved release deployments; correlate with change ID. | Alert Queue + `RL-S01` | `RL-S01` | `RL-S07` if unapproved | Config diff audit |
| `MON-SEC-08` | Abnormal API error / injection probe patterns | API Gateway, `MOD-02`–`18` | Surge in `400`/`422`/`500` (`> 5x` baseline) or malformed-syntax filter hits. | `Medium` | Newly deployed client bug; correlate with release timestamp. | Alert Queue | `RL-S02` | `RL-S08` / `RL-S11` | Telemetry log |
| `MON-SEC-09` | Security-control failure (fail-closed trip) | `MOD-18`, `MOD-19` | Privacy-suppression middleware failure, RLS init error, or KMS unwrap failure. | `Critical` | Transient KMS timeout; fail closed immediately regardless. | Immediate `RL-S01`/`RL-S11` | `RL-S07` | Immediate `SEV-1` incident | `SEV-1` audit |
| `MON-SEC-10` | Audit pipeline outage or hash-chain mismatch | `MOD-19` (`audit`) | Audit ingestion queue lag `> 5m`, storage failure, OR `AuditIntegrityRecord` hash mismatch. | `Critical` | Zero tolerance for hash mismatch; brief lag possible during DB failover. | Immediate `RL-S05`/`RL-S06`/`RL-S01` | `RL-S05` / `RL-S07` | Immediate `SEV-1` if mismatch | Independent alert log |
| `MON-SEC-11` | Data-access & query-differencing anomalies | `MOD-18`, `MOD-04`, `MOD-09` | Repeated overlapping analytics queries (`BR-ANL-024`) or high-volume welfare/marks reads. | `High` | Legitimate batch grading by authorized faculty; scope to role baseline. | Alert Queue + `RL-S03` | `RL-S02` | `RL-S03` + `RL-S07` | Query + alert log |

## 18. Incident Management

Aligned with **NIST SP 800-61 Rev. 3** (`SRC-SEC-006`), `MOD-19` manages ten defensive incident categories: `ACCOUNT_COMPROMISE_SUSPICION`, `UNAUTHORIZED_ACCESS`, `DATA_EXPOSURE`, `MALWARE_ALERT`, `SERVICE_DISRUPTION`, `PRIVILEGE_MISUSE`, `CONFIGURATION_WEAKNESS`, `API_SECURITY_INCIDENT`, `AUDIT_INTEGRITY_ISSUE`, and `THIRD_PARTY_SECURITY_INCIDENT`.

### 18.1 Controlled 8-State Incident Lifecycle (`WF-SEC-06`–`WF-SEC-10`)
1. **`Reported`:** Created automatically from a high/critical `SecurityAlert` or manually by any user/admin (`incident_id`, `reporting_source`, `detected_at_utc`, `affected_module`).
2. **`Triage`:** `RL-S02` validates whether the report is a false positive, `Suspected Incident`, or `Confirmed Incident`, assigns category and severity (`SEV-1`–`SEV-4`), and checks CERT-In 6-hour / DPDP breach-notification clocks (if deployed live).
3. **`Assigned`:** `RL-S07` (Incident Response Coordinator) assumes ownership and assigns scoped investigators (`IncidentAssignment`).
4. **`Investigating`:** Timeline reconstruction (`IncidentEvent`) and hash-verified evidence preservation (`IncidentEvidenceReference`) restricted strictly to assigned investigators (`BR-SEC-014`).
5. **`Containment`:** Defensive isolation actions (`IncidentResponseAction`): revoke compromised tokens (`MOD-01`), suspend integration keys, block offending IP/actor, or pause affected jobs.
6. **`Recovery`:** Clean restoration from verified backups (`MOD-19` `RecoveryTestRecord`), credential rotation, patch deployment, and functional health verification.
7. **`Review`:** Formal post-incident review (`IncidentReview`), root-cause analysis, lessons learned, and linkage to new `SecurityFinding`/`RemediationAction` items.
8. **`Closed`:** Verified closure criteria met (containment confirmed, recovery validated, review signed off by `RL-S07` and `RL-S01`). Justified reopening transitions `Closed → Investigating` with mandatory reason and audit log.

```mermaid
stateDiagram-v2
    [*] --> Reported: Alert Escalation or Manual Report
    Reported --> Triage: Initial Intake Logged
    Triage --> Closed: Verified False Positive (With Rationale)
    Triage --> Assigned: Severity & Category Confirmed
    Assigned --> Investigating: Investigator & Evidence Scope Set
    Investigating --> Containment: Defensive Isolation Initiated
    Containment --> Recovery: Threat Contained & Clean Restore Started
    Recovery --> Review: Services Verified & Post-Incident Analysis
    Review --> Closed: Closure Criteria & Lessons Signed Off
    Closed --> Investigating: Justified Reopen (New Evidence)
```

## 19. Vulnerability Management

`MOD-19` governs vulnerability tracking strictly for **project-owned codebases, synthetic test environments, and explicitly authorized systems**—never live MSU infrastructure (`BR-SEC-016`).

### 19.1 Risk Prioritization Methodology
Technical severity uses **CVSS v3.1/v4.0** base scores, **explicitly adjusted by institutional business risk** across six dimensions: *Likelihood*, *Impact*, *Network Exposure*, *Data Sensitivity (`Tier 1`–`Tier 4`)*, *Service Criticality*, and *Existing Compensating Controls*. A medium CVSS flaw affecting `Tier 4` exam marks or auth tokens is elevated to `Critical` institutional risk, while a high CVSS flaw in an isolated non-reachable dev utility may be prioritized lower with documented justification.

### 19.2 Remediation SLAs, Exceptions & Automated Scanning
- **Proposed Remediation Targets** *(requiring institutional validation)*: `Critical <= 48h`, `High <= 14d`, `Medium <= 30d`, `Low <= 90d`.
- **Exception & Risk Acceptance (`WF-SEC-13`):** Time-bound `SecurityException` (`<= 90d` max) requires compensating controls, documented `RiskAcceptance`, and dual approval by `RL-S01` and the affected module's Data Owner (never self-approved by `RL-S08`).
- **Continuous Defensive Assurance:** Automated SCA dependency scanning, SAST static analysis, secret scanning (pre-commit + CI), secure configuration reviews, container-image scanning (when containerized), and security regression testing on every remediation (`Retest` verification required before closure).

```mermaid
stateDiagram-v2
    [*] --> REGISTERED: Scan, Audit or Review Finding
    REGISTERED --> ASSESSED: CVSS + Institutional Risk Scored
    ASSESSED --> IN_REMEDIATION: RemediationAction Assigned & SLA Set
    ASSESSED --> EXCEPTION_PENDING: Compensating Control Proposed
    EXCEPTION_PENDING --> RISK_ACCEPTED: Dual Approval (Time-Bound <=90d)
    RISK_ACCEPTED --> IN_REMEDIATION: Exception Expired
    IN_REMEDIATION --> RETEST_PENDING: Patch / Fix Deployed to Test Env
    RETEST_PENDING --> IN_REMEDIATION: Verification Failed
    RETEST_PENDING --> CLOSED: Retest Verified & Evidence Linked
    CLOSED --> [*]
```

## 20. Secure Development Lifecycle

`MOD-19` embeds mandatory security gates across all six SSDLC phases:
1. **Planning:** Define module security/privacy requirements, assign `DataClassification` tiers, update `ThreatModel`, and screen for PIA triggers.
2. **Design:** Conduct secure architecture review, map trust boundaries and data flows, and verify authentication (`MOD-01`) and RBAC/RLS/SoD design before coding.
3. **Development:** Enforce secure coding standards (parameterized queries, Pydantic allowlists, zero hardcoded secrets), pinned dependencies, and mandatory peer security code review.
4. **Testing:** Execute SAST, SCA dependency scanning, secret scanning, automated RBAC/IDOR/SoD unit tests, privacy-masking tests, and security regression tests on synthetic datasets.
5. **Deployment:** Verify hardened configuration, runtime secret injection (vault/env, never Git), strict prod/staging/dev data segregation, and post-deploy security header/TLS verification.
6. **Maintenance:** Continuous `MON-SEC-01`–`11` monitoring, timely patching, quarterly `DataAccessReview`, and feeding `IncidentReview` lessons back into planning.

### Security Release-Readiness Checklist (Mandatory Gate)
- [ ] Zero unresolved `Critical` or `High` `VulnerabilityRecord` findings (or valid approved `SecurityException`).
- [ ] `100%` of new API routes covered by server-side RBAC/RLS/ownership tests and RFC 9457 error handling.
- [ ] Secret scan, SCA dependency scan, and SAST checks pass with zero blocking alerts.
- [ ] All sensitive mutations emit normalized `AuditEvent` payloads verified against PII/secret scrubbing.
- [ ] `DataClassification` and `PrivacyPurpose` entries updated for any new personal-data fields.

## 21. Threat Modelling

Expanding `docs/05_SECURITY/THREAT_MODEL.md`, `MOD-19` applies **STRIDE** (*Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege*) defensively across ten institutional assets (zero exploit payloads):

| Threat ID | Affected Asset | Trust Boundary | STRIDE Category | Potential Impact | Likelihood | Existing Documented Control | Proposed `MOD-19` Mitigation | Residual Risk | Verification Method |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `THR-SEC-01` | Identity & Authentication (`MOD-01`) | External → Auth Edge | Spoofing | Unauthorized account takeover of student/admin accounts. | High | Argon2id + JWT planned (`SECURITY_ARCHITECTURE.md`). | NIST 800-63-4 password policy, mandatory MFA on staff/admin, breached-password check, `MON-SEC-01`/`02`. | Low | Auth negative & MFA bypass tests (`TS-SEC-001`). |
| `THR-SEC-02` | User Permissions & Roles | API Edge → Domain Service | Elevation of Privilege | Student or Dept viewer gains Admin/Exam/Finance rights. | Medium | Deny-by-default policy (`ACCESS_CONTROL_POLICY.md`). | Server-side RBAC+RLS middleware, JIT PAM, `SoD-SEC-01`, `MON-SEC-03` unapproved-elevation alert. | Low | Automated RBAC/SoD matrix tests (`TS-SEC-002`/`004`). |
| `THR-SEC-03` | REST APIs (`MOD-02`–`MOD-20`) | Untrusted Client → FastAPI | Information Disclosure / Tampering | IDOR data leakage, mass assignment, or injection. | High | Input validation planned. | UUIDv4/v7 + ownership checks, strict Pydantic schemas, parameterized SQL, rate limits, `MON-SEC-04`/`08`. | Low | API authZ, IDOR & SAST suites (`TS-SEC-006`). |
| `THR-SEC-04` | Relational Databases (`PostgreSQL`) | App Layer → DB Schema | Tampering / Info Disclosure | Cross-schema data access or unauthorized SQL dump. | Medium | Logical per-module schemas (`DATABASE_STRATEGY.md`). | Least-privilege per-module DB roles, AES-256-GCM `Tier 4` field encryption, encrypted TLS DB links. | Low | DB privilege audit & encryption inspection. |
| `THR-SEC-05` | Document & Evidence Storage | App Layer → Object Store | Information Disclosure | Unauthenticated access to marksheets, IDs, or incident evidence. | Medium | Private storage planned. | Randomized keys, malware hook, short-lived signed URLs, strict `IncidentEvidenceReference` ACLs. | Low | Pre-signed URL expiry & IDOR download tests. |
| `THR-SEC-06` | Institutional Analytics (`MOD-18`) | Serving API → Marts | Information Disclosure | Re-identification via small cohorts or query differencing. | Medium | `k >= 5`/`10` & complementary suppression (`MOD-18`). | Fail-closed privacy middleware, differencing detector forwarding `MON-SEC-11` to `MOD-19`, export approval. | Low | Privacy suppression & differencing tests (`TS-SEC-008`). |
| `THR-SEC-07` | Administrative & Governance Workflows | Staff Portal → `MOD-17`/`05`/`04` | Repudiation / Privilege Misuse | Silent alteration of marks, fees, or governance resolutions. | Medium | Domain SoD planned. | Mandatory `AuditEvent` emission, `BR-SEC-004` SysAdmin governance ban, break-glass 24h review. | Low | SoD & audit-completeness tests (`TS-SEC-010`). |
| `THR-SEC-08` | External & Third-Party Integrations | External Vendor → MSU DI | Spoofing / Info Disclosure | Compromised API key exposes institutional data. | Medium | Integration boundaries documented. | `ThirdPartyIntegration` registry, scoped least-privilege tokens, mandatory key rotation, expiry & instant revoke. | Medium | Integration credential expiry & scope tests (`TS-SEC-016`). |
| `THR-SEC-09` | Central Audit Records (`audit` schema) | Admin / Attacker → Audit Store | Tampering / Repudiation | Attacker deletes or alters logs to hide intrusion. | Medium | Append-only design planned. | `INSERT`-only DB role, SHA-256 `AuditIntegrityRecord` hash chain, WORM off-site archive, `MON-SEC-10`. | Low | Tamper-detection chain verification test (`TS-SEC-011`). |
| `THR-SEC-10` | Deployment & Backup Environments | Ops Infra → Prod / Backups | Denial of Service / Disclosure | Ransomware encrypts live DB + backups, or prod PII leaks to dev. | Medium | 3-2-1 WORM backup design (`BACKUP_AND_RECOVERY.md`). | Air-gapped separate-account WORM backups, encrypted restore authZ, synthetic-only non-prod rule (`BR-SEC-008`). | Low | Quarterly restore & non-prod PII-scan tests (`TS-SEC-017`). |

```mermaid
flowchart LR
    subgraph TB1["Trust Boundary 1: Untrusted Network"]
        U["Users / External Systems"]
    end
    subgraph TB2["Trust Boundary 2: Application Edge"]
        API["FastAPI Gateway (TLS 1.3, Rate Limit, Pydantic, Headers)"]
    end
    subgraph TB3["Trust Boundary 3: Trusted Core Services"]
        AUTH["MOD-01 AuthN"]
        DOM["MOD-02..18 Domain Services (RBAC/RLS/SoD)"]
        SEC["MOD-19 Security, Privacy & Audit Engine"]
    end
    subgraph TB4["Trust Boundary 4: Isolated Data & Immutable Vault"]
        DB["Module Schemas (Tier 4 AES-256-GCM)"]
        AUD["Append-Only Audit Schema (Hash-Chained)"]
        BKP["Air-Gapped Encrypted WORM Backups"]
    end
    U -->|"THR-01, THR-03, THR-08"| API
    API -->|"THR-02"| AUTH
    API -->|"THR-03, THR-06"| DOM
    DOM -->|"THR-07"| SEC
    DOM -->|"THR-04, THR-05"| DB
    SEC -->|"THR-09"| AUD
    DB -.->|"THR-10"| BKP
    AUD -.->|"THR-10"| BKP
```

## 22. Backup and Recovery Security

Building on `docs/07_OPERATIONS/BACKUP_AND_RECOVERY.md`, `MOD-19` enforces security governance over backup and continuity operations:
- **3-2-1 Immutable Architecture:** `3` copies across `2` media types with `1` off-site, credential-isolated WORM (Object Lock) copy so compromised production admin accounts cannot purge backups.
- **Encryption & Integrity:** All database dumps, WAL segments, and audit archives are encrypted with AES-256 using separate backup KEKs and verified via SHA-256 checksums recorded in `BackupSecurityRecord`.
- **Tiered Recovery Objectives** *(proposed targets aligned with `BACKUP_AND_RECOVERY.md`, requiring live validation)*:
  - **Tier A (Critical Integrity — `MOD-01`, `MOD-04` Exam, `MOD-05` Finance, `MOD-19` Audit):** `RPO <= 15 minutes` (continuous WAL archiving), `RTO <= 4 hours`.
  - **Tier B (Core Academic/Operational — `MOD-02`, `MOD-03`, `MOD-06`–`MOD-17`):** `RPO <= 1 hour`, `RTO <= 8 hours`.
  - **Tier C (Analytical Re-Derivable — `MOD-18`):** `RPO <= 24 hours`, `RTO <= 4–12 hours` (metadata + frozen snapshots backed up; marts re-derivable).
- **Restore Authorization & Verification (`WF-SEC-21`, `WF-SEC-22`):** Restoring production data requires dual authorization (`RL-S11` + `RL-S01` or `RL-S07` during incident) and emits a `HIGH` `AuditEvent`. Quarterly automated restore drills in isolated synthetic test environments validate integrity without bypassing RBAC/encryption controls (`RecoveryTestRecord`).

## 23. Third-Party and Integration Security

Every external or cross-ecosystem integration (e.g., future payment gateways via `MOD-05`, email/SMS providers via `MOD-13`, external event/research/employer connectors via `MOD-14`/`MOD-15`/`MOD-16`, `MOD-18` analytics consumers, or `MOD-20` AI connectors) must pass `MOD-19` governance:
1. **Registration & Ownership (`ThirdPartyIntegration`):** Document vendor/service identity, internal owner, data-sharing purpose, `DataClassification` ceiling, and contract expiry date.
2. **Pre-Integration Risk Review (`IntegrationSecurityAssessment`):** Mandatory assessment by `RL-S01` and `RL-S03` (for `Tier 3+` data) before enabling production credentials.
3. **Authentication, Scoping & Credential Lifecycle:** OAuth2 client-credentials / mTLS / scoped API keys stored strictly in a secrets vault (zero hardcoded credentials; synthetic placeholders only in docs/tests); mandatory `90`-day key rotation, expiry enforcement, and instant kill-switch revocation (`WF-SEC-23`).
4. **Monitoring & Failure Handling:** Monitor error spikes, quota exhaustion, and expired credentials (`ERR-SEC-15`); fail closed on security-critical integrations and degrade gracefully on non-critical ones (`MOD-13`, `MOD-20`).

## 24. Functional Requirements

The following `105` testable functional requirements (`FR-SEC-001`–`FR-SEC-105`) govern `MOD-19`.

### Category A — Policy, Identity & Access Governance (`FR-SEC-001`–`FR-SEC-018`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-001` | The system shall maintain versioned `SecurityPolicy` and `SecurityPolicyVersion` records governing authentication, access, classification, privacy, audit, and retention. | Must |
| `FR-SEC-002` | The system shall maintain a `SecurityControl` registry mapping measurable defensive controls (`CTL-SEC-001`–`030`) to policies, assets, and external standards (`SecurityControlMapping`). | Must |
| `FR-SEC-003` | The system shall publish enforceable authentication policy parameters (NIST SP 800-63-4 length, breached-password check, MFA mandates, session timeouts, lockout thresholds) to `MOD-01`. | Must |
| `FR-SEC-004` | The system shall prohibit storing raw passwords, password hashes, MFA seeds, or bearer tokens inside `MOD-19` tables or logs. | Must |
| `FR-SEC-005` | The system shall ingest authentication, MFA, lockout, password-reset, and session-revocation telemetry from `MOD-01` as normalized `SecurityEvent` records. | Must |
| `FR-SEC-006` | The system shall govern a centralized role and permission taxonomy aligned with `MOD-01`–`MOD-20` enforcing deny-by-default and least-privilege policies. | Must |
| `FR-SEC-007` | The system shall enforce Segregation of Duties (`SoD-SEC-01`–`06`) blocking conflicting role assignments and self-approvals across security, audit, and privilege workflows. | Must |
| `FR-SEC-008` | The system shall support scheduled and ad-hoc `DataAccessReview` campaigns requiring managers and `RL-S09` to recertify or revoke departmental and privileged access. | Must |
| `FR-SEC-009` | The system shall track temporary and delegated access grants with mandatory `expires_at` timestamps and automated expiry revocation notifications to `MOD-01`. | Must |
| `FR-SEC-010` | The system shall maintain a registry of privileged roles (`is_privileged = true`) and prohibit creation or use of shared administrative accounts. | Must |
| `FR-SEC-011` | The system shall provide a `PrivilegedAccessRequest` workflow capturing requester, target role, scope, justification, and bounded duration (`<= 24h` max). | Must |
| `FR-SEC-012` | The system shall require independent `RL-S09` approval (`SoD-SEC-01`) and verified MFA before issuing a `PrivilegedAccessAssignment`. | Must |
| `FR-SEC-013` | The system shall automatically revoke `PrivilegedAccessAssignment` upon expiry and trigger immediate active-session invalidation in `MOD-01`. | Must |
| `FR-SEC-014` | The system shall provide a controlled emergency break-glass elevation workflow (`<= 2h` duration) requiring incident ID, MFA, and written justification. | Must |
| `FR-SEC-015` | The system shall emit an immediate `CRITICAL` alert to `RL-S01`, `RL-S06`, and `RL-S09` upon break-glass activation and require post-use review within `24` hours. | Must |
| `FR-SEC-016` | The system shall tag all actions executed during privileged or break-glass sessions with `is_privileged_action = true` in `AuditEvent`. | Must |
| `FR-SEC-017` | The system shall enforce that `RL-S11` (System Administrator) cannot approve institutional governance policies, exam results, financial ledgers, or security exceptions. | Must |
| `FR-SEC-018` | The system shall track periodic `SecurityTrainingRecord` completion for staff and privileged operators to support governance assurance (`MET-SEC-14`). | Should |

### Category B — Application, API, Data Security & Classification (`FR-SEC-019`–`FR-SEC-034`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-019` | The system shall enforce server-side authentication, RBAC, RLS, and ownership validation on all `/api/v1/security/*` endpoints regardless of frontend state. | Must |
| `FR-SEC-020` | The system shall enforce strict allowlist schema validation (types, bounds, enums, UUIDs) on all request parameters and JSON bodies. | Must |
| `FR-SEC-021` | The system shall emit standardized RFC 9457 error responses without exposing stack traces, internal SQL, file paths, or security configuration internals. | Must |
| `FR-SEC-022` | The system shall enforce TLS 1.3, allowlisted CORS, anti-CSRF protections (where cookies apply), and mandatory HTTP security headers across all API responses. | Must |
| `FR-SEC-023` | The system shall enforce per-actor and per-IP rate limiting, request payload size caps, and query timeouts across all security and audit endpoints. | Must |
| `FR-SEC-024` | The system shall enforce secure file-upload validation (MIME + magic-byte check, size cap, randomized key, malware-scan hook) for any attached compliance or incident evidence. | Must |
| `FR-SEC-025` | The system shall maintain the canonical 4-tier `DataClassification` registry (`Tier 1 Public`–`Tier 4 Restricted`) with storage, encryption, export, and disposal rules. | Must |
| `FR-SEC-026` | The system shall maintain a `DataAssetRegistry` cataloging sensitive assets across `MOD-01`–`MOD-20` with owner, classification tier, and retention rule. | Must |
| `FR-SEC-027` | The system shall enforce high-water-mark classification inheritance whenever data from multiple tiers is combined or exported. | Must |
| `FR-SEC-028` | The system shall require AES-256-GCM application-level field encryption for `Tier 4` fields with envelope key management and annual KEK rotation. | Must |
| `FR-SEC-029` | The system shall enforce automated log and telemetry scrubbing so `Tier 4` secrets, tokens, and unnecessary PII never enter logs or monitoring streams. | Must |
| `FR-SEC-030` | The system shall enforce strict environment segregation prohibiting real `Tier 3`/`Tier 4` institutional records in development or test environments. | Must |
| `FR-SEC-031` | The system shall enforce data masking on sensitive fields in read APIs unless the caller holds explicit unmasked clearance and an audit event is recorded. | Must |
| `FR-SEC-032` | The system shall require approval, watermarking, SHA-256 hashing, and audit logging for all `Tier 3`/`Tier 4` security or audit exports. | Must |
| `FR-SEC-033` | The system shall prevent IDOR (OWASP API1:2023) on all policy, finding, incident, evidence, privacy-request, and export IDs by validating actor scope on every lookup. | Must |
| `FR-SEC-034` | The system shall prohibit unsafe deserialization and enforce strict JSON parsing and parameterized database queries across all `MOD-19` services. | Must |

### Category C — Privacy Management (`FR-SEC-035`–`FR-SEC-048`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-035` | The system shall maintain a `PrivacyPurpose` registry documenting lawful/institutional purposes, permitted data categories, and retention bounds across all modules. | Must |
| `FR-SEC-036` | The system shall store versioned `PrivacyConsentReference` records linking actors to consent grant/withdrawal timestamps and privacy-notice versions for voluntary workflows. | Must |
| `FR-SEC-037` | The system shall propagate consent withdrawal events to owning modules (`MOD-13`, `MOD-14`, `MOD-16`) while preserving audit proof of prior consent state. | Must |
| `FR-SEC-038` | The system shall support `PrivacyRequest` (DSAR) submission and tracking for Access, Correction, Export, and Deletion across students, alumni, faculty, staff, and employers. | Must |
| `FR-SEC-039` | The system shall verify requester identity via `MOD-01` before processing any `PrivacyRequest` and reject unverified requests with an audit event. | Must |
| `FR-SEC-040` | The system shall evaluate statutory and academic retention holds (`DataRetentionRule`) before approving deletion requests and provide transparent status notices when a hold applies. | Must |
| `FR-SEC-041` | The system shall require `RL-S03` (Privacy Officer) verification prior to closing any `PrivacyRequest` and track turnaround SLA (`MET-SEC-13`). | Must |
| `FR-SEC-042` | The system shall maintain `PrivacyImpactAssessment` records required prior to launching new modules, integrations, or `Tier 3/4` processing activities. | Must |
| `FR-SEC-043` | The system shall track third-party personal-data sharing metadata (recipient, purpose, legal basis, classification, expiry) via `ThirdPartyIntegration`. | Must |
| `FR-SEC-044` | The system shall enforce `DataRetentionRule` schedules and record verifiable disposal or cryptographic erasure confirmation when retention expires. | Must |
| `FR-SEC-045` | The system shall track privacy breaches inside `SecurityIncident` (`is_privacy_breach = true`) with mandatory `RL-S03` notification and regulatory clock tracking. | Must |
| `FR-SEC-046` | The system shall enforce Privacy-by-Design default-private settings and verify AI/RAG exclusion of `Tier 3`/`Tier 4` records (`MOD-20` boundary). | Must |
| `FR-SEC-047` | The system shall expose multilingual-ready privacy-notice metadata (EN/GU/HI) without hardcoding frontend rendering. | Should |
| `FR-SEC-048` | The system shall clearly distinguish statutory legal requirements (requiring institutional counsel) from internal technical controls in all compliance reports. | Must |

### Category D — Central Audit Management (`FR-SEC-049`–`FR-SEC-062`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-049` | The system shall expose a centralized `AuditEvent` ingestion contract for `MOD-01`–`MOD-18` and `MOD-20` as the sole institutional audit repository. | Must |
| `FR-SEC-050` | The system shall classify every `AuditEvent` against a controlled `AuditEventCategory` registry (`AUTH`, `AUTHZ_DENY`, `PAM`, `FIN_OPS`, `GOV_DECISION`, `EXPORT`, etc.). | Must |
| `FR-SEC-051` | The system shall enforce mandatory audit fields (`occurred_at_utc`, `source_module`, `actor_id`, `target_resource`, `action_type`, `result_status`, `correlation_id`). | Must |
| `FR-SEC-052` | The system shall automatically scrub prohibited secrets, passwords, tokens, and raw `Tier 4` content from `AuditEvent` metadata prior to persistence. | Must |
| `FR-SEC-053` | The system shall persist `AuditEvent` records in an append-only store where `UPDATE` and `DELETE` are revoked at the database-role level. | Must |
| `FR-SEC-054` | The system shall periodically seal `AuditEvent` batches into cryptographic SHA-256 hash chains (`AuditIntegrityRecord`) linking each batch to the previous batch hash. | Must |
| `FR-SEC-055` | The system shall run scheduled automated hash-chain verification jobs and trigger an immediate `SEV-1` alert and incident upon any integrity mismatch. | Must |
| `FR-SEC-056` | The system shall enforce NTP-synchronized UTC timestamps across all audit emitters and flag clock-skew anomalies exceeding `5` seconds. | Must |
| `FR-SEC-057` | The system shall enforce `AuditRetentionPolicy` maintaining at least `180` days of hot queryable audit logs and configurable cold WORM archival (`7` years default). | Must |
| `FR-SEC-058` | The system shall provide paginated, date-bounded, allowlist-filtered audit search exclusively to authorized audit/security roles (`RL-S05`, `RL-S06`, scoped `RL-S02`/`RL-S07`). | Must |
| `FR-SEC-059` | The system shall log every audit search and audit export as a meta-audit event to ensure auditor accountability. | Must |
| `FR-SEC-060` | The system shall generate hash-verified, watermarked audit export packages for `RL-S06` (Internal Auditor) and authorized regulatory inquiries. | Must |
| `FR-SEC-061` | The system shall buffer audit events durably during transient storage outages and fail closed on critical `Tier 4` mutations if audit durability is unavailable (`ERR-SEC-09`). | Must |
| `FR-SEC-062` | The system shall monitor audit ingestion throughput, queue lag, and verification success rate (`MET-SEC-09`, `MET-SEC-10`). | Must |

### Category E — Monitoring, Incident & Vulnerability Management (`FR-SEC-063`–`FR-SEC-088`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-063` | The system shall register trusted `SecurityEventSource` emitters (`MOD-01`–`MOD-20`, gateway, DB) and ingest normalized `SecurityEvent` telemetry. | Must |
| `FR-SEC-064` | The system shall evaluate configurable `SecurityAlertRule` definitions (`MON-SEC-01`–`11`) against incoming `SecurityEvent` streams. | Must |
| `FR-SEC-065` | The system shall generate `SecurityAlert` records with severity (`Informational`–`Critical`), triggering event references, deduplication window, and assigned response owner. | Must |
| `FR-SEC-066` | The system shall support alert triage statuses (`NEW`, `TRIAGING`, `FALSE_POSITIVE`, `ESCALATED_TO_INCIDENT`, `CLOSED`) distinguishing alerts from confirmed incidents. | Must |
| `FR-SEC-067` | The system shall dispatch high and critical security alerts via `MOD-13` using sanitized summary payloads (zero raw evidence or secrets in notifications). | Must |
| `FR-SEC-068` | The system shall manage `SecurityIncident` records through the controlled 8-state lifecycle (`Reported → Triage → Assigned → Investigating → Containment → Recovery → Review → Closed`). | Must |
| `FR-SEC-069` | The system shall support justified reopening of a `Closed` incident to `Investigating` with mandatory rationale and audit record. | Must |
| `FR-SEC-070` | The system shall record chronological `IncidentEvent` timeline entries and `IncidentAssignment` investigator scopes per incident. | Must |
| `FR-SEC-071` | The system shall store `IncidentEvidenceReference` metadata (storage pointer, SHA-256 hash, chain-of-custody log) with strict need-to-know ACLs restricted to assigned investigators and `RL-S06`. | Must |
| `FR-SEC-072` | The system shall track `IncidentResponseAction` items (containment, eradication, recovery) with owner, execution timestamp, and verification state. | Must |
| `FR-SEC-073` | The system shall mandate a completed `IncidentReview` (root cause, lessons learned, follow-up findings) prior to closing any `SEV-1` or `SEV-2` incident. | Must |
| `FR-SEC-074` | The system shall track external regulatory notification clocks (e.g., CERT-In 6-hour awareness window for future live deployment) inside `SecurityIncident` metadata. | Should |
| `FR-SEC-075` | The system shall register `SecurityFinding` and `VulnerabilityRecord` items from code reviews, SAST, SCA, config audits, and authorized synthetic pentests. | Must |
| `FR-SEC-076` | The system shall compute `VulnerabilityAssessment` scores combining CVSS technical severity with institutional business-risk factors (exposure, tier, compensating controls). | Must |
| `FR-SEC-077` | The system shall assign `RemediationAction` owners and SLA deadlines based on assessed institutional risk and trigger overdue escalation alerts (`ERR-SEC-11`). | Must |
| `FR-SEC-078` | The system shall require verified retest evidence (`RETEST_PENDING → CLOSED`) before closing any `Critical` or `High` vulnerability. | Must |
| `FR-SEC-079` | The system shall govern time-bound `SecurityException` (`<= 90d`) and `RiskAcceptance` records requiring dual approval (`RL-S01` + Domain Owner) and compensating controls. | Must |
| `FR-SEC-080` | The system shall automatically re-open remediation tracking when an approved `SecurityException` expires. | Must |
| `FR-SEC-081` | The system shall maintain `ThreatModel`, `ThreatScenario` (STRIDE), `SecurityAssetReference`, and `TrustBoundary` records linked to `SecurityControl` mitigations. | Must |
| `FR-SEC-082` | The system shall maintain `SecurityRisk` and `SecurityRiskAssessment` registers tracking inherent risk, mitigating controls, and residual risk across MSU DI. | Must |
| `FR-SEC-083` | The system shall support periodic `SecurityReview` records capturing SSDLC design reviews, configuration audits, and release-readiness sign-offs. | Must |
| `FR-SEC-084` | The system shall track dependency vulnerability advisories (SBOM/SCA) and link affected packages to `VulnerabilityRecord` items. | Should |
| `FR-SEC-085` | The system shall prohibit storing offensive exploit payloads or live unauthorized target scan data inside `SecurityFinding` or `IncidentEvidenceReference`. | Must |
| `FR-SEC-086` | The system shall compute all `14` security metrics (`MET-SEC-01`–`14`) from authoritative `MOD-19` records. | Must |
| `FR-SEC-087` | The system shall publish confidentiality-filtered, anonymized security metric snapshots to `MOD-18` (Analytics) while retaining sole ownership of security records. | Must |
| `FR-SEC-088` | The system shall generate compliance-evidence packages linking policies, controls, access reviews, audit integrity proofs, and backup tests for authorized assurance reviews. | Should |

### Category F — Backup, Integration & Resilience Security (`FR-SEC-089`–`FR-SEC-105`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-SEC-089` | The system shall maintain `BackupSecurityRecord` entries tracking backup encryption status, WORM lock verification, SHA-256 checksum, and off-site copy status. | Must |
| `FR-SEC-090` | The system shall enforce dual authorization (`RL-S11` + `RL-S01`/`RL-S07`) and mandatory audit logging for any production backup restore operation. | Must |
| `FR-SEC-091` | The system shall record periodic `RecoveryTestRecord` drills verifying backup integrity, measured RPO/RTO, and preservation of security/RBAC controls post-restore. | Must |
| `FR-SEC-092` | The system shall emit a `HIGH` alert (`ERR-SEC-14`) whenever scheduled backup verification or checksum validation fails. | Must |
| `FR-SEC-093` | The system shall maintain a `ThirdPartyIntegration` registry capturing service identity, owner, data classification ceiling, authentication method, and contract expiry. | Must |
| `FR-SEC-094` | The system shall require a completed `IntegrationSecurityAssessment` before activating any `Tier 2`–`Tier 4` third-party integration. | Must |
| `FR-SEC-095` | The system shall track integration credential rotation schedules (`<= 90d`), alert prior to expiry, and support immediate one-action integration revocation. | Must |
| `FR-SEC-096` | The system shall fail closed (`401`/`403`/`503`) on authentication outage, invalid/expired tokens, revoked privileges, or security-control initialization failures (`ERR-SEC-01`–`05`, `10`). | Must |
| `FR-SEC-097` | The system shall detect security monitoring outages via independent heartbeat checks and escalate to `RL-S01` and `RL-S11` (`ERR-SEC-17`). | Must |
| `FR-SEC-098` | The system shall support idempotent `AuditEvent` and `SecurityEvent` ingestion using deterministic event IDs so network retries never duplicate logs. | Must |
| `FR-SEC-099` | The system shall enforce strict pagination (`page_size <= 100`), date-range bounds, and allowlisted sort fields on all security and audit search APIs. | Must |
| `FR-SEC-100` | The system shall support exporting structured security compliance reports in PDF/JSON/CSV with classification watermarks and SHA-256 digests. | Should |
| `FR-SEC-101` | The system shall enforce that security-related job titles do not automatically grant access to restricted incident evidence (`BR-SEC-014`). | Must |
| `FR-SEC-102` | The system shall preserve referential integrity across policies, controls, risks, findings, incidents, and audit references without physical deletion of historical records. | Must |
| `FR-SEC-103` | The system shall support SQLite local Termux parity for unit/integration testing of security policies, RBAC, and hash-chaining alongside PostgreSQL production targets. | Must |
| `FR-SEC-104` | The system shall verify that security configuration changes pass schema validation prior to activation, rolling back invalid configurations safely (`ERR-SEC-10`). | Must |
| `FR-SEC-105` | The system shall emit `AnalyticsAuditReference` parity links for `MOD-18` exports, KPI approvals, and privacy-suppression alerts without duplicating analytics marts. | Must |

## 25. Business Rules

| Rule ID | Rule Name | Formal Rule Specification |
| :--- | :--- | :--- |
| `BR-SEC-001` | **Zero Credential Storage in `MOD-19`** | `MOD-19` shall never store plaintext passwords, password hashes, MFA secrets, private keys, or active bearer tokens; `MOD-01` and the secrets manager own credential custody. |
| `BR-SEC-002` | **Backend-Only Authorization Truth** | Every security, privacy, and audit endpoint shall enforce authentication, RBAC, RLS, and ownership checks server-side; frontend visibility is never trusted. |
| `BR-SEC-003` | **Prohibition of Shared Admin Accounts** | Every privileged and administrative actor shall authenticate under an individually attributable `MOD-01` identity; shared accounts are forbidden. |
| `BR-SEC-004` | **SysAdmin Governance Boundary** | `RL-S11` (System Administrator) shall not approve institutional policies, modify academic/financial records, approve security exceptions, or alter audit logs. |
| `BR-SEC-005` | **Mandatory MFA for Privileged & Security Roles** | All roles `RL-S01`–`RL-S12` and any `is_privileged = true` assignment shall require verified phishing-resistant or TOTP MFA prior to session activation. |
| `BR-SEC-006` | **Time-Bound Privileged Elevation** | No `PrivilegedAccessAssignment` may be granted without an `expires_at` timestamp (`<= 24h` standard JIT; `<= 2h` break-glass) and independent approval (`SoD-SEC-01`). |
| `BR-SEC-007` | **Mandatory Break-Glass Post-Use Review** | Every emergency break-glass session shall trigger immediate `CRITICAL` notification and complete a documented `RL-S06`/`RL-S09` review within `24` hours. |
| `BR-SEC-008` | **Zero Real PII in Non-Production** | Real `Tier 3` and `Tier 4` institutional records shall never be copied into development, staging, or automated test environments; synthetic fixtures only. |
| `BR-SEC-009` | **High-Water-Mark Classification** | Derived reports, bundles, or integrations inherit the highest `DataClassification` tier of all included data elements. |
| `BR-SEC-010` | **Single Central Audit Authority** | All MSU DI modules (`MOD-01`–`MOD-18`, `MOD-20`) shall publish audit events to `MOD-19`'s central contract rather than maintaining competing authoritative audit systems. |
| `BR-SEC-011` | **Append-Only Audit Immutability** | `audit.audit_events` and `audit.audit_integrity_records` shall prohibit `UPDATE` and `DELETE` operations at the database-role level; corrections are appended as new events. |
| `BR-SEC-012` | **Zero Secret or Full-Document Logging** | Automated log scrubbers shall strip passwords, tokens, API keys, and raw `Tier 4` document bodies before writing any `AuditEvent` or `SecurityEvent`. |
| `BR-SEC-013` | **Alert vs. Incident Separation** | Automated `SecurityAlert` items shall not be treated as confirmed security incidents until triaged and escalated via `Triage → Assigned` (`WF-SEC-06`). |
| `BR-SEC-014` | **Need-to-Know Incident Evidence Isolation** | Access to `IncidentEvidenceReference` payloads requires explicit `IncidentAssignment` on that incident (or `RL-S06` audit role); a security job title alone grants zero evidence access. |
| `BR-SEC-015` | **Mandatory Post-Incident Review (`SEV-1`/`SEV-2`)** | No `SEV-1` or `SEV-2` `SecurityIncident` may transition to `Closed` without a signed `IncidentReview` containing root cause and remediation links. |
| `BR-SEC-016` | **Authorized Test Environments Only** | Vulnerability scanning, penetration testing, and security verification shall target strictly project-owned synthetic environments or systems with explicit written authorization. |
| `BR-SEC-017` | **Retest Gate for High/Critical Vulnerabilities** | No `Critical` or `High` `VulnerabilityRecord` may be closed without documented verification evidence (`RETEST_PENDING → CLOSED`). |
| `BR-SEC-018` | **Time-Bound Dual-Approved Risk Exceptions** | `SecurityException` records shall not exceed `90` days, must specify compensating controls, and require dual approval (`RL-S01` + Domain Owner). |
| `BR-SEC-019` | **Legal-Hold Precedence on Deletion DSARs** | Statutory or academic retention obligations (`DataRetentionRule`) override user deletion requests, requiring a documented hold notice rather than silent refusal. |
| `BR-SEC-020` | **Fail-Closed Security Enforcement** | Authentication outages, revoked privileges, expired tokens, or security/privacy middleware failures shall fail closed (deny access with zero data leakage). |
| `BR-SEC-021` | **Dual-Authorized Production Restore** | Restoring production databases or audit archives from backup requires dual approval (`RL-S11` + `RL-S01`/`RL-S07`) and full audit logging. |
| `BR-SEC-022` | **Mandatory Integration Credential Rotation** | Third-party integration credentials shall rotate at least every `90` days and be revoked immediately upon contract expiry or suspected compromise. |
| `BR-SEC-023` | **Zero Offensive Payloads in Specs or Logs** | Exploit code, real attack payloads, and live credential artifacts are prohibited in documentation, ticket fields, and test fixtures. |
| `BR-SEC-024` | **Non-Repudiable Meta-Auditing** | Every audit log query, evidence download, and compliance export shall generate a meta-audit event attributable to the requesting actor. |
| `BR-SEC-025` | **Mandatory Legal Distinction** | Compliance reports shall explicitly distinguish verified technical control states from legal compliance determinations or external certifications. |

## 26. Roles and Permission Matrix

### 26.1 Security Roles (`12` Roles)

| Role ID | Role Name | Read | Create | Update | Approve | Investigate | Export | Admin | Restricted Actions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-S01` | **Security Administrator** | Policies, controls, risks, threats, reviews, metrics | Policies, controls, threat models, reviews | Policies, controls, risks | Policy versions, `SecurityException` (co-approver), restores (co-approver) | Incident oversight (no auto-evidence unless assigned) | Policy/control reports | Security module config | Cannot mutate `AuditEvent` (`SoD-SEC-03`); cannot self-approve own PAM (`SoD-SEC-01`). |
| `RL-S02` | **Security Operations Analyst** | `SecurityEvent`, `SecurityAlert`, scoped `AuditEvent` | Alerts, triage notes, incident reports | Alert status, triage fields | None | Assigned alerts & triage | None | None | Cannot close `SEV-1/2` incidents, modify policies, or access unassigned evidence. |
| `RL-S03` | **Privacy Officer** | Privacy inventory, purposes, consents, DSARs, PIAs, privacy incidents | PIAs, privacy purposes, notices | PIA status, DSAR decisions | PIAs, DSAR closures, `Tier 3/4` privacy sharing | Privacy breaches (assigned) | Privacy compliance reports | Privacy rules | Cannot mutate `AuditEvent` or bypass retention legal holds unilaterally. |
| `RL-S04` | **Data Protection Administrator** | Data assets, retention rules, DSAR queue | `DataAssetRegistry`, `PrivacyRequest` intake | Asset tags, DSAR processing steps | None | None | Anonymized DSAR status | Retention config | Cannot self-approve PIAs or close DSARs without `RL-S03`. |
| `RL-S05` | **Audit Administrator** | Audit pipeline health, categories, retention policies, `AuditIntegrityRecord` | Audit categories, retention policies | Pipeline config (non-destructive) | None | Audit pipeline failures | Pipeline health reports | Audit ingestion ops | Cannot `UPDATE`/`DELETE` `AuditEvent` (`BR-SEC-011`); cannot approve own access. |
| `RL-S06` | **Internal Auditor** | Read-only across ALL policies, controls, risks, incidents, evidence refs, `AuditEvent`, `AuditIntegrityRecord`, backups | None | None | Post-use break-glass review sign-off | Independent forensic read-only review | Hash-verified audit packs | None | Strictly read-only (`SoD-SEC-04`); zero create/update/delete/config rights. |
| `RL-S07` | **Incident Response Coordinator** | Incidents, alerts, assigned evidence, scoped `AuditEvent` | Incidents, assignments, response actions, reviews | Incident lifecycle states | Incident closure (`SEV-1/2` with `RL-S01`), emergency restore co-approval | Full assigned incident investigation | Authorized incident evidence packs | Incident playbooks | Zero access to unassigned confidential evidence; cannot alter `AuditEvent`. |
| `RL-S08` | **Vulnerability Management Officer** | Findings, vulnerabilities, threat models, remediations | Findings, vulnerabilities, `RemediationAction` | Assessment scores, retest status | Vulnerability closure (post-retest) | Vulnerability verification | Vulnerability posture reports | Scan connector config | Cannot self-approve `SecurityException` (`SoD-SEC-02`); never scans live MSU systems. |
| `RL-S09` | **Privileged Access Reviewer** | `PrivilegedAccessRequest`, assignments, `DataAccessReview` | Access review campaigns | Review findings | PAM requests, quarterly access recertifications, break-glass reviews | Access anomalies | Access review reports | None | Cannot request and approve own PAM (`SoD-SEC-01`); zero business-data access. |
| `RL-S10` | **Department Security Contact** | Own dept findings, remediations, training & access reviews | Remediation progress updates | Own dept remediation status | Dept access-review input | None | None | None | Strictly scoped to assigned `org_unit_id` (RLS); zero cross-dept visibility. |
| `RL-S11` | **System Administrator** | Infra health, `BackupSecurityRecord`, `RecoveryTestRecord`, monitoring heartbeat | Backup & recovery test records | Infra patching, backup schedules | None (initiates restore; requires co-approver) | Infra outages only | Backup health logs | DB/TLS/backup infra ops | Zero governance authority (`BR-SEC-004`), zero audit mutation (`SoD-SEC-05`), zero evidence access. |
| `RL-S12` | **Read-Only Security Viewer** | Aggregated `MET-SEC-01`–`14` summaries & published `Tier 1/2` policies | None | None | None | None | Approved summary PDF only | None | Zero access to raw alerts, incident evidence, vulnerabilities, or `AuditEvent`. |

### 26.2 Segregation of Duties (`SoD-SEC-01`–`SoD-SEC-06`)
1. **`SoD-SEC-01` (PAM Self-Approval Ban):** Requester of `PrivilegedAccessRequest` cannot approve their own request (`approver_id != requester_id`).
2. **`SoD-SEC-02` (Vulnerability Exception Dual Control):** `RL-S08` cannot self-approve `SecurityException`/`RiskAcceptance`; requires `RL-S01` + Domain Owner.
3. **`SoD-SEC-03` (Security Admin vs. Audit Integrity):** `RL-S01` and `RL-S05` cannot modify or delete persisted `AuditEvent` or `AuditIntegrityRecord` rows.
4. **`SoD-SEC-04` (Auditor Independence):** `RL-S06` (Internal Auditor) cannot simultaneously hold operational admin roles (`RL-S01`, `RL-S05`, `RL-S11`).
5. **`SoD-SEC-05` (SysAdmin vs. Evidence & Governance):** `RL-S11` cannot view `IncidentEvidenceReference`, approve restores unilaterally, or modify institutional policies.
6. **`SoD-SEC-06` (Privacy Execution vs. Closure):** `RL-S04` processes DSAR operations, while `RL-S03` independently verifies and closes `PrivacyRequest` and `PrivacyImpactAssessment`.

### 26.3 Core Security Workflows (`24` Workflows `WF-SEC-01`–`WF-SEC-24`)
- **`WF-SEC-01`** JIT Privileged Access Request, `RL-S09` Approval & Auto-Expiry.
- **`WF-SEC-02`** Emergency Break-Glass Elevation (`<= 2h`) & Mandatory 24h Post-Use Review.
- **`WF-SEC-03`** Quarterly `DataAccessReview` Campaign & Uncertified Role Revocation.
- **`WF-SEC-04`** `SecurityPolicy` Drafting, Review, Versioning & Publication.
- **`WF-SEC-05`** Automated `SecurityEvent` Ingestion & `SecurityAlertRule` Evaluation.
- **`WF-SEC-06`** Security Alert Triage (`NEW → FALSE_POSITIVE` or `ESCALATED_TO_INCIDENT`).
- **`WF-SEC-07`** Incident Intake, Severity Classification & Investigator Assignment (`Reported → Assigned`).
- **`WF-SEC-08`** Incident Investigation & Need-to-Know Evidence Preservation (`Investigating`).
- **`WF-SEC-09`** Defensive Containment & Verified Clean Recovery (`Containment → Recovery`).
- **`WF-SEC-10`** Post-Incident Review, Closure & Justified Reopening (`Review → Closed`).
- **`WF-SEC-11`** Vulnerability Registration & CVSS + Institutional Risk Assessment.
- **`WF-SEC-12`** Remediation Assignment, SLA Tracking, Retest Verification & Closure.
- **`WF-SEC-13`** Time-Bound `SecurityException` (`<= 90d`) & Dual-Approved `RiskAcceptance`.
- **`WF-SEC-14`** STRIDE `ThreatModel` Creation, Trust-Boundary Mapping & Control Linkage.
- **`WF-SEC-15`** SSDLC Pre-Release `SecurityReview` & Release-Readiness Gate.
- **`WF-SEC-16`** `PrivacyPurpose` & `DataAssetRegistry` Registration & Classification Review.
- **`WF-SEC-17`** `PrivacyConsentReference` Capture & Withdrawal Propagation.
- **`WF-SEC-18`** `PrivacyRequest` (DSAR) Identity Verification, Legal-Hold Check & `RL-S03` Closure.
- **`WF-SEC-19`** `PrivacyImpactAssessment` (PIA) Review & Sign-Off.
- **`WF-SEC-20`** Centralized `AuditEvent` Ingestion, PII Scrubbing & SHA-256 Hash-Chain Sealing.
- **`WF-SEC-21`** Automated `AuditIntegrityRecord` Verification & `SEV-1` Tamper Escalation.
- **`WF-SEC-22`** Encrypted Backup Verification & Quarterly `RecoveryTestRecord` Drill.
- **`WF-SEC-23`** `ThirdPartyIntegration` Security Assessment, Credential Rotation & Kill-Switch Revocation.
- **`WF-SEC-24`** `MET-SEC-01`–`14` Security Metric Computation & Anonymized `MOD-18` Publication.

## 27. Security Data Model

### 27.1 Conceptual ER Diagram

```mermaid
erDiagram
    SecurityPolicy ||--o{ SecurityPolicyVersion : "versions"
    SecurityPolicyVersion ||--o{ SecurityControlMapping : "maps"
    SecurityControl ||--o{ SecurityControlMapping : "mapped_by"
    ThreatModel ||--o{ ThreatScenario : "contains"
    SecurityAssetReference ||--o{ ThreatScenario : "targeted_by"
    TrustBoundary ||--o{ ThreatScenario : "crosses"
    SecurityRisk ||--o{ SecurityRiskAssessment : "assessed_by"
    SecurityFinding ||--o| VulnerabilityRecord : "links"
    VulnerabilityRecord ||--o{ VulnerabilityAssessment : "scored_by"
    VulnerabilityRecord ||--o{ RemediationAction : "fixed_by"
    VulnerabilityRecord ||--o{ SecurityException : "excepted_by"
    SecurityException ||--o| RiskAcceptance : "accepted_by"
    SecurityEventSource ||--o{ SecurityEvent : "emits"
    SecurityAlertRule ||--o{ SecurityAlert : "triggers"
    SecurityAlert ||--o| SecurityIncident : "escalates_to"
    SecurityIncident ||--o{ IncidentEvent : "logs"
    SecurityIncident ||--o{ IncidentAssignment : "assigns"
    SecurityIncident ||--o{ IncidentEvidenceReference : "preserves"
    SecurityIncident ||--o{ IncidentResponseAction : "executes"
    SecurityIncident ||--o| IncidentReview : "reviewed_by"
    AuditEventCategory ||--o{ AuditEvent : "categorizes"
    AuditIntegrityRecord ||--o{ AuditEvent : "seals"
    AuditRetentionPolicy ||--o{ AuditEventCategory : "governs"
    DataClassification ||--o{ DataAssetRegistry : "classifies"
    DataRetentionRule ||--o{ DataAssetRegistry : "retains"
    PrivacyPurpose ||--o{ PrivacyConsentReference : "governs"
    DataAssetRegistry ||--o{ PrivacyImpactAssessment : "evaluated_by"
    PrivilegedAccessRequest ||--o| PrivilegedAccessAssignment : "grants"
    ThirdPartyIntegration ||--o{ IntegrationSecurityAssessment : "assessed_by"
    BackupSecurityRecord ||--o{ RecoveryTestRecord : "verified_by"
```

### 27.2 Schema Isolation, Indexing & Retention
- **Logical Schemas:** `security` (policies, risks, findings, incidents, privacy, PAM, integrations, backups) and `audit` (append-only `AuditEvent` and `AuditIntegrityRecord` with `INSERT`-only writer role).
- **Indexing:** Composite B-Tree indexes on `(occurred_at_utc, source_module, category_code)`, `(actor_id, occurred_at_utc)`, and `(correlation_id)` for `AuditEvent`; `(status, severity, detected_at_utc)` for `SecurityIncident`; `(status, due_date)` for `RemediationAction`; BRIN indexes on append-only timestamps in PostgreSQL (B-Tree fallback in SQLite).
- **Retention & Archival:** `AuditEvent` (`>= 180d` hot + `7y` WORM archive), `SecurityIncident` & `IncidentEvidenceReference` (`7y`), `PrivacyConsentReference` & `PrivacyRequest` (`7y` post-closure), `VulnerabilityRecord` (`5y`), `BackupSecurityRecord` (`3y`).

## 28. Entity Definitions

All `46` conceptual entities reside in `security` or `audit` schemas without duplicating `MOD-01` credentials or operational business records.

| # | Entity Name | Purpose | Primary Key | Important Attributes | Relationships | Constraints | Data Class | Lifecycle Status | Audit Req |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `SecurityPolicy` | Master security/privacy policy registry. | `policy_id` (UUID) | `policy_code`, `title`, `domain`, `owner_role`, `review_cycle_days` | 1:N `SecurityPolicyVersion` | Unique `policy_code` | `Tier 2` | `DRAFT`/`ACTIVE`/`RETIRED` | Full CRUD audit |
| 2 | `SecurityPolicyVersion` | Immutable versioned policy text & effective dates. | `policy_ver_id` (UUID) | `policy_id`, `version`, `content_hash`, `effective_from`, `approved_by` | N:1 `SecurityPolicy`, 1:N `SecurityControlMapping` | Unique `(policy_id, version)` | `Tier 2` | `DRAFT`/`APPROVED`/`ACTIVE`/`SUPERSEDED` | Approval audit |
| 3 | `SecurityControl` | Measurable defensive control (`CTL-SEC-*`). | `control_id` (VARCHAR) | `control_name`, `control_type`, `enforcement_layer`, `verification_method`, `owner_role` | 1:N `SecurityControlMapping` | Pattern `^CTL-SEC-\d{3}$` | `Tier 2` | `PLANNED`/`IMPLEMENTED`/`VERIFIED`/`DEPRECATED` | Change audit |
| 4 | `SecurityControlMapping` | Maps controls to policies & external standards. | `mapping_id` (UUID) | `control_id`, `policy_ver_id`, `framework_name`, `framework_ref` | N:1 `SecurityControl`, N:1 `SecurityPolicyVersion` | Unique `(control_id, framework_name, framework_ref)` | `Tier 2` | `ACTIVE` | Config audit |
| 5 | `SecurityRisk` | Institutional cybersecurity/privacy risk entry. | `risk_id` (UUID) | `risk_code`, `title`, `asset_ref_id`, `owner_role`, `inherent_score`, `residual_score` | 1:N `SecurityRiskAssessment` | Unique `risk_code` | `Tier 3` | `OPEN`/`MITIGATED`/`ACCEPTED`/`CLOSED` | Risk audit |
| 6 | `SecurityRiskAssessment` | Point-in-time risk scoring evaluation. | `risk_assess_id` (UUID) | `risk_id`, `likelihood`, `impact`, `exposure`, `compensating_controls`, `assessed_by`, `assessed_at` | N:1 `SecurityRisk` | Append-only history | `Tier 3` | `RECORDED` | Immutable log |
| 7 | `ThreatModel` | System or module STRIDE threat model record. | `threat_model_id` (UUID) | `model_code`, `scope_module`, `version`, `reviewed_by`, `reviewed_at` | 1:N `ThreatScenario` | Unique `(model_code, version)` | `Tier 3` | `DRAFT`/`APPROVED`/`SUPERSEDED` | Review audit |
| 8 | `ThreatScenario` | Individual STRIDE defensive threat scenario. | `threat_id` (VARCHAR) | `threat_model_id`, `asset_ref_id`, `boundary_id`, `stride_category`, `mitigation_summary`, `residual_risk` | N:1 `ThreatModel`, N:1 `SecurityAssetReference`, N:1 `TrustBoundary` | Zero exploit payloads (`BR-SEC-023`) | `Tier 3` | `OPEN`/`MITIGATED`/`ACCEPTED` | Change audit |
| 9 | `SecurityAssetReference` | Logical reference to protected MSU DI asset. | `asset_ref_id` (UUID) | `asset_code`, `module_code`, `asset_type`, `classification_id`, `criticality` | N:1 `DataClassification`, 1:N `ThreatScenario` | Unique `asset_code` | `Tier 2` | `ACTIVE`/`RETIRED` | Asset audit |
| 10 | `TrustBoundary` | Named architectural trust boundary. | `boundary_id` (UUID) | `boundary_code`, `from_zone`, `to_zone`, `enforcement_controls` | 1:N `ThreatScenario` | Unique `boundary_code` | `Tier 2` | `ACTIVE` | Config audit |
| 11 | `SecurityFinding` | Security defect from review, SAST, SCA, or test. | `finding_id` (UUID) | `finding_code`, `source_type`, `module_code`, `severity`, `summary`, `detected_at` | 1:0..1 `VulnerabilityRecord` | Authorized test env only (`BR-SEC-016`) | `Tier 3` | `OPEN`/`VALIDATED`/`DISMISSED`/`CLOSED` | Finding audit |
| 12 | `VulnerabilityRecord` | Confirmed trackable vulnerability. | `vuln_id` (UUID) | `vuln_code`, `finding_id`, `cve_or_cwe`, `component_ref`, `cvss_score`, `business_risk_tier`, `due_date` | N:1 `SecurityFinding`, 1:N `VulnerabilityAssessment`, 1:N `RemediationAction`, 1:N `SecurityException` | Unique `vuln_code` | `Tier 3` | `REGISTERED`/`ASSESSED`/`IN_REMEDIATION`/`RETEST_PENDING`/`CLOSED` | Lifecycle audit |
| 13 | `VulnerabilityAssessment` | Combined CVSS + institutional risk score. | `vuln_assess_id` (UUID) | `vuln_id`, `cvss_vector`, `data_sensitivity`, `exposure_factor`, `final_risk_tier`, `assessed_by` | N:1 `VulnerabilityRecord` | Append-only | `Tier 3` | `RECORDED` | Audit log |
| 14 | `RemediationAction` | Concrete fix task & retest evidence for a vulnerability. | `remediation_id` (UUID) | `vuln_id`, `owner_id`, `target_date`, `patch_ref`, `retest_evidence_ref`, `verified_by` | N:1 `VulnerabilityRecord` | Retest required for `High`/`Critical` (`BR-SEC-017`) | `Tier 3` | `ASSIGNED`/`IN_PROGRESS`/`RETEST_PENDING`/`VERIFIED` | Remediation audit |
| 15 | `SecurityException` | Time-bound exception to a policy or SLA. | `exception_id` (UUID) | `vuln_id`, `policy_id`, `compensating_controls`, `expires_at`, `requested_by` | N:1 `VulnerabilityRecord`, 1:0..1 `RiskAcceptance` | `expires_at <= 90 days` (`BR-SEC-018`) | `Tier 3` | `PENDING`/`APPROVED`/`EXPIRED`/`REVOKED` | Dual-approval audit |
| 16 | `RiskAcceptance` | Formal dual sign-off accepting residual risk. | `acceptance_id` (UUID) | `exception_id`, `sec_approver_id`, `owner_approver_id`, `rationale`, `accepted_at` | 1:1 `SecurityException` | `sec_approver_id != owner_approver_id != requester_id` | `Tier 3` | `ACTIVE`/`EXPIRED` | Immutable audit |
| 17 | `SecurityIncident` | Central security or privacy incident record. | `incident_id` (UUID) | `incident_code`, `category`, `severity`, `affected_module`, `is_privacy_breach`, `detected_at_utc`, `status`, `reg_clock_deadline` | 1:N `IncidentEvent`, `IncidentAssignment`, `IncidentEvidenceReference`, `IncidentResponseAction`, 1:0..1 `IncidentReview` | Strict 8-state machine | `Tier 4` | `Reported`..`Closed` (8 states) | Full lifecycle audit |
| 18 | `IncidentEvent` | Chronological immutable entry in incident timeline. | `inc_event_id` (UUID) | `incident_id`, `event_type`, `actor_id`, `summary`, `occurred_at_utc` | N:1 `SecurityIncident` | Append-only | `Tier 4` | `RECORDED` | Immutable log |
| 19 | `IncidentAssignment` | Need-to-know investigator authorization on an incident. | `assignment_id` (UUID) | `incident_id`, `assignee_id`, `assignee_role`, `evidence_access_granted`, `assigned_by`, `revoked_at` | N:1 `SecurityIncident` | Governs evidence ACL (`BR-SEC-014`) | `Tier 4` | `ACTIVE`/`REVOKED` | Access audit |
| 20 | `IncidentEvidenceReference` | Hash-verified pointer to isolated forensic evidence. | `evidence_id` (UUID) | `incident_id`, `storage_uri`, `sha256_digest`, `evidence_type`, `collected_by`, `collected_at_utc` | N:1 `SecurityIncident` | Append-only; zero unrestricted reads | `Tier 4` | `PRESERVED`/`ARCHIVED` | Chain-of-custody audit |
| 21 | `IncidentResponseAction` | Defensive containment/recovery action item. | `resp_action_id` (UUID) | `incident_id`, `phase`, `action_summary`, `owner_id`, `executed_at_utc`, `verified` | N:1 `SecurityIncident` | `phase` in `CONTAINMENT`/`RECOVERY` | `Tier 4` | `PLANNED`/`EXECUTED`/`VERIFIED` | Action audit |
| 22 | `IncidentReview` | Post-incident root cause & lessons learned. | `inc_review_id` (UUID) | `incident_id`, `root_cause`, `lessons_learned`, `followup_finding_ids`, `signed_by`, `signed_at` | 1:1 `SecurityIncident` | Mandatory for `SEV-1`/`SEV-2` (`BR-SEC-015`) | `Tier 3` | `DRAFT`/`SIGNED` | Closure audit |
| 23 | `SecurityAlertRule` | Declarative detection rule (`MON-SEC-*`). | `alert_rule_id` (UUID) | `rule_code`, `event_sources`, `condition_expr`, `severity`, `cooldown_sec`, `owner_role` | 1:N `SecurityAlert` | Unique `rule_code` | `Tier 2` | `ACTIVE`/`PAUSED`/`RETIRED` | Rule change audit |
| 24 | `SecurityAlert` | Triaged alert generated from `SecurityEvent`. | `alert_id` (UUID) | `alert_rule_id`, `severity`, `trigger_event_ids`, `status`, `triaged_by`, `incident_id` | N:1 `SecurityAlertRule`, 0..1 `SecurityIncident` | Distinct from confirmed incident (`BR-SEC-013`) | `Tier 3` | `NEW`/`TRIAGING`/`FALSE_POSITIVE`/`ESCALATED_TO_INCIDENT`/`CLOSED` | Triage audit |
| 25 | `SecurityEvent` | Raw normalized security telemetry event. | `sec_event_id` (UUID) | `source_id`, `event_type`, `actor_id`, `ip_hash`, `sanitized_payload`, `occurred_at_utc` | N:1 `SecurityEventSource` | Scrubbed of secrets/PII (`BR-SEC-012`) | `Tier 3` | `INGESTED` | Append-only |
| 26 | `SecurityEventSource` | Registered trusted telemetry emitter. | `source_id` (UUID) | `module_code`, `emitter_name`, `auth_key_ref`, `heartbeat_at_utc`, `enabled` | 1:N `SecurityEvent` | Unique `(module_code, emitter_name)` | `Tier 2` | `ACTIVE`/`PAUSED` | Config audit |
| 27 | `AuditEvent` | Central immutable institutional audit record (`audit` schema). | `audit_event_id` (UUIDv7) | `occurred_at_utc`, `source_module`, `category_code`, `actor_id`, `target_resource`, `action_type`, `result_status`, `correlation_id`, `is_privileged_action`, `integrity_batch_id` | N:1 `AuditEventCategory`, N:1 `AuditIntegrityRecord` | `INSERT`-only DB role (`BR-SEC-011`); scrubbed metadata | `Tier 3` | `RECORDED`/`SEALED`/`ARCHIVED` | Self-verifying chain |
| 28 | `AuditEventCategory` | Controlled taxonomy of auditable actions. | `category_code` (VARCHAR) | `category_name`, `default_retention_id`, `mandatory_flag` | 1:N `AuditEvent`, N:1 `AuditRetentionPolicy` | Unique `category_code` | `Tier 1` | `ACTIVE` | Config audit |
| 29 | `AuditIntegrityRecord` | Cryptographic SHA-256 hash-chain seal for an audit batch. | `integrity_batch_id` (UUID) | `seq_number`, `prev_batch_hash`, `batch_hash`, `event_count`, `sealed_at_utc`, `last_verified_at_utc` | 1:N `AuditEvent` | Monotonic `seq_number`; `INSERT`-only | `Tier 3` | `SEALED`/`VERIFIED`/`TAMPER_ALERT` | Immutable proof |
| 30 | `AuditRetentionPolicy` | Hot & cold WORM retention durations for audit logs. | `audit_ret_id` (UUID) | `policy_code`, `hot_days`, `cold_archive_days`, `worm_enabled` | 1:N `AuditEventCategory` | `hot_days >= 180` (CERT-In alignment) | `Tier 2` | `ACTIVE`/`SUPERSEDED` | Policy audit |
| 31 | `DataClassification` | Canonical 4-tier classification definition (`Tier 1`–`4`). | `classification_id` (UUID) | `tier_code`, `tier_rank`, `encryption_req`, `export_rule`, `rag_allowed` | 1:N `DataAssetRegistry`, `SecurityAssetReference` | Unique `tier_code`; `tier_rank` in `1..4` | `Tier 1` | `ACTIVE` | Policy audit |
| 32 | `DataAssetRegistry` | Personal & sensitive data inventory across modules. | `data_asset_id` (UUID) | `module_code`, `entity_name`, `field_group`, `classification_id`, `retention_rule_id`, `owner_role` | N:1 `DataClassification`, N:1 `DataRetentionRule`, 1:N `PrivacyImpactAssessment` | Unique `(module_code, entity_name, field_group)` | `Tier 2` | `ACTIVE`/`ARCHIVED` | Inventory audit |
| 33 | `PrivacyPurpose` | Registry of approved personal-data processing purposes. | `purpose_id` (UUID) | `purpose_code`, `description`, `legal_basis_category`, `permitted_modules`, `consent_required` | 1:N `PrivacyConsentReference` | Unique `purpose_code` | `Tier 1` | `ACTIVE`/`RETIRED` | Governance audit |
| 34 | `PrivacyConsentReference` | Versioned consent grant/withdrawal proof. | `consent_ref_id` (UUID) | `actor_id`, `purpose_id`, `notice_version`, `consent_state`, `recorded_at_utc`, `withdrawn_at_utc` | N:1 `PrivacyPurpose` | Append-only state history | `Tier 3` | `GRANTED`/`WITHDRAWN`/`EXPIRED` | Privacy audit |
| 35 | `PrivacyRequest` | Data Principal DSAR (Access/Correction/Export/Deletion). | `privacy_req_id` (UUID) | `requester_id`, `request_type`, `identity_verified`, `legal_hold_applied`, `due_date`, `closed_by` | Logical ref to `DataAssetRegistry` | `RL-S03` closure required (`SoD-SEC-06`) | `Tier 3` | `SUBMITTED`/`VERIFIED`/`IN_PROGRESS`/`HOLD_NOTICED`/`CLOSED` | DSAR audit |
| 36 | `PrivacyImpactAssessment` | Pre-launch privacy risk assessment. | `pia_id` (UUID) | `pia_code`, `data_asset_id`, `risk_summary`, `mitigations`, `approved_by`, `approved_at` | N:1 `DataAssetRegistry` | `RL-S03` sign-off required | `Tier 3` | `DRAFT`/`IN_REVIEW`/`APPROVED`/`SUPERSEDED` | Approval audit |
| 37 | `DataRetentionRule` | Domain data retention & secure disposal schedule. | `retention_rule_id` (UUID) | `rule_code`, `retention_days`, `statutory_hold_capable`, `disposal_method` | 1:N `DataAssetRegistry` | `retention_days >= 30` | `Tier 2` | `ACTIVE`/`SUPERSEDED` | Policy audit |
| 38 | `DataAccessReview` | Periodic access recertification campaign & results. | `access_review_id` (UUID) | `campaign_code`, `scope_module`, `reviewer_id`, `accounts_reviewed`, `accounts_revoked`, `completed_at` | Logical ref to `MOD-01` roles | Quarterly cadence target | `Tier 3` | `OPEN`/`IN_PROGRESS`/`COMPLETED` | Review audit |
| 39 | `PrivilegedAccessRequest` | JIT or break-glass privileged elevation request. | `pam_req_id` (UUID) | `requester_id`, `target_role`, `is_break_glass`, `justification`, `requested_hours`, `incident_id` | 1:0..1 `PrivilegedAccessAssignment` | `requested_hours <= 24` (`<= 2` break-glass) | `Tier 3` | `REQUESTED`/`APPROVED`/`REJECTED`/`BREAK_GLASS_ACTIVE` | PAM audit |
| 40 | `PrivilegedAccessAssignment` | Active time-bound privileged session grant. | `pam_assign_id` (UUID) | `pam_req_id`, `approver_id`, `granted_at_utc`, `expires_at_utc`, `revoked_at_utc`, `post_review_signed_by` | 1:1 `PrivilegedAccessRequest` | `approver_id != requester_id` (`SoD-SEC-01`) | `Tier 3` | `ACTIVE`/`EXPIRED`/`REVOKED`/`CLOSED` | Immutable PAM log |
| 41 | `SecurityReview` | SSDLC architecture, config, or release-readiness review. | `sec_review_id` (UUID) | `review_code`, `review_type`, `target_module`, `checklist_passed`, `reviewer_id`, `reviewed_at` | Logical ref to `SecurityFinding` | Required pre-release | `Tier 2` | `OPEN`/`PASSED`/`FAILED` | Review audit |
| 42 | `ThirdPartyIntegration` | Registry of external/third-party integrations. | `integration_id` (UUID) | `integration_code`, `vendor_name`, `owner_role`, `classification_id`, `auth_method`, `cred_rotated_at`, `expires_at` | N:1 `DataClassification`, 1:N `IntegrationSecurityAssessment` | Unique `integration_code`; zero raw secrets | `Tier 3` | `REGISTERED`/`ACTIVE`/`SUSPENDED`/`REVOKED` | Integration audit |
| 43 | `IntegrationSecurityAssessment` | Pre-activation vendor/integration risk review. | `int_assess_id` (UUID) | `integration_id`, `risk_rating`, `data_minimization_ok`, `approved_by`, `valid_until` | N:1 `ThirdPartyIntegration` | Mandatory before `ACTIVE` | `Tier 3` | `DRAFT`/`APPROVED`/`EXPIRED` | Approval audit |
| 44 | `BackupSecurityRecord` | Metadata verifying encrypted WORM backup execution. | `backup_rec_id` (UUID) | `target_schema`, `backup_type`, `encrypted`, `worm_locked`, `offsite_verified`, `sha256_digest`, `created_at_utc` | 1:N `RecoveryTestRecord` | `encrypted == true` mandatory | `Tier 3` | `VERIFIED`/`FAILED` | Ops & audit log |
| 45 | `RecoveryTestRecord` | Quarterly restore-drill & RPO/RTO verification record. | `rec_test_id` (UUID) | `backup_rec_id`, `measured_rpo_min`, `measured_rto_min`, `rbac_verified_post_restore`, `executed_by`, `tested_at_utc` | N:1 `BackupSecurityRecord` | Isolated synthetic env only | `Tier 3` | `PASSED`/`FAILED` | Assurance audit |
| 46 | `SecurityTrainingRecord` | Staff & privileged-user security awareness tracking. | `training_rec_id` (UUID) | `actor_id`, `org_unit_id`, `curriculum_code`, `completed_at`, `valid_until` | Logical ref to `MOD-01`/`MOD-08` | Non-sensitive completion metadata | `Tier 2` | `CURRENT`/`EXPIRED` | Compliance log |

## 29. Security API Specification

All `50` endpoints are versioned under `/api/v1/security/*`, enforce TLS 1.3, JWT+MFA (where privileged), RBAC/RLS/ownership, pagination (`page_size <= 100`), rate limits, idempotency keys on event ingestion, and RFC 9457 error responses. Zero raw credentials or unrestricted evidence payloads are ever returned.

| # | Method | Endpoint Path | Purpose | Required Role(s) | Key Params / Body | Response Structure | Validation & Security / Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/security/policies` | Create new `SecurityPolicy` | `RL-S01` | `policy_code`, `title`, `domain`, `owner_role` | `201` `SecurityPolicy` | Unique code; `AuditEvent` |
| 2 | `GET` | `/api/v1/security/policies` | List security policies | `RL-S01`–`RL-S12` | `domain`, `status`, `page`, `page_size` | `200` paginated policies | Classification-filtered |
| 3 | `POST` | `/api/v1/security/policies/{policy_id}/versions` | Draft or approve a `SecurityPolicyVersion` | `RL-S01` | `version`, `content_hash`, `effective_from` | `201` policy version | Immutable once `ACTIVE`; audit |
| 4 | `POST` | `/api/v1/security/controls` | Register `SecurityControl` (`CTL-SEC-*`) | `RL-S01` | `control_id`, `control_name`, `control_type`, `owner_role` | `201` `SecurityControl` | Regex `^CTL-SEC-\d{3}$`; audit |
| 5 | `GET` | `/api/v1/security/controls` | List security controls & verification status | `RL-S01`, `RL-S06`, `RL-S08`, `RL-S12` | `status`, `framework_name`, `page` | `200` paginated controls | Read-only |
| 6 | `POST` | `/api/v1/security/controls/{control_id}/mappings` | Map control to policy & external standard | `RL-S01` | `policy_ver_id`, `framework_name`, `framework_ref` | `201` `SecurityControlMapping` | Unique mapping; audit |
| 7 | `POST` | `/api/v1/security/risks` | Register `SecurityRisk` | `RL-S01`, `RL-S03`, `RL-S08` | `risk_code`, `title`, `asset_ref_id`, `owner_role` | `201` `SecurityRisk` | Valid asset ref; audit |
| 8 | `GET` | `/api/v1/security/risks` | Query institutional security risk register | `RL-S01`, `RL-S03`, `RL-S06`, `RL-S08` | `status`, `min_residual_score`, `page` | `200` paginated risks | `Tier 3` role check |
| 9 | `POST` | `/api/v1/security/risks/{risk_id}/assessments` | Record point-in-time `SecurityRiskAssessment` | `RL-S01`, `RL-S08` | `likelihood`, `impact`, `exposure`, `compensating_controls` | `201` assessment | Append-only; audit |
| 10 | `POST` | `/api/v1/security/threat-models` | Create versioned STRIDE `ThreatModel` | `RL-S01`, `RL-S08` | `model_code`, `scope_module`, `version` | `201` `ThreatModel` | Unique `(code, version)`; audit |
| 11 | `POST` | `/api/v1/security/threat-models/{model_id}/scenarios` | Add defensive `ThreatScenario` | `RL-S01`, `RL-S08` | `asset_ref_id`, `boundary_id`, `stride_category`, `mitigation_summary` | `201` `ThreatScenario` | Rejects exploit payloads; audit |
| 12 | `GET` | `/api/v1/security/threat-models/{model_id}` | Retrieve threat model & STRIDE scenarios | `RL-S01`, `RL-S06`, `RL-S08` | `model_id` | `200` model + scenarios | `Tier 3` check |
| 13 | `POST` | `/api/v1/security/findings` | Register `SecurityFinding` from scan/review | `RL-S01`, `RL-S08` | `source_type`, `module_code`, `severity`, `summary` | `201` `SecurityFinding` | Synthetic/authorized env flag required |
| 14 | `GET` | `/api/v1/security/findings` | Search security findings | `RL-S01`, `RL-S06`, `RL-S08`, `RL-S10` | `module_code`, `severity`, `status`, `page` | `200` paginated findings | RLS for `RL-S10` (own dept) |
| 15 | `POST` | `/api/v1/security/vulnerabilities` | Create confirmed `VulnerabilityRecord` | `RL-S08` | `finding_id`, `cve_or_cwe`, `component_ref`, `cvss_score`, `business_risk_tier` | `201` `VulnerabilityRecord` | Computes SLA `due_date`; audit |
| 16 | `GET` | `/api/v1/security/vulnerabilities` | List vulnerabilities by risk tier & SLA | `RL-S01`, `RL-S06`, `RL-S08`, `RL-S10` | `business_risk_tier`, `status`, `overdue`, `page` | `200` paginated vulns | RLS for `RL-S10` |
| 17 | `POST` | `/api/v1/security/vulnerabilities/{vuln_id}/remediations` | Assign or update `RemediationAction` & retest ref | `RL-S08`, `RL-S10` | `owner_id`, `patch_ref`, `retest_evidence_ref` | `201` remediation | Retest gate for `High`/`Critical`; audit |
| 18 | `POST` | `/api/v1/security/vulnerabilities/{vuln_id}/exceptions` | Request time-bound `SecurityException` (`<= 90d`) | `RL-S08`, Domain Owner | `compensating_controls`, `expires_at`, `justification` | `201` `SecurityException` | Enforces `<= 90d`; audit |
| 19 | `POST` | `/api/v1/security/exceptions/{exception_id}/accept` | Record dual-approved `RiskAcceptance` | `RL-S01`, Domain Owner | `decision`, `rationale` | `200` `RiskAcceptance` | Enforces `SoD-SEC-02`; audit |
| 20 | `POST` | `/api/v1/security/incidents` | Report new `SecurityIncident` (`Reported`) | Any AuthN user / `RL-S02` | `category`, `affected_module`, `summary`, `is_privacy_breach` | `201` `SecurityIncident` | Sanitizes input; notifies `RL-S07`/`RL-S03` |
| 21 | `GET` | `/api/v1/security/incidents` | List incidents by state & severity | `RL-S01`, `RL-S02`, `RL-S03` (privacy), `RL-S06`, `RL-S07` | `status`, `severity`, `category`, `page` | `200` paginated summaries | Strips restricted evidence URIs |
| 22 | `PATCH` | `/api/v1/security/incidents/{incident_id}/status` | Transition incident state (`8`-state machine) | `RL-S02` (triage), `RL-S07`, `RL-S01` | `new_status`, `rationale` | `200` updated incident | Validates transitions & `IncidentReview` gate; audit |
| 23 | `POST` | `/api/v1/security/incidents/{incident_id}/assignments` | Assign need-to-know investigator (`IncidentAssignment`) | `RL-S07` | `assignee_id`, `evidence_access_granted` | `201` assignment | Governs evidence ACL (`BR-SEC-014`); audit |
| 24 | `POST` | `/api/v1/security/incidents/{incident_id}/actions` | Log containment/recovery `IncidentResponseAction` | Assigned Investigator, `RL-S07` | `phase`, `action_summary`, `verified` | `201` response action | Append-only timeline link; audit |
| 25 | `POST` | `/api/v1/security/incidents/{incident_id}/evidence` | Register hash-verified `IncidentEvidenceReference` | Assigned Investigator, `RL-S07` | `storage_uri`, `sha256_digest`, `evidence_type` | `201` evidence ref | SHA-256 format check; malware hook; audit |
| 26 | `GET` | `/api/v1/security/incidents/{incident_id}/evidence` | List evidence refs for an assigned incident | Assigned Investigator, `RL-S06`, `RL-S07` | `incident_id` | `200` evidence refs | Strict `IncidentAssignment` IDOR check (`BR-SEC-014`); meta-audit |
| 27 | `POST` | `/api/v1/security/incidents/{incident_id}/review` | Submit & sign post-incident `IncidentReview` | `RL-S07`, `RL-S01` | `root_cause`, `lessons_learned`, `followup_finding_ids` | `201` review | Mandatory before `SEV-1/2` closure; audit |
| 28 | `POST` | `/api/v1/security/events` | Ingest normalized `SecurityEvent` (internal emitters) | Registered `SecurityEventSource` | `idempotency_key`, `event_type`, `sanitized_payload` | `202` accepted | mTLS/service-token auth; PII scrubber |
| 29 | `GET` | `/api/v1/security/alerts` | List & filter `SecurityAlert` triage queue | `RL-S01`, `RL-S02`, `RL-S06`, `RL-S07` | `status`, `severity`, `rule_code`, `page` | `200` paginated alerts | Date-bounded; rate-limited |
| 30 | `PATCH` | `/api/v1/security/alerts/{alert_id}/triage` | Triage alert (`FALSE_POSITIVE` or escalate) | `RL-S02`, `RL-S07` | `status`, `triage_note`, `incident_id` | `200` updated alert | Audit log |
| 31 | `POST` | `/api/v1/security/alert-rules` | Create or update `SecurityAlertRule` | `RL-S01` | `rule_code`, `event_sources`, `condition_expr`, `severity` | `201` alert rule | Safe expression validation; audit |
| 32 | `POST` | `/api/v1/security/audit-events` | Central `AuditEvent` ingestion endpoint | Registered Module Emitters (`MOD-01`–`20`) | `audit_event_id`, `source_module`, `category_code`, `actor_id`, `action_type`, `correlation_id` | `202` accepted | Idempotent by `audit_event_id`; secret scrubber; `INSERT`-only |
| 33 | `GET` | `/api/v1/security/audit-events/search` | Controlled search of central `AuditEvent` store | `RL-S05`, `RL-S06`, scoped `RL-S02`/`RL-S07` | `from_utc`, `to_utc`, `source_module`, `actor_id`, `category_code`, `page` | `200` paginated events | Date range `<= 90d`; logs meta-audit (`BR-SEC-024`) |
| 34 | `GET` | `/api/v1/security/audit-integrity/verify` | Trigger or inspect `AuditIntegrityRecord` chain check | `RL-S05`, `RL-S06`, `RL-S01` | `from_seq`, `to_seq` | `200` verification proof | Fires `SEV-1` if mismatch; meta-audit |
| 35 | `POST` | `/api/v1/security/audit-events/export` | Generate hash-verified audit evidence export | `RL-S06` | `from_utc`, `to_utc`, `filters`, `justification` | `202` export job | Watermarked + SHA-256 + meta-audit |
| 36 | `GET` | `/api/v1/security/classifications` | List canonical 4-tier `DataClassification` rules | Authenticated internal services / `RL-S01`–`12` | None | `200` tier definitions | Read-only reference |
| 37 | `POST` | `/api/v1/security/privacy/assets` | Register `DataAssetRegistry` personal-data entry | `RL-S03`, `RL-S04` | `module_code`, `entity_name`, `classification_id`, `retention_rule_id` | `201` data asset | Unique key; audit |
| 38 | `POST` | `/api/v1/security/privacy/consents` | Record `PrivacyConsentReference` grant/withdrawal | `MOD-01`–`16`, `RL-S04` | `actor_id`, `purpose_id`, `notice_version`, `consent_state` | `201` consent ref | Append-only state; audit |
| 39 | `POST` | `/api/v1/security/privacy/requests` | Submit `PrivacyRequest` (DSAR) | Verified User / `RL-S04` | `request_type`, `scope_modules`, `details` | `201` `PrivacyRequest` | Requires `MOD-01` identity verification; audit |
| 40 | `PATCH` | `/api/v1/security/privacy/requests/{req_id}` | Process or close `PrivacyRequest` | `RL-S04` (process), `RL-S03` (close) | `status`, `legal_hold_applied`, `resolution_note` | `200` updated DSAR | Enforces `SoD-SEC-06` & legal-hold rule; audit |
| 41 | `POST` | `/api/v1/security/privacy/pias` | Create or approve `PrivacyImpactAssessment` | `RL-S04` (draft), `RL-S03` (approve) | `data_asset_id`, `risk_summary`, `mitigations` | `201` PIA | `RL-S03` sign-off required; audit |
| 42 | `POST` | `/api/v1/security/access-reviews` | Launch quarterly `DataAccessReview` campaign | `RL-S09` | `campaign_code`, `scope_module`, `due_date` | `201` review campaign | Audit log |
| 43 | `POST` | `/api/v1/security/pam/requests` | Submit JIT or break-glass `PrivilegedAccessRequest` | Authorized Staff | `target_role`, `is_break_glass`, `justification`, `requested_hours`, `incident_id` | `201` PAM request | Enforces `<= 24h` (`<= 2h` break-glass) + MFA; alert on break-glass |
| 44 | `POST` | `/api/v1/security/pam/requests/{req_id}/approve` | Approve or reject `PrivilegedAccessRequest` | `RL-S09` | `decision`, `comments` | `200` `PrivilegedAccessAssignment` | Enforces `SoD-SEC-01` (`approver != requester`); audit |
| 45 | `POST` | `/api/v1/security/pam/assignments/{assign_id}/revoke` | Immediately revoke active privileged grant | `RL-S09`, `RL-S01`, `RL-S07` | `reason` | `200` revoked grant | Propagates immediate token revocation to `MOD-01`; audit |
| 46 | `POST` | `/api/v1/security/integrations` | Register `ThirdPartyIntegration` & risk review | `RL-S01`, `RL-S03` | `integration_code`, `vendor_name`, `classification_id`, `auth_method`, `expires_at` | `201` integration | Zero raw secrets; requires `IntegrationSecurityAssessment` |
| 47 | `POST` | `/api/v1/security/integrations/{int_id}/revoke` | Emergency kill-switch revocation of integration | `RL-S01`, `RL-S07` | `reason` | `200` revoked integration | Immediate credential invalidation; `MOD-13` alert + audit |
| 48 | `POST` | `/api/v1/security/backups/records` | Log verified encrypted WORM `BackupSecurityRecord` | `RL-S11` / Backup Worker | `target_schema`, `encrypted`, `worm_locked`, `sha256_digest` | `201` backup record | Alerts `ERR-SEC-14` if verification false |
| 49 | `POST` | `/api/v1/security/backups/recovery-tests` | Record quarterly `RecoveryTestRecord` drill | `RL-S11`, `RL-S01` | `backup_rec_id`, `measured_rpo_min`, `measured_rto_min`, `rbac_verified_post_restore` | `201` recovery test | Synthetic env verification; audit |
| 50 | `GET` | `/api/v1/security/reports/metrics` | Retrieve `MET-SEC-01`–`14` security metrics snapshot | `RL-S01`, `RL-S06`, `RL-S12`, `MOD-18` Service | `period_from`, `period_to`, `metric_ids[]` | `200` metric snapshot | Confidentiality-filtered; zero raw evidence/PII |

## 30. Security Metrics and Reporting

`MOD-19` owns all `14` operational security metric definitions (`MET-SEC-01`–`MET-SEC-14`) and exports confidentiality-filtered aggregate snapshots to `MOD-18` (`KPI-GOV-001` / Governance & Executive dashboards):

| Metric ID | Definition | Exact Formula | Source | Frequency / Period | Owner | Proposed Threshold | Known Data Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MET-SEC-01` | **Authentication Failure Rate** | `(Failed AuthN Attempts / Total AuthN Attempts) * 100` | `MOD-01` → `SecurityEvent` | Hourly / Rolling 24h | `RL-S02` | Alert `> 10%` baseline | Peak admission/exam logins may elevate benign typos. |
| `MET-SEC-02` | **Privileged Access Review Completion** | `(Completed Quarterly PAM Reviews / Total Due PAM Reviews) * 100` | `DataAccessReview` | Quarterly | `RL-S09` | `100%` within 15d of quarter end | Manual manager lag tracked separately. |
| `MET-SEC-03` | **Security Incident Volume** | `COUNT(SecurityIncident)` grouped by `severity` & `category` | `SecurityIncident` | Weekly / Monthly | `RL-S07` | Trend monitoring | Excludes `FALSE_POSITIVE` alerts (`BR-SEC-013`). |
| `MET-SEC-04` | **Mean / Median Incident Resolution Duration** | `MEDIAN(closed_at - detected_at)` by severity | `SecurityIncident` | Monthly / Quarterly | `RL-S07` | `SEV-1 <= 24h` containment | Complex forensic reviews may extend closure after recovery. |
| `MET-SEC-05` | **Open Vulnerability Count** | `COUNT(VulnerabilityRecord)` where `status != CLOSED` by risk tier | `VulnerabilityRecord` | Daily / Monthly | `RL-S08` | `0` overdue `Critical` | Excludes active approved `SecurityException` (shown separately). |
| `MET-SEC-06` | **Critical Finding Remediation SLA Attainment** | `(Critical Vulns Closed Within SLA / Total Critical Vulns Due) * 100` | `VulnerabilityRecord` | Monthly | `RL-S08` | `>= 95%` | Depends on upstream third-party patch availability. |
| `MET-SEC-07` | **Security Policy Review Completion** | `(Active Policies Within Review Cycle / Total Active Policies) * 100` | `SecurityPolicy` | Quarterly / Annual | `RL-S01` | `100%` | Draft policies excluded from denominator. |
| `MET-SEC-08` | **General Access Review Completion** | `(Recertified Dept Accounts / Total Scoped Accounts Due) * 100` | `DataAccessReview` | Quarterly | `RL-S09` | `>= 98%` | Depends on `MOD-08` org hierarchy accuracy. |
| `MET-SEC-09` | **Audit-Event Processing Success Rate** | `(Persisted Valid AuditEvents / Total Submitted AuditEvents) * 100` | `AuditEvent` | Hourly / Daily | `RL-S05` | `>= 99.99%` | Malformed emitter payloads counted in error breakdown. |
| `MET-SEC-10` | **Audit Pipeline Availability & Chain Integrity** | `(Verified Intact Hash Batches / Total Sealed Batches) * 100` | `AuditIntegrityRecord` | Continuous / Monthly | `RL-S05` | `100.00%` integrity; `>= 99.9%` uptime | Any `< 100%` integrity triggers `SEV-1`. |
| `MET-SEC-11` | **Security Alert Classification Ratio** | `(Escalated True-Positive Alerts / Total Triaged Alerts) * 100` | `SecurityAlert` | Weekly / Monthly | `RL-S02` | Track FP rate `< 30%` | High FP rate indicates rule-tuning need (`MON-SEC-*`). |
| `MET-SEC-12` | **Backup & Restore Verification Rate** | `(Verified Encrypted WORM Backups / Scheduled Backups) * 100` | `BackupSecurityRecord` | Daily / Quarterly | `RL-S11` | `100%` daily; `100%` quarterly drill | Does not substitute for full DR simulation. |
| `MET-SEC-13` | **Privacy Request (DSAR) SLA Attainment** | `(PrivacyRequests Closed Within SLA / Total Due PrivacyRequests) * 100` | `PrivacyRequest` | Monthly | `RL-S03` | `>= 95%` | Legal-hold notices count as timely disposition. |
| `MET-SEC-14` | **Security Training Completion Rate** | `(Staff With CURRENT SecurityTrainingRecord / Total Active Staff) * 100` | `SecurityTrainingRecord` | Semi-Annual | `RL-S01` | `>= 95%` (`100%` privileged) | Relies on `MOD-07`/`MOD-08` active staff roster. |

## 31. Non-Functional Requirements

Numerical targets marked *(Proposed target — requires validation)* represent engineering baselines for future live implementation.

| ID | Category | Measurable Requirement | Priority |
| :--- | :--- | :--- | :--- |
| `NFR-SEC-001` | **Security** | Zero unauthenticated access to `Tier 2`–`Tier 4` APIs; `100%` server-side RBAC/RLS/ownership coverage; TLS 1.3 and AES-256-GCM on `Tier 4` fields. | Must |
| `NFR-SEC-002` | **Availability** | Central audit ingestion and policy-enforcement services shall target `99.9%` availability *(Proposed target — requires validation)*. | Must |
| `NFR-SEC-003` | **Reliability** | Idempotent audit/security event ingestion with durable local buffering so transient network blips produce zero lost `AuditEvent` records. | Must |
| `NFR-SEC-004` | **Performance** | `POST /api/v1/security/audit-events` ingestion `p95 <= 50 ms`; paginated audit search `p95 <= 1,500 ms` *(Proposed target — requires validation)*. | Must |
| `NFR-SEC-005` | **Scalability** | `audit.audit_events` shall support monthly range partitioning in PostgreSQL to scale past `100M` rows without degrading write throughput. | Should |
| `NFR-SEC-006` | **Audit Integrity** | `100%` cryptographic SHA-256 hash-chain continuity across all sealed `AuditIntegrityRecord` batches; zero `UPDATE`/`DELETE` DB privileges on audit writer. | Must |
| `NFR-SEC-007` | **Privacy** | Zero raw `Tier 4` secrets or unmasked PII in logs, alerts, or non-production environments; full DSAR and consent auditability. | Must |
| `NFR-SEC-008` | **Maintainability** | Adding new alert rules (`SecurityAlertRule`), audit categories, or control mappings shall be declarative/data-driven without core engine rewrites. | Must |
| `NFR-SEC-009` | **Observability** | Independent monitoring heartbeat detecting audit-pipeline or alert-engine outages within `<= 5 minutes` (`ERR-SEC-17`). | Must |
| `NFR-SEC-010` | **Recovery** | Tier A security/audit schemas target `RPO <= 15 minutes` and `RTO <= 4 hours` via encrypted WORM backups *(Proposed target — requires validation)*. | Must |
| `NFR-SEC-011` | **Interoperability** | OpenAPI 3.1 contracts, RFC 9457 error objects, ISO 8601 UTC timestamps, and structured JSON telemetry compatible with future external SIEM forwarders. | Must |
| `NFR-SEC-012` | **Accessibility (Data Layer)** | Machine-readable status enums, clear non-technical error codes, and multilingual-ready privacy-notice metadata (EN/GU/HI) for future WCAG 2.1 AA interfaces. | Should |

## 32. Error Handling

Every security error returns a sanitized RFC 9457 payload with **zero** internal stack traces, secret leaks, or enumeration hints.

| Error ID | Failure / Exception Scenario | Detection | Expected Behavior | Fail-Safe / Fail-Closed | User-Visible Response | Recovery Path | Audit & Escalation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ERR-SEC-01` | **Authentication Service (`MOD-01`) Unavailable** | Timeout / `503` on token/key verify | Reject unverified requests immediately | **Fail-Closed** | `503 Service Unavailable` (generic) | Retry with cached JWKS only until short TTL (`<= 5m`), then deny | `SEV-1` ops alert + `RL-S11` |
| `ERR-SEC-02` | **Invalid Session** | Revoked/malformed session ID | Terminate request; clear client session hint | **Fail-Closed** | `401 Unauthorized` (generic) | User re-authenticates via `MOD-01` | `SecurityEvent` (`INVALID_SESSION`) |
| `ERR-SEC-03` | **Expired Access Token** | `exp < now_utc` | Reject request cleanly | **Fail-Closed** | `401 Unauthorized` (`token_expired`) | Client executes rotating refresh flow | `SecurityEvent` (info) |
| `ERR-SEC-04` | **Unauthorized Resource Request / IDOR** | RBAC, RLS, or ownership check fails | Block access with zero data leakage | **Fail-Closed** | `403 Forbidden` (no existence leak) | User requests valid role/scope via admin | `AuditEvent` (`AUTHZ_DENY`) + `MON-SEC-04` |
| `ERR-SEC-05` | **Privilege Revoked During Active Session** | PAM expiry or manual revocation signal | Invalidate token/session immediately on next request | **Fail-Closed** | `401`/`403` (`privilege_revoked`) | Submit new `PrivilegedAccessRequest` if needed | `AuditEvent` (`PAM_REVOKED`) |
| `ERR-SEC-06` | **Failed MFA Verification** | Invalid WebAuthn/TOTP assertion | Reject elevation/login; increment lockout counter | **Fail-Closed** | `401 Unauthorized` (generic) | Retry within threshold or verified recovery | `SecurityEvent` + `MON-SEC-01` |
| `ERR-SEC-07` | **Suspicious Authentication Activity** | `MON-SEC-01`/`02` rule trigger | Throttle/require step-up MFA or temporary lock | **Fail-Closed** | `429` or `401` (`step_up_required`) | Verified recovery + `RL-S02` triage | `SecurityAlert` + `MOD-13` user notice |
| `ERR-SEC-08` | **Audit Event Ingestion Failure** | Validation error or transient queue error | Buffer durably & retry idempotently (`<= 3x`) | **Fail-Safe** (non-critical reads) / **Fail-Closed** (`Tier 4` mutations) | `503` on blocked `Tier 4` mutation | Drain dead-letter queue after fix | `MON-SEC-10` alert to `RL-S05` |
| `ERR-SEC-09` | **Audit Storage Unavailable** | DB write failure on `audit` schema | Buffer standard events; block `Tier 4`/PAM mutations | **Fail-Closed** on sensitive ops | `503 Service Unavailable` | Failover/restore `audit` DB; replay buffer | Immediate `SEV-1` to `RL-S05`/`RL-S11` |
| `ERR-SEC-10` | **Invalid Security Configuration** | Schema/policy validation failure on reload | Reject new config; retain last known-good config | **Fail-Safe** (retain valid) / **Fail-Closed** (if none) | `422 Unprocessable Entity` to admin | Fix config & re-validate | `AuditEvent` + `MON-SEC-07` |
| `ERR-SEC-11` | **Vulnerability Remediation Overdue** | `now > RemediationAction.target_date` | Flag `OVERDUE`; escalate automatically | N/A (Governance) | Overdue badge in vulnerability register | Remediate immediately or file `SecurityException` | Alert `RL-S08`, `RL-S01`, Domain Owner |
| `ERR-SEC-12` | **Incident Evidence Access Denied** | Actor lacks active `IncidentAssignment` or `RL-S06` | Deny metadata & download link immediately | **Fail-Closed** | `403 Forbidden` | Request formal `RL-S07` assignment | `AuditEvent` (`EVIDENCE_DENY`) + `RL-S07` alert |
| `ERR-SEC-13` | **Privacy Request Validation Failure** | Unverified requester or invalid DSAR scope | Reject request without disclosing record existence | **Fail-Closed** | `400`/`403` generic validation notice | Complete `MOD-01` identity verification | `AuditEvent` (`DSAR_REJECTED`) |
| `ERR-SEC-14` | **Failed Backup Verification** | Checksum mismatch or unencrypted/non-WORM flag | Mark `BackupSecurityRecord = FAILED` | **Fail-Closed** (exclude from restore) | Ops alert (`HIGH`) | Re-run backup & verify KMS/WORM settings | Alert `RL-S11` & `RL-S01` + audit |
| `ERR-SEC-15` | **Integration Credential Expiry** | `now >= expires_at` on `ThirdPartyIntegration` | Reject integration calls automatically | **Fail-Closed** | `401` (`credential_expired`) to caller | Rotate credential via secrets vault & update | `AuditEvent` + owner alert |
| `ERR-SEC-16` | **Unauthorized Export Attempt** | Missing approval, `SoD` breach, or scope mismatch | Block export generation/download | **Fail-Closed** | `403 Forbidden` | Submit valid approval request | `AuditEvent` + `MON-SEC-05` |
| `ERR-SEC-17` | **Security Monitoring Outage** | Independent watchdog misses heartbeat `> 5m` | Trigger out-of-band ops escalation | **Fail-Safe** (do not drop authN) | Internal `SEV-1` ops banner | Restart alert engine; replay buffered `SecurityEvent` | Out-of-band alert to `RL-S01`/`RL-S11` |

## 33. Testing and Acceptance Criteria

> **Verification Honesty:** All test scenarios below are **Planned** (`Status: Planned`) for future implementation on project-owned synthetic environments. Zero live MSU systems are tested, and no `MOD-19` runtime tests have been executed yet.

### 33.1 Planned Synthetic Test Scenarios (`TS-SEC-001`–`TS-SEC-020`)

| Test ID | Scenario | Type | Traceability | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TS-SEC-001` | Valid `MOD-01` JWT + MFA vs. expired/forged token on `/api/v1/security/policies` | Positive / Negative | `FR-SEC-003`, `FR-SEC-019` | Valid token returns `200`; expired/forged returns `401` with zero internal detail. | `Planned` |
| `TS-SEC-002` | `RL-S10` (Dept A Contact) attempts to read Dept B `VulnerabilityRecord` | Permission / RLS | `FR-SEC-019`, `FR-SEC-033` | `403 Forbidden`; zero Dept B data returned; `AUTHZ_DENY` logged. | `Planned` |
| `TS-SEC-003` | JIT `PrivilegedAccessRequest` approved by `RL-S09` auto-expires at `expires_at` | Boundary / PAM | `FR-SEC-011`–`013`, `BR-SEC-006` | Active session immediately receives `401`/`403` post-expiry; revocation audited. | `Planned` |
| `TS-SEC-004` | Requester attempts to self-approve `PrivilegedAccessRequest` or `SecurityException` | Negative / SoD | `FR-SEC-007`, `SoD-SEC-01`, `SoD-SEC-02` | `403 Forbidden`; `AuditEvent` records SoD violation attempt. | `Planned` |
| `TS-SEC-005` | Emergency break-glass activation (`<= 2h`) without incident ID vs. with valid ID | Boundary / PAM | `FR-SEC-014`, `FR-SEC-015` | Missing incident ID rejected (`422`); valid grants `<= 2h` + fires `CRITICAL` alert to `RL-S01`/`06`/`09`. | `Planned` |
| `TS-SEC-006` | Unassigned `RL-S02` attempts to read `IncidentEvidenceReference` | Permission / IDOR | `FR-SEC-071`, `BR-SEC-014`, `ERR-SEC-12` | `403 Forbidden`; zero storage URI leaked; `EVIDENCE_DENY` audited. | `Planned` |
| `TS-SEC-007` | Attempt to store raw password/bearer token in `AuditEvent` metadata | Privacy / Scrubbing | `FR-SEC-004`, `FR-SEC-052`, `BR-SEC-012` | Automated scrubber redacts secret fields before DB write; zero secret stored. | `Planned` |
| `TS-SEC-008` | DSAR deletion request for student with active academic retention hold | Privacy / Boundary | `FR-SEC-038`–`040`, `BR-SEC-019` | Deletion blocked cleanly with transparent `HOLD_NOTICED` status and `RL-S03` audit. | `Planned` |
| `TS-SEC-009` | Consent withdrawal on voluntary alumni directory purpose (`MOD-16`) | Privacy | `FR-SEC-036`, `FR-SEC-037` | `PrivacyConsentReference` appends `WITHDRAWN`; propagation event emitted; prior proof retained. | `Planned` |
| `TS-SEC-010` | Duplicate `AuditEvent` submission with same `audit_event_id` | Idempotency | `FR-SEC-049`, `FR-SEC-098` | Second submission returns `202`/idempotent skip; exactly `1` row persisted. | `Planned` |
| `TS-SEC-011` | Simulated row modification in synthetic `audit.audit_events` test DB | Audit Integrity | `FR-SEC-053`–`055`, `BR-SEC-011` | Writer DB role rejects `UPDATE`/`DELETE`; chain verifier flags `TAMPER_ALERT` (`SEV-1`) on altered test copy. | `Planned` |
| `TS-SEC-012` | Complete 8-state `SecurityIncident` lifecycle (`Reported → Closed`) + `SEV-1` closure without review | Positive / Negative | `FR-SEC-068`, `FR-SEC-073`, `BR-SEC-015` | Closing `SEV-1` without `IncidentReview` rejected (`422`); succeeds once review signed. | `Planned` |
| `TS-SEC-013` | Close `Critical` `VulnerabilityRecord` without retest evidence vs. with verified retest | Negative / Positive | `FR-SEC-078`, `BR-SEC-017` | Rejected without retest (`422`); closes cleanly with verified `retest_evidence_ref`. | `Planned` |
| `TS-SEC-014` | `SecurityAlertRule` (`MON-SEC-01`) triggered by `6` synthetic failed logins in `2m` | Monitoring | `FR-SEC-064`–`066` | `SecurityAlert` created in `NEW` state (not auto-marked confirmed incident). | `Planned` |
| `TS-SEC-015` | Quarterly `DataAccessReview` revokes uncertified privileged account | Governance | `FR-SEC-008`, `MET-SEC-02` | Revocation event propagated to `MOD-01`; completion rate updated. | `Planned` |
| `TS-SEC-016` | Expired `ThirdPartyIntegration` credential attempts API call | Integration Security | `FR-SEC-095`, `ERR-SEC-15` | Rejected (`401 credential_expired`); owner alert and audit emitted. | `Planned` |
| `TS-SEC-017` | Quarterly synthetic `BackupSecurityRecord` restore drill (`RecoveryTestRecord`) | Recovery | `FR-SEC-089`–`091` | Checksum verified, `RPO`/`RTO` recorded, and post-restore RBAC checks pass. | `Planned` |
| `TS-SEC-018` | Simulated `MOD-01` outage & `audit` DB outage during `Tier 4` mutation | Fail-Closed | `FR-SEC-096`, `ERR-SEC-01`, `ERR-SEC-09` | System fails closed (`503`) with RFC 9457 payload and zero stack traces. | `Planned` |
| `TS-SEC-019` | `RL-S06` (Internal Auditor) attempts `POST`/`PATCH` on policy or incident | Permission / SoD | `SoD-SEC-04` | `403 Forbidden` on all mutating endpoints; full read-only audit search succeeds. | `Planned` |
| `TS-SEC-020` | `RL-S11` (System Admin) attempts to approve policy or download incident evidence | Permission / SoD | `BR-SEC-004`, `SoD-SEC-05` | `403 Forbidden`; `MOD-19` security alert logged. | `Planned` |

### 33.2 Acceptance Criteria (`AC-SEC-001`–`AC-SEC-012`)

| AC ID | Acceptance Criterion |
| :--- | :--- |
| `AC-SEC-001` | `MOD-19` stores zero raw passwords, hashes, MFA seeds, or active tokens (`TS-SEC-007`). |
| `AC-SEC-002` | All `50` API endpoints enforce server-side authentication, RBAC/RLS/IDOR, allowlist validation, and RFC 9457 errors (`TS-SEC-001`, `002`, `018`). |
| `AC-SEC-003` | All `6` SoD rules (`SoD-SEC-01`–`06`) block conflicting actions and self-approvals (`TS-SEC-004`, `019`, `020`). |
| `AC-SEC-004` | JIT PAM auto-expiry and break-glass 2-hour/24-hour review rules execute deterministically (`TS-SEC-003`, `005`). |
| `AC-SEC-005` | Central `AuditEvent` ingestion is append-only (`INSERT`-only DB role) and passes SHA-256 `AuditIntegrityRecord` tamper detection (`TS-SEC-010`, `011`). |
| `AC-SEC-006` | All `11` security monitoring rules (`MON-SEC-01`–`11`) separate alerts from confirmed incidents and dispatch sanitized alerts via `MOD-13` (`TS-SEC-014`). |
| `AC-SEC-007` | 8-state `SecurityIncident` lifecycle enforces need-to-know `IncidentEvidenceReference` isolation and mandatory `SEV-1/2` `IncidentReview` (`TS-SEC-006`, `012`). |
| `AC-SEC-008` | Vulnerability lifecycle enforces CVSS + business-risk scoring, retest closure gate, and `<= 90d` dual-approved exceptions (`TS-SEC-013`). |
| `AC-SEC-009` | Privacy workflows enforce identity verification, legal-hold checks, consent history, and `RL-S03` closure (`TS-SEC-008`, `009`). |
| `AC-SEC-010` | Encrypted WORM backup verification and quarterly synthetic restore drills pass RPO/RTO and post-restore RBAC checks (`TS-SEC-017`). |
| `AC-SEC-011` | Third-party integrations enforce registration, risk assessment, credential rotation, and instant kill-switch revocation (`TS-SEC-016`). |
| `AC-SEC-012` | All `14` security metrics (`MET-SEC-01`–`14`) compute accurately and export confidentiality-filtered snapshots to `MOD-18`. |

## 34. Dependencies and Constraints

- **Upstream Identity (`MOD-01`):** `MOD-19` depends on `MOD-01` for OAuth2/OIDC JWT issuance, MFA enforcement, and immediate session/token revocation hooks.
- **Ecosystem Emitters (`MOD-02`–`MOD-18`, `MOD-20`):** All modules must adopt `MOD-19`'s normalized `AuditEvent` and `SecurityEvent` schemas during implementation.
- **Notifications & Analytics (`MOD-13`, `MOD-18`):** `MOD-13` delivers sanitized security alerts; `MOD-18` consumes `MET-SEC-01`–`14` snapshots.
- **Modular Monolith & Local Parity:** Core `security` and `audit` services must run cleanly in Python/FastAPI with PostgreSQL primary and SQLite local Termux test parity.
- **Strict Legal & Scope Constraints:** Zero live MSU testing, zero offensive exploit content, zero UI/UX visual designs, and zero unverified legal-compliance claims.

## 35. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- | :--- |
| `RSK-SEC-01` | Operational modules bypass `MOD-19` and create inconsistent local audit logs. | Medium | High | Enforce shared audit-emitter middleware & CI contract checks (`BR-SEC-010`). |
| `RSK-SEC-02` | Alert fatigue from poorly tuned `MON-SEC-*` rules hides real incidents. | High | High | Track FP ratio (`MET-SEC-11`), enforce cooldowns, and tune baselines per campus cycle. |
| `RSK-SEC-03` | Audit storage growth degrades DB performance or exhausts disk. | Medium | High | Monthly PostgreSQL range partitioning + automated 180d hot → 7y cold WORM tiering. |
| `RSK-SEC-04` | Emergency break-glass access misused for routine administration. | Low | Critical | Hard `<= 2h` expiry, immediate `CRITICAL` alert to `RL-S01`/`06`/`09`, mandatory 24h review. |
| `RSK-SEC-05` | Sensitive secrets accidentally logged in error traces or `AuditEvent` payloads. | Medium | Critical | Mandatory automated log scrubber + RFC 9457 error handler + CI secret-leak tests. |
| `RSK-SEC-06` | Unverified legal assumptions around DPDP Act 2023 or CERT-In obligations. | Medium | High | Explicit legal-counsel review gate prior to any live institutional deployment (`BR-SEC-025`). |
| `RSK-SEC-07` | Ransomware or compromised admin wipes both primary DB and backups. | Low | Critical | Air-gapped separate-account WORM Object Lock backups + dual-authorized restore (`BR-SEC-021`). |
| `RSK-SEC-08` | Over-privileged security staff access confidential incident evidence unnecessarily. | Medium | High | Strict per-incident `IncidentAssignment` ACLs (`BR-SEC-014`) + meta-auditing (`BR-SEC-024`). |

## 36. Assumptions and Open Questions

### 36.1 Explicit Assumptions (`ASM-SEC-01`–`ASM-SEC-08`)
1. `ASM-SEC-01`: `MOD-19` is the canonical Security, Privacy & Audit module (reconciling historical numbering in `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`).
2. `ASM-SEC-02`: `MOD-01` implements `Argon2id`, FIDO2/TOTP MFA, OAuth2/OIDC JWTs, and an internal session-revocation webhook callable by `MOD-19`.
3. `ASM-SEC-03`: All numerical latency, availability, and RPO/RTO targets in Sections 22 and 31 are proposed engineering baselines pending prototype load testing.
4. `ASM-SEC-04`: Future production deployment will run inside Indian data-residency regions with NIC/STQC-traceable NTP synchronization if subject to CERT-In 2022 Directions.
5. `ASM-SEC-05`: A dedicated secrets manager / KMS (e.g., cloud KMS or self-hosted Vault) will hold KEKs and third-party integration credentials in production.
6. `ASM-SEC-06`: Prototype testing runs strictly on synthetic datasets in project-owned environments.
7. `ASM-SEC-07`: Institutional legal counsel will formally approve Privacy Notices, DPDP Data Fiduciary classifications, and retention periods prior to live launch.
8. `ASM-SEC-08`: Security portal UI/UX designs will be created in the dedicated post-specification design phase.

### 36.2 Open Questions (`ORQ-SEC-001`–`ORQ-SEC-012`)

| ORQ ID | Open Security / Governance Question Requiring Future Resolution |
| :--- | :--- |
| `ORQ-SEC-001` | Which institutional office/role will be designated as the formal CERT-In Point of Contact and DPDP Data Protection Officer upon live deployment? |
| `ORQ-SEC-002` | Which exact student/academic record categories qualify for statutory retention exemptions under Indian higher-education regulations vs. DPDP erasure requests? |
| `ORQ-SEC-003` | Should `MOD-19` forward `SecurityEvent` and `AuditEvent` streams to an external university SIEM (e.g., OpenSearch/Wazuh) in Phase 3, or remain self-contained in PostgreSQL? |
| `ORQ-SEC-004` | Which managed KMS / HSM provider will anchor `Tier 4` envelope encryption keys and `AuditIntegrityRecord` external timestamping? |
| `ORQ-SEC-005` | Should FIDO2/WebAuthn hardware security keys be mandatory for `RL-S01`, `RL-S07`, and `RL-S11`, or is TOTP acceptable as primary MFA during initial rollout? |
| `ORQ-SEC-006` | What exact institutional SLA (`15`, `30`, or `45` days) should govern `PrivacyRequest` (DSAR) closure once final DPDP Rules timelines are confirmed by legal counsel? |
| `ORQ-SEC-007` | Should `AuditEvent` cold WORM retention be standardized at `7` years across all categories or extended to `10+` years for examination (`MOD-04`) and financial (`MOD-05`) events? |
| `ORQ-SEC-008` | What automated malware-scanning engine (e.g., ClamAV sidecar vs. managed cloud scanner) will back the `FR-SEC-024` file-upload hook? |
| `ORQ-SEC-009` | How will campus shared-NAT IP pools be whitelisted or differentiated in `MON-SEC-01` to avoid false-positive IP lockouts during exam/admission peaks? |
| `ORQ-SEC-010` | Should `SUB-AI-01` (AI/RAG Subsystem) require dedicated prompt-injection & output-DLP security event categories inside `MOD-19`? |
| `ORQ-SEC-011` | What independent third-party penetration-testing cadence (annual vs. pre-major-release) will university governance mandate prior to production launch? |
| `ORQ-SEC-012` | Should `IncidentEvidenceReference` support external cryptographic timestamping (RFC 3161 TSA) for forensic admissibility? |

## 37. Future Enhancements

1. **External SIEM & SOAR Connectors (Phase 3):** Optional OCSF/OpenTelemetry export from `SecurityEvent` and `AuditEvent` to institutional SOC platforms.
2. **RFC 3161 Trusted Timestamping:** External cryptographic anchoring of `AuditIntegrityRecord` roots for third-party non-repudiation.
3. **Continuous Zero-Trust Device Posture (`NIST SP 800-207`):** Managed-device attestation for privileged administrative consoles.
4. **Automated AI/RAG Security Telemetry (`SUB-AI-01`):** Dedicated prompt-injection, jailbreak, and PII-leakage detection rules integrated into `MON-SEC-*`.
5. **Automated Compliance Evidence Dashboards:** Continuous control-health mapping against ISO/IEC 27001:2022 Annex A and OWASP ASVS 5.0 verification levels.

## 38. Requirements Traceability Matrix

| Scope Area | Functional Requirements | Business Rules | Controls | Workflows | Entities | API Endpoints | Planned Tests |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Policy, IAM & PAM | `FR-SEC-001`–`018` | `BR-SEC-001`–`007` | `CTL-SEC-001`–`008` | `WF-SEC-01`–`04` | `#1`–`#4`, `#38`–`#40`, `#46` | `#1`–`#6`, `#42`–`#45` | `TS-SEC-001`–`005`, `015`, `020` |
| App, API & Data Security | `FR-SEC-019`–`034` | `BR-SEC-002`, `008`, `009`, `020` | `CTL-SEC-009`–`015` | `WF-SEC-15`, `16` | `#9`, `#10`, `#31`, `#32`, `#41` | `#36` + All APIs | `TS-SEC-002`, `007`, `018` |
| Privacy Management | `FR-SEC-035`–`048` | `BR-SEC-008`, `019`, `025` | `CTL-SEC-016`–`018` | `WF-SEC-16`–`19` | `#32`–`#37` | `#37`–`#41` | `TS-SEC-008`, `009` |
| Central Audit Management | `FR-SEC-049`–`062` | `BR-SEC-010`–`012`, `024` | `CTL-SEC-019`–`021` | `WF-SEC-20`, `21` | `#27`–`#30` | `#32`–`#35` | `TS-SEC-010`, `011`, `019` |
| Monitoring, Incident & Vuln | `FR-SEC-063`–`088` | `BR-SEC-013`–`018`, `023` | `CTL-SEC-022`–`026` | `WF-SEC-05`–`14`, `24` | `#5`–`#8`, `#11`–`#26` | `#7`–`#31`, `#50` | `TS-SEC-006`, `012`–`014` |
| Backup, Integration & Resilience | `FR-SEC-089`–`105` | `BR-SEC-020`–`022` | `CTL-SEC-027`–`030` | `WF-SEC-22`, `23` | `#42`–`#45` | `#46`–`#49` | `TS-SEC-016`–`018` |

## 39. Security Control Mapping

The `30` measurable controls below (`CTL-SEC-001`–`CTL-SEC-030`) anchor `MOD-19`'s verification baseline across international and Indian reference frameworks (voluntary technical mappings; not a claim of certification).

| Control ID | Control Name | OWASP ASVS 5.0 / Top 10:2025 / API:2023 | NIST CSF 2.0 / SP 800-53r5 | ISO/IEC 27001:2022 / 27701:2025 | Indian Legal / Regulatory Reference |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `CTL-SEC-001` | Versioned Security Policy Governance | ASVS 5.0 Architecture | `GV.PO-01` / `PL-1` | Clause 5.2, A.5.1 | Institutional Governance |
| `CTL-SEC-002` | NIST 800-63-4 Password & Breached-List Policy | `A07:2025`, ASVS 5.0 AuthN | `PR.AA-01` / `IA-5` | A.5.17, A.8.5 | — |
| `CTL-SEC-003` | Mandatory MFA for Staff & Privileged Roles | `A07:2025`, `API2:2023` | `PR.AA-03` / `IA-2(1)` | A.8.5 | — |
| `CTL-SEC-004` | Session Timeout, Rotation & Instant Revocation | `A07:2025`, ASVS 5.0 Session | `PR.AA-03` / `AC-12` | A.8.5 | — |
| `CTL-SEC-005` | Deny-by-Default RBAC & RLS Enforcement | `A01:2025`, `API5:2023` | `PR.AA-05` / `AC-3`, `AC-6` | A.5.15, A.8.3 | DPDP Act 2023 Sec 8(5) |
| `CTL-SEC-006` | Segregation of Duties (`SoD-SEC-01`–`06`) | `A01:2025`, `A06:2025` | `GV.RR-02` / `AC-5` | A.5.3 | — |
| `CTL-SEC-007` | JIT Privileged Access & Break-Glass Review | `A01:2025`, `API5:2023` | `PR.AA-05` / `AC-6(2)` | A.8.2 | — |
| `CTL-SEC-008` | Quarterly Access Recertification | `A01:2025` | `PR.AA-01` / `AC-2(3)` | A.5.18 | — |
| `CTL-SEC-009` | Server-Side Ownership & IDOR Prevention | `A01:2025`, `API1:2023` | `PR.AA-05` / `AC-3` | A.8.3 | DPDP Act 2023 Sec 8(5) |
| `CTL-SEC-010` | Allowlist Input Validation & Parameterized SQL | `A05:2025`, ASVS 5.0 Validation | `PR.DS-01` / `SI-10` | A.8.26, A.8.28 | — |
| `CTL-SEC-011` | Safe RFC 9457 Error Handling & Fail-Closed | `A10:2025`, ASVS 5.0 Errors | `PR.PS-01` / `SI-11` | A.8.28 | — |
| `CTL-SEC-012` | TLS 1.3, CORS, CSRF & HTTP Security Headers | `A02:2025`, `API8:2023` | `PR.DS-02` / `SC-8` | A.8.20, A.8.24 | — |
| `CTL-SEC-013` | API Rate Limiting, Payload Caps & Versioning | `API4:2023`, `API9:2023` | `PR.IR-01` / `SC-5` | A.8.6 | — |
| `CTL-SEC-014` | 4-Tier Classification & `Tier 4` AES-256-GCM | `A04:2025`, ASVS 5.0 Crypto | `PR.DS-01` / `SC-28` | A.5.12, A.8.24 | DPDP Act 2023 Sec 8(5) |
| `CTL-SEC-015` | Zero Secrets/PII in Logs & Non-Prod Environments | `A04:2025`, `A09:2025` | `PR.DS-10` / `SI-12` | A.8.11, A.8.31 | DPDP Act 2023 |
| `CTL-SEC-016` | Personal-Data Inventory & Purpose Limitation | ASVS 5.0 Data Protection | `ID.AM-07` / `PM-5`, `PT-2` | ISO 27701:2025 | DPDP Act 2023 Sec 4–6 |
| `CTL-SEC-017` | Consent Lifecycle & DSAR Processing | — | `GV.OV-03` / `IP-1`, `IP-2` | ISO 27701:2025 | DPDP Act 2023 Sec 6, 11–13 |
| `CTL-SEC-018` | Privacy Impact Assessments & Retention Holds | `A06:2025` | `ID.RA-01` / `RA-8` | ISO 27701:2025, A.5.34 | DPDP Act 2023 Sec 8(7) |
| `CTL-SEC-019` | Centralized Append-Only Audit Ingestion | `A09:2025` | `DE.CM-09` / `AU-2`, `AU-9` | A.8.15 | CERT-In 2022 Directions |
| `CTL-SEC-020` | Cryptographic SHA-256 Audit Hash Chaining | `A08:2025`, `A09:2025` | `PR.DS-06` / `AU-9(3)` | A.8.15 | CERT-In 2022 Directions |
| `CTL-SEC-021` | NTP Sync & `>= 180d` Audit Retention | `A09:2025` | `PR.PS-04` / `AU-8`, `AU-11` | A.8.17 | CERT-In 2022 Directions (180d + NTP) |
| `CTL-SEC-022` | Automated Security Alerting (`MON-SEC-01`–`11`) | `A09:2025` | `DE.AE-02` / `SI-4` | A.8.16 | — |
| `CTL-SEC-023` | 8-State Incident Response & Evidence Isolation | `A09:2025` | `RS.MA-01` / `IR-4`, `IR-5` | A.5.24–A.5.28 | CERT-In 2022 (6h clock awareness) |
| `CTL-SEC-024` | CVSS + Institutional Risk Vulnerability Mgmt | `A03:2025`, `A06:2025` | `ID.RA-01` / `RA-5` | A.8.8 | — |
| `CTL-SEC-025` | Time-Bound Dual-Approved Risk Exceptions | — | `GV.RM-03` / `PM-9` | Clause 6.1.3 | — |
| `CTL-SEC-026` | SSDLC SAST/SCA/Secret Scanning & STRIDE | `A03:2025`, `A06:2025` | `PR.PS-02` / `SA-11` | A.8.25, A.8.29 | — |
| `CTL-SEC-027` | Encrypted 3-2-1 WORM Backups & Checksums | `A04:2025` | `PR.DS-11` / `CP-9` | A.8.13 | — |
| `CTL-SEC-028` | Dual-Authorized Restore & Quarterly Drills | — | `RC.RP-03` / `CP-4`, `CP-10` | A.5.30, A.8.13 | — |
| `CTL-SEC-029` | Third-Party Integration Registry & Key Rotation | `A03:2025`, `API10:2023` | `GV.SC-04` / `SA-9`, `SR-3` | A.5.19–A.5.22 | DPDP Act 2023 Sec 8(2) |
| `CTL-SEC-030` | Security Metrics (`MET-SEC-*`) & Assurance Packs | — | `GV.OV-03` / `CA-7` | Clause 9.1, A.5.36 | — |

## 40. Glossary

- **ABAC:** Attribute-Based Access Control.
- **ASVS:** OWASP Application Security Verification Standard (`5.0.0`).
- **CERT-In:** Indian Computer Emergency Response Team (MeitY, Government of India).
- **CVSS:** Common Vulnerability Scoring System.
- **DEK / KEK:** Data Encryption Key / Key Encryption Key (envelope encryption).
- **DPDP Act 2023:** India's Digital Personal Data Protection Act, 2023.
- **DSAR:** Data Subject / Data Principal Access, Correction, Export, or Deletion Request.
- **IDOR:** Insecure Direct Object Reference (`OWASP API1:2023`).
- **JIT:** Just-In-Time (time-bound privileged access).
- **MFA:** Multi-Factor Authentication.
- **NTP:** Network Time Protocol.
- **PAM:** Privileged Access Management.
- **PIA:** Privacy Impact Assessment.
- **RBAC / RLS:** Role-Based Access Control / Row-Level Security.
- **RPO / RTO:** Recovery Point Objective / Recovery Time Objective.
- **SAST / SCA:** Static Application Security Testing / Software Composition Analysis.
- **SoD:** Segregation of Duties.
- **SSDLC:** Secure Software Development Lifecycle.
- **STRIDE:** Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service, Elevation of Privilege.
- **WORM:** Write-Once-Read-Many (immutable backup/archive lock).

## 41. References

| Ref ID | Official Source & Standard | Version / Publication Date | Relevance to `MOD-19` | Mandatory vs. Recommended | Verified URL / Reference |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `SRC-SEC-001` | OWASP Application Security Verification Standard (ASVS) | `v5.0.0` (30 May 2025) | Technical web/API security verification benchmark (`CTL-SEC-001`–`015`). | Voluntary Industry Benchmark | `https://asvs.owasp.org/` |
| `SRC-SEC-002` | OWASP Top 10:2025 | `2025` Edition (Latest) | Consensus web application security risk categories (`A01`–`A10:2025`). | Voluntary Awareness Standard | `https://top10.owasp.org/2025/en/` |
| `SRC-SEC-003` | OWASP API Security Top 10 | `2023` Edition (Latest) | API defensive baseline (`API1`–`API10:2023`: IDOR, AuthN, Rate Limits, Inventory). | Voluntary Industry Standard | `https://api-security.owasp.org/editions/2023/en/0x11-t10/` |
| `SRC-SEC-004` | NIST Cybersecurity Framework (CSF) 2.0 (`NIST CSWP 29`) | `v2.0` (26 February 2024) | Enterprise cybersecurity governance & risk functions (`GV`, `ID`, `PR`, `DE`, `RS`, `RC`). | Voluntary Guidance | `https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf` |
| `SRC-SEC-005` | NIST SP 800-53 (Security and Privacy Controls) | `Rev. 5` (Final) | Comprehensive control catalog mapped in `Section 39`. | Voluntary Guidance | `https://csrc.nist.gov/publications/sp800` |
| `SRC-SEC-006` | NIST SP 800-61 (Incident Response Recommendations — CSF 2.0 Profile) | `Rev. 3` (3 April 2025; supersedes Rev. 2) | Governs `MOD-19`'s incident response lifecycle (`Section 18`). | Voluntary Guidance | `https://csrc.nist.gov/pubs/sp/800/61/r3/final` |
| `SRC-SEC-007` | NIST SP 800-63 (Digital Identity Guidelines) | `Rev. 4` (`SP 800-63-4`, 1 August 2025) | Password length (`15` chars single-factor / `8` with MFA), no forced rotation, phishing-resistant MFA (`Section 11`). | Voluntary Guidance | `https://csrc.nist.gov/publications/sp800` |
| `SRC-SEC-008` | NIST SP 800-207 (Zero Trust Architecture) | Final (August 2020) | Least-privilege, per-request verification, and future device-posture concepts. | Voluntary Guidance | `https://csrc.nist.gov/publications/sp800` |
| `SRC-SEC-009` | ISO/IEC 27001:2022 & ISO/IEC 27002:2022 (ISO/IEC JTC 1/SC 27) | `2022` Editions | ISMS governance and 93 organizational/people/physical/technological controls (no certification claimed). | Voluntary International Standard | `https://committee.iso.org/sites/jtc1sc27/home/wg2.html` |
| `SRC-SEC-010` | ISO/IEC 27701:2025 (Privacy Information Management System — PIMS) | `2025` Standalone Edition | Privacy governance, PII controller/processor controls, and PIA structure (`Section 15`). | Voluntary International Standard | `https://committee.iso.org/sites/jtc1sc27/home/wg2.html` |
| `SRC-SEC-011` | The Digital Personal Data Protection (DPDP) Act, 2023 (MeitY, India) | Enacted `11 August 2023` | Indian personal-data protection law informing `Section 15` technical controls (legal applicability requires counsel). | Indian Statutory Law (counsel required) | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` |
| `SRC-SEC-012` | CERT-In Cyber Security Directions (No. 20(3)/2022-CERT-In, MeitY) | Issued `28 April 2022` | Informs 6-hour incident reporting awareness, `>= 180`-day ICT log retention in India, and NIC/STQC NTP sync (legal scope requires counsel). | Indian Regulatory Direction (counsel required) | Official CERT-In Direction (28 April 2022, MeitY, Government of India) |
| `SRC-SEC-013` | IETF RFC 9457 — Problem Details for HTTP APIs | Published `July 2023` | Safe, structured, non-leaky API error responses (`Section 13`, `Section 32`). | Technical Interoperability Standard | `https://datatracker.ietf.org/doc/rfc9457/` |
| `SRC-SEC-014` | MSU DI Project Repository (`docs/05_SECURITY/*`, `docs/04_DATABASE/*`, `MOD-02`–`MOD-18`) | `v1.0.0` (`2027-01-01`) | Internal project architectural baseline and cross-module security contracts. | Internal Project Baseline (`E4`) | `https://github.com/dhundhwana-arch/MSUDI` |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-04: Realigned `3` AI Assistant references from `MOD-20` -> `SUB-AI-01`) without altering unrelated functional requirements.

> **Phase 02 P1 Harmonization Note (`MSU-DI-AUDIT-001`, `COR-06`, 2027-01-01):** Per `docs/04_DATABASE/DATABASE_STRATEGY.md` and `docs/04_DATABASE/DATA_GOVERNANCE.md`, `MOD-19` (`audit` schema) is formally designated as the **Tier 1 Centralized Security, Access & Compliance Audit Store** for all 20 modules and `SUB-AI-01` (ingested via `MOD-20`'s transactional outbox). Domain modules (`MOD-04`, `MOD-05`, `MOD-06`) retain strictly Tier 2 business ledgers and operational version histories correlated via `correlation_id`, eliminating duplicate security audit tables.
