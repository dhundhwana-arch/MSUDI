# Staging Environment Architecture

- **Environment Profile:** `MSU_DI_ENV=staging` (strictly isolated from live MSU systems; 100% synthetic data only)
- **Target Scope:** Reproducible non-production staging topology for PostgreSQL 16 integration, load validation, and OpenAPI contract testing.

## 1. Isolated Staging Topology

```mermaid
flowchart TD
    Client["Synthetic Test Client / OpenAPI Tester"] -->|HTTPS TLS 1.3| Proxy["Reverse Proxy / TLS Terminator"]
    Proxy --> App["MSU DI FastAPI Modular Monolith (Uvicorn Workers)"]
    App -->|Primary RW Pool + TLS| PG[("PostgreSQL 16 Primary (msudi_app role)")]
    App -->|SUB-AI-01 Read-Only Pool + TLS| PGRO[("PostgreSQL 16 Read-Only Role (msudi_ai_ro)")]
    App -->|Key Ring Injection| Secrets["External Secret Manager (MSU_DI_JWT_KEYS_JSON)"]
    App -.->|Synthetic Mock Only| MockExt["MOD-20 Mock Connector Registry (No Live External Calls)"]
```

## 2. Environment Separation Matrix

| Dimension | Local Dev / Termux (`development` / `test`) | Staging (`staging`) | Production (`production`) |
| :--- | :--- | :--- | :--- |
| **Database Engine** | SQLite 3 (WAL + `busy_timeout=5000`) | PostgreSQL 15/16+ (`sslmode=require` or higher) | **Out of Scope (Blocked by `config.py`)** |
| **Data Policy** | 100% Synthetic (`@msudi.example`) | 100% Synthetic (`@msudi.example`) | Not authorized |
| **JWT Signing Keys** | Ephemeral CSPRNG or env override | Mandatory `MSU_DI_JWT_SECRET` + `MSU_DI_JWT_KEYS_JSON` | KMS-backed RS256/EdDSA required |
| **External Integrations** | Mock-only (`is_mock_only = 1`) | Mock-only (`is_mock_only = 1`) | Official institutional governance required |
| **AI/RAG Provider** | `synthetic_mock` | `synthetic_mock` or isolated sandbox adapter (`pgvector`) | Governance approval required |

## 3. Configuration Contract (`backend/msudi/core/config.py`)

| Variable | Required in Staging? | Validation Rule |
| :--- | :---: | :--- |
| `MSU_DI_ENV` | Yes | Must be `staging` (`production` is explicitly rejected in prototype builds) |
| `MSU_DI_JWT_SECRET` | Yes | Must be explicitly provided (ephemeral auto-generation is blocked in staging) |
| `MSU_DI_JWT_KEYS_JSON` | Recommended | JSON map `{"kid": "secret"}` preserving rotated keys across worker restarts |
| `MSU_DI_DB_BACKEND` | Yes | `postgresql` (or `sqlite` for local staging smoke tests) |
| `MSU_DI_DATABASE_URL` | Yes (when `postgresql`) | Must use `postgresql://` or `postgres://` and include `sslmode=require|verify-ca|verify-full` |
| `MSU_DI_READONLY_DATABASE_URL` | Recommended | Separate least-privilege `SELECT`-only DSN for `SUB-AI-01` |
| `MSU_DI_DB_POOL_MIN_SIZE` / `MAX_SIZE` | Optional | Defaults `2` / `10` |
| `MSU_DI_DB_SSL_MODE` | Optional | Default `require` in staging |
