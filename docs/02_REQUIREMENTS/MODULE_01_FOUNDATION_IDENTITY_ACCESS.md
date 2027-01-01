# MSU DI — MODULE 01: FOUNDATION IDENTITY, AUTHENTICATION & ACCESS CONTROL SPECIFICATION

> **Independent Research, Planning & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. This specification is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. Authored under **Phase 02 Harmonization (`COR-02`, resolving `AUD-FND-002`)** strictly from existing repository foundation documents (`MASTER_SRS.md`, `USER_ROLES.md`, `SECURITY_ARCHITECTURE.md`, `ACCESS_CONTROL_POLICY.md`, `REQUIREMENTS_TRACEABILITY.md`, `MOD-19`, `MOD-20`). Zero live systems or real credentials are used.

## 1. Document Control

| Attribute | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Module Identifier** | `MOD-01` — Foundation Identity, Authentication & Access Control |
| **Harmonization Reference** | Phase 02 Correction `COR-02` (resolves `AUD-FND-002` from `MSU-DI-AUDIT-001`) |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` |
| **Document Version** | `1.0.0` |
| **Effective Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Logical Database Schema** | `iam` (PostgreSQL `15+` primary; SQLite `3.35+` local Termux parity) |
| **Canonical API Prefixes** | `/api/v1/auth/*`, `/api/v1/iam/*` |
| **UI/UX Status** | Strictly deferred — zero UI mockups, visual designs, or frontend code |

## 2. Purpose, Scope & Non-Conflicting Boundaries

`MOD-01` is the single authoritative **Identity Provider (IdP), Authentication, Session, and RBAC/ABAC Authority** for all 20 MSU DI modules (`MOD-01`–`MOD-20`) and `SUB-AI-01` (`ai_rag_service`).

| Boundary | `MOD-01` Owns | Delegated / Owned Elsewhere |
| :--- | :--- | :--- |
| **Identity & Credentials** | `UserAccount`, Argon2id hashes, MFA factors, refresh sessions, JWT signing keys (JWKS), `ServiceAccount`s. | External OIDC/SAML network connector (`MOD-20` ACL). |
| **Access Control** | Enterprise `Role`, `Permission`, `OrgScopeClaim`, `SoDPolicyRule`, `ModuleRoleMapping`. | Edge JWT/scope verification & rate limits (`MOD-20`); fine-grained domain business rules (`MOD-02`–`MOD-18`). |
| **Security & Audit** | Emitting auth/RBAC/revocation `AuditEvent`s. | Security policies, DPDP consent, immutable master `audit` store, incident cases (`MOD-19`). |

## 3. Architecture Diagrams

### Diagram 3.1 — `MOD-01` Identity, Auth & Cross-Module Trust Flow
```mermaid
flowchart LR
    USR["User / Client"] -->|"Credentials + MFA"| M01["MOD-01: IAM & Auth (iam schema)"]
    M01 -->|"JWT + Rotating Refresh Token"| USR
    M01 -->|"JWKS Public Keys & <= 5s Revocations"| M20["MOD-20: API Gateway"]
    M01 -->|"Auth & Role AuditEvents"| M19["MOD-19: Security & Audit (audit schema)"]
    M20 -->|"Verified Principal + OrgScopeClaims"| DOM["MOD-02 to MOD-18 & SUB-AI-01"]
```

### Diagram 3.2 — Login, MFA & Refresh Token Rotation Sequence
```mermaid
sequenceDiagram
    participant C as Client
    participant GW as MOD-20 API Gateway
    participant IAM as MOD-01 Auth Service
    participant AUD as MOD-19 Audit Store
    C->>GW: POST /api/v1/auth/login
    GW->>IAM: Forward (Rate-Limited + Correlation ID)
    IAM->>IAM: Verify Argon2id + Check Lockout
    IAM-->>C: MFA Challenge (if Privileged/Enabled)
    C->>IAM: POST /api/v1/auth/mfa/verify
    IAM-->>C: Signed JWT (<= 15m) + Rotating Refresh Token
    IAM->>AUD: Emit auth.login.succeeded AuditEvent
```

## 4. Functional Requirements (`FR-IAM-001` to `FR-IAM-025`)

| Requirement ID | Title | Specification Summary & Testable Acceptance Baseline | Priority |
| :--- | :--- | :--- | :---: |
| `FR-IAM-001` | User Account Provisioning & Lifecycle | Provision canonical `UserAccount` records (`user_id UUID`) with states `PENDING`, `ACTIVE`, `LOCKED`, `SUSPENDED`, `DEACTIVATED`. | `Must Have` |
| `FR-IAM-002` | Argon2id Password Hashing (`FR-AUTH-001`) | Hash all local authentication passwords using Argon2id with unique per-user salts; never persist or log plaintext passwords. | `Must Have` |
| `FR-IAM-003` | Rotating Refresh Token Sessions (`FR-AUTH-001`) | Issue short-lived signed JWT access tokens (`<= 15m`) paired with opaque rotating refresh tokens stored hashed in `RefreshTokenSession` with reuse detection. | `Must Have` |
| `FR-IAM-004` | RS256/EdDSA Asymmetric Signing & JWKS Endpoint | Sign access tokens asymmetrically and publish active/retiring public keys at `/.well-known/jwks.json` / `/api/v1/auth/jwks` for `MOD-20` edge verification. | `Must Have` |
| `FR-IAM-005` | Canonical JWT Claim Schema | Include canonical claims (`sub`, `user_id`, `roles[]`, `scopes[]`, optional `student_id`, `employee_id`, `academic_faculty_id`, `department_id`, `jti`, `iat`, `exp`) in verified tokens. | `Must Have` |
| `FR-IAM-006` | Multi-Factor Authentication (TOTP / WebAuthn) | Enforce MFA (`MfaFactor`) for all privileged, administrative, finance, examination-controller, governance, security, and integration roles (`USER_ROLES.md`). | `Must Have` |
| `FR-IAM-007` | Account Lockout & Brute-Force Protection | Track failed login attempts in `AccountLockoutRecord` and apply progressive backoff and temporary lockout without leaking account existence. | `Must Have` |
| `FR-IAM-008` | Password Reset & Secure Recovery Flow | Issue single-use, time-bound (`<= 15m`), hashed `PasswordResetToken` records delivered via `MOD-13` and invalidate active sessions upon reset. | `Must Have` |
| `FR-IAM-009` | Enterprise RBAC Role Catalog (`FR-AUTH-002`) | Maintain the authoritative enterprise `Role` taxonomy (`ROLE_GUEST`, `ROLE_APPLICANT`, `ROLE_STUDENT`, `ROLE_FACULTY`, `ROLE_HOD`, `ROLE_EXAM_OFFICER`, `ROLE_EXAM_CONTROLLER`, `ROLE_FINANCE_OFFICER`, `ROLE_SYS_ADMIN`, plus module-mapped functional roles). | `Must Have` |
| `FR-IAM-010` | Fine-Grained Permission Registry | Maintain `Permission` records formatted as `<domain>:<resource>:<action>` (e.g., `exam:marks:approve`, `finance:ledger:post`, `integration:routes:write`). | `Must Have` |
| `FR-IAM-011` | Organizational Unit Scoping (ABAC / Scope Claims) | Bind `UserRoleAssignment` records to explicit `OrgScopeClaim` units (`academic_faculty_id`, `department_id`, `programme_id`, `hostel_id`, `term_id`) per `ACCESS_CONTROL_POLICY.md`. | `Must Have` |
| `FR-IAM-012` | Deny-by-Default Authorization Evaluation | Evaluate all permission requests with strict deny-by-default semantics; unmapped permissions or expired assignments fail closed. | `Must Have` |
| `FR-IAM-013` | Separation of Duties (SoD) Policy Enforcement | Enforce `SoDPolicyRule` constraints blocking mutually exclusive role pairs or self-approval of high-risk academic, financial, governance, and integration actions. | `Must Have` |
| `FR-IAM-014` | Time-Bound Privileged & Delegated Access Grants | Support temporary `DelegatedAccessGrant` records with mandatory start/end timestamps, approver ID, and automatic revocation at expiry (coordinated with `MOD-19`). | `Must Have` |
| `FR-IAM-015` | Immediate Session & Token Revocation Sync (`<= 5s`) | Emit `iam.token.revoked` and `iam.user.role_changed` events via `MOD-20` outbox so gateway and modules enforce revocations within `<= 5 seconds`. | `Must Have` |
| `FR-IAM-016` | Global Logout & Active Session Management | Allow users and security admins to list active sessions and revoke individual devices or all sessions atomically. | `Must Have` |
| `FR-IAM-017` | Service Account & Machine Identity Management | Provision least-privilege `ServiceAccount` identities for internal modules, background workers, and `SUB-AI-01` (`ai_rag_service`). | `Must Have` |
| `FR-IAM-018` | Institutional SSO Federation Link (`MOD-20` ACL) | Maintain `IdpFederationLink` mapping external OIDC/SAML subjects (via `MOD-20` `SYNTHETIC_ONLY` mock IdP until authorized) to canonical `user_id`. | `Should Have` |
| `FR-IAM-019` | Signing Key Rotation Governance | Support zero-downtime JWT signing key rotation (`SigningKeyMetadata`) with overlap windows so in-flight tokens remain verifiable until natural expiry. | `Must Have` |
| `FR-IAM-020` | Applicant-to-Student Role Transition | Atomically grant `ROLE_STUDENT` (binding canonical `student_id` from `MOD-03`) when `admission.enrollment.approved` is confirmed. | `Must Have` |
| `FR-IAM-021` | Student-to-Alumni Role Transition | Transition graduating students from `ROLE_STUDENT` to `ROLE_ALUMNI` upon verified `exam.graduation.confirmed` event from `MOD-04`. | `Should Have` |
| `FR-IAM-022` | Employee Onboarding & Offboarding Sync | Bind `employee_id` and department scopes from `MOD-07`/`MOD-08` and immediately suspend access upon employee separation. | `Must Have` |
| `FR-IAM-023` | Break-Glass Emergency Access Governance | Coordinate tightly audited break-glass admin accounts strictly under `MOD-19` MFA, dual-control alerts, and mandatory post-use review. | `Must Have` |
| `FR-IAM-024` | Immutable Auth Audit Emission to MOD-19 | Emit structured `AuditEvent` records to `MOD-19` (`audit` schema) for all logins, failures, MFA changes, role grants, SoD blocks, and revocations. | `Must Have` |
| `FR-IAM-025` | Synthetic-Only Identity Fixtures & Termux Parity | Operate cleanly on SQLite `3.35+` / PostgreSQL `15+` with 100% synthetic test users and zero real university credentials. | `Must Have` |

## 5. Conceptual Data Model (`iam` Logical Schema — 18 Entities)

| # | Entity | Primary Key | Key Attributes | Schema | Classification |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `01` | **`UserAccount`** | `user_id` (UUID) | `username`, `email_norm`, `status`, `mfa_enabled`, `linked_student_id`, `linked_employee_id`, `created_at` | `iam` | Confidential PII |
| `02` | **`CredentialRecord`** | `credential_id` (UUID) | `user_id`, `password_hash_argon2id`, `password_updated_at`, `must_rotate` | `iam` | Restricted Security |
| `03` | **`MfaFactor`** | `factor_id` (UUID) | `user_id`, `factor_type` (`TOTP`/`WEBAUTHN`), `secret_ref`, `verified_at`, `status` | `iam` | Restricted Security |
| `04` | **`RefreshTokenSession`** | `session_id` (UUID) | `user_id`, `token_family_id`, `token_hash`, `device_meta`, `expires_at`, `revoked_at` | `iam` | Restricted Security |
| `05` | **`Role`** | `role_id` (UUID) | `role_code`, `display_name`, `mfa_required`, `is_privileged`, `status` | `iam` | Internal Governance |
| `06` | **`Permission`** | `permission_id` (UUID) | `permission_code`, `owning_module`, `resource`, `action`, `description` | `iam` | Internal Governance |
| `07` | **`RolePermissionBinding`** | `binding_id` (UUID) | `role_id`, `permission_id`, `granted_by`, `granted_at` | `iam` | Internal Governance |
| `08` | **`UserRoleAssignment`** | `assignment_id` (UUID) | `user_id`, `role_id`, `scope_id`, `effective_from`, `effective_to`, `approved_by` | `iam` | Internal Governance |
| `09` | **`OrgScopeClaim`** | `scope_id` (UUID) | `scope_type` (`FACULTY`/`DEPT`/`PROGRAMME`/`HOSTEL`), `target_unit_id` (UUID) | `iam` | Internal Operational |
| `10` | **`SoDPolicyRule`** | `sod_rule_id` (UUID) | `rule_code`, `conflicting_role_a`, `conflicting_role_b`, `enforcement_mode` | `iam` | Internal Governance |
| `11` | **`DelegatedAccessGrant`** | `grant_id` (UUID) | `grantor_user_id`, `grantee_user_id`, `role_id`, `scope_id`, `expires_at`, `reason` | `iam` | Internal Governance |
| `12` | **`ServiceAccount`** | `service_account_id` (UUID) | `service_code`, `owning_module_or_sub`, `allowed_scopes[]`, `status` | `iam` | Confidential Operational |
| `13` | **`IdpFederationLink`** | `fed_link_id` (UUID) | `user_id`, `idp_connector_code`, `external_subject`, `linked_at` | `iam` | Confidential Operational |
| `14` | **`SigningKeyMetadata`** | `kid` (UUID/String) | `algorithm`, `public_jwk_json`, `private_key_ref`, `status`, `rotates_at` | `iam` | Restricted Security |
| `15` | **`PasswordResetToken`** | `reset_id` (UUID) | `user_id`, `token_hash`, `expires_at`, `used_at` | `iam` | Restricted Security |
| `16` | **`AccountLockoutRecord`** | `lockout_id` (UUID) | `user_id`, `failed_attempts`, `locked_until`, `last_attempt_at` | `iam` | Internal Security |
| `17` | **`RevocationEvent`** | `revocation_id` (UUID) | `subject_type`, `subject_id`, `jti_or_session_id`, `revoked_at`, `reason` | `iam` | Internal Security |
| `18` | **`ModuleRoleMapping`** | `map_id` (UUID) | `module_code`, `local_role_code` (e.g., `RL-V01`), `enterprise_role_id` | `iam` | Internal Governance |

## 6. Conceptual REST API Specification (`/api/v1/auth/*` & `/api/v1/iam/*` — 20 Endpoints)

All endpoints follow `API_ARCHITECTURE.md`: HTTPS (TLS 1.3), RFC 9457 (`application/problem+json`) errors, `{data, meta}` pagination, W3C Trace Context, and zero response compression on token-issuance responses (`FR-INT-098`).

| # | Method | Path | Purpose | Required Permission / Auth |
| :--- | :---: | :--- | :--- | :--- |
| `01` | `POST` | `/api/v1/auth/login` | Authenticate user credentials and initiate MFA or issue token pair | Public (Rate-Limited) |
| `02` | `POST` | `/api/v1/auth/mfa/verify` | Verify TOTP/WebAuthn challenge to complete privileged login | Pending-MFA Token |
| `03` | `POST` | `/api/v1/auth/token/refresh` | Rotate refresh token and mint fresh JWT access token | Valid Refresh Token |
| `04` | `POST` | `/api/v1/auth/logout` | Revoke current refresh session and emit revocation event | Authenticated |
| `05` | `POST` | `/api/v1/auth/logout-all` | Revoke all active sessions for the current user | Authenticated |
| `06` | `GET` | `/api/v1/auth/jwks` | Publish active and grace-window public signing keys (JWKS) | Public / Internal |
| `07` | `POST` | `/api/v1/auth/password/reset-request` | Initiate rate-limited password reset via `MOD-13` | Public (Rate-Limited) |
| `08` | `POST` | `/api/v1/auth/password/reset-confirm` | Confirm reset token, update Argon2id hash, revoke sessions | Valid Reset Token |
| `09` | `GET` | `/api/v1/auth/me` | Return authenticated principal profile, roles, and active scopes | Authenticated |
| `10` | `POST` | `/api/v1/iam/users` | Provision a new canonical `UserAccount` | `iam:users:write` |
| `11` | `GET` | `/api/v1/iam/users` | List/filter user accounts (`{{data, meta}}` pagination) | `iam:users:read` |
| `12` | `PATCH` | `/api/v1/iam/users/{user_id}/status` | Suspend, unlock, or deactivate a user account | `iam:users:admin` + MFA |
| `13` | `GET` | `/api/v1/iam/roles` | List enterprise roles and module role mappings | `iam:roles:read` |
| `14` | `POST` | `/api/v1/iam/roles` | Create a new enterprise role with SoD metadata | `iam:roles:write` + MFA |
| `15` | `GET` | `/api/v1/iam/permissions` | List registered `<domain>:<resource>:<action>` permissions | `iam:roles:read` |
| `16` | `POST` | `/api/v1/iam/users/{user_id}/assignments` | Assign scoped role to user (enforcing `SoDPolicyRule`) | `iam:assignments:write` + MFA |
| `17` | `DELETE` | `/api/v1/iam/users/{user_id}/assignments/{assignment_id}` | Revoke role assignment and emit `iam.user.role_changed` | `iam:assignments:write` + MFA |
| `18` | `POST` | `/api/v1/iam/delegations` | Create time-bound `DelegatedAccessGrant` | `iam:delegations:write` + MFA |
| `19` | `POST` | `/api/v1/iam/service-accounts` | Register least-privilege machine identity (e.g., `SUB-AI-01`) | `iam:services:write` + MFA |
| `20` | `POST` | `/api/v1/iam/keys/rotate` | Rotate JWT signing key with grace overlap window | `iam:keys:admin` + MFA |

## 7. Non-Functional Requirements (`NFR-IAM-01` to `NFR-IAM-06`)

| NFR ID | Category | Planned Design Target |
| :--- | :--- | :--- |
| `NFR-IAM-01` | **Password Security** | Argon2id memory-hard hashing; zero plaintext credential persistence or logging. |
| `NFR-IAM-02` | **Token Verification Latency** | Local JWKS signature verification at `MOD-20` `<= 5 ms` (`p95`). |
| `NFR-IAM-03` | **Revocation Propagation** | Session/role revocation events propagate to `MOD-20` cache within `<= 5 seconds`. |
| `NFR-IAM-04` | **Fail-Closed Auth** | Auth/RBAC evaluation always fails closed on unknown roles, expired keys, or invalid claims. |
| `NFR-IAM-05` | **Audit Completeness** | `100%` of auth/MFA/role/SoD events emit correlated records to `MOD-19`. |
| `NFR-IAM-06` | **Local Termux Parity** | Full `MOD-01` unit and synthetic auth test suite runs offline on Python `3.11+` + SQLite `3.35+`. |

## 8. Document Revision History

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial standalone specification for `MOD-01` authored under Phase 02 Harmonization (`COR-02`, resolving `AUD-FND-002`). |
