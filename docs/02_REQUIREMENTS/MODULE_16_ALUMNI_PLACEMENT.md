# MSU DI — MODULE 16: ALUMNI & PLACEMENT MANAGEMENT (SRS)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document Title** | MSU DI — Module 16: Alumni & Placement Management Software Requirements Specification |
| **Module ID & Name** | `MOD-16` — Alumni & Placement Management |
| **Development ID** | `MSU-DI-DEV-016` |
| **Target File Path** | `docs/02_REQUIREMENTS/MODULE_16_ALUMNI_PLACEMENT.md` |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`) |
| **Project Tagline** | `ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.` |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (Independent Research, Planning & Prototype Context — NOT officially commissioned or endorsed) |
| **Requirement ID Namespaces** | `FR-ALUM-001`–`020`, `FR-MENT-001`–`014`, `FR-EMP-001`–`014`, `FR-PLAC-001`–`022`, `FR-ELIG-001`–`012`, `FR-OUT-001`–`014` (`96` total FRs); `NFR-ALU-001`–`014`; `WF-ALU-01`–`26`; `RL-A01`–`13`; `SoD-ALU-01`–`05`; `MET-ALU-01`–`13`; `TS-ALU-001`–`018`; `AC-ALU-001`–`012`; `ORQ-ALU-001`–`012`; `SRC-ALU-001`–`008` |
| **Primary Dependencies** | `MOD-01`, `MOD-02`, `MOD-03`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-13`, `MOD-14`, `MOD-15`, `MOD-17`, `MOD-18`, `MOD-19` |
| **Status** | Baseline v1.0.0 (Independent Research, Planning & Prototype Specification) |

### Revision History

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete 31-section SRS for `MOD-16` (Alumni & Placement Management) aligned with MSU DI Foundation `v1.0.0` and `MOD-02`–`MOD-15`. |

## 2. Executive Summary

`MOD-16` (Alumni & Placement Management) defines the institutional backend architecture for lifelong alumni engagement, structured mentorship, verified employer partnerships, multi-track student career opportunities, eligibility-gated campus placement drives, and independently verified placement outcomes within MSU DI.

The module bridges two tightly connected university lifecycles: (1) preparing graduating and current students for internships, campus placements, and off-campus career paths via verified employer opportunities and `MOD-03`-grounded academic eligibility checks, and (2) transitioning graduates into a consent-governed, privacy-aware alumni network that gives back through mentorship, industry networking, research collaboration (`MOD-15`), events (`MOD-14`), and institutional support (`MOD-05` financial reference).

`MOD-16` strictly respects MSU DI bounded contexts: it never duplicates master student identities (`MOD-01`), never alters or re-hosts authoritative academic grades (`MOD-03`), never processes donation/payment accounting (`MOD-05`), never builds a duplicate event engine (`MOD-14`), never replaces central notification delivery (`MOD-13`), and never exposes unverified employer claims or unverified self-reported placements as official institutional statistics (`MOD-18`).

## 3. Purpose and Objectives

| Objective ID | Objective | Measurable Alignment |
| :--- | :--- | :--- |
| `OBJ-ALU-01` | Provide consent-based alumni onboarding, legacy-graduate verification, duplicate resolution, and privacy-preserving directory networking. | `FR-ALUM-001`–`FR-ALUM-020`, zero default exposure of personal contact details. |
| `OBJ-ALU-02` | Operate a structured, capacity-controlled alumni and faculty mentorship programme with session tracking and boundary enforcement. | `FR-MENT-001`–`FR-MENT-014`, `WF-ALU-06`–`WF-ALU-10`. |
| `OBJ-ALU-03` | Enforce strict employer and recruiter verification before granting access to student career pipelines or recruitment drives. | `FR-EMP-001`–`FR-EMP-014`, zero unrestricted access for unverified employers. |
| `OBJ-ALU-04` | Support five distinct opportunity workflows (campus placement, off-campus reporting, internships, alumni careers, career-development) with deterministic application and offer lifecycles. | `FR-PLAC-001`–`FR-PLAC-022`, `WF-ALU-14`–`WF-ALU-23`. |
| `OBJ-ALU-05` | Perform auditable student placement eligibility assessments referencing `MOD-03` without duplicating or modifying academic records. | `FR-ELIG-001`–`FR-ELIG-012`, `SoD-ALU-03`. |
| `OBJ-ALU-06` | Deliver independently verified placement, internship, and alumni engagement outcomes with dispute resolution and exact metric definitions for `MOD-18`. | `FR-OUT-001`–`FR-OUT-014`, `MET-ALU-01`–`MET-ALU-13`. |

## 4. Scope

`MOD-16` covers eleven functional domains:

1. **Alumni Profile Management:** Onboarding (matched and unmatched legacy graduates), academic-history references (`MOD-03`/`MOD-02`), profile verification, consent-based contact management, professional history, duplicate detection/merge, visibility preferences, and account lifecycle.
2. **Alumni Directory & Networking:** Privacy-aware searchable directory, department/programme/year/field filtering, networking and interest groups, department alumni associations, connection requests, contact-request workflows, and engagement history.
3. **Alumni Mentorship Programme:** Mentor registration (`Alumni Mentor` and `Faculty Mentor` ref via `MOD-07`), expertise and capacity limits, student mentorship applications, matching, approval, session tracking, feedback, and completion records.
4. **Alumni Events & Engagement (via `MOD-14`):** Reunions, department alumni interactions, participation references, invitations (`MOD-13`), post-event feedback, and engagement history integrated with `MOD-14`.
5. **Employer & Organisation Management:** Employer onboarding, ISIC/NIC industry classification (`SRC-ALU-003`), verification states, recruiter accounts, contact management, partnership status, and relationship/feedback logs.
6. **Placement & Career Opportunity Management:** Five distinct opportunity tracks (campus placement, off-campus reporting, internships, alumni careers, student career-development), verification/approval, recruitment drives, shortlisting, assessments, interviews, offers, and internship tracking.
7. **Student Placement Eligibility:** Read-only `MOD-03` academic criteria evaluation, employer-specific rules, automated assessment status, manual exception review with mandatory justification, and immutable audit trail.
8. **Placement Application Lifecycle:** End-to-end deterministic state machine from discovery through offer decision, joining confirmation, and verified outcome, plus withdrawal, rejection, cancellation, deadline expiry, and disputed outcome paths.
9. **Placement Statistics & Career Outcomes:** Precision-defined numerator/denominator metrics segregated by verification status and exported to `MOD-18`.
10. **Alumni Contributions & Institutional Support (via `MOD-05`):** Non-financial contributions (mentorship, talks, volunteering) plus read-only donation/pledge references linked to `MOD-05` financial accounting.
11. **Alumni Communication & Notifications (via `MOD-13`):** Event-driven notification triggers for verifications, mentorship, applications, interviews, offers, and engagement invitations.

## 5. Out-of-Scope Items

1. **Authoritative Identity & Authentication Store (`MOD-01`, `MOD-19`):** `MOD-16` does not store password hashes, MFA secrets, or master student identity records.
2. **Academic Record & Gradebook Ownership (`MOD-03`, `MOD-04`):** `MOD-16` never creates a second academic transcript database and never modifies student marks, CGPA, backlog counts, or graduation eligibility.
3. **Financial Accounting & Donation Payment Processing (`MOD-05`):** `MOD-16` never processes credit/UPI payments, issues tax receipts, stores banking credentials, or maintains financial ledgers for alumni donations or employer fees.
4. **Event Ticketing & Venue Engine (`MOD-14`, `MOD-10`):** `MOD-16` does not duplicate event scheduling, capacity ticketing, QR check-in, or campus room booking; it references `MOD-14` event IDs.
5. **Direct Email/SMS/Push Delivery (`MOD-13`):** `MOD-16` does not operate SMTP/SMS/push gateways; all notifications emit canonical events to `MOD-13`.
6. **External ATS / Psychometric Test Engine:** `MOD-16` tracks assessment stages and outcomes but does not build an online proctored coding/aptitude examination platform.
7. **Central University BI Platform (`MOD-18`):** `MOD-16` defines domain metric formulas and produces verified snapshots; `MOD-18` owns cross-university dashboards.
8. **Visual UI/UX & Frontend Code:** No UI mockups, visual designs, colors, typography, HTML, CSS, or JavaScript are produced in this specification.

## 6. Repository and Architecture Context

Repository inspection across MSU DI Foundation `v1.0.0`, `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`, and `MOD-02` through `MOD-15` establishes the following architectural anchors:

1. **Modular Monolith & Schema Isolation:** `MOD-16` runs as a dedicated Python/FastAPI domain module (`app/modules/alumni_placement/`) owning the PostgreSQL `alumni_placement` schema with SQLite local Termux test parity.
2. **Cross-Module Contracts Already Established:**
   - `MOD-14` (`FR-EVT-024`, `FR-EVT-078`) explicitly delegates campus placement drives, recruitment opportunities, and alumni employment records to `MOD-16`, while retaining event discovery ownership.
   - `MOD-15` (`FR-RIM-082`) consumes read-only alumni mentor and external alumni research collaborator references from `MOD-16`.
   - `MOD-13` requires all downstream notifications to use registered `EventProducer` schemas and transactional outbox idempotency.
3. **Public MSUB Contextual Evidence (`SRC-ALU-001`, `SRC-ALU-002`):** Public MSUB portals confirm faculty/college-level placement cells (e.g., Faculty of Commerce Career Counselling & Placement Cell and Polytechnic Training & Placement Officer) conducting student/industry online registration and campus drives. However, university-wide unified placement bylaws, multi-offer caps ("dream/super-dream" rules), and official alumni association governance charters are not publicly machine-readable and are strictly parameterized (`ORQ-ALU-001`–`ORQ-ALU-012`).
4. **Historical Numbering Note (`ASM-ALU-02`, `ORQ-ALU-012`):** `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (WP-001) earlier mapped Governance/Compliance to `MOD-16`; per `MOD-14`, `MOD-15`, and this specification, `MOD-16` is canonically **Alumni & Placement Management** and `MOD-17` is **Administrative / Governance Management**. Existing repository files are preserved unmodified.

## 7. Stakeholders and Actors

| Stakeholder Group | Primary Roles (`RL-*`) | Core Interests & Goals |
| :--- | :--- | :--- |
| **Students** | `RL-A01` | Discover verified opportunities, check eligibility transparently, apply cleanly, manage offers, and connect with alumni mentors. |
| **Alumni & Mentors** | `RL-A02`, `RL-A03`, `RL-A04` | Maintain verified alumni profiles with strict privacy control, network with peers, mentor students, and contribute to the university. |
| **Placement Officers & Coordinators** | `RL-A05`, `RL-A06` | Verify employers and opportunities, enforce fair eligibility/offer policies, coordinate drives, and report verified placement outcomes. |
| **Alumni Relations Office** | `RL-A07` | Verify legacy and recent alumni identities, manage alumni groups/chapters, coordinate reunions (`MOD-14`), and track contributions. |
| **Employers & Recruiters** | `RL-A08`, `RL-A09` | Register verified organizations, post opportunities, review consented applicant profiles, manage shortlists/interviews, and issue offers. |
| **Academic & University Governance** | `RL-A10`, `RL-A11` | Monitor department-wise placement trends, approve policy exceptions, and consume verified institutional statistics (`MOD-18`). |
| **Platform Operations & Audit** | `RL-A12`, `RL-A13` | Maintain system configuration/reliability (`RL-A12`, zero default access to personal CVs) and audit compliance (`RL-A13`). |

## 8. Terminology and Definitions

- **Legacy Alumni:** A graduate who completed their degree prior to `MOD-01`/`MOD-03` digital identity onboarding and therefore cannot be automatically matched to a digital student record without manual/documentary verification.
- **Verified Placement Outcome:** A student placement record corroborated by an accepted employer offer, joining confirmation (or documentary verification), and authorized Placement Officer sign-off—strictly distinct from self-reported or unverified offers.
- **Consent-Gated Visibility:** Default-private personal data model (DPDP Act 2023, `SRC-ALU-007`) where email, phone, residential city, and CV documents are hidden unless the data principal grants explicit, revocable, purpose-scoped consent.
- **Placement Drive:** A coordinated recruitment event (single or multi-round) run by a verified `Employer` for one or more `CareerOpportunity` postings across targeted departments/programmes.

## 9. Module Overview

`MOD-16` is organized into six tightly bounded internal sub-services sharing the `alumni_placement` schema:
1. **Alumni Identity & Directory Service** (profiles, legacy verification, duplicate merge, privacy preferences, groups, connections).
2. **Mentorship Service** (mentor profiles, capacity management, matching, assignments, sessions, feedback).
3. **Employer & Opportunity Service** (employer onboarding, verification, recruiter RBAC, 5-track opportunity catalogue, drives).
4. **Eligibility & Application Engine** (`MOD-03` read-only academic rules, exception audit, application state machine, interviews, offers).
5. **Outcomes, Internships & Disputes Service** (joining confirmation, outcome verification, internship completion, dispute resolution, contribution refs).
6. **Analytics & Audit Adapter** (verification-tagged `PlacementMetricSnapshot` generation for `MOD-18` and hash-chained `PlacementAuditEvent` streaming to `MOD-19`).

## 10. Functional Domains

### 10.1 Domain Summary (Domains A–K)

| Domain | Code | Core Capability | Key Integration Boundary |
| :--- | :--- | :--- | :--- |
| **A. Alumni Profile Management** | `ALUM` | Onboarding, legacy verification, academic refs, privacy preferences, dedup, lifecycle | References `MOD-01`, `MOD-02`, `MOD-03`, `MOD-08` |
| **B. Alumni Directory & Networking** | `ALUM` | Privacy-aware search, groups, department associations, contact requests, engagement history | Zero public default contact exposure; `MOD-13` notifications |
| **C. Alumni Mentorship Programme** | `MENT` | Mentor registration, capacity, applications, matching, sessions, feedback, completion | `MOD-07` faculty mentors; `MOD-15` innovation mentors |
| **D. Alumni Events & Engagement** | `ALUM` | Reunions, alumni interactions, participation refs, feedback, engagement logs | `MOD-14` owns event engine; `MOD-16` stores engagement refs |
| **E. Employer & Organisation Mgmt** | `EMP` | Employer onboarding, ISIC/NIC sector codes, verification gates, recruiter RBAC, feedback | `MOD-19` scoped external recruiter auth |
| **F. Placement & Career Opportunities** | `PLAC` | 5 distinct opportunity tracks, approval, drives, shortlisting, interviews, offers, internships | `MOD-14` discovery pointer only; `MOD-16` owns placement |
| **G. Student Placement Eligibility** | `ELIG` | Academic & employer rule evaluation, manual exceptions, audit trail | `MOD-03` read-only academic truth; zero local grade edits |
| **H. Placement Application Lifecycle** | `PLAC` | 12-stage primary + 5 alternative/exception state machine | Full audit & `MOD-13` stage alerts |
| **I. Placement Statistics & Outcomes** | `OUT` | Verified placements, internships, department/programme/year metrics, disputes | `MOD-18` central analytics consumer |
| **J. Alumni Contributions & Support** | `OUT` | Mentorship, volunteering, knowledge talks, donation/pledge refs, acknowledgements | `MOD-05` owns financial accounting & receipts |
| **K. Alumni & Placement Notifications** | `ALUM` | Canonical event triggers for verifications, mentorship, drives, offers, invitations | `MOD-13` owns all channel delivery |

### 10.2 Five Distinct Opportunity Tracks

| Track Code | Track Name | Eligible Applicants | Approval & Verification Gate | Outcome Tracking |
| :--- | :--- | :--- | :--- | :--- |
| `CAMPUS_PLACEMENT` | Campus Placement | Verified graduating/eligible students (`MOD-03`) | Mandatory verified `Employer` + `RL-A06`/`RL-A05` approval + automated `MOD-03` eligibility | Full drive -> offer -> joining -> verified `PlacementOutcome` |
| `OFF_CAMPUS_REPORTED` | Off-Campus Opportunity Reporting | Current/graduating students | Student self-reports external offer/opportunity; `RL-A05`/`RL-A06` verifies documentary offer letter | Marked `SELF_REPORTED` until verified -> `PlacementOutcome` (`OFF_CAMPUS`) |
| `INTERNSHIP` | Internship Opportunities | Current students per programme/semester rules (`MOD-03`) | Verified `Employer` + `RL-A05` approval | Tracked via `InternshipRecord` (start, supervisor ref, completion certificate ref) |
| `ALUMNI_CAREER` | Alumni Career Opportunities | Verified `Alumni` (`RL-A02`) | Verified `Employer` or verified Alumni referrer + `RL-A07`/`RL-A06` screening | Application referral tracking; excluded from campus graduating-batch placement rates |
| `CAREER_DEVELOPMENT` | Student Career-Development | Current students | `RL-A05`/`RL-A06` approval (skill workshops, mock interviews, career talks; linked to `MOD-14` when event-based) | Participation logged in career readiness history; excluded from job offer counts |

## 11. Functional Requirements

Each of the **`96`** individually testable functional requirements below specifies: **(1) ID, (2) Title, (3) Description, (4) Primary Actor, (5) Preconditions, (6) Expected Behaviour, (7) Postconditions, (8) Business Rules, (9) Priority, (10) Acceptance Criteria, (11) Dependencies, and (12) Exception/Failure Behaviour**.

### 11.1 Alumni Profile, Directory, Events & Communication (`FR-ALUM-001`–`FR-ALUM-020`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ALUM-001`** Alumni Self-Registration | Allow graduating students or past graduates to create an `AlumniProfile` (`PENDING_VERIFICATION`) with name, graduation year, department/programme, and optional `MOD-01` student ID. | `RL-A02` / Graduating `RL-A01`; valid email/auth token. | Profile created (`PENDING_VERIFICATION`); `BR-ALU-01` (do not assume automatic `MOD-01` match). | `Must`; Deps: `MOD-01`, `MOD-08`; AC: Profile saved with unique `alumni_code`. | `409` if duplicate active profile; `422` invalid passing year. |
| **`FR-ALUM-002`** Automatic Academic Record Matching | Attempt read-only matching of submitted roll/PRN and graduation year against `MOD-03`/`MOD-02` to populate `AlumniAcademicReference` (`AUTO_MATCHED`). | System; `FR-ALUM-001` triggered with PRN. | `AlumniAcademicReference` created; if unmatched, routes to manual queue (`LEGACY_UNMATCHED`). | `Must`; Deps: `MOD-02`, `MOD-03`; AC: Matched records link `mod03_academic_ref_id`. | `503` upstream unavailable queues async retry; unmatched never auto-rejected. |
| **`FR-ALUM-003`** Legacy Alumni Manual Verification | Allow `RL-A07` (Alumni Relations Officer) to review documentary proof (`PlacementDocumentReference`) for unmatched legacy alumni and set `AlumniVerification` to `VERIFIED` or `REJECTED`. | `RL-A07`; profile in `PENDING_VERIFICATION`. | Verification decision logged (`SoD-ALU-01`); verified alumni unlocked for networking. | `Must`; Deps: `MOD-19`; AC: Verifier ID, method, and timestamp recorded. | `422` missing reason on rejection; `403` non-`RL-A07` caller. |
| **`FR-ALUM-004`** Alumni Profile Update | Allow verified alumni to update bio, current role, employer name, skills, and location in `AlumniProfessionalProfile` while keeping verified `AlumniAcademicReference` immutable. | `RL-A02`; `VERIFIED` profile. | Professional fields updated; `updated_at` and version incremented. | `Must`; Deps: `FR-ALUM-003`; AC: Academic reference remains read-only to alumni. | `403` attempt to mutate verified degree; `409` ETag mismatch. |
| **`FR-ALUM-005`** Consent-Based Contact Management | Capture granular `AlumniConsentRecord` flags (`EMAIL_CONTACT`, `PHONE_CONTACT`, `DIRECTORY_LISTING`, `MENTORSHIP_VISIBLE`, `EVENT_INVITES`) defaulting all personal contact flags to `false`. | `RL-A02`; active profile. | Consent versioned with UTC timestamp and source IP hash (`SRC-ALU-007`). | `Must`; Deps: `MOD-19`; AC: Default new profile hides phone/email from directory. | `422` invalid consent scope; revocation takes effect immediately. |
| **`FR-ALUM-006`** Duplicate Alumni Detection & Merge | Detect potential duplicate profiles by normalized email, PRN/roll number, or name + programme + passing year; allow `RL-A07` to execute an audited non-destructive merge. | System / `RL-A07`; registration or review. | Duplicate marked `MERGED_INTO` pointing to surviving `alumni_id`; history preserved. | `Must`; Deps: `FR-ALUM-001`; AC: Exact PRN/email duplicate blocked (`409`); fuzzy flagged. | `409` attempting to merge two distinct verified PRNs without override. |
| **`FR-ALUM-007`** Profile Visibility & Privacy Preferences | Store `AlumniPrivacyPreference` controlling field-level visibility (`PRIVATE`, `ALUMNI_ONLY`, `STUDENTS_AND_ALUMNI`, `INSTITUTION_ADMIN_ONLY`) for employment, city, and social links. | `RL-A02`; active profile. | Directory serializer enforces preferences on every read (`BR-ALU-02`). | `Must`; Deps: `FR-ALUM-005`; AC: Private fields never serialized in directory JSON. | `422` invalid visibility enum. |
| **`FR-ALUM-008`** Alumni Account Lifecycle & Deactivation | Support `AlumniProfile` status transitions (`PENDING_VERIFICATION`, `VERIFIED`, `SUSPENDED`, `DEACTIVATED`, `ARCHIVED`) and alumni-initiated self-deactivation/erasure request. | `RL-A02` / `RL-A07`; existing profile. | Deactivated profile removed from directory/mentorship; anonymized audit retention kept (`SRC-ALU-007`). | `Must`; Deps: `MOD-01`, `MOD-19`; AC: Deactivated alumni invisible in search within 1 min. | `409` invalid transition; active mentorships gracefully closed. |
| **`FR-ALUM-009`** Privacy-Aware Alumni Directory Search | Provide paginated, filtered search over `VERIFIED` alumni who opted into `DIRECTORY_LISTING`, filtering by `MOD-08` department, programme, passing year, industry, and location. | `RL-A01`, `RL-A02`, `RL-A05`–`RL-A07`; authenticated. | Returns only consented public/alumni fields; zero personal phone/email exposed. | `Must`; Deps: `FR-ALUM-007`, `MOD-08`; AC: Non-consented alumni excluded from results. | `403` unauthenticated or unverified employer querying directory; `429` rate limit. |
| **`FR-ALUM-010`** Alumni Networking & Interest Groups | Allow `RL-A07` or `RL-A10` to create and manage `AlumniGroup` records (`DEPARTMENT_ASSOCIATION`, `CHAPTER_REGIONAL`, `PROFESSIONAL_INTEREST`) with membership approval rules. | `RL-A07`, `RL-A10`; valid `MOD-08` dept ref. | Group created (`ACTIVE`); alumni can join via `AlumniMembership`. | `Should`; Deps: `MOD-08`; AC: Group scope and moderator assigned. | `409` duplicate group slug in same department. |
| **`FR-ALUM-011`** Alumni Group Membership Management | Allow verified alumni to request/join or leave an `AlumniGroup`, recording `AlumniMembership` role (`MEMBER`, `CHAPTER_LEAD`, `MODERATOR`) and join/leave timestamps. | `RL-A02`, `RL-A07`; `ACTIVE` group. | Membership status updated (`PENDING`, `ACTIVE`, `LEFT`, `REMOVED`). | `Should`; Deps: `FR-ALUM-010`; AC: Removed member loses group access immediately. | `409` duplicate active membership; `403` unverified alumni joining. |
| **`FR-ALUM-012`** Alumni-to-Alumni Connection Requests | Allow verified alumni to send, accept, decline, or block `AlumniConnectionRequest` invitations with an optional short note. | `RL-A02`; both profiles `VERIFIED`. | Accepted connection recorded; declined/blocked prevents repeat spam requests. | `Should`; Deps: `FR-ALUM-003`; AC: Blocked sender receives `403` on retry. | `409` duplicate pending request; `429` connection spam rate limit. |
| **`FR-ALUM-013`** Consent-Gated Contact Request Workflow | Allow a student or alumni to request contact details from another alumnus; release contact info only upon explicit per-request recipient approval (`CONTACT_SHARED`). | `RL-A01`, `RL-A02`; recipient opted into contact requests. | Approved request reveals only consented channel (`MOD-13` relay preferred). | `Must`; Deps: `FR-ALUM-005`, `MOD-13`; AC: Zero contact leak prior to explicit approval. | `403` recipient disabled contact requests; `410` expired request. |
| **`FR-ALUM-014`** Alumni Engagement History Log | Automatically record `AlumniEngagementRecord` entries for mentorship, event participation (`MOD-14`), talks, volunteering, and committee involvement. | System / `RL-A07`; qualifying engagement event. | Chronological engagement timeline maintained per alumnus. | `Must`; Deps: `MOD-14`; AC: Every verified activity generates one immutable entry. | `422` invalid engagement type or missing reference ID. |
| **`FR-ALUM-015`** Alumni Event Reference Integration (`MOD-14`) | Link alumni reunions and department alumni events by storing `mod14_event_id` references without duplicating `MOD-14` registration, ticketing, or venue logic. | `RL-A07`, `RL-A10`; valid `MOD-14` event ID. | Event linked to alumni group/department; participation synced via `MOD-14` webhook. | `Must`; Deps: `MOD-14`; AC: `MOD-16` never creates standalone event schedules. | `422` invalid `mod14_event_id`; `503` if `MOD-14` unreachable. |
| **`FR-ALUM-016`** Alumni Event Participation & Feedback Ref | Record alumni attendance completion (consumed from `MOD-14`) and optional structured post-event feedback ratings in `AlumniEngagementRecord`. | `RL-A02` / System; attended `MOD-14` event. | Engagement history and aggregated event feedback updated. | `Should`; Deps: `FR-ALUM-015`; AC: Duplicate feedback for same event rejected (`409`). | `403` feedback submitted by non-participant. |
| **`FR-ALUM-017`** Alumni Research Collaboration Ref (`MOD-15`) | Expose a read-only verified alumni expertise/availability reference endpoint to `MOD-15` for alumni research collaborators and innovation mentors (`FR-RIM-082`) subject to alumni consent. | `MOD-15` service; alumnus opted into research collaboration. | Read-only profile ref returned to `MOD-15`; zero `MOD-15` IP data stored in `MOD-16`. | `Should`; Deps: `MOD-15`, `FR-ALUM-005`; AC: Opted-out alumni never returned. | `403` missing service token. |
| **`FR-ALUM-018`** Alumni Notification Event Dispatch (`MOD-13`) | Emit canonical outbox notification events to `MOD-13` for verification outcomes, mentorship updates, connection requests, and alumni event invitations respecting opt-out preferences. | System; qualifying state change. | Outbox event persisted atomically with `Idempotency-Key`; `MOD-13` handles delivery. | `Must`; Deps: `MOD-13`; AC: Zero direct SMTP/SMS calls inside `MOD-16`. | Outbox retry + DLQ alert if `MOD-13` unavailable. |
| **`FR-ALUM-019`** Alumni Data Export (Self-Service DPDP) | Allow an alumnus to request a machine-readable JSON export of their own stored `MOD-16` profile, consents, connections, and engagement history (`SRC-ALU-007`). | `RL-A02`; authenticated self. | Encrypted download package generated via `MOD-19` vault with audit log. | `Must`; Deps: `MOD-19`; AC: Export contains only caller's own records. | `429` excessive export requests; `403` requesting another user's data. |
| **`FR-ALUM-020`** Department Alumni Association Rollup | Provide `RL-A07` and `RL-A10` with department-scoped alumni counts and verified engagement summaries respecting privacy boundaries. | `RL-A07`, `RL-A10`; scoped to `MOD-08` department. | Returns verified headcount and active group/mentor counts. | `Should`; Deps: `MOD-08`, `MOD-18`; AC: Dept admin cannot view other departments' private records. | `403` cross-department access attempt. |

### 11.2 Alumni Mentorship Programme (`FR-MENT-001`–`FR-MENT-014`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-MENT-001`** Alumni Mentor Registration | Allow `VERIFIED` alumni to create a `MentorProfile` specifying domain expertise, career track, preferred languages, availability window, and `max_active_mentees` (`1`–`10`). | `RL-A02` -> `RL-A03`; verified alumni profile. | `MentorProfile` created (`PENDING_APPROVAL`); `BR-ALU-04` capacity cap enforced. | `Must`; Deps: `FR-ALUM-003`; AC: Capacity strictly between `1` and `10`. | `403` unverified alumni; `422` capacity out of range. |
| **`FR-MENT-002`** Faculty Mentor Reference Registration | Allow `MOD-07` verified faculty to opt into `MentorProfile` (`MENTOR_TYPE = FACULTY`) referencing `mod07_faculty_id` without duplicating faculty HR records. | `RL-A04`; active `MOD-07` profile. | `MentorProfile` linked to `MOD-07` and `MOD-08` dept. | `Should`; Deps: `MOD-07`, `MOD-08`; AC: Zero local HR fields duplicated. | `422` invalid `mod07_faculty_id`. |
| **`FR-MENT-003`** Mentor Profile Approval & Activation | Allow `RL-A07` or `RL-A05` to review and approve/suspend a `MentorProfile` (`PENDING_APPROVAL -> ACTIVE` or `SUSPENDED`). | `RL-A07`, `RL-A05`; pending mentor profile. | Active mentor becomes discoverable to eligible students. | `Must`; Deps: `FR-MENT-001`; AC: Suspended mentor hidden from new applications. | `409` invalid state transition. |
| **`FR-MENT-004`** Mentor Discovery & Capacity Visibility | Allow active students (`RL-A01`) to browse `ACTIVE` mentors filtered by department, industry, skills, and open capacity without exposing mentor personal contact details. | `RL-A01`; active `MOD-01` student. | Returns anonymized/professional mentor cards + `available_slots > 0` indicator. | `Must`; Deps: `FR-MENT-003`; AC: Mentors at full capacity marked unavailable. | `403` unauthorized caller. |
| **`FR-MENT-005`** Student Mentorship Application | Allow a student to submit a `MentorshipApplication` stating career goals, preferred mentor or domain, and statement of purpose (capped at configurable max concurrent requests, default `2`). | `RL-A01`; active student; `available_slots > 0`. | Application saved (`SUBMITTED`) and routed to mentor/coordinator. | `Must`; Deps: `FR-MENT-004`, `MOD-01`; AC: Student cannot exceed max active applications. | `409` duplicate application to same mentor or active cap exceeded. |
| **`FR-MENT-006`** Criteria-Based Mentor-Student Matching | Provide `RL-A07` / `RL-A05` with deterministic rule-based candidate ranking matching student programme/department (`MOD-03`/`MOD-08`), career domain, and mentor open capacity. | `RL-A07`, `RL-A05`; open `MentorshipApplication`. | Ranked match suggestions returned with transparent match-factor explanations. | `Should`; Deps: `MOD-03`, `MOD-08`; AC: Zero mentors over capacity suggested. | `200` empty list when no mentors match criteria. |
| **`FR-MENT-007`** Mentorship Request Approval | Require both mentor acceptance (`RL-A03`/`RL-A04`) and coordinator confirmation (configurable per policy, `ORQ-ALU-003`) before creating an active `MentorshipAssignment`. | `RL-A03`/`RL-A04`, `RL-A07`; `SUBMITTED` application. | Application -> `APPROVED`; `MentorshipAssignment` created (`ACTIVE`); `active_mentees_count + 1`. | `Must`; Deps: `FR-MENT-005`; AC: Atomic capacity increment prevents over-allocation. | `409` mentor capacity reached concurrently (optimistic lock). |
| **`FR-MENT-008`** Mentorship Assignment Lifecycle | Enforce `MentorshipAssignment` state machine (`ACTIVE -> COMPLETED`, `PAUSED`, `TERMINATED_EARLY`) with mandatory reason on early termination. | `RL-A03`, `RL-A04`, `RL-A07`; active assignment. | Terminated/completed assignment decrements mentor `active_mentees_count`. | `Must`; Deps: `FR-MENT-007`; AC: Capacity freed immediately on completion/termination. | `409` illegal state jump. |
| **`FR-MENT-009`** Mentorship Session Logging | Allow mentor or student to log a `MentorshipSession` (date, duration, mode `ONLINE`/`IN_PERSON`, topic summary, action items) with optional counterpart acknowledgement. | `RL-A01`, `RL-A03`, `RL-A04`; `ACTIVE` assignment. | Session persisted under assignment; private notes restricted to mentor/student. | `Must`; Deps: `FR-MENT-008`; AC: Non-assigned users blocked (`403`) from session details. | `422` session date outside assignment window. |
| **`FR-MENT-010`** Mentorship Progress Tracking | Track milestone goals agreed between mentor and student (`PLANNED`, `IN_PROGRESS`, `ACHIEVED`) inside `MentorshipAssignment` metadata. | `RL-A01`, `RL-A03`, `RL-A04`; `ACTIVE` assignment. | Progress count visible to student, mentor, and coordinator (summary only). | `Should`; Deps: `FR-MENT-009`; AC: Goal updates audited. | `403` non-participant edit attempt. |
| **`FR-MENT-011`** Mentorship Feedback & Evaluation | Collect structured post-mentorship `MentorshipFeedback` (1–5 rating, qualitative feedback, safeguard flag) from both student and mentor upon completion or early termination. | `RL-A01`, `RL-A03`, `RL-A04`; `COMPLETED`/`TERMINATED_EARLY`. | Feedback stored; safeguard flags alert `RL-A07` immediately via `MOD-13`. | `Must`; Deps: `FR-MENT-008`, `MOD-13`; AC: One feedback record per actor per assignment. | `409` duplicate feedback submission. |
| **`FR-MENT-012`** Mentor Availability & Pause Controls | Allow a mentor to pause new intake (`ACCEPTING_NEW = false`) or adjust `max_active_mentees` (never below current `active_mentees_count`). | `RL-A03`, `RL-A04`; active mentor profile. | Paused mentor hidden from discovery while existing assignments continue unaffected. | `Must`; Deps: `FR-MENT-001`; AC: Setting capacity below active count rejected (`422`). | `422` invalid capacity lower than active mentees. |
| **`FR-MENT-013`** Mentorship Access Boundaries | Strictly isolate mentorship session logs and messages to the assigned student and mentor; `RL-A07` views metadata/safeguard flags only unless escalated under audit. | System; all mentorship endpoints. | BOLA enforcement across every mentorship ID; admin escalations logged. | `Must`; Deps: `MOD-19`; AC: Unrelated student/mentor/admin gets `403`. | `403` BOLA violation + audit event. |
| **`FR-MENT-014`** Mentorship Programme Effectiveness Feed | Aggregate active mentors, completion rate, average sessions per assignment, and verified feedback scores for `MOD-18` without exposing private session text. | System / `RL-A07`; completed assignments. | De-identified metrics emitted in `PlacementMetricSnapshot`. | `Should`; Deps: `MOD-18`; AC: Zero private session notes in analytics payload. | Empty cohort returns `0` with explicit denominator. |

### 11.3 Employer & Organisation Management (`FR-EMP-001`–`FR-EMP-014`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-EMP-001`** Employer Self-Registration | Allow an external organization to register an `Employer` record (`PENDING_VERIFICATION`) with legal name, corporate domain, ISIC/NIC industry code (`SRC-ALU-003`), registration/CIN/GST reference, and primary contact. | `RL-A08`; valid corporate email. | `Employer` created (`PENDING_VERIFICATION`); zero access to student profiles or job posting. | `Must`; Deps: `MOD-19`; AC: Unverified employer blocked from posting opportunities (`BR-ALU-05`). | `409` duplicate legal name + registration ID; `422` invalid ISIC/NIC code. |
| **`FR-EMP-002`** Employer Verification Workflow | Allow `RL-A06` (Central Placement Officer) to inspect registration documents (`PlacementDocumentReference`) and set `EmployerVerification` to `VERIFIED`, `REJECTED`, or `REQUIRES_INFO`. | `RL-A06`; employer in `PENDING_VERIFICATION`. | Verified employer unlocked for opportunity submission; `SoD-ALU-02` prevents self-verification. | `Must`; Deps: `FR-EMP-001`, `MOD-19`; AC: Verifier ID, evidence ref, and UTC timestamp logged. | `422` missing documentary evidence on approval; `403` non-`RL-A06`. |
| **`FR-EMP-003`** Employer Profile Management | Allow `RL-A08` (Employer Administrator) to update non-legal profile fields (website, description, HQ address, headcount band); legal-name changes trigger re-verification. | `RL-A08`; `VERIFIED` employer. | Profile updated; legal identity change transitions verification to `REVERIFICATION_REQUIRED`. | `Must`; Deps: `FR-EMP-002`; AC: Legal field edits audited and gated. | `403` suspended/blacklisted employer; `409` ETag mismatch. |
| **`FR-EMP-004`** Industry & Sector Classification | Classify every `Employer` using standardized UN ISIC Rev. 4 / India NIC-2008 (`SRC-ALU-003`) sector codes and organization type (`CORPORATE`, `PSU`, `STARTUP`, `NGO`, `RESEARCH_ORG`, `GOVERNMENT`). | `RL-A08`, `RL-A06`; employer creation/update. | Validated taxonomy code persisted for placement analytics (`MOD-18`). | `Must`; Deps: `FR-EMP-001`; AC: Unrecognized sector code rejected (`422`). | `422` invalid taxonomy code. |
| **`FR-EMP-005`** Employer Contact Management | Maintain one or more `EmployerContact` records (HR lead, campus recruiter, signatory) with role, corporate email, phone, and active status, strictly internal to placement staff. | `RL-A08`, `RL-A06`; existing employer. | Contact roster stored with `INTERNAL` confidentiality; never exposed to students. | `Must`; Deps: `FR-EMP-001`; AC: Student API never returns employer personal phones. | `422` invalid email/phone format. |
| **`FR-EMP-006`** Recruiter Account Provisioning | Allow `RL-A08` (on a `VERIFIED` employer) or `RL-A06` to provision scoped `RecruiterAccount` credentials (`RL-A09`) via `MOD-19` external identity federation. | `RL-A08`, `RL-A06`; `VERIFIED` employer. | Recruiter receives least-privilege access scoped strictly to own `employer_id` drives/opportunities. | `Must`; Deps: `MOD-19`, `FR-EMP-002`; AC: Recruiter cannot read other employers' data (`403`). | `403` provisioning on unverified employer. |
| **`FR-EMP-007`** Recruiter Permission & Scope Enforcement | Enforce strict tenant isolation so `RL-A08`/`RL-A09` can view student applications and CVs **only** for students who explicitly applied to their own approved opportunities. | System; all recruiter endpoints. | Zero browsing of unapplied student rosters; every CV download logged. | `Must`; Deps: `FR-EMP-006`, `MOD-19`; AC: IDOR probe on non-applicant returns `403`. | `403` BOLA violation + security alert to `MOD-19`. |
| **`FR-EMP-008`** Employer Partnership Status Lifecycle | Track `Employer.partnership_status` (`PROSPECT`, `ACTIVE_RECRUITER`, `PREFERRED_PARTNER`, `INACTIVE`, `SUSPENDED`, `BLACKLISTED`) controlled exclusively by `RL-A06`/`RL-A11`. | `RL-A06`, `RL-A11`; verified employer. | `SUSPENDED`/`BLACKLISTED` immediately blocks new postings and cancels pending unstarted drives. | `Must`; Deps: `FR-EMP-002`; AC: Mandatory justification and `MOD-17` governance ref for blacklisting. | `403` employer attempting to alter own partnership status. |
| **`FR-EMP-009`** Employer Relationship History | Maintain chronological relationship notes, campus visit logs, MoU references (`MOD-17`), and historical hiring volume per `Employer`. | `RL-A05`, `RL-A06`; verified employer. | Append-only activity timeline visible to placement officers (`RL-A05`/`RL-A06`). | `Should`; Deps: `FR-EMP-002`, `MOD-17`; AC: History preserved even if employer becomes inactive. | `403` employer viewing internal university relationship notes. |
| **`FR-EMP-010`** Employer Post-Drive Feedback | Allow `RL-A08`/`RL-A09` to submit structured post-drive feedback (candidate readiness, logistics, curriculum alignment) linked to a completed `PlacementDrive`. | `RL-A08`, `RL-A09`; completed drive. | Feedback stored and aggregated for `RL-A05`/`RL-A06`/`RL-A10` review. | `Should`; Deps: `FR-PLAC-008`; AC: One feedback per drive per employer. | `409` duplicate drive feedback. |
| **`FR-EMP-011`** Recruiter Account Revocation | Allow `RL-A08` or `RL-A06` to immediately revoke a `RecruiterAccount` upon recruiter departure or policy breach, invalidating active `MOD-19` tokens. | `RL-A08`, `RL-A06`; active recruiter. | Account status -> `REVOKED`; immediate `401`/`403` on next API call. | `Must`; Deps: `MOD-19`; AC: Revocation propagated and audited. | `404` unknown recruiter ID. |
| **`FR-EMP-012`** Unverified Employer Guardrail | Hard-block unverified, rejected, suspended, or blacklisted employers from creating drives, viewing student data, or publishing opportunities across all API routes. | System; middleware/service guard. | Deterministic `403` (`ALU_EMPLOYER_UNVERIFIED`) logged to `PlacementAuditEvent`. | `Must`; Deps: `FR-EMP-002`; AC: Zero bypass paths exist. | `403` + audit event. |
| **`FR-EMP-013`** Employer Re-Verification & Expiry Check | Flag verified employers whose verification exceeds configurable validity (default `24 months`) or whose corporate domain changes for periodic `RL-A06` re-verification. | System / `RL-A06`; scheduled job. | Alert dispatched via `MOD-13`; lapsed employers paused from new drives until renewed. | `Should`; Deps: `MOD-13`; AC: Expiry date tracked on `EmployerVerification`. | `503` retryable background job. |
| **`FR-EMP-014`** Organisation Activity Summary | Provide `RL-A06` with employer-level counts of posted opportunities, drives conducted, offers issued, offers accepted, and joining verification rates. | `RL-A06`, `RL-A11`; verified employer. | Read-only summary computed from verified placement tables. | `Should`; Deps: `FR-OUT-001`; AC: Distinguishes offers issued vs. verified joinings. | `403` unauthorized role. |

### 11.4 Placement & Career Opportunity Management (`FR-PLAC-001`–`FR-PLAC-022`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-PLAC-001`** Career Opportunity Creation | Allow verified `RL-A08`/`RL-A09` or `RL-A05`/`RL-A06` to create a `CareerOpportunity` (`DRAFT`) specifying track (`CAMPUS_PLACEMENT`, `INTERNSHIP`, `ALUMNI_CAREER`, `CAREER_DEVELOPMENT`), title, Schema.org-aligned job description (`SRC-ALU-004`), location, work mode, compensation band (`NUMERIC(14,2)`), and open/close timestamps. | `RL-A08`, `RL-A09`, `RL-A05`, `RL-A06`; `VERIFIED` employer (where employer-hosted). | Opportunity saved (`DRAFT`); `close_at > open_at` enforced. | `Must`; Deps: `FR-EMP-002`; AC: Invalid date window or negative salary rejected (`422`). | `403` unverified employer; `422` validation failure. |
| **`FR-PLAC-002`** Opportunity Eligibility Rule Definition | Attach structured `OpportunityEligibilityRule` records defining allowed `MOD-08` departments, `MOD-03` programmes, graduation years, minimum CGPA/percentage, max active backlogs, and employer-specific constraints. | `RL-A08`/`RL-A09`, `RL-A05`/`RL-A06`; `DRAFT` opportunity. | Rules stored declaratively for automated evaluation (`FR-ELIG-001`). | `Must`; Deps: `MOD-03`, `MOD-08`; AC: Invalid programme/dept ID rejected (`422`). | `422` conflicting min/max thresholds. |
| **`FR-PLAC-003`** Opportunity Verification & Approval | Require `RL-A06` (or `RL-A05` for department-scoped drives) to review and approve a submitted `CareerOpportunity` (`PENDING_APPROVAL -> PUBLISHED` or `REJECTED`) before visibility to students/alumni. | `RL-A05`, `RL-A06`; submitted opportunity. | Approved opportunity enters `PUBLISHED`; `SoD-ALU-02` enforced; optional discovery pointer sent to `MOD-14`. | `Must`; Deps: `FR-PLAC-001`, `MOD-14`; AC: Unapproved opportunity invisible to students (`403`). | `409` invalid state or `SoD-ALU-02` violation. |
| **`FR-PLAC-004`** Opportunity Expiry & Auto-Close | Automatically transition `PUBLISHED` opportunities to `CLOSED_EXPIRED` when `close_at` UTC timestamp elapses, rejecting late applications. | System; scheduled/request-time check. | Late submissions return `409` (`ALU_OPPORTUNITY_EXPIRED`). | `Must`; Deps: `FR-PLAC-003`; AC: Zero applications accepted after `close_at`. | `409` late application attempt logged. |
| **`FR-PLAC-005`** Campus Placement Track Workflow | Execute full end-to-end campus recruitment (`CAMPUS_PLACEMENT`): eligibility check -> application -> drive rounds -> employer decision -> offer -> acceptance -> joining -> verified outcome. | `RL-A01`, `RL-A05`, `RL-A06`, `RL-A09`; approved campus opportunity. | Deterministic 12-stage lifecycle enforced (`Section 14.1`). | `Must`; Deps: `FR-ELIG-001`, `FR-PLAC-003`; AC: Every stage transition audited. | `409` illegal stage jump or ineligible student. |
| **`FR-PLAC-006`** Off-Campus Opportunity Reporting Track | Allow graduating students (`RL-A01`) to report an external off-campus placement offer (`OFF_CAMPUS_REPORTED`) with employer name, role, offer date, and documentary offer letter (`PlacementDocumentReference`). | `RL-A01`; active graduating student. | Record created (`PENDING_VERIFICATION`); cannot count as verified placement until `RL-A05`/`RL-A06` verifies. | `Must`; Deps: `MOD-19`; AC: Clearly tagged `OFF_CAMPUS` and `UNVERIFIED` until signed off. | `422` missing offer document ref; `409` duplicate reported offer. |
| **`FR-PLAC-007`** Internship Opportunity & Outcome Track | Support `INTERNSHIP` opportunities with duration, stipend reference (`NUMERIC(14,2)`), and `InternshipRecord` tracking start date, industry mentor name, completion status, and completion certificate reference. | `RL-A01`, `RL-A05`, `RL-A09`; approved internship. | `InternshipRecord` tracks `ONGOING -> COMPLETED_VERIFIED` or `TERMINATED`. | `Must`; Deps: `FR-PLAC-003`, `MOD-03`; AC: Separate from full-time placement counts. | `422` end date before start date. |
| **`FR-PLAC-008`** Alumni Career Opportunity Track | Allow verified employers or verified alumni to post `ALUMNI_CAREER` roles (experienced hires) discoverable strictly by `VERIFIED` alumni (`RL-A02`) after `RL-A07`/`RL-A06` approval. | `RL-A08`, `RL-A02`, `RL-A07`; verified poster. | Visible to `RL-A02` only; excluded from student campus placement denominators. | `Should`; Deps: `FR-ALUM-003`, `FR-EMP-002`; AC: Students blocked (`403`) from alumni-only jobs. | `403` unverified poster or student caller. |
| **`FR-PLAC-009`** Student Career-Development Track | Support `CAREER_DEVELOPMENT` opportunities (resume clinics, mock interviews, industry talks) linked to `MOD-14` when scheduled as campus events. | `RL-A05`, `RL-A06`, `RL-A01`; approved opportunity. | Participation logged without polluting placement offer metrics. | `Should`; Deps: `MOD-14`; AC: Excluded from job offer & placement denominators. | `422` invalid `mod14_event_id`. |
| **`FR-PLAC-010`** Placement Drive Management | Allow `RL-A05`/`RL-A06` to create and schedule a `PlacementDrive` grouping one or more `CAMPUS_PLACEMENT` opportunities, round sequence (`APTITUDE`, `GD`, `TECHNICAL`, `HR`), mode (`ON_CAMPUS`, `VIRTUAL`, `HYBRID`), and coordinator assignment. | `RL-A05`, `RL-A06`; approved opportunity. | Drive transitions `PLANNED -> OPEN -> IN_PROGRESS -> COMPLETED` or `CANCELLED`. | `Must`; Deps: `FR-PLAC-003`; AC: Cancelled drive notifies all applicants via `MOD-13`. | `409` scheduling drive for unapproved opportunity. |
| **`FR-PLAC-011`** Student Placement Application Submission | Allow an eligible student (`RL-A01`) to submit a `PlacementApplication` with consented CV (`PlacementDocumentReference`) and explicit employer data-sharing consent (`AlumniConsentRecord`). | `RL-A01`; `PUBLISHED` opportunity + `ELIGIBLE` or `EXCEPTION_APPROVED`. | Application created (`SUBMITTED`); `UNIQUE(opportunity_id, student_principal_id)` prevents duplicates. | `Must`; Deps: `FR-ELIG-002`, `MOD-19`; AC: Duplicate application returns `409`. | `403` ineligible; `409` duplicate or expired; `422` missing consent/CV. |
| **`FR-PLAC-012`** Application Validation & Screening | Validate submitted application completeness, active student enrollment (`MOD-01`/`MOD-03`), and institutional multi-offer policy caps (`ORQ-ALU-001`) before advancing `SUBMITTED -> VALIDATED`. | System / `RL-A05`; `SUBMITTED` application. | Validated application made visible to assigned `Employer` recruiters (`RL-A09`). | `Must`; Deps: `FR-PLAC-011`, `MOD-03`; AC: Invalidated application returns clear reason to student. | `409` student already exceeded institutional accepted-offer cap. |
| **`FR-PLAC-013`** Candidate Shortlisting | Allow `RL-A09` or `RL-A05` to transition `VALIDATED` applications to `SHORTLISTED` or `REJECTED`, recording batch shortlist timestamp and optional screening notes. | `RL-A09`, `RL-A05`; `VALIDATED` application. | `ApplicationStage` appended; `MOD-13` alerts shortlisted/rejected candidates. | `Must`; Deps: `FR-PLAC-012`, `MOD-13`; AC: Recruiter can shortlist only own opportunity applicants. | `403` cross-employer shortlist attempt; `409` wrong state. |
| **`FR-PLAC-014`** Assessment & Interview Stage Tracking | Track ordered `ApplicationStage` and `InterviewRecord` entries (`ASSESSMENT_SCHEDULED`, `ASSESSMENT_PASSED`, `INTERVIEW_SCHEDULED`, `INTERVIEW_COMPLETED`) with panel reference, scheduled UTC time, and stage outcome. | `RL-A09`, `RL-A05`; `SHORTLISTED` application. | Complete round-by-round history preserved; schedule alerts sent via `MOD-13`. | `Must`; Deps: `FR-PLAC-013`, `MOD-13`; AC: Cannot skip to offer without passing prior required stages unless admin-overridden with audit. | `409` invalid stage sequence. |
| **`FR-PLAC-015`** Employer Selection Feedback | Allow `RL-A09` to record structured non-discriminatory selection outcomes (`SELECTED`, `WAITLISTED`, `NOT_SELECTED`) and feedback notes per interview round. | `RL-A09`; `INTERVIEW_COMPLETED`. | Feedback stored internally; selection triggers offer issuance eligibility. | `Must`; Deps: `FR-PLAC-014`; AC: Waitlisted candidates can be promoted if offers are declined. | `403` unauthorized recruiter. |
| **`FR-PLAC-016`** Placement Offer Issuance | Allow `RL-A08`/`RL-A09` (or `RL-A06` on behalf of verified employer) to issue a `PlacementOffer` containing role title, compensation summary (`NUMERIC(14,2)`), joining date, response deadline, and offer document reference. | `RL-A08`, `RL-A09`, `RL-A06`; application `SELECTED`. | `PlacementOffer` created (`ISSUED`); application -> `OFFER_ISSUED`; student notified via `MOD-13`. | `Must`; Deps: `FR-PLAC-015`, `MOD-13`; AC: `offer_expiry_at > issued_at` enforced. | `409` issuing duplicate active offer for same application. |
| **`FR-PLAC-017`** Student Offer Acceptance or Rejection | Allow the candidate (`RL-A01`) to record an `OfferDecision` (`ACCEPTED` or `DECLINED`) prior to `offer_expiry_at` with optional reason. | `RL-A01`; `ISSUED` non-expired offer. | Immutable `OfferDecision` recorded; `ACCEPTED` transitions application -> `OFFER_ACCEPTED`; `MOD-13` notifies employer and `RL-A06`. | `Must`; Deps: `FR-PLAC-016`, `MOD-13`; AC: Expired offer cannot be accepted (`409`). | `409` expired offer or conflicting accepted offer exceeding policy cap (`BR-ALU-09`). |
| **`FR-PLAC-018`** Conflicting Offer Policy Enforcement | Enforce configurable institutional multi-offer policy (e.g., max accepted offers per student per cycle, `ORQ-ALU-001`) at offer acceptance time, blocking conflicting acceptances unless `RL-A06` approves an audited exception. | System / `RL-A06`; `FR-PLAC-017`. | Prevents double-booking conflicts; logs policy check result. | `Must`; Deps: `FR-PLAC-017`; AC: Second conflicting acceptance blocked (`409`) by default. | `409` (`ALU_OFFER_CONFLICT`). |
| **`FR-PLAC-019`** Student Application Withdrawal | Allow a student (`RL-A01`) to withdraw a `PlacementApplication` (`SUBMITTED` through `INTERVIEW_SCHEDULED`) prior to offer acceptance with mandatory reason. | `RL-A01`; non-terminal pre-offer application. | Application -> `WITHDRAWN`; recruiter and `RL-A05` notified via `MOD-13`. | `Must`; Deps: `FR-PLAC-011`, `MOD-13`; AC: Withdrawn application cannot receive an offer (`409`). | `409` withdrawal attempted after `OFFER_ACCEPTED` (requires formal renege/dispute workflow). |
| **`FR-PLAC-020`** Employer Cancellation / Offer Revocation | Allow `RL-A08` or `RL-A06` to cancel an opportunity/drive or record an employer-revoked offer (`CANCELLED` / `OFFER_REVOKED`) with mandatory documented reason. | `RL-A08`, `RL-A06`; open opportunity or issued offer. | Affected applications -> `CANCELLED`; student eligibility restored if offer revoked; incident logged in employer history. | `Must`; Deps: `FR-EMP-009`, `MOD-13`; AC: Revoked offer automatically releases student's offer-cap slot. | `403` unauthorized cancellation. |
| **`FR-PLAC-021`** Joining-Status Confirmation | Record candidate joining confirmation (`JOINED`, `DEFERRED`, `NO_SHOW`, `REVOKED`) submitted by `RL-A09` or `RL-A01` with supporting joining letter reference. | `RL-A09`, `RL-A01`, `RL-A06`; `OFFER_ACCEPTED`. | Updates `PlacementOutcome.joining_status` and queues final verification (`FR-OUT-001`). | `Must`; Deps: `FR-PLAC-017`; AC: Unconfirmed joinings stay `OFFER_ACCEPTED_PENDING_JOINING`. | `409` confirming joining on declined/revoked offer. |
| **`FR-PLAC-022`** Opportunity Discovery Pointer to `MOD-14` | Publish non-sensitive public summary pointers of approved `CAMPUS_PLACEMENT`, `INTERNSHIP`, and `CAREER_DEVELOPMENT` postings to `MOD-14` for unified campus discovery without transferring recruitment state. | System; `FR-PLAC-003`. | `MOD-14` displays discovery card deep-linking back to `MOD-16`. | `Should`; Deps: `MOD-14`; AC: Zero applicant or offer data sent to `MOD-14`. | Outbox retry if `MOD-14` unreachable. |

### 11.5 Student Placement Eligibility (`FR-ELIG-001`–`FR-ELIG-012`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-ELIG-001`** Read-Only Academic Profile Fetch (`MOD-03`) | Fetch authoritative student programme, department (`MOD-08`), current semester/graduation status, CGPA/percentage, and active backlog count from `MOD-03` via read-only API. | System; eligibility check triggered. | Ephemeral evaluation snapshot stored in `StudentEligibilityAssessment`; zero local grade table maintained (`BR-ALU-07`). | `Must`; Deps: `MOD-03`, `MOD-08`; AC: `MOD-16` has zero write permissions on `MOD-03`. | `503` if `MOD-03` unavailable; never falls back to student self-entered CGPA. |
| **`FR-ELIG-002`** Automated Rule Evaluation | Evaluate `OpportunityEligibilityRule` against fetched `MOD-03` academic snapshot and institutional placement standing, returning deterministic `ELIGIBLE` or `INELIGIBLE` with rule-by-rule breakdown. | System; `FR-ELIG-001` succeeded. | `StudentEligibilityAssessment` persisted with `evaluated_at`, rule snapshot hash, and pass/fail reasons. | `Must`; Deps: `FR-ELIG-001`, `FR-PLAC-002`; AC: Exact failing rule(s) returned to student. | `422` missing mandatory academic fields in `MOD-03`. |
| **`FR-ELIG-003`** Programme & Department Matching | Enforce that only students enrolled in programmes and departments explicitly listed in `OpportunityEligibilityRule` pass scope checks. | System; `FR-ELIG-002`. | Out-of-scope students marked `INELIGIBLE` (`REASON_PROGRAMME_MISMATCH`). | `Must`; Deps: `MOD-03`, `MOD-08`; AC: Cross-department unauthorized apply blocked (`403`). | `422` invalid `org_unit_id`. |
| **`FR-ELIG-004`** Graduation & Semester Status Gate | Verify student is in an eligible graduating cohort or permitted internship semester per `MOD-03` academic status (`ACTIVE`, `FINAL_YEAR`, `GRADUATING`). | System; `FR-ELIG-002`. | Suspended/rusticated/dropped students (`MOD-03`/`MOD-01`) marked `INELIGIBLE`. | `Must`; Deps: `MOD-01`, `MOD-03`; AC: Inactive student blocked from applying. | `403` inactive enrollment. |
| **`FR-ELIG-005`** Academic Threshold Evaluation | Compare `MOD-03` CGPA/percentage and active backlog count against `OpportunityEligibilityRule` thresholds using exact `NUMERIC(5,2)` comparison (zero float rounding errors). | System; `FR-ELIG-002`. | Deterministic pass/fail recorded. | `Must`; Deps: `MOD-03`; AC: `6.99 < 7.00` strictly evaluates `INELIGIBLE`. | `422` unparseable threshold. |
| **`FR-ELIG-006`** Employer-Specific Condition Evaluation | Evaluate non-academic employer conditions (e.g., valid work authorization flag where applicable, mandatory skill tags, branch specialization) while prohibiting discriminatory criteria. | System; `FR-ELIG-002`. | Employer conditions checked alongside academic rules. | `Should`; Deps: `FR-PLAC-002`; AC: Protected-attribute filters blocked by policy schema. | `422` disallowed/discriminatory rule key rejected. |
| **`FR-ELIG-007`** Student Placement Registration & Policy Opt-In | Require students to register for the placement cycle and sign institutional placement code-of-conduct consent before applying to `CAMPUS_PLACEMENT` drives. | `RL-A01`; active eligible student. | Placement cycle registration status -> `REGISTERED`. | `Must`; Deps: `MOD-01`, `MOD-03`; AC: Unregistered student prompted to register (`403`). | `409` duplicate registration for same cycle. |
| **`FR-ELIG-008`** Manual Eligibility Exception Request | Allow an `INELIGIBLE` student (e.g., pending `MOD-04` revaluation or employer-waived criteria) to submit a documented exception request to `RL-A05`/`RL-A06`. | `RL-A01`; existing `INELIGIBLE` assessment. | Assessment -> `EXCEPTION_PENDING` with documentary reason ref. | `Must`; Deps: `FR-ELIG-002`; AC: Cannot bypass into `SUBMITTED` while pending. | `409` duplicate open exception request. |
| **`FR-ELIG-009`** Exception Approval & `SoD-ALU-03` | Allow `RL-A06` (or `RL-A05` with employer concurrence) to approve (`EXCEPTION_APPROVED`) or reject (`EXCEPTION_REJECTED`) an eligibility exception with mandatory written justification. | `RL-A06`, `RL-A05`; `EXCEPTION_PENDING`. | Approver ID, rationale, and expiry timestamp logged; `SoD-ALU-03` prevents student self-approval. | `Must`; Deps: `FR-ELIG-008`; AC: Never alters underlying `MOD-03` academic values. | `422` empty justification; `403` unauthorized approver. |
| **`FR-ELIG-010`** Eligibility Re-Evaluation on Academic Update | Support re-running `StudentEligibilityAssessment` when `MOD-03` publishes updated semester results before application deadline, preserving prior assessments immutably. | System / `RL-A01`; `MOD-03` result update. | New versioned assessment row inserted; old row retained for audit. | `Should`; Deps: `MOD-03`; AC: Full evaluation history preserved. | `503` if `MOD-03` unreachable. |
| **`FR-ELIG-011`** Placement Debarment / Disciplinary Hold | Allow `RL-A06` / `RL-A11` to place a temporary placement eligibility hold (e.g., confirmed policy violation) with documented governance reference (`MOD-17`) and appeal expiry date. | `RL-A06`, `RL-A11`; governance ref. | Student blocked from new campus applications during active hold; notified via `MOD-13`. | `Should`; Deps: `MOD-17`, `MOD-13`; AC: Expired hold automatically lifts. | `422` missing governance reason. |
| **`FR-ELIG-012`** Eligibility Decision Audit Trail | Record every automated assessment, rule snapshot, exception request, and approval decision in `PlacementAuditEvent` (`MOD-19`). | System; all eligibility actions. | Immutable audit trail verifiable by `RL-A13` (Auditor). | `Must`; Deps: `MOD-19`; AC: 100% of exceptions traceable to approver and rationale. | Audit write failure rolls back transaction. |

### 11.6 Placement Outcomes, Contributions & Reporting (`FR-OUT-001`–`FR-OUT-014`)

| ID & Title | Description & Expected Behaviour | Actor & Preconditions | Postconditions & Business Rules | Priority, Deps & Acceptance | Exception / Failure Behaviour |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`FR-OUT-001`** Placement Outcome Creation & Verification | Create a `PlacementOutcome` linked to an accepted campus or reported off-campus offer; require independent `RL-A06`/`RL-A05` verification (`UNVERIFIED -> VERIFIED`) with documentary offer/joining proof (`SoD-ALU-04`). | `RL-A06`, `RL-A05`; `OFFER_ACCEPTED` or off-campus report. | Verified outcome marked `verification_status = VERIFIED`, eligible for official `MOD-18` placement statistics. | `Must`; Deps: `FR-PLAC-017`, `FR-PLAC-021`; AC: Self-reported outcomes never included in verified rate. | `422` missing documentary proof; `409` `SoD-ALU-04` violation. |
| **`FR-OUT-002`** Internship Outcome Verification | Verify `InternshipRecord` completion (`ONGOING -> COMPLETED_VERIFIED`) upon upload of completion certificate reference and `RL-A05` review. | `RL-A05`; `ONGOING` internship. | Verified internship counted in `MET-ALU-08` (never mixed with full-time job placements). | `Must`; Deps: `FR-PLAC-007`; AC: Separate metric bucket from `MET-ALU-07`. | `422` missing certificate ref. |
| **`FR-OUT-003`** Disputed Placement Outcome Filing | Allow a student (`RL-A01`), employer (`RL-A08`), or coordinator (`RL-A05`) to file a `PlacementDispute` (e.g., offer rescinded, wrong CTC, duplicate credit, joining dispute) with evidence references. | `RL-A01`, `RL-A08`, `RL-A05`; existing offer/outcome. | `PlacementDispute` created (`OPEN`); linked `PlacementOutcome` temporarily flagged `DISPUTED` and excluded from verified stats. | `Must`; Deps: `FR-OUT-001`; AC: Disputed outcome automatically excluded from verified counts until resolved. | `409` duplicate open dispute on same outcome. |
| **`FR-OUT-004`** Disputed Outcome Investigation & Resolution | Allow `RL-A06` or `RL-A11` (independent of original verifier, `SoD-ALU-04`) to investigate and resolve a `PlacementDispute` (`UPHELD_CORRECTED`, `DISMISSED_CONFIRMED`, `OUTCOME_VOIDED`) with mandatory rationale. | `RL-A06`, `RL-A11`; `OPEN` dispute. | `PlacementOutcome` updated or voided; all parties notified via `MOD-13`; audit logged. | `Must`; Deps: `FR-OUT-003`, `MOD-13`; AC: Immutable dispute resolution record kept. | `409` `SoD-ALU-04` conflict; `422` missing resolution rationale. |
| **`FR-OUT-005`** Alumni Non-Financial Contribution Recording | Record `AlumniContributionReference` for non-financial support (`MENTORSHIP`, `GUEST_LECTURE`, `VOLUNTEERING`, `INTERNSHIP_HOSTING`, `CURRICULUM_ADVISORY`) linked to `AlumniEngagementRecord`. | `RL-A02`, `RL-A07`; verified alumni. | Contribution saved (`PENDING_VERIFICATION` -> `VERIFIED`). | `Must`; Deps: `FR-ALUM-014`; AC: Verified contribution triggers formal acknowledgement. | `422` invalid contribution category. |
| **`FR-OUT-006`** Alumni Donation & Pledge Reference (`MOD-05`) | Store strictly read-only `AlumniContributionReference` (`CATEGORY = DONATION_REF` or `PLEDGE_REF`) holding `mod05_receipt_ref_id` / `mod05_pledge_ref_id` without processing payments or storing bank/card details. | `RL-A07` / `MOD-05` sync; valid `MOD-05` reference. | Reference linked to alumnus profile; `MOD-05` remains sole financial ledger (`BR-ALU-12`). | `Must`; Deps: `MOD-05`; AC: Banking/payment fields rejected (`422`). | `422` invalid `MOD-05` ref or prohibited financial field. |
| **`FR-OUT-007`** Contribution Verification & Acknowledgement | Allow `RL-A07` to verify non-financial contributions (or consume `MOD-05` verified status for donations) and issue an acknowledgement notification via `MOD-13`. | `RL-A07`; pending contribution ref. | Status -> `VERIFIED`; acknowledgement reference ID and timestamp recorded. | `Must`; Deps: `FR-OUT-005`, `MOD-13`; AC: Unverified pledge never acknowledged as completed donation. | `409` already verified/voided. |
| **`FR-OUT-008`** Department-Wise Placement Outcome Rollup | Compute department-scoped (`MOD-08`) placement counts (registered, eligible, applied, shortlisted, offers, accepted, verified placed) for an academic cycle. | `RL-A05`, `RL-A06`, `RL-A10`, `MOD-18`; cycle ID. | Exact numerator/denominator breakdown returned (`MET-ALU-01`–`10`). | `Must`; Deps: `MOD-08`, `FR-OUT-001`; AC: Excludes `UNVERIFIED`/`DISPUTED` from verified totals. | `403` dept coordinator accessing another department. |
| **`FR-OUT-009`** Programme-Wise Placement Outcome Rollup | Compute programme-level (`MOD-03`) placement outcomes, median/range compensation (only when cohort `>= 5` verified records to protect privacy), and sector distribution. | `RL-A06`, `RL-A10`, `RL-A11`, `MOD-18`; cycle ID. | Privacy-suppressed aggregates returned. | `Must`; Deps: `MOD-03`, `FR-OUT-001`; AC: Compensation suppressed when `n < 5` (`BR-ALU-14`). | `422` invalid programme ID. |
| **`FR-OUT-010`** Graduation-Year Longitudinal Comparison | Generate multi-year comparison snapshots across graduation cohorts (`year_from`..`year_to`) using consistent verified-outcome definitions. | `RL-A06`, `RL-A11`, `MOD-18`; valid year range. | Comparable year-over-year `PlacementMetricSnapshot` rows returned. | `Should`; Deps: `FR-OUT-001`, `MOD-18`; AC: Same formula applied across all years. | `422` invalid year range. |
| **`FR-OUT-011`** Placement Process Completion Rate Metric | Compute end-to-end funnel conversion and completion metrics (submitted -> shortlisted -> interviewed -> offered -> accepted -> verified joined) per drive and cycle. | `RL-A06`, `MOD-18`; cycle/drive ID. | Funnel metrics exported with explicit denominator counts. | `Should`; Deps: `FR-PLAC-011`–`021`; AC: Cancelled drives excluded from active funnel denominator. | `200` zero-safe division (`NULLIF`). |
| **`FR-OUT-012`** Analytics Snapshot Export to `MOD-18` | Publish scheduled, de-identified, verification-tagged `PlacementMetricSnapshot` feeds to `MOD-18` (Central Analytics) without exporting student/alumni PII or raw CVs. | System / `MOD-18` service; scheduled job. | `MOD-18` ingests verified metrics with `verification_level` tag. | `Must`; Deps: `MOD-18`; AC: Zero PII fields present in `MOD-18` payload. | Outbox retry + ops alert on failure. |
| **`FR-OUT-013`** Controlled Report Export (`CSV`/`JSON`) | Allow `RL-A06`, `RL-A07`, and `RL-A11` to export authorized aggregate or scoped operational reports with mandatory audit logging and PII masking by default. | `RL-A06`, `RL-A07`, `RL-A11`; valid scope. | Export job logged (`REPORT_EXPORTED`) with actor, filters, and row count. | `Must`; Deps: `MOD-19`; AC: `RL-A01`, `RL-A02`, `RL-A09` denied bulk exports (`403`). | `403` unauthorized bulk export; `429` export rate limit. |
| **`FR-OUT-014`** Verified vs. Unverified Disclosure Tagging | Tag every outcome API response and report with explicit `verification_status` (`VERIFIED`, `SELF_REPORTED`, `DISPUTED`, `VOIDED`) so incomplete data is never misread as official statistics. | System; all outcome/reporting APIs. | Mandatory `verification_level` field in every payload. | `Must`; Deps: `FR-OUT-001`; AC: Automated contract test verifies presence of tag. | N/A (structural schema invariant). |

## 12. Business Rules

| Rule ID | Business Rule Statement |
| :--- | :--- |
| `BR-ALU-01` | **No Assumed Legacy Match:** Alumni onboarding must support both `MOD-01`-matched graduates and unmatched legacy graduates via manual documentary verification (`FR-ALUM-002`, `FR-ALUM-003`). |
| `BR-ALU-02` | **Default-Private Personal Data:** Personal email, phone, residential address, and CVs are private by default and never searchable or exposed without explicit, revocable consent (`SRC-ALU-007`). |
| `BR-ALU-03` | **Verified-Only Networking & Mentoring:** Only `VERIFIED` alumni may join networking groups, send connection requests, or register as alumni mentors. |
| `BR-ALU-04` | **Mentor Capacity Guard:** Active mentees per mentor must never exceed `MentorProfile.max_active_mentees` (`1`–`10`), enforced atomically at assignment time. |
| `BR-ALU-05` | **Verified-Only Employer Access:** Unverified, rejected, suspended, or blacklisted employers are strictly blocked from posting opportunities, creating drives, or viewing applicant records. |
| `BR-ALU-06` | **Consent-Scoped Recruiter Visibility:** Recruiters may inspect student profiles and CVs solely for candidates who explicitly applied to their own approved opportunities. |
| `BR-ALU-07` | **Zero Academic Record Duplication:** `MOD-03` is the sole authority for student academic records; `MOD-16` reads snapshots for eligibility and never modifies marks, CGPA, or graduation status. |
| `BR-ALU-08` | **Single Active Application per Opportunity:** A student may hold at most one active `PlacementApplication` per `CareerOpportunity`. |
| `BR-ALU-09` | **Configurable Multi-Offer Cap:** Conflicting offer acceptances exceeding the institutional cycle cap (`ORQ-ALU-001`) are blocked unless an audited `RL-A06` exception is recorded. |
| `BR-ALU-10` | **Strict Track Segregation:** `ALUMNI_CAREER`, `INTERNSHIP`, and `CAREER_DEVELOPMENT` records are strictly segregated from graduating-batch full-time `CAMPUS_PLACEMENT` statistics. |
| `BR-ALU-11` | **Verified-Only Official Placement Counts:** Unverified self-reported offers and `DISPUTED` outcomes are excluded from official verified placement rates until independently verified (`FR-OUT-001`). |
| `BR-ALU-12` | **Strict Financial Boundary (`MOD-05`):** `MOD-16` never processes payments, stores banking details, or posts accounting entries for donations or employer fees. |
| `BR-ALU-13` | **Event & Notification Delegation (`MOD-14`, `MOD-13`):** `MOD-16` references `MOD-14` for event logistics and emits events to `MOD-13` for all messaging. |
| `BR-ALU-14` | **Small-Cohort Privacy Suppression:** Compensation/salary aggregates are suppressed whenever a department/programme cohort has fewer than `5` verified records (`n < 5`). |
| `BR-ALU-15` | **Least-Privilege System Administration:** `RL-A12` (System Administrator) has zero default read access to personal CVs, identity documents, or private mentorship notes. |
| `BR-ALU-16` | **Immutable Historical Credit:** Completed placements, verified alumni histories, and resolved disputes are never hard-deleted; lifecycle archival and DPDP anonymization preserve audit integrity. |

## 13. User Roles and Permission Matrix

### 13.1 Role Definitions & Permission Matrix (`RL-A01`–`RL-A13`)

Legend: `Own` = Own records only; `Dept` = Assigned `MOD-08` department; `Emp` = Own `employer_id` only; `All` = Institution-wide within scope; `Agg` = Aggregated/De-identified only; `Meta` = Metadata/Audit only; `—` = Denied.

| Role ID | Role Name | Read | Create | Update | Approval | Export | Restricted Actions | Data Visibility Boundaries |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-A01` | **Student** | Own apps, public opps, consented directory/mentors | Apps, mentor reqs, off-campus reports, disputes | Own drafts, offer decisions, CV uploads | Offer accept/decline (own) | Own data (DPDP) | Cannot view other students, alter eligibility, or approve opps | Own records + public/consented metadata only |
| `RL-A02` | **Alumni** | Own profile, consented directory, alumni jobs | Profile, consents, connections, contributions | Own professional profile & privacy prefs | Contact-share requests (own) | Own data (DPDP) | Cannot edit verified degree or view student placement apps | Own records + consented directory fields |
| `RL-A03` | **Alumni Mentor** | Inherits `RL-A02` + assigned mentees | Mentor profile, sessions, feedback | Own mentor availability & sessions | Mentorship requests (own) | Own data (DPDP) | Cannot view non-assigned students or placement grades | Assigned mentorship pairs only |
| `RL-A04` | **Faculty Mentor** | Assigned mentees (`MOD-07` link) + public | Faculty mentor ref, sessions, feedback | Own availability & sessions | Mentorship requests (own) | — | Cannot edit `MOD-03` grades via `MOD-16` | Assigned mentees only |
| `RL-A05` | **Dept Placement Coordinator** | Dept students, opps, drives, outcomes | Dept drives, shortlists, outcome verifs | Dept drive schedules & verification notes | Dept opps, exceptions (co-sign), dept outcomes | Dept operational (audited) | Cannot approve central employers or cross-dept records | Assigned `MOD-08` department only |
| `RL-A06` | **Central Placement Officer** | All employers, opps, drives, apps, outcomes | Drives, offers (on behalf), holds, resolutions | Employer status, opp approvals, disputes | Employers, opps, exceptions, offers/outcomes, disputes | Institution placement reports (audited) | Cannot edit `MOD-03` grades or `MOD-05` ledgers | All placement records; non-private mentorship meta |
| `RL-A07` | **Alumni Relations Officer** | All alumni profiles, groups, mentors, contribs | Groups, event refs, contribution verifs | Alumni verification, dedup merges, groups | Alumni verification, mentor activation, contribs | Institution alumni reports (audited) | Cannot view private mentorship session notes unless escalated | All alumni/mentorship admin metadata |
| `RL-A08` | **Employer Administrator** | Own org, own opps, own consented applicants | Org profile, recruiter accounts, opps, offers | Own org profile, recruiter revocation | — (University approves opps) | Own applicant list (consented) | Cannot browse unapplied students or other employers | Strictly own `employer_id` + applied candidates |
| `RL-A09` | **Employer Recruiter** | Assigned opps & consented applicants | Shortlists, interviews, feedback, offers | Assigned stage outcomes | — | Own drive shortlist (consented) | Cannot manage org profile/recruiters or view non-applicants | Strictly assigned opps under own `employer_id` |
| `RL-A10` | **Department Administrator** | Dept alumni & placement summaries | Dept alumni associations | Dept association metadata | — | Dept aggregate summaries | Cannot alter individual placement outcomes or CVs | Assigned `MOD-08` department aggregates |
| `RL-A11` | **University Administrator** | Institution-wide summaries, disputes, holds | Policy configs, governance holds | Dispute escalation decisions | Blacklisting, policy overrides, dispute appeals | Institution aggregates (`MOD-18`) | Cannot directly edit raw student CVs or `MOD-03` grades | Governance & aggregate scope |
| `RL-A12` | **System Administrator** | System health, config, schema status | System configs, integration endpoints | Technical configs only | — | — | **Explicitly denied** default access to personal CVs, ID docs, private contacts, & mentorship notes (`BR-ALU-15`) | Technical/system metadata only |
| `RL-A13` | **Auditor** | Read-only `PlacementAuditEvent` & compliance logs | — | — | — | Audit trail export (signed) | Strictly read-only; zero business-record mutation | Audit logs & verification metadata |

### 13.2 Separation of Duties (`SoD-ALU-01`–`SoD-ALU-05`)

| SoD ID | Control Rule | Technical Enforcement |
| :--- | :--- | :--- |
| `SoD-ALU-01` | **Alumni Self-Verification Prohibited:** An `RL-A07` officer cannot verify or merge their own `AlumniProfile`. | Guard comparing `actor_principal_id <> AlumniProfile.principal_id`. |
| `SoD-ALU-02` | **Employer / Opportunity Approval Separation:** An employer actor (`RL-A08`/`RL-A09`) can never self-verify their `Employer` record or self-publish a `CareerOpportunity`; requires `RL-A06`/`RL-A05`. | Role gate + tenant isolation check. |
| `SoD-ALU-03` | **Eligibility Exception Independence:** No student may approve their own eligibility exception, and no exception may mutate `MOD-03` academic source fields. | Role gate (`RL-A05`/`RL-A06`) + read-only `MOD-03` adapter. |
| `SoD-ALU-04` | **Outcome Verification & Dispute Independence:** Students/recruiters cannot self-verify a `PlacementOutcome` to `VERIFIED`, and a `PlacementDispute` must be resolved by an officer other than the original contested verifier. | Guard comparing `dispute.resolved_by <> outcome.verified_by`. |
| `SoD-ALU-05` | **Admin Privacy Separation:** `RL-A12` (System Administrator) cannot mint pre-signed document URLs for CVs, offer letters, or alumni ID proofs without a break-glass `MOD-19` dual-approval ticket. | `MOD-19` vault policy denying `RL-A12` default `OBJECT_READ`. |

## 14. Workflows and State Machines

### 14.1 Placement Application Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> ELIGIBILITY_CHECKED
    ELIGIBILITY_CHECKED --> SUBMITTED : Eligible & Consent Given
    ELIGIBILITY_CHECKED --> REJECTED : Ineligible (No Exception)

    SUBMITTED --> VALIDATED : Policy & Enrollment Valid
    SUBMITTED --> WITHDRAWN : Student Withdraws
    SUBMITTED --> CANCELLED : Drive/Opp Cancelled

    VALIDATED --> SHORTLISTED : Recruiter Shortlists
    VALIDATED --> REJECTED : Not Shortlisted
    VALIDATED --> WITHDRAWN : Student Withdraws
    VALIDATED --> CANCELLED : Drive Cancelled

    SHORTLISTED --> ASSESSMENT_STAGE : Schedule Assessment
    SHORTLISTED --> INTERVIEW_STAGE : Direct to Interview
    SHORTLISTED --> WITHDRAWN : Student Withdraws
    SHORTLISTED --> CANCELLED : Drive Cancelled

    ASSESSMENT_STAGE --> INTERVIEW_STAGE : Passed Assessment
    ASSESSMENT_STAGE --> REJECTED : Failed Assessment
    ASSESSMENT_STAGE --> WITHDRAWN : Student Withdraws

    INTERVIEW_STAGE --> OFFER_ISSUED : Employer Selects & Issues Offer
    INTERVIEW_STAGE --> REJECTED : Not Selected
    INTERVIEW_STAGE --> WITHDRAWN : Student Withdraws

    OFFER_ISSUED --> OFFER_ACCEPTED : Student Accepts Before Expiry
    OFFER_ISSUED --> OFFER_DECLINED : Student Declines
    OFFER_ISSUED --> EXPIRED : Offer Deadline Lapsed
    OFFER_ISSUED --> CANCELLED : Employer Revokes Offer

    OFFER_ACCEPTED --> JOINING_CONFIRMED : Joining Confirmed
    OFFER_ACCEPTED --> DISPUTED : Reneged / Revoked / Disputed

    JOINING_CONFIRMED --> OUTCOME_VERIFIED : Officer Verifies Outcome
    JOINING_CONFIRMED --> DISPUTED : Verification Disputed

    DISPUTED --> OUTCOME_VERIFIED : Dispute Resolved (Confirmed)
    DISPUTED --> CANCELLED : Dispute Resolved (Voided)

    OUTCOME_VERIFIED --> [*]
    OFFER_DECLINED --> [*]
    EXPIRED --> [*]
    REJECTED --> [*]
    WITHDRAWN --> [*]
    CANCELLED --> [*]
```

### 14.2 Alumni Onboarding & Identity Verification Flowchart

```mermaid
flowchart TD
    A["Graduate Submits AlumniProfile"] --> B["Run Duplicate Check (Email / PRN / Name+Year)"]
    B -->|Exact Duplicate| C["Block 409 & Prompt Recovery / Merge"]
    B -->|No Exact Duplicate| D{"MOD-01 / MOD-03 PRN Match?"}
    D -->|Auto-Matched| E["Link AlumniAcademicReference (AUTO_MATCHED)"]
    D -->|Unmatched Legacy| F["Upload Proof to MOD-19 Vault -> Manual Queue"]
    E --> G["RL-A07 Final Verification Check"]
    F --> G
    G -->|Approved| H["Set Status VERIFIED + Apply Default-Private Consents"]
    G -->|Rejected| I["Set Status REJECTED + Notify via MOD-13"]
    H --> J["Unlock Consented Directory, Groups & Mentorship"]
```

### 14.3 Mentorship Matching & Assignment Sequence Diagram

```mermaid
sequenceDiagram
    actor STU as Student (RL-A01)
    participant API as MOD-16 Mentorship Service
    actor MEN as Mentor (RL-A03/04)
    actor ARO as Alumni Officer (RL-A07)
    participant MOD13 as MOD-13 Notifications

    STU->>API: POST /api/v1/mentorship/applications (goal, mentor_id)
    API->>API: Check active app cap & mentor open slots
    API->>MOD13: Notify Mentor of new mentorship request
    API-->>STU: 201 Created (SUBMITTED)
    MEN->>API: POST /api/v1/mentorship/applications/{id}/decision (ACCEPT)
    API->>MOD13: Notify ARO for confirmation (if configured)
    ARO->>API: POST /api/v1/mentorship/assignments (confirm)
    API->>API: Atomic capacity check & increment active_mentees_count
    API->>MOD13: Notify Student & Mentor (ACTIVE assignment)
    API-->>ARO: 201 Created (MentorshipAssignment)
```

### 14.4 Detailed Workflow Catalog (`26` Workflows: `WF-ALU-01`–`WF-ALU-26`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Sequential Steps & State Changes | Exceptions, Audit Events & Completion |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `WF-ALU-01` | **Alumni Onboarding** | Graduate initiates registration; valid auth token. | `RL-A02` / Graduating `RL-A01` | 1. Submit profile + academic details + default-private consents. 2. Run duplicate check. 3. Attempt `MOD-03` auto-match. 4. Save `AlumniProfile` (`PENDING_VERIFICATION`). | Fails `409` duplicate; Audit: `ALUMNI_REGISTERED`; Complete when queued for verification. |
| `WF-ALU-02` | **Alumni Identity Verification** | Profile in `PENDING_VERIFICATION`. | `RL-A07` | 1. Inspect `MOD-03` match or legacy proof (`MOD-19` vault). 2. Enforce `SoD-ALU-01`. 3. Insert `AlumniVerification` (`VERIFIED`/`REJECTED`). 4. Notify alumnus via `MOD-13`. | Fails `422` missing rejection reason; Audit: `ALUMNI_VERIFIED`; Complete when status finalized. |
| `WF-ALU-03` | **Alumni Profile Update** | Verified alumnus edits profile/privacy settings. | `RL-A02` | 1. Validate ETag and immutability of verified degree fields. 2. Update `AlumniProfessionalProfile` / `AlumniPrivacyPreference` / `AlumniConsentRecord`. 3. Refresh directory visibility. | Fails `403` degree edit; Audit: `ALUMNI_UPDATED`; Complete when persisted. |
| `WF-ALU-04` | **Alumni Directory Search** | Authenticated user searches directory. | `RL-A01`, `RL-A02`, `RL-A05`–`RL-A07` | 1. Validate caller role & rate limit. 2. Query `VERIFIED` profiles with `DIRECTORY_LISTING = true`. 3. Apply field-level `AlumniPrivacyPreference` serializer mask. | Fails `403` unverified employer; Audit: `DIRECTORY_SEARCHED`; Complete with masked page. |
| `WF-ALU-05` | **Alumni Contact Request** | User requests to contact a directory alumnus. | `RL-A01`, `RL-A02` | 1. Check recipient opt-in. 2. Create `AlumniConnectionRequest` (`CONTACT_PENDING`) & notify recipient via `MOD-13`. 3. On recipient approval, release only consented channel. | Fails `403` opted-out/blocked; Audit: `CONTACT_REQUESTED`, `CONTACT_SHARED`; Complete on response. |
| `WF-ALU-06` | **Mentor Registration** | Verified alumnus or `MOD-07` faculty applies to mentor. | `RL-A02`/`RL-A04`, `RL-A07` | 1. Submit expertise, languages, `max_active_mentees` (`1`–`10`). 2. Persist `MentorProfile` (`PENDING_APPROVAL`). 3. `RL-A07` approves -> `ACTIVE`. | Fails `403` unverified alumni; Audit: `MENTOR_REGISTERED`, `MENTOR_APPROVED`; Complete when `ACTIVE`. |
| `WF-ALU-07` | **Mentorship Application** | Student applies for mentorship. | `RL-A01` | 1. Verify active `MOD-01` student & max concurrent app cap. 2. Check mentor `available_slots > 0`. 3. Create `MentorshipApplication` (`SUBMITTED`) & notify via `MOD-13`. | Fails `409` cap exceeded; Audit: `MENTORSHIP_APPLIED`; Complete when `SUBMITTED`. |
| `WF-ALU-08` | **Mentor Matching** | Coordinator runs matching for open applications. | `RL-A07`, `RL-A05` | 1. Read student programme/dept (`MOD-03`/`MOD-08`) and career goals. 2. Score `ACTIVE` mentors with open capacity. 3. Return ranked candidates with match factors. | Empty list if no capacity; Audit: `MENTOR_MATCH_RUN`; Complete when shortlist returned. |
| `WF-ALU-09` | **Mentorship Assignment** | Mentor accepts application; coordinator confirms. | `RL-A03`/`RL-A04`, `RL-A07` | 1. Atomic check `active_mentees_count < max_active_mentees`. 2. Create `MentorshipAssignment` (`ACTIVE`) & increment mentor count. 3. Notify pair via `MOD-13`. | Fails `409` concurrent capacity full; Audit: `MENTORSHIP_ASSIGNED`; Complete when `ACTIVE`. |
| `WF-ALU-10` | **Mentorship Completion** | Assignment concludes or terminates early. | `RL-A03`, `RL-A04`, `RL-A01`, `RL-A07` | 1. Transition `ACTIVE -> COMPLETED` (or `TERMINATED_EARLY`). 2. Decrement mentor `active_mentees_count`. 3. Collect `MentorshipFeedback` and log `AlumniEngagementRecord`. | Fails `409` duplicate feedback; Audit: `MENTORSHIP_COMPLETED`; Complete when closed & logged. |
| `WF-ALU-11` | **Alumni Event Participation Integration** | Alumni reunion/event scheduled in `MOD-14`. | `RL-A07`, `MOD-14`, `RL-A02` | 1. Link `mod14_event_id` to alumni group/dept. 2. Dispatch invitations via `MOD-13` (opted-in only). 3. Consume `MOD-14` attendance webhook -> append `AlumniEngagementRecord`. | Fails `422` invalid `mod14_event_id`; Audit: `ALUMNI_EVENT_SYNCED`; Complete on engagement log. |
| `WF-ALU-12` | **Employer Registration** | External company registers for campus hiring. | `RL-A08` | 1. Submit legal name, ISIC/NIC code, corporate domain, docs (`MOD-19` vault). 2. Check duplicate legal ID. 3. Persist `Employer` (`PENDING_VERIFICATION`). | Fails `409` duplicate org; Audit: `EMPLOYER_REGISTERED`; Complete in pending queue. |
| `WF-ALU-13` | **Employer Verification** | Employer awaits verification. | `RL-A06` | 1. Inspect documentary proof & corporate domain. 2. Enforce `SoD-ALU-02`. 3. Record `EmployerVerification` (`VERIFIED`/`REJECTED`) & provision `RL-A08`/`RL-A09` via `MOD-19`. | Fails `422` missing proof; Audit: `EMPLOYER_VERIFIED`; Complete when employer active. |
| `WF-ALU-14` | **Job Opportunity Submission** | Verified employer or coordinator drafts opportunity. | `RL-A08`, `RL-A09`, `RL-A05` | 1. Confirm `Employer` is `VERIFIED` & not suspended. 2. Enter track, Schema.org job fields, dates, and `OpportunityEligibilityRule`. 3. Submit (`DRAFT -> PENDING_APPROVAL`). | Fails `403` unverified employer; Audit: `OPPORTUNITY_SUBMITTED`; Complete in approval queue. |
| `WF-ALU-15` | **Opportunity Approval** | Opportunity in `PENDING_APPROVAL`. | `RL-A06`, `RL-A05` | 1. Validate non-discriminatory eligibility rules & dates. 2. Transition `PENDING_APPROVAL -> PUBLISHED` (or `REJECTED`). 3. Emit discovery pointer to `MOD-14` & alerts via `MOD-13`. | Fails `409` `SoD-ALU-02`; Audit: `OPPORTUNITY_APPROVED`; Complete when visible to target group. |
| `WF-ALU-16` | **Student Eligibility Assessment** | Student opens opportunity or initiates apply. | System, `RL-A01`, `MOD-03` | 1. Fetch read-only `MOD-03` academic snapshot. 2. Evaluate `OpportunityEligibilityRule` with `NUMERIC` precision. 3. Persist `StudentEligibilityAssessment` (`ELIGIBLE`/`INELIGIBLE`). | Fails `503` if `MOD-03` down; Audit: `ELIGIBILITY_EVALUATED`; Complete with rule breakdown. |
| `WF-ALU-17` | **Placement Application** | Eligible student applies before `close_at`. | `RL-A01` | 1. Verify `ELIGIBLE` (or `EXCEPTION_APPROVED`), active cycle registration, CV doc ref, and explicit employer sharing consent. 2. Create `PlacementApplication` (`SUBMITTED -> VALIDATED`). | Fails `409` duplicate/expired; Audit: `APPLICATION_SUBMITTED`; Complete when visible to recruiter. |
| `WF-ALU-18` | **Candidate Shortlisting** | Applications validated for drive/opportunity. | `RL-A09`, `RL-A05` | 1. Verify recruiter tenant ownership (`employer_id`). 2. Transition selected apps `VALIDATED -> SHORTLISTED` and others -> `REJECTED`. 3. Notify via `MOD-13`. | Fails `403` cross-employer; Audit: `CANDIDATE_SHORTLISTED`; Complete when stage recorded. |
| `WF-ALU-19` | **Interview-Stage Progression** | Candidates shortlisted for drive rounds. | `RL-A09`, `RL-A05` | 1. Schedule `Assessment` / `InterviewRecord` rounds (`MOD-13` invites). 2. Record round outcomes (`PASSED`/`FAILED`/`WAITLISTED`). 3. Advance passing candidates to `SELECTED`. | Fails `409` invalid stage jump; Audit: `INTERVIEW_PROGRESSED`; Complete on final selection. |
| `WF-ALU-20` | **Offer Issuance** | Candidate reaches `SELECTED`. | `RL-A08`, `RL-A09`, `RL-A06` | 1. Upload offer letter ref (`MOD-19` vault), CTC (`NUMERIC(14,2)`), joining date, and expiry. 2. Create `PlacementOffer` (`ISSUED`) & transition app -> `OFFER_ISSUED`. 3. Notify via `MOD-13`. | Fails `409` duplicate offer; Audit: `OFFER_ISSUED`; Complete awaiting student decision. |
| `WF-ALU-21` | **Offer Acceptance or Rejection** | Student responds to non-expired `ISSUED` offer. | `RL-A01`, `RL-A06` | 1. Check `now < offer_expiry_at` and institutional multi-offer cap (`BR-ALU-09`). 2. Record immutable `OfferDecision` (`ACCEPTED`/`DECLINED`). 3. Notify employer & `RL-A06` via `MOD-13`. | Fails `409` expired or cap conflict; Audit: `OFFER_DECIDED`; Complete on decision persistence. |
| `WF-ALU-22` | **Placement Outcome Verification** | Offer accepted & joining confirmed (or off-campus reported). | `RL-A06`, `RL-A05` | 1. Inspect joining/offer documentary proof (`MOD-19` vault). 2. Enforce `SoD-ALU-04`. 3. Set `PlacementOutcome.verification_status = VERIFIED`. 4. Queue `MOD-18` metric update. | Fails `422` missing proof; Audit: `OUTCOME_VERIFIED`; Complete when officially countable. |
| `WF-ALU-23` | **Internship Completion** | Student completes approved internship period. | `RL-A01`, `RL-A05` | 1. Student uploads completion certificate ref (`MOD-19` vault). 2. `RL-A05` verifies dates and certificate. 3. Transition `InternshipRecord` -> `COMPLETED_VERIFIED`. | Fails `422` missing certificate; Audit: `INTERNSHIP_VERIFIED`; Complete in internship metrics. |
| `WF-ALU-24` | **Alumni Contribution Acknowledgement** | Alumnus logs contribution or `MOD-05` confirms donation. | `RL-A02`, `RL-A07`, `MOD-05` | 1. Record `AlumniContributionReference` (read-only `mod05_receipt_ref_id` for donations). 2. Verify contribution (`RL-A07` or `MOD-05` status). 3. Send acknowledgement via `MOD-13`. | Fails `422` prohibited bank fields; Audit: `CONTRIBUTION_ACKNOWLEDGED`; Complete when acknowledged. |
| `WF-ALU-25` | **Placement Reporting** | Cycle checkpoint or `MOD-18` scheduled sync. | System, `RL-A06`, `MOD-18` | 1. Compute `MET-ALU-01`–`13` segregated by `verification_status`. 2. Apply `n < 5` compensation suppression (`BR-ALU-14`). 3. Persist `PlacementMetricSnapshot` & emit to `MOD-18`. | Zero PII leaked; Audit: `METRICS_PUBLISHED`; Complete on snapshot persistence. |
| `WF-ALU-26` | **Disputed Placement Outcome Resolution** | Dispute raised on offer, joining, or outcome record. | `RL-A01`/`RL-A08`, `RL-A06`/`RL-A11` | 1. Create `PlacementDispute` (`OPEN`) & mark outcome `DISPUTED` (excluded from verified stats). 2. Independent reviewer (`SoD-ALU-04`) investigates evidence. 3. Resolve (`UPHELD_CORRECTED`/`DISMISSED_CONFIRMED`/`OUTCOME_VOIDED`) & notify via `MOD-13`. | Fails `409` `SoD-ALU-04`; Audit: `DISPUTE_OPENED`, `DISPUTE_RESOLVED`; Complete on final ruling. |

## 15. Data Model

All `MOD-16` tables reside in the dedicated PostgreSQL schema `alumni_placement` (mapped cleanly to SQLite 3 for local Termux testing). Primary keys use `UUIDv7`; monetary/CTC/stipend figures use exact `NUMERIC(14,2)`; academic comparison thresholds use `NUMERIC(5,2)`; timestamps use `TIMESTAMPTZ` (UTC).

### 15.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    AlumniProfile ||--o{ AlumniAcademicReference : references
    AlumniProfile ||--o{ AlumniVerification : verified_by
    AlumniProfile ||--|| AlumniPrivacyPreference : configures
    AlumniProfile ||--o{ AlumniConsentRecord : grants
    AlumniProfile ||--o{ AlumniProfessionalProfile : holds
    AlumniProfile ||--o{ AlumniMembership : joins
    AlumniGroup ||--o{ AlumniMembership : contains
    AlumniProfile ||--o{ AlumniConnectionRequest : connects
    AlumniProfile ||--o| MentorProfile : mentors_as
    MentorProfile ||--o{ MentorshipApplication : receives
    MentorshipApplication ||--o| MentorshipAssignment : becomes
    MentorshipAssignment ||--o{ MentorshipSession : logs
    MentorshipAssignment ||--o{ MentorshipFeedback : evaluated_by
    AlumniProfile ||--o{ AlumniEngagementRecord : participates
    AlumniProfile ||--o{ AlumniContributionReference : contributes
    Employer ||--o{ EmployerContact : contacts
    Employer ||--o{ EmployerVerification : verified_by
    Employer ||--o{ RecruiterAccount : employs
    Employer ||--o{ CareerOpportunity : posts
    CareerOpportunity ||--o{ OpportunityEligibilityRule : governed_by
    CareerOpportunity ||--o{ PlacementDrive : scheduled_in
    CareerOpportunity ||--o{ StudentEligibilityAssessment : checks
    CareerOpportunity ||--o{ PlacementApplication : receives
    PlacementApplication ||--o{ ApplicationStage : progresses
    PlacementApplication ||--o{ InterviewRecord : interviews
    PlacementApplication ||--o| PlacementOffer : yields
    PlacementOffer ||--o| OfferDecision : decided_by
    PlacementOffer ||--o| PlacementOutcome : results_in
    PlacementApplication ||--o| InternshipRecord : tracks_internship
    PlacementOutcome ||--o{ PlacementDispute : contested_by
```

### 15.2 Integrity, Indexing, Soft-Delete & Retention Rules

1. **Referential Integrity & Cross-Module Pointers:** All intra-module links use strict foreign keys (`ON DELETE RESTRICT` on audit/outcome/verification tables). Cross-module identifiers (`mod01_principal_id`, `mod03_academic_ref_id`, `mod05_receipt_ref_id`, `mod07_faculty_id`, `mod08_org_unit_id`, `mod14_event_id`) are validated via API adapters at write time without cross-schema SQL foreign keys.
2. **Key Unique & Partial Indexes:**
   - `uq_alumni_prn_active` partial unique index on `AlumniAcademicReference(prn_no)` where `is_active = true`.
   - `uq_placement_app_student_opp` unique index on `PlacementApplication(opportunity_id, student_principal_id)` where `status <> 'WITHDRAWN'`.
   - `uq_employer_legal_reg` unique index on `Employer(legal_name_normalized, registration_id)`.
   - `idx_alumni_directory_search` composite index on `AlumniProfile(verification_status, account_status)` + `AlumniAcademicReference(mod08_org_unit_id, passing_year)`.
   - `idx_placement_audit_entity` on `PlacementAuditEvent(entity_type, entity_id, occurred_at DESC)`.
3. **Soft-Delete, Archival & Retention:** Hard deletes are prohibited on verified placements, offers, disputes, verifications, and audit logs. Account deactivation (`AlumniProfile.account_status = DEACTIVATED`) removes directory visibility immediately; DPDP erasure anonymizes personal fields after statutory retention windows (`ORQ-ALU-010`) while preserving aggregate statistical integrity.

## 16. Entity Definitions (`35` Conceptual Entities in `alumni_placement` Schema)

| # | Entity Name | Purpose | Primary Key | Key Attributes | Foreign Keys / Refs | Key Constraints | Classification & Lifecycle | Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `AlumniProfile` | Core alumni identity & status record | `alumni_id` | `alumni_code`, `mod01_principal_id` (nullable), `full_name`, `verification_status`, `account_status`, `merged_into_alumni_id`, `version_int` | Opt ref `MOD-01`; self-FK `merged_into_alumni_id` | `UNIQUE(alumni_code)` | `PII_SENSITIVE`; `PENDING`..`ARCHIVED` | Full |
| 2 | `AlumniAcademicReference` | Read-only graduation & degree linkage | `academic_ref_id` | `alumni_id`, `mod03_academic_ref_id`, `mod02_admission_ref_id`, `mod08_org_unit_id`, `programme_code`, `prn_no`, `passing_year`, `match_mode` | FK `AlumniProfile`; refs `MOD-02`/`03`/`08` | Immutable once `VERIFIED` | `INTERNAL`; `AUTO_MATCHED`/`MANUAL` | Full |
| 3 | `AlumniVerification` | Audit record of alumni identity verification | `verification_id` | `alumni_id`, `verifier_principal_id`, `method`, `evidence_doc_ref_id`, `decision`, `notes`, `decided_at` | FK `AlumniProfile`, `PlacementDocumentReference` | `SoD-ALU-01`; append-only | `RESTRICTED`; `VERIFIED`/`REJECTED` | Full |
| 4 | `AlumniPrivacyPreference` | Field-level directory & sharing visibility | `privacy_pref_id` | `alumni_id`, `directory_opt_in`, `employment_visibility`, `location_visibility`, `contact_request_opt_in`, `research_collab_opt_in` | 1:1 FK `AlumniProfile` | All contact fields default `PRIVATE` | `PII_SENSITIVE`; Active | Full |
| 5 | `AlumniConsentRecord` | Versioned DPDP consent ledger | `consent_id` | `principal_id`, `consent_scope`, `is_granted`, `policy_version`, `granted_at`, `revoked_at`, `ip_hash` | Refs `MOD-01`/`AlumniProfile` | Append-only consent history | `RESTRICTED`; Active/Revoked | Full |
| 6 | `AlumniProfessionalProfile` | Career history, role & skills | `prof_profile_id` | `alumni_id`, `current_title`, `organization_name`, `isic_sector_code`, `city`, `country_iso`, `skills[]`, `experience_years`, `is_current` | FK `AlumniProfile` | `experience_years >= 0` | `INTERNAL`/`CONSENTED` | Full |
| 7 | `AlumniGroup` | Dept associations, chapters & interest groups | `group_id` | `group_slug`, `group_name`, `group_type`, `mod08_org_unit_id` (nullable), `moderation_mode`, `status` | Opt ref `MOD-08` | `UNIQUE(group_slug)` | `INTERNAL`; `ACTIVE`/`ARCHIVED` | Standard |
| 8 | `AlumniMembership` | Alumni membership in groups | `membership_id` | `group_id`, `alumni_id`, `member_role`, `status`, `joined_at`, `left_at` | FK `AlumniGroup`, `AlumniProfile` | `UNIQUE(group_id, alumni_id)` active | `INTERNAL`; `PENDING`..`REMOVED` | Standard |
| 9 | `AlumniConnectionRequest` | Peer connections & contact-share requests | `connection_id` | `requester_principal_id`, `recipient_alumni_id`, `request_type` (`CONNECT`/`CONTACT_SHARE`), `status`, `note`, `responded_at` | FK `AlumniProfile` | No self-request; blocked prevents retry | `CONFIDENTIAL`; `PENDING`..`BLOCKED` | Full |
| 10 | `MentorProfile` | Alumni & faculty mentor registry | `mentor_id` | `mentor_type` (`ALUMNI`/`FACULTY`), `alumni_id` (nullable), `mod07_faculty_id` (nullable), `expertise_tags[]`, `max_active_mentees`, `active_mentees_count`, `accepting_new`, `status` | FK `AlumniProfile` or ref `MOD-07` | `max_active_mentees BETWEEN 1 AND 10`, `active <= max` | `INTERNAL`; `PENDING`..`SUSPENDED` | Full |
| 11 | `MentorshipApplication` | Student mentorship request | `mentorship_app_id` | `student_principal_id`, `mentor_id` (nullable), `domain_preference`, `statement_of_purpose`, `status`, `submitted_at` | FK `MentorProfile`; ref `MOD-01` | Active app cap enforced | `CONFIDENTIAL`; `SUBMITTED`..`WITHDRAWN` | Full |
| 12 | `MentorshipAssignment` | Active mentor-student pairing | `assignment_id` | `mentorship_app_id`, `mentor_id`, `student_principal_id`, `approved_by`, `start_date`, `end_date`, `goals_json`, `status` | FK `MentorshipApplication`, `MentorProfile` | `UNIQUE(mentorship_app_id)` | `CONFIDENTIAL`; `ACTIVE`..`TERMINATED` | Full |
| 13 | `MentorshipSession` | Session log within an assignment | `session_id` | `assignment_id`, `session_date`, `duration_mins`, `mode`, `topic_summary`, `action_items`, `logged_by`, `counterpart_ack_at` | FK `MentorshipAssignment` | Restricted to assigned pair (`FR-MENT-013`) | `CONFIDENTIAL`; Logged | Standard |
| 14 | `MentorshipFeedback` | Post-mentorship evaluation & safeguard flag | `feedback_id` | `assignment_id`, `submitted_by_role`, `rating` (`1`–`5`), `comments`, `safeguard_flag`, `submitted_at` | FK `MentorshipAssignment` | `UNIQUE(assignment_id, submitted_by_role)` | `RESTRICTED`; Immutable | Full |
| 15 | `Employer` | External hiring organization master | `employer_id` | `employer_code`, `legal_name`, `legal_name_normalized`, `registration_id`, `isic_sector_code`, `org_type`, `corporate_domain`, `verification_status`, `partnership_status` | Owned by `MOD-16` | `UNIQUE(legal_name_normalized, registration_id)` | `INTERNAL`; `PENDING`..`BLACKLISTED` | Full |
| 16 | `EmployerContact` | Internal HR/recruiter contacts per org | `contact_id` | `employer_id`, `full_name`, `designation`, `corporate_email`, `phone`, `is_primary`, `is_active` | FK `Employer` | Hidden from student endpoints | `CONFIDENTIAL`; Active/Inactive | Standard |
| 17 | `EmployerVerification` | Documentary verification history for org | `emp_verif_id` | `employer_id`, `verifier_principal_id`, `evidence_doc_ref_id`, `decision`, `valid_until`, `notes`, `decided_at` | FK `Employer`, `PlacementDocumentReference` | `SoD-ALU-02`; append-only | `RESTRICTED`; `VERIFIED`/`REJECTED` | Full |
| 18 | `RecruiterAccount` | Scoped external recruiter identity link | `recruiter_id` | `employer_id`, `mod19_external_principal_id`, `role_code` (`RL-A08`/`RL-A09`), `status`, `provisioned_by`, `revoked_at` | FK `Employer`; ref `MOD-19` | Requires `VERIFIED` employer | `RESTRICTED`; `ACTIVE`/`REVOKED` | Full |
| 19 | `CareerOpportunity` | 5-track job, internship & career posting | `opportunity_id` | `opportunity_code`, `employer_id` (nullable), `track_type`, `title`, `description`, `employment_type`, `location`, `comp_min`, `comp_max`, `currency_code`, `open_at`, `close_at`, `mod14_event_id`, `status` | FK `Employer`; opt ref `MOD-14` | `close_at > open_at`; `NUMERIC(14,2)` comp | `INTERNAL`/`PUBLIC`; `DRAFT`..`CANCELLED` | Full |
| 20 | `OpportunityEligibilityRule` | Declarative eligibility rules per posting | `rule_id` | `opportunity_id`, `allowed_dept_ids[]`, `allowed_programme_codes[]`, `graduation_years[]`, `min_cgpa`, `max_active_backlogs`, `custom_conditions_json` | FK `CareerOpportunity`; refs `MOD-03`/`08` | `NUMERIC(5,2)` CGPA; no protected attributes | `INTERNAL`; Versioned | Full |
| 21 | `PlacementDrive` | Coordinated multi-round recruitment drive | `drive_id` | `drive_code`, `employer_id`, `opportunity_ids[]`, `coordinator_principal_id`, `mode`, `rounds_json`, `start_at`, `end_at`, `status` | FK `Employer` | `end_at >= start_at` | `INTERNAL`; `PLANNED`..`CANCELLED` | Full |
| 22 | `StudentEligibilityAssessment` | Versioned `MOD-03` eligibility evaluation | `assessment_id` | `opportunity_id`, `student_principal_id`, `mod03_snapshot_hash`, `result_status` (`ELIGIBLE`/`INELIGIBLE`/`EXCEPTION_*`), `rule_breakdown_json`, `exception_approver_id`, `exception_reason`, `evaluated_at` | FK `CareerOpportunity`; refs `MOD-01`/`03` | `SoD-ALU-03`; append-only versions | `CONFIDENTIAL`; Immutable | Full |
| 23 | `PlacementApplication` | Student/alumni application to opportunity | `application_id` | `application_code`, `opportunity_id`, `drive_id` (nullable), `applicant_principal_id`, `assessment_id`, `cv_doc_ref_id`, `sharing_consent_id`, `current_status`, `submitted_at`, `version_int` | FK `CareerOpportunity`, `PlacementDrive`, `StudentEligibilityAssessment`, `PlacementDocumentReference`, `AlumniConsentRecord` | `UNIQUE(opportunity_id, applicant_principal_id)` active | `PII_SENSITIVE`; 12+5 state machine | Full |
| 24 | `ApplicationStage` | Ordered stage transition log per app | `stage_id` | `application_id`, `stage_code`, `stage_status`, `actor_principal_id`, `notes`, `occurred_at` | FK `PlacementApplication` | Append-only | `CONFIDENTIAL`; Immutable | Full |
| 25 | `InterviewRecord` | Assessment & interview schedule/outcome | `interview_id` | `application_id`, `round_no`, `round_type`, `scheduled_at`, `mode`, `panel_ref`, `outcome`, `feedback_notes`, `recorded_by` | FK `PlacementApplication` | `round_no >= 1` | `CONFIDENTIAL`; Scheduled/Completed | Full |
| 26 | `PlacementOffer` | Formal employment/internship offer | `offer_id` | `offer_code`, `application_id`, `employer_id`, `role_title`, `ctc_amount`, `currency_code`, `expected_joining_date`, `offer_doc_ref_id`, `issued_at`, `offer_expiry_at`, `status` | FK `PlacementApplication`, `Employer`, `PlacementDocumentReference` | `offer_expiry_at > issued_at`; `NUMERIC(14,2)` | `PII_SENSITIVE`; `ISSUED`..`REVOKED` | Full |
| 27 | `OfferDecision` | Candidate's binding offer response | `decision_id` | `offer_id`, `student_principal_id`, `decision` (`ACCEPTED`/`DECLINED`), `reason`, `decided_at` | 1:1 FK `PlacementOffer` | Immutable once recorded; `decided_at <= offer_expiry_at` | `PII_SENSITIVE`; Immutable | Full |
| 28 | `PlacementOutcome` | Verified campus or off-campus outcome | `outcome_id` | `student_principal_id`, `offer_id` (nullable), `outcome_source` (`CAMPUS`/`OFF_CAMPUS`), `employer_name`, `role_title`, `ctc_amount`, `joining_status`, `joining_doc_ref_id`, `verification_status`, `verified_by`, `verified_at`, `academic_cycle` | Opt FK `PlacementOffer`, `PlacementDocumentReference` | `SoD-ALU-04`; `DISPUTED` excluded from verified stats | `PII_SENSITIVE`; `UNVERIFIED`..`VOIDED` | Full |
| 29 | `InternshipRecord` | Internship execution & completion tracker | `internship_id` | `application_id` (nullable), `student_principal_id`, `employer_id` (nullable), `start_date`, `end_date`, `stipend_amount`, `industry_mentor_name`, `completion_doc_ref_id`, `status`, `verified_by` | Opt FK `PlacementApplication`, `Employer`, `PlacementDocumentReference` | `end_date >= start_date`; separate from full-time outcomes | `CONFIDENTIAL`; `ONGOING`..`VERIFIED` | Full |
| 30 | `AlumniContributionReference` | Non-financial & `MOD-05` donation refs | `contribution_id` | `alumni_id`, `category`, `description`, `mod05_receipt_ref_id` (nullable), `mod05_pledge_ref_id` (nullable), `verification_status`, `acknowledged_at`, `verified_by` | FK `AlumniProfile`; opt ref `MOD-05` | Zero bank/payment fields (`BR-ALU-12`) | `INTERNAL`/`CONFIDENTIAL` | Full |
| 31 | `PlacementDispute` | Disputed offer/joining/outcome workflow | `dispute_id` | `outcome_id`, `raised_by_principal_id`, `dispute_type`, `description`, `evidence_doc_ref_id`, `status`, `resolution_decision`, `resolved_by`, `resolution_notes`, `resolved_at` | FK `PlacementOutcome`, `PlacementDocumentReference` | `resolved_by <> outcome.verified_by` (`SoD-ALU-04`) | `RESTRICTED`; `OPEN`..`RESOLVED` | Full |
| 32 | `AlumniEngagementRecord` | Unified alumni activity & event log | `engagement_id` | `alumni_id`, `engagement_type`, `mod14_event_id` (nullable), `related_entity_id`, `feedback_rating`, `engaged_at` | FK `AlumniProfile`; opt ref `MOD-14` | `feedback_rating BETWEEN 1 AND 5` (nullable) | `INTERNAL`; Append-only | Standard |
| 33 | `PlacementDocumentReference` | Immutable pointer to `MOD-19` vault | `document_ref_id` | `vault_object_uri`, `doc_type` (`CV`/`OFFER`/`ID_PROOF`/`CERT`), `file_name`, `mime_type`, `byte_size`, `sha256_checksum`, `classification`, `uploaded_by`, `retention_until` | Owned by `MOD-16`; stored in `MOD-19` vault | `LENGTH(sha256_checksum) = 64`; zero SQL BLOBs | `PII_SENSITIVE` | Full |
| 34 | `PlacementAuditEvent` | Hash-chained immutable audit log | `audit_event_id` | `event_type`, `entity_type`, `entity_id`, `actor_principal_id`, `actor_role`, `before_hash`, `after_hash`, `prev_event_hash`, `event_hash`, `occurred_at`, `correlation_id` | Owned by `MOD-16`; streamed to `MOD-19` | Append-only SHA-256 chain | `RESTRICTED_AUDIT`; Permanent | Self |
| 35 | `PlacementMetricSnapshot` | Verified aggregate snapshots for `MOD-18` | `snapshot_id` | `metric_code`, `academic_cycle`, `mod08_org_unit_id`, `programme_code`, `verification_level`, `numerator_val`, `denominator_val`, `metric_value`, `computed_at` | Owned by `MOD-16`; consumed by `MOD-18` | Zero PII; `n < 5` salary suppression | `INTERNAL`/`PUBLIC` | Standard |

## 17. API Specification

All endpoints use `/api/v1/`, OAuth2/JWT auth (`MOD-01`/`MOD-07`/`MOD-19`), RFC 9457 (`application/problem+json`) errors, cursor pagination (`?cursor=&limit=`), explicit sorting/filtering, and `Idempotency-Key` headers on mutating `POST` routes. Personal contact details and CVs are never exposed in unauthenticated or unconsented responses.

### 17.1 Conceptual REST API Catalog (`46` Endpoints)

| # | Category | Method | Endpoint | Purpose | Required Role | Request / Response & Validation | Errors, Integration & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Alumni Profiles | `POST` | `/api/v1/alumni/profiles` | Register alumni profile | `RL-A01`, `RL-A02` | Req: name, passing year, dept/prog, optional PRN, consents. Res: `201` (`PENDING_VERIFICATION`). | `409` dup, `422` invalid year; `MOD-03` match; `ALUMNI_REGISTERED` |
| 2 | Alumni Profiles | `GET` | `/api/v1/alumni/profiles/{alumni_id}` | Get alumni profile | Self, `RL-A07`, consented callers | Res: `200` privacy-masked profile. | `403` BOLA, `404`; `ALUMNI_READ` |
| 3 | Alumni Profiles | `PATCH` | `/api/v1/alumni/profiles/{alumni_id}` | Update professional profile/privacy | `RL-A02` (self) | Req: job, skills, privacy prefs + `If-Match`. Res: `200`. | `403` verified degree edit, `409` ETag; `ALUMNI_UPDATED` |
| 4 | Alumni Profiles | `POST` | `/api/v1/alumni/profiles/{alumni_id}/verify` | Verify/reject alumni identity | `RL-A07` | Req: decision, method, doc ref, notes. Res: `200`. | `409` `SoD-ALU-01`, `422`; `MOD-13`; `ALUMNI_VERIFIED` |
| 5 | Alumni Profiles | `POST` | `/api/v1/alumni/profiles/{alumni_id}/merge` | Merge duplicate alumni profile | `RL-A07` | Req: `target_alumni_id`, rationale. Res: `200`. | `409` conflicting verified PRNs; `ALUMNI_MERGED` |
| 6 | Alumni Profiles | `PUT` | `/api/v1/alumni/profiles/{alumni_id}/consents` | Update DPDP consent flags | `RL-A02` (self) | Req: consent scopes + booleans. Res: `200` versioned consent. | `422` invalid scope; `CONSENT_UPDATED` |
| 7 | Alumni Profiles | `POST` | `/api/v1/alumni/profiles/{alumni_id}/deactivate` | Deactivate/request erasure | `RL-A02` (self), `RL-A07` | Req: reason. Res: `200` (`DEACTIVATED`). | `409` invalid state; `MOD-19`; `ALUMNI_DEACTIVATED` |
| 8 | Alumni Directory | `GET` | `/api/v1/alumni/directory` | Search privacy-aware directory | `RL-A01`, `RL-A02`, `RL-A05`–`RL-A07` | Query: `dept_id`, `prog`, `year`, `sector`, `q`, `cursor`, `sort`. Res: `200` masked cards. | `403` unverified employer, `429`; `DIRECTORY_SEARCHED` |
| 9 | Networking | `POST` | `/api/v1/alumni/groups` | Create alumni group/association | `RL-A07`, `RL-A10` | Req: name, slug, type, `dept_id`. Res: `201`. | `409` dup slug; `MOD-08`; `GROUP_CREATED` |
| 10 | Networking | `POST` | `/api/v1/alumni/groups/{group_id}/memberships` | Join or manage group membership | `RL-A02`, `RL-A07` | Req: action (`JOIN`/`LEAVE`/`APPROVE`). Res: `200`/`201`. | `403` unverified alumni, `409`; `GROUP_MEMBERSHIP_UPDATED` |
| 11 | Networking | `POST` | `/api/v1/alumni/connections` | Send peer/contact-share request | `RL-A01`, `RL-A02` | Req: `recipient_alumni_id`, `request_type`, note. Res: `201`. | `403` opted-out/blocked, `429`; `MOD-13`; `CONTACT_REQUESTED` |
| 12 | Networking | `POST` | `/api/v1/alumni/connections/{connection_id}/respond` | Accept, decline, or block request | `RL-A02` (recipient) | Req: `action` (`ACCEPT`/`DECLINE`/`BLOCK`). Res: `200`. | `403` wrong recipient; `MOD-13`; `CONTACT_SHARED` |
| 13 | Networking | `POST` | `/api/v1/alumni/events/link` | Link `MOD-14` alumni event & feedback | `RL-A07`, `RL-A02` | Req: `mod14_event_id`, group/engagement data. Res: `201`. | `422` invalid `MOD-14` ID; `MOD-14`; `ALUMNI_EVENT_SYNCED` |
| 14 | Mentorship | `POST` | `/api/v1/mentorship/mentors` | Register alumni/faculty mentor | `RL-A02`, `RL-A04` | Req: type, expertise, `max_active_mentees` (`1`–`10`). Res: `201`. | `403` unverified, `422` cap; `MOD-07`; `MENTOR_REGISTERED` |
| 15 | Mentorship | `PATCH` | `/api/v1/mentorship/mentors/{mentor_id}` | Approve, pause, or update capacity | `RL-A03`, `RL-A04`, `RL-A07` | Req: status/capacity/accepting flag. Res: `200`. | `422` cap < active mentees; `MENTOR_UPDATED` |
| 16 | Mentorship | `GET` | `/api/v1/mentorship/mentors` | Browse available mentors | `RL-A01`, `RL-A05`, `RL-A07` | Query: `dept_id`, `expertise`, `available_only`, `cursor`. Res: `200`. | `403` unauthorized; `MENTORS_LISTED` |
| 17 | Mentorship | `POST` | `/api/v1/mentorship/applications` | Submit mentorship application | `RL-A01` | Req: `mentor_id`/domain, goals, SOP. Res: `201`. | `409` cap exceeded; `MOD-13`; `MENTORSHIP_APPLIED` |
| 18 | Mentorship | `POST` | `/api/v1/mentorship/assignments` | Approve & activate assignment | `RL-A03`, `RL-A04`, `RL-A07` | Req: `mentorship_app_id`, start/end dates. Res: `201`. | `409` capacity full; `MOD-13`; `MENTORSHIP_ASSIGNED` |
| 19 | Mentorship | `POST` | `/api/v1/mentorship/assignments/{assignment_id}/sessions` | Log mentorship session | Assigned `RL-A01`/`RL-A03`/`RL-A04` | Req: date, duration, mode, summary. Res: `201`. | `403` non-participant BOLA; `SESSION_LOGGED` |
| 20 | Mentorship | `POST` | `/api/v1/mentorship/assignments/{assignment_id}/complete` | Complete/terminate & submit feedback | Assigned pair, `RL-A07` | Req: final status, rating (`1`–`5`), safeguard flag. Res: `200`. | `409` dup feedback; `MOD-13`; `MENTORSHIP_COMPLETED` |
| 21 | Employers | `POST` | `/api/v1/placements/employers` | Register external employer | `RL-A08` | Req: legal name, reg ID, ISIC/NIC code, docs. Res: `201` (`PENDING`). | `409` dup org, `422`; `EMPLOYER_REGISTERED` |
| 22 | Employers | `GET` | `/api/v1/placements/employers/{employer_id}` | Retrieve employer profile | Own `RL-A08`/`09`, `RL-A05`/`06`/`11` | Res: `200` (internal notes masked for employer). | `403` cross-org; `EMPLOYER_READ` |
| 23 | Employers | `PATCH` | `/api/v1/placements/employers/{employer_id}` | Update employer profile or status | `RL-A08` (profile), `RL-A06`/`11` (status) | Req: fields + `If-Match`. Res: `200`. | `403` status tamper; `EMPLOYER_UPDATED` |
| 24 | Employers | `POST` | `/api/v1/placements/employers/{employer_id}/verify` | Verify/reject employer | `RL-A06` | Req: decision, doc ref, `valid_until`. Res: `200`. | `409` `SoD-ALU-02`, `422`; `MOD-13`; `EMPLOYER_VERIFIED` |
| 25 | Employers | `POST` | `/api/v1/placements/employers/{employer_id}/recruiters` | Provision recruiter account | `RL-A08`, `RL-A06` | Req: email, role (`RL-A08`/`09`). Res: `201`. | `403` unverified employer; `MOD-19`; `RECRUITER_PROVISIONED` |
| 26 | Employers | `POST` | `/api/v1/placements/employers/{employer_id}/recruiters/{recruiter_id}/revoke` | Revoke recruiter access | `RL-A08`, `RL-A06` | Req: reason. Res: `200` (`REVOKED`). | `404`; `MOD-19`; `RECRUITER_REVOKED` |
| 27 | Opportunities | `POST` | `/api/v1/placements/opportunities` | Create 5-track opportunity | `RL-A08`, `RL-A09`, `RL-A05`, `RL-A06` | Req: track, Schema.org job fields, rules, dates. Res: `201`. | `403` unverified employer, `422`; `OPPORTUNITY_CREATED` |
| 28 | Opportunities | `GET` | `/api/v1/placements/opportunities` | Browse/filter opportunities | `RL-A01`, `RL-A02`, `RL-A05`–`RL-A09` | Query: `track`, `dept_id`, `status`, `cursor`, `sort`. Res: `200`. | Role-filtered (students cannot see alumni-only); `OPPORTUNITIES_LISTED` |
| 29 | Opportunities | `POST` | `/api/v1/placements/opportunities/{opportunity_id}/approve` | Approve/reject opportunity | `RL-A05`, `RL-A06` | Req: decision, notes. Res: `200` (`PUBLISHED`/`REJECTED`). | `409` `SoD-ALU-02`; `MOD-14`, `MOD-13`; `OPPORTUNITY_APPROVED` |
| 30 | Opportunities | `POST` | `/api/v1/placement-drives` | Create/manage placement drive | `RL-A05`, `RL-A06` | Req: `employer_id`, `opportunity_ids[]`, rounds, dates. Res: `201`. | `409` unapproved opp; `MOD-13`; `DRIVE_CREATED` |
| 31 | Eligibility | `POST` | `/api/v1/placements/opportunities/{opportunity_id}/eligibility/assess` | Run `MOD-03` eligibility check | `RL-A01` (self), `RL-A05`, `RL-A06` | Req: `student_principal_id`. Res: `200` rule breakdown. | `503` `MOD-03` down; `MOD-03`; `ELIGIBILITY_EVALUATED` |
| 32 | Eligibility | `POST` | `/api/v1/placements/eligibility/assessments/{assessment_id}/exceptions` | Request eligibility exception | `RL-A01` | Req: rationale, supporting doc ref. Res: `201`. | `409` dup exception; `EXCEPTION_REQUESTED` |
| 33 | Eligibility | `POST` | `/api/v1/placements/eligibility/assessments/{assessment_id}/exceptions/decision` | Approve/reject exception | `RL-A05`, `RL-A06` | Req: decision, justification. Res: `200`. | `409` `SoD-ALU-03`, `422`; `MOD-13`; `EXCEPTION_DECIDED` |
| 34 | Applications | `POST` | `/api/v1/placements/opportunities/{opportunity_id}/applications` | Submit placement application | `RL-A01`, `RL-A02` (alumni track) | Req: `cv_doc_ref_id`, explicit employer consent flag. Res: `201`. | `403` ineligible, `409` dup/expired; `APPLICATION_SUBMITTED` |
| 35 | Applications | `GET` | `/api/v1/placements/applications` | List scoped applications | `RL-A01` (own), `RL-A05`/`06`, `RL-A08`/`09` (own opps) | Query: `opportunity_id`, `status`, `cursor`. Res: `200`. | Strict tenant/owner BOLA; `APPLICATIONS_LISTED` |
| 36 | Applications | `POST` | `/api/v1/placements/applications/{application_id}/withdraw` | Withdraw application | `RL-A01` (owner) | Req: reason. Res: `200` (`WITHDRAWN`). | `409` post-offer withdrawal; `MOD-13`; `APPLICATION_WITHDRAWN` |
| 37 | Recruitment | `POST` | `/api/v1/placements/applications/{application_id}/stages` | Shortlist or advance stage | `RL-A09`, `RL-A05`, `RL-A06` | Req: `stage_code`, status, notes. Res: `201`. | `403` cross-employer, `409` bad transition; `MOD-13`; `STAGE_UPDATED` |
| 38 | Recruitment | `POST` | `/api/v1/placements/applications/{application_id}/interviews` | Schedule/record interview round | `RL-A09`, `RL-A05` | Req: round no, type, time, outcome, feedback. Res: `201`. | `409` wrong stage; `MOD-13`; `INTERVIEW_RECORDED` |
| 39 | Offers | `POST` | `/api/v1/placements/applications/{application_id}/offers` | Issue placement offer | `RL-A08`, `RL-A09`, `RL-A06` | Req: role, CTC, joining date, expiry, offer doc ref. Res: `201`. | `409` dup offer, `422`; `MOD-13`; `OFFER_ISSUED` |
| 40 | Offers | `POST` | `/api/v1/offers/{offer_id}/decision` | Accept or decline offer | `RL-A01` (candidate) | Req: `ACCEPTED`/`DECLINED`, reason. Res: `201`. | `409` expired or cap conflict (`BR-ALU-09`); `MOD-13`; `OFFER_DECIDED` |
| 41 | Outcomes | `POST` | `/api/v1/outcomes` | Report off-campus or confirm joining | `RL-A01`, `RL-A09`, `RL-A06` | Req: offer/off-campus details, joining/offer doc ref. Res: `201`. | `422` missing doc ref; `OUTCOME_RECORDED` |
| 42 | Outcomes | `POST` | `/api/v1/outcomes/{outcome_id}/verify` | Independently verify outcome | `RL-A05`, `RL-A06` | Req: verification status, notes. Res: `200` (`VERIFIED`). | `409` `SoD-ALU-04`, `422`; `OUTCOME_VERIFIED` |
| 43 | Outcomes | `POST` | `/api/v1/outcomes/{outcome_id}/disputes` | File or resolve placement dispute | `RL-A01`/`08`/`05` (file); `RL-A06`/`11` (resolve) | Req: dispute type/evidence or resolution ruling. Res: `201`/`200`. | `409` `SoD-ALU-04`; `MOD-13`; `DISPUTE_UPDATED` |
| 44 | Outcomes | `POST` | `/api/v1/internships/{internship_id}/verify` | Verify internship completion | `RL-A05`, `RL-A06` | Req: completion cert doc ref, status. Res: `200`. | `422` missing cert; `INTERNSHIP_VERIFIED` |
| 45 | Contributions | `POST` | `/api/v1/alumni/contributions` | Record/verify alumni contribution ref | `RL-A02`, `RL-A07` | Req: category, desc, opt `mod05_receipt_ref_id`. Res: `201`. | `422` bank fields rejected; `MOD-05`, `MOD-13`; `CONTRIBUTION_RECORDED` |
| 46 | Reporting | `GET` | `/api/v1/placement/analytics/snapshots` | Fetch verification-tagged metrics | `RL-A05`, `RL-A06`, `RL-A07`, `RL-A10`, `RL-A11`, `MOD-18` | Query: `cycle`, `dept_id`, `prog`, `verification_level`. Res: `200`. | `n < 5` salary suppression; `MOD-18`; `METRICS_QUERIED` |

## 18. Integration Architecture

| Module | Authoritative Responsibility | `MOD-16` Integration Contract & Ownership Rule |
| :--- | :--- | :--- |
| `MOD-01` | Foundation, identity & access architecture | Supplies canonical student/alumni `principal_id` and auth claims; `MOD-16` stores references only. |
| `MOD-02` | Admission management | Supplies read-only admission/enrollment-year references to assist legacy alumni verification (`FR-ALUM-002`). |
| `MOD-03` | Academic management | Authoritative owner of programmes, graduation status, CGPA, and backlogs; `MOD-16` fetches read-only snapshots for eligibility (`FR-ELIG-001`) and never mutates grades. |
| `MOD-05` | Fee & financial management | Authoritative owner of donation receipts, pledge accounting, and employer fee ledgers; `MOD-16` stores read-only `mod05_receipt_ref_id` pointers only. |
| `MOD-07` | Faculty & professor portal | Supplies verified faculty profiles for `MentorProfile` (`MENTOR_TYPE = FACULTY`). |
| `MOD-08` | Department management | Supplies canonical `org_unit_id` for department alumni associations, eligibility scope, and department placement rollups. |
| `MOD-13` | Notifications & communication | Sole notification delivery engine; `MOD-16` writes idempotent outbox events with zero sensitive document attachments in message bodies. |
| `MOD-14` | Events & opportunities | Owns campus event scheduling/ticketing; `MOD-16` links `mod14_event_id` for alumni reunions and publishes discovery pointers for approved placement opportunities. |
| `MOD-15` | Research & innovation | Consumes read-only consented alumni mentor and alumni research collaborator references from `MOD-16` (`FR-RIM-082`, `FR-ALUM-017`). |
| `MOD-17` | Governance & institutional administration | Provides placement policy parameters, MoU signatory references, and disciplinary hold governance codes. |
| `MOD-18` | Analytics & reporting | Central BI platform consuming de-identified, verification-tagged `PlacementMetricSnapshot` feeds from `MOD-16`. |
| `MOD-19` | Security & audit | Enforces external recruiter federation, encrypted document vault (`PlacementDocumentReference`), DLP, rate limiting, and SIEM ingestion of `PlacementAuditEvent`. |

**Architectural Decision (`AD-ALU-01`):** Where an alumni reunion or career fair involves both `MOD-14` (event logistics) and `MOD-16` (alumni/employer relationship tracking), `MOD-14` owns event registration/check-in while `MOD-16` owns the post-event engagement/placement outcome reference via `mod14_event_id`.

## 19. Security and Privacy Requirements

1. **Authentication & Session Management:** OAuth2/OIDC short-lived JWTs via `MOD-01`/`MOD-19`; step-up MFA mandatory for `RL-A06`, `RL-A07`, `RL-A08`, `RL-A11`, and `RL-A13`.
2. **RBAC & IDOR/BOLA Protection (`SRC-ALU-005`):** Every object route enforces role permission (BFLA) plus ownership/tenant/department scoping (BOLA); recruiter requests are hard-scoped to own `employer_id` and applied candidates only.
3. **Consent Management & Data Minimization (`SRC-ALU-007`):** Granular, versioned, revocable `AlumniConsentRecord` required before directory listing, contact sharing, or CV sharing with employers; zero collection of unnecessary sensitive attributes.
4. **Privacy-Aware Directory:** Personal email, phone, residential address, and date of birth are never indexed or returned in directory search responses.
5. **Secure File & Document Handling:** CVs, offer letters, joining letters, and legacy alumni ID proofs are virus-scanned, validated by MIME/magic-bytes (PDF/PNG/JPEG only, `<= 10 MB`), encrypted at rest (AES-256-GCM) in the `MOD-19` vault, and served via `<= 5 min` single-use pre-signed URLs after authorization checks.
6. **Zero Secrets in Logs:** Passwords, JWTs, OAuth tokens, pre-signed URLs, and raw CV contents are strictly scrubbed from application and error logs.
7. **Rate Limiting & Input Validation:** Strict Pydantic schema validation on all JSON bodies; per-principal rate limits on directory search, connection requests, and bulk exports (`429 Too Many Requests`).
8. **Employer Verification Gate & Account Deactivation:** Unverified employers are blocked at middleware/service layers; deactivated alumni and revoked recruiters lose access immediately.
9. **Retention, Deletion & Breach Integration:** Document retention timers enforce automated vault purging post-retention; suspected unauthorized bulk scraping or IDOR probes emit real-time high-severity alerts to `MOD-19` incident response.
10. **Synthetic Data Mandate:** All examples, fixtures, and planned test cases use 100% synthetic student, alumni, and employer data.

## 20. Non-Functional Requirements

*(Note: Quantitative targets marked `[Proposed — Requires Validation]` are engineering baselines to be ratified during Phase-2 load testing.)*

| NFR ID | Category | Requirement Statement | Status |
| :--- | :--- | :--- | :--- |
| `NFR-ALU-001` | **Performance** | P95 latency `<= 300 ms` for directory/opportunity searches and `<= 500 ms` for transactional application/offer writes under `1,000` concurrent placement-season users. | `[Proposed — Requires Validation]` |
| `NFR-ALU-002` | **Availability** | `>= 99.5%` monthly uptime, rising to `>= 99.9%` during peak campus placement drive windows. | `[Proposed — Requires Validation]` |
| `NFR-ALU-003` | **Scalability** | Schema and indexing shall support `250,000+` alumni profiles, `50,000+` active students, `5,000+` employers, and `500,000+` applications without full table scans. | `[Proposed — Requires Validation]` |
| `NFR-ALU-004` | **Reliability** | Transactional outbox ensures at-least-once event delivery to `MOD-13`/`MOD-14`/`MOD-18` with `Idempotency-Key` deduplication. | Baseline |
| `NFR-ALU-005` | **Accessibility** | All API textual labels, status messages, and RFC 9457 error details shall support multilingual localization (`en`/`gu`/`hi`) compatible with WCAG 2.2 AA frontend consumers. | Baseline |
| `NFR-ALU-006` | **Usability** | Eligibility assessments and error responses shall return clear, human-readable rule-by-rule explanations rather than opaque status codes. | Baseline |
| `NFR-ALU-007` | **Maintainability** | Modular monolith FastAPI structure with isolated `alumni_placement` schema, Alembic migrations, and SQLite local Termux test parity. | Baseline |
| `NFR-ALU-008` | **Interoperability** | Adheres to UN ISIC Rev. 4 / NIC-2008 (`SRC-ALU-003`), Schema.org `JobPosting` (`SRC-ALU-004`), and IETF RFC 9457 (`SRC-ALU-006`). | Baseline |
| `NFR-ALU-009` | **Auditability** | 100% of verifications, eligibility exceptions, offer decisions, CV downloads, and disputes recorded in SHA-256 hash-chained `PlacementAuditEvent`. | Baseline |
| `NFR-ALU-010` | **Data Integrity** | Exact fixed-point `NUMERIC(14,2)` for compensation/stipends and `NUMERIC(5,2)` for CGPA thresholds; optimistic concurrency (`version_int`) on all mutable roots. | Baseline |
| `NFR-ALU-011` | **Backup & Recovery** | Daily encrypted snapshots + WAL PITR targeting `RPO <= 15 min` and `RTO <= 4 hours`. | `[Proposed — Requires Validation]` |
| `NFR-ALU-012` | **Privacy** | Full DPDP Act 2023 compliance (`SRC-ALU-007`): default-private contacts, revocable consent, self-service data export, and `n < 5` salary suppression. | Baseline |
| `NFR-ALU-013` | **Security** | TLS 1.3 in transit, AES-256 at rest, OWASP API Top 10 (2023) controls, and zero default `RL-A12` access to personal documents. | Baseline |
| `NFR-ALU-014` | **Concurrency** | Atomic row/version locking prevents mentor over-capacity assignment and duplicate active applications under concurrent load. | Baseline |

## 21. Analytics and Reporting

`MOD-16` owns the domain definitions and computes `PlacementMetricSnapshot` records consumed by `MOD-18`. Unverified or disputed data is **never** presented as official institutional placement statistics.

| Metric ID | Metric Name | Numerator | Denominator | Time Period & Inclusion / Exclusion Rules |
| :--- | :--- | :--- | :--- | :--- |
| `MET-ALU-01` | **Total Registered Students** | `COUNT(DISTINCT student_id)` registered for placement cycle | N/A (absolute count) | Per academic placement cycle; active `MOD-03` students only. |
| `MET-ALU-02` | **Eligible Students** | `COUNT(DISTINCT student_id)` with `>= 1` `ELIGIBLE` or `EXCEPTION_APPROVED` assessment | `MET-ALU-01` (for % eligible) | Per cycle/department; excludes debarred students. |
| `MET-ALU-03` | **Students Applying** | `COUNT(DISTINCT student_id)` with `>= 1` `VALIDATED` campus application | `MET-ALU-02` | Per cycle; excludes `WITHDRAWN` prior to validation. |
| `MET-ALU-04` | **Shortlisted Candidates** | `COUNT(DISTINCT student_id)` reaching `SHORTLISTED` in `>= 1` drive | `MET-ALU-03` | Per cycle/drive; `CAMPUS_PLACEMENT` track only. |
| `MET-ALU-05` | **Offers Received** | `COUNT(PlacementOffer WHERE status <> 'REVOKED')` | N/A (and unique students offered) | Per cycle; excludes employer-revoked offers. |
| `MET-ALU-06` | **Offers Accepted** | `COUNT(OfferDecision WHERE decision = 'ACCEPTED')` (non-revoked) | `MET-ALU-05` | Per cycle; tracks acceptance rate. |
| `MET-ALU-07` | **Verified Placement Rate** | `COUNT(DISTINCT student_id WHERE PlacementOutcome.verification_status = 'VERIFIED' AND joining_status <> 'REVOKED')` | `MET-ALU-01` (or `MOD-03` graduating cohort — both reported explicitly) | Per cycle/dept/programme; **strictly excludes** `UNVERIFIED`, `DISPUTED`, `VOIDED`, internships, and alumni-career jobs. |
| `MET-ALU-08` | **Internship Participation** | `COUNT(DISTINCT student_id WHERE InternshipRecord.status = 'COMPLETED_VERIFIED')` | Total students in internship-eligible semesters (`MOD-03`) | Per academic year; separate from `MET-ALU-07`. |
| `MET-ALU-09` | **Employer Participation** | `COUNT(DISTINCT employer_id)` conducting `>= 1` completed `PlacementDrive` or issuing `>= 1` verified offer | Total `VERIFIED` employers active in cycle | Per cycle; grouped by ISIC/NIC sector. |
| `MET-ALU-10` | **Placement Process Completion Rate** | `COUNT(applications reaching terminal outcome: VERIFIED / REJECTED / DECLINED)` | `COUNT(VALIDATED applications in non-cancelled drives)` | Per drive/cycle; measures administrative closure. |
| `MET-ALU-11` | **Alumni Profile Verification Rate** | `COUNT(AlumniProfile WHERE verification_status = 'VERIFIED')` | `COUNT(AlumniProfile WHERE account_status <> 'MERGED_INTO')` | Cumulative & annual; split by `AUTO_MATCHED` vs. `LEGACY_MANUAL`. |
| `MET-ALU-12` | **Mentorship Completion & Participation** | `COUNT(MentorshipAssignment WHERE status = 'COMPLETED')` & `COUNT(ACTIVE MentorProfile)` | `COUNT(MentorshipAssignment WHERE status IN ('COMPLETED','TERMINATED_EARLY'))` | Per academic year; zero private session text exposed. |
| `MET-ALU-13` | **Alumni Engagement & Contributions** | `COUNT(DISTINCT alumni_id)` with `>= 1` verified `AlumniEngagementRecord` or `AlumniContributionReference` | `COUNT(VERIFIED AlumniProfile)` | Annual; donation counts reconciled with `MOD-05` references. |

## 22. Error Handling

All API errors return IETF RFC 9457 (`application/problem+json`, `SRC-ALU-006`) with `error_code`, `status`, `detail`, and `correlation_id`.

| # | Exception Scenario | HTTP & `error_code` | Expected System Behaviour | Audit Event |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Duplicate alumni registration | `409` `ALU_DUPLICATE_ALUMNI` | Block duplicate creation; return recovery/merge hint without leaking existing PII. | `ALUMNI_DUP_BLOCKED` |
| 2 | Failed identity verification | `200` (`REJECTED`) / `422` | Record rejection rationale in `AlumniVerification`; keep networking locked; notify via `MOD-13`. | `ALUMNI_VERIF_FAILED` |
| 3 | Unauthorised directory access | `403` `ALU_DIRECTORY_FORBIDDEN` | Reject unauthenticated or unverified employer query; zero directory rows returned. | `DIRECTORY_ACCESS_DENIED` |
| 4 | Invalid employer registration | `422` `ALU_INVALID_EMPLOYER` | Reject malformed ISIC/NIC code, invalid corporate domain, or missing registration ID. | `EMPLOYER_REG_INVALID` |
| 5 | Expired opportunity | `409` `ALU_OPPORTUNITY_EXPIRED` | Auto-close opportunity if past `close_at` and reject late application. | `LATE_APP_REJECTED` |
| 6 | Ineligible student application | `403` `ALU_STUDENT_INELIGIBLE` | Block submission; return exact failing rules and offer exception request link (`FR-ELIG-008`). | `INELIGIBLE_APP_BLOCKED` |
| 7 | Duplicate placement application | `409` `ALU_DUPLICATE_APPLICATION` | Block second active application for same `(opportunity_id, student_principal_id)`. | `DUP_APP_BLOCKED` |
| 8 | Employer cancellation | `200` (`CANCELLED`) | Transition open drive/apps to `CANCELLED`, release offer caps if revoked, notify via `MOD-13`. | `EMPLOYER_CANCELLED` |
| 9 | Withdrawn application | `409` `ALU_APPLICATION_WITHDRAWN` | Prevent recruiter from advancing or issuing offer to a `WITHDRAWN` application. | `WITHDRAWN_MUTATION_BLOCKED` |
| 10 | Conflicting offer records | `409` `ALU_OFFER_CONFLICT` | Block acceptance exceeding institutional offer cap (`BR-ALU-09`) unless `RL-A06` exception exists. | `OFFER_CONFLICT_BLOCKED` |
| 11 | Incorrect placement outcome | `409` `ALU_OUTCOME_DISPUTED` | Flag outcome `DISPUTED`, immediately exclude from verified metrics, and route to `WF-ALU-26`. | `DISPUTE_OPENED` |
| 12 | Disputed employment verification | `409` `ALU_SOD_VIOLATION` / `OPEN` | Enforce `SoD-ALU-04` independent investigator; hold verified status until resolved. | `DISPUTE_RESOLVED` |
| 13 | Unavailable integration service | `503` `ALU_UPSTREAM_UNAVAILABLE` | Fail closed on `MOD-03` eligibility checks (never allow self-reported grades); queue `MOD-13`/`MOD-14` outbox retries. | `UPSTREAM_DEGRADED` |
| 14 | Unauthorised document access | `403` `ALU_DOC_ACCESS_DENIED` | Refuse pre-signed URL minting for CVs/ID proofs; emit high-severity alert to `MOD-19`. | `DOC_BOLA_ALERT` |
| 15 | Expired or revoked consent | `403` `ALU_CONSENT_REQUIRED` | Immediately halt directory display or employer CV access when `AlumniConsentRecord` is revoked. | `CONSENT_REVOKED_BLOCK` |

## 23. Audit and Compliance Considerations

1. **Tamper-Evident Audit Chain:** Every `PlacementAuditEvent` computes `event_hash = SHA256(prev_event_hash || canonical_json)` and streams asynchronously to `MOD-19` SIEM for non-repudiation.
2. **DPDP Act 2023 Compliance (`SRC-ALU-007`):** Explicit opt-in consent, purpose limitation, immediate revocation effect, self-service data export (`FR-ALUM-019`), and anonymization-on-erasure protect student and alumni data principals.
3. **Accreditation & Governance Readiness:** Strict segregation of verified vs. self-reported outcomes (`FR-OUT-014`) and documentary evidence references ensure placement reports supplied to `MOD-18` / `MOD-17` are auditable for NAAC/NIRF/institutional reviews without fabricating official compliance claims.

## 24. Testing and Acceptance Criteria

*(All domain test scenarios below use 100% synthetic personas/records and are marked `Planned` — this is a requirements specification, not an implemented module.)*

### 24.1 Synthetic Test Scenarios (`TS-ALU-001`–`TS-ALU-018`)

| Test ID | Category | Synthetic Scenario | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| `TS-ALU-001` | Alumni Verification (Positive) | Legacy synthetic graduate `ALU-SYN-101` (unmatched in `MOD-03`) uploads sample degree ref; `RL-A07` verifies. | `AlumniProfile` transitions `PENDING_VERIFICATION -> VERIFIED`; audit logged. | `Planned` |
| `TS-ALU-002` | Alumni Dedup & `SoD-ALU-01` (Negative) | Duplicate registration with existing synthetic PRN; `RL-A07` attempts to self-verify own alumni profile. | Duplicate blocked (`409`); self-verification blocked (`409` `SoD-ALU-01`). | `Planned` |
| `TS-ALU-003` | Privacy & Consent (Negative) | Authenticated student queries `/api/v1/alumni/directory` for alumnus with `directory_opt_in = false` and `phone = PRIVATE`. | Alumnus excluded from results; zero personal contact fields returned for opted-in alumni. | `Planned` |
| `TS-ALU-004` | Consent Revocation (Boundary) | Student revokes employer sharing consent; recruiter attempts to download student's CV pre-signed URL. | Download blocked (`403` `ALU_CONSENT_REQUIRED`) + audit logged. | `Planned` |
| `TS-ALU-005` | Mentorship Capacity (Boundary) | Two students concurrently accept final slot on mentor with `max_active_mentees = 2` (currently `1` active). | Exactly 1 assignment succeeds (`201`); second fails (`409`) preserving `active <= max`. | `Planned` |
| `TS-ALU-006` | Mentorship Access Isolation (RBAC) | Unrelated student and `RL-A12` (SysAdmin) request `GET /mentorship/assignments/{id}/sessions`. | Both blocked (`403`); `BR-ALU-15` and `FR-MENT-013` enforced. | `Planned` |
| `TS-ALU-007` | Employer Verification Gate (Negative) | Unverified synthetic employer `EMP-SYN-09` attempts `POST /api/v1/placements/opportunities`. | Blocked (`403` `ALU_EMPLOYER_UNVERIFIED`); audit logged. | `Planned` |
| `TS-ALU-008` | Recruiter Tenant Isolation (IDOR) | Recruiter from `EMP-SYN-01` requests application/CV of student who applied only to `EMP-SYN-02`. | Blocked (`403`) + `DOC_BOLA_ALERT` sent to `MOD-19`. | `Planned` |
| `TS-ALU-009` | Eligibility Assessment (Boundary) | Opportunity requires `min_cgpa = 7.00`; synthetic student `STU-SYN-301` has `MOD-03` CGPA `6.99`. | Assessed `INELIGIBLE` (`NUMERIC(5,2)` exact); direct apply returns `403`. | `Planned` |
| `TS-ALU-010` | Eligibility Exception (`SoD-ALU-03`) | `STU-SYN-301` requests exception; tries self-approval; `RL-A06` approves with rationale. | Self-approval blocked (`403`); `RL-A06` approval unlocks apply without altering `MOD-03` CGPA. | `Planned` |
| `TS-ALU-011` | Opportunity Expiry & Duplicate App | Student submits application 1 second after `close_at`; eligible student submits duplicate application to open opp. | Late app returns `409` (`ALU_OPPORTUNITY_EXPIRED`); duplicate returns `409` (`ALU_DUPLICATE_APPLICATION`). | `Planned` |
| `TS-ALU-012` | Application Lifecycle & Withdrawal | Student withdraws application at `SHORTLISTED`; recruiter attempts `POST /offers` on withdrawn app. | Offer blocked (`409` `ALU_APPLICATION_WITHDRAWN`). | `Planned` |
| `TS-ALU-013` | Offer Expiry & Multi-Offer Cap | Student accepts offer after `offer_expiry_at`; student accepts second conflicting offer exceeding cycle cap. | Both blocked (`409`); first `EXPIRED`, second `ALU_OFFER_CONFLICT`. | `Planned` |
| `TS-ALU-014` | Outcome Verification & Track Separation | Off-campus report & internship completion submitted; `MOD-18` snapshot queried before & after `RL-A06` verification. | Unverified off-campus & internship excluded from `MET-ALU-07` verified campus placement rate. | `Planned` |
| `TS-ALU-015` | Disputed Outcome (`SoD-ALU-04`) | Student files dispute on verified outcome; original verifier attempts to resolve dispute; independent `RL-A11` resolves. | Outcome excluded from verified stats while `DISPUTED`; original verifier blocked (`409`); `RL-A11` resolves cleanly. | `Planned` |
| `TS-ALU-016` | Financial Boundary (`MOD-05`) | Caller submits bank account / card field in `POST /api/v1/alumni/contributions`. | Rejected (`422`); only read-only `mod05_receipt_ref_id` accepted. | `Planned` |
| `TS-ALU-017` | Small-Cohort Privacy Suppression | Query `/api/v1/placement/analytics/snapshots` for synthetic department with `3` verified placements. | Headcount returned; salary/CTC aggregates suppressed (`n < 5`). | `Planned` |
| `TS-ALU-018` | Audit Chain & `MOD-03` Fail-Closed | Simulate `MOD-03` `503` during eligibility check; verify `PlacementAuditEvent` SHA-256 chain across all tests. | Eligibility fails closed (`503`, zero bypass); unbroken hash chain verified. | `Planned` |

### 24.2 Measurable Acceptance Criteria (`AC-ALU-001`–`AC-ALU-012`)

| AC ID | Acceptance Criterion | Verification Basis |
| :--- | :--- | :--- |
| `AC-ALU-001` | Both `MOD-03`-matched and unmatched legacy alumni complete onboarding and verification cleanly with zero duplicate active profiles. | `TS-ALU-001`, `TS-ALU-002` |
| `AC-ALU-002` | Zero unconsented personal contact details or private CVs are exposed in directory, recruiter, or analytics endpoints. | `TS-ALU-003`, `TS-ALU-004`, `TS-ALU-008` |
| `AC-ALU-003` | All 5 Separation of Duties rules (`SoD-ALU-01`–`SoD-ALU-05`) and `BR-ALU-15` (SysAdmin privacy boundary) achieve 100% enforcement. | `TS-ALU-002`, `TS-ALU-006`, `TS-ALU-010`, `TS-ALU-015` |
| `AC-ALU-004` | Mentor capacity caps (`1`–`10`) are enforced atomically with zero concurrent over-allocation. | `TS-ALU-005` |
| `AC-ALU-005` | Unverified, suspended, or blacklisted employers have zero ability to post opportunities or access applicant data. | `TS-ALU-007`, `TS-ALU-008` |
| `AC-ALU-006` | `MOD-03` eligibility checks evaluate with exact `NUMERIC(5,2)` precision, fail closed on `MOD-03` outage, and never alter academic records. | `TS-ALU-009`, `TS-ALU-010`, `TS-ALU-018` |
| `AC-ALU-007` | All 5 opportunity tracks operate independently, and illegal application/offer transitions are blocked with `409`. | `TS-ALU-011`, `TS-ALU-012`, `TS-ALU-013` |
| `AC-ALU-008` | Official placement metrics (`MET-ALU-07`) strictly exclude unverified, disputed, internship, and alumni-career records, and suppress CTC when `n < 5`. | `TS-ALU-014`, `TS-ALU-015`, `TS-ALU-017` |
| `AC-ALU-009` | Zero financial payment/banking fields are accepted or stored in `MOD-16`; donation refs link strictly to `MOD-05`. | `TS-ALU-016` |
| `AC-ALU-010` | `MOD-14` owns event logistics and `MOD-13` owns notification delivery with zero duplicate engines in `MOD-16`. | Architecture & API review |
| `AC-ALU-011` | `PlacementAuditEvent` maintains a 100% verifiable SHA-256 hash chain across all workflows. | `TS-ALU-018` |
| `AC-ALU-012` | Repository validator (`tools/project_validator.py --strict-clean`) and unit tests (`unittest discover -s tests -v`) pass with `0` errors and `0` warnings. | Executed QA gate |

## 25. Dependencies and Constraints

- **Upstream Dependencies:** `MOD-01` (identity), `MOD-02` (admission history), `MOD-03` (academic eligibility), `MOD-05` (financial/donation refs), `MOD-07` (faculty mentors), `MOD-08` (departments), `MOD-13` (notifications), `MOD-14` (events), `MOD-17` (governance policies), `MOD-19` (external recruiter IAM, encrypted vault, SIEM).
- **Downstream Consumers:** `MOD-14` (opportunity discovery pointers), `MOD-15` (alumni mentor/research collaborator refs), `MOD-18` (central placement & alumni analytics).
- **Hard Constraints:** Zero frontend/UI artifacts; zero invented MSUB placement bylaws or alumni charters; PostgreSQL + SQLite Termux parity; 100% synthetic data.

## 26. Risks and Mitigations

| Risk ID | Risk | Likelihood | Impact | Mitigation |
| :--- | :--- | :--- | :--- | :--- |
| `RSK-ALU-01` | Scraping or leakage of alumni contact details / student CVs. | Medium | Critical | Default-private fields, explicit consent checks, rate limiting, `<= 5 min` pre-signed URLs, and `MOD-19` BOLA alerts. |
| `RSK-ALU-02` | Fraudulent employer registers and harvests student data. | Medium | Critical | Mandatory `RL-A06` documentary verification (`FR-EMP-002`) before any posting/access; tenant-isolated recruiter tokens. |
| `RSK-ALU-03` | Unverified or disputed placements published as official university statistics. | High | High | Explicit `verification_status` gating (`FR-OUT-001`, `FR-OUT-014`); disputed outcomes auto-excluded from `MET-ALU-07`. |
| `RSK-ALU-04` | Legacy alumni unable to onboard due to missing digital student records. | High | Medium | Dual onboarding path (`AUTO_MATCHED` + `LEGACY_UNMATCHED` manual verification, `FR-ALUM-002`/`003`). |
| `RSK-ALU-05` | `MOD-16` drifts into duplicating `MOD-03` grades, `MOD-05` donations, or `MOD-14` events. | Medium | High | Strict ownership rules (`Section 18`), read-only adapters, and API validation blocking prohibited fields. |
| `RSK-ALU-06` | Unfair eligibility exceptions or offer-policy manipulation. | Medium | High | `SoD-ALU-03`/`04`, mandatory written rationale, and immutable `PlacementAuditEvent` hash chain. |
| `RSK-ALU-07` | Small-cohort salary reporting reveals an individual graduate's compensation. | Medium | High | Mandatory `n < 5` suppression rule (`BR-ALU-14`) on all compensation aggregates. |
| `RSK-ALU-08` | Mentorship boundary misconduct or unmonitored student-mentor interactions. | Low | High | Mandatory safeguard flag in feedback (`FR-MENT-011`), coordinator escalation audit, and instant mentor suspension. |
| `RSK-ALU-09` | Stale recruiter accounts retaining access after leaving employer. | Medium | High | Instant revocation (`FR-EMP-011`) + periodic employer re-verification (`FR-EMP-013`). |
| `RSK-ALU-10` | `MOD-03` downtime during peak placement registration. | Low | High | Fail-closed eligibility check (`503`) with retryable `Idempotency-Key` (never falls back to unverified self-entered grades). |
| `RSK-ALU-11` | Conflicting student offer acceptances damaging employer relationships. | Medium | Medium | Automated multi-offer policy cap check (`FR-PLAC-018`) + formal renege/dispute workflow (`WF-ALU-26`). |
| `RSK-ALU-12` | System Admin over-privilege exposing sensitive CVs/ID proofs. | Low | Critical | `SoD-ALU-05` & `BR-ALU-15` denying `RL-A12` default `MOD-19` vault object read access. |

## 27. Assumptions and Open Questions

### 27.1 Key Assumptions (`ASM-ALU-01`–`ASM-ALU-06`)

- `ASM-ALU-01` (`E4`): `MOD-16` deploys inside the MSU DI FastAPI modular monolith with isolated `alumni_placement` schema and SQLite Termux test parity.
- `ASM-ALU-02` (`E4`): Historical numbering note in `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (earlier mapping Governance to `MOD-16`) is superseded by canonical `MOD-16 = Alumni & Placement Management` (`ORQ-ALU-012`).
- `ASM-ALU-03` (`E1`/`E4`): Public MSUB pages (`SRC-ALU-001`, `SRC-ALU-002`) confirm faculty/college placement cells exist, so `MOD-16` supports both decentralized department/faculty coordinators (`RL-A05`) and a central placement officer (`RL-A06`) without assuming a fixed university-wide hierarchy.
- `ASM-ALU-04` (`E4`): External recruiter authentication is federated via `MOD-19` scoped external principals.
- `ASM-ALU-05` (`E4`): Institutional multi-offer caps, mentorship approval steps, and retention durations are runtime configuration parameters, not hardcoded policy.
- `ASM-ALU-06` (`E4`): All CVs, offer letters, and ID proofs are stored in `MOD-19` encrypted object storage, never in SQL tables.

### 27.2 Open Questions (`ORQ-ALU-001`–`ORQ-ALU-012`)

| ORQ ID | Open Question | Impacted Section(s) | Required Decision Owner |
| :--- | :--- | :--- | :--- |
| `ORQ-ALU-001` | What official multi-offer policy (e.g., single-offer vs. tiered dream/super-dream upgrade rules) will govern campus placement cycles? | Sections 11.4, 12 (`BR-ALU-09`) | Central Placement Governance / Project Owner |
| `ORQ-ALU-002` | Should opportunity approval for department-specific drives require only `RL-A05` or dual sign-off with `RL-A06`? | Sections 11.4, 13 | University Placement Administration |
| `ORQ-ALU-003` | Does mentorship assignment require `RL-A07` coordinator confirmation after mentor acceptance, or mentor acceptance alone? | Section 11.2 (`FR-MENT-007`) | Alumni Relations Office |
| `ORQ-ALU-004` | Which documentary proofs are officially accepted for legacy alumni identity verification (`FR-ALUM-003`)? | Section 11.1 | Alumni Relations / Registrar |
| `ORQ-ALU-005` | What exact denominator (total graduating cohort from `MOD-03` vs. placement-registered students) will be the primary headline placement rate for NIRF/NAAC reporting? | Section 21 (`MET-ALU-07`) | `MOD-18` & Institutional IQAC |
| `ORQ-ALU-006` | Should `MOD-16` support employer-initiated campus visit fee references linked to `MOD-05`, or are campus drives strictly fee-free? | Sections 11.3, 18 | Finance (`MOD-05`) & Placement Office |
| `ORQ-ALU-007` | What employer re-verification validity period (proposed `24 months`) should apply before renewal is required? | Section 11.3 (`FR-EMP-013`) | Central Placement Officer |
| `ORQ-ALU-008` | What exact appeal governance workflow (`MOD-17`) applies when a student is placed on placement debarment hold (`FR-ELIG-011`)? | Section 11.5 | Student Affairs / `MOD-17` |
| `ORQ-ALU-009` | Will alumni chapters/associations require formal university registration codes from `MOD-17` before creation in `AlumniGroup`? | Section 11.1 (`FR-ALUM-010`) | Alumni Relations / `MOD-17` |
| `ORQ-ALU-010` | What exact DPDP retention periods apply to student CVs, rejected applications, and deactivated alumni records before automated purging? | Sections 15, 19 | Data Protection / Legal |
| `ORQ-ALU-011` | Should `NIC-2025` (6-digit) or `NIC-2008` / `ISIC Rev. 4` (5-digit) be the primary employer industry taxonomy? | Section 11.3 (`FR-EMP-004`) | `MOD-16` Architect |
| `ORQ-ALU-012` | When will `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be harmonized with canonical `MOD-13`–`MOD-17` numbering? | Section 6 (`ASM-ALU-02`) | Project Owner |

## 28. Future Enhancements

1. **Verifiable Digital Alumni Credentials (Phase 2):** Optional W3C Verifiable Credential issuance for verified alumni status and completed mentorship certificates coordinated with `MOD-01`/`MOD-19`.
2. **AI-Assisted Career & Mentor Matching (`SUB-AI-01` Phase 3):** Privacy-preserving skill-to-opportunity and mentor-to-student recommendations using only consented, non-PII profile tags.
3. **Employer ATS Webhook Connectors (Phase 3):** Standardized Schema.org / HR-Open webhook adapters for verified enterprise employers to sync shortlist and interview statuses automatically.
4. **Longitudinal Career Outcome Surveys (Phase 3):** Opt-in 1-year and 5-year post-graduation alumni career trajectory surveys feeding de-identified trends to `MOD-18`.

## 29. Traceability Matrix

| Functional Domain | Functional Requirements | Workflows | Primary Entities | API Endpoints | Test Scenarios | Acceptance Criteria |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| Alumni Profile, Directory, Events & Comms | `FR-ALUM-001`–`020` | `WF-ALU-01`–`05`, `WF-ALU-11` | `AlumniProfile`, `AlumniAcademicReference`, `AlumniVerification`, `AlumniPrivacyPreference`, `AlumniConsentRecord`, `AlumniProfessionalProfile`, `AlumniGroup`, `AlumniMembership`, `AlumniConnectionRequest`, `AlumniEngagementRecord` | `#1`–`#13` | `TS-ALU-001`–`004` | `AC-ALU-001`, `AC-ALU-002`, `AC-ALU-010` |
| Alumni Mentorship Programme | `FR-MENT-001`–`014` | `WF-ALU-06`–`10` | `MentorProfile`, `MentorshipApplication`, `MentorshipAssignment`, `MentorshipSession`, `MentorshipFeedback` | `#14`–`#20` | `TS-ALU-005`, `TS-ALU-006` | `AC-ALU-003`, `AC-ALU-004` |
| Employer & Organisation Management | `FR-EMP-001`–`014` | `WF-ALU-12`, `WF-ALU-13` | `Employer`, `EmployerContact`, `EmployerVerification`, `RecruiterAccount` | `#21`–`#26` | `TS-ALU-007`, `TS-ALU-008` | `AC-ALU-002`, `AC-ALU-005` |
| Placement & Career Opportunities | `FR-PLAC-001`–`022` | `WF-ALU-14`, `WF-ALU-15`, `WF-ALU-17`–`21` | `CareerOpportunity`, `OpportunityEligibilityRule`, `PlacementDrive`, `PlacementApplication`, `ApplicationStage`, `InterviewRecord`, `PlacementOffer`, `OfferDecision`, `InternshipRecord` | `#27`–`#30`, `#34`–`#40` | `TS-ALU-011`–`013` | `AC-ALU-007`, `AC-ALU-010` |
| Student Placement Eligibility | `FR-ELIG-001`–`012` | `WF-ALU-16` | `StudentEligibilityAssessment`, `OpportunityEligibilityRule` | `#31`–`#33` | `TS-ALU-009`, `TS-ALU-010`, `TS-ALU-018` | `AC-ALU-003`, `AC-ALU-006` |
| Outcomes, Contributions & Reporting | `FR-OUT-001`–`014` | `WF-ALU-22`–`26` | `PlacementOutcome`, `InternshipRecord`, `AlumniContributionReference`, `PlacementDispute`, `PlacementDocumentReference`, `PlacementAuditEvent`, `PlacementMetricSnapshot` | `#41`–`#46` | `TS-ALU-014`–`018` | `AC-ALU-008`, `AC-ALU-009`, `AC-ALU-011`, `AC-ALU-012` |

## 30. Glossary

| Term | Definition |
| :--- | :--- |
| **BOLA / IDOR** | Broken Object Level Authorization / Insecure Direct Object Reference — accessing another user's or employer's resource by manipulating an object ID. |
| **CTC** | Cost to Company — total annual compensation figure recorded in `NUMERIC(14,2)` on `PlacementOffer` and `PlacementOutcome`. |
| **DPDP Act 2023** | Digital Personal Data Protection Act, 2023 (India) governing consent, minimization, and data principal rights. |
| **ISIC Rev. 4 / NIC-2008** | UN International Standard Industrial Classification / India's National Industrial Classification used to categorize employer sectors. |
| **Legacy Alumni** | Graduate whose academic records predate digital `MOD-01`/`MOD-03` enrollment and require manual documentary verification. |
| **Placement Drive** | Coordinated single- or multi-round campus recruitment event run by a verified employer. |
| **SoD (Separation of Duties)** | Security control preventing a single actor from both submitting/contesting and independently approving/verifying a sensitive action. |

## 31. References

| Source ID | Classification | Title & Issuing Organization | Verified URL | Access Date |
| :--- | :--- | :--- | :--- | :--- |
| `SRC-ALU-001` | `E1` | Career Counselling & Placement Cell (Faculty of Commerce) — The Maharaja Sayajirao University of Baroda | `https://www.ccpc.msubaroda.ac.in/` | `2027-01-01` |
| `SRC-ALU-002` | `E1` | Training & Placement Officer (Polytechnic) — The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/academics/POLY/TrainingPlacementofficer` | `2027-01-01` |
| `SRC-ALU-003` | `E1` | International Standard Industrial Classification of All Economic Activities (ISIC), Rev. 4 — United Nations Statistics Division | `https://unstats.un.org/unsd/publication/seriesm/seriesm_4rev4e.pdf` | `2027-01-01` |
| `SRC-ALU-004` | `E1` | Schema.org `JobPosting` Vocabulary Specification — Schema.org | `https://schema.org/JobPosting` | `2027-01-01` |
| `SRC-ALU-005` | `E1` | OWASP Top 10 API Security Risks (2023 Edition) — OWASP Foundation | `https://api-security.owasp.org/editions/2023/en/0x11-t10/` | `2027-01-01` |
| `SRC-ALU-006` | `E1` | RFC 9457: Problem Details for HTTP APIs — IETF | `https://datatracker.ietf.org/doc/rfc9457/` | `2027-01-01` |
| `SRC-ALU-007` | `E1` | The Digital Personal Data Protection Act, 2023 — MeitY, Government of India | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` |
| `SRC-ALU-008` | `E4` | MSU DI Foundation `v1.0.0`, `WP-001` Research Register, and `MOD-02`–`MOD-15` Specifications — Divyesh Bambhaniya | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/placements/opportunities` -> `/api/v1/placements/opportunities` (6 occurrences); COR-03: `/api/v1/placements/applications` -> `/api/v1/placements/applications` (5 occurrences); COR-03: `/api/v1/placements/eligibility` -> `/api/v1/placements/eligibility` (2 occurrences); COR-03: `/api/v1/placements/employers` -> `/api/v1/placements/employers` (6 occurrences); COR-04: Realigned `1` AI Assistant references from `MOD-20` -> `SUB-AI-01`) without altering unrelated functional requirements.

> **Phase 02 P1 Harmonization Note (`MSU-DI-AUDIT-001`, `COR-05`, 2027-01-01):** All `MOD-16` tables under the canonical `alumni_placement` schema standardize exclusively on immutable `UUIDv7` (RFC 9562) surrogate primary keys per `docs/04_DATABASE/DATABASE_STRATEGY.md`; natural identifiers (`prn`, `employer_code`, `offer_ref`) remain indexed `UNIQUE` business attributes.
