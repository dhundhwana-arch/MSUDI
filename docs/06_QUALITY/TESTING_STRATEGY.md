# Testing Strategy — MSU DI

## 1. Testing Philosophy

MSU DI enforces **evidence-based verification**: no test is ever claimed to have passed unless it was genuinely executed against real code and recorded honestly. Testing starts at Version `1.0.0` with automated verification of the repository validator itself.

## 2. Test Pyramid

| Layer | Scope | Tooling | Current Status |
|---|---|---|---|
| **Layer 1: Foundation & Static Validation** | Repository structure, non-empty files, JSON schema syntax, Markdown link/Mermaid checks, naming conventions | `tools/project_validator.py` (Python stdlib) | Implemented & Tested |
| **Layer 2: Unit Tests** | Pure business logic, validators, state machines, eligibility rules, cryptographic helpers | Python `unittest` (v1.0.0), `pytest` (Phase 4+) | Implemented for Validator; Planned for App |
| **Layer 3: Integration & Contract Tests** | FastAPI endpoints, SQLite/PostgreSQL migrations, RBAC/ABAC boundary enforcement, OpenAPI contract validation | `httpx` / FastAPI `TestClient` + PostgreSQL in CI | Planned (Phases 4–8) |
| **Layer 4: Security & Negative Authorization Tests** | IDOR attempts, Separation-of-Duties violations, rate-limit triggers, SAST (`bandit`), dependency audit (`pip-audit`) | Automated security test suite + CI scanners | Planned (Phase 10) |
| **Layer 5: Accessibility, Performance & DR Tests** | WCAG 2.1 AA checks, synthetic load testing (exam result peak), PostgreSQL backup restore drills | Lighthouse/axe, Locust/k6 (synthetic), restore scripts | Planned (Phases 11–12) |

## 3. Termux-Compatible Local Test Execution

All Foundation tests run directly on Android Termux without external dependencies:

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## 4. Synthetic Test Fixtures Policy

- Every automated test must create isolated temporary directories or ephemeral in-memory/temp databases and clean them up automatically.
- Zero reliance on live networks, university portals, or real personal records.
