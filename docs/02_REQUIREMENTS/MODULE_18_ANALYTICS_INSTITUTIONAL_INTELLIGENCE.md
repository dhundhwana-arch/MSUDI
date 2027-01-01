# MSU DI — MODULE 18: ANALYTICS & INSTITUTIONAL INTELLIGENCE SPECIFICATION

> **Independent Research & Prototype Notice:** MSU DI (MSU Digital Infrastructure) is an independent research, planning, and prototype-development initiative contextualized for The Maharaja Sayajirao University of Baroda. This specification is **not** officially approved, commissioned, endorsed, or operated by The Maharaja Sayajirao University of Baroda. All examples, datasets, and test calculations herein are **100% synthetic**; zero live university databases, institutional statistics, or real personal records are used.

## 1. Document Control

| Attribute | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Project Tagline** | ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE. |
| **Module Identifier** | `MOD-18` — Analytics & Institutional Intelligence |
| **Development ID** | `MSU-DI-DEV-018` |
| **Target File** | `docs/02_REQUIREMENTS/MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md` |
| **Document Version** | `1.0.0` |
| **Document Status** | Baseline Requirements Specification (`Planned` — Design Phase) |
| **Effective Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (branch `main`) |
| **Target Schema** | `analytics` (PostgreSQL primary; SQLite local Termux test parity) |
| **Primary Dependencies** | `MOD-01` through `MOD-17`, `MOD-19` (Cybersecurity, Privacy & Audit Governance), `SUB-AI-01` (AI/RAG Subsystem) |
| **UI/UX Status** | Strictly deferred — zero visual themes, layouts, colors, typography, or frontend code specified |

### Revision History

| Version | Date | Author | Description |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial complete functional, architectural, data-governance, KPI, API, security, and testing specification for `MOD-18`. |

## 2. Executive Summary

`MOD-18` (**Analytics & Institutional Intelligence**) defines the centralized, privacy-preserving analytical backbone and institutional decision-support architecture for MSU DI. Across `MOD-01` through `MOD-17`, each operational domain owns its transactional records and emits domain-scoped operational reports. Without a governed institutional intelligence layer, cross-domain questions—such as correlating admission intake (`MOD-02`) with semester progression (`MOD-03`), examination pass rates (`MOD-04`), attendance health (`MOD-06`), welfare support (`MOD-09`), and verified placement outcomes (`MOD-16`)—would require brittle ad-hoc queries against live transactional tables, risking operational lock contention, inconsistent metric definitions, and unintended personal-data exposure.

`MOD-18` resolves this by introducing a **read-optimized analytical schema (`analytics`)** inside the MSU DI Python/FastAPI modular monolith, structured around **dimensional star-schema data marts**, a **versioned KPI Catalogue (`34` canonical KPIs)**, an **ISO/IEC 25012-aligned Data Quality engine**, an **OpenLineage-inspired Data Lineage graph**, and **defense-in-depth privacy controls** (RBAC, row-level security, column-level masking, configurable k-anonymity `k >= 5` / `k >= 10` with complementary cell suppression, and query-differencing protection).

Key specification deliverables in this document:
- **Central Analytics Architecture:** Modular-monolith-aligned analytical store (incremental ELT + read-optimized star-schema marts + streaming read-replica readiness) without unjustified distributed cluster complexity.
- **17 Authorized Data Source Integrations:** Strict boundary contracts with `MOD-01` through `MOD-17`, preserving upstream data ownership and explicitly reconciling cross-module schema, period-calendar, and k-anonymity inconsistencies.
- **100 Functional Requirements (`FR-ANL-001`–`FR-ANL-100`), 25 Business Rules (`BR-ANL-001`–`BR-ANL-025`), 34 Canonical KPIs, 38 Analytical Entities, 13 Data Pipelines, 16 Functional Dashboards, and 46 Conceptual REST Endpoints.**
- **Zero Operational Mutation:** `MOD-18` never alters operational records, never processes financial transactions, never replaces `MOD-19` as the central security/audit platform, and never exposes raw personally identifiable information (PII) to general dashboard viewers.

## 3. Purpose and Objectives

The purpose of `MOD-18` is to establish a single, auditable, mathematically reproducible source of institutional intelligence for university leadership, academic departments, administrative units, and regulatory reporting teams.

| Objective ID | Objective Statement | Verification Measure |
| :--- | :--- | :--- |
| `OBJ-ANL-01` | Provide a unified, governed KPI catalogue with exact numerator/denominator formulas, versioning, and historical reproducibility across all 17 operational modules. | `34` versioned KPIs (`KPI-*`) with reproducible historical snapshot rules (`BR-ANL-007`). |
| `OBJ-ANL-02` | Decouple heavy analytical queries from transactional workloads (`MOD-01`–`MOD-17`) using incremental ingestion and read-optimized dimensional marts. | Zero direct ad-hoc analytical queries against operational write tables (`BR-ANL-001`). |
| `OBJ-ANL-03` | Enforce strict data governance, automated data-quality scoring, schema-evolution checks, and end-to-end lineage without silently mutating source records. | `DataQualityRule`, `DataQualityIssue`, and `DataLineageRecord` coverage for all `17` sources. |
| `OBJ-ANL-04` | Guarantee privacy-by-design across dashboards, APIs, and exports via RBAC, RLS/CLS, masking, k-anonymity suppression, and inference protection. | Zero raw PII leakage; enforced `k >= 5` standard and `k >= 10` sensitive suppression (`BR-ANL-014`). |
| `OBJ-ANL-05` | Support standardized institutional reporting (executive briefings, departmental reviews, and statutory reference packs such as AISHE/NIRF/NAAC/IQAC formats) with full audit trails. | Reproducible `ReportExecution` snapshots linked to immutable `KPIResult` versions. |
| `OBJ-ANL-06` | Maintain clean modular-monolith operability on resource-constrained local environments (Termux/SQLite parity) while scaling cleanly to PostgreSQL read replicas. | Zero mandatory Kafka/Spark/Hadoop runtime dependencies in Phase 1–2 architecture. |

## 4. Scope

`MOD-18` encompasses the following 17 functional domains:
1. **Central Analytics Architecture:** Data source registration, extraction, transformation, validation, aggregation, dimensional storage, metric computation, refresh monitoring, failed-ingestion recovery, and data lineage.
2. **Institutional Executive Dashboard:** Cross-domain executive KPIs spanning enrollment, admissions, academics, examinations, attendance, finance references, scholarships, hostel, library, research, alumni/placement, governance, and operations.
3. **Academic Analytics (`MOD-03`):** Enrollment, programme/department trends, semester progression, subject performance, grade distributions, backlogs, completion, and academic risk indicators with small-cohort protection.
4. **Admission Analytics (`MOD-02`):** Application demand, cycle comparisons, deduplicated conversion funnels, verification turnaround, and department-level intake trends.
5. **Examination Analytics (`MOD-04`):** Participation, pass/fail distributions, subject/programme result trends, cycle comparisons, processing timelines, and revaluation statistics.
6. **Financial Analytics (`MOD-05`):** Fee collection summaries, outstanding fee aging, payment-status distributions, refund statistics, scholarship financial references, and revenue category summaries (read-only reference boundary).
7. **Attendance Analytics (`MOD-06`):** Institution, department, programme, semester, and subject attendance trends, low-attendance risk indicators, and explicit representation of missing/incomplete/disputed sessions.
8. **Faculty & Department Analytics (`MOD-07`, `MOD-08`):** Operational summaries, departmental activity, teaching workload references, programme comparisons, and resource utilization without simplistic punitive faculty rankings.
9. **Student Welfare Analytics (`MOD-09`):** Scholarship demand/approval pipelines, welfare participation, support-service utilization, and processing turnaround with strict identity suppression.
10. **Hostel & Campus Analytics (`MOD-10`):** Occupancy, room/bed utilization, vacancies, maintenance request trends, and campus facility utilization.
11. **Library Analytics (`MOD-11`):** Circulation trends, catalogue utilization, borrowing/return metrics, resource demand, and branch/department usage without exposing individual reading histories.
12. **Student Help Desk Analytics (`MOD-12`):** Ticket volume, category distribution, exact SLA compliance, resolution/first-response times, reopen/escalation patterns, and satisfaction trends.
13. **Communication Analytics (`MOD-13`):** Channel delivery rates, failure classifications, notification volume, dispatch latency, and aggregate engagement without invasive individual tracking.
14. **Events & Opportunities Analytics (`MOD-14`):** Event participation, opportunity registrations, category trends, feedback aggregates, and lifecycle completion rates.
15. **Research & Innovation Analytics (`MOD-15`):** Verification-tagged research projects, funding references, publication trends, collaborations, incubation/innovation activity, and milestone completion.
16. **Alumni & Placement Analytics (`MOD-16`):** Alumni registration/engagement, mentorship, employer participation, placement/internship pipelines, and department trends strictly separating verified vs. self-reported outcomes.
17. **Governance & Compliance Analytics (`MOD-17`):** Policy review currency, committee activity/quorum, approval turnaround, resolution implementation, compliance status, and overdue obligations respecting confidentiality tiers.

## 5. Out-of-Scope Items

The following capabilities are explicitly **excluded** from `MOD-18`:
1. **Authoritative Transactional Storage:** `MOD-18` never creates, updates, or deletes authoritative student, admission, academic, exam, financial, attendance, faculty, org, welfare, hostel, library, help-desk, notification, event, research, placement, or governance records.
2. **Payment Processing & Accounting Ledgers:** All fee invoicing, payment collection, gateway reconciliation, refunds, and accounting ledgers remain strictly in `MOD-05`.
3. **Central Security, IAM & Master Audit Vault:** Authentication, master identity federation, security incident response, and immutable platform audit storage remain strictly in `MOD-01` and `MOD-19`.
4. **Notification Dispatch Engine:** `MOD-18` emits alert and scheduled-report distribution payloads to `MOD-13`; it does not directly send emails, SMS, or push notifications.
5. **AI/RAG Chatbots & Predictive ML Training Pipelines:** Conversational AI, multilingual RAG retrieval, and generative summarization belong to `SUB-AI-01` (which may consume approved `MOD-18` aggregated views).
6. **UI/UX Visual Design & Frontend Implementation:** Visual dashboard layouts, chart styling, color palettes, typography, HTML/CSS/JS code, and wireframes are excluded and deferred to the dedicated UI/UX design phase.
7. **Live University Data Integration:** Connecting to official MSU Baroda production servers, real student databases, or external government submission portals (live AISHE/NIRF/NAAC APIs) is out of scope for this independent prototype specification.

## 6. Repository and Architecture Context

### 6.1 Repository Inspection Findings

Inspection of the `MSU-DI` repository (`main` branch, `docs/01_PROJECT_FOUNDATION/` through `docs/09_RESEARCH/`) confirms the following architectural baseline:
- **Foundation Mapping:** `MASTER_SRS.md` (`FR-ANALYTICS-001`, `NFR-PRIV-001`), `FUNCTIONAL_REQUIREMENTS.md`, `REQUIREMENTS_TRACEABILITY.md` (`analytics_engine`), `SYSTEM_ARCHITECTURE.md` (read-replica/batch module with graceful degradation), `DATABASE_STRATEGY.md` (PostgreSQL primary + SQLite local Termux parity + future streaming read replica), and `PRIVACY_POLICY_DESIGN.md` (default anonymized/aggregated analytics with k-anonymity suppression) establish `MOD-18` as an isolated, non-blocking analytical subsystem.
- **Implementation Status Honesty:** Across `MOD-02` through `MOD-17`, all module specifications are **documented design interfaces (`Planned`)**; no operational database tables or live REST APIs are deployed yet. Accordingly, every integration in `MOD-18` distinguishes between **Documented Interface** (contract specified in `MOD-02`–`MOD-17`), **Proposed Integration** (new feed/view proposed by `MOD-18`), and **Implemented Capability** (`None — Specification Phase`).

### 6.2 Cross-Module Data Inconsistencies Identified During Inspection

Mandatory inspection of `MOD-02`–`MOD-17` and `docs/09_RESEARCH/UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` identified **five cross-module inconsistencies** that `MOD-18` explicitly reconciles without modifying existing files:

| Inconsistency ID | Modules / Files Involved | Observed Discrepancy | `MOD-18` Reconciliation Strategy |
| :--- | :--- | :--- | :--- |
| `INC-ANL-01` | `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` vs. `MOD-02`–`MOD-17` | Research Register L189–191 historically listed `MOD-18` as Cybersecurity/Governance and `MOD-20` as Analytics+AI; finalized module specs assign `MOD-18` to Analytics, `MOD-19` to Cybersecurity/Privacy/Audit, and `MOD-20` to AI/Integration. | Preserve Research Register unmodified; standardize all `MOD-18` contracts to `MOD-18` (Analytics), `MOD-19` (Security/Audit), `MOD-20` (AI) and log in `ASM-ANL-01` / `ORQ-ANL-001`. |
| `INC-ANL-02` | `PRIVACY_POLICY_DESIGN.md`, `MOD-07`, `MOD-09` vs. `MOD-12`, `MOD-14` | K-anonymity cohort threshold is `k >= 5` in Foundation/`MOD-07`/`MOD-09`, but `k >= 10` in `MOD-12` (`FR-HLP-094`) and `MOD-14` (`OBJ-EVT-05`). | Enforce per-dataset configurable minimum threshold via `PrivacySuppressionPolicy`: default `k >= 5` for academic/operational cohorts, mandatory `k >= 10` for welfare, help-desk, grievance, feedback, and event engagement datasets; never weaken an upstream module's stricter threshold (`BR-ANL-014`). |
| `INC-ANL-03` | `MOD-02`–`MOD-11` vs. `MOD-12`–`MOD-17` | `MOD-02`–`MOD-11` specify analytics feeds only inside `FR-*` tables without formal `MET-*` identifiers, whereas `MOD-12`–`MOD-17` define `MET-HLP-*` through `MET-GOV-*`. | Establish a single canonical `KPI-<DOMAIN>-<NNN>` registry in `MOD-18` that maps 1-to-1 or N-to-1 to both upstream `MET-*` IDs and `FR-*` feeds. |
| `INC-ANL-04` | `MOD-02`, `MOD-03`/`MOD-04`/`MOD-06`, `MOD-05`/`MOD-15` | Reporting calendars differ: Admission Cycles (`MOD-02`), Academic Years/Semesters (`MOD-03`/`04`/`06`), and Indian Financial Years Apr–Mar (`MOD-05`/`15`). | Model `AnalyticalPeriod` with explicit `period_type` (`ACADEMIC_YEAR`, `SEMESTER`, `FINANCIAL_YEAR`, `ADMISSION_CYCLE`, `CALENDAR_MONTH`); prohibit blending incompatible period types in one KPI ratio (`BR-ANL-008`). |
| `INC-ANL-05` | `MOD-15`, `MOD-16` vs. other modules | `MOD-15` (Research) and `MOD-16` (Placement/Alumni) carry explicit verification tiers (`VERIFIED` vs. `SELF_REPORTED`/`UNVERIFIED`/`RETRACTED`), whereas operational modules treat records as authoritative upon commit. | Add mandatory `verification_tier` dimension to Research and Alumni/Placement marts and prohibit combining unverified/retracted records into headline verified KPIs (`BR-ANL-011`). |

## 7. Stakeholders and Actors

| Stakeholder Group | Primary Roles (`Section 18`) | Core Analytics Needs | Privacy & Scope Boundary |
| :--- | :--- | :--- | :--- |
| **Institutional Executive Leadership** | `RL-N01`, `RL-N02` | Cross-university KPIs, multi-year trends, accreditation readiness, compliance health. | Institution-wide **aggregated** views only; zero routine raw student/employee PII. |
| **Central Analytics & Data Governance Team** | `RL-N03`, `RL-N04`, `RL-N12` | Pipeline health, schema drift, KPI lifecycle governance, data quality, lineage. | Metadata, quality metrics, and pseudonymized marts; governed access to quarantined exceptions. |
| **Academic & Departmental Leadership** | `RL-N05`, `RL-N06`, `RL-N07` | Department/faculty enrollment, progression, attendance, pass rates, workload references. | Strictly isolated to assigned faculty/department (`org_unit_id`) via RLS. |
| **Domain Functional Analysts** | `RL-N08`, `RL-N09`, `RL-N10`, `RL-N11` | Finance, placement, research, and governance/compliance domain analytics. | Strictly scoped to authorized domain marts and confidentiality tiers. |
| **Assurance & Platform Operations** | `RL-N13`, `RL-N14` | Lineage verification, query/export audit reviews, infrastructure uptime, backups. | `RL-N13` read-only audit/lineage; `RL-N14` infra-only with zero business-data bypass (`SoD-ANL-05`). |

## 8. Terminology and Definitions

| Term | Operational Definition in `MOD-18` |
| :--- | :--- |
| **Authoritative Source Module** | The upstream MSU DI module (`MOD-01`–`MOD-17`) that legally and technically owns the creation, mutation, and lifecycle of a domain record. |
| **Analytical Data Mart** | A subject-oriented, read-optimized subset of star-schema fact and dimension tables inside the `analytics` schema serving a specific domain or executive view. |
| **Canonical KPI** | A versioned, formally approved institutional metric registered in `KPIRegistry` with explicit formula, numerator, denominator, period type, inclusions, exclusions, and owner. |
| **Complementary Cell Suppression** | Secondary suppression of an additional cell in a cross-tabulation when a single suppressed cell (`count < k`) could otherwise be deduced by subtracting remaining cells from a row/column total. |
| **Data Lineage** | Traceable graph linking source module entities and fields through ingestion runs and transformations to analytical datasets, KPI results, dashboards, and exported reports. |
| **Freshness SLA** | Maximum permitted elapsed time between an upstream source state change (or scheduled cutoff) and its reflection in `MOD-18` analytical marts. |
| **K-Anonymity Threshold (`k`)** | Minimum distinct entity count required in an aggregated cohort cell before displaying its value; cells with `0 < count < k` are suppressed as `<k` / `SUPPRESSED`. |
| **Query Differencing Attack** | Inference technique where an attacker runs two overlapping aggregate queries differing by a single filter condition to deduce an individual's attribute. |
| **Slowly Changing Dimension (SCD)** | Dimensional modeling pattern tracking how reference attributes (e.g., department names, programme codes, fee categories) change over time (`Type 1` overwrite, `Type 2` versioned history, `Type 3` prior value). |
| **Verification Tier** | Explicit trust status attached to analytical facts (`INSTITUTIONALLY_VERIFIED`, `DEPT_VERIFIED`, `SELF_REPORTED`, `PROVISIONAL`, `RETRACTED`) preventing unverified claims from inflating official KPIs. |

## 9. Analytics Module Overview

`MOD-18` acts as the **central institutional intelligence hub** of MSU DI. It ingests authorized, schema-validated, pseudonymized or pre-aggregated feeds from `MOD-01`–`MOD-17`, applies deterministic quality checks and transformations, persists historical dimensional snapshots in the `analytics` schema, computes versioned KPIs, and exposes strictly authorized read APIs for dashboards, scheduled reports, and approved exports.

### Core Architectural Tenets
1. **Read-Only Analytical Sovereignty:** `MOD-18` never writes back to upstream transactional schemas (`BR-ANL-001`).
2. **Privacy Before Presentation:** PII stripping, surrogate pseudonymization, and k-anonymity rules are enforced in the transformation and query-serving layers—never left to frontend hiding.
3. **Single Definition of Truth:** Every dashboard widget and report references a `kpi_version_id` from `KPIRegistry` rather than embedding ad-hoc SQL calculations.
4. **Graceful Degradation:** Per `SYSTEM_ARCHITECTURE.md`, failure of `MOD-18` ingestion or reporting pipelines must never degrade or block student/faculty operations in `MOD-01`–`MOD-17`.
5. **Auditability & Reproducibility:** Historical KPI values remain reproducible against immutable `AnalyticalPeriod` and `KPIVersion` snapshots even after KPI definitions evolve.

## 10. Central Analytics Architecture

### 10.1 Evaluation of Architectural Patterns

| Architectural Pattern | Strengths | Trade-Offs / Risks | Fit for MSU DI Modular Monolith & Future Scale |
| :--- | :--- | :--- | :--- |
| **Direct Operational Reporting** | Zero ingestion latency; no extra storage. | Lock contention on transactional tables; breaks schema isolation; risks exposing raw PII; hard to reproduce historical snapshots. | **Rejected** for `MOD-18` (permitted only inside individual modules for narrow single-module operational lists). |
| **Dedicated Analytical Schema + Dimensional Star-Schema Data Marts (PostgreSQL `analytics` Schema)** | Clean separation from OLTP tables; fast star-schema joins; supports SCD Type 2 history; runs natively in PostgreSQL and SQLite (Termux parity); zero extra cluster ops. | Requires disciplined incremental ETL/ELT jobs and indexing/partitioning as data grows beyond tens of millions of rows. | **Selected Primary Architecture (Phase 1–2):** Optimal balance of analytical rigor, reproducibility, low operational complexity, and modular-monolith alignment. |
| **Streaming Read-Replica Offloading** | Isolates heavy analytical reads from primary OLTP CPU/I/O with minimal code changes. | Requires managed PostgreSQL replication infrastructure (not needed in local Termux prototype). | **Selected Scale-Up Path (Phase 3+):** Aligns directly with `DATABASE_STRATEGY.md` without rewriting queries or schemas. |
| **Batch & Incremental Watermark Processing** | Deterministic, idempotent, easy to backfill, low compute overhead, aligns with daily/cycle university rhythms. | Not sub-second real-time (acceptable for 95%+ of institutional KPIs). | **Selected Default Processing Mode** for nightly/hourly mart refreshes and end-of-cycle snapshots. |
| **Event-Driven Micro-Batch / Domain Event Updates** | Keeps operational KPIs (e.g., admission verification queue, help-desk SLA, notification delivery failures) fresh within minutes. | Adds idempotency/out-of-order handling complexity if overused. | **Selected Selective Mode** for high-velocity operational feeds (`MOD-02`, `MOD-12`, `MOD-13`) using transactional outbox / internal async event bus. |
| **Distributed Data Lakehouse / Spark / Kafka Cluster** | Petabyte-scale throughput and multi-team unstructured data lakes. | Severe operational, memory, and cost overhead; completely unjustified for a single university (~50k–200k students) and incompatible with Termux/modular-monolith prototyping. | **Explicitly Rejected** until verified scale thresholds (`> 500M` analytical fact rows or multi-university federation) are proven. |

### 10.2 Selected Architecture & Layered Design

`MOD-18` is structured into **six logical layers** within the `analytics_engine` modular service:
1. **Source Registry & Ingestion Layer:** Manages `AnalyticsDataSource` contracts, schema validation, watermark tracking, and idempotent staging (`analytics_staging_*`).
2. **Data Quality & Quarantine Layer:** Executes `DataQualityRule` suites (completeness, range, referential, freshness, deduplication) before data enters curated marts; routes defective rows to quarantine without halting valid partitions.
3. **Transformation & Dimensional Modeling Layer:** Builds conformed dimensions (`dim_org_unit`, `dim_programme`, `dim_academic_period`, `dim_financial_period`, `dim_verification_tier`) and domain star-schema fact tables with SCD Type 2 history and `DataLineageRecord` emission.
4. **KPI Computation & Snapshot Layer:** Evaluates `KPICalculationDefinition` formulas against curated marts, persists immutable `KPIResult` rows bound to `KPIVersion` and `AnalyticalPeriod`, and triggers `AnalyticsAlertEvent` notifications via `MOD-13`.
5. **Privacy-Enforcing Serving & API Layer:** Applies RBAC, RLS (`org_unit_id` scoping), CLS (restricted-column stripping), k-anonymity + complementary cell suppression, query budgets/timeouts, and `AnalyticsQueryLog` recording.
6. **Reporting, Export & Observability Layer:** Executes `ReportDefinition` templates, manages approval-gated `AnalyticsExportRequest` workflows, tracks refresh SLAs, and forwards security anomalies to `MOD-19`.

### 10.3 Central Analytics Architecture Diagram

```mermaid
flowchart TD
    SRC["Upstream Modules (MOD-01 to MOD-17)"] -->|"Authorized Feeds & Outbox Events"| ING["1. Ingestion & Schema Validator"]
    ING -->|"Staging Batches"| DQ["2. Data Quality & Quarantine Engine"]
    DQ -->|"Failed Records"| QUAR["Quarantine & DataQualityIssue Queue"]
    DQ -->|"Validated Records"| TRN["3. Transformation & Dimensional Builder"]
    TRN -->|"Conformed Dims & Facts"| MART["4. Read-Optimized Analytical Marts (analytics schema)"]
    TRN -.->|"Lineage Events"| LIN["Data Lineage Graph"]
    MART -->|"Versioned Formulas"| KPI["5. KPI Engine & Snapshot Store"]
    KPI -->|"Thresholds"| ALT["Alert Evaluator (to MOD-13)"]
    MART -->|"RLS + CLS + k-Anonymity"| API["6. Governed Analytics API & Serving Layer"]
    KPI --> API
    API --> DASH["16 Functional Dashboards (Data Contracts)"]
    API --> RPT["Scheduled & Ad-Hoc Reporting / Controlled Exports"]
    API -.->|"Security & Access Events"| SEC["MOD-19 Cybersecurity & Central Audit"]
```

## 11. Data Source Integration

`MOD-18` integrates with **17 upstream modules (`MOD-01` through `MOD-17`)**. All integrations are currently **Documented Interfaces** (from `MOD-02`–`MOD-17`) or **Proposed Integrations** (for `MOD-01` foundational references); **zero** live operational databases exist in the current specification phase.

### 11.1 Comprehensive Data Source Registry Specification

| # | Source Module | Primary Source Entities (Contract Status) | Data Owner | Permitted Analytical Fields (Zero Raw PII) | Data Classification | Refresh Strategy | Validation Rules | Transformation Rules | Failure Handling | Retention |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `MOD-01` Core Identity & Portal | `user_accounts`, `student_core_ref` (*Proposed*) | Identity Admin (`MOD-01`) | Pseudonymous `actor_hash`, role type, account status, cohort year, home `org_unit_id`. | `Tier 3 Confidential` (pseudonymized) | Nightly batch (01:00 IST) | Non-null `actor_hash`, valid enum status, valid `org_unit_id`. | Salted irreversible hash; strip name, email, phone, address, govt IDs. | Retry 3x exp backoff; serve prior snapshot + stale flag. | 7 years aggregated |
| 2 | `MOD-02` Admission | `application_forms`, `merit_lists`, `seat_allocations`, `admission_offers` (*Documented*) | Admission Controller (`MOD-02`) | `cycle_id`, `programme_id`, `org_unit_id`, pathway, status, verification timestamps, deduplicated applicant hash. | `Tier 3 Confidential` | Hourly incremental during active cycle; nightly off-cycle | Unique `(cycle_id, applicant_hash, programme_id)`; valid status transitions; exclude drafts/duplicates. | Compute funnel stages; deduplicate multi-draft/withdrawn apps; align to `ADMISSION_CYCLE`. | Quarantine malformed rows; alert `RL-N03`; preserve prior cycle snapshot. | 10 years |
| 3 | `MOD-03` Academic | `student_enrollments`, `programmes`, `course_registrations`, `progression_records` (*Documented*) | Academic Registrar (`MOD-03`) | `academic_year_id`, `semester_id`, `programme_id`, `org_unit_id`, enrollment status, credits earned/attempted, backlog count, risk flags. | `Tier 3 Confidential` | Nightly incremental + event on semester lock | Referential integrity to `MOD-08` org units; credits `>= 0`; no raw `abc_apaar_id`. | Build `fact_academic_enrollment` & `fact_progression`; tag small cohorts for `k >= 5`. | Halt mart promotion on schema break; retain last valid semester snapshot. | 10 years |
| 4 | `MOD-04` Examination | `exam_registrations`, `result_batches`, `course_results`, `revaluation_requests` (*Documented*) | Controller of Exams (`MOD-04`) | `exam_cycle_id`, `programme_id`, `course_id`, result status (`PASS`/`FAIL`/`ABSENT`), grade band, publication lag, revaluation delta counts. | `Tier 3 Confidential` | Event-triggered on result batch `PUBLISHED` + nightly | Only `PUBLISHED` batches enter official KPIs; valid grade scale; zero raw scripts/names. | Compute pass rates, grade histograms, SLA turnaround; segregate `PROVISIONAL` vs `PUBLISHED`. | Block partial batch ingestion (`BR-ANL-004`); roll back staging batch atomically. | 10 years |
| 5 | `MOD-05` Fee & Financial | `fee_invoices`, `ledger_entries`, `refund_requests`, `concession_refs` (*Documented*) | Finance Officer (`MOD-05`) | `financial_year_id`, `fee_category`, `programme_id`, `org_unit_id`, `NUMERIC(14,2)` billed/collected/outstanding/refunded totals, aging bucket, payment status. | `Tier 4 Restricted` | Nightly reconciled batch (02:00 IST) | Exact `NUMERIC(14,2)` parity with `MOD-05` control totals; zero bank/card/UPI tokens. | Map to `FINANCIAL_YEAR` (`Apr–Mar`); cross-check control sum before publishing mart. | Hard fail & quarantine on control-total variance (`> 0.00`); escalate to `RL-N08` & `RL-N12`. | 10 years |
| 6 | `MOD-06` Attendance | `attendance_sessions`, `attendance_summaries`, `dispute_tickets` (*Documented*) | Academic Ops (`MOD-06`) | `semester_id`, `course_offering_id`, `org_unit_id`, sessions scheduled/held/unmarked/disputed, attendance percentage buckets, `< 75%` risk count. | `Tier 3 Confidential` | Nightly incremental (01:30 IST) | Attendance `%` in `[0, 100]`; `held <= scheduled`; explicit `MISSING`/`DISPUTED` flags. | Preserve three-state completeness (`RECORDED`, `UNMARKED`, `DISPUTED`); never impute missing as present/absent. | Flag incomplete department feeds in Data Quality dashboard; retain prior day metrics. | 7 years |
| 7 | `MOD-07` Faculty Portal | `faculty_workload_refs`, `teaching_activity_agg`, `verification_stats` (*Documented*) | Dean / Academic Admin (`MOD-07`) | `academic_year_id`, `semester_id`, `org_unit_id`, anonymized `faculty_hash`, assigned courses, scheduled vs held ratio, optional `MOD-17` approved workload ref. | `Tier 3 Confidential` | Nightly batch | `k >= 5` pre-check on unit aggregates; zero personal HR/salary/disciplinary records. | Aggregate at department/programme level; suppress individual ranking outputs (`BR-ANL-015`). | Skip failed faculty feed; log `DataQualityIssue`; display stale indicator. | 7 years |
| 8 | `MOD-08` Department & Org | `org_units`, `org_hierarchy`, `leadership_assignments` (*Documented*) | Institutional Admin (`MOD-08`) | `org_unit_id`, `unit_code`, `unit_type`, `parent_unit_id`, lifecycle status, effective dates, sanctioned capacity refs. | `Tier 1 Public` / `Tier 2 Internal` | Event-driven on org change + nightly full sync | Acyclic hierarchy; valid `parent_unit_id`; zero physical deletes. | Master conformed `dim_org_unit` with SCD Type 2 effective dating (`valid_from`, `valid_to`). | Critical conformed dimension: retry 5x; block dependent mart rebuilds if hierarchy corrupt. | Permanent (SCD Type 2) |
| 9 | `MOD-09` Scholarship & Welfare | `scholarship_schemes`, `application_agg`, `award_agg`, `welfare_service_agg` (*Documented*) | Dean of Student Welfare (`MOD-09`) | `academic_year_id`, `scheme_id`, `org_unit_id`, application/approval/disbursal counts, turnaround days, welfare programme utilization counts. | `Tier 4 Restricted` | Nightly batch | Mandatory `k >= 10` suppression; zero student names, income proofs, disability/caste/medical notes. | Aggregate strictly to scheme/category/department; apply complementary cell suppression. | Fail closed (zero display) if privacy filter fails; emit `MOD-19` security alert. | 10 years |
| 10 | `MOD-10` Hostel & Campus | `hostels`, `rooms`, `bed_allocations_agg`, `maintenance_requests`, `facility_bookings` (*Documented*) | Chief Warden / Estate (`MOD-10`) | `campus_id`, `hostel_id`, `block_id`, bed capacity/occupied/vacant counts, maintenance category, resolution SLA, facility booking hours. | `Tier 2 Internal` | Daily batch + 4-hour maintenance SLA sync | `occupied + vacant <= total_capacity`; valid SLA timestamps. | Build `fact_hostel_occupancy` & `fact_campus_maintenance` without occupant identifiers. | Retry 3x; mark occupancy widget `STALE` after 24h lag. | 7 years |
| 11 | `MOD-11` Library | `branches`, `catalogue_stats`, `circulation_agg`, `digital_usage_summary` (*Documented*) | University Librarian (`MOD-11`) | `branch_id`, `org_unit_id`, classification code, issue/return/overdue counts, catalogue count, aggregate digital views. | `Tier 2 Internal` | Nightly batch | Non-negative counts; zero borrower IDs or individual title-reading histories. | Aggregate by branch, subject classification, and department (`k >= 5`). | Quarantine anomalous negative counts; alert `RL-N03`. | 7 years |
| 12 | `MOD-12` Student Help Desk | `service_metric_snapshots`, `ticket_agg`, `sla_breach_agg`, `feedback_agg` (*Documented*) | Help Desk Manager (`MOD-12`) | `org_unit_id`, category, priority, ticket opened/resolved/reopened/escalated counts, first-response & resolution minutes, SLA met counts, CSAT aggregate. | `Tier 2 Internal` / `Tier 3 Confidential` | Hourly incremental + daily snapshot | Mandatory `k >= 10` on CSAT/feedback; SLA clock excludes `WAITING_ON_STUDENT` pause time. | Ingest `MET-HLP-01`–`13` snapshots; validate SLA formula alignment. | Retry hourly; preserve prior snapshot; flag lag in Ops monitoring. | 5 years |
| 13 | `MOD-13` Notifications | `delivery_metric_snapshots`, `channel_stats` (*Documented*) | Platform Comms Admin (`MOD-13`) | Channel (`EMAIL`/`SMS`/`PUSH`/`IN_APP`), source module, template category, sent/delivered/bounced/failed counts, dispatch latency `p95`. | `Tier 2 Internal` | Hourly micro-batch | Zero recipient addresses/phones/message bodies; `delivered + failed + pending <= sent`. | Ingest `MET-NTF-01`–`16`; compute channel reliability trends. | Buffer events in staging queue; replay idempotently on recovery. | 3 years |
| 14 | `MOD-14` Events & Opportunities | `event_metric_snapshots`, `opportunity_agg`, `feedback_agg` (*Documented*) | Student Activities Coord (`MOD-14`) | `org_unit_id`, event/opportunity category, verification status, registrations, check-ins, completion counts, aggregate feedback scores. | `Tier 2 Internal` | Daily batch | Mandatory `k >= 10` for feedback/demographic breakdowns; zero attendee PII. | Ingest `MET-EVT-01`–`12`; align to `ACADEMIC_YEAR`. | Retry 3x; log `DataQualityIssue` on schema drift. | 5 years |
| 15 | `MOD-15` Research & Innovation | `research_project_agg`, `funding_refs`, `publication_agg`, `ip_innovation_agg` (*Documented*) | Research & Innovation Office (`MOD-15`) | `org_unit_id`, `financial_year_id`, `verification_tier`, project status, sanctioned/utilized grant refs, publication counts (excl. retracted from verified), incubation stage. | `Tier 3 Confidential` / `Tier 4 Restricted` | Nightly batch | Exclude `CONFIDENTIAL` invention disclosures & unpublished proposals; tag `RETRACTED` separately. | Ingest `MET-RIM-01`–`12`; enforce `verification_tier` dimension split. | Fail closed on confidentiality-tag mismatch; notify `RL-N10` & `MOD-19`. | 10 years |
| 16 | `MOD-16` Alumni & Placement | `placement_metric_snapshots`, `internship_agg`, `employer_agg`, `alumni_engagement_agg` (*Documented*) | Placement & Alumni Office (`MOD-16`) | `academic_year_id`, `programme_id`, `org_unit_id`, `verification_tier`, eligible pool, verified placed count, internship count, active employers, mentorship sessions. | `Tier 3 Confidential` | Daily batch | Strict split of `VERIFIED` vs `SELF_REPORTED`; zero individual salary/offer letters; `k >= 5` on compensation bands. | Ingest `MET-ALU-01`–`13`; suppress salary bands if cohort `< 5`. | Quarantine conflicting verified/unverified payloads; alert `RL-N09`. | 10 years |
| 17 | `MOD-17` Governance & Admin | `governance_metric_snapshots`, `policy_agg`, `committee_agg`, `approval_agg`, `compliance_agg` (*Documented*) | Registrar / Governance Office (`MOD-17`) | `org_unit_id`, confidentiality tier, policy review currency, committee quorum rate, resolution completion, pending approvals, overdue compliance counts, approval cycle days. | `Tier 3 Confidential` / `Tier 4 Restricted` | Nightly batch | Respect `RESTRICTED`/`CONFIDENTIAL` governance tags; strip restricted resolution text. | Ingest `MET-GOV-01`–`14`; route restricted compliance metrics only to `RL-N01`, `RL-N11`, `RL-N13`. | Fail closed on confidentiality breach; escalate to `RL-N11` & `MOD-19`. | 10 years |

### 11.2 Conflict Resolution Without Silent Source Overwrite

When two upstream modules emit conflicting values for an overlapping concept (for example, `MOD-03` enrollment count vs. `MOD-05` fee-paid student count, or `MOD-03` active department vs. `MOD-08` archived `org_unit_id`):
1. `MOD-18` **never** modifies or overwrites either source module's database.
2. Authoritative precedence rules stored in `AnalyticsDataSource` determine which source governs each canonical dimension (e.g., `MOD-08` governs organizational hierarchy; `MOD-03` governs enrollment status; `MOD-05` governs financial settlement).
3. The discrepancy is logged as an open `DataQualityIssue` (`issue_type = CROSS_SOURCE_CONFLICT`), surfaced on the **Data Quality Dashboard**, and routed to both source Data Owners and `RL-N12` (Data Governance Officer) for upstream remediation.

## 12. Data Governance

`MOD-18` establishes a centralized analytical governance model aligned with `docs/04_DATABASE/DATA_GOVERNANCE.md` and `docs/04_DATABASE/DATA_CLASSIFICATION.md`:
1. **Data Ownership Registry:** Every `AnalyticsDataSource`, `AnalyticsDataset`, `AnalyticsDataMart`, and `KPIRegistry` item must name an accountable institutional Data Owner (role-based, never orphaned).
2. **Data Classification Enforcement:** Every dataset and column carries an explicit `DataClassification` tier (`Tier 1 Public`, `Tier 2 Internal`, `Tier 3 Confidential`, `Tier 4 Restricted`) inherited from its highest-sensitivity upstream field (`high-water mark` rule, `BR-ANL-013`).
3. **Central Data Dictionary:** `DataSourceSchema` and `AnalyticsDataset` maintain machine-readable column definitions, units, allowed enum sets, nullability, and privacy tags (`PII_EXCLUDED`, `PSEUDONYMIZED`, `SENSITIVE_AGGREGATE`).
4. **Schema Evolution Governance:** Upstream schema versions are checked automatically before ingestion (`PL-ANL-02`). Additive optional columns trigger a `WARNING` and schema-version registration; breaking changes (removed columns, type narrowing, renamed enums) halt ingestion, quarantine the batch, and open a `SCHEMA_MISMATCH` issue requiring `RL-N03` + `RL-N12` review.
5. **Metric Versioning:** Formula, inclusion, exclusion, or source-mapping changes never overwrite an existing `KPIVersion`; they create a new version (`v1.1`, `v2.0`) with effective dates so historical reports remain bit-for-bit reproducible.
6. **Data Reconciliation:** Automated daily reconciliation (`PL-ANL-13`) verifies row counts and control sums (especially `MOD-05` `NUMERIC(14,2)` totals and `MOD-04` published result counts) between upstream manifests and `analytics` marts.
7. **Retention & Archival Policy:** Governed by `DataRetentionPolicy` per dataset tier—staging tables purge after `30` days (configurable), raw error quarantine records purge after `90` days post-resolution, while approved `KPIResult` and annual dimensional snapshots are retained for `7–10` years for longitudinal institutional analysis.

## 13. Data Quality

`MOD-18` implements an automated data-quality engine grounded in **ISO/IEC 25012** (`SRC-ANL-001`) across six operational dimensions:

| Quality Dimension | Operational Rule & Measurement | Automated Handling in `MOD-18` |
| :--- | :--- | :--- |
| **Completeness** | `%` of non-null mandatory fields and expected reporting units (e.g., all active departments in `MOD-08` represented in `MOD-06` attendance feed). | Missing units flagged explicitly as `DATA_NOT_SUBMITTED`; never imputed as `0` or `100%`. |
| **Accuracy** | Domain range, format, and control-total checks (e.g., `0 <= attendance_pct <= 100`, `MOD-05` ledger sum delta `== 0.00`). | Out-of-range or control-total-mismatched batches quarantined before mart promotion. |
| **Consistency** | Cross-entity referential integrity (`org_unit_id`, `programme_id`, `period_id`) and cross-module reconciliation (`MOD-03` vs `MOD-04`/`MOD-05`). | Referential orphans quarantined; cross-source variances logged as `DataQualityIssue`. |
| **Freshness (Currentness)** | Elapsed time since last successful `AnalyticsRefreshRun` vs. dataset `freshness_sla_minutes`. | Exceeding SLA marks widgets/APIs `STALE` with `last_refreshed_at` and triggers alert. |
| **Uniqueness (Duplicate Detection)** | Deterministic natural-key / idempotency-key deduplication (e.g., duplicate admission applications or retried outbox events). | Exact duplicate batches skipped idempotently; conflicting duplicate keys quarantined. |
| **Validity of Disputed/Incomplete Records** | Explicit three-state modeling for `MOD-06` attendance (`RECORDED`, `UNMARKED`, `DISPUTED`), `MOD-04` (`PROVISIONAL` vs `PUBLISHED`), and `MOD-15`/`MOD-16` (`VERIFIED` vs `SELF_REPORTED`). | Disputed/incomplete counts are displayed alongside headline metrics as quality context; never silently dropped or merged. |

## 14. Data Lineage

`MOD-18` captures end-to-end lineage using an **OpenLineage-inspired** (`SRC-ANL-004`) dataset-job-run metadata model (`DataLineageRecord`):
- **Upstream Traceability:** Every `KPIResult`, `AnalyticsDataMart` table, and `ReportExecution` links back through `transformation_id`, `ingestion_run_id`, and `source_schema_version` to the exact upstream module entities and fields.
- **Impact Analysis:** Before retiring a source field or modifying a `DataTransformation`, `RL-N03` and `RL-N12` can query downstream lineage (`/api/v1/analytics/lineage/{entity_id}/downstream`) to list every affected mart, KPI, dashboard, and scheduled report.
- **Audit Proof:** `RL-N13` (Internal Auditor) can trace any reported institutional number from a generated PDF/CSV export back to its `KPIVersion`, `KPIResult`, mart snapshot timestamp, and upstream ingestion batch hash.

```mermaid
flowchart LR
    S1["MOD-02..17 Source Entities"] -->|"Schema vX.Y"| J1["DataIngestionRun (Batch/Event)"]
    J1 -->|"Staging Hash"| Q1["DataQualityResult (Pass/Quarantine)"]
    Q1 -->|"Transformation vN"| M1["AnalyticsDataMart (Facts & Dims)"]
    M1 -->|"KPIVersion vM"| K1["KPIResult Snapshot"]
    K1 -->|"Authorized Query"| D1["Dashboard / ReportExecution"]
    J1 -.->|"Emits Edge"| LG["DataLineageRecord Graph"]
    Q1 -.->|"Emits Edge"| LG
    M1 -.->|"Emits Edge"| LG
    K1 -.->|"Emits Edge"| LG
    D1 -.->|"Emits Edge"| LG
```

## 15. KPI Catalogue

### 15.1 Canonical KPI Registry (`34` Governed KPIs)

All formulas below use exact mathematical definitions and `100%` verifiable denominators. Where an institutional threshold or baseline is not yet established by university leadership, it is marked configurable.

| KPI ID | KPI Name & Business Meaning | Exact Formula (Numerator / Denominator) | Unit | Source Module & Fields | Calc Freq / Period / Freshness | Inclusion & Exclusion Criteria | DQ Req / Owner / Class / Ver | Known Limitations |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `KPI-ADM-001` | **Deduplicated Admission Application Volume** — Unique student demand per cycle. | `COUNT(DISTINCT applicant_hash)` per `(cycle_id, programme_id)` | Count | `MOD-02`: `application_forms` | Hourly (active) / `ADMISSION_CYCLE` / `60m` | Incl: `SUBMITTED`+. Excl: `DRAFT`, duplicate submissions, `CANCELLED_PRE_SUBMIT`. | Completeness `>= 99.5%` / Admission Owner / `Tier 2` / `v1.0` | Multi-programme applicants counted once per programme, once overall at university roll-up. |
| `KPI-ADM-002` | **Admission Offer-to-Enrollment Conversion Rate** — Share of offered seats resulting in confirmed enrollment. | `(Confirmed Enrollments / Valid Admission Offers Issued) * 100` | `%` | `MOD-02`: `admission_offers`, `seat_allocations` | Daily / `ADMISSION_CYCLE` / `24h` | Incl: Formal offers in cycle. Excl: Revoked/invalidated offers, withdrawn pre-offer apps. | Exact status parity / Admission Owner / `Tier 2` / `v1.0` | Late spot-round conversions may shift rate until cycle lock. |
| `KPI-ADM-003` | **Admission Verification Turnaround Time (Median)** — Speed of document verification. | `MEDIAN(verified_at - submitted_at)` in business hours | Hours | `MOD-02`: `application_forms` | Daily / `ADMISSION_CYCLE` / `24h` | Incl: Verified apps with valid timestamps. Excl: Pending/incomplete applicant uploads. | Timestamp validity `100%` / Admission Owner / `Tier 2` / `v1.0` | Excludes applicant-side re-upload wait windows. |
| `KPI-ACAD-001` | **Active Student Enrolment Count** — Total enrolled students by institution/department/programme. | `COUNT(DISTINCT student_hash)` with `enrollment_status = ACTIVE` | Count | `MOD-03`: `student_enrollments` | Nightly / `ACADEMIC_YEAR` / `24h` | Incl: Officially enrolled active students. Excl: Applicants, alumni, cancelled/withdrawn enrollments. | `100%` `org_unit_id` match / Academic Registrar / `Tier 2` / `v1.0` | `k >= 5` suppression on fine-grained cohort splits. |
| `KPI-ACAD-002` | **Semester Progression Rate** — Share of enrolled students promoted to next semester. | `(Students Promoted / Eligible Enrolled Students in Prior Semester) * 100` | `%` | `MOD-03`: `progression_records` | Per Semester / `SEMESTER` / `24h` post-lock | Incl: Regular enrolled cohort. Excl: Voluntary withdrawals, sanctioned gap-year students. | Post-result reconciliation / Academic Registrar / `Tier 2` / `v1.0` | Depends on `MOD-04` final result publication. |
| `KPI-ACAD-003` | **Active Academic Backlog Rate** — Share of active students carrying `>= 1` uncleared backlog course. | `(Active Students with backlog_count >= 1 / Total Active Enrolled Students) * 100` | `%` | `MOD-03`: `progression_records` | Per Semester / `SEMESTER` / `24h` | Incl: Active students post-exam cycle. Excl: First-semester students prior to first exam. | Reconciled with `MOD-04` / Academic Registrar / `Tier 3` / `v1.0` | Revaluation outcomes may adjust rate retrospectively. |
| `KPI-ACAD-004` | **On-Time Programme Completion Rate** — Cohort graduating within nominal programme duration. | `(Cohort Students Graduated Within Nominal Duration / Entering Cohort Size) * 100` | `%` | `MOD-03`: `student_enrollments`, `progression_records` | Annual / `ACADEMIC_YEAR` / `24h` | Incl: Entering cohort at nominal duration end. Excl: Lateral transfers out. | Cohort linkage `100%` / Academic Registrar / `Tier 2` / `v1.0` | Requires multi-year historical snapshots (`3–5` yrs). |
| `KPI-EXAM-001` | **Examination Participation Rate** — Share of eligible registered students appearing for exams. | `(Students Appeared / Eligible Registered Candidates) * 100` | `%` | `MOD-04`: `exam_registrations` | Per Cycle / `SEMESTER` / `24h` | Incl: Approved exam registrations. Excl: Detained/ineligible registrations. | `100%` attendance-sheet sync / CoE (`MOD-04`) / `Tier 2` / `v1.0` | Medical/special re-exams tracked in separate cycle tag. |
| `KPI-EXAM-002` | **Published Examination Pass Rate** — Share of appeared candidates passing in published results. | `(Passed Candidates / Appeared Candidates in PUBLISHED Batches) * 100` | `%` | `MOD-04`: `course_results`, `result_batches` | Event + Daily / `SEMESTER` / `4h` post-publish | Incl: `PUBLISHED` result batches only. Excl: `PROVISIONAL`, `WITHHELD`, `ABSENT`. | Batch status `PUBLISHED` / CoE (`MOD-04`) / `Tier 2` / `v1.0` | Excludes pending unfair-means/withheld cases until resolved. |
| `KPI-EXAM-003` | **Result Processing & Revaluation Turnaround** — Days from last exam date to result publication (plus revaluation change rate). | `MEDIAN(published_at - exam_end_date)` (days); Reval Delta `% = (Marks Changed / Reval Requests) * 100` | Days / `%` | `MOD-04`: `result_batches`, `revaluation_requests` | Per Cycle / `SEMESTER` / `24h` | Incl: Completed published batches & closed revaluations. Excl: Cancelled exams. | Valid dates `100%` / CoE (`MOD-04`) / `Tier 3` / `v1.0` | Calendar days unless holiday calendar is linked. |
| `KPI-FIN-001` | **Fee Collection Realization Rate** — Percentage of net billed fees collected in financial year. | `(Total Net Collected Fee Amount / Total Net Billed Fee Amount) * 100` | `%` (`NUMERIC(14,2)`) | `MOD-05`: `fee_invoices`, `ledger_entries` | Nightly / `FINANCIAL_YEAR` / `24h` | Incl: Reconciled `SETTLED` receipts net of reversals. Excl: Cancelled invoices, unconfirmed gateway pendings. | `0.00` variance vs `MOD-05` / Finance Officer / `Tier 4` / `v1.0` | Read-only reference; `MOD-05` remains legal accounting book. |
| `KPI-FIN-002` | **Outstanding Fee Aging Ratio** — Share of billed fees overdue past configured aging buckets (`30`/`60`/`90+` days). | `(Overdue Unpaid Balance / Total Net Billed Fee Amount) * 100` | `%` | `MOD-05`: `fee_invoices` | Nightly / `FINANCIAL_YEAR` / `24h` | Incl: Active invoices past `due_date`. Excl: Approved deferred/scholarship-covered dues tagged `HOLD`. | Exact `NUMERIC(14,2)` / Finance Officer / `Tier 4` / `v1.0` | Scholarship disbursement timing can temporarily elevate overdue share. |
| `KPI-FIN-003` | **Fee Refund Volume & Processing SLA** — Total approved refund amount and `%` processed within SLA. | `SUM(refund_amount)` and `(Refunds Settled Within SLA / Total Approved Refunds) * 100` | Currency / `%` | `MOD-05`: `refund_requests` | Nightly / `FINANCIAL_YEAR` / `24h` | Incl: Formally approved refunds. Excl: Rejected/draft refund requests. | Exact `MOD-05` parity / Finance Officer / `Tier 4` / `v1.0` | Bank settlement delays outside university control noted separately. |
| `KPI-ATT-001` | **Mean Verified Attendance Rate** — Average student attendance across recorded sessions. | `(SUM(Student-Sessions Present) / SUM(Student-Sessions Recorded)) * 100` | `%` | `MOD-06`: `attendance_summaries` | Nightly / `SEMESTER` / `24h` | Incl: `RECORDED` sessions. Excl: `UNMARKED` & `CANCELLED` sessions (reported separately as DQ coverage). | Explicit `unmarked_pct` shown / Academic Ops / `Tier 2` / `v1.0` | High `UNMARKED` rate reduces confidence; displayed alongside KPI. |
| `KPI-ATT-002` | **Low-Attendance Risk Cohort Share** — Percentage of enrolled students below configured attendance threshold (e.g., `< 75%`). | `(Students Below Threshold in >= 1 Active Course / Active Enrolled Students with Recorded Sessions) * 100` | `%` | `MOD-06`: `attendance_summaries` | Nightly / `SEMESTER` / `24h` | Incl: Courses with `>= 5` recorded sessions. Excl: Disputed sessions pending resolution. | `k >= 5` suppression / Academic Ops / `Tier 3` / `v1.0` | Threshold configurable per programme ordinance (`MOD-03`). |
| `KPI-FAC-001` | **Scheduled vs. Delivered Teaching Session Ratio** — Operational continuity of planned classes at department level. | `(Delivered Teaching Sessions / Scheduled Teaching Sessions) * 100` | `%` | `MOD-07`, `MOD-06`: `teaching_activity_agg` | Nightly / `SEMESTER` / `24h` | Incl: Scheduled regular timetable sessions. Excl: Official university holidays/exam recesses. | Dept-level `k >= 5` faculty / Academic Admin / `Tier 3` / `v1.0` | Never used as a punitive individual faculty ranking (`BR-ANL-015`). |
| `KPI-FAC-002` | **Department Programme & Resource Utilization Index** — Aggregate department intake vs. sanctioned capacity and active programmes. | `(Active Enrolled Students in Dept / Sanctioned Intake Capacity Ref) * 100` | `%` | `MOD-08`, `MOD-03`: `org_units`, `student_enrollments` | Monthly / `ACADEMIC_YEAR` / `24h` | Incl: Active departments with sanctioned capacity ref. Excl: Archived/merged units. | `MOD-08` SCD Type 2 aligned / Institutional Admin / `Tier 2` / `v1.0` | Sanctioned capacity is configurable until verified from official records. |
| `KPI-SWF-001` | **Scholarship Approval & Coverage Rate** — Share of eligible scholarship applications approved. | `(Approved Scholarship Awards / Verified Eligible Applications) * 100` | `%` | `MOD-09`: `application_agg`, `award_agg` | Nightly / `ACADEMIC_YEAR` / `24h` | Incl: Completed eligibility-verified applications. Excl: Incomplete/withdrawn applications. | Mandatory `k >= 10` / Welfare Dean / `Tier 4` / `v1.0` | Zero individual beneficiary exposure; strict small-cohort suppression. |
| `KPI-SWF-002` | **Welfare Application Processing Turnaround** — Median days from submission to welfare/scholarship decision. | `MEDIAN(decision_at - submitted_at)` in calendar days | Days | `MOD-09`: `application_agg` | Nightly / `ACADEMIC_YEAR` / `24h` | Incl: Decided applications (`APPROVED`/`REJECTED`). Excl: External govt portal delays tagged `EXTERNAL_WAIT`. | Mandatory `k >= 10` / Welfare Dean / `Tier 4` / `v1.0` | External disbursement timelines tracked separately. |
| `KPI-HCM-001` | **Hostel Bed Occupancy Rate** — Share of operational hostel beds currently allocated. | `(Allocated Operational Beds / Total Operational Beds) * 100` | `%` | `MOD-10`: `bed_allocations_agg`, `rooms` | Daily / `ACADEMIC_YEAR` / `24h` | Incl: Operational rooms/beds. Excl: Beds under `MAINTENANCE_LOCK` (tracked in vacancy breakdown). | `occupied <= operational` / Chief Warden / `Tier 2` / `v1.0` | Excludes guest/short-stay visitor rooms. |
| `KPI-HCM-002` | **Campus Maintenance SLA Attainment Rate** — Share of campus/hostel maintenance tickets resolved within SLA. | `(Maintenance Requests Resolved Within SLA / Total Closed Maintenance Requests) * 100` | `%` | `MOD-10`: `maintenance_requests` | 4-Hourly / `CALENDAR_MONTH` / `4h` | Incl: Closed requests with valid SLA class. Excl: Duplicate/cancelled requests. | Valid SLA timestamps / Estate Office / `Tier 2` / `v1.0` | Major capital works excluded from routine maintenance SLA. |
| `KPI-LIB-001` | **Library Circulation Activity & On-Time Return Rate** — Total borrows and share returned on or before due date. | `SUM(issues)` and `(On-Time Returns / Total Returns) * 100` | Count / `%` | `MOD-11`: `circulation_agg` | Nightly / `CALENDAR_MONTH` / `24h` | Incl: Physical book/media circulation. Excl: Staff inventory transfers/repairs. | Zero borrower PII / Librarian / `Tier 2` / `v1.0` | Digital resource views tracked separately in `KPI-LIB-002`. |
| `KPI-LIB-002` | **Library Catalogue & Digital Resource Utilization** — Share of active catalogue borrowed plus aggregate digital accesses. | `(Distinct Catalog Titles Circulated / Total Active Circulable Titles) * 100` + `SUM(digital_views)` | `%` / Count | `MOD-11`: `catalogue_stats`, `digital_usage_summary` | Monthly / `ACADEMIC_YEAR` / `24h` | Incl: Active circulable holdings & licensed e-resources. Excl: Archived/lost holdings. | `k >= 5` dept roll-up / Librarian / `Tier 2` / `v1.0` | Never exposes individual user reading history. |
| `KPI-HLP-001` | **Help Desk SLA Compliance Rate** — Share of student support tickets resolved within configured SLA (excluding student-wait pauses). | `(Tickets Resolved Within Net SLA / Total Resolved Tickets) * 100` | `%` | `MOD-12`: `service_metric_snapshots` (`MET-HLP-04`) | Hourly / `CALENDAR_MONTH` / `60m` | Incl: Resolved/closed tickets. Excl: Spam/merged duplicate tickets; excludes `WAITING_ON_STUDENT` duration. | Exact parity with `MOD-12` / Help Desk Mgr / `Tier 2` / `v1.0` | Reopened tickets reset SLA compliance flag to `BREACHED` if cumulative net time exceeds SLA. |
| `KPI-HLP-002` | **Help Desk Reopen & Escalation Rate** — Operational quality indicator of first-time resolution. | `Reopen % = (Reopened Tickets / Resolved Tickets) * 100`; `Escalation % = (Escalated / Total Tickets) * 100` | `%` | `MOD-12`: `service_metric_snapshots` | Daily / `CALENDAR_MONTH` / `24h` | Incl: All valid tickets in window. Excl: Test/synthetic tickets. | `k >= 10` on CSAT breakdown / Help Desk Mgr / `Tier 2` / `v1.0` | High reopen rates require root-cause review rather than agent penalization alone. |
| `KPI-NTF-001` | **Multi-Channel Notification Delivery Reliability** — Share of dispatched institutional notifications successfully delivered by channel. | `(Delivered Notifications / Total Dispatched Notifications) * 100` per channel | `%` | `MOD-13`: `delivery_metric_snapshots` (`MET-NTF-01`) | Hourly / `CALENDAR_MONTH` / `60m` | Incl: Dispatched `EMAIL`/`SMS`/`PUSH`/`IN_APP`. Excl: User-opted-out suppressed events. | Zero recipient PII / Comms Admin / `Tier 2` / `v1.0` | Email open-tracking excluded where privacy policy restricts individual telemetry. |
| `KPI-EVT-001` | **Events & Opportunities Participation & Completion Rate** — Ratio of verified check-ins/completions to registrations. | `(Verified Attendees / Confirmed Registrations) * 100` | `%` | `MOD-14`: `event_metric_snapshots` (`MET-EVT-01`) | Daily / `ACADEMIC_YEAR` / `24h` | Incl: Approved institutional events & opportunities. Excl: Cancelled events, waitlist-only records. | Mandatory `k >= 10` on feedback / Activities Coord / `Tier 2` / `v1.0` | Open walk-in events without registration tracked as count-only. |
| `KPI-RESEARCH-001` | **Verified Active Research Projects & Funding Volume** — Count of verified active projects and sanctioned funding references. | `COUNT(projects)` & `SUM(sanctioned_amount)` where `verification_tier = INSTITUTIONALLY_VERIFIED` | Count / Currency | `MOD-15`: `research_project_agg`, `funding_refs` | Nightly / `FINANCIAL_YEAR` / `24h` | Incl: `INSTITUTIONALLY_VERIFIED` active projects. Excl: Drafts, rejected proposals, `CONFIDENTIAL` IP disclosures. | Strict `verification_tier` tag / Research Office / `Tier 3` / `v1.0` | Funding amounts are references; accounting remains in `MOD-05`. |
| `KPI-RESEARCH-002` | **Verified Institutional Publication Output** — Count of verified peer-reviewed publications excluding retractions. | `COUNT(DISTINCT publication_id)` where `verification_tier = INSTITUTIONALLY_VERIFIED` AND `status != RETRACTED` | Count | `MOD-15`: `publication_agg` (`MET-RIM-03`) | Nightly / `ACADEMIC_YEAR` / `24h` | Incl: Verified journal/conference/book outputs. Excl: `UNVERIFIED`, `RETRACTED`, duplicate co-author double-counts at university level. | Deduplicated by DOI/ID / Research Office / `Tier 2` / `v1.0` | Multi-department co-authored papers counted once at university roll-up, once per contributing dept (documented footnote). |
| `KPI-PLAC-001` | **Verified Student Placement Rate** — Share of eligible participating students with verified placement offers. | `(Verified Placed Students / Eligible Participating Placement Pool) * 100` | `%` | `MOD-16`: `placement_metric_snapshots` (`MET-ALU-01`) | Daily / `ACADEMIC_YEAR` / `24h` | Incl: `INSTITUTIONALLY_VERIFIED` offers only. Excl: Unverified self-reported offers (shown in separate secondary metric), students opting out for higher studies. | Strict verified/unverified split / Placement Office / `Tier 3` / `v1.0` | Self-reported placements displayed separately, never merged (`BR-ANL-011`). |
| `KPI-PLAC-002` | **Verified Internship & Alumni Mentorship Participation** — Active student internships and verified alumni mentorship pairings. | `COUNT(DISTINCT verified_internships)` and `COUNT(DISTINCT active_mentorship_pairs)` | Count | `MOD-16`: `internship_agg`, `alumni_engagement_agg` | Daily / `ACADEMIC_YEAR` / `24h` | Incl: Confirmed internships & active mentorship matches. Excl: Cancelled/unverified entries. | `k >= 5` dept breakdown / Placement & Alumni / `Tier 2` / `v1.0` | Mentorship quality depends on optional participant feedback. |
| `KPI-GOV-001` | **Institutional Compliance & Resolution Implementation Rate** — Share of compliance obligations met on time and committee resolutions implemented. | `Compliance % = (Compliant Obligations / Active Due Obligations) * 100`; `Resolution % = (Implemented Resolutions / Approved Resolutions Due) * 100` | `%` | `MOD-17`: `compliance_agg`, `committee_agg` (`MET-GOV-05`) | Nightly / `FINANCIAL_YEAR` / `24h` | Incl: Active statutory/internal obligations & approved resolutions. Excl: Draft/superseded items, `RESTRICTED` details masked for non-authorized roles. | Confidentiality-filtered / Governance Office / `Tier 3` / `v1.0` | Restricted regulatory matters visible only to `RL-N01`, `RL-N11`, `RL-N13`. |
| `KPI-GOV-002` | **Policy Review Currency & Approval Cycle Time** — Share of active policies within review date and median administrative approval days. | `(Policies Within Review Window / Total Active Policies) * 100` and `MEDIAN(approved_at - submitted_at)` | `%` / Days | `MOD-17`: `policy_agg`, `approval_agg` | Nightly / `ACADEMIC_YEAR` / `24h` | Incl: Active policies & completed approval workflows. Excl: Archived policies, withdrawn requests. | Parity with `MOD-17` / Governance Office / `Tier 3` / `v1.0` | Multi-committee approvals tracked by workflow complexity tier. |
| `KPI-DQ-001` | **Institutional Data Quality & Freshness Health Score** — Composite percentage of passed DQ rules and on-time dataset refreshes across `MOD-01`–`MOD-17`. | `(Passed Critical+Major DQ Rules / Total Executed DQ Rules) * 100` and `(On-Time Refreshes / Scheduled Refreshes) * 100` | `%` | `MOD-18`: `DataQualityResult`, `AnalyticsRefreshRun` | Hourly / `ROLLING_WINDOW` (7d/30d) / `60m` | Incl: All active registered sources (`MOD-01`–`MOD-17`). Excl: Intentionally paused sources under maintenance window. | Self-audited `100%` / Data Governance Officer / `Tier 2` / `v1.0` | Composite score always accompanied by per-module breakdown so one failing source cannot hide behind a high average. |

### 15.2 KPI Lifecycle Governance & Reproducibility

Every KPI in `KPIRegistry` follows a controlled, audited lifecycle:
1. **Creation (`DRAFT`):** `RL-N04` (Data Analyst) or domain owner drafts `KPIRegistry` metadata and `KPIVersion` formula.
2. **Technical & Governance Review (`IN_REVIEW`):** `RL-N03` validates SQL/computational determinism and `RL-N12` (Data Governance Officer) verifies privacy classification, period alignment, and non-duplication.
3. **Formal Approval (`APPROVED` → `ACTIVE`):** Domain Owner and `RL-N12` record `KPIApproval`; only `ACTIVE` KPIs may appear on official dashboards.
4. **Controlled Version Update (`SUPERSEDED`):** Any change to numerator, denominator, inclusion, or exclusion creates `version + 1` with `effective_from` date; historical `KPIResult` rows retain their original `kpi_version_id` so prior-year reports remain reproducible.
5. **Retirement (`RETIRED`):** Obsolete KPIs transition to `RETIRED` (read-only historical archive) without deleting historical results.

```mermaid
stateDiagram-v2
    [*] --> DRAFT: Analyst Creates KPI
    DRAFT --> IN_REVIEW: Submit Formula & Metadata
    IN_REVIEW --> DRAFT: Changes Requested
    IN_REVIEW --> APPROVED: Governance & Owner Sign-Off
    APPROVED --> ACTIVE: Activate on Effective Date
    ACTIVE --> IN_REVIEW: Propose New Version (v+1)
    ACTIVE --> RETIRED: Formal Decommission
    RETIRED --> [*]
```

## 16. Functional Requirements

The following `100` testable functional requirements (`FR-ANL-001`–`FR-ANL-100`) govern `MOD-18`.

### Category A — Central Analytics Architecture & Source Registry (`FR-ANL-001`–`FR-ANL-012`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-001` | The system shall maintain a centralized `AnalyticsDataSource` registry cataloging all authorized upstream feeds (`MOD-01`–`MOD-17`) with owner, classification, refresh cadence, and contract status. | Must |
| `FR-ANL-002` | The system shall enforce read-only extraction contracts and reject any pipeline configuration attempting write operations against operational module schemas. | Must |
| `FR-ANL-003` | The system shall register versioned `DataSourceSchema` definitions (columns, data types, nullability, allowed enums, privacy tags) for every data source. | Must |
| `FR-ANL-004` | The system shall execute scheduled batch ingestion jobs (`DataIngestionJob`) with configurable cron expressions and timezone (`Asia/Kolkata` display, UTC storage). | Must |
| `FR-ANL-005` | The system shall support incremental watermark-based extraction (`updated_at` / monotonic sequence cursor) to minimize upstream read load. | Must |
| `FR-ANL-006` | The system shall support event-driven micro-batch ingestion for high-velocity operational feeds (`MOD-02`, `MOD-04` publication, `MOD-08` org changes, `MOD-12`, `MOD-13`). | Should |
| `FR-ANL-007` | The system shall guarantee idempotent ingestion runs (`DataIngestionRun`) using deterministic batch keys so retries never produce duplicate analytical facts. | Must |
| `FR-ANL-008` | The system shall provide controlled historical backfill execution bound to explicit date/period ranges without corrupting current-period snapshots. | Should |
| `FR-ANL-009` | The system shall persist read-optimized dimensional star-schema tables (`AnalyticsDataMart`, `AnalyticsDimension`, `AnalyticsFactDefinition`) in the isolated `analytics` schema. | Must |
| `FR-ANL-010` | The system shall track `AnalyticsRefreshSchedule` and `AnalyticsRefreshRun` status, start/end timestamps, row counts, and freshness lag per mart. | Must |
| `FR-ANL-011` | The system shall provide automated failed-ingestion recovery with exponential backoff, dead-letter quarantine, and manual replay after root-cause remediation. | Must |
| `FR-ANL-012` | The system shall isolate analytical failures so ingestion, transformation, or query errors never block or degrade transactional operations in `MOD-01`–`MOD-17`. | Must |

### Category B — Data Governance, Quality & Lineage (`FR-ANL-013`–`FR-ANL-026`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-013` | The system shall enforce mandatory `DataClassification` tagging (`Tier 1`–`Tier 4`) on every source, dataset, mart, KPI, and report using high-water-mark inheritance. | Must |
| `FR-ANL-014` | The system shall maintain an automated data dictionary exposing dataset descriptions, column definitions, units, owners, and privacy classifications to authorized roles. | Should |
| `FR-ANL-015` | The system shall validate incoming batch schemas against registered `DataSourceSchema` versions before transformation, blocking breaking schema drift. | Must |
| `FR-ANL-016` | The system shall execute configurable `DataQualityRule` checks (completeness, range, referential integrity, uniqueness, freshness, control-total parity) during every pipeline run. | Must |
| `FR-ANL-017` | The system shall record per-run `DataQualityResult` metrics (records checked, passed, failed, score) and compute composite source quality health (`KPI-DQ-001`). | Must |
| `FR-ANL-018` | The system shall route failed records to an isolated quarantine store and automatically open a `DataQualityIssue` linked to the owning module and `RL-N12`. | Must |
| `FR-ANL-019` | The system shall detect cross-module data conflicts (e.g., `MOD-03` vs `MOD-05` or `MOD-08` orphans) and log `CROSS_SOURCE_CONFLICT` issues without silently altering source data. | Must |
| `FR-ANL-020` | The system shall explicitly represent missing, unmarked, or disputed source values (e.g., `MOD-06` attendance) using dedicated state flags rather than imputing synthetic zeros. | Must |
| `FR-ANL-021` | The system shall perform automated control-total reconciliation against upstream manifests (`MOD-05` `NUMERIC(14,2)` sums, `MOD-04` batch counts) before promoting marts. | Must |
| `FR-ANL-022` | The system shall record `DataLineageRecord` edges for every ingestion run, transformation step, mart load, KPI computation, and report execution. | Must |
| `FR-ANL-023` | The system shall support upstream root-cause tracing (report/KPI → source fields) and downstream impact analysis (source field → affected KPIs/dashboards). | Must |
| `FR-ANL-024` | The system shall version every `DataTransformation` definition and store transformation execution hashes for audit reproducibility. | Must |
| `FR-ANL-025` | The system shall enforce `DataRetentionPolicy` rules for staging purge, quarantine expiry, and longitudinal analytical snapshot archival. | Must |
| `FR-ANL-026` | The system shall track `DataQualityIssue` lifecycle transitions (`OPEN` → `ACKNOWLEDGED` → `REMEDIATED_UPSTREAM` → `VERIFIED_CLOSED`) with full audit logs. | Should |

### Category C — KPI Registry & Computation Engine (`FR-ANL-027`–`FR-ANL-036`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-027` | The system shall maintain a centralized `KPIRegistry` storing unique KPI IDs, descriptions, owners, source mappings, reporting period types, and limitations. | Must |
| `FR-ANL-028` | The system shall enforce versioned `KPIVersion` and `KPICalculationDefinition` records capturing exact numerator, denominator, inclusion, and exclusion expressions. | Must |
| `FR-ANL-029` | The system shall require formal `KPIApproval` by both the domain Data Owner and `RL-N12` before a KPI version transitions to `ACTIVE`. | Must |
| `FR-ANL-030` | The system shall prevent incompatible period-type blending (e.g., `FINANCIAL_YEAR` vs `ACADEMIC_YEAR`) unless an explicit approved calendar-alignment rule is defined. | Must |
| `FR-ANL-031` | The system shall compute and persist immutable `KPIResult` snapshots linked to `kpi_version_id`, `analytical_period_id`, `org_unit_id`, and `refresh_run_id`. | Must |
| `FR-ANL-032` | The system shall preserve historical metric reproducibility by returning prior-period results under their original `KPIVersion` unless an explicit restated view is requested and labeled. | Must |
| `FR-ANL-033` | The system shall support safe division-by-zero handling (`NULL` / `NOT_APPLICABLE` with denominator-zero flag) rather than throwing uncaught errors or emitting `0%`. | Must |
| `FR-ANL-034` | The system shall attach `data_freshness_status`, `dq_coverage_pct`, and `verification_tier` metadata to every computed `KPIResult`. | Must |
| `FR-ANL-035` | The system shall evaluate configurable `AnalyticsAlertDefinition` thresholds against new `KPIResult` values and emit `AnalyticsAlertEvent` notifications to `MOD-13`. | Should |
| `FR-ANL-036` | The system shall support controlled KPI retirement (`RETIRED`) that removes KPIs from active executive widgets while preserving historical queryability. | Must |

### Category D — Domain Analytics Coverage (`FR-ANL-037`–`FR-ANL-066`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-037` | **Executive Analytics:** Aggregate institution-wide KPIs across all 16 operational domains into a coherent executive summary with period-over-period comparisons and freshness badges. | Must |
| `FR-ANL-038` | **Academic Analytics (`MOD-03`):** Compute institution, faculty, department, and programme enrollment trends across `ACADEMIC_YEAR` and `SEMESTER` dimensions. | Must |
| `FR-ANL-039` | **Academic Analytics (`MOD-03`):** Compute semester progression, subject-wise performance, grade distributions, active backlog rates, on-time completion, and academic risk cohorts. | Must |
| `FR-ANL-040` | **Academic Analytics (`MOD-03`):** Apply small-cohort suppression (`k >= 5`) on programme/subject/risk breakdowns so individual students cannot be identified. | Must |
| `FR-ANL-041` | **Admission Analytics (`MOD-02`):** Compute deduplicated application trends, programme demand ratios, multi-cycle comparisons, and department-level intake summaries. | Must |
| `FR-ANL-042` | **Admission Analytics (`MOD-02`):** Compute stage-wise conversion funnels (applied → verified → offered → accepted → enrolled) excluding drafts and pre-offer withdrawals from denominators. | Must |
| `FR-ANL-043` | **Admission Analytics (`MOD-02`):** Compute document verification turnaround distributions and backlog counts by pathway and department. | Should |
| `FR-ANL-044` | **Examination Analytics (`MOD-04`):** Compute exam participation, pass/fail/absent distributions, subject/programme trends, and multi-cycle comparisons strictly from `PUBLISHED` batches. | Must |
| `FR-ANL-045` | **Examination Analytics (`MOD-04`):** Compute result publication turnaround timelines and revaluation volume/outcome statistics without mutating `MOD-04` marks. | Must |
| `FR-ANL-046` | **Financial Analytics (`MOD-05`):** Compute `NUMERIC(14,2)` fee collection summaries, outstanding aging buckets, payment-status distributions, and revenue category roll-ups by `FINANCIAL_YEAR`. | Must |
| `FR-ANL-047` | **Financial Analytics (`MOD-05`):** Compute refund statistics and scholarship financial references while restricting access strictly to `RL-N01`, `RL-N02`, `RL-N08`, and `RL-N13`. | Must |
| `FR-ANL-048` | **Attendance Analytics (`MOD-06`):** Compute institution, department, programme, semester, and subject attendance trends, distributions, and low-attendance risk indicators. | Must |
| `FR-ANL-049` | **Attendance Analytics (`MOD-06`):** Surface attendance data-quality coverage (`recorded_pct`, `unmarked_pct`, `disputed_pct`) alongside every attendance KPI. | Must |
| `FR-ANL-050` | **Faculty & Department Analytics (`MOD-07`, `MOD-08`):** Compute faculty/department operational summaries, programme comparisons, resource utilization, and aggregate teaching workload references. | Must |
| `FR-ANL-051` | **Faculty & Department Analytics (`MOD-07`, `MOD-08`):** Prohibit simplistic single-score punitive faculty leaderboards or individual performance rankings (`BR-ANL-015`). | Must |
| `FR-ANL-052` | **Student Welfare Analytics (`MOD-09`):** Compute scholarship application trends, approval status pipelines, turnaround times, welfare participation, and support-service utilization. | Must |
| `FR-ANL-053` | **Student Welfare Analytics (`MOD-09`):** Enforce strict `k >= 10` suppression and zero identifiable student welfare fields across all general dashboards and APIs. | Must |
| `FR-ANL-054` | **Hostel & Campus Analytics (`MOD-10`):** Compute hostel occupancy, room/bed utilization, vacancy breakdowns (available vs maintenance-locked), and campus facility utilization. | Must |
| `FR-ANL-055` | **Hostel & Campus Analytics (`MOD-10`):** Compute campus/hostel maintenance request trends, category volumes, and SLA resolution performance. | Should |
| `FR-ANL-056` | **Library Analytics (`MOD-11`):** Compute book circulation trends, catalogue utilization, borrowing/return rates, resource demand, and department/branch service performance. | Must |
| `FR-ANL-057` | **Library Analytics (`MOD-11`):** Exclude individual borrower identifiers and personal reading histories from all `MOD-18` marts and APIs. | Must |
| `FR-ANL-058` | **Help Desk Analytics (`MOD-12`):** Compute ticket volumes, category/department trends, exact net SLA performance (excluding student-wait pauses), reopen rates, escalations, and aggregate CSAT (`k >= 10`). | Must |
| `FR-ANL-059` | **Communication Analytics (`MOD-13`):** Compute notification volume, channel delivery success/failure rates, bounce classifications, and dispatch latency without individual message tracking. | Must |
| `FR-ANL-060` | **Events & Opportunities Analytics (`MOD-14`):** Compute event participation, opportunity registrations, category trends, lifecycle completion, and `k >= 10` aggregate feedback. | Should |
| `FR-ANL-061` | **Research & Innovation Analytics (`MOD-15`):** Compute research project counts/statuses, funding references, publication trends, collaborations, incubation activity, and milestone completion. | Must |
| `FR-ANL-062` | **Research & Innovation Analytics (`MOD-15`):** Exclude `CONFIDENTIAL` invention disclosures/unpublished proposals and segregate `VERIFIED`, `UNVERIFIED`, and `RETRACTED` outputs. | Must |
| `FR-ANL-063` | **Alumni & Placement Analytics (`MOD-16`):** Compute alumni registration/engagement, mentorship activity, employer participation, placement/internship pipelines, and department placement trends. | Must |
| `FR-ANL-064` | **Alumni & Placement Analytics (`MOD-16`):** Strictly segregate `INSTITUTIONALLY_VERIFIED` placement outcomes from `SELF_REPORTED` claims across all KPIs and exports. | Must |
| `FR-ANL-065` | **Governance & Compliance Analytics (`MOD-17`):** Compute policy review currency, committee activity/quorum, pending approvals, resolution implementation, compliance status, overdue obligations, and approval cycle times. | Must |
| `FR-ANL-066` | **Governance & Compliance Analytics (`MOD-17`):** Enforce `MOD-17` confidentiality classifications so restricted compliance/governance metrics are hidden from unauthorized roles. | Must |

### Category E — Dashboards, Reporting, Exports & APIs (`FR-ANL-067`–`FR-ANL-084`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-067` | The system shall maintain declarative `DashboardDefinition` and `DashboardWidgetDefinition` metadata binding widgets strictly to approved `KPIRegistry` and `AnalyticsDataMart` contracts. | Must |
| `FR-ANL-068` | The system shall enforce `DashboardAccessPolicy` evaluating role, `org_unit_id` scope, and dataset classification on every dashboard data request. | Must |
| `FR-ANL-069` | The system shall support multi-dimensional filtering (period, faculty, department, programme, campus, verification tier) validated against each dashboard's allowed filter whitelist. | Must |
| `FR-ANL-070` | The system shall enforce explicit drill-down depth limits (stopping at aggregate cohort level; never drilling into raw personal records). | Must |
| `FR-ANL-071` | The system shall define deterministic empty-data behavior (`NO_DATA_FOR_FILTER` vs `SUPPRESSED_SMALL_COHORT`) so users never confuse suppressed cohorts with zero counts. | Must |
| `FR-ANL-072` | The system shall surface explicit stale-data indicators (`is_stale = true`, `last_refreshed_at`, `sla_breach_minutes`) whenever a dashboard's underlying mart exceeds its freshness SLA. | Must |
| `FR-ANL-073` | The system shall support parameterized `ReportDefinition` templates for executive, departmental, domain, and statutory reference packs (e.g., AISHE, NIRF, NAAC/IQAC data sheets). | Must |
| `FR-ANL-074` | The system shall execute asynchronous `ReportExecution` jobs persisting immutable output metadata, filter parameters, `KPIVersion` list, and SHA-256 checksums. | Must |
| `FR-ANL-075` | The system shall support `ReportSchedule` recurring generation and dispatch secure notification links (not raw sensitive attachments) via `MOD-13` (`ReportDistributionReference`). | Should |
| `FR-ANL-076` | The system shall govern all analytical data exports (CSV, JSON, XLSX, PDF data packs) through `AnalyticsExportRequest` with role checks, row limits, and approval gates for `Tier 3`/`Tier 4` data. | Must |
| `FR-ANL-077` | The system shall stamp every exported file with metadata headers/footers: report ID, `KPIVersion`, period, generation timestamp, requester role, classification tier, and `SYNTHETIC` / `CONFIDENTIAL` watermark. | Must |
| `FR-ANL-078` | The system shall expose versioned REST APIs (`/api/v1/analytics/*`) supporting pagination, sorting, date/period filtering, and RFC 9457 (`SRC-ANL-006`) problem details. | Must |
| `FR-ANL-079` | The system shall enforce per-request query complexity limits, maximum page sizes, execution timeouts, and rate limits to prevent analytical resource exhaustion. | Must |
| `FR-ANL-080` | The system shall support `AnalyticalAggregation` pre-computed roll-ups for high-frequency executive and departmental queries to meet dashboard latency targets. | Should |
| `FR-ANL-081` | The system shall allow `RL-N04` (Data Analyst) to run governed, read-only parameterized queries against approved marts with mandatory privacy filters injected by the query engine. | Should |
| `FR-ANL-082` | The system shall maintain `AnalyticsQueryLog` capturing requester ID, role, endpoint, normalized filter hash, execution time, row count, and suppression trigger count. | Must |
| `FR-ANL-083` | The system shall provide comparison endpoints supporting side-by-side period comparisons (`YoY`, `Semester-over-Semester`) only across compatible `KPIVersion` and `period_type` values. | Should |
| `FR-ANL-084` | The system shall expose read-only approved aggregate views to `SUB-AI-01` (AI/RAG Subsystem) through the same privacy, RBAC, and suppression layer as human users. | Should |

### Category F — Security, Privacy, Monitoring & Audit (`FR-ANL-085`–`FR-ANL-100`)

| ID | Requirement Statement | Priority |
| :--- | :--- | :--- |
| `FR-ANL-085` | The system shall authenticate all requests via `MOD-01`/`MOD-19` tokens and deny anonymous access to all `Tier 2`–`Tier 4` analytical endpoints. | Must |
| `FR-ANL-086` | The system shall enforce Row-Level Security (RLS) automatically binding department/faculty viewers (`RL-N05`–`RL-N07`) to their authorized `org_unit_id` subtree. | Must |
| `FR-ANL-087` | The system shall enforce Column-Level Security (CLS) and dynamic masking so restricted columns (financial sub-ledgers, welfare breakdowns, confidential governance counts) are omitted for unauthorized roles. | Must |
| `FR-ANL-088` | The system shall enforce configurable k-anonymity suppression (`k >= 5` default; `k >= 10` for welfare, help-desk CSAT, and event feedback) plus complementary cell suppression on cross-tabs. | Must |
| `FR-ANL-089` | The system shall detect and throttle repeated overlapping filter queries indicative of query-differencing/re-identification attacks and emit a security alert to `MOD-19`. | Must |
| `FR-ANL-090` | The system shall prevent IDOR (OWASP API1:2023, `SRC-ANL-005`) on all report, export, dashboard, and lineage IDs by validating actor ownership and scope on every lookup. | Must |
| `FR-ANL-091` | The system shall strip all direct PII (names, emails, phone numbers, addresses, bank accounts, govt/ABC IDs) during staging before data enters analytical marts. | Must |
| `FR-ANL-092` | The system shall encrypt analytical data in transit (TLS 1.3) and at rest (database/backup encryption) and enforce strict access controls on analytical backups. | Must |
| `FR-ANL-093` | The system shall emit immutable `AnalyticsAuditReference` events to `MOD-19` for KPI changes, source schema changes, unauthorized access attempts, exports, and privacy-suppression overrides (which are prohibited). | Must |
| `FR-ANL-094` | The system shall monitor ingestion success rates, pipeline durations, freshness lag, DQ failure counts, KPI errors, query latency (`p95`/`p99`), and export volumes. | Must |
| `FR-ANL-095` | The system shall classify pipeline and serving failures by severity (`SEV-1` privacy/financial mismatch, `SEV-2` mart/SLA failure, `SEV-3` single-widget degradation) with automated alerting. | Must |
| `FR-ANL-096` | The system shall fail closed (returning `403` or `503` with zero data) if the privacy-suppression or RLS middleware fails to initialize. | Must |
| `FR-ANL-097` | The system shall support zero-downtime blue/green or atomic-swap mart refreshes so dashboard users never observe half-loaded aggregates. | Must |
| `FR-ANL-098` | The system shall validate all API query parameters against strict allowlists (period IDs, org unit IDs, metric IDs, sort fields) to prevent SQL injection and arbitrary column probing. | Must |
| `FR-ANL-099` | The system shall provide `RL-N13` (Internal Auditor) read-only access to `AnalyticsQueryLog`, `DataLineageRecord`, `KPIApproval`, and `AnalyticsExportRequest` histories. | Must |
| `FR-ANL-100` | The system shall enforce Segregation of Duties (`SoD-ANL-01`–`05`) preventing any single actor from both authoring/modifying a KPI formula and self-approving it, or bypassing privacy masks via system admin privileges. | Must |

## 17. Business Rules

| Rule ID | Rule Name | Formal Rule Specification |
| :--- | :--- | :--- |
| `BR-ANL-001` | **Zero Operational Mutation** | `MOD-18` services shall operate with read-only permissions on upstream interfaces and shall never insert, update, or delete records in `MOD-01`–`MOD-17`. |
| `BR-ANL-002` | **Authoritative Ownership Precedence** | When cross-module values conflict, the registered authoritative module (`MOD-08` for org hierarchy, `MOD-03` for enrollment, `MOD-04` for results, `MOD-05` for finance) governs canonical dimensions while the discrepancy is logged as a `DataQualityIssue`. |
| `BR-ANL-003` | **Idempotent Ingestion Guarantee** | Every `DataIngestionRun` must carry a deterministic `idempotency_key`; re-executing the same batch shall produce identical mart state with zero duplicate fact rows. |
| `BR-ANL-004` | **Atomic Mart Promotion** | Staging data shall only be promoted to live analytical marts after passing schema validation, critical DQ rules, and control-total reconciliation; partial batches are rolled back. |
| `BR-ANL-005` | **Financial Parity Gate** | `MOD-05` financial marts shall not promote if `ABS(analytics_sum - source_control_sum) > 0.00` in `NUMERIC(14,2)` precision. |
| `BR-ANL-006` | **Published-Only Exam Results** | Official examination KPIs (`KPI-EXAM-002`) shall include only `PUBLISHED` result batches from `MOD-04`; `PROVISIONAL` or `WITHHELD` batches are strictly excluded. |
| `BR-ANL-007` | **Immutable KPI Versioning** | Modifying a KPI's formula, numerator, denominator, or filter criteria shall create a new `KPIVersion`; historical `KPIResult` snapshots remain bound to their original version. |
| `BR-ANL-008` | **Period-Type Compatibility** | KPIs and comparisons shall not blend incompatible `AnalyticalPeriod.period_type` values (`ACADEMIC_YEAR` vs `FINANCIAL_YEAR` vs `ADMISSION_CYCLE`) without an approved calendar-bridge definition. |
| `BR-ANL-009` | **Admission Deduplication Rule** | Admission demand and conversion KPIs shall deduplicate multiple drafts/attempts per `(cycle_id, applicant_hash, programme_id)` and exclude pre-offer withdrawals from offer-conversion denominators. |
| `BR-ANL-010` | **Three-State Attendance Integrity** | Missing (`UNMARKED`) or `DISPUTED` attendance sessions from `MOD-06` shall never be imputed as `PRESENT` or `ABSENT`; they must be reported explicitly as data-quality coverage. |
| `BR-ANL-011` | **Verified vs. Self-Reported Segregation** | Research outputs (`MOD-15`) and placement outcomes (`MOD-16`) shall strictly separate `INSTITUTIONALLY_VERIFIED` records from `SELF_REPORTED`, `UNVERIFIED`, and `RETRACTED` records. |
| `BR-ANL-012` | **Zero Raw PII in Marts** | Direct personal identifiers (names, contact numbers, emails, addresses, bank details, govt/ABC IDs) shall be stripped at ingestion; only irreversible salted hashes may exist for deduplication. |
| `BR-ANL-013` | **High-Water-Mark Classification** | Any derived mart, KPI, dashboard, or export inherits the highest `DataClassification` tier among all its upstream source fields. |
| `BR-ANL-014` | **K-Anonymity & Complementary Suppression** | Cohort cells with `0 < distinct_count < k` (`k = 5` default; `k = 10` for welfare, help-desk CSAT, and event feedback) shall be suppressed as `SUPPRESSED`, together with complementary cell suppression where totals could reveal the suppressed cell. |
| `BR-ANL-015` | **Anti-Punitive Faculty Analytics** | `MOD-18` shall not compute or expose single-number punitive faculty rankings or individual instructor leaderboards from `MOD-06`/`MOD-07` data. |
| `BR-ANL-016` | **Zero Individual Reading/Behavior Tracking** | Library (`MOD-11`) and Communication (`MOD-13`) marts shall prohibit individual borrowing histories and per-user message-open tracking. |
| `BR-ANL-017` | **Strict Department RLS Isolation** | Department-scoped roles (`RL-N05`, `RL-N06`, `RL-N07`) shall automatically filter to their assigned `org_unit_id` subtree; attempts to request sibling unit IDs return `403 Forbidden`. |
| `BR-ANL-018` | **Confidential Governance & IP Exclusion** | `MOD-15` confidential invention disclosures and `MOD-17` `RESTRICTED` governance items shall be excluded from general marts and exposed only as authorized count-level indicators to cleared roles. |
| `BR-ANL-019` | **Controlled Drill-Down Ceiling** | Dashboard and API drill-downs shall terminate at aggregated cohort grain (e.g., course/programme/department); raw individual rows are never served by `MOD-18`. |
| `BR-ANL-020` | **Approval-Gated Sensitive Exports** | Exporting `Tier 3` or `Tier 4` analytical datasets requires an approved `AnalyticsExportRequest`, watermark stamping, row caps, and `MOD-19` audit logging. |
| `BR-ANL-021` | **Safe Zero-Denominator Handling** | When a KPI denominator equals `0`, the engine shall store `value = NULL` and `status = ZERO_DENOMINATOR` rather than `0` or an unhandled exception. |
| `BR-ANL-022` | **Stale Data Transparency** | Any mart whose last successful refresh exceeds `freshness_sla_minutes` shall be served with `is_stale = true` and `last_refreshed_at` rather than silently presenting outdated metrics as current. |
| `BR-ANL-023` | **Fail-Closed Privacy Enforcement** | If RBAC, RLS, CLS, or k-anonymity evaluation fails due to configuration or runtime error, the API shall return `503`/`403` with zero payload rather than failing open. |
| `BR-ANL-024` | **Query Differencing Guard** | Repeated overlapping aggregate queries from the same actor within a rolling window that vary by narrow filter deltas shall be rate-limited, blocked, and reported to `MOD-19`. |
| `BR-ANL-025` | **Mandatory Dual-Approval KPI Activation** | No `KPIVersion` may become `ACTIVE` without recorded approvals from both the domain Data Owner and `RL-N12` (Data Governance Officer) (`SoD-ANL-01`). |

## 18. User Roles and Permission Matrix

### 18.1 Role Definitions & Scope (`14` Roles)

| Role ID | Role Name | Data Scope | Dashboard Access | Report Access | Drill-Down Permission | Export Permission | KPI Mgmt | Data-Source Mgmt | Admin Actions | Restricted Operations |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `RL-N01` | **Institutional Executive Viewer** | Institution-wide (Aggregated) | Executive + all domain summary dashboards | Executive & statutory summary reports | Faculty → Dept → Programme (aggregated only) | Approved PDF/CSV executive summaries | Read catalogue | None | None | Zero raw PII; no KPI/source edits; no individual student/faculty drill-down. |
| `RL-N02` | **University Administrator** | Institution-wide (Operational Aggregated) | Executive, Admission, Academic, Exam, Hostel, Library, Help Desk, Comms, Events, Governance | Operational & statutory reference reports | Dept → Programme → Course (aggregated) | Controlled CSV/XLSX (`Tier 2–3` with audit) | Propose KPI | Read status | Schedule institutional reports | No financial ledger edits; no raw welfare PII; cannot self-approve KPIs. |
| `RL-N03` | **Central Analytics Administrator** | Platform metadata & marts (pseudonymized) | Data Quality + Refresh Monitoring + technical preview | Pipeline & DQ operational reports | Technical mart grain (pseudonymized) | Metadata/DQ logs only | Draft/configure calculation SQL | Register sources, manage jobs & schemas | Replay failed jobs, manage schedules & alerts | Cannot approve own KPIs (`SoD-ANL-01`); cannot disable privacy masks (`SoD-ANL-04`). |
| `RL-N04` | **Data Analyst** | Approved analytical marts (scoped) | Assigned domain & DQ dashboards | Ad-hoc parameterized reports | Cohort grain (`k >= 5`/`10` enforced) | Governed request (`RL-N12` approval for `Tier 3+`) | Draft KPI proposals & formulas | Read dictionary & lineage | None | Cannot promote marts, approve KPIs, or bypass RLS/k-anonymity. |
| `RL-N05` | **Department Head** | Assigned `org_unit_id` (RLS) | Department, Academic, Exam, Attendance, Help Desk, Placement (own dept) | Own department review reports | Dept → Programme → Subject (aggregated) | Own dept `Tier 2–3` summary reports | Read catalogue | None | Schedule dept reports | Zero cross-department visibility; zero raw welfare/finance PII. |
| `RL-N06` | **Department Analytics Viewer** | Assigned `org_unit_id` (RLS) | Department, Academic, Attendance, Library (own dept) | Own department read-only reports | Programme → Subject (aggregated) | None (or watermarked PDF summary only) | Read catalogue | None | None | No cross-department access; no bulk exports; no admin actions. |
| `RL-N07` | **Faculty Analytics Viewer** | Assigned Faculty subtree (RLS) | Faculty-level Academic, Admission, Exam, Attendance, Research summaries | Faculty-level reports | Faculty → Dept → Programme (aggregated) | Watermarked PDF/CSV faculty summaries | Read catalogue | None | None | No other-faculty access; no punitive individual instructor rankings. |
| `RL-N08` | **Finance Analytics Viewer** | Financial marts (`MOD-05` refs) | Financial + Scholarship Financial Reference dashboards | Financial collection, aging & refund reports | Dept/Programme/Fee-Category (aggregated) | Approval-gated `Tier 4` financial reports | Propose finance KPIs | Read `MOD-05` feed status | None | Read-only; zero payment/ledger mutation; no student bank/UPI details. |
| `RL-N09` | **Placement Analytics Viewer** | Alumni & Placement marts (`MOD-16`) | Alumni & Placement dashboard | Verified placement & internship reports | Dept/Programme/Cycle (`k >= 5` on bands) | Controlled placement summary packs | Propose placement KPIs | Read `MOD-16` feed status | None | Cannot merge unverified into verified KPIs; zero individual salary PII. |
| `RL-N10` | **Research Analytics Viewer** | Research & Innovation marts (`MOD-15`) | Research & Innovation dashboard | Research funding, publication & incubation reports | Faculty/Dept/Verification-Tier | Controlled research summary packs | Propose research KPIs | Read `MOD-15` feed status | None | Zero access to confidential invention disclosures or unpublished drafts. |
| `RL-N11` | **Compliance Analytics Viewer** | Governance & Compliance marts (`MOD-17`) | Governance & Compliance + statutory pack dashboards | Policy, committee & compliance reports | Unit/Obligation-Category (confidentiality-filtered) | Approval-gated compliance packs | Propose governance KPIs | Read `MOD-17` feed status | None | Zero modification of `MOD-17` policies or resolutions. |
| `RL-N12` | **Data Governance Officer** | Metadata, DQ, Lineage, Privacy Policies | Data Quality, Lineage & Governance dashboards | DQ, reconciliation, privacy & audit summary reports | Lineage & quarantine metadata | Governance & DQ reports | Approve/retire KPIs (`SoD-ANL-01`) | Approve schema changes & retention policies | Approve `Tier 3/4` exports; manage suppression rules | Cannot write ingestion/KPI SQL directly (`SoD-ANL-01`). |
| `RL-N13` | **Internal Auditor** | Read-only institution-wide + logs | All dashboards (read-only) + DQ/Lineage | All reports + query/export/approval audit logs | Full lineage & snapshot audit trail (no raw PII) | Audited evidence packs | Read-only | Read-only | None | Strictly read-only; zero write/delete/approve/config capability (`SoD-ANL-03`). |
| `RL-N14` | **System Administrator** | Infrastructure, backups, health metrics | Ops monitoring & pipeline health only | System health & backup logs | None (zero business mart access) | None | None | Infra connectivity only | Backup/restore, service scaling, DB indexing | Zero business-mart querying, zero export approval, zero privacy bypass (`SoD-ANL-05`). |

### 18.2 Segregation of Duties (SoD) Controls

1. **`SoD-ANL-01` (KPI Authoring vs. Approval):** `RL-N03`/`RL-N04` (who author KPI calculation definitions) cannot approve or activate `KPIVersion` records; `RL-N12` + Domain Owner approval is mandatory.
2. **`SoD-ANL-02` (Export Request vs. Sensitive Approval):** No requester may self-approve their own `Tier 3`/`Tier 4` `AnalyticsExportRequest`.
3. **`SoD-ANL-03` (Auditor Independence):** `RL-N13` (Internal Auditor) has strictly read-only permissions and cannot hold `RL-N03`, `RL-N12`, or `RL-N14` roles simultaneously.
4. **`SoD-ANL-04` (Privacy Policy Immutability):** `RL-N03` and `RL-N04` cannot disable k-anonymity suppression or RLS policies; privacy-threshold increases require `RL-N12` + `MOD-19` security review, and decreases below the global floor (`k = 5` / `k = 10`) are prohibited.
5. **`SoD-ANL-05` (Infrastructure vs. Business Data Separation):** `RL-N14` (System Administrator) manages database uptime, backups, and indexing without routine access to `Tier 3`/`Tier 4` analytical marts or export payloads.

## 19. Analytical Data Model

### 19.1 Conceptual ER Diagram

```mermaid
erDiagram
    AnalyticsDataSource ||--o{ DataSourceSchema : "has_versions"
    AnalyticsDataSource ||--o{ DataIngestionJob : "configures"
    DataIngestionJob ||--o{ DataIngestionRun : "executes"
    DataIngestionRun ||--o{ DataQualityResult : "produces"
    DataQualityRule ||--o{ DataQualityResult : "evaluated_by"
    DataQualityResult ||--o{ DataQualityIssue : "raises"
    DataIngestionRun ||--o{ DataLineageRecord : "records"
    AnalyticsDataSource }o--|| DataClassification : "classified_as"
    AnalyticsDataSource }o--|| DataRetentionPolicy : "governed_by"
    AnalyticsDataset ||--o{ DataTransformation : "built_by"
    AnalyticsDataMart ||--o{ AnalyticsFactDefinition : "contains"
    AnalyticsDataMart ||--o{ AnalyticsDimension : "links"
    AnalyticsRefreshSchedule ||--o{ AnalyticsRefreshRun : "triggers"
    AnalyticsDataMart ||--o{ AnalyticsRefreshSchedule : "refreshed_by"
    KPIRegistry ||--o{ KPIVersion : "versions"
    KPIVersion ||--|| KPICalculationDefinition : "defined_by"
    KPIVersion ||--o{ KPIApproval : "approved_by"
    KPIVersion ||--o{ KPIResult : "computes"
    AnalyticalPeriod ||--o{ KPIResult : "scoped_to"
    KPIResult ||--o{ AnalyticsAlertEvent : "triggers"
    AnalyticsAlertDefinition ||--o{ AnalyticsAlertEvent : "defines"
    DashboardDefinition ||--o{ DashboardWidgetDefinition : "contains"
    DashboardDefinition ||--o{ DashboardAccessPolicy : "secured_by"
    KPIVersion ||--o{ DashboardWidgetDefinition : "displayed_in"
    ReportDefinition ||--o{ ReportExecution : "runs"
    ReportDefinition ||--o{ ReportSchedule : "scheduled_by"
    ReportExecution ||--o{ ReportDistributionReference : "distributed_via"
    ReportExecution ||--o{ AnalyticsExportRequest : "exported_via"
```

### 19.2 Dimensional Star-Schema Examples

`MOD-18` organizes curated analytical tables into conformed star schemas inside the `analytics` PostgreSQL schema:

| Data Mart | Central Fact Table(s) | Conformed & Local Dimensions | Grain |
| :--- | :--- | :--- | :--- |
| **Academic & Exam Mart** | `fact_academic_enrollment`, `fact_exam_outcomes` | `dim_org_unit` (SCD2), `dim_programme` (SCD2), `dim_course`, `dim_academic_period`, `dim_grade_band` | One row per `(period, org_unit, programme, course, cohort_bucket)` (aggregated) or pseudonymized cohort grain |
| **Financial Reference Mart** | `fact_fee_collection_summary`, `fact_refund_summary` | `dim_financial_period`, `dim_org_unit` (SCD2), `dim_programme`, `dim_fee_category`, `dim_aging_bucket` | One row per `(financial_year, month, org_unit, programme, fee_category, status)` |
| **Research & Placement Mart** | `fact_research_output`, `fact_placement_outcomes` | `dim_academic_period`, `dim_financial_period`, `dim_org_unit` (SCD2), `dim_programme`, `dim_verification_tier` | One row per `(period, org_unit, programme, verification_tier, output_category)` |
| **Campus & Support Mart** | `fact_hostel_occupancy`, `fact_helpdesk_sla`, `fact_library_circulation` | `dim_calendar_date`, `dim_org_unit` (SCD2), `dim_campus_facility`, `dim_ticket_category`, `dim_sla_tier` | One row per `(date/month, facility/org_unit, category, sla_status)` |

### 19.3 SCD, Snapshot, Indexing, Partitioning & Retention Strategy

- **Slowly Changing Dimensions (SCD):**
  - **SCD Type 2 (Full Versioned History):** Applied to `dim_org_unit` (`MOD-08` department mergers/renames), `dim_programme` (`MOD-03`), and `dim_fee_category` (`MOD-05`) using `valid_from`, `valid_to`, and `is_current` so historical KPIs reflect the institutional structure in force at that time.
  - **SCD Type 1 (In-Place Overwrite):** Applied to typo corrections on non-structural descriptive labels.
  - **SCD Type 3 (Prior Value Column):** Optional for tracking immediate previous accreditation/ranking cycle codes alongside current values.
- **Historical Snapshots:** End-of-semester, end-of-academic-year, end-of-admission-cycle, and end-of-financial-year frozen snapshots are persisted in `DimensionCohortSnapshot` and `KPIResult` (`is_frozen_snapshot = true`) to guarantee exact regulatory and executive reproducibility.
- **Indexing Considerations:** Composite B-Tree indexes on `(analytical_period_id, org_unit_id, kpi_version_id)` for `KPIResult`, `(mart_id, period_key, org_unit_id)` for fact tables, and BRIN indexes on append-only timestamp columns (`executed_at`, `queried_at`) in PostgreSQL (standard B-Tree fallback in SQLite local parity).
- **Partitioning Considerations:** Range partitioning by `analytical_period_id` / calendar year on high-volume fact tables (`fact_attendance_summary`, `fact_notification_metrics`, `AnalyticsQueryLog`) in PostgreSQL once row counts exceed `5M` per table; unpartitioned logical tables in SQLite local prototype.
- **Retention & Archival:** Staging tables (`30` days), resolved quarantine rows (`90` days), `AnalyticsQueryLog` (`3` years hot + `4` years cold archive), `KPIResult` & frozen institutional snapshots (`10` years).

## 20. Entity Definitions

All `38` conceptual entities reside in the isolated `analytics` schema and **never** duplicate authoritative operational records from `MOD-01`–`MOD-17`.

| # | Entity Name | Purpose | Primary Key | Important Attributes | Relationships | Constraints | Data Class | Lifecycle Status | Audit Req |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `AnalyticsDataSource` | Registers each authorized upstream module feed. | `source_id` (UUID) | `module_code`, `source_name`, `contract_status`, `owner_role`, `refresh_mode`, `is_active` | 1:N `DataSourceSchema`, 1:N `DataIngestionJob`, N:1 `DataClassification`, N:1 `DataRetentionPolicy` | Unique `(module_code, source_name)`; read-only flag `true` | `Tier 2` | `REGISTERED`/`ACTIVE`/`PAUSED`/`RETIRED` | Full CRUD audit |
| 2 | `DataSourceSchema` | Versioned schema contract for an upstream source. | `schema_id` (UUID) | `source_id`, `schema_version`, `json_schema_def`, `pii_scrub_rules`, `checksum_sha256` | N:1 `AnalyticsDataSource` | Unique `(source_id, schema_version)`; immutable once `ACTIVE` | `Tier 2` | `DRAFT`/`ACTIVE`/`DEPRECATED` | Schema change audit |
| 3 | `DataIngestionJob` | Configured batch/incremental/event ingestion pipeline. | `job_id` (UUID) | `source_id`, `job_code`, `mode`, `schedule_cron`, `watermark_field`, `max_retries`, `timeout_sec` | N:1 `AnalyticsDataSource`, 1:N `DataIngestionRun` | Unique `job_code`; `max_retries` in `1..5` | `Tier 2` | `ACTIVE`/`PAUSED`/`DISABLED` | Config audit |
| 4 | `DataIngestionRun` | Execution instance of an ingestion job. | `run_id` (UUID) | `job_id`, `idempotency_key`, `watermark_from`, `watermark_to`, `rows_read`, `rows_loaded`, `rows_quarantined`, `started_at`, `ended_at` | N:1 `DataIngestionJob`, 1:N `DataQualityResult`, 1:N `DataLineageRecord` | Unique `idempotency_key`; append-only history | `Tier 2` | `QUEUED`/`RUNNING`/`SUCCEEDED`/`PARTIAL`/`FAILED` | Run audit |
| 5 | `DataTransformation` | Versioned SQL/Python transformation logic building marts. | `transformation_id` (UUID) | `transform_code`, `version`, `target_dataset_id`, `logic_hash`, `owner_role` | N:1 `AnalyticsDataset`, 1:N `DataLineageRecord` | Unique `(transform_code, version)` | `Tier 2` | `DRAFT`/`APPROVED`/`ACTIVE`/`RETIRED` | Change audit |
| 6 | `DataQualityRule` | Declarative ISO 25012 quality check rule. | `dq_rule_id` (UUID) | `rule_code`, `source_id`, `dimension`, `severity`, `rule_expression`, `threshold_pct` | N:1 `AnalyticsDataSource`, 1:N `DataQualityResult` | Unique `rule_code`; `severity` in `CRITICAL`/`MAJOR`/`MINOR` | `Tier 2` | `ACTIVE`/`DISABLED` | Rule audit |
| 7 | `DataQualityResult` | Outcome of evaluating one DQ rule on an ingestion run. | `dq_result_id` (UUID) | `run_id`, `dq_rule_id`, `records_checked`, `records_failed`, `score_pct`, `passed` | N:1 `DataIngestionRun`, N:1 `DataQualityRule`, 1:N `DataQualityIssue` | Immutable post-run; `score_pct` in `[0,100]` | `Tier 2` | `RECORDED` | Immutable log |
| 8 | `DataQualityIssue` | Tracked data defect, schema drift, or cross-source conflict. | `dq_issue_id` (UUID) | `dq_result_id`, `issue_type`, `source_module`, `severity`, `affected_count`, `assigned_owner`, `resolution_note` | N:1 `DataQualityResult` | Cannot close without `resolution_note` | `Tier 2` | `OPEN`/`ACKNOWLEDGED`/`REMEDIATED_UPSTREAM`/`VERIFIED_CLOSED` | State-change audit |
| 9 | `DataLineageRecord` | Directed lineage edge (upstream → job/transform → downstream). | `lineage_id` (UUID) | `run_id`, `upstream_urn`, `downstream_urn`, `transformation_id`, `edge_type`, `recorded_at` | N:1 `DataIngestionRun`, N:1 `DataTransformation` | Append-only; acyclic validation | `Tier 2` | `RECORDED` | Immutable audit |
| 10 | `DataClassification` | Canonical sensitivity tier registry (`Tier 1`–`Tier 4`). | `classification_id` (UUID) | `tier_code`, `tier_rank`, `export_approval_required`, `default_k_threshold` | 1:N `AnalyticsDataSource`, 1:N `AnalyticsDataset` | Unique `tier_code`; `tier_rank` in `1..4` | `Tier 1` | `ACTIVE` | Policy audit |
| 11 | `AnalyticsDataset` | Curated analytical table/view catalog entry. | `dataset_id` (UUID) | `dataset_code`, `mart_id`, `classification_id`, `retention_policy_id`, `schema_json`, `freshness_sla_min` | N:1 `AnalyticsDataMart`, N:1 `DataClassification`, N:1 `DataRetentionPolicy` | Unique `dataset_code`; high-water-mark check | `Tier 2` | `ACTIVE`/`DEPRECATED`/`ARCHIVED` | Catalog audit |
| 12 | `AnalyticsDataMart` | Subject-oriented star-schema container (e.g., Academic, Finance). | `mart_id` (UUID) | `mart_code`, `domain_name`, `owner_role`, `classification_id`, `last_refreshed_at` | 1:N `AnalyticsDataset`, 1:N `AnalyticsFactDefinition`, 1:N `AnalyticsDimension`, 1:N `AnalyticsRefreshSchedule` | Unique `mart_code` | `Tier 2` | `ACTIVE`/`MAINTENANCE`/`RETIRED` | Mart audit |
| 13 | `AnalyticsDimension` | Conformed or local dimension metadata & SCD policy. | `dimension_id` (UUID) | `mart_id`, `dimension_name`, `scd_type`, `authoritative_module`, `natural_key_cols` | N:1 `AnalyticsDataMart` | `scd_type` in `TYPE_1`/`TYPE_2`/`TYPE_3` | `Tier 2` | `ACTIVE`/`DEPRECATED` | Schema audit |
| 14 | `AnalyticsFactDefinition` | Metadata for a fact table's grain, measures, and FKs. | `fact_def_id` (UUID) | `mart_id`, `fact_table_name`, `grain_description`, `measure_specs`, `partition_key` | N:1 `AnalyticsDataMart` | Unique `(mart_id, fact_table_name)` | `Tier 2` | `ACTIVE`/`DEPRECATED` | Schema audit |
| 15 | `AnalyticsRefreshSchedule` | Cron/event trigger schedule for refreshing a mart. | `schedule_id` (UUID) | `mart_id`, `trigger_type`, `cron_expr`, `freshness_sla_min`, `enabled` | N:1 `AnalyticsDataMart`, 1:N `AnalyticsRefreshRun` | Valid cron if `SCHEDULED` | `Tier 2` | `ACTIVE`/`PAUSED` | Config audit |
| 16 | `AnalyticsRefreshRun` | Execution record of an end-to-end mart refresh. | `refresh_run_id` (UUID) | `schedule_id`, `started_at`, `ended_at`, `status`, `sla_met`, `swap_commit_hash` | N:1 `AnalyticsRefreshSchedule`, 1:N `KPIResult` | Atomic swap status required for `SUCCEEDED` | `Tier 2` | `RUNNING`/`SUCCEEDED`/`FAILED`/`ROLLED_BACK` | Run audit |
| 17 | `KPIRegistry` | Master identity of a canonical institutional KPI. | `kpi_id` (VARCHAR) | `kpi_name`, `domain_code`, `owner_role`, `classification_id`, `upstream_metric_refs`, `limitations` | 1:N `KPIVersion`, N:1 `DataClassification` | Pattern `^KPI-[A-Z]+-\d{3}$` | `Tier 2` | `DRAFT`/`ACTIVE`/`RETIRED` | Lifecycle audit |
| 18 | `KPIVersion` | Immutable versioned definition of a KPI. | `kpi_version_id` (UUID) | `kpi_id`, `version_number`, `effective_from`, `effective_to`, `period_type`, `unit`, `status` | N:1 `KPIRegistry`, 1:1 `KPICalculationDefinition`, 1:N `KPIApproval`, 1:N `KPIResult` | Unique `(kpi_id, version_number)`; immutable once `ACTIVE` | `Tier 2` | `DRAFT`/`IN_REVIEW`/`APPROVED`/`ACTIVE`/`SUPERSEDED`/`RETIRED` | Dual-approval audit |
| 19 | `KPICalculationDefinition` | Formal formula, numerator, denominator, inclusions, exclusions. | `calc_def_id` (UUID) | `kpi_version_id`, `formula_expr`, `numerator_def`, `denominator_def`, `inclusion_rules`, `exclusion_rules`, `zero_denom_policy` | 1:1 `KPIVersion` | Must specify valid source fields & `zero_denom_policy` | `Tier 2` | `LOCKED` (on activation) | Formula audit |
| 20 | `KPIResult` | Computed, persisted KPI value for a period and org slice. | `kpi_result_id` (UUID) | `kpi_version_id`, `period_id`, `org_unit_id`, `verification_tier`, `numerator_val`, `denominator_val`, `computed_val`, `dq_coverage_pct`, `is_suppressed`, `is_frozen_snapshot`, `refresh_run_id` | N:1 `KPIVersion`, N:1 `AnalyticalPeriod`, N:1 `AnalyticsRefreshRun` | Unique `(kpi_version_id, period_id, org_unit_id, verification_tier, is_frozen_snapshot)` | Inherits KPI Tier | `CURRENT`/`FROZEN`/`SUPERSEDED` | Immutable snapshot |
| 21 | `KPIApproval` | Formal governance sign-off record for a `KPIVersion`. | `approval_id` (UUID) | `kpi_version_id`, `approver_id`, `approver_role`, `decision`, `comments`, `decided_at` | N:1 `KPIVersion` | `approver_id != author_id` (`SoD-ANL-01`) | `Tier 2` | `APPROVED`/`REJECTED` | Immutable audit |
| 22 | `DashboardDefinition` | Functional metadata for each institutional/domain dashboard. | `dashboard_id` (UUID) | `dashboard_code`, `title`, `domain_code`, `allowed_filters`, `max_drilldown_level`, `classification_id` | 1:N `DashboardWidgetDefinition`, 1:N `DashboardAccessPolicy` | Unique `dashboard_code`; zero UI styling fields | `Tier 2` | `DRAFT`/`ACTIVE`/`RETIRED` | Config audit |
| 23 | `DashboardWidgetDefinition` | Functional data-contract binding a dashboard slot to a KPI/mart. | `widget_id` (UUID) | `dashboard_id`, `widget_code`, `kpi_version_id`, `dataset_id`, `default_aggregation`, `empty_state_policy` | N:1 `DashboardDefinition`, N:1 `KPIVersion` | Must bind to `ACTIVE` `KPIVersion` or approved dataset | `Tier 2` | `ACTIVE`/`DISABLED` | Config audit |
| 24 | `DashboardAccessPolicy` | RBAC + RLS + CLS + export rule binding roles to a dashboard. | `policy_id` (UUID) | `dashboard_id`, `role_code`, `rls_scope_type`, `allowed_columns`, `export_allowed`, `max_drilldown_override` | N:1 `DashboardDefinition` | Unique `(dashboard_id, role_code)` | `Tier 3` | `ACTIVE`/`REVOKED` | Security audit (`MOD-19`) |
| 25 | `ReportDefinition` | Declarative template for institutional/statutory reports. | `report_def_id` (UUID) | `report_code`, `title`, `report_category`, `kpi_ids`, `parameter_schema`, `output_formats`, `classification_id` | 1:N `ReportExecution`, 1:N `ReportSchedule` | Unique `report_code` | Inherits Max Tier | `DRAFT`/`ACTIVE`/`RETIRED` | Template audit |
| 26 | `ReportExecution` | Executed instance of a report with frozen parameters & hash. | `report_exec_id` (UUID) | `report_def_id`, `requested_by`, `params_json`, `kpi_version_manifest`, `output_format`, `file_sha256`, `row_count`, `status` | N:1 `ReportDefinition`, 1:N `ReportDistributionReference`, 1:N `AnalyticsExportRequest` | Immutable once `COMPLETED` | Inherits Report Tier | `QUEUED`/`RUNNING`/`COMPLETED`/`FAILED`/`EXPIRED` | Execution audit |
| 27 | `ReportSchedule` | Recurring schedule for automated report generation. | `report_sched_id` (UUID) | `report_def_id`, `cron_expr`, `fixed_params_json`, `recipient_roles`, `enabled` | N:1 `ReportDefinition` | Only `ACTIVE` `ReportDefinition` allowed | `Tier 2` | `ACTIVE`/`PAUSED` | Schedule audit |
| 28 | `ReportDistributionReference` | Reference to a `MOD-13` notification delivering a report link. | `dist_ref_id` (UUID) | `report_exec_id`, `mod13_notification_id`, `recipient_role_scope`, `dispatched_at`, `delivery_status` | N:1 `ReportExecution` | Never stores raw recipient emails/phones | `Tier 2` | `DISPATCHED`/`DELIVERED`/`FAILED` | Delivery audit |
| 29 | `AnalyticsQueryLog` | Telemetry and security audit log of analytical API/query calls. | `query_log_id` (UUID) | `actor_id`, `role_code`, `endpoint`, `filter_hash`, `rows_returned`, `suppressed_cells`, `latency_ms`, `status_code`, `queried_at` | Logical ref to `DashboardDefinition` / `KPIRegistry` | Append-only; zero raw PII in params | `Tier 3` | `LOGGED` | Security audit (`MOD-19`) |
| 30 | `AnalyticsAuditReference` | Reference pointer to immutable security/governance events in `MOD-19`. | `audit_ref_id` (UUID) | `mod19_event_id`, `event_type`, `actor_id`, `target_entity_type`, `target_entity_id`, `occurred_at` | Logical ref to `MOD-19` | Append-only; mandatory on security/export/KPI events | `Tier 3` | `RECORDED` | `MOD-19` immutable link |
| 31 | `DataRetentionPolicy` | Lifecycle retention & purge rules per dataset/classification. | `retention_policy_id` (UUID) | `policy_code`, `hot_days`, `archive_days`, `purge_method`, `legal_hold_capable` | 1:N `AnalyticsDataSource`, 1:N `AnalyticsDataset` | `hot_days >= 30`; `archive_days >= hot_days` | `Tier 2` | `ACTIVE`/`SUPERSEDED` | Policy audit |
| 32 | `AnalyticsAlertDefinition` | Threshold/anomaly rule on KPIs, DQ scores, or freshness lag. | `alert_def_id` (UUID) | `alert_code`, `target_type`, `target_id`, `condition_expr`, `severity`, `cooldown_minutes`, `notify_roles` | 1:N `AnalyticsAlertEvent` | Unique `alert_code`; `cooldown_minutes >= 15` | `Tier 2` | `ACTIVE`/`PAUSED` | Config audit |
| 33 | `AnalyticsAlertEvent` | Triggered alert instance forwarded to `MOD-13` / `MOD-19`. | `alert_event_id` (UUID) | `alert_def_id`, `observed_value`, `threshold_value`, `severity`, `mod13_ref_id`, `triggered_at`, `acknowledged_by` | N:1 `AnalyticsAlertDefinition` | Append-only trigger; ack tracks actor | `Tier 2` | `OPEN`/`ACKNOWLEDGED`/`RESOLVED` | Alert audit |
| 34 | `AnalyticalAggregation` | Pre-computed summary roll-up table metadata for fast queries. | `agg_id` (UUID) | `mart_id`, `agg_name`, `grouping_dims`, `refresh_run_id`, `row_count`, `k_applied` | N:1 `AnalyticsDataMart`, N:1 `AnalyticsRefreshRun` | `k_applied >= 5` on cohort roll-ups | Inherits Mart Tier | `CURRENT`/`STALE`/`REBUILDING` | Refresh audit |
| 35 | `AnalyticalPeriod` | Canonical reporting calendar avoiding cross-period mismatch. | `period_id` (UUID) | `period_code`, `period_type`, `start_date`, `end_date`, `is_closed`, `parent_period_id` | 1:N `KPIResult` | `end_date > start_date`; `period_type` enum enforced | `Tier 1` | `OPEN`/`CLOSED`/`LOCKED` | Calendar audit |
| 36 | `AnalyticsExportRequest` | Approval-gated workflow for exporting analytical data files. | `export_req_id` (UUID) | `report_exec_id`, `requester_id`, `requester_role`, `format`, `classification_id`, `justification`, `approver_id`, `watermark_id`, `expires_at` | N:1 `ReportExecution`, N:1 `DataClassification` | `approver_id != requester_id` for `Tier 3+` (`SoD-ANL-02`) | `Tier 3` | `PENDING_APPROVAL`/`APPROVED`/`REJECTED`/`DOWNLOADED`/`EXPIRED` | Export audit (`MOD-19`) |
| 37 | `DimensionCohortSnapshot` | Frozen end-of-cycle cohort dimension snapshot for reproducibility. | `cohort_snap_id` (UUID) | `period_id`, `org_unit_id`, `programme_id`, `cohort_size`, `k_safe_flag`, `snapshot_hash`, `frozen_at` | N:1 `AnalyticalPeriod` | Immutable once `frozen_at` set | `Tier 2` | `FROZEN` | Snapshot audit |
| 38 | `PrivacySuppressionPolicy` | Dataset-level k-anonymity & complementary suppression rules. | `suppression_policy_id` (UUID) | `dataset_id`, `min_k_threshold`, `complementary_suppression_enabled`, `max_query_overlap_ratio`, `approved_by` | 1:1 `AnalyticsDataset` | `min_k_threshold >= 5` (`>= 10` for `MOD-09`/`12`/`14` sensitive feeds) | `Tier 3` | `ACTIVE` | Security audit (`MOD-19`) |

## 21. Data Processing Pipelines

### 21.1 Processing Mode Decision Matrix

| Processing Mode | When Appropriate in `MOD-18` | Target Sources / Workloads |
| :--- | :--- | :--- |
| **Batch Processing** | Large end-of-cycle snapshots, historical backfills, annual statutory packs, full SCD Type 2 org syncs. | `MOD-01`, `MOD-03` semester close, `MOD-05` reconciled ledger, `MOD-08` full sync, `MOD-15`–`MOD-17`. |
| **Scheduled Incremental Processing** | Regular daily/hourly updates using monotonic watermarks to keep marts fresh with minimal OLTP load. | `MOD-02` (hourly in cycle), `MOD-06`, `MOD-07`, `MOD-09`, `MOD-10`, `MOD-11`, `MOD-14`. |
| **Event-Driven Micro-Batch Processing** | High-velocity operational events or milestone state locks requiring near-real-time freshness (`<= 15–60 min`). | `MOD-04` result batch `PUBLISHED`, `MOD-08` org change, `MOD-12` help-desk SLA, `MOD-13` delivery stats. |
| **On-Demand Analytical Queries** | Interactive dashboard filtering, ad-hoc analyst queries, and parameterized report execution strictly against **pre-built marts** (never OLTP tables). | All 16 dashboards and `/api/v1/analytics/*` serving APIs. |

### 21.2 Core Data Pipelines (`13` End-to-End Pipelines)

| Pipeline ID | Pipeline Name | Trigger | Source | Processing Steps | Output | Validation | Error Handling & Retry | Idempotency | Monitoring & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `PL-ANL-01` | **Source Registration** | Admin API (`RL-N03`) | Registry payload | Validate module boundary, owner, classification, retention; register contract. | `AnalyticsDataSource`, `DataSourceSchema` | JSON Schema + owner/tier check | Reject `422` on invalid contract; no auto-retry. | Unique `(module_code, source_name)` | `AnalyticsAuditReference` (`MOD-19`) |
| `PL-ANL-02` | **Schema Validation** | Pre-ingestion hook | Upstream batch payload | Compare payload columns/types/enums against active `DataSourceSchema`. | Validation pass/fail verdict | Strict type & breaking-change check | Halt batch on breaking drift; open `DataQualityIssue`. | Deterministic schema hash | Alert `RL-N03` + `RL-N12`; audit log |
| `PL-ANL-03` | **Initial Ingestion (Backfill)** | Manual approved job | `MOD-01`–`MOD-17` historical export | Chunk by `AnalyticalPeriod`; strip PII; load staging; run DQ & lineage. | Populated staging + initial mart | Period completeness & row-count check | Per-chunk checkpoint; resume from failed chunk (3 retries). | Deterministic `(source, period, chunk)` key | Backfill progress metric + audit |
| `PL-ANL-04` | **Incremental Ingestion** | Cron / Outbox event | Upstream delta since watermark | Fetch delta (`> watermark_to`); scrub PII; stage batch; advance watermark only on commit. | `DataIngestionRun` + staging rows | Watermark monotonicity + schema check | Exponential backoff (3x: 1m, 5m, 15m); dead-letter on fail. | Upsert/replace by `idempotency_key` | Freshness lag + run duration metrics |
| `PL-ANL-05` | **Transformation & SCD Build** | Staging commit | Validated staging tables | Resolve `dim_org_unit` SCD2 keys; map `AnalyticalPeriod`; compute derived attributes; emit lineage. | Conformed dims + curated facts | Referential integrity + no orphan keys | Roll back staging transaction; preserve live mart. | Pure deterministic SQL/Python transform | Transform duration + `DataLineageRecord` |
| `PL-ANL-06` | **Data Quality Validation** | Post-staging / pre-promote | Staging & curated marts | Execute `DataQualityRule` suite; quarantine failing rows; compute DQ score. | `DataQualityResult`, `DataQualityIssue` | Critical rule `100%` pass gate | Block mart promotion on `CRITICAL` fail; warn on `MINOR`. | Re-running replaces run's DQ result | `KPI-DQ-001` + DQ dashboard alerts |
| `PL-ANL-07` | **Analytical Aggregation** | Mart promotion | Curated fact tables | Pre-compute common roll-ups (institution/faculty/dept/programme) with k-anonymity tags. | `AnalyticalAggregation` tables | Sum-of-parts consistency + `k` tag check | Roll back swap; serve prior aggregation marked `STALE`. | Atomic table swap per `refresh_run_id` | Build latency + row count telemetry |
| `PL-ANL-08` | **KPI Computation** | Post-aggregation | Curated marts + `KPIVersion` | Evaluate active `KPICalculationDefinition` formulas; handle zero denominators; apply suppression metadata. | `KPIResult` snapshots | Formula determinism + range sanity | Isolate failed KPI; do not block unrelated KPIs; alert `RL-N03`. | Upsert by `(kpi_version, period, org, tier)` | KPI error count + lineage edge |
| `PL-ANL-09` | **Analytical Storage & Swap** | Post-KPI build | Shadow staging mart | Verify control totals; execute atomic view/partition swap; update `last_refreshed_at`. | Live `analytics` mart | Zero-downtime swap + read smoke check | Instant rollback to prior version on swap failure. | Single atomic DDL/view pointer switch | `AnalyticsRefreshRun` + SLA metric |
| `PL-ANL-10` | **Dashboard Refresh & Cache** | Swap commit | `KPIResult` + `AnalyticalAggregation` | Invalidate/warm dashboard query caches; recompute freshness badges; evaluate alerts. | Warm dashboard read layer | Cache key parity + staleness check | Fall back to direct mart query if cache unavailable. | Versioned cache keys (`refresh_run_id`) | Dashboard `p95` latency + cache hit rate |
| `PL-ANL-11` | **Reporting & Distribution** | On-demand / `ReportSchedule` | `KPIResult` + marts | Render parameterized dataset; apply RLS/k-anonymity/watermark; hash output; notify via `MOD-13`. | `ReportExecution`, `ReportDistributionReference` | Parameter whitelist + privacy check | Retry transient render errors (2x); mark `FAILED` + notify requester. | Unique `(report_def, params_hash, period)` | Report failure rate + export audit |
| `PL-ANL-12` | **Failed-Job Recovery** | Dead-letter / Admin replay | Quarantined batches | Inspect root cause; re-validate fixed upstream feed; replay idempotently; rebuild dependent KPIs. | Recovered `DataIngestionRun` | Full schema + DQ + reconciliation re-check | Escalate to `SEV-2` incident if 2nd replay fails. | Same `idempotency_key` prevents duplicates | Recovery MTTR + incident audit |
| `PL-ANL-13` | **Data Reconciliation** | Daily post-refresh | Upstream control manifests vs `analytics` | Compare record counts and `NUMERIC(14,2)` sums (`MOD-05`, `MOD-04`, `MOD-03`); flag variances. | Reconciliation report + `DataQualityIssue` | `0.00` financial variance; `< 0.1%` non-financial tolerance | Halt financial mart on variance; notify `RL-N08` & `RL-N12`. | Daily period-keyed reconciliation run | Reconciliation pass rate + `MOD-19` log |

### 21.3 Pipeline Processing & Ingestion Lifecycle Diagrams

```mermaid
flowchart TD
    T1["Schedule / Event Trigger"] --> S1["PL-ANL-02 Schema Validation"]
    S1 -->|"Breaking Drift"| Q1["Quarantine & Open DataQualityIssue"]
    S1 -->|"Valid"| S2["PL-ANL-04 Incremental Extract & PII Scrub"]
    S2 --> S3["PL-ANL-06 Data Quality Rule Engine"]
    S3 -->|"CRITICAL Fail"| Q1
    S3 -->|"Pass"| S4["PL-ANL-05 Transform & SCD2 Load"]
    S4 --> S5["PL-ANL-13 Control-Total Reconciliation"]
    S5 -->|"Variance Detected"| Q1
    S5 -->|"Reconciled"| S6["PL-ANL-07/08 Aggregation & KPI Compute"]
    S6 --> S7["PL-ANL-09 Atomic Mart Swap & Cache Warm"]
    S7 --> S8["Evaluate Alerts (to MOD-13)"]
```

```mermaid
stateDiagram-v2
    [*] --> QUEUED: Trigger Scheduled or Event Job
    QUEUED --> RUNNING: Worker Acquires Lock
    RUNNING --> VALIDATING: Staging Load Complete
    VALIDATING --> QUARANTINED: Critical DQ or Schema Failure
    VALIDATING --> PROMOTING: All Gates Passed
    PROMOTING --> SUCCEEDED: Atomic Swap Committed
    PROMOTING --> ROLLED_BACK: Swap or Control-Sum Error
    RUNNING --> FAILED: Source Timeout or Crash
    FAILED --> QUEUED: Retry with Backoff (<=3)
    QUARANTINED --> QUEUED: Manual Replay After Fix
    ROLLED_BACK --> [*]
    SUCCEEDED --> [*]
```

## 22. Dashboard Requirements

All `16` dashboards below are specified strictly at the **functional, data-contract, and governance level** (zero visual layouts, colors, typography, or frontend components).

| # | Dashboard | Purpose | Intended Roles | KPI References | Data Sources | Refresh Freq | Filtering Dimensions | Drill-Down Boundary | Confidentiality & Export Rules | Empty & Stale Behavior |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Executive Dashboard** | Institution-wide strategic health overview. | `RL-N01`, `RL-N02`, `RL-N13` | `KPI-ADM-001/002`, `KPI-ACAD-001/002`, `KPI-EXAM-002`, `KPI-FIN-001`, `KPI-ATT-001`, `KPI-SWF-001`, `KPI-HCM-001`, `KPI-RESEARCH-001/002`, `KPI-PLAC-001`, `KPI-GOV-001`, `KPI-DQ-001` | All `MOD-01`–`MOD-17` marts | Nightly (`24h`); ops widgets hourly | `period_id`, `faculty_id` | Faculty → Dept → Programme (aggregate only) | `Tier 3` aggregate; watermarked PDF/CSV summary export | Explicit `NO_DATA` / `SUPPRESSED` tag; `is_stale` banner if `> 24h` |
| 2 | **Academic Dashboard** | Enrolment, progression, backlogs, completion & academic risk. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N06`, `RL-N07`, `RL-N13` | `KPI-ACAD-001`–`004` | `MOD-03`, `MOD-08` | Nightly (`24h`) | `academic_year`, `semester`, `org_unit_id`, `programme_id` | Programme → Subject cohort (`k >= 5`) | RLS by `org_unit_id`; `Tier 2–3` export | Distinguish `k < 5` suppression from `0`; stale flag `> 24h` |
| 3 | **Admission Dashboard** | Cycle demand, funnel conversion & verification turnaround. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N07`, `RL-N13` | `KPI-ADM-001`–`003` | `MOD-02`, `MOD-08` | Hourly (active cycle) / Daily | `admission_cycle`, `org_unit_id`, `programme_id`, `pathway` | Programme → Admission pathway (aggregate) | No applicant PII; controlled CSV/PDF | `NO_ACTIVE_CYCLE` state; stale flag `> 60m` in cycle |
| 4 | **Examination Dashboard** | Participation, published pass rates, grades & revaluation metrics. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N07`, `RL-N13` | `KPI-EXAM-001`–`003` | `MOD-04`, `MOD-03`, `MOD-08` | Event on publish + Daily | `exam_cycle`, `semester`, `org_unit_id`, `programme_id` | Programme → Course (`PUBLISHED` only, `k >= 5`) | Exclude provisional/withheld; `Tier 3` export approval | `RESULTS_PENDING_PUBLICATION` state; stale flag `> 24h` |
| 5 | **Financial Dashboard** | Fee collection, outstanding aging, refunds & revenue categories. | `RL-N01`, `RL-N02`, `RL-N08`, `RL-N13` | `KPI-FIN-001`–`003` | `MOD-05`, `MOD-08` | Nightly reconciled (`24h`) | `financial_year`, `org_unit_id`, `programme_id`, `fee_category`, `aging_bucket` | Programme → Fee Category (no student rows) | Strictly `Tier 4`; approval-gated watermarked export | `RECONCILIATION_PENDING` block on variance; stale `> 24h` |
| 6 | **Attendance Dashboard** | Attendance trends, low-attendance risk & unmarked/disputed quality. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N06`, `RL-N07`, `RL-N13` | `KPI-ATT-001`–`002` | `MOD-06`, `MOD-03`, `MOD-08` | Nightly (`24h`) | `semester`, `org_unit_id`, `programme_id`, `subject_id` | Subject cohort (`k >= 5`; zero student names) | RLS by `org_unit_id`; `unmarked_pct` mandatory | Show `UNMARKED_DATA` warning; stale flag `> 24h` |
| 7 | **Department Dashboard** | Unified department operational, workload & resource health. | `RL-N01`, `RL-N02`, `RL-N05`, `RL-N06`, `RL-N07`, `RL-N13` | `KPI-FAC-001`–`002`, `KPI-ACAD-001`, `KPI-ATT-001`, `KPI-EXAM-002` | `MOD-07`, `MOD-08`, `MOD-03`, `MOD-04`, `MOD-06` | Nightly (`24h`) | `academic_year`, `semester`, `org_unit_id`, `programme_id` | Dept → Programme (no individual faculty rankings) | RLS locked to `org_unit_id`; `BR-ANL-015` enforced | `NO_DATA_FOR_UNIT`; stale flag `> 24h` |
| 8 | **Student Welfare Dashboard** | Scholarship demand, approvals, turnaround & welfare utilization. | `RL-N01`, `RL-N02`, `RL-N12`, `RL-N13` | `KPI-SWF-001`–`002` | `MOD-09`, `MOD-08` | Nightly (`24h`) | `academic_year`, `scheme_id`, `org_unit_id` | Scheme → Broad category (`k >= 10` strict) | `Tier 4`; zero student PII; `RL-N12` export approval | `SUPPRESSED_PRIVACY` when `k < 10`; stale flag `> 24h` |
| 9 | **Hostel & Campus Dashboard** | Bed occupancy, vacancies, maintenance SLA & facility usage. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N13` | `KPI-HCM-001`–`002` | `MOD-10` | Daily (occupancy) / 4-Hourly (maint) | `campus_id`, `hostel_id`, `block_id`, `maintenance_category` | Block / Facility category (no occupant IDs) | `Tier 2`; standard controlled CSV/PDF | `MAINTENANCE_LOCK` shown separately; stale `> 24h`/`4h` |
| 10 | **Library Dashboard** | Circulation, catalogue usage, returns & digital access trends. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N06`, `RL-N13` | `KPI-LIB-001`–`002` | `MOD-11`, `MOD-08` | Nightly (`24h`) | `period_id`, `branch_id`, `org_unit_id`, `classification_code` | Branch → Subject class (`k >= 5`; zero reader history) | `Tier 2`; zero borrower PII; standard export | `NO_CIRCULATION_RECORDED`; stale flag `> 24h` |
| 11 | **Help Desk Dashboard** | Ticket volumes, net SLA attainment, reopens, escalations & CSAT. | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N13` | `KPI-HLP-001`–`002` | `MOD-12`, `MOD-08` | Hourly (`60m`) | `period_id`, `org_unit_id`, `ticket_category`, `priority` | Category → SLA tier (`k >= 10` on CSAT) | RLS for dept heads; zero ticket text/PII | `NO_TICKETS_IN_WINDOW`; stale flag `> 60m` |
| 12 | **Communication Dashboard** | Channel delivery reliability, failures & dispatch latency. | `RL-N02`, `RL-N03`, `RL-N04`, `RL-N13` | `KPI-NTF-001` | `MOD-13` | Hourly (`60m`) | `period_id`, `channel`, `source_module`, `template_category` | Channel → Source module (zero recipient addresses) | `Tier 2`; zero message bodies/PII | `ZERO_DISPATCHES`; stale flag `> 60m` |
| 13 | **Research & Innovation Dashboard** | Verified projects, funding refs, publications, IP & incubation. | `RL-N01`, `RL-N02`, `RL-N05`, `RL-N07`, `RL-N10`, `RL-N13` | `KPI-RESEARCH-001`–`002` | `MOD-15`, `MOD-08` | Nightly (`24h`) | `financial_year`, `academic_year`, `org_unit_id`, `verification_tier` | Dept → Verification Tier (excl. confidential IP) | `Tier 3`; confidential disclosures excluded | Segregate `VERIFIED`/`UNVERIFIED`; stale `> 24h` |
| 14 | **Alumni & Placement Dashboard** | Alumni engagement, mentorship, employers, internships & verified placements. | `RL-N01`, `RL-N02`, `RL-N05`, `RL-N07`, `RL-N09`, `RL-N13` | `KPI-PLAC-001`–`002` | `MOD-16`, `MOD-08` | Daily (`24h`) | `academic_year`, `org_unit_id`, `programme_id`, `verification_tier` | Programme → Verification Tier (`k >= 5` on comp bands) | `Tier 3`; verified vs self-reported split mandatory | `NO_VERIFIED_OUTCOMES`; stale flag `> 24h` |
| 15 | **Governance & Compliance Dashboard** | Policy currency, committees, approvals, resolutions & compliance. | `RL-N01`, `RL-N02`, `RL-N11`, `RL-N13` | `KPI-GOV-001`–`002` | `MOD-17`, `MOD-08` | Nightly (`24h`) | `financial_year`, `academic_year`, `org_unit_id`, `obligation_category` | Unit → Obligation category (confidentiality-filtered) | `Tier 3–4`; restricted items hidden from general roles | `RESTRICTED_SCOPE` mask where unauthorized; stale `> 24h` |
| 16 | **Data Quality & Lineage Dashboard** | Source health, DQ rule scores, open issues & refresh SLAs. | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13`, `RL-N14` | `KPI-DQ-001` | `MOD-18` metadata | Hourly (`60m`) | `source_module`, `dq_dimension`, `severity`, `issue_status` | Source → DQ Rule → Issue summary (zero raw PII) | `Tier 2`; quarantine details restricted to `RL-N03`/`N12` | `ALL_SOURCES_HEALTHY`; self-monitored heartbeat |

## 23. Reporting Requirements

`MOD-18` supports four governed reporting classes executed via `ReportDefinition` and `ReportExecution`:
1. **Executive & Institutional Briefings:** Periodic (monthly/semester/annual) multi-domain summaries bound to frozen `KPIResult` snapshots.
2. **Departmental & Domain Operational Reports:** Role- and RLS-scoped reports for `RL-N05`–`RL-N11` covering academic, exam, finance, attendance, research, placement, and governance health.
3. **Statutory & Accreditation Reference Packs (Prototype Templates):** Structured, reproducible data-sheet exports aligned with public Indian higher-education reporting frameworks—such as **AISHE** (`SRC-ANL-002`), **NIRF** (`SRC-ANL-003`), and **NAAC/IQAC** (`SRC-ANL-008`)—clearly labeled as *Reference Data Packs* requiring institutional verification before external submission.
4. **Scheduled & Approval-Gated Exports:** Recurring reports (`ReportSchedule`) deliver secure download links via `MOD-13` (`ReportDistributionReference`); `Tier 3`/`Tier 4` exports require `AnalyticsExportRequest` approval (`SoD-ANL-02`), mandatory watermarking, row caps (`<= 50,000` aggregated rows), SHA-256 checksums, and 7-day signed-link expiry.

```mermaid
flowchart TD
    R1["Requester Submits Report / Export Request"] --> R2["Validate Role, RLS Scope & Filter Whitelist"]
    R2 -->|"Unauthorized"| R9["403 Forbidden + MOD-19 Audit Event"]
    R2 -->|"Authorized"| R3{"Classification Tier 3 or Tier 4 Export?"}
    R3 -->|"Yes"| R4["Create AnalyticsExportRequest (Pending RL-N12 Approval)"]
    R4 -->|"Rejected"| R10["Mark REJECTED + Notify Requester"]
    R4 -->|"Approved (SoD-ANL-02)"| R5["Execute Report Against Frozen KPIResult / Mart"]
    R3 -->|"No (Tier 1-2)"| R5
    R5 --> R6["Apply k-Anonymity, Complementary Suppression & Watermark"]
    R6 --> R7["Compute SHA-256 & Store ReportExecution"]
    R7 --> R8["Dispatch Secure Link via MOD-13 + Log to MOD-19"]
```

## 24. Analytical API Specification

All endpoints are versioned under `/api/v1/analytics/*`, enforce TLS 1.3, JWT/RBAC/RLS/CLS, strict allowlisted query parameters, pagination (`page`, `page_size <= 100`), sorting, date/period ranges, query timeouts (`<= 10s` sync, async job for heavy reports), rate limits, and **RFC 9457** (`SRC-ANL-006`) error responses (`400`, `401`, `403`, `404`, `409`, `422`, `429`, `503`). None of these endpoints expose raw operational PII.

| # | Method | Endpoint Path | Purpose | Required Role(s) | Key Params / Body | Response Structure | Validation & Security / Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/analytics/sources` | Register upstream data source contract | `RL-N03` | `module_code`, `source_name`, `owner_role`, `classification_id` | `201` `AnalyticsDataSource` | Verify read-only contract; `MOD-19` audit |
| 2 | `GET` | `/api/v1/analytics/sources` | List registered data sources & health | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `module_code`, `status`, `page`, `page_size` | `200` paginated source list | Allowlisted filters; `AnalyticsQueryLog` |
| 3 | `GET` | `/api/v1/analytics/sources/{source_id}` | Get data source metadata & active schema | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `source_id` (UUID) | `200` source + schema summary | UUID check; IDOR check |
| 4 | `POST` | `/api/v1/analytics/sources/{source_id}/schemas` | Register new `DataSourceSchema` version | `RL-N03`, `RL-N12` | `schema_version`, `json_schema_def`, `pii_scrub_rules` | `201` `DataSourceSchema` | SemVer uniqueness; breaking-change check; audit |
| 5 | `PATCH` | `/api/v1/analytics/sources/{source_id}/status` | Pause or resume an upstream data source | `RL-N03`, `RL-N12` | `status`, `reason` | `200` updated source | Mandatory `reason`; `MOD-19` audit |
| 6 | `POST` | `/api/v1/analytics/ingestion/jobs` | Create batch/incremental/event ingestion job | `RL-N03` | `source_id`, `mode`, `schedule_cron`, `watermark_field` | `201` `DataIngestionJob` | Valid cron & source; audit |
| 7 | `GET` | `/api/v1/analytics/ingestion/jobs` | List ingestion jobs and last run state | `RL-N03`, `RL-N12`, `RL-N13`, `RL-N14` | `source_id`, `mode`, `status`, `page` | `200` paginated jobs | Read-only; paginated |
| 8 | `POST` | `/api/v1/analytics/ingestion/jobs/{job_id}/trigger` | Trigger manual or backfill ingestion run | `RL-N03` | `idempotency_key`, `period_from`, `period_to` | `202` `DataIngestionRun` | Idempotency enforced; rate-limited; audit |
| 9 | `GET` | `/api/v1/analytics/ingestion/runs/{run_id}` | Inspect ingestion run status & row counts | `RL-N03`, `RL-N12`, `RL-N13`, `RL-N14` | `run_id` | `200` `DataIngestionRun` | No raw quarantined PII in response |
| 10 | `POST` | `/api/v1/analytics/ingestion/runs/{run_id}/replay` | Replay failed or quarantined ingestion run | `RL-N03` | `justification` | `202` new run ref | Requires `FAILED`/`QUARANTINED` state; audit |
| 11 | `POST` | `/api/v1/analytics/data-quality/rules` | Create ISO 25012 `DataQualityRule` | `RL-N03`, `RL-N12` | `source_id`, `dimension`, `severity`, `rule_expression` | `201` `DataQualityRule` | Safe expression AST validation; audit |
| 12 | `GET` | `/api/v1/analytics/data-quality/results` | Query DQ execution scores by source/period | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `source_id`, `from`, `to`, `passed`, `page` | `200` paginated DQ results | Date-range cap `<= 365d` |
| 13 | `GET` | `/api/v1/analytics/data-quality/issues` | List open/resolved `DataQualityIssue` items | `RL-N03`, `RL-N12`, `RL-N13` | `status`, `severity`, `source_module`, `page` | `200` paginated issues | Zero raw PII in issue summaries |
| 14 | `PATCH` | `/api/v1/analytics/data-quality/issues/{issue_id}` | Update DQ issue status & remediation notes | `RL-N03`, `RL-N12` | `status`, `resolution_note` | `200` updated issue | Valid state transition; audit |
| 15 | `GET` | `/api/v1/analytics/lineage/{entity_urn}/upstream` | Trace upstream sources/transforms for KPI/mart | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `entity_urn`, `max_depth` (`<= 10`) | `200` lineage DAG | Depth cap prevents traversal DoS |
| 16 | `GET` | `/api/v1/analytics/lineage/{entity_urn}/downstream` | Impact analysis of downstream KPIs/reports | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `entity_urn`, `max_depth` (`<= 10`) | `200` lineage DAG | Depth cap; read-only |
| 17 | `GET` | `/api/v1/analytics/datasets` | Browse curated analytical dataset dictionary | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `mart_id`, `classification_tier`, `page` | `200` dataset catalog | CLS filters metadata by clearance |
| 18 | `GET` | `/api/v1/analytics/datasets/{dataset_id}` | Inspect dataset schema, freshness & suppression policy | `RL-N03`, `RL-N04`, `RL-N12`, `RL-N13` | `dataset_id` | `200` dataset + policy | IDOR & classification check |
| 19 | `GET` | `/api/v1/analytics/marts` | List analytical data marts and refresh status | `RL-N01`–`RL-N13` (scoped) | `domain_code`, `page` | `200` mart summaries | Scoped to authorized domains |
| 20 | `POST` | `/api/v1/analytics/kpis` | Create new `KPIRegistry` entry (`DRAFT`) | `RL-N03`, `RL-N04` | `kpi_id`, `kpi_name`, `domain_code`, `owner_role` | `201` `KPIRegistry` | Regex `^KPI-[A-Z]+-\d{3}$`; audit |
| 21 | `GET` | `/api/v1/analytics/kpis` | Search/list canonical KPI catalogue | `RL-N01`–`RL-N13` | `domain_code`, `status`, `period_type`, `page` | `200` paginated KPIs | Classification-filtered |
| 22 | `GET` | `/api/v1/analytics/kpis/{kpi_id}` | Retrieve KPI metadata, active version & limitations | `RL-N01`–`RL-N13` | `kpi_id` | `200` KPI + active version | Classification check |
| 23 | `POST` | `/api/v1/analytics/kpis/{kpi_id}/versions` | Draft new `KPIVersion` & `KPICalculationDefinition` | `RL-N03`, `RL-N04` | `version_number`, `formula_expr`, `numerator_def`, `denominator_def`, `period_type` | `201` `KPIVersion` (`DRAFT`) | Formula syntax & period-type validation; audit |
| 24 | `POST` | `/api/v1/analytics/kpis/{kpi_id}/versions/{version_id}/approve` | Record governance or owner `KPIApproval` | `RL-N12`, Domain Owner | `decision`, `comments` | `200` `KPIApproval` | Enforces `SoD-ANL-01`; `MOD-19` audit |
| 25 | `POST` | `/api/v1/analytics/kpis/{kpi_id}/versions/{version_id}/retire` | Retire an active `KPIVersion` | `RL-N12` | `reason`, `effective_to` | `200` retired version | Preserves historical `KPIResult`; audit |
| 26 | `POST` | `/api/v1/analytics/kpis/compute` | Trigger recomputation of specified KPIs for a period | `RL-N03` | `kpi_ids`, `period_id`, `idempotency_key` | `202` compute job ref | Only `ACTIVE` KPIs; rate-limited; audit |
| 27 | `GET` | `/api/v1/analytics/kpis/{kpi_id}/results` | Query computed `KPIResult` snapshots with filters | `RL-N01`–`RL-N13` (scoped) | `period_id`, `org_unit_id`, `verification_tier`, `version_id` | `200` KPI results + freshness + DQ | RLS, CLS, k-anonymity, differencing guard; query log |
| 28 | `GET` | `/api/v1/analytics/kpis/compare` | Compare compatible KPIs across periods or units | `RL-N01`–`RL-N13` (scoped) | `kpi_id`, `period_ids[]`, `org_unit_ids[]` | `200` comparison series | Rejects incompatible `period_type` (`422`); RLS + k-anonymity |
| 29 | `GET` | `/api/v1/analytics/dashboards` | List dashboards accessible to authenticated actor | `RL-N01`–`RL-N13` | `domain_code`, `page` | `200` authorized dashboards | Filtered by `DashboardAccessPolicy` |
| 30 | `GET` | `/api/v1/analytics/dashboards/{dashboard_id}/data` | Fetch aggregated widget data for a dashboard | `RL-N01`–`RL-N13` (scoped) | `period_id`, `org_unit_id`, `filters` | `200` widgets + `is_stale` + suppression flags | RLS + CLS + k-anonymity + `10s` timeout + query log |
| 31 | `GET` | `/api/v1/analytics/dashboards/{dashboard_id}/access-policies` | View access policies for a dashboard | `RL-N03`, `RL-N12`, `RL-N13` | `dashboard_id` | `200` policy list | Governance/audit roles only |
| 32 | `PUT` | `/api/v1/analytics/dashboards/{dashboard_id}/access-policies` | Update role access/RLS/CLS policy on a dashboard | `RL-N12` | `role_code`, `rls_scope_type`, `allowed_columns`, `export_allowed` | `200` updated policy | Cannot grant raw PII; `MOD-19` security audit |
| 33 | `GET` | `/api/v1/analytics/reports/definitions` | List available institutional & statutory report templates | `RL-N01`–`RL-N13` (scoped) | `report_category`, `page` | `200` report templates | Classification-filtered |
| 34 | `POST` | `/api/v1/analytics/reports/executions` | Trigger asynchronous report generation | `RL-N01`–`RL-N13` (scoped) | `report_def_id`, `params_json`, `output_format` | `202` `ReportExecution` | Parameter whitelist + RLS + rate limit; audit |
| 35 | `GET` | `/api/v1/analytics/reports/executions/{exec_id}` | Poll report execution status & checksum metadata | Requester, `RL-N12`, `RL-N13` | `exec_id` | `200` `ReportExecution` | Strict IDOR ownership/audit check |
| 36 | `POST` | `/api/v1/analytics/reports/schedules` | Create recurring `ReportSchedule` | `RL-N02`, `RL-N03`, `RL-N05`, `RL-N12` | `report_def_id`, `cron_expr`, `fixed_params_json`, `recipient_roles` | `201` `ReportSchedule` | RLS scope validated; `MOD-13` dist contract |
| 37 | `GET` | `/api/v1/analytics/reports/schedules` | List active recurring report schedules | `RL-N02`, `RL-N03`, `RL-N05`, `RL-N12`, `RL-N13` | `enabled`, `page` | `200` schedules | Scoped by role/org |
| 38 | `POST` | `/api/v1/analytics/exports` | Submit `AnalyticsExportRequest` for a report | `RL-N01`, `RL-N02`, `RL-N04`, `RL-N05`, `RL-N07`–`N13` | `report_exec_id`, `format`, `justification` | `201` `AnalyticsExportRequest` | Enforces row cap (`<= 50k`) & `Tier 3/4` approval gate |
| 39 | `POST` | `/api/v1/analytics/exports/{export_req_id}/approve` | Approve or reject a `Tier 3`/`Tier 4` export request | `RL-N12` | `decision`, `comments` | `200` updated export req | Enforces `SoD-ANL-02`; `MOD-19` audit |
| 40 | `GET` | `/api/v1/analytics/exports/{export_req_id}/download` | Download watermarked export artifact | Approved Requester, `RL-N13` | `export_req_id` | `200` binary stream + SHA-256 header | Checks `APPROVED` & non-expired; `MOD-19` download log |
| 41 | `POST` | `/api/v1/analytics/alerts/definitions` | Create threshold/freshness/DQ alert rule | `RL-N03`, `RL-N12` | `alert_code`, `target_type`, `target_id`, `condition_expr`, `severity` | `201` `AnalyticsAlertDefinition` | Valid target & cooldown `>= 15m`; audit |
| 42 | `GET` | `/api/v1/analytics/alerts/events` | List triggered `AnalyticsAlertEvent` items | `RL-N02`, `RL-N03`, `RL-N12`, `RL-N13`, `RL-N14` | `severity`, `status`, `from`, `to`, `page` | `200` paginated alerts | Date-range bounded |
| 43 | `GET` | `/api/v1/analytics/monitoring/refresh-status` | Monitor freshness lag & SLA status across all marts | `RL-N03`, `RL-N12`, `RL-N13`, `RL-N14` | `mart_id`, `sla_met` | `200` refresh telemetry | Operational health summary |
| 44 | `GET` | `/api/v1/analytics/monitoring/query-logs` | Audit analytical query & suppression telemetry | `RL-N12`, `RL-N13` | `actor_id`, `endpoint`, `from`, `to`, `page` | `200` paginated `AnalyticsQueryLog` | Strictly `RL-N12`/`RL-N13`; zero PII |
| 45 | `PUT` | `/api/v1/analytics/governance/suppression-policies/{dataset_id}` | Configure dataset k-anonymity & suppression policy | `RL-N12` | `min_k_threshold`, `complementary_suppression_enabled` | `200` `PrivacySuppressionPolicy` | Rejects `min_k_threshold < 5` (`< 10` for sensitive feeds); `MOD-19` audit |
| 46 | `GET` | `/api/v1/analytics/governance/reconciliation` | View daily source-to-mart control-total reconciliation | `RL-N03`, `RL-N08`, `RL-N12`, `RL-N13` | `source_module`, `from`, `to`, `page` | `200` reconciliation results | Financial variance highlighted; audit |

## 25. Integration Architecture

`MOD-18` maintains strict bounded-context contracts across the entire 20-module MSU DI ecosystem:

| Ecosystem Module | Direction | Interface Type & Status | Exchanged Payload | Strict Boundary Constraint |
| :--- | :--- | :--- | :--- | :--- |
| `MOD-01` Identity & Portal | `MOD-01` → `MOD-18` | Token AuthN + Nightly Pseudonymized Ref (*Proposed*) | JWT claims (`role`, `org_unit_id`), salted `actor_hash` counts | Zero raw user credentials, names, or contact details in `MOD-18`. |
| `MOD-02`–`MOD-17` Operational Domains | `MOD-02..17` → `MOD-18` | Read-Only Batch/Incremental/Outbox Feeds (*Documented* in `MOD-02`–`17`; *Not Yet Implemented*) | Schema-validated, PII-scrubbed aggregates, snapshots, and conformed dimensions | `MOD-18` never writes back to `MOD-02`–`MOD-17`; upstream retains sole data ownership. |
| `MOD-13` Notifications | `MOD-18` → `MOD-13` | Async Event Dispatch (*Documented*) | `AnalyticsAlertEvent` & `ReportDistributionReference` payloads (links only) | Never embed `Tier 3`/`Tier 4` figures or attachments directly in email/SMS bodies. |
| `MOD-19` Cybersecurity, Privacy & Audit | `MOD-18` → `MOD-19` | Immutable Audit & Security Event Stream (*Proposed/Foundation*) | `AnalyticsAuditReference`, unauthorized access, query-differencing alerts, export logs | `MOD-19` remains sole central security/audit vault; `MOD-18` does not build a competing SIEM. |
| `SUB-AI-01` (AI/RAG Subsystem) via `MOD-20` Gateway | `MOD-18` → `MOD-20` | Governed Read-Only Aggregate API (*Proposed*) | Approved `KPIResult` & public/internal aggregate summaries (`k`-suppressed) | `MOD-20` receives the exact same RLS/CLS/k-anonymity protections; zero raw PII indexing. |

```mermaid
flowchart LR
    M1["MOD-01 Identity & AuthN"] -->|"JWT + Role/Org Claims"| M18["MOD-18 Analytics & Institutional Intelligence"]
    M2["MOD-02..07 Academic, Exam, Finance, Attendance, Faculty"] -->|"PII-Scrubbed Feeds"| M18
    M8["MOD-08 Department & Org Master"] -->|"Conformed SCD2 Hierarchy"| M18
    M9["MOD-09..14 Welfare, Hostel, Library, HelpDesk, Comms, Events"] -->|"k-Guarded Snapshots"| M18
    M15["MOD-15..17 Research, Placement, Governance"] -->|"Verification & Confidentiality Tagged Feeds"| M18
    M18 -->|"Alert & Report Link Payloads"| M13["MOD-13 Notifications"]
    M18 -->|"Security, Export & Governance Audit Events"| M19["MOD-19 Cybersecurity & Central Audit"]
    M18 -->|"Approved Aggregate KPI Views"| M20["SUB-AI-01 AI/RAG Subsystem"]
```

## 26. Security and Privacy

`MOD-18` treats **even aggregated institutional analytics as potentially sensitive** and aligns with **India's DPDP Act 2023** (`SRC-ANL-007`) and **OWASP API Security Top 10 (2023)** (`SRC-ANL-005`):
1. **Authentication & RBAC:** Every API call validates a signed `MOD-01`/`MOD-19` bearer token and maps claims strictly to `RL-N01`–`RL-N14`.
2. **Row-Level Security (RLS) & Department Isolation:** Database/ORM query builders automatically inject `org_unit_id IN (authorized_subtree)` for `RL-N05`, `RL-N06`, and `RL-N07`; cross-department requests return `403 Forbidden`.
3. **Column-Level Security (CLS) & Masking:** Sensitive measures (financial aging sub-ledgers, welfare breakdowns, confidential governance counts, compensation bands) are stripped at serialization for non-cleared roles.
4. **Data Minimization & PII Exclusion:** Staging pipelines strip direct PII before mart load (`BR-ANL-012`); zero student names, marksheets, bank accounts, welfare documents, personal contacts, or individual reading histories exist in `analytics`.
5. **Small-Cohort Protection (k-Anonymity + Complementary Suppression):**
   - Standard academic/operational cohorts: suppress cells with `0 < count < 5`.
   - Sensitive cohorts (Student Welfare `MOD-09`, Help Desk CSAT `MOD-12`, Event Feedback `MOD-14`): suppress cells with `0 < count < 10`.
   - **Complementary Cell Suppression:** If only one cell in a row or column is suppressed (`< k`), the next-smallest non-zero cell is also suppressed so totals cannot be subtracted to reveal the small group.
6. **Protection Against Query-Differencing / Inference Attacks:** `AnalyticsQueryLog` tracks rolling filter-overlap ratios per actor (`BR-ANL-024`). Repeated narrow-delta queries attempting to isolate an individual trigger `429 Too Many Requests`, temporary query throttling, and an automated security event to `MOD-19`.
7. **Controlled Drill-Down & Export Governance:** Drill-downs terminate at aggregate cohort grain; `Tier 3`/`Tier 4` exports require `RL-N12` approval (`SoD-ANL-02`), watermarking, row caps, and short-lived download links.
8. **IDOR, Injection, Encryption & Backup Protection:** Strict actor-ownership checks on all resource UUIDs; allowlisted query parameters; TLS 1.3 in transit; AES-256 encryption at rest for analytical tables and encrypted backups accessible only to `RL-N14` under break-glass audit.

## 27. Non-Functional Requirements

Numerical targets marked *(Proposed target — requires load-test validation)* reflect initial engineering baselines for MSU DI's modular monolith.

| ID | Category | Measurable Requirement | Priority |
| :--- | :--- | :--- | :--- |
| `NFR-ANL-001` | **Query Performance** | Pre-aggregated KPI and dashboard API queries shall complete in `p95 <= 800 ms` and `p99 <= 2,000 ms` under `200` concurrent viewers *(Proposed target — requires validation)*. | Must |
| `NFR-ANL-002` | **Dashboard Response Time** | Full multi-widget dashboard data payloads shall return within `<= 2.5 seconds` (`p95`) with hard per-query timeout at `10 seconds` *(Proposed target — requires validation)*. | Must |
| `NFR-ANL-003` | **Ingestion Reliability** | Scheduled nightly and hourly ingestion jobs shall achieve `>= 99.5%` first-attempt or auto-retried completion without data loss *(Proposed target — requires validation)*. | Must |
| `NFR-ANL-004` | **Data Freshness** | High-velocity operational marts (`MOD-02` active cycle, `MOD-12`, `MOD-13`) shall refresh within `<= 60 minutes`; nightly institutional marts within `<= 24 hours`. | Must |
| `NFR-ANL-005` | **Scalability** | Dimensional marts shall scale cleanly to `10` years of historical university records (`>= 50M` fact rows) via PostgreSQL range partitioning and read-replica routing without schema redesign. | Should |
| `NFR-ANL-006` | **Availability** | Analytics serving APIs shall target `99.5%` uptime during university business hours and fail independently without impacting `MOD-01`–`MOD-17` *(Proposed target — requires validation)*. | Must |
| `NFR-ANL-007` | **Fault Tolerance** | Atomic mart swaps and staging checkpoints shall guarantee zero partial-refresh visibility during mid-pipeline crashes or source outages. | Must |
| `NFR-ANL-008` | **Data Consistency** | Financial reference marts (`MOD-05`) shall maintain `0.00` variance in `NUMERIC(14,2)` precision against upstream control totals; all KPIs shall use deterministic `Decimal` arithmetic. | Must |
| `NFR-ANL-009` | **Analytical Accuracy** | `100%` of active KPIs shall pass automated synthetic golden-dataset calculation tests prior to activation. | Must |
| `NFR-ANL-010` | **Auditability** | `100%` of KPI lifecycle actions, schema changes, `Tier 3/4` exports, and security denials shall emit immutable `AnalyticsAuditReference` events to `MOD-19`. | Must |
| `NFR-ANL-011` | **Accessibility (Data Layer)** | API and report outputs shall provide machine-readable labels, explicit units, unambiguous `SUPPRESSED` / `NO_DATA` / `STALE` flags, and UTF-8 multilingual-ready metadata (EN/GU/HI) to support future WCAG 2.1 AA interfaces. | Should |
| `NFR-ANL-012` | **Maintainability** | Adding a new KPI or data-quality rule shall be metadata-driven (configuration + versioned SQL/Python expression) without altering core serving API contracts. | Must |
| `NFR-ANL-013` | **Interoperability** | OpenAPI 3.1 REST contracts, RFC 9457 error objects, ISO 8601 UTC timestamps, and OpenLineage-compatible lineage metadata. | Must |
| `NFR-ANL-014` | **Backup & Recovery** | Encrypted daily automated backups of `analytics` schema and metadata; `RPO <= 24 hours` (re-derivable from upstream + metadata backup) and `RTO <= 4 hours` *(Proposed target — requires validation)*. | Must |
| `NFR-ANL-015` | **Monitoring & Observability** | Structured JSON logs, Prometheus-compatible operational metrics, and real-time alerting for SLA breaches, DQ drops, and security anomalies. | Must |

## 28. Monitoring and Observability

`MOD-18` tracks **12 operational telemetry indicators** without duplicating `MOD-19`'s central security platform:
1. **Ingestion Success Rate (`%`)** per source module (`MOD-01`–`MOD-17`).
2. **Failed & Quarantined Ingestion Job Count** by failure class.
3. **Pipeline Execution Duration (`p50`/`p95`)** across extract, DQ, transform, and swap stages.
4. **Data Freshness Lag (minutes)** relative to each mart's `freshness_sla_min`.
5. **Data Quality Rule Failure Rate** (`CRITICAL`/`MAJOR`/`MINOR`) and open `DataQualityIssue` backlog.
6. **KPI Computation Error Count** and zero-denominator frequency.
7. **Dashboard & API Query Latency (`p95`/`p99`)** and timeout count.
8. **API Error Rate (`4xx`/`5xx`)** segmented by error code (`403` spikes forwarded to `MOD-19`).
9. **Report Generation Failure Rate** and queue depth.
10. **Analytical Storage & Partition Utilization (`%`)** and staging purge health.
11. **Export Activity Volume** (`Tier 3`/`Tier 4` approvals, downloads, rejections).
12. **Unusual Query Patterns** (repeated narrow-delta queries, high suppression-hit ratios, bulk scraping attempts — immediately forwarded to `MOD-19`).

### Failure Classification & Incident Routing
- **`SEV-1` (Critical — Immediate `MOD-19` + `RL-N12` + `RL-N03` Alert):** Privacy-suppression failure, RLS bypass error, unauthorized `Tier 4` access attempt, or `MOD-05` financial control-total variance.
- **`SEV-2` (High — `RL-N03` + Source Owner Alert):** Mart refresh SLA breach (`> 2x` SLA), breaking upstream schema drift, or consecutive ingestion failures (`>= 3`).
- **`SEV-3` (Medium — `RL-N03` Digest):** Single non-critical KPI error, minor DQ warning, or transient report-render retry.

## 29. Error Handling

| Error ID | Failure / Exception Scenario | Detection | Expected Behavior | Data-Integrity Protection | User-Visible Status | Retry / Recovery Strategy | Audit Requirements |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `ERR-ANL-01` | **Unavailable Source Module** | Connection timeout / HTTP `503` during extract | Abort run cleanly; preserve last valid mart | Live mart untouched; watermark not advanced | `is_stale = true` with `last_refreshed_at` | 3x exp backoff; resume on next schedule | `DataIngestionRun` (`FAILED`) |
| `ERR-ANL-02` | **Missing Source Fields** | `PL-ANL-02` schema check | Reject batch before staging load | Zero partial/null-padded rows promoted | Stale indicator on affected widgets | Open `DataQualityIssue`; notify source owner | `DataQualityIssue` + run log |
| `ERR-ANL-03` | **Schema Mismatch (Breaking)** | Type/enum/column diff vs `DataSourceSchema` | Halt ingestion; quarantine payload | Live mart frozen at last valid schema | Affected widgets show `REFRESH_PAUSED` | `RL-N03` + `RL-N12` register new schema & replay | `MOD-19` + DQ issue audit |
| `ERR-ANL-04` | **Invalid Source Values** | `DataQualityRule` range/enum check | Quarantine failing rows; block if `CRITICAL` | Corrupted values isolated from facts | Reduced `dq_coverage_pct` if minor; stale if critical | Upstream correction + idempotent replay | `DataQualityResult` + issue |
| `ERR-ANL-05` | **Duplicate Ingestion** | `idempotency_key` collision | Skip re-processing; return idempotent `200`/`OK` | Zero double-counted facts | Transparent (normal current data) | None needed | Logged as `IDEMPOTENT_SKIP` |
| `ERR-ANL-06` | **Partial Ingestion** | Row count mismatch vs manifest / mid-run crash | Roll back staging transaction; do not swap | Atomic swap guarantees zero half-loaded marts | Prior valid snapshot remains visible | Automatic retry from clean watermark | `ROLLED_BACK` run audit |
| `ERR-ANL-07` | **Stale Analytical Data** | `now - last_refreshed_at > freshness_sla_min` | Continue serving last valid snapshot with flag | Never fabricate current-day numbers | Explicit `is_stale = true` + timestamp | Trigger `SEV-2` refresh alert to `RL-N03` | `AnalyticsAlertEvent` |
| `ERR-ANL-08` | **Failed Transformation** | SQL/Python exception in `PL-ANL-05` | Abort transform; preserve previous mart | Shadow table dropped; live view untouched | Prior snapshot + stale warning | Fix transform version; replay from staging | `DataLineageRecord` fail + log |
| `ERR-ANL-09` | **Incorrect Aggregation / Control-Sum Mismatch** | `PL-ANL-13` reconciliation variance | Block mart promotion (hard block on `MOD-05`) | Prevents inaccurate financial/exam KPIs | `RECONCILIATION_PENDING` status | Escalate `SEV-1` (`MOD-05`) or `SEV-2`; reconcile & rerun | `MOD-19` + reconciliation log |
| `ERR-ANL-10` | **KPI Calculation Error / Zero Denominator** | Runtime eval error or `denom == 0` | Store `NULL` + `ZERO_DENOMINATOR` (or isolate error) | Other KPIs continue normally | `NOT_APPLICABLE` (zero denom) or `CALC_ERROR` | Fix formula in new `KPIVersion` if bug | `KPIResult` status + alert |
| `ERR-ANL-11` | **Conflicting Metric Definitions** | Period-type or version mismatch on compare API | Reject request with `422 Unprocessable Entity` | Prevents misleading apples-to-oranges ratios | RFC 9457 detail explaining period/version mismatch | User selects compatible period/version | `AnalyticsQueryLog` (`422`) |
| `ERR-ANL-12` | **Unauthorized Dashboard / Cross-Dept Access** | RBAC/RLS/IDOR check failure | Deny immediately (`403 Forbidden`) with zero data | Strict tenant/department isolation | Standard RFC 9457 `403` (no existence leak) | None (user must request role via `MOD-01`) | `MOD-19` security audit event |
| `ERR-ANL-13` | **Unauthorized Export Attempt** | Missing `RL-N12` approval or `SoD-ANL-02` violation | Block download (`403 Forbidden`) | Zero unapproved `Tier 3/4` file release | `APPROVAL_REQUIRED` / `403` | Submit valid `AnalyticsExportRequest` | `MOD-19` security audit event |
| `ERR-ANL-14` | **Excessive Query Load / Timeout** | Rate limit exceeded or query `> 10s` | Cancel query; return `429` or `504` | Protects DB CPU/memory from exhaustion | `RATE_LIMITED` / `QUERY_TIMEOUT` + retry-after | Backoff; use async report API for heavy queries | `AnalyticsQueryLog` + ops metric |
| `ERR-ANL-15` | **Small-Cohort Privacy Risk** | `0 < distinct_count < k` or differencing detected | Suppress cell + complementary cell; throttle attacker | Zero re-identification of small cohorts | `SUPPRESSED_SMALL_COHORT` (or `429` if attack) | Broaden filter (e.g., department/faculty level) | Suppression count + `MOD-19` on attack |
| `ERR-ANL-16` | **Report Generation Failure** | Render/memory error in async worker | Mark `ReportExecution = FAILED` | Zero corrupted/unwatermarked files saved | Failure notification via `MOD-13` | Auto-retry 2x; manual re-submit | `ReportExecution` failure log |
| `ERR-ANL-17` | **Interrupted Scheduled Refresh** | Worker crash / deploy restart mid-run | Lock expires; stale shadow table cleaned | Live mart unaffected via atomic swap | Prior snapshot served cleanly | Scheduler re-queues cleanly on next heartbeat | `AnalyticsRefreshRun` log |
| `ERR-ANL-18` | **Failed Historical Backfill** | Chunk failure during `PL-ANL-03` | Stop failing chunk; commit only validated chunks | Current-period snapshots completely isolated | Backfill job shows `PARTIAL` with failed period IDs | Re-run only failed period chunks idempotently | Backfill audit trail |

## 30. Testing and Acceptance Criteria

> **Verification Honesty:** All test scenarios below are **Planned** (`Status: Planned`) for future implementation phases. No `MOD-18` runtime code has been executed yet.

### 30.1 Planned Synthetic Test Scenarios (`TS-ANL-001`–`TS-ANL-020`)

| Test ID | Scenario | Category | Traceability | Expected Result | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `TS-ANL-001` | Register valid `MOD-03` source & schema contract | Positive | `FR-ANL-001`, `FR-ANL-003` | `201 Created`; read-only flag enforced; audit logged. | `Planned` |
| `TS-ANL-002` | Reject source config attempting write permission on `MOD-05` | Negative | `FR-ANL-002`, `BR-ANL-001` | `422 Unprocessable Entity`; zero DB write permission granted. | `Planned` |
| `TS-ANL-003` | Incremental ingestion with duplicate `idempotency_key` replay | Boundary | `FR-ANL-007`, `BR-ANL-003` | Second run skips cleanly; fact row counts remain exact. | `Planned` |
| `TS-ANL-004` | Breaking upstream schema drift (dropped column in `MOD-04` feed) | Failure | `FR-ANL-015`, `ERR-ANL-03` | Batch quarantined; live mart preserved; `DataQualityIssue` opened. | `Planned` |
| `TS-ANL-005` | `MOD-05` financial control-total mismatch (`0.01` delta) | Failure | `FR-ANL-021`, `BR-ANL-005` | Hard block on mart promotion; `SEV-1` alert emitted. | `Planned` |
| `TS-ANL-006` | `MOD-06` attendance feed with `15%` `UNMARKED` and `2%` `DISPUTED` sessions | Boundary | `FR-ANL-020`, `BR-ANL-010` | `KPI-ATT-001` computed solely on `RECORDED` sessions; `unmarked_pct` & `disputed_pct` displayed explicitly. | `Planned` |
| `TS-ANL-007` | End-to-end lineage trace from exported report back to `MOD-04` fields | Positive | `FR-ANL-022`, `FR-ANL-023` | Complete acyclic lineage DAG returned within `<= 500ms`. | `Planned` |
| `TS-ANL-008` | KPI dual-approval enforcement (`RL-N04` attempts self-approval) | Negative / SoD | `FR-ANL-029`, `SoD-ANL-01` | `403 Forbidden`; `MOD-19` security audit event recorded. | `Planned` |
| `TS-ANL-009` | Historical KPI reproducibility after `KPIVersion` `v1.0` → `v2.0` update | Positive | `FR-ANL-032`, `BR-ANL-007` | Prior-year query returns original `v1.0` frozen snapshot bit-for-bit. | `Planned` |
| `TS-ANL-010` | Comparison API called across `FINANCIAL_YEAR` and `ACADEMIC_YEAR` | Negative | `FR-ANL-030`, `BR-ANL-008` | `422 Unprocessable Entity` preventing incompatible period blending. | `Planned` |
| `TS-ANL-011` | `MOD-16` placement calculation with verified + self-reported records | Boundary | `FR-ANL-064`, `BR-ANL-011` | `KPI-PLAC-001` includes only `INSTITUTIONALLY_VERIFIED`; self-reported segregated. | `Planned` |
| `TS-ANL-012` | `RL-N05` (Dept A Head) queries Dept B `org_unit_id` dashboard | Security / RLS | `FR-ANL-086`, `BR-ANL-017` | `403 Forbidden`; zero Dept B data leaked; `MOD-19` alert logged. | `Planned` |
| `TS-ANL-013` | `RL-N06` (Dept Viewer) attempts to view `Tier 4` Financial Dashboard | Security / CLS | `FR-ANL-087`, `FR-ANL-047` | `403 Forbidden`; financial columns never serialized. | `Planned` |
| `TS-ANL-014` | Small-cohort cell (`n = 3`) in Academic mart (`k = 5`) + complementary suppression | Privacy | `FR-ANL-088`, `BR-ANL-014` | Cell `n = 3` and next-smallest cell (`n = 7`) both suppressed so row total cannot reveal `3`. | `Planned` |
| `TS-ANL-015` | Welfare dashboard (`MOD-09`) cell with `n = 8` (`k = 10` sensitive floor) | Privacy | `FR-ANL-053`, `BR-ANL-014` | Suppressed as `SUPPRESSED_SMALL_COHORT`; zero student identity exposed. | `Planned` |
| `TS-ANL-016` | Repeated overlapping filter queries attempting query-differencing attack | Privacy / Security | `FR-ANL-089`, `BR-ANL-024` | `429 Too Many Requests` + `MOD-19` inference-attack security alert. | `Planned` |
| `TS-ANL-017` | `Tier 4` export download attempted prior to `RL-N12` approval | Security / SoD | `FR-ANL-076`, `SoD-ANL-02` | `403 Forbidden`; download blocked until independent approval. | `Planned` |
| `TS-ANL-018` | Privacy middleware simulated initialization failure | Fail-Closed | `FR-ANL-096`, `BR-ANL-023` | `503 Service Unavailable` with zero payload; `SEV-1` alert raised. | `Planned` |
| `TS-ANL-019` | Crash mid-mart refresh (`PL-ANL-09`) during active dashboard load | Fault Tolerance | `FR-ANL-097`, `ERR-ANL-17` | Zero errors to dashboard viewers; prior mart served cleanly; rollback logged. | `Planned` |
| `TS-ANL-020` | Load test: `200` concurrent viewers querying pre-aggregated Executive Dashboard | Performance | `NFR-ANL-001`, `NFR-ANL-002` | `p95 <= 800ms` per KPI endpoint; zero lock contention on OLTP schemas. | `Planned` |

### 30.2 Synthetic Golden Dataset & Expected KPI Calculations

Using **100% synthetic** cohort data for synthetic department `DEPT-SYN-CS` (`Academic Year 2026-27`, `Financial Year 2026-27`):
- **Admission (`KPI-ADM-002`):** `250` formal offers issued, `10` offers revoked pre-deadline (`240` valid offers), `192` confirmed enrollments → `(192 / 240) * 100 = 80.00%`.
- **Examination (`KPI-EXAM-002`):** `180` eligible registered, `175` appeared in `PUBLISHED` batch (`5` absent), `154` passed, plus `12` in a separate `PROVISIONAL` batch (excluded) → `(154 / 175) * 100 = 88.00%`.
- **Attendance (`KPI-ATT-001`):** `1,000` scheduled student-sessions: `800` `RECORDED` (`660` present), `150` `UNMARKED`, `50` `DISPUTED` → `KPI-ATT-001 = (660 / 800) * 100 = 82.50%`, accompanied by `dq_coverage_pct = 80.00%`, `unmarked_pct = 15.00%`, `disputed_pct = 5.00%`.
- **Placement (`KPI-PLAC-001`):** `120` eligible participating students: `78` `INSTITUTIONALLY_VERIFIED` placed, `14` `SELF_REPORTED` unverified → `KPI-PLAC-001 (Verified) = (78 / 120) * 100 = 65.00%`; secondary unverified reference reported separately as `14` (`11.67%`).
- **Small-Cohort Suppression (`BR-ANL-014`):** Programme breakdown counts `{BSc: 120, MSc: 45, PhD: 3}` (total `168`). Because `PhD = 3 < 5`, `PhD` is suppressed (`SUPPRESSED`) **and** complementary suppression masks `MSc` (`SUPPRESSED`) so `168 - 120 - 45` cannot deduce `3`.

### 30.3 Acceptance Criteria (`AC-ANL-001`–`AC-ANL-012`)

| AC ID | Acceptance Criterion |
| :--- | :--- |
| `AC-ANL-001` | All `17` upstream source contracts (`MOD-01`–`MOD-17`) are registered with verified read-only boundaries and zero operational write privileges. |
| `AC-ANL-002` | All `34` canonical KPIs are registered in `KPIRegistry` with exact formulas, period types, dual approvals, and golden-dataset calculation tests passing. |
| `AC-ANL-003` | Atomic mart swaps and idempotent ingestion runs pass crash-recovery and duplicate-replay tests with zero duplicate facts. |
| `AC-ANL-004` | Financial reference marts enforce `0.00` `NUMERIC(14,2)` variance against `MOD-05` control totals before promotion. |
| `AC-ANL-005` | K-anonymity (`k >= 5` standard, `k >= 10` sensitive) and complementary cell suppression pass all privacy test vectors (`TS-ANL-014`, `TS-ANL-015`). |
| `AC-ANL-006` | RLS and CLS enforce strict department isolation and `Tier 4` financial/welfare restrictions with zero cross-tenant or IDOR leakage (`TS-ANL-012`, `TS-ANL-013`). |
| `AC-ANL-007` | Query-differencing detection throttles narrow-delta inference probes and emits `MOD-19` security alerts (`TS-ANL-016`). |
| `AC-ANL-008` | Fail-closed privacy middleware returns zero data on simulated initialization failure (`TS-ANL-018`). |
| `AC-ANL-009` | Historical KPI snapshots remain bit-for-bit reproducible after KPI version upgrades (`TS-ANL-009`). |
| `AC-ANL-010` | End-to-end lineage resolves any exported report back to upstream source schemas and ingestion run hashes (`TS-ANL-007`). |
| `AC-ANL-011` | `Tier 3`/`Tier 4` exports enforce `SoD-ANL-02` independent approval, watermarking, SHA-256 hashing, and `MOD-19` audit logging. |
| `AC-ANL-012` | `MOD-18` failure or outage produces zero measurable latency or availability impact on `MOD-01`–`MOD-17` transactional endpoints. |

## 31. Dependencies and Constraints

- **Upstream Module Readiness:** `MOD-18` depends on `MOD-08` (conformed `org_unit_id` SCD Type 2 hierarchy) and `MOD-01`/`MOD-19` (authentication, role/org claims, and central audit sink) as Phase-1 prerequisites before domain marts can ingest live data.
- **Modular Monolith & Local Termux Parity:** Must run cleanly on PostgreSQL (production) and SQLite (local Termux verification) using pure Python/FastAPI and standard SQL—no mandatory distributed cluster dependencies (Spark/Kafka/Airflow) in early phases.
- **Strict UI/UX Deferral:** No frontend dashboards, chart libraries, color systems, or layouts are permitted in this specification.
- **Zero Real Institutional Data:** Prototype builds and tests must operate exclusively on synthetic datasets.

## 32. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :--- | :--- | :--- |
| `RSK-ANL-01` | Re-identification of individuals through small cohorts or query differencing. | Medium | Critical | Enforce `k >= 5`/`10`, complementary cell suppression, differencing detector, and fail-closed middleware (`BR-ANL-014`, `BR-ANL-024`). |
| `RSK-ANL-02` | Heavy analytical queries degrading OLTP performance of `MOD-01`–`MOD-17`. | Medium | High | Strict isolation in `analytics` schema, pre-computed aggregations, query timeouts, and Phase 3 PostgreSQL read replica. |
| `RSK-ANL-03` | Upstream schema changes silently breaking analytical pipelines. | High | High | Versioned `DataSourceSchema` contracts (`PL-ANL-02`) with automated breaking-change quarantine and `RL-N03`/`RL-N12` alerting. |
| `RSK-ANL-04` | Misleading institutional comparisons across incompatible periods or KPI versions. | Medium | High | Strict `AnalyticalPeriod.period_type` enforcement and immutable `KPIVersion` snapshots (`BR-ANL-007`, `BR-ANL-008`). |
| `RSK-ANL-05` | Financial analytics diverging from authoritative `MOD-05` ledgers. | Low | Critical | Mandatory `0.00` `NUMERIC(14,2)` reconciliation gate (`BR-ANL-005`) blocking promotion on any variance. |
| `RSK-ANL-06` | Unverified self-reported placement or research claims inflating official KPIs. | Medium | High | Mandatory `verification_tier` dimension segregating `INSTITUTIONALLY_VERIFIED` from `SELF_REPORTED`/`RETRACTED` (`BR-ANL-011`). |
| `RSK-ANL-07` | Misuse of faculty/attendance analytics as punitive individual rankings. | Medium | Medium | Structural prohibition (`BR-ANL-015`) against individual instructor leaderboards; department/programme aggregation floor. |
| `RSK-ANL-08` | Incomplete attendance marking (`MOD-06`) distorting attendance KPIs. | High | Medium | Three-state attendance modeling (`RECORDED`/`UNMARKED`/`DISPUTED`) with mandatory `dq_coverage_pct` display (`BR-ANL-010`). |
| `RSK-ANL-09` | Unauthorized bulk data exfiltration via analytical exports. | Low | Critical | `SoD-ANL-02` approval gates, `50,000`-row cap, watermarking, short-lived links, and `MOD-19` audit logging. |
| `RSK-ANL-10` | Half-loaded or inconsistent dashboards visible during nightly refreshes. | Medium | Medium | Atomic shadow-to-live view/partition swap (`PL-ANL-09`) with instant rollback. |
| `RSK-ANL-11` | Cross-module entity ID drift (e.g., `MOD-08` department mergers). | Medium | Medium | Conformed `dim_org_unit` SCD Type 2 effective dating preserving historical and current roll-ups. |
| `RSK-ANL-12` | Premature over-engineering with distributed big-data stacks slowing prototype delivery. | Medium | Medium | Disciplined modular-monolith PostgreSQL/SQLite architecture with explicit scale thresholds before distributed adoption. |

## 33. Assumptions and Open Questions

### 33.1 Explicit Assumptions (`ASM-ANL-01`–`ASM-ANL-10`)

1. `ASM-ANL-01`: `MOD-18` is **Analytics & Institutional Intelligence**, `MOD-19` is **Cybersecurity, Privacy & Audit Governance**, and `SUB-AI-01` is **AI Services & Platform Integration** (reconciling the historical numbering in `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md`).
2. `ASM-ANL-02`: All `MOD-01`–`MOD-17` feeds are currently specification-stage contracts; mock synthetic adapters will be used until upstream modules are implemented.
3. `ASM-ANL-03`: Indian Financial Year (`01 April`–`31 March`) governs `MOD-05` and `MOD-15` financial periods, while Academic Years/Semesters govern `MOD-03`, `MOD-04`, `MOD-06`, and `MOD-07`.
4. `ASM-ANL-04`: `Asia/Kolkata` (`IST`, `UTC+05:30`) is the institutional reporting timezone while all persisted timestamps use ISO 8601 UTC.
5. `ASM-ANL-05`: A single university scale (`~50,000–200,000` active students/alumni) fits comfortably within PostgreSQL partitioned star-schema marts without requiring Spark/Hadoop.
6. `ASM-ANL-06`: `MOD-01` and `MOD-19` will supply signed JWT claims containing canonical `role_code` and authorized `org_unit_id` lists for RLS evaluation.
7. `ASM-ANL-07`: Statutory report templates (AISHE, NIRF, NAAC/IQAC) are prototype reference layouts requiring institutional validation against the latest official circulars before real use.
8. `ASM-ANL-08`: Default k-anonymity thresholds (`k = 5` standard; `k = 10` sensitive welfare/help-desk/feedback) are configurable upward by `RL-N12` per institutional privacy policy.
9. `ASM-ANL-09`: All numeric targets in Section 27 are initial engineering proposals to be calibrated via prototype load testing.
10. `ASM-ANL-10`: Visual dashboard design, chart components, and accessibility UI patterns will be designed in the dedicated post-specification UI/UX phase.

### 33.2 Open Research Questions (`ORQ-ANL-001`–`ORQ-ANL-012`)

| ORQ ID | Open Question Requiring Future Institutional / Technical Confirmation |
| :--- | :--- |
| `ORQ-ANL-001` | Should `UNIVERSITY_ECOSYSTEM_RESEARCH_REGISTER.md` be updated in a future maintenance release to align its historical `MOD-18`/`MOD-20` table with the finalized `MOD-02`–`MOD-20` numbering? |
| `ORQ-ANL-002` | Which official university body or committee (`MOD-17`) will serve as the formal approving authority for institutional KPI definitions and annual statutory data packs? |
| `ORQ-ANL-003` | Should `k = 10` be adopted uniformly across all academic and examination cohorts, or retained as a two-tier policy (`k = 5` academic/ops, `k = 10` welfare/feedback)? |
| `ORQ-ANL-004` | What exact multi-department co-authorship counting rule (full-count per department with university deduplication vs. fractional credit) should govern `KPI-RESEARCH-002`? |
| `ORQ-ANL-005` | Should statutory reference packs (`AISHE`, `NIRF`, `NAAC/IQAC`) align strictly to fixed reference dates (e.g., `30 September` enrollment cutoffs) via dedicated frozen snapshots? |
| `ORQ-ANL-006` | What retention duration (`7` vs. `10` years vs. permanent) is required for frozen institutional `KPIResult` snapshots and `AnalyticsQueryLog` archives under institutional records policy? |
| `ORQ-ANL-007` | At what verified data volume or concurrent-user threshold should MSU DI transition `MOD-18` reads from the primary PostgreSQL instance to a dedicated streaming read replica? |
| `ORQ-ANL-008` | What exact query-differencing overlap threshold (`max_query_overlap_ratio` and rolling window duration) balances legitimate analyst exploration against inference protection? |
| `ORQ-ANL-009` | Should `SUB-AI-01` (AI/RAG Subsystem) be restricted strictly to `Tier 1`/`Tier 2` public/internal KPI aggregates, or also support role-scoped `Tier 3` natural-language Q&A via actor-impersonated RLS? |
| `ORQ-ANL-010` | How should multi-year programme structural changes (e.g., NEP 2020 3-year vs. 4-year honours exit tracks) be normalized in `KPI-ACAD-004` (On-Time Programme Completion Rate)? |
| `ORQ-ANL-011` | Which external calendar/holiday feed (`MOD-14` or `MOD-17`) should serve as the authoritative source for business-day turnaround calculations (`KPI-ADM-003`, `KPI-GOV-002`)? |
| `ORQ-ANL-012` | Should differential privacy noise injection be evaluated as a Phase-2 enhancement for public-facing open-data institutional portals? |

## 34. Future Enhancements

1. **Streaming Read-Replica Offloading (Phase 3):** Route all `MOD-18` serving queries to a dedicated PostgreSQL read replica per `DATABASE_STRATEGY.md`.
2. **Differential Privacy for Public Open-Data Portals:** Optional calibrated noise mechanisms for `Tier 1 Public` institutional transparency portals.
3. **Governed AI-Assisted Natural-Language Analytics (`SUB-AI-01` Integration):** Allow executives and department heads to ask multilingual (EN/GU/HI) questions translated strictly into allowlisted `KPIRegistry` API calls.
4. **Early-Warning Academic Risk Modeling:** Explainable, bias-audited cohort risk indicators combining `MOD-03`, `MOD-04`, and `MOD-06` aggregates under strict ethical review.
5. **Automated Regulatory Schema Adapters:** Versioned export mappers tracking annual schema updates to AISHE Web DCF, NIRF, and NAAC/IQAC templates.

## 35. Requirements Traceability Matrix

| Foundation / Scope Area | Functional Requirements | Business Rules | Canonical KPIs | Primary Entities | API Endpoints | Planned Tests |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `FR-ANALYTICS-001` Central Architecture & Ingestion | `FR-ANL-001`–`012` | `BR-ANL-001`–`004` | `KPI-DQ-001` | `AnalyticsDataSource`, `DataIngestionJob`, `DataIngestionRun`, `AnalyticsDataMart`, `AnalyticsRefreshRun` | `#1`–`#10`, `#19`, `#43` | `TS-ANL-001`–`003`, `019` |
| Data Governance, Quality & Lineage | `FR-ANL-013`–`026` | `BR-ANL-002`, `005`, `010`, `013` | `KPI-DQ-001` | `DataSourceSchema`, `DataQualityRule`, `DataQualityResult`, `DataQualityIssue`, `DataLineageRecord`, `DataRetentionPolicy` | `#4`, `#11`–`#18`, `#46` | `TS-ANL-004`–`007` |
| KPI Catalogue & Versioning | `FR-ANL-027`–`036` | `BR-ANL-007`, `008`, `021`, `025` | All `34` KPIs | `KPIRegistry`, `KPIVersion`, `KPICalculationDefinition`, `KPIApproval`, `KPIResult`, `AnalyticalPeriod` | `#20`–`#28` | `TS-ANL-008`–`010` |
| Domain Analytics (`MOD-02`–`MOD-17`) | `FR-ANL-037`–`066` | `BR-ANL-005`, `006`, `009`–`011`, `015`, `016`, `018` | `KPI-ADM-*` through `KPI-GOV-*` | `AnalyticsDataMart`, `AnalyticsDimension`, `AnalyticsFactDefinition`, `DimensionCohortSnapshot` | `#27`, `#28`, `#30` | `TS-ANL-005`, `006`, `011` |
| Dashboards, Reporting & Exports | `FR-ANL-067`–`084` | `BR-ANL-019`, `020`, `022` | All `34` KPIs | `DashboardDefinition`, `DashboardWidgetDefinition`, `ReportDefinition`, `ReportExecution`, `ReportSchedule`, `AnalyticsExportRequest` | `#29`–`#40` | `TS-ANL-017`, `020` |
| `NFR-PRIV-001` Security, Privacy & Observability | `FR-ANL-085`–`100` | `BR-ANL-012`–`014`, `017`, `023`, `024` | `KPI-DQ-001` | `DashboardAccessPolicy`, `PrivacySuppressionPolicy`, `AnalyticsQueryLog`, `AnalyticsAuditReference`, `AnalyticsAlertEvent` | `#31`, `#32`, `#41`–`#45` | `TS-ANL-012`–`018` |

## 36. Glossary

- **AISHE:** All India Survey on Higher Education (Ministry of Education, Government of India).
- **CLS (Column-Level Security):** Access-control mechanism stripping or masking sensitive columns based on caller role.
- **DPDP Act 2023:** India's Digital Personal Data Protection Act, 2023.
- **ELT (Extract, Load, Transform):** Analytical pipeline pattern staging schema-validated extracts before running deterministic in-database transformations.
- **IDOR:** Insecure Direct Object Reference (OWASP API1:2023).
- **IQAC:** Internal Quality Assurance Cell (higher-education quality assurance unit).
- **KPI:** Key Performance Indicator.
- **NAAC:** National Assessment and Accreditation Council (India).
- **NIRF:** National Institutional Ranking Framework (Ministry of Education, India).
- **OLTP:** Online Transaction Processing (operational module databases).
- **RLS (Row-Level Security):** Access-control mechanism restricting returned rows to authorized organizational scopes (e.g., `org_unit_id`).
- **SCD:** Slowly Changing Dimension (`Type 1`, `Type 2`, `Type 3`).
- **SLA:** Service Level Agreement.
- **SoD:** Segregation of Duties.

## 37. References

| Ref ID | Title / Standard / Source | Evidence Tier | Verified URL | Access Date |
| :--- | :--- | :--- | :--- | :--- |
| `SRC-ANL-001` | ISO/IEC 25012:2008 (SQuaRE) — Data Quality Model Overview (ODI Standards Hub) | `E1` | `https://theodi.org/standards-hub/data-standards/isoiec-25012-data-quality-model/` | `2027-01-01` |
| `SRC-ANL-002` | All India Survey on Higher Education (AISHE) — Ministry of Education, Government of India | `E1` | `https://aishe.gov.in/` | `2027-01-01` |
| `SRC-ANL-003` | National Institutional Ranking Framework (NIRF) — Ministry of Education, Government of India | `E1` | `https://www.nirfindia.org/` | `2027-01-01` |
| `SRC-ANL-004` | OpenLineage — Open Framework for Data Lineage Collection and Analysis | `E1` | `https://openlineage.io/docs/` | `2027-01-01` |
| `SRC-ANL-005` | OWASP API Security Top 10 (2023 Edition) | `E1` | `https://api-security.owasp.org/editions/2023/en/0x11-t10/` | `2027-01-01` |
| `SRC-ANL-006` | IETF RFC 9457 — Problem Details for HTTP APIs | `E1` | `https://datatracker.ietf.org/doc/rfc9457/` | `2027-01-01` |
| `SRC-ANL-007` | The Digital Personal Data Protection Act, 2023 (MeitY, Government of India) | `E1` | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `2027-01-01` |
| `SRC-ANL-008` | The Maharaja Sayajirao University of Baroda — About IQAC (Public Institutional Reference) | `E1` | `https://msubaroda.ac.in/AboutIQAC` | `2027-01-01` |
| `SRC-ANL-009` | MSU DI Project Repository (`MASTER_SRS.md`, `SYSTEM_ARCHITECTURE.md`, `DATABASE_STRATEGY.md`, `PRIVACY_POLICY_DESIGN.md`, `MOD-02`–`MOD-17`) | `E4` | `https://github.com/dhundhwana-arch/MSUDI` | `2027-01-01` |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-04: Realigned `8` AI Assistant references from `SUB-AI-01` -> `SUB-AI-01`) without altering unrelated functional requirements.
