# MSU DI — Module 03: Academic Management System (`MOD-03`)

> **Independence & Research Notice:** This specification is part of **MSU DI (MSU Digital Infrastructure)** (`Development ID: MSU-DI-DEV-003`), an independent academic research, planning, and prototype engineering initiative led by Divyesh Bambhaniya. It is **not** an officially commissioned, authorized, or endorsed software system of The Maharaja Sayajirao University of Baroda (MSUB). This specification does not claim institutional approval, internal system access, or private student/faculty record access. All institutional facts are grounded strictly in publicly accessible official sources (`E1`–`E3`) verified on `2027-01-01`; all architectures, schemas, APIs, workflows, and NFR targets are conceptual prototype designs (`E4`). No UI mockups, visual themes, color palettes, or frontend layouts are specified herein.

---

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Development ID** | `MSU-DI-DEV-003` |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Module ID** | `MOD-03` |
| **Module Name** | Academic Management System |
| **Document Path** | `docs/02_REQUIREMENTS/MODULE_03_ACADEMIC_MANAGEMENT.md` |
| **Version** | `1.0.0` |
| **Date** | `2027-01-01` (01 January 2027) |
| **Research & Development Owner** | Divyesh Bambhaniya |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`) |
| **Status** | Independent Research, Planning & Prototype Development |
| **Design Boundary** | Requirements, Architecture, Data, API, Integration & Security Specification Only (Zero UI/Visual Design) |

---

## 2. Pre-Development Repository Inspection Findings

Prior to authoring `MOD-03`, the existing MSU DI repository (`v1.0.0` Foundation, `WP-001` Research Register, and `MOD-02` Admission Management) was directly inspected on `2027-01-01`. All 9 mandated reference groups were available and verified:

| # | Inspected Document | Availability | Key Constraints & Standards Inherited by `MOD-03` |
| :-: | :--- | :---: | :--- |
| 1 | [Project Charter](../01_PROJECT_FOUNDATION/PROJECT_CHARTER.md) | Verified | Independent prototype; Modular Monolith (`Python/FastAPI` + `PostgreSQL`); Android Termux + Python + Git portability; zero live university data. |
| 2 | [Master SRS](MASTER_SRS.md) | Verified | Adapted from ISO/IEC/IEEE 29148; 16-domain ecosystem; explicit status labels (`Implemented`, `Planned`, `Requires Institutional Authorization`); DPDP Act 2023 alignment. |
| 3 | [System Architecture](../03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md), [API Architecture](../03_ARCHITECTURE/API_ARCHITECTURE.md), [ADRs](../03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md) | Verified | `ADR-001` Modular Monolith with typed internal interfaces & transactional outbox; `ADR-002` Python 3.11+ / FastAPI / Pydantic; `ADR-003` PostgreSQL 15+ + SQLite prototype parity; `ADR-004` UI deferred; `ADR-006` synthetic data only; `/api/v1/<domain>/<resource>` plural kebab-case URI standard; RFC 9457 Problem Details errors; `Idempotency-Key` on state-mutating `POST`s. |
| 4 | [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md) & [Data Classification](../04_DATABASE/DATA_CLASSIFICATION.md) | Verified | Dedicated PostgreSQL logical schema `academic` (single-writer rule); strict 3NF; UUIDv7/UUIDv4 surrogate PKs; `ON DELETE RESTRICT`; no physical deletion of core academic records (`effective_from`/`effective_to` or append-only revisions); Alembic migrations; 4-tier classification (`Tier 1 Public` to `Tier 4 Restricted`). |
| 5 | [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md) & [Access Control Policy](../05_SECURITY/ACCESS_CONTROL_POLICY.md) | Verified | Default-deny RBAC + organizational ABAC (Department/Faculty scoping); Argon2id + OIDC adapter readiness; mandatory MFA (TOTP/WebAuthn) for privileged roles; programmatic Separation of Duties (SoD); TLS 1.3 + AES-256-GCM; tamper-evident append-only audit trails. |
| 6 | [Testing Strategy](../06_QUALITY/TESTING_STRATEGY.md) | Verified | 5-layer test pyramid (`project_validator.py`, `unittest`/`pytest`, FastAPI `TestClient` + PostgreSQL CI, negative security/SoD tests, synthetic performance/DR tests); evidence-based verification (never claim unexecuted tests passed). |
| 7 | [Development Roadmap](../08_ROADMAP/DEVELOPMENT_ROADMAP.md) | Verified | 13-phase roadmap: `MOD-03` aligns with Phase 05 (Database) and Phase 06 (Core Backend — Academic, Student, Faculty modules), gated on Phase 04 (Auth/RBAC/Audit). |
| 8 | [Module 02 — Admission Management](MODULE_02_ADMISSION_MANAGEMENT.md) | Verified | `MOD-02` owns pre-admission lifecycle and emits an idempotent handover event after 3-gate verification (Merit/Allotment + Verified Docs + Confirmed Fee) to `MOD-01` (Student Digital Identity / PRN). `MOD-03` consumes confirmed enrollment handovers without duplicating admission records or PRN issuance. |
| 9 | [University Ecosystem Research Register](../09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md) | Verified | Confirms 14 Faculties, 9+ Institutes, 3 Constituent Colleges, 2 Schools; multi-platform MSUB landscape (`MSU-IS`, MKCL `msub.digitaluniversity.ac`, `GCAS`, `Moodle`, `Samarth` link); LAN-only `MEP`; NEP-2020 circulars and `ABC ID` guidance. |

### 2.1 Overlapping Responsibility Resolution

To prevent architectural drift across MSU DI modules:
- **Master Organizational Structure (`Faculties`, `Departments`):** Owned by `MOD-08` (Department Management); `MOD-03` references canonical `faculty_id` and `department_id`.
- **Master Student Identity & PRN Issuance:** Owned by `MOD-01` (Foundation & Core Infrastructure / Student Identity); `MOD-03` binds academic profiles to `student_identity_ref` and `prn` without issuing PRNs.
- **Admissions, Merit & Seat Allocation:** Owned by `MOD-02` (Admission Management); `MOD-03` begins strictly upon confirmed admission handover.
- **Daily Attendance Marking Engine:** Owned by `MOD-06` (Attendance Management); `MOD-03` consumes read-only attendance eligibility snapshots.
- **Exam Scheduling, Question Papers, Hall Tickets & Raw Evaluation:** Owned by `MOD-04` (Examination Management); `MOD-03` owns course assessment blueprints and consumes finalized/published results to compute progression, SGPA/CGPA, and backlogs.

---

## 3. Module Objective & Functional Scope (Domains A–L)

`MOD-03` establishes the authoritative post-admission **Academic Management** domain for MSU DI, connecting programmes, curricula, courses, academic years, semesters, student academic registrations, attendance eligibility snapshots, assessment blueprints, progression evaluations, academic governance approvals, and privacy-preserving analytics.

### Domain A — Programme Management
Manages university-wide academic programmes across **Undergraduate (UG)**, **Postgraduate (PG)**, **Diploma / PG Diploma**, **Certificate**, **Professional**, and **Doctoral (Ph.D.)** levels. Captures programme code, degree title, duration (min/max semesters), credit requirements, NEP/CBCS framework type, faculty and department ownership (`MOD-08`), validity window (`effective_from`/`effective_to`), and lifecycle status (`DRAFT`, `UNDER_APPROVAL`, `ACTIVE`, `SUNSET`, `ARCHIVED`).

### Domain B — Academic Year & Semester Management
Configures institutional **Academic Years** (e.g., `2026-27`) and **Semesters / Terms** (Odd/Even/Summer/Annual where applicable), linked to faculty-specific or university-wide **Academic Calendar Events** (registration open/close, add/drop window, instruction start/end, internal assessment window, exam window). Enforces strict semester lifecycle states (`PLANNED` → `REGISTRATION_OPEN` → `ACTIVE` → `CLOSING` → `CLOSED` → `ARCHIVED`) and preserves immutable session history.

### Domain C — Curriculum & Course Management
Maintains the centralized **Course Catalogue** with unique course codes, titles, course categories (`CORE`, `DISCIPLINE_ELECTIVE`, `GENERIC_ELECTIVE`, `ABILITY_ENHANCEMENT`, `SKILL_ENHANCEMENT`, `VALUE_ADDED`, `PROJECT_DISSERTATION`, `RESEARCH_COURSEWORK`), L-T-P (Lecture-Tutorial-Practical) credit configurations, directed prerequisite/co-requisite graphs (cycle-checked DAG), course-to-programme mappings, versioned **Curricula** (`curriculum_versions`), versioned **Syllabus Revisions** (`syllabus_revisions` with SHA-256 digests), and multi-tier curriculum approval workflows.

### Domain D — NEP 2020 / CBCS / ABC Considerations

| Category | Evidence | Specific Fact / Capability / Assumption |
| :--- | :---: | :--- |
| **Officially Verified MSU Implementation** | `E1` | Public MSUB programme pages confirm active **NEP-2020** 4-year Honours UG programmes featuring **Multiple Entry / Exit** pathways (e.g., `B.Sc. (F.C.Sc.) (Honours)` citing 1-Year/2-Sem Certificate and 2-Year/4-Sem Diploma exits — `SRC-ACAD-002`) alongside **CBCS** and **NEP** Postgraduate programmes (e.g., `M.Com (CBCS)` / `M.Com (NEP)` — `SRC-ACAD-003`, `SRC-ACAD-004`). MSUB Examination Section publishes NEP-2020 upward-movement circulars (`RMSU12(A)` dated `20-04-2024`) and `Academic Bank of Credit (Steps for ABC ID)` guidance (`SRC-ACAD-005`). |
| **National Regulatory Framework** | `E1` | Ministry of Education / UGC **National Credit Framework (NCrF)** and **ABC / APAAR** (`abc.gov.in`, PIB release `2026-07-04` — `SRC-ACAD-006`, `SRC-ACAD-007`) establish Multiple Entry Multiple Exit (Certificate 1 yr, Diploma 2 yrs, Degree 3/4 yrs), a 7-year credit shelf-life for redemption/transfer, and mandatory HEI credit uploads to NAD-ABC. |
| **Proposed System Capability (`MOD-03`)** | `E4` | `MOD-03` models framework-agnostic `curriculum_versions` supporting simultaneous CBCS and NEP-2020 cohorts, configurable exit-award credit thresholds (Certificate/Diploma/Degree/Honours), optional `abc_apaar_id` linkage, and structured credit-transfer/export payloads for future NAD-ABC reporting. |
| **Unverified Institutional Assumptions** | `E3` / `E4` | Exact MSUB faculty-wise NEP credit distribution matrices, exact minimum credits for lateral exit/re-entry, exact CGPA-to-percentage conversion formulas, and internal ABC upload pipelines are **not publicly standardized** and are strictly externalized in configurable rule tables (`ORQ-ACAD-001`–`ORQ-ACAD-004`). |

### Domain E — Student Academic Registration
Orchestrates post-admission **Programme Enrollment** (triggered by `MOD-02`/`MOD-01` handover), **Semester Registration** (subject to progression standing and optional `MOD-05` fee-clearance flag), **Course Selection** (core auto-binding + elective selection within credit min/max caps), automated **Prerequisite & Clash Validation**, time-bound **Add/Drop Registration Modification**, and **Academic Coordinator / HOD Approval**.

### Domain F — Attendance Integration
Defines read-only academic attendance consumption from `MOD-06` (Attendance Management). `MOD-03` links each student's `course_registration_id` to an `attendance_eligibility_snapshots` record containing summary percentage, total sessions held/attended, condonation flag, and exam-eligibility status (`ELIGIBLE`, `CONDONED`, `DETAINED`). `MOD-03` **never** duplicates daily attendance marking, biometric/QR capture, or faculty roll-call engines.

### Domain G — Assessment & Examination Integration
Establishes strict separation of ownership with `MOD-04` (Examination Management):
- **`MOD-03` Owns:** Course assessment blueprints (`course_assessment_blueprints`: configurable internal vs. end-semester weightage structure, minimum passing rule references, component types), internal continuous-assessment configuration visibility, and academic eligibility feeds (registration + attendance eligibility).
- **`MOD-04` Owns:** Exam schedules, seating, hall tickets, question papers, invigilation, raw marks entry, moderation, and official result publication.
- **Integration:** Upon official result publication in `MOD-04`, signed result payloads sync into `MOD-03`'s `academic_result_records` to drive SGPA/CGPA computation, backlog updates, and progression evaluation.

### Domain H — Academic Performance & Progression
Tracks earned vs. attempted credits, grade points, **SGPA**, **CGPA**, **Academic Standing** (`GOOD_STANDING`, `PROBATION`, `PROMOTED_WITH_ATKT_BACKLOG`, `DETAINED`, `GRADUATED`, `EXITED_WITH_AWARD`), and configurable progression rules. Standard weighted credit-point formulas (strictly configurable via `grading_rule_sets` and `progression_rule_sets`; **no MSUB-specific letter-grade table is fabricated**):

$$\text{SGPA}_{s} = \frac{\sum_{i=1}^{n} (C_i \times GP_i)}{\sum_{i=1}^{n} C_i}$$

$$\text{CGPA} = \frac{\sum_{s=1}^{m} \sum_{i=1}^{n_s} (C_{s,i} \times GP_{s,i})}{\sum_{s=1}^{m} \sum_{i=1}^{n_s} C_{s,i}}$$

Where $C_i$ is the credit weight of course $i$ and $GP_i$ is the grade point mapped by the active, administrator-configured `grading_rule_sets` for that programme's cohort (with configurable repeat-course replacement vs. best-attempt policy).

### Domain I — Backlog & Academic History
Tracks uncleared/failed courses (`student_backlogs`), maximum attempt limits (configurable), re-registration for repeat/re-exam offerings, semester-by-semester historical snapshots, credit-transfer records, and a chronological **Student Academic Timeline** without ever overwriting historical semester records.

### Domain J — Academic Governance
Implements multi-level approval workflows (`academic_approval_requests`) for Programme Creation, Course Creation, Curriculum Versioning, Syllabus Revisions, and Progression Exceptions across Department (`HOD`), Faculty (`Dean`), and University (`Registrar`) authorities, with mandatory four-eyes Separation of Duties and immutable `academic_audit_logs`.

### Domain K — Academic Reports & Analytics
Generates scoped operational reports (programme enrollment, course registration counts, semester progression, credit completion, backlog summaries, department performance) and emits strictly **anonymized/aggregated** feeds to `MOD-18` (University Analytics) with zero raw student PII.

### Domain L — Notification Integration
Dispatches event-driven bilingual (English/Gujarati) alerts via `MOD-13` (Notification Management) for semester registration windows, registration approvals, add/drop deadlines, academic calendar updates, curriculum changes, backlog/probation advisories, and semester closure notices.

---

## 4. User Roles, RBAC, ABAC & Separation of Duties

`MOD-03` enforces **12 distinct roles** using default-deny RBAC paired with Department/Faculty ABAC scoping and mandatory MFA (TOTP/WebAuthn) for roles `RL-A04` through `RL-A12`.

### 4.1 Role Definitions

| Role ID | Role Name | System Code | Organizational Scope | Primary Responsibilities |
| :-: | :--- | :--- | :--- | :--- |
| `RL-A01` | **Student** | `ROLE_STUDENT` | Own academic records only | View active curriculum/calendar, submit semester & course registrations, request add/drop modifications, view own attendance eligibility, grades, SGPA/CGPA, backlogs, and timeline. |
| `RL-A02` | **Faculty Member** | `ROLE_FACULTY_MEMBER` | Assigned Department | Propose new courses and syllabus drafts, view department curricula and advisee academic progress (when assigned as mentor). |
| `RL-A03` | **Course Instructor** | `ROLE_COURSE_INSTRUCTOR` | Assigned Course Offerings | View enrolled roster for assigned course offerings, propose assessment blueprints, view attendance eligibility snapshots from `MOD-06`, submit internal assessment eligibility flags. |
| `RL-A04` | **Academic Coordinator** | `ROLE_ACADEMIC_COORDINATOR` | Assigned Department / Unit | Manage semester registration queues, verify course prerequisites and credit limits, process add/drop requests, coordinate academic calendar milestones. |
| `RL-A05` | **Programme Coordinator** | `ROLE_PROGRAMME_COORDINATOR` | Assigned Programme(s) | Author/revise programme structures and curriculum versions, map courses to semesters, review cohort progression and credit completion summaries. |
| `RL-A06` | **Department Administrator** | `ROLE_DEPT_ADMIN` | Assigned Department | Maintain operational course offering schedules, instructor assignments, room/section metadata (non-approval), and generate departmental enrollment reports. |
| `RL-A07` | **Head of Department (HOD)** | `ROLE_HOD` | Assigned Department | First-level academic governance approver for courses, syllabi, curriculum drafts, registration overrides, and departmental semester closure readiness. |
| `RL-A08` | **Faculty Administrator** | `ROLE_FACULTY_ADMIN` | Assigned Faculty | Manage faculty-wide academic calendars, consolidate departmental offerings, monitor cross-department registration compliance and faculty reports. |
| `RL-A09` | **Dean / Authorized Academic Authority** | `ROLE_DEAN_AUTHORITY` | Assigned Faculty | Second-level academic governance approver for programmes, curricula, progression rule exceptions, and faculty-level semester closure sign-off. |
| `RL-A10` | **Registrar / Authorized Administrative Authority** | `ROLE_REGISTRAR_AUTHORITY` | University-Wide | Final university-level approval for new programmes, academic year activation, university academic calendar publication, grading/progression rule sets, and statutory closures. |
| `RL-A11` | **System Administrator** | `ROLE_SYS_ADMIN` | Infrastructure / Technical | Manage role bindings, integration health, backups, and technical configuration—**strictly prohibited** from creating/modifying grades, approvals, or student registrations. |
| `RL-A12` | **Internal Auditor** | `ROLE_INTERNAL_AUDITOR` | University-Wide Read-Only | Inspect immutable `academic_audit_logs`, approval trails, grading rule versions, progression calculations, and compliance reports; zero mutation permissions. |

### 4.2 RBAC Permissions Matrix

*Legend: `C` = Create, `R` = Read, `U` = Update, `A` = Approve/Publish, `S` = Scoped (Own/Course/Dept/Faculty), `—` = No Access.*

| Domain Resource | `A01` Student | `A02` Faculty | `A03` Instr | `A04` Acad Coord | `A05` Prog Coord | `A06` Dept Admin | `A07` HOD | `A08` Fac Admin | `A09` Dean | `A10` Registrar | `A11` Sys Admin | `A12` Auditor |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Programmes & Structures | `R` | `R` | `R` | `R (S)` | `C/R/U (S)` | `R (S)` | `R/A (S)` | `R (S)` | `R/A (S)` | `R/A` | `—` | `R` |
| Academic Years & Semesters | `R` | `R` | `R` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `C/R/U (S)` | `R/A (S)` | `C/R/U/A` | `—` | `R` |
| Courses & Syllabi | `R (Pub)` | `C/R/U (S)` | `R (S)` | `R (S)` | `C/R/U (S)` | `R (S)` | `R/A (S)` | `R (S)` | `R/A (S)` | `R/A` | `—` | `R` |
| Curriculum Versions | `R (Pub)` | `R (S)` | `R (S)` | `R (S)` | `C/R/U (S)` | `R (S)` | `R/A (S)` | `R (S)` | `R/A (S)` | `R/A` | `—` | `R` |
| Offerings & Assessment Blueprints | `R (Pub)` | `R (S)` | `C/R/U (S)` | `R (S)` | `R (S)` | `C/R/U (S)` | `R/A (S)` | `R (S)` | `R (S)` | `R` | `—` | `R` |
| Student Academic Registration | `C/R/U (S)` | `—` | `R (Roster)` | `R/U/A (S)` | `R (S)` | `R (S)` | `R/A (S)` | `R (S)` | `R (S)` | `R` | `—` | `R` |
| Attendance Eligibility Snapshots | `R (S)` | `—` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R` | `—` | `R` |
| Grading / Progression Rules | `R (Pub)` | `R` | `R` | `R` | `R` | `R` | `R` | `R` | `C/R/A (S)` | `C/R/U/A` | `—` | `R` |
| Performance, SGPA/CGPA, Backlogs | `R (S)` | `R (Adv)` | `R (Course)` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R/A (S)` | `R/A` | `—` | `R` |
| Academic Audit Logs | `—` | `—` | `—` | `—` | `—` | `—` | `R (S)` | `—` | `R (S)` | `R` | `R (Tech)` | `R (Full)` |
| Role & System Configuration | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `R` | `C/R/U` | `R` |

### 4.3 Mandatory Separation of Duties (SoD) Rules

1. **Author vs. Approver (`Four-Eyes Principle`):** A `Faculty Member` or `Programme Coordinator` who drafts a programme, course, or curriculum version cannot execute its `HOD`, `Dean`, or `Registrar` approval step.
2. **Registration Submission vs. Override Approval:** A `Student` cannot approve their own prerequisite waiver or late add/drop; an `Academic Coordinator` requesting an exceptional override requires `HOD` or `Dean` sign-off.
3. **Result Entry vs. Academic Progression:** `MOD-03` actors cannot directly alter published examination marks synced from `MOD-04`; any grade correction must originate via signed revision event from `MOD-04`.
4. **Infrastructure vs. Academic Governance:** `System Administrator` (`RL-A11`) holds zero mutation privileges over curricula, registrations, grades, or progression decisions.
5. **Audit Independence:** `Internal Auditor` (`RL-A12`) is strictly read-only and cannot hold any operational or approval role simultaneously.

---

## 5. Functional Requirements (`FR-ACAD-001` – `FR-ACAD-064`)

`MOD-03` defines **64 testable functional requirements** organized across Domains A–L. Every requirement specifies all 11 mandated attributes.

### Domain A — Programme Management (`FR-ACAD-001` – `FR-ACAD-006`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-001`** Create Academic Programme | Create a draft programme (UG/PG/Diploma/Cert/Prof/Ph.D.) mapped to canonical Faculty and Department IDs from `MOD-08`, capturing duration, min/max semesters, total credit target, and framework type (`NEP_2020`, `CBCS`, `DOCTORAL`, `OTHER`). | `RL-A05` | Active Faculty & Dept exist in `MOD-08`. | Unique `programme_code`; `max_semesters >= min_semesters > 0`. Err: `409` duplicate code; `422` invalid dept/faculty mapping. | Draft programme persisted in `academic.programmes` with status `DRAFT` and audit log entry. | **Must** (`MOD-08`) |
| **`FR-ACAD-002`** Configure Programme Structure & Exit Awards | Define semester-wise credit bands and optional NEP-2020 Multiple Entry/Exit award milestones (e.g., Certificate/Diploma/Degree/Honours credit thresholds) per programme version without hardcoding institutional numbers. | `RL-A05` | Programme in `DRAFT` or `REVISION`. | Sum of semester min credits `<= total_credits`; exit thresholds strictly monotonic. Err: `422` inconsistent credit bounds. | Programme structure rows stored in `programme_structures` and validated against schema. | **Must** (`FR-ACAD-001`) |
| **`FR-ACAD-003`** Multi-Level Programme Approval | Route draft programmes through sequential `HOD` → `Dean` → `Registrar` governance approval before activating for admission (`MOD-02`) or enrollment. | `RL-A07`, `RL-A09`, `RL-A10` | Programme in `DRAFT` with valid structure. | SoD: approver `!=` creator; mandatory remarks on rejection. Err: `403` SoD violation; `409` invalid transition. | Programme transitions to `ACTIVE` only after all required sign-offs; published to catalog. | **Must** (`FR-ACAD-001`, `FR-ACAD-002`) |
| **`FR-ACAD-004`** Programme Validity & Sunset Lifecycle | Manage programme `effective_from`/`effective_to` dates and transition discontinued programmes to `SUNSET` (no new intakes; existing cohorts continue) and later `ARCHIVED`. | `RL-A09`, `RL-A10` | Programme is `ACTIVE`. | Cannot archive if active enrollments exist (`409 ACTIVE_ENROLLMENTS_EXIST`); `effective_to > effective_from`. | `SUNSET` blocks new `MOD-02` cycles while preserving ongoing student progression. | **Must** (`FR-ACAD-003`, `MOD-02`) |
| **`FR-ACAD-005`** Doctoral Programme Configuration | Support Ph.D. programme parameters including mandatory coursework credit requirement, research stage milestones, and extended max-duration bounds. | `RL-A05`, `RL-A09` | Programme level is `DOCTORAL`. | Coursework credits `>= 0`; max duration validated. Err: `422` missing doctoral stage config. | Doctoral programme supports coursework registration and milestone tracking without breaking UG/PG semester logic. | **Should** (`FR-ACAD-001`) |
| **`FR-ACAD-006`** Public Programme Catalogue Query | Expose active programmes, credit structures, and faculty/department mappings for read-only discovery by students, public visitors, and `MOD-02`. | Public, All Roles, `MOD-02` | At least one `ACTIVE` programme exists. | Only `ACTIVE` (Tier 1) records returned publicly; `DRAFT` hidden (`403`/`404`). | Paginated API returns accurate programme catalog filtered by level, faculty, or framework. | **Must** (`FR-ACAD-003`) |

### Domain B — Academic Year & Semester Management (`FR-ACAD-007` – `FR-ACAD-012`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-007`** Configure & Activate Academic Year | Create an `academic_years` record (e.g., `2026-27`) with start/end dates and activate it via `Registrar` sign-off. | `RL-A10` | Authenticated Registrar with MFA. | `end_date > start_date`; unique `year_code`; no overlapping `ACTIVE` year unless transition window configured. Err: `409` overlap. | Academic year moves `PLANNED` → `ACTIVE`; audit logged; becomes default session context. | **Must** (`MOD-19`) |
| **`FR-ACAD-008`** Create Semester / Term Configuration | Create semesters (`ODD`, `EVEN`, `SUMMER`, `ANNUAL`) linked to an academic year and optional faculty scope, defining registration, add/drop, teaching, and exam windows. | `RL-A08`, `RL-A10` | Parent academic year exists. | All milestone dates fall within parent academic year; `add_drop_end >= reg_start`. Err: `422` date inversion. | Semester persisted in `PLANNED` state with valid date constraints. | **Must** (`FR-ACAD-007`) |
| **`FR-ACAD-009`** Academic Calendar Event Management | Publish and update dated academic calendar events (holidays, instruction start, registration deadlines, internal assessment windows) per university or faculty scope. | `RL-A08`, `RL-A10` | Target academic year/semester exists. | Valid UTC date range; reason required for date revisions. Err: `422` invalid dates; `403` out-of-scope faculty. | Calendar updates persisted with revision history and trigger `MOD-13` notification event. | **Must** (`FR-ACAD-008`, `MOD-13`) |
| **`FR-ACAD-010`** Semester Activation & Registration Open | Transition a semester from `PLANNED` → `REGISTRATION_OPEN` → `ACTIVE` once prerequisites (approved curricula and course offerings) are verified. | `RL-A09`, `RL-A10` | Semester in `PLANNED`; offerings ready. | Block activation if zero active course offerings exist for scope (`409 NO_OFFERINGS`). | Status transitions atomically; enables student semester/course registration endpoints. | **Must** (`FR-ACAD-008`, `FR-ACAD-019`) |
| **`FR-ACAD-011`** Controlled Semester Closure | Transition a semester from `ACTIVE` → `CLOSING` → `CLOSED` only after `MOD-04` results are reconciled, progression evaluations complete, and `Dean`/`Registrar` sign off. | `RL-A07`, `RL-A09`, `RL-A10` | Semester is `ACTIVE`. | Block closure if pending unapproved registrations or unresolved result syncs exist (`409 PENDING_CLOSING_ITEMS`). | Closed semester becomes read-only; all transactional mutations rejected with `409 SEMESTER_CLOSED`. | **Must** (`FR-ACAD-047`, `MOD-04`) |
| **`FR-ACAD-012`** Academic Session History Preservation | Preserve immutable read-only archives of closed academic years, semesters, and calendars for longitudinal transcripts and audit inspection. | `RL-A10`, `RL-A12` | Semester/Year is `CLOSED`. | Physical `DELETE` and post-closure `UPDATE` blocked at DB and API layers (`403`/`409`). | Historical queries reproduce exact semester calendars and structures years after closure. | **Must** (`FR-ACAD-011`) |

### Domain C — Curriculum & Course Management (`FR-ACAD-013` – `FR-ACAD-020`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-013`** Create & Maintain Course Catalogue | Create canonical courses in `courses` with unique `course_code`, title, owning department, course type (Core/Elective/AEC/SEC/VAC/Project/Research), and L-T-P credit breakdown. | `RL-A02`, `RL-A05` | Owning department active in `MOD-08`. | Unique `course_code`; `credits >= 0`; `L,T,P >= 0`. Err: `409` duplicate code; `422` negative credits. | Course created in `DRAFT` state with audit record. | **Must** (`MOD-08`) |
| **`FR-ACAD-014`** Configure Course Prerequisites & Co-Requisites | Define directed prerequisite/co-requisite rules between courses (`course_prerequisites`), including minimum grade/pass condition (configurable). | `RL-A02`, `RL-A05` | Both source and prerequisite courses exist. | **DAG Acyclicity Check:** Reject self-reference or circular prerequisite loops (`422 CYCLIC_PREREQUISITE`). | Directed graph stored cleanly; cycle attempts reliably rejected. | **Must** (`FR-ACAD-013`) |
| **`FR-ACAD-015`** Create Versioned Curriculum | Create a versioned `curriculum_versions` container for a programme (e.g., `v2026-NEP`, `v2023-CBCS`) so legacy cohorts and new cohorts coexist without conflict. | `RL-A05` | Active or draft programme exists. | Unique `(programme_id, version_code)`. Err: `409` duplicate version. | Multiple curriculum versions coexist cleanly per programme. | **Must** (`FR-ACAD-001`) |
| **`FR-ACAD-016`** Map Courses to Curriculum & Semester | Map approved courses to specific semesters within a curriculum version (`curriculum_course_mappings`), marking mandatory vs. elective basket and credit weight. | `RL-A05` | Curriculum version in `DRAFT`; course exists. | Prevent duplicate `(curriculum_version_id, course_id)` mapping (`409`). | Mapping defines exact course options available during semester registration. | **Must** (`FR-ACAD-013`, `FR-ACAD-015`) |
| **`FR-ACAD-017`** Syllabus Revision & Integrity Hashing | Store versioned syllabus records (`syllabus_revisions`) with effective date, change summary, and `SHA-256` digest of structured syllabus document/payload. | `RL-A02`, `RL-A05` | Course exists. | Revision number strictly increments; prior approved revisions immutable (`409`). | Every syllabus change is versioned, hash-verified, and traceable to an approver. | **Must** (`FR-ACAD-013`) |
| **`FR-ACAD-018`** Multi-Tier Curriculum & Course Approval | Route new courses, syllabus revisions, and curriculum versions through `HOD` → `Dean` (and `Registrar` for new curricula) before activation. | `RL-A07`, `RL-A09`, `RL-A10` | Entity in `DRAFT`. | SoD: approver `!=` author (`403`); rejection requires reason (`422`). | Only `APPROVED` courses/curricula can be offered in active semesters. | **Must** (`FR-ACAD-013`–`017`) |
| **`FR-ACAD-019`** Semester Course Offering & Instructor Assignment | Publish semester-specific `course_offerings` (section, seat cap, schedule slot reference) and assign `Course Instructors` (`course_instructor_assignments`). | `RL-A06`, `RL-A07` | Semester in `PLANNED`/`REG_OPEN`; course `APPROVED`. | Instructor must hold active `ROLE_COURSE_INSTRUCTOR` / `ROLE_FACULTY_MEMBER` in `MOD-01`; `seat_cap > 0`. Err: `422` invalid instructor. | Approved offerings become selectable by eligible students; instructors gain scoped roster read access. | **Must** (`FR-ACAD-008`, `FR-ACAD-018`, `MOD-01`) |
| **`FR-ACAD-020`** Curriculum Impact Guard on Active Cohorts | Prevent destructive edits to an `APPROVED` curriculum version currently assigned to enrolled students; require creating a new `curriculum_version` instead. | `RL-A05`, `RL-A07` | Curriculum assigned to `>= 1` `programme_enrollments`. | Mutating credit/mandatory core of an in-use version returns `409 CURRICULUM_LOCKED_IN_USE`. | Active students' degree requirements remain stable and auditable. | **Must** (`FR-ACAD-015`, `FR-ACAD-025`) |

### Domain D — NEP / CBCS / ABC Considerations (`FR-ACAD-021` – `FR-ACAD-024`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-021`** Multi-Framework Cohort Tagging | Tag every programme enrollment and curriculum version with its governing framework (`NEP_2020`, `CBCS`, `DOCTORAL`, `LEGACY`) to drive framework-specific credit and exit rules. | `RL-A05`, `RL-A10` | Programme & curriculum exist. | Valid framework enum; cannot silently change framework mid-enrollment without approved migration (`409`). | NEP-2020 and CBCS students operate concurrently without rule cross-contamination. | **Must** (`FR-ACAD-015`) |
| **`FR-ACAD-022`** Multiple Entry / Exit Milestone Tracking | Evaluate student earned credits against configurable NEP-2020 exit milestones (e.g., Certificate, Diploma, 3-Yr Degree, 4-Yr Honours) and record formal exit or lateral re-entry events. | `RL-A04`, `RL-A09`, `RL-A10` | Enrollment tagged `NEP_2020`; exit thresholds configured. | Block exit award recommendation if required credits or core courses unmet (`422 EXIT_CRITERIA_UNMET`). | System accurately flags exit eligibility and preserves credit balance for future re-entry. | **Should** (`FR-ACAD-002`, `FR-ACAD-042`) |
| **`FR-ACAD-023`** Optional ABC / APAAR ID Association | Store and validate format of a student's optional 12-digit `abc_apaar_id` (sourced from `MOD-01`/`MOD-02` or student profile update) as `Tier 4` sensitive metadata. | `RL-A01`, `RL-A04` | Student academic profile exists. | Regex 12-digit validation; encrypted at rest; never exposed in public/analytics APIs (`422` invalid format). | `abc_apaar_id` stored encrypted and linked cleanly to credit-summary exports. | **Should** (`MOD-01`, `MOD-02`) |
| **`FR-ACAD-024`** Structured Credit-Bank Export Payload | Generate a standardized, signed JSON/CSV credit-earning summary per closed semester for authorized institutional upload to NAD-ABC (no live external API assumed). | `RL-A10` | Semester `CLOSED`; results finalized. | Requires `Registrar` MFA; excludes unfinalized/provisional grades (`409`). | Export package includes PRN, APAAR ref (if present), course codes, earned credits, and SHA-256 manifest. | **Could** (`FR-ACAD-011`, `FR-ACAD-023`) |

### Domain E — Student Academic Registration (`FR-ACAD-025` – `FR-ACAD-033`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-025`** Admission-to-Academic Enrollment Handover | Consume confirmed admission handover event from `MOD-02` (with `MOD-01` `student_identity_ref` and `prn`) to create `student_academic_profiles` and active `programme_enrollments` bound to the cohort's `curriculum_version_id`. | `MOD-02` / `MOD-01` Service | Admission 3-gate confirmed in `MOD-02`; PRN issued in `MOD-01`. | Idempotent via `Idempotency-Key`; reject duplicate active enrollment in same programme (`409`); reject missing PRN (`422`). | Exactly one `programme_enrollment` created per confirmed admission; zero duplicate identity records. | **Must** (`MOD-01`, `MOD-02`) |
| **`FR-ACAD-026`** Initiate Semester Registration | Allow eligible enrolled students to initiate `semester_registrations` for an open semester, checking academic standing (`not DETAINED/EXPELLED`) and optional `MOD-05` fee clearance status. | `RL-A01` | Active enrollment; semester `REGISTRATION_OPEN`. | Block if student standing is `DETAINED` (`403`) or fee hold active in `MOD-05` (`402`/`409 FEE_HOLD`); idempotent. | `semester_registration` created in `PENDING_COURSES` or `SUBMITTED` state. | **Must** (`FR-ACAD-010`, `FR-ACAD-025`, `MOD-05`) |
| **`FR-ACAD-027`** Core Course Auto-Binding & Elective Selection | Automatically bind mandatory core courses for the student's current semester and allow selecting permitted electives/open courses from active `course_offerings`. | `RL-A01` | Active `semester_registration`. | Enforce offering seat capacity (`409 OFFERING_FULL`), timetable slot clash check, and duplicate course check (`409`). | Selected `course_registrations` saved in `PENDING_VALIDATION` / `SUBMITTED` status. | **Must** (`FR-ACAD-019`, `FR-ACAD-026`) |
| **`FR-ACAD-028`** Automated Prerequisite & Credit-Cap Validation | Validate every selected course against `course_prerequisites` (checking completed `academic_result_records`) and configurable semester min/max credit limits before submission. | System (`MOD-03`) | Student submits course selection. | Reject unmet prerequisites (`422 PREREQUISITE_UNMET`) or credit overflow/underflow (`422 CREDIT_LIMIT_VIOLATION`) unless approved waiver exists. | Zero invalid course registrations bypass validation without logged waiver. | **Must** (`FR-ACAD-014`, `FR-ACAD-027`) |
| **`FR-ACAD-029`** Registration Approval Workflow | Route submitted semester/course registrations to `Academic Coordinator` (`RL-A04`) for verification and approval (or auto-approve clean rule-compliant registrations per cycle config). | `RL-A04`, `RL-A07` | Registration in `SUBMITTED`. | Coordinator scoped to student's department (`403` cross-dept); rejection requires structured reason. | Approved registration transitions to `APPROVED` and emits roster sync to `MOD-06` and `MOD-04`. | **Must** (`FR-ACAD-028`, `MOD-06`, `MOD-04`) |
| **`FR-ACAD-030`** Course Registration Modification (Add / Drop) | Allow students to add or drop elective courses within the semester's configured `add_drop` window, re-running credit-cap, seat-cap, and prerequisite validations. | `RL-A01`, `RL-A04` | Semester within `add_drop` window; registration `APPROVED`. | Block dropping mandatory core courses (`422 CORE_DROP_FORBIDDEN`); block post-deadline edits (`409 WINDOW_CLOSED`). | Seat count updated transactionally; modification history preserved in audit log. | **Must** (`FR-ACAD-029`) |
| **`FR-ACAD-031`** Exceptional Prerequisite / Late-Registration Waiver | Allow `HOD` or `Dean` to grant a time-bound, written-justification waiver for prerequisite exceptions or late registration with full audit trail. | `RL-A07`, `RL-A09` | Request escalated by `RL-A04`. | Mandatory justification text (`>= 20` chars); SoD enforced; MFA verified. Err: `403`, `422`. | Waiver linked to `course_registration_id` and flagged in `academic_audit_logs`. | **Should** (`FR-ACAD-028`, `FR-ACAD-052`) |
| **`FR-ACAD-032`** Lateral Entry & Readmission Academic Onboarding | Support enrolling lateral-entry (e.g., 2nd-year Diploma-to-Degree) or readmitted students directly into a target semester `> 1` with recorded prior credit exemptions. | `RL-A04`, `RL-A07`, `RL-A09` | Confirmed `MOD-02` lateral/readmission handover. | Target entry semester `<= max_semesters`; prior exemption credits validated (`422`). | Student starts in designated semester with accurate cumulative credit baseline. | **Should** (`FR-ACAD-025`, `MOD-02`) |
| **`FR-ACAD-033`** Student Academic Profile & Registration Status View | Allow students to view their consolidated academic profile, enrolled programme, curriculum version, active registrations, and approval status. | `RL-A01` | Authenticated student. | Own `student_identity_ref` scope strictly enforced (`403` on any other student UUID). | Returns accurate, real-time academic profile without leaking internal admin notes. | **Must** (`FR-ACAD-025`, `FR-ACAD-029`) |

### Domain F — Attendance Integration (`FR-ACAD-034` – `FR-ACAD-037`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-034`** Publish Course Registration Roster to `MOD-06` | Emit signed, idempotent enrollment roster updates (add/drop/approve) to `MOD-06` (Attendance Management) so `MOD-06` maintains accurate class lists. | `MOD-03` → `MOD-06` | Course registration `APPROVED` or modified. | Outbox retry with `Idempotency-Key`; zero PII beyond `student_identity_ref` + `course_offering_id`. | `MOD-06` roster stays synchronized without sharing database tables. | **Must** (`FR-ACAD-029`, `MOD-06`) |
| **`FR-ACAD-035`** Ingest Attendance Eligibility Snapshots | Consume signed course-wise attendance summary snapshots (`sessions_held`, `sessions_attended`, `attendance_pct`, `eligibility_status`) from `MOD-06` into `attendance_eligibility_snapshots`. | `MOD-06` Service | Valid `course_registration_id` exists. | Verify HMAC/mTLS signature; `0 <= attendance_pct <= 100`; `sessions_attended <= sessions_held`. Err: `401`, `422`. | Snapshots persisted versioned by `as_of_timestamp` without duplicating raw daily logs. | **Must** (`FR-ACAD-034`, `MOD-06`) |
| **`FR-ACAD-036`** Course-Wise Attendance Eligibility Query | Expose attendance summary and exam-eligibility status to Students (own), Course Instructors (assigned course), and HOD/Coordinators (department scope). | `RL-A01`, `RL-A03`, `RL-A04`, `RL-A07` | Snapshot exists for active semester. | Strict ABAC scope check (`403` outside own/assigned/dept scope). | Accurate course-wise eligibility displayed; read-only inside `MOD-03`. | **Must** (`FR-ACAD-035`) |
| **`FR-ACAD-037`** Attendance Condonation Reference Sync | Record approved attendance condonation references synced from `MOD-06` / `Dean` authority so exam eligibility feeds to `MOD-04` reflect updated status. | `MOD-06`, `RL-A09` | Student flagged `DETAINED` on attendance. | Condonation requires valid `approval_ref_id` and timestamp (`422` missing ref). | Eligibility status updates to `CONDONED` with full audit trail; propagated to `MOD-04`. | **Should** (`FR-ACAD-035`, `MOD-04`) |

### Domain G — Assessment & Examination Integration (`FR-ACAD-038` – `FR-ACAD-041`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-038`** Define Course Assessment Blueprint | Configure course-level assessment structure (`course_assessment_blueprints`: internal continuous evaluation vs. end-semester exam weightages, component max marks, passing rule ref) per offering. | `RL-A03`, `RL-A05`, `RL-A07` | Course offering exists. | Sum of component weightages `== 100%`; requires `HOD` approval before semester lock (`422`, `409`). | Approved blueprint published read-only to `MOD-04` and students. | **Must** (`FR-ACAD-019`, `MOD-04`) |
| **`FR-ACAD-039`** Publish Academic Exam-Eligibility Feed to `MOD-04` | Provide `MOD-04` (Examination Management) a verified per-student, per-course academic eligibility payload combining approved registration, attendance eligibility (`MOD-06`), and prerequisite clearance. | `MOD-03` → `MOD-04` | Semester active; attendance snapshots synced. | Block feed if blueprint unapproved; explicit status (`ELIGIBLE`/`INELIGIBLE` + reason codes). | `MOD-04` generates hall tickets strictly from verified `MOD-03` eligibility feed. | **Must** (`FR-ACAD-029`, `FR-ACAD-035`, `MOD-04`) |
| **`FR-ACAD-040`** Ingest Published Examination Results from `MOD-04` | Consume cryptographically signed, finalized course result payloads from `MOD-04` into `academic_result_records` (grade code, grade point, credits earned, pass/fail status, attempt number). | `MOD-04` Service | Official result published & locked in `MOD-04`. | Verify service signature & `Idempotency-Key`; reject unsigned or unfinalized results (`401`, `422`); never allow direct manual edits in `MOD-03`. | Immutable result version persisted; triggers progression recalculation queue. | **Must** (`MOD-04`, `MOD-19`) |
| **`FR-ACAD-041`** Handle Post-Reassessment Result Revisions | Process signed result revision events (re-evaluation/rechecking) from `MOD-04` by appending a new versioned result record (`supersedes_result_id`) and flagging progression re-evaluation. | `MOD-04` Service | Prior `academic_result_records` row exists. | Never overwrite original row; require revision reference ID from `MOD-04` (`422`). | Complete revision lineage preserved; SGPA/CGPA and backlog status recalculated accurately. | **Must** (`FR-ACAD-040`) |

### Domain H — Academic Performance & Progression (`FR-ACAD-042` – `FR-ACAD-047`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-042`** Configure Versioned Grading & Progression Rule Sets | Store administrator-configured `grading_rule_sets` (grade-to-point mappings, rounding precision, repeat-policy) and `progression_rule_sets` (min SGPA/CGPA, max allowed backlogs for promotion) per programme/cohort. | `RL-A09`, `RL-A10` | Authenticated authority with MFA. | JSON schema validation; monotonic grade-point bounds; immutable once applied to a closed semester (`409`). | Zero hardcoded institutional grading scales; all calculations driven strictly by active rule version. | **Must** (`FR-ACAD-001`) |
| **`FR-ACAD-043`** Automated Credit Completion & SGPA Calculation | Compute per-semester attempted credits, earned credits, and SGPA using the cohort's active `grading_rule_sets` once all registered courses have finalized results. | System (`MOD-03`) | All semester `academic_result_records` received. | Division-by-zero guard (`credits > 0`); deterministic decimal rounding per rule set; flag incomplete results (`INCOMPLETE_RESULTS`). | `semester_performance_summaries` populated with exact reproducible SGPA and audit hash. | **Must** (`FR-ACAD-040`, `FR-ACAD-042`) |
| **`FR-ACAD-044`** Cumulative CGPA & Repeat-Course Resolution | Compute cumulative CGPA across all completed semesters, applying the cohort's configured repeat-course policy (e.g., latest-attempt replacement vs. best-attempt). | System (`MOD-03`) | Semester SGPA computed. | Exclude non-credit audit courses from CGPA denominator per rule config. | CGPA matches deterministic formula verification across multi-semester synthetic histories. | **Must** (`FR-ACAD-043`) |
| **`FR-ACAD-045`** Academic Standing & Programme Progression Evaluation | Evaluate each student against `progression_rule_sets` to assign academic standing (`GOOD_STANDING`, `PROBATION`, `PROMOTED_WITH_BACKLOG`, `DETAINED`, `GRADUATION_ELIGIBLE`) and next eligible semester. | `RL-A04`, `RL-A07`, `RL-A09` | SGPA, CGPA, and backlog counts computed. | Exceptional standing overrides require `Dean`/`Registrar` approval + justification (`403` otherwise). | Progression decision recorded with rule-version reference; unlocks or gates next semester registration. | **Must** (`FR-ACAD-044`, `FR-ACAD-048`) |
| **`FR-ACAD-046`** Graduation / Exit-Award Eligibility Check | Audit total earned credits, mandatory core completion, zero unresolved mandatory backlogs, and min CGPA threshold to flag `GRADUATION_ELIGIBLE` (or NEP exit award eligible). | `RL-A05`, `RL-A09`, `RL-A10` | Final semester results finalized. | Verify 100% core courses cleared and total earned credits `>= programme.total_credits`. | Produces auditable degree-audit checklist for `Registrar` / convocation clearance. | **Must** (`FR-ACAD-045`) |
| **`FR-ACAD-047`** Semester Performance Sign-Off & Lock | Allow `Dean` / `Registrar` to verify and lock semester performance summaries prior to semester closure (`FR-ACAD-011`). | `RL-A09`, `RL-A10` | Progression evaluations complete for cohort. | Block lock if any student in cohort has unresolved error state (`409`). | Summaries locked with SHA-256 digest; triggers `MOD-13` performance-update notifications. | **Must** (`FR-ACAD-045`, `FR-ACAD-011`) |

### Domain I — Backlog & Academic History (`FR-ACAD-048` – `FR-ACAD-051`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-048`** Automated Backlog Detection & Tracking | Automatically create or update `student_backlogs` records whenever a finalized `MOD-04` result indicates a failed/absent/incomplete mandatory or credit-bearing course. | System (`MOD-03`) | Finalized `academic_result_records` ingested. | Increment `attempt_count`; enforce configurable `max_attempts` warning/block (`422`). | Open backlogs accurately reflect pending course requirements across all semesters. | **Must** (`FR-ACAD-040`) |
| **`FR-ACAD-049`** Backlog Course Repetition & Clearance | Allow students with active backlogs to register for repeat/re-exam course offerings (subject to credit/attempt caps) and automatically mark backlog `CLEARED` upon passing result sync. | `RL-A01`, `RL-A04` | Open backlog exists; offering available. | Validate `attempt_count < max_attempts` (`422 MAX_ATTEMPTS_REACHED`) and repeat credit cap. | Passing sync updates backlog to `CLEARED` with clearing `result_record_id` while preserving failure history. | **Must** (`FR-ACAD-048`, `FR-ACAD-027`) |
| **`FR-ACAD-050`** Longitudinal Student Academic Timeline | Provide a chronological, read-only timeline of a student's enrollment, semester registrations, add/drop history, progression decisions, backlogs, and awards. | `RL-A01`, `RL-A04`, `RL-A07`, `RL-A09`, `RL-A12` | Student enrollment exists. | Strict ABAC scoping (`403` outside scope); historical records immutable. | Returns complete ordered academic history across all active and closed semesters. | **Must** (`FR-ACAD-012`, `FR-ACAD-045`) |
| **`FR-ACAD-051`** Programme Transfer / Branch Change Record | Support authorized internal programme/branch transfer (where permitted by university rules) by closing the prior `programme_enrollment` as `TRANSFERRED` and opening a new linked enrollment with mapped credit carry-over. | `RL-A09`, `RL-A10` | Approved transfer order exists. | Requires `Dean` + `Registrar` sign-off; prior history preserved read-only (`403`, `409`). | Zero loss of prior semester records; new enrollment cleanly bound to target curriculum version. | **Could** (`FR-ACAD-025`, `FR-ACAD-050`) |

### Domain J — Academic Governance (`FR-ACAD-052` – `FR-ACAD-056`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-052`** Centralized Academic Approval Queue | Maintain `academic_approval_requests` tracking multi-step governance approvals (programme, course, syllabus, curriculum, rule sets, waivers, semester closure) with SLA timestamps. | `RL-A07`, `RL-A09`, `RL-A10` | Approval-gated action submitted. | Enforce sequential stage order (`DEPT` → `FACULTY` → `UNIVERSITY`); SoD blocks self-approval (`403`). | Each authority sees only pending items within their organizational scope. | **Must** (`MOD-19`) |
| **`FR-ACAD-053`** Approval Delegation & Acting Authority Guard | Support time-bound, audited acting-authority delegation (e.g., Acting HOD/Dean) configured by `Registrar`/`Sys Admin` without weakening SoD checks. | `RL-A10`, `RL-A11` | Valid `effective_from`/`effective_to` dates. | Reject open-ended delegations (`422`); delegatee still blocked from approving own drafts (`403`). | All delegated approvals record both `acting_user_id` and `delegator_user_id` in audit logs. | **Should** (`FR-ACAD-052`) |
| **`FR-ACAD-054`** Rejection, Revision Loop & Comment History | Allow any governance approver to return a request (`REVISION_REQUIRED`) or reject (`REJECTED`) with mandatory structured remarks preserved across revision cycles. | `RL-A07`, `RL-A09`, `RL-A10` | Request in `PENDING_APPROVAL`. | Empty remarks rejected (`422 REMARKS_REQUIRED`). | Proposer receives notification via `MOD-13` and can resubmit a new revision linked to prior thread. | **Must** (`FR-ACAD-052`, `MOD-13`) |
| **`FR-ACAD-055`** Immutable Academic Audit Trail | Write an append-only, hash-chained `academic_audit_logs` record within the same database transaction for every governance approval, registration mutation, rule change, result sync, and override. | System (`MOD-03`) | Any mutating or sensitive read operation. | DB `UPDATE`/`DELETE` revoked; hash chain links `prev_log_sha256` → `log_sha256`. | Audit chain verification endpoint validates `100%` integrity with zero gaps. | **Must** (`MOD-19`) |
| **`FR-ACAD-056`** Internal Auditor Compliance Inspection | Provide `Internal Auditor` (`RL-A12`) read-only search, filter, and hash-chain verification over `academic_audit_logs`, approval trails, and rule versions. | `RL-A12` | Authenticated Auditor with MFA. | Zero write endpoints accessible (`403` on any mutation); audit access itself logged. | Auditor can independently reconstruct every academic approval and progression calculation. | **Must** (`FR-ACAD-055`) |

### Domain K — Academic Reports & Analytics (`FR-ACAD-057` – `FR-ACAD-060`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-057`** Programme Enrollment & Course Registration Reports | Generate scoped operational reports showing active enrollments by programme/level/framework and course registration counts vs. offering seat capacity. | `RL-A04`–`RL-A10`, `RL-A12` | Active or closed semester exists. | Enforce Dept/Faculty ABAC filter (`403` out-of-scope); suppress small-cohort PII where configured. | Accurate counts reconcile 1:1 with `programme_enrollments` and `course_registrations`. | **Must** (`FR-ACAD-025`, `FR-ACAD-029`) |
| **`FR-ACAD-058`** Semester Progress, Credit & Backlog Summaries | Produce department- and faculty-level summaries of credit completion rates, SGPA/CGPA distribution bands, academic standing counts, and open backlog volumes. | `RL-A05`, `RL-A07`, `RL-A09`, `RL-A10`, `RL-A12` | Performance evaluations executed. | Aggregated distributions only for summary views; individual drill-down restricted to authorized dept/faculty roles. | Reconciles accurately with `semester_performance_summaries` and `student_backlogs`. | **Must** (`FR-ACAD-045`, `FR-ACAD-048`) |
| **`FR-ACAD-059`** Privacy-Preserving Analytics Feed to `MOD-18` | Publish anonymized, k-anonymity-guarded aggregate datasets (enrollment, course demand, progression rates, backlog trends) to `MOD-18` (University Analytics). | `MOD-03` → `MOD-18` | Scheduled or semester-closure trigger. | Strip all `Tier 3`/`Tier 4` PII (names, emails, PRNs, APAAR IDs); suppress cohorts `< k` threshold. | `MOD-18` receives zero direct PII; schema contract verified automatically. | **Must** (`MOD-18`) |
| **`FR-ACAD-060`** Controlled Export with Watermark Metadata | Allow authorized authorities (`RL-A07`, `RL-A09`, `RL-A10`, `RL-A12`) to export scoped CSV/JSON reports with mandatory audit logging and export-origin metadata. | `RL-A07`, `RL-A09`, `RL-A10`, `RL-A12` | Valid scope & MFA session. | Log exporter UUID, filter criteria, row count, and timestamp in `academic_audit_logs`. | Every report export is traceable; unauthorized export returns `403`. | **Should** (`FR-ACAD-055`) |

### Domain L — Notification Integration (`FR-ACAD-061` – `FR-ACAD-064`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ACAD-061`** Registration & Add/Drop Lifecycle Notifications | Emit event triggers to `MOD-13` when semester registration opens, registration is submitted/approved/rejected, or add/drop deadlines approach. | `MOD-03` → `MOD-13` | Triggering registration event occurs. | Async outbox delivery; bilingual template IDs (`en`/`gu`); zero raw PII in queue logs. | Notifications queued reliably without blocking registration API latency. | **Must** (`FR-ACAD-026`–`030`, `MOD-13`) |
| **`FR-ACAD-062`** Academic Calendar & Course Change Alerts | Dispatch targeted alerts via `MOD-13` to affected students and instructors when academic calendar dates, offering schedules, or approved syllabi change. | `MOD-03` → `MOD-13` | Approved calendar or offering update. | Target cohort resolved by `semester_id`/`course_offering_id`; deduplicated per event ID. | Affected users receive timely bilingual notice; delivery refs logged. | **Must** (`FR-ACAD-009`, `FR-ACAD-019`, `MOD-13`) |
| **`FR-ACAD-063`** Governance Approval & Escalation Notifications | Notify pending approvers (`HOD`, `Dean`, `Registrar`) when an approval request enters their queue, approaches SLA expiry, or is approved/returned. | `MOD-03` → `MOD-13` | Approval request state changes. | Include only non-sensitive request ID and action link metadata. | Approvers alerted promptly; proposer notified upon decision. | **Must** (`FR-ACAD-052`, `MOD-13`) |
| **`FR-ACAD-064`** Progression & Backlog Advisory Notifications | Dispatch private student notifications via `MOD-13` when semester progression is locked, probation/backlog advisories trigger, or graduation/exit eligibility is reached. | `MOD-03` → `MOD-13` | Semester performance locked (`FR-ACAD-047`). | Never include raw marks or SGPA in unencrypted SMS/email body—send generic portal-check prompt only. | Protects Tier 3 confidentiality while ensuring timely student awareness. | **Must** (`FR-ACAD-047`, `MOD-13`) |

---

## 6. Non-Functional Requirements (Proposed Prototype Targets)

> **Disclaimer:** Every numeric figure below is a **proposed prototype design target (`E4`)** for MSU DI engineering verification. None represent measured metrics or official SLAs of existing MSUB systems.

| NFR ID | Category | Proposed Target (`E4`) | Verification Method |
| :--- | :--- | :--- | :--- |
| `NFR-ACAD-001` | **Performance** | `p95 <= 250 ms` for catalog/profile read APIs; `p95 <= 600 ms` for transactional course registration and prerequisite graph validation under nominal prototype load. | Synthetic API benchmark (`httpx`/`Locust`). |
| `NFR-ACAD-002` | **Scalability** | Stateless FastAPI tier + PostgreSQL row-level locking designed to handle `10x` semester-registration peak concurrency without seat over-allocation or deadlock cascades. | Concurrent seat-cap stress test (`TS-ACAD-015`). |
| `NFR-ACAD-003` | **Availability** | `>= 99.5%` target availability during normal academic operations and `>= 99.9%` during semester registration and add/drop windows (future production target). | Health-check telemetry & failover rehearsal. |
| `NFR-ACAD-004` | **Reliability** | `100%` idempotent handling of duplicate enrollment handovers (`MOD-02`), registration submissions, and result syncs (`MOD-04`) via transactional outbox + `Idempotency-Key`. | Duplicate-replay & crash-recovery integration tests. |
| `NFR-ACAD-005` | **Data Integrity** | Zero orphan records (`ON DELETE RESTRICT`), zero cyclic prerequisites, zero negative credits, and 100% deterministic SGPA/CGPA reproducibility from versioned rule sets. | PostgreSQL constraint tests + property-based unit tests. |
| `NFR-ACAD-006` | **Privacy** | Strict DPDP Act 2023 alignment: `Tier 3` student academic records isolated by ABAC; `Tier 4` `abc_apaar_id` AES-256-GCM encrypted; `MOD-18` exports anonymized with zero direct PII. | Privacy schema audit & negative leak tests. |
| `NFR-ACAD-007` | **Security** | Default-deny RBAC/ABAC on 100% of endpoints, MFA enforced for `RL-A04`–`RL-A12`, programmatic SoD, TLS 1.3 transport, and zero SQL injection via parameterized SQLAlchemy ORM. | Automated negative auth/IDOR/SoD tests + `bandit`. |
| `NFR-ACAD-008` | **Accessibility** | All API/content structures support UTF-8 multilingual payloads (English, Gujarati, Hindi) and WCAG 2.1 Level AA semantic readiness for the future deferred PWA frontend. | UTF-8 round-trip tests + semantic contract checks. |
| `NFR-ACAD-009` | **Maintainability** | Clean modular monolith boundaries (`academic` schema + typed service interfaces), Alembic migrations, OpenAPI 3.1 contract checks, and Termux-compatible Python 3 + SQLite local test parity. | `project_validator.py` + `unittest`/`pytest` on Termux. |
| `NFR-ACAD-010` | **Auditability** | `100%` of state transitions, approvals, overrides, and rule updates logged atomically in hash-chained append-only `academic_audit_logs`. | Automated audit-chain integrity verification test. |
| `NFR-ACAD-011` | **Backup & Recovery** | Encrypted daily full backups + WAL PITR targeting `RPO <= 15 min` and `RTO <= 2 hours` for production deployments; verified restore drills prior to staging sign-off. | Staging backup-and-restore drill. |
| `NFR-ACAD-012` | **Interoperability** | Contract-first OpenAPI 3.1 REST + JSON Schema event contracts with `MOD-01`, `MOD-02`, `MOD-04`, `MOD-05`, `MOD-06`, `MOD-08`, `MOD-13`, `MOD-18`, and `MOD-19`, plus NAD-ABC-ready credit export schema. | Consumer-driven contract tests in CI. |

---

## 7. Workflow Specifications (12 End-to-End Workflows)

### 7.1 End-to-End Academic Lifecycle Diagram

```mermaid
flowchart TD
    A["WF-01/02/03: Programme, Course & Curriculum Approval (HOD -> Dean -> Registrar)"] --> B["WF-04/05: Academic Year Activation & Semester Creation"]
    B --> C["WF-06: Student Academic Enrollment (MOD-02 + MOD-01 Handover)"]
    C --> D["WF-07: Semester Registration (Standing + MOD-05 Fee Check)"]
    D --> E["WF-08: Course Registration (Core Auto-Bind + Electives + Prereq Check)"]
    E --> F{"Valid & Approved?"}
    F -- "Add/Drop Window" --> G["WF-09: Course Registration Modification"]
    G --> H["Active Semester Instruction (Roster -> MOD-06; Eligibility -> MOD-04)"]
    F -- "Approved" --> H
    H --> I["WF-10: Academic Performance Update (Signed MOD-04 Results Sync)"]
    I --> J["WF-11: Progression Evaluation (SGPA, CGPA, Backlogs, Standing)"]
    J --> K{"Next Action?"}
    K -- "Promoted / Backlog" --> D
    K -- "Graduation / NEP Exit" --> L["Degree / Exit Award Audit Ready"]
    J --> M["WF-12: Semester Closure (Dean + Registrar Lock & Archive)"]
```

### 7.2 Cross-Module Academic Handover & Progression Sequence

```mermaid
sequenceDiagram
    participant Mod2 as MOD-02 Admissions
    participant Mod1 as MOD-01 Identity/PRN
    participant Mod3 as MOD-03 Academic Mgmt
    participant Mod5 as MOD-05 Finance
    participant Mod6 as MOD-06 Attendance
    participant Mod4 as MOD-04 Examinations
    participant Mod13 as MOD-13 Notifications

    Mod2->>Mod3: Confirmed Admission Handover (student_identity_ref, prn, programme_id)
    Mod1-->>Mod3: Validate Active PRN & Identity Ref
    Mod3->>Mod5: Check Semester Fee Clearance Status
    Mod5-->>Mod3: Clearance Status (CLEARED / HOLD)
    Mod3->>Mod6: Sync Approved Course Registration Roster
    Mod6-->>Mod3: Push Signed Attendance Eligibility Snapshots
    Mod3->>Mod4: Publish Verified Exam Eligibility Feed + Assessment Blueprints
    Mod4-->>Mod3: Push Signed Finalized Course Results
    Mod3->>Mod3: Compute SGPA, CGPA, Backlogs & Progression Standing
    Mod3->>Mod13: Dispatch Private Progression & Closure Alerts
```

### 7.3 Detailed Specifications for All 12 Mandatory Workflows

| WF ID & Name | Actors & Trigger | Preconditions | Main Flow | Alternative & Exception Handling | Approvals, Audit Events & Final State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-ACAD-01`** Programme Creation | **Actors:** `RL-A05`, `RL-A07`, `RL-A09`, `RL-A10`. **Trigger:** New degree/diploma/Ph.D. proposal. | Active Faculty & Dept in `MOD-08`. | 1. `RL-A05` creates draft programme + `programme_structures`. 2. System validates unique code & credit bounds. 3. Submits `academic_approval_requests`. 4. Sequential `HOD` → `Dean` → `Registrar` approval. | **Alt:** Approver returns `REVISION_REQUIRED`; `RL-A05` revises & resubmits. **Exc:** Duplicate code (`409`), invalid `MOD-08` dept (`422`), SoD violation (`403`). | **Approval:** `HOD` + `Dean` + `Registrar`. **Audit:** `PROGRAMME_CREATED`, `PROGRAMME_APPROVED`. **Final:** `ACTIVE`. |
| **`WF-ACAD-02`** Course Creation | **Actors:** `RL-A02`, `RL-A05`, `RL-A07`, `RL-A09`. **Trigger:** New course or syllabus proposal. | Owning Dept active in `MOD-08`. | 1. `RL-A02`/`RL-A05` enters course metadata, L-T-P credits, prerequisites, and `syllabus_revisions` (SHA-256). 2. System runs DAG cycle check. 3. Submits for `HOD` → `Dean` approval. | **Alt:** Syllabus returned for revision. **Exc:** Cyclic prerequisite (`422 CYCLIC_PREREQUISITE`), duplicate code (`409`). | **Approval:** `HOD` + `Dean`. **Audit:** `COURSE_CREATED`, `SYLLABUS_HASHED`, `COURSE_APPROVED`. **Final:** `APPROVED`. |
| **`WF-ACAD-03`** Curriculum Approval | **Actors:** `RL-A05`, `RL-A07`, `RL-A09`, `RL-A10`. **Trigger:** New NEP/CBCS curriculum version ready. | Programme exists; mapped courses `APPROVED`. | 1. `RL-A05` creates `curriculum_versions` & maps semester courses (`curriculum_course_mappings`). 2. System validates credit sums against `programme_structures`. 3. Routes `HOD` → `Dean` → `Registrar`. | **Alt:** Existing in-use curriculum cloned to new version rather than mutated. **Exc:** Unapproved course mapped (`422`), credit mismatch (`422`). | **Approval:** `HOD` + `Dean` + `Registrar`. **Audit:** `CURRICULUM_SUBMITTED`, `CURRICULUM_PUBLISHED`. **Final:** `PUBLISHED` (immutable). |
| **`WF-ACAD-04`** Academic Year Activation | **Actors:** `RL-A10` (Registrar). **Trigger:** Annual academic calendar cycle start. | Authenticated Registrar + MFA. | 1. `RL-A10` creates `academic_years` with start/end dates. 2. System verifies non-overlapping active window. 3. `RL-A10` activates year and publishes top-level university calendar events. | **Alt:** Prior year remains in `CLOSING` during transition grace window. **Exc:** Date inversion (`422`), unauthorized role (`403`). | **Approval:** `Registrar` (MFA). **Audit:** `ACADEMIC_YEAR_ACTIVATED`. **Final:** `ACTIVE`. |
| **`WF-ACAD-05`** Semester Creation | **Actors:** `RL-A08`, `RL-A09`, `RL-A10`. **Trigger:** Upcoming Odd/Even/Summer term setup. | Parent `academic_years` is `ACTIVE`/`PLANNED`. | 1. `RL-A08`/`RL-A10` creates `semesters` with registration, add/drop, teaching, and exam windows. 2. Links `academic_calendar_events`. 3. `Dean`/`Registrar` approves and opens registration. | **Alt:** Faculty-specific calendar override created under university baseline. **Exc:** Dates outside parent academic year (`422`), zero offerings at activation (`409`). | **Approval:** `Dean` / `Registrar`. **Audit:** `SEMESTER_CREATED`, `SEMESTER_REG_OPENED`. **Final:** `REGISTRATION_OPEN`. |
| **`WF-ACAD-06`** Student Academic Enrollment | **Actors:** `MOD-02` Service, `MOD-01` Service, `RL-A04`. **Trigger:** Confirmed admission handover event. | 3-gate confirmed admission in `MOD-02`; PRN issued in `MOD-01`. | 1. `MOD-03` receives signed handover with `Idempotency-Key`. 2. Verifies PRN & active programme/curriculum version. 3. Creates `student_academic_profiles` & `programme_enrollments` in single ACID txn. 4. Notifies student via `MOD-13`. | **Alt:** Lateral-entry/readmission sets `entry_semester > 1` with credit exemptions. **Exc:** Missing PRN (`422`), duplicate active enrollment (`409`), replay returns idempotent `200`. | **Approval:** Automated on verified `MOD-02`/`MOD-01` signature (`RL-A04`/`RL-A07` for lateral). **Audit:** `STUDENT_ENROLLED`. **Final:** `ENROLLED_ACTIVE`. |
| **`WF-ACAD-07`** Semester Registration | **Actors:** `RL-A01`, `RL-A04`, `MOD-05`. **Trigger:** Student initiates registration in open window. | Active enrollment; semester `REGISTRATION_OPEN`. | 1. `RL-A01` requests semester registration. 2. System checks prior standing (`not DETAINED`) and queries `MOD-05` fee clearance. 3. Creates `semester_registrations` row. 4. Emits confirmation via `MOD-13`. | **Alt:** Fee hold puts registration in `PENDING_FEE_CLEARANCE` until `MOD-05` clears. **Exc:** `DETAINED` standing (`403`), closed window (`409`). | **Approval:** Automated rule pass or `RL-A04` review. **Audit:** `SEMESTER_REG_CREATED`. **Final:** `REGISTERED_PENDING_COURSES`. |
| **`WF-ACAD-08`** Course Registration | **Actors:** `RL-A01`, `RL-A04`, `MOD-06`, `MOD-04`. **Trigger:** Student submits semester course selections. | Active `semester_registration`; published `course_offerings`. | 1. System auto-binds mandatory core courses. 2. `RL-A01` selects electives/backlog repeats. 3. System locks offering seat rows, validates prerequisites, credit caps, and clashes. 4. `RL-A04` approves (or auto-approved per config). 5. Syncs roster to `MOD-06`. | **Alt:** Prerequisite exception escalated to `HOD`/`Dean` waiver (`FR-ACAD-031`). **Exc:** `OFFERING_FULL` (`409`), `PREREQUISITE_UNMET` (`422`), `CREDIT_LIMIT_VIOLATION` (`422`). | **Approval:** `Academic Coordinator` (`RL-A04`). **Audit:** `COURSE_REG_SUBMITTED`, `COURSE_REG_APPROVED`. **Final:** `APPROVED`. |
| **`WF-ACAD-09`** Course Registration Modification | **Actors:** `RL-A01`, `RL-A04`, `MOD-06`. **Trigger:** Student requests elective Add/Drop. | Approved registration; current UTC within `add_drop` window. | 1. `RL-A01` submits add/drop delta. 2. System blocks core drops, re-validates credit caps, prerequisites, and seat availability transactionally. 3. `RL-A04` approves if required. 4. Emits roster delta to `MOD-06` and confirmation to `MOD-13`. | **Alt:** Late drop after deadline requires `HOD`/`Dean` exception workflow. **Exc:** Core drop (`422`), expired window (`409`), credit underflow (`422`). | **Approval:** `RL-A04` (`RL-A07`/`RL-A09` if late). **Audit:** `COURSE_ADDED`, `COURSE_DROPPED`. **Final:** `APPROVED_MODIFIED`. |
| **`WF-ACAD-10`** Academic Performance Update | **Actors:** `MOD-04` Service, System (`MOD-03`). **Trigger:** Signed result publication/revision event from `MOD-04`. | Approved `course_registration` exists. | 1. `MOD-03` verifies HMAC/mTLS signature & `Idempotency-Key`. 2. Inserts immutable `academic_result_records` row (or links `supersedes_result_id` on revision). 3. Updates `student_backlogs` if failed/cleared. 4. Queues progression evaluation. | **Alt:** Re-evaluation revision appends new version without overwriting original. **Exc:** Invalid signature (`401`), unknown registration (`404`), duplicate event returns idempotent ack. | **Approval:** Signed `MOD-04` Controller publish event. **Audit:** `RESULT_SYNCED`, `BACKLOG_UPDATED`. **Final:** `RESULT_RECORDED`. |
| **`WF-ACAD-11`** Academic Progression Evaluation | **Actors:** System (`MOD-03`), `RL-A04`, `RL-A07`, `RL-A09`, `RL-A10`. **Trigger:** Cohort results finalized. | All semester results synced; active `grading_rule_sets` & `progression_rule_sets`. | 1. System computes SGPA, CGPA, earned credits, and open backlog count deterministically. 2. Assigns academic standing and next eligible semester. 3. `RL-A07`/`RL-A09` reviews edge cases & exceptions. 4. `Dean`/`Registrar` locks `semester_performance_summaries`. 5. Sends private alert via `MOD-13`. | **Alt:** Incomplete/withheld result flags student as `EVALUATION_PENDING` without blocking rest of cohort. **Exc:** Missing rule set (`422`), unauthorized override (`403`). | **Approval:** `Dean` / `Registrar` lock. **Audit:** `PROGRESSION_EVALUATED`, `PERFORMANCE_LOCKED`. **Final:** `LOCKED`. |
| **`WF-ACAD-12`** Semester Closure | **Actors:** `RL-A07`, `RL-A09`, `RL-A10`, `MOD-18`. **Trigger:** End-of-semester reconciliation complete. | Semester `ACTIVE`; all cohort performance summaries locked. | 1. System runs pre-closure checklist (zero pending registrations, zero unacknowledged `MOD-04` syncs, locked performance digests). 2. `HOD` certifies dept readiness. 3. `Dean` + `Registrar` sign off closure. 4. Semester moves `CLOSING` → `CLOSED`; anonymized analytics pushed to `MOD-18`. | **Alt:** Pending re-evaluation cases allowed via explicit `POST_CLOSURE_REVISION` ledger without reopening registration. **Exc:** Open blocking items (`409 PENDING_CLOSING_ITEMS`). | **Approval:** `HOD` + `Dean` + `Registrar`. **Audit:** `SEMESTER_CLOSED`, `ANALYTICS_EXPORTED`. **Final:** `CLOSED` (read-only archive). |

---

## 8. Database & Data Architecture (`academic` Schema — 25 Entities)

Aligned with [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md), `MOD-03` owns the dedicated PostgreSQL `15+` logical schema **`academic`** (with SQLite `3.35+` prototype parity via SQLAlchemy/Alembic). All primary keys are **UUIDv7/UUIDv4** surrogates; core academic records are **never physically deleted** (`ON DELETE RESTRICT`, temporal `effective_from`/`effective_to`, or append-only revisions).

### 8.1 Entity Relationship Diagram

```mermaid
erDiagram
    ACADEMIC_YEARS ||--o{ SEMESTERS : contains
    SEMESTERS ||--o{ ACADEMIC_CALENDAR_EVENTS : schedules
    PROGRAMMES ||--o{ PROGRAMME_STRUCTURES : defines
    PROGRAMMES ||--o{ CURRICULUM_VERSIONS : versions
    PROGRAMMES ||--o{ GRADING_RULE_SETS : applies
    PROGRAMMES ||--o{ PROGRESSION_RULE_SETS : governs
    CURRICULUM_VERSIONS ||--o{ CURRICULUM_COURSE_MAPPINGS : maps
    COURSES ||--o{ CURRICULUM_COURSE_MAPPINGS : included_in
    COURSES ||--o{ COURSE_PREREQUISITES : requires
    COURSES ||--o{ SYLLABUS_REVISIONS : documents
    COURSES ||--o{ COURSE_OFFERINGS : offered_as
    SEMESTERS ||--o{ COURSE_OFFERINGS : hosts
    COURSE_OFFERINGS ||--o{ COURSE_INSTRUCTOR_ASSIGNMENTS : taught_by
    COURSE_OFFERINGS ||--o| COURSE_ASSESSMENT_BLUEPRINTS : assessed_by
    STUDENT_ACADEMIC_PROFILES ||--o{ PROGRAMME_ENROLLMENTS : holds
    PROGRAMMES ||--o{ PROGRAMME_ENROLLMENTS : enrolls
    CURRICULUM_VERSIONS ||--o{ PROGRAMME_ENROLLMENTS : binds
    PROGRAMME_ENROLLMENTS ||--o{ SEMESTER_REGISTRATIONS : registers
    SEMESTERS ||--o{ SEMESTER_REGISTRATIONS : term_for
    SEMESTER_REGISTRATIONS ||--o{ COURSE_REGISTRATIONS : selects
    COURSE_OFFERINGS ||--o{ COURSE_REGISTRATIONS : seats
    COURSE_REGISTRATIONS ||--o{ ATTENDANCE_ELIGIBILITY_SNAPSHOTS : tracks
    COURSE_REGISTRATIONS ||--o{ ACADEMIC_RESULT_RECORDS : graded_by
    SEMESTER_REGISTRATIONS ||--o| SEMESTER_PERFORMANCE_SUMMARIES : summarizes
    PROGRAMME_ENROLLMENTS ||--o{ STUDENT_BACKLOGS : tracks
```

### 8.2 Conceptual Entity Catalog (25 Entities)

| # | Entity Name (`academic.*`) | Purpose | Primary Key | Foreign-Key Relationships | Important Attributes | Data Ownership | Sensitive Fields & Tier | Retention Policy |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `academic_years` | Canonical academic sessions (e.g., `2026-27`). | `academic_year_id` (UUID) | `activated_by_user_id` (`MOD-01`) | `year_code` (UNIQUE), `start_date`, `end_date`, `status` | `MOD-03` | None (`Tier 1 Public`) | Permanent archive. |
| 2 | `semesters` | Semester/term definitions & lifecycle windows. | `semester_id` (UUID) | `academic_year_id`, `faculty_ref_id` (`MOD-08`, nullable) | `term_code` (UNIQUE), `term_type`, `reg_open_at`, `reg_close_at`, `add_drop_close_at`, `status` | `MOD-03` | None (`Tier 1 Public`) | Permanent archive. |
| 3 | `academic_calendar_events` | Dated institutional/faculty academic milestones. | `calendar_event_id` (UUID) | `academic_year_id`, `semester_id` (nullable), `faculty_ref_id` (`MOD-08`, nullable) | `event_type`, `title_en`, `title_gu`, `starts_at`, `ends_at`, `revision_no`, `change_reason` | `MOD-03` | None (`Tier 1 Public`) | Permanent archive. |
| 4 | `programmes` | University academic programmes across levels. | `programme_id` (UUID) | `faculty_ref_id`, `department_ref_id` (`MOD-08`) | `programme_code` (UNIQUE), `programme_name`, `level`, `framework_type`, `min_semesters`, `max_semesters`, `total_credits`, `status`, `effective_from`, `effective_to` | `MOD-03` | None (`Tier 1 Public`) | Permanent; never hard-deleted. |
| 5 | `programme_structures` | Semester credit bands & NEP exit-award milestones. | `structure_id` (UUID) | `programme_id` | `semester_number`, `min_credits`, `max_credits`, `exit_award_code` (nullable), `exit_min_credits` | `MOD-03` | None (`Tier 1 Public`) | Permanent archive. |
| 6 | `curriculum_versions` | Versioned curricula enabling NEP/CBCS coexistence. | `curriculum_version_id` (UUID) | `programme_id`, `approved_by_user_id` | `version_code`, `framework_type`, `status`, `effective_from`, `effective_to`, `published_at` | `MOD-03` | None (`Tier 1 Public`) | Permanent; immutable once published. |
| 7 | `courses` | Master university course catalogue. | `course_id` (UUID) | `department_ref_id` (`MOD-08`) | `course_code` (UNIQUE), `course_title`, `course_category`, `credits`, `lecture_hrs`, `tutorial_hrs`, `practical_hrs`, `status` | `MOD-03` | None (`Tier 1 Public`) | Permanent; retired via status. |
| 8 | `course_prerequisites` | Directed acyclic prerequisite/co-requisite graph. | `prerequisite_id` (UUID) | `course_id`, `required_course_id` | `relation_type` (`PREREQ`/`COREQ`), `min_grade_code` (nullable), `is_active` | `MOD-03` | None (`Tier 1 Public`) | Versioned with curriculum. |
| 9 | `curriculum_course_mappings` | Maps courses to semesters & baskets in a curriculum. | `mapping_id` (UUID) | `curriculum_version_id`, `course_id` | `semester_number`, `requirement_type` (`CORE`/`ELECTIVE`/`OPEN`), `basket_code`, `credit_override` (nullable) | `MOD-03` | None (`Tier 1 Public`) | Immutable once published. |
| 10 | `syllabus_revisions` | Versioned course syllabi with integrity hashes. | `syllabus_revision_id` (UUID) | `course_id`, `approved_by_user_id` | `revision_no`, `effective_from`, `summary_notes`, `document_storage_key`, `sha256_hash`, `status` | `MOD-03` | Internal draft (`Tier 2`); Published (`Tier 1`) | Permanent academic archive. |
| 11 | `grading_rule_sets` | Configurable grade-point & repeat-policy rules. | `grading_rule_id` (UUID) | `programme_id`, `approved_by_user_id` | `rule_version`, `scale_max_points`, `grade_mapping_json`, `repeat_policy`, `rounding_decimals`, `effective_from` | `MOD-03` | Internal (`Tier 2`); Public after publish (`Tier 1`) | Permanent; immutable once used. |
| 12 | `progression_rule_sets` | Configurable promotion, probation & ATKT/backlog rules. | `progression_rule_id` (UUID) | `programme_id`, `approved_by_user_id` | `rule_version`, `min_sgpa`, `min_cgpa`, `max_open_backlogs`, `max_course_attempts`, `rule_config_json`, `effective_from` | `MOD-03` | Internal (`Tier 2`); Public after publish (`Tier 1`) | Permanent; immutable once used. |
| 13 | `course_offerings` | Semester-specific active course instances. | `course_offering_id` (UUID) | `semester_id`, `course_id`, `department_ref_id` (`MOD-08`) | `section_code`, `seat_capacity`, `enrolled_count`, `schedule_slot_ref`, `status` | `MOD-03` | Internal (`Tier 2`) | Archived per semester. |
| 14 | `course_instructor_assignments` | Maps faculty/instructors to course offerings. | `assignment_id` (UUID) | `course_offering_id`, `instructor_user_id` (`MOD-01`) | `assignment_role` (`PRIMARY`/`CO_INSTRUCTOR`), `assigned_from`, `assigned_to`, `is_active` | `MOD-03` | Staff work mapping (`Tier 2 Internal`) | Archived per semester. |
| 15 | `course_assessment_blueprints` | Course internal vs. end-semester weightage design. | `blueprint_id` (UUID) | `course_offering_id`, `approved_by_user_id` | `internal_weight_pct`, `external_weight_pct`, `components_json`, `min_pass_rule_ref`, `status` | `MOD-03` | Public after publish (`Tier 1`/`Tier 2`) | Archived per semester. |
| 16 | `student_academic_profiles` | Academic-domain anchor linked to `MOD-01` identity. | `academic_profile_id` (UUID) | `student_identity_ref` (`MOD-01`, UNIQUE) | `prn` (UNIQUE, synced from `MOD-01`), `abc_apaar_id_enc` (nullable), `mentor_user_id` (nullable), `profile_status`, `created_at` | `MOD-03` (Ref to `MOD-01`) | `prn` (`Tier 3`), `abc_apaar_id_enc` (`Tier 4` AES-256-GCM) | Statutory university retention. |
| 17 | `programme_enrollments` | Binds a student to a programme & curriculum version. | `enrollment_id` (UUID) | `academic_profile_id`, `programme_id`, `curriculum_version_id`, `mod02_confirmation_ref` | `admission_cohort_year`, `entry_semester`, `current_semester`, `framework_type`, `enrollment_status`, `enrolled_at`, `completed_at` | `MOD-03` | Student enrollment (`Tier 3 Confidential`) | Permanent transcript retention. |
| 18 | `semester_registrations` | Student's formal registration for a given semester. | `semester_reg_id` (UUID) | `enrollment_id`, `semester_id`, `approved_by_user_id` (nullable) | `semester_number`, `fee_clearance_status` (from `MOD-05`), `total_registered_credits`, `status`, `submitted_at`, `approved_at` | `MOD-03` | Student record (`Tier 3 Confidential`) | Permanent transcript retention. |
| 19 | `course_registrations` | Individual course selections, repeats & add/drop state. | `course_reg_id` (UUID) | `semester_reg_id`, `course_offering_id`, `waiver_approval_id` (nullable) | `registration_type` (`CORE`/`ELECTIVE`/`REPEAT`), `status` (`SUBMITTED`/`APPROVED`/`DROPPED`), `registered_at`, `dropped_at` | `MOD-03` | Student record (`Tier 3 Confidential`) | Permanent transcript retention. |
| 20 | `attendance_eligibility_snapshots` | Read-only attendance summaries synced from `MOD-06`. | `snapshot_id` (UUID) | `course_reg_id` | `mod06_sync_ref`, `sessions_held`, `sessions_attended`, `attendance_pct`, `eligibility_status`, `condonation_ref` (nullable), `as_of_timestamp` | `MOD-06` (Cached in `MOD-03`) | Student record (`Tier 3 Confidential`) | Retained per semester archive. |
| 21 | `academic_result_records` | Immutable finalized course results synced from `MOD-04`. | `result_record_id` (UUID) | `course_reg_id`, `supersedes_result_id` (nullable) | `mod04_result_ref` (UNIQUE), `attempt_number`, `grade_code`, `grade_points`, `credits_attempted`, `credits_earned`, `result_status` (`PASS`/`FAIL`/`ABSENT`/`WITHHELD`), `synced_at` | `MOD-04` (Immutable copy in `MOD-03`) | Student academic record (`Tier 3 Confidential`) | Permanent transcript retention. |
| 22 | `semester_performance_summaries` | Computed SGPA, CGPA & standing per semester. | `summary_id` (UUID) | `semester_reg_id`, `grading_rule_id`, `progression_rule_id`, `locked_by_user_id` | `credits_attempted`, `credits_earned`, `sgpa`, `cgpa`, `open_backlog_count`, `academic_standing`, `next_eligible_semester`, `summary_sha256`, `locked_at` | `MOD-03` | Student academic record (`Tier 3 Confidential`) | Permanent transcript retention. |
| 23 | `student_backlogs` | Tracks pending failed/uncleared courses & attempts. | `backlog_id` (UUID) | `enrollment_id`, `course_id`, `origin_result_id`, `clearing_result_id` (nullable) | `attempt_count`, `backlog_status` (`OPEN`/`REGISTERED_REPEAT`/`CLEARED`/`EXHAUSTED`), `opened_at`, `cleared_at` | `MOD-03` | Student academic record (`Tier 3 Confidential`) | Permanent transcript retention. |
| 24 | `academic_approval_requests` | Multi-level governance approval workflow records. | `approval_request_id` (UUID) | `requested_by_user_id`, `current_approver_user_id` | `entity_type`, `entity_id`, `current_stage` (`DEPT`/`FACULTY`/`UNIVERSITY`), `decision_status`, `remarks`, `delegator_user_id` (nullable), `decided_at` | `MOD-03` | Governance trail (`Tier 2 Internal`) | Permanent governance archive. |
| 25 | `academic_audit_logs` | Append-only, hash-chained security & governance trail. | `audit_id` (UUID) | `actor_user_id` (`MOD-01`) | `actor_role`, `action_type`, `entity_type`, `entity_id`, `before_hash`, `after_hash`, `prev_log_sha256`, `log_sha256`, `correlation_id`, `occurred_at` | `MOD-03` (Shipped to `MOD-19`) | Audit log (`Tier 2` Restricted Read) | Permanent immutable archive. |

### 8.3 Constraints, Indexing, Transactions & Migration Standards

1. **Database Constraints:** All foreign keys default to `ON DELETE RESTRICT`. `CHECK` constraints enforce `credits >= 0`, `internal_weight_pct + external_weight_pct = 100`, `0 <= attendance_pct <= 100`, `enrolled_count <= seat_capacity`, and `end_date > start_date`. `academic_audit_logs` revokes `UPDATE` and `DELETE` via DB role privileges.
2. **Recommended Indexes:**
   - Composite B-Tree: `course_registrations (semester_reg_id, status)`, `course_offerings (semester_id, department_ref_id, status)`, `programme_enrollments (programme_id, enrollment_status)`, `academic_result_records (course_reg_id, synced_at DESC)`.
   - Partial Indexes: `student_backlogs (enrollment_id, course_id) WHERE backlog_status = 'OPEN'`, `academic_approval_requests (current_stage, decision_status) WHERE decision_status = 'PENDING'`.
3. **Transaction Integrity:** Course registration seat increments use row-level locking (`SELECT ... FOR UPDATE` on `course_offerings`) inside an ACID transaction alongside `academic_audit_logs` insertion and transactional outbox event creation.
4. **Historical Records & Migrations:** Schema evolution is managed exclusively via versioned **Alembic** migrations using expand-and-contract rollouts; zero ad-hoc DDL permitted. SQLite local Termux tests enforce `PRAGMA foreign_keys = ON`.

---

## 9. API Architecture (30 Conceptual REST Endpoints)

> **Specification Notice:** All 30 REST endpoints below are **conceptual prototype specifications (`E4`)** aligned with [API Architecture](../03_ARCHITECTURE/API_ARCHITECTURE.md) (`/api/v1/academic/...`, RFC 9457 Problem Details error envelope, `Idempotency-Key` on state-mutating `POST` requests, OAuth 2.0/OIDC JWT auth via `MOD-19`). None of these endpoints exist at MSUB.

| # | Method | Endpoint Path | Purpose | Authorized Roles | Request / Response Structure | Validation & Error Responses | Related Entities & Audit |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `GET` | `/api/v1/academic/programmes` | List active academic programmes & structures. | Public, All Roles, `MOD-02` | Query: `level`, `faculty_id`, `framework`, `page`. Res: `{data: programmes[], meta}`. | Valid enum filters; `400`. | `programmes` (No audit). |
| 2 | `POST` | `/api/v1/academic/programmes` | Create draft academic programme & credit structure. | `RL-A05` | Req: `programme_code`, `faculty_ref_id`, `department_ref_id`, `level`, `structures[]`. Res: `programme_id`, `status: DRAFT`. | Unique code; valid `MOD-08` refs; `403`, `409`, `422`. | `programmes`, `programme_structures`; Audit `PROGRAMME_CREATED`. |
| 3 | `PATCH` | `/api/v1/academic/programmes/{programme_id}/status` | Transition programme lifecycle (`SUNSET`/`ARCHIVED`). | `RL-A09`, `RL-A10` | Req: `status`, `effective_to`, `reason`. Res: updated programme. | Block archive if active enrollments exist; `403`, `409`. | `programmes`; Audit `PROGRAMME_STATUS_CHANGED`. |
| 4 | `GET` | `/api/v1/academic/academic-years` | List academic years & active session. | Public, All Roles | Query: `status`. Res: `{data: academic_years[], meta}`. | `400` invalid filter. | `academic_years` (No audit). |
| 5 | `POST` | `/api/v1/academic/academic-years` | Create & optionally activate academic year. | `RL-A10` | Req: `year_code`, `start_date`, `end_date`. Res: `academic_year_id`. | `end_date > start_date`; no overlap; `403`, `409`, `422`. | `academic_years`; Audit `ACADEMIC_YEAR_CREATED`. |
| 6 | `POST` | `/api/v1/academic/semesters` | Create semester configuration & milestone windows. | `RL-A08`, `RL-A10` | Req: `academic_year_id`, `term_code`, `term_type`, window dates. Res: `semester_id`, `status: PLANNED`. | Dates within parent year; `403`, `409`, `422`. | `semesters`; Audit `SEMESTER_CREATED`. |
| 7 | `POST` | `/api/v1/academic/semesters/{semester_id}/activate` | Open semester registration / activate term. | `RL-A09`, `RL-A10` | Req: `target_status` (`REGISTRATION_OPEN`/`ACTIVE`). Res: updated semester. | Offerings exist; valid state transition; `403`, `409`. | `semesters`; Audit `SEMESTER_ACTIVATED`. |
| 8 | `POST` | `/api/v1/academic/semesters/{semester_id}/close` | Execute controlled semester closure & archive lock. | `RL-A09`, `RL-A10` | Header: `Idempotency-Key`. Req: `closure_remarks`. Res: `status: CLOSED`, `analytics_job_ref`. | Zero pending registrations/syncs; locked performance; `403`, `409`. | `semesters`, `semester_performance_summaries`; Audit `SEMESTER_CLOSED`. |
| 9 | `POST` | `/api/v1/academic/calendar-events` | Publish or revise academic calendar event. | `RL-A08`, `RL-A10` | Req: `semester_id`, `event_type`, `title_en`, `title_gu`, `starts_at`, `ends_at`, `change_reason`. Res: `calendar_event_id`. | Valid date range; triggers `MOD-13`; `403`, `422`. | `academic_calendar_events`; Audit `CALENDAR_UPDATED`. |
| 10 | `GET` | `/api/v1/academic/courses` | Search/list master course catalogue. | Public (Approved), Staff | Query: `department_id`, `category`, `q`. Res: `{data: courses[], meta}`. | Drafts hidden from public; `400`. | `courses` (No audit). |
| 11 | `POST` | `/api/v1/academic/courses` | Create draft course with L-T-P credits & prerequisites. | `RL-A02`, `RL-A05` | Req: `course_code`, `title`, `credits`, `ltp`, `prerequisites[]`. Res: `course_id`, `status: DRAFT`. | DAG acyclicity check; unique code; `409`, `422`. | `courses`, `course_prerequisites`; Audit `COURSE_CREATED`. |
| 12 | `POST` | `/api/v1/academic/courses/{course_id}/syllabi` | Upload/register versioned syllabus revision & hash. | `RL-A02`, `RL-A05` | Req: `effective_from`, `summary_notes`, `sha256_hash`, `document_storage_key`. Res: `syllabus_revision_id`. | Immutable prior revisions; `403`, `409`, `422`. | `syllabus_revisions`; Audit `SYLLABUS_REVISED`. |
| 13 | `POST` | `/api/v1/academic/curricula` | Create versioned curriculum & course mappings. | `RL-A05` | Req: `programme_id`, `version_code`, `framework_type`, `course_mappings[]`. Res: `curriculum_version_id`. | Unique version; credit bounds valid; `409`, `422`. | `curriculum_versions`, `curriculum_course_mappings`; Audit `CURRICULUM_CREATED`. |
| 14 | `GET` | `/api/v1/academic/curricula/{curriculum_version_id}` | Retrieve full curriculum structure & semester courses. | Public (Published), Staff | Res: curriculum header + semester-grouped courses & prerequisites. | Unapproved hidden from public; `403`, `404`. | `curriculum_versions`, `curriculum_course_mappings`. |
| 15 | `POST` | `/api/v1/academic/course-offerings` | Publish semester course offering & instructor binding. | `RL-A06`, `RL-A07` | Req: `semester_id`, `course_id`, `section_code`, `seat_capacity`, `instructor_user_ids[]`. Res: `course_offering_id`. | Course `APPROVED`; valid instructors; `403`, `409`, `422`. | `course_offerings`, `course_instructor_assignments`; Audit `OFFERING_CREATED`. |
| 16 | `PUT` | `/api/v1/academic/course-offerings/{offering_id}/assessment-blueprint` | Configure course internal/external assessment weights. | `RL-A03`, `RL-A05`, `RL-A07` | Req: `internal_weight_pct`, `external_weight_pct`, `components[]`. Res: `blueprint_id`. | Sum `== 100%`; locked after semester exam freeze; `409`, `422`. | `course_assessment_blueprints`; Audit `BLUEPRINT_UPDATED`. |
| 17 | `POST` | `/api/v1/academic/enrollments/handover` | Ingest confirmed admission handover from `MOD-02`. | `MOD-02` Service Principal | Header: `Idempotency-Key`, `X-Signature-HMAC`. Req: `student_identity_ref`, `prn`, `programme_id`, `mod02_confirmation_ref`. Res: `enrollment_id`. | Valid PRN in `MOD-01`; no duplicate active enrollment; `401`, `409`, `422`. | `student_academic_profiles`, `programme_enrollments`; Audit `STUDENT_ENROLLED`. |
| 18 | `GET` | `/api/v1/academic/students/{student_ref}/profile` | Fetch student academic profile, enrollments & timeline. | `RL-A01 (S)`, `RL-A04..10 (S)`, `RL-A12` | Res: profile, active enrollment, `abc_apaar_id` (masked), timeline summary. | Strict ABAC/owner check; `403`, `404`. | `student_academic_profiles`, `programme_enrollments`; Audit on staff read. |
| 19 | `POST` | `/api/v1/academic/semester-registrations` | Initiate student registration for an open semester. | `RL-A01` | Header: `Idempotency-Key`. Req: `enrollment_id`, `semester_id`. Res: `semester_reg_id`, `fee_clearance_status`. | Window open; standing not `DETAINED`; `MOD-05` fee check; `403`, `409`. | `semester_registrations`; Audit `SEMESTER_REG_CREATED`. |
| 20 | `POST` | `/api/v1/academic/semester-registrations/{reg_id}/courses` | Submit course selections (core + electives + repeats). | `RL-A01` | Header: `Idempotency-Key`. Req: `course_offering_ids[]`. Res: `course_registrations[]`, `total_credits`. | Prereq, credit-cap, clash & transactional seat-cap checks; `409`, `422`. | `course_registrations`, `course_offerings`; Audit `COURSE_REG_SUBMITTED`. |
| 21 | `PATCH` | `/api/v1/academic/semester-registrations/{reg_id}/courses` | Execute Add/Drop modification within active window. | `RL-A01`, `RL-A04` | Req: `add_offering_ids[]`, `drop_course_reg_ids[]`. Res: updated registrations. | Within `add_drop` window; core drop forbidden; `409`, `422`. | `course_registrations`, `course_offerings`; Audit `COURSE_REG_MODIFIED`. |
| 22 | `POST` | `/api/v1/academic/semester-registrations/{reg_id}/approve` | Approve or return student semester/course registration. | `RL-A04 (S)`, `RL-A07 (S)` | Req: `decision` (`APPROVED`/`REVISION_REQUIRED`), `remarks`. Res: updated status. | Dept ABAC scope; emits `MOD-06` roster sync; `403`, `409`. | `semester_registrations`, `course_registrations`; Audit `REG_APPROVED`. |
| 23 | `POST` | `/api/v1/academic/attendance-snapshots/sync` | Ingest signed course attendance eligibility from `MOD-06`. | `MOD-06` Service Principal | Header: `Idempotency-Key`, `X-Signature-HMAC`. Req: `snapshots[]` (`course_reg_id`, `pct`, `status`). Res: `synced_count`. | Signature check; `0 <= pct <= 100`; `401`, `422`. | `attendance_eligibility_snapshots`; Audit `ATTENDANCE_SYNCED`. |
| 24 | `GET` | `/api/v1/academic/semesters/{semester_id}/exam-eligibility-feed` | Serve verified academic exam-eligibility feed to `MOD-04`. | `MOD-04` Service Principal, `RL-A09`, `RL-A10` | Query: `programme_id`, `page`. Res: `{data: eligibility_items[], meta}`. | Combines approved reg + `MOD-06` attendance status; `401`, `403`. | `course_registrations`, `attendance_eligibility_snapshots`. |
| 25 | `POST` | `/api/v1/academic/results/sync` | Ingest signed finalized/revised results from `MOD-04`. | `MOD-04` Service Principal | Header: `Idempotency-Key`, `X-Signature-HMAC`. Req: `results[]` (`course_reg_id`, `grade_code`, `grade_points`, `status`). Res: `processed_count`. | Immutable insert; revision links `supersedes_result_id`; `401`, `409`, `422`. | `academic_result_records`, `student_backlogs`; Audit `RESULT_SYNCED`. |
| 26 | `POST` | `/api/v1/academic/rules/grading` | Configure versioned grading & progression rule sets. | `RL-A09`, `RL-A10` | Req: `programme_id`, `rule_type`, `rule_config_json`, `effective_from`. Res: `rule_id`, `rule_version`. | Schema validation; MFA required; `403`, `422`. | `grading_rule_sets`, `progression_rule_sets`; Audit `RULE_SET_CREATED`. |
| 27 | `POST` | `/api/v1/academic/semesters/{semester_id}/evaluate-progression` | Run deterministic SGPA/CGPA/standing evaluation batch. | `RL-A07`, `RL-A09`, `RL-A10` | Header: `Idempotency-Key`. Req: `programme_id`. Res: `evaluated_count`, `pending_count`. | Active rule sets present; `403`, `409`, `422`. | `semester_performance_summaries`, `student_backlogs`; Audit `PROGRESSION_RUN`. |
| 28 | `POST` | `/api/v1/academic/approvals/{approval_request_id}/decide` | Approve, return, or reject a governance approval request. | `RL-A07 (S)`, `RL-A09 (S)`, `RL-A10` | Req: `decision` (`APPROVED`/`REVISION_REQUIRED`/`REJECTED`), `remarks`. Res: updated approval stage. | Sequential stage check; four-eyes SoD; remarks required on reject; `403`, `409`, `422`. | `academic_approval_requests`; Audit `GOVERNANCE_DECISION`. |
| 29 | `GET` | `/api/v1/academic/reports/summary` | Retrieve scoped enrollment, progress & backlog analytics. | `RL-A05..10 (S)`, `RL-A12` | Query: `semester_id`, `programme_id`, `report_type`. Res: anonymized/scoped summary payload. | Dept/Faculty ABAC; audit logged on export; `403`. | `programme_enrollments`, `semester_performance_summaries`, `student_backlogs`. |
| 30 | `GET` | `/api/v1/academic/audit-logs` | Query immutable hash-chained academic audit trail. | `RL-A07 (S)`, `RL-A09 (S)`, `RL-A10`, `RL-A11 (Tech)`, `RL-A12` | Query: `entity_type`, `actor_user_id`, `from_ts`, `to_ts`. Res: `{data: logs[], chain_valid: true}`. | Read-only; role-scoped; `403`. | `academic_audit_logs`. |

---

## 10. Module Integration Architecture (9 Contracts)

All contracts enforce strict **acyclic directionality**, **single data ownership**, and **no cross-schema direct DB writes**.

| # | Source → Destination | Data Exchanged | Trigger | Validation & Failure Handling | Ownership & Security |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **`MOD-01` (Foundation & Core) ↔ `MOD-03`** | Inbound: OIDC/JWT claims, active `student_identity_ref`, `prn`, staff user IDs. Outbound: Role-scope verification queries. | Every authenticated request; student handover validation. | Fail-closed (`401`/`403`) on auth/token outage; cache public JWKS safely. | `MOD-01` owns master identity & PRN; `MOD-03` never issues PRNs or passwords. TLS 1.3 + JWT verification. |
| 2 | **`MOD-02` (Admission) → `MOD-03`** | Confirmed admission handover (`student_identity_ref`, `prn`, `programme_id`, `admission_cohort_year`, `entry_semester`, `mod02_confirmation_ref`, optional `abc_apaar_id`). | `MOD-02` 3-gate Final Admission Confirmation. | Idempotent via `Idempotency-Key`; reject unverified PRN; DLQ + admin alert on failure. | `MOD-02` owns pre-admission records; `MOD-03` owns post-admission `programme_enrollments`. mTLS + HMAC. |
| 3 | **`MOD-03` ↔ `MOD-04` (Examination)** | Outbound: Approved `course_assessment_blueprints` & verified exam-eligibility feed. Inbound: Signed finalized/revised course results. | Semester freeze (outbound); Controller result publish (inbound). | Signed payloads + `Idempotency-Key`; outbox retry; never overwrite prior results. | `MOD-03` owns blueprints & progression; `MOD-04` owns exams, marks entry & official result publication. mTLS + HMAC. |
| 4 | **`MOD-05` (Fee & Finance) → `MOD-03`** | Read-only semester fee-clearance status (`CLEARED` / `HOLD` / `EXEMPT`) per `student_identity_ref` + `semester_id`. | Student initiates `WF-ACAD-07` Semester Registration. | Timeout fallback sets `PENDING_FEE_CLEARANCE` (never silently bypasses holds). | `MOD-05` owns fee demands & financial ledgers; `MOD-03` stores zero payment credentials. TLS 1.3 + service token. |
| 5 | **`MOD-03` ↔ `MOD-06` (Attendance)** | Outbound: Approved/modified course registration roster deltas. Inbound: Signed course-wise attendance eligibility snapshots & condonation refs. | Course reg approve/add-drop (outbound); periodic/pre-exam sync (inbound). | Outbox queue with retry; validate `0 <= pct <= 100` & valid `course_reg_id`. | `MOD-06` owns daily attendance engine; `MOD-03` stores read-only eligibility snapshots only. mTLS + HMAC. |
| 6 | **`MOD-08` (Department Mgmt) → `MOD-03`** | Canonical `faculty_id`, `department_id`, organizational status, and HOD/Dean mapping events. | Org structure creation/update in `MOD-08`. | Versioned sync; block creating programmes under inactive departments. | `MOD-08` owns university hierarchy; `MOD-03` references immutable UUIDs only. Service JWT + TLS 1.3. |
| 7 | **`MOD-03` → `MOD-13` (Notifications)** | Event-driven bilingual (`en`/`gu`) notification payloads (registration, calendar, approval, private progression prompts). | Lifecycle state transitions (`FR-ACAD-061`–`064`). | Async outbox with exponential backoff; zero raw marks/PII in SMS/email bodies. | `MOD-13` owns delivery channels & retries; `MOD-03` never stores SMTP/SMS gateway keys. Service JWT. |
| 8 | **`MOD-03` → `MOD-18` (Analytics)** | Anonymized, k-anonymity-guarded aggregate datasets (enrollment, course demand, progression, backlogs). | Semester closure (`WF-ACAD-12`) or scheduled batch. | Automated PII-stripper validator rejects any payload containing PRN/email/name/APAAR. | `MOD-18` owns institutional BI; `MOD-03` enforces zero raw PII egress. TLS 1.3 + schema check. |
| 9 | **`MOD-03` ↔ `MOD-19` (Cybersecurity & Trust)** | Outbound: Hash-chained `academic_audit_logs` & security anomalies. Inbound: MFA verification, RBAC/ABAC policy bundles, KMS encryption keys. | Real-time on every privileged/mutating event. | Fail-closed on auth/KMS failure; local append-only buffer if SIEM temporarily unreachable. | `MOD-19` owns security monitoring & key lifecycle; `MOD-03` enforces policy locally. mTLS + AES-256-GCM. |

---

## 11. Security & Privacy Architecture

Aligned with [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md) and [Data Classification](../04_DATABASE/DATA_CLASSIFICATION.md), `MOD-03` enforces defense-in-depth using **synthetic data only** during independent prototype development.

### 11.1 STRIDE Threat Model (Defensive Controls)

| STRIDE Category | Concrete Threat in `MOD-03` | Targeted Assets | Defensive Mitigation Controls |
| :--- | :--- | :--- | :--- |
| **Spoofing** | Attacker impersonates `MOD-04` to inject fake passing grades, or compromises an `HOD` account to approve a rogue curriculum. | `academic_result_records`, `academic_approval_requests` | Mutual TLS + HMAC-SHA256 + timestamp replay-window verification on all service sync endpoints; mandatory MFA (TOTP/WebAuthn) for `RL-A04`–`RL-A12`. |
| **Tampering** | Insider alters SGPA/CGPA summaries, modifies a published curriculum used by active cohorts, or deletes backlog records. | `semester_performance_summaries`, `curriculum_versions`, `student_backlogs` | Immutable published curricula (`FR-ACAD-020`), `summary_sha256` digests, `ON DELETE RESTRICT`, DB-level `UPDATE`/`DELETE` revocation on `academic_audit_logs`, and hash-chaining. |
| **Repudiation** | Authority denies approving a prerequisite waiver, rule-set update, or semester closure. | `academic_approval_requests`, `grading_rule_sets`, `semesters` | Transactional append-only `academic_audit_logs` capturing `actor_user_id`, `actor_role`, `delegator_user_id`, `before_hash`/`after_hash`, UTC timestamp, and mandatory justification text. |
| **Information Disclosure** | IDOR exposes another student's grades/backlogs/APAAR ID, or analytics exports leak individual student performance. | `student_academic_profiles`, `academic_result_records`, `MOD-18` feeds | Strict ABAC/ownership enforcement on every UUID, `Tier 4` AES-256-GCM field encryption for `abc_apaar_id_enc`, PII scrubbing from logs/notifications, and k-anonymity guards on `MOD-18` feeds. |
| **Denial of Service** | Semester registration opening triggers massive concurrent traffic or cyclic prerequisite queries exhaust CPU/DB connections. | Registration APIs, `course_offerings`, DB pool | PgBouncer connection pooling, edge rate limiting, `Idempotency-Key` deduplication, bounded prerequisite DAG depth validation, and read-replica offloading for public catalog queries. |
| **Elevation of Privilege** | `Course Instructor` attempts to approve curricula, or `System Administrator` attempts to override a student's academic standing. | RBAC Engine, `academic_approval_requests`, `programme_enrollments` | Default-deny RBAC + Dept/Faculty ABAC + programmatic SoD (`RL-A11` and `RL-A12` strictly blocked from academic mutations); SIEM alerts on role changes. |

### 11.2 Privacy, Encryption, Backup & Incident Response

- **Student & Faculty Data Protection:** Student records (`Tier 3`) are strictly partitioned by owner/department/faculty scope; faculty work assignments (`Tier 2`) exclude private personal phone/home data.
- **Data Minimization:** `MOD-03` stores only academic attributes and opaque UUID references to `MOD-01` (identity), `MOD-02` (admission), `MOD-05` (finance), and `MOD-06` (attendance).
- **Encryption & Backups:** TLS 1.3 for all external/internal transport; AES-256 volume encryption + application-level AES-256-GCM for `Tier 4` fields (`abc_apaar_id_enc`); encrypted backups with key separation via `MOD-19` KMS.
- **Incident Response Integration:** Security anomalies (repeated IDOR `403`s, SoD violation attempts, invalid HMAC signatures, audit-chain mismatch) emit high-severity events to `MOD-19` aligned with [Incident Response Plan](../05_SECURITY/INCIDENT_RESPONSE_PLAN.md).

---

## 12. Testing & Quality Assurance Strategy

Aligned with [Testing Strategy](../06_QUALITY/TESTING_STRATEGY.md), **no runtime application tests have been executed yet** (status: `Planned` for Phases 1–7); only repository structural validation (`tools/project_validator.py`) and validator unit tests are executed at specification stage.

### 12.1 Comprehensive 10-Layer Test Coverage Plan

1. **Unit Testing:** SGPA/CGPA decimal rounding, repeat-course replacement policies, DAG prerequisite cycle detector, credit-cap validator, and state-machine transition guards.
2. **Integration Testing:** FastAPI + SQLAlchemy + Alembic migrations across SQLite (Termux) and PostgreSQL 15+ (CI), verifying `ON DELETE RESTRICT` and transactional outbox commits.
3. **API Contract Testing:** OpenAPI 3.1 schema conformance, RFC 9457 Problem Details error payloads, pagination envelopes, and `Idempotency-Key` replay behavior.
4. **Authorization & Negative Security Testing:** Cross-student IDOR (`403`), cross-department `HOD`/`Coordinator` access blocks (`403`), `RL-A11`/`RL-A12` mutation blocks, and four-eyes SoD violation tests.
5. **Validation Testing:** Date inversions, cyclic prerequisites, assessment weightages `!= 100%`, core-course drop attempts, and invalid APAAR ID formats.
6. **Data Integrity Testing:** Historical immutability after semester closure, post-reassessment revision lineage (`supersedes_result_id`), and audit hash-chain tamper detection.
7. **Workflow Testing:** End-to-end execution of all 12 workflows (`WF-ACAD-01` through `WF-ACAD-12`), including rejection/revision loops.
8. **Regression Testing:** Automated CI suite re-running all core progression and curriculum-lock invariants on every commit.
9. **Security Testing:** Static analysis (`bandit`), dependency vulnerability audit (`pip-audit`), HMAC signature tamper rejection, and PII-leakage assertions on logs and `MOD-18` exports.
10. **Performance Testing:** Synthetic concurrency load tests on semester registration (`course_offerings` seat-cap locking) and batch progression calculation.

### 12.2 Synthetic Test Scenarios & FR Traceability Matrix (15 Scenarios)

| Test ID | Synthetic Scenario | Traced Requirements | Expected Verified Outcome |
| :--- | :--- | :--- | :--- |
| `TS-ACAD-001` | Programme + Structure creation & 3-tier `HOD`→`Dean`→`Registrar` approval | `FR-ACAD-001`–`004`, `FR-ACAD-052` | Programme activates only after all 3 distinct sign-offs; self-approval blocked (`403`). |
| `TS-ACAD-002` | Cyclic prerequisite injection (`CS101` → `CS201` → `CS101`) | `FR-ACAD-013`, `FR-ACAD-014` | Rejected with `422 CYCLIC_PREREQUISITE`; zero partial rows written. |
| `TS-ACAD-003` | Published curriculum mutation guard for active cohort | `FR-ACAD-015`, `FR-ACAD-020` | Edit blocked (`409 CURRICULUM_LOCKED_IN_USE`); new version creation succeeds. |
| `TS-ACAD-004` | Coexistence of synthetic NEP-2020 UG & CBCS PG cohorts | `FR-ACAD-021`, `FR-ACAD-022` | Independent credit/exit rules evaluated accurately without cross-contamination. |
| `TS-ACAD-005` | Idempotent `MOD-02` + `MOD-01` enrollment handover (3x replay) | `FR-ACAD-025` | Exactly 1 `programme_enrollment` created; duplicate replays return idempotent `200`. |
| `TS-ACAD-006` | Semester registration blocked by `MOD-05` fee hold & `DETAINED` standing | `FR-ACAD-026` | `DETAINED` returns `403`; fee hold sets `PENDING_FEE_CLEARANCE`. |
| `TS-ACAD-007` | Course registration prerequisite & credit-cap enforcement + waiver | `FR-ACAD-027`, `FR-ACAD-028`, `FR-ACAD-031` | Unmet prerequisite blocked (`422`); authorized `HOD` waiver unlocks & logs audit event. |
| `TS-ACAD-008` | Add/Drop elective modification & mandatory core-drop block | `FR-ACAD-030` | Elective swap updates seat counts atomically; core drop rejected (`422 CORE_DROP_FORBIDDEN`). |
| `TS-ACAD-009` | `MOD-06` signed attendance snapshot sync & `MOD-04` eligibility feed | `FR-ACAD-034`–`037`, `FR-ACAD-039` | Unsigned sync rejected (`401`); valid snapshot updates eligibility feed accurately. |
| `TS-ACAD-010` | `MOD-04` signed result sync + reassessment revision lineage | `FR-ACAD-040`, `FR-ACAD-041` | Original result preserved; revision appends new row with `supersedes_result_id`. |
| `TS-ACAD-011` | Deterministic SGPA, CGPA, backlog detection & repeat clearance | `FR-ACAD-042`–`049` | Failed course opens backlog; passing repeat clears backlog & recalculates CGPA per rule set. |
| `TS-ACAD-012` | Controlled semester closure & post-closure immutability guard | `FR-ACAD-011`, `FR-ACAD-012`, `FR-ACAD-047` | Closure blocked while pending items exist (`409`); after lock, mutations return `409 SEMESTER_CLOSED`. |
| `TS-ACAD-013` | Negative RBAC/ABAC, IDOR, SoD & Auditor read-only verification | `FR-ACAD-033`, `FR-ACAD-052`, `FR-ACAD-056` | Cross-student/cross-dept reads & `RL-A11`/`RL-A12` writes all return `403`. |
| `TS-ACAD-014` | `MOD-18` privacy-preserving export & `academic_audit_logs` chain check | `FR-ACAD-055`, `FR-ACAD-059` | Export contains zero PRN/name/APAAR PII; audit hash chain verifies `100%` intact. |
| `TS-ACAD-015` | Concurrent elective seat-cap stress test (20 parallel requests for 5 seats) | `NFR-ACAD-002`, `FR-ACAD-027` | Exactly 5 registrations succeed; 15 cleanly receive `409 OFFERING_FULL` with zero oversell. |

### 12.3 Module Acceptance Criteria (`AC-ACAD-001` – `AC-ACAD-010`)

- `AC-ACAD-001`: All 12 functional domains (A–L) and 64 requirements (`FR-ACAD-001`–`FR-ACAD-064`) are traceable to roles, entities, APIs, workflows, and synthetic tests.
- `AC-ACAD-002`: Zero MSUB-specific grading scales, pass marks, credit matrices, or internal approval policies are fabricated; all academic rules reside in versioned configuration tables.
- `AC-ACAD-003`: All 12 user roles enforce default-deny RBAC, Dept/Faculty ABAC, mandatory MFA (`RL-A04`–`RL-A12`), and four-eyes SoD.
- `AC-ACAD-004`: All 12 mandatory workflows (`WF-ACAD-01`–`WF-ACAD-12`) are fully specified with main/alternative/exception flows and audit events.
- `AC-ACAD-005`: All 25 normalized entities conform to Foundation `DATABASE_STRATEGY.md` (`academic` schema, 3NF, UUID PKs, `ON DELETE RESTRICT`, zero physical deletes).
- `AC-ACAD-006`: All 30 conceptual REST endpoints follow Foundation `API_ARCHITECTURE.md` (`/api/v1/academic/*`, RFC 9457 errors, `Idempotency-Key`).
- `AC-ACAD-007`: All 9 inter-module contracts prevent circular dependencies and duplicate ownership (especially `MOD-01`, `MOD-02`, `MOD-04`, `MOD-06`, `MOD-08`).
- `AC-ACAD-008`: Complete STRIDE threat model, `Tier 1–4` data protections, and synthetic-data-only boundaries are defined.
- `AC-ACAD-009`: Zero UI mockups, color palettes, themes, or frontend layouts exist in this document.
- `AC-ACAD-010`: `python3 -B tools/project_validator.py --strict-clean` passes with `0` errors and `0` warnings without modifying existing repository files.

---

## 13. Research Sources, Evidence Register & Unresolved Questions

### 13.1 Evidence Classification Standard

- **`E1`** — Official primary source (MSUB, Govt. of Gujarat, Govt. of India / UGC / MoE / PIB).
- **`E2`** — Reliable secondary source.
- **`E3`** — Publicly visible but incompletely verified information.
- **`E4`** — Proposed design or assumption (prototype architecture, schemas, APIs, NFR targets).

### 13.2 Verified Source Register (Access Date: `2027-01-01`)

| Source ID | Source Title | Official URL / Reference | Organization | Evidence | Confirmed Institutional / Regulatory Fact | Evidence Limitation / Unverified Scope |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `SRC-ACAD-001` | MSUB Official Website & Academic Calendar | `https://msubaroda.ac.in/Academic_Calendar`, `https://msubaroda.ac.in/academics/FTE/Facilities/515` | MSUB | `E1` | Confirms university-level and faculty-level Academic Calendars (e.g., FTE `Academic Calendar 2026-27`) across 14 Faculties. | Machine-readable semester date APIs not publicly exposed. |
| `SRC-ACAD-002` | B.Sc. (F.C.Sc.) (Honours) Clothing & Textiles — NEP 2020 | `https://msubaroda.ac.in/academics/FFCS/department/CTX/Programs/727` | MSUB (FFCS) | `E1` | Confirms active MSUB **NEP-2020** 4-year Honours UG programme with **Multiple Entry / Exit system** (`1 Year / 2 Semester – Certificate Course`, `2 Year / 4 Semester – Diploma`, etc.). | Full credit-transfer and re-entry ordinances across all 14 faculties not verified. |
| `SRC-ACAD-003` | M.Com Banking & Insurance (CBCS / NEP) | `https://msubaroda.ac.in/academics/FOC/Programs/754` | MSUB (FOC) | `E1` | Confirms 2-year PG programme referencing both **CBCS** and **NEP** nomenclature and GCAS/MSUB admission. | Exact transition schedule between CBCS and NEP PG ordinances unverified. |
| `SRC-ACAD-004` | M.Com Accounting & Financial Management (CBCS) | `https://msubaroda.ac.in/academics/FOC/department/AFM/Programs/643` | MSUB (FOC) | `E1` | Confirms active CBCS postgraduate programme structure under Faculty of Commerce. | Internal grading scale and SGPA/CGPA formula ordinance not publicly scraped. |
| `SRC-ACAD-005` | MSUB Examination Section & NEP-2020 / ABC Circulars | `https://msubaroda.ac.in/examination_section` | MSUB | `E1` | Confirms NEP-2020 revised circulars (`RMSU12(A)` dated `20-04-2024`), GPU Act 2023 Section 13(7), `ePramanPatra`, and `Academic Bank of Credit (Steps for ABC ID)`. | Internal MSUIS/MEP data schema and automated ABC upload workflow unverified (`E3`). |
| `SRC-ACAD-006` | Academic Bank of Credits (ABC) & APAAR Portal | `https://www.abc.gov.in/` | MoE / UGC / MeitY | `E1` | Confirms national `APAAR ID` linkage to DigiLocker/NAD/NCrF with 3,255 awarding institutions registered (148 in Gujarat). | Institution-specific MSUB ABC API integration status unverified. |
| `SRC-ACAD-007` | PIB Release: Academic Bank of Credits & APAAR (MEME / NCrF) | `https://www.pib.gov.in/PressReleasePage.aspx?PRID=2281148&reg=3&lang=1` | Press Information Bureau, Govt. of India (`2026-07-04`) | `E1` | Confirms NEP-2020 Multiple Entry Multiple Exit (Certificate 1 yr, Diploma 2 yrs, Degree 3/4 yrs), 7-year credit shelf-life, and UGC mandate for HEIs to upload 2025 exam credits to NAD-ABC by `30 June 2026`. | MSUB's internal compliance/upload pipeline is not publicly visible (`E3`). |
| `SRC-ACAD-008` | MSUB Syllabus Portal Example (NEP 2020) | `https://msubaroda.ac.in/academics/FFCS/department/EXC/Syllabus/707` | MSUB (FFCS) | `E1` | Confirms department-level publication of NEP-2020 syllabi on `msubaroda.ac.in`. | Internal syllabus approval committee workflow (BoS / Faculty Board / Syndicate) not digitized publicly (`E3`). |
| `SRC-ACAD-009` | MSU DI Foundation v1.0.0, WP-001 Research Register & MOD-02 Spec | Local Repository (`docs/01_*` – `docs/09_*`) | MSU DI Project | `E4` | Establishes Modular Monolith, PostgreSQL `academic` schema, API conventions, RBAC/SoD, and `MOD-02` 3-gate PRN handover contract. | Independent prototype baseline; not institutional policy. |

### 13.3 Unresolved Research Questions (`ORQ-ACAD-001` – `ORQ-ACAD-012`)

| ORQ ID | Domain | Unresolved Institutional Question | Impact on `MOD-03` |
| :--- | :--- | :--- | :--- |
| `ORQ-ACAD-001` | Grading Rules | What exact official letter-grade tables, grade-point scales (e.g., 10-point), rounding rules, and CGPA-to-percentage formulas apply across each MSUB faculty? | Externalized in `grading_rule_sets`; must be configured by authorized institutional staff. |
| `ORQ-ACAD-002` | Progression / ATKT | What exact ATKT / maximum open backlog limits, minimum SGPA/CGPA thresholds, and detention rules govern semester-to-semester promotion per faculty? | Externalized in `progression_rule_sets`. |
| `ORQ-ACAD-003` | NEP-2020 Credits | What exact credit distribution (Major, Minor, AEC, SEC, VAC, OJT/Internship) and exit-award thresholds apply across all 14 MSUB faculties? | Externalized in `programme_structures` and `curriculum_versions`. |
| `ORQ-ACAD-004` | Repeat Policy | When a student repeats a failed or improvement course, does MSUB replace the prior grade point in CGPA, take the higher grade, or average attempts? | Configurable via `grading_rule_sets.repeat_policy`. |
| `ORQ-ACAD-005` | Attendance Threshold | What exact minimum attendance percentage (e.g., 75% vs. regulatory council norms like Pharmacy/Architecture) and condonation authority limits apply per faculty? | Owned by `MOD-06`; reflected as configurable thresholds in eligibility snapshots. |
| `ORQ-ACAD-006` | Governance Bodies | What exact digital sign-off sequence maps to MSUB's statutory bodies (Board of Studies, Faculty Board, Academic Council, Syndicate) for curriculum approval? | Modeled as configurable `DEPT` → `FACULTY` → `UNIVERSITY` stages in `academic_approval_requests`. |
| `ORQ-ACAD-007` | Add/Drop Rules | What standard add/drop window durations and elective change caps apply across UG and PG programmes? | Configurable per semester in `semesters.add_drop_close_at`. |
| `ORQ-ACAD-008` | Course Coding | Does MSUB enforce a single university-wide course-code regex/naming standard across all 14 faculties or faculty-specific codes? | Currently modeled as unique string `course_code` without rigid regex assumptions. |
| `ORQ-ACAD-009` | Ph.D. Lifecycle | Which doctoral milestones (RDC approval, synopsis, 6-monthly progress reports, thesis submission) belong in `MOD-03` vs. a dedicated Research module? | Currently scoped to Ph.D. coursework & core milestones (`FR-ACAD-005`). |
| `ORQ-ACAD-010` | Fee-Hold Policy | Are students with pending fee installments blocked from semester registration, course selection, or only from exam hall tickets (`MOD-04`)? | Modeled as configurable `MOD-05` clearance gate in `WF-ACAD-07`. |
| `ORQ-ACAD-011` | ABC / NAD Upload | Does MSUB upload ABC/APAAR credits via MSUIS, Samarth, or MKCL Digital University, and in what exact file schema? | Modeled as conceptual signed export (`FR-ACAD-024`) pending institutional spec. |
| `ORQ-ACAD-012` | Internal Migration | What legacy student enrollment and transcript formats exist inside MSUIS and MKCL Digital University if data migration is ever authorized? | Requires formal institutional authorization and schema discovery prior to any migration. |

---

## 14. Phased Implementation Roadmap (Phases 1–7)

Designed for incremental, Termux-compatible (`Python 3` + `SQLite`/`PostgreSQL` + `Git`) prototype execution aligned with [Development Roadmap](../08_ROADMAP/DEVELOPMENT_ROADMAP.md):

| Phase | Scope & Core Focus | Dependencies | Concrete Deliverables | Objective Exit Criteria |
| :---: | :--- | :--- | :--- | :--- |
| **Phase 1** | **Core Academic Master Data** | Foundation Phases 04–05 (`MOD-01`, `MOD-08`, `MOD-19` stubs) | Alembic migrations for `academic_years`, `semesters`, `academic_calendar_events`, `grading_rule_sets`, `progression_rule_sets`, `academic_audit_logs`; master CRUD APIs. | Migrations pass on SQLite & PostgreSQL; hash-chained audit logs verified via unit tests. |
| **Phase 2** | **Programme & Curriculum Management** | Phase 1 | Entities & APIs for `programmes`, `programme_structures`, `courses`, `course_prerequisites` (DAG cycle check), `curriculum_versions`, `syllabus_revisions`, `course_offerings`. | Zero cyclic prerequisites; curriculum-lock guard (`TS-ACAD-003`) & NEP/CBCS coexistence (`TS-ACAD-004`) pass. |
| **Phase 3** | **Student Academic Registration** | Phase 2 + `MOD-02` contract | `student_academic_profiles`, `programme_enrollments`, `semester_registrations`, `course_registrations`; enrollment handover, credit-cap/prereq engine, transactional seat locking, add/drop. | Idempotent handover (`TS-ACAD-005`), add/drop (`TS-ACAD-008`), and concurrency seat test (`TS-ACAD-015`) pass. |
| **Phase 4** | **Academic Workflows & Governance Approvals** | Phase 3 | `academic_approval_requests` state machine (`DEPT`→`FACULTY`→`UNIVERSITY`), acting-authority delegation, four-eyes SoD guards, and all 12 workflow orchestrators (`WF-ACAD-01`–`12`). | All 12 workflows execute end-to-end with synthetic fixtures; SoD violations blocked (`403`). |
| **Phase 5** | **Module Integrations** | Phase 4 + peer module stubs | Signed webhook/outbox adapters for `MOD-01`, `MOD-02`, `MOD-04`, `MOD-05`, `MOD-06`, `MOD-08`, `MOD-13`, `MOD-18`, `MOD-19`; SGPA/CGPA/backlog evaluation engine. | `TS-ACAD-009` (Attendance), `TS-ACAD-010` (Results/Revision), and `TS-ACAD-011` (SGPA/CGPA/Backlogs) pass. |
| **Phase 6** | **Reporting & Privacy-Preserving Analytics** | Phase 5 | Scoped enrollment, registration, progression, and backlog report endpoints; k-anonymity `MOD-18` export pipeline; watermarked CSV/JSON export audit trail. | `TS-ACAD-014` verifies zero raw PII in `MOD-18` payloads and 1:1 count reconciliation. |
| **Phase 7** | **Security, Testing & Hardening** | Phases 1–6 | Full 10-layer test suite (`TS-ACAD-001`–`015`), `bandit`/`pip-audit` scans, PostgreSQL CI parity, synthetic peak-registration load benchmark, backup/restore drill. | `100%` synthetic test pass rate, zero high/critical security findings, OpenAPI 3.1 contract verified. |

---

## 15. Strict Design Boundaries & Change History

### 15.1 Explicit Non-UI Boundary
In strict adherence to `ADR-004` and Section 16 of `MSU-DI-DEV-003`, this document contains **zero** UI mockups, visual themes, color palettes, typography specs, HTML/CSS pages, dashboard layouts, or frontend components. Frontend visual implementation remains gated on the Project Owner's separate UI/UX specification.

### 15.2 Change History

| Version | Date | Author | Summary of Changes |
| :---: | :---: | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial baseline requirements, architecture, 12-role RBAC/SoD, 64 FRs, 12 NFRs, 12 workflows, 25 database entities, 30 conceptual REST endpoints, 9 integration contracts, STRIDE security model, 15 synthetic test scenarios, and 7-phase roadmap for `MOD-03: Academic Management System`. |
