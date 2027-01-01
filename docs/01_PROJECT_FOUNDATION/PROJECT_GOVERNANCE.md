# Project Governance — MSU DI

## 1. Governance Structure

During the **Independent Research, Planning, and Prototype Development** phase, MSU DI operates under a single-owner engineering governance model:

- **Project Owner & Principal Maintainer:** Divyesh Bambhaniya
- **Decision Authority:** Final approval over scope, architecture decisions (ADRs), UI/UX specifications, security policies, release tagging, and any future institutional outreach.
- **Independent Reviewers (Advisory / Future):** External software architects, cybersecurity specialists, or university IT reviewers invited to audit repository artifacts.

## 2. Engineering Governance Rules

1. **Architecture Decision Records (ADRs):** Every significant structural, technology, database, or security decision must be documented in [Architecture Decisions](../03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md) with context, options considered, decision, and consequences.
2. **Requirements Traceability:** No feature may be implemented in future coding phases without a registered unique ID (`FR-*` or `NFR-*`) in `docs/02_REQUIREMENTS/` and a corresponding entry in [Requirements Traceability](../02_REQUIREMENTS/REQUIREMENTS_TRACEABILITY.md).
3. **Automated Quality Gate:** Every repository milestone must pass `tools/project_validator.py` and `tests/test_project_validator.py` before tagging or packaging.
4. **Truthful Status Reporting:** Documentation and release notes must strictly reflect actual executed test results and implemented state.

## 3. Ethical & Institutional Engagement Governance

To protect the integrity of both the project and The Maharaja Sayajirao University of Baroda:

- **No Impersonation:** All repository headers, READMEs, and future prototype login screens must clearly display the independent research/prototype disclaimer.
- **Synthetic Data Mandate:** All sample records must be programmatically generated or explicitly synthetic (e.g., `SYN-STU-0001`).
- **Formal Handover / Collaboration Gate:** Transition from independent prototype to an institutional pilot requires:
  1. Written authorization from competent university authorities.
  2. Independent cybersecurity penetration testing and code review.
  3. Legal review of privacy, data retention, and DPDP Act 2023 compliance.
  4. Formal infrastructure ownership and operational SLA assignment.

## 4. Release & Artifact Governance

- Releases are versioned using Semantic Versioning (`MAJOR.MINOR.PATCH`).
- Every release package must include an integrity checksum (`.sha256`) and an updated `CHANGELOG.md`.
- Private credentials, `.env` files, and local caches must never be tracked in Git or packaged in release archives.
