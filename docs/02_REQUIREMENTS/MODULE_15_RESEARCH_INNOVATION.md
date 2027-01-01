# MSU DI — MODULE 15: RESEARCH & INNOVATION MANAGEMENT (SRS)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | MSU DI — Module 15: Research & Innovation Management Software Requirements Specification |
| **Module ID & Name** | `MOD-15` — Research & Innovation Management |
| **Development ID** | `MSU-DI-DEV-015` |
| **Target File Path** | `docs/02_REQUIREMENTS/MODULE_15_RESEARCH_INNOVATION.md` |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`) |
| **Project Tagline** | `ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.` |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (Independent Research & Prototype Context — NOT officially commissioned or endorsed) |
| **Parent Master SRS Reference** | `FR-RES-001` (`docs/02_REQUIREMENTS/MASTER_SRS.md`) |
| **Requirement ID Namespace** | `FR-RIM-001`–`FR-RIM-104`, `NFR-RIM-001`–`NFR-RIM-014`, `WF-RIM-01`–`WF-RIM-28`, `RL-R01`–`RL-R15`, `SoD-RIM-01`–`SoD-RIM-05`, `MET-RIM-01`–`MET-RIM-12`, `TS-RIM-001`–`TS-RIM-018`, `AC-RIM-001`–`AC-RIM-012`, `ORQ-RIM-001`–`ORQ-RIM-012`, `SRC-RIM-001`–`SRC-RIM-011` |
| **Primary Dependencies** | `MOD-01`, `MOD-03`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-09`, `MOD-11`, `MOD-12`, `MOD-13`, `MOD-14`, `MOD-16`, `MOD-17`, `MOD-18`, `MOD-19`, `MOD-20` |
| **Status** | Baseline v1.0.0 (Independent Research, Planning & Prototype Specification) |

### Revision History

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete 35-section SRS for `MOD-15` (Research & Innovation Management) aligned with MSU DI Foundation `v1.0.0` and `MOD-02`–`MOD-14`. |

## 2. Executive Summary

`MOD-15` (Research & Innovation Management) defines the centralized institutional Current Research Information System (CRIS) and innovation lifecycle architecture for MSU DI. It governs the structured administrative progression of university research and innovation along the core pipeline:

`RESEARCH IDEA -> PROPOSAL -> REVIEW & APPROVAL -> PROJECT EXECUTION -> RESEARCH OUTPUT -> PUBLICATION / IP -> IMPACT & KNOWLEDGE SHARING`

Rather than acting as a simplistic project CRUD table, `MOD-15` provides a standards-aligned, auditable, and confidentiality-aware backbone spanning faculty research, student research, interdisciplinary collaboration, sponsored grant references, milestone and deliverable governance, scholarly publication verification, restricted intellectual property (IP) disclosure workflows, ethics approval reference tracking, FAIR research dataset metadata references, and student/faculty innovation and incubation tracking.

`MOD-15` strictly separates **institutional research administration** from the **conduct of scientific research**. It does not replace laboratory information management systems (LIMS), statistical/computational software, external journal peer-review platforms, official financial ledgers (`MOD-05`), institutional identity stores (`MOD-01`), library catalogues (`MOD-11`), or independent ethics committees. Every requirement, schema table, API contract, and workflow in this specification is designed for a modular-monolith FastAPI backend with a dedicated PostgreSQL `research` schema (and SQLite local Termux test parity), enforcing least privilege, separation of duties (`SoD`), and strict zero-leakage controls for unpublished research and confidential IP disclosures.

## 3. Purpose and Objectives

| Objective ID | Objective | Measurable Alignment |
| :--- | :--- | :--- |
| `OBJ-RIM-01` | Standardize the end-to-end administrative lifecycle of faculty, student, departmental, interdisciplinary, and sponsored research projects. | Deterministic 12-state project lifecycle (`FR-RIM-001`–`FR-RIM-025`), 100% transition auditing. |
| `OBJ-RIM-02` | Enforce role-based, conflict-free proposal review, revision tracking, and institutional approval workflows without fabricating official MSUB criteria. | Configurable review rubrics (`FR-RIM-010`–`FR-RIM-017`) and `SoD-RIM-01` enforcement. |
| `OBJ-RIM-03` | Manage research teams, supervision links, and external collaborators by referencing `MOD-01` and `MOD-07` without duplicating identity or HR records. | Zero local credential/HR duplication (`FR-RIM-026`–`FR-RIM-033`). |
| `OBJ-RIM-04` | Track milestones, deliverables, and progress reports while separating self-reported updates from independently verified completion. | Two-tier verification status on milestones/deliverables (`FR-RIM-034`–`FR-RIM-042`). |
| `OBJ-RIM-05` | Maintain administrative funding and grant references linked to `MOD-05` without duplicating official accounting ledgers or banking credentials. | Reference-only funding boundary (`FR-RIM-043`–`FR-RIM-050`). |
| `OBJ-RIM-06` | Operate a verified scholarly publication registry aligned with ISO 26324 (DOI), ORCID, ISSN/ISBN, and `MOD-11` coordination with duplicate detection. | Automated PID validation & duplicate blocking (`FR-RIM-051`–`FR-RIM-061`). |
| `OBJ-RIM-07` | Provide confidential IP disclosure, review, patent-stage tracking, and licensing references with strict legal-status distinction. | 4-stage IP lifecycle & restricted RBAC (`FR-RIM-062`–`FR-RIM-071`, `SoD-RIM-02`). |
| `OBJ-RIM-08` | Maintain controlled research ethics approval references without adjudicating ethics decisions or storing unnecessary participant personal data. | Reference-only ethics guard & expiration alerts (`FR-RIM-072`–`FR-RIM-078`). |
| `OBJ-RIM-09` | Support student/faculty innovation ideas, prototypes, hackathons, mentorship, incubation, and startup tracking integrated with `MOD-14`. | Structured innovation pipeline (`FR-RIM-079`–`FR-RIM-087`). |
| `OBJ-RIM-10` | Register FAIR-aligned dataset metadata and external repository pointers without storing raw scientific datasets in transactional tables. | DataCite 4.5-aligned metadata (`FR-RIM-088`–`FR-RIM-094`). |
| `OBJ-RIM-11` | Govern interdepartmental, interfaculty, and external institutional collaborations with documentary approval gating. | Verified partnership & agreement registry (`FR-RIM-095`–`FR-RIM-100`). |
| `OBJ-RIM-12` | Supply verified, confidentiality-filtered research analytics to `MOD-18` and authorized discovery metadata to `MOD-20`. | Verification-tagged metrics (`FR-RIM-101`–`FR-RIM-104`, `MET-RIM-01`–`MET-RIM-12`). |

## 4. Scope

`MOD-15` encompasses the following functional domains and backend capabilities:

1. **Research Project & Proposal Lifecycle:** Registration, structured proposals (faculty, student, departmental, interdisciplinary, sponsored, collaborative, innovation-oriented), configurable review workflows, revision histories, approval records, active execution tracking, holds, completion, archival, rejection, withdrawal, and cancellation.
2. **Research Teams & Supervision:** Principal Investigator (PI), Co-Investigator (Co-PI), Research Supervisor, Student Researcher, Faculty Researcher, Research Assistant, External Collaborator, Project Administrator, and Authorized Research Reviewer associations referencing `MOD-01` and `MOD-07`.
3. **Milestones & Deliverables:** Milestone planning, dependency linking, planned vs. actual dates, deliverable submission, independent reviewer sign-off, delayed milestone flagging, and weighted progress calculation.
4. **Funding & Grant References:** Administrative references to funding programmes, external/internal funding agencies, grant identifiers, award references, approved budget ceilings (referenced from `MOD-05`), funding periods, and reporting deadlines.
5. **Scholarly Publication Registry:** Journal articles, conference papers, books, book chapters, preprints, technical reports, research theses, and other scholarly outputs with DOI/ISSN/ISBN/ORCID metadata, duplicate detection, open-access status, repository links (`MOD-11`), and explicit verification status.
6. **Intellectual Property (IP) Reference & Workflow System:** Confidential invention disclosures, patent application/publication/grant references, copyright and software/technology outputs, ownership declarations, inventor rosters, IP review decisions, and licensing/commercialization status references.
7. **Research Ethics & Compliance References:** Controlled tracking of ethics approval references, reviewing authority codes, approval dates, validity periods, renewal alerts, and compliance document pointers.
8. **Innovation & Entrepreneurship Ecosystem:** Student and faculty innovation ideas, evaluation workflows, prototype progression, innovation challenges and hackathon outcomes (linked to `MOD-14`), mentorship references, incubation references, startup initiatives, technology transfer references, and innovation awards.
9. **Research Data & Repository Metadata References:** FAIR-aligned dataset descriptions, ownership, access classification, collection periods, persistent identifiers (DOI/Handle), retention rules, and external repository references.
10. **Collaboration Management:** Interdepartmental, interfaculty, and external institutional collaborations, partner references, documentary agreement references, shared membership, and controlled output sharing.
11. **Research Analytics, Audit & Ecosystem Integration:** Verification-level metrics fed to `MOD-18`, event notifications dispatched via `MOD-13`, help desk routing via `MOD-12`, security/trust enforcement via `MOD-19`, and authorized discovery via `MOD-20`.

## 5. Out-of-Scope

To preserve clean bounded contexts across MSU DI and avoid institutional overreach, the following are explicitly **out of scope** for `MOD-15`:

1. **Scientific Research Execution Software:** `MOD-15` does not provide laboratory information management systems (LIMS), electronic lab notebooks (ELN), statistical computing environments, bioinformatics pipelines, or CAD/simulation tools.
2. **External Journal Publishing & Peer-Review Platforms:** `MOD-15` does not host academic journals, manage external manuscript peer review, or independently assign journal impact factors, indexing claims (e.g., Scopus/Web of Science), or peer-review status without authoritative evidence.
3. **Official Financial Ledgers & Accounting (`MOD-05`):** `MOD-15` does not execute fund disbursements, salary/stipend payroll, vendor procurement, tax filings, bank transfers, or double-entry accounting; it stores read-only/administrative grant and budget references synchronized with `MOD-05`.
4. **Master Identity & HR Records (`MOD-01`, `MOD-07`, `MOD-17`):** `MOD-15` does not store authentication credentials, student enrolment master records, faculty employment contracts, or university governance statutes.
5. **Institutional Library Catalogue & Full-Text Repository (`MOD-11`):** `MOD-15` does not replace the OPAC, MARC 21 bibliographic catalogue, or institutional thesis full-text repository owned by `MOD-11`.
6. **Raw Scientific Dataset Storage:** `MOD-15` does not store large binary scientific datasets, genomic files, or raw sensor dumps in transactional database tables; it stores metadata and authorized external repository pointers.
7. **Autonomous Ethics Adjudication & Participant PHI Storage:** `MOD-15` does not make ethical approval decisions, replace an Institutional Ethics Committee (IEC/IRB), or store human-subject clinical/health records or personally identifiable participant data.
8. **Legal Patent Prosecution:** `MOD-15` does not file legal patent applications directly with national/international patent offices (e.g., IPO/WIPO) or confer legal patent protection.
9. **Frontend UI, Visual Design & Styling:** Per project constraints, no HTML, CSS, JavaScript, visual layouts, themes, colors, or UI mockups are defined in this specification.

## 6. Assumptions and Constraints

### 6.1 Architectural & Institutional Assumptions

| Assumption ID | Classification | Statement | Impact if Changed |
| :--- | :--- | :--- | :--- |
| `ASM-RIM-01` | `E4` (Proposed) | `MOD-15` is deployed as an isolated bounded-context module (`research` PostgreSQL schema) within the MSU DI Python/FastAPI modular monolith, with SQLite local test parity on Termux. | Schema namespacing and migration scripts must be adjusted if split into a standalone microservice. |
| `ASM-RIM-02` | `E4` (Proposed) | All internal researchers, supervisors, and reviewers authenticate via `MOD-01` / `MOD-07` SSO tokens; external collaborators authenticate via time-bound, scoped federated or invitation-verified external principal tokens issued by `MOD-19`. | External collaborator onboarding (`WF-RIM-10`) must adapt if a separate external IdP is mandated. |
| `ASM-RIM-03` | `E1` / `E4` | Public MSUB web navigation (`SRC-RIM-001`) indicates institutional research structures (Research & Consultancy Cell, Research Incentivization, Research Policy & Code of Ethics, Academic Integrity Policy, PhDs Awarded, MoUs, SSIP 2.0), but internal approval hierarchies, evaluation rubrics, and IP revenue-sharing policies are not publicly machine-readable and remain configurable parameters (`ORQ-RIM-001`–`ORQ-RIM-012`). | Configurable workflow templates and policy rules will be populated once institutional stakeholders ratify official rules. |
| `ASM-RIM-04` | `E4` (Proposed) | Historical numbering note: `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (WP-001) earlier listed Notifications at `MOD-15`; per `MASTER_SRS.md` (`FR-RES-001`), `MODULE_07`–`MODULE_14`, and this specification, `MOD-13` is Notifications & Communication, `MOD-14` is Events & Opportunities, and `MOD-15` is canonically **Research & Innovation Management**. Existing files are left unmodified (`ORQ-RIM-012`). | Governance register harmonization will be tracked in a dedicated documentation maintenance pass. |
| `ASM-RIM-05` | `E4` (Proposed) | Document attachments (proposal PDFs, milestone evidence, IP disclosure files, MoU scans) are stored in an encrypted object-storage vault managed under `MOD-19` security policies; `MOD-15` stores only immutable object references, SHA-256 checksums, classification tags, and access-control metadata. | Direct file streaming would require separate malware-scanning and DLP middleware. |

### 6.2 Hard Constraints

1. **Zero Fabrication Rule:** No actual MSUB research policies, funding schemes, approval committees, ethics procedures, or institutional partnerships may be invented as verified facts.
2. **Zero Confidential Leakage:** Unpublished proposals, confidential invention disclosures, restricted innovation ideas, and unverified IP records must never appear in public discovery endpoints, `MOD-14` public listings, `MOD-18` public dashboards, or `SUB-AI-01` general AI responses.
3. **Strict Financial Boundary:** `MOD-15` must never store bank account numbers, IFSC codes, payment credentials, or authoritative accounting ledger postings (`MOD-05` owns all financial ledgers).
4. **Strict Verification Honesty:** Self-reported progress, unverified publications, invention disclosures, and draft partnership proposals must always carry explicit verification/stage status labels and must never be misrepresented as verified institutional achievements, peer-reviewed publications, granted patents, or signed MoUs.
5. **DPDP Act 2023 Compliance (`SRC-RIM-010`):** Personal data of researchers, collaborators, and mentors is minimized to institutional purpose; sensitive human-participant research data is prohibited inside `MOD-15`.

## 7. Research Lifecycle

### 7.1 Canonical Project Lifecycle States

`MOD-15` enforces a deterministic 12-state machine for every `ResearchProject` record (combining the primary execution path with controlled terminal exception paths):

| State | Category | Description | Allowed Outgoing Transitions |
| :--- | :--- | :--- | :--- |
| `DRAFT` | Pre-Submission | Initial project/proposal record being authored by PI or Student Researcher. | `SUBMITTED`, `WITHDRAWN` |
| `SUBMITTED` | Intake | Formally submitted for completeness and departmental/research-office screening. | `UNDER_REVIEW`, `WITHDRAWN`, `CANCELLED` |
| `UNDER_REVIEW` | Evaluation | Assigned to authorized reviewers (`RL-R08`) for technical, feasibility, and compliance evaluation. | `REVISION_REQUIRED`, `APPROVED`, `REJECTED`, `WITHDRAWN` |
| `REVISION_REQUIRED` | Rework | Returned to PI/team with mandatory structured review comments; preserves immutable revision snapshot. | `SUBMITTED`, `WITHDRAWN` |
| `APPROVED` | Sanctioned | Formally approved by Authorized Research Approver (`RL-R09`); awaiting kickoff/activation prerequisites (e.g., ethics reference if required). | `ACTIVE`, `CANCELLED` |
| `ACTIVE` | Execution | Ongoing project executing milestones, submitting deliverables, and registering outputs. | `ON_HOLD`, `COMPLETED`, `CANCELLED` |
| `ON_HOLD` | Suspended | Temporarily paused due to ethics expiration, funding suspension, supervisor change, or administrative hold. | `ACTIVE`, `CANCELLED` |
| `COMPLETED` | Output Complete | All mandatory milestones/deliverables submitted and verified; final progress report filed; awaiting formal administrative closure. | `CLOSED`, `ACTIVE` (exceptional administrative reopen with audit reason) |
| `CLOSED` | Terminal (Success) | Formally closed and archived; record becomes read-only except for post-closure publication/IP/impact linkages. | None (terminal; immutable archival state) |
| `REJECTED` | Terminal (Declined) | Declined during review with documented rationale; read-only historical record. | None (terminal) |
| `WITHDRAWN` | Terminal (Voluntary) | Voluntarily withdrawn by PI/applicant prior to approval. | None (terminal) |
| `CANCELLED` | Terminal (Terminated) | Administratively terminated prior to or during execution with mandatory governance justification. | None (terminal) |

### 7.2 Research Project Lifecycle Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT
    DRAFT --> SUBMITTED : Submit Proposal
    DRAFT --> WITHDRAWN : Applicant Withdraws

    SUBMITTED --> UNDER_REVIEW : Assign Reviewers
    SUBMITTED --> WITHDRAWN : Applicant Withdraws
    SUBMITTED --> CANCELLED : Admin Rejects Intake

    UNDER_REVIEW --> REVISION_REQUIRED : Request Revisions
    UNDER_REVIEW --> APPROVED : Approver Sanctions
    UNDER_REVIEW --> REJECTED : Approver Declines
    UNDER_REVIEW --> WITHDRAWN : Applicant Withdraws

    REVISION_REQUIRED --> SUBMITTED : Resubmit Revision
    REVISION_REQUIRED --> WITHDRAWN : Applicant Withdraws

    APPROVED --> ACTIVE : Activate Project
    APPROVED --> CANCELLED : Cancel Before Kickoff

    ACTIVE --> ON_HOLD : Place Hold
    ACTIVE --> COMPLETED : Verify All Deliverables
    ACTIVE --> CANCELLED : Terminate Project

    ON_HOLD --> ACTIVE : Lift Hold
    ON_HOLD --> CANCELLED : Terminate Project

    COMPLETED --> CLOSED : Final Closure & Archive
    COMPLETED --> ACTIVE : Audited Reopen

    CLOSED --> [*]
    REJECTED --> [*]
    WITHDRAWN --> [*]
    CANCELLED --> [*]
```

### 7.3 Lifecycle Functional Requirements

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-001` | The system shall enforce the canonical 12-state `ResearchProject` lifecycle (`DRAFT`, `SUBMITTED`, `UNDER_REVIEW`, `REVISION_REQUIRED`, `APPROVED`, `ACTIVE`, `ON_HOLD`, `COMPLETED`, `CLOSED`, `REJECTED`, `WITHDRAWN`, `CANCELLED`) and reject any unlisted state transition with HTTP `409 Conflict`. | Must | `E4` |
| `FR-RIM-002` | Every state transition shall append an immutable record to `ResearchProjectStatusHistory` capturing previous state, target state, actor `principal_id`, role, UTC timestamp, mandatory justification note, and correlation ID. | Must | `E4` |
| `FR-RIM-003` | Transitioning a project from `APPROVED` to `ACTIVE` shall verify that all required pre-activation gates (e.g., active Principal Investigator, designated supervisor for student projects, and valid `ResearchEthicsReference` when `ethics_required = true`) are satisfied. | Must | `E4` |
| `FR-RIM-004` | Transitioning a project from `COMPLETED` to `CLOSED` shall lock core project metadata, milestones, and deliverables against further modification while permitting authorized post-closure linkage of delayed publications, patents, and impact records. | Must | `E4` |
| `FR-RIM-005` | Placing an `ACTIVE` project into `ON_HOLD` or `CANCELLED` shall require an authorized governance role (`RL-R07` or `RL-R09`), a standardized reason code, and automatic notification dispatch via `MOD-13` to all active team members. | Must | `E4` |

## 8. Proposal Management

`MOD-15` supports structured proposal intake, revision management, and multi-stage role-based evaluation across seven proposal tracks: **Faculty-Led Research**, **Student Research**, **Departmental Research**, **Interdisciplinary Projects**, **Sponsored Research**, **Collaborative Research**, and **Innovation-Oriented Research**. Evaluation criteria and scoring weights are strictly configurable per institutional policy and are never hardcoded as official MSUB rules.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-006` | The system shall allow eligible researchers (`RL-R01`, `RL-R02`, `RL-R03`) to create a `ResearchProposal` specifying proposal track, title, abstract, research domain taxonomy tags, objectives, literature review reference, methodology summary, expected outcomes, and proposed timeline. | Must | `E4` |
| `FR-RIM-007` | A `ResearchProposal` shall capture proposed team composition, supervisor reference (mandatory for `STUDENT_RESEARCH` track), estimated budget reference (`ResearchBudgetReference`), funding source reference (`FundingProgrammeReference`), and ethics applicability flag (`ethics_required`). | Must | `E4` |
| `FR-RIM-008` | The system shall allow attaching supporting proposal documents via `ResearchDocumentReference` (storing object vault URI, MIME type, byte size, SHA-256 checksum, and confidentiality classification) without storing raw binary blobs in relational tables. | Must | `E4` |
| `FR-RIM-009` | Upon submission (`DRAFT -> SUBMITTED`), the system shall validate all mandatory track-specific fields, freeze an immutable version snapshot (`proposal_version`), and emit a submission event to `MOD-13`. | Must | `E4` |
| `FR-RIM-010` | The system shall allow `RL-R06` (Department Research Coordinator) or `RL-R07` (Research Administrator) to assign one or more `RL-R08` (Proposal Reviewer) actors to a submitted proposal while automatically blocking any reviewer who is listed on the proposal team or has a declared conflict of interest (`SoD-RIM-01`). | Must | `E4` |
| `FR-RIM-011` | Assigned `RL-R08` reviewers shall submit structured review evaluations containing configurable criterion assessments, qualitative review comments, risk notes, and a recommendation (`RECOMMEND_APPROVE`, `RECOMMEND_REVISION`, `RECOMMEND_REJECT`). | Must | `E4` |
| `FR-RIM-012` | When revisions are requested (`UNDER_REVIEW -> REVISION_REQUIRED`), the system shall expose non-confidential review feedback to the submitting researcher, increment `proposal_version` upon resubmission, and maintain a complete diffable revision history. | Must | `E4` |
| `FR-RIM-013` | Only `RL-R09` (Authorized Research Approver) shall record the final approval or rejection decision (`APPROVED` or `REJECTED`) with an immutable approval reference number, decision rationale, and timestamp; `RL-R09` shall not approve proposals they authored or co-investigate (`SoD-RIM-01`). | Must | `E4` |
| `FR-RIM-014` | Student research proposals shall require documented endorsement from an assigned `RL-R05` (Research Supervisor) referenced from `MOD-07` before entering `UNDER_REVIEW`. | Must | `E4` |
| `FR-RIM-015` | Proposal evaluation rubrics, minimum reviewer counts, and SLA thresholds shall be stored as versioned institutional configuration metadata rather than hardcoded rules (`ORQ-RIM-002`). | Must | `E4` |
| `FR-RIM-016` | The system shall allow the submitting author to withdraw a proposal (`DRAFT`, `SUBMITTED`, `UNDER_REVIEW`, or `REVISION_REQUIRED` -> `WITHDRAWN`) with a mandatory reason, preserving the withdrawn record for audit history. | Should | `E4` |
| `FR-RIM-017` | The system shall support exporting a structured JSON/Markdown summary package of an approved proposal for downstream institutional archiving and `MOD-17` governance reporting. | Should | `E4` |

## 9. Project Management

Once a proposal reaches `APPROVED` (or is registered under an authorized pre-sanctioned institutional grant intake workflow), `MOD-15` instantiates and governs the canonical `ResearchProject` workspace.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-018` | Upon proposal approval, the system shall generate a canonical `ResearchProject` record with a unique institutional project code (e.g., `MSUDI-RES-YYYY-NNNN`), linking back to its originating `ResearchProposal` ID. | Must | `E4` |
| `FR-RIM-019` | Each `ResearchProject` shall store title, abstract, research domain codes, objectives, methodology summary, Principal Investigator reference (`MOD-07`/`MOD-01`), Co-Investigator references, participating department IDs (`MOD-08`), planned start/end dates, actual start/end dates, confidentiality classification, and current lifecycle status. | Must | `E4` |
| `FR-RIM-020` | The system shall support associating multiple participating departments and faculties (`MOD-08`) with a single `ResearchProject`, automatically flagging projects spanning two or more distinct departments/faculties as `is_interdisciplinary = true`. | Must | `E4` |
| `FR-RIM-021` | The system shall allow authorized project scope or timeline amendments (`ACTIVE` projects) only through an audited change-request record approved by `RL-R07` or `RL-R09`, preserving original baseline dates alongside revised target dates. | Must | `E4` |
| `FR-RIM-022` | The system shall link each `ResearchProject` to its associated funding/grant references, milestones, deliverables, publications, datasets, ethics references, IP disclosures, and collaboration records via strict foreign-key relationships. | Must | `E4` |
| `FR-RIM-023` | The system shall support project completion (`ACTIVE -> COMPLETED`) only when all mandatory deliverables are verified or formally waived with governance approval, and a final completion summary report is submitted. | Must | `E4` |
| `FR-RIM-024` | The system shall support formal project closure and archival (`COMPLETED -> CLOSED`) by `RL-R07` or `RL-R09`, recording final archive retention dates and generating an immutable closure summary snapshot. | Must | `E4` |
| `FR-RIM-025` | The system shall provide filtered project search by domain, department (`MOD-08`), status, funding type, interdisciplinary flag, and date range, strictly enforcing visibility masks so `CONFIDENTIAL` and `RESTRICTED_IP` projects are hidden from unauthorized callers. | Must | `E4` |

## 10. Research Teams and Supervision

`MOD-15` models research collaboration rosters and academic supervision cleanly without duplicating master student identity (`MOD-01`) or faculty HR profiles (`MOD-07`).

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-026` | Every `ResearchProject` shall have a `ResearchTeam` container holding `ResearchMembership` records linked to external `principal_id` references (`MOD-01` for students, `MOD-07` for faculty, `MOD-19` scoped external IDs for external collaborators). | Must | `E4` |
| `FR-RIM-027` | The system shall support distinct project-level `ResearchRoleAssignment` values: `PRINCIPAL_INVESTIGATOR`, `CO_INVESTIGATOR`, `RESEARCH_SUPERVISOR`, `STUDENT_RESEARCHER`, `FACULTY_RESEARCHER`, `RESEARCH_ASSISTANT`, `EXTERNAL_COLLABORATOR`, `PROJECT_ADMINISTRATOR`, and `AUTHORIZED_REVIEWER`. | Must | `E4` |
| `FR-RIM-028` | The system shall enforce that every `ACTIVE` project has exactly one active `PRINCIPAL_INVESTIGATOR` at any point in time; transferring PI responsibility requires approval by `RL-R07`/`RL-R09` and preserves full historical membership dates. | Must | `E4` |
| `FR-RIM-029` | Every student-led research project shall maintain at least one active `ResearchSupervisorReference` pointing to an eligible faculty profile verified via `MOD-07` (`RL-P07` / faculty supervisor reference). | Must | `E4` |
| `FR-RIM-030` | The system shall provide an invitation and acceptance workflow (`WF-RIM-10`) for onboarding internal co-investigators and external collaborators, requiring explicit consent/acceptance and NDA/confidentiality acknowledgement before project workspace access is granted. | Must | `E4` |
| `FR-RIM-031` | The system shall maintain complete temporal participation history (`joined_at`, `left_at`, `membership_status`, `change_reason`) for every team member without physically deleting departed members, preserving accurate historical credit and audit trails. | Must | `E4` |
| `FR-RIM-032` | Project-level data access permissions (read, edit deliverables, view confidential attachments, manage team) shall be derived dynamically from active `ResearchMembership` + `ResearchRoleAssignment` combined with global RBAC roles. | Must | `E4` |
| `FR-RIM-033` | `MOD-15` shall never store local copies of user passwords, residential addresses, payroll records, or employment contracts; researcher display names and affiliations shall be resolved via `MOD-01`/`MOD-07` references or cached read-only display snapshots with TTL. | Must | `E4` |

## 11. Milestones and Deliverables

`MOD-15` distinguishes strictly between **self-reported progress** submitted by researchers and **independently verified completion** confirmed by an authorized supervisor, coordinator, or reviewer.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-034` | The system shall allow the PI (`RL-R03`) or Project Administrator (`RL-R07`) to define ordered `ResearchMilestone` records specifying title, description, weight percentage, planned start/due dates, predecessor milestone dependency (`depends_on_milestone_id`), and mandatory deliverable flag. | Must | `E4` |
| `FR-RIM-035` | The system shall prevent circular milestone dependency graphs (DAG validation) and enforce valid state transitions for milestones: `PLANNED -> IN_PROGRESS -> SUBMITTED_FOR_REVIEW -> VERIFIED_COMPLETED`, with `REVISION_REQUIRED`, `DELAYED`, and `WAIVED` branches. | Must | `E4` |
| `FR-RIM-036` | The system shall automatically flag any `PLANNED` or `IN_PROGRESS` milestone whose `planned_due_date` has elapsed without verified completion as `is_delayed = true` and trigger overdue reminders via `MOD-13`. | Must | `E4` |
| `FR-RIM-037` | Team members shall submit `ResearchDeliverable` artifacts linked to a milestone or project, capturing deliverable type (`REPORT`, `PROTOTYPE_DOC`, `DATASET_META`, `PREPRINT`, `SOFTWARE_REF`, `PRESENTATION`), submission timestamp, version number, and `ResearchDocumentReference`. | Must | `E4` |
| `FR-RIM-038` | Every deliverable submission shall record a `DeliverableReview` workflow performed by an authorized non-submitting reviewer (`RL-R05`, `RL-R06`, `RL-R07`, or `RL-R08`), yielding `VERIFIED`, `REVISION_REQUIRED`, or `REJECTED` (`SoD-RIM-03`). | Must | `E4` |
| `FR-RIM-039` | The system shall allow PIs and student researchers to file periodic `ResearchProgressReport` entries capturing period covered, self-reported percentage complete, accomplishments, blockers, and next-period plan. | Must | `E4` |
| `FR-RIM-040` | The system shall compute and expose two distinct project progress figures: `self_reported_progress_pct` (latest researcher report) and `verified_milestone_progress_pct` (weighted sum of `VERIFIED_COMPLETED` milestones divided by total active milestone weights). | Must | `E4` |
| `FR-RIM-041` | When a deliverable review returns `REVISION_REQUIRED`, the system shall record mandatory actionable feedback, revert the milestone to `REVISION_REQUIRED`, and retain prior deliverable versions immutably. | Must | `E4` |
| `FR-RIM-042` | Completion evidence (`ResearchDocumentReference` or verified output link) shall be mandatory before a milestone can transition to `VERIFIED_COMPLETED` unless explicitly waived by `RL-R09` with an audited justification. | Must | `E4` |

## 12. Funding and Grants

`MOD-15` tracks research funding strictly as an **administrative reference system**. `MOD-05` (Fee & Financial Management) remains the sole system of record for official financial transactions, fee/grant ledgers, disbursements, and accounting statements.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-043` | The system shall maintain a `FundingProgrammeReference` registry recording funding programme name, scheme code, sponsor category (`INTERNAL_SEED`, `GOVERNMENT_NATIONAL`, `GOVERNMENT_STATE`, `INDUSTRY`, `INTERNATIONAL`, `PHILANTHROPIC`), funding agency name, and public reference URL. | Must | `E4` |
| `FR-RIM-044` | The system shall allow `RL-R07` (Research Administrator) or `RL-R03` (PI, subject to admin verification) to register a `ResearchGrantReference` linked to a `ResearchProject`, capturing external grant identifier, award letter reference ID, sanction date, funding start/end dates, and grant status (`APPLIED`, `SANCTIONED`, `ACTIVE`, `EXTENSION_REQUESTED`, `CLOSED`, `DECLINED`). | Must | `E4` |
| `FR-RIM-045` | The system shall store `ResearchBudgetReference` records capturing approved budget ceiling (`NUMERIC(14,2)`), ISO 4217 currency code, budget head category summary, and the canonical `mod05_account_ref_id` linking to `MOD-05` without replicating line-item accounting ledgers. | Must | `E4` |
| `FR-RIM-046` | The system shall track grant reporting deadlines (utilization certificate due dates, technical progress report deadlines, agency audit milestones) and dispatch proactive alerts via `MOD-13` at configurable lead intervals (e.g., 30, 14, and 7 days prior). | Must | `E4` |
| `FR-RIM-047` | The system shall consume read-only budget utilization summary snapshots from `MOD-05` (total sanctioned, total disbursed, remaining balance reference, last-synced timestamp) for administrative visibility without allowing `MOD-15` to mutate financial balances. | Must | `E4` |
| `FR-RIM-048` | The system shall strictly prohibit storing bank account numbers, IFSC/SWIFT codes, payment gateway tokens, tax IDs, or disbursement vouchers inside `MOD-15` entities or attachments. | Must | `E4` |
| `FR-RIM-049` | Funding-period extensions (no-cost extensions or supplemental grant renewals) shall be recorded as versioned updates to `ResearchGrantReference` with documentary sanction reference IDs and full audit logging. | Should | `E4` |
| `FR-RIM-050` | Where student research receives fellowship or scholarship support managed by `MOD-09`, `MOD-15` shall store only a read-only `mod09_welfare_ref_id` pointer without duplicating scholarship eligibility or disbursement workflows. | Should | `E4` |

## 13. Publication Management

`MOD-15` provides a structured scholarly publication registry aligned with ISO 26324 (DOI, `SRC-RIM-003`), ORCID (`SRC-RIM-005`), CERIF (`SRC-RIM-002`), and `MOD-11` (Library Management) bibliographic coordination.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-051` | The system shall support registering scholarly outputs in `ResearchPublication` across canonical types: `JOURNAL_ARTICLE`, `CONFERENCE_PAPER`, `BOOK`, `BOOK_CHAPTER`, `PREPRINT`, `TECHNICAL_REPORT`, `RESEARCH_THESIS`, and `OTHER_SCHOLARLY_OUTPUT`. | Must | `E4` |
| `FR-RIM-052` | Each `ResearchPublication` shall capture title, normalized title hash, abstract, keywords, publication venue (journal/conference/publisher), publication date (or year/month), open-access status (`GOLD`, `GREEN`, `HYBRID`, `BRONZE`, `CLOSED`, `UNKNOWN`), repository URL, linked `ResearchProject` ID (optional), and verification status. | Must | `E4` |
| `FR-RIM-053` | The system shall store ordered `PublicationAuthor` records capturing internal `principal_id` (where applicable), external author name, ORCID iD (validated against ISO 27729 / ORCID 16-digit checksum format per `SRC-RIM-005`), author affiliation text, department reference (`MOD-08`), and corresponding-author flag. | Must | `E4` |
| `FR-RIM-054` | The system shall store normalized scholarly identifiers in `PublicationIdentifier` supporting `DOI` (validated per ISO 26324 syntax `^10\.\d{4,9}/[-._;()/:A-Za-z0-9]+$`), `ISSN` (8-digit with checksum), `EISSN`, `ISBN_10`, `ISBN_13` (with checksum), `ARXIV_ID`, and `HANDLE`. | Must | `E1` |
| `FR-RIM-055` | The system shall normalize DOI strings (stripping `https://doi.org/` or `http://dx.doi.org/` prefixes and lowercasing per `SRC-RIM-005`) and reject syntactically invalid DOIs, ISSNs, or ISBNs with HTTP `422 Unprocessable Entity`. | Must | `E1` |
| `FR-RIM-056` | Before creating a `ResearchPublication`, the system shall execute automated duplicate detection comparing (a) exact normalized `DOI` / `ISBN` / `ARXIV_ID` matches and (b) high-similarity normalized title + publication year + first-author matches, blocking exact identifier duplicates with HTTP `409 Conflict` and flagging fuzzy matches for `RL-R07` review. | Must | `E4` |
| `FR-RIM-057` | Every `ResearchPublication` shall carry an explicit `PublicationVerification` status (`SELF_REPORTED`, `PENDING_VERIFICATION`, `VERIFIED`, `DISPUTED`, `RETRACTED`) recording verifier `principal_id`, verification method (e.g., DOI resolution check, library cross-check with `MOD-11`, documentary proof), and verification timestamp. | Must | `E4` |
| `FR-RIM-058` | The system shall prohibit displaying or asserting external indexing status (e.g., UGC-CARE, Scopus, Web of Science), journal quartile, or peer-review status unless accompanied by an explicit, dated, verifiable evidence source reference (`verification_source_ref`). | Must | `E4` |
| `FR-RIM-059` | Verified publications and theses shall publish read-only metadata synchronization events to `MOD-11` (Library Management) so institutional repository and bibliographic records stay aligned without duplicating `MOD-11`'s OPAC catalogue. | Must | `E4` |
| `FR-RIM-060` | Verified publications authored by faculty (`MOD-07`) shall be exposed via read-only API feed to `MOD-07` (`FR-FAC-043`) so faculty profiles reflect verified institutional outputs without dual entry. | Must | `E4` |
| `FR-RIM-061` | If a publication is later retracted or corrected by its publisher, `RL-R07` shall be able to update its status to `RETRACTED` with an immutable retraction notice reference, automatically excluding it from active verified-output counts in `MOD-18`. | Should | `E4` |

## 14. Intellectual Property

`MOD-15` provides a strictly controlled IP reference and review workflow. It enforces unambiguous legal-stage distinctions and protects confidential inventions from premature public disclosure (which could destroy patent novelty).

### 14.1 Mandatory Legal-Stage Distinction

| IP Stage | Meaning in `MOD-15` | Public Visibility | Legal Protection Claim Allowed? |
| :--- | :--- | :--- | :--- |
| `INVENTION_DISCLOSURE` | Internal confidential report of a potentially novel invention submitted for institutional IP assessment. | **Strictly Confidential** (Inventors, IP Admin, Authorized Reviewers only) | **No** — internal disclosure only. |
| `PATENT_APPLICATION` | Formal patent application filed with a statutory patent office with an official application number and filing date. | **Confidential / Restricted** until statutory publication | **No** — pending examination only. |
| `PUBLISHED_PATENT_APPLICATION` | Patent application officially published by a patent office with a verifiable publication number and date. | **Institutional / Public Metadata** (non-trade-secret fields only) | **No** — published application, not yet granted. |
| `GRANTED_PATENT` | Patent formally granted by a statutory patent office with a verifiable patent grant number and grant date. | **Institutional / Public Metadata** | **Yes** — strictly for the verified jurisdiction and validity term recorded. |

### 14.2 IP Functional Requirements

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-062` | The system shall allow researchers (`RL-R01`, `RL-R02`, `RL-R03`) to submit a confidential `IntellectualPropertyDisclosure` capturing invention title, technical field, problem solved, novelty summary, prior public disclosure check, linked `ResearchProject` ID, IP category (`PATENT_CANDIDATE`, `COPYRIGHT`, `SOFTWARE_TECHNOLOGY`, `INDUSTRIAL_DESIGN`, `TRADEMARK_REF`), and confidential attachment references. | Must | `E4` |
| `FR-RIM-063` | Every `IntellectualPropertyDisclosure` shall record an explicit `IPInventorReference` roster listing all inventors (internal `principal_id` or external collaborator), declared contribution percentage (summing to `100.00%`), and signed ownership/assignment declaration reference. | Must | `E4` |
| `FR-RIM-064` | Every `IntellectualPropertyDisclosure` shall default to `confidentiality_level = RESTRICTED_IP` upon creation; access shall be strictly limited to named inventors, `RL-R10` (IP Administrator), assigned confidential IP reviewers, and `RL-R14` (Security Auditor, metadata-only unless authorized). | Must | `E4` |
| `FR-RIM-065` | The system shall enforce an `IPReview` workflow conducted by `RL-R10` (IP Administrator) and assigned evaluators (`SoD-RIM-02`: no inventor may review or approve their own disclosure), recording patentability/prior-art assessment references and recommendations (`PROCEED_TO_FILING`, `RETURN_FOR_INFO`, `RETAIN_AS_TRADE_SECRET_REF`, `DECLINE_FILING`). | Must | `E4` |
| `FR-RIM-066` | The system shall maintain `PatentReference` records strictly distinguishing the four canonical legal stages (`INVENTION_DISCLOSURE`, `PATENT_APPLICATION`, `PUBLISHED_PATENT_APPLICATION`, `GRANTED_PATENT`), requiring verifiable official filing/publication/grant numbers, jurisdiction code (ISO 3166-1 alpha-2), WIPO IPC classification codes (`SRC-RIM-007`), and official date fields before advancing stages. | Must | `E1` |
| `FR-RIM-067` | The system shall prohibit labeling any record as "Patented" or "Patent Protected" unless `PatentReference.stage = GRANTED_PATENT`, `verification_status = VERIFIED`, and an official patent grant number and jurisdiction are recorded. | Must | `E4` |
| `FR-RIM-068` | The system shall support copyright and software/technology output registrations capturing work type, version/release reference, license type (e.g., SPDX identifier for open-source or proprietary institutional license reference), and statutory registration reference if filed. | Must | `E4` |
| `FR-RIM-069` | The system shall maintain `LicensingReference` records tracking commercialization status (`UNLICENSED`, `UNDER_NEGOTIATION`, `LICENSED_NON_EXCLUSIVE`, `LICENSED_EXCLUSIVE`, `ASSIGNED`, `STARTUP_SPINOUT`), licensee partner reference, agreement reference ID, and effective/expiry dates (financial royalties remain in `MOD-05`). | Must | `E4` |
| `FR-RIM-070` | Every read, export, or modification of a `RESTRICTED_IP` record or its attached `ResearchDocumentReference` shall generate a mandatory high-severity `ResearchAuditEvent` forwarded to `MOD-19`. | Must | `E4` |
| `FR-RIM-071` | Any pre-publication manuscript or dataset linked to an active `INVENTION_DISCLOSURE` or `PATENT_APPLICATION` shall display an automated IP-clearance advisory flag to prevent accidental novelty-destroying public release. | Should | `E4` |

## 15. Research Ethics References

`MOD-15` tracks research ethics clearance strictly as a **controlled administrative reference register**. It does not adjudicate ethical merit, replace an Institutional Ethics Committee (IEC/IRB), or store sensitive human-participant data.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-072` | The system shall maintain `ResearchEthicsReference` records linked to `ResearchProject` capturing ethics category (`HUMAN_PARTICIPANTS`, `ANIMAL_RESEARCH`, `BIOSAFETY`, `DATA_PRIVACY_SENSITIVE`, `EXEMPT_CONFIRMED`), reviewing authority reference code (configurable, never hardcoded to an unverified MSUB committee), and official clearance certificate reference number. | Must | `E4` |
| `FR-RIM-073` | The system shall track `EthicsApprovalStatus` (`NOT_REQUIRED`, `PENDING_SUBMISSION`, `SUBMITTED_EXTERNAL`, `APPROVED_ACTIVE`, `RENEWAL_REQUIRED`, `EXPIRED`, `SUSPENDED`, `REVOKED`) along with approval date, validity start/end dates, and last verification timestamp. | Must | `E4` |
| `FR-RIM-074` | Only `RL-R11` (Research Ethics Reference Administrator) shall verify or update an official `EthicsApprovalStatus` to `APPROVED_ACTIVE`, `SUSPENDED`, or `REVOKED`, citing the external reviewing authority's official reference document (`SoD-RIM-04`). | Must | `E4` |
| `FR-RIM-075` | When `ResearchProject.ethics_required = true`, the system shall block transition to `ACTIVE` unless an `APPROVED_ACTIVE` `ResearchEthicsReference` within its validity period exists, and shall automatically alert `RL-R03`, `RL-R07`, and `RL-R11` via `MOD-13` 30 days before expiry. | Must | `E4` |
| `FR-RIM-076` | If an active project's mandatory ethics approval expires or is `SUSPENDED`/`REVOKED`, the system shall flag the project for immediate `ON_HOLD` review by `RL-R07`/`RL-R11` and log a compliance alert event. | Must | `E4` |
| `FR-RIM-077` | `MOD-15` shall explicitly prohibit uploading or storing human-subject medical records, consent forms containing participant PII, or sensitive personal data (per DPDP Act 2023, `SRC-RIM-010`) inside ethics reference records; only anonymized compliance certificate references and secure external handoff pointers shall be stored. | Must | `E1` |
| `FR-RIM-078` | Where a research project involves human participants, health data, or other sensitive categories, `MOD-15` shall enforce a secure handoff reference to the designated institutional compliance vault (`MOD-19` restricted access policy) rather than ingesting raw participant files. | Must | `E4` |

## 16. Innovation and Entrepreneurship

`MOD-15` provides a structured pipeline for student and faculty innovation ideas, prototypes, hackathons, mentorship, incubation, and startup initiatives, coordinated with `MOD-14` (Events & Opportunities) for innovation challenges and awards.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-079` | The system shall allow students (`RL-R01`) and faculty (`RL-R02`) to submit an `InnovationIdea` specifying title, problem statement, proposed solution, domain tags, team members, confidentiality classification (`INTERNAL_OPEN` or `CONFIDENTIAL_INNOVATION`), and optional origin reference (e.g., `MOD-14` hackathon/challenge ID). | Must | `E4` |
| `FR-RIM-080` | The system shall enforce an `InnovationReview` workflow managed by `RL-R12` (Innovation Coordinator) and assigned evaluators, tracking idea progression states: `SUBMITTED -> SCREENING -> MENTORSHIP_ASSIGNED -> PROTOTYPE_STAGE -> INCUBATION_REFERRED -> GRADUATED_OR_TRANSFERRED` (plus `ARCHIVED` and `DECLINED`). | Must | `E4` |
| `FR-RIM-081` | The system shall track `PrototypeReference` records linked to an `InnovationIdea` or `ResearchProject`, capturing Technology Readiness Level (`TRL-1` through `TRL-9` reference scale), prototype version, build/test milestone dates, demonstration evidence reference, and verification status. | Must | `E4` |
| `FR-RIM-082` | The system shall support assigning internal faculty mentors (`MOD-07`) or verified external/alumni mentors (`MOD-16` reference) to an `InnovationIdea`, recording mentorship session milestone references without duplicating `MOD-16` alumni directories. | Must | `E4` |
| `FR-RIM-083` | The system shall maintain `IncubationReference` records tracking incubation referrals, startup initiative names, legal entity registration reference (if incorporated, never fabricated), incubation stage, and technology transfer handoff links to `IntellectualPropertyDisclosure` / `LicensingReference`. | Must | `E4` |
| `FR-RIM-084` | Innovation ideas marked `CONFIDENTIAL_INNOVATION` shall be strictly restricted to team members, assigned mentors, `RL-R12`, and authorized evaluators, and excluded from public/campus-wide innovation showcases until explicitly cleared by the owners. | Must | `E4` |
| `FR-RIM-085` | `MOD-15` shall consume read-only innovation challenge, hackathon, and award event references from `MOD-14` (`FR-EVT-024`, `FR-EVT-078`) so hackathon outcomes and innovation awards link cleanly to `InnovationIdea` and `PrototypeReference` records. | Must | `E4` |
| `FR-RIM-086` | The system shall support converting a mature `InnovationIdea` into a formal `ResearchProposal` or `IntellectualPropertyDisclosure` while preserving bidirectional provenance links. | Should | `E4` |
| `FR-RIM-087` | Innovation award records stored in `MOD-15` shall distinguish institutional/internal awards from external competition awards and require documentary award verification before inclusion in verified innovation analytics. | Should | `E4` |

## 17. Research Data and Repository References

`MOD-15` implements a FAIR-aligned (`SRC-RIM-006`) and DataCite Metadata Schema 4.5-aligned (`SRC-RIM-004`) metadata registry for research datasets without becoming a raw scientific data lake.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-088` | The system shall maintain `ResearchDatasetReference` and `DatasetMetadata` records linked to `ResearchProject`, capturing dataset title, description, creators (with ORCID where available), subject keywords, collection start/end dates, format/size summary, license (e.g., CC-BY-4.0, CC0, Restricted), and data ownership declaration. | Must | `E1` |
| `FR-RIM-089` | Each `ResearchDatasetReference` shall record an explicit `access_classification` (`OPEN_PUBLIC`, `EMBARGOED`, `INSTITUTIONAL_RESTRICTED`, `CONTROLLED_ACCESS`, `CONFIDENTIAL`) and `availability_status` (`PLANNED`, `COLLECTING`, `DEPOSITED`, `PUBLISHED`, `EMBARGOED`, `WITHDRAWN`). | Must | `E1` |
| `FR-RIM-090` | The system shall store persistent identifiers (`DOI`, `HANDLE`, `ARK`, `ACCESSION_ID`) validated for format, along with a `RepositoryReference` pointing to an authorized institutional (`MOD-11`) or external disciplinary repository (e.g., Zenodo, Dryad, Dataverse, institutional data vault). | Must | `E1` |
| `FR-RIM-091` | `MOD-15` shall prohibit storing raw research datasets or large binary files directly in transactional PostgreSQL tables; maximum inline metadata payload size shall be strictly bounded, and actual dataset bytes shall reside solely in authorized external/object repositories. | Must | `E4` |
| `FR-RIM-092` | Each `ResearchDatasetReference` shall specify mandatory retention metadata (`retention_period_years`, `retention_review_date`, `disposal_or_archive_policy_ref`) aligned with funding agency and DPDP Act 2023 requirements (`SRC-RIM-010`). | Must | `E1` |
| `FR-RIM-093` | Dataset metadata for `OPEN_PUBLIC` published datasets shall be exportable in DataCite 4.5 JSON format (`SRC-RIM-004`) for interoperability with `MOD-11` and institutional discovery services. | Should | `E1` |
| `FR-RIM-094` | If a dataset is `EMBARGOED` (e.g., pending publication or IP review), the system shall enforce `embargo_until_date` visibility controls so only metadata explicitly marked public is visible while access URLs remain restricted until embargo release. | Must | `E4` |

## 18. Collaboration Management

`MOD-15` governs interdepartmental, interfaculty, and external institutional research collaborations with strict documentary evidence gating so unapproved or informal contacts are never misrepresented as formal university partnerships.

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-095` | The system shall support creating `ResearchCollaboration` records across three scopes: `INTERDEPARTMENTAL`, `INTERFACULTY`, and `EXTERNAL_INSTITUTIONAL`, linked to one or more `ResearchProject` records and `MOD-08` organizational units. | Must | `E4` |
| `FR-RIM-096` | The system shall maintain a `ResearchPartnerReference` directory for external universities, research institutes, industry partners, and government laboratories, capturing legal partner name, country (ISO 3166-1), ROR ID (optional persistent organization identifier), partner category, and verification status (`UNVERIFIED`, `VERIFIED`). | Must | `E1` |
| `FR-RIM-097` | Every formal external collaboration shall require a `CollaborationAgreementReference` (e.g., MoU, NDA, Material Transfer Agreement, Sponsored Research Agreement) capturing agreement type, reference number, signing date, effective/expiry dates, approving authority reference (`MOD-17`), and `ResearchDocumentReference`. | Must | `E4` |
| `FR-RIM-098` | The system shall enforce a collaboration lifecycle (`PROPOSED -> UNDER_APPROVAL -> ACTIVE -> EXPIRED -> TERMINATED`), prohibiting any collaboration from entering `ACTIVE` or appearing in institutional partnership counts without a verified `CollaborationAgreementReference` and `RL-R09` approval (`SoD-RIM-05`). | Must | `E4` |
| `FR-RIM-099` | Shared project outputs (publications, datasets, prototypes) associated with a collaboration shall respect explicit sharing permissions (`INTERNAL_ONLY`, `COLLABORATOR_SHARED`, `PUBLIC_VERIFIED`) so external collaborators can access only explicitly authorized records. | Must | `E4` |
| `FR-RIM-100` | The system shall trigger automated renewal alerts via `MOD-13` at 60 and 30 days prior to a `CollaborationAgreementReference.expiry_date` and automatically transition lapsed agreements to `EXPIRED`. | Should | `E4` |

## 19. Module Integration and Ownership

### 19.1 Ecosystem Integration Matrix

| Module | Primary Ownership | `MOD-15` Relationship & Integration Contract | Data Direction & Protocol |
| :--- | :--- | :--- | :--- |
| `MOD-01` | Student Digital Identity | Authoritative student researcher identity references (`principal_id`, enrollment status); `MOD-15` never stores credentials or student master records. | `MOD-01 -> MOD-15` (Read-only REST / OAuth2 service token) |
| `MOD-03` | Academic Management | Academic programme, degree level (UG/PG/PhD), and curriculum course references for student research alignment. | `MOD-03 -> MOD-15` (Read-only REST) |
| `MOD-05` | Fee & Financial Management | Official financial ledgers, grant accounting, disbursements, and utilization totals; `MOD-15` stores only `mod05_account_ref_id` and read-only utilization snapshots. | Bidirectional reference link (`MOD-05` owns ledger; `MOD-15` reads summary) |
| `MOD-07` | Faculty & Professor Portal | Authoritative faculty/supervisor references (`RL-P07`) and read-only consumption of verified `MOD-15` projects/publications (`FR-FAC-043`, `FR-FAC-044`). | Bidirectional REST (`MOD-07` owns faculty profile; `MOD-15` owns project/publication records) |
| `MOD-08` | Department Management | Canonical department, institute, faculty, and research-centre IDs (`org_unit_id`, `FR-DEPT-055`) for affiliation and interdisciplinary tracking. | `MOD-08 -> MOD-15` (Read-only REST + org restructuring events) |
| `MOD-09` | Scholarship & Student Welfare | Read-only cross-reference (`mod09_welfare_ref_id`) for research fellowships or student research welfare grants without duplicating welfare logic. | `MOD-09 -> MOD-15` (Read-only reference) |
| `MOD-11` | Library Management | Coordination of verified publications, theses, DOI/ISBN/ISSN metadata, and institutional repository URIs (`MOD-11` owns OPAC & full-text repository). | Bidirectional metadata sync (Event-driven + REST) |
| `MOD-12` | Student Help Desk | Routing of student/researcher support tickets regarding research portal workflows via configurable help desk catalogue items. | `MOD-15 -> MOD-12` (Ticket reference handoff) |
| `MOD-13` | Notifications & Communication | Sole delivery engine for proposal status alerts, review assignments, overdue milestones, grant deadlines, ethics expiry, and MoU expiry notices. | `MOD-15 -> MOD-13` (Async event producer; zero direct SMTP/SMS in `MOD-15`) |
| `MOD-14` | Events & Opportunities | Research seminars, innovation challenges, hackathons, and competition award references (`FR-EVT-024`, `FR-EVT-078`). | Bidirectional read-only references (`MOD-14` owns event lifecycle; `MOD-15` owns research/innovation outputs) |
| `MOD-15` | Research & Innovation | **System of Record** for research proposals, projects, teams, milestones, deliverables, grant refs, publications, IP workflows, ethics refs, innovation ideas, dataset refs, and collaborations. | Canonical owner (`research` schema) |
| `MOD-16` | Alumni & Placement | Read-only alumni mentor and external alumni research collaborator references. | `MOD-16 -> MOD-15` (Read-only REST) |
| `MOD-17` | Administrative Management | Institutional governance policies, MoU signing authority references, and executive research compliance oversight. | `MOD-17 <-> MOD-15` (Policy refs & executive summaries) |
| `MOD-18` | University Analytics | Sole centralized analytics engine; consumes de-identified, confidentiality-filtered, verification-tagged `ResearchMetricSnapshot` feeds from `MOD-15`. | `MOD-15 -> MOD-18` (Scheduled read-only analytics feed) |
| `MOD-19` | Cybersecurity & Digital Trust | Central IAM policy enforcement, external collaborator identity scoping, encrypted object vault governance, DLP, and SIEM ingestion of `ResearchAuditEvent`. | `MOD-19 <-> MOD-15` (Security enforcement & audit log stream) |
| `SUB-AI-01` | AI University Assistant | Authorized discovery of **strictly public/verified** research projects, publications, and open datasets; hard-blocked from `CONFIDENTIAL` and `RESTRICTED_IP` records. | `MOD-15 -> MOD-20` (Filtered public-only read API) |

### 19.2 Mandatory Ownership Rules

1. `MOD-15` owns research project, proposal, publication-registry, IP-workflow, innovation, and collaboration workflow records.
2. `MOD-15` does **not** own identity records (`MOD-01`, `MOD-07`, `MOD-19`).
3. `MOD-15` does **not** own official financial ledgers or execute payments (`MOD-05`).
4. `MOD-15` does **not** replace the institutional library catalogue or full-text thesis repository (`MOD-11`).
5. `MOD-15` does **not** own university-wide administrative governance or HR statutes (`MOD-17`).
6. `MOD-15` does **not** replace external or institutional scientific data repositories.
7. `MOD-15` does **not** make independent research ethics approval decisions.
8. `MOD-15` strictly enforces confidential IP and unpublished research access restrictions across all APIs, exports, and downstream feeds.
9. `MOD-13` owns all notification channel delivery (email, push, SMS, in-app).
10. `MOD-18` owns centralized university-wide analytics dashboards and BI reporting.

### 19.3 Analytics & Discovery Integration Requirements

| Req ID | Requirement Statement | Priority | Evidence |
| :--- | :--- | :--- | :--- |
| `FR-RIM-101` | `MOD-15` shall generate periodic `ResearchMetricSnapshot` payloads segregated by `verification_level` (`VERIFIED_ONLY` vs. `INCLUDING_UNVERIFIED`) and publish them exclusively to `MOD-18`. | Must | `E4` |
| `FR-RIM-102` | `MOD-15` shall expose a strictly filtered public-discovery read endpoint for `SUB-AI-01` and institutional portals returning only `PUBLIC` visibility records (`ACTIVE`/`COMPLETED`/`CLOSED` non-confidential projects, `VERIFIED` publications, `PUBLISHED_PATENT_APPLICATION`/`GRANTED_PATENT` non-secret metadata, and `OPEN_PUBLIC` datasets). | Must | `E4` |
| `FR-RIM-103` | All outbound asynchronous events from `MOD-15` to `MOD-13`, `MOD-11`, `MOD-18`, and `MOD-19` shall use a transactional outbox pattern with deterministic idempotency keys and zero confidential IP body text in notification payloads. | Must | `E4` |
| `FR-RIM-104` | Every cross-module reference ID (`mod01_student_id`, `mod05_account_ref_id`, `mod07_faculty_id`, `mod08_org_unit_id`, `mod11_bib_id`, `mod14_event_id`) shall be validated against its authoritative owning module at write time (with circuit-breaker fallback queuing where appropriate). | Must | `E4` |

## 20. Roles and RBAC

### 20.1 Role Definitions (`RL-R01`–`RL-R15`)

| Role ID | Role Name | Scope | Primary Responsibilities |
| :--- | :--- | :--- | :--- |
| `RL-R01` | **Student Researcher** | Own proposals, assigned projects, own ideas/outputs | Submit student proposals, innovation ideas, deliverables, progress reports, and publication/IP disclosures. |
| `RL-R02` | **Faculty Researcher** | Own proposals, assigned projects, own outputs | Author faculty/interdisciplinary proposals, register publications, datasets, and IP disclosures. |
| `RL-R03` | **Principal Investigator (PI)** | Own led projects | Manage project execution, team invitations, milestones, deliverables, grant refs, and closure requests. |
| `RL-R04` | **Co-Investigator (Co-PI)** | Assigned projects | Co-author deliverables, progress updates, datasets, and publications within assigned projects. |
| `RL-R05` | **Research Supervisor** | Supervised student projects (`MOD-07` link) | Endorse student proposals, review student milestones/deliverables, monitor supervision compliance. |
| `RL-R06` | **Department Research Coordinator** | Assigned department (`MOD-08`) | Screen departmental proposals, assign reviewers, track departmental milestones and collaborations. |
| `RL-R07` | **Research Administrator** | Institution-wide (non-restricted IP) | Administer research lifecycle, grant refs, publication verification, project holds/closure, and compliance tracking. |
| `RL-R08` | **Proposal Reviewer** | Assigned proposals only | Evaluate assigned proposals, submit structured reviews and recommendations (conflict-checked). |
| `RL-R09` | **Authorized Research Approver** | Institutional / Faculty approval authority | Issue formal approval/rejection decisions on proposals, scope amendments, collaborations, and project closures. |
| `RL-R10` | **IP Administrator** | Confidential IP vault | Manage `RESTRICTED_IP` disclosures, coordinate IP reviews, update verified patent/copyright/licensing stages. |
| `RL-R11` | **Research Ethics Reference Administrator** | Ethics reference register | Verify and update external ethics approval references, validity dates, and compliance hold triggers. |
| `RL-R12` | **Innovation Coordinator** | Innovation & incubation pipeline | Screen innovation ideas, assign mentors, track prototypes (`TRL`), incubation, and `MOD-14` challenge links. |
| `RL-R13` | **Analytics Viewer** | Aggregated, non-confidential metrics only | View de-identified, verification-tagged institutional research metrics (zero access to `RESTRICTED_IP` or unpublished drafts). |
| `RL-R14` | **Security Auditor** | Read-only immutable audit logs | Inspect `ResearchAuditEvent` trails, access logs, and RBAC/SoD compliance reports (no business-record mutation). |
| `RL-R15` | **System Administrator** | Technical configuration & schemas | Manage non-business system settings, integration credentials, and health monitoring (no unauthorized `RESTRICTED_IP` payload read). |

### 20.2 Comprehensive Role-Permission Matrix

Legend: `C` = Create, `R` = Read, `U` = Update, `RV` = Review, `AP` = Approve, `Own` = Own/Team-Scoped, `Asgn` = Assigned-Scoped, `Dept` = Department-Scoped, `All` = Institution-Wide, `Agg` = Aggregated/De-identified Only, `Meta` = Metadata/Audit Only, `—` = Denied.

| Role ID | Create | Read | Update | Review | Approval | Restricted Record Access | Team Membership Access | Confidential IP Access | Audit Permissions |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-R01` | Own (Proposals, Ideas, Outputs) | Own + Public | Own (Draft/Rev) | — | — | Own Only | Own Team Read | Own Disclosures Only | Own Activity Meta |
| `RL-R02` | Own (Proposals, Ideas, Outputs) | Own + Public | Own (Draft/Rev) | — | — | Own Only | Own Team Read | Own Disclosures Only | Own Activity Meta |
| `RL-R03` | Own Project (Milestones, Outputs) | Own Project + Public | Own Project | — | — | Own Project | Manage Own Team | Own Project IP Only | Own Project Meta |
| `RL-R04` | Own Project (Deliverables, Outputs) | Own Project + Public | Own Deliverables | — | — | Own Project | Own Team Read | Named Inventor Only | Own Activity Meta |
| `RL-R05` | Endorsements, Reviews | Supervised + Public | Supervised Reviews | Supervised Deliverables | Student Proposal Endorse | Supervised Only | Supervised Team Read | Named Inventor Only | Supervised Meta |
| `RL-R06` | Reviewer Assignments | Dept + Public | Dept Screening | Dept Screening | — | Dept (Non-IP) | Dept Team Read | — | Dept Activity Meta |
| `RL-R07` | Grants, Verifications, Closures | All (Non-IP) | All (Admin Fields) | Pub/Grant Verification | Operational Holds | Non-IP Restricted | All Team Admin | — | Operational Audit Read |
| `RL-R08` | Review Records | Asgn Proposals | Own Draft Reviews | Asgn Proposals | — | Asgn Only | — | Asgn IP Review Only | — |
| `RL-R09` | Decision Records | All Approval Queue | Decision Notes | Final Review | Proposals, MoUs, Closures | Approval Queue | All Team Read | — (Unless Dual IP Board) | Decision Audit Read |
| `RL-R10` | Patent/License Refs | All IP Records | All IP Records | IP Triage | IP Filing Stage | All IP Records | IP Inventor Roster | Full `RESTRICTED_IP` | IP Access Audit Read |
| `RL-R11` | Ethics Refs | All Ethics Refs | Ethics Status | Ethics Ref Verification | Ethics Ref Status | Ethics Refs Only | — | — | Ethics Audit Read |
| `RL-R12` | Innovation Reviews, Incubation | All Innovation | Innovation Pipeline | Innovation Screening | Incubation Referral | Confidential Ideas | Innovation Teams | — | Innovation Audit Read |
| `RL-R13` | — | Agg + Public | — | — | — | — | — | — | — |
| `RL-R14` | — | Audit Logs (Meta) | — | — | — | Audit Meta Only | Audit Meta Only | Audit Meta Only | Full Read-Only Audit |
| `RL-R15` | System Config | System Health | System Config | — | — | — | — | — | System Ops Logs |

### 20.3 Separation of Duties (`SoD`) Controls

| SoD ID | Control Rule | Technical Enforcement |
| :--- | :--- | :--- |
| `SoD-RIM-01` | **Proposal Author / Reviewer / Approver Separation:** No principal who is the submitter, PI, Co-PI, or supervisor of a `ResearchProposal` may be assigned as `RL-R08` reviewer or execute the `RL-R09` approval decision for that proposal. | Database constraint + service-layer guard comparing `actor_principal_id` against `ResearchMembership` and `created_by`. |
| `SoD-RIM-02` | **IP Inventor / Reviewer Separation:** No inventor listed in `IPInventorReference` may review, approve filing, or alter verification status on their own `IntellectualPropertyDisclosure` or `PatentReference`. | Service-layer check against `ip_inventor_references` before allowing `IPReview` or stage promotion. |
| `SoD-RIM-03` | **Deliverable Submitter / Verifier Separation:** The principal who submits a `ResearchDeliverable` cannot mark that same deliverable or milestone `VERIFIED_COMPLETED`. | Guard comparing `ResearchDeliverable.submitted_by` with `DeliverableReview.reviewer_id`. |
| `SoD-RIM-04` | **Ethics Reference Independence:** A project's PI or Co-PI cannot self-verify their own `ResearchEthicsReference` to `APPROVED_ACTIVE`; verification requires `RL-R11` with an external authority reference ID. | Role gate (`RL-R11` required) + non-membership check on target `ResearchProject`. |
| `SoD-RIM-05` | **Collaboration Agreement Approval Independence:** A project PI proposing an external collaboration cannot self-approve the `CollaborationAgreementReference` to `ACTIVE`; approval requires `RL-R09` with documentary evidence. | Role gate (`RL-R09` required) + non-PI check + mandatory `document_ref_id`. |

## 21. Data Architecture

All `MOD-15` tables reside in the dedicated PostgreSQL schema `research` (mapped cleanly to prefixed tables in SQLite local Termux tests). Financial amounts use exact `NUMERIC(14,2)`; timestamps use `TIMESTAMPTZ` (UTC); primary keys use `UUIDv7` (stored as `UUID` in PostgreSQL / `TEXT` in SQLite).

### 21.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    ResearchProposal ||--o| ResearchProject : spawns
    ResearchProject ||--o{ ResearchProjectStatusHistory : logs
    ResearchProject ||--|| ResearchTeam : has
    ResearchTeam ||--o{ ResearchMembership : contains
    ResearchMembership ||--o{ ResearchRoleAssignment : holds
    ResearchProject ||--o{ ResearchSupervisorReference : supervised_by
    ResearchProject ||--o{ ResearchMilestone : tracks
    ResearchMilestone ||--o{ ResearchDeliverable : produces
    ResearchDeliverable ||--o{ DeliverableReview : verified_by
    ResearchProject ||--o{ ResearchProgressReport : reports
    FundingProgrammeReference ||--o{ ResearchGrantReference : funds
    ResearchProject ||--o{ ResearchGrantReference : funded_by
    ResearchGrantReference ||--o{ ResearchBudgetReference : budgets
    ResearchProject ||--o{ ResearchPublication : outputs
    ResearchPublication ||--o{ PublicationAuthor : authored_by
    ResearchPublication ||--o{ PublicationIdentifier : identified_by
    ResearchPublication ||--o| PublicationVerification : verified_via
    ResearchProject ||--o{ ResearchDatasetReference : generates
    ResearchDatasetReference ||--|| DatasetMetadata : described_by
    RepositoryReference ||--o{ ResearchDatasetReference : hosts
    ResearchProject ||--o{ ResearchEthicsReference : governed_by
    ResearchEthicsReference ||--o{ EthicsApprovalStatus : status_history
    ResearchProject ||--o{ IntellectualPropertyDisclosure : discloses
    IntellectualPropertyDisclosure ||--o{ IPInventorReference : invented_by
    IntellectualPropertyDisclosure ||--o{ IPReview : reviewed_by
    IntellectualPropertyDisclosure ||--o{ PatentReference : tracks_patent
    IntellectualPropertyDisclosure ||--o{ LicensingReference : commercialized_via
    InnovationIdea ||--o{ InnovationReview : evaluated_by
    InnovationIdea ||--o{ PrototypeReference : builds
    InnovationIdea ||--o{ IncubationReference : incubated_via
    ResearchProject ||--o{ ResearchCollaboration : collaborates_in
    ResearchPartnerReference ||--o{ ResearchCollaboration : partners_in
    ResearchCollaboration ||--o{ CollaborationAgreementReference : governed_by
```

### 21.2 Conceptual Entity Catalog (`38` Entities in `research` Schema)

| # | Entity Name | Purpose | Primary Key | Key Attributes | Relationships & Ownership | Key Constraints | Confidentiality | Retention |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `ResearchProject` | Core institutional research project record | `project_id` (UUID) | `project_code`, `title`, `abstract`, `domain_codes[]`, `pi_principal_id`, `dept_ids[]`, `is_interdisciplinary`, `status`, `ethics_required`, `start_date`, `end_date` | Owned by `MOD-15`; links `ResearchProposal`, `MOD-07`, `MOD-08` | `UNIQUE(project_code)`, valid 12-state enum, `end_date >= start_date` | `INTERNAL` / `CONFIDENTIAL` | 15 years post-closure |
| 2 | `ResearchProposal` | Structured proposal & versioned intake record | `proposal_id` (UUID) | `proposal_code`, `track_type`, `proposal_version`, `title`, `objectives`, `methodology_summary`, `expected_outcomes`, `status`, `submitted_by` | Owned by `MOD-15`; optional 1:1 to `ResearchProject` | `UNIQUE(proposal_code, proposal_version)`, immutable once submitted | `CONFIDENTIAL` | 10 years post-decision |
| 3 | `ResearchProjectStatusHistory` | Immutable audit trail of lifecycle state changes | `status_history_id` (UUID) | `project_id`, `from_state`, `to_state`, `actor_principal_id`, `actor_role`, `reason`, `changed_at` | FK -> `ResearchProject` | Append-only (no UPDATE/DELETE) | `INTERNAL` | Permanent (15+ years) |
| 4 | `ResearchTeam` | Logical team container per project | `team_id` (UUID) | `project_id`, `team_name`, `created_at` | 1:1 FK -> `ResearchProject` | `UNIQUE(project_id)` | `INTERNAL` | Same as `ResearchProject` |
| 5 | `ResearchMembership` | Temporal membership of researchers in a team | `membership_id` (UUID) | `team_id`, `principal_id`, `principal_source` (`MOD-01`/`MOD-07`/`MOD-19`), `membership_status`, `joined_at`, `left_at` | FK -> `ResearchTeam` | `left_at IS NULL OR left_at >= joined_at`; no hard delete | `INTERNAL` | 15 years post-closure |
| 6 | `ResearchRoleAssignment` | Specific project role assigned to a member | `role_assignment_id` (UUID) | `membership_id`, `project_role`, `access_scope`, `assigned_by`, `effective_from`, `effective_to` | FK -> `ResearchMembership` | Exactly 1 active `PRINCIPAL_INVESTIGATOR` per active project | `INTERNAL` | 15 years post-closure |
| 7 | `ResearchSupervisorReference` | Links student projects to `MOD-07` supervisors | `supervisor_ref_id` (UUID) | `project_id`, `mod07_faculty_id`, `supervision_role` (`PRIMARY`/`CO_SUPERVISOR`), `endorsed_at`, `status` | FK -> `ResearchProject`; refs `MOD-07` | Mandatory active primary supervisor for `STUDENT_RESEARCH` | `INTERNAL` | 15 years post-closure |
| 8 | `ResearchMilestone` | Planned & tracked execution checkpoints | `milestone_id` (UUID) | `project_id`, `sequence_no`, `title`, `weight_pct`, `planned_due_date`, `actual_completed_at`, `depends_on_milestone_id`, `status`, `is_delayed` | FK -> `ResearchProject`, self-FK `depends_on_milestone_id` | `weight_pct BETWEEN 0 AND 100`, acyclic DAG | `INTERNAL` | 15 years post-closure |
| 9 | `ResearchDeliverable` | Versioned deliverable submissions | `deliverable_id` (UUID) | `milestone_id`, `project_id`, `deliverable_type`, `version_no`, `document_ref_id`, `submitted_by`, `submitted_at`, `verification_status` | FK -> `ResearchMilestone`, `ResearchDocumentReference` | `UNIQUE(milestone_id, deliverable_type, version_no)` | `INTERNAL` / `CONFIDENTIAL` | 15 years post-closure |
| 10 | `DeliverableReview` | Independent review & verification of deliverables | `deliverable_review_id` (UUID) | `deliverable_id`, `reviewer_principal_id`, `decision`, `comments`, `reviewed_at` | FK -> `ResearchDeliverable` | `reviewer_principal_id <> deliverable.submitted_by` (`SoD-RIM-03`) | `INTERNAL` | 15 years post-closure |
| 11 | `ResearchProgressReport` | Periodic self-reported progress updates | `progress_report_id` (UUID) | `project_id`, `reporting_period_start`, `reporting_period_end`, `self_reported_pct`, `summary`, `blockers`, `submitted_by`, `submitted_at` | FK -> `ResearchProject` | `self_reported_pct BETWEEN 0 AND 100` | `INTERNAL` | 10 years post-closure |
| 12 | `FundingProgrammeReference` | Reference catalogue of funding schemes | `programme_ref_id` (UUID) | `programme_code`, `programme_name`, `agency_name`, `sponsor_category`, `reference_url`, `is_active` | Owned by `MOD-15` (reference catalogue) | `UNIQUE(programme_code)` | `PUBLIC` | 15 years |
| 13 | `ResearchGrantReference` | Administrative grant award reference per project | `grant_ref_id` (UUID) | `project_id`, `programme_ref_id`, `external_grant_id`, `award_ref_no`, `sanction_date`, `funding_start`, `funding_end`, `grant_status`, `next_report_due` | FK -> `ResearchProject`, `FundingProgrammeReference` | `funding_end >= funding_start`; zero bank credentials | `INTERNAL` | 15 years post-closure |
| 14 | `ResearchBudgetReference` | Administrative budget ceiling & `MOD-05` link | `budget_ref_id` (UUID) | `grant_ref_id`, `project_id`, `mod05_account_ref_id`, `approved_ceiling`, `currency_code`, `last_synced_utilized`, `synced_at` | FK -> `ResearchGrantReference`; refs `MOD-05` | `approved_ceiling >= 0` (`NUMERIC(14,2)`), read-only utilization | `INTERNAL` | 15 years post-closure |
| 15 | `ResearchPublication` | Canonical scholarly publication record | `publication_id` (UUID) | `project_id` (nullable), `pub_type`, `title`, `normalized_title_hash`, `venue_name`, `pub_date`, `abstract`, `keywords[]`, `open_access_status`, `repository_url`, `mod11_bib_ref_id` | Optional FK -> `ResearchProject`; syncs `MOD-11`, `MOD-07` | Duplicate check on `normalized_title_hash` + identifiers | `PUBLIC` (once verified) | Permanent |
| 16 | `PublicationAuthor` | Ordered author & affiliation list per publication | `pub_author_id` (UUID) | `publication_id`, `author_order`, `principal_id` (nullable), `display_name`, `orcid_id`, `affiliation_text`, `mod08_org_unit_id`, `is_corresponding` | FK -> `ResearchPublication` | `UNIQUE(publication_id, author_order)`, valid ORCID checksum | `PUBLIC` | Permanent |
| 17 | `PublicationIdentifier` | Normalized PIDs (`DOI`, `ISSN`, `ISBN`, etc.) | `pub_identifier_id` (UUID) | `publication_id`, `id_scheme`, `normalized_value`, `raw_value` | FK -> `ResearchPublication` | `UNIQUE(id_scheme, normalized_value)` for unique schemes (`DOI`, `ARXIV_ID`) | `PUBLIC` | Permanent |
| 18 | `PublicationVerification` | Provenance & verification state of publication | `pub_verification_id` (UUID) | `publication_id`, `verification_status`, `verifier_principal_id`, `verification_method`, `verification_source_ref`, `verified_at` | 1:1 FK -> `ResearchPublication` | Mandatory `verification_source_ref` when `VERIFIED` | `INTERNAL` | Permanent |
| 19 | `ResearchDatasetReference` | Registry entry for a research dataset | `dataset_ref_id` (UUID) | `project_id`, `repository_ref_id`, `persistent_id`, `pid_scheme`, `access_classification`, `availability_status`, `embargo_until_date`, `retention_period_years` | FK -> `ResearchProject`, `RepositoryReference` | Zero raw dataset BLOBs; valid PID regex | `PUBLIC` / `RESTRICTED` | Per retention policy |
| 20 | `DatasetMetadata` | FAIR / DataCite 4.5 descriptive metadata | `dataset_meta_id` (UUID) | `dataset_ref_id`, `title`, `description`, `creators_json`, `subjects[]`, `collection_start`, `collection_end`, `license_spdx`, `data_owner_declaration`, `size_summary` | 1:1 FK -> `ResearchDatasetReference` | `collection_end >= collection_start` | `PUBLIC` / `INTERNAL` | Per retention policy |
| 21 | `RepositoryReference` | Authorized institutional/external data repositories | `repository_ref_id` (UUID) | `repo_name`, `repo_type` (`MOD11_INSTITUTIONAL`/`EXTERNAL_TRUSTED`), `base_url`, `pid_prefix`, `is_approved` | Owned by `MOD-15` (reference registry) | `UNIQUE(base_url)` | `PUBLIC` | Permanent |
| 22 | `ResearchEthicsReference` | Controlled ethics clearance reference per project | `ethics_ref_id` (UUID) | `project_id`, `ethics_category`, `authority_code`, `clearance_ref_no`, `approval_date`, `valid_from`, `valid_until`, `compliance_vault_ref` | FK -> `ResearchProject` | `valid_until >= valid_from`; zero participant PII/PHI | `RESTRICTED` | 15 years post-closure |
| 23 | `EthicsApprovalStatus` | Versioned status transitions of ethics clearance | `ethics_status_id` (UUID) | `ethics_ref_id`, `status`, `updated_by_principal_id`, `evidence_doc_ref_id`, `updated_at`, `notes` | FK -> `ResearchEthicsReference` | Append-only; `APPROVED_ACTIVE` requires `RL-R11` (`SoD-RIM-04`) | `RESTRICTED` | 15 years post-closure |
| 24 | `IntellectualPropertyDisclosure` | Confidential invention & IP disclosure record | `ip_disclosure_id` (UUID) | `disclosure_code`, `project_id` (nullable), `ip_category`, `title`, `novelty_summary`, `prior_disclosure_flag`, `confidentiality_level`, `status`, `submitted_by` | Optional FK -> `ResearchProject` | Default `confidentiality_level = RESTRICTED_IP` | `RESTRICTED_IP` | 25 years (patent life+) |
| 25 | `PatentReference` | Official statutory patent-stage tracker | `patent_ref_id` (UUID) | `ip_disclosure_id`, `stage` (`INVENTION_DISCLOSURE`/`PATENT_APPLICATION`/`PUBLISHED_PATENT_APPLICATION`/`GRANTED_PATENT`), `jurisdiction_iso`, `ipc_codes[]`, `application_no`, `publication_no`, `grant_no`, `filing_date`, `grant_date`, `verification_status` | FK -> `IntellectualPropertyDisclosure` | `grant_no` & `grant_date` mandatory for `GRANTED_PATENT` | `RESTRICTED_IP` -> `PUBLIC` (post-pub) | 25 years |
| 26 | `IPInventorReference` | Inventor roster & ownership declarations | `ip_inventor_id` (UUID) | `ip_disclosure_id`, `principal_id` (nullable), `inventor_name`, `contribution_pct`, `ownership_decl_doc_ref_id`, `signed_at` | FK -> `IntellectualPropertyDisclosure` | Sum of `contribution_pct` per disclosure = `100.00` | `RESTRICTED_IP` | 25 years |
| 27 | `IPReview` | Confidential IP triage & patentability review | `ip_review_id` (UUID) | `ip_disclosure_id`, `reviewer_principal_id`, `prior_art_notes`, `recommendation`, `reviewed_at` | FK -> `IntellectualPropertyDisclosure` | `reviewer_principal_id` NOT IN `IPInventorReference` (`SoD-RIM-02`) | `RESTRICTED_IP` | 25 years |
| 28 | `LicensingReference` | Tech transfer & commercialization reference | `licensing_ref_id` (UUID) | `ip_disclosure_id`, `partner_ref_id`, `commercialization_status`, `agreement_ref_no`, `effective_date`, `expiry_date`, `mod05_royalty_ref_id` | FK -> `IntellectualPropertyDisclosure`, `ResearchPartnerReference` | Financial ledger stays in `MOD-05` | `CONFIDENTIAL` | 20 years post-expiry |
| 29 | `InnovationIdea` | Student & faculty innovation submissions | `idea_id` (UUID) | `idea_code`, `title`, `problem_statement`, `proposed_solution`, `domain_tags[]`, `mod14_event_ref_id`, `confidentiality_level`, `stage`, `submitted_by` | Optional ref -> `MOD-14` | Restricted visibility when `CONFIDENTIAL_INNOVATION` | `INTERNAL` / `CONFIDENTIAL` | 10 years |
| 30 | `InnovationReview` | Evaluation & mentorship feedback on ideas | `idea_review_id` (UUID) | `idea_id`, `reviewer_principal_id`, `mentor_principal_id`, `decision`, `feedback`, `reviewed_at` | FK -> `InnovationIdea` | Append-only evaluation log | `CONFIDENTIAL` | 10 years |
| 31 | `PrototypeReference` | Prototype versioning & TRL progress tracker | `prototype_id` (UUID) | `idea_id`, `project_id` (nullable), `prototype_version`, `trl_level` (`1`–`9`), `demo_evidence_doc_ref_id`, `verification_status`, `updated_at` | FK -> `InnovationIdea` / `ResearchProject` | `trl_level BETWEEN 1 AND 9` | `INTERNAL` / `CONFIDENTIAL` | 10 years |
| 32 | `IncubationReference` | Incubation & startup progression reference | `incubation_ref_id` (UUID) | `idea_id`, `incubator_name`, `startup_name`, `registration_ref_no`, `incubation_stage`, `mentor_ref_id`, `admitted_at`, `status` | FK -> `InnovationIdea`; optional ref -> `MOD-16` | Zero fabricated legal incorporation claims | `CONFIDENTIAL` | 15 years |
| 33 | `ResearchPartnerReference` | Directory of external research & industry partners | `partner_ref_id` (UUID) | `partner_name`, `partner_type`, `country_iso`, `ror_id`, `verification_status`, `created_at` | Owned by `MOD-15` | `UNIQUE(partner_name, country_iso)` | `INTERNAL` / `PUBLIC` | 15 years |
| 34 | `ResearchCollaboration` | Interdepartmental & external collaboration link | `collaboration_id` (UUID) | `project_id`, `collaboration_scope`, `partner_ref_id` (nullable), `participating_dept_ids[]`, `sharing_policy`, `status` | FK -> `ResearchProject`, `ResearchPartnerReference` | `ACTIVE` external collaboration requires verified agreement (`SoD-RIM-05`) | `INTERNAL` | 15 years |
| 35 | `CollaborationAgreementReference` | Documentary MoU/NDA/SRA reference | `agreement_ref_id` (UUID) | `collaboration_id`, `agreement_type`, `agreement_ref_no`, `signed_date`, `effective_date`, `expiry_date`, `approver_principal_id`, `document_ref_id`, `status` | FK -> `ResearchCollaboration`, `ResearchDocumentReference` | `expiry_date >= effective_date`; verified `document_ref_id` mandatory | `CONFIDENTIAL` | 15 years post-expiry |
| 36 | `ResearchDocumentReference` | Immutable pointer to `MOD-19` encrypted vault | `document_ref_id` (UUID) | `vault_object_uri`, `file_name`, `mime_type`, `byte_size`, `sha256_checksum`, `classification`, `uploaded_by`, `uploaded_at` | Referenced by proposals, deliverables, IP, ethics, MoUs | `LENGTH(sha256_checksum) = 64`; zero raw BLOBs in SQL | Inherits parent | Inherits parent |
| 37 | `ResearchAuditEvent` | Tamper-evident hash-chained audit trail | `audit_event_id` (UUID) | `event_type`, `entity_type`, `entity_id`, `actor_principal_id`, `actor_role`, `before_hash`, `after_hash`, `prev_event_hash`, `event_hash`, `occurred_at`, `correlation_id` | Owned by `MOD-15`; streamed to `MOD-19` | Strictly append-only; SHA-256 hash chain | `RESTRICTED_AUDIT` | Permanent (15+ years) |
| 38 | `ResearchMetricSnapshot` | Pre-aggregated verified metrics for `MOD-18` | `snapshot_id` (UUID) | `metric_code`, `period_key`, `department_id`, `verification_level`, `metric_value`, `denominator_value`, `computed_at` | Owned by `MOD-15`; consumed by `MOD-18` | Excludes `RESTRICTED_IP` & unpublished draft details | `INTERNAL` / `PUBLIC` | 10 years |

### 21.3 Indexing, Referential Integrity & Transaction Boundaries

1. **Composite & Partial Indexes:**
   - `idx_research_projects_status_dept` on `(status, is_interdisciplinary, start_date)` for operational queues.
   - `uq_active_pi_per_project` partial unique index on `ResearchRoleAssignment(membership_id)` where `project_role = 'PRINCIPAL_INVESTIGATOR' AND effective_to IS NULL` (enforced via project-scoped trigger/constraint).
   - `uq_pub_identifier_scheme_val` unique index on `PublicationIdentifier(id_scheme, normalized_value)` for `DOI` and `ARXIV_ID`.
   - `idx_ip_disclosure_confidentiality` on `IntellectualPropertyDisclosure(confidentiality_level, status, submitted_by)`.
   - `idx_audit_entity_time` on `ResearchAuditEvent(entity_type, entity_id, occurred_at DESC)`.
2. **Transaction Boundaries:**
   - Proposal approval (`WF-RIM-06`) atomically updates `ResearchProposal.status`, inserts `ResearchProject`, creates `ResearchTeam` + initial `ResearchMembership`/`ResearchRoleAssignment`, writes `ResearchProjectStatusHistory`, enqueues outbox events to `MOD-13`, and appends `ResearchAuditEvent` in a single ACID transaction.
   - Deliverable verification (`WF-RIM-14`) atomically inserts `DeliverableReview`, updates `ResearchDeliverable.verification_status`, transitions `ResearchMilestone.status`, recalculates `verified_milestone_progress_pct`, and writes `ResearchAuditEvent`.
   - Optimistic concurrency control (`version_int` column + HTTP `ETag` / `If-Match`) protects all mutable aggregate roots (`ResearchProposal`, `ResearchProject`, `IntellectualPropertyDisclosure`, `InnovationIdea`).

## 22. API Specification

All endpoints follow MSU DI REST conventions: base path `/api/v1/`, JSON payloads (`application/json`), OAuth2/JWT bearer authentication (`MOD-01`/`MOD-07`/`MOD-19`), RFC 9457 (`application/problem+json`) errors, cursor pagination (`?cursor=&limit=`), and `Idempotency-Key` header support on all state-mutating `POST` operations.

### 22.1 Conceptual REST API Catalog (`46` Endpoints)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Key Validation & Errors | Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/proposals` | Create draft research proposal | `RL-R01`, `RL-R02`, `RL-R03` | Req: track, title, abstract, domain, team, budget ref. Res: `201` proposal (`DRAFT`). | `400`/`422` invalid track or missing supervisor ref (`STUDENT_RESEARCH`). | `PROPOSAL_CREATED` |
| 2 | `GET` | `/api/v1/proposals` | List proposals in caller scope | `RL-R01`–`RL-R09` | Query: `status`, `track`, `dept_id`, `cursor`. Res: `200` paginated list. | `403` if querying outside scope; hides other users' drafts. | `PROPOSAL_LISTED` |
| 3 | `GET` | `/api/v1/proposals/{proposal_id}` | Retrieve full proposal & version history | Owner, `RL-R05`–`RL-R09` | Res: `200` proposal + attachments + revision history. | `403` BOLA guard; `404` unknown ID. | `PROPOSAL_READ` |
| 4 | `PATCH` | `/api/v1/proposals/{proposal_id}` | Update `DRAFT` or `REVISION_REQUIRED` proposal | Owner (`RL-R01`–`RL-R03`) | Req: partial fields + `If-Match`. Res: `200` updated proposal. | `409` if state immutable or ETag mismatch. | `PROPOSAL_UPDATED` |
| 5 | `POST` | `/api/v1/proposals/{proposal_id}/endorse` | Supervisor endorses student proposal | `RL-R05` | Req: endorsement note. Res: `200` endorsed metadata. | `403` if not assigned supervisor; `409` wrong state. | `PROPOSAL_ENDORSED` |
| 6 | `POST` | `/api/v1/proposals/{proposal_id}/submit` | Submit proposal for screening/review | Owner (`RL-R01`–`RL-R03`) | Req: confirmation flag. Res: `200` (`SUBMITTED`) + frozen snapshot. | `422` incomplete required fields or missing student endorsement. | `PROPOSAL_SUBMITTED` |
| 7 | `POST` | `/api/v1/proposals/{proposal_id}/assign-reviewers` | Assign conflict-checked reviewers | `RL-R06`, `RL-R07` | Req: `reviewer_principal_ids[]`. Res: `200` (`UNDER_REVIEW`). | `409` `SoD-RIM-01` conflict if reviewer is team member. | `REVIEWERS_ASSIGNED` |
| 8 | `POST` | `/api/v1/proposals/{proposal_id}/reviews` | Submit structured proposal review | `RL-R08` (assigned) | Req: rubric scores, comments, recommendation. Res: `201` review. | `403` unassigned reviewer; `409` `SoD-RIM-01` conflict. | `PROPOSAL_REVIEWED` |
| 9 | `POST` | `/api/v1/proposals/{proposal_id}/request-revision` | Return proposal for mandatory revisions | `RL-R06`, `RL-R07`, `RL-R09` | Req: consolidated revision checklist. Res: `200` (`REVISION_REQUIRED`). | `409` invalid state transition. | `REVISION_REQUESTED` |
| 10 | `POST` | `/api/v1/proposals/{proposal_id}/decision` | Record formal approval or rejection | `RL-R09` | Req: `decision` (`APPROVED`/`REJECTED`), rationale, ref no. Res: `200` + created `project_id` if approved. | `409` `SoD-RIM-01` conflict or missing minimum reviews. | `PROPOSAL_DECIDED` |
| 11 | `POST` | `/api/v1/proposals/{proposal_id}/withdraw` | Voluntarily withdraw proposal | Owner (`RL-R01`–`RL-R03`) | Req: withdrawal reason. Res: `200` (`WITHDRAWN`). | `409` already approved/terminal. | `PROPOSAL_WITHDRAWN` |
| 12 | `GET` | `/api/v1/research/projects` | Search & list research projects | `RL-R01`–`RL-R13` | Query: `status`, `dept_id`, `domain`, `interdisciplinary`, `cursor`. Res: `200` filtered list. | Masks `CONFIDENTIAL` projects for unauthorized roles. | `PROJECTS_LISTED` |
| 13 | `POST` | `/api/v1/research/projects` | Register pre-sanctioned institutional project | `RL-R07`, `RL-R09` | Req: project payload + sanction ref. Res: `201` project (`APPROVED`). | `422` invalid `MOD-07`/`MOD-08` refs. | `PROJECT_CREATED` |
| 14 | `GET` | `/api/v1/research/projects/{project_id}` | Get project workspace summary | Team, `RL-R05`–`RL-R11` | Res: `200` project + progress + linked counts. | `403` BOLA guard on confidential projects. | `PROJECT_READ` |
| 15 | `PATCH` | `/api/v1/research/projects/{project_id}` | Apply approved scope/timeline amendment | `RL-R03`, `RL-R07`, `RL-R09` | Req: amended fields + amendment ref + `If-Match`. Res: `200`. | `409` project `CLOSED` or ETag mismatch. | `PROJECT_UPDATED` |
| 16 | `POST` | `/api/v1/research/projects/{project_id}/transitions` | Execute lifecycle transition (`ACTIVE`, `ON_HOLD`, `COMPLETED`, `CLOSED`, `CANCELLED`) | `RL-R03`, `RL-R07`, `RL-R09` | Req: `target_state`, `reason_code`, `notes`. Res: `200` + history entry. | `409` invalid transition or unmet ethics/deliverable gate. | `PROJECT_STATE_CHANGED` |
| 17 | `GET` | `/api/v1/research/projects/{project_id}/team` | List active & historical team roster | Team, `RL-R05`–`RL-R09` | Res: `200` memberships + roles + supervisor refs. | `403` unauthorized project access. | `TEAM_READ` |
| 18 | `POST` | `/api/v1/research/projects/{project_id}/team/invitations` | Invite internal or external collaborator | `RL-R03`, `RL-R07` | Req: `principal_id` or external email, `project_role`, NDA flag. Res: `201` invite. | `422` duplicate active role; `409` duplicate active PI. | `COLLABORATOR_INVITED` |
| 19 | `POST` | `/api/v1/research/projects/{project_id}/team/invitations/{invite_id}/respond` | Accept or decline team invitation | Invited principal | Req: `action` (`ACCEPT`/`DECLINE`), confidentiality ack. Res: `200` membership. | `403` wrong principal; `410` expired invite. | `INVITE_RESPONDED` |
| 20 | `PATCH` | `/api/v1/research/projects/{project_id}/team/{membership_id}` | Update role or end team membership | `RL-R03`, `RL-R07`, `RL-R09` | Req: `project_role` or `left_at`, `reason`. Res: `200`. | `409` removing sole active PI without replacement. | `TEAM_UPDATED` |
| 21 | `POST` | `/api/v1/research/projects/{project_id}/supervisors` | Assign or update research supervisor reference | `RL-R06`, `RL-R07`, `RL-R09` | Req: `mod07_faculty_id`, `supervision_role`. Res: `201`. | `422` invalid `MOD-07` faculty ID. | `SUPERVISOR_ASSIGNED` |
| 22 | `POST` | `/api/v1/research/projects/{project_id}/milestones` | Create project milestone | `RL-R03`, `RL-R07` | Req: title, weight, planned dates, `depends_on_milestone_id`. Res: `201`. | `422` circular dependency or invalid weight. | `MILESTONE_CREATED` |
| 23 | `GET` | `/api/v1/research/projects/{project_id}/milestones` | List milestones & delay status | Team, `RL-R05`–`RL-R09` | Res: `200` ordered milestones + verified progress %. | `403` unauthorized access. | `MILESTONES_LISTED` |
| 24 | `POST` | `/api/v1/research/projects/{project_id}/deliverables` | Submit deliverable artifact for milestone | Team (`RL-R01`–`RL-R04`) | Req: `milestone_id`, `deliverable_type`, `document_ref_id`. Res: `201`. | `422` invalid document ref; `409` closed project. | `DELIVERABLE_SUBMITTED` |
| 25 | `POST` | `/api/v1/research/deliverables/{deliverable_id}/reviews` | Independently review & verify deliverable | `RL-R05`, `RL-R06`, `RL-R07`, `RL-R08` | Req: `decision` (`VERIFIED`/`REVISION_REQUIRED`/`REJECTED`), comments. Res: `201`. | `409` `SoD-RIM-03` self-verification blocked. | `DELIVERABLE_REVIEWED` |
| 26 | `POST` | `/api/v1/research/projects/{project_id}/progress-reports` | File periodic self-reported progress report | `RL-R01`, `RL-R03`, `RL-R04` | Req: period dates, `self_reported_pct`, summary, blockers. Res: `201`. | `422` pct out of `[0,100]`. | `PROGRESS_REPORTED` |
| 27 | `POST` | `/api/v1/research/projects/{project_id}/grants` | Register administrative grant & budget reference | `RL-R03`, `RL-R07` | Req: programme ref, external grant ID, dates, `mod05_account_ref_id`, ceiling. Res: `201`. | `422` bank/payment fields rejected; invalid `MOD-05` ref. | `GRANT_REGISTERED` |
| 28 | `PATCH` | `/api/v1/research/grants/{grant_ref_id}` | Update grant period, status, or reporting deadlines | `RL-R07` | Req: revised `funding_end`, status, sanction doc ref. Res: `200`. | `409` immutable closed grant; `422` invalid dates. | `GRANT_UPDATED` |
| 29 | `GET` | `/api/v1/research/projects/{project_id}/grants` | Retrieve grant references & `MOD-05` utilization snapshot | `RL-R03`, `RL-R06`, `RL-R07`, `RL-R09` | Res: `200` grant refs + read-only `MOD-05` summary. | `403` non-authorized caller. | `GRANT_READ` |
| 30 | `POST` | `/api/v1/publications` | Register scholarly publication | `RL-R01`–`RL-R04`, `RL-R07` | Req: type, title, authors, identifiers (`DOI`/`ISBN`/`ISSN`), open-access. Res: `201` (`SELF_REPORTED`). | `422` invalid DOI/ORCID/ISBN; `409` duplicate identifier. | `PUBLICATION_CREATED` |
| 31 | `GET` | `/api/v1/publications` | Search publication registry | All authenticated + `MOD-20` (verified public) | Query: `doi`, `orcid`, `dept_id`, `verification_status`, `year`. Res: `200`. | Unauthenticated/public calls restricted to `VERIFIED` only. | `PUBLICATION_SEARCHED` |
| 32 | `POST` | `/api/v1/publications/{publication_id}/verify` | Verify, dispute, or retract publication metadata | `RL-R07` | Req: `verification_status`, `verification_method`, `verification_source_ref`. Res: `200` + `MOD-11` sync. | `422` missing source ref for `VERIFIED`. | `PUBLICATION_VERIFIED` |
| 33 | `POST` | `/api/v1/research/ip/disclosures` | Submit confidential IP / invention disclosure | `RL-R01`, `RL-R02`, `RL-R03` | Req: title, category, novelty summary, inventors (100% sum), doc refs. Res: `201` (`RESTRICTED_IP`). | `422` inventor share != 100%; missing ownership decl. | `IP_DISCLOSED` |
| 34 | `GET` | `/api/v1/research/ip/disclosures/{ip_disclosure_id}` | View confidential IP disclosure | Named inventors, `RL-R10`, assigned IP reviewer | Res: `200` confidential disclosure + reviews + patent refs. | `403` strict BOLA block + security alert on unauthorized probe. | `IP_RECORD_ACCESSED` |
| 35 | `POST` | `/api/v1/research/ip/disclosures/{ip_disclosure_id}/reviews` | Submit confidential IP review decision | `RL-R10`, assigned IP reviewer | Req: prior-art notes, recommendation. Res: `201`. | `409` `SoD-RIM-02` inventor self-review blocked. | `IP_REVIEWED` |
| 36 | `POST` | `/api/v1/research/ip/disclosures/{ip_disclosure_id}/patents` | Record or advance statutory patent stage | `RL-R10` | Req: stage, jurisdiction, WIPO IPC codes, official filing/pub/grant no & dates. Res: `201`/`200`. | `422` missing grant number for `GRANTED_PATENT`. | `PATENT_STAGE_UPDATED` |
| 37 | `POST` | `/api/v1/research/ip/disclosures/{ip_disclosure_id}/licenses` | Register licensing or commercialization reference | `RL-R10` | Req: partner ref, status, agreement ref, dates, `mod05_royalty_ref_id`. Res: `201`. | `422` invalid partner or dates. | `IP_LICENSE_RECORDED` |
| 38 | `POST` | `/api/v1/research/projects/{project_id}/ethics-references` | Register or update ethics approval reference | `RL-R03` (draft), `RL-R11` (verify/update) | Req: category, authority code, clearance no, validity dates, doc ref. Res: `201`/`200`. | `409` `SoD-RIM-04` PI self-verification blocked; `422` PII detected. | `ETHICS_REF_UPDATED` |
| 39 | `POST` | `/api/v1/research/innovation/ideas` | Submit student/faculty innovation idea | `RL-R01`, `RL-R02` | Req: title, problem/solution, team, confidentiality, optional `MOD-14` event ref. Res: `201`. | `422` missing problem/solution. | `IDEA_SUBMITTED` |
| 40 | `POST` | `/api/v1/research/innovation/ideas/{idea_id}/reviews` | Evaluate idea & assign mentorship/progression | `RL-R12`, assigned evaluator | Req: decision, feedback, optional `mentor_principal_id`. Res: `201`. | `403` unauthorized evaluator. | `IDEA_REVIEWED` |
| 41 | `POST` | `/api/v1/research/innovation/ideas/{idea_id}/prototypes` | Register or update prototype TRL & evidence | Idea team, `RL-R12` | Req: version, `trl_level` (1–9), demo evidence doc ref. Res: `201`. | `422` TRL out of `[1,9]`. | `PROTOTYPE_RECORDED` |
| 42 | `POST` | `/api/v1/research/innovation/ideas/{idea_id}/incubation` | Record incubation referral or startup reference | `RL-R12` | Req: incubator name, startup name, stage, optional reg ref. Res: `201`. | `409` unreviewed idea cannot skip screening. | `INCUBATION_RECORDED` |
| 43 | `POST` | `/api/v1/research/collaborations` | Register collaboration & agreement reference | `RL-R03`, `RL-R06`, `RL-R07`, `RL-R09` | Req: `project_id`, scope, partner ref, agreement ref + doc ref. Res: `201`. | `409` `SoD-RIM-05` external `ACTIVE` requires `RL-R09` + agreement doc. | `COLLABORATION_CREATED` |
| 44 | `POST` | `/api/v1/research/datasets` | Register FAIR/DataCite 4.5 dataset metadata | Team (`RL-R01`–`RL-R04`), `RL-R07` | Req: `project_id`, `repository_ref_id`, PID, DataCite metadata, access class, retention. Res: `201`. | `422` raw data upload attempt or invalid PID/license. | `DATASET_REGISTERED` |
| 45 | `GET` | `/api/v1/research/analytics/snapshots` | Retrieve verification-tagged research metrics | `RL-R13`, `MOD-18` service | Query: `metric_code`, `period_key`, `verification_level`. Res: `200` snapshots. | Zero confidential/unpublished record leakage. | `ANALYTICS_QUERIED` |
| 46 | `GET` | `/api/v1/research/audit-events` | Query immutable hash-chained audit trail | `RL-R14`, `MOD-19` service | Query: `entity_type`, `entity_id`, `actor_id`, `from`, `to`, `cursor`. Res: `200`. | `403` strictly restricted to `RL-R14` and `MOD-19`. | `AUDIT_LOG_QUERIED` |

## 23. Workflow Specifications

### 23.1 Proposal Review & Project Approval Flowchart

```mermaid
flowchart TD
    A["Researcher Creates Proposal (DRAFT)"] --> B{"Track = STUDENT_RESEARCH?"}
    B -->|Yes| C["Supervisor (RL-R05) Endorses Proposal"]
    B -->|No| D["Submit Proposal (SUBMITTED)"]
    C --> D
    D --> E["Coordinator/Admin (RL-R06/RL-R07) Screens & Assigns Reviewers"]
    E --> F{"SoD-RIM-01 Conflict Check"}
    F -->|Conflict Found| E
    F -->|Clear| G["Reviewers (RL-R08) Evaluate (UNDER_REVIEW)"]
    G --> H{"Approver (RL-R09) Decision"}
    H -->|Revision Required| I["Return to Author (REVISION_REQUIRED)"]
    I --> D
    H -->|Rejected| J["Mark REJECTED (Terminal)"]
    H -->|Approved| K["Create ResearchProject (APPROVED) + Team + Notify MOD-13"]
    K --> L{"Ethics Required?"}
    L -->|Yes| M["Verify APPROVED_ACTIVE Ethics Ref (RL-R11)"]
    L -->|No| N["Activate Project (ACTIVE)"]
    M --> N
```

### 23.2 Confidential IP Disclosure & Review Sequence Diagram

```mermaid
sequenceDiagram
    actor INV as Inventor (RL-R01/02/03)
    participant API as MOD-15 IP Service
    participant VAULT as MOD-19 Encrypted Vault
    participant IPADM as IP Admin (RL-R10)
    participant MOD13 as MOD-13 Notifications
    participant AUDIT as ResearchAuditEvent / MOD-19

    INV->>VAULT: Upload confidential disclosure file (encrypted)
    VAULT-->>INV: Return document_ref_id + SHA-256
    INV->>API: POST /api/v1/research/ip/disclosures (RESTRICTED_IP, inventors=100%)
    API->>API: Validate inventor shares & set RESTRICTED_IP
    API->>AUDIT: Log IP_DISCLOSED (high-severity)
    API->>MOD13: Dispatch metadata-only alert to RL-R10 (no IP title/body)
    API-->>INV: 201 Created (disclosure_code)
    IPADM->>API: POST /api/v1/research/ip/disclosures/{id}/reviews
    API->>API: Enforce SoD-RIM-02 (reviewer not in inventors)
    API->>AUDIT: Log IP_REVIEWED
    API->>MOD13: Notify inventor of review outcome (metadata-only)
    API-->>IPADM: 201 Created (IPReview)
```

### 23.3 Detailed Workflow Catalog (`28` Workflows: `WF-RIM-01`–`WF-RIM-28`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Core Steps & Data Changes | Authorization & Failure Conditions | Audit Events & Expected Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `WF-RIM-01` | **Student Submits a Research Idea** | Student initiates idea/proposal draft; active `MOD-01` identity. | `RL-R01` | 1. Select `STUDENT_RESEARCH` or innovation track. 2. Enter title, abstract, objectives, and proposed supervisor (`MOD-07`). 3. Persist `ResearchProposal` (`DRAFT`) or `InnovationIdea` (`SUBMITTED`). | Auth: `RL-R01`. Fails `422` if mandatory fields or supervisor ref invalid. | `PROPOSAL_CREATED` / `IDEA_SUBMITTED`; draft saved for endorsement. |
| `WF-RIM-02` | **Faculty Creates a Research Proposal** | Faculty initiates new research proposal; active `MOD-07` profile. | `RL-R02`, `RL-R03` | 1. Choose track (`FACULTY`, `INTERDISCIPLINARY`, `SPONSORED`, `COLLABORATIVE`). 2. Populate methodology, timeline, team, budget ref, ethics flag, and `ResearchDocumentReference`. 3. Save `ResearchProposal` (`DRAFT`). | Auth: `RL-R02`/`RL-R03`. Fails `422` on invalid `MOD-08` dept IDs or checksums. | `PROPOSAL_CREATED`; editable draft persisted with `version=1`. |
| `WF-RIM-03` | **Proposal Submission** | Author invokes submit on `DRAFT` or `REVISION_REQUIRED` proposal; student track has `RL-R05` endorsement. | `RL-R01`–`RL-R03` | 1. Validate completeness & attachments. 2. Freeze immutable `proposal_version` snapshot. 3. Transition `-> SUBMITTED`. 4. Emit `MOD-13` intake alert to `RL-R06`/`RL-R07`. | Auth: proposal owner. Fails `422` missing endorsement/fields; `409` invalid state. | `PROPOSAL_SUBMITTED`; queued for screening. |
| `WF-RIM-04` | **Proposal Review** | Proposal is `SUBMITTED`; coordinator assigns conflict-free reviewers. | `RL-R06`, `RL-R07`, `RL-R08` | 1. Run `SoD-RIM-01` check and transition `SUBMITTED -> UNDER_REVIEW`. 2. Assigned `RL-R08` reads proposal and submits rubric scores, comments, and recommendation. 3. Persist review record. | Auth: `RL-R06`/`RL-R07` assign; assigned `RL-R08` reviews. Fails `409` on `SoD-RIM-01` conflict. | `REVIEWERS_ASSIGNED`, `PROPOSAL_REVIEWED`; evaluations recorded. |
| `WF-RIM-05` | **Revision Request** | Reviewer/Approver identifies remediable gaps during `UNDER_REVIEW`. | `RL-R06`, `RL-R07`, `RL-R09` | 1. Compile structured revision items. 2. Transition `UNDER_REVIEW -> REVISION_REQUIRED`. 3. Notify author via `MOD-13`. 4. Author edits and resubmits (`proposal_version + 1`). | Auth: `RL-R06`/`RL-R07`/`RL-R09`. Fails `409` if proposal not `UNDER_REVIEW`. | `REVISION_REQUESTED`; prior snapshot preserved immutably. |
| `WF-RIM-06` | **Proposal Approval** | Minimum required reviews completed in `UNDER_REVIEW`. | `RL-R09` | 1. Verify `SoD-RIM-01`. 2. Record `APPROVED` decision + sanction ref. 3. Atomically trigger `WF-RIM-07` (`ResearchProject` creation) and notify team via `MOD-13`. | Auth: `RL-R09`. Fails `409` on `SoD-RIM-01` violation or incomplete reviews. | `PROPOSAL_DECIDED`, `PROJECT_CREATED`; project enters `APPROVED`. |
| `WF-RIM-07` | **Research Project Creation** | Triggered by `WF-RIM-06` or pre-sanctioned institutional grant intake. | System / `RL-R07`, `RL-R09` | 1. Mint unique `project_code`. 2. Persist `ResearchProject` (`APPROVED`), `ResearchTeam`, initial `ResearchMembership`/`ResearchRoleAssignment` (PI), and `ResearchProjectStatusHistory`. | Auth: `RL-R07`/`RL-R09` for direct intake. Fails `422` invalid `MOD-07`/`MOD-08` refs. | `PROJECT_CREATED`, `PROJECT_STATE_CHANGED`; canonical workspace ready. |
| `WF-RIM-08` | **Research Team Formation** | Project exists (`APPROVED`/`ACTIVE`). | `RL-R03`, `RL-R07` | 1. Add internal Co-PIs, faculty/student researchers, and research assistants via `MOD-01`/`MOD-07` refs. 2. Create `ResearchMembership` & `ResearchRoleAssignment` records. 3. Verify single active PI invariant. | Auth: `RL-R03`/`RL-R07`. Fails `409` duplicate active PI or invalid principal. | `TEAM_UPDATED`; RBAC workspace permissions active. |
| `WF-RIM-09` | **Supervisor Assignment** | Student project requires supervisor or supervisor transfer. | `RL-R06`, `RL-R07`, `RL-R09` | 1. Validate faculty eligibility in `MOD-07`. 2. Insert/update `ResearchSupervisorReference` (preserving prior supervisor dates if transferred). 3. Notify supervisor and student via `MOD-13`. | Auth: `RL-R06`/`RL-R07`/`RL-R09`. Fails `422` inactive/invalid `MOD-07` faculty ID. | `SUPERVISOR_ASSIGNED`; supervision link active. |
| `WF-RIM-10` | **External Collaborator Invitation** | PI/Admin invites non-MSUB researcher to project. | `RL-R03`, `RL-R07`, External Principal | 1. Issue time-bound invitation token (`MOD-19` scoped). 2. External user verifies identity and accepts confidentiality/NDA terms. 3. Create `ResearchMembership` (`EXTERNAL_COLLABORATOR`) with restricted scope. | Auth: `RL-R03`/`RL-R07` invite; invitee responds. Fails `410` expired token or unaccepted NDA. | `COLLABORATOR_INVITED`, `INVITE_RESPONDED`; least-privilege access granted. |
| `WF-RIM-11` | **Milestone Creation** | Project is `APPROVED` or `ACTIVE`. | `RL-R03`, `RL-R07` | 1. Define milestone title, planned dates, weight %, optional predecessor dependency, and deliverable requirement. 2. Validate acyclic dependency graph (DAG). 3. Persist `ResearchMilestone` (`PLANNED`). | Auth: `RL-R03`/`RL-R07`. Fails `422` cyclic dependency or weight overflow. | `MILESTONE_CREATED`; execution schedule established. |
| `WF-RIM-12` | **Progress Update** | Periodic reporting window on `ACTIVE` project. | `RL-R01`, `RL-R03`, `RL-R04` | 1. Submit `ResearchProgressReport` with `self_reported_pct`, accomplishments, and blockers. 2. Update project's `self_reported_progress_pct` without modifying `verified_milestone_progress_pct`. | Auth: active project team. Fails `422` invalid percentage; `409` non-active project. | `PROGRESS_REPORTED`; self-reported vs. verified progress kept distinct. |
| `WF-RIM-13` | **Deliverable Submission** | Milestone is `IN_PROGRESS` or `REVISION_REQUIRED`. | `RL-R01`–`RL-R04` | 1. Upload artifact to `MOD-19` vault (`ResearchDocumentReference`). 2. Insert versioned `ResearchDeliverable` (`PENDING_REVIEW`). 3. Transition milestone `-> SUBMITTED_FOR_REVIEW` and notify reviewer via `MOD-13`. | Auth: active project team. Fails `422` missing/invalid checksum; `409` locked milestone. | `DELIVERABLE_SUBMITTED`; queued for independent verification. |
| `WF-RIM-14` | **Deliverable Review** | Deliverable is `PENDING_REVIEW`. | `RL-R05`, `RL-R06`, `RL-R07`, `RL-R08` | 1. Enforce `SoD-RIM-03` (reviewer != submitter). 2. Insert `DeliverableReview` (`VERIFIED`, `REVISION_REQUIRED`, or `REJECTED`). 3. Update milestone status and recompute `verified_milestone_progress_pct`. | Auth: authorized non-submitting reviewer. Fails `409` `SoD-RIM-03` violation. | `DELIVERABLE_REVIEWED`; verified completion recorded. |
| `WF-RIM-15` | **Grant Reference Registration** | Project receives external/internal funding award. | `RL-R03`, `RL-R07` | 1. Validate `FundingProgrammeReference` and `mod05_account_ref_id` against `MOD-05`. 2. Persist `ResearchGrantReference` and `ResearchBudgetReference` (`NUMERIC(14,2)`). 3. Schedule deadline reminders in `MOD-13`. | Auth: `RL-R03`/`RL-R07`. Fails `422` if banking/payment fields included or `MOD-05` ref invalid. | `GRANT_REGISTERED`; administrative grant link established. |
| `WF-RIM-16` | **Funding-Period Update** | Grant receives no-cost extension, supplement, or closure. | `RL-R07` | 1. Attach official agency extension document ref. 2. Update `ResearchGrantReference` (`funding_end`, `grant_status`, `next_report_due`). 3. Refresh `MOD-13` reminder schedules. | Auth: `RL-R07`. Fails `422` `funding_end < funding_start`; `409` closed project. | `GRANT_UPDATED`; updated funding timeline recorded. |
| `WF-RIM-17` | **Publication Registration** | Researcher registers scholarly output. | `RL-R01`–`RL-R04`, `RL-R07` | 1. Validate DOI/ISSN/ISBN/ORCID formats. 2. Execute `WF-RIM-19` duplicate check. 3. Persist `ResearchPublication`, `PublicationAuthor`, `PublicationIdentifier`, and `PublicationVerification` (`SELF_REPORTED`). | Auth: researcher/admin. Fails `422` invalid PID; `409` exact duplicate. | `PUBLICATION_CREATED`; queued for verification. |
| `WF-RIM-18` | **Publication Verification** | Publication is `SELF_REPORTED` or `PENDING_VERIFICATION`. | `RL-R07` | 1. Cross-check DOI/publisher metadata or `MOD-11` library record. 2. Update `PublicationVerification` (`VERIFIED`/`DISPUTED`/`RETRACTED`) with `verification_source_ref`. 3. Emit sync event to `MOD-11` and `MOD-07`. | Auth: `RL-R07`. Fails `422` missing `verification_source_ref` for `VERIFIED`. | `PUBLICATION_VERIFIED`; eligible for `MOD-18` verified analytics. |
| `WF-RIM-19` | **Duplicate Publication Detection** | Invoked automatically during `WF-RIM-17` or batch import. | System / `RL-R07` | 1. Normalize DOI/ISBN/arXiv ID and check exact unique index. 2. Compute normalized title hash + year + first-author similarity. 3. Block exact match (`409`); flag fuzzy match for admin resolution. | System guard. Fails `409 Conflict` with existing `publication_id` on exact match. | `PUBLICATION_DUPLICATE_FLAGGED`; prevents registry inflation. |
| `WF-RIM-20` | **Dataset Metadata Registration** | Project produces dataset deposited in authorized repository. | `RL-R01`–`RL-R04`, `RL-R07` | 1. Validate `RepositoryReference`, PID format, DataCite 4.5 fields, access class, and retention period. 2. Reject any raw binary data payload. 3. Persist `ResearchDatasetReference` + `DatasetMetadata`. | Auth: team/admin. Fails `422` invalid PID, missing retention, or raw data upload. | `DATASET_REGISTERED`; FAIR metadata indexed. |
| `WF-RIM-21` | **Ethics Approval Reference Update** | External ethics committee issues, renews, suspends, or revokes clearance. | `RL-R11` | 1. Enforce `SoD-RIM-04` and PII-free check. 2. Append `EthicsApprovalStatus` and update `ResearchEthicsReference` validity dates. 3. If `EXPIRED`/`SUSPENDED`/`REVOKED`, trigger `MOD-13` compliance alert for project hold review. | Auth: `RL-R11`. Fails `409` `SoD-RIM-04`; `422` invalid validity dates or participant PII. | `ETHICS_REF_UPDATED`; project activation gate updated. |
| `WF-RIM-22` | **IP Disclosure Submission** | Researcher discloses potentially novel invention/software/copyright. | `RL-R01`–`RL-R03` | 1. Upload confidential files to `MOD-19` vault. 2. Submit `IntellectualPropertyDisclosure` (`RESTRICTED_IP`) and `IPInventorReference` (sum = `100.00%`). 3. Emit metadata-only alert to `RL-R10` via `MOD-13`. | Auth: researcher. Fails `422` inventor % != 100% or missing ownership declaration. | `IP_DISCLOSED` (high-severity); strictly isolated in IP vault. |
| `WF-RIM-23` | **Confidential IP Review** | Disclosure is submitted and awaiting IP triage/patentability review. | `RL-R10`, Assigned IP Reviewer | 1. Enforce `SoD-RIM-02` (non-inventor check). 2. Record `IPReview` recommendation and prior-art notes. 3. Optionally create/advance `PatentReference` stage with verified statutory numbers. | Auth: `RL-R10`/assigned IP reviewer. Fails `403` unauthorized access; `409` `SoD-RIM-02`. | `IP_REVIEWED`, `PATENT_STAGE_UPDATED`; confidentiality preserved. |
| `WF-RIM-24` | **Innovation Idea Evaluation** | Student/faculty submits `InnovationIdea`. | `RL-R12`, Assigned Evaluator | 1. Screen idea for feasibility and confidentiality scope. 2. Record `InnovationReview`, assign mentor (`MOD-07`/`MOD-16`), and advance stage (`SCREENING -> MENTORSHIP_ASSIGNED`). | Auth: `RL-R12`/assigned evaluator. Fails `403` on confidential idea mismatch. | `IDEA_REVIEWED`; innovation progresses with mentorship. |
| `WF-RIM-25` | **Prototype Progress Tracking** | Innovation team builds or advances prototype. | Idea Team, `RL-R12` | 1. Submit `PrototypeReference` with version, `trl_level` (`1`–`9`), and demo evidence doc ref. 2. `RL-R12` verifies TRL progression and optionally initiates `IncubationReference`. | Auth: team submits; `RL-R12` verifies. Fails `422` TRL outside `1..9`. | `PROTOTYPE_RECORDED`, `INCUBATION_RECORDED`; tracked progression. |
| `WF-RIM-26` | **Collaboration Agreement Reference** | Project establishes external or interfaculty formal partnership. | `RL-R03`, `RL-R07`, `RL-R09` | 1. Register `ResearchPartnerReference` and `ResearchCollaboration` (`PROPOSED`). 2. Attach signed MoU/NDA/SRA `ResearchDocumentReference`. 3. `RL-R09` approves (`SoD-RIM-05`) -> `ACTIVE`. | Auth: `RL-R09` approves. Fails `409` `SoD-RIM-05` or missing signed agreement ref. | `COLLABORATION_CREATED`; verified partnership active. |
| `WF-RIM-27` | **Project Completion** | All mandatory milestones verified on `ACTIVE` project. | `RL-R03`, `RL-R07` | 1. Verify 100% of mandatory deliverables are `VERIFIED` (or formally waived). 2. Submit final completion report. 3. Transition `ACTIVE -> COMPLETED` and log `ResearchProjectStatusHistory`. | Auth: `RL-R03`/`RL-R07`. Fails `409` unverified mandatory deliverables. | `PROJECT_STATE_CHANGED`; awaiting administrative closure. |
| `WF-RIM-28` | **Project Archival** | Project is `COMPLETED` and all grant/ethics/output checks reconciled. | `RL-R07`, `RL-R09` | 1. Transition `COMPLETED -> CLOSED`. 2. Lock core project/milestone/deliverable records read-only. 3. Compute final `ResearchMetricSnapshot` for `MOD-18` and set retention archive date. | Auth: `RL-R07`/`RL-R09`. Fails `409` if project not `COMPLETED`. | `PROJECT_STATE_CHANGED`, `PROJECT_ARCHIVED`; immutable archive. |

## 24. Security and Privacy

`MOD-15` enforces defense-in-depth aligned with OWASP API Security Top 10 (2023, `SRC-RIM-008`), DPDP Act 2023 (`SRC-RIM-010`), and `MOD-19` (Cybersecurity & Digital Trust):

1. **Authentication & Session Integrity:** Short-lived OAuth2/OIDC JWTs issued by `MOD-01`/`MOD-07`/`MOD-19`; step-up MFA required for `RL-R09` (Approver), `RL-R10` (IP Administrator), `RL-R11` (Ethics Ref Admin), and `RL-R14` (Security Auditor) operations.
2. **RBAC + Object-Level Authorization (BOLA/BOPLA Mitigation):** Every endpoint validates both role permission (BFLA) and project/disclosure membership ownership (BOLA) before hydrating database rows (`SRC-RIM-008` API1, API3, API5).
3. **Confidential Research & Restricted IP Isolation:** Records classified `RESTRICTED_IP` or `CONFIDENTIAL_INNOVATION` are partitioned by row-level access guards, excluded from global full-text search indexes, excluded from `MOD-18` public metrics, excluded from `SUB-AI-01` AI retrieval, and never included in `MOD-13` email/push body text (metadata-only notifications with opaque deep-link IDs).
4. **Secure Document References:** All attached documents reside in `MOD-19`-governed encrypted object storage (AES-256-GCM at rest, TLS 1.3 in transit) accessed exclusively via short-lived (<= 5 min), single-use, authorization-checked pre-signed URLs; `MOD-15` verifies SHA-256 checksums on upload.
5. **Data Classification Tiers:** Every entity and document carries one of five explicit classification labels: `PUBLIC`, `INTERNAL`, `CONFIDENTIAL`, `RESTRICTED` (ethics refs), or `RESTRICTED_IP` (inventions/patents).
6. **Data Minimization & DPDP Compliance (`SRC-RIM-010`):** Zero storage of human-subject clinical/health data, participant consent PII, researcher banking credentials, or redundant identity attributes.
7. **Secure External Collaboration:** External collaborators receive time-bound, project-scoped identities (`MOD-19`) with mandatory NDA acknowledgement, zero access to unrelated university projects, and automatic access revocation upon membership end or project closure.
8. **Tamper-Evident Audit Logging:** `ResearchAuditEvent` uses an append-only SHA-256 hash chain (`event_hash = SHA256(prev_event_hash || canonical_payload)`) streamed asynchronously to `MOD-19` SIEM; unauthorized read probes against `RESTRICTED_IP` records trigger real-time security alerts.
9. **Research Integrity Controls:** Immutable proposal snapshots, immutable deliverable versions, mandatory `SoD-RIM-01`–`SoD-RIM-05`, retraction tracking on publications, and clear separation of self-reported vs. verified progress prevent post-hoc metric manipulation.
10. **Backup & Recovery:** Daily encrypted PostgreSQL snapshots + WAL point-in-time recovery (PITR) managed under MSU DI ops policy (`RPO <= 15 minutes`, `RTO <= 4 hours`), with separate key-management isolation for `RESTRICTED_IP` document keys.

## 25. Analytics and Reporting

`MOD-15` computes 12 standardized, verification-tagged institutional research metrics (`MET-RIM-01`–`MET-RIM-12`) for `MOD-18` (University Analytics). Unverified or self-reported figures are **never** presented as confirmed institutional achievements; every metric payload explicitly declares its `verification_level`.

| Metric ID | Metric Name | Calculation Formula | Verification Level | Confidentiality Filter |
| :--- | :--- | :--- | :--- | :--- |
| `MET-RIM-01` | **Active Research Projects** | `COUNT(ResearchProject WHERE status = 'ACTIVE')` grouped by department (`MOD-08`) and domain | `VERIFIED_INSTITUTIONAL` | Count-only; hides titles of `CONFIDENTIAL` projects |
| `MET-RIM-02` | **Completed & Closed Projects** | `COUNT(ResearchProject WHERE status IN ('COMPLETED', 'CLOSED'))` within reporting period | `VERIFIED_INSTITUTIONAL` | Count-only for confidential projects |
| `MET-RIM-03` | **Research Proposals Submitted** | `COUNT(ResearchProposal WHERE status <> 'DRAFT')` grouped by track and period | `VERIFIED_WORKFLOW` | Aggregated counts only (zero draft/unpublished titles) |
| `MET-RIM-04` | **Proposal Approval Rate** | `(COUNT(status = 'APPROVED') / NULLIF(COUNT(status IN ('APPROVED', 'REJECTED')), 0)) * 100` | `VERIFIED_WORKFLOW` | Aggregated ratio only (min cohort size >= 5 for dept drilldown) |
| `MET-RIM-05` | **Total Publications Registered** | `COUNT(ResearchPublication WHERE status <> 'RETRACTED')` split by `VERIFIED` vs. `SELF_REPORTED` | `DUAL_TAGGED` (`VERIFIED` & `SELF_REPORTED` separate) | Public metadata only |
| `MET-RIM-06` | **Verified Research Outputs** | `COUNT(VERIFIED Publications) + COUNT(PUBLISHED Datasets) + COUNT(GRANTED_PATENT PatentReferences)` | `VERIFIED_ONLY` | Excludes `INVENTION_DISCLOSURE` & unpublished applications |
| `MET-RIM-07` | **Interdisciplinary Collaborations** | `COUNT(ResearchProject WHERE is_interdisciplinary = true AND status IN ('ACTIVE','COMPLETED','CLOSED'))` + `COUNT(ResearchCollaboration WHERE status = 'ACTIVE')` | `VERIFIED_INSTITUTIONAL` | Requires verified `CollaborationAgreementReference` for external |
| `MET-RIM-08` | **Innovation Ideas Pipeline** | `COUNT(InnovationIdea)` grouped by progression stage (`SUBMITTED` through `GRADUATED_OR_TRANSFERRED`) | `WORKFLOW_TRACKED` | Count-only; zero `CONFIDENTIAL_INNOVATION` descriptions |
| `MET-RIM-09` | **Prototype TRL Progression** | Distribution of `PrototypeReference` by verified `trl_level` (`1`–`9`) and average TRL advancement per year | `VERIFIED_ONLY` (excludes unverified TRL claims) | Aggregated counts only |
| `MET-RIM-10` | **Research Funding References** | `COUNT(ResearchGrantReference WHERE grant_status IN ('SANCTIONED','ACTIVE','CLOSED'))` and sum of `ResearchBudgetReference.approved_ceiling` by sponsor category (reconciled with `MOD-05`) | `MOD05_RECONCILED` | Aggregated by sponsor category/department |
| `MET-RIM-11` | **Project Milestone Completion Rate** | `(COUNT(ResearchMilestone WHERE status = 'VERIFIED_COMPLETED') / NULLIF(COUNT(ResearchMilestone WHERE status <> 'WAIVED'), 0)) * 100` | `VERIFIED_ONLY` | Explicitly excludes self-reported progress percentages |
| `MET-RIM-12` | **Research Domain Distribution** | Percentage share of `ACTIVE`/`COMPLETED`/`CLOSED` projects and `VERIFIED` publications across canonical domain taxonomy tags | `VERIFIED_INSTITUTIONAL` | Aggregated taxonomy counts only |

## 26. Non-Functional Requirements

| NFR ID | Category | Requirement Statement | Verification Method |
| :--- | :--- | :--- | :--- |
| `NFR-RIM-001` | **Performance (Reads)** | P95 latency for filtered project, proposal, and publication list queries shall be `<= 300 ms` under `500` concurrent authenticated users. | Load test (planned) |
| `NFR-RIM-002` | **Performance (Writes)** | P95 latency for transactional state transitions (including audit chain append and outbox write) shall be `<= 500 ms`. | Load test (planned) |
| `NFR-RIM-003` | **Availability** | `MOD-15` core APIs shall maintain `>= 99.5%` monthly uptime during academic terms, with graceful degradation if external PID resolvers (DOI/ORCID) are temporarily unreachable. | Health monitoring & chaos test |
| `NFR-RIM-004` | **Concurrency & Consistency** | All aggregate roots shall enforce optimistic concurrency (`version_int` / `ETag`) and ACID transactions so concurrent edits or duplicate DOI registrations cannot corrupt state. | Concurrency integration test |
| `NFR-RIM-005` | **Scalability** | Schema and indexing shall sustain at least `100,000` research projects, `500,000` publications, `50,000` IP/innovation records, and `5,000,000` audit events without full table scans. | Query plan (`EXPLAIN ANALYZE`) |
| `NFR-RIM-006` | **Security (Zero Leakage)** | `0` confidential IP disclosures, unpublished proposals, or participant PII fields shall appear in unauthenticated endpoints, public discovery APIs (`MOD-20`), logs, or `MOD-18` snapshots. | Automated security & BOLA test suite |
| `NFR-RIM-007` | **Encryption** | TLS 1.3 required for all API and inter-module traffic; AES-256 encryption at rest for database volumes and `MOD-19` document vault objects. | Security configuration audit |
| `NFR-RIM-008` | **Auditability** | `100%` of state transitions, RBAC denials on `RESTRICTED_IP`, and verification updates shall be recorded in `ResearchAuditEvent` with verifiable SHA-256 hash chaining. | Hash-chain verification test |
| `NFR-RIM-009` | **Data Integrity & Precision** | All funding ceiling and contribution percentage fields shall use exact fixed-point `NUMERIC` (`Decimal`) arithmetic; floating-point types are prohibited. | Schema & unit test |
| `NFR-RIM-010` | **Interoperability** | Publication and dataset metadata exports shall conform strictly to ISO 26324 (DOI), ORCID checksum, DataCite 4.5 JSON, and RFC 9457 error formats. | Schema validation test |
| `NFR-RIM-011` | **Portability (Termux Parity)** | All `MOD-15` domain logic, migrations, and unit/integration tests shall execute cleanly on both PostgreSQL 16+ (production) and SQLite 3 (local Termux development). | CI & Termux test run |
| `NFR-RIM-012` | **Idempotency** | Mutating `POST` endpoints shall honor `Idempotency-Key` headers for at least `24 hours`, returning identical responses on safe retries without duplicating records. | Integration test |
| `NFR-RIM-013` | **Accessibility (API/Textual)** | All textual error messages, status labels, and screen-data payloads shall support multilingual localization keys (`en`/`gu`/`hi`) and structured WCAG 2.2-compatible labels when consumed by future UI layers. | API contract review |
| `NFR-RIM-014` | **Backup & Recoverability** | Automated backups shall achieve `RPO <= 15 minutes` and `RTO <= 4 hours`, verified via quarterly restore drills in staging. | DR drill log |

## 27. Error Handling

All `MOD-15` API errors strictly conform to **IETF RFC 9457 (`application/problem+json`, `SRC-RIM-009`)**, returning `type`, `title`, `status`, `detail`, `instance`, `error_code`, and `correlation_id` without leaking stack traces, SQL internals, or whether a `RESTRICTED_IP` record exists to unauthorized callers.

| HTTP Status | Canonical `error_code` | Trigger Condition | Client Recovery Guidance |
| :--- | :--- | :--- | :--- |
| `400 Bad Request` | `RIM_MALFORMED_PAYLOAD` | Malformed JSON, missing required header (`Idempotency-Key`), or invalid UUID format. | Fix payload syntax and retry. |
| `401 Unauthorized` | `RIM_AUTH_REQUIRED` | Missing, expired, or invalid JWT bearer token from `MOD-01`/`MOD-07`/`MOD-19`. | Refresh session token and retry. |
| `403 Forbidden` | `RIM_ACCESS_DENIED` | Insufficient RBAC role, BOLA ownership mismatch, or unauthorized probe of `RESTRICTED_IP` / `CONFIDENTIAL` record. | Do not retry; logged to `ResearchAuditEvent`. |
| `404 Not Found` | `RIM_RESOURCE_NOT_FOUND` | Entity ID does not exist (also returned in place of `403` where existence disclosure is sensitive for `RESTRICTED_IP`). | Verify identifier. |
| `409 Conflict` | `RIM_INVALID_STATE_TRANSITION` | Disallowed lifecycle state jump (e.g., `DRAFT -> ACTIVE` or editing `CLOSED` project). | Reload current state and follow valid transition. |
| `409 Conflict` | `RIM_SOD_VIOLATION` | Violation of `SoD-RIM-01` through `SoD-RIM-05` (e.g., author reviewing own proposal, inventor reviewing own IP, self-verifying deliverable). | Assign an independent authorized actor. |
| `409 Conflict` | `RIM_DUPLICATE_PUBLICATION` | Exact normalized `DOI`, `ARXIV_ID`, or `ISBN` already registered. | Link existing `publication_id` instead of recreating. |
| `409 Conflict` | `RIM_CONCURRENCY_MISMATCH` | Stale `If-Match` ETag / `version_int` on concurrent `PATCH`. | Fetch latest version, merge changes, and retry. |
| `422 Unprocessable Entity` | `RIM_VALIDATION_FAILED` | Invalid DOI/ORCID/ISBN checksum, inventor share != `100.00%`, cyclic milestone DAG, TRL outside `1..9`, banking field or participant PII detected, or unmet ethics gate. | Correct domain validation errors listed in `errors[]`. |
| `429 Too Many Requests` | `RIM_RATE_LIMITED` | Caller exceeded per-principal API rate limit (`MOD-19`). | Back off according to `Retry-After` header. |
| `503 Service Unavailable` | `RIM_UPSTREAM_UNAVAILABLE` | Required synchronous dependency (`MOD-01`, `MOD-05`, `MOD-07`, `MOD-19`) temporarily unreachable. | Retry with exponential backoff using same `Idempotency-Key`. |

## 28. Testing and Acceptance Criteria

All test scenarios below use **100% synthetic research projects, fictional investigators, and sample metadata**. Current execution status of all `MOD-15` domain test scenarios is `Planned` (pending backend implementation phase).

### 28.1 Synthetic Test Scenarios (`TS-RIM-001`–`TS-RIM-018`)

| Test ID | Area | Synthetic Scenario | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- |
| `TS-RIM-001` | Project Registration | Synthetic faculty `FAC-SYN-101` submits proposal `MSUDI-PROP-2027-0001` ("Synthetic Solar Thermal Materials"); `RL-R09` approves after 2 clean reviews. | `ResearchProject` (`APPROVED`) created atomically with `ResearchTeam`, PI role, and `ResearchProjectStatusHistory`. | `Planned` |
| `TS-RIM-002` | Unauthorized Proposal Access | Unrelated synthetic student `STU-SYN-202` requests `GET /api/v1/proposals/{id}` for `FAC-SYN-101`'s `DRAFT` proposal. | HTTP `403 Forbidden` (`RIM_ACCESS_DENIED`); zero proposal fields leaked; audit logged. | `Planned` |
| `TS-RIM-003` | Invalid Project Transition | PI attempts `POST /transitions` directly from `DRAFT` to `ACTIVE`, or mutates a `CLOSED` project. | HTTP `409 Conflict` (`RIM_INVALID_STATE_TRANSITION`); state unchanged. | `Planned` |
| `TS-RIM-004` | Reviewer Authorization (`SoD-RIM-01`) | Coordinator attempts to assign Co-PI `FAC-SYN-102` as `RL-R08` reviewer on their own proposal, or `RL-R09` attempts to approve own proposal. | HTTP `409 Conflict` (`RIM_SOD_VIOLATION`); assignment/approval blocked. | `Planned` |
| `TS-RIM-005` | Supervisor Assignment | Synthetic student `STU-SYN-201` submits `STUDENT_RESEARCH` proposal without `RL-R05` endorsement, then obtains endorsement from `FAC-SYN-105`. | Blocked with `422` before endorsement; transitions cleanly to `SUBMITTED` after valid `MOD-07` supervisor endorsement. | `Planned` |
| `TS-RIM-006` | Team Permission Conflicts | PI attempts to remove themselves as sole active `PRINCIPAL_INVESTIGATOR` on an `ACTIVE` project without transferring PI role. | HTTP `409 Conflict`; active project retains valid PI invariant. | `Planned` |
| `TS-RIM-007` | Milestone Completion & DAG | PI creates cyclic dependency `M1 -> M2 -> M1`; later submits valid milestone `M1` (weight 50%) and verifies it. | Cyclic creation rejected with `422`; after valid verification, `verified_milestone_progress_pct = 50.00` while `self_reported_progress_pct` stays independent. | `Planned` |
| `TS-RIM-008` | Deliverable Review (`SoD-RIM-03`) | Submitter `STU-SYN-201` attempts to review and verify their own `ResearchDeliverable`; independent supervisor `FAC-SYN-105` then verifies it. | Self-review rejected with `409` (`RIM_SOD_VIOLATION`); supervisor verification succeeds (`201`). | `Planned` |
| `TS-RIM-009` | Duplicate Publication | Researcher registers sample article with synthetic DOI `10.99999/msudi.2027.001`; second user submits `https://doi.org/10.99999/MSUDI.2027.001`. | Normalized DOI collision detected; second request blocked with HTTP `409 Conflict` (`RIM_DUPLICATE_PUBLICATION`). | `Planned` |
| `TS-RIM-010` | Invalid DOI / ORCID Format | User submits publication with malformed DOI `doi:invalid-123` or invalid ORCID checksum `0000-0002-1825-0099`. | HTTP `422 Unprocessable Entity` (`RIM_VALIDATION_FAILED`) listing exact field errors. | `Planned` |
| `TS-RIM-011` | IP Confidentiality & `SoD-RIM-02` | `RL-R07` (Research Admin) or `RL-R13` (Analytics Viewer) queries a `RESTRICTED_IP` disclosure; named inventor attempts to review own disclosure. | Non-authorized reads return `403`/`404` + SIEM alert; inventor review blocked with `409` (`RIM_SOD_VIOLATION`). | `Planned` |
| `TS-RIM-012` | Unauthorized Document Access | External collaborator from Project A requests pre-signed URL for confidential `ResearchDocumentReference` belonging to Project B. | HTTP `403 Forbidden`; no pre-signed URL minted; high-severity `ResearchAuditEvent` recorded. | `Planned` |
| `TS-RIM-013` | Ethics Reference Validation | PI attempts to activate project with `ethics_required = true` before `RL-R11` verifies `APPROVED_ACTIVE` ethics reference; PI attempts to self-verify ethics ref. | Activation blocked (`409`); PI self-verification blocked (`409` `SoD-RIM-04`); succeeds once `RL-R11` verifies valid dates. | `Planned` |
| `TS-RIM-014` | Dataset Metadata Validation | Researcher attempts to attach a raw binary payload in `POST /api/v1/research/datasets`, then submits valid DataCite 4.5 metadata with repository pointer. | Raw payload rejected (`422`); valid metadata + persistent identifier accepted (`201`). | `Planned` |
| `TS-RIM-015` | External Collaboration Permissions | PI attempts to set external collaboration `ACTIVE` without verified `CollaborationAgreementReference` or `RL-R09` approval (`SoD-RIM-05`). | Blocked with `409 Conflict`; succeeds only after agreement doc ref and `RL-R09` approval. | `Planned` |
| `TS-RIM-016` | Research Project Closure | Admin attempts `COMPLETED -> CLOSED` while a mandatory deliverable is still `REVISION_REQUIRED`; then closes after verification. | Premature closure rejected (`409`); post-verification closure succeeds and locks core fields read-only. | `Planned` |
| `TS-RIM-017` | Audit Completeness & Hash Chain | Execute full proposal -> project -> deliverable -> IP disclosure sequence and run hash-chain integrity verifier on `ResearchAuditEvent`. | Every transition has an unbroken SHA-256 `prev_event_hash -> event_hash` chain and valid `correlation_id`. | `Planned` |
| `TS-RIM-018` | Innovation & Funding Guard | Student submits `CONFIDENTIAL_INNOVATION` idea and prototype `TRL-10` (invalid); PI attempts to include a bank account number in grant reference. | `TRL-10` and banking field rejected (`422`); `CONFIDENTIAL_INNOVATION` excluded from public `MOD-20` discovery API. | `Planned` |

### 28.2 Measurable Acceptance Criteria (`AC-RIM-001`–`AC-RIM-012`)

| AC ID | Acceptance Criterion | Verification Basis |
| :--- | :--- | :--- |
| `AC-RIM-001` | 100% of illegal project lifecycle transitions are blocked with HTTP `409` and 100% of valid transitions append `ResearchProjectStatusHistory`. | `TS-RIM-001`, `TS-RIM-003`, `TS-RIM-016` |
| `AC-RIM-002` | All five Separation of Duties controls (`SoD-RIM-01`–`SoD-RIM-05`) achieve 100% enforcement across API and service layers. | `TS-RIM-004`, `TS-RIM-008`, `TS-RIM-011`, `TS-RIM-013`, `TS-RIM-015` |
| `AC-RIM-003` | Zero `RESTRICTED_IP`, `CONFIDENTIAL_INNOVATION`, or unpublished `DRAFT` records leak through `GET /api/v1/publications`, `MOD-18` snapshots, or `MOD-20` discovery APIs. | `TS-RIM-002`, `TS-RIM-011`, `TS-RIM-012`, `TS-RIM-018` |
| `AC-RIM-004` | Self-reported progress (`self_reported_progress_pct`) and independently verified progress (`verified_milestone_progress_pct`) are stored and exposed separately with exact `NUMERIC` precision. | `TS-RIM-007`, `TS-RIM-008` |
| `AC-RIM-005` | Funding endpoints reject banking/payment credentials and store only reference pointers (`mod05_account_ref_id`) without duplicating `MOD-05` ledgers. | `TS-RIM-018`, schema audit |
| `AC-RIM-006` | Publication registration validates ISO 26324 DOI, ORCID, ISSN, and ISBN syntax and blocks 100% of exact normalized identifier duplicates. | `TS-RIM-009`, `TS-RIM-010` |
| `AC-RIM-007` | Patent records strictly enforce the 4-stage legal distinction and block "Granted Patent" claims without verified official grant number, jurisdiction, and date. | Schema & API contract tests |
| `AC-RIM-008` | Projects with `ethics_required = true` cannot activate without `RL-R11`-verified `APPROVED_ACTIVE` ethics references, and zero participant PII is stored. | `TS-RIM-013` |
| `AC-RIM-009` | Dataset registration conforms to DataCite 4.5 metadata fields and rejects raw binary dataset uploads into transactional tables. | `TS-RIM-014` |
| `AC-RIM-010` | External collaborations cannot become `ACTIVE` without a verified `CollaborationAgreementReference` and `RL-R09` approval. | `TS-RIM-015` |
| `AC-RIM-011` | `ResearchAuditEvent` maintains a 100% verifiable SHA-256 hash chain across all tested workflows. | `TS-RIM-017` |
| `AC-RIM-012` | Repository validator (`tools/project_validator.py --strict-clean`) and unit test suite (`unittest discover -s tests -v`) pass with `0` errors and `0` warnings. | Executed QA gate |

## 29. Deployment and Operational Considerations

1. **Modular Monolith Deployment:** `MOD-15` is packaged as a cohesive Python/FastAPI domain module (`app/modules/research_innovation/`) owning its own `research` schema, Alembic migrations, domain services, and outbox worker, while sharing the MSU DI gateway and `MOD-19` auth middleware.
2. **Database Parity (PostgreSQL + Termux SQLite):** Production runs on PostgreSQL 16+ (using native `UUID`, `TIMESTAMPTZ`, `JSONB`, `NUMERIC(14,2)`, and partial indexes); local Android/Termux test environments run SQLite 3 via SQLAlchemy portable type adapters so all unit/integration tests run offline without Docker.
3. **Background Jobs & Workers:** Idempotent scheduled jobs handle (a) daily overdue milestone detection (`FR-RIM-036`), (b) grant/ethics/MoU expiry lead-time alerts via `MOD-13`, (c) transactional outbox delivery to `MOD-11`/`MOD-13`/`MOD-18`/`MOD-19`, and (d) nightly `ResearchMetricSnapshot` computation.
4. **Observability:** Structured JSON logging (with PII and `RESTRICTED_IP` field redaction), OpenTelemetry trace propagation (`correlation_id`), Prometheus latency/error counters per endpoint, and automated dead-letter queue (DLQ) alerting for failed outbox deliveries.
5. **Zero-Downtime Migrations & Feature Flags:** Expand-and-contract Alembic migrations ensure backward compatibility; institutional policy toggles (e.g., reviewer count minimums, ethics gate strictness, external DOI lookup enablement) are managed via versioned runtime configuration tables.

## 30. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- | :--- |
| `RSK-RIM-01` | Premature disclosure of an invention disclosure destroys patent novelty. | Medium | Critical | Default `RESTRICTED_IP` classification, strict BOLA guards, metadata-only `MOD-13` alerts, exclusion from search/`MOD-18`/`MOD-20`, and IP-clearance flag on linked preprints (`FR-RIM-064`, `FR-RIM-071`). |
| `RSK-RIM-02` | Self-reported publications or unverified progress inflated as official university achievements. | High | High | Mandatory two-tier verification (`SELF_REPORTED` vs. `VERIFIED`), separate progress metrics, and `VERIFIED_ONLY` default filter in `MOD-18` (`FR-RIM-040`, `FR-RIM-057`, `MET-RIM-06`). |
| `RSK-RIM-03` | Scope creep into `MOD-05` financial accounting or `MOD-11` library repository. | Medium | High | Hard ownership rules (Section 19.2), API validation blocking banking/ledger fields (`FR-RIM-048`), and reference-ID-only integration contracts. |
| `RSK-RIM-04` | Accidental upload of human-subject clinical/health PII into ethics or dataset records. | Medium | Critical | Explicit policy & API guard prohibiting participant PII/PHI, mandatory external compliance vault handoff (`FR-RIM-077`, `FR-RIM-078`), and `MOD-19` DLP scanning. |
| `RSK-RIM-05` | Conflict of interest in proposal, deliverable, or IP reviews. | Medium | High | Automated enforcement of `SoD-RIM-01`–`SoD-RIM-05` at service and database layers. |
| `RSK-RIM-06` | Duplicate or inconsistent publication records across co-authors in multiple departments. | High | Medium | Normalized DOI/ISSN/ISBN unique constraints + fuzzy title/year/author deduplication (`WF-RIM-19`) + `MOD-11` bibliographic sync. |
| `RSK-RIM-07` | Stale or expired ethics approvals or MoUs remaining active during execution. | Medium | High | Automated expiry monitoring (`FR-RIM-075`, `FR-RIM-076`, `FR-RIM-100`) triggering alerts and hold reviews. |
| `RSK-RIM-08` | External collaborator over-privileged access to internal university data. | Low | High | Time-bound `MOD-19` scoped tokens, project-level least privilege, mandatory NDA acknowledgement, and automatic revocation at closure (`WF-RIM-10`). |
| `RSK-RIM-09` | Broken external PID resolution (DOI/ORCID/ROR APIs offline). | Medium | Low | Local syntactic/checksum validation operates 100% offline; external enrichment runs asynchronously with circuit breakers (`NFR-RIM-003`). |
| `RSK-RIM-10` | Unratified institutional workflows assumed as official MSUB policy. | Medium | Medium | All rubrics, authority codes, and approval tiers remain configurable parameters tracked in `ORQ-RIM-001`–`ORQ-RIM-012`. |
| `RSK-RIM-11` | Large scientific files uploaded directly into transactional storage. | Medium | Medium | Strict payload size caps, MIME filtering, and mandatory `RepositoryReference` pointer pattern (`FR-RIM-091`). |
| `RSK-RIM-12` | Audit log tampering or repudiation of approval decisions. | Low | Critical | Append-only SHA-256 hash-chained `ResearchAuditEvent` streamed to `MOD-19` SIEM (`NFR-RIM-008`). |

## 31. Open Questions

| ORQ ID | Open Question | Impacted Section(s) | Owner / Required Stakeholder |
| :--- | :--- | :--- | :--- |
| `ORQ-RIM-001` | What is the exact official institutional approval hierarchy (Department -> Faculty -> Research & Consultancy Cell / ORDC -> Syndicate/Competent Authority) for internal vs. externally sponsored projects? | Sections 8, 9, 20 | University Research Governance / Project Owner |
| `ORQ-RIM-002` | What standardized proposal evaluation rubrics, minimum reviewer counts, and review SLAs apply to each of the 7 proposal tracks? | Section 8 | Research Governance Committee |
| `ORQ-RIM-003` | Which official MSUB policy rules govern student vs. faculty IP ownership declarations and revenue-sharing splits? | Section 14 | Institutional IP Cell / Legal |
| `ORQ-RIM-004` | Which designated ethics committees (IEC, IAEC, IBSC) and external certificate formats must be registered in `authority_code`? | Section 15 | Institutional Ethics Secretariat |
| `ORQ-RIM-005` | What exact `MOD-05` chart-of-accounts / grant-head codes will map to `ResearchBudgetReference.mod05_account_ref_id`? | Sections 12, 19 | `MOD-05` & `MOD-15` Architects |
| `ORQ-RIM-006` | Will `MOD-11` (Library Management) operate an institutional DSpace/EPrints repository for theses and datasets, or will external repositories (e.g., Shodhganga, Zenodo) be primary? | Sections 13, 17, 19 | `MOD-11` & `MOD-15` Architects |
| `ORQ-RIM-007` | Should external ORCID OAuth authentication and automated Crossref/DataCite metadata harvesting be enabled in Phase 1 or Phase 2? | Sections 13, 17, 34 | Project Owner |
| `ORQ-RIM-008` | What minimum cohort threshold (currently proposed `>= 5`) should govern department-level approval-rate analytics in `MOD-18` to prevent individual re-identification? | Section 25 | `MOD-18` & `MOD-19` Architects |
| `ORQ-RIM-009` | What specific SSIP 2.0 or institutional incubation stage definitions and milestone templates should be pre-loaded into `IncubationReference`? | Section 16 | Innovation & Incubation Coordinator |
| `ORQ-RIM-010` | How long should withdrawn or rejected `ResearchProposal` records be retained before anonymization/archival under DPDP Act 2023? | Sections 21, 24 | Data Protection / Governance |
| `ORQ-RIM-011` | Which external organization identifier registry (`ROR`, `ISNI`, or national AISHE/NIRF codes) should be primary in `ResearchPartnerReference`? | Section 18 | `MOD-15` Architect |
| `ORQ-RIM-012` | When will the historical module numbering note in `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (which earlier mapped `MOD-15` to Notifications) be harmonized with the canonical `MOD-13`/`MOD-14`/`MOD-15` mapping? | Section 6 (`ASM-RIM-04`) | Project Owner |

## 32. Research Evidence Register

| Source ID | Classification | Title & Issuing Organization | Version / Year | Verified URL | Access Date | Relevance to `MOD-15` |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `SRC-RIM-001` | `E1` | MSUB Public Research & Incentivization Portal — The Maharaja Sayajirao University of Baroda | Live Public Portal | `https://msubaroda.ac.in/Incentivization` | `2027-01-01` | Confirms public existence of MSUB Research Profile, Research & Consultancy Cell, Research Policy & Code of Ethics, Academic Integrity Policy, PhDs Awarded, MoUs, and SSIP 2.0 Policy without exposing internal workflows. |
| `SRC-RIM-002` | `E1` | Common European Research Information Format (CERIF) — euroCRIS | CERIF Data Model & API 1.0 | `https://eurocris.org/services/main-features-cerif/` | `2027-01-01` | Authoritative international conceptual model for Current Research Information Systems (CRIS) covering projects, persons, org units, funding, outputs, and datasets. |
| `SRC-RIM-003` | `E1` | ISO 26324:2025 — Digital Object Identifier (DOI) System (ISO / International DOI Foundation) | `ISO 26324:2025` | `https://www.doi.org/resources/DOIF-RAA-ISO-26324.pdf` | `2027-01-01` | Governs DOI syntax, registration principles, and persistent resolution for publications and research datasets. |
| `SRC-RIM-004` | `E1` | DataCite Metadata Schema Documentation for Research Data and Other Research Outputs — DataCite e.V. | `Version 4.5` (`2024`) | `https://schema.datacite.org/meta/kernel-4.5/` | `2027-01-01` | Defines standard metadata properties for datasets, software, instruments, study registrations, related identifiers, and funding references. |
| `SRC-RIM-005` | `E1` | ORCID and Persistent Identifiers Integration Guide — ORCID Inc. | ORCID API v3.0 Docs | `https://info.orcid.org/documentation/integration-guide/orcid-and-persistent-identifiers/` | `2027-01-01` | Defines persistent researcher identification, DOI/ISSN normalization, and organization identifiers (ROR). |
| `SRC-RIM-006` | `E1` | The FAIR Guiding Principles for Scientific Data Management and Stewardship — GO FAIR Foundation (Wilkinson et al., *Scientific Data* 2016) | `2016` | `https://www.gofair.foundation/fair-principles` | `2027-01-01` | Establishes Findable, Accessible, Interoperable, and Reusable (FAIR) metadata and repository stewardship principles. |
| `SRC-RIM-007` | `E1` | International Patent Classification (IPC) — World Intellectual Property Organization (WIPO) | `IPC-2027.01` | `https://www.wipo.int/en/web/classification-ipc` | `2027-01-01` | Provides standardized global technology classification codes for patent references. |
| `SRC-RIM-008` | `E1` | OWASP Top 10 API Security Risks — OWASP Foundation | `2023 Edition` | `https://api-security.owasp.org/editions/2023/en/0x11-t10/` | `2027-01-01` | Anchors API security requirements against BOLA (`API1`), Broken Auth (`API2`), BOPLA (`API3`), BFLA (`API5`), and SSRF (`API7`). |
| `SRC-RIM-009` | `E1` | RFC 9457: Problem Details for HTTP APIs — IETF | `RFC 9457` (`2023`) | `https://datatracker.ietf.org/doc/rfc9457/` | `2027-01-01` | Defines standardized `application/problem+json` error payload structure across MSU DI APIs. |
| `SRC-RIM-010` | `E1` | The Digital Personal Data Protection Act, 2023 — Ministry of Electronics and Information Technology (MeitY), Government of India | `Act No. 22 of 2023` | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` | Governs purpose limitation, data minimization, consent, and retention for researcher and collaborator personal data. |
| `SRC-RIM-011` | `E4` | MSU DI Foundation `v1.0.0`, `WP-001` Research Register, and `MOD-02`–`MOD-14` Specifications — Divyesh Bambhaniya | `v1.0.0` (`2027-01-01`) | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` | Establishes parent capability `FR-RES-001`, cross-module contracts (`MOD-01`–`MOD-20`), naming conventions, and validator rules. |

## 33. Traceability Matrix

| Master Capability / Domain | Functional Requirements | Workflows | Primary Entities | API Endpoints | Test Scenarios | Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FR-RES-001` — Lifecycle & Governance | `FR-RIM-001`–`FR-RIM-005` | `WF-RIM-07`, `WF-RIM-27`, `WF-RIM-28` | `ResearchProject`, `ResearchProjectStatusHistory`, `ResearchAuditEvent` | `#13`, `#16`, `#46` | `TS-RIM-001`, `TS-RIM-003`, `TS-RIM-016`, `TS-RIM-017` | `AC-RIM-001`, `AC-RIM-011` |
| Proposal Management | `FR-RIM-006`–`FR-RIM-017` | `WF-RIM-01`–`WF-RIM-06` | `ResearchProposal`, `ResearchDocumentReference` | `#1`–`#11` | `TS-RIM-001`, `TS-RIM-002`, `TS-RIM-004`, `TS-RIM-005` | `AC-RIM-002`, `AC-RIM-003` |
| Project Management | `FR-RIM-018`–`FR-RIM-025` | `WF-RIM-07`, `WF-RIM-27`, `WF-RIM-28` | `ResearchProject`, `ResearchProjectStatusHistory` | `#12`–`#16` | `TS-RIM-001`, `TS-RIM-003`, `TS-RIM-016` | `AC-RIM-001`, `AC-RIM-003` |
| Teams & Supervision | `FR-RIM-026`–`FR-RIM-033` | `WF-RIM-08`–`WF-RIM-10` | `ResearchTeam`, `ResearchMembership`, `ResearchRoleAssignment`, `ResearchSupervisorReference` | `#17`–`#21` | `TS-RIM-005`, `TS-RIM-006`, `TS-RIM-012` | `AC-RIM-002`, `AC-RIM-003` |
| Milestones & Deliverables | `FR-RIM-034`–`FR-RIM-042` | `WF-RIM-11`–`WF-RIM-14` | `ResearchMilestone`, `ResearchDeliverable`, `DeliverableReview`, `ResearchProgressReport` | `#22`–`#26` | `TS-RIM-007`, `TS-RIM-008` | `AC-RIM-002`, `AC-RIM-004` |
| Funding & Grants (`MOD-05` Ref) | `FR-RIM-043`–`FR-RIM-050` | `WF-RIM-15`, `WF-RIM-16` | `FundingProgrammeReference`, `ResearchGrantReference`, `ResearchBudgetReference` | `#27`–`#29` | `TS-RIM-018` | `AC-RIM-005` |
| Publication Management | `FR-RIM-051`–`FR-RIM-061` | `WF-RIM-17`–`WF-RIM-19` | `ResearchPublication`, `PublicationAuthor`, `PublicationIdentifier`, `PublicationVerification` | `#30`–`#32` | `TS-RIM-009`, `TS-RIM-010` | `AC-RIM-006` |
| Intellectual Property | `FR-RIM-062`–`FR-RIM-071` | `WF-RIM-22`, `WF-RIM-23` | `IntellectualPropertyDisclosure`, `PatentReference`, `IPInventorReference`, `IPReview`, `LicensingReference` | `#33`–`#37` | `TS-RIM-011`, `TS-RIM-012` | `AC-RIM-002`, `AC-RIM-003`, `AC-RIM-007` |
| Research Ethics References | `FR-RIM-072`–`FR-RIM-078` | `WF-RIM-21` | `ResearchEthicsReference`, `EthicsApprovalStatus` | `#38` | `TS-RIM-013` | `AC-RIM-002`, `AC-RIM-008` |
| Innovation & Entrepreneurship | `FR-RIM-079`–`FR-RIM-087` | `WF-RIM-24`, `WF-RIM-25` | `InnovationIdea`, `InnovationReview`, `PrototypeReference`, `IncubationReference` | `#39`–`#42` | `TS-RIM-018` | `AC-RIM-003` |
| Research Data & Repositories | `FR-RIM-088`–`FR-RIM-094` | `WF-RIM-20` | `ResearchDatasetReference`, `DatasetMetadata`, `RepositoryReference` | `#44` | `TS-RIM-014` | `AC-RIM-009` |
| Collaboration Management | `FR-RIM-095`–`FR-RIM-100` | `WF-RIM-26` | `ResearchPartnerReference`, `ResearchCollaboration`, `CollaborationAgreementReference` | `#43` | `TS-RIM-015` | `AC-RIM-002`, `AC-RIM-010` |
| Integration, Analytics & Audit | `FR-RIM-101`–`FR-RIM-104` | `WF-RIM-28` | `ResearchMetricSnapshot`, `ResearchAuditEvent` | `#45`, `#46` | `TS-RIM-017` | `AC-RIM-003`, `AC-RIM-011`, `AC-RIM-012` |

## 34. Future Enhancements

1. **Automated Scholarly Metadata Harvesting (Phase 2):** Optional asynchronous connectors to Crossref, DataCite, and ORCID Member APIs to auto-populate and pre-verify DOI/ORCID metadata upon researcher consent (`ORQ-RIM-007`).
2. **CERIF XML / OpenAIRE CRIS Interoperability Export (Phase 2):** Standardized CERIF/OpenAIRE OAI-PMH endpoint for national/international research directories (e.g., NIRF/AISHE/IRINS-compatible institutional reporting exports).
3. **Research Equipment & Shared Facility Booking Bridge (Phase 3):** Read-only integration with `MOD-10` (Hostel & Campus Management) for booking central research instrumentation facilities linked to active `ResearchProject` codes.
4. **AI-Assisted Literature & Collaborator Discovery (`SUB-AI-01` Phase 3):** Privacy-preserving matching of public verified researcher profiles (`MOD-07`) and public `MOD-15` domain tags to suggest interdisciplinary campus collaborators without touching `CONFIDENTIAL` or `RESTRICTED_IP` records.
5. **Automated Patent Status Refresh (Phase 3):** Scheduled read-only verification against public statutory patent publication registries (e.g., WIPO PATENTSCOPE) for already-published patent applications.

## 35. Glossary

| Term | Definition |
| :--- | :--- |
| **BOLA / BFLA** | Broken Object Level Authorization / Broken Function Level Authorization — OWASP API Security Top 10 (2023) vulnerability classes mitigated by enforcing both role checks and object-ownership checks on every request. |
| **CERIF** | Common European Research Information Format — international conceptual data model maintained by euroCRIS for Current Research Information Systems (CRIS). |
| **CRIS** | Current Research Information System — an institutional database and workflow platform managing metadata about research projects, people, funding, outputs, and impact. |
| **DataCite Metadata Schema** | International metadata standard (v4.5) for citing and describing research datasets, software, and other scholarly outputs. |
| **DOI** | Digital Object Identifier (ISO 26324) — a persistent, actionable identifier for digital or physical scholarly objects. |
| **DPDP Act 2023** | Digital Personal Data Protection Act, 2023 (India) — statutory framework governing lawful processing, minimization, and protection of digital personal data. |
| **FAIR Principles** | Findable, Accessible, Interoperable, and Reusable — guiding principles for scientific research data management and stewardship. |
| **Invention Disclosure** | An internal, strictly confidential institutional record documenting a potentially novel invention prior to any statutory patent filing; does not itself confer patent protection. |
| **IPC (WIPO)** | International Patent Classification — hierarchical technology classification system maintained by the World Intellectual Property Organization. |
| **ORCID iD** | Open Researcher and Contributor ID — a persistent 16-digit identifier distinguishing individual researchers across scholarly systems. |
| **Principal Investigator (PI)** | The lead researcher holding primary administrative and scientific accountability for a `ResearchProject`. |
| **RESTRICTED_IP** | Highest business confidentiality tier in `MOD-15`, isolating invention disclosures and pre-publication patent records from general staff, analytics, and AI discovery. |
| **SoD (Separation of Duties)** | Governance security control ensuring no single individual can both initiate/author and independently review/approve a sensitive research, deliverable, ethics, IP, or collaboration action. |
| **TRL (Technology Readiness Level)** | Standardized 1-to-9 maturity scale tracking progression of an innovation prototype from basic concept (`TRL-1`) to operational system (`TRL-9`). |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/research/collaborations` -> `/api/v1/research/collaborations` (1 occurrences); COR-03: `/api/v1/research/datasets` -> `/api/v1/research/datasets` (2 occurrences); COR-03: `/api/v1/research/innovation` -> `/api/v1/research/innovation` (4 occurrences); COR-03: `/api/v1/research/ip` -> `/api/v1/research/ip` (7 occurrences); COR-04: Realigned `5` AI Assistant references from `SUB-AI-01` -> `SUB-AI-01`) without altering unrelated functional requirements.
