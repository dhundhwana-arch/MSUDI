# MSU DI — MODULE DEPENDENCY MATRIX (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. Module Dependency Graph (Existing Documented Architecture)

### Diagram 2 — Module Dependency Graph (Actual Repo Identities, Highlighting `MOD-20` Drift)
```mermaid
flowchart TB
    M01["MOD-01: IAM (No Standalone Spec)"]
    M02["MOD-02: Admissions"] --> M01
    M03["MOD-03: Academic"] --> M01
    M03 --> M02
    M04["MOD-04: Examinations"] --> M03
    M04 --> M06["MOD-06: Attendance"]
    M05["MOD-05: Finance & Fees"] --> M02
    M05 --> M03
    M06 --> M03
    M07["MOD-07: Faculty Portal"] --> M03
    M07 --> M06
    M07 --> M04
    M08["MOD-08: Department Mgmt"] --> M03
    M08 --> M07
    M09["MOD-09: Scholarship & Welfare"] --> M03
    M09 --> M05
    M10["MOD-10: Hostel & Campus"] --> M03
    M10 --> M05
    M11["MOD-11: Library"] --> M03
    M11 --> M05
    M12["MOD-12: Student Help Desk"] --> M03
    M12 --> M13["MOD-13: Notifications"]
    M14["MOD-14: Events & Opportunities"] --> M13
    M15["MOD-15: Research & Innovation"] --> M07
    M15 --> M05
    M16["MOD-16: Alumni & Placement"] --> M03
    M16 --> M04
    M17["MOD-17: Governance"] --> M08
    M18["MOD-18: Analytics"] -.->|"Read-Only Feeds"| M02
    M18 -.-> M03
    M18 -.-> M04
    M18 -.-> M05
    M19["MOD-19: Security & Audit"] <-->|"Policies & Audit"| M01
    M20["MOD-20: Integration & Gateway"] --> M01
    M20 <--> M19
    M20 -.->|"AUD-FND-001: Misaligned Mapping"| M04
```

## 2. Complete 20-Module Direct & Indirect Dependency Matrix

| Module | Direct Upstream Dependencies | Indirect Dependencies | Dependency Purpose | Producer / Consumer Role | Direction | Missing / Conflicting Contracts |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `MOD-01` | `MOD-19` (Security Policy), `MOD-20` (OIDC/SAML ACL) | `MOD-17` (Policy) | Identity, JWT/JWKS, RBAC/ABAC, MFA, Sessions | Producer of auth/claims; consumer of security policies | Bidirectional (async revocations) | Missing standalone `MODULE_01_*.md` (`AUD-FND-002`). |
| `MOD-02` | `MOD-01`, `MOD-05`, `MOD-13`, `MOD-19`, `MOD-20` | `MOD-08`, `MOD-17` | Application intake, fee payment, merit admission | Producer of admitted applicants (`MOD-03`) | Downstream -> `MOD-03` | Canonical `applicant_id` -> `student_id` handoff (`AUD-FND-007`). |
| `MOD-03` | `MOD-01`, `MOD-02`, `MOD-08`, `MOD-19` | `MOD-17` | Authoritative student enrollment, courses, curriculum | Core Producer for `MOD-04`–`MOD-18` | Fan-out Producer | None critical; needs canonical UUID standard (`AUD-FND-007`). |
| `MOD-04` | `MOD-01`, `MOD-03`, `MOD-06`, `MOD-07`, `MOD-19`, `MOD-20` | `MOD-05` (Exam Fees) | Exam schedules, attendance eligibility, marks, results | Producer of results/graduation (`MOD-03`, `MOD-16`, `MOD-18`) | Consumer of `MOD-03`/`MOD-06`; Producer to `MOD-16`/`MOD-18` | `MOD-20` mislabeled `MOD-04` as SIS (`AUD-FND-001`). |
| `MOD-05` | `MOD-01`, `MOD-02`, `MOD-03`, `MOD-19`, `MOD-20` | `MOD-09`, `MOD-10`, `MOD-11` | Fee ledgers, invoices, receipts, payment gateway reconciliation | Authoritative financial ledger Producer | Consumer of `MOD-20` payment ACL; Producer of payment events | `MOD-20` mislabeled `MOD-05` as HR & routed payments to `MOD-09` (`AUD-FND-001`). |
| `MOD-06` | `MOD-01`, `MOD-03`, `MOD-07`, `MOD-13`, `MOD-19` | `MOD-08` | Session attendance, shortage alerts, exam eligibility | Producer of eligibility status to `MOD-04` | Consumer of `MOD-03`; Producer to `MOD-04`/`MOD-13` | Local hash-chained audit vs `MOD-19` (`AUD-FND-009`). |
| `MOD-07` | `MOD-01`, `MOD-03`, `MOD-04`, `MOD-06`, `MOD-08`, `MOD-19` | `MOD-13`, `MOD-15` | Faculty workspace, teaching loads, marks/attendance entry | Consumer/Orchestrator across `MOD-03`/`MOD-04`/`MOD-06` | Portal Consumer | `MOD-20` mislabeled `MOD-07` as LMS (`AUD-FND-001`); workload boundary with `MOD-08` (`AUD-FND-010`). |
| `MOD-08` | `MOD-01`, `MOD-03`, `MOD-07`, `MOD-17`, `MOD-19` | `MOD-18` | Faculty/department org hierarchy, workload allocation | Producer of org structure (`faculty_id`, `department_id`) | Upstream Org Producer | `MOD-20` mislabeled `MOD-08` as Examinations (`AUD-FND-001`). |
| `MOD-09` | `MOD-01`, `MOD-03`, `MOD-05`, `MOD-13`, `MOD-19` | `MOD-04`, `MOD-06` | Scholarship eligibility, welfare grants, student support | Producer of award approvals -> `MOD-05` disbursement | Consumer of `MOD-03`; Producer to `MOD-05` | `MOD-20` mislabeled `MOD-09` as Finance (`AUD-FND-001`); disbursement boundary (`AUD-FND-010`). |
| `MOD-10` | `MOD-01`, `MOD-03`, `MOD-05`, `MOD-13`, `MOD-19` | `MOD-09`, `MOD-17` | Hostel rooms, mess, campus facility operations | Consumer of student & fee status | Consumer -> `MOD-03`/`MOD-05` | Schema name `campus` vs `hostel` in `MOD-20` (`AUD-FND-006`). |
| `MOD-11` | `MOD-01`, `MOD-03`, `MOD-05`, `MOD-07`, `MOD-13`, `MOD-19` | `MOD-18` | Library catalog, circulation, fines, digital resources | Consumer of student/faculty identity; fine events to `MOD-05` | Consumer -> `MOD-03`/`MOD-05` | Flat `/api/v1/catalogue` prefix (`AUD-FND-008`). |
| `MOD-12` | `MOD-01`, `MOD-03`, `MOD-13`, `MOD-19` | All domain modules (handoffs) | Student support tickets, SLAs, knowledge base | Consumer of identity; Producer of escalation events | Horizontal Support Layer | `MOD-20` mislabeled `MOD-12` as Campus Operations (`AUD-FND-001`); flat API prefixes (`AUD-FND-008`). |
| `MOD-13` | `MOD-01`, `MOD-19`, `MOD-20` | All modules (`MOD-02`–`MOD-17`) | Multi-channel templates, preferences, delivery orchestration | Event Consumer from all modules; Producer to `MOD-20` SMS/Email ACL | Async Fan-In Consumer | Flat `/api/v1/announcements` prefix (`AUD-FND-008`). |
| `MOD-14` | `MOD-01`, `MOD-03`, `MOD-08`, `MOD-13`, `MOD-19` | `MOD-18`, `ai_rag_service` | Campus events, registrations, verified opportunities | Producer of event/opportunity feeds | Domain Producer | **Critical** `/api/v1/opportunities` collision with `MOD-16` (`AUD-FND-004`). |
| `MOD-15` | `MOD-01`, `MOD-05`, `MOD-07`, `MOD-08`, `MOD-17`, `MOD-19` | `MOD-13`, `MOD-18` | Grants, publications, IP/patents, innovation projects | Producer of research outputs & grant financial triggers | Domain Producer | Flat API prefixes (`datasets`, `ip`, `innovation`) (`AUD-FND-008`). |
| `MOD-16` | `MOD-01`, `MOD-03`, `MOD-04`, `MOD-13`, `MOD-19`, `MOD-20` | `MOD-18` | Alumni directory, mentorship, employer placement drives | Consumer of graduation (`MOD-04`); Producer of placement events | Consumer -> `MOD-04`; Partner Producer | **Critical** `/api/v1/opportunities` collision (`AUD-FND-004`); unscoped `/applications` (`AUD-FND-008`). |
| `MOD-17` | `MOD-01`, `MOD-08`, `MOD-13`, `MOD-19` | All modules (policy governance) | Institutional policies, committees, resolutions, approvals | Governance Producer (approvals for `MOD-20` connectors) | Cross-Cutting Governance | AI reference points to `MOD-20` (`AUD-FND-003`). |
| `MOD-18` | `MOD-01`, `MOD-19`, `MOD-20`, plus read feeds from `MOD-02`–`MOD-17` | None | KPIs, analytical marts, executive institutional intelligence | Strictly Read-Only Consumer across ecosystem | Terminal Fan-In Consumer | No formal `WF-*` IDs (`AUD-FND-012`); `MOD-20` AI ref (`AUD-FND-003`). |
| `MOD-19` | `MOD-01`, `MOD-17`, `MOD-20` | All modules (`MOD-02`–`MOD-18`) | Security policies, DPDP consent, immutable `audit` store, incidents | Policy Producer & Central Audit Consumer | Cross-Cutting Security Plane | Local module audit overlap (`AUD-FND-009`); `MOD-20` AI ref (`AUD-FND-003`). |
| `MOD-20` | `MOD-01`, `MOD-17`, `MOD-19` | All modules (`MOD-02`–`MOD-18`, `ai_rag_service`) | API Gateway, OpenAPI registry, outbox/DLQ, external ACL, webhooks | Infrastructure Mediator & Telemetry Producer (`MOD-18`) | Cross-Cutting Edge & Bus Plane | **Critical** `MOD-04`–`MOD-12` misnumbering (`AUD-FND-001`). |

## 3. Circular Dependency Assessment

- **Synchronous Circular Dependencies:** **Zero confirmed hard synchronous cycles** among core domain modules (`MOD-02` -> `MOD-03` -> `MOD-04`/`MOD-06` -> `MOD-16`).
- **Controlled Asynchronous Bidirectional Flows (Non-Circular):**
  - `MOD-01` <-> `MOD-19` <-> `MOD-20`: `MOD-01` issues tokens; `MOD-20` verifies tokens and emits audit events to `MOD-19`; `MOD-19` pushes kill-switch/revocation events back to `MOD-20` asynchronously.
  - `MOD-05` <-> `MOD-09`: `MOD-09` requests scholarship disbursement via `MOD-05` API/event; `MOD-05` posts ledger entry and emits `finance.disbursement.settled` back to `MOD-09`.
- **High-Fan-In / High-Dependency Modules:** `MOD-01` (depended on by `19` modules), `MOD-03` (depended on by `14` modules), `MOD-19` (interacts with `19` modules), `MOD-20` (mediates `19` modules + `ai_rag_service`), and `MOD-13` (consumes events from `16` modules).
