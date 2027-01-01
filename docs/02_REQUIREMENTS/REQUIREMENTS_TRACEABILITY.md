# Requirements Traceability Matrix (RTM) — MSU DI

- **Project:** MSU DI (MSU Digital Infrastructure)
- **Version:** `1.2.0` (Phase 02 P1 Harmonization — `COR-07`)
- **Date:** `2027-01-01`
- **Status:** Harmonized Specification (Runtime Implementation Planned; Baseline Not Yet Frozen)

## 1. Enterprise Baseline Requirements Traceability (Preserved `FR-*` & `NFR-*` IDs)

| Req ID | Architecture Module / Subsystem | Primary Doc / Design Reference | Security / Quality Control | Target Phase | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `FR-AUTH-001` | `MOD-01` (`iam`) | `MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` | Argon2id, HttpOnly/Secure tokens, Tier 1 audit | Phase 4 | Planned |
| `FR-AUTH-002` | `MOD-01` (`iam`) | `USER_ROLES.md`, `MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` | RBAC + ABAC org-unit scope checks | Phase 4 | Planned |
| `FR-AUTH-003` | `MOD-01` (`iam`) | `SECURITY_ARCHITECTURE.md`, `MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` | Mandatory TOTP/WebAuthn MFA | Phase 4 | Planned |
| `FR-STUDENT-001` | `MOD-03` (`academic`) | `MODULE_03_ACADEMIC_MANAGEMENT.md` | Scoped profile access, synthetic data | Phase 5 | Planned |
| `FR-STUDENT-002` | `MOD-03` (`academic`) | `MODULE_03_ACADEMIC_MANAGEMENT.md` | Enrollment integrity constraints | Phase 5 | Planned |
| `FR-FACULTY-001` | `MOD-06`/`MOD-07` (`attendance`/`faculty`) | `MODULE_06_ATTENDANCE_MANAGEMENT.md`, `MODULE_07_FACULTY_PROFESSOR_PORTAL.md` | Faculty-to-course ABAC check | Phase 5 | Planned |
| `FR-ACAD-001` | `MOD-03` (`academic`) | `MODULE_03_ACADEMIC_MANAGEMENT.md` | Referential integrity, change audit | Phase 5 | Planned |
| `FR-EXAM-001` | `MOD-04` (`exam`) | `MODULE_04_EXAMINATION_MANAGEMENT.md` | Eligibility validation, anti-tamper hash | Phase 6 | Planned |
| `FR-EXAM-002` | `MOD-04` (`exam`) | `MODULE_04_EXAMINATION_MANAGEMENT.md`, `THREAT_MODEL.md` | Separation of Duties (SoD), MFA, Tier 1+2 audit | Phase 6 | Planned |
| `FR-ADMIT-001` | `MOD-02` (`admissions`) | `MODULE_02_ADMISSION_MANAGEMENT.md` | Document checksums, merit audit, RFC 9457 | Phase 6 | Planned |
| `FR-FIN-001` | `MOD-05` (`finance`) | `MODULE_05_FEE_FINANCIAL_MANAGEMENT.md`, `DATA_GOVERNANCE.md` | Immutable double-entry ledger, mock gateway | Phase 6 | Planned |
| `FR-DEPT-001` | `MOD-08` (`org`) | `MODULE_08_DEPARTMENT_MANAGEMENT.md` | HOD role scope, approval trail | Phase 7 | Planned |
| `FR-ADMIN-001` | `MOD-17` (`governance`) | `MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md` | Signed circulars, admin audit | Phase 7 | Planned |
| `FR-RES-001` | `MOD-15` (`research`) | `MODULE_15_RESEARCH_INNOVATION.md` | Project RBAC, ethics gate | Phase 8 | Planned |
| `FR-LIB-001` | `MOD-11` (`library`) | `MODULE_11_LIBRARY_MANAGEMENT.md` | Circulation log, `MOD-05` fine ledger link | Phase 8 | Planned |
| `FR-HOSTEL-001` | `MOD-10` (`campus`) | `MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md` | Warden scope, occupancy integrity | Phase 8 | Planned |
| `FR-WELFARE-001` | `MOD-09` (`welfare`) | `MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md`, `DATA_GOVERNANCE.md` | Restricted privacy class, `MOD-05` disbursement handoff | Phase 8 | Planned |
| `FR-COMM-001` | `MOD-13` (`notifications`) | `MODULE_13_NOTIFICATIONS_COMMUNICATION.md` | Rate limits, delivery audit | Phase 7 | Planned |
| `FR-ANALYTICS-001` | `MOD-18` (`analytics`) | `MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md` | PII stripping, `k >= 5` aggregation | Phase 9 | Planned |
| `FR-AI-001` | `SUB-AI-01` (`ai_rag`) | `SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md` | Public/authorized corpus only, mandatory citations | Phase 9 | Planned |
| `NFR-SEC-001` | Platform-wide (`MOD-19`) | `SECURITY_ARCHITECTURE.md`, `MODULE_19_SECURITY_PRIVACY_AUDIT.md` | TLS 1.3, AES-256-GCM, Argon2id | Phase 4 | Planned |
| `NFR-SEC-002` | `MOD-19` (`audit`) | `MODULE_19_SECURITY_PRIVACY_AUDIT.md`, `DATABASE_STRATEGY.md` | Tier 1 append-only hash-chained audit | Phase 4 | Planned |
| `NFR-PERF-001` | Platform-wide (`MOD-20`) | `NON_FUNCTIONAL_REQUIREMENTS.md` | Synthetic load benchmarks (`Proposed Design Target`) | Phase 10 | Planned |
| `NFR-AVAIL-001` | Platform-wide | `NON_FUNCTIONAL_REQUIREMENTS.md`, `BACKUP_AND_RECOVERY.md` | Three-Tier SLO Matrix (`Proposed Design Target`) | Phase 11 | Planned |
| `NFR-ACCESS-001` | Frontend PWA | `APPLICATION_ARCHITECTURE.md` | WCAG 2.1 AA audits | Phase 7 | Planned |
| `NFR-PORT-001` | Foundation & Prototype | `tools/project_validator.py` | Termux Python 3 execution | Phase 1 | Implemented & Tested |
| `NFR-MAINT-001` | Foundation & CI | `tests/test_project_validator.py` | Automated validator & schema check | Phase 1 | Implemented & Tested |
| `NFR-PRIV-001` | Platform-wide (`MOD-19`) | `DATA_GOVERNANCE.md`, `PRIVACY_DESIGN.md` | DPDP controls, PII redaction | Phase 4 | Planned |

## 2. Complete 20-Module + `SUB-AI-01` Specification Traceability Matrix (`COR-07` / `AUD-FND-005`)

| ID | Specification File | Canonical Schema | Primary Key Standard | API Prefix | SLO Tier | Audit Alignment |
| :--- | :--- | :--- | :---: | :--- | :---: | :--- |
| `MOD-01` | `MODULE_01_FOUNDATION_IDENTITY_ACCESS.md` | `iam` | `UUIDv7` | `/api/v1/auth/*`, `/api/v1/iam/*` | Tier 0 | `COR-02`, `COR-05`, `COR-06` |
| `MOD-02` | `MODULE_02_ADMISSION_MANAGEMENT.md` | `admissions` | `UUIDv7` | `/api/v1/admissions/*` | Tier 1 | `COR-05`, `COR-07` (RFC 9457) |
| `MOD-03` | `MODULE_03_ACADEMIC_MANAGEMENT.md` | `academic` | `UUIDv7` | `/api/v1/academics/*` | Tier 1 | `COR-05` |
| `MOD-04` | `MODULE_04_EXAMINATION_MANAGEMENT.md` | `exam` | `UUIDv7` | `/api/v1/exams/*` | Tier 0 | `COR-05`, `COR-06` (Tier 2 moderation) |
| `MOD-05` | `MODULE_05_FEE_FINANCIAL_MANAGEMENT.md` | `finance` | `UUIDv7` | `/api/v1/finance/*` | Tier 0 | `COR-05`, `COR-06` (Tier 2 ledger, `MOD-09` handoff) |
| `MOD-06` | `MODULE_06_ATTENDANCE_MANAGEMENT.md` | `attendance` | `UUIDv7` | `/api/v1/attendance/*` | Tier 1 | `COR-05`, `COR-06` (Tier 2 history) |
| `MOD-07` | `MODULE_07_FACULTY_PROFESSOR_PORTAL.md` | `faculty` | `UUIDv7` | `/api/v1/faculty/*` | Tier 1 | `COR-05` (`employee_id`), `COR-06` (`MOD-08` handoff) |
| `MOD-08` | `MODULE_08_DEPARTMENT_MANAGEMENT.md` | `org` | `UUIDv7` | `/api/v1/departments/*` | Tier 1 | `COR-05` (`academic_faculty_id`), `COR-06` |
| `MOD-09` | `MODULE_09_SCHOLARSHIP_STUDENT_WELFARE.md` | `welfare` | `UUIDv7` | `/api/v1/welfare/*` | Tier 1 | `COR-05`, `COR-06` (`MOD-05` handoff) |
| `MOD-10` | `MODULE_10_HOSTEL_CAMPUS_MANAGEMENT.md` | `campus` | `UUIDv7` | `/api/v1/campus/*` | Tier 1 | `COR-05` |
| `MOD-11` | `MODULE_11_LIBRARY_MANAGEMENT.md` | `library` | `UUIDv7` | `/api/v1/library/*` | Tier 1 | `COR-03`, `COR-05` |
| `MOD-12` | `MODULE_12_STUDENT_HELP_DESK.md` | `helpdesk` | `UUIDv7` | `/api/v1/helpdesk/*` | Tier 2 | `COR-03`, `COR-04`, `COR-06` (`MOD-13` handoff) |
| `MOD-13` | `MODULE_13_NOTIFICATIONS_COMMUNICATION.md` | `notifications` | `UUIDv7` | `/api/v1/notifications/*` | Tier 1 | `COR-03`, `COR-04`, `COR-06` |
| `MOD-14` | `MODULE_14_EVENTS_OPPORTUNITIES.md` | `events` | `UUIDv7` | `/api/v1/events/*` | Tier 2 | `COR-03`, `COR-04`, `COR-06` (`MOD-15` handoff) |
| `MOD-15` | `MODULE_15_RESEARCH_INNOVATION.md` | `research` | `UUIDv7` | `/api/v1/research/*` | Tier 2 | `COR-03`, `COR-04`, `COR-06` |
| `MOD-16` | `MODULE_16_ALUMNI_PLACEMENT.md` | `alumni_placement` | `UUIDv7` | `/api/v1/alumni/*`, `/api/v1/placements/*` | Tier 2 | `COR-03`, `COR-04`, `COR-05` |
| `MOD-17` | `MODULE_17_GOVERNANCE_INSTITUTIONAL_ADMINISTRATION.md` | `governance` | `UUIDv7` | `/api/v1/governance/*` | Tier 2 | `COR-04`, `COR-05` |
| `MOD-18` | `MODULE_18_ANALYTICS_INSTITUTIONAL_INTELLIGENCE.md` | `analytics` | `UUIDv7` | `/api/v1/analytics/*` | Tier 2 | `COR-04`, `COR-06` (read-only marts) |
| `MOD-19` | `MODULE_19_SECURITY_PRIVACY_AUDIT.md` | `security`, `audit` | `UUIDv7` | `/api/v1/security/*`, `/api/v1/audit/*`, `/api/v1/privacy/*` | Tier 0 | `COR-04`, `COR-06` (Tier 1 audit owner) |
| `MOD-20` | `MODULE_20_INTEGRATION_INTEROPERABILITY_API_GATEWAY.md` | `integration` | `UUIDv7` | `/api/v1/integrations/*`, `/api/v1/gateway/*` | Tier 0 | `COR-01`, `COR-03`, `COR-04`, `COR-05` |
| `SUB-AI-01` | `SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md` | `ai_rag` | `UUIDv7` | `/api/v1/ai-assistant/*` | Tier 2 | `COR-04`, `COR-05` |
