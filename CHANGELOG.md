# Changelog — MSU DI

All notable changes to **MSU DI (MSU Digital Infrastructure)** are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [Semantic Versioning](https://semver.org/).

## [2.0.0-requirements-baseline] — 2027-01-01 (Requirements Baseline Frozen — `MSU-DI-REQ-BL-2.0.0`)

### Added
- Complete 20-module specification suite (`MOD-01` through `MOD-20`) plus dedicated Supporting AI / RAG University Assistant specification (`SUB-AI-01`) under `docs/02_REQUIREMENTS/`.
- Phase 01 Cross-Module Architecture Audit (`MSU-DI-AUDIT-001`) deliverables (`01` through `09`) under `docs/10_CROSS_MODULE_AUDIT/`.
- Phase 02 P0 Harmonization Change Log (`10_PHASE_02_HARMONIZATION_CHANGE_LOG.md`) covering approved corrections `COR-01` through `COR-04`.
- Phase 02 P1 Harmonization Change Log (`11_PHASE_02_P1_HARMONIZATION_CHANGE_LOG.md`) covering approved corrections `COR-05` through `COR-07`.
- Phase 03 Requirements Baseline Freeze Preparation artifacts: `docs/02_REQUIREMENTS/REQUIREMENTS_BASELINE_DECLARATION.md` (`MSU-DI-REQ-BL-2.0.0`), `docs/02_REQUIREMENTS/REQUIREMENTS_CHANGE_CONTROL_POLICY.md`, and `releases/REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md` (`COR-08` explicitly deferred; Requirements Baseline `MSU-DI-REQ-BL-2.0.0` frozen and authorized for annotated tag `v2.0.0-requirements-baseline` by Project Owner Divyesh Bambhaniya).

### Changed
- **COR-01–COR-04 (Phase 02 P0):** Authored `MOD-01` (`iam`) and `SUB-AI-01` (`ai_rag`), realigned `MOD-20` ownership tables, resolved `/api/v1/opportunities` collision (`MOD-14` vs `MOD-16`), standardized domain API prefixes (`0` collisions across `733` owned endpoints), and updated AI references across `MOD-12`–`MOD-20`.
- **COR-05 (Phase 02 P1):** Established the canonical 20-module + `SUB-AI-01` PostgreSQL schema registry in `docs/04_DATABASE/DATABASE_STRATEGY.md`, adopted **`UUIDv7` (RFC 9562)** as the single immutable surrogate primary-key standard (separating `PRN` and natural codes), codified global entity/table/API naming conventions (`academic_faculty_id` vs `employee_id`), and harmonized `MOD-02`, `MOD-06`, `MOD-07`, `MOD-16`, `MOD-17`.
- **COR-06 (Phase 02 P1):** Codified the Two-Tier Audit Architecture (`MOD-19` `audit` schema as Tier 1 centralized security/compliance store; domain modules retaining strictly Tier 2 business ledgers) and binding ownership/handoff contracts for all 5 adjacent module pairs in `docs/04_DATABASE/DATA_GOVERNANCE.md`.
- **COR-07 (Phase 02 P1):** Updated `MASTER_SRS.md`, `REQUIREMENTS_TRACEABILITY.md`, `NON_FUNCTIONAL_REQUIREMENTS.md` (with Three-Tier Institutional SLO Matrix labeled `Proposed Design Target — Unverified (Planned)`), `README.md`, `CHANGELOG.md`, and aligned `MOD-02` error envelopes to RFC 9457 (`application/problem+json`).

## [1.0.0] — 2027-01-01

### Added
- Complete Project Foundation & Governance suite (`docs/01_PROJECT_FOUNDATION/`): Project Charter, Vision, Scope & Non-Goals, Stakeholders, and Governance Model.
- Requirements Baseline (`docs/02_REQUIREMENTS/`): Master SRS (ISO/IEC/IEEE 29148 adapted), 16-domain Functional Requirements catalog (`FR-*`), Non-Functional Requirements (`NFR-*`), RBAC/ABAC User Roles Matrix, and Requirements Traceability Matrix.
- Architecture Baseline (`docs/03_ARCHITECTURE/`): System Architecture (Modular Monolith First), Application Architecture (UI-deferred boundary), API Architecture (OpenAPI 3.1 + RFC 9457), Integration Architecture (mocked external institutional adapters), and Architecture Decision Records (`ADR-001` through `ADR-006`).
- Database Design Baseline (`docs/04_DATABASE/`): Database Strategy (PostgreSQL + SQLite Termux compatibility), Core Data Model (Mermaid ERD), and DPDP-aware Data Governance Policy.
- Security & Privacy Baseline (`docs/05_SECURITY/`): Security Architecture, STRIDE Threat Model, DPDP Act 2023 Privacy Design, and Root `SECURITY.md`.
- Quality, Operations, Roadmap & Research Baseline (`docs/06_QUALITY/` through `docs/09_RESEARCH/`): Test Strategy, QA Standards, Deployment/Monitoring/Backup Design, 13-Phase Development Roadmap, Risk Register, and Institutional Research Notes.
- Machine-readable Requirements JSON Schema (`schemas/requirements.schema.json`).
- Portable Python 3 standard-library Repository Validator (`tools/project_validator.py`) with automated `unittest` test suite (`tests/test_project_validator.py`).
- Repository standards: `README.md`, `CONTRIBUTING.md`, `.gitignore`, `.editorconfig`, `releases/README.md`.

### Notes
- Version `1.0.0` is an **Engineering Foundation, Architecture, and Governance Release**.
- All domain software services (backend APIs, frontend portals, database migrations, AI/RAG pipelines) remain **Planned** for subsequent phases.
- Visual UI/UX design is intentionally deferred pending project owner design specification.
