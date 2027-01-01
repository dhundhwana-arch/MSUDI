# MSU DI — API CONTRACT CONSISTENCY MATRIX (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. API Integration Architecture Diagram

### Diagram 5 — API Gateway & Module Endpoint Routing (Highlighting Confirmed Collisions)
```mermaid
flowchart LR
    CLI["Web / Mobile / Partner Clients"] --> GW["MOD-20 API Gateway (/api/v1/*)"]
    GW --> M02["MOD-02: /api/v1/admissions/*"]
    GW --> M03["MOD-03: /api/v1/academic/*"]
    GW --> M04["MOD-04: /api/v1/exam/*"]
    GW --> M05["MOD-05: /api/v1/finance/*"]
    GW --> M14["MOD-14: /api/v1/events/* + /opportunities (COLLISION)"]
    GW --> M16["MOD-16: /api/v1/alumni/* + /opportunities (COLLISION)"]
    GW --> M19["MOD-19: /api/v1/security/*"]
    GW --> M20["MOD-20: /api/v1/integration/*"]
```

## 2. Cross-Module API Contract Consistency Matrix

| Module | Documented API Count | Primary URI Prefix(es) | Versioning | Error Format | Pagination / Idempotency | Consistency Status & Findings |
| :--- | :---: | :--- | :---: | :--- | :--- | :--- |
| `MOD-01` | Unspecified | `/api/v1/auth/*`, `/api/v1/iam/*` (referenced) | `/api/v1/` | Unspecified | Unspecified | **Critical:** No standalone API contract table (`AUD-FND-002`). |
| `MOD-02` | `27` | `/api/v1/admissions/*` | `/api/v1/` | **Missing RFC 9457** | Pagination defined | **Medium:** Add RFC 9457 error envelope (`AUD-FND-011`). |
| `MOD-03` | `27` | `/api/v1/academic/*` | `/api/v1/` | RFC 7807 / 9457 | `{data, meta}` | **Consistent.** |
| `MOD-04` | `35` | `/api/v1/exam/*` | `/api/v1/` | RFC 7807 / 9457 | `{data, meta}` | **Critical Upstream:** Mislabeled in `MOD-20` (`AUD-FND-001`). |
| `MOD-05` | `35` | `/api/v1/finance/*` | `/api/v1/` | RFC 7807 / 9457 | Idempotency + `{data, meta}` | **Critical Upstream:** Mislabeled in `MOD-20` (`AUD-FND-001`). |
| `MOD-06` | `30` | `/api/v1/attendance/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Consistent.** |
| `MOD-07` | `34` | `/api/v1/faculty/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Critical Upstream:** Mislabeled in `MOD-20` (`AUD-FND-001`). |
| `MOD-08` | `36` | `/api/v1/org/*`, `/api/v1/departments/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Minor:** Dual prefix (`org` + `departments`). |
| `MOD-09` | `49` | `/api/v1/scholarships/*`, `/api/v1/welfare/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Critical Upstream:** Mislabeled in `MOD-20` (`AUD-FND-001`). |
| `MOD-10` | `52` | `/api/v1/campus/*`, `/api/v1/campuses/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Minor:** Consolidate `campus` vs `campuses`. |
| `MOD-11` | `55` | `/api/v1/library/*`, `/api/v1/catalogue/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **High:** Scope `/catalogue` under `/api/v1/library/catalogue` (`AUD-FND-008`). |
| `MOD-12` | `40` | `/api/v1/helpdesk/*`, `/api/v1/knowledge-base/*`, `/api/v1/service-catalogue/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **High:** Scope all under `/api/v1/helpdesk/*` (`AUD-FND-008`). |
| `MOD-13` | `46` | `/api/v1/notification-*/*`, `/api/v1/announcements/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **High:** Scope all under `/api/v1/notifications/*` (`AUD-FND-008`). |
| `MOD-14` | `43` | `/api/v1/events/*`, `/api/v1/opportunities/*`, `/api/v1/event-organizers/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **CRITICAL COLLISION:** `/api/v1/opportunities` collides with `MOD-16` (`AUD-FND-004`). |
| `MOD-15` | `41` | `/api/v1/research/*`, `/api/v1/datasets/*`, `/api/v1/ip/*`, `/api/v1/innovation/*`, `/api/v1/collaborations/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **High:** Scope all under `/api/v1/research/*` (`AUD-FND-008`). |
| `MOD-16` | `43` | `/api/v1/alumni/*`, `/api/v1/opportunities/*`, `/api/v1/applications/*`, `/api/v1/eligibility/*`, `/api/v1/employers/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **CRITICAL COLLISION:** `/api/v1/opportunities` (`AUD-FND-004`) + unscoped `/applications`, `/eligibility` (`AUD-FND-008`). |
| `MOD-17` | `44` | `/api/v1/governance/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Consistent.** |
| `MOD-18` | `43` | `/api/v1/analytics/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Consistent.** |
| `MOD-19` | `44` | `/api/v1/security/*` | `/api/v1/` | RFC 9457 | `{data, meta}` | **Consistent.** |
| `MOD-20` | `50` | `/api/v1/integration/*` | `/api/v1/` | RFC 9457 | Idempotency + `{data, meta}` | **Critical:** Section `32` ownership matrix misaligned (`AUD-FND-001`). |

## 3. Confirmed Conflicting & Colliding Endpoints

| Endpoint | Module A | Module B | Conflict Type | Recommended Resolution |
| :--- | :--- | :--- | :--- | :--- |
| `POST /api/v1/opportunities` | `MOD-14` (L468) | `MOD-16` (L573) | **Exact Method + Path Collision** | `MOD-14`: `POST /api/v1/events/opportunities`; `MOD-16`: `POST /api/v1/placements/opportunities` |
| `GET /api/v1/opportunities` | `MOD-14` (L469) | `MOD-16` (L574) | **Exact Method + Path Collision** | `MOD-14`: `GET /api/v1/events/opportunities`; `MOD-16`: `GET /api/v1/placements/opportunities` |
| `/api/v1/applications/*` | `MOD-16` (Placement) | Conceptual overlap with `MOD-02` (Admissions) & `MOD-09` (Scholarships) | **Unscoped Generic Namespace** | Move `MOD-16` to `/api/v1/placements/applications/*` |
| `/api/v1/eligibility/*` | `MOD-16` (Placement) | Conceptual overlap with `MOD-04` (Exam) & `MOD-09` (Scholarship) | **Unscoped Generic Namespace** | Move `MOD-16` to `/api/v1/placements/eligibility/*` |
