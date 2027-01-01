# MSU DI — Requirements Change-Control Policy

- **Document ID:** `MSU-DI-GOV-RCC-001`
- **Applies To:** Requirements Baseline `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) and all subsequent requirement revisions
- **Version:** `1.0.0`
- **Date:** `2027-01-01`
- **Policy Owner:** Divyesh Bambhaniya (Project Owner)

## 1. Purpose

Once the MSU DI requirements baseline is frozen, uncontrolled edits to module specifications, database schemas, API namespaces, or security boundaries would invalidate cross-module consistency established under `MSU-DI-AUDIT-001`. This policy governs how all post-freeze requirement changes are proposed, analyzed, approved, versioned, traced, and verified.

## 2. Proposing a Requirements Change

Every post-freeze modification to any file in `docs/02_REQUIREMENTS/`, `docs/04_DATABASE/`, or `schemas/requirements.schema.json` requires a formal **Requirements Change Request (`CR-REQ-NNN`)** specifying:

1. **Change ID & Title:** Unique sequential identifier (`CR-REQ-001`, `CR-REQ-002`, etc.).
2. **Classification:** `Breaking` (Major), `Enhancement / New Capability` (Minor), or `Clarification / Typo / Defect Fix` (Patch).
3. **Target Artifacts:** Exact repository file paths and affected `FR-*` / `NFR-*` IDs.
4. **Rationale & Evidence:** Why the change is needed (implementation discovery, audit finding, or owner directive) without inventing institutional policies.
5. **Cross-Module Impact Analysis** (Section 4).

## 3. Review & Approval Authority

- **Approval Authority:** The Project Owner (**Divyesh Bambhaniya**) holds sole approval authority for all `CR-REQ-*` changes.
- **No Silent Modifications:** Unapproved or silent edits to module ownership boundaries, canonical schema names, `UUIDv7` primary keys, API prefixes, or audit tiers are prohibited.
- **Institutional Boundary Gate:** Any change introducing real university integrations (SSO, NAD/ABC, payment gateways, ERP sync) remains strictly blocked (`Requires Institutional Authorization`) pending formal written university approval.

## 4. Mandatory Cross-Module Impact Analysis

Before approval, every `CR-REQ-*` MUST evaluate and document impact across seven dimensions:

1. **Module Ownership & Handoffs:** Does the change alter boundaries in `docs/04_DATABASE/DATA_GOVERNANCE.md` (especially the 5 adjacent module pairs)?
2. **Schema & Identifier Standard:** Does it preserve the 21-schema registry, `UUIDv7` (RFC 9562) surrogate PKs, `PRN` separation, and `academic_faculty_id` vs `employee_id` disambiguation in `DATABASE_STRATEGY.md`?
3. **API Namespaces & Error Contract:** Does it introduce any `/api/v1/*` path collision or deviate from RFC 9457 (`application/problem+json`)?
4. **Security, Privacy & Two-Tier Audit:** Does it preserve Tier 1 (`MOD-19` `audit` schema) vs Tier 2 domain ledger boundaries, DPDP Act 2023 controls, and `k >= 5` anonymization for `MOD-18` / `SUB-AI-01`?
5. **Traceability & Identifiers:** Which rows in `MASTER_SRS.md` and `REQUIREMENTS_TRACEABILITY.md` require updates?
6. **NFR & SLO Impact:** Does it alter any service tier assignment or `Proposed Design Target — Unverified (Planned)` metric in `NON_FUNCTIONAL_REQUIREMENTS.md`?
7. **Deferred Scope Check:** Confirm the change does not prematurely pull in deferred UI/UX visual design or unapproved tooling changes.

## 5. Baseline Versioning Rules

Requirements baseline versions follow Semantic Versioning (`v<MAJOR>.<MINOR>.<PATCH>-requirements-baseline`):

- **MAJOR (`v3.0.0-requirements-baseline`):** Breaking architectural change (new core module, schema split/merge, incompatible API contract change, or primary-key/audit architecture change).
- **MINOR (`v2.1.0-requirements-baseline`):** Backward-compatible functional additions, new non-breaking API endpoints, or formally approved resolution of deferred P2 items (`AUD-FND-012`, `015`, `016`).
- **PATCH (`v2.0.1-requirements-baseline`):** Typographical fixes, broken link repairs, or non-behavioral clarifications that preserve all contracts and IDs.
- **Tag Immutability:** Existing Git release tags (`v1.0.0`, `v1.1.0-mod02`, and future baseline tags) MUST NEVER be overwritten or force-moved.

## 6. Traceability & Identifier Preservation Rules

1. **Preserve Existing IDs:** Existing `FR-*` and `NFR-*` identifiers MUST be preserved verbatim across revisions.
2. **Never Reuse Retired IDs:** If a requirement is removed, mark it `Deprecated` with the `CR-REQ-NNN` reference; never reassign its ID to a different requirement.
3. **Synchronized RTM Updates:** Every approved `CR-REQ-*` must update `REQUIREMENTS_TRACEABILITY.md` and `CHANGELOG.md` in the same commit.

## 7. Baseline Amendment Procedure

1. Submit `CR-REQ-NNN` with completed 7-dimension impact analysis and obtain explicit Project Owner approval.
2. Apply minimal, traceable edits to affected specifications, `REQUIREMENTS_TRACEABILITY.md`, and `CHANGELOG.md`.
3. Update `releases/REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md` with fresh SHA-256 checksums.
4. Run full local verification on Termux/Linux:
   - `python3 -B tools/project_validator.py --strict-clean` (must return `PASS`, `0` errors, `0` warnings)
   - `python3 -B -m unittest discover -s tests -v` (must return 100% `OK`)
5. Commit as a dedicated, reviewable milestone and tag only after explicit Project Owner authorization.
