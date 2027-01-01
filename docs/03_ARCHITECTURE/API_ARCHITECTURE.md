# API Architecture — MSU DI

All backend capabilities expose a consistent, contract-first REST API (Status: **Planned** for Phases 4–8).

## 1. Design Standards

- **Protocol:** HTTPS only (TLS 1.3 preferred).
- **Versioning:** Explicit URI major versioning (`/api/v1/<domain>/<resource>`). Breaking changes require `/api/v2/` with a documented deprecation window.
- **Contract-First Specification:** FastAPI auto-generates an OpenAPI 3.1 schema verified in CI against breaking-change checks.
- **Naming Conventions:** Plural lowercase kebab-case nouns for resources (e.g., `/api/v1/academic/courses`, `/api/v1/exam/hall-tickets`). Actions that do not map cleanly to CRUD use explicit sub-resource verbs (e.g., `POST /api/v1/exam/results/{id}/publish`).

## 2. Request & Response Envelope

### Standard Collection Response

```json
{
  "data": [],
  "meta": {
    "page": 1,
    "page_size": 25,
    "total_items": 0,
    "correlation_id": "req-uuid-v4"
  }
}
```

### Standard Error Response (RFC 9457 Problem Details)

```json
{
  "type": "https://msu-di.local/errors/forbidden",
  "title": "Insufficient Permissions",
  "status": 403,
  "detail": "Role ROLE_FACULTY cannot publish final examination results.",
  "instance": "/api/v1/exam/results/42/publish",
  "correlation_id": "req-uuid-v4"
}
```

Never leak stack traces, SQL queries, or internal file paths in API error responses.

## 3. Idempotency, Pagination & Rate Limiting

- **Idempotency:** State-changing financial, admission, and registration `POST` endpoints require an `Idempotency-Key` header to prevent duplicate submissions on unstable mobile networks.
- **Pagination:** All list endpoints enforce bounded pagination (`default: 25`, `max: 100`) and deterministic sorting.
- **Rate Limiting:** Tiered limits per IP and authenticated principal:
  - Authentication endpoints (`/api/v1/auth/login`, `/mfa/verify`): Strict burst limit (e.g., 5 requests/minute).
  - Standard API reads/writes: Moderate authenticated quota.
  - AI/RAG query endpoints: Dedicated per-user token/request quota to prevent compute exhaustion.

## 4. Security Headers & CORS

Every API response must include `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: no-referrer`, `Strict-Transport-Security` (when served over HTTPS), and an explicit allowlisted `Access-Control-Allow-Origin` (never wildcard `*` with credentials).
