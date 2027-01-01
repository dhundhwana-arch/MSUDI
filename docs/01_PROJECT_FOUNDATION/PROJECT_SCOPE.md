# Project Scope — MSU DI

## 1. Purpose of This Document

This document defines the exact boundaries of **MSU DI** across its current Foundation release (`v1.0.0`) and planned future prototype phases, preventing scope ambiguity and ensuring strict adherence to the No False Claims principle.

## 2. Official Status Taxonomy

Every capability in MSU DI is tracked using one of six mutually exclusive statuses:

| Status | Definition |
|---|---|
| **Implemented** | Artifact exists in the repository with substantive, complete content or working code. |
| **Tested** | Artifact has been verified via actual execution of automated tests or validation utilities. |
| **Partially Implemented** | Core structure exists, but one or more specified sub-capabilities remain incomplete. |
| **Planned** | Specified in documentation/roadmap; implementation has not yet started. |
| **Blocked** | Cannot proceed due to an unresolved technical, design, or external dependency. |
| **Requires Institutional Authorization** | Technically specified at the interface boundary, but strictly prohibited from execution or live integration without formal university approval. |

## 3. Version 1.0.0 Scope Matrix

| Area | Included in v1.0.0 | Status |
|---|---|---|
| Repository structure, governance, security policy | Yes | Implemented & Tested |
| 9-domain technical documentation suite | Yes | Implemented & Tested |
| Requirements JSON Schema (`schemas/requirements.schema.json`) | Yes | Implemented & Tested |
| Python repository validator (`tools/project_validator.py`) | Yes | Implemented & Tested |
| Automated validator tests (`tests/test_project_validator.py`) | Yes | Implemented & Tested |
| Foundation ZIP archive & SHA-256 checksum | Yes | Implemented & Tested |
| Backend FastAPI services & REST endpoints | No | Planned (Phases 4–6) |
| PostgreSQL / SQLite operational schema & migrations | No | Planned (Phase 5) |
| Frontend Next.js PWA application | No | Blocked (Pending Owner UI/UX Design & Phase 7) |
| AI/RAG indexing & multilingual pipeline | No | Planned (Phase 9) |
| Live MSU ERP / SSO / Payment / NAD integrations | No | Requires Institutional Authorization |

## 4. Explicit Out-of-Scope Boundaries

1. **No Live University Integration:** MSU DI will not connect to, query, mirror, or test against any live system operated by The Maharaja Sayajirao University of Baroda.
2. **No Real Personal Data:** No actual student roll numbers, marksheets, phone numbers, addresses, Aadhaar/ID numbers, or staff payroll records may enter the repository or test databases.
3. **No Visual UI/UX Invention in v1.0.0:** Per project owner directive, no color palettes, dashboard wireframes, sidebar layouts, visual themes, or typography hierarchies are designed in this release.
4. **No Unverified Institutional Claims:** Organizational structures, fee schedules, and examination ordinances referenced in future prototypes must be clearly labeled as synthetic models unless verified from official public sources.

## 5. Change Control for Scope

Any expansion or reduction of scope requires:

1. Updating this document and [Project Charter](PROJECT_CHARTER.md).
2. Updating affected requirements in [Master SRS](../02_REQUIREMENTS/MASTER_SRS.md) and [Requirements Traceability](../02_REQUIREMENTS/REQUIREMENTS_TRACEABILITY.md).
3. Recording architectural impact in [Architecture Decisions](../03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md).
