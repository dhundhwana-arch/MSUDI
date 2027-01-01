# Architecture Decision Records (ADRs) — MSU DI

This log captures key architectural decisions, their rationale, and their trade-offs.

---

## ADR-001: Adopt Modular Monolith First Over Microservices

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** MSU DI spans 16 university domains developed initially by an independent solo engineer on mobile/Termux hardware.
- **Decision:** Build core transactional domains as a single deployable Python/FastAPI Modular Monolith with strict internal module boundaries and separate logical PostgreSQL schemas. Isolate only AI/RAG, async notifications, and read-heavy exam result edge caching as extractable services.
- **Consequences:** Eliminates distributed tracing, service-mesh, and cross-service saga complexity early; requires disciplined code review and boundary rules to avoid tight coupling.

## ADR-002: Select Python 3.11+ and FastAPI for Core Backend

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** The project requires strong API schema validation, async I/O, AI/RAG ecosystem alignment, and Termux compatibility.
- **Decision:** Standardize on Python 3.11+ with FastAPI and Pydantic for the planned backend.
- **Consequences:** Native OpenAPI 3.1 generation, unified language across backend/validation/AI, and strong Termux support; CPU-bound tasks must be offloaded to background workers.

## ADR-003: PostgreSQL Primary Database with SQLite Prototype Parity

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** Enterprise university data requires ACID transactions, row-level integrity, JSONB flexibility, and WAL-based PITR, while Android/Termux early prototyping benefits from zero-daemon local testing.
- **Decision:** Target PostgreSQL 15+ as the canonical architecture and deployment database, while supporting SQLite via SQLAlchemy abstraction for isolated early prototype tests.
- **Consequences:** Fast offline unit/integration tests on Termux; requires CI testing against real PostgreSQL before staging to catch dialect differences (e.g., strict types, locking, schemas).

## ADR-004: Next.js + TypeScript + Tailwind PWA with Deferred Visual UI

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** Campus users rely heavily on mobile devices and variable networks; the Project Owner will supply the official visual UI/UX design later.
- **Decision:** Specify Next.js, TypeScript, Tailwind CSS, and PWA architecture now, while strictly prohibiting invention of visual themes, palettes, or layouts in v1.0.0.
- **Consequences:** Clean separation between frontend architecture and visual design; Phase 7 UI implementation is gated on receiving the owner's approved design specification.

## ADR-005: Portable Python Standard-Library Foundation Tooling for Termux

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** Primary development happens on an Android tablet using Termux without Docker or paid cloud tooling.
- **Decision:** Implement `tools/project_validator.py` and `tests/test_project_validator.py` using only the Python standard library.
- **Consequences:** Zero dependency installation friction on Android/Termux and CI; advanced linters (`ruff`, `mypy`, `bandit`) are documented as optional CI/future additions.

## ADR-006: Strict Synthetic-Data-Only Policy for Independent Development

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** MSU DI is an independent initiative without institutional authorization to process real personal data.
- **Decision:** Mandate 100% synthetic datasets for all prototype development, demos, and automated tests.
- **Consequences:** Eliminates real-world privacy breach liability during research; requires realistic synthetic data generators in Phase 5.

## ADR-007: Isolate Multilingual AI/RAG Subsystem from Operational PII

- **Date:** 2027-01-01 | **Status:** Accepted
- **Context:** Universities publish dense English, Gujarati, and Hindi circulars/ordinances, but connecting LLMs directly to operational student databases introduces prompt-injection and PII leakage risks.
- **Decision:** Architect the AI/RAG engine as an isolated service indexing only curated, non-PII public or role-authorized institutional documents, enforcing mandatory source citations.
- **Consequences:** Eliminates accidental PII leakage through LLM context windows; personalized student queries are answered by deterministic SQL/API endpoints, not generative retrieval.
