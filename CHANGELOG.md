# Changelog

All notable changes to **MSU DI (MSU Digital Infrastructure)** will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2027-01-01

### Added

- **Repository Governance & Root Files:**
  - `README.md`, `CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`, `.gitignore`, `.editorconfig`, and `releases/README.md`.
- **Project Foundation (`docs/01_PROJECT_FOUNDATION/`):**
  - `PROJECT_CHARTER.md`, `PROJECT_VISION.md`, `PROJECT_SCOPE.md`, and `PROJECT_GOVERNANCE.md`.
- **Requirements Engineering (`docs/02_REQUIREMENTS/`):**
  - `MASTER_SRS.md`, `FUNCTIONAL_REQUIREMENTS.md`, `NON_FUNCTIONAL_REQUIREMENTS.md`, `USER_ROLES.md`, and `REQUIREMENTS_TRACEABILITY.md` with unique `FR-*` and `NFR-*` identifiers.
- **Enterprise Architecture (`docs/03_ARCHITECTURE/`):**
  - `SYSTEM_ARCHITECTURE.md` (including Mermaid architecture diagrams), `APPLICATION_ARCHITECTURE.md` (frontend architectural requirements only, honoring UI design deferral), `API_ARCHITECTURE.md`, `INTEGRATION_ARCHITECTURE.md`, and `ARCHITECTURE_DECISIONS.md` (ADRs 001–007).
- **Database Engineering (`docs/04_DATABASE/`):**
  - `DATABASE_STRATEGY.md`, `DATA_CLASSIFICATION.md`, and `DATA_GOVERNANCE.md`.
- **Cybersecurity & Privacy (`docs/05_SECURITY/`):**
  - `SECURITY_ARCHITECTURE.md`, `THREAT_MODEL.md` (STRIDE), `ACCESS_CONTROL_POLICY.md`, `PRIVACY_POLICY_DESIGN.md`, and `INCIDENT_RESPONSE_PLAN.md`.
- **Quality Assurance (`docs/06_QUALITY/`):**
  - `TESTING_STRATEGY.md`, `QUALITY_ASSURANCE.md`, and `ACCEPTANCE_CRITERIA.md`.
- **Operations (`docs/07_OPERATIONS/`):**
  - `DEPLOYMENT_STRATEGY.md`, `BACKUP_AND_RECOVERY.md`, `MONITORING_STRATEGY.md`, and `MAINTENANCE_PLAN.md`.
- **Roadmap & Risk Management (`docs/08_ROADMAP/`):**
  - `DEVELOPMENT_ROADMAP.md` (13-phase plan), `MILESTONES.md`, and `RISK_REGISTER.md`.
- **Research Governance (`docs/09_RESEARCH/`):**
  - `RESEARCH_METHODOLOGY.md`, `SOURCE_VERIFICATION.md`, and `OPEN_QUESTIONS.md`.
- **Schemas, Validation Tooling & Automated Tests:**
  - `schemas/requirements.schema.json` (JSON Schema Draft 2020-12 for structured requirements).
  - `tools/project_validator.py` (portable Python stdlib repository validator).
  - `tests/test_project_validator.py` (automated `unittest` suite exercising validator behavior).

### Explicitly Excluded / Deferred

- No backend application code, database migrations, or frontend visual UI/UX designs are included in `1.0.0`.
- No live university system integrations or real institutional records are included.
