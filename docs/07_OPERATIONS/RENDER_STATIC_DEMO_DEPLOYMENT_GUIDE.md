# MSU DI — Render Static UI Demo Deployment Guide

- **Project:** MSU DI — MSU Digital Infrastructure
- **Tagline:** ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.
- **Demo Theme:** Concept 05 — Heritage Meets Technology
- **Developer & Project Owner:** Divyesh Bambhaniya
- **Scope:** Isolated, zero-backend static frontend UI/UX demonstration (`frontend/demo/`)

## 1. Scope & Non-Production Disclaimer

This guide covers deploying the isolated **MSU DI Concept 05 UI Demo** as a static website on Render.

- **Strictly a UI/UX Demo:** Contains zero production backend connections, zero real authentication, zero payment processing, and zero live database operations.
- **Synthetic Data Only:** All profiles, courses, attendance rosters, analytics indicators, and audit rows are synthetic demonstration data.
- **Repository Isolation:** All demo files live under `frontend/demo/` and `render.yaml`, completely isolated from `backend/`, `docs/02_REQUIREMENTS/` (`MSU-DI-REQ-BL-2.0.0`), migrations, and security controls.

## 2. Static Demo Architecture

The UI demo is intentionally built with **zero build dependencies** (self-contained HTML5, CSS3, and ES6+ JavaScript):

- `frontend/demo/index.html` — Complete 6-screen responsive application (Landing, Portals, Student, Faculty, Administration, Digital Modules `MOD-01`–`MOD-20` + supporting `SUB-AI-01`).
- `frontend/demo/_redirects` — SPA fallback rule (`/* /index.html 200`).
- `render.yaml` — Optional Render Blueprint defining a static site (`runtime: static`, empty `buildCommand`, `staticPublishPath: frontend/demo`, rewrite `/* -> /index.html`).

Because no Node.js bundler or paid API is required, deployment is fast, deterministic, and eligible for static site hosting subject to Render's current free-tier availability.

## 3. Manual Deployment on Render (Static Site)

1. Push the demo files to your GitHub repository (`dhundhwana-arch/MSUDI`, branch `main`).
2. Sign in to the Render Dashboard and select **New +** → **Static Site**.
3. Connect the `dhundhwana-arch/MSUDI` repository.
4. Configure the following settings:
   - **Name:** `msudi-ui-demo-concept05` (or preferred name)
   - **Branch:** `main`
   - **Root Directory:** *(leave blank)*
   - **Build Command:** *(leave blank — zero build step required)*
   - **Publish Directory:** `frontend/demo`
5. Under **Redirects / Rewrites**, add a single SPA fallback rule (if not deploying via `render.yaml` Blueprint):
   - **Source:** `/*`
   - **Destination:** `/index.html`
   - **Action:** `Rewrite`
6. Click **Create Static Site**. Render will publish `frontend/demo/index.html` directly over HTTPS.

## 4. Blueprint Alternative (`render.yaml`)

Alternatively, choose **New +** → **Blueprint** in Render and select the repository. Render reads `render.yaml` automatically and provisions the static site with the rewrite rule and security headers (`X-Frame-Options`, `X-Content-Type-Options`, `Referrer-Policy`).

## 5. Local Preview Verification

Before deploying, preview locally without installing any packages:

```bash
python3 -m http.server 8080 --directory frontend/demo
```

Open `http://127.0.0.1:8080/` in a desktop or mobile browser and verify:

- Light and Dark mode toggle works cleanly.
- All 6 screens load without console errors or horizontal overflow.
- Student Helpdesk ticket creation, Event RSVP toggles, Faculty Attendance recalculation, Admin `k>=5` analytics filter, and Digital Modules search/filter + `SUB-AI-01` preview all respond interactively.
