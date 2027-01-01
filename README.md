# MSU DI — MSU Digital Infrastructure

> **ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.**

- **Project Name:** MSU DI (MSU Digital Infrastructure)
- **Project Owner & Developer:** Divyesh Bambhaniya
- **Institution Context:** The Maharaja Sayajirao University of Baroda
- **Version:** `1.0.0`
- **Project Date:** 01 January 2027
- **Development Status:** Independent Research, Planning, and Prototype Development

---

## Institutional Authorization Disclaimer

**MSU DI is an independent research, planning, and prototype engineering initiative.**

- This project is **NOT** an officially commissioned, endorsed, or authorized system of The Maharaja Sayajirao University of Baroda.
- This repository contains **NO** institutional integrations, **NO** connections to university internal networks or servers, and **NO** real student, faculty, or administrative data.
- All future prototype development and testing strictly use **synthetic data**.
- Any future institutional evaluation, pilot, or integration requires formal written authorization, security review, and legal/governance approval from competent university authorities.

---

## 1. Project Introduction & Vision

Modern public universities operate across dozens of academic faculties, administrative offices, examination workflows, hostels, libraries, and student welfare services. Fragmented legacy portals and manual paper workflows create operational bottlenecks, inconsistent records, and fragmented user experiences.

**MSU DI** establishes a rigorous, open, security-conscious, and modular engineering foundation for a unified university digital ecosystem. Rather than rushing into superficial UI mockups or unverified code, Version `1.0.0` focuses on foundational software engineering discipline: chartering, traceable requirements, modular architecture, database strategy, STRIDE threat modeling, quality assurance, operational design, and automated repository validation.

See [Project Vision](docs/01_PROJECT_FOUNDATION/PROJECT_VISION.md) and [Project Charter](docs/01_PROJECT_FOUNDATION/PROJECT_CHARTER.md).

## 2. Scope & Major System Domains

The long-term architecture addresses 16 integrated institutional domains. At Version `1.0.0`, all domain software implementations are **Planned** (not yet implemented); only the engineering foundation, documentation, requirements schema, repository validator, and validator test suite are **Implemented** and **Tested**.

| # | Domain | Foundation Spec Status | Runtime Implementation Status |
|---|---|---|---|
| 1 | Student Services | Documented | Planned |
| 2 | Faculty Services | Documented | Planned |
| 3 | Academic Management | Documented | Planned |
| 4 | Examination Management | Documented | Planned |
| 5 | Admission Management | Documented | Planned |
| 6 | Financial Management | Documented | Planned |
| 7 | Department Administration | Documented | Planned |
| 8 | University Administration | Documented | Planned |
| 9 | Research and Innovation | Documented | Planned |
| 10 | Library Services | Documented | Planned |
| 11 | Hostel Services | Documented | Planned |
| 12 | Student Welfare | Documented | Planned |
| 13 | Communication | Documented | Planned |
| 14 | Institutional Analytics | Documented | Planned |
| 15 | Artificial Intelligence (RAG / Multilingual) | Documented | Planned |
| 16 | Cybersecurity & Governance | Documented | Planned |

> **UI Design Boundary:** Visual UI/UX design (color palettes, layouts, sidebars, visual themes, typography systems) is intentionally excluded from Version `1.0.0`. The project owner will supply the approved UI/UX specification in a later phase. See [Application Architecture](docs/03_ARCHITECTURE/APPLICATION_ARCHITECTURE.md).

## 3. Proposed Technology Stack

The target stack is documented for future implementation phases and is not yet deployed:

- **Frontend (Planned):** Next.js, TypeScript, Tailwind CSS, Progressive Web Application (PWA)
- **Backend (Planned):** Python 3.11+, FastAPI, OpenAPI 3.1 REST API
- **Database (Planned):** PostgreSQL (primary production/staging), SQLite (isolated early prototypes and local Termux tests)
- **Security (Planned):** RBAC + scoped ABAC, MFA (TOTP/WebAuthn), secure session rotation, TLS 1.3 / AES-256-GCM encryption, tamper-evident audit logging, strict schema-based input validation
- **AI Subsystem (Planned):** Large Language Models (LLMs), Retrieval-Augmented Generation (RAG), document indexing, multilingual processing (English, Gujarati, Hindi)
- **Infrastructure (Planned):** GitHub (VCS & CI), Docker (server/cloud deployment only — not required on developer Android/Termux devices), cloud/on-premise Linux hosting, S3-compatible object storage, centralized observability
- **Foundation Tooling (Implemented & Tested):** Portable Python 3 standard-library repository validator (`tools/project_validator.py`), `unittest` test suite (`tests/test_project_validator.py`), JSON Schema (`schemas/requirements.schema.json`)

## 4. Architecture Overview

MSU DI adopts a **Modular Monolith First** architecture for core university transactional services (Authentication, Academic, Student, Faculty, Admissions, Finance, Administration, Library, Hostel, Welfare) backed by a single PostgreSQL cluster with logical module schema boundaries. High-variance or specialized workloads — specifically **AI/RAG Processing**, **Asynchronous Notification Delivery**, and peak-load **Examination Result Publication** — are designed with explicit internal service boundaries so they can be extracted into independent services in later phases without rewriting core business logic.

See [System Architecture](docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md) and [Architecture Decisions](docs/03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md).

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
│   └── 09_RESEARCH/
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
|---|---|---|
| Project Foundation & Governance Docs | Implemented | Complete set in `docs/01_PROJECT_FOUNDATION/` |
| Master SRS & Traceability Docs | Implemented | Unique `FR-*` / `NFR-*` IDs in `docs/02_REQUIREMENTS/` |
| System, App, API & Integration Architecture | Implemented | Modular monolith & ADR suite in `docs/03_ARCHITECTURE/` |
| Database & Security Design Docs | Implemented | STRIDE threat model & DPDP-aware privacy design |
| Quality, Operations, Roadmap & Research Docs | Implemented | 13-phase roadmap and risk register |
| Requirements JSON Schema | Implemented & Validated | `schemas/requirements.schema.json` |
| Repository Validator Utility | Implemented & Tested | `tools/project_validator.py` (Python stdlib) |
| Validator Automated Tests | Implemented & Tested | `tests/test_project_validator.py` (`unittest`) |
| Backend / Frontend / Database Runtime Code | Planned | Deferred to Phases 4–9 |
| Institutional Integrations (SSO, NAD, ERP) | Requires Institutional Authorization | Strictly blocked pending formal university approval |

## 7. Prerequisites & Local Verification (Termux / Linux)

The foundation tools are designed to run smoothly on an **Android tablet via Termux** as well as standard Linux/macOS/Windows environments, with **zero paid infrastructure** and **zero Docker requirement**.

### Prerequisites

- Python `3.10+` (standard library only; no external `pip` packages required for v1.0.0)
- Git `2.30+`

### Termux Setup (Optional, if not already installed)

```bash
pkg update && pkg install python git
```

### Run Repository Validator

```bash
python3 tools/project_validator.py
```

### Run Automated Test Suite

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## 8. Security Principles

MSU DI enforces **Security by Design** and **Privacy by Design** from day one:

- Least privilege and separation of duties across all institutional roles.
- Strict data classification (Public, Internal, Confidential, Restricted).
- Zero hardcoded secrets, zero fake authentication, and zero real PII in development.
- Comprehensive STRIDE threat modeling and tamper-evident audit trails.

See [SECURITY.md](SECURITY.md), [Security Architecture](docs/05_SECURITY/SECURITY_ARCHITECTURE.md), and [Threat Model](docs/05_SECURITY/THREAT_MODEL.md).

## 9. Contributing

Contributions must follow the engineering integrity rules (no empty deliverables, no false claims, verified tests, and Termux compatibility). See [CONTRIBUTING.md](CONTRIBUTING.md).
