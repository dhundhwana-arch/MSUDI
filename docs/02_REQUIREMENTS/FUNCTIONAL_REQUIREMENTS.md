# Functional Requirements Catalog — MSU DI

All functional requirements below conform to the structured schema in [requirements.schema.json](../../schemas/requirements.schema.json). Unless explicitly marked otherwise, runtime application requirements have status **`Planned`** in Version `1.0.0`.

## 1. Identity, Authentication & Access Control (`FR-AUTH`)

- **`FR-AUTH-001` — Unified Authentication & Session Management** (`Priority: Critical` | `Status: Planned`)
  - Support unique institutional user accounts authenticated via Argon2id password hashing, short-lived signed access tokens, and revocable rotating refresh tokens.
  - *Acceptance Criteria:* Passwords are never stored in plaintext; failed login throttling triggers after 5 consecutive failures; logout immediately revokes the active refresh token family.
- **`FR-AUTH-002` — Scoped RBAC Authorization** (`Priority: Critical` | `Status: Planned`)
  - Enforce Role-Based Access Control combined with organizational scope (Faculty, Department, Academic Term) so users access only authorized records.
  - *Acceptance Criteria:* Unauthorized cross-department mutations return HTTP `403` and generate an audit log entry.
- **`FR-AUTH-003` — Multi-Factor Authentication (MFA)** (`Priority: Critical` | `Status: Planned`)
  - Require TOTP (RFC 6238) or WebAuthn MFA for Examination, Finance, Admission, and System Administrator roles.
  - *Acceptance Criteria:* Privileged roles cannot complete session elevation without valid second-factor verification; recovery codes are hashed and single-use.

## 2. Student & Faculty Services (`FR-STUDENT`, `FR-FACULTY`)

- **`FR-STUDENT-001` — Unified Student Lifecycle Record** (`Priority: High` | `Status: Planned`)
  - Maintain a canonical synthetic student profile linked to program enrollment, semester registrations, academic standing, and status transitions (Active, On-Leave, Graduated, Withdrawn).
  - *Acceptance Criteria:* Every student has a unique immutable internal UUID and synthetic enrollment identifier; state transitions are recorded with timestamps and actor IDs.
- **`FR-STUDENT-002` — Student Self-Service Requests** (`Priority: Medium` | `Status: Planned`)
  - Allow students to submit and track requests for bonafide certificates, transcripts, and course add/drop approvals.
  - *Acceptance Criteria:* Each request follows a deterministic state machine (`Submitted -> Under Review -> Approved/Rejected`) with audit timestamps.
- **`FR-FACULTY-001` — Faculty Academic Operations** (`Priority: High` | `Status: Planned`)
  - Enable assigned faculty to view course rosters, record attendance sessions, and submit internal assessment marks within configured deadlines.
  - *Acceptance Criteria:* Faculty can modify attendance/marks only for assigned course sections while the submission window is open.

## 3. Academic & Examination Management (`FR-ACAD`, `FR-EXAM`)

- **`FR-ACAD-001` — Academic Structure & Curriculum Registry** (`Priority: High` | `Status: Planned`)
  - Model Faculties, Departments, Degree Programs, Credit Frameworks, Courses, Prerequisites, and Academic Terms.
  - *Acceptance Criteria:* Referential integrity prevents deleting active courses or terms referenced by student registrations.
- **`FR-EXAM-001` — Examination Registration & Hall Tickets** (`Priority: Critical` | `Status: Planned`)
  - Validate attendance and fee-clearance eligibility rules before generating verifiable exam registration records and hall tickets.
  - *Acceptance Criteria:* Ineligible registrations are blocked unless an authorized exception with mandatory justification is logged.
- **`FR-EXAM-002` — Separation-of-Duties Grading & Result Publication** (`Priority: Critical` | `Status: Planned`)
  - Enforce distinct roles for marks entry, moderation/verification, and final result publication; freeze published results with cryptographic hash integrity.
  - *Acceptance Criteria:* No single user account can enter, verify, and publish final examination grades; post-publication amendments require dual approval and immutable revision history.

## 4. Admissions & Financial Management (`FR-ADMIT`, `FR-FIN`)

- **`FR-ADMIT-001` — Admission Application & Merit Workflow** (`Priority: High` | `Status: Planned`)
  - Manage program intake windows, applicant submissions, document verification checklists, merit ranking rules, and seat allotment offers.
  - *Acceptance Criteria:* Seat allocations cannot exceed configured intake capacity; merit calculation rules are deterministic and reproducible.
- **`FR-FIN-001` — Immutable Financial Ledger & Fee Receipts** (`Priority: High` | `Status: Planned`)
  - Maintain an append-only double-entry-inspired fee ledger for tuition, examination, library, and hostel charges, with payment reconciliation via an isolated adapter interface.
  - *Acceptance Criteria:* Ledger rows cannot be updated or deleted; reversals require explicit compensating adjustment entries linked to the original transaction.

## 5. Administration, Research & Campus Services (`FR-DEPT`, `FR-ADMIN`, `FR-RES`, `FR-LIB`, `FR-HOSTEL`, `FR-WELFARE`)

- **`FR-DEPT-001` — Department Administration** (`Priority: Medium` | `Status: Planned`)
  - Support departmental course allocation, room/lab scheduling, and faculty approval queues.
- **`FR-ADMIN-001` — University Circulars & Governance Registry** (`Priority: Medium` | `Status: Planned`)
  - Publish versioned, timestamped official circulars and ordinances targeted by faculty, program, or institution-wide audience.
- **`FR-RES-001` — Research & Innovation Repository** (`Priority: Medium` | `Status: Planned`)
  - Track faculty/scholar research projects, funding grants, patents, publications, and ethics committee milestones.
- **`FR-LIB-001` — Library Catalog & Circulation** (`Priority: Medium` | `Status: Planned`)
  - Provide searchable catalog records, book/resource issue-return workflows, reservations, and automated overdue fine postings to `FR-FIN-001`.
- **`FR-HOSTEL-001` — Hostel & Residential Management** (`Priority: Medium` | `Status: Planned`)
  - Manage hostel capacity, room allotments, check-in/check-out records, mess fee linkages, and facility maintenance tickets.
- **`FR-WELFARE-001` — Student Welfare & Grievance Redressal** (`Priority: Medium` | `Status: Planned`)
  - Support scholarship tracking, confidential grievance submission with SLA timers, and welfare support scheduling.

## 6. Communication, Analytics & Artificial Intelligence (`FR-COMM`, `FR-ANALYTICS`, `FR-AI`)

- **`FR-COMM-001` — Multi-Channel Notification Engine** (`Priority: Medium` | `Status: Planned`)
  - Dispatch event-driven notifications (exam dates, fee deadlines, circular updates) via in-app inbox and pluggable email/SMS adapters with retry and delivery logging.
- **`FR-ANALYTICS-001` — Privacy-Preserving Institutional Analytics** (`Priority: Medium` | `Status: Planned`)
  - Generate aggregated metrics (enrollment trends, completion rates, resource occupancy) using anonymized or k-anonymous views without exposing raw individual PII.
- **`FR-AI-001` — Grounded Multilingual RAG Assistant** (`Priority: Medium` | `Status: Planned`)
  - Index verified public/authorized circulars, syllabi, and ordinances to answer queries in English, Gujarati, and Hindi with mandatory source citations and strict refusal when no supporting document exists.
  - *Acceptance Criteria:* Every AI answer includes document title/section citations; restricted PII tables are never indexed into the vector store.
