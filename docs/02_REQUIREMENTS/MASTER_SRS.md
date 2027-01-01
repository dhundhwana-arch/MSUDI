# Master Software Requirements Specification (SRS) — MSU DI

- **Document Standard:** Adapted from ISO/IEC/IEEE 29148 / IEEE 830
- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.2.0` (Phase 02 P1 Harmonization — `COR-07`)
- **Date:** `2027-01-01`
- **Status:** Harmonized Specification (Runtime System Planned; Baseline Not Yet Frozen)

## 1. Introduction

### 1.1 Purpose

This Master Software Requirements Specification (SRS) defines the functional, non-functional, interface, security, and accessibility requirements for **MSU DI**, an independently developed university digital infrastructure research and prototype initiative contextualized for The Maharaja Sayajirao University of Baroda.

### 1.2 Scope

MSU DI specifies an integrated **20-module enterprise university platform (`MOD-01`–`MOD-20`) plus one supporting AI/RAG subsystem (`SUB-AI-01`)** built around a modular monolith core (Python/FastAPI + PostgreSQL) and a Progressive Web Application frontend (Next.js/TypeScript). All 20 module specifications and `SUB-AI-01` are documented and audited under `MSU-DI-AUDIT-001`; no runtime portal modules are operational yet.

### 1.3 Definitions, Acronyms, and Status Labels

- **ABAC:** Attribute-Based Access Control (scoping access by `academic_faculty_id`, `department_id`, or academic term).
- **ADR:** Architecture Decision Record.
- **DPDP Act:** Digital Personal Data Protection Act, 2023 (India).
- **MFA:** Multi-Factor Authentication.
- **PWA:** Progressive Web Application.
- **RAG:** Retrieval-Augmented Generation (`SUB-AI-01`).
- **RBAC:** Role-Based Access Control.
- **Status Labels:** `Implemented`, `Tested`, `Partially Implemented`, `Planned`, `Blocked`, `Requires Institutional Authorization`.

### 1.4 References

- [Project Charter](../01_PROJECT_FOUNDATION/PROJECT_CHARTER.md)
- [Functional Requirements Catalog](FUNCTIONAL_REQUIREMENTS.md)
- [Non-Functional Requirements Catalog](NON_FUNCTIONAL_REQUIREMENTS.md)
- [User Roles & RBAC Matrix](USER_ROLES.md)
- [Requirements Traceability Matrix](REQUIREMENTS_TRACEABILITY.md)
- [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md)
- [Data Governance & Ownership Contracts](../04_DATABASE/DATA_GOVERNANCE.md)
- [Phase 01 Cross-Module Architecture Audit](../10_CROSS_MODULE_AUDIT/01_COMPREHENSIVE_ARCHITECTURE_AUDIT_REPORT.md)
- [Architecture Gap Register](../10_CROSS_MODULE_AUDIT/06_ARCHITECTURE_GAP_REGISTER.md)
- [Requirements JSON Schema](../../schemas/requirements.schema.json)

## 2. Overall Description

### 2.1 Product Perspective

MSU DI is conceived as a greenfield, self-contained modular platform designed to unify fragmented university workflows under a single identity (`MOD-01`), canonical `UUIDv7` data model, centralized Tier 1 audit layer (`MOD-19`), and governed API gateway (`MOD-20`). External institutional systems (national academic depositories, payment gateways, SMS/email relays) are isolated behind explicit adapter interfaces and remain **Requires Institutional Authorization** during independent prototype development.

### 2.2 User Classes

Primary user classes are detailed in [User Roles](USER_ROLES.md) and include:

1. Applicants / Guests (public notices, admissions portal)
2. Students (academic records, courses, attendance, exams, fees, library, hostel, welfare, placements)
3. Faculty Members (courses, attendance, grading, research, advising)
4. Department Administrators / Heads of Department (HODs)
5. Examination Branch Officers & Controller of Examinations
6. Finance & Accounts Officers
7. Admissions Officers
8. Library, Hostel, Help Desk, Placement, and Student Welfare Officers
9. University Executive Leadership (read-only institutional analytics)
10. System & Security Administrators (RBAC, audit logs, gateway governance, system health)

### 2.3 Operating & Development Environment Constraints

- **Developer Environment:** Android tablet with Termux, Python `3.10+`, Git, and GitHub. Local development and test workflows must work without Docker or desktop-only IDEs.
- **Target Server Deployment (Future):** Linux container/VM environment with PostgreSQL `15+`, reverse proxy (TLS 1.3), and S3-compatible object storage.
- **Synthetic Data Mandate:** All prototype development and testing strictly use 100% synthetic datasets.
- **UI Design Restriction:** Final visual UI/UX design is deferred to the project owner; only architectural frontend requirements are specified in the current requirements phase.

## 3. Complete Module & Subsystem Specification Index (`MOD-01`–`MOD-20` + `SUB-AI-01`)

| ID | Module / Subsystem Name | Canonical Schema | Primary API Prefix | Specification Document | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MOD-01` | Foundation, Identity & Access Management | `iam` | `/api/v1/auth/*`, `/api/v1/iam/*` | [MODULE_01_FOUNDATION_IDENTITY_ACCESS.md](MODULE_01_FOUNDATION_IDENTITY_ACCESS.md) | Documented (Runtime Planned) |
| `MOD-02` | Admission Management | `admissions` | `/api/v1/admissions/*` | [MODULE_02_ADMISSION_MANAGEMENT.md](MODULE_02_ADMISSION_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-03` | Academic Management | `academic` | `/api/v1/academics/*` | [MODULE_03_ACADEMIC_MANAGEMENT.md](MODULE_03_ACADEMIC_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-04` | Examination Management | `exam` | `/api/v1/exams/*` | [MODULE_04_EXAMINATION_MANAGEMENT.md](MODULE_04_EXAMINATION_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-05` | Fee & Financial Management | `finance` | `/api/v1/finance/*` | [MODULE_05_FEE_FINANCIAL_MANAGEMENT.md](MODULE_05_FEE_FINANCIAL_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-06` | Attendance Management | `attendance` | `/api/v1/attendance/*` | [MODULE_06_ATTENDANCE_MANAGEMENT.md](MODULE_06_ATTENDANCE_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-07` | Faculty & Professor Portal | `faculty` | `/api/v1/faculty/*` | [MODULE_07_FACULTY_PROFESSOR_PORTAL.md](MODULE_07_FACULTY_PROFESSOR_PORTAL.md) | Documented (Runtime Planned) |
| `MOD-08` | Department Management | `org` | `/api/v1/departments/*` | [MODULE_08_DEPARTMENT_MANAGEMENT.md](MODULE_08_DEPARTMENT_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-09` | Scholarship & Student Welfare | `welfare` | `/api/v1/welfare/*` | [MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md](MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md) | Documented (Runtime Planned) |
| `MOD-10` | Hostel & Campus Management | `campus` | `/api/v1/campus/*` | [MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md](MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-11` | Library Management | `library` | `/api/v1/library/*` | [MODULE_11_LIBRARY_MANAGEMENT.md](MODULE_11_LIBRARY_MANAGEMENT.md) | Documented (Runtime Planned) |
| `MOD-12` | Student Help Desk | `helpdesk` | `/api/v1/helpdesk/*` | [MODULE_12_STUDENT_HELP_DESK.md](MODULE_12_STUDENT_HELP_DESK.md) | Documented (Runtime Planned) |
| `MOD-13` | Notifications & Communication | `notifications` | `/api/v1/notifications/*` | [MODULE_13_NOTIFICATIONS_COMMUNICATION.md](MODULE_13_NOTIFICATIONS_COMMUNICATION.md) | Documented (Runtime Planned) |
| `MOD-14` | Events & Opportunities | `events` | `/api/v1/events/*` | [MODULE_14_EVENTS_OPPORTUNITIES.md](MODULE_14_EVENTS_OPPORTUNITIES.md) | Documented (Runtime Planned) |
| `MOD-15` | Research & Innovation | `research` | `/api/v1/research/*` | [MODULE_15_RESEARCH_INNOVATION.md](MODULE_15_RESEARCH_INNOVATION.md) | Documented (Runtime Planned) |
| `MOD-16` | Alumni & Placement Management | `alumni_placement` | `/api/v1/alumni/*`, `/api/v1/placements/*` | [MODULE_16_ALUMNI_PLACEMENT.md](MODULE_16_ALUMNI_PLACEMENT.md) | Documented (Runtime Planned) |
| `MOD-17` | Governance & Institutional Administration | `governance` | `/api/v1/governance/*` | [MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md](MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md) | Documented (Runtime Planned) |
| `MOD-18` | Analytics & Institutional Intelligence | `analytics` | `/api/v1/analytics/*` | [MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md](MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md) | Documented (Runtime Planned) |
| `MOD-19` | Security, Privacy & Audit Management | `security`, `audit` | `/api/v1/security/*`, `/api/v1/audit/*`, `/api/v1/privacy/*` | [MODULE_19_SECURITY_PRIVACY_AUDIT.md](MODULE_19_SECURITY_PRIVACY_AUDIT.md) | Documented (Runtime Planned) |
| `MOD-20` | Integration, Interoperability & API Gateway | `integration` | `/api/v1/integrations/*`, `/api/v1/gateway/*` | [MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md](MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md) | Documented (Runtime Planned) |
| `SUB-AI-01` | Supporting AI / RAG University Assistant | `ai_rag` | `/api/v1/ai-assistant/*` | [SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md](SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md) | Documented (Runtime Planned) |

## 4. Core Functional Requirements Summary (Preserved Baseline IDs)

Each requirement uses a globally unique ID conforming to `schemas/requirements.schema.json`. Full baseline specifications reside in [Functional Requirements](FUNCTIONAL_REQUIREMENTS.md) and the module specifications above.

| Req ID | Domain | Requirement Summary | Priority | Status |
| :--- | :--- | :--- | :--- | :--- |
| `FR-AUTH-001` | Identity & Auth (`MOD-01`) | Unified user registration, Argon2id credential authentication, and secure session management | Critical | Planned |
| `FR-AUTH-002` | Identity & Auth (`MOD-01`) | Role-Based Access Control (RBAC) with organizational unit (`academic_faculty_id`/`department_id`) scoping | Critical | Planned |
| `FR-AUTH-003` | Identity & Auth (`MOD-01`) | Multi-Factor Authentication (TOTP/WebAuthn) mandatory for privileged and examination roles | Critical | Planned |
| `FR-STUDENT-001` | Student Services (`MOD-03`) | Unified student profile lifecycle, enrollment history, and digital ID record (synthetic data) | High | Planned |
| `FR-FACULTY-001` | Faculty Services (`MOD-06`/`MOD-07`) | Faculty profile, course allocation, attendance capture, and internal assessment entry | High | Planned |
| `FR-ACAD-001` | Academic Management (`MOD-03`) | Academic calendar, faculty/department hierarchy, program curriculum, and credit-course catalog | High | Planned |
| `FR-EXAM-001` | Examination Management (`MOD-04`) | Exam registration, hall-ticket generation, separation-of-duties grade entry, and result publication | Critical | Planned |
| `FR-ADMIT-001` | Admission Management (`MOD-02`) | Multi-stage admission application, document verification workflow, and merit-list allocation | High | Planned |
| `FR-FIN-001` | Financial Management (`MOD-05`) | Fee structure definition, immutable ledger entries, receipt generation, and payment adapter boundary | High | Planned |
| `FR-DEPT-001` | Department Admin (`MOD-08`) | Departmental timetable management, workload tracking, and approval queues | Medium | Planned |
| `FR-ADMIN-001` | University Admin (`MOD-17`) | Institution-wide circular publication, policy registry, and organizational master governance | Medium | Planned |
| `FR-RES-001` | Research & Innovation (`MOD-15`) | Research project registry, grant tracking, publication index, and ethics review workflow | Medium | Planned |
| `FR-LIB-001` | Library Services (`MOD-11`) | Bibliographic catalog search, circulation (issue/return/renewal), and fine ledger integration | Medium | Planned |
| `FR-HOSTEL-001` | Hostel Services (`MOD-10`) | Hostel allotment, room inventory, mess billing linkage, and maintenance ticket tracking | Medium | Planned |
| `FR-WELFARE-001` | Student Welfare (`MOD-09`) | Scholarship/aid application tracking, grievance redressal workflow, and counseling appointment requests | Medium | Planned |
| `FR-COMM-001` | Communication (`MOD-13`) | Targeted institutional notifications (in-app, email/SMS adapter) with delivery audit logs | Medium | Planned |
| `FR-ANALYTICS-001` | Institutional Analytics (`MOD-18`) | Anonymized/aggregated executive dashboards for enrollment, pass rates, and resource utilization | Medium | Planned |
| `FR-AI-001` | Artificial Intelligence (`SUB-AI-01`) | Citation-backed multilingual RAG assistant (English, Gujarati, Hindi) over public/authorized institutional documents | Medium | Planned |

## 5. Non-Functional Requirements Summary (Preserved Baseline IDs)

Full specifications and the Three-Tier Institutional SLO Matrix (`Proposed Design Target — Unverified (Planned)`) reside in [Non-Functional Requirements](NON_FUNCTIONAL_REQUIREMENTS.md).

| Req ID | Category | Requirement Summary | Priority | Status |
| :--- | :--- | :--- | :--- | :--- |
| `NFR-SEC-001` | Security | TLS 1.3 in transit, AES-256-GCM at rest for restricted fields, zero plaintext secrets | Critical | Planned |
| `NFR-SEC-002` | Security | Append-only tamper-evident Tier 1 audit logging (`MOD-19`) for all authentication, grade, fee, and RBAC mutations | Critical | Planned |
| `NFR-PERF-001` | Performance | Proposed Design Target — Unverified (Planned): P95 API response time `<= 300 ms` (Tier 1) under synthetic baseline load | High | Planned |
| `NFR-AVAIL-001` | Availability | Proposed Design Target — Unverified (Planned): `99.5%` (Tier 1) / `99.9%` (Tier 0) operational availability | High | Planned |
| `NFR-ACCESS-001` | Accessibility | Compliance with WCAG 2.1 Level AA for all future web portal interfaces | High | Planned |
| `NFR-PORT-001` | Portability | Foundation tooling and prototype test suites must run natively on Android Termux (Python 3) and standard Linux | High | Implemented & Tested |
| `NFR-PRIV-001` | Privacy | Purpose limitation, data minimization, and PII redaction (`k >= 5`) before `MOD-18` analytics or `SUB-AI-01` RAG indexing | Critical | Planned |
| `NFR-MAINT-001` | Maintainability | Automated repository validation, JSON Schema validation, and modular monolith boundary enforcement | High | Implemented & Tested |

## 6. External Interface Requirements

1. **User Interfaces:** Future Next.js + TypeScript + Tailwind CSS PWA consuming versioned REST APIs. Visual design is intentionally omitted pending owner-provided UI/UX specifications.
2. **API Interfaces:** RESTful JSON over HTTPS (`/api/v1/*`), OpenAPI 3.1 contract, uniform **IETF RFC 9457 (`application/problem+json`)** error responses across `MOD-01`–`MOD-20` and `SUB-AI-01`. See [API Architecture](../03_ARCHITECTURE/API_ARCHITECTURE.md).
3. **Database Interfaces:** SQLAlchemy/Psycopg (PostgreSQL `15+`, `UUIDv7` surrogate PKs, logical schemas) with SQLite compatibility layer for isolated prototype tests. See [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md).
4. **External Institutional Adapters (Requires Institutional Authorization):** Payment gateway, SMS/SMTP gateway, National Academic Depository (NAD) / Academic Bank of Credits (ABC), and University SSO — modeled via mock adapters only during independent prototyping via `MOD-20`. See [Integration Architecture](../03_ARCHITECTURE/INTEGRATION_ARCHITECTURE.md).

## 7. Security & Accessibility Requirements

- **Security:** Every endpoint enforces authentication (unless explicitly public), RBAC/ABAC authorization, strict Pydantic input validation, rate limiting, and structured Tier 1 `MOD-19` security audit logging. See [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md).
- **Accessibility:** Semantic HTML landmarks, keyboard-only navigability, ARIA labels, screen-reader compatibility, and multilingual UTF-8 rendering (English, Gujarati, Hindi) are mandatory architectural constraints for Phase 7.

## 8. Acceptance Criteria

1. Every requirement in `docs/02_REQUIREMENTS/` carries a unique ID matching `schemas/requirements.schema.json`.
2. Every `FR-*`, `NFR-*`, and module specification (`MOD-01`–`MOD-20`, `SUB-AI-01`) maps to an architectural schema, API prefix, security control, and roadmap phase in [Requirements Traceability](REQUIREMENTS_TRACEABILITY.md).
3. No requirement is marked `Implemented` or `Tested` without verifiable repository artifacts and execution output.
