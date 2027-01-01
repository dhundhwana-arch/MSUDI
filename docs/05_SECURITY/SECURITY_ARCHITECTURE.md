# Security Architecture — MSU DI

- **Status:** Architectural Design Complete (`v1.0.0`); Runtime Security Controls Planned for Phases 4 & 10.
- **Honesty Notice:** Documenting security architecture does not make an unbuilt system secure. Every control below requires implementation, automated testing, and independent security verification prior to any real-world use.

---

## 1. Security Objectives

1. **Confidentiality:** Protect student, faculty, examination, welfare, and financial records from unauthorized disclosure.
2. **Integrity:** Prevent unauthorized tampering with examination grades, admission merit lists, financial ledgers, and audit trails.
3. **Availability:** Maintain resilient access to core academic portals and protect against volumetric or application-layer denial of service.
4. **Accountability & Non-Repudiation:** Ensure every privileged or sensitive mutation is cryptographically and logically attributable to an authenticated actor.

## 2. Trust Boundaries

```mermaid
flowchart LR
    Internet["Untrusted Zone: Public Internet / Campus Wi-Fi"] -->|"TB-1: TLS 1.3 + Rate Limit"| Edge["DMZ: Reverse Proxy / WAF"]
    Edge -->|"TB-2: Validated HTTP + Correlation ID"| App["Application Zone: FastAPI Modular Monolith"]
    App -->|"TB-3: Parameterized SQL + Least-Priv DB Role"| DB["Restricted Data Zone: PostgreSQL + Audit Store"]
    App -->|"TB-4: Sanitized Non-PII Prompt + Citation Guard"| AI["Isolated AI Zone: RAG Engine + Public Vector Index"]
    App -->|"TB-5: Signed ACL Adapter + Strict Timeout"| Ext["External Zone: Mock / Future Authorized Gateways"]
```

## 3. Authentication Architecture

- **Password Hashing:** Argon2id (memory-hard, GPU-resistant) with per-user cryptographic salts; plaintext or weak hashes (MD5/SHA-1/SHA-256) are strictly forbidden.
- **Account Lockout & Throttling:** Progressive exponential backoff and IP/account rate limiting on login and MFA endpoints to mitigate credential stuffing and brute-force attacks.
- **Future SSO Readiness:** Authentication module exposes an OIDC/SAML 2.0 adapter boundary (`Requires Institutional Authorization`) so institutional identity providers can be integrated without rewriting downstream modules.

## 4. Authorization (RBAC + Scoped ABAC)

- **Default Deny:** Every endpoint requires explicit authentication and permission declaration unless explicitly marked `@public`.
- **Two-Layer Enforcement:**
  1. *Role Check (RBAC):* Does the actor hold a role granted the requested permission (e.g., `exam:marks:enter`)?
  2. *Resource Scope Check (ABAC):* Does the target resource belong to the actor's assigned course, department, hostel, or own student UUID?
- **Separation of Duties:** Enforced programmatically in the service layer for examination result publication and financial refunds. See [Access Control Policy](ACCESS_CONTROL_POLICY.md).

## 5. Multi-Factor Authentication (MFA)

- **Mandatory Roles:** `ROLE_HOD`, `ROLE_EXAM_OFFICER`, `ROLE_EXAM_CONTROLLER`, `ROLE_FINANCE_OFFICER`, `ROLE_ADMISSION_OFFICER`, `ROLE_WELFARE_OFFICER`, `ROLE_EXECUTIVE`, `ROLE_SYS_ADMIN`.
- **Supported Factors:** RFC 6238 TOTP authenticator apps and FIDO2/WebAuthn hardware/platform passkeys.
- **Recovery Codes:** 10 single-use high-entropy recovery codes stored exclusively as Argon2id hashes.

## 6. Session Security

- **Access Tokens:** Short-lived (`<= 15 minutes`) signed JWTs (EdDSA/RS256) containing minimal claims (`sub`, `roles`, `scope`, `mfa_verified`, `jti`, `exp`).
- **Refresh Tokens:** Opaque, high-entropy tokens stored hashed in PostgreSQL, delivered via `HttpOnly`, `Secure`, `SameSite=Strict` cookies, with **automatic rotation on every use** and **reuse detection** (reusing a rotated token revokes the entire token family).

## 7. Data Protection & Secrets Management

- **In Transit:** TLS 1.3 enforced at edge; HSTS enabled.
- **At Rest:** Database volume encryption plus application-layer AES-256-GCM envelope encryption for Tier-4 fields (MFA seeds, confidential welfare notes).
- **Secrets Management:** Zero secrets in Git. Local prototypes load ephemeral `.env` files ignored by Git; future server deployments use dedicated secret managers (e.g., HashiCorp Vault or cloud KMS) with periodic key rotation.

## 8. Tamper-Evident Audit Trails

- All security-relevant events (login success/failure, MFA changes, role assignments, grade changes, ledger entries, circular publications, denied access attempts) write to `audit.security_events`.
- Each record includes `event_id`, `timestamp_utc`, `actor_id`, `actor_role`, `action`, `resource_type`, `resource_id`, `outcome`, `correlation_id`, and a SHA-256 hash chain linking to the previous audit entry to detect silent deletion or alteration.

## 9. Secure API Design, Vulnerability Management & Monitoring

- **Input Validation:** Strict Pydantic v2 models with explicit length bounds, enum allowlists, and file-type/size validation for uploads (rejecting executable MIME types).
- **Automated Security Scanning (Planned CI):** Static analysis (`bandit`, `ruff`), dependency CVE scanning (`pip-audit` / GitHub Dependabot), and secret scanning (`gitleaks`) on every pull request.
- **Security Monitoring:** Alerting on anomalous failed-login spikes, privilege-escalation attempts, audit-chain verification failures, and bulk data exports.
