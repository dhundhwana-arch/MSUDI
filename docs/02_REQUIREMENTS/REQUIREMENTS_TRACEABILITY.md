# Requirements Traceability Matrix (RTM) — MSU DI

This matrix links each baseline requirement ID to its owning architectural component, primary security control, planned roadmap phase, verification method, and current status.

| Req ID | Owning Architecture Module | Primary Security / Governance Control | Roadmap Phase | Verification Method | Current Status |
|---|---|---|---|---|---|
| `FR-AUTH-001` | `identity_auth` | Argon2id + Rotating Refresh Tokens | Phase 4 (Auth) | Unit + Integration + Auth Security Tests | Planned |
| `FR-AUTH-002` | `identity_auth` | Scoped RBAC Policy Middleware | Phase 4 (Auth) | Policy Matrix Automated Tests | Planned |
| `FR-AUTH-003` | `identity_auth` | RFC 6238 TOTP / WebAuthn Enforcement | Phase 4 (Auth) | MFA Flow Integration Tests | Planned |
| `FR-STUDENT-001` | `student_services` | Tenant/Owner Scope Check + Audit Log | Phase 6 & 8 | API Contract + Synthetic DB Tests | Planned |
| `FR-STUDENT-002` | `student_services` | State-Machine Validation + Audit Log | Phase 8 | Workflow Integration Tests | Planned |
| `FR-FACULTY-001` | `faculty_services` | Course-Assignment Ownership Guard | Phase 6 & 8 | Authorization Boundary Tests | Planned |
| `FR-ACAD-001` | `academic_core` | Relational Foreign-Key Integrity | Phase 5 & 6 | Migration + Schema Constraint Tests | Planned |
| `FR-EXAM-001` | `examination` | Eligibility Guard + Exception Audit | Phase 8 | Rule Engine Unit + Integration Tests | Planned |
| `FR-EXAM-002` | `examination` | 3-Stage Separation of Duties + Hash Lock | Phase 8 & 10 | SoD Negative Tests + Tamper Check | Planned |
| `FR-ADMIT-001` | `admissions` | Intake Capacity Constraint + Audit | Phase 8 | Deterministic Merit Calculation Tests | Planned |
| `FR-FIN-001` | `finance_ledger` | Append-Only Ledger + Dual Approval | Phase 8 | Immutability + Reconciliation Tests | Planned |
| `FR-DEPT-001` | `department_admin` | Department-Scoped RBAC | Phase 8 | Cross-Department Isolation Tests | Planned |
| `FR-ADMIN-001` | `university_admin` | Versioned Publication Audit | Phase 8 | API + Role Permission Tests | Planned |
| `FR-RES-001` | `research_innovation` | Faculty/Ethics Workflow Guard | Phase 8 | Integration Tests | Planned |
| `FR-LIB-001` | `library_services` | Fine Event Interface to `finance_ledger` | Phase 8 | Cross-Module Event Tests | Planned |
| `FR-HOSTEL-001` | `hostel_services` | Hostel-Scoped Warden RBAC | Phase 8 | Scope Isolation Tests | Planned |
| `FR-WELFARE-001` | `student_welfare` | Confidential Field Encryption + SLA Log | Phase 8 & 10 | Privacy + Access Tests | Planned |
| `FR-COMM-001` | `notification_service` | Adapter Boundary + Delivery Audit | Phase 6 & 8 | Mock Adapter + Retry Tests | Planned |
| `FR-ANALYTICS-001` | `analytics_engine` | Anonymized Read Views (No Raw PII) | Phase 8 | Data-Leakage Verification Tests | Planned |
| `FR-AI-001` | `ai_rag_service` | Citation Enforcement + PII Exclusion Filter | Phase 9 | Groundedness + PII Redaction Tests | Planned |
| `NFR-SEC-001` | `platform_security` | TLS 1.3 + AES-256-GCM + Secret Scanner | Phase 10 & 12 | Config Audit + Security Scan | Planned |
| `NFR-SEC-002` | `audit_subsystem` | Append-Only Hash-Chained Audit Table | Phase 4 & 10 | Immutability + Log Completeness Tests | Planned |
| `NFR-PERF-001` | `core_backend` | Indexing + Caching + Async I/O | Phase 11 | Synthetic Load Testing | Planned |
| `NFR-AVAIL-001` | `operations_infra` | Health Probes + Backup/DR Plan | Phase 12 | Failover & Restore Drill | Planned |
| `NFR-ACCESS-001` | `frontend_pwa` | WCAG 2.1 AA Automated + Manual Audit | Phase 7 & 11 | Accessibility Linting + Screen Reader Check | Planned |
| `NFR-PORT-001` | `repo_tooling` | Python Stdlib Only (No Docker Required) | Phase 1 | `project_validator.py` + `unittest` | Implemented & Tested |
| `NFR-PRIV-001` | `data_governance` | Data Classification + PII Redaction | Phase 5 & 10 | Privacy Review + Redaction Tests | Planned |
| `NFR-MAINT-001` | `repo_tooling` | CI Validator Gate + JSON Schema | Phase 1 | `project_validator.py` + `unittest` | Implemented & Tested |
