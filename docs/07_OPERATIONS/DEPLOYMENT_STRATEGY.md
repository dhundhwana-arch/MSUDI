# Deployment Strategy — MSU DI

## 1. Clear Separation: Developer Device vs. Server Deployment

MSU DI explicitly separates the **local developer workflow** from **future server/cloud deployment** so the Project Owner can build and verify the project on an Android tablet without desktop or paid infrastructure barriers.

| Environment | Hardware / Platform | Runtime Stack | Database | Docker Required? | Status |
|---|---|---|---|---|---|
| **Local Dev (Current)** | Android Tablet + Termux | Python 3.10+, Git | None (v1.0.0) / SQLite (Phases 4–6) | **No** | Active |
| **CI Verification (Planned)** | GitHub Actions (Linux runner) | Python 3.11+, Node 20+ (Phase 7+) | SQLite + PostgreSQL service | Optional (CI managed) | Planned |
| **Staging / Demo (Planned)** | Linux VPS / Cloud VM | Docker Compose, Nginx/Caddy (TLS 1.3), FastAPI, Next.js | Managed PostgreSQL 15+ | Yes (Server-side only) | Planned (Phase 12) |
| **Institutional Pilot** | University On-Premise or Approved Indian Cloud Region | Hardened Containers / Kubernetes, WAF, Object Storage | HA PostgreSQL Cluster + Read Replica | Yes (Server-side only) | Requires Institutional Authorization |

## 2. Environment Promotion Pipeline (Planned)

1. **Local Verification (Termux):** Run `project_validator.py` and `unittest` before `git push`.
2. **Continuous Integration (GitHub Actions):** Automatically run validator, unit/integration tests, PostgreSQL migration tests, SAST (`bandit`), and dependency audit on every push/PR.
3. **Immutable Artifact Build:** Build signed container images (server-side in CI, never required on Android device) tagged with Git commit SHA and SemVer.
4. **Controlled Release:** Deploy to Staging -> run smoke tests & migration checks -> promote only after verification.

## 3. Data Residency Note

For any future institutional pilot in India, all production compute, PostgreSQL storage, backups, and object storage must reside within university on-premise infrastructure or India-region sovereign/approved cloud data centers in accordance with university and statutory requirements.
