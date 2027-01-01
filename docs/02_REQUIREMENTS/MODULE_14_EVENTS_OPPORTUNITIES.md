# MODULE 14 — EVENTS & OPPORTUNITIES MANAGEMENT (MOD-14)

**Project:** MSU DI — MSU Digital Infrastructure (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`)
**Institution Context:** The Maharaja Sayajirao University of Baroda (Independent Research, Planning & Prototype Development — Not Officially Endorsed)
**Development ID:** `MSU-DI-DEV-014`
**Target File:** `docs/02_REQUIREMENTS/MODULE_14_EVENTS_OPPORTUNITIES.md`
**Version:** `1.0.0`
**Date:** `01 January 2027`
**Developer & Project Owner:** Divyesh Bambhaniya
**Repository:** `https://github.com/dhundhwana-arch/MSUDI` (`main`)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-SRS-MOD-14` |
| **Development ID** | `MSU-DI-DEV-014` |
| **Module Name** | MOD-14 — Events & Opportunities Management |
| **Version** | `1.0.0` |
| **Status** | Independent Research, Planning & Prototype Specification (`Draft — Pending Institutional Review`) |
| **Effective Date** | `01 January 2027` |
| **Author & Owner** | Divyesh Bambhaniya |
| **Evidence Baseline** | Repository `origin/main` (Foundation `v1.0.0`, `WP-001`, `MOD-02`–`MOD-13`), Public `msubaroda.ac.in` Events & SSIP 2.0 Pages, IETF RFC 5545 (iCalendar), W3C WCAG 2.2, IETF RFC 9457, DPDP Act 2023 |
| **Target Schema** | PostgreSQL `events` schema (with SQLite local Termux test parity) |
| **API Prefix** | `/api/v1/events/*`, `/api/v1/events/opportunities/*`, `/api/v1/events/organizers/*` |
| **UI / Visual Scope** | Strictly Excluded (Backend, Domain, Workflow, Data, API & Security Architecture Only) |

### Version History

| Version | Date | Author | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `01 January 2027` | Divyesh Bambhaniya | Initial complete implementation-ready Software Requirements Specification (SRS) for MOD-14 Events & Opportunities Management aligned with Foundation `v1.0.0` and `MOD-02`–`MOD-13`. |

## 2. Executive Summary

MOD-14 (**Events & Opportunities Management**) provides the centralized university-wide platform for discovering, governing, publishing, registering for, and verifying student participation across academic, cultural, technical, sports, research, career, entrepreneurship, and community-engagement opportunities. In a large multi-faculty university, high-value seminars, hackathons, fellowships, internships, workshops, and cultural/sports programmes are frequently scattered across departmental noticeboards and informal channels, resulting in missed student opportunities, untracked capacities, unverified external links, and zero institutional engagement intelligence.

MOD-14 operationalizes the core engagement lifecycle: **ONE UNIVERSITY → DISCOVER OPPORTUNITIES → REGISTER → PARTICIPATE → VERIFY OUTCOMES → BUILD STUDENT ENGAGEMENT**. Built on `IETF RFC 5545` iCalendar standards (`SRC-EVT-003`), `W3C WCAG 2.2` accessibility metadata (`SRC-EVT-004`), `IETF RFC 9457` API error semantics (`SRC-EVT-005`), and `DPDP Act 2023` data-minimization safeguards (`SRC-EVT-006`), MOD-14 delivers:

1. **Full Event Governance & 11-State Lifecycle:** Structured drafting, review, dual-control approval (`SoD-EVT-01`), publication, registration open/close windows, in-progress check-in, completion, archival, plus controlled rejection, rescheduling, and cancellation paths.
2. **Verified vs. External Opportunity Catalogue:** Strict six-state verification taxonomy (`VERIFIED_INSTITUTIONAL`, `VERIFIED_EXTERNAL`, `PENDING_REVIEW`, `UNVERIFIED`, `EXPIRED`, `WITHDRAWN`) guaranteeing unverified external postings are never misrepresented as officially endorsed by MSU.
3. **Concurrency-Safe Registration & Waitlist Engine:** Individual and group registrations with explainable zero-copy eligibility checks (`MOD-01`/`02`/`03`/`08`), atomic capacity locking preventing oversubscription races, deterministic FIFO waitlist promotion, and duplicate-registration prevention.
4. **Verifiable Participation & Strict Ecosystem Boundaries:** Tamper-evident participation certificate references without falsely claiming official academic credit (`MOD-03` owns academic credits; `MOD-15` owns research/IP; `MOD-16` owns placement/employment; `MOD-10` owns campus venue allocation; `MOD-13` owns notification delivery).
5. **Implementation-Ready Architecture:** `100` testable functional requirements (`FR-EVT-001`–`FR-EVT-100`), `13` non-functional requirements (`NFR-EVT-001`–`NFR-EVT-013`), `11` RBAC roles (`RL-V01`–`RL-V11`) with `4` SoD rules, `32` conceptual entities in the `events` schema, `44` REST API endpoints, `26` detailed workflows (`WF-EVT-01`–`WF-EVT-26`), `4` Mermaid diagrams, `12` engagement analytics metrics, `18` synthetic test scenarios (`Planned`), and `12` open institutional research questions.

## 3. Purpose and Objectives

Public pages on `msubaroda.ac.in` document university-level events (such as college sports festivals [`SRC-EVT-001`]) and student innovation/start-up initiatives (`SSIP 2.0 Policy`, Sports and Fitness Facilities [`SRC-EVT-002`]). However, unified digital event registration, organizer approval workflows, capacity/waitlist management, and external opportunity verification procedures are not publicly disclosed (`E3`). MOD-14 defines a configurable, modular architecture (`E4`) ready for institutional governance adoption.

| Objective ID | Objective Statement | Verification Mechanism |
| :--- | :--- | :--- |
| `OBJ-EVT-01` | Establish a single searchable discovery hub for university-organized events and verified external student opportunities across all `15` opportunity categories. | `FR-EVT-001`–`FR-EVT-026`, `FR-EVT-057`–`FR-EVT-064` |
| `OBJ-EVT-02` | Enforce accountable organizer onboarding, dual-control event approval, and transparent external opportunity verification so unverified postings are clearly labeled. | `FR-EVT-015`–`FR-EVT-026`, `FR-EVT-039`–`FR-EVT-048` |
| `OBJ-EVT-03` | Deliver atomic, concurrency-safe individual and group registration with explainable eligibility rules and automated waitlist promotion. | `FR-EVT-027`–`FR-EVT-038`, `FR-EVT-049`–`FR-EVT-056` |
| `OBJ-EVT-04` | Support verifiable participation, check-in, completion, and certificate reference records while preserving strict boundaries with `MOD-03`, `MOD-05`, `MOD-06`, `MOD-10`, `MOD-15`, and `MOD-16`. | `FR-EVT-073`–`FR-EVT-080`, Section 17 |
| `OBJ-EVT-05` | Protect participant privacy, prevent link/phishing abuse, and deliver anonymized engagement intelligence (`k >= 10`) to `MOD-18`. | `FR-EVT-081`–`FR-EVT-100`, Sections 22–23 |

## 4. Scope

MOD-14 supports `15` configurable university event and opportunity categories:
1. Academic seminars and conferences.
2. Workshops and training programmes.
3. Cultural festivals.
4. Sports and competitions.
5. Technical events and hackathons.
6. Research presentations.
7. Innovation challenges.
8. Student clubs and activities.
9. Internship opportunities (discovery & reference).
10. Career development programmes.
11. Scholarships and fellowships discovery references (`MOD-09` owns scholarship adjudication).
12. Entrepreneurship programmes.
13. Volunteering opportunities.
14. Community engagement.
15. University-level announcements and special events.

Functional scope covers: event lifecycle management, opportunity catalogue & verification, individual/group registration & waitlist concurrency, organizer verification & approval workflows, explainable zero-copy eligibility rules, faceted search & discovery, RFC 5545 calendar data & scheduling references, participation/certificate references, moderated feedback, security/anti-phishing controls, and anonymized engagement analytics.

## 5. Out-of-Scope

1. **Frontend & Visual Design:** Zero HTML/CSS/JS code, UI layouts, themes, color palettes, mockups, or screenshots.
2. **Campus Room/Venue Master Ownership:** Physical room inventory, booking conflict resolution, and facility maintenance belong to `MOD-10` (Hostel & Campus Management); MOD-14 holds only `EventVenueReference` links.
3. **Academic Credit & Official Attendance Ownership:** Participating in a MOD-14 event never automatically awards university academic credits (`MOD-03`) or alters official lecture attendance (`MOD-06`).
4. **Financial Transaction Processing:** Paid event registration fees (where authorized) are processed and reconciled exclusively by `MOD-05` (Fee & Financial Management); MOD-14 stores only `payment_reference_id`.
5. **Research Lifecycle & Placement Adjudication:** Research project/IP governance belongs to `MOD-15`; campus recruitment/placement drives and alumni employment records belong to `MOD-16`.
6. **Notification Delivery Infrastructure:** Email/SMS/Push/In-App delivery and template rendering belong exclusively to `MOD-13`.
7. **Fabricated Real Opportunities:** Zero invented real-world scholarships, internships, or live external application links.

## 6. Assumptions and Constraints

| ID | Assumption / Constraint | Evidence Class | Impact |
| :--- | :--- | :---: | :--- |
| `ASM-EVT-01` | Institutional approval chains (e.g., Faculty Coordinator → Department Coordinator → Event Approver) are configurable per faculty/department (`MOD-08`/`MOD-17`) rather than hardcoded to assumed MSUB titles. | `E4` | Adapts cleanly to official university SOPs when ratified. |
| `ASM-EVT-02` | Public MSUB pages confirm campus events and SSIP 2.0 student innovation activities (`SRC-EVT-001`, `SRC-EVT-002`); internal registration limits, certificate signing authorities, and external posting policies are unverified (`E3`). | `E1`/`E3` | Recorded as configurable parameters and open questions (`ORQ-EVT-001`–`012`). |
| `ASM-EVT-03` | Historical numbering note: `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` originally referenced Placements/OCAS under `MOD-14`; approved ecosystem architecture assigns `MOD-14` to Events & Opportunities Management and `MOD-16` to Alumni & Placement. Existing research register is preserved unmodified per governance. | `E4` | Harmonization deferred to documentation maintenance pass. |
| `ASM-EVT-04` | All event data, organizer IDs, external opportunity listings, and participant records in tests are 100% synthetic. | `E4` | Zero real student PII or live external URLs permitted in prototypes. |

## 7. Stakeholders and Roles

MOD-14 defines `11` least-privilege roles (`RL-V01`–`RL-V11`):

| Role ID | Role Name | Primary Responsibility | Record Visibility |
| :--- | :--- | :--- | :--- |
| `RL-V01` | **Student** | Discovers events/opportunities, checks eligibility, registers (individual/group), manages own waitlist/cancellation, bookmarks opportunities, checks in, downloads own certificate refs, submits feedback. | Published events/opportunities; own registrations, participation & certificate refs only. |
| `RL-V02` | **Faculty Member** | Discovers events, participates where eligible, acts as faculty mentor/sponsor for student-organized events (`MOD-07` ref). | Published events/opportunities; own sponsored/registered events. |
| `RL-V03` | **Event Organizer** | Verified student/club/unit organizer; drafts, submits, updates (pre-lock), manages check-in & completion for own events. | Own organized events & minimal participant check-in roster for own approved events only. |
| `RL-V04` | **Department Event Coordinator** | Coordinates events within their assigned `MOD-08` department; performs initial departmental review and venue coordination (`MOD-10`). | Events & organizers scoped to own `MOD-08` department. |
| `RL-V05` | **Institutional Event Administrator** | Manages event/opportunity categories, reminder policies, organizer verification, featured flags, and platform operations. | Catalogue & operational metadata; no unilateral bypass of `SoD-EVT-01` approval. |
| `RL-V06` | **Opportunity Reviewer** | Reviews institutional opportunity postings for accuracy, eligibility clarity, and deadline validity. | Opportunity submission queue & review history. |
| `RL-V07` | **Event Approver** | Authorized institutional authority approving, rejecting, publishing, rescheduling, or cancelling events (`SoD-EVT-01`). | Events routed to their approval scope; audited on all decisions. |
| `RL-V08` | **External Opportunity Reviewer** | Verifies external provider authenticity, official HTTPS source URLs, and anti-phishing checks before assigning `VERIFIED_EXTERNAL`. | External opportunity verification queue & provider records. |
| `RL-V09` | **Analytics Viewer** | Consumes anonymized engagement, participation, and feedback snapshots (`MOD-18` feed). | Aggregate `event_metric_snapshots` (`k >= 10`) only; zero student PII. |
| `RL-V10` | **System Administrator** | Manages infrastructure health, rate limits, feature flags, and backup/recovery; denied routine participant-list reads. | System config & health telemetry only. |
| `RL-V11` | **Security Auditor** | Read-only review of immutable `event_audit_events`, verification logs, and unauthorized access attempts. | Read-only across audit & security metadata; zero write authority. |

## 8. Event Management

### 8.1 Event Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Organizer creates event
    DRAFT --> UNDER_REVIEW: Submitted for review
    DRAFT --> CANCELLED: Organizer discards draft
    UNDER_REVIEW --> APPROVED: Event Approver approves
    UNDER_REVIEW --> DRAFT: Reviewer requests revision / rejects
    UNDER_REVIEW --> CANCELLED: Withdrawn during review
    APPROVED --> PUBLISHED: Authorized publication
    APPROVED --> CANCELLED: Cancelled pre-publish
    PUBLISHED --> REGISTRATION_OPEN: Registration window starts
    PUBLISHED --> CANCELLED: Cancelled with notices
    REGISTRATION_OPEN --> REGISTRATION_CLOSED: Deadline / capacity lock
    REGISTRATION_OPEN --> CANCELLED: Cancelled (notify registrants)
    REGISTRATION_CLOSED --> IN_PROGRESS: Event start time reached
    REGISTRATION_CLOSED --> REGISTRATION_OPEN: Authorized window extension
    REGISTRATION_CLOSED --> CANCELLED: Cancelled (notify registrants)
    IN_PROGRESS --> COMPLETED: Event concludes & check-in finalized
    IN_PROGRESS --> CANCELLED: Emergency abort
    COMPLETED --> ARCHIVED: Post-event feedback & retention window
    CANCELLED --> ARCHIVED: Archival after notice window
    ARCHIVED --> [*]
```

### 8.2 Event Management Functional Requirements (`FR-EVT-001`–`FR-EVT-014`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-001` | The system shall allow verified organizers (`RL-V03`, `RL-V04`, `RL-V05`) to create an `Event` in `DRAFT` state with a globally unique reference ID (`EVT-YYYY-NNNNNN`) backed by a UUIDv7 primary key. | `RL-V03`, `RL-V04` | Must | `TS-EVT-001` |
| `FR-EVT-002` | Every event shall capture: multilingual titles/descriptions (`en`/`gu`/`hi`), `event_category_id`, `organizer_id`, `department_id` (`MOD-08`), delivery mode (`OFFLINE`, `ONLINE`, `HYBRID`), venue reference (`MOD-10`) or validated HTTPS meeting link, UTC start/end timestamps, registration open/close timestamps, capacity, group-size limits, and waitlist toggle. | `RL-V03`, `RL-V04` | Must | `TS-EVT-001` |
| `FR-EVT-003` | The system shall validate temporal invariants on create/update: `reg_open_at < reg_close_at <= starts_at < ends_at`, rejecting inverted timestamps with `422 Unprocessable Entity`. | System | Must | `TS-EVT-001` |
| `FR-EVT-004` | The system shall enforce the deterministic event lifecycle (`DRAFT`, `UNDER_REVIEW`, `APPROVED`, `PUBLISHED`, `REGISTRATION_OPEN`, `REGISTRATION_CLOSED`, `IN_PROGRESS`, `COMPLETED`, `ARCHIVED`, plus `CANCELLED` and revision-to-`DRAFT`), rejecting invalid transitions with `409 Conflict`. | System | Must | `TS-EVT-002`, `TS-EVT-003` |
| `FR-EVT-005` | Material changes (date/time, venue, capacity reduction below confirmed count, eligibility tightening) on a `PUBLISHED` or `REGISTRATION_OPEN` event shall require re-approval (`RL-V07`) and trigger rescheduling notifications via `MOD-13`. | `RL-V03`, `RL-V07`, `MOD-13` | Must | `TS-EVT-009` |
| `FR-EVT-006` | Capacity reduction below `confirmed_count` shall be strictly blocked (`409 ERR_EVT_CAPACITY_BELOW_CONFIRMED`) to protect already-confirmed participants. | System | Must | `TS-EVT-005` |
| `FR-EVT-007` | Authorized rescheduling (`RL-V07`/`RL-V04`) shall increment `schedule_sequence_no`, preserve prior timestamps in `event_schedules`, emit `MOD-13` rescheduling notices, and allow registered students penalty-free cancellation. | `RL-V07`, `MOD-13` | Must | `TS-EVT-009` |
| `FR-EVT-008` | Authorized cancellation (`RL-V07`/`RL-V05`) shall require a mandatory `cancel_reason`, record `EventCancellation`, transition all active registrations to `EVENT_CANCELLED`, notify all registrants/waitlisted users via `MOD-13`, and emit refund-trigger references to `MOD-05` if paid. | `RL-V07`, `MOD-05`, `MOD-13` | Must | `TS-EVT-008` |
| `FR-EVT-009` | Scheduled lifecycle transitions (`PUBLISHED` → `REGISTRATION_OPEN` → `REGISTRATION_CLOSED` → `IN_PROGRESS`) shall execute automatically via an idempotent scheduler worker using UTC timestamps. | System | Must | `TS-EVT-010` |
| `FR-EVT-010` | Completed or cancelled events shall transition to `ARCHIVED` after the configurable post-event window (proposed default: `30` days), becoming read-only historical records. | System | Should | `TS-EVT-010` |
| `FR-EVT-011` | Event attachments (brochures, rules PDFs) shall store validated metadata in `event_attachment_references` with MIME allowlist, magic-byte validation, and `MOD-19` malware scanning prior to public visibility. | `RL-V03`, `MOD-19` | Must | `TS-EVT-001` |
| `FR-EVT-012` | The system shall maintain an immutable revision history of all event metadata changes in `event_audit_events`. | System | Must | `TS-EVT-018` |
| `FR-EVT-013` | Paid events shall reference an authorized `MOD-05` fee head (`fee_head_ref`) and never collect or store payment card/UPI credentials inside MOD-14. | `RL-V04`, `MOD-05` | Must | `TS-EVT-017` |
| `FR-EVT-014` | Events involving student clubs or cross-departmental teams shall record explicit `faculty_sponsor_subject_id` (`MOD-07` reference) before submission for review. | `RL-V03`, `MOD-07` | Must | `TS-EVT-001` |

## 9. Opportunity Management

### 9.1 Opportunity Verification Taxonomy

| Verification Status | Meaning & Institutional Representation Rule | Who Can Assign |
| :--- | :--- | :--- |
| `VERIFIED_INSTITUTIONAL` | Officially organized or formally verified by an authorized university unit/department. | `RL-V06` / `RL-V07` |
| `VERIFIED_EXTERNAL` | External opportunity whose provider domain, official HTTPS source URL, and legitimacy passed review; clearly labeled **External Opportunity — Not Operated by MSU**. | `RL-V08` |
| `PENDING_REVIEW` | Submitted opportunity awaiting reviewer inspection; **hidden** from public student discovery. | System (on submit) |
| `UNVERIFIED` | Draft or flagged opportunity lacking verification; **never** displayed as institutionally endorsed (hidden or strictly badged if internal preview). | System / `RL-V08` |
| `EXPIRED` | Past `application_deadline` or `expires_at`; excluded from active discovery by default. | System (scheduler) |
| `WITHDRAWN` | Removed due to provider cancellation, broken/unsafe URL, or abuse report. | `RL-V06`, `RL-V08`, `RL-V05` |

### 9.2 Opportunity Functional Requirements (`FR-EVT-015`–`FR-EVT-026`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-015` | The system shall maintain a configurable `Opportunity` catalogue covering `10` core opportunity types: Internships, Research Programmes, Scholarships (discovery ref), Fellowships, Competitions, Training Programmes, Conferences, Entrepreneurship, Volunteering, and Employment/Career Development. | `RL-V05`, `RL-V06` | Must | `TS-EVT-011` |
| `FR-EVT-016` | Every opportunity record shall store: `opportunity_code` (`OPP-YYYY-NNNNNN`), multilingual title/description, `opportunity_category_id`, `provider_id`, eligibility rules, qualifications, `application_deadline`, location/remote mode, application method (`EXTERNAL_URL`, `MODULE_REF`, `INTERNAL_FORM`), required document list, `official_source_url`, `verification_status`, `publication_status`, `expires_at`, and contact reference. | `RL-V03`, `RL-V06` | Must | `TS-EVT-011` |
| `FR-EVT-017` | Every external opportunity shall undergo mandatory review by `RL-V08` (External Opportunity Reviewer) recorded in `opportunity_verifications` before reaching `VERIFIED_EXTERNAL` and `PUBLISHED` state. | `RL-V08` | Must | `TS-EVT-011`, `TS-EVT-012` |
| `FR-EVT-018` | The system shall strictly prohibit presenting any `UNVERIFIED` or `PENDING_REVIEW` opportunity as officially endorsed by MSU; API responses shall always emit explicit `verification_status` and `endorsement_disclaimer_code`. | System | Must | `TS-EVT-012` |
| `FR-EVT-019` | All `official_source_url` and `application_url` fields shall pass strict URL validation: `https://` scheme required, punycode/IDN homograph detection, private-IP/SSRF blocklist, and `MOD-19` malicious-domain blocklist check. | System, `MOD-19` | Must | `TS-EVT-013` |
| `FR-EVT-020` | Opportunities past `application_deadline` or `expires_at` shall automatically transition to `EXPIRED` via scheduled sweeper and drop from active student discovery queries. | System | Must | `TS-EVT-010` |
| `FR-EVT-021` | Students (`RL-V01`) shall be able to bookmark active opportunities in `opportunity_bookmarks` and opt in to deadline reminders dispatched via `MOD-13`. | `RL-V01`, `MOD-13` | Should | `TS-EVT-011` |
| `FR-EVT-022` | When a student initiates an external or cross-module application from MOD-14, the system shall log an optional opaque `OpportunityApplicationReference` (`student_subject_id`, `opportunity_id`, `initiated_at`) for personal tracking without capturing external passwords or resumes owned by `MOD-16`. | `RL-V01` | Should | `TS-EVT-011` |
| `FR-EVT-023` | Scholarship and welfare opportunities shall link strictly as discovery references to `MOD-09` (`application_method = MODULE_REF`) without duplicating scholarship application forms. | `RL-V06`, `MOD-09` | Must | `TS-EVT-017` |
| `FR-EVT-024` | Research and innovation opportunities shall respect `MOD-15` ownership; campus placement/job opportunities shall reference `MOD-16` without duplicating placement drives. | `RL-V06`, `MOD-15`, `MOD-16` | Must | `TS-EVT-017` |
| `FR-EVT-025` | `RL-V08` or `RL-V05` shall be able to immediately mark a compromised or reported external opportunity `WITHDRAWN`, hiding it from discovery and alerting `MOD-19` if phishing/fraud is suspected. | `RL-V08`, `MOD-19` | Must | `TS-EVT-013` |
| `FR-EVT-026` | `OpportunityProvider` records shall track provider verification history, domain trust status, and withdrawal/flag count to assist `RL-V08` during future reviews. | `RL-V08` | Should | `TS-EVT-011` |

## 10. Registration and Participation

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-027` | The system shall allow eligible authenticated students/faculty (`RL-V01`/`RL-V02`) to submit individual registrations for `REGISTRATION_OPEN` events via an idempotent endpoint (`Idempotency-Key`). | `RL-V01`, `RL-V02` | Must | `TS-EVT-004`, `TS-EVT-005` |
| `FR-EVT-028` | The system shall support team/group registrations (e.g., hackathons, sports teams) enforcing `min_team_size` and `max_team_size`, validating eligibility of every member via `MOD-01` `subject_id` references, and requiring member confirmation before locking team seats. | `RL-V01` | Must | `TS-EVT-004` |
| `FR-EVT-029` | The system shall prevent duplicate active registrations per `(event_id, participant_subject_id)` via a partial unique database index (`WHERE status IN ('PENDING_PAYMENT','CONFIRMED','WAITLISTED')`), returning `409 Conflict`. | System | Must | `TS-EVT-004` |
| `FR-EVT-030` | Registration capacity checks shall execute inside an atomic database transaction using row-level locking (`SELECT ... FOR UPDATE` on `event_capacities` or optimistic version retry) so concurrent last-seat requests never oversubscribe `max_capacity`. | System | Must | `TS-EVT-005` |
| `FR-EVT-031` | When `confirmed_count == max_capacity` and `waitlist_enabled == true`, eligible overflow registrations shall atomically enter `WAITLISTED` with a monotonic FIFO `waitlist_position` in `event_waitlists`. | System | Must | `TS-EVT-007` |
| `FR-EVT-032` | When a `CONFIRMED` participant cancels before the cancellation cutoff, the system shall atomically decrement `confirmed_count`, promote the lowest-position `WAITLISTED` entry to `CONFIRMED` (or `PENDING_PAYMENT` with hold TTL for paid events), and notify the promoted student via `MOD-13`. | System, `MOD-13` | Must | `TS-EVT-007`, `TS-EVT-008` |
| `FR-EVT-033` | Paid event registrations shall enter `PENDING_PAYMENT` with a configurable seat-hold TTL (proposed default: `15` minutes) and transition to `CONFIRMED` only upon verified signed payment confirmation callback from `MOD-05`. | System, `MOD-05` | Must | `TS-EVT-017` |
| `FR-EVT-034` | Every registration state change (`PENDING_PAYMENT`, `CONFIRMED`, `WAITLISTED`, `CANCELLED_BY_USER`, `EVENT_CANCELLED`, `CHECKED_IN`, `COMPLETED`, `NO_SHOW`) shall append an immutable row to `event_registration_status_history`. | System | Must | `TS-EVT-018` |
| `FR-EVT-035` | Organizers (`RL-V03`, `RL-V04`) shall be able to access participant rosters **strictly for their own approved events** with data-minimized fields (registration code, participant display name, department code, registration status — never raw phone/home address unless explicitly authorized). | `RL-V03`, `RL-V04` | Must | `TS-EVT-014` |
| `FR-EVT-036` | The system shall generate a cryptographically signed, event-scoped check-in token (`HMAC-SHA256`) per confirmed registration to support verifiable on-site or online check-in (`EventAttendanceReference`). | System, `RL-V03` | Must | `TS-EVT-016` |
| `FR-EVT-037` | Check-in shall be permitted only while the event is `IN_PROGRESS` (or within configurable pre-start check-in grace window, proposed default: `60` minutes) and strictly for `CONFIRMED` participants. | `RL-V03`, System | Must | `TS-EVT-016` |
| `FR-EVT-038` | Students shall be able to view their complete chronological registration and participation history across academic years via `GET /api/v1/events/registrations/me`. | `RL-V01` | Must | `TS-EVT-004` |

## 11. Organizer and Approval Management

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-039` | Any user or student body wishing to organize university events shall register an `OrganizerProfileReference` linked to their `MOD-01` identity, `MOD-08` department/faculty, and (for student organizers) a `MOD-07` faculty sponsor reference. | `RL-V03`, `RL-V04` | Must | `TS-EVT-001` |
| `FR-EVT-040` | `RL-V04` (Department Event Coordinator) or `RL-V05` (Institutional Event Administrator) shall verify organizer profiles (`VERIFIED`, `SUSPENDED`, `REVOKED`) before an organizer can submit events for review. | `RL-V04`, `RL-V05` | Must | `TS-EVT-003` |
| `FR-EVT-041` | Submitting an event (`DRAFT` → `UNDER_REVIEW`) shall lock core draft fields and route the event to the configured review chain (`RL-V04` departmental review → `RL-V07` Event Approver). | `RL-V03`, System | Must | `TS-EVT-002` |
| `FR-EVT-042` | The system shall enforce Segregation of Duties (`SoD-EVT-01`) prohibiting the event creator/organizer (`created_by`) from approving or publishing their own event (`CHECK approver_subject_id <> created_by`). | System | Must | `TS-EVT-002`, `TS-EVT-003` |
| `FR-EVT-043` | Reviewers and approvers (`RL-V04`, `RL-V07`) shall record structured `EventReview` / `EventApproval` decisions (`APPROVED`, `REVISION_REQUESTED`, `REJECTED`) with mandatory remarks on rejection or revision. | `RL-V04`, `RL-V07` | Must | `TS-EVT-002` |
| `FR-EVT-044` | Publication (`APPROVED` → `PUBLISHED`) shall create an immutable `EventPublication` record and trigger configured `MOD-13` announcements/reminders; unauthorized direct publication attempts shall return `403 Forbidden`. | `RL-V07`, `RL-V05` | Must | `TS-EVT-003` |
| `FR-EVT-045` | Multi-faculty or university-wide events shall require elevated `RL-V07` institutional approval (`MOD-17` scope binding) rather than single-department approval. | `RL-V07`, `MOD-17` | Must | `TS-EVT-003` |
| `FR-EVT-046` | Suspending an organizer (`RL-V05`) for policy violations shall block new submissions immediately and flag their active `UNDER_REVIEW` events for `RL-V07` inspection. | `RL-V05` | Should | `TS-EVT-003` |
| `FR-EVT-047` | Every organizer verification, event submission, review remark, approval, rejection, publication, and cancellation shall append an immutable record in `event_audit_events`. | System | Must | `TS-EVT-018` |
| `FR-EVT-048` | Approval workflow roles shall remain 100% data-driven and configurable per department/faculty without hardcoding assumed MSUB administrative titles. | `RL-V05` | Must | `TS-EVT-002` |

## 12. Eligibility Management

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-049` | Organizers and administrators shall define declarative, explainable `EventEligibilityRule` and `OpportunityEligibilityRule` predicates supporting: enrollment status (`ACTIVE`, `APPLICANT`, `ALUMNI`), faculty ID, department ID (`MOD-08`), programme (`MOD-03`), academic year/semester, approved age bounds (where legally justified), prior participation prerequisites, and custom skill/qualification flags. | `RL-V03`, `RL-V06` | Must | `TS-EVT-006` |
| `FR-EVT-050` | Eligibility evaluation shall query authoritative student attributes just-in-time from `MOD-01`, `MOD-02`, `MOD-03`, and `MOD-08` via read-only contracts without copying student academic or identity tables into MOD-14. | System | Must | `TS-EVT-006`, `TS-EVT-017` |
| `FR-EVT-051` | When a student fails eligibility, the API shall return a deterministic, human-readable list of unmet rule criteria (`unmet_rules[]`) without leaking unrelated internal attributes. | System | Must | `TS-EVT-006` |
| `FR-EVT-052` | MOD-14 shall **never** independently make academic standing, disciplinary, or scholarship-eligibility determinations; any disciplinary/academic restriction flag must be read strictly as an authoritative boolean from `MOD-03`/`MOD-17`. | System | Must | `TS-EVT-006` |
| `FR-EVT-053` | Students may invoke a dry-run eligibility pre-check (`GET /api/v1/events/{event_id}/eligibility-check`) prior to registration opening so they know in advance whether they qualify. | `RL-V01` | Should | `TS-EVT-006` |
| `FR-EVT-054` | Eligibility rules on a `REGISTRATION_OPEN` event cannot be tightened retroactively to invalidate already-`CONFIRMED` registrations (`409 Conflict`). | System | Must | `TS-EVT-006` |
| `FR-EVT-055` | For group registrations, the eligibility engine shall evaluate every team member individually and report per-member pass/fail reasons clearly. | System | Must | `TS-EVT-006` |
| `FR-EVT-056` | If an upstream attribute source (`MOD-03`/`MOD-08`) is temporarily unavailable during registration, the system shall fail closed (`503 ERR_EVT_ELIGIBILITY_SOURCE_UNAVAILABLE`) rather than bypassing eligibility rules. | System | Must | `TS-EVT-017` |

## 13. Event Discovery

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-057` | The system shall provide unified full-text and faceted search across `PUBLISHED` events and `VERIFIED_*` opportunities filtering by keyword/title, category, department (`MOD-08`), date range, delivery mode (`OFFLINE`/`ONLINE`/`HYBRID`), location, registration status, verification status, and caller eligibility. | `RL-V01`, `RL-V02` | Must | `TS-EVT-001`, `TS-EVT-012` |
| `FR-EVT-058` | Discovery endpoints shall support deterministic sorting by `upcoming_start_asc`, `deadline_asc`, `recently_published_desc`, and `featured_priority_desc`, with cursor-based pagination. | `RL-V01`, `RL-V02` | Must | `TS-EVT-001` |
| `FR-EVT-059` | Expired opportunities (`EXPIRED`) and archived/cancelled events shall be excluded from default active discovery feeds unless explicitly requested via historical archive filters. | System | Must | `TS-EVT-010` |
| `FR-EVT-060` | `RL-V05` (Institutional Event Administrator) may flag verified events as `featured` with an expiry timestamp (`featured_until`); unverified external opportunities can never be featured. | `RL-V05` | Should | `TS-EVT-012` |
| `FR-EVT-061` | Discovery payloads shall support multilingual fields (`en`/`gu`/`hi`) with deterministic fallback to `en` and WCAG 2.2 accessibility metadata (plain-text summaries, alt-text fields for posters, captioning/accessibility-support indicators [`SRC-EVT-004`]). | System | Must | `TS-EVT-001` |
| `FR-EVT-062` | Public/student discovery responses shall **never** expose private participant counts beyond safe capacity indicators (`seats_remaining` / `waitlist_open`) or any registrant personal details. | System | Must | `TS-EVT-014` |
| `FR-EVT-063` | Tag-based indexing (`event_tags`) shall support cross-cutting discovery (e.g., `AI`, `SSIP`, `INTER_FACULTY`, `CULTURAL`, `SPORTS`) with controlled tag normalization. | `RL-V03`, `RL-V05` | Should | `TS-EVT-001` |
| `FR-EVT-064` | Discovery endpoints shall expose a read-only feed consumable by `SUB-AI-01` (AI University Assistant) restricted strictly to `PUBLISHED` and verified items so AI recommendations never surface unapproved drafts or unverified links. | `MOD-20`, System | Should | `TS-EVT-012` |

## 14. Calendar and Scheduling

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-065` | The system shall expose RFC 5545-compliant iCalendar (`.ics` `VEVENT`) export endpoints for individual events and a student's registered events, including `UID`, `SEQUENCE`, `DTSTART`/`DTEND` with `Asia/Kolkata` (`TZID`), and `METHOD:CANCEL` on cancellation (`SRC-EVT-003`). | `RL-V01`, `RL-V02` | Must | `TS-EVT-009` |
| `FR-EVT-066` | All schedule timestamps shall be persisted in UTC and converted consistently using IANA timezone `Asia/Kolkata` (or event-configured timezone for virtual international conferences). | System | Must | `TS-EVT-009` |
| `FR-EVT-067` | The system shall support multi-session and recurring events in `event_schedules` using bounded RFC 5545 `RRULE` specifications (capped at max `52` occurrences per series). | `RL-V03`, `RL-V04` | Should | `TS-EVT-001` |
| `FR-EVT-068` | For physical campus venues, MOD-14 shall store only an `EventVenueReference` (`mod10_venue_id`, `mod10_booking_ref`) validated against `MOD-10`; MOD-14 shall never claim ownership of campus room allocation. | `RL-V03`, `MOD-10` | Must | `TS-EVT-017` |
| `FR-EVT-069` | During registration, the system shall check for overlapping `CONFIRMED` MOD-14 event schedules for the student and return a non-blocking `schedule_conflict_warning` (or block if event policy marks `exclusive_attendance = true`). | System | Should | `TS-EVT-004` |
| `FR-EVT-070` | When an event is rescheduled or cancelled, MOD-14 shall update `event_schedules`, increment `sequence_no`, notify `MOD-10` venue booking references (if linked), and dispatch updated calendar/reminder events to `MOD-13`. | System, `MOD-10`, `MOD-13` | Must | `TS-EVT-008`, `TS-EVT-009` |
| `FR-EVT-071` | Organizers shall configure `EventReminderPolicy` offsets (e.g., `24h` and `1h` before `starts_at`) which MOD-14 translates into scheduled notification events emitted to `MOD-13`. | `RL-V03`, `MOD-13` | Must | `TS-EVT-017` |
| `FR-EVT-072` | Calendar feeds shall exclude internal organizer contact details and non-public draft events. | System | Must | `TS-EVT-014` |

## 15. Participation and Achievement Records

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-073` | The system shall record verified check-in and attendance confirmation in `event_attendance_references` (`CHECKED_IN`, `ATTENDED_FULL`, `PARTIAL`, `ABSENT`) strictly scoped to the event (never altering `MOD-06` academic lecture attendance). | `RL-V03`, `RL-V04` | Must | `TS-EVT-016` |
| `FR-EVT-074` | Upon event completion (`COMPLETED`), organizers (`RL-V03`/`RL-V04`) shall finalize participant outcomes (`COMPLETED`, `NO_SHOW`, and optional structured `AWARD_RECOGNITION` such as 1st/2nd/3rd place or Best Paper) in `event_participant_references`. | `RL-V03`, `RL-V04` | Must | `TS-EVT-016` |
| `FR-EVT-075` | Participation certificates (`EventCertificateReference`) shall be issuable **only** for participants with verified `COMPLETED` status and **only** by an authorized issuing authority (`RL-V04`/`RL-V07` sign-off), never for `NO_SHOW` or `CANCELLED` registrations. | `RL-V04`, `RL-V07` | Must | `TS-EVT-016` |
| `FR-EVT-076` | Every `EventCertificateReference` shall store a unique `certificate_code`, cryptographic SHA-256 verification hash, issuing authority reference, `issued_at`, and `revocation_status`, plus a public/authenticated verification endpoint returning strictly minimal authenticity metadata. | System | Must | `TS-EVT-016` |
| `FR-EVT-077` | Every certificate reference and participation record shall carry an explicit non-academic-credit metadata flag (`confers_academic_credit = false`); official academic credits/transcripts remain exclusively owned by `MOD-03`. | System | Must | `TS-EVT-016`, `TS-EVT-017` |
| `FR-EVT-078` | Research presentation or innovation-challenge awards shall link to `MOD-15` via read-only achievement references without transferring research IP or thesis records into MOD-14. | `RL-V04`, `MOD-15` | Must | `TS-EVT-017` |
| `FR-EVT-079` | Authorized approvers (`RL-V07`) may revoke an erroneously issued certificate reference with a mandatory `revocation_reason`, updating verification checks immediately and logging `CERTIFICATE_REVOKED`. | `RL-V07` | Must | `TS-EVT-016`, `TS-EVT-018` |
| `FR-EVT-080` | Students (`RL-V01`) shall be able to export a verifiable list of their own completed MOD-14 participation and achievement references for portfolio/co-curricular use. | `RL-V01` | Should | `TS-EVT-016` |

## 16. Feedback and Evaluation

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-081` | Participants with verified `CHECKED_IN` or `COMPLETED` status shall be able to submit one post-event feedback entry in `event_feedback` (overall rating `1`–`5`, content relevance `1`–`5`, organization quality `1`–`5`, optional sanitized comment) within a configurable window (proposed default: `14` days post-completion). | `RL-V01`, `RL-V02` | Must | `TS-EVT-015` |
| `FR-EVT-082` | Organizers (`RL-V03`) may submit structured post-event retrospective feedback (attendance observations, venue/logistics notes) stored separately from student ratings. | `RL-V03` | Should | `TS-EVT-015` |
| `FR-EVT-083` | Where an event enables anonymous feedback, MOD-14 shall enforce one-submission-per-participant using a salted per-event `participant_feedback_hash` without storing raw `student_subject_id` in the feedback row. | System | Must | `TS-EVT-015` |
| `FR-EVT-084` | Feedback comments shall pass input sanitization, profanity/abuse moderation flags, and rate limiting; `RL-V04`/`RL-V05` may hide abusive comments from organizer views while retaining original audit hashes. | `RL-V04`, `RL-V05` | Should | `TS-EVT-015` |
| `FR-EVT-085` | Aggregate feedback summaries shall suppress cohorts with fewer than `k = 10` responses (`suppressed_small_n = true`) to protect participant anonymity. | System | Must | `TS-EVT-015` |
| `FR-EVT-086` | Feedback submission shall be strictly blocked for users who did not attend (`NO_SHOW`, `CANCELLED`, or unregistered — `403 ERR_EVT_FEEDBACK_INELIGIBLE`) to prevent rating manipulation. | System | Must | `TS-EVT-015` |
| `FR-EVT-087` | Event effectiveness scores combining attendance ratio (`attended / confirmed`), completion rate, and aggregate ratings shall be computed for `RL-V04`, `RL-V05`, and `RL-V09`. | System | Should | `TS-EVT-015` |
| `FR-EVT-088` | Duplicate feedback submissions for the same `(event_id, participant)` shall be rejected with `409 Conflict`. | System | Must | `TS-EVT-015` |

## 17. Module Integration and Ownership

### 17.1 Ecosystem Integration Matrix

| Module | Authoritative Ownership | MOD-14 Relationship | Integration Contract & Failure Handling |
| :--- | :--- | :--- | :--- |
| **`MOD-01`** | Student & Staff Digital Identity, SSO | Participant & organizer identity references | Read-only JWT & subject validation; fail closed (`401`/`503`) on auth failure. |
| **`MOD-02`** | Admission | Admission-related event eligibility refs (e.g., orientation, counseling) | Read-only applicant eligibility check; zero admission record writes. |
| **`MOD-03`** | Academic Management | Programme, semester & academic standing refs | Read-only eligibility check; MOD-14 never grants academic credits (`FR-EVT-077`). |
| **`MOD-05`** | Fee & Financial Management | Authorized paid-event payment refs | `MOD-05` processes payment/refunds & returns signed callback; MOD-14 holds `payment_ref_id` only. |
| **`MOD-06`** | Attendance Management | No ownership transfer; approved co-curricular refs only | Event check-in lives in `events.event_attendance_references`; optional read-only ref if `MOD-06` queries condonation evidence. |
| **`MOD-07`** | Faculty Portal | Faculty organizer & student-event sponsor refs | Validates active faculty `subject_id` for event sponsorship (`FR-EVT-014`). |
| **`MOD-08`** | Department Management | Department & faculty hierarchy refs | Scopes organizers, coordinators (`RL-V04`), discovery filters, and eligibility rules. |
| **`MOD-09`** | Scholarship & Student Welfare | Welfare & scholarship opportunity discovery refs | Discovery pointer (`MODULE_REF`) only; zero welfare/scholarship form storage. |
| **`MOD-10`** | Hostel & Campus Management | Campus venue & facility booking refs | Stores `mod10_venue_id` & `mod10_booking_ref`; notifies `MOD-10` on reschedule/cancel. |
| **`MOD-11`** | Library Management | Library workshop & orientation event coordination | Library units publish events via standard `RL-V03`/`RL-V04` workflow. |
| **`MOD-12`** | Student Help Desk | Event-related support tickets | Students raise event disputes/support tickets in `MOD-12` referencing `event_code`. |
| **`MOD-13`** | Notifications & Communication | Reminders, confirmations, waitlist promotions, reschedules, cancellations | Async CloudEvents outbox emission to `MOD-13`; zero SMTP/SMS logic in MOD-14. |
| **`MOD-14`** | **Events & Opportunities** | **Primary Owner** | Owns events, opportunities, verifications, registrations, waitlists, check-in, feedback & certificate refs. |
| **`MOD-15`** | Research & Innovation | Research programme & innovation project ownership | Discovery refs & post-event award links; `MOD-15` owns grants/IP/publications. |
| **`MOD-16`** | Alumni & Placement | Career, internship & alumni opportunity refs | Discovery refs to `MOD-16`; MOD-14 never owns campus recruitment/employment records. |
| **`MOD-17`** | Administrative Management | Institutional governance & approval authority refs | Provides configurable approval scope policies for university-wide events. |
| **`MOD-18`** | University Analytics | Approved aggregate engagement analytics | Receives anonymized `EventMetricSnapshot` batches (`k >= 10`, zero student PII). |
| **`MOD-19`** | Cybersecurity & Digital Trust | Malware scanning, URL/phishing blocklist & security incidents | Scans event attachments, validates external URLs, receives fraud/phishing escalations. |
| **`SUB-AI-01`** | AI University Assistant | Read-only opportunity discovery assistance | Queries `PUBLISHED` & `VERIFIED_*` discovery feed only (`FR-EVT-064`). |

### 17.2 Mandatory Ownership Boundaries

1. MOD-14 owns event, opportunity, registration, waitlist, and participation workflow records.
2. MOD-14 does not own student/faculty identity (`MOD-01`).
3. MOD-14 does not own academic credits, grades, or official lecture attendance (`MOD-03`/`MOD-06`).
4. MOD-14 does not own financial transactions or refund ledgers (`MOD-05`).
5. MOD-14 does not own campus room allocation (`MOD-10`).
6. MOD-14 does not own research lifecycle/IP records (`MOD-15`) or placement/employment records (`MOD-16`).
7. `MOD-13` owns notification delivery; `MOD-17` owns administrative governance; `MOD-18` owns enterprise analytics.

## 18. RBAC and Permissions

### 18.1 Role-Permission Matrix (`RL-V01`–`RL-V11`)

Legend: `C` = Create, `R` = Read, `U` = Update, `D` = Cancel/Withdraw, `Own` = Own records only, `Dept` = Assigned `MOD-08` department scope, `Pub` = Published/Verified only, `Agg` = Anonymized aggregate only, `—` = Denied.

| Resource / Capability | `RL-V01` Student | `RL-V02` Faculty | `RL-V03` Organizer | `RL-V04` Dept Coord | `RL-V05` Inst Admin | `RL-V06` Opp Rev | `RL-V07` Evt Appr | `RL-V08` Ext Opp Rev | `RL-V09` Analytics | `RL-V10` Sys Admin | `RL-V11` Sec Auditor |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Events (Draft & Edit)** | `—` | `—` | `CRU (Own)` | `CRU (Dept)` | `CRU` | `—` | `R (Scope)` | `—` | `—` | `—` | `R (Meta)` |
| **Events (Discovery)** | `R (Pub)` | `R (Pub)` | `R (Pub+Own)` | `R (Pub+Dept)` | `R (All)` | `R (Pub)` | `R (All)` | `R (Pub)` | `R (Agg)` | `—` | `R (Meta)` |
| **Event Review / Approval** | `—` | `—` | `—` | `U (Review)` | `—` | `—` | `U (Appr)` | `—` | `—` | `—` | `R` |
| **Publish / Reschedule / Cancel** | `—` | `—` | `—` | `U (Req)` | `U (Pub)` | `—` | `UD (Scope)` | `—` | `—` | `—` | `R` |
| **Registrations & Waitlist** | `CRD (Own)` | `CRD (Own)` | `R (Own Evt)` | `R (Dept Evt)` | `R (Meta)` | `—` | `R (Meta)` | `—` | `—` | `—` | `R (Meta)` |
| **Participant Roster & Check-in** | `—` | `—` | `RU (Own Evt)` | `RU (Dept)` | `—` | `—` | `—` | `—` | `—` | `—` | `R (Audit)` |
| **Certificate References** | `R (Own)` | `R (Own)` | `C (Draft)` | `CU (Issue)` | `R` | `—` | `UD (Issue/Rev)` | `—` | `—` | `—` | `R` |
| **Opportunities (Institutional)** | `R (Pub)` | `R (Pub)` | `C (Draft)` | `CRU (Dept)` | `CRU` | `UD (Verify)` | `U (Appr)` | `R` | `—` | `—` | `R` |
| **Opportunities (External)** | `R (Ver)` | `R (Ver)` | `C (Submit)` | `C (Submit)` | `RD` | `R` | `—` | `UD (Verify)` | `—` | `—` | `R` |
| **Feedback** | `CR (Own)` | `CR (Own)` | `R (Agg)` | `RU (Mod)` | `RU (Mod)` | `—` | `R (Agg)` | `—` | `R (Agg)` | `—` | `R (Audit)` |
| **Audit Events & Metrics** | `—` | `—` | `—` | `R (Dept Agg)` | `R (Agg)` | `—` | `R (Agg)` | `—` | `R (Agg)` | `R (Health)` | `R (All Audit)` |

### 18.2 Mandatory Segregation of Duties (`SoD-EVT-01`–`SoD-EVT-04`)

1. **`SoD-EVT-01` (Event Approval Independence):** An organizer (`created_by`) shall never approve or publish their own event (`CHECK approver_subject_id <> created_by`).
2. **`SoD-EVT-02` (External Opportunity Verification Independence):** The submitter of an external opportunity shall never assign `VERIFIED_EXTERNAL` to their own submission (`CHECK verified_by <> submitted_by`).
3. **`SoD-EVT-03` (Participant Privacy Isolation):** `RL-V10` (System Administrator) and `RL-V09` (Analytics Viewer) have zero routine access to individual participant rosters or personal registration details.
4. **`SoD-EVT-04` (Auditor Read-Only):** `RL-V11` (Security Auditor) holds strictly read-only privileges across audit tables with zero write or approval permissions.

## 19. Data Architecture

MOD-14 defines **`32` conceptual entities** within the PostgreSQL `events` schema (with SQLite local test parity).

### 19.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    EVENT_CATEGORIES ||--o{ EVENTS : categorizes
    ORGANIZER_PROFILE_REFERENCES ||--o{ EVENT_ORGANIZERS : staffs
    EVENTS ||--o{ EVENT_ORGANIZERS : managed_by
    EVENTS ||--o{ EVENT_SCHEDULES : scheduled_via
    EVENTS ||--o{ EVENT_VENUE_REFERENCES : hosted_at
    EVENTS ||--o{ EVENT_ELIGIBILITY_RULES : restricts
    EVENTS ||--|| EVENT_CAPACITIES : limits
    EVENTS ||--o{ EVENT_REGISTRATIONS : receives
    EVENT_REGISTRATIONS ||--o{ EVENT_REGISTRATION_STATUS_HISTORY : tracks
    EVENT_REGISTRATIONS ||--o| EVENT_WAITLISTS : queues_in
    EVENT_REGISTRATIONS ||--o{ EVENT_PARTICIPANT_REFERENCES : includes
    EVENT_PARTICIPANT_REFERENCES ||--o| EVENT_ATTENDANCE_REFERENCES : checks_in
    EVENT_PARTICIPANT_REFERENCES ||--o| EVENT_CERTIFICATE_REFERENCES : earns
    EVENTS ||--o{ EVENT_REVIEWS : reviewed_by
    EVENTS ||--o{ EVENT_APPROVALS : approved_by
    EVENTS ||--o| EVENT_PUBLICATIONS : published_as
    EVENTS ||--o| EVENT_CANCELLATIONS : cancelled_by
    EVENTS ||--o{ EVENT_FEEDBACK : evaluated_by
    OPPORTUNITY_CATEGORIES ||--o{ OPPORTUNITIES : classifies
    OPPORTUNITY_PROVIDERS ||--o{ OPPORTUNITIES : offers
    OPPORTUNITIES ||--o{ OPPORTUNITY_VERIFICATIONS : verified_via
    OPPORTUNITIES ||--o{ OPPORTUNITY_BOOKMARKS : saved_by
```

### 19.2 Conceptual Entity Catalogue (`32` Entities)

| # | Entity Name (Table) | Purpose | Primary Key | Key Attributes & Constraints | Relationships | Owner / Privacy / Retention |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `Event` (`events`) | Core university event master record. | `event_id` (UUIDv7) | `event_code` (UNIQUE `EVT-YYYY-NNNNNN`), `category_id`, `department_id` (`MOD-08`), `delivery_mode`, `title_en/gu/hi`, `desc_en/gu/hi`, `current_status`, `reg_open_at`, `reg_close_at`, `is_paid`, `fee_head_ref`, `is_featured`, `featured_until`, `created_by`, `version`. | FK `category_id`; 1:1 `event_capacities`. | `MOD-14` / Public (when published) / `7` yrs |
| 2 | `EventCategory` (`event_categories`) | Configurable taxonomy of 15 event categories. | `category_id` (UUID) | `category_code` (UNIQUE), `name_en/gu/hi`, `is_active`. | 1:N `events`. | `MOD-14` / Public / Indefinite |
| 3 | `OrganizerProfileReference` (`organizer_profile_references`) | Verified organizer entity/club/unit profile. | `organizer_profile_id` (UUID) | `owner_subject_id` (`MOD-01`), `department_id` (`MOD-08`), `faculty_sponsor_subject_id` (`MOD-07`), `organizer_type`, `verification_status`, `verified_by`, `verified_at`. | 1:N `event_organizers`. | `MOD-14` / Internal / `5` yrs |
| 4 | `EventOrganizer` (`event_organizers`) | Maps verified organizers/co-organizers to an event. | `event_organizer_id` (UUID) | `event_id`, `organizer_profile_id`, `role_in_event` (`LEAD`, `CO_ORGANIZER`), UNIQUE(`event_id`, `organizer_profile_id`). | FK `event_id`, `organizer_profile_id`. | `MOD-14` / Internal / `7` yrs |
| 5 | `EventVenueReference` (`event_venue_references`) | Campus venue ref (`MOD-10`) or validated online link. | `venue_ref_id` (UUID) | `event_id`, `venue_type` (`CAMPUS_MOD10`, `ONLINE`, `EXTERNAL`), `mod10_venue_id`, `mod10_booking_ref`, `online_meeting_url_https`, `accessibility_notes`. | FK `event_id`. | `MOD-14` / Public or Reg-Only / `5` yrs |
| 6 | `EventSchedule` (`event_schedules`) | UTC start/end sessions, timezone & RFC 5545 `RRULE`. | `schedule_id` (UUIDv7) | `event_id`, `session_title`, `starts_at`, `ends_at` (`CHECK ends_at > starts_at`), `timezone`, `rrule_string`, `sequence_no`. | FK `event_id`. | `MOD-14` / Public / `7` yrs |
| 7 | `EventEligibilityRule` (`event_eligibility_rules`) | Declarative zero-copy eligibility criteria for an event. | `elig_rule_id` (UUID) | `event_id`, `rule_type`, `operator`, `allowed_values_json`, `explanation_en/gu/hi`. | FK `event_id`. | `MOD-14` / Public Config / `7` yrs |
| 8 | `EventCapacity` (`event_capacities`) | Atomic seat counter & concurrency lock target. | `event_id` (UUIDv7) | `max_capacity` (`>= 1`), `confirmed_count`, `pending_payment_count`, `waitlist_enabled`, `max_waitlist`, `min_team_size`, `max_team_size`, `version`, `CHECK (confirmed_count + pending_payment_count <= max_capacity)`. | 1:1 `events`. | `MOD-14` / Internal Ops / `7` yrs |
| 9 | `EventRegistration` (`event_registrations`) | Individual or group registration record. | `registration_id` (UUIDv7) | `registration_code` (UNIQUE), `event_id`, `lead_subject_id` (`MOD-01`), `registration_type` (`INDIVIDUAL`, `GROUP`), `team_name`, `current_status`, `payment_ref_id` (`MOD-05`), `hold_expires_at`, `idempotency_key`, `created_at`. | FK `event_id`; 1:N `event_participant_references`. | `MOD-14` / Internal PII / `5` yrs + anonymize |
| 10 | `EventRegistrationStatusHistory` (`event_registration_status_history`) | Immutable audit trail of registration state changes. | `reg_hist_id` (UUIDv7) | `registration_id`, `from_status`, `to_status`, `changed_by`, `reason`, `changed_at`. | FK `registration_id`. | `MOD-14` / Internal Audit / `5` yrs |
| 11 | `EventWaitlist` (`event_waitlists`) | Monotonic FIFO waitlist queue for full events. | `waitlist_id` (UUIDv7) | `event_id`, `registration_id` (UNIQUE), `waitlist_position` (UNIQUE per event), `status` (`WAITING`, `PROMOTED`, `EXPIRED`, `CANCELLED`), `promoted_at`. | FK `event_id`, `registration_id`. | `MOD-14` / Internal Ops / `3` yrs |
| 12 | `EventParticipantReference` (`event_participant_references`) | Individual participant link (enforces unique per event). | `participant_ref_id` (UUIDv7) | `registration_id`, `event_id`, `subject_id` (`MOD-01`), `member_confirmed`, `outcome_status`, `award_title`, partial UNIQUE(`event_id`, `subject_id`) for active states. | FK `registration_id`, `event_id`. | `MOD-14` / Internal PII / `5` yrs |
| 13 | `EventAttendanceReference` (`event_attendance_references`) | Event-scoped check-in & attendance verification (never `MOD-06`). | `attendance_ref_id` (UUIDv7) | `participant_ref_id` (UNIQUE), `checkin_token_hash`, `attendance_status`, `checked_in_at`, `verified_by_subject_id`. | FK `participant_ref_id`. | `MOD-14` / Internal PII / `5` yrs |
| 14 | `EventApproval` (`event_approvals`) | Formal `SoD-EVT-01` approval decision record. | `approval_id` (UUIDv7) | `event_id`, `approver_subject_id` (`CHECK <> created_by`), `approval_scope`, `decision`, `remarks`, `decided_at`. | FK `event_id`. | `MOD-14` / Audit / `7` yrs |
| 15 | `EventReview` (`event_reviews`) | Departmental/coordinator pre-approval review record. | `review_id` (UUIDv7) | `event_id`, `reviewer_subject_id`, `review_stage`, `recommendation`, `remarks`, `reviewed_at`. | FK `event_id`. | `MOD-14` / Internal Audit / `7` yrs |
| 16 | `EventPublication` (`event_publications`) | Publication authorization timestamp & snapshot digest. | `publication_id` (UUIDv7) | `event_id`, `published_by_subject_id`, `snapshot_sha256`, `published_at`. | FK `event_id`. | `MOD-14` / Audit / `7` yrs |
| 17 | `EventCancellation` (`event_cancellations`) | Authorized cancellation justification & downstream sync status. | `cancellation_id` (UUIDv7) | `event_id` (UNIQUE), `cancelled_by_subject_id`, `cancel_reason`, `mod05_refund_notified`, `mod13_notified`, `cancelled_at`. | FK `event_id`. | `MOD-14` / Audit / `7` yrs |
| 18 | `EventFeedback` (`event_feedback`) | Post-event participant/organizer evaluation. | `feedback_id` (UUIDv7) | `event_id`, `feedback_role` (`PARTICIPANT`, `ORGANIZER`), `participant_feedback_hash` (UNIQUE per event), `overall_rating`, `content_rating`, `org_rating`, `comment_text`, `moderation_status`, `submitted_at`. | FK `event_id`. | `MOD-14` / Anonymized / `3` yrs |
| 19 | `EventCertificateReference` (`event_certificate_references`) | Verifiable participation/award certificate reference (`confers_academic_credit = false`). | `certificate_ref_id` (UUIDv7) | `certificate_code` (UNIQUE), `participant_ref_id`, `certificate_type`, `verification_sha256`, `issued_by_subject_id`, `confers_academic_credit` (`FALSE`), `revocation_status`, `revocation_reason`, `issued_at`. | FK `participant_ref_id`. | `MOD-14` / Verifiable Ref / Indefinite |
| 20 | `Opportunity` (`opportunities`) | Configurable institutional or external student opportunity. | `opportunity_id` (UUIDv7) | `opportunity_code` (UNIQUE `OPP-YYYY-NNNNNN`), `category_id`, `provider_id`, `title_en/gu/hi`, `desc_en/gu/hi`, `location_mode`, `application_method`, `official_source_url`, `verification_status`, `publication_status`, `endorsement_disclaimer_code`, `submitted_by`, `expires_at`. | FK `category_id`, `provider_id`. | `MOD-14` / Public (when verified) / `5` yrs |
| 21 | `OpportunityCategory` (`opportunity_categories`) | Taxonomy of 10 opportunity types. | `category_id` (UUID) | `category_code` (UNIQUE), `name_en/gu/hi`, `is_active`. | 1:N `opportunities`. | `MOD-14` / Public / Indefinite |
| 22 | `OpportunityProvider` (`opportunity_providers`) | Institutional unit or external organization offering opportunities. | `provider_id` (UUID) | `provider_name`, `provider_type` (`INSTITUTIONAL`, `EXTERNAL`), `official_domain`, `trust_status`, `flag_count`. | 1:N `opportunities`. | `MOD-14` / Public/Internal / `7` yrs |
| 23 | `OpportunityEligibilityRule` (`opportunity_eligibility_rules`) | Declarative eligibility & qualification criteria for opportunities. | `opp_elig_id` (UUID) | `opportunity_id`, `rule_type`, `allowed_values_json`, `required_docs_json`. | FK `opportunity_id`. | `MOD-14` / Public Config / `5` yrs |
| 24 | `OpportunityVerification` (`opportunity_verifications`) | Dual-control verification audit (`SoD-EVT-02`) for opportunities. | `verification_id` (UUIDv7) | `opportunity_id`, `reviewer_subject_id` (`CHECK <> submitted_by`), `assigned_status`, `url_safety_checked`, `remarks`, `verified_at`. | FK `opportunity_id`. | `MOD-14` / Audit / `7` yrs |
| 25 | `OpportunityApplicationReference` (`opportunity_application_references`) | Student's personal tracking pointer for initiated applications. | `app_ref_id` (UUIDv7) | `opportunity_id`, `student_subject_id` (`MOD-01`), `target_module_or_url`, `initiated_at`, UNIQUE(`opportunity_id`, `student_subject_id`). | FK `opportunity_id`. | `MOD-14` / Internal PII / `3` yrs |
| 26 | `OpportunityDeadline` (`opportunity_deadlines`) | Multi-stage deadline milestones (e.g., abstract, final submission). | `deadline_id` (UUID) | `opportunity_id`, `milestone_name`, `due_at_utc`, `is_final_deadline`. | FK `opportunity_id`. | `MOD-14` / Public / `5` yrs |
| 27 | `OpportunityBookmark` (`opportunity_bookmarks`) | Student saved opportunities + reminder preference. | `bookmark_id` (UUIDv7) | `opportunity_id`, `student_subject_id`, `remind_before_hours`, `created_at`, UNIQUE(`opportunity_id`, `student_subject_id`). | FK `opportunity_id`. | `MOD-14` / Internal PII / Until removed |
| 28 | `EventAttachmentReference` (`event_attachment_references`) | Scanned object-storage reference for event/opportunity docs. | `attachment_id` (UUIDv7) | `parent_type` (`EVENT`, `OPPORTUNITY`), `parent_id`, `storage_object_key`, `detected_mime`, `sha256_digest`, `malware_scan_status`, `alt_text`. | Logical FK to event/opportunity. | `MOD-14` / Public (when clean) / `5` yrs |
| 29 | `EventTag` (`event_tags`) | Normalized discovery tags across events & opportunities. | `tag_id` (UUID) | `parent_type`, `parent_id`, `tag_slug`, UNIQUE(`parent_type`, `parent_id`, `tag_slug`). | Logical FK. | `MOD-14` / Public / `5` yrs |
| 30 | `EventReminderPolicy` (`event_reminder_policies`) | Configurable pre-event reminder offsets for `MOD-13`. | `reminder_policy_id` (UUID) | `event_id`, `offset_minutes_before`, `target_audience` (`CONFIRMED`, `WAITLISTED`), `mod13_dispatch_status`. | FK `event_id`. | `MOD-14` / Internal Ops / `3` yrs |
| 31 | `EventAuditEvent` (`event_audit_events`) | Immutable SHA-256 hash-chained governance & security log. | `audit_event_id` (UUIDv7) | `event_type`, `entity_type`, `entity_id`, `actor_subject_id`, `actor_role_code`, `payload_diff_json`, `prev_hash`, `record_hash`, `occurred_at`. | Logical ref to all entities. | `MOD-14` / Security Audit / `7` yrs WORM |
| 32 | `EventMetricSnapshot` (`event_metric_snapshots`) | Anonymized engagement KPI snapshots (`k >= 10`) for `MOD-18`. | `snapshot_id` (UUIDv7) | `period_type`, `period_start`, `period_end`, `department_id`, `category_id`, `total_events`, `total_registrations`, `total_participants`, `cancellation_rate_pct`, `avg_rating`, `suppressed_small_n`. | Logical ref. | `MOD-14` / Anonymized Aggregate / `7` yrs |

## 20. API Specification

MOD-14 defines **`44` conceptual REST endpoints** (`/api/v1/*`, JSON UTF-8, `MOD-01` JWT, `Idempotency-Key`, `If-Match` ETag, RFC 9457 errors).

### 20.1 Events, Organizers & Approval Endpoints (`1`–`15`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/events/organizers` | Register an organizer profile with `MOD-08`/`MOD-07` refs. | `RL-V01`–`RL-V04` | **Req:** `department_id`, `faculty_sponsor_subject_id?`, `organizer_type`. **Res:** `201 Created`. | Validates `MOD-08`/`MOD-07` refs (`422`). Audit: `ORGANIZER_REGISTERED`. |
| 2 | `POST` | `/api/v1/events/organizers/{id}/verify` | Verify, suspend, or revoke an organizer profile. | `RL-V04`, `RL-V05` | **Req:** `decision`, `reason`. **Res:** `200 OK`. | Dept-scoped for `RL-V04` (`403`). Audit: `ORGANIZER_VERIFIED`. |
| 3 | `POST` | `/api/v1/events` | Create a new event in `DRAFT` state. | `RL-V03`, `RL-V04`, `RL-V05` | **Req:** Event metadata, schedule, venue ref, capacity, eligibility rules. **Res:** `201 Created` (`event_id`, `event_code`). | Verified organizer required; temporal invariant checks (`422`). Audit: `EVENT_CREATED`. |
| 4 | `GET` | `/api/v1/events` | Search & discover published events with facets & cursor pagination. | `RL-V01`–`RL-V09` | **Query:** `q`, `category`, `dept_id`, `mode`, `from`, `to`, `eligible_only`, `sort`, `cursor`. **Res:** `200 OK`. | Excludes drafts/expired for `RL-V01`; zero private roster data. |
| 5 | `GET` | `/api/v1/events/{event_id}` | Retrieve full event details, capacity availability & schedule. | `RL-V01`–`RL-V08` | **Res:** `200 OK` + `ETag` (`seats_remaining`, `waitlist_open`). | Drafts restricted to organizer/reviewers (`403`/`404`). |
| 6 | `PATCH` | `/api/v1/events/{event_id}` | Update editable event metadata (`If-Match`). | `RL-V03` (Own), `RL-V04`, `RL-V05` | **Req:** `If-Match`, updated fields. **Res:** `200 OK`. | Material edits post-publish require re-approval (`409`); capacity floor check. Audit: `EVENT_UPDATED`. |
| 7 | `POST` | `/api/v1/events/{event_id}/submit` | Submit `DRAFT` event to `UNDER_REVIEW`. | `RL-V03` (Own), `RL-V04` | **Req:** `If-Match`. **Res:** `200 OK` (`UNDER_REVIEW`). | Requires valid schedule, venue ref & sponsor (`422`). Audit: `EVENT_SUBMITTED`. |
| 8 | `POST` | `/api/v1/events/{event_id}/review` | Record departmental review recommendation. | `RL-V04` | **Req:** `recommendation`, `remarks`. **Res:** `201 Created`. | Dept-scoped (`403`). Audit: `EVENT_REVIEWED`. |
| 9 | `POST` | `/api/v1/events/{event_id}/approve` | Approve or reject/return event (`SoD-EVT-01`). | `RL-V07` | **Req:** `decision` (`APPROVE`/`REJECT`/`REVISION`), `remarks`. **Res:** `200 OK`. | `403` if `approver == created_by`. Audit: `EVENT_DECISION_RECORDED`. |
| 10 | `POST` | `/api/v1/events/{event_id}/publish` | Publish an `APPROVED` event (`EventPublication`). | `RL-V07`, `RL-V05` | **Req:** `If-Match`. **Res:** `200 OK` (`PUBLISHED`). | Blocked if not `APPROVED` (`409`). Audit: `EVENT_PUBLISHED`. |
| 11 | `POST` | `/api/v1/events/{event_id}/reschedule` | Reschedule a published event & notify registrants via `MOD-13`. | `RL-V07`, `RL-V04` | **Req:** `If-Match`, `new_starts_at`, `new_ends_at`, `reason`. **Res:** `200 OK` (`sequence_no`). | Increments iCal sequence; triggers `MOD-13` & `MOD-10`. Audit: `EVENT_RESCHEDULED`. |
| 12 | `POST` | `/api/v1/events/{event_id}/cancel` | Cancel an event with mandatory reason & downstream sync. | `RL-V07`, `RL-V05` | **Req:** `If-Match`, `cancel_reason`. **Res:** `200 OK` (`CANCELLED`). | Triggers `MOD-13` notices & `MOD-05` refund refs. Audit: `EVENT_CANCELLED`. |
| 13 | `POST` | `/api/v1/events/{event_id}/complete` | Mark `IN_PROGRESS` event `COMPLETED` & finalize outcomes. | `RL-V03` (Own), `RL-V04` | **Req:** `If-Match`, `completion_summary`. **Res:** `200 OK` (`COMPLETED`). | Enables feedback & certificate issuance. Audit: `EVENT_COMPLETED`. |
| 14 | `POST` | `/api/v1/events/{event_id}/attachments/presign` | Register & upload scanned event brochure/rules PDF. | `RL-V03` (Own), `RL-V04` | **Req:** `filename`, `mime_type`, `sha256_digest`, `alt_text`. **Res:** `201 Created`. | Allowlist + async `MOD-19` malware scan. Audit: `ATTACHMENT_REGISTERED`. |
| 15 | `GET` | `/api/v1/events/{event_id}/calendar.ics` | Download RFC 5545 iCalendar file for event. | `RL-V01`–`RL-V08` | **Res:** `200 OK` (`text/calendar; charset=utf-8`). | Includes `TZID=Asia/Kolkata` & `SEQUENCE`. |

### 20.2 Registration, Waitlist, Participation & Certificates (`16`–`28`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 16 | `GET` | `/api/v1/events/{event_id}/eligibility-check` | Dry-run zero-copy eligibility check for caller. | `RL-V01`, `RL-V02` | **Res:** `200 OK` (`eligible`, `unmet_rules[]`). | Queries `MOD-01`/`02`/`03`/`08`; `503` fail-closed. |
| 17 | `POST` | `/api/v1/events/{event_id}/registrations` | Register individual or team with atomic capacity locking. | `RL-V01`, `RL-V02` | **Req:** `Idempotency-Key`, `registration_type`, `team_name?`, `member_subject_ids?[]`. **Res:** `201 Created` (`CONFIRMED`/`WAITLISTED`/`PENDING_PAYMENT`). | Dup check (`409`), eligibility (`403`), atomic lock. Audit: `REGISTRATION_CREATED`. |
| 18 | `GET` | `/api/v1/events/registrations/me` | List caller's own registration & participation history. | `RL-V01`, `RL-V02` | **Query:** `status`, `cursor`. **Res:** `200 OK`. | Strict `subject_id == caller`. |
| 19 | `POST` | `/api/v1/events/registrations/{reg_id}/confirm-member` | Team member confirms inclusion in a group registration. | `RL-V01` (Invited member) | **Res:** `200 OK`. | Validates member eligibility (`403`). Audit: `TEAM_MEMBER_CONFIRMED`. |
| 20 | `POST` | `/api/v1/events/registrations/{reg_id}/cancel` | Cancel own registration & trigger atomic waitlist promotion. | `RL-V01`/`RL-V02` (Own) | **Req:** `reason?`. **Res:** `200 OK` (`CANCELLED_BY_USER`). | Promotes next `WAITLISTED` FIFO; emits `MOD-13`. Audit: `REGISTRATION_CANCELLED`. |
| 21 | `GET` | `/api/v1/events/{event_id}/participants` | Retrieve minimized participant roster for own approved event. | `RL-V03` (Own), `RL-V04` (Dept) | **Query:** `status`, `cursor`. **Res:** `200 OK`. | Strictly `403` for students, other organizers & `RL-V10`. Audit: `ROSTER_ACCESSED`. |
| 22 | `GET` | `/api/v1/events/{event_id}/waitlist` | Inspect ordered FIFO waitlist for own event. | `RL-V03` (Own), `RL-V04` (Dept) | **Res:** `200 OK` ordered waitlist positions. | `403` unauthorized. |
| 23 | `POST` | `/api/v1/events/{event_id}/check-in` | Verify signed check-in token and record participant attendance. | `RL-V03` (Own), `RL-V04` (Dept) | **Req:** `checkin_token` or `registration_code`. **Res:** `200 OK` (`CHECKED_IN`). | Valid only during `IN_PROGRESS`/grace window; `409` duplicate. Audit: `PARTICIPANT_CHECKED_IN`. |
| 24 | `PATCH` | `/api/v1/events/{event_id}/participants/{pid}/outcome` | Record completion status & optional award recognition. | `RL-V03` (Own), `RL-V04` (Dept) | **Req:** `outcome_status`, `award_title?`. **Res:** `200 OK`. | Requires verified check-in for `COMPLETED` (`422`). Audit: `OUTCOME_RECORDED`. |
| 25 | `POST` | `/api/v1/events/{event_id}/certificates/issue` | Issue verifiable `EventCertificateReference` for completed participants. | `RL-V04`, `RL-V07` | **Req:** `participant_ref_ids[]`, `certificate_type`. **Res:** `201 Created`. | Blocks `NO_SHOW`/`CANCELLED` (`422`); sets `confers_academic_credit=false`. Audit: `CERTIFICATES_ISSUED`. |
| 26 | `POST` | `/api/v1/events/certificates/{cert_code}/revoke` | Revoke an erroneously issued certificate reference. | `RL-V07` | **Req:** `revocation_reason`. **Res:** `200 OK` (`REVOKED`). | Mandatory reason. Audit: `CERTIFICATE_REVOKED`. |
| 27 | `GET` | `/api/v1/events/certificates/{cert_code}/verify` | Verify authenticity & revocation status of a certificate code. | Public / Authenticated | **Res:** `200 OK` (`valid`, `event_title`, `issued_at`, `confers_academic_credit: false`). | Returns minimal verification metadata only; rate-limited. |
| 28 | `POST` | `/api/v1/events/payments/callback` | Signed `MOD-05` callback confirming paid event registration. | Signed `MOD-05` Service | **Req:** `payment_ref_id`, `registration_id`, `status`, HMAC header. **Res:** `200 OK`. | `401` invalid HMAC; idempotent confirmation. Audit: `PAYMENT_CONFIRMED`. |

### 20.3 Opportunities, Bookmarks, Feedback, Analytics & Audit (`29`–`44`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 29 | `POST` | `/api/v1/events/opportunities` | Submit a new institutional or external opportunity (`PENDING_REVIEW`). | `RL-V03`, `RL-V04`, `RL-V05`, `RL-V06` | **Req:** Title, category, provider, deadlines, `official_source_url`, eligibility rules. **Res:** `201 Created`. | HTTPS & `MOD-19` URL safety check (`422`). Audit: `OPPORTUNITY_SUBMITTED`. |
| 30 | `GET` | `/api/v1/events/opportunities` | Search & filter verified active opportunities (sorted by deadline). | `RL-V01`–`RL-V09`, `MOD-20` | **Query:** `q`, `category`, `verification_status`, `remote`, `deadline_before`, `cursor`. **Res:** `200 OK`. | Returns `VERIFIED_*` & non-expired only for `RL-V01`/`MOD-20`. |
| 31 | `GET` | `/api/v1/events/opportunities/{opp_id}` | Retrieve full opportunity details, deadlines & verification badge. | `RL-V01`–`RL-V08` | **Res:** `200 OK` (always includes `verification_status` + disclaimer code). | Drafts/unverified restricted to reviewers (`403`/`404`). |
| 32 | `POST` | `/api/v1/events/opportunities/{opp_id}/verify` | Assign verification status (`VERIFIED_INSTITUTIONAL` / `VERIFIED_EXTERNAL` / `UNVERIFIED`). | `RL-V06` (Inst), `RL-V08` (Ext) | **Req:** `assigned_status`, `url_safety_checked`, `remarks`. **Res:** `200 OK`. | Enforces `SoD-EVT-02` (`403` self-verify). Audit: `OPPORTUNITY_VERIFIED`. |
| 33 | `POST` | `/api/v1/events/opportunities/{opp_id}/publish` | Publish a verified opportunity to student discovery. | `RL-V06`, `RL-V08`, `RL-V05` | **Res:** `200 OK` (`PUBLISHED`). | Blocked if `verification_status NOT IN ('VERIFIED_INSTITUTIONAL','VERIFIED_EXTERNAL')` (`409`). Audit: `OPPORTUNITY_PUBLISHED`. |
| 34 | `POST` | `/api/v1/events/opportunities/{opp_id}/withdraw` | Withdraw an expired, cancelled, or unsafe opportunity. | `RL-V05`, `RL-V06`, `RL-V08` | **Req:** `withdraw_reason`, `security_flag?`. **Res:** `200 OK` (`WITHDRAWN`). | Alerts `MOD-19` if `security_flag=true`. Audit: `OPPORTUNITY_WITHDRAWN`. |
| 35 | `POST` | `/api/v1/events/opportunities/{opp_id}/bookmark` | Bookmark an opportunity and configure optional deadline reminder. | `RL-V01` | **Req:** `remind_before_hours?`. **Res:** `201 Created`. | Idempotent per `(opp_id, student)`. |
| 36 | `DELETE` | `/api/v1/events/opportunities/{opp_id}/bookmark` | Remove a saved opportunity bookmark. | `RL-V01` (Own) | **Res:** `204 No Content`. | Strict ownership check. |
| 37 | `POST` | `/api/v1/events/opportunities/{opp_id}/track-application` | Log personal opaque reference when initiating external/module application. | `RL-V01` | **Req:** `notes?`. **Res:** `201 Created`. | Zero external credentials or resumes stored. |
| 38 | `POST` | `/api/v1/events/{event_id}/feedback` | Submit post-event participant or organizer feedback. | `RL-V01` (Attended), `RL-V02`, `RL-V03` | **Req:** `overall_rating`, `content_rating`, `org_rating`, `comment_text?`. **Res:** `201 Created`. | Requires `CHECKED_IN`/`COMPLETED` (`403`); `409` duplicate. Audit: `FEEDBACK_SUBMITTED`. |
| 39 | `GET` | `/api/v1/events/{event_id}/feedback/summary` | Retrieve anonymized aggregate feedback ratings (`k >= 10`). | `RL-V03` (Own), `RL-V04`, `RL-V05`, `RL-V09` | **Res:** `200 OK` aggregate scores (`suppressed_small_n` if `< 10`). | Zero student PII returned. |
| 40 | `POST` | `/api/v1/events/feedback/{feedback_id}/moderate` | Hide abusive/spam feedback text while preserving audit hash. | `RL-V04`, `RL-V05` | **Req:** `moderation_action`, `reason`. **Res:** `200 OK`. | Audit: `FEEDBACK_MODERATED`. |
| 41 | `GET` | `/api/v1/events/calendar/my-feed.ics` | Export RFC 5545 calendar feed of caller's confirmed events. | `RL-V01`, `RL-V02` | **Res:** `200 OK` (`text/calendar`). | Confirmed upcoming events only. |
| 42 | `POST` | `/api/v1/events/{event_id}/reminder-policies` | Configure pre-event reminder offsets for `MOD-13`. | `RL-V03` (Own), `RL-V04` | **Req:** `offsets_minutes[]`, `target_audience`. **Res:** `201 Created`. | Max `3` reminders/event to prevent spam. Audit: `REMINDER_POLICY_SET`. |
| 43 | `GET` | `/api/v1/events/reports/metrics` | Retrieve anonymized engagement snapshots (`MOD-18` compatible). | `RL-V04` (Dept), `RL-V05`, `RL-V07`, `RL-V09` | **Query:** `period_type`, `department_id`, `category_id`, `from`, `to`. **Res:** `200 OK`. | Enforces `k >= 10` suppression; zero student PII. |
| 44 | `GET` | `/api/v1/events/audit-events` | Query hash-chained `event_audit_events` & verify chain integrity. | `RL-V11` | **Query:** `entity_type`, `entity_id`, `event_type`, `from`, `to`, `verify_chain`. **Res:** `200 OK` + `chain_valid`. | Read-only (`SoD-EVT-04`). Audit: `AUDIT_LOG_QUERIED`. |

## 21. Workflow Specifications

### 21.1 Event Approval & Publication Flowchart (`WF-EVT-01`–`WF-EVT-06`)

```mermaid
flowchart TD
    A["Verified Organizer Creates Draft (RL-V03)"] --> B["Submit for Review (Validate Venue MOD-10 & Sponsor MOD-07)"]
    B --> C["Department Coordinator Review (RL-V04)"]
    C --> D{"Revision Needed?"}
    D -- Yes --> E["Return to DRAFT with Mandatory Remarks"]
    D -- No --> F["Route to Event Approver (RL-V07, SoD-EVT-01)"]
    F --> G{"Approved?"}
    G -- Rejected --> E
    G -- Approved --> H["Authorize Publication (EventPublication + Snapshot Hash)"]
    H --> I["Emit Discovery Index + MOD-13 Announcement & Reminder Schedule"]
```

### 21.2 Atomic Registration & Waitlist Promotion Sequence (`WF-EVT-09`–`WF-EVT-12`)

```mermaid
sequenceDiagram
    actor Student as Student (RL-V01)
    participant API as MOD-14 Registration API
    participant Elig as MOD-01 / MOD-03 / MOD-08
    participant DB as PostgreSQL (events schema)
    participant Mod13 as MOD-13 Notifications

    Student->>API: POST /events/{id}/registrations (Idempotency-Key)
    API->>Elig: Zero-copy eligibility check
    Elig-->>API: Eligible = true
    API->>DB: BEGIN TXN -> SELECT ... FOR UPDATE event_capacities
    alt Seats Available (confirmed + pending < max_capacity)
        API->>DB: confirmed_count += 1, INSERT event_registrations (CONFIRMED)
        API->>DB: COMMIT + Audit + Outbox
        API->>Mod13: Emit REGISTRATION_CONFIRMED
        API-->>Student: 201 Created (CONFIRMED + check-in token ref)
    else Full & Waitlist Enabled
        API->>DB: INSERT event_registrations (WAITLISTED) + event_waitlists (FIFO pos)
        API->>DB: COMMIT + Audit + Outbox
        API->>Mod13: Emit WAITLIST_PLACED
        API-->>Student: 201 Created (WAITLISTED, position N)
    end
```

### 21.3 Complete Workflow Specification Matrix (`WF-EVT-01`–`WF-EVT-26`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Core Execution Steps | Data Changes & Authorization | Failure Conditions, Audit & Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-EVT-01`** | **Organizer Creates an Event** | Verified organizer initiates draft. Pre: `OrganizerProfileReference` `VERIFIED`. | `RL-V03`, `RL-V04` | 1. Validate organizer status, temporal invariants, `MOD-08` dept, `MOD-10` venue ref. 2. Generate `EVT-YYYY-NNNNNN`. 3. Persist `events`, `event_schedules`, `event_capacities` (`DRAFT`). | Inserts event & capacity rows. Auth: `RL-V03`/`RL-V04`. | Fail: `403` unverified organizer, `422` bad dates. Audit: `EVENT_CREATED`. Outcome: Draft saved. |
| **`WF-EVT-02`** | **Organizer Submits Event for Review** | Organizer completes draft. Pre: Required fields, schedule & sponsor set. | `RL-V03`, `RL-V04` | 1. Verify completeness & clean attachments. 2. Transition `DRAFT` → `UNDER_REVIEW`. 3. Notify `RL-V04`/`RL-V07` via `MOD-13`. | Updates event status. Auth: `RL-V03` (`Own`). | Fail: `422` missing sponsor/venue, `409` wrong state. Audit: `EVENT_SUBMITTED`. Outcome: Queued for review. |
| **`WF-EVT-03`** | **Reviewer Evaluates Event** | Event enters `UNDER_REVIEW`. Pre: `RL-V04` matches `department_id`. | `RL-V04` | 1. Inspect metadata, venue ref, eligibility rules & attachments. 2. Record `EventReview` recommendation & remarks. 3. Forward to `RL-V07` or request revision. | Inserts `event_reviews`. Auth: `RL-V04` (`Dept`). | Fail: `403` cross-dept. Audit: `EVENT_REVIEWED`. Outcome: Reviewed with trail. |
| **`WF-EVT-04`** | **Event Approval** | Reviewed event awaits decision. Pre: `RL-V07` `!= created_by` (`SoD-EVT-01`). | `RL-V07` | 1. Verify `SoD-EVT-01` & institutional scope. 2. Persist `EventApproval` (`APPROVED`). 3. Transition `UNDER_REVIEW` → `APPROVED`. | Inserts `event_approvals`; updates event status. Auth: `RL-V07`. | Fail: `403` self-approval violation. Audit: `EVENT_APPROVED`. Outcome: Cleared for publication. |
| **`WF-EVT-05`** | **Event Rejection** | Approver rejects or requests revision. Pre: Mandatory remarks provided. | `RL-V07`, `RL-V04` | 1. Validate non-empty `remarks`. 2. Record `EventApproval` (`REJECTED`/`REVISION_REQUESTED`). 3. Return event to `DRAFT` & notify organizer via `MOD-13`. | Inserts approval/review row; updates status. Auth: `RL-V07`/`RL-V04`. | Fail: `422` empty remarks. Audit: `EVENT_REJECTED`. Outcome: Actionable feedback returned. |
| **`WF-EVT-06`** | **Event Publication** | `APPROVED` event authorized for release. Pre: Clean attachments & valid dates. | `RL-V07`, `RL-V05` | 1. Compute `snapshot_sha256` & insert `EventPublication`. 2. Transition `APPROVED` → `PUBLISHED` (or `REGISTRATION_OPEN` if window open). 3. Index in discovery & emit `MOD-13` notice. | Inserts `event_publications`; updates status. Auth: `RL-V07`/`RL-V05`. | Fail: `409` not approved. Audit: `EVENT_PUBLISHED`. Outcome: Live in discovery. |
| **`WF-EVT-07`** | **Student Discovers an Event** | Student queries discovery/search API. Pre: Published events exist. | `RL-V01`, `RL-V02` | 1. Query indexed `PUBLISHED`/`REGISTRATION_OPEN` events with facets & sort. 2. Strip private roster data. 3. Return localized WCAG-compliant summaries. | Read-only. Auth: `RL-V01`/`RL-V02`. | Fail: None (empty list on zero matches). Audit: None. Outcome: Relevant events surfaced. |
| **`WF-EVT-08`** | **Student Checks Eligibility** | Pre-check or registration submission. Pre: `MOD-01`/`02`/`03`/`08` reachable. | `RL-V01`, System | 1. Load `EventEligibilityRule` set. 2. Query authoritative attributes just-in-time. 3. Return `eligible` boolean + explainable `unmet_rules[]`. | Read-only. Auth: `RL-V01`. | Fail: `503` upstream unreachable (fail-closed). Audit: None. Outcome: Transparent eligibility result. |
| **`WF-EVT-09`** | **Student Registers** | Student submits registration (`Idempotency-Key`). Pre: `REGISTRATION_OPEN`, eligible. | `RL-V01`, System, `MOD-13` | 1. Check idempotency & duplicate index. 2. Run `WF-EVT-08` & `WF-EVT-10`. 3. Persist `event_registrations` & `event_participant_references`. 4. Emit `MOD-13` confirmation. | Inserts registration, participant & status history. Auth: `RL-V01`. | Fail: `403` ineligible, `409` duplicate. Audit: `REGISTRATION_CREATED`. Outcome: Seat locked or waitlisted. |
| **`WF-EVT-10`** | **Registration Capacity Validation** | Inside `WF-EVT-09` transaction. Pre: `EventCapacity` row exists. | System | 1. Lock `event_capacities` row (`SELECT ... FOR UPDATE`). 2. Verify `confirmed_count + pending_payment_count + team_size <= max_capacity`. 3. Increment counter atomically or branch to `WF-EVT-11`. | Updates `event_capacities`. Auth: System txn. | Fail: `409` full (if waitlist disabled). Audit: Included in reg audit. Outcome: Zero oversubscription. |
| **`WF-EVT-11`** | **Waitlist Placement** | Event full & `waitlist_enabled == true`. Pre: Waitlist not full. | System, `MOD-13` | 1. Assign next monotonic `waitlist_position`. 2. Insert `event_registrations` (`WAITLISTED`) & `event_waitlists`. 3. Notify student of queue position via `MOD-13`. | Inserts waitlist & registration rows. Auth: System. | Fail: `409` waitlist full. Audit: `WAITLIST_PLACED`. Outcome: Fair FIFO queue entry. |
| **`WF-EVT-12`** | **Registration Cancellation** | Participant cancels before cutoff. Pre: Active `CONFIRMED`/`WAITLISTED` reg. | `RL-V01`, System, `MOD-13` | 1. Lock `event_capacities`; mark reg `CANCELLED_BY_USER`. 2. If `CONFIRMED`, decrement counter & promote lowest-position `WAITLISTED` entry atomically. 3. Notify both via `MOD-13`. | Updates registration, capacity & waitlist. Auth: `RL-V01` (`Own`). | Fail: `409` past cancellation cutoff or already completed. Audit: `REGISTRATION_CANCELLED`, `WAITLIST_PROMOTED`. Outcome: Seat reclaimed fairly. |
| **`WF-EVT-13`** | **Organizer Updates Event** | Organizer edits description, tags, or capacity increase. Pre: Valid `If-Match`. | `RL-V03`, `RL-V04` | 1. Validate edit scope (non-material vs. material). 2. Block capacity drop below `confirmed_count`. 3. Persist update & increment `version`. | Updates `events`/`event_capacities`. Auth: `RL-V03` (`Own`). | Fail: `409` material edit without re-approval; `412` stale ETag. Audit: `EVENT_UPDATED`. Outcome: Controlled update. |
| **`WF-EVT-14`** | **Event Rescheduling** | Approved date/time change on published event. Pre: `RL-V07` approval. | `RL-V07`, `MOD-10`, `MOD-13` | 1. Update `event_schedules` & increment `sequence_no`. 2. Notify `MOD-10` venue booking ref. 3. Emit `MOD-13` reschedule alert with updated `.ics` link. | Updates `event_schedules`. Auth: `RL-V07`. | Fail: `422` invalid new dates. Audit: `EVENT_RESCHEDULED`. Outcome: Synchronized schedule update. |
| **`WF-EVT-15`** | **Event Cancellation** | Authorized cancellation of event. Pre: Mandatory `cancel_reason`. | `RL-V07`, `MOD-05`, `MOD-13` | 1. Insert `EventCancellation` & set event `CANCELLED`. 2. Bulk-update active registrations to `EVENT_CANCELLED`. 3. Emit `MOD-13` notices, `MOD-10` venue release & `MOD-05` refund refs. | Updates event & registrations. Auth: `RL-V07`/`RL-V05`. | Fail: `409` already completed/archived. Audit: `EVENT_CANCELLED`. Outcome: Clean orderly shutdown. |
| **`WF-EVT-16`** | **Participant Check-In** | Participant presents signed check-in token at event. Pre: Event `IN_PROGRESS` (or grace window). | `RL-V03`, `RL-V04` | 1. Verify HMAC check-in token & `CONFIRMED` status. 2. Insert `event_attendance_references` (`CHECKED_IN`). 3. Update registration status. | Inserts attendance ref; updates reg status. Auth: `RL-V03` (`Own`). | Fail: `403` invalid token, `409` already checked in. Audit: `PARTICIPANT_CHECKED_IN`. Outcome: Verified attendance. |
| **`WF-EVT-17`** | **Participation Completion** | Event concludes (`COMPLETED`). Pre: Check-in records finalized. | `RL-V03`, `RL-V04` | 1. Transition event to `COMPLETED`. 2. Mark checked-in participants `COMPLETED` (plus optional awards) and unchecked as `NO_SHOW`. 3. Emit `MOD-13` feedback invites. | Updates event & `event_participant_references`. Auth: `RL-V03`/`RL-V04`. | Fail: `409` event not `IN_PROGRESS`. Audit: `EVENT_COMPLETED`. Outcome: Finalized participation ledger. |
| **`WF-EVT-18`** | **Certificate Reference Creation** | Coordinator/Approver authorizes certificates post-completion. Pre: Participant `COMPLETED`. | `RL-V04`, `RL-V07` | 1. Verify every participant is `COMPLETED` (reject `NO_SHOW`). 2. Generate `certificate_code` & `verification_sha256` with `confers_academic_credit = false`. 3. Persist `event_certificate_references` & notify via `MOD-13`. | Inserts `event_certificate_references`. Auth: `RL-V04`/`RL-V07`. | Fail: `422` ineligible participant. Audit: `CERTIFICATES_ISSUED`. Outcome: Tamper-evident certificate refs. |
| **`WF-EVT-19`** | **External Opportunity Submission** | Organizer/staff submits external internship/fellowship. Pre: Valid HTTPS URL. | `RL-V03`, `RL-V04` | 1. Validate `official_source_url` (HTTPS + `MOD-19` blocklist). 2. Persist `opportunities` (`PENDING_REVIEW`, `UNVERIFIED`). 3. Route to `RL-V08` queue. | Inserts `opportunities` & `opportunity_deadlines`. Auth: `RL-V03`/`RL-V04`. | Fail: `422` unsafe/HTTP URL. Audit: `OPPORTUNITY_SUBMITTED`. Outcome: Quarantined pending review. |
| **`WF-EVT-20`** | **Opportunity Verification** | Reviewer inspects pending opportunity. Pre: `reviewer != submitted_by` (`SoD-EVT-02`). | `RL-V06`, `RL-V08` | 1. Verify provider authenticity, domain & eligibility accuracy. 2. Record `OpportunityVerification` (`VERIFIED_INSTITUTIONAL` or `VERIFIED_EXTERNAL`). | Inserts `opportunity_verifications`; updates `verification_status`. Auth: `RL-V06`/`RL-V08`. | Fail: `403` self-verification (`SoD-EVT-02`). Audit: `OPPORTUNITY_VERIFIED`. Outcome: Trusted status assigned. |
| **`WF-EVT-21`** | **Opportunity Publication** | Verified opportunity released to students. Pre: `VERIFIED_*` status set. | `RL-V06`, `RL-V08`, `RL-V05` | 1. Confirm `verification_status IN ('VERIFIED_INSTITUTIONAL','VERIFIED_EXTERNAL')`. 2. Set `publication_status = PUBLISHED` with mandatory endorsement disclaimer for external items. | Updates `opportunities`. Auth: `RL-V06`/`RL-V08`/`RL-V05`. | Fail: `409` unverified opportunity blocked. Audit: `OPPORTUNITY_PUBLISHED`. Outcome: Safe student discovery. |
| **`WF-EVT-22`** | **Opportunity Expiry** | Nightly/hourly expiry sweeper runs. Pre: `now_utc > expires_at` or final deadline. | System | 1. Query active opportunities past expiry. 2. Set `verification_status = EXPIRED`, `publication_status = ARCHIVED`. 3. Remove from active discovery index. | Updates `opportunities`. Auth: System worker. | Fail: Idempotent retry on next tick. Audit: `OPPORTUNITY_EXPIRED`. Outcome: Zero stale listings. |
| **`WF-EVT-23`** | **Participant Feedback Submission** | Student submits post-event rating. Pre: Verified attendance, within `14d` window. | `RL-V01`, `RL-V02` | 1. Verify `CHECKED_IN`/`COMPLETED` & dedup hash. 2. Sanitize comment & insert `event_feedback` (no raw `student_id` if anonymous). | Inserts `event_feedback`. Auth: `RL-V01`/`RL-V02`. | Fail: `403` non-attendee, `409` duplicate. Audit: `FEEDBACK_SUBMITTED`. Outcome: Authentic evaluation captured. |
| **`WF-EVT-24`** | **Event Performance Reporting** | Monthly/on-demand engagement metrics build. Pre: Completed period data. | System, `RL-V09`, `MOD-18` | 1. Compute all `12` metrics (Section 23). 2. Apply `k >= 10` suppression & strip PII. 3. Persist `event_metric_snapshots` & export to `MOD-18`. | Inserts `event_metric_snapshots`. Auth: System / `RL-V09`. | Fail: Small cohorts suppressed (`suppressed_small_n=true`). Audit: `METRICS_GENERATED`. Outcome: Privacy-safe engagement KPIs. |
| **`WF-EVT-25`** | **Notification Integration** | Any registration, promotion, reminder, reschedule, or cancellation event. | System, `MOD-13` | 1. Write CloudEvents envelope (`event_code`, `subject_id`, `template_code`) to local outbox. 2. Dispatch asynchronously to `MOD-13` with `Idempotency-Key`. | Writes outbox & `mod13_dispatch_status`. Auth: Service JWT. | Fail: `MOD-13` degraded → exponential backoff retry without rolling back registration. Audit: `MOD13_EVENT_EMITTED`. Outcome: Reliable comms. |
| **`WF-EVT-26`** | **Security Incident Coordination** | Suspected phishing opportunity, malicious attachment, or scraping/abuse spike. | `RL-V08`, `RL-V11`, `MOD-19` | 1. Quarantine attachment or set opportunity `WITHDRAWN`. 2. Emit signed security alert reference to `MOD-19`. 3. Preserve immutable hash-chained audit evidence. | Updates status + emits `MOD-19` alert. Auth: `RL-V08`/`MOD-19`. | Fail: `MOD-19` unreachable → alert `RL-V11`/`RL-V10` fallback. Audit: `SECURITY_INCIDENT_ESCALATED`. Outcome: Rapid student protection. |

## 22. Security and Privacy

### 22.1 Security & Privacy Functional Requirements (`FR-EVT-089`–`FR-EVT-096`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-089` | All endpoints shall enforce `MOD-01` JWT authentication and row-level RBAC scoping; public discovery endpoints shall never return registrant identities, emails, phone numbers, or internal organizer notes. | System | Must | `TS-EVT-014` |
| `FR-EVT-090` | Participant roster exports (`GET /events/{id}/participants`) shall be strictly limited to the verified lead organizer (`RL-V03`) and department coordinator (`RL-V04`) of that specific event and logged in `event_audit_events`. | `RL-V03`, `RL-V04` | Must | `TS-EVT-014`, `TS-EVT-018` |
| `FR-EVT-091` | Registration records shall practice strict data minimization: referencing `MOD-01` `subject_id` rather than duplicating identity profiles, dates of birth, or government ID numbers. | System | Must | `TS-EVT-014` |
| `FR-EVT-092` | Every external URL (`official_source_url`, `online_meeting_url_https`) shall enforce HTTPS-only schemes, reject IP literals/private networks/punycode spoofing, and pass `MOD-19` phishing/malware domain validation. | System, `MOD-19` | Must | `TS-EVT-013` |
| `FR-EVT-093` | Event attachments shall enforce MIME allowlisting, magic-byte inspection, randomized storage keys outside webroot, and `MOD-19` malware scanning (`CLEAN` required prior to download). | System, `MOD-19` | Must | `TS-EVT-001` |
| `FR-EVT-094` | Per-user and per-IP rate limiting shall protect registration, discovery search, certificate verification, and feedback endpoints against bot sniping and scraping. | System, `MOD-19` | Must | `TS-EVT-005` |
| `FR-EVT-095` | `event_audit_events` shall be append-only (`REVOKE UPDATE, DELETE`) with SHA-256 hash chaining (`record_hash = SHA256(prev_hash || canonical_payload)`). | System | Must | `TS-EVT-018` |
| `FR-EVT-096` | Configurable retention jobs shall anonymize `event_registrations` PII after the archival retention period (`5` years proposed default) while preserving anonymized engagement snapshots and verifiable certificate hashes. | System | Must | `TS-EVT-018` |

## 23. Analytics and Reporting

### 23.1 Engagement Metrics (`MET-EVT-01`–`MET-EVT-12`) & Requirements (`FR-EVT-097`–`FR-EVT-100`)

| Metric ID | Metric Name | Exact Formula | Source Table(s) |
| :--- | :--- | :--- | :--- |
| `MET-EVT-01` | **Total Events** | `COUNT(event_id)` where `current_status != 'DRAFT'` in period | `events` |
| `MET-EVT-02` | **Upcoming Events** | `COUNT(event_id)` where `current_status IN ('PUBLISHED','REGISTRATION_OPEN','REGISTRATION_CLOSED')` and `starts_at > now_utc` | `events`, `event_schedules` |
| `MET-EVT-03` | **Completed Events** | `COUNT(event_id)` where `current_status IN ('COMPLETED','ARCHIVED')` and not cancelled | `events` |
| `MET-EVT-04` | **Registration Counts** | `COUNT(registration_id)` grouped by `current_status` | `event_registrations` |
| `MET-EVT-05` | **Participation Counts** | `COUNT(participant_ref_id)` where `outcome_status = 'COMPLETED'` (or `CHECKED_IN`) | `event_participant_references`, `event_attendance_references` |
| `MET-EVT-06` | **Cancellation Rate (%)** | `(COUNT(status = 'CANCELLED_BY_USER') / COUNT(total_registrations)) * 100` | `event_registrations` |
| `MET-EVT-07` | **Waitlist Counts & Promotion Rate** | `COUNT(waitlist_id)` and `(COUNT(status = 'PROMOTED') / COUNT(waitlist_id)) * 100` | `event_waitlists` |
| `MET-EVT-08` | **Opportunity Distribution** | `COUNT(opportunity_id)` grouped by `category_id` & `verification_status` | `opportunities` |
| `MET-EVT-09` | **Opportunity Expiry Rate (%)** | `(COUNT(verification_status = 'EXPIRED') / COUNT(published_opportunities)) * 100` | `opportunities` |
| `MET-EVT-10` | **Department-Level Engagement** | Events hosted & verified participants per `MOD-08` `department_id` (`k >= 10`) | `events`, `event_participant_references` |
| `MET-EVT-11` | **Event Category Popularity** | `AVG(confirmed_count / max_capacity * 100)` & total registrations per `category_id` | `events`, `event_capacities` |
| `MET-EVT-12` | **Feedback Trends** | `AVG(overall_rating)`, `AVG(content_rating)`, `AVG(org_rating)` (`k >= 10` suppression) | `event_feedback` |

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-EVT-097` | The system shall compute all `12` engagement metrics using exact decimal arithmetic (`NUMERIC(10,2)`) and persist periodic `event_metric_snapshots`. | System | Must | `TS-EVT-015` |
| `FR-EVT-098` | All aggregate analytics endpoints and `MOD-18` exports shall strip individual student IDs and suppress slices with `n < 10` (`suppressed_small_n = true`). | System, `MOD-18` | Must | `TS-EVT-014`, `TS-EVT-015` |
| `FR-EVT-099` | Department coordinators (`RL-V04`) may view engagement metrics scoped to their own `MOD-08` department; institutional-wide views require `RL-V05`, `RL-V07`, or `RL-V09`. | `RL-V04`, `RL-V09` | Must | `TS-EVT-014` |
| `FR-EVT-100` | The system shall provide `RL-V11` (Security Auditor) read-only access to `event_audit_events` with hash-chain integrity verification. | `RL-V11` | Must | `TS-EVT-018` |

## 24. Non-Functional Requirements

> **Governance Notice:** All numeric targets below are **proposed engineering targets (`E4`)** and do not constitute official university commitments.

| NFR ID | Category | Requirement Specification | Proposed Target (`E4`) |
| :--- | :--- | :--- | :--- |
| `NFR-EVT-001` | **Performance** | Discovery search and event detail APIs shall respond rapidly under campus peak traffic. | `P95 <= 250 ms` (reads), `P95 <= 400 ms` (registrations) |
| `NFR-EVT-002` | **Scalability** | Handle flash-crowd registration spikes (e.g., annual fest/hackathon opening). | `>= 2,000` concurrent registration requests/min |
| `NFR-EVT-003` | **Availability** | Discovery and registration services remain highly available. | `99.5%` target uptime |
| `NFR-EVT-004` | **Reliability** | Atomic capacity locking & idempotent registration prevent oversubscription or duplicate bookings. | `0` oversubscribed seats under concurrency |
| `NFR-EVT-005` | **Accessibility** | Discovery metadata and attachments support WCAG 2.2 AA requirements (`alt_text`, plain-text summaries, accessibility notes [`SRC-EVT-004`]). | `100%` WCAG metadata schema coverage |
| `NFR-EVT-006` | **Multilingual Support** | Native UTF-8 storage and search for `English`, `Gujarati`, and `Hindi` titles/descriptions. | `100%` UTF-8 Indic script fidelity |
| `NFR-EVT-007` | **Search Performance** | Full-text + faceted filtering across `100,000+` historical & active events/opportunities. | `P95 <= 200 ms` indexed search |
| `NFR-EVT-008` | **Data Integrity** | Strict DB constraints (`confirmed + pending <= max_capacity`, partial unique active participant, SoD checks). | `100%` DB-enforced invariants |
| `NFR-EVT-009` | **Security** | HTTPS-only external URLs, `MOD-19` malware & phishing checks, HMAC check-in tokens, zero roster leaks. | `0` high/critical security findings |
| `NFR-EVT-010` | **Privacy** | Zero PII in public discovery or `MOD-18` exports; anonymous feedback hashing; `k >= 10` suppression. | `100%` privacy-guard test pass |
| `NFR-EVT-011` | **Maintainability** | Modular monolith package (`modules/events`) with SQLite local Termux test parity. | `100%` Termux validator/unit pass |
| `NFR-EVT-012` | **Observability** | Structured JSON logs with `correlation_id`, queue/capacity gauges, `/health/live` & `/health/ready`. | `100%` traced mutations |
| `NFR-EVT-013` | **Backup and Recovery** | Daily encrypted incremental backups & tested restore runbooks. | `RPO <= 15` mins, `RTO <= 2` hrs |

## 25. Error Handling

All APIs return **IETF RFC 9457 Problem Details** (`SRC-EVT-005`) without leaking stack traces or private participant data:

| HTTP Status | Error Code | Condition | Recovery Guidance |
| :--- | :--- | :--- | :--- |
| `400 Bad Request` | `ERR_EVT_INVALID_INPUT` | Malformed payload, invalid UUID, or missing required fields. | Correct input syntax. |
| `401 Unauthorized` | `ERR_EVT_AUTH_REQUIRED` | Missing/expired `MOD-01` JWT or invalid `MOD-05` callback HMAC. | Re-authenticate. |
| `403 Forbidden` | `ERR_EVT_FORBIDDEN` | Ineligible student, unauthorized publication/roster access, `SoD-EVT-01`/`02` violation, or non-attendee feedback. | Review `unmet_rules` or required role. |
| `404 Not Found` | `ERR_EVT_NOT_FOUND` | Unknown event, opportunity, or certificate code. | Verify reference ID. |
| `409 Conflict` | `ERR_EVT_CONFLICT` | Duplicate registration, capacity full (no waitlist), invalid state transition, or capacity cut below confirmed count. | Refresh state/ETag. |
| `412 Precondition Failed` | `ERR_EVT_STALE_VERSION` | `If-Match` ETag mismatch. | Re-fetch latest resource. |
| `422 Unprocessable Entity` | `ERR_EVT_VALIDATION_FAILED` | Inverted dates, unsafe/non-HTTPS external URL, ineligible certificate recipient, or malware-flagged file. | Fix validation errors. |
| `429 Too Many Requests` | `ERR_EVT_RATE_LIMITED` | Rate limit exceeded. | Retry after cooldown. |
| `503 Service Unavailable` | `ERR_EVT_DEPENDENCY_UNAVAILABLE` | Upstream eligibility (`MOD-03`/`08`) or payment (`MOD-05`) dependency unavailable. | Fail closed; retry shortly. |

## 26. Testing and Acceptance Criteria

### 26.1 Synthetic Test Scenarios (`TS-EVT-001`–`TS-EVT-018`)

> **Execution Status Notice:** All `18` test scenarios below are **specification-level planned tests (`Status: Planned` — not yet executed)** using 100% synthetic identities (`SYN-STU-3001`, `SYN-ORG-01`) and fictional events/opportunities (`https://opportunity.example.invalid/apply`).

| Test ID | Scenario | Synthetic Input / Action | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :---: |
| `TS-EVT-001` | Event creation & validation | Verified `SYN-ORG-01` creates event with valid dates vs. inverted dates (`ends_at < starts_at`). | Valid returns `201` (`EVT-2027-000001`); inverted returns `422`. | `Planned` |
| `TS-EVT-002` | Event approval & `SoD-EVT-01` | `SYN-ORG-01` attempts self-approval; independent `RL-V07` approves. | Self-approval `403`; independent `RL-V07` transitions to `APPROVED`. | `Planned` |
| `TS-EVT-003` | Unauthorized publication | `RL-V03` attempts `POST /publish` directly on `DRAFT` or `APPROVED` event. | Rejected with `403 Forbidden` / `409 Conflict`. | `Planned` |
| `TS-EVT-004` | Duplicate registration | `SYN-STU-3001` registers twice for `EVT-2027-000001` with different keys. | First succeeds (`201`); second blocked (`409 Conflict`). | `Planned` |
| `TS-EVT-005` | Registration capacity race | `20` concurrent requests hit an event with `1` remaining seat (`waitlist_enabled=false`). | Exactly `1` succeeds (`201`); `19` receive `409`; `confirmed_count == max_capacity`. | `Planned` |
| `TS-EVT-006` | Eligibility failure | Arts student registers for Engineering-only hackathon. | Rejected `403` with explainable `unmet_rules: ["department_id"]`. | `Planned` |
| `TS-EVT-007` | Waitlist placement & promotion | Event full (`max=2`); `SYN-STU-3003` waitlists (`pos=1`); `SYN-STU-3001` cancels. | `SYN-STU-3003` atomically promotes to `CONFIRMED`; `MOD-13` event emitted. | `Planned` |
| `TS-EVT-008` | Event cancellation | `RL-V07` cancels published event with `cancel_reason`. | Registrations move to `EVENT_CANCELLED`; `MOD-13` & `MOD-05` refs triggered. | `Planned` |
| `TS-EVT-009` | Event rescheduling & iCal | `RL-V07` reschedules event; student downloads `.ics`. | `sequence_no` increments; `.ics` reflects new UTC/`Asia/Kolkata` times; `MOD-13` alerted. | `Planned` |
| `TS-EVT-010` | Event & opportunity expiry | Scheduler runs past `expires_at` / `reg_close_at`. | Registration closes automatically; expired opportunity moves to `EXPIRED` & leaves active feed. | `Planned` |
| `TS-EVT-011` | Opportunity verification & `SoD-EVT-02` | Submitter tries self-verifying external opportunity; `RL-V08` verifies & publishes. | Self-verify `403`; `RL-V08` sets `VERIFIED_EXTERNAL` & publishes. | `Planned` |
| `TS-EVT-012` | Unverified opportunity labeling | Query public discovery & `SUB-AI-01` feed with 1 `PENDING_REVIEW` and 1 `VERIFIED_EXTERNAL` item. | Pending hidden; external item carries explicit `VERIFIED_EXTERNAL` & non-MSU disclaimer. | `Planned` |
| `TS-EVT-013` | External URL validation | Submit `http://`, private IP `https://127.0.0.1`, and blocklisted phishing URL. | All rejected `422`; compromised active posting `WITHDRAWN` alerts `MOD-19`. | `Planned` |
| `TS-EVT-014` | Unauthorized participant-list access | `RL-V01`, unrelated `RL-V03`, and `RL-V10` call `GET /events/{id}/participants`. | All receive `403 Forbidden`; `ACCESS_DENIED` logged. | `Planned` |
| `TS-EVT-015` | Feedback submission & `k`-anonymity | Unregistered user tries rating; `5` attended users submit anonymous feedback. | Unregistered `403`; duplicate `409`; summary returns `suppressed_small_n: true`. | `Planned` |
| `TS-EVT-016` | Certificate reference integrity | Issue certificate for `COMPLETED` vs. `NO_SHOW`; verify & revoke. | `NO_SHOW` blocked (`422`); `COMPLETED` verifies `valid=true`, `confers_academic_credit=false`; revoke flips `valid=false`. | `Planned` |
| `TS-EVT-017` | Module integration failures | Simulate `MOD-03` eligibility timeout & `MOD-13` outage during registration. | `MOD-03` outage fails closed (`503`); `MOD-13` outage queues via outbox without losing registration. | `Planned` |
| `TS-EVT-018` | Audit completeness & hash chain | Run create → approve → register → check-in → certificate; `RL-V11` verifies chain. | All events present in `event_audit_events`; `chain_valid: true`. | `Planned` |

### 26.2 Measurable Acceptance Criteria (`AC-EVT-001`–`AC-EVT-012`)

1. **`AC-EVT-001` (Zero Oversubscription):** Concurrency stress tests show `0` capacity violations (`confirmed + pending <= max_capacity`).
2. **`AC-EVT-002` (Dual-Control Governance):** `SoD-EVT-01` and `SoD-EVT-02` block 100% of self-approval/self-verification attempts.
3. **`AC-EVT-003` (External Trust Transparency):** Zero unverified opportunities appear in public discovery; 100% of external opportunities carry explicit non-MSU endorsement disclaimers.
4. **`AC-EVT-004` (Participant Privacy):** 100% of unauthorized roster queries return `403`; zero participant PII appears in discovery or `MOD-18` exports.
5. **`AC-EVT-005` (Zero-Copy Eligibility):** Zero duplicated identity or academic tables exist in `events` schema; eligibility failures return explainable unmet rules.
6. **`AC-EVT-006` (Certificate Honesty):** 100% of issued certificates require `COMPLETED` status and declare `confers_academic_credit = false`.
7. **`AC-EVT-007` (URL & Attachment Safety):** 100% of non-HTTPS, SSRF, phishing, or malware-flagged items are blocked/quarantined.
8. **`AC-EVT-008` (RFC 5545 Interoperability):** Exported `.ics` files validate cleanly against RFC 5545 with `Asia/Kolkata` timezone and `SEQUENCE` tracking.
9. **`AC-EVT-009` (Waitlist Fairness):** Cancelled seats promote FIFO position `1` atomically with `MOD-13` notification.
10. **`AC-EVT-010` (Privacy-Safe Analytics):** All feedback and engagement metrics suppress `n < 10` cohorts.
11. **`AC-EVT-011` (Immutable Audit):** SHA-256 hash chain verifies cleanly across all lifecycle mutations.
12. **`AC-EVT-012` (Validator Compliance):** `project_validator.py --strict-clean` and all repository unit tests pass with `0` errors and `0` warnings.

## 27. Deployment and Operational Considerations

1. **Modular Monolith Packaging:** Deployed as `modules/events` inside MSU DI FastAPI backend with PostgreSQL `events` schema and SQLite local Termux parity.
2. **Background Workers:** Three idempotent workers: `event_lifecycle_scheduler` (window transitions & expiry), `outbox_dispatcher` (`MOD-13`/`MOD-10`/`MOD-19`), and `engagement_metrics_worker`.
3. **Phased Rollout:** Phase 1 (Organizers, Event Lifecycle, Approval & Discovery) → Phase 2 (Eligibility, Atomic Registration, Waitlist & `MOD-13` Comms) → Phase 3 (Opportunities Verification, Bookmarks, Calendar `.ics` & Check-in) → Phase 4 (Certificates, Feedback, `MOD-05` Paid Events & `MOD-18` Analytics).

## 28. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| `RSK-EVT-01` | **Phishing / Fraudulent External Opportunities:** Fake internship/scholarship links target students. | High | Critical | Mandatory `RL-V08` verification (`SoD-EVT-02`), HTTPS + `MOD-19` URL check (`FR-EVT-019`), instant `WITHDRAWN` + `MOD-19` alert (`WF-EVT-26`). |
| `RSK-EVT-02` | **Flash-Crowd Oversubscription:** Simultaneous registrations exceed physical hall capacity. | High | High | Atomic `SELECT ... FOR UPDATE` on `event_capacities` + DB `CHECK` constraint (`FR-EVT-030`). |
| `RSK-EVT-03` | **Participant Roster Data Scraping/Leak:** Unauthorized access to student attendance lists. | Medium | High | Strict event-scoped roster RBAC (`FR-EVT-090`), minimized fields, zero public roster exposure, audited access. |
| `RSK-EVT-04` | **Misrepresented Academic Credit:** Students assume event participation certificates grant university credits. | Medium | Medium | Explicit `confers_academic_credit = false` flag on every certificate & verification API (`FR-EVT-077`). |
| `RSK-EVT-05` | **Venue Double-Booking:** Event approved without confirmed campus hall availability. | Medium | Medium | Mandatory `mod10_booking_ref` validation for `CAMPUS_MOD10` events (`FR-EVT-068`). |

## 29. Open Questions

| ORQ ID | Institutional Open Question | Affected Requirements | Interim Prototype Default (`E4`) |
| :--- | :--- | :--- | :--- |
| `ORQ-EVT-001` | What official approval hierarchy (Faculty Dean, HoD, Student Affairs) governs departmental vs. university-wide events? | `FR-EVT-041`, `FR-EVT-045` | Configurable `RL-V04` → `RL-V07` workflow via `MOD-08`/`MOD-17`. |
| `ORQ-EVT-002` | Which institutional unit will serve as `RL-V08` (External Opportunity Reviewer) for internships, fellowships, and competitions? | `FR-EVT-017`, `WF-EVT-20` | Configurable `RL-V08` role with `SoD-EVT-02`. |
| `ORQ-EVT-003` | Will student-led clubs require a verified `MOD-07` faculty sponsor on every single event or via annual club charter approval? | `FR-EVT-014`, `FR-EVT-039` | `faculty_sponsor_subject_id` required per student organizer profile. |
| `ORQ-EVT-004` | What cancellation cutoff window and refund policy (`MOD-05`) apply to paid workshops or conferences? | `FR-EVT-008`, `FR-EVT-032` | Configurable per event; `MOD-05` owns refund execution. |
| `ORQ-EVT-005` | Should MOD-14 participation records optionally feed a future university co-curricular transcript or remain strictly standalone? | `FR-EVT-077`, `FR-EVT-080` | Standalone verifiable references with `confers_academic_credit = false`. |
| `ORQ-EVT-006` | What maximum seat-hold TTL (`15` mins proposed) should apply to `PENDING_PAYMENT` registrations? | `FR-EVT-033` | Configurable `15`-minute default. |
| `ORQ-EVT-007` | Can external non-MSU participants (e.g., inter-university conferences) register via temporary `MOD-01` guest accounts? | `FR-EVT-049`, `MOD-01` | Eligibility rules support `GUEST_EXTERNAL` if `MOD-01` enables guest onboarding. |
| `ORQ-EVT-008` | What official retention period governs archived event registrations, attendance refs, and feedback? | `FR-EVT-096` | Configurable defaults (`5` yrs regs/attendance, `3` yrs feedback, `7` yrs audit). |
| `ORQ-EVT-009` | Which signing authority key/identity will back `EventCertificateReference` cryptographic verification in production? | `FR-EVT-076` | SHA-256 verification digest + configurable issuer reference (`MOD-17`). |
| `ORQ-EVT-010` | Should students be allowed to register for overlapping campus events with a warning, or strictly blocked? | `FR-EVT-069` | Non-blocking warning by default; optional `exclusive_attendance` flag per event. |
| `ORQ-EVT-011` | How will `MOD-06` (Attendance) optionally consume verified MOD-14 participation refs for co-curricular attendance condonation requests? | Section 17.1 (`MOD-06`) | Read-only `EventAttendanceReference` query endpoint; `MOD-06` retains 100% decision ownership. |
| `ORQ-EVT-012` | When will `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be updated to reflect final `MOD-14` (Events & Opportunities) and `MOD-16` (Alumni & Placement) numbering? | `ASM-EVT-03` | Deferred to documentation maintenance pass; no existing files altered in `MSU-DI-DEV-014`. |

## 30. Research Evidence Register

| Source ID | Title / Issuing Organization | URL | Evidence Class | Access Date | How Used in MOD-14 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `SRC-EVT-001` | **MSUB Events Portal — The Maharaja Sayajirao University of Baroda** | `https://msubaroda.ac.in/Events` | `E1` | `2027-01-01` | Verified public university events publishing context (e.g., college sports events) while internal registration/approval workflows remain undisclosed (`E3`). |
| `SRC-EVT-002` | **SSIP 2.0 Policy & Student Start-up — The Maharaja Sayajirao University of Baroda** | `https://msubaroda.ac.in/SSIP` | `E1` | `2027-01-01` | Verified public student entrepreneurship, innovation, and sports/central facility context informing opportunity categories (`E1`/`E4`). |
| `SRC-EVT-003` | **RFC 5545 — Internet Calendaring and Scheduling Core Object Specification (iCalendar)** (IETF) | `https://datatracker.ietf.org/doc/html/rfc5545` | `E1` | `2027-01-01` | Grounded `.ics` calendar export, `VEVENT`, `RRULE`, `TZID`, `SEQUENCE`, and cancellation sync (`FR-EVT-065`–`070`). |
| `SRC-EVT-004` | **Web Content Accessibility Guidelines (WCAG) 2.2** (W3C Recommendation) | `https://www.w3.org/TR/WCAG22/` | `E1` | `2027-01-01` | Grounded accessibility metadata requirements (`alt_text`, plain-text summaries, venue accessibility notes) in `FR-EVT-061` and `NFR-EVT-005`. |
| `SRC-EVT-005` | **RFC 9457 — Problem Details for HTTP APIs** (IETF, July 2023) | `https://datatracker.ietf.org/doc/rfc9457/` | `E1` | `2027-01-01` | Grounded standardized error response schemas across all 44 REST endpoints (Section 25). |
| `SRC-EVT-006` | **Digital Personal Data Protection Act, 2023** (MeitY, Government of India) | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `E1` | `2027-01-01` | Grounded participant data minimization, roster access isolation, retention anonymization, and `k >= 10` aggregate reporting. |
| `SRC-EVT-007` | **MSU DI Repository — Foundation `v1.0.0` & Modules `MOD-02`–`MOD-13`** (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `E4` | `2027-01-01` | Authoritative ecosystem baseline for module integration boundaries, API conventions, and validator compliance. |

## 31. Traceability Matrix

| Functional Domain | Requirement IDs | Primary Entities | API Endpoints | Workflows | Test Scenarios |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Event Management** | `FR-EVT-001`–`FR-EVT-014` | `Event`, `EventCategory`, `EventPublication`, `EventCancellation`, `EventAttachmentReference` | `#3`–`#6`, `#10`–`#14` | `WF-EVT-01`, `06`, `13`–`15` | `TS-EVT-001`, `003`, `008`, `009`, `010` |
| **Opportunity Management** | `FR-EVT-015`–`FR-EVT-026` | `Opportunity`, `OpportunityCategory`, `OpportunityProvider`, `OpportunityVerification`, `OpportunityDeadline`, `OpportunityBookmark`, `OpportunityApplicationReference` | `#29`–`#37` | `WF-EVT-19`–`22` | `TS-EVT-010`–`013` |
| **Registration & Participation** | `FR-EVT-027`–`FR-EVT-038` | `EventCapacity`, `EventRegistration`, `EventRegistrationStatusHistory`, `EventWaitlist`, `EventParticipantReference` | `#17`–`#22`, `#28` | `WF-EVT-09`–`12` | `TS-EVT-004`, `005`, `007`, `008`, `017` |
| **Organizer & Approval** | `FR-EVT-039`–`FR-EVT-048` | `OrganizerProfileReference`, `EventOrganizer`, `EventReview`, `EventApproval` | `#1`, `#2`, `#7`–`#10` | `WF-EVT-01`–`06` | `TS-EVT-001`–`003`, `018` |
| **Eligibility Management** | `FR-EVT-049`–`FR-EVT-056` | `EventEligibilityRule`, `OpportunityEligibilityRule` | `#16`, `#17` | `WF-EVT-08` | `TS-EVT-006`, `017` |
| **Discovery & Calendar** | `FR-EVT-057`–`FR-EVT-072` | `EventSchedule`, `EventVenueReference`, `EventTag`, `EventReminderPolicy` | `#4`, `#15`, `#30`, `#41`, `#42` | `WF-EVT-07`, `14`, `25` | `TS-EVT-001`, `009`, `012` |
| **Participation & Certificates** | `FR-EVT-073`–`FR-EVT-080` | `EventAttendanceReference`, `EventCertificateReference` | `#23`–`#27` | `WF-EVT-16`–`18` | `TS-EVT-016` |
| **Feedback, Security, Analytics & Audit** | `FR-EVT-081`–`FR-EVT-100` | `EventFeedback`, `EventAuditEvent`, `EventMetricSnapshot` | `#38`–`#40`, `#43`, `#44` | `WF-EVT-23`, `24`, `26` | `TS-EVT-013`–`015`, `018` |

## 32. Future Enhancements

1. **AI-Personalized Opportunity Discovery (`SUB-AI-01`):** Opt-in multilingual recommendation ranking matching a student's academic programme (`MOD-03`) and bookmarks against `VERIFIED_*` opportunities.
2. **Open Badges 3.0 / W3C Verifiable Credential Export:** Optional cryptographically signed digital badge export layered atop `EventCertificateReference`.
3. **Co-Curricular Portfolio Integration (`MOD-16`):** Student-authorized sharing of verified MOD-14 participation references with `MOD-16` placement profiles.
4. **QR / Offline-Resilient Check-In Sync:** Signed offline check-in token batch verification for large outdoor sports or cultural venues with intermittent Wi-Fi.

## 33. Glossary

| Term | Definition |
| :--- | :--- |
| **Atomic Capacity Lock** | Database transaction lock (`SELECT ... FOR UPDATE` on `event_capacities`) ensuring concurrent registrations never exceed `max_capacity`. |
| **EventCertificateReference** | Verifiable MOD-14 record confirming event completion or award recognition with `confers_academic_credit = false`. |
| **iCalendar (RFC 5545)** | Standard calendar interchange format (`.ics`) supporting `VEVENT`, `RRULE`, `TZID`, `SEQUENCE`, and cancellation notices (`SRC-EVT-003`). |
| **k-Anonymity Suppression** | Privacy rule suppressing aggregate engagement or feedback slices with fewer than `k = 10` records. |
| **MOD-14** | MSU DI Module 14 — Events & Opportunities Management. |
| **SoD (Segregation of Duties)** | Governance safeguard preventing self-approval of events (`SoD-EVT-01`) or self-verification of external opportunities (`SoD-EVT-02`). |
| **VERIFIED_EXTERNAL** | Verification status for an external opportunity vetted by `RL-V08` for URL/provider safety, explicitly labeled as not operated or endorsed by MSU. |
| **VERIFIED_INSTITUTIONAL** | Verification status for an opportunity officially offered or vetted by an authorized university unit. |
| **Waitlist FIFO Promotion** | Deterministic promotion of the lowest-position waitlisted registration (`event_waitlists`) when a confirmed participant cancels. |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/events/opportunities` -> `/api/v1/events/opportunities` (10 occurrences); COR-03: `/api/v1/events/organizers` -> `/api/v1/events/organizers` (3 occurrences); COR-04: Realigned `4` AI Assistant references from `MOD-20` -> `SUB-AI-01`) without altering unrelated functional requirements.
