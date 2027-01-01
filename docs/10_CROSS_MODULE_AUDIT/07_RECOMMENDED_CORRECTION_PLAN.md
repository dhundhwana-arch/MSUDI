# MSU DI — RECOMMENDED CORRECTION PLAN (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

> **Read-Only Audit Policy Notice:** Zero existing module specifications (`MOD-02`–`MOD-20`) were modified during Phase 01. Every correction below is a **proposed** change requiring explicit Project Owner approval before execution.

## 1. Proposed Corrected Architecture (PROPOSED — NOT YET IMPLEMENTED)

### Diagram 8 — Proposed Harmonized MSU DI Architecture (Target v1.1 Baseline Freeze)
```mermaid
flowchart TB
    subgraph EDGE["PROPOSED: MOD-20 API Gateway & ACL (Harmonized Registry)"]
        GW["Unified /api/v1/<domain>/* Router (Zero Collisions)"]
        BUS["Transactional Outbox + Event Bus + DLQ"]
        ACL["External ACL Connectors (SYNTHETIC_ONLY Default)"]
    end
    subgraph GOV["PROPOSED: Core Governance & Trust Plane"]
        M01["NEW: MODULE_01_FOUNDATION_IDENTITY_ACCESS.md (iam)"]
        M19["MOD-19: Single Master Audit Store (security/audit)"]
        M17["MOD-17: Institutional Governance"]
        M18["MOD-18: Read-Only Analytics Marts"]
    end
    subgraph DOM["PROPOSED: Harmonized Domain Modules (MOD-02..MOD-16)"]
        D1["MOD-02 Admissions -> MOD-03 Academic (UUID + PRN)"]
        D2["MOD-04 Exam | MOD-05 Finance | MOD-06 Attendance | MOD-07 Faculty | MOD-08 Org"]
        D3["MOD-09 Welfare | MOD-10 Campus | MOD-11 Library | MOD-12 Help Desk | MOD-13 Notifications"]
        D4["MOD-14 Events (/events/opportunities) | MOD-15 Research | MOD-16 Placement (/placements/opportunities)"]
    end
    AI["NEW: Dedicated AI/RAG Spec (SUB-AI-01 / MOD-21) via Scoped Read-Only Gateway"]
    GW --> DOM
    GW --> AI
    M01 --> GW
    M19 <--> GW
    DOM --> BUS --> M18
    BUS --> M19
```

## 2. Prioritized Correction Roadmap

| Priority | Correction ID | Linked Findings | Owning Module | Affected Documents | Proposed Change | API / Entity / Regression Impact | Target Phase | Owner Approval Required |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :---: |
| **P0 (Blocker)** | `COR-01` | `AUD-FND-001` | `MOD-20` | `docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` (Sections `17`, `24`, `28`, `30`–`33`) | Realign all `MOD-04`–`MOD-12` module names, PostgreSQL schemas (`exam`, `finance`, `attendance`, `faculty`, `org`, `welfare`, `campus`, `library`, `helpdesk`), and API prefixes to actual repository ground truth. | Fixes Gateway API & Event routing; no domain entity rewrite; re-run validator + unit tests. | Pre-Freeze (v1.1) | **Yes** |
| **P0 (Blocker)** | `COR-02` | `AUD-FND-002` | `MOD-01` | New file: `docs/02_REQUIREMENTS/MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` | Author full standalone `MOD-01` specification defining `iam` entities, JWT/JWKS claim contracts, `/api/v1/auth/*` & `/api/v1/iam/*` APIs, RBAC master catalog, and MFA/session lifecycle. | Defines foundation APIs & entities; unblocks `MOD-02`–`MOD-20` auth integration. | Pre-Freeze (v1.1) | **Yes** |
| **P0 (Blocker)** | `COR-03` | `AUD-FND-004`, `AUD-FND-008` | `MOD-14`, `MOD-16`, `MOD-20` | `MODULE_14`, `MODULE_16`, `MODULE_11`–`MOD-13`, `MODULE_15`, `API_ARCHITECTURE.md` | Resolve `/api/v1/opportunities` collision (`/api/v1/events/opportunities/*` vs `/api/v1/placements/opportunities/*`) and scope flat prefixes (`/applications`, `/eligibility`, `/catalogue`, `/datasets`, `/ip`, `/announcements`) under owning module domains. | Updates conceptual API paths & splits `CampusOpportunity` vs `PlacementOpportunity`. | Pre-Freeze (v1.1) | **Yes** |
| **P0 (Blocker)** | `COR-04` | `AUD-FND-003` | `MOD-20` & AI Subsystem | `MOD-12`–`MOD-19`, `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`, new `ai_rag_service` spec | Assign dedicated ID (`SUB-AI-01` or `MOD-21`) to the AI/RAG University Assistant, author its specification, and update `MOD-12`–`MOD-19` cross-references. | Clarifies `/api/v1/ai/*` contract & RAG guardrails; zero impact on core domain schemas. | Pre-Freeze (v1.1) | **Yes** |
| **P1 (High)** | `COR-05` | `AUD-FND-006`, `AUD-FND-007`, `AUD-FND-013` | Architecture / DB | `docs/04_DATABASE/DATABASE_STRATEGY.md`, `MOD-02`, `MOD-06`, `MOD-07`, `MOD-16`, `MOD-17` | Publish single authoritative 20-module PostgreSQL schema table, enforce immutable `UUID` surrogate PK standard (separating `PRN` and `academic_faculty_id` vs `employee_id`), and document `PascalCase` vs `snake_case` naming rules. | Harmonizes entity PKs and cross-module FK contracts before Phase 1 migrations. | Pre-Freeze (v1.1) | **Yes** |
| **P1 (High)** | `COR-06` | `AUD-FND-009`, `AUD-FND-010` | `MOD-19`, `MOD-05`/`09`, `MOD-07`/`08`, `MOD-12`/`13`, `MOD-18` | `MOD-19`, `MOD-06`, `MOD-05`, `MOD-09`, `DATABASE_STRATEGY.md` | Codify two-tier audit boundary (central `MOD-19` `audit` store vs local business ledgers) and publish binding boundary contracts for the 5 adjacent module pairs. | Prevents duplicate audit stores and dual financial/workload writes. | Pre-Freeze (v1.1) | **Yes** |
| **P1 (High)** | `COR-07` | `AUD-FND-005`, `AUD-FND-011`, `AUD-FND-014`, `AUD-FND-017` | Foundation Docs | `MASTER_SRS.md`, `REQUIREMENTS_TRACEABILITY.md`, `NON_FUNCTIONAL_REQUIREMENTS.md`, `MOD-02`, `README.md`, `CHANGELOG.md` | Refresh foundation indexes and RTM to cover all 20 modules, add RFC 9457 to `MOD-02`, and publish 3-tier institutional SLO matrix. | Documentation & traceability parity; zero breaking domain changes. | Baseline Freeze (`v2.0.0`) | **Yes** |
| **P2 (Medium)** | `COR-08` | `AUD-FND-012`, `AUD-FND-015`, `AUD-FND-016` | QA & Tooling | `tools/project_validator.py`, `tests/test_project_validator.py` | Add optional architectural consistency checks (duplicate `/api/v1/*` method+path detection, duplicate schema detection, `MOD-01`–`MOD-20` ownership parity) with unit tests. | Automated regression protection on every future commit. | Phase 2 (Tooling) | **Yes** |
