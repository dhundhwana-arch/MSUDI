# User Roles & RBAC Persona Matrix — MSU DI

MSU DI implements **Role-Based Access Control (RBAC)** augmented with **organizational scoping** (Faculty, Department, Program, Hostel, or Academic Term). Roles follow the **Principle of Least Privilege** and **Separation of Duties**.

## 1. Role Taxonomy

| Role Code | Role Name | Primary Scope | MFA Required | Core Permitted Actions (Planned) | Explicit Restrictions |
|---|---|---|---|---|---|
| `ROLE_GUEST` | Guest / Public Visitor | Public | No | View public notices, academic catalog, admission info | No access to internal/student/staff data |
| `ROLE_APPLICANT` | Admission Applicant | Own application | Optional | Submit application, upload synthetic docs, check status | Cannot view other applicants or merit controls |
| `ROLE_STUDENT` | Student | Own records | Recommended | View timetable, attendance, results, fee ledger, library, hostel, welfare requests | Read-only on grades/ledger; cannot access other students |
| `ROLE_FACULTY` | Faculty Member | Assigned courses & advisees | Recommended | Mark attendance, enter internal marks, manage course materials, log research | Cannot publish final exam results or alter fee ledgers |
| `ROLE_HOD` | Head of Department / Dept Admin | Own department | Yes | Approve course allocations, review dept requests, view dept analytics | Cannot access other departments or university-wide RBAC |
| `ROLE_EXAM_OFFICER` | Examination Officer | Assigned exam cycle | Yes | Configure exam schedules, verify hall tickets, moderate marks | Cannot both enter raw marks and publish final results |
| `ROLE_EXAM_CONTROLLER` | Controller of Examinations | University exam domain | Yes | Final sign-off and cryptographic lock of published results | Cannot alter raw student enrollment or fee ledgers |
| `ROLE_FINANCE_OFFICER` | Finance / Accounts Officer | Financial domain | Yes | Define fee heads, reconcile payments, issue receipts | Reversals/refunds require dual approval; no grade access |
| `ROLE_ADMISSION_OFFICER` | Admission Officer | Admission cycle | Yes | Verify applicant documents, generate merit lists, allot seats | Cannot modify post-enrollment academic grades |
| `ROLE_LIBRARIAN` | Library Officer | Library domain | Optional | Manage catalog, circulation, reservations, overdue notices | No access to exam or personal welfare records |
| `ROLE_HOSTEL_WARDEN` | Hostel Warden | Assigned hostel(s) | Optional | Manage room allotments, attendance/leave, maintenance tickets | Scoped strictly to assigned hostel unit |
| `ROLE_WELFARE_OFFICER` | Student Welfare Officer | Welfare domain | Yes | Process scholarships, handle confidential grievances | Strict confidentiality; no financial settlement authority |
| `ROLE_EXECUTIVE` | University Leadership | Institution-wide (Aggregated) | Yes | View anonymized institutional analytics and compliance summaries | Read-only; no raw individual PII mutation |
| `ROLE_SYS_ADMIN` | System / Security Administrator | Platform infrastructure | Yes | Manage role assignments, security settings, health & audit exports | Cannot silently alter academic grades or financial ledgers; all actions audited |

## 2. Separation of Duties (SoD) Matrix

To mitigate insider threats (see [Threat Model](../05_SECURITY/THREAT_MODEL.md)), the following role combinations are mutually exclusive for a single transaction:

1. **Examination Integrity:** Marks Entry (`ROLE_FACULTY` / Entry Clerk) $\neq$ Marks Moderation (`ROLE_EXAM_OFFICER`) $\neq$ Final Result Publication (`ROLE_EXAM_CONTROLLER`).
2. **Financial Integrity:** Fee/Refund Initiation $\neq$ Refund Approval (`ROLE_FINANCE_OFFICER` dual-control).
3. **Audit Integrity:** System Administrators (`ROLE_SYS_ADMIN`) can read/export audit logs but cannot delete or modify append-only audit records.
