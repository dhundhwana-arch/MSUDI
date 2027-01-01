# MSU DI — PHASE 01: COMPREHENSIVE CROSS-MODULE ARCHITECTURE AUDIT REPORT

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. Executive Summary

This report presents the results of **Phase 01 — Comprehensive Cross-Module Architecture Audit (`MSU-DI-AUDIT-001`)** conducted across the complete **MSU DI** repository at commit `dd5fbb5` (`main`). All `65` repository files in the inspected snapshot (`60` Markdown files including `19` module specifications `MOD-02`–`MOD-20`, `1` JSON schema, `1` validator script, `1` test suite, and foundation/architecture/research documents) were forensically examined across **12 audit workstreams (A through L)**.

**Overall Architectural Verdict: CONDITIONALLY COHERENT — REQUIRES TARGETED v1.1 HARMONIZATION BEFORE BASELINE FREEZE.**

The 19 written module specifications demonstrate high domain depth, consistent adherence to `ADR-001` (Modular Monolith First), `ADR-002` (Python/FastAPI/Pydantic), `ADR-003` (PostgreSQL/SQLite local Termux parity), strict synthetic-only prototyping, and zero live university probing. However, the audit identified **19 evidence-backed findings** (`4` Critical, `6` High, `5` Medium, `2` Low, `2` Observations) that **must** be reconciled before freezing the requirements baseline or writing Phase 1 prototype code:

| Severity | Count | Finding IDs | Summary |
| :--- | :---: | :--- | :--- |
| **Critical** | `4` | `AUD-FND-001`–`AUD-FND-004` | `MOD-20` misnumbering of `MOD-04`–`MOD-12`; missing standalone `MODULE_01_*.md`; `MOD-20` vs. AI Assistant identity conflict; direct `/api/v1/opportunities` API collision between `MOD-14` and `MOD-16`. |
| **High** | `6` | `AUD-FND-005`–`AUD-FND-010` | Stale foundation indexes/RTM; schema name drift (`auth` vs `iam`, `campus` vs `hostel`, unexplicit `MOD-02`); identifier fragmentation (`UUID` vs `PRN` vs `student_id`); flat top-level API prefixes; overlapping local vs `MOD-19` audit logs; adjacent module handoff ambiguities. |
| **Medium** | `5` | `AUD-FND-011`–`AUD-FND-015` | `MOD-02` missing RFC 9457 error standard; uneven `WF-*`/`BR-*` numbering; `snake_case` vs `PascalCase` entity naming; unreconciled NFR numeric tiers; `project_validator.py` architectural blind spots. |
| **Low** | `2` | `AUD-FND-016`–`AUD-FND-017` | Section count / FR prefix variance across modules; top-level `README.md`/`CHANGELOG.md` index lag. |
| **Observation** | `2` | `AUD-FND-018`–`AUD-FND-019` | Strong Modular Monolith & ethical discipline; high-value Termux offline CI governance opportunity. |
| **Total** | **`19`** | **`AUD-FND-001`–`AUD-FND-019`** | **100% evidence-backed; zero fabricated findings; zero existing module files modified.** |

## 2. Audit Scope & Repository Inspection Record

- **Audit ID:** `MSU-DI-AUDIT-001` | **Date:** `01 January 2027` | **Inspected Commit:** `dd5fbb5` (`main`)
- **Repository:** `https://github.com/dhundhwana-arch/MSUDI`
- **Actual Repository Inventory Inspected:** `65` files (`60` Markdown documents, `1` JSON schema, `1` validator tool, `1` unittest suite, `.editorconfig`, `.gitignore`). Note: Termux `project_validator.py` reported `66` files in local working tree (1 additional local file outside the clean snapshot); see `09_AUDIT_EXECUTION_AND_LIMITATIONS.md`.
- **Module Files Verified:** `19` standalone module specification files (`MODULE_02` through `MODULE_20`). **`MODULE_01_*.md` is absent** (`AUD-FND-002`).

### Canonical 20-Module Ground Truth Inventory

| Module | Actual Repository Title | Source Path | Logical Schema | Observed API Prefix(es) | Scale |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `MOD-01` | Foundation Identity, Auth & RBAC | (Missing `MODULE_01_*.md` — in `MASTER_SRS.md` / `SECURITY_ARCHITECTURE.md`) | `iam` (vs `auth` in DB Strategy) | `/api/v1/auth/*, /api/v1/iam/*` | Foundation IAM |
| `MOD-02` | Admission Management | `docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md` | `admissions` (unexplicit in doc) | `/api/v1/admissions/*` | 55 FRs, 27 APIs |
| `MOD-03` | Academic Management | `docs/02_REQUIREMENTS/MODULE_03_ACADEMIC_MANAGEMENT.md` | `academic` | `/api/v1/academic/*` | 64 FRs, 27 APIs |
| `MOD-04` | Examination Management | `docs/02_REQUIREMENTS/MODULE_04_EXAMINATION_MANAGEMENT.md` | `exam` | `/api/v1/exam/*` | 75 FRs, 35 APIs |
| `MOD-05` | Fee & Financial Management | `docs/02_REQUIREMENTS/MODULE_05_FEE_FINANCIAL_MANAGEMENT.md` | `finance` | `/api/v1/finance/*` | 76 FRs, 35 APIs |
| `MOD-06` | Attendance Management | `docs/02_REQUIREMENTS/MODULE_06_ATTENDANCE_MANAGEMENT.md` | `attendance` | `/api/v1/attendance/*` | 74+ FRs, 30 APIs |
| `MOD-07` | Faculty & Professor Portal | `docs/02_REQUIREMENTS/MODULE_07_FACULTY_PROFESSOR_PORTAL.md` | `faculty` | `/api/v1/faculty/*` | 76+ FRs, 34 APIs |
| `MOD-08` | Department Management | `docs/02_REQUIREMENTS/MODULE_08_DEPARTMENT_MANAGEMENT.md` | `org` | `/api/v1/org/*, /api/v1/departments/*` | 80 FRs, 36 APIs |
| `MOD-09` | Scholarship & Student Welfare | `docs/02_REQUIREMENTS/MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md` | `welfare` | `/api/v1/scholarships/*, /api/v1/welfare/*` | 96 FRs, 49 APIs |
| `MOD-10` | Hostel & Campus Management | `docs/02_REQUIREMENTS/MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md` | `campus` | `/api/v1/campus/*, /api/v1/campuses/*` | 99 FRs, 52 APIs |
| `MOD-11` | Library Management | `docs/02_REQUIREMENTS/MODULE_11_LIBRARY_MANAGEMENT.md` | `library` | `/api/v1/library/*, /api/v1/catalogue/*` | 100 FRs, 55 APIs |
| `MOD-12` | Student Help Desk | `docs/02_REQUIREMENTS/MODULE_12_STUDENT_HELP_DESK.md` | `helpdesk` | `/api/v1/helpdesk/*, /api/v1/knowledge-base/*` | 100 FRs, 40 APIs |
| `MOD-13` | Notifications & Communication | `docs/02_REQUIREMENTS/MODULE_13_NOTIFICATIONS_COMMUNICATION.md` | `notifications` | `/api/v1/notification-*/*, /api/v1/announcements/*` | 104 FRs, 46 APIs |
| `MOD-14` | Events & Opportunities | `docs/02_REQUIREMENTS/MODULE_14_EVENTS_OPPORTUNITIES.md` | `events` | `/api/v1/events/*, /api/v1/opportunities/* (COLLISION)` | 100 FRs, 43 APIs |
| `MOD-15` | Research & Innovation | `docs/02_REQUIREMENTS/MODULE_15_RESEARCH_INNOVATION.md` | `research` | `/api/v1/research/*, /api/v1/datasets/*, /api/v1/ip/*` | 104 FRs, 41 APIs |
| `MOD-16` | Alumni & Placement | `docs/02_REQUIREMENTS/MODULE_16_ALUMNI_PLACEMENT.md` | `alumni_placement` | `/api/v1/alumni/*, /api/v1/opportunities/* (COLLISION)` | 96 FRs, 43 APIs |
| `MOD-17` | Governance & Institutional Admin | `docs/02_REQUIREMENTS/MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md` | `governance` | `/api/v1/governance/*` | 100 FRs, 44 APIs |
| `MOD-18` | Analytics & Institutional Intelligence | `docs/02_REQUIREMENTS/MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md` | `analytics` | `/api/v1/analytics/*` | 100 FRs, 43 APIs |
| `MOD-19` | Security, Privacy & Audit | `docs/02_REQUIREMENTS/MODULE_19_SECURITY_PRIVACY_AUDIT.md` | `security`, `audit` | `/api/v1/security/*` | 105 FRs, 44 APIs |
| `MOD-20` | Integration, Interoperability & API Gateway | `docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` | `integration` | `/api/v1/integration/*` | 100 FRs, 50 APIs |

## 3. Audit Methodology & Evaluation Principles

The audit applied programmatic forensic extraction (Python regex/AST scans over all `65` files) combined with architectural cross-reading against all **16 architecture principles** (Single Responsibility, Clear Domain Ownership, Modular Monolith Compatibility, Loose Coupling, High Cohesion, Explicit Integration Contracts, Consistent Identifiers, Data Integrity, Least Privilege, Privacy by Design, Auditability, Failure Isolation, Backward Compatibility, Testability, Maintainability, Appropriate Complexity). Every finding distinguishes **confirmed defects** from **potential risks** and cites exact source paths and sections.

## 4. Visual Architecture Overview (Existing Documented Architecture)

### Diagram 1 — Overall Module Architecture (Existing Documented State at `dd5fbb5`)
```mermaid
flowchart TB
    subgraph FOUND["Foundation & Cross-Cutting Governance"]
        M01["MOD-01: IAM & Auth (Foundation Docs Only - No MODULE_01.md)"]
        M17["MOD-17: Governance & Institutional Admin"]
        M18["MOD-18: Analytics & Intelligence"]
        M19["MOD-19: Security, Privacy & Audit"]
        M20["MOD-20: Integration & API Gateway (Numbering Drift on MOD-04..12)"]
    end
    subgraph CORE["Core Academic & Student Operations (Modular Monolith)"]
        M02["MOD-02: Admissions"]
        M03["MOD-03: Academic"]
        M04["MOD-04: Examinations"]
        M05["MOD-05: Finance & Fees"]
        M06["MOD-06: Attendance"]
        M07["MOD-07: Faculty Portal"]
        M08["MOD-08: Department Mgmt"]
    end
    subgraph CAMPUS["Campus Services, Welfare & Ecosystem"]
        M09["MOD-09: Scholarship & Welfare"]
        M10["MOD-10: Hostel & Campus"]
        M11["MOD-11: Library"]
        M12["MOD-12: Student Help Desk"]
        M13["MOD-13: Notifications"]
        M14["MOD-14: Events & Opportunities"]
        M15["MOD-15: Research & Innovation"]
        M16["MOD-16: Alumni & Placement"]
    end
    AI["Isolated ai_rag_service (Unnumbered; Cited as MOD-20 in MOD-12..19)"]
    M20 --> CORE
    M20 --> CAMPUS
    M20 --> AI
    M01 --> M20
    M19 <--> M20
    CORE --> M18
    CAMPUS --> M18
```

### Diagram 4 — Critical Student Lifecycle Data Flow (Existing Documented State)
```mermaid
flowchart LR
    APP["Applicant (MOD-02 Admissions)"] -->|"Admission Approved + Fee Paid (MOD-05)"| STU["Enrolled Student (MOD-03 Academic)"]
    STU -->|"Class Sessions"| ATT["Attendance (MOD-06)"]
    STU -->|"Eligibility Check"| EXM["Examinations & Results (MOD-04)"]
    STU -->|"Financial Aid"| SWF["Scholarships (MOD-09) -> Ledger (MOD-05)"]
    STU -->|"Campus Life"| SVC["Hostel (MOD-10), Library (MOD-11), Help Desk (MOD-12)"]
    EXM -->|"Graduation Confirmed"| ALU["Alumni & Placement (MOD-16)"]
    STU -.->|"Cross-Cutting Events"| NTF["Notifications (MOD-13) & Analytics (MOD-18)"]
```

## 5. Audit Workstream Results (Workstreams A through L)

### Workstream A — Documentation Integrity Audit
- **Confirmed:** All `19` module files pass `project_validator.py --strict-clean` (`0` broken relative links, `94` valid Mermaid blocks, `0` forbidden secret files).
- **Gaps Identified:** Missing `MODULE_01_*.md` (`AUD-FND-002`); stale `MASTER_SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `REQUIREMENTS_TRACEABILITY.md`, and `README.md` (`AUD-FND-005`, `AUD-FND-017`); uneven `WF-*`/`BR-*` numbering (`AUD-FND-012`); FR prefix and section-count variance (`AUD-FND-016`).

### Workstream B — Module Responsibility & Ownership Audit

| Domain Capability | Primary Owning Module | Supporting Modules | Shared Responsibilities | Confirmed Overlap / Risk | Recommended Ownership Clarification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Identity, Auth, MFA & RBAC** | `MOD-01` | `MOD-19`, `MOD-20` | `MOD-19` defines security policies; `MOD-20` enforces token validation at edge. | `MOD-01` lacks standalone spec (`AUD-FND-002`). | Author `MODULE_01_*.md`; `MOD-01` owns credentials/tokens, `MOD-19` owns policy/audit, `MOD-20` owns edge enforcement. |
| **Student Academic Identity** | `MOD-03` (Academic) | `MOD-02` (Admissions) | `MOD-02` owns pre-enrollment applicant; `MOD-03` owns enrolled student record. | Handoff ID (`applicant_id` -> `student_id` + `PRN`) under-specified (`AUD-FND-007`). | `MOD-02` emits `admission.enrollment.approved`; `MOD-03` mints canonical `student_id` (UUID) and `PRN`. |
| **Academic vs. Exam Records** | `MOD-03` (Curriculum) / `MOD-04` (Exams) | `MOD-06`, `MOD-07` | Attendance eligibility (`MOD-06`) gates `MOD-04` hall tickets; `MOD-03` owns syllabus/registration. | `MOD-20` mislabeled `MOD-04` as SIS and `MOD-08` as Exams (`AUD-FND-001`). | Fix `MOD-20` matrices; keep strict `MOD-03` (curriculum/enrollment) vs `MOD-04` (marks/grades/transcripts). |
| **Scholarship Financial Records** | `MOD-05` (Ledger) / `MOD-09` (Welfare) | `MOD-17`, `MOD-18` | `MOD-09` owns scholarship eligibility/awards; `MOD-05` owns actual disbursement ledger & reconciliation. | Risk of dual disbursement state (`AUD-FND-010`). | `MOD-09` emits `welfare.scholarship.approved`; `MOD-05` executes financial posting and returns `receipt_id`. |
| **Attendance vs. Faculty Portal** | `MOD-06` (Attendance) / `MOD-07` (Faculty) | `MOD-03`, `MOD-08` | Faculty mark attendance via `MOD-07` UI backed by `MOD-06` APIs. | Clean in `MOD-06`/`MOD-07`, but `MOD-07` lacks `UUID` PK declarations (`AUD-FND-007`). | Keep `MOD-06` as sole write owner of attendance tables; `MOD-07` is a persona portal/orchestration layer. |
| **Department vs. Faculty Admin** | `MOD-08` (Org/Dept) / `MOD-07` (Faculty) | `MOD-03`, `MOD-17` | `MOD-08` owns department structure & workload allocation; `MOD-07` owns faculty personal workflows. | Workload/course assignment overlap (`AUD-FND-010`). | `MOD-08` is authoritative for org hierarchy & teaching load allocations; `MOD-07` consumes read/acknowledge APIs. |
| **Help Desk vs. Notifications** | `MOD-12` (Tickets) / `MOD-13` (Messaging) | `MOD-20` (SMS/Email ACL) | `MOD-12` owns ticket lifecycle & KB; `MOD-13` owns all outbound delivery templates & channels. | Overlap on campus-wide alerts (`AUD-FND-010`). | `MOD-12` never sends direct Email/SMS; always emits events to `MOD-13`. |
| **Events vs. Research & Placement** | `MOD-14` (Events) / `MOD-15` (Research) / `MOD-16` (Placement) | `MOD-13`, `MOD-18` | `MOD-14` and `MOD-16` both define `/api/v1/opportunities` (`AUD-FND-004`). | **Confirmed Critical API collision** (`AUD-FND-004`). | Separate namespaces: `/api/v1/events/opportunities/*` (`MOD-14`) vs `/api/v1/placements/opportunities/*` (`MOD-16`). |
| **Alumni vs. Governance** | `MOD-16` (Alumni) / `MOD-17` (Governance) | `MOD-04`, `MOD-19` | `MOD-17` owns statutory bodies/policies; `MOD-16` owns alumni associations & placement cell. | Clean separation overall; clarify alumni board representation via `MOD-17` committee membership. | `MOD-17` owns formal university committees; `MOD-16` owns alumni profiles & placement drives. |
| **Analytics vs. Module Reporting** | `MOD-18` (Enterprise BI) | `MOD-02`–`MOD-17`, `MOD-20` | Domain modules provide operational single-module lists; `MOD-18` owns cross-module KPIs & marts. | Potential duplicate BI queries on OLTP schemas (`AUD-FND-010`). | Restrict domain modules to operational queries; route executive/cross-module KPIs strictly through `MOD-18`. |
| **Security, Privacy & Audit vs. Gateway** | `MOD-19` (Governance/Audit) / `MOD-20` (Gateway/ACL) | `MOD-01` | `MOD-19` owns policies, DSAR/consent, master `audit` store; `MOD-20` enforces at edge & emits audit events. | Local audit tables in `MOD-06`–`MOD-17` compete with `MOD-19` (`AUD-FND-009`). | Centralize security/compliance audit in `MOD-19`; retain only business ledgers locally. |

### Workstream C — Architecture Consistency Audit
- **Modular Monolith Direction Preserved:** `ADR-001` (Modular Monolith First) is honored across all 20 modules without premature microservices.
- **Circular Dependency Assessment:** No hard circular runtime database dependencies exist provided `MOD-20` numbering (`AUD-FND-001`) is corrected and `MOD-13`/`MOD-18`/`MOD-19` communicate asynchronously via `MOD-20`'s transactional outbox. See `02_MODULE_DEPENDENCY_MATRIX.md` for the full Mermaid dependency graph.

### Workstream D — Database & Entity Consistency Audit
- Inspected all conceptual data models across `MOD-02`–`MOD-20` (~600+ entities). Key findings: schema name drift (`AUD-FND-006`), `snake_case` vs `PascalCase` naming drift (`AUD-FND-013`), and missing `UUID` primary-key declarations in `MOD-06`, `MOD-07`, `MOD-16`, `MOD-17` (`AUD-FND-007`). Full matrix in `03_DATA_ENTITY_CONSISTENCY_MATRIX.md`.

### Workstream E — Identifier & Naming Convention Audit
- Confirmed fragmentation across `UUID`, `PRN`, and untyped `student_id` (`AUD-FND-007`). Recommended canonical strategy: immutable `UUID` surrogate keys for all cross-module FKs and API paths; institutional `PRN`/codes strictly as unique indexed business attributes.

### Workstream F — API Contract Consistency Audit
- Confirmed Critical route collision on `POST/GET /api/v1/opportunities` (`MOD-14` vs `MOD-16`, `AUD-FND-004`), unscoped flat prefixes (`AUD-FND-008`), and missing RFC 9457 error contract in `MOD-02` (`AUD-FND-011`). Full matrix in `04_API_CONTRACT_CONSISTENCY_MATRIX.md`.

### Workstream G — Integration & Data Flow Audit
- Confirmed `MOD-20` misnumbering of `MOD-04`–`MOD-12` (`AUD-FND-001`) and `ai_rag_service` unnumbered status (`AUD-FND-003`). Full matrices in `02_MODULE_DEPENDENCY_MATRIX.md`.

### Workstream H — Security Architecture Audit
- Confirmed strong defensive posture (`MOD-19` aligned with OWASP ASVS 5.0, NIST CSF 2.0, DPDP Act 2023) and clear theoretical split between `MOD-01`, `MOD-19`, and `MOD-20`, gated on authoring `MODULE_01_*.md` (`AUD-FND-002`) and unifying audit logging (`AUD-FND-009`). Full review in `05_SECURITY_PRIVACY_CROSS_MODULE_REVIEW.md`.

### Workstream I — Privacy & Data Governance Audit
- Consent, PII classification (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED_PII`), and synthetic-data rules are consistently referenced in `MOD-15`–`MOD-20`, but retention schedules and DSAR deletion boundaries across `MOD-02`–`MOD-14` need centralized harmonization under `MOD-19`. Detailed in `05_SECURITY_PRIVACY_CROSS_MODULE_REVIEW.md`.

### Workstream J — Workflow Consistency Audit
- Reviewed all 16 critical end-to-end university workflows (Applicant -> Admitted Student -> Academic Registration -> Attendance -> Exam -> Fee/Scholarship -> Hostel/Library/Help Desk -> Notifications -> Events -> Research -> Placement/Alumni -> Governance -> Security Incident -> Integration Approval). All 16 have documented module owners; handoff gaps occur at `MOD-02`->`MOD-03` ID minting (`AUD-FND-007`), `MOD-05`<->`MOD-09` disbursement (`AUD-FND-010`), and `MOD-20` payment/exam routing (`AUD-FND-001`).

### Workstream K — Non-Functional Requirements Audit
- All modules properly distinguish `Planned` design targets from verified benchmarks. However, per-module latency/availability/retention numbers lack a single tiered SLO catalog (`AUD-FND-014`).

### Workstream L — Testing & Traceability Audit
- Confirmed `REQUIREMENTS_TRACEABILITY.md` is frozen at `v1.0.0` (`AUD-FND-005`), `MOD-02`/`MOD-18` lack `WF-*` IDs (`AUD-FND-012`), and `tools/project_validator.py` checks syntax/hygiene only—not architectural consistency (`AUD-FND-015`). Full index in `08_AUDIT_TRACEABILITY_INDEX.md`.

## 6. Confirmed Findings & Observations (`AUD-FND-001` to `AUD-FND-019`)

### `AUD-FND-001` — Module Ownership & Numbering Contradiction (`Critical` | Confidence: `High`)
- **Affected Modules:** `MOD-04`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-09`, `MOD-10`, `MOD-12`, `MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` vs. `docs/02_REQUIREMENTS/MODULE_04_EXAMINATION_MANAGEMENT.md` through `MODULE_12_STUDENT_HELP_DESK.md`
- **Source Section:** `MOD-20` Sections `30`–`33` (lines `2237`–`2270`), `FR-INT-027`, `FR-INT-041`, `FR-INT-043`, `FR-INT-060`, `FR-INT-091`, `WF-INT-08`, `WF-INT-15`, `WF-INT-16`, `WF-INT-22`
- **Requirement IDs:** `FR-INT-027`, `FR-INT-041`, `FR-INT-043`, `FR-INT-060`, `FR-INT-091`
- **Evidence:** `MOD-20` L2237–L2245 & L2262–L2270 map `MOD-04` -> Student Information System (`students`), `MOD-05` -> Faculty & Staff (`hr`), `MOD-07` -> LMS (`lms`), `MOD-08` -> Examination (`examinations`), `MOD-09` -> Finance (`finance`), `MOD-10` -> `hostel`, and `MOD-12` -> Campus Operations (`operations`). In actual repository files, `MOD-04` is Examination Management (`exam`), `MOD-05` is Fee & Financial Management (`finance`), `MOD-07` is Faculty & Professor Portal (`faculty`), `MOD-08` is Department Management (`org`), `MOD-09` is Scholarship & Student Welfare (`welfare`), `MOD-10` is Hostel & Campus (`campus`), and `MOD-12` is Student Help Desk (`helpdesk`).
- **Technical Explanation:** `MOD-20` serves as the authoritative `ModuleOwnershipRegistry` for API Gateway routing, database schema isolation, and event namespaces. Because `MOD-20` used an inverted/shifted numbering map for `MOD-04`–`MOD-12`, its routing, payment webhook (`MOD-09` instead of `MOD-05`), and exam export (`MOD-08` instead of `MOD-04`) references contradict the actual domain specifications.
- **Impact:** Implementing `MOD-20`'s ownership registry as written would misroute payment gateway webhooks to Scholarship/Welfare (`MOD-09`) instead of Finance (`MOD-05`), misroute exam NAD/ABC exports to Department Management (`MOD-08`) instead of Examinations (`MOD-04`), and reject valid API registrations.
- **Recommended Correction:** Approve a targeted v1.1 revision of `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` realigning Sections `17`, `24`, `28`, and `30`–`33` to the exact canonical module numbering, schemas, and URI prefixes of `MOD-01`–`MOD-19`.
- **Dependencies:** Must be resolved before `ModuleOwnershipRegistry` seeding and Phase 1 gateway route configuration.

### `AUD-FND-002` — Missing Authoritative Module Specification (`Critical` | Confidence: `High`)
- **Affected Modules:** `MOD-01` (and all dependent modules `MOD-02`–`MOD-20`)
- **Source Document Path:** `docs/02_REQUIREMENTS/` (directory listing) vs. `docs/02_REQUIREMENTS/MASTER_SRS.md`, `USER_ROLES.md`, `docs/05_SECURITY/SECURITY_ARCHITECTURE.md`
- **Source Section:** `docs/02_REQUIREMENTS/` (19 `MODULE_*.md` files found; `MODULE_01_*.md` absent)
- **Requirement IDs:** `FR-AUTH-001`–`FR-AUTH-003` (in `REQUIREMENTS_TRACEABILITY.md`)
- **Evidence:** Repository inspection confirms `19` module specifications exist (`MODULE_02` through `MODULE_20`), with zero `MODULE_01_*.md` file. Every downstream module (`MOD-02`–`MOD-20`) depends on `MOD-01` for authentication, JWT/JWKS issuance, RBAC/ABAC claims, MFA, session revocation, and OIDC/SAML federation.
- **Technical Explanation:** While `MASTER_SRS.md` (`137` lines), `USER_ROLES.md`, and `SECURITY_ARCHITECTURE.md` (`66` lines) define high-level identity principles, `MOD-01` lacks a formal module-level specification containing canonical IAM entities (`User`, `Role`, `Permission`, `Session`, `MFACredential`), `/api/v1/auth/*` & `/api/v1/iam/*` contracts, and testable `FR-IAM-*` acceptance criteria.
- **Impact:** Engineers implementing `MOD-02`–`MOD-20` lack a single authoritative contract for token claim structures (e.g., `student_id`, `employee_id`, `faculty_id`, `department_id`), session revocation events, and RBAC permission naming.
- **Recommended Correction:** Author `docs/02_REQUIREMENTS/MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` (with owner approval) formalizing `MOD-01` entities, `/api/v1/auth/*` & `/api/v1/iam/*` APIs, JWT claim schema, and `MOD-19`/`MOD-20` handoffs.
- **Dependencies:** Blocks Phase 1 authentication and gateway token-verification prototype implementation.

### `AUD-FND-003` — Module Scope & AI Subsystem Ownership Conflict (`Critical` | Confidence: `High`)
- **Affected Modules:** `MOD-12`, `MOD-13`, `MOD-14`, `MOD-15`, `MOD-16`, `MOD-17`, `MOD-18`, `MOD-19`, `MOD-20`, `ai_rag_service`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_13_NOTIFICATIONS_COMMUNICATION.md` (L371), `MODULE_14_EVENTS_OPPORTUNITIES.md` (L249), `MODULE_16_ALUMNI_PLACEMENT.md` (L793), `MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md` (L850), `MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md` (L20), `MODULE_19_SECURITY_PRIVACY_AUDIT.md` (L20), `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (L191) vs. `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` (Section `7`)
- **Source Section:** `MOD-14` `FR-EVT-064`, `MOD-13` Section `14`, `MOD-19` Section `1`, `MOD-20` Sections `7`, `40` (`ASM-INT-01`), `42` (`ORQ-INT-001`)
- **Requirement IDs:** `FR-EVT-064`, `FR-INT-027`, `ASM-INT-01`, `ORQ-INT-001`
- **Evidence:** Eight prior specifications and the Research Register reference `MOD-20` as **AI University Assistant / AI Services**, whereas `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` defines `MOD-20` as **Integration, Interoperability & API Gateway Management** and relegates `ai_rag_service` to an unnumbered isolated service.
- **Technical Explanation:** Two distinct architectural capabilities (Integration/API Gateway vs. Multilingual AI/RAG University Assistant) collided on the `MOD-20` identifier during sequential drafting. While `MOD-20` transparently documented the reconciliation, the AI/RAG Assistant now has zero dedicated functional specification despite 8 modules depending on its read-only feeds and guardrails.
- **Impact:** Cross-module references to `MOD-20` are ambiguous across `MOD-12`–`MOD-19`, and `ai_rag_service` lacks formal functional requirements, RAG citation rules, and multilingual (EN/GU/HI) evaluation criteria.
- **Recommended Correction:** Retain `MOD-20` as Integration, Interoperability & API Gateway Management; formally assign `ai_rag_service` a dedicated identifier (e.g., `SUB-AI-01` or `MOD-21` if owner approves) with its own specification; update `MOD-12`–`MOD-19` cross-references in a v1.1 harmonization pass.
- **Dependencies:** Requires explicit Project Owner approval (`ORQ-INT-001`).

### `AUD-FND-004` — Direct REST API Endpoint Path Collision (`Critical` | Confidence: `High`)
- **Affected Modules:** `MOD-14` (Events & Opportunities), `MOD-16` (Alumni & Placement), `MOD-20` (API Gateway)
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_14_EVENTS_OPPORTUNITIES.md` (L25, L468–L476) vs. `docs/02_REQUIREMENTS/MODULE_16_ALUMNI_PLACEMENT.md` (L573–L580)
- **Source Section:** `MOD-14` Conceptual REST API Specification & `MOD-16` Conceptual REST API Specification
- **Requirement IDs:** `FR-EVT-064`, `FR-INT-001`, `FR-INT-087`
- **Evidence:** `MOD-14` L468–469 defines `POST /api/v1/opportunities` and `GET /api/v1/opportunities` (with `/verify`, `/publish`, `/withdraw`, `/bookmark`). `MOD-16` L573–574 defines the exact same `POST /api/v1/opportunities` and `GET /api/v1/opportunities` (with `/approve`, `/eligibility/assess`, `/applications`). Additionally, `MOD-16` defines unscoped `/api/v1/applications` and `/api/v1/eligibility`.
- **Technical Explanation:** Two distinct modules claim identical HTTP methods and URI paths (`/api/v1/opportunities`) with incompatible domain models (campus events/general opportunities vs. employer-verified placement drives). A single API Gateway or FastAPI Modular Monolith cannot mount both routers without route collision (`409 Conflict` under `FR-INT-001`).
- **Impact:** Immediate routing failure at FastAPI startup or API Gateway registration; client ambiguity between general campus opportunities and formal placement applications.
- **Recommended Correction:** Namespace `MOD-14` endpoints under `/api/v1/events/opportunities/*` (or `/api/v1/campus-opportunities/*`) and `MOD-16` endpoints under `/api/v1/placements/opportunities/*`, `/api/v1/placements/applications/*`, and `/api/v1/placements/eligibility/*`.
- **Dependencies:** Impacts `MOD-14`, `MOD-16`, and `MOD-20` `ApiOwnership` matrix; requires owner approval.

### `AUD-FND-005` — Stale Foundation Indexes & Incomplete Traceability Matrix (`High` | Confidence: `High`)
- **Affected Modules:** Foundation (`MASTER_SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `REQUIREMENTS_TRACEABILITY.md`, `DATABASE_STRATEGY.md`, `README.md`)
- **Source Document Path:** `docs/02_REQUIREMENTS/REQUIREMENTS_TRACEABILITY.md` (`34` lines), `MASTER_SRS.md` (`137` lines), `FUNCTIONAL_REQUIREMENTS.md` (`73` lines)
- **Source Section:** Full files (zero `MOD-02`–`MOD-20` references detected)
- **Requirement IDs:** Foundation `FR-AUTH-*` only; `0` of `1,720+` module FRs indexed
- **Evidence:** Automated scan shows `MOD mentions=[]` in `MASTER_SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `NON_FUNCTIONAL_REQUIREMENTS.md`, `REQUIREMENTS_TRACEABILITY.md`, and `DATABASE_STRATEGY.md`. All remain frozen at the `v1.0.0` foundation state.
- **Technical Explanation:** While `MOD-02` through `MOD-20` were authored cleanly, the top-level master SRS, traceability matrix, and database strategy documents were never updated to register the 19 new module specifications, their schemas, or their requirement ranges.
- **Impact:** Auditors and new developers inspecting `MASTER_SRS.md` or `REQUIREMENTS_TRACEABILITY.md` cannot trace from enterprise requirements down to `MOD-02`–`MOD-20`.
- **Recommended Correction:** Update `MASTER_SRS.md`, `REQUIREMENTS_TRACEABILITY.md`, `DATABASE_STRATEGY.md`, and `README.md` in the post-audit baseline-freeze commit to index all 20 modules and link `docs/10_CROSS_MODULE_AUDIT/`.
- **Dependencies:** Should execute after `AUD-FND-001`–`AUD-FND-004` decisions are approved.

### `AUD-FND-006` — Database Logical Schema Name Drift & Missing Schema Declaration (`High` | Confidence: `High`)
- **Affected Modules:** `MOD-01`, `MOD-02`, `MOD-10`, `MOD-19`, `MOD-20`, `DATABASE_STRATEGY.md`
- **Source Document Path:** `docs/04_DATABASE/DATABASE_STRATEGY.md`, `docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md`, `MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md`, `MODULE_19_SECURITY_PRIVACY_AUDIT.md`, `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md`
- **Source Section:** `DATABASE_STRATEGY.md` Section `1`; `MOD-02` Data Model; `MOD-20` Section `31`
- **Requirement IDs:** `FR-INT-024`, `BR-INT-001`
- **Evidence:** `DATABASE_STRATEGY.md` names the identity schema `auth`, while `MOD-20` Section `31` names it `iam`. `MOD-02` does not explicitly declare a logical PostgreSQL schema name (only `application_forms` appears). `MOD-10` uses `campus`, while `MOD-20` L2268 lists `hostel`. `MOD-19` declares two schemas (`security` and `audit`).
- **Technical Explanation:** Logical schema isolation is a foundational pillar of `ADR-001` (Modular Monolith First). Inconsistent schema names across documents create migration conflicts when initializing PostgreSQL schemas and Alembic migration scripts.
- **Impact:** Schema creation scripts and cross-module boundary linters will disagree on authoritative schema names.
- **Recommended Correction:** Establish one canonical 20-module PostgreSQL schema registry inside `docs/04_DATABASE/DATABASE_STRATEGY.md` (e.g., `iam`, `admissions`, `academic`, `exam`, `finance`, `attendance`, `faculty`, `org`, `welfare`, `campus`, `library`, `helpdesk`, `notifications`, `events`, `research`, `alumni_placement`, `governance`, `analytics`, `security`/`audit`, `integration`) and align `MOD-02` and `MOD-20`.
- **Dependencies:** Linked to `AUD-FND-001` and `AUD-FND-005`.

### `AUD-FND-007` — Canonical Identifier & Primary Key Fragmentation (`High` | Confidence: `High`)
- **Affected Modules:** `MOD-02`, `MOD-03`, `MOD-04`, `MOD-05`, `MOD-06`, `MOD-07`, `MOD-12`, `MOD-16`, `MOD-17`, `MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md` through `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md`
- **Source Section:** Conceptual Data Model sections across `MOD-02`–`MOD-20`
- **Requirement IDs:** `FR-INT-026`, `FR-ADMIT-*`, `FR-ACAD-*`, `FR-ATT-*`
- **Evidence:** `MOD-02`–`MOD-05` use `UUID` (`20`–`31` mentions each) alongside `PRN` (`3`–`25` mentions). `MOD-06` uses `student_id` (`41` mentions) with `0` `UUID` mentions. `MOD-07`, `MOD-16`, and `MOD-17` have `0` explicit `UUID` primary-key type declarations. Furthermore, `MOD-02` -> `MOD-03` applicant-to-student promotion lacks a unified canonical ID handoff specification defining immutability rules between `applicant_id`, `student_id` (UUID), and institutional `PRN`.
- **Technical Explanation:** Mixing opaque surrogate UUIDs with human-readable institutional numbers (`PRN`, roll numbers) as foreign keys across modules creates severe refactoring risks if institutional PRN formats change or if an applicant re-enrolls in a second degree program.
- **Impact:** Referential integrity mismatches during database schema generation and cross-module event payload validation.
- **Recommended Correction:** Adopt a single enterprise Identifier Standard: immutable `UUIDv7`/`UUIDv4` surrogate primary keys (`student_id`, `employee_id`, `department_id`, `course_id`, `program_id`) for all foreign keys and APIs, with human-readable codes (`PRN`, `application_no`, `receipt_no`) stored strictly as indexed unique business attributes.
- **Dependencies:** Must be codified before Phase 1 SQLAlchemy/SQLModel schema authoring.

### `AUD-FND-008` — Non-Uniform Flat Top-Level API Prefixes (`High` | Confidence: `High`)
- **Affected Modules:** `MOD-11`, `MOD-12`, `MOD-13`, `MOD-15`, `MOD-16`, `API_ARCHITECTURE.md`
- **Source Document Path:** `docs/03_ARCHITECTURE/API_ARCHITECTURE.md` vs. `MODULE_11`–`MODULE_16`
- **Source Section:** Conceptual REST API sections in `MOD-11`, `MOD-12`, `MOD-13`, `MOD-15`, `MOD-16`
- **Requirement IDs:** `FR-INT-001`, `FR-INT-087`
- **Evidence:** `MOD-11` uses `/api/v1/catalogue`; `MOD-12` uses `/api/v1/helpdesk`, `/api/v1/knowledge-base`, `/api/v1/service-catalogue`; `MOD-13` uses `/api/v1/announcements`, `/api/v1/notification-channels`; `MOD-15` uses `/api/v1/collaborations`, `/api/v1/datasets`, `/api/v1/innovation`, `/api/v1/ip`; `MOD-16` uses `/api/v1/applications`, `/api/v1/eligibility`, `/api/v1/employers`.
- **Technical Explanation:** `API_ARCHITECTURE.md` specifies `/api/v1/<domain>/<resource>`. Scattering resources across flat top-level prefixes fragments gateway ownership rules, complicates RBAC path matching, and causes collision hazards (e.g., `/api/v1/applications` and `/api/v1/datasets` are generic terms applicable to multiple university modules).
- **Impact:** Complex gateway routing tables, higher risk of future endpoint collisions, and inconsistent developer experience.
- **Recommended Correction:** Standardize every module to a single canonical domain prefix (e.g., `/api/v1/library/*`, `/api/v1/helpdesk/*`, `/api/v1/notifications/*`, `/api/v1/research/*`, `/api/v1/alumni-placement/*`) in a v1.1 API contract harmonization pass.
- **Dependencies:** Closely linked to `AUD-FND-004` and `MOD-20` Section `32`.

### `AUD-FND-009` — Overlapping Module-Local Audit Logs vs. Centralized MOD-19 Audit Store (`High` | Confidence: `High`)
- **Affected Modules:** `MOD-05`, `MOD-06`, `MOD-08`, `MOD-09`, `MOD-17`, `MOD-19`, `MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_06_ATTENDANCE_MANAGEMENT.md`, `MODULE_05_FEE_FINANCIAL_MANAGEMENT.md`, `MODULE_19_SECURITY_PRIVACY_AUDIT.md` (Section `2`), `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` (`FR-INT-068`)
- **Source Section:** `MOD-19` Section `2` (`OBJ-SEC-02`) vs. `MOD-06` hash-chained audit & `MOD-05` append-only ledger
- **Requirement IDs:** `OBJ-SEC-02`, `FR-SEC-*`, `FR-INT-068`
- **Evidence:** `MOD-19` (`OBJ-SEC-02`) states: 'Centralize append-only, tamper-evident audit logging (`audit` schema) so operational modules publish through one contract instead of building competing audit stores.' However, earlier specifications (`MOD-06`, `MOD-08`–`MOD-17`) independently specify local audit/hash-chained history tables inside their own schemas.
- **Technical Explanation:** Without an explicit architectural rule separating (a) domain-specific immutable business ledgers (like `MOD-05` `ledger_entries` or `MOD-06` attendance version history) from (b) centralized security/compliance audit events (`MOD-19` `AuditEvent`), developers risk duplicating hash-chaining infrastructure in 15+ schemas.
- **Impact:** Unnecessary storage duplication, fragmented forensic queries, and inconsistent tamper-evidence implementations.
- **Recommended Correction:** Codify a two-tier audit boundary in `MOD-19` and `DATABASE_STRATEGY.md`: domain modules keep only business-required version/ledger tables; all security, access, approval, and compliance audit trails publish exclusively to `MOD-19` via `MOD-20`'s transactional outbox.
- **Dependencies:** Affects Phase 1 shared audit SDK design.

### `AUD-FND-010` — Adjacent Module Capability Overlap & Handoff Ambiguity (`High` | Confidence: `High`)
- **Affected Modules:** `MOD-05`/`MOD-09`, `MOD-07`/`MOD-08`, `MOD-12`/`MOD-13`, `MOD-14`/`MOD-15`, `MOD-18`/all modules
- **Source Document Path:** `MODULE_05`, `MODULE_07`, `MODULE_08`, `MODULE_09`, `MODULE_12`, `MODULE_13`, `MODULE_14`, `MODULE_15`, `MODULE_18`
- **Source Section:** Scope, Workflows, and Reporting sections across listed modules
- **Requirement IDs:** Cross-module handoffs (`MOD-05`<->`MOD-09`, `MOD-07`<->`MOD-08`, `MOD-12`<->`MOD-13`, `MOD-14`<->`MOD-15`, `MOD-18`)
- **Evidence:** Five adjacent pairs share closely related concepts: (1) `MOD-09` (Scholarship) tracks award disbursements while `MOD-05` (Finance) owns the authoritative financial ledger; (2) `MOD-07` (Faculty Portal) and `MOD-08` (Department Management) both reference faculty workload/course allocation; (3) `MOD-12` (Help Desk) and `MOD-13` (Notifications) both touch student alerts/announcements; (4) `MOD-14` (Events) and `MOD-15` (Research) both touch academic conferences/seminars; (5) `MOD-02`–`MOD-17` each define local analytics/reporting metrics alongside `MOD-18` (Analytics).
- **Technical Explanation:** Individual specifications include good local non-duplication notes, but no single cross-module boundary contract formally arbitrates write authority versus read-only projection across these five pairs.
- **Impact:** Risk of duplicate UI forms, conflicting source-of-truth writes (e.g., disbursement status diverging between `MOD-09` and `MOD-05`), and redundant BI queries hitting transactional tables.
- **Recommended Correction:** Adopt the Ownership Matrix in Section `5.B` of Report `01` as the binding boundary rule: `MOD-05` owns money movement, `MOD-08` owns organizational allocation, `MOD-13` owns all outbound messaging channels, `MOD-14` owns event logistics/registration, and `MOD-18` owns cross-module analytical marts (domain modules expose only operational single-entity views).
- **Dependencies:** Feeds into `MOD-20` `InternalServiceContract` registry.

### `AUD-FND-011` — API Error Envelope Standard Inconsistency (`Medium` | Confidence: `High`)
- **Affected Modules:** `MOD-02` vs. `MOD-03`–`MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md` vs. `MODULE_03`–`MODULE_20`
- **Source Section:** Conceptual REST API sections
- **Requirement IDs:** `FR-INT-007`
- **Evidence:** Forensic scan shows `0` mentions of RFC 9457, RFC 7807, or `application/problem+json` in `MOD-02`, whereas `MOD-03`–`MOD-20` contain `3`–`27` references each (with earlier modules citing RFC 7807 and later modules citing its successor RFC 9457).
- **Technical Explanation:** RFC 9457 (July 2023) obsoleted RFC 7807. Leaving `MOD-02` without an error envelope standard and mixing RFC 7807/9457 citations across modules creates minor contract drift.
- **Impact:** Frontend and partner clients may need special-case error parsers if `MOD-02` implements a bespoke JSON error shape.
- **Recommended Correction:** Mandate RFC 9457 (`application/problem+json`) uniformly across `MOD-01`–`MOD-20` in `API_ARCHITECTURE.md` and `MOD-02` v1.1.
- **Dependencies:** Enforced centrally by `MOD-20` (`FR-INT-007`).

### `AUD-FND-012` — Uneven Formal Workflow (`WF-*`) & Business Rule (`BR-*`) Numbering (`Medium` | Confidence: `High`)
- **Affected Modules:** `MOD-02`, `MOD-03`–`MOD-07`, `MOD-12`–`MOD-15`, `MOD-18`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_02` through `MODULE_18`
- **Source Section:** Workflows and Business Rules sections
- **Requirement IDs:** `WF-*`, `BR-*` catalogs
- **Evidence:** Automated extraction shows `0` formal `WF-*` IDs in `MOD-02` and `MOD-18` (which describe workflows/pipelines in prose/tables without `WF-*` IDs), and `0` formal `BR-*` IDs in `MOD-03`–`MOD-07` and `MOD-12`–`MOD-15` (whereas `MOD-02`, `MOD-08`–`MOD-11`, `MOD-16`–`MOD-20` use `BR-*` IDs).
- **Technical Explanation:** Because the 20 specifications evolved iteratively, formal ID prefixes for workflows and business rules were introduced inconsistently across modules.
- **Impact:** Automated traceability tooling cannot uniformly link `FR-*` -> `BR-*` -> `WF-*` across all 20 modules without manual mapping.
- **Recommended Correction:** Standardize optional `WF-<MOD>-NN` and `BR-<MOD>-NNN` IDs in the v1.1 documentation harmonization pass or document the prose-section mapping in `08_AUDIT_TRACEABILITY_INDEX.md`.
- **Dependencies:** None (documentation traceability improvement).

### `AUD-FND-013` — Entity Naming Convention Drift (`snake_case` vs. `PascalCase`) (`Medium` | Confidence: `High`)
- **Affected Modules:** `MOD-02`–`MOD-08` vs. `MOD-09`–`MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_02` through `MODULE_20`
- **Source Section:** Database / Conceptual Data Model sections
- **Requirement IDs:** Conceptual entities across `MOD-02`–`MOD-20`
- **Evidence:** `MOD-02`–`MOD-08` name entities using physical PostgreSQL `snake_case` table names (e.g., `ledger_entries`, `attendance_records`), whereas `MOD-09`–`MOD-20` use domain-model `PascalCase` entity names (e.g., `AuditEvent`, `GatewayRoute`, `ScholarshipApplication`).
- **Technical Explanation:** Both conventions are valid at different abstraction layers (logical conceptual model vs. physical SQL schema), but mixing them without an explicit mapping rule can confuse ORM model vs. table naming.
- **Impact:** Minor friction during SQLAlchemy/Pydantic model generation.
- **Recommended Correction:** Document a single global naming rule in `DATABASE_STRATEGY.md`: `PascalCase` for conceptual domain entities/Pydantic models, plural `snake_case` for physical PostgreSQL tables, and `snake_case` for JSON API fields.
- **Dependencies:** None.

### `AUD-FND-014` — Unreconciled Non-Functional Requirement Numeric Targets (`Medium` | Confidence: `High`)
- **Affected Modules:** `NON_FUNCTIONAL_REQUIREMENTS.md`, `BACKUP_AND_RECOVERY.md`, `MOD-02`–`MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md`, `docs/07_OPERATIONS/BACKUP_AND_RECOVERY.md`, `MOD-02`–`MOD-20` NFR sections
- **Source Section:** NFR sections across all modules
- **Requirement IDs:** `NFR-SEC-001`, `NFR-INT-01`–`12`, per-module `NFR-*`
- **Evidence:** `BACKUP_AND_RECOVERY.md` defines global `RPO <= 15 minutes` and `RTO <= 4 hours`, while individual modules specify varying latency (`p95 <= 15 ms` gateway overhead in `MOD-20`, `<= 200 ms`–`500 ms` API targets across domain modules), availability (`99.5%`–`99.95%`), and retention windows (`90 days`–`7+ years`) without a centralized NFR tier table.
- **Technical Explanation:** Every module rightly marks numeric targets as `Planned` design targets rather than measured benchmarks, but having 19 separate NFR tables without a central tiered SLO matrix risks conflicting operational commitments.
- **Impact:** Ambiguity during Phase 2/3 infrastructure sizing and alerting threshold setup.
- **Recommended Correction:** Consolidate a 3-tier institutional SLO table (`Tier 0 Critical: Auth/Exam/Finance/Gateway`, `Tier 1 Core Academic`, `Tier 2 Standard/Analytics`) in `NON_FUNCTIONAL_REQUIREMENTS.md`.
- **Dependencies:** Feeds into `MOD-20` `IntegrationAlertRule` and `MOD-13` escalation policies.

### `AUD-FND-015` — Repository Validator Blind Spots on Architectural Consistency (`Medium` | Confidence: `High`)
- **Affected Modules:** `tools/project_validator.py`, `tests/test_project_validator.py`
- **Source Document Path:** `tools/project_validator.py` (`17,880` bytes)
- **Source Section:** `validate_repository` function
- **Requirement IDs:** Quality Assurance (`docs/06_QUALITY/QUALITY_ASSURANCE.md`)
- **Evidence:** Inspection of `tools/project_validator.py` confirms it validates file presence, non-empty content, naming conventions, relative Markdown links, JSON schema syntax, forbidden secret files, and Mermaid block syntax. It did **not** flag `AUD-FND-001` (`MOD-20` misnumbering), `AUD-FND-002` (missing `MOD-01`), or `AUD-FND-004` (`/api/v1/opportunities` collision) — reporting `PASS (0 errors, 0 warnings)`.
- **Technical Explanation:** Passing a syntax/hygiene validator creates a false sense of architectural completeness unless teams recognize that semantic cross-module checks are currently manual.
- **Impact:** Future edits could re-introduce duplicate API endpoints or schema collisions undetected by CI.
- **Recommended Correction:** Keep `project_validator.py` unchanged during Phase 01 audit; in Phase 02, add optional `--architecture-checks` rules for duplicate `/api/v1/*` method+path pairs, duplicate schema names, and `MOD-01`–`MOD-20` registry parity.
- **Dependencies:** Requires owner approval before modifying `tools/project_validator.py`.

### `AUD-FND-016` — Cross-Module Structural & FR Prefix Variance (`Low` | Confidence: `High`)
- **Affected Modules:** `MOD-02`–`MOD-20`
- **Source Document Path:** `docs/02_REQUIREMENTS/MODULE_02` through `MODULE_20`
- **Source Section:** Document headings and FR ID prefixes
- **Requirement IDs:** `FR-ADMIT-*` through `FR-INT-*` (incl. dual prefixes `FR-ADMIN-*`/`FR-RESO-*` in `MOD-17`)
- **Evidence:** Section counts range from `12` (`MOD-07`) to `45` (`MOD-10`, `MOD-20`), and `MOD-17` uses multiple FR prefixes (`FR-ADMIN-*`, `FR-RESO-*`, etc.) while other modules use a single prefix.
- **Technical Explanation:** Natural iterative refinement across 20 modules produced progressively richer templates in later modules (`MOD-09`–`MOD-20`). This is non-blocking but slightly complicates regex-based tooling.
- **Impact:** Minor parsing complexity for automated requirement extractors.
- **Recommended Correction:** Document the canonical FR prefix map per module in `08_AUDIT_TRACEABILITY_INDEX.md` (no rewrite of existing valid FR IDs required).
- **Dependencies:** None.

### `AUD-FND-017` — Top-Level Documentation Index & Release README Lag (`Low` | Confidence: `High`)
- **Affected Modules:** `README.md`, `CHANGELOG.md`, `releases/README.md`
- **Source Document Path:** `README.md`, `CHANGELOG.md`, `releases/README.md`
- **Source Section:** Documentation index tables
- **Requirement IDs:** N/A (Documentation hygiene)
- **Evidence:** `README.md` and `CHANGELOG.md` have not yet been updated to list `MOD-03`–`MOD-20` or the Phase 01 Cross-Module Audit folder (`docs/10_CROSS_MODULE_AUDIT/`).
- **Technical Explanation:** Existing files were intentionally untouched during individual module commits to obey strict single-file commit safety.
- **Impact:** GitHub visitors landing on `README.md` do not immediately see links to all 20 completed module specifications.
- **Recommended Correction:** Update `README.md` and `CHANGELOG.md` in a dedicated release-tagging commit (e.g., `v2.0.0-requirements-baseline`) after approved v1.1 harmonizations.
- **Dependencies:** Wait for owner sign-off on Phase 01 audit.

### `AUD-FND-018` — Strong Architectural Discipline & Modular Monolith Readiness (`Observation` | Confidence: `High`)
- **Affected Modules:** All Modules (`MOD-01`–`MOD-20`)
- **Source Document Path:** `docs/03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md` (`ADR-001`, `ADR-002`, `ADR-003`) & `MOD-02`–`MOD-20`
- **Source Section:** Architecture & Prototype Honesty Notices across all modules
- **Requirement IDs:** `ADR-001`, `ADR-002`, `ADR-003`
- **Evidence:** All 19 existing module specifications consistently adhere to Modular Monolith First (`ADR-001`), Python/FastAPI (`ADR-002`), PostgreSQL/SQLite Termux parity (`ADR-003`), strict synthetic-data-only prototyping, zero live MSU probing, deferred visual UI/UX, and Separation of Duties (SoD) controls.
- **Technical Explanation:** Despite the 4 Critical harmonization issues identified in this audit (`AUD-FND-001`–`004`), the underlying domain modeling across the 19 written modules (~1,720+ functional requirements, ~600+ conceptual entities, ~750+ conceptual APIs, 94 Mermaid diagrams) is exceptionally thorough and non-bloated.
- **Impact:** Resolving the prioritized v1.1 correction plan will yield a genuinely coherent, implementable university ERP blueprint without needing premature microservices.
- **Recommended Correction:** Execute the prioritized 4-step Correction Plan in `07_RECOMMENDED_CORRECTION_PLAN.md` before freezing the requirements baseline.
- **Dependencies:** Owner approval of `07_RECOMMENDED_CORRECTION_PLAN.md`.

### `AUD-FND-019` — Termux Prototype Execution & CI Governance Opportunity (`Observation` | Confidence: `High`)
- **Affected Modules:** `tools/project_validator.py`, `MOD-20`, `docs/08_ROADMAP/DEVELOPMENT_ROADMAP.md`
- **Source Document Path:** `tools/project_validator.py`, `docs/02_REQUIREMENTS/MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` (`FR-INT-100`)
- **Source Section:** `FR-INT-100` & `DEVELOPMENT_ROADMAP.md`
- **Requirement IDs:** `FR-INT-100`, `NFR-INT-12`
- **Evidence:** The developer's primary environment is Android + Termux + Python + Git. Both `project_validator.py` and `MOD-20` (`FR-INT-100`) explicitly support lightweight zero-Docker local verification.
- **Technical Explanation:** Maintaining a single-command offline validation suite (`project_validator.py` + `unittest` + future SQLite contract tests) is a major strategic advantage for solo/small-team velocity.
- **Impact:** Enables rapid, deterministic Phase 1 prototype development directly on Termux without cloud infrastructure bottlenecks.
- **Recommended Correction:** Preserve single-node SQLite + in-process outbox parity across all Phase 1 prototype code.
- **Dependencies:** None.


## 7. Architectural Conclusions & Unresolved Questions

MSU DI has achieved an impressive specification milestone across `MOD-02`–`MOD-20`, but **must not freeze the requirements baseline or begin Phase 1 backend coding** until the **4 Critical findings (`AUD-FND-001`–`AUD-FND-004`)** are resolved with explicit Project Owner approval.

### Unresolved Questions Requiring Project Owner Decision
1. **Q-AUD-01 (`AUD-FND-002`):** Should `MOD-01` be formalized as a standalone `docs/02_REQUIREMENTS/MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` specification before Phase 1 coding?
2. **Q-AUD-02 (`AUD-FND-003`):** Should the isolated `ai_rag_service` (AI University Assistant) be formally designated `SUB-AI-01` or `MOD-21` with its own specification?
3. **Q-AUD-03 (`AUD-FND-004`):** Approve namespace separation `/api/v1/events/opportunities/*` (`MOD-14`) vs. `/api/v1/placements/opportunities/*` (`MOD-16`)?
4. **Q-AUD-04 (`AUD-FND-001`):** Approve immediate v1.1 correction of `MOD-20` Sections `17`, `24`, `28`, and `30`–`33` to match actual `MOD-04`–`MOD-12` module identities?
