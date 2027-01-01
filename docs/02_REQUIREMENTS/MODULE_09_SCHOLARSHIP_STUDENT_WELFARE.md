# MOD-09: Scholarship & Student Welfare Management — Software Requirements Specification (SRS)

## 1. Document Control

| Field | Value |
|---|---|
| **Document ID** | `MSU-DI-SRS-MOD-09` |
| **Development ID** | `MSU-DI-DEV-009` |
| **Module Name** | `MOD-09 — Scholarship & Student Welfare Management` |
| **Project** | `MSU DI — MSU DIGITAL INFRASTRUCTURE` (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`) |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Developer & Project Owner** | Divyesh Bambhaniya |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Status** | Independent Research, Planning & Prototype Development (Documentation Only — Not Officially Endorsed) |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md` |
| **PostgreSQL Schema** | `welfare` (planned logical schema; zero live university DB access) |
| **Primary Dependencies** | `MOD-01`, `MOD-02`, `MOD-03`, `MOD-04`, `MOD-05`, `MOD-06`, `MOD-07`, `MOD-08`, `MOD-13`, `MOD-17`, `MOD-18`, `MOD-19` |

### Mandatory Repository Inspection Summary

Before authoring `MOD-09`, the `MSU DI` repository (`main` branch) was inspected across Foundation documents (`docs/01_PROJECT_FOUNDATION/*`), System Requirements (`MASTER_SRS.md`, `USER_ROLES.md`), Architecture & Security specs (`API_ARCHITECTURE.md`, `DATA_CLASSIFICATION.md`, `SECURITY_ARCHITECTURE.md`), `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (`WP-001`), and Modules `MOD-02` through `MOD-08`. Key verified architectural baselines honored without modifying any existing file:

- **`MOD-05` Financial Boundary (`MODULE_05_FEE_FINANCIAL_MANAGEMENT.md`):** `MOD-05` exposes `POST /api/v1/finance/scholarships/apply` (idempotent on `mod09_award_ref`, `NUMERIC(14,2)`, `is_refundable`), owns `scholarship_adjustments`, `ledger_entries`, payment reconciliation, and `EXEMPT_SCHOLARSHIP_PENDING` invoice tagging (`FR-FIN-042`, `FR-FIN-045`). `MOD-09` never posts accounting entries or claims money was transferred without an authorized `MOD-05` reference.
- **`MOD-08` Organizational Boundary (`MODULE_08_DEPARTMENT_MANAGEMENT.md`):** `MOD-08` owns canonical `org_unit_id` records and active leadership references (`FR-DEPT-055`), consumed read-only by `MOD-09` for departmental verification routing and faculty-level Dean of Students scoping.
- **Data Classification & API Standards:** `Tier 1`–`Tier 4` sensitivity tiers (`DATA_CLASSIFICATION.md`) mandate application-level AES-256-GCM encryption and strict AI/RAG exclusion for `Tier 4 Restricted` welfare cases, grievances, income/disability documents, and government IDs; REST endpoints follow `/api/v1/<domain>/<resource>`, RFC 9457 Problem Details, `Idempotency-Key`, and bounded pagination (`API_ARCHITECTURE.md`).

---

## 2. Executive Summary

`MOD-09 — Scholarship & Student Welfare Management` defines the enterprise requirements and technical architecture for managing student scholarships, financial assistance schemes, renewal lifecycles, non-clinical student welfare support services, and transparent grievance/appeal workflows within **MSU DI**.

Rather than hardcoding rules for any single institutional or government scholarship, `MOD-09` establishes a **versioned, configurable scheme catalogue** paired with an **explainable, auditable eligibility rule engine**. Every screening outcome records rule-by-rule rationale, separates automated eligibility screening from authorized human approval, and provides structured correction cycles so students are never silently rejected over missing or unsynchronized data.

Architecturally, `MOD-09` enforces two foundational guardrails: (1) **strict financial separation**, where `MOD-09` manages scholarship approvals, canonical awards (`mod09_award_ref`), and disbursement status references while `MOD-05` remains the sole system of record for accounting ledgers, fee adjustments, and bank/treasury disbursements; and (2) **strict welfare confidentiality**, where sensitive student welfare requests, cases, referrals, and appeals are classified `Tier 4 Restricted`, encrypted at the application layer (AES-256-GCM), isolated via explicit need-to-know access grants, and kept strictly outside clinical medical diagnosis.

---

## 3. Purpose and Objectives

1. **Configurable Scheme Governance:** Enable authorized administrators to configure, version, publish, and archive diverse institutional, need-based, merit, disability-support, emergency, and external-reference scholarship schemes without code changes.
2. **Fair & Explainable Eligibility:** Provide a deterministic, versioned eligibility rule engine with clear pass/fail explanations, structured correction windows, and dual-authorized manual exception workflows.
3. **End-to-End Lifecycle Integrity:** Track every application from draft through document verification, departmental/committee review, authorized approval, award sanction, `MOD-05` disbursement synchronization, and multi-year renewal.
4. **Confidential Student Welfare Framework:** Support non-clinical student welfare programmes, emergency support requests, restricted casework, consent-based referrals, and follow-up tracking under privacy-by-design and data-minimization rules.
5. **Independent Appeals & Full Auditability:** Guarantee conflict-of-interest-free appeal adjudication and maintain a tamper-evident, append-only audit trail (`ScholarshipAuditEvent`) across all financial-aid and welfare operations.

---

## 4. Scope

`MOD-09` owns **18 core functional domains**:

1. Scholarship scheme master records (`ScholarshipScheme`, `ScholarshipCategory`).
2. Versioned scholarship programme configuration (`ScholarshipSchemeVersion`, `SchemeAllocationBudget`, `ExternalSchemeSyncReference`).
3. Configurable eligibility rule trees and versions (`EligibilityRuleGroup`, `EligibilityRule`).
4. Student application drafting, submission, correction, withdrawal, and tracking (`StudentApplication`, `ApplicationStatusHistory`, `ApplicationCorrectionRequest`).
5. Standardized document type catalogue and secure encrypted document references (`DocumentTypeCatalog`, `ApplicationDocumentReference`).
6. Document and application verification workflows (`DocumentVerification`, `ApplicationReview`).
7. Explainable eligibility evaluation and exception records (`EligibilityEvaluation`, `EligibilityException`).
8. Scholarship committee recommendations and multi-tier authorized approvals (`ApplicationRecommendation`, `ScholarshipApproval`).
9. Award sanction lifecycle, continuation conditions, holds, cancellations, and completion (`ScholarshipAward`, `AwardCondition`).
10. Multi-year renewal and continuation workflows (`AwardRenewal`).
11. Financial assistance programme records (institutional and emergency financial aid).
12. Student welfare programme catalogue and participation tracking (`WelfareProgramme`).
13. Student welfare support and emergency assistance requests (`WelfareServiceRequest`).
14. Restricted welfare cases, explicit access grants, referrals, and follow-ups (`WelfareCase`, `WelfareCaseAccessGrant`, `WelfareReferral`, `WelfareFollowUp`).
15. Student support case status tracking (owner-safe status visibility).
16. Scholarship and welfare grievances, independent appeal reviews, decisions, and escalations (`StudentAppeal`, `AppealReview`, `AppealDecision`, `AppealEscalation`).
17. Scheme-level operational reporting and anonymized KPI feeds (`RPT-SWF-01`–`RPT-SWF-12`).
18. Tamper-evident scholarship and welfare audit history (`ScholarshipAuditEvent`).

---

## 5. Out-of-Scope

| Excluded Capability | Authoritative Owner | Boundary Rationale |
|---|---|---|
| Official fee invoicing, ledger posting, bank/DBT disbursement, payment reconciliation, refunds | `MOD-05` (Fee & Financial Management) | `MOD-09` emits signed `mod09_award_ref` payloads and tracks `MOD-05` status references; it never executes payments or posts accounting journals. |
| Core authentication, SSO, MFA, identity lifecycle, object-storage infrastructure | `MOD-01` (Core Platform & Identity) | `MOD-09` consumes verified identity tokens and encrypted blob storage APIs. |
| Admission applications, merit lists, applicant-to-student conversion | `MOD-02` (Admission Management) | `MOD-09` consumes read-only applicant/admission identity references. |
| Academic programmes, courses, enrolment status, academic sessions | `MOD-03` (Academic Management) | `MOD-09` reads active enrolment and programme context; never modifies academic records. |
| Examination results, CGPA/SGPA computation, marksheets | `MOD-04` (Examination Management) | `MOD-09` consumes authorized result snapshots for merit/renewal checks. |
| Daily attendance capture and attendance shortage computation | `MOD-06` (Attendance Management) | `MOD-09` consumes authorized attendance percentage references only when a scheme requires them. |
| Faculty HR, teaching load, and faculty portal workspace | `MOD-07` (Faculty & Professor Portal) | `MOD-09` exposes authorized committee/reviewer tasks to `MOD-07` via integration contract. |
| Faculty/department hierarchy and HOD/Dean master records | `MOD-08` (Department Management) | `MOD-09` consumes canonical `org_unit_id` and active leadership references (`FR-DEPT-055`). |
| Notification delivery gateways (Email, SMS, Push) | `MOD-13` (Notifications) | `MOD-09` emits sanitized notification events; `MOD-13` manages delivery. |
| Statutory governance body charters, official university ordinances | `MOD-17` (Central Administration & Governance) | `MOD-09` references `MOD-17` approval authorities and escalates policy grievances. |
| University-wide BI dashboards and cross-module executive analytics | `MOD-18` (University Analytics) | `MOD-09` publishes anonymized, cell-suppressed aggregates; `MOD-18` owns institutional BI. |
| Clinical diagnosis, medical records, psychiatric therapy notes, prescriptions | Out-of-Scope (External Clinical/Health Systems) | `MOD-09` is strictly a non-clinical student welfare coordination and referral module. |
| Visual UI/UX mockups, dashboards, themes, HTML/CSS/React/Next.js frontend code | Deferred (Owner UI Phase) | Strictly excluded per Section 22 UI boundary. |

---

## 6. Terminology

| Term | Definition in `MOD-09` Context |
|---|---|
| **Scholarship Scheme** | A configurable financial aid or scholarship programme (institutional, merit, need-based, disability, emergency, or external-reference) governed by versioned terms and eligibility rules. |
| **Scheme Version** | An immutable, effective-dated snapshot of a scheme's rules, dates, document checklist, and calculation parameters bound to submitted applications. |
| **Explainable Eligibility Evaluation** | A deterministic evaluation record capturing per-rule inputs, operators, thresholds, and pass/fail rationale without opaque black-box scoring. |
| **`mod09_award_ref`** | Globally unique, immutable identifier assigned to an approved `ScholarshipAward` and used as the idempotency and reconciliation key with `MOD-05`. |
| **Disbursement Reference** | A non-ledger tracking record in `MOD-09` representing an installment sent to `MOD-05` and synchronized strictly from authorized `MOD-05` confirmations. |
| **Welfare Case** | A `Tier 4 Restricted`, non-clinical student support record managed by an assigned Welfare Officer (`RL-S06`) under explicit need-to-know access grants. |
| **Conflict-of-Interest (COI) Guard** | System-enforced separation preventing any individual from reviewing, approving, or adjudicating an appeal on an application they previously verified, rejected, or have a declared conflict with. |
| **Evidence Classification (`E1`–`E4`)** | Provenance grading from `E1` (official primary source) to `E4` (proposed architecture/unverified assumption) preventing fabricated institutional claims. |

---

## 7. Stakeholders and Roles

### 7.1 Role Definitions & Responsibilities (`RL-S01`–`RL-S12`)

| Role ID | Role Name | Access Scope | MFA Required | Primary Responsibilities | Explicit Prohibitions |
|---|---|---|---|---|---|
| `RL-S01` | **Student** | Self-Owned Records Only | Optional / Step-up | Browse published schemes/welfare programmes, submit/track/correct/withdraw own applications, upload documents, apply for renewals, submit welfare requests and appeals. | Cannot view other students' records, internal reviewer notes, or alter institutional data. |
| `RL-S02` | **Scholarship Programme Administrator** | Assigned Schemes / Central DSW | Required | Create, configure, version, and close schemes; configure eligibility rules and document catalogues; manage queues; run operational reports. | Cannot unilaterally approve final scholarship awards (`SoD-SWF-01`) or read `Tier 4` welfare cases. |
| `RL-S03` | **Application Verification Officer** | Assigned Queue / Org Scope | Required | Screen submitted applications, check duplicates/anomalies, issue correction requests, complete application verification, escalate complex cases. | Cannot approve awards (`SoD-SWF-01`), edit scheme rules, or access restricted welfare cases. |
| `RL-S04` | **Document Verification Officer** | Assigned Document Queue | Required | Inspect confidential documents via watermarked short-lived tokens, verify checksums, record `VERIFIED`/`REJECTED`/`CLARIFICATION_NEEDED`. | Cannot verify own/related applications (`SoD-SWF-03`), download bulk documents, or approve awards. |
| `RL-S05` | **Academic Eligibility Reviewer** | Assigned Academic / Programme Scope | Required | Review `DATA_INCOMPLETE`/`MANUAL_REVIEW_REQUIRED` evaluations, evaluate renewal academic progression, request documented eligibility exceptions. | Cannot self-approve own eligibility exceptions (`SoD-SWF-02`) or execute final award sanction. |
| `RL-S06` | **Welfare Officer** | Explicitly Granted Welfare Cases Only | Required | Manage welfare programmes, triage support requests, open/manage `Tier 4` welfare cases, coordinate consent-based referrals, log follow-ups, close cases. | Cannot approve scholarship financial awards or access cases without active `WelfareCaseAccessGrant`. |
| `RL-S07` | **Department-Level Authorized Reviewer** | Active `MOD-08` Department / Faculty Scope | Required | Provide departmental/faculty endorsement (e.g., HOD or Faculty Dean of Students) for applications within their `MOD-08` `org_unit_id`. | Cannot access other departments' applications, edit scheme rules, or finalize institutional awards. |
| `RL-S08` | **Scholarship Committee Member** | Assigned Committee Docket | Required | Evaluate verified applications, submit rubric scores and consolidated recommendations, conduct COI-free appeal reviews. | Cannot unilaterally sanction final awards outside authorized tier or review own prior decisions. |
| `RL-S09` | **Authorized Approving Authority** | Delegated Governance Scope (`MOD-17`) | **Mandatory Step-Up** | Execute final scholarship approvals/rejections, cancel awards, approve/deny renewals, adjudicate formal appeals, approve eligibility exceptions. | Cannot modify scheme eligibility rules in place, verify documents, or fabricate `MOD-05` payment confirmations. |
| `RL-S10` | **Financial Integration Service** | Service Principal (`MOD-05` <-> `MOD-09`) | mTLS + Signed JWT | Transmit signed `mod09_award_ref` payloads to `MOD-05` and ingest authorized `MOD-05` disbursement and reconciliation status updates. | Cannot approve scholarships, edit applications, or read `Tier 4` welfare case narratives. |
| `RL-S11` | **Institutional Auditor** | Read-Only Global Audit Scope | Required | Inspect immutable audit trails, approval histories, eligibility traces, reconciliation reports, and redacted welfare metadata. | Strictly read-only; zero write, approve, delete, or unredacted `Tier 4` narrative access without formal legal token. |
| `RL-S12` | **System Administrator** | Infrastructure & Technical Config Only | **Mandatory Step-Up** | Manage service health, retention jobs, backups, integration credentials, and non-business platform configuration. | **Explicitly prohibited** (`SoD-SWF-04`) from approving/rejecting scholarships, altering eligibility rules, or reading `Tier 4` welfare cases. |

### 7.2 RBAC Permission Matrix

Legend: `C` Create, `R` Read, `U` Update, `A` Approve/Decide, `S` Scoped/Own/Assigned Only, `X` Prohibited.

| Capability Domain | `RL-S01` | `RL-S02` | `RL-S03` | `RL-S04` | `RL-S05` | `RL-S06` | `RL-S07` | `RL-S08` | `RL-S09` | `RL-S10` | `RL-S11` | `RL-S12` |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **Scheme Configuration** | `R` (Pub) | `C/R/U` | `R` | `R` | `R` | `R` | `R` | `R` | `R/A` | `X` | `R` | `X` |
| **Application Viewing** | `C/R/U` (S) | `R` | `R` (S) | `R` (S) | `R` (S) | `X` | `R` (S) | `R` (S) | `R` (S) | `X` | `R` | `X` |
| **Document Verification** | `C/R` (S) | `X` | `R` (S) | `R/U` (S) | `R` (S) | `X` | `X` | `R` (S) | `R` (S) | `X` | `R` (S) | `X` |
| **Eligibility Review** | `R` (S) | `R` | `R` (S) | `X` | `R/U` (S) | `X` | `R` (S) | `R/U` (S) | `R/A` | `X` | `R` | `X` |
| **Recommendation** | `X` | `X` | `X` | `X` | `X` | `X` | `U` (Endorse) | `C/R` (S) | `R` | `X` | `R` | `X` |
| **Final Approval / Rejection** | `X` | `X` | `X` | `X` | `X` | `X` | `X` | `X` | `A` (MFA) | `X` | `R` | **`X`** |
| **Award Management** | `R` (S) | `R/U` (Hold) | `X` | `X` | `R` (S) | `X` | `X` | `R` (S) | `A` (Cancel) | `R` | `R` | `X` |
| **Disbursement Status** | `R` (S) | `R/C` (Req) | `X` | `X` | `X` | `X` | `X` | `X` | `R` | `R/U` (Sync) | `R` | `X` |
| **Welfare Case Access (`Tier 4`)** | `C/R` (Req S) | `X` | `X` | `X` | `X` | `C/R/U` (Grant) | `X` | `X` | `X` | `X` | `R` (Meta) | **`X`** |
| **Appeals & Grievances** | `C/R` (S) | `R` (Queue) | `X` | `X` | `X` | `X` | `X` | `R/U` (COI) | `A` (COI) | `X` | `R` | `X` |
| **Reporting** | `X` | `R` | `R` (S) | `R` (S) | `R` (S) | `R` (Agg) | `R` (S) | `R` (S) | `R` | `X` | `R` | `X` |
| **Audit Trail Access** | `X` | `R` (S) | `X` | `X` | `X` | `X` | `X` | `X` | `R` (S) | `X` | `R` (Global) | `R` (Tech) |

### 7.3 Mandatory Separation of Duties (SoD) Rules

- **`SoD-SWF-01` (Verifier–Approver Separation):** No user who verified an application (`RL-S03`), verified its documents (`RL-S04`), or configured the scheme (`RL-S02`) may act as the final approving authority (`RL-S09`) for that same application or renewal.
- **`SoD-SWF-02` (Appeal & Exception COI Separation):** No user who requested an `EligibilityException` or issued an original rejection/cancellation may approve that exception or serve as reviewer/approver on the resulting `StudentAppeal`.
- **`SoD-SWF-03` (Self-Service & Related-Party Isolation):** No staff member may verify documents, endorse, recommend, or approve an application linked to their own `identity_id` or a declared related-party conflict.
- **`SoD-SWF-04` (System Administrator Non-Governance Guardrail):** `RL-S12` (System Administrator) is technically barred at both API gateway and database policy layers from executing scholarship approvals, altering eligibility outcomes, forging `MOD-05` disbursement statuses, or reading `Tier 4` welfare case narratives.

---

## 8. Scholarship Management Architecture

`MOD-09` is designed as a modular service domain within the MSU DI Python/FastAPI modular monolith (isolated under the `welfare` PostgreSQL schema) with strict inbound/outbound integration contracts and zero circular dependencies.

```mermaid
flowchart TD
    S["RL-S01 Student"] --> APP["MOD-09 Application & Renewal Engine"]
    ADM["RL-S02 Scheme Admin"] --> CAT["MOD-09 Scheme Catalogue & Rule Engine"]
    CAT --> APP
    MOD03["MOD-03 Academic (Read Feed)"] --> APP
    MOD04["MOD-04 Examination (Read Feed)"] --> APP
    MOD06["MOD-06 Attendance (Read Feed)"] --> APP
    MOD08["MOD-08 Department Org (Read Feed)"] --> VER["MOD-09 Verification & Committee Review"]
    APP --> VER
    VER --> APR["RL-S09 Authorized Approving Authority"]
    APR --> AWD["MOD-09 Canonical Award (mod09_award_ref)"]
    AWD -->|"Signed Idempotent Payload"| MOD05["MOD-05 Fee & Financial Ledger (Owner)"]
    MOD05 -->|"Signed Status & Reconciliation Sync"| AWD
    S --> WLF["MOD-09 Restricted Welfare Service (Tier 4 AES-256-GCM)"]
    WLF -->|"Explicit Case Grant Only"| WO["RL-S06 Welfare Officer"]
    AWD --> MOD13["MOD-13 Notifications"]
    AWD -->|"Anonymized Aggregates (k>=5)"| MOD18["MOD-18 Analytics"]
    APP --> MOD19["MOD-19 Immutable Audit & Security"]
```

### Architectural Principles

1. **Configuration Over Hardcoding:** Schemes, eligibility rules, document checklists, renewal terms, and appeal SLAs are versioned data records, never hardcoded institutional assumptions.
2. **Separation of Screening & Decision:** Automated eligibility evaluation (`EligibilityEvaluation`) is strictly advisory/explainable; final sanction requires an authorized `RL-S09` decision (`ScholarshipApproval`).
3. **Immutable Decision Lineage:** Scheme versions, submitted applications, document versions, evaluations, approvals, and audit events are append-only/versioned so any historical award can be replayed years later.
4. **Strict Domain Isolation:** Financial ledgers remain in `MOD-05`; academic/exam/attendance/org master data remain in `MOD-03`/`04`/`06`/`08`; `Tier 4` welfare cases are isolated behind explicit `WelfareCaseAccessGrant` checks.

---

## 9. Scheme Configuration

### 9.1 Proposed Configurable Scheme Categories (`E4` — Configurable Taxonomy)

The following categories are **proposed configurable taxonomy entries** and do not assert that every category is currently offered at MSUB:

1. **Merit-Based Scholarships** (academic performance thresholds verified via `MOD-04`).
2. **Need-Based Financial Assistance / Freeships** (household income declarations + verified supporting certificates).
3. **Government-Sponsored Reference Schemes** (institutional tracking and verification for state/central portals such as Digital Gujarat, MYSY, or NSP OTR without hardcoding external statutory rules).
4. **Institutional / University Endowed Scholarships** (university-funded awards governed by `MOD-17`).
5. **Research-Related Student Assistance** (stipend/fellowship tracking aligned with `MOD-03`/`MOD-08`).
6. **Disability-Support Schemes** (assistive and inclusive financial aid with `Tier 4` certificate protection).
7. **Emergency Financial Assistance** (rapid-triage hardship aid such as documented family bereavement or crisis support).
8. **Special Welfare Assistance** (book/equipment aid, hostel/meal support references, or special committee-sanctioned welfare grants).

### 9.2 Scheme Metadata Schema

Every `ScholarshipScheme` + `ScholarshipSchemeVersion` supports: `scheme_code`, `name`, `category_id`, `description`, `sponsoring_authority`, `funding_source_ref`, `eligibility_rule_groups`, `academic_requirements`, `open_at` / `close_at`, `required_doc_types[]`, `award_calc_rule_json` (fixed amount, percentage of `MOD-05` tuition reference, or tiered cap), `award_duration` & `max_duration_terms`, `renewal_conditions[]`, `approval_authority_ref` (`MOD-17`), `allocated_amount_ref` & `max_slots` (`SchemeAllocationBudget`), `status`, `academic_session_ref` (`MOD-03`), `terms_and_conditions`, and `source_evidence_ref` (`E1`–`E4`).

---

## 10. Eligibility Rule Engine

### 10.1 Configurable Rule Architecture

1. **Rule Structure:** Each `EligibilityRule` defines `(attribute_key, source_module, operator, threshold_value_json, is_mandatory, failure_message_template)`.
2. **Supported Operators:** `EQ`, `NEQ`, `GT`, `GTE`, `LT`, `LTE`, `IN`, `NOT_IN`, `BETWEEN`, `EXISTS`, `NOT_EXISTS`.
3. **Rule Groups & AND/OR Logic:** `EligibilityRuleGroup` nodes compose rules using `ALL_OF` (logical AND) and `ANY_OF` (logical OR) up to nesting depth `5`, evaluated deterministically with zero short-circuit hiding (all conditions evaluate so full explanation is generated).
4. **Supported Canonical Attributes:** Academic programme & level (`MOD-03`), enrolment status (`MOD-03`), academic session (`MOD-03`), academic score/CGPA/percentage (`MOD-04`), attendance percentage (`MOD-06`, only where scheme-mandated), household income declaration (`MOD-09`), prior/concurrent awards (`MOD-09`), document availability (`MOD-09`), submission timestamp (`MOD-09`), and scheme-specific verified attributes.
5. **Evaluation Outcomes:**
   - `ELIGIBLE` — All mandatory rule groups passed.
   - `INELIGIBLE` — One or more mandatory conditions deterministically failed based on verified data (eligible for exception review or appeal).
   - `DATA_INCOMPLETE` — One or more upstream feeds (`MOD-03`/`04`/`06`) or required documents are missing/pending; **never auto-rejected**; routes to correction or pending-data queue.
   - `MANUAL_REVIEW_REQUIRED` — Borderline, stacking-conflict, or anomaly-flagged case requiring `RL-S05`/`RL-S08` human scrutiny.
6. **Rule Versioning & Effective Dates:** Every rule group is immutably bound to `scheme_version_id` with `effective_from` / `effective_to`. Applications always evaluate against the version bound at submission unless explicitly re-bound under an approved policy migration.
7. **Fairness & Anti-Discrimination Guardrail:** The engine enforces an allowlist of lawful, scheme-justified attribute keys; arbitrary or unapproved personal attributes cannot be added to rule expressions.

---

## 11. Functional Requirements

Total Functional Requirements: **96** (`FR-SWF-001` through `FR-SWF-096`), spanning Categories A through L.

### A. Scholarship Catalogue (`FR-SWF-001`–`FR-SWF-008`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-001`** | Create Scholarship Scheme Draft | Allow authorized administrators to create a new scholarship scheme record in `DRAFT` state with scheme code, title, category, sponsoring authority, funding source reference, academic session, and evidence citations. | RL-S02 | Authenticated `RL-S02` session; active academic session reference from `MOD-03`. | Creates `ScholarshipScheme` (`DRAFT`) and initial `ScholarshipSchemeVersion` (`v1`); records `SCHEME_CREATED` audit event. | Unique `scheme_code`; valid category ID; non-empty sponsoring authority and terms reference; `409` on duplicate code. | **Must** | Draft scheme persisted with version `v1` and audit entry; invisible to students until published. | MOD-01, MOD-03, MOD-17 |
| **`FR-SWF-002`** | Configure Scheme Parameters & Allocation Caps | Configure award calculation rules (fixed amount, percentage of tuition, tiered ceiling), award duration, renewal eligibility flag, required document checklist, and nominal allocation budget reference. | RL-S02 | Scheme exists in `DRAFT` or `CONFIGURING` status. | Updates versioned scheme parameters and creates/updates `SchemeAllocationBudget` reference; logs `SCHEME_CONFIGURED`. | Monetary ceilings use exact `NUMERIC(14,2)` >= 0; closing date > opening date; allocation slots >= 1 if capped. | **Must** | All calculation rules and budget references validate deterministically without floating-point rounding. | MOD-05, MOD-17 |
| **`FR-SWF-003`** | Attach Approval Authority & Governance Reference | Bind each scholarship scheme to an authorized governance approval authority reference (`MOD-17`) and supporting official notification or policy source citation before publication. | RL-S02, RL-S09 | Scheme in `CONFIGURING` state. | Stores `approval_authority_ref` and `source_evidence_ref` on the active scheme version; enforces completeness gate. | Non-empty authority reference; evidence classification tag (`E1`–`E4`) required; unverified schemes marked `PROVISIONAL`. | **Must** | Scheme cannot transition to `PUBLISHED` without an attached approval authority reference. | MOD-17 |
| **`FR-SWF-004`** | Publish Scholarship Scheme & Open Window | Publish a validated scholarship scheme so eligible students can view terms and apply within the configured application window. | RL-S02, RL-S09 | Scheme has >= 1 validated eligibility rule group, document checklist, and governance sign-off. | Transitions scheme to `PUBLISHED` (and `WINDOW_OPEN` when `now >= open_at`); emits `scheme.published` event to `MOD-13`. | Atomic precondition check; `422` if rules or dates missing; cannot publish past closing date. | **Must** | Published scheme appears in student catalogue strictly within active visibility dates; notification queued. | MOD-13, MOD-17 |
| **`FR-SWF-005`** | Versioned Scheme Modification | Modify an active or published scholarship scheme by creating an immutable new `ScholarshipSchemeVersion` rather than mutating historical terms in place. | RL-S02 | Existing `ScholarshipScheme` exists. | Increments `version_number`, sets `effective_from`, preserves prior version snapshot for already-submitted applications. | Mandatory `change_reason`; prior submitted applications remain bound to their submission `scheme_version_id`. | **Must** | Historical applications retain exact rules and terms active at submission time (`TS-SWF-005`). | MOD-19 |
| **`FR-SWF-006`** | Suspend or Extend Application Window | Temporarily pause (`SUSPENDED`) or extend the closing timestamp of an open scholarship application window with formal authorization and reason logging. | RL-S02, RL-S09 | Scheme in `WINDOW_OPEN` or `WINDOW_CLOSED` state. | Updates window state/closing timestamp, records `SCHEME_WINDOW_UPDATED`, and emits alert via `MOD-13`. | Extension timestamp > current closing timestamp; mandatory authorization note; cannot delete existing applications. | **Should** | Students see updated deadline immediately; audit trail captures prior and new timestamps. | MOD-13, MOD-17 |
| **`FR-SWF-007`** | Close & Archive Scholarship Scheme | Transition a completed scheme to `CLOSED` (no new applications) and subsequently `ARCHIVED` after all awards, disbursements, and appeals reach terminal states. | RL-S02, RL-S09 | Application window expired; for `ARCHIVED`, zero open reviews or appeals. | Marks scheme `CLOSED`/`ARCHIVED`; preserves all historical records in read-only archival state. | Blocks `ARCHIVED` (`409`) if unresolved applications or active appeals exist. | **Must** | Closed schemes reject new applications (`422`) while remaining fully auditable. | MOD-17, MOD-18 |
| **`FR-SWF-008`** | Register External Government Scheme Reference | Record external government portal metadata (e.g., Digital Gujarat, NSP OTR, MYSY) as configurable reference schemes without hardcoding statutory rules or claiming live portal sync unless authorized. | RL-S02 | Authenticated `RL-S02` session. | Creates `ExternalSchemeSyncReference` linking institutional verification tracking to external portal reference IDs. | Explicit `is_external_portal=true` flag; stores portal URL and verification mode (`MANUAL_EXPORT` or `API_CONNECTOR`). | **Should** | External schemes are cleanly distinguished from institutional schemes in catalogue and reporting. | MOD-05, MOD-17 |

### B. Eligibility Management (`FR-SWF-009`–`FR-SWF-016`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-009`** | Define Configurable Eligibility Rule Groups | Create structured `EligibilityRuleGroup` definitions supporting nested `AND`/`OR` combinators bound to a specific `ScholarshipSchemeVersion`. | RL-S02 | Scheme version in `DRAFT` or `CONFIGURING` state. | Persists rule group tree with explicit operator precedence and evaluation order. | Max nesting depth <= 5; acyclic graph check; valid combinator enum (`ALL_OF`, `ANY_OF`). | **Must** | Complex multi-condition scholarship criteria expressible without code deployment. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-010`** | Configure Typed Eligibility Rules & Operators | Define individual `EligibilityRule` items referencing canonical attributes (programme, enrolment status, academic score, attendance %, income ceiling, prior awards) with typed operators (`EQ`, `NEQ`, `GT`, `GTE`, `LT`, `LTE`, `IN`, `NOT_IN`, `BETWEEN`, `EXISTS`). | RL-S02 | Parent `EligibilityRuleGroup` exists. | Stores typed rule specification, threshold values, data source module, and human-readable failure explanation template. | Operator must match attribute data type; rejects discriminatory or unsupported attribute keys (`422`). | **Must** | Invalid attribute/operator combinations are rejected at configuration time. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-011`** | Validate Rule Set Consistency & Dry-Run Simulation | Validate an entire scheme rule set for contradictions, missing data-source mappings, and syntax errors using synthetic test profiles before publication. | RL-S02 | Rule groups configured on draft scheme version. | Runs deterministic dry-run evaluator and returns pass/fail diagnostics without persisting student records. | Only synthetic fixture payloads permitted in dry-run; blocks scheme publication if rule validation fails. | **Should** | Contradictory thresholds (e.g., `income <= 0` and `income >= 100000`) are flagged before publication. | MOD-19 |
| **`FR-SWF-012`** | Execute Explainable Automated Eligibility Evaluation | Evaluate a student application against the bound `ScholarshipSchemeVersion` rule tree using authorized read feeds from `MOD-03`, `MOD-04`, `MOD-06`, and application declarations. | System / RL-S05 | Application submitted or re-evaluation triggered; upstream data feeds accessible. | Produces immutable `EligibilityEvaluation` record with outcome (`ELIGIBLE`, `INELIGIBLE`, `DATA_INCOMPLETE`, `MANUAL_REVIEW_REQUIRED`) and per-rule pass/fail trace. | Never auto-rejects solely due to missing/unfetched upstream data—routes to `DATA_INCOMPLETE` or `MANUAL_REVIEW_REQUIRED`. | **Must** | Every evaluation outputs deterministic rule-by-rule rationale stored for audit (`TS-SWF-001`, `TS-SWF-002`). | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-013`** | Generate Human-Readable Eligibility Explanation | Provide transparent, plain-language explanations of passed, failed, and pending conditions to authorized reviewers and (for their own application) to the applicant. | RL-S01, RL-S03, RL-S05 | Completed `EligibilityEvaluation` exists. | Renders condition-by-condition explanation without exposing internal system internals or other students' data. | Student view masks internal reviewer notes and third-party confidential flags. | **Must** | Applicant and reviewer can trace exact rule IDs and thresholds driving the screening result. | MOD-01, MOD-13 |
| **`FR-SWF-014`** | Manage Versioned Eligibility Rules & Effective Dates | Associate every `EligibilityRule` and `EligibilityRuleGroup` with `effective_from`, `effective_to`, and `scheme_version_id` so mid-cycle policy updates never corrupt active evaluations. | RL-S02 | Rule modification requested on active scheme. | Freezes prior version and binds new rules to incremented `scheme_version_id`. | Overlapping active versions for the same scheme rejected (`409`); historical versions remain immutable. | **Must** | Evaluations performed before a rule change reproduce identically on audit replay (`TS-SWF-005`). | MOD-19 |
| **`FR-SWF-015`** | Handle Manual Eligibility Review Exceptions | Allow authorized academic reviewers or committee authorities to record a documented `EligibilityException` (e.g., hardship waiver, pending result grace period) when automated screening flags `MANUAL_REVIEW_REQUIRED` or `INELIGIBLE`. | RL-S05, RL-S08, RL-S09 | Evaluation exists and scheme allows documented exceptions. | Creates `EligibilityException` with mandatory rationale, supporting evidence reference, and secondary approver sign-off. | Cannot be self-approved by requester (`SoD-SWF-02`); mandatory `MOD-19` high-privilege audit event. | **Must** | Exceptions are explicitly tagged, dual-authorized, and visible to `RL-S11` auditors. | MOD-17, MOD-19 |
| **`FR-SWF-016`** | Re-Evaluate Eligibility After Corrections or Upstream Updates | Re-run eligibility evaluation when an applicant submits requested corrections or when `MOD-04`/`MOD-06` publishes revised academic/attendance records, appending a new `EligibilityEvaluation` version. | RL-S03, RL-S05, System | Correction submitted or upstream data revision event received; application not in terminal closed state. | Appends new `EligibilityEvaluation` (`evaluation_seq + 1`), links prior evaluation ID, and notifies assigned reviewer. | Preserves all prior evaluation snapshots; blocks re-evaluation after `AWARDED` unless reopened via formal appeal. | **Must** | Re-evaluation updates eligibility status cleanly without overwriting historical screening evidence (`TS-SWF-006`). | MOD-04, MOD-06, MOD-13 |

### C. Student Applications (`FR-SWF-017`–`FR-SWF-024`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-017`** | Initiate Scholarship Application | Allow an authenticated enrolled student (`RL-S01`) to initiate an application for a published scheme whose application window is open. | RL-S01 | Active student identity (`MOD-01`) and active enrolment reference (`MOD-03`); scheme in `WINDOW_OPEN`. | Creates `StudentApplication` in `DRAFT` state bound to current `scheme_version_id` and generates unique application reference number. | Enforces uniqueness guard against active duplicate application for `(student_identity_ref, scheme_id, academic_session_id)` (`409`). | **Must** | Student receives unique application reference; duplicate initiation blocked (`TS-SWF-004`). | MOD-01, MOD-02, MOD-03 |
| **`FR-SWF-018`** | Save & Resume Application Draft | Persist partially completed application drafts with optimistic concurrency protection (`version` / `ETag`) so students can resume across sessions. | RL-S01 | Application owned by student in `DRAFT` or `CORRECTION_REQUIRED` state. | Saves declared form fields and updates `updated_at`; increments row `version`. | Rejects stale concurrent writes (`412 Precondition Failed` / `409 Conflict`); validates field lengths and types. | **Must** | Concurrent edits from two tabs cannot silently overwrite each other (`TS-SWF-013`). | MOD-01 |
| **`FR-SWF-019`** | Submit Scholarship Application | Submit a completed draft application after verifying required declarations, mandatory document attachments, and student consent acknowledgement. | RL-S01 | Application in `DRAFT`, scheme in `WINDOW_OPEN`, all mandatory declarations and document references present. | Transitions status to `SUBMITTED`, locks submitted payload snapshot, records `ApplicationStatusHistory`, and queues initial validation. | Requires `Idempotency-Key`; blocks submission after window close (`422`) or with missing mandatory documents (`TS-SWF-003`). | **Must** | Submitted application is timestamped, immutable to direct student edit, and queued for screening. | MOD-13, MOD-19 |
| **`FR-SWF-020`** | Track Application Status & Timeline | Allow students to inspect real-time status, milestone timestamps, pending action items, and public-safe decision notices for their own applications. | RL-S01 | Authenticated student owns the application. | Returns current status, `ApplicationStatusHistory` milestones, and any open correction requests. | Strict owner-only ABAC check (`403` for other students); excludes internal reviewer deliberations. | **Must** | Student views accurate lifecycle progress without leaking internal reviewer notes. | MOD-01, MOD-13 |
| **`FR-SWF-021`** | Request & Submit Application Corrections | Enable verification officers to issue a structured `ApplicationCorrectionRequest` specifying deficient fields/documents and allow the student to resubmit within a configurable cure window. | RL-S03, RL-S04, RL-S01 | Application in `UNDER_VERIFICATION` or `INCOMPLETE` state. | Transitions to `CORRECTION_REQUIRED`, notifies student (`MOD-13`), and upon student resubmission transitions to `RESUBMITTED` and triggers re-evaluation (`FR-SWF-016`). | Configurable cure deadline; tracks correction count; preserves prior submitted field values in audit history. | **Must** | Deficient applications follow a fair cure cycle instead of silent auto-rejection (`TS-SWF-006`). | MOD-13, MOD-19 |
| **`FR-SWF-022`** | Withdraw Application | Allow a student to voluntarily withdraw an application prior to final award disbursement. | RL-S01 | Application in `DRAFT`, `SUBMITTED`, `CORRECTION_REQUIRED`, `UNDER_VERIFICATION`, or `UNDER_REVIEW`. | Transitions application to `WITHDRAWN`, cancels pending verification/review tasks, and logs `APPLICATION_WITHDRAWN`. | Blocks withdrawal (`409`) once `AWARDED` and disbursement reference sent to `MOD-05` (requires award cancellation flow). | **Must** | Withdrawn application cannot be approved or disbursed; history preserved. | MOD-13, MOD-19 |
| **`FR-SWF-023`** | Pre-Populate Verified Institutional Context (Read-Only) | Pull verified student identity, programme, enrolment status, and department affiliation read-only from `MOD-02`, `MOD-03`, and `MOD-08` during application initiation. | System | Valid `student_identity_ref`. | Displays verified institutional fields as read-only context on the application snapshot without letting applicants tamper with institutional records. | Student cannot override `MOD-03`/`MOD-08` canonical values; discrepancies route to respective source module. | **Must** | Eliminates manual transcription errors while preserving single source of truth. | MOD-02, MOD-03, MOD-08 |
| **`FR-SWF-024`** | Enforce Cross-Scheme Exclusivity & Stacking Rules | Evaluate whether a scheme permits concurrent holding with other active institutional or external scholarships according to configurable scheme policy flags. | System / RL-S05 | Student submits application while holding or applying to another scheme in the same session. | Flags conflicts (`STACKING_CONFLICT`) for verification officer/committee review rather than silent deletion. | Configurable per scheme (`EXCLUSIVE`, `STACKABLE_UP_TO_CAP`, `UNRESTRICTED`). | **Should** | Prevents accidental double-awarding where prohibited by institutional or sponsor policy. | MOD-05, MOD-17 |

### D. Document Management (`FR-SWF-025`–`FR-SWF-032`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-025`** | Configure Document Type Catalogue | Maintain a reusable `DocumentTypeCatalog` defining accepted document types (e.g., income declaration, bonafide reference, disability certificate, hardship letter), MIME types, size limits, validity periods, and sensitivity tiers. | RL-S02 | Authenticated `RL-S02` session. | Creates/updates `DocumentTypeCatalog` entries referenced by scheme checklists. | Allowed MIME whitelist (PDF/PNG/JPEG); max file size configurable; explicit `Tier 3` or `Tier 4` classification required. | **Must** | Every scheme binds to standardized, security-classified document types. | MOD-19 |
| **`FR-SWF-026`** | Upload & Store Secure Document References | Upload supporting documents through `MOD-01`/`MOD-19` encrypted object storage and record only an opaque `ApplicationDocumentReference` (storage URI hash, SHA-256 checksum, MIME type, byte size, sensitivity tier) inside `MOD-09`. | RL-S01 | Application in `DRAFT` or `CORRECTION_REQUIRED`; file passes malware scan and MIME/size check. | Persists `ApplicationDocumentReference` with `PENDING_VERIFICATION` status and cryptographic SHA-256 integrity hash. | Zero public URLs; rejects executables/macros/oversized files (`415`/`413`); encrypts `Tier 4` blobs with AES-256-GCM. | **Must** | Documents are stored securely with tamper-evident hashes and inaccessible via unauthenticated URLs. | MOD-01, MOD-19 |
| **`FR-SWF-027`** | Issue Short-Lived Authorized Document Access Tokens | Generate time-limited, user-bound, watermarked pre-signed viewing references for authorized document verification officers and auditors. | RL-S01, RL-S04, RL-S08, RL-S11 | Caller passes RBAC + scope + sensitivity-tier check. | Issues short-lived signed access reference (e.g., 5-minute TTL) and writes `DOCUMENT_ACCESSED` audit log. | Blocks unauthorized roles (`403`); denies caching (`Cache-Control: no-store`); verifies SHA-256 integrity before serving. | **Must** | Confidential student documents cannot be shared via static links or accessed outside authorized scope. | MOD-01, MOD-19 |
| **`FR-SWF-028`** | Record Document Verification Outcome | Allow a Document Verification Officer (`RL-S04`) to mark each attached document as `VERIFIED`, `REJECTED`, or `CLARIFICATION_NEEDED` with structured remarks. | RL-S04 | Document in `PENDING_VERIFICATION` and officer assigned within valid scope. | Creates immutable `DocumentVerification` record, updates reference status, and logs `DOCUMENT_VERIFIED` or `DOCUMENT_REJECTED`. | Rejection requires a standardized reason code and explanatory comment; officer cannot verify own/family application (`SoD-SWF-03`). | **Must** | Every document carries traceable verification status, officer identity, and timestamp. | MOD-13, MOD-19 |
| **`FR-SWF-029`** | Support Document Resubmission with Version Lineage | Allow an applicant to upload a replacement document when a prior upload is rejected or illegible, retaining the rejected version in immutable history. | RL-S01 | Application in `CORRECTION_REQUIRED` and document in `REJECTED` or `CLARIFICATION_NEEDED`. | Creates new `ApplicationDocumentReference` (`doc_version + 1`) linked via `supersedes_document_id` and resets verification status to `PENDING_VERIFICATION`. | Prior document metadata and verification remarks are never deleted; old version marked `SUPERSEDED`. | **Must** | Full document revision lineage is preserved for audit and appeal review. | MOD-19 |
| **`FR-SWF-030`** | Reuse Verified Multi-Year Certificates Where Permitted | Allow configurable reuse of previously verified multi-year certificates (e.g., multi-year income or disability certificates still within validity period) across renewal or sibling applications. | RL-S01, RL-S04 | Prior verified document exists with `valid_until >= current_date` and scheme permits reuse. | Links existing verified `ApplicationDocumentReference` with explicit `reused_from_document_id` and prompts lightweight validity re-confirmation. | Blocks reuse of expired or revoked certificates (`422`). | **Should** | Reduces repetitive student paperwork while preserving document validity controls. | MOD-01 |
| **`FR-SWF-031`** | Enforce Document Retention & Secure Purge Schedule | Apply configurable retention schedules per document sensitivity tier, supporting legal hold locks during appeals or audits and cryptographic purge upon expiry. | RL-S12, RL-S11 | Retention period elapsed and zero active awards, appeals, or audit holds. | Marks expired blobs for `MOD-19` cryptographic erasure while keeping anonymized audit metadata. | Cannot purge documents under active `LEGAL_HOLD` or open appeal (`409`). | **Must** | Enforces DPDP data minimization without destroying statutory audit trails. | MOD-17, MOD-19 |
| **`FR-SWF-032`** | Verify Document Checksum Integrity on Review & Audit | Automatically verify stored SHA-256 checksums against encrypted object storage payloads prior to verification sign-off and audit inspection. | System / RL-S11 | Document access or audit export initiated. | Confirms hash equality; if mismatch detected, blocks approval, raises `INTEGRITY_ALERT` to `MOD-19`, and locks record. | Zero silent pass on checksum mismatch; emits high-severity security event. | **Must** | Any storage tampering is immediately detected and escalated. | MOD-19 |

### E. Application Verification (`FR-SWF-033`–`FR-SWF-040`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-033`** | Automated Initial Completeness Validation | Run automated initial validation upon submission checking mandatory fields, required document types, enrolment activity (`MOD-03`), and window validity. | System | Application transitioned to `SUBMITTED`. | Transitions valid applications to `INITIAL_VALIDATED` and incomplete ones to `INCOMPLETE` with actionable checklist. | Deterministic check against bound `scheme_version_id`; logs `INITIAL_VALIDATION_COMPLETED`. | **Must** | Incomplete submissions are immediately flagged with specific missing items (`TS-SWF-003`). | MOD-03, MOD-13 |
| **`FR-SWF-034`** | Duplicate & Anomaly Screening | Detect exact duplicate applications, overlapping identical bank/document hashes across distinct students, or rapid repeated submissions. | System / RL-S03 | Application passes initial validation. | Flags suspected duplicates/anomalies with `ANOMALY_FLAGGED` badge for human verification review; never silently deletes. | Checks `(student_identity_ref, scheme_id, academic_session_id)` and document SHA-256 collisions across applicants. | **Must** | Duplicate applications are blocked or escalated for officer inspection (`TS-SWF-004`). | MOD-02, MOD-19 |
| **`FR-SWF-035`** | Scoped Verification Queue Assignment | Route validated applications into verification queues scoped by faculty/department (`MOD-08`) or scheme workload, supporting manual reassignment by authorized coordinators. | RL-S02, RL-S03 | Application in `ELIGIBILITY_EVALUATED` state. | Assigns `ApplicationVerification` task to eligible `RL-S03` / `RL-S07` officers within matching organizational scope. | Verifies assignee holds active role in target `org_unit_id` (`MOD-08`) and has no conflict of interest. | **Must** | Officers only view and process applications within their assigned organizational or scheme scope. | MOD-08 |
| **`FR-SWF-036`** | Conduct Application Verification & Checklist Sign-Off | Allow `RL-S03` to verify declared particulars against verified documents (`FR-SWF-028`) and upstream `MOD-03`/`MOD-04`/`MOD-06` snapshots, recording structured verification outcome. | RL-S03 | All mandatory documents verified; application assigned to officer. | Records `VERIFIED`, `CORRECTION_REQUIRED`, or `ESCALATED` outcome with structured verification checklist and notes. | Blocks `VERIFIED` transition (`422`) if any mandatory document remains `PENDING_VERIFICATION` or `REJECTED`. | **Must** | Only completely verified applications advance to committee review. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-037`** | Department-Level Authorized Endorsement | Support optional scheme-configured department/faculty endorsement by an authorized department reviewer (`RL-S07`, e.g., HOD or Faculty Dean of Students) resolved via `MOD-08`. | RL-S07 | Scheme requires departmental endorsement and application belongs to reviewer's `org_unit_id`. | Records departmental endorsement or query with timestamp and `org_unit_id` reference. | Scope enforced against `MOD-08` active department leadership feed; cannot endorse outside assigned unit (`403`). | **Should** | Faculty/department endorsement integrates seamlessly without duplicating `MOD-08` org records. | MOD-07, MOD-08 |
| **`FR-SWF-038`** | Record Internal Verification Notes | Allow verification officers and reviewers to attach timestamped internal review notes restricted strictly to authorized staff and auditors. | RL-S03, RL-S04, RL-S05, RL-S07 | Application under active verification or review. | Appends immutable note to `ApplicationReview` history. | Notes are append-only (no destructive edit/delete); strictly hidden from student API responses. | **Must** | Internal scrutiny context is preserved cleanly for committee and audit review. | MOD-19 |
| **`FR-SWF-039`** | Escalate Complex or Disputed Applications | Escalate applications involving borderline eligibility, anomaly flags, or contested documents to `RL-S05` (Academic Eligibility Reviewer) or `RL-S08` (Scholarship Committee). | RL-S03, RL-S07 | Application in `UNDER_VERIFICATION`. | Transitions to `ESCALATED`, creates escalation ticket with reason code, and notifies target escalation queue. | Mandatory escalation reason code and evidence summary. | **Must** | Borderline cases receive formal higher-level review instead of ad-hoc rejection. | MOD-13, MOD-17 |
| **`FR-SWF-040`** | Track Verification SLA & Aging Alerts | Monitor application time-in-stage against configurable institutional SLA thresholds and trigger aging reminders to officers and programme administrators. | System / RL-S02 | Application remains in verification queue beyond configurable threshold. | Emits SLA aging notification via `MOD-13` and surfaces item on pending verification report (`RPT-SWF-04`). | SLA thresholds are configurable policy parameters (never hardcoded institutional deadlines). | **Should** | Prevents applications from stalling silently during peak scholarship cycles. | MOD-13 |

### F. Evaluation and Approval (`FR-SWF-041`–`FR-SWF-048`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-041`** | Assign Applications to Scholarship Committee Reviewers | Assign verified applications to one or more `RL-S08` Scholarship Committee Members (or faculty reviewers via `MOD-07` reference where authorized) with conflict-of-interest checks. | RL-S02, RL-S09 | Application in `VERIFIED` state. | Creates `ApplicationReview` assignments and notifies reviewers via `MOD-13`. | Enforces `SoD-SWF-01` (verifier cannot be sole final approver) and conflict-of-interest recusal check. | **Must** | Committee members receive scoped review packets with full verification and eligibility traces. | MOD-07, MOD-13 |
| **`FR-SWF-042`** | Record Structured Evaluation & Scoring | Allow committee reviewers (`RL-S08`) and academic reviewers (`RL-S05`) to submit structured evaluation assessments and rubric scores where applicable. | RL-S05, RL-S08 | Reviewer assigned to application. | Persists immutable `ApplicationReview` record with criteria assessments and reviewer signature metadata. | Numeric rubric scores validated within configured scheme min/max range. | **Must** | All review evaluations are traceable to individual reviewers with timestamps. | MOD-19 |
| **`FR-SWF-043`** | Submit Formal Award Recommendation | Consolidate committee evaluations into a formal `ApplicationRecommendation` (`RECOMMEND_APPROVE`, `RECOMMEND_WAITLIST`, `RECOMMEND_REJECT`) with proposed award amount reference. | RL-S08 | Required minimum reviewer count completed. | Creates `ApplicationRecommendation` and routes application to `PENDING_APPROVAL` for `RL-S09`. | Proposed award amount cannot exceed scheme ceiling (`422`); quorum check enforced for committee schemes. | **Must** | Approving authority receives a complete, auditable recommendation dossier. | MOD-17 |
| **`FR-SWF-044`** | Execute Authorized Scholarship Approval | Allow only an Authorized Approving Authority (`RL-S09`) with valid governance delegation (`MOD-17`) to approve a recommended application. | RL-S09 | Application in `PENDING_APPROVAL` with valid `ApplicationRecommendation` and available scheme allocation. | Creates immutable `ScholarshipApproval` (`APPROVED`), locks decision payload, triggers award generation (`FR-SWF-049`), and writes `SCHOLARSHIP_APPROVED` audit event. | Strict RBAC + `SoD-SWF-01` + `SoD-SWF-04` (`RL-S12` System Admin strictly blocked `403`); MFA step-up required. | **Must** | Unauthorized approval attempts fail with `403` and security alert (`TS-SWF-007`, `TS-SWF-008`). | MOD-17, MOD-19 |
| **`FR-SWF-045`** | Execute Authorized Rejection with Mandatory Reason | Allow `RL-S09` to formally reject a scholarship application with structured reason codes and student-safe explanation. | RL-S09 | Application in `PENDING_APPROVAL` or `ELIGIBILITY_EVALUATED` (post-review). | Records `ScholarshipApproval` (`REJECTED`), transitions application to `REJECTED`, and dispatches decision + appeal instructions via `MOD-13`. | Mandatory standardized rejection reason code; cannot reject without documented rationale. | **Must** | Student receives clear rejection rationale and configurable appeal window notice. | MOD-13, MOD-17 |
| **`FR-SWF-046`** | Manage Waitlisted Applications & Allocation Release | Place eligible applications exceeding current allocation caps onto a ranked `WAITLISTED` queue and promote them if funds/slots become available. | RL-S08, RL-S09 | Scheme allocation cap reached; application recommended. | Records `WAITLISTED` status with deterministic tie-breaker metadata; supports formal promotion to `PENDING_APPROVAL`. | Promotion requires re-verification of allocation headroom and `RL-S09` approval. | **Should** | Budget-constrained schemes handle overflow transparently and fairly. | MOD-05, MOD-17 |
| **`FR-SWF-047`** | Support Multi-Tier Institutional Approval Chains | Support configurable single-tier or multi-tier approval chains (e.g., Faculty Dean of Students -> Central Scholarship Committee -> Authorized University Authority) per scheme. | RL-S02, RL-S09 | Scheme configured with multi-tier approval sequence. | Enforces strict sequential sign-off; tracks each tier's decision in `ScholarshipApproval`. | Cannot skip tiers; rejection at any tier halts progression and records full chain state. | **Should** | Supports diverse governance workflows without hardcoding one committee structure. | MOD-08, MOD-17 |
| **`FR-SWF-048`** | Preserve Immutable Approval History | Maintain a tamper-evident, append-only history of all recommendations, approvals, rejections, and overrides linked to each application. | System / RL-S11 | Any recommendation or approval action executed. | Writes append-only rows and hash-chained `ScholarshipAuditEvent` entries. | Zero `UPDATE`/`DELETE` permitted on finalized `ScholarshipApproval` records. | **Must** | Auditors can reconstruct every approval decision and approver identity (`TS-SWF-014`). | MOD-19 |

### G. Award Management (`FR-SWF-049`–`FR-SWF-056`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-049`** | Generate Scholarship Award Record | Automatically generate a canonical `ScholarshipAward` record upon `RL-S09` approval, assigning a globally unique `mod09_award_ref`. | System / RL-S09 | Final `ScholarshipApproval` (`APPROVED`) recorded. | Creates `ScholarshipAward` (`ACTIVE_PENDING_DISBURSEMENT`), links `approval_id`, and reserves allocation headroom. | Exactly one active award per approved application (`UNIQUE(application_id)`); exact `NUMERIC(14,2)` amount. | **Must** | Award carries deterministic `mod09_award_ref` compatible with `MOD-05` contract. | MOD-05, MOD-13 |
| **`FR-SWF-050`** | Record Award Amount, Funding & Refundability Metadata | Store approved award amount reference, funding source classification, fee-adjustment vs. direct-aid indicator, and `is_refundable` policy flag on the award record. | RL-S02, RL-S09 | Award generated from approved application. | Populates immutable financial metadata fields required for downstream `MOD-05` ledger treatment. | Amount > 0 and <= scheme maximum; explicit boolean `is_refundable` flag required (matches `MOD-05` `FR-FIN-042`). | **Must** | Downstream `MOD-05` receives unambiguous accounting flags without re-interpreting policy. | MOD-05 |
| **`FR-SWF-051`** | Define Award Duration & Installment Schedule Reference | Record award effective start/end dates, applicable academic terms, and planned installment schedule metadata (e.g., per-semester or annual). | RL-S02, System | Award generated. | Stores `award_start_date`, `award_end_date`, `installment_plan_json`, and renewal cycle anchor. | `award_end_date >= award_start_date`; installment sum must equal total approved award amount. | **Must** | Multi-term awards track each planned disbursement milestone accurately. | MOD-03, MOD-05 |
| **`FR-SWF-052`** | Attach Award Continuation Conditions | Attach structured `AwardCondition` records (e.g., minimum attendance threshold, academic progression, conduct standing) required to maintain or renew an award. | RL-S02, System | Award generated for a conditional scheme. | Persists `AwardCondition` rows copied from the bound `ScholarshipSchemeVersion`. | Conditions reference canonical source modules (`MOD-03`, `MOD-04`, `MOD-06`) and remain auditable. | **Must** | Students and reviewers see exact continuation obligations tied to each award. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-053`** | Issue Official Award Sanction Notice Reference | Generate a structured sanction notice payload and dispatch notification to the student via `MOD-13` containing `mod09_award_ref`, terms, and continuation conditions. | System / RL-S02 | Award created. | Emits `award.sanctioned` event to `MOD-13` and stores notice reference ID. | Notice clearly states that final financial credit/payment is processed by `MOD-05`. | **Must** | Student receives authoritative award confirmation without misrepresenting payment completion. | MOD-13 |
| **`FR-SWF-054`** | Suspend Award Pending Compliance Review | Temporarily place an active award into `ON_HOLD` when a continuation condition breach, enrolment withdrawal (`MOD-03`), or fraud inquiry is raised. | RL-S02, RL-S09 | Award in `ACTIVE` state. | Transitions award to `ON_HOLD`, pauses pending disbursement requests, notifies `MOD-05` and student (`MOD-13`). | Mandatory hold reason code; requires formal review before either reinstatement or cancellation. | **Must** | Prevents erroneous disbursement while a compliance or enrolment issue is investigated. | MOD-03, MOD-05, MOD-13 |
| **`FR-SWF-055`** | Cancel or Revoke Scholarship Award | Allow `RL-S09` to formally cancel an award (e.g., student withdrawal, verified misrepresentation, duplicate external award) with mandatory reason and downstream financial notification. | RL-S09 | Award in `ACTIVE_PENDING_DISBURSEMENT`, `ACTIVE`, or `ON_HOLD`. | Transitions award to `CANCELLED`, releases uncommitted allocation headroom, and emits `award.cancelled` event to `MOD-05` for official accounting reversal if needed. | Requires `RL-S09` authority + MFA; `MOD-09` never directly edits `MOD-05` ledger entries. | **Must** | Award cancellation cleanly notifies `MOD-05` while preserving full historical trail. | MOD-05, MOD-13, MOD-17, MOD-19 |
| **`FR-SWF-056`** | Complete Scholarship Award Lifecycle | Transition an award to `COMPLETED` once its duration concludes and all scheduled disbursement references are confirmed settled by `MOD-05`. | System / RL-S02 | All installments in `CONFIRMED_DISBURSED` and end date reached. | Marks award `COMPLETED`, archives active condition monitors, and logs `AWARD_COMPLETED`. | Blocks `COMPLETED` (`409`) if any disbursement reference remains `PENDING` or `FAILED`. | **Must** | Completed awards transition cleanly to historical reporting and alumni/institutional records. | MOD-05, MOD-18 |

### H. Disbursement Tracking (`FR-SWF-057`–`FR-SWF-064`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-057`** | Create Disbursement Request Reference | Generate a `DisbursementReference` record for each approved award installment queued for financial processing by `MOD-05`. | System / RL-S02 | Award is `ACTIVE` or `ACTIVE_PENDING_DISBURSEMENT` and installment conditions satisfied. | Creates `DisbursementReference` in `REQUESTED` state with unique `disbursement_ref_id` and `Idempotency-Key`. | Sum of requested disbursement references cannot exceed approved award amount (`422`). | **Must** | Every installment has a deterministic, idempotent reference before leaving `MOD-09`. | MOD-05 |
| **`FR-SWF-058`** | Emit Signed Award Disbursement Payload to `MOD-05` | Transmit signed approved award/disbursement payload (`mod09_award_ref`, `student_identity_ref`, `scheme_code`, `credit_amount`, `is_refundable`) to `MOD-05` (`POST /api/v1/finance/scholarships/apply`). | RL-S10 (MOD-09 Service) | Disbursement reference in `REQUESTED` state. | Calls `MOD-05` over mTLS with signed service JWT and `Idempotency-Key`; transitions status to `SUBMITTED_TO_FINANCE` upon `200`/`201` acknowledgement. | Never marks funds as paid upon request submission; retries idempotently on transient `5xx`/network timeout. | **Must** | `MOD-05` ingests award credit cleanly without duplicates; ownership boundary strictly preserved. | MOD-05, MOD-19 |
| **`FR-SWF-059`** | Ingest Authorized Transaction Status Updates from `MOD-05` | Receive signed webhook/callback or authenticated pull updates from `MOD-05` (`RL-S10`) updating disbursement status (`APPLIED_TO_FEE_LEDGER`, `DISBURSED_CONFIRMED`, `DELAYED`, `FAILED`, `REVERSED`). | RL-S10 | Valid `disbursement_ref_id` and verified `MOD-05` service signature. | Updates `DisbursementReference` status, stores `mod05_transaction_ref` and `mod05_scholarship_adj_id`, and logs `DISBURSEMENT_STATUS_SYNCED`. | Rejects unsigned or non-`RL-S10` status mutations (`401`/`403`); human roles cannot fabricate `DISBURSED_CONFIRMED` status. | **Must** | `MOD-09` only reflects disbursement completion when backed by an authorized `MOD-05` reference. | MOD-05, MOD-19 |
| **`FR-SWF-060`** | Track Delayed or Failed Disbursements & Retry Coordination | Record failure/delay reason codes returned by `MOD-05` (e.g., inactive fee account, bank detail mismatch in `MOD-05`, treasury delay) and notify authorized staff and student. | RL-S10, RL-S02 | `MOD-05` reports `FAILED` or `DELAYED` status. | Transitions `DisbursementReference` to `FAILED` or `DELAYED`, records reason code, and queues resolution alert via `MOD-13`. | Never mutates financial accounts directly; routes banking/ledger fixes to `MOD-05` (`TS-SWF-009`). | **Must** | Failed disbursements are visible, traceable, and recoverable without silent data loss. | MOD-05, MOD-13 |
| **`FR-SWF-061`** | Support Government Deferred-Payment Status Reference | Emit verified government scholarship pending-settlement reference to `MOD-05` so `MOD-05` can evaluate `EXEMPT_SCHOLARSHIP_PENDING` invoice tagging (`FR-FIN-045`). | RL-S02, RL-S10 | Approved or verified government scheme application with valid external reference. | Sends `govt_scheme_pending_ref` and expected settlement term to `MOD-05`; revokes flag if application is rejected. | Requires verified `ExternalSchemeSyncReference`; `MOD-05` retains final control of invoice hold/exemption. | **Should** | Protects eligible government scholarship students from wrongful late-fee penalties. | MOD-05 |
| **`FR-SWF-062`** | Record Financial Reconciliation Reference | Store periodic `FinancialReconciliationReference` records matching `MOD-09` approved awards against `MOD-05` posted `scholarship_adjustments` and disbursement totals. | RL-S10, RL-S02, RL-S11 | Scheduled or on-demand reconciliation run with `MOD-05`. | Creates `FinancialReconciliationReference` flagging matched count, variance count, and unresolved discrepancies. | Read-only comparison against `MOD-05` authoritative totals; variances trigger mandatory investigation ticket. | **Must** | Zero silent drift between `MOD-09` awards and `MOD-05` financial ledger. | MOD-05, MOD-18 |
| **`FR-SWF-063`** | View Disbursement History & Reference Trail | Allow authorized staff, auditors, and the recipient student (own records only) to inspect disbursement reference statuses, timestamps, and `MOD-05` reference numbers. | RL-S01, RL-S02, RL-S09, RL-S11 | Award exists with >= 1 `DisbursementReference`. | Returns chronological disbursement reference timeline with clear attribution to `MOD-05`. | Masks sensitive internal bank/treasury tokens; exposes only user-safe reference IDs to students. | **Must** | Transparent end-to-end disbursement visibility without exposing banking secrets. | MOD-05, MOD-19 |
| **`FR-SWF-064`** | Enforce Strict Non-Payment Authority Guardrail | Block any internal `MOD-09` API, batch job, or admin action from posting accounting journal entries, initiating bank transfers, or marking a disbursement paid without a verified `MOD-05` reference. | System | Any mutation targeting `DisbursementReference` terminal paid state. | Rejects unauthorized state transitions (`403`) and logs `FINANCIAL_BOUNDARY_VIOLATION_ATTEMPT` to `MOD-19`. | Cryptographic signature verification of `MOD-05` payload mandatory. | **Must** | Guarantees `MOD-05` remains the sole system of record for financial transactions. | MOD-05, MOD-19 |

### I. Renewal Management (`FR-SWF-065`–`FR-SWF-072`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-065`** | Evaluate Renewal Eligibility Against Continuation Conditions | Automatically evaluate active multi-year awards ahead of the next academic session using `MOD-03` enrolment, `MOD-04` exam progression, and `MOD-06` attendance references. | System / RL-S05 | Award marked `is_renewable=true` and renewal window opens. | Creates `AwardRenewal` pre-screening evaluation detailing each `AwardCondition` pass/fail result. | If `MOD-04` results are pending, flags `PENDING_ACADEMIC_RESULT` rather than auto-denying renewal. | **Must** | Renewal screening is fair, explainable, and synchronized with academic progression. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-066`** | Notify Eligible Students of Renewal Window | Dispatch renewal eligibility notices and required document checklists via `MOD-13` when a multi-year scheme's renewal window opens. | System / RL-S02 | Renewal window active for renewable scheme. | Queues targeted notifications to active award holders via `MOD-13`. | Excludes cancelled or completed awards. | **Should** | Students receive timely reminders to submit continuation applications. | MOD-13 |
| **`FR-SWF-067`** | Submit Scholarship Renewal Application | Allow an existing award holder (`RL-S01`) to submit an `AwardRenewal` application linked to their parent `ScholarshipAward` with updated declarations or documents. | RL-S01 | Parent award in `ACTIVE` state; renewal window open. | Creates `AwardRenewal` (`SUBMITTED`) inheriting immutable parent award lineage and reusing valid certificates where permitted (`FR-SWF-030`). | Unique constraint `(award_id, renewal_academic_session_id)` (`409` on duplicate renewal). | **Must** | Renewal application links cleanly to prior award history (`TS-SWF-010`). | MOD-03, MOD-13 |
| **`FR-SWF-068`** | Conduct Renewal Continuation Review | Route submitted renewal applications to `RL-S03`/`RL-S05` to verify continuation compliance, attendance/academic standing, and updated income/category validity. | RL-S03, RL-S05 | Renewal application in `SUBMITTED` state. | Records renewal review outcome (`RECOMMEND_RENEW`, `CORRECTION_REQUIRED`, `RECOMMEND_DENY`) with rationale. | Verifies upstream `MOD-03`/`MOD-04`/`MOD-06` snapshots before sign-off. | **Must** | Continuation decisions are grounded in verified institutional academic records. | MOD-03, MOD-04, MOD-06 |
| **`FR-SWF-069`** | Approve Scholarship Renewal | Allow `RL-S09` to approve a verified renewal recommendation, extending award coverage for the new academic session and generating the next `DisbursementReference`. | RL-S09 | Renewal recommendation is `RECOMMEND_RENEW` and session allocation headroom exists. | Marks `AwardRenewal` `APPROVED`, updates award active term, and queues disbursement reference for `MOD-05`. | Enforces `SoD-SWF-01` and `SoD-SWF-04`; logs `RENEWAL_APPROVED`. | **Must** | Approved renewals flow seamlessly into `MOD-05` disbursement tracking (`TS-SWF-010`). | MOD-05, MOD-17, MOD-19 |
| **`FR-SWF-070`** | Deny Scholarship Renewal with Appeal Rights | Allow `RL-S09` to deny a renewal application with explicit failed continuation conditions and notify the student of configurable appeal rights. | RL-S09 | Renewal review complete. | Marks `AwardRenewal` `DENIED`, updates parent award to `RENEWAL_DENIED`, and triggers `MOD-13` notice. | Mandatory reason code and failed condition reference; never alters prior academic year's completed disbursements. | **Must** | Denied renewals are transparent, appealable, and preserve historical award records. | MOD-13, MOD-17 |
| **`FR-SWF-071`** | Support Grace Period for Pending Results or Special Hardship | Allow authorized reviewers (`RL-S05`/`RL-S09`) to grant a time-bounded conditional continuation hold when examination results (`MOD-04`) are delayed or documented hardship occurs. | RL-S05, RL-S09 | Renewal blocked solely by pending upstream result or documented hardship. | Sets renewal status to `CONDITIONAL_GRACE` with expiry date; triggers automatic re-check upon expiry or result publication. | Requires documented rationale and approver authorization. | **Should** | Prevents administrative delays in exam publishing from unfairly terminating student aid. | MOD-04, MOD-13 |
| **`FR-SWF-072`** | Track Multi-Year Award Continuity & Cap Limits | Enforce maximum duration and cumulative renewal limits configured on the parent scholarship scheme (e.g., max 3 or 4 academic years). | System | Renewal initiation or approval. | Computes cumulative renewed terms against `max_duration_terms`; blocks renewal beyond statutory/scheme cap unless formal exception exists. | Deterministic integer term count check. | **Must** | Prevents accidental over-extension beyond scheme duration limits. | MOD-03 |

### J. Student Welfare Services (`FR-SWF-073`–`FR-SWF-080`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-073`** | Manage Student Welfare Programme Catalogue | Create, publish, update, and retire non-clinical student welfare programmes (e.g., financial hardship aid, assistive equipment support, peer mentorship, emergency relief, student support workshops). | RL-S02, RL-S06 | Authenticated `RL-S02` or `RL-S06` session. | Persists `WelfareProgramme` records with category, eligibility scope, confidentiality default, and active dates. | Explicitly excludes clinical diagnosis or medical treatment protocols (`422` if misclassified). | **Must** | Students can discover authorized welfare initiatives in a structured catalogue. | MOD-08, MOD-13 |
| **`FR-SWF-074`** | Submit Student Welfare Support Request | Allow an authenticated student (`RL-S01`) to submit a `WelfareServiceRequest` (or emergency support request) with minimal necessary details and optional supporting document reference. | RL-S01 | Active student identity (`MOD-01`). | Creates `WelfareServiceRequest` (`OPEN`), assigns confidentiality classification (`CONFIDENTIAL` or `RESTRICTED`), and generates private tracking ID. | Enforces data minimization (blocks unnecessary medical/clinical fields); encrypts sensitive narrative fields with AES-256-GCM. | **Must** | Student can securely request welfare assistance with strict privacy protection. | MOD-01, MOD-13, MOD-19 |
| **`FR-SWF-075`** | Register Student Participation in Welfare Programmes | Allow students to register for open welfare programmes or initiatives and track participation status without creating a restricted case unless needed. | RL-S01, RL-S06 | Published `WelfareProgramme` with open registration. | Records participation registration and capacity count; sends confirmation via `MOD-13`. | Enforces optional capacity limits and uniqueness per `(student, programme, session)`. | **Should** | Supports general student welfare initiatives cleanly alongside confidential casework. | MOD-13 |
| **`FR-SWF-076`** | Open & Assign Restricted Student Welfare Case | Allow a Welfare Officer (`RL-S06`) to convert a support request into a managed `WelfareCase` with explicit confidentiality tier (`Tier 4 Restricted`) and named caseworker assignment. | RL-S06 | `WelfareServiceRequest` exists. | Creates `WelfareCase`, generates `WelfareCaseAccessGrant` solely for assigned `RL-S06` (and authorized supervisor if escalated), and logs `WELFARE_CASE_CREATED`. | Zero default visibility for `RL-S02`, `RL-S03`, `RL-S07`, `RL-S08`, or `RL-S12` without explicit need-to-know grant (`TS-SWF-011`). | **Must** | Strict need-to-know isolation enforced at API and database query level. | MOD-19 |
| **`FR-SWF-077`** | Coordinate Authorized Welfare Referrals | Allow `RL-S06` to create a `WelfareReferral` referring a student to an authorized institutional support unit (e.g., DSW financial aid, campus health desk, counselling office, disability support cell) with student consent. | RL-S06 | Active `WelfareCase`; documented student consent recorded unless emergency safety exception applies. | Creates `WelfareReferral` containing only minimal necessary referral metadata (never full case notes) and tracks referral status. | Explicit consent flag required; never stores clinical diagnosis or medical records inside `MOD-09`. | **Must** | Referrals coordinate institutional help while maintaining strict non-clinical boundary and privacy. | MOD-08, MOD-13, MOD-19 |
| **`FR-SWF-078`** | Log Welfare Follow-Up & Action Milestones | Record timestamped `WelfareFollowUp` entries tracking outreach, assistance milestones, and next check-in dates on an active `WelfareCase`. | RL-S06 | Caller holds active `WelfareCaseAccessGrant` for the case. | Appends encrypted `WelfareFollowUp` entry and optionally schedules reminder via `MOD-13` (using generic non-sensitive notification text). | Notification payloads sent to `MOD-13` must never include confidential case details or reason text. | **Must** | Follow-ups keep student support active without leaking private content in push/email alerts. | MOD-13, MOD-19 |
| **`FR-SWF-079`** | Close Welfare Case & Archive Restricted Records | Transition a resolved `WelfareCase` to `CLOSED` with structured outcome category, student feedback indicator, and retention timer. | RL-S06 | All open referrals resolved or handed off. | Marks `WelfareCase` `CLOSED`, revokes temporary operational access grants, and retains encrypted record per retention policy. | Mandatory closure outcome code; closed cases remain read-only for authorized `RL-S06` supervisor / `RL-S11` compliance review. | **Must** | Closed welfare cases are cleanly sealed and protected from ongoing casual access. | MOD-19 |
| **`FR-SWF-080`** | Enforce Restricted Welfare Case Access & Break-Glass Audit | Enforce explicit `WelfareCaseAccessGrant` authorization on every read/write of `WelfareCase`, `WelfareReferral`, and `WelfareFollowUp`, logging every access event. | System / RL-S11 | Any API call targeting a `Tier 4` welfare case. | Verifies active `WelfareCaseAccessGrant`; denies all other roles (`403`) including `RL-S12` System Admin; logs `WELFARE_CASE_ACCESSED`. | Zero wildcard queries; `RL-S11` auditors see redacted metadata unless formal legal/governance authorization token is presented. | **Must** | Unauthorized staff cannot inspect confidential student welfare records (`TS-SWF-011`). | MOD-19 |

### K. Grievance and Appeals (`FR-SWF-081`–`FR-SWF-088`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-081`** | Submit Scholarship or Welfare Appeal / Grievance | Allow a student (`RL-S01`) to submit a formal `StudentAppeal` referencing a rejected/ineligible application, denied renewal, cancelled award, or welfare service grievance. | RL-S01 | Referenced application, renewal, award, or welfare request exists and belongs to the student; within configurable appeal window. | Creates `StudentAppeal` (`SUBMITTED`) with appeal category, statement, and supporting document reference; notifies appeal queue via `MOD-13`. | Appeal window duration is a configurable policy parameter; prevents duplicate active appeals on the same decision (`409`). | **Must** | Students have a structured, auditable mechanism to contest decisions. | MOD-13, MOD-19 |
| **`FR-SWF-082`** | Enforce Independent Appeal Reviewer Assignment (COI Guard) | Assign an appeal to an independent reviewer (`RL-S08` / `RL-S09` / designated Grievance Reviewer) who did NOT perform the original verification, rejection, or cancellation. | RL-S02, System | Appeal in `SUBMITTED` state. | Creates `AppealReview` assignment after verifying assignee != original verifier/approver (`SoD-SWF-02`). | Blocks self-review of own prior decision (`403`); logs conflict-of-interest check result. | **Must** | Guarantees procedural fairness and prevents decision-makers from adjudicating their own appeals. | MOD-17, MOD-19 |
| **`FR-SWF-083`** | Review Appeal Evidence & Historical Snapshot | Provide the independent appeal reviewer with read-only access to the original application snapshot, eligibility trace, verification notes, and newly submitted appeal evidence. | RL-S08, RL-S09 | Active `AppealReview` assignment. | Renders complete immutable decision context and records structured `AppealReview` findings. | Original decision records remain immutable during review. | **Must** | Appeal reviewers evaluate complete, untampered evidence. | MOD-19 |
| **`FR-SWF-084`** | Record Formal Appeal Decision | Allow the designated appellate authority (`RL-S09` or authorized appellate body) to record an `AppealDecision` (`UPHELD_OVERTURNED`, `REMANDED_FOR_RE_EVALUATION`, `DISMISSED`). | RL-S09 | `AppealReview` completed. | Persists immutable `AppealDecision`, updates `StudentAppeal` status, and notifies student via `MOD-13`. | Mandatory written rationale; MFA step-up required. | **Must** | Appeal decision is formally documented and communicated (`TS-SWF-012`). | MOD-13, MOD-17, MOD-19 |
| **`FR-SWF-085`** | Execute Post-Appeal Re-Evaluation or Award Reinstatement | Automatically trigger application re-evaluation (`FR-SWF-016`), renewal reopening, or award reinstatement workflow when an appeal decision is `UPHELD_OVERTURNED` or `REMANDED_FOR_RE_EVALUATION`. | System / RL-S09 | `AppealDecision` is `UPHELD_OVERTURNED` or `REMANDED_FOR_RE_EVALUATION`. | Creates linked follow-up state transition referencing `appeal_decision_id` without deleting prior rejection history. | Idempotent trigger; preserves full lineage from original rejection -> appeal -> new approval/award. | **Must** | Overturned decisions progress cleanly to award/disbursement without manual DB fixes (`TS-SWF-012`). | MOD-05, MOD-13 |
| **`FR-SWF-086`** | Escalate Unresolved or High-Severity Appeals | Support formal `AppealEscalation` to higher institutional governance (`MOD-17`, e.g., Student Grievance Redressal Committee) when SLA breaches or policy-level disputes occur. | RL-S02, RL-S08, System | Appeal unresolved past configurable escalation SLA or flagged as policy-level. | Creates `AppealEscalation` record, notifies `MOD-17` governance contact, and logs `APPEAL_ESCALATED`. | Configurable escalation SLA; mandatory escalation summary. | **Should** | Prevents grievances from stagnating and links cleanly to institutional governance. | MOD-13, MOD-17 |
| **`FR-SWF-087`** | Track Appeal Resolution Status & Timelines | Allow students and authorized administrators to track appeal stage, assigned timeline status, and final resolution notice. | RL-S01, RL-S02, RL-S11 | Appeal exists. | Returns status timeline and final decision notice (for student) or aggregate SLA metrics (for admins). | Strict owner-only access for students; internal deliberations masked. | **Must** | Students have transparent visibility into grievance progress. | MOD-13 |
| **`FR-SWF-088`** | Preserve Complete Appeal & Grievance History | Retain immutable appeal records, supporting evidence references, reviewer assignments, and decisions for institutional compliance and audit review. | System / RL-S11 | Appeal created or resolved. | Stores append-only history linked to `ScholarshipAuditEvent`. | Zero deletion permitted; legal-hold flag automatically applied during active appeals. | **Must** | Complete appeal trail is reproducible during institutional or statutory audits. | MOD-17, MOD-19 |

### L. Reporting and Audit (`FR-SWF-089`–`FR-SWF-096`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-SWF-089`** | Generate Scholarship Scheme Catalogue & Utilization Report | Generate operational reports showing active/closed schemes, application volumes, approved awards, and nominal allocation utilization references (`RPT-SWF-01`, `RPT-SWF-11`). | RL-S02, RL-S09, RL-S11 | Authorized reporting scope. | Aggregates scheme counts and utilization references; links financial totals strictly to `MOD-05` reconciled figures. | Applies scope filters; labels `MOD-05` vs. `MOD-09` columns explicitly. | **Must** | Administrators monitor scheme uptake and allocation headroom accurately. | MOD-05, MOD-18 |
| **`FR-SWF-090`** | Generate Application Pipeline & Verification Backlog Report | Produce stage-wise application status summaries, eligibility pass/fail distributions, and pending verification queues (`RPT-SWF-02`, `RPT-SWF-03`, `RPT-SWF-04`). | RL-S02, RL-S03, RL-S07 | Authorized operational role. | Returns filterable counts by scheme, session, faculty/department (`MOD-08`), and SLA aging bucket. | Departmental reviewers (`RL-S07`) restricted strictly to their `MOD-08` unit. | **Must** | Bottlenecks in document verification or committee review are immediately visible. | MOD-08, MOD-18 |
| **`FR-SWF-091`** | Generate Approved Awards, Renewals & Disbursement Summary | Produce reports summarizing approved awards, renewal outcomes, and `MOD-05`-synchronized disbursement statuses (`RPT-SWF-05`, `RPT-SWF-06`, `RPT-SWF-07`, `RPT-SWF-08`). | RL-S02, RL-S09, RL-S11 | Authorized reporting role. | Aggregates award counts and disbursement status buckets reconciled with `FinancialReconciliationReference`. | Reconciles 1:1 with `MOD-05` reference totals; masks student PII in aggregate exports. | **Must** | Leadership can track award-to-disbursement progress without ledger discrepancy. | MOD-05, MOD-18 |
| **`FR-SWF-092`** | Generate Privacy-Preserving Welfare Activity & Appeal Reports | Generate strictly anonymized aggregate reports on welfare service demand, referral categories, and appeal resolution SLAs (`RPT-SWF-09`, `RPT-SWF-10`). | RL-S06, RL-S09, RL-S11 | Authorized supervisory or audit role. | Outputs aggregate counts with minimum cell-size suppression (`k >= 5`) so individual students cannot be re-identified. | Zero `Tier 4` case narratives, student names, or IDs permitted in aggregate welfare reports. | **Must** | Welfare trend reporting supports planning without compromising student confidentiality. | MOD-18, MOD-19 |
| **`FR-SWF-093`** | Generate Data Quality & Exception Report | Identify applications with missing upstream `MOD-03`/`MOD-04`/`MOD-06` links, stale pending disbursements, duplicate flags, or unverified document backlogs (`RPT-SWF-12`). | RL-S02, RL-S11 | Authorized admin or auditor. | Lists actionable data-hygiene anomalies with source module references. | Read-only diagnostic report; logs export access. | **Should** | Maintains high operational data hygiene across module integrations. | MOD-03, MOD-04, MOD-05, MOD-06 |
| **`FR-SWF-094`** | Publish Anonymized Aggregated Metrics to `MOD-18` | Publish anonymized, aggregated scholarship and welfare KPI feeds to `MOD-18` (University Analytics) without transmitting `Tier 4` records or raw student PII. | System (MOD-09 Service) | Scheduled analytics sync. | Emits de-identified aggregate metrics keyed by `org_unit_id` (`MOD-08`), `academic_session_id` (`MOD-03`), and `scheme_category`. | Enforces small-cell suppression (`k >= 5`); `MOD-18` owns university-wide cross-module dashboards. | **Must** | `MOD-18` receives clean institutional KPIs while `MOD-09` preserves student privacy. | MOD-03, MOD-08, MOD-18 |
| **`FR-SWF-095`** | Maintain Append-Only Tamper-Evident Audit Trail | Record immutable, hash-chained `ScholarshipAuditEvent` entries for every state transition, eligibility override, document access, approval, disbursement sync, welfare access, and report export. | System / RL-S11 | Any auditable event occurs. | Writes append-only audit record containing actor ID, role, correlation ID, entity ID, before/after state hashes, and `prev_event_hash`. | Database permissions revoke `UPDATE`/`DELETE` on `scholarship_audit_events`; forwarded to `MOD-19` SIEM. | **Must** | Full chronological audit trail is verifiable and tamper-evident (`TS-SWF-014`). | MOD-19 |
| **`FR-SWF-096`** | Audit-Logged Controlled Report Export | Enforce explicit permission checks, watermarking metadata, and mandatory audit logging on every CSV/JSON report export initiated from `MOD-09`. | RL-S02, RL-S09, RL-S11 | User requests report download/export. | Generates scoped export, embeds export correlation ID, and writes `REPORT_EXPORTED` audit event with filter parameters and row count. | Blocks bulk export of `Tier 4` documents or raw welfare narratives (`403`); enforces rate limits. | **Must** | Prevents silent exfiltration of student financial or welfare datasets. | MOD-19 |


---

## 12. Business Rules

| Rule ID | Business Rule Statement | Enforcement Point |
|---|---|---|
| `BR-SWF-01` | **No Hardcoded Statutory Rules:** Government or institutional scholarship ceilings, deadlines, and quotas must be stored as versioned configuration records, never hardcoded in application code. | Scheme & Rule Engine (`FR-SWF-002`, `FR-SWF-010`) |
| `BR-SWF-02` | **No Silent Auto-Rejection on Missing Data:** Missing upstream `MOD-04`/`MOD-06` data or incomplete uploads must route to `DATA_INCOMPLETE` or `CORRECTION_REQUIRED`, never straight to terminal `REJECTED`. | Eligibility Engine (`FR-SWF-012`, `FR-SWF-021`) |
| `BR-SWF-03` | **Screening vs. Approval Separation:** Automated eligibility `ELIGIBLE` status never creates an award; an authorized `RL-S09` MFA-verified approval (`ScholarshipApproval`) is strictly mandatory. | Approval Service (`FR-SWF-044`) |
| `BR-SWF-04` | **Strict `MOD-05` Financial Boundary:** `MOD-09` never posts ledger entries, never initiates bank transfers, and never marks a disbursement `DISBURSED_CONFIRMED` without a signed `MOD-05` callback/reconciliation reference. | Disbursement Service (`FR-SWF-058`, `FR-SWF-064`) |
| `BR-SWF-05` | **Unique Active Application Guard:** A student may hold at most one non-withdrawn, non-cancelled application per `(scheme_id, academic_session_ref)`. | Application Service (`FR-SWF-017`) |
| `BR-SWF-06` | **Exact Monetary Arithmetic:** All monetary ceilings, award amounts, and reconciliation totals must use fixed-point `NUMERIC(14,2)` / `Decimal` arithmetic; binary floating-point types are prohibited. | Schema & API (`FR-SWF-002`, `FR-SWF-049`) |
| `BR-SWF-07` | **Non-Clinical Welfare Boundary:** `MOD-09` must never store medical diagnoses, clinical therapy notes, or prescriptions; clinical needs are coordinated strictly via minimal consent-based referrals. | Welfare Service (`FR-SWF-073`, `FR-SWF-077`) |
| `BR-SWF-08` | **COI-Free Appeal Adjudication:** Appeal reviewers and appellate decision-makers must have zero prior verification, rejection, or cancellation role on the contested record. | Appeal Service (`FR-SWF-082`) |
| `BR-SWF-09` | **Admin Non-Approval & Non-Welfare Access:** `RL-S12` (System Administrator) has zero authority to approve scholarships or view `Tier 4` welfare case narratives. | RBAC / ABAC Policy (`SoD-SWF-04`) |
| `BR-SWF-10` | **Immutable Version Binding:** Modifying a published scheme creates a new `ScholarshipSchemeVersion`; already-submitted applications retain their original bound rules and terms. | Scheme Service (`FR-SWF-005`, `FR-SWF-014`) |

---

## 13. Application Lifecycle

### 13.1 Conceptual Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Initiate Application (RL-S01)
    DRAFT --> SUBMITTED: Submit (Window Open + Docs)
    DRAFT --> WITHDRAWN: Student Withdraws
    SUBMITTED --> INITIAL_VALIDATED: Completeness Check Pass
    SUBMITTED --> INCOMPLETE: Missing Fields/Docs
    INCOMPLETE --> CORRECTION_REQUIRED: Issue Cure Request
    CORRECTION_REQUIRED --> RESUBMITTED: Student Resubmits
    CORRECTION_REQUIRED --> WITHDRAWN: Student Withdraws
    RESUBMITTED --> INITIAL_VALIDATED: Re-Validate
    INITIAL_VALIDATED --> ELIGIBILITY_EVALUATED: Rule Engine Run
    ELIGIBILITY_EVALUATED --> UNDER_VERIFICATION: Eligible / Manual Review
    ELIGIBILITY_EVALUATED --> INELIGIBLE: Mandatory Rule Failed
    INELIGIBLE --> APPEAL_SUBMITTED: Student Appeals
    UNDER_VERIFICATION --> CORRECTION_REQUIRED: Deficient Doc/Info
    UNDER_VERIFICATION --> VERIFIED: Docs & Data Verified
    UNDER_VERIFICATION --> ESCALATED: Anomaly / Borderline
    ESCALATED --> UNDER_REVIEW: Committee Escalation
    VERIFIED --> UNDER_REVIEW: Committee Evaluation
    UNDER_REVIEW --> PENDING_APPROVAL: Recommendation Submitted
    PENDING_APPROVAL --> APPROVED: RL-S09 Authorized Approval
    PENDING_APPROVAL --> WAITLISTED: Cap Reached
    PENDING_APPROVAL --> REJECTED: RL-S09 Formal Rejection
    WAITLISTED --> PENDING_APPROVAL: Slot Released
    REJECTED --> APPEAL_SUBMITTED: Student Appeals
    APPEAL_SUBMITTED --> UNDER_REVIEW: Appeal Upheld / Remanded
    APPEAL_SUBMITTED --> CLOSED: Appeal Dismissed
    APPROVED --> AWARDED: Generate mod09_award_ref
    AWARDED --> DISBURSEMENT_PENDING: Send Ref to MOD-05
    DISBURSEMENT_PENDING --> ACTIVE_DISBURSED: MOD-05 Confirmed
    DISBURSEMENT_PENDING --> DISBURSEMENT_DELAYED: MOD-05 Delayed/Failed
    DISBURSEMENT_DELAYED --> DISBURSEMENT_PENDING: Retry / Fix in MOD-05
    ACTIVE_DISBURSED --> RENEWAL_IN_PROGRESS: Next Session Renewal
    ACTIVE_DISBURSED --> AWARD_CANCELLED: RL-S09 Cancellation
    ACTIVE_DISBURSED --> COMPLETED: Term Concluded
    RENEWAL_IN_PROGRESS --> ACTIVE_DISBURSED: Renewal Approved
    RENEWAL_IN_PROGRESS --> RENEWAL_DENIED: Renewal Denied
    RENEWAL_DENIED --> APPEAL_SUBMITTED: Student Appeals
    AWARD_CANCELLED --> CLOSED
    COMPLETED --> CLOSED
    WITHDRAWN --> CLOSED
    CLOSED --> [*]
```

### 13.2 Transition Permissions & Audit Matrix

| Transition | Authorized Actor(s) | Precondition | Mandatory Audit Event |
|---|---|---|---|
| `[*] -> DRAFT` | `RL-S01` | Open window, active `MOD-03` enrolment, no duplicate | `APPLICATION_INITIATED` |
| `DRAFT -> SUBMITTED` | `RL-S01` | Mandatory fields, documents, consent, `Idempotency-Key` | `APPLICATION_SUBMITTED` |
| `SUBMITTED -> ELIGIBILITY_EVALUATED` | System / `RL-S05` | Initial validation passed | `ELIGIBILITY_EVALUATED` |
| `* -> CORRECTION_REQUIRED` | `RL-S03`, `RL-S04` | Deficient field/document identified | `CORRECTION_REQUESTED` |
| `UNDER_VERIFICATION -> VERIFIED` | `RL-S03` (+ `RL-S07` if required) | All mandatory documents `VERIFIED` | `APPLICATION_VERIFIED` |
| `UNDER_REVIEW -> PENDING_APPROVAL` | `RL-S08` | Committee quorum & recommendation recorded | `RECOMMENDATION_SUBMITTED` |
| `PENDING_APPROVAL -> APPROVED / REJECTED` | `RL-S09` (MFA) | `SoD-SWF-01` & `SoD-SWF-04` verified | `SCHOLARSHIP_APPROVED` / `SCHOLARSHIP_REJECTED` |
| `APPROVED -> DISBURSEMENT_PENDING` | System / `RL-S10` | `mod09_award_ref` generated & sent to `MOD-05` | `DISBURSEMENT_REQUESTED` |
| `DISBURSEMENT_PENDING -> ACTIVE_DISBURSED` | `RL-S10` (Signed `MOD-05` Callback) | Verified `mod05_transaction_ref` | `DISBURSEMENT_STATUS_SYNCED` |
| `ACTIVE_DISBURSED -> AWARD_CANCELLED` | `RL-S09` (MFA) | Formal revocation reason; `MOD-05` notified | `AWARD_CANCELLED` |
| `REJECTED / INELIGIBLE / RENEWAL_DENIED -> APPEAL_SUBMITTED` | `RL-S01` | Within configurable appeal window | `APPEAL_SUBMITTED` |

---

## 14. Document Verification

1. **Catalogue-Driven Checklists:** Each `ScholarshipSchemeVersion` binds to standardized `DocumentTypeCatalog` entries specifying allowed MIME types (PDF, PNG, JPEG), max byte sizes, validity duration, and sensitivity tier (`Tier 3` or `Tier 4`).
2. **Zero Public Storage Exposure:** Files are uploaded via `MOD-01`/`MOD-19` encrypted object storage, scanned for malware, hashed with SHA-256, and stored in `MOD-09` strictly as opaque `ApplicationDocumentReference` metadata.
3. **Controlled Officer Viewing:** `RL-S04` inspects documents exclusively through short-lived (5-minute TTL), user-watermarked signed tokens (`FR-SWF-027`) after automated SHA-256 integrity verification (`FR-SWF-032`).
4. **Immutable Verification & Resubmission Lineage:** Every verification outcome (`VERIFIED`, `REJECTED`, `CLARIFICATION_NEEDED`) is recorded in `DocumentVerification`. Rejected uploads trigger `CORRECTION_REQUIRED`; replacement uploads create `doc_version + 1` linked via `supersedes_document_id` so prior evidence is never destroyed.
5. **Multi-Year Reuse:** Where permitted by scheme policy, verified multi-year certificates within `valid_until` may be linked (`reused_from_document_id`) to reduce student burden.

---

## 15. Review and Approval

1. **Multi-Stage Scrutiny:** Verified applications progress through optional departmental endorsement (`RL-S07`, scoped via `MOD-08`), academic eligibility review (`RL-S05` for exceptions/borderline cases), and Scholarship Committee evaluation (`RL-S08`).
2. **Quorum & Recommendation Controls:** Committee schemes enforce configurable quorum thresholds before generating an `ApplicationRecommendation` with proposed award amount <= scheme ceiling.
3. **Authorized Sanction Only:** Only `RL-S09` (Authorized Approving Authority mapped to `MOD-17` delegation) with step-up MFA may issue `APPROVED` or `REJECTED` decisions in `ScholarshipApproval`.
4. **Waitlist Fairness:** When `SchemeAllocationBudget` headroom is exhausted, recommended applications enter `WAITLISTED` with deterministic tie-breaking rules and require explicit `RL-S09` sanction upon slot release.

---

## 16. Award Management

1. **Canonical Award Creation:** Final approval triggers deterministic creation of `ScholarshipAward` with globally unique `mod09_award_ref`, exact `NUMERIC(14,2)` amount, `is_refundable` flag, funding source reference, and installment schedule.
2. **Continuation Conditions:** Scheme continuation rules (attendance, progression, enrolment) are copied into `AwardCondition` rows so terms remain fixed to the award's sanction version.
3. **Award Holds & Cancellations:** Compliance holds (`ON_HOLD`) pause pending disbursement requests without mutating past records. Formal cancellation (`CANCELLED`, `RL-S09` + MFA) releases uncommitted allocation headroom and emits `award.cancelled` to `MOD-05` for official financial reversal handling.
4. **Completion:** Awards transition to `COMPLETED` only after award end date and `MOD-05` confirmation of all scheduled disbursement references.

---

## 17. Disbursement Tracking

`MOD-09` tracks disbursement lifecycle states **strictly as synchronized references** to `MOD-05`, which owns official fee ledger adjustments, bank/DBT disbursements, and accounting reconciliation.

```mermaid
sequenceDiagram
    participant APR as RL-S09 Approving Authority
    participant MOD09 as MOD-09 Scholarship Service
    participant MOD05 as MOD-05 Fee & Financial Service
    participant MOD13 as MOD-13 Notifications

    APR->>MOD09: POST /approvals (APPROVED + MFA)
    MOD09->>MOD09: Create ScholarshipAward (mod09_award_ref) & DisbursementReference (REQUESTED)
    MOD09->>MOD05: POST /api/v1/finance/scholarships/apply (Idempotency-Key, mTLS, Signed JWT)
    alt MOD-05 Accepts Payload
        MOD05-->>MOD09: 201 Created (scholarship_adj_id, status: QUEUED)
        MOD09->>MOD09: Update DisbursementReference (SUBMITTED_TO_FINANCE)
        MOD05->>MOD05: Post ledger_entries / Process Official Disbursement
        MOD05->>MOD09: POST /disbursement-references/{id}/sync (Signed Callback: DISBURSED_CONFIRMED + mod05_transaction_ref)
        MOD09->>MOD09: Update DisbursementReference (DISBURSED_CONFIRMED)
        MOD09->>MOD13: Emit student confirmation (Reference ID only)
    else MOD-05 Reports Delay or Failure
        MOD05->>MOD09: POST /disbursement-references/{id}/sync (Signed Callback: FAILED/DELAYED + reason_code)
        MOD09->>MOD09: Update DisbursementReference (FAILED/DELAYED)
        MOD09->>MOD13: Alert RL-S02 & Student to resolve in MOD-05
    end
```

### Reconciliation & Government Deferred-Payment Safeguards

- **Periodic Reconciliation:** `FinancialReconciliationReference` compares `MOD-09` approved award totals against `MOD-05` authoritative `scholarship_adjustments` totals (`NUMERIC(14,2)`), flagging any variance for immediate audit review.
- **Government Scholarship Pending Hold:** For verified external government schemes awaiting state/central DBT funds, `MOD-09` transmits a verified `govt_scheme_pending_ref` so `MOD-05` can evaluate `EXEMPT_SCHOLARSHIP_PENDING` tagging (`FR-FIN-045`) without `MOD-09` directly modifying fee invoices.

---

## 18. Renewal Management

1. **Automated Pre-Screening:** Ahead of each academic session, `MOD-09` evaluates active renewable awards against `AwardCondition` rules using read-only feeds from `MOD-03` (continued enrolment), `MOD-04` (academic progression), and `MOD-06` (attendance, if scheme-mandated).
2. **Pending-Result Grace:** If `MOD-04` has not yet published term results, renewal pre-screening marks `PENDING_ACADEMIC_RESULT` and supports authorized `CONDITIONAL_GRACE` holds (`FR-SWF-071`) instead of premature termination.
3. **Streamlined Student Renewal:** Students submit `AwardRenewal` referencing their parent `ScholarshipAward`, reusing valid multi-year certificates where allowed (`FR-SWF-030`).
4. **Duration Cap Enforcement:** `term_sequence_no` is checked deterministically against `max_duration_terms` on the bound scheme version. Approved renewals (`RL-S09`) generate next-term `DisbursementReference` entries for `MOD-05`.

---

## 19. Student Welfare Management

### 19.1 Scope & Non-Clinical Boundary

`MOD-09` provides a structured digital framework for **non-clinical student welfare services**: financial hardship assistance, emergency relief requests, assistive/disability support coordination, welfare programme registrations, and authorized institutional referrals. **`MOD-09` is explicitly NOT a medical diagnosis, electronic health record (EHR), or clinical psychotherapy system.**

### 19.2 Confidentiality Tiers & Data Minimization

| Welfare Record Type | Sensitivity Tier | Access Control Rule | Data Minimization Constraint |
|---|---|---|---|
| `WelfareProgramme` Catalogue | `Tier 1 Public` | Authenticated students & staff | Programme description, schedule, eligibility scope only. |
| Programme Registration | `Tier 3 Confidential` | Student (own) + `RL-S06` | Identity reference + participation status only. |
| `WelfareServiceRequest` | `Tier 4 Restricted` | Student (own) + triaging `RL-S06` | Collects only minimal purpose-bound summary; rejects clinical/diagnostic fields. |
| `WelfareCase`, `WelfareReferral`, `WelfareFollowUp` | `Tier 4 Restricted` | **Explicit `WelfareCaseAccessGrant` only** (`RL-S06`) | AES-256-GCM field encryption; zero access for `RL-S02`, `RL-S03`, `RL-S07`, `RL-S08`, `RL-S12`; strictly excluded from AI/RAG indexing. |

### 19.3 Referral & Notification Privacy Rules

- **Consent-First Referrals:** `WelfareReferral` requires documented student consent (`student_consent_recorded = true`) unless a documented emergency safety exception is logged, and transmits only minimal necessary referral metadata to the receiving unit.
- **Sanitized Notifications:** Push/email alerts sent via `MOD-13` for welfare cases or follow-ups must contain strictly generic text (e.g., *"You have an update on your Student Support Request"*), never case categories, hardship descriptions, or referral targets.

---

## 20. Grievance and Appeals

1. **Right to Appeal:** Students may contest `INELIGIBLE` screenings, `REJECTED` applications, `RENEWAL_DENIED` outcomes, `AWARD_CANCELLED` actions, or welfare service grievances by submitting a `StudentAppeal` within a **configurable institutional policy window** (not hardcoded).
2. **Independent Adjudication (`SoD-SWF-02`):** The system automatically blocks assignment of an appeal to any officer, committee member, or approver who participated in the contested decision.
3. **Structured Outcomes:** Appellate authorities (`RL-S09` / designated appellate panel) issue an MFA-verified `AppealDecision`:
   - `UPHELD_OVERTURNED` — Automatically triggers award reinstatement or approval routing linked to `appeal_decision_id`.
   - `REMANDED_FOR_RE_EVALUATION` — Returns application to verification/eligibility engine with appellate instructions.
   - `DISMISSED` — Closes appeal with written rationale while preserving complete audit lineage.
4. **Governance Escalation:** Appeals breaching configurable SLA thresholds or raising policy-level disputes escalate via `AppealEscalation` to `MOD-17` institutional grievance bodies.

---

## 21. Detailed Workflows

Total Workflows: **20** (`WF-SWF-01` through `WF-SWF-20`).

| Workflow ID | Name | Primary Actors | Trigger | Key Steps | Alternate / Exception Paths | Final State & Audit |
|---|---|---|---|---|---|---|
| `WF-SWF-01` | Scheme Creation & Publication | `RL-S02`, `RL-S09` | New scheme planned | 1. Create draft & version `v1`. 2. Configure rules, docs, caps, authority ref. 3. Dry-run rules. 4. Publish & notify `MOD-13`. | Missing rules/authority blocks publish (`422`). | `PUBLISHED`; `SCHEME_PUBLISHED` |
| `WF-SWF-02` | Versioned Scheme Modification | `RL-S02` | Policy/date revision | 1. Create `version + 1` with `change_reason`. 2. Set `effective_from`. 3. Freeze prior version. | Prior applications stay bound to old version. | `ACTIVE (vN)`; `SCHEME_VERSION_CREATED` |
| `WF-SWF-03` | Student Application Draft & Submission | `RL-S01`, System | Student initiates | 1. Pull read-only `MOD-02`/`03`/`08` context. 2. Save draft (`ETag`). 3. Upload encrypted docs. 4. Submit (`Idempotency-Key`). | Duplicate (`409`); stale write (`412`); missing docs (`INCOMPLETE`). | `SUBMITTED`; `APPLICATION_SUBMITTED` |
| `WF-SWF-04` | Initial Validation & Anomaly Screening | System, `RL-S03` | Application submitted | 1. Validate mandatory fields/docs. 2. Run duplicate & doc-hash collision checks. 3. Route to eligibility engine. | Incomplete -> `CORRECTION_REQUIRED`; anomaly -> `ANOMALY_FLAGGED`. | `INITIAL_VALIDATED`; `INITIAL_VALIDATION_COMPLETED` |
| `WF-SWF-05` | Explainable Eligibility Evaluation | System, `RL-S05` | Validation passed | 1. Fetch `MOD-03`/`04`/`06` snapshots. 2. Evaluate bound rule tree. 3. Persist per-rule explanation. | Upstream missing -> `DATA_INCOMPLETE` (never auto-reject). | `ELIGIBILITY_EVALUATED`; `ELIGIBILITY_EVALUATED` |
| `WF-SWF-06` | Manual Eligibility Exception | `RL-S05`, `RL-S09` | Borderline/hardship case | 1. `RL-S05` logs exception request + evidence. 2. Independent `RL-S09` reviews & approves/rejects. | Self-approval blocked (`SoD-SWF-02`). | `EXCEPTION_APPROVED`; `ELIGIBILITY_EXCEPTION_RECORDED` |
| `WF-SWF-07` | Document Verification & Cure Cycle | `RL-S04`, `RL-S01` | Docs queued | 1. Issue watermarked 5-min token + SHA-256 check. 2. Record `VERIFIED`/`REJECTED`. 3. On reject, open correction window. | Checksum mismatch raises `MOD-19` `INTEGRITY_ALERT`. | `VERIFIED` / `CORRECTION_REQUIRED`; `DOCUMENT_VERIFIED` |
| `WF-SWF-08` | Application Correction & Re-Evaluation | `RL-S01`, System | Cure request open | 1. Student updates fields/re-uploads doc (`v+1`). 2. Resubmit. 3. Append `Evaluation (seq+1)`. | Cure deadline expired -> admin review/closure. | `RESUBMITTED`; `APPLICATION_SUBMITTED` |
| `WF-SWF-09` | Departmental Endorsement (`MOD-08`) | `RL-S07` | Scheme requires dept sign-off | 1. Route via `MOD-08` `org_unit_id`. 2. `RL-S07` reviews & endorses or queries. | Out-of-scope access denied (`403`). | `VERIFIED`; `APPLICATION_VERIFIED` |
| `WF-SWF-10` | Committee Evaluation & Recommendation | `RL-S08` | Application verified | 1. Assign COI-free reviewers. 2. Record rubric scores. 3. Check quorum & submit `ApplicationRecommendation`. | Cap exceeded -> `RECOMMEND_WAITLIST`. | `PENDING_APPROVAL`; `RECOMMENDATION_SUBMITTED` |
| `WF-SWF-11` | Authorized Approval / Rejection | `RL-S09` | Recommendation ready | 1. Verify MFA + `SoD-SWF-01`/`04`. 2. Record `ScholarshipApproval`. 3. On approve, generate `ScholarshipAward` (`mod09_award_ref`). | Unauthorized/admin attempt blocked (`403` + security alert). | `APPROVED` / `REJECTED`; `SCHOLARSHIP_APPROVED` |
| `WF-SWF-12` | Award Disbursement Dispatch to `MOD-05` | `RL-S02`, `RL-S10` | Award sanctioned | 1. Create `DisbursementReference` (`Idempotency-Key`). 2. Send signed payload to `MOD-05` `/scholarships/apply`. 3. Record `SUBMITTED_TO_FINANCE`. | `MOD-05` `5xx` -> idempotent retry queue. | `SUBMITTED_TO_FINANCE`; `DISBURSEMENT_REQUESTED` |
| `WF-SWF-13` | `MOD-05` Disbursement Sync & Reconciliation | `RL-S10`, `RL-S02` | `MOD-05` callback / batch | 1. Verify `MOD-05` signature. 2. Update status (`DISBURSED_CONFIRMED`/`FAILED`/`DELAYED`). 3. Run periodic `FinancialReconciliationReference`. | Unsigned callback rejected (`401`); variance opens investigation. | `DISBURSED_CONFIRMED`; `DISBURSEMENT_STATUS_SYNCED` |
| `WF-SWF-14` | Award Hold & Cancellation | `RL-S02`, `RL-S09` | Compliance/withdrawal event | 1. Place `ON_HOLD` pausing disbursements. 2. On confirmed breach, `RL-S09` (MFA) cancels award & emits `award.cancelled` to `MOD-05`. | Reinstatement returns award to `ACTIVE`. | `CANCELLED`; `AWARD_CANCELLED` |
| `WF-SWF-15` | Scholarship Renewal & Continuation | `RL-S01`, `RL-S05`, `RL-S09` | Next session opens | 1. Pre-screen `MOD-03`/`04`/`06` conditions. 2. Student submits `AwardRenewal`. 3. Review & `RL-S09` decision. | Pending results -> `CONDITIONAL_GRACE`; denied -> appeal rights. | `RENEWAL_APPROVED` / `DENIED`; `RENEWAL_DECIDED` |
| `WF-SWF-16` | Welfare Request & Restricted Case Creation | `RL-S01`, `RL-S06` | Student submits request | 1. Student submits encrypted `WelfareServiceRequest`. 2. `RL-S06` triages & opens `WelfareCase`. 3. Grant explicit `WelfareCaseAccessGrant`. | Non-case requests resolved via programme registration. | `CASE_OPEN`; `WELFARE_CASE_CREATED` |
| `WF-SWF-17` | Consent-Based Welfare Referral & Follow-Up | `RL-S06` | External/campus unit needed | 1. Record student consent. 2. Issue minimal `WelfareReferral`. 3. Log encrypted `WelfareFollowUp` & generic `MOD-13` reminder. | Without consent, referral blocked unless emergency exception logged. | `REFERRAL_ACTIVE`; `WELFARE_REFERRAL_CREATED` |
| `WF-SWF-18` | Welfare Case Closure & Access Revocation | `RL-S06` | Support concluded | 1. Verify referrals resolved. 2. Record closure outcome. 3. Revoke operational grants & start retention timer. | Reopening requires new authorized grant. | `CLOSED`; `WELFARE_CASE_CLOSED` |
| `WF-SWF-19` | Grievance / Appeal Submission & Adjudication | `RL-S01`, `RL-S08`, `RL-S09` | Student contests decision | 1. Submit `StudentAppeal` within policy window. 2. Assign COI-free reviewer (`SoD-SWF-02`). 3. `RL-S09` (MFA) records `AppealDecision`. | Upheld -> triggers re-eval/reinstatement; SLA breach -> `MOD-17` escalation. | `DECIDED`; `APPEAL_DECIDED` |
| `WF-SWF-20` | Privacy-Safe Reporting & `MOD-18` Sync | `RL-S02`, `RL-S11`, System | Scheduled / On-demand | 1. Enforce role & org scope. 2. Apply `k >= 5` suppression on welfare aggregates. 3. Log `REPORT_EXPORTED` & push KPIs to `MOD-18`. | Bulk `Tier 4` export blocked (`403`). | `EXPORTED`; `REPORT_EXPORTED` |

---

## 22. Data Model

### 22.1 Schema Strategy & Governance Principles

- **Logical Schema:** `welfare` inside PostgreSQL (with SQLite local Termux test parity via SQLAlchemy/Alembic abstractions; zero live university schemas invented).
- **Referential Integrity:** All internal relationships enforce foreign-key constraints; cross-module references (`student_identity_ref`, `academic_session_ref`, `org_unit_ref`, `mod05_scholarship_adj_id`) are stored as typed immutable UUID/string references validated via API contracts (preventing tight cross-schema DB coupling).
- **Effective-Date Modelling & Historical Preservation:** `ScholarshipSchemeVersion`, `EligibilityRuleGroup`, and `EligibilityRule` carry `effective_from` and `effective_to`. Historical applications, evaluations, approvals, and audit events are strictly append-only/non-destructive.
- **Data Minimization & Encryption:** `Tier 4` text columns (`declared_payload_enc`, `summary_enc`, `case_notes_enc`, `minimal_summary_enc`, `notes_enc`, `statement_enc`) are encrypted at the application layer using AES-256-GCM with `MOD-19` managed keys.
- **Recommended Indexes:**
  - `idx_app_student_session (student_identity_ref, academic_session_ref)`
  - `uq_app_active_student_scheme (student_identity_ref, scheme_id, academic_session_ref) WHERE status NOT IN ('WITHDRAWN', 'CANCELLED')`
  - `idx_app_status_org (status, org_unit_ref, submitted_at)`
  - `uq_award_mod09_ref (mod09_award_ref)`
  - `idx_disb_status_sync (status, last_synced_at)`
  - `idx_welfare_grant_active (case_id, grantee_user_id) WHERE revoked_at IS NULL`
  - `idx_audit_entity_time (entity_type, entity_id, occurred_at DESC)`
- **Archival Strategy:** Closed schemes and completed awards move to read-only partitioned archival tables after configurable statutory retention periods; `Tier 4` blobs undergo `MOD-19` cryptographic erasure upon retention expiry unless under `LEGAL_HOLD`.

---

## 23. Entity Definitions

Total Conceptual Entities: **34** (`welfare` schema).

| # | Entity | Purpose | Primary Key | Key Attributes | Foreign Keys | Constraints | Relationships | Lifecycle | Sensitivity |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`ScholarshipCategory`** | Configurable taxonomy of scholarship types (e.g., Merit, Need-Based, Govt, Disability, Emergency). | `category_id` (UUID) | `category_code`, `name`, `description`, `is_active`, `created_at` | None | `UNIQUE(category_code)` | 1:N `ScholarshipScheme` | Active -> Retired | Tier 1 Public |
| 2 | **`ScholarshipScheme`** | Master identity of a scholarship or financial assistance scheme. | `scheme_id` (UUID) | `scheme_code`, `category_id`, `sponsoring_authority`, `funding_source_ref`, `is_external_portal`, `current_version_id`, `status`, `created_by` | `category_id` -> `ScholarshipCategory` | `UNIQUE(scheme_code)`; valid status enum | 1:N `ScholarshipSchemeVersion`, `StudentApplication`, `SchemeAllocationBudget` | Draft -> Published -> Closed -> Archived | Tier 1 Public |
| 3 | **`ScholarshipSchemeVersion`** | Immutable versioned snapshot of scheme terms, dates, calculation rules, and governance sign-off. | `scheme_version_id` (UUID) | `scheme_id`, `version_number`, `academic_session_ref`, `open_at`, `close_at`, `award_calc_rule_json`, `max_award_amount NUMERIC(14,2)`, `is_refundable`, `is_renewable`, `max_duration_terms`, `stacking_policy`, `approval_authority_ref`, `source_evidence_ref`, `effective_from`, `effective_to` | `scheme_id` -> `ScholarshipScheme` | `UNIQUE(scheme_id, version_number)`; `close_at > open_at`; `max_award_amount >= 0` | 1:N `EligibilityRuleGroup`, `StudentApplication` | Draft -> Active -> Superseded | Tier 1 Public |
| 4 | **`SchemeAllocationBudget`** | Nominal slot and budget allocation reference for scheme capacity control (non-ledger). | `allocation_id` (UUID) | `scheme_id`, `academic_session_ref`, `allocated_amount_ref NUMERIC(14,2)`, `reserved_amount_ref NUMERIC(14,2)`, `max_slots`, `reserved_slots`, `mod05_budget_ref` | `scheme_id` -> `ScholarshipScheme` | `reserved_amount_ref <= allocated_amount_ref`; `NUMERIC(14,2)` >= 0 | N:1 `ScholarshipScheme` | Open -> Exhausted -> Closed | Tier 2 Internal |
| 5 | **`ExternalSchemeSyncReference`** | Reference metadata linking institutional tracking to external government scholarship portals (e.g., Digital Gujarat, NSP, MYSY). | `ext_sync_id` (UUID) | `scheme_id`, `portal_name`, `portal_url`, `external_scheme_code`, `sync_mode`, `last_verified_at` | `scheme_id` -> `ScholarshipScheme` | `UNIQUE(portal_name, external_scheme_code)` | N:1 `ScholarshipScheme` | Active -> Inactive | Tier 2 Internal |
| 6 | **`EligibilityRuleGroup`** | Logical grouping node (`ALL_OF` / `ANY_OF`) forming a versioned eligibility rule tree. | `rule_group_id` (UUID) | `scheme_version_id`, `parent_group_id`, `combinator_type`, `display_order`, `effective_from`, `effective_to` | `scheme_version_id` -> `ScholarshipSchemeVersion`; `parent_group_id` -> `EligibilityRuleGroup` | Acyclic tree; max depth <= 5; valid combinator enum | 1:N `EligibilityRule` | Draft -> Active -> Frozen | Tier 2 Internal |
| 7 | **`EligibilityRule`** | Atomic configurable condition evaluated against canonical student/academic/declared attributes. | `rule_id` (UUID) | `rule_group_id`, `attribute_key`, `source_module`, `operator`, `threshold_value_json`, `is_mandatory`, `failure_message_template`, `effective_from`, `effective_to` | `rule_group_id` -> `EligibilityRuleGroup` | Valid typed operator; whitelist of non-discriminatory `attribute_key` values | N:1 `EligibilityRuleGroup` | Draft -> Active -> Frozen | Tier 2 Internal |
| 8 | **`EligibilityEvaluation`** | Immutable explainable evaluation run recording per-rule outcomes for an application. | `evaluation_id` (UUID) | `application_id`, `scheme_version_id`, `evaluation_seq`, `overall_outcome`, `rule_results_json`, `upstream_snapshot_hash`, `evaluated_by`, `evaluated_at` | `application_id` -> `StudentApplication`; `scheme_version_id` -> `ScholarshipSchemeVersion` | `UNIQUE(application_id, evaluation_seq)` | N:1 `StudentApplication`; 1:N `EligibilityException` | Immutable Snapshot | Tier 3 Confidential |
| 9 | **`EligibilityException`** | Documented, dual-authorized exception overriding an automated eligibility screening flag. | `exception_id` (UUID) | `evaluation_id`, `rule_id`, `requested_by`, `approved_by`, `reason_code`, `rationale`, `evidence_doc_ref_id`, `status`, `decided_at` | `evaluation_id` -> `EligibilityEvaluation`; `rule_id` -> `EligibilityRule` | `requested_by <> approved_by` (`SoD-SWF-02`) | N:1 `EligibilityEvaluation` | Requested -> Approved / Rejected | Tier 3 Confidential |
| 10 | **`StudentApplication`** | Master record of a student's application for a specific scholarship scheme and academic session. | `application_id` (UUID) | `application_no`, `student_identity_ref`, `scheme_id`, `scheme_version_id`, `academic_session_ref`, `org_unit_ref`, `declared_income_band`, `declared_payload_enc`, `status`, `anomaly_flags_json`, `version`, `submitted_at`, `created_at`, `updated_at` | `scheme_id` -> `ScholarshipScheme`; `scheme_version_id` -> `ScholarshipSchemeVersion` | `UNIQUE(application_no)`; partial `UNIQUE(student_identity_ref, scheme_id, academic_session_ref)` where `status NOT IN ('WITHDRAWN','CANCELLED')`; optimistic `version` | 1:N `ApplicationStatusHistory`, `ApplicationDocumentReference`, `EligibilityEvaluation`, `ApplicationReview` | Draft -> Submitted -> Verified -> Approved / Rejected -> Closed | Tier 3 Confidential (enc payload Tier 4) |
| 11 | **`ApplicationStatusHistory`** | Append-only ledger of every status transition on a student application. | `history_id` (UUID) | `application_id`, `from_status`, `to_status`, `changed_by`, `actor_role`, `reason_code`, `remarks`, `changed_at` | `application_id` -> `StudentApplication` | Append-only; valid state transition matrix | N:1 `StudentApplication` | Immutable Append-Only | Tier 3 Confidential |
| 12 | **`ApplicationCorrectionRequest`** | Structured request sent to an applicant to cure deficient fields or rejected documents. | `correction_id` (UUID) | `application_id`, `requested_by`, `deficient_fields_json`, `instructions`, `due_at`, `status`, `responded_at` | `application_id` -> `StudentApplication` | `due_at > created_at` | N:1 `StudentApplication` | Open -> Responded / Expired | Tier 3 Confidential |
| 13 | **`DocumentTypeCatalog`** | Standardized catalogue of required supporting document types and security constraints. | `doc_type_id` (UUID) | `doc_type_code`, `name`, `allowed_mime_types`, `max_size_bytes`, `validity_months`, `is_reusable`, `sensitivity_tier` | None | `UNIQUE(doc_type_code)`; `max_size_bytes > 0` | 1:N `ApplicationDocumentReference` | Active -> Retired | Tier 1 Public |
| 14 | **`ApplicationDocumentReference`** | Opaque metadata reference to an encrypted document blob stored in `MOD-01`/`MOD-19` object storage. | `document_ref_id` (UUID) | `application_id`, `doc_type_id`, `doc_version`, `supersedes_document_id`, `reused_from_document_id`, `storage_object_key`, `sha256_checksum`, `mime_type`, `byte_size`, `sensitivity_tier`, `valid_until`, `verification_status`, `uploaded_at` | `application_id` -> `StudentApplication`; `doc_type_id` -> `DocumentTypeCatalog` | `UNIQUE(application_id, doc_type_id, doc_version)`; valid 64-char hex `sha256_checksum` | 1:N `DocumentVerification` | Pending -> Verified / Rejected -> Superseded | Tier 4 Restricted (for income/disability/hardship docs) |
| 15 | **`DocumentVerification`** | Immutable record of an officer's verification check on a specific document version. | `doc_verification_id` (UUID) | `document_ref_id`, `verified_by`, `outcome`, `reason_code`, `remarks`, `checksum_verified`, `verified_at` | `document_ref_id` -> `ApplicationDocumentReference` | `checksum_verified = true` required for `VERIFIED` outcome | N:1 `ApplicationDocumentReference` | Immutable Record | Tier 3 Confidential |
| 16 | **`ApplicationReview`** | Verification, departmental endorsement, or committee evaluation record linked to an application. | `review_id` (UUID) | `application_id`, `review_stage`, `reviewer_id`, `reviewer_role`, `org_unit_ref`, `rubric_score`, `outcome`, `internal_notes_enc`, `reviewed_at` | `application_id` -> `StudentApplication` | Valid `review_stage` enum (`VERIFICATION`, `DEPT_ENDORSEMENT`, `ACADEMIC`, `COMMITTEE`) | N:1 `StudentApplication` | Assigned -> Completed | Tier 3 Confidential |
| 17 | **`ApplicationRecommendation`** | Formal consolidated committee recommendation submitted to the approving authority. | `recommendation_id` (UUID) | `application_id`, `committee_ref`, `recommended_outcome`, `proposed_amount NUMERIC(14,2)`, `quorum_met`, `rationale`, `recommended_by`, `recommended_at` | `application_id` -> `StudentApplication` | `proposed_amount >= 0`; `quorum_met = true` for committee schemes | N:1 `StudentApplication`; 1:N `ScholarshipApproval` | Submitted -> Acted Upon | Tier 3 Confidential |
| 18 | **`ScholarshipApproval`** | Immutable record of an authorized approving authority's tier decision. | `approval_id` (UUID) | `application_id`, `recommendation_id`, `approval_tier`, `approver_id`, `authority_delegation_ref`, `decision`, `reason_code`, `remarks`, `mfa_verified`, `decided_at` | `application_id` -> `StudentApplication`; `recommendation_id` -> `ApplicationRecommendation` | `mfa_verified = true`; `approver_id` != verifier (`SoD-SWF-01`); `RL-S12` blocked (`SoD-SWF-04`) | N:1 `StudentApplication`; 1:1 `ScholarshipAward` (when approved) | Immutable Record | Tier 3 Confidential |
| 19 | **`ScholarshipAward`** | Canonical sanctioned scholarship award carrying globally unique `mod09_award_ref`. | `award_id` (UUID) | `mod09_award_ref`, `application_id`, `approval_id`, `student_identity_ref`, `scheme_id`, `approved_amount NUMERIC(14,2)`, `is_refundable`, `funding_source_ref`, `award_start_date`, `award_end_date`, `installment_plan_json`, `status`, `created_at` | `application_id` -> `StudentApplication`; `approval_id` -> `ScholarshipApproval` | `UNIQUE(mod09_award_ref)`; `UNIQUE(application_id)`; `approved_amount > 0` | 1:N `AwardCondition`, `AwardRenewal`, `DisbursementReference` | Active_Pending -> Active -> On_Hold / Completed / Cancelled | Tier 3 Confidential |
| 20 | **`AwardCondition`** | Continuation or compliance condition attached to an active scholarship award. | `condition_id` (UUID) | `award_id`, `condition_type`, `source_module`, `threshold_spec_json`, `evaluation_frequency`, `status` | `award_id` -> `ScholarshipAward` | Valid `source_module` (`MOD-03`, `MOD-04`, `MOD-06`) | N:1 `ScholarshipAward` | Active -> Satisfied / Breached / Waived | Tier 3 Confidential |
| 21 | **`AwardRenewal`** | Continuation application and decision record for a subsequent academic session of a multi-year award. | `renewal_id` (UUID) | `award_id`, `renewal_academic_session_ref`, `term_sequence_no`, `condition_eval_json`, `status`, `reviewed_by`, `approved_by`, `grace_until`, `decided_at` | `award_id` -> `ScholarshipAward` | `UNIQUE(award_id, renewal_academic_session_ref)`; `reviewed_by <> approved_by` | N:1 `ScholarshipAward` | Draft -> Submitted -> Under_Review -> Approved / Denied / Conditional_Grace | Tier 3 Confidential |
| 22 | **`DisbursementReference`** | Tracking reference for an award installment synchronized with `MOD-05` (non-ledger). | `disbursement_ref_id` (UUID) | `award_id`, `renewal_id`, `installment_no`, `requested_amount NUMERIC(14,2)`, `idempotency_key`, `mod05_scholarship_adj_id`, `mod05_transaction_ref`, `status`, `failure_reason_code`, `last_synced_at` | `award_id` -> `ScholarshipAward`; `renewal_id` -> `AwardRenewal` (nullable) | `UNIQUE(idempotency_key)`; `UNIQUE(award_id, installment_no)`; `requested_amount > 0` | N:1 `ScholarshipAward`; N:M `FinancialReconciliationReference` | Requested -> Submitted_To_Finance -> Applied / Disbursed_Confirmed / Delayed / Failed / Reversed | Tier 3 Confidential |
| 23 | **`FinancialReconciliationReference`** | Periodic cross-module reconciliation record comparing `MOD-09` awards against `MOD-05` authoritative totals. | `reconciliation_id` (UUID) | `reconciliation_period`, `scheme_id`, `mod09_total_amount NUMERIC(14,2)`, `mod05_total_amount NUMERIC(14,2)`, `matched_count`, `variance_count`, `variance_details_json`, `status`, `reconciled_at` | `scheme_id` -> `ScholarshipScheme` (nullable for global run) | Exact `NUMERIC(14,2)` comparison; read-only snapshot of `MOD-05` totals | N:1 `ScholarshipScheme` | Open_Variance -> Reconciled | Tier 2 Internal |
| 24 | **`WelfareProgramme`** | Catalogue entry for non-clinical student welfare initiatives, support drives, and emergency aid programmes. | `welfare_programme_id` (UUID) | `programme_code`, `title`, `category`, `description`, `default_confidentiality`, `capacity_limit`, `open_at`, `close_at`, `status` | None | `UNIQUE(programme_code)`; `category <> 'CLINICAL_MEDICAL'` | 1:N `WelfareServiceRequest` | Draft -> Published -> Closed | Tier 1 Public |
| 25 | **`WelfareServiceRequest`** | Student-initiated request for welfare assistance, emergency aid, or programme participation. | `request_id` (UUID) | `request_no`, `student_identity_ref`, `welfare_programme_id`, `request_type`, `urgency_level`, `summary_enc`, `confidentiality_tier`, `status`, `submitted_at` | `welfare_programme_id` -> `WelfareProgramme` (nullable) | `UNIQUE(request_no)`; encrypted `summary_enc` (AES-256-GCM) | N:1 `WelfareProgramme`; 1:1 `WelfareCase` (optional) | Open -> Triaged -> Converted_To_Case / Resolved / Closed | Tier 4 Restricted |
| 26 | **`WelfareCase`** | Restricted case-management record for confidential student welfare support (strictly non-clinical). | `case_id` (UUID) | `case_no`, `request_id`, `student_identity_ref`, `assigned_officer_id`, `case_category`, `confidentiality_tier`, `case_notes_enc`, `status`, `closure_outcome_code`, `opened_at`, `closed_at` | `request_id` -> `WelfareServiceRequest` | `UNIQUE(case_no)`; `confidentiality_tier = 'TIER_4_RESTRICTED'` | 1:N `WelfareCaseAccessGrant`, `WelfareReferral`, `WelfareFollowUp` | Open -> In_Progress -> Referral_Active -> Closed | Tier 4 Restricted |
| 27 | **`WelfareCaseAccessGrant`** | Explicit need-to-know access control entry authorizing a specific welfare officer/supervisor to access a `WelfareCase`. | `grant_id` (UUID) | `case_id`, `grantee_user_id`, `access_level`, `granted_by`, `reason`, `expires_at`, `revoked_at` | `case_id` -> `WelfareCase` | `UNIQUE(case_id, grantee_user_id)` where `revoked_at IS NULL` | N:1 `WelfareCase` | Active -> Expired / Revoked | Tier 4 Restricted |
| 28 | **`WelfareReferral`** | Authorized referral of a student from a welfare case to an internal or external support office with minimal metadata. | `referral_id` (UUID) | `case_id`, `target_unit_ref`, `referral_category`, `student_consent_recorded`, `minimal_summary_enc`, `status`, `referred_by`, `referred_at` | `case_id` -> `WelfareCase` | `student_consent_recorded = true` unless emergency safety flag logged | N:1 `WelfareCase` | Issued -> Accepted -> Completed / Declined | Tier 4 Restricted |
| 29 | **`WelfareFollowUp`** | Timestamped outreach and progress follow-up log attached to an active `WelfareCase`. | `followup_id` (UUID) | `case_id`, `logged_by`, `followup_type`, `notes_enc`, `next_checkin_at`, `created_at` | `case_id` -> `WelfareCase` | Append-only; encrypted `notes_enc` | N:1 `WelfareCase` | Immutable Entry | Tier 4 Restricted |
| 30 | **`StudentAppeal`** | Formal student grievance or appeal contesting a scholarship or welfare decision. | `appeal_id` (UUID) | `appeal_no`, `student_identity_ref`, `target_entity_type`, `target_entity_id`, `appeal_category`, `statement_enc`, `supporting_doc_ref_id`, `status`, `submitted_at` | `supporting_doc_ref_id` -> `ApplicationDocumentReference` (nullable) | `UNIQUE(appeal_no)`; partial unique guard on active appeal per `(target_entity_type, target_entity_id)` | 1:N `AppealReview`, `AppealDecision`, `AppealEscalation` | Submitted -> Under_Review -> Escalated -> Decided -> Closed | Tier 4 Restricted |
| 31 | **`AppealReview`** | Independent review assessment of a student appeal enforcing conflict-of-interest separation. | `appeal_review_id` (UUID) | `appeal_id`, `reviewer_id`, `coi_verified`, `findings_enc`, `recommended_action`, `reviewed_at` | `appeal_id` -> `StudentAppeal` | `coi_verified = true`; `reviewer_id` != original decision-maker (`SoD-SWF-02`) | N:1 `StudentAppeal` | Assigned -> Completed | Tier 4 Restricted |
| 32 | **`AppealDecision`** | Final appellate ruling recording outcome, rationale, and downstream trigger reference. | `appeal_decision_id` (UUID) | `appeal_id`, `appeal_review_id`, `decided_by`, `decision_outcome`, `rationale_enc`, `mfa_verified`, `downstream_action_ref`, `decided_at` | `appeal_id` -> `StudentAppeal`; `appeal_review_id` -> `AppealReview` | `mfa_verified = true`; immutable once recorded | N:1 `StudentAppeal` | Immutable Record | Tier 4 Restricted |
| 33 | **`AppealEscalation`** | Escalation record routing unresolved or policy-level appeals to `MOD-17` institutional governance. | `escalation_id` (UUID) | `appeal_id`, `escalated_by`, `governance_body_ref`, `escalation_reason`, `sla_breached`, `escalated_at`, `resolved_at` | `appeal_id` -> `StudentAppeal` | Valid `governance_body_ref` (`MOD-17`) | N:1 `StudentAppeal` | Open -> Resolved | Tier 4 Restricted |
| 34 | **`ScholarshipAuditEvent`** | Append-only, hash-chained audit trail capturing all security, workflow, and privacy-sensitive operations across `MOD-09`. | `audit_event_id` (UUID) | `event_seq`, `event_type`, `entity_type`, `entity_id`, `actor_id`, `actor_role`, `correlation_id`, `before_hash`, `after_hash`, `metadata_json`, `prev_event_hash`, `event_hash`, `occurred_at` | None (cross-entity logical reference) | Append-only (`REVOKE UPDATE, DELETE`); SHA-256 chain continuity; zero raw Tier-4 plaintext in `metadata_json` | Logical link to all `MOD-09` entities | Immutable Append-Only | Tier 3 Confidential (Tamper-Evident) |

---

## 24. ER Diagram

```mermaid
erDiagram
    ScholarshipCategory ||--o{ ScholarshipScheme : classifies
    ScholarshipScheme ||--o{ ScholarshipSchemeVersion : versions
    ScholarshipScheme ||--o{ SchemeAllocationBudget : tracks_budget
    ScholarshipScheme ||--o{ ExternalSchemeSyncReference : links_portal
    ScholarshipSchemeVersion ||--o{ EligibilityRuleGroup : defines
    EligibilityRuleGroup ||--o{ EligibilityRule : contains
    ScholarshipSchemeVersion ||--o{ StudentApplication : binds
    StudentApplication ||--o{ ApplicationStatusHistory : logs
    StudentApplication ||--o{ ApplicationCorrectionRequest : cures
    StudentApplication ||--o{ ApplicationDocumentReference : attaches
    DocumentTypeCatalog ||--o{ ApplicationDocumentReference : types
    ApplicationDocumentReference ||--o{ DocumentVerification : verifies
    StudentApplication ||--o{ EligibilityEvaluation : evaluates
    EligibilityEvaluation ||--o{ EligibilityException : overrides
    StudentApplication ||--o{ ApplicationReview : scrutinizes
    StudentApplication ||--o{ ApplicationRecommendation : recommends
    ApplicationRecommendation ||--o{ ScholarshipApproval : decides
    ScholarshipApproval ||--o| ScholarshipAward : sanctions
    ScholarshipAward ||--o{ AwardCondition : enforces
    ScholarshipAward ||--o{ AwardRenewal : continues
    ScholarshipAward ||--o{ DisbursementReference : tracks_payout
    ScholarshipScheme ||--o{ FinancialReconciliationReference : reconciles
    WelfareProgramme ||--o{ WelfareServiceRequest : receives
    WelfareServiceRequest ||--o| WelfareCase : escalates_to
    WelfareCase ||--o{ WelfareCaseAccessGrant : authorizes
    WelfareCase ||--o{ WelfareReferral : refers
    WelfareCase ||--o{ WelfareFollowUp : logs_followup
    StudentApplication ||--o{ StudentAppeal : contested_by
    StudentAppeal ||--o{ AppealReview : reviewed_by
    AppealReview ||--o{ AppealDecision : resolved_by
    StudentAppeal ||--o{ AppealEscalation : escalates
```

---

## 25. API Specifications

Total Conceptual REST API Endpoints: **40** (`/api/v1/scholarships/*` and `/api/v1/welfare/*`).

### 25.1 Cross-Cutting API Conventions

- **Versioning:** Explicit URI prefix `/api/v1/`.
- **Envelope & Pagination:** Standard `data` + `meta` (`page`, `page_size` default `25` / max `100`, `total_items`, `correlation_id`).
- **Idempotency & Concurrency:** `Idempotency-Key` mandatory on all creation/submission/approval/disbursement `POST` endpoints; `ETag` + `If-Match` optimistic locking on mutable draft endpoints (`412 Precondition Failed`).
- **Error Format:** RFC 9457 Problem Details (`type`, `title`, `status`, `detail`, `instance`, `correlation_id`); zero stack traces, SQL errors, or internal paths.
- **Document Security:** Zero public document URLs; confidential files served strictly through short-lived (`300s`), watermarked, integrity-verified signed access tokens (`Cache-Control: no-store`).

### 25.2 Endpoint Catalogue

| # | Method | Endpoint | Purpose | Required Permission | Request Structure | Response Structure | Validation | Error Handling | Audit Behavior |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `GET` | `/api/v1/scholarships/schemes` | List published/authorized scholarship schemes with pagination and filters. | `scheme:read` (`RL-S01`–`RL-S11`) | Query: `category`, `session`, `status`, `page`, `page_size`. | `200` paginated scheme summaries. | Students see only `PUBLISHED`/`WINDOW_OPEN` schemes. | `400`, `401`, `403` | `Read logged on admin filter` |
| 2 | `POST` | `/api/v1/scholarships/schemes` | Create a new scholarship scheme draft and initial version `v1`. | `scheme:write` (`RL-S02`) | Header: `Idempotency-Key`. Body: `scheme_code`, `category_id`, `sponsoring_authority`, `terms`, `open_at`, `close_at`, `max_award_amount`. | `201` created `scheme_id` & `scheme_version_id`. | Unique `scheme_code`; `close_at > open_at`; `NUMERIC(14,2)` >= 0. | `400`, `403`, `409`, `422` | ``SCHEME_CREATED`` |
| 3 | `GET` | `/api/v1/scholarships/schemes/{scheme_id}` | Retrieve full details and active version of a scholarship scheme. | `scheme:read` | Path: `scheme_id`; optional `version`. | `200` scheme + version metadata + checklist. | Draft schemes hidden from `RL-S01` (`404`/`403`). | `403`, `404` | `Standard access log` |
| 4 | `POST` | `/api/v1/scholarships/schemes/{scheme_id}/versions` | Create a new immutable scheme version for policy/term modifications. | `scheme:write` (`RL-S02`) | Header: `Idempotency-Key`. Body: updated terms + mandatory `change_reason`. | `201` new `scheme_version_id`. | Preserves prior version; validates dates and caps. | `403`, `409`, `422` | ``SCHEME_VERSION_CREATED`` |
| 5 | `POST` | `/api/v1/scholarships/schemes/{scheme_id}/publish` | Publish a configured scheme after governance and rule-validation checks. | `scheme:publish` (`RL-S02`, `RL-S09`) | Body: `approval_authority_ref`, `source_evidence_ref`. | `200` status `PUBLISHED`/`WINDOW_OPEN`. | Requires >= 1 valid rule group & authority ref. | `403`, `409`, `422` | ``SCHEME_PUBLISHED`` |
| 6 | `POST` | `/api/v1/scholarships/schemes/{scheme_id}/close` | Close or archive a scholarship scheme. | `scheme:publish` (`RL-S02`, `RL-S09`) | Body: `target_status` (`CLOSED`/`ARCHIVED`), `reason`. | `200` updated status. | Blocks `ARCHIVED` if open reviews/appeals exist (`409`). | `403`, `409`, `422` | ``SCHEME_CLOSED`` |
| 7 | `GET` | `/api/v1/scholarships/schemes/{scheme_id}/rules` | Retrieve versioned eligibility rule groups and atomic rules. | `rule:read` (`RL-S02`, `RL-S05`, `RL-S08`, `RL-S11`) | Query: `scheme_version_id`. | `200` hierarchical rule tree. | Valid UUID check. | `403`, `404` | `Standard access log` |
| 8 | `PUT` | `/api/v1/scholarships/schemes/{scheme_id}/versions/{version_id}/rules` | Configure or replace eligibility rule tree on an unpublished draft version. | `rule:write` (`RL-S02`) | Body: `rule_groups[]`, `rules[]` with typed operators. | `200` validated rule tree. | Rejects mutation on published version (`409`); blocks discriminatory keys (`422`). | `403`, `409`, `422` | ``ELIGIBILITY_RULES_UPDATED`` |
| 9 | `POST` | `/api/v1/scholarships/schemes/{scheme_id}/versions/{version_id}/rules/dry-run` | Run deterministic eligibility rule simulation against synthetic test payload. | `rule:write` (`RL-S02`) | Body: synthetic attribute profile. | `200` rule-by-rule evaluation trace. | Rejects real student IDs; read-only dry run. | `400`, `403`, `422` | ``RULE_DRY_RUN_EXECUTED`` |
| 10 | `POST` | `/api/v1/scholarships/applications` | Initiate a draft student scholarship application. | `application:create` (`RL-S01`) | Header: `Idempotency-Key`. Body: `scheme_id`, `academic_session_ref`. | `201` `application_id`, `application_no`, `ETag`. | Window open; active `MOD-03` enrolment; duplicate guard (`409`). | `403`, `409`, `422` | ``APPLICATION_INITIATED`` |
| 11 | `GET` | `/api/v1/scholarships/applications` | List scholarship applications scoped by student ownership or staff org/scheme role. | `application:read` (`RL-S01`–`RL-S09`, `RL-S11`) | Query: `scheme_id`, `status`, `org_unit_ref`, `page`, `page_size`. | `200` paginated application list. | ABAC enforces student=self, `RL-S07`=assigned dept. | `401`, `403` | `Admin queries logged` |
| 12 | `GET` | `/api/v1/scholarships/applications/{application_id}` | Get full application details, status timeline, and latest eligibility summary. | `application:read` | Path: `application_id`. | `200` application detail + `ETag`. | Masks internal notes from `RL-S01`. | `403`, `404` | `Audit on cross-user view` |
| 13 | `PATCH` | `/api/v1/scholarships/applications/{application_id}` | Save draft or correction updates to an application. | `application:update_own` (`RL-S01`) | Header: `If-Match` (`ETag`). Body: updated declared fields. | `200` updated draft + new `ETag`. | Only in `DRAFT`/`CORRECTION_REQUIRED`; optimistic lock (`412`). | `403`, `409`, `412`, `422` | ``APPLICATION_DRAFT_SAVED`` |
| 14 | `POST` | `/api/v1/scholarships/applications/{application_id}/submit` | Submit completed application (or resubmission after correction) for screening. | `application:submit` (`RL-S01`) | Header: `Idempotency-Key`, `If-Match`. Body: `consent_acknowledged: true`. | `200` status `SUBMITTED` / `RESUBMITTED`. | Mandatory declarations & docs present; window open. | `403`, `409`, `412`, `422` | ``APPLICATION_SUBMITTED`` |
| 15 | `POST` | `/api/v1/scholarships/applications/{application_id}/withdraw` | Voluntarily withdraw an un-disbursed application. | `application:withdraw` (`RL-S01`) | Body: `withdrawal_reason`. | `200` status `WITHDRAWN`. | Blocked once awarded & sent to `MOD-05` (`409`). | `403`, `409` | ``APPLICATION_WITHDRAWN`` |
| 16 | `POST` | `/api/v1/scholarships/applications/{application_id}/documents` | Register an encrypted supporting document reference (upload via signed storage channel). | `document:upload` (`RL-S01`) | Header: `Idempotency-Key`. Body: `doc_type_id`, `storage_object_key`, `sha256_checksum`, `mime_type`, `byte_size`. | `201` `document_ref_id`, `doc_version`. | MIME whitelist; size cap; valid SHA-256; malware-clean token. | `403`, `413`, `415`, `422` | ``DOCUMENT_UPLOADED`` |
| 17 | `GET` | `/api/v1/scholarships/applications/{application_id}/documents/{doc_ref_id}/access-token` | Issue short-lived, watermarked authorized viewing reference for a confidential document. | `document:view` (`RL-S01` own, `RL-S04`, `RL-S08`, `RL-S11`) | Path: `application_id`, `doc_ref_id`. | `200` short-lived signed URL (`ttl_seconds: 300`), `sha256_checksum`. | Never public; verifies SHA-256 integrity before issuing. | `403`, `404`, `500` (integrity alert) | ``DOCUMENT_ACCESSED`` |
| 18 | `POST` | `/api/v1/scholarships/applications/{application_id}/documents/{doc_ref_id}/verify` | Record document verification outcome (`VERIFIED`, `REJECTED`, `CLARIFICATION_NEEDED`). | `document:verify` (`RL-S04`) | Body: `outcome`, `reason_code`, `remarks`. | `200` `doc_verification_id`. | Rejection requires reason code; `SoD-SWF-03` enforced. | `403`, `409`, `422` | ``DOCUMENT_VERIFIED` / `DOCUMENT_REJECTED`` |
| 19 | `POST` | `/api/v1/scholarships/applications/{application_id}/evaluate` | Execute or re-run explainable eligibility evaluation against bound scheme version. | `eligibility:evaluate` (`RL-S03`, `RL-S05`, System) | Header: `Idempotency-Key`. Body: `trigger_reason`. | `200` `evaluation_id`, `overall_outcome`, `rule_results[]`. | Never auto-rejects on missing upstream data (`DATA_INCOMPLETE`). | `403`, `409`, `503` (upstream degrade) | ``ELIGIBILITY_EVALUATED`` |
| 20 | `POST` | `/api/v1/scholarships/applications/{application_id}/eligibility-exceptions` | Request or approve a documented manual eligibility exception. | `eligibility:exception` (`RL-S05`, `RL-S08`, `RL-S09`) | Body: `evaluation_id`, `rule_id`, `reason_code`, `rationale`, `evidence_doc_ref_id`. | `201` `exception_id`. | Dual-authorization enforced (`SoD-SWF-02`). | `403`, `409`, `422` | ``ELIGIBILITY_EXCEPTION_RECORDED`` |
| 21 | `POST` | `/api/v1/scholarships/applications/{application_id}/corrections` | Issue a structured correction request to the student with cure deadline. | `verification:request_correction` (`RL-S03`, `RL-S04`) | Body: `deficient_fields[]`, `instructions`, `due_at`. | `201` `correction_id`; status `CORRECTION_REQUIRED`. | `due_at` > now; application under verification. | `403`, `409`, `422` | ``CORRECTION_REQUESTED`` |
| 22 | `POST` | `/api/v1/scholarships/applications/{application_id}/verify` | Submit application verification or departmental endorsement outcome. | `verification:complete` (`RL-S03`, `RL-S07`) | Body: `review_stage`, `outcome`, `remarks`. | `200` `review_id`, updated status. | All mandatory docs verified before `VERIFIED`; `MOD-08` scope check for `RL-S07`. | `403`, `409`, `422` | ``APPLICATION_VERIFIED`` |
| 23 | `POST` | `/api/v1/scholarships/applications/{application_id}/reviews` | Submit committee or academic evaluation assessment and rubric score. | `review:submit` (`RL-S05`, `RL-S08`) | Body: `rubric_score`, `outcome`, `internal_notes`. | `201` `review_id`. | Reviewer assigned; COI check passed. | `403`, `409`, `422` | ``APPLICATION_REVIEWED`` |
| 24 | `POST` | `/api/v1/scholarships/applications/{application_id}/recommendations` | Submit consolidated committee recommendation to approving authority. | `recommendation:submit` (`RL-S08`) | Body: `recommended_outcome`, `proposed_amount`, `rationale`, `quorum_met`. | `201` `recommendation_id`; status `PENDING_APPROVAL`. | Amount <= scheme cap; quorum verified. | `403`, `409`, `422` | ``RECOMMENDATION_SUBMITTED`` |
| 25 | `POST` | `/api/v1/scholarships/applications/{application_id}/approvals` | Record authorized final approval or rejection decision (`RL-S09`). | `approval:decide` (`RL-S09`) | Header: `Idempotency-Key`, `X-MFA-Assertion`. Body: `decision`, `reason_code`, `remarks`. | `201` `approval_id` (+ `award_id` if approved). | MFA mandatory; `SoD-SWF-01` & `SoD-SWF-04` (`RL-S12` denied `403`). | `401`, `403`, `409`, `422` | ``SCHOLARSHIP_APPROVED` / `SCHOLARSHIP_REJECTED`` |
| 26 | `GET` | `/api/v1/scholarships/awards` | List scholarship awards filtered by student, scheme, session, or status. | `award:read` (`RL-S01` own, `RL-S02`, `RL-S09`, `RL-S11`) | Query: `scheme_id`, `status`, `session`, `page`, `page_size`. | `200` paginated awards with `mod09_award_ref`. | ABAC owner/scope enforcement. | `401`, `403` | `Admin queries logged` |
| 27 | `GET` | `/api/v1/scholarships/awards/{award_id}` | Retrieve full award details, continuation conditions, and disbursement reference summary. | `award:read` | Path: `award_id`. | `200` award detail + `conditions[]` + `disbursements[]`. | Owner or authorized staff only. | `403`, `404` | `Standard access log` |
| 28 | `POST` | `/api/v1/scholarships/awards/{award_id}/status` | Suspend (`ON_HOLD`), reinstate (`ACTIVE`), cancel (`CANCELLED`), or complete (`COMPLETED`) an award. | `award:manage` (`RL-S09` for cancel; `RL-S02` for hold/complete) | Header: `X-MFA-Assertion` (for cancel). Body: `target_status`, `reason_code`, `remarks`. | `200` updated award status. | Valid state transition; cancellation emits `MOD-05` event. | `403`, `409`, `422` | ``AWARD_STATUS_CHANGED`` |
| 29 | `POST` | `/api/v1/scholarships/awards/{award_id}/renewals` | Initiate and submit a scholarship renewal application for the next academic session. | `renewal:create` (`RL-S01`) | Header: `Idempotency-Key`. Body: `renewal_academic_session_ref`, `declarations`, `reused_doc_ids[]`. | `201` `renewal_id`. | Parent award `ACTIVE` & renewable; within `max_duration_terms`; no duplicate. | `403`, `409`, `422` | ``RENEWAL_SUBMITTED`` |
| 30 | `POST` | `/api/v1/scholarships/renewals/{renewal_id}/decide` | Approve, deny, or grant conditional grace on a reviewed renewal application. | `renewal:approve` (`RL-S09`) | Header: `X-MFA-Assertion`. Body: `decision`, `reason_code`, `grace_until`. | `200` updated renewal + disbursement trigger if approved. | `SoD-SWF-01` & `SoD-SWF-04` enforced. | `403`, `409`, `422` | ``RENEWAL_DECIDED`` |
| 31 | `POST` | `/api/v1/scholarships/awards/{award_id}/disbursement-references` | Create and transmit a signed disbursement request reference to `MOD-05`. | `disbursement:request` (`RL-S02`, `RL-S10`) | Header: `Idempotency-Key`. Body: `installment_no`, `requested_amount`. | `201` `disbursement_ref_id`, status `SUBMITTED_TO_FINANCE`. | Sum <= `approved_amount`; award active; signed mTLS dispatch to `MOD-05`. | `403`, `409`, `422`, `502` | ``DISBURSEMENT_REQUESTED`` |
| 32 | `POST` | `/api/v1/scholarships/disbursement-references/{disbursement_ref_id}/sync` | Ingest signed transaction/reconciliation status callback from `MOD-05`. | `disbursement:sync_finance` (`RL-S10` only) | Header: `X-Mod05-Signature`. Body: `mod05_scholarship_adj_id`, `mod05_transaction_ref`, `status`, `failure_reason_code`. | `200` synchronized status. | Strictly `RL-S10` service principal + valid HMAC/JWT; human roles rejected (`403`). | `401`, `403`, `404`, `422` | ``DISBURSEMENT_STATUS_SYNCED`` |
| 33 | `GET` | `/api/v1/welfare/programmes` | List published student welfare programmes. | `welfare:catalogue_read` (`RL-S01`–`RL-S11`) | Query: `category`, `status`, `page`, `page_size`. | `200` paginated welfare programmes. | Excludes draft programmes for students. | `401`, `403` | `Standard access log` |
| 34 | `POST` | `/api/v1/welfare/requests` | Submit a student welfare support or emergency assistance request. | `welfare:request_create` (`RL-S01`) | Header: `Idempotency-Key`. Body: `welfare_programme_id`, `request_type`, `urgency_level`, `summary`, `doc_ref_id`. | `201` `request_id`, `request_no`. | Data-minimization check; encrypts `summary` (`Tier 4`). | `403`, `422` | ``WELFARE_REQUEST_CREATED`` |
| 35 | `POST` | `/api/v1/welfare/cases` | Open a restricted `WelfareCase` from a support request and grant initial caseworker access. | `welfare:case_manage` (`RL-S06`) | Body: `request_id`, `case_category`, `initial_notes`. | `201` `case_id`, `case_no`. | Strictly `RL-S06`; auto-creates `WelfareCaseAccessGrant` for assigned officer only. | `403`, `409`, `422` | ``WELFARE_CASE_CREATED`` |
| 36 | `GET` | `/api/v1/welfare/cases/{case_id}` | Retrieve restricted welfare case details, referrals, and follow-up entries. | `welfare:case_read` (`RL-S06` with active grant) | Path: `case_id`. | `200` decrypted case payload for authorized grantee. | Verifies active `WelfareCaseAccessGrant`; blocks all other roles incl. `RL-S12` (`403`). | `403`, `404` | ``WELFARE_CASE_ACCESSED`` |
| 37 | `POST` | `/api/v1/welfare/cases/{case_id}/referrals` | Create an authorized welfare referral or log a follow-up milestone. | `welfare:case_manage` (`RL-S06` with active grant) | Body: `target_unit_ref`, `referral_category`, `student_consent_recorded`, `minimal_summary` (or follow-up payload). | `201` `referral_id` / `followup_id`. | Consent recorded; minimal non-clinical data only. | `403`, `409`, `422` | ``WELFARE_REFERRAL_CREATED`` |
| 38 | `POST` | `/api/v1/scholarships/appeals` | Submit a student scholarship or welfare appeal/grievance. | `appeal:create` (`RL-S01`) | Header: `Idempotency-Key`. Body: `target_entity_type`, `target_entity_id`, `appeal_category`, `statement`, `supporting_doc_ref_id`. | `201` `appeal_id`, `appeal_no`. | Target owned by student; within configurable appeal window; no duplicate active appeal. | `403`, `409`, `422` | ``APPEAL_SUBMITTED`` |
| 39 | `POST` | `/api/v1/scholarships/appeals/{appeal_id}/decisions` | Record independent appeal review and formal appellate decision. | `appeal:decide` (`RL-S08`, `RL-S09` — COI-free) | Header: `X-MFA-Assertion`. Body: `decision_outcome`, `rationale`. | `201` `appeal_decision_id`. | Enforces `SoD-SWF-02` (reviewer != original decision-maker); triggers downstream action if overturned. | `403`, `409`, `422` | ``APPEAL_DECIDED`` |
| 40 | `GET` | `/api/v1/scholarships/reports/{report_code}` | Generate authorized operational, compliance, or anonymized welfare/audit reports (or query `/api/v1/scholarships/audit-events`). | `report:read` / `audit:read` (`RL-S02`, `RL-S06`, `RL-S09`, `RL-S11`) | Query: `session`, `scheme_id`, `org_unit_ref`, `format` (`json`/`csv`), `page`. | `200` scoped report or audit event stream. | Applies `k >= 5` suppression on welfare aggregates; blocks raw `Tier 4` bulk export (`403`). | `403`, `404`, `422` | ``REPORT_EXPORTED` / `AUDIT_QUERIED`` |

---

## 26. Module Integration

`MOD-09` maintains a strictly **acyclic (DAG) dependency architecture**: `MOD-09` consumes read-only context from upstream identity/academic/org modules and emits signed awards/events to downstream financial, notification, analytics, and security modules.

| # | Module | Data Ownership | Data Exchanged | Trigger | API / Event Contract | Authorization | Synchronization | Failure Handling | Consistency & Audit |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`MOD-01`** (Core Platform & Identity) | `MOD-01` owns user identities, MFA, sessions, encrypted blob storage. | Verified JWTs, `identity_id`, MFA assertions, encrypted storage keys. | Every API call & document upload. | OAuth2/OIDC + Storage API. | Bearer JWT + mTLS. | Synchronous real-time. | Fail-closed (`401`/`503`). | Strong; `correlation_id` propagated. |
| 2 | **`MOD-02`** (Admission Management) | `MOD-02` owns applicant & admission records. | Read-only applicant/admission reference & category verification ref. | Application initiation for newly admitted students. | `GET /api/v1/admissions/students/{ref}` (read-only). | Service JWT (`admission:read`). | Synchronous pull + cached snapshot. | Route to `DATA_INCOMPLETE` if unavailable. | Snapshot hash stored in `EligibilityEvaluation`. |
| 3 | **`MOD-03`** (Academic Management) | `MOD-03` owns programmes, sessions, active enrolments. | `academic_session_ref`, programme ID, enrolment status (`ACTIVE`/`WITHDRAWN`). | Application init, eligibility run, renewal pre-screen, withdrawal event. | `GET /api/v1/academic/enrolments/{student_ref}` + `enrolment.status_changed` event. | Service JWT (`academic:read`). | Pull + async event consumer. | `DATA_INCOMPLETE` on pull timeout; DLQ on event fail. | Enrolment withdrawal triggers award `ON_HOLD` review; audited. |
| 4 | **`MOD-04`** (Examination Management) | `MOD-04` owns official exam results & CGPA/percentage. | Authorized result status, percentage/CGPA snapshot for merit/renewal. | Eligibility evaluation & renewal screening. | `GET /api/v1/exam/results/summary/{student_ref}` (read-only). | Service JWT (`exam:summary_read`). | Synchronous pull + `result.published` event. | Pending result -> `PENDING_ACADEMIC_RESULT` (never auto-reject). | Snapshot hash persisted; audited. |
| 5 | **`MOD-05`** (Fee & Financial Management) | **`MOD-05` owns official fee ledgers, adjustments, disbursements, reconciliation.** | Outbound: `mod09_award_ref`, `credit_amount`, `is_refundable`, `govt_scheme_pending_ref`. Inbound: `mod05_scholarship_adj_id`, `mod05_transaction_ref`, status, reconciliation totals. | Award sanction, award cancellation, disbursement callback, reconciliation. | Outbound: `POST /api/v1/finance/scholarships/apply`. Inbound: `POST /api/v1/scholarships/disbursement-references/{id}/sync`. | mTLS + Signed Service JWT (`RL-S10`) + `Idempotency-Key`. | Async outbox with idempotent retry + signed callback. | Retry queue with exponential backoff; dead-letter alert to `RL-S02` (`TS-SWF-009`). | Eventual consistency reconciled via `FinancialReconciliationReference`; fully audited. |
| 6 | **`MOD-06`** (Attendance Management) | `MOD-06` owns attendance logs & eligibility percentages. | Authorized attendance percentage summary (only when scheme requires). | Eligibility evaluation & renewal screening. | `GET /api/v1/attendance/summary/{student_ref}` (read-only). | Service JWT (`attendance:summary_read`). | Synchronous pull. | Unavailable -> `DATA_INCOMPLETE` + manual review route. | Snapshot hash persisted; audited. |
| 7 | **`MOD-07`** (Faculty & Professor Portal) | `MOD-07` owns faculty workspace & portal tasks. | Assigned committee/reviewer task links & read-only status summaries for authorized faculty reviewers. | Committee or departmental review assignment. | Outbound task feed / `GET /api/v1/scholarships/applications?assigned_to=me`. | User JWT (`RL-S07`/`RL-S08`) scoped via `MOD-08`. | Pull from `MOD-07` portal. | Graceful portal fallback; `MOD-09` remains authoritative. | Scoped ABAC; zero `Tier 4` welfare exposure. |
| 8 | **`MOD-08`** (Department Management) | `MOD-08` owns canonical `org_unit_id` & active HOD/Dean leadership. | Read-only org catalog & active leadership references (`FR-DEPT-055`). | Verification queue routing, `RL-S07` endorsement scoping, reporting. | `GET /api/v1/org/units` + `org.leadership_changed` event. | Service JWT (`org:read`). | Cached pull + event refresh. | Local read cache fallback with staleness warning. | Eventual; org IDs validated on write. |
| 9 | **`MOD-13`** (Notifications) | `MOD-13` owns multi-channel notification delivery. | Sanitized notification events (application status, cure requests, sanction notice, generic welfare alert). | Workflow state transitions & SLA alerts. | Async event bus `notifications.dispatch`. | Service JWT (`notify:emit`). | Asynchronous outbox. | Retry queue; non-blocking to core transaction. | **Zero `Tier 4` plaintext** permitted in notification payloads. |
| 10 | **`MOD-17`** (Central Administration & Governance) | `MOD-17` owns institutional authority delegations & statutory grievance bodies. | Approval authority references, delegation validity checks, `AppealEscalation` handoffs. | Scheme publish, `RL-S09` approval check, appeal escalation. | `GET /api/v1/governance/authorities/{ref}` + escalation event. | Service JWT (`governance:read`). | Pull + async escalation. | Fail-closed on unverified approval authority (`403`). | Strong governance traceability; audited. |
| 11 | **`MOD-18`** (University Analytics) | `MOD-18` owns university-wide executive BI & dashboards. | Anonymized, cell-suppressed (`k >= 5`) aggregate scholarship & welfare KPIs. | Scheduled nightly/term analytics sync. | Async batch event / `MOD-18` ingest API. | Service JWT (`analytics:publish`). | Scheduled async push. | Retry next window; non-blocking. | Zero PII or `Tier 4` records ever transmitted. |
| 12 | **`MOD-19`** (Cybersecurity & Digital Trust) | `MOD-19` owns KMS encryption keys, SIEM, incident response, audit verification. | AES-256-GCM key ops, hash-chained `ScholarshipAuditEvent` stream, `INTEGRITY_ALERT` / `403` security alerts. | Continuous across all security/audit events. | KMS API + SIEM event stream. | mTLS + Hardware/KMS policy. | Synchronous KMS; async SIEM with local durable buffer. | Local encrypted audit buffer if SIEM unreachable; fail-closed on KMS outage. | Tamper-evident hash chain verified continuously. |

---

## 27. Security and Privacy

### 27.1 Threat Model (`TM-SWF-01`–`TM-SWF-12`)

| Threat ID | Threat Scenario | Risk | Preventive Controls | Detection & Response (`MOD-19`) |
|---|---|---|---|---|
| `TM-SWF-01` | **Unauthorized Application Access (IDOR / Cross-Student Snooping)** | High | Strict ABAC owner check (`student_identity_ref == token.sub`) and `MOD-08` org scoping on every query; UUIDv4 non-sequential IDs. | `403` spike alerts in `MOD-19` SIEM; automatic session throttling. |
| `TM-SWF-02` | **Sensitive Document Exposure** | Critical | Encrypted private object storage (AES-256-GCM for `Tier 4`), zero public URLs, 5-min watermarked signed tokens, `Cache-Control: no-store`. | Every `DOCUMENT_ACCESSED` logged; anomalous bulk viewing triggers immediate alert. |
| `TM-SWF-03` | **Scholarship Approval Manipulation** | Critical | `SoD-SWF-01`, `SoD-SWF-04` (`RL-S12` blocked), mandatory step-up MFA (`X-MFA-Assertion`), `MOD-17` authority verification, immutable `ScholarshipApproval`. | Unauthorized approval attempt raises high-severity `MOD-19` security alert (`TS-SWF-008`). |
| `TM-SWF-04` | **Eligibility Rule Manipulation** | High | Published scheme versions frozen; rule edits require new `ScholarshipSchemeVersion` + `change_reason` + `RL-S09` publish sign-off; dry-run validation. | Diff audit on `ELIGIBILITY_RULES_UPDATED`; version mismatch alerts. |
| `TM-SWF-05` | **Privilege Escalation (e.g., Admin Self-Granting Approver Role)** | Critical | External IAM role governance (`MOD-01`/`MOD-17`); dual-control role assignment; hardcoded runtime denial for `RL-S12` on approval & welfare endpoints. | Continuous IAM privilege-change auditing in `MOD-19`. |
| `TM-SWF-06` | **Duplicate or Fraudulent Applications** | High | Unique active constraint `(student, scheme, session)`, SHA-256 document collision detection, cross-scheme stacking checks, human verification gate. | `ANOMALY_FLAGGED` queue routed to `RL-S03` & `RL-S11`. |
| `TM-SWF-07` | **Unauthorized Welfare Case Access** | Critical | Explicit `WelfareCaseAccessGrant` enforcement at API & query layers; AES-256-GCM field encryption; zero default access for admins/committees. | Every `WELFARE_CASE_ACCESSED` and denied `403` audited in `MOD-19` (`TS-SWF-011`). |
| `TM-SWF-08` | **Financial Status Tampering** | Critical | Disbursement terminal states (`DISBURSED_CONFIRMED`) accept **only** mTLS + cryptographically signed `MOD-05` (`RL-S10`) callbacks; periodic reconciliation. | `FINANCIAL_BOUNDARY_VIOLATION_ATTEMPT` alert + reconciliation variance escalation. |
| `TM-SWF-09` | **Audit Record Modification or Deletion** | Critical | `REVOKE UPDATE, DELETE` on `scholarship_audit_events`; SHA-256 hash chaining (`prev_event_hash`); real-time forwarding to immutable `MOD-19` SIEM. | Periodic hash-chain integrity verifier alerts immediately on any break. |
| `TM-SWF-10` | **Insecure File References / Path Traversal / Malware** | High | Opaque UUID storage keys (never user filenames in paths), strict MIME/magic-byte validation, mandatory malware scanning, SHA-256 checksum verification. | `INTEGRITY_ALERT` locks record and isolates blob in `MOD-19`. |
| `TM-SWF-11` | **Data Leakage Through Reports & Analytics** | High | Minimum cell-size suppression (`k >= 5`) on welfare/category aggregates; zero `Tier 4` narratives in reports or `MOD-18` feeds. | Automated PII-scanner check on report outputs; audit review. |
| `TM-SWF-12` | **Unauthorized Bulk Data Exports** | High | Role-gated export permissions, rate limits, watermarked correlation metadata, mandatory `REPORT_EXPORTED` audit entry, total block on `Tier 4` bulk dumps. | High-row-count export alert to `MOD-19` & `RL-S11`. |

### 27.2 Privacy-by-Design & Legal Confirmation Boundaries

- **Data Minimization & Purpose Limitation:** Collect only data strictly required for a documented scholarship or welfare purpose; never collect clinical medical diagnoses.
- **Encryption & Storage:** TLS 1.3 in transit; full-volume encryption at rest; application-level AES-256-GCM via `MOD-19` KMS for `Tier 4` columns and documents; zero `Tier 3`/`Tier 4` data in AI/RAG indexes or non-production environments.
- **Statutory Context (`SRC-SWF-005`):** Design aligns conceptually with purpose-limitation, consent, and safeguard principles of India's **Digital Personal Data Protection Act, 2023 (DPDP Act)** (`E1`). **Formal Institutional Legal Confirmation Required:** This specification does **not** constitute legal compliance certification; formal institutional legal review by MSUB Legal Cell is required before production deployment (`ORQ-SWF-008`).

---

## 28. Audit and Data Governance

1. **Hash-Chained Audit Log:** Every state change, eligibility evaluation, exception, document view, approval, disbursement sync, welfare case access, appeal ruling, and report export writes an immutable `ScholarshipAuditEvent` containing `event_seq`, `actor_id`, `actor_role`, `correlation_id`, `before_hash`, `after_hash`, `prev_event_hash`, and `event_hash`.
2. **Zero Sensitive Plaintext in Logs:** Application logs and `ScholarshipAuditEvent.metadata_json` scrub all `Tier 4` narratives, income figures, bank details, and government IDs.
3. **Retention & Legal Hold:** Configurable retention tiers govern scheme records, financial-aid awards (aligned with statutory institutional audit periods pending `ORQ-SWF-007`), and `Tier 4` welfare cases. Active appeals or audit inquiries apply an immutable `LEGAL_HOLD` blocking premature purge.
4. **Access Reviews:** Quarterly role and `WelfareCaseAccessGrant` reviews ensure stale permissions are revoked promptly.

---

## 29. Non-Functional Requirements

All targets below are explicitly labeled as **Proposed Target (`E4`)** versus **Verified Platform Capability** (zero production load testing has been executed yet).

| ID | Category | Measurable Requirement | Status / Classification |
|---|---|---|---|
| `NFR-SWF-001` | **Performance (API Latency)** | `p95` latency <= `300 ms` for catalogue/application reads and <= `600 ms` for explainable eligibility evaluation under peak window load. | Proposed Target (`E4`) |
| `NFR-SWF-002` | **Performance (Document Token)** | Pre-signed watermarked document access token issuance + checksum verification completes in <= `400 ms` (`p95`). | Proposed Target (`E4`) |
| `NFR-SWF-003` | **Availability** | >= `99.5%` scheduled availability during active scholarship application windows; graceful degradation (`DATA_INCOMPLETE`) if upstream modules lag. | Proposed Target (`E4`) |
| `NFR-SWF-004` | **Scalability** | Support >= `35,000` active students (`SRC-DEPT-001`) and >= `5,000` concurrent application submissions during peak scheme closing windows without data corruption. | Proposed Target (`E4`) |
| `NFR-SWF-005` | **Reliability & Idempotency** | `100%` of state-changing submission, approval, and `MOD-05` disbursement calls are idempotent via `Idempotency-Key` with zero duplicate awards or double-disbursement requests. | Proposed Target (`E4`) |
| `NFR-SWF-006` | **Security** | TLS 1.3 in transit, AES-256-GCM field/blob encryption for `Tier 4`, MFA step-up for `RL-S09`, mTLS for `RL-S10`, zero public document URLs. | Proposed Target (`E4`, aligned with `SECURITY_ARCHITECTURE.md`) |
| `NFR-SWF-007` | **Privacy** | `100%` of `Tier 4` welfare cases isolated by `WelfareCaseAccessGrant`; `k >= 5` suppression on welfare aggregates; zero `Tier 3`/`Tier 4` AI/RAG ingestion. | Proposed Target (`E4`, aligned with `DATA_CLASSIFICATION.md`) |
| `NFR-SWF-008` | **Accessibility (Functional Text)** | Future frontend consumers of `MOD-09` APIs must support WCAG 2.1 AA semantics, multilingual labels (EN/GU/HI), and plain-language eligibility explanations. | Proposed Target (`E4`) |
| `NFR-SWF-009` | **Maintainability** | New scholarship schemes and eligibility rules configurable with zero backend code deployments; OpenAPI 3.1 contract verified in CI. | Proposed Target (`E4`) |
| `NFR-SWF-010` | **Interoperability** | Strict REST/JSON + RFC 9457 compliance; non-circular integration contracts with `MOD-01`–`MOD-19`; configurable export adapters for external government portals. | Proposed Target (`E4`, aligned with `API_ARCHITECTURE.md`) |
| `NFR-SWF-011` | **Auditability** | `100%` of auditable mutations and `Tier 4` reads recorded in hash-chained `ScholarshipAuditEvent` with verifiable continuity. | Proposed Target (`E4`) |
| `NFR-SWF-012` | **Backup & Recovery** | Daily encrypted PostgreSQL backups + WAL point-in-time recovery (`RPO <= 15 min`, `RTO <= 4 hours`) coordinated via `MOD-01`/`07_OPERATIONS`. | Proposed Target (`E4`, aligned with `BACKUP_AND_RECOVERY.md`) |
| `NFR-SWF-013` | **Validator & Test Parity** | Repository documentation passes `tools/project_validator.py --strict-clean` (`0` errors, `0` warnings) and existing unit test suite (`11/11` tests). | **Verified Platform Capability** (Executed on current repo) |

---

## 30. Reporting and Analytics

`MOD-18` remains the authoritative owner of university-wide analytics; `MOD-09` provides scoped operational/compliance reports and publishes anonymized aggregates to `MOD-18`.

| Report ID | Report Name | Authorized Audience | Data Source | Filters | Aggregation | Privacy Restrictions | Export Controls & Audit |
|---|---|---|---|---|---|---|---|
| `RPT-SWF-01` | Scholarship Scheme Catalogue | `RL-S02`, `RL-S09`, `RL-S11` | `ScholarshipScheme`, `Version` | Session, category, status | Scheme counts & caps | Public/Internal only | CSV/JSON; `REPORT_EXPORTED` |
| `RPT-SWF-02` | Application Status Summary | `RL-S02`, `RL-S03`, `RL-S07`, `RL-S09` | `StudentApplication` | Scheme, session, `org_unit_ref`, status | Stage-wise counts | `RL-S07` scoped to own `MOD-08` unit | CSV/JSON; watermarked + audited |
| `RPT-SWF-03` | Eligibility Evaluation Summary | `RL-S02`, `RL-S05`, `RL-S08`, `RL-S11` | `EligibilityEvaluation`, `Exception` | Scheme version, rule ID, outcome | Pass/fail/exception rates | No `Tier 4` income raw values | CSV/JSON; audited |
| `RPT-SWF-04` | Pending Verification Report | `RL-S02`, `RL-S03`, `RL-S04`, `RL-S07` | `StudentApplication`, `DocumentVerification` | Queue, assignee, SLA age, `org_unit_ref` | Aging buckets | Scoped to assigned queue | CSV/JSON; audited |
| `RPT-SWF-05` | Approved Scholarship Summary | `RL-S02`, `RL-S09`, `RL-S11` | `ScholarshipApproval`, `ScholarshipAward` | Scheme, session, funding source | Approved counts & `NUMERIC(14,2)` totals | Masked PII in aggregate mode | CSV/JSON; watermarked + audited |
| `RPT-SWF-06` | Award Lifecycle Report | `RL-S02`, `RL-S09`, `RL-S11` | `ScholarshipAward`, `AwardCondition` | Status (`ACTIVE`/`ON_HOLD`/`CANCELLED`/`COMPLETED`) | Lifecycle distribution | No `Tier 4` notes | CSV/JSON; audited |
| `RPT-SWF-07` | Renewal & Continuation Report | `RL-S02`, `RL-S05`, `RL-S09`, `RL-S11` | `AwardRenewal` | Scheme, session, decision, grace flag | Renewal retention rates | Scoped; masked PII in aggregate | CSV/JSON; audited |
| `RPT-SWF-08` | Disbursement Status Summary | `RL-S02`, `RL-S09`, `RL-S11` | `DisbursementReference`, `FinancialReconciliationReference` | Scheme, session, `MOD-05` sync status | Requested vs. `MOD-05` confirmed totals | Explicitly labeled `MOD-05` authoritative; no bank tokens | CSV/JSON; audited |
| `RPT-SWF-09` | Welfare Service Activity Report | `RL-S06` (Supervisor), `RL-S09`, `RL-S11` | `WelfareProgramme`, `WelfareServiceRequest`, `WelfareCase` | Session, category, referral type | **Strictly anonymized counts (`k >= 5`)** | **Zero student IDs, names, or `Tier 4` narratives** | Aggregate-only export; audited |
| `RPT-SWF-10` | Appeal & Grievance Status Report | `RL-S02`, `RL-S09`, `RL-S11` | `StudentAppeal`, `AppealDecision`, `AppealEscalation` | Category, outcome, SLA status | Resolution counts & overturn rates | Masks `Tier 4` appeal statements | Aggregate CSV/JSON; audited |
| `RPT-SWF-11` | Scheme Allocation & Utilization Reference | `RL-S02`, `RL-S09`, `RL-S11` | `SchemeAllocationBudget`, `FinancialReconciliationReference` | Scheme, session, funding source | Allocated vs. reserved vs. `MOD-05` reconciled | Clearly marks non-ledger budget reference | CSV/JSON; audited |
| `RPT-SWF-12` | Data Quality & Integration Hygiene Report | `RL-S02`, `RL-S11` | Cross-entity checks | Anomaly type, upstream module | Missing-link & stale-sync counts | Diagnostic references only | CSV/JSON; audited |

---

## 31. Error Handling

All API errors return **RFC 9457 Problem Details** (`application/problem+json`) with `correlation_id` and never expose stack traces, SQL queries, or internal file paths.

| HTTP Status | Error Type Code | Trigger Scenario | System Behavior |
|---|---|---|---|
| `400 Bad Request` | `invalid-request` | Malformed JSON, invalid UUID, or missing required header (`Idempotency-Key`). | Reject without state mutation. |
| `401 Unauthorized` | `unauthenticated` | Missing/expired JWT, invalid `MOD-05` callback signature, or missing MFA step-up. | Reject and log security event. |
| `403 Forbidden` | `forbidden-policy` | RBAC/ABAC violation, `SoD-SWF-01`–`04` block (e.g., `RL-S12` approval attempt), missing `WelfareCaseAccessGrant`, or bulk `Tier 4` export attempt. | Reject and emit high-priority `MOD-19` security alert where applicable. |
| `404 Not Found` | `resource-not-found` | Non-existent resource or draft/restricted resource hidden from caller scope. | Return opaque `404` to prevent resource enumeration. |
| `409 Conflict` | `state-conflict` | Duplicate active application, invalid lifecycle transition, modifying published scheme in place, or archiving scheme with open appeals. | Reject cleanly with current state code. |
| `412 Precondition Failed` | `optimistic-lock-conflict` | Stale `If-Match` `ETag` on concurrent draft update (`TS-SWF-013`). | Prompt client to refresh latest version before retry. |
| `413 / 415` | `invalid-document-payload` | File exceeds configured byte limit or disallowed MIME type. | Reject upload before storage persistence. |
| `422 Unprocessable Entity` | `domain-validation-failed` | Missing mandatory documents on submit, amount > scheme cap, discriminatory rule attribute, or clinical category misuse. | Return structured field-level validation list. |
| `502 / 503` | `upstream-dependency-unavailable` | `MOD-03`/`04`/`06` timeout during eligibility check or `MOD-05` unreachable during disbursement dispatch. | Eligibility routes to `DATA_INCOMPLETE`; disbursement queues idempotent retry. |

---

## 32. Testing Strategy

### 32.1 Verification Layers

1. **Functional & Eligibility Rule Testing:** Automated pytest suites validating all `96` FRs, nested `AND`/`OR` rule trees, typed operators, and deterministic explanation strings.
2. **Boundary-Value Testing:** Income ceiling edges (`limit - 0.01`, `limit`, `limit + 0.01`), exact window open/close timestamps, `max_duration_terms`, and `NUMERIC(14,2)` rounding boundaries.
3. **Lifecycle, Document & Concurrency Testing:** State transition matrix enforcement, SHA-256 tamper detection, `ETag`/`If-Match` optimistic locking, and `Idempotency-Key` replay safety.
4. **RBAC, SoD & Welfare Confidentiality Testing:** Negative authorization tests proving `RL-S12` cannot approve awards or read `Tier 4` welfare cases, and `SoD-SWF-01`–`03` enforcement.
5. **Financial Integration & Contract Testing:** Mocked `MOD-05` contract tests verifying signed callbacks, idempotent retries, failure/delay handling, and rejection of unsigned status updates.
6. **Security & Regression Testing:** OWASP API Top 10 checks, IDOR fuzzing, `k >= 5` report suppression verification, and CI regression on every commit.

### 32.2 Synthetic Test Cases (`TS-SWF-001`–`TS-SWF-014`)

All test cases below use **100% synthetic data** (zero real student financial or welfare records) and are currently **`Planned` (Not Executed — documentation phase only)**.

| Test ID | Scenario | Linked FRs | Synthetic Input & Action | Expected Verification Outcome | Execution Status |
|---|---|---|---|---|---|
| `TS-SWF-001` | **Eligible Application** | `FR-SWF-012`, `017`, `019` | Synthetic student `SYN-STU-001` (`MOD-03` active, `MOD-04` 82%, income band within cap) submits complete application with verified docs. | `EligibilityEvaluation` returns `ELIGIBLE` with rule-by-rule pass trace; advances to `UNDER_VERIFICATION`. | `Planned` |
| `TS-SWF-002` | **Ineligible Application** | `FR-SWF-012`, `013` | Synthetic student `SYN-STU-002` exceeds configured scheme income ceiling by `0.01`. | Returns `INELIGIBLE` with exact failed rule ID & plain-language explanation; preserves exception/appeal path. | `Planned` |
| `TS-SWF-003` | **Missing Required Document** | `FR-SWF-019`, `033` | `SYN-STU-003` submits application omitting mandatory income certificate reference. | Blocked (`422`) or routed to `INCOMPLETE` / `CORRECTION_REQUIRED` with missing doc checklist; never silently rejected. | `Planned` |
| `TS-SWF-004` | **Duplicate Application** | `FR-SWF-017`, `034` | `SYN-STU-001` attempts second initiation for same `(scheme_id, session)`. | Blocked (`409 Conflict`) by partial unique constraint; existing application untouched. | `Planned` |
| `TS-SWF-005` | **Rule Version Changed After Submission** | `FR-SWF-005`, `014` | `SYN-STU-004` submits under `v1` (min 60%); `RL-S02` publishes `v2` (min 75%). | `SYN-STU-004` continues evaluating strictly against `v1`; new applicants bind to `v2`. | `Planned` |
| `TS-SWF-006` | **Application Correction & Re-Evaluation** | `FR-SWF-016`, `021`, `029` | `RL-S04` rejects blurry doc -> `CORRECTION_REQUIRED`; `SYN-STU-005` uploads `doc_version=2` & resubmits. | Prior doc marked `SUPERSEDED`; `Evaluation (seq=2)` appended cleanly without overwriting `seq=1`. | `Planned` |
| `TS-SWF-007` | **Authorized Approval** | `FR-SWF-044`, `049` | `RL-S09` (MFA verified, COI-free) approves recommended application. | `ScholarshipApproval` created; `ScholarshipAward` generated with unique `mod09_award_ref`; audit logged. | `Planned` |
| `TS-SWF-008` | **Unauthorized Approval Attempt** | `FR-SWF-044`, `SoD-SWF-01`, `04` | (a) `RL-S12` System Admin and (b) `RL-S03` who verified the app attempt `POST /approvals`. | Both denied (`403 Forbidden`); no award created; high-severity `MOD-19` security alert emitted. | `Planned` |
| `TS-SWF-009` | **Disbursement Integration Failure** | `FR-SWF-058`, `060`, `064` | `MOD-05` returns `503` on dispatch, later sends signed `FAILED` callback (ledger account mismatch). | `MOD-09` retries idempotently, records `FAILED` + reason code, alerts `RL-S02`, never marks paid. | `Planned` |
| `TS-SWF-010` | **Renewal Request** | `FR-SWF-065`, `067`, `069` | `SYN-STU-001` submits `AwardRenewal` for Year 2 with valid `MOD-03`/`04`/`06` standing & reused valid doc. | Pre-screen passes; `RL-S09` approves renewal; new `DisbursementReference` sent to `MOD-05`. | `Planned` |
| `TS-SWF-011` | **Welfare Case Access Restriction** | `FR-SWF-076`, `080` | `RL-S02`, `RL-S07`, `RL-S12`, and ungranted `RL-S06` attempt `GET /api/v1/welfare/cases/{id}`. | All denied (`403`); only `RL-S06` with active `WelfareCaseAccessGrant` succeeds; every attempt logged. | `Planned` |
| `TS-SWF-012` | **Appeal Decision & Post-Appeal Flow** | `FR-SWF-081`, `082`, `084`, `085` | `SYN-STU-002` appeals rejection; original verifier blocked from assignment; independent `RL-S09` overturns decision. | COI check enforced; `UPHELD_OVERTURNED` triggers linked re-evaluation/award without deleting prior rejection. | `Planned` |
| `TS-SWF-013` | **Concurrent Application Update** | `FR-SWF-018` | Two parallel `PATCH` calls on `DRAFT` using identical `ETag`. | First succeeds (`200` + new `ETag`); second fails (`412 Precondition Failed`); zero lost updates. | `Planned` |
| `TS-SWF-014` | **Historical Audit Verification** | `FR-SWF-048`, `095` | `RL-S11` audits full lifecycle of `SYN-STU-001` and runs hash-chain verification on `ScholarshipAuditEvent`. | Complete ordered event trail verified; `prev_event_hash` chain intact; `UPDATE`/`DELETE` blocked at DB layer. | `Planned` |

---

## 33. Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-SWF-001` | Zero hardcoded institutional or government scholarship rules; new schemes & rule trees deploy purely via configuration. | Configuration & dry-run test (`FR-SWF-001`–`011`). |
| `AC-SWF-002` | `100%` of eligibility evaluations produce deterministic rule-by-rule explanations and never auto-reject on missing upstream data. | `TS-SWF-001`, `TS-SWF-002`, `TS-SWF-003`. |
| `AC-SWF-003` | `MOD-05` financial ownership boundary is strictly enforced: `MOD-09` cannot mark disbursements paid without a signed `MOD-05` reference. | `TS-SWF-009` + negative signature tests. |
| `AC-SWF-004` | All four SoD rules (`SoD-SWF-01`–`04`) enforced, including hard technical denial of `RL-S12` on approvals and `Tier 4` welfare cases. | `TS-SWF-008`, `TS-SWF-011`. |
| `AC-SWF-005` | Confidential documents are stored encrypted with SHA-256 checksums, zero public URLs, and 5-minute watermarked viewing tokens. | Security & document integration test (`FR-SWF-026`, `027`, `032`). |
| `AC-SWF-006` | `Tier 4` welfare cases are isolated behind `WelfareCaseAccessGrant`, exclude clinical diagnoses, and send only generic `MOD-13` alerts. | `TS-SWF-011` + payload inspection. |
| `AC-SWF-007` | Independent COI-free appeal workflow preserves full historical lineage and triggers downstream actions cleanly when overturned. | `TS-SWF-012`. |
| `AC-SWF-008` | Multi-year renewals verify `MOD-03`/`04`/`06` continuation conditions, enforce `max_duration_terms`, and support pending-result grace periods. | `TS-SWF-010`. |
| `AC-SWF-009` | Optimistic concurrency (`ETag`) and `Idempotency-Key` prevent lost draft edits and duplicate submissions/disbursements. | `TS-SWF-013`, `TS-SWF-004`. |
| `AC-SWF-010` | Aggregate welfare reports and `MOD-18` feeds enforce `k >= 5` suppression with zero `Tier 4` leakage. | Report privacy audit (`FR-SWF-092`, `094`). |
| `AC-SWF-011` | Hash-chained `ScholarshipAuditEvent` trail is append-only and reproducible for `RL-S11` auditors. | `TS-SWF-014`. |
| `AC-SWF-012` | Specification passes `project_validator.py --strict-clean` (`0` errors, `0` warnings) and all repository unit tests. | Executed CLI validation. |

---

## 34. Dependencies

| Dependency | Type | Required Capability | Impact if Delayed |
|---|---|---|---|
| `MOD-01` (Core Platform) | Hard Upstream | OIDC/JWT auth, MFA step-up, encrypted blob storage. | Blocks all API execution and document uploads. |
| `MOD-03` (Academic) | Hard Upstream | Active student enrolment & academic session read API. | Eligibility falls back to `DATA_INCOMPLETE` / manual review. |
| `MOD-05` (Fee & Financial) | Hard Downstream | `POST /api/v1/finance/scholarships/apply` & signed status callbacks. | Awards can be sanctioned, but disbursement tracking stays `REQUESTED`. |
| `MOD-08` (Department) | Medium Upstream | Canonical `org_unit_id` & active HOD/Dean of Students feed (`FR-DEPT-055`). | Departmental endorsement (`RL-S07`) falls back to central DSW queue. |
| `MOD-04` & `MOD-06` | Medium Upstream | Authorized exam result & attendance summaries. | Merit/attendance rules route to `PENDING_ACADEMIC_RESULT` / manual verification. |
| `MOD-13` (Notifications) | Medium Downstream | Asynchronous notification dispatch. | Core workflows succeed; student/officer alerts queue in outbox. |
| `MOD-17` & `MOD-19` | Hard Governance / Security | Approval authority registry, KMS keys, SIEM audit sink. | Blocks production sanctioning and `Tier 4` encryption. |

---

## 35. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| `RSK-SWF-01` | Unverified institutional scheme rules or deadlines assumed as official MSUB policy. | Medium | High | Store all schemes/rules as configurable data; tag unverified institutional questions in `ORQ-SWF-001`–`012`; zero hardcoded rules. |
| `RSK-SWF-02` | Divergence between `MOD-09` sanctioned awards and `MOD-05` financial disbursements. | Medium | Critical | Mandatory `Idempotency-Key`, signed `MOD-05` callbacks, `FR-SWF-064` guardrail, and scheduled `FinancialReconciliationReference`. |
| `RSK-SWF-03` | Unauthorized exposure of sensitive `Tier 4` welfare narratives or income documents. | Low | Critical | AES-256-GCM field encryption, `WelfareCaseAccessGrant`, watermarked 5-min tokens, `SoD-SWF-04`, and `MOD-19` SIEM alerts. |
| `RSK-SWF-04` | Upstream `MOD-04` result delays causing unfair automated scholarship/renewal rejections. | High | High | `BR-SWF-02` bans auto-rejection on missing data; `PENDING_ACADEMIC_RESULT` + `CONDITIONAL_GRACE` workflow protects students. |
| `RSK-SWF-05` | Scope creep turning `MOD-09` into a clinical/medical health record system. | Medium | High | Strict `BR-SWF-07` non-clinical boundary; schema validation blocks clinical categories; referrals carry minimal consent-based metadata only. |
| `RSK-SWF-06` | Peak closing-day traffic spikes degrading application submissions. | High | Medium | Stateless FastAPI services, indexed PostgreSQL queries, async outbox for `MOD-13`/`MOD-05`, and optimistic locking (`ETag`). |

---

## 36. Implementation Roadmap

Documentation-only phased plan (zero software implemented in this milestone):

| Phase | Phase Name | Key Deliverables | Dependencies | Primary Risks | Phase Acceptance Criteria |
|---|---|---|---|---|---|
| **Phase 1** | **Scholarship Scheme Catalogue** | `ScholarshipCategory`, `ScholarshipScheme`, `ScholarshipSchemeVersion`, `SchemeAllocationBudget`, `ExternalSchemeSyncReference`, catalogue APIs (`#1`–`#6`). | `MOD-01`, `MOD-03`, `MOD-17` stub | Scope drift on scheme attributes | Schemes create, version, publish, and close cleanly without mutating historical versions. |
| **Phase 2** | **Eligibility & Application Engine** | `EligibilityRuleGroup`, `EligibilityRule`, `EligibilityEvaluation`, `StudentApplication`, `ApplicationStatusHistory`, `ApplicationCorrectionRequest`, APIs (`#7`–`#15`, `#19`–`#20`). | Phase 1, `MOD-02`/`03`/`04`/`06` read contracts | Rule-tree edge cases & upstream lag | `TS-SWF-001`–`006` and `TS-SWF-013` pass with deterministic explanations. |
| **Phase 3** | **Document Verification & Review** | `DocumentTypeCatalog`, `ApplicationDocumentReference`, `DocumentVerification`, `ApplicationReview`, `ApplicationRecommendation`, APIs (`#16`–`#18`, `#21`–`#24`). | Phase 2, `MOD-01` storage, `MOD-08` org feed | Malware/checksum handling & queue bottlenecks | Watermarked 5-min tokens, SHA-256 checks, and `MOD-08` scoped verification verified. |
| **Phase 4** | **Approval & Award Management** | `ScholarshipApproval`, `ScholarshipAward`, `AwardCondition`, `AwardRenewal`, APIs (`#25`–`#30`), MFA & `SoD-SWF-01`/`04` enforcement. | Phase 3, `MOD-17` delegation ref | Privilege escalation / SoD bypass | `TS-SWF-007`, `TS-SWF-008`, `TS-SWF-010` pass; unique `mod09_award_ref` generated. |
| **Phase 5** | **Financial Integration & Disbursement Tracking** | `DisbursementReference`, `FinancialReconciliationReference`, signed `MOD-05` dispatch/callback APIs (`#31`–`#32`), deferred-payment tag integration. | Phase 4, `MOD-05` `POST /scholarships/apply` | Network retries & ledger drift | `TS-SWF-009` passes; `100%` reconciliation parity with `MOD-05` mock/staging. |
| **Phase 6** | **Welfare Services & Appeals** | `WelfareProgramme`, `WelfareServiceRequest`, `WelfareCase`, `WelfareCaseAccessGrant`, `WelfareReferral`, `WelfareFollowUp`, `StudentAppeal`, `AppealReview`, `AppealDecision`, `AppealEscalation`, APIs (`#33`–`#39`). | Phase 4, `MOD-13`, `MOD-17`, `MOD-19` KMS | `Tier 4` privacy leaks & COI gaps | `TS-SWF-011` and `TS-SWF-012` pass; AES-256-GCM field encryption verified. |
| **Phase 7** | **Reporting & Analytics** | `RPT-SWF-01`–`RPT-SWF-12`, API `#40`, `k >= 5` welfare suppression, `MOD-18` anonymized KPI publisher. | Phases 5 & 6, `MOD-18` ingest contract | Small-cell re-identification in exports | All `12` reports reconcile accurately with zero `Tier 4` leakage. |
| **Phase 8** | **Security Hardening & Operational Readiness** | `ScholarshipAuditEvent` hash-chain verifier, OWASP API pen-test, backup/PITR drill, DPDP legal sign-off (`ORQ-SWF-008`), runbooks. | Phases 1–7, `MOD-19` SIEM | Unresolved institutional open questions | `TS-SWF-014` passes; security audit & DR targets verified before pilot. |

---

## 37. Open Questions

| ID | Open Institutional / Governance Question | Affected Area | Owner Needed |
|---|---|---|---|
| `ORQ-SWF-001` | What is the exact current list of active MSUB DSW freeship/scholarship schemes, income ceilings, and approval committees for AY 2026–27? | Scheme Catalogue (`Section 9`) | MSUB DSW / Syndicate (`MOD-17`) |
| `ORQ-SWF-002` | Which schemes require mandatory Faculty-level Dean of Students (`RL-S07`) endorsement before Central DSW verification? | Verification (`FR-SWF-037`) | MSUB DSW & Faculty Deans |
| `ORQ-SWF-003` | Does MSUB require live API integration or structured bulk-export/reconciliation files for Digital Gujarat, MYSY, and National Scholarship Portal (NSP OTR)? | External Schemes (`FR-SWF-008`) | MSUB DSW & State/NIC Portal Admins |
| `ORQ-SWF-004` | What are the official configurable SLA durations for applicant document cure windows (`CORRECTION_REQUIRED`) and appeal filing windows? | Lifecycle & Appeals (`Sections 13, 20`) | MSUB DSW / Academic Council |
| `ORQ-SWF-005` | What exact stacking/exclusivity rules govern holding an institutional DSW freeship concurrently with a state or central government scholarship? | Stacking Rules (`FR-SWF-024`) | MSUB DSW & Accounts (`MOD-05`) |
| `ORQ-SWF-006` | What minimum attendance percentage (`MOD-06`) and academic progression (`MOD-04`) thresholds apply to each renewable scheme? | Renewal (`Section 18`) | Academic Section & DSW |
| `ORQ-SWF-007` | What statutory retention duration (e.g., 7 years vs. 10 years) applies to financial-aid award records versus `Tier 4` welfare case notes? | Audit & Retention (`Section 28`) | MSUB Registrar & Audit Cell |
| `ORQ-SWF-008` | What formal DPDP Act 2023 consent notice text, data fiduciary disclosures, and Grievance Officer contacts must appear on application and welfare forms? | Privacy & Legal (`Section 27`) | MSUB Legal Cell |
| `ORQ-SWF-009` | Which specific institutional units (e.g., MARG Counselling, University Health Centre, Equal Opportunity / Disability Cell) are authorized `WelfareReferral` destinations? | Welfare Referrals (`FR-SWF-077`) | MSUB DSW & Student Welfare Office |
| `ORQ-SWF-010` | What emergency safety override protocol authorizes a `WelfareReferral` without prior student consent, and who must co-sign it? | Welfare Privacy (`FR-SWF-077`) | MSUB Legal Cell & DSW |
| `ORQ-SWF-011` | Who constitutes the final appellate authority (`MOD-17`) for overturned scholarship decisions vs. student welfare grievances? | Appeals (`Section 20`) | MSUB Vice-Chancellor / SGRC |
| `ORQ-SWF-012` | Should government scholarship pending-settlement holds (`EXEMPT_SCHOLARSHIP_PENDING`) expire automatically after one semester or require manual DSW renewal in `MOD-05`? | `MOD-05` Integration (`FR-SWF-061`) | MSUB Accounts (`MOD-05`) & DSW |

---

## 38. Research and Evidence Register

Research sources below inform realistic integration patterns and governance boundaries only; **they do not prove that any specific scheme, amount, or deadline is currently active for MSUB students.**

| Source ID | Title | Publishing Authority | URL | Access Date | Evidence Class | Relevant Finding | Limitations |
|---|---|---|---|---|---|---|---|
| `SRC-SWF-001` | MSUB Scholarship & Directorate of Students' Welfare (DSW) Public Information | The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/Scholarship` | `2027-01-01` | **`E1`** | Confirms DSW is a flagship MSUB programme providing financial assistance to economically weaker students, historically run online with document verification and special crisis-hardship support, alongside AICTE scholarship links. | Historical AY 2020–21 figures shown publicly; current AY 2026–27 ceilings, committees, and workflows are not published (`ORQ-SWF-001`). |
| `SRC-SWF-002` | MSUB Faculty-Level Dean of Students Directories | The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/academics/FOA/DeanofStudent` | `2027-01-01` | **`E1`** | Confirms distributed Faculty/College-level Dean of Students roles (e.g., Arts, Commerce, Education, Technology & Engineering, Social Work, Padra College) alongside central DSW, motivating `RL-S07` scoped departmental/faculty review via `MOD-08`. | Exact boundary of signing authority between Faculty Dean of Students and Central DSW is unverified (`ORQ-SWF-002`). |
| `SRC-SWF-003` | National Scholarship Portal (NSP) — One Time Registration (OTR) & Institute Verification | Ministry of Electronics & IT / National Informatics Centre (NIC), Government of India | `https://scholarships.gov.in/` | `2027-01-01` | **`E1`** | Confirms national scholarship portal workflows use One Time Registration (OTR) and multi-stage institutional verification, motivating configurable `ExternalSchemeSyncReference` tracking without hardcoding portal rules. | No live API integration credentials or institutional connector specs are publicly available (`ORQ-SWF-003`). |
| `SRC-SWF-004` | myScheme — Mukhyamantri Yuva Swavalamban Yojana (MYSY) & Gujarat Scholarship Framework | Government of India (`myScheme` National Portal) | `https://www.myscheme.gov.in/schemes/mysy` | `2027-01-01` | **`E1`** | Confirms state higher-education scholarship frameworks combine income ceilings, board/diploma merit criteria, multi-year certificate validity, and annual renewals—validating `MOD-09`'s versioned rule engine and multi-year document reuse (`FR-SWF-030`). | Scheme terms and deadlines change by Government Resolution; `MOD-09` never hardcodes statutory rules or amounts. |
| `SRC-SWF-005` | The Digital Personal Data Protection Act, 2023 | Ministry of Electronics & Information Technology (MeitY), Government of India | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` | **`E1`** | Establishes statutory principles of purpose limitation, data minimization, consent, and reasonable security safeguards relevant to student financial/welfare records. | Implementing rules and institutional legal interpretation require formal MSUB Legal Cell review (`ORQ-SWF-008`). |
| `SRC-SWF-006` | MSU DI Foundation v1.0.0 & Modules `MOD-02`–`MOD-08` Specifications | MSU DI Independent R&D Repository (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` | **`E4`** | Establishes verified internal contracts: `MOD-05` `POST /api/v1/finance/scholarships/apply` & `EXEMPT_SCHOLARSHIP_PENDING`, `MOD-08` `org_unit_id` feed, `Tier 1`–`Tier 4` classification, and RFC 9457 API conventions. | Independent prototype architecture; not an official MSUB specification. |

---

## 39. Traceability Matrix

| Domain / Category | Functional Requirements | Core Entities | API Endpoints | Workflows | Synthetic Test Cases |
|---|---|---|---|---|---|
| **A. Scholarship Catalogue** | `FR-SWF-001`–`008` | `ScholarshipCategory`, `ScholarshipScheme`, `ScholarshipSchemeVersion`, `SchemeAllocationBudget`, `ExternalSchemeSyncReference` | `#1`–`#6` | `WF-SWF-01`, `02` | `TS-SWF-005` |
| **B. Eligibility Management** | `FR-SWF-009`–`016` | `EligibilityRuleGroup`, `EligibilityRule`, `EligibilityEvaluation`, `EligibilityException` | `#7`–`#9`, `#19`–`#20` | `WF-SWF-05`, `06`, `08` | `TS-SWF-001`, `002`, `005`, `006` |
| **C. Student Applications** | `FR-SWF-017`–`024` | `StudentApplication`, `ApplicationStatusHistory`, `ApplicationCorrectionRequest` | `#10`–`#15`, `#21` | `WF-SWF-03`, `04`, `08` | `TS-SWF-003`, `004`, `006`, `013` |
| **D. Document Management** | `FR-SWF-025`–`032` | `DocumentTypeCatalog`, `ApplicationDocumentReference`, `DocumentVerification` | `#16`–`#18` | `WF-SWF-07` | `TS-SWF-003`, `006` |
| **E. Application Verification** | `FR-SWF-033`–`040` | `ApplicationReview`, `ApplicationCorrectionRequest` | `#21`–`#22` | `WF-SWF-04`, `07`, `09` | `TS-SWF-004`, `008` |
| **F. Evaluation & Approval** | `FR-SWF-041`–`048` | `ApplicationReview`, `ApplicationRecommendation`, `ScholarshipApproval` | `#23`–`#25` | `WF-SWF-10`, `11` | `TS-SWF-007`, `008`, `014` |
| **G. Award Management** | `FR-SWF-049`–`056` | `ScholarshipAward`, `AwardCondition` | `#26`–`#28` | `WF-SWF-11`, `14` | `TS-SWF-007` |
| **H. Disbursement Tracking** | `FR-SWF-057`–`064` | `DisbursementReference`, `FinancialReconciliationReference` | `#31`–`#32` | `WF-SWF-12`, `13` | `TS-SWF-009` |
| **I. Renewal Management** | `FR-SWF-065`–`072` | `AwardRenewal`, `AwardCondition` | `#29`–`#30` | `WF-SWF-15` | `TS-SWF-010` |
| **J. Student Welfare Services** | `FR-SWF-073`–`080` | `WelfareProgramme`, `WelfareServiceRequest`, `WelfareCase`, `WelfareCaseAccessGrant`, `WelfareReferral`, `WelfareFollowUp` | `#33`–`#37` | `WF-SWF-16`, `17`, `18` | `TS-SWF-011` |
| **K. Grievance & Appeals** | `FR-SWF-081`–`088` | `StudentAppeal`, `AppealReview`, `AppealDecision`, `AppealEscalation` | `#38`–`#39` | `WF-SWF-19` | `TS-SWF-012` |
| **L. Reporting & Audit** | `FR-SWF-089`–`096` | `ScholarshipAuditEvent`, `FinancialReconciliationReference` | `#40` | `WF-SWF-20` | `TS-SWF-014` |

---

## 40. Glossary

| Acronym / Term | Expansion / Definition |
|---|---|
| **ABAC** | Attribute-Based Access Control (enforcing ownership, organizational unit, and case-grant policies). |
| **AES-256-GCM** | Authenticated symmetric encryption standard used for `Tier 4 Restricted` fields and documents. |
| **COI** | Conflict of Interest (enforced via `SoD-SWF-02` and `SoD-SWF-03`). |
| **DBT** | Direct Benefit Transfer (government-to-beneficiary transfer model; financial accounting owned by `MOD-05`). |
| **DPDP Act 2023** | Digital Personal Data Protection Act, 2023 (Government of India). |
| **DSW** | Directorate of Students' Welfare (MSUB institutional student welfare & scholarship context). |
| **ETag** | HTTP Entity Tag used with `If-Match` for optimistic concurrency control on mutable drafts. |
| **IDOR** | Insecure Direct Object Reference (mitigated via strict ABAC ownership checks and UUIDv4 keys). |
| **KMS** | Key Management Service (`MOD-19`). |
| **MFA** | Multi-Factor Authentication (mandatory step-up for `RL-S09` sanction/cancellation/appeal decisions). |
| **mTLS** | Mutual Transport Layer Security (enforced for `MOD-09` <-> `MOD-05` service integration). |
| **NSP / OTR** | National Scholarship Portal / One Time Registration (Government of India). |
| **ORQ** | Open Research Question requiring formal institutional verification before production rollout. |
| **RBAC** | Role-Based Access Control (`RL-S01`–`RL-S12`). |
| **RFC 9457** | Problem Details for HTTP APIs (standard structured error response format across MSU DI). |
| **SIEM** | Security Information and Event Management (`MOD-19`). |
| **SLA** | Service Level Agreement (configurable institutional processing/escalation target). |
| **SoD** | Separation of Duties (`SoD-SWF-01`–`SoD-SWF-04`). |
