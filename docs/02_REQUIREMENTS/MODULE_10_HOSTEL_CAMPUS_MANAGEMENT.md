# MOD-10: Hostel & Campus Management — Software Requirements Specification (SRS)

## 1. Document Control

| Field | Value |
|---|---|
| **Document ID** | `MSU-DI-SRS-MOD-10` |
| **Development ID** | `MSU-DI-DEV-010` |
| **Module Name** | `MOD-10 — Hostel & Campus Management` |
| **Project** | `MSU DI — MSU DIGITAL INFRASTRUCTURE` (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`) |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Developer & Project Owner** | Divyesh Bambhaniya |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Status** | Independent Research, Planning & Prototype Development (Documentation Only — Not Officially Endorsed) |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md` |
| **PostgreSQL Schema** | `campus` (planned logical schema; zero live university DB access) |
| **Primary Dependencies** | `MOD-01`, `MOD-02`, `MOD-03`, `MOD-05`, `MOD-06`, `MOD-07`, `MOD-08`, `MOD-09`, `MOD-13`, `MOD-17`, `MOD-18`, `MOD-19` |

### Mandatory Repository Inspection Summary

Before authoring `MOD-10`, the `MSU DI` repository (`main` branch) was inspected across Foundation documentation (`docs/01_PROJECT_FOUNDATION/*`), System Requirements (`MASTER_SRS.md`, `USER_ROLES.md`), Architecture & Security specs (`API_ARCHITECTURE.md`, `DATA_CLASSIFICATION.md`, `SECURITY_ARCHITECTURE.md`), `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (`WP-001`), and Modules `MOD-02` through `MOD-09`. Verified architectural contracts preserved without modifying any existing files:

- **`MOD-05` Financial Boundary (`MODULE_05_FEE_FINANCIAL_MANAGEMENT.md`):** `MOD-05` accepts signed `fee_demands` from `MOD-10` (`FR-FIN-005`, `FR-FIN-013`) covering hostel admission fees, refundable hall deposits, and late fees, emits signed payment confirmation webhooks (`FR-FIN-024`), and processes vacate deposit refunds under Maker-Checker control (`FR-FIN-047`). `MOD-10` never posts accounting ledger entries or collects payments directly.
- **`MOD-08` & `MOD-03` Boundaries:** `MOD-08` owns canonical `org_unit_id` records and explicitly leaves shared facility booking outside `MOD-08` (`ORQ-DEPT-009`), which `MOD-10` fulfills cleanly; `MOD-03` owns academic timetables, consumed read-only by `MOD-10` to prevent reservation conflicts.
- **`MOD-09` Welfare Boundary:** `MOD-09` owns scholarship/welfare decisions and `Tier 4` confidential student welfare cases; `MOD-10` consumes optional authorized priority/waiver flags and redirects sensitive welfare grievances to `MOD-09`.
- **Non-Fabrication Commitment:** Zero actual MSUB hostel names, room counts, capacities, fee schedules, visitor rules, or campus building inventories are fabricated in this specification.

---

## 2. Executive Summary

`MOD-10 — Hostel & Campus Management` specifies an enterprise-grade, configurable digital foundation for university student accommodation and campus facility operations within **MSU DI**.

The module unifies three tightly coordinated operational domains under one auditable architecture: (1) **Hostel Management**—covering configurable hostel master records, building/block/floor/room/bed inventory, accommodation applications, conflict-free bed allocation, check-in/check-out, room transfers, renewals, emergency relocations, and scoped hostel administration; (2) **Campus Facility & Maintenance Management**—covering a canonical campus/building/facility directory, preventive and corrective maintenance workflows, and conflict-free shared space reservations synchronized read-only with `MOD-03` academic timetables; and (3) **Operational Service & Visitor Coordination**—covering opt-in, data-minimized visitor registration (strictly excluding biometric or covert surveillance), operational complaints, SLA escalations, and tamper-evident audit trails.

Every bed allocation and space reservation is protected by strict transactional concurrency controls (`SELECT ... FOR UPDATE` and database-level uniqueness/exclusion constraints), strict cross-hostel isolation (`TS-HCM-017`), and strict financial separation from `MOD-05`.

---

## 3. Purpose and Objectives

1. **Configurable Spatial & Accommodation Hierarchy:** Model campuses, locations, buildings, blocks, floors, hostels, rooms, beds, and shared facilities as configurable, effective-dated records rather than hardcoded institutional inventories.
2. **Conflict-Free Capacity & Allocation Integrity:** Guarantee zero double bed assignments, zero over-capacity rooms, zero allocations to inactive or maintenance-locked rooms, and fair separation between automated eligibility screening and authorized allocation approval.
3. **End-to-End Occupancy & Lifecycle Auditability:** Track every stay from application and `MOD-05` fee clearance through check-in, condition inspection, transfers, renewals, emergency relocations, and check-out with immutable historical preservation.
4. **Integrated Maintenance & Shared Space Operations:** Manage preventive and corrective infrastructure maintenance with independent closure verification, alongside conflict-free shared campus facility reservations.
5. **Privacy-Respecting Operations:** Protect resident and visitor personal data under DPDP data-minimization principles, enforcing strict cross-hostel isolation and explicitly prohibiting invasive student tracking or covert surveillance.

---

## 4. Scope

`MOD-10` owns **21 core operational responsibilities**:

1. Hostel master data (`Hostel`, `HostelProfile`).
2. Hostel building, block, and floor mappings (`Building`, `BuildingBlock`, `Floor`).
3. Room, bed, and standard room-asset inventory (`Room`, `Bed`, `RoomAssetInventory`).
4. Hostel application, verification, and waiting-list workflows (`HostelApplication`, `ApplicationStatusHistory`, `AllocationReview`, `WaitlistEntry`).
5. Authorized accommodation allocation and bed assignment records (`AccommodationAllocation`, `BedAssignment`).
6. Real-time and historical occupancy tracking (`OccupancyRecord`).
7. Check-in, check-out, and itemized room condition inspections (`CheckInRecord`, `CheckOutRecord`, `RoomConditionInspection`).
8. Intra-hostel and inter-hostel room transfer and renewal workflows (`RoomTransferRequest`, `AccommodationRenewal`, `EmergencyRelocationRecord`).
9. Scoped hostel administration, warden assignments, and notices (`HostelAdministratorAssignment`, `HostelNotice`).
10. Shared hostel facility records (`Facility`, `FacilityCategory`).
11. Campus and location directory (`Campus`, `CampusLocation`).
12. Campus building and facility master records and status history (`FacilityStatusHistory`).
13. Real-time facility availability computation (merging reservations, closures, and read-only `MOD-03` timetable blocks).
14. Corrective and preventive maintenance lifecycles (`HostelMaintenanceRequest`, `MaintenanceAssignment`, `MaintenanceActivity`, `MaintenanceSchedule`).
15. Non-maintenance campus and hostel operational service requests (`CampusServiceRequest`).
16. Conflict-free shared facility reservation approval workflows (`FacilityReservation`).
17. Opt-in, institutionally authorized visitor registration records (`VisitorRegistration`).
18. Hostel and campus operational complaints and resolution tracking (`HostelComplaint`, `ComplaintResolution`).
19. Infrastructure issue escalation and emergency relocation coordination.
20. Scoped operational reporting and anonymized KPI feeds (`RPT-HCM-01`–`RPT-HCM-13`).
21. Tamper-evident, hash-chained hostel and campus audit history (`CampusAuditEvent`).

---

## 5. Out-of-Scope

| Excluded Capability | Authoritative Owner | Boundary Rationale |
|---|---|---|
| Hostel fee structures, invoicing, payment collection, refundable deposit accounting, mess-contractor ledgers, maintenance vendor payments | `MOD-05` (Fee & Financial Management) | `MOD-10` emits signed fee demands and vacate-refund triggers; `MOD-05` owns all official financial transactions and reconciliation. |
| Authentication, SSO, MFA, identity lifecycle, encrypted blob storage | `MOD-01` (Core Platform & Identity) | Consumed by `MOD-10` via standard OAuth2/OIDC and storage APIs. |
| Admission applications, merit lists, applicant master records | `MOD-02` (Admission Management) | Consumed read-only by `MOD-10` during hostel intake verification. |
| Academic programmes, student enrolment master data, academic timetables | `MOD-03` (Academic Management) | `MOD-10` consumes read-only enrolment status and timetable blocks; never modifies timetables. |
| Scholarship eligibility, fee-waiver approval, `Tier 4` confidential welfare/counselling cases | `MOD-09` (Scholarship & Student Welfare) | `MOD-10` consumes optional authorized priority/waiver flags and redirects confidential welfare grievances to `MOD-09`. |
| Faculty/department hierarchy and HOD/Dean master records | `MOD-08` (Department Management) | Consumed read-only for facility ownership and departmental review scoping. |
| Notification delivery gateways (Email, SMS, Push) | `MOD-13` (Notifications) | `MOD-10` emits structured events; `MOD-13` manages delivery. |
| Central institutional governance, statutory ordinances, disciplinary rustication | `MOD-17` (Central Administration & Governance) | `MOD-10` references `MOD-17` authorities and escalations. |
| University-wide BI dashboards and executive analytics | `MOD-18` (University Analytics) | `MOD-10` publishes anonymized aggregates; `MOD-18` owns enterprise BI. |
| Physical access-control hardware, biometric turnstiles, CCTV/facial recognition, continuous student GPS tracking | Explicitly Excluded (Privacy & Scope Boundary) | Strictly prohibited per Sections 9, 10, and 12. |
| UI mockups, dashboards, themes, HTML/CSS/React/Next.js frontend code | Deferred (Owner UI Phase) | Strictly excluded per Section 26 UI boundary. |

---

## 6. Terminology

| Term | Definition in `MOD-10` Context |
|---|---|
| **Configurable Spatial Hierarchy** | Multi-level parent-child structure (`Campus -> Building -> Block -> Floor -> Room -> Bed`) stored as effective-dated master data. |
| **Bed Assignment (`BedAssignment`)** | Time-bounded atomic reservation or occupancy link between one student and one `Bed`, enforced by partial unique constraints. |
| **Maintenance Lock (`MAINTENANCE_LOCKED`)** | Operational lock on a `Room`, `Bed`, or `Facility` preventing any allocation or reservation while safety/repair work is active. |
| **Cross-Hostel Isolation** | Strict ABAC enforcement restricting Hostel Administrators (`RL-H02`) and Wardens (`RL-H03`) exclusively to their explicitly assigned `hostel_id` records. |
| **Shared Resource Reservation** | Time-interval booking (`FacilityReservation`) on a shared campus space protected by non-overlap constraints and read-only `MOD-03` timetable checks. |
| **Opt-In Visitor Registration** | Data-minimized, time-retained visitor log enabled strictly per location where institutionally authorized, with zero biometric or surveillance ingestion. |

---

## 7. Stakeholders and Roles

### 7.1 Role Definitions (`RL-H01`–`RL-H11`)

| Role ID | Role Name | Scope | MFA Required | Core Responsibilities | Explicit Prohibitions |
|---|---|---|---|---|---|
| `RL-H01` | **Student** | Self-Owned Records Only | Optional | Apply/track/withdraw hostel applications, accept offers, request transfers/renewals, report maintenance/complaints, register authorized visits (own). | Cannot view other students' allocations, occupancy rosters, or visitor logs. |
| `RL-H02` | **Hostel Administrator** | Assigned Hostel(s) Only | Required | Manage assigned hostel profiles, room/bed inventory, notices, operational settings, and hostel-scoped operational reports. | **No automatic university-wide authority**; cannot read/write unassigned hostels (`TS-HCM-017`) or post `MOD-05` payments. |
| `RL-H03` | **Hostel Warden / Authorized Hostel Officer** | Assigned Hostel(s) Only | Required | Execute check-in/check-out, room inspections, intra-hostel transfers, emergency relocations, visitor approvals, complaint handling, maintenance verification. | Cannot execute inter-hostel transfers (`403`) or access other hostels' resident rosters. |
| `RL-H04` | **Accommodation Allocation Officer** | Assigned Intake / Hostel Scope | Required | Verify hostel applications, manage waiting lists, propose bed allocations, approve allocations within delegated scope, process renewals. | Cannot verify own/related applications (`SoD-HCM-03`) or override active `MAINTENANCE_LOCKED` rooms. |
| `RL-H05` | **Campus Facility Administrator** | Assigned Campus / Facilities | Required | Manage campus/building/facility directory, configure shared spaces, approve/cancel reservations, manage facility closures and preventive schedules. | Cannot allocate hostel beds or view resident accommodation PII. |
| `RL-H06` | **Maintenance Officer** | Assigned Maintenance Queue | Required | Validate and prioritize maintenance tickets, assign internal/external providers, apply maintenance locks, verify repairs, monitor SLA escalations. | Cannot allocate hostel beds or access restricted visitor logs. |
| `RL-H07` | **Maintenance Service Provider** | Explicitly Assigned Tickets Only | Required | View assigned maintenance tickets, log site inspections, parts references, and `WORK_COMPLETED` updates. | **Cannot self-close/verify own repair (`SoD-HCM-02`)**; zero visibility into student rosters or unrelated tickets. |
| `RL-H08` | **Department-Level Authorized User** | Active `MOD-08` Department Scope | Required | Provide optional departmental verification endorsement, submit shared facility reservations, register departmental visitors, report building defects. | Cannot allocate hostel beds or approve central campus facility closures. |
| `RL-H09` | **Central University Administrator** | Institutional Governance Scope (`MOD-17`) | **Mandatory Step-Up** | Activate/close/archive hostels, assign/revoke wardens, approve inter-hostel transfers, authorize visitor-module enablement, adjudicate escalated complaints. | Cannot directly post `MOD-05` financial transactions or alter immutable audit logs. |
| `RL-H10` | **Authorized Auditor** | Read-Only Global Audit Scope | Required | Inspect immutable occupancy history, allocation trails, maintenance logs, operational status history, and hash-chained `CampusAuditEvent` records. | Strictly read-only; zero create, update, allocate, approve, or delete rights. |
| `RL-H11` | **System Administrator** | Infrastructure & Technical Ops Only | **Mandatory Step-Up** | Manage service health, scheduled purge/retention jobs, backups, and integration credentials. | **Explicitly prohibited (`SoD-HCM-04`)** from allocating rooms, approving reservations, or reading restricted visitor/resident PII. |

### 7.2 Detailed RBAC Permission Matrix

Legend: `Y` Permitted (within scope), `S` Self/Assigned Only, `A` Approve/Decide (scoped), `X` Prohibited.

| Role | Read | Create | Update | Submit | Assign | Approve | Close | Cancel | Export | Audit Access |
|---|---|---|---|---|---|---|---|---|---|---|
| `RL-H01` Student | `S` | `S` (App/Req) | `S` (Draft) | `S` | `X` | `X` | `X` | `S` (Own) | `X` | `X` |
| `RL-H02` Hostel Admin | `S` (Hostel) | `S` (Inv/Notice) | `S` (Profile) | `X` | `S` (Queue) | `X` | `S` (Complaint) | `S` (Notice) | `S` (Hostel) | `S` (Hostel) |
| `RL-H03` Hostel Warden | `S` (Hostel) | `S` (Check-in/Out) | `S` (Room/Occ) | `S` (Maint) | `S` (Complaint) | `A` (Intra/Visit) | `S` (Maint/Comp) | `S` (Alloc) | `S` (Hostel) | `S` (Hostel) |
| `RL-H04` Allocation Officer | `S` (Intake) | `S` (Alloc/WL) | `S` (Review) | `X` | `S` (Bed Prop) | `A` (Alloc/Ren) | `X` | `S` (Alloc) | `S` (Intake) | `S` (Intake) |
| `RL-H05` Campus Facility Admin | `Y` (Campus) | `Y` (Facility) | `Y` (Facility) | `S` (Maint) | `S` (Service) | `A` (Reserve/Close) | `S` (Service) | `S` (Reserve) | `S` (Campus) | `S` (Campus) |
| `RL-H06` Maintenance Officer | `S` (Maint) | `S` (Maint/Sched) | `S` (Ticket) | `X` | `Y` (Tech/SP) | `A` (Repair Verify) | `S` (Ticket) | `S` (Ticket) | `S` (Maint) | `S` (Maint) |
| `RL-H07` Service Provider | `S` (Assigned) | `S` (Activity) | `S` (Progress) | `X` | `X` | `X` | **`X`** | `X` | `X` | `X` |
| `RL-H08` Dept Authorized User | `S` (Dept/Pub) | `S` (Reserve/Visit) | `S` (Own Req) | `S` | `X` | `S` (Dept Endorse) | `X` | `S` (Own) | `X` | `X` |
| `RL-H09` Central Univ Admin | `Y` | `Y` | `Y` | `X` | `Y` (Wardens) | `A` (Inter/Hostel) | `Y` (Esc Comp) | `Y` | `Y` (Audited) | `Y` (Ops) |
| `RL-H10` Authorized Auditor | `Y` (RO) | `X` | `X` | `X` | `X` | `X` | `X` | `X` | `Y` (Audited) | `Y` (Global) |
| `RL-H11` System Admin | `X` (PII) | `X` (Biz) | `X` (Biz) | `X` | `X` | **`X`** | `X` | `X` | `X` | `Y` (Tech) |

### 7.3 Mandatory Separation of Duties (SoD) Rules

- **`SoD-HCM-01` (Allocation Integrity):** High-value exceptions and inter-hostel transfers require independent `RL-H09` approval separate from the initiating hostel officer.
- **`SoD-HCM-02` (Maintenance Repair–Verification Separation):** A `Maintenance Service Provider` (`RL-H07`) or technician who logs `WORK_COMPLETED` cannot verify and close their own maintenance ticket (`RL-H03` or supervising `RL-H06` must verify).
- **`SoD-HCM-03` (Self-Allocation Prohibition):** No officer (`RL-H03`, `RL-H04`, `RL-H09`) may verify, allocate, or approve an accommodation or transfer record belonging to themselves or a declared related party.
- **`SoD-HCM-04` (System Admin Non-Operational Guardrail):** `RL-H11` is technically barred from allocating beds, approving facility bookings, or reading encrypted resident/visitor PII.

---

## 8. Hostel and Campus Architecture

`MOD-10` operates as an isolated modular service domain (`campus` PostgreSQL schema) within the MSU DI Python/FastAPI modular monolith, integrating cleanly with upstream identity/academic/org modules and downstream financial, notification, analytics, and security services.

```mermaid
flowchart TD
    UNI["University"] --> CMP["Campus & Location Directory"]
    CMP --> HST["Hostels (Blocks -> Floors -> Rooms -> Beds)"]
    CMP --> FAC["Campus Buildings & Shared Facilities"]
    MOD02["MOD-02 Admission (Read)"] --> APP["MOD-10 Application, Allocation & Occupancy Engine"]
    MOD03["MOD-03 Enrolment & Timetable (Read)"] --> APP
    MOD03 --> RES["MOD-10 Shared Facility Reservation Engine"]
    MOD08["MOD-08 Department Org (Read)"] --> RES
    MOD09["MOD-09 Priority / Waiver Ref (Read)"] --> APP
    HST --> APP
    FAC --> RES
    HST --> MNT["MOD-10 Maintenance & Complaint Engine"]
    FAC --> MNT
    APP -->|"Signed Fee Demand & Vacate Refund Ref"| MOD05["MOD-05 Fee & Financial Ledger (Owner)"]
    MOD05 -->|"Signed Payment Clearance Webhook"| APP
    APP --> MOD13["MOD-13 Notifications"]
    MNT --> MOD13
    APP -->|"Anonymized KPIs"| MOD18["MOD-18 Analytics"]
    APP --> MOD19["MOD-19 Immutable Audit & Security"]
```

---

## 9. Organizational Structure Model

The conceptual spatial model (`E4` — configurable architecture, not a verified MSUB building inventory) organizes physical infrastructure as:

- **`University`** -> **`Campus`** (`campus_id`, `campus_code`, `effective_from`)
  - **`Hostel`** (`hostel_id`, `hostel_category`) -> **`Building / BuildingBlock`** -> **`Floor`** (`has_lift_access`, `has_ramp_access`) -> **`Room`** (`max_bed_capacity`) -> **`Bed`** (`status`) + **Shared Hostel Facilities**
  - **`CampusLocation`** & **`Building`** (Academic Buildings, Administrative Buildings, Libraries, Laboratories, Sports Facilities, Auditoriums, Shared Campus Resources) -> **`Facility`** (`capacity`, `owner_org_unit_ref`, `is_reservable`)

Every level carries unique immutable IDs, effective dates (`effective_from`/`effective_to`), operational status (`FacilityStatusHistory`), capacity references, and accessibility metadata so reorganizations or renovations never corrupt historical occupancy or maintenance records.

---

## 10. Hostel Master Management

`MOD-10` supports full hostel lifecycle management (`DRAFT -> ACTIVE -> UNDER_RENOVATION / TEMPORARILY_CLOSED -> ARCHIVED`) with versioned `HostelProfile` records (`FR-HCM-001`–`FR-HCM-009`). Hostels cannot activate without verified bed inventory and an assigned administrator (`RL-H03`), and cannot close or archive while active occupants remain unless linked to an authorized `EmergencyRelocationRecord` (`WF-HCM-23`).

---

## 11. Building and Room Inventory

Buildings, blocks, floors, rooms, and beds are registered hierarchically (`FR-HCM-010`–`FR-HCM-018`). Every `Room` declares a positive integer `max_bed_capacity` and optional `RoomAssetInventory` baseline. The database and API strictly block registering more active `Bed` rows than `Room.max_bed_capacity`, and `MAINTENANCE_LOCKED` or `INACTIVE`/`CLOSED` rooms are excluded from real-time bed availability queries.

---

## 12. Hostel Application

Students initiate session-bound `HostelApplication` drafts (`FR-HCM-019`–`FR-HCM-027`) with optimistic concurrency (`ETag` / `If-Match`) and `Idempotency-Key` submission protection. Upon submission, `MOD-10` validates identity and active admission/enrolment read-only against `MOD-02` and `MOD-03`, routes incomplete submissions to `ADDITIONAL_INFO_REQUIRED` with a configurable cure window, and places verified overflow applicants onto a deterministic `WaitlistEntry` queue.

---

## 13. Eligibility and Allocation

### 13.1 Accommodation Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Initiate Application (RL-H01)
    DRAFT --> SUBMITTED: Submit (Window Open)
    DRAFT --> WITHDRAWN: Student Withdraws
    SUBMITTED --> ADDITIONAL_INFO_REQUIRED: Incomplete / Clarification
    ADDITIONAL_INFO_REQUIRED --> SUBMITTED: Student Resubmits
    SUBMITTED --> ELIGIBILITY_SCREENING: MOD-02/03 Verified
    ELIGIBILITY_SCREENING --> UNDER_VERIFICATION: Eligible / Manual Review
    ELIGIBILITY_SCREENING --> REJECTED: Ineligible
    UNDER_VERIFICATION --> VERIFIED: RL-H04 Verified
    VERIFIED --> WAITLISTED: No Available Bed
    WAITLISTED --> OFFERED: Vacancy Promoted & Approved
    VERIFIED --> OFFERED: Authorized Allocation + Bed Reserved
    OFFERED --> ACCEPTED_PENDING_FEE: Student Accepts
    OFFERED --> CANCELLED: Offer Expired / Revoked
    ACCEPTED_PENDING_FEE --> CONFIRMED_FOR_CHECKIN: MOD-05 Fee Cleared
    ACCEPTED_PENDING_FEE --> CANCELLED: Fee Window Expired
    CONFIRMED_FOR_CHECKIN --> ACTIVE_OCCUPANCY: RL-H03 Check-In
    ACTIVE_OCCUPANCY --> ACTIVE_OCCUPANCY: Intra/Inter Transfer or Renewal
    ACTIVE_OCCUPANCY --> ACTIVE_OCCUPANCY: Emergency Relocation
    ACTIVE_OCCUPANCY --> CHECKED_OUT: RL-H03 Check-Out + MOD-05 Refund Ref
    CHECKED_OUT --> [*]
    REJECTED --> [*]
    CANCELLED --> [*]
    WITHDRAWN --> [*]
```

Automated eligibility screening (`FR-HCM-022`) is strictly advisory and explainable; final room/bed allocation requires authorized officer approval (`FR-HCM-029`).

---

## 14. Room and Bed Management

To prevent double allocations, capacity breaches, and race conditions under peak intake concurrency (`TS-HCM-004`, `TS-HCM-012`):

1. **Pessimistic Row Locking:** Allocation, transfer, and emergency relocation transactions acquire `SELECT ... FOR UPDATE` locks on the target `Bed` and `Room` rows in deterministic UUID order (preventing deadlocks).
2. **Database Partial Unique Constraint:** `BedAssignment` enforces a partial unique index `UNIQUE(bed_id) WHERE status IN ('RESERVED', 'OCCUPIED')`, making double bed assignment structurally impossible even across parallel workers.
3. **Active Room & Maintenance Gate:** Allocation transactions assert `Room.status = 'ACTIVE'` and `Bed.status = 'AVAILABLE'`, rejecting `INACTIVE`, `CLOSED`, or `MAINTENANCE_LOCKED` targets (`409`/`422`).
4. **Student Single-Occupancy Invariant:** `OccupancyRecord` enforces `UNIQUE(student_identity_ref) WHERE status = 'ACTIVE'`, preventing conflicting overlapping occupancy periods.

---

## 15. Check-in and Check-out

```mermaid
sequenceDiagram
    participant ALLOC as RL-H04 / RL-H09 Allocator
    participant MOD10 as MOD-10 Hostel Service
    participant MOD05 as MOD-05 Fee & Financial Service
    participant WDN as RL-H03 Hostel Warden
    participant MOD13 as MOD-13 Notifications

    ALLOC->>MOD10: POST /allocations (Bed Lock FOR UPDATE)
    MOD10->>MOD05: POST /api/v1/finance/demands (Hostel Fee + Refundable Deposit, Idempotency-Key)
    MOD05-->>MOD10: 201 Created (mod05_fee_demand_id)
    MOD10->>MOD13: Notify Student (Allocation Offer + Payment Window)
    MOD05->>MOD10: POST /allocations/{id}/fee-sync (Signed Webhook: PAID)
    MOD10->>MOD10: Transition Allocation -> CONFIRMED_FOR_CHECKIN
    WDN->>MOD10: POST /occupancies/check-in (Room Condition Inspection)
    MOD10->>MOD10: Create CheckInRecord + OccupancyRecord; Bed -> OCCUPIED
    Note over WDN,MOD10: End of Academic Term / Vacate
    WDN->>MOD10: POST /occupancies/{id}/check-out (Final Inspection + Asset Return)
    MOD10->>MOD10: Close Occupancy; Bed -> AVAILABLE
    MOD10->>MOD05: Emit hostel.vacated (Refundable Deposit Trigger Ref)
    MOD10->>MOD13: Send Check-Out Confirmation to Student
```

---

## 16. Occupancy Management

`OccupancyRecord` tracks active and historical stays (`FR-HCM-037`–`FR-HCM-045`) without invasive tracking or continuous student surveillance. Transfers (`WF-HCM-14`), emergency relocations (`WF-HCM-23`), and renewals (`WF-HCM-15`) close prior `BedAssignment` timestamps cleanly and append new effective-dated rows so complete occupancy lineage is permanently preserved (`TS-HCM-010`).

---

## 17. Hostel Administration

Hostel wardens (`RL-H03`) and administrators (`RL-H02`) are bound to specific hostels via effective-dated `HostelAdministratorAssignment` records (`FR-HCM-046`, `FR-HCM-047`). All hostel rosters, notices (`HostelNotice`), operational settings, and service requests enforce strict cross-hostel isolation (`FR-HCM-054`, `TS-HCM-017`). Mess contractor billing remains strictly outside `MOD-10` (`FR-HCM-051`).

---

## 18. Hostel Facilities

Shared hostel amenities (water supply, electricity, lighting, plumbing, internet infrastructure, common rooms, furniture, elevators, fire-safety equipment, sanitation, accessibility ramps—generic configurable categories, not verified MSUB inventories) are linked to parent `Hostel` and `Building` records (`FR-HCM-008`) to support safety inspections (`FR-HCM-053`) and preventive/corrective maintenance tracking.

---

## 19. Maintenance Management

Maintenance issues follow a strict nine-stage lifecycle (`REPORTED -> VALIDATED -> ASSIGNED -> INSPECTED -> IN_REPAIR -> WORK_COMPLETED -> VERIFIED -> CLOSED -> AUDIT_HISTORY`, plus `REOPENED` and `ESCALATED` paths; `FR-HCM-055`–`FR-HCM-063`). Critical features include:

- Configurable priority SLA targets (`CRITICAL_SAFETY`, `HIGH`, `MEDIUM`, `LOW`) with automated escalation (`FR-HCM-062`).
- Least-privilege external `Maintenance Service Provider` (`RL-H07`) scoping with `SoD-HCM-02` blocking self-verification/closure.
- Recurring preventive `MaintenanceSchedule` plans (`FR-HCM-061`) for safety-critical infrastructure.
- Strict exclusion of physical security/surveillance hardware control.

---

## 20. Campus Facility Management

`MOD-10` maintains the canonical university `Campus`, `CampusLocation`, `Building`, and `Facility` directory (`FR-HCM-064`–`FR-HCM-072`), covering seminar halls, conference rooms, auditoriums, sports facilities, laboratories, and multipurpose rooms. Facility closures (`CLOSED_MAINTENANCE` / `CLOSED_EMERGENCY`) immediately block new reservations and alert impacted holders via `MOD-13` (`TS-HCM-016`).

---

## 21. Shared Resource Reservation

Shared space reservations (`FacilityReservation`, `FR-HCM-066`–`FR-HCM-068`) enforce two-layer conflict prevention:

1. **Read-Only `MOD-03` Academic Overlay:** Availability queries merge confirmed `FacilityReservation` slots, active `FacilityStatusHistory` closures, and read-only `MOD-03` academic timetable blocks without duplicating or mutating `MOD-03` timetables.
2. **Database Exclusion Constraint:** PostgreSQL `EXCLUDE USING gist (facility_id WITH =, tstzrange(start_at, end_at) WITH &&) WHERE (status = 'CONFIRMED')` guarantees zero overlapping confirmed bookings (`TS-HCM-014`).

---

## 22. Visitor Management

Where explicitly enabled by institutional governance (`FR-HCM-073`), `VisitorRegistration` (`FR-HCM-074`–`FR-HCM-081`) provides minimal operational visit tracking (visitor name, contact, purpose, host/dept ref, approval, check-in/check-out timestamps). Key privacy guardrails:

- **Zero Surveillance / Biometrics:** Biometric templates, facial recognition, and covert movement tracking are strictly prohibited (`FR-HCM-081`).
- **Encryption & Restricted Access:** Personal visitor fields are AES-256-GCM encrypted and readable strictly by the host (own visits), assigned hostel/building officer, and `RL-H10` auditors—never by unrelated users or `RL-H11` System Admins (`TS-HCM-015`).
- **Automated Retention Purge:** Personal visitor fields purge automatically after the configurable institutional retention window (`FR-HCM-080`).

---

## 23. Complaints and Service Requests

Operational hostel and campus complaints (`HostelComplaint`, `ComplaintResolution`, `FR-HCM-082`–`FR-HCM-090`) support structured intake, officer assignment, one-click spawning of linked `HostelMaintenanceRequest` tickets (`FR-HCM-084`), SLA-based escalation to `RL-H09`, post-resolution reopening, and satisfaction feedback. Sensitive student welfare, harassment, or confidential personal grievances are redirected cleanly to `MOD-09` (`Tier 4 Restricted`).

---

## 24. Functional Requirements

Total Functional Requirements: **99** (`FR-HCM-001` through `FR-HCM-099`), spanning Categories A through K.

### A. Hostel Master Management (`FR-HCM-001`–`FR-HCM-009`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-001`** | Create Hostel Master Record | Create a new configurable `Hostel` master record linked to an active `Campus` with unique `hostel_code`, classification category, operational status (`DRAFT`), and effective start date. | RL-H02, RL-H09 | Authenticated `RL-H02` or `RL-H09`; active `Campus` exists. | Creates `Hostel` and initial `HostelProfile` (`v1`); logs `HOSTEL_CREATED`. | Unique `hostel_code` (`409` on duplicate); valid `campus_id`; non-empty classification. | **Must** | Hostel created in `DRAFT` state with audit trail (`TS-HCM-001`, `TS-HCM-002`). | MOD-01, MOD-17 |
| **`FR-HCM-002`** | Configure Hostel Profile & Classification | Maintain `HostelProfile` attributes including hostel category (configurable taxonomy), accessibility features, administrative contact reference, operational guidelines reference, and effective dates. | RL-H02, RL-H09 | Hostel exists. | Updates versioned profile metadata without overwriting historical profiles. | No hardcoded institutional fee or quota assumptions; valid contact references. | **Must** | Profile reflects accurate accessibility and operational attributes with version history. | MOD-08 |
| **`FR-HCM-003`** | Activate Hostel for Operations | Transition a configured hostel from `DRAFT` to `ACTIVE` after validating at least one mapped building/block, room/bed inventory, and assigned responsible administrator (`RL-H03`). | RL-H09 | Hostel in `DRAFT` with valid inventory and administrator assignment. | Sets status to `ACTIVE`; enables application targeting for the hostel. | Blocks activation (`422`) if zero active beds or no assigned administrator. | **Must** | Only structurally ready hostels accept accommodation applications. | MOD-17 |
| **`FR-HCM-004`** | Manage Hostel Temporary Closure & Renovation | Transition an active hostel to `UNDER_RENOVATION` or `TEMPORARILY_CLOSED` with effective dates, closure reason, and active-occupant safety check. | RL-H02, RL-H09 | Hostel in `ACTIVE` state. | Updates operational status, blocks new allocations, and emits notification via `MOD-13`. | Blocks closure (`409`) while unchecked-out occupants remain unless emergency relocation workflow (`WF-HCM-23`) is linked. | **Must** | Inactive or renovating hostels cannot receive new room allocations. | MOD-13, MOD-17 |
| **`FR-HCM-005`** | Reopen Temporarily Closed Hostel | Transition a hostel from `TEMPORARILY_CLOSED` or `UNDER_RENOVATION` back to `ACTIVE` following maintenance/safety readiness sign-off. | RL-H09 | Hostel in closed/renovation status; readiness verification logged. | Restores `ACTIVE` status and logs `HOSTEL_REOPENED`. | Requires documented readiness check reference. | **Should** | Reopened hostel resumes normal bed availability cleanly. | MOD-13 |
| **`FR-HCM-006`** | Archive Retired Hostel Record | Transition a permanently decommissioned hostel to `ARCHIVED` while preserving all historical occupancy, maintenance, and audit records read-only. | RL-H09 | Zero active occupants, open allocations, or unresolved complaints. | Marks hostel `ARCHIVED`; blocks all write operations on child inventory. | Rejects archival (`409`) if active occupancies or open maintenance tickets exist. | **Must** | Historical hostel records remain intact for institutional audit. | MOD-17, MOD-19 |
| **`FR-HCM-007`** | Track Hostel Operational Status History | Maintain an immutable chronological log of every hostel status change (`DRAFT`, `ACTIVE`, `UNDER_RENOVATION`, `TEMPORARILY_CLOSED`, `ARCHIVED`) with actor and reason. | System / RL-H10 | Any hostel status transition occurs. | Appends entry to `FacilityStatusHistory` and `CampusAuditEvent`. | Append-only; zero destructive updates. | **Must** | Auditors can reconstruct full operational timeline of any hostel. | MOD-19 |
| **`FR-HCM-008`** | Link Hostel Shared Facilities Catalogue | Associate shared hostel facilities (e.g., common room, reading room, water purifiers, laundry space, accessibility ramps) to a `Hostel` record. | RL-H02, RL-H03 | Hostel exists. | Maps `Facility` records to parent `hostel_id` with operational status. | Valid `FacilityCategory`; prevents duplicate facility codes per hostel. | **Should** | Hostel amenities and maintenance targets are tracked accurately. | MOD-18 |
| **`FR-HCM-009`** | Configure Hostel Academic-Session Intake Window | Configure per-session accommodation intake windows and capacity targets for a hostel without hardcoding institutional admission dates. | RL-H02, RL-H04 | Hostel `ACTIVE`; active `MOD-03` academic session. | Stores intake window open/close timestamps and target allocatable bed pool. | `close_at > open_at`; target slots <= active bed count. | **Must** | Applications open and close cleanly per configured session window. | MOD-03, MOD-13 |

### B. Building and Room Inventory (`FR-HCM-010`–`FR-HCM-018`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-010`** | Register Building & Block Hierarchy | Create `Building` and `BuildingBlock` records mapped to a `Campus` (and optionally a `Hostel`) with unique building codes, usage classification, and accessibility metadata. | RL-H02, RL-H05 | Parent `Campus` exists. | Persists `Building` and `BuildingBlock` records with effective dates. | Unique `(campus_id, building_code)` (`409` on duplicate); valid accessibility flags. | **Must** | Buildings and blocks form a valid tree under each campus. | MOD-08 |
| **`FR-HCM-011`** | Map Floors Within Buildings & Blocks | Register `Floor` records under a `BuildingBlock` with floor number, accessibility indicator (lift/ramp access), and operational status. | RL-H02, RL-H05 | Parent `BuildingBlock` exists. | Creates `Floor` record linked to `block_id`. | Unique `(block_id, floor_code)`. | **Must** | Every room maps cleanly to a verified floor and block. | MOD-18 |
| **`FR-HCM-012`** | Register Hostel Room Inventory | Register `Room` records under a `Floor` with unique `room_code`, room type (configurable), designed `max_bed_capacity`, accessibility attributes, and operational status. | RL-H02, RL-H03 | Parent `Floor` exists under a hostel block. | Creates `Room` record and initializes occupancy counter `0`. | `max_bed_capacity >= 1` and <= configurable upper bound (`422` on invalid capacity, `TS-HCM-003`). | **Must** | Room capacity constraints are enforced deterministically. | MOD-18 |
| **`FR-HCM-013`** | Register Bed Inventory Within Rooms | Register individual `Bed` records under a `Room` with unique `bed_code` and availability status (`AVAILABLE`, `RESERVED`, `OCCUPIED`, `MAINTENANCE_LOCKED`, `RETIRED`). | RL-H02, RL-H03 | Parent `Room` exists and current bed count < `max_bed_capacity`. | Creates `Bed` record in `AVAILABLE` state. | Blocks creating beds exceeding `Room.max_bed_capacity` (`422`). | **Must** | Total active beds never exceed room design capacity. | MOD-19 |
| **`FR-HCM-014`** | Validate Room & Bed Capacity Invariants | Enforce real-time transactional invariants ensuring active bed assignments and check-ins never exceed `Room.max_bed_capacity` or `1` active occupant per `Bed`. | System | Any allocation, transfer, or check-in transaction. | Acquires row-level lock (`SELECT ... FOR UPDATE`) on target `Bed` and `Room` before state mutation. | Rejects over-capacity or double-bed writes (`409 Conflict`, `TS-HCM-004`, `TS-HCM-012`). | **Must** | Zero double-booked beds or over-capacity rooms under concurrent requests. | MOD-19 |
| **`FR-HCM-015`** | Apply Maintenance Lock to Room or Bed | Place a `MAINTENANCE_LOCKED` status on a `Room` or `Bed` linked to an active `HostelMaintenanceRequest`, preventing any new allocation until released. | RL-H03, RL-H06 | Room/bed exists; maintenance request or safety reason recorded. | Sets `MAINTENANCE_LOCKED`, logs `FacilityStatusHistory`, blocks allocation (`TS-HCM-006`). | Cannot lock an occupied bed without initiating transfer/relocation workflow. | **Must** | Maintenance-locked rooms are strictly excluded from allocatable inventory. | MOD-13 |
| **`FR-HCM-016`** | Close or Decommission Room | Transition a room to `INACTIVE` or `CLOSED` when structurally unavailable, automatically blocking new allocations (`TS-HCM-005`). | RL-H02, RL-H09 | Zero active occupants in target room. | Marks room and child beds `INACTIVE`/`CLOSED` and logs status history. | Blocks closure (`409`) if active `OccupancyRecord` exists. | **Must** | Inactive rooms cannot be assigned to any applicant. | MOD-19 |
| **`FR-HCM-017`** | Manage Room Standard Asset Inventory Reference | Record standard non-financial room asset checklist references (e.g., bed frame, study table, chair, fan, locker) per room to support check-in/check-out condition verification. | RL-H03 | Room exists. | Persists `RoomAssetInventory` baseline linked to `room_id`. | Non-negative item quantities; versioned updates. | **Should** | Check-in and check-out inspections reference exact room asset baselines. | MOD-17 |
| **`FR-HCM-018`** | Query Real-Time Available Bed Inventory | Provide filtered, paginated queries for real-time available beds by campus, hostel, block, floor, room type, and accessibility requirement. | RL-H02, RL-H03, RL-H04, RL-H09 | Authorized staff role scoped to target hostel/campus. | Returns deterministic availability counts excluding `OCCUPIED`, `RESERVED`, `MAINTENANCE_LOCKED`, and `INACTIVE` beds. | Cross-hostel scope strictly enforced (`TS-HCM-017`). | **Must** | Allocation officers see accurate real-time bed vacancies without leaks. | MOD-18 |

### C. Hostel Application (`FR-HCM-019`–`FR-HCM-027`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-019`** | Initiate Hostel Accommodation Application | Allow an authenticated student (`RL-H01`) to initiate a `HostelApplication` draft for an open academic session with hostel/accessibility preferences. | RL-H01 | Active student identity (`MOD-01`); active admission (`MOD-02`) or enrolment (`MOD-03`); intake window open. | Creates `HostelApplication` (`DRAFT`) with unique `application_no` and `ETag`. | Prevents duplicate active application per `(student_identity_ref, academic_session_ref)` (`409`). | **Must** | Student starts application with verified institutional identity context. | MOD-01, MOD-02, MOD-03 |
| **`FR-HCM-020`** | Save & Submit Hostel Application | Save draft progress with optimistic locking (`If-Match`) and submit completed application with required declarations and emergency contact reference. | RL-H01 | Application in `DRAFT` or `ADDITIONAL_INFO_REQUIRED`; window open. | Transitions to `SUBMITTED`, locks submitted snapshot, appends `ApplicationStatusHistory`, notifies `MOD-13`. | Requires `Idempotency-Key`; rejects stale writes (`412`) or missing required fields (`422`). | **Must** | Submitted application is timestamped and queued for verification. | MOD-13, MOD-19 |
| **`FR-HCM-021`** | Validate Upstream Identity & Enrolment References | Automatically verify student admission (`MOD-02`) and active academic enrolment (`MOD-03`) status upon submission without duplicating upstream master records. | System | Application transitioned to `SUBMITTED`. | Stores read-only verification snapshot hash from `MOD-02`/`MOD-03`; routes to `ELIGIBILITY_SCREENING` or `INCOMPLETE`. | Upstream timeout routes to `PENDING_VERIFICATION`, never silent rejection (`TS-HCM-018`). | **Must** | Only verified admitted/enrolled students proceed to allocation. | MOD-02, MOD-03 |
| **`FR-HCM-022`** | Execute Configurable Hostel Eligibility Screening | Evaluate submitted applications against configurable, versioned eligibility criteria (enrolment status, distance/category references if configured, no prior active occupancy, optional `MOD-09` welfare priority flag). | System / RL-H04 | Upstream identity/enrolment verified. | Produces explainable screening outcome (`ELIGIBLE`, `INELIGIBLE`, `MANUAL_REVIEW_REQUIRED`) with per-criterion rationale. | Separates automated screening from final allocation decision; zero hardcoded MSUB criteria. | **Must** | Screening outcomes are transparent, auditable, and explainable. | MOD-03, MOD-09 |
| **`FR-HCM-023`** | Request Additional Information / Cure Incomplete Application | Allow verification/allocation officers (`RL-H04`) to request clarification or missing supporting references from an applicant with a configurable cure window. | RL-H04, RL-H01 | Application in `SUBMITTED` or `INCOMPLETE`. | Transitions to `ADDITIONAL_INFO_REQUIRED`, notifies student (`MOD-13`), and accepts student resubmission. | Configurable cure deadline; preserves full revision history. | **Must** | Applicants receive a fair chance to fix incomplete details. | MOD-13 |
| **`FR-HCM-024`** | Verify Hostel Application & Department/Faculty Context | Allow `RL-H04` (and optional `RL-H08` department/faculty reviewer where configured) to verify application particulars and record `VERIFIED` status. | RL-H04, RL-H08 | Eligibility screening complete. | Records `AllocationReview` verification sign-off and moves application to allocation pool. | Departmental reviewers scoped strictly to their `MOD-08` `org_unit_id` (`403` outside scope). | **Must** | Only verified applications enter authorized room allocation. | MOD-08 |
| **`FR-HCM-025`** | Manage Accommodation Waiting List | Place eligible verified applicants onto a ranked `WaitlistEntry` queue when target hostel capacity is full, supporting deterministic promotion upon bed vacancy. | RL-H04 | Application `VERIFIED` and target hostel has zero available beds. | Creates `WaitlistEntry` (`ACTIVE`) with configurable ranking criteria reference and notifies student. | Waitlist promotion requires live bed availability and formal allocation approval. | **Must** | Overflow demand is handled transparently without manual spreadsheets. | MOD-13 |
| **`FR-HCM-026`** | Track Application & Waitlist Status | Allow students (`RL-H01`) to track real-time application status, waitlist position band, and milestone history for their own applications. | RL-H01 | Student owns the application. | Returns status timeline and pending actions while masking internal staff deliberation notes. | Strict owner-only ABAC check (`403` for other students). | **Must** | Students have clear visibility into application progress. | MOD-01, MOD-13 |
| **`FR-HCM-027`** | Withdraw Hostel Application | Allow a student to voluntarily withdraw an application prior to check-in, releasing any reserved bed or waitlist slot. | RL-H01 | Application not yet checked-in (`DRAFT` through `ALLOCATED_PENDING_ACCEPTANCE`). | Transitions application to `WITHDRAWN`, releases reserved bed to `AVAILABLE`, and logs `APPLICATION_WITHDRAWN`. | Blocks withdrawal (`409`) after active check-in (requires check-out workflow). | **Must** | Withdrawn applications immediately free reserved accommodation capacity. | MOD-05, MOD-13 |

### D. Allocation Management (`FR-HCM-028`–`FR-HCM-036`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-028`** | Conduct Allocation Review & Room/Bed Proposal | Allow `RL-H04` (Accommodation Allocation Officer) to review verified applicants and propose a specific `AVAILABLE` room and bed matching accessibility and hostel category requirements. | RL-H04 | Application `VERIFIED`; target `Bed` is `AVAILABLE` in an `ACTIVE` room. | Creates `AllocationReview` and places soft lock (`RESERVED`) on target `Bed` pending approval. | Rejects inactive or maintenance-locked rooms (`422`, `TS-HCM-005`, `TS-HCM-006`). | **Must** | Bed proposals strictly respect room status, accessibility, and capacity. | MOD-19 |
| **`FR-HCM-029`** | Approve Authorized Accommodation Allocation | Allow authorized allocating authority (`RL-H04` supervisor / `RL-H03` / `RL-H09` per configured delegation) to approve allocation, creating `AccommodationAllocation` and `BedAssignment`. | RL-H03, RL-H04, RL-H09 | Allocation review complete; `Bed` locked; `SoD-HCM-01` & `SoD-HCM-04` satisfied. | Atomically creates `AccommodationAllocation` (`OFFERED`) and `BedAssignment` (`RESERVED`), triggers `MOD-05` hostel fee/deposit demand (`FR-FIN-013`), and notifies student (`MOD-13`). | Single ACID transaction with row-level bed lock (`TS-HCM-012`); `RL-H11` System Admin denied (`403`, `TS-HCM-011`). | **Must** | Zero double bed allocation; `MOD-05` fee demand reference linked cleanly. | MOD-05, MOD-13, MOD-19 |
| **`FR-HCM-030`** | Reject Hostel Application with Reason | Allow authorized officer to formally reject an ineligible or unverified application with standardized reason code and student-safe explanation. | RL-H04, RL-H09 | Application in `ELIGIBILITY_SCREENING` or `UNDER_REVIEW`. | Transitions application to `REJECTED`, releases any soft lock, and notifies student via `MOD-13`. | Mandatory reason code; zero silent rejections. | **Must** | Rejected applicants receive clear rationale and audit record. | MOD-13 |
| **`FR-HCM-031`** | Student Allocation Acceptance & `MOD-05` Fee Clearance Sync | Allow student to accept an allocation offer within a configurable acceptance window and synchronize hostel fee/deposit payment status from `MOD-05` signed webhooks. | RL-H01, System (`MOD-05`) | Allocation in `OFFERED` state. | Marks student acceptance (`ACCEPTED_PENDING_FEE`) and transitions to `CONFIRMED_FOR_CHECKIN` upon verified `MOD-05` payment confirmation webhook (`FR-FIN-024`). | `MOD-10` never records cash/card payments directly; unpaid expired offers auto-cancel and free the bed. | **Must** | Check-in unlocks only after authorized allocation + `MOD-05` fee clearance (or `MOD-09` approved waiver ref). | MOD-05, MOD-09, MOD-13 |
| **`FR-HCM-032`** | Cancel Accommodation Allocation | Cancel an un-checked-in allocation due to student non-acceptance, fee-window expiry, or administrative revocation, immediately releasing the bed. | RL-H03, RL-H04, RL-H09 | Allocation in `OFFERED`, `ACCEPTED_PENDING_FEE`, or `CONFIRMED_FOR_CHECKIN`. | Transitions allocation to `CANCELLED`, releases `Bed` to `AVAILABLE`, and notifies `MOD-05` (for demand cancellation/refund assessment) and `MOD-13`. | Mandatory cancellation reason; blocks cancellation if student is already checked-in. | **Must** | Cancelled allocations release beds cleanly without orphan reservations. | MOD-05, MOD-13 |
| **`FR-HCM-033`** | Request & Approve Intra-Hostel Room Transfer | Support resident room-change requests within the same hostel approved by the assigned Hostel Warden (`RL-H03`) subject to vacancy and capacity checks. | RL-H01, RL-H03 | Active `OccupancyRecord`; target bed `AVAILABLE` in same hostel. | Creates `RoomTransferRequest` (`INTRA_HOSTEL`), atomically closes old `BedAssignment`, opens new `BedAssignment`, updates occupancy, and logs history (`TS-HCM-009`). | Target bed must be `AVAILABLE` & `ACTIVE`; preserves historical occupancy record (`TS-HCM-010`). | **Must** | Room transfers execute atomically without overlapping bed assignments. | MOD-13, MOD-19 |
| **`FR-HCM-034`** | Request & Approve Inter-Hostel Transfer | Support inter-hostel transfer requests requiring clearance check (`MOD-05` no-dues ref) and Central/Chief Warden (`RL-H09`) approval. | RL-H01, RL-H03, RL-H09 | Active occupancy; target hostel vacancy; `MOD-05` clearance reference. | Creates `RoomTransferRequest` (`INTER_HOSTEL`), routes to `RL-H09`, and upon approval transfers bed assignment across hostels atomically. | Hostel Warden (`RL-H03`) cannot unilaterally execute inter-hostel transfer (`403`). | **Must** | Inter-hostel transfers enforce higher-level authority and financial clearance. | MOD-05, MOD-13, MOD-17 |
| **`FR-HCM-035`** | Process Academic-Session Accommodation Renewal | Allow existing residents in good standing (`MOD-03` active enrolment + `MOD-05` no-dues reference) to apply for `AccommodationRenewal` for the next academic session. | RL-H01, RL-H03, RL-H04 | Active or recently completed occupancy; renewal window open. | Creates `AccommodationRenewal`, verifies `MOD-03`/`MOD-05` references, and upon approval extends or re-assigns bed and emits `MOD-05` renewal fee demand. | Unique `(student_identity_ref, renewal_session_ref)` guard (`409`). | **Must** | Returning residents renew smoothly without losing historical occupancy lineage. | MOD-03, MOD-05, MOD-13 |
| **`FR-HCM-036`** | Execute Emergency Accommodation Relocation | Allow `RL-H03` / `RL-H09` to rapidly relocate active residents out of a room/block experiencing an urgent safety or infrastructure outage (`WF-HCM-23`). | RL-H03, RL-H09 | Active emergency/maintenance incident declared on current room/block. | Creates `EmergencyRelocationRecord`, atomically moves `BedAssignment` to safe `AVAILABLE` bed, locks affected room (`MAINTENANCE_LOCKED`), and notifies residents (`MOD-13`). | Preserves original occupancy link and audit trail; zero capacity violation. | **Must** | Residents can be safely relocated during emergencies with full traceability. | MOD-13, MOD-19 |

### E. Occupancy Management (`FR-HCM-037`–`FR-HCM-045`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-037`** | Execute Authorized Student Check-In | Verify student identity (`MOD-01`), confirmed allocation (`CONFIRMED_FOR_CHECKIN`), and `MOD-05` fee clearance, then record `CheckInRecord` and activate `OccupancyRecord`. | RL-H03 | Allocation in `CONFIRMED_FOR_CHECKIN`; bed `RESERVED` for student. | Creates `CheckInRecord` + active `OccupancyRecord`, transitions `Bed` to `OCCUPIED`, and logs `STUDENT_CHECKED_IN` (`TS-HCM-007`). | Blocks check-in if allocation unconfirmed or another active occupancy exists (`409`). | **Must** | Check-in atomically transitions bed from `RESERVED` to `OCCUPIED`. | MOD-01, MOD-05, MOD-13 |
| **`FR-HCM-038`** | Record Check-In Room Condition & Asset Handover | Capture structured `RoomConditionInspection` (`CHECK_IN`) referencing `RoomAssetInventory` baseline and resident acknowledgement at check-in. | RL-H03, RL-H01 | Check-in initiated. | Persists itemized condition checklist linked to `CheckInRecord`. | Structured condition codes (`GOOD`, `MINOR_WEAR`, `DAMAGED`); zero unnecessary personal data. | **Must** | Baseline room condition is documented objectively before occupancy begins. | MOD-19 |
| **`FR-HCM-039`** | Track Real-Time Hostel & Room Occupancy Status | Maintain accurate real-time `OccupancyRecord` status (`ACTIVE`, `TRANSFERRED`, `CHECKED_OUT`, `EVICTED_TERMINATED`) synchronized with bed states. | System / RL-H03 | Check-in, transfer, or check-out event. | Updates occupancy status and current occupant count per room/block/hostel. | Enforces `active_occupants <= Room.max_bed_capacity` and `<= 1` active occupancy per student (`409`). | **Must** | Real-time occupancy dashboard data is always consistent with bed records. | MOD-18 |
| **`FR-HCM-040`** | Initiate Student Check-Out & Vacate Request | Allow an active resident (`RL-H01`) or authorized warden (`RL-H03`) to initiate a scheduled check-out/vacate request with intended vacate date. | RL-H01, RL-H03 | Active `OccupancyRecord` exists. | Sets vacate-pending flag and schedules final room inspection. | Rejects check-out on non-active or already-closed occupancy (`409`, `TS-HCM-008`). | **Must** | Structured check-out preparation prevents abrupt unrecorded departures. | MOD-13 |
| **`FR-HCM-041`** | Conduct Final Room Inspection & Asset Return | Record `RoomConditionInspection` (`CHECK_OUT`) comparing room assets against check-in baseline and logging any verified damage reference. | RL-H03 | Vacate request initiated. | Persists `CHECK_OUT` inspection linked to `CheckOutRecord`; flags asset return status. | Any damage charge assessment is transmitted strictly as a signed reference to `MOD-05` (never collected in cash inside `MOD-10`). | **Must** | Objective asset return record supports fair deposit settlement. | MOD-05, MOD-19 |
| **`FR-HCM-042`** | Finalize Check-Out & Release Bed | Complete `CheckOutRecord`, close `OccupancyRecord` with exact timestamp, transition `Bed` to `AVAILABLE` (or `MAINTENANCE_LOCKED` if repair needed), and trigger `MOD-05` deposit-refund workflow. | RL-H03 | Final room inspection completed; active occupancy verified. | Atomically closes occupancy, frees bed, emits `hostel.vacated` event to `MOD-05` for refundable hall deposit processing, and logs `STUDENT_CHECKED_OUT`. | Blocks duplicate check-out (`409`, `TS-HCM-008`); preserves historical record read-only. | **Must** | Bed returns cleanly to inventory and `MOD-05` receives verified vacate reference. | MOD-05, MOD-13, MOD-19 |
| **`FR-HCM-043`** | Preserve Immutable Historical Occupancy Records | Retain complete, non-destructive `OccupancyRecord`, `CheckInRecord`, `CheckOutRecord`, and `BedAssignment` lineage across transfers, renewals, and academic sessions. | System / RL-H10 | Any occupancy closed or transferred. | Marks historical rows read-only with `effective_from` / `effective_to` timestamps. | Zero `DELETE` permitted on closed occupancy records (`TS-HCM-010`). | **Must** | Complete student accommodation history is auditable across years. | MOD-19 |
| **`FR-HCM-044`** | Enforce Anti-Surveillance & Privacy Guardrail on Occupancy | Ensure occupancy tracking stores strictly administrative check-in/check-out and allocation records—prohibiting continuous GPS, biometric, or covert movement surveillance. | System / RL-H10 | Schema and API governance enforcement. | Rejects unauthorized tracking/biometric telemetry fields at API validation layer (`422`). | Aligned with DPDP data minimization and Section 9/12 boundaries. | **Must** | Protects student dignity and privacy while meeting operational needs. | MOD-19 |
| **`FR-HCM-045`** | Synchronize Enrolment Withdrawal Alerts from `MOD-03` | Consume `enrolment.status_changed` (`WITHDRAWN`/`GRADUATED`) events from `MOD-03` to flag active occupancies for warden check-out follow-up. | System (`MOD-03`) | Resident student enrolment ends in `MOD-03`. | Flags occupancy `VACATE_REVIEW_REQUIRED` and notifies assigned `RL-H03` via `MOD-13`. | Never auto-evicts without authorized warden/human review. | **Should** | Prevents stale ghost occupancies after students graduate or withdraw. | MOD-03, MOD-13 |

### F. Hostel Administration (`FR-HCM-046`–`FR-HCM-054`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-046`** | Assign Hostel Wardens & Administrators | Assign authorized staff (`RL-H02`, `RL-H03`, resolved via `MOD-07`/`MOD-08` directory references) to specific hostels via effective-dated `HostelAdministratorAssignment` records. | RL-H09 | Active `Hostel` and verified staff identity (`MOD-01`/`MOD-07`). | Creates scoped `HostelAdministratorAssignment` granting access **strictly** to the assigned `hostel_id`. | Never grants university-wide access by default; enforces `effective_from`/`effective_to`. | **Must** | Warden/admin permissions automatically scope to their assigned hostel (`TS-HCM-017`). | MOD-01, MOD-07, MOD-08, MOD-17 |
| **`FR-HCM-047`** | Revoke or Hand Over Hostel Administrator Assignment | End an active `HostelAdministratorAssignment` upon tenure change or transfer, immediately revoking hostel-scoped write privileges while preserving historical attribution. | RL-H09 | Active assignment exists. | Sets `effective_to = now`, updates RBAC scope cache, and logs `HOSTEL_ADMIN_REVOKED`. | Historical approvals/inspections retain original actor identity. | **Must** | Former wardens immediately lose operational access upon handover. | MOD-01, MOD-19 |
| **`FR-HCM-048`** | Publish Scoped Hostel Notices & Circulars | Allow `RL-H02`/`RL-H03`/`RL-H09` to publish official `HostelNotice` announcements targeted to residents of specific hostels or blocks and dispatch via `MOD-13`. | RL-H02, RL-H03, RL-H09 | Hostel `ACTIVE`. | Creates `HostelNotice` with publish/expiry timestamps and emits targeted `MOD-13` alert. | `RL-H03` restricted strictly to own assigned hostel (`403` for other hostels). | **Should** | Residents receive timely hostel maintenance, renewal, or safety notices. | MOD-13 |
| **`FR-HCM-049`** | Configure Hostel Operational Settings | Manage per-hostel configurable operational parameters (cure window days, check-in grace days, maintenance SLA targets, visitor-registration enabled flag). | RL-H02, RL-H09 | Hostel exists. | Stores versioned JSON/structured policy settings per hostel. | Explicitly forbids hardcoding unverified MSUB institutional rules; logs all changes. | **Must** | Each hostel can apply authorized institutional policies cleanly. | MOD-17, MOD-19 |
| **`FR-HCM-050`** | Manage Hostel Administrative Requests | Allow residents to submit routine administrative requests (e.g., bonafide residence confirmation reference, vacation-stay permission request, local-guardian contact update). | RL-H01, RL-H03 | Active `OccupancyRecord`. | Creates tracked `CampusServiceRequest` (`HOSTEL_ADMIN`) routed to assigned `RL-H03`. | Logs approval/rejection and emits `MOD-13` notification. | **Should** | Eliminates untracked paper/email administrative requests. | MOD-13 |
| **`FR-HCM-051`** | Track Mess / Dining Facility Administrative Reference (Non-Accounting) | Maintain read-only administrative contact and operational status reference for a hostel's mess/dining facility without absorbing independent contractor financial accounting. | RL-H02, RL-H03 | Hostel exists. | Links mess facility metadata to `Hostel` for complaint and hygiene-inspection routing. | Zero mess-contractor billing ledger inside `MOD-10` (boundary aligned with `MOD-05` & `SRC-HCM-001`). | **Could** | Supports operational coordination while respecting mess-contractor boundaries. | MOD-05 |
| **`FR-HCM-052`** | Support Scoped Hostel Operational Roster | Provide assigned `RL-H03` with a hostel-scoped active resident roster showing room, bed, check-in date, and emergency contact reference. | RL-H03, RL-H09 | Active `HostelAdministratorAssignment`. | Returns paginated resident roster strictly for caller's assigned `hostel_id`. | Masks non-operational personal data; denies cross-hostel queries (`403`, `TS-HCM-017`). | **Must** | Wardens manage daily operations with strict cross-hostel isolation. | MOD-19 |
| **`FR-HCM-053`** | Record Hostel Safety & Inspection Readiness Check | Log periodic fire-safety, sanitation, and accessibility readiness inspections per hostel block with follow-up maintenance ticket generation on defects. | RL-H03, RL-H06 | Hostel block active. | Persists inspection record and optionally spawns linked `HostelMaintenanceRequest` items. | Mandatory inspector identity and timestamp; supports UGC safety benchmarks (`SRC-HCM-003`). | **Should** | Proactive safety inspections tie directly into corrective maintenance. | MOD-17, MOD-19 |
| **`FR-HCM-054`** | Enforce Cross-Hostel Data Isolation | Enforce strict hostel-ID scoping across all hostel operational APIs, queues, and reports so a hostel administrator/warden cannot read or modify another hostel's data. | System | Any hostel-scoped API call by `RL-H02` or `RL-H03`. | Injects mandatory `hostel_id IN assigned_hostels` predicate; returns `403` on unauthorized `hostel_id`. | Verified by negative integration tests (`TS-HCM-017`). | **Must** | Zero cross-hostel data leakage. | MOD-19 |

### G. Maintenance Management (`FR-HCM-055`–`FR-HCM-063`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-055`** | Submit Hostel or Campus Maintenance Issue | Allow residents (`RL-H01`), staff (`RL-H03`, `RL-H08`), or facility admins (`RL-H05`) to report infrastructure/facility defects (water, electrical, plumbing, internet, furniture, lifts, fire safety, sanitation, accessibility). | RL-H01, RL-H03, RL-H05, RL-H08 | Valid `Room`, `Hostel`, `Building`, or `Facility` reference. | Creates `HostelMaintenanceRequest` (`REPORTED`) with unique ticket number and optional photo reference. | Validates location existence; stores photos in encrypted private storage (no public URLs). | **Must** | Maintenance issues enter a single trackable lifecycle (`TS-HCM-013`). | MOD-01, MOD-13 |
| **`FR-HCM-056`** | Validate & Classify Maintenance Priority | Allow `RL-H03` or `RL-H06` (Maintenance Officer) to validate a reported issue, deduplicate identical reports, and classify priority (`CRITICAL_SAFETY`, `HIGH`, `MEDIUM`, `LOW`) with configurable SLA target. | RL-H03, RL-H06 | Request in `REPORTED` state. | Transitions to `VALIDATED`, sets priority and SLA due timestamp, and optionally applies `MAINTENANCE_LOCKED` to affected room/facility. | Safety/fire/water-outage issues default to `CRITICAL_SAFETY` escalation. | **Must** | Urgent infrastructure hazards receive immediate prioritized triage. | MOD-13 |
| **`FR-HCM-057`** | Assign Maintenance Task to Officer or Service Provider | Assign a validated maintenance request to an internal technician (`RL-H06`) or authorized external `Maintenance Service Provider` (`RL-H07`) via `MaintenanceAssignment`. | RL-H06 | Request in `VALIDATED` state. | Creates `MaintenanceAssignment`, transitions request to `ASSIGNED`, and notifies assignee (`MOD-13`). | `RL-H07` sees **only** explicitly assigned tickets and zero unrelated student data. | **Must** | Clear ownership and least-privilege external contractor scoping. | MOD-13, MOD-19 |
| **`FR-HCM-058`** | Log Site Inspection & Repair Progress Activities | Allow `RL-H06` or assigned `RL-H07` to log timestamped `MaintenanceActivity` entries (`INSPECTED`, `IN_REPAIR`, `PARTS_AWAITED`, `WORK_COMPLETED`) including parts/resource references. | RL-H06, RL-H07 | Ticket in `ASSIGNED` or `IN_PROGRESS`. | Appends immutable `MaintenanceActivity` and updates ticket status. | Cost/invoice settlement for external contractors remains outside `MOD-10` (owned by `MOD-05`/`MOD-17`). | **Must** | Full repair transparency from inspection through completion. | MOD-05 |
| **`FR-HCM-059`** | Verify Repair Quality & Close Maintenance Ticket | Require authorized verification (`RL-H03` or `RL-H06` supervisor) before transitioning a completed repair to `CLOSED` and releasing any `MAINTENANCE_LOCKED` room/facility status. | RL-H03, RL-H06 | Ticket in `WORK_COMPLETED`. | Records verification sign-off, transitions ticket to `CLOSED`, releases lock if safe, and notifies reporter (`MOD-13`). | Service provider (`RL-H07`) cannot self-verify and close own repair (`SoD-HCM-02`). | **Must** | Repairs are independently verified before rooms/facilities reopen (`TS-HCM-013`). | MOD-13, MOD-19 |
| **`FR-HCM-060`** | Reopen Unresolved Maintenance Ticket | Allow the reporter or warden to reopen a `CLOSED` maintenance ticket within a configurable warranty window if the defect recurs. | RL-H01, RL-H03, RL-H06 | Ticket `CLOSED` within reopen window. | Transitions ticket to `REOPENED`, increments `reopen_count`, and escalates priority. | Mandatory reopen reason; preserves original closure history. | **Should** | Recurring defects are tracked and escalated instead of hidden. | MOD-13 |
| **`FR-HCM-061`** | Schedule Preventive Maintenance Cycles | Configure recurring `MaintenanceSchedule` plans for critical campus/hostel assets (elevators, fire extinguishers, water tanks, electrical panels, accessibility lifts). | RL-H05, RL-H06 | Valid `Building`, `Hostel`, or `Facility`. | Creates `MaintenanceSchedule` and automatically spawns preventive `HostelMaintenanceRequest` tickets ahead of due dates. | Valid recurrence interval; tracks last-serviced and next-due timestamps. | **Should** | Reduces reactive outages through auditable preventive maintenance. | MOD-13 |
| **`FR-HCM-062`** | Escalate SLA-Breached Maintenance Tickets | Automatically flag and escalate maintenance tickets exceeding configured priority SLA targets to `RL-H05` / `RL-H09`. | System / RL-H06 | Active ticket `now > sla_due_at`. | Sets `is_escalated = true`, logs escalation event, and alerts supervising authority via `MOD-13`. | SLA thresholds are configurable per priority level. | **Must** | Delayed repairs surface automatically to campus leadership. | MOD-13, MOD-17 |
| **`FR-HCM-063`** | Preserve Immutable Maintenance History per Asset/Room | Maintain complete chronological maintenance history per `Room`, `Hostel`, `Building`, and `Facility` for lifecycle planning and audit. | System / RL-H10 | Any maintenance lifecycle event. | Links all requests, assignments, and activities permanently to target entity ID. | Zero destructive deletes on closed maintenance records. | **Must** | Supports facility lifecycle analysis and `MOD-18` utilization analytics. | MOD-18, MOD-19 |

### H. Campus Facility Management (`FR-HCM-064`–`FR-HCM-072`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-064`** | Manage Campus & Location Directory | Create, update, and publish `Campus` and `CampusLocation` master records with unique codes, address/zone metadata, accessibility attributes, and operational status. | RL-H05, RL-H09 | Authenticated `RL-H05` or `RL-H09`. | Persists `Campus` and `CampusLocation` hierarchy; exposes `Tier 1` directory read API. | Unique `campus_code` and `location_code` (`409` on duplicate). | **Must** | Unified institutional location directory for all MSU DI modules. | MOD-08 |
| **`FR-HCM-065`** | Manage Campus Facility Catalogue | Register and classify non-hostel shared campus facilities (`Facility` under `FacilityCategory`: seminar halls, auditoriums, conference rooms, sports facilities, labs, multipurpose rooms). | RL-H05 | Parent `Building` or `CampusLocation` exists. | Creates `Facility` with capacity, equipment tags, accessibility flags, and managing `MOD-08` `org_unit_ref`. | Unique `facility_code`; `capacity >= 1`; zero hardcoded MSUB inventories. | **Must** | Shared campus spaces are discoverable with accurate capacity and features. | MOD-08 |
| **`FR-HCM-066`** | Query Real-Time Campus Facility Availability | Compute and return available booking slots for a shared `Facility` over a requested date/time range, accounting for confirmed reservations, maintenance closures, and read-only `MOD-03` academic timetable blocks. | RL-H01, RL-H05, RL-H08, RL-H09 | Facility is `ACTIVE`. | Returns free/busy slots merging `FacilityReservation`, `FacilityStatusHistory`, and read-only `MOD-03` academic occupancy feed. | Never mutates `MOD-03` academic timetables; read-only conflict overlay only. | **Must** | Prevents double-booking shared halls against scheduled classes or events. | MOD-03 |
| **`FR-HCM-067`** | Submit Shared Facility Reservation Request | Allow authorized users (`RL-H08` department users, `RL-H05`, `RL-H09`, or authorized student groups) to submit a `FacilityReservation` request for an available time slot. | RL-H08, RL-H05, RL-H09 | Facility `ACTIVE` and bookable; requested slot has zero conflicts. | Creates `FacilityReservation` (`PENDING_APPROVAL`) with `Idempotency-Key` and soft slot hold. | `end_at > start_at`; rejects overlapping confirmed reservations (`409 Conflict`, `TS-HCM-014`). | **Must** | Conflicting facility bookings are blocked deterministically. | MOD-08, MOD-13 |
| **`FR-HCM-068`** | Approve, Reject, or Cancel Facility Reservation | Allow `RL-H05` (Campus Facility Administrator) or managing unit authority to approve, reject, or cancel a `FacilityReservation` with mandatory reason on reject/cancel. | RL-H05, RL-H09 | Reservation in `PENDING_APPROVAL` or `CONFIRMED`. | Atomically confirms slot (with row lock preventing race conflict) or releases slot and notifies requester (`MOD-13`). | Rejects approval if a conflicting booking or maintenance closure intervened (`409`). | **Must** | Authorized facility bookings are conflict-free and auditable (`TS-HCM-014`). | MOD-13, MOD-19 |
| **`FR-HCM-069`** | Manage Campus Facility Closure & Reopening | Allow `RL-H05` or `RL-H09` to place a campus facility into `CLOSED_MAINTENANCE` or `CLOSED_EMERGENCY`, flagging impacted upcoming reservations for rescheduling (`WF-HCM-24`). | RL-H05, RL-H09 | Facility exists. | Updates status, logs `FacilityStatusHistory`, blocks new bookings, and alerts affected reservation holders (`MOD-13`). | Mandatory closure reason and estimated reopen window (`TS-HCM-016`). | **Must** | Closed facilities immediately reject new reservations and notify impacted users. | MOD-13, MOD-19 |
| **`FR-HCM-070`** | Track Campus Facility Accessibility Attributes | Maintain structured accessibility metadata (wheelchair ramp, elevator access, accessible restrooms, assistive audio) per building and facility. | RL-H05 | Building or facility exists. | Stores searchable accessibility attributes supporting inclusive campus planning (`SRC-HCM-003`). | Standardized boolean/enum attribute schema. | **Must** | Users and planners can filter spaces by verified accessibility support. | MOD-09 |
| **`FR-HCM-071`** | Log Campus Operational Service Requests | Allow authorized campus users (`RL-H05`, `RL-H08`, `RL-H09`) to log non-maintenance operational service requests (e.g., auditorium AV setup, event seating, sanitation prep) via `CampusServiceRequest`. | RL-H05, RL-H08, RL-H09 | Valid facility/location reference. | Creates `CampusServiceRequest` routed to campus operations team with status tracking. | Linked optionally to `FacilityReservation`. | **Should** | Event and operational support requests are coordinated cleanly. | MOD-13 |
| **`FR-HCM-072`** | Publish Read-Only Campus Location Feed to Peer Modules | Expose read-only canonical `campus_id`, `building_id`, and `facility_id` references for consumption by `MOD-03`, `MOD-08`, and `MOD-18` without circular writes. | System | Active campus/facility records. | Serves paginated, cacheable `Tier 1` location metadata over `/api/v1/campuses/*`. | Read-only contract; prevents downstream mutation. | **Should** | Single source of truth for campus spaces across MSU DI. | MOD-03, MOD-08, MOD-18 |

### I. Visitor Management (`FR-HCM-073`–`FR-HCM-081`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-073`** | Enable/Disable Visitor Registration per Hostel or Facility | Make visitor registration strictly opt-in per hostel or campus building via institutional configuration (`FR-HCM-049`), active only where institutionally authorized. | RL-H09 | Hostel or building exists. | Controls whether visitor request endpoints accept submissions for that location. | Disabled by default until formally authorized by governance (`MOD-17`). | **Must** | No unauthorized visitor logging occurs where policy does not require it. | MOD-17 |
| **`FR-HCM-074`** | Submit Authorized Visitor Registration Request | Allow a resident (`RL-H01`) or authorized host (`RL-H08`) to register a `VisitorRegistration` request containing strictly minimal operational fields (visitor name, purpose, host/dept ref, planned window). | RL-H01, RL-H08 | Visitor registration enabled for target hostel/building. | Creates `VisitorRegistration` (`REQUESTED`) with encrypted `Tier 3`/`Tier 4` contact details and unique visit reference. | Strictly prohibits biometric templates, facial scans, or unnecessary government ID copies (`422`). | **Must** | Visitor requests capture only purpose-bound operational information. | MOD-13, MOD-19 |
| **`FR-HCM-075`** | Approve or Reject Visitor Request | Allow assigned `RL-H03` (for hostel) or authorized building coordinator (`RL-H05`/`RL-H08`) to approve or reject a pending visitor request. | RL-H03, RL-H05, RL-H08 | Visitor request in `REQUESTED` state within caller's scope. | Updates status to `APPROVED` or `REJECTED`, notifies host (`MOD-13`), and logs `VISITOR_REQUEST_DECIDED`. | Scoped strictly to caller's assigned hostel/building (`403` outside scope). | **Must** | Visitor authorization is transparent and scoped. | MOD-13, MOD-19 |
| **`FR-HCM-076`** | Record Visitor Check-In Timestamp | Record actual visit arrival (`CHECKED_IN`) against an `APPROVED` `VisitorRegistration` within its authorized time window. | RL-H03, RL-H05 | Visitor request `APPROVED` and within valid date window. | Sets `checked_in_at` and transitions status to `CHECKED_IN`. | Blocks check-in on `REJECTED`, `EXPIRED`, or `CANCELLED` requests (`409`). | **Must** | Only approved visits record active check-in status. | MOD-19 |
| **`FR-HCM-077`** | Record Visitor Check-Out Timestamp | Record visit departure (`CHECKED_OUT`) closing the active visitor session. | RL-H03, RL-H05 | Visitor record in `CHECKED_IN` state. | Sets `checked_out_at`, transitions to `CHECKED_OUT`, and starts retention countdown. | `checked_out_at >= checked_in_at`. | **Must** | Visit lifecycle closes cleanly with accurate duration metadata. | MOD-19 |
| **`FR-HCM-078`** | Cancel or Expire Unused Visitor Requests | Allow host/approver to cancel an upcoming visit or auto-expire unvisited approvals after the scheduled window closes. | RL-H01, RL-H03, System | Visit in `REQUESTED` or `APPROVED` state. | Transitions status to `CANCELLED` or `EXPIRED`. | Cannot expire an already `CHECKED_IN` visit. | **Should** | Stale visit approvals cannot be reused on later dates. | MOD-13 |
| **`FR-HCM-079`** | Enforce Restricted Access on Visitor Records | Restrict reading individual `VisitorRegistration` records strictly to the requesting host (own visits), assigned hostel/building officer, and `RL-H10` auditors. | System | Any read call on `/api/v1/hostels/*/visitors`. | Enforces strict ABAC + hostel scope; denies unrelated students, cross-hostel wardens, and `RL-H11` System Admin (`403`, `TS-HCM-015`). | Every read of individual visitor records is audit-logged. | **Must** | Prevents unauthorized snooping into student/visitor personal logs. | MOD-19 |
| **`FR-HCM-080`** | Enforce Automated Visitor Data Retention & Purge | Automatically purge or anonymize personal visitor fields once the configurable institutional retention period elapses (unless under active security/audit `LEGAL_HOLD`). | System / RL-H11 | Retention period elapsed and no active `LEGAL_HOLD`. | Cryptographically wipes personal visitor fields while retaining aggregate daily count metadata. | Retention period is a configurable institutional parameter (`ORQ-HCM-008`). | **Must** | Enforces DPDP Act 2023 storage limitation for visitor records. | MOD-19 |
| **`FR-HCM-081`** | Prohibit Covert Movement Tracking & Biometric Surveillance | Enforce technical schema and API policy checks blocking continuous location tracking, CCTV facial-recognition feeds, or biometric gate-turnstile ingestion in `MOD-10`. | System / RL-H10 | All `MOD-10` API & schema definitions. | Rejects disallowed surveillance payload types (`422`); physical access-control systems remain strictly out-of-scope. | Verified during API contract & security reviews. | **Must** | Guarantees ethical, privacy-respecting campus operations. | MOD-19 |

### J. Complaints and Service Requests (`FR-HCM-082`–`FR-HCM-090`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-082`** | Submit Hostel or Campus Operational Complaint | Allow residents (`RL-H01`) or campus staff (`RL-H08`) to lodge a `HostelComplaint` (cleanliness, noise, common-facility issue, service quality, administrative delay) with category and location reference. | RL-H01, RL-H08 | Authenticated user. | Creates `HostelComplaint` (`OPEN`) with unique complaint ID and assigns initial queue based on hostel/campus scope. | Confidential safety/harassment/welfare grievances route directly to `MOD-09` confidential workflow rather than public hostel queues. | **Must** | Operational complaints are logged transparently with trackable IDs. | MOD-09, MOD-13 |
| **`FR-HCM-083`** | Assign Complaint to Responsible Officer | Route and assign an open complaint to the responsible `RL-H03` (Warden), `RL-H05` (Facility Admin), or `RL-H06` (Maintenance Officer). | RL-H02, RL-H03, RL-H05 | Complaint in `OPEN` state. | Transitions to `ASSIGNED`, sets configurable resolution SLA, and notifies assignee (`MOD-13`). | Assignee must hold active role in target hostel/campus scope. | **Must** | Every complaint has a named accountable handler. | MOD-13 |
| **`FR-HCM-084`** | Spawn Linked Maintenance Ticket from Complaint | Allow an assigned officer to spawn a linked `HostelMaintenanceRequest` directly from an operational complaint when physical repair is required. | RL-H03, RL-H05, RL-H06 | Complaint in `ASSIGNED` or `IN_PROGRESS`. | Creates linked `HostelMaintenanceRequest` sharing `complaint_id` reference so resolution updates stay synchronized. | Prevents duplicate unlinked tickets for the same issue. | **Should** | Bridges student complaints seamlessly into maintenance execution. | MOD-13 |
| **`FR-HCM-085`** | Escalate Unresolved or High-Severity Complaints | Automatically or manually escalate complaints breaching configurable SLA targets or involving hostel-level governance disputes to `RL-H09` (Central University Administrator / Chief Warden). | RL-H01, RL-H03, System | Complaint exceeds SLA or escalation requested. | Sets `escalation_level + 1`, notifies `RL-H09` via `MOD-13`, and logs `COMPLAINT_ESCALATED`. | Configurable SLA thresholds; prevents infinite self-escalation loops. | **Must** | Unresolved complaints cannot be buried at local hostel level. | MOD-13, MOD-17 |
| **`FR-HCM-086`** | Record Complaint Resolution & Closure | Allow the assigned officer to record a structured `ComplaintResolution` (action taken, verification notes, evidence ref) and transition complaint to `RESOLVED`. | RL-H03, RL-H05, RL-H06, RL-H09 | Complaint in `ASSIGNED`, `IN_PROGRESS`, or `ESCALATED`. | Persists `ComplaintResolution`, transitions to `RESOLVED`, and notifies complainant (`MOD-13`). | Mandatory resolution summary; cannot close with blank action taken. | **Must** | Complainants receive documented resolution outcomes. | MOD-13, MOD-19 |
| **`FR-HCM-087`** | Reopen Unsatisfactorily Resolved Complaint | Allow the complainant (`RL-H01`/`RL-H08`) to reopen a `RESOLVED` complaint within a configurable review window if the issue persists. | RL-H01, RL-H08 | Complaint `RESOLVED` within reopen window. | Transitions to `REOPENED` and auto-notifies supervising level (`RL-H02`/`RL-H09`). | Mandatory reopen reason; preserves prior resolution record. | **Must** | Prevents premature ticket closure without actual fix. | MOD-13 |
| **`FR-HCM-088`** | Collect Post-Resolution Service Feedback | Allow the complainant to submit optional structured satisfaction feedback (`1–5` rating + remarks) after complaint or maintenance closure. | RL-H01, RL-H08 | Complaint or maintenance ticket in `RESOLVED`/`CLOSED`. | Stores feedback linked to `ComplaintResolution` for aggregate service quality metrics. | One feedback submission per resolution cycle (`409` on duplicate). | **Should** | Enables evidence-based improvement of hostel and campus services. | MOD-18 |
| **`FR-HCM-089`** | Track Complaint Status & SLA Aging | Allow complainants to track their own complaints and authorized admins to monitor open complaint queues and SLA compliance. | RL-H01, RL-H02, RL-H03, RL-H09 | Complaint exists. | Returns status timeline (owner-only for `RL-H01`; scoped queue for staff). | Internal staff escalation remarks hidden from complainant view. | **Must** | Clear visibility into complaint handling timelines. | MOD-13 |
| **`FR-HCM-090`** | Enforce Complaint Confidentiality & Non-Retaliation Audit | Protect complainant identity details from unauthorized cross-hostel viewing and log all status edits and escalations in `CampusAuditEvent`. | System / RL-H10 | Any complaint read/write. | Applies strict scope checks and append-only audit logging. | Zero deletion of submitted complaints. | **Must** | Preserves trust and integrity in hostel grievance handling. | MOD-19 |

### K. Reporting and Audit (`FR-HCM-091`–`FR-HCM-099`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-HCM-091`** | Generate Hostel Occupancy & Available Bed Reports | Generate real-time hostel occupancy, vacant bed, and room utilization reports (`RPT-HCM-01`, `RPT-HCM-02`, `RPT-HCM-05`) scoped by campus, hostel, block, and session. | RL-H02, RL-H03, RL-H04, RL-H09, RL-H10 | Authorized reporting role. | Aggregates live `Bed`, `Room`, and `OccupancyRecord` totals with exact capacity reconciliation. | `RL-H03` scoped strictly to assigned hostel (`TS-HCM-017`). | **Must** | Capacity and occupancy totals reconcile 1:1 with live bed inventory. | MOD-18 |
| **`FR-HCM-092`** | Generate Allocation & Waiting-List Reports | Produce allocation pipeline and waiting-list summary reports (`RPT-HCM-03`, `RPT-HCM-04`) by session, hostel, and application stage. | RL-H02, RL-H04, RL-H09, RL-H10 | Authorized role. | Summarizes pending, offered, confirmed, waitlisted, and cancelled allocations. | Masks student PII in aggregate export mode. | **Must** | Supports fair, data-driven allocation cycle management. | MOD-18 |
| **`FR-HCM-093`** | Generate Maintenance & SLA Backlog Reports | Produce hostel/campus maintenance summaries and pending SLA backlog reports (`RPT-HCM-06`, `RPT-HCM-07`) by category, priority, building, and assignee. | RL-H02, RL-H03, RL-H05, RL-H06, RL-H09 | Authorized role. | Returns open/overdue/reopened counts and mean time to resolution (MTTR). | Scoped by assigned hostel or campus facility role. | **Must** | Highlights recurring infrastructure bottlenecks and overdue repairs. | MOD-18 |
| **`FR-HCM-094`** | Generate Campus Facility Availability & Utilization Reports | Produce campus facility availability, reservation status, and utilization reports (`RPT-HCM-08`, `RPT-HCM-09`, `RPT-HCM-10`). | RL-H05, RL-H08, RL-H09, RL-H10 | Authorized role. | Computes booked hours vs. available hours across seminar halls, auditoriums, sports facilities, and labs. | Excludes cancelled reservations from utilization numerator. | **Must** | Enables optimal scheduling and space planning across campus. | MOD-03, MOD-18 |
| **`FR-HCM-095`** | Generate Privacy-Preserving Visitor & Complaint Summaries | Produce anonymized aggregate visitor counts and complaint resolution reports (`RPT-HCM-11`, `RPT-HCM-12`) without leaking personal visitor or student details. | RL-H02, RL-H03, RL-H05, RL-H09, RL-H10 | Authorized supervisory or audit role. | Outputs daily/monthly aggregate totals and SLA metrics; masks individual visitor identifiers. | Zero raw visitor personal fields in aggregate summaries. | **Must** | Operational oversight without compromising visitor or resident privacy. | MOD-18, MOD-19 |
| **`FR-HCM-096`** | Generate Operational Status Change History Report | Produce chronological change history (`RPT-HCM-13`) of hostel/building/room/facility activations, closures, maintenance locks, and capacity revisions. | RL-H05, RL-H09, RL-H10 | Authorized admin or auditor. | Queries immutable `FacilityStatusHistory` with actor and reason metadata. | Read-only historical report. | **Should** | Supports infrastructure audits and compliance reviews. | MOD-19 |
| **`FR-HCM-097`** | Publish Anonymized Campus & Hostel KPIs to `MOD-18` | Publish de-identified occupancy rates, maintenance MTTR, and facility utilization aggregates to `MOD-18` (University Analytics). | System | Scheduled analytics sync. | Emits anonymized metrics keyed by `campus_id`, `hostel_id`, and `facility_category`. | Zero student PII or visitor names ever transmitted to `MOD-18`. | **Must** | `MOD-18` owns university-wide executive analytics while `MOD-10` preserves privacy. | MOD-18 |
| **`FR-HCM-098`** | Maintain Append-Only Tamper-Evident Campus Audit Trail | Record hash-chained `CampusAuditEvent` entries for all allocations, transfers, check-in/out events, maintenance locks, facility closures, visitor accesses, and report exports. | System / RL-H10 | Any auditable action executed. | Appends immutable record with actor, role, correlation ID, before/after state hashes, and `prev_event_hash`. | `REVOKE UPDATE, DELETE` on `campus_audit_events`; forwarded to `MOD-19` SIEM. | **Must** | Full chronological audit trail is tamper-evident and verifiable. | MOD-19 |
| **`FR-HCM-099`** | Enforce Controlled Watermarked Report Exports | Gate all CSV/JSON exports with explicit export permissions, rate limits, correlation watermarks, and mandatory `REPORT_EXPORTED` audit logging. | RL-H02, RL-H05, RL-H09, RL-H10 | Export requested. | Generates scoped export and logs actor, filters, and row count. | Blocks unauthorized bulk resident or visitor PII exports (`403`). | **Must** | Prevents silent exfiltration of resident or visitor datasets. | MOD-19 |


---

## 25. Business Rules

| Rule ID | Business Rule Statement | Enforcement Point |
|---|---|---|
| `BR-HCM-01` | **Single Active Bed Occupancy:** One `Bed` may hold at most one `RESERVED` or `OCCUPIED` `BedAssignment` at any instant. | `BedAssignment` partial unique index (`FR-HCM-014`) |
| `BR-HCM-02` | **Room Capacity Ceiling:** Active registered beds and occupants in a room may never exceed `Room.max_bed_capacity`. | Room/Bed service (`FR-HCM-012`, `013`, `014`) |
| `BR-HCM-03` | **Active Room Allocation Gate:** Beds in `INACTIVE`, `CLOSED`, or `MAINTENANCE_LOCKED` rooms cannot be allocated. | Allocation service (`FR-HCM-028`, `029`) |
| `BR-HCM-04` | **Strict `MOD-05` Financial Ownership:** `MOD-10` never collects fees, posts ledger entries, or marks payments paid without a signed `MOD-05` webhook. | Allocation & Check-out (`FR-HCM-031`, `042`) |
| `BR-HCM-05` | **Cross-Hostel Isolation:** Hostel Administrators (`RL-H02`) and Wardens (`RL-H03`) operate strictly within their active `HostelAdministratorAssignment` scope. | ABAC middleware (`FR-HCM-054`) |
| `BR-HCM-06` | **Inter-Hostel Transfer Authority:** Only `RL-H09` (with `MOD-05` clearance) may approve inter-hostel transfers; `RL-H03` approves intra-hostel transfers only. | Transfer service (`FR-HCM-033`, `034`) |
| `BR-HCM-07` | **Independent Maintenance Closure:** Service providers (`RL-H07`) cannot verify or close their own maintenance work (`SoD-HCM-02`). | Maintenance service (`FR-HCM-059`) |
| `BR-HCM-08` | **Conflict-Free Shared Spaces:** Confirmed `FacilityReservation` intervals cannot overlap each other, maintenance closures, or read-only `MOD-03` timetable blocks. | Reservation service (`FR-HCM-066`, `067`) |
| `BR-HCM-09` | **Anti-Surveillance & Minimal Visitor Data:** Biometrics, facial recognition, and continuous movement tracking are prohibited; visitor logs auto-purge on retention expiry. | Visitor & Occupancy (`FR-HCM-044`, `080`, `081`) |
| `BR-HCM-10` | **Immutable Occupancy & Audit Lineage:** Closed occupancy records, inspections, status changes, and `CampusAuditEvent` rows are strictly append-only/read-only. | Schema & Audit (`FR-HCM-043`, `098`) |

---

## 26. Detailed Workflows

Total Workflows: **24** (`WF-HCM-01` through `WF-HCM-24`).

| ID | Workflow | Trigger | Initiating Actor | Preconditions | Steps | Authorization | Approval | Validation | Success Result | Failure Cases | Audit Event |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **`WF-HCM-01`** | Hostel Creation | New hostel planned | RL-H02 / RL-H09 | Active `Campus` exists. | 1. Submit `hostel_code`, category, campus. 2. Create `Hostel` (`DRAFT`) + `HostelProfile` (`v1`). | Hostel admin/central role. | None (draft). | Unique `hostel_code` (`409`). | Hostel created in `DRAFT`. | Duplicate code (`409`). | ``HOSTEL_CREATED`` |
| **`WF-HCM-02`** | Hostel Activation | Hostel ready for intake | RL-H09 | Hostel in `DRAFT`; >= 1 active bed; assigned `RL-H03`. | 1. Verify inventory & admin assignment. 2. Transition `DRAFT -> ACTIVE`. | Central University Admin. | RL-H09 sign-off. | Zero active beds blocks activation (`422`). | Hostel `ACTIVE`. | Missing beds/admin (`422`). | ``HOSTEL_ACTIVATED`` |
| **`WF-HCM-03`** | Hostel Profile Update | Profile/policy update | RL-H02 / RL-H09 | Hostel exists. | 1. Create versioned profile update with `effective_from`. 2. Preserve prior snapshot. | Scoped `RL-H02` or `RL-H09`. | RL-H02/RL-H09. | Valid accessibility & contact fields. | Profile updated. | Cross-hostel write (`403`). | ``HOSTEL_PROFILE_UPDATED`` |
| **`WF-HCM-04`** | Building Registration | New building/block onboarded | RL-H02 / RL-H05 | Active `Campus` exists. | 1. Create `Building` & `BuildingBlock`. 2. Map `Floor` records. | Campus Facility / Hostel Admin. | RL-H05/RL-H02. | Unique `(campus_id, building_code)`. | Building hierarchy active. | Duplicate code (`409`). | ``BUILDING_REGISTERED`` |
| **`WF-HCM-05`** | Room Registration | Room added to floor | RL-H02 / RL-H03 | Active `Floor` exists. | 1. Create `Room` with `max_bed_capacity`, type, accessibility. 2. Attach baseline `RoomAssetInventory`. | Scoped hostel admin/warden. | RL-H02/RL-H03. | `max_bed_capacity >= 1` (`422`). | Room active. | Invalid capacity (`422`). | ``ROOM_REGISTERED`` |
| **`WF-HCM-06`** | Bed Registration | Bed added to room | RL-H02 / RL-H03 | Active `Room`; bed count < `max_bed_capacity`. | 1. Create `Bed` (`AVAILABLE`) with unique `bed_code`. | Scoped hostel admin/warden. | RL-H02/RL-H03. | Bed count <= `max_bed_capacity`. | Bed available for allocation. | Exceeds capacity (`422`). | ``BED_REGISTERED`` |
| **`WF-HCM-07`** | Hostel Application | Intake window open | RL-H01 | Active `MOD-02`/`03` identity; no active duplicate. | 1. Create `DRAFT` (`ETag`). 2. Fill preferences & emergency ref. 3. Submit (`Idempotency-Key`). | Student (own). | None. | Window open; unique per session (`409`). | Application `SUBMITTED`. | Duplicate (`409`); stale `ETag` (`412`). | ``APPLICATION_SUBMITTED`` |
| **`WF-HCM-08`** | Application Verification | Application submitted | RL-H04 / RL-H08 | Application `SUBMITTED`. | 1. Pull `MOD-02`/`03` read-only snapshot. 2. Run eligibility screening. 3. Verify particulars (`AllocationReview`). | Allocation Officer (+ dept scope if configured). | RL-H04 sign-off. | Missing info -> `ADDITIONAL_INFO_REQUIRED`. | Application `VERIFIED`. | Upstream timeout -> `PENDING_VERIFICATION`. | ``APPLICATION_VERIFIED`` |
| **`WF-HCM-09`** | Waiting-List Management | Target hostel full | RL-H04 | Application `VERIFIED`; zero available beds. | 1. Insert ranked `WaitlistEntry` (`ACTIVE`). 2. Notify student (`MOD-13`). 3. Promote when bed frees. | Allocation Officer. | RL-H04. | No duplicate active waitlist entry. | Applicant waitlisted/promoted. | Promoted without free bed (`409`). | ``WAITLIST_UPDATED`` |
| **`WF-HCM-10`** | Accommodation Allocation | Verified applicant & free bed | RL-H04 / RL-H03 / RL-H09 | App `VERIFIED`; `Bed` `AVAILABLE` in `ACTIVE` room. | 1. Lock `Bed` (`FOR UPDATE`). 2. Create `AccommodationAllocation` (`OFFERED`) & `BedAssignment` (`RESERVED`). 3. Emit `MOD-05` fee demand (`FR-FIN-013`). | Authorized allocator (`SoD-HCM-01`/`04`). | Authorized approver. | No double allocation; active room only. | Offer sent & bed reserved. | Race conflict (`409`); `RL-H11` blocked (`403`). | ``ALLOCATION_APPROVED`` |
| **`WF-HCM-11`** | Allocation Rejection | Ineligible or unverified app | RL-H04 / RL-H09 | App under screening/review. | 1. Record rejection reason code. 2. Release any soft lock. 3. Notify student (`MOD-13`). | Allocation/Central officer. | RL-H04/RL-H09. | Mandatory reason code. | Application `REJECTED`. | Blank reason (`422`). | ``ALLOCATION_REJECTED`` |
| **`WF-HCM-12`** | Student Check-In | Student arrives post-fee clearance | RL-H03 | Allocation `CONFIRMED_FOR_CHECKIN` (`MOD-05` paid/waived). | 1. Verify identity & allocation. 2. Record `RoomConditionInspection` (`CHECK_IN`). 3. Create `CheckInRecord` & `OccupancyRecord`; set `Bed` `OCCUPIED`. | Assigned Hostel Warden. | RL-H03. | No concurrent active occupancy (`409`). | Occupancy `ACTIVE`. | Unconfirmed fee (`409`); wrong hostel (`403`). | ``STUDENT_CHECKED_IN`` |
| **`WF-HCM-13`** | Student Check-Out | Student vacates room | RL-H01 / RL-H03 | Active `OccupancyRecord`. | 1. Conduct `CHECK_OUT` room inspection & asset return. 2. Create `CheckOutRecord`, close occupancy, set `Bed` `AVAILABLE`. 3. Emit `MOD-05` vacate/deposit refund event. | Assigned Hostel Warden. | RL-H03. | Rejects non-active occupancy (`409`). | Occupancy `CHECKED_OUT`; bed freed. | Already checked-out (`409`). | ``STUDENT_CHECKED_OUT`` |
| **`WF-HCM-14`** | Room Transfer | Resident requests room/hostel move | RL-H01 / RL-H03 / RL-H09 | Active occupancy; target bed `AVAILABLE`. | 1. Submit `RoomTransferRequest`. 2. Approve (`RL-H03` intra; `RL-H09` + `MOD-05` clearance inter). 3. Atomically swap `BedAssignment` & preserve history. | RL-H03 (intra) / RL-H09 (inter). | Warden or Central Admin. | Target bed free & active. | Resident transferred cleanly. | Cross-hostel by `RL-H03` (`403`); full room (`409`). | ``ROOM_TRANSFERRED`` |
| **`WF-HCM-15`** | Accommodation Renewal | Next session renewal opens | RL-H01 / RL-H03 / RL-H04 | Active/recent resident; `MOD-03` enrolled; `MOD-05` cleared. | 1. Submit `AccommodationRenewal`. 2. Verify `MOD-03`/`05`. 3. Approve & emit `MOD-05` renewal fee demand. | RL-H04 / RL-H03. | Authorized allocator. | Unique per session (`409`). | Renewal `APPROVED`. | Pending dues (`409`) or not enrolled (`422`). | ``ACCOMMODATION_RENEWED`` |
| **`WF-HCM-16`** | Hostel Maintenance Request | Facility/room defect reported | RL-H01 / RL-H03 / RL-H05 | Valid room/hostel/facility. | 1. Submit `HostelMaintenanceRequest` (`REPORTED`). 2. Validate & classify priority + SLA. | Authenticated reporter; `RL-H03`/`RL-H06` triage. | None (triage by officer). | Valid location & category. | Ticket `VALIDATED`. | Invalid location (`404`). | ``MAINTENANCE_REPORTED`` |
| **`WF-HCM-17`** | Maintenance Assignment | Ticket validated | RL-H06 | Ticket in `VALIDATED`. | 1. Assign internal `RL-H06` or external `RL-H07` (`MaintenanceAssignment`). 2. Optionally lock room (`MAINTENANCE_LOCKED`). | Maintenance Officer. | RL-H06. | Active technician/provider. | Ticket `ASSIGNED`. | Locked occupied room without relocation (`409`). | ``MAINTENANCE_ASSIGNED`` |
| **`WF-HCM-18`** | Maintenance Closure | Repair work finished | RL-H07 / RL-H06 / RL-H03 | Ticket `WORK_COMPLETED`. | 1. Independent `RL-H03`/`RL-H06` verifies repair. 2. Close ticket & release `MAINTENANCE_LOCKED`. 3. Notify reporter. | Supervisor (`SoD-HCM-02`). | Independent verifier. | `RL-H07` cannot self-close (`403`). | Ticket `CLOSED`. | Self-close attempt (`403`). | ``MAINTENANCE_CLOSED`` |
| **`WF-HCM-19`** | Campus Facility Registration | New shared space onboarded | RL-H05 | Active `Building` / `CampusLocation`. | 1. Create `Facility` under `FacilityCategory` with capacity, equipment, accessibility, `MOD-08` owner ref. | Campus Facility Admin. | RL-H05. | Unique `facility_code`; `capacity >= 1`. | Facility `ACTIVE`. | Duplicate code (`409`). | ``FACILITY_REGISTERED`` |
| **`WF-HCM-20`** | Shared Facility Reservation | Event/meeting space requested | RL-H08 / RL-H05 | Facility `ACTIVE`; slot free vs. `MOD-03` & existing bookings. | 1. Submit `FacilityReservation` (`Idempotency-Key`). 2. `RL-H05` approves under slot lock. 3. Notify requester (`MOD-13`). | Requester + `RL-H05` approver. | RL-H05 approval. | Zero time overlap (`409`). | Reservation `CONFIRMED`. | Overlap (`409`); closed facility (`422`). | ``FACILITY_RESERVED`` |
| **`WF-HCM-21`** | Visitor Request and Approval | Authorized visit requested | RL-H01 / RL-H08 / RL-H03 | Visitor module enabled for location. | 1. Submit minimal `VisitorRegistration`. 2. Scoped `RL-H03`/`RL-H05` approves. 3. Log `CHECKED_IN` & `CHECKED_OUT`. | Host + Scoped Officer. | RL-H03 / RL-H05. | No biometric/surveillance fields (`422`). | Visit `CHECKED_OUT`. | Unauthorized read (`403`); disabled hostel (`422`). | ``VISITOR_VISIT_LOGGED`` |
| **`WF-HCM-22`** | Hostel Complaint Resolution | Operational complaint filed | RL-H01 / RL-H03 / RL-H09 | Authenticated user. | 1. Log `HostelComplaint`. 2. Assign officer (spawn maintenance if needed). 3. Record `ComplaintResolution`; allow reopen/feedback. | Scoped officer; `RL-H09` on escalation. | Handler / Escalation authority. | Non-empty resolution notes. | Complaint `RESOLVED`. | SLA breach -> auto-escalate. | ``COMPLAINT_RESOLVED`` |
| **`WF-HCM-23`** | Emergency Accommodation Relocation | Urgent safety/structural hazard | RL-H03 / RL-H09 | Active occupants in affected room/block. | 1. Declare emergency & lock affected rooms (`MAINTENANCE_LOCKED`). 2. Atomically move `BedAssignment`s to safe `AVAILABLE` beds via `EmergencyRelocationRecord`. 3. Notify residents (`MOD-13`). | Hostel Warden / Central Admin. | RL-H03 / RL-H09. | Target beds `AVAILABLE`; zero capacity breach. | Residents relocated safely. | Insufficient safe beds -> escalate `RL-H09`. | ``EMERGENCY_RELOCATION_EXECUTED`` |
| **`WF-HCM-24`** | Facility Closure and Reopening | Maintenance or safety shutdown | RL-H05 / RL-H09 | Facility exists. | 1. Set `CLOSED_MAINTENANCE`/`CLOSED_EMERGENCY` in `FacilityStatusHistory`. 2. Alert impacted reservations (`MOD-13`). 3. Reopen after verification. | Campus Facility / Central Admin. | RL-H05 / RL-H09. | Mandatory closure reason. | Facility closed / reopened cleanly. | New booking during closure (`422`). | ``FACILITY_STATUS_CHANGED`` |

---

## 27. Data Model

### 27.1 Schema Strategy & Concurrency Governance

- **Logical Schema:** `campus` inside PostgreSQL (with SQLite local Termux test parity via SQLAlchemy/Alembic abstractions; zero live MSUB schemas invented).
- **Occupancy & Reservation Consistency:**
  - `uq_bed_assignment_active`: `UNIQUE(bed_id) WHERE status IN ('RESERVED', 'OCCUPIED')`
  - `uq_occupancy_student_active`: `UNIQUE(student_identity_ref) WHERE status = 'ACTIVE'`
  - `uq_app_active_student_session`: `UNIQUE(student_identity_ref, academic_session_ref) WHERE status NOT IN ('WITHDRAWN', 'CANCELLED', 'REJECTED')`
  - `excl_facility_reservation_overlap`: `EXCLUDE USING gist (facility_id WITH =, tstzrange(start_at, end_at) WITH &&) WHERE (status = 'CONFIRMED')`
- **Recommended Performance Indexes:**
  - `idx_bed_room_status (room_id, status)`
  - `idx_occ_hostel_status (hostel_id, status, checked_in_at DESC)`
  - `idx_maint_status_sla (status, priority, sla_due_at)`
  - `idx_res_facility_window (facility_id, start_at, end_at)`
  - `idx_visitor_purge (purge_after_at) WHERE status = 'CHECKED_OUT'`
  - `idx_campus_audit_entity (entity_type, entity_id, occurred_at DESC)`
- **Effective-Date Modelling & Archival:** `Campus`, `Building`, `Hostel`, `HostelProfile`, `HostelAdministratorAssignment`, and `BedAssignment` carry `effective_from`/`effective_to`. Historical occupancy and maintenance records archive read-only by academic session; `VisitorRegistration` PII undergoes scheduled `MOD-19` cryptographic purge on `purge_after_at`.

---

## 28. Entity Definitions

Total Conceptual Entities: **38** (`campus` schema).

| # | Entity | Purpose | Primary Key | Important Attributes | Foreign Keys | Constraints | Relationships | Lifecycle | Sensitivity |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`Campus`** | Top-level university campus master record. | `campus_id` (UUID) | `campus_code`, `name`, `address_ref`, `status`, `effective_from`, `effective_to` | None | `UNIQUE(campus_code)` | 1:N `CampusLocation`, `Building`, `Hostel` | Active -> Archived | Tier 1 Public |
| 2 | **`CampusLocation`** | Named zone, precinct, or outdoor area within a campus. | `location_id` (UUID) | `campus_id`, `location_code`, `name`, `zone_type`, `accessibility_json`, `status` | `campus_id` -> `Campus` | `UNIQUE(campus_id, location_code)` | 1:N `Building`, `Facility` | Active -> Retired | Tier 1 Public |
| 3 | **`Building`** | Physical academic, administrative, hostel, library, or utility building. | `building_id` (UUID) | `campus_id`, `location_id`, `building_code`, `name`, `usage_type`, `accessibility_json`, `status`, `effective_from` | `campus_id` -> `Campus`; `location_id` -> `CampusLocation` | `UNIQUE(campus_id, building_code)` | 1:N `BuildingBlock`, `Facility` | Active -> Under_Renovation -> Closed -> Archived | Tier 1 Public |
| 4 | **`BuildingBlock`** | Logical wing or block inside a building. | `block_id` (UUID) | `building_id`, `hostel_id` (nullable), `block_code`, `name`, `status` | `building_id` -> `Building`; `hostel_id` -> `Hostel` | `UNIQUE(building_id, block_code)` | 1:N `Floor` | Active -> Closed | Tier 1 Public |
| 5 | **`Floor`** | Floor level inside a building block. | `floor_id` (UUID) | `block_id`, `floor_code`, `floor_number`, `has_lift_access`, `has_ramp_access`, `status` | `block_id` -> `BuildingBlock` | `UNIQUE(block_id, floor_code)` | 1:N `Room`, `Facility` | Active -> Closed | Tier 1 Public |
| 6 | **`Hostel`** | Master hostel/hall-of-residence record. | `hostel_id` (UUID) | `campus_id`, `hostel_code`, `name`, `hostel_category`, `status`, `visitor_reg_enabled`, `effective_from`, `effective_to` | `campus_id` -> `Campus` | `UNIQUE(hostel_code)` | 1:N `HostelProfile`, `HostelAdministratorAssignment`, `BuildingBlock`, `HostelNotice` | Draft -> Active -> Renovation/Closed -> Archived | Tier 1 Public |
| 7 | **`HostelProfile`** | Versioned operational profile, settings, and accessibility summary of a hostel. | `profile_id` (UUID) | `hostel_id`, `version_no`, `contact_ref`, `accessibility_json`, `operational_settings_json`, `policy_ref`, `effective_from`, `effective_to` | `hostel_id` -> `Hostel` | `UNIQUE(hostel_id, version_no)` | N:1 `Hostel` | Active -> Superseded | Tier 2 Internal |
| 8 | **`HostelAdministratorAssignment`** | Effective-dated scoping record binding a warden or hostel admin to a specific hostel. | `assignment_id` (UUID) | `hostel_id`, `staff_identity_ref`, `role_code`, `effective_from`, `effective_to`, `assigned_by` | `hostel_id` -> `Hostel` | `effective_to IS NULL OR effective_to >= effective_from` | N:1 `Hostel` | Active -> Revoked | Tier 2 Internal |
| 9 | **`Room`** | Hostel residential room record with strict design capacity. | `room_id` (UUID) | `floor_id`, `hostel_id`, `room_code`, `room_type`, `max_bed_capacity`, `accessibility_json`, `status` | `floor_id` -> `Floor`; `hostel_id` -> `Hostel` | `UNIQUE(hostel_id, room_code)`; `max_bed_capacity >= 1` | 1:N `Bed`, `RoomAssetInventory`, `HostelMaintenanceRequest` | Active -> Maintenance_Locked -> Inactive/Closed | Tier 2 Internal |
| 10 | **`Bed`** | Individually allocatable bed unit inside a hostel room. | `bed_id` (UUID) | `room_id`, `bed_code`, `status`, `version` | `room_id` -> `Room` | `UNIQUE(room_id, bed_code)`; total active beds <= `Room.max_bed_capacity` | 1:N `BedAssignment` | Available -> Reserved -> Occupied / Maintenance_Locked / Retired | Tier 2 Internal |
| 11 | **`RoomAssetInventory`** | Baseline non-financial inventory of standard room fixtures/furniture. | `asset_inv_id` (UUID) | `room_id`, `item_code`, `item_name`, `expected_qty`, `updated_at` | `room_id` -> `Room` | `UNIQUE(room_id, item_code)`; `expected_qty >= 0` | N:1 `Room` | Active -> Retired | Tier 2 Internal |
| 12 | **`FacilityCategory`** | Configurable taxonomy for shared campus and hostel facilities. | `facility_category_id` (UUID) | `category_code`, `name`, `is_reservable`, `is_active` | None | `UNIQUE(category_code)` | 1:N `Facility` | Active -> Retired | Tier 1 Public |
| 13 | **`Facility`** | Shared campus or hostel facility (auditorium, seminar hall, lab, sports venue, common room). | `facility_id` (UUID) | `campus_id`, `building_id`, `floor_id`, `hostel_id` (nullable), `facility_category_id`, `facility_code`, `name`, `capacity`, `owner_org_unit_ref`, `accessibility_json`, `is_reservable`, `status` | `campus_id` -> `Campus`; `facility_category_id` -> `FacilityCategory` | `UNIQUE(facility_code)`; `capacity >= 1` | 1:N `FacilityReservation`, `FacilityStatusHistory`, `MaintenanceSchedule` | Active -> Closed_Maintenance -> Closed_Emergency -> Archived | Tier 1 Public |
| 14 | **`FacilityStatusHistory`** | Immutable operational status change ledger for hostels, buildings, rooms, and facilities. | `status_history_id` (UUID) | `target_entity_type`, `target_entity_id`, `from_status`, `to_status`, `reason_code`, `remarks`, `changed_by`, `changed_at` | Logical ref to `Hostel`/`Building`/`Room`/`Facility` | Append-only | N:1 Target Infrastructure Entity | Immutable Append-Only | Tier 2 Internal |
| 15 | **`HostelApplication`** | Student application for hostel accommodation in a given academic session. | `application_id` (UUID) | `application_no`, `student_identity_ref`, `academic_session_ref`, `preferred_hostel_id`, `accessibility_need_flag`, `emergency_contact_enc`, `screening_outcome`, `status`, `version`, `submitted_at` | `preferred_hostel_id` -> `Hostel` (nullable) | `UNIQUE(application_no)`; partial `UNIQUE(student_identity_ref, academic_session_ref)` where active | 1:N `ApplicationStatusHistory`, `AllocationReview`, `AccommodationAllocation` | Draft -> Submitted -> Verified -> Allocated / Waitlisted / Rejected / Withdrawn | Tier 3 Confidential |
| 16 | **`ApplicationStatusHistory`** | Append-only status transition trail for hostel applications. | `app_history_id` (UUID) | `application_id`, `from_status`, `to_status`, `changed_by`, `actor_role`, `reason_code`, `changed_at` | `application_id` -> `HostelApplication` | Append-only | N:1 `HostelApplication` | Immutable Append-Only | Tier 3 Confidential |
| 17 | **`AllocationReview`** | Verification and room-allocation scrutiny record for a hostel application. | `review_id` (UUID) | `application_id`, `reviewer_id`, `reviewer_role`, `org_unit_ref`, `proposed_bed_id`, `outcome`, `remarks`, `reviewed_at` | `application_id` -> `HostelApplication`; `proposed_bed_id` -> `Bed` (nullable) | Valid outcome enum | N:1 `HostelApplication` | Immutable Record | Tier 3 Confidential |
| 18 | **`WaitlistEntry`** | Ranked waiting-list entry for verified applicants awaiting bed availability. | `waitlist_id` (UUID) | `application_id`, `hostel_id`, `academic_session_ref`, `priority_rank`, `status`, `created_at`, `promoted_at` | `application_id` -> `HostelApplication`; `hostel_id` -> `Hostel` | `UNIQUE(application_id)` where `status = 'ACTIVE'` | N:1 `HostelApplication`, `Hostel` | Active -> Promoted / Expired / Withdrawn | Tier 3 Confidential |
| 19 | **`AccommodationAllocation`** | Authorized hostel accommodation offer/sanction linking application to `MOD-05` fee demand. | `allocation_id` (UUID) | `allocation_no`, `application_id`, `student_identity_ref`, `hostel_id`, `academic_session_ref`, `approved_by`, `mod05_fee_demand_id`, `mod05_fee_status`, `offer_expires_at`, `status`, `decided_at` | `application_id` -> `HostelApplication`; `hostel_id` -> `Hostel` | `UNIQUE(allocation_no)`; `approved_by` != `RL-H11` (`SoD-HCM-04`) | 1:N `BedAssignment`; 1:1 `OccupancyRecord` | Offered -> Accepted_Pending_Fee -> Confirmed_For_CheckIn -> Checked_In / Cancelled | Tier 3 Confidential |
| 20 | **`BedAssignment`** | Effective-dated binding of a student to a specific `Bed` preventing double assignment. | `bed_assignment_id` (UUID) | `allocation_id`, `bed_id`, `room_id`, `student_identity_ref`, `status`, `effective_from`, `effective_to` | `allocation_id` -> `AccommodationAllocation`; `bed_id` -> `Bed`; `room_id` -> `Room` | Partial `UNIQUE(bed_id)` where `status IN ('RESERVED','OCCUPIED')` | N:1 `AccommodationAllocation`, `Bed` | Reserved -> Occupied -> Transferred / Released | Tier 3 Confidential |
| 21 | **`OccupancyRecord`** | Authoritative residential occupancy record for a student's stay period. | `occupancy_id` (UUID) | `allocation_id`, `student_identity_ref`, `hostel_id`, `room_id`, `bed_id`, `status`, `checked_in_at`, `checked_out_at` | `allocation_id` -> `AccommodationAllocation`; `bed_id` -> `Bed` | Partial `UNIQUE(student_identity_ref)` where `status = 'ACTIVE'` | 1:1 `CheckInRecord`, `CheckOutRecord`; 1:N `RoomTransferRequest`, `AccommodationRenewal` | Active -> Transferred / Checked_Out / Terminated | Tier 3 Confidential |
| 22 | **`CheckInRecord`** | Formal check-in execution record verifying identity, fee clearance, and room handover. | `checkin_id` (UUID) | `occupancy_id`, `verified_by`, `mod05_clearance_ref`, `checked_in_at`, `remarks` | `occupancy_id` -> `OccupancyRecord` | `UNIQUE(occupancy_id)` | 1:1 `OccupancyRecord`; 1:1 `RoomConditionInspection` | Immutable Record | Tier 3 Confidential |
| 23 | **`CheckOutRecord`** | Formal check-out execution record closing occupancy and triggering `MOD-05` deposit refund. | `checkout_id` (UUID) | `occupancy_id`, `processed_by`, `vacate_reason`, `mod05_refund_trigger_ref`, `checked_out_at`, `remarks` | `occupancy_id` -> `OccupancyRecord` | `UNIQUE(occupancy_id)` | 1:1 `OccupancyRecord`; 1:1 `RoomConditionInspection` | Immutable Record | Tier 3 Confidential |
| 24 | **`RoomConditionInspection`** | Itemized check-in or check-out room and asset condition report. | `inspection_id` (UUID) | `occupancy_id`, `room_id`, `inspection_type`, `asset_checklist_json`, `damage_ref_code`, `inspected_by`, `resident_acknowledged`, `inspected_at` | `occupancy_id` -> `OccupancyRecord`; `room_id` -> `Room` | `UNIQUE(occupancy_id, inspection_type)` | N:1 `OccupancyRecord` | Immutable Record | Tier 3 Confidential |
| 25 | **`RoomTransferRequest`** | Intra-hostel or inter-hostel room transfer request and approval record. | `transfer_id` (UUID) | `occupancy_id`, `transfer_type`, `from_bed_id`, `to_bed_id`, `mod05_clearance_ref`, `reason`, `status`, `approved_by`, `decided_at` | `occupancy_id` -> `OccupancyRecord`; `from_bed_id`/`to_bed_id` -> `Bed` | `from_bed_id <> to_bed_id`; `INTER_HOSTEL` requires `RL-H09` | N:1 `OccupancyRecord` | Requested -> Approved / Rejected -> Completed | Tier 3 Confidential |
| 26 | **`AccommodationRenewal`** | Next-session continuation application for an existing hostel resident. | `renewal_id` (UUID) | `prior_occupancy_id`, `student_identity_ref`, `renewal_session_ref`, `mod03_enrolment_verified`, `mod05_dues_cleared`, `status`, `approved_by`, `decided_at` | `prior_occupancy_id` -> `OccupancyRecord` | `UNIQUE(student_identity_ref, renewal_session_ref)` | N:1 `OccupancyRecord` | Submitted -> Under_Review -> Approved / Denied | Tier 3 Confidential |
| 27 | **`EmergencyRelocationRecord`** | Audit-tracked rapid relocation record moving residents during safety/infrastructure emergencies. | `relocation_id` (UUID) | `occupancy_id`, `from_bed_id`, `to_bed_id`, `incident_reason`, `maintenance_request_id`, `authorized_by`, `relocated_at` | `occupancy_id` -> `OccupancyRecord`; `from_bed_id`/`to_bed_id` -> `Bed` | `from_bed_id <> to_bed_id` | N:1 `OccupancyRecord` | Immutable Record | Tier 3 Confidential |
| 28 | **`HostelNotice`** | Scoped official announcement published to residents of a hostel or block. | `notice_id` (UUID) | `hostel_id`, `block_id` (nullable), `title`, `body`, `published_by`, `publish_at`, `expires_at` | `hostel_id` -> `Hostel` | `expires_at > publish_at` | N:1 `Hostel` | Draft -> Published -> Expired | Tier 2 Internal |
| 29 | **`HostelMaintenanceRequest`** | Corrective or preventive maintenance ticket for a hostel room, block, or campus facility. | `maintenance_id` (UUID) | `ticket_no`, `hostel_id`, `building_id`, `room_id`, `facility_id`, `category`, `priority`, `description`, `reported_by`, `sla_due_at`, `is_escalated`, `reopen_count`, `status` | Optional FKs to `Hostel`, `Building`, `Room`, `Facility` | `UNIQUE(ticket_no)`; at least one location FK non-null | 1:N `MaintenanceAssignment`, `MaintenanceActivity` | Reported -> Validated -> Assigned -> In_Progress -> Work_Completed -> Closed / Reopened | Tier 2 Internal |
| 30 | **`MaintenanceAssignment`** | Assignment binding a maintenance ticket to an internal technician or external service provider. | `maint_assign_id` (UUID) | `maintenance_id`, `assignee_id`, `assignee_type`, `assigned_by`, `assigned_at`, `unassigned_at` | `maintenance_id` -> `HostelMaintenanceRequest` | Valid `assignee_type` (`INTERNAL_STAFF`, `SERVICE_PROVIDER`) | N:1 `HostelMaintenanceRequest` | Active -> Completed / Reassigned | Tier 2 Internal |
| 31 | **`MaintenanceActivity`** | Timestamped inspection, repair, parts, or verification log on a maintenance ticket. | `activity_id` (UUID) | `maintenance_id`, `activity_type`, `actor_id`, `parts_used_ref`, `notes`, `logged_at` | `maintenance_id` -> `HostelMaintenanceRequest` | Append-only; `VERIFIED` actor != `WORK_COMPLETED` actor (`SoD-HCM-02`) | N:1 `HostelMaintenanceRequest` | Immutable Entry | Tier 2 Internal |
| 32 | **`MaintenanceSchedule`** | Recurring preventive maintenance plan for critical hostel/campus infrastructure. | `schedule_id` (UUID) | `target_entity_type`, `target_entity_id`, `asset_category`, `recurrence_days`, `last_run_at`, `next_due_at`, `is_active` | Logical ref to `Hostel`/`Building`/`Facility` | `recurrence_days >= 1` | Spawns `HostelMaintenanceRequest` | Active -> Paused -> Retired | Tier 2 Internal |
| 33 | **`CampusServiceRequest`** | Non-maintenance operational or hostel administrative service request. | `service_req_id` (UUID) | `request_no`, `request_type`, `location_ref_id`, `requested_by`, `assigned_to`, `status`, `created_at`, `closed_at` | Optional `FacilityReservation` or `OccupancyRecord` ref | `UNIQUE(request_no)` | N:1 `Facility` / `Hostel` | Open -> Assigned -> Resolved -> Closed | Tier 2 Internal |
| 34 | **`FacilityReservation`** | Shared campus space booking record with strict non-overlap enforcement. | `reservation_id` (UUID) | `reservation_no`, `facility_id`, `requested_by`, `org_unit_ref`, `purpose`, `start_at`, `end_at`, `status`, `approved_by`, `decided_at` | `facility_id` -> `Facility` | `UNIQUE(reservation_no)`; `end_at > start_at`; exclusion constraint preventing overlapping `CONFIRMED` intervals on `facility_id` | N:1 `Facility` | Pending_Approval -> Confirmed / Rejected / Cancelled | Tier 2 Internal |
| 35 | **`VisitorRegistration`** | Institutionally authorized, data-minimized visitor registration and check-in/out log. | `visitor_reg_id` (UUID) | `visit_no`, `hostel_id` (nullable), `building_id` (nullable), `host_identity_ref`, `visitor_name_enc`, `visitor_contact_enc`, `visit_purpose`, `planned_start_at`, `planned_end_at`, `status`, `approved_by`, `checked_in_at`, `checked_out_at`, `purge_after_at` | `hostel_id` -> `Hostel`; `building_id` -> `Building` | `UNIQUE(visit_no)`; encrypted personal fields (`AES-256-GCM`); zero biometric fields | N:1 `Hostel` / `Building` | Requested -> Approved -> Checked_In -> Checked_Out -> Purged | Tier 3 Confidential (PII fields Tier 4) |
| 36 | **`HostelComplaint`** | Resident or staff operational complaint tracked to verified resolution. | `complaint_id` (UUID) | `complaint_no`, `hostel_id`, `facility_id`, `complainant_id`, `category`, `description`, `linked_maintenance_id`, `assigned_to`, `escalation_level`, `sla_due_at`, `status`, `created_at` | `hostel_id` -> `Hostel`; `linked_maintenance_id` -> `HostelMaintenanceRequest` (nullable) | `UNIQUE(complaint_no)` | 1:N `ComplaintResolution` | Open -> Assigned -> In_Progress -> Escalated -> Resolved / Reopened | Tier 3 Confidential |
| 37 | **`ComplaintResolution`** | Documented resolution outcome and optional complainant satisfaction rating. | `resolution_id` (UUID) | `complaint_id`, `resolved_by`, `action_taken`, `evidence_doc_ref`, `satisfaction_rating`, `feedback_remarks`, `resolved_at` | `complaint_id` -> `HostelComplaint` | `satisfaction_rating BETWEEN 1 AND 5` (nullable) | N:1 `HostelComplaint` | Immutable Record | Tier 3 Confidential |
| 38 | **`CampusAuditEvent`** | Append-only, SHA-256 hash-chained audit trail across all `MOD-10` operations. | `audit_event_id` (UUID) | `event_seq`, `event_type`, `entity_type`, `entity_id`, `actor_id`, `actor_role`, `correlation_id`, `before_hash`, `after_hash`, `metadata_json`, `prev_event_hash`, `event_hash`, `occurred_at` | Logical cross-entity ref | Append-only (`REVOKE UPDATE, DELETE`); zero raw visitor PII in `metadata_json` | Logical link to all `MOD-10` entities | Immutable Append-Only | Tier 3 Confidential (Tamper-Evident) |

---

## 29. ER Diagram

```mermaid
erDiagram
    Campus ||--o{ CampusLocation : contains
    Campus ||--o{ Building : houses
    Campus ||--o{ Hostel : operates
    Building ||--o{ BuildingBlock : divides_into
    Hostel ||--o{ BuildingBlock : maps_to
    BuildingBlock ||--o{ Floor : has_levels
    Floor ||--o{ Room : contains
    Room ||--o{ Bed : provides
    Room ||--o{ RoomAssetInventory : baselines
    Hostel ||--o{ HostelProfile : versions
    Hostel ||--o{ HostelAdministratorAssignment : scopes
    Hostel ||--o{ HostelNotice : publishes
    FacilityCategory ||--o{ Facility : classifies
    Campus ||--o{ Facility : hosts
    Facility ||--o{ FacilityReservation : booked_by
    HostelApplication ||--o{ ApplicationStatusHistory : tracks
    HostelApplication ||--o{ AllocationReview : verified_by
    HostelApplication ||--o| WaitlistEntry : queues_in
    HostelApplication ||--o{ AccommodationAllocation : sanctions
    AccommodationAllocation ||--o{ BedAssignment : reserves
    Bed ||--o{ BedAssignment : assigned_to
    AccommodationAllocation ||--o| OccupancyRecord : activates
    OccupancyRecord ||--o| CheckInRecord : starts_with
    OccupancyRecord ||--o| CheckOutRecord : ends_with
    OccupancyRecord ||--o{ RoomConditionInspection : inspected_by
    OccupancyRecord ||--o{ RoomTransferRequest : transfers_via
    OccupancyRecord ||--o{ AccommodationRenewal : renews_via
    OccupancyRecord ||--o{ EmergencyRelocationRecord : relocates_via
    Room ||--o{ HostelMaintenanceRequest : reports
    HostelMaintenanceRequest ||--o{ MaintenanceAssignment : assigned_to
    HostelMaintenanceRequest ||--o{ MaintenanceActivity : logs
    Hostel ||--o{ VisitorRegistration : authorizes
    Hostel ||--o{ HostelComplaint : receives
    HostelComplaint ||--o{ ComplaintResolution : resolved_by
```

---

## 30. API Specifications

Total Conceptual REST API Endpoints: **44** (`/api/v1/campuses/*`, `/api/v1/hostels/*`, `/api/v1/facilities/*`, `/api/v1/campus/*`).

### 30.1 Cross-Cutting API Standards

- **Versioning:** Explicit URI `/api/v1/`.
- **Pagination, Filtering & Sorting:** Bounded `page` & `page_size` (`default: 25`, `max: 100`), deterministic `sort`, standard `data` + `meta` (`correlation_id`).
- **Idempotency & Concurrency:** `Idempotency-Key` required on creation/submission/allocation/check-in/out/reservation `POST` calls; `ETag` + `If-Match` optimistic locking on drafts (`412 Precondition Failed`).
- **Error Format:** RFC 9457 Problem Details; zero stack traces or internal file paths.
- **Data Minimization:** Never expose encrypted visitor PII or resident emergency contacts in list or public endpoints.

### 30.2 Endpoint Catalogue

| # | Method | Endpoint Path | Purpose | Required Permission | Request Structure | Response Structure | Validation | Error Handling | Audit Behavior |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `GET` | `/api/v1/campuses` | List campuses with pagination and operational status filters. | `campus:read` (`RL-H01`–`RL-H10`) | Query: `status`, `page`, `page_size`, `sort`. | `200` paginated campuses. | Bounded pagination (`max: 100`). | `400`, `401` | `Standard access log` |
| 2 | `POST` | `/api/v1/campuses` | Register a new campus master record. | `campus:write` (`RL-H05`, `RL-H09`) | Header: `Idempotency-Key`. Body: `campus_code`, `name`, `address_ref`. | `201` `campus_id`. | Unique `campus_code` (`409`). | `403`, `409`, `422` | ``CAMPUS_CREATED`` |
| 3 | `GET` | `/api/v1/campuses/{campus_id}/locations` | List campus zones/locations and accessibility metadata. | `campus:read` | Path: `campus_id`; Query: `zone_type`, `page`. | `200` paginated locations. | Valid UUID. | `404` | `Standard access log` |
| 4 | `POST` | `/api/v1/campuses/{campus_id}/locations` | Create a named location/zone inside a campus. | `campus:write` (`RL-H05`, `RL-H09`) | Body: `location_code`, `name`, `zone_type`, `accessibility_json`. | `201` `location_id`. | Unique `(campus_id, location_code)`. | `403`, `409`, `422` | ``LOCATION_CREATED`` |
| 5 | `GET` | `/api/v1/campuses/{campus_id}/buildings` | List buildings, blocks, and floors within a campus. | `campus:read` | Query: `usage_type`, `status`, `page`. | `200` paginated buildings. | Valid filters. | `400`, `404` | `Standard access log` |
| 6 | `POST` | `/api/v1/campuses/{campus_id}/buildings` | Register a building with blocks and floors. | `building:write` (`RL-H02`, `RL-H05`, `RL-H09`) | Header: `Idempotency-Key`. Body: `building_code`, `name`, `usage_type`, `blocks[]`. | `201` `building_id`. | Unique `(campus_id, building_code)`. | `403`, `409`, `422` | ``BUILDING_REGISTERED`` |
| 7 | `GET` | `/api/v1/hostels` | List hostels scoped by visibility (public active for students; assigned scope for wardens). | `hostel:read` | Query: `campus_id`, `category`, `status`, `page`. | `200` paginated hostels. | Cross-hostel scope enforced for staff. | `401`, `403` | `Standard access log` |
| 8 | `POST` | `/api/v1/hostels` | Create a new hostel master record in `DRAFT` state. | `hostel:write` (`RL-H02`, `RL-H09`) | Header: `Idempotency-Key`. Body: `campus_id`, `hostel_code`, `name`, `hostel_category`. | `201` `hostel_id`. | Unique `hostel_code` (`409`). | `403`, `409`, `422` | ``HOSTEL_CREATED`` |
| 9 | `PATCH` | `/api/v1/hostels/{hostel_id}/profile` | Create a new versioned `HostelProfile` update. | `hostel:write` (`RL-H02`, `RL-H09`) | Body: `contact_ref`, `accessibility_json`, `operational_settings_json`. | `200` new `profile_id` & `version_no`. | Scoped to assigned hostel (`403`). | `403`, `404`, `422` | ``HOSTEL_PROFILE_UPDATED`` |
| 10 | `POST` | `/api/v1/hostels/{hostel_id}/status` | Activate, temporarily close, place under renovation, reopen, or archive a hostel. | `hostel:lifecycle` (`RL-H09`) | Body: `target_status`, `reason_code`, `remarks`. | `200` updated status. | Checks active beds (activate) or active occupants (close/archive). | `403`, `409`, `422` | ``HOSTEL_STATUS_CHANGED`` |
| 11 | `POST` | `/api/v1/hostels/{hostel_id}/administrators` | Assign or revoke a Hostel Warden/Administrator scoped strictly to `hostel_id`. | `hostel:assign_admin` (`RL-H09`) | Body: `staff_identity_ref`, `role_code`, `effective_from`, `effective_to`. | `201` `assignment_id`. | Valid staff ref (`MOD-01`/`07`). | `403`, `409`, `422` | ``HOSTEL_ADMIN_ASSIGNED`` |
| 12 | `POST` | `/api/v1/hostels/{hostel_id}/rooms` | Register a room under a floor with capacity and asset baseline. | `inventory:write` (`RL-H02`, `RL-H03`) | Header: `Idempotency-Key`. Body: `floor_id`, `room_code`, `room_type`, `max_bed_capacity`. | `201` `room_id`. | `max_bed_capacity >= 1`; unique `room_code`. | `403`, `409`, `422` | ``ROOM_REGISTERED`` |
| 13 | `POST` | `/api/v1/hostels/{hostel_id}/rooms/{room_id}/beds` | Register individual bed(s) within a room. | `inventory:write` (`RL-H02`, `RL-H03`) | Body: `bed_code`. | `201` `bed_id`. | Active beds <= `Room.max_bed_capacity` (`422`). | `403`, `409`, `422` | ``BED_REGISTERED`` |
| 14 | `GET` | `/api/v1/hostels/{hostel_id}/beds/availability` | Query real-time available beds by block, floor, room type, and accessibility. | `inventory:read` (`RL-H02`, `RL-H03`, `RL-H04`, `RL-H09`) | Query: `block_id`, `room_type`, `accessible_only`, `page`. | `200` available beds + summary count. | Excludes locked/inactive/occupied beds; hostel-scoped. | `403`, `404` | `Standard access log` |
| 15 | `POST` | `/api/v1/hostels/{hostel_id}/rooms/{room_id}/status` | Set room status (`ACTIVE`, `MAINTENANCE_LOCKED`, `INACTIVE`, `CLOSED`). | `inventory:status` (`RL-H02`, `RL-H03`, `RL-H06`) | Body: `target_status`, `reason_code`, `maintenance_id`. | `200` updated room status. | Blocks lock/close on occupied room (`409`). | `403`, `409`, `422` | ``ROOM_STATUS_CHANGED`` |
| 16 | `POST` | `/api/v1/hostels/applications` | Initiate a draft hostel accommodation application. | `hostel_app:create` (`RL-H01`) | Header: `Idempotency-Key`. Body: `academic_session_ref`, `preferred_hostel_id`. | `201` `application_id`, `application_no`, `ETag`. | Intake open; no duplicate active application (`409`). | `403`, `409`, `422` | ``APPLICATION_INITIATED`` |
| 17 | `GET` | `/api/v1/hostels/applications` | List hostel applications scoped to student ownership or staff queue. | `hostel_app:read` (`RL-H01`, `RL-H04`, `RL-H08`, `RL-H09`, `RL-H10`) | Query: `session`, `hostel_id`, `status`, `page`. | `200` paginated applications. | ABAC owner/dept/hostel scope. | `401`, `403` | `Admin queries logged` |
| 18 | `PATCH` | `/api/v1/hostels/applications/{application_id}` | Update draft or cure requested info on a hostel application. | `hostel_app:update_own` (`RL-H01`) | Header: `If-Match`. Body: preferences, emergency contact. | `200` updated draft + new `ETag`. | Optimistic lock (`412`); only in `DRAFT`/`ADDITIONAL_INFO_REQUIRED`. | `403`, `409`, `412`, `422` | ``APPLICATION_DRAFT_SAVED`` |
| 19 | `POST` | `/api/v1/hostels/applications/{application_id}/submit` | Submit completed hostel application for verification and eligibility screening. | `hostel_app:submit` (`RL-H01`) | Header: `Idempotency-Key`, `If-Match`. Body: `declarations_accepted: true`. | `200` status `SUBMITTED`. | Window open; required fields complete. | `403`, `409`, `412`, `422` | ``APPLICATION_SUBMITTED`` |
| 20 | `POST` | `/api/v1/hostels/applications/{application_id}/withdraw` | Withdraw an un-checked-in hostel application. | `hostel_app:withdraw` (`RL-H01`) | Body: `reason`. | `200` status `WITHDRAWN`. | Blocked after check-in (`409`). | `403`, `409` | ``APPLICATION_WITHDRAWN`` |
| 21 | `POST` | `/api/v1/hostels/applications/{application_id}/verify` | Record application verification, request additional info, or place on waitlist. | `hostel_app:verify` (`RL-H04`, `RL-H08`) | Body: `outcome`, `remarks`, `proposed_bed_id`. | `200` `review_id`, updated status. | `RL-H08` scoped to `MOD-08` unit. | `403`, `409`, `422` | ``APPLICATION_VERIFIED`` |
| 22 | `POST` | `/api/v1/hostels/allocations` | Approve authorized accommodation allocation and atomically reserve a bed. | `allocation:approve` (`RL-H03`, `RL-H04`, `RL-H09`) | Header: `Idempotency-Key`. Body: `application_id`, `bed_id`, `offer_expires_at`. | `201` `allocation_id`, `mod05_fee_demand_id`. | Row lock on `Bed`; active room only; `SoD-HCM-01`/`04` (`RL-H11` blocked `403`). | `403`, `409`, `422` | ``ALLOCATION_APPROVED`` |
| 23 | `POST` | `/api/v1/hostels/allocations/{allocation_id}/accept` | Record student acceptance of allocation offer. | `allocation:accept` (`RL-H01`) | Header: `Idempotency-Key`. Body: `terms_accepted: true`. | `200` status `ACCEPTED_PENDING_FEE`. | Before `offer_expires_at`; owner-only. | `403`, `409`, `422` | ``ALLOCATION_ACCEPTED`` |
| 24 | `POST` | `/api/v1/hostels/allocations/{allocation_id}/cancel` | Cancel an un-checked-in allocation and release the bed. | `allocation:cancel` (`RL-H03`, `RL-H04`, `RL-H09`) | Body: `reason_code`, `remarks`. | `200` status `CANCELLED`. | Not yet checked-in; notifies `MOD-05`. | `403`, `409`, `422` | ``ALLOCATION_CANCELLED`` |
| 25 | `POST` | `/api/v1/hostels/allocations/{allocation_id}/fee-sync` | Ingest signed `MOD-05` payment confirmation webhook for hostel fee/deposit. | `finance:sync` (`MOD-05` Service Principal) | Header: `X-Mod05-Signature`. Body: `mod05_fee_demand_id`, `payment_status`, `receipt_ref`. | `200` status `CONFIRMED_FOR_CHECKIN`. | Valid mTLS + HMAC signature; human roles denied (`403`). | `401`, `403`, `404` | ``HOSTEL_FEE_SYNCED`` |
| 26 | `POST` | `/api/v1/hostels/occupancies/check-in` | Execute authorized student check-in, condition inspection, and occupancy activation. | `occupancy:checkin` (`RL-H03`) | Header: `Idempotency-Key`. Body: `allocation_id`, `asset_checklist_json`, `resident_acknowledged`. | `201` `occupancy_id`, `checkin_id`. | Allocation `CONFIRMED_FOR_CHECKIN`; scoped hostel; no duplicate active occupancy. | `403`, `409`, `422` | ``STUDENT_CHECKED_IN`` |
| 27 | `POST` | `/api/v1/hostels/occupancies/{occupancy_id}/check-out` | Execute final room inspection, check-out, bed release, and `MOD-05` deposit refund trigger. | `occupancy:checkout` (`RL-H03`) | Header: `Idempotency-Key`. Body: `asset_checklist_json`, `vacate_reason`, `damage_ref_code`. | `200` `checkout_id`, `mod05_refund_trigger_ref`. | Active occupancy only (`409` if already closed). | `403`, `409`, `422` | ``STUDENT_CHECKED_OUT`` |
| 28 | `GET` | `/api/v1/hostels/{hostel_id}/occupancies` | Retrieve hostel-scoped active and historical occupancy records. | `occupancy:read` (`RL-H01` own, `RL-H02`, `RL-H03`, `RL-H09`, `RL-H10`) | Query: `status`, `room_id`, `page`, `page_size`. | `200` paginated occupancy records. | Strict cross-hostel isolation (`403`). | `403`, `404` | `Roster reads logged` |
| 29 | `POST` | `/api/v1/hostels/transfers` | Submit an intra-hostel or inter-hostel room transfer request. | `transfer:create` (`RL-H01`, `RL-H03`) | Header: `Idempotency-Key`. Body: `occupancy_id`, `transfer_type`, `target_hostel_id`, `reason`. | `201` `transfer_id`. | Active occupancy required. | `403`, `409`, `422` | ``TRANSFER_REQUESTED`` |
| 30 | `POST` | `/api/v1/hostels/transfers/{transfer_id}/decide` | Approve or reject a room transfer (atomically swapping `BedAssignment` on approval). | `transfer:approve` (`RL-H03` intra; `RL-H09` inter) | Body: `decision`, `to_bed_id`, `remarks`. | `200` updated transfer + new `bed_assignment_id`. | `INTER_HOSTEL` requires `RL-H09` + `MOD-05` clearance; target bed free. | `403`, `409`, `422` | ``ROOM_TRANSFERRED`` |
| 31 | `POST` | `/api/v1/hostels/renewals` | Submit next-session accommodation renewal application. | `renewal:create` (`RL-H01`) | Header: `Idempotency-Key`. Body: `prior_occupancy_id`, `renewal_session_ref`. | `201` `renewal_id`. | Unique per session (`409`); renewal window open. | `403`, `409`, `422` | ``RENEWAL_SUBMITTED`` |
| 32 | `POST` | `/api/v1/hostels/relocations/emergency` | Execute emergency relocation moving active residents to safe available beds. | `occupancy:emergency_relocate` (`RL-H03`, `RL-H09`) | Header: `Idempotency-Key`. Body: `occupancy_ids[]`, `target_bed_map`, `incident_reason`. | `201` `relocation_ids[]`. | Target beds `AVAILABLE`; locks source rooms (`MAINTENANCE_LOCKED`). | `403`, `409`, `422` | ``EMERGENCY_RELOCATION_EXECUTED`` |
| 33 | `POST` | `/api/v1/hostels/maintenance-requests` | Submit a hostel or campus infrastructure maintenance request. | `maintenance:create` (`RL-H01`, `RL-H03`, `RL-H05`, `RL-H08`) | Header: `Idempotency-Key`. Body: `location_ref`, `category`, `description`, `photo_doc_ref`. | `201` `maintenance_id`, `ticket_no`. | Valid location; private storage ref only. | `403`, `404`, `422` | ``MAINTENANCE_REPORTED`` |
| 34 | `POST` | `/api/v1/hostels/maintenance-requests/{maintenance_id}/assign` | Validate priority and assign maintenance ticket to internal staff or service provider. | `maintenance:assign` (`RL-H06`) | Body: `priority`, `assignee_id`, `assignee_type`, `lock_room`. | `200` `maint_assign_id`. | Cannot lock occupied room without relocation (`409`). | `403`, `409`, `422` | ``MAINTENANCE_ASSIGNED`` |
| 35 | `POST` | `/api/v1/hostels/maintenance-requests/{maintenance_id}/activities` | Log inspection, repair progress, completion, or independent closure verification. | `maintenance:update` (`RL-H03`, `RL-H06`, `RL-H07`) | Body: `activity_type`, `parts_used_ref`, `notes`. | `201` `activity_id`. | `RL-H07` scoped to assigned ticket & blocked from self-close (`SoD-HCM-02`). | `403`, `409`, `422` | ``MAINTENANCE_ACTIVITY_LOGGED`` |
| 36 | `GET` | `/api/v1/facilities` | List campus facilities with capacity, accessibility, and availability filters. | `facility:read` (`RL-H01`–`RL-H10`) | Query: `campus_id`, `category`, `accessible_only`, `status`, `page`. | `200` paginated facilities. | Valid filters. | `400`, `401` | `Standard access log` |
| 37 | `POST` | `/api/v1/facilities` | Register a new shared campus or hostel facility. | `facility:write` (`RL-H05`, `RL-H09`) | Header: `Idempotency-Key`. Body: `facility_code`, `name`, `facility_category_id`, `capacity`, `owner_org_unit_ref`. | `201` `facility_id`. | Unique `facility_code`; `capacity >= 1`. | `403`, `409`, `422` | ``FACILITY_REGISTERED`` |
| 38 | `POST` | `/api/v1/facilities/{facility_id}/status` | Close or reopen a campus facility (`ACTIVE`, `CLOSED_MAINTENANCE`, `CLOSED_EMERGENCY`). | `facility:status` (`RL-H05`, `RL-H09`) | Body: `target_status`, `reason_code`, `estimated_reopen_at`. | `200` updated status + impacted reservation count. | Notifies impacted reservation holders via `MOD-13`. | `403`, `409`, `422` | ``FACILITY_STATUS_CHANGED`` |
| 39 | `GET` | `/api/v1/facilities/{facility_id}/availability` | Query available reservation slots merged with read-only `MOD-03` timetable blocks. | `facility:read` | Query: `from_date`, `to_date`. | `200` free/busy intervals. | Max 31-day query window. | `400`, `404` | `Standard access log` |
| 40 | `POST` | `/api/v1/facilities/{facility_id}/reservations` | Submit or approve/cancel (`/reservations/{id}/decide`) a shared facility reservation. | `reservation:create` / `reservation:approve` (`RL-H08`, `RL-H05`, `RL-H09`) | Header: `Idempotency-Key`. Body: `start_at`, `end_at`, `purpose`, `org_unit_ref`. | `201` `reservation_id`. | Zero time overlap (`409`); facility must be `ACTIVE` (`422`). | `403`, `409`, `422` | ``FACILITY_RESERVED`` |
| 41 | `POST` | `/api/v1/hostels/{hostel_id}/visitors` | Submit, approve (`/visitors/{id}/decide`), or log check-in/out for authorized visitor registration. | `visitor:create` / `visitor:manage` (`RL-H01`, `RL-H03`, `RL-H05`, `RL-H08`) | Header: `Idempotency-Key`. Body: `visitor_name`, `visit_purpose`, `planned_start_at`, `planned_end_at`. | `201` `visitor_reg_id`, `visit_no`. | Enabled for location; zero biometric fields (`422`). | `403`, `409`, `422` | ``VISITOR_VISIT_LOGGED`` |
| 42 | `GET` | `/api/v1/hostels/{hostel_id}/visitors` | Retrieve restricted visitor records scoped strictly to host (own), assigned officer, or auditor. | `visitor:read` (`RL-H01` own, `RL-H03`, `RL-H05`, `RL-H10`) | Query: `status`, `date`, `page`. | `200` scoped visitor list. | Blocks unrelated users & `RL-H11` System Admin (`403`). | `403`, `404` | ``VISITOR_RECORDS_ACCESSED`` |
| 43 | `POST` | `/api/v1/hostels/complaints` | Submit, assign, escalate, resolve (`/complaints/{id}/resolve`), or reopen an operational complaint. | `complaint:create` / `complaint:manage` (`RL-H01`, `RL-H03`, `RL-H05`, `RL-H08`, `RL-H09`) | Header: `Idempotency-Key`. Body: `hostel_id`/`facility_id`, `category`, `description`. | `201` `complaint_id`, `complaint_no`. | Welfare/harassment cases redirect to `MOD-09` confidential track. | `403`, `409`, `422` | ``COMPLAINT_LOGGED` / `COMPLAINT_RESOLVED`` |
| 44 | `GET` | `/api/v1/campus/reports/{report_code}` | Generate authorized occupancy, maintenance, utilization, or audit reports (or query `/api/v1/campus/audit-events`). | `report:read` / `audit:read` (`RL-H02`, `RL-H03`, `RL-H05`, `RL-H09`, `RL-H10`) | Query: `campus_id`, `hostel_id`, `session`, `format` (`json`/`csv`), `page`. | `200` scoped report or audit stream. | Enforces hostel scope & blocks raw visitor/resident PII bulk dumps (`403`). | `403`, `404`, `422` | ``REPORT_EXPORTED` / `AUDIT_QUERIED`` |

---

## 31. Module Integration

`MOD-10` maintains a strictly **acyclic (DAG) dependency architecture** with zero circular write loops.

| # | Module | Data Owner | Consumed Data | Exposed Data | Trigger | API / Event Contract | Authorization | Synchronization | Failure Handling & Audit |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`MOD-01`** (Core Platform & Identity) | `MOD-01` | Verified JWTs, identity IDs, MFA assertions, encrypted storage keys. | None. | Every API call & photo upload. | OAuth2/OIDC + Storage API. | Bearer JWT + mTLS. | Synchronous real-time. | Fail-closed (`401`/`503`); `correlation_id` logged. |
| 2 | **`MOD-02`** (Admission Management) | `MOD-02` | Read-only applicant/admission identity & intake status. | None. | New-student hostel application. | `GET /api/v1/admissions/students/{ref}`. | Service JWT (`admission:read`). | Synchronous pull. | Timeout -> `PENDING_VERIFICATION` (`TS-HCM-018`); audited. |
| 3 | **`MOD-03`** (Academic Management) | `MOD-03` | Read-only active enrolment, academic sessions, timetable busy slots, withdrawal events. | Read-only campus/facility location IDs. | Application, renewal, withdrawal, facility availability check. | `GET /api/v1/academic/enrolments/{ref}`, `GET /api/v1/academic/timetable/slots`, `enrolment.status_changed`. | Service JWT (`academic:read`). | Pull + async event consumer. | Graceful degrade (`PENDING_VERIFICATION` / manual timetable check); audited. |
| 4 | **`MOD-05`** (Fee & Financial Management) | **`MOD-05` owns hostel fee/deposit ledgers & refunds.** | Signed payment confirmation & no-dues clearance webhooks. | Signed hostel fee/deposit `fee_demands` (`FR-FIN-013`) & vacate deposit refund triggers (`FR-FIN-047`). | Allocation approval, renewal, inter-hostel transfer, check-out. | Outbound: `POST /api/v1/finance/demands`. Inbound: `POST /api/v1/hostels/allocations/{id}/fee-sync`. | mTLS + Signed Service JWT + `Idempotency-Key`. | Async outbox retry + signed webhook. | Outbox retry queue; check-in stays blocked until verified; fully audited. |
| 5 | **`MOD-06`** (Attendance Management) | `MOD-06` | Read-only academic attendance standing **only where institutionally justified for renewal**. | None. | Optional renewal compliance check (configurable). | `GET /api/v1/attendance/summary/{ref}` (read-only). | Service JWT (`attendance:summary_read`). | Synchronous pull (opt-in). | Unavailable -> manual review; zero routine tracking. |
| 6 | **`MOD-07`** (Faculty & Professor Portal) | `MOD-07` | Read-only staff/warden directory references. | Authorized facility reservation & maintenance links for faculty. | Warden assignment (`FR-HCM-046`) & facility booking. | `GET /api/v1/faculty/directory/{ref}`. | Service JWT (`faculty:dir_read`). | Cached pull. | Fallback to `MOD-01` identity; audited. |
| 7 | **`MOD-08`** (Department Management) | `MOD-08` | Canonical `org_unit_id` & active HOD/Dept leadership (`FR-DEPT-055`). | Read-only facility/building mapping (`ORQ-DEPT-009`). | Facility ownership, dept reservation, optional dept hostel endorsement. | `GET /api/v1/org/units` + `org.leadership_changed`. | Service JWT (`org:read`). | Cached pull + event refresh. | Local cache fallback; org scope enforced. |
| 8 | **`MOD-09`** (Scholarship & Student Welfare) | `MOD-09` | Optional authorized priority/accessibility/fee-waiver status flags. | Redirect pointer for confidential welfare grievances. | Hostel allocation screening & fee-waiver verification. | `GET /api/v1/scholarships/status-flags/{student_ref}` (non-sensitive boolean flag only). | Service JWT (`welfare:flag_read`). | Synchronous pull. | **Zero `Tier 4` welfare narratives ever exposed to `MOD-10`**. |
| 9 | **`MOD-13`** (Notifications) | `MOD-13` | Delivery status. | Sanitized alerts (offers, check-in/out, maintenance, closures, escalations). | Workflow transitions & SLA breaches. | Async event bus `notifications.dispatch`. | Service JWT (`notify:emit`). | Async outbox. | Retry queue; zero sensitive visitor/resident PII in alerts. |
| 10 | **`MOD-17`** (Central Administration & Governance) | `MOD-17` | Governance authority delegations (`RL-H09`), institutional policies. | Escalated hostel/campus governance complaints. | Hostel activation/closure, inter-hostel transfers, escalations. | `GET /api/v1/governance/authorities/{ref}`. | Service JWT (`governance:read`). | Pull + async escalation. | Fail-closed on unverified central authority (`403`). |
| 11 | **`MOD-18`** (University Analytics) | `MOD-18` | None. | Anonymized occupancy, maintenance MTTR, and facility utilization KPIs. | Scheduled nightly/term analytics push. | Async batch ingest. | Service JWT (`analytics:publish`). | Scheduled async push. | Retry next cycle; zero student/visitor PII transmitted. |
| 12 | **`MOD-19`** (Cybersecurity & Digital Trust) | `MOD-19` | KMS AES-256-GCM encryption keys, SIEM sink. | Hash-chained `CampusAuditEvent` stream, `403`/tamper alerts. | Continuous across all sensitive ops. | KMS API + SIEM stream. | mTLS + KMS policy. | Sync KMS; async SIEM with durable buffer. | Local encrypted buffer on SIEM outage; fail-closed on KMS failure. |

---

## 32. Security and Privacy

### 32.1 Defensive Threat Model (`TM-HCM-01`–`TM-HCM-12`)

| Threat ID | Asset | Threat Scenario | Potential Impact | Preventive Controls | Detection | Response & Recovery (`MOD-19`) |
|---|---|---|---|---|---|---|
| `TM-HCM-01` | `AccommodationAllocation` | **Unauthorized Room Allocation** by unprivileged user or `RL-H11` System Admin. | Fraudulent occupancy; loss of fairness. | Strict RBAC + `SoD-HCM-01`/`03`/`04`; `RL-H11` hard-blocked (`403`). | `403` alert on `/allocations` in `MOD-19` SIEM (`TS-HCM-011`). | Revoke session; audit allocation table; notify `RL-H09`. |
| `TM-HCM-02` | `Bed`, `BedAssignment` | **Double Bed Assignment** via concurrent requests or race condition. | Two students assigned one bed; operational chaos. | `SELECT ... FOR UPDATE` row lock + partial `UNIQUE(bed_id)` DB constraint (`TS-HCM-012`). | `409 Conflict` / DB unique-violation telemetry. | Automatic transaction rollback; second caller refreshes availability. |
| `TM-HCM-03` | `OccupancyRecord` | **Unauthorized Occupancy Access** (IDOR or cross-student roster leak). | Exposure of student residence/room location. | ABAC owner check + hostel-scoped queries; UUIDv4 keys. | Unusual roster query spikes in `MOD-19`. | Throttle principal; audit `CAMPUS_AUDIT_EVENT`; notify security. |
| `TM-HCM-04` | IAM / RBAC Roles | **Privilege Escalation** (e.g., warden gaining university-wide control). | Unscoped cross-hostel or central admin takeover. | External IAM role governance (`MOD-01`/`MOD-17`); effective-dated `HostelAdministratorAssignment`. | Continuous privilege-change alerts in `MOD-19`. | Revoke unauthorized assignment; restore least-privilege scope. |
| `TM-HCM-05` | `VisitorRegistration` | **Visitor Information Exposure** to unauthorized staff or public endpoints. | Privacy violation under DPDP Act 2023. | AES-256-GCM encryption on visitor PII; strict host/officer/auditor ABAC; automated purge (`TS-HCM-015`). | Every `VISITOR_RECORDS_ACCESSED` & `403` logged. | Block caller; trigger privacy incident review (`MOD-19`). |
| `TM-HCM-06` | `HostelMaintenanceRequest` | **Maintenance Request Manipulation** (self-closure by contractor or fake lock). | Unrepaired safety hazards; unauthorized room blocking. | `SoD-HCM-02` blocks `RL-H07` self-close; occupied-room lock guard. | Anomalous reopen rates & `403` closure attempts. | Reopen ticket; escalate to `RL-H06` supervisor. |
| `TM-HCM-07` | `FacilityReservation` | **Unauthorized or Overlapping Facility Reservation**. | Disrupted classes/events; space hijacking. | Role-gated booking + `RL-H05` approval + PostgreSQL exclusion constraint + `MOD-03` overlay (`TS-HCM-014`). | Overlap `409` spikes & unapproved booking attempts. | Cancel unauthorized slot; notify affected unit via `MOD-13`. |
| `TM-HCM-08` | Occupancy & Inspection Data | **Data Tampering** (altering past check-in/out or room condition records). | Fraudulent deposit deductions or lost stay history. | Immutable append-only inspections & closed occupancy records; `ETag` concurrency. | Hash mismatch in `CampusAuditEvent` before/after hashes. | Freeze record; restore from verified PITR backup. |
| `TM-HCM-09` | Maintenance / Complaint Attachments | **Insecure File References** (path traversal, public bucket, malware). | Unauthorized file access or malware spread. | Opaque UUID storage keys (`MOD-01`/`MOD-19`), malware scan, MIME whitelist, short-lived signed URLs. | Integrity/checksum mismatch alert in `MOD-19`. | Quarantine object; block download; rotate signed key. |
| `TM-HCM-10` | Reports & Exports | **Unauthorized Bulk Exports** of resident rosters or visitor logs. | Mass PII exfiltration. | Explicit export permission, rate limits, watermarking, total block on raw visitor PII bulk dumps. | High-row-count `REPORT_EXPORTED` SIEM alert. | Suspend export token; conduct audit review (`RL-H10`). |
| `TM-HCM-11` | `CampusAuditEvent` | **Audit Manipulation** (attempting to erase allocation or access trails). | Cover-up of policy violations. | `REVOKE UPDATE, DELETE` at DB layer; SHA-256 `prev_event_hash` chain; real-time `MOD-19` SIEM sink. | Automated hash-chain continuity verifier alert. | Declare critical security incident; cross-verify against SIEM copy. |
| `TM-HCM-12` | Multi-Hostel Data | **Cross-Hostel Data Exposure** between wardens/admins of different hostels. | Breach of hostel administrative boundaries. | Mandatory `hostel_id IN assigned_hostels` query predicate enforced in service middleware (`TS-HCM-017`). | Cross-hostel `403` access alert in `MOD-19`. | Audit assignment table; revoke misconfigured scopes. |

### 32.2 Privacy, Encryption & Legal Confirmation Boundaries

- **Encryption:** TLS 1.3 in transit; full-volume encryption at rest; application-level AES-256-GCM (`MOD-19` KMS) for encrypted resident emergency contacts and visitor PII.
- **Data Minimization & Statutory Context (`SRC-HCM-004`):** Aligned conceptually with India's **DPDP Act 2023** (`E1`) for purpose limitation, minimal visitor data collection, and automated purge. Formal legal review by MSUB Legal Cell is required prior to production deployment (`ORQ-HCM-008`).

---

## 33. Audit and Data Governance

1. **Tamper-Evident Audit Chain:** Every allocation, transfer, check-in/out, maintenance lock, facility closure, visitor access, complaint escalation, and export writes a hash-chained `CampusAuditEvent`.
2. **Retention & Legal Hold:** Occupancy and maintenance histories follow institutional archival schedules; visitor personal fields auto-purge after configurable retention unless locked under an active `LEGAL_HOLD`.
3. **Quarterly Access Reviews:** Periodic reconciliation of `HostelAdministratorAssignment` and `RL-H07` service-provider accounts revokes expired tenures promptly.

---

## 34. Non-Functional Requirements

All targets below are explicitly labeled **Proposed Target (`E4`)** versus **Verified Platform Capability**.

| ID | Category | Measurable Requirement | Status / Classification |
|---|---|---|---|
| `NFR-HCM-001` | **Performance (Read Latency)** | `p95` latency <= `250 ms` for bed availability, facility availability, and hostel directory queries. | Proposed Target (`E4`) |
| `NFR-HCM-002` | **Performance (Transactional Write)** | `p95` latency <= `500 ms` for locked bed allocations, check-ins, and facility reservation confirmations. | Proposed Target (`E4`) |
| `NFR-HCM-003` | **Availability** | >= `99.5%` availability during peak academic-year hostel intake and check-in windows. | Proposed Target (`E4`) |
| `NFR-HCM-004` | **Scalability** | Support >= `35,000` university users, >= `500` concurrent allocation/application requests, and multi-campus facility catalogues without lock starvation. | Proposed Target (`E4`) |
| `NFR-HCM-005` | **Reliability & Idempotency** | `100%` of state-changing allocation, check-in/out, reservation, and `MOD-05` demand calls are idempotent via `Idempotency-Key`. | Proposed Target (`E4`) |
| `NFR-HCM-006` | **Data Consistency** | Zero double bed assignments, zero over-capacity rooms, and zero overlapping confirmed facility reservations under concurrent load (`ACID` + DB constraints). | Proposed Target (`E4`) |
| `NFR-HCM-007` | **Security** | TLS 1.3, AES-256-GCM for sensitive contact/visitor fields, mTLS for `MOD-05` webhooks, step-up MFA for `RL-H09`, and strict cross-hostel isolation. | Proposed Target (`E4`, aligned with `SECURITY_ARCHITECTURE.md`) |
| `NFR-HCM-008` | **Privacy** | Zero biometric/surveillance telemetry; automated visitor PII purge; zero `Tier 3`/`Tier 4` data in AI/RAG indexes. | Proposed Target (`E4`, aligned with `DATA_CLASSIFICATION.md`) |
| `NFR-HCM-009` | **Accessibility (Functional Text)** | Future frontend consumers of `MOD-10` APIs must support WCAG 2.1 AA semantics, multilingual labels (EN/GU/HI), and searchable facility accessibility attributes. | Proposed Target (`E4`) |
| `NFR-HCM-010` | **Maintainability** | Campuses, hostels, rooms, categories, and SLA rules configurable without code deployments; OpenAPI 3.1 contract checked in CI. | Proposed Target (`E4`) |
| `NFR-HCM-011` | **Interoperability** | REST/JSON + RFC 9457 Problem Details; acyclic integration contracts with `MOD-01`–`MOD-19`. | Proposed Target (`E4`, aligned with `API_ARCHITECTURE.md`) |
| `NFR-HCM-012` | **Auditability & Recovery** | `100%` hash-chained audit logging (`CampusAuditEvent`); daily encrypted backups + WAL PITR (`RPO <= 15 min`, `RTO <= 4 hours`). | Proposed Target (`E4`, aligned with `BACKUP_AND_RECOVERY.md`) |
| `NFR-HCM-013` | **Validator & Test Parity** | Specification passes `tools/project_validator.py --strict-clean` (`0` errors, `0` warnings) and repository unit test suite (`11/11` tests). | **Verified Platform Capability** (Executed on current repo) |

---

## 35. Reporting and Analytics

`MOD-18` remains the owner of university-wide analytics; `MOD-10` provides scoped operational reports and publishes anonymized aggregates to `MOD-18`.

| Report ID | Report Name | Authorized Audience | Data Sources | Filters | Aggregation | Privacy & Export Controls |
|---|---|---|---|---|---|---|
| `RPT-HCM-01` | Hostel Occupancy Report | `RL-H02`, `RL-H03`, `RL-H09`, `RL-H10` | `OccupancyRecord`, `Bed`, `Room` | Campus, hostel, block, session | Occupied vs. capacity counts & % | Hostel-scoped; audited CSV/JSON |
| `RPT-HCM-02` | Available Bed Summary | `RL-H02`, `RL-H03`, `RL-H04`, `RL-H09` | `Bed`, `Room` | Hostel, floor, room type, accessible | Vacant, reserved, locked counts | Hostel-scoped; no resident PII |
| `RPT-HCM-03` | Allocation Status Report | `RL-H02`, `RL-H04`, `RL-H09`, `RL-H10` | `AccommodationAllocation`, `HostelApplication` | Session, hostel, status, `MOD-05` fee status | Stage-wise counts | Masked PII in aggregate exports |
| `RPT-HCM-04` | Waiting-List Summary | `RL-H02`, `RL-H04`, `RL-H09` | `WaitlistEntry` | Session, hostel, category | Active, promoted, expired counts | Scoped; audited |
| `RPT-HCM-05` | Room Utilization Report | `RL-H02`, `RL-H03`, `RL-H09`, `RL-H10` | `Room`, `OccupancyRecord` | Hostel, block, session | Utilization % & vacancy days | Aggregate; audited |
| `RPT-HCM-06` | Hostel Maintenance Summary | `RL-H02`, `RL-H03`, `RL-H06`, `RL-H09` | `HostelMaintenanceRequest`, `MaintenanceActivity` | Hostel, category, priority, period | Open, closed, reopened, MTTR | Operational only; audited |
| `RPT-HCM-07` | Pending Maintenance Requests | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H06` | `HostelMaintenanceRequest`, `MaintenanceAssignment` | Priority, SLA status, assignee | Aging buckets & overdue list | Scoped queue; audited |
| `RPT-HCM-08` | Campus Facility Availability | `RL-H05`, `RL-H08`, `RL-H09` | `Facility`, `FacilityReservation`, `MOD-03` | Campus, category, date window | Free vs. booked slot summary | Public/Internal only |
| `RPT-HCM-09` | Facility Utilization Report | `RL-H05`, `RL-H09`, `RL-H10` | `Facility`, `FacilityReservation` | Campus, category, `org_unit_ref`, term | Booked hours vs. available hours | Aggregate; feeds `MOD-18` |
| `RPT-HCM-10` | Reservation Status Report | `RL-H05`, `RL-H08`, `RL-H09` | `FacilityReservation` | Facility, status, date range | Pending, confirmed, cancelled counts | Scoped; audited |
| `RPT-HCM-11` | Visitor Record Summary | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H09`, `RL-H10` | `VisitorRegistration` | Hostel/building, date range | **Strictly anonymized daily/monthly counts** | **Zero visitor names/contacts in summary** |
| `RPT-HCM-12` | Complaint Resolution Report | `RL-H02`, `RL-H03`, `RL-H05`, `RL-H09`, `RL-H10` | `HostelComplaint`, `ComplaintResolution` | Hostel/facility, category, SLA, rating | Resolution rate, MTTR, avg satisfaction | Masks complainant PII in aggregates |
| `RPT-HCM-13` | Operational Status History | `RL-H05`, `RL-H09`, `RL-H10` | `FacilityStatusHistory` | Entity type, campus/hostel, date range | Chronological status transitions | Read-only audit export |

---

## 36. Error Handling

All errors return **RFC 9457 Problem Details** (`application/problem+json`) with `correlation_id` and zero stack traces or internal file paths.

| HTTP Status | Error Code | Trigger Scenario | System Behavior |
|---|---|---|---|
| `400 Bad Request` | `invalid-request` | Malformed JSON, missing `Idempotency-Key`, invalid date range (`end_at <= start_at`). | Reject without mutation. |
| `401 Unauthorized` | `unauthenticated` | Missing/expired JWT, missing MFA step-up, invalid `MOD-05` webhook signature. | Reject and log security event. |
| `403 Forbidden` | `forbidden-policy` | Cross-hostel access (`TS-HCM-017`), `RL-H11` allocation attempt (`TS-HCM-011`), `RL-H07` self-close, unauthorized visitor read (`TS-HCM-015`). | Reject and emit `MOD-19` security alert where high-severity. |
| `404 Not Found` | `resource-not-found` | Non-existent campus, hostel, room, bed, or scoped hidden record. | Return opaque `404`. |
| `409 Conflict` | `state-or-capacity-conflict` | Duplicate hostel code (`TS-HCM-002`), double bed allocation (`TS-HCM-004`/`012`), reservation overlap (`TS-HCM-014`), invalid check-out (`TS-HCM-008`), closing occupied room. | Roll back transaction cleanly with explicit conflict code. |
| `412 Precondition Failed` | `optimistic-lock-conflict` | Stale `If-Match` `ETag` on concurrent draft edit. | Prompt client refresh before retry. |
| `422 Unprocessable Entity` | `domain-validation-failed` | Invalid room capacity (`TS-HCM-003`), allocation to inactive/locked room (`TS-HCM-005`/`006`), biometric field in visitor payload, booking closed facility (`TS-HCM-016`). | Return field-level validation diagnostics. |
| `502 / 503` | `upstream-unavailable` | `MOD-02`/`03`/`05` temporarily unreachable (`TS-HCM-018`). | Route verification to `PENDING_VERIFICATION`; queue `MOD-05` outbox retries. |

---

## 37. Testing Strategy

### 37.1 Verification Layers

1. **Functional & Inventory Capacity Testing:** Automated pytest suites validating all `99` FRs, `Room.max_bed_capacity`, bed registration caps, and operational status transitions.
2. **Concurrency & Conflict Testing:** Parallel async load tests verifying `SELECT ... FOR UPDATE`, partial `UNIQUE(bed_id)`, and PostgreSQL exclusion constraints on `FacilityReservation`.
3. **RBAC, Cross-Hostel & Privacy Testing:** Negative authorization tests proving cross-hostel isolation, `RL-H11` non-allocation, `RL-H07` non-self-close, and visitor PII protection.
4. **Integration & Resilience Testing:** Mocked `MOD-02`/`03`/`05` contract tests validating signed webhooks, outbox retries, and graceful degradation on upstream outages.

### 37.2 Synthetic Test Scenarios (`TS-HCM-001`–`TS-HCM-018`)

All test cases below use **100% synthetic data** (zero real MSUB hostel names, capacities, or student/visitor records) and are currently **`Planned` (Not Executed — documentation phase only)**.

| Test ID | Scenario | Linked FRs | Synthetic Input & Action | Expected Verification Outcome | Status |
|---|---|---|---|---|---|
| `TS-HCM-001` | **Valid Hostel Creation** | `FR-HCM-001` | `RL-H09` creates synthetic hostel `SYN-HST-01` under `SYN-CMP-01`. | Returns `201`, status `DRAFT`, initial `HostelProfile` `v1`, `HOSTEL_CREATED` audited. | `Planned` |
| `TS-HCM-002` | **Duplicate Hostel Identifier** | `FR-HCM-001` | `RL-H09` submits second hostel with duplicate code `SYN-HST-01`. | Rejected (`409 Conflict`); existing record untouched. | `Planned` |
| `TS-HCM-003` | **Invalid Room Capacity** | `FR-HCM-012`, `013` | `RL-H02` attempts room with `max_bed_capacity = 0` and adding 3rd bed to 2-bed room. | Both rejected (`422 Unprocessable Entity`). | `Planned` |
| `TS-HCM-004` | **Duplicate Bed Allocation** | `FR-HCM-014`, `029` | `RL-H04` attempts allocating `SYN-BED-101A` already `RESERVED` to `SYN-STU-001`. | Blocked (`409 Conflict`) by partial unique constraint; zero double allocation. | `Planned` |
| `TS-HCM-005` | **Allocation to Inactive Room** | `FR-HCM-016`, `028` | `RL-H04` attempts allocating bed inside `INACTIVE` room `SYN-RM-204`. | Rejected (`422`); bed remains unallocated. | `Planned` |
| `TS-HCM-006` | **Allocation During Maintenance Closure** | `FR-HCM-015`, `028` | Room `SYN-RM-105` set `MAINTENANCE_LOCKED`; `RL-H04` attempts allocation. | Rejected (`422`); room excluded from availability API. | `Planned` |
| `TS-HCM-007` | **Valid Check-In** | `FR-HCM-037`, `038` | `RL-H03` checks in `SYN-STU-001` with `CONFIRMED_FOR_CHECKIN` + `CHECK_IN` inspection. | `CheckInRecord` & `OccupancyRecord` (`ACTIVE`) created; bed transitions to `OCCUPIED`. | `Planned` |
| `TS-HCM-008` | **Invalid Check-Out** | `FR-HCM-040`, `042` | `RL-H03` attempts check-out on already `CHECKED_OUT` occupancy `SYN-OCC-009`. | Rejected (`409 Conflict`); zero duplicate `MOD-05` refund trigger. | `Planned` |
| `TS-HCM-009` | **Room Transfer** | `FR-HCM-033`, `034` | `RL-H03` approves intra-hostel move from `SYN-BED-101A` to `SYN-BED-102B` (`AVAILABLE`). | Old bed released (`AVAILABLE`), new bed `OCCUPIED` atomically. | `Planned` |
| `TS-HCM-010` | **Occupancy History Preservation** | `FR-HCM-043` | Audit query inspects `SYN-STU-001` after transfer and check-out; `DELETE` attempted. | Full effective-dated `BedAssignment` & `OccupancyRecord` chain intact; `DELETE` blocked. | `Planned` |
| `TS-HCM-011` | **Unauthorized Room Allocation** | `FR-HCM-029`, `SoD-HCM-04` | `RL-H11` System Admin and `RL-H01` Student attempt `POST /api/v1/hostels/allocations`. | Both denied (`403 Forbidden`); `MOD-19` security alert emitted. | `Planned` |
| `TS-HCM-012` | **Concurrent Bed Allocation** | `FR-HCM-014`, `029` | 10 parallel `POST /allocations` target identical `AVAILABLE` bed `SYN-BED-301A`. | Exactly `1` succeeds (`201`); `9` fail cleanly (`409 Conflict`); zero deadlocks. | `Planned` |
| `TS-HCM-013` | **Maintenance Request Lifecycle** | `FR-HCM-055`–`059` | `RL-H01` reports leak -> `RL-H06` assigns `RL-H07` -> `RL-H07` tries self-close -> `RL-H03` verifies & closes. | `RL-H07` self-close blocked (`403`); `RL-H03` closure succeeds & logs full history. | `Planned` |
| `TS-HCM-014` | **Facility Reservation Conflict** | `FR-HCM-067`, `068` | Two overlapping bookings submitted for `SYN-HALL-01` (10:00–12:00 & 11:00–13:00). | First confirmed (`201`); second rejected (`409 Conflict`) by exclusion constraint. | `Planned` |
| `TS-HCM-015` | **Unauthorized Visitor Record Access** | `FR-HCM-079` | Unrelated `RL-H01`, cross-hostel `RL-H03`, and `RL-H11` request `GET /visitors`. | All denied (`403`); every denied attempt logged in `CampusAuditEvent`. | `Planned` |
| `TS-HCM-016` | **Campus Facility Closure** | `FR-HCM-069` | `RL-H05` sets `SYN-HALL-01` to `CLOSED_MAINTENANCE`; `RL-H08` attempts booking. | Booking rejected (`422`); existing upcoming holders alerted via `MOD-13`. | `Planned` |
| `TS-HCM-017` | **Cross-Hostel Data Isolation** | `FR-HCM-054` | Warden assigned strictly to `SYN-HST-01` queries roster/rooms of `SYN-HST-02`. | Denied (`403 Forbidden`); zero rows leaked across hostel boundary. | `Planned` |
| `TS-HCM-018` | **Integration Service Failure** | `FR-HCM-021`, `031` | `MOD-02`/`03` returns `503` on submit; `MOD-05` returns `503` on fee demand. | Application routes to `PENDING_VERIFICATION` (not rejected); `MOD-05` demand queues idempotent retry. | `Planned` |

---

## 38. Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-HCM-001` | Zero fabricated MSUB hostel names, room counts, fees, or campus inventories; all structures are configurable master data. | Spec & schema audit. |
| `AC-HCM-002` | `100%` prevention of double bed assignments and over-capacity rooms under concurrent load. | `TS-HCM-003`, `004`, `012`. |
| `AC-HCM-003` | Inactive and `MAINTENANCE_LOCKED` rooms are strictly unallocatable and excluded from availability feeds. | `TS-HCM-005`, `006`. |
| `AC-HCM-004` | `MOD-05` financial boundary strictly enforced: `MOD-10` emits demands/refund triggers and unlocks check-in strictly via signed `MOD-05` webhooks. | `TS-HCM-007`, `008`, `018`. |
| `AC-HCM-005` | Cross-hostel isolation (`RL-H02`/`RL-H03`) and `SoD-HCM-01`–`04` (`RL-H11` non-allocation, `RL-H07` non-self-close) pass all negative tests. | `TS-HCM-011`, `013`, `017`. |
| `AC-HCM-006` | Intra-hostel vs. inter-hostel transfer authority separation and immutable occupancy history verified. | `TS-HCM-009`, `010`. |
| `AC-HCM-007` | Shared facility reservations enforce zero overlap against both bookings and read-only `MOD-03` timetable blocks. | `TS-HCM-014`, `016`. |
| `AC-HCM-008` | Visitor registration is opt-in, excludes biometrics/surveillance, encrypts PII, restricts reads, and auto-purges on retention expiry. | `TS-HCM-015` + schema audit. |
| `AC-HCM-009` | Operational complaints link cleanly to maintenance tickets, support SLA escalation, and route sensitive welfare cases to `MOD-09`. | `WF-HCM-22` functional test. |
| `AC-HCM-010` | Emergency accommodation relocation moves active residents atomically while locking affected rooms. | `WF-HCM-23` functional test. |
| `AC-HCM-011` | Tamper-evident `CampusAuditEvent` hash chain captures all critical operations without leaking raw visitor PII. | Audit continuity verification. |
| `AC-HCM-012` | Specification passes `project_validator.py --strict-clean` (`0` errors, `0` warnings) and repository unit tests (`11/11`). | Executed CLI validation. |

---

## 39. Dependencies

| Dependency | Type | Required Capability | Impact if Delayed |
|---|---|---|---|
| `MOD-01` (Core Platform) | Hard Upstream | OIDC/JWT auth, MFA step-up, encrypted attachment storage. | Blocks all API calls and photo uploads. |
| `MOD-02` & `MOD-03` | Hard Upstream | Read-only admission/enrolment status & academic timetable slots. | Verification routes to manual `PENDING_VERIFICATION`; timetable overlay falls back to manual check. |
| `MOD-05` (Fee & Financial) | Hard Downstream | `POST /api/v1/finance/demands`, signed payment confirmation webhooks, vacate deposit refunds. | Allocations can be offered, but automated fee-clearance check-in stalls. |
| `MOD-08` (Department) | Medium Upstream | Canonical `org_unit_id` & leadership feed (`FR-DEPT-055`). | Departmental reservations/endorsements fall back to central admin. |
| `MOD-09` (Welfare) | Low Upstream | Optional priority/waiver boolean flag & confidential welfare redirect target. | Standard screening proceeds without priority flag. |
| `MOD-13`, `MOD-17`, `MOD-18`, `MOD-19` | Platform Services | Notifications, central governance authority refs, analytics sink, KMS/SIEM. | Alerts/analytics queue in outbox; KMS/authority checks fail-closed. |

---

## 40. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| `RSK-HCM-01` | Concurrent intake bursts causing race conditions on popular hostel rooms/beds. | High | Critical | `SELECT ... FOR UPDATE` deterministic lock ordering + partial `UNIQUE(bed_id)` DB constraint. |
| `RSK-HCM-02` | Unverified MSUB hostel rules, quotas, or capacities hardcoded into the platform. | Medium | High | 100% configurable master data & eligibility engine; all unverified institutional details logged in `ORQ-HCM-001`–`012`. |
| `RSK-HCM-03` | Drift between `MOD-10` occupancy/vacate status and `MOD-05` hostel fee/deposit ledger. | Medium | High | Mandatory `Idempotency-Key`, signed `MOD-05` webhooks, outbox retries, and check-out refund trigger tracking. |
| `RSK-HCM-04` | Privacy backlash or DPDP breach from excessive visitor or resident tracking. | Low | Critical | Strict anti-surveillance ban (`FR-HCM-044`, `081`), opt-in visitor module, AES-256-GCM encryption, automated retention purge. |
| `RSK-HCM-05` | Shared auditorium/hall booking conflicts with academic classes (`MOD-03`). | Medium | Medium | Read-only `MOD-03` timetable slot overlay + PostgreSQL `EXCLUDE USING gist` non-overlap constraint. |
| `RSK-HCM-06` | Stale ghost occupancies when graduated/withdrawn students skip formal check-out. | Medium | Medium | Consume `MOD-03` `enrolment.status_changed` alerts (`FR-HCM-045`) flagging wardens for timely follow-up. |

---

## 41. Implementation Roadmap

Documentation-only phased plan (zero software implemented in this milestone):

| Phase | Phase Name | Key Deliverables | Dependencies | Primary Risks | Phase Acceptance Criteria |
|---|---|---|---|---|---|
| **Phase 1** | **Campus & Hostel Master Data** | `Campus`, `CampusLocation`, `Hostel`, `HostelProfile`, `HostelAdministratorAssignment`, `FacilityStatusHistory`, APIs `#1`–`#4`, `#7`–`#11`. | `MOD-01`, `MOD-08`, `MOD-17` stub | Scope creep on institutional metadata | `TS-HCM-001`, `TS-HCM-002`, `TS-HCM-017` pass cleanly. |
| **Phase 2** | **Building, Room & Bed Inventory** | `Building`, `BuildingBlock`, `Floor`, `Room`, `Bed`, `RoomAssetInventory`, APIs `#5`–`#6`, `#12`–`#15`. | Phase 1 | Capacity edge cases & lock states | `TS-HCM-003`, `TS-HCM-005`, `TS-HCM-006` pass; zero capacity overrun. |
| **Phase 3** | **Hostel Application & Allocation** | `HostelApplication`, `ApplicationStatusHistory`, `AllocationReview`, `WaitlistEntry`, `AccommodationAllocation`, `BedAssignment`, APIs `#16`–`#25`. | Phase 2, `MOD-02`/`03`/`05` contracts | Peak concurrency races & `MOD-05` timeouts | `TS-HCM-004`, `TS-HCM-011`, `TS-HCM-012`, `TS-HCM-018` pass. |
| **Phase 4** | **Occupancy & Accommodation Lifecycle** | `OccupancyRecord`, `CheckInRecord`, `CheckOutRecord`, `RoomConditionInspection`, `RoomTransferRequest`, `AccommodationRenewal`, `EmergencyRelocationRecord`, APIs `#26`–`#32`. | Phase 3, `MOD-05` deposit refund hook | Orphan bed locks during transfers/check-outs | `TS-HCM-007`, `TS-HCM-008`, `TS-HCM-009`, `TS-HCM-010` pass. |
| **Phase 5** | **Hostel Maintenance & Service Management** | `HostelMaintenanceRequest`, `MaintenanceAssignment`, `MaintenanceActivity`, `MaintenanceSchedule`, `CampusServiceRequest`, APIs `#33`–`#35`. | Phase 2, `MOD-13` | `RL-H07` scope leaks & SLA tracking gaps | `TS-HCM-013` passes; `SoD-HCM-02` verified. |
| **Phase 6** | **Campus Facility & Reservation Management** | `FacilityCategory`, `Facility`, `FacilityReservation`, APIs `#36`–`#40`, read-only `MOD-03` timetable overlay. | Phase 2, `MOD-03` timetable feed, `MOD-08` | Double bookings against academic classes | `TS-HCM-014`, `TS-HCM-016` pass; exclusion constraint verified. |
| **Phase 7** | **Visitor & Complaint Management** | `VisitorRegistration`, `HostelComplaint`, `ComplaintResolution`, `HostelNotice`, APIs `#41`–`#43`, automated visitor purge job. | Phases 4 & 5, `MOD-09` redirect, `MOD-19` KMS | Visitor PII leakage or retention misses | `TS-HCM-015` passes; encrypted PII & auto-purge verified. |
| **Phase 8** | **Reporting, Integration & Security Hardening** | `RPT-HCM-01`–`RPT-HCM-13`, API `#44`, `MOD-18` anonymized KPI sync, `CampusAuditEvent` hash-chain verifier, OWASP API pen-test, DPDP legal sign-off. | Phases 1–7, `MOD-18`, `MOD-19` SIEM | Unresolved institutional open questions | All `13` reports reconcile; security audit & PITR DR verified. |

---

## 42. Open Questions

| ID | Open Institutional / Governance Question | Affected Area | Owner Needed |
|---|---|---|---|
| `ORQ-HCM-001` | What is the exact official inventory of MSUB Halls of Residence, blocks, room types, and verified bed capacities? | Hostel & Room Inventory (`Sections 10, 11`) | MSUB Chief Warden Office |
| `ORQ-HCM-002` | What formal eligibility, merit, distance, and faculty-quota rules govern new hostel admissions and renewals? | Eligibility & Allocation (`Section 13`) | MSUB Halls of Residence / Syndicate |
| `ORQ-HCM-003` | Is faculty/department endorsement (`RL-H08`) mandatory prior to hostel application submission for all or selected faculties? | Application Verification (`FR-HCM-024`) | MSUB Chief Warden & Faculty Deans |
| `ORQ-HCM-004` | What official acceptance and `MOD-05` fee-payment window duration (e.g., 7 days vs. configurable) applies after allotment? | Allocation Acceptance (`FR-HCM-031`) | MSUB Chief Warden & Accounts (`MOD-05`) |
| `ORQ-HCM-005` | What exact refundable hall deposit forfeiture/unclaimed-refund timeline and damage-assessment rules apply upon check-out? | Check-Out & `MOD-05` Refund (`FR-HCM-041`, `042`) | MSUB Accounts (`MOD-05`) & Chief Warden |
| `ORQ-HCM-006` | Does MSUB require an opt-in digital visitor registration workflow for specific hostels/buildings, and under what hours/approval rules? | Visitor Management (`Section 22`) | MSUB Chief Warden & Campus Security Governance |
| `ORQ-HCM-007` | What official SLA targets govern maintenance priorities (`CRITICAL_SAFETY` to `LOW`) and operational complaint escalations? | Maintenance & Complaints (`Sections 19, 23`) | MSUB Estate / Engineering Section & DSW |
| `ORQ-HCM-008` | What formal DPDP Act 2023 retention periods apply to visitor logs, check-in records, and occupancy histories? | Privacy & Retention (`Section 32, 33`) | MSUB Legal Cell & Registrar |
| `ORQ-HCM-009` | Which specific campus auditoriums, seminar halls, sports venues, and laboratories will be centrally reservable vs. department-managed? | Shared Facility Reservation (`Section 21`) | MSUB Estate Office & Faculty Deans (`MOD-08`) |
| `ORQ-HCM-010` | Will `MOD-10` integrate with or migrate historical data from the existing vendor-hosted `hostels.msubaroda.ac.in` portal (`SRC-HCM-001`)? | Migration & Interoperability (`Section 31`) | MSUB Computer Centre & Chief Warden |
| `ORQ-HCM-011` | Under what documented policy conditions (if any) is `MOD-06` academic attendance required for hostel accommodation renewal? | `MOD-06` Integration (`Section 31`) | MSUB Academic Section & Chief Warden |
| `ORQ-HCM-012` | What formal emergency-relocation authorization protocol governs rapid student relocation during structural or weather incidents? | Emergency Relocation (`FR-HCM-036`) | MSUB Chief Warden & Central Admin (`MOD-17`) |

---

## 43. Research and Evidence Register

Research sources below ground realistic university accommodation and campus facility workflows only; **they are not used to fabricate unverified MSUB hostel capacities, room counts, fees, or campus inventories.**

| Source ID | Title | Publishing Authority | URL | Access Date | Evidence Class | Relevant Finding | Limitations |
|---|---|---|---|---|---|---|---|
| `SRC-HCM-001` | MSU Halls of Residence Portal & Rules and Regulations PDF | The Maharaja Sayajirao University of Baroda (Halls of Residence) | `https://hostels.msubaroda.ac.in/` | `2027-01-01` | **`E1`** | Confirms Chief Warden / Deputy Chief Warden / Warden governance hierarchy, separation between intra-hostel room change (Warden) and inter-hostel transfer (Chief Warden + fee clearance), refundable hall deposit context, and separate mess contractor management. | Exact current hostel capacities, room counts, and AY 2026–27 fee schedules are not inventoried here and remain configurable (`ORQ-HCM-001`–`005`). |
| `SRC-HCM-002` | MSUB Central Facilities — Halls of Residence, Auditoriums/Halls & Sports Facilities | The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/CentralFacilities/114` | `2027-01-01` | **`E1`** | Confirms central university facility categories including Halls of Residence administration, sports/fitness facilities (`/CentralFacilities/121`), and central/faculty auditoriums (`/CentralFacilities/119`), motivating unified campus directory and shared booking. | Public directory does not expose real-time booking rules, capacities, or maintenance SLAs (`ORQ-HCM-007`, `009`). |
| `SRC-HCM-003` | Compendium of UGC Regulations (1957–2023) — Campus & Hostel Infrastructure Benchmarks | University Grants Commission (UGC), Government of India | `https://www.ugc.gov.in/e-book/UGC_Regulation/files/basic-html/page133.html` | `2027-01-01` | **`E1`** | Highlights barrier-free accessibility approach and fire-safety equipment readiness as core higher-education residential and campus facility standards, grounding `MOD-10` accessibility metadata and safety inspections. | Applies broadly as national HEI benchmark; MSUB-specific estate/fire-safety SOPs require local confirmation. |
| `SRC-HCM-004` | The Digital Personal Data Protection Act, 2023 | Ministry of Electronics & Information Technology (MeitY), Government of India | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` | **`E1`** | Establishes purpose-limitation, data-minimization, security-safeguard, and storage-limitation principles governing resident accommodation and visitor registration records. | Institutional retention periods and consent text require formal MSUB Legal Cell review (`ORQ-HCM-008`). |
| `SRC-HCM-005` | MSU DI Foundation v1.0.0 & Modules `MOD-02`–`MOD-09` Specifications | MSU DI Independent R&D Repository (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` | **`E4`** | Establishes verified internal contracts: `MOD-05` `fee_demands` & deposit refunds (`FR-FIN-005`, `013`, `024`, `047`), `MOD-08` `org_unit_id` & `ORQ-DEPT-009` shared facility boundary, `Tier 1`–`Tier 4` classification, and RFC 9457 API conventions. | Independent prototype architecture; not an official MSUB specification. |

---

## 44. Traceability Matrix

| Domain / Category | Functional Requirements | Core Entities | API Endpoints | Workflows | Synthetic Test Cases |
|---|---|---|---|---|---|
| **A. Hostel Master Management** | `FR-HCM-001`–`009` | `Hostel`, `HostelProfile`, `FacilityStatusHistory` | `#7`–`#10` | `WF-HCM-01`–`03` | `TS-HCM-001`, `002` |
| **B. Building & Room Inventory** | `FR-HCM-010`–`018` | `Building`, `BuildingBlock`, `Floor`, `Room`, `Bed`, `RoomAssetInventory` | `#5`–`#6`, `#12`–`#15` | `WF-HCM-04`–`06` | `TS-HCM-003`, `005`, `006` |
| **C. Hostel Application** | `FR-HCM-019`–`027` | `HostelApplication`, `ApplicationStatusHistory`, `AllocationReview`, `WaitlistEntry` | `#16`–`#21` | `WF-HCM-07`–`09` | `TS-HCM-018` |
| **D. Allocation Management** | `FR-HCM-028`–`036` | `AccommodationAllocation`, `BedAssignment`, `RoomTransferRequest`, `AccommodationRenewal`, `EmergencyRelocationRecord` | `#22`–`#25`, `#29`–`#32` | `WF-HCM-10`, `11`, `14`, `15`, `23` | `TS-HCM-004`, `009`, `011`, `012` |
| **E. Occupancy Management** | `FR-HCM-037`–`045` | `OccupancyRecord`, `CheckInRecord`, `CheckOutRecord`, `RoomConditionInspection` | `#26`–`#28` | `WF-HCM-12`, `13` | `TS-HCM-007`, `008`, `010` |
| **F. Hostel Administration** | `FR-HCM-046`–`054` | `HostelAdministratorAssignment`, `HostelNotice`, `CampusServiceRequest` | `#11`, `#28` | `WF-HCM-03` | `TS-HCM-017` |
| **G. Maintenance Management** | `FR-HCM-055`–`063` | `HostelMaintenanceRequest`, `MaintenanceAssignment`, `MaintenanceActivity`, `MaintenanceSchedule` | `#33`–`#35` | `WF-HCM-16`–`18` | `TS-HCM-013` |
| **H. Campus Facility Management** | `FR-HCM-064`–`072` | `Campus`, `CampusLocation`, `FacilityCategory`, `Facility`, `FacilityReservation` | `#1`–`#4`, `#36`–`#40` | `WF-HCM-19`, `20`, `24` | `TS-HCM-014`, `016` |
| **I. Visitor Management** | `FR-HCM-073`–`081` | `VisitorRegistration` | `#41`–`#42` | `WF-HCM-21` | `TS-HCM-015` |
| **J. Complaints & Service Requests** | `FR-HCM-082`–`090` | `HostelComplaint`, `ComplaintResolution`, `CampusServiceRequest` | `#43` | `WF-HCM-22` | `TS-HCM-013` |
| **K. Reporting & Audit** | `FR-HCM-091`–`099` | `CampusAuditEvent`, `FacilityStatusHistory` | `#44` | All (`WF-HCM-01`–`24`) | `TS-HCM-010`, `017` |

---

## 45. Glossary

| Acronym / Term | Expansion / Definition |
|---|---|
| **ABAC** | Attribute-Based Access Control (enforcing student ownership, hostel scoping, and ticket assignment). |
| **ACID** | Atomicity, Consistency, Isolation, Durability (database transaction guarantee for bed allocation and reservations). |
| **AES-256-GCM** | Authenticated symmetric encryption standard used for encrypted resident contact and visitor PII fields. |
| **DAG** | Directed Acyclic Graph (non-circular module dependency architecture across MSU DI). |
| **DPDP Act 2023** | Digital Personal Data Protection Act, 2023 (Government of India). |
| **ETag** | HTTP Entity Tag used with `If-Match` for optimistic concurrency control on application drafts. |
| **GiST Exclusion** | PostgreSQL Generalized Search Tree exclusion constraint preventing overlapping confirmed facility reservations. |
| **IDOR** | Insecure Direct Object Reference (mitigated via strict ABAC ownership/hostel scoping and UUIDv4 IDs). |
| **KMS** | Key Management Service (`MOD-19`). |
| **MFA** | Multi-Factor Authentication (mandatory step-up for `RL-H09` central governance actions). |
| **mTLS** | Mutual Transport Layer Security (enforced on `MOD-10` <-> `MOD-05` financial integration). |
| **MTTR** | Mean Time to Resolution (operational metric for maintenance and complaint reports). |
| **ORQ** | Open Research Question requiring formal institutional confirmation prior to production rollout. |
| **PITR** | Point-in-Time Recovery (PostgreSQL WAL backup strategy). |
| **RBAC** | Role-Based Access Control (`RL-H01`–`RL-H11`). |
| **RFC 9457** | Problem Details for HTTP APIs (standard structured error payload format). |
| **SIEM** | Security Information and Event Management (`MOD-19`). |
| **SLA** | Service Level Agreement (configurable operational turnaround target). |
| **SoD** | Separation of Duties (`SoD-HCM-01`–`SoD-HCM-04`). |
