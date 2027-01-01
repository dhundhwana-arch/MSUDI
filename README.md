# MSU DI — MSU Digital Infrastructure

> **ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.**

- **Project Name:** MSU DI (MSU Digital Infrastructure)
- **Project Owner & Developer:** Divyesh Bambhaniya
- **Institution Context:** The Maharaja Sayajirao University of Baroda
- **Requirements Baseline:** `MSU-DI-REQ-BL-2.0.0` (Proposed Tag: `v2.0.0-requirements-baseline` — Prepared for Freeze Approval; Pending Owner Tag Authorization; Foundation Tag: `v1.0.0`)
- **Project Date:** 01 January 2027
- **Development Status:** Independent Research, Planning, and Prototype Development

## Institutional Authorization Disclaimer

**MSU DI is an independent research, planning, and prototype engineering initiative.**

- This project is **NOT** an officially commissioned, endorsed, or authorized system of The Maharaja Sayajirao University of Baroda.
- This repository contains **NO** institutional integrations, **NO** connections to university internal networks or servers, and **NO** real student, faculty, or administrative data.
- All future prototype development and testing strictly use **synthetic data**.
- Any future institutional evaluation, pilot, or integration requires formal written authorization, security review, and legal/governance approval from competent university authorities.

## 1. Project Introduction & Vision

Modern public universities operate across dozens of academic faculties, administrative offices, examination workflows, hostels, libraries, and student welfare services. Fragmented legacy portals and manual paper workflows create operational bottlenecks, inconsistent records, and fragmented user experiences.

**MSU DI** establishes a rigorous, open, security-conscious, and modular engineering foundation for a unified university digital ecosystem. Rather than rushing into superficial UI mockups or unverified code, MSU DI emphasizes software engineering discipline: chartering, traceable module specifications (`MOD-01`–`MOD-20` + `SUB-AI-01`), cross-module architecture auditing (`MSU-DI-AUDIT-001`), canonical `UUIDv7` database design, STRIDE threat modeling, quality assurance, operational design, and automated repository validation.

See [Project Vision](docs/01_PROJECT_FOUNDATION/PROJECT_VISION.md), [Project Charter](docs/01_PROJECT_FOUNDATION/PROJECT_CHARTER.md), and [Master SRS](docs/02_REQUIREMENTS/MASTER_SRS.md).

## 2. Complete 20-Module & Supporting Subsystem Architecture Index

All 20 core module specifications (`MOD-01`–`MOD-20`) and the supporting AI/RAG subsystem (`SUB-AI-01`) are **Documented** and harmonized under `MSU-DI-AUDIT-001`. All runtime software implementations remain **Planned**; only the engineering foundation, documentation, requirements schema, repository validator, and validator test suite are **Implemented & Tested**.

| ID | Module / Subsystem | Canonical Schema | Specification | Runtime Status |
| :--- | :--- | :--- | :--- | :--- |
| `MOD-01` | Foundation, Identity & Access Management | `iam` | [MODULE_01](docs/02_REQUIREMENTS/MODULE_01_FOUNDATION_IDENTITY_ACCESS.md) | Planned |
| `MOD-02` | Admission Management | `admissions` | [MODULE_02](docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md) | Planned |
| `MOD-03` | Academic Management | `academic` | [MODULE_03](docs/02_REQUIREMENTS/MODULE_03_ACADEMIC_MANAGEMENT.md) | Planned |
| `MOD-04` | Examination Management | `exam` | [MODULE_04](docs/02_REQUIREMENTS/MODULE_04_EXAMINATION_MANAGEMENT.md) | Planned |
| `MOD-05` | Fee & Financial Management | `finance` | [MODULE_05](docs/02_REQUIREMENTS/MODULE_05_FEE_FINANCIAL_MANAGEMENT.md) | Planned |
| `MOD-06` | Attendance Management | `attendance` | [MODULE_06](docs/02_REQUIREMENTS/MODULE_06_ATTENDANCE_MANAGEMENT.md) | Planned |
| `MOD-07` | Faculty & Professor Portal | `faculty` | [MODULE_07](docs/02_REQUIREMENTS/MODULE_07_FACULTY_PROFESSOR_PORTAL.md) | Planned |
| `MOD-08` | Department Management | `org` | [MODULE_08](docs/02_REQUIREMENTS/MODULE_08_DEPARTMENT_MANAGEMENT.md) | Planned |
| `MOD-09` | Scholarship & Student Welfare | `welfare` | [MODULE_09](docs/02_REQUIREMENTS/MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md) | Planned |
| `MOD-10` | Hostel & Campus Management | `campus` | [MODULE_10](docs/02_REQUIREMENTS/MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md) | Planned |
| `MOD-11` | Library Management | `library` | [MODULE_11](docs/02_REQUIREMENTS/MODULE_11_LIBRARY_MANAGEMENT.md) | Planned |
| `MOD-12` | Student Help Desk | `helpdesk` | [MODULE_12](docs/02_REQUIREMENTS/MODULE_12_STUDENT_HELP_DESK.md) | Planned |
| `MOD-13` | Notifications & Communication | `notifications` | [MODULE_13](docs/02_REQUIREMENTS/MODULE_13_NOTIFICATIONS_COMMUNICATION.md) | Planned |
| `MOD-14` | Events & Opportunities | `events` | [MODULE_14](docs/02_REQUIREMENTS/MODULE_14_EVENTS_OPPORTUNITIES.md) | Planned |
| `MOD-15` | Research & Innovation | `research` | [MODULE_15](docs/02_REQUIREMENTS/MODULE_15_RESEARCH_INNOVATION.md) | Planned |
| `MOD-16` | Alumni & Placement Management | `alumni_placement` | [MODULE_16](docs/02_REQUIREMENTS/MODULE_16_ALUMNI_PLACEMENT.md) | Planned |
| `MOD-17` | Governance & Institutional Administration | `governance` | [MODULE_17](docs/02_REQUIREMENTS/MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md) | Planned |
| `MOD-18` | Analytics & Institutional Intelligence | `analytics` | [MODULE_18](docs/02_REQUIREMENTS/MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md) | Planned |
| `MOD-19` | Security, Privacy & Audit Management | `security`, `audit` | [MODULE_19](docs/02_REQUIREMENTS/MODULE_19_SECURITY_PRIVACY_AUDIT.md) | Planned |
| `MOD-20` | Integration, Interoperability & API Gateway | `integration` | [MODULE_20](docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md) | Planned |
| `SUB-AI-01` | Supporting AI / RAG University Assistant | `ai_rag` | [SUBSYSTEM_AI_01](docs/02_REQUIREMENTS/SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md) | Planned |

> **Baseline Governance, Audit & Integrity:** See [Requirements Baseline Declaration](docs/02_REQUIREMENTS/REQUIREMENTS_BASELINE_DECLARATION.md), [Requirements Change-Control Policy](docs/02_REQUIREMENTS/REQUIREMENTS_CHANGE_CONTROL_POLICY.md), [Baseline Integrity Record](releases/REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md), [Cross-Module Architecture Audit Report](docs/10_CROSS_MODULE_AUDIT/01_COMPREHENSIVE_ARCHITECTURE_AUDIT_REPORT.md), [Architecture Gap Register](docs/10_CROSS_MODULE_AUDIT/06_ARCHITECTURE_GAP_REGISTER.md), [Phase 02 P0 Change Log](docs/10_CROSS_MODULE_AUDIT/10_PHASE_02_HARMONIZATION_CHANGE_LOG.md), and [Phase 02 P1 Change Log](docs/10_CROSS_MODULE_AUDIT/11_PHASE_02_P1_HARMONIZATION_CHANGE_LOG.md).

> **UI Design Boundary:** Visual UI/UX design (color palettes, layouts, sidebars, visual themes, typography systems) is intentionally deferred. The project owner will supply the approved UI/UX specification in a later phase. See [Application Architecture](docs/03_ARCHITECTURE/APPLICATION_ARCHITECTURE.md).

## 3. Proposed Technology Stack

The target stack is documented for future implementation phases and is not yet deployed:

- **Frontend (Planned):** Next.js, TypeScript, Tailwind CSS, Progressive Web Application (PWA)
- **Backend (Planned):** Python `3.11+`, FastAPI, OpenAPI 3.1 REST API, RFC 9457 (`application/problem+json`)
- **Database (Planned):** PostgreSQL `15+` (logical schema isolation + `UUIDv7` RFC 9562 surrogate primary keys), SQLite `3.35+` (isolated early prototypes and local Termux tests)
- **Security (Planned):** RBAC + scoped ABAC, MFA (TOTP/WebAuthn), secure session rotation, TLS 1.3 / AES-256-GCM encryption, Tier 1 tamper-evident `MOD-19` audit logging, strict schema-based input validation
- **AI Subsystem (`SUB-AI-01`, Planned):** Citation-backed multilingual RAG assistant (English, Gujarati, Hindi) over public/authorized institutional documents
- **Infrastructure (Planned):** GitHub (VCS & CI), Docker (server/cloud deployment only — not required on developer Android/Termux devices), cloud/on-premise Linux hosting, S3-compatible object storage, centralized observability
- **Foundation Tooling (Implemented & Tested):** Portable Python 3 standard-library repository validator (`tools/project_validator.py`), `unittest` test suite (`tests/test_project_validator.py`), JSON Schema (`schemas/requirements.schema.json`)

## 4. Architecture Overview

MSU DI adopts a **Modular Monolith First** architecture for core university transactional services backed by a single PostgreSQL cluster with logical module schema boundaries (`iam`, `admissions`, `academic`, `exam`, `finance`, `attendance`, `faculty`, `org`, `welfare`, `campus`, `library`, `helpdesk`, `notifications`, `events`, `research`, `alumni_placement`, `governance`, `analytics`, `security`/`audit`, `integration`, `ai_rag`). High-variance workloads — specifically `SUB-AI-01` RAG processing, `MOD-13` asynchronous notification delivery, and peak-load `MOD-04` examination result publication — have explicit internal service boundaries via `MOD-20` for future extraction without rewriting core business logic.

See [System Architecture](docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md), [Architecture Decisions](docs/03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md), [Database Strategy](docs/04_DATABASE/DATABASE_STRATEGY.md), and [Data Governance](docs/04_DATABASE/DATA_GOVERNANCE.md).

## 5. Repository Structure

```text
MSU-DI/
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── .gitignore
├── .editorconfig
├── docs/
│   ├── 01_PROJECT_FOUNDATION/
│   ├── 02_REQUIREMENTS/
│   ├── 03_ARCHITECTURE/
│   ├── 04_DATABASE/
│   ├── 05_SECURITY/
│   ├── 06_QUALITY/
│   ├── 07_OPERATIONS/
│   ├── 08_ROADMAP/
│   ├── 09_RESEARCH/
│   └── 10_CROSS_MODULE_AUDIT/
├── tools/
│   └── project_validator.py
├── schemas/
│   └── requirements.schema.json
├── tests/
│   └── test_project_validator.py
└── releases/
    └── README.md
```

## 6. Development Status Summary

| Component | Status | Notes |
| :--- | :--- | :--- |
| Project Foundation & Governance Docs | Implemented | Complete set in `docs/01_PROJECT_FOUNDATION/` |
| Master SRS, RTM, NFR & 20-Module + `SUB-AI-01` Specs | Implemented & Audited | Complete in `docs/02_REQUIREMENTS/`; Phase 02 P0 & P1 harmonized |
| Cross-Module Architecture Audit (`MSU-DI-AUDIT-001`) | Implemented | 9 audit reports + Phase 02 P0/P1 change logs in `docs/10_CROSS_MODULE_AUDIT/` |
| System, App, API & Integration Architecture | Implemented | Modular monolith & ADR suite in `docs/03_ARCHITECTURE/` |
| Database Strategy (`UUIDv7` + 21 Schemas) & Data Governance | Implemented | Two-tier audit & 5 adjacent handoff contracts in `docs/04_DATABASE/` |
| Quality, Operations, Roadmap & Research Docs | Implemented | 13-phase roadmap and risk register |
| Requirements JSON Schema | Implemented & Validated | `schemas/requirements.schema.json` |
| Repository Validator Utility | Implemented & Tested | `tools/project_validator.py` (Python stdlib) |
| Validator Automated Tests | Implemented & Tested | `tests/test_project_validator.py` (`unittest`) |
| Backend / Frontend / Database Runtime Code | Planned | Deferred to Phases 4–9 |
| Institutional Integrations (SSO, NAD, ERP) | Requires Institutional Authorization | Strictly blocked pending formal university approval |

## 7. Prerequisites & Local Verification (Termux / Linux)

The foundation tools are designed to run smoothly on an **Android tablet via Termux** as well as standard Linux/macOS/Windows environments, with **zero paid infrastructure** and **zero Docker requirement**.

### Prerequisites

- Python `3.10+` (standard library only; no external `pip` packages required for foundation tooling)
- Git `2.30+`

### Termux Setup (Optional, if not already installed)

```bash
pkg update && pkg install python git
```

### Run Repository Validator

```bash
python3 -B tools/project_validator.py --strict-clean
```

### Run Automated Test Suite

```bash
python3 -B -m unittest discover -s tests -p "test_*.py" -v
```

## 8. Security Principles

MSU DI enforces **Security by Design** and **Privacy by Design** from day one:

- Least privilege and separation of duties across all institutional roles.
- Strict data classification (Public, Internal, Confidential, Restricted).
- Zero hardcoded secrets, zero fake authentication, and zero real PII in development.
- Comprehensive STRIDE threat modeling and Tier 1 tamper-evident `MOD-19` audit trails.

See [SECURITY.md](SECURITY.md), [Security Architecture](docs/05_SECURITY/SECURITY_ARCHITECTURE.md), and [Threat Model](docs/05_SECURITY/THREAT_MODEL.md).

## 9. Contributing

Contributions must follow the engineering integrity rules (no empty deliverables, no false claims, verified tests, and Termux compatibility). See [CONTRIBUTING.md](CONTRIBUTING.md).
