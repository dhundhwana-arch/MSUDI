# MSU DI — Module 04: Examination Management System (`MOD-04`)

> **Independence & Research Notice:** This specification is part of **MSU DI (MSU Digital Infrastructure)** (`Development ID: MSU-DI-DEV-004`), an independent enterprise research, planning, and prototype initiative led by Divyesh Bambhaniya. It is **not** an officially commissioned, authorized, or endorsed software system of The Maharaja Sayajirao University of Baroda (MSUB). This document does not claim institutional approval, access to restricted examination portals (`MEP`, `MSUIS`, `MSUB Exam Manager`), or access to private examination records. All institutional facts are drawn strictly from publicly accessible official sources (`E1`–`E3`) verified on `2027-01-01`; all architectures, schemas, APIs, workflows, and NFR targets are conceptual prototype designs (`E4`). No UI mockups, visual themes, color palettes, or frontend layouts are specified herein.

---

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Development ID** | `MSU-DI-DEV-004` |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Module ID** | `MOD-04` |
| **Module Name** | Examination Management System |
| **Document Path** | `docs/02_REQUIREMENTS/MODULE_04_EXAMINATION_MANAGEMENT.md` |
| **Version** | `1.0.0` |
| **Date** | `2027-01-01` (01 January 2027) |
| **Research & Development Owner** | Divyesh Bambhaniya |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`) |
| **Status** | Independent Research, Planning & Prototype Development |
| **Design Boundary** | Requirements, Architecture, Data, API, Integration & Security Specification Only (Zero UI/Visual Design) |

---

## 2. Pre-Development Repository Inspection Findings

All **10 mandated existing repository documents** were directly verified and inspected on `2027-01-01` (zero files unavailable; zero existing files modified):

| # | Inspected Document | Status | Architectural & Boundary Constraints Inherited by `MOD-04` |
| :-: | :--- | :---: | :--- |
| 1 | [Project Charter](../01_PROJECT_FOUNDATION/PROJECT_CHARTER.md) | Verified | Independent prototype; Python/FastAPI Modular Monolith + PostgreSQL; Termux portability; strictly synthetic data. |
| 2 | [Master SRS](MASTER_SRS.md) | Verified | ISO/IEC/IEEE 29148 standard; 16-domain ecosystem; explicit status labels; DPDP Act 2023 privacy alignment. |
| 3 | [System Architecture](../03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md), [API Architecture](../03_ARCHITECTURE/API_ARCHITECTURE.md), [ADRs](../03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md) | Verified | `ADR-001` Modular Monolith with **read-heavy Result Publication Edge** identified as an extractable read-replica/caching seam; `/api/v1/exam/<resource>` plural kebab-case URIs; RFC 9457 Problem Details; `Idempotency-Key` on state-mutating `POST`s. |
| 4 | [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md) & [Data Classification](../04_DATABASE/DATA_CLASSIFICATION.md) | Verified | Dedicated PostgreSQL `15+` logical schema **`exam`** (single-writer rule); 3NF; UUIDv7/UUIDv4 PKs; `ON DELETE RESTRICT`; zero physical deletes; Alembic migrations; `Tier 4 Restricted` classification for unreleased marks, exam papers, and confidential incidents. |
| 5 | [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md) & [Access Control Policy](../05_SECURITY/ACCESS_CONTROL_POLICY.md) | Verified | Default-deny RBAC + organizational/centre ABAC; mandatory MFA (TOTP/WebAuthn) for `Exam Officer`, `Exam Controller`, `HOD`, `Sys Admin`; programmatic Separation of Duties (`marks entry != verification != publication`); tamper-evident audit trails. |
| 6 | [Quality Assurance](../06_QUALITY/QUALITY_ASSURANCE.md) & [Testing Strategy](../06_QUALITY/TESTING_STRATEGY.md) | Verified | 5-layer test pyramid; evidence-based verification (never claim unexecuted runtime tests passed); synthetic fixtures only. |
| 7 | [Development Roadmap](../08_ROADMAP/DEVELOPMENT_ROADMAP.md) | Verified | `MOD-04` maps to Phase 08 (Portals — Examination domain) with Phase 10 (Cybersecurity) and Phase 11 (Result-peak synthetic load testing). |
| 8 | [Module 02 — Admission Management](MODULE_02_ADMISSION_MANAGEMENT.md) | Verified | `MOD-02` owns pre-admission intake and 3-gate PRN handover; `MOD-04` never duplicates admission records or PRN issuance. |
| 9 | [Module 03 — Academic Management](MODULE_03_ACADEMIC_MANAGEMENT.md) | Verified | `MOD-03` owns programmes, curricula, course registration, `course_assessment_blueprints`, `/api/v1/academic/semesters/{id}/exam-eligibility-feed`, `/api/v1/academic/results/sync`, SGPA, CGPA, backlogs, and progression. `MOD-04` consumes eligibility feeds & blueprints and emits signed finalized/revised results (`mod04_result_ref`, `supersedes_result_id`). |
| 10 | [University Ecosystem Research Register](../09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md) | Verified | Confirms `MSUB Examination Portal (MEP)` is **LAN-only** (`E4`), alongside internet-facing `MSUIS`, `MSUB Exam Manager`, `ePramanPatra`, and MKCL `msub.digitaluniversity.ac`. |

---

## 3. Module Objective & Functional Scope (Domains A–O)

`MOD-04` establishes the authoritative, security-hardened **Examination Management** domain for MSU DI, managing the full examination lifecycle from session planning and student eligibility verification through centre/seating/invigilation logistics, confidential marks evaluation, multi-stage result publication, and post-result reassessment services—strictly integrated with `MOD-03` (Academic), `MOD-05` (Finance), `MOD-06` (Attendance), `MOD-07` (Faculty), `MOD-08` (Departments), and `MOD-13` (Notifications).

### Domain Summary (A–O)

- **A. Examination Planning:** Configurable examination sessions (`REGULAR`, `SUPPLEMENTARY`, `BACKLOG`, `REASSESSMENT`, `PRACTICAL_VIVA`, `ENTRANCE_INTERNAL`), programme-wise and semester-wise planning linked to `MOD-03` academic calendars, and multi-stage planning approvals. *Note: All examination types are administrator-configurable (`E4`); verified MSUB public notices confirm Regular/Supplementary/Practical/Viva-voce examinations and `O.195` post-result services (`E1`).*
- **B. Examination Application & Registration:** Course-wise student examination applications, deadline enforcement, modification/cancellation before cutoff, fee demand integration with `MOD-05` (including configurable late-fee windows), and confirmed examination registration records.
- **C. Student Eligibility Management:** Transparent, configurable eligibility evaluation consuming `MOD-03`'s academic eligibility feed (course registration + `MOD-06` attendance eligibility), `MOD-05` fee clearance, prior backlog records, and authorized exception/condonation approvals with structured reason codes. Zero fabricated MSUB eligibility thresholds.
- **D. Examination Timetable Management:** Course-, programme-, and semester-wise scheduling with automated multi-dimensional conflict detection (student-course overlap, room double-booking, centre capacity overflow, instructor/invigilator clash), versioned revisions, formal approval, and controlled publication.
- **E. Examination Centre & Venue Management:** Master registry of examination centres, buildings/venues, and rooms with seating capacities, physical accessibility attributes (ground-floor, ramp, scribe/assistive room support), availability windows, and allocation audit history.
- **F. Hall Ticket / Admit Card Management:** Secure generation of versioned hall tickets binding verified student identity (`MOD-01`), confirmed exam courses, timetable slots, centre/room/seat assignments, and cryptographic verification hashes/QR payloads; download gated on publication status and eligibility; audited reissue and correction workflows.
- **G. Seating Arrangement Management:** Automated and manual room/seat assignment enforcing room capacity caps, anti-duplication invariants (`1 student = 1 seat per slot`), accessibility room matching, and audited reassignment trails.
- **H. Invigilator & Examination Staff Management:** Duty rosters for invigilators, squad officers, and centre superintendents integrated with `MOD-07` (Faculty Portal), automated duty-conflict detection, duty acknowledgment, authorized reassignment, and staff activity logs.
- **I. Examination Conduct Management:** Live session status tracking (`SCHEDULED` → `IN_PROGRESS` → `COMPLETED`), candidate presence/absence recording, centre completion sign-off, and strictly segregated **Examination Incident / Unfair-Means Reports** (`Tier 4 Confidential`—never exposed in ordinary student portals).
- **J. Marks & Evaluation Management:** Segregated capture of internal (`MOD-03` blueprint-aligned), external theory, and practical/viva marks; anonymous/coded evaluation support; independent marks verification; authorized moderation workflows; and approval-gated marks correction with immutable audit history.
- **K. Result Processing & Publication:** Automated missing-marks detection, component aggregation per `MOD-03` assessment blueprints, grade mapping via `MOD-03` `grading_rule_sets` reference, multi-tier Controller/Registrar approval, versioned publication, and signed result push to `MOD-03` (`/api/v1/academic/results/sync`) for SGPA, CGPA, backlog, and progression computation.
- **L. Reassessment & Post-Result Services:** Structured application and tracking for **Rechecking** (`O.195`), **Reassessment** (`O.195-F`), **Inspection of Answer-Books** (`O.195-H`), and **Certified Copies of Answer-Books** (`O.195-I`)—reflecting publicly verified MSUB ordinance titles (`E1`, `SRC-EXAM-001`) while keeping all eligibility limits, fees, and mark-change thresholds strictly administrator-configurable (`E4`).
- **M. Transcript & Academic Record Integration:** Verified, immutable course-wise and semester-wise result history exchange with `MOD-03` (sole owner of consolidated academic progress and transcripts) and conceptual export hooks for credential verification (`ePramanPatra` context).
- **N. Examination Reports & Analytics:** Role-scoped operational reports (registration, eligibility, centre load, attendance, evaluation progress, publication status) and anonymized, privacy-preserving aggregates pushed to `MOD-18`.
- **O. Notifications:** Event-driven bilingual (`en`/`gu`) alerts dispatched via `MOD-13` for registration deadlines, confirmations, timetable publications/revisions, hall ticket availability, exam reminders, result publications, and reassessment deadlines.

---

## 4. User Roles, RBAC, ABAC & Separation of Duties (16 Roles)

> **Role Title Notice:** Role names below are conceptual prototype designations aligned with university examination governance; actual statutory MSUB titles and authority delegations must be configured upon formal institutional adoption.

### 4.1 Role Definitions

| Role ID | Conceptual Role Name | Scope | MFA | Core Responsibilities |
| :-: | :--- | :--- | :---: | :--- |
| `RL-E01` | **Student** | Own records only | Optional | Submit exam applications, view eligibility/timetable, download published hall tickets, view published results, apply for rechecking/reassessment/answer-book services. |
| `RL-E02` | **Faculty Member** | Assigned Department | Optional | View department exam schedules and assigned invigilation/evaluation availability. |
| `RL-E03` | **Course Instructor** | Assigned Course Offerings | Required | Submit internal/practical assessment marks per `MOD-03` blueprint within configured entry window (cannot self-verify or publish). |
| `RL-E04` | **Examiner** | Assigned Evaluation Batch | Required | Enter external/theory/practical evaluation marks for assigned coded/blind evaluation scripts within deadline. |
| `RL-E05` | **Chief Examiner / Evaluation Authority** | Assigned Course / Panel | Required | Verify entered marks (`four-eyes`), execute authorized moderation adjustments with justification, resolve evaluation discrepancies. |
| `RL-E06` | **Examination Coordinator** | Assigned Programme / Faculty | Required | Draft exam timetables, run conflict checks, verify candidate eligibility queues, coordinate centre/seating allocations. |
| `RL-E07` | **Examination Dept Administrator** | Central Exam Section | Required | Configure exam types/sessions, manage application windows, compile result batches, track reassessment queues (cannot unilaterally publish results). |
| `RL-E08` | **Examination Centre Administrator** | Assigned Exam Centre | Required | Manage centre venues/rooms, finalize seating plans, confirm invigilator attendance, submit centre conduct completion & incident escalations. |
| `RL-E09` | **Invigilator** | Assigned Room & Slot | Required | Mark candidate presence/absence during assigned exam slot and submit confidential irregularity/incident reports. |
| `RL-E10` | **Department Administrator** | Assigned Department | Required | View departmental registration, eligibility, and practical exam logistics; assist coordination without editing marks. |
| `RL-E11` | **Head of Department (HOD)** | Assigned Department | Required | Approve departmental internal/practical marks submission, endorse departmental exam schedules and eligibility exception recommendations. |
| `RL-E12` | **Faculty Administrator** | Assigned Faculty | Required | Monitor faculty-level exam readiness, registration compliance, and centre coordination. |
| `RL-E13` | **Controller of Examinations** | University-Wide Exam Authority | Required (Hardware/TOTP) | Approve exam sessions, timetables, moderation rules, final result publication/locks, revised results, and incident disciplinary holds. |
| `RL-E14` | **Registrar / Admin Authority** | University-Wide Governance | Required | Co-sign statutory exam session approvals, centre authorizations, and policy rule versions. |
| `RL-E15` | **System Administrator** | Technical Infrastructure | Required | Manage RBAC bindings, encryption keys (`MOD-19`), backups, and service health—**strictly blocked** from reading unreleased marks/papers or altering results. |
| `RL-E16` | **Internal Auditor** | University-Wide Read-Only | Required | Inspect immutable `exam_audit_logs`, marks verification trails, moderation justifications, and publication hashes; zero mutation permissions. |

### 4.2 RBAC Permissions Matrix (Summary)

*Legend: `C` = Create, `R` = Read, `U` = Update, `A` = Approve/Publish, `S` = Scoped (Own/Course/Dept/Centre/Faculty), `—` = No Access.*

| Resource | `E01` Stu | `E03` Instr | `E04` Examr | `E05` Chief | `E06` Coord | `E07` ExAdm | `E08` CtrAdm | `E09` Invig | `E11` HOD | `E13` CoE | `E14` Reg | `E15` Sys | `E16` Aud |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Exam Sessions & Types | `R (Pub)` | `R` | `R` | `R` | `C/R (S)` | `C/R/U` | `R` | `R` | `R (S)` | `R/A` | `R/A` | `—` | `R` |
| Exam Applications & Eligibility | `C/R/U (S)` | `R (S)` | `—` | `—` | `R/U (S)` | `R/U` | `R (S)` | `—` | `R/A (S)` | `R/A` | `R` | `—` | `R` |
| Timetables & Centres | `R (Pub)` | `R` | `R` | `R` | `C/R/U (S)` | `C/R/U` | `C/R/U (S)` | `R (S)` | `R/A (S)` | `R/A` | `R` | `—` | `R` |
| Seating & Hall Tickets | `R (Own)` | `—` | `—` | `—` | `C/R (S)` | `C/R` | `C/R/U (S)` | `R (Slot)` | `R (S)` | `R/A` | `—` | `—` | `R` |
| Invigilation & Exam Attendance | `—` | `—` | `—` | `—` | `C/R (S)` | `R` | `C/R/U (S)` | `C/R (Slot)` | `R (S)` | `R` | `—` | `—` | `R` |
| Confidential Incidents (`Tier 4`) | `—` | `—` | `—` | `—` | `—` | `R (Mask)` | `C/R (S)` | `C (Slot)` | `—` | `R/A` | `R` | `—` | `R` |
| Marks Entry (`Tier 4` Unpub) | `—` | `C/U (Int)` | `C/U (Ext)` | `R (S)` | `—` | `—` | `—` | `—` | `R/A (Int)` | `R` | `—` | `—` | `R` |
| Marks Verify & Moderation | `—` | `—` | `—` | `C/R/A (S)` | `—` | `R (Meta)` | `—` | `—` | `R (Int)` | `R/A` | `—` | `—` | `R` |
| Result Compile & Publish | `R (Pub)` | `—` | `—` | `R (S)` | `R (S)` | `C/R` | `—` | `—` | `R (S)` | `A` | `R` | `—` | `R` |
| Reassessment & Revisions | `C/R (S)` | `—` | `C/U (Reev)` | `R/A (S)` | `R (S)` | `R/U` | `—` | `—` | `R (S)` | `R/A` | `R` | `—` | `R` |
| Exam Audit Logs (`exam_audit_logs`) | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `R (S)` | `R` | `R` | `R (Tech)` | `R (Full)` |

*(Note: `RL-E02` Faculty Member holds read-only schedule/duty visibility; `RL-E10` Dept Admin and `RL-E12` Faculty Admin hold scoped read-only logistics/reporting visibility within their Department/Faculty boundaries.)*

### 4.3 Mandatory Separation of Duties (SoD) Rules

1. **Marks Entry vs. Verification (`Four-Eyes`):** The `Course Instructor` (`RL-E03`) or `Examiner` (`RL-E04`) who enters marks cannot execute `Marks Verification` (`RL-E05`) or `Result Publication` (`RL-E13`).
2. **Result Compilation vs. Publication:** `Examination Dept Administrator` (`RL-E07`) compiles and validates result batches, while only `Controller of Examinations` (`RL-E13`) with MFA can approve and publish them.
3. **Reassessment Independence:** An `Examiner` who evaluated the original answer script is automatically blocked by policy from being assigned as the reassessment examiner for that same script.
4. **Incident Isolation:** `Exam Incident Reports` (`Tier 4`) are strictly hidden from ordinary student APIs, invigilators (post-submission), and non-authorized staff; only `CoE` (`RL-E13`), `Registrar` (`RL-E14`), and `Auditor` (`RL-E16`) can review full disciplinary holds.
5. **Zero Operational Access for Infra/Audit:** `System Administrator` (`RL-E15`) and `Internal Auditor` (`RL-E16`) cannot enter/modify marks, issue hall tickets, or publish results.

---

## 5. Functional Requirements (`FR-EXAM-001` – `FR-EXAM-075`)

`MOD-04` specifies **75 meaningful, testable functional requirements** across all 15 functional domains (A–O).

### Domain A — Examination Planning (`FR-EXAM-001` – `FR-EXAM-005`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-001`** Configure Examination Types | Maintain configurable `exam_types` (`REGULAR`, `SUPPLEMENTARY`, `BACKLOG`, `REASSESSMENT`, `PRACTICAL_VIVA`, etc.) with default eligibility and fee-policy flags without hardcoding MSUB policies. | `RL-E07`, `RL-E13` | Authenticated exam authority. | Unique `type_code`; valid JSON rule flags. Err: `409` duplicate; `422` invalid schema. | Exam types persisted in `exam.exam_types` and selectable during session planning. | **Must** (`MOD-19`) |
| **`FR-EXAM-002`** Create Examination Session | Create an `exam_sessions` record linked to a `MOD-03` `academic_year_id` and `semester_id`, defining application open/close dates, late-fee window, and target programmes. | `RL-E07`, `RL-E06` | Active academic year & semester in `MOD-03`. | `app_close_at > app_open_at`; valid `MOD-03` refs. Err: `422` date inversion; `404` unknown semester. | Session created in `DRAFT` state with audit event `EXAM_SESSION_CREATED`. | **Must** (`FR-EXAM-001`, `MOD-03`) |
| **`FR-EXAM-003`** Multi-Stage Examination Session Approval | Route draft exam sessions through `Controller of Examinations` (`RL-E13`) and `Registrar` (`RL-E14`) sign-off before opening student applications. | `RL-E13`, `RL-E14` | Session in `DRAFT` with valid dates. | SoD: approver `!=` creator (`403`); MFA required; remarks mandatory on rejection (`422`). | Session transitions `DRAFT` → `APPROVED` → `APPLICATIONS_OPEN` only after sign-off. | **Must** (`FR-EXAM-002`) |
| **`FR-EXAM-004`** Programme & Semester Exam Mapping | Bind specific `MOD-03` programmes, semesters, and eligible course offerings (regular + backlog courses) to an approved examination session. | `RL-E06`, `RL-E07` | Session `DRAFT`/`APPROVED`; active offerings in `MOD-03`. | Prevent duplicate `(session_id, course_offering_id)` mapping (`409`). | Mapped courses define the exact selectable examination scope for applicants. | **Must** (`FR-EXAM-002`, `MOD-03`) |
| **`FR-EXAM-005`** Academic Calendar Synchronization | Publish approved exam session milestones to `MOD-03` academic calendar views and `MOD-13` reminder schedules. | `MOD-04` → `MOD-03`/`MOD-13` | Session `APPROVED`. | Outbox event with `Idempotency-Key`; non-blocking retry on transient failure. | Calendar views display synchronized exam window dates without manual re-entry. | **Should** (`FR-EXAM-003`, `MOD-03`, `MOD-13`) |

### Domain B — Examination Application & Registration (`FR-EXAM-006` – `FR-EXAM-011`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-006`** Submit Course-Wise Exam Application | Allow eligible students to submit an `exam_applications` record selecting regular and/or backlog courses mapped to an open exam session. | `RL-E01` | Session `APPLICATIONS_OPEN`; active `MOD-03` enrollment. | Idempotent via `Idempotency-Key`; block duplicate active application per session (`409`); block closed window (`409`). | Application created in `SUBMITTED` state with immutable `application_number`. | **Must** (`FR-EXAM-004`, `MOD-03`) |
| **`FR-EXAM-007`** Exam Application Modification & Cancellation | Allow students to add/remove elective/backlog exam courses or cancel an unconfirmed application prior to `app_close_at`. | `RL-E01` | Application in `DRAFT`/`SUBMITTED`; window open. | Block modifications after fee payment confirmation or deadline (`409 WINDOW_CLOSED`). | Changes logged with version diff; cancelled application releases pending fee demand. | **Must** (`FR-EXAM-006`) |
| **`FR-EXAM-008`** Examination Fee Demand Integration | Request an examination fee demand (regular + configurable late fee) from `MOD-05` upon application submission and store reconciled status reference. | `MOD-04` ↔ `MOD-05` | Application `SUBMITTED` & eligibility pre-checked. | Signed webhook/reconciliation from `MOD-05`; zero payment credentials stored in `MOD-04`. Err: `401` bad HMAC. | Application transitions to `FEE_CONFIRMED` strictly upon verified `MOD-05` confirmation. | **Must** (`FR-EXAM-006`, `MOD-05`) |
| **`FR-EXAM-009`** Confirm Examination Registration | Convert a fee-confirmed, eligibility-verified application into locked `exam_registrations` rows per course, generating a unique `exam_seat_number` / candidate ID. | System / `RL-E07` | Eligibility `ELIGIBLE` + `MOD-05` fee `CONFIRMED`. | Block confirmation if any eligibility gate fails (`409 ELIGIBILITY_UNMET`); idempotent. | Confirmed `exam_registrations` created; confirmation receipt emitted via `MOD-13`. | **Must** (`FR-EXAM-008`, `FR-EXAM-012`) |
| **`FR-EXAM-010`** Application Status Tracking | Allow students and authorized coordinators to view real-time exam application status (`DRAFT`, `SUBMITTED`, `ELIGIBILITY_PENDING`, `FEE_PENDING`, `CONFIRMED`, `REJECTED`, `CANCELLED`). | `RL-E01`, `RL-E06`, `RL-E07` | Application exists. | Strict own/dept/faculty ABAC check (`403` outside scope). | Accurate status and structured reason codes displayed without leaking internal notes. | **Must** (`FR-EXAM-006`) |
| **`FR-EXAM-011`** Late Application Exception Handling | Support administrator-configured late-fee grace windows or `CoE`-approved exceptional late registration with mandatory written reason. | `RL-E07`, `RL-E13` | Session past regular cutoff. | Requires `RL-E13` MFA + reason (`>= 20` chars) outside configured grace window (`403`, `422`). | Late registration recorded with `is_late_exception = TRUE` and audit trail. | **Should** (`FR-EXAM-006`, `MOD-05`) |

### Domain C — Student Eligibility Management (`FR-EXAM-012` – `FR-EXAM-016`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-012`** Automated Multi-Gate Eligibility Evaluation | Evaluate each exam applicant against configurable rules consuming `MOD-03` exam-eligibility feed (approved registration + `MOD-06` attendance eligibility), `MOD-05` fee clearance, and backlog attempt limits. | System (`MOD-04`) | `MOD-03` feed & `MOD-05` clearance accessible. | Record granular gate results in `exam_eligibility_assessments`; never invent unconfigured thresholds. Err: `503` upstream unavailable -> `PENDING_RECHECK`. | Deterministic `ELIGIBLE` or `INELIGIBLE` verdict stored with explicit reason codes. | **Must** (`MOD-03`, `MOD-05`, `MOD-06`) |
| **`FR-EXAM-013`** Backlog & Attempt-Limit Eligibility Verification | Verify that students applying for backlog/supplementary exams hold an active `OPEN` backlog in `MOD-03` and have not exceeded configured maximum attempts. | System (`MOD-04`) | Backlog application submitted. | Reject courses not in student's `MOD-03` open backlog list (`422 NOT_IN_BACKLOG`). | Only legitimately pending backlog courses are eligible for re-examination. | **Must** (`FR-EXAM-012`, `MOD-03`) |
| **`FR-EXAM-014`** Transparent Eligibility Reason Codes | Store standardized, machine-readable reason codes (`ATTENDANCE_BELOW_THRESHOLD`, `FEE_HOLD`, `COURSE_NOT_REGISTERED`, `DISCIPLINARY_HOLD`, `MAX_ATTEMPTS_EXCEEDED`) for every ineligible decision. | System (`MOD-04`) | Eligibility assessment executed. | Mandatory non-empty `reason_codes[]` whenever verdict is `INELIGIBLE` (`422`). | Students and coordinators see clear, auditable grounds for any ineligibility block. | **Must** (`FR-EXAM-012`) |
| **`FR-EXAM-015`** Authorized Eligibility Exception / Condonation Workflow | Allow `HOD` (`RL-E11`) to recommend and `Controller of Examinations` (`RL-E13`) to approve an eligibility exception (e.g., medical/attendance condonation ref) with mandatory justification. | `RL-E11`, `RL-E13` | Assessment is `INELIGIBLE`. | SoD: recommender `!=` approver (`403`); MFA + justification mandatory (`422`). | Verdict updates to `CONDITIONALLY_ELIGIBLE` preserving original assessment record. | **Must** (`FR-EXAM-012`, `FR-EXAM-014`) |
| **`FR-EXAM-016`** Pre-Hall-Ticket Eligibility Re-Verification | Automatically re-validate eligibility immediately prior to hall ticket generation to catch late fee holds, disciplinary holds, or revised attendance detentions. | System (`MOD-04`) | Hall ticket batch triggered. | Block hall ticket generation for any student whose eligibility reverted to `INELIGIBLE` (`409`). | Zero ineligible candidates receive valid downloadable hall tickets. | **Must** (`FR-EXAM-012`, `FR-EXAM-027`) |

### Domain D — Examination Timetable Management (`FR-EXAM-017` – `FR-EXAM-021`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-017`** Create Course-Wise Exam Schedule | Schedule each mapped exam course in `exam_schedules` with date, shift/session (`MORNING`/`AFTERNOON`), start/end UTC timestamps, duration, and exam mode (`THEORY`/`PRACTICAL`/`VIVA`). | `RL-E06`, `RL-E07` | Exam session `APPROVED`. | `ends_at > starts_at`; date within session bounds (`422`). | Draft schedule persisted with `version_no = 1` and status `DRAFT`. | **Must** (`FR-EXAM-004`) |
| **`FR-EXAM-018`** Automated Multi-Dimensional Conflict Detection | Detect scheduling conflicts before approval: (1) student registered for 2+ courses in the same time slot, (2) venue/room double-booking, (3) total candidates exceeding assigned centre capacity. | System (`MOD-04`) | Draft schedules & confirmed registrations exist. | Block timetable approval if unresolved `CRITICAL` conflicts exist (`409 TIMETABLE_CONFLICT`). | Conflict report lists exact colliding course IDs, affected candidate count, and slot. | **Must** (`FR-EXAM-017`, `FR-EXAM-009`) |
| **`FR-EXAM-019`** Timetable Approval & Controlled Publication | Route conflict-free schedules through `HOD` (`RL-E11`) endorsement and `Controller of Examinations` (`RL-E13`) approval before public/student publication. | `RL-E11`, `RL-E13` | Zero unresolved critical conflicts. | SoD: approver `!=` scheduler (`403`); MFA required (`401`). | Timetable moves to `PUBLISHED` with SHA-256 digest and triggers `MOD-13` alert. | **Must** (`FR-EXAM-018`, `MOD-13`) |
| **`FR-EXAM-020`** Timetable Modification & Revision History | Allow authorized schedule revisions (e.g., postponement/slot shift) by recording immutable `exam_schedule_revisions` entries with change reason and re-running conflict checks. | `RL-E07`, `RL-E13` | Published schedule exists. | Mandatory `change_reason`; re-triggers conflict check & hall-ticket reissue flag (`422`). | Complete revision history preserved; affected students/centres notified via `MOD-13`. | **Must** (`FR-EXAM-019`, `MOD-13`) |
| **`FR-EXAM-021`** Public & Scoped Timetable Query | Expose published examination timetables filterable by programme, semester, course, and date without exposing internal venue security notes. | Public, All Roles | Timetable `PUBLISHED`. | Draft/unapproved timetables hidden from public (`403`/`404`). | Fast read-only timetable query returns accurate latest version & revision number. | **Must** (`FR-EXAM-019`) |

### Domain E — Examination Centre & Venue Management (`FR-EXAM-022` – `FR-EXAM-026`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-022`** Manage Exam Centres, Venues & Rooms | Maintain master hierarchy of `exam_centres` → `exam_venues` → `exam_rooms` with room codes, normal/exam seating capacities, and active status. | `RL-E07`, `RL-E08` | Authenticated admin. | `exam_seat_capacity > 0`; unique `(venue_id, room_code)`. Err: `409`, `422`. | Centre hierarchy persisted cleanly with `ON DELETE RESTRICT`. | **Must** (`MOD-08`) |
| **`FR-EXAM-023`** Accessibility & Special-Accommodation Attributes | Capture room accessibility metadata (`is_ground_floor`, `wheelchair_accessible`, `scribe_room_capable`) and candidate accommodation flags (from `MOD-01`/`MOD-02` consent) for accessible allocation. | `RL-E08`, `RL-E07` | Room master exists. | Accommodation flags stored as `Tier 3` restricted metadata; never exposed publicly. | Seating engine automatically prioritizes accessible rooms for flagged candidates. | **Should** (`FR-EXAM-022`) |
| **`FR-EXAM-024`** Centre Availability & Capacity Validation | Track date/slot availability for each centre and room, preventing double-allocation across overlapping exam sessions. | `RL-E08`, `RL-E06` | Centre & schedule exist. | Reject allocation exceeding `exam_seat_capacity` or overlapping booked slots (`409 CAPACITY_EXCEEDED`). | Real-time remaining seat capacity accurately computed per slot. | **Must** (`FR-EXAM-022`, `FR-EXAM-017`) |
| **`FR-EXAM-025`** Allocate Candidates to Examination Centres | Assign confirmed exam registrations to approved `exam_centres` (`centre_allocations`) based on faculty/programme grouping and centre capacity. | `RL-E06`, `RL-E07`, `RL-E13` | Confirmed registrations & available centres exist. | Transactional capacity lock; `100%` of confirmed candidates assigned before hall-ticket generation. | `centre_allocations` created with zero unassigned or over-capacity centres. | **Must** (`FR-EXAM-009`, `FR-EXAM-024`) |
| **`FR-EXAM-026`** Centre Reallocation & Audit Trail | Permit authorized centre/venue changes (e.g., emergency maintenance) by `RL-E07`/`RL-E13`, logging prior and new assignments and triggering affected hall-ticket updates. | `RL-E07`, `RL-E13` | Existing `centre_allocations`. | Mandatory reason; triggers `MOD-13` emergency notice to affected candidates. | Complete reallocation audit history preserved; zero orphaned allocations. | **Should** (`FR-EXAM-025`, `MOD-13`) |

### Domain F — Hall Ticket / Admit Card Management (`FR-EXAM-027` – `FR-EXAM-031`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-027`** Generate Verifiable Hall Tickets | Generate versioned `hall_tickets` records binding `student_identity_ref`, `prn`, confirmed courses, published timetable slots, centre/room/seat assignments, and an HMAC/SHA-256 verification token. | `RL-E07`, `RL-E13` | Eligibility re-verified (`FR-EXAM-016`), timetable published, centre/seating finalized. | Block generation if any required dependency incomplete (`409 PRECONDITION_UNMET`). | Hall ticket created with `version_no = 1`, `verification_hash`, and `status = GENERATED`. | **Must** (`FR-EXAM-016`, `FR-EXAM-019`, `FR-EXAM-032`) |
| **`FR-EXAM-028`** Controlled Hall Ticket Publication & Download Authorization | Enable student download of hall tickets only after `RL-E13` sets `status = PUBLISHED`, enforcing strict own-student ABAC and audit-logging each download. | `RL-E01`, `RL-E13` | Hall ticket `PUBLISHED`. | Cross-student download returns `403`; unpublished returns `404`/`403`; watermarked with download timestamp. | Students securely access only their own latest valid hall ticket. | **Must** (`FR-EXAM-027`) |
| **`FR-EXAM-029`** Hall Ticket Correction & Reissue Workflow | Support authorized correction/reissue (e.g., after timetable revision or centre change), superseding prior version (`status = SUPERSEDED`) and incrementing `version_no`. | `RL-E07`, `RL-E13` | Active hall ticket exists. | Prior version verification token marked invalidated; mandatory `reissue_reason` (`422`). | Only latest version validates as `ACTIVE`; student notified via `MOD-13`. | **Must** (`FR-EXAM-027`, `MOD-13`) |
| **`FR-EXAM-030`** Offline / Gate Verification Endpoint | Provide `Centre Administrator` (`RL-E08`) and `Invigilator` (`RL-E09`) a fast verification lookup confirming a hall ticket's `verification_hash`, active status, and assigned room/seat. | `RL-E08`, `RL-E09` | Authenticated centre staff. | Scoped to assigned centre/slot (`403` otherwise); flags `SUPERSEDED` or `REVOKED` tickets immediately. | Prevents forged or outdated hall ticket entry at exam centres. | **Must** (`FR-EXAM-027`, `FR-EXAM-029`) |
| **`FR-EXAM-031`** Hall Ticket Revocation on Post-Issue Hold | Allow `Controller of Examinations` (`RL-E13`) to revoke a published hall ticket if a late disciplinary or administrative hold is imposed, logging justification. | `RL-E13` | Hall ticket `PUBLISHED`. | MFA + mandatory reason (`422`); verification endpoint immediately returns `REVOKED`. | Revoked ticket blocked from download and flagged at centre gate check. | **Should** (`FR-EXAM-028`) |

### Domain G — Seating Arrangement Management (`FR-EXAM-032` – `FR-EXAM-035`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-032`** Generate Room & Seat Allocations | Assign each centre-allocated candidate a unique `(exam_schedule_id, room_id, seat_number)` in `seating_allocations`, supporting configurable seating patterns (e.g., alternating courses) and accessibility matching. | `RL-E06`, `RL-E08` | Confirmed `centre_allocations` & available `exam_rooms`. | Enforce `UNIQUE (exam_schedule_id, room_id, seat_number)` and `UNIQUE (exam_schedule_id, exam_registration_id)`; capacity cap enforced (`409`). | Zero duplicate seats, zero double-booked students, zero room over-capacity. | **Must** (`FR-EXAM-025`, `FR-EXAM-023`) |
| **`FR-EXAM-033`** Seating Plan Lock & Centre Distribution | Lock finalized room-wise seating plans prior to exam commencement and publish room rosters strictly to assigned `RL-E08` and `RL-E09`. | `RL-E08`, `RL-E07` | All slot candidates seated. | Block lock if any confirmed candidate remains unseated (`409 UNSEATED_CANDIDATES`). | Locked seating plan feeds hall tickets and exam attendance sheets. | **Must** (`FR-EXAM-032`) |
| **`FR-EXAM-034`** Authorized Seating Reassignment | Allow `Centre Administrator` (`RL-E08`) or `RL-E07` to move a candidate to an alternate open seat (e.g., accessibility or emergency) with mandatory reason and audit log. | `RL-E08`, `RL-E07` | Locked seating plan exists. | Target seat must be vacant in same slot (`409 SEAT_OCCUPIED`); updates attendance roster atomically. | Reassignment preserves full before/after audit history. | **Should** (`FR-EXAM-033`) |
| **`FR-EXAM-035`** Seating Capacity & Utilization Summary | Provide centre-wise and room-wise seat utilization metrics to `RL-E06`, `RL-E07`, and `RL-E08` before exam day. | `RL-E06`, `RL-E07`, `RL-E08` | Seating allocations exist. | Scoped to assigned centre/faculty (`403` otherwise). | Displays allocated vs. capacity counts accurately per slot. | **Should** (`FR-EXAM-032`) |

### Domain H — Invigilator & Examination Staff Management (`FR-EXAM-036` – `FR-EXAM-040`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-036`** Maintain Examination Staff Registry | Sync active faculty/staff references from `MOD-07` / `MOD-01` into `exam_staff_profiles` with eligible duty roles (`INVIGILATOR`, `EXAMINER`, `CHIEF_EXAMINER`, `CENTRE_SUPERINTENDENT`). | `RL-E07`, `RL-E08` | Staff active in `MOD-01`/`MOD-07`. | Prevent assigning inactive or suspended staff (`422 STAFF_INACTIVE`). | Clean duty-eligible staff directory maintained without duplicating HR master records. | **Must** (`MOD-01`, `MOD-07`) |
| **`FR-EXAM-037`** Assign Invigilators with Conflict Detection | Assign invigilators to `(exam_schedule_id, room_id)` in `invigilator_assignments`, rejecting overlapping time-slot duties and configurable conflict-of-interest flags (e.g., course instructor invigilating own paper if restricted). | `RL-E06`, `RL-E08` | Published schedule & active staff. | Reject slot overlap (`409 DUTY_CONFLICT`); enforce min invigilators per room ratio (`422`). | Conflict-free duty roster generated and dispatched via `MOD-13`. | **Must** (`FR-EXAM-036`, `FR-EXAM-019`, `MOD-13`) |
| **`FR-EXAM-038`** Duty Acknowledgment & Confirmation | Allow assigned invigilators (`RL-E09`) to acknowledge duty assignments (`CONFIRMED` / `UNAVAILABLE_WITH_REASON`) within a configured deadline. | `RL-E09` | Assignment issued. | Own-assignment scope only (`403`); unavailability requires reason (`422`). | Unconfirmed duties escalate to `RL-E08` dashboard before exam day. | **Should** (`FR-EXAM-037`) |
| **`FR-EXAM-039`** Authorized Staff Reassignment & Reserve Pool | Enable `RL-E08` to replace an unavailable or absent invigilator from a standby reserve pool, re-running slot conflict checks and logging the substitution. | `RL-E08` | Active slot & reserve staff available. | Reserve staff must be free in that slot (`409`); prior assignment marked `REPLACED`. | Room coverage remains `100%` staffed with complete audit trail. | **Must** (`FR-EXAM-037`, `FR-EXAM-038`) |
| **`FR-EXAM-040`** Staff Activity & Duty Attendance Log | Record invigilator check-in/check-out confirmation at the centre for administrative verification and remuneration export hooks (`MOD-05`/`MOD-07`). | `RL-E08`, `RL-E09` | Exam slot active. | Scoped to assigned centre (`403`); immutable post-centre sign-off. | Accurate duty completion records available for audit and `MOD-07` sync. | **Could** (`FR-EXAM-037`) |

### Domain I — Examination Conduct Management (`FR-EXAM-041` – `FR-EXAM-045`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-041`** Exam Session Conduct Lifecycle | Track live slot execution status per centre (`SCHEDULED` → `OPENED` → `IN_PROGRESS` → `CONCLUDED` → `VERIFIED`) in `exam_session_conduct_logs`. | `RL-E08` | Schedule published & seating locked. | Valid state transitions only (`409`); timestamps recorded in UTC. | Real-time centre conduct progress visible to `RL-E07` and `RL-E13`. | **Must** (`FR-EXAM-033`) |
| **`FR-EXAM-042`** Record Candidate Examination Attendance | Allow assigned `Invigilator` (`RL-E09`) to mark each seated candidate `PRESENT`, `ABSENT`, or `ABSENT_MEDICAL_NOTED` in `exam_attendance_records` during the active slot. | `RL-E09` | Slot `IN_PROGRESS`; invigilator assigned to room. | Reject attendance for unassigned room (`403`); lock sheet after centre conclusion (`409`). | `100%` of seated candidates accounted for before room sheet closes; feeds missing-marks check. | **Must** (`FR-EXAM-033`, `FR-EXAM-041`) |
| **`FR-EXAM-043`** Confidential Examination Incident Reporting | Allow `RL-E09` or `RL-E08` to file a `Tier 4` confidential `exam_incident_reports` record (unfair means, impersonation suspicion, paper discrepancy, medical emergency) with structured category and sealed evidence hash. | `RL-E09`, `RL-E08` | Slot `IN_PROGRESS`/`CONCLUDED`. | **Strict Isolation:** Incident details NEVER exposed in student APIs (`403`); write-once after submission; routed directly to `RL-E13`. | Confidential incident captured securely and linked to optional result-withhold flag. | **Must** (`FR-EXAM-041`, `MOD-19`) |
| **`FR-EXAM-044`** Incident Adjudication & Result-Hold Control | Allow `Controller of Examinations` (`RL-E13`) to place or lift a `RESULT_WITHHELD` hold on a candidate's exam registration pending disciplinary committee resolution. | `RL-E13` | Incident report exists. | MFA + mandatory adjudication reference (`422`); audit logged (`INCIDENT_HOLD_UPDATED`). | Withheld candidate's result displays neutral `WITHHELD` status without exposing sensitive incident details. | **Must** (`FR-EXAM-043`, `FR-EXAM-055`) |
| **`FR-EXAM-045`** Centre Examination Completion Sign-Off | Require `Centre Administrator` (`RL-E08`) to certify total present, absent, and incident counts per slot, locking attendance sheets and dispatching script-pack manifest metadata. | `RL-E08` | All room attendance sheets submitted. | Block sign-off if any seated student has unmarked attendance (`409 UNMARKED_CANDIDATES`). | Centre slot moves to `VERIFIED` with immutable summary digest. | **Must** (`FR-EXAM-042`, `FR-EXAM-043`) |

### Domain J — Marks & Evaluation Management (`FR-EXAM-046` – `FR-EXAM-052`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-046`** Sync Assessment Components from `MOD-03` | Import approved `course_assessment_blueprints` from `MOD-03` into `assessment_components` (internal, theory, practical, viva max marks and weightages). | `MOD-03` → `MOD-04` | Approved blueprint in `MOD-03`. | Sum of component weightages `== 100%`; immutable once marks entry starts (`409`). | Marks entry forms strictly enforce `MOD-03` component max marks. | **Must** (`MOD-03`) |
| **`FR-EXAM-047`** Secure Internal & Practical Marks Entry | Allow assigned `Course Instructor` (`RL-E03`) to enter internal/practical marks into `marks_entries`, routed to `HOD` (`RL-E11`) for departmental lock prior to external compilation. | `RL-E03`, `RL-E11` | Candidate registered; entry window open. | `0 <= marks <= component.max_marks`; reject `ABSENT` candidates receiving marks (`422`); SoD on `HOD` approval. | Internal marks stored encrypted (`Tier 4` until publication) with SHA-256 entry hash. | **Must** (`FR-EXAM-046`, `FR-EXAM-042`) |
| **`FR-EXAM-048`** Coded / Blind External Marks Entry | Allow assigned `Examiner` (`RL-E04`) to enter external theory marks using opaque `dummy_script_code` (masking student name/PRN during evaluation). | `RL-E04` | Candidate marked `PRESENT`; examiner assigned to batch. | `0 <= marks <= max_marks`; examiner cannot view student identity (`403`); batch locked on submit. | Preserves evaluation impartiality; every entry attributed to `RL-E04` UUID. | **Must** (`FR-EXAM-046`, `FR-EXAM-042`) |
| **`FR-EXAM-049`** Independent Marks Verification (`Four-Eyes`) | Require `Chief Examiner` (`RL-E05`) to independently verify submitted marks batches in `marks_verifications` before marks become eligible for result compilation. | `RL-E05` | Marks batch `SUBMITTED`. | **Strict SoD:** `verifier_user_id != entered_by_user_id` (`403 SOD_VIOLATION`); MFA required. | Verified batch transitions to `VERIFIED`; unverified marks blocked from compilation. | **Must** (`FR-EXAM-047`, `FR-EXAM-048`) |
| **`FR-EXAM-050`** Authorized Marks Moderation Workflow | Support configurable, approval-gated moderation adjustments (`marks_moderations`) executed by `RL-E05` and approved by `RL-E13` with explicit moderation rule reference and reason. | `RL-E05`, `RL-E13` | Verified marks batch exists. | Preserve original raw marks untouched; cap moderated marks at `max_marks` (`422`); MFA + reason required. | Both raw and moderated marks preserved immutably with full justification audit. | **Should** (`FR-EXAM-049`) |
| **`FR-EXAM-051`** Controlled Marks Correction Approval | Block direct editing of `VERIFIED` marks; require a formal correction request citing clerical/totaling error approved by `RL-E05` + `RL-E13`. | `RL-E05`, `RL-E13` | Marks `VERIFIED` and result not yet published. | Appends new versioned `marks_entries` row (`supersedes_entry_id`); never overwrites prior row. | Complete before/after lineage preserved in `exam_audit_logs`. | **Must** (`FR-EXAM-049`) |
| **`FR-EXAM-052`** Evaluation Progress Tracking | Provide `RL-E05`, `RL-E07`, and `RL-E13` real-time batch completion percentages (entered vs. verified vs. pending scripts) without leaking unverified individual student scores to unauthorized roles. | `RL-E05`, `RL-E07`, `RL-E13` | Active evaluation session. | Role-scoped aggregation; `RL-E07` sees progress counts only (no raw marks mutation). | Bottleneck evaluation panels identified early ahead of publication deadlines. | **Must** (`FR-EXAM-048`, `FR-EXAM-049`) |

### Domain K — Result Processing & Publication (`FR-EXAM-053` – `FR-EXAM-058`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-053`** Result Compilation & Missing-Marks Detection | Compile verified internal + external + practical marks per registered course in `result_compilation_batches`, flagging missing marks, unverified batches, or attendance-vs-marks mismatches. | `RL-E07` | Marks verification underway/complete. | Block batch finalization if `PRESENT` candidate has missing verified marks (`409 MISSING_MARKS`). | Compilation report explicitly lists 100% readiness or exact missing `course_reg_id` items. | **Must** (`FR-EXAM-049`, `FR-EXAM-042`) |
| **`FR-EXAM-054`** Configurable Course Grade Mapping | Map compiled course totals to course-level `grade_code`, `grade_points`, and `result_status` (`PASS`/`FAIL`/`ABSENT`/`WITHHELD`) strictly using the active `MOD-03` `grading_rule_sets` reference (without computing semester SGPA/CGPA in `MOD-04`). | System (`MOD-04`) | Compilation batch complete; `MOD-03` rule ref synced. | Deterministic decimal rounding; active incident hold forces `WITHHELD`; zero hardcoded MSUB scales. | `result_records` populated accurately with `grading_rule_ref_id` and `result_sha256`. | **Must** (`FR-EXAM-053`, `MOD-03`) |
| **`FR-EXAM-055`** Result Approval & Controller Publication Lock | Require `Controller of Examinations` (`RL-E13`) MFA approval to publish a `result_publications` batch, sealing `result_records` as immutable (`status = PUBLISHED`). | `RL-E13` | Compilation batch `VALIDATED`. | SoD: publisher (`RL-E13`) `!=` compiler (`RL-E07`) (`403`); generates batch `publication_sha256`. | Published results become visible to students via read-optimized edge and locked against edits. | **Must** (`FR-EXAM-054`) |
| **`FR-EXAM-056`** Signed Result Sync to `MOD-03` | Emit cryptographically signed, idempotent course result payloads to `MOD-03` (`/api/v1/academic/results/sync`) upon publication so `MOD-03` computes SGPA, CGPA, backlogs, and progression. | `MOD-04` → `MOD-03` | Result batch `PUBLISHED`. | Transactional outbox + `Idempotency-Key` + HMAC; retry queue on transient error. | `MOD-03` receives exact verified `mod04_result_ref` records with zero SGPA/CGPA duplication in `MOD-04`. | **Must** (`FR-EXAM-055`, `MOD-03`) |
| **`FR-EXAM-057`** Result Versioning & Publication History | Preserve immutable publication snapshots (`version_no`, `published_at`, `publication_sha256`) for every initial and revised result release. | `RL-E13`, `RL-E16` | Result published. | Physical deletion or overwrite prohibited at DB layer (`403`). | Auditors can reconstruct exact result state at any historical publication timestamp. | **Must** (`FR-EXAM-055`) |
| **`FR-EXAM-058`** Student Published Result Access & Edge Caching | Allow students to view their own published course results (`Tier 3`) via read-replica / cacheable endpoints engineered for peak result-day traffic. | `RL-E01` | Result `PUBLISHED`. | Strict own-student ABAC (`403` on any other student); withheld records show neutral `WITHHELD` label only. | High-concurrency result views succeed without locking transactional tables. | **Must** (`FR-EXAM-055`, `NFR-EXAM-002`) |

### Domain L — Reassessment & Post-Result Services (`FR-EXAM-059` – `FR-EXAM-064`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-059`** Post-Result Service Application | Allow students to apply (`reassessment_applications`) for configurable post-result services: `RECHECKING`, `REASSESSMENT`, `ANSWER_BOOK_INSPECTION`, or `CERTIFIED_COPY` (reflecting `O.195`/`195-F`/`195-H`/`195-I` taxonomy without inventing unpublished thresholds). | `RL-E01` | Course result `PUBLISHED`; within configured post-result window. | Block applications past deadline (`409 WINDOW_CLOSED`); block duplicate service on same result (`409`). | Application created in `SUBMITTED` state with linked `result_record_id`. | **Must** (`FR-EXAM-055`) |
| **`FR-EXAM-060`** Post-Result Fee Integration | Generate fee demand via `MOD-05` for reassessment/rechecking/answer-book requests and activate workflow only after verified payment confirmation. | `MOD-04` ↔ `MOD-05` | Application `SUBMITTED`. | Signed `MOD-05` webhook + `Idempotency-Key`; zero card data stored. | Application moves to `FEE_CONFIRMED` and enters `RL-E07` processing queue. | **Must** (`FR-EXAM-059`, `MOD-05`) |
| **`FR-EXAM-061`** Independent Reassessment Examiner Assignment | Assign an independent `Examiner` (`RL-E04`) to re-evaluate the coded script, strictly excluding the original examiner (`SoD`). | `RL-E05`, `RL-E07` | Reassessment fee confirmed. | **Strict SoD:** `new_examiner_id != original_examiner_id` (`403 CONFLICT_OF_INTEREST`). | Blind reassessment batch dispatched without revealing original marks or student identity. | **Must** (`FR-EXAM-060`, `FR-EXAM-048`) |
| **`FR-EXAM-062`** Answer-Book Inspection & Certified Copy Tracking | Track workflow milestones (`SCAN_READY`, `INSPECTION_SCHEDULED`, `INSPECTION_COMPLETED`, `CERTIFIED_COPY_ISSUED`) for `O.195-H`/`O.195-I` requests with signed temporary viewing links where digitized. | `RL-E07`, `RL-E01` | Fee confirmed for inspection/copy. | Short-lived signed URLs scoped strictly to owner (`403` otherwise); audit logged. | Transparent status tracking from request to fulfillment. | **Should** (`FR-EXAM-060`) |
| **`FR-EXAM-063`** Revised Result Approval & Publication | Upon verified marks change (per configurable revision threshold rule), create an immutable `result_revisions` record (`supersedes_result_id`) requiring `RL-E05` verification and `RL-E13` publication lock. | `RL-E05`, `RL-E13` | Reassessment/rechecking evaluation verified. | Never overwrite original `result_records` row; MFA + reason mandatory (`422`). | Revised result published as `version_no + 1` preserving complete original result history. | **Must** (`FR-EXAM-061`, `FR-EXAM-055`) |
| **`FR-EXAM-064`** Sync Revised Result to `MOD-03` | Emit signed revision event (`supersedes_result_id`) to `MOD-03` (`/api/v1/academic/results/sync`) so `MOD-03` automatically recalculates SGPA, CGPA, backlogs, and standing. | `MOD-04` → `MOD-03` | Revised result `PUBLISHED`. | Transactional outbox + `Idempotency-Key` + HMAC signature. | `MOD-03` reflects revised grade and updated progression cleanly; student notified via `MOD-13`. | **Must** (`FR-EXAM-063`, `MOD-03`, `MOD-13`) |

### Domain M — Transcript & Academic Record Integration (`FR-EXAM-065` – `FR-EXAM-067`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-065`** Verified Exam History Query for Transcript Assembly | Expose a signed, read-only internal service endpoint allowing `MOD-03` to verify course-wise exam attempt history, publication hashes, and revision lineage during transcript/degree audits. | `MOD-03` Service, `RL-E13`, `RL-E14` | Published results exist. | Service JWT + mTLS; read-only; `MOD-03` remains sole owner of consolidated academic progress. | Enables tamper-proof transcript generation without duplicating marks ledgers. | **Must** (`FR-EXAM-056`, `MOD-03`) |
| **`FR-EXAM-066`** Credential Verification Export Hook (`ePramanPatra` Context) | Generate signed, machine-verifiable course/session result verification payloads (with `publication_sha256`) supporting future authorized credential verification services. | `RL-E13`, `RL-E14` | Published results exist. | Requires MFA + explicit authorization; audit logged. | Verification payload validates cryptographically against stored `result_publications`. | **Could** (`FR-EXAM-057`) |
| **`FR-EXAM-067`** Clerical Post-Publication Record Correction | Support extraordinary post-publication clerical error corrections initiated by `RL-E07`, verified by `RL-E05`, and co-approved by `RL-E13` + `RL-E14`, appending a `result_revisions` record and syncing to `MOD-03`. | `RL-E07`, `RL-E05`, `RL-E13`, `RL-E14` | Published result with documented clerical defect. | Dual executive approval (`CoE` + `Registrar`); mandatory justification (`>= 30` chars); immutable lineage. | Correction audited end-to-end and propagated to `MOD-03` via signed revision event. | **Must** (`FR-EXAM-063`, `FR-EXAM-064`) |

### Domain N — Examination Reports & Analytics (`FR-EXAM-068` – `FR-EXAM-071`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-068`** Registration, Eligibility & Centre Load Reports | Generate role-scoped operational reports on exam applications, eligibility pass/block breakdowns, and centre-wise candidate counts. | `RL-E06`–`RL-E08`, `RL-E10`–`RL-E14`, `RL-E16` | Active or closed exam session. | Enforce Dept/Faculty/Centre ABAC (`403` out-of-scope). | Counts reconcile 1:1 with `exam_registrations`, `exam_eligibility_assessments`, and `centre_allocations`. | **Must** (`FR-EXAM-009`, `FR-EXAM-025`) |
| **`FR-EXAM-069`** Attendance, Evaluation Progress & Publication Status Reports | Provide session-level operational dashboards/reports on exam attendance percentages, pending evaluation batches, and published vs. withheld result counts. | `RL-E07`, `RL-E08`, `RL-E13`, `RL-E14`, `RL-E16` | Conduct/evaluation underway. | Mask individual student PII in summary views; audit-log report exports. | Gives `CoE` complete end-to-end visibility of session completion readiness. | **Must** (`FR-EXAM-045`, `FR-EXAM-052`, `FR-EXAM-055`) |
| **`FR-EXAM-070`** Privacy-Preserving Analytics Feed to `MOD-18` | Emit anonymized, k-anonymity-guarded course/programme pass-rate, attendance, and reassessment volume aggregates to `MOD-18` (University Analytics). | `MOD-04` → `MOD-18` | Result batch `PUBLISHED`. | Strip all `Tier 3`/`Tier 4` PII (PRNs, names, raw incident notes, individual marks); suppress cohorts `< k`. | Zero PII leakage verified by automated schema contract tests. | **Must** (`FR-EXAM-055`, `MOD-18`) |
| **`FR-EXAM-071`** Audit Trail & Compliance Inspection Report | Allow `Internal Auditor` (`RL-E16`) and `Controller` (`RL-E13`) to query and verify hash-chain integrity across `exam_audit_logs`, marks corrections, moderations, and incident holds. | `RL-E13`, `RL-E16` | Authenticated with MFA. | Strictly read-only (`403` on any mutation); audit access itself logged. | Auditor can verify 100% hash-chain integrity and SoD compliance per session. | **Must** (`MOD-19`) |

### Domain O — Notifications (`FR-EXAM-072` – `FR-EXAM-075`)

| ID & Title | Description & Expected Behaviour | Actor | Preconditions | Validation & Error Scenarios | Acceptance Criteria | Priority & Deps |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EXAM-072`** Registration & Eligibility Deadline Notifications | Dispatch bilingual (`en`/`gu`) alerts via `MOD-13` when exam applications open, deadlines approach, fee confirmation completes, or eligibility blocks require action. | `MOD-04` → `MOD-13` | Triggering registration/eligibility event. | Async outbox; deduplicated per event ID; zero sensitive reason details in unencrypted SMS. | Timely student awareness without blocking transactional APIs. | **Must** (`FR-EXAM-006`–`014`, `MOD-13`) |
| **`FR-EXAM-073`** Timetable, Hall Ticket & Exam Reminder Alerts | Notify affected candidates and staff via `MOD-13` upon timetable publication, timetable/centre revision, hall ticket availability, and pre-exam shift reminders. | `MOD-04` → `MOD-13` | Schedule/hall ticket published or revised. | Targeted cohort resolution; includes revision number on schedule updates. | Affected students and invigilators receive prompt alerts on any schedule change. | **Must** (`FR-EXAM-019`, `FR-EXAM-020`, `FR-EXAM-028`, `MOD-13`) |
| **`FR-EXAM-074`** Result Publication & Reassessment Window Alerts | Trigger private portal-check notifications via `MOD-13` when results or revised results are published and when reassessment/rechecking deadlines approach. | `MOD-04` → `MOD-13` | Result `PUBLISHED`. | **Privacy Guard:** Never transmit raw marks, grades, or `WITHHELD` incident causes in plaintext SMS/email bodies. | Protects `Tier 3`/`Tier 4` confidentiality during mass result notifications. | **Must** (`FR-EXAM-055`, `FR-EXAM-059`, `MOD-13`) |
| **`FR-EXAM-075`** Staff Duty & Evaluation SLA Reminders | Notify assigned invigilators (`RL-E09`), examiners (`RL-E04`), and chief examiners (`RL-E05`) of duty rosters, unconfirmed duties, and approaching marks-entry/verification SLAs. | `MOD-04` → `MOD-13` | Duty or evaluation batch assigned. | Excludes student PII from staff alerts; respects `MOD-13` rate limits. | Reduces missed duties and evaluation delays before result deadlines. | **Should** (`FR-EXAM-037`, `FR-EXAM-048`, `MOD-13`) |

---

## 6. Non-Functional Requirements (Proposed Prototype Targets)

> **Disclaimer:** Every numeric target below is a **proposed prototype design target (`E4`)** for MSU DI. None represent measured metrics or official SLAs of existing MSUB examination portals.

| NFR ID | Category | Proposed Target (`E4`) | Verification Approach |
| :--- | :--- | :--- | :--- |
| `NFR-EXAM-001` | **Performance** | `p95 <= 250 ms` for published timetable/result read APIs; `p95 <= 650 ms` for transactional exam registration, seating allocation, and marks batch submission. | Synthetic API timing benchmark. |
| `NFR-EXAM-002` | **Scalability** | Read-heavy **Result Publication Edge** (read-replica + cacheable signed payloads per `ADR-001`) engineered to sustain `50x` result-day read spikes without degrading OLTP write latency. | Synthetic peak result-day load test (`Locust`/`k6`). |
| `NFR-EXAM-003` | **Availability** | `>= 99.5%` baseline uptime; `>= 99.95%` target during exam application deadlines, hall-ticket windows, exam conduct days, and result publication windows (future production target). | Synthetic health telemetry & failover drills. |
| `NFR-EXAM-004` | **Reliability** | `100%` idempotent handling of duplicate exam applications, `MOD-05` fee webhooks, marks submissions, and `MOD-03` result syncs via transactional outbox + `Idempotency-Key`. | Duplicate-replay & crash-recovery integration tests. |
| `NFR-EXAM-005` | **Data Integrity** | Zero duplicate seats, zero unmarked candidates on signed-off sheets, zero unverified marks in published results, and immutable version lineage (`supersedes_result_id`). | PostgreSQL constraints + integration test suite. |
| `NFR-EXAM-006` | **Confidentiality** | Strict `Tier 4` isolation for unreleased marks, coded scripts, and exam incident reports—encrypted at rest (AES-256-GCM) and inaccessible to `RL-E15` (Sys Admin) or unauthorized staff. | Negative authorization & encryption-at-rest audit. |
| `NFR-EXAM-007` | **Privacy** | DPDP Act 2023 alignment: student-scoped result/hall-ticket access, zero marks/incident text in SMS/email bodies, and k-anonymity PII-stripped `MOD-18` exports. | Automated PII-leakage assertions in CI. |
| `NFR-EXAM-008` | **Security** | Default-deny RBAC + Centre/Dept/Faculty ABAC, mandatory MFA for `RL-E03`–`RL-E16`, programmatic SoD, TLS 1.3 + mTLS/HMAC inter-module links, and parameterized ORM queries. | Automated security/IDOR/SoD suite + `bandit`. |
| `NFR-EXAM-009` | **Accessibility** | UTF-8 bilingual (`en`/`gu`) support across notices/timetables, room accessibility allocation metadata (`FR-EXAM-023`), and WCAG 2.1 Level AA semantic readiness for future PWA. | UTF-8 & semantic contract validation. |
| `NFR-EXAM-010` | **Auditability** | `100%` of marks entries, verifications, moderations, publications, holds, and revisions recorded atomically in hash-chained append-only `exam_audit_logs`. | Hash-chain verification test (`TS-EXAM-014`). |
| `NFR-EXAM-011` | **Maintainability** | Modular monolith `exam` schema + typed internal interfaces, Alembic migrations, OpenAPI 3.1 contract checks, and Termux-compatible Python 3 + SQLite local test parity. | `project_validator.py` + `unittest`/`pytest` on Termux. |
| `NFR-EXAM-012` | **Interoperability** | Contract-first OpenAPI 3.1 + signed JSON event contracts with all 10 peer modules (`MOD-01`..`MOD-19`) with zero circular dependencies. | Consumer-driven contract tests. |
| `NFR-EXAM-013` | **Disaster Recovery** | Multi-zone standby architecture targeting `RPO <= 5 minutes` and `RTO <= 1 hour` during active examination and result-processing windows (production target). | Staged failover rehearsal. |
| `NFR-EXAM-014` | **Backup & Restoration** | Encrypted automated daily full backups + continuous WAL archiving with separate KMS custody (`MOD-19`) and quarterly verified restore drills prior to institutional use. | Automated staging restore drill verification. |

---

## 7. Workflow Specifications (17 Complete Workflows)

### 7.1 End-to-End Examination Lifecycle Diagram

```mermaid
flowchart TD
    A["WF-01/02/03: Session Creation, Schedule Conflict Check & CoE Approval"] --> B["WF-04/05: Student Exam Application & Multi-Gate Eligibility Validation"]
    B --> C{"Eligible & Fee Confirmed (MOD-05)?"}
    C -- "No: Ineligible / Fee Hold" --> D["Reason Codes Logged -> Exception (HOD/CoE) or Hold"]
    D -- "Exception Approved & Paid" --> E["WF-06: Confirmed Exam Registration"]
    C -- "Yes" --> E
    E --> F["WF-08/09/10: Centre Allocation, Seating Plan & Invigilator Roster"]
    F --> G["WF-07: Pre-Check & Verifiable Hall Ticket Publication"]
    G --> H["WF-11: Exam Conduct, Room Attendance & Confidential Incident Logging"]
    H --> I["WF-12/13: Blind/Internal Marks Entry & Four-Eyes Marks Verification"]
    I --> J["WF-14: Result Compilation, Missing-Marks Check & Grade Mapping"]
    J --> K["WF-15: CoE MFA Approval, Publication Lock & Signed Sync to MOD-03"]
    K --> L["WF-16: Reassessment / Rechecking / Answer-Book Request + MOD-05 Fee"]
    L --> M["WF-17: Independent Re-Evaluation, Revised Result Publish & MOD-03 Sync"]
```

### 7.2 Cross-Module Examination & Result Sync Sequence

```mermaid
sequenceDiagram
    participant Mod3 as MOD-03 Academic Mgmt
    participant Mod5 as MOD-05 Finance
    participant Mod4 as MOD-04 Examination Mgmt
    participant CoE as Controller (RL-E13)
    participant Mod13 as MOD-13 Notifications

    Mod3-->>Mod4: Sync Assessment Blueprints & Exam Eligibility Feed (incl. MOD-06 Attendance)
    Mod4->>Mod5: Create Exam Fee Demand (application_id)
    Mod5-->>Mod4: Signed Webhook Payment CONFIRMED
    Mod4->>Mod4: Confirm Registration -> Allocate Centre/Seat -> Publish Hall Ticket
    Mod4->>Mod4: Record Attendance -> Enter Marks -> Four-Eyes Verify -> Compile Batch
    CoE->>Mod4: Approve & Lock Result Publication (MFA + SoD Verified)
    Mod4->>Mod3: Push Signed Finalized Results (/api/v1/academic/results/sync)
    Mod3-->>Mod4: Idempotent Ack (MOD-03 computes SGPA/CGPA/Backlogs/Progression)
    Mod4->>Mod13: Dispatch Private Result-Published Portal Prompt (Zero Raw Marks)
```

### 7.3 Detailed Specifications for All 17 Mandatory Workflows

| WF ID & Name | Actors & Trigger | Preconditions | Main Flow | Alternative & Exception Handling | Approvals, Audit & Final State |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-EXAM-01`** Exam Session Creation | **Actors:** `RL-E07`, `RL-E06`. **Trigger:** Upcoming semester exam cycle. | Active `MOD-03` year & semester; `exam_types` configured. | 1. Create `exam_sessions` with dates & type. 2. Map target `MOD-03` programmes/courses. 3. Submit for approval. | **Alt:** Clone prior session template dates. **Exc:** Date inversion (`422`), invalid `MOD-03` semester (`404`). | **Approval:** Routed to `WF-EXAM-03`. **Audit:** `SESSION_CREATED`. **Final:** `DRAFT`. |
| **`WF-EXAM-02`** Exam Schedule Creation | **Actors:** `RL-E06`, `RL-E07`. **Trigger:** Session courses mapped. | Session `DRAFT`/`APPROVED`. | 1. Assign date, shift, duration, mode per course in `exam_schedules`. 2. Execute conflict detector (`FR-EXAM-018`). 3. Resolve collisions & submit. | **Alt:** Post-publication shift creates `exam_schedule_revisions`. **Exc:** Student/room conflict (`409 TIMETABLE_CONFLICT`). | **Approval:** `HOD` endorse → `CoE` approve. **Audit:** `SCHEDULE_CREATED`, `CONFLICT_CHECK_PASSED`. **Final:** `PENDING_APPROVAL`. |
| **`WF-EXAM-03`** Examination Approval | **Actors:** `RL-E13` (CoE), `RL-E14` (Registrar). **Trigger:** Session/schedule submitted. | Conflict-free draft session/schedule. | 1. `RL-E13` reviews session, rules & timetable with MFA. 2. `RL-E14` co-signs session policy. 3. System publishes timetable & opens applications. | **Alt:** Returned `REVISION_REQUIRED` with remarks. **Exc:** SoD self-approval (`403`), unresolved conflicts (`409`). | **Approval:** `CoE` + `Registrar` (MFA). **Audit:** `EXAM_APPROVED`, `TIMETABLE_PUBLISHED`. **Final:** `APPLICATIONS_OPEN`. |
| **`WF-EXAM-04`** Student Exam Application | **Actors:** `RL-E01`, `MOD-05`. **Trigger:** Student applies in open window. | Session `APPLICATIONS_OPEN`; active `MOD-03` enrollment. | 1. `RL-E01` selects regular/backlog courses. 2. System submits `exam_applications` (`Idempotency-Key`). 3. Triggers `WF-EXAM-05` & requests `MOD-05` fee demand. | **Alt:** Student edits/cancels before fee payment & cutoff. **Exc:** Closed window (`409`), duplicate app (`409`), non-backlog course (`422`). | **Approval:** Automated + `WF-EXAM-05`. **Audit:** `EXAM_APP_SUBMITTED`. **Final:** `SUBMITTED`. |
| **`WF-EXAM-05`** Eligibility Validation | **Actors:** System, `RL-E11`, `RL-E13`. **Trigger:** App submitted or pre-hall-ticket re-check. | `MOD-03` eligibility feed & `MOD-05` clearance available. | 1. Fetch `MOD-03` registration + `MOD-06` attendance eligibility & `MOD-05` fee clearance. 2. Evaluate configurable rules & backlog limits. 3. Record `exam_eligibility_assessments` with reason codes. | **Alt:** `INELIGIBLE` escalated via `HOD` → `CoE` exception (`CONDITIONALLY_ELIGIBLE`). **Exc:** Upstream timeout sets `PENDING_RECHECK`. | **Approval:** Automated (`HOD`+`CoE` for exceptions). **Audit:** `ELIGIBILITY_EVALUATED`. **Final:** `ELIGIBLE` / `INELIGIBLE`. |
| **`WF-EXAM-06`** Exam Registration Confirmation | **Actors:** System, `MOD-05`, `RL-E07`. **Trigger:** Signed `MOD-05` payment `CONFIRMED`. | Eligibility `ELIGIBLE` & `MOD-05` fee `CONFIRMED`. | 1. Verify HMAC & `Idempotency-Key`. 2. Lock `exam_registrations` per course & assign candidate exam ID. 3. Dispatch confirmation via `MOD-13`. | **Alt:** Late exception confirmed with `is_late_exception=TRUE`. **Exc:** Bad HMAC (`401`), reverted eligibility (`409`). | **Approval:** Automated on verified payment + eligibility. **Audit:** `EXAM_REG_CONFIRMED`. **Final:** `CONFIRMED`. |
| **`WF-EXAM-07`** Hall Ticket Generation | **Actors:** `RL-E07`, `RL-E13`, `RL-E01`. **Trigger:** Timetable, centres & seating locked. | Re-verified eligibility (`FR-EXAM-016`), locked seating. | 1. Generate `hall_tickets` with HMAC/SHA-256 verification token. 2. `RL-E13` publishes batch. 3. `RL-E01` downloads own ticket; `MOD-13` notifies cohort. | **Alt:** Reissue after schedule/centre change supersedes prior token. **Exc:** Eligibility revoked (`409`), IDOR attempt (`403`). | **Approval:** `CoE` publish. **Audit:** `HALL_TICKET_GENERATED`, `HALL_TICKET_PUBLISHED`. **Final:** `PUBLISHED`. |
| **`WF-EXAM-08`** Exam Centre Allocation | **Actors:** `RL-E06`, `RL-E07`, `RL-E13`. **Trigger:** Registration window closed. | Confirmed `exam_registrations` & available `exam_centres`. | 1. Group candidates by faculty/programme & accessibility needs. 2. Lock centre capacities transactionally & insert `centre_allocations`. 3. Approve allocation map. | **Alt:** Emergency reallocation updates affected tickets & alerts via `MOD-13`. **Exc:** Capacity exceeded (`409`). | **Approval:** `CoE` / `RL-E07`. **Audit:** `CENTRE_ALLOCATED`. **Final:** `ALLOCATED`. |
| **`WF-EXAM-09`** Seating Arrangement Generation | **Actors:** `RL-E06`, `RL-E08`. **Trigger:** Centre allocations finalized. | Approved `centre_allocations` & `exam_rooms`. | 1. Match accessible rooms first. 2. Assign unique `(schedule_id, room_id, seat_number)` in `seating_allocations`. 3. `RL-E08` locks seating plan. | **Alt:** Authorized single-seat swap logged with reason (`FR-EXAM-034`). **Exc:** Duplicate seat/student (`409`), unseated candidate blocks lock (`409`). | **Approval:** `Centre Admin` lock. **Audit:** `SEATING_GENERATED`, `SEATING_LOCKED`. **Final:** `LOCKED`. |
| **`WF-EXAM-10`** Invigilator Assignment | **Actors:** `RL-E06`, `RL-E08`, `RL-E09`. **Trigger:** Seating locked. | Active `exam_staff_profiles` synced from `MOD-07`. | 1. Assign invigilators per room/slot with slot-overlap & COI checks. 2. Notify staff via `MOD-13`. 3. Collect `RL-E09` confirmations. | **Alt:** Unconfirmed/absent staff swapped from reserve pool (`FR-EXAM-039`). **Exc:** Slot conflict (`409 DUTY_CONFLICT`). | **Approval:** `Centre Admin`. **Audit:** `INVIGILATOR_ASSIGNED`, `DUTY_CONFIRMED`. **Final:** `CONFIRMED`. |
| **`WF-EXAM-11`** Exam Attendance Recording | **Actors:** `RL-E09`, `RL-E08`. **Trigger:** Exam slot `IN_PROGRESS`. | Locked seating & assigned invigilator. | 1. `RL-E09` marks each seated student `PRESENT`/`ABSENT` in `exam_attendance_records`. 2. Files any `Tier 4` `exam_incident_reports` to `CoE`. 3. `RL-E08` certifies slot completion. | **Alt:** Emergency incident places `RESULT_WITHHELD` hold via `RL-E13`. **Exc:** Unassigned room (`403`), unmarked candidate blocks sign-off (`409`). | **Approval:** `Centre Admin` sign-off. **Audit:** `ATTENDANCE_RECORDED`, `CENTRE_SLOT_VERIFIED`. **Final:** `VERIFIED`. |
| **`WF-EXAM-12`** Marks Entry | **Actors:** `RL-E03` (Internal), `RL-E04` (External), `RL-E11` (HOD). **Trigger:** Conduct verified & scripts assigned. | `PRESENT` attendance; `MOD-03` assessment components synced. | 1. `RL-E03` enters internal/practical marks (locked by `RL-E11`). 2. `RL-E04` enters blind-coded external marks into `marks_entries`. 3. System computes SHA-256 hash & locks batch. | **Alt:** Clerical error before publication routed to `FR-EXAM-051` versioned correction. **Exc:** Marks `> max_marks` (`422`), marks for `ABSENT` (`422`). | **Approval:** `HOD` (Internal); routed to `WF-EXAM-13` (External). **Audit:** `MARKS_ENTERED`. **Final:** `SUBMITTED`. |
| **`WF-EXAM-13`** Marks Verification | **Actors:** `RL-E05` (Chief Examiner), `RL-E13`. **Trigger:** Marks batch `SUBMITTED`. | Submitted `marks_entries` batch. | 1. `RL-E05` (different actor from `RL-E03`/`RL-E04`) audits batch & records `marks_verifications`. 2. If authorized moderation applies, submits `marks_moderations` to `RL-E13`. | **Alt:** Discrepancy returns batch to evaluator with logged remarks. **Exc:** Self-verification blocked (`403 SOD_VIOLATION`). | **Approval:** `Chief Examiner` (+ `CoE` if moderated). **Audit:** `MARKS_VERIFIED`, `MARKS_MODERATED`. **Final:** `VERIFIED`. |
| **`WF-EXAM-14`** Result Processing | **Actors:** `RL-E07`, System. **Trigger:** All course marks batches `VERIFIED`. | Verified marks + active `MOD-03` `grading_rule_sets` ref. | 1. `RL-E07` runs `result_compilation_batches`. 2. System runs missing-marks & attendance-reconciliation checks. 3. Maps totals to course grade/pass/fail/withheld in `result_records` (`DRAFT`). | **Alt:** Incident-flagged students auto-marked `WITHHELD` without blocking clean cohort. **Exc:** Missing verified marks blocks batch (`409 MISSING_MARKS`). | **Approval:** Routed to `WF-EXAM-15`. **Audit:** `RESULT_COMPILED`. **Final:** `VALIDATED_FOR_PUBLICATION`. |
| **`WF-EXAM-15`** Result Approval & Publication | **Actors:** `RL-E13` (CoE), `MOD-03`, `MOD-13`, `MOD-18`. **Trigger:** Batch `VALIDATED`. | Validated compilation batch. | 1. `RL-E13` reviews summary & signs publication with MFA (`SoD != RL-E07`). 2. Seals `result_publications` (`publication_sha256`). 3. Pushes signed results to `MOD-03`, alerts to `MOD-13`, anonymized stats to `MOD-18`. | **Alt:** Staged publication per programme/semester. **Exc:** SoD violation (`403`), `MOD-03` sync retried via outbox. | **Approval:** `Controller of Examinations` (MFA). **Audit:** `RESULT_PUBLISHED`, `MOD03_RESULT_SYNCED`. **Final:** `PUBLISHED` (immutable). |
| **`WF-EXAM-16`** Reassessment Application | **Actors:** `RL-E01`, `MOD-05`, `RL-E07`. **Trigger:** Student requests rechecking/reassessment/inspection/copy. | Result `PUBLISHED`; post-result window open. | 1. `RL-E01` submits `reassessment_applications`. 2. Pays fee via `MOD-05`. 3. Upon payment confirmation, `RL-E07`/`RL-E05` assigns independent examiner (`!= original`) or inspection slot. | **Alt:** No-change outcome closes application cleanly with notice. **Exc:** Window closed (`409`), original examiner assigned (`403`). | **Approval:** `RL-E05`/`RL-E07` assignment. **Audit:** `REASSESSMENT_SUBMITTED`, `INDEPENDENT_EXAMINER_ASSIGNED`. **Final:** `UNDER_REEVALUATION`. |
| **`WF-EXAM-17`** Revised Result Publication | **Actors:** `RL-E04` (Re-eval), `RL-E05`, `RL-E13`, `MOD-03`. **Trigger:** Verified marks change from `WF-EXAM-16` or `FR-EXAM-067`. | Verified re-evaluation exceeding configured change threshold. | 1. Append `result_revisions` (`supersedes_result_id`, `version_no + 1`). 2. `RL-E05` verifies & `RL-E13` approves with MFA. 3. Push signed revision event to `MOD-03` & notify `RL-E01` via `MOD-13`. | **Alt:** Clerical post-publication correction requires `CoE` + `Registrar` co-sign. **Exc:** Attempt to overwrite prior row blocked (`403`). | **Approval:** `Chief Examiner` + `CoE` (MFA). **Audit:** `RESULT_REVISED`, `MOD03_REVISION_SYNCED`. **Final:** `PUBLISHED_REVISED`. |

---

## 8. Database Architecture (`exam` Schema — 28 Conceptual Entities)

Aligned with [Database Strategy](../04_DATABASE/DATABASE_STRATEGY.md), `MOD-04` owns PostgreSQL `15+` logical schema **`exam`** (with SQLite `3.35+` prototype parity via SQLAlchemy/Alembic). All primary keys are **UUIDv7/UUIDv4** surrogates; `ON DELETE RESTRICT` is enforced globally; zero physical deletes of examination records are permitted.

### 8.1 Entity Relationship Diagram

```mermaid
erDiagram
    EXAM_TYPES ||--o{ EXAM_SESSIONS : classifies
    EXAM_SESSIONS ||--o{ EXAM_SCHEDULES : defines
    EXAM_SCHEDULES ||--o{ EXAM_SCHEDULE_REVISIONS : tracks
    EXAM_SESSIONS ||--o{ EXAM_APPLICATIONS : receives
    EXAM_APPLICATIONS ||--o{ EXAM_REGISTRATIONS : confirms
    EXAM_APPLICATIONS ||--o{ EXAM_ELIGIBILITY_ASSESSMENTS : evaluates
    EXAM_CENTRES ||--o{ EXAM_VENUES : contains
    EXAM_VENUES ||--o{ EXAM_ROOMS : houses
    EXAM_CENTRES ||--o{ CENTRE_ALLOCATIONS : hosts
    EXAM_REGISTRATIONS ||--o{ CENTRE_ALLOCATIONS : assigned_to
    EXAM_REGISTRATIONS ||--o{ SEATING_ALLOCATIONS : seated_at
    EXAM_ROOMS ||--o{ SEATING_ALLOCATIONS : seats
    EXAM_REGISTRATIONS ||--o{ HALL_TICKETS : issues
    EXAM_STAFF_PROFILES ||--o{ INVIGILATOR_ASSIGNMENTS : staffs
    EXAM_ROOMS ||--o{ INVIGILATOR_ASSIGNMENTS : monitored_by
    EXAM_SCHEDULES ||--o{ EXAM_SESSION_CONDUCT_LOGS : tracks
    EXAM_REGISTRATIONS ||--o{ EXAM_ATTENDANCE_RECORDS : records
    EXAM_REGISTRATIONS ||--o{ EXAM_INCIDENT_REPORTS : flags
    ASSESSMENT_COMPONENTS ||--o{ MARKS_ENTRIES : structures
    EXAM_REGISTRATIONS ||--o{ MARKS_ENTRIES : scored_in
    MARKS_ENTRIES ||--o{ MARKS_VERIFICATIONS : verified_by
    MARKS_ENTRIES ||--o{ MARKS_MODERATIONS : moderated_by
    RESULT_COMPILATION_BATCHES ||--o{ RESULT_RECORDS : compiles
    RESULT_PUBLICATIONS ||--o{ RESULT_RECORDS : publishes
    RESULT_RECORDS ||--o{ REASSESSMENT_APPLICATIONS : challenged_by
    RESULT_RECORDS ||--o{ RESULT_REVISIONS : superseded_by
```

### 8.2 Conceptual Entity Catalog (28 Entities)

| # | Entity Name (`exam.*`) | Purpose | Primary Key | Foreign Keys | Important Attributes | Data Ownership | Sensitive Tier | Retention Policy |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `exam_types` | Configurable exam categories (Regular/Supp/Backlog/Viva). | `exam_type_id` (UUID) | — | `type_code` (UNIQUE), `type_name`, `rule_flags_json`, `is_active` | `MOD-04` | `Tier 1 Public` | Permanent. |
| 2 | `exam_sessions` | Master exam session windows & approvals. | `exam_session_id` (UUID) | `exam_type_id`, `academic_year_ref_id`, `semester_ref_id` (`MOD-03`), `approved_by_user_id` | `session_code` (UNIQUE), `app_open_at`, `app_close_at`, `late_fee_close_at`, `status` | `MOD-04` | `Tier 1 Public` | Permanent archive. |
| 3 | `exam_schedules` | Course-wise exam timetable slots. | `exam_schedule_id` (UUID) | `exam_session_id`, `course_offering_ref_id` (`MOD-03`) | `exam_date`, `shift_code`, `starts_at`, `ends_at`, `exam_mode`, `version_no`, `status` | `MOD-04` | `Tier 2` (Draft) / `Tier 1` (Pub) | Permanent archive. |
| 4 | `exam_schedule_revisions` | Immutable timetable modification history. | `revision_id` (UUID) | `exam_schedule_id`, `approved_by_user_id` | `prior_version_no`, `new_version_no`, `prior_starts_at`, `new_starts_at`, `change_reason`, `revised_at` | `MOD-04` | `Tier 1 Public` (after publish) | Permanent archive. |
| 5 | `exam_applications` | Student exam application header & fee ref. | `exam_application_id` (UUID) | `exam_session_id`, `student_identity_ref` (`MOD-01`), `enrollment_ref_id` (`MOD-03`) | `application_number` (UNIQUE), `mod05_fee_demand_id`, `fee_status`, `is_late_exception`, `status`, `submitted_at` | `MOD-04` | `Tier 3 Confidential` | Statutory retention. |
| 6 | `exam_registrations` | Confirmed per-course exam candidate registration. | `exam_registration_id` (UUID) | `exam_application_id`, `course_reg_ref_id` (`MOD-03`), `exam_schedule_id` | `candidate_exam_code` (UNIQUE per session), `registration_category`, `result_hold_flag`, `status` | `MOD-04` | `Tier 3 Confidential` | Permanent exam record. |
| 7 | `exam_eligibility_assessments` | Multi-gate eligibility evaluations & exceptions. | `assessment_id` (UUID) | `exam_application_id`, `exception_approved_by` (nullable) | `mod03_feed_ref`, `mod05_clearance_status`, `verdict`, `reason_codes_json`, `exception_justification`, `assessed_at` | `MOD-04` | `Tier 3 Confidential` | Permanent audit trail. |
| 8 | `exam_centres` | Master examination centre registry. | `exam_centre_id` (UUID) | `faculty_ref_id` (`MOD-08`, nullable), `centre_admin_user_id` | `centre_code` (UNIQUE), `centre_name`, `address_text`, `total_capacity`, `is_active` | `MOD-04` | `Tier 1`/`Tier 2` | Permanent archive. |
| 9 | `exam_venues` | Buildings/wings within an exam centre. | `exam_venue_id` (UUID) | `exam_centre_id` | `venue_code`, `venue_name`, `has_ramp_access`, `is_active` | `MOD-04` | `Tier 2 Internal` | Permanent archive. |
| 10 | `exam_rooms` | Individual exam halls/rooms & accessibility specs. | `exam_room_id` (UUID) | `exam_venue_id` | `room_code`, `exam_seat_capacity`, `is_ground_floor`, `wheelchair_accessible`, `scribe_room_capable` | `MOD-04` | `Tier 2 Internal` | Permanent archive. |
| 11 | `centre_allocations` | Maps confirmed candidates to exam centres. | `centre_allocation_id` (UUID) | `exam_session_id`, `exam_registration_id`, `exam_centre_id` | `allocation_status`, `reallocation_reason`, `allocated_at` | `MOD-04` | `Tier 3 Confidential` | Session archive. |
| 12 | `seating_allocations` | Unique room & seat assignment per exam slot. | `seating_allocation_id` (UUID) | `exam_schedule_id`, `exam_registration_id`, `exam_room_id` | `seat_number`, `accessibility_matched`, `status`, `locked_at` | `MOD-04` | `Tier 3 Confidential` | Session archive. |
| 13 | `hall_tickets` | Versioned verifiable student admit cards. | `hall_ticket_id` (UUID) | `exam_session_id`, `exam_registration_id` | `ticket_number` (UNIQUE), `version_no`, `verification_hash`, `status` (`GENERATED`/`PUBLISHED`/`SUPERSEDED`/`REVOKED`), `reissue_reason`, `published_at` | `MOD-04` | `Tier 3 Confidential` | Statutory retention. |
| 14 | `exam_staff_profiles` | Duty-eligible exam staff synced from `MOD-07`. | `exam_staff_id` (UUID) | `staff_user_id` (`MOD-01`/`MOD-07`, UNIQUE), `department_ref_id` (`MOD-08`) | `eligible_roles_json`, `is_active`, `synced_at` | `MOD-04` (Ref to `MOD-07`) | `Tier 2 Internal` | Active + archive. |
| 15 | `invigilator_assignments` | Room/slot invigilation duty roster & status. | `assignment_id` (UUID) | `exam_schedule_id`, `exam_room_id`, `exam_staff_id` | `duty_role`, `confirmation_status`, `check_in_at`, `check_out_at`, `replaced_by_assignment_id` | `MOD-04` | `Tier 2 Internal` | Session archive. |
| 16 | `exam_session_conduct_logs` | Centre-level slot conduct & completion sign-off. | `conduct_log_id` (UUID) | `exam_schedule_id`, `exam_centre_id`, `certified_by_user_id` | `conduct_status`, `total_seated`, `total_present`, `total_absent`, `incident_count`, `summary_sha256`, `certified_at` | `MOD-04` | `Tier 2 Internal` | Permanent archive. |
| 17 | `exam_attendance_records` | Candidate presence/absence per exam slot. | `exam_attendance_id` (UUID) | `exam_schedule_id`, `exam_registration_id`, `recorded_by_staff_id` | `attendance_status` (`PRESENT`/`ABSENT`), `answer_book_barcode_hash` (nullable), `recorded_at` | `MOD-04` | `Tier 3 Confidential` | Permanent exam record. |
| 18 | `exam_incident_reports` | Segregated confidential irregularity/UFM logs. | `incident_id` (UUID) | `exam_schedule_id`, `exam_registration_id`, `reported_by_user_id`, `adjudicated_by_user_id` | `incident_category`, `encrypted_details_blob`, `evidence_sha256`, `hold_applied`, `adjudication_status`, `reported_at` | `MOD-04` | **`Tier 4 Restricted`** (AES-256-GCM; hidden from student APIs) | Statutory legal retention. |
| 19 | `assessment_components` | Synced `MOD-03` course assessment blueprints. | `component_id` (UUID) | `exam_session_id`, `course_offering_ref_id` (`MOD-03`) | `component_type` (`INTERNAL`/`THEORY`/`PRACTICAL`/`VIVA`), `max_marks`, `weight_pct`, `min_pass_rule_ref` | `MOD-03` (Synced to `MOD-04`) | `Tier 1`/`Tier 2` | Permanent archive. |
| 20 | `marks_entries` | Versioned internal/external/practical marks. | `marks_entry_id` (UUID) | `exam_registration_id`, `component_id`, `entered_by_user_id`, `supersedes_entry_id` | `dummy_script_code`, `raw_marks_enc`, `entry_status`, `entry_sha256`, `entered_at` | `MOD-04` | **`Tier 4 Restricted`** (until publication) | Permanent immutable archive. |
| 21 | `marks_verifications` | Four-eyes independent marks verification log. | `verification_id` (UUID) | `marks_entry_id`, `verified_by_user_id` | `verdict` (`VERIFIED`/`RETURNED`), `remarks`, `verified_at` | `MOD-04` | `Tier 4` (unpub) / `Tier 3` | Permanent archive. |
| 22 | `marks_moderations` | Authorized moderation adjustments & sign-off. | `moderation_id` (UUID) | `marks_entry_id`, `proposed_by_user_id`, `approved_by_user_id` | `original_marks`, `moderated_marks`, `moderation_rule_ref`, `justification`, `approved_at` | `MOD-04` | `Tier 4` (unpub) / `Tier 3` | Permanent archive. |
| 23 | `result_compilation_batches` | Pre-publication validation & missing-marks batch. | `compilation_batch_id` (UUID) | `exam_session_id`, `programme_ref_id` (`MOD-03`), `compiled_by_user_id` | `total_candidates`, `missing_marks_count`, `withheld_count`, `batch_status`, `compiled_at` | `MOD-04` | `Tier 4` (unpub) | Permanent archive. |
| 24 | `result_records` | Compiled & published course-level exam results. | `result_record_id` (UUID) | `compilation_batch_id`, `publication_id`, `exam_registration_id`, `grading_rule_ref_id` (`MOD-03`) | `total_marks`, `grade_code`, `grade_points`, `result_status` (`PASS`/`FAIL`/`ABSENT`/`WITHHELD`), `version_no`, `result_sha256`, `mod03_sync_status` | `MOD-04` (Synced to `MOD-03`) | `Tier 4` (Draft) / `Tier 3` (Published) | Permanent transcript-linked archive. |
| 25 | `result_publications` | Controller-sealed publication headers & digests. | `publication_id` (UUID) | `exam_session_id`, `compilation_batch_id`, `published_by_user_id` | `publication_code` (UNIQUE), `version_no`, `publication_sha256`, `published_at` | `MOD-04` | `Tier 1` (Meta) | Permanent archive. |
| 26 | `reassessment_applications` | Rechecking, reassessment & answer-book requests. | `reassessment_id` (UUID) | `result_record_id`, `student_identity_ref` (`MOD-01`), `assigned_examiner_id` | `service_type` (`RECHECKING`/`REASSESSMENT`/`INSPECTION`/`CERTIFIED_COPY`), `mod05_fee_demand_id`, `fee_status`, `status`, `submitted_at` | `MOD-04` | `Tier 3 Confidential` | Statutory retention. |
| 27 | `result_revisions` | Immutable post-publication result revision lineage. | `result_revision_id` (UUID) | `supersedes_result_id`, `new_result_record_id`, `reassessment_id` (nullable), `approved_by_user_id` | `revision_reason_type`, `justification`, `co_approved_by_user_id` (nullable), `mod03_sync_status`, `published_at` | `MOD-04` | `Tier 3 Confidential` | Permanent archive. |
| 28 | `exam_audit_logs` | Append-only, hash-chained exam security trail. | `audit_id` (UUID) | `actor_user_id` (`MOD-01`) | `actor_role`, `action_type`, `entity_type`, `entity_id`, `before_hash`, `after_hash`, `prev_log_sha256`, `log_sha256`, `correlation_id`, `occurred_at` | `MOD-04` (Shipped to `MOD-19`) | `Tier 2` Restricted Read | Permanent immutable archive. |

### 8.3 Constraints, Indexing, Transactions, Versioning & Migration

1. **Database Constraints:** `UNIQUE (exam_schedule_id, room_id, seat_number)` and `UNIQUE (exam_schedule_id, exam_registration_id)` guarantee zero duplicate seats; `CHECK (raw_marks >= 0)` and `CHECK (ends_at > starts_at)`; `ON DELETE RESTRICT` globally; `UPDATE`/`DELETE` revoked on `exam_audit_logs` and published `result_records`.
2. **Indexing Recommendations:** Composite B-Tree on `exam_registrations (exam_session_id, status)`, `seating_allocations (exam_schedule_id, exam_room_id)`, `marks_entries (component_id, entry_status)`, `result_records (exam_registration_id, version_no DESC)`; partial index on `reassessment_applications (status) WHERE status != 'CLOSED'`.
3. **Transaction Integrity & Versioning:** Centre/seating capacity locks use `SELECT ... FOR UPDATE`; result publication seals `result_publications`, updates `result_records`, writes `exam_audit_logs`, and inserts the `MOD-03` outbox event in a single ACID transaction. All revisions append versioned rows (`supersedes_entry_id`, `supersedes_result_id`) without overwriting history.
4. **Migrations:** Managed strictly via versioned **Alembic** scripts with SQLite (`PRAGMA foreign_keys = ON`) local Termux parity and PostgreSQL 15+ CI verification.

---

## 9. API Architecture (34 Conceptual REST Endpoints)

> **Specification Notice:** All 34 endpoints below are **conceptual prototype specifications (`E4`)** under `/api/v1/exam/*` following Foundation `API_ARCHITECTURE.md` (RFC 9457 Problem Details, `Idempotency-Key`, OAuth 2.0/OIDC JWT + MFA enforcement via `MOD-19`). None exist at MSUB.

| # | Method | Endpoint Path | Purpose | Authorized Roles | Request / Response Summary | Validation & Error Codes | Related Entities & Audit |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/exam/types` | Configure exam type & rule flags. | `RL-E07`, `RL-E13` | Req: `type_code`, `type_name`, `rule_flags_json`. Res: `exam_type_id`. | Unique code; `403`, `409`, `422`. | `exam_types`; Audit `EXAM_TYPE_CREATED`. |
| 2 | `GET` | `/api/v1/exam/sessions` | List exam sessions & active windows. | Public (Pub), Staff | Query: `academic_year_id`, `status`. Res: `{data: sessions[], meta}`. | Drafts hidden from public; `400`. | `exam_sessions`. |
| 3 | `POST` | `/api/v1/exam/sessions` | Create draft exam session & course mappings. | `RL-E06`, `RL-E07` | Req: `exam_type_id`, `semester_ref_id`, dates, `offering_ids[]`. Res: `exam_session_id`. | `app_close_at > app_open_at`; `403`, `422`. | `exam_sessions`; Audit `SESSION_CREATED`. |
| 4 | `POST` | `/api/v1/exam/sessions/{session_id}/approve` | Approve & open exam session (MFA + SoD). | `RL-E13`, `RL-E14` | Req: `decision`, `remarks`. Res: updated `status`. | SoD `approver != creator`; `403`, `409`. | `exam_sessions`; Audit `SESSION_APPROVED`. |
| 5 | `POST` | `/api/v1/exam/applications` | Submit student course-wise exam application. | `RL-E01` | Header: `Idempotency-Key`. Req: `exam_session_id`, `course_reg_ids[]`. Res: `exam_application_id`, `mod05_fee_demand_id`. | Window open; no duplicate app; `409`, `422`. | `exam_applications`; Audit `APP_SUBMITTED`. |
| 6 | `PATCH` | `/api/v1/exam/applications/{app_id}` | Modify or cancel unconfirmed exam application. | `RL-E01` | Req: `course_reg_ids[]` or `action: CANCEL`. Res: updated app. | Before fee confirm & cutoff; `403`, `409`. | `exam_applications`; Audit `APP_MODIFIED`. |
| 7 | `GET` | `/api/v1/exam/applications/{app_id}` | View exam application & eligibility status. | `RL-E01 (S)`, `RL-E06`, `RL-E07`, `RL-E16` | Res: app details, `eligibility_assessment`, `fee_status`. | Strict owner/scope ABAC; `403`, `404`. | `exam_applications`, `exam_eligibility_assessments`. |
| 8 | `POST` | `/api/v1/exam/applications/{app_id}/evaluate-eligibility` | Execute multi-gate eligibility check. | System, `RL-E06`, `RL-E07` | Res: `verdict`, `reason_codes[]`. | Calls `MOD-03` feed & `MOD-05`; `422`, `503`. | `exam_eligibility_assessments`; Audit `ELIGIBILITY_EVALUATED`. |
| 9 | `POST` | `/api/v1/exam/eligibility/{assessment_id}/exception` | Recommend or approve eligibility exception. | `RL-E11` (Rec), `RL-E13` (App) | Req: `action`, `justification`, `condonation_ref`. Res: updated verdict. | SoD; MFA + reason mandatory; `403`, `422`. | `exam_eligibility_assessments`; Audit `ELIGIBILITY_EXCEPTION`. |
| 10 | `POST` | `/api/v1/exam/payments/webhook` | Receive signed exam/reassessment fee confirmation. | `MOD-05` Service Principal | Header: `X-Signature-HMAC`, `Idempotency-Key`. Req: `fee_demand_id`, `status`. Res: `ack: true`. | HMAC & replay check; triggers registration confirm; `401`, `409`. | `exam_applications`, `exam_registrations`, `reassessment_applications`; Audit `FEE_CONFIRMED`. |
| 11 | `POST` | `/api/v1/exam/sessions/{session_id}/schedules` | Create course-wise exam timetable slots. | `RL-E06`, `RL-E07` | Req: `schedules[]` (`offering_id`, `date`, `shift`, `starts_at`, `ends_at`, `mode`). Res: `schedule_ids[]`. | Date bounds valid; `403`, `422`. | `exam_schedules`; Audit `SCHEDULE_CREATED`. |
| 12 | `POST` | `/api/v1/exam/sessions/{session_id}/schedules/check-conflicts` | Run student/room/centre conflict detection. | `RL-E06`, `RL-E07` | Res: `conflict_count`, `conflicts[]`. | Read-only check across registrations & rooms; `403`. | `exam_schedules`, `exam_registrations`. |
| 13 | `POST` | `/api/v1/exam/sessions/{session_id}/schedules/publish` | Approve & publish conflict-free timetable. | `RL-E13` | Req: `approval_remarks`. Res: `status: PUBLISHED`, `timetable_sha256`. | Zero critical conflicts; SoD + MFA; `403`, `409`. | `exam_schedules`; Audit `TIMETABLE_PUBLISHED`. |
| 14 | `PATCH` | `/api/v1/exam/schedules/{schedule_id}` | Revise published exam slot with reason. | `RL-E07`, `RL-E13` | Req: `new_starts_at`, `new_ends_at`, `change_reason`. Res: `revision_id`. | Re-runs conflict check; triggers `MOD-13`; `409`, `422`. | `exam_schedules`, `exam_schedule_revisions`; Audit `SCHEDULE_REVISED`. |
| 15 | `GET` | `/api/v1/exam/timetables` | Query published examination timetables. | Public, All Roles | Query: `session_id`, `programme_id`, `date`. Res: `{data: schedules[], meta}`. | Drafts hidden; `400`. | `exam_schedules`. |
| 16 | `POST` | `/api/v1/exam/centres` | Register exam centre, venues & rooms. | `RL-E07`, `RL-E08` | Req: `centre_code`, `venues[]`, `rooms[]` (incl. accessibility). Res: `exam_centre_id`. | Unique codes; positive capacities; `409`, `422`. | `exam_centres`, `exam_venues`, `exam_rooms`; Audit `CENTRE_CREATED`. |
| 17 | `POST` | `/api/v1/exam/sessions/{session_id}/centre-allocations` | Allocate confirmed candidates to exam centres. | `RL-E06`, `RL-E07`, `RL-E13` | Header: `Idempotency-Key`. Res: `allocated_count`, `centre_summary[]`. | Transactional capacity check; `409`. | `centre_allocations`; Audit `CENTRE_ALLOCATED`. |
| 18 | `POST` | `/api/v1/exam/schedules/{schedule_id}/seating/generate` | Generate & validate room-wise seating plan. | `RL-E06`, `RL-E08` | Header: `Idempotency-Key`. Req: `pattern_type`. Res: `seated_count`, `rooms_used`. | Accessibility first; unique seat invariants; `409`. | `seating_allocations`; Audit `SEATING_GENERATED`. |
| 19 | `POST` | `/api/v1/exam/schedules/{schedule_id}/seating/lock` | Lock seating plan for exam conduct & hall tickets. | `RL-E08`, `RL-E07` | Res: `status: LOCKED`. | Zero unseated candidates; `409`. | `seating_allocations`; Audit `SEATING_LOCKED`. |
| 20 | `POST` | `/api/v1/exam/sessions/{session_id}/hall-tickets/generate` | Generate & optionally publish hall tickets. | `RL-E07` (Gen), `RL-E13` (Pub) | Header: `Idempotency-Key`. Res: `generated_count`, `blocked_ineligible_count`. | Pre-check eligibility (`FR-EXAM-016`) + locked seating; `409`. | `hall_tickets`; Audit `HALL_TICKETS_GENERATED`. |
| 21 | `GET` | `/api/v1/exam/hall-tickets/{ticket_id}` | Download own published hall ticket payload. | `RL-E01 (S)`, `RL-E07`, `RL-E08 (S)` | Res: ticket metadata, courses, centre/seat, `verification_hash`. | Own-student ABAC; status `PUBLISHED`; `403`, `404`. | `hall_tickets`; Audit `HALL_TICKET_DOWNLOADED`. |
| 22 | `POST` | `/api/v1/exam/hall-tickets/{ticket_id}/reissue` | Reissue or revoke a hall ticket. | `RL-E07` (Reissue), `RL-E13` (Revoke) | Req: `action` (`REISSUE`/`REVOKE`), `reason`. Res: `new_version_no`, `status`. | Invalidates prior token; reason required; `403`, `422`. | `hall_tickets`; Audit `HALL_TICKET_REISSUED`. |
| 23 | `POST` | `/api/v1/exam/hall-tickets/verify` | Verify hall ticket authenticity at exam centre. | `RL-E08`, `RL-E09` | Req: `ticket_number`, `verification_hash`. Res: `valid`, `status`, `room_code`, `seat_number`. | Centre/slot scoped; flags `REVOKED`/`SUPERSEDED`; `403`. | `hall_tickets`, `seating_allocations`. |
| 24 | `POST` | `/api/v1/exam/schedules/{schedule_id}/invigilators` | Assign invigilators with slot-conflict checks. | `RL-E06`, `RL-E08` | Req: `assignments[]` (`room_id`, `exam_staff_id`, `duty_role`). Res: `assignment_ids[]`. | Reject slot overlap & inactive staff; `409`, `422`. | `invigilator_assignments`; Audit `INVIGILATOR_ASSIGNED`. |
| 25 | `POST` | `/api/v1/exam/schedules/{schedule_id}/attendance` | Record room-wise candidate exam attendance. | `RL-E09 (Slot)`, `RL-E08 (Centre)` | Req: `room_id`, `records[]` (`exam_registration_id`, `status`). Res: `recorded_count`. | Assigned room/slot only; slot `IN_PROGRESS`; `403`, `409`. | `exam_attendance_records`; Audit `ATTENDANCE_RECORDED`. |
| 26 | `POST` | `/api/v1/exam/schedules/{schedule_id}/incidents` | File `Tier 4` confidential exam incident report. | `RL-E09 (Slot)`, `RL-E08 (Centre)` | Req: `exam_registration_id`, `incident_category`, `details`, `evidence_sha256`. Res: `incident_id`. | Encrypted write-once; strictly hidden from student APIs; `403`, `422`. | `exam_incident_reports`; Audit `INCIDENT_REPORTED`. |
| 27 | `POST` | `/api/v1/exam/schedules/{schedule_id}/conduct/certify` | Certify centre slot completion & lock attendance. | `RL-E08 (Centre)` | Req: `centre_id`, `remarks`. Res: `conduct_status: VERIFIED`, `summary_sha256`. | Zero unmarked seated candidates; `409`. | `exam_session_conduct_logs`; Audit `CENTRE_CERTIFIED`. |
| 28 | `POST` | `/api/v1/exam/marks/entries` | Submit internal, practical, or blind external marks. | `RL-E03 (Int)`, `RL-E04 (Ext)` | Header: `Idempotency-Key`. Req: `component_id`, `entries[]` (`dummy_script_code`/`reg_id`, `marks`). Res: `batch_hash`. | `0 <= marks <= max_marks`; candidate `PRESENT`; `403`, `422`. | `marks_entries`; Audit `MARKS_ENTERED`. |
| 29 | `POST` | `/api/v1/exam/marks/verifications` | Execute four-eyes verification or moderation request. | `RL-E05`, `RL-E11 (Int)`, `RL-E13 (Mod)` | Req: `marks_entry_ids[]`, `verdict`, `moderation_payload` (opt). Res: `verified_count`. | Strict SoD (`verifier != enterer`); MFA; `403`, `422`. | `marks_verifications`, `marks_moderations`; Audit `MARKS_VERIFIED`. |
| 30 | `POST` | `/api/v1/exam/results/compile` | Compile verified marks & detect missing entries. | `RL-E07` | Header: `Idempotency-Key`. Req: `exam_session_id`, `programme_ref_id`. Res: `compilation_batch_id`, `missing_marks_count`. | Blocks finalization on missing verified marks; `409`. | `result_compilation_batches`, `result_records`; Audit `RESULT_COMPILED`. |
| 31 | `POST` | `/api/v1/exam/results/publish` | Approve & publish results + emit `MOD-03` sync. | `RL-E13` | Header: `Idempotency-Key`. Req: `compilation_batch_id`, `remarks`. Res: `publication_code`, `publication_sha256`. | MFA + SoD (`!= RL-E07`); seals records immutable; `403`, `409`. | `result_publications`, `result_records`; Audit `RESULT_PUBLISHED`. |
| 32 | `GET` | `/api/v1/exam/results/me` | Retrieve authenticated student's published results. | `RL-E01` | Query: `exam_session_id`. Res: `{data: results[]}` (neutral `WITHHELD` if held). | Own-student ABAC; published only; read-replica route; `403`. | `result_records`. |
| 33 | `POST` | `/api/v1/exam/reassessments` | Submit rechecking/reassessment/answer-book request. | `RL-E01` | Header: `Idempotency-Key`. Req: `result_record_id`, `service_type`. Res: `reassessment_id`, `mod05_fee_demand_id`. | Within post-result window; no duplicate request; `409`, `422`. | `reassessment_applications`; Audit `REASSESSMENT_SUBMITTED`. |
| 34 | `POST` | `/api/v1/exam/reassessments/{id}/publish-revision` | Approve & publish revised result + sync `MOD-03`. | `RL-E13` (+ `RL-E14` if clerical) | Header: `Idempotency-Key`. Req: `new_marks`, `justification`. Res: `result_revision_id`, `new_version_no`. | MFA + SoD; appends immutable revision (`supersedes_result_id`); `403`, `409`. | `result_revisions`, `result_records`; Audit `RESULT_REVISED`. |

---

## 10. Module Integration Contracts (10 Contracts)

### 10.1 Strict Responsibility Boundary: `MOD-03` vs. `MOD-04`

| Domain Responsibility | Authoritative Owner | Integration Rule |
| :--- | :---: | :--- |
| Programmes, Courses, Semesters, Curricula, Academic Registration, Assessment Blueprints, Credit Records, **SGPA**, **CGPA**, Backlogs, Academic Progression & Consolidated Transcripts | **`MOD-03` Academic Management** | `MOD-04` reads blueprints & eligibility feeds; never computes SGPA/CGPA or mutates `academic.*` tables. |
| Exam Sessions, Exam Applications/Registrations, Exam Timetables, Centres, Seating, Hall Tickets, Invigilation, Exam Conduct/Incidents, Marks Entry/Verification/Moderation, Course Result Compilation/Publication & Reassessment | **`MOD-04` Examination Management** | `MOD-03` consumes signed finalized/revised course results (`/api/v1/academic/results/sync`) to compute progression. |

### 10.2 Inter-Module Contract Matrix (10 Modules)

| # | Source → Destination | Data Exchanged | Trigger | Validation & Failure Handling | Ownership & Security |
| :-: | :--- | :--- | :--- | :--- | :--- |
| 1 | **`MOD-01` (Foundation & Core) ↔ `MOD-04`** | Inbound: OIDC/JWT claims, MFA status, active `student_identity_ref`, `prn`, staff UUIDs. | Every request; hall ticket & staff binding. | Fail-closed (`401`/`403`) on IdP outage. | `MOD-01` owns identity & PRN; TLS 1.3 + JWT verification. |
| 2 | **`MOD-02` (Admission) → `MOD-04`** | Read-only verification of entrance/admission category or accessibility accommodation consent flags (via `MOD-01`/`MOD-03` ref). | Accessibility room matching (`FR-EXAM-023`). | Non-blocking fallback to standard room if unflagged. | `MOD-02` owns admission intake; zero duplication in `MOD-04`. |
| 3 | **`MOD-03` (Academic) ↔ `MOD-04`** | Inbound: Exam eligibility feed, `course_assessment_blueprints`, `grading_rule_sets` ref, open backlogs. Outbound: Signed finalized & revised course results (`mod04_result_ref`, `supersedes_result_id`). | Eligibility eval (in); Result/revision publish (out). | Signed mTLS + HMAC + `Idempotency-Key`; transactional outbox retry. | Strict boundary per Section 10.1; zero circular DB writes. |
| 4 | **`MOD-05` (Finance) ↔ `MOD-04`** | Outbound: Exam & reassessment fee demands (`application_id`, `fee_type`). Inbound: Signed payment confirmation webhooks & semester fee-clearance queries. | Exam/reassessment app submit; eligibility check. | HMAC + replay check + periodic reconciliation poll; never bypass holds. | `MOD-05` owns fee ledgers & gateway tokens; zero card data in `MOD-04`. |
| 5 | **`MOD-06` (Attendance) → `MOD-04`** | Course-wise attendance eligibility (`ELIGIBLE`/`CONDONED`/`DETAINED`) consumed canonically via `MOD-03`'s exam-eligibility feed (direct verification hook optional for real-time condonation checks). | Eligibility evaluation (`WF-EXAM-05`). | Consumed via `MOD-03` to prevent circular coupling; signed snapshot verification. | `MOD-06` owns daily attendance; `MOD-04` owns exam-day hall attendance only. |
| 6 | **`MOD-07` (Faculty Portal) ↔ `MOD-04`** | Inbound: Active faculty/examiner availability & department tags. Outbound: Assigned invigilation & evaluation duty schedules. | Staff sync (`FR-EXAM-036`); duty assignment (`FR-EXAM-037`). | Reject inactive faculty; async outbox retry for duty push. | `MOD-07` owns faculty profiles; `MOD-04` owns exam duty rosters. |
| 7 | **`MOD-08` (Department Mgmt) → `MOD-04`** | Canonical `faculty_id`, `department_id`, and `HOD`/`Dean` organizational scope bindings. | Centre mapping, timetable & internal-marks approval scoping. | Cached versioned sync; reject inactive dept mappings. | `MOD-08` owns org hierarchy; `MOD-04` stores UUID refs only. |
| 8 | **`MOD-04` → `MOD-13` (Notifications)** | Event-driven bilingual (`en`/`gu`) alerts (deadlines, timetable revisions, hall tickets, private result prompts, staff duties). | Lifecycle transitions (`FR-EXAM-072`–`075`). | Async outbox + backoff; automated guard strips raw marks/incident text. | `MOD-13` owns delivery channels; zero SMTP/SMS keys in `MOD-04`. |
| 9 | **`MOD-04` → `MOD-18` (Analytics)** | Anonymized, k-anonymity-guarded pass-rate, attendance, evaluation-SLA, and reassessment volume aggregates. | Result publication (`WF-EXAM-15`). | Automated PII-stripper blocks PRNs, names, raw incidents, individual scores. | `MOD-18` owns BI; zero raw PII egress from `MOD-04`. |
| 10 | **`MOD-04` ↔ `MOD-19` (Cybersecurity)** | Outbound: Hash-chained `exam_audit_logs` & security alerts. Inbound: MFA verification, KMS keys for `Tier 4` marks/incidents, RBAC/ABAC policy. | Real-time on every privileged/marks/result action. | Fail-closed on KMS/auth failure; tamper-evident local buffer if SIEM down. | `MOD-19` owns KMS/SIEM/IAM; `MOD-04` enforces encryption & SoD. |

---

## 11. Security & Privacy Architecture

`MOD-04` handles the highest-sensitivity academic data in the university (`Tier 4 Restricted`: unreleased marks, evaluation scripts, confidential unfair-means incidents). All prototype development uses **100% synthetic data**; real restricted university portals (`MEP`, `MSUIS`) are never accessed.

### 11.1 STRIDE Threat Model (Defensive Controls)

| STRIDE Category | Concrete Threat Scenario in `MOD-04` | Affected Assets | Defensive Mitigation Controls |
| :--- | :--- | :--- | :--- |
| **Spoofing** | Attacker uses stolen credentials to enter/modify marks or impersonates `MOD-05` to confirm unpaid exam fees. | `marks_entries`, `exam_applications` | Mandatory hardware/TOTP MFA for `RL-E03`–`RL-E16`; mTLS + HMAC-SHA256 + timestamp replay window on all `MOD-05`/`MOD-03` webhooks. |
| **Tampering** | Insider alters verified marks before compilation, modifies published results, or forges a hall ticket room/seat. | `marks_entries`, `result_records`, `hall_tickets` | Blind coded scripts (`dummy_script_code`), four-eyes `marks_verifications`, `entry_sha256` & `publication_sha256` seals, immutable append-only revisions, and HMAC hall-ticket gate verification (`FR-EXAM-030`). |
| **Repudiation** | Examiner, Chief Examiner, or Controller denies altering marks, approving moderation, or revoking a hall ticket. | `marks_moderations`, `result_publications`, `exam_audit_logs` | Transactional hash-chained `exam_audit_logs` (`actor_user_id`, `actor_role`, `before_hash`/`after_hash`, UTC timestamp); DB `UPDATE`/`DELETE` revoked. |
| **Information Disclosure** | Unauthorized user reads unreleased marks (`Tier 4`), accesses another student's hall ticket/result (IDOR), or sees confidential incident details. | `marks_entries`, `exam_incident_reports`, `hall_tickets` | Application-level AES-256-GCM encryption via `MOD-19` KMS for unreleased marks & incident blobs; strict ABAC; zero incident text in student APIs; zero raw marks in SMS/email notifications. |
| **Denial of Service** | Result-day traffic surge (tens of thousands of concurrent students) crashes core OLTP database or registration portal. | Result APIs, DB connection pool | Isolated read-replica **Result Publication Edge** (`ADR-001`), edge rate limiting, PgBouncer pooling, and `Idempotency-Key` deduplication. |
| **Elevation of Privilege** | `Examination Dept Admin` (`RL-E07`) attempts to publish results directly, or `System Admin` (`RL-E15`) attempts to inspect/edit unreleased marks. | RBAC Engine, `result_publications`, `marks_entries` | Default-deny RBAC + Centre/Dept ABAC + programmatic SoD (`RL-E15` and `RL-E16` zero operational mutation; KMS key separation blocks raw DBA decryption). |

### 11.2 Encryption, Backup, Retention & Incident Response

- **Encryption:** TLS 1.3 mandatory on all links; AES-256 volume encryption + AES-256-GCM field encryption for `raw_marks_enc` (pre-publication) and `encrypted_details_blob` (`exam_incident_reports`).
- **Backup Security & Retention:** Encrypted WAL/full backups with split KMS custody (`MOD-19`); permanent immutable retention for published results, revisions, and audit logs; statutory retention for applications and incident records (`ORQ-EXAM-013`).
- **Incident Response:** Any unauthorized marks access attempt (`403`), SoD violation, HMAC failure, or audit-chain mismatch emits a real-time high-severity alert to `MOD-19` aligned with [Incident Response Plan](../05_SECURITY/INCIDENT_RESPONSE_PLAN.md).

---

## 12. Testing & Quality Assurance Strategy

> **Execution Honesty Notice:** Only repository structural validation (`tools/project_validator.py`) and validator unit tests have been executed at this specification stage. All `16` synthetic runtime test scenarios below are **`Planned`** for Phases 1–9 and have **not** been executed yet.

### 12.1 13-Category Test Coverage Plan

Covers (1) **Unit** (conflict detector, grade mapper, hash chaining), (2) **Integration** (SQLite Termux + PostgreSQL CI, Alembic migrations, outbox), (3) **API Contract** (OpenAPI 3.1, RFC 9457, `Idempotency-Key`), (4) **RBAC/ABAC/SoD** (negative cross-role/cross-centre/self-verification tests), (5) **Eligibility Validation** (multi-gate & exception paths), (6) **Scheduling Conflict** (student/room/capacity collisions), (7) **Marks Integrity** (bounds, absent-guard, blind coding, moderation lineage), (8) **Result Calculation** (missing-marks block, deterministic grade mapping), (9) **Result Publication** (Controller MFA, immutability, `MOD-03` sync), (10) **Workflow** (all 17 workflows `WF-EXAM-01`–`17`), (11) **Regression** (CI invariant suite), (12) **Security** (`bandit`, `pip-audit`, IDOR, HMAC tamper, `Tier 4` leak checks), and (13) **Performance** (synthetic result-day read spike & registration concurrency).

### 12.2 Synthetic Test Scenarios & FR Traceability Matrix (16 Scenarios)

| Test ID | Synthetic Test Scenario | Traced FRs | Expected Verified Outcome |
| :--- | :--- | :--- | :--- |
| `TS-EXAM-001` | Exam session creation + `CoE`/`Registrar` MFA approval & SoD block | `FR-EXAM-001`–`005` | Self-approval returns `403`; dual sign-off opens applications cleanly. |
| `TS-EXAM-002` | Exam application submission, modification before cutoff & `MOD-05` fee confirm | `FR-EXAM-006`–`010` | Duplicate app blocked (`409`); signed `MOD-05` webhook confirms registration idempotently. |
| `TS-EXAM-003` | Multi-gate eligibility block (attendance/fee hold) + `HOD`→`CoE` exception | `FR-EXAM-012`–`015` | Ineligible returns explicit `reason_codes[]`; authorized exception unlocks `CONDITIONALLY_ELIGIBLE`. |
| `TS-EXAM-004` | Timetable conflict detection (2 courses for same synthetic student in same slot) | `FR-EXAM-017`–`020` | Publish blocked with `409 TIMETABLE_CONFLICT`; resolved schedule publishes with SHA-256 digest. |
| `TS-EXAM-005` | Centre capacity cap, accessibility room matching & unique seating lock | `FR-EXAM-022`–`025`, `FR-EXAM-032`–`033` | Ground-floor/accessible room assigned to flagged candidate; zero duplicate seats or oversell. |
| `TS-EXAM-006` | Hall ticket pre-check block on late hold + reissue token invalidation | `FR-EXAM-016`, `FR-EXAM-027`–`031` | Ineligible candidate blocked (`409`); reissued ticket marks prior `verification_hash` `SUPERSEDED`. |
| `TS-EXAM-007` | Invigilator slot-overlap rejection & reserve-pool substitution | `FR-EXAM-036`–`039` | Overlapping duty returns `409 DUTY_CONFLICT`; reserve swap logs complete audit trail. |
| `TS-EXAM-008` | Room attendance recording, unmarked-student sign-off block & `Tier 4` incident isolation | `FR-EXAM-041`–`045` | Unmarked student blocks certification (`409`); `Tier 4` incident invisible to student API (`403`). |
| `TS-EXAM-009` | Blind external marks entry, absent-candidate guard & out-of-range rejection | `FR-EXAM-046`–`048` | Marks `> max_marks` or for `ABSENT` student rejected (`422`); student PRN hidden from examiner. |
| `TS-EXAM-010` | Four-eyes marks verification SoD block & moderation lineage preservation | `FR-EXAM-049`–`051` | Self-verification blocked (`403`); moderation preserves original raw marks untouched. |
| `TS-EXAM-011` | Result compilation missing-marks gate & `WITHHELD` incident isolation | `FR-EXAM-053`–`054` | Missing verified marks blocks batch (`409`); incident-held candidate displays neutral `WITHHELD`. |
| `TS-EXAM-012` | Controller result publication lock & signed idempotent sync to `MOD-03` | `FR-EXAM-055`–`058` | `RL-E07` publish blocked (`403`); `RL-E13` seals `publication_sha256` & syncs `MOD-03` without SGPA duplication. |
| `TS-EXAM-013` | Reassessment SoD (original examiner excluded) + immutable revised result sync | `FR-EXAM-059`–`064` | Original examiner rejected (`403`); revised result appends `supersedes_result_id` & syncs `MOD-03`. |
| `TS-EXAM-014` | Negative RBAC/IDOR (`RL-E15`/`RL-E16` writes) & `exam_audit_logs` hash-chain check | `FR-EXAM-071`, `NFR-EXAM-010` | Unauthorized mutations return `403`; audit chain validates `100%` intact. |
| `TS-EXAM-015` | `MOD-13` notification PII-scrubbing & `MOD-18` k-anonymity export check | `FR-EXAM-070`, `FR-EXAM-074` | Zero raw marks/incident text in notifications; zero PRN/name PII in `MOD-18` payload. |
| `TS-EXAM-016` | Synthetic result-day read-spike benchmark & concurrent seating allocation lock | `NFR-EXAM-001`, `NFR-EXAM-002` | Read edge sustains peak burst within `p95 <= 250 ms`; zero seat double-allocation under concurrency. |

### 12.3 Acceptance Criteria (`AC-EXAM-001` – `AC-EXAM-010`)

- `AC-EXAM-001`: All 15 domains (A–O) and 75 requirements (`FR-EXAM-001`–`FR-EXAM-075`) are traceable to roles, entities, APIs, workflows, and synthetic tests.
- `AC-EXAM-002`: Zero MSUB-specific eligibility rules, passing marks, moderation formulas, reassessment fees, or grace-mark policies are invented; all policy parameters are configurable.
- `AC-EXAM-003`: Strict ownership boundary with `MOD-03` (SGPA/CGPA/progression in `MOD-03`; marks/results/reassessment in `MOD-04`) is maintained with zero duplication or circular dependencies.
- `AC-EXAM-004`: All 16 user roles enforce default-deny RBAC, organizational/centre ABAC, mandatory MFA (`RL-E03`–`RL-E16`), and programmatic SoD.
- `AC-EXAM-005`: All 17 workflows (`WF-EXAM-01`–`WF-EXAM-17`) and 3 Mermaid diagrams are syntactically valid and internally consistent.
- `AC-EXAM-006`: All 28 entities conform to Foundation `DATABASE_STRATEGY.md` (`exam` schema, 3NF, UUID PKs, `ON DELETE RESTRICT`, zero physical deletes).
- `AC-EXAM-007`: All 34 conceptual REST endpoints follow Foundation `API_ARCHITECTURE.md` (`/api/v1/exam/*`, RFC 9457, `Idempotency-Key`).
- `AC-EXAM-008`: Complete STRIDE threat model, `Tier 4` marks/incident encryption, and synthetic-only prototype controls are documented.
- `AC-EXAM-009`: Zero UI mockups, color palettes, themes, or frontend layouts appear in this specification.
- `AC-EXAM-010`: `python3 -B tools/project_validator.py --strict-clean` passes with `0` errors and `0` warnings without modifying existing repository files.

---

## 13. Research Sources, Evidence Register & Unresolved Questions

### 13.1 Evidence Classification Standard

- **`E1`** — Official primary source.
- **`E2`** — Reliable secondary source.
- **`E3`** — Publicly visible but incompletely verified.
- **`E4`** — Proposed design or assumption.

### 13.2 Verified Source Register (Access Date: `2027-01-01`)

| Source ID | Source Title | Official URL / Reference | Organization | Evidence | What the Source Confirms | Evidence Limitation / Research Gap |
| :--- | :--- | :--- | :--- | :---: | :--- | :--- |
| `SRC-EXAM-001` | MSUB Examination Section | `https://msubaroda.ac.in/examination_section` | MSUB | `E1` | Confirms official ordinances `O.195` (Rechecking), `O.195-F` (Reassessment), `O.195-H` (Inspection of Answer-books), `O.195-I` (Certified copies of Answer-books), `O.265` (Cancellation of inward), `O.282`/`O.286`; online post-result applications via `Vidhyarthi Login`; `ePramanPatra` (`https://admission.msubaroda.ac.in/epramanpatra`) for Passing/Rank/Attempt/MoI certificates; credential verification (`verification@msubaroda.ac.in`) & WES forwarding; Ph.D. Open Defence Viva-Voce SoP. | Full PDF text of internal ordinance thresholds, reassessment fees, and internal committee workflows not parsed (`E3`). |
| `SRC-EXAM-002` | MSUB Examination Schedule & Timetable | `https://msubaroda.ac.in/timetable`, `https://msubaroda.ac.in/academics/FTE/department/ELEC/Circular` | MSUB | `E1` | Confirms public publication of `MSUIS Examination Time Table`, faculty-wise timetables (e.g., `BE-III/IV`, `ME-I 2026-27`), and dedicated `Examination Results` links. | Internal timetable conflict-resolution software and room allocation mechanism unverified (`E3`). |
| `SRC-EXAM-003` | MSUB Exam Manager | `https://msubaroda.ac.in/MSUB_Exam_Manager` | MSUB | `E1` | Confirms dedicated `MSUB Exam Manager` portal split into `For Students` and `For Staff` entry points. | Login-gated internal screens and workflows not inspected (`E3`/`E4`). |
| `SRC-EXAM-004` | MSUB Digital University Portal (MKCL) | `https://msub.digitaluniversity.ac/` | MSUB / MKCL | `E1` | Confirms `Online Inward of Examination Form`, `Download Examination Time-Table`, `Check out the results`, and practical/clinical/oral/viva-voce exam late-fee circulars. | Transition scope between MKCL Digital University and MSUIS/MEP unverified (`E3`). |
| `SRC-EXAM-005` | MSUB Useful Links (LAN-Only `MEP`) | `https://msubaroda.ac.in/Useful_Links` | MSUB | `E1` / `E3` | Explicitly documents that **MSUB Examination Portal (MEP)** is restricted exclusively to the **MSU LAN** (inaccessible from public internet). | Internal `MEP` architecture, database schema, and marks-entry security controls are strictly unverified (`E4`). |
| `SRC-EXAM-006` | MSU DI Foundation v1.0.0, WP-001, MOD-02 & MOD-03 | Local Repository (`docs/01_*` – `docs/09_*`) | MSU DI Project | `E4` | Establishes `exam` PostgreSQL schema, Result Publication Edge (`ADR-001`), API standards, RBAC/SoD, and `MOD-03` ↔ `MOD-04` result/blueprint contracts. | Independent prototype baseline; not institutional policy. |

### 13.3 Unresolved Research Questions (`ORQ-EXAM-001` – `ORQ-EXAM-012`)

| ORQ ID | Domain | Unresolved Institutional Question | Impact on `MOD-04` |
| :--- | :--- | :--- | :--- |
| `ORQ-EXAM-001` | Eligibility Rules | What exact faculty-wise minimum attendance, internal-marks qualifying thresholds, and fee-clearance rules gate exam form approval at MSUB? | Externalized in configurable `exam_eligibility_assessments` rules. |
| `ORQ-EXAM-002` | Exam Types & Fees | What exact regular, supplementary, backlog, and late-fee slab rules apply across UG, PG, Diploma, and Ph.D. exams? | Owned by `MOD-05` fee config + `exam_types.rule_flags_json`. |
| `ORQ-EXAM-003` | Internal vs. External Split | What exact theory/practical/internal passing-head minimums and combined-passing rules apply per faculty? | Synced per course from `MOD-03` `course_assessment_blueprints`. |
| `ORQ-EXAM-004` | Moderation & Grace | Under what official MSUB ordinances (e.g., `O.282`/`O.286` details) are grace marks or moderation adjustments authorized? | Externalized in approval-gated `marks_moderations` without fabricating formulas. |
| `ORQ-EXAM-005` | Reassessment Thresholds | Under `O.195-F`, what exact minimum percentage change triggers a revised result vs. no-change, and how many papers may a student challenge per semester? | Configurable per `exam_types` / reassessment policy table. |
| `ORQ-EXAM-006` | Answer-Book Digitization | Are answer books evaluated physically, via on-screen digital evaluation (OSM), or hybrid across faculties? | Modeled generically via `dummy_script_code` & optional signed scan links. |
| `ORQ-EXAM-007` | UFM / Disciplinary SOP | What exact Unfair Means (UFM) committee adjudication steps and penalty categories apply to exam incidents? | Modeled as `Tier 4` `exam_incident_reports` + `CoE` hold controls. |
| `ORQ-EXAM-008` | Seat Numbering Format | What official institutional format governs student exam seat numbers and dummy script codes inside `MEP`/`MSUIS`? | Modeled as configurable unique string `candidate_exam_code`. |
| `ORQ-EXAM-009` | Practical / Viva Logistics | How are external examiners appointed and scheduled for clinical, practical, and Ph.D. Open Defence Viva-Voce exams? | Supported via `exam_mode = 'PRACTICAL'/'VIVA'` & `exam_staff_profiles`. |
| `ORQ-EXAM-010` | Portal Consolidation | Which cohorts currently submit exam forms on `MSUIS` vs. `MSUB Exam Manager` vs. `MKCL Digital University`? | `MOD-04` provides a unified conceptual domain; migration requires institutional authorization. |
| `ORQ-EXAM-011` | `ePramanPatra` Integration | What exact schema and digital signature standard (e.g., DSC / NAD DigiLocker) backs `ePramanPatra` certificates? | Modeled as conceptual signed export hook (`FR-EXAM-066`). |
| `ORQ-EXAM-012` | Statutory Retention | How long must physical/digital answer-book records, marksheets, and UFM files be retained under Gujarat Public Universities Act 2023? | Configurable archival policy (`NFR-EXAM-014`). |

---

## 14. Phased Implementation Roadmap (Phases 1–9)

Designed for incremental, Termux-compatible (`Python 3` + `SQLite`/`PostgreSQL` + `Git`) prototype execution:

| Phase | Scope & Focus | Dependencies | Concrete Deliverables | Objective Exit Criteria |
| :---: | :--- | :--- | :--- | :--- |
| **Phase 1** | **Examination Master Data** | Foundation Phases 04–05 (`MOD-01`, `MOD-08`, `MOD-19`) | Alembic migrations for `exam_types`, `exam_centres`, `exam_venues`, `exam_rooms`, `exam_staff_profiles`, `exam_audit_logs`; master CRUD APIs. | Migrations pass on SQLite & PostgreSQL; hash-chained audit logs verified. |
| **Phase 2** | **Examination Planning & Scheduling** | Phase 1 + `MOD-03` offerings | `exam_sessions`, `exam_schedules`, `exam_schedule_revisions`; multi-dimensional conflict detector (`FR-EXAM-018`) & `CoE` approval workflow. | `TS-EXAM-001` & `TS-EXAM-004` (conflict detection) pass with 0 false negatives. |
| **Phase 3** | **Student Application & Eligibility** | Phase 2 + `MOD-03`/`MOD-05` stubs | `exam_applications`, `exam_registrations`, `exam_eligibility_assessments`; multi-gate evaluator, `HOD`→`CoE` exception workflow, `MOD-05` webhook handler. | `TS-EXAM-002` & `TS-EXAM-003` pass; duplicate/unpaid confirmations blocked. |
| **Phase 4** | **Hall Tickets & Centre Management** | Phase 3 | `centre_allocations`, `seating_allocations`, `hall_tickets`; accessibility matching, transactional seat locks, HMAC ticket generation/reissue/verification. | `TS-EXAM-005` & `TS-EXAM-006` pass; zero duplicate seats or invalid ticket passes. |
| **Phase 5** | **Exam Conduct & Staff Allocation** | Phase 4 + `MOD-07` stub | `invigilator_assignments`, `exam_session_conduct_logs`, `exam_attendance_records`, `exam_incident_reports` (`Tier 4` AES-256-GCM). | `TS-EXAM-007` & `TS-EXAM-008` pass; `Tier 4` incidents strictly isolated from student APIs. |
| **Phase 6** | **Marks & Evaluation** | Phase 5 + `MOD-03` blueprints | `assessment_components`, `marks_entries` (blind coded), `marks_verifications` (four-eyes), `marks_moderations`; versioned correction workflow. | `TS-EXAM-009` & `TS-EXAM-010` pass; self-verification & absent-marks blocked. |
| **Phase 7** | **Result Processing & Publication** | Phase 6 + `MOD-03` rule refs | `result_compilation_batches`, `result_records`, `result_publications`; missing-marks gate, `CoE` MFA publication lock, read-edge endpoint, `MOD-03` sync outbox. | `TS-EXAM-011` & `TS-EXAM-012` pass; zero SGPA/CGPA duplication in `MOD-04`. |
| **Phase 8** | **Reassessment & Post-Result Services** | Phase 7 + `MOD-05` | `reassessment_applications`, `result_revisions`; independent examiner SoD guard, inspection/copy tracking, immutable revised result sync to `MOD-03`. | `TS-EXAM-013` passes; original examiner blocked (`403`) & revision lineage intact. |
| **Phase 9** | **Integrations, Testing & Security Hardening** | Phases 1–8 | Full 10-module contract tests, `MOD-13`/`MOD-18` privacy guards, `TS-EXAM-014`–`016`, `bandit`/`pip-audit`, PostgreSQL CI, peak result-day load & restore drills. | `100%` synthetic test pass rate, zero high/critical security findings, OpenAPI 3.1 verified. |

---

## 15. Design Restrictions & Change History

### 15.1 Explicit Non-UI Design Boundary
In strict compliance with `ADR-004` and Section 16 of `MSU-DI-DEV-004`, this specification contains **zero** UI mockups, visual themes, color palettes, frontend code, HTML/CSS pages, dashboard layouts, or screen designs. Visual UI design will be decided separately by the Project Owner.

### 15.2 Change History

| Version | Date | Author | Summary of Changes |
| :---: | :---: | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial implementation-ready specification for `MOD-04: Examination Management System` (15 domains A–O, 16 roles + SoD, 75 FRs, 14 NFRs, 17 workflows, 28 entities in `exam` schema, 34 conceptual REST endpoints, 10 integration contracts, STRIDE security model, 16 synthetic test scenarios, 9-phase roadmap, grounded in `E1`–`E4` sources). |
