# Project Charter — MSU DI

| Attribute | Value |
|---|---|
| **Project Name** | MSU DI (MSU Digital Infrastructure) |
| **Project Owner & Lead Developer** | Divyesh Bambhaniya |
| **Institution Context** | The Maharaja Sayajirao University of Baroda |
| **Version** | `1.0.0` |
| **Date** | 01 January 2027 |
| **Status** | Independent Research, Planning, and Prototype Development |

---

## 1. Project Purpose

Large public universities manage complex, interconnected academic, administrative, financial, residential, and research operations across diverse faculties and departments. When these functions evolve in isolated silos, students and staff face fragmented portals, inconsistent data definitions, manual reconciliation overhead, and uneven security postures.

The purpose of **MSU DI** is to design and progressively prototype a cohesive, modular, security-first digital infrastructure blueprint tailored to the operational complexity of a major multidisciplinary public university. The project is initiated independently to establish an auditable engineering foundation that may later be submitted to university authorities for independent technical evaluation and potential institutional collaboration.

## 2. Project Objectives

1. **Establish Engineering Rigor (Phase 1 — Implemented):** Produce complete, traceable, internally consistent documentation covering requirements, system architecture, database strategy, STRIDE threat modeling, QA, operations, and a phased roadmap.
2. **Enforce Verifiable Quality (Phase 1 — Implemented):** Provide automated repository validation (`tools/project_validator.py`), structured requirements schema (`schemas/requirements.schema.json`), and executable unit tests (`tests/test_project_validator.py`).
3. **Design for Modularity & Longevity (Planned):** Define a Modular Monolith architecture in Python/FastAPI and PostgreSQL that balances early-stage maintainability with clean future service extraction.
4. **Embed Security & Privacy by Design (Planned):** Specify RBAC, MFA, encryption, tamper-evident audit logging, and DPDP-aligned data governance before writing application code.
5. **Enable Portable Mobile-First Development (Implemented):** Ensure foundation tooling runs natively on an Android tablet using Termux, Python, and Git without requiring paid cloud resources or local Docker.
6. **Prepare for Independent Institutional Evaluation (Planned):** Deliver artifacts clear and rigorous enough for review by senior software architects and university IT leaders.

## 3. Stakeholders

| Stakeholder Group | Role in Project | Current Engagement Status |
|---|---|---|
| **Divyesh Bambhaniya** | Project Owner, Architect, Lead Developer | Active |
| **Independent Technical Reviewers** | Software architects & security reviewers evaluating technical merit | Planned (Evaluation Phase) |
| **University IT & Administration (MSU)** | Potential future evaluators or institutional collaborators | Not Engaged (Requires Formal Outreach & Authorization) |
| **Students, Faculty & Staff (Target Personas)** | Modeled user classes in SRS & RBAC design | Modeled via Public Context & Synthetic Personas Only |

## 4. Scope

### In Scope (Version 1.0.0 — Foundation)

- Complete repository structure and governance files.
- 9 structured documentation domains covering foundation, requirements, architecture, database, security, quality, operations, roadmap, and research governance.
- Machine-readable JSON Schema for structured requirements (`schemas/requirements.schema.json`).
- Real, filesystem-inspecting Python repository validator (`tools/project_validator.py`) and automated tests (`tests/test_project_validator.py`).
- Verified release packaging (`MSU-DI-FOUNDATION-v1.0.0.zip`) with SHA-256 integrity checksum.

### In Scope (Future Prototype Phases — Planned)

- Modular backend prototype (FastAPI + SQLite/PostgreSQL) running strictly on synthetic data.
- Authentication, RBAC, and audit logging reference implementation.
- Frontend web application implementing an owner-supplied UI/UX design.
- Isolated AI/RAG document-assistant prototype over public/synthetic university circulars.

## 5. Exclusions (Explicitly Out of Scope)

- **No Official Institutional Authorization:** MSU DI is not commissioned, funded, or endorsed by The Maharaja Sayajirao University of Baroda.
- **No Production Deployment:** No live university workloads will be hosted or processed.
- **No Access to Internal University Systems:** Zero scraping, probing, or integration with private MSU servers, databases, or APIs.
- **No Real Personal Data:** Zero real student, faculty, or administrative records.
- **No Final Frontend Visual UI Design in v1.0.0:** Color palettes, dashboard layouts, sidebars, visual themes, and typography systems are deferred to the project owner.

## 6. Deliverables

| Deliverable | Path | Status |
|---|---|---|
| Repository Governance & Root Docs | `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.gitignore`, `.editorconfig` | Implemented |
| 9-Domain Technical Documentation Suite | `docs/01_PROJECT_FOUNDATION/` through `docs/09_RESEARCH/` | Implemented |
| Requirements JSON Schema | `schemas/requirements.schema.json` | Implemented & Validated |
| Python Repository Validator | `tools/project_validator.py` | Implemented & Tested |
| Automated Validator Tests | `tests/test_project_validator.py` | Implemented & Tested |
| Verified Release Archive & Checksum | `MSU-DI-FOUNDATION-v1.0.0.zip`, `MSU-DI-FOUNDATION-v1.0.0.sha256` | Implemented & Verified |

## 7. Constraints

1. **Developer Hardware & Environment:** Primary development occurs on an Android tablet using Termux, Python, Git, and GitHub. Foundation tooling must not require desktop-only software or local Docker.
2. **Budget Constraint:** Zero paid infrastructure or commercial licenses are assumed for the foundation and early prototype stages.
3. **Legal & Ethical Constraint:** Strict adherence to synthetic data and public-domain institutional understanding; no unauthorized system access.
4. **Honesty & Verifiability Constraint:** No unverified claims, empty files, or fake implementations.

## 8. Assumptions

- Python 3.10+ and Git remain available in Termux and standard Linux CI runners (GitHub Actions).
- Future institutional adoption, if pursued, will undergo formal university procurement, legal, and cybersecurity audits.
- External national education platforms (e.g., NAD, ABC, DigiLocker, payment gateways) will only be integrated via official credentials if institutional authorization is granted.

## 9. Key Risks

| Risk ID | Risk Summary | Severity | Reference |
|---|---|---|---|
| `RSK-001` | Scope creep across 16 institutional domains overwhelming solo development | High | [Risk Register](../08_ROADMAP/RISK_REGISTER.md) |
| `RSK-002` | Misinterpretation of independent prototype as an official MSU system | High | [Risk Register](../08_ROADMAP/RISK_REGISTER.md) |
| `RSK-003` | Mobile/Termux resource limits constraining heavy local services (PostgreSQL/LLMs) | Medium | [Risk Register](../08_ROADMAP/RISK_REGISTER.md) |
| `RSK-004` | Security or privacy design gaps in examination or financial workflows | High | [Threat Model](../05_SECURITY/THREAT_MODEL.md) |

## 10. Success Criteria (Foundation v1.0.0)

The Foundation phase is declared complete only when all of the following are objectively verified:

1. Every required repository file exists and contains substantive, domain-accurate technical content (zero empty or placeholder-only files).
2. `schemas/requirements.schema.json` parses cleanly and defines all mandatory requirement fields.
3. `tools/project_validator.py` genuinely inspects the filesystem and passes on the repository with exit code `0`.
4. `tests/test_project_validator.py` executes and passes all positive and negative test cases.
5. All relative Markdown links and Mermaid diagrams pass basic syntax validation.
6. `MSU-DI-FOUNDATION-v1.0.0.zip` opens cleanly, excludes caches/temp/secrets, and matches its generated `MSU-DI-FOUNDATION-v1.0.0.sha256` checksum.
