# MODULE 12 — STUDENT HELP DESK MANAGEMENT (MOD-12)

**Project:** MSU DI — MSU Digital Infrastructure (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`)
**Institution Context:** The Maharaja Sayajirao University of Baroda (Independent Research, Planning & Prototype Development — Not Officially Endorsed)
**Development ID:** `MSU-DI-DEV-012`
**Target File:** `docs/02_REQUIREMENTS/MODULE_12_STUDENT_HELP_DESK.md`
**Version:** `1.0.0`
**Date:** `01 January 2027`
**Developer & Project Owner:** Divyesh Bambhaniya
**Repository:** `https://github.com/dhundhwana-arch/MSUDI` (`main`)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-SRS-MOD-12` |
| **Development ID** | `MSU-DI-DEV-012` |
| **Module Name** | MOD-12 — Student Help Desk Management |
| **Version** | `1.0.0` |
| **Status** | Independent Research, Planning & Prototype Specification (`Draft — Pending Institutional Review`) |
| **Effective Date** | `01 January 2027` |
| **Author & Owner** | Divyesh Bambhaniya |
| **Evidence Baseline** | Repository `origin/main` (Foundation `v1.0.0`, `WP-001`, `MOD-02` through `MOD-11`), Public `msubaroda.ac.in` Help Centre & Cell Disclosures, UGC Regulations 2023, ISO/IEC 20000-1:2018, OWASP Cheat Sheet Series, DPDP Act 2023 |
| **Target Schema** | PostgreSQL `helpdesk` schema (with SQLite local Termux test parity) |
| **API Prefix** | `/api/v1/helpdesk/*`, `/api/v1/helpdesk/service-catalogue/*`, `/api/v1/helpdesk/knowledge-base/*`, `/api/v1/helpdesk/handoffs/*` |
| **UI / Visual Scope** | Strictly Excluded (Backend, Domain, Data, API, Security & Workflow Architecture Only) |

### Version History

| Version | Date | Author | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `01 January 2027` | Divyesh Bambhaniya | Initial complete implementation-oriented Software Requirements Specification (SRS) for MOD-12 Student Help Desk Management aligned with Foundation `v1.0.0` and `MOD-02`–`MOD-11`. |

## 2. Executive Summary

MOD-12 (**Student Help Desk Management**) establishes the centralized student support, service-request routing, knowledge-base, and service-quality management backbone of the **MSU DI** ecosystem. Large multi-faculty public universities handle tens of thousands of recurring student enquiries across admissions, academics, examinations, fees, scholarships, attendance, hostels, libraries, certificates, and digital portals. Without a structured service management architecture, student requests fragment across email inboxes, physical counters, ad-hoc messaging channels, and uncoordinated departmental offices, leaving students without status transparency and administrators without workload or resolution metrics.

MOD-12 operationalizes the core service principle: **One Student Request → Correct Department → Accountable Resolution → Transparent Tracking → Measurable Service Quality**. Modeled on recognized service management system concepts (`ISO/IEC 20000-1:2018` [`SRC-HLP-004`]), Indian statutory student grievance redressal expectations (`UGC Regulations, 2023` [`SRC-HLP-003`]), and privacy-by-design data minimization (`DPDP Act, 2023` [`SRC-HLP-006`]), MOD-12 provides:

1. **Unified Service Intake & Configurable Service Catalogue:** `14` configurable university service categories (`CAT-HLP-01`–`CAT-HLP-14`) mapping student requests to owning modules and institutional departments without hardcoding unverified MSU internal structures.
2. **Deterministic 13-State Ticket Lifecycle & SLA Engine:** Strict state-machine transitions (`DRAFT` through `CLOSED`/`CANCELLED`), configurable P1–P4 priorities, holiday-aware business calendars, automatic SLA pause/resume (`WAITING_FOR_STUDENT`), and 4-tier escalation (`Level 0`–`Level 3`).
3. **Strict Module Ownership & Privacy Boundaries:** MOD-12 owns **only** tickets, service catalogue definitions, queues, routing, SLA records, knowledge-base articles, and service-quality feedback. It never duplicates authoritative admission, exam, fee-ledger, attendance, scholarship, hostel, or library records, and enforces **Secure Handoff References** so sensitive medical, welfare, statutory-grievance, financial-credential, or cybersecurity details are never stored inside generic helpdesk tickets.
4. **Explainable Human-in-the-Loop AI Assistance:** Optional multilingual (`English`, `Gujarati`, `Hindi`) classification, duplicate detection, and FAQ recommendations via `SUB-AI-01` that remain strictly advisory unless explicitly policy-authorized, with zero autonomous disciplinary, welfare, or financial decision-making.
5. **Implementation-Ready Architecture:** `100` testable functional requirements (`FR-HLP-001`–`FR-HLP-100`), `13` non-functional requirements (`NFR-HLP-001`–`NFR-HLP-013`), `12` RBAC roles (`RL-H01`–`RL-H12`) with `4` Segregation of Duties rules, `32` conceptual entities in the `helpdesk` schema, `42` REST API endpoints, `25` detailed workflows (`WF-HLP-01`–`WF-HLP-25`), `4` Mermaid diagrams, `13` operational analytics metrics, `20` synthetic test scenarios (`Planned`), and `12` open institutional research questions.

## 3. Purpose and Objectives

### 3.1 Institutional Context & Problem Statement

Publicly accessible university pages on `msubaroda.ac.in` document a central Students' Facilitation Centre (`Help Centre`, `0265-2795555`, `info@msubaroda.ac.in`), links to examination forms/ordinances, head-office working hours (`Monday–Saturday 10:30 AM–06:10 PM`, closed `2nd` & `4th` Saturdays and Sundays [`SRC-HLP-001`]), and specialized statutory cells such as the Women's Grievance Redressal, Prevention of Sexual Harassment and Counseling Cell (`WGRC` [`SRC-HLP-002`]). However, internal ticketing software, inter-departmental routing SLAs, and cross-faculty escalation workflows are not publicly disclosed (`E3`). MOD-12 defines a clean, configurable digital service-management architecture that can support future institutional adoption without assuming unverified internal procedures (`E4`).

### 3.2 Core Objectives

| Objective ID | Objective Statement | Verification Mechanism |
| :--- | :--- | :--- |
| `OBJ-HLP-01` | Provide a single authenticated entry point for students to submit, track, update, reopen, and rate service requests across all university domains. | `FR-HLP-001`–`FR-HLP-014`, `TS-HLP-001`–`TS-HLP-002` |
| `OBJ-HLP-02` | Eliminate misrouted and orphaned requests through a configurable service catalogue, department queues, and accountable ownership transfers. | `FR-HLP-015`–`FR-HLP-024`, `FR-HLP-044`–`FR-HLP-053` |
| `OBJ-HLP-03` | Enforce transparent, deterministic ticket lifecycle transitions, holiday-aware SLA tracking, and configurable multi-level escalation. | `FR-HLP-025`–`FR-HLP-034`, `FR-HLP-054`–`FR-HLP-070` |
| `OBJ-HLP-04` | Deflect repetitive queries via an approved, versioned, multilingual Knowledge Base & FAQ repository. | `FR-HLP-071`–`FR-HLP-080`, `TS-HLP-015` |
| `OBJ-HLP-05` | Protect student privacy and institutional integrity by isolating internal staff notes and enforcing zero-copy secure handoffs for sensitive welfare, financial, and security cases. | `FR-HLP-081`–`FR-HLP-090`, `TS-HLP-013`–`TS-HLP-014` |
| `OBJ-HLP-06` | Deliver privacy-preserving operational intelligence (SLA compliance, reopen rate, queue backlog, satisfaction trends) without exposing individual student identities in aggregate reports. | `FR-HLP-091`–`FR-HLP-100`, Section 23 |

## 4. Scope

MOD-12 encompasses the following backend, domain, data, integration, and governance capabilities:

1. **Student Request Lifecycle Management:** Ticket intake, reference-ID generation, category/subcategory selection, faculty/department scoping, secure attachment metadata/scanning references, status tracking, student-visible conversation threads, conditional reopening, cancellation, and resolution feedback.
2. **Configurable Service Catalogue:** Full CRUD and versioning for university service categories, subcategories, owning departments/modules, eligibility rules, required payload schemas, permitted attachment MIME types, proposed SLA policies, and escalation owners.
3. **Explainable Classification & Routing Engine:** Rule-based deterministic routing with optional AI-assisted multilingual (`EN`/`GU`/`HI`) classification, duplicate detection, FAQ suggestion, and summarization via `SUB-AI-01` under strict confidence thresholds and human review.
4. **Queue, Assignment & Workload Management:** Department queues, service-owner routing, individual agent assignment/reassignment, inter-departmental transfers, optimistic-concurrency conflict handling, and unassigned ticket monitoring.
5. **Priority, Business Calendar, SLA & Escalation Engine:** Configurable P1–P4 priorities, institutional working hours and holiday calendars, SLA clock start/pause/resume/breach evaluation, and 4-tier (`L0`–`L3`) escalation workflows.
6. **Knowledge Base & FAQ Governance:** Multilingual article authoring, peer review, formal approval, versioning, scheduled publication/expiry, full-text search, related-article linking, and student helpfulness feedback.
7. **Controlled Communication & Secure Handoff:** Strictly separated student-visible replies vs. internal staff notes, `MOD-13` notification event emission (without sensitive payload leakage), and auditable zero-copy secure handoff references to `MOD-09`, `MOD-05`, `MOD-19`, and other authoritative modules.
8. **Feedback, Analytics & Immutable Audit Logging:** Post-resolution ratings, privacy-preserving aggregate service metrics, `MOD-18` analytics export snapshots, and hash-chained tamper-evident audit trails.

## 5. Out-of-Scope

To preserve strict architectural boundaries across MSU DI, the following are explicitly **out of scope** for MOD-12:

1. **Frontend & Visual Design:** No HTML, CSS, JavaScript, React/Next.js components, page layouts, wireframes, color themes, or UI mockups (deferred until owner provides approved UI specifications).
2. **Authoritative Domain Record Ownership:** MOD-12 does **not** store or modify official admission applications (`MOD-02`), course/enrollment rosters (`MOD-03`), examination marks/re-evaluation records (`MOD-04`), fee ledgers/payment transactions (`MOD-05`), attendance logs (`MOD-06`), faculty HR profiles (`MOD-07`/`MOD-17`), hostel room allocations (`MOD-10`), or library circulation ledgers (`MOD-11`).
3. **Sensitive Case Adjudication Storage:** MOD-12 does **not** serve as a repository for medical diagnoses, confidential counseling/WGRC investigation dossiers (`MOD-09`/statutory committees), full bank/card credentials (`MOD-05`), passwords/OTPs (`MOD-01`), or forensic cybersecurity incident artifacts (`MOD-19`).
4. **Notification Delivery Channels:** SMTP, SMS gateways, WhatsApp/push notification delivery, and template rendering belong exclusively to `MOD-13`.
5. **Live Production University Integrations:** No live connections to `msubaroda.ac.in`, existing university ERP/exam portals, or real student/faculty PII.
6. **Autonomous High-Impact AI Decisions:** No AI engine may autonomously reject grievances, alter grades/fees/scholarships, impose disciplinary penalties, or close unresolved tickets without human authorization.
7. **General Enterprise IT Asset / CMDB Management:** Hardware inventory, network switch provisioning, and campus physical facility work-order execution remain in `MOD-10`/`MOD-17`.

## 6. Assumptions and Constraints

### 6.1 Architectural & Domain Assumptions

| ID | Assumption | Evidence Class | Impact if Changed |
| :--- | :--- | :--- | :--- |
| `ASM-HLP-01` | All student and staff actors authenticate via `MOD-01` (Central Identity & SSO) issuing signed JWTs with verified `subject_id`, `role_codes`, and `department_ids`. | `E4` | Requires fallback local auth adapter during isolated prototype testing. |
| `ASM-HLP-02` | Institutional department hierarchy and active department IDs are read from `MOD-08` (`Department Management`) via cached read-only reference contracts. | `E4` | Service routing would require temporary local department master stubs. |
| `ASM-HLP-03` | Proposed SLA targets (e.g., P1 response `2` business hours) and working-hour defaults (`Mon–Sat 10:30–18:10`, excluding `2nd`/`4th` Saturdays and Sundays, modeled on public MSUB head-office hours [`SRC-HLP-001`]) are configurable examples, not official MSU commitments. | `E1`/`E4` | Must be overridden by institutional governance policy prior to production rollout. |
| `ASM-HLP-04` | `MOD-12` is primarily student-facing; faculty/staff IT support routing from `MOD-07` (`FR-FAC-063`, `ORQ-FAC-007`) is gated behind an explicit configuration flag (`mod12_staff_enabled`, default `false`). | `E4` | If enabled, staff-scoped service catalogue items and separate queues are activated without mixing student PII. |
| `ASM-HLP-05` | Historical numbering note: `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` originally listed Library under `MOD-12`; subsequent approved architecture established `MOD-11` as Library Management and `MOD-12` as Student Help Desk Management. Existing research register is preserved unmodified per governance rules. | `E4` | Register harmonization deferred to a future documentation maintenance work package. |
| `ASM-HLP-06` | All test datasets, student IDs, ticket descriptions, and department codes in this specification are 100% synthetic. | `E4` | Zero real institutional or personal data is permitted in prototype environments. |

### 6.2 Technical & Regulatory Constraints

1. **Stack Alignment:** Python 3 / FastAPI modular monolith service with PostgreSQL `helpdesk` schema in production and SQLite parity for local Android/Termux validation.
2. **Data Minimization & Privacy:** Compliance-aligned design with the Digital Personal Data Protection Act, 2023 (`SRC-HLP-006`) — purpose limitation, minimal retention, role-scoped visibility, and zero sensitive details in notification previews.
3. **Statutory Grievance Alignment:** Supports configurable routing and tracking hooks compatible with `UGC (Redressal of Grievances of Students) Regulations, 2023` (`SRC-HLP-003`) without claiming formal legal certification.
4. **Immutable Auditability:** Every state transition, assignment change, escalation, sensitive handoff, and privileged read must write an append-only audit event.

## 7. Stakeholders and User Roles

MOD-12 defines `12` distinct, least-privilege roles (`RL-H01`–`RL-H12`) mapped to university support operations without assuming fixed real-world MSUB job titles:

| Role ID | Role Name | Primary Responsibility | Scope of Visibility |
| :--- | :--- | :--- | :--- |
| `RL-H01` | **Student** | Submits tickets, uploads permitted attachments, tracks own cases, replies to info requests, reopens/cancels within rules, searches FAQ, submits feedback. | Own tickets and student-visible comments/attachments only; public published KB articles. |
| `RL-H02` | **Help Desk Agent** | Tier-0/Tier-1 intake triage, acknowledgement, classification verification, FAQ response, initial resolution, or routing to owning department queue. | Assigned tickets and unassigned central intake queue; never restricted sensitive handoff payloads. |
| `RL-H03` | **Help Desk Supervisor** | Monitors unassigned queues, SLA risks, agent workloads, reassigns tickets, approves Tier-1 escalations, reviews reopen trends. | Central help desk queues and agents within assigned campus/faculty scope. |
| `RL-H04` | **Service Catalogue Administrator** | Configures service categories, subcategories, eligibility rules, attachment allowlists, SLA policy templates, and business calendars. | Service catalogue, SLA policies, and calendars only; **no** access to individual student ticket bodies. |
| `RL-H05` | **Department Service Owner** | Accountable head/coordinator of a department's service queue (`MOD-08` reference); accepts transfers, assigns departmental agents, handles Level-2 escalations. | Tickets routed to own department(s) only. |
| `RL-H06` | **Departmental Support Agent** | Investigates and resolves domain-specific tickets assigned within their department queue; adds internal notes and student-visible responses. | Tickets assigned to self or own department queue (read-only on unassigned dept queue). |
| `RL-H07` | **Knowledge Base Editor** | Drafts, revises, and translates (`EN`/`GU`/`HI`) Knowledge Base articles and FAQs; submits drafts for approval. | KB drafts, versions, and anonymized article feedback; no ticket PII. |
| `RL-H08` | **Knowledge Base Approver** | Reviews, approves, publishes, retires, or rejects KB article versions to ensure institutional accuracy. | KB review queue and published/archived versions; cannot approve own authored drafts (`SoD-HLP-02`). |
| `RL-H09` | **Escalation Authority** | Senior authorized institutional officer handling Level-3 escalations, SLA breach interventions, and cross-departmental deadlocks. | Escalated tickets explicitly routed to their authority level; audited on every view. |
| `RL-H10` | **System Administrator** | Manages system configuration, feature flags (e.g., `mod12_staff_enabled`), integration health, and backup/recovery operations. | Infrastructure & config metadata; **denied** routine read access to ticket bodies/internal notes without break-glass authorization (`SoD-HLP-04`). |
| `RL-H11` | **Security Auditor** | Reviews immutable audit logs, RBAC access anomalies, sensitive handoff logs, and malware-rejection events. | Read-only access to `helpdesk_audit_events` and security telemetry; zero write/mutation rights. |
| `RL-H12` | **Institutional Analytics Viewer** | Views approved aggregate service metrics, SLA compliance dashboards, and trend snapshots (`MOD-18` feed). | Anonymized aggregate `service_metric_snapshots` only (`k >= 10` suppression); zero student PII. |

## 8. Functional Requirements

MOD-12 specifies `100` testable functional requirements (`FR-HLP-001`–`FR-HLP-100`) grouped into 10 functional domains.

### Category A: Student Request Management (`FR-HLP-001`–`FR-HLP-014`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-001` | The system shall allow an authenticated student (`RL-H01`) to create a new support request in `DRAFT` or `SUBMITTED` state via an idempotent submission contract (`Idempotency-Key`). | `RL-H01` | Must | `TS-HLP-001` |
| `FR-HLP-002` | Upon ticket submission, the system shall generate a globally unique, non-sequential human-readable ticket reference ID formatted as `HLP-YYYY-NNNNNN` backed by a UUIDv7 primary key. | System | Must | `TS-HLP-001` |
| `FR-HLP-003` | The system shall require selection of an active `service_catalogue_item_id` (and corresponding category/subcategory) and validate student eligibility against `MOD-01`/`MOD-03` attributes before accepting submission. | `RL-H01`, System | Must | `TS-HLP-002` |
| `FR-HLP-004` | The system shall enforce structured validation on `subject` (`10`–`200` UTF-8 chars), `description` (`20`–`5,000` UTF-8 chars), preferred language (`en`, `gu`, `hi`), and any service-specific required metadata fields. | `RL-H01`, System | Must | `TS-HLP-002`, `TS-HLP-017` |
| `FR-HLP-005` | Where a service catalogue item requires departmental scoping, the system shall allow the student to select an active faculty/department ID validated against `MOD-08`. | `RL-H01`, `MOD-08` | Must | `TS-HLP-001` |
| `FR-HLP-006` | The system shall support attaching up to `5` supporting files per ticket (max `5 MB` each, configurable per service item), storing only validated object-storage references, SHA-256 digests, and malware-scan statuses. | `RL-H01`, System | Must | `TS-HLP-012` |
| `FR-HLP-007` | The system shall automatically detect and warn against potential credential/secret patterns (e.g., 16-digit card numbers, OTPs, password keywords) in student input before persistence and block raw secret storage. | System | Must | `TS-HLP-014` |
| `FR-HLP-008` | Upon submission, the system shall record immutable UTC `created_at` and `submitted_at` timestamps and emit an acknowledgement event to `MOD-13` containing only the ticket reference ID and status (zero sensitive body text). | System, `MOD-13` | Must | `TS-HLP-001` |
| `FR-HLP-009` | The system shall allow students to list and filter their own tickets by status, category, and date range with cursor-based pagination, strictly enforcing `student_id == caller.subject_id`. | `RL-H01` | Must | `TS-HLP-003` |
| `FR-HLP-010` | The system shall display the student's real-time ticket status, assigned owning department name (configurable visibility), expected SLA target window (without internal staff metrics), and chronological student-visible communication history. | `RL-H01` | Must | `TS-HLP-001`, `TS-HLP-013` |
| `FR-HLP-011` | The system shall allow the student to post additional information or requested clarifications when the ticket is in `SUBMITTED`, `ACKNOWLEDGED`, `UNDER_TRIAGE`, `ASSIGNED`, `IN_PROGRESS`, or `WAITING_FOR_STUDENT` state. | `RL-HLP-01` | Must | `TS-HLP-008` |
| `FR-HLP-012` | The system shall allow the student to reopen a `RESOLVED` ticket within the configurable reopen window (proposed default: `7` calendar days) by supplying a mandatory `reopen_reason`, capped at a configurable maximum reopen count (proposed default: `2`). | `RL-H01` | Must | `TS-HLP-010` |
| `FR-HLP-013` | The system shall allow the student to confirm resolution and transition a `RESOLVED` ticket to `CLOSED`, or cancel their own ticket while in `DRAFT`, `SUBMITTED`, `ACKNOWLEDGED`, `UNDER_TRIAGE`, or `WAITING_FOR_STUDENT` state with a mandatory reason. | `RL-HLP-01` | Must | `TS-HLP-005` |
| `FR-HLP-014` | The system shall allow the student to submit a single resolution satisfaction rating (`1`–`5`) and optional comment once a ticket reaches `RESOLVED` or `CLOSED`, within a configurable feedback window (proposed default: `14` days). | `RL-H01` | Must | `TS-HLP-016` |

### Category B: Service Catalogue Management (`FR-HLP-015`–`FR-HLP-024`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-015` | The system shall allow `RL-H04` (Service Catalogue Administrator) to create, update, version, activate, and retire service categories, subcategories, and `ServiceCatalogueItem` entries. | `RL-H04` | Must | `TS-HLP-017` |
| `FR-HLP-016` | Every `ServiceCatalogueItem` shall define: `service_code`, multilingual names/descriptions (`en`/`gu`/`hi`), owning module (`MOD-XX`), configurable owning department ID (`MOD-08`), eligibility expression, required JSON metadata schema, permitted attachment MIME types, default `sla_policy_id`, escalation owner role, availability status, and `evidence_class`. | `RL-HLP-04` | Must | `TS-HLP-001` |
| `FR-HLP-017` | The system shall support `sensitive_handoff_required` flags on catalogue items (e.g., medical welfare, WGRC/POSH, security incidents, payment credential disputes) so intake immediately enforces minimal-data capture and triggers secure module handoff. | `RL-HLP-04`, System | Must | `TS-HLP-014` |
| `FR-HLP-018` | Retiring or modifying a `ServiceCatalogueItem` shall create a new immutable version while preserving historical snapshot references on existing tickets so past SLA and ownership terms remain auditable. | `RL-HLP-04`, System | Must | `TS-HLP-018` |
| `FR-HLP-019` | The system shall allow `RL-H04` to configure `ServiceOwnership` mappings linking each service item and optional faculty/campus scope to a primary `DepartmentServiceQueue` and backup escalation queue. | `RL-H04`, `RL-H05` | Must | `TS-HLP-004` |
| `FR-HLP-020` | The system shall enforce that no `ServiceCatalogueItem` can be set to `ACTIVE` without a valid owning queue, an active `SLAPolicy`, and a designated Level-2 escalation owner. | System | Must | `TS-HLP-017` |
| `FR-HLP-021` | The system shall expose a read-only, cacheable public/authenticated catalogue query endpoint returning only `ACTIVE` services eligible for the requesting student's enrollment context. | `RL-H01`, System | Must | `TS-HLP-001` |
| `FR-HLP-022` | The system shall allow `RL-H04` to configure per-service `student_visibility_mode` controlling whether individual agent names are masked behind department/desk identifiers. | `RL-HLP-04` | Should | `TS-HLP-013` |
| `FR-HLP-023` | The system shall support scheduled activation and suspension windows on seasonal services (e.g., admission counseling support, exam form window support) without manual midnight intervention. | `RL-H04`, System | Should | `TS-HLP-017` |
| `FR-HLP-024` | All catalogue modifications shall record before/after diffs in `helpdesk_audit_events` and require dual-review approval if modifying statutory grievance routing rules. | `RL-H04`, `RL-H09` | Must | `TS-HLP-018` |

### Category C: Ticket Lifecycle Management (`FR-HLP-025`–`FR-HLP-034`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-025` | The system shall enforce a deterministic 13-state ticket lifecycle: `DRAFT`, `SUBMITTED`, `ACKNOWLEDGED`, `UNDER_TRIAGE`, `ASSIGNED`, `IN_PROGRESS`, `WAITING_FOR_STUDENT`, `WAITING_FOR_DEPARTMENT`, `ESCALATED`, `RESOLVED`, `CLOSED`, `REOPENED`, `CANCELLED`. | System | Must | `TS-HLP-005` |
| `FR-HLP-026` | The system shall reject any state transition not explicitly permitted by the state transition table (Section 10) with HTTP `409 Conflict` and structured error code `ERR_HLP_INVALID_TRANSITION`. | System | Must | `TS-HLP-005` |
| `FR-HLP-027` | The system shall validate caller role and ticket ownership/assignment permissions before executing any state transition, rejecting unauthorized transitions with HTTP `403 Forbidden`. | System | Must | `TS-HLP-003`, `TS-HLP-004` |
| `FR-HLP-028` | The system shall mandate a non-empty `transition_reason` (minimum `10` chars) for `WAITING_FOR_STUDENT`, `WAITING_FOR_DEPARTMENT`, `ESCALATED`, `RESOLVED`, `REOPENED`, and `CANCELLED` transitions. | All Actors | Must | `TS-HLP-005` |
| `FR-HLP-029` | Every valid state change shall atomically update `helpdesk_tickets.current_status`, append an immutable row to `ticket_status_history`, adjust `sla_instances` clock state, and append a `helpdesk_audit_events` record. | System | Must | `TS-HLP-005`, `TS-HLP-018` |
| `FR-HLP-030` | The system shall support automated auto-closure of `RESOLVED` tickets after the configurable confirmation window expires (proposed default: `7` calendar days without student response), recording `system_auto_close` as actor. | System | Should | `TS-HLP-010` |
| `FR-HLP-031` | The system shall enforce optimistic concurrency control (`version` / `If-Match` ETag) on all ticket status and assignment mutations to prevent lost updates. | System | Must | `TS-HLP-006` |
| `FR-HLP-032` | Transitioning a ticket to `RESOLVED` shall require a non-empty `resolution_code` (from a standardized taxonomy), a student-visible `resolution_summary`, and zero unresolved mandatory child handoffs. | `RL-H02`, `RL-H05`, `RL-H06` | Must | `TS-HLP-005` |
| `FR-HLP-033` | Reopening a `RESOLVED` ticket shall increment `reopen_count`, transition state to `REOPENED`, resume or issue a reopen SLA target, and route back to the last owning department supervisor (`RL-H03`/`RL-H05`). | `RL-H01`, System | Must | `TS-HLP-010` |
| `FR-HLP-034` | `CLOSED` and `CANCELLED` tickets shall be terminal and immutable except for post-closure feedback submission (within window) and authorized legal/audit retention holds. | System | Must | `TS-HLP-005` |

### Category D: Intelligent Classification & AI Assistance (`FR-HLP-035`–`FR-HLP-043`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-035` | The system shall classify every submitted ticket across 8 dimensions: `service_category`, `owning_department_id`, `request_type` (`ENQUIRY`, `SERVICE_REQUEST`, `INCIDENT`, `GRIEVANCE_ROUTING`), `priority`, `complexity` (`LOW`, `MEDIUM`, `HIGH`), `required_expertise`, `student_visibility`, and `escalation_eligibility`. | `RL-H02`, System | Must | `TS-HLP-001` |
| `FR-HLP-036` | The system shall provide a deterministic rule-based classification engine that operates with zero dependency on external AI models so core helpdesk operations remain 100% functional if `SUB-AI-01` is unavailable. | System | Must | `TS-HLP-001` |
| `FR-HLP-037` | When `SUB-AI-01` (AI University Assistant) is enabled, the system may invoke an asynchronous advisory classification call supporting `English`, `Gujarati`, and `Hindi` text to recommend category, department, priority, and top-3 KB articles. | System, `SUB-AI-01` | Should | `TS-HLP-011` |
| `FR-HLP-038` | Every AI classification or routing recommendation shall be persisted in `ticket_classification_proposals` with `model_version`, `confidence_score` (`0.00`–`1.00`), `explanation_tags`, and `review_status` (`PENDING`, `ACCEPTED`, `OVERRIDDEN`, `REJECTED`). | System | Must | `TS-HLP-018` |
| `FR-HLP-039` | AI recommendations shall remain strictly **advisory** (human-in-the-loop review by `RL-H02`/`RL-H03`) unless an explicitly approved, non-sensitive service policy permits auto-triage above a configurable confidence threshold (proposed default: `>= 0.92`). | `RL-H02`, `RL-H04` | Must | `TS-HLP-011` |
| `FR-HLP-040` | The system shall strictly prohibit automated AI decision-making or auto-closure for welfare, scholarship, disciplinary, financial-dispute, examination-challenge, or cybersecurity-tagged tickets regardless of confidence score. | System | Must | `TS-HLP-014` |
| `FR-HLP-041` | The system shall detect potential duplicate open tickets submitted by the same student (same service item + high lexical/semantic similarity within a configurable window, proposed default: `72` hours) and flag them for agent review or student confirmation before linking via `duplicate_ticket_references`. | System, `RL-H02` | Must | `TS-HLP-011` |
| `FR-HLP-042` | Authorized agents (`RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`) may manually override any classification dimension with a mandatory reason, feeding anonymized correction pairs back for classification-rule tuning. | `RL-H02`, `RL-H05` | Must | `TS-HLP-018` |
| `FR-HLP-043` | The system may offer optional AI-generated thread summaries for long multi-turn tickets (`>= 5` messages) to assist escalated reviewers (`RL-H05`, `RL-H09`), clearly labeled as `AI-Generated Summary — Verify Against Primary Thread` and excluded from official student-facing resolution text unless edited and approved by a human agent. | `RL-H05`, `RL-H09`, `MOD-20` | Could | `TS-HLP-018` |

### Category E: Departmental Assignment & Routing (`FR-HLP-044`–`FR-HLP-053`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-044` | The system shall route every classified ticket to its authoritative `DepartmentServiceQueue` derived from `ServiceOwnership` and `MOD-08` department mappings. | System, `RL-H02` | Must | `TS-HLP-004` |
| `FR-HLP-045` | The system shall allow `RL-H03` (Help Desk Supervisor) and `RL-H05` (Department Service Owner) to assign queued tickets to eligible active `SupportAgent` records (`RL-H02`/`RL-H06`) belonging to that queue. | `RL-H03`, `RL-H05` | Must | `TS-HLP-006` |
| `FR-HLP-046` | The system shall support explicit agent assignment acceptance or decline (with mandatory reason) within a configurable acceptance window before flagging the supervisor. | `RL-H02`, `RL-H06` | Should | `TS-HLP-006` |
| `FR-HLP-047` | The system shall support ticket reassignment between agents within the same queue, preserving full immutable history in `ticket_assignments` with `assigned_by`, `reason`, and `unassigned_at`. | `RL-H03`, `RL-H05` | Must | `TS-HLP-006` |
| `FR-HLP-048` | The system shall support inter-departmental ticket transfer (`Department A` → `Department B`) requiring a mandatory transfer justification; transfers automatically clear the prior individual assignee and place the ticket into the receiving department's intake queue. | `RL-H03`, `RL-H05` | Must | `TS-HLP-004` |
| `FR-HLP-049` | To prevent "ticket ping-pong," if a ticket is transferred more than a configurable threshold (proposed default: `2` inter-departmental transfers), the system shall automatically flag `RL-H03` (Help Desk Supervisor) for ownership arbitration. | System, `RL-H03` | Must | `TS-HLP-009` |
| `FR-HLP-050` | The system shall prevent concurrent double-assignment conflicts using atomic row-level version checks (`409 Conflict` if another supervisor/agent claimed the ticket simultaneously). | System | Must | `TS-HLP-006` |
| `FR-HLP-051` | The system shall expose real-time queue workload views to `RL-H03` and `RL-H05` showing active ticket count per agent, priority distribution, and average age — strictly scoped to their own authorized queue(s). | `RL-H03`, `RL-H05` | Must | `TS-HLP-004` |
| `FR-HLP-052` | The system shall continuously monitor unassigned tickets exceeding configurable queue-wait thresholds (e.g., `50%` of first-response SLA) and alert the queue's `RL-H03`/`RL-H05` via `MOD-13`. | System, `MOD-13` | Must | `TS-HLP-009` |
| `FR-HLP-053` | The system shall support linking related tickets (`PARENT_CHILD`, `DUPLICATE_OF`, `BLOCKED_BY`, `RELATED_TO`) via `ticket_relations` so mass incidents (e.g., portal downtime during exam form filling) can be coordinated cleanly without exposing other students' identities. | `RL-H02`, `RL-H03` | Should | `TS-HLP-011` |

### Category F: Priority & SLA Management (`FR-HLP-054`–`FR-HLP-062`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-054` | The system shall support 4 configurable priority levels: `P1` (Critical Service Disruption), `P2` (High Priority), `P3` (Normal), and `P4` (Low Priority), determined by a configurable Urgency × Impact matrix. | `RL-H04`, System | Must | `TS-HLP-007` |
| `FR-HLP-055` | The system shall allow `RL-H04` to define reusable `SLAPolicy` templates specifying first-response target minutes, resolution target minutes, warning threshold percentages (e.g., `75%`, `90%`), and linked `BusinessCalendar`. | `RL-H04` | Must | `TS-HLP-007` |
| `FR-HLP-056` | The system shall compute SLA elapsed and remaining business minutes exclusively against the ticket's bound `BusinessCalendar` (working days, working hours, and institutional holidays stored in `support_holiday_calendars`). | System | Must | `TS-HLP-007` |
| `FR-HLP-057` | The system shall automatically **pause** the resolution SLA clock when a ticket transitions to `WAITING_FOR_STUDENT` and **resume** it immediately when the student replies or the ticket exits `WAITING_FOR_STUDENT`, recording exact pause intervals. | System | Must | `TS-HLP-008` |
| `FR-HLP-058` | The system shall **not** pause the SLA clock during `WAITING_FOR_DEPARTMENT` or internal reassignments so institutional handoff delays remain transparently measured. | System | Must | `TS-HLP-008` |
| `FR-HLP-059` | Authorized supervisors (`RL-H03`, `RL-H05`, `RL-H09`) may upgrade or downgrade ticket priority with a mandatory reason recorded in `ticket_priority_history`, recalculating remaining SLA targets deterministically without erasing original breach history. | `RL-H03`, `RL-H05`, `RL-H09` | Must | `TS-HLP-007` |
| `FR-HLP-060` | A background SLA evaluator job shall detect `WARNING` and `BREACHED` thresholds for both first-response and resolution SLAs, updating `sla_instances` and triggering escalation/alert events idempotently. | System, `MOD-13` | Must | `TS-HLP-009` |
| `FR-HLP-061` | All SLA computations shall use UTC timestamps internally and convert display boundaries deterministically using the institutional IANA timezone (`Asia/Kolkata`). | System | Must | `TS-HLP-007` |
| `FR-HLP-062` | Internal SLA breach flags, escalation tier names, and departmental delay attribution shall remain hidden from `RL-H01` (Student) endpoints; students see only standard status and estimated response guidance. | System | Must | `TS-HLP-013` |

### Category G: Escalation Management (`FR-HLP-063`–`FR-HLP-070`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-063` | The system shall implement a configurable 4-tier escalation hierarchy: `L0` (Initial Help Desk), `L1` (Help Desk Supervisor `RL-H03`), `L2` (Department Service Owner `RL-H05`), and `L3` (Authorized Institutional Escalation Authority `RL-H09`). | System, `RL-H04` | Must | `TS-HLP-009` |
| `FR-HLP-064` | Escalations shall be triggered automatically upon configurable conditions: SLA breach, approaching P1/P2 breach, excessive inter-departmental transfers (`> 2`), repeated reopenings (`>= 2`), or manual escalation by an authorized actor. | System, `RL-H02`, `RL-H03`, `RL-H05` | Must | `TS-HLP-009` |
| `FR-HLP-065` | Students (`RL-H01`) may submit a single controlled escalation request on their own open ticket **only** after the configured first-response or resolution SLA window has elapsed without substantive update. | `RL-H01` | Should | `TS-HLP-009` |
| `FR-HLP-066` | Every escalation event shall create an immutable `ticket_escalations` record capturing `from_level`, `to_level`, `trigger_type` (`AUTO_SLA`, `AUTO_TRANSFER`, `AUTO_REOPEN`, `MANUAL_STAFF`, `STUDENT_ELIGIBLE`), `target_authority_role`, `reason`, and `acknowledged_at`. | System | Must | `TS-HLP-009`, `TS-HLP-018` |
| `FR-HLP-067` | Escalation recipients (`RL-H03`, `RL-H05`, `RL-H09`) shall be required to explicitly acknowledge an escalation and record an intervention action (reassign, expedite, authorize cross-department coordination, or provide authoritative resolution). | `RL-H03`, `RL-H05`, `RL-H09` | Must | `TS-HLP-009` |
| `FR-HLP-068` | If an escalation remains unacknowledged past its configurable acknowledgment window, the system shall automatically step up to the next configured escalation tier and log an audit alert. | System, `MOD-13` | Must | `TS-HLP-009` |
| `FR-HLP-069` | Escalation role bindings shall be entirely data-driven via `escalation_policies` (referencing `MOD-08` department roles) so MSU DI never hardcodes specific real-world university official titles. | `RL-H04` | Must | `TS-HLP-009` |
| `FR-HLP-070` | De-escalation shall require explicit authorization from the current escalation tier authority with a documented rationale and audit entry. | `RL-H03`, `RL-H05`, `RL-H09` | Should | `TS-HLP-018` |

### Category H: Knowledge Base & FAQ (`FR-HLP-071`–`FR-HLP-080`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-071` | The system shall allow `RL-H07` (Knowledge Base Editor) to create and edit structured KB articles and FAQs organized by `KnowledgeBaseCategory` and linked to one or more `ServiceCatalogueItem` records. | `RL-H07` | Must | `TS-HLP-015` |
| `FR-HLP-072` | Every KB article shall support versioned multilingual content (`en`, `gu`, `hi`) stored in `knowledge_base_versions` with immutable version numbers (`v1`, `v2`, ...). | `RL-H07`, `RL-H08` | Must | `TS-HLP-015` |
| `FR-HLP-073` | KB article versions shall follow a controlled editorial lifecycle: `DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED` → `EXPIRED` / `ARCHIVED` (or `REJECTED` back to `DRAFT`). | `RL-H07`, `RL-H08` | Must | `TS-HLP-015` |
| `FR-HLP-074` | The system shall enforce Segregation of Duties (`SoD-HLP-02`) prohibiting the author (`created_by`) of a KB version from approving or publishing that same version. | System | Must | `TS-HLP-015` |
| `FR-HLP-075` | Each published KB version shall support `effective_from` and optional `expires_at` timestamps; expired articles shall automatically hide from student search and notify `RL-H07` for review. | `RL-H08`, System | Should | `TS-HLP-015` |
| `FR-HLP-076` | The system shall provide fast full-text and tag-based KB search across `PUBLISHED` articles filtered by language, category, and visibility (`PUBLIC_STUDENT` vs. `INTERNAL_AGENT`). | `RL-H01`, `RL-H02`, `RL-H06` | Must | `TS-HLP-015` |
| `FR-HLP-077` | The system shall support linking related KB articles (`related_article_ids`) and displaying relevant published FAQs during ticket intake to encourage self-service deflection before ticket creation. | `RL-H01`, System | Should | `TS-HLP-015` |
| `FR-HLP-078` | Students and agents may submit binary helpfulness feedback (`HELPFUL` / `NOT_HELPFUL`) plus optional short reason tags on published articles, stored in `article_feedback` without exposing student identity in editorial analytics. | `RL-H01`, `RL-H02` | Must | `TS-HLP-016` |
| `FR-HLP-079` | Agents resolving tickets may attach one or more `PUBLISHED` `PUBLIC_STUDENT` KB article references to their resolution response to track KB-assisted resolution effectiveness. | `RL-H02`, `RL-H06` | Should | `TS-HLP-015` |
| `FR-HLP-080` | `INTERNAL_AGENT` runbooks and troubleshooting articles shall be strictly inaccessible to `RL-H01` endpoints (`403`/`404` enforcement at query layer). | System | Must | `TS-HLP-013` |

### Category I: Communication Management & Secure Handoff (`FR-HLP-081`–`FR-HLP-090`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-081` | The system shall store student-visible conversation messages in `ticket_comments` and internal staff-only collaboration notes in a **physically separate table** (`internal_staff_notes`) to eliminate accidental visibility-flag leaks. | System | Must | `TS-HLP-013` |
| `FR-HLP-082` | Every `ticket_comments` and `internal_staff_notes` entry shall record immutable `sender_subject_id`, `sender_role_code`, `created_at` (UTC), sanitized body text, and optional validated attachment references. | All Actors | Must | `TS-HLP-013` |
| `FR-HLP-083` | Student-facing API serializers (`StudentTicketDetailDTO`) shall be structurally incapable of querying or serializing `internal_staff_notes`, `ticket_classification_proposals`, or internal escalation commentary. | System | Must | `TS-HLP-013` |
| `FR-HLP-084` | The system shall publish asynchronous notification events (ticket created, acknowledged, info requested, escalated, resolved, closed) to `MOD-13` via a transactional outbox, storing only `notification_dispatch_ref` and delivery status references. | System, `MOD-13` | Must | `TS-HLP-001` |
| `FR-HLP-085` | Notification event payloads sent to `MOD-13` shall **never** include ticket description text, attachment links, internal notes, or sensitive category labels in push/SMS/email preview fields. | System, `MOD-13` | Must | `TS-HLP-014` |
| `FR-HLP-086` | When a student request falls under a sensitive domain (medical/counseling welfare, statutory WGRC/anti-ragging grievance, financial credential/refund dispute, or cybersecurity incident), the system shall execute a **Secure Module Handoff** (`WF-HLP-21`–`WF-HLP-23`) generating an opaque `SecureHandoffReference` token to the authoritative module (`MOD-09`, `MOD-05`, `MOD-19`). | `RL-H02`, `RL-H03`, System | Must | `TS-HLP-014` |
| `FR-HLP-087` | Upon confirmed secure handoff acceptance by the receiving module, MOD-12 shall retain only minimal routing metadata (`handoff_id`, `target_module`, `handoff_status`, `created_at`) and purge any transient sensitive text or quarantine attachments per retention rules. | System | Must | `TS-HLP-014` |
| `FR-HLP-088` | The system shall support verified attachment downloads exclusively via short-lived, single-scope signed URLs (`<= 300s` TTL) issued only after RBAC verification and `malware_scan_status == 'CLEAN'`. | System | Must | `TS-HLP-012` |
| `FR-HLP-089` | Attachments flagged `INFECTED` or `SCAN_FAILED` by the malware-scanning service (`MOD-19` integration) shall be quarantined immediately, blocked from download, and logged in `helpdesk_audit_events`. | System, `MOD-19` | Must | `TS-HLP-012` |
| `FR-HLP-090` | Comments and internal notes shall be append-only; corrections must be posted as subsequent entries (with optional staff redaction workflow that preserves original cryptographic audit hash for legal/security review). | System | Must | `TS-HLP-018` |

### Category J: Feedback, Analytics & Audit Governance (`FR-HLP-091`–`FR-HLP-100`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :--- | :--- |
| `FR-HLP-091` | The system shall capture post-resolution student feedback in `ticket_feedback` (overall satisfaction `1`–`5`, resolution clarity `1`–`5`, response timeliness `1`–`5`, optional free-text) linked strictly once per ticket (`UNIQUE(ticket_id)`). | `RL-H01` | Must | `TS-HLP-016` |
| `FR-HLP-092` | The system shall capture periodic service-catalogue-level feedback in `service_feedback` to measure usability and clarity of specific university services independent of single incidents. | `RL-H01` | Should | `TS-HLP-016` |
| `FR-HLP-093` | Aggregate feedback and departmental performance reports shall strip `student_id` and suppress any slice with fewer than `k = 10` tickets/responses (`k`-anonymity threshold) to prevent re-identification of students. | System, `RL-H12` | Must | `TS-HLP-016` |
| `FR-HLP-094` | The system shall generate scheduled `service_metric_snapshots` (daily/weekly/monthly) computing all 13 operational metrics (Section 23) for `RL-H03`, `RL-H05`, `RL-H09`, and `MOD-18` export. | System, `MOD-18` | Must | `TS-HLP-018` |
| `FR-HLP-095` | The system shall compute reopen rates, SLA compliance percentages, and mean/median/P95 first-response and resolution times using exact decimal arithmetic (`NUMERIC(10,2)` / Python `Decimal`). | System | Must | `TS-HLP-007` |
| `FR-HLP-096` | The system shall identify recurring problem clusters (categories/subcategories with elevated ticket volume or `> 15%` reopen rate over rolling `30` days) and surface alerts to `RL-H03` and `RL-H05`. | System, `RL-H03`, `RL-H05` | Should | `TS-HLP-016` |
| `FR-HLP-097` | Every state mutation, assignment, transfer, escalation, sensitive handoff, attachment access, RBAC denial, and configuration change shall write an immutable, hash-chained record in `helpdesk_audit_events`. | System | Must | `TS-HLP-018` |
| `FR-HLP-098` | The system shall provide `RL-H11` (Security Auditor) read-only filtered query and hash-chain verification endpoints over `helpdesk_audit_events`. | `RL-H11` | Must | `TS-HLP-018` |
| `FR-HLP-099` | The system shall enforce configurable retention and anonymization schedules (e.g., anonymizing student identifiers on non-statutory closed tickets after configurable archival retention while retaining aggregate statistics). | System, `RL-H10` | Must | `TS-HLP-018` |
| `FR-HLP-100` | The system shall enforce per-user and per-IP rate limiting on ticket creation, comment posting, KB search, and attachment upload endpoints to prevent spam and denial-of-service abuse. | System, `MOD-19` | Must | `TS-HLP-019` |

## 9. Service Catalogue

The Service Catalogue is fully data-driven and configurable by `RL-H04`. Below are the `14` baseline university service categories (`CAT-HLP-01`–`CAT-HLP-14`). All owning department assignments use configurable institutional ownership tokens (`MOD-08` references) rather than invented real-world MSUB unit names, and all response/resolution windows are explicitly marked as **proposed configuration examples (`E4`)**.

| Service ID | Service Name | Description | Owning Module / Configurable Dept | Eligibility | Required Information | Permitted Attachments | Expected Response Policy *(Proposed Example — Not Official MSU SLA)* | Escalation Owner | Status | Evidence Class |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CAT-HLP-01` | **Admission Support** | Enquiries on application status, eligibility verification, counseling rounds, or document upload issues. | `MOD-02` / `DEPT_ADMISSIONS` | Applicants & newly admitted students | Application ref ID, academic year, issue subcategory | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `3` bus. days | `L2: DEPT_OWNER_ADM` | `ACTIVE` | `E4` |
| `CAT-HLP-02` | **Academic Administration** | Course registration issues, elective mapping, credit transfer enquiries, academic calendar queries. | `MOD-03` / `DEPT_ACADEMIC_UNIT` | Active enrolled students | Enrollment ref, program, semester, course code | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `3` bus. days | `L2: DEPT_OWNER_ACAD` | `ACTIVE` | `E4` |
| `CAT-HLP-03` | **Examination Support** | Exam form errors, admit card discrepancies, timetable clashes, result publication/re-assessment enquiries. | `MOD-04` / `DEPT_EXAM_SECTION` | Active & alumni exam candidates | Exam session, seat/PRN ref, paper code, issue type | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `4` bus. hrs (`P2` in exam window); resolution `2` bus. days | `L2: DEPT_OWNER_EXAM` | `ACTIVE` | `E1`/`E4` |
| `CAT-HLP-04` | **Fee & Payment Assistance** | Fee receipt discrepancies, failed transaction reconciliation enquiries, installment/dues clarification (no card/bank secrets). | `MOD-05` / `DEPT_ACCOUNTS_FEE` | Enrolled students & applicants | Transaction ref ID, payment date, amount, fee head | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `4` bus. hrs; resolution `3` bus. days (handoff to `MOD-05`) | `L2: DEPT_OWNER_FIN` | `ACTIVE` | `E4` |
| `CAT-HLP-05` | **Scholarship Assistance** | Scholarship scheme eligibility queries, portal verification status, disbursement delay enquiries. | `MOD-09` / `DEPT_SCHOLARSHIP` | Eligible enrolled students | Scheme ref, academic year, application ref | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `5` bus. days (handoff to `MOD-09`) | `L2: DEPT_OWNER_WELF` | `ACTIVE` | `E4` |
| `CAT-HLP-06` | **Student Welfare Routing** | Confidential routing for counseling, accessibility accommodation, medical hardship, or statutory grievance/WGRC referrals (`sensitive_handoff_required = true`). | `MOD-09` / `DEPT_STUDENT_WELFARE` | All enrolled students | Minimal category selection + preferred contact window (zero clinical/case details in ticket) | **Disabled** in generic ticket (captured only inside `MOD-09`) | Immediate automated acknowledgement + `2` bus. hrs secure handoff | `L2: WELFARE_NODAL_OFFICER` | `ACTIVE` | `E1`/`E4` |
| `CAT-HLP-07` | **Attendance Assistance** | Attendance discrepancy enquiries, approved medical/co-curricular condonation status queries. | `MOD-06` / `DEPT_ACADEMIC_UNIT` | Active enrolled students | Course code, date range, lecture session ref | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `3` bus. days | `L2: DEPT_OWNER_ACAD` | `ACTIVE` | `E4` |
| `CAT-HLP-08` | **Faculty Communication** | Structured routing of academic advising or course-related student queries to authorized faculty units. | `MOD-07` / `DEPT_ACADEMIC_UNIT` | Active enrolled students | Course code, department ID, query summary | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `16` bus. hrs; resolution `5` bus. days | `L2: DEPT_OWNER_FAC` | `ACTIVE` | `E4` |
| `CAT-HLP-09` | **Department Administration** | Department-level NOCs, laboratory access queries, departmental notices, local administrative requests. | `MOD-08` / `DEPT_SELECTED` | Students enrolled in target dept | Department ID (`MOD-08`), request subtype | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `4` bus. days | `L2: DEPT_OWNER_LOCAL` | `ACTIVE` | `E4` |
| `CAT-HLP-10` | **Hostel & Campus Services** | Hostel allotment enquiries, room maintenance routing, mess/campus facility requests. | `MOD-10` / `DEPT_HOSTEL_CAMPUS` | Hostel residents & campus students | Hostel/building ref, room ref (if resident), issue type | `PNG`, `JPG`, `PDF` (`<= 5 MB`) | First response `4` bus. hrs (safety/utility `P1`/`P2`); resolution `3` bus. days | `L2: DEPT_OWNER_CAMPUS` | `ACTIVE` | `E4` |
| `CAT-HLP-11` | **Library Services** | Library membership activation, OPAC/digital resource access issues, circulation/fine enquiries, repository submission help. | `MOD-11` / `DEPT_LIBRARY` | Active library members & students | Library card/member ref, ISBN/resource ref (optional) | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `3` bus. days | `L2: DEPT_OWNER_LIB` | `ACTIVE` | `E4` |
| `CAT-HLP-12` | **Digital Portal & Technical Support** | MSU DI login issues, MFA/SSO errors, broken portal pages, file upload errors (never passwords/OTPs). | `MOD-19` / `MOD-17` / `DEPT_IT_SUPPORT` | All authenticated users (staff gated via `mod12_staff_enabled`) | Affected module, error code, timestamp, browser/device summary | `PNG`, `JPG`, `TXT` (`<= 2 MB`, sanitized) | First response `2` bus. hrs (`P1` outage) / `8` bus. hrs (`P3`); resolution `1`–`3` bus. days | `L2: DEPT_OWNER_IT` | `ACTIVE` | `E4` |
| `CAT-HLP-13` | **Certificates and Documentation** | Bonafide, migration, transcript, character, or degree verification status enquiries and issuance requests. | `MOD-03` / `MOD-04` / `DEPT_RECORDS` | Active students & verified alumni | Certificate type, enrollment/PRN ref, purpose | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `5` bus. days | `L2: DEPT_OWNER_RECORDS` | `ACTIVE` | `E4` |
| `CAT-HLP-14` | **General University Enquiries** | General campus facilitation questions, cross-cutting enquiries not fitting a single specialized category. | `MOD-12` / `DEPT_CENTRAL_HELPDESK` | All students | Subject, description, preferred language | `PDF`, `PNG`, `JPG` (`<= 5 MB`) | First response `8` bus. hrs; resolution `3` bus. days | `L1: HELPDESK_SUPERVISOR` | `ACTIVE` | `E1`/`E4` |

## 10. Ticket Lifecycle

### 10.1 Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Student saves draft
    [*] --> SUBMITTED: Student submits directly
    DRAFT --> SUBMITTED: Student submits
    DRAFT --> CANCELLED: Student discards
    SUBMITTED --> ACKNOWLEDGED: Desk/Auto acknowledges
    SUBMITTED --> CANCELLED: Student cancels
    ACKNOWLEDGED --> UNDER_TRIAGE: Triage started
    ACKNOWLEDGED --> CANCELLED: Student cancels
    UNDER_TRIAGE --> ASSIGNED: Routed & assigned
    UNDER_TRIAGE --> WAITING_FOR_STUDENT: Info requested
    UNDER_TRIAGE --> RESOLVED: Direct L0 resolution
    UNDER_TRIAGE --> CANCELLED: Student cancels
    ASSIGNED --> IN_PROGRESS: Agent starts work
    ASSIGNED --> WAITING_FOR_DEPARTMENT: Transferred to dept queue
    ASSIGNED --> ESCALATED: Escalation triggered
    IN_PROGRESS --> WAITING_FOR_STUDENT: Clarification requested
    IN_PROGRESS --> WAITING_FOR_DEPARTMENT: Cross-dept dependency
    IN_PROGRESS --> ESCALATED: SLA breach / manual escalation
    IN_PROGRESS --> RESOLVED: Resolution recorded
    WAITING_FOR_STUDENT --> IN_PROGRESS: Student replies (SLA resumes)
    WAITING_FOR_STUDENT --> CANCELLED: Student cancels
    WAITING_FOR_DEPARTMENT --> ASSIGNED: Receiving dept assigns agent
    WAITING_FOR_DEPARTMENT --> ESCALATED: Dept delay / transfer limit
    ESCALATED --> IN_PROGRESS: Authority intervenes & resumes
    ESCALATED --> RESOLVED: Authority resolves
    RESOLVED --> CLOSED: Student confirms or auto-close window
    RESOLVED --> REOPENED: Student reopens within window
    REOPENED --> ASSIGNED: Routed to supervisor/dept
    REOPENED --> ESCALATED: Reopen threshold reached
    CLOSED --> [*]
    CANCELLED --> [*]
```

### 10.2 Valid State Transitions & Governance Rules

| From State | To State | Authorized Roles | Mandatory Reason | SLA Clock Action | Audit Event Code |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `NONE` / `DRAFT` | `SUBMITTED` | `RL-H01` | No | Start First-Response & Resolution SLA | `TICKET_SUBMITTED` |
| `SUBMITTED` | `ACKNOWLEDGED` | System, `RL-H02` | No | Mark First-Response Met (if human/policy) | `TICKET_ACKNOWLEDGED` |
| `ACKNOWLEDGED` | `UNDER_TRIAGE` | `RL-H02`, `RL-H03` | No | Running | `TICKET_TRIAGE_STARTED` |
| `UNDER_TRIAGE` / `REOPENED` / `WAITING_FOR_DEPARTMENT` | `ASSIGNED` | `RL-H02`, `RL-H03`, `RL-H05` | No (Yes on transfer) | Running | `TICKET_ASSIGNED` |
| `ASSIGNED` / `WAITING_FOR_STUDENT` / `ESCALATED` | `IN_PROGRESS` | `RL-H02`, `RL-H06`, `RL-H05`, `RL-H09` | No | Running (Resumes if from `WAITING_FOR_STUDENT`) | `TICKET_WORK_STARTED` |
| `UNDER_TRIAGE` / `IN_PROGRESS` | `WAITING_FOR_STUDENT` | `RL-H02`, `RL-H06`, `RL-H05` | **Yes** | **Pause** Resolution SLA Clock | `TICKET_INFO_REQUESTED` |
| `ASSIGNED` / `IN_PROGRESS` | `WAITING_FOR_DEPARTMENT` | `RL-H03`, `RL-H05`, `RL-H06` | **Yes** | **Running** (Never paused) | `TICKET_DEPT_WAITING` |
| `ASSIGNED` / `IN_PROGRESS` / `WAITING_FOR_DEPARTMENT` / `REOPENED` | `ESCALATED` | System, `RL-H01` (SLA-eligible), `RL-H02`, `RL-H03`, `RL-H05` | **Yes** | Running + Escalation Ack Timer | `TICKET_ESCALATED` |
| `UNDER_TRIAGE` / `IN_PROGRESS` / `ESCALATED` | `RESOLVED` | `RL-H02`, `RL-H05`, `RL-H06`, `RL-H09` | **Yes** (`resolution_code` + summary) | Stop Resolution SLA Clock | `TICKET_RESOLVED` |
| `RESOLVED` | `CLOSED` | `RL-H01`, System (auto-close after `7d`) | No | Finalized | `TICKET_CLOSED` |
| `RESOLVED` | `REOPENED` | `RL-H01` (within `7d` & `reopen_count < 2`) | **Yes** | Start Reopen SLA / Resume | `TICKET_REOPENED` |
| `DRAFT` / `SUBMITTED` / `ACKNOWLEDGED` / `UNDER_TRIAGE` / `WAITING_FOR_STUDENT` | `CANCELLED` | `RL-H01`, `RL-H03` (duplicate/invalid) | **Yes** | Terminate SLA Clock | `TICKET_CANCELLED` |

### 10.3 Reopening, Cancellation & Invalid Transition Handling

1. **Reopening Conditions:** Permitted only when `current_status == 'RESOLVED'`, `now_utc <= resolved_at + reopen_window_days` (proposed default: `7` days), `reopen_count < max_reopen_count` (proposed default: `2`), and `reopen_reason` is at least `10` characters. Exceeding the reopen limit directs the student to open a new linked ticket or triggers supervisor review.
2. **Cancellation Conditions:** Students may cancel before active departmental resolution (`DRAFT`, `SUBMITTED`, `ACKNOWLEDGED`, `UNDER_TRIAGE`, `WAITING_FOR_STUDENT`). Once `IN_PROGRESS`, `ESCALATED`, `RESOLVED`, or `CLOSED`, self-cancellation is blocked (`409 Conflict`) to preserve operational accountability.
3. **Invalid Transitions:** Any transition absent from Section 10.2 returns HTTP `409 Conflict` with `{ "error_code": "ERR_HLP_INVALID_TRANSITION", "current_status": "...", "requested_status": "...", "allowed_transitions": [...] }` and writes a warning audit record if repeated abnormally.

## 11. Classification and Routing

### 11.1 Explainable Multi-Dimensional Classification Framework

Every ticket is classified across 8 explicit attributes before departmental dispatch:

1. **Service Category & Subcategory:** Bound to `ServiceCatalogueItem` (`CAT-HLP-01`–`CAT-HLP-14`).
2. **Owning Department (`MOD-08`):** Resolved from `ServiceOwnership` + student's faculty/department scope.
3. **Request Type:** `ENQUIRY` (information-seeking), `SERVICE_REQUEST` (standard fulfillment), `INCIDENT` (service failure/disruption), or `GRIEVANCE_ROUTING` (formal dissatisfaction requiring structured redressal tracking).
4. **Priority (`P1`–`P4`):** Computed via deterministic Urgency × Impact matrix.
5. **Complexity:** `LOW` (Tier-0 FAQ/standard), `MEDIUM` (single-department action), `HIGH` (multi-department or policy exception).
6. **Required Expertise:** Functional skill tags (e.g., `EXAM_RULES`, `FEE_RECON`, `PORTAL_AUTH`, `LIB_OPAC`).
7. **Student-Facing Visibility:** `STANDARD` (normal tracking) or `SENSITIVE_MINIMIZED` (handoff-only summary).
8. **Escalation Eligibility:** Boolean + bound `escalation_policy_id`.

### 11.2 Human-in-the-Loop AI Assistance Governance (`SUB-AI-01`)

| AI Capability | Multilingual Scope | Operating Mode | Confidence Threshold *(Proposed)* | Mandatory Safeguard |
| :--- | :--- | :--- | :--- | :--- |
| Category & Department Suggestion | English, Gujarati, Hindi | Advisory recommendation (`ticket_classification_proposals`) | `>= 0.92` for optional non-sensitive auto-routing; `< 0.92` mandatory human triage | Never auto-routes `CAT-HLP-06` (Welfare), financial disputes, or security tickets. |
| Duplicate Ticket Detection | English, Gujarati, Hindi | Advisory flag to student/agent | Cosine/lexical similarity `>= 0.85` within `72` hrs | Agent or student must explicitly confirm link; never silently drops a submission. |
| Knowledge Base Deflection | English, Gujarati, Hindi | Top-3 `PUBLISHED` `PUBLIC_STUDENT` articles | Relevance `>= 0.75` | Student can always bypass suggestions and submit the ticket. |
| Thread Summarization | English, Gujarati, Hindi | Internal reviewer aid (`RL-H05`, `RL-H09`) | Triggered on `>= 5` messages | Clearly badged AI-generated; never sent directly to students without human approval. |

### 11.3 Departmental Routing & Queue Architecture

```mermaid
flowchart TD
    A["Student Submits Ticket (RL-H01)"] --> B{"Sensitive Handoff Required?"}
    B -- Yes --> C["Minimal Capture + Secure Handoff Token (MOD-09 / MOD-05 / MOD-19)"]
    C --> D["Track Handoff Status Only in MOD-12"]
    B -- No --> E["Deterministic Rule Classifier + Optional MOD-20 Advisory"]
    E --> F{"Duplicate Detected?"}
    F -- Yes --> G["Flag Duplicate Candidate for Review / Link"]
    F -- No --> H["Resolve ServiceOwnership & MOD-08 Department"]
    G --> H
    H --> I{"Tier-0 Resolvable?"}
    I -- Yes --> J["Central Help Desk Queue (RL-H02)"]
    I -- No --> K["Owning Department Service Queue (RL-H05 / RL-H06)"]
    J --> L{"Transfer Needed?"}
    L -- Yes --> K
    L -- No --> M["Resolve & Notify via MOD-13"]
    K --> N{"Transfer Count > 2 or SLA Breach?"}
    N -- Yes --> O["Escalate to RL-H03 / RL-H05 / RL-H09"]
    N -- No --> M
    O --> M
```

## 12. Priority and SLA Management

> **Governance Notice:** All numeric targets below are **proposed configuration examples (`E4`)** for prototype design and validation. They do **not** represent official service commitments of The Maharaja Sayajirao University of Baroda.

### 12.1 Priority Assessment Matrix & Proposed SLA Targets

| Priority | Severity Definition | Examples (Synthetic) | Proposed First-Response Target | Proposed Resolution Target | Warning Threshold | Auto-Escalation Trigger |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`P1` — Critical** | Time-critical service disruption blocking mandatory university deadlines or campus safety/access. | Exam form portal outage on deadline day; critical hostel water/power safety fault; active account lockout during live exam. | `2` business hours | `8` business hours (`1` bus. day) | `75%` elapsed | Immediate `L1` alert at `75%`; `L2`/`L3` escalation on breach |
| **`P2` — High** | Significant disruption affecting an individual student's imminent academic, fee, or examination deadline (`<= 48` hrs). | Admit card mismatch before exam; failed fee payment receipt blocking registration; urgent scholarship verification deadline. | `4` business hours | `16` business hours (`2` bus. days) | `75%` elapsed | `L1` alert at `75%`; `L2` escalation on breach |
| **`P3` — Normal** | Standard administrative, academic, library, hostel, or department service requests. | Course elective query; bonafide certificate enquiry; library OPAC access help; routine hostel maintenance. | `8` business hours (`1` bus. day) | `24`–`40` business hours (`3`–`5` bus. days) | `80%` elapsed | `L1` alert at `80%`; `L2` escalation on breach |
| **`P4` — Low** | General informational enquiries, non-urgent suggestions, or routine FAQ clarifications. | General campus facility timings; non-urgent profile update guidance. | `16` business hours (`2` bus. days) | `56` business hours (`7` bus. days) | `85%` elapsed | `L1` review on breach |

### 12.2 Business Calendar, Holidays & Pause Conditions

1. **Configurable Business Calendar:** Defaults modeled on publicly listed MSUB Head Office working hours (`Monday–Saturday, 10:30–18:10 IST`, closed `2nd` & `4th` Saturdays and Sundays [`SRC-HLP-001`]), stored as editable rows in `business_calendars` and `support_holiday_calendars` (supporting separate 24×7 calendars for `P1` portal/hostel emergencies if configured).
2. **Pause Rules:** Resolution SLA pauses **only** during `WAITING_FOR_STUDENT`. Total `paused_duration_seconds` is accumulated cleanly in `sla_instances`.
3. **Confidentiality Rule:** Internal SLA breach counts, departmental delay flags, and agent-level SLA scores are restricted to `RL-H03`, `RL-H05`, `RL-H09`, `RL-H11`, and aggregate `RL-H12` views — never exposed to `RL-H01`.

## 13. Escalation Framework

| Escalation Level | Configurable Role Binding | Trigger Conditions | Required Acknowledgement Window *(Proposed)* | Authority & Responsibility |
| :--- | :--- | :--- | :--- | :--- |
| **`Level 0`** | Central Help Desk (`RL-H02`) | Initial intake and Tier-0 triage. | Per priority first-response SLA | Acknowledge, classify, deflect via KB, or route to owning department. |
| **`Level 1`** | Help Desk Supervisor (`RL-H03`) | Unassigned queue threshold exceeded; `75%`–`80%` SLA warning; `> 2` inter-departmental transfers; first reopen. | `2` bus. hrs (`P1`/`P2`); `4` bus. hrs (`P3`/`P4`) | Reassign workloads, arbitrate department ownership disputes, monitor queue health. |
| **`Level 2`** | Department Service Owner (`RL-H05`) | First-response or resolution SLA breach; `L1` unacknowledged; repeated reopen (`>= 2`); student eligible escalation. | `4` bus. hrs (`P1`/`P2`); `8` bus. hrs (`P3`/`P4`) | Enforce departmental resolution, allocate specialist `RL-H06` staff, coordinate cross-module fixes. |
| **`Level 3`** | Authorized Institutional Escalation Authority (`RL-H09`) | `P1` breach; `L2` unacknowledged or unresolved past `2x` SLA; cross-faculty deadlock; statutory grievance escalation hook. | `4` bus. hrs (`P1`); `16` bus. hrs (`P2`–`P4`) | Issue binding cross-departmental directive, authorize formal grievance committee referral, audit systemic failure. |

## 14. Knowledge Base

The Knowledge Base (`KB`) reduces repetitive support volume by delivering verified, multilingual (`en`, `gu`, `hi`) self-service guidance.

1. **Article Lifecycle:** `DRAFT` → `IN_REVIEW` → `APPROVED` → `PUBLISHED` → `EXPIRED` / `ARCHIVED` (with `REJECTED` returning to `DRAFT` with reviewer notes).
2. **Governance & SoD:** `RL-H07` authors and revises drafts; `RL-H08` reviews and approves. The system enforces `approved_by != created_by` (`SoD-HLP-02`).
3. **Visibility Scoping:** `PUBLIC_STUDENT` (searchable by students and `SUB-AI-01` RAG) vs. `INTERNAL_AGENT` (agent troubleshooting SOPs strictly isolated from student endpoints).
4. **Versioning & Expiry:** Updating a published article creates `version_number + 1` in `DRAFT` while keeping the current `PUBLISHED` version live until the new version is approved. Articles past `expires_at` auto-transition to `EXPIRED` to prevent stale fee/exam instructions.
5. **Effectiveness Analytics:** Tracks views, helpfulness ratio (`helpful_count / total_feedback`), deflection indicator (student viewed article and aborted draft ticket), and agent-linked resolution citations.

## 15. Communication Management

1. **Strict Structural Separation:** Student-visible replies live in `ticket_comments`; internal staff coordination notes live in `internal_staff_notes`. No boolean `is_internal` flag on a shared table is permitted, eliminating an entire class of accidental data-leak bugs.
2. **Immutable Chronology:** Both tables are append-only with UTC timestamps, `sender_subject_id`, and `sender_role_code`.
3. **Notification Delegation (`MOD-13`):** MOD-12 emits minimal event envelopes (`event_id`, `ticket_ref`, `recipient_subject_id`, `event_type`, `preferred_language`) to `MOD-13` via a transactional outbox. `MOD-13` owns channel preferences (email/SMS/in-app/push), retry delivery, and localized templates. MOD-12 stores only `notification_dispatch_ref` and delivery status callbacks.
4. **Attachment Hygiene:** Attachments uploaded to comments follow the exact same allowlist, magic-byte validation, SHA-256 hashing, malware scanning, and short-lived signed-URL rules as initial ticket attachments.

## 16. Feedback and Service Quality

1. **Post-Resolution Ticket Feedback (`ticket_feedback`):** Triggered once a ticket reaches `RESOLVED` or `CLOSED`; captures overall satisfaction (`1`–`5`), resolution quality (`1`–`5`), response timeliness (`1`–`5`), and optional sanitized comment (`<= 1,000` chars). One submission per ticket (`UNIQUE(ticket_id)`).
2. **Service Catalogue Feedback (`service_feedback`):** Allows students to rate clarity and usability of specific service processes independently.
3. **Privacy-Preserving Reporting:** `student_id` is stored solely to enforce one-feedback-per-ticket and anti-spam controls; all departmental and institutional reports strip `student_id` and suppress cohorts with `n < 10` (`k`-anonymity) so negative ratings cannot be traced back to an individual student in a small department.
4. **Continuous Quality Loops:** High reopen rates (`> 15%`), low CSAT (`< 3.5 / 5.0`), or recurring subcategory spikes automatically generate monthly service-improvement review items for `RL-H03` and `RL-H05`.

## 17. Data Ownership and Integration Boundaries

### 17.1 Ecosystem Integration Matrix

| Module | Authoritative Ownership | MOD-12 Relationship | Integration Pattern & Boundary Contract |
| :--- | :--- | :--- | :--- |
| **`MOD-01`** | Student & Staff Digital Identity, SSO, RBAC Claims | Identity reference & JWT authentication | Inbound verified JWT claims (`subject_id`, `roles`, `dept_ids`); read-only identity lookup. Zero credential storage in `MOD-12`. |
| **`MOD-02`** | Admission Applications, Merit, Seat Allocation | Admission-support routing (`CAT-HLP-01`) | `MOD-12` stores `external_ref_id` (application ID) & ticket workflow; never edits admission records. |
| **`MOD-03`** | Courses, Programs, Enrollments, Academic Calendar | Academic-support routing (`CAT-HLP-02`, `CAT-HLP-13`) | Read-only enrollment/program validation; routes academic tickets to `MOD-03`/`MOD-08` owners. |
| **`MOD-04`** | Examinations, Admit Cards, Marks, Results | Examination-support routing (`CAT-HLP-03`) | Routes exam queries with `exam_session_ref`; never reads or modifies marks/evaluation sheets. |
| **`MOD-05`** | Fee Structures, Ledgers, Receipts, Refunds | Financial enquiry routing & handoff (`CAT-HLP-04`) | References `transaction_ref_id`; hands off refund/dispute execution to `MOD-05`. Zero ledger writes or card/bank details in `MOD-12`. |
| **`MOD-06`** | Lecture Attendance & Condonation Records | Attendance-support routing (`CAT-HLP-07`) | Routes attendance discrepancy enquiries; never alters attendance tables. |
| **`MOD-07`** | Faculty & Professor Portal | Authorized faculty communication (`CAT-HLP-08`) & conditional staff IT routing | Read-only faculty routing reference; faculty IT support accepted **only** if `mod12_staff_enabled = true` (`ORQ-FAC-007`). |
| **`MOD-08`** | University Faculties, Departments & Org Hierarchy | Department ownership reference (`CAT-HLP-09`) | Consumes active `department_id` and `DepartmentServiceOwner` bindings from `MOD-08`. |
| **`MOD-09`** | Scholarships & Sensitive Student Welfare | Secure welfare-service handoff (`CAT-HLP-05`, `CAT-HLP-06`) | Generates `SecureHandoffReference` for medical/counseling/WGRC cases; zero clinical or welfare dossier storage in `MOD-12`. |
| **`MOD-10`** | Hostel Allocations & Campus Facilities | Hostel & campus request routing (`CAT-HLP-10`) | Routes hostel/maintenance requests with `hostel_ref`; `MOD-10` executes work orders/allocations. |
| **`MOD-11`** | Library Catalogue, Circulation & Institutional Repository | Library-support routing (`CAT-HLP-11`) | Routes membership/OPAC/fine enquiries with `library_member_ref`; never modifies circulation/fine ledgers. |
| **`MOD-12`** | **Student Help Desk** | **Primary Owner** | Owns tickets, service catalogue, queues, assignments, SLAs, escalations, KB, comments, internal notes, feedback, and handoff references. |
| **`MOD-13`** | Notifications, Templates & Delivery Channels | Asynchronous notification dispatch | Outbox event emission (`ticket_ref` + `event_type` only); `MOD-13` owns SMS/email/push delivery. |
| **`MOD-15`** | Research & Innovation | Research-related enquiry routing | Routes student research/project portal enquiries via configurable catalogue items. |
| **`MOD-17`** | Central Administrative Management | Administrative governance & fallback staff IT adapter | Consumes institutional holiday policies and escalation authority governance. |
| **`MOD-18`** | University Analytics | Approved aggregate analytics export | Publishes anonymized `service_metric_snapshots` (`k >= 10`) to `MOD-18`. |
| **`MOD-19`** | Cybersecurity & Digital Trust | Malware scanning, rate limiting & security incident handoff | Scans uploaded attachments before activation; receives `SecureHandoffReference` for suspected security incidents. |
| **`SUB-AI-01`** | AI University Assistant | Advisory classification, FAQ search & summarization | Optional read-only advisory calls; zero autonomous state mutations or high-impact decisions. |

### 17.2 Sensitive Request Handling & Zero-Copy Handoff Rules

Generic helpdesk tickets (`helpdesk_tickets`, `ticket_comments`, `internal_staff_notes`) are **strictly prohibited** from storing:
1. Medical diagnoses, clinical notes, or confidential counseling/welfare case details (`MOD-09` owns).
2. Full bank account numbers, payment card PAN/CVV, or UPI PINs (`MOD-05` owns).
3. User passwords, OTPs, MFA recovery codes, or session tokens (`MOD-01` owns).
4. Detailed cybersecurity vulnerability proofs, exploit payloads, or forensic logs (`MOD-19` owns).
5. Unnecessary government identity copies (Aadhaar/passport scans) or confidential disciplinary investigation files.

When a student selects a sensitive category (`sensitive_handoff_required = true`) or an agent identifies sensitive content in a misclassified ticket, MOD-12 invokes `WF-HLP-21` / `WF-HLP-22` / `WF-HLP-23`: creating an opaque `SecureHandoffReference`, transmitting only the minimum routing envelope over authenticated service-to-service TLS to the authoritative module, redacting/purging any inadvertently entered sensitive text from MOD-12, and retaining only the handoff status reference.

## 18. RBAC and Permission Matrix

### 18.1 Role-Permission Matrix

Legend: `C` = Create, `R` = Read, `U` = Update, `D` = Delete/Retire, `Own` = Own records only, `Dept` = Assigned department scope only, `Esc` = Escalated tickets only, `Agg` = Anonymized aggregate only, `—` = Denied.

| Resource / Capability | `RL-H01` Student | `RL-H02` HD Agent | `RL-H03` HD Supv | `RL-H04` Cat Admin | `RL-H05` Dept Owner | `RL-H06` Dept Agent | `RL-H07` KB Editor | `RL-H08` KB Approver | `RL-H09` Esc Auth | `RL-H10` Sys Admin | `RL-H11` Sec Auditor | `RL-H12` Analytics |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Tickets (Body & Status)** | `CRU (Own)` | `RU (Queue)` | `RU (Scope)` | `—` | `RU (Dept)` | `RU (Dept)` | `—` | `—` | `RU (Esc)` | `—` *(Break-Glass)* | `R (Meta)` | `—` |
| **Student-Visible Comments** | `CR (Own)` | `CR (Queue)` | `CR (Scope)` | `—` | `CR (Dept)` | `CR (Dept)` | `—` | `—` | `CR (Esc)` | `—` | `—` | `—` |
| **Internal Staff Notes** | `—` | `CR (Queue)` | `CR (Scope)` | `—` | `CR (Dept)` | `CR (Dept)` | `—` | `—` | `CR (Esc)` | `—` | `R (Audit)` | `—` |
| **Attachments (Clean)** | `CR (Own)` | `R (Queue)` | `R (Scope)` | `—` | `R (Dept)` | `R (Dept)` | `—` | `—` | `R (Esc)` | `—` | `R (Meta)` | `—` |
| **Assignment & Reassignment** | `—` | `U (Self)` | `CU (Scope)` | `—` | `CU (Dept)` | `U (Accept)` | `—` | `—` | `CU (Esc)` | `—` | `—` | `—` |
| **Department Transfer** | `—` | `C (Triage)` | `C (Scope)` | `—` | `C (Dept)` | `—` | `—` | `—` | `C (Esc)` | `—` | `—` | `—` |
| **Priority & Escalation** | `C (Eligible)` | `C (Manual)` | `CU (Scope)` | `—` | `CU (Dept)` | `C (Flag)` | `—` | `—` | `CU (Esc)` | `—` | `—` | `—` |
| **Service Catalogue & SLA** | `R (Active)` | `R` | `R` | `CRUD` | `R` | `R` | `R` | `R` | `R` | `R` | `R` | `R` |
| **Knowledge Base (Public)** | `R (Pub)` | `R (Pub)` | `R (Pub)` | `R` | `R (Pub)` | `R (Pub)` | `CRU (Draft)` | `RU (Approve)` | `R (Pub)` | `—` | `R` | `R (Agg)` |
| **Knowledge Base (Internal)** | `—` | `R (Pub)` | `R (Pub)` | `R` | `R (Pub)` | `R (Pub)` | `CRU (Draft)` | `RU (Approve)` | `R (Pub)` | `—` | `R` | `—` |
| **Secure Handoff Trigger** | `C (Auto)` | `C (Queue)` | `CR (Scope)` | `—` | `CR (Dept)` | `—` | `—` | `—` | `CR (Esc)` | `—` | `R (Meta)` | `—` |
| **Ticket Feedback** | `CR (Own)` | `—` | `R (Agg)` | `—` | `R (Agg)` | `—` | `—` | `—` | `R (Agg)` | `—` | `—` | `R (Agg)` |
| **Audit Events (`helpdesk_audit_events`)** | `—` | `—` | `R (Queue)` | `—` | `—` | `—` | `—` | `—` | `R (Esc)` | `—` | `R (All)` | `—` |
| **System Config & Flags** | `—` | `—` | `—` | `R` | `—` | `—` | `—` | `—` | `—` | `RU` | `R` | `—` |

### 18.2 Mandatory Segregation of Duties (`SoD`) Rules

| SoD ID | Rule Statement | Technical Enforcement |
| :--- | :--- | :--- |
| `SoD-HLP-01` | A user holding `RL-H04` (Service Catalogue Administrator) or `RL-H10` (System Administrator) shall not simultaneously adjudicate student tickets in the same active session without explicit separated operational role assignment. | RBAC policy check on token scopes + audit alert. |
| `SoD-HLP-02` | The author (`created_by`) of a Knowledge Base article version (`RL-H07`) shall never approve or publish that same version (`RL-H08`). | DB constraint `CHECK (approved_by IS NULL OR approved_by <> created_by)` + API guard. |
| `SoD-HLP-03` | `RL-H11` (Security Auditor) has strictly read-only permissions across all audit tables and zero write/mutation privileges on tickets, catalogue, or config. | Separate read-only DB role / API authorization policy. |
| `SoD-HLP-04` | `RL-H10` (System Administrator) has zero routine read access to student ticket descriptions, attachments, or internal notes; emergency access requires time-bound break-glass approval logged in `MOD-19` and `helpdesk_audit_events`. | Endpoint RBAC denial + encrypted field separation. |

## 19. Data Architecture

MOD-12 defines **`32` conceptual entities** within the PostgreSQL `helpdesk` schema (with SQLite local test parity). No authoritative records from `MOD-01`–`MOD-11` are duplicated; external entities are referenced strictly via immutable UUID/code references.

### 19.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    TICKET_CATEGORIES ||--o{ TICKET_SUBCATEGORIES : contains
    TICKET_SUBCATEGORIES ||--o{ SERVICE_CATALOGUE_ITEMS : defines
    SLA_POLICIES ||--o{ SERVICE_CATALOGUE_ITEMS : governs
    BUSINESS_CALENDARS ||--o{ SLA_POLICIES : schedules
    BUSINESS_CALENDARS ||--o{ SUPPORT_HOLIDAY_CALENDARS : excludes
    SERVICE_CATALOGUE_ITEMS ||--o{ SERVICE_OWNERSHIPS : maps_to
    DEPARTMENT_SERVICE_QUEUES ||--o{ SERVICE_OWNERSHIPS : owns
    DEPARTMENT_SERVICE_QUEUES ||--o{ SUPPORT_AGENTS : staffs
    SERVICE_CATALOGUE_ITEMS ||--o{ HELPDESK_TICKETS : instantiates
    HELPDESK_TICKETS ||--o{ TICKET_ASSIGNMENTS : assigned_via
    SUPPORT_AGENTS ||--o{ TICKET_ASSIGNMENTS : handles
    HELPDESK_TICKETS ||--o{ TICKET_STATUS_HISTORY : tracks
    HELPDESK_TICKETS ||--o{ TICKET_PRIORITY_HISTORY : logs
    HELPDESK_TICKETS ||--o{ TICKET_COMMENTS : has_public
    HELPDESK_TICKETS ||--o{ INTERNAL_STAFF_NOTES : has_internal
    HELPDESK_TICKETS ||--o{ TICKET_ATTACHMENT_REFERENCES : attaches
    HELPDESK_TICKETS ||--o{ TICKET_ESCALATIONS : escalates
    HELPDESK_TICKETS ||--|| SLA_INSTANCES : measured_by
    HELPDESK_TICKETS ||--o| TICKET_FEEDBACK : rated_by
    HELPDESK_TICKETS ||--o{ SECURE_HANDOFF_REFERENCES : hands_off
    KNOWLEDGE_BASE_CATEGORIES ||--o{ KNOWLEDGE_BASE_ARTICLES : groups
    KNOWLEDGE_BASE_ARTICLES ||--o{ KNOWLEDGE_BASE_VERSIONS : versions
    KNOWLEDGE_BASE_ARTICLES ||--o{ ARTICLE_FEEDBACK : receives
```

### 19.2 Conceptual Entity Catalogue (`32` Entities)

| # | Entity Name (Table) | Purpose | Primary Key | Key Attributes & Constraints | Relationships | Owner / Sensitivity / Retention |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `HelpdeskTicket` (`helpdesk_tickets`) | Core student support ticket record. | `ticket_id` (UUIDv7) | `ticket_ref` (UNIQUE `HLP-YYYY-NNNNNN`), `student_subject_id`, `service_item_id`, `service_item_version`, `department_id`, `request_type`, `current_status`, `current_priority`, `subject`, `description`, `preferred_lang`, `reopen_count`, `external_ref_id`, `version` (INT optimistic lock), `created_at`, `submitted_at`, `resolved_at`, `closed_at`. | FK `service_item_id`, `current_queue_id`, `current_assignee_id`. | `MOD-12` / Internal PII / `5` yrs active + anonymize |
| 2 | `TicketCategory` (`ticket_categories`) | Top-level service catalogue taxonomy (`CAT-HLP-01`–`14`). | `category_id` (UUID) | `category_code` (UNIQUE), `name_en`, `name_gu`, `name_hi`, `display_order`, `is_active`. | 1:N `ticket_subcategories`. | `MOD-12` / Public / Indefinite |
| 3 | `TicketSubcategory` (`ticket_subcategories`) | Second-level granular classification. | `subcategory_id` (UUID) | `category_id`, `subcategory_code` (UNIQUE), `name_en`, `name_gu`, `name_hi`, `is_active`. | FK `category_id`; 1:N `service_catalogue_items`. | `MOD-12` / Public / Indefinite |
| 4 | `ServiceCatalogueItem` (`service_catalogue_items`) | Versioned university service definition. | `service_item_id` (UUID) | `service_code`, `version_number` (UNIQUE pair), `subcategory_id`, `owning_module_code`, `eligibility_rule_json`, `required_fields_schema_json`, `allowed_mime_types`, `max_file_size_bytes`, `default_sla_policy_id`, `escalation_policy_id`, `sensitive_handoff_required` (BOOL), `availability_status`, `evidence_class`. | FK `subcategory_id`, `default_sla_policy_id`, `escalation_policy_id`. | `MOD-12` / Public Config / Versioned indefinite |
| 5 | `ServiceOwnership` (`service_ownerships`) | Maps service item + optional faculty/dept scope to queue. | `ownership_id` (UUID) | `service_item_id`, `faculty_id` (nullable), `department_id` (`MOD-08`), `primary_queue_id`, `backup_queue_id`, `effective_from`, `effective_to`. | FK `service_item_id`, `primary_queue_id`. | `MOD-12` / Internal Config / Indefinite |
| 6 | `DepartmentServiceQueue` (`department_service_queues`) | Operational work queue for central desk or department. | `queue_id` (UUID) | `queue_code` (UNIQUE), `department_id` (`MOD-08`), `queue_type` (`CENTRAL`, `DEPARTMENT`, `ESCALATION`), `owner_subject_id`, `max_unassigned_wait_mins`, `is_active`. | 1:N `support_agents`, `helpdesk_tickets`. | `MOD-12` / Internal / Indefinite |
| 7 | `SupportAgent` (`support_agents`) | Authorized help desk or departmental support staff profile. | `agent_id` (UUID) | `subject_id` (UNIQUE `MOD-01`), `primary_queue_id`, `role_code`, `skills_json`, `max_concurrent_tickets`, `availability_status` (`ACTIVE`, `AWAY`, `INACTIVE`). | FK `primary_queue_id`. | `MOD-12` / Internal Staff / While active + `3` yrs |
| 8 | `TicketAssignment` (`ticket_assignments`) | Immutable history of queue and individual agent assignments. | `assignment_id` (UUIDv7) | `ticket_id`, `queue_id`, `agent_id`, `assigned_by_subject_id`, `assignment_type` (`INITIAL`, `REASSIGN`, `TRANSFER`, `ESCALATION`), `acceptance_status`, `reason`, `assigned_at`, `unassigned_at`. | FK `ticket_id`, `queue_id`, `agent_id`. | `MOD-12` / Internal / `5` yrs |
| 9 | `TicketStatusHistory` (`ticket_status_history`) | Immutable append-only lifecycle transition log. | `status_history_id` (UUIDv7) | `ticket_id`, `from_status`, `to_status`, `changed_by_subject_id`, `changed_by_role`, `transition_reason`, `changed_at`. | FK `ticket_id`. | `MOD-12` / Internal Audit / `7` yrs |
| 10 | `TicketPriorityHistory` (`ticket_priority_history`) | Audit history of priority assessments and overrides. | `priority_history_id` (UUIDv7) | `ticket_id`, `old_priority`, `new_priority`, `changed_by_subject_id`, `reason`, `changed_at`. | FK `ticket_id`. | `MOD-12` / Internal Audit / `7` yrs |
| 11 | `TicketComment` (`ticket_comments`) | Student-visible conversation thread entries. | `comment_id` (UUIDv7) | `ticket_id`, `sender_subject_id`, `sender_role_code`, `body_text`, `linked_kb_article_ids`, `notification_dispatch_ref`, `created_at`. | FK `ticket_id`. | `MOD-12` / Internal PII / `5` yrs + anonymize |
| 12 | `InternalStaffNote` (`internal_staff_notes`) | Physically separated internal-only staff collaboration notes. | `note_id` (UUIDv7) | `ticket_id`, `author_subject_id`, `author_role_code`, `note_text`, `created_at`. | FK `ticket_id`. | `MOD-12` / Restricted Internal / `5` yrs |
| 13 | `TicketAttachmentReference` (`ticket_attachment_references`) | Validated metadata reference to external object storage (no BLOBs in DB). | `attachment_id` (UUIDv7) | `ticket_id`, `comment_id` (nullable), `uploaded_by_subject_id`, `storage_object_key`, `original_filename_sanitized`, `detected_mime_type`, `byte_size`, `sha256_digest`, `malware_scan_status` (`PENDING`, `CLEAN`, `INFECTED`, `FAILED`), `scanned_at`, `visibility_scope`. | FK `ticket_id`, `comment_id`. | `MOD-12` / Restricted / `3` yrs or immediate purge on handoff/infection |
| 14 | `TicketEscalation` (`ticket_escalations`) | Escalation lifecycle records across `L0`–`L3`. | `escalation_id` (UUIDv7) | `ticket_id`, `from_level`, `to_level`, `trigger_type`, `triggered_by_subject_id`, `target_authority_role`, `reason`, `escalated_at`, `acknowledged_by_subject_id`, `acknowledged_at`, `intervention_notes`. | FK `ticket_id`. | `MOD-12` / Restricted Internal / `7` yrs |
| 15 | `EscalationPolicy` (`escalation_policies`) | Configurable escalation rules and authority bindings per service. | `escalation_policy_id` (UUID) | `policy_code` (UNIQUE), `l1_role_code`, `l2_role_code`, `l3_role_code`, `ack_window_mins_json`, `max_transfers_before_escalate`, `max_reopens_before_escalate`, `is_active`. | 1:N `service_catalogue_items`. | `MOD-12` / Internal Config / Indefinite |
| 16 | `SLAPolicy` (`sla_policies`) | Reusable response & resolution target templates. | `sla_policy_id` (UUID) | `policy_code` (UNIQUE), `calendar_id`, `p1_resp_mins`, `p1_res_mins`, `p2_resp_mins`, `p2_res_mins`, `p3_resp_mins`, `p3_res_mins`, `p4_resp_mins`, `p4_res_mins`, `warning_pct`, `is_proposed_default`, `is_active`. | FK `calendar_id`; 1:N `service_catalogue_items`. | `MOD-12` / Internal Config / Indefinite |
| 17 | `SLAInstance` (`sla_instances`) | Live SLA clock tracking for a single ticket. | `sla_instance_id` (UUIDv7) | `ticket_id` (UNIQUE), `sla_policy_id`, `first_response_due_at`, `first_response_met_at`, `resolution_due_at`, `resolution_met_at`, `is_paused` (BOOL), `last_paused_at`, `paused_duration_secs`, `response_breached` (BOOL), `resolution_breached` (BOOL). | FK `ticket_id`, `sla_policy_id`. | `MOD-12` / Internal Ops / `5` yrs |
| 18 | `BusinessCalendar` (`business_calendars`) | Institutional working days and hours definition. | `calendar_id` (UUID) | `calendar_code` (UNIQUE), `timezone` (`Asia/Kolkata`), `working_days_json`, `work_start_time`, `work_end_time`, `exclude_2nd_4th_saturdays` (BOOL), `is_24x7` (BOOL). | 1:N `sla_policies`, `support_holiday_calendars`. | `MOD-12` / Public Config / Indefinite |
| 19 | `SupportHolidayCalendar` (`support_holiday_calendars`) | Declared institutional holiday dates excluded from SLA clocks. | `holiday_id` (UUID) | `calendar_id`, `holiday_date`, `holiday_name`, `academic_year`, UNIQUE(`calendar_id`, `holiday_date`). | FK `calendar_id`. | `MOD-12` / Public Config / `5` yrs |
| 20 | `KnowledgeBaseCategory` (`knowledge_base_categories`) | Hierarchical FAQ/KB topic taxonomy. | `kb_category_id` (UUID) | `slug` (UNIQUE), `parent_category_id`, `name_en`, `name_gu`, `name_hi`, `visibility` (`PUBLIC_STUDENT`, `INTERNAL_AGENT`), `is_active`. | 1:N `knowledge_base_articles`. | `MOD-12` / Public or Internal / Indefinite |
| 21 | `KnowledgeBaseArticle` (`knowledge_base_articles`) | Logical KB article container linking versions and services. | `article_id` (UUID) | `article_code` (UNIQUE), `kb_category_id`, `linked_service_item_ids`, `visibility`, `current_published_version_id`, `view_count`, `helpful_count`, `not_helpful_count`. | FK `kb_category_id`; 1:N `knowledge_base_versions`. | `MOD-12` / Public or Internal / Indefinite |
| 22 | `KnowledgeBaseVersion` (`knowledge_base_versions`) | Immutable versioned multilingual KB content & approval state. | `version_id` (UUIDv7) | `article_id`, `version_number` (UNIQUE pair), `title_en`, `title_gu`, `title_hi`, `body_en`, `body_gu`, `body_hi`, `lifecycle_status`, `created_by`, `approved_by` (`CHECK approved_by <> created_by`), `effective_from`, `expires_at`, `published_at`. | FK `article_id`. | `MOD-12` / Public or Internal / Indefinite |
| 23 | `ArticleFeedback` (`article_feedback`) | Student/agent helpfulness rating on KB articles. | `article_feedback_id` (UUIDv7) | `article_id`, `version_id`, `voter_hash` (salted hash to prevent duplicate votes without storing raw PII), `is_helpful` (BOOL), `reason_tag`, `created_at`. | FK `article_id`, `version_id`. | `MOD-12` / Anonymized / `3` yrs |
| 24 | `TicketFeedback` (`ticket_feedback`) | Post-resolution student satisfaction rating per ticket. | `ticket_feedback_id` (UUIDv7) | `ticket_id` (UNIQUE), `student_subject_id`, `overall_rating` (`1`–`5`), `quality_rating` (`1`–`5`), `timeliness_rating` (`1`–`5`), `comment_text`, `submitted_at`. | FK `ticket_id`. | `MOD-12` / Restricted PII (Stripped in reports) / `3` yrs + anonymize |
| 25 | `ServiceFeedback` (`service_feedback`) | Periodic service-level usability feedback. | `service_feedback_id` (UUIDv7) | `service_item_id`, `department_id`, `rater_hash`, `clarity_rating` (`1`–`5`), `ease_rating` (`1`–`5`), `comment_text`, `submitted_at`. | FK `service_item_id`. | `MOD-12` / Anonymized / `3` yrs |
| 26 | `TicketTag` (`ticket_tags`) | Controlled operational tags for trend clustering. | `ticket_tag_id` (UUIDv7) | `ticket_id`, `tag_code`, `applied_by_subject_id`, `applied_at`, UNIQUE(`ticket_id`, `tag_code`). | FK `ticket_id`. | `MOD-12` / Internal / `5` yrs |
| 27 | `TicketRelation` (`ticket_relations`) | Directed relationships between tickets (parent/child, related, blocked). | `relation_id` (UUIDv7) | `source_ticket_id`, `target_ticket_id`, `relation_type`, `created_by_subject_id`, `created_at`, `CHECK (source_ticket_id <> target_ticket_id)`. | FK `source_ticket_id`, `target_ticket_id`. | `MOD-12` / Internal / `5` yrs |
| 28 | `DuplicateTicketReference` (`duplicate_ticket_references`) | Links confirmed or candidate duplicate submissions. | `duplicate_ref_id` (UUIDv7) | `primary_ticket_id`, `duplicate_ticket_id` (UNIQUE), `detection_source` (`RULE`, `AI_MOD20`, `AGENT`), `similarity_score` (`NUMERIC(4,3)`), `confirmation_status`, `confirmed_by_subject_id`, `created_at`. | FK `primary_ticket_id`, `duplicate_ticket_id`. | `MOD-12` / Internal / `5` yrs |
| 29 | `TicketClassificationProposal` (`ticket_classification_proposals`) | Explainable AI/rule classification audit trail (`MOD-20`). | `proposal_id` (UUIDv7) | `ticket_id`, `engine_source`, `model_version`, `proposed_service_item_id`, `proposed_department_id`, `proposed_priority`, `confidence_score` (`NUMERIC(4,3)`), `explanation_tags_json`, `review_status`, `reviewed_by_subject_id`, `created_at`. | FK `ticket_id`. | `MOD-12` / Restricted Internal / `3` yrs |
| 30 | `SecureHandoffReference` (`secure_handoff_references`) | Zero-copy auditable handoff token to `MOD-09`, `MOD-05`, `MOD-19`. | `handoff_id` (UUIDv7) | `ticket_id`, `target_module_code`, `handoff_token_hash`, `external_case_ref`, `handoff_status` (`INITIATED`, `ACCEPTED`, `COMPLETED`, `FAILED`), `initiated_by_subject_id`, `purged_local_payload_at`, `created_at`. | FK `ticket_id`. | `MOD-12` / Confidential Meta / `7` yrs |
| 31 | `HelpdeskAuditEvent` (`helpdesk_audit_events`) | Immutable hash-chained security and compliance audit log. | `audit_event_id` (UUIDv7) | `event_type`, `entity_type`, `entity_id`, `actor_subject_id`, `actor_role_code`, `ip_hash`, `payload_diff_json`, `prev_hash`, `record_hash` (SHA-256), `occurred_at`. | Logical ref to all entities. | `MOD-12` / Security Audit / `7` yrs WORM |
| 32 | `ServiceMetricSnapshot` (`service_metric_snapshots`) | Pre-aggregated privacy-safe operational metrics for `MOD-18`. | `snapshot_id` (UUIDv7) | `period_type` (`DAILY`, `WEEKLY`, `MONTHLY`), `period_start`, `period_end`, `department_id`, `category_id`, `total_tickets`, `resolved_tickets`, `sla_compliance_pct` (`NUMERIC(5,2)`), `reopen_rate_pct` (`NUMERIC(5,2)`), `avg_first_response_mins` (`NUMERIC(10,2)`), `avg_resolution_mins` (`NUMERIC(10,2)`), `suppressed_small_n` (BOOL). | Logical ref to `department_id`, `category_id`. | `MOD-12` / Anonymized Aggregate / `7` yrs |

### 19.3 Indexing, Referential Integrity & Transaction Boundaries

1. **Critical Indexes:** `idx_tickets_student_status (student_subject_id, current_status, created_at DESC)`, `idx_tickets_queue_priority (current_queue_id, current_status, current_priority)`, `idx_sla_active_due (is_paused, resolution_breached, resolution_due_at)`, `idx_kb_search_gin` (PostgreSQL GIN full-text index across multilingual titles/bodies), `idx_audit_entity_time (entity_type, entity_id, occurred_at DESC)`.
2. **Transaction Boundaries:** Ticket creation + `SLAInstance` initialization + initial `TicketStatusHistory` + outbox notification event + `HelpdeskAuditEvent` execute inside a **single ACID database transaction**. External module calls (`MOD-13`, `MOD-19`, `MOD-20`) occur strictly asynchronously via the transactional outbox or post-commit workers so external latency never locks `helpdesk_tickets`.

## 20. API Specification

MOD-12 defines **`42` conceptual REST endpoints** adhering to MSU DI API standards (`/api/v1/*`, JSON UTF-8, bearer JWT via `MOD-01`, `Idempotency-Key` on creates, `If-Match` ETag on state/assignment updates, cursor pagination, RFC 7807 Problem Details errors).

### 20.1 Ticket Management Endpoints (`1`–`12`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/helpdesk/tickets` | Create draft or submit new student ticket. | `RL-H01` | **Req:** `Idempotency-Key`, `service_item_id`, `department_id?`, `subject`, `description`, `preferred_lang`, `metadata_json`, `submit_now`. **Res:** `201 Created` (`ticket_id`, `ticket_ref`, `status`). | Eligibility & secret-pattern check; `400`, `409` dup key, `429` rate limit. Audit: `TICKET_SUBMITTED`. |
| 2 | `GET` | `/api/v1/helpdesk/tickets` | List tickets scoped to caller's role (own for `RL-H01`, queue/dept for staff). | `RL-H01`, `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Query:** `status`, `category_id`, `priority`, `cursor`, `limit`. **Res:** `200 OK` paginated summary list. | Enforces row-level visibility; `403` cross-dept query. |
| 3 | `GET` | `/api/v1/helpdesk/tickets/{ticket_id}` | Retrieve full permitted ticket details (role-filtered DTO). | `RL-H01` (Own), `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Res:** `200 OK` (`StudentTicketDetailDTO` or `StaffTicketDetailDTO` + `ETag`). | Never leaks `internal_staff_notes` to `RL-H01`; `403`/`404`. Audit on `RL-H09` read. |
| 4 | `PATCH` | `/api/v1/helpdesk/tickets/{ticket_id}` | Update `DRAFT` ticket before submission. | `RL-H01` (Own) | **Req:** `If-Match`, editable draft fields. **Res:** `200 OK`. | Only allowed in `DRAFT`; `409` if already submitted. |
| 5 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/submit` | Transition a saved `DRAFT` ticket to `SUBMITTED`. | `RL-H01` (Own) | **Req:** `If-Match`. **Res:** `200 OK` (`ticket_ref`, `submitted_at`). | Validates required fields; `409` invalid state. Audit: `TICKET_SUBMITTED`. |
| 6 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/status` | Execute a validated lifecycle state transition. | `RL-H01`–`RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Req:** `If-Match`, `target_status`, `reason`, `resolution_code?`, `resolution_summary?`. **Res:** `200 OK`. | State-machine + role check; `409 ERR_HLP_INVALID_TRANSITION`, `412` stale ETag. Audit: `TICKET_STATUS_CHANGED`. |
| 7 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/reopen` | Reopen a `RESOLVED` ticket within policy window. | `RL-H01` (Own) | **Req:** `If-Match`, `reopen_reason`. **Res:** `200 OK` (`status: REOPENED`, `reopen_count`). | Checks `<= 7d` & `reopen_count < 2`; `409` if exceeded. Audit: `TICKET_REOPENED`. |
| 8 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/cancel` | Cancel an eligible ticket with mandatory reason. | `RL-H01` (Own), `RL-H03` | **Req:** `If-Match`, `cancel_reason`. **Res:** `200 OK` (`status: CANCELLED`). | Blocked once `IN_PROGRESS` for students (`409`). Audit: `TICKET_CANCELLED`. |
| 9 | `GET` | `/api/v1/helpdesk/tickets/{ticket_id}/timeline` | Retrieve chronological status & milestone history. | `RL-H01` (Own), `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Res:** `200 OK` timeline events (internal transitions masked for `RL-H01`). | Role-filtered projection; `403` unauthorized. |
| 10 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/classification` | Apply manual classification or accept/override AI proposal. | `RL-H02`, `RL-H03`, `RL-H05` | **Req:** `service_item_id`, `department_id`, `request_type`, `complexity`, `proposal_id?`, `override_reason?`. **Res:** `200 OK`. | Validates `MOD-08` dept; updates `ticket_classification_proposals`. Audit: `TICKET_CLASSIFIED`. |
| 11 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/relations` | Link related or duplicate tickets (`PARENT_CHILD`, `DUPLICATE_OF`). | `RL-H02`, `RL-H03`, `RL-H05` | **Req:** `target_ticket_id`, `relation_type`, `reason`. **Res:** `201 Created`. | Prevents self-link (`400`); validates queue access. Audit: `TICKET_LINKED`. |
| 12 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/tags` | Add or remove operational trend tags on a ticket. | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06` | **Req:** `tag_codes[]`. **Res:** `200 OK`. | Controlled tag regex; `403` for `RL-H01`. |

### 20.2 Communication & Attachment Endpoints (`13`–`18`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 13 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/comments` | Post a student-visible message/reply. | `RL-H01` (Own), `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Req:** `body_text`, `attachment_ids?[]`, `kb_article_ids?[]`. **Res:** `201 Created`. | Secret-pattern guard; auto-resumes SLA if `RL-H01` replies in `WAITING_FOR_STUDENT`. Audit: `COMMENT_POSTED`. |
| 14 | `GET` | `/api/v1/helpdesk/tickets/{ticket_id}/comments` | List student-visible comments chronologically. | `RL-H01` (Own), `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Res:** `200 OK` paginated comments. | Strictly queries `ticket_comments` only. |
| 15 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/internal-notes` | Add an internal staff-only note. | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Req:** `note_text`. **Res:** `201 Created`. | `403` strictly for `RL-H01`; writes to `internal_staff_notes`. Audit: `INTERNAL_NOTE_ADDED`. |
| 16 | `GET` | `/api/v1/helpdesk/tickets/{ticket_id}/internal-notes` | List internal staff notes on an authorized ticket. | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09`, `RL-H11` | **Res:** `200 OK` paginated internal notes. | `403` strictly for `RL-H01` & cross-department callers. |
| 17 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/attachments/presign` | Request validated pre-signed upload URL & register attachment metadata. | `RL-H01` (Own), `RL-H02`, `RL-H05`, `RL-H06` | **Req:** `filename`, `mime_type`, `byte_size`, `sha256_digest`. **Res:** `201 Created` (`attachment_id`, `upload_url`, `expires_in: 300`). | Enforces service MIME allowlist, size limit, max `5` files; triggers async `MOD-19` malware scan. Audit: `ATTACHMENT_REGISTERED`. |
| 18 | `GET` | `/api/v1/helpdesk/attachments/{attachment_id}/download-url` | Issue short-lived (`<= 300s`) download URL for a verified clean file. | Authorized ticket actors only | **Res:** `200 OK` (`download_url`, `expires_at`). | Blocks (`423`/`403`) unless `malware_scan_status == 'CLEAN'`. Audit: `ATTACHMENT_ACCESSED`. |

### 20.3 Assignment, Queues, Priority, SLA & Escalation Endpoints (`19`–`28`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 19 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/assign` | Assign or reassign a ticket to an eligible support agent. | `RL-H03`, `RL-H05`, `RL-H09` | **Req:** `If-Match`, `agent_id`, `reason`. **Res:** `200 OK`. | Validates agent belongs to active queue; `409` concurrency conflict. Audit: `TICKET_ASSIGNED`. |
| 20 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/assignment/respond` | Agent accepts or declines an assigned ticket. | `RL-H02`, `RL-H06` | **Req:** `decision` (`ACCEPT`/`DECLINE`), `reason?`. **Res:** `200 OK`. | Mandatory reason on `DECLINE`; notifies supervisor. Audit: `ASSIGNMENT_RESPONDED`. |
| 21 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/transfer` | Transfer ticket to another `DepartmentServiceQueue`. | `RL-H02` (Triage), `RL-H03`, `RL-H05`, `RL-H09` | **Req:** `If-Match`, `target_queue_id`, `transfer_reason`. **Res:** `200 OK`. | Clears individual assignee; flags `RL-H03` if transfer count `> 2`. Audit: `TICKET_TRANSFERRED`. |
| 22 | `GET` | `/api/v1/helpdesk/queues` | List authorized department queues and backlog counts. | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09` | **Res:** `200 OK` queue summary & unassigned counts. | Scoped to caller's department(s). |
| 23 | `GET` | `/api/v1/helpdesk/queues/{queue_id}/workload` | Retrieve agent workload distribution within a queue. | `RL-H03`, `RL-H05` | **Res:** `200 OK` per-agent open counts by priority. | `403` for other departments. |
| 24 | `PATCH` | `/api/v1/helpdesk/tickets/{ticket_id}/priority` | Update ticket priority and recalculate SLA targets. | `RL-H03`, `RL-H05`, `RL-H09` | **Req:** `If-Match`, `new_priority`, `reason`. **Res:** `200 OK`. | Appends `ticket_priority_history`; `400` invalid priority. Audit: `PRIORITY_CHANGED`. |
| 25 | `GET` | `/api/v1/helpdesk/tickets/{ticket_id}/sla` | Retrieve detailed SLA clock, pause history, and breach status. | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06`, `RL-H09`, `RL-H11` | **Res:** `200 OK` `SLAInstance` metrics. | Strictly `403` for `RL-H01` (internal operational data). |
| 26 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/escalate` | Trigger manual or eligible student escalation. | `RL-H01` (SLA-eligible), `RL-H02`, `RL-H03`, `RL-H05` | **Req:** `target_level?`, `reason`. **Res:** `201 Created` (`escalation_id`). | Validates eligibility for `RL-H01` (`409` if SLA not elapsed). Audit: `TICKET_ESCALATED`. |
| 27 | `POST` | `/api/v1/helpdesk/escalations/{escalation_id}/acknowledge` | Acknowledge an escalation and record intervention plan. | `RL-H03`, `RL-H05`, `RL-H09` | **Req:** `intervention_notes`, `action_code`. **Res:** `200 OK`. | Validates caller matches `target_authority_role`. Audit: `ESCALATION_ACKNOWLEDGED`. |
| 28 | `GET` | `/api/v1/helpdesk/escalations` | List active and historical escalations within authority scope. | `RL-H03`, `RL-H05`, `RL-H09`, `RL-H11` | **Query:** `level`, `acknowledged`, `cursor`. **Res:** `200 OK`. | Scoped to caller's authority level & department. |

### 20.4 Service Catalogue & Knowledge Base Endpoints (`29`–`36`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 29 | `GET` | `/api/v1/helpdesk/service-catalogue/items` | List active service catalogue items eligible for caller. | All authenticated roles | **Query:** `category_id`, `lang`. **Res:** `200 OK` localized items. | Filters inactive/ineligible items for `RL-H01`. |
| 30 | `POST` | `/api/v1/helpdesk/service-catalogue/items` | Create a new versioned `ServiceCatalogueItem`. | `RL-H04` | **Req:** Full service schema, `sla_policy_id`, `escalation_policy_id`. **Res:** `201 Created`. | Validates owning queue & SLA policy exist (`422`). Audit: `CATALOGUE_ITEM_CREATED`. |
| 31 | `PUT` | `/api/v1/helpdesk/service-catalogue/items/{service_code}` | Publish a new immutable version of an existing service item. | `RL-H04` | **Req:** Updated fields, `change_reason`. **Res:** `200 OK` (`version_number`). | Preserves older version rows; `403` non-admin. Audit: `CATALOGUE_ITEM_UPDATED`. |
| 32 | `POST` | `/api/v1/helpdesk/service-catalogue/sla-policies` | Create or update SLA policy templates & holiday calendars. | `RL-H04` | **Req:** Priority targets, `calendar_id`, `warning_pct`. **Res:** `201 Created`. | Positive integer target validation. Audit: `SLA_POLICY_UPDATED`. |
| 33 | `GET` | `/api/v1/helpdesk/knowledge-base/articles` | Search and browse published KB articles & FAQs. | `RL-H01` (`PUBLIC_STUDENT`), Staff (`ALL`) | **Query:** `q`, `category_id`, `lang`, `service_item_id`, `cursor`. **Res:** `200 OK`. | Hard-filters `visibility == 'PUBLIC_STUDENT'` & `lifecycle_status == 'PUBLISHED'` for `RL-H01`. |
| 34 | `POST` | `/api/v1/helpdesk/knowledge-base/articles` | Create a new KB article and initial `DRAFT` version. | `RL-H07` | **Req:** `kb_category_id`, `visibility`, multilingual titles/bodies. **Res:** `201 Created`. | Sanitizes Markdown/HTML; `403` non-editor. Audit: `KB_DRAFT_CREATED`. |
| 35 | `POST` | `/api/v1/helpdesk/knowledge-base/versions/{version_id}/review-decision` | Approve/publish or reject a KB version in `IN_REVIEW`. | `RL-H08` | **Req:** `decision` (`APPROVE_PUBLISH` / `REJECT`), `review_notes`, `expires_at?`. **Res:** `200 OK`. | Enforces `SoD-HLP-02` (`403` if `approved_by == created_by`). Audit: `KB_VERSION_REVIEWED`. |
| 36 | `POST` | `/api/v1/helpdesk/knowledge-base/articles/{article_id}/feedback` | Submit helpfulness feedback on a published KB article. | `RL-H01`, `RL-H02`, `RL-H06` | **Req:** `version_id`, `is_helpful`, `reason_tag?`. **Res:** `201 Created`. | Salted `voter_hash` dedup; `409` duplicate vote. |

### 20.5 Feedback, Handoff, Reporting & Audit Endpoints (`37`–`42`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Errors & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 37 | `POST` | `/api/v1/helpdesk/tickets/{ticket_id}/feedback` | Submit post-resolution satisfaction feedback. | `RL-H01` (Own) | **Req:** `overall_rating`, `quality_rating`, `timeliness_rating`, `comment_text?`. **Res:** `201 Created`. | Only `RESOLVED`/`CLOSED` within `14d`; `409` duplicate. Audit: `FEEDBACK_SUBMITTED`. |
| 38 | `POST` | `/api/v1/helpdesk/service-feedback` | Submit general service-catalogue usability feedback. | `RL-H01` | **Req:** `service_item_id`, `clarity_rating`, `ease_rating`, `comment_text?`. **Res:** `201 Created`. | Rate-limited; stores hashed rater ID only. |
| 39 | `POST` | `/api/v1/helpdesk/handoffs/tickets/{ticket_id}/initiate` | Initiate a zero-copy secure handoff to `MOD-09`, `MOD-05`, or `MOD-19`. | `RL-H02`, `RL-H03`, `RL-H05`, System | **Req:** `target_module_code`, `handoff_category`, `purge_local_body`. **Res:** `201 Created` (`handoff_id`, `handoff_status`). | Validates target module allowlist; purges transient sensitive text on ack. Audit: `SECURE_HANDOFF_INITIATED`. |
| 40 | `GET` | `/api/v1/helpdesk/handoffs/{handoff_id}` | Check opaque status of a secure module handoff. | `RL-H01` (Own status only), `RL-H03`, `RL-H05`, `RL-H09`, `RL-H11` | **Res:** `200 OK` (`handoff_status`, `target_module_code`, `updated_at`). | Returns status only — never sensitive payload. |
| 41 | `GET` | `/api/v1/helpdesk/reports/metrics` | Retrieve anonymized service performance snapshots (`MOD-18` compatible). | `RL-H03` (Scope), `RL-H05` (Dept), `RL-H09`, `RL-H12` | **Query:** `period_type`, `from`, `to`, `department_id?`, `category_id?`. **Res:** `200 OK` metrics. | Enforces `k >= 10` suppression; zero student PII. |
| 42 | `GET` | `/api/v1/helpdesk/audit-events` | Query immutable hash-chained audit logs & verify chain integrity. | `RL-H11`, `RL-H09` (Esc), `RL-H03` (Queue) | **Query:** `entity_type`, `entity_id`, `event_type`, `from`, `to`, `verify_chain`. **Res:** `200 OK` events + `chain_valid`. | Read-only; `403` unauthorized roles. Audit: `AUDIT_LOG_QUERIED`. |

## 21. Workflow Specifications

MOD-12 specifies **`25` detailed operational workflows (`WF-HLP-01`–`WF-HLP-25`)**.

### 21.1 Secure Sensitive-Data Handoff Sequence Diagram (`WF-HLP-21` / `WF-HLP-22` / `WF-HLP-23`)

```mermaid
sequenceDiagram
    actor Student as Student (RL-H01)
    participant HLP as MOD-12 Help Desk API
    participant Audit as HelpdeskAuditEvent (WORM)
    participant Target as Authoritative Module (MOD-09 / MOD-05 / MOD-19)
    participant Notif as MOD-13 Notifications

    Student->>HLP: Submit request in sensitive category (minimal routing fields)
    HLP->>HLP: Detect sensitive_handoff_required = true (block attachments & raw secrets)
    HLP->>Target: POST /internal/handoffs (mTLS + signed service token + minimal routing envelope)
    Target-->>HLP: 201 Accepted (external_case_ref, secure_redirect_token)
    HLP->>HLP: Store SecureHandoffReference & purge any transient sensitive text
    HLP->>Audit: Append SECURE_HANDOFF_INITIATED (hash-chained)
    HLP->>Notif: Emit minimal event (ticket_ref + generic status, ZERO sensitive text)
    HLP-->>Student: 201 Created (handoff_id + direct authenticated handoff link to Target module)
```

### 21.2 Complete Workflow Specification Matrix (`WF-HLP-01`–`WF-HLP-25`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Core Execution Steps | Data Changes & Authorization | Failure Conditions, Audit & Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-HLP-01`** | **Student Submits a New Ticket** | Student submits service form (`Idempotency-Key`). Pre: Active `MOD-01` session, active service item. | `RL-H01`, System, `MOD-13` | 1. Validate JWT, eligibility, schema & secret-pattern guard. 2. Check `sensitive_handoff_required` (branch to `WF-HLP-21` if true). 3. Generate `HLP-YYYY-NNNNNN`, persist `helpdesk_tickets`, `sla_instances`, `ticket_status_history`. 4. Emit `MOD-13` ack event. | Inserts ticket (`SUBMITTED`), SLA clock, outbox event. Auth: `RL-H01`. | Fail: `400` validation, `409` idempotency clash, `429` rate limit. Audit: `TICKET_SUBMITTED`. Outcome: Ticket live & tracked. |
| **`WF-HLP-02`** | **Student Tracks a Ticket** | Student opens ticket list or detail view. Pre: Authenticated `RL-H01`. | `RL-H01` | 1. Query `helpdesk_tickets` with `student_subject_id == caller`. 2. Join `ticket_comments` & student-filtered timeline only. 3. Exclude `internal_staff_notes` & internal SLA breach flags. | Read-only. Auth: `RL-H01` (`Own`). | Fail: `403`/`404` on peer `ticket_id`. Audit: `ACCESS_DENIED` on tamper attempt. Outcome: Transparent safe status view. |
| **`WF-HLP-03`** | **Help Desk Acknowledges a Request** | New `SUBMITTED` ticket enters intake queue. Pre: Ticket in `SUBMITTED`. | System, `RL-H02`, `MOD-13` | 1. Verify ticket payload completeness. 2. Transition `SUBMITTED` → `ACKNOWLEDGED`. 3. Mark `first_response_met_at` per policy. 4. Notify student via `MOD-13`. | Updates ticket status & `sla_instances`. Auth: System / `RL-H02`. | Fail: `409` already acknowledged. Audit: `TICKET_ACKNOWLEDGED`. Outcome: First-response SLA recorded. |
| **`WF-HLP-04`** | **Automatic Category Recommendation** | Ticket submitted & `SUB-AI-01` enabled. Pre: Non-sensitive text payload. | System, `SUB-AI-01` | 1. Post-commit worker sends sanitized subject/description (`en`/`gu`/`hi`) to `SUB-AI-01`. 2. Receive suggested category, dept, priority, confidence, and top-3 KB articles. 3. Persist in `ticket_classification_proposals` (`PENDING`). | Inserts `ticket_classification_proposals`. Auth: Scoped service token. | Fail: `SUB-AI-01` timeout → graceful fallback to deterministic rule classifier. Audit: `AI_PROPOSAL_RECORDED`. Outcome: Advisory suggestion ready. |
| **`WF-HLP-05`** | **Manual Ticket Classification** | Agent reviews ticket in `UNDER_TRIAGE`. Pre: Agent has queue access. | `RL-H02`, `RL-H03` | 1. Review student payload & any `PENDING` AI proposal. 2. Confirm or override category, dept, request type, complexity, priority. 3. Mark proposal `ACCEPTED`/`OVERRIDDEN` with reason. | Updates ticket classification & proposal record. Auth: `RL-H02`/`RL-H03`. | Fail: `400` invalid `MOD-08` dept. Audit: `TICKET_CLASSIFIED`. Outcome: Verified classification ready for routing. |
| **`WF-HLP-06`** | **Departmental Routing** | Classification finalized. Pre: Active `ServiceOwnership` exists. | System, `RL-H02` | 1. Lookup `ServiceOwnership` by `service_item_id` + faculty/dept. 2. Resolve target `DepartmentServiceQueue`. 3. Route ticket into queue & notify `RL-H05` if `P1`/`P2`. | Updates `current_queue_id`, inserts `ticket_assignments` (queue-level). Auth: System/`RL-H02`. | Fail: Missing ownership → route to Central Supervisor (`RL-H03`) fallback queue. Audit: `TICKET_ROUTED`. Outcome: Ticket placed in owning dept queue. |
| **`WF-HLP-07`** | **Agent Assignment** | Ticket queued in `DepartmentServiceQueue`. Pre: Active `SupportAgent` in queue. | `RL-H03`, `RL-H05`, `RL-H06` | 1. Supervisor/Dept Owner selects agent using workload view. 2. Atomic ETag check updates `current_assignee_id` & transitions to `ASSIGNED`. 3. Agent accepts assignment (`IN_PROGRESS`). | Inserts `ticket_assignments`, updates ticket version & status. Auth: `RL-H03`/`RL-H05`. | Fail: `409` concurrent assignment or agent inactive. Audit: `TICKET_ASSIGNED`. Outcome: Accountable officer owns ticket. |
| **`WF-HLP-08`** | **Agent Reassignment** | Current agent unavailable, overloaded, or declines. Pre: Ticket `ASSIGNED`/`IN_PROGRESS`. | `RL-H03`, `RL-H05` | 1. Close prior `ticket_assignments` row (`unassigned_at`). 2. Insert new assignment with mandatory `reason`. 3. Notify new assignee via `MOD-13`. | Updates `ticket_assignments` & `current_assignee_id`. Auth: `RL-H03`/`RL-H05`. | Fail: `403` cross-dept agent, `412` stale ETag. Audit: `TICKET_REASSIGNED`. Outcome: Continuity preserved without SLA pause. |
| **`WF-HLP-09`** | **Department Transfer** | Ticket misrouted or requires another owning department. Pre: Valid target queue. | `RL-H03`, `RL-H05` | 1. Record mandatory `transfer_reason`. 2. Clear individual assignee; set `current_queue_id = target_queue_id`; transition to `WAITING_FOR_DEPARTMENT`. 3. Increment transfer counter; if `> 2`, auto-flag `RL-H03`. | Updates ticket queue/status, inserts `ticket_assignments` (`TRANSFER`). Auth: `RL-H03`/`RL-H05`. | Fail: `400` same-queue transfer. Audit: `TICKET_TRANSFERRED`. Outcome: Receiving dept accountable; ping-pong bounded. |
| **`WF-HLP-10`** | **Request for Additional Student Information** | Agent lacks required evidence/clarification. Pre: Ticket `UNDER_TRIAGE`/`IN_PROGRESS`. | `RL-H02`, `RL-H06`, `RL-H05`, `MOD-13` | 1. Agent posts clear student-visible question in `ticket_comments`. 2. Transition ticket to `WAITING_FOR_STUDENT` with mandatory reason. 3. Pause `sla_instances` resolution clock (`is_paused = true`). 4. Emit `MOD-13` alert. | Inserts comment, updates ticket status & SLA pause timestamp. Auth: Assigned staff. | Fail: `409` invalid state. Audit: `TICKET_INFO_REQUESTED`. Outcome: Student notified; SLA paused fairly. |
| **`WF-HLP-11`** | **Student Provides Additional Information** | Student responds to clarification request. Pre: Ticket `WAITING_FOR_STUDENT`. | `RL-H01`, System, `MOD-13` | 1. Student posts reply (and optional scanned attachment). 2. System transitions `WAITING_FOR_STUDENT` → `IN_PROGRESS`. 3. Accumulate `paused_duration_secs` and extend `resolution_due_at` by exact paused business minutes. 4. Notify assignee. | Inserts comment, updates ticket status & SLA instance. Auth: `RL-H01` (`Own`). | Fail: `422` disallowed attachment MIME. Audit: `STUDENT_INFO_PROVIDED`. Outcome: Work & SLA resume automatically. |
| **`WF-HLP-12`** | **Ticket Escalation** | SLA breach, transfer/reopen threshold, manual staff trigger, or eligible student trigger. Pre: Open ticket. | System, `RL-H01`–`RL-H05`, `RL-H09` | 1. Resolve next tier (`L1`→`L2`→`L3`) from `escalation_policies`. 2. Insert `ticket_escalations` & transition ticket to `ESCALATED`. 3. Notify target authority via `MOD-13`. 4. Start acknowledgement timer. | Inserts `ticket_escalations`, updates ticket status. Auth: Policy-gated. | Fail: `409` ineligible student escalation. Audit: `TICKET_ESCALATED`. Outcome: Senior authority engaged with full trail. |
| **`WF-HLP-13`** | **SLA Breach Detection** | Scheduled SLA monitor runs every `5` minutes. Pre: Active non-paused `sla_instances`. | System, `MOD-13` | 1. Evaluate `now_utc` against `first_response_due_at` & `resolution_due_at` using `BusinessCalendar`. 2. Emit `WARNING` at `75%`–`85%` elapsed. 3. On breach, set `breached = true` idempotently and invoke `WF-HLP-12`. | Updates `sla_instances` flags. Auth: System worker. | Fail: Duplicate alert prevented by idempotent flag check. Audit: `SLA_BREACHED`. Outcome: Zero silent SLA failures. |
| **`WF-HLP-14`** | **Ticket Resolution** | Agent completes service fulfillment or answers query. Pre: Ticket `UNDER_TRIAGE`/`IN_PROGRESS`/`ESCALATED`; no open blocking handoffs. | `RL-H02`, `RL-H05`, `RL-H06`, `RL-H09`, `MOD-13` | 1. Agent enters `resolution_code`, student-visible `resolution_summary`, and optional KB links. 2. Transition to `RESOLVED`, stop SLA clock (`resolution_met_at`). 3. Emit `MOD-13` resolution + feedback prompt. | Updates ticket status, SLA met timestamp, inserts resolution comment. Auth: Assigned/escalated staff. | Fail: `400` missing resolution code/summary. Audit: `TICKET_RESOLVED`. Outcome: Student informed & can confirm or reopen. |
| **`WF-HLP-15`** | **Ticket Reopening** | Student unsatisfied with resolution. Pre: `RESOLVED`, within `7d`, `reopen_count < 2`. | `RL-H01`, System, `RL-H03`/`RL-H05` | 1. Validate window & reopen cap. 2. Increment `reopen_count`, transition `RESOLVED` → `REOPENED` with mandatory `reopen_reason`. 3. Route to last owning supervisor (`RL-H03`/`RL-H05`); auto-escalate if `reopen_count >= 2`. | Updates ticket status/reopen count, resumes/creates SLA target. Auth: `RL-H01` (`Own`). | Fail: `409` window expired or cap reached. Audit: `TICKET_REOPENED`. Outcome: Accountable supervisor review. |
| **`WF-HLP-16`** | **Ticket Cancellation** | Student withdraws request or supervisor cancels confirmed duplicate. Pre: Eligible pre-resolution state. | `RL-H01`, `RL-H03` | 1. Validate state eligibility (`DRAFT`–`WAITING_FOR_STUDENT` for student). 2. Require `cancel_reason`. 3. Transition to `CANCELLED` & terminate SLA clock. | Updates ticket status & terminates `sla_instances`. Auth: `RL-H01` (`Own`) or `RL-H03`. | Fail: `409` already `IN_PROGRESS`/`RESOLVED`. Audit: `TICKET_CANCELLED`. Outcome: Clean terminal state. |
| **`WF-HLP-17`** | **Knowledge-Base Article Creation** | Editor identifies frequent query or policy update. Pre: Active `KnowledgeBaseCategory`. | `RL-H07` | 1. Create `knowledge_base_articles` & `v1` in `knowledge_base_versions` (`DRAFT`) with `en`/`gu`/`hi` content. 2. Link relevant `service_catalogue_items`. 3. Submit for review (`IN_REVIEW`). | Inserts article & version rows. Auth: `RL-H07`. | Fail: `400` unsanitized script/HTML. Audit: `KB_DRAFT_SUBMITTED`. Outcome: Ready for independent approval. |
| **`WF-HLP-18`** | **Knowledge-Base Article Approval** | Version enters `IN_REVIEW`. Pre: Approver `!=` Author (`SoD-HLP-02`). | `RL-H08` | 1. Verify `approved_by <> created_by`. 2. Review accuracy, neutrality, and language quality. 3. Approve & publish (`PUBLISHED`, updating `current_published_version_id`) or reject to `DRAFT`. | Updates `knowledge_base_versions` & article pointer. Auth: `RL-H08`. | Fail: `403` self-approval violation (`SoD-HLP-02`). Audit: `KB_VERSION_PUBLISHED`. Outcome: Live searchable FAQ. |
| **`WF-HLP-19`** | **Student FAQ Search** | Student searches KB before or during ticket creation. Pre: Published public articles exist. | `RL-H01` | 1. Query full-text index filtered strictly by `visibility = 'PUBLIC_STUDENT'`, `lifecycle_status = 'PUBLISHED'`, and non-expired. 2. Return ranked articles + related links. 3. Increment `view_count` asynchronously. | Increments view counter. Auth: `RL-H01`. | Fail: Zero matches → offer direct link to eligible service catalogue intake. Audit: None (privacy-preserving). Outcome: Self-service deflection. |
| **`WF-HLP-20`** | **Student Submits Service Feedback** | Ticket reaches `RESOLVED` or `CLOSED`. Pre: Within `14d` window, no prior feedback. | `RL-H01` | 1. Validate `UNIQUE(ticket_id)` and window. 2. Persist ratings (`1`–`5`) and sanitized comment in `ticket_feedback`. 3. Exclude `student_id` from downstream aggregate snapshots. | Inserts `ticket_feedback`. Auth: `RL-H01` (`Own`). | Fail: `409` duplicate submission, `400` rating out of range. Audit: `FEEDBACK_SUBMITTED`. Outcome: Feeds service-quality analytics. |
| **`WF-HLP-21`** | **Secure Welfare-Service Handoff** | Student selects `CAT-HLP-06` or agent detects medical/counseling/WGRC case. Pre: `MOD-09` handoff endpoint available. | `RL-H01`, `RL-H02`, System, `MOD-09` | 1. Block generic attachments & raw clinical fields. 2. Transmit minimal routing envelope over mTLS to `MOD-09`. 3. Store opaque `SecureHandoffReference`, purge any transient text, and issue authenticated handoff link to student. | Inserts `secure_handoff_references`; purges local sensitive text. Auth: `RL-H01` (auto) / `RL-H02`/`RL-H03`. | Fail: `MOD-09` unreachable → queue encrypted handoff retry; never downgrade to plain ticket. Audit: `SECURE_HANDOFF_INITIATED`. Outcome: Privacy preserved. |
| **`WF-HLP-22`** | **Financial Enquiry Handoff** | Student reports fee receipt mismatch or refund dispute (`CAT-HLP-04`). Pre: Valid `transaction_ref_id`, zero card/bank credentials. | `RL-H01`, `RL-H02`, `MOD-05` | 1. Validate no PAN/CVV/PIN entered. 2. Create `SecureHandoffReference` to `MOD-05` with `transaction_ref_id` & `student_subject_id`. 3. Track resolution status callback from `MOD-05` without copying fee ledger rows. | Inserts `secure_handoff_references`, links ticket. Auth: `RL-H02`/`RL-H05`. | Fail: `MOD-05` rejects invalid ref → request clarification (`WF-HLP-10`). Audit: `FINANCIAL_HANDOFF_CREATED`. Outcome: Authoritative ledger intact. |
| **`WF-HLP-23`** | **Technical Issue Coordination** | Student reports portal outage, SSO failure, or suspected security bug (`CAT-HLP-12`). Pre: Ticket categorized as IT/security. | `RL-H02`, `RL-H05`, `MOD-19` | 1. If security vulnerability/account compromise suspected, immediately execute `SecureHandoffReference` to `MOD-19` and restrict ticket visibility. 2. Otherwise route to `DEPT_IT_SUPPORT` and link mass-incident child tickets (`ticket_relations`). | Updates ticket restriction/handoff or links parent incident. Auth: `RL-H02`/`RL-H03`. | Fail: `MOD-19` unavailable → alert `RL-H11`/`RL-H09` fallback channel. Audit: `SECURITY_HANDOFF_INITIATED`. Outcome: Rapid containment. |
| **`WF-HLP-24`** | **Duplicate Request Detection** | Student submits ticket matching recent open ticket (`<= 72h`, same service, similarity `>= 0.85`). | System, `RL-H01`, `RL-H02` | 1. Compute similarity against caller's open tickets. 2. Present existing ticket reference to student or flag `duplicate_ticket_references` (`CANDIDATE`) for agent. 3. Upon confirmation, link as `DUPLICATE_OF` and optionally cancel duplicate with reference. | Inserts `duplicate_ticket_references` & `ticket_relations`. Auth: System / `RL-H02`. | Fail: Similarity service down → allow submission normally (fail-open for intake). Audit: `DUPLICATE_LINKED`. Outcome: Eliminates redundant queue work. |
| **`WF-HLP-25`** | **Department Service-Performance Reporting** | Daily/monthly aggregation job or `RL-H05`/`RL-H12` report query. Pre: Completed period data. | System, `RL-H05`, `RL-H12`, `MOD-18` | 1. Aggregate ticket volume, SLA compliance, reopen rate, and CSAT per department & category. 2. Apply `k >= 10` suppression (`suppressed_small_n = true` where `n < 10`). 3. Persist `service_metric_snapshots` and publish anonymized batch to `MOD-18`. | Inserts `service_metric_snapshots`. Auth: System / `RL-H05` (`Dept`) / `RL-H12` (`Agg`). | Fail: `n < 10` slice suppressed rather than returning raw count/rating. Audit: `REPORT_SNAPSHOT_GENERATED`. Outcome: Actionable, privacy-safe KPIs. |

## 22. Security and Privacy

MOD-12 applies OWASP security principles (`SRC-HLP-005`) and DPDP Act 2023 data-minimization safeguards (`SRC-HLP-006`) without claiming formal external certification:

1. **Authentication & Session Security:** Delegates authentication exclusively to `MOD-01` (short-lived signed JWTs, rotated refresh tokens, strict `aud`/`iss`/`exp` verification, zero local password storage).
2. **Defense-in-Depth RBAC & Row-Level Enforcement:** Every service query injects mandatory tenant/scope predicates (`student_subject_id == caller` for `RL-H01`; `current_queue_id IN caller_queues` for `RL-H05`/`RL-H06`). Cross-department horizontal access returns `403 Forbidden` and logs an `ACCESS_DENIED` audit event.
3. **Input Validation & Output Encoding:** Strict Pydantic/JSON Schema validation, UTF-8 normalization, length caps, parameterized SQL queries (zero string interpolation), and strict Markdown/HTML sanitization preventing stored XSS in tickets, comments, and KB articles.
4. **Secure Attachment Handling (`OWASP File Upload Cheat Sheet` [`SRC-HLP-005`]):**
   - Allowlisted extensions & verified magic-byte MIME inspection (never trusting client `Content-Type` headers).
   - Server-generated randomized UUID storage keys stored strictly outside webroot in isolated object storage (never executable).
   - Mandatory asynchronous malware scanning via `MOD-19` before `malware_scan_status` transitions from `PENDING` to `CLEAN`; `INFECTED` files are quarantined immediately.
   - Short-lived (`<= 300s`), per-request authorized download URLs with `Content-Disposition: attachment` and `X-Content-Type-Options: nosniff`.
5. **Rate Limiting & Abuse Prevention:** Token-bucket rate limits enforced per `subject_id` and IP hash (proposed defaults: `10` ticket creations/hour/student, `30` comments/hour, `60` KB searches/minute) coordinated with `MOD-19`.
6. **Encryption:** TLS 1.3 in transit (mTLS for module-to-module handoffs); AES-256 encryption at rest for database volumes, object storage, and encrypted backups.
7. **Tamper-Evident Audit Logging:** `helpdesk_audit_events` is append-only (`REVOKE UPDATE, DELETE` at DB role level) with SHA-256 hash chaining (`record_hash = SHA256(prev_hash || canonical_payload)`).
8. **Data Retention, Anonymization & Deletion:** Configurable retention schedules (proposed: `5` years active ticket records, `7` years audit/escalation/handoff metadata, `3` years attachments), followed by deterministic pseudonymization of `student_subject_id` on closed non-statutory tickets while preserving aggregate analytics.
9. **Backup & Recovery:** Daily encrypted incremental backups, weekly full snapshots, automated restore drills (`RPO <= 15` minutes, `RTO <= 2` hours in production target).

## 23. Analytics and Reporting

> **Governance Notice:** All metrics measure **system-captured prototype/production helpdesk activity** once deployed; this specification makes zero unsupported claims about current MSUB service performance.

| Metric ID | Metric Name | Exact Formula | Data Source | Access Classification |
| :--- | :--- | :--- | :--- | :--- |
| `MET-HLP-01` | **Total Requests** | `COUNT(ticket_id)` where `status != 'DRAFT'` in period | `helpdesk_tickets` | Aggregate Safe (`RL-H12`, `MOD-18`) |
| `MET-HLP-02` | **Open Requests** | `COUNT(ticket_id)` where `status NOT IN ('DRAFT','RESOLVED','CLOSED','CANCELLED')` | `helpdesk_tickets` | Aggregate Safe / Dept Ops |
| `MET-HLP-03` | **Unassigned Requests** | `COUNT(ticket_id)` where `current_assignee_id IS NULL` and ticket is open | `helpdesk_tickets` | Restricted Ops (`RL-H03`, `RL-H05`) |
| `MET-HLP-04` | **Resolved Requests** | `COUNT(ticket_id)` where `resolved_at` in period | `helpdesk_tickets` | Aggregate Safe (`RL-H12`, `MOD-18`) |
| `MET-HLP-05` | **Average First-Response Time** | `AVG(business_mins(submitted_at, first_response_met_at))` | `sla_instances` | Aggregate Safe (`k >= 10`) |
| `MET-HLP-06` | **Average Resolution Time** | `AVG(business_mins(submitted_at, resolution_met_at) - paused_duration_mins)` | `sla_instances` | Aggregate Safe (`k >= 10`) |
| `MET-HLP-07` | **SLA Compliance Rate (%)** | `(COUNT(resolution_breached = FALSE AND resolved) / COUNT(resolved)) * 100` | `sla_instances` | Aggregate Safe (`k >= 10`) |
| `MET-HLP-08` | **Reopen Rate (%)** | `(COUNT(reopen_count > 0) / COUNT(resolved)) * 100` | `helpdesk_tickets` | Aggregate Safe / Dept Ops |
| `MET-HLP-09` | **Escalation Rate (%)** | `(COUNT(DISTINCT escalated ticket_id) / COUNT(submitted tickets)) * 100` | `ticket_escalations` | Restricted Ops (`RL-H03`, `RL-H05`, `RL-H09`) |
| `MET-HLP-10` | **Category-Wise Distribution** | `COUNT(ticket_id)` grouped by `category_id` / `service_item_id` | `helpdesk_tickets` | Aggregate Safe (`RL-H12`) |
| `MET-HLP-11` | **Department-Wise Workload** | Open & resolved counts per `department_id` & per `agent_id` | `helpdesk_tickets`, `ticket_assignments` | Dept-level: `RL-H12`; Agent-level: Restricted (`RL-H03`, `RL-H05`) |
| `MET-HLP-12` | **Knowledge-Base Effectiveness** | `helpful_count / (helpful_count + not_helpful_count) * 100` + KB-linked resolution ratio | `knowledge_base_articles`, `ticket_comments` | Aggregate Safe (`RL-H07`, `RL-H08`, `RL-H12`) |
| `MET-HLP-13` | **Student Feedback Trends (CSAT)** | `AVG(overall_rating)`, `AVG(quality_rating)`, `AVG(timeliness_rating)` | `ticket_feedback` | Aggregate Safe **only** when `n >= 10` (`student_id` stripped) |

## 24. Error Handling

All MOD-12 APIs return standardized **RFC 7807 Problem Details** JSON payloads (`type`, `title`, `status`, `detail`, `error_code`, `correlation_id`) without exposing stack traces, SQL queries, or internal hostnames:

| HTTP Status | Error Code | Condition | Recovery / Client Guidance |
| :--- | :--- | :--- | :--- |
| `400 Bad Request` | `ERR_HLP_VALIDATION_FAILED` | Missing required fields, length violation, invalid language, or secret pattern detected. | Return field-level errors without echoing raw sensitive input. |
| `401 Unauthorized` | `ERR_HLP_AUTH_REQUIRED` | Missing, expired, or invalid `MOD-01` JWT. | Re-authenticate via `MOD-01`. |
| `403 Forbidden` | `ERR_HLP_ACCESS_DENIED` | Role lacks permission, cross-department access, student querying internal notes, or `SoD-HLP-02` violation. | Log audit event; never disclose whether foreign ticket exists. |
| `404 Not Found` | `ERR_HLP_NOT_FOUND` | Unknown ticket, article, or attachment ID (or hidden restricted item). | Verify reference ID. |
| `409 Conflict` | `ERR_HLP_INVALID_TRANSITION` / `ERR_HLP_CONFLICT` | Invalid lifecycle transition, reopen cap/window exceeded, duplicate feedback, or concurrent assignment clash. | Refresh ticket state & ETag before retrying. |
| `412 Precondition Failed` | `ERR_HLP_STALE_VERSION` | `If-Match` ETag mismatch on mutation. | Re-fetch latest ticket version. |
| `422 Unprocessable Entity` | `ERR_HLP_ATTACHMENT_REJECTED` | Disallowed MIME type, magic-byte mismatch, oversized file, or malware detected. | Upload permitted clean file format. |
| `429 Too Many Requests` | `ERR_HLP_RATE_LIMITED` | Rate limit exceeded. | Respect `Retry-After` header. |
| `503 Service Unavailable` | `ERR_HLP_DEPENDENCY_DEGRADED` | Downstream `MOD-09`/`MOD-05`/`MOD-19` handoff unavailable. | Queue via outbox where safe; return retryable error for synchronous handoff initiation. |

## 25. Non-Functional Requirements

| NFR ID | Category | Requirement Specification | Target Metric |
| :--- | :--- | :--- | :--- |
| `NFR-HLP-001` | **Performance (API Latency)** | Ticket retrieval, listing, and KB search endpoints shall respond rapidly under peak academic-cycle traffic. | `P95 <= 300 ms` (reads), `P95 <= 500 ms` (writes) |
| `NFR-HLP-002` | **Scalability** | Architecture shall support peak admission and examination surges across a multi-faculty university population. | `>= 50,000` active students, `>= 5,000` concurrent users, `>= 10,000` tickets/day |
| `NFR-HLP-003` | **Availability** | Core ticket intake, tracking, and KB search shall maintain high availability with graceful degradation when optional AI (`SUB-AI-01`) is offline. | `99.5%` target uptime (`24x7` intake) |
| `NFR-HLP-004` | **Reliability & Idempotency** | All ticket submissions, SLA evaluations, and outbox dispatches shall be idempotent with zero duplicate ticket creation on network retries. | `100%` idempotency via `Idempotency-Key` |
| `NFR-HLP-005` | **Data Integrity & Concurrency** | Optimistic locking (`version` / ETag) and ACID transactions shall prevent lost updates and double-assignment races. | `0` lost updates under concurrent load |
| `NFR-HLP-006` | **Security & Isolation** | Internal staff notes and cross-department tickets shall be strictly isolated at both API and database query layers. | `0` cross-role or cross-department leaks |
| `NFR-HLP-007` | **Privacy & Anonymization** | Aggregate reports shall enforce `k >= 10` suppression and zero `student_id` exposure; notification previews shall carry zero sensitive text. | `100%` privacy compliance in automated tests |
| `NFR-HLP-008` | **Auditability** | Every state mutation, assignment, escalation, and handoff shall be recorded in hash-chained `helpdesk_audit_events`. | `100%` mutation audit coverage |
| `NFR-HLP-009` | **Multilingual Support** | UTF-8 storage and search indexing shall natively support `English`, `Gujarati`, and `Hindi` scripts across tickets, catalogue, and KB. | `100%` UTF-8 / Indic script fidelity |
| `NFR-HLP-010` | **Maintainability & Modularity** | Clean separation between domain services, repositories, and external module adapters (`MOD-01`–`MOD-20`) with zero circular dependencies. | Modular monolith boundary checks |
| `NFR-HLP-011` | **Portability (Local Dev Parity)** | Core schema and automated unit/integration test suite shall run cleanly on SQLite in Android/Termux without requiring Docker. | `100%` test pass on Termux Python 3 |
| `NFR-HLP-012` | **Observability** | Structured JSON logs with `correlation_id`, Prometheus-compatible queue/SLA metrics, and health endpoints (`/health/live`, `/health/ready`). | `100%` traced requests |
| `NFR-HLP-013` | **Disaster Recovery** | Automated encrypted backups and documented restore runbooks. | `RPO <= 15` mins, `RTO <= 2` hrs |

## 26. Testing and Acceptance Criteria

### 26.1 Synthetic Test Scenarios (`TS-HLP-001`–`TS-HLP-020`)

> **Execution Status Notice:** All `20` test scenarios below are **specification-level planned tests (`Status: Planned` — not yet executed)** using 100% synthetic identities (e.g., `SYN-STU-1001`, `SYN-AGT-201`, `SYN-DEPT-SCI`).

| Test ID | Scenario | Synthetic Input / Action | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :--- |
| `TS-HLP-001` | Valid ticket creation & tracking | `SYN-STU-1001` submits `CAT-HLP-03` ticket with `Idempotency-Key: k1`. | `201 Created`, `HLP-2027-000001`, `SLAInstance` active, `MOD-13` ack queued; replay of `k1` returns same ID. | `Planned` |
| `TS-HLP-002` | Invalid ticket creation | Missing subject (`< 10` chars) or retired `service_item_id`. | `400`/`422` RFC 7807 error; zero DB rows inserted. | `Planned` |
| `TS-HLP-003` | Unauthorized ticket access | `SYN-STU-1002` requests `GET /tickets/{SYN-STU-1001_ticket}`. | `403 Forbidden` (or `404` masked); `ACCESS_DENIED` audit event recorded. | `Planned` |
| `TS-HLP-004` | Cross-department access prevention | `RL-H06` in `SYN-DEPT-ARTS` queries ticket in `SYN-DEPT-SCI` queue. | `403 Forbidden`; zero payload leakage. | `Planned` |
| `TS-HLP-005` | Invalid status transition | Agent attempts `SUBMITTED` → `CLOSED` directly without `RESOLVED`. | `409 Conflict` (`ERR_HLP_INVALID_TRANSITION`); status unchanged. | `Planned` |
| `TS-HLP-006` | Concurrent assignment conflict | Two supervisors send `POST /assign` with same `If-Match: "1"`. | First succeeds (`200`, `version: 2`); second fails (`412`/`409`). | `Planned` |
| `TS-HLP-007` | Holiday-aware SLA calculation | `P2` ticket submitted Friday `17:30 IST` before `2nd` Saturday & Sunday. | Business minutes pause outside `10:30–18:10`, skip `2nd` Sat & Sun, resume Monday `10:30 IST`. | `Planned` |
| `TS-HLP-008` | SLA pause and resume | Agent transitions to `WAITING_FOR_STUDENT` for `4` business hours; student replies. | `is_paused` toggles cleanly; `resolution_due_at` shifts forward by exact `240` business minutes. | `Planned` |
| `TS-HLP-009` | Escalation trigger & acknowledgement | SLA resolution target breaches on `P2` ticket; `L2` owner acknowledges. | Auto-creates `L2` `TicketEscalation`, transitions to `ESCALATED`, logs ack timestamp. | `Planned` |
| `TS-HLP-010` | Reopening conditions & cap | Student reopens within `7d` (succeeds `1st` & `2nd` time); `3rd` reopen or day-`8` reopen attempted. | `1st`/`2nd` succeed (`REOPENED`); `3rd` and expired-window attempts return `409 Conflict`. | `Planned` |
| `TS-HLP-011` | Duplicate ticket detection | `SYN-STU-1001` submits nearly identical `CAT-HLP-11` ticket `2` hours after first. | System flags `duplicate_ticket_references` (`CANDIDATE`, similarity `>= 0.85`) without silent drop. | `Planned` |
| `TS-HLP-012` | Attachment restrictions & malware block | Upload `.exe` renamed `.pdf` (magic-byte mismatch) and EICAR test signature. | Magic-byte mismatch rejected (`422`); EICAR quarantined (`INFECTED`), download URL blocked (`423`/`403`). | `Planned` |
| `TS-HLP-013` | Internal note & SLA privacy | Agent posts `internal_staff_notes`; `SYN-STU-1001` fetches ticket detail, timeline, and `/internal-notes`. | Detail/timeline omit internal notes & breach flags; `/internal-notes` returns `403`. | `Planned` |
| `TS-HLP-014` | Sensitive-data handoff & secret guard | Student selects `CAT-HLP-06` (Welfare) or pastes 16-digit card pattern. | Card pattern blocked (`400`); `CAT-HLP-06` triggers `MOD-09` `SecureHandoffReference`, purges local body, sends generic `MOD-13` notice. | `Planned` |
| `TS-HLP-015` | Knowledge-base approval & `SoD-HLP-02` | `RL-H07` creates `v1` and attempts self-approval; separate `RL-H08` approves. | Self-approval returns `403`; independent `RL-H08` publishes `v1` cleanly. | `Planned` |
| `TS-HLP-016` | Feedback submission & `k`-anonymity | `5` students submit ratings in `SYN-DEPT-TINY`; `RL-H12` queries metrics. | Duplicate feedback returns `409`; `RL-H12` sees `suppressed_small_n: true` (`n < 10`) with zero `student_id`. | `Planned` |
| `TS-HLP-017` | API schema & catalogue validation | `RL-H04` attempts activating service without `sla_policy_id`. | Rejected (`422`); catalogue remains consistent. | `Planned` |
| `TS-HLP-018` | Audit completeness & hash chain | Execute submit → assign → escalate → resolve; `RL-H11` runs `verify_chain=true`. | All 4 events present in `helpdesk_audit_events`; `chain_valid: true`; simulated row tamper breaks verification. | `Planned` |
| `TS-HLP-019` | Rate limiting & abuse prevention | Synthetic client sends `15` ticket POSTs within `1` minute. | Requests `1`–`10` accepted; `11`–`15` return `429 Too Many Requests` with `Retry-After`. | `Planned` |
| `TS-HLP-020` | Graceful AI degradation (`SUB-AI-01` down) | Simulate `SUB-AI-01` timeout during ticket submission. | Ticket submission succeeds (`201`) via deterministic rule classifier with zero student-facing failure. | `Planned` |

### 26.2 Measurable Acceptance Criteria (`AC-HLP-001`–`AC-HLP-012`)

1. **`AC-HLP-001` (Ownership Purity):** Zero duplicated admission, exam, fee-ledger, attendance, scholarship, hostel, or library master tables inside `helpdesk` schema.
2. **`AC-HLP-002` (Complete Lifecycle Integrity):** 100% of invalid transitions rejected with `409`; 100% of valid transitions logged in `ticket_status_history` and `helpdesk_audit_events`.
3. **`AC-HLP-003` (Zero Internal Note Leakage):** Automated security tests prove `RL-H01` cannot retrieve `internal_staff_notes` via any API endpoint or serialization path.
4. **`AC-HLP-004` (Sensitive Handoff Isolation):** 100% of `sensitive_handoff_required` items create `SecureHandoffReference` and leave zero clinical/credential/forensic payloads in `helpdesk_tickets`.
5. **`AC-HLP-005` (SLA Clock Accuracy):** Business-calendar SLA tests pass within `0` minute drift across weekends, `2nd`/`4th` Saturdays, declared holidays, and multi-pause intervals.
6. **`AC-HLP-006` (SoD Enforcement):** `SoD-HLP-01`–`SoD-HLP-04` verified by negative RBAC tests (`403` on self-approval, auditor mutation, or routine SysAdmin ticket body reads).
7. **`AC-HLP-007` (Multilingual Integrity):** English, Gujarati, and Hindi ticket submissions and KB searches round-trip with 100% UTF-8 fidelity.
8. **`AC-HLP-008` (Attachment Security):** Disallowed MIME types, spoofed extensions, oversized files, and `INFECTED` scans are 100% blocked from storage/download.
9. **`AC-HLP-009` (Explainable Human-in-the-Loop AI):** `SUB-AI-01` outages do not impair core ticket intake; zero high-impact autonomous AI actions occur.
10. **`AC-HLP-010` (Privacy-Safe Analytics):** All `RL-H12`/`MOD-18` exports strip `student_id` and suppress `n < 10` cohorts.
11. **`AC-HLP-011` (Traceability & Validation):** All `100` FRs map to entities, APIs, workflows, and test scenarios; repository validator passes with `0` errors and `0` warnings.
12. **`AC-HLP-012` (Zero Unapproved UI/Policy Invention):** Specification contains zero frontend code/mockups and clearly distinguishes `E1` verified facts from `E4` proposed defaults.

## 27. Deployment and Operational Considerations

1. **Modular Monolith Packaging:** Deployed as an isolated `modules/helpdesk` package inside the MSU DI FastAPI backend with dedicated PostgreSQL schema (`helpdesk`) and Alembic migration namespace.
2. **Background Workers:** Three lightweight idempotent workers: (a) `sla_evaluator_worker` (every `5` min), (b) `outbox_dispatcher_worker` (`MOD-13`/`MOD-19`/`MOD-20`), and (c) `metrics_snapshot_worker` (nightly/monthly aggregation).
3. **Phased Rollout Roadmap:**
   - **Phase 1 (Core Intake & Catalogue):** Schema migrations, `ServiceCatalogueItem`, ticket intake, 13-state lifecycle, `MOD-01` auth.
   - **Phase 2 (Queues, Routing & Communication):** `MOD-08` department queues, assignments, transfers, separated `internal_staff_notes`, `MOD-13` outbox, secure attachments (`MOD-19` scan).
   - **Phase 3 (SLA, Escalation & Knowledge Base):** Business calendars, holiday tables, pause/resume SLA engine, `L0`–`L3` escalation, multilingual KB with `SoD-HLP-02`.
   - **Phase 4 (Secure Handoffs, Feedback, Analytics & AI Assist):** `MOD-09`/`MOD-05`/`MOD-19` handoffs, CSAT feedback, `k`-anonymized `MOD-18` snapshots, optional `SUB-AI-01` advisory classification.
4. **Operational Runbooks:** Dead-letter queue replay for failed `MOD-13` dispatches, malware-quarantine review SOP, and annual holiday calendar upload checklist prior to each academic year.

## 28. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| `RSK-HLP-01` | **Sensitive Data Dumping:** Students paste medical, WGRC, password, or bank details into general enquiry tickets. | High | Critical | Secret-pattern pre-save detector (`FR-HLP-007`), mandatory `sensitive_handoff_required` flows (`WF-HLP-21`), agent-triggered handoff + redaction/purge (`FR-HLP-087`). |
| `RSK-HLP-02` | **Departmental Ticket Ping-Pong:** Unclear ownership causes repeated transfers and missed deadlines. | Medium | High | Strict `ServiceOwnership` mapping (`FR-HLP-019`) + automatic supervisor arbitration after `> 2` transfers (`FR-HLP-049`). |
| `RSK-HLP-03` | **Accidental Internal Note Exposure:** Bug exposes staff-only commentary to students. | Low | Critical | Physically separate `internal_staff_notes` table + dedicated `StudentTicketDetailDTO` serializer (`FR-HLP-081`, `FR-HLP-083`). |
| `RSK-HLP-04` | **Peak Surge Bottlenecks:** Admission or exam deadlines trigger 10x normal ticket spikes. | High | High | Asynchronous outbox workers, KB deflection during intake (`FR-HLP-077`), rate limiting (`FR-HLP-100`), parent-child mass-incident linking (`FR-HLP-053`). |
| `RSK-HLP-05` | **Over-Reliance on AI Classification:** Misclassified multilingual tickets routed to wrong department or mishandled. | Medium | Medium | Deterministic rule fallback (`FR-HLP-036`), advisory-only default, strict prohibition on autonomous high-impact decisions (`FR-HLP-040`). |
| `RSK-HLP-06` | **Unverified Institutional SLA Expectations:** Stakeholders misinterpret proposed SLA examples as official MSU guarantees. | Medium | Medium | Prominent `is_proposed_default` flag in DB and explicit non-official disclaimers in docs (`ORQ-HLP-002`). |

## 29. Open Questions

| ORQ ID | Institutional Open Question | Affected Requirements | Interim Prototype Design Default (`E4`) |
| :--- | :--- | :--- | :--- |
| `ORQ-HLP-001` | What is the exact official mapping of MSUB faculties, central administrative sections, and nodal officers to the `14` service categories? | `FR-HLP-016`, `FR-HLP-019` | Configurable `MOD-08` department ownership tokens (`DEPT_*`). |
| `ORQ-HLP-002` | What official response and resolution SLA targets (if any) will university leadership approve for each priority tier (`P1`–`P4`)? | `FR-HLP-055`, Section 12 | Configurable proposed examples (`2h`/`4h`/`8h`/`16h` first response). |
| `ORQ-HLP-003` | Should `MOD-12` remain strictly student-facing, or enable faculty/staff IT support routing from `MOD-07` (`ORQ-FAC-007`)? | `ASM-HLP-04`, `CAT-HLP-12` | Feature flag `mod12_staff_enabled = false` by default. |
| `ORQ-HLP-004` | How should statutory UGC Student Grievance Redressal Committee (SGRC) and Ombudsperson timelines (`SRC-HLP-003`) integrate with `L3` escalations vs. a dedicated statutory case module? | `FR-HLP-063`, `WF-HLP-21` | `MOD-12` handles intake routing & secure handoff only; statutory adjudication remains external/`MOD-09`. |
| `ORQ-HLP-005` | Should students see individual support agent names or only department/desk labels? | `FR-HLP-022` | Masked to department/desk label by default (`student_visibility_mode`). |
| `ORQ-HLP-006` | What are the institutionally approved auto-closure (`7d`), reopen (`7d`, max `2`), and feedback (`14d`) windows? | `FR-HLP-012`, `FR-HLP-014`, `FR-HLP-030` | Configurable policy parameters with proposed defaults. |
| `ORQ-HLP-007` | Which official university holiday list governs the support `BusinessCalendar`, and do hostel/IT emergencies require a separate `24x7` calendar? | `FR-HLP-056` | Modeled on public MSUB Head Office hours (`Mon–Sat 10:30–18:10`, closed `2nd`/`4th` Sat & Sun [`SRC-HLP-001`]) with optional `24x7` flag. |
| `ORQ-HLP-008` | What retention period (e.g., `3`, `5`, or `7` years) does university records governance mandate for closed student tickets and attachments? | `FR-HLP-099` | Configurable retention jobs (`5` yrs tickets, `7` yrs audit, `3` yrs attachments). |
| `ORQ-HLP-009` | Will alumni and pre-admission applicants authenticate via temporary `MOD-01` guest/applicant identities to access `CAT-HLP-01` and `CAT-HLP-13`? | `FR-HLP-003`, `MOD-01` | Eligibility rules support `APPLICANT`, `ENROLLED`, and `ALUMNI` claims from `MOD-01`. |
| `ORQ-HLP-010` | Which institutional authority approves Gujarati and Hindi Knowledge Base translations before publication? | `FR-HLP-072`, `FR-HLP-074` | `RL-H08` (Knowledge Base Approver) with `SoD-HLP-02`. |
| `ORQ-HLP-011` | Should `SUB-AI-01` AI auto-triage be enabled for low-risk FAQ/general enquiries (`>= 0.92` confidence) or remain 100% advisory in Phase 1? | `FR-HLP-039` | Strictly 100% advisory by default until accuracy benchmarked on university data. |
| `ORQ-HLP-012` | When will `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be harmonized to reflect final `MOD-11` (Library) and `MOD-12` (Student Help Desk) numbering? | `ASM-HLP-05` | Deferred to dedicated documentation maintenance pass; no existing files altered in `MSU-DI-DEV-012`. |

## 30. Research Evidence Register

| Source ID | Title / Issuing Organization | URL | Evidence Class | Access Date | How Used in MOD-12 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `SRC-HLP-001` | **Help Centre — The Maharaja Sayajirao University of Baroda** (Students' Facilitation Centre, Contact & Head Office Working Hours) | `https://msubaroda.ac.in/helpcentre` | `E1` | `2027-01-01` | Verified public existence of MSUB Students' Facilitation Centre, exam forms link, and Head Office working hours (`Mon–Sat 10:30–18:10`, closed `2nd`/`4th` Sat & Sun) used as configurable calendar baseline. |
| `SRC-HLP-002` | **Women's Grievance Redressal, Prevention of Sexual Harassment and Counseling Cell (WGRC) — MSUB** | `https://msubaroda.ac.in/Cells/102` | `E1` | `2027-01-01` | Verified public statutory grievance/counseling cell context motivating strict zero-copy `SecureHandoffReference` boundaries for sensitive cases. |
| `SRC-HLP-003` | **University Grants Commission (Redressal of Grievances of Students) Regulations, 2023** (Notification `F.1-13/2022 (CPP-II)`, April 2023) | `https://www.ugc.gov.in/regulations/UGC_Regulations_Student_Centric` | `E1` | `2027-01-01` | Informed configurable student grievance routing, transparent tracking, and `L3` escalation hooks for Indian higher education. |
| `SRC-HLP-004` | **ISO/IEC 20000-1:2018 — Information Technology — Service Management — Part 1: Service Management System Requirements** (ISO/IEC JTC 1/SC 40) | `https://committee.iso.org/sites/jtc1sc40/home/projects/wg-2/published-wg2/content-left-area/list-of-publications/isoiec-20000-12018.html` | `E1` | `2027-01-01` | Reference architecture for service catalogue, SLA management, incident/request lifecycle, knowledge management, and continual improvement (design reference only; no certification claimed). |
| `SRC-HLP-005` | **OWASP File Upload Cheat Sheet Series** (OWASP Foundation) | `https://cheatsheetseries.owasp.org/cheatsheets/File_Upload_Cheat_Sheet.html` | `E1` | `2027-01-01` | Grounded attachment allowlisting, magic-byte validation, randomized object keys outside webroot, malware scanning, and download headers (`FR-HLP-006`, `FR-HLP-088`–`089`, Section 22). |
| `SRC-HLP-006` | **Digital Personal Data Protection Act, 2023** (MeitY, Government of India) | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `E1` | `2027-01-01` | Grounded data minimization, purpose limitation, retention/anonymization, and notification privacy safeguards (`FR-HLP-085`, `FR-HLP-093`, `FR-HLP-099`). |
| `SRC-HLP-007` | **MSU DI Repository — Foundation `v1.0.0` & Modules `MOD-02`–`MOD-11`** (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `E4` | `2027-01-01` | Authoritative ecosystem baseline for module IDs, RBAC conventions, API versioning, `ORQ-FAC-007`, and validator compliance. |

## 31. Traceability Matrix

| Functional Domain | Requirement IDs | Primary Entities | API Endpoints | Workflows | Test Scenarios |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **A. Student Request Management** | `FR-HLP-001`–`FR-HLP-014` | `HelpdeskTicket`, `TicketAttachmentReference`, `TicketFeedback` | `#1`–`#5`, `#7`–`#9`, `#13`, `#17`, `#37` | `WF-HLP-01`, `02`, `11`, `15`, `16`, `20` | `TS-HLP-001`, `002`, `003`, `010`, `012`, `016` |
| **B. Service Catalogue Management** | `FR-HLP-015`–`FR-HLP-024` | `TicketCategory`, `TicketSubcategory`, `ServiceCatalogueItem`, `ServiceOwnership` | `#29`–`#32` | `WF-HLP-06` | `TS-HLP-001`, `017`, `018` |
| **C. Ticket Lifecycle Management** | `FR-HLP-025`–`FR-HLP-034` | `HelpdeskTicket`, `TicketStatusHistory` | `#5`–`#9` | `WF-HLP-03`, `14`, `15`, `16` | `TS-HLP-005`, `006`, `010` |
| **D. Intelligent Classification & AI** | `FR-HLP-035`–`FR-HLP-043` | `TicketClassificationProposal`, `DuplicateTicketReference`, `TicketRelation` | `#10`–`#12` | `WF-HLP-04`, `05`, `24` | `TS-HLP-011`, `014`, `020` |
| **E. Departmental Assignment & Routing** | `FR-HLP-044`–`FR-HLP-053` | `DepartmentServiceQueue`, `SupportAgent`, `TicketAssignment`, `TicketRelation` | `#19`–`#23` | `WF-HLP-06`–`09` | `TS-HLP-004`, `006`, `009` |
| **F. Priority & SLA Management** | `FR-HLP-054`–`FR-HLP-062` | `SLAPolicy`, `SLAInstance`, `BusinessCalendar`, `SupportHolidayCalendar`, `TicketPriorityHistory` | `#24`, `#25`, `#32` | `WF-HLP-10`, `11`, `13` | `TS-HLP-007`, `008`, `009` |
| **G. Escalation Management** | `FR-HLP-063`–`FR-HLP-070` | `TicketEscalation`, `EscalationPolicy` | `#26`–`#28` | `WF-HLP-12`, `13` | `TS-HLP-009`, `018` |
| **H. Knowledge Base & FAQ** | `FR-HLP-071`–`FR-HLP-080` | `KnowledgeBaseCategory`, `KnowledgeBaseArticle`, `KnowledgeBaseVersion`, `ArticleFeedback` | `#33`–`#36` | `WF-HLP-17`–`19` | `TS-HLP-013`, `015` |
| **I. Communication & Secure Handoff** | `FR-HLP-081`–`FR-HLP-090` | `TicketComment`, `InternalStaffNote`, `TicketAttachmentReference`, `SecureHandoffReference` | `#13`–`#18`, `#39`, `#40` | `WF-HLP-10`, `11`, `21`–`23` | `TS-HLP-012`, `013`, `014` |
| **J. Feedback, Analytics & Audit** | `FR-HLP-091`–`FR-HLP-100` | `TicketFeedback`, `ServiceFeedback`, `ServiceMetricSnapshot`, `HelpdeskAuditEvent`, `TicketTag` | `#37`, `#38`, `#41`, `#42` | `WF-HLP-20`, `25` | `TS-HLP-016`, `018`, `019` |

## 32. Future Enhancements

1. **Conversational Self-Service Intake (`SUB-AI-01`):** Guided multilingual (`EN`/`GU`/`HI`) conversational intake assistant that resolves routine FAQs from published KB articles and pre-populates structured ticket drafts for student confirmation.
2. **Proactive Outage & Deadline Broadcast Banners (`MOD-13`):** Automatic intake-time notices linked to parent incident tickets during exam form or fee-gateway maintenance windows to deflect duplicate tickets.
3. **Omnichannel Ticket Ingestion Adapters:** Optional verified email-to-ticket and campus kiosk intake adapters feeding the exact same `/api/v1/helpdesk/tickets` validation and RBAC pipeline.
4. **Expanded Staff IT Service Desk (`ORQ-FAC-007`):** Controlled activation of `mod12_staff_enabled` with isolated staff service catalogue items and separate `MOD-07`/`MOD-17` queues if formally approved.
5. **Experience Level Agreements (XLAs):** Combining quantitative SLA metrics with longitudinal student satisfaction and first-contact resolution (FCR) trends inside `MOD-18`.

## 33. Glossary

| Term | Definition |
| :--- | :--- |
| **Business Calendar** | Configurable schedule of institutional working days, working hours, and excluded holidays used to calculate elapsed SLA minutes. |
| **CSAT (Customer Satisfaction)** | Student post-resolution satisfaction score (`1`–`5`) captured in `ticket_feedback` and reported strictly in anonymized aggregate form (`k >= 10`). |
| **Department Service Queue** | Operational inbox bound to a `MOD-08` department or central desk where classified tickets await agent assignment. |
| **Evidence Class (`E1`–`E4`)** | MSU DI epistemic classification: `E1` Official primary source, `E2` Reliable secondary source, `E3` Incomplete public evidence, `E4` Proposed design/assumption. |
| **Internal Staff Note** | Staff-only collaboration record stored in `internal_staff_notes`, structurally isolated from student-facing APIs and DTOs. |
| **k-Anonymity Suppression** | Privacy safeguard suppressing aggregate analytics slices with fewer than `k = 10` records to prevent re-identification of individual students. |
| **MOD-12** | MSU DI Module 12 — Student Help Desk Management. |
| **Secure Handoff Reference** | Opaque auditable reference token (`SecureHandoffReference`) used to transfer sensitive cases to `MOD-09`, `MOD-05`, or `MOD-19` without storing confidential payloads in generic helpdesk tickets. |
| **Service Catalogue** | Versioned registry of university support services defining eligibility, required fields, owning department/module, SLA policy, and escalation path. |
| **SLA (Service Level Agreement)** | Configurable response and resolution time targets monitored per ticket via `SLAInstance`. |
| **SoD (Segregation of Duties)** | Governance control preventing a single individual from holding conflicting operational/approval privileges (e.g., authoring and approving the same KB version). |
| **Transactional Outbox** | Database-backed event table written inside the same ACID transaction as domain state changes to guarantee reliable asynchronous delivery to `MOD-13`/`MOD-19`/`MOD-20`. |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/helpdesk/knowledge-base` -> `/api/v1/helpdesk/knowledge-base` (5 occurrences); COR-03: `/api/v1/helpdesk/service-catalogue` -> `/api/v1/helpdesk/service-catalogue` (5 occurrences); COR-03: `/api/v1/helpdesk/handoffs` -> `/api/v1/helpdesk/handoffs` (3 occurrences); COR-04: Realigned `15` AI Assistant references from `SUB-AI-01` -> `SUB-AI-01`) without altering unrelated functional requirements.
