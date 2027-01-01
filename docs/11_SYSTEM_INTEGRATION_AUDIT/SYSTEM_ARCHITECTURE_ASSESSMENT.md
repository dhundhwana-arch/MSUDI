# MSU DI — System Architecture Assessment (Phase 06)

- **Audited Commit:** `4583c7397e1d10a1fc71063aeabec5d01d92c1b0` (`v0.5.0-backend-prototype`)
- **Architecture Style:** Local Modular Monolith (Python 3 stdlib core + optional FastAPI OpenAPI 3.1 adapter + SQLite WAL prototype storage with logical `<schema>__<table>` prefixes).

## 1. Structural & Dependency Audit Findings

Static AST import analysis across all `35` Python files in `backend/` confirms:
- **Zero Circular Dependencies:** The module import graph is a clean Directed Acyclic Graph (DAG): `api/*` -> `modules/*` -> `core/*` and `db/*`. No domain module imports another domain module's Python package directly.
- **Clean Core Infrastructure:** `backend/msudi/core/` cleanly isolates `config.py` (`79` lines), `ids.py` (`66` lines, RFC 9562 UUIDv7), `errors.py` (`61` lines, RFC 9457), `security.py` (`195` lines, scrypt/TOTP/HS256 JWT), and `audit.py` (`230` lines, SHA-256 hash-chained Tier 1 audit + recursive redaction + outbox helper).
- **Zero-Dependency Termux Portability Achieved:** All core domain logic, migrations, routing, and `35/36` tests execute without third-party `pip` packages.

### Architectural Dependency Map

```mermaid
flowchart TB
    FAST["api/fastapi_app.py (Optional Adapter)"] --> IAMR["api/iam_routes.py (Bootstrap)"]
    FAST --> RTR["api/router.py (Auth/RBAC/RFC9457 Middleware)"]
    IAMR --> RTR
    IAMR --> R1["api/academic_core_routes.py (MOD-02..08)"]
    IAMR --> R2["api/campus_services_routes.py (MOD-09..16)"]
    IAMR --> R3["api/institutional_core_routes.py (MOD-17..20)"]
    IAMR --> R4["api/ai_rag_routes.py (SUB-AI-01)"]

    IAMR --> M1["modules/iam/service.py + repository.py"]
    R1 --> M2["modules/academic_core/services.py"]
    R2 --> M3["modules/campus_services/services.py"]
    R3 --> M4["modules/institutional_core/services.py"]
    R4 --> M5["modules/ai_rag/service.py + providers.py + security.py"]

    M1 --> CORE["core/* (config, ids, errors, security, audit)"]
    M2 --> CORE
    M3 --> CORE
    M4 --> CORE
    M5 --> CORE
    IAMR --> DB["db/* (connection, migrations, registry, seed, backup)"]
    M4 --> DB
```

## 2. Separation of Concerns, Coupling & Maintainability Evaluation

| Architectural Dimension | Assessment | Concrete Evidence |
| :--- | :---: | :--- |
| **Circular Dependency Hygiene** | **Strong** | AST graph verified `0` import cycles across `backend/msudi/` |
| **Repository Pattern Consistency** | **Mixed (`P6-FND-011`)** | Only `MOD-01` separates `repository.py` (`115` lines); `MOD-02`–`MOD-20` execute inline SQL directly inside 3 multi-module `services.py` files (`607`, `412`, `1,318` lines) |
| **Module Granularity** | **Moderate Risk** | Grouping `MOD-17`–`MOD-20` into a single `1,318`-line `institutional_core/services.py` increases file maintenance friction compared to one package per domain |
| **Database Access Isolation** | **Partial (`P6-FND-004`)** | All modules and `SUB-AI-01` share one writable `sqlite3.Connection` (`backend/msudi/db/connection.py:23`). `SUB-AI-01` reads `governance__policies` and `events__items` directly via SQL rather than through a `MOD-20` read-only interface or read-only DB role |
| **Error-Handling Conventions** | **Strong** | Unified RFC 9457 `ProblemError` (`application/problem+json`), `X-Correlation-ID` propagation, non-leaky `500` catch-all in `router.py:168-181` |
| **Configuration Management** | **Strong** | `config.py` rejects `production`, enforces `>=32`-char staging secret, uses CSPRNG dev/test fallback, exposes `MSU_DI_AI_*` flags |
| **Logging & Observability** | **Prototype-Grade** | Structured `audit__audit_events` and `integration__request_logs` exist, but there is no structured Python `logging` JSON stream, Prometheus metrics exporter, or OpenTelemetry tracing |
| **Extensibility (`SUB-AI-01`)** | **Strong** | Replaceable ABCs (`EmbeddingProvider`, `VectorStore`, `LLMProvider`) allow swapping local mocks for production adapters cleanly |

## 3. Summary Architectural Verdict

The modular monolith skeleton is **clean, cycle-free, portable, and well-bounded at the Python package level**, but requires targeted Phase 07 refactoring to enforce database-level read-only isolation for `SUB-AI-01`, introduce thread-safe connection/transaction management, and split large multi-module service files as domain logic expands toward full SRS coverage.
