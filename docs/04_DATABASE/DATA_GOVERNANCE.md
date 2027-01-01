# Data Governance & Privacy Policy — MSU DI

- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.2.0` (Phase 02 P1 Harmonization — `COR-06`)
- **Date:** `2027-01-01`
- **Status:** Harmonized Specification (Runtime Enforcement Planned; Baseline Not Yet Frozen)

## 1. Data Classification Framework

| Level | Examples | Storage & Access Controls |
| :--- | :--- | :--- |
| **Public** | Academic calendar, public circulars, course catalog, admission notifications | Open read access; integrity-protected writes |
| **Internal** | Departmental timetables, aggregated occupancy metrics, anonymous statistics | Authenticated university users only |
| **Confidential** | Student profiles, attendance records, fee ledgers, faculty workload records | RBAC + ABAC scoped access; TLS 1.3; audited reads/exports |
| **Restricted** | Password hashes, MFA secrets, government IDs, health/counseling records, unpublished exam papers/marks | Field-level AES-256-GCM encryption, strict MFA + SoD, zero inclusion in logs or AI/RAG indexes |

## 2. DPDP Act (2023) Privacy-by-Design Controls

1. **Purpose Limitation:** Personal data is collected strictly for declared academic and administrative functions.
2. **Data Minimization:** Only required attributes are stored; optional fields remain nullable and opt-in.
3. **Consent & Notice:** Clear bilingual/trilingual consent notices (English, Gujarati, Hindi) for optional welfare or notification channels.
4. **Access & Correction:** Students and faculty can inspect their own profiles and submit audited correction workflows.
5. **AI / Analytics Safeguard:** All PII is stripped or anonymized (`k >= 5` aggregation thresholds) before entering `MOD-18` analytical marts or `SUB-AI-01` (`ai_rag`) document retrieval indexes.
6. **Synthetic Data Mandate (Development):** Real university records MUST NEVER be imported into development, testing, or public repositories.

## 3. Two-Tier Audit Ownership Architecture (`COR-06` / `AUD-FND-009`)

MSU DI prohibits ad-hoc module-local security audit tables. Audit responsibility is split cleanly into two tiers:

| Tier | Owning Module & Schema | Authoritative Scope | Write & Correlation Rule |
| :--- | :--- | :--- | :--- |
| **Tier 1: Central Security, Access & Compliance Audit** | `MOD-19` (`audit` schema) | All login/logout, MFA, RBAC/ABAC grant/revoke, SoD approval/rejection, DPDP consent/DSAR, sensitive export, configuration change, and security incident events | Append-only, hash-chained `AuditEvent` records published via `MOD-20` transactional outbox; zero direct cross-schema writes from domain modules |
| **Tier 2: Domain Business Ledgers & Operational History** | Owning Domain Module (`MOD-04`, `MOD-05`, `MOD-06`, etc.) | Strictly domain-mandatory immutable business state histories: `MOD-05` double-entry `finance.ledger_entries`, `MOD-06` attendance session/correction version chains, `MOD-04` grade moderation history | Must never duplicate Tier 1 security audit records; every Tier 2 mutation emits a correlated Tier 1 `MOD-19` audit event sharing the same `correlation_id` |

## 4. Adjacent Module Ownership & Handoff Contracts (`COR-06` / `AUD-FND-010`)

To prevent duplicate financial postings, conflicting attendance writes, duplicate outbound notifications, and unauthorized direct analytics queries, the following five adjacent-module boundaries are binding across `MOD-01`–`MOD-20`:

| Adjacent Pair | Authoritative Owner (System of Record) | Dependent Consumer / Collaborator | Binding Ownership & Handoff Contract |
| :--- | :--- | :--- | :--- |
| **`MOD-05` <-> `MOD-09`** | `MOD-05` (`finance`) owns all money movement, fee ledgers, vouchers, refunds, and disbursements | `MOD-09` (`welfare`) owns scholarship schemes, eligibility verification, and award sanction decisions | `MOD-09` NEVER posts financial ledger entries or executes bank/gateway payouts directly. Upon SoD award sanction, `MOD-09` publishes an idempotent `welfare.scholarship.sanctioned` outbox event to `MOD-05`; `MOD-05` executes the ledger credit/disbursement and returns `finance.disbursement.settled` with `correlation_id`. |
| **`MOD-07` <-> `MOD-08`** | `MOD-08` (`org`) owns organizational hierarchy (`academic_faculty_id`, `department_id`), master timetables, and teaching workload allocation | `MOD-07` (`faculty`) owns the faculty operational workspace, academic activities, research profile view, and faculty document vault | `MOD-07` NEVER mutates master timetables, department rosters, or workload allocations directly. `MOD-07` consumes read-only schedule/allocation views from `MOD-08` and submits change/leave-impact requests through `MOD-08`/`MOD-17` workflows. |
| **`MOD-12` <-> `MOD-13`** | `MOD-13` (`notifications`) owns all outbound messaging channels (in-app, email, SMS, push), templates, preferences, and delivery retries | `MOD-12` (`helpdesk`) owns support tickets, SLA tracking, escalations, and knowledge base articles | `MOD-12` NEVER integrates directly with SMTP/SMS/push gateways. Ticket creation, assignment, SLA breach, and resolution events emit structured outbox payloads to `MOD-13` for templated, preference-aware delivery. |
| **`MOD-14` <-> `MOD-15`** | `MOD-14` (`events`) owns campus event logistics, venue booking, registrations, check-ins, and campus opportunities; `MOD-15` (`research`) owns research projects, grants, publications, ethics, and IP | Cross-referencing consumer in each direction | Research conferences, symposiums, or workshops sponsored by `MOD-15` use `MOD-14` via internal service contract for registration and venue logistics; `MOD-14` NEVER stores grant accounting, publication metadata, or ethics approvals. |
| **`MOD-18` <-> Domain Modules (`MOD-02`–`MOD-17`, `MOD-20`)** | `MOD-18` (`analytics`) owns all cross-module institutional BI marts, executive dashboards, and longitudinal KPIs | Domain modules own single-module operational views and transactional reports only | `MOD-18` NEVER writes to domain schemas and NEVER reads live transactional tables directly during peak load; it ingests anonymized (`k >= 5`) domain projections/events via `MOD-20`. Domain modules NEVER build competing cross-module data warehouses. |

## 5. Retention & Archival Principles (Planned)

- **Academic & Examination Records:** Long-term statutory archival as required by university ordinances.
- **Financial Ledgers (`MOD-05`):** Immutable retention aligned with statutory audit requirements.
- **Tier 1 Security & Audit Logs (`MOD-19`):** Minimum `180`-day hot/searchable retention (CERT-In awareness; formal institutional legal scope requires counsel) plus immutable cold archival.
- **Temporary Operational Data (OTP, expired sessions):** Automatic TTL purge.
