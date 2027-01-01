# MSU DI — IAM & Security Audit (Phase 06)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-SEC-001` |
| **Audit Scope** | `MOD-01` IAM, `MOD-19` Security & Compliance, Core Security & Audit Chain |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Zero security code modifications |

---

## 1. Executive Summary

The MSU DI security foundation (`backend/msudi/core/security.py`, `backend/msudi/core/audit.py`, `backend/msudi/modules/iam/service.py`, `backend/msudi/modules/institutional_core/services.py`) demonstrates strong architectural alignment with `MSU-DI-REQ-BL-2.0.0` for a prototype:
- **Zero SQL injection vulnerabilities** across all `35` backend Python files.
- **PBKDF2-HMAC-SHA256** password hashing with per-user random salts and constant-time comparison (`hmac.compare_digest`).
- **Rotating HS256 JWT signing keys** with `kid` header lookup and `/auth/jwks` exposure, refresh-token rotation with session revocation, TOTP/OTP MFA step-up verification enforced on `23` privileged routes, and a **SHA-256 hash-chained `audit_logs` ledger**.

Four concrete security/authorization findings require remediation prior to staging or multi-user rollout:
1. **`P6-FND-004` (P1):** `SUB-AI-01` shares the writable SQLite connection instead of a DB-enforced read-only connection (`mode=ro`) or `MOD-20` facade.
2. **`P6-FND-005` (P2):** `audit_logs` hash-chain append lacks `BEGIN IMMEDIATE` serialization under concurrent multi-threaded ASGI writes.
3. **`P6-FND-007` (P2):** Two authenticated routes (`GET /api/v1/faculty/me/workspace` and `POST /api/v1/placements/opportunities/{opportunity_id}/apply`) enforce `auth_required=True` without explicit RBAC role/permission checks.
4. **`P6-FND-009` (P2):** JWT signing keys and login brute-force rate-limit counters are stored only in process memory and reset on server restart.

---

## 2. Authentication, Session & Token Lifecycle Audit

| Security Control | Implementation Location | Verified Behavior | Assessment |
| :--- | :--- | :--- | :--- |
| **Password Hashing** | `backend/msudi/core/security.py` | PBKDF2-HMAC-SHA256 with random salt & constant-time compare | Strong (prototype-grade) |
| **Access & Refresh Tokens** | `backend/msudi/core/security.py:105-119`, `iam/service.py` | HS256 JWTs with `kid`, expiry (`exp`), `jti`, session tracking in `iam__sessions` | Functional; in-memory key store resets on restart (`P6-FND-009`) |
| **MFA Step-Up** | `iam/service.py`, `router.py` | `23` privileged/sensitive endpoints enforce `mfa_required=True` via token `amr`/MFA claim | Verified across `MOD-01`, `MOD-17`, `MOD-19`, `MOD-20` |
| **Session Revocation** | `iam/service.py` | Single session revoke (`iam.session.revoked`) and global revoke (`iam.user.sessions_revoked_all`) persisted in `iam__sessions` | Verified in `test_mod01_iam_and_api.py` |
| **Password Reset** | `iam/service.py` | Time-bounded single-use token stored hashed; emits `notifications.password_reset.requested` outbox event | Verified; outbox consumer not yet active (`P6-FND-003`) |
| **Login Rate Limiting** | `backend/msudi/core/security.py` | Tracks failed login attempts per identifier/IP in process memory | Resets on restart; non-distributed (`P6-FND-009`) |

---

## 3. Route Authorization Matrix (`97` Routes)

Live route inspection of the instantiated `MSUDIApplication` confirmed `97` registered routes with `0` collisions:

| Authorization Tier | Route Count | Examples & Audit Notes |
| :--- | :---: | :--- |
| **Unauthenticated (Public)** | `7` | `/health`, `/auth/login`, `/auth/mfa/verify`, `/auth/token/refresh`, `/auth/jwks`, `/auth/password/reset-request`, `/auth/password/reset-confirm` — All legitimately public. |
| **Authenticated Only (No RBAC Permission)** | `9` | Includes self-service auth/AI routes (`/auth/me`, `/auth/logout`, `/ai/query`, etc.) **plus 2 over-permissive domain routes flagged in `P6-FND-007`**. |
| **Authenticated + RBAC Permission** | `58` | Enforces explicit `module:resource:action` permission strings checked against `iam__role_permissions`. |
| **Authenticated + RBAC + MFA Step-Up** | `23` | Covers IAM role/key management, governance approvals, security incident/policy administration, and integration client/webhook configuration. |
| **Total** | **`97`** | **Zero unguarded administrative or write-mutation endpoints outside the 2 `P6-FND-007` routes.** |

### Detailed Finding `P6-FND-007` — Missing Explicit RBAC Guards
1. **`GET /api/v1/faculty/me/workspace`** (`academic_core`): Enforces `auth_required=True` without requiring a faculty role or `faculty:workspace:read` permission. Any authenticated student or external user can invoke the endpoint (even if returning empty/self-scoped data, it violates least-privilege route-level authorization).
2. **`POST /api/v1/placements/opportunities/{opportunity_id}/apply`** (`campus_services`): Enforces `auth_required=True` without requiring a student/alumni role or `placements:apply` permission, allowing faculty or admin accounts to submit placement applications.

---

## 4. Tamper-Evident Audit Logging & `MOD-19` Security Controls

- **Audit Chain (`backend/msudi/core/audit.py`):** Every privileged mutation writes an append-only row into `audit_logs` containing `actor_id`, `action`, `resource_type`, `resource_id`, `outcome`, `prev_hash`, and `entry_hash = SHA-256(...)`. Integrity verification (`verify_audit_chain`) is tested and passing.
- **Concurrency Caveat (`P6-FND-005`):** Because `append_audit_log()` reads the previous hash and inserts without `BEGIN IMMEDIATE` or a write mutex, concurrent requests in multi-threaded FastAPI/Uvicorn workers can race and break chain continuity.
- **`MOD-19` Security & Compliance (`institutional_core/services.py`):** Implements security policy management, incident logging/lifecycle, and access reviews, all gated behind RBAC + MFA step-up.
- **Production Cryptography Roadmap:** Before production deployment, migrate from symmetric HS256 in-memory keys to asymmetric **RS256/EdDSA** keys backed by a KMS/HSM (e.g., Vault or cloud KMS), persist rate-limit counters in Redis, and enforce TLS 1.3 + HSTS at the reverse proxy.
