# MSU DI — Prototype Developer & Administrator Runbook

- **Project:** MSU DI — MSU Digital Infrastructure (*ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*)
- **Project Owner & Developer:** Divyesh Bambhaniya
- **Frozen Requirements Baseline:** `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`)
- **Scope Notice:** Local modular-monolith prototype runbook (`100%` synthetic data). Visual UI/UX, production Render deployment, and live MSU Baroda integrations are strictly out of scope.

## 1. Environment Setup (Linux, macOS, Windows & Android Termux)

The core MSU DI prototype (`MOD-01`–`MOD-20`, `SUB-AI-01`, SQLite migrations, RBAC/MFA, audit chain, and all core unit tests) runs natively on **Python 3.10+ standard library** with zero mandatory third-party packages.

### Android Termux Setup
```bash
pkg update && pkg upgrade -y
pkg install python git -y
git clone https://github.com/dhundhwana-arch/MSUDI.git ~/MSUDI
cd ~/MSUDI
python3 --version
```

### Desktop Linux / macOS Setup
```bash
git clone https://github.com/dhundhwana-arch/MSUDI.git
cd MSUDI
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Dependency Installation

- **Termux / Zero-Dependency Mode:** No `pip install` is required to run the validator, database migrations, stdlib REST router, or core unit tests.
- **Optional FastAPI + OpenAPI 3.1 HTTP Server Mode:**
```bash
python3 -m pip install -r backend/requirements.txt
```
This installs `fastapi`, `uvicorn`, `pydantic`, and `httpx` and enables `test_fastapi_openapi_adapter_end_to_end`.

## 3. Environment Variables & Configuration

Never commit `.env` files or secrets (`tools/project_validator.py` blocks `.env` files).

| Variable | Default | Description |
| :--- | :--- | :--- |
| `MSU_DI_ENV` | `development` | Allowed values: `development`, `test`, `staging` (`production` is rejected by design). |
| `MSU_DI_DB_PATH` | `data/msudi_prototype.sqlite3` (`:memory:` in `test`) | Path to local SQLite database file. |
| `MSU_DI_JWT_SECRET` | Ephemeral CSPRNG in `dev`/`test` | Required (`>= 32` chars) when `MSU_DI_ENV=staging`. Never commit to Git. |
| `MSU_DI_JWT_ISSUER` | `https://prototype.msudi.local/auth` | JWT `iss` claim value. |
| `MSU_DI_ACCESS_TTL` | `900` | Access token lifetime in seconds (`15` minutes). |
| `MSU_DI_REFRESH_TTL` | `604800` | Refresh token lifetime in seconds (`7` days). |
| `MSU_DI_LOGIN_RATE_LIMIT` | `10` | Max login attempts per minute per client key. |
| `MSU_DI_AI_ENABLED` | `true` | Toggle `SUB-AI-01` (`false` degrades cleanly without affecting `MOD-01`–`MOD-20`). |
| `MSU_DI_AI_PROVIDER` | `synthetic_mock` | Configured AI provider identifier (`synthetic_mock` default; zero external calls). |
| `MSU_DI_AI_MIN_CONFIDENCE` | `0.15` | Minimum cosine similarity score required before answering a RAG query. |
| `MSU_DI_AI_CHUNK_SIZE` | `400` | Maximum character length per indexed document chunk. |
| `MSU_DI_AI_CHUNK_OVERLAP` | `50` | Character overlap between adjacent chunks. |

## 4. Database Initialization & Migration Execution

Migrations (`V001` through `V005`) are forward-only and idempotent, tracked in `schema_migrations`, with `PRAGMA foreign_keys = ON` and `WAL` mode enabled automatically.

```bash
python3 -B -c "
from backend.msudi.api.iam_routes import create_application
app, seed = create_application(env='development', db_path='data/msudi_prototype.sqlite3', seed=True)
print('Migrations applied; routes registered:', len(app.routes))
print('Synthetic admin username:', seed['admin_username'])
app.db.close()
"
```

## 5. Local Prototype Startup

### Option A — In-Process Stdlib Dispatcher (Termux-Safe)
Import `create_application()` from `backend.msudi.api.iam_routes` and invoke `app.dispatch(method, path, headers=..., query=..., body=...)`.

### Option B — FastAPI HTTP Server (When Optional Dependencies Are Installed)
```bash
uvicorn backend.msudi.api.fastapi_app:create_fastapi_app --factory --host 127.0.0.1 --port 8000
```
Verify readiness via `GET http://127.0.0.1:8000/api/v1/health`.

## 6. Test Execution & Repository Validation

Always run with `-B` so Python does not leave `__pycache__` directories behind:

```bash
python3 -B tools/project_validator.py --strict-clean
python3 -B -m unittest discover -s tests -v
```

- On stdlib-only Termux, `test_fastapi_openapi_adapter_end_to_end` is skipped cleanly unless `fastapi` and `httpx` are installed.
- In GitHub Actions CI (`.github/workflows/ci.yml`), `backend/requirements.txt` is installed so all tests—including the FastAPI OpenAPI adapter test—execute automatically.

## 7. Secret Management

- Generate local staging secrets via CSPRNG (`python3 -c "import secrets; print(secrets.token_urlsafe(48))"`) and pass them via environment variables only.
- Rotate JWT signing keys via `POST /api/v1/iam/keys/rotate` (`iam:keys:admin` + MFA).
- Never store passwords, raw bearer tokens, TOTP codes, or API keys in source code, logs, or audit records (`backend/msudi/core/audit.py` automatically redacts sensitive keys to `"[REDACTED]"`).

## 8. AI Provider Configuration & RAG Document Ingestion (`SUB-AI-01`)

`SUB-AI-01` uses replaceable interfaces in `backend/msudi/modules/ai_rag/providers.py` (`EmbeddingProvider`, `VectorStore`, `LLMProvider`). The default mode is `synthetic_mock` (local deterministic sparse embeddings + grounded extractive mock synthesis, zero external API calls).

- **Ingest Synthetic Document (`MFA` + `ai:index:admin`):** `POST /api/v1/ai/documents` with `title`, `content`, `source_module`, `visibility_tier` (`PUBLIC`, `STUDENT`, `FACULTY`, `STAFF`, `ADMIN`), `allowed_roles`, and `is_published: true`. Draft/unpublished documents are rejected (`403`).
- **Read-Only Public Sync (`MFA` + `ai:index:admin`):** `POST /api/v1/ai/index/sync` indexes strictly `PUBLISHED` `MOD-17` policies and `MOD-14` campus events without writing to any core module table.
- **Query Assistant (`ai:query:execute`):** `POST /api/v1/ai/query` enforces caller-scoped RBAC pre-filtering, PII scrubbing, prompt-injection/write-intent blocking, malicious-document sanitization, and mandatory verified citations.

## 9. Permission Configuration (`MOD-01`)

Baseline roles (`SYS_ADMIN`, `STUDENT`, `FACULTY`, `EXAM_CONTROLLER`, `FINANCE_OFFICER`, `WELFARE_OFFICER`) and Separation of Duties rules are seeded idempotently by `backend/msudi/db/seed.py`. Use `POST /api/v1/iam/roles` and `POST /api/v1/iam/users/{user_id}/assignments` (`iam:roles:write` + MFA) to manage custom roles and scoped assignments.

## 10. Audit-Log Inspection & Integrity Verification (`MOD-19`)

- **Verify Hash Chain (`audit:events:read` + MFA):** `GET /api/v1/audit/verify` recomputes SHA-256 links across every row in `audit__audit_events`.
- **Search Security Events (`audit:events:read` + MFA):** `GET /api/v1/security/audit-events/search?outcome=DENIED&module_id=SUB-AI-01`.
- **Check Prototype Security Posture (`audit:events:read` + MFA):** `GET /api/v1/security/posture`.

## 11. Backup & Recovery (`WS-02`)

Use the built-in online SQLite backup utility with SHA-256 verification (`backend/msudi/db/backup.py`):

```bash
python3 -B -c "
from pathlib import Path
from backend.msudi.db.backup import create_verified_backup
meta = create_verified_backup(Path('data/msudi_prototype.sqlite3'), Path('backups/msudi_backup.sqlite3'))
print(meta)
"
```
Keep backup files outside the Git working tree (or in `.gitignore`) so `project_validator.py --strict-clean` remains clean.

## 12. Troubleshooting

- **`forbidden_artifacts` (`__pycache__`) validator failure:** Remove caches (`find . -name '__pycache__' -type d -exec rm -rf {} +`) and always run Python with `python3 -B`.
- **`403 Forbidden` with `MFA-verified session is required`:** Complete `POST /api/v1/auth/mfa/verify` with a valid TOTP code before calling privileged admin/approval/audit/index routes.
- **`SUB-AI-01` returns `REFUSED_EMPTY` or `REFUSED_LOW_CONFIDENCE`:** Confirm published documents are indexed (`GET /api/v1/ai/sources`) and that the caller's role is included in `allowed_roles`.

## 13. Security Limitations & Safe Shutdown / Maintenance

- **Known Prototype Limitations:** SQLite local database (no PostgreSQL Row-Level Security), HS256 prototype JWT signing (RS256/EdDSA planned for server deployment), no live TLS termination, mock-only external connectors (`MOD-20`), and deterministic local mock RAG provider (`SUB-AI-01`). This prototype is **not** production-ready or security-certified.
- **Safe Shutdown & Maintenance:** Close database connections cleanly (`app.db.close()`) so SQLite WAL checkpoints flush to disk, run `create_verified_backup` before schema upgrades, and verify `GET /api/v1/audit/verify` after maintenance.
