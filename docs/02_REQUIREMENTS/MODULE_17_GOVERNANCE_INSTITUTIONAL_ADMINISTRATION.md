# MSU DI — MODULE 17: GOVERNANCE & INSTITUTIONAL ADMINISTRATION (FRS)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | MSU DI — Module 17: Governance & Institutional Administration Functional Requirements Specification |
| **Module ID & Name** | `MOD-17` — Governance & Institutional Administration |
| **Development ID** | `MSU-DI-DEV-017` |
| **Target File Path** | `docs/02_REQUIREMENTS/MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md` |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`) |
| **Project Tagline** | `ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.` |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (Independent Research, Planning & Prototype Context — NOT officially approved, commissioned, endorsed, or operated by MSU) |
| **Parent Master SRS Reference** | `FR-ADMIN-001` (`docs/02_REQUIREMENTS/MASTER_SRS.md`) |
| **Requirement ID Namespaces** | `FR-GOV-001`–`010`, `FR-POL-001`–`014`, `FR-COM-001`–`012`, `FR-AUTH-001`–`010`, `FR-MEET-001`–`010`, `FR-RESO-001`–`010`, `FR-APP-001`–`012`, `FR-COMP-001`–`012`, `FR-CIRC-001`–`010` (`100` FRs); `BR-GOV/POL/AUTH/APP` (`24` rules); `NFR-GOV-001`–`014`; `WF-GOV-01`–`30`; `RL-G01`–`15`; `SoD-GOV-01`–`05`; `MET-GOV-01`–`14`; `TS-GOV-001`–`020`; `AC-GOV-001`–`012`; `ORQ-GOV-001`–`012`; `SRC-GOV-001`–`009` |
| **Primary Dependencies** | `MOD-01`, `MOD-03`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-13`, `MOD-14`, `MOD-15`, `MOD-16`, `MOD-18`, `MOD-19` |
| **Status** | Baseline v1.0.0 (Independent Research, Planning & Prototype Specification) |

### Revision History

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete 36-section FRS for `MOD-17` (Governance & Institutional Administration) aligned with MSU DI Foundation `v1.0.0` and `MOD-02`–`MOD-16`. |

## 2. Executive Summary

`MOD-17` (Governance & Institutional Administration) establishes the configurable digital governance, policy lifecycle, committee administration, delegated-authority verification, resolution traceability, approval orchestration, compliance tracking, and official directive backbone for MSU DI.

Aligned with ISO 37000:2021 (Governance of Organizations, `SRC-GOV-003`), ISO 37301:2021 (Compliance Management Systems, `SRC-GOV-004`), and ISO 15489-1:2016 (Records Management, `SRC-GOV-005`), `MOD-17` enables a university to configure its institutional governance structures without hardcoding unverified statutes, ordinances, committee rosters, or financial approval limits. Every approved policy, approved meeting minute, formal resolution, official circular, and delegation decision is protected against silent retrospective modification through immutable versioning, strict Separation of Duties (`SoD-GOV-01`–`SoD-GOV-05`), and centralized audit integration with `MOD-19`.

`MOD-17` preserves strict ecosystem boundaries: it does not duplicate identity stores (`MOD-01`), financial ledgers (`MOD-05`), campus event engines (`MOD-14`), notification gateways (`MOD-13`), central BI platforms (`MOD-18`), or security/SIEM infrastructure (`MOD-19`).

## 3. Purpose and Objectives

| Objective ID | Objective | Measurable Alignment |
| :--- | :--- | :--- |
| `OBJ-GOV-01` | Provide a versioned, configurable institutional governance hierarchy and authority model without hardcoding unverified MSUB structures. | `FR-GOV-001`–`010`, `FR-AUTH-001`–`010`. |
| `OBJ-GOV-02` | Enforce an auditable 7-state policy lifecycle with immutable version traceability and strict separation of drafts from published policies. | `FR-POL-001`–`014`, `BR-POL-001`–`006`. |
| `OBJ-GOV-03` | Manage configurable committees, mandates, appointments, tenures, replacements, and dissolution with zero invented statutory rosters. | `FR-COM-001`–`012`, `WF-GOV-14`–`17`. |
| `OBJ-GOV-04` | Enforce time-bound, scope-limited, conflict-checked authority delegations that immediately lose effect upon expiry or revocation. | `FR-AUTH-001`–`010`, `BR-AUTH-001`–`006`. |
| `OBJ-GOV-05` | Govern agendas, confidential meetings (coordinating with `MOD-14`), approved minutes, numbered resolutions, and implementation tracking. | `FR-MEET-001`–`010`, `FR-RESO-001`–`010`. |
| `OBJ-GOV-06` | Operate a configurable multi-stage administrative approval workflow engine supporting sequential, conditional, parallel, and delegated approvals with strict anti-self-approval controls. | `FR-APP-001`–`012`, `SoD-GOV-01`–`05`. |
| `OBJ-GOV-07` | Track compliance obligations, evidence references, exceptions, and corrective actions while clearly distinguishing verified legal mandates from proposed internal controls. | `FR-COMP-001`–`012`, `WF-GOV-27`–`29`. |
| `OBJ-GOV-08` | Publish uniquely numbered, versioned official circulars and directives with immutable archival and verified reporting feeds to `MOD-18`. | `FR-CIRC-001`–`010`, `MET-GOV-01`–`14`. |

## 4. Scope

`MOD-17` encompasses eleven core functional domains:
1. **Institutional Governance Framework:** Configurable governance structures, governance bodies, authority matrices, responsibility mapping, versioning, and effective-date history.
2. **Policy & Regulation Management:** 7-state policy lifecycle (`DRAFT`, `UNDER_REVIEW`, `APPROVED`, `PUBLISHED`, `SUPERSEDED`, `WITHDRAWN`, `ARCHIVED`), versioning, amendments, applicability mapping, and acknowledgement tracking.
3. **Committee & Board Management:** Configurable committees, mandates, chairperson/secretary roles, appointments, tenure expiry, replacements, reporting, and archival.
4. **Delegation of Authority Management:** Authority registration, temporary/scoped delegation, configurable limits, conflict detection, approval, expiry, revocation, and runtime verification.
5. **Meeting & Agenda Governance:** Governance meetings, agenda drafting/review/circulation, confidentiality classification, participants, attendance, and `MOD-14` shared event reference coordination.
6. **Minutes, Resolutions & Decisions:** Draft vs. approved minutes, unique resolution numbering, 9-state decision lifecycle, action items, implementation tracking, amendment, and cancellation.
7. **Administrative Workflow & Approvals:** Configurable workflow templates (sequential, conditional, parallel, delegated), SLA deadlines, escalations, rejections/resubmissions, withdrawals, and approval evidence.
8. **Compliance & Governance Obligations:** Obligation register classified by evidence tier, responsible departments (`MOD-08`), due dates, review cycles, evidence references, exceptions, and corrective actions.
9. **Administrative Circulars & Official Directives:** Numbered circulars/directives, issuing authority references, effective dates, applicability, distribution (`MOD-13`), supersession, withdrawal, and archival.
10. **Institutional Governance Reporting:** Role- and confidentiality-scoped operational metrics exported to `MOD-18`.
11. **Governance Document & Evidence References:** Immutable references (`GovernanceDocumentReference`) to the `MOD-19` encrypted object vault with classification and retention metadata.

## 5. Out-of-Scope Items

1. **Identity & Authentication Store (`MOD-01`, `MOD-19`):** `MOD-17` never stores user passwords, MFA tokens, or master identity profiles.
2. **Financial Accounting & Payment Execution (`MOD-05`):** `MOD-17` validates administrative/governance approval authorities but never posts financial ledger entries or executes disbursements.
3. **Central Notification Delivery (`MOD-13`):** `MOD-17` emits canonical notification events to `MOD-13` and never operates direct SMTP/SMS/push gateways.
4. **Campus Event & Room Booking Engine (`MOD-14`, `MOD-10`):** `MOD-17` governs formal meeting agendas, confidentiality, minutes, and resolutions; it references `MOD-14` for shared calendar/event logistics rather than duplicating an event engine.
5. **Central Analytics & BI Platform (`MOD-18`):** `MOD-17` defines governance metrics and emits verified operational snapshots to `MOD-18`.
6. **Competing Audit or Document Storage Systems (`MOD-19`):** `MOD-17` integrates with `MOD-19`'s central audit trail and encrypted document vault rather than building parallel infrastructure.
7. **Legal Advice or Autonomous Statutory Adjudication:** `MOD-17` tracks governance records and compliance evidence; it does not render legal opinions or automatically declare statutory compliance.
8. **UI/UX Visual Design & Frontend Code:** No mockups, visual designs, color palettes, typography systems, HTML, CSS, or JavaScript are included.

## 6. Repository and Architecture Context

Repository inspection across Foundation `v1.0.0`, `MASTER_SRS.md` (`FR-ADMIN-001`), `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`, and `MOD-02`–`MOD-16` confirms:
1. **Modular Monolith & Schema Isolation:** `MOD-17` runs as `app/modules/governance_administration/` owning the PostgreSQL `governance` schema with SQLite 3 Termux local test parity.
2. **Cross-Module Authority Anchor:** Prior modules (`MOD-03`–`MOD-16`) already reference `MOD-17` for institutional governance authorities, approval scopes, university-wide broadcast authorization (`MOD-13` `FR-NTF-080`), MoU/policy references (`MOD-15`, `MOD-16`), and disciplinary/compliance holds.
3. **Public Institutional Evidence (`SRC-GOV-001`, `SRC-GOV-002`):** Public MSUB portals confirm the existence of public navigation categories for Authorities and Governing Bodies, Administrative Sections, IQAC (established 2007), NAAC/NIRF/AISHE quality reporting, Circulars, and RTI Act disclosures. Internal statutes, committee compositions, delegation limits, and decision rules are **not** assumed or hardcoded (`ORQ-GOV-001`–`012`).
4. **Historical Numbering Note (`ASM-GOV-02`, `ORQ-GOV-012`):** `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (WP-001) earlier listed Governance at `MOD-16` and Identity at `MOD-17`; per canonical `MOD-01`–`MOD-17` architecture, `MOD-01` owns Foundation/Identity, `MOD-16` owns Alumni & Placement, and `MOD-17` owns **Governance & Institutional Administration**. Existing files remain unmodified.

## 7. Stakeholders and Actors

| Stakeholder Group | Roles (`RL-G*`) | Key Responsibilities |
| :--- | :--- | :--- |
| **Institutional Governance & Executive Leadership** | `RL-G01`, `RL-G02`, `RL-G03`, `RL-G12` | Configure governance structures, approve policies/resolutions/delegations, exercise formal institutional authority. |
| **Policy & Compliance Stewards** | `RL-G04`, `RL-G05`, `RL-G11` | Draft, review, maintain policy versions, track compliance obligations, exceptions, and corrective actions. |
| **Committees & Boards** | `RL-G06`, `RL-G07`, `RL-G08` | Manage agendas, attendance, confidential deliberations, draft/approved minutes, and formal resolutions. |
| **Administrative & Departmental Officers** | `RL-G09`, `RL-G10` | Submit administrative requests, distribute circulars, execute assigned resolution actions and department compliance. |
| **Oversight, Audit & Technical Ops** | `RL-G13`, `RL-G14`, `RL-G15` | Independent audit inspection (`RL-G13`), read-only viewing (`RL-G14`), technical system maintenance (`RL-G15`, zero governance approval power). |

## 8. Terminology and Definitions

- **Governance Authority:** A formally registered institutional office or role-holder position configured in `MOD-17` with explicit decision scope and configurable limits (e.g., configurable office code, never hardcoded to an unverified person).
- **Delegation of Authority:** A time-bound, scope-bounded, approved transfer of specified administrative approval powers from a primary `GovernanceAuthority` holder to a delegate, instantly invalidated upon expiry or revocation.
- **Draft vs. Approved Minutes:** `DRAFT` minutes are working records under review; only `APPROVED` minutes (signed off by the authorized chairperson/committee) constitute official governance records and may never be silently overwritten.
- **Resolution:** A uniquely numbered formal decision adopted by a `GovernanceBody` or `Committee`, linked to approved minutes and tracked through implementation.

## 9. Governance Module Overview

`MOD-17` consists of seven cohesive internal domain components:
1. **Structure & Authority Engine** (`GovernanceStructure`, `GovernanceBody`, `GovernanceAuthority`, `AuthorityAssignment`, `AuthorityDelegation`).
2. **Policy Registry & Versioning Engine** (`GovernancePolicy`, `PolicyVersion`, `PolicyReview`, `PolicyApproval`, `PolicyApplicability`).
3. **Committee & Tenure Manager** (`Committee`, `CommitteeMandate`, `CommitteeMembership`, `CommitteeAppointment`, `CommitteeTenure`).
4. **Meetings, Minutes & Resolutions Engine** (`GovernanceMeeting`, `MeetingAgenda`, `AgendaItem`, `MeetingMinutes`, `GovernanceResolution`, `ResolutionImplementation`).
5. **Configurable Approval Workflow Engine** (`AdministrativeRequest`, `ApprovalWorkflow`, `ApprovalWorkflowStage`, `ApprovalInstance`, `ApprovalDecision`).
6. **Compliance & Circulars Registry** (`ComplianceObligation`, `ComplianceEvidenceReference`, `ComplianceException`, `CorrectiveAction`, `AdministrativeCircular`).
7. **Vault Reference, Analytics & Audit Adapter** (`GovernanceDocumentReference`, `GovernanceAuditReference`, `MOD-13`/`MOD-14`/`MOD-18`/`MOD-19` connectors).

## 10. Functional Domains

| Domain | Namespace | Scope Summary |
| :--- | :--- | :--- |
| **A. Institutional Governance Framework** | `FR-GOV` | Configurable hierarchy, governance bodies, authority mapping, effective-dated structure versioning. |
| **B. Policy & Regulation Management** | `FR-POL` | 7-state lifecycle, version control, amendments, supersession, withdrawal, archival, applicability, acknowledgements. |
| **C. Committee & Board Management** | `FR-COM` | Configurable committees, mandates, chair/secretary roles, appointments, tenure expiry, replacement, dissolution. |
| **D. Delegation of Authority** | `FR-AUTH` | Authority registry, scoped/temporary delegation, configurable limits, conflict detection, approval, expiry, revocation. |
| **E. Meeting & Agenda Governance** | `FR-MEET` | Meetings, agenda items, review/circulation, confidentiality, participants, attendance, `MOD-14` event linkage. |
| **F. Minutes, Resolutions & Decisions** | `FR-RESO` | Draft vs. approved minutes, unique resolution numbering, 9-state decision lifecycle, actions, implementation, amendment/cancellation. |
| **G. Administrative Workflow & Approvals** | `FR-APP` | Configurable sequential/conditional/parallel/delegated templates, SLAs, escalations, rejections, withdrawals, evidence. |
| **H. Compliance & Governance Obligations** | `FR-COMP` | 4-tier evidence classification, responsible depts, due dates, review cycles, evidence refs, exceptions, corrective actions. |
| **I. Circulars, Documents & Reporting** | `FR-CIRC` | Numbered circulars/directives, supersession/archival, `MOD-19` document vault refs, `MOD-18` governance metrics. |

## 11. Functional Requirements (`100` Individually Testable Requirements)

*(Note: Requirement namespace `FR-RESO-001`–`010` is used for Resolutions to maintain global uniqueness alongside `MASTER_SRS.md` `FR-RES-001` Research & Innovation. Every requirement specifies all 12 required attributes.)*

### 11.1 Institutional Governance Framework (`FR-GOV-001`–`FR-GOV-010`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-GOV-001`** Register Governance Structure | Create a versioned `GovernanceStructure` defining an institutional hierarchy configuration with effective start/end dates without hardcoding unverified MSUB organs. | `RL-G01`; authenticated admin. | Structure saved (`DRAFT`); `BR-GOV-001`. | `Must`; Deps: `MOD-01`; AC: Structure code unique per version. | `409` duplicate structure version; `422` invalid date range. |
| **`FR-GOV-002`** Register Governance Bodies | Create configurable `GovernanceBody` records linked to a `GovernanceStructure` with parent-child hierarchy, mandate summary, and statutory/advisory classification. | `RL-G01`, `RL-G02`; existing structure. | Body persisted; acyclic parent hierarchy validated (`BR-GOV-002`). | `Must`; Deps: `FR-GOV-001`; AC: Cyclic parent link rejected (`422`). | `422` circular hierarchy detected. |
| **`FR-GOV-003`** Register Institutional Authorities | Define `GovernanceAuthority` records (office title, authority code, decision domain, configurable scope) linked to a `GovernanceBody` or `MOD-08` organizational unit. | `RL-G01`, `RL-G02`; active structure & `MOD-08` ref. | Authority registered without binding to unverified real individuals. | `Must`; Deps: `MOD-08`; AC: Unique `authority_code` enforced. | `409` duplicate `authority_code`. |
| **`FR-GOV-004`** Assign Authority Holder | Assign an authenticated internal principal (`MOD-01`/`MOD-07`) to a `GovernanceAuthority` via effective-dated `AuthorityAssignment` with appointment reference. | `RL-G01`, `RL-G03`; active authority. | Assignment persisted; previous overlapping primary holder closed or flagged. | `Must`; Deps: `MOD-01`, `MOD-07`; AC: Effective date window validated. | `409` conflicting exclusive primary assignment. |
| **`FR-GOV-005`** Map Institutional Decision Responsibilities | Map decision categories (policy, committee, delegation, circular, compliance) to responsible `GovernanceBody` / `GovernanceAuthority` codes in a versioned responsibility matrix. | `RL-G01`, `RL-G02`; active bodies/authorities. | Matrix queryable by approval engine (`FR-APP-001`). | `Must`; Deps: `FR-GOV-002`, `FR-GOV-003`; AC: Every decision category resolves deterministically. | `422` referencing inactive authority. |
| **`FR-GOV-006`** Version Governance Structure | Create a new effective-dated version of `GovernanceStructure` when institutional reorganization occurs, preserving prior versions immutably for historical audit. | `RL-G01`, `RL-G02`; active structure. | Prior version marked `SUPERSEDED`; historical approvals retain original authority context. | `Must`; Deps: `FR-GOV-001`; AC: Zero mutation of superseded structure versions. | `409` editing a published historical version. |
| **`FR-GOV-007`** Activate Governance Structure | Require `RL-G03` (Authorised Institutional Authority) approval to activate a `DRAFT` `GovernanceStructure` (`DRAFT -> ACTIVE`). | `RL-G03`; `DRAFT` structure. | Structure activated; `SoD-GOV-01` enforced; `MOD-13` notifies admins. | `Must`; Deps: `FR-GOV-001`; AC: `RL-G15` (SysAdmin) blocked (`403`). | `403` unauthorized role; `409` self-approval. |
| **`FR-GOV-008`** Query Effective Authority at Timestamp | Provide a point-in-time query resolving which `GovernanceAuthority` holder or active delegate held valid authority at a given UTC timestamp. | System / `RL-G13`, `MOD-05`–`MOD-16`; valid authority code. | Deterministic authority proof returned for approvals and audits. | `Must`; Deps: `FR-GOV-004`, `FR-AUTH-001`; AC: Accurate historical lookup across transitions. | `404` no authority active at timestamp. |
| **`FR-GOV-009`** Governance Reference Directory | Expose a read-only directory of active `GovernanceBody` and non-confidential `GovernanceAuthority` definitions to authorized MSU DI modules. | `RL-G14`, internal services; authenticated. | Returns active structure metadata; excludes confidential notes. | `Should`; Deps: `FR-GOV-007`; AC: Draft structures hidden from general viewers. | `403` unauthorized caller. |
| **`FR-GOV-010`** Historical Change Audit Trail | Record every governance structure, body, and authority change in `GovernanceAuditReference` streamed to `MOD-19`. | System; any governance mutation. | Immutable before/after hash logged in `MOD-19`. | `Must`; Deps: `MOD-19`; AC: 100% of structural changes traceable. | Audit failure rolls back transaction. |

### 11.2 Policy & Regulation Management (`FR-POL-001`–`FR-POL-014`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-POL-001`** Register Governance Policy | Create a `GovernancePolicy` record (`DRAFT`) with unique policy code, title, classification (`STATUTORY_REF`, `ACADEMIC`, `ADMINISTRATIVE`, `FINANCIAL_GOV`, `IT_SECURITY`, `STUDENT_WELFARE`), and designated `Policy Owner` (`RL-G04`). | `RL-G04`, `RL-G01`; authenticated. | Policy created (`DRAFT`); uploaded files are **never** auto-approved (`BR-POL-001`). | `Must`; Deps: `MOD-01`; AC: Unique `policy_code` enforced. | `409` duplicate `policy_code`. |
| **`FR-POL-002`** Author Policy Version Draft | Create an initial or amended `PolicyVersion` (`v1.0`, `v1.1`, `v2.0`) with structured summary, rationale, and `GovernanceDocumentReference` (`MOD-19` vault). | `RL-G04`; policy in `DRAFT` or `PUBLISHED` (for new amendment). | Immutable draft version created; prior published version untouched (`BR-POL-002`). | `Must`; Deps: `FR-POL-001`, `MOD-19`; AC: SHA-256 checksum required on doc ref. | `422` invalid version format or missing checksum. |
| **`FR-POL-003`** Define Policy Applicability Mapping | Map `PolicyApplicability` to target `MOD-08` departments, faculties, roles, or `INSTITUTION_WIDE` scope, plus mandatory acknowledgement flag. | `RL-G04`, `RL-G01`; existing policy version. | Applicability rows saved for discovery and acknowledgement tracking. | `Must`; Deps: `MOD-08`; AC: Invalid `org_unit_id` rejected (`422`). | `422` unknown department ID. |
| **`FR-POL-004`** Submit Policy for Review | Transition `PolicyVersion` from `DRAFT` to `UNDER_REVIEW`, locking draft edits and assigning one or more independent `RL-G05` (Policy Reviewer) actors. | `RL-G04`; complete `DRAFT` version. | Version locked (`UNDER_REVIEW`); `SoD-GOV-01` blocks author as sole reviewer; `MOD-13` alerts reviewers. | `Must`; Deps: `FR-POL-002`, `MOD-13`; AC: Draft text immutable once `UNDER_REVIEW`. | `409` incomplete metadata or `SoD` conflict. |
| **`FR-POL-005`** Record Policy Review | Allow assigned `RL-G05` reviewers to record structured `PolicyReview` entries (compliance alignment notes, comments, recommendation: `ENDORSE`/`REQUEST_CHANGES`/`REJECT`). | `RL-G05`; version `UNDER_REVIEW`. | Review persisted; `REQUEST_CHANGES` returns draft to `RL-G04` as next draft revision. | `Must`; Deps: `FR-POL-004`; AC: Unassigned reviewer blocked (`403`). | `403` unassigned reviewer; `409` wrong state. |
| **`FR-POL-006`** Formal Policy Approval | Allow `RL-G03` / `RL-G12` (Approval Authority) to record `PolicyApproval` (`UNDER_REVIEW -> APPROVED`) with authority reference, resolution link, and effective date. | `RL-G03`, `RL-G12`; review complete. | `PolicyApproval` persisted (`SoD-GOV-01`); approved content permanently immutable (`BR-POL-003`). | `Must`; Deps: `FR-POL-005`, `FR-AUTH-008`; AC: Author/reviewer cannot self-approve (`409`). | `403` invalid authority; `409` `SoD` violation. |
| **`FR-POL-007`** Publish Approved Policy | Transition an `APPROVED` `PolicyVersion` to `PUBLISHED` on or after its effective date, making it discoverable to applicable stakeholders and notifying via `MOD-13`. | `RL-G01`, `RL-G03`; `APPROVED` version. | Policy `PUBLISHED`; unauthorized publication of `DRAFT`/`UNDER_REVIEW` hard-blocked (`409`). | `Must`; Deps: `FR-POL-006`, `MOD-13`; AC: Zero `DRAFT` policies visible in public/staff policy search. | `409` publishing unapproved policy (`GOV_UNAPPROVED_PUBLISH`). |
| **`FR-POL-008`** Policy Effective, Review & Expiry Dates | Track `effective_from`, `next_review_date`, and optional `expiry_date` on `PolicyVersion`; emit review reminders via `MOD-13` 60/30 days before `next_review_date`. | System / `RL-G04`; `PUBLISHED` policy. | Automated review alerts queued; overdue reviews flagged in `MET-GOV-02`. | `Must`; Deps: `MOD-13`; AC: `expiry_date >= effective_from` enforced. | `422` invalid date ordering. |
| **`FR-POL-009`** Policy Amendment Workflow | Require any material change to a `PUBLISHED` policy to create a new `PolicyVersion` (`DRAFT`) that completes full review and approval (`FR-POL-004`–`007`). | `RL-G04`; `PUBLISHED` policy. | Original `PUBLISHED` version untouched until new version publishes (`BR-POL-002`). | `Must`; Deps: `FR-POL-002`; AC: Direct `PATCH` on approved version text returns `409`. | `409` (`GOV_IMMUTABLE_RECORD`). |
| **`FR-POL-010`** Policy Supersession | When a new `PolicyVersion` (or replacement policy) reaches `PUBLISHED`, atomically transition the replaced version to `SUPERSEDED` with `superseded_by_version_id`. | System / `RL-G01`; replacement `PUBLISHED`. | Bidirectional lineage (`supersedes` / `superseded_by`) preserved immutably (`BR-POL-004`). | `Must`; Deps: `FR-POL-007`; AC: Prior version remains readable as historical record. | `409` superseding non-published version. |
| **`FR-POL-011`** Policy Withdrawal | Allow `RL-G03` / `RL-G12` to withdraw a `PUBLISHED` policy (`PUBLISHED -> WITHDRAWN`) with mandatory resolution/authority rationale and `MOD-13` broadcast. | `RL-G03`, `RL-G12`; `PUBLISHED` policy. | Policy marked `WITHDRAWN` with effective withdrawal timestamp; never hard-deleted. | `Must`; Deps: `FR-POL-007`, `MOD-13`; AC: Withdrawal reason mandatory (`422`). | `422` missing rationale; `403` unauthorized role. |
| **`FR-POL-012`** Policy Archival | Transition `SUPERSEDED` or `WITHDRAWN` policies to `ARCHIVED` per ISO 15489 retention schedule (`SRC-GOV-005`), preserving full read-only audit history. | `RL-G01`; `SUPERSEDED`/`WITHDRAWN`. | Record marked `ARCHIVED`; excluded from active policy search by default. | `Should`; Deps: `FR-POL-010`, `FR-POL-011`; AC: Archival cannot delete version history. | `409` archiving an active `PUBLISHED` policy. |
| **`FR-POL-013`** Policy Search & Discovery | Provide paginated, filtered search across `PUBLISHED` policies by classification, `MOD-08` department applicability, effective date, and keyword, strictly respecting confidentiality. | All authenticated roles; valid JWT. | Returns active `PUBLISHED` policies (historical versions only if `include_history=true` and authorized). | `Must`; Deps: `FR-POL-007`; AC: `DRAFT` and `CONFIDENTIAL` policies hidden from unauthorized callers. | `403` confidential policy probe. |
| **`FR-POL-014`** Policy Acknowledgement Tracking | Record timestamped user acknowledgements for policies marked `requires_acknowledgement = true` and expose completion rates per department (`MOD-08`). | Target roles / `RL-G04`, `RL-G11`; `PUBLISHED` policy. | Immutable acknowledgement row per `(policy_version_id, principal_id)`. | `Should`; Deps: `FR-POL-003`, `MOD-01`; AC: Duplicate acknowledgement idempotent. | `409` acknowledging unpublished policy. |

### 11.3 Committee & Board Management (`FR-COM-001`–`FR-COM-012`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-COM-001`** Register Committee or Board | Create a configurable `Committee` (`PROPOSED` / `ACTIVE`) with unique code, category (`STATUTORY_REF`, `STANDING`, `ADHOC`, `ADVISORY`, `INQUIRY`), parent `GovernanceBody`, and confidentiality tier. | `RL-G01`, `RL-G02`; active governance structure. | Committee created without assuming unverified MSUB committee names (`BR-GOV-003`). | `Must`; Deps: `FR-GOV-002`; AC: Unique `committee_code` enforced. | `409` duplicate code. |
| **`FR-COM-002`** Define Committee Mandate | Attach versioned `CommitteeMandate` specifying objectives, terms of reference, quorum rule (configurable), authority references, and constitution approval link. | `RL-G01`, `RL-G03`; existing committee. | Mandate versioned and linked to constitution approval (`FR-APP-001`). | `Must`; Deps: `FR-COM-001`; AC: Quorum threshold > 0 validated. | `422` invalid quorum rule. |
| **`FR-COM-003`** Appoint Committee Members | Create `CommitteeMembership` and `CommitteeAppointment` records linking `MOD-01`/`MOD-07` principals (or external experts) with role (`CHAIRPERSON`, `SECRETARY`, `MEMBER`, `EX_OFFICIO`, `INVITEE`) and appointment order ref. | `RL-G01`, `RL-G03`; `ACTIVE` committee. | Appointment persisted with `CommitteeTenure` start/end dates; `MOD-13` notifies appointee. | `Must`; Deps: `MOD-01`, `MOD-07`, `MOD-13`; AC: Duplicate active membership for same role blocked (`409`). | `409` duplicate active appointment; `422` invalid dates. |
| **`FR-COM-004`** Assign Chairperson & Secretary | Enforce designated `CHAIRPERSON` (`RL-G06`) and `SECRETARY` (`RL-G07`) assignments per active committee with effective dates and quorum/agenda permissions. | `RL-G01`, `RL-G03`; active committee. | Role permissions scoped strictly to assigned `committee_id`. | `Must`; Deps: `FR-COM-003`; AC: Chairperson/secretary from Committee A blocked from Committee B (`403`). | `409` overlapping exclusive chairperson tenure. |
| **`FR-COM-005`** Track Committee Membership Tenure | Record `CommitteeTenure` (`start_date`, `end_date`, `extension_count`, `status`) and emit automated expiry reminders via `MOD-13` 30 days prior to `end_date`. | System / `RL-G01`; active membership. | Automated transition to `EXPIRED` upon `end_date` lapse (`BR-GOV-004`). | `Must`; Deps: `FR-COM-003`, `MOD-13`; AC: Expired member loses voting/agenda edit rights automatically. | `409` expired member attempting committee action. |
| **`FR-COM-006`** Replace Committee Member | Execute audited member replacement (resignation, transfer, expiry) closing outgoing `CommitteeTenure` with `ended_reason` and appointing successor while preserving history. | `RL-G01`, `RL-G03`; existing member. | Outgoing member marked `REPLACED`/`RESIGNED` (never deleted); successor active. | `Must`; Deps: `FR-COM-003`; AC: Historical meeting attendance retains outgoing member intact. | `422` missing replacement rationale. |
| **`FR-COM-007`** Committee Status Lifecycle | Enforce `Committee.status` transitions: `PROPOSED -> ACTIVE -> SUSPENDED -> DISSOLVED -> ARCHIVED` with mandatory authority reference on activation or dissolution. | `RL-G01`, `RL-G03`; existing committee. | `DISSOLVED`/`ARCHIVED` blocks new meetings while preserving historical minutes/resolutions. | `Must`; Deps: `FR-COM-001`; AC: Illegal transition returns `409`. | `409` scheduling meeting on `DISSOLVED` committee. |
| **`FR-COM-008`** Link Committee Authority References | Bind a `Committee` to its authorized `GovernanceAuthority` scope codes so resolution and approval workflows validate committee jurisdiction automatically. | `RL-G01`; active committee & authority. | Jurisdiction verified before resolution adoption. | `Must`; Deps: `FR-GOV-003`; AC: Out-of-scope authority binding rejected (`422`). | `422` invalid authority reference. |
| **`FR-COM-009`** Committee Meeting & Decision Index | Provide committee-scoped views of all `GovernanceMeeting` and `GovernanceResolution` records linked to a `committee_id` respecting confidentiality rules. | `RL-G06`–`RL-G08`, `RL-G01`, `RL-G13`; committee scope. | Returns chronological meetings, attendance, and resolutions. | `Must`; Deps: `FR-MEET-001`, `FR-RESO-001`; AC: Non-members blocked from confidential committees (`403`). | `403` BOLA violation. |
| **`FR-COM-010`** Committee Activity Reporting | Compute committee meeting frequency, quorum attainment rate, open vs. completed resolutions, and upcoming tenure expiries for `MOD-18`. | `RL-G01`, `RL-G02`, `MOD-18`; reporting period. | Confidentiality-filtered `MET-GOV-04`/`05` metrics generated. | `Should`; Deps: `MOD-18`; AC: Zero confidential agenda text in analytics. | `200` empty metrics if no meetings. |
| **`FR-COM-011`** Committee Dissolution & Archival | Dissolve an ad-hoc or retired committee (`ACTIVE -> DISSOLVED -> ARCHIVED`) after verifying all open action items are reassigned or formally closed. | `RL-G03`, `RL-G01`; `ACTIVE` committee. | All active memberships ended; records archived read-only. | `Should`; Deps: `FR-COM-007`; AC: Dissolution blocked (`409`) if unresolved mandatory actions remain un-reassigned. | `409` open unassigned actions. |
| **`FR-COM-012`** Conflict-of-Interest Recusal Marker | Allow recording member conflict-of-interest recusal on specific agenda items or resolutions, excluding the recused member from voting/approval on that item. | `RL-G06`, `RL-G07`, `RL-G08`; active agenda/decision. | Recusal persisted immutably; approval guard blocks recused member (`SoD-GOV-02`). | `Must`; Deps: `FR-MEET-002`; AC: Recused member vote/approval returns `409`. | `409` (`GOV_CONFLICT_OF_INTEREST`). |

### 11.4 Delegation of Authority Management (`FR-AUTH-001`–`FR-AUTH-010`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-AUTH-001`** Create Authority Delegation | Allow a primary `GovernanceAuthority` holder (`RL-G03`) or `RL-G01` to initiate an `AuthorityDelegation` specifying delegator, delegate (`MOD-01`/`MOD-07`), scope, configurable limits, and effective/expiry dates. | `RL-G03`, `RL-G01`; active primary assignment. | Delegation created (`DRAFT`/`PENDING_APPROVAL`); zero hardcoded monetary limits (`BR-AUTH-001`). | `Must`; Deps: `FR-GOV-004`; AC: `expiry_at > effective_from` required. | `422` invalid dates or delegating powers not held by delegator. |
| **`FR-AUTH-002`** Scope & Limit Parameterization | Support configurable scope filters (module code, `MOD-08` department IDs, workflow types, optional numeric ceiling `NUMERIC(14,2)`) validated against the delegator's own authority ceiling. | System / `RL-G01`; `FR-AUTH-001`. | Delegate can never exceed delegator's authority (`BR-AUTH-002`). | `Must`; Deps: `FR-GOV-003`; AC: Excess scope/limit rejected (`422`). | `422` (`GOV_EXCESS_DELEGATION`). |
| **`FR-AUTH-003`** Delegation Conflict & Sub-Delegation Check | Detect overlapping conflicting delegations, circular delegations (`A -> B -> A`), and prohibited sub-delegations (`allow_sub_delegation = false` by default). | System; delegation creation/approval. | Conflicting or cyclic delegations blocked (`409`). | `Must`; Deps: `FR-AUTH-001`; AC: Circular delegation rejected deterministically. | `409` (`GOV_DELEGATION_CONFLICT`). |
| **`FR-AUTH-004`** Delegation Approval Workflow | Require independent `DelegationApproval` by an authorized higher/governance approver (`RL-G03`/`RL-G02`, never the delegate, `SoD-GOV-03`) before activation (`PENDING_APPROVAL -> ACTIVE`). | `RL-G03`, `RL-G02`; `PENDING_APPROVAL`. | Delegation activated; `MOD-13` notifies delegator and delegate. | `Must`; Deps: `FR-AUTH-001`, `MOD-13`; AC: Unapproved delegation grants zero authority. | `409` delegate self-approval; `403` unauthorized approver. |
| **`FR-AUTH-005`** Temporary Acting Delegation | Support short-term acting/leave delegations (`is_temporary = true`) with mandatory `expiry_at` timestamp and automatic reversion upon expiry. | `RL-G03`, `RL-G01`; active authority. | Auto-expires at `expiry_at` with zero manual intervention required. | `Must`; Deps: `FR-AUTH-004`; AC: Expired temporary delegation rejected at runtime (`403`). | `422` temporary delegation without `expiry_at`. |
| **`FR-AUTH-006`** Automatic Delegation Expiry | Automatically evaluate `expiry_at <= now_utc` at both scheduled sweep and real-time authorization checks, transitioning lapsed records to `EXPIRED`. | System; `ACTIVE` delegation. | Lapsed delegation cannot authorize any future approval (`BR-AUTH-004`). | `Must`; Deps: `FR-AUTH-004`; AC: Approval 1 second past `expiry_at` blocked (`403`). | `403` (`GOV_DELEGATION_EXPIRED`). |
| **`FR-AUTH-007`** Immediate Delegation Revocation | Allow delegator (`RL-G03`) or `RL-G02` to revoke an `ACTIVE` delegation (`ACTIVE -> REVOKED`) with mandatory reason; takes effect immediately. | `RL-G03`, `RL-G02`; `ACTIVE` delegation. | Revoked delegation rejected immediately on all subsequent approval checks; historical approvals remain valid. | `Must`; Deps: `FR-AUTH-004`, `MOD-13`; AC: Post-revocation approval blocked (`403`). | `422` missing revocation reason. |
| **`FR-AUTH-008`** Runtime Authority Verification API | Provide an internal verification service validating whether a given `principal_id` holds primary or active delegated authority for a specific action, scope, and limit. | Approval Engine, `MOD-05`–`MOD-16`; request context. | Returns `AUTHORIZED` (with `assignment_id`/`delegation_id` proof) or `DENIED` (with exact code). | `Must`; Deps: `FR-GOV-004`, `FR-AUTH-006`; AC: 100% of approvals capture verified authority proof. | `403` expired, revoked, or out-of-scope authority. |
| **`FR-AUTH-009`** Delegation Audit & History | Maintain immutable historical records of every delegation, approval, modification, expiry, and revocation (`GovernanceAuditReference` -> `MOD-19`). | System; all delegation events. | Complete lineage queryable by `RL-G13` (Internal Auditor). | `Must`; Deps: `MOD-19`; AC: Zero hard deletes on delegations. | Audit failure rolls back write. |
| **`FR-AUTH-010`** Delegation Status Visibility | Expose active, expiring-soon, expired, and revoked delegation registers to `RL-G01`, `RL-G02`, `RL-G03`, and `RL-G13` (`MET-GOV-06`). | `RL-G01`–`RL-G03`, `RL-G13`; authenticated. | Paginated register returned with scope and expiry countdown. | `Should`; Deps: `FR-AUTH-004`; AC: Unauthorized roles denied (`403`). | `403` non-governance viewer. |

### 11.5 Meeting & Agenda Governance (`FR-MEET-001`–`FR-MEET-010`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-MEET-001`** Register Governance Meeting | Create a `GovernanceMeeting` (`SCHEDULED`) linked to a `Committee` or `GovernanceBody`, specifying category (`REGULAR`, `SPECIAL`, `EMERGENCY`), authority ref, UTC schedule, and confidentiality tier. | `RL-G06`, `RL-G07`; `ACTIVE` committee. | Meeting saved (`SCHEDULED`); optionally creates/links `mod14_event_id` for shared calendar logistics (`BR-GOV-005`). | `Must`; Deps: `FR-COM-001`, `MOD-14`; AC: Cannot schedule on `DISSOLVED` committee (`409`). | `409` dissolved committee; `422` invalid time range. |
| **`FR-MEET-002`** Prepare & Manage Meeting Agenda | Create a versioned `MeetingAgenda` (`DRAFT`) containing ordered `AgendaItem` entries (item code, title, presenter ref, supporting `GovernanceDocumentReference`, confidentiality flag). | `RL-G07`; `SCHEDULED` meeting. | Agenda saved (`DRAFT`); confidential items tagged `CONFIDENTIAL_COMMITTEE`. | `Must`; Deps: `FR-MEET-001`, `MOD-19`; AC: Item sequence numbers unique per agenda. | `409` duplicate item code; `403` non-secretary edit. |
| **`FR-MEET-003`** Agenda Review & Chairperson Approval | Require `RL-G06` (Committee Chairperson) to review and approve `MeetingAgenda` (`DRAFT -> APPROVED`) before circulation. | `RL-G06`; `DRAFT` agenda. | Agenda locked (`APPROVED`); amendments post-approval require versioned addendum. | `Must`; Deps: `FR-MEET-002`; AC: Secretary cannot self-approve agenda (`SoD-GOV-04`). | `403` non-chairperson; `409` already circulated. |
| **`FR-MEET-004`** Agenda Circulation (`MOD-13`) | Circulate an `APPROVED` agenda to registered `MeetingParticipant` members via `MOD-13` (metadata-only alerts for confidential agendas, never leaking confidential attachments in email bodies). | `RL-G07`; `APPROVED` agenda. | Agenda -> `CIRCULATED`; circulation timestamp recorded. | `Must`; Deps: `FR-MEET-003`, `MOD-13`; AC: Unapproved agenda cannot be circulated (`409`). | `409` circulating `DRAFT` agenda. |
| **`FR-MEET-005`** Manage Meeting Participants & Invitees | Populate `MeetingParticipant` from active `CommitteeMembership` plus authorized special invitees (with item-level access restriction for confidential items). | `RL-G07`, `RL-G06`; `SCHEDULED` meeting. | Participant list saved; expired members excluded automatically. | `Must`; Deps: `FR-COM-005`; AC: Invitees see only permitted non-confidential items. | `409` adding expired committee member as voting member. |
| **`FR-MEET-006`** Record Meeting Attendance & Quorum | Record `MeetingAttendance` (`PRESENT`, `ABSENT`, `EXCUSED`, `VIRTUAL`) and compute quorum attainment against `CommitteeMandate.quorum_rule`. | `RL-G07`, `RL-G06`; meeting `IN_PROGRESS`/`CONCLUDED`. | Quorum status (`MET`/`NOT_MET`) persisted; resolutions require quorum met unless emergency rule configured. | `Must`; Deps: `FR-COM-002`, `FR-MEET-005`; AC: Duplicate attendance row per participant rejected (`409`). | `409` adopting formal resolution when quorum not met. |
| **`FR-MEET-007`** Meeting Status Lifecycle | Enforce `GovernanceMeeting.status`: `SCHEDULED -> IN_PROGRESS -> CONCLUDED -> MINUTES_APPROVED -> ARCHIVED` (plus `POSTPONED`, `CANCELLED`). | `RL-G06`, `RL-G07`; existing meeting. | Cancelled/postponed meetings notify participants via `MOD-13`. | `Must`; Deps: `FR-MEET-001`, `MOD-13`; AC: Illegal transition returns `409`. | `409` invalid state transition. |
| **`FR-MEET-008`** Confidential Agenda Isolation | Enforce strict row-level access on `CONFIDENTIAL_COMMITTEE` meetings and agenda items so only active committee members, `RL-G03` (where authorized), and `RL-G13` (audit metadata) may view them. | System; all meeting/agenda read routes. | Non-members and `RL-G15` (SysAdmin) receive `403` + audit alert. | `Must`; Deps: `MOD-19`; AC: Zero confidential item leakage in search or `MOD-14` refs. | `403` (`GOV_CONFIDENTIAL_DENIED`). |
| **`FR-MEET-009`** Meeting Outcome Summary | Record structured meeting outcome metadata (items resolved, items deferred, total resolutions adopted) linked to `MeetingMinutes`. | `RL-G07`, `RL-G06`; `CONCLUDED` meeting. | Summary linked to meeting and feeds `MET-GOV-04`. | `Should`; Deps: `FR-MEET-007`; AC: Deferred items carry forward cleanly to next agenda. | `409` recording outcomes before meeting starts. |
| **`FR-MEET-010`** Shared Event Integration (`MOD-14`) | Sync non-confidential meeting schedule pointers (`mod14_event_id`) with `MOD-14` when shared calendar visibility is enabled, never duplicating `MOD-14` event registration engines. | System / `RL-G07`; non-confidential meeting. | `mod14_event_id` stored; confidential meetings remain strictly inside `MOD-17`. | `Should`; Deps: `MOD-14`; AC: Confidential meetings never pushed to `MOD-14`. | `503` `MOD-14` outage queued without blocking meeting creation. |

### 11.6 Minutes, Resolutions & Decisions (`FR-RESO-001`–`FR-RESO-010`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-RESO-001`** Register Draft Meeting Minutes | Allow `RL-G07` (Secretary) to draft `MeetingMinutes` (`DRAFT`) linked to a `CONCLUDED` meeting with deliberations summary, attendance reference, and `GovernanceDocumentReference`. | `RL-G07`; `CONCLUDED` meeting. | Minutes saved (`DRAFT`); clearly watermarked/tagged `DRAFT` (never publishable as official minutes, `BR-GOV-006`). | `Must`; Deps: `FR-MEET-007`; AC: Draft minutes cannot be published (`409`). | `409` drafting minutes for `CANCELLED` meeting. |
| **`FR-RESO-002`** Review & Approve Meeting Minutes | Route `MeetingMinutes` (`DRAFT -> UNDER_REVIEW -> APPROVED`) for `RL-G06` (Chairperson) / committee sign-off (`MinutesApproval`), locking approved minutes permanently read-only. | `RL-G06`; `MeetingMinutes` `UNDER_REVIEW`. | `MinutesApproval` recorded (`SoD-GOV-04`); approved minutes immutable (`BR-POL-003`). | `Must`; Deps: `FR-RESO-001`; AC: Editing `APPROVED` minutes returns `409` (`GOV_IMMUTABLE_RECORD`). | `403` non-chairperson; `409` silent overwrite attempt. |
| **`FR-RESO-003`** Create Governance Resolution | Register a `GovernanceResolution` (`DRAFT`) linked to an agenda item/meeting (or authorized executive decision) with unique sequential `resolution_no` (e.g., `RES-BODY-YYYY-NNNN`), classification, and owner. | `RL-G07`, `RL-G06`, `RL-G03`; active body/meeting. | Resolution persisted (`DRAFT`); `UNIQUE(resolution_no)` enforced. | `Must`; Deps: `FR-MEET-002`; AC: Duplicate `resolution_no` rejected (`409`). | `409` (`GOV_DUPLICATE_RESOLUTION`). |
| **`FR-RESO-004`** Resolution Lifecycle Enforcement | Enforce the 9-state `GovernanceResolution` lifecycle: `DRAFT -> UNDER_REVIEW -> APPROVED -> PUBLISHED -> IN_IMPLEMENTATION -> COMPLETED -> ARCHIVED` (plus `REJECTED`, `CANCELLED`). | System; all resolution transitions. | Proposed decisions (`DRAFT`/`UNDER_REVIEW`) strictly distinguished from formally `APPROVED`/`PUBLISHED` resolutions. | `Must`; Deps: `FR-RESO-003`; AC: Unlisted transition returns `409`. | `409` (`GOV_INVALID_STATE_TRANSITION`). |
| **`FR-RESO-005`** Resolution Formal Approval & Publication | Require authorized body/authority sign-off (`RL-G06`/`RL-G03`) to transition `UNDER_REVIEW -> APPROVED -> PUBLISHED`, setting `effective_date` and notifying owners via `MOD-13`. | `RL-G06`, `RL-G03`; `UNDER_REVIEW` resolution. | Approved resolution locked; `MOD-13` alerts assigned implementers. | `Must`; Deps: `FR-RESO-004`, `MOD-13`; AC: Publishing `DRAFT` resolution blocked (`409`). | `403` unauthorized approver; `409` quorum/SoD failure. |
| **`FR-RESO-006`** Assign Resolution Action Items | Create one or more `ResolutionAction` records assigning implementation owners (`MOD-08` dept / `RL-G09` / `RL-G10`), deliverables, and target completion dates. | `RL-G07`, `RL-G06`, `RL-G02`; `APPROVED`/`PUBLISHED` resolution. | Actions assigned; resolution moves to `IN_IMPLEMENTATION`. | `Must`; Deps: `FR-RESO-005`, `MOD-08`; AC: Target date >= effective date validated. | `422` invalid assignee or past target date. |
| **`FR-RESO-007`** Track Resolution Implementation | Record `ResolutionImplementation` progress updates, evidence references (`GovernanceDocumentReference`), and verified completion sign-off, advancing resolution to `COMPLETED` once all mandatory actions close. | `RL-G09`, `RL-G10`, `RL-G07`; `IN_IMPLEMENTATION`. | Progress tracked transparently; overdue actions flagged (`MET-GOV-10`). | `Must`; Deps: `FR-RESO-006`; AC: Resolution cannot mark `COMPLETED` with open mandatory actions (`409`). | `409` premature completion. |
| **`FR-RESO-008`** Resolution Amendment | Require any modification to an `APPROVED`/`PUBLISHED` resolution to be issued as a new amending `GovernanceResolution` referencing `amends_resolution_id` rather than mutating the original text. | `RL-G06`, `RL-G03`; `PUBLISHED` resolution. | Original resolution preserved verbatim; amendment lineage linked. | `Must`; Deps: `FR-RESO-003`; AC: Direct edit of `APPROVED` resolution blocked (`409`). | `409` (`GOV_IMMUTABLE_RECORD`). |
| **`FR-RESO-009`** Resolution Cancellation | Allow `RL-G03` / authorized governing body to cancel a resolution (`APPROVED`/`PUBLISHED`/`IN_IMPLEMENTATION` -> `CANCELLED`) with formal cancelling authority reference and rationale. | `RL-G03`, `RL-G06`; active resolution. | Cancelled status logged; open actions halted; stakeholders notified via `MOD-13`. | `Must`; Deps: `FR-RESO-005`, `MOD-13`; AC: Cancellation rationale mandatory (`422`). | `422` missing justification. |
| **`FR-RESO-010`** End-to-End Decision Traceability | Link every `GovernanceResolution` bidirectionally to its originating `AgendaItem`, `MeetingMinutes`, `GovernancePolicy`/`AdministrativeCircular`, and `ResolutionImplementation` outcomes. | System; read queries. | Full decision provenance graph returned for governance audits (`RL-G13`). | `Must`; Deps: `FR-RESO-002`, `FR-RESO-007`; AC: Zero orphan approved resolutions. | `404` unknown resolution ID. |

### 11.7 Administrative Workflow & Approvals (`FR-APP-001`–`FR-APP-012`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-APP-001`** Configure Approval Workflow Templates | Allow `RL-G01` / `RL-G02` to define versioned `ApprovalWorkflow` templates and ordered `ApprovalWorkflowStage` definitions without hardcoding a single universal approval chain (`BR-APP-001`). | `RL-G01`, `RL-G02`; active authorities. | Template persisted covering policy approval, committee constitution, membership change, delegation, resolution, proposal review, policy amendment, and report approval. | `Must`; Deps: `FR-GOV-003`; AC: At least 1 valid approver authority per stage. | `422` empty stage list or invalid authority code. |
| **`FR-APP-002`** Support Sequential, Conditional & Parallel Stages | Execute `ApprovalWorkflowStage` routing modes: `SEQUENTIAL` (stage N+1 waits for N), `CONDITIONAL` (evaluated via declarative rule predicates), and `PARALLEL` (`ALL_APPROVE` or `QUORUM_APPROVE`). | System; active `ApprovalInstance`. | Deterministic stage activation respecting all predicates and quorum rules. | `Must`; Deps: `FR-APP-001`; AC: Parallel quorum advances strictly upon threshold attainment. | `409` conflicting stage state. |
| **`FR-APP-003`** Register Administrative Request | Allow `RL-G09`, `RL-G10`, `RL-G04`, or `RL-G07` to submit an `AdministrativeRequest` (`DRAFT -> SUBMITTED`) specifying category, payload reference, urgency, and `GovernanceDocumentReference`. | `RL-G09`, `RL-G10`, `RL-G04`, `RL-G07`; active template. | Request instantiated with bound `ApprovalInstance` pinned to template version (`BR-APP-002`). | `Must`; Deps: `FR-APP-001`; AC: Subsequent template edits do not corrupt in-flight instances. | `422` missing required attachments. |
| **`FR-APP-004`** Record Approval Decision | Allow authorized `RL-G12` / `RL-G03` (or active delegate via `FR-AUTH-008`) to record an immutable `ApprovalDecision` (`APPROVE`, `REJECT`, `RETURN_FOR_REVISION`) with rationale and authority proof. | `RL-G12`, `RL-G03`; active stage assigned. | Decision persisted with `actor_id`, `authority_proof_id`, `decided_at`; advances or terminates workflow. | `Must`; Deps: `FR-AUTH-008`; AC: Captures primary vs. delegated authority explicitly. | `403` invalid/expired delegation; `409` already decided. |
| **`FR-APP-005`** Anti-Self-Approval Control (`SoD-GOV-01`) | Programmatically block any principal from approving an `AdministrativeRequest`, `GovernancePolicy`, or `AuthorityDelegation` that they submitted or authored when independent approval is required. | System; `FR-APP-004`. | Self-approval rejected deterministically with `409` (`GOV_SELF_APPROVAL_BLOCKED`) and audited. | `Must`; Deps: `FR-APP-004`; AC: 100% enforcement across primary and delegated roles. | `409` (`GOV_SELF_APPROVAL_BLOCKED`). |
| **`FR-APP-006`** Delegated Approval Execution | When an active delegate (`FR-AUTH-004`) executes an approval, verify real-time delegation validity, scope, and limits (`FR-AUTH-008`) and record both `delegation_id` and `primary_authority_id`. | Active Delegate (`RL-G12`); `ACTIVE` delegation. | Decision stamped `ACTING_UNDER_DELEGATION` with full traceability. | `Must`; Deps: `FR-AUTH-008`; AC: Revoked or expired delegation fails closed (`403`). | `403` (`GOV_DELEGATION_REVOKED`/`EXPIRED`). |
| **`FR-APP-007`** Rejection & Resubmission | When a stage records `RETURN_FOR_REVISION` or `REJECT`, notify requester via `MOD-13`; allow resubmission only for `RETURN_FOR_REVISION` as an incremented revision preserving full prior decision history. | `RL-G09`/`RL-G04`; `RETURN_FOR_REVISION`. | Resubmitted request restarts from configured stage with immutable prior trail. | `Must`; Deps: `FR-APP-004`, `MOD-13`; AC: `REJECTED` terminal requests cannot be silently reopened. | `409` resubmitting terminal `REJECTED` request. |
| **`FR-APP-008`** Request Withdrawal | Allow requester to withdraw an `AdministrativeRequest` prior to final approval (`DRAFT`/`SUBMITTED`/`IN_APPROVAL` -> `WITHDRAWN`) with mandatory reason. | Requester; pre-final request. | Open stage tasks cancelled; approvers notified via `MOD-13`. | `Must`; Deps: `FR-APP-003`, `MOD-13`; AC: Cannot withdraw already `APPROVED` request (`409`). | `409` withdrawing finalized request. |
| **`FR-APP-009`** Approval Deadlines & Escalation Rules | Enforce per-stage SLA `due_at` deadlines; trigger reminder alerts and optional escalation to configured backup authority via `MOD-13` when overdue (`BR-APP-004`). | System; overdue stage. | Stage marked `OVERDUE`; escalation event logged and notified. | `Must`; Deps: `MOD-13`; AC: Overdue requests reflected in `MET-GOV-09`. | Escalation target conflict routes to `RL-G01`. |
| **`FR-APP-010`** Approval Evidence Integrity | Bind every `ApprovalDecision` to the SHA-256 hash of the approved payload/document version at decision time so post-approval tampering is cryptographically detectable. | System; `FR-APP-004`. | `approved_payload_hash` stored immutably in `ApprovalDecision` and `MOD-19`. | `Must`; Deps: `MOD-19`; AC: Hash mismatch triggers integrity alert. | Integrity error aborts finalization. |
| **`FR-APP-011`** Cross-Module Approval Handoff | Expose a generic approval-status webhook/query contract so `MOD-05`, `MOD-09`, `MOD-10`, `MOD-13`, `MOD-15`, and `MOD-16` can await `MOD-17` institutional sign-off without duplicating workflow engines. | Owning modules; valid request ID. | Standardized `APPROVED`/`REJECTED`/`CANCELLED` callback emitted via outbox. | `Should`; Deps: `MOD-13`; AC: Idempotent callback delivery. | Outbox retry on downstream `503`. |
| **`FR-APP-012`** Approval Queue & Status Tracking | Provide role-scoped pending approval queues, stage timelines, and turnaround tracking for approvers (`RL-G12`/`RL-G03`) and requesters. | Authenticated actors; scoped. | Paginated queue filtered by category, SLA status, and department. | `Must`; Deps: `FR-APP-003`; AC: Approvers see only assigned/delegated items. | `403` cross-scope queue probe. |

### 11.8 Compliance & Governance Obligations (`FR-COMP-001`–`FR-COMP-012`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-COMP-001`** Register Compliance Obligation | Create a `ComplianceObligation` with unique code, title, evidence tier (`VERIFIED_LEGAL_REGULATORY`, `INSTITUTION_PROVIDED`, `PROPOSED_INTERNAL_CONTROL`, `UNVERIFIED_RESEARCH_FINDING`), source reference, responsible `MOD-08` department, owner (`RL-G10`/`RL-G11`), and due date. | `RL-G11`, `RL-G01`; valid `MOD-08` dept. | Obligation persisted (`OPEN`); strict source-tier distinction prevents unverified legal claims (`BR-GOV-007`). | `Must`; Deps: `MOD-08`; AC: Evidence tier mandatory (`422`). | `409` duplicate obligation code; `422` missing source tier. |
| **`FR-COMP-002`** Configure Recurring Review Cycles | Support one-time and recurring compliance cycles (`MONTHLY`, `QUARTERLY`, `SEMI_ANNUAL`, `ANNUAL`, `CUSTOM`) auto-generating next-period review instances upon completion. | `RL-G11`; active obligation. | Next cycle due date computed deterministically. | `Must`; Deps: `FR-COMP-001`; AC: Recurring schedule preserves prior cycle evidence immutably. | `422` invalid cycle interval. |
| **`FR-COMP-003`** Submit Compliance Evidence Reference | Allow responsible department owner (`RL-G10`/`RL-G09`) to attach `ComplianceEvidenceReference` pointing to `MOD-19` vault documents with validity dates and submission notes. | `RL-G10`, `RL-G09`; `OPEN`/`IN_PROGRESS` obligation. | Evidence saved (`PENDING_REVIEW`); obligation moves to `EVIDENCE_SUBMITTED`. | `Must`; Deps: `FR-COMP-001`, `MOD-19`; AC: Zero raw binary stored in SQL. | `422` missing SHA-256 checksum or expired evidence doc. |
| **`FR-COMP-004`** Independent Compliance Review | Allow `RL-G11` (Compliance Officer, independent of submitter, `SoD-GOV-05`) to record `ComplianceReview` (`COMPLIANT`, `NON_COMPLIANT`, `PARTIALLY_COMPLIANT`, `INSUFFICIENT_EVIDENCE`). | `RL-G11`; `EVIDENCE_SUBMITTED`. | Status updated; `COMPLIANT` requires verified evidence ref (`BR-APP-005`). | `Must`; Deps: `FR-COMP-003`; AC: Submitter cannot self-certify compliance (`409`). | `409` `SoD-GOV-05` violation; `422` marking `COMPLIANT` without evidence. |
| **`FR-COMP-005`** Compliance Exception Handling | Allow `RL-G10`/`RL-G11` to file a time-bound `ComplianceException` (waiver/deferral request) requiring `RL-G03` approval, risk justification, compensating control, and mandatory expiry date. | `RL-G10`, `RL-G11`, `RL-G03`; active obligation. | Approved exception moves obligation to `EXCEPTION_GRANTED` until expiry; auto-reverts to `OVERDUE` if unresolved at expiry. | `Must`; Deps: `FR-COMP-001`, `FR-AUTH-008`; AC: Permanent open-ended exceptions prohibited (`422`). | `422` missing expiry date or compensating control. |
| **`FR-COMP-006`** Corrective Action Tracking | Create `CorrectiveAction` (CAPA) records for any `NON_COMPLIANT` or `PARTIALLY_COMPLIANT` review, tracking owner, root cause, target date, and closure verification. | `RL-G11`, `RL-G10`; non-compliant review. | CAPA tracked `OPEN -> IN_PROGRESS -> VERIFIED_CLOSED`; feeds `MET-GOV-13`. | `Must`; Deps: `FR-COMP-004`; AC: Obligation cannot close `COMPLIANT` while critical CAPA open. | `409` closing obligation with open critical CAPA. |
| **`FR-COMP-007`** Overdue Compliance Detection & Escalation | Automatically detect obligations whose `due_date < now_utc` without `COMPLIANT` or `EXCEPTION_GRANTED` status, flagging `OVERDUE` and escalating via `MOD-13` to `RL-G11` and `RL-G02`. | System; daily sweep. | Overdue status set; escalation audit logged. | `Must`; Deps: `MOD-13`; AC: Reflected in `MET-GOV-12`. | Retryable background job. |
| **`FR-COMP-008`** Compliance Evidence Validity Monitoring | Monitor `valid_until` dates on submitted `ComplianceEvidenceReference` items and alert owners 30 days before expiry. | System; active evidence refs. | Expiring evidence triggers renewal workflow via `MOD-13`. | `Should`; Deps: `FR-COMP-003`, `MOD-13`; AC: Expired evidence cannot satisfy new review cycle. | `422` reusing expired evidence. |
| **`FR-COMP-009`** Department Compliance Dashboard Feed | Provide `RL-G10` (Department Admin) with department-scoped compliance obligations, pending evidence, and open CAPAs without exposing other departments' confidential exceptions. | `RL-G10`; scoped to `MOD-08` dept. | Filtered department compliance list returned. | `Must`; Deps: `MOD-08`; AC: Cross-department probe returns `403`. | `403` BOLA violation. |
| **`FR-COMP-010`** Regulatory vs. Internal Control Filter | Support filtering all compliance registers and `MOD-18` reports by `evidence_tier` so unverified research findings or proposed controls are never conflated with statutory mandates. | `RL-G11`, `RL-G02`, `RL-G13`, `MOD-18`; authenticated. | Explicit `evidence_tier` tag returned on every compliance row. | `Must`; Deps: `FR-COMP-001`; AC: Mandatory field in schema & API. | `422` invalid tier filter. |
| **`FR-COMP-011`** Compliance Review History | Preserve immutable historical `ComplianceReview` and `ComplianceEvidenceReference` snapshots across every review cycle for ISO 37301 (`SRC-GOV-004`) audit readiness. | System; all compliance reviews. | Complete multi-year compliance history readable by `RL-G13`. | `Must`; Deps: `MOD-19`; AC: Zero overwrite of historical cycle reviews. | `409` editing closed cycle review. |
| **`FR-COMP-012`** External Audit Readiness Package | Allow `RL-G11` and `RL-G13` to export a signed metadata manifest of verified compliance obligations, evidence checksums, and CAPA closures for a reporting period. | `RL-G11`, `RL-G13`; valid period. | Export logged (`COMPLIANCE_MANIFEST_EXPORTED`) with confidentiality filtering. | `Should`; Deps: `MOD-19`; AC: Excludes unapproved drafts. | `403` unauthorized exporter. |

### 11.9 Circulars, Official Directives, Documents & Reporting (`FR-CIRC-001`–`FR-CIRC-010`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-CIRC-001`** Register Draft Circular or Directive | Allow `RL-G09` or `RL-G01` to draft an `AdministrativeCircular` (`DRAFT`) specifying type (`CIRCULAR`, `DIRECTIVE`, `OFFICE_ORDER`, `NOTIFICATION_REF`), subject, issuing `GovernanceAuthority`, and `CircularVersion`. | `RL-G09`, `RL-G01`; active authority ref. | Draft saved; clearly marked `DRAFT` (never issued with an official publication number until approved, `BR-POL-006`). | `Must`; Deps: `FR-GOV-003`; AC: Drafts invisible to general staff/students. | `422` invalid issuing authority. |
| **`FR-CIRC-002`** Approve & Number Official Circular | Route `AdministrativeCircular` through configured `ApprovalWorkflow`; upon `RL-G03`/`RL-G12` approval, atomically assign unique sequential official `circular_ref_no` (e.g., `CIRC-UNIT-YYYY-NNNN`). | `RL-G03`, `RL-G12`; `UNDER_REVIEW` circular. | Official number minted atomically; approved text locked immutably (`SoD-GOV-01`). | `Must`; Deps: `FR-APP-004`; AC: Zero duplicate official reference numbers. | `409` duplicate ref no or self-approval. |
| **`FR-CIRC-003`** Publish & Distribute Circular (`MOD-13`) | Publish an `APPROVED` circular (`PUBLISHED`) with `effective_date` and department applicability (`MOD-08`), emitting a mandatory/institutional distribution event to `MOD-13` (`FR-NTF-080`). | `RL-G01`, `RL-G03`; `APPROVED` circular. | Circular discoverable by target audience; `MOD-13` handles delivery. | `Must`; Deps: `FR-CIRC-002`, `MOD-13`; AC: Publishing `DRAFT` circular blocked (`409`). | `409` publishing unapproved circular. |
| **`FR-CIRC-004`** Circular Supersession & Withdrawal | Support superseding a published circular with a newer approved `CircularVersion`/`AdministrativeCircular` (`SUPERSEDED`) or formally withdrawing it (`WITHDRAWN`) with authority rationale. | `RL-G03`, `RL-G01`; `PUBLISHED` circular. | Lineage preserved; `MOD-13` emits supersession/withdrawal notice. | `Must`; Deps: `FR-CIRC-003`, `MOD-13`; AC: Original circular remains readable as historical record. | `422` missing withdrawal reason. |
| **`FR-CIRC-005`** Circular Archival | Archive `SUPERSEDED` or `WITHDRAWN` circulars (`ARCHIVED`) per ISO 15489 retention policy without deleting historical reference numbers. | `RL-G01`; `SUPERSEDED`/`WITHDRAWN`. | Archived record read-only. | `Should`; Deps: `FR-CIRC-004`; AC: Reference number remains searchable by `RL-G13`. | `409` archiving active circular. |
| **`FR-CIRC-006`** Controlled Governance Document References | Store `GovernanceDocumentReference` pointing to `MOD-19` encrypted object storage with SHA-256 checksum, MIME/size check, classification (`PUBLIC`, `INTERNAL`, `CONFIDENTIAL_COMMITTEE`, `RESTRICTED_GOVERNANCE`), and retention date. | Authorized roles; `MOD-19` upload. | Zero duplicate document-management engine; short-lived pre-signed URLs enforced on read. | `Must`; Deps: `MOD-19`; AC: Unauthorized download returns `403` + alert. | `403` unauthorized doc read; `422` invalid checksum. |
| **`FR-CIRC-007`** Document Retention & Disposition Guard | Prevent deletion of any `GovernanceDocumentReference` whose retention period has not elapsed or that is linked to an `APPROVED`/`PUBLISHED` policy, minute, resolution, or circular. | System; vault/retention check. | Retention lock enforced per ISO 15489 (`SRC-GOV-005`). | `Must`; Deps: `FR-CIRC-006`; AC: Premature delete attempt returns `409`. | `409` (`GOV_RETENTION_LOCKED`). |
| **`FR-CIRC-008`** Governance Analytics Snapshot Feed (`MOD-18`) | Compute and publish role-safe, confidentiality-filtered governance operational metrics (`MET-GOV-01`–`14`) to `MOD-18` (Central Analytics). | System / `MOD-18`; scheduled sync. | `MOD-18` ingests metrics without receiving confidential committee text. | `Must`; Deps: `MOD-18`; AC: Zero `CONFIDENTIAL_COMMITTEE` bodies in payload. | Outbox retry on `MOD-18` `503`. |
| **`FR-CIRC-009`** Operational Governance Reporting API | Expose filtered operational governance reports (pending approvals, overdue actions, policy reviews, compliance summary) strictly scoped by caller RBAC and department. | `RL-G01`–`RL-G03`, `RL-G10`–`RL-G13`; authenticated. | Accurate real-time operational counts returned. | `Must`; Deps: `FR-APP-012`, `FR-COMP-009`; AC: Department admin sees own department only. | `403` unauthorized report scope. |
| **`FR-CIRC-010`** Controlled Governance Report Export | Allow `RL-G01`, `RL-G02`, `RL-G11`, and `RL-G13` to export authorized governance summaries with mandatory `MOD-19` audit logging and classification watermarking. | `RL-G01`, `RL-G02`, `RL-G11`, `RL-G13`; authorized scope. | Export logged (`GOV_REPORT_EXPORTED`) with actor, scope, and timestamp. | `Should`; Deps: `MOD-19`; AC: `RL-G14`/`RL-G15` blocked from confidential exports (`403`). | `403` unauthorized export; `429` rate limit. |

## 12. Business Rules (`24` Normative Rules)

| Rule ID | Domain | Business Rule Statement |
| :--- | :--- | :--- |
| `BR-GOV-001` | Structure | All institutional governance hierarchies, bodies, and authorities must be data-driven configuration records—never hardcoded unverified MSUB organs. |
| `BR-GOV-002` | Structure | `GovernanceBody` parent-child hierarchies must form a strict acyclic tree (DAG/tree validation). |
| `BR-GOV-003` | Committee | Committees may only conduct official meetings and adopt resolutions while in `ACTIVE` status with a valid `CommitteeMandate`. |
| `BR-GOV-004` | Committee | Committee memberships automatically lose voting and agenda privileges at `CommitteeTenure.end_date` unless formally renewed. |
| `BR-GOV-005` | Meetings | `MOD-17` governs formal meeting agendas, confidentiality, minutes, and resolutions; shared calendar logistics reference `MOD-14` without duplicating event engines. |
| `BR-GOV-006` | Minutes | `DRAFT` meeting minutes and `DRAFT` resolutions must never be published or cited as official institutional decisions until formally `APPROVED`. |
| `BR-GOV-007` | Compliance | Every `ComplianceObligation` must carry an explicit evidence tier distinguishing verified legal/regulatory mandates from proposed internal controls or unverified research. |
| `BR-POL-001` | Policy | Uploading a policy document creates a `DRAFT` only; no uploaded file is ever automatically treated as an approved or published institutional policy. |
| `BR-POL-002` | Policy | Material modifications to an `APPROVED` or `PUBLISHED` policy must create a new traceable `PolicyVersion` undergoing full review and approval. |
| `BR-POL-003` | Immutability | Approved policies, approved minutes, formal resolutions, published circulars, and recorded approval decisions must never be silently overwritten or hard-deleted. |
| `BR-POL-004` | Supersession | Publishing a superseding policy or circular atomically marks the prior version `SUPERSEDED` while preserving bidirectional version lineage. |
| `BR-POL-005` | Effective Date | A policy or circular may not enter active enforcement prior to its approved `effective_from` UTC date (`expiry_date >= effective_from` where set). |
| `BR-POL-006` | Circulars | Official sequential reference numbers (`circular_ref_no`, `resolution_no`) are minted strictly upon formal approval, never on unapproved drafts. |
| `BR-AUTH-001` | Delegation | Financial or administrative approval limits must be institutionally configured parameters—never hardcoded unverified monetary ceilings. |
| `BR-AUTH-002` | Delegation | A delegate's scope and numeric limits may never exceed the delegator's active primary `GovernanceAuthority`. |
| `BR-AUTH-003` | Delegation | Sub-delegation (`A -> B -> C`) is prohibited by default unless explicitly permitted by institutional policy configuration, and circular delegations are always blocked. |
| `BR-AUTH-004` | Delegation | An `EXPIRED` or `REVOKED` delegation immediately ceases to authorize future approvals while preserving validity of decisions lawfully taken during its active window. |
| `BR-AUTH-005` | Non-Tech Auth | `RL-G15` (System Administrator) holds zero implicit institutional governance or decision-approval authority (`SoD-GOV-01`). |
| `BR-AUTH-006` | Confidentiality | Records classified `CONFIDENTIAL_COMMITTEE` or `RESTRICTED_GOVERNANCE` are strictly excluded from public discovery, `MOD-14` public listings, and `MOD-18` text fields. |
| `BR-APP-001` | Workflow | Approval chains must be configurable per request category via `ApprovalWorkflow` templates (sequential, conditional, parallel, delegated). |
| `BR-APP-002` | Workflow | In-flight `ApprovalInstance` records remain pinned to the `ApprovalWorkflow` version active at submission time for deterministic governance integrity. |
| `BR-APP-003` | Anti-Self-Approval | No actor may approve their own submitted request, authored policy, or self-targeted delegation when independent approval is required (`SoD-GOV-01`). |
| `BR-APP-004` | Escalation | Overdue approval stages and compliance obligations must trigger audited SLA alerts and escalations via `MOD-13`. |
| `BR-APP-005` | Evidence | Compliance obligations cannot transition to `COMPLIANT` without at least one verified `ComplianceEvidenceReference`, and administrative overrides require documented authority and audit logging. |
| `BR-APP-006` | Retention | Governance records must adhere to ISO 15489 retention schedules; soft archival replaces physical deletion for all historical governance artifacts. |

## 13. User Roles and Permission Matrix

### 13.1 Comprehensive Role-Permission Matrix (`RL-G01`–`RL-G15`)

Legend: `All` = Institution-wide within domain; `Own` = Own authored/assigned items; `Com` = Assigned Committee(s); `Dept` = Assigned `MOD-08` Department; `Pub` = Published/Non-Confidential only; `Meta` = Audit Metadata only; `—` = Denied.

| Role ID | Role Name | Read | Create | Update | Approval | Publication | Export | Restricted Actions | Data Visibility Boundaries |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-G01` | **Institutional Governance Administrator** | All (Non-Secret Com unless authorized) | Structures, committees, workflows, circulars | Draft configs, archival, memberships | — (Configures, does not hold executive sign-off) | Publish approved policies/circulars | Governance summaries (audited) | Cannot self-approve structures/policies or overwrite approved records | Institutional governance operations |
| `RL-G02` | **University Administrator** | All operational & compliance | Authorities, committees, workflows | Escalations, revocation | Delegation & administrative tier | Co-authorize publications | Institutional summaries | Cannot alter `MOD-19` audit logs or approve own requests | Institution-wide administrative scope |
| `RL-G03` | **Authorised Institutional Authority** | All within authority scope | Delegations, resolutions | Authority decisions | Final approval (structures, policies, delegations, resolutions, exceptions) | Authorize official publication | Scoped executive reports | Cannot self-approve (`SoD-GOV-01`) or overwrite approved history | Authority-scoped + authorized committees |
| `RL-G04` | **Policy Owner** | Own policies + Pub | Draft policies, versions, applicability | Own `DRAFT` policies | — | — | Own policy packages | Cannot approve or publish own policy | Own policies + published catalog |
| `RL-G05` | **Policy Reviewer** | Assigned `UNDER_REVIEW` + Pub | `PolicyReview` records | Own draft reviews | — (Recommends only) | — | — | Cannot review own authored policy or publish | Assigned review queue + published |
| `RL-G06` | **Committee Chairperson** | Assigned `Com` + Pub | Meetings, resolutions | Agenda/minutes/resolution approvals | Agendas, minutes, committee resolutions | Publish non-confidential resolutions | Own `Com` summaries | Cannot vote/approve when recused (`SoD-GOV-02`) | Assigned committee(s) only |
| `RL-G07` | **Committee Secretary** | Assigned `Com` + Pub | Meetings, agendas, attendance, draft minutes/resolutions | Draft agendas/minutes, action tracking | — | Circulate `APPROVED` agendas | Own `Com` packs | Cannot self-approve agendas or minutes (`SoD-GOV-04`) | Assigned committee(s) only |
| `RL-G08` | **Committee Member** | Assigned `Com` + Pub | Recusal declarations, comments | Own recusal/attendance confirm | Committee votes (where configured) | — | — | Blocked on expired tenure or recusal | Assigned committee(s) only |
| `RL-G09` | **Administrative Officer** | Own requests + Dept + Pub | Admin requests, draft circulars, action updates | Own drafts, assigned actions | — | — | — | Cannot approve requests or mint official circular numbers | Own requests + department scope |
| `RL-G10` | **Department Administrator** | Dept (`MOD-08`) + Pub | Dept requests, compliance evidence, exceptions | Dept evidence & action updates | Dept-tier workflow stages (if assigned) | — | Dept compliance summary | Cannot view other departments' confidential records | Assigned `MOD-08` department only |
| `RL-G11` | **Compliance Officer** | All compliance registers + Pub | Obligations, reviews, CAPAs | Compliance status, reviews | Compliance status verification | — | Compliance audit manifests | Cannot self-verify evidence they submitted (`SoD-GOV-05`) | Compliance & CAPA domain |
| `RL-G12` | **Approval Authority** | Assigned workflow queue | `ApprovalDecision` records | — | Assigned workflow stages (primary or active delegate) | — | — | Blocked on self-approval or expired/revoked delegation | Assigned approval queue only |
| `RL-G13` | **Internal Auditor** | Read-only All + `MOD-19` Audit | — | — | — | — | Signed audit exports | Strictly read-only; zero business mutation | Full read-only governance & audit visibility |
| `RL-G14` | **Read-Only Governance Viewer** | `PUBLISHED` non-confidential only | — | — | — | — | — | Denied drafts, confidential committees, & audit logs | Public/published institutional records only |
| `RL-G15` | **System Administrator** | System health & technical config | Technical config only | Technical config only | **Explicitly Denied** (`BR-AUTH-005`) | **Explicitly Denied** | — | Zero institutional approval power & zero default read of `CONFIDENTIAL_COMMITTEE` docs | Technical/system metadata only |

### 13.2 Separation of Duties (`SoD-GOV-01`–`SoD-GOV-05`)

| SoD ID | Control Rule | Technical Enforcement |
| :--- | :--- | :--- |
| `SoD-GOV-01` | **Author / Approver Independence:** No principal may approve their own submitted `AdministrativeRequest`, authored `GovernancePolicy`, drafted `AdministrativeCircular`, or `GovernanceStructure`. | Service + DB guard comparing `decision.actor_id <> request.created_by`. |
| `SoD-GOV-02` | **Conflict-of-Interest Recusal Enforcement:** Any committee member marked recused on an agenda item or resolution is technically blocked from voting or approving that item. | Guard checking `recusal_flags` before accepting vote/decision. |
| `SoD-GOV-03` | **Delegation Approval Independence:** The recipient (delegate) of an `AuthorityDelegation` can never approve their own delegation. | Guard comparing `delegation_approval.approver_id <> delegation.delegate_principal_id`. |
| `SoD-GOV-04` | **Secretary / Chairperson Minutes & Agenda Separation:** The `RL-G07` Secretary who drafts an agenda or meeting minutes cannot self-approve them to `APPROVED`; requires `RL-G06` Chairperson sign-off. | Role + actor check comparing `approved_by <> drafted_by`. |
| `SoD-GOV-05` | **Compliance Submitter / Verifier Independence:** The principal who submits `ComplianceEvidenceReference` cannot execute the `ComplianceReview` certifying that obligation `COMPLIANT`. | Guard comparing `review.reviewer_id <> evidence.submitted_by`. |

## 14. Governance Authority Model

### 14.1 Configurable Governance Hierarchy Diagram

```mermaid
flowchart TD
    S["GovernanceStructure (Versioned, Effective-Dated)"] --> B1["GovernanceBody (Apex / Configurable Statutory Ref)"]
    B1 --> B2["GovernanceBody (Academic / Executive Sub-Body)"]
    B1 --> B3["Committee (Standing / Advisory / Ad-Hoc)"]
    B2 --> A1["GovernanceAuthority (Configurable Office Code)"]
    A1 --> AS["AuthorityAssignment (Primary Holder, Effective Dates)"]
    AS --> DL["AuthorityDelegation (Scoped, Time-Bound, Approved)"]
    DL --> VF["Runtime Authority Verification (FR-AUTH-008)"]
    AS --> VF
```

### 14.2 Delegated Authority Lifecycle Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> PENDING_APPROVAL : Submit Delegation
    PENDING_APPROVAL --> ACTIVE : Independent Approval (SoD-GOV-03)
    PENDING_APPROVAL --> REJECTED : Approver Declines
    ACTIVE --> EXPIRED : expiry_at Elapsed
    ACTIVE --> REVOKED : Delegator / Admin Revokes
    EXPIRED --> [*]
    REVOKED --> [*]
    REJECTED --> [*]
```

## 15. Policy Lifecycle

`MOD-17` enforces a strict 7-state policy lifecycle preserving immutable history across all versions:

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> UNDER_REVIEW : Submit for Review
    UNDER_REVIEW --> DRAFT : Request Changes
    UNDER_REVIEW --> APPROVED : Formal Approval (SoD-GOV-01)
    APPROVED --> PUBLISHED : Publish on Effective Date
    PUBLISHED --> SUPERSEDED : New Version Published
    PUBLISHED --> WITHDRAWN : Formal Withdrawal
    SUPERSEDED --> ARCHIVED : Retention Archival
    WITHDRAWN --> ARCHIVED : Retention Archival
    ARCHIVED --> [*]
```

## 16. Committee Management

```mermaid
stateDiagram-v2
    [*] --> PROPOSED
    PROPOSED --> ACTIVE : Constitution Approved
    ACTIVE --> SUSPENDED : Governance Suspension
    SUSPENDED --> ACTIVE : Reinstated
    ACTIVE --> DISSOLVED : Mandate Concluded / Dissolved
    SUSPENDED --> DISSOLVED : Formal Dissolution
    DISSOLVED --> ARCHIVED : Records Archived Read-Only
    ARCHIVED --> [*]
```

## 17. Meeting and Resolution Management

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> UNDER_REVIEW : Submit Decision / Minutes
    UNDER_REVIEW --> APPROVED : Quorum & Authority Sign-Off
    UNDER_REVIEW --> REJECTED : Declined
    APPROVED --> PUBLISHED : Official Number & Publish
    PUBLISHED --> IN_IMPLEMENTATION : Assign Resolution Actions
    IN_IMPLEMENTATION --> COMPLETED : All Mandatory Actions Verified
    APPROVED --> CANCELLED : Formal Cancellation
    PUBLISHED --> CANCELLED : Formal Cancellation
    IN_IMPLEMENTATION --> CANCELLED : Formal Cancellation
    COMPLETED --> ARCHIVED : Retention Archival
    CANCELLED --> ARCHIVED : Retention Archival
    REJECTED --> [*]
    ARCHIVED --> [*]
```

## 18. Administrative Approval Workflows

### 18.1 Administrative Approval Lifecycle Diagram

```mermaid
flowchart TD
    R["Requester Submits AdministrativeRequest"] --> I["Instantiate ApprovalInstance (Pinned Template Version)"]
    I --> ST["Activate Stage (Sequential / Conditional / Parallel)"]
    ST --> AUTH{"Verify Primary or Active Delegated Authority (FR-AUTH-008) & SoD-GOV-01"}
    AUTH -->|Invalid / Self-Approval / Expired| DENY["Block 403 / 409 & Audit to MOD-19"]
    AUTH -->|Valid| DEC{"Approver Decision"}
    DEC -->|Return for Revision| REV["Return to Requester (Increment Revision)"]
    REV --> R
    DEC -->|Reject| REJ["Mark REJECTED (Terminal) & Notify MOD-13"]
    DEC -->|Approve| MORE{"More Stages Remaining?"}
    MORE -->|Yes| ST
    MORE -->|No| DONE["Mark APPROVED + Bind Payload SHA-256 + Notify MOD-13"]
```

### 18.2 Detailed Workflow Catalog (`30` Workflows: `WF-GOV-01`–`WF-GOV-30`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Sequential Steps & State Changes | Exceptions, Audit Events & Completion |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `WF-GOV-01` | **Institutional Governance Structure Registration** | Admin initializes or versions institutional hierarchy. | `RL-G01`, `RL-G03` | 1. Draft `GovernanceStructure` + acyclic `GovernanceBody` tree. 2. Submit for `RL-G03` approval (`SoD-GOV-01`). 3. Activate (`DRAFT -> ACTIVE`), superseding prior version. | Fails `422` cyclic tree; Audit: `GOV_STRUCTURE_ACTIVATED`; Complete when `ACTIVE`. |
| `WF-GOV-02` | **Governance Authority Assignment** | Office holder appointed to a `GovernanceAuthority`. | `RL-G01`, `RL-G03` | 1. Validate `MOD-01`/`MOD-07` principal and `MOD-08` unit. 2. Record effective-dated `AuthorityAssignment`. 3. Close any superseded overlapping primary assignment. | Fails `409` exclusive conflict; Audit: `AUTHORITY_ASSIGNED`; Complete when active. |
| `WF-GOV-03` | **Authority Delegation Creation** | Primary holder delegates bounded authority. | `RL-G03`, `RL-G01` | 1. Validate delegator holds active primary authority. 2. Verify delegate scope/limits <= delegator ceiling & no cycles. 3. Save `AuthorityDelegation` (`PENDING_APPROVAL`). | Fails `422` excess scope / `409` cycle; Audit: `DELEGATION_CREATED`; Complete when pending. |
| `WF-GOV-04` | **Authority Delegation Approval** | Delegation awaits independent approval. | `RL-G03`, `RL-G02` | 1. Enforce `SoD-GOV-03` (approver != delegate). 2. Record `DelegationApproval` (`APPROVED`/`REJECTED`). 3. Transition `-> ACTIVE` & notify via `MOD-13`. | Fails `409` self-approval; Audit: `DELEGATION_APPROVED`; Complete when `ACTIVE`. |
| `WF-GOV-05` | **Delegation Expiry and Revocation** | `expiry_at` elapses or delegator/admin revokes. | System / `RL-G03`, `RL-G02` | 1. Transition `ACTIVE -> EXPIRED` or `REVOKED` (with reason). 2. Invalidate runtime authority cache immediately. 3. Notify parties via `MOD-13`. | Fails `422` missing revoke reason; Audit: `DELEGATION_ENDED`; Complete when inactive. |
| `WF-GOV-06` | **Policy Registration** | Policy owner initiates new institutional policy. | `RL-G04`, `RL-G01` | 1. Check unique `policy_code`. 2. Persist `GovernancePolicy` (`DRAFT`) + `PolicyApplicability`. | Fails `409` dup code; Audit: `POLICY_REGISTERED`; Complete in `DRAFT`. |
| `WF-GOV-07` | **Policy Drafting** | Owner drafts policy content & attachments. | `RL-G04` | 1. Upload document to `MOD-19` vault (`GovernanceDocumentReference`). 2. Create `PolicyVersion` (`DRAFT`, `v1.0`). | Fails `422` missing SHA-256; Audit: `POLICY_DRAFTED`; Complete awaiting review. |
| `WF-GOV-08` | **Policy Review** | Owner submits draft for independent review. | `RL-G04`, `RL-G05` | 1. Lock draft (`DRAFT -> UNDER_REVIEW`). 2. Assigned `RL-G05` submits `PolicyReview` (`ENDORSE`/`REQUEST_CHANGES`/`REJECT`). 3. Notify via `MOD-13`. | Fails `403` unassigned reviewer; Audit: `POLICY_REVIEWED`; Complete when reviews done. |
| `WF-GOV-09` | **Policy Approval** | Reviewed policy routed to approval authority. | `RL-G03`, `RL-G12` | 1. Verify runtime authority (`FR-AUTH-008`) & `SoD-GOV-01`. 2. Record `PolicyApproval` (`UNDER_REVIEW -> APPROVED`) + payload hash. | Fails `409` self-approval; Audit: `POLICY_APPROVED`; Complete when locked `APPROVED`. |
| `WF-GOV-10` | **Policy Publication** | Approved policy reaches `effective_from`. | `RL-G01`, `RL-G03` | 1. Confirm `APPROVED` status. 2. Transition `APPROVED -> PUBLISHED`. 3. Emit `MOD-13` notice & expose in policy discovery. | Fails `409` unapproved publish; Audit: `POLICY_PUBLISHED`; Complete when live. |
| `WF-GOV-11` | **Policy Amendment** | Published policy requires material update. | `RL-G04`, `RL-G05`, `RL-G03` | 1. Create new `PolicyVersion` (`DRAFT`) referencing prior version. 2. Execute `WF-GOV-08`–`10` without mutating existing published version. | Fails `409` direct edit of published version; Audit: `POLICY_AMENDED`; Complete on new publish. |
| `WF-GOV-12` | **Policy Supersession** | New approved version publishes over prior version. | System / `RL-G01` | 1. Atomically mark prior `PUBLISHED` version `SUPERSEDED` with `superseded_by_version_id`. 2. Preserve historical read access. | Fails `409` invalid state; Audit: `POLICY_SUPERSEDED`; Complete with intact lineage. |
| `WF-GOV-13` | **Policy Withdrawal** | Authority formally withdraws a published policy. | `RL-G03`, `RL-G12` | 1. Validate rationale & authority ref. 2. Transition `PUBLISHED -> WITHDRAWN` (then `ARCHIVED` per retention). 3. Notify via `MOD-13`. | Fails `422` missing reason; Audit: `POLICY_WITHDRAWN`; Complete when withdrawn. |
| `WF-GOV-14` | **Committee Creation** | Institution constitutes a new committee/board. | `RL-G01`, `RL-G03` | 1. Register `Committee` (`PROPOSED`) & `CommitteeMandate`. 2. Obtain `RL-G03` approval -> `ACTIVE`. | Fails `409` dup code; Audit: `COMMITTEE_CREATED`; Complete when `ACTIVE`. |
| `WF-GOV-15` | **Committee Membership Appointment** | Members appointed to active committee. | `RL-G01`, `RL-G03` | 1. Validate `MOD-01`/`MOD-07` principal. 2. Create `CommitteeMembership`, `CommitteeAppointment`, & `CommitteeTenure`. 3. Notify via `MOD-13`. | Fails `409` dup active role; Audit: `MEMBER_APPOINTED`; Complete when active. |
| `WF-GOV-16` | **Committee Membership Replacement** | Member resigns, transfers, or is replaced. | `RL-G01`, `RL-G03` | 1. Close outgoing `CommitteeTenure` (`REPLACED`/`RESIGNED`). 2. Appoint successor (`WF-GOV-15`). | Fails `422` missing reason; Audit: `MEMBER_REPLACED`; Complete with history intact. |
| `WF-GOV-17` | **Committee Tenure Expiry** | Member `CommitteeTenure.end_date` elapses. | System / `RL-G01` | 1. Send 30-day alert via `MOD-13`. 2. Auto-transition lapsed tenure -> `EXPIRED` and revoke voting/edit access. | Fails `409` expired member action; Audit: `TENURE_EXPIRED`; Complete on expiry. |
| `WF-GOV-18` | **Governance Meeting Registration** | Secretary/Chair schedules committee meeting. | `RL-G07`, `RL-G06` | 1. Verify `Committee.status = ACTIVE`. 2. Create `GovernanceMeeting` (`SCHEDULED`), participants, and optional non-confidential `MOD-14` ref. | Fails `409` dissolved committee; Audit: `MEETING_SCHEDULED`; Complete when scheduled. |
| `WF-GOV-19` | **Agenda Preparation** | Secretary compiles agenda items for meeting. | `RL-G07` | 1. Create `MeetingAgenda` (`DRAFT`) & ordered `AgendaItem` rows + `GovernanceDocumentReference` pointers + confidentiality tags. | Fails `409` dup item code; Audit: `AGENDA_DRAFTED`; Complete awaiting chair review. |
| `WF-GOV-20` | **Agenda Approval** | Chairperson approves & circulates agenda. | `RL-G06`, `RL-G07` | 1. Enforce `SoD-GOV-04`. 2. `RL-G06` sets `APPROVED`. 3. `RL-G07` circulates (`CIRCULATED`) via `MOD-13` (metadata-only if confidential). | Fails `409` circulating `DRAFT`; Audit: `AGENDA_APPROVED`; Complete when circulated. |
| `WF-GOV-21` | **Meeting Minutes Preparation** | Meeting concludes; secretary drafts minutes. | `RL-G07` | 1. Verify attendance & quorum (`FR-MEET-006`). 2. Create `MeetingMinutes` (`DRAFT`) with `GovernanceDocumentReference`. 3. Submit -> `UNDER_REVIEW`. | Fails `409` publishing `DRAFT`; Audit: `MINUTES_DRAFTED`; Complete awaiting sign-off. |
| `WF-GOV-22` | **Meeting Minutes Approval** | Chairperson/committee signs off minutes. | `RL-G06` | 1. Enforce `SoD-GOV-04`. 2. Record `MinutesApproval` (`UNDER_REVIEW -> APPROVED`). 3. Lock minutes permanently immutable. | Fails `409` overwrite attempt; Audit: `MINUTES_APPROVED`; Complete when locked. |
| `WF-GOV-23` | **Resolution Creation** | Formal decision drafted from agenda item. | `RL-G07`, `RL-G06` | 1. Create `GovernanceResolution` (`DRAFT`) linked to `AgendaItem`/`MeetingMinutes` with owner and classification. | Fails `409` quorum not met; Audit: `RESOLUTION_DRAFTED`; Complete awaiting approval. |
| `WF-GOV-24` | **Resolution Approval** | Governing body/authority adopts resolution. | `RL-G06`, `RL-G03` | 1. Verify authority & zero recusal (`SoD-GOV-02`). 2. Mint unique `resolution_no` (`APPROVED -> PUBLISHED`). 3. Notify via `MOD-13`. | Fails `409` dup resolution no; Audit: `RESOLUTION_APPROVED`; Complete when published. |
| `WF-GOV-25` | **Resolution Implementation Tracking** | Published resolution assigns execution tasks. | `RL-G07`, `RL-G09`, `RL-G10` | 1. Create `ResolutionAction` rows (`IN_IMPLEMENTATION`). 2. Owners log `ResolutionImplementation` progress & evidence. 3. Verify all closed -> `COMPLETED`. | Fails `409` premature close; Audit: `RESOLUTION_COMPLETED`; Complete when verified. |
| `WF-GOV-26` | **Administrative Request Approval** | Officer submits request for multi-stage sign-off. | `RL-G09`/`RL-G10`, `RL-G12` | 1. Instantiate pinned `ApprovalWorkflow`. 2. Route sequential/conditional/parallel stages checking `FR-AUTH-008` & `SoD-GOV-01`. 3. Finalize `APPROVED`/`REJECTED`. | Fails `403` bad delegation / `409` self-approval; Audit: `APPROVAL_DECIDED`; Complete on terminal state. |
| `WF-GOV-27` | **Compliance Obligation Registration** | Compliance officer registers obligation. | `RL-G11`, `RL-G01` | 1. Classify evidence tier (`FR-COMP-001`), assign `MOD-08` dept, owner, due date, and cycle. 2. Persist `ComplianceObligation` (`OPEN`). | Fails `422` missing tier; Audit: `OBLIGATION_REGISTERED`; Complete when open. |
| `WF-GOV-28` | **Compliance Evidence Submission** | Dept submits evidence & officer reviews. | `RL-G10`, `RL-G11` | 1. Upload doc to `MOD-19` vault -> `ComplianceEvidenceReference`. 2. Independent `RL-G11` (`SoD-GOV-05`) records `ComplianceReview` (`COMPLIANT`/`NON_COMPLIANT`) & optional `CorrectiveAction`. | Fails `409` `SoD-GOV-05`; Audit: `COMPLIANCE_REVIEWED`; Complete when reviewed. |
| `WF-GOV-29` | **Compliance Exception Handling** | Dept requests time-bound deferral/waiver. | `RL-G10`, `RL-G11`, `RL-G03` | 1. Submit `ComplianceException` with risk justification, compensating control, & expiry date. 2. `RL-G03` approves (`EXCEPTION_GRANTED`). 3. Auto-revert at expiry. | Fails `422` no expiry date; Audit: `COMPLIANCE_EXCEPTION_DECIDED`; Complete on decision. |
| `WF-GOV-30` | **Circular Publication and Archival** | Administrative circular drafted, approved & issued. | `RL-G09`, `RL-G03`, `RL-G01` | 1. Draft `AdministrativeCircular` (`DRAFT`). 2. Approve via `WF-GOV-26` & mint `circular_ref_no`. 3. Publish via `MOD-13`; later supersede/withdraw -> `ARCHIVED`. | Fails `409` unapproved publish; Audit: `CIRCULAR_PUBLISHED`, `CIRCULAR_ARCHIVED`; Complete on lifecycle end. |

## 19. Compliance Management

```mermaid
stateDiagram-v2
    [*] --> OPEN
    OPEN --> IN_PROGRESS : Owner Acknowledges
    IN_PROGRESS --> EVIDENCE_SUBMITTED : Submit Evidence Ref
    EVIDENCE_SUBMITTED --> COMPLIANT : Independent Review Verified (SoD-GOV-05)
    EVIDENCE_SUBMITTED --> NON_COMPLIANT : Deficiencies Found -> Open CAPA
    NON_COMPLIANT --> EVIDENCE_SUBMITTED : CAPA Completed & Resubmitted
    OPEN --> OVERDUE : due_date Elapsed
    IN_PROGRESS --> OVERDUE : due_date Elapsed
    OVERDUE --> EVIDENCE_SUBMITTED : Late Evidence Submitted
    OPEN --> EXCEPTION_GRANTED : Time-Bound Exception Approved
    OVERDUE --> EXCEPTION_GRANTED : Time-Bound Exception Approved
    EXCEPTION_GRANTED --> OVERDUE : Exception Expired Unresolved
    COMPLIANT --> [*]
```

## 20. Data Model

All `MOD-17` entities reside in the dedicated PostgreSQL schema `governance` (with SQLite 3 local Termux parity). Primary keys use `UUIDv7`; configurable monetary limits use `NUMERIC(14,2)`; timestamps use `TIMESTAMPTZ` (UTC).

### 20.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    GovernanceStructure ||--o{ GovernanceBody : defines
    GovernanceBody ||--o{ GovernanceAuthority : vests
    GovernanceAuthority ||--o{ AuthorityAssignment : held_by
    AuthorityAssignment ||--o{ AuthorityDelegation : delegates
    AuthorityDelegation ||--o{ DelegationApproval : approved_by
    GovernancePolicy ||--o{ PolicyVersion : versions
    PolicyVersion ||--o{ PolicyReview : reviewed_by
    PolicyVersion ||--o{ PolicyApproval : approved_by
    PolicyVersion ||--o{ PolicyApplicability : applies_to
    GovernanceBody ||--o{ Committee : constitutes
    Committee ||--o{ CommitteeMandate : governed_by
    Committee ||--o{ CommitteeMembership : includes
    CommitteeMembership ||--o{ CommitteeAppointment : appointed_via
    CommitteeMembership ||--o{ CommitteeTenure : bounded_by
    Committee ||--o{ GovernanceMeeting : convenes
    GovernanceMeeting ||--|| MeetingAgenda : has_agenda
    MeetingAgenda ||--o{ AgendaItem : lists
    GovernanceMeeting ||--o{ MeetingParticipant : invites
    GovernanceMeeting ||--o{ MeetingAttendance : records
    GovernanceMeeting ||--o| MeetingMinutes : documented_by
    MeetingMinutes ||--o{ MinutesApproval : signed_by
    AgendaItem ||--o{ GovernanceResolution : adopts
    GovernanceResolution ||--o{ ResolutionAction : assigns
    ResolutionAction ||--o{ ResolutionImplementation : tracked_by
    ApprovalWorkflow ||--o{ ApprovalWorkflowStage : defines
    ApprovalWorkflow ||--o{ ApprovalInstance : instantiates
    AdministrativeRequest ||--|| ApprovalInstance : routed_via
    ApprovalInstance ||--o{ ApprovalDecision : decided_by
    ComplianceObligation ||--o{ ComplianceEvidenceReference : evidenced_by
    ComplianceObligation ||--o{ ComplianceReview : reviewed_by
    ComplianceObligation ||--o{ ComplianceException : waived_via
    ComplianceReview ||--o{ CorrectiveAction : triggers
    AdministrativeCircular ||--o{ CircularVersion : versions
```

### 20.2 Indexing, Versioning, Retention & Soft-Delete Strategy

1. **Key Unique & Composite Indexes:** `UNIQUE(structure_code, version_no)` on `GovernanceStructure`; `UNIQUE(policy_code)` on `GovernancePolicy`; `UNIQUE(policy_id, version_label)` on `PolicyVersion`; `UNIQUE(resolution_no)` on `GovernanceResolution`; `UNIQUE(circular_ref_no)` on `AdministrativeCircular` (partial where `circular_ref_no IS NOT NULL`); `idx_delegation_active_lookup` on `AuthorityDelegation(delegate_principal_id, status, expiry_at)`; `idx_compliance_due` on `ComplianceObligation(status, due_date, responsible_dept_id)`.
2. **Strict Immutability & Soft Archival:** Approved/published governance records (`PolicyVersion`, `MeetingMinutes`, `GovernanceResolution`, `ApprovalDecision`, `CircularVersion`, `ComplianceReview`) are protected by application and DB immutability guards; physical deletion is prohibited (`ISO 15489`), using `ARCHIVED` status and retention metadata instead.

## 21. Entity Definitions (`40` Conceptual Entities in `governance` Schema)

| # | Entity Name | Purpose | Primary Key | Key Attributes | Foreign Keys / Refs | Key Constraints | Classification & Lifecycle | Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `GovernanceStructure` | Versioned institutional hierarchy root | `structure_id` | `structure_code`, `version_no`, `title`, `effective_from`, `effective_to`, `status` | Owned by `MOD-17` | `UNIQUE(structure_code, version_no)` | `INTERNAL`; `DRAFT`..`SUPERSEDED` | Full |
| 2 | `GovernanceBody` | Configurable governing organ/council | `body_id` | `structure_id`, `parent_body_id`, `body_code`, `body_name`, `body_category`, `status` | FK `GovernanceStructure`, self-FK `parent_body_id` | Acyclic tree (`BR-GOV-002`) | `INTERNAL`/`PUBLIC`; Active | Full |
| 3 | `GovernanceAuthority` | Registered institutional authority office | `authority_id` | `body_id`, `mod08_org_unit_id`, `authority_code`, `office_title`, `decision_domains[]`, `configurable_limit` | FK `GovernanceBody`; opt ref `MOD-08` | `UNIQUE(authority_code)`; `NUMERIC(14,2)` limit | `INTERNAL`; Active/Retired | Full |
| 4 | `AuthorityAssignment` | Effective-dated primary office holder | `assignment_id` | `authority_id`, `principal_id`, `appointment_ref`, `effective_from`, `effective_to`, `status` | FK `GovernanceAuthority`; ref `MOD-01`/`07` | `effective_to >= effective_from` | `INTERNAL`; `ACTIVE`/`ENDED` | Full |
| 5 | `AuthorityDelegation` | Scoped, time-bound delegated authority | `delegation_id` | `assignment_id`, `delegator_id`, `delegate_principal_id`, `scope_json`, `limit_amount`, `is_temporary`, `allow_sub_delegation`, `effective_from`, `expiry_at`, `status` | FK `AuthorityAssignment`; ref `MOD-01`/`07` | `expiry_at > effective_from`; no cycles (`BR-AUTH-003`) | `RESTRICTED_GOVERNANCE`; `DRAFT`..`REVOKED` | Full |
| 6 | `DelegationApproval` | Independent approval of a delegation | `delegation_approval_id` | `delegation_id`, `approver_principal_id`, `decision`, `rationale`, `decided_at` | FK `AuthorityDelegation` | `approver_id <> delegate_id` (`SoD-GOV-03`) | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 7 | `GovernancePolicy` | Master institutional policy record | `policy_id` | `policy_code`, `title`, `classification`, `owner_principal_id`, `requires_acknowledgement`, `current_version_id`, `status` | Ref `MOD-01` | `UNIQUE(policy_code)` | `PUBLIC`/`INTERNAL`; 7-state | Full |
| 8 | `PolicyVersion` | Immutable versioned policy text & dates | `policy_version_id` | `policy_id`, `version_label`, `document_ref_id`, `effective_from`, `next_review_date`, `expiry_date`, `supersedes_version_id`, `status`, `payload_hash` | FK `GovernancePolicy`, `GovernanceDocumentReference` | `UNIQUE(policy_id, version_label)`; immutable once `APPROVED` | Inherits policy; 7-state | Full |
| 9 | `PolicyReview` | Independent review of a policy draft | `policy_review_id` | `policy_version_id`, `reviewer_principal_id`, `recommendation`, `comments`, `reviewed_at` | FK `PolicyVersion` | Reviewer != author | `INTERNAL`; Immutable | Full |
| 10 | `PolicyApproval` | Formal approval sign-off of a policy | `policy_approval_id` | `policy_version_id`, `approver_principal_id`, `authority_proof_id`, `resolution_id`, `decision`, `decided_at` | FK `PolicyVersion`, opt FK `GovernanceResolution` | `SoD-GOV-01`; immutable | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 11 | `PolicyApplicability` | Target scope & acknowledgement mapping | `applicability_id` | `policy_version_id`, `scope_type`, `mod08_org_unit_id`, `target_role_code` | FK `PolicyVersion`; opt ref `MOD-08` | Valid scope target | `INTERNAL`; Active | Standard |
| 12 | `Committee` | Configurable committee/board master | `committee_id` | `committee_code`, `body_id`, `committee_name`, `category`, `confidentiality_tier`, `status` | FK `GovernanceBody` | `UNIQUE(committee_code)` | `INTERNAL`/`CONFIDENTIAL_COMMITTEE` | Full |
| 13 | `CommitteeMandate` | Versioned terms of reference & quorum | `mandate_id` | `committee_id`, `version_no`, `objectives`, `quorum_rule_json`, `authority_codes[]`, `approved_at` | FK `Committee` | Quorum > 0 | `INTERNAL`; Versioned | Full |
| 14 | `CommitteeMembership` | Member association with a committee | `membership_id` | `committee_id`, `principal_id`, `member_role`, `is_voting`, `status` | FK `Committee`; ref `MOD-01`/`07` | Unique active role per member | `INTERNAL`; `ACTIVE`..`EXPIRED` | Full |
| 15 | `CommitteeAppointment` | Documentary appointment order record | `appointment_id` | `membership_id`, `appointment_order_ref`, `appointed_by`, `document_ref_id`, `appointed_at` | FK `CommitteeMembership`, `GovernanceDocumentReference` | Append-only | `INTERNAL`; Immutable | Full |
| 16 | `CommitteeTenure` | Effective tenure dates & expiry state | `tenure_id` | `membership_id`, `start_date`, `end_date`, `extension_count`, `ended_reason`, `status` | FK `CommitteeMembership` | `end_date >= start_date` | `INTERNAL`; `ACTIVE`/`EXPIRED`/`REPLACED` | Full |
| 17 | `GovernanceMeeting` | Formal governance meeting record | `meeting_id` | `committee_id`, `meeting_code`, `category`, `authority_id`, `scheduled_start`, `scheduled_end`, `mod14_event_id`, `confidentiality_tier`, `status` | FK `Committee`, `GovernanceAuthority`; opt ref `MOD-14` | `scheduled_end > scheduled_start` | `INTERNAL`/`CONFIDENTIAL_COMMITTEE` | Full |
| 18 | `MeetingAgenda` | Versioned formal agenda container | `agenda_id` | `meeting_id`, `version_no`, `status`, `approved_by`, `circulated_at` | FK `GovernanceMeeting` | `SoD-GOV-04` approval | Inherits meeting; `DRAFT`..`CIRCULATED` | Full |
| 19 | `AgendaItem` | Ordered deliberation item on agenda | `agenda_item_id` | `agenda_id`, `sequence_no`, `item_code`, `title`, `presenter_id`, `document_ref_id`, `is_confidential`, `recused_member_ids[]` | FK `MeetingAgenda`, `GovernanceDocumentReference` | `UNIQUE(agenda_id, sequence_no)` | `INTERNAL`/`CONFIDENTIAL_COMMITTEE` | Full |
| 20 | `MeetingParticipant` | Authorized attendees & invitees | `participant_id` | `meeting_id`, `principal_id`, `participant_type`, `allowed_item_ids[]` | FK `GovernanceMeeting` | Invitees restricted on confidential items | `INTERNAL`; Active | Standard |
| 21 | `MeetingAttendance` | Recorded attendance & quorum evidence | `attendance_id` | `meeting_id`, `participant_id`, `attendance_status`, `recorded_by`, `recorded_at` | FK `GovernanceMeeting`, `MeetingParticipant` | `UNIQUE(meeting_id, participant_id)` | `INTERNAL`; Immutable post-approval | Full |
| 22 | `MeetingMinutes` | Draft & approved official minutes | `minutes_id` | `meeting_id`, `version_no`, `summary`, `quorum_met`, `document_ref_id`, `status`, `drafted_by`, `payload_hash` | FK `GovernanceMeeting`, `GovernanceDocumentReference` | Immutable once `APPROVED` (`BR-POL-003`) | `INTERNAL`/`CONFIDENTIAL_COMMITTEE` | Full |
| 23 | `MinutesApproval` | Chairperson/committee minutes sign-off | `minutes_approval_id` | `minutes_id`, `approver_principal_id`, `decision`, `notes`, `decided_at` | FK `MeetingMinutes` | `approver_id <> drafted_by` (`SoD-GOV-04`) | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 24 | `GovernanceResolution` | Formal numbered governance decision | `resolution_id` | `resolution_no`, `agenda_item_id`, `body_id`, `classification`, `title`, `decision_text`, `owner_id`, `effective_date`, `amends_resolution_id`, `status`, `payload_hash` | Opt FK `AgendaItem`, `GovernanceBody`, self-FK `amends_resolution_id` | `UNIQUE(resolution_no)` when approved; 9-state | `PUBLIC`/`CONFIDENTIAL_COMMITTEE` | Full |
| 25 | `ResolutionAction` | Actionable task assigned from resolution | `action_id` | `resolution_id`, `assigned_dept_id`, `assignee_principal_id`, `description`, `target_date`, `is_mandatory`, `status` | FK `GovernanceResolution`; ref `MOD-08` | `target_date >= resolution.effective_date` | `INTERNAL`; `OPEN`..`COMPLETED` | Full |
| 26 | `ResolutionImplementation` | Progress & closure evidence per action | `implementation_id` | `action_id`, `progress_pct`, `update_notes`, `document_ref_id`, `updated_by`, `verified_by`, `updated_at` | FK `ResolutionAction`, `GovernanceDocumentReference` | `progress_pct BETWEEN 0 AND 100` | `INTERNAL`; Append-only | Full |
| 27 | `AdministrativeRequest` | Generic governance/admin approval request | `request_id` | `request_code`, `category`, `title`, `requester_principal_id`, `dept_id`, `workflow_id`, `revision_no`, `document_ref_id`, `status` | FK `ApprovalWorkflow`, `GovernanceDocumentReference`; ref `MOD-08` | `UNIQUE(request_code)` | `INTERNAL`/`RESTRICTED_GOVERNANCE` | Full |
| 28 | `ApprovalWorkflow` | Configurable approval workflow template | `workflow_id` | `workflow_code`, `version_no`, `category`, `description`, `is_active` | Owned by `MOD-17` | `UNIQUE(workflow_code, version_no)` | `INTERNAL`; Versioned | Full |
| 29 | `ApprovalWorkflowStage` | Stage routing, quorum & SLA rules | `stage_def_id` | `workflow_id`, `stage_order`, `routing_mode` (`SEQUENTIAL`/`CONDITIONAL`/`PARALLEL`), `condition_expr`, `approver_authority_codes[]`, `quorum_count`, `sla_hours`, `escalation_authority_code` | FK `ApprovalWorkflow` | `quorum_count >= 1`; `sla_hours > 0` | `INTERNAL`; Versioned | Full |
| 30 | `ApprovalInstance` | Runtime execution of a pinned workflow | `instance_id` | `request_id`, `workflow_id`, `current_stage_order`, `status`, `started_at`, `completed_at`, `sla_due_at`, `version_int` | 1:1 FK `AdministrativeRequest`, FK `ApprovalWorkflow` | Optimistic lock `version_int` | `INTERNAL`; `IN_APPROVAL`..`APPROVED` | Full |
| 31 | `ApprovalDecision` | Immutable stage approval/rejection vote | `decision_id` | `instance_id`, `stage_def_id`, `actor_principal_id`, `authority_proof_id`, `delegation_id`, `decision`, `rationale`, `approved_payload_hash`, `decided_at` | FK `ApprovalInstance`, `ApprovalWorkflowStage`, opt FK `AuthorityDelegation` | `SoD-GOV-01`; append-only | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 32 | `ComplianceObligation` | Institutional compliance register item | `obligation_id` | `obligation_code`, `title`, `evidence_tier`, `source_reference`, `responsible_dept_id`, `owner_principal_id`, `review_cycle`, `due_date`, `status` | Ref `MOD-08`, `MOD-01` | `UNIQUE(obligation_code)`; mandatory `evidence_tier` | `INTERNAL`/`RESTRICTED_GOVERNANCE` | Full |
| 33 | `ComplianceEvidenceReference` | Vault pointer proving compliance | `comp_evidence_id` | `obligation_id`, `cycle_key`, `document_ref_id`, `submitted_by`, `valid_from`, `valid_until`, `submitted_at` | FK `ComplianceObligation`, `GovernanceDocumentReference` | `valid_until >= valid_from` | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 34 | `ComplianceReview` | Independent compliance assessment | `comp_review_id` | `obligation_id`, `cycle_key`, `reviewer_principal_id`, `review_status`, `findings`, `reviewed_at` | FK `ComplianceObligation` | `SoD-GOV-05` (`reviewer <> submitter`) | `RESTRICTED_GOVERNANCE`; Immutable | Full |
| 35 | `ComplianceException` | Time-bound approved compliance waiver | `exception_id` | `obligation_id`, `risk_justification`, `compensating_control`, `approver_principal_id`, `authority_proof_id`, `valid_until`, `status` | FK `ComplianceObligation` | Mandatory `valid_until` | `RESTRICTED_GOVERNANCE`; Time-bound | Full |
| 36 | `CorrectiveAction` | CAPA remediation for non-compliance | `capa_id` | `comp_review_id`, `obligation_id`, `owner_principal_id`, `root_cause`, `action_plan`, `target_date`, `severity`, `status`, `closed_by` | FK `ComplianceReview`, `ComplianceObligation` | `CLOSED` requires verifier | `INTERNAL`; `OPEN`..`VERIFIED_CLOSED` | Full |
| 37 | `AdministrativeCircular` | Master circular / official directive | `circular_id` | `circular_ref_no` (nullable while draft), `circular_type`, `subject`, `issuing_authority_id`, `applicability_dept_ids[]`, `effective_date`, `status` | FK `GovernanceAuthority`; refs `MOD-08` | `UNIQUE(circular_ref_no)` when non-null | `PUBLIC`/`INTERNAL`; `DRAFT`..`ARCHIVED` | Full |
| 38 | `CircularVersion` | Immutable versioned circular payload | `circular_version_id` | `circular_id`, `version_no`, `document_ref_id`, `supersedes_version_id`, `published_at`, `payload_hash` | FK `AdministrativeCircular`, `GovernanceDocumentReference` | Immutable once `PUBLISHED` | Inherits circular | Full |
| 39 | `GovernanceDocumentReference` | Immutable pointer to `MOD-19` vault | `document_ref_id` | `vault_object_uri`, `doc_category`, `file_name`, `mime_type`, `byte_size`, `sha256_checksum`, `classification`, `retention_until`, `uploaded_by` | Stored in `MOD-19` vault | `LENGTH(sha256_checksum) = 64`; retention lock | Inherits parent | Full |
| 40 | `GovernanceAuditReference` | Local correlation pointer to `MOD-19` audit | `audit_ref_id` | `mod19_audit_event_id`, `event_type`, `entity_type`, `entity_id`, `actor_principal_id`, `payload_hash`, `occurred_at`, `correlation_id` | Streams to `MOD-19` (authoritative audit store) | Append-only; zero competing audit engine | `RESTRICTED_AUDIT`; Permanent | Self |

## 22. API Specification

All endpoints use `/api/v1/governance/`, OAuth2/JWT auth (`MOD-01`/`MOD-19`), RFC 9457 (`application/problem+json`) errors, cursor pagination (`?cursor=&limit=`), filtering/sorting/search, `ETag`/`If-Match` optimistic concurrency, and `Idempotency-Key` headers on mutating `POST` operations.

### 22.1 Conceptual REST API Catalog (`48` Endpoints)

| # | Group | Method | Endpoint | Purpose | Required Role | Request / Response & Validation | Errors, Integration & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Structures | `POST` | `/api/v1/governance/structures` | Create governance structure version | `RL-G01` | Req: code, version, bodies, dates. Res: `201` (`DRAFT`). | `409` dup, `422` cycle; `MOD-19`; `GOV_STRUCTURE_CREATED` |
| 2 | Structures | `GET` | `/api/v1/governance/structures` | List/search governance structures | `RL-G01`–`RL-G03`, `RL-G13`, `RL-G14` | Query: `status`, `effective_on`, `cursor`. Res: `200`. | `RL-G14` sees `ACTIVE` only; `GOV_STRUCTURE_LISTED` |
| 3 | Structures | `POST` | `/api/v1/governance/structures/{id}/activate` | Approve & activate structure | `RL-G03` | Req: rationale. Res: `200` (`ACTIVE`). | `403` `RL-G15`, `409` `SoD-GOV-01`; `MOD-13`; `GOV_STRUCTURE_ACTIVATED` |
| 4 | Authorities | `POST` | `/api/v1/governance/authorities` | Register institutional authority | `RL-G01`, `RL-G02` | Req: code, title, body, `dept_id`, limit. Res: `201`. | `409` dup code, `422`; `MOD-08`; `AUTHORITY_CREATED` |
| 5 | Authorities | `POST` | `/api/v1/governance/authorities/{id}/assignments` | Assign primary authority holder | `RL-G01`, `RL-G03` | Req: `principal_id`, ref, dates. Res: `201`. | `409` overlap; `MOD-01`/`07`; `AUTHORITY_ASSIGNED` |
| 6 | Authorities | `POST` | `/api/v1/governance/authorities/verify` | Verify runtime authority/delegation | Internal services, `RL-G12`, `RL-G13` | Req: `principal_id`, `authority_code`, scope, amount, timestamp. Res: `200` proof. | `403` expired/revoked; `AUTHORITY_VERIFIED` |
| 7 | Delegations | `POST` | `/api/v1/governance/delegations` | Create authority delegation | `RL-G03`, `RL-G01` | Req: delegate, scope, limit, `effective_from`, `expiry_at`. Res: `201`. | `409` cycle, `422` excess limit; `DELEGATION_CREATED` |
| 8 | Delegations | `GET` | `/api/v1/governance/delegations` | List delegations by status/scope | `RL-G01`–`RL-G03`, `RL-G13` | Query: `status`, `delegate_id`, `expiring_days`, `cursor`. Res: `200`. | `403` unauthorized; `DELEGATIONS_LISTED` |
| 9 | Delegations | `POST` | `/api/v1/governance/delegations/{id}/approve` | Independently approve/reject delegation | `RL-G03`, `RL-G02` | Req: decision, rationale. Res: `200`. | `409` `SoD-GOV-03`; `MOD-13`; `DELEGATION_APPROVED` |
| 10 | Delegations | `POST` | `/api/v1/governance/delegations/{id}/revoke` | Immediately revoke active delegation | `RL-G03`, `RL-G02` | Req: reason. Res: `200` (`REVOKED`). | `422` missing reason; `MOD-13`; `DELEGATION_REVOKED` |
| 11 | Policies | `POST` | `/api/v1/governance/policies` | Register draft policy | `RL-G04`, `RL-G01` | Req: code, title, class, owner, applicability. Res: `201` (`DRAFT`). | `409` dup code; `MOD-08`; `POLICY_REGISTERED` |
| 12 | Policies | `GET` | `/api/v1/governance/policies` | Search/filter policies | All authenticated | Query: `status`, `class`, `dept_id`, `q`, `cursor`, `sort`. Res: `200`. | Masks drafts/confidential for non-owners; `POLICIES_LISTED` |
| 13 | Policy Versions | `POST` | `/api/v1/governance/policies/{id}/versions` | Create draft/amendment version | `RL-G04` | Req: version label, doc ref, dates. Res: `201`. | `409` dup label, `422`; `MOD-19`; `POLICY_VERSION_CREATED` |
| 14 | Policy Versions | `POST` | `/api/v1/governance/policy-versions/{id}/submit` | Submit version for review | `RL-G04` | Req: `reviewer_ids[]`. Res: `200` (`UNDER_REVIEW`). | `409` `SoD-GOV-01`; `MOD-13`; `POLICY_SUBMITTED` |
| 15 | Policy Versions | `POST` | `/api/v1/governance/policy-versions/{id}/reviews` | Submit policy review | `RL-G05` (assigned) | Req: recommendation, comments. Res: `201`. | `403` unassigned; `POLICY_REVIEWED` |
| 16 | Policy Approvals | `POST` | `/api/v1/governance/policy-versions/{id}/approve` | Formally approve policy version | `RL-G03`, `RL-G12` | Req: decision, authority proof, resolution ref. Res: `200`. | `409` `SoD-GOV-01`; `POLICY_APPROVED` |
| 17 | Policy Approvals | `POST` | `/api/v1/governance/policy-versions/{id}/publish` | Publish approved policy (auto-supersede) | `RL-G01`, `RL-G03` | Req: publish confirmation. Res: `200` (`PUBLISHED`). | `409` unapproved publish; `MOD-13`; `POLICY_PUBLISHED` |
| 18 | Policy Approvals | `POST` | `/api/v1/governance/policy-versions/{id}/withdraw` | Withdraw or archive policy version | `RL-G03`, `RL-G01` | Req: action (`WITHDRAW`/`ARCHIVE`), reason. Res: `200`. | `422` missing reason; `MOD-13`; `POLICY_WITHDRAWN` |
| 19 | Policy Approvals | `POST` | `/api/v1/governance/policy-versions/{id}/acknowledge` | Record user policy acknowledgement | Target roles | Req: ack flag. Res: `201`/`200` idempotent. | `409` unpublished; `POLICY_ACKNOWLEDGED` |
| 20 | Committees | `POST` | `/api/v1/governance/committees` | Register configurable committee | `RL-G01`, `RL-G02` | Req: code, body, category, mandate, confidentiality. Res: `201`. | `409` dup code; `COMMITTEE_CREATED` |
| 21 | Committees | `GET` | `/api/v1/governance/committees` | List/filter committees | `RL-G01`–`RL-G08`, `RL-G13`, `RL-G14` | Query: `status`, `category`, `cursor`. Res: `200`. | Hides confidential committees from non-members; `COMMITTEES_LISTED` |
| 22 | Committees | `PATCH` | `/api/v1/governance/committees/{id}/status` | Activate, suspend, dissolve, archive | `RL-G01`, `RL-G03` | Req: `target_status`, reason, `If-Match`. Res: `200`. | `409` open actions on dissolve; `COMMITTEE_STATUS_CHANGED` |
| 23 | Committee Members | `POST` | `/api/v1/governance/committees/{id}/members` | Appoint committee member & tenure | `RL-G01`, `RL-G03` | Req: `principal_id`, role, order ref, start/end dates. Res: `201`. | `409` dup active; `MOD-01`/`07`, `MOD-13`; `MEMBER_APPOINTED` |
| 24 | Committee Members | `POST` | `/api/v1/governance/committees/{id}/members/{mid}/replace` | Replace committee member | `RL-G01`, `RL-G03` | Req: `ended_reason`, successor payload. Res: `200`. | `422` missing reason; `MEMBER_REPLACED` |
| 25 | Meetings | `POST` | `/api/v1/governance/meetings` | Register governance meeting | `RL-G06`, `RL-G07` | Req: `committee_id`, schedule, confidentiality, opt `mod14_event_id`. Res: `201`. | `409` dissolved committee; `MOD-14`; `MEETING_SCHEDULED` |
| 26 | Meetings | `GET` | `/api/v1/governance/meetings/{id}` | Retrieve meeting, participants & attendance | `RL-G06`–`RL-G08` (member), `RL-G13` | Res: `200` (confidentiality-checked). | `403` `GOV_CONFIDENTIAL_DENIED`; `MEETING_READ` |
| 27 | Meetings | `POST` | `/api/v1/governance/meetings/{id}/attendance` | Record attendance & quorum | `RL-G07`, `RL-G06` | Req: attendee statuses[]. Res: `201` + quorum boolean. | `409` dup attendance; `ATTENDANCE_RECORDED` |
| 28 | Agendas | `POST` | `/api/v1/governance/meetings/{id}/agenda/items` | Add/order agenda items & recusals | `RL-G07`, `RL-G06` | Req: seq, code, title, doc ref, confidential flag. Res: `201`. | `409` locked agenda; `MOD-19`; `AGENDA_ITEM_ADDED` |
| 29 | Agendas | `POST` | `/api/v1/governance/agendas/{id}/approve` | Approve & circulate agenda | `RL-G06` (approve), `RL-G07` (circulate) | Req: action (`APPROVE`/`CIRCULATE`). Res: `200`. | `409` `SoD-GOV-04` or draft circulate; `MOD-13`; `AGENDA_CIRCULATED` |
| 30 | Minutes | `POST` | `/api/v1/governance/meetings/{id}/minutes` | Register draft meeting minutes | `RL-G07` | Req: summary, doc ref, status (`DRAFT`/`UNDER_REVIEW`). Res: `201`. | `409` publishing draft; `MOD-19`; `MINUTES_DRAFTED` |
| 31 | Minutes | `POST` | `/api/v1/governance/minutes/{id}/approve` | Formally approve & lock minutes | `RL-G06` | Req: decision, notes. Res: `200` (`APPROVED`). | `409` `SoD-GOV-04` / immutable; `MINUTES_APPROVED` |
| 32 | Resolutions | `POST` | `/api/v1/governance/resolutions` | Create draft/amending resolution | `RL-G07`, `RL-G06`, `RL-G03` | Req: agenda item, title, text, owner, opt `amends_id`. Res: `201`. | `409` quorum not met; `RESOLUTION_CREATED` |
| 33 | Resolutions | `POST` | `/api/v1/governance/resolutions/{id}/approve` | Approve, number & publish resolution | `RL-G06`, `RL-G03` | Req: decision, effective date. Res: `200` + `resolution_no`. | `409` `SoD-GOV-02` / dup no; `MOD-13`; `RESOLUTION_APPROVED` |
| 34 | Resolutions | `POST` | `/api/v1/governance/resolutions/{id}/actions` | Assign & update implementation actions | `RL-G07`, `RL-G09`, `RL-G10` | Req: dept, assignee, target date / progress update. Res: `201`/`200`. | `409` premature close; `MOD-08`; `RESOLUTION_ACTION_UPDATED` |
| 35 | Resolutions | `POST` | `/api/v1/governance/resolutions/{id}/cancel` | Formally cancel active resolution | `RL-G03`, `RL-G06` | Req: authority ref, rationale. Res: `200` (`CANCELLED`). | `422` missing reason; `MOD-13`; `RESOLUTION_CANCELLED` |
| 36 | Workflows | `POST` | `/api/v1/governance/workflows` | Define configurable approval template | `RL-G01`, `RL-G02` | Req: code, category, ordered stages, routing, SLAs. Res: `201`. | `422` invalid authority/stage; `WORKFLOW_DEFINED` |
| 37 | Workflows | `POST` | `/api/v1/governance/requests` | Submit administrative request | `RL-G09`, `RL-G10`, `RL-G04`, `RL-G07` | Req: category, title, doc ref, payload. Res: `201` + `instance_id`. | `422` missing attachments; `REQUEST_SUBMITTED` |
| 38 | Workflows | `GET` | `/api/v1/governance/requests` | Query approval queues & status | Scoped roles | Query: `status`, `category`, `overdue`, `cursor`. Res: `200`. | Role-scoped visibility; `REQUESTS_LISTED` |
| 39 | Workflows | `POST` | `/api/v1/governance/requests/{id}/withdraw` | Withdraw pre-final request | Requester | Req: reason. Res: `200` (`WITHDRAWN`). | `409` already finalized; `MOD-13`; `REQUEST_WITHDRAWN` |
| 40 | Decisions | `POST` | `/api/v1/governance/approval-instances/{id}/decisions` | Record stage approval/rejection/return | `RL-G12`, `RL-G03` (or delegate) | Req: decision, rationale. Res: `201` + payload hash. | `403` bad delegation, `409` `SoD-GOV-01`; `MOD-13`; `APPROVAL_DECIDED` |
| 41 | Compliance | `POST` | `/api/v1/governance/compliance/obligations` | Register compliance obligation | `RL-G11`, `RL-G01` | Req: code, title, `evidence_tier`, dept, owner, due, cycle. Res: `201`. | `409` dup, `422` missing tier; `MOD-08`; `OBLIGATION_REGISTERED` |
| 42 | Compliance | `POST` | `/api/v1/governance/compliance/obligations/{id}/evidence` | Submit compliance evidence ref | `RL-G10`, `RL-G09` | Req: cycle, doc ref, validity dates. Res: `201`. | `422` expired doc; `MOD-19`; `COMPLIANCE_EVIDENCE_SUBMITTED` |
| 43 | Compliance | `POST` | `/api/v1/governance/compliance/obligations/{id}/reviews` | Independently review compliance & CAPA | `RL-G11` | Req: status, findings, opt CAPA payload. Res: `201`. | `409` `SoD-GOV-05`, `422` no evidence; `COMPLIANCE_REVIEWED` |
| 44 | Compliance | `POST` | `/api/v1/governance/compliance/obligations/{id}/exceptions` | Request/approve time-bound exception | `RL-G10`/`11` (req), `RL-G03` (approve) | Req: risk justification, control, `valid_until`. Res: `201`/`200`. | `422` no expiry; `COMPLIANCE_EXCEPTION_DECIDED` |
| 45 | Circulars | `POST` | `/api/v1/governance/circulars` | Draft administrative circular | `RL-G09`, `RL-G01` | Req: type, subject, authority, depts, doc ref. Res: `201` (`DRAFT`). | `422` invalid authority; `CIRCULAR_DRAFTED` |
| 46 | Circulars | `POST` | `/api/v1/governance/circulars/{id}/publish` | Publish approved circular & mint ref no | `RL-G01`, `RL-G03` | Req: effective date. Res: `200` + `circular_ref_no`. | `409` unapproved publish; `MOD-13`; `CIRCULAR_PUBLISHED` |
| 47 | Circulars | `POST` | `/api/v1/governance/circulars/{id}/supersede-or-withdraw` | Supersede, withdraw, or archive circular | `RL-G03`, `RL-G01` | Req: action, reason, opt replacement ID. Res: `200`. | `422` missing reason; `MOD-13`; `CIRCULAR_UPDATED` |
| 48 | Reporting | `GET` | `/api/v1/governance/analytics/snapshots` | Fetch governance metrics (`MET-GOV-01`–`14`) | `RL-G01`–`03`, `RL-G10`–`13`, `MOD-18` | Query: `metric_code`, `dept_id`, `period`, `cursor`. Res: `200`. | Confidentiality-filtered; `MOD-18`; `GOV_METRICS_QUERIED` |

## 23. Integration Architecture

| Module | Authoritative Responsibility | `MOD-17` Integration Contract |
| :--- | :--- | :--- |
| `MOD-01` | Foundation, identity & access architecture | Supplies canonical `principal_id` and JWT auth claims; `MOD-17` never duplicates identity stores. |
| `MOD-03` | Academic management | References published academic policies and resolutions from `MOD-17`; `MOD-03` retains academic record ownership. |
| `MOD-05` | Fee & financial management | Consumes `MOD-17` authority verification (`FR-AUTH-008`) for statutory fee/budget sign-offs; `MOD-05` owns all financial ledgers. |
| `MOD-07` | Faculty & professor portal | Supplies verified faculty profiles for `AuthorityAssignment` and `CommitteeMembership`. |
| `MOD-08` | Department management | Supplies canonical `org_unit_id` for policy applicability, circular distribution, resolution actions, and department compliance. |
| `MOD-13` | Notifications & communication | Sole delivery engine for approval queues, policy publications, agenda circulations, overdue escalations, and circulars (`FR-NTF-080`). |
| `MOD-14` | Events & opportunities | Optional shared calendar/event reference (`mod14_event_id`) for non-confidential governance meetings; confidential committees stay isolated in `MOD-17`. |
| `MOD-15` | Research & innovation | References `MOD-17` institutional governance policies, MoU signing authorities, and research compliance frameworks. |
| `MOD-16` | Alumni & placement | References `MOD-17` placement policies, employer blacklisting governance approvals, and disciplinary hold codes. |
| `MOD-18` | Analytics & reporting | Central BI platform consuming confidentiality-filtered governance operational metrics (`MET-GOV-01`–`14`). |
| `MOD-19` | Security & audit | Central IAM/MFA enforcement, encrypted document vault (`GovernanceDocumentReference`), and authoritative SIEM/audit trail (`GovernanceAuditReference`). |

## 24. Security and Privacy Requirements

1. **Authentication & Step-Up MFA:** OAuth2/OIDC JWT via `MOD-01`/`MOD-19`; mandatory step-up MFA for `RL-G01`, `RL-G02`, `RL-G03`, `RL-G06`, `RL-G11`, `RL-G12`, and `RL-G13` approval/publication actions.
2. **RBAC, Least Privilege & IDOR/BOLA Protection (`SRC-GOV-006`):** Every route enforces function-level role checks (BFLA) and committee/department/authority ownership checks (BOLA).
3. **Seven Mandatory Governance Integrity Controls:**
   - **No Silent Overwrites:** Approved policies, minutes, resolutions, circulars, and decisions are immutable (`HTTP 409` on mutation).
   - **Traceable Policy Versioning:** Material edits create new reviewed/approved `PolicyVersion` records with cryptographic `payload_hash`.
   - **Complete Decision Provenance:** Every `ApprovalDecision` permanently binds `actor_id`, `authority_proof_id`, optional `delegation_id`, UTC timestamp, `approved_payload_hash`, and outcome.
   - **Zero Post-Revocation Authority:** Expired or revoked delegations fail closed immediately at runtime (`FR-AUTH-008`).
   - **Explicit Confidential Committee Access:** `CONFIDENTIAL_COMMITTEE` records are accessible solely to active committee members and authorized oversight; zero leakage in search, `MOD-13` email bodies, `MOD-14`, or `MOD-18`.
   - **Audited Administrative Overrides:** Any governance override requires an authorized executive role (`RL-G03`), written justification, and mandatory `MOD-19` high-severity audit event.
   - **Centralized Audit Integration (`MOD-19`):** `MOD-17` streams all audit events to `MOD-19` and never builds a competing audit store.
4. **Secure Document Vault, Input Validation & Rate Limiting:** All attachments reside in `MOD-19` encrypted storage (AES-256-GCM, TLS 1.3, `<= 5 min` pre-signed URLs); strict Pydantic validation and per-principal rate limits protect all endpoints; zero secrets/tokens in logs.
5. **DPDP & Retention Compliance (`SRC-GOV-008`, `SRC-GOV-005`):** Personal data of committee members and officers is minimized to institutional governance purpose; ISO 15489 retention locks prevent premature disposal.

## 25. Non-Functional Requirements (`NFR-GOV-001`–`NFR-GOV-014`)

*(Quantitative targets marked `[Proposed — Requires Validation]` are initial engineering baselines.)*

| NFR ID | Category | Requirement Statement | Status |
| :--- | :--- | :--- | :--- |
| `NFR-GOV-001` | **Performance** | P95 latency `<= 250 ms` for policy/circular discovery and runtime authority verification (`FR-AUTH-008`); `<= 500 ms` for multi-stage approval writes. | `[Proposed — Requires Validation]` |
| `NFR-GOV-002` | **Availability** | `>= 99.5%` monthly uptime, with graceful outbox queuing if `MOD-13`/`MOD-14`/`MOD-18` are temporarily unreachable. | `[Proposed — Requires Validation]` |
| `NFR-GOV-003` | **Scalability** | Sustain `10,000+` policies/versions, `50,000+` resolutions/circulars, `500,000+` approval decisions, and `100,000+` compliance records without full table scans. | `[Proposed — Requires Validation]` |
| `NFR-GOV-004` | **Reliability** | Transactional outbox + `Idempotency-Key` guarantees zero duplicate resolution/circular reference numbers or lost approval notifications. | Baseline |
| `NFR-GOV-005` | **Accessibility** | All API labels, status codes, and RFC 9457 error details support multilingual keys (`en`/`gu`/`hi`) for WCAG 2.2 AA frontend consumers. | Baseline |
| `NFR-GOV-006` | **Maintainability** | Modular monolith FastAPI package (`governance` schema), Alembic migrations, and SQLite 3 local Termux test parity. | Baseline |
| `NFR-GOV-007` | **Interoperability** | Aligned with ISO 37000 (`SRC-GOV-003`), ISO 37301 (`SRC-GOV-004`), ISO 15489 (`SRC-GOV-005`), and IETF RFC 9457 (`SRC-GOV-007`). | Baseline |
| `NFR-GOV-008` | **Data Integrity** | Cryptographic SHA-256 `payload_hash` on all approved policies, minutes, resolutions, circulars, and decisions; `NUMERIC(14,2)` for configurable limits. | Baseline |
| `NFR-GOV-009` | **Auditability** | 100% of governance writes, approval decisions, authority checks, and confidential access denials streamed to `MOD-19`. | Baseline |
| `NFR-GOV-010` | **Confidentiality** | Zero `DRAFT`, `CONFIDENTIAL_COMMITTEE`, or `RESTRICTED_GOVERNANCE` records exposed through unauthorized APIs, search, or `MOD-18`. | Baseline |
| `NFR-GOV-011` | **Backup & Recovery** | Daily encrypted PostgreSQL backups + WAL PITR targeting `RPO <= 15 min`, `RTO <= 4 hours`. | `[Proposed — Requires Validation]` |
| `NFR-GOV-012` | **Version Consistency** | Optimistic concurrency (`ETag` / `version_int`) prevents lost updates on mutable drafts and in-flight workflow instances. | Baseline |
| `NFR-GOV-013` | **Workflow Reliability** | Atomic stage advancement ensures parallel quorum decisions never double-advance or stall under concurrent approver submissions. | Baseline |
| `NFR-GOV-014` | **Non-Repudiation** | Approved minutes, resolutions, and decisions retain immutable actor, authority proof, and UTC timestamp permanently. | Baseline |

## 26. Analytics and Reporting (`MET-GOV-01`–`MET-GOV-14`)

`MOD-17` owns these 14 operational metric definitions and publishes confidentiality-filtered snapshots to `MOD-18`:

| Metric ID | Metric Name | Calculation Method | Data Source & Time Period | Inclusion / Exclusion & Access |
| :--- | :--- | :--- | :--- | :--- |
| `MET-GOV-01` | **Policy Lifecycle Status** | `COUNT(GovernancePolicy)` grouped by current 7-state status | `GovernancePolicy`; Point-in-time | All non-merged policies; `RL-G01`–`03`, `RL-G13`, `MOD-18` |
| `MET-GOV-02` | **Policies Awaiting Review** | `COUNT(PolicyVersion WHERE status = 'PUBLISHED' AND next_review_date <= now_utc + 30d)` | `PolicyVersion`; Rolling 30d | Excludes `ARCHIVED`/`WITHDRAWN`; `RL-G01`, `RL-G04` |
| `MET-GOV-03` | **Policy Approval Duration** | `AVG(approved_at - submitted_at)` in business hours | `PolicyVersion` + `PolicyApproval`; Quarterly/Annual | `APPROVED` versions only; `RL-G01`, `RL-G02`, `MOD-18` |
| `MET-GOV-04` | **Committee Activity** | `COUNT(GovernanceMeeting WHERE status IN ('CONCLUDED','MINUTES_APPROVED'))` & quorum rate % | `GovernanceMeeting`, `MeetingMinutes`; Annual | Count-only for confidential committees |
| `MET-GOV-05` | **Committee Membership Status** | `COUNT(CommitteeTenure)` split by `ACTIVE`, `EXPIRING_30D`, `EXPIRED` | `CommitteeTenure`; Point-in-time | Excludes `DISSOLVED` committees; `RL-G01`, `RL-G06` |
| `MET-GOV-06` | **Delegation Status** | `COUNT(AuthorityDelegation)` grouped by `ACTIVE`, `EXPIRING_14D`, `EXPIRED`, `REVOKED` | `AuthorityDelegation`; Point-in-time | `RL-G01`–`03`, `RL-G13` only |
| `MET-GOV-07` | **Pending Approvals** | `COUNT(ApprovalInstance WHERE status = 'IN_APPROVAL')` by category & authority | `ApprovalInstance`; Real-time | Scoped to caller authority or `RL-G01`/`02` |
| `MET-GOV-08` | **Approval Turnaround Time** | `AVG` & `P95(completed_at - started_at)` per workflow category | `ApprovalInstance`; Monthly/Quarterly | Completed `APPROVED`/`REJECTED` instances only |
| `MET-GOV-09` | **Overdue Administrative Requests** | `COUNT(ApprovalInstance WHERE status = 'IN_APPROVAL' AND sla_due_at < now_utc)` | `ApprovalInstance`; Real-time | Excludes `WITHDRAWN`; `RL-G01`, `RL-G02`, `RL-G12` |
| `MET-GOV-10` | **Resolution Implementation Status** | `COUNT(ResolutionAction)` grouped by `OPEN`, `IN_PROGRESS`, `OVERDUE`, `COMPLETED` | `ResolutionAction`; Quarterly/Annual | Excludes `CANCELLED` resolutions; dept-scoped for `RL-G10` |
| `MET-GOV-11` | **Compliance Status Summary** | `(COUNT(COMPLIANT) / NULLIF(COUNT(Active Obligations), 0)) * 100` split by `evidence_tier` | `ComplianceObligation`; Cycle/Annual | Strictly segmented by `evidence_tier`; `RL-G11`, `MOD-18` |
| `MET-GOV-12` | **Overdue Compliance Obligations** | `COUNT(ComplianceObligation WHERE status = 'OVERDUE')` by `MOD-08` department | `ComplianceObligation`; Real-time | Excludes active `EXCEPTION_GRANTED` |
| `MET-GOV-13` | **Corrective-Action (CAPA) Progress** | `(COUNT(VERIFIED_CLOSED) / NULLIF(COUNT(Total CAPAs), 0)) * 100` | `CorrectiveAction`; Quarterly | `RL-G11`, `RL-G02`, `RL-G13` |
| `MET-GOV-14` | **Circular Publication History** | `COUNT(AdministrativeCircular WHERE status IN ('PUBLISHED','SUPERSEDED'))` by authority & month | `AdministrativeCircular`; Monthly/Annual | Excludes `DRAFT` circulars; `RL-G01`, `MOD-18` |

## 27. Error Handling (`20` Mandatory Exception Scenarios)

All API errors follow IETF RFC 9457 (`application/problem+json`, `SRC-GOV-007`).

| # | Scenario | Detection | Expected Response & Code | User-Facing Outcome & Record Integrity | Audit Event & Recovery |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Invalid approval authority | `FR-AUTH-008` lookup | `403` `GOV_INVALID_AUTHORITY` | Approval blocked; workflow state unchanged. | `AUTH_CHECK_FAILED`; assign valid authority. |
| 2 | Expired delegation | `expiry_at <= now_utc` | `403` `GOV_DELEGATION_EXPIRED` | Auto-marks `EXPIRED`; blocks decision cleanly. | `DELEGATION_EXPIRED_BLOCK`; renew or route to primary. |
| 3 | Revoked delegation | `status = REVOKED` | `403` `GOV_DELEGATION_REVOKED` | Decision rejected immediately; zero state mutation. | `DELEGATION_REVOKED_BLOCK`; route to primary holder. |
| 4 | Conflicting approval assignments | Overlap/cycle check | `409` `GOV_DELEGATION_CONFLICT` | Blocks conflicting delegation/stage assignment. | `DELEGATION_CONFLICT`; resolve overlap first. |
| 5 | Self-approval attempt | `actor_id == creator_id` | `409` `GOV_SELF_APPROVAL_BLOCKED` | `SoD-GOV-01` rejects decision; request stays pending. | `SOD_SELF_APPROVAL_ALERT`; escalate to alternate approver. |
| 6 | Duplicate policy registration | `UNIQUE(policy_code)` | `409` `GOV_DUPLICATE_POLICY` | Rejects duplicate; preserves existing policy intact. | `POLICY_DUP_BLOCKED`; create new `PolicyVersion` instead. |
| 7 | Invalid policy version | Semver/lineage check | `422` `GOV_INVALID_POLICY_VERSION` | Rejects malformed or regressive version label. | `POLICY_VERSION_INVALID`; supply next valid version. |
| 8 | Unauthorised policy publication | `status != APPROVED` or role check | `409`/`403` `GOV_UNAPPROVED_PUBLISH` | Blocks draft/unapproved policy from going live. | `UNAUTH_PUBLISH_BLOCKED`; complete review & approval. |
| 9 | Committee membership expiry | `end_date < now_utc` | `409` `GOV_TENURE_EXPIRED` | Revokes voting/agenda rights; preserves historical attendance. | `TENURE_EXPIRED_BLOCK`; renew appointment via `WF-GOV-15`. |
| 10 | Invalid committee appointment | Invalid `MOD-01`/`07` or dup role | `422`/`409` `GOV_INVALID_APPOINTMENT` | Blocks appointment; committee roster unchanged. | `APPOINTMENT_REJECTED`; verify principal & tenure dates. |
| 11 | Confidential meeting access denial | Row-level committee BOLA | `403` `GOV_CONFIDENTIAL_DENIED` | Denies read; zero confidential fields returned. | `CONFIDENTIAL_BOLA_ALERT` (-> `MOD-19`); escalate if repeated. |
| 12 | Unapproved minutes publication | `minutes.status != APPROVED` | `409` `GOV_UNAPPROVED_MINUTES` | Blocks publication of `DRAFT`/`UNDER_REVIEW` minutes. | `DRAFT_MINUTES_BLOCKED`; obtain `RL-G06` sign-off. |
| 13 | Duplicate resolution number | `UNIQUE(resolution_no)` | `409` `GOV_DUPLICATE_RESOLUTION` | Sequence generator retries/blocks duplicate number. | `RESOLUTION_NO_COLLISION`; retry with idempotency key. |
| 14 | Resolution cancellation | Formal cancel request | `200` (`CANCELLED`) / `422` | Halts open actions; preserves original resolution immutably. | `RESOLUTION_CANCELLED`; notify owners via `MOD-13`. |
| 15 | Missing compliance evidence | `COMPLIANT` with 0 evidence | `422` `GOV_EVIDENCE_REQUIRED` | Blocks marking obligation `COMPLIANT` without proof. | `COMPLIANCE_NO_EVIDENCE`; attach verified `MOD-19` doc ref. |
| 16 | Expired compliance deadline | `due_date < now_utc` | Auto-flag `OVERDUE` | Marks obligation `OVERDUE`; triggers escalation. | `COMPLIANCE_OVERDUE`; submit late evidence or exception. |
| 17 | Unauthorised document access | Vault ACL & BOLA check | `403` `GOV_DOC_ACCESS_DENIED` | Refuses pre-signed URL; zero object bytes exposed. | `DOC_BOLA_ALERT` (-> `MOD-19`). |
| 18 | Conflicting workflow states | `If-Match` / state guard | `409` `GOV_WORKFLOW_CONFLICT` | Optimistic lock rejects stale concurrent transition. | `WORKFLOW_CONFLICT`; reload latest state & retry. |
| 19 | Failed integration (`MOD-13`/`18`/`19`) | Downstream `503`/timeout | `503` (on `MOD-19` audit) / Outbox queue (`MOD-13`/`18`) | Fail closed if `MOD-19` audit/vault down; queue `MOD-13`/`18` asynchronously. | `INTEGRATION_DEGRADED`; DLQ alert & retry worker. |
| 20 | Attempted modification of approved record | Immutability guard | `409` `GOV_IMMUTABLE_RECORD` | Hard-blocks silent edit of approved policy/minute/resolution/circular. | `IMMUTABLE_TAMPER_ALERT` (-> `MOD-19`); use version/amendment workflow. |

## 28. Audit and Record Integrity

1. **Single Authoritative Audit Architecture (`MOD-19`):** Every governance write, approval decision, authority verification failure, and confidential read denial generates a `GovernanceAuditReference` carrying `payload_hash` and `correlation_id` streamed synchronously/atomically to `MOD-19`.
2. **ISO 15489 Record Integrity (`SRC-GOV-005`):** Approved governance records are cryptographically hashed (`SHA-256`) at approval time, locked against in-place mutation, and retained under explicit disposition schedules.

## 29. Testing and Acceptance Criteria

*(All `20` domain test scenarios below use 100% synthetic data and are marked `Planned` — this is a requirements specification, not an implemented module.)*

### 29.1 Synthetic Test Scenarios (`TS-GOV-001`–`TS-GOV-020`)

| Test ID | Type | Synthetic Scenario | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| `TS-GOV-001` | Positive | `RL-G01` registers synthetic `GovernanceStructure` v1 with 3 bodies; `RL-G03` activates. | Structure transitions `DRAFT -> ACTIVE`; acyclic check passes; audit logged. | `Planned` |
| `TS-GOV-002` | Negative (Cycle) | `RL-G01` attempts to set `Body A -> parent Body B -> parent Body A`. | Rejected (`422`); no DB corruption. | `Planned` |
| `TS-GOV-003` | Positive (Policy) | `RL-G04` drafts policy `POL-SYN-001` v1.0; `RL-G05` endorses; `RL-G03` approves; `RL-G01` publishes. | 7-state progression succeeds; `payload_hash` stored; `MOD-13` event emitted. | `Planned` |
| `TS-GOV-004` | Negative (Immutability) | `RL-G04` or `RL-G01` attempts direct `PATCH` on `PUBLISHED` `POL-SYN-001` v1.0. | Rejected (`409` `GOV_IMMUTABLE_RECORD`); `IMMUTABLE_TAMPER_ALERT` sent to `MOD-19`. | `Planned` |
| `TS-GOV-005` | State Transition (Supersession) | `POL-SYN-001` v2.0 completes review/approval and publishes. | v1.0 atomically becomes `SUPERSEDED` pointing to v2.0; history intact. | `Planned` |
| `TS-GOV-006` | Negative (Unapproved Publish) | `RL-G04` attempts `POST /publish` on `DRAFT` policy and `DRAFT` circular. | Both blocked (`409` `GOV_UNAPPROVED_PUBLISH`). | `Planned` |
| `TS-GOV-007` | Positive & Boundary (Committee) | Create synthetic committee `COM-SYN-01`; member tenure expires at `T0`; member votes at `T0 + 1s`. | Vote blocked (`409` `GOV_TENURE_EXPIRED`); prior attendance preserved. | `Planned` |
| `TS-GOV-008` | Negative (`SoD-GOV-02`) | Committee member marked recused on `AgendaItem-3` attempts to vote/approve its resolution. | Blocked (`409` `GOV_CONFLICT_OF_INTEREST`). | `Planned` |
| `TS-GOV-009` | Positive & Negative (Delegation) | `RL-G03` delegates approval (`<= 50,000`) to delegate; delegate tries self-approval (`SoD-GOV-03`); `RL-G02` approves; delegate attempts `75,000` approval. | Self-approval blocked (`409`); excess limit blocked (`403`); valid `<= 50,000` succeeds. | `Planned` |
| `TS-GOV-010` | Boundary (Expiry/Revocation) | Active delegation is revoked at `T1`; delegate attempts approval at `T1 + 1s`. | Blocked (`403` `GOV_DELEGATION_REVOKED`); earlier lawful decision remains valid. | `Planned` |
| `TS-GOV-011` | RBAC (`BR-AUTH-005`) | `RL-G15` (System Admin) attempts to approve policy, approve delegation, and read `CONFIDENTIAL_COMMITTEE` minutes. | All three blocked (`403`); zero governance authority for SysAdmin. | `Planned` |
| `TS-GOV-012` | Negative (`SoD-GOV-04`) | `RL-G07` (Secretary) drafts minutes and attempts to approve own minutes or publish `DRAFT` minutes. | Blocked (`409`); succeeds only when `RL-G06` (Chairperson) approves. | `Planned` |
| `TS-GOV-013` | Positive (Resolutions) | Quorum met; resolution `RES-SYN-2027-0001` adopted, assigned 2 mandatory actions, completed, then archived. | Unique number minted; cannot mark `COMPLETED` until both actions verified. | `Planned` |
| `TS-GOV-014` | Concurrency (Parallel Quorum) | 3 parallel approvers submit simultaneous `APPROVE` votes for a `quorum=2` stage. | Optimistic lock advances stage exactly once without duplicate outbox events. | `Planned` |
| `TS-GOV-015` | Negative (`SoD-GOV-01`) | `RL-G09` submits `AdministrativeRequest` and attempts to approve it under delegated authority. | Blocked (`409` `GOV_SELF_APPROVAL_BLOCKED`). | `Planned` |
| `TS-GOV-016` | Negative (`SoD-GOV-05` Compliance) | `RL-G10` submits compliance evidence and tries to certify `COMPLIANT`; `RL-G11` tries `COMPLIANT` with 0 evidence. | Both blocked (`409`/`422`); succeeds when independent `RL-G11` verifies valid doc. | `Planned` |
| `TS-GOV-017` | Boundary (Compliance Exception) | Time-bound `ComplianceException` expires at `T2`; daily sweep runs at `T2 + 1m`. | Obligation auto-reverts to `OVERDUE` and escalates via `MOD-13`. | `Planned` |
| `TS-GOV-018` | Confidentiality (BOLA) | Non-member and `RL-G14` query `CONFIDENTIAL_COMMITTEE` meeting and `MOD-18` analytics snapshot. | Direct read returns `403`; `MOD-18` returns count-only with zero confidential text. | `Planned` |
| `TS-GOV-019` | Integration Failure (`503`) | Simulate `MOD-13` outage during policy publication and `MOD-19` audit outage during approval. | `MOD-13` queues cleanly in outbox; `MOD-19` audit outage fails closed (`503`). | `Planned` |
| `TS-GOV-020` | Audit Traceability | Execute full policy -> meeting -> resolution -> circular lifecycle and verify `MOD-19` `GovernanceAuditReference` trail. | 100% of transitions have matching `correlation_id`, `actor_id`, and `payload_hash`. | `Planned` |

### 29.2 Measurable Acceptance Criteria (`AC-GOV-001`–`AC-GOV-012`)

| AC ID | Acceptance Criterion | Verification Basis |
| :--- | :--- | :--- |
| `AC-GOV-001` | Governance structures, bodies, authorities, and workflow templates are 100% data-configurable with zero hardcoded unverified MSUB organs or limits. | `TS-GOV-001`, `TS-GOV-002` |
| `AC-GOV-002` | All 7 policy states, 9 resolution states, and committee/compliance lifecycles block 100% of illegal transitions (`409`). | `TS-GOV-003`, `TS-GOV-005`, `TS-GOV-006`, `TS-GOV-013` |
| `AC-GOV-003` | Approved policies, minutes, resolutions, circulars, and decisions are 100% immutable against silent overwrite (`409` `GOV_IMMUTABLE_RECORD`). | `TS-GOV-004`, `TS-GOV-012` |
| `AC-GOV-004` | All 5 Separation of Duties rules (`SoD-GOV-01`–`05`) and `BR-AUTH-005` (`RL-G15` non-governance) achieve 100% enforcement. | `TS-GOV-008`, `TS-GOV-009`, `TS-GOV-011`, `TS-GOV-012`, `TS-GOV-015`, `TS-GOV-016` |
| `AC-GOV-005` | Expired or revoked delegations fail closed immediately at runtime (`403`) with zero post-revocation approvals. | `TS-GOV-009`, `TS-GOV-010` |
| `AC-GOV-006` | Sequential, conditional, parallel quorum, and delegated approval stages execute deterministically under concurrency. | `TS-GOV-014`, `TS-GOV-015` |
| `AC-GOV-007` | Confidential committee agendas, minutes, and documents never leak through search, `MOD-13` bodies, `MOD-14`, or `MOD-18`. | `TS-GOV-011`, `TS-GOV-018` |
| `AC-GOV-008` | Every compliance obligation carries an explicit 4-tier evidence classification, requires verified evidence for `COMPLIANT`, and enforces time-bound exceptions. | `TS-GOV-016`, `TS-GOV-017` |
| `AC-GOV-009` | Official sequential `resolution_no` and `circular_ref_no` values are minted exclusively upon formal approval with zero duplicates. | `TS-GOV-006`, `TS-GOV-013` |
| `AC-GOV-010` | `MOD-17` delegates notifications (`MOD-13`), shared events (`MOD-14`), central BI (`MOD-18`), and vault/audit (`MOD-19`) with zero duplicate engines. | `TS-GOV-019`, architecture review |
| `AC-GOV-011` | 100% of governance mutations and confidential denials emit correlated, hashed audit references to `MOD-19`. | `TS-GOV-020` |
| `AC-GOV-012` | Repository validator (`tools/project_validator.py --strict-clean`) and unit tests (`unittest discover -s tests -v`) pass with `0` errors and `0` warnings. | Executed QA gate |

## 30. Dependencies and Constraints

- **Upstream Dependencies:** `MOD-01` (identity/JWT), `MOD-07` (faculty refs), `MOD-08` (department master), `MOD-13` (notifications), `MOD-14` (shared event refs), `MOD-19` (vault, IAM, SIEM/audit).
- **Downstream Consumers:** `MOD-03`, `MOD-05`, `MOD-09`, `MOD-10`, `MOD-13`, `MOD-15`, `MOD-16` (authority verification & policy references), `MOD-18` (governance analytics).
- **Constraints:** Zero frontend/UI artifacts; zero invented MSUB statutes, ordinances, committee rosters, or approval limits; PostgreSQL + SQLite Termux parity; 100% synthetic data.

## 31. Risks and Mitigations

| Risk ID | Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| `RSK-GOV-01` | Retrospective tampering with approved minutes, policies, or resolutions. | Low | Critical | Strict immutability guards (`BR-POL-003`), SHA-256 `payload_hash`, and `MOD-19` centralized audit. |
| `RSK-GOV-02` | Unauthorized or self-approved institutional decisions via misconfigured roles. | Medium | Critical | `SoD-GOV-01`–`05`, runtime `FR-AUTH-008` checks, and `BR-AUTH-005` blocking `RL-G15`. |
| `RSK-GOV-03` | Stale/revoked delegation used to sign off an administrative action. | Medium | Critical | Real-time `expiry_at` & `REVOKED` checks on every approval call (`FR-AUTH-006`, `FR-AUTH-007`). |
| `RSK-GOV-04` | Leakage of confidential committee deliberations or inquiry agendas. | Medium | High | Row-level `CONFIDENTIAL_COMMITTEE` ACLs, metadata-only `MOD-13` alerts, and `MOD-14`/`MOD-18` exclusion. |
| `RSK-GOV-05` | Unverified draft policies or circulars mistaken for official directives. | High | High | Hard publish gates (`FR-POL-007`, `FR-CIRC-003`) and official numbering only post-approval (`BR-POL-006`). |
| `RSK-GOV-06` | Unverified legal/regulatory assumptions presented as binding statutory obligations. | Medium | High | Mandatory 4-tier `evidence_tier` taxonomy (`FR-COMP-001`, `FR-COMP-010`). |
| `RSK-GOV-07` | Rigid hardcoded approval chains failing to match actual university bylaws. | Medium | Medium | Fully configurable `GovernanceStructure`, `ApprovalWorkflow`, and `CommitteeMandate` tables. |
| `RSK-GOV-08` | Scope overlap with `MOD-05` finance, `MOD-14` events, or `MOD-19` audit. | Medium | High | Hard module boundaries (`Section 23`) and reference-only cross-module adapters. |
| `RSK-GOV-09` | Bottlenecked approvals stalling university operations. | High | Medium | Configurable SLA deadlines, overdue alerts, escalations (`FR-APP-009`), and temporary acting delegations. |
| `RSK-GOV-10` | Expired committee members continuing to vote on formal resolutions. | Medium | High | Automated `CommitteeTenure` expiry enforcement (`FR-COM-005`, `WF-GOV-17`). |
| `RSK-GOV-11` | Premature deletion of statutory governance records. | Low | High | ISO 15489 retention locks (`FR-CIRC-007`) and soft-archival policy (`BR-APP-006`). |
| `RSK-GOV-12` | Parallel workflow race conditions causing duplicate stage transitions. | Low | Medium | Optimistic locking (`version_int`) + idempotency keys (`NFR-GOV-013`). |

## 32. Assumptions and Open Questions

### 32.1 Assumptions (`ASM-GOV-01`–`ASM-GOV-06`)

- `ASM-GOV-01` (`E4`): `MOD-17` deploys inside the MSU DI FastAPI modular monolith owning the `governance` schema with SQLite Termux parity.
- `ASM-GOV-02` (`E4`): Historical numbering in `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (WP-001) is superseded by canonical `MOD-17 = Governance & Institutional Administration` (`ORQ-GOV-012`).
- `ASM-GOV-03` (`E1`/`E4`): Public MSUB portals (`SRC-GOV-001`, `SRC-GOV-002`) confirm public governance/IQAC/RTI categories exist, while actual statutes, ordinances, committee compositions, and approval ceilings remain configurable inputs (`ORQ-GOV-001`–`004`).
- `ASM-GOV-04` (`E4`): `MOD-19` provides both the encrypted document vault and the authoritative tamper-evident audit store.
- `ASM-GOV-05` (`E4`): Workflow SLA durations, quorum formulas, and retention periods are runtime configuration parameters.
- `ASM-GOV-06` (`E4`): All test scenarios and examples use 100% synthetic data.

### 32.2 Open Questions (`ORQ-GOV-001`–`ORQ-GOV-012`)

| ORQ ID | Open Question | Impacted Section(s) | Required Decision Owner |
| :--- | :--- | :--- | :--- |
| `ORQ-GOV-001` | What official statutory governing bodies, hierarchy levels, and authority codes should be seeded when institutional deployment occurs? | Sections 11.1, 14 | University Governance / Project Owner |
| `ORQ-GOV-002` | What exact financial and administrative delegation ceilings (and sub-delegation allowances) apply to each office? | Sections 11.4, 12 (`BR-AUTH-001`) | Finance (`MOD-05`) & Registrar Office |
| `ORQ-GOV-003` | What official quorum rules and electronic voting rules govern each category of university committee? | Sections 11.3, 11.5 | University Governance Secretariat |
| `ORQ-GOV-004` | Which institutional officers hold final publication authority for university-wide policies vs. department-level circulars? | Sections 11.2, 11.9 | University Administration |
| `ORQ-GOV-005` | What exact numbering syntax (`RES-*`, `CIRC-*`, `POL-*`) should be configured per institutional unit? | Sections 11.2, 11.6, 11.9 | Administrative Records Office |
| `ORQ-GOV-006` | Should `PolicyVersion` acknowledgements be mandatory for all staff/students on specific policy classes (e.g., Code of Conduct, IT Security)? | Section 11.2 (`FR-POL-014`) | Compliance & Legal |
| `ORQ-GOV-007` | What official regulatory compliance calendars (NAAC AQAR, NIRF, AISHE, UGC, RTI annual returns) should be pre-seeded in `ComplianceObligation`? | Section 11.8 (`SRC-GOV-001`) | IQAC & Compliance Officer |
| `ORQ-GOV-008` | What maximum duration should apply to temporary `ComplianceException` waivers before mandatory executive review? | Section 11.8 (`FR-COMP-005`) | Institutional Governance Authority |
| `ORQ-GOV-009` | Should digital cryptographic signatures (e.g., PKI / eSign) be integrated into `MinutesApproval` and `PolicyApproval` in Phase 1 or Phase 2? | Sections 11.2, 11.6, 33 | `MOD-17` & `MOD-19` Architects |
| `ORQ-GOV-010` | What exact ISO 15489 retention schedules (years) apply to minutes, resolutions, circulars, and rejected administrative requests? | Sections 20, 24, 28 | Records Management / Legal |
| `ORQ-GOV-011` | How should public RTI disclosure indexing (`SRC-GOV-002`) map to `PUBLISHED` non-confidential policies, resolutions, and circulars? | Sections 11.2, 11.9, 33 | Public Information Officer / Governance |
| `ORQ-GOV-012` | When will `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be harmonized with canonical `MOD-01`–`MOD-17` numbering? | Section 6 (`ASM-GOV-02`) | Project Owner |

## 33. Future Enhancements

1. **PKI / Digital Signature Integration (Phase 2):** Optional cryptographic signing of approved minutes, resolutions, and circulars coordinated with `MOD-19` (`ORQ-GOV-009`).
2. **Public Proactive Disclosure Portal Feed (Phase 2):** Automated export of strictly `PUBLIC` policies, circulars, and non-confidential resolutions to support statutory transparency/RTI portals (`ORQ-GOV-011`).
3. **AI Policy & Resolution Assistant (`SUB-AI-01` Phase 3):** Authorized RAG search strictly over `PUBLISHED` non-confidential policies and circulars to help staff/students locate active directives without ever indexing `DRAFT` or `CONFIDENTIAL_COMMITTEE` records.
4. **Automated Regulatory Calendar Sync (Phase 3):** Configurable templates for annual higher-education quality assurance cycles (e.g., IQAC/AQAR/NIRF/AISHE) once ratified by institutional stakeholders.

## 34. Requirements Traceability Matrix

| Domain | Functional Requirements | Business Rules | Workflows | Primary Entities | API Endpoints | Test Scenarios | Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Institutional Governance Framework | `FR-GOV-001`–`010` | `BR-GOV-001`–`002` | `WF-GOV-01`–`02` | `GovernanceStructure`, `GovernanceBody`, `GovernanceAuthority`, `AuthorityAssignment` | `#1`–`#6` | `TS-GOV-001`–`002` | `AC-GOV-001` |
| Policy & Regulation Management | `FR-POL-001`–`014` | `BR-POL-001`–`005` | `WF-GOV-06`–`13` | `GovernancePolicy`, `PolicyVersion`, `PolicyReview`, `PolicyApproval`, `PolicyApplicability` | `#11`–`#19` | `TS-GOV-003`–`006` | `AC-GOV-002`, `AC-GOV-003` |
| Committee & Board Management | `FR-COM-001`–`012` | `BR-GOV-003`–`004` | `WF-GOV-14`–`17` | `Committee`, `CommitteeMandate`, `CommitteeMembership`, `CommitteeAppointment`, `CommitteeTenure` | `#20`–`#24` | `TS-GOV-007`–`008` | `AC-GOV-002`, `AC-GOV-004` |
| Delegation of Authority | `FR-AUTH-001`–`010` | `BR-AUTH-001`–`005` | `WF-GOV-03`–`05` | `AuthorityDelegation`, `DelegationApproval` | `#6`–`#10` | `TS-GOV-009`–`011` | `AC-GOV-004`, `AC-GOV-005` |
| Meeting & Agenda Governance | `FR-MEET-001`–`010` | `BR-GOV-005`, `BR-AUTH-006` | `WF-GOV-18`–`20` | `GovernanceMeeting`, `MeetingAgenda`, `AgendaItem`, `MeetingParticipant`, `MeetingAttendance` | `#25`–`#29` | `TS-GOV-011`, `TS-GOV-018` | `AC-GOV-007`, `AC-GOV-010` |
| Minutes, Resolutions & Decisions | `FR-RESO-001`–`010` | `BR-GOV-006`, `BR-POL-003`, `BR-POL-006` | `WF-GOV-21`–`25` | `MeetingMinutes`, `MinutesApproval`, `GovernanceResolution`, `ResolutionAction`, `ResolutionImplementation` | `#30`–`#35` | `TS-GOV-012`–`013` | `AC-GOV-002`, `AC-GOV-003`, `AC-GOV-009` |
| Administrative Workflows & Approvals | `FR-APP-001`–`012` | `BR-APP-001`–`004` | `WF-GOV-26` | `AdministrativeRequest`, `ApprovalWorkflow`, `ApprovalWorkflowStage`, `ApprovalInstance`, `ApprovalDecision` | `#36`–`#40` | `TS-GOV-014`–`015` | `AC-GOV-004`, `AC-GOV-006` |
| Compliance & Obligations | `FR-COMP-001`–`012` | `BR-GOV-007`, `BR-APP-005` | `WF-GOV-27`–`29` | `ComplianceObligation`, `ComplianceEvidenceReference`, `ComplianceReview`, `ComplianceException`, `CorrectiveAction` | `#41`–`#44` | `TS-GOV-016`–`017` | `AC-GOV-008` |
| Circulars, Documents & Reporting | `FR-CIRC-001`–`010` | `BR-POL-006`, `BR-APP-006` | `WF-GOV-30` | `AdministrativeCircular`, `CircularVersion`, `GovernanceDocumentReference`, `GovernanceAuditReference` | `#45`–`#48` | `TS-GOV-018`–`020` | `AC-GOV-009`, `AC-GOV-010`, `AC-GOV-011`, `AC-GOV-012` |

## 35. Glossary

| Term | Definition |
| :--- | :--- |
| **CAPA (Corrective Action)** | Structured remediation plan (`CorrectiveAction`) addressing a `NON_COMPLIANT` compliance review finding. |
| **Delegation of Authority** | Approved, scoped, time-bound transfer of specified approval powers from a primary authority holder to a delegate. |
| **ISO 15489** | International standard for records management governing authenticity, integrity, retention, and disposition. |
| **ISO 37000** | International guidance standard for organizational governance (accountability, oversight, leadership, data & decisions). |
| **ISO 37301** | International standard for compliance management systems (obligations register, controls, monitoring). |
| **Payload Hash** | Cryptographic SHA-256 digest bound to an approved policy, minute, resolution, circular, or decision to detect tampering. |
| **Quorum** | Configurable minimum number or proportion of active voting committee members required to transact formal business. |
| **Resolution** | Uniquely numbered formal decision adopted by a governing body or committee and tracked through implementation. |
| **SoD (Separation of Duties)** | Governance control preventing any single actor from both authoring/submitting and independently approving/certifying a sensitive record. |

## 36. References

| Source ID | Classification | Title & Issuing Organization | Verified URL | Access Date |
| :--- | :--- | :--- | :--- | :--- |
| `SRC-GOV-001` | `E1` | About IQAC & Institutional Governance Navigation — The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/AboutIQAC` | `2027-01-01` |
| `SRC-GOV-002` | `E1` | RTI Act Public Portal — The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/Rti` | `2027-01-01` |
| `SRC-GOV-003` | `E1` | ISO 37000:2021 Governance of Organizations — Guidance (ISO/TC 309) | `https://committee.iso.org/ISO_37000_Governance` | `2027-01-01` |
| `SRC-GOV-004` | `E1` | ISO 37301:2021 Compliance Management Systems — Requirements with Guidance for Use (ISO/TC 309) | `https://committee.iso.org/sites/tc309/home/projects/published/iso-37301-compliance-management.html` | `2027-01-01` |
| `SRC-GOV-005` | `E1` | ISO 15489-1:2016 Information and Documentation — Records Management (ISO/TC 46/SC 11) | `https://committee.iso.org/sites/tc46sc11/home/projects/published/iso-15489-records-management.html` | `2027-01-01` |
| `SRC-GOV-006` | `E1` | OWASP Top 10 API Security Risks (2023 Edition) — OWASP Foundation | `https://api-security.owasp.org/editions/2023/en/0x11-t10/` | `2027-01-01` |
| `SRC-GOV-007` | `E1` | RFC 9457: Problem Details for HTTP APIs — IETF | `https://datatracker.ietf.org/doc/rfc9457/` | `2027-01-01` |
| `SRC-GOV-008` | `E1` | The Digital Personal Data Protection Act, 2023 — MeitY, Government of India | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` |
| `SRC-GOV-009` | `E4` | MSU DI Foundation `v1.0.0`, `MASTER_SRS.md` (`FR-ADMIN-001`), `WP-001`, and `MOD-02`–`MOD-16` Specifications — Divyesh Bambhaniya | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-04: Realigned `1` AI Assistant references from `MOD-20` -> `SUB-AI-01`) without altering unrelated functional requirements.

> **Phase 02 P1 Harmonization Note (`MSU-DI-AUDIT-001`, `COR-05`, 2027-01-01):** All `MOD-17` tables under the canonical `governance` schema standardize exclusively on immutable `UUIDv7` (RFC 9562) surrogate primary keys per `docs/04_DATABASE/DATABASE_STRATEGY.md`; natural identifiers (`circular_no`, `policy_code`, `employee_code`) remain indexed `UNIQUE` business attributes.
