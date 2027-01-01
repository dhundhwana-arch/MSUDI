# Maintenance Plan — MSU DI

## 1. Routine Maintenance Cadence

| Activity | Cadence | Scope | Environment |
|---|---|---|---|
| Repository Validation & Test Run | Every commit / PR | `project_validator.py` + `unittest` | Termux & CI |
| Dependency & Security Advisory Review | Monthly (or immediately on Critical CVE) | Python packages, Node packages (Phase 7+), base container images | CI / Dev |
| Documentation & ADR Currency Audit | Per Minor Release | Verify status labels, roadmap alignment, and links | Repository |
| Database Maintenance (`VACUUM`, index bloat, slow-query review) | Monthly (Planned) | PostgreSQL query plans and storage health | Staging / Future Prod |
| Backup Restore Drill | Monthly (Planned) | Verify RPO/RTO and backup decryption | Isolated Restore Env |

## 2. Deprecation & Compatibility Policy

- Breaking API changes require incrementing the major URI version (`/api/v2/`) and maintaining `/api/v1/` through a documented sunset window with `Deprecation` HTTP headers.
- Schema breaking changes to `schemas/requirements.schema.json` require a `MAJOR` version bump and migration notes in `CHANGELOG.md`.

## 3. Technical Debt Management

- All intentional shortcuts or deferred items must be logged in [Open Questions](../09_RESEARCH/OPEN_QUESTIONS.md) or [Risk Register](../08_ROADMAP/RISK_REGISTER.md) rather than left undocumented in source code.
