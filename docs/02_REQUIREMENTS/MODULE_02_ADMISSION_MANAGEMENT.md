# MSU DI — Module 02: Admission Management System (`MOD-02`)

> **Independence & Research Notice:** This specification is part of **MSU DI (MSU Digital Infrastructure)**, an independent academic research and enterprise systems prototype led by Divyesh Bambhaniya. It is **not** an officially commissioned, endorsed, or authorized software system of The Maharaja Sayajirao University of Baroda (MSUB). This document does not claim institutional approval, access to internal university systems, or access to private admission records. All institutional facts are drawn strictly from publicly accessible official sources verified on `2027-01-01`; all architectural proposals, APIs, schemas, and NFR targets are conceptual prototype designs.

---

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Module ID** | `MOD-02` |
| **Module Name** | Admission Management System |
| **Document Path** | `docs/02_REQUIREMENTS/MODULE_02_ADMISSION_MANAGEMENT.md` |
| **Version** | `1.0.0` |
| **Date** | `2027-01-01` (01 January 2027) |
| **Development Stage** | Requirements Research & Module Specification |
| **Developer & Project Owner** | Divyesh Bambhaniya |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` |
| **Baseline Reference** | `v1.0.0` Foundation + `WP-001` (`docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`) |
| **Classification** | Public Independent Research Specification |
| **Status** | Baseline Specification Complete (Pending Institutional Rule Verification) |

---

## 2. Executive Summary

The Admission Management System (`MOD-02`) defines the conceptual requirements, workflow orchestration, configurable business rules, normalized data architecture, conceptual REST APIs, integration contracts, and security controls for a unified university admission lifecycle within the **MSU DI** prototype.

Publicly verified evidence from The Maharaja Sayajirao University of Baroda (`msubaroda.ac.in`), the Government of Gujarat's Gujarat Common Admission Services (`gcas.gujgov.edu.in`), the Admission Committee for Professional Courses (`acpc.gujarat.gov.in`), and MSUB's Office of International Affairs demonstrates that university admissions are **not monolithic**. Instead, admissions operate across distinct statutory and institutional pathways:

1. **State Centralized Regular UG/PG Admissions (GCAS + MSUIS):** Regular UG, PG, and PG Diploma programmes listed under MSUB on GCAS (`77 Programs`, `17 Colleges` observed on `2027-01-01`) alongside university-level registration on MSU Integrated System (`MSUIS`).
2. **State Professional & Diploma Admissions (ACPC / ACPDC + MSUIS):** Engineering (`B.E.`, `M.E.`), Architecture (`B.Arch.`, `MURP`), Pharmacy (`B.Pharm.`, `M.Pharm.`), `MCA`, `MBA`, and Diploma programmes routed through ACPC/ACPDC, AICTE, PMSSS, or Government Nominee allotments, followed by mandatory branch-locked MSUIS registration.
3. **Lateral Entry Admissions (MSU Digital University / MKCL):** Second-year lateral admissions (Diploma-to-Degree and Certificate-to-Diploma) routed through the MSU Digital portal.
4. **Doctoral Admissions (Ph.D. Portal & PET):** Research admissions governed through the dedicated MSUB Ph.D. Framework Portal (`phd.msubaroda.ac.in`) and Ph.D. Entrance Test (PET).
5. **International & NRI Admissions (Office of International Affairs — OIA & ICCR):** Single-window intake for self-financed international students, NRI candidates, foreign nationals of Indian origin, and ICCR scholarship holders, including statutory post-arrival FRRO registration tracking.

Accordingly, `MOD-02` is architected as a **pathway-aware, configuration-driven orchestration module**. Rather than hardcoding unverified institutional cutoffs, merit formulas, or reservation rules, `MOD-02` isolates all policy logic inside versioned, administrator-configurable rule tables while enforcing strict separation of duties, immutable audit logging, UGC original-certificate non-retention compliance, and precondition-gated handover to `MOD-01` (Student Digital Identity) for Permanent Registration Number (PRN) generation.

---

## 3. Purpose

This specification serves four core purposes within the MSU DI repository:

1. **Evidence-Based Domain Mapping:** Document the publicly observable admission pathways, touchpoints, and institutional preconditions at MSUB without fabricating internal workflows or undocumented policies.
2. **Engineering Blueprint:** Provide unambiguous, uniquely numbered functional requirements (`FR-ADMIT-001` through `FR-ADMIT-055`), a 19-entity normalized relational schema, 28 conceptual REST API endpoints, and 6 inter-module integration contracts ready for iterative prototype development.
3. **Security & Compliance by Design:** Embed defensive controls, Role-Based Access Control (RBAC), Separation of Duties (SoD), a STRIDE threat model, and privacy-by-design rules (aligned with India's Digital Personal Data Protection principles and UGC non-retention/fee-refund norms) from the specification phase.
4. **Transparent Gap Tracking:** Explicitly separate verified public facts from proposed prototype requirements, technical recommendations, and open research questions requiring future institutional verification.

---

## 4. Scope

### 4.1 In-Scope Capabilities

`MOD-02` conceptually covers the end-to-end admission lifecycle across the following academic levels and admission categories:

- **Programme Levels:** Undergraduate (UG, including NEP-2020 4-year / 8-semester structures), Postgraduate (PG), Diploma, PG Diploma, Certificate, Professional programmes (Engineering, Architecture, Pharmacy, Management, Computer Applications), and Research programmes (Ph.D. intake orchestration).
- **Admission Categories:** Regular / Fresh applicants, Gap-year cases, Readmission cases, Lateral entry (Diploma-to-Degree / Certificate-to-Diploma), Centralized state-allotted candidates (GCAS, ACPC, ACPDC), Government nominees / PMSSS / AICTE allotments, and International / NRI / ICCR candidates.
- **Core Functional Domains:** Admission cycle publishing, applicant registration, multi-pathway application intake, configurable eligibility verification, digital document management and verification, correction workflows, merit list and seat allocation orchestration, admission offer and confirmation management, fee/refund integration hooks, bilingual notification dispatch, administrative dashboards, and PRN-ready handover to `MOD-01`.

### 4.2 Explicitly Out-of-Scope

To preserve research integrity and architectural boundaries, the following are **excluded** from `MOD-02`:

- **No UI / Visual Design Specification:** This document does not specify color palettes, typography, CSS frameworks, screen wireframes, or visual layouts.
- **No Institutional Policy Fabrication:** `MOD-02` does not define official MSUB eligibility cutoffs, merit tie-breaking formulas, reservation seat percentages, fee schedules, or entrance exam syllabi. All policy parameters must be supplied via configuration by authorized administrators if ever adopted.
- **No Live University Integration:** No live API calls, credentialed scraping, or automated interaction with MSUB portals (`MSUIS`, `phd.msubaroda.ac.in`, `MEP`, GCAS, ACPC, or ACPDC) are designed or permitted.
- **No Master Identity or Financial Ledger Ownership:** Student master identity and PRN lifecycle belong to `MOD-01` (Student Digital Identity); fee structures, payment gateway settlement, and accounting ledgers belong to `MOD-05` (Fee & Financial Management).

---

## 5. Research Methodology

### 5.1 Evidence Classification Framework

Every institutional claim in this document is classified using the four-tier evidence framework established in [University Ecosystem Research Register](../09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md):

| Code | Classification | Definition |
| :--- | :--- | :--- |
| **`E1`** | Primary Official Public Source | Directly published on official MSUB (`msubaroda.ac.in`, `msub.digitaluniversity.ac`), Government of Gujarat (`gcas.gujgov.edu.in`, `acpc.gujarat.gov.in`), or Government of India (`samarth.edu.in`, `abc.gov.in`) domains. |
| **`E2`** | Secondary Reputable Reference | Credible academic, institutional, or technical secondary publications corroborating context (never used to override `E1`). |
| **`E3`** | National / Regulatory Standard & Technical Framework | Official UGC notifications, NEP-2020 / ABC / APAAR frameworks, Samarth eGov reference architecture, OWASP/STRIDE security standards, and WCAG/GIGW accessibility baselines. |
| **`E4`** | Inaccessible / Unverified / Open Gap | Login-gated portals, LAN-only university systems, or internal institutional rules not publicly documented; explicitly logged as open research questions. |

### 5.2 Verification Protocol

- **Access Date:** All live public web verifications were executed on `2027-01-01`.
- **Non-Invasive Access:** Only unauthenticated public pages were inspected. Login-gated portals (`admission.msubaroda.ac.in/vidhyarthi/`, `phd.msubaroda.ac.in/`) and LAN-only systems (`MEP`, `Payroll`, `Audit and Account Management System`) were recorded as `E4` without attempting authentication or bypass.
- **Strict Attribution Separation:** Every requirement and architectural statement distinguishes between **Verified Fact**, **Proposed Requirement**, **Technical Recommendation**, and **Open Research Question** (summarized in Section 19).

---

## 6. Existing Public Ecosystem

Public evidence verified on `2027-01-01` confirms that MSUB operates across 14 Faculties, 9+ Institutes, 3 Constituent Colleges, and 2 Schools (`SRC-ADMIT-001`), with admissions distributed across multiple institutional and state-level platforms rather than a single portal.

### 6.1 Verified Admission Pathways Matrix

| Pathway | Target Programmes | Governing Platform(s) | Verified Key Characteristics | Evidence |
| :--- | :--- | :--- | :--- | :--- |
| **1. Regular UG / PG / PG Diploma** | Regular UG, PG, PG Diploma, Nursing, MPT, B.Com/BBA | **GCAS** (`gcas.gujgov.edu.in`) + **MSUIS** (`admission.msubaroda.ac.in/vidhyarthi/`) | GCAS lists MSUB under Public Universities (`77 Programs`, `17 Colleges` for AY 2026–27), publishes entrance schedules, fee windows (e.g., B.Com fees window), and bilingual English/Gujarati UI + OTP/math CAPTCHA. MSUB portal directs applicants to MSUIS. | `E1` (`SRC-ADMIT-002`, `SRC-ADMIT-007`, `SRC-ADMIT-012`) |
| **2. Professional UG / PG Courses** | `B.E.`, `B.Arch.`, `B.Pharm.`, `M.E.`, `MURP`, `M.Pharm.`, `MCA`, `MBA` | **ACPC** (`acpc.gujarat.gov.in`) + **MSUIS** | Allotment handled by ACPC (or AICTE/PMSSS/Govt. nominee). Admitted students must report to faculty/institute office with ACPC letter and register on MSUIS in the **exact allotted branch** (registering in another branch is invalid). | `E1` (`SRC-ADMIT-003`, `SRC-ADMIT-014`) |
| **3. Diploma Courses** | Diploma programmes | **ACPDC** + **MSUIS** | Allotment handled by ACPDC; reporting, certificate verification, and branch-locked MSUIS registration required before PRN allotment. | `E1` (`SRC-ADMIT-003`) |
| **4. Lateral Entry (2nd Year)** | Diploma-to-Degree, Certificate-to-Diploma | **MSU Digital Website** (`msub.digitaluniversity.ac`) | Official Professional Courses page directs second-year lateral admission students to register on the MSU Digital portal (MKCL platform). | `E1` (`SRC-ADMIT-003`, `SRC-ADMIT-008`) |
| **5. Doctoral (Ph.D.)** | Ph.D. programmes across faculties | **MSUB Ph.D. Portal** (`phd.msubaroda.ac.in`) + **PET** | Dedicated Ph.D. Framework Website referenced on `Admission_PhD` and faculty Ph.D. pages (e.g., Faculty of Arts Ph.D. in Gujarati). Portal itself is login-gated/inaccessible to unauthenticated inspection. | `E1` / `E4` (`SRC-ADMIT-004`, `SRC-ADMIT-013`, `SRC-ADMIT-016`) |
| **6. International / NRI / ICCR** | Certificate, Diploma, UG, PG, PG Diploma, Ph.D. | **Office of International Affairs (OIA)** (`msubaroda.ac.in/Offices/107`, `international-msubaroda.org`) | Established 2011; single-window admission for self-financed international, NRI, foreign nationals of Indian origin, and ICCR scholarship holders; Faculty Nodal Officers appointed per faculty; mandatory **FRRO registration within 14 days** of arrival for visas exceeding 180 days. | `E1` (`SRC-ADMIT-005`) |

### 6.2 Verified Institutional Preconditions & Regulatory Anchors

1. **Three-Gate PRN Allotment Rule (`E1` — `SRC-ADMIT-003`):** Official MSUB Professional Courses guidance explicitly states that a student's **Permanent Registration Number (PRN)** is allotted **only after** all three conditions are satisfied:
   - Verification against the ACPC/ACPDC Admission List (or applicable merit/allotment list);
   - Verification of original/supporting academic certificates; and
   - Payment of stipulated MSUB fees.
2. **Applicant Case Taxonomy (`E1` — `SRC-ADMIT-012`):** Public Faculty of Arts NEP-2020 programme documentation identifies distinct applicant case classifications requiring tailored document checklists: `FRESH CASE`, `GAP CASE`, `READMISSION CASE`, `ITI or DIPLOMA STUDENTS`, and `FOREIGN STUDENTS`, referencing Transfer Certificate, Migration Certificate, and GSEB Enrolment Certificate where applicable.
3. **UGC Fee Refund & Original Certificate Non-Retention (`E1` / `E3` — `SRC-ADMIT-007`):** GCAS hosts the `UGC - Notification on Refund of Fees and Non-Retention of Original Certificates` (`01/06/2026`), establishing that institutions must verify original certificates without permanently retaining them and must honor structured fee refund windows upon withdrawal.
4. **NEP-2020 & ABC / APAAR Alignment (`E1` / `E3` — `SRC-ADMIT-009`, `SRC-ADMIT-011`):** MSUB Examination Section publishes NEP-2020 circulars (including `RMSU12(A)` dated `20-04-2024`, GPU Act 2023 Section 13(7) references) and Academic Bank of Credits (`ABC ID`) instructions. Nationally, `abc.gov.in` links lifelong `APAAR ID` to DigiLocker/NAD/NCrF across 3,255 awarding institutions (148 in Gujarat).
5. **Internal / Inaccessible Systems (`E4` — `SRC-ADMIT-006`, `SRC-ADMIT-015`, `SRC-ADMIT-016`, `SRC-ADMIT-017`):** `Useful_Links` confirms Computer Centre-managed portals (`MSU-IS`, `MSUB PhD Portal`, `MSUB Exam Manager`), linked `Samarth Portal`, and **LAN-only internal portals** (`MSUB Examination Portal (MEP)`, `MSUB Payroll System`, `Audit and Account Management System`). Internal data exchange mechanisms between GCAS/ACPC/ACPDC and MSUIS remain unverified (`E4`).

---

## 7. Functional Requirements

All functional requirements are uniquely numbered (`FR-ADMIT-001` to `FR-ADMIT-055`) across the 11 required functional areas (A–K). **Status Legend:** `Verified Basis` indicates the requirement directly models a publicly confirmed institutional pattern (`E1`/`E3`); `Proposed` indicates an engineering capability proposed for the MSU DI prototype.

### Area A — Admission Information & Cycle Discovery

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-001` | Must | Verified Basis | The system shall allow authorized administrators to publish versioned **Admission Cycles** (academic year, cycle code, open/close timestamps, active status, and pathway type such as GCAS-Linked, ACPC/ACPDC-Reporting, Lateral, Ph.D., or OIA International). |
| `FR-ADMIT-002` | Must | Verified Basis | The system shall maintain a public **Programme Admission Catalog** linked to `MOD-08` (Faculties, Departments, Programmes), displaying programme level (UG/PG/Diploma/Certificate/Professional/Ph.D.), intake capacity, admission pathway, and official schedule milestones. |
| `FR-ADMIT-003` | Must | Proposed | The system shall publish downloadable/viewable admission notices, circulars, entrance test schedules, and official guidelines with effective timestamps, checksums, and archival history. |
| `FR-ADMIT-004` | Should | Verified Basis | The system shall display pathway-specific guidance and official external portal routing notices (e.g., GCAS, ACPC, ACPDC, Ph.D. Portal, OIA) so applicants know whether initial registration occurs on a state portal or directly in the module. |
| `FR-ADMIT-005` | Should | Verified Basis | The system shall support bilingual publication (English and Gujarati) of admission notices, cycle descriptions, and helpdesk instructions, mirroring Gujarat's bilingual GCAS standard. |

### Area B — Applicant Registration & Identity Intake

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-006` | Must | Proposed | The system shall allow prospective applicants to create an **Applicant Account** using verified email and/or mobile OTP authentication with anti-bot protection (rate limiting and challenge verification). |
| `FR-ADMIT-007` | Must | Proposed | The system shall enforce uniqueness checks on primary contact identifiers and configurable government/academic identifiers (e.g., optional ABC/APAAR ID or passport number for international applicants) to prevent duplicate applicant profiles within the same admission cycle. |
| `FR-ADMIT-008` | Must | Verified Basis | The system shall capture applicant admission category and case classification (`FRESH`, `GAP`, `READMISSION`, `LATERAL_DIPLOMA_TO_DEGREE`, `LATERAL_CERT_TO_DIPLOMA`, `ACPC_ACPDC_ALLOTTED`, `GOVT_NOMINEE_PMSSS`, `INTERNATIONAL_SELF_FINANCED`, `NRI`, `ICCR_SCHOLAR`). |
| `FR-ADMIT-009` | Should | Verified Basis | The system shall allow applicants to optionally record and validate format compliance for their 12-digit **ABC / APAAR ID** (for domestic applicants) or passport/visa metadata (for OIA international applicants). |
| `FR-ADMIT-010` | Must | Proposed | The system shall record explicit, timestamped applicant privacy consent (purpose limitation and data processing notice) prior to saving any personal or academic records. |

### Area C — Application Management & Multi-Pathway Submission

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-011` | Must | Proposed | The system shall support dynamic, cycle-bound **Application Forms** whose required fields, qualification history blocks, and document checklists adapt automatically based on programme level, pathway, and applicant case category. |
| `FR-ADMIT-012` | Must | Proposed | The system shall allow applicants to save draft applications, resume editing prior to submission deadline, and view real-time section completion status. |
| `FR-ADMIT-013` | Must | Proposed | The system shall support multi-programme preference selection (`application_programme_choices`) with explicit preference rank ordering where permitted by the cycle configuration. |
| `FR-ADMIT-014` | Must | Verified Basis | For ACPC/ACPDC-allotted professional or diploma applicants, the system shall capture the external allotment reference/letter number and enforce **branch-lock validation** so the applicant can only register for the exact allotted programme/branch. |
| `FR-ADMIT-015` | Must | Proposed | Upon final submission, the system shall generate an immutable, unique `application_number`, lock core fields against unauthorized edits, generate a tamper-evident submission snapshot, and transition status from `DRAFT` to `SUBMITTED`. |
| `FR-ADMIT-016` | Should | Proposed | The system shall allow applicants to withdraw a submitted or confirmed application prior to cycle closure, triggering configurable seat-release and refund-evaluation workflows. |

### Area D — Eligibility Verification

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-017` | Must | Proposed | The system shall store **configurable programme eligibility rules** (`programme_eligibility_rules`) defined per cycle and programme (e.g., required prior qualification level, minimum percentage/grade threshold, subject prerequisites, entrance test requirement, or external allotment proof) without hardcoding institutional policy values in source code. |
| `FR-ADMIT-018` | Must | Proposed | The system shall execute an automated **Preliminary Eligibility Pre-Check** upon submission, flagging missing prerequisites or threshold gaps for human reviewer attention without silently discarding edge cases. |
| `FR-ADMIT-019` | Must | Proposed | The system shall enable authorized Department Admission Coordinators and Admission Officers to record formal **Eligibility Reviews** (`ELIGIBLE`, `PROVISIONALLY_ELIGIBLE`, `CORRECTION_REQUIRED`, `INELIGIBLE`) with mandatory structured reason codes and timestamps. |
| `FR-ADMIT-020` | Must | Verified Basis | For centralized state-allotted candidates (GCAS, ACPC, ACPDC), the system shall support reconciliation against imported official allotment rosters before marking institutional eligibility as verified. |
| `FR-ADMIT-021` | Should | Verified Basis | For international/OIA applicants, the system shall support tracking of equivalence assessment status (e.g., AIU/institutional qualification equivalence) and mandatory post-arrival FRRO 14-day compliance milestones for visas exceeding 180 days. |

### Area E — Document Management & Verification

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-022` | Must | Proposed | The system shall allow applicants to upload required supporting documents (marksheets, transfer/migration certificates, allotment letters, gap affidavits, identity/visa proofs) with strict MIME-type, magic-byte, file-size, and malware-scan validation. |
| `FR-ADMIT-023` | Must | Proposed | The system shall compute and store a cryptographic hash (`SHA-256`) for every uploaded document version to guarantee integrity and detect tampering or duplicate forgery attempts. |
| `FR-ADMIT-024` | Must | Proposed | The system shall provide a **Document Verification Queue** for Document Verification Officers to inspect each document independently and record granular verdicts (`VERIFIED`, `REJECTED_DEFECTIVE`, `REUPLOAD_REQUIRED`, `PHYSICAL_CHECK_PENDING`) with reviewer notes. |
| `FR-ADMIT-025` | Must | Verified Basis | In compliance with UGC non-retention guidelines (`SRC-ADMIT-007`), the system shall record physical original-document sighting/verification timestamps while explicitly tracking that **original certificates are returned immediately to the applicant** (non-retention attestation flag). |
| `FR-ADMIT-026` | Should | Proposed | The system shall support configurable document checklists by applicant case (e.g., Transfer/Migration/GSEB Enrolment certificates for applicable UG cases, Gap Affidavit for `GAP` cases, ACPC/ACPDC Allotment Letter for professional courses, Passport/Visa/ICCR letter for OIA cases). |

### Area F — Application Review & Correction Handling

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-027` | Must | Proposed | The system shall allow reviewers to raise a structured **Correction Request** (`CORRECTION_REQUESTED` status), unlocking only the specific flagged fields or document slots for applicant re-submission within a configurable deadline window. |
| `FR-ADMIT-028` | Must | Proposed | The system shall maintain full version history of all applicant corrections and reviewer decisions so prior submitted values remain auditable. |
| `FR-ADMIT-029` | Must | Proposed | The system shall automatically transition unaddressed correction requests past their expiry deadline to `EXPIRED_INCOMPLETE` (or escalate to Admission Officer review per cycle rule). |
| `FR-ADMIT-030` | Should | Proposed | The system shall enforce workload assignment and conflict-of-interest checks so no staff member can review or approve an application linked to their own user identity. |
| `FR-ADMIT-031` | Should | Proposed | The system shall allow Faculty Admission Authorities to perform final supervisory review and override/escalate disputed eligibility determinations with mandatory written justification logged in `admission_audit_logs`. |

### Area G — Merit Generation, Seat Allocation & Selection

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-032` | Must | Proposed | The system shall support configurable **Merit Computation Rules** per cycle and programme (or direct ingestion of externally published GCAS/ACPC/ACPDC/PET merit ranks) without hardcoding university-specific weightages or tie-breakers. |
| `FR-ADMIT-033` | Must | Proposed | The system shall generate versioned, immutable **Merit Lists** (Provisional, Revised, Final, Round-wise) with cryptographic digest hashes, approval status (`DRAFT`, `UNDER_REVIEW`, `APPROVED`, `PUBLISHED`), and multi-level sign-off before publication. |
| `FR-ADMIT-034` | Must | Proposed | The system shall manage **Seat Allocation** (`seat_allocations`) against configured programme intake matrices (category buckets defined strictly by authorized administrator configuration), preventing over-allocation beyond sanctioned intake unless explicitly authorized as supernumerary (e.g., ICCR/PMSSS/OIA). |
| `FR-ADMIT-035` | Must | Proposed | The system shall support **Waiting List** tracking and automated/controlled promotion of waitlisted candidates when confirmed seats are vacated through expiry, rejection, or withdrawal. |
| `FR-ADMIT-036` | Should | Proposed | The system shall allow applicants to file time-bound **Merit Grievance / Discrepancy Requests** against provisional merit lists prior to final merit publication. |

### Area H — Admission Offer & Confirmation

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-037` | Must | Proposed | Upon Faculty/University Authority approval of seat allocation, the system shall generate a time-bound **Admission Offer** (`admission_offers`) specifying allotted programme, branch, category, fee demand reference, and acceptance deadline. |
| `FR-ADMIT-038` | Must | Proposed | The system shall allow applicants to explicitly `ACCEPT` or `DECLINE` an active admission offer within the validity window; unaccepted offers past deadline shall automatically transition to `EXPIRED` and release the reserved seat. |
| `FR-ADMIT-039` | Must | Verified Basis | The system shall gate **Final Admission Confirmation** (`admission_confirmations`) on three mandatory verified preconditions: (1) verified merit/allotment list match, (2) verified required certificates, and (3) verified admission fee payment reconciliation from `MOD-05`. |
| `FR-ADMIT-040` | Must | Verified Basis | Only after Final Admission Confirmation succeeds shall `MOD-02` emit an idempotent **Student Handover Event** to `MOD-01` (Student Digital Identity) to initiate PRN allocation, storing only the returned `student_identity_ref` / `prn_status` without duplicating master student records. |
| `FR-ADMIT-041` | Should | Proposed | The system shall generate a verifiable **Provisional Admission Confirmation Slip** containing application number, allotted programme/branch, confirmation timestamp, and verification hash/QR payload. |

### Area I — Admission Fee & Refund Integration

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-042` | Must | Proposed | The system shall request an **Admission Fee Demand** from `MOD-05` (Fee & Financial Management) upon application submission (if application fee applies) and upon offer generation (admission/tuition fee), storing only the payment reference and reconciliation status in `admission_payments`. |
| `FR-ADMIT-043` | Must | Proposed | The system shall process payment status updates (`INITIATED`, `PENDING`, `CONFIRMED`, `FAILED`, `REVERSED`, `REFUND_REQUESTED`, `REFUNDED`) strictly via authenticated, idempotent callbacks/reconciliation from `MOD-05`. |
| `FR-ADMIT-044` | Must | Proposed | When a payment fails or times out, the system shall retain the offer within its active validity window, allow safe idempotent retry without double-charging, and prevent duplicate confirmation records. |
| `FR-ADMIT-045` | Must | Verified Basis | Upon applicant withdrawal or cancellation, the system shall submit a structured **Refund Eligibility Trigger** to `MOD-05` carrying exact withdrawal timestamp and cycle start date to support UGC fee-refund policy compliance (`SRC-ADMIT-007`). |
| `FR-ADMIT-046` | Should | Proposed | The system shall allow Finance Officers to view reconciled admission fee ledgers and flag payment discrepancies before final confirmation is unlocked. |

### Area J — Applicant & Staff Communication

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-047` | Must | Proposed | The system shall dispatch event-driven notifications via `MOD-13` (Notifications & Communication) for key lifecycle transitions: registration OTP, submission receipt, correction request, document rejection, merit publication, offer issuance, payment confirmation, offer expiry warning, and final admission confirmation. |
| `FR-ADMIT-048` | Should | Verified Basis | The system shall support bilingual notification templates (English and Gujarati) managed as versioned configurations. |
| `FR-ADMIT-049` | Must | Proposed | The system shall log every dispatched notification attempt (`admission_notifications`) with recipient reference, channel, template ID, dispatch timestamp, and delivery status without storing sensitive secrets (such as raw OTPs) in plaintext logs. |
| `FR-ADMIT-050` | Should | Proposed | The system shall allow University Admission Administrators to broadcast cycle-wide schedule updates (e.g., revised entrance test dates or extended fee windows) to targeted applicant cohorts. |

### Area K — Administrative Dashboard & Governance Controls

| ID | Priority | Basis | Requirement Statement |
| :--- | :--- | :--- | :--- |
| `FR-ADMIT-051` | Must | Proposed | The system shall provide role-scoped operational queues showing pending document verifications, pending eligibility reviews, unresolved correction requests, expiring offers, and payment reconciliation exceptions. |
| `FR-ADMIT-052` | Must | Proposed | The system shall enforce **Separation of Duties (SoD)** across document verification, eligibility review, merit approval, fee reconciliation, and final admission confirmation. |
| `FR-ADMIT-053` | Must | Proposed | The system shall write an immutable, append-only audit entry (`admission_audit_logs`) for every state transition, configuration change, merit publication, manual override, and PII access event. |
| `FR-ADMIT-054` | Must | Proposed | The system shall provide read-only audit inspection and exportable compliance reports for the **Auditor / Read-only Reviewer** role without exposing any mutation controls. |
| `FR-ADMIT-055` | Should | Proposed | The system shall publish anonymized, aggregated admission funnel metrics to `MOD-18` (University Analytics) while stripping direct applicant PII. |

---

## 8. User Roles, RBAC & Separation of Duties

`MOD-02` defines **9 distinct user roles** governed by least-privilege Role-Based Access Control (RBAC), Faculty/Department Attribute-Based Access Control (ABAC) scoping, and mandatory Separation of Duties (SoD).

### 8.1 Role Definitions

| Role ID | Role Name | Scope | Core Responsibilities |
| :--- | :--- | :--- | :--- |
| `RL-01` | **Applicant** | Own records only | Register, complete/edit draft applications, upload documents, respond to correction requests, view merit/offer status, accept/decline offers, initiate payment via `MOD-05`, request withdrawal. |
| `RL-02` | **Admission Officer** | Assigned Faculty / Central Admission Cell | Triage submitted applications, coordinate intake workflows, manage correction cycles, reconcile external allotment rosters (GCAS/ACPC/ACPDC), and prepare provisional seat allocations. |
| `RL-03` | **Department Admission Coordinator** | Assigned Department(s) | Verify academic eligibility against department programme rules, review subject prerequisites/qualifications, and recommend departmental selection/waitlist actions. |
| `RL-04` | **Faculty Admission Authority** | Assigned Faculty (e.g., Dean / Faculty Nodal Officer) | Approve departmental eligibility recommendations, sign off on faculty merit lists and seat allocations, resolve escalated disputes, and authorize final admission confirmation. |
| `RL-05` | **University Admission Administrator** | University-wide (Non-Financial) | Create and publish admission cycles, configure programme eligibility and merit rules, publish university-wide notices, manage cycle deadlines, and oversee cross-faculty intake governance. |
| `RL-06` | **Document Verification Officer** | Assigned Verification Queue | Inspect uploaded documents and physical originals, record granular verification verdicts, flag defective uploads, and attest non-retention of original certificates. |
| `RL-07` | **Finance Officer** | Fee & Payment Reconciliation Scope | Verify fee demand/payment reconciliation records from `MOD-05`, resolve failed/disputed payment exceptions, and approve refund triggers upon withdrawal. |
| `RL-08` | **System Administrator** | Infrastructure & Technical Config | Manage RBAC role bindings, MFA enforcement, integration endpoints, backup/recovery, and technical health—**explicitly blocked** from altering merit scores, eligibility verdicts, or admission approvals. |
| `RL-09` | **Auditor / Read-only Reviewer** | University-wide Read-Only | Inspect immutable audit logs, merit list digests, verification trails, override justifications, and anonymized reports; zero create/update/delete permissions on admission data. |

### 8.2 RBAC Permissions Matrix

*Legend: `C` = Create, `R` = Read, `U` = Update, `A` = Approve/Publish, `S` = Scoped (Own/Dept/Faculty), `—` = No Access.*

| Capability / Resource | Applicant (`RL-01`) | Admission Officer (`RL-02`) | Dept Coord (`RL-03`) | Faculty Authority (`RL-04`) | Univ Admin (`RL-05`) | Doc Verifier (`RL-06`) | Finance Officer (`RL-07`) | Sys Admin (`RL-08`) | Auditor (`RL-09`) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| Admission Cycles & Rules | `R` | `R` | `R` | `R` | `C/R/U/A` | `R` | `R` | `R` | `R` |
| Applicant Profile & Application | `C/R/U (S)` | `R/U (S)` | `R (S)` | `R (S)` | `R` | `R (S)` | `R (Limited)` | `—` | `R` |
| Document Upload | `C/R (S)` | `R (S)` | `R (S)` | `R (S)` | `R` | `R (S)` | `—` | `—` | `R` |
| Document Verification Verdict | `R (S)` | `R (S)` | `R (S)` | `R (S)` | `R` | `C/R/U (S)` | `—` | `—` | `R` |
| Eligibility Review Verdict | `R (S)` | `C/R (S)` | `C/R/U (S)` | `R/A (S)` | `R` | `R (S)` | `—` | `—` | `R` |
| Merit List Generation / Publish | `R (Pub)` | `C/R (S)` | `R (S)` | `R/A (S)` | `C/R/A` | `—` | `—` | `—` | `R` |
| Seat Allocation & Offers | `R/U (Accept)` | `C/R (S)` | `R (S)` | `R/A (S)` | `R/A` | `—` | `R` | `—` | `R` |
| Payment Reconciliation & Refund | `R (S)` | `R (S)` | `—` | `R (S)` | `R` | `—` | `R/U/A` | `—` | `R` |
| Final Confirmation & MOD-01 Handover | `R (S)` | `C/R (S)` | `R (S)` | `A (S)` | `A` | `—` | `R` | `—` | `R` |
| Audit Logs & Compliance Exports | `—` | `R (S)` | `R (S)` | `R (S)` | `R` | `—` | `R (Fin)` | `R (Tech)` | `R (Full)` |
| Role & Security Configuration | `—` | `—` | `—` | `—` | `R` | `—` | `—` | `C/R/U` | `R` |

### 8.3 Mandatory Separation of Duties (SoD) Rules

1. **Verification vs. Approval:** A `Document Verification Officer` (`RL-06`) shall not hold `Faculty Admission Authority` (`RL-04`) approval rights for the same application.
2. **Merit Generation vs. Publication Approval:** Draft merit generation (`RL-02`/`RL-05`) requires independent supervisory approval (`RL-04` or second-level `RL-05`) prior to publication (`four-eyes principle`).
3. **Financial vs. Academic Independence:** Academic staff (`RL-02`, `RL-03`, `RL-04`) cannot mark payments as `CONFIRMED` or issue refunds; only `MOD-05` callbacks or `Finance Officer` (`RL-07`) reconciliation can confirm payment status.
4. **Technical vs. Functional Separation:** `System Administrator` (`RL-08`) cannot create, edit, verify, or approve applicant records, merit lists, or offers.
5. **Audit Independence:** `Auditor / Read-only Reviewer` (`RL-09`) cannot hold any mutating operational role in the same admission cycle.

---

## 9. End-to-End Workflows

### 9.1 Primary Admission Lifecycle & All Six Alternative Paths

The following workflow illustrates the complete `MOD-02` state machine from **Admission Announcement** through **MOD-01 Handover**, explicitly modeling all six required alternative/exception paths: **Incomplete**, **Ineligible**, **Correction Request**, **Failed Payment**, **Waiting List**, and **Rejected**.

```mermaid
flowchart TD
    A["1. Admission Announcement & Cycle Publication"] --> B["2. Applicant Registration (OTP / Identity Intake)"]
    B --> C["3. Application Draft & Submission"]
    C --> D{"Complete & Valid?"}
    D -- "No: Missing Fields / Docs" --> E["ALT-1: Incomplete Application (Draft / Expired)"]
    E -- "Resumed Before Deadline" --> C
    D -- "Yes: Locked & Submitted" --> F["4. Document Verification Queue (RL-06)"]

    F --> G{"Documents Valid?"}
    G -- "Defective / Unclear" --> H["ALT-3: Correction Request (Scoped Unlock + Timer)"]
    H -- "Re-uploaded in Time" --> F
    H -- "Deadline Expired" --> E
    G -- "Fraudulent / Unverifiable" --> R["ALT-6: Rejected (Reason Logged + Audit)"]
    G -- "Verified + Non-Retention Logged" --> I["5. Eligibility Verification (RL-03 / Roster Check)"]

    I --> J{"Eligible for Programme?"}
    J -- "Criteria Not Met" --> K["ALT-2: Ineligible (Structured Reason + Notice)"]
    J -- "Clarification Needed" --> H
    J -- "Eligible" --> L["6. Merit & Seat Allocation (Configurable Rules / External Rank)"]

    L --> M{"Seat Available?"}
    M -- "No: Waitlist Rank Assigned" --> W["ALT-5: Waiting List Queue"]
    W -- "Seat Vacated & Promoted" --> N["7. Faculty / University Approval (RL-04 / RL-05)"]
    W -- "Cycle Closed Without Seat" --> R
    M -- "Yes: Seat Reserved" --> N

    N --> O{"Approved?"}
    O -- "No: Escalation Rejected" --> R
    O -- "Yes" --> P["8. Admission Offer Issued (Time-Bound)"]

    P --> Q{"Applicant Response?"}
    Q -- "Declined / Expired" --> S["Seat Released -> Trigger Waitlist Promotion"]
    S --> W
    Q -- "Accepted" --> T["9. Admission Fee Payment via MOD-05"]

    T --> U{"Payment Reconciled?"}
    U -- "Failed / Timed Out" --> V["ALT-4: Failed Payment (Retry Within Offer Window)"]
    V -- "Retry Payment" --> T
    V -- "Offer Window Expired" --> S
    U -- "Confirmed by MOD-05 / RL-07" --> X["10. Final Admission Confirmation (3-Gate Verified)"]

    X --> Y["11. Idempotent Handover to MOD-01 (Student Digital Identity / PRN)"]
    X -- "Post-Confirmation Withdrawal" --> Z["Trigger Refund Evaluation in MOD-05 & Release Seat"]
```

### 9.2 Cross-Module Handover Sequence (Confirmation to PRN Allocation)

```mermaid
sequenceDiagram
    participant App as Applicant (RL-01)
    participant Mod2 as MOD-02 Admission Mgmt
    participant Mod5 as MOD-05 Fee & Finance
    participant Auth as Faculty Authority (RL-04)
    participant Mod1 as MOD-01 Student Identity
    participant Mod13 as MOD-13 Notifications

    App->>Mod2: Accept Admission Offer (offer_id)
    Mod2->>Mod5: Create Fee Demand (application_id, programme_id, category)
    Mod5-->>Mod2: Return fee_demand_id & Payment Reference
    App->>Mod5: Complete Admission Fee Payment
    Mod5-->>Mod2: Webhook / Reconciled Payment CONFIRMED (idempotency_key)
    Mod2->>Mod2: Verify 3 Gates (Merit/Allotment + Docs Verified + Fee Confirmed)
    Auth->>Mod2: Approve Final Admission Confirmation
    Mod2->>Mod1: Emit Handover Request (verified_profile_ref, programme_id, cycle_id)
    Mod1-->>Mod2: Return student_identity_ref & PRN Allocation Status
    Mod2->>Mod13: Dispatch Bilingual Confirmation Slip & PRN Notice
```

---

## 10. Business Rules

All business rules are designed as **data-driven, administrator-configurable policies**. No official MSUB eligibility cutoff, merit weightage, reservation percentage, or fee amount is hardcoded or fabricated in this specification.

| Rule ID | Category | Rule Statement | Configurability / Verification Status |
| :--- | :--- | :--- | :--- |
| `BR-ADMIT-001` | Cycle Governance | An application may only be submitted when `admission_cycles.status = 'OPEN'` and current server UTC timestamp lies within `[open_at, close_at]`. | Proposed — Configurable per cycle. |
| `BR-ADMIT-002` | Pathway & Branch Lock | For ACPC/ACPDC-allotted professional or diploma applicants, the selected `programme_id` must exactly match the branch code on the verified ACPC/ACPDC Allotment Letter; cross-branch registration is strictly blocked. | **Verified Fact** (`E1` — `SRC-ADMIT-003`). |
| `BR-ADMIT-003` | Three-Gate PRN Precondition | Handover to `MOD-01` for PRN allotment is blocked unless: (1) `eligibility_reviews.verdict = 'ELIGIBLE'` (including ACPC/ACPDC/GCAS list match where applicable), (2) all mandatory `submitted_documents` have `verification_status = 'VERIFIED'`, and (3) `admission_payments.payment_status = 'CONFIRMED'`. | **Verified Fact** (`E1` — `SRC-ADMIT-003`). |
| `BR-ADMIT-004` | Original Document Non-Retention | Physical original certificates may be sighted for verification only and must be returned to the applicant; `document_verifications.originals_returned_flag` must be recorded as `TRUE`. | **Verified Fact** (`E1`/`E3` — `SRC-ADMIT-007` UGC Notification `01/06/2026`). |
| `BR-ADMIT-005` | Configurable Eligibility Rules | Minimum qualifying marks, required subjects, maximum gap years, and entrance test prerequisites must be evaluated strictly from versioned `programme_eligibility_rules` rows configured by authorized administrators. | Proposed — **Official MSU rules unverified (`E4`)**. |
| `BR-ADMIT-006` | Configurable Merit & Reservation | Merit scoring formulas, tie-breaking rules, and category seat matrices must be externalized in signed cycle configuration (or imported from official GCAS/ACPC/ACPDC merit rosters). | Proposed — **Official MSU formulas/quotas unverified (`E4`)**. |
| `BR-ADMIT-007` | Offer Validity & Seat Release | Every issued `admission_offers` record carries a strict `expires_at` timestamp; if not accepted and paid before expiry, the offer automatically transitions to `EXPIRED` and frees the `seat_allocations` slot for the next eligible waitlisted candidate. | Proposed — Configurable window per round. |
| `BR-ADMIT-008` | Correction Window Limit | Applicants placed in `CORRECTION_REQUESTED` may edit only explicitly flagged fields/documents within the configured `correction_deadline`; maximum correction cycles per application are bounded by cycle policy. | Proposed — Configurable per cycle. |
| `BR-ADMIT-009` | International FRRO Tracking | For international applicants (`INTERNATIONAL_SELF_FINANCED`, `ICCR_SCHOLAR`, `NRI` on foreign passport) with visa duration `> 180` days, the system flags mandatory FRRO registration tracking within `14` days of arrival for OIA Nodal Officer follow-up. | **Verified Fact** (`E1` — `SRC-ADMIT-005`). |
| `BR-ADMIT-010` | Refund Trigger Integrity | Post-payment withdrawals generate an immutable refund trigger to `MOD-05` with exact UTC withdrawal timestamp; refund slab computation is owned by `MOD-05` under UGC refund rules (`SRC-ADMIT-007`). | Verified Basis (`E1`/`E3`) + Proposed boundary. |
| `BR-ADMIT-011` | Immutable Auditability | No user role (including `System Administrator`) may update or delete rows in `admission_audit_logs`; every state transition writes a hash-chained audit record. | Proposed — Security control. |

---

## 11. Database Requirements

`MOD-02` specifies **19 normalized relational entities** designed for PostgreSQL (production prototype target) and SQLite 3 (portable Termux local testing). Data classifications follow [Data Classification](../04_DATABASE/DATA_CLASSIFICATION.md): `Public`, `Internal`, `Confidential`, and `Restricted PII`.

### 11.1 Entity Relationship Overview

```mermaid
erDiagram
    ADMISSION_CYCLES ||--o{ APPLICATION_FORMS : configures
    ADMISSION_CYCLES ||--o{ PROGRAMME_ELIGIBILITY_RULES : governs
    ADMISSION_CYCLES ||--o{ APPLICATIONS : receives
    ADMISSION_CYCLES ||--o{ MERIT_LISTS : publishes
    PROGRAMMES ||--o{ PROGRAMME_ELIGIBILITY_RULES : defines
    PROGRAMMES ||--o{ APPLICATION_PROGRAMME_CHOICES : targeted_by
    PROGRAMMES ||--o{ MERIT_LISTS : ranks_for
    PROGRAMMES ||--o{ SEAT_ALLOCATIONS : allocates
    APPLICANTS ||--o{ APPLICATIONS : submits
    APPLICATIONS ||--o{ APPLICATION_PROGRAMME_CHOICES : includes
    APPLICATIONS ||--o{ APPLICANT_QUALIFICATIONS : records
    APPLICATIONS ||--o{ SUBMITTED_DOCUMENTS : attaches
    SUBMITTED_DOCUMENTS ||--o{ DOCUMENT_VERIFICATIONS : audited_by
    APPLICATIONS ||--o{ ELIGIBILITY_REVIEWS : evaluated_by
    MERIT_LISTS ||--o{ MERIT_LIST_ENTRIES : contains
    APPLICATIONS ||--o{ MERIT_LIST_ENTRIES : ranked_in
    APPLICATIONS ||--o{ SEAT_ALLOCATIONS : assigned
    SEAT_ALLOCATIONS ||--o{ ADMISSION_OFFERS : generates
    ADMISSION_OFFERS ||--o| ADMISSION_CONFIRMATIONS : confirmed_by
    APPLICATIONS ||--o{ ADMISSION_PAYMENTS : pays
    APPLICATIONS ||--o{ ADMISSION_AUDIT_LOGS : tracks
    APPLICATIONS ||--o{ ADMISSION_NOTIFICATIONS : triggers
```

### 11.2 Normalized Entity Specifications (19 Entities)

| # | Entity Name | Purpose | Primary Key | Foreign Keys | Important Fields | Data Classification | Key Relationships & Validation Rules |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `admission_cycles` | Defines academic admission cycles, pathways, and active date windows. | `cycle_id` (UUID) | — | `academic_year`, `cycle_code` (UNIQUE), `pathway_type`, `open_at`, `close_at`, `status`, `created_by`, `created_at` | `Public` | 1:N with `applications`, `merit_lists`, `application_forms`. Constraint: `close_at > open_at`; `status` in (`DRAFT`, `OPEN`, `CLOSED`, `ARCHIVED`). |
| 2 | `programmes` | Local read-only/synced catalog reference of programmes from `MOD-08`. | `programme_id` (UUID) | `faculty_ref_id`, `department_ref_id` (from `MOD-08`) | `programme_code` (UNIQUE), `programme_name`, `level` (`UG`/`PG`/`DIPLOMA`/`CERT`/`PROF`/`PHD`), `pathway_mode`, `sanctioned_intake`, `is_active` | `Public` | 1:N with `programme_eligibility_rules`, `seat_allocations`. Constraint: `sanctioned_intake >= 0`; synchronized from `MOD-08`. |
| 3 | `programme_eligibility_rules` | Versioned, administrator-configurable eligibility criteria per cycle & programme. | `rule_id` (UUID) | `cycle_id`, `programme_id` | `rule_version`, `min_qualification_level`, `rule_expression_json`, `requires_entrance_test`, `requires_external_allotment`, `effective_from`, `approved_by` | `Internal` | N:1 to `admission_cycles` and `programmes`. Constraint: UNIQUE `(cycle_id, programme_id, rule_version)`; JSON schema validated on write. |
| 4 | `application_forms` | Dynamic form schema and required document checklist per cycle/level/case. | `form_id` (UUID) | `cycle_id` | `programme_level`, `applicant_case_type`, `form_schema_json`, `required_doc_types_json`, `version`, `is_published` | `Internal` | N:1 to `admission_cycles`. Constraint: Immutable once `is_published = TRUE` and referenced by submitted applications. |
| 5 | `applicants` | Applicant intake identity prior to `MOD-01` student onboarding. | `applicant_id` (UUID) | `student_identity_ref` (nullable, from `MOD-01`) | `full_name`, `date_of_birth`, `email` (UNIQUE), `mobile_e164` (UNIQUE), `nationality_code`, `abc_apaar_id` (nullable), `consent_recorded_at`, `created_at` | `Restricted PII` | 1:N with `applications`. Constraint: `consent_recorded_at IS NOT NULL`; PII encrypted at rest; never duplicates `MOD-01` master student ledger. |
| 6 | `applications` | Core admission application record and lifecycle state machine. | `application_id` (UUID) | `cycle_id`, `applicant_id`, `form_id` | `application_number` (UNIQUE), `applicant_case_type`, `pathway_type`, `external_allotment_ref` (nullable), `status`, `submitted_at`, `correction_deadline`, `snapshot_sha256` | `Confidential` | N:1 to `admission_cycles`, `applicants`. Constraint: Valid state transitions enforced; `external_allotment_ref` required for `ACPC`/`ACPDC` pathways. |
| 7 | `application_programme_choices` | Ranked programme preferences selected within an application. | `choice_id` (UUID) | `application_id`, `programme_id` | `preference_rank`, `branch_locked_flag`, `choice_status`, `created_at` | `Confidential` | N:1 to `applications`, `programmes`. Constraint: UNIQUE `(application_id, preference_rank)` and UNIQUE `(application_id, programme_id)`; `branch_locked_flag = TRUE` restricts to 1 exact allotted choice. |
| 8 | `applicant_qualifications` | Prior academic history (10th, 12th, Diploma, UG, PG, PET/Entrance scores). | `qualification_id` (UUID) | `application_id` | `exam_level`, `board_or_university`, `passing_year`, `roll_or_seat_no`, `percentage_or_cgpa`, `scale_type`, `stream_or_subject` | `Confidential` | N:1 to `applications`. Constraint: `passing_year` within valid range; `percentage_or_cgpa >= 0`. |
| 9 | `submitted_documents` | Metadata and integrity hashes of applicant-uploaded supporting documents. | `document_id` (UUID) | `application_id` | `document_type`, `storage_object_key`, `mime_type`, `file_size_bytes`, `sha256_hash`, `malware_scan_status`, `version_no`, `uploaded_at` | `Restricted PII` | N:1 to `applications`; 1:N with `document_verifications`. Constraint: `malware_scan_status = 'CLEAN'` required before reviewer viewing; strict MIME allowlist. |
| 10 | `document_verifications` | Granular verification verdicts and UGC non-retention attestations. | `verification_id` (UUID) | `document_id`, `verified_by_user_id` | `verdict` (`VERIFIED`/`REJECTED_DEFECTIVE`/`REUPLOAD_REQUIRED`), `physical_original_sighted`, `originals_returned_flag`, `remarks`, `verified_at` | `Confidential` | N:1 to `submitted_documents`. Constraint: `originals_returned_flag = TRUE` mandatory whenever `physical_original_sighted = TRUE`; SoD check blocks self-verification. |
| 11 | `eligibility_reviews` | Formal departmental/officer eligibility evaluations per programme choice. | `review_id` (UUID) | `application_id`, `choice_id`, `rule_id`, `reviewer_user_id` | `automated_precheck_result`, `verdict` (`ELIGIBLE`/`PROVISIONAL`/`CORRECTION_REQUIRED`/`INELIGIBLE`), `reason_code`, `reviewer_notes`, `reviewed_at` | `Confidential` | N:1 to `applications`, `application_programme_choices`. Constraint: `reason_code` mandatory for `INELIGIBLE` or `CORRECTION_REQUIRED`. |
| 12 | `merit_lists` | Versioned, signed merit list headers per cycle, programme, and round. | `merit_list_id` (UUID) | `cycle_id`, `programme_id`, `approved_by_user_id` | `round_number`, `list_type` (`PROVISIONAL`/`REVISED`/`FINAL`), `source_type` (`COMPUTED`/`EXTERNAL_ROSTER`), `status`, `list_sha256`, `published_at` | `Public` (after publish) | 1:N with `merit_list_entries`. Constraint: Requires `approved_by_user_id != generated_by_user_id` (SoD) before `status = 'PUBLISHED'`. |
| 13 | `merit_list_entries` | Individual applicant rankings within a published or draft merit list. | `entry_id` (UUID) | `merit_list_id`, `application_id` | `merit_rank`, `category_code`, `computed_or_imported_score`, `tie_break_metadata_json`, `entry_status` (`SELECTED`/`WAITLISTED`/`EXCLUDED`) | `Confidential` (masked on public publish) | N:1 to `merit_lists`, `applications`. Constraint: UNIQUE `(merit_list_id, application_id)`; public publication masks direct PII (shows application number + rank). |
| 14 | `seat_allocations` | Tracks seat reservations, category buckets, and waitlist promotions. | `allocation_id` (UUID) | `cycle_id`, `programme_id`, `application_id`, `merit_list_id` | `seat_bucket_code`, `allocation_round`, `allocation_status` (`RESERVED`/`CONFIRMED`/`RELEASED`/`CANCELLED`), `is_supernumerary`, `allocated_at` | `Confidential` | 1:N with `admission_offers`. Constraint: Active `RESERVED`+`CONFIRMED` non-supernumerary count `<= programmes.sanctioned_intake` (enforced via transactional lock). |
| 15 | `admission_offers` | Time-bound formal admission offers issued to selected applicants. | `offer_id` (UUID) | `allocation_id`, `application_id`, `issued_by_user_id` | `offer_code` (UNIQUE), `issued_at`, `expires_at`, `applicant_response` (`PENDING`/`ACCEPTED`/`DECLINED`/`EXPIRED`), `responded_at` | `Confidential` | N:1 to `seat_allocations`; 1:0..1 with `admission_confirmations`. Constraint: `expires_at > issued_at`; single active offer per programme choice. |
| 16 | `admission_confirmations` | Final confirmed admission records and `MOD-01` handover status. | `confirmation_id` (UUID) | `offer_id`, `application_id`, `approved_by_user_id` | `confirmation_code` (UNIQUE), `three_gate_verified_flag`, `confirmed_at`, `mod01_handover_status` (`PENDING`/`SYNCED`/`FAILED`), `mod01_student_ref`, `frro_tracking_required` | `Confidential` | 1:1 with accepted `admission_offers`. Constraint: `three_gate_verified_flag = TRUE` required; `mod01_handover_status` idempotently tracked. |
| 17 | `admission_payments` | Admission fee demand references and reconciled statuses from `MOD-05`. | `payment_record_id` (UUID) | `application_id`, `offer_id` (nullable) | `mod05_fee_demand_id` (UNIQUE), `payment_purpose` (`APPLICATION_FEE`/`ADMISSION_FEE`), `amount_minor_units`, `currency_code`, `payment_status`, `idempotency_key`, `reconciled_at` | `Confidential` | N:1 to `applications`. Constraint: No card/bank credentials stored; `payment_status` updated only via verified `MOD-05` callback or Finance Officer reconciliation. |
| 18 | `admission_audit_logs` | Immutable, append-only security and governance audit trail. | `audit_id` (UUID) | `application_id` (nullable), `actor_user_id` | `actor_role`, `action_type`, `entity_type`, `entity_id`, `before_hash`, `after_hash`, `prev_log_sha256`, `log_sha256`, `ip_hash`, `occurred_at` | `Internal` (Restricted Access) | Append-only; `UPDATE`/`DELETE` revoked at DB privilege level; hash-chained for tamper detection. |
| 19 | `admission_notifications` | Dispatch log for applicant and staff notifications routed via `MOD-13`. | `notification_id` (UUID) | `application_id` (nullable), `recipient_user_id` | `mod13_message_ref`, `channel` (`EMAIL`/`SMS`/`PORTAL`), `language_code` (`en`/`gu`), `template_code`, `delivery_status`, `sent_at` | `Internal` | N:1 to `applications`. Constraint: No raw OTPs or PII document contents stored in notification payload logs. |

---

## 12. API Requirements (Conceptual Prototype Specification)

> **Important Notice:** All REST API endpoints below are **conceptual prototype designs** for `MOD-02` within the MSU DI architecture. None of these endpoints exist at The Maharaja Sayajirao University of Baroda.

### 12.1 Common API Conventions

- **Base Prefix:** `/api/v1/admissions`
- **Transport & Auth:** HTTPS (TLS 1.3), OAuth 2.0 / OIDC Bearer JWT issued by `MOD-19`, strict RBAC + Faculty/Department ABAC enforcement.
- **Idempotency:** All state-mutating `POST` requests (submission, offer acceptance, payment webhook, `MOD-01` handover) require an `Idempotency-Key` header.
- **Standard Error Envelope:** `{ "error_code": "STRING", "message": "STRING", "details": [], "trace_id": "UUID" }` using HTTP status codes `400` (Bad Request), `401` (Unauthorized), `403` (Forbidden / SoD Violation), `404` (Not Found), `409` (State/Intake Conflict), `422` (Validation/Rule Failure), `429` (Rate Limited), `500` (Internal Error).

### 12.2 Conceptual REST Endpoint Catalog (28 Endpoints)

| # | Method | Route | Purpose | Authorized Roles | Key Request / Response Fields | Validation & Key Error Codes |
| :-: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `GET` | `/api/v1/admissions/cycles` | List published admission cycles & active windows. | Public, All Roles | Query: `academic_year`, `pathway_type`, `status`. Res: `cycles[]`. | Valid enum filters; `400` invalid filter. |
| 2 | `POST` | `/api/v1/admissions/cycles` | Create a new admission cycle. | `RL-05` | Req: `academic_year`, `cycle_code`, `pathway_type`, `open_at`, `close_at`. Res: `cycle_id`, `status`. | `close_at > open_at`; unique `cycle_code`; `403`, `409`, `422`. |
| 3 | `PATCH` | `/api/v1/admissions/cycles/{cycle_id}` | Update cycle status or extend deadlines. | `RL-05` | Req: `status`, `close_at`, `change_reason`. Res: updated cycle. | Audit reason required; `403`, `404`, `409`. |
| 4 | `GET` | `/api/v1/admissions/programmes` | List admission-enabled programmes & intake catalog. | Public, All Roles | Query: `cycle_id`, `level`, `faculty_id`. Res: `programmes[]`. | `400` invalid query params. |
| 5 | `POST` | `/api/v1/admissions/programmes/{programme_id}/eligibility-rules` | Configure versioned eligibility rules for a programme. | `RL-05` | Req: `cycle_id`, `rule_expression_json`, `requires_external_allotment`. Res: `rule_id`, `rule_version`. | JSON schema check; `403`, `422`. |
| 6 | `POST` | `/api/v1/admissions/applicants/register` | Register a new applicant account with consent. | Public (Rate-Limited) | Req: `full_name`, `email`, `mobile_e164`, `consent_accepted`, `captcha_token`. Res: `applicant_id`, `otp_challenge_id`. | Explicit consent mandatory; duplicate check; `409`, `422`, `429`. |
| 7 | `POST` | `/api/v1/admissions/applicants/verify-otp` | Verify registration OTP and activate applicant session. | Public (Rate-Limited) | Req: `otp_challenge_id`, `otp_code`. Res: `verified: true`. | Max retry limit; expiry check; `401`, `429`. |
| 8 | `GET` | `/api/v1/admissions/applicants/me` | Retrieve authenticated applicant profile. | `RL-01` | Res: `applicant_id`, profile fields, `abc_apaar_id` (masked). | Own-record scope only; `401`, `403`. |
| 9 | `POST` | `/api/v1/admissions/applications` | Create a draft application for an open cycle. | `RL-01` | Req: `cycle_id`, `applicant_case_type`, `pathway_type`, `external_allotment_ref`. Res: `application_id`, `status: DRAFT`. | Cycle must be `OPEN`; `409`, `422`. |
| 10 | `GET` | `/api/v1/admissions/applications/{application_id}` | Fetch full application details, choices, and current status. | `RL-01 (S)`, `RL-02..06 (S)`, `RL-09` | Res: application object, `choices[]`, `qualifications[]`, `documents[]`, `status`. | ABAC faculty/dept or owner scope; `403`, `404`. |
| 11 | `PUT` | `/api/v1/admissions/applications/{application_id}` | Update draft or unlocked correction fields/choices. | `RL-01 (S)` | Req: `qualifications[]`, `programme_choices[]`. Res: updated draft. | Allowed only in `DRAFT` or scoped `CORRECTION_REQUESTED`; branch-lock enforced for ACPC/ACPDC; `409`, `422`. |
| 12 | `POST` | `/api/v1/admissions/applications/{application_id}/submit` | Finalize and lock application; run eligibility pre-check. | `RL-01 (S)` | Header: `Idempotency-Key`. Res: `application_number`, `status: SUBMITTED`, `snapshot_sha256`. | All mandatory fields/docs present; cycle open; `409`, `422`. |
| 13 | `POST` | `/api/v1/admissions/applications/{application_id}/withdraw` | Withdraw application and trigger refund evaluation if paid. | `RL-01 (S)` | Req: `withdrawal_reason`. Res: `status: WITHDRAWN`, `refund_trigger_ref`. | Cannot withdraw after cycle archival; `409`. |
| 14 | `POST` | `/api/v1/admissions/applications/{application_id}/documents` | Upload a supporting document with integrity validation. | `RL-01 (S)` | Req: multipart file + `document_type`. Res: `document_id`, `sha256_hash`, `malware_scan_status`. | Magic-byte & MIME allowlist; max size limit; `413`, `415`, `422`. |
| 15 | `GET` | `/api/v1/admissions/documents/{document_id}/download` | Generate short-lived signed URL for authorized document viewing. | `RL-01 (S)`, `RL-02..06 (S)`, `RL-09` | Res: `signed_url`, `expires_in_seconds`. | Clean malware scan required; audit logged; `403`, `404`. |
| 16 | `POST` | `/api/v1/admissions/documents/{document_id}/verify` | Record document verification verdict & non-retention attestation. | `RL-06 (S)` | Req: `verdict`, `physical_original_sighted`, `originals_returned_flag`, `remarks`. Res: `verification_id`. | `originals_returned_flag = true` if sighted; SoD enforced; `403`, `422`. |
| 17 | `POST` | `/api/v1/admissions/applications/{application_id}/correction-request` | Issue a scoped correction request with deadline. | `RL-02 (S)`, `RL-03 (S)`, `RL-06 (S)` | Req: `flagged_fields[]`, `flagged_document_types[]`, `correction_deadline`, `remarks`. Res: `status: CORRECTION_REQUESTED`. | Deadline must be future; `403`, `409`, `422`. |
| 18 | `POST` | `/api/v1/admissions/applications/{application_id}/eligibility-review` | Record formal eligibility verdict for a programme choice. | `RL-02 (S)`, `RL-03 (S)`, `RL-04 (S)` | Req: `choice_id`, `verdict`, `reason_code`, `reviewer_notes`. Res: `review_id`, `verdict`. | `reason_code` mandatory on non-eligible; SoD enforced; `403`, `422`. |
| 19 | `POST` | `/api/v1/admissions/merit-lists/generate` | Generate draft merit list or ingest verified external roster. | `RL-02 (S)`, `RL-05` | Req: `cycle_id`, `programme_id`, `round_number`, `source_type`. Res: `merit_list_id`, `entry_count`, `status: DRAFT`. | Verified eligibility pool required; `403`, `409`, `422`. |
| 20 | `POST` | `/api/v1/admissions/merit-lists/{merit_list_id}/publish` | Approve and publish merit list with SHA-256 digest. | `RL-04 (S)`, `RL-05` | Req: `approval_remarks`. Res: `status: PUBLISHED`, `list_sha256`, `published_at`. | Four-eyes SoD (`approver != generator`); `403`, `409`. |
| 21 | `GET` | `/api/v1/admissions/merit-lists/{merit_list_id}` | View published merit list (PII-masked for public/applicants). | Public (Published), Staff, `RL-09` | Res: `merit_list_id`, `list_sha256`, `entries[]` (application_number, rank, category, status). | Unapproved lists hidden from public; `403`, `404`. |
| 22 | `POST` | `/api/v1/admissions/seat-allocations` | Allocate seats against sanctioned intake and issue offers. | `RL-02 (S)`, `RL-04 (S)`, `RL-05` | Req: `merit_list_id`, `offer_expiry_hours`. Res: `allocated_count`, `waitlisted_count`. | Transactional intake cap check; `403`, `409`. |
| 23 | `POST` | `/api/v1/admissions/offers/{offer_id}/respond` | Accept or decline an active admission offer. | `RL-01 (S)` | Header: `Idempotency-Key`. Req: `decision` (`ACCEPTED`/`DECLINED`). Res: `offer_status`, `mod05_fee_demand_id`. | Offer must be `PENDING` and unexpired; `409`, `422`. |
| 24 | `POST` | `/api/v1/admissions/payments/webhook` | Receive authenticated payment status callback from `MOD-05`. | `MOD-05` Service Principal | Header: `X-Signature-HMAC`, `Idempotency-Key`. Req: `mod05_fee_demand_id`, `payment_status`, `reconciled_at`. Res: `ack: true`. | HMAC signature & replay-window validation; `401`, `409`. |
| 25 | `POST` | `/api/v1/admissions/offers/{offer_id}/confirm` | Approve final admission confirmation and trigger `MOD-01` handover. | `RL-04 (S)`, `RL-05` | Header: `Idempotency-Key`. Req: `approval_remarks`. Res: `confirmation_code`, `mod01_handover_status`. | Strict 3-gate check (Merit + Docs + Fee); `403`, `409`, `422`. |
| 26 | `GET` | `/api/v1/admissions/dashboard/queues` | Fetch role-scoped pending work queues and SLA counts. | `RL-02..07`, `RL-09` | Query: `cycle_id`, `faculty_id`. Res: queue counts & paginated items. | Role/ABAC scoped; `403`. |
| 27 | `GET` | `/api/v1/admissions/audit-logs` | Query immutable admission audit logs with filters. | `RL-04 (S)`, `RL-05`, `RL-08 (Tech)`, `RL-09` | Query: `application_id`, `actor_user_id`, `from_ts`, `to_ts`. Res: `logs[]`, `chain_integrity_valid`. | Read-only; scoped by role; `403`. |
| 28 | `GET` | `/api/v1/admissions/reports/funnel` | Retrieve anonymized admission funnel & seat occupancy summary. | `RL-04 (S)`, `RL-05`, `RL-07`, `RL-09` | Query: `cycle_id`, `programme_id`, `pathway_type`. Res: aggregated counts (no PII). | Aggregated output only; `403`. |

---

## 13. Integration Architecture

All inter-module integrations follow asynchronous event-driven contracts paired with idempotent REST queries, ensuring strict single-source-of-truth boundaries. No live MSU APIs are assumed.

| Target Module | Integration Direction | Data Exchanged | Ownership Boundary & Design Guarantee | Failure / Retry Strategy |
| :--- | :--- | :--- | :--- | :--- |
| **`MOD-01` Student Digital Identity** | `MOD-02` → `MOD-01` (Handover Event + Sync) | Verified applicant identity payload, `confirmation_code`, `programme_id`, `cycle_id`, `abc_apaar_id` (if provided). Returns `student_identity_ref` & `prn_status`. | **`MOD-01` owns master student identity and PRN generation.** `MOD-02` never generates PRNs and never duplicates master student profile records; it retains only `student_identity_ref`. Handover fires strictly after 3-gate confirmation (`BR-ADMIT-003`). | Outbox pattern with `Idempotency-Key`; dead-letter queue alerts `RL-05`/`RL-08` if handover fails without duplicating confirmations. |
| **`MOD-05` Fee & Financial Management** | Bidirectional (`MOD-02` ↔ `MOD-05`) | Outbound: Fee demand request (`application_id`, `programme_id`, `category`, `fee_type`) & withdrawal refund triggers. Inbound: Signed payment reconciliation webhooks (`CONFIRMED`/`FAILED`/`REFUNDED`). | **`MOD-05` owns fee structures, payment gateway tokens, receipts, and refund slabs.** `MOD-02` stores zero payment card/bank credentials and relies solely on reconciled `mod05_fee_demand_id` status. | Synchronous demand creation with retry; asynchronous signed webhook + periodic reconciliation poll for missed callbacks. |
| **`MOD-08` Department & Academic Structure** | `MOD-08` → `MOD-02` (Read/Sync) | Canonical Faculty IDs, Department IDs, Programme codes, NEP-2020 levels, branch codes, and sanctioned intake counts. | **`MOD-08` owns academic hierarchy and sanctioned intake.** `MOD-02` maintains a read-only cached projection (`programmes`) updated via versioned sync events. | Graceful fallback to last verified snapshot; blocks new cycle publication if programme catalog is stale/unverified. |
| **`MOD-13` Notifications & Communication** | `MOD-02` → `MOD-13` (Event Dispatch) | Recipient reference, `template_code`, language (`en`/`gu`), non-secret template variables, channel preference. Returns `mod13_message_ref` and delivery receipts. | **`MOD-13` owns SMS/Email gateway credentials and delivery retries.** `MOD-02` logs dispatch status in `admission_notifications` without storing raw secrets/OTPs. | Async queue with exponential backoff; delivery failures surfaced on applicant portal dashboard as fallback. |
| **`MOD-18` University Analytics** | `MOD-02` → `MOD-18` (Anonymized Stream) | Aggregated/pseudonymized funnel counts (applications by pathway, verification SLA durations, seat occupancy, withdrawal rates). | **`MOD-18` receives zero direct applicant PII** (no names, emails, phones, or raw documents), preserving strict data minimization. | Scheduled/batched event export; non-blocking to transactional admission workflows. |
| **`MOD-19` Cybersecurity & Digital Trust** | Cross-Cutting (`MOD-19` ↔ `MOD-02`) | OIDC/JWT token validation, MFA enforcement for staff roles, RBAC/ABAC policy decisions, document malware scanning, KMS encryption keys, SIEM log forwarding. | **`MOD-19` owns identity authentication, key lifecycle, and security monitoring.** `MOD-02` enforces policy claims on every endpoint and ships hash-chained audit logs to `MOD-19`. | Fail-closed on authentication/authorization outage; fail-closed on malware-scan unavailability for document downloads. |

### 13.1 Conceptual External Adapter Boundaries (Future / Unverified)

If ever evaluated for institutional adoption, `MOD-02` defines clean **Adapter Interfaces** (never assuming live APIs exist today) for:
- **GCAS / ACPC / ACPDC Roster Adapter:** Supports signed CSV/JSON batch import with schema validation and cryptographic hash logging when live APIs are unavailable.
- **DigiLocker / ABC / APAAR Verification Adapter:** Conceptual opt-in verification hook for academic credentials and APAAR ID validation (`SRC-ADMIT-011`).
- **OIA / FRRO Compliance Tracker:** Internal milestone tracker for OIA Nodal Officers (`SRC-ADMIT-005`) without assuming direct government FRRO API integration.

---

## 14. Security and Privacy

`MOD-02` processes high-sensitivity personal, academic, identity, and financial-reference data. Security is engineered defensively from the ground up, aligned with [Security Architecture](../05_SECURITY/SECURITY_ARCHITECTURE.md) and [Threat Model](../05_SECURITY/THREAT_MODEL.md).

### 14.1 Core Defensive Controls

1. **Privacy by Design (DPDP Act 2023 Alignment Considerations):** Explicit purpose-bound consent capture (`consent_recorded_at`), strict data minimization (collecting only fields required by the applicant's pathway/case), role-scoped PII masking (e.g., masking phone/email/APAAR ID in merit lists and analytics), and defined retention/archival schedules.
2. **Authentication & Session Hygiene:** Passwordless OTP or strong password hashing (`Argon2id`) for applicants; mandatory MFA for all staff roles (`RL-02` through `RL-09`); short-lived JWTs with refresh-token rotation and strict session revocation.
3. **File Upload Hardening:** Strict allowlist (`PDF`, `JPEG`, `PNG`), magic-byte verification (never trusting file extensions or client `Content-Type`), size caps, isolated object storage outside web roots, mandatory asynchronous malware scanning before any reviewer access, and short-lived pre-signed download URLs.
4. **Integrity & Non-Repudiation:** Cryptographic `SHA-256` hashing of submitted application snapshots, uploaded documents, published merit lists, and append-only hash-chained `admission_audit_logs`.
5. **Transport & Storage Encryption:** TLS 1.3 mandatory for all external and inter-module traffic; AES-256 encryption at rest for database volumes and object storage, with envelope encryption for `Restricted PII` columns.
6. **Abuse & Automation Defense:** Per-IP and per-account rate limiting on registration, OTP verification, and submission endpoints; challenge-response bot mitigation; strict `Idempotency-Key` enforcement on offers, payments, and handovers.

### 14.2 STRIDE Threat Model (Defensive Analysis)

| STRIDE Category | Concrete Threat Scenario in `MOD-02` | Affected Assets | Defensive Mitigation Controls |
| :--- | :--- | :--- | :--- |
| **Spoofing** | Unauthorized actor impersonates an applicant using stolen OTP or impersonates `MOD-05` to send fake payment confirmation webhooks. | Applicant Accounts, `admission_payments` | Short-lived single-use OTPs with rate limits & lockout; mutual TLS + HMAC-SHA256 signature & timestamp replay-window verification on all `MOD-05` webhooks. |
| **Tampering** | Insider or compromised account alters submitted marks, merit list rankings, or branch allotment after submission. | `applications`, `merit_list_entries`, `application_programme_choices` | Field locking after submission; `snapshot_sha256` and `list_sha256` digests; four-eyes approval (`RL-04`/`RL-05`); branch-lock validation against signed ACPC/ACPDC rosters; hash-chained immutable audit logs. |
| **Repudiation** | Reviewer or administrator denies approving an ineligible candidate or rejecting a valid document. | `document_verifications`, `eligibility_reviews`, `admission_confirmations` | Append-only `admission_audit_logs` capturing `actor_user_id`, `actor_role`, UTC timestamp, `before_hash`/`after_hash`, and mandatory reason codes; DB `UPDATE`/`DELETE` revoked. |
| **Information Disclosure** | Unauthorized user accesses another applicant's marksheets/identity proofs (IDOR), or public merit lists expose sensitive PII. | `submitted_documents`, `applicants`, `merit_list_entries` | Strict ownership/ABAC authorization checks on every object ID; non-sequential UUIDs; short-lived signed download URLs; automatic PII masking on public merit lists and `MOD-18` exports. |
| **Denial of Service** | Peak admission-deadline traffic spike or automated bot flood exhausts registration, upload, or submission capacity. | Registration, Document Upload, Submission APIs | Edge rate limiting, bot challenges, file-size caps, asynchronous malware-scan/notification queues, read-replica scaling for public catalog/merit views, and graceful degradation. |
| **Elevation of Privilege** | A `Document Verification Officer` (`RL-06`) or `System Administrator` (`RL-08`) attempts to self-assign approval rights or finalize admissions. | RBAC Engine, `admission_confirmations` | Enforced RBAC + ABAC + SoD policy engine in `MOD-19`; mutual-exclusion role constraints; zero operational mutation permissions for `RL-08` and `RL-09`; SIEM alerts on privilege-change events. |

---

## 15. Non-Functional Requirements (Proposed Prototype Targets)

> **Disclaimer:** The metrics below are **proposed engineering design targets** for the MSU DI prototype. They are not official SLA commitments or measured metrics of existing MSUB portals.

| NFR ID | Category | Proposed Target | Verification Approach |
| :--- | :--- | :--- | :--- |
| `NFR-ADMIT-001` | Performance (Read APIs) | `p95 <= 300 ms` for public catalog, merit list, and application status queries under nominal load. | Synthetic load benchmark against prototype API. |
| `NFR-ADMIT-002` | Performance (Write APIs) | `p95 <= 700 ms` for application draft save, submission lock, and verification verdict writes (excluding async malware scan). | Synthetic transaction timing test. |
| `NFR-ADMIT-003` | Peak-Load Scalability | Horizontally scalable stateless API tier designed to sustain `10x` baseline burst during admission deadline and merit publication windows without seat double-allocation. | Concurrency stress test on seat-allocation locking. |
| `NFR-ADMIT-004` | Availability | `>= 99.5%` target uptime during active admission cycles (`>= 99.9%` during final fee-payment windows) in cloud/institutional deployment. | Synthetic health-check and failover drills. |
| `NFR-ADMIT-005` | Reliability & Idempotency | `100%` idempotent handling of duplicate submission, payment webhook, and `MOD-01` handover retries; zero partial state commits. | Automated duplicate-request and crash-recovery tests. |
| `NFR-ADMIT-006` | Accessibility & Localization | WCAG 2.1 Level AA and GIGW alignment for public portals; full UTF-8 support for bilingual English and Gujarati (`ગુજરાતી`) content. | Automated accessibility linter + UTF-8 round-trip tests. |
| `NFR-ADMIT-007` | Auditability & Traceability | `100%` of state transitions, overrides, and configuration changes recorded in hash-chained `admission_audit_logs` within the same DB transaction. | Audit chain verification test (`TS-ADMIT-010`). |
| `NFR-ADMIT-008` | Maintainability & Portability | Core prototype services, schema migrations, and automated test suites runnable in standard Python 3 + SQLite/PostgreSQL environments, including Android Termux + Git workflows. | Local Termux execution verification (`project_validator.py` & `unittest`). |
| `NFR-ADMIT-009` | Data Retention & Backup | Configurable retention policy per cycle; daily encrypted backups with `RPO <= 15 minutes` and `RTO <= 2 hours` for production deployment targets. | Backup restore drill in staging environment. |

---

## 16. Reporting and Analytics (Synthetic Specification)

All reporting schemas below operate strictly on **synthetic data** during prototype development and enforce PII anonymization for cross-module analytics (`MOD-18`).

| Report ID | Report Name | Audience | Key Metrics / Dimensions | PII Policy |
| :--- | :--- | :--- | :--- | :--- |
| `RPT-ADMIT-001` | **Admission Funnel Summary** | `RL-04`, `RL-05`, `RL-09` | Counts by stage (`REGISTERED` → `SUBMITTED` → `DOCS_VERIFIED` → `ELIGIBLE` → `OFFERED` → `CONFIRMED` → `MOD01_SYNCED`), filterable by cycle, faculty, programme, and pathway. | Aggregated only (Zero PII). |
| `RPT-ADMIT-002` | **Pathway & Category Distribution** | `RL-05`, `RL-09` | Breakdown across GCAS, ACPC, ACPDC, Lateral, Ph.D., and OIA International pathways and applicant case types (`FRESH`, `GAP`, `READMISSION`, etc.). | Aggregated only (Zero PII). |
| `RPT-ADMIT-003` | **Document Verification SLA & Defect Report** | `RL-02`, `RL-05`, `RL-06` | Median/p95 verification turnaround time, top rejection/correction reasons, and non-retention attestation compliance rate (`100%` target). | Aggregated / Scoped Queue IDs. |
| `RPT-ADMIT-004` | **Seat Occupancy & Waitlist Velocity** | `RL-04`, `RL-05` | Sanctioned intake vs. `RESERVED`, `CONFIRMED`, `VACANT`, `SUPER_NUMERARY`, and waitlist promotion counts per round. | Aggregated only (Zero PII). |
| `RPT-ADMIT-005` | **Fee & Refund Reconciliation Ledger** | `RL-07`, `RL-09` | Confirmed admission fee demands, failed/expired payment counts, withdrawal refund triggers, and reconciliation mismatches with `MOD-05`. | Financial Reference IDs only (`RL-07`/`RL-09`). |
| `RPT-ADMIT-006` | **Governance, Override & Audit Integrity Report** | `RL-05`, `RL-09` | Supervisory eligibility overrides with justification reasons, SoD violation block counts, and `admission_audit_logs` hash-chain verification status. | Scoped Audit IDs (`RL-09`). |

---

## 17. Testing Requirements (12 Synthetic Test Scenarios)

All test scenarios use strictly **synthetic applicant personas, synthetic programme codes, and synthetic rule configurations** (zero real student or institutional records).

| Test ID | Scenario Name | Preconditions (Synthetic) | Execution Steps | Expected Verified Outcome |
| :--- | :--- | :--- | :--- | :--- |
| `TS-ADMIT-001` | **End-to-End Happy Path & MOD-01 Handover** | Open cycle `CYC-2027-UG`, synthetic programme `PROG-SYN-01`, intake `10`, valid rule config. | Register applicant → submit complete app → verify docs (`originals_returned_flag=TRUE`) → mark `ELIGIBLE` → publish merit (4-eyes) → allocate seat → accept offer → receive signed `MOD-05` payment `CONFIRMED` → approve confirmation. | `confirmation_code` generated; `three_gate_verified_flag=TRUE`; idempotent handover emitted to `MOD-01`; `admission_audit_logs` chain valid. |
| `TS-ADMIT-002` | **ALT-1: Incomplete Application Block & Expiry** | Open cycle; draft application missing mandatory qualification and document. | Attempt `POST /submit`; then leave draft uncompleted past `close_at`. | Submission rejected with `422` listing missing items; status remains `DRAFT` and transitions to `EXPIRED_INCOMPLETE` after cycle close. |
| `TS-ADMIT-003` | **ALT-2: Ineligible Applicant Determination** | Submitted application with synthetic score below configured rule threshold. | Automated pre-check flags gap; `RL-03` records `INELIGIBLE` with `reason_code`. | Application transitions to `INELIGIBLE`; excluded from merit generation; bilingual notice dispatched via `MOD-13`. |
| `TS-ADMIT-004` | **ALT-3: Correction Request & Scoped Re-upload** | Submitted application with blurry synthetic marksheet. | `RL-06` marks `REUPLOAD_REQUIRED` and triggers correction request with 48h timer; applicant attempts editing locked name field (blocked) and uploads replacement PDF (allowed). | Locked fields return `403`/`409`; replacement document creates `version_no=2` with new `sha256_hash`; re-enters verification queue. |
| `TS-ADMIT-005` | **ALT-4: Failed Payment & Safe Retry** | Accepted offer within validity window; `MOD-05` returns `FAILED` webhook. | Receive `FAILED` webhook → applicant retries payment with new `Idempotency-Key` → receive `CONFIRMED` webhook. | Seat remains reserved during active offer window; no duplicate confirmation created; confirmation unlocks only after `CONFIRMED` status. |
| `TS-ADMIT-006` | **ALT-5: Offer Expiry & Waitlist Promotion** | Programme intake `1`; Candidate A holds `PENDING` offer, Candidate B is Waitlist Rank 1. | Advance test clock past Candidate A's `expires_at`. | Candidate A's offer transitions to `EXPIRED`; seat released; Candidate B promoted from waitlist to seat reservation/offer workflow. |
| `TS-ADMIT-007` | **ALT-6: Rejection & Post-Confirmation Withdrawal Refund** | Confirmed synthetic candidate submits withdrawal request. | Execute `POST /withdraw` on confirmed application. | Application transitions to `WITHDRAWN`; seat released; immutable refund trigger sent to `MOD-05` with UTC timestamp; audit logged. |
| `TS-ADMIT-008` | **ACPC Branch-Lock Enforcement (`BR-ADMIT-002`)** | Synthetic ACPC-allotted candidate allotted to `BE-COMP-SYN`. | Candidate attempts to select `BE-ELEC-SYN` during application update. | System rejects with `422 BRANCH_LOCK_VIOLATION`; permits registration only in exact allotted branch `BE-COMP-SYN`. |
| `TS-ADMIT-009` | **Three-Gate PRN Precondition Block (`BR-ADMIT-003`)** | Candidate has verified eligibility and `CONFIRMED` fee, but 1 mandatory document is still `PENDING`. | `RL-04` attempts `POST /offers/{offer_id}/confirm`. | Confirmation blocked with `409 PRECONDITION_UNMET`; zero handover event emitted to `MOD-01`. |
| `TS-ADMIT-010` | **RBAC, SoD & Audit Chain Integrity** | User holds `RL-06` (Doc Verifier); another holds `RL-08` (Sys Admin). | `RL-06` attempts merit publish (`403`); `RL-08` attempts eligibility update (`403`) and DB log tamper check. | All unauthorized/SoD actions blocked (`403`); `admission_audit_logs` hash chain verifies `100%` intact. |
| `TS-ADMIT-011` | **Malicious File Upload & IDOR Defense** | Synthetic `.exe` renamed to `.pdf`; Applicant B requests Applicant A's document download URL. | Upload spoofed file; request `/documents/{doc_A}/download` as Applicant B. | Spoofed upload rejected at magic-byte check (`415`/`422`); cross-applicant download blocked (`403`) and logged. |
| `TS-ADMIT-012` | **Concurrent Seat Allocation & Webhook Idempotency** | Programme intake `1`; 10 concurrent allocation requests and duplicate `MOD-05` `CONFIRMED` webhooks with same `Idempotency-Key`. | Fire parallel allocation requests and replay identical webhook payload 3 times. | Exactly 1 seat allocated (9 conflict/waitlisted); webhook processed once with idempotent `200 OK` ack and zero duplicate ledger rows. |

---

## 18. Acceptance Criteria

Aligned with [Acceptance Criteria](../06_QUALITY/ACCEPTANCE_CRITERIA.md), `MOD-02` specification and future prototype implementation must satisfy:

| Criterion ID | Acceptance Gate |
| :--- | :--- |
| `AC-ADMIT-001` | All 11 functional areas (A–K) and 55 requirements (`FR-ADMIT-001`..`FR-ADMIT-055`) are traceable to roles, database entities, APIs, and test scenarios. |
| `AC-ADMIT-002` | Zero hardcoded institutional eligibility cutoffs, merit formulas, reservation percentages, or fee values exist in schema or specification logic; all policy parameters are externalized in versioned configuration tables. |
| `AC-ADMIT-003` | All 6 verified MSUB admission pathways (GCAS Regular, ACPC Professional, ACPDC Diploma, Lateral Entry, Ph.D./PET, and OIA International/ICCR) are structurally supported without assuming identical procedures. |
| `AC-ADMIT-004` | The Three-Gate PRN Precondition (`BR-ADMIT-003`) and ACPC/ACPDC Branch-Lock Rule (`BR-ADMIT-002`) are strictly enforced in workflow, schema, API, and test scenarios. |
| `AC-ADMIT-005` | All 9 user roles and mandatory Separation of Duties (SoD) controls are explicitly defined with zero privilege overlap between `System Administrator`/`Auditor` and operational admission approvals. |
| `AC-ADMIT-006` | All 19 normalized database entities specify primary keys, foreign keys, data classifications, relationships, and integrity constraints with zero duplication of `MOD-01` master student identity or `MOD-05` financial ledgers. |
| `AC-ADMIT-007` | All 6 alternative workflow paths (Incomplete, Ineligible, Correction Request, Failed Payment, Waiting List, Rejected) are completely modeled in Mermaid diagrams and covered by synthetic test scenarios (`TS-ADMIT-001`..`TS-ADMIT-012`). |
| `AC-ADMIT-008` | UGC original-certificate non-retention attestation (`originals_returned_flag`) and refund-trigger integration with `MOD-05` are explicitly modeled. |
| `AC-ADMIT-009` | Defensive Security & Privacy controls and a complete 6-category STRIDE threat model are documented with zero offensive or exploit instructions. |
| `AC-ADMIT-010` | Every institutional fact is backed by a verified `E1`/`E3` source in Section 22, and every inaccessible portal or unknown institutional policy is transparently logged in Section 19. |
| `AC-ADMIT-011` | Repository validation (`python3 -B tools/project_validator.py --strict-clean`) and unit tests pass with `0` errors and `0` warnings without modifying the validator or existing repository files. |

---

## 19. Research Gaps & Open Questions

### 19.1 Statement Classification Summary

To prevent ambiguity between verified institutional facts and prototype engineering design, all content in this specification adheres to four strict categories:

- **Verified Fact (`E1`/`E3`):** Multi-pathway MSUB admission structure (GCAS `77 Programs` / `17 Colleges`, ACPC, ACPDC, MSU Digital lateral entry, Ph.D. Portal/PET, OIA/ICCR with 14-day FRRO rule), ACPC/ACPDC branch-locked MSUIS registration, three-gate PRN allotment rule, UGC fee-refund and non-retention notification (`01/06/2026`), NEP-2020/ABC/APAAR national framework, and applicant case categories (`FRESH`, `GAP`, `READMISSION`, etc.).
- **Proposed Requirement:** The 55 `FR-ADMIT-*` requirements, 9-role RBAC/SoD matrix, 19-entity schema, 28 conceptual REST APIs, and 9 `NFR-ADMIT-*` design targets.
- **Technical Recommendation:** Modular rule-engine externalization, outbox-based `MOD-01`/`MOD-05` integration, hash-chained audit logs, and Termux-compatible Python/SQLite prototype staging.
- **Open Research Question (`E4`):** Institutional policies, internal portal schemas, and data-exchange mechanics listed below that cannot be verified from public web sources.

### 19.2 Open Research Questions Register

| ORQ ID | Category | Open Research Question | Impact on `MOD-02` | Current Status |
| :--- | :--- | :--- | :--- | :--- |
| `ORQ-ADMIT-001` | Portal Mechanics | What exact fields, validation rules, and document upload limits exist inside the login-gated `MSUIS Vidhyarthi` portal (`admission.msubaroda.ac.in/vidhyarthi/`)? | Informs `application_forms` schema alignment. | `E4` — Login-gated; unverified. |
| `ORQ-ADMIT-002` | Portal Mechanics | What exact workflow stages and supervisor-allotment steps exist inside the login-gated `MSUB Ph.D. Portal` (`phd.msubaroda.ac.in`)? | Informs Ph.D./PET research admission workflow depth. | `E4` — Inaccessible; unverified. |
| `ORQ-ADMIT-003` | Integration | How does MSUB currently transfer or reconcile allotted candidate rosters from GCAS, ACPC, and ACPDC into MSUIS (manual CSV/Excel import vs. API)? | Informs External Roster Adapter format. | `E4` — Internal process; unverified. |
| `ORQ-ADMIT-004` | Academic Policy | What are the official programme-wise eligibility criteria, minimum percentage thresholds, and subject prerequisites across all 14 MSUB faculties? | Must be supplied as official config in `programme_eligibility_rules`. | `E4` — Not centrally standardized in public JSON; unverified. |
| `ORQ-ADMIT-005` | Academic Policy | What exact merit calculation formulas and tie-breaking rules apply to MSUB-conducted entrance tests (e.g., B.Com/BBA/PG/PET) vs. qualifying-exam merit? | Must be supplied as official config in `merit_lists`. | `E4` — Unverified; not fabricated. |
| `ORQ-ADMIT-006` | Statutory Policy | What exact statutory reservation category matrices, horizontal quotas, and supernumerary seat rules apply per MSUB faculty/programme? | Must be supplied via authorized config in `seat_allocations`. | `E4` — Statutory policy; never guessed. |
| `ORQ-ADMIT-007` | Lateral Entry | Are second-year lateral admissions still permanently hosted on `msub.digitaluniversity.ac` (MKCL) or migrating to MSUIS/Samarth? | Determines long-term lateral pathway routing. | `E4` — Transition status unverified. |
| `ORQ-ADMIT-008` | Samarth Adoption | Which exact modules of the `Samarth eGov Suite` (linked on MSUB `Useful_Links`) are actively deployed at MSUB for admissions vs. other functions? | Clarifies future interoperability boundary. | `E4` — Deployment scope unverified. |
| `ORQ-ADMIT-009` | Identity | What is the exact format, uniqueness scope, and generation workflow of MSUB's Permanent Registration Number (PRN) inside MSUIS/MEP? | Owned by `MOD-01`; affects handover contract validation. | `E4` — Internal format unverified. |
| `ORQ-ADMIT-010` | Finance | Which payment gateways, fee-head codes, and automated reconciliation intervals are used for MSUB admission fee collection and UGC refunds? | Owned by `MOD-05`; affects webhook/reconciliation adapter. | `E4` — Internal financial integration unverified. |
| `ORQ-ADMIT-011` | International | What exact document equivalence criteria (AIU/board recognition) and OIA Nodal Officer approval SLAs govern international and ICCR admissions? | Informs OIA checklist and workflow timers. | `E4` — Partial (`E1` confirms OIA + FRRO 14-day rule; internal SLAs unverified). |
| `ORQ-ADMIT-012` | Governance | What formal grievance/appeal escalation hierarchy and turnaround SLAs apply to provisional merit list disputes? | Informs `FR-ADMIT-036` timers and escalation paths. | `E4` — Internal SOP unverified. |
| `ORQ-ADMIT-013` | Retention | What statutory record-retention durations apply to rejected, withdrawn, and confirmed admission dossiers under Gujarat Public Universities Act 2023 and UGC norms? | Informs archival and deletion schedules (`NFR-ADMIT-009`). | `E4` — Legal/institutional policy unverified. |

---

## 20. Risks and Dependencies

### 20.1 Key Risks & Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| `RSK-ADMIT-001` | **Policy Drift Across Pathways:** State portals (GCAS/ACPC/ACPDC) or university bodies revise admission rules/schedules mid-cycle. | High | High | Externalize all eligibility, checklist, and deadline rules in versioned `programme_eligibility_rules` and `application_forms` tables; zero hardcoded policy logic. |
| `RSK-ADMIT-002` | **Seat Over-Allocation Under Concurrency:** Simultaneous offer acceptances or multi-round allocations exceed sanctioned intake. | Medium | Critical | Enforce database-level transactional locking (`SELECT ... FOR UPDATE`) and intake invariant checks inside `seat_allocations`. |
| `RSK-ADMIT-003` | **Identity Fragmentation with `MOD-01`:** Duplicate student records created if handover retries fire multiple times. | Medium | High | Use deterministic `Idempotency-Key` tied to `confirmation_id` and transactional outbox pattern; `MOD-01` remains sole PRN issuer. |
| `RSK-ADMIT-004` | **Payment / Confirmation Desynchronization:** Applicant pays fee in `MOD-05` but webhook fails, causing wrongful offer expiry. | Medium | High | Pair signed webhooks with scheduled reconciliation polling against `MOD-05` before executing automated offer expiry sweeps. |
| `RSK-ADMIT-005` | **PII Exposure or Malicious Uploads:** Uploaded documents contain malware or are leaked via broken access controls. | Medium | Critical | Enforce magic-byte validation, isolated object storage, mandatory malware scanning before viewing, short-lived signed URLs, and strict ABAC checks. |
| `RSK-ADMIT-006` | **Unverified Institutional Assumptions:** Prototype mistaken for an official MSUB system or built on guessed institutional rules. | Low | High | Maintain explicit independence disclaimers, `E1`–`E4` evidence tagging, and synthetic-only test datasets throughout development. |

### 20.2 Module Dependencies

- **Upstream Dependencies:** `MOD-08` (Academic hierarchy, programmes, sanctioned intake), `MOD-19` (IAM/OIDC, RBAC/ABAC, KMS, malware scanning, SIEM).
- **Bidirectional Dependencies:** `MOD-05` (Fee demand generation, payment confirmation callbacks, withdrawal refund triggers).
- **Downstream Consumers:** `MOD-01` (Confirmed student handover for PRN allocation), `MOD-13` (Bilingual notification dispatch), `MOD-18` (Anonymized admission funnel analytics).

---

## 21. Implementation Recommendations

To keep prototype development disciplined, testable, and fully compatible with **Divyesh Bambhaniya's Android Tablet + Termux + Python 3 + Git** development environment, `MOD-02` should be implemented in four incremental phases:

1. **Phase 0 — Portable Schema & Rule Engine Core (Termux-Native):**
   - Implement the 19 normalized entities using SQLite 3 (with PostgreSQL-compatible DDL migrations) and Python 3 dataclasses/Pydantic models.
   - Build a deterministic, pure-Python state-machine validator covering all 6 alternative paths, ACPC branch-lock checks, and Three-Gate PRN preconditions.
2. **Phase 1 — Intake, Document Integrity & RBAC/SoD Layer:**
   - Implement conceptual REST endpoints using FastAPI (or Flask) with strict RBAC/ABAC middleware, SoD guards, `SHA-256` document hashing, and append-only hash-chained `admission_audit_logs`.
   - Write automated `unittest`/`pytest` suites covering all 12 synthetic test scenarios (`TS-ADMIT-001`..`TS-ADMIT-012`).
3. **Phase 2 — Merit, Seat Allocation & Mock Integration Contracts:**
   - Implement transactional seat allocation, waitlist promotion, offer expiry sweepers, and mock contract stubs for `MOD-01`, `MOD-05`, `MOD-08`, `MOD-13`, `MOD-18`, and `MOD-19`.
4. **Phase 3 — External Roster Adapter & Bilingual Readiness:**
   - Add signed CSV/JSON roster import adapters (modeling GCAS/ACPC/ACPDC batch reconciliation) and UTF-8 English/Gujarati notification template catalogs.

---

## 22. Source Register (`E1`–`E4`)

All sources below were inspected or recorded on **`2027-01-01`**.

| Source ID | Source Title | Official URL | Publishing Organization | Access Date | Evidence | What the Source Confirms | What Remains Unverified |
| :--- | :--- | :--- | :--- | :---: | :---: | :--- | :--- |
| `SRC-ADMIT-001` | MSUB Official Main Website | `https://www.msubaroda.ac.in/` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | 14 Faculties, 9+ Institutes, 3 Constituent Colleges, 2 Schools; `Students Corner -> Admission` splits into MSUB Portal, Professional Courses, PhD Programmes, plus Foreign Students (ICCR/OIA); office hours Mon–Sat 10:30 AM–6:10 PM (closed 2nd/4th Sat, Sun). | Internal portal architectures and programme-wise cutoffs. |
| `SRC-ADMIT-002` | Admission through MSUB Portal | `https://msubaroda.ac.in/Admission_MSUB` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Directs regular admission applicants to the `MSUIS Website` (`MSU Integrated System`) and lists `ADMISSION HELPLIINE`. | Internal MSUIS form fields, session timeouts, and backend APIs. |
| `SRC-ADMIT-003` | Admission for Professional Courses | `https://msubaroda.ac.in/Professional_Courses` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Confirms `B.E.`, `B.Arch.`, `B.Pharm.`, `M.E.`, `MURP`, `M.Pharm.`, `MCA`, `MBA` via **ACPC** and Diploma via **ACPDC** (+ AICTE, PMSSS, Govt. nominee); mandatory branch-locked MSUIS registration; **PRN allotted only after** (a) ACPC/ACPDC list verification, (b) certificate verification, and (c) MSUB fee payment; 2nd-year lateral entry registers on MSU Digital Website. | Exact internal verification SLAs and ACPC-to-MSUIS data transfer mechanism. |
| `SRC-ADMIT-004` | Admission to PhD Programmes | `https://msubaroda.ac.in/Admission_PhD` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Directs doctoral applicants to the dedicated **PhD Framework Website / PhD Portal** (`https://phd.msubaroda.ac.in/`). | Internal PET scoring, interview evaluation, and supervisor allocation workflow. |
| `SRC-ADMIT-005` | Office of International Affairs (OIA) | `https://msubaroda.ac.in/Offices/107` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Established 2011; single-window admission for self-financed international, NRI, foreign nationals of Indian origin, and **ICCR** scholars across Certificate, Diploma, UG, PG, PG Diploma, Ph.D.; Faculty Nodal Officers per faculty; mandatory **FRRO registration within 14 days** of arrival for visas `> 180` days; references `https://www.international-msubaroda.org`. | Internal OIA equivalence turnaround SLAs and fee structure details. |
| `SRC-ADMIT-006` | MSUB Useful Links | `https://msubaroda.ac.in/Useful_Links` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Lists Computer Centre portals (`MSU-IS`, `MSUB PhD Portal`, `MSUB Exam Manager`, etc.), linked `Samarth Portal`, `MSUB Admission`, `PET`, `Hostel Admission`, and **LAN-only internal portals** (`MEP`, `Payroll`, `Audit and Account Management System`). | Active module scope of Samarth Portal and internal LAN integrations. |
| `SRC-ADMIT-007` | Gujarat Common Admission Services (GCAS) | `https://gcas.gujgov.edu.in/` | Government of Gujarat (Higher Education) | `2027-01-01` | `E1` / `E3` | Lists MSUB under Public Universities (`77 Programs`, `17 Colleges`); live AY 2026–27 notices (UG/PG Regular, M.Sc. Nursing, M.PT., B.Com/BBA entrance schedules, `BCom Program Fees Payment Window 25.05.26`, `MSU FOC Admission Guidelines 2026`, `MSU_Revised Entrance Test Schedule- PG Programme`); publishes `UGC - Notification on Refund of Fees and Non-Retention of Original Certificates` (`01/06/2026`); English + Gujarati UI, OTP/Password + math CAPTCHA, bilingual AI helpline (`07969799680`). | Backend API integration between GCAS and MSUB MSUIS. |
| `SRC-ADMIT-008` | MSUB Digital University Portal | `https://msub.digitaluniversity.ac/` | MSUB / Maharashtra Knowledge Corporation Limited (MKCL) | `2027-01-01` | `E1` | Confirms MKCL-powered platform exposing `University Login`, `College Login`, `Student Login`, `Online Admission AY 2023-24` / `AY2024-25`, exam inward form, timetables, and results. | Long-term deprecation or migration timeline for lateral entry admissions. |
| `SRC-ADMIT-009` | MSUB Examination Section | `https://msubaroda.ac.in/examination_section` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` | Documents `ePramanPatra`, `Vidhyarthi Login`, NEP-2020 circulars (`RMSU12(A)` dated `20-04-2024`), GPU Act 2023 Section 13(7), and `Academic Bank of Credit (Steps for ABC ID)`. | Internal linkage between admission PRN issuance and exam enrollment. |
| `SRC-ADMIT-010` | Samarth eGov Suite — About | `https://samarth.edu.in/about/` | Ministry of Education, Government of India | `2027-01-01` | `E1` / `E3` | Reference open-standards HEI ERP with 40+ modules including Admissions, Programme & Courses, Fee Management, Core Org Structure, and User Management. | Which specific Samarth modules are active at MSUB. |
| `SRC-ADMIT-011` | Academic Bank of Credits (ABC) & APAAR ID | `https://www.abc.gov.in/` | Ministry of Education / UGC / MeitY, Govt. of India | `2027-01-01` | `E1` / `E3` | National DPI linking lifelong `APAAR ID` to DigiLocker/NAD/NCrF; 3,255 awarding institutions registered (148 in Gujarat); Bhashini 22-language switcher & 18-feature accessibility widget. | Whether MSUB mandates APAAR ID at admission intake vs. post-enrollment. |
| `SRC-ADMIT-012` | Faculty of Arts UG Programme Page (Search-Indexed Official Snippet) | `https://msubaroda.ac.in/academics/FOA/Programs/604` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` (Snippet) | Confirms NEP-2020 4-year (8-semester) UG programme with `Admission Through GCAS Portal`, applicant cases (`FRESH CASE`, `GAP CASE`, `READMISSION CASE`, `ITI or DIPLOMA STUDENTS`, `FOREIGN STUDENTS`), and Transfer/Migration/GSEB Enrolment Certificate references. | Full page prose not directly browsed; faculty-specific cutoffs unverified. |
| `SRC-ADMIT-013` | Faculty of Arts Ph.D. in Gujarati Page (Search-Indexed Official Snippet) | `https://msubaroda.ac.in/academics/FOA/Programs/551` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E1` (Snippet) | Confirms `Mode of Admission: Visit Ph. D. Portal : https://phd.msubaroda.ac.in/`. | Detailed departmental Ph.D. seat intake and PET syllabus. |
| `SRC-ADMIT-014` | ACPC Gujarat Official Notice (Aug 2026) | `https://cdnbbsr.s3waas.gov.in/s35938b4d054136e5d59ada6ec9c295d7a/uploads/2026/08/20260805953496463.pdf` | Admission Committee for Professional Courses (ACPC), Gujarat | `2027-01-01` | `E1` (Snippet) | Confirms MSUB Faculty of Pharmacy participation under ACPC (`www.acpc.gujarat.gov.in`). | Complete seat matrix and cutoffs for AY 2026–27 across all faculties. |
| `SRC-ADMIT-015` | MSUIS Vidhyarthi Login Portal | `https://admission.msubaroda.ac.in/vidhyarthi/` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E4` (Inaccessible / Login-Gated) | Search index confirms `Vidhyarthi Login - MSUIS` with `Forgot PRN` and `Forgot Password` links. Direct browse blocked/login-gated; no bypass attempted. | Internal student dashboard, admission forms, and PRN generation screens. |
| `SRC-ADMIT-016` | MSUB Ph.D. Portal | `https://phd.msubaroda.ac.in/` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E4` (Inaccessible / Login-Gated) | Referenced by `SRC-ADMIT-004` and `SRC-ADMIT-013` as the official doctoral admission portal. Direct browse inaccessible; no bypass attempted. | Internal Ph.D. application workflow, PET integration, and review forms. |
| `SRC-ADMIT-017` | MSUB LAN-Only Internal Portals (`MEP`, `Payroll`, `Audit & Accounts`) | Referenced on `https://msubaroda.ac.in/Useful_Links` | The Maharaja Sayajirao University of Baroda | `2027-01-01` | `E4` (LAN-Only / Inaccessible) | Publicly listed as university LAN-restricted portals on `Useful_Links`. | Internal network schemas, authentication, and data sync with MSUIS. |

---

## 23. Change History

| Version | Date | Author | Summary of Changes |
| :--- | :---: | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial baseline requirements research and module specification for `MOD-02: Admission Management System`, grounded in `2027-01-01` verified public sources (`E1`–`E4`). |

> **Phase 02 P1 Harmonization Note (`MSU-DI-AUDIT-001`, `COR-05` & `COR-07`, 2027-01-01):**
> - **Canonical Schema (`COR-05` / `AUD-FND-006`):** `MOD-02` owns the PostgreSQL logical schema `admissions` per `docs/04_DATABASE/DATABASE_STRATEGY.md`.
> - **Surrogate Primary Key Standard (`COR-05` / `AUD-FND-007`):** All persistent `MOD-02` entities use immutable `UUIDv7` (RFC 9562) surrogate primary keys (`application_id`, `applicant_id`, `merit_list_id`, `allotment_id`). Human-readable codes (`application_no`, `prn`) are stored strictly as indexed `UNIQUE` business attributes.
> - **API Error Envelope Alignment (`COR-07` / `AUD-FND-011`):** All `/api/v1/admissions/*` error responses MUST conform strictly to **IETF RFC 9457 (`application/problem+json`)** with `type`, `title`, `status`, `detail`, `instance`, and `correlation_id`, aligning `MOD-02` with `MOD-01`, `MOD-03`–`MOD-20`, and `MOD-20` (`FR-INT-007`).
