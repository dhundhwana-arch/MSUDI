# MOD-11: Library Management — Software Requirements Specification (SRS)

## 1. Document Control

| Field | Value |
|---|---|
| **Document ID** | `MSU-DI-SRS-MOD-11` |
| **Development ID** | `MSU-DI-DEV-011` |
| **Module Name** | `MOD-11 — Library Management` |
| **Project** | `MSU DI — MSU DIGITAL INFRASTRUCTURE` (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`) |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Developer & Project Owner** | Divyesh Bambhaniya |
| **Version** | `1.0.0` |
| **Date** | `01 January 2027` |
| **Status** | Independent Research, Planning & Prototype Development (Documentation Only — Not Officially Endorsed) |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_11_LIBRARY_MANAGEMENT.md` |
| **PostgreSQL Schema** | `library` (planned logical schema; zero live university DB access) |
| **Primary Dependencies** | `MOD-01`, `MOD-02`, `MOD-03`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-09`, `MOD-10`, `MOD-13`, `MOD-15`, `MOD-17`, `MOD-18`, `MOD-19` |

### Mandatory Repository Inspection Summary

Before authoring `MOD-11`, the `MSU DI` repository (`main` branch) was inspected across Foundation documents (`docs/01_PROJECT_FOUNDATION/*`), System Requirements (`MASTER_SRS.md`, `USER_ROLES.md`), Architecture & Security specs (`API_ARCHITECTURE.md`, `DATA_CLASSIFICATION.md`, `SECURITY_ARCHITECTURE.md`), `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` (`WP-001`), and Modules `MOD-02` through `MOD-10`. Verified architectural contracts honored without modifying any existing files:

- **`MOD-05` Financial Boundary (`MODULE_05_FEE_FINANCIAL_MANAGEMENT.md`):** `MOD-05` owns library fee components (`FR-FIN-001`), overdue/lost-item fine settlement (`ORQ-FIN-008`), and vendor payment accounting. `MOD-11` emits signed fee/commitment references and clears holds strictly via verified `MOD-05` callbacks.
- **`MOD-10` & `MOD-08` Boundaries:** `MOD-10` owns physical campus/building locations; `MOD-08` owns canonical faculty/department `org_unit_id` records. `MOD-11` consumes both read-only without duplicating campus or organizational master data.
- **Research Context (`WP-001`, `SRC-008`):** Public MSUB documentation confirms a central library (Smt. Hansa Mehta Library) and faculty/institute libraries using `INFLIBNET SOUL / SOUL 2.0` automation. `MOD-11` therefore prioritizes configurable multi-branch support and MARC 21 / Dublin Core metadata interoperability without inventing actual branch inventories, collection sizes, subscription contracts, or circulation limits.

---

## 2. Executive Summary

`MOD-11 — Library Management` defines a modern, interoperable, and secure university knowledge-resource architecture for **MSU DI**. It unifies four core pillars under strict module ownership boundaries: (1) **Physical Library Operations**—multi-branch hierarchy, strict separation of work-level `BibliographicRecord` metadata from copy-level `PhysicalItem`/`AccessionRecord` holdings, configurable borrowing policies, concurrency-safe circulation, FIFO reservations, and periodic stock verification; (2) **Digital Library & Electronic Resource Management**—e-book/e-journal/database metadata cataloguing, subscription validity tracking, structured `LicenceMetadata`, and strict entitlement verification without bypassing publisher controls; (3) **Institutional Repository**—Dublin Core–aligned scholarly deposit workflows for theses, dissertations, and publications with mandatory `RightsDeclaration`, embargo enforcement, independent `RL-L08` vetting, versioned corrections, and SHA-256 digital fixity checks; and (4) **Acquisition & Collection Governance**—duplicate-checked purchase recommendations and non-financial order tracking cleanly integrated with `MOD-05` and `MOD-17`.

---

## 3. Purpose and Objectives

1. **Unified Multi-Faculty Discovery:** Provide a single, fast, faceted search experience across physical holdings, licensed e-resources, and institutional repository outputs without exposing unauthorized or embargoed content.
2. **Bibliographic & Copy-Level Rigor:** Maintain strict separation between publication metadata (`BibliographicRecord`) and owned physical copies (`PhysicalItem` + `AccessionRecord`), supporting MARC 21 and Dublin Core metadata mappings.
3. **Fair, Concurrency-Safe Circulation:** Enforce configurable membership categories, borrowing limits, FIFO reservation queues, and atomic row-locked checkouts (`SELECT ... FOR UPDATE`) preventing double-issued items.
4. **Copyright, Licensing & Privacy Protection:** Enforce publisher licence entitlements, repository `RightsDeclaration` and embargo controls, and patron borrowing-history privacy aligned with DPDP principles.
5. **Clean Ecosystem Integration:** Delegate financial fine/acquisition accounting to `MOD-05`, research project lifecycles to `MOD-15`, physical building master data to `MOD-10`, and university-wide BI to `MOD-18`.

---

## 4. Scope

`MOD-11` owns **19 core functional domains**:

1. Library master records (`Library`).
2. Library branch and collection metadata (`LibraryBranch`, `LibraryCollection`, `ShelfLocation`).
3. Normalized bibliographic catalogue (`BibliographicRecord`, `ResourceType`, `ResourceIdentifier`, `Creator`, `Contributor`, `Subject`).
4. Physical copy and permanent accession records (`PhysicalItem`, `AccessionRecord`, `ItemStatusHistory`).
5. Resource classification records (`ClassificationRecord`).
6. Library membership profiles and categories (`LibraryMembership`, `MembershipCategory`, `BorrowingPolicy`).
7. Circulation transactions and history (`Loan`, `LoanStatusHistory`).
8. FIFO reservation queues and pickup holds (`Reservation`, `ReservationQueueEntry`).
9. Overdue, lost-item, and damaged-item tracking (`OverdueRecord`, `LostItemRecord`, `DamagedItemRecord`).
10. Digital resource metadata catalogue (`DigitalResource`).
11. Electronic provider directory (`ElectronicProvider`).
12. Subscription metadata references (`SubscriptionReference`).
13. Structured copyright and publisher licence rules (`LicenceMetadata`).
14. Institutional repository items and versions (`RepositoryItem`, `RepositoryVersion`, `EmbargoPolicy`).
15. Repository submission, rights declaration, and review workflows (`RepositorySubmission`, `RightsDeclaration`, `RepositoryReview`).
16. Acquisition requests, vendor references, and non-financial order tracking (`AcquisitionRequest`, `VendorReference`, `AcquisitionOrderReference`).
17. Physical stock verification audits (`InventoryAudit`).
18. Library operational reporting and anonymized usage summaries (`UsageMetricSummary`, `RPT-LIB-01`–`RPT-LIB-13`).
19. Tamper-evident library audit history (`LibraryAuditEvent`).

---

## 5. Out-of-Scope

| Excluded Capability | Authoritative Owner | Boundary Rationale |
|---|---|---|
| Fine payment collection, vendor invoice payment, budget accounting, refunds | `MOD-05` (Fee & Financial Management) | `MOD-11` emits signed fee/commitment references and syncs settlement status via `MOD-05` webhooks. |
| Research project grants, PhD progression, patent/innovation lifecycle | `MOD-15` (Research & Innovation) | `MOD-11` stores published thesis/publication repository metadata and links `mod15_output_ref`. |
| Core authentication, SSO/SAML/OIDC IdP, encrypted object storage | `MOD-01` (Core Platform & Identity) | Consumed by `MOD-11`; never duplicates patron master identities. |
| Academic programmes, courses, student enrolment master records | `MOD-03` (Academic Management) | Consumed read-only for membership verification and syllabus tags. |
| Campus building master data, space reservations, general estate maintenance | `MOD-10` (Hostel & Campus Management) | `MOD-11` references canonical `MOD-10` building/location IDs. |
| Central procurement governance, vendor empanelment, statutory library ordinances | `MOD-17` (Central Administration & Governance) | `MOD-11` references `MOD-17` procurement and governance approvals. |
| University-wide BI dashboards and executive analytics | `MOD-18` (University Analytics) | `MOD-11` publishes anonymized KPIs; `MOD-18` owns enterprise BI. |
| Publisher authentication bypass, copyrighted full-text pirating/redistribution | Explicitly Prohibited | Strictly forbidden per Section 11 & Section 29 copyright/licence boundaries. |
| UI mockups, OPAC themes, HTML/CSS/React/Next.js frontend code | Deferred (Owner UI Phase) | Strictly excluded per Section 27 UI boundary. |

---

## 6. Terminology

| Term | Definition in `MOD-11` Context |
|---|---|
| **Bibliographic Record** | Work/publication-level metadata describing a title, authors, edition, publisher, identifiers, and subjects—independent of how many physical copies exist. |
| **Physical Item & Accession Record** | Copy-level record representing one specific owned physical book/volume with a globally unique permanent `accession_no` and barcode/RFID reference. |
| **Entitlement Verification** | Runtime check validating user identity (`MOD-01`), membership category, active `SubscriptionReference`, and `LicenceMetadata` before granting digital resource access. |
| **Rights Declaration (`RightsDeclaration`)** | Mandatory signed deposit attestation confirming authorship, chosen licence, and third-party copyright clearance before repository publication. |
| **Embargo (`EmbargoPolicy`)** | Time-bounded restriction hiding repository full-text files until a specified release date while optionally allowing public metadata discovery. |
| **Fixity Checksum** | Cryptographic SHA-256 hash stored on `RepositoryVersion` and periodically re-verified to guarantee long-term digital preservation integrity. |

---

## 7. Stakeholders and Roles

### 7.1 Role Definitions (`RL-L01`–`RL-L11`)

| Role ID | Role Name | Scope | MFA Required | Core Responsibilities | Explicit Prohibitions |
|---|---|---|---|---|---|
| `RL-L01` | **Student Member** | Self-Owned Records & Entitled Discovery | Optional | Search catalogue, view own loans/quotas, renew loans, place/cancel reservations, access entitled e-resources, submit thesis/repository deposits, suggest acquisitions. | Cannot view other patrons' loans, access unentitled licensed content, or self-approve repository deposits. |
| `RL-L02` | **Faculty Member** | Self-Owned Records, Course Tags & Deposits | Optional | All member discovery/circulation privileges per faculty policy, tag `MOD-03` course readings, submit scholarly repository deposits and acquisition recommendations. | Cannot view student loan histories, edit catalogue records, or approve acquisitions/publications. |
| `RL-L03` | **Library Administrator** | University / Assigned Library Network | Required | Create/configure libraries, branches, collections, borrowing policies, staff branch scopes; approve weeding and takedowns; run network reports. | Cannot bypass `MOD-05` financial accounting or self-approve financial vendor payments. |
| `RL-L04` | **Librarian** | Assigned Library Branch(es) | Required | Manage branch collections/shelves, approve circulation exceptions and recalls, handle inter-branch transfers, oversee inventory audits, review acquisition requests. | Scoped strictly to assigned branch(es); cannot alter global subscription licences or publish repository items unless also assigned `RL-L08`. |
| `RL-L05` | **Circulation Officer** | Assigned Branch Circulation Desk | Required | Activate/renew memberships, execute physical issue/return/renewal, manage reservation pickups, log overdue/lost/damaged items. | Cannot edit bibliographic metadata, publish repository items, or mark `MOD-05` fines paid manually. |
| `RL-L06` | **Cataloguing Officer** | Catalogue & Physical Accessioning | Required | Create/edit/merge `BibliographicRecord`, assign classifications, import MARC 21/DC metadata, accession physical copies and barcodes. | **Explicitly prohibited (`SoD-LIB-01`)** from approving repository publications, subscription licences, or financial acquisition orders. |
| `RL-L07` | **Digital Resource Administrator** | E-Resources & Subscriptions | Required | Manage `ElectronicProvider`, `DigitalResource`, `SubscriptionReference`, `LicenceMetadata`, renewal alerts, and aggregated usage imports. | Cannot execute physical circulation checkouts or post vendor payments in `MOD-05`. |
| `RL-L08` | **Repository Manager** | Institutional Repository | Required | Review `RepositorySubmission` metadata and `RightsDeclaration`, manage `EmbargoPolicy`, publish/version/withdraw `RepositoryItem`s, monitor fixity checks. | Cannot self-approve own authored deposits (`SoD-LIB-02`) or modify physical circulation records. |
| `RL-L09` | **Acquisition Officer** | Collection Development & Orders | Required | Review `AcquisitionRequest`s, manage `VendorReference`s, sync `AcquisitionOrderReference`s with `MOD-05`/`MOD-17`, receive shipments for accessioning. | Cannot execute vendor financial payouts (`MOD-05`) or approve repository publications. |
| `RL-L10` | **Library Auditor** | Read-Only Global Audit Scope | Required | Inspect immutable `AccessionRecord`s, `InventoryAudit`s, `LibraryAuditEvent` hash chains, circulation/fine reconciliation summaries, and licence records. | Strictly read-only; zero create, update, issue, publish, or delete privileges. |
| `RL-L11` | **System Administrator** | Infrastructure & Technical Ops Only | **Mandatory Step-Up** | Manage search indexing, backups, scheduled expiry/fixity jobs, and integration credentials. | **Explicitly prohibited (`SoD-LIB-04`)** from issuing books, publishing repository items, altering licences, or reading patron borrowing histories. |

### 7.2 RBAC Permission Matrix

Legend: `Y` Permitted (within scope), `S` Self/Assigned Only, `A` Approve/Publish, `X` Prohibited.

| Capability | `RL-L01` | `RL-L02` | `RL-L03` | `RL-L04` | `RL-L05` | `RL-L06` | `RL-L07` | `RL-L08` | `RL-L09` | `RL-L10` | `RL-L11` |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **Catalogue Read** | `Y` | `Y` | `Y` | `Y` | `Y` | `Y` | `Y` | `Y` | `Y` | `Y` | `X` (Biz) |
| **Membership Access** | `S` | `S` | `Y` | `S` | `S` | `X` | `X` | `X` | `X` | `Y` (RO) | `X` |
| **Circulation Operations** | `S` (Ren/Res) | `S` (Ren/Res) | `Y` (Exc) | `S` (Exc) | `S` | `X` | `X` | `X` | `X` | `Y` (RO) | **`X`** |
| **Physical Item Management** | `X` | `X` | `Y` | `S` | `S` (Cond) | `Y` (Acc) | `X` | `X` | `S` (Recv) | `Y` (RO) | `X` |
| **Metadata Modification** | `X` | `X` | `Y` | `S` | `X` | `Y` | `S` (Dig) | `S` (Repo) | `X` | `X` | `X` |
| **Repository Review** | `X` | `X` | `Y` (RO) | `X` | `X` | **`X`** | `X` | `Y` (COI) | `X` | `Y` (RO) | `X` |
| **Repository Publication** | `X` | `X` | `A` (Takedown) | `X` | `X` | **`X`** | `X` | `A` | `X` | `X` | **`X`** |
| **Acquisition Access** | `S` (Req) | `S` (Req) | `A` | `S` (Rev) | `X` | **`X`** | `S` (E-Res) | `X` | `Y` | `Y` (RO) | `X` |
| **Financial-Ref Visibility** | `S` (Own) | `S` (Own) | `Y` (RO) | `S` (RO) | `S` (RO) | `X` | `S` (Sub) | `X` | `S` (Ord) | `Y` (RO) | `X` |
| **Reporting** | `X` | `X` | `Y` | `S` | `S` | `S` | `S` | `S` | `S` | `Y` | `X` |
| **Audit Access** | `X` | `X` | `S` | `X` | `X` | `X` | `X` | `X` | `X` | `Y` (Global) | `Y` (Tech) |

### 7.3 Mandatory Separation of Duties (SoD) Rules

- **`SoD-LIB-01` (Catalogue–Repository–Acquisition Separation):** `RL-L06` (Cataloguing Officer) cannot approve institutional repository publications (`RL-L08`), subscription licences (`RL-L07`), or procurement orders (`RL-L09`/`MOD-05`).
- **`SoD-LIB-02` (Repository Self-Approval Prohibition):** No user (`RL-L08` or `RL-L03`) may review or approve their own authored `RepositorySubmission`.
- **`SoD-LIB-03` (Financial Separation):** No `MOD-11` role may mark a library fine or vendor invoice paid without a verified `MOD-05` signed webhook.
- **`SoD-LIB-04` (System Admin Non-Governance Guardrail):** `RL-L11` cannot issue/return books, publish/withdraw repository items, alter publisher licences, or read individual patron `Loan` histories.

---

## 8. Library Organizational Architecture

```mermaid
flowchart TD
    UNI["University Library Network"] --> CL["Central Library"]
    UNI --> FL["Faculty / School Libraries"]
    UNI --> DL["Department Libraries & Resource Centres"]
    CL --> PHY["Physical Collections (BibliographicRecord -> PhysicalItem / AccessionRecord)"]
    FL --> PHY
    DL --> PHY
    UNI --> DIG["Digital Collections (DigitalResource -> SubscriptionReference & LicenceMetadata)"]
    UNI --> REPO["Institutional Repository (Submission -> Rights -> Review -> Persistent URI)"]
    MOD01["MOD-01 Identity & Storage"] --> CIRC["MOD-11 Membership, Circulation & Discovery Engine"]
    MOD03["MOD-03 Enrolment & Courses (Read)"] --> CIRC
    MOD08["MOD-08 Department Org (Read)"] --> CIRC
    MOD10["MOD-10 Campus Locations (Read)"] --> CL
    PHY --> CIRC
    DIG -->|"Entitlement Verified"| CIRC
    REPO -->|"Linked Metadata"| MOD15["MOD-15 Research & Innovation"]
    CIRC -->|"Fine & Order Refs"| MOD05["MOD-05 Fee & Financial Ledger (Owner)"]
    CIRC --> MOD13["MOD-13 Notifications"]
    CIRC -->|"Anonymized KPIs"| MOD18["MOD-18 Analytics"]
    CIRC --> MOD19["MOD-19 Immutable Audit & KMS"]
```

---

## 9. Library Master Management

`MOD-11` models the multi-faculty library network (`Central`, `Faculty`, `Department`, `Specialized`) via configurable `Library`, `LibraryBranch`, `LibraryCollection`, `ShelfLocation`, and effective-dated `BorrowingPolicy` records (`FR-LIB-001`–`FR-LIB-010`). Branch locations reference `MOD-10` building IDs; departmental affiliations reference `MOD-08` `org_unit_id`s.

---

## 10. Bibliographic Catalogue

The catalogue strictly separates **work-level metadata** (`BibliographicRecord`, `ResourceIdentifier`, `Creator`, `Contributor`, `Subject`, `ClassificationRecord`) from **owned copies** (`PhysicalItem`) and **electronic access points** (`DigitalResource`). It supports books, e-books, journals, e-journals, proceedings, theses, dissertations, technical reports, reference works, and AV educational media (`FR-LIB-011`–`FR-LIB-020`).

---

## 11. Metadata Standards and Interoperability

`MOD-11` aligns its internal normalized schema with widely adopted international library and repository standards—**MARC 21** (`SRC-LIB-002`), **Dublin Core (`DCMI`)** (`SRC-LIB-003`), **RDA** concepts, **ISBN**, **ISSN**, **DOI**, and **COAR Next Generation Repositories** (`SRC-LIB-004`).

- **Honest Conformance Boundary:** `MOD-11` defines structured import/export mapping adapters (`FR-LIB-017`) and identifier validation (`FR-LIB-012`), and does **not** claim formal full-standard certification until an implementation passes automated schema conformance testing (`ORQ-LIB-004`).
- **Normalization & Legacy Coexistence:** Import pipelines normalize ISBN-10/13, ISSN, DOI prefixes, UTF-8 multilingual text (EN/GU/HI), and authority names so `MOD-11` can interoperate cleanly with existing `INFLIBNET SOUL` deployments (`ORQ-LIB-002`).

---

## 12. Physical Collection Management

One `BibliographicRecord` maps `1:N` to `PhysicalItem` copies (`FR-LIB-021`–`FR-LIB-030`). Every copy receives a permanent, non-reusable `AccessionRecord` (`UNIQUE(accession_no)`), unique barcode/RFID reference, shelf coordinates, and append-only `ItemStatusHistory`. Reference-only and rare copies are flagged `is_reference_only = true` to block standard checkout. Inter-branch transfers track `IN_TRANSIT` custody, and periodic `InventoryAudit` sessions reconcile stock discrepancies without silently deleting missing records.

---

## 13. Membership Management

`LibraryMembership` (`FR-LIB-031`–`FR-LIB-040`) links directly to canonical `MOD-01` `identity_id` and active upstream affiliations (`MOD-02`/`MOD-03` for students; `MOD-07`/`MOD-08` for faculty/staff), preventing duplicate identity silos. Configurable `MembershipCategory` and `BorrowingPolicy` records govern quotas, loan periods, renewals, and licence eligibility. Expired/graduating accounts generate read-only Library No-Dues clearance status strictly when zero active loans or unsettled `MOD-05` fines remain.

---

## 14. Circulation Management

### 14.1 Physical Circulation Lifecycle State Diagram

```mermaid
stateDiagram-v2
    [*] --> AVAILABLE: Item Accessioned (RL-L06)
    AVAILABLE --> ISSUED: Issue Loan (Row Lock FOR UPDATE)
    AVAILABLE --> IN_TRANSIT: Inter-Branch Dispatch
    IN_TRANSIT --> AVAILABLE: Target Branch Receive
    ISSUED --> ISSUED: Authorized Loan Renewal
    ISSUED --> OVERDUE: Past due_at (OverdueRecord + MOD-05 Ref)
    ISSUED --> AVAILABLE: Returned (No Queue)
    ISSUED --> RESERVED_HOLD: Returned (FIFO Queue Non-Empty)
    OVERDUE --> AVAILABLE: Late Return (No Queue)
    OVERDUE --> RESERVED_HOLD: Late Return (Queue Non-Empty)
    OVERDUE --> LOST: Declared Lost (LostItemRecord + MOD-05 Ref)
    ISSUED --> LOST: Declared Lost
    ISSUED --> DAMAGED: Returned Damaged (DamagedItemRecord)
    RESERVED_HOLD --> ISSUED: Queued Member Check-Out
    RESERVED_HOLD --> AVAILABLE: Pickup Expired (No Next Queue)
    RESERVED_HOLD --> RESERVED_HOLD: Pickup Expired (Next Queue Promoted)
    DAMAGED --> UNDER_REPAIR: Sent for Binding/Repair
    UNDER_REPAIR --> AVAILABLE: Repair Verified
    DAMAGED --> WITHDRAWN: Irreparable (RL-L03 Approval)
    LOST --> WITHDRAWN: Unrecovered & Settled
    AVAILABLE --> WITHDRAWN: Authorized Weeding (RL-L03)
    WITHDRAWN --> [*]
```

Every `POST /circulation/loans/issue` acquires a row-level lock (`SELECT ... FOR UPDATE`) on `PhysicalItem` paired with a partial unique constraint `UNIQUE(item_id) WHERE status IN ('ACTIVE', 'OVERDUE')` on `Loan`, eliminating concurrent double-issue race conditions (`TS-LIB-008`).

---

## 15. Reservations and Resource Discovery

Unified search (`FR-LIB-051`–`FR-LIB-060`) combines full-text/faceted physical holdings, digital resource metadata, and unembargoed repository records. When all circulating copies at a branch are issued, eligible patrons enter a deterministic FIFO `ReservationQueueEntry`. Upon copy return, the item transitions atomically to `RESERVED_HOLD` for the top queued member with a configurable pickup expiry (`WF-LIB-13`). Related-resource suggestions rely strictly on subjects, classifications, and course tags—never exposing individual patron borrowing histories.

---

## 16. Digital Library

`MOD-11` catalogues e-books, e-journals, research databases, and OER as `DigitalResource` metadata records (`FR-LIB-061`–`FR-LIB-070`), strictly distinguishing catalogue metadata from licensed full-text content storage. Publisher-licensed content is accessed exclusively via verified entitlement redirects (`FR-LIB-065`) respecting publisher authentication protocols—never via unauthenticated public URLs or unauthorized local copies.

---

## 17. Electronic Resource Management

`ElectronicProvider`, `SubscriptionReference`, and `LicenceMetadata` manage institutional subscription lifecycles (`TRIAL -> ACTIVE -> EXPIRED / CANCELLED`), automated advance renewal reminders (`MOD-13`), permitted patron categories, concurrent-user limits, and aggregated privacy-safe `UsageMetricSummary` analytics. Expired subscriptions automatically revoke access (`TS-LIB-014`).

---

## 18. Institutional Repository

```mermaid
sequenceDiagram
    participant DEP as RL-L01 / RL-L02 Depositor
    participant MOD11 as MOD-11 Repository Service
    participant STOR as MOD-01 / MOD-19 Encrypted Storage
    participant MGR as RL-L08 Repository Manager
    participant MOD15 as MOD-15 Research & Innovation

    DEP->>MOD11: POST /repository/submissions (Dublin Core Metadata)
    DEP->>MOD11: POST /submissions/{id}/rights (Signed RightsDeclaration + Optional Embargo)
    DEP->>STOR: Upload File (Malware Scan + SHA-256 Fixity)
    DEP->>MOD11: POST /submissions/{id}/files (Register Checksum & Submit)
    MOD11->>MGR: Route to Independent Review Queue (SoD-LIB-01/02)
    MGR->>MOD11: POST /submissions/{id}/review (APPROVE_FOR_PUBLICATION)
    MGR->>MOD11: POST /submissions/{id}/publish
    MOD11->>MOD11: Mint persistent_uri & Create RepositoryItem (v1)
    MOD11->>MOD15: Emit publication.metadata_linked (Read-Only Reference)
```

Repository items support versioned corrections (`RepositoryVersion` `v2+`), automated embargo enforcement (`403` until `embargo_until`), governance-approved withdrawal tombstones (`410 Gone`), and scheduled SHA-256 fixity verification (`FR-LIB-071`–`FR-LIB-080`).

---

## 19. Acquisition and Collection Management

Patrons and librarians submit `AcquisitionRequest` recommendations (`FR-LIB-081`–`FR-LIB-090`) that automatically check existing holdings across branches to prevent duplicate purchases. Approved requests link via `AcquisitionOrderReference` to `VendorReference`, `MOD-17` central procurement governance, and `MOD-05` financial commitment tracking. Received shipments transition directly into `RL-L06` cataloguing and `AccessionRecord` creation; donated/gift items accession cleanly with zero financial demand.

---

## 20. Functional Requirements

Total Functional Requirements: **100** (`FR-LIB-001` through `FR-LIB-100`), spanning Categories A through J.

### A. Library Master Management (`FR-LIB-001`–`FR-LIB-010`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-001`** | Register Library Master Record | Create a configurable `Library` master record (`CENTRAL`, `FACULTY`, `DEPARTMENT`, `SPECIALIZED`) linked to a `MOD-08` `org_unit_ref` and `MOD-10` campus location reference. | RL-L03 | Authenticated `RL-L03`; valid `MOD-08`/`MOD-10` references. | Creates `Library` (`DRAFT`) with unique `library_code` and initial `LibraryBranch`. | Unique `library_code` (`409`); valid type enum. | **Must** | Library registered with audit entry and valid org/location links. | MOD-08, MOD-10, MOD-17 |
| **`FR-LIB-002`** | Manage Library Branches & Physical Locations | Register and update `LibraryBranch` records mapping reading rooms, annex units, and stacks to canonical `MOD-10` `building_id`/`location_id` references. | RL-L03 | Parent `Library` exists. | Persists `LibraryBranch` with operating hours metadata and status. | Unique `(library_id, branch_code)`; no hardcoded MSUB branch inventories. | **Must** | Branch hierarchy maps cleanly to `MOD-10` campus locations. | MOD-10 |
| **`FR-LIB-003`** | Configure Library Profile & Operational Status | Manage library operational states (`DRAFT`, `ACTIVE`, `TEMPORARILY_CLOSED`, `ARCHIVED`), contact metadata, and access policy descriptors. | RL-L03 | Library exists. | Updates status with effective dates and logs `LIBRARY_STATUS_CHANGED`. | Blocks archival (`409`) if active loans or non-withdrawn items exist. | **Must** | Closed or archived libraries reject new circulation transactions. | MOD-13, MOD-19 |
| **`FR-LIB-004`** | Create & Manage Library Collections | Define named `LibraryCollection` groupings (e.g., General Stacks, Reference, Rare Manuscripts, Reserve, E-Books, Theses) with access rules and ownership scope. | RL-L03, RL-L04 | Parent `LibraryBranch` exists. | Creates `LibraryCollection` with `is_circulating` flag and access policy. | Unique `(branch_id, collection_code)`. | **Must** | Physical and digital resources map cleanly to scoped collections. | MOD-08 |
| **`FR-LIB-005`** | Configure Borrowing & Circulation Policies | Define versioned `BorrowingPolicy` rules by `(membership_category_id, resource_type_id, collection_id)` specifying loan duration, max items, renewal limits, and fine-rate reference codes. | RL-L03 | Active categories and resource types exist. | Stores effective-dated `BorrowingPolicy` without hardcoding MSUB loan limits or fine amounts. | Non-negative integers; `effective_from` required; financial settlement delegated to `MOD-05`. | **Must** | Circulation engine evaluates policies dynamically from configuration. | MOD-05, MOD-17 |
| **`FR-LIB-006`** | Manage Shelf Locations & Call-Number Zones | Register `ShelfLocation` entries (aisle, rack, shelf, zone) within a `LibraryBranch` and `LibraryCollection` for physical item discovery. | RL-L04, RL-L06 | Parent branch and collection exist. | Creates `ShelfLocation` with unique `shelf_code`. | Unique `(branch_id, shelf_code)`. | **Must** | Patrons and staff locate physical copies accurately. | MOD-10 |
| **`FR-LIB-007`** | Assign Scoped Library Staff & Roles | Bind library officers (`RL-L04`–`RL-L09`) to specific library branches via effective-dated scope assignments so branch staff do not automatically hold university-wide authority. | RL-L03 | Active `LibraryBranch` and `MOD-01` staff identity. | Records branch-scoped role assignment and updates ABAC policy. | Enforces least privilege and `effective_from`/`effective_to`. | **Must** | Staff actions are restricted to their assigned library branch. | MOD-01, MOD-07 |
| **`FR-LIB-008`** | Configure Library Calendar & Closed-Day Rules | Configure library working days and holidays per branch so automated due-date calculations never land on scheduled closed days. | RL-L03, RL-L04 | Active `LibraryBranch`. | Stores branch holiday calendar referenced by due-date calculator. | Valid ISO dates; syncs optional academic calendar from `MOD-03`. | **Should** | Due dates roll cleanly to next open day. | MOD-03 |
| **`FR-LIB-009`** | Preserve Historical Library & Collection Changes | Retain immutable effective-dated history of library merges, branch closures, and collection reassignments. | System / RL-L10 | Any structural update occurs. | Logs before/after hashes in `LibraryAuditEvent` without deleting historical rows. | Zero destructive deletes on historical branch/collection records. | **Must** | Historical circulation and inventory reports remain accurate. | MOD-19 |
| **`FR-LIB-010`** | Expose Read-Only Library Directory Feed | Publish `Tier 1 Public` library branch, collection, and operating-status metadata for discovery across MSU DI portals. | System | Active libraries exist. | Serves paginated `/api/v1/libraries` directory without exposing internal staff/patron PII. | Bounded pagination (`max: 100`). | **Must** | Unified discovery across central and faculty libraries. | MOD-10, MOD-18 |

### B. Bibliographic Catalogue (`FR-LIB-011`–`FR-LIB-020`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-011`** | Create Bibliographic Record | Create a normalized `BibliographicRecord` representing a publication/work (book, e-book, journal, e-journal, proceedings, thesis, report, AV resource) separate from physical copies. | RL-L06, RL-L04 | Valid `ResourceType` exists. | Creates `BibliographicRecord` with title, edition, publisher, publication date, language, abstract, and audit entry (`TS-LIB-001`). | Mandatory title & `resource_type_id`; rejects malformed dates/metadata (`422`, `TS-LIB-003`). | **Must** | Work-level bibliographic record created cleanly without duplicating copy fields. | MOD-19 |
| **`FR-LIB-012`** | Attach Normalized Identifiers (ISBN, ISSN, DOI, URI) | Store validated standard identifiers in `ResourceIdentifier` (`ISBN_10`, `ISBN_13`, `ISSN`, `DOI`, `URI`, `LOCAL_ID`) linked to a `BibliographicRecord`. | RL-L06 | Parent `BibliographicRecord` exists. | Validates ISBN-10/13 check digits, ISSN format, and DOI prefix syntax; stores normalized value. | Flags duplicate ISBN/ISSN/DOI (`409` or merge prompt, `TS-LIB-002`). | **Must** | Invalid or duplicate standard identifiers are caught deterministically. | MOD-15 |
| **`FR-LIB-013`** | Link Normalized Creators, Contributors & Subjects | Associate `Creator`, `Contributor`, and controlled `Subject` headings/keywords to a `BibliographicRecord` via normalized join tables for authority control. | RL-L06 | Parent `BibliographicRecord` exists. | Links authority-controlled creator/subject records with role qualifiers (author, editor, advisor, translator). | Prevents duplicate links; supports multilingual UTF-8 scripts (EN/GU/HI). | **Must** | Consistent author and subject browsing across the catalogue. | MOD-15 |
| **`FR-LIB-014`** | Assign Library Classification Metadata | Record structured `ClassificationRecord` entries (e.g., DDC, UDC, LCC, or local scheme) with call number and scheme version on each bibliographic record. | RL-L06 | Parent `BibliographicRecord` exists. | Persists `ClassificationRecord` indexed for shelf-order browsing and analytics. | Valid classification scheme code; non-empty class number. | **Must** | Items sort and classify consistently across branches. | MOD-18 |
| **`FR-LIB-015`** | Edit & Version Bibliographic Metadata | Allow `RL-L06` (Cataloguing Officer) to correct or enrich bibliographic metadata while recording immutable change diffs in `LibraryAuditEvent`. | RL-L06, RL-L04 | Bibliographic record exists; `If-Match` `ETag` provided. | Updates metadata with optimistic concurrency protection (`412` on stale edit) and logs `BIB_RECORD_UPDATED`. | Cannot delete a bibliographic record that has attached physical items (`409`). | **Must** | Metadata corrections are safe, concurrent-proof, and fully audited. | MOD-19 |
| **`FR-LIB-016`** | Detect & Merge Duplicate Bibliographic Records | Run automated duplicate detection on normalized ISBN/ISSN/DOI and fuzzy `(title, creator, edition, year)` matching, supporting controlled merge with copy reparenting. | RL-L06, RL-L04 | Potential duplicate detected. | Flags duplicate candidates (`TS-LIB-002`); authorized merge reparents `PhysicalItem` and `DigitalResource` rows atomically. | Preserves superseded record ID as alias reference; logs `BIB_RECORDS_MERGED`. | **Should** | Eliminates fragmented catalogue entries without losing copy history. | MOD-19 |
| **`FR-LIB-017`** | Import & Export Metadata (MARC 21 / Dublin Core Mapping) | Support configurable metadata import/export adapters mapping `BibliographicRecord` fields to MARC 21 XML/JSON and Dublin Core (`DCMI`) schemas with validation diagnostics. | RL-L06, RL-L07 | Valid import payload or export scope. | Validates incoming records, rejects malformed rows with line-level diagnostics, and exports mapped records. | Explicitly reports mapping coverage without claiming unverified full standards certification. | **Should** | Interoperates cleanly with external library systems (e.g., INFLIBNET SOUL adapters). | MOD-15 |
| **`FR-LIB-018`** | Full-Text & Faceted Catalogue Search Indexing | Index bibliographic metadata (title, creators, ISBN/ISSN, subjects, keywords, department, year, language, resource type, classification) for fast faceted search. | System | Bibliographic record created or updated. | Updates search index asynchronously within target SLA (`NFR-LIB-001`) with UTF-8/multilingual tokenization. | Excludes suppressed/unpublished draft records from public search. | **Must** | Users find physical and digital resources rapidly across all branches. | MOD-08 |
| **`FR-LIB-019`** | Suppress or Withdraw Bibliographic Record | Allow `RL-L03`/`RL-L06` to suppress a bibliographic record from public OPAC discovery when all copies are withdrawn or under metadata review. | RL-L03, RL-L06 | Zero active circulating copies or review flag active. | Sets `discovery_status = 'SUPPRESSED'` while preserving record for historical loan/audit references. | Zero hard deletion of records referenced by historical `Loan` rows. | **Must** | Historical circulation trails never break due to catalogue cleanup. | MOD-19 |
| **`FR-LIB-020`** | Associate Course Reading Lists (Read-Only `MOD-03` Link) | Allow tagging bibliographic records with read-only `MOD-03` course codes so students can discover syllabus-relevant library holdings. | RL-L02, RL-L06 | Valid `MOD-03` course reference. | Stores non-authoritative course tag without duplicating `MOD-03` curriculum ownership. | Validates course code against `MOD-03` read feed. | **Could** | Bridges academic courses and library discovery cleanly. | MOD-03, MOD-07 |

### C. Physical Item Management (`FR-LIB-021`–`FR-LIB-030`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-021`** | Register Physical Copy & Accession Record | Create a `PhysicalItem` and linked `AccessionRecord` representing one specific owned physical copy of a `BibliographicRecord` (`TS-LIB-004`). | RL-L06, RL-L04 | Parent `BibliographicRecord`, `LibraryBranch`, `LibraryCollection`, `ShelfLocation` exist. | Generates unique `item_id` and enforces globally unique `accession_no` (`TS-LIB-005`). | Rejects duplicate `accession_no` (`409 Conflict`); supports 1:N copies per bibliographic record. | **Must** | Strict work-vs-copy separation and accession uniqueness enforced. | MOD-19 |
| **`FR-LIB-022`** | Bind Barcode or RFID Identifier Reference | Attach a unique physical `barcode_ref` or `rfid_tag_ref` to each `PhysicalItem` for rapid circulation scanning and stock verification. | RL-L06, RL-L04 | Physical item exists. | Validates uniqueness across the library network and stores normalized identifier. | Rejects duplicate `barcode_ref`/`rfid_tag_ref` (`409`). | **Must** | Eliminates scanning collisions across central and faculty libraries. | MOD-19 |
| **`FR-LIB-023`** | Assign & Relocate Shelf Location | Assign each physical copy to a `ShelfLocation` and track shelf moves with timestamped history. | RL-L04, RL-L06 | Valid target `ShelfLocation` in same branch. | Updates `shelf_location_id` and records `ItemStatusHistory`. | Rejects cross-branch shelf assignment without formal transfer (`FR-LIB-026`). | **Must** | Accurate shelf-level availability for patrons and stack staff. | MOD-10 |
| **`FR-LIB-024`** | Track Item Availability Lifecycle States | Maintain authoritative item states (`AVAILABLE`, `ISSUED`, `RESERVED_HOLD`, `IN_TRANSIT`, `UNDER_REPAIR`, `DAMAGED`, `LOST`, `WITHDRAWN`) with append-only `ItemStatusHistory`. | System / RL-L05 | Valid state transition triggered. | Updates `PhysicalItem.status` atomically and appends `ItemStatusHistory`. | Rejects invalid transitions (e.g., issuing a `LOST` or `WITHDRAWN` item, `409`). | **Must** | Real-time item status is always truthful and auditable. | MOD-19 |
| **`FR-LIB-025`** | Record Damaged Physical Item | Log a `DamagedItemRecord` detailing damage severity, inspection notes, and repair/replacement recommendation, transitioning item to `DAMAGED` or `UNDER_REPAIR` (`TS-LIB-012`). | RL-L04, RL-L05 | Physical item exists. | Creates `DamagedItemRecord`, locks item from circulation, and optionally emits damage-assessment fee reference to `MOD-05`. | Never collects cash/fines directly inside `MOD-11`; `MOD-05` owns financial settlement. | **Must** | Damaged items are quarantined from issue and tracked cleanly. | MOD-05, MOD-19 |
| **`FR-LIB-026`** | Execute Inter-Library Physical Item Transfer | Transfer a `PhysicalItem` permanently or temporarily between two `LibraryBranch` records (`WF-LIB-17`) with `IN_TRANSIT` tracking and receiving sign-off. | RL-L03, RL-L04 | Item in `AVAILABLE` state; source and target branches active. | Transitions item `AVAILABLE -> IN_TRANSIT -> AVAILABLE (target branch)` with dual dispatch/receive audit events. | Blocks transfer of `ISSUED` or `RESERVED_HOLD` items (`409`). | **Should** | Supports multi-branch resource sharing without losing accession custody. | MOD-10, MOD-13 |
| **`FR-LIB-027`** | Record Lost Physical Item & Replacement Workflow | Log a `LostItemRecord` linked to an active `Loan` or inventory audit, marking item `LOST` and emitting a configurable replacement/penalty demand reference to `MOD-05` (`TS-LIB-011`). | RL-L04, RL-L05 | Item reported lost by patron or during audit. | Creates `LostItemRecord`, updates item status to `LOST`, notifies patron (`MOD-13`), and links `mod05_fee_demand_id`. | `MOD-11` never records payment receipt directly; awaits signed `MOD-05` settlement webhook. | **Must** | Lost items are cleanly tracked with financial separation from `MOD-05`. | MOD-05, MOD-13, MOD-19 |
| **`FR-LIB-028`** | Withdraw / Weed Physical Copy | Transition an obsolete, irreparably damaged, or unrecovered lost item to `WITHDRAWN` with formal authorization (`RL-L03`) and mandatory reason code. | RL-L03 | Item not `ISSUED`; formal weeding approval recorded. | Marks item `WITHDRAWN`, removes from active circulation, and preserves historical `AccessionRecord` permanently. | Zero hard deletion of accession numbers (`BR-LIB-02`). | **Must** | Accession register remains gap-free and audit-compliant. | MOD-17, MOD-19 |
| **`FR-LIB-029`** | Conduct Periodic Physical Inventory Audit | Run branch/collection `InventoryAudit` stock-verification sessions reconciling scanned barcodes/accession numbers against expected active items (`TS-LIB-020`). | RL-L04, RL-L03 | Active branch/collection. | Creates `InventoryAudit` flagging missing, misplaced, and unexpected items. | Generates actionable discrepancy report (`RPT-LIB-12`) without silently deleting missing items. | **Must** | Inventory discrepancies are surfaced transparently for review. | MOD-19 |
| **`FR-LIB-030`** | Manage Non-Circulating Reference & Rare Copies | Flag specific copies (`is_reference_only = true`) for in-library reading only so circulation endpoints reject external issue attempts. | RL-L06, RL-L04 | Physical item exists. | Blocks standard home-issue (`422`); permits authorized reading-room consultation logging if enabled. | Override requires explicit exception approval (`FR-LIB-049`). | **Must** | Rare manuscripts and reference volumes are protected from accidental checkout. | MOD-19 |

### D. Membership Management (`FR-LIB-031`–`FR-LIB-040`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-031`** | Configure Library Membership Categories | Maintain configurable `MembershipCategory` records (Student, Faculty, Staff, Research Scholar, Authorized External Member) defining default privilege tiers and validity rules. | RL-L03 | Authenticated `RL-L03`. | Persists `MembershipCategory` referenced by `BorrowingPolicy`. | Unique `category_code`; zero hardcoded MSUB quotas. | **Must** | Flexible membership tiers adapt to institutional policy. | MOD-17 |
| **`FR-LIB-032`** | Activate Library Membership from Upstream Identity | Create and activate a `LibraryMembership` referencing canonical `MOD-01` `identity_id` and verified affiliation from `MOD-02`/`MOD-03` (students) or `MOD-07`/`MOD-08` (faculty/staff). | RL-L03, RL-L04, RL-L05 | Verified active identity in `MOD-01` and affiliation in `MOD-03`/`MOD-07`. | Creates `LibraryMembership` (`ACTIVE`) with unique `member_code` and `valid_until` without duplicating identity master data. | Unique active membership per `identity_id` (`409`); blocks inactive/unverified affiliation (`422`, `TS-LIB-007`). | **Must** | Eliminates duplicate patron identity silos across campus. | MOD-01, MOD-02, MOD-03, MOD-07 |
| **`FR-LIB-033`** | Register Authorized External / Visiting Member | Support controlled creation of external/visiting researcher memberships strictly where institutional policy permits, with explicit sponsor reference and expiry date. | RL-L03 | Governance policy enabled; sponsor `MOD-08` reference provided. | Creates time-bounded `LibraryMembership` (`EXTERNAL`) with restricted borrowing/digital-licence scope. | Excludes external members from publisher-licensed e-resources prohibited by licence (`FR-LIB-066`). | **Should** | Supports visiting scholars without violating publisher licensing. | MOD-08, MOD-17 |
| **`FR-LIB-034`** | Define Library Branch Access Scope per Membership | Bind each `LibraryMembership` to authorized library scopes (Central Library + home Faculty/Department library via `MOD-08`) with configurable cross-library borrowing permissions. | RL-L03, System | Active membership. | Stores authorized `library_scope_json` evaluated during circulation and reservations. | Respects institutional closed-access or department-specific policies. | **Must** | Enforces accurate cross-library borrowing boundaries. | MOD-08 |
| **`FR-LIB-035`** | Renew Library Membership | Renew an expiring or expired `LibraryMembership` after re-verifying active `MOD-03`/`MOD-07` affiliation and `MOD-05` no-dues clearance. | RL-L04, RL-L05, System | Active upstream affiliation; zero blocking overdue/fine holds. | Extends `valid_until`, logs `MEMBERSHIP_RENEWED`, and notifies member (`MOD-13`). | Rejects renewal if affiliation terminated (`422`). | **Must** | Continuing students and faculty retain seamless library access. | MOD-03, MOD-05, MOD-07, MOD-13 |
| **`FR-LIB-036`** | Suspend or Restrict Borrowing Privileges | Suspend a `LibraryMembership` (`SUSPENDED`) or apply borrowing restriction when overdue thresholds, lost-item holds, or disciplinary governance directives (`MOD-17`) apply. | RL-L03, RL-L04, System | Active membership. | Blocks new issues and renewals (`403`/`409`) while still permitting item returns and `MOD-05` fine settlement. | Mandatory suspension reason code; notifies member (`MOD-13`). | **Must** | Suspended accounts cannot check out additional books until cleared. | MOD-05, MOD-13, MOD-17 |
| **`FR-LIB-037`** | Auto-Expire Membership & Issue No-Dues Clearance Reference | Transition memberships to `EXPIRED` upon `valid_until` or `MOD-03` graduation/withdrawal event, and generate a read-only Library No-Dues clearance status for `MOD-03`/`MOD-05`. | System / RL-L04 | Validity date passed or upstream withdrawal event received. | Marks membership `EXPIRED` (if zero active loans) or `EXPIRED_WITH_DUES` (blocking clearance until items returned and `MOD-05` fines paid). | Cannot issue No-Dues clearance while any `Loan` is `ACTIVE`/`OVERDUE` or `LostItemRecord` unsettled. | **Must** | Supports clean academic graduation/transfer clearance. | MOD-03, MOD-05, MOD-13 |
| **`FR-LIB-038`** | Bind Smart-Card / Library Member Card Reference | Store an optional opaque `card_identifier_ref` linked to `LibraryMembership` for desk barcode/RFID lookup without storing raw biometric data. | RL-L04, RL-L05 | Active membership. | Enables rapid desk lookup by member code or card barcode. | Unique `card_identifier_ref` (`409`); revocable on card loss. | **Should** | Supports physical circulation desks seamlessly. | MOD-01 |
| **`FR-LIB-039`** | View Own Membership Profile & Borrowing Entitlements | Allow `RL-L01`/`RL-L02` members to view their active membership status, remaining loan quota, active loans, reservations, and `MOD-05` fine references. | RL-L01, RL-L02 | Authenticated member. | Returns owner-only membership summary. | Strict owner ABAC (`403` for other patrons). | **Must** | Transparent self-service visibility for students and faculty. | MOD-01, MOD-05 |
| **`FR-LIB-040`** | Preserve Historical Membership Records | Retain immutable historical membership periods, category changes (e.g., UG -> PG -> PhD), and suspension logs for institutional audit. | System / RL-L10 | Any membership change. | Appends status/category history without overwriting past terms. | Zero hard deletion of historical memberships. | **Must** | Complete patron lifecycle lineage preserved. | MOD-19 |

### E. Circulation (`FR-LIB-041`–`FR-LIB-050`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-041`** | Issue Physical Item to Eligible Member | Execute physical book/item checkout creating a `Loan` record after verifying `ACTIVE` membership, borrowing quota, `AVAILABLE` item status, and reservation hold priority (`TS-LIB-006`). | RL-L05 | Active membership (`FR-LIB-032`), `AVAILABLE` (or held-for-member) circulating copy. | Acquires row lock (`SELECT ... FOR UPDATE`) on `PhysicalItem`, creates `Loan` (`ACTIVE`), sets `due_at` from `BorrowingPolicy`, updates item to `ISSUED`, logs `ITEM_ISSUED`. | Blocks concurrent double-issue (`409`, `TS-LIB-008`), invalid membership (`403`/`422`, `TS-LIB-007`), or reference-only copy (`422`). | **Must** | Zero double-issued copies under concurrency; exact policy due date set. | MOD-13, MOD-19 |
| **`FR-LIB-042`** | Return Physical Item & Update Availability | Process physical item check-in, close `Loan` (`RETURNED`), inspect condition, calculate overdue status if `returned_at > due_at`, and either mark item `AVAILABLE` or assign to next `ReservationQueueEntry`. | RL-L05 | Active `Loan` exists for item. | Atomically closes `Loan`, records `LoanStatusHistory`, creates `OverdueRecord` if late (`TS-LIB-009`), and triggers reservation hold notification (`MOD-13`) if queued. | Requires `Idempotency-Key`; blocks return on non-issued item (`409`). | **Must** | Returns update availability immediately and honor waiting reservations (`TS-LIB-010`). | MOD-05, MOD-13, MOD-19 |
| **`FR-LIB-043`** | Renew Active Loan | Allow eligible members (`RL-L01`/`RL-L02`) or `RL-L05` to extend `due_at` on an active `Loan` when within policy renewal limits and zero competing reservations exist. | RL-L01, RL-L02, RL-L05 | Loan `ACTIVE`, `renewal_count < max_renewals`, zero active reservations on the bibliographic record, membership not suspended. | Increments `renewal_count`, recalculates `due_at`, appends `LoanStatusHistory`, notifies member. | Blocks renewal (`409`) if another patron holds an active reservation or overdue cap exceeded. | **Must** | Fair renewals that never starve waiting reservation queues. | MOD-13 |
| **`FR-LIB-044`** | Detect & Track Overdue Loans | Automatically identify loans past `due_at`, transition status to `OVERDUE`, create/update `OverdueRecord`, and dispatch configurable overdue reminders via `MOD-13`. | System | `now > Loan.due_at` and `status = 'ACTIVE'`. | Creates `OverdueRecord` (`days_overdue`), computes configurable fine reference (non-ledger), and alerts patron. | Configurable grace days; never hardcodes institutional fine rates. | **Must** | Overdue items are detected accurately and communicated promptly (`TS-LIB-009`). | MOD-05, MOD-13 |
| **`FR-LIB-045`** | Emit Library Fine & Replacement Fee Demands to `MOD-05` | Transmit signed overdue fine, lost-item replacement, or damage fee demand references to `MOD-05` (`FR-FIN-013`) and sync settlement status via signed `MOD-05` webhooks. | System / RL-L05 | `OverdueRecord`, `LostItemRecord`, or `DamagedItemRecord` requires financial settlement. | Sends `Idempotency-Key` demand to `MOD-05`; stores `mod05_fee_demand_id`; clears library hold only upon signed `MOD-05` `PAID`/`WAIVED` callback. | `MOD-11` never collects payments or posts ledger journals directly. | **Must** | Strict financial ownership separation with `MOD-05` maintained. | MOD-05, MOD-19 |
| **`FR-LIB-046`** | Support Authorized Circulation Exception Approval | Allow `RL-L04` (Librarian) or `RL-L03` (Library Admin) to grant documented circulation exceptions (e.g., temporary extra loan, extended exam-period due date) with mandatory rationale. | RL-L03, RL-L04 | Member or circulation officer requests exception. | Records exception metadata on `Loan` and writes `CIRCULATION_EXCEPTION_GRANTED` audit event. | Circulation Officer (`RL-L05`) cannot self-approve high-tier overrides; mandatory reason code. | **Should** | Handles legitimate academic exceptions transparently without bypassing audit. | MOD-19 |
| **`FR-LIB-047`** | Manage Recall of Issued Items for Urgent Academic/Reserve Need | Allow `RL-L04` to issue a formal recall on an `ISSUED` copy (e.g., for course reserve), shortening the due date per configurable recall notice period and notifying the borrower. | RL-L04 | Item currently `ISSUED`. | Updates `due_at` respecting minimum notice days, blocks further renewals, and alerts borrower via `MOD-13`. | Configurable minimum recall notice period. | **Should** | Supports high-demand academic texts fairly. | MOD-03, MOD-13 |
| **`FR-LIB-048`** | Enforce Patron Borrowing Privacy on Loan History | Protect individual `Loan` and `LoanStatusHistory` records as `Tier 3 Confidential`, restricting reads strictly to the borrower (own), assigned circulation staff, and `RL-L10` auditors. | System | Any loan history API call. | Applies strict ABAC; denies unrelated patrons, faculty browsing student loans, and `RL-L11` System Admin (`403`). | Optional configurable anonymization of closed loan history after institutional retention window. | **Must** | Protects academic freedom and patron reading privacy. | MOD-19 |
| **`FR-LIB-049`** | Support Batch Desk Check-In / Issue Offline Resilience Hook | Enforce `Idempotency-Key` on all issue and return endpoints so barcode-scanner retries on unstable desk networks never double-post loans or returns. | RL-L05 | Circulation desk API call. | Deduplicates repeated `Idempotency-Key` requests returning original canonical response. | Deterministic key scoping per `(actor, endpoint, key)`. | **Must** | Reliable high-throughput desk operations. | MOD-01 |
| **`FR-LIB-050`** | Preserve Complete Loan Status Audit Trail | Record every issue, renewal, recall, overdue transition, return, and exception in append-only `LoanStatusHistory` and `LibraryAuditEvent`. | System / RL-L10 | Any loan state mutation. | Appends immutable status history row. | Zero `UPDATE`/`DELETE` on historical `LoanStatusHistory`. | **Must** | Full circulation accountability for stock audits. | MOD-19 |

### F. Reservation and Discovery (`FR-LIB-051`–`FR-LIB-060`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-051`** | Unified Catalogue & Advanced Search | Provide full-text and fielded search across physical and digital catalogues by title, author, ISBN/ISSN, subject, department (`MOD-08`), year, language, resource type, classification, and keywords. | RL-L01, RL-L02, All | Search index active. | Returns ranked, paginated `BibliographicRecord` results with live branch-level copy availability counts. | Bounded pagination (`max: 100`); parameterized queries preventing injection. | **Must** | Fast, unified discovery across physical books, e-resources, and repository items. | MOD-08 |
| **`FR-LIB-052`** | Filter Discovery by Real-Time Availability & Entitlement | Allow users to filter search results by `AVAILABLE_NOW`, branch location, collection, open-access status, and (for authenticated users) entitled digital resources. | RL-L01, RL-L02 | Search query executed. | Hides restricted/unentitled licensed full-text access links from unauthorized roles. | Never leaks restricted publisher URLs or embargoed repository files. | **Must** | Discovery results reflect accurate availability and access boundaries. | MOD-01 |
| **`FR-LIB-053`** | Place Reservation Request on Unavailable Resource | Allow eligible members (`RL-L01`/`RL-L02`) to place a `Reservation` on a circulating bibliographic record when all copies at the target branch are currently `ISSUED`. | RL-L01, RL-L02 | Active membership; within max reservation limit; no duplicate active reservation by same member. | Creates `Reservation` (`QUEUED`) and appends FIFO `ReservationQueueEntry` (`queue_position`). | Rejects duplicate reservation for same `(member_id, bib_id)` (`409`); blocks reference-only items (`422`). | **Must** | Fair FIFO reservation queue established cleanly. | MOD-13 |
| **`FR-LIB-054`** | Manage FIFO Reservation Queue Transition on Return | Automatically transition the top `ReservationQueueEntry` to `READY_FOR_PICKUP` when a matching copy is returned (`FR-LIB-042`), placing item in `RESERVED_HOLD` and setting `pickup_expires_at` (`TS-LIB-010`). | System | Matching `PhysicalItem` returned while queue non-empty. | Locks item to top queued member, sets configurable pickup window, and dispatches `MOD-13` availability alert. | Atomic transaction preventing another patron from claiming held copy. | **Must** | Returned copies transition seamlessly to the next queued patron. | MOD-13 |
| **`FR-LIB-055`** | Handle Reservation Expiry & Queue Promotion | Automatically expire unclaimed `READY_FOR_PICKUP` reservations when `now > pickup_expires_at` (`WF-LIB-13`), promoting the next queued member or returning item to `AVAILABLE`. | System | `pickup_expires_at` elapsed. | Marks expired reservation `EXPIRED`, notifies member, and promotes next queue entry atomically. | Configurable pickup window duration. | **Must** | Unclaimed holds never permanently stall popular titles. | MOD-13 |
| **`FR-LIB-056`** | Cancel Active Reservation | Allow a member to cancel their own `QUEUED` or `READY_FOR_PICKUP` reservation, immediately releasing any held item to the next patron or `AVAILABLE`. | RL-L01, RL-L02, RL-L05 | Reservation active. | Transitions status to `CANCELLED`, reorders queue, and releases item hold if applicable. | Owner or circulation officer only (`403`). | **Must** | Cancellations immediately free held items. | MOD-13 |
| **`FR-LIB-057`** | Support Digital Resource & Repository Discovery | Include published `DigitalResource` and non-embargoed `RepositoryItem` metadata in unified search with clear format badges (`PRINT`, `E-BOOK`, `E-JOURNAL`, `REPOSITORY`). | RL-L01, RL-L02 | Published digital/repository records exist. | Displays metadata and appropriate access action (entitled link vs. metadata-only notice). | Enforces licence and embargo visibility rules strictly. | **Must** | Single search experience across physical and digital knowledge. | MOD-15 |
| **`FR-LIB-058`** | Provide Privacy-Safe Related Resource Suggestions | Suggest related bibliographic items based strictly on shared subjects, classifications, and course tags—never exposing other patrons' borrowing histories or unentitled licensed items. | System | User views a bibliographic record. | Returns up to 10 related metadata suggestions filtered by caller's access entitlements. | Zero collaborative filtering on individual patron `Loan` histories; respects licence restrictions. | **Should** | Helpful discovery without privacy or licensing leakage. | MOD-03 |
| **`FR-LIB-059`** | Track Availability Watch Notifications | Allow members to view their queue position and receive `MOD-13` alerts when reserved copies become ready or embargoed repository items open. | RL-L01, RL-L02 | Active reservation. | Emits sanitized `MOD-13` alert with title reference and pickup deadline. | Zero sensitive personal details in alert text. | **Should** | Timely pickup reduces reservation expiry churn. | MOD-13 |
| **`FR-LIB-060`** | Support Inter-Branch Pickup Request Reference | Allow configurable selection of preferred pickup `LibraryBranch` where inter-branch transit (`FR-LIB-026`) is enabled by institutional policy. | RL-L01, RL-L02, RL-L04 | Inter-branch transit enabled. | Records `pickup_branch_id` on `Reservation` and triggers `IN_TRANSIT` task for `RL-L04`. | Disabled cleanly if policy restricts borrowing to home branch. | **Could** | Supports federated multi-faculty library networks. | MOD-10 |

### G. Digital Resource Management (`FR-LIB-061`–`FR-LIB-070`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-061`** | Register Electronic Resource Metadata Record | Create `DigitalResource` metadata records (e-books, e-journals, research databases, open educational resources) linked to a `BibliographicRecord`, clearly distinguishing metadata from actual hosted content. | RL-L07 | Parent `BibliographicRecord` and `ElectronicProvider` exist. | Creates `DigitalResource` with access mode (`LICENSED_EXTERNAL`, `OPEN_ACCESS`, `INSTITUTIONAL_HOSTED`), access URL reference, and status. | Never stores copyrighted publisher full-text blobs unless licence explicitly permits (`BR-LIB-05`). | **Must** | Clean separation between catalogue metadata and licensed content. | MOD-15 |
| **`FR-LIB-062`** | Manage Electronic Provider Directory | Maintain `ElectronicProvider` records (publishers, aggregators, consortiums like INFLIBNET/ShodhSindhu references) with technical support contact and authentication protocol metadata (SAML/OIDC/IP-range/OpenAthens ref). | RL-L07 | Authenticated `RL-L07`. | Persists provider metadata for subscription and access-gateway integration. | Unique `provider_code`; zero hardcoded subscription contracts. | **Must** | Centralized management of digital knowledge providers. | MOD-01, MOD-17 |
| **`FR-LIB-063`** | Track Subscription Metadata & Validity Windows | Maintain `SubscriptionReference` records tracking subscription start/end dates, renewal alert windows, consortium/institutional funding reference (`MOD-05`), and status (`ACTIVE`, `EXPIRED`, `TRIAL`, `CANCELLED`). | RL-L07, RL-L03 | Parent `ElectronicProvider` exists. | Links `DigitalResource` records to active `SubscriptionReference`; automatically flags `EXPIRED` when `now > valid_to` (`TS-LIB-014`). | Financial payment execution remains strictly in `MOD-05`. | **Must** | Expired subscriptions automatically stop claiming active access. | MOD-05, MOD-13 |
| **`FR-LIB-064`** | Record Structured Licence & Usage Restrictions | Attach `LicenceMetadata` to each `SubscriptionReference` specifying permitted user categories, concurrent-user caps, walk-in access rules, interlibrary-loan rights, and prohibited redistribution clauses. | RL-L07 | Parent `SubscriptionReference` exists. | Stores structured licence terms evaluated before exposing access links. | Mandatory licence class before activating `LICENSED_EXTERNAL` resource. | **Must** | Licence terms are enforced programmatically, not buried in paper files. | MOD-17, MOD-19 |
| **`FR-LIB-065`** | Enforce Entitlement Verification Before Digital Access Redirect | Verify caller's `MOD-01` identity, `LibraryMembership` category, active `SubscriptionReference`, and `LicenceMetadata` before issuing an authorized provider redirect or access token (`TS-LIB-013`). | System / RL-L01, RL-L02 | User requests access to a `DigitalResource`. | Allows access only if membership category is entitled and subscription is `ACTIVE`; denies unentitled/expired requests (`403`, `TS-LIB-013`, `TS-LIB-014`). | Never treats a public URL as proof of entitlement; never bypasses publisher authentication. | **Must** | Prevents unauthorized access leakage of licensed publisher resources. | MOD-01, MOD-19 |
| **`FR-LIB-066`** | Restrict External Members from Prohibited Licensed Resources | Automatically enforce `LicenceMetadata` exclusions preventing unauthorized external/alumni/guest accounts from accessing campus-only licensed databases. | System | External member requests `LICENSED_EXTERNAL` resource. | Blocks access (`403`) and logs `DIGITAL_ACCESS_DENIED`. | Evaluated dynamically on every access request. | **Must** | Protects university against publisher licence breach. | MOD-19 |
| **`FR-LIB-067`** | Track Subscription Expiry Alerts & Renewal Reviews | Emit automated advance notifications via `MOD-13` to `RL-L07` and `RL-L03` ahead of configurable subscription renewal windows (e.g., 60/30/15 days before `valid_to`). | System | Active subscription approaching `valid_to`. | Dispatches renewal review alert via `MOD-13`. | Configurable lead-time thresholds. | **Should** | Prevents accidental lapses in critical academic e-journals. | MOD-13 |
| **`FR-LIB-068`** | Record Aggregated Privacy-Safe Digital Usage Metrics | Record anonymized, aggregated `UsageMetricSummary` counters (views, authorized redirects, COUNTER-compatible external report imports) per resource and department (`MOD-08`). | System / RL-L07 | Authorized digital access or vendor usage report import. | Aggregates usage counts without building invasive individual patron reading profiles. | Zero individual patron reading surveillance; aligns with DPDP minimization. | **Should** | Supports evidence-based subscription renewal decisions (`RPT-LIB-08`). | MOD-08, MOD-18 |
| **`FR-LIB-069`** | Manage Open-Access & OER Resource Tagging | Explicitly tag open-access resources with verified licence identifiers (e.g., CC-BY, CC-BY-SA, Public Domain) so they remain discoverable without requiring paid subscriptions. | RL-L07, RL-L06 | Open-access `DigitalResource` registered. | Marks `access_mode = 'OPEN_ACCESS'` and displays explicit licence badge. | Requires verified licence metadata field. | **Should** | Maximizes lawful open knowledge discovery. | MOD-15 |
| **`FR-LIB-070`** | Audit Digital Resource & Licence Modifications | Log all edits to `SubscriptionReference`, `LicenceMetadata`, and `DigitalResource` status in `LibraryAuditEvent` to prevent unauthorized licence tampering. | System / RL-L10 | Any digital resource or subscription write. | Records before/after hashes in immutable audit trail. | Only `RL-L07` / `RL-L03` authorized to modify (`403` for `RL-L06`). | **Must** | Detects and deters subscription metadata tampering. | MOD-19 |

### H. Institutional Repository (`FR-LIB-071`–`FR-LIB-080`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-071`** | Initiate Institutional Repository Submission | Allow students, research scholars, and faculty (`RL-L01`, `RL-L02`) to initiate a `RepositorySubmission` for theses, dissertations, conference papers, technical reports, or institutional publications. | RL-L01, RL-L02 | Active `MOD-01` identity & affiliation (`MOD-03`/`MOD-07`). | Creates `RepositorySubmission` (`DRAFT`) linked to researcher identity, `MOD-08` department ref, and optional `MOD-15` research output ref. | Distinct from `MOD-15` research project lifecycle (`MOD-15` remains owner of research management). | **Must** | Structured scholarly deposit workflow established. | MOD-03, MOD-07, MOD-08, MOD-15 |
| **`FR-LIB-072`** | Validate Required Repository Metadata (Dublin Core Aligned) | Validate mandatory descriptive and academic metadata (title, creators, advisor/contributor, department, degree/resource type, publication year, abstract, keywords, language) before submission (`TS-LIB-015`). | System / RL-L01, RL-L02 | Submission ready for deposit. | Rejects incomplete submissions (`422`) with exact missing field list; stores normalized metadata. | Validates UTF-8 multilingual scripts and optional DOI/ORCID references. | **Must** | Incomplete deposits are caught before reaching reviewers (`TS-LIB-015`). | MOD-15 |
| **`FR-LIB-073`** | Capture Mandatory Copyright & Rights Declaration | Require depositors to complete a structured `RightsDeclaration` confirming authorship/deposit authorization, licence choice (e.g., Institutional Access, CC licence, All Rights Reserved), and third-party copyright clearance (`TS-LIB-016`). | RL-L01, RL-L02 | Submission metadata validated. | Persists immutable `RightsDeclaration` linked to submission; blocks submission if unsigned (`422`). | Cannot publish any repository item lacking an approved `RightsDeclaration`. | **Must** | Prevents copyright infringement in the institutional repository. | MOD-17, MOD-19 |
| **`FR-LIB-074`** | Upload Authorized Repository Files to Encrypted Storage | Upload digital deposit files (PDF/A, datasets, supplementary files) via `MOD-01`/`MOD-19` private storage, recording SHA-256 fixity checksum, MIME type, byte size, and preservation metadata on `RepositoryVersion`. | RL-L01, RL-L02 | Submission in `DRAFT` or `REVISION_REQUIRED`. | Scans for malware, computes SHA-256 fixity checksum, stores opaque storage key (never public unauthenticated bucket until published & unembargoed). | Rejects executables/oversized files (`413`/`415`). | **Must** | Digital preservation integrity guaranteed from deposit onward. | MOD-01, MOD-19 |
| **`FR-LIB-075`** | Configure & Enforce Embargo Policies | Support configurable `EmbargoPolicy` periods (e.g., 6/12/24 months for pending patent/journal publication) hiding full-text downloads until `embargo_until` while optionally showing public metadata. | RL-L01, RL-L02, RL-L08 | Embargo requested with valid reason. | Enforces strict server-side download denial (`403`) on embargoed files until `now >= embargo_until`; auto-releases upon expiry. | Embargo overrides require `RL-L08` + documented authorization. | **Must** | Protects researcher publication/patent embargoes reliably. | MOD-15, MOD-19 |
| **`FR-LIB-076`** | Execute Independent Repository Metadata & Rights Review | Route submitted deposits to `RL-L08` (Repository Manager) for metadata quality, copyright declaration, and plagiarism/clearance-reference review (`RepositoryReview`). | RL-L08 | Submission in `SUBMITTED` state. | Records `APPROVE_FOR_PUBLICATION`, `REVISION_REQUIRED`, or `REJECT` with structured remarks and notifies depositor (`MOD-13`). | Enforces `SoD-LIB-01`: Cataloguing Officer (`RL-L06`) and depositor cannot self-approve publication (`403`, `TS-LIB-017`). | **Must** | Only vetted, rights-cleared works enter publication queue. | MOD-13, MOD-15, MOD-19 |
| **`FR-LIB-077`** | Publish Approved Repository Item & Assign Persistent Identifier | Transition reviewed submission to `PUBLISHED` `RepositoryItem`, mint an internal persistent handle/URI reference (and link external DOI if present), and index for discovery. | RL-L08 | `RepositoryReview` outcome is `APPROVE_FOR_PUBLICATION`; valid `RightsDeclaration`. | Creates `RepositoryItem` (`PUBLISHED`) + `RepositoryVersion` (`v1`), indexes metadata, notifies depositor & `MOD-15`. | Blocks unauthorized roles (`RL-L01`, `RL-L06`, `RL-L11`) with `403` (`TS-LIB-017`). | **Must** | Published scholarly works are persistent, discoverable, and rights-compliant. | MOD-13, MOD-15, MOD-19 |
| **`FR-LIB-078`** | Support Versioned Repository Corrections | Allow `RL-L08` to publish a corrected `RepositoryVersion` (`v2+`) with mandatory `change_note` while preserving prior versions and persistent URI (`TS-LIB-018`). | RL-L08 | Published `RepositoryItem` exists. | Appends new `RepositoryVersion` with new SHA-256 checksum and links `supersedes_version_id`. | Prior version metadata never silently overwritten. | **Must** | Scholarly corrections maintain full provenance (`TS-LIB-018`). | MOD-19 |
| **`FR-LIB-079`** | Execute Controlled Repository Withdrawal / Takedown | Allow `RL-L08` / `RL-L03` (with governance sign-off) to withdraw a published item (`WITHDRAWN`) for verified copyright takedown or academic-integrity retraction, replacing public view with a tombstone notice. | RL-L08, RL-L03 | Published item; documented takedown/retraction reason. | Blocks file downloads immediately (`410 Gone` / tombstone metadata), preserves audit and internal archival copy. | Mandatory reason code and governance reference (`MOD-17`). | **Must** | Lawful takedown handled cleanly without breaking persistent identifier history. | MOD-17, MOD-19 |
| **`FR-LIB-080`** | Periodic Digital Fixity Checksum Verification | Run scheduled SHA-256 fixity checks across stored `RepositoryVersion` blobs to detect bit-rot or storage tampering and alert `MOD-19` on any mismatch. | System / RL-L08 | Stored repository files exist. | Verifies stored checksum against object storage hash; emits `FIXITY_ALERT` to `MOD-19` on discrepancy. | Zero silent pass on checksum failure. | **Should** | Long-term digital preservation integrity verified continuously. | MOD-19 |

### I. Acquisition and Inventory (`FR-LIB-081`–`FR-LIB-090`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-081`** | Submit Resource Acquisition / Purchase Recommendation | Allow faculty (`RL-L02`), department coordinators (`MOD-08`), students (`RL-L01`), or librarians (`RL-L04`) to submit an `AcquisitionRequest` for new physical or digital resources. | RL-L01, RL-L02, RL-L04 | Authenticated user. | Creates `AcquisitionRequest` (`SUBMITTED`) with bibliographic details (title, ISBN/ISSN, edition, quantity, department justification). | Automatically runs duplicate holdings check against existing catalogue (`FR-LIB-082`). | **Must** | Structured collection-development intake replaces ad-hoc emails. | MOD-07, MOD-08 |
| **`FR-LIB-082`** | Run Automated Duplicate & Existing-Holdings Check | Check every `AcquisitionRequest` against existing `BibliographicRecord`, active `PhysicalItem` copies, and `DigitalResource` subscriptions before review. | System | Acquisition request submitted. | Attaches duplicate-check report showing existing branch copies/e-book availability. | Non-blocking diagnostic flag (allows legitimate additional-copy requests). | **Must** | Prevents accidental duplicate purchasing across faculty libraries. | MOD-08 |
| **`FR-LIB-083`** | Review & Recommend Acquisition Request | Allow `RL-L09` (Acquisition Officer) and `RL-L03`/`RL-L04` to evaluate budget headroom reference, academic relevance, and approve/reject `AcquisitionRequest`. | RL-L09, RL-L03, RL-L04 | Request in `SUBMITTED` state. | Transitions to `APPROVED_FOR_PROCUREMENT` or `REJECTED` with rationale and notifies requester (`MOD-13`). | `RL-L06` Cataloguing Officer cannot approve acquisitions (`SoD-LIB-01`). | **Must** | Transparent collection-development review trail. | MOD-13, MOD-17 |
| **`FR-LIB-084`** | Maintain Authorized Vendor Reference Directory | Maintain read/reference `VendorReference` records (vendor name, code, supply categories, status) synchronized with `MOD-17` central procurement where applicable. | RL-L09, RL-L03 | Authenticated `RL-L09` or `RL-L03`. | Stores non-financial vendor metadata linked to acquisition orders. | Unique `vendor_code`; `MOD-17` owns central vendor empanelment governance. | **Should** | Standardized vendor tracking without duplicating procurement ERP. | MOD-17 |
| **`FR-LIB-085`** | Create & Sync Acquisition Order Reference with `MOD-05`/`MOD-17` | Create an `AcquisitionOrderReference` linking approved `AcquisitionRequest` items to `MOD-17` procurement approval and `MOD-05` financial commitment/invoice reference (`TS-LIB-019`). | RL-L09 | Request `APPROVED_FOR_PROCUREMENT`. | Tracks order status (`ORDER_REQUESTED`, `ORDERED`, `PARTIALLY_RECEIVED`, `RECEIVED`, `CANCELLED`) and stores `mod05_commitment_ref`. | `MOD-11` never executes vendor payments; integration failure queues retry cleanly (`TS-LIB-019`). | **Must** | Clean operational tracking respecting `MOD-05`/`MOD-17` boundaries. | MOD-05, MOD-17 |
| **`FR-LIB-086`** | Receive Ordered Items & Trigger Accession Workflow | Log physical receipt of ordered copies against `AcquisitionOrderReference` (`quantity_received <= quantity_ordered`) and trigger `RL-L06` cataloguing and `AccessionRecord` creation. | RL-L09, RL-L06 | Order in `ORDERED` or `PARTIALLY_RECEIVED`. | Updates received counts, marks discrepancies (short/damaged shipment), and creates pending accession tasks. | Prevents over-receiving (`422`); emits receipt verification reference to `MOD-05`. | **Must** | Seamless bridge from procurement receipt into catalogued holdings. | MOD-05 |
| **`FR-LIB-087`** | Cancel Unfulfilled Acquisition Order Reference | Cancel an unreceived `AcquisitionOrderReference` with mandatory reason code and notify `MOD-05`/`MOD-17` for budget commitment release. | RL-L09, RL-L03 | Order not yet fully received. | Transitions order to `CANCELLED` and emits `acquisition.cancelled` reference. | Blocks cancellation of already-accessioned copies (`409`). | **Should** | Prevents stale open orders from skewing budget references. | MOD-05, MOD-17 |
| **`FR-LIB-088`** | Track Collection Development & Weeding Proposals | Allow librarians (`RL-L04`) to propose bulk collection weeding/withdrawal lists for `RL-L03` / committee sign-off before items transition to `WITHDRAWN` (`FR-LIB-028`). | RL-L04, RL-L03 | Active physical items identified for weeding. | Records proposed withdrawal batch, rationale (obsolete/damaged), and formal approval reference. | No item withdrawn without documented approval. | **Should** | Auditable lifecycle management of university library collections. | MOD-17, MOD-19 |
| **`FR-LIB-089`** | Reconcile Inventory Audit Discrepancies | Review `InventoryAudit` missing/misplaced findings (`FR-LIB-029`, `TS-LIB-020`), re-shelve found items, or escalate unrecovered items to `LostItemRecord` / `WITHDRAWN` review. | RL-L04, RL-L03 | Completed `InventoryAudit` with discrepancies. | Updates reconciliation status per discrepancy item and logs `INVENTORY_RECONCILED`. | Audit report preserves original discrepancy counts immutably. | **Must** | Closes the loop on physical stock verification. | MOD-19 |
| **`FR-LIB-090`** | Record Gift & Donated Resource Accessions | Support recording donated/gift books and manuscripts directly into `AcquisitionRequest` (`ACQUISITION_TYPE = 'GIFT'`) with donor metadata and `MOD-05`-free zero-cost accessioning. | RL-L09, RL-L06 | Donated item accepted by `RL-L04`/`RL-L03`. | Creates `AccessionRecord` tagged `GIFT` without generating a `MOD-05` vendor payment demand. | Donor attribution preserved on accession metadata. | **Should** | Supports university library gift and endowment collections cleanly. | MOD-17 |

### J. Reporting and Audit (`FR-LIB-091`–`FR-LIB-100`)

| ID | Title | Detailed Description | Actor | Preconditions | Expected Behavior | Validation Rules | Priority | Acceptance Criteria | Related Modules |
|---|---|---|---|---|---|---|---|---|---|
| **`FR-LIB-091`** | Generate Collection Size & Catalogue Growth Reports | Produce reports summarizing total titles, physical copies, digital resources, repository items, and monthly/annual catalogue growth (`RPT-LIB-01`, `RPT-LIB-02`). | RL-L03, RL-L04, RL-L06, RL-L10 | Authorized reporting role. | Aggregates by branch, collection, resource type, subject, and language. | Branch-scoped for branch librarians; global for `RL-L03`/`RL-L10`. | **Must** | Accurate collection metrics for accreditation (NAAC/NIRF) and planning. | MOD-18 |
| **`FR-LIB-092`** | Generate Physical Availability & Circulation Activity Reports | Produce live item availability, issue/return/renewal volumes, and peak-period circulation summaries (`RPT-LIB-03`, `RPT-LIB-04`). | RL-L03, RL-L04, RL-L05, RL-L10 | Authorized role. | Aggregates circulation activity by branch, membership category, and resource type. | Zero patron PII in aggregate circulation summaries. | **Must** | Supports staffing and collection allocation decisions. | MOD-18 |
| **`FR-LIB-093`** | Generate Overdue, Lost & Reservation Statistics Reports | Produce overdue aging summaries, lost/damaged counts, and reservation queue wait-time metrics (`RPT-LIB-05`, `RPT-LIB-06`). | RL-L03, RL-L04, RL-L05, RL-L10 | Authorized role. | Links overdue/lost counts with `MOD-05` settlement reference status. | Scoped to authorized branch; fine payment totals explicitly attributed to `MOD-05`. | **Must** | Surfaces high-demand titles and overdue bottlenecks. | MOD-05, MOD-18 |
| **`FR-LIB-094`** | Generate Membership Activity Summary | Produce active, renewing, suspended, and expired membership counts by category and department (`RPT-LIB-07`). | RL-L03, RL-L04, RL-L10 | Authorized role. | Aggregates membership trends without exposing individual patron borrowing histories. | Aggregate-only for non-circulation roles. | **Must** | Tracks university-wide library engagement accurately. | MOD-08, MOD-18 |
| **`FR-LIB-095`** | Generate Digital Resource & Subscription Status Reports | Produce digital resource catalogue summaries, active/expiring/expired subscription reports, and anonymized usage summaries (`RPT-LIB-08`, `RPT-LIB-09`). | RL-L03, RL-L07, RL-L10 | Authorized role. | Summarizes licensed vs. open-access holdings, upcoming renewals, and aggregated usage. | Masks sensitive vendor contract pricing details where restricted. | **Must** | Supports informed e-resource renewal governance. | MOD-05, MOD-18 |
| **`FR-LIB-096`** | Generate Institutional Repository Submission & Publication Reports | Produce repository deposit pipelines, review turnaround times, embargoed item counts, and published output by department (`RPT-LIB-10`). | RL-L03, RL-L08, RL-L10 | Authorized role. | Aggregates repository metrics keyed by `MOD-08` `org_unit_ref` and resource type. | Aligns with `MOD-15` scholarly output tracking. | **Must** | Transparent visibility into institutional scholarly output. | MOD-08, MOD-15, MOD-18 |
| **`FR-LIB-097`** | Generate Acquisition & Inventory Discrepancy Reports | Produce acquisition order pipeline summaries and stock-verification discrepancy reports (`RPT-LIB-11`, `RPT-LIB-12`). | RL-L03, RL-L04, RL-L09, RL-L10 | Authorized role. | Summarizes requested/ordered/received/cancelled items and missing/misplaced stock counts. | Links order totals strictly to `MOD-05` references. | **Must** | Enables rigorous library asset accountability. | MOD-05, MOD-19 |
| **`FR-LIB-098`** | Publish Anonymized Library KPIs to `MOD-18` | Publish de-identified collection, circulation, digital-usage, and repository KPIs to `MOD-18` (University Analytics) without transmitting patron borrowing PII (`RPT-LIB-13`). | System | Scheduled analytics sync. | Emits aggregated KPI payloads keyed by `library_id`, `org_unit_ref`, and `academic_session_ref`. | Zero individual patron `Loan` or `identity_id` records ever sent to `MOD-18`. | **Must** | `MOD-18` owns university-wide BI while patron privacy is preserved. | MOD-08, MOD-18 |
| **`FR-LIB-099`** | Maintain Append-Only Tamper-Evident Library Audit Trail | Record hash-chained `LibraryAuditEvent` entries for all catalogue edits, accession/weeding actions, circulation transactions, licence changes, repository publications/withdrawals, and exports. | System / RL-L10 | Any auditable library action. | Writes append-only event with actor, role, correlation ID, before/after hashes, and `prev_event_hash`. | `REVOKE UPDATE, DELETE` at DB layer; forwarded to `MOD-19` SIEM. | **Must** | Complete, tamper-evident operational audit trail. | MOD-19 |
| **`FR-LIB-100`** | Enforce Controlled Watermarked Report Exports | Gate all CSV/JSON/MARC report exports with explicit export permissions, rate limits, correlation metadata, and mandatory `REPORT_EXPORTED` audit logging. | RL-L03, RL-L04, RL-L07, RL-L08, RL-L10 | Export requested. | Generates scoped export and logs actor, filter criteria, and row count. | Blocks unauthorized bulk patron borrowing-history dumps (`403`). | **Must** | Prevents silent exfiltration of patron or licensed datasets. | MOD-19 |


---

## 21. Business Rules

| Rule ID | Business Rule Statement | Enforcement Point |
|---|---|---|
| `BR-LIB-01` | **Work vs. Copy Separation:** Bibliographic metadata (`BibliographicRecord`) and physical copies (`PhysicalItem`) are strictly separate entities (`1:N`). | Catalogue & Item services (`FR-LIB-011`, `021`) |
| `BR-LIB-02` | **Permanent Gap-Free Accession Register:** `AccessionRecord.accession_no` is globally unique and never deleted or reused even after item withdrawal. | Accession service (`FR-LIB-021`, `028`) |
| `BR-LIB-03` | **Single Active Loan per Copy:** A `PhysicalItem` may have at most one `ACTIVE` or `OVERDUE` `Loan` at any instant (`FOR UPDATE` + partial unique index). | Circulation service (`FR-LIB-041`) |
| `BR-LIB-04` | **Strict `MOD-05` Financial Ownership:** `MOD-11` never collects fine payments or pays acquisition vendors; financial settlements sync strictly via signed `MOD-05` webhooks. | Overdue/Lost/Acquisition (`FR-LIB-045`, `085`) |
| `BR-LIB-05` | **Copyright & Publisher Licence Integrity:** `MOD-11` never bypasses publisher authentication, never stores copyrighted licensed blobs without licence permission, and denies access on expired subscriptions. | Digital Resource service (`FR-LIB-061`, `065`) |
| `BR-LIB-06` | **Mandatory Repository Rights & Independent Approval:** Zero repository items may publish without a signed `RightsDeclaration` and independent `RL-L08` approval (`SoD-LIB-01`/`02`). | Repository service (`FR-LIB-073`, `076`, `077`) |
| `BR-LIB-07` | **No Hardcoded Institutional Policies:** Loan limits, due-date windows, fine rates, and embargo durations are configurable policy records (`BorrowingPolicy`, `EmbargoPolicy`). | Policy engine (`FR-LIB-005`) |
| `BR-LIB-08` | **Patron Reading Privacy:** Individual `Loan` histories are `Tier 3 Confidential` and excluded from public recommendations, bulk exports, and `MOD-18` analytics. | Circulation & Analytics (`FR-LIB-048`, `098`) |
| `BR-LIB-09` | **FIFO Reservation Fairness:** Returned copies with non-empty queues transition atomically to `RESERVED_HOLD` for the top queued patron and block competing renewals. | Circulation & Reservation (`FR-LIB-043`, `054`) |
| `BR-LIB-10` | **Immutable Historical Auditability:** Closed loans, status histories, repository versions, and `LibraryAuditEvent` rows are strictly append-only. | Schema & Audit (`FR-LIB-050`, `099`) |

---

## 22. Detailed Workflows

Total Workflows: **25** (`WF-LIB-01` through `WF-LIB-25`).

| ID | Workflow | Trigger | Initiating Actor | Preconditions | Steps | Authorization | Validation | Success Result | Failure Scenarios | Audit Event |
|---|---|---|---|---|---|---|---|---|---|---|
| **`WF-LIB-01`** | New Library Registration | New branch/library onboarded | RL-L03 | Valid `MOD-08` & `MOD-10` refs. | 1. Create `Library` (`DRAFT`) & `LibraryBranch`. 2. Assign staff & activate. | Library Admin. | Unique `library_code` (`409`). | Library `ACTIVE`. | Duplicate code (`409`). | ``LIBRARY_CREATED`` |
| **`WF-LIB-02`** | Collection Creation | New collection defined | RL-L03 / RL-L04 | Active `LibraryBranch`. | 1. Define `LibraryCollection` + access/circulation rules. 2. Map `ShelfLocation`s. | Library Admin / Librarian. | Unique `(branch_id, collection_code)`. | Collection active. | Invalid branch (`404`). | ``COLLECTION_CREATED`` |
| **`WF-LIB-03`** | Bibliographic Record Creation | New work catalogued | RL-L06 | Valid `ResourceType`. | 1. Enter work metadata. 2. Validate ISBN/ISSN/DOI & duplicate check. 3. Link creators/subjects & index. | Cataloguing Officer. | Valid metadata (`422`); duplicate check (`409`). | Record discoverable. | Invalid ISBN/metadata (`422`). | ``BIB_RECORD_CREATED`` |
| **`WF-LIB-04`** | Bibliographic Metadata Correction | Metadata error spotted | RL-L06 / RL-L04 | Record exists; `ETag` present. | 1. Lock via `If-Match`. 2. Apply normalized edits & re-index. | Cataloguing Officer / Librarian. | Optimistic lock (`412`). | Metadata updated cleanly. | Stale `ETag` (`412`). | ``BIB_RECORD_UPDATED`` |
| **`WF-LIB-05`** | Physical Item Accession | New copy acquired/received | RL-L06 / RL-L04 | Parent `BibliographicRecord` exists. | 1. Create `PhysicalItem` + `AccessionRecord` + barcode/RFID. 2. Assign `ShelfLocation`. | Cataloguing Officer / Librarian. | Globally unique `accession_no` & `barcode_ref`. | Copy `AVAILABLE`. | Duplicate accession (`409`). | ``ITEM_ACCESSIONED`` |
| **`WF-LIB-06`** | Item Classification | Work requires call number | RL-L06 | Bibliographic record exists. | 1. Assign DDC/UDC/LCC `ClassificationRecord`. 2. Sync shelf call-number label. | Cataloguing Officer. | Valid scheme & class number. | Item classified. | Invalid scheme (`422`). | ``ITEM_CLASSIFIED`` |
| **`WF-LIB-07`** | Library Membership Activation | Student/faculty joins library | RL-L04 / RL-L05 | Active `MOD-01` & `MOD-03`/`07` affiliation. | 1. Verify upstream affiliation. 2. Create `LibraryMembership` (`ACTIVE`) & bind card ref. | Librarian / Circulation Officer. | Unique per `identity_id`; active affiliation. | Member `ACTIVE`. | Inactive student (`422`). | ``MEMBERSHIP_ACTIVATED`` |
| **`WF-LIB-08`** | Membership Renewal | Membership nearing expiry | RL-L04 / RL-L05 | Active affiliation; zero blocking holds. | 1. Re-verify `MOD-03`/`07` & `MOD-05` no-dues. 2. Extend `valid_until`. | Librarian / Circulation Officer. | Zero unresolved lost/overdue blocks. | Membership renewed. | Pending dues (`409`). | ``MEMBERSHIP_RENEWED`` |
| **`WF-LIB-09`** | Book Issue | Patron checks out physical copy | RL-L05 | Active member; `AVAILABLE` circulating copy. | 1. Lock `PhysicalItem` (`FOR UPDATE`). 2. Check quota & reservation hold. 3. Create `Loan` + `due_at`; set `ISSUED`. | Circulation Officer. | No concurrent issue (`409`); valid member (`422`). | Loan `ACTIVE`. | Double-issue race (`409`); suspended member (`403`). | ``ITEM_ISSUED`` |
| **`WF-LIB-10`** | Book Return | Patron returns copy | RL-L05 | Active `Loan` exists. | 1. Close `Loan` (`RETURNED`). 2. Check late -> `OverdueRecord`. 3. Set `AVAILABLE` or `RESERVED_HOLD` for queue. | Circulation Officer. | Idempotent; valid active loan. | Copy returned cleanly. | Not issued (`409`). | ``ITEM_RETURNED`` |
| **`WF-LIB-11`** | Loan Renewal | Patron extends due date | RL-L01 / RL-L02 / RL-L05 | Active loan; renewals left; zero reservations. | 1. Verify policy & empty queue. 2. Increment `renewal_count` & update `due_at`. | Member (own) / Circulation Officer. | Zero active reservations (`409`). | Loan renewed. | Queue exists (`409`); limit hit (`422`). | ``LOAN_RENEWED`` |
| **`WF-LIB-12`** | Resource Reservation | All branch copies issued | RL-L01 / RL-L02 | Active member; within reservation cap. | 1. Create `Reservation` (`QUEUED`) & FIFO `ReservationQueueEntry`. 2. Notify upon return. | Member (own). | No duplicate active reservation (`409`). | Patron queued. | Duplicate (`409`); reference-only (`422`). | ``RESERVATION_CREATED`` |
| **`WF-LIB-13`** | Reservation Expiry | Pickup window elapsed | System | `now > pickup_expires_at`. | 1. Mark reservation `EXPIRED`. 2. Promote next queue entry or release item to `AVAILABLE`. 3. Notify via `MOD-13`. | System scheduler. | Atomic item lock. | Hold released cleanly. | Already issued (no-op). | ``RESERVATION_EXPIRED`` |
| **`WF-LIB-14`** | Overdue Handling | Loan passes `due_at` | System / RL-L05 | `Loan` active past `due_at`. | 1. Transition `OVERDUE` & log `OverdueRecord`. 2. Notify patron (`MOD-13`). 3. Emit fine demand to `MOD-05`. | System / Circulation Officer. | Configurable grace & fine ref. | Overdue tracked & billed via `MOD-05`. | `MOD-05` timeout -> retry queue. | ``LOAN_OVERDUE`` |
| **`WF-LIB-15`** | Lost Resource Handling | Copy declared lost | RL-L04 / RL-L05 | Active loan or audit missing. | 1. Create `LostItemRecord`; mark item `LOST`. 2. Emit replacement demand to `MOD-05`. 3. Clear hold on `MOD-05` paid webhook. | Librarian / Circulation Officer. | Never collects cash inside `MOD-11`. | Lost item settled. | Unsigned `MOD-05` callback (`401`). | ``ITEM_MARKED_LOST`` |
| **`WF-LIB-16`** | Damaged Resource Handling | Copy returned/found damaged | RL-L04 / RL-L05 | Physical item exists. | 1. Log `DamagedItemRecord`; set `DAMAGED`/`UNDER_REPAIR`. 2. Emit optional repair demand to `MOD-05`. | Librarian / Circulation Officer. | Mandatory severity & notes. | Item quarantined. | Invalid item (`404`). | ``ITEM_MARKED_DAMAGED`` |
| **`WF-LIB-17`** | Inter-Library Item Transfer | Copy moved across branches | RL-L03 / RL-L04 | Copy `AVAILABLE`. | 1. Dispatch (`IN_TRANSIT`). 2. Target branch verifies barcode & receives (`AVAILABLE`). | Library Admin / Librarian. | Blocks `ISSUED`/`RESERVED_HOLD` (`409`). | Branch custody updated. | Item checked out (`409`). | ``ITEM_TRANSFERRED`` |
| **`WF-LIB-18`** | Digital Resource Registration | New e-book/e-journal/DB added | RL-L07 | Provider & bibliographic record exist. | 1. Create `DigitalResource`. 2. Link `SubscriptionReference` & `LicenceMetadata`. | Digital Resource Admin. | Mandatory licence class (`422`). | E-resource catalogued. | Missing licence (`422`). | ``DIGITAL_RESOURCE_CREATED`` |
| **`WF-LIB-19`** | Electronic Subscription Update | Renewal or expiry occurs | RL-L07 / System | Subscription exists. | 1. Update `valid_from`/`valid_to` & licence terms (or auto-expire on `valid_to`). 2. Audit change. | Digital Resource Admin. | `valid_to > valid_from`. | Subscription status current. | Unauthorized edit (`403`). | ``SUBSCRIPTION_UPDATED`` |
| **`WF-LIB-20`** | Repository Submission | Author deposits scholarly work | RL-L01 / RL-L02 | Active identity; mandatory metadata & `RightsDeclaration`. | 1. Validate Dublin Core metadata. 2. Capture `RightsDeclaration` & optional `EmbargoPolicy`. 3. Upload file + SHA-256 checksum. | Student / Faculty Member. | Complete metadata & signed rights (`422`). | Submission `SUBMITTED`. | Missing metadata/rights (`422`). | ``REPOSITORY_SUBMITTED`` |
| **`WF-LIB-21`** | Repository Review & Approval | Deposit queued for vetting | RL-L08 | Submission `SUBMITTED`. | 1. Verify metadata, rights, fixity checksum. 2. Record `RepositoryReview` (`APPROVE`/`REVISION`/`REJECT`). | Repository Manager (`SoD-LIB-01`). | Depositor & `RL-L06` blocked (`403`). | Approved for publication. | Unauthorized reviewer (`403`). | ``REPOSITORY_REVIEWED`` |
| **`WF-LIB-22`** | Repository Publication | Approved deposit published | RL-L08 | `RepositoryReview` approved; valid rights. | 1. Mint persistent URI & create `RepositoryItem` (`PUBLISHED`). 2. Enforce embargo if set; index metadata & notify `MOD-15`. | Repository Manager. | Blocks `RL-L06`/`RL-L11` (`403`). | Work published. | Missing approval (`409`). | ``REPOSITORY_PUBLISHED`` |
| **`WF-LIB-23`** | Acquisition Request | New resource requested | RL-L01 / RL-L02 / RL-L09 | Authenticated requester. | 1. Submit `AcquisitionRequest` + duplicate holdings check. 2. Review & create `AcquisitionOrderReference` linked to `MOD-05`/`17`. | Acquisition Officer / Library Admin. | Non-financial inside `MOD-11`. | Order reference tracked. | `MOD-05`/`17` outage -> retry queue. | ``ACQUISITION_ORDERED`` |
| **`WF-LIB-24`** | Inventory Verification | Stock audit scheduled | RL-L04 / RL-L03 | Active branch/collection. | 1. Open `InventoryAudit`. 2. Reconcile scanned barcodes vs. expected holdings. 3. Generate discrepancy report. | Librarian / Library Admin. | Zero silent deletion of missing items. | Audit reconciled. | Unverified items escalated. | ``INVENTORY_AUDITED`` |
| **`WF-LIB-25`** | Resource Withdrawal | Item weeded or repo takedown | RL-L03 / RL-L08 | Formal withdrawal/takedown approval. | 1. Physical: set `WITHDRAWN` (keep accession). 2. Repo: set `WITHDRAWN` tombstone & block downloads. | Library Admin / Repo Manager. | Blocks weeding of `ISSUED` items (`409`). | Resource withdrawn cleanly. | Active loan (`409`). | ``RESOURCE_WITHDRAWN`` |

---

## 23. Data Model

### 23.1 Schema Strategy & Normalization

- **Logical Schema:** `library` inside PostgreSQL (with SQLite local Termux test parity; zero live MSUB database schemas invented).
- **Concurrency & Uniqueness Constraints:**
  - `uq_accession_no`: `UNIQUE(accession_no)` on `AccessionRecord`
  - `uq_item_barcode`: `UNIQUE(barcode_ref)` and `UNIQUE(rfid_tag_ref)` on `PhysicalItem`
  - `uq_loan_active_item`: `UNIQUE(item_id) WHERE status IN ('ACTIVE', 'OVERDUE')` on `Loan`
  - `uq_reservation_active`: `UNIQUE(bib_id, membership_id) WHERE status IN ('QUEUED', 'READY_FOR_PICKUP')` on `Reservation`
  - `uq_repo_persistent_uri`: `UNIQUE(persistent_uri)` on `RepositoryItem`
- **Recommended Indexes:**
  - `idx_bib_fts` (GIN full-text search index over title, subtitle, abstract, creators, subjects)
  - `idx_res_id_scheme_val (id_scheme, id_value_normalized)`
  - `idx_item_bib_branch_status (bib_id, branch_id, status)`
  - `idx_loan_member_status_due (membership_id, status, due_at)`
  - `idx_res_queue_bib_pos (bib_id, branch_id, queue_position)`
  - `idx_sub_status_valid_to (status, valid_to)`
  - `idx_lib_audit_entity (entity_type, entity_id, occurred_at DESC)`
- **Historical Preservation & Archival:** Accession registers, repository versions, and audit chains are retained permanently; closed loan records archive read-only by academic year with optional institutional patron-link anonymization (`ORQ-LIB-009`).

---

## 24. Entity Definitions

Total Conceptual Entities: **40** (`library` schema).

| # | Entity | Purpose | Primary Key | Important Attributes | Foreign Keys | Constraints | Relationships | Lifecycle | Sensitivity |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`Library`** | Master library unit (Central, Faculty, Department, Specialized). | `library_id` (UUID) | `library_code`, `name`, `library_type`, `org_unit_ref`, `status`, `effective_from`, `effective_to` | None | `UNIQUE(library_code)` | 1:N `LibraryBranch` | Draft -> Active -> Closed -> Archived | Tier 1 Public |
| 2 | **`LibraryBranch`** | Physical branch or reading-room wing mapped to `MOD-10` campus locations. | `branch_id` (UUID) | `library_id`, `branch_code`, `name`, `mod10_location_ref`, `operating_hours_json`, `status` | `library_id` -> `Library` | `UNIQUE(library_id, branch_code)` | 1:N `LibraryCollection`, `ShelfLocation` | Active -> Temporarily_Closed -> Archived | Tier 1 Public |
| 3 | **`LibraryCollection`** | Logical resource collection within a branch (General, Reference, Rare, E-Books, Theses). | `collection_id` (UUID) | `branch_id`, `collection_code`, `name`, `is_circulating`, `access_policy_ref`, `status` | `branch_id` -> `LibraryBranch` | `UNIQUE(branch_id, collection_code)` | 1:N `PhysicalItem`, `DigitalResource` | Active -> Retired | Tier 1 Public |
| 4 | **`ResourceType`** | Configurable taxonomy of knowledge resources (Book, E-Book, Journal, Thesis, Report, AV). | `resource_type_id` (UUID) | `type_code`, `name`, `is_physical`, `is_digital`, `is_active` | None | `UNIQUE(type_code)` | 1:N `BibliographicRecord`, `BorrowingPolicy` | Active -> Retired | Tier 1 Public |
| 5 | **`BibliographicRecord`** | Work/publication-level normalized metadata record separate from owned copies. | `bib_id` (UUID) | `resource_type_id`, `title`, `subtitle`, `edition`, `publisher`, `publication_year`, `language_code`, `abstract`, `discovery_status`, `version`, `created_at` | `resource_type_id` -> `ResourceType` | Mandatory `title`; optimistic `version` (`ETag`) | 1:N `ResourceIdentifier`, `PhysicalItem`, `DigitalResource`, `ClassificationRecord` | Draft -> Published -> Superseded -> Suppressed | Tier 1 Public |
| 6 | **`ResourceIdentifier`** | Normalized standard identifier (ISBN-10/13, ISSN, DOI, URI) linked to a work. | `identifier_id` (UUID) | `bib_id`, `id_scheme`, `id_value_normalized`, `is_primary` | `bib_id` -> `BibliographicRecord` | `UNIQUE(id_scheme, id_value_normalized)` (where standard unique) | N:1 `BibliographicRecord` | Active -> Alias | Tier 1 Public |
| 7 | **`Creator`** | Authority-controlled primary author or institutional creator record. | `creator_id` (UUID) | `canonical_name`, `creator_type`, `orcid_ref`, `authority_uri` | None | Indexed normalized name | M:N `BibliographicRecord` | Active -> Merged | Tier 1 Public |
| 8 | **`Contributor`** | Secondary contributor (editor, translator, thesis advisor, illustrator) linked to a work. | `contributor_id` (UUID) | `bib_id`, `creator_id`, `role_code`, `display_order` | `bib_id` -> `BibliographicRecord`; `creator_id` -> `Creator` | `UNIQUE(bib_id, creator_id, role_code)` | N:1 `BibliographicRecord` | Active | Tier 1 Public |
| 9 | **`Subject`** | Controlled subject heading or keyword term (LCSH/DDC/local taxonomy). | `subject_id` (UUID) | `term`, `vocabulary_scheme`, `parent_subject_id` | `parent_subject_id` -> `Subject` (nullable) | `UNIQUE(vocabulary_scheme, term)` | M:N `BibliographicRecord` | Active -> Deprecated | Tier 1 Public |
| 10 | **`ClassificationRecord`** | Call number and classification scheme assignment (DDC, UDC, LCC) for a work. | `classification_id` (UUID) | `bib_id`, `scheme_code`, `class_number`, `cutter_code`, `is_primary` | `bib_id` -> `BibliographicRecord` | `UNIQUE(bib_id, scheme_code, class_number)` | N:1 `BibliographicRecord` | Active -> Superseded | Tier 1 Public |
| 11 | **`PhysicalItem`** | Specific owned physical copy of a bibliographic work. | `item_id` (UUID) | `bib_id`, `branch_id`, `collection_id`, `shelf_location_id`, `barcode_ref`, `rfid_tag_ref`, `is_reference_only`, `status`, `version` | `bib_id` -> `BibliographicRecord`; `branch_id` -> `LibraryBranch`; `collection_id` -> `LibraryCollection`; `shelf_location_id` -> `ShelfLocation` | `UNIQUE(barcode_ref)`; `UNIQUE(rfid_tag_ref)` | 1:1 `AccessionRecord`; 1:N `Loan`, `ItemStatusHistory` | Available -> Issued / Reserved_Hold / In_Transit / Damaged / Lost / Withdrawn | Tier 2 Internal |
| 12 | **`AccessionRecord`** | Permanent institutional accession register entry for an owned copy. | `accession_id` (UUID) | `item_id`, `accession_no`, `acquisition_type`, `order_ref_id`, `donor_ref`, `accessioned_by`, `accessioned_at` | `item_id` -> `PhysicalItem`; `order_ref_id` -> `AcquisitionOrderReference` (nullable) | `UNIQUE(accession_no)`; `UNIQUE(item_id)`; append-only | 1:1 `PhysicalItem` | Immutable Permanent Record | Tier 2 Internal |
| 13 | **`ShelfLocation`** | Physical aisle, rack, and shelf coordinates inside a library branch. | `shelf_location_id` (UUID) | `branch_id`, `collection_id`, `shelf_code`, `aisle`, `rack`, `shelf_label`, `is_active` | `branch_id` -> `LibraryBranch`; `collection_id` -> `LibraryCollection` | `UNIQUE(branch_id, shelf_code)` | 1:N `PhysicalItem` | Active -> Retired | Tier 1 Public |
| 14 | **`ItemStatusHistory`** | Immutable timeline of status and branch custody changes for a physical copy. | `item_hist_id` (UUID) | `item_id`, `from_status`, `to_status`, `from_branch_id`, `to_branch_id`, `changed_by`, `reason`, `changed_at` | `item_id` -> `PhysicalItem` | Append-only | N:1 `PhysicalItem` | Immutable Append-Only | Tier 2 Internal |
| 15 | **`MembershipCategory`** | Configurable patron membership tier (Student, Faculty, Staff, Scholar, External). | `membership_category_id` (UUID) | `category_code`, `name`, `default_validity_months`, `allows_licensed_eresources`, `is_active` | None | `UNIQUE(category_code)` | 1:N `LibraryMembership`, `BorrowingPolicy` | Active -> Retired | Tier 1 Public |
| 16 | **`LibraryMembership`** | Patron membership profile referencing canonical `MOD-01` identity (zero duplicated PII). | `membership_id` (UUID) | `member_code`, `identity_ref`, `membership_category_id`, `home_org_unit_ref`, `card_identifier_ref`, `library_scope_json`, `valid_from`, `valid_until`, `status` | `membership_category_id` -> `MembershipCategory` | `UNIQUE(member_code)`; partial `UNIQUE(identity_ref)` where active; `UNIQUE(card_identifier_ref)` | 1:N `Loan`, `Reservation` | Active -> Suspended -> Expired -> Archived | Tier 3 Confidential |
| 17 | **`BorrowingPolicy`** | Versioned circulation rule matrix by membership category, resource type, and collection. | `policy_id` (UUID) | `membership_category_id`, `resource_type_id`, `collection_id`, `max_loans`, `loan_days`, `max_renewals`, `max_reservations`, `pickup_hold_days`, `grace_days`, `fine_rate_ref`, `effective_from`, `effective_to` | `membership_category_id` -> `MembershipCategory`; `resource_type_id` -> `ResourceType` | Non-negative integers; `effective_to IS NULL OR effective_to > effective_from` | Referenced by `Loan` & `Reservation` | Active -> Superseded | Tier 2 Internal |
| 18 | **`Loan`** | Authoritative circulation checkout record binding one physical copy to one member. | `loan_id` (UUID) | `item_id`, `membership_id`, `policy_id`, `issued_by`, `issued_at`, `due_at`, `returned_at`, `renewal_count`, `exception_reason`, `status` | `item_id` -> `PhysicalItem`; `membership_id` -> `LibraryMembership`; `policy_id` -> `BorrowingPolicy` | Partial `UNIQUE(item_id)` where `status IN ('ACTIVE','OVERDUE')` | 1:N `LoanStatusHistory`; 1:1 `OverdueRecord` (optional) | Active -> Overdue -> Returned / Lost | Tier 3 Confidential |
| 19 | **`LoanStatusHistory`** | Append-only ledger of issue, renewal, recall, overdue, and return transitions. | `loan_hist_id` (UUID) | `loan_id`, `from_status`, `to_status`, `actor_id`, `remarks`, `changed_at` | `loan_id` -> `Loan` | Append-only | N:1 `Loan` | Immutable Append-Only | Tier 3 Confidential |
| 20 | **`Reservation`** | Member hold request on an unavailable circulating bibliographic resource. | `reservation_id` (UUID) | `bib_id`, `membership_id`, `pickup_branch_id`, `assigned_item_id` (nullable), `status`, `pickup_expires_at`, `created_at` | `bib_id` -> `BibliographicRecord`; `membership_id` -> `LibraryMembership` | Partial `UNIQUE(bib_id, membership_id)` where `status IN ('QUEUED','READY_FOR_PICKUP')` | 1:1 `ReservationQueueEntry` | Queued -> Ready_For_Pickup -> Fulfilled / Expired / Cancelled | Tier 3 Confidential |
| 21 | **`ReservationQueueEntry`** | Deterministic FIFO queue position record for active reservations. | `queue_entry_id` (UUID) | `reservation_id`, `bib_id`, `branch_id`, `queue_position`, `enqueued_at` | `reservation_id` -> `Reservation` | `UNIQUE(reservation_id)` | 1:1 `Reservation` | Queued -> Promoted -> Closed | Tier 2 Internal |
| 22 | **`OverdueRecord`** | Overdue tracking and `MOD-05` fine-demand reference linked to a late loan. | `overdue_id` (UUID) | `loan_id`, `days_overdue`, `fine_policy_ref`, `mod05_fee_demand_id`, `mod05_settlement_status`, `created_at`, `settled_at` | `loan_id` -> `Loan` | `UNIQUE(loan_id)`; `days_overdue >= 1` | 1:1 `Loan` | Open -> Demand_Sent -> Settled / Waived | Tier 3 Confidential |
| 23 | **`LostItemRecord`** | Formal lost-item incident and `MOD-05` replacement settlement reference. | `lost_record_id` (UUID) | `item_id`, `loan_id` (nullable), `reported_by`, `mod05_fee_demand_id`, `settlement_status`, `reported_at`, `resolved_at` | `item_id` -> `PhysicalItem`; `loan_id` -> `Loan` | Valid settlement enum | N:1 `PhysicalItem` | Reported -> Demand_Sent -> Resolved | Tier 3 Confidential |
| 24 | **`DamagedItemRecord`** | Physical damage inspection and repair/fee reference record. | `damage_record_id` (UUID) | `item_id`, `loan_id` (nullable), `severity`, `inspection_notes`, `mod05_fee_demand_id`, `logged_by`, `logged_at` | `item_id` -> `PhysicalItem`; `loan_id` -> `Loan` | Valid severity enum | N:1 `PhysicalItem` | Logged -> In_Repair -> Resolved / Withdrawn | Tier 2 Internal |
| 25 | **`ElectronicProvider`** | Publisher, aggregator, or consortium provider of digital library resources. | `provider_id` (UUID) | `provider_code`, `name`, `auth_method_ref`, `support_contact_ref`, `status` | None | `UNIQUE(provider_code)` | 1:N `SubscriptionReference`, `DigitalResource` | Active -> Inactive | Tier 2 Internal |
| 26 | **`SubscriptionReference`** | Effective-dated institutional subscription metadata (non-ledger). | `subscription_id` (UUID) | `provider_id`, `subscription_code`, `valid_from`, `valid_to`, `funding_source_ref`, `mod05_commitment_ref`, `status` | `provider_id` -> `ElectronicProvider` | `UNIQUE(subscription_code)`; `valid_to > valid_from` | 1:1 `LicenceMetadata`; 1:N `DigitalResource` | Trial -> Active -> Expired / Cancelled | Tier 2 Internal |
| 27 | **`LicenceMetadata`** | Structured copyright and publisher access-entitlement rules for a subscription. | `licence_id` (UUID) | `subscription_id`, `permitted_categories_json`, `concurrent_user_cap`, `ill_permitted`, `local_storage_permitted`, `redistribution_prohibited`, `terms_summary` | `subscription_id` -> `SubscriptionReference` | `UNIQUE(subscription_id)`; `redistribution_prohibited = true` default | 1:1 `SubscriptionReference` | Active -> Superseded | Tier 2 Internal |
| 28 | **`DigitalResource`** | Metadata record for an e-book, e-journal, database, or OER distinct from file storage. | `digital_resource_id` (UUID) | `bib_id`, `provider_id`, `subscription_id` (nullable), `collection_id`, `access_mode`, `access_url_ref`, `open_licence_code`, `status` | `bib_id` -> `BibliographicRecord`; `provider_id` -> `ElectronicProvider`; `subscription_id` -> `SubscriptionReference` | `access_mode = 'LICENSED_EXTERNAL'` requires non-null `subscription_id` | N:1 `BibliographicRecord`, `SubscriptionReference` | Active -> Suspended -> Expired -> Archived | Tier 1 Public (metadata) / Tier 2 (access ref) |
| 29 | **`UsageMetricSummary`** | Privacy-safe aggregated digital resource usage metrics (zero individual patron profiling). | `usage_metric_id` (UUID) | `digital_resource_id`, `org_unit_ref`, `period_month`, `authorized_access_count`, `denied_count`, `source_type` | `digital_resource_id` -> `DigitalResource` | `UNIQUE(digital_resource_id, org_unit_ref, period_month, source_type)` | N:1 `DigitalResource` | Append/Aggregate | Tier 2 Internal |
| 30 | **`RepositorySubmission`** | In-progress scholarly deposit workflow record prior to publication. | `submission_id` (UUID) | `submission_no`, `depositor_identity_ref`, `org_unit_ref`, `mod15_output_ref`, `metadata_json`, `status`, `submitted_at` | None (links to `RepositoryItem` on publish) | `UNIQUE(submission_no)` | 1:1 `RightsDeclaration`, `EmbargoPolicy`; 1:N `RepositoryReview` | Draft -> Submitted -> Revision_Required -> Approved / Rejected | Tier 3 Confidential |
| 31 | **`RightsDeclaration`** | Mandatory author copyright, deposit licence, and third-party clearance declaration. | `rights_id` (UUID) | `submission_id`, `licence_type`, `author_confirmed`, `third_party_cleared`, `declared_by`, `declared_at` | `submission_id` -> `RepositorySubmission` | `UNIQUE(submission_id)`; `author_confirmed = true` | 1:1 `RepositorySubmission` | Immutable Record | Tier 3 Confidential |
| 32 | **`EmbargoPolicy`** | Time-bounded full-text access restriction attached to a repository submission/item. | `embargo_id` (UUID) | `submission_id`, `embargo_until`, `reason_code`, `authorized_by`, `status` | `submission_id` -> `RepositorySubmission` | `embargo_until > created_at` | 1:1 `RepositorySubmission` / `RepositoryItem` | Active -> Lifted / Expired | Tier 2 Internal |
| 33 | **`RepositoryReview`** | Independent metadata and rights vetting record by `RL-L08`. | `repo_review_id` (UUID) | `submission_id`, `reviewer_id`, `outcome`, `remarks`, `reviewed_at` | `submission_id` -> `RepositorySubmission` | `reviewer_id` != depositor & != `RL-L06` (`SoD-LIB-01`) | N:1 `RepositorySubmission` | Immutable Record | Tier 3 Confidential |
| 34 | **`RepositoryItem`** | Published institutional repository record with persistent URI. | `repo_item_id` (UUID) | `persistent_uri`, `bib_id`, `submission_id`, `org_unit_ref`, `mod15_output_ref`, `current_version_no`, `tombstone_reason`, `status`, `published_at` | `bib_id` -> `BibliographicRecord`; `submission_id` -> `RepositorySubmission` | `UNIQUE(persistent_uri)` | 1:N `RepositoryVersion` | Published -> Embargoed -> Withdrawn (Tombstone) | Tier 1 Public (metadata) |
| 35 | **`RepositoryVersion`** | Versioned digital file reference and preservation fixity checksum. | `repo_version_id` (UUID) | `repo_item_id`, `version_no`, `supersedes_version_id`, `storage_object_key`, `sha256_checksum`, `mime_type`, `byte_size`, `change_note`, `last_fixity_verified_at` | `repo_item_id` -> `RepositoryItem` | `UNIQUE(repo_item_id, version_no)`; valid 64-char SHA-256 | N:1 `RepositoryItem` | Active -> Superseded | Tier 1 Public (unembargoed) / Tier 3 (embargoed) |
| 36 | **`VendorReference`** | Non-financial library supplier reference aligned with `MOD-17` procurement. | `vendor_id` (UUID) | `vendor_code`, `name`, `supply_categories_json`, `mod17_vendor_ref`, `status` | None | `UNIQUE(vendor_code)` | 1:N `AcquisitionOrderReference` | Active -> Inactive | Tier 2 Internal |
| 37 | **`AcquisitionRequest`** | Patron or librarian recommendation to acquire a physical or digital resource. | `acq_request_id` (UUID) | `request_no`, `requested_by`, `org_unit_ref`, `acquisition_type`, `title`, `isbn_issn`, `quantity`, `duplicate_check_json`, `status`, `reviewed_by` | None | `UNIQUE(request_no)`; `quantity >= 1` | 1:N `AcquisitionOrderReference` | Submitted -> Approved_For_Procurement / Rejected -> Fulfilled | Tier 2 Internal |
| 38 | **`AcquisitionOrderReference`** | Operational order tracking reference linked to `MOD-05`/`MOD-17` procurement. | `order_ref_id` (UUID) | `order_no`, `acq_request_id`, `vendor_id`, `mod05_commitment_ref`, `mod17_procurement_ref`, `quantity_ordered`, `quantity_received`, `status`, `ordered_at` | `acq_request_id` -> `AcquisitionRequest`; `vendor_id` -> `VendorReference` | `UNIQUE(order_no)`; `quantity_received <= quantity_ordered` | N:1 `AcquisitionRequest`, `VendorReference` | Order_Requested -> Ordered -> Partially_Received -> Received / Cancelled | Tier 2 Internal |
| 39 | **`InventoryAudit`** | Periodic stock verification audit session and discrepancy summary. | `inventory_audit_id` (UUID) | `branch_id`, `collection_id`, `conducted_by`, `expected_count`, `verified_count`, `missing_count`, `misplaced_count`, `discrepancies_json`, `status`, `started_at`, `closed_at` | `branch_id` -> `LibraryBranch`; `collection_id` -> `LibraryCollection` | `verified_count >= 0` | N:1 `LibraryBranch` | Open -> Reconciled -> Closed | Tier 2 Internal |
| 40 | **`LibraryAuditEvent`** | Append-only, SHA-256 hash-chained audit trail across all `MOD-11` operations. | `audit_event_id` (UUID) | `event_seq`, `event_type`, `entity_type`, `entity_id`, `actor_id`, `actor_role`, `correlation_id`, `before_hash`, `after_hash`, `metadata_json`, `prev_event_hash`, `event_hash`, `occurred_at` | Logical cross-entity ref | Append-only (`REVOKE UPDATE, DELETE`); zero raw patron reading dumps in logs | Logical link to all `MOD-11` entities | Immutable Append-Only | Tier 3 Confidential (Tamper-Evident) |

---

## 25. ER Diagram

```mermaid
erDiagram
    Library ||--o{ LibraryBranch : operates
    LibraryBranch ||--o{ LibraryCollection : organizes
    LibraryBranch ||--o{ ShelfLocation : maps
    ResourceType ||--o{ BibliographicRecord : types
    BibliographicRecord ||--o{ ResourceIdentifier : identified_by
    BibliographicRecord ||--o{ Contributor : credited_to
    Creator ||--o{ Contributor : contributes
    BibliographicRecord ||--o{ ClassificationRecord : classified_by
    BibliographicRecord ||--o{ PhysicalItem : instantiated_as
    LibraryCollection ||--o{ PhysicalItem : holds
    ShelfLocation ||--o{ PhysicalItem : shelves
    PhysicalItem ||--|| AccessionRecord : registered_by
    PhysicalItem ||--o{ ItemStatusHistory : tracks
    MembershipCategory ||--o{ LibraryMembership : classifies
    MembershipCategory ||--o{ BorrowingPolicy : governs
    LibraryMembership ||--o{ Loan : borrows
    PhysicalItem ||--o{ Loan : loaned_via
    Loan ||--o{ LoanStatusHistory : logs
    Loan ||--o| OverdueRecord : accrues
    PhysicalItem ||--o{ LostItemRecord : lost_as
    PhysicalItem ||--o{ DamagedItemRecord : damaged_as
    BibliographicRecord ||--o{ Reservation : reserved_by
    LibraryMembership ||--o{ Reservation : requests
    Reservation ||--|| ReservationQueueEntry : queued_in
    ElectronicProvider ||--o{ SubscriptionReference : provides
    SubscriptionReference ||--|| LicenceMetadata : governed_by
    BibliographicRecord ||--o{ DigitalResource : available_digitally_as
    SubscriptionReference ||--o{ DigitalResource : entitles
    DigitalResource ||--o{ UsageMetricSummary : aggregates
    RepositorySubmission ||--|| RightsDeclaration : attested_by
    RepositorySubmission ||--o| EmbargoPolicy : restricted_by
    RepositorySubmission ||--o{ RepositoryReview : vetted_by
    RepositorySubmission ||--o| RepositoryItem : publishes_as
    RepositoryItem ||--o{ RepositoryVersion : versions
    AcquisitionRequest ||--o{ AcquisitionOrderReference : ordered_via
    VendorReference ||--o{ AcquisitionOrderReference : supplies
    LibraryBranch ||--o{ InventoryAudit : verified_by
```

---

## 26. API Specifications

Total Conceptual REST API Endpoints: **45** (`/api/v1/libraries/*`, `/api/v1/library/catalogue/*`, `/api/v1/circulation/*`, `/api/v1/digital-resources/*`, `/api/v1/repository/*`).

### 26.1 Cross-Cutting API Conventions

- **Versioning & Format:** `/api/v1/`, JSON payloads, RFC 9457 Problem Details errors, standard `data` + `meta` pagination (`default: 25`, `max: 100`), deterministic `sort`.
- **Idempotency & Concurrency:** `Idempotency-Key` mandatory on all circulation, accession, reservation, submission, and order `POST` endpoints; `ETag` + `If-Match` optimistic locking (`412`) on bibliographic edits.
- **File Security:** Zero public direct bucket URLs for embargoed or draft repository files; short-lived signed download tokens verified against SHA-256 fixity.

### 26.2 Endpoint Catalogue

| # | Method | Endpoint Path | Purpose | Required Permission | Request Structure | Response Structure | Validation | Error Conditions | Audit Behavior |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `GET` | `/api/v1/libraries` | List university libraries, branches, and operational status. | `library:read` (All) | Query: `type`, `status`, `page`, `page_size`. | `200` paginated libraries. | Bounded pagination (`max: 100`). | `400`, `401` | `Standard access log` |
| 2 | `POST` | `/api/v1/libraries` | Register a new library master record. | `library:write` (`RL-L03`) | Header: `Idempotency-Key`. Body: `library_code`, `name`, `library_type`, `org_unit_ref`. | `201` `library_id`. | Unique `library_code` (`409`). | `403`, `409`, `422` | ``LIBRARY_CREATED`` |
| 3 | `POST` | `/api/v1/libraries/{library_id}/branches` | Create a library branch mapped to a `MOD-10` campus location. | `library:write` (`RL-L03`) | Body: `branch_code`, `name`, `mod10_location_ref`, `operating_hours_json`. | `201` `branch_id`. | Unique `(library_id, branch_code)`. | `403`, `409`, `422` | ``BRANCH_CREATED`` |
| 4 | `POST` | `/api/v1/libraries/branches/{branch_id}/collections` | Create a collection and shelf locations under a branch. | `collection:write` (`RL-L03`, `RL-L04`) | Body: `collection_code`, `name`, `is_circulating`, `shelves[]`. | `201` `collection_id`. | Unique `(branch_id, collection_code)`. | `403`, `409`, `422` | ``COLLECTION_CREATED`` |
| 5 | `PUT` | `/api/v1/libraries/policies/borrowing` | Configure effective-dated borrowing policy rules. | `policy:write` (`RL-L03`) | Body: `membership_category_id`, `resource_type_id`, `max_loans`, `loan_days`, `max_renewals`. | `200` `policy_id`. | Non-negative integers; `effective_from` required. | `403`, `422` | ``BORROWING_POLICY_UPDATED`` |
| 6 | `GET` | `/api/v1/library/catalogue/search` | Unified full-text & faceted search across physical, digital, and repository metadata. | `catalogue:read` (All) | Query: `q`, `author`, `isbn`, `subject`, `dept`, `year`, `lang`, `type`, `available_only`, `page`, `sort`. | `200` ranked results + branch copy counts. | Filters unentitled/embargoed links. | `400` | `Standard query log` |
| 7 | `POST` | `/api/v1/library/catalogue/records` | Create a normalized bibliographic record with identifiers, creators, and subjects. | `catalogue:write` (`RL-L06`, `RL-L04`) | Header: `Idempotency-Key`. Body: `resource_type_id`, `title`, `identifiers[]`, `creators[]`, `subjects[]`. | `201` `bib_id`, `ETag`. | ISBN/ISSN/DOI syntax & duplicate check (`409`/`422`). | `403`, `409`, `422` | ``BIB_RECORD_CREATED`` |
| 8 | `GET` | `/api/v1/library/catalogue/records/{bib_id}` | Retrieve full bibliographic metadata, classifications, and availability summary. | `catalogue:read` | Path: `bib_id`. | `200` record + `ETag` + copy availability + related suggestions. | Suppressed records hidden from patrons. | `404` | `Standard access log` |
| 9 | `PATCH` | `/api/v1/library/catalogue/records/{bib_id}` | Update bibliographic metadata with optimistic concurrency protection. | `catalogue:write` (`RL-L06`, `RL-L04`) | Header: `If-Match`. Body: updated metadata fields. | `200` updated record + new `ETag`. | Optimistic lock (`412`). | `403`, `412`, `422` | ``BIB_RECORD_UPDATED`` |
| 10 | `POST` | `/api/v1/library/catalogue/records/{bib_id}/classifications` | Assign or update DDC/UDC/LCC classification record. | `catalogue:write` (`RL-L06`) | Body: `scheme_code`, `class_number`, `cutter_code`. | `201` `classification_id`. | Valid scheme code. | `403`, `409`, `422` | ``ITEM_CLASSIFIED`` |
| 11 | `POST` | `/api/v1/library/catalogue/metadata/import` | Import MARC 21 / Dublin Core metadata batch with validation diagnostics. | `catalogue:import` (`RL-L06`, `RL-L07`) | Body: `format` (`MARC21_JSON`/`DCMI`), `records[]`. | `200` accepted/rejected counts + diagnostics. | Validates every row; zero silent drops. | `403`, `422` | ``METADATA_IMPORTED`` |
| 12 | `POST` | `/api/v1/library/catalogue/records/{bib_id}/items` | Register a physical copy (`PhysicalItem`) and permanent `AccessionRecord`. | `item:write` (`RL-L06`, `RL-L04`) | Header: `Idempotency-Key`. Body: `accession_no`, `branch_id`, `collection_id`, `shelf_location_id`, `barcode_ref`. | `201` `item_id`, `accession_id`. | Unique `accession_no` & `barcode_ref` (`409`). | `403`, `409`, `422` | ``ITEM_ACCESSIONED`` |
| 13 | `GET` | `/api/v1/library/catalogue/items/{item_id}` | Retrieve physical item details, shelf location, and status history. | `item:read` (`RL-L03`–`RL-L06`, `RL-L10`) | Path: `item_id`. | `200` item + `AccessionRecord` + status history. | Valid UUID. | `403`, `404` | `Standard access log` |
| 14 | `POST` | `/api/v1/library/catalogue/items/{item_id}/transfer` | Initiate or receive an inter-library physical item transfer. | `item:transfer` (`RL-L03`, `RL-L04`) | Body: `action` (`DISPATCH`/`RECEIVE`), `target_branch_id`, `target_shelf_id`. | `200` status `IN_TRANSIT` / `AVAILABLE`. | Item must be `AVAILABLE` to dispatch (`409`). | `403`, `409`, `422` | ``ITEM_TRANSFERRED`` |
| 15 | `POST` | `/api/v1/library/catalogue/items/{item_id}/condition` | Record `DamagedItemRecord`, `LostItemRecord`, or authorized `WITHDRAWN` status. | `item:condition` (`RL-L03`, `RL-L04`, `RL-L05`) | Body: `condition_action` (`DAMAGED`/`LOST`/`WITHDRAWN`), `reason`, `severity`. | `200` record ID + optional `mod05_fee_demand_id`. | Blocks weeding of `ISSUED` copy (`409`). | `403`, `409`, `422` | ``ITEM_CONDITION_UPDATED`` |
| 16 | `POST` | `/api/v1/libraries/memberships` | Activate a library membership referencing `MOD-01` identity & upstream affiliation. | `membership:write` (`RL-L03`, `RL-L04`, `RL-L05`) | Header: `Idempotency-Key`. Body: `identity_ref`, `membership_category_id`, `card_identifier_ref`. | `201` `membership_id`, `member_code`. | Active `MOD-03`/`07` affiliation; unique active membership (`409`). | `403`, `409`, `422` | ``MEMBERSHIP_ACTIVATED`` |
| 17 | `GET` | `/api/v1/libraries/memberships/{membership_id}` | Get membership status, entitlements, active loans, and No-Dues clearance ref. | `membership:read` (`RL-L01`/`02` own, `RL-L03`–`05`, `RL-L10`) | Path: `membership_id`. | `200` membership detail. | Strict owner ABAC (`403`). | `403`, `404` | `Cross-user reads logged` |
| 18 | `POST` | `/api/v1/libraries/memberships/{membership_id}/renew` | Renew membership validity after affiliation and `MOD-05` clearance checks. | `membership:write` (`RL-L04`, `RL-L05`) | Body: `new_valid_until`. | `200` updated membership. | Active upstream affiliation; zero blocking holds. | `403`, `409`, `422` | ``MEMBERSHIP_RENEWED`` |
| 19 | `POST` | `/api/v1/libraries/memberships/{membership_id}/status` | Suspend, reinstate, or expire a membership. | `membership:status` (`RL-L03`, `RL-L04`) | Body: `target_status`, `reason_code`. | `200` updated status. | Mandatory reason code. | `403`, `409`, `422` | ``MEMBERSHIP_STATUS_CHANGED`` |
| 20 | `POST` | `/api/v1/circulation/loans/issue` | Issue an `AVAILABLE` physical copy to an eligible member. | `circulation:issue` (`RL-L05`) | Header: `Idempotency-Key`. Body: `item_id` (or `barcode_ref`), `membership_id`, `exception_ref`. | `201` `loan_id`, `due_at`. | Row lock (`FOR UPDATE`); active member; within quota; circulating copy. | `403`, `409`, `422` | ``ITEM_ISSUED`` |
| 21 | `POST` | `/api/v1/circulation/loans/{loan_id}/return` | Return an issued copy, evaluate overdue, and trigger reservation queue transition. | `circulation:return` (`RL-L05`) | Header: `Idempotency-Key`. Body: `condition_status`, `remarks`. | `200` `loan_id` (`RETURNED`), `overdue_id` (if late), `next_reservation_id`. | Loan must be `ACTIVE`/`OVERDUE` (`409`). | `403`, `409` | ``ITEM_RETURNED`` |
| 22 | `POST` | `/api/v1/circulation/loans/{loan_id}/renew` | Renew an active loan within policy limits. | `circulation:renew` (`RL-L01`, `RL-L02`, `RL-L05`) | Header: `Idempotency-Key`. | `200` updated `due_at`, `renewal_count`. | Zero active reservations; within `max_renewals`. | `403`, `409`, `422` | ``LOAN_RENEWED`` |
| 23 | `POST` | `/api/v1/circulation/loans/{loan_id}/recall` | Recall an issued copy for urgent academic/reserve demand. | `circulation:recall` (`RL-L04`) | Body: `recall_reason`, `new_due_at`. | `200` updated `due_at`. | Respects minimum configurable notice window. | `403`, `409`, `422` | ``LOAN_RECALLED`` |
| 24 | `GET` | `/api/v1/circulation/loans` | List loans scoped strictly to borrower ownership or authorized branch desk. | `circulation:read` (`RL-L01`/`02` own, `RL-L03`–`05`, `RL-L10`) | Query: `status`, `branch_id`, `overdue_only`, `page`. | `200` paginated loans. | Strict patron privacy ABAC (`RL-L11` denied `403`). | `401`, `403` | `Admin queries logged` |
| 25 | `POST` | `/api/v1/circulation/fines/{overdue_id}/sync` | Ingest signed `MOD-05` payment/waiver confirmation webhook clearing library holds. | `finance:sync` (`MOD-05` Service Principal) | Header: `X-Mod05-Signature`. Body: `mod05_fee_demand_id`, `settlement_status`, `receipt_ref`. | `200` updated settlement status. | Valid mTLS + HMAC signature; human roles denied (`403`). | `401`, `403`, `404` | ``LIBRARY_FINE_SYNCED`` |
| 26 | `POST` | `/api/v1/circulation/reservations` | Place a FIFO reservation on an unavailable circulating bibliographic record. | `reservation:create` (`RL-L01`, `RL-L02`) | Header: `Idempotency-Key`. Body: `bib_id`, `pickup_branch_id`. | `201` `reservation_id`, `queue_position`. | Active membership; no duplicate (`409`); circulating copies exist. | `403`, `409`, `422` | ``RESERVATION_CREATED`` |
| 27 | `GET` | `/api/v1/circulation/reservations` | List member's own reservations or branch pickup queue. | `reservation:read` (`RL-L01`/`02` own, `RL-L04`, `RL-L05`) | Query: `status`, `branch_id`, `page`. | `200` paginated reservations. | Owner/branch scope. | `403` | `Standard access log` |
| 28 | `POST` | `/api/v1/circulation/reservations/{reservation_id}/cancel` | Cancel a queued or ready reservation and release item hold. | `reservation:cancel` (`RL-L01`, `RL-L02`, `RL-L05`) | Body: `reason`. | `200` status `CANCELLED`. | Owner or circulation officer. | `403`, `409` | ``RESERVATION_CANCELLED`` |
| 29 | `GET` | `/api/v1/digital-resources` | List catalogued e-books, e-journals, and databases with access-mode badges. | `digital:read` (All) | Query: `provider_id`, `access_mode`, `status`, `page`. | `200` paginated digital resources. | Hides internal contract metadata from patrons. | `400` | `Standard access log` |
| 30 | `POST` | `/api/v1/digital-resources` | Register a `DigitalResource` metadata record linked to a provider and subscription. | `digital:write` (`RL-L07`) | Header: `Idempotency-Key`. Body: `bib_id`, `provider_id`, `subscription_id`, `access_mode`, `access_url_ref`. | `201` `digital_resource_id`. | Licensed resources require active `subscription_id` & `LicenceMetadata`. | `403`, `409`, `422` | ``DIGITAL_RESOURCE_CREATED`` |
| 31 | `POST` | `/api/v1/digital-resources/{digital_resource_id}/access` | Verify patron entitlement and subscription validity, issuing an authorized access redirect. | `digital:access` (`RL-L01`, `RL-L02`) | Path: `digital_resource_id`. | `200` authorized redirect URL + licence notice. | Verifies `ACTIVE` subscription & category entitlement (`403` if unentitled/expired). | `401`, `403`, `410` | ``DIGITAL_ACCESS_GRANTED` / `DENIED`` |
| 32 | `POST` | `/api/v1/digital-resources/providers` | Register or update an `ElectronicProvider` record. | `digital:write` (`RL-L07`, `RL-L03`) | Body: `provider_code`, `name`, `auth_method_ref`. | `201` `provider_id`. | Unique `provider_code`. | `403`, `409`, `422` | ``PROVIDER_CREATED`` |
| 33 | `POST` | `/api/v1/digital-resources/subscriptions` | Create or renew a `SubscriptionReference` with mandatory `LicenceMetadata`. | `digital:write` (`RL-L07`, `RL-L03`) | Header: `Idempotency-Key`. Body: `provider_id`, `valid_from`, `valid_to`, `licence_metadata`. | `201` `subscription_id`, `licence_id`. | `valid_to > valid_from`; `RL-L06` denied (`403`). | `403`, `409`, `422` | ``SUBSCRIPTION_UPDATED`` |
| 34 | `POST` | `/api/v1/repository/submissions` | Create or update a scholarly `RepositorySubmission` draft. | `repository:submit` (`RL-L01`, `RL-L02`) | Header: `Idempotency-Key`. Body: `metadata_json`, `org_unit_ref`, `mod15_output_ref`. | `201` `submission_id`, `submission_no`. | Valid metadata schema. | `403`, `422` | ``REPOSITORY_DRAFT_SAVED`` |
| 35 | `POST` | `/api/v1/repository/submissions/{submission_id}/rights` | Record mandatory `RightsDeclaration` and optional `EmbargoPolicy`. | `repository:submit` (`RL-L01`, `RL-L02`) | Body: `licence_type`, `author_confirmed: true`, `third_party_cleared`, `embargo_until`. | `201` `rights_id`. | Owner-only; `author_confirmed` must be `true`. | `403`, `409`, `422` | ``RIGHTS_DECLARED`` |
| 36 | `POST` | `/api/v1/repository/submissions/{submission_id}/files` | Register uploaded repository file with SHA-256 fixity checksum and submit for review. | `repository:submit` (`RL-L01`, `RL-L02`) | Header: `Idempotency-Key`. Body: `storage_object_key`, `sha256_checksum`, `mime_type`, `byte_size`. | `201` version staged; status `SUBMITTED`. | Requires complete metadata & signed `RightsDeclaration` (`422`). | `403`, `413`, `415`, `422` | ``REPOSITORY_SUBMITTED`` |
| 37 | `POST` | `/api/v1/repository/submissions/{submission_id}/review` | Record independent `RepositoryReview` decision (`APPROVE`/`REVISION`/`REJECT`). | `repository:review` (`RL-L08`) | Body: `outcome`, `remarks`. | `201` `repo_review_id`. | `SoD-LIB-01`: depositor & `RL-L06` blocked (`403`). | `403`, `409`, `422` | ``REPOSITORY_REVIEWED`` |
| 38 | `POST` | `/api/v1/repository/submissions/{submission_id}/publish` | Publish approved deposit as persistent `RepositoryItem` (`v1`). | `repository:publish` (`RL-L08`) | Header: `Idempotency-Key`. | `201` `repo_item_id`, `persistent_uri`. | Requires approved review & valid rights; blocks `RL-L06`/`RL-L11` (`403`). | `403`, `409` | ``REPOSITORY_PUBLISHED`` |
| 39 | `POST` | `/api/v1/repository/items/{repo_item_id}/versions` | Publish corrected `RepositoryVersion` (`v2+`) or execute governance withdrawal (`/withdraw`). | `repository:publish` (`RL-L08`, `RL-L03`) | Body: `storage_object_key`, `sha256_checksum`, `change_note` (or `tombstone_reason`). | `201` new `repo_version_id` (or `200` `WITHDRAWN`). | Preserves prior version & persistent URI. | `403`, `409`, `422` | ``REPOSITORY_VERSION_PUBLISHED` / `WITHDRAWN`` |
| 40 | `GET` | `/api/v1/repository/items/{repo_item_id}/download` | Issue authorized download token for an unembargoed, non-withdrawn repository file. | `repository:download` (Public/Member per licence) | Path: `repo_item_id`; optional `version`. | `200` short-lived signed download URL + SHA-256. | Blocks embargoed (`403`) or withdrawn (`410 Gone`) files; verifies fixity. | `403`, `404`, `410` | ``REPOSITORY_FILE_ACCESSED`` |
| 41 | `POST` | `/api/v1/libraries/acquisitions/requests` | Submit an `AcquisitionRequest` with automated duplicate-holdings check. | `acquisition:request` (`RL-L01`, `RL-L02`, `RL-L04`, `RL-L09`) | Header: `Idempotency-Key`. Body: `title`, `isbn_issn`, `quantity`, `org_unit_ref`, `acquisition_type`. | `201` `acq_request_id`, `duplicate_check_json`. | `quantity >= 1`. | `403`, `422` | ``ACQUISITION_REQUESTED`` |
| 42 | `POST` | `/api/v1/libraries/acquisitions/orders` | Create `AcquisitionOrderReference` synced with `MOD-05`/`MOD-17`, or log item receipt (`/orders/{id}/receive`). | `acquisition:manage` (`RL-L09`, `RL-L03`) | Header: `Idempotency-Key`. Body: `acq_request_id`, `vendor_id`, `quantity_ordered`. | `201` `order_ref_id`. | `quantity_received <= quantity_ordered`; `RL-L06` denied (`403`). | `403`, `409`, `422`, `502` | ``ACQUISITION_ORDERED` / `RECEIVED`` |
| 43 | `POST` | `/api/v1/libraries/inventory-audits` | Initiate or reconcile (`/inventory-audits/{id}/reconcile`) a physical `InventoryAudit`. | `inventory:audit` (`RL-L03`, `RL-L04`) | Body: `branch_id`, `collection_id`, `scanned_barcodes[]`. | `201` `inventory_audit_id`, discrepancy summary. | Scoped to authorized branch. | `403`, `409`, `422` | ``INVENTORY_AUDITED`` |
| 44 | `GET` | `/api/v1/libraries/reports/{report_code}` | Generate authorized collection, circulation, subscription, repository, or discrepancy reports. | `report:read` (`RL-L03`, `RL-L04`, `RL-L07`, `RL-L08`, `RL-L09`, `RL-L10`) | Query: `branch_id`, `from_date`, `to_date`, `format` (`json`/`csv`). | `200` scoped report. | Blocks raw patron borrowing-history bulk dumps (`403`). | `403`, `404`, `422` | ``REPORT_EXPORTED`` |
| 45 | `GET` | `/api/v1/libraries/audit-events` | Query immutable hash-chained `LibraryAuditEvent` trail. | `audit:read` (`RL-L03` scoped, `RL-L10` global) | Query: `entity_type`, `entity_id`, `from_date`, `page`. | `200` paginated audit events + chain verification status. | Strictly read-only. | `403` | ``AUDIT_QUERIED`` |

---

## 27. Module Integration

`MOD-11` maintains a strictly **acyclic (DAG) integration architecture** with zero circular write loops.

| # | Module | Data Owner | Consumed Data | Exposed Data | Trigger | API / Event Contract | Authorization | Synchronization | Failure Handling & Audit |
|---|---|---|---|---|---|---|---|---|---|
| 1 | **`MOD-01`** (Core Platform & Identity) | `MOD-01` | Verified JWTs, `identity_id`, MFA assertions, encrypted storage keys. | None. | Every API call & repository deposit. | OAuth2/OIDC + Storage API. | Bearer JWT + mTLS. | Synchronous real-time. | Fail-closed (`401`/`503`); `correlation_id` logged. |
| 2 | **`MOD-02`** (Admission Management) | `MOD-02` | Read-only newly admitted student identity references. | None. | Initial library membership activation. | `GET /api/v1/admissions/students/{ref}`. | Service JWT (`admission:read`). | Synchronous pull. | Manual verification fallback on timeout; audited. |
| 3 | **`MOD-03`** (Academic Management) | `MOD-03` | Read-only active enrolment, programme, course codes, graduation/withdrawal events. | Library No-Dues clearance status (`FR-LIB-037`). | Membership activation/renewal, course reading tags, clearance. | `GET /api/v1/academic/enrolments/{ref}`, `enrolment.status_changed`. | Service JWT (`academic:read`). | Pull + async event consumer. | Graceful retry; never auto-suspends on transient outage. |
| 4 | **`MOD-05`** (Fee & Financial Management) | **`MOD-05` owns fine collection & acquisition accounting.** | Signed fine settlement & commitment status webhooks. | Signed overdue/lost/damage fine demands (`FR-LIB-045`) & acquisition commitment refs (`FR-LIB-085`). | Overdue/lost/damage settlement, acquisition order, membership clearance. | Outbound: `POST /api/v1/finance/demands`. Inbound: `POST /api/v1/circulation/fines/{id}/sync`. | mTLS + Signed Service JWT + `Idempotency-Key`. | Async outbox retry + signed webhook. | Outbox retry queue (`TS-LIB-019`); holds remain until verified; audited. |
| 5 | **`MOD-07`** (Faculty & Professor Portal) | `MOD-07` | Read-only faculty identity & status references. | Faculty loan summaries, course-tag links, repository deposit tasks. | Faculty membership, course reading lists, repository deposits. | `GET /api/v1/faculty/directory/{ref}`. | User/Service JWT (`faculty:dir_read`). | Pull from `MOD-07` portal. | Graceful fallback; zero student loan leakage. |
| 6 | **`MOD-08`** (Department Management) | `MOD-08` | Canonical `org_unit_id` & faculty/department hierarchy (`FR-DEPT-055`). | Departmental repository & acquisition summaries. | Branch ownership, membership home unit, repository/acquisition tagging. | `GET /api/v1/org/units`. | Service JWT (`org:read`). | Cached pull + event refresh. | Local cache fallback; org scope enforced. |
| 7 | **`MOD-09`** (Scholarship & Student Welfare) | `MOD-09` | Optional non-sensitive fee-waiver/accessibility support flag (where authorized). | None. | Optional fine-waiver reference or accessible format priority. | `GET /api/v1/scholarships/status-flags/{ref}` (boolean only). | Service JWT (`welfare:flag_read`). | Synchronous pull (opt-in). | **Zero `Tier 4` welfare narratives ever shared with `MOD-11`**. |
| 8 | **`MOD-10`** (Hostel & Campus Management) | `MOD-10` | Canonical `campus_id`, `building_id`, `location_id` references. | None. | Library branch registration & location display. | `GET /api/v1/campuses/*` (read-only). | Service JWT (`campus:read`). | Cached pull. | Cache fallback; read-only. |
| 9 | **`MOD-13`** (Notifications) | `MOD-13` | Delivery status. | Sanitized due-date reminders, reservation pickups, overdue/renewal/repository alerts. | Circulation, reservation, subscription, repository transitions. | Async event bus `notifications.dispatch`. | Service JWT (`notify:emit`). | Async outbox. | Retry queue; zero sensitive PII in notifications. |
| 10 | **`MOD-15`** (Research & Innovation) | **`MOD-15` owns research project & innovation lifecycles.** | Read-only `mod15_output_ref` & researcher affiliation metadata. | Published `RepositoryItem` persistent URI & scholarly metadata feed. | Repository submission & publication (`WF-LIB-22`). | `publication.metadata_linked` event + read API. | Service JWT (`research:link`). | Async event + pull. | Decoupled outbox; zero circular write lock. |
| 11 | **`MOD-17`** (Central Administration & Governance) | `MOD-17` | Procurement governance refs, vendor empanelment refs, takedown/weeding authority. | Governance escalation notices. | Acquisition orders, weeding approvals, repository takedowns. | `GET /api/v1/governance/authorities/{ref}`. | Service JWT (`governance:read`). | Pull + async escalation. | Fail-closed on unverified takedown/weeding authority (`403`). |
| 12 | **`MOD-18`** (University Analytics) | `MOD-18` | None. | Anonymized collection, circulation, digital-usage, and repository KPIs. | Scheduled nightly/term analytics push. | Async batch ingest. | Service JWT (`analytics:publish`). | Scheduled async push. | Retry next cycle; zero patron PII transmitted. |
| 13 | **`MOD-19`** (Cybersecurity & Digital Trust) | `MOD-19` | KMS keys, SIEM sink, malware scanning. | Hash-chained `LibraryAuditEvent` stream, `FIXITY_ALERT`, `403` security alerts. | Continuous across all sensitive ops. | KMS API + SIEM stream. | mTLS + KMS policy. | Sync KMS; async SIEM with durable buffer. | Local durable buffer on SIEM outage; fail-closed on KMS outage. |

---

## 28. Security and Privacy

### 28.1 Defensive Threat Model (`TM-LIB-01`–`TM-LIB-12`)

| Threat ID | Threat Scenario | Risk | Preventive Controls | Detection & Response (`MOD-19`) |
|---|---|---|---|---|
| `TM-LIB-01` | **Unauthorized Circulation Actions** (unprivileged issue/return or self-checkout bypass). | High | Strict `RL-L05` desk scope, `SoD-LIB-04`, row locks, `Idempotency-Key`. | `403` spike alerts on `/circulation/*` in `MOD-19`. |
| `TM-LIB-02` | **Membership Impersonation** (borrowing under another patron's card/ID). | High | Canonical `MOD-01` JWT auth, revocable `card_identifier_ref`, desk verification, instant `MOD-13` issue confirmation alerts. | Patron dispute alert & anomalous velocity detection. |
| `TM-LIB-03` | **Duplicate Item Identity** (accession or barcode collision corrupting inventory). | Medium | Globally unique `UNIQUE(accession_no)`, `UNIQUE(barcode_ref)`, `UNIQUE(rfid_tag_ref)`. | `409 Conflict` telemetry & inventory audit reconciliation. |
| `TM-LIB-04` | **Unauthorized Catalogue Modification** (tampering with bibliographic records). | Medium | `RL-L06`/`RL-L04` RBAC, `ETag` optimistic locking, diff audit logging. | `BIB_RECORD_UPDATED` anomaly & `403` alerts. |
| `TM-LIB-05` | **Restricted / Embargoed Publication Exposure** (downloading embargoed thesis). | Critical | Server-side `EmbargoPolicy` check (`403`), private encrypted storage, short-lived signed tokens. | `403` & `REPOSITORY_FILE_ACCESSED` monitoring in `MOD-19`. |
| `TM-LIB-06` | **Licensed Resource Access Leakage** (non-entitled external user accessing paid DB). | Critical | Mandatory runtime entitlement check (`FR-LIB-065`, `066`) against `SubscriptionReference` + `LicenceMetadata`. | `DIGITAL_ACCESS_DENIED` alerts; immediate session revocation. |
| `TM-LIB-07` | **Subscription Metadata Tampering** (extending expired subscription dates). | High | Restricted strictly to `RL-L07`/`RL-L03` (`403` for `RL-L06`/`RL-L11`); immutable diff audit. | `SUBSCRIPTION_UPDATED` diff review by `RL-L10`. |
| `TM-LIB-08` | **Repository Rights Violation** (publishing copyrighted work without permission). | Critical | Mandatory `RightsDeclaration` (`author_confirmed = true`), independent `RL-L08` vetting (`SoD-LIB-01`/`02`), tombstone takedown (`FR-LIB-079`). | Pre-publication gate + governance takedown audit trail. |
| `TM-LIB-09` | **Unauthorized File Downloads / Storage Tampering** (direct bucket access or bit-rot). | High | Opaque UUID storage keys, malware scan, short-lived signed URLs, periodic SHA-256 fixity checks (`FR-LIB-080`). | `FIXITY_ALERT` locks download and escalates to `MOD-19`. |
| `TM-LIB-10` | **Privilege Escalation** (`RL-L06` gaining publication/financial rights or `RL-L11` reading loans). | Critical | External IAM role governance (`MOD-01`/`MOD-17`); hard runtime `SoD-LIB-01`–`04` enforcement. | Continuous IAM privilege-change auditing in `MOD-19`. |
| `TM-LIB-11` | **Audit Record Manipulation** (deleting circulation, weeding, or licence history). | Critical | `REVOKE UPDATE, DELETE` on `library_audit_events`; SHA-256 hash chaining; real-time `MOD-19` SIEM sink. | Automated hash-chain continuity verifier alert. |
| `TM-LIB-12` | **Unauthorized Data Export** (bulk scraping of patron reading histories or licensed records). | High | Export RBAC, rate limits, watermarked correlation metadata, total block on patron loan bulk dumps. | High-row-count `REPORT_EXPORTED` SIEM alert. |

### 28.2 Privacy & Data Minimization (`SRC-LIB-005`)

- Patron borrowing histories (`Loan`, `Reservation`) are `Tier 3 Confidential` and never exposed to other patrons, non-circulation staff, or `MOD-18` analytics.
- Encryption: TLS 1.3 in transit; full-volume encryption at rest; `MOD-19` KMS encryption for stored draft/embargoed repository files. Formal legal review under India's **DPDP Act 2023** is required before production (`ORQ-LIB-009`).

---

## 29. Copyright and Licensing

1. **Zero Publisher Bypass:** `MOD-11` strictly prohibits any mechanism that bypasses publisher authentication, proxies copyrighted journals to unauthorized users, or caches licensed full-text PDFs without explicit `LicenceMetadata.local_storage_permitted = true`.
2. **Entitlement Truthfulness:** Public URLs are never treated as proof of entitlement; every licensed access call verifies active `SubscriptionReference` + `MembershipCategory`.
3. **Repository Rights & Takedown:** Every deposited work requires an explicit `RightsDeclaration`. Verified copyright takedown notices trigger immediate `WITHDRAWN` tombstone enforcement (`410 Gone`) while preserving institutional audit records (`FR-LIB-079`).

---

## 30. Audit and Data Governance

1. **Tamper-Evident Audit Chain:** All catalogue mutations, accessions, circulation events, licence edits, repository approvals/publications/withdrawals, and exports record hash-chained `LibraryAuditEvent` entries.
2. **Digital Preservation Governance:** `RepositoryVersion` files undergo scheduled SHA-256 fixity verification (`FR-LIB-080`) and daily encrypted backup + WAL PITR (`MOD-01`/`07_OPERATIONS`).
3. **Retention & Access Reviews:** Quarterly access reviews audit branch-scoped staff assignments (`RL-L04`–`RL-L09`); closed patron loan history follows institutional retention/anonymization policy (`ORQ-LIB-009`).

---

## 31. Non-Functional Requirements

All targets below are explicitly labeled **Proposed Target (`E4`)** versus **Verified Platform Capability**.

| ID | Category | Measurable Requirement | Status / Classification |
|---|---|---|---|
| `NFR-LIB-001` | **Catalogue Search Performance** | `p95` latency <= `250 ms` for faceted full-text search across >= `500,000` bibliographic records and >= `1,000,000` physical items. | Proposed Target (`E4`) |
| `NFR-LIB-002` | **Circulation Reliability** | `p95` <= `350 ms` for desk issue/return transactions with `100%` `Idempotency-Key` deduplication and zero double-issued copies. | Proposed Target (`E4`) |
| `NFR-LIB-003` | **Availability** | >= `99.5%` availability during academic semesters and examination periods. | Proposed Target (`E4`) |
| `NFR-LIB-004` | **Scalability** | Support >= `35,000` university patrons, >= `15` library branches, and >= `1,000` concurrent OPAC/digital discovery sessions. | Proposed Target (`E4`) |
| `NFR-LIB-005` | **Security** | TLS 1.3, mTLS for `MOD-05` webhooks, short-lived signed repository download tokens, `SoD-LIB-01`–`04`, zero publisher-auth bypass. | Proposed Target (`E4`, aligned with `SECURITY_ARCHITECTURE.md`) |
| `NFR-LIB-006` | **Privacy** | `100%` isolation of patron `Loan` histories (`Tier 3`), anonymized `UsageMetricSummary`, zero `Tier 3` patron PII in AI/RAG indexes. | Proposed Target (`E4`, aligned with `DATA_CLASSIFICATION.md`) |
| `NFR-LIB-007` | **Accessibility (Functional Text)** | Future OPAC/repository UI consumers must support WCAG 2.1 AA semantics, multilingual discovery (EN/GU/HI), and accessible format tags. | Proposed Target (`E4`) |
| `NFR-LIB-008` | **Interoperability** | REST/JSON + RFC 9457 compliance; MARC 21 / Dublin Core import-export mapping adapters; non-circular DAG module contracts. | Proposed Target (`E4`) |
| `NFR-LIB-009` | **Metadata Integrity** | `100%` validation of ISBN/ISSN/DOI syntax, permanent unique `accession_no`, and periodic SHA-256 repository fixity verification. | Proposed Target (`E4`) |
| `NFR-LIB-010` | **Maintainability** | Branches, collections, resource types, membership tiers, and borrowing policies configurable without code deployment; OpenAPI 3.1 CI gate. | Proposed Target (`E4`) |
| `NFR-LIB-011` | **Auditability** | `100%` hash-chained audit logging (`LibraryAuditEvent`) across all state transitions and exports. | Proposed Target (`E4`) |
| `NFR-LIB-012` | **Backup & Recovery** | Daily encrypted PostgreSQL backups + WAL PITR (`RPO <= 15 min`, `RTO <= 4 hours`) plus geo-replicated repository object storage. | Proposed Target (`E4`, aligned with `BACKUP_AND_RECOVERY.md`) |
| `NFR-LIB-013` | **Validator & Test Parity** | Specification passes `tools/project_validator.py --strict-clean` (`0` errors, `0` warnings) and repository unit test suite (`11/11` tests). | **Verified Platform Capability** (Executed on current repo) |

---

## 32. Reporting and Analytics

`MOD-18` remains the owner of university-wide analytics; `MOD-11` provides scoped operational reports and publishes anonymized KPIs to `MOD-18`.

| Report ID | Report Name | Authorized Audience | Data Source | Filters | Aggregation | Privacy & Export Controls |
|---|---|---|---|---|---|---|
| `RPT-LIB-01` | Collection Size Summary | `RL-L03`, `RL-L04`, `RL-L06`, `RL-L10` | `BibliographicRecord`, `PhysicalItem`, `DigitalResource` | Branch, collection, type, language | Title & copy counts | Public/Internal only; audited CSV/JSON |
| `RPT-LIB-02` | Catalogue Growth Report | `RL-L03`, `RL-L06`, `RL-L10` | `BibliographicRecord`, `AccessionRecord` | Period, branch, acquisition type | Monthly/annual additions | Aggregate; audited |
| `RPT-LIB-03` | Physical Item Availability | `RL-L03`, `RL-L04`, `RL-L05` | `PhysicalItem` | Branch, collection, status | Available, issued, held, damaged, lost counts | Branch-scoped |
| `RPT-LIB-04` | Circulation Activity Report | `RL-L03`, `RL-L04`, `RL-L05`, `RL-L10` | `Loan`, `LoanStatusHistory` | Branch, category, period, resource type | Issue/return/renewal counts | **Zero patron PII in aggregate exports** |
| `RPT-LIB-05` | Overdue Summary | `RL-L03`, `RL-L04`, `RL-L05`, `RL-L10` | `OverdueRecord`, `Loan` | Branch, aging bucket, `MOD-05` status | Overdue counts & aging; `MOD-05` fine ref totals | Scoped; `MOD-05` attributed |
| `RPT-LIB-06` | Reservation Statistics | `RL-L03`, `RL-L04`, `RL-L05` | `Reservation`, `ReservationQueueEntry` | Branch, title, status, period | Fulfilled, expired, avg queue wait | Aggregate; audited |
| `RPT-LIB-07` | Membership Activity Report | `RL-L03`, `RL-L04`, `RL-L10` | `LibraryMembership` | Category, `org_unit_ref`, status | Active, renewed, suspended, expired counts | Aggregate only |
| `RPT-LIB-08` | Digital Resource Catalogue Summary | `RL-L03`, `RL-L07`, `RL-L10` | `DigitalResource`, `UsageMetricSummary` | Provider, access mode, department | Resource counts & anonymized usage | No patron profiling |
| `RPT-LIB-09` | Subscription Status Report | `RL-L03`, `RL-L07`, `RL-L10` | `SubscriptionReference`, `LicenceMetadata` | Provider, status, expiry window | Active, expiring, expired subscriptions | Masks restricted contract pricing |
| `RPT-LIB-10` | Repository Submission Status | `RL-L03`, `RL-L08`, `RL-L10` | `RepositorySubmission`, `RepositoryItem` | `org_unit_ref`, type, embargo, status | Submitted, published, embargoed, withdrawn | Feeds `MOD-15` & `MOD-18` |
| `RPT-LIB-11` | Acquisition Status Report | `RL-L03`, `RL-L09`, `RL-L10` | `AcquisitionRequest`, `AcquisitionOrderReference` | Vendor, `org_unit_ref`, status, session | Requested, ordered, received, cancelled | Financial totals attributed to `MOD-05` |
| `RPT-LIB-12` | Inventory Discrepancies Report | `RL-L03`, `RL-L04`, `RL-L10` | `InventoryAudit` | Branch, collection, audit date | Missing, misplaced, reconciled counts | Branch-scoped; audited |
| `RPT-LIB-13` | Library Operational Performance | `RL-L03`, `RL-L10`, `MOD-18` | Cross-domain aggregates | Campus, branch, academic session | Combined KPIs pushed to `MOD-18` | Strictly anonymized |

---

## 33. Error Handling

All API errors return **RFC 9457 Problem Details** (`application/problem+json`) with `correlation_id` and zero stack traces, SQL queries, or internal file paths.

| HTTP Status | Error Code | Trigger Scenario | System Behavior |
|---|---|---|---|
| `400 Bad Request` | `invalid-request` | Malformed query, invalid UUID, missing `Idempotency-Key`. | Reject without mutation. |
| `401 Unauthorized` | `unauthenticated` | Missing/expired JWT or invalid `MOD-05` webhook signature. | Reject and log security event. |
| `403 Forbidden` | `forbidden-policy` | Unentitled digital resource (`TS-LIB-013`), embargoed download, unauthorized repository publish (`TS-LIB-017`), `SoD-LIB-01`–`04` block, or patron loan snooping. | Reject and emit `MOD-19` alert where high-severity. |
| `404 Not Found` | `resource-not-found` | Non-existent record or suppressed draft hidden from caller. | Return opaque `404`. |
| `409 Conflict` | `state-or-unique-conflict` | Duplicate ISBN/accession (`TS-LIB-002`, `005`), concurrent double-issue (`TS-LIB-008`), renewal blocked by reservation, weeding issued copy. | Roll back transaction cleanly. |
| `410 Gone` | `resource-withdrawn-or-expired` | Download attempt on withdrawn repository tombstone or expired subscription (`TS-LIB-014`). | Display tombstone/expiry notice without serving file. |
| `412 Precondition Failed` | `optimistic-lock-conflict` | Stale `If-Match` `ETag` on bibliographic edit. | Prompt client refresh before retry. |
| `422 Unprocessable Entity` | `domain-validation-failed` | Invalid metadata (`TS-LIB-003`), inactive membership (`TS-LIB-007`), missing repository metadata/rights (`TS-LIB-015`), issuing reference-only copy. | Return field-level validation list. |
| `502 / 503` | `upstream-unavailable` | `MOD-05`/`MOD-17` unreachable during acquisition/fine sync (`TS-LIB-019`). | Queue idempotent outbox retry cleanly. |

---

## 34. Testing Strategy

### 34.1 Verification Layers

1. **Functional & Metadata Testing:** Automated pytest suites validating all `100` FRs, ISBN/ISSN/DOI checksums, MARC 21 / Dublin Core mapping adapters, and work-vs-copy separation.
2. **Circulation, Queue & Concurrency Testing:** Parallel async tests proving `SELECT ... FOR UPDATE` prevents double-issued copies, FIFO queue promotions execute atomically, and overdue/lost records sync cleanly with `MOD-05`.
3. **Digital Licensing, Repository & Security Testing:** Negative tests verifying entitlement denials, expired subscription blocks, embargo `403` enforcement, `SoD-LIB-01`–`04` blocks, and SHA-256 fixity alerts.
4. **Integration & Regression Testing:** Mocked `MOD-01`/`03`/`05`/`15`/`17` contract tests and CI regression suites.

### 34.2 Synthetic Test Scenarios (`TS-LIB-001`–`TS-LIB-020`)

All test cases below use **100% synthetic data** (zero confidential real library records) and are currently **`Planned` (Not Executed — documentation phase only)**.

| Test ID | Scenario | Linked FRs | Synthetic Input & Action | Expected Verification Outcome | Status |
|---|---|---|---|---|---|
| `TS-LIB-001` | **Valid Bibliographic Record** | `FR-LIB-011`, `012` | `RL-L06` creates synthetic work `SYN-BIB-001` with valid ISBN-13, creator, subject, DDC class. | Returns `201`, indexed for search, `BIB_RECORD_CREATED` audited. | `Planned` |
| `TS-LIB-002` | **Duplicate ISBN** | `FR-LIB-012`, `016` | `RL-L06` submits second work with identical ISBN-13 `9780000000002`. | Flagged/rejected (`409 Conflict`) with existing `bib_id` merge prompt. | `Planned` |
| `TS-LIB-003` | **Invalid Metadata** | `FR-LIB-011`, `012` | `RL-L06` submits record with blank title and malformed ISBN check digit. | Rejected (`422 Unprocessable Entity`) with field-level diagnostics. | `Planned` |
| `TS-LIB-004` | **Multiple Physical Copies** | `FR-LIB-021` | `RL-L06` attaches 3 distinct `PhysicalItem` copies (`ACC-001`–`003`) to `SYN-BIB-001`. | All 3 copies created under single `bib_id`; search displays `3 available`. | `Planned` |
| `TS-LIB-005` | **Duplicate Accession Identifier** | `FR-LIB-021` | `RL-L06` attempts registering second copy with existing `accession_no = ACC-001`. | Rejected (`409 Conflict`); accession uniqueness preserved. | `Planned` |
| `TS-LIB-006` | **Valid Issue** | `FR-LIB-041` | `RL-L05` issues `AVAILABLE` copy `ACC-001` to active member `SYN-MEM-001`. | Returns `201`, `Loan` (`ACTIVE`), policy `due_at` set, item `ISSUED`. | `Planned` |
| `TS-LIB-007` | **Invalid Membership** | `FR-LIB-032`, `041` | `RL-L05` attempts issuing copy to `SUSPENDED` or `EXPIRED` member `SYN-MEM-009`. | Rejected (`403`/`422`); item remains `AVAILABLE`. | `Planned` |
| `TS-LIB-008` | **Concurrent Issue Attempts** | `FR-LIB-041` | 5 parallel `POST /circulation/loans/issue` target identical copy `ACC-002`. | Exactly `1` succeeds (`201`); `4` fail cleanly (`409 Conflict`). | `Planned` |
| `TS-LIB-009` | **Return After Due Date** | `FR-LIB-042`, `044`, `045` | `RL-L05` returns `ACC-001` 5 days past `due_at`. | Loan `RETURNED`, `OverdueRecord` (`days_overdue = 5`) created, signed fine demand sent to `MOD-05`. | `Planned` |
| `TS-LIB-010` | **Reservation Queue Transition** | `FR-LIB-053`, `054` | `SYN-MEM-002` & `SYN-MEM-003` queued on `SYN-BIB-001`; `ACC-001` returned. | Copy transitions atomically to `RESERVED_HOLD` for `SYN-MEM-002`; `MOD-13` alert queued. | `Planned` |
| `TS-LIB-011` | **Lost Item** | `FR-LIB-027`, `045` | `RL-L05` marks `ACC-003` `LOST` on active loan. | `LostItemRecord` created, item `LOST`, replacement demand sent to `MOD-05` (no direct cash collection). | `Planned` |
| `TS-LIB-012` | **Damaged Item** | `FR-LIB-025` | `RL-L05` logs `DamagedItemRecord` (`SEVERE`) on return of `ACC-002`. | Copy quarantined (`DAMAGED`), blocked from new issue, audited. | `Planned` |
| `TS-LIB-013` | **Digital Resource Without Entitlement** | `FR-LIB-065`, `066` | External member `SYN-EXT-01` requests campus-only licensed DB `SYN-DIG-01`. | Denied (`403 Forbidden`); `DIGITAL_ACCESS_DENIED` logged; URL not leaked. | `Planned` |
| `TS-LIB-014` | **Expired Subscription** | `FR-LIB-063`, `065` | Active student requests e-journal linked to `SubscriptionReference` past `valid_to`. | Subscription auto-marked `EXPIRED`; access denied (`410`/`403`). | `Planned` |
| `TS-LIB-015` | **Repository Submission With Missing Metadata** | `FR-LIB-072` | `SYN-STU-001` submits thesis omitting abstract and `RightsDeclaration`. | Rejected (`422`) listing exact missing required fields. | `Planned` |
| `TS-LIB-016` | **Repository Submission With Rights Declaration** | `FR-LIB-073`, `074` | `SYN-STU-001` completes metadata, signs `RightsDeclaration`, uploads PDF + SHA-256. | Submission `SUBMITTED`, checksum stored, routed to `RL-L08` queue. | `Planned` |
| `TS-LIB-017` | **Unauthorized Repository Publication** | `FR-LIB-076`, `077`, `SoD-LIB-01` | `RL-L06` Cataloguing Officer and `RL-L11` System Admin attempt `POST /publish`. | Both denied (`403 Forbidden`); `MOD-19` security alert emitted. | `Planned` |
| `TS-LIB-018` | **Repository Correction** | `FR-LIB-078` | `RL-L08` publishes corrected `RepositoryVersion` `v2` with `change_note`. | `v2` active under identical `persistent_uri`; `v1` preserved with original checksum. | `Planned` |
| `TS-LIB-019` | **Acquisition Integration Failure** | `FR-LIB-085` | `MOD-05` returns `503` during `POST /acquisitions/orders` commitment sync. | Order stays `ORDER_REQUESTED` in idempotent retry outbox; zero corrupted state. | `Planned` |
| `TS-LIB-020` | **Inventory Discrepancy** | `FR-LIB-029`, `089` | `InventoryAudit` scans 98 of 100 expected copies in `SYN-COL-01`. | Flags `missing_count = 2` in `RPT-LIB-12` without deleting accession records. | `Planned` |

---

## 35. Acceptance Criteria

| ID | Criterion | Verification Method |
|---|---|---|
| `AC-LIB-001` | Strict separation between `BibliographicRecord` (work) and `PhysicalItem`/`AccessionRecord` (copy) with gap-free unique accession numbers. | `TS-LIB-001`, `004`, `005`. |
| `AC-LIB-002` | Zero double-issued physical copies under concurrent desk transactions and deterministic FIFO reservation transitions. | `TS-LIB-006`, `008`, `010`. |
| `AC-LIB-003` | `MOD-05` financial ownership strictly enforced across overdue fines, lost-item replacements, and acquisition commitments. | `TS-LIB-009`, `011`, `019`. |
| `AC-LIB-004` | Publisher licensing and entitlement controls block unentitled and expired digital access without bypassing provider authentication. | `TS-LIB-013`, `014`. |
| `AC-LIB-005` | Repository enforces mandatory Dublin Core metadata, signed `RightsDeclaration`, embargo `403`, independent `RL-L08` approval, and versioned corrections. | `TS-LIB-015`–`018`. |
| `AC-LIB-006` | `SoD-LIB-01`–`04` enforced (`RL-L06` cannot publish/buy; `RL-L11` cannot issue/publish/read patron loans). | `TS-LIB-017` + RBAC negative suite. |
| `AC-LIB-007` | Patron borrowing histories protected as `Tier 3 Confidential` with zero exposure in recommendations, bulk exports, or `MOD-18` feeds. | Privacy & reporting audit (`FR-LIB-048`, `098`). |
| `AC-LIB-008` | Zero fabricated MSUB library branch counts, collection sizes, subscription agreements, or loan limits; all policies configurable. | Spec & Open Questions audit. |
| `AC-LIB-009` | Inventory audits detect missing/misplaced copies cleanly without destructive deletion of accession history. | `TS-LIB-020`. |
| `AC-LIB-010` | Tamper-evident `LibraryAuditEvent` hash chain captures all operational, licence, and repository actions. | Audit chain verifier. |
| `AC-LIB-011` | Acyclic integration contracts with `MOD-01`–`MOD-19` verified with zero circular dependencies. | Architecture review. |
| `AC-LIB-012` | Specification passes `project_validator.py --strict-clean` (`0` errors, `0` warnings) and repository unit tests (`11/11`). | Executed CLI validation. |

---

## 36. Dependencies

| Dependency | Type | Required Capability | Impact if Delayed |
|---|---|---|---|
| `MOD-01` (Core Platform) | Hard Upstream | OIDC/JWT auth, MFA step-up, encrypted repository file storage. | Blocks all API execution and repository uploads. |
| `MOD-02`, `MOD-03`, `MOD-07` | Hard Upstream | Read-only student/faculty affiliation, enrolment status, course codes. | Membership activation falls back to manual verification. |
| `MOD-05` (Fee & Financial) | Hard Downstream | `POST /api/v1/finance/demands`, signed fine settlement webhooks, commitment refs. | Overdue/lost holds cannot auto-clear upon payment. |
| `MOD-08` & `MOD-10` | Medium Upstream | Canonical `org_unit_id` and campus building/location IDs. | Branch/department scoping falls back to central codes. |
| `MOD-15` (Research) | Medium Peer | `mod15_output_ref` linking for theses and institutional publications. | Repository operates standalone and links retroactively. |
| `MOD-13`, `MOD-17`, `MOD-18`, `MOD-19` | Platform Services | Notifications, procurement/takedown authority, analytics sink, KMS/SIEM. | Alerts/analytics queue; KMS/authority checks fail-closed. |

---

## 37. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
|---|---|---|---|---|
| `RSK-LIB-01` | Publisher licence violation or unauthorized redistribution of copyrighted e-resources. | Low | Critical | Runtime entitlement gate (`FR-LIB-065`), automatic subscription expiry (`TS-LIB-014`), zero unauthorized local full-text storage. |
| `RSK-LIB-02` | Legacy data fragmentation across `INFLIBNET SOUL` instances in central vs. faculty libraries. | High | High | Normalized work/copy schema + MARC 21 / Dublin Core import-export adapters (`FR-LIB-017`) + `ORQ-LIB-002` migration plan. |
| `RSK-LIB-03` | Copyright infringement or embargo leak in the Institutional Repository. | Medium | Critical | Mandatory signed `RightsDeclaration`, independent `RL-L08` vetting (`SoD-LIB-01`/`02`), server-side embargo `403`, tombstone takedown. |
| `RSK-LIB-04` | Concurrent circulation desk checkout race conditions or offline barcode retries. | Medium | High | Row lock (`SELECT ... FOR UPDATE`), partial unique active loan constraint, mandatory `Idempotency-Key`. |
| `RSK-LIB-05` | Patron borrowing history privacy leakage. | Low | High | `Tier 3` ABAC isolation (`FR-LIB-048`), zero patron profiling in recommendations/analytics, audited exports. |
| `RSK-LIB-06` | Long-term bit-rot or silent corruption of archived repository theses. | Low | High | Mandatory SHA-256 fixity checksums (`FR-LIB-074`) + periodic automated fixity verification (`FR-LIB-080`) + geo-replicated backups. |

---

## 38. Implementation Roadmap

Documentation-only phased plan (zero software implemented in this milestone):

| Phase | Phase Name | Key Deliverables | Dependencies | Primary Risks | Phase Acceptance Criteria |
|---|---|---|---|---|---|
| **Phase 1** | **Library Master Data & Catalogue Foundation** | `Library`, `LibraryBranch`, `LibraryCollection`, `ResourceType`, `BibliographicRecord`, `ResourceIdentifier`, `Creator`, `Contributor`, `Subject`, `ClassificationRecord`, APIs `#1`–`#11`. | `MOD-01`, `MOD-08`, `MOD-10` | Metadata normalization & UTF-8 indexing | `TS-LIB-001`, `002`, `003` pass; MARC 21/DC mapping validated. |
| **Phase 2** | **Physical Item & Accession Management** | `PhysicalItem`, `AccessionRecord`, `ShelfLocation`, `ItemStatusHistory`, `DamagedItemRecord`, `LostItemRecord`, APIs `#12`–`#15`. | Phase 1 | Legacy accession deduplication | `TS-LIB-004`, `005`, `011`, `012` pass; unique accession enforced. |
| **Phase 3** | **Membership & Circulation** | `MembershipCategory`, `LibraryMembership`, `BorrowingPolicy`, `Loan`, `LoanStatusHistory`, `OverdueRecord`, APIs `#16`–`#25`, `MOD-05` fine webhook. | Phase 2, `MOD-02`/`03`/`05`/`07` | Peak desk concurrency & `MOD-05` sync lag | `TS-LIB-006`, `007`, `008`, `009` pass; zero double-issue. |
| **Phase 4** | **Reservation & Discovery** | `Reservation`, `ReservationQueueEntry`, faceted search engine, FIFO queue promotions & expiry job, APIs `#6`, `#26`–`#28`. | Phase 3, `MOD-13` | Search latency & queue race conditions | `TS-LIB-010` passes; `p95` search <= `250 ms` on synthetic load. |
| **Phase 5** | **Digital Resource Catalogue** | `ElectronicProvider`, `SubscriptionReference`, `LicenceMetadata`, `DigitalResource`, `UsageMetricSummary`, entitlement gateway, APIs `#29`–`#33`. | Phase 3, `MOD-01` | Publisher auth & licence misconfiguration | `TS-LIB-013`, `014` pass; zero unentitled link leakage. |
| **Phase 6** | **Institutional Repository** | `RepositorySubmission`, `RightsDeclaration`, `EmbargoPolicy`, `RepositoryReview`, `RepositoryItem`, `RepositoryVersion`, fixity verifier, APIs `#34`–`#40`. | Phase 1, `MOD-01` storage, `MOD-15` | Copyright/embargo leaks & file corruption | `TS-LIB-015`–`018` pass; SHA-256 fixity & `SoD-LIB-01` verified. |
| **Phase 7** | **Acquisition & Inventory** | `VendorReference`, `AcquisitionRequest`, `AcquisitionOrderReference`, `InventoryAudit`, APIs `#41`–`#43`, `MOD-05`/`17` order sync. | Phase 2, `MOD-05`, `MOD-17` | Procurement integration retries | `TS-LIB-019`, `020` pass; duplicate holdings check verified. |
| **Phase 8** | **Reporting, Integration & Security Hardening** | `RPT-LIB-01`–`RPT-LIB-13`, APIs `#44`–`#45`, `MOD-18` KPI sync, `LibraryAuditEvent` hash-chain verifier, OWASP pen-test, DPDP legal sign-off. | Phases 1–7, `MOD-18`, `MOD-19` | Unresolved institutional open questions | All `13` reports reconcile; security audit & PITR DR verified. |

---

## 39. Open Questions

| ID | Open Institutional / Governance Question | Affected Area | Owner Needed |
|---|---|---|---|
| `ORQ-LIB-001` | What is the exact official list of active MSUB central, faculty, department, and institute library branches and their governing administrative boundaries? | Library Master (`Section 9`) | MSUB University Librarian & Deans (`MOD-08`) |
| `ORQ-LIB-002` | Which exact versions of `INFLIBNET SOUL` are currently deployed across Smt. Hansa Mehta Library and faculty libraries, and will `MOD-11` integrate via MARC/OPAC adapters or migrate holdings? | Interoperability (`Section 11`) | MSUB University Librarian & Computer Centre |
| `ORQ-LIB-003` | What official borrowing limits, loan durations, renewal caps, and cross-library borrowing rights apply to UG, PG, PhD, Faculty, Staff, and External members? | Borrowing Policy (`Section 13, 14`) | MSUB Library Committee (`MOD-17`) |
| `ORQ-LIB-004` | Which exact bibliographic exchange standard profile (MARC 21 full vs. concise, RDA, DDC/UDC edition) is required for formal conformance testing? | Metadata Standards (`Section 11`) | MSUB University Librarian |
| `ORQ-LIB-005` | Are overdue library fines and lost-book replacement charges collected centrally through `MOD-05` or at individual faculty library counters (`ORQ-FIN-008`)? | `MOD-05` Integration (`Section 14, 27`) | MSUB Accounts (`MOD-05`) & Library Office |
| `ORQ-LIB-006` | Which remote-access authentication gateway (e.g., Shibboleth/SAML, OpenAthens, EZproxy, INFLIBNET INFED) is authorized for licensed e-resource access? | Digital Library (`Section 16, 17`) | MSUB Computer Centre & University Librarian |
| `ORQ-LIB-007` | Will the Institutional Repository synchronize theses with `INFLIBNET Shodhganga` (OAI-PMH harvesting), and what mandatory embargo durations apply? | Repository (`Section 18`) | MSUB Research Cell (`MOD-15`) & University Librarian |
| `ORQ-LIB-008` | What formal copyright takedown and academic-integrity retraction approval chain (`MOD-17`) governs repository withdrawals? | Copyright & Takedown (`Section 29`) | MSUB Legal Cell & Academic Council |
| `ORQ-LIB-009` | What DPDP Act 2023 retention and anonymization schedule applies to closed patron borrowing histories (`Loan`)? | Privacy & Retention (`Section 28, 30`) | MSUB Legal Cell & University Librarian |
| `ORQ-LIB-010` | Does MSUB permit external/alumni/visiting library memberships, and what fee/sponsor verification applies? | Membership (`FR-LIB-033`) | MSUB Library Committee (`MOD-17`) |
| `ORQ-LIB-011` | What periodic physical stock-verification (`InventoryAudit`) frequency and write-off threshold require Syndicate/Finance approval? | Inventory (`Section 19`) | MSUB Audit Cell & University Librarian |
| `ORQ-LIB-012` | What acquisition budget-head and vendor-empanelment approval workflow links `MOD-11` with `MOD-17` central procurement? | Acquisitions (`Section 19`) | MSUB Purchase/Procurement Section (`MOD-17`) |

---

## 40. Research and Evidence Register

Research sources below ground library metadata standards and institutional context only; **general standards documentation does not imply actual MSUB library capabilities or formal conformance without implementation testing.**

| Source ID | Title | Publishing Authority | URL | Access Date | Evidence Class | Relevant Finding | Limitations |
|---|---|---|---|---|---|---|---|
| `SRC-LIB-001` | MSUB Libraries Directory (Smt. Hansa Mehta Library & Faculty Libraries) | The Maharaja Sayajirao University of Baroda | `https://msubaroda.ac.in/Libraries` | `2027-01-01` | **`E1`** | Confirms multi-branch university library network (central Smt. Hansa Mehta Library + independently administered faculty/institute libraries), physical books/periodicals/theses/digitized manuscripts, and `INFLIBNET SOUL / SOUL 2.0` automation (`WP-001`, `SRC-008`). | Static web page figures are not real-time verified inventories; live OPAC APIs, current subscription contracts, and uniform circulation rules are not published (`ORQ-LIB-001`–`003`). |
| `SRC-LIB-002` | MARC 21 Format for Bibliographic Data (Update No. 43, Nov 2026) | Network Development and MARC Standards Office, Library of Congress | `https://www.loc.gov/marc/bibliographic/` | `2027-01-01` | **`E1`** | Authoritative specification for bibliographic exchange fields (`00X`–`8XX`), grounding `MOD-11` normalized metadata and optional MARC 21 import/export mapping adapters (`FR-LIB-017`). | Reference standard only; does not establish MSUB conformance or actual internal `SOUL` schema (`ORQ-LIB-004`). |
| `SRC-LIB-003` | DCMI Metadata Terms (Dublin Core Specification) | Dublin Core Metadata Initiative (DCMI) | `https://www.dublincore.org/specifications/dublin-core/dcmi-terms/` | `2027-01-01` | **`E1`** | Defines canonical 15 core metadata properties (`title`, `creator`, `subject`, `description`, `publisher`, `contributor`, `date`, `type`, `format`, `identifier`, `source`, `language`, `relation`, `coverage`, `rights`) informing repository metadata validation (`FR-LIB-072`). | General interoperability standard; local institutional thesis fields require confirmation (`ORQ-LIB-007`). |
| `SRC-LIB-004` | Next Generation Repositories: Behaviours and Technical Recommendations | Confederation of Open Access Repositories (COAR) | `https://zenodo.org/records/8077381` | `2027-01-01` | **`E1`** | Establishes modern repository practices for persistent identifiers, versioning, rights/embargo declarations, and machine-actionable interoperability, grounding Section 18. | Technical guidance only; OAI-PMH / Shodhganga harvesting rules require institutional confirmation (`ORQ-LIB-007`). |
| `SRC-LIB-005` | The Digital Personal Data Protection Act, 2023 | Ministry of Electronics & Information Technology (MeitY), Government of India | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` | **`E1`** | Establishes data-minimization, purpose-limitation, and security-safeguard principles governing patron membership and borrowing-history privacy. | Institutional retention/anonymization schedules require formal MSUB Legal Cell review (`ORQ-LIB-009`). |
| `SRC-LIB-006` | MSU DI Foundation v1.0.0 & Modules `MOD-02`–`MOD-10` Specifications | MSU DI Independent R&D Repository (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` | **`E4`** | Establishes verified internal contracts: `MOD-05` library fee components & `ORQ-FIN-008`, `MOD-10` campus location feeds, `MOD-08` `org_unit_id`, `Tier 1`–`Tier 4` classification, and RFC 9457 API conventions. | Independent prototype architecture; not an official MSUB specification. |

---

## 41. Traceability Matrix

| Domain / Category | Functional Requirements | Core Entities | API Endpoints | Workflows | Synthetic Test Cases |
|---|---|---|---|---|---|
| **A. Library Master Management** | `FR-LIB-001`–`010` | `Library`, `LibraryBranch`, `LibraryCollection`, `ShelfLocation`, `BorrowingPolicy` | `#1`–`#5` | `WF-LIB-01`, `02` | — |
| **B. Bibliographic Catalogue** | `FR-LIB-011`–`020` | `BibliographicRecord`, `ResourceType`, `ResourceIdentifier`, `Creator`, `Contributor`, `Subject`, `ClassificationRecord` | `#6`–`#11` | `WF-LIB-03`, `04`, `06` | `TS-LIB-001`, `002`, `003` |
| **C. Physical Item Management** | `FR-LIB-021`–`030` | `PhysicalItem`, `AccessionRecord`, `ItemStatusHistory`, `LostItemRecord`, `DamagedItemRecord`, `InventoryAudit` | `#12`–`#15`, `#43` | `WF-LIB-05`, `15`–`17`, `24`, `25` | `TS-LIB-004`, `005`, `011`, `012`, `020` |
| **D. Membership Management** | `FR-LIB-031`–`040` | `MembershipCategory`, `LibraryMembership` | `#16`–`#19` | `WF-LIB-07`, `08` | `TS-LIB-007` |
| **E. Circulation** | `FR-LIB-041`–`050` | `Loan`, `LoanStatusHistory`, `OverdueRecord` | `#20`–`#25` | `WF-LIB-09`–`11`, `14` | `TS-LIB-006`, `008`, `009` |
| **F. Reservation & Discovery** | `FR-LIB-051`–`060` | `Reservation`, `ReservationQueueEntry` | `#6`, `#26`–`#28` | `WF-LIB-12`, `13` | `TS-LIB-010` |
| **G. Digital Resource Management** | `FR-LIB-061`–`070` | `ElectronicProvider`, `SubscriptionReference`, `LicenceMetadata`, `DigitalResource`, `UsageMetricSummary` | `#29`–`#33` | `WF-LIB-18`, `19` | `TS-LIB-013`, `014` |
| **H. Institutional Repository** | `FR-LIB-071`–`080` | `RepositorySubmission`, `RightsDeclaration`, `EmbargoPolicy`, `RepositoryReview`, `RepositoryItem`, `RepositoryVersion` | `#34`–`#40` | `WF-LIB-20`–`22`, `25` | `TS-LIB-015`–`018` |
| **I. Acquisition & Inventory** | `FR-LIB-081`–`090` | `VendorReference`, `AcquisitionRequest`, `AcquisitionOrderReference`, `InventoryAudit` | `#41`–`#43` | `WF-LIB-23`, `24` | `TS-LIB-019`, `020` |
| **J. Reporting & Audit** | `FR-LIB-091`–`100` | `LibraryAuditEvent`, `UsageMetricSummary` | `#44`–`#45` | All (`WF-LIB-01`–`25`) | `TS-LIB-017`, `020` |

---

## 42. Glossary

| Acronym / Term | Expansion / Definition |
|---|---|
| **ABAC** | Attribute-Based Access Control (enforcing patron ownership, branch scoping, and licence entitlement). |
| **COAR** | Confederation of Open Access Repositories. |
| **COUNTER** | Counting Online Usage of Networked Electronic Resources (standard aggregated e-resource usage metric framework). |
| **DAG** | Directed Acyclic Graph (non-circular module dependency architecture across MSU DI). |
| **DCMI / Dublin Core** | Dublin Core Metadata Initiative (interoperable descriptive metadata vocabulary). |
| **DDC / UDC / LCC** | Dewey Decimal Classification / Universal Decimal Classification / Library of Congress Classification. |
| **DOI** | Digital Object Identifier (persistent scholarly identifier). |
| **DPDP Act 2023** | Digital Personal Data Protection Act, 2023 (Government of India). |
| **ETag** | HTTP Entity Tag used with `If-Match` for optimistic concurrency control on bibliographic edits. |
| **FIFO** | First-In, First-Out (fair queue ordering for library reservations). |
| **INFLIBNET / SOUL** | Information and Library Network Centre / Software for University Libraries. |
| **ISBN / ISSN** | International Standard Book Number / International Standard Serial Number. |
| **MARC 21** | Machine-Readable Cataloging 21 (Library of Congress bibliographic exchange format). |
| **OAI-PMH** | Open Archives Initiative Protocol for Metadata Harvesting. |
| **OER** | Open Educational Resources. |
| **OPAC** | Online Public Access Catalogue. |
| **ORQ** | Open Research Question requiring institutional verification before production rollout. |
| **RDA** | Resource Description and Access (cataloguing framework). |
| **RFC 9457** | Problem Details for HTTP APIs (standard structured error response format). |
| **SoD** | Separation of Duties (`SoD-LIB-01`–`SoD-LIB-04`). |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/library/catalogue` -> `/api/v1/library/catalogue` (11 occurrences)) without altering unrelated functional requirements.
