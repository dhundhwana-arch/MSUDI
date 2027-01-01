# Staging Security Configuration Guide

- **Scope:** Non-production staging (`MSU_DI_ENV=staging`) with 100% synthetic data
- **Security Posture:** Hardened prototype controls; **not** a production security certification.

## 1. Secret Management & Key Lifecycle (`P6-FND-009`)

1. **Zero Hardcoded Secrets:** No database passwords, JWT secrets, or API keys are committed to Git or CI logs.
2. **Credential Redaction:** `backend/msudi/db/postgres_compat.py` provides `redact_dsn(dsn)`, replacing passwords with `[REDACTED]` before any diagnostic output.
3. **Persistent Multi-Key JWT Ring:** Staging deployments inject `MSU_DI_JWT_KEYS_JSON` (JSON object mapping `kid` -> secret) from an external secret store (e.g., HashiCorp Vault, AWS Secrets Manager, or GCP Secret Manager) so rotated signing keys survive worker restarts without invalidating active sessions.
4. **Upgrade Path to Production:** Replace HS256 symmetric secrets with KMS-backed asymmetric `RS256` or `EdDSA` keys publishing only public JWK material at `GET /api/v1/auth/jwks`.

## 2. Database Transport & Least-Privilege Roles

| Role | Intended Consumer | Allowed Privileges | DSN Environment Variable |
| :--- | :--- | :--- | :--- |
| `msudi_migrator` | CI / release migration job only | DDL (`CREATE`, `ALTER`, `INDEX`) | Ephemeral CI / migration runner only |
| `msudi_app` | Core API monolith (`MOD-01`–`MOD-20`) | `SELECT`, `INSERT`, `UPDATE`, `DELETE` (no `DROP`/`ALTER`) | `MSU_DI_DATABASE_URL` (`sslmode=require`+) |
| `msudi_ai_ro` | `SUB-AI-01` read-only retrieval facade | `SELECT` only on approved public/published views | `MSU_DI_READONLY_DATABASE_URL` (`sslmode=require`+) |

- **Mandatory Staging TLS:** `load_config(env="staging")` rejects any PostgreSQL DSN lacking `sslmode=require`, `sslmode=verify-ca`, or `sslmode=verify-full`.

## 3. OpenAPI & HTTP Transport Controls (`P6-FND-006`)

- Every response includes `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Cache-Control: no-store`, and `Content-Security-Policy: default-src 'none'; frame-ancestors 'none'`.
- OpenAPI 3.1 explicitly documents `BearerAuth` (`http` / `bearer` / `JWT`) on every protected route and RFC 9457 `application/problem+json` error payloads (`400`, `401`, `403`, `404`, `422`, `500`).
- CI workflow `.github/workflows/ci.yml` retains least-privilege `permissions: { contents: read }` and uses strictly ephemeral credentials inside the isolated `postgres:16-alpine` service container.

## 4. Remaining Pre-Production Security Prerequisites

- Asymmetric KMS-backed JWT signing (`RS256`/`EdDSA`)
- Distributed rate limiting and lockout state via Redis cluster (replacing in-memory rate-limit counters)
- PostgreSQL Row-Level Security (RLS) policies aligned with department/faculty scopes
- PostgreSQL advisory transaction lock (`pg_advisory_xact_lock`) for multi-container Tier 1 audit serialization
- Independent external penetration test and institutional security sign-off
