# MSU DI — DATA ENTITY CONSISTENCY MATRIX (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. Data Ownership Relationships Diagram

### Diagram 3 — Logical Schema & Master Record Ownership (Existing vs. Recommended Cleanup)
```mermaid
flowchart LR
    S01["MOD-01: iam / auth (Schema Drift)"] -->|"UserAccount, Role, Permission"| ALL["Referenced by MOD-02..MOD-20"]
    S02["MOD-02: admissions (Unexplicit)"] -->|"Applicant, Application"| S03["MOD-03: academic"]
    S03 -->|"Student, Program, Course, Semester"| S04["MOD-04: exam"]
    S03 --> S06["MOD-06: attendance"]
    S03 --> S09["MOD-09: welfare"]
    S03 --> S10["MOD-10: campus"]
    S03 --> S11["MOD-11: library"]
    S05["MOD-05: finance"] -->|"FeeInvoice, Payment, LedgerEntry"| S09
    S08["MOD-08: org"] -->|"FacultyUnit, Department"| S07["MOD-07: faculty"]
    S19["MOD-19: security & audit"] -->|"AuditEvent, PrivacyConsent"| M20["MOD-20: integration"]
```

## 2. Shared & Core Entity Consistency Matrix (22 Audited Entities)

| # | Core Entity | Authoritative Owner | Referenced By | Observed Naming / Type Variations | Confirmed Conflict / Risk | Recommended Canonical Definition |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `01` | **User Account** | `MOD-01` | `MOD-02`–`MOD-20` | `user_id` (UUID) across docs; no `MODULE_01_*.md` table spec. | Missing authoritative entity spec (`AUD-FND-002`). | `UserAccount` (`iam.user_accounts`, PK `user_id UUID`). |
| `02` | **Role & Permission** | `MOD-01` | `MOD-02`–`MOD-20` | Local role codes (`RL-V01`, `RL-A01`, etc.) vary per module spec. | Local role codes need unified mapping to `MOD-01` RBAC catalog. | `Role`, `Permission` (`iam.roles`, `iam.permissions`, PK `UUID`). |
| `03` | **Applicant** | `MOD-02` | `MOD-03`, `MOD-05`, `MOD-13` | `applicant_id` (`UUID`) + `application_no` (`MOD-02`). | Clean in `MOD-02`; missing explicit promotion contract to `MOD-03` (`AUD-FND-007`). | `Applicant` (`admissions.applicants`, PK `applicant_id UUID`). |
| `04` | **Student** | `MOD-03` | `MOD-04`–`MOD-18` | `PRN` (`MOD-02`–`MOD-05`), `student_id` untyped (`MOD-06`, `MOD-16`), `UUID` (`MOD-03`). | Identifier fragmentation (`AUD-FND-007`); `MOD-20` misassigned to `MOD-04` (`AUD-FND-001`). | `Student` (`academic.students`, PK `student_id UUID`, unique `prn VARCHAR`). |
| `05` | **Faculty / Professor** | `MOD-07` (Profile) / `MOD-08` (Org Link) | `MOD-03`, `MOD-04`, `MOD-06`, `MOD-15` | `faculty_id` vs `employee_id`; `UUID` omitted in `MOD-07`. | Ambiguity between academic "Faculty" (school/college in MSU Baroda) vs "Faculty Member" (professor). | `FacultyMember` (`faculty.faculty_members`, PK `employee_id UUID`) vs `AcademicFaculty` (`org.faculties`, PK `academic_faculty_id UUID`). |
| `06` | **Department** | `MOD-08` | `MOD-03`, `MOD-07`, `MOD-14`, `MOD-15`, `MOD-17` | `department_id` in `org` schema. | `MOD-20` mapped `MOD-08` to Examinations (`AUD-FND-001`). | `Department` (`org.departments`, PK `department_id UUID`). |
| `07` | **Programme** | `MOD-03` | `MOD-02`, `MOD-04`, `MOD-08`, `MOD-09`, `MOD-16` | `programme_id` / `program_id` spelling varies (UK vs US). | Minor spelling drift (`programme` vs `program`). | `Programme` (`academic.programmes`, PK `programme_id UUID`, code `VARCHAR`). |
| `08` | **Course** | `MOD-03` | `MOD-04`, `MOD-06`, `MOD-07`, `MOD-11` | `course_id` (`UUID`) + `course_code`. | Consistent across `MOD-03`–`MOD-07`. | `Course` (`academic.courses`, PK `course_id UUID`). |
| `09` | **Semester / Term** | `MOD-03` | `MOD-04`, `MOD-05`, `MOD-06`, `MOD-09` | `semester_id` / `academic_term_id`. | Consistent; ensure UTC date boundaries. | `AcademicTerm` (`academic.academic_terms`, PK `term_id UUID`). |
| `10` | **Examination** | `MOD-04` | `MOD-03`, `MOD-06`, `MOD-07`, `MOD-16`, `MOD-18` | `exam_id` (`UUID`) in `exam` schema. | `MOD-20` mapped exams to `MOD-08` (`examinations`) (`AUD-FND-001`). | `Examination` (`exam.examinations`, PK `exam_id UUID`). |
| `11` | **Fee & Invoice** | `MOD-05` | `MOD-02`, `MOD-09`, `MOD-10`, `MOD-11` | `NUMERIC(14,2)` in `MOD-05` `finance` schema. | `MOD-20` mapped finance to `MOD-09` (`AUD-FND-001`). | `FeeInvoice` (`finance.fee_invoices`, PK `invoice_id UUID`, `NUMERIC(14,2)`). |
| `12` | **Payment & Ledger** | `MOD-05` | `MOD-02`, `MOD-09`, `MOD-10`, `MOD-20` | Append-only `ledger_entries` (`MOD-05`); zero PAN/CVV (`MOD-20`). | Consistent financial design once `MOD-20` routing fix is applied. | `PaymentTransaction`, `LedgerEntry` (`finance.ledger_entries`, append-only). |
| `13` | **Scholarship** | `MOD-09` (Award) / `MOD-05` (Payout) | `MOD-03`, `MOD-17`, `MOD-18` | `ScholarshipApplication` (`welfare` schema, `UUID`). | Disbursement state sync boundary with `MOD-05` (`AUD-FND-010`). | `ScholarshipAward` (`welfare.scholarship_awards`, PK `award_id UUID`) referencing `finance.disbursement_id`. |
| `14` | **Attendance** | `MOD-06` | `MOD-04`, `MOD-07`, `MOD-13`, `MOD-18` | `attendance_records` (`attendance` schema); `Decimal`/`NUMERIC`; `UUID` omitted. | Missing explicit `UUID` PK declaration (`AUD-FND-007`). | `AttendanceRecord` (`attendance.attendance_records`, PK `attendance_id UUID`). |
| `15` | **Hostel Allocation** | `MOD-10` | `MOD-03`, `MOD-05`, `MOD-12`, `MOD-18` | `HostelAllocation` (`campus` schema, `UUID`). | `MOD-20` listed schema as `hostel` instead of `campus` (`AUD-FND-006`). | `HostelAllocation` (`campus.hostel_allocations`, PK `allocation_id UUID`). |
| `16` | **Library Membership** | `MOD-11` | `MOD-03`, `MOD-05`, `MOD-07`, `MOD-18` | `LibraryMembership` (`library` schema, `UUID`). | Consistent. | `LibraryMembership` (`library.memberships`, PK `membership_id UUID`). |
| `17` | **Alumni** | `MOD-16` | `MOD-03`, `MOD-04`, `MOD-14`, `MOD-17` | `AlumniProfile` (`alumni_placement` schema); `UUID` omitted. | Missing explicit `UUID` PK declaration (`AUD-FND-007`). | `AlumniProfile` (`alumni_placement.alumni_profiles`, PK `alumni_id UUID`, FK `student_id UUID`). |
| `18` | **Research Project** | `MOD-15` | `MOD-05`, `MOD-07`, `MOD-08`, `MOD-17`, `MOD-18` | `ResearchProject` (`research` schema, `UUID`). | Consistent. | `ResearchProject` (`research.research_projects`, PK `project_id UUID`). |
| `19` | **Opportunity** | `MOD-14` & `MOD-16` | `MOD-03`, `MOD-13`, `MOD-18` | Both `MOD-14` (campus opportunities) and `MOD-16` (5-track placement opportunities) use `Opportunity`. | **Confirmed duplicate entity/API name collision** (`AUD-FND-004`). | Split into `CampusOpportunity` (`events.campus_opportunities`) and `PlacementOpportunity` (`alumni_placement.placement_opportunities`). |
| `20` | **Audit Event** | `MOD-19` | `MOD-01`–`MOD-20` | `AuditEvent` (`audit` schema, `MOD-19`) vs local audit tables in `MOD-06`–`MOD-17`. | Competing audit stores (`AUD-FND-009`). | Single central `AuditEvent` (`audit.audit_events`, hash-chained) in `MOD-19`. |
| `21` | **Integration Record** | `MOD-20` | `MOD-01`, `MOD-13`, `MOD-18`, `MOD-19` | `GatewayRoute`, `ExternalConnector`, `OutboxEventRecord` (`integration` schema, `UUID`). | Clean schema; requires `ModuleOwnershipRegistry` correction (`AUD-FND-001`). | `integration.*` tables exclusively owned by `MOD-20`. |
| `22` | **Governance Policy** | `MOD-17` | `MOD-01`–`MOD-20` | `PolicyDocument`, `CommitteeResolution` (`governance` schema); `UUID` omitted. | Missing explicit `UUID` PK declaration (`AUD-FND-007`). | `GovernancePolicy` (`governance.policies`, PK `policy_id UUID`). |

## 3. Recommended Enterprise Identifier & Naming Standard

1. **Primary Keys:** Immutable `UUID` (`UUIDv7` preferred for index locality; `UUIDv4` acceptable) on every master and transactional table across `MOD-01`–`MOD-20`.
2. **Institutional Natural Codes:** `PRN`, `application_no`, `course_code`, `receipt_no`, and `employee_code` stored as indexed `UNIQUE` columns—never as cross-module foreign keys.
3. **MSU Baroda "Faculty" Disambiguation:** Always use `academic_faculty_id` for MSU Baroda's administrative Faculties (e.g., Faculty of Science, Faculty of Technology & Engineering) and `faculty_member_id` / `employee_id` for professors and teaching staff.
4. **Naming Layers:** `PascalCase` for conceptual entities and Pydantic models; plural `snake_case` for physical PostgreSQL tables; `snake_case` for JSON payload fields; kebab-case plural nouns for REST URI segments.
