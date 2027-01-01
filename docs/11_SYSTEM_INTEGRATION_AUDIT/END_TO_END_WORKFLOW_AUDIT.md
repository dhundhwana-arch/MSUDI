# MSU DI — End-to-End Workflow Audit (Phase 06)

- **Audited Commit:** `4583c7397e1d10a1fc71063aeabec5d01d92c1b0` (`v0.5.0-backend-prototype`)
- **Methodology:** Code-path tracing across `backend/msudi/api/` and `backend/msudi/modules/` plus verification against existing synthetic integration tests (`test_batch02` through `test_batch05`). No synthetic workflows were fabricated.

## 1. Workflow Readiness Summary

| Lifecycle Workflow | Overall Status | Verified Working Segments | Confirmed Gaps / Missing Handoffs |
| :--- | :---: | :--- | :--- |
| **1. Student Lifecycle** | **Partially Implemented** | Admissions cycle/apply/allot -> Manual IAM user + Student profile -> Enrollment -> Attendance + Eligibility Snapshot -> Exam Register/Grade/MFA Approve -> Invoice/Payment/Receipt | No automated `MOD-02`->`MOD-01`/`03` onboarding consumer; no Graduation/Credit-Audit pipeline into `MOD-16` Alumni (`alumni_placement__alumni` unused) |
| **2. Faculty Lifecycle** | **Partially Implemented** | Admin provisions Faculty IAM user + `FACULTY` role -> `MOD-08` Department/Workload/Timetable -> `MOD-07` Profile + Read-Only Workspace -> `MOD-06` Attendance & `MOD-04` Grade Entry -> Tier 1 Audit Trail | `faculty__academic_activities` table unexposed; no faculty-to-student broadcast endpoint in `MOD-13`; `GET /faculty/me/workspace` lacks explicit `faculty:workspace:read` permission |
| **3. Administrative Lifecycle** | **Fully Implemented (Prototype Core)** | Admin Login + TOTP MFA -> RBAC/SoD verification -> `MOD-17` Governance Bodies/Policies/Decisions (with SoD) -> `MOD-18` Aggregated Analytics & Reports (`k>=5`) -> `MOD-19` Audit Search/Verify/Posture | Multi-quorum committee voting deferred; single-process SQLite concurrency limit on hash-chain writes |
| **4. Student Services Lifecycle** | **Partially Implemented** | Student Login -> `MOD-11` Library issue/return -> `MOD-09` Scholarship sanction -> `MOD-10` Hostel allotment -> `MOD-12` Help Desk ticket -> `MOD-13` Local Notification Worker -> Student `/inbox` -> `MOD-14` Events | `MOD-09`->`MOD-05` scholarship credit consumer not yet automated; `welfare__grievances` and `events__registrations` tables unexposed; students lack `GET` routes for Library catalog, Hostel status, and Help Desk tickets |

## 2. Detailed Code-Path Trace

```mermaid
sequenceDiagram
    participant ADM as Admin (MFA)
    participant STU as Student
    participant M02 as MOD-02 Admissions
    participant M01 as MOD-01 IAM
    participant M03 as MOD-03 Academic
    participant M06 as MOD-06 Attendance
    participant M04 as MOD-04 Exam
    participant M05 as MOD-05 Finance
    participant M16 as MOD-16 Alumni

    STU->>M02: POST /admissions/applications
    ADM->>M02: POST /admissions/applications/{id}/allot (emits outbox)
    Note over M02,M01: GAP (P6-FND-003): No automated outbox consumer creates IAM user or Student Profile
    ADM->>M01: POST /iam/users (manual step)
    ADM->>M03: POST /academics/students & /enrollments
    ADM->>M06: POST /attendance/records & /eligibility-snapshots
    ADM->>M04: POST /exams/registrations (checks MOD-06 >=75% snapshot)
    ADM->>M04: POST /exams/grades/{id}/approve (MFA + SoD enforced)
    ADM->>M05: POST /finance/invoices & /payments (exact Decimal + receipt)
    Note over M03,M16: GAP (P6-FND-002): No graduation credit-audit transition to alumni_placement__alumni
```

## 3. Authorization & Transaction-Boundary Assessment

- **Authorization at Each Stage:** `MOD-01` JWT + server-side session revocation check (`router.py:87-103`) executes before every protected route. Privileged approvals (`exam:grades:approve`, `welfare:scholarship:approve`, `governance:approve`, `ai:index:admin`, `audit:events:read`) enforce `require_mfa=True`. Two auth-only routes (`GET /api/v1/faculty/me/workspace` and `POST /api/v1/placements/opportunities/{opportunity_id}/apply`) require tighter role/permission checks (`P6-FND-007`).
- **Transaction Boundaries:** Each individual service method commits its domain write, Tier 1 audit row, and outbox event in a single `conn.commit()` call — ensuring local atomicity per API request. However, multi-step lifecycles spanning multiple modules rely on asynchronous outbox events (`integration__outbox_events`), and only `MOD-13` currently runs a consumer worker (`notifications.helpdesk.*`).
