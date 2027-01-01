# MSU DI — Module 08: Department Management Specification

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Development ID** | `MSU-DI-DEV-008` |
| **Module ID & Name** | `MOD-08` — Department Management |
| **Project** | MSU DI — MSU Digital Infrastructure |
| **Tagline** | ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE. |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB) |
| **Developer & Project Owner** | Divyesh Bambhaniya |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_08_DEPARTMENT_MANAGEMENT.md` |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Status** | `Independent Research, Planning & Prototype Specification (Not Officially Commissioned)` |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main` branch) |
| **Pre-Development Inspection** | Verified all existing Foundation v1.0.0 docs, `MOD-02` through `MOD-07`, `WP-001` Research Register, and security/API/DB standards without modifying any existing file. |

> **Governance & Design Boundary Notice:** MSU DI is an independent academic research, planning, and prototype software engineering initiative contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned or authorized by MSUB and has **zero** access to internal university databases or private administrative systems. All specifications, conceptual hierarchies, schemas, REST APIs, non-functional targets, and synthetic test cases are **proposed (`E4`)** unless explicitly cited to verified primary public sources (`E1`–`E3`). This document contains **zero** UI mockups, dashboard layouts, visual themes, HTML/CSS, or frontend components.

---

## 2. Executive Summary

`MOD-08` (**Department Management**) is the authoritative **institutional organizational master and department governance layer** of MSU DI. Every downstream academic, examination, financial, attendance, faculty, research, and analytics module (`MOD-02` through `MOD-18`) depends on canonical, historically traceable organizational identifiers (`faculty_id`, `department_id`, `org_unit_id`) and verified leadership/governance bindings (`Dean`, `Principal`, `Director`, `Head of Department`).

Public institutional evidence (`SRC-DEPT-001`–`SRC-DEPT-004`) confirms that a multi-disciplinary unitary university like MSUB spans diverse organizational structures—Faculties, Departments, Constituent Colleges, Institutes, Centers of Excellence, Schools, Administrative Sections, and Governance Bodies (Senate/Syndicate)—whose internal structures evolve over time through renamings, splits, mergers, and leadership rotations. `MOD-08` provides a flexible, configurable, DAG-validated organizational graph with effective-date history, strict RBAC/ABAC scope isolation, Separation of Duties, and clean read-only integration contracts that eliminate duplicate organizational tables across MSU DI.

---

## 3. Purpose and Objectives

1. **Authoritative Organizational Master:** Establish the single source of truth for university organizational units (Faculties, Schools, Departments, Constituent Colleges, Institutes, Centres, Sections, Administrative Units), unique institutional codes, and parent-child hierarchies.
2. **Configurable Hierarchy Governance:** Support institution-specific organizational terminology and configurable hierarchy depth while enforcing universal structural invariants (acyclic graph, single active primary parent, effective-date continuity).
3. **Full Organizational Lifecycle & Restructuring:** Govern creation, verification, activation, suspension, deactivation, renaming, merger, and division without destroying historical references required by past student transcripts, exams, fee ledgers, or faculty records.
4. **Leadership & Approval Authority Anchoring:** Maintain effective-dated leadership assignments (e.g., Head of Department, Dean, Principal, Director) and department-level approval routing references synchronized with `MOD-07` and `MOD-17`.
5. **Interdepartmental Coordination & Ecosystem Interoperability:** Enable structured cross-department relationships (shared academic units, interdisciplinary centres, shared facilities) and publish versioned organizational feeds to `MOD-02`–`MOD-19`.

---

## 4. Scope

### 4.1 `MOD-08` Authoritative Ownership
`MOD-08` owns and governs:
1. Department and organizational unit master records (`org_units`, `departments`).
2. Institutional identification codes, aliases, and structured metadata.
3. Organizational hierarchy and parent-child DAG relationships (`department_hierarchies`).
4. Faculty-to-department and school-to-department relationships.
5. Organizational unit classification and categorization (`org_unit_types`).
6. Department lifecycle and operational status transitions (`status_history`).
7. Department-level governance rules and approval routing configurations.
8. Department leadership assignment references and tenure histories.
9. Official department administrative contact details, office locations, and communication channels.
10. Department-level operational settings (non-academic/non-HR metadata).
11. Department organizational directory and authorized organizational reporting.
12. Controlled interdepartmental coordination relationships and shared-unit references.
13. Department restructuring history (renaming, merger, division, parent reassignment).
14. Immutable organizational audit events and data quality verification records.

### 4.2 Ecosystem Ownership Boundaries (Zero Duplication)

| Module | Authoritative Domain Ownership | Relationship to `MOD-08` |
| :--- | :--- | :--- |
| **`MOD-01`** | Core platform, OIDC identity, RBAC/ABAC tokens, shared infra | Supplies authenticated identities & org-scope JWT claims to `MOD-08`. |
| **`MOD-02`** | Admission cycles, applications, merit lists, seat allocation | Consumes canonical Faculty/Department IDs from `MOD-08` for admission mapping. |
| **`MOD-03`** | Academic programmes, curricula, courses, academic calendar, registrations | Owns programmes/courses; references canonical `MOD-08` `faculty_id` & `department_id`. |
| **`MOD-04`** | Examination sessions, timetables, centres, marks, results | Consumes `MOD-08` org IDs & HOD/Dean governance scopes for exam administration. |
| **`MOD-05`** | Fee structures, invoices, payments, ledger, refunds | References `MOD-08` Faculty/Department IDs on fee structures and cost centres. |
| **`MOD-06`** | Attendance policies, sessions, records, calculations, corrections | Consumes `MOD-08` org hierarchy & HOD/Dept Admin scope bindings. |
| **`MOD-07`** | Faculty portal workspace, operational faculty profiles, teaching assignments | Consumes `MOD-08` org hierarchy; syncs faculty-department affiliations. |
| **`MOD-08`** | **Department & organizational master records, hierarchy, leadership refs** | **Authoritative organizational foundation for MSU DI.** |
| **`MOD-09`** | Scholarships, freeships, student welfare workflows | Consumes `MOD-08` department references for departmental welfare coordination. |
| **`MOD-13`** | Bilingual (`en`/`gu`) notification templates & delivery channels | Delivers `MOD-08` lifecycle, leadership, and coordination notifications. |
| **`MOD-15`** | Research projects, grants, Ph.D./innovation workflows | Consumes `MOD-08` department/centre IDs for research affiliation mapping. |
| **`MOD-17`** | Central university administration, official HR/personnel, payroll, statutory leave | Owns official appointment orders & HR records; `MOD-08` references appointment orders. |
| **`MOD-18`** | University-wide analytics & executive BI platform | Consumes authorized `MOD-08` organizational hierarchy & status summaries. |
| **`MOD-19`** | Platform cybersecurity, SIEM, audit retention, digital trust | Ingests `MOD-08` hash-chained audit events and security alerts. |

---

## 5. Out-of-Scope Items

`MOD-08` explicitly excludes:
- Academic programme curricula, credit rules, course syllabi, or student registrations (`MOD-03`).
- Examination timetables, answer-book evaluation, or marks processing (`MOD-04`).
- Student fee collection, departmental budget accounting, or payroll disbursement (`MOD-05` / `MOD-17`).
- Daily class attendance marking or percentage calculations (`MOD-06`).
- Official HR recruitment, employment contracts, service books, or statutory leave approvals (`MOD-17`).
- Sponsored research grant accounting (`MOD-15`).
- Visual UI mockups, org-chart graphical themes, HTML/CSS pages, or React/Next.js frontend components (deferred to Master Phase 7 pending owner UI/UX approval).

---

## 6. Terminology and Definitions

- **Organizational Unit (`org_unit`):** Any formally recognized structural entity within the university (e.g., University, Faculty, School, Constituent College, Institute, Department, Centre, Academic Section, Administrative Unit).
- **Department:** A specialized academic or operational organizational unit typically nested under a Faculty, School, Constituent College, or Institute.
- **Primary Parent:** The single authoritative parent organizational unit governing a child unit at any effective date.
- **Effective Date (`effective_from` / `effective_to`):** Temporal validity bounds enabling historical reconstruction ("as-of" queries) of organizational structures, names, and leadership tenures.
- **DAG (Directed Acyclic Graph):** Mathematical constraint ensuring no organizational unit can be an ancestor or descendant of itself, directly or transitively.
- **Lineage Link:** Explicit historical link connecting predecessor and successor units across a Rename, Merger (`N → 1`), or Division (`1 → N`).
- **Separation of Duties (SoD):** Governance invariant preventing the same actor from both proposing and approving structural changes, leadership assignments, or lifecycle transitions.

---

## 7. Stakeholders and User Roles

| Role ID | Role Name | Scope Restriction | View | Create | Update | Approve | Deactivate / Restructure | Reports & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-D01` | **Central University Administrator** | University-Wide | All org units & metadata | Draft org units, faculties, departments | Official org metadata (via change workflow) | Co-sign / execute verified transitions (`SoD`) | Initiate suspension/deactivation/restructuring | University-wide org reports; own action audit |
| `RL-D02` | **Authorized Organizational Governance Officer** | University-Wide (Governance/ADM/Senate-Syndicate Ref) | All org units, requests & histories | Governance rules & approval templates | Governance & restructuring policies | **Final approval** for activation, renaming, merger, division, deactivation, leadership orders | Approve lifecycle/restructuring (`MFA` + `SoD`) | Full governance & restructuring reports; audit view |
| `RL-D03` | **Faculty / School Administrator** | Assigned `faculty_org_id` / `school_id` | Child departments & units in own faculty | Draft child department & profile proposals | Non-structural profile/contact updates in own faculty | Endorse child-unit requests & leadership nominations | Cannot unilaterally deactivate/merge departments | Faculty-level org & data-quality reports; dept audit |
| `RL-D04` | **Department Administrator** | Assigned `department_id` only | Own department + public university directory | Draft profile/contact updates, coordination & correction requests | Own department operational settings & office contacts | **None** (never university-wide authority) | **Prohibited** | Own department summary only; no cross-dept PII |
| `RL-D05` | **Department Head (HOD)** | Assigned `department_id` only | Own department + public directory + shared units | Propose coordination agreements & correction requests | Approve own-dept operational settings & contact updates | Endorse dept profile verifications & interdepartmental requests | **Prohibited** (no central HR/financial authority) | Own department affiliation, leadership & status reports |
| `RL-D06` | **Faculty Member** | Own affiliated department(s) + public directory | Public org directory + own department operational info | Submit department data correction request | **None** | **None** | **Prohibited** | Public directory view only |
| `RL-D07` | **Read-Only Institutional Auditor** | University-Wide (Read-Only) | **All** org units, histories, approvals & hash-chained audit logs | **None** | **None** | **None** | **Prohibited** | Full read-only audit & restructuring reports (`MFA`) |
| `RL-D08` | **Authorized System Administrator** | Platform Infrastructure (`MOD-01`) | Masked operational & health metadata | None on academic org data | Technical config/backups only | **None** | **Prohibited** from altering org master/audit records | Infrastructure logs only (`MFA`, logged in `MOD-19`) |
| `RL-D09` | **Analytics Viewer** | Authorized Institutional Scope | Aggregated org KPIs & status summaries | **None** | **None** | **None** | **Prohibited** | Non-sensitive aggregated org reports only (no restricted contacts) |

### Mandatory RBAC & Separation of Duties Rules
- **`SoD-DEPT-01` (Create vs. Approve):** The actor who creates a department, leadership assignment, or restructuring request (`RL-D01`/`RL-D03`) cannot approve or activate it (`RL-D02` must be a distinct authenticated user with MFA).
- **`SoD-DEPT-02` (Strict Department Isolation):** `RL-D04` (Department Administrator) and `RL-D05` (HOD) are strictly bounded to their active `department_id` via server-side ABAC and never inherit university-wide, HR (`MOD-17`), or financial (`MOD-05`) privileges.
- **`SoD-DEPT-03` (Infrastructure vs. Governance):** `RL-D08` (System Administrator) cannot mutate organizational records, leadership assignments, or append-only audit logs.

---

## 8. Organizational Structure Model

`MOD-08` models the university as a **configurable, effective-dated Directed Acyclic Graph (DAG)** of typed `org_units`. The conceptual hierarchy below illustrates how multi-unit universities (including faculties, constituent colleges, institutes, schools, departments, centres, and administrative sections) map cleanly without hardcoding a rigid structure (`E4`):

```mermaid
flowchart TD
    U["University Root (Level 0 — UNIVERSITY)"]
    U --> F["Faculty / School (Level 1 — FACULTY / SCHOOL)"]
    U --> C["Constituent College (Level 1 — CONSTITUENT_COLLEGE)"]
    U --> UC["University-Level Centre / Cell (Level 1 — UNIVERSITY_CENTRE)"]
    U --> AU["Central Administrative Section (Level 1 — ADMIN_UNIT)"]
    F --> D["Academic Department (Level 2 — DEPARTMENT)"]
    F --> AI["Associated Institute (Level 2 — INSTITUTE)"]
    C --> CD["College Department (Level 2 — DEPARTMENT)"]
    D --> SUB1["Academic Unit / Specialization Section (Level 3 — ACADEMIC_UNIT)"]
    D --> SUB2["Associated Departmental Centre / Lab Unit (Level 3 — DEPT_CENTRE)"]
```

### System-Wide Enforced Invariants vs. Configurable Rules
- **System-Wide Enforced Rules (Non-Negotiable):**
  1. Exactly one root `UNIVERSITY` node exists (`parent_org_unit_id IS NULL`).
  2. Every non-root active unit has exactly one active `PRIMARY` parent (`parent_org_unit_id`) at any effective date.
  3. **Strict Acyclicity:** No unit may reference itself or any descendant as its parent (checked transitively via recursive CTE / ancestor path validation).
  4. **Immutable Surrogate Identity:** Every unit receives a permanent UUIDv7 (`org_unit_id`) that never changes even if its name or code changes.
  5. **Zero Physical Deletion:** Active or historically referenced units cannot be hard-deleted; lifecycle transitions preserve referential integrity for `MOD-02`–`MOD-18`.
- **Institutionally Configurable Rules:**
  1. Active `org_unit_types` taxonomy (`FACULTY`, `SCHOOL`, `CONSTITUENT_COLLEGE`, `INSTITUTE`, `DEPARTMENT`, `CENTRE`, `SECTION`, `ADMIN_UNIT`) and bilingual (`en`/`gu`) labels.
  2. Permitted parent-child type matrix (e.g., whether a `DEPARTMENT` may reside under `FACULTY`, `CONSTITUENT_COLLEGE`, or `INSTITUTE`).
  3. Maximum permitted hierarchy depth (configurable default `max_depth = 5`).
  4. Institutional code format regex (e.g., `^[A-Z0-9-]{2,20}$`) and approval quorum rules per unit type.

---

## 9. Functional Requirements (`FR-DEPT-001` – `FR-DEPT-080`)

All 80 requirements are unique, testable, and carry all 11 mandated attributes: **(1) Unique ID, (2) Title, (3) Detailed Description, (4) Actor, (5) Preconditions, (6) Main Behavior, (7) Expected Result, (8) Validation Rules, (9) Priority, (10) Acceptance Criteria, (11) Related Module / Requirement Refs**.

### Category A — Department Master Management (`FR-DEPT-001` – `FR-DEPT-009`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-001`** Manage Organizational Unit Types | Maintain configurable `org_unit_types` (`FACULTY`, `SCHOOL`, `CONSTITUENT_COLLEGE`, `INSTITUTE`, `DEPARTMENT`, `CENTRE`, `ADMIN_UNIT`) with allowed parent-type rules and `en`/`gu` labels. | `RL-D01`, `RL-D02` | MFA verified. | Create/update unit types and allowed parent-child type pairings; prevent hard deletion of referenced types. | Active unit-type taxonomy governs all unit creation validations. | Unique `type_code`; valid parent-type list. | Must | Unit types configurable without code changes; referenced types protected. | `MOD-01` |
| **`FR-DEPT-002`** Create Draft Organizational Unit / Department | Create a new `org_units` + `departments` master record in `DRAFT` state with official name (`en`/`gu`), unit type, institutional code, and proposed primary parent. | `RL-D01`, `RL-D03` | Active parent unit; valid unit type. | Assign UUIDv7 `org_unit_id`, reserve unique code in `department_identifiers`, link parent, save `DRAFT`. | Draft department created and queued for verification. | Unique active `org_code`; valid parent-type rule; `Idempotency-Key`. | Must | Draft created cleanly; duplicate codes rejected (`409`). | `FR-DEPT-001` |
| **`FR-DEPT-003`** Manage Multi-Scheme Institutional Identifiers | Store canonical institutional code plus optional external/statutory codes (e.g., AISHE/NIRF/legacy portal code) in `department_identifiers`. | `RL-D01`, `RL-D02` | Existing `org_unit_id`. | Bind typed identifiers (`INTERNAL_CODE`, `LEGACY_CODE`, `STATUTORY_CODE`) with uniqueness per scheme. | Cross-system lookups resolve unambiguously to `org_unit_id`. | Unique `(scheme_code, identifier_value)` for active records. | Must | Duplicate identifier in same scheme rejected (`409`). | `FR-DEPT-002` |
| **`FR-DEPT-004`** Maintain Department Institutional Profile | Maintain `department_profiles` capturing mission/overview, establishment year, academic discipline domain, website URL, and directory visibility. | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | Department exists; actor in org scope. | Update non-structural profile metadata and record diff in `department_audit_events`. | Up-to-date structured institutional profile stored. | Valid URL format; valid `established_year`; sanitized text. | Must | Profile updates reflected in directory with audit trail. | `FR-DEPT-002` |
| **`FR-DEPT-005`** Department Classification & Categorization | Classify departments by functional category (`ACADEMIC`, `INTERDISCIPLINARY`, `RESEARCH_CENTRE`, `PROFESSIONAL`, `CONSTITUENT`, `ADMINISTRATIVE`). | `RL-D01`, `RL-D02` | Department exists. | Assign primary classification and optional secondary domain tags for reporting and policy routing. | Departments filterable by classification across APIs and reports. | Valid controlled classification enum. | Must | Invalid classification rejected (`422`); filter queries accurate. | `FR-DEPT-002` |
| **`FR-DEPT-006`** Department Record Verification Gate | Require independent verification of a `DRAFT` department's metadata, parent mapping, and statutory order reference before activation (`SoD-DEPT-01`). | `RL-D02` | Department in `DRAFT` / `PENDING_VERIFICATION`; verifier != creator; MFA verified. | Review metadata and order ref; transition to `VERIFIED` or return `REVISION_REQUIRED` with comments. | Verified record ready for activation (`FR-DEPT-019`). | `verifier_id != creator_id`; mandatory `verification_notes`. | Must | Self-verification blocked (`403`); decision immutably logged. | `FR-DEPT-002`, `WF-DEPT-03` |
| **`FR-DEPT-007`** Public Institutional Department Directory | Expose read-only public directory listing active faculties, departments, centres, official addresses, and approved public contacts. | Public / All Roles | Active departments with `public_directory_visible = true`. | Return paginated, searchable directory filtered by unit type, parent faculty, or classification. | Clean public directory with zero internal/restricted fields. | Public serializer whitelist enforced. | Must | Restricted contacts/draft units never appear in public endpoint. | `FR-DEPT-004` |
| **`FR-DEPT-008`** Multilingual Organizational Labels (`en`/`gu`) | Store official English (`en`) and Gujarati (`gu`) names and short titles for every organizational unit. | `RL-D01`, `RL-D02`, `RL-D03` | Existing `org_unit_id`. | Persist UTF-8 `name_en` (mandatory) and `name_gu` (optional/configurable) returned per `Accept-Language`. | Bilingual organizational naming supported across MSU DI. | Valid UTF-8; non-empty `name_en`. | Should | API returns localized labels cleanly without mojibake. | `MOD-13` |
| **`FR-DEPT-009`** Department Metadata Versioning | Version substantive profile/classification updates with effective timestamps for longitudinal institutional reporting. | System | Update to `department_profiles`. | Increment `version_no` and retain prior profile snapshot in audit/history. | Historical profile state retrievable by timestamp. | Monotonic `version_no`. | Should | Prior metadata versions reconstructible for auditors. | `FR-DEPT-004` |

### Category B — Organizational Hierarchy (`FR-DEPT-010` – `FR-DEPT-017`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-010`** Faculty / School to Department Mapping | Bind every department to its authoritative parent Faculty, School, Constituent College, or Institute in `department_hierarchies`. | `RL-D01`, `RL-D02`, `RL-D03` | Both parent and child units exist. | Create effective-dated parent-child edge (`relationship_type = PRIMARY_PARENT`) validating allowed unit-type rules. | Clean hierarchical tree linking parent and child units. | Single active `PRIMARY_PARENT` per child; parent must be `ACTIVE`. | Must | Mapping enforced and queryable top-down and bottom-up. | `FR-DEPT-001`, `FR-DEPT-002` |
| **`FR-DEPT-011`** Child Unit & Sub-Section Management | Support nested child units under a department (Academic Units, Lab Sections, Associated Departmental Centres) within configured `max_depth`. | `RL-D01`, `RL-D02`, `RL-D03` | Parent department `ACTIVE`; depth `< max_depth`. | Create child `org_units` linked to parent department and propagate org-scope inheritance. | Multi-level departmental hierarchy supported cleanly. | `child.depth = parent.depth + 1 <= max_depth`. | Must | Depth exceeding `max_depth` rejected (`422`). | `FR-DEPT-010` |
| **`FR-DEPT-012`** Circular Hierarchy Prevention (DAG Guard) | Mathematically validate every hierarchy create/move operation to prevent direct or transitive cycles (`A → B → C → A`). | System | Any parent assignment or reparenting request. | Traverse ancestor chain of proposed parent; reject if target `org_unit_id` appears anywhere in ancestor path. | Organizational graph remains strictly acyclic at all times. | `target_id NOT IN ancestors(proposed_parent_id)` and `target_id != proposed_parent_id`. | Must | Any self-loop or multi-hop cycle rejected (`422 CYCLIC_HIERARCHY`). | `FR-DEPT-010` |
| **`FR-DEPT-013`** Effective-Dated Hierarchy Queries ("As-Of") | Query the exact university organizational tree as it existed on any historical date (`as_of_date`). | `RL-D01`–`RL-D03`, `RL-D07`, `RL-D09`, Consumers | Historical hierarchy edges preserved with `effective_from`/`effective_to`. | Filter edges where `effective_from <= as_of_date AND (effective_to IS NULL OR effective_to >= as_of_date)`. | Accurate point-in-time organizational tree returned. | Valid ISO `YYYY-MM-DD` date. | Must | Historical queries match pre-restructuring parent mappings exactly. | `FR-DEPT-010` |
| **`FR-DEPT-014`** Reparenting / Faculty-School Restructuring | Move a department or child unit from one parent Faculty/School to another via approved restructuring request (`WF-DEPT-10`). | `RL-D01` (request), `RL-D02` (approve) | Approved `department_restructuring_requests` with statutory order ref; MFA verified. | Close old hierarchy edge (`effective_to = cutover_date - 1`), open new edge (`effective_from = cutover_date`), re-validate DAG & depth, notify `MOD-03`/`MOD-07`. | Smooth parent reassignment with full historical lineage. | Zero cycle; `SoD-DEPT-01`; downstream sync event emitted. | Must | Both pre- and post-cutover hierarchies resolve accurately. | `FR-DEPT-012`, `WF-DEPT-10` |
| **`FR-DEPT-015`** Hierarchy Integrity & Orphan Detection | Run automated consistency checks detecting orphaned units, broken parent references, or invalid effective-date gaps. | System, `RL-D01`, `RL-D02`, `RL-D07` | Active `department_hierarchies`. | Scan all non-root units for missing/inactive primary parents or overlapping primary parent windows; surface report. | Zero silent structural corruption. | Non-root `ACTIVE` unit must have `ACTIVE` parent. | Must | Integrity check detects injected orphan/overlap defects 100%. | `FR-DEPT-010` |
| **`FR-DEPT-016`** Hierarchy Correction Workflow | Correct erroneous hierarchy mappings (e.g., data entry mistake during onboarding) via governed correction request with mandatory reason. | `RL-D01`, `RL-D03`, `RL-D02` | `department_change_requests` submitted; MFA verified (`SoD-DEPT-01`). | Apply corrected parent link while preserving prior erroneous link in audit log (zero silent overwrite). | Corrected hierarchy with full audit trail. | Mandatory `correction_reason` & `approval_ref`. | Should | Erroneous mapping fixed transparently and audited. | `FR-DEPT-012`, `WF-DEPT-14` |
| **`FR-DEPT-017`** Subtree & Ancestor Path Resolution API | Provide fast lookup of all descendants (subtree) or ancestors (path to root) for ABAC scope evaluation across `MOD-03`–`MOD-07`. | System, `MOD-01`–`MOD-19` | Valid `org_unit_id`. | Return ordered ancestor chain or paginated descendant list using indexed materialized path / closure query. | Low-latency org-scope authorization across MSU DI. | Valid UUID; active or `as_of_date` filter. | Must | Ancestor/subtree resolution meets `NFR-DEPT-001` latency target. | `FR-DEPT-010`, `MOD-01` |

### Category C — Department Lifecycle (`FR-DEPT-018` – `FR-DEPT-026`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-018`** Enforce Department Lifecycle State Machine | Restrict unit lifecycle transitions strictly to: `DRAFT → VERIFIED → ACTIVE → SUSPENDED → ACTIVE`, `ACTIVE/SUSPENDED → DEACTIVATED`, `ACTIVE → MERGED / DIVIDED → ARCHIVED`. | System | Existing `org_units` row. | Validate every status transition against state whitelist and record `department_status_history`. | Illegal transitions (e.g., `DRAFT → MERGED` or `ARCHIVED → ACTIVE`) blocked. | Whitelist enforced in service & DB constraint. | Must | Invalid transitions return `409 INVALID_STATE_TRANSITION`. | `FR-DEPT-002` |
| **`FR-DEPT-019`** Activate Verified Department | Transition a `VERIFIED` department to `ACTIVE` upon `RL-D02` approval with effective date and governance order ref. | `RL-D02` | Status `VERIFIED`; parent `ACTIVE`; MFA verified (`SoD-DEPT-01`). | Set status `ACTIVE`, publish `ORG_UNIT_ACTIVATED` event to `MOD-02`/`03`/`07`/`13`, log audit. | Department immediately available for academic & faculty mapping. | Mandatory `governance_order_ref` & `effective_from`. | Must | Activated unit appears in directory and downstream feeds. | `FR-DEPT-006`, `WF-DEPT-04` |
| **`FR-DEPT-020`** Temporary Department Suspension | Temporarily suspend a department (halting new admissions/programmes while keeping existing read-only records intact). | `RL-D01` (request), `RL-D02` (approve) | Status `ACTIVE`; MFA verified (`SoD-DEPT-01`). | Transition `ACTIVE → SUSPENDED` with mandatory reason and review date; notify downstream modules (`MOD-02`/`03`/`07`). | No new course/admission creations permitted; existing records remain readable. | Mandatory `suspension_reason` & `order_ref`. | Must | Downstream sync warns on new enrollments; history intact. | `FR-DEPT-018`, `WF-DEPT-05` |
| **`FR-DEPT-021`** Controlled Department Deactivation | Permanently deactivate a discontinued department after pre-deactivation dependency checks with `MOD-03` and `MOD-07`. | `RL-D01`, `RL-D02` | Zero active un-transferred programmes (`MOD-03`) or active primary faculty (`MOD-07`) unless force-closure order attached; MFA verified. | Run dependency pre-check; transition to `DEACTIVATED` with `effective_to`; lock against new associations while preserving read-only history. | Discontinued unit cleanly retired without breaking historical joins. | Dependency check passes or statutory override order cited. | Must | Active dependencies block accidental deactivation (`409`). | `FR-DEPT-018`, `WF-DEPT-06` |
| **`FR-DEPT-022`** Department Renaming with Alias Preservation | Rename an active department while keeping its UUIDv7 constant and recording the prior name as a dated historical alias. | `RL-D01`/`RL-D03` (request), `RL-D02` (approve) | Status `ACTIVE`; statutory order ref; MFA verified. | Update current `name_en`/`name_gu`, append prior name to `department_identifiers` (`HISTORICAL_NAME` with date range), emit `ORG_UNIT_RENAMED` event. | Historical searches by old name resolve seamlessly to the unit. | Non-empty new name; `order_ref` required. | Must | Old name remains searchable; zero broken FKs. | `FR-DEPT-003`, `WF-DEPT-11` |
| **`FR-DEPT-023`** Department Merger (`N → 1`) | Merge two or more active departments into a target existing or newly created successor department under governance approval. | `RL-D01`, `RL-D02` | Approved `department_restructuring_requests` (`TYPE=MERGER`); MFA verified. | Link source units to target via `department_relationships` (`MERGED_INTO`), transition sources to `MERGED` (read-only), emit migration events to `MOD-03`/`07`/`15`. | Complete predecessor-to-successor lineage preserved atomically. | Source != target; all sources `ACTIVE`; `order_ref` required. | Must | Merged units locked read-only; lineage queryable (`TS-DEPT-006`). | `FR-DEPT-018`, `WF-DEPT-12` |
| **`FR-DEPT-024`** Department Division / Split (`1 → N`) | Split one active department into two or more successor departments with explicit lineage links. | `RL-D01`, `RL-D02` | Approved `department_restructuring_requests` (`TYPE=DIVISION`); MFA verified. | Create/activate successor units, record `SPLIT_FROM` relationships, transition original unit to `DIVIDED` (read-only) on cutover date, notify downstream modules. | Transparent 1-to-N organizational history preserved. | At least 2 distinct successor units; `order_ref` required. | Must | Original unit preserved read-only; successors inherit lineage. | `FR-DEPT-018`, `WF-DEPT-13` |
| **`FR-DEPT-025`** Historical Preservation & Archival Strategy | Enforce read-only archival (never physical deletion) for `DEACTIVATED`, `MERGED`, and `DIVIDED` units. | System | Unit in terminal lifecycle state. | Block all write/update mutations on archived units while permitting read-only historical/audit queries indefinitely. | Longitudinal integrity for transcripts, degrees, and audits guaranteed. | DB trigger/guard blocking `DELETE` and post-archive `UPDATE`. | Must | Archived unit remains queryable via `as_of_date` & audit APIs. | `FR-DEPT-021`, `FR-DEPT-023` |
| **`FR-DEPT-026`** Lifecycle Status Change Notification | Emit signed `MOD-13` notifications and integration events upon any department activation, suspension, deactivation, rename, merger, or division. | System (`MOD-08` → `MOD-13`) | Lifecycle transition committed. | Write transactional outbox entry and dispatch scoped bilingual (`en`/`gu`) alert to affected faculty/admins and downstream modules. | Zero silent organizational transitions. | `idempotency_key` per transition event. | Must | Outbox guarantees delivery even during temporary `MOD-13` outage. | `MOD-13` |

### Category D — Leadership and Governance (`FR-DEPT-027` – `FR-DEPT-034`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-027`** Assign Department Leadership Reference | Assign an authorized leader (`HEAD_OF_DEPARTMENT`, `INCHARGE_HOD`, `DEAN`, `PRINCIPAL`, `DIRECTOR`, `COORDINATOR`) to an org unit with effective tenure dates and `MOD-17`/ADM appointment order reference. | `RL-D01`/`RL-D03` (nominate), `RL-D02` (approve) | Active org unit; verified faculty `user_id` (`MOD-01`/`MOD-07`); MFA verified. | Create `department_leadership_assignments` record referencing `appointment_order_ref` and sync authority scope to `MOD-01`/`06`/`07`. | Active leadership role authoritatively bound to unit. | Single active `PRIMARY` leader per leadership role; `effective_from <= effective_to`. | Must | Overlapping primary HOD appointments rejected (`409`). | `MOD-07`, `MOD-17`, `WF-DEPT-08` |
| **`FR-DEPT-028`** Leadership Replacement & Handover | Replace an outgoing leader with a successor cleanly on a cutover date while closing the outgoing tenure and revoking scoped HOD permissions automatically. | `RL-D01`, `RL-D02` | Active leadership assignment; verified successor; MFA verified (`SoD-DEPT-01`). | Set `effective_to` on outgoing assignment, activate successor on `effective_from`, emit `LEADERSHIP_CHANGED` event to `MOD-01`/`06`/`07`/`13`. | Zero gap or dual-HOD overlap; old HOD loses dept approval scope on cutover. | Non-overlapping effective dates; mandatory `order_ref`. | Must | Outgoing leader's HOD scope revoked; history intact (`TS-DEPT-005`). | `FR-DEPT-027`, `WF-DEPT-09` |
| **`FR-DEPT-029`** Acting / In-Charge Temporary Leadership | Support time-bounded `ACTING` / `INCHARGE` leadership delegation (e.g., when permanent HOD is on extended leave) with automatic expiry. | `RL-D03`, `RL-D02` | Active org unit; valid date window. | Record `assignment_type = ACTING` with mandatory `effective_to`; automatically expire acting authority when window ends. | Operational continuity during leadership absence. | Mandatory `effective_to`; cannot exceed policy max acting duration without renewal. | Must | Acting authority expires automatically and logs audit event. | `FR-DEPT-027` |
| **`FR-DEPT-030`** Leadership Tenure History Preservation | Maintain complete chronological history of all past and current Heads of Department, Deans, Principals, and Directors per org unit. | System, `RL-D01`–`RL-D05`, `RL-D07` | Leadership assignments recorded. | Retain all closed assignments read-only with tenure dates, role, and appointment order reference. | Transparent historical leadership record for institutional archives and audits. | Append-only tenure history; zero deletion. | Must | Full leadership timeline queryable by org unit and date. | `FR-DEPT-027` |
| **`FR-DEPT-031`** Department Governance Rules Configuration | Configure department-specific governance rules (`department_governance_rules`) such as approval routing chains, quorum flags, and escalation targets (`HOD → Dean → Central Governance`). | `RL-D02`, `RL-D03`, `RL-D05` | Active org unit. | Store effective-dated routing rules specifying approver roles and escalation SLAs for departmental workflows. | Consistent, auditable governance routing without hardcoding. | Valid role codes; escalation target must be ancestor/central authority. | Must | Rules resolved deterministically by workflows in `MOD-08` & consumers. | `FR-DEPT-010` |
| **`FR-DEPT-032`** Approval Authority Reference Registry | Maintain `department_approval_references` linking structural decisions to official institutional orders (e.g., Syndicate/Senate resolution ref, ADM notification ref). | `RL-D01`, `RL-D02` | Any structural or leadership approval. | Store `order_ref_no`, `issuing_authority`, `order_date`, `document_vault_ref?`, and linked entity ID. | Every major organizational mutation is backed by an auditable institutional order ref. | Non-empty `order_ref_no` and valid `order_date`. | Must | Structural approvals without order ref rejected (`422`). | `FR-DEPT-006`, `FR-DEPT-027` |
| **`FR-DEPT-033`** Leadership Tenure Expiry Alerts | Detect leadership tenures approaching `effective_to` (e.g., `T-30`, `T-7` days) and alert `RL-D02`/`RL-D03` via `MOD-13`. | System (`MOD-08` → `MOD-13`) | Active leadership assignments with `effective_to`. | Run daily scheduled scan and emit deduplicated bilingual renewal/handover reminders. | Prevents accidental leadership vacancies in approval queues. | Deduplicated by `(assignment_id, reminder_window)`. | Should | Reminders dispatched cleanly via `MOD-13` outbox. | `FR-DEPT-027`, `MOD-13` |
| **`FR-DEPT-034`** Synchronize Leadership Scopes to `MOD-01` & Consumers | Publish signed `LEADERSHIP_SCOPE_UPDATED` events to `MOD-01`, `MOD-04`, `MOD-06`, and `MOD-07` whenever HOD/Dean assignments change. | System (`MOD-08` → Consumers) | Leadership assignment activated/closed. | Emit signed event payload `{org_unit_id, user_id, role, action: GRANT/REVOKE, effective_at}` via transactional outbox. | Downstream ABAC scopes stay synchronized with zero stale privileges. | Signed payload; idempotent consumer handling. | Must | Outbox retries until downstream modules acknowledge. | `MOD-01`, `MOD-06`, `MOD-07` |

### Category E — Department Administration (`FR-DEPT-035` – `FR-DEPT-042`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-035`** Manage Official Department Contact Information | Maintain `department_contacts` (`OFFICIAL_EMAIL`, `OFFICE_PHONE`, `HELPDESK_EMAIL`, `EMERGENCY_INTERNAL`) with explicit `visibility_tier` (`PUBLIC`/`INTERNAL`). | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | Active department; actor in scope. | Create/update official institutional contact channels; prohibit storing personal private staff phone numbers in department contact tables. | Accurate official department contacts separated by visibility tier. | Valid email/phone format; `visibility_tier` mandatory. | Must | Public directory returns only `PUBLIC` contacts; internal contacts restricted. | `FR-DEPT-007`, `WF-DEPT-15` |
| **`FR-DEPT-036`** Manage Department Office & Campus Address | Maintain `department_addresses` capturing campus name, building, floor/room range, postal address, and office working hours. | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | Active department. | Store primary and optional annex office addresses with effective dates and public visibility flag. | Clear physical location metadata for students, faculty, and exam centres. | Non-empty campus/building; valid working-hour text. | Must | Primary office address displayed accurately in directory. | `FR-DEPT-007` |
| **`FR-DEPT-037`** Official Communication Channel Registration | Register official department communication channels (official notice email alias, public web page URL, official `MOD-13` broadcast topic ID). | `RL-D03`, `RL-D04`, `RL-D05` | Active department. | Store verified institutional communication endpoints linked to `MOD-13` topic routing. | Scoped official department announcements route reliably. | Valid HTTPS URL / institutional domain policy check. | Should | Unverified external personal links rejected (`422`). | `MOD-13` |
| **`FR-DEPT-038`** Department-Level Operational Settings | Maintain configurable key-value `department_administrative_settings` (e.g., default language preference `en`/`gu`, office hours template, approval SLA days) scoped strictly to `MOD-08` operations. | `RL-D04`, `RL-D05`, `RL-D03` | Active department. | Manage typed settings validated against a central setting schema; `HOD` (`RL-D05`) approves sensitive setting changes. | Controlled department customization without breaking university standards. | Setting key must exist in registered schema; typed value validation. | Should | Unknown or out-of-range setting keys rejected (`422`). | `FR-DEPT-031` |
| **`FR-DEPT-039`** Submit Department Data Correction Request | Allow `RL-D04`, `RL-D05`, or `RL-D06` to submit a structured `department_change_requests` ticket when official read-only department metadata needs correction. | `RL-D04`, `RL-D05`, `RL-D06` | Active department. | Log target field, current value, proposed value, justification, and optional supporting order ref; route to `RL-D01`/`RL-D02`. | Governed self-service correction without granting direct master-write privileges. | Mandatory justification (`>= 15` chars); `Idempotency-Key`. | Must | Request tracked through review/approval with audit events (`WF-DEPT-17`). | `WF-DEPT-17` |
| **`FR-DEPT-040`** Review & Decide Department Change Requests | Allow `RL-D02` (or `RL-D03` for non-structural fields) to approve or reject `department_change_requests` (`SoD-DEPT-01`). | `RL-D02`, `RL-D03` | Pending request; MFA verified; `decider != requester`. | Apply approved changes atomically (or mark `REJECTED` with reason) and notify requester via `MOD-13`. | Controlled, auditable master-data maintenance. | `SoD-DEPT-01` enforced; mandatory decision remarks. | Must | Approved correction updates target entity atomically and logs audit. | `FR-DEPT-039` |
| **`FR-DEPT-041`** Department Administrative Staff Scope Binding | Bind `RL-D04` (Department Administrator) and `RL-D03` (Faculty Administrator) operational roles strictly to specific `org_unit_id` scopes. | `RL-D01`, `RL-D02`, `RL-D05` | Verified `MOD-01` staff user ID. | Record effective-dated admin scope binding and emit update to `MOD-01` ABAC store. | Guarantees least-privilege department-scoped administration. | Admin user cannot self-expand scope; expires cleanly on transfer. | Must | Cross-department access blocked (`403`, `TS-DEPT-008`). | `MOD-01` |
| **`FR-DEPT-042`** Department Notice & Document Reference Registry | Store classified references to official department governance circulars/notices (using encrypted vault refs, never raw unvalidated binaries in DB). | `RL-D02`, `RL-D03`, `RL-D05` | Approved order/circular metadata. | Attach SHA-256 checksummed document reference with classification (`PUBLIC`/`INTERNAL`/`RESTRICTED`) and retention tag. | Auditable linkage between org records and official institutional orders. | Allowed MIME/checksum validation; role-gated download. | Should | Restricted governance docs blocked from unauthorized roles (`403`). | `FR-DEPT-032`, `MOD-19` |

### Category F — Academic Integration (`FR-DEPT-043` – `FR-DEPT-049`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-043`** Publish Canonical Org Hierarchy to `MOD-03` | Expose signed read-only organizational hierarchy & status feeds to `MOD-03` (Academic Management) so programmes and courses anchor to verified `faculty_id` and `department_id`. | `MOD-03` Service | Active `MOD-08` org units. | Serve versioned org catalog API + emit lifecycle events (`ACTIVATED`, `SUSPENDED`, `RENAMED`, `MERGED`, `DIVIDED`). | Zero duplicate faculty/department master tables in `MOD-03`. | Service JWT + scope `org:read`. | Must | `MOD-03` resolves valid active departments deterministically. | `MOD-03` |
| **`FR-DEPT-044`** Sync Read-Only Academic Programme Associations | Consume read-only programme ownership summary references (`mod03_programme_id`, `programme_code`, `level`, `status`) from `MOD-03` into `department_academic_associations`. | System (`MOD-03` → `MOD-08`) | Signed `MOD-03` programme event. | Upsert read-only reference mapping enabling department-level programme counts and dependency checks without duplicating curricula. | Accurate department-to-programme visibility with zero circular writes. | Signed `MOD-03` payload; strictly read-only in `MOD-08`. | Must | `MOD-03` remains sole programme master; `MOD-08` checks active programmes before deactivation. | `FR-DEPT-021`, `MOD-03` |
| **`FR-DEPT-045`** Sync Read-Only Course Ownership Counts | Consume aggregated active course counts per department from `MOD-03` for organizational summary reporting and restructuring impact analysis. | System (`MOD-03` → `MOD-08`) | Active `MOD-03` course catalogue. | Store lightweight reference summary (`active_course_count`, `semester_id`, `synced_at_utc`) without copying course syllabi/credits. | Leadership sees department academic footprint cleanly. | Non-negative counts; timestamped sync version. | Should | Outage of `MOD-03` retains last synced count with `sync_stale` flag. | `MOD-03` |
| **`FR-DEPT-046`** Pre-Restructuring Academic Impact Check | Query `MOD-03` before approving any department deactivation, merger, or division to report active programmes, courses, and enrolled cohorts impacted. | System (`MOD-08` → `MOD-03`), `RL-D02` | Pending restructuring or deactivation request. | Retrieve impact summary from `MOD-03` and attach to `department_restructuring_requests` prior to `RL-D02` sign-off. | Prevents breaking active student academic registrations. | Mandatory impact check record before final approval. | Must | Deactivation blocked if unaddressed active programmes exist (`409`). | `FR-DEPT-021`, `FR-DEPT-023`, `MOD-03` |
| **`FR-DEPT-047`** Provide Department Context to `MOD-02` Admissions | Expose active admitting faculties/departments and public contact info to `MOD-02` (Admission Management) for admission catalog mapping. | `MOD-02` Service | Active departments with `ACTIVE` status. | Serve read-only org unit & campus metadata (`org_unit_id`, `name_en/gu`, `parent_faculty_id`, `status`). | `MOD-02` never lists `DRAFT`, `SUSPENDED`, or `DEACTIVATED` units for new admissions. | Filter strictly `status == ACTIVE`. | Must | Suspended department immediately excluded from new admission catalogs. | `MOD-02` |
| **`FR-DEPT-048`** Provide Department Context to `MOD-04` Examinations | Expose canonical org units, HOD/Dean bindings, and campus locations to `MOD-04` (Examination Management) for centre mapping and departmental marks sign-off scopes. | `MOD-04` Service | Active org units & leadership assignments. | Serve signed org & leadership scope feed (`department_id`, `faculty_id`, `active_hod_user_id`, `active_dean_user_id`). | `MOD-04` enforces exact departmental boundaries without duplicating org tables. | Service JWT + scope `org:governance:read`. | Must | Leadership handover updates `MOD-04` scope cleanly. | `MOD-04`, `FR-DEPT-034` |
| **`FR-DEPT-049`** Provide Department Context to `MOD-06` Attendance | Expose org hierarchy and HOD/Department Admin authority scopes to `MOD-06` (Attendance Management) for departmental attendance monitoring and correction approvals. | `MOD-06` Service | Active org units & admin/leadership bindings. | Serve signed org hierarchy + `RL-D04`/`RL-D05` scope bindings. | `MOD-06` ABAC boundaries stay 100% aligned with `MOD-08`. | Service JWT + scope `org:governance:read`. | Must | Department reassignment updates `MOD-06` approval queues automatically. | `MOD-06`, `FR-DEPT-034` |

### Category G — Faculty Integration (`FR-DEPT-050` – `FR-DEPT-055`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-050`** Sync Read-Only Faculty-Department Affiliations from `MOD-07` | Consume signed primary, secondary, and visiting faculty-department association references from `MOD-07` into `department_faculty_associations`. | System (`MOD-07` → `MOD-08`) | Signed `MOD-07` association event (`FR-FAC-005`). | Upsert read-only affiliation reference (`faculty_id`, `association_type`, `effective_from`, `effective_to`, `status`) without duplicating faculty PII. | Department knows its affiliated faculty roster and headcount cleanly. | Zero private faculty phone/address/HR fields stored in `MOD-08`. | Must | `MOD-07` remains faculty portal owner; `MOD-08` holds minimal org affiliation ref. | `MOD-07` |
| **`FR-DEPT-051`** Department-Level Public Faculty Directory Reference | Expose department-scoped links/references to public faculty profiles served by `MOD-07` `/api/v1/faculty/directory?department_id=...`. | Public / All Roles | Active department. | Return public department profile with affiliated faculty count and canonical query reference to `MOD-07` public directory. | Unified navigation from department to faculty without duplicating faculty profile data. | Zero private PII exposed. | Must | Department directory links accurately to `MOD-07` public profiles. | `FR-DEPT-007`, `MOD-07` |
| **`FR-DEPT-052`** Pre-Restructuring Faculty Affiliation Impact Check | Check active `department_faculty_associations` before approving department deactivation, merger, or division and emit transfer handoff events to `MOD-07`/`MOD-17`. | System (`MOD-08` → `MOD-07`), `RL-D02` | Pending deactivation/merger/division. | Enumerate active primary/secondary faculty counts and require explicit transition plan before `RL-D02` approval. | Prevents orphaned faculty accounts during restructuring. | Active primary faculty blocks unmapped deactivation (`409`). | Must | Approved merger emits successor department mapping to `MOD-07`. | `FR-DEPT-021`, `FR-DEPT-023`, `MOD-07` |
| **`FR-DEPT-053`** Primary vs. Secondary Affiliation Summary | Report department faculty affiliation counts segmented by `PRIMARY`, `SECONDARY`, and `VISITING` association types. | `RL-D01`–`RL-D05`, `RL-D07`, `RL-D09` | Synced `department_faculty_associations`. | Aggregate active affiliations per department using exact integer counts. | Accurate interdisciplinary & visiting staffing visibility. | Scoped to actor's org boundary. | Should | Counts match `MOD-07` active associations 100%. | `FR-DEPT-050` |
| **`FR-DEPT-054`** Validate Department Eligibility for Leadership Nomination | Verify that a faculty member nominated as `HOD` (`FR-DEPT-027`) holds an active verified `MOD-07` identity and valid institutional eligibility. | System (`MOD-08` → `MOD-07`) | Leadership nomination submitted. | Call `MOD-07` read-only status check confirming faculty account is `ACTIVE` (not `SUSPENDED`/`REVOKED`). | Suspended/revoked accounts cannot be appointed as department leaders. | `faculty.account_status == ACTIVE`. | Must | Nominating suspended/unknown faculty rejected (`422`). | `FR-DEPT-027`, `MOD-07` |
| **`FR-DEPT-055`** Sync Department Context for Research & Welfare (`MOD-15`, `MOD-09`) | Expose canonical `org_unit_id` and active leadership references to `MOD-15` (Research & Innovation) and `MOD-09` (Scholarship & Student Welfare). | `MOD-09`, `MOD-15` Services | Active org units. | Provide read-only org catalog & HOD reference feed for departmental research affiliations and welfare verification routing. | Consistent org IDs across research and student welfare modules. | Service JWT + `org:read` scope. | Should | Both modules resolve active departments cleanly without duplication. | `MOD-09`, `MOD-15` |

### Category H — Interdepartmental Coordination (`FR-DEPT-056` – `FR-DEPT-062`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-056`** Define Cross-Department Relationships | Model non-hierarchical horizontal relationships (`department_relationships`) such as `COLLABORATES_WITH`, `SHARED_ACADEMIC_UNIT`, `INTERDISCIPLINARY_PARTNER`, `SHARED_FACILITY_HOST`. | `RL-D02`, `RL-D03`, `RL-D05` | Both source and target departments `ACTIVE`. | Create effective-dated relationship record with scope description, mutual endorsement status, and review date. | Structured cross-department ties distinct from parent-child hierarchy. | `source_org_unit_id != target_org_unit_id`; no duplicate active identical type. | Must | Horizontal links never confuse parent-child hierarchy or ABAC isolation. | `FR-DEPT-010` |
| **`FR-DEPT-057`** Submit Interdepartmental Coordination Request | Allow `RL-D04` or `RL-D05` to submit a formal coordination request to another department (e.g., joint seminar, shared lab slot reference, interdisciplinary course hosting coordination). | `RL-D04`, `RL-D05` | Both departments `ACTIVE`. | Create `department_coordination_requests` (`PENDING_TARGET_REVIEW`), notify target `HOD` (`RL-D05`) via `MOD-13`, and track lifecycle. | Auditable, formal cross-department coordination without informal email silos. | Mandatory purpose, target department, and effective window. | Must | Request routed to target HOD and logged (`WF-DEPT-16`). | `WF-DEPT-16`, `MOD-13` |
| **`FR-DEPT-058`** Approve or Reject Coordination Request | Allow target department's `RL-D05` (HOD) (and `RL-D03` if cross-faculty) to approve or reject an incoming coordination request. | `RL-D05`, `RL-D03` | Pending request targeting actor's department; MFA verified. | Transition request to `APPROVED` (creating active `department_relationships` entry) or `REJECTED` with documented reason; notify initiating dept. | Mutual consent enforced for all interdepartmental agreements. | Target HOD must belong to `target_org_unit_id`. | Must | Unilateral cross-department binding impossible (`403`). | `FR-DEPT-057` |
| **`FR-DEPT-059`** Register Shared Academic Units & Centres | Associate an interdisciplinary centre or shared academic unit with multiple participating departments while keeping one authoritative administrative parent. | `RL-D01`, `RL-D02` | Participating units `ACTIVE`. | Bind primary administrative parent in `department_hierarchies` and participating departments via `PARTICIPATING_UNIT` relationships. | Clean governance ownership + multi-department visibility. | Single primary parent invariant preserved (`FR-DEPT-010`). | Should | Participating departments view shared unit metadata cleanly. | `FR-DEPT-010`, `FR-DEPT-056` |
| **`FR-DEPT-060`** Shared Institutional Facility References | Maintain read-only metadata references to shared departmental facilities (e.g., central instrumentation lab, seminar hall, computer lab) owned/hosted by a department. | `RL-D04`, `RL-D05`, `RL-D03` | Active hosting department. | Record `facility_code`, `facility_name`, `hosting_org_unit_id`, `access_policy_summary`, and `sharing_enabled` flag (booking engine stays outside `MOD-08`). | Discoverable shared facilities directory across departments. | Unique `facility_code` per host department. | Could | Shared facility refs discoverable without duplicating room-booking logic. | `FR-DEPT-056` |
| **`FR-DEPT-061`** Interdepartmental Relationship Renewal & Termination | Support scheduled review, renewal, or early termination of cross-department relationships with mutual notification. | `RL-D05`, `RL-D03`, `RL-D02` | Active `department_relationships` row. | Close relationship with `effective_to` and `termination_reason`; preserve historical record read-only and alert both departments via `MOD-13`. | Clean relationship lifecycle without dangling ties. | Mandatory `termination_reason`. | Should | Terminated relationships remain visible in historical reports. | `FR-DEPT-056` |
| **`FR-DEPT-062`** Prevent Implicit Cross-Department Privilege Bleed | Guarantee that an active interdepartmental coordination relationship NEVER automatically grants `RL-D04`/`RL-D05` write or administrative permissions inside the partner department. | System | Active `department_relationships`. | Restrict ABAC write/approval policies strictly to `PRIMARY` org scope; horizontal links grant read-only coordination visibility only. | Zero lateral privilege escalation across departments. | Automated negative authz test (`TS-DEPT-008`). | Must | Partner HOD attempting write in peer dept receives `403`. | `FR-DEPT-041`, `FR-DEPT-056` |

### Category I — Department Analytics & Reporting (`FR-DEPT-063` – `FR-DEPT-070`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-063`** Organizational Hierarchy & Tree Export Report | Generate structured JSON/CSV organizational hierarchy reports showing parent-child trees, depths, unit types, codes, and effective dates (current or `as_of_date`). | `RL-D01`–`RL-D03`, `RL-D07`, `RL-D09` | Authenticated authorized role. | Compile deterministic hierarchy export with CSV formula-injection neutralization and audit log entry. | Ready-to-use institutional org chart dataset. | Valid `as_of_date` & scope filter. | Must | Export matches live/historical tree 100%. | `FR-DEPT-013` |
| **`FR-DEPT-064`** Department Status & Lifecycle Distribution Report | Produce summary reports of units grouped by `org_unit_type`, parent faculty, and lifecycle status (`ACTIVE`, `SUSPENDED`, `DEACTIVATED`, `MERGED`, `DIVIDED`). | `RL-D01`–`RL-D03`, `RL-D07`, `RL-D09` | Active/historical org units. | Aggregate exact unit counts and list pending draft/verification queues. | Executive visibility into university organizational health. | Scope-filtered by actor's org boundary. | Must | Counts reconcile 100% against `org_units` table. | `FR-DEPT-018` |
| **`FR-DEPT-065`** Leadership Tenure & Vacancy Report | Report current leadership assignments, upcoming tenure expiries (`<= 60 days`), acting assignments, and active units lacking a primary leader. | `RL-D01`, `RL-D02`, `RL-D03`, `RL-D07` | MFA verified. | Scan active org units against `department_leadership_assignments` and flag vacancies/expiries. | Proactive governance continuity across faculties and departments. | Scoped to actor's faculty or university-wide (`RL-D01`/`02`/`07`). | Must | Unassigned active departments flagged accurately. | `FR-DEPT-027`, `FR-DEPT-033` |
| **`FR-DEPT-066`** Organizational Restructuring & Change History Report | Export chronological report of all department renamings, reparentings, mergers, divisions, and deactivations with linked governance order references. | `RL-D01`, `RL-D02`, `RL-D07` | MFA verified. | Compile timeline from `department_status_history`, `department_restructuring_requests`, and `department_approval_references`. | Complete statutory history for NAAC/IQAC/Senate/Syndicate reporting. | Date-bounded filter; immutable audit log on export. | Must | Every restructuring event includes `order_ref` and approver ID. | `FR-DEPT-022`–`FR-DEPT-024` |
| **`FR-DEPT-067`** Department Data Quality & Completeness Report | Evaluate completeness of department profiles (missing `name_gu`, missing active leader, missing official contact/address, stale `MOD-03`/`MOD-07` sync). | `RL-D01`–`RL-D05`, `RL-D07` | Active org units. | Compute rule-based data-quality score per unit and itemize missing required/recommended fields. | Enables proactive master-data hygiene across departments. | Transparent rule list; scoped to actor's org boundary. | Should | Missing fields flagged deterministically without false positives. | `FR-DEPT-004`, `FR-DEPT-015` |
| **`FR-DEPT-068`** Department Affiliation & Academic Association Summary | Generate per-department summary combining active programme/course counts (`MOD-03`), primary/secondary/visiting faculty counts (`MOD-07`), and active coordination ties. | `RL-D01`–`RL-D05`, `RL-D07`, `RL-D09` | Synced `MOD-03` & `MOD-07` references. | Aggregate non-PII organizational metrics with explicit `last_synced_at_utc` provenance timestamps. | Holistic department overview without duplicating student/faculty PII. | Zero personal PII in report output. | Must | Metrics match upstream synced snapshots and note stale syncs cleanly. | `FR-DEPT-044`, `FR-DEPT-050` |
| **`FR-DEPT-069`** Publish Authorized Organizational Feed to `MOD-18` | Deliver canonical organizational dimension tables (unit IDs, parent IDs, types, statuses, effective dates, non-PII aggregate counts) to `MOD-18` (University Analytics). | System (`MOD-08` → `MOD-18`) | Scheduled analytics sync or structural change event. | Push clean organizational dimension payload stripped of restricted internal contacts and personnel references. | `MOD-18` slices all university analytics by authoritative `MOD-08` hierarchy. | Schema guard blocks restricted fields (`422`). | Must | `MOD-18` remains sole BI platform; zero duplicate BI engine in `MOD-08`. | `MOD-18` |
| **`FR-DEPT-070`** Audited Report Export Controls | Log every non-public organizational report export (`actor`, `role`, `report_type`, `filter_hash`, `row_count`, `timestamp`) in `department_audit_events`. | System | Any non-public report download. | Write audit event prior to streaming CSV/JSON output; neutralize formula injection. | Full governance accountability for data exports. | Audit write failure aborts export (`500`). | Must | 100% of restricted/internal exports traceable by `RL-D07`. | `FR-DEPT-071` |

### Category J — Audit and Data Governance (`FR-DEPT-071` – `FR-DEPT-080`)

| ID & Title | Detailed Description | Actor | Preconditions | Main Behavior | Expected Result | Validation Rules | Priority | Acceptance Criteria | Related Refs |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-DEPT-071`** Immutable Hash-Chained Organizational Audit Log | Record every create, update, verification, lifecycle transition, hierarchy move, leadership change, approval, and restricted export in append-only `department_audit_events`. | System | Any governed mutation or restricted read/export. | Persist `before_json`, `after_json`, `actor_user_id`, `actor_role`, `correlation_id`, `prev_event_sha256`, and `event_sha256` atomically in the same DB transaction. | Cryptographically tamper-evident organizational audit trail. | DB trigger prohibits `UPDATE`/`DELETE` on audit table. | Must | Hash chain verifies end-to-end with zero broken links. | `MOD-19` |
| **`FR-DEPT-072`** Real-Time Security & Audit Forwarding to `MOD-19` | Ship `department_audit_events` and high-severity security events (unauthorized hierarchy edits, SoD violations, cross-dept `403` bursts) to `MOD-19` SIEM. | System (`MOD-08` → `MOD-19`) | Audit/security event generated. | Stream signed events over TLS `1.3` with local append-only buffer if `MOD-19` is temporarily unreachable. | Centralized security monitoring and incident response readiness. | Signed payload; tamper alert on buffer overflow. | Must | High-severity `403` / SoD events visible in `MOD-19` feed. | `MOD-19` |
| **`FR-DEPT-073`** Auditor Read-Only Historical Inspection | Provide `RL-D07` (Read-Only Institutional Auditor) university-wide read-only access to all org histories, approvals, restructuring requests, and audit events. | `RL-D07` | MFA verified. | Serve paginated, filterable read-only views across all `MOD-08` tables while logging auditor queries. | Independent governance auditability without any write risk. | Zero write endpoints accessible by `RL-D07` (`403`). | Must | Auditor reconstructs any department's complete history (`WF-DEPT-18`). | `WF-DEPT-18` |
| **`FR-DEPT-074`** Concurrency Control via Optimistic Locking | Prevent lost updates when two administrators edit the same department profile or hierarchy concurrently using `ETag` / `row_version`. | System | Any `PUT`/`PATCH`/`POST` state mutation. | Require matching `If-Match` / `row_version`; increment version atomically on commit. | Concurrent conflicting edits never silently overwrite each other. | Mismatched `row_version` returns `409 CONCURRENCY_CONFLICT`. | Must | Concurrent update test verifies second stale write fails cleanly. | `NFR-DEPT-009` |
| **`FR-DEPT-075`** Mandatory Governance Approval Reference Enforcement | Block activation, renaming, reparenting, merger, division, deactivation, or primary leadership assignment unless linked to a verified `department_approval_references` record. | System | Any Tier-1 structural or leadership transition. | Validate non-empty `order_ref_no` and independent `RL-D02` approval before committing transition. | Zero undocumented or informal structural changes. | Missing approval ref returns `422 GOVERNANCE_ORDER_REQUIRED`. | Must | Unapproved structural mutations blocked 100% at API & service layers. | `FR-DEPT-032` |
| **`FR-DEPT-076`** Idempotent Outbox Event Publishing | Publish all cross-module organizational events (`MOD-02`–`MOD-19`) via a transactional outbox table (`department_outbox_events`) with `idempotency_key`. | System | Any committed org/leadership state change. | Write domain mutation + outbox event in one ACID transaction; async worker delivers with exponential backoff. | Zero drift between `MOD-08` DB and downstream subscribers during network faults. | Unique `idempotency_key`; dead-letter alert after max retries. | Must | Simulated downstream failure recovers automatically (`TS-DEPT-010`). | `NFR-DEPT-004` |
| **`FR-DEPT-077`** Strict Record Ownership Metadata | Stamp every `org_units` and child configuration row with `created_by`, `verified_by`, `approved_by`, `owning_governance_body`, and UTC timestamps. | System | Every record creation/approval. | Populate immutable attribution columns server-side from verified JWT claims (ignoring client-supplied actor fields). | Unambiguous accountability for every master-data record. | Client-supplied `created_by`/`approved_by` ignored/rejected. | Must | Attribution always matches verified JWT subject. | `FR-DEPT-071` |
| **`FR-DEPT-078`** Automated Stale-Relationship & Sync-Drift Detection | Periodically compare `MOD-08` org versions against downstream consumer acknowledgements (`MOD-03`, `MOD-04`, `MOD-06`, `MOD-07`) to detect stale organizational caches. | System, `RL-D01`, `RL-D08` | Active outbox & consumer acks. | Flag any consumer lagging beyond configurable SLA (e.g., `> 15 min`) and alert `RL-D08`/`MOD-19`. | Prevents stale org structures from causing authorization or reporting errors. | Configurable lag threshold; automated alert. | Should | Simulated consumer lag surfaces alert cleanly. | `FR-DEPT-076` |
| **`FR-DEPT-079`** Controlled Data Retention & Legal Hold Flag | Support configurable retention classes and a `legal_hold` flag preventing any archival purge of records under active statutory/audit inquiry. | `RL-D02`, `RL-D07` | MFA verified. | Mark target records `legal_hold = true` (logged immutably) blocking automated cleanup jobs until formally released. | Protects institutional governance evidence during audits/disputes. | Only `RL-D02` (with order ref) may release legal hold. | Should | Purging job skips `legal_hold` records 100%. | `FR-DEPT-025` |
| **`FR-DEPT-080`** Central Governance Synchronization with `MOD-17` | Synchronize authoritative institutional governance orders (Senate/Syndicate resolutions, ADM leadership orders) read-only from `MOD-17` when available. | System (`MOD-17` → `MOD-08`) | Signed `MOD-17` governance order feed. | Pre-populate verified `department_approval_references` from `MOD-17` orders without duplicating `MOD-17` HR/meeting workflows. | Seamless bridge between central administration and organizational master. | Signed `MOD-17` payload; manual verified entry fallback when offline. | Should | `MOD-17` remains central admin owner; zero circular dependency. | `MOD-17`, `FR-DEPT-032` |

---

## 10. Business Rules

1. **`BR-DEPT-01` (Single Root & Single Active Primary Parent):** Every active non-root organizational unit MUST have exactly one active `PRIMARY_PARENT` in `department_hierarchies`.
2. **`BR-DEPT-02` (Strict Acyclicity):** An organizational unit can never be its own parent or descendant at any depth.
3. **`BR-DEPT-03` (Immutable Surrogate Identity):** `org_unit_id` (UUIDv7) never changes across renames or reparentings; historical names are preserved as dated aliases.
4. **`BR-DEPT-04` (No Physical Deletion):** No department or organizational unit with historical or active references may ever be hard-deleted.
5. **`BR-DEPT-05` (Dependency-Safe Retirement):** Deactivation, merger, or division requires explicit `MOD-03` (programmes/courses) and `MOD-07` (faculty affiliations) impact verification prior to `RL-D02` approval.
6. **`BR-DEPT-06` (Single Active Primary Leader per Role):** At most one active `PRIMARY` leadership assignment per `(org_unit_id, leadership_role)` may exist on any effective date.
7. **`BR-DEPT-07` (No Self-Approval / No Cross-Dept Bleed):** Proposers cannot approve their own structural/leadership requests (`SoD-DEPT-01`), and horizontal coordination links never confer write privileges across departments (`FR-DEPT-062`).
8. **`BR-DEPT-08` (Zero Private Personal PII in Public Directory):** Public organizational endpoints expose only institutional unit metadata and `PUBLIC`-tier official office contacts.

---

## 11. Department Lifecycle Management

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Create Unit (FR-DEPT-002)
    DRAFT --> VERIFIED: Independent Verification (FR-DEPT-006)
    DRAFT --> REJECTED: Verification Failed
    VERIFIED --> ACTIVE: Governance Approval (FR-DEPT-019)
    ACTIVE --> SUSPENDED: Temporary Suspension (FR-DEPT-020)
    SUSPENDED --> ACTIVE: Reinstatement Approval
    ACTIVE --> DEACTIVATED: Discontinued + Dependency Check (FR-DEPT-021)
    SUSPENDED --> DEACTIVATED: Discontinued + Dependency Check
    ACTIVE --> MERGED: Merger N->1 (FR-DEPT-023)
    ACTIVE --> DIVIDED: Division 1->N (FR-DEPT-024)
    DEACTIVATED --> ARCHIVED: Read-Only Preservation (FR-DEPT-025)
    MERGED --> ARCHIVED: Read-Only Preservation
    DIVIDED --> ARCHIVED: Read-Only Preservation
```

- **Active Operations:** Only `ACTIVE` departments may accept new academic programmes (`MOD-03`), new admissions (`MOD-02`), or new primary faculty appointments (`MOD-07`).
- **Suspended Operations:** `SUSPENDED` units freeze new structural/admission additions while allowing ongoing academic cohorts and read-only historical queries to continue cleanly.
- **Terminal / Archived States:** `DEACTIVATED`, `MERGED`, and `DIVIDED` units transition to immutable `ARCHIVED` read-only status preserving 100% referential integrity for historical degrees, marksheets, fee ledgers, and audits.

---

## 12. Governance and Approval Workflows

| Governance Action | Initiating Role(s) | Mandatory Checks | Approving Authority (`SoD-DEPT-01`) | Order Ref Required | Downstream Sync |
| :--- | :--- | :--- | :--- | :--- | :--- |
| New Department Creation & Activation | `RL-D01`, `RL-D03` | Unique code, valid parent type, DAG check | `RL-D02` (MFA) | Yes | `MOD-02`, `03`, `04`, `06`, `07`, `13`, `18` |
| Profile / Office Contact Update | `RL-D04`, `RL-D05`, `RL-D03` | Format & visibility tier validation | `RL-D05` (own dept) / `RL-D03` | No | `MOD-13` (if public notice) |
| Primary Leadership Assignment / Replacement | `RL-D01`, `RL-D03` | Active `MOD-07` faculty, non-overlapping tenure | `RL-D02` (MFA) | Yes (`MOD-17`/ADM ref) | `MOD-01`, `04`, `06`, `07`, `13` |
| Renaming / Reparenting | `RL-D01`, `RL-D03` | DAG check, depth check, alias preservation | `RL-D02` (MFA) | Yes | `MOD-02`, `03`, `04`, `06`, `07`, `13`, `18` |
| Suspension / Deactivation / Merger / Division | `RL-D01` | `MOD-03` programme + `MOD-07` faculty impact check | `RL-D02` (MFA) | Yes (Senate/Syndicate/ADM ref) | All consumers (`MOD-02`–`19`) |
| Interdepartmental Coordination Agreement | `RL-D04`, `RL-D05` | Both units `ACTIVE`; mutual consent | Target `RL-D05` (+ `RL-D03` if cross-faculty) | Optional | `MOD-13` |

---

## 13. Detailed Workflows (`WF-DEPT-01` – `WF-DEPT-18`)

### Governed Department Merger & Downstream Synchronization Sequence

```mermaid
sequenceDiagram
    actor Admin as Central Admin (RL-D01)
    actor Gov as Governance Officer (RL-D02)
    participant Mod8 as MOD-08 Dept Management
    participant Mod3 as MOD-03 Academic
    participant Mod7 as MOD-07 Faculty Portal
    participant Mod13 as MOD-13 Notifications
    participant Mod19 as MOD-19 Audit/SIEM

    Admin->>Mod8: POST /restructuring-requests (TYPE=MERGER, sources, target, order_ref)
    Mod8->>Mod3: Query Active Programmes & Courses Impact
    Mod8->>Mod7: Query Active Faculty Affiliations Impact
    Mod8-->>Admin: 201 Created (PENDING_APPROVAL + Impact Report)
    Gov->>Mod8: POST /restructuring-requests/{id}/approve (MFA + SoD-DEPT-01)
    Mod8->>Mod8: Commit MERGED_INTO Lineage + Mark Sources MERGED + Outbox + Audit Hash
    Mod8->>Mod3: Signed Event (ORG_UNIT_MERGED -> Target ID)
    Mod8->>Mod7: Signed Event (ORG_UNIT_MERGED -> Transfer Plan)
    Mod8->>Mod13: Bilingual Notice to Affected Faculty & Deans
    Mod8->>Mod19: Forward Hash-Chained Audit Event
    Mod8-->>Gov: 200 OK (MERGER_COMPLETED)
```

### Complete Workflow Catalog (`18` Workflows)

| WF ID & Name | Trigger & Initiator | Preconditions | Workflow Steps | AuthZ, Approval & Validation | Success Outcome & Failure Scenarios | Audit Events |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-DEPT-01`** New Department Creation | New unit proposal (`RL-D01`/`RL-D03`). | Active parent unit & valid `org_unit_type`. | 1. Submit name (`en`/`gu`), code, parent, classification, order ref. 2. Validate uniqueness, parent-type rule & DAG. 3. Persist `DRAFT` + `department_identifiers`. | Scope check (`RL-D03` own faculty); `Idempotency-Key`. | **Success:** `DRAFT` created. **Fail:** `409` duplicate code; `422` invalid parent type. | `ORG_UNIT_CREATED` |
| **`WF-DEPT-02`** Department Profile Update | Profile/mission/URL edit (`RL-D04`/`RL-D05`/`RL-D03`). | Unit `ACTIVE`; actor in scope. | 1. Submit updated profile fields + `If-Match` `row_version`. 2. Sanitize & validate formats. 3. Increment version & commit. | ABAC dept/faculty check; optimistic lock (`FR-DEPT-074`). | **Success:** Profile updated. **Fail:** `403` cross-dept; `409` stale version. | `DEPT_PROFILE_UPDATED` |
| **`WF-DEPT-03`** Department Verification | `DRAFT` unit ready (`RL-D02`). | Status `DRAFT`; verifier != creator. | 1. Inspect metadata, parent link & order ref. 2. Approve to `VERIFIED` or return `REVISION_REQUIRED` with comments. | MFA + `SoD-DEPT-01`. | **Success:** `VERIFIED`. **Fail:** `403` self-verification; `422` missing remarks. | `ORG_UNIT_VERIFIED` |
| **`WF-DEPT-04`** Department Activation | Verified unit launch (`RL-D02`). | Status `VERIFIED`; parent `ACTIVE`; order ref linked. | 1. Confirm `effective_from` & order ref. 2. Transition `VERIFIED → ACTIVE`. 3. Emit `ORG_UNIT_ACTIVATED` via outbox. | MFA + `SoD-DEPT-01` + order ref check. | **Success:** `ACTIVE` & synced. **Fail:** `409` inactive parent; `422` missing order ref. | `ORG_UNIT_ACTIVATED` |
| **`WF-DEPT-05`** Department Suspension | Governance pause (`RL-D01` → `RL-D02`). | Status `ACTIVE`; order ref present. | 1. Submit suspension request with reason & review date. 2. `RL-D02` approves (`MFA`). 3. Transition `ACTIVE → SUSPENDED`; notify `MOD-02`/`03`/`07`/`13`. | MFA + `SoD-DEPT-01`. | **Success:** `SUSPENDED` (read-only for new admissions). **Fail:** `409` invalid state. | `ORG_UNIT_SUSPENDED` |
| **`WF-DEPT-06`** Department Deactivation | Unit discontinuation (`RL-D01` → `RL-D02`). | Status `ACTIVE`/`SUSPENDED`. | 1. Run `MOD-03` programme & `MOD-07` faculty dependency checks. 2. Resolve/transfer active dependencies. 3. `RL-D02` approves; transition to `DEACTIVATED` → `ARCHIVED`. | MFA + `SoD-DEPT-01` + dependency check (`FR-DEPT-021`). | **Success:** Archived read-only. **Fail:** `409` active programmes/faculty still bound. | `ORG_UNIT_DEACTIVATED` |
| **`WF-DEPT-07`** Faculty-to-Department Mapping | Parent assignment (`RL-D01`/`RL-D03` → `RL-D02`). | Both units exist; parent `ACTIVE`. | 1. Validate allowed parent-child type, `max_depth`, and DAG acyclicity. 2. Create effective-dated `PRIMARY_PARENT` edge. | DAG guard (`FR-DEPT-012`), single primary parent check. | **Success:** Hierarchy edge active. **Fail:** `422` cycle/depth error; `409` dual parent. | `HIERARCHY_MAPPED` |
| **`WF-DEPT-08`** Department Leadership Assignment | New HOD/Dean/Principal order (`RL-D01`/`RL-D03` → `RL-D02`). | Active unit; active `MOD-07` faculty; appointment order ref. | 1. Validate faculty status (`FR-DEPT-054`) & non-overlapping tenure. 2. `RL-D02` approves (`MFA`). 3. Activate assignment & emit `LEADERSHIP_SCOPE_UPDATED` to `MOD-01`/`04`/`06`/`07`. | MFA + `SoD-DEPT-01` + `MOD-07` active check. | **Success:** Leader active & scoped. **Fail:** `409` overlapping primary leader; `422` suspended faculty. | `LEADERSHIP_ASSIGNED` |
| **`WF-DEPT-09`** Leadership Replacement | Tenure end/rotation (`RL-D01` → `RL-D02`). | Existing active primary leader; verified successor. | 1. Set `effective_to` on outgoing leader and `effective_from` on successor in one transaction. 2. Emit `REVOKE` for old leader & `GRANT` for successor to `MOD-01`/`06`/`07`. 3. Notify via `MOD-13`. | MFA + `SoD-DEPT-01` + non-overlapping dates. | **Success:** Seamless handover; old HOD scope revoked. **Fail:** `409` date overlap. | `LEADERSHIP_REPLACED` |
| **`WF-DEPT-10`** Faculty / School Restructuring | Reparent department (`RL-D01` → `RL-D02`). | Approved restructuring request + order ref. | 1. Validate DAG & target parent `ACTIVE`. 2. Close old `department_hierarchies` edge (`effective_to`), open new edge (`effective_from`). 3. Sync `MOD-03`/`07`/`18`. | MFA + `SoD-DEPT-01` + DAG guard. | **Success:** Reparented cleanly with full `as_of_date` history. **Fail:** `422` cycle. | `ORG_UNIT_REPARENTED` |
| **`WF-DEPT-11`** Department Renaming | Official name change (`RL-D01`/`RL-D03` → `RL-D02`). | Status `ACTIVE`; order ref present. | 1. Update `name_en`/`name_gu`. 2. Archive old name as dated `HISTORICAL_NAME` alias in `department_identifiers`. 3. Emit `ORG_UNIT_RENAMED` via outbox. | MFA + `SoD-DEPT-01` + order ref. | **Success:** Renamed with constant UUIDv7 & preserved alias. **Fail:** `422` blank name. | `ORG_UNIT_RENAMED` |
| **`WF-DEPT-12`** Department Merger (`N → 1`) | Statutory merger (`RL-D01` → `RL-D02`). | All source units `ACTIVE`; `MOD-03`/`07` impact reports attached. | 1. Create/confirm target unit. 2. Link sources via `MERGED_INTO` relationships. 3. Transition sources to `MERGED` (read-only). 4. Publish merger events to `MOD-03`/`07`/`15`/`18`. | MFA + `SoD-DEPT-01` + impact check + order ref. | **Success:** Atomic merger & lineage preserved. **Fail:** `409` source==target or unverified impact. | `ORG_UNIT_MERGED` |
| **`WF-DEPT-13`** Department Division (`1 → N`) | Statutory split (`RL-D01` → `RL-D02`). | Source unit `ACTIVE`; `>= 2` successors defined; impact check done. | 1. Activate successor units. 2. Record `SPLIT_FROM` relationships. 3. Transition original unit to `DIVIDED` (read-only). 4. Emit split events to `MOD-03`/`07`/`18`. | MFA + `SoD-DEPT-01` + `>= 2` successors. | **Success:** Clean 1-to-N split & lineage. **Fail:** `422` `< 2` successors. | `ORG_UNIT_DIVIDED` |
| **`WF-DEPT-14`** Department Hierarchy Correction | Erroneous mapping detected (`RL-D01`/`RL-D03` → `RL-D02`). | Open `department_change_requests` with reason. | 1. Validate corrected parent via DAG guard. 2. Approve & update hierarchy edge preserving prior snapshot in audit log. 3. Sync consumers. | MFA + `SoD-DEPT-01` + DAG guard. | **Success:** Hierarchy fixed without silent overwrite. **Fail:** `422` cycle. | `HIERARCHY_CORRECTED` |
| **`WF-DEPT-15`** Department Administrative Contact Update | Office phone/email/address change (`RL-D04`/`RL-D05`). | Active department; actor in scope. | 1. Submit contact/address update with explicit `visibility_tier` (`PUBLIC`/`INTERNAL`). 2. Validate format & block private personal phone numbers. 3. Commit & update directory. | ABAC dept scope; `HOD` approval if `RL-D04` edits official email. | **Success:** Official contacts updated. **Fail:** `403` cross-dept; `422` invalid email. | `DEPT_CONTACT_UPDATED` |
| **`WF-DEPT-16`** Interdepartmental Coordination Request | Cross-dept initiative (`RL-D04`/`RL-D05` → Target `RL-D05`). | Both departments `ACTIVE`. | 1. Initiating dept submits request. 2. Notify target HOD via `MOD-13`. 3. Target HOD approves (creating `department_relationships`) or rejects with reason. | Target HOD ABAC check (+ `RL-D03` if cross-faculty); zero write-privilege bleed. | **Success:** Mutual coordination active. **Fail:** `403` unauthorized approver. | `COORDINATION_APPROVED` / `REJECTED` |
| **`WF-DEPT-17`** Department Data Correction Request | Error spotted by staff/faculty (`RL-D04`–`RL-D06` → `RL-D02`). | Active department. | 1. Submit `department_change_requests` with field, proposed value & justification. 2. `RL-D02` reviews & approves/rejects (`MFA`). 3. Apply approved change atomically & notify requester. | `SoD-DEPT-01`; mandatory justification. | **Success:** Master data corrected & audited. **Fail:** `409` duplicate open request. | `CHANGE_REQUEST_RESOLVED` |
| **`WF-DEPT-18`** Department Audit & Historical Review | Governance/NAAC audit (`RL-D07` / `RL-D02`). | Authenticated auditor with MFA. | 1. Query `as_of_date` hierarchy, leadership history, restructuring orders & hash-chained `department_audit_events`. 2. Verify SHA-256 hash chain continuity. 3. Export audited report if authorized. | Strictly read-only (`RL-D07`); auditor queries logged. | **Success:** Complete verifiable historical trail. **Fail:** `403` unauthorized role; tamper alert if hash mismatch. | `AUDIT_REVIEW_ACCESSED` |

---

## 14. Data Model

Aligned with `docs/04_DATABASE/DATABASE_STRATEGY.md`, `MOD-08` owns a dedicated PostgreSQL `15+` logical schema named **`org`** (with SQLite `3.35+` compatibility for local Termux prototype tests), using **UUIDv7** surrogate primary keys, 3NF core normalization, effective-date temporal modeling (`effective_from`, `effective_to`), optimistic locking (`row_version`), and strictly append-only status/audit tables.

- **Soft-Delete vs. Archival Strategy:** Physical `DELETE` is prohibited on `org_units`, `departments`, `department_hierarchies`, `department_leadership_assignments`, `department_status_history`, and `department_audit_events`. Retired units move to immutable `ARCHIVED` state preserving all foreign-key references indefinitely.
- **Effective-Date Modeling:** Every temporal relation (`department_hierarchies`, `department_leadership_assignments`, `department_relationships`, `department_admin_bindings`) enforces `effective_to IS NULL OR effective_from <= effective_to` and non-overlapping active intervals via PostgreSQL exclusion/partial-unique constraints.

---

## 15. Entity Definitions (`26` Conceptual Entities in `org` Schema)

| # | Entity (Table) | Purpose | Primary Key | Important Attributes | Foreign Keys | Constraints & Lifecycle | Sensitivity |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `org_unit_types` | Configurable taxonomy of organizational unit types. | `unit_type_id` (UUIDv7) | `type_code`, `label_en`, `label_gu`, `allowed_parent_types_json`, `max_depth_override`, `is_active` | None | `UNIQUE (type_code)`; no hard delete if referenced. | Public |
| 2 | `org_units` | Canonical master entity for every university org unit. | `org_unit_id` (UUIDv7) | `org_code`, `name_en`, `name_gu`, `short_name`, `classification`, `lifecycle_status`, `depth_level`, `effective_from`, `effective_to`, `row_version`, `legal_hold` | `unit_type_id` | `UNIQUE (org_code)` where active; state machine check; `ARCHIVED` immutable. | Public / Internal |
| 3 | `departments` | Academic/operational specialization record extending `org_units`. | `department_id` (UUIDv7) | `discipline_domain`, `established_year`, `accepts_admissions`, `public_directory_visible`, `owning_governance_body` | Unique FK: `org_unit_id` | 1:1 with `org_units` of department/centre type. | Public |
| 4 | `faculties_schools` | Specialization record for Faculty/School/Constituent College units. | `faculty_school_id` (UUIDv7) | `unit_category` (`FACULTY`/`SCHOOL`/`CONSTITUENT_COLLEGE`/`INSTITUTE`), `campus_zone`, `established_year` | Unique FK: `org_unit_id` | 1:1 with `org_units` of faculty/school/college/institute type. | Public |
| 5 | `department_profiles` | Versioned descriptive institutional profile for a unit. | `profile_id` (UUIDv7) | `version_no`, `overview_en`, `overview_gu`, `mission_text`, `website_url`, `updated_by_user_id`, `updated_at_utc` | `org_unit_id` | `UNIQUE (org_unit_id, version_no)`; monotonic versioning. | Public |
| 6 | `department_identifiers` | Multi-scheme codes and historical name aliases. | `identifier_id` (UUIDv7) | `scheme_code` (`INTERNAL_CODE`/`LEGACY_CODE`/`AISHE`/`HISTORICAL_NAME`), `identifier_value`, `effective_from`, `effective_to`, `is_primary` | `org_unit_id` | `UNIQUE (scheme_code, identifier_value)` where active. | Public / Internal |
| 7 | `department_hierarchies` | Effective-dated parent-child DAG edges. | `hierarchy_id` (UUIDv7) | `relationship_type` (`PRIMARY_PARENT`), `effective_from`, `effective_to`, `materialized_path`, `approval_ref_id` | `parent_org_unit_id`, `child_org_unit_id`, `approval_ref_id` | `CHECK (parent != child)`; DAG cycle guard; partial unique active primary parent. | Public |
| 8 | `department_relationships` | Horizontal & lineage links (`MERGED_INTO`, `SPLIT_FROM`, `COLLABORATES_WITH`, `PARTICIPATING_UNIT`). | `relationship_id` (UUIDv7) | `relationship_type`, `scope_summary`, `effective_from`, `effective_to`, `status`, `termination_reason`, `approval_ref_id` | `source_org_unit_id`, `target_org_unit_id`, `approval_ref_id` | `CHECK (source != target)`; non-duplicate active pair+type. | Internal / Public |
| 9 | `department_leadership_assignments` | Effective-dated HOD, Dean, Principal, Director tenures. | `leadership_id` (UUIDv7) | `leader_user_id`, `faculty_ref_id`, `leadership_role`, `assignment_type` (`PRIMARY`/`ACTING`), `effective_from`, `effective_to`, `status`, `approval_ref_id` | `org_unit_id`, `approval_ref_id` | Partial unique active `PRIMARY` per `(org_unit_id, leadership_role)`; `effective_from <= effective_to`. | Public (name/role) / Internal (order) |
| 10 | `department_governance_rules` | Configurable approval routing & escalation rules per unit. | `governance_rule_id` (UUIDv7) | `workflow_code`, `required_approver_role`, `escalation_org_unit_id`, `sla_hours`, `effective_from`, `effective_to` | `org_unit_id`, `escalation_org_unit_id` | Valid role & positive SLA. | Internal |
| 11 | `department_contacts` | Official institutional contact channels separated by visibility. | `contact_id` (UUIDv7) | `contact_type` (`OFFICIAL_EMAIL`/`OFFICE_PHONE`/`HELPDESK`/`EMERGENCY_INTERNAL`), `contact_value`, `visibility_tier` (`PUBLIC`/`INTERNAL`), `is_primary` | `org_unit_id` | Valid format; zero personal private numbers. | Public / Internal |
| 12 | `department_addresses` | Physical campus/building office locations & working hours. | `address_id` (UUIDv7) | `campus_name`, `building_name`, `room_range`, `postal_address`, `office_hours_text`, `is_primary`, `visibility_tier` | `org_unit_id` | At most one `is_primary` per unit. | Public |
| 13 | `department_comm_channels` | Registered official communication & `MOD-13` notice channels. | `channel_id` (UUIDv7) | `channel_type`, `endpoint_value`, `mod13_topic_id`, `is_verified` | `org_unit_id` | Unique `(org_unit_id, channel_type, endpoint_value)`. | Public / Internal |
| 14 | `department_status_history` | Append-only lifecycle state transition log. | `status_history_id` (UUIDv7) | `previous_status`, `new_status`, `reason_code`, `reason_text`, `changed_by_user_id`, `approval_ref_id`, `changed_at_utc` | `org_unit_id`, `approval_ref_id` | Strictly append-only (no `UPDATE`/`DELETE`). | Internal / Audit |
| 15 | `department_change_requests` | Governed requests for profile, hierarchy, or master data fixes. | `change_request_id` (UUIDv7) | `request_ref`, `request_type`, `requester_user_id`, `proposed_changes_json`, `justification`, `status`, `decided_by_user_id`, `decision_remarks`, `decided_at_utc` | `org_unit_id` | `SoD-DEPT-01` (`decided_by != requester`); `UNIQUE (request_ref)`. | Internal |
| 16 | `department_restructuring_requests` | Formal proposals for Rename, Reparent, Merger, Division, Deactivation. | `restructuring_id` (UUIDv7) | `request_ref`, `restructuring_type`, `source_unit_ids_json`, `target_unit_ids_json`, `mod03_impact_json`, `mod07_impact_json`, `cutover_date`, `status`, `approval_ref_id` | `approval_ref_id` | `SoD-DEPT-01`; mandatory impact JSON & order ref before approval. | Internal / Governance |
| 17 | `department_approval_references` | Links structural/leadership decisions to statutory institutional orders. | `approval_ref_id` (UUIDv7) | `order_ref_no`, `issuing_authority`, `order_date`, `mod17_order_id`, `document_vault_ref`, `recorded_by_user_id` | None | Non-empty `order_ref_no`; immutable once linked to approved transition. | Internal / Restricted |
| 18 | `department_admin_settings` | Typed department-level operational settings. | `setting_id` (UUIDv7) | `setting_key`, `setting_value_json`, `approved_by_user_id`, `updated_at_utc` | `org_unit_id` | `UNIQUE (org_unit_id, setting_key)`; schema-validated. | Internal |
| 19 | `department_admin_bindings` | Effective-dated scope bindings for `RL-D03`/`RL-D04` admins. | `binding_id` (UUIDv7) | `admin_user_id`, `admin_role_code`, `effective_from`, `effective_to`, `granted_by_user_id`, `status` | `org_unit_id` | Non-overlapping active binding per `(user, unit, role)`. | Restricted |
| 20 | `department_academic_associations` | Read-only synced `MOD-03` programme/course summary refs. | `acad_assoc_id` (UUIDv7) | `mod03_programme_id`, `programme_code`, `programme_level`, `active_course_count`, `status`, `last_synced_at_utc` | `org_unit_id` | Unique `(org_unit_id, mod03_programme_id)`; read-only cache. | Public / Internal |
| 21 | `department_faculty_associations` | Read-only synced `MOD-07` faculty affiliation refs (zero PII). | `fac_assoc_id` (UUIDv7) | `mod07_faculty_id`, `association_type` (`PRIMARY`/`SECONDARY`/`VISITING`), `effective_from`, `effective_to`, `status`, `last_synced_at_utc` | `org_unit_id` | Unique active `(org_unit_id, mod07_faculty_id, association_type)`. | Internal |
| 22 | `department_coordination_requests` | Formal cross-department coordination proposals & approvals. | `coord_request_id` (UUIDv7) | `request_ref`, `purpose`, `effective_from`, `effective_to`, `status`, `initiated_by_user_id`, `decided_by_user_id`, `decision_reason` | `source_org_unit_id`, `target_org_unit_id` | `CHECK (source != target)`; target HOD approval required. | Internal |
| 23 | `department_shared_facilities` | Read-only directory metadata for shared departmental facilities. | `facility_id` (UUIDv7) | `facility_code`, `facility_name`, `facility_type`, `access_policy_summary`, `sharing_enabled` | `hosting_org_unit_id` | `UNIQUE (hosting_org_unit_id, facility_code)`. | Public / Internal |
| 24 | `department_data_quality_snapshots` | Rule-based completeness & integrity scan results. | `dq_snapshot_id` (UUIDv7) | `completeness_score` (`NUMERIC(5,2)`), `missing_fields_json`, `integrity_flags_json`, `scanned_at_utc` | `org_unit_id` | Exact `NUMERIC` score; periodic snapshots. | Internal |
| 25 | `department_outbox_events` | Transactional outbox for reliable cross-module event delivery. | `outbox_event_id` (UUIDv7) | `event_type`, `idempotency_key`, `target_modules_json`, `payload_json`, `dispatch_status`, `retry_count`, `created_at_utc` | None | `UNIQUE (idempotency_key)`; atomic commit with domain writes. | Internal |
| 26 | `department_audit_events` | Append-only, hash-chained cryptographic audit trail. | `audit_event_id` (UUIDv7) | `event_type`, `entity_type`, `entity_id`, `actor_user_id`, `actor_role`, `before_json`, `after_json`, `correlation_id`, `prev_event_sha256`, `event_sha256`, `occurred_at_utc` | None | Strictly append-only; mirrored to `MOD-19`; permanent retention. | Restricted / Audit |

### Indexing & Referential Integrity Recommendations
- Composite B-Tree indexes on `org_units (lifecycle_status, unit_type_id)`, `department_hierarchies (parent_org_unit_id, effective_from, effective_to)` and `(child_org_unit_id, effective_from, effective_to)`, `department_leadership_assignments (org_unit_id, leadership_role, status)`, `department_identifiers (scheme_code, identifier_value)`, `department_outbox_events (dispatch_status, created_at_utc)`, and `department_audit_events (entity_type, entity_id, occurred_at_utc)`.
- All foreign keys within `org` enforced by PostgreSQL FK constraints (`ON DELETE RESTRICT`); cross-module references (`MOD-01`, `MOD-03`, `MOD-07`, `MOD-17`) stored as validated logical UUIDs synchronized via signed contracts.

---

## 16. ER Diagram

```mermaid
erDiagram
    ORG_UNIT_TYPES ||--o{ ORG_UNITS : "classifies"
    ORG_UNITS ||--o| DEPARTMENTS : "extends"
    ORG_UNITS ||--o| FACULTIES_SCHOOLS : "extends"
    ORG_UNITS ||--o{ DEPARTMENT_PROFILES : "versions"
    ORG_UNITS ||--o{ DEPARTMENT_IDENTIFIERS : "identifies"
    ORG_UNITS ||--o{ DEPARTMENT_HIERARCHIES : "parent_of"
    ORG_UNITS ||--o{ DEPARTMENT_HIERARCHIES : "child_of"
    ORG_UNITS ||--o{ DEPARTMENT_RELATIONSHIPS : "links"
    ORG_UNITS ||--o{ DEPARTMENT_LEADERSHIP_ASSIGNMENTS : "led_by"
    ORG_UNITS ||--o{ DEPARTMENT_GOVERNANCE_RULES : "governed_by"
    ORG_UNITS ||--o{ DEPARTMENT_CONTACTS : "contacted_via"
    ORG_UNITS ||--o{ DEPARTMENT_ADDRESSES : "located_at"
    ORG_UNITS ||--o{ DEPARTMENT_STATUS_HISTORY : "transitions"
    ORG_UNITS ||--o{ DEPARTMENT_CHANGE_REQUESTS : "changes"
    ORG_UNITS ||--o{ DEPARTMENT_ACADEMIC_ASSOCIATIONS : "hosts_mod03"
    ORG_UNITS ||--o{ DEPARTMENT_FACULTY_ASSOCIATIONS : "affiliates_mod07"
    ORG_UNITS ||--o{ DEPARTMENT_COORDINATION_REQUESTS : "coordinates"
    DEPARTMENT_APPROVAL_REFERENCES ||--o{ DEPARTMENT_LEADERSHIP_ASSIGNMENTS : "authorizes"
    DEPARTMENT_APPROVAL_REFERENCES ||--o{ DEPARTMENT_RESTRUCTURING_REQUESTS : "authorizes"
    DEPARTMENT_APPROVAL_REFERENCES ||--o{ DEPARTMENT_STATUS_HISTORY : "authorizes"
```

---

## 17. API Specifications (`/api/v1/departments/*` & `/api/v1/org/*`)

All 34 endpoints below are **proposed (`Planned`)** contract-first REST specifications adhering to `docs/03_ARCHITECTURE/API_ARCHITECTURE.md`: HTTPS (TLS `1.3`), URI versioning (`/api/v1/...`), OAuth2/OIDC JWT + TOTP/Hardware MFA for privileged/approval routes, `Idempotency-Key` on state-changing `POST` calls, optimistic concurrency (`If-Match` / `ETag`), standard pagination (`page`, `page_size`, `total_items`), filtering, sorting, rate limiting, and RFC 9457 Problem Details error responses.

| # | Method | Endpoint Path | Purpose | Required Permission / Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `GET` / `POST` | `/api/v1/org/unit-types` | List or create configurable `org_unit_types`. | `GET`: All; `POST`: `RL-D01`, `RL-D02` | **Req (POST):** `type_code`, `label_en`, `label_gu`, `allowed_parent_types[]`. **Res:** `200`/`201`. | Unique code (`409`); MFA on `POST`; audited. |
| 2 | `GET` | `/api/v1/org/hierarchy` | Retrieve full or subtree organizational hierarchy (current or `as_of_date`). | Public (active) / Scoped Roles (historical) | **Query:** `root_id?`, `as_of_date?`, `max_depth?`, `include_inactive?`. **Res:** `200` nested tree / adjacency list. | Valid ISO date (`422`); inactive hidden from public. |
| 3 | `GET` | `/api/v1/org/units/{org_unit_id}/ancestors` | Retrieve ordered ancestor path to university root (ABAC helper). | All Authenticated / Service Clients | **Res:** `200` ordered ancestor array + `materialized_path`. | `404` unknown UUID. |
| 4 | `GET` | `/api/v1/org/units/{org_unit_id}/descendants` | Retrieve paginated descendant units for scope & reporting. | Authenticated / Service Clients | **Query:** `status?`, `unit_type?`, `page`, `page_size`. **Res:** `200` paginated list. | Scope-checked for inactive units. |
| 5 | `POST` | `/api/v1/org/hierarchy/validate` | Dry-run DAG acyclicity, parent-type & depth validation before move. | `RL-D01`, `RL-D02`, `RL-D03` | **Req:** `child_org_unit_id`, `proposed_parent_id`. **Res:** `200 {valid, violations[]}`. | Detects self-loop, multi-hop cycle, depth overflow. |
| 6 | `POST` | `/api/v1/departments` | Create draft department / organizational unit (`WF-DEPT-01`). | `RL-D01`, `RL-D03` | **Req:** `Idempotency-Key`, `org_code`, `name_en`, `name_gu?`, `unit_type_id`, `parent_org_unit_id`, `classification`. **Res:** `201` (`DRAFT`). | Duplicate code `409`; invalid parent `422`; audited. |
| 7 | `GET` | `/api/v1/departments` | Search, filter & sort department master records / public directory. | Public (active) / All Roles | **Query:** `parent_id`, `classification`, `status`, `q`, `sort`, `page`, `page_size`. **Res:** `200` paginated units. | Public serializer whitelist enforced. |
| 8 | `GET` | `/api/v1/departments/{org_unit_id}` | Retrieve complete role-scoped details of a department/org unit. | Public (public fields) / Scoped Roles | **Res:** `200` unit, profile, identifiers, parent, active leadership, contacts (`ETag`). | Restricted contacts/orders hidden from public. |
| 9 | `POST` | `/api/v1/departments/{org_unit_id}/verify` | Independently verify `DRAFT` department (`SoD-DEPT-01`). | `RL-D02` | **Req:** `decision` (`VERIFIED`/`REVISION_REQUIRED`), `verification_notes`. **Res:** `200`. | MFA + `verifier != creator` (`403`); audited. |
| 10 | `POST` | `/api/v1/departments/{org_unit_id}/activate` | Activate verified department with governance order ref (`WF-DEPT-04`). | `RL-D02` | **Req:** `effective_from`, `approval_ref_id`. **Res:** `200` (`ACTIVE`). | MFA + `SoD-DEPT-01`; parent must be `ACTIVE` (`409`); emits outbox; audited. |
| 11 | `POST` | `/api/v1/departments/{org_unit_id}/suspend` | Temporarily suspend an active department (`WF-DEPT-05`). | `RL-D02` | **Req:** `reason_code`, `reason_text`, `review_date`, `approval_ref_id`. **Res:** `200` (`SUSPENDED`). | MFA + order ref; emits outbox; audited. |
| 12 | `POST` | `/api/v1/departments/{org_unit_id}/deactivate` | Deactivate department after `MOD-03`/`MOD-07` dependency check (`WF-DEPT-06`). | `RL-D02` | **Req:** `effective_to`, `reason_text`, `approval_ref_id`. **Res:** `200` (`DEACTIVATED`). | Blocks if active programmes/faculty exist (`409`); MFA; audited. |
| 13 | `PUT` | `/api/v1/departments/{org_unit_id}/profile` | Update department descriptive profile (optimistic lock `If-Match`). | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | **Req:** `overview_en/gu`, `mission_text`, `website_url`, `public_directory_visible`. **Res:** `200` new version. | ABAC scope (`403`); stale `If-Match` (`409`); audited. |
| 14 | `POST` | `/api/v1/departments/{org_unit_id}/identifiers` | Add institutional/statutory identifier or alias. | `RL-D01`, `RL-D02` | **Req:** `scheme_code`, `identifier_value`, `effective_from`. **Res:** `201`. | Unique `(scheme, value)` (`409`); audited. |
| 15 | `POST` | `/api/v1/departments/{org_unit_id}/leadership` | Nominate/assign HOD, Dean, Principal, Director (`WF-DEPT-08`). | `RL-D01`, `RL-D03` (nominate), `RL-D02` (approve) | **Req:** `Idempotency-Key`, `leader_user_id`, `leadership_role`, `assignment_type`, `effective_from`, `effective_to?`, `approval_ref_id`. **Res:** `201`. | Validates active `MOD-07` faculty (`422`); no dual primary overlap (`409`); audited. |
| 16 | `POST` | `/api/v1/departments/{org_unit_id}/leadership/{leadership_id}/replace` | Atomic leadership handover & old-scope revocation (`WF-DEPT-09`). | `RL-D02` | **Req:** `successor_user_id`, `cutover_date`, `approval_ref_id`. **Res:** `200`. | MFA + `SoD-DEPT-01`; emits `MOD-01`/`06`/`07` sync; audited. |
| 17 | `GET` | `/api/v1/departments/{org_unit_id}/leadership/history` | Retrieve chronological leadership tenure history. | `RL-D01`–`RL-D05`, `RL-D07` | **Res:** `200` paginated past & active leadership assignments. | Order refs masked for non-governance roles. |
| 18 | `POST` | `/api/v1/departments/restructuring-requests` | Submit Rename, Reparent, Merger, or Division request (`WF-DEPT-10`–`13`). | `RL-D01`, `RL-D03` | **Req:** `Idempotency-Key`, `restructuring_type`, `source_unit_ids[]`, `target_unit_ids[]`, `cutover_date`, `approval_ref_id`. **Res:** `201` + `MOD-03`/`07` impact. | Runs live `MOD-03`/`07` impact check; DAG check (`422`); audited. |
| 19 | `POST` | `/api/v1/departments/restructuring-requests/{id}/approve` | Approve & execute atomic restructuring (`SoD-DEPT-01`). | `RL-D02` | **Req:** `decision` (`APPROVED`/`REJECTED`), `remarks`. **Res:** `200`. | MFA + `SoD-DEPT-01`; atomic lineage & outbox publish; audited. |
| 20 | `POST` / `GET` | `/api/v1/departments/{org_unit_id}/relationships` | Create or list horizontal cross-department relationships. | `RL-D02`, `RL-D03`, `RL-D05` (POST); Authenticated (GET) | **Req:** `target_org_unit_id`, `relationship_type`, `scope_summary`, `effective_from`. **Res:** `201`/`200`. | `source != target` (`422`); never grants cross-dept write rights. |
| 21 | `POST` / `GET` | `/api/v1/departments/coordination-requests` | Submit or list interdepartmental coordination requests (`WF-DEPT-16`). | `RL-D04`, `RL-D05`, `RL-D03` | **Req:** `Idempotency-Key`, `source_org_unit_id`, `target_org_unit_id`, `purpose`, `effective_from`, `effective_to`. **Res:** `201`/`200`. | Both units `ACTIVE`; notifies target HOD via `MOD-13`. |
| 22 | `POST` | `/api/v1/departments/coordination-requests/{id}/decision` | Approve or reject incoming coordination request by target HOD. | Target `RL-D05`, `RL-D03` | **Req:** `decision`, `decision_reason`. **Res:** `200`. | ABAC verify target org scope (`403`); MFA; audited. |
| 23 | `PUT` / `GET` | `/api/v1/departments/{org_unit_id}/contacts` | Manage official department contacts (`PUBLIC`/`INTERNAL`). | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | **Req:** `contacts[{contact_type, contact_value, visibility_tier, is_primary}]`. **Res:** `200`. | Format check; blocks cross-dept edit (`403`); audited. |
| 24 | `PUT` / `GET` | `/api/v1/departments/{org_unit_id}/addresses` | Manage department campus/building addresses & working hours. | `RL-D01`, `RL-D03`, `RL-D04`, `RL-D05` | **Req:** `campus_name`, `building_name`, `room_range`, `postal_address`, `office_hours_text`. **Res:** `200`. | ABAC scope; audited. |
| 25 | `PUT` / `GET` | `/api/v1/departments/{org_unit_id}/settings` | Manage schema-validated department operational settings. | `RL-D04`, `RL-D05`, `RL-D03` | **Req:** `setting_key`, `setting_value_json`. **Res:** `200`. | Schema validation (`422`); `RL-D05` sign-off on sensitive keys. |
| 26 | `PUT` / `GET` | `/api/v1/departments/{org_unit_id}/governance-rules` | Configure department approval routing & escalation rules. | `RL-D02`, `RL-D03`, `RL-D05` | **Req:** `workflow_code`, `required_approver_role`, `escalation_org_unit_id`, `sla_hours`. **Res:** `200`. | Valid role & ancestor escalation check (`422`); audited. |
| 27 | `POST` / `GET` | `/api/v1/departments/change-requests` | Submit or list department master-data correction requests (`WF-DEPT-17`). | `RL-D01`–`RL-D06` | **Req:** `Idempotency-Key`, `org_unit_id`, `request_type`, `proposed_changes_json`, `justification`. **Res:** `201`/`200`. | Justification `>= 15` chars (`422`); audited. |
| 28 | `POST` | `/api/v1/departments/change-requests/{id}/decision` | Approve or reject change request (`SoD-DEPT-01`). | `RL-D02`, `RL-D03` | **Req:** `decision`, `decision_remarks`. **Res:** `200`. | MFA + `decider != requester` (`403`); atomic update; audited. |
| 29 | `POST` / `GET` | `/api/v1/departments/{org_unit_id}/admin-bindings` | Bind or list department-scoped `RL-D03`/`RL-D04` administrators. | `RL-D01`, `RL-D02`, `RL-D05` | **Req:** `admin_user_id`, `admin_role_code`, `effective_from`, `effective_to?`. **Res:** `201`/`200`. | MFA; syncs `MOD-01` ABAC; audited. |
| 30 | `POST` | `/api/v1/departments/approval-references` | Register official governance order reference (`MOD-17`/ADM/Syndicate). | `RL-D01`, `RL-D02`, `MOD-17` | **Req:** `order_ref_no`, `issuing_authority`, `order_date`, `document_vault_ref?`. **Res:** `201`. | Non-empty ref; immutable once linked; audited. |
| 31 | `GET` | `/api/v1/departments/{org_unit_id}/integrations/summary` | Read-only academic (`MOD-03`), faculty (`MOD-07`) & shared facility refs. | `RL-D01`–`RL-D05`, `RL-D07`, `RL-D09`, Services | **Res:** `200` programme/course counts, faculty counts, `last_synced_at_utc`. | Zero student/faculty PII; notes stale syncs. |
| 32 | `GET` | `/api/v1/org/integrations/catalog` | Signed canonical org & leadership catalog feed for `MOD-02`–`MOD-18`. | Registered Module Service Clients | **Query:** `since_version?`, `status?`. **Res:** `200` signed org catalog + SHA-256 digest. | Service OAuth2/mTLS + `org:read` scope. |
| 33 | `GET` | `/api/v1/departments/reports/{report_type}` | Generate audited department reports (`directory`, `hierarchy`, `status`, `leadership`, `restructuring`, `data-quality`, `affiliations`). | Scoped per Section 22 matrix | **Query:** filters + `format` (`json`/`csv`). **Res:** `200` formula-safe report. | Mandatory audit log before stream; ABAC scoped. |
| 34 | `GET` | `/api/v1/departments/audit-events` | Retrieve paginated hash-chained audit trail & verify integrity (`WF-DEPT-18`). | `RL-D02`, `RL-D07` (`RL-D03`/`05` scoped) | **Query:** `org_unit_id?`, `event_type?`, `from_utc`, `to_utc`. **Res:** `200` immutable audit events. | MFA required; strictly read-only; auditor queries logged. |

---

## 18. Integration Architecture (`12` Priority Integrations)

All integrations enforce unidirectional authoritative ownership and prohibit circular dependencies:

| # | Module | Data Owner | Consumed by `MOD-08` | Exposed by `MOD-08` | Trigger / Event | Authorization & Sync Method | Failure Handling & Consistency |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **`MOD-01`** | `MOD-01` (Auth/IAM) | Verified JWTs, user IDs, MFA claims. | `LEADERSHIP_SCOPE_UPDATED`, `ADMIN_BINDING_UPDATED` ABAC scopes. | Every request; leadership/admin binding changes. | OIDC JWT / mTLS; transactional outbox push. | Fail-closed (`401`/`403`) on auth; outbox retry for scope sync. |
| 2 | **`MOD-02`** | `MOD-02` (Admissions) | None. | Active admitting Faculty/Department catalog & public office info. | `ORG_UNIT_ACTIVATED`/`SUSPENDED`/`RENAMED`. | Service OAuth2 (`org:read`); event + pull catalog. | `MOD-02` caches active catalog; suspended units blocked from new cycles. |
| 3 | **`MOD-03`** | `MOD-03` (Academic) | Read-only programme/course counts & restructuring impact check. | Canonical Faculty/Department IDs, hierarchy, lifecycle & merger events. | Org lifecycle events; pre-restructuring impact query. | Service OAuth2/mTLS; outbox push + sync impact API. | Outbox retry; deactivation blocks if `MOD-03` impact check unreachable (`503`). |
| 4 | **`MOD-04`** | `MOD-04` (Exams) | None. | Canonical org IDs, campus locations, active HOD/Dean scopes. | Org lifecycle & leadership handover events. | Service OAuth2 (`org:governance:read`); outbox + pull. | Outbox retry; `MOD-04` pulls latest snapshot on exam session setup. |
| 5 | **`MOD-06`** | `MOD-06` (Attendance) | None. | Org hierarchy tree + active HOD / Dept Admin authority scopes. | Hierarchy, leadership & admin-binding changes. | Service OAuth2 (`org:governance:read`); outbox + pull. | Outbox retry; lag monitor (`FR-DEPT-078`) alerts on drift. |
| 6 | **`MOD-07`** | `MOD-07` (Faculty Portal) | Read-only faculty affiliation refs (zero PII) & active-faculty check for HOD nomination. | Canonical org hierarchy, leadership scopes, merger/division mappings. | Affiliation changes, leadership nomination, restructuring. | Service OAuth2/mTLS; bidirectional event-driven (no circular write). | Outbox retry; cached affiliation summary flags `sync_stale` on outage. |
| 7 | **`MOD-09`** | `MOD-09` (Welfare) | None. | Canonical department IDs & active HOD/Dept Admin refs for welfare coordination. | Org activation/leadership change. | Service OAuth2 (`org:read`); pull + event. | Graceful cache fallback. |
| 8 | **`MOD-13`** | `MOD-13` (Notifications) | Delivery ack statuses. | Bilingual (`en`/`gu`) lifecycle, leadership expiry, coordination & change-request alerts. | Committed org transitions & SLA scans. | Signed event bus; transactional outbox. | Outbox exponential backoff; outage never rolls back `MOD-08` commits. |
| 9 | **`MOD-15`** | `MOD-15` (Research) | None. | Canonical department, institute & centre IDs for research affiliation. | Org lifecycle & restructuring events. | Service OAuth2 (`org:read`); outbox + pull. | Outbox retry; historical IDs preserved for archived research records. |
| 10 | **`MOD-17`** | `MOD-17` (Central Admin) | Signed statutory governance/appointment order refs (read-only). | Structural change & leadership status summaries. | New Syndicate/Senate/ADM order; restructuring completion. | mTLS + signed webhook; manual verified fallback. | `MOD-17` owns official HR/orders; `MOD-08` never duplicates HR masters. |
| 11 | **`MOD-18`** | `MOD-18` (Analytics) | None. | Non-PII organizational dimension tables & aggregate status/affiliation summaries. | Scheduled sync & structural cutover events. | Service OAuth2; PII-stripped schema guard. | Retry next window; zero impact on OLTP operations. |
| 12 | **`MOD-19`** | `MOD-19` (Cybersecurity) | Security policy configs. | Hash-chained `department_audit_events`, `403`/SoD alerts, restricted exports. | Real-time security events & continuous audit stream. | TLS 1.3 + signed SIEM stream. | Local append-only buffer + tamper alert on sink outage. |

---

## 19. Security and Privacy

### 19.1 Threat Model (`8` Organizational Governance Threats)

| # | Threat | Asset | Threat Scenario | Potential Impact | Preventive Control | Detection Mechanism | Recovery / Response |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Unauthorized Dept Modification** | `org_units`, `department_profiles` | Low-privilege user or external caller mutates department name, code, or status. | Institutional directory defacement; broken `MOD-03`/`04` mappings. | OIDC JWT + RBAC/ABAC + `RL-D02` MFA gate + `SoD-DEPT-01`. | `403` anomaly alerts shipped to `MOD-19` SIEM. | Roll back via versioned history; revoke compromised token in `MOD-01`. |
| 2 | **Privilege Escalation** | `department_admin_bindings`, ABAC scopes | `RL-D04` (Dept Admin) attempts to expand scope to university-wide or grant `RL-D02` privileges. | Full compromise of university organizational master. | Server-side ABAC + strict role hierarchy + MFA + DB SoD checks. | Real-time `PRIVILEGE_ESCALATION_ATTEMPT` SIEM alert. | Immediate account suspension via `MOD-01` + `MOD-19` incident ticket. |
| 3 | **Unauthorized Leadership Reassignment** | `department_leadership_assignments` | Attacker assigns rogue user as HOD/Dean to hijack `MOD-04`/`06`/`07` approvals. | Fraudulent exam/attendance/faculty approvals across downstream modules. | Mandatory `RL-D02` MFA + verified `MOD-07` active faculty + mandatory `approval_ref_id`. | Instant `MOD-13` alert to outgoing/incoming leaders & `RL-D02` + `MOD-19` alert. | Revert tenure, issue immediate `REVOKE` scope event to `MOD-01`/`04`/`06`/`07`. |
| 4 | **Hierarchy Manipulation** | `department_hierarchies` | Injection of circular parent-child link or unauthorized reparenting of a department. | Infinite loop DoS or unauthorized ABAC inheritance across faculties. | Recursive DAG cycle guard (`FR-DEPT-012`), depth cap, `RL-D02` MFA approval. | Scheduled integrity scan (`FR-DEPT-015`) + audit alert on any hierarchy write. | Restore last verified hierarchy edge via `WF-DEPT-14` & resync consumers. |
| 5 | **Cross-Department Data Exposure** | Internal contacts, governance rules, change requests | `RL-D04`/`RL-D05` of Dept A queries Dept B's internal contacts or admin requests (IDOR). | Unauthorized disclosure of internal departmental administrative data. | Strict server-side `org_unit_id IN jwt.scoped_units` ABAC check + public serializer whitelist. | Repeated cross-dept `403` bursts flagged to `MOD-19`. | Patch policy regression; audit affected access logs. |
| 6 | **Forged Administrative Requests** | `department_change_requests`, `restructuring_requests` | Fabricated statutory order reference submitted to trigger merger/deactivation. | Erroneous disruption of active academic departments. | `SoD-DEPT-01` independent verification + `MOD-17` order-ref cross-check + immutable attribution. | Verification mismatch flagged by `RL-D02` and logged in `MOD-19`. | Reject request (`REJECTED`); initiate governance review. |
| 7 | **Audit Record Tampering** | `department_audit_events` | Malicious insider attempts to delete or alter historical restructuring/approval logs. | Loss of non-repudiation and compliance failure. | Append-only DB triggers + cryptographic SHA-256 hash chaining + real-time `MOD-19` mirror. | Automated periodic hash-chain verification (`WF-DEPT-18`). | Trigger P1 `MOD-19` forensic incident; restore immutable archive from `MOD-19` mirror. |
| 8 | **Stale Organizational Relationships** | Downstream `MOD-03`/`04`/`06`/`07` caches | Suspended department or replaced HOD remains active in downstream module due to missed sync. | Discontinued dept accepts admissions or former HOD approves attendance/marks. | Transactional outbox (`FR-DEPT-076`) + short cache TTL + consumer ack lag monitor (`FR-DEPT-078`). | Sync-lag SLA alert to `RL-D08` & `MOD-19`. | Trigger manual reconciliation resync via Endpoint #32. |

### 19.2 Privacy & Data Protection Controls
- **Encryption:** TLS `1.3` in transit; AES-256-GCM at rest for DB volumes, encrypted backups, and governance order document vaults.
- **Data Minimization:** `MOD-08` stores **zero** student PII, **zero** private faculty mobile numbers/residential addresses, and **zero** payroll/medical records; official office contacts are explicitly segmented into `PUBLIC` vs. `INTERNAL`.
- **Anti-Impersonation:** Administrative impersonation of another user's identity is strictly prohibited; all delegated/acting roles are explicitly recorded with `assignment_type = ACTING` and real `actor_user_id`.

---

## 20. Audit and Data Governance

- **Cryptographic Hash Chaining:** Every row in `department_audit_events` computes `event_sha256 = SHA256(prev_event_sha256 || canonical_event_payload)` enabling deterministic tamper detection.
- **Data Ownership & Stewardship:** Central Governance (`RL-D02`) stewards structural/lifecycle records; Department Heads (`RL-D05`) steward operational department profiles and office contacts; `MOD-19` governs log retention and security compliance.
- **Retention & Archival:** Organizational master records, hierarchy edges, leadership tenures, approval references, and audit events are retained permanently in read-only archival form (`legal_hold` supported per `FR-DEPT-079`).

---

## 21. Non-Functional Requirements (`NFR-DEPT-001` – `NFR-DEPT-013`)

| NFR ID | Category | Specification | Classification |
| :--- | :--- | :--- | :--- |
| **`NFR-DEPT-001`** | **Performance** | `p95 <= 150 ms` for public directory & ancestor/subtree queries; `p95 <= 400 ms` for `as_of_date` hierarchy & restructuring impact checks. | **Proposed Target** |
| **`NFR-DEPT-002`** | **Availability** | `99.95%` planned uptime (critical shared foundation for `MOD-02`–`MOD-18`); read-only catalog caching protects consumers during maintenance. | **Proposed Target** |
| **`NFR-DEPT-003`** | **Scalability** | Support `1,000+` organizational units, `10+` years of effective-dated hierarchy snapshots, and `2,000+` read RPS across downstream services. | **Proposed Target** |
| **`NFR-DEPT-004`** | **Reliability & Idempotency** | `100%` of state-changing `POST` endpoints honor `Idempotency-Key` (24h); transactional outbox guarantees at-least-once event delivery. | **Proposed Target** |
| **`NFR-DEPT-005`** | **Maintainability** | Zero cross-schema SQL writes; OpenAPI `3.1` contract-first specs; `>= 85%` unit coverage on DAG guard, lifecycle state machine & ABAC rules. | **Proposed Target** |
| **`NFR-DEPT-006`** | **Accessibility & Usability** | All API messages, structured exports, and future owner-designed UIs conform to WCAG `2.1 AA` and bilingual (`en`/`gu`) clarity. | **Proposed Target** |
| **`NFR-DEPT-007`** | **Interoperability** | RFC 9457 Problem Details, ISO `8601` UTC timestamps, UTF-8 CSV/JSON exports, and signed JSON events consistent with Foundation `API_ARCHITECTURE.md`. | **Verified Platform Standard (Docs v1.0.0)** / **Proposed Runtime** |
| **`NFR-DEPT-008`** | **Data Consistency** | Strict ACID transactions for lifecycle, hierarchy, leadership handover, and optimistic concurrency (`ETag`/`row_version`); eventual consistency `<= 60 s` to consumers via outbox. | **Proposed Target** |
| **`NFR-DEPT-009`** | **Auditability** | `100%` of structural, leadership, and restricted-export events written atomically to hash-chained `department_audit_events` and mirrored to `MOD-19`. | **Proposed Target** |
| **`NFR-DEPT-010`** | **Security** | TLS `1.3`, AES-256-GCM at rest, OIDC JWT + TOTP/Hardware MFA for `RL-D01`/`02`/`07`/`08`, parameterized SQL, strict RBAC/ABAC & SoD. | **Verified Platform Standard (Docs v1.0.0)** / **Proposed Runtime** |
| **`NFR-DEPT-011`** | **Privacy** | Zero private personal PII stored in `MOD-08`; strict `PUBLIC`/`INTERNAL`/`RESTRICTED` serialization aligned with DPDP Act 2023 (`SRC-DEPT-005`). | **Proposed Target** |
| **`NFR-DEPT-012`** | **Backup & Recovery** | Encrypted daily backups + continuous PostgreSQL WAL archiving targeting `RPO <= 15 min`, `RTO <= 2 hours`, verified via synthetic restore drills. | **Proposed Target** |
| **`NFR-DEPT-013`** | **Statutory Retention & Org Taxonomy** | Exact institutional retention period, official `en`/`gu` department naming ordinances, and Senate/Syndicate approval quorum rules. | **Requires Institutional Confirmation (`ORQ-DEPT-001`–`005`)** |

---

## 22. Reporting and Analytics

`MOD-18` remains the owner of the university-wide BI/analytics platform; `MOD-08` provides 9 authorized operational/governance reports and feeds clean organizational dimensions to `MOD-18`:

| # | Report Name | Authorized Users | Data Source | Filters | Aggregation & Export | Privacy & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Department Directory** | Public / All | `org_units`, `departments`, `department_contacts` (`PUBLIC`) | Unit type, faculty, classification, search | Flat/grouped; CSV/JSON | Public fields only; zero internal PII. |
| 2 | **Organizational Hierarchy Report** | `RL-D01`–`03`, `RL-D07`, `RL-D09` | `org_units`, `department_hierarchies` | `root_id`, `as_of_date`, `max_depth` | Tree/adjacency; CSV/JSON | Inactive units restricted; audited export. |
| 3 | **Department Status Report** | `RL-D01`–`03`, `RL-D07`, `RL-D09` | `org_units`, `department_status_history` | Status, unit type, faculty | Counts & lists; CSV/JSON | Scoped by org boundary; audited. |
| 4 | **Department Change History** | `RL-D01`, `RL-D02`, `RL-D07` | `department_change_requests`, `department_audit_events` | Unit, date range, request type | Chronological log; CSV/JSON | MFA required; audited export. |
| 5 | **Department Leadership History** | `RL-D01`–`05`, `RL-D07` | `department_leadership_assignments` | Unit, role, active/expired, date range | Tenure timeline + vacancy count; CSV/JSON | Order refs masked for non-governance; audited. |
| 6 | **Department Affiliation Summary** | `RL-D01`–`05`, `RL-D07`, `RL-D09` | `department_faculty_associations` | Unit, `PRIMARY`/`SECONDARY`/`VISITING` | Exact headcount aggregates; CSV/JSON | Zero faculty PII; audited. |
| 7 | **Department Data Quality Report** | `RL-D01`–`05`, `RL-D07` | `department_data_quality_snapshots` | Unit, faculty, score threshold | Completeness % + missing fields; CSV/JSON | Internal operational; audited. |
| 8 | **Organizational Restructuring Report** | `RL-D01`, `RL-D02`, `RL-D07` | `department_restructuring_requests`, `department_relationships` | Type (`RENAME`/`MERGER`/`DIVISION`), date | Lineage timeline + order refs; CSV/JSON | MFA required; audited export. |
| 9 | **Academic Association Summary** | `RL-D01`–`05`, `RL-D07`, `RL-D09` | `department_academic_associations` | Unit, faculty, programme level | Programme & course counts; CSV/JSON | Non-PII counts with `last_synced_at_utc`. |

---

## 23. Error Handling

All `MOD-08` endpoints return RFC 9457 Problem Details JSON (`type`, `title`, `status`, `detail`, `instance`, `correlation_id`) with zero leaked stack traces, SQL queries, or internal container paths:
- `400 Bad Request` — Malformed JSON or syntax errors.
- `401 Unauthorized` — Missing, expired, or invalid `MOD-01` JWT.
- `403 Forbidden` — Role/ABAC org-scope violation, missing MFA (`MFA_REQUIRED`), or Separation of Duties breach (`SOD_VIOLATION`).
- `404 Not Found` — Unknown `org_unit_id`, parent, or reference ID.
- `409 Conflict` — Duplicate active `org_code`/`identifier`, invalid lifecycle transition (`INVALID_STATE_TRANSITION`), overlapping primary leadership, stale `If-Match` (`CONCURRENCY_CONFLICT`), or active `MOD-03`/`MOD-07` dependencies blocking deactivation.
- `422 Unprocessable Entity` — Cyclic hierarchy (`CYCLIC_HIERARCHY`), depth overflow, invalid parent-type rule, or missing mandatory `approval_ref_id`.
- `429 Too Many Requests` / `503 Service Unavailable` — Rate limit or downstream `MOD-03`/`07` dependency check unavailable (with `Retry-After`).

---

## 24. Testing Strategy

> **Execution Honesty Notice:** All 10 synthetic test scenarios (`TS-DEPT-001`–`TS-DEPT-010`) below are **`Planned`** specification test cases. None have been executed against runtime `MOD-08` code because `MOD-08` is currently at the specification stage. All prototype testing MUST use 100% synthetic organizational units (`SYN-FAC-01`, `SYN-DEPT-01`, etc.) and synthetic users.

### 24.1 Test Layers
Functional testing, Role/RBAC/ABAC & SoD testing, Organizational hierarchy & DAG acyclicity testing, Data integrity & optimistic-locking testing, API contract testing (OpenAPI `3.1` + RFC 9457), Cross-module integration & outbox resilience testing, Security/IDOR testing, Hash-chained audit integrity testing, Performance/concurrency testing, and Full RTM regression testing.

### 24.2 Synthetic Test Scenarios (`TS-DEPT-001` – `TS-DEPT-010`, Status: `Planned`)

| Test ID | Scenario | Synthetic Input | Expected Verified Outcome | Linked FRs | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`TS-DEPT-001`** | **Department Creation & Activation** | `RL-D01` creates `SYN-DEPT-CS` under active `SYN-FAC-SCI`; `RL-D02` (distinct user, MFA) verifies and activates with order ref `SYN-ORD-001`. | Unit transitions `DRAFT → VERIFIED → ACTIVE`, outbox emits `ORG_UNIT_ACTIVATED`, audit hash chain updated. | `FR-DEPT-002`, `006`, `019` | `Planned` |
| **`TS-DEPT-002`** | **Invalid / Cyclic Hierarchy** | Attempt to set `SYN-FAC-SCI`'s parent to its child `SYN-DEPT-CS` (2-hop cycle) and exceed `max_depth`. | Both rejected with `422 CYCLIC_HIERARCHY` / `MAX_DEPTH_EXCEEDED`; zero DB mutation. | `FR-DEPT-011`, `012` | `Planned` |
| **`TS-DEPT-003`** | **Duplicate Identifiers** | Submit second active department with `org_code = SYN-DEPT-CS` or duplicate `(AISHE, SYN-999)`. | Rejected with `409 Conflict`; original unit unaffected. | `FR-DEPT-002`, `003` | `Planned` |
| **`TS-DEPT-004`** | **Unauthorized Updates & Self-Approval** | (a) `RL-D06` attempts `POST /departments`; (b) `RL-D01` attempts to verify/activate own draft. | Both return `403 Forbidden` (`SOD_VIOLATION`); security events forwarded to `MOD-19`. | `FR-DEPT-006`, `SoD-DEPT-01` | `Planned` |
| **`TS-DEPT-005`** | **Leadership Handover** | Replace active HOD `SYN-USER-10` on `SYN-DEPT-CS` with `SYN-USER-11` effective `2027-07-01` (`RL-D02` MFA + order ref). | Old tenure closed `2027-06-30`, new tenure active `2027-07-01`, `REVOKE`/`GRANT` events emitted to `MOD-01`/`06`/`07`. | `FR-DEPT-027`, `028`, `034` | `Planned` |
| **`TS-DEPT-006`** | **Department Merger (`N → 1`)** | Merge `SYN-DEPT-A` and `SYN-DEPT-B` into `SYN-DEPT-AB` with `MOD-03`/`07` impact reports & `RL-D02` approval. | `MERGED_INTO` links created, sources locked `MERGED`, merger events published to `MOD-03`/`07`/`18`. | `FR-DEPT-023`, `046`, `052` | `Planned` |
| **`TS-DEPT-007`** | **Department Deactivation Dependency Guard** | Attempt deactivation of `SYN-DEPT-CS` while `MOD-03` reports 1 active programme; retry after programme transfer. | First attempt blocked (`409`); second succeeds (`DEACTIVATED` → `ARCHIVED`), preserving read-only history. | `FR-DEPT-021`, `025`, `046` | `Planned` |
| **`TS-DEPT-008`** | **Cross-Department Access Restriction** | `RL-D04`/`RL-D05` of `SYN-DEPT-A` attempts to edit `SYN-DEPT-B` contacts (even with active coordination link). | Returns `403 Forbidden`; coordination link grants zero write rights in partner dept. | `FR-DEPT-041`, `062` | `Planned` |
| **`TS-DEPT-009`** | **Historical Record Preservation ("As-Of")** | Rename & reparent `SYN-DEPT-CS` on `2027-08-01`; query `GET /org/hierarchy?as_of_date=2027-05-01` and search old name. | `as_of_date` returns original parent & name; alias search resolves to same UUIDv7. | `FR-DEPT-013`, `022`, `025` | `Planned` |
| **`TS-DEPT-010`** | **Integration Outage & Outbox Recovery** | Simulate `MOD-13` & `MOD-07` downtime during `WF-DEPT-04` activation; restore services. | Activation commits atomically; `department_outbox_events` retries and delivers idempotently upon recovery. | `FR-DEPT-026`, `076` | `Planned` |

---

## 25. Acceptance Criteria (`AC-DEPT-001` – `AC-DEPT-010`)

- **`AC-DEPT-001`:** Configurable organizational hierarchy enforces DAG acyclicity, single active primary parent, and `as_of_date` historical queries with zero hardcoded university departments.
- **`AC-DEPT-002`:** Complete lifecycle (`DRAFT` → `ACTIVE` → `SUSPENDED` / `DEACTIVATED` / `MERGED` / `DIVIDED` → `ARCHIVED`) preserves UUIDv7 identity and zero hard deletions.
- **`AC-DEPT-003`:** Strict RBAC/ABAC & `SoD-DEPT-01`–`03` prevent self-approval, cross-department write bleed, and infrastructure admin tampering.
- **`AC-DEPT-004`:** Leadership assignments enforce single primary leader per role, active `MOD-07` validation, and automatic downstream scope synchronization.
- **`AC-DEPT-005`:** Clean zero-duplication integration boundaries maintained across `MOD-01`–`MOD-19` with zero circular dependencies.
- **`AC-DEPT-006`:** Zero private personal PII stored in `MOD-08`; public directory strictly whitelists approved institutional fields.
- **`AC-DEPT-007`:** `100%` of structural, leadership, and restricted-export actions generate immutable hash-chained `department_audit_events`.
- **`AC-DEPT-008`:** All 32 required document sections, 80 FRs, 26 entities, 34 API endpoints, 18 workflows, and 3 Mermaid diagrams are internally consistent.
- **`AC-DEPT-009`:** Zero UI mockups, visual themes, HTML/CSS, or frontend components included.
- **`AC-DEPT-010`:** `python3 -B tools/project_validator.py --strict-clean` and `python3 -B -m unittest discover -s tests -v` pass with `0` errors and `0` warnings without modifying existing repo files.

---

## 26. Dependencies

- **Upstream Foundation Dependencies:** `MOD-01` (OIDC JWT, RBAC/ABAC, MFA), PostgreSQL `15+` / SQLite `3.35+` Alembic migration framework (Master Phases 4–5), `MOD-19` (SIEM/audit log sink).
- **Peer Integration Dependencies:** `MOD-03` (impact check & academic association sync), `MOD-07` (faculty active-status check & affiliation sync), `MOD-13` (bilingual alert dispatch), `MOD-17` (optional governance order sync).
- **Downstream Consumers:** `MOD-02`, `MOD-03`, `MOD-04`, `MOD-05`, `MOD-06`, `MOD-07`, `MOD-09`, `MOD-15`, `MOD-18` all consume canonical `MOD-08` organizational IDs.

---

## 27. Risks and Mitigations

| Risk ID | Risk Description | Likelihood / Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- |
| `RSK-DEPT-01` | Divergent terminology across Faculties, Constituent Colleges, Institutes, and Schools. | Medium / High | Fully configurable `org_unit_types` taxonomy (`FR-DEPT-001`) instead of hardcoded hierarchy levels. |
| `RSK-DEPT-02` | Stale HOD/Dean scopes in `MOD-04`/`MOD-06`/`MOD-07` after leadership handover. | Medium / High | Transactional outbox push (`FR-DEPT-034`) + automated sync-lag monitor (`FR-DEPT-078`). |
| `RSK-DEPT-03` | Accidental deactivation of a department with active students/courses. | Low / Critical | Mandatory live `MOD-03` & `MOD-07` dependency pre-checks blocking deactivation (`FR-DEPT-021`, `046`, `052`). |
| `RSK-DEPT-04` | Informal restructuring bypassing statutory governance orders. | Medium / High | Mandatory `approval_ref_id` + `RL-D02` MFA + `SoD-DEPT-01` enforcement (`FR-DEPT-075`). |
| `RSK-DEPT-05` | Scope creep duplicating HR (`MOD-17`) or Academic (`MOD-03`) data. | Medium / Medium | Strict ownership matrix (Section 4.2) and read-only synced reference caches only. |

---

## 28. Implementation Roadmap (Phases 1–7, Status: `Planned`)

| Phase | Phase Name | Key Deliverables | Dependencies | Risks | Exit Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Phase 1** | **Organizational Master Data Foundation** | `org` schema migrations (SQLite parity), `org_unit_types`, `org_units`, `departments`, `faculties_schools`, `department_profiles`, `department_identifiers`, public directory (`FR-DEPT-001`–`009`). | Master Phases 4–5 (`MOD-01`, Alembic base). | Ambiguous code formats (`ORQ-DEPT-002`). | `TS-DEPT-001`, `TS-DEPT-003` pass; zero private fields in public directory. |
| **Phase 2** | **Hierarchy & Relationship Management** | `department_hierarchies`, DAG cycle guard, `as_of_date` tree queries, lifecycle state machine, renaming/merger/division workflows, horizontal relationships (`FR-DEPT-010`–`026`, `056`–`062`). | Phase 1. | Complex multi-hop restructuring edge cases. | `TS-DEPT-002`, `TS-DEPT-006`, `TS-DEPT-009` pass; `100%` DAG integrity. |
| **Phase 3** | **Leadership & Governance References** | `department_leadership_assignments`, handover workflow, acting leadership expiry, `department_governance_rules`, `department_approval_references`, `MOD-01` scope sync (`FR-DEPT-027`–`034`, `075`). | Phase 2, `MOD-01`, `MOD-07` stub. | Overlapping tenure dates or stale HOD tokens. | `TS-DEPT-005` passes; old HOD scope revoked cleanly on cutover. |
| **Phase 4** | **Department-Level Administration** | Official contacts (`PUBLIC`/`INTERNAL`), addresses, comm channels, operational settings, change requests, admin scope bindings (`FR-DEPT-035`–`042`). | Phase 3. | Cross-dept privilege bleed. | `TS-DEPT-008` passes; optimistic locking (`ETag`) verified. |
| **Phase 5** | **Integration with Academic & Faculty Modules** | Signed org catalog API, transactional outbox, `MOD-03`/`MOD-07` impact checks & read-only association syncs, `MOD-02`/`04`/`06`/`09`/`13`/`15`/`17` contracts (`FR-DEPT-043`–`055`, `076`, `080`). | Phases 2–4, peer module stubs. | Downstream outage blocking commits. | `TS-DEPT-007`, `TS-DEPT-010` pass; zero circular dependencies. |
| **Phase 6** | **Reporting & Analytics** | All 9 audited department reports (formula-safe CSV/JSON), data quality scanner, `MOD-18` non-PII organizational dimension feed (`FR-DEPT-063`–`070`). | Phases 1–5, `MOD-18`. | Stale synced counts misreported. | All 9 reports match DB 100%; `100%` restricted exports audited. |
| **Phase 7** | **Security Hardening & Operational Readiness** | Hash-chained `department_audit_events` + `MOD-19` SIEM stream, IDOR/SoD pen-tests, `2,000` RPS read load test, WAL backup/restore drill, OpenAPI `3.1` freeze (`FR-DEPT-071`–`079`, `NFR-DEPT-001`–`012`). | Phases 1–6, `MOD-19`. | Audit hash-chain lag under load. | Zero critical/high findings; `TS-DEPT-001`–`010` & `AC-DEPT-001`–`010` green. |

---

## 29. Open Questions (`ORQ-DEPT-001` – `ORQ-DEPT-012`)

| ORQ ID | Unverified Institutional Question / Research Gap | Architectural Impact | Current Safe Handling |
| :--- | :--- | :--- | :--- |
| **`ORQ-DEPT-001`** | Complete official authoritative list and hierarchy mapping of all MSUB Faculties, Departments, Constituent Colleges, Institutes, Centers of Excellence, and Schools as of `2027`. | Master seed data if formally authorized in future. | Zero hardcoded MSUB units; configurable `org_unit_types` (`FR-DEPT-001`). |
| **`ORQ-DEPT-002`** | Whether MSUB uses standardized institutional department/faculty codes across MSU-IS, MKCL, GCAS, and AISHE. | `department_identifiers` code regex and mapping schemes. | Multi-scheme `department_identifiers` table (`FR-DEPT-003`). |
| **`ORQ-DEPT-003`** | Exact statutory Senate/Syndicate approval quorum and ADM section order format required for creating, renaming, merging, or closing a department. | `department_approval_references` validation rules. | Configurable `order_ref_no` + `issuing_authority` fields (`FR-DEPT-032`). |
| **`ORQ-DEPT-004`** | Official tenure duration rules and rotation policies for Heads of Departments, Deans, Principals, and Acting In-Charge leaders across MSUB units. | Default `effective_to` and acting-duration caps (`FR-DEPT-029`). | Configurable tenure windows and expiry alerts (`FR-DEPT-033`). |
| **`ORQ-DEPT-005`** | Statutory retention period and archival governance rules for organizational restructuring records under Gujarat university statutes. | Archival & legal-hold defaults (`NFR-DEPT-013`). | Permanent read-only archival + `legal_hold` flag (`FR-DEPT-025`, `079`). |
| **`ORQ-DEPT-006`** | Official Gujarati (`gu`) transliterations/names for all MSUB faculties, departments, and administrative sections. | Bilingual directory and `MOD-13` notice localization. | Optional UTF-8 `name_gu` fields editable via governed workflow (`FR-DEPT-008`). |
| **`ORQ-DEPT-007`** | Governance boundary between interdisciplinary Centres of Excellence and parent Faculties (dual reporting vs. University-level root attachment). | `department_hierarchies` vs. `PARTICIPATING_UNIT` links. | Single primary parent + multi-dept `PARTICIPATING_UNIT` relationships (`FR-DEPT-059`). |
| **`ORQ-DEPT-008`** | Exact escalation chain for Constituent Colleges and Polytechnic units (Principal → Central Governance vs. Dean → Central Governance). | `department_governance_rules` defaults (`FR-DEPT-031`). | Configurable per-unit `escalation_org_unit_id`. |
| **`ORQ-DEPT-009`** | Whether interdepartmental shared facilities (labs, auditoriums) require a separate Campus/Facility Booking module (`MOD-10`/`MOD-11`) integration. | Scope of `department_shared_facilities` (`FR-DEPT-060`). | Read-only discovery metadata only; booking stays outside `MOD-08`. |
| **`ORQ-DEPT-010`** | Official policy on publishing departmental office phone extensions vs. restricting internal desk contacts. | Default `visibility_tier` in `department_contacts`. | Explicit `PUBLIC`/`INTERNAL` tier per contact (`FR-DEPT-035`). |
| **`ORQ-DEPT-011`** | How historical degree/transcript records reference legacy department names after a merger or split. | `as_of_date` and `HISTORICAL_NAME` lookup requirements. | Immutable UUIDv7 + `MERGED_INTO`/`SPLIT_FROM` lineage (`FR-DEPT-022`–`024`). |
| **`ORQ-DEPT-012`** | Whether `MOD-17` (Central Admin) will push ADM appointment orders electronically or require `RL-D02` manual verified entry initially. | `FR-DEPT-080` integration sequencing. | Dual-mode: signed `MOD-17` sync + manual verified order entry fallback. |

---

## 30. Research and Evidence Register (`SRC-DEPT-001` – `SRC-DEPT-006`)

| Source ID | Source Title & URL | Evidence Class | Access Date | Verified Finding & Architectural Implication |
| :--- | :--- | :--- | :--- | :--- |
| **`SRC-DEPT-001`** | MSUB Official Portal & Brief Profile (`https://www.msubaroda.ac.in/`, `https://msubaroda.ac.in/Brief_Profile_of_MSUB`) | `E1` | `2027-01-01` | Confirms unitary residential university structure comprising Faculties, Institutes, Centers of Excellence, Constituent Colleges, Schools, Centres, Cells, and Administrative Sections (`35,000+` students, `1,200+` faculty, `1,500+` admin staff). **Implication:** Proves `MOD-08` must support flexible multi-type `org_unit_types` rather than a flat Faculty→Department model. |
| **`SRC-DEPT-002`** | MSUB Administrative Structure (`https://msubaroda.ac.in/Administrative_Structure_of_MSU`) | `E1` | `2027-01-01` | States *"The Senate is the supreme governing body and authority of the University and the Syndicate, its executive authority."* **Implication:** Grounds statutory `department_approval_references` (`FR-DEPT-032`). |
| **`SRC-DEPT-003`** | MSUB Administration & Meetings Section — ADM (`https://msubaroda.ac.in/adm`) & Academic Section (`https://msubaroda.ac.in/administrative_sections`) | `E1` | `2027-01-01` | Confirms ADM manages *"appointment of Deans of all faculties, principal of colleges and all heads of departments, constitution of board of studies"* and Senate/Syndicate meetings, while Academic Section prepares academic proposals. **Implication:** Grounds leadership order references (`FR-DEPT-027`) and `MOD-17` separation. |
| **`SRC-DEPT-004`** | MSUB Deans, Principals & Heads of Institutes Directories (`https://msubaroda.ac.in/deans`, `https://msubaroda.ac.in/principals`, `https://msubaroda.ac.in/HeadofInstitutes`) | `E1` | `2027-01-01` | Confirms distinct unit leadership roles (Dean, Principal, Director/Head of Institute, Head of Department) and institutional `@msubaroda.ac.in` office contacts. **Implication:** Grounds configurable `leadership_role` vocabulary and official contact management. |
| **`SRC-DEPT-005`** | Digital Personal Data Protection Act, 2023 (No. 22 of 2023), MeitY (`https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf`) | `E1` | `2027-01-01` | Establishes purpose limitation and data minimization. **Implication:** Confirms `MOD-08` must store zero personal private staff/student PII. |
| **`SRC-DEPT-006`** | MSU DI Foundation v1.0.0, `WP-001` Research Register & Modules `02`–`07` (`https://github.com/dhundhwana-arch/MSUDI`) | `E4` | `2027-01-01` | Internal project baseline defining `MOD-08` as canonical org master consumed by `MOD-02`–`MOD-18`. |

---

## 31. Traceability Matrix

| Functional Category | Requirement IDs | Core Entities | API Endpoints | Workflows | Test Scenarios | Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| A. Department Master | `FR-DEPT-001`–`009` | `org_unit_types`, `org_units`, `departments`, `department_profiles`, `department_identifiers` | `#1`, `#6`–`#9`, `#13`, `#14` | `WF-DEPT-01`–`03` | `TS-DEPT-001`, `003`, `004` | `AC-DEPT-001`, `006` |
| B. Org Hierarchy | `FR-DEPT-010`–`017` | `department_hierarchies`, `faculties_schools` | `#2`–`#5`, `#18`, `#19` | `WF-DEPT-07`, `10`, `14` | `TS-DEPT-002`, `009` | `AC-DEPT-001` |
| C. Lifecycle | `FR-DEPT-018`–`026` | `org_units`, `department_status_history`, `department_restructuring_requests` | `#10`–`#12`, `#18`, `#19` | `WF-DEPT-04`–`06`, `11`–`13` | `TS-DEPT-006`, `007`, `009` | `AC-DEPT-002` |
| D. Leadership & Gov | `FR-DEPT-027`–`034` | `department_leadership_assignments`, `department_governance_rules`, `department_approval_references` | `#15`–`#17`, `#26`, `#30` | `WF-DEPT-08`, `09` | `TS-DEPT-005` | `AC-DEPT-003`, `004` |
| E. Dept Admin | `FR-DEPT-035`–`042` | `department_contacts`, `department_addresses`, `department_admin_settings`, `department_change_requests`, `department_admin_bindings` | `#23`–`#25`, `#27`–`#29` | `WF-DEPT-15`, `17` | `TS-DEPT-008` | `AC-DEPT-003`, `006` |
| F & G. Academic & Faculty Int | `FR-DEPT-043`–`055` | `department_academic_associations`, `department_faculty_associations` | `#31`, `#32` | `WF-DEPT-06`, `12`, `13` | `TS-DEPT-006`, `007`, `010` | `AC-DEPT-005` |
| H. Coordination | `FR-DEPT-056`–`062` | `department_relationships`, `department_coordination_requests`, `department_shared_facilities` | `#20`–`#22` | `WF-DEPT-16` | `TS-DEPT-008` | `AC-DEPT-003`, `005` |
| I. Analytics & Reports | `FR-DEPT-063`–`070` | `department_data_quality_snapshots` | `#33` | `WF-DEPT-18` | `TS-DEPT-009` | `AC-DEPT-005`, `007` |
| J. Audit & Governance | `FR-DEPT-071`–`080` | `department_audit_events`, `department_outbox_events` | `#34` | `WF-DEPT-18` | `TS-DEPT-004`, `010` | `AC-DEPT-007`, `010` |

---

## 32. Glossary

- **ABAC:** Attribute-Based Access Control (enforcing `org_unit_id` / `department_id` / `faculty_org_id` boundaries).
- **ADM:** Administration and Meetings Section (observed MSUB administrative section handling governance meetings and leadership appointments, `SRC-DEPT-003`).
- **DAG:** Directed Acyclic Graph — a hierarchy structure guaranteed to contain zero circular parent-child loops.
- **ETag / Optimistic Locking:** HTTP concurrency control mechanism preventing silent lost updates on concurrent edits.
- **IQAC / NAAC:** Internal Quality Assurance Cell / National Assessment and Accreditation Council.
- **Outbox Pattern:** Transactional messaging pattern ensuring database commits and cross-module event publications succeed atomically.
- **RBAC / SoD:** Role-Based Access Control / Separation of Duties.
- **RFC 9457:** IETF Problem Details standard for structured HTTP API error responses.
- **UUIDv7:** Time-ordered 128-bit universally unique identifier used as immutable surrogate primary key across MSU DI.
