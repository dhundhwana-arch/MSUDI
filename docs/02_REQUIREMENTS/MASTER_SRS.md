# Master Software Requirements Specification (SRS) — MSU DI

- **Document Standard:** Adapted from ISO/IEC/IEEE 29148 / IEEE 830
- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.0.0`
- **Date:** 01 January 2027
- **Status:** Baseline Specification (Runtime System Planned)

---

## 1. Introduction

### 1.1 Purpose

This Master Software Requirements Specification (SRS) defines the functional, non-functional, interface, security, and accessibility requirements for **MSU DI**, an independently developed university digital infrastructure research and prototype initiative contextualized for The Maharaja Sayajirao University of Baroda.

### 1.2 Scope

MSU DI specifies an integrated 16-domain university platform built around a modular monolith core (Python/FastAPI + PostgreSQL) and a Progressive Web Application frontend (Next.js/TypeScript). Version `1.0.0` establishes requirements and engineering governance; no runtime portal modules are operational yet.

### 1.3 Definitions, Acronyms, and Status Labels

- **ABAC:** Attribute-Based Access Control (scoping access by faculty, department, or academic term).
- **ADR:** Architecture Decision Record.
- **DPDP Act:** Digital Personal Data Protection Act, 2023 (India).
- **MFA:** Multi-Factor Authentication.
- **PWA:** Progressive Web Application.
- **RAG:** Retrieval-Augmented Generation.
- **RBAC:** Role-Based Access Control.
- **Status Labels:** `Implemented`, `Tested`, `Partially Implemented`, `Planned`, `Blocked`, `Requires Institutional Authorization`.

### 1.4 References

- [Project Charter](../01_PROJECT_FOUNDATION/PROJECT_CHARTER.md)
- [Functional Requirements Catalog](FUNCTIONAL_REQUIREMENTS.md)
- [Non-Functional Requirements Catalog](NON_FUNCTIONAL_REQUIREMENTS.md)
- [User Roles & RBAC Matrix](USER_ROLES.md)
- [Requirements Traceability Matrix](REQUIREMENTS_TRACEABILITY.md)
- [Requirements JSON Schema](../../schemas/requirements.schema.json)

---

## 2. Overall Description

### 2.1 Product Perspective

MSU DI is conceived as a greenfield, self-contained modular platform designed to unify fragmented university workflows under a single identity, data model, and audit layer. External institutional systems (national academic depositories, payment gateways, SMS/email relays) are isolated behind explicit adapter interfaces and remain **Requires Institutional Authorization** during independent prototype development.

### 2.2 User Classes

Primary user classes are detailed in [User Roles](USER_ROLES.md) and include:

1. Applicants / Guests (public notices, admissions portal)
2. Students (academic records, courses, exams, fees, library, hostel, welfare)
3. Faculty Members (courses, attendance, grading, research, advising)
4. Department Administrators / Heads of Department (HODs)
5. Examination Branch Officers & Controller of Examinations
6. Finance & Accounts Officers
7. Admissions Officers
8. Library, Hostel, and Student Welfare Officers
9. University Executive Leadership (read-only institutional analytics)
10. System & Security Administrators (RBAC, audit logs, system health)

### 2.3 Operating & Development Environment Constraints

- **Developer Environment:** Android tablet with Termux, Python 3.10+, Git, and GitHub. Local development and test workflows must work without Docker or desktop-only IDEs.
- **Target Server Deployment (Future):** Linux container/VM environment with PostgreSQL 15+, reverse proxy (TLS 1.3), and S3-compatible object storage.
- **Synthetic Data Mandate:** All prototype development and testing strictly use synthetic datasets.
- **UI Design Restriction:** Final visual UI/UX design is deferred to the project owner; only architectural frontend requirements are specified in v1.0.0.

---

## 3. Core Functional Requirements Summary

Each requirement uses a globally unique ID conforming to `schemas/requirements.schema.json`. Full specifications reside in [Functional Requirements](FUNCTIONAL_REQUIREMENTS.md).

| Req ID | Domain | Requirement Summary | Priority | Status |
|---|---|---|---|---|
| `FR-AUTH-001` | Identity & Auth | Unified user registration, Argon2id credential authentication, and secure session management | Critical | Planned |
| `FR-AUTH-002` | Identity & Auth | Role-Based Access Control (RBAC) with organizational unit (faculty/department) scoping | Critical | Planned |
| `FR-AUTH-003` | Identity & Auth | Multi-Factor Authentication (TOTP/WebAuthn) mandatory for privileged and examination roles | Critical | Planned |
| `FR-STUDENT-001` | Student Services | Unified student profile lifecycle, enrollment history, and digital ID record (synthetic data) | High | Planned |
| `FR-FACULTY-001` | Faculty Services | Faculty profile, course allocation, attendance capture, and internal assessment entry | High | Planned |
| `FR-ACAD-001` | Academic Management | Academic calendar, faculty/department hierarchy, program curriculum, and credit-course catalog | High | Planned |
| `FR-EXAM-001` | Examination Management | Exam registration, hall-ticket generation, separation-of-duties grade entry, and result publication | Critical | Planned |
| `FR-ADMIT-001` | Admission Management | Multi-stage admission application, document verification workflow, and merit-list allocation | High | Planned |
| `FR-FIN-001` | Financial Management | Fee structure definition, immutable ledger entries, receipt generation, and payment adapter boundary | High | Planned |
| `FR-DEPT-001` | Department Admin | Departmental timetable management, workload tracking, and approval queues | Medium | Planned |
| `FR-ADMIN-001` | University Admin | Institution-wide circular publication, policy registry, and organizational master governance | Medium | Planned |
| `FR-RES-001` | Research & Innovation | Research project registry, grant tracking, publication index, and ethics review workflow | Medium | Planned |
| `FR-LIB-001` | Library Services | Bibliographic catalog search, circulation (issue/return/renewal), and fine ledger integration | Medium | Planned |
| `FR-HOSTEL-001` | Hostel Services | Hostel allotment, room inventory, mess billing linkage, and maintenance ticket tracking | Medium | Planned |
| `FR-WELFARE-001` | Student Welfare | Scholarship/aid application tracking, grievance redressal workflow, and counseling appointment requests | Medium | Planned |
| `FR-COMM-001` | Communication | Targeted institutional notifications (in-app, email/SMS adapter) with delivery audit logs | Medium | Planned |
| `FR-ANALYTICS-001` | Institutional Analytics | Anonymized/aggregated executive dashboards for enrollment, pass rates, and resource utilization | Medium | Planned |
| `FR-AI-001` | Artificial Intelligence | Citation-backed multilingual RAG assistant (English, Gujarati, Hindi) over public/authorized institutional documents | Medium | Planned |

---

## 4. Non-Functional Requirements Summary

Full specifications reside in [Non-Functional Requirements](NON_FUNCTIONAL_REQUIREMENTS.md).

| Req ID | Category | Requirement Summary | Priority | Status |
|---|---|---|---|---|
| `NFR-SEC-001` | Security | TLS 1.3 in transit, AES-256-GCM at rest for restricted fields, zero plaintext secrets | Critical | Planned |
| `NFR-SEC-002` | Security | Append-only tamper-evident audit logging for all authentication, grade, fee, and RBAC mutations | Critical | Planned |
| `NFR-PERF-001` | Performance | Target P95 API response time `<= 300 ms` for standard read endpoints under synthetic baseline load | High | Planned |
| `NFR-AVAIL-001` | Availability | Target `99.5%` planned operational availability for core academic services; graceful degradation during exam result peaks | High | Planned |
| `NFR-ACCESS-001` | Accessibility | Compliance with WCAG 2.1 Level AA for all future web portal interfaces | High | Planned |
| `NFR-PORT-001` | Portability | Foundation tooling and prototype test suites must run natively on Android Termux (Python 3) and standard Linux | High | Implemented & Tested |
| `NFR-PRIV-001` | Privacy | Purpose limitation, data minimization, and PII redaction before analytics or AI/RAG indexing | Critical | Planned |
| `NFR-MAINT-001` | Maintainability | Automated repository validation, JSON Schema validation, and modular monolith boundary enforcement | High | Implemented & Tested |

---

## 5. External Interface Requirements

1. **User Interfaces:** Future Next.js + TypeScript + Tailwind CSS PWA consuming versioned REST APIs. Visual design is intentionally omitted pending owner-provided UI/UX specifications.
2. **API Interfaces:** RESTful JSON over HTTPS (`/api/v1/*`), OpenAPI 3.1 contract, RFC 9457 Problem Details error responses. See [API Architecture](../03_ARCHITECTURE/API_ARCHITECTURE.md).
3. **Database Interfaces:** SQLAlchemy/Psycopg (PostgreSQL) with SQLite compatibility layer for isolated prototype tests. See [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md).
4. **External Institutional Adapters (Requires Institutional Authorization):** Payment gateway, SMS/SMTP gateway, National Academic Depository (NAD) / Academic Bank of Credits (ABC), and University SSO — modeled via mock adapters only during independent prototyping. See [Integration Architecture](../03_ARCHITECTURE/INTEGRATION_ARCHITECTURE.md).

---

## 6. Security & Accessibility Requirements

- **Security:** Every endpoint enforces authentication (unless explicitly public), RBAC/ABAC authorization, strict Pydantic input validation, rate limiting, and structured security audit logging. See [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md).
- **Accessibility:** Semantic HTML landmarks, keyboard-only navigability, ARIA labels, screen-reader compatibility, and multilingual UTF-8 rendering (English, Gujarati, Hindi) are mandatory architectural constraints for Phase 7.

---

## 7. Acceptance Criteria

1. Every requirement in `docs/02_REQUIREMENTS/` carries a unique ID matching `schemas/requirements.schema.json`.
2. Every `FR-*` and `NFR-*` maps to an architectural module, security control, and roadmap phase in [Requirements Traceability](REQUIREMENTS_TRACEABILITY.md).
3. No requirement is marked `Implemented` or `Tested` without verifiable repository artifacts and execution output.
