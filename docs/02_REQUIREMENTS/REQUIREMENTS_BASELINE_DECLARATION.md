# MSU DI — Requirements Baseline Declaration (`MSU-DI-REQ-BL-2.0.0`)

- **Baseline Identifier:** `MSU-DI-REQ-BL-2.0.0`
- **Authorized Release Version / Tag:** `v2.0.0-requirements-baseline` *(Authorized by Project Owner Divyesh Bambhaniya on `2027-01-01`)*
- **Baseline Date:** `2027-01-01`
- **Source Pre-Freeze Commit SHA:** `73ccb57` | **Freeze Preparation Commit SHA:** `86d6fe7` (`main`, `https://github.com/dhundhwana-arch/MSUDI`)
- **Project Owner & Developer:** Divyesh Bambhaniya
- **Institution Context:** The Maharaja Sayajirao University of Baroda (MSUB)
- **Baseline Status:** **Frozen** *(Requirements & Architecture Specification Baseline Frozen — Runtime Software Remains Planned; Zero Production Readiness Claimed)*

> **Independent Research, Planning & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This baseline covers **requirements and architectural specifications only**. Zero runtime backend/frontend code is deployed, zero security certification or production readiness is claimed, and all prototype data remains 100% synthetic.

## 1. Baseline Scope & Included Authoritative Documents

This baseline freezes the harmonized specification suite produced across Foundation (`v1.0.0`), Modules `MOD-01`–`MOD-20` + `SUB-AI-01`, Phase 01 Cross-Module Audit (`MSU-DI-AUDIT-001`), and Phase 02 P0/P1 Harmonization (`COR-01` through `COR-07`).

### 1.1 Enterprise Requirements & Governance Core

- [Master Software Requirements Specification](MASTER_SRS.md) (`v1.2.0`)
- [Functional Requirements Catalog](FUNCTIONAL_REQUIREMENTS.md)
- [Non-Functional Requirements & Three-Tier SLO Matrix](NON_FUNCTIONAL_REQUIREMENTS.md) (`v1.2.0` — all numeric SLOs explicitly labeled `Proposed Design Target — Unverified (Planned)`)
- [Requirements Traceability Matrix](REQUIREMENTS_TRACEABILITY.md) (`v1.2.0`)
- [User Roles & RBAC Matrix](USER_ROLES.md)
- [Requirements Change-Control Policy](REQUIREMENTS_CHANGE_CONTROL_POLICY.md) (`v1.0.0`)
- [Database Strategy — 21 Canonical Schemas & Single `UUIDv7` Standard](../04_DATABASE/DATABASE_STRATEGY.md) (`v1.2.0`)
- [Data Governance — Two-Tier Audit & 5 Adjacent Module Handoff Contracts](../04_DATABASE/DATA_GOVERNANCE.md) (`v1.2.0`)
- [Requirements JSON Schema](../../schemas/requirements.schema.json)
- [Release & Baseline Integrity Record](../../releases/REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md)

### 1.2 Complete 20-Module & Supporting Subsystem Specifications (`21` Documents)

| ID | Authoritative Specification | Canonical Schema | Primary API Prefix |
| :--- | :--- | :--- | :--- |
| `MOD-01` | [MODULE_01_FOUNDATION_IDENTITY_ACCESS.md](MODULE_01_FOUNDATION_IDENTITY_ACCESS.md) | `iam` | `/api/v1/auth/*`, `/api/v1/iam/*` |
| `MOD-02` | [MODULE_02_ADMISSION_MANAGEMENT.md](MODULE_02_ADMISSION_MANAGEMENT.md) | `admissions` | `/api/v1/admissions/*` |
| `MOD-03` | [MODULE_03_ACADEMIC_MANAGEMENT.md](MODULE_03_ACADEMIC_MANAGEMENT.md) | `academic` | `/api/v1/academics/*` |
| `MOD-04` | [MODULE_04_EXAMINATION_MANAGEMENT.md](MODULE_04_EXAMINATION_MANAGEMENT.md) | `exam` | `/api/v1/exams/*` |
| `MOD-05` | [MODULE_05_FEE_FINANCIAL_MANAGEMENT.md](MODULE_05_FEE_FINANCIAL_MANAGEMENT.md) | `finance` | `/api/v1/finance/*` |
| `MOD-06` | [MODULE_06_ATTENDANCE_MANAGEMENT.md](MODULE_06_ATTENDANCE_MANAGEMENT.md) | `attendance` | `/api/v1/attendance/*` |
| `MOD-07` | [MODULE_07_FACULTY_PROFESSOR_PORTAL.md](MODULE_07_FACULTY_PROFESSOR_PORTAL.md) | `faculty` | `/api/v1/faculty/*` |
| `MOD-08` | [MODULE_08_DEPARTMENT_MANAGEMENT.md](MODULE_08_DEPARTMENT_MANAGEMENT.md) | `org` | `/api/v1/departments/*` |
| `MOD-09` | [MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md](MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md) | `welfare` | `/api/v1/welfare/*` |
| `MOD-10` | [MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md](MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md) | `campus` | `/api/v1/campus/*` |
| `MOD-11` | [MODULE_11_LIBRARY_MANAGEMENT.md](MODULE_11_LIBRARY_MANAGEMENT.md) | `library` | `/api/v1/library/*` |
| `MOD-12` | [MODULE_12_STUDENT_HELP_DESK.md](MODULE_12_STUDENT_HELP_DESK.md) | `helpdesk` | `/api/v1/helpdesk/*` |
| `MOD-13` | [MODULE_13_NOTIFICATIONS_COMMUNICATION.md](MODULE_13_NOTIFICATIONS_COMMUNICATION.md) | `notifications` | `/api/v1/notifications/*` |
| `MOD-14` | [MODULE_14_EVENTS_OPPORTUNITIES.md](MODULE_14_EVENTS_OPPORTUNITIES.md) | `events` | `/api/v1/events/*` |
| `MOD-15` | [MODULE_15_RESEARCH_INNOVATION.md](MODULE_15_RESEARCH_INNOVATION.md) | `research` | `/api/v1/research/*` |
| `MOD-16` | [MODULE_16_ALUMNI_PLACEMENT.md](MODULE_16_ALUMNI_PLACEMENT.md) | `alumni_placement` | `/api/v1/alumni/*`, `/api/v1/placements/*` |
| `MOD-17` | [MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md](MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md) | `governance` | `/api/v1/governance/*` |
| `MOD-18` | [MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md](MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md) | `analytics` | `/api/v1/analytics/*` |
| `MOD-19` | [MODULE_19_SECURITY_PRIVACY_AUDIT.md](MODULE_19_SECURITY_PRIVACY_AUDIT.md) | `security`, `audit` | `/api/v1/security/*`, `/api/v1/audit/*`, `/api/v1/privacy/*` |
| `MOD-20` | [MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md](MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md) | `integration` | `/api/v1/integrations/*`, `/api/v1/gateway/*` |
| `SUB-AI-01` | [SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md](SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md) | `ai_rag` | `/api/v1/ai-assistant/*` |

### 1.3 Audit & Harmonization Evidence Records

- [Comprehensive Architecture Audit Report (`MSU-DI-AUDIT-001`)](../10_CROSS_MODULE_AUDIT/01_COMPREHENSIVE_ARCHITECTURE_AUDIT_REPORT.md)
- [Architecture Gap Register (`AUD-FND-001`–`AUD-FND-019`)](../10_CROSS_MODULE_AUDIT/06_ARCHITECTURE_GAP_REGISTER.md)
- [Phase 02 P0 Harmonization Change Log (`COR-01`–`COR-04`, commit `3b2c889`)](../10_CROSS_MODULE_AUDIT/10_PHASE_02_HARMONIZATION_CHANGE_LOG.md)
- [Phase 02 P1 Harmonization Change Log (`COR-05`–`COR-07`, commit `73ccb57`)](../10_CROSS_MODULE_AUDIT/11_PHASE_02_P1_HARMONIZATION_CHANGE_LOG.md)

## 2. Explicit Exclusions

The following items are **strictly excluded** from `MSU-DI-REQ-BL-2.0.0`:

1. **Runtime Implementation Code:** Backend FastAPI services, database migrations, frontend Next.js/PWA applications, and `SUB-AI-01` RAG pipelines remain `Planned` for future implementation phases.
2. **Visual UI/UX Design:** Color palettes, layouts, typography systems, wireframes, and visual component libraries remain deferred pending Project Owner UI/UX specification.
3. **Optional Tooling Enhancement (`COR-08`):** Automated cross-module architecture checks (`--architecture-checks` in `tools/project_validator.py`) are **explicitly deferred** by Project Owner decision and are not part of this milestone.
4. **Live Institutional Integrations & Real Data:** University SSO, NAD/ABC, payment gateways, SMS/SMTP relays, and real student/faculty records are excluded and remain `Requires Institutional Authorization`.

## 3. Freeze Readiness Verification Summary

| Freeze Condition | Verification Evidence | Status |
| :--- | :--- | :---: |
| All P0/P1 findings resolved (`14/14`) | `AUD-FND-001`–`004`, `008` (`commit 3b2c889`); `AUD-FND-005`–`007`, `009`–`011`, `013`, `014`, `017` (`commit 73ccb57`) | **Verified** |
| Zero unresolved Critical or High findings | Verified against `06_ARCHITECTURE_GAP_REGISTER.md` (`0` Critical open, `0` High open) | **Verified** |
| All 20 modules + `SUB-AI-01` present & consistent | All `21` specification documents verified present and indexed in `MASTER_SRS.md` and `REQUIREMENTS_TRACEABILITY.md` | **Verified** |
| Cross-module architectural consistency | `21` canonical schemas, single `UUIDv7` (RFC 9562) PK standard, `academic_faculty_id` vs `employee_id`, `0` API collisions, RFC 9457 error envelopes, Two-Tier Audit, 5 adjacent handoff contracts, Three-Tier SLO Matrix (`Proposed Design Target — Unverified (Planned)`) | **Verified** |
| Remaining P2 findings & observations preserved | `AUD-FND-012`, `015`, `016` and `AUD-FND-018`, `019` preserved as `OPEN` in `06_ARCHITECTURE_GAP_REGISTER.md` | **Verified** |
| Validator & regression tests pass | `tools/project_validator.py --strict-clean` (`PASS`, `0` errors, `0` warnings) and `unittest` (`11/11` `OK`) | **Verified** |

## 4. Remaining Known Limitations & Preserved Open Items

- **Preserved Open P2 Findings (`3`):**
  - `AUD-FND-012` (Medium): Uneven formal `WF-*` / `BR-*` numbering across modules.
  - `AUD-FND-015` (Medium): Optional `--architecture-checks` validator rules in `tools/project_validator.py` (**`COR-08` explicitly deferred**).
  - `AUD-FND-016` (Low): Cross-module `FR-*` prefix variance (documented in `08_AUDIT_TRACEABILITY_INDEX.md`; existing valid IDs preserved).
- **Preserved Open Observations (`2`):** `AUD-FND-018` (Modular Monolith Readiness), `AUD-FND-019` (Termux Prototype & SQLite Parity).
- **Unverified Runtime Targets:** All runtime performance, availability, RPO, and RTO targets in `NON_FUNCTIONAL_REQUIREMENTS.md` remain `Proposed Design Target — Unverified (Planned)` until empirical benchmarking on synthetic environments.
