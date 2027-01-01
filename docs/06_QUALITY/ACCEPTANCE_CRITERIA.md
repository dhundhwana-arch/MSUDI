# Acceptance Criteria — MSU DI

## 1. Version 1.0.0 Foundation Acceptance Criteria

| ID | Criterion | Verification Method | Target |
|---|---|---|---|
| `AC-FND-01` | All required root, documentation, schema, validator, test, and release files exist | `tools/project_validator.py` | 100% present |
| `AC-FND-02` | Zero empty (0-byte) or whitespace-only files in repository | `tools/project_validator.py` | 0 empty files |
| `AC-FND-03` | All internal relative Markdown links resolve to existing files | `tools/project_validator.py` | 0 broken links |
| `AC-FND-04` | All Mermaid diagrams have balanced fences and valid diagram headers | `tools/project_validator.py` | 0 syntax errors |
| `AC-FND-05` | `schemas/requirements.schema.json` is valid JSON defining all mandatory fields | JSON parse + validator check | Valid JSON Schema |
| `AC-FND-06` | `tests/test_project_validator.py` executes and passes all positive & negative cases | `python3 -m unittest` | 100% pass, exit code `0` |
| `AC-FND-07` | UI Design Restriction honored (no invented color palettes, layouts, or visual themes) | Manual & technical audit | Compliant |
| `AC-FND-08` | Institutional disclaimer clearly present; zero unauthorized MSU access or real PII | Manual & technical audit | Compliant |
| `AC-FND-09` | `MSU-DI-FOUNDATION-v1.0.0.zip` readable, clean of caches/secrets, matches `.sha256` | `zipfile.testzip()` + SHA-256 check | Verified |

## 2. Future Prototype Phase Acceptance Criteria (Planned)

- **Authentication & RBAC (Phase 4):** Passing unit/integration tests for Argon2id login, MFA verification, refresh-token rotation/reuse revocation, and cross-department HTTP `403` denial.
- **Database (Phase 5):** Reversible Alembic migrations verified on both SQLite (Termux) and PostgreSQL (CI), plus deterministic synthetic seed generator.
- **Independent Technical Evaluation (Phase 13):** External architect review checklist completed with zero unresolved `SEV-1` or `SEV-2` security defects.
