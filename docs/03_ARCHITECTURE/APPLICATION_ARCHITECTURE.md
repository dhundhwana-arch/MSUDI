# Application Architecture — MSU DI

## 1. Backend Application Architecture (Python / FastAPI — Planned)

The backend follows a **Clean Modular Monolith** structure inside a future `backend/` directory (not yet created in v1.0.0 to avoid empty directories):

```text
backend/  (PLANNED — Phase 4+)
├── app/
│   ├── main.py                # FastAPI bootstrap, middleware, lifespan hooks
│   ├── core/                  # Config, security primitives, logging, error handlers
│   ├── db/                    # Engine, session factory, Alembic migrations
│   └── modules/
│       ├── identity_auth/     # models.py, schemas.py, service.py, router.py
│       ├── academic_core/
│       ├── student_services/
│       ├── faculty_services/
│       ├── examination/
│       ├── admissions/
│       ├── finance_ledger/
│       ├── library_services/
│       ├── hostel_services/
│       ├── student_welfare/
│       ├── communication/
│       └── audit_log/
```

### Internal Module Layering

1. **Router Layer (`router.py`):** HTTP routing, Pydantic request/response validation, dependency-injected auth/RBAC checks. Zero business logic.
2. **Service Layer (`service.py`):** Transactional business rules, state machines, separation-of-duties enforcement, audit event emission.
3. **Repository / Persistence Layer (`repository.py`, `models.py`):** Parameterized SQLAlchemy ORM queries scoped strictly to the module's owned tables.
4. **Public Contract Layer (`contracts.py`):** Typed DTOs exposed to sibling modules so internal models never leak across domain boundaries.

---

## 2. Frontend Architecture Requirements (Next.js / TypeScript / PWA — Planned)

> **MANDATORY UI DESIGN RESTRICTION:** Per Project Owner directive, this document specifies **technical and architectural frontend requirements only**. It intentionally **DOES NOT** define color palettes, dashboard layouts, sidebar designs, portal visual themes, typography systems, or final user experience flows. The Project Owner will supply the approved UI/UX design specification in a later phase (Phase 7).

### 2.1 Technology & Structural Requirements

- **Framework:** Next.js (App Router) with strict TypeScript (`strict: true`).
- **Styling Infrastructure:** Tailwind CSS configured to consume design tokens supplied later by the Project Owner.
- **Progressive Web Application (PWA):** Web App Manifest, service worker caching strategy for static assets and read-only circulars, and graceful offline/low-bandwidth fallback states.
- **API Client Generation:** Typed TypeScript API clients generated from the backend's OpenAPI 3.1 specification to prevent frontend-backend contract drift.

### 2.2 State, Security & Performance Architecture

- **Authentication Handling:** Access tokens kept in memory (never `localStorage`); refresh tokens managed via `HttpOnly`, `Secure`, `SameSite=Strict` cookies.
- **Authorization Rendering:** Role-based route guards and server-side/middleware session verification; client-side hiding is treated purely as UX convenience, never a security boundary.
- **Internationalization (`i18n`):** Message-catalog architecture supporting dynamic switching across English (`en`), Gujarati (`gu`), and Hindi (`hi`) with UTF-8 font-loading hooks.
- **Accessibility Architecture:** Mandatory semantic HTML5 landmarks, focus management, ARIA live regions for async errors, and automated accessibility checks (axe/Lighthouse) in CI.
- **Low-Bandwidth Resilience:** Pagination, optimistic skeleton placeholders (styled per future owner spec), and compressed JSON payloads for mobile users across Gujarat.
