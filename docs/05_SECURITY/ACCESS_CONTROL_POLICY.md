# Access Control Policy — MSU DI

## 1. Core Principles

1. **Deny by Default:** No resource or API endpoint is accessible unless explicitly permitted by policy.
2. **Least Privilege:** Every user and service account receives the minimum permissions required for their institutional function.
3. **Separation of Duties (SoD):** High-risk academic and financial workflows require independent actors across initiation, verification, and final approval.
4. **Explicit Organizational Scoping:** Administrative roles (HOD, Faculty, Hostel Warden) are bounded to their assigned department, course section, or hostel unit.

## 2. Permission Matrix Summary (Planned)

| Domain Resource | Student | Faculty | HOD | Exam Officer | Exam Controller | Finance Officer | Sys Admin |
|---|---|---|---|---|---|---|---|
| Own Student Profile | Read | None | Dept Read | Exam Read | Exam Read | Fee Read | Support Read (Audited) |
| Course Attendance | Own Read | Assigned Write | Dept Read | Eligibility Read | None | None | None |
| Raw Exam Marks | None | Assigned Internal Write | Dept Review | Moderate | Read Only | None | None |
| Published Results | Own Read | Course Read | Dept Read | Read | Publish / Lock | None | None |
| Fee Ledger | Own Read | None | None | Clearance Read | None | Append / Reconcile | None |
| Role Assignments | None | None | None | None | None | None | Manage (MFA + Audited) |
| Audit Logs | None | None | None | None | Exam Audit Read | Finance Audit Read | Read / Export Only |

## 3. Privileged Access & Break-Glass Policy

- All privileged accounts require MFA (`FR-AUTH-003`) and shorter session idle timeouts (`<= 15 minutes`).
- Emergency "break-glass" administrative credentials (for future production deployments) must be stored offline in sealed/split custody, trigger immediate high-severity alerts upon use, and require mandatory post-use incident review.
- Role assignments must undergo periodic review at the start of every academic semester (or immediately upon staff transfer/offboarding).
