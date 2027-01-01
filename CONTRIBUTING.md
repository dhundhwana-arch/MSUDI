# Contributing to MSU DI

Thank you for your interest in **MSU DI (MSU Digital Infrastructure)**. This project is maintained by **Divyesh Bambhaniya** as a rigorous, long-term university digital infrastructure research and prototype initiative.

## 1. Non-Negotiable Engineering Principles

All contributions must strictly adhere to the following standards:

1. **No Empty Deliverables:** Never submit empty files, placeholder-only documents, `pass`-only functions, fake APIs, hardcoded success responses, or fabricated benchmarks.
2. **No False Status Claims:** Always label capabilities accurately using the project status taxonomy:
   - `Implemented`
   - `Tested`
   - `Partially Implemented`
   - `Planned`
   - `Blocked`
   - `Requires Institutional Authorization`
3. **Synthetic Data Only:** Never commit, reference, or test with real student, faculty, staff, or administrative records from any university.
4. **No Unauthorized Institutional Claims or Access:** Never claim official university endorsement or attempt to connect to live institutional networks or portals.
5. **UI Design Deferral:** Do not introduce visual UI themes, color palettes, dashboard layouts, or typography systems until the project owner publishes the approved UI/UX specification.
6. **Portable / Termux-Compatible Tooling:** Core repository utilities and tests must remain runnable in Python 3 on Android Termux without requiring Docker or paid cloud services.

## 2. Repository Naming Conventions

- Documentation directories under `docs/`: `NN_UPPER_SNAKE_CASE` (e.g., `03_ARCHITECTURE`).
- Documentation files under `docs/`: `UPPER_SNAKE_CASE.md` (e.g., `SYSTEM_ARCHITECTURE.md`).
- Python modules and test scripts: `lower_snake_case.py` (e.g., `project_validator.py`, `test_project_validator.py`).
- JSON schemas under `schemas/`: `lower_snake_case.schema.json` (e.g., `requirements.schema.json`).

## 3. Branching & Commit Guidelines

- Use descriptive branch names: `docs/<topic>`, `feat/<module>`, `fix/<issue>`, `chore/<task>`.
- Follow Conventional Commits:
  - `docs(architecture): clarify modular monolith service boundaries`
  - `feat(validator): add Mermaid fence balance verification`
  - `test(validator): cover broken relative markdown link detection`

## 4. Mandatory Pre-Commit Verification Gate

Before opening a pull request or tagging a release, run both commands from the repository root and confirm both exit with status `0`:

```bash
python3 tools/project_validator.py
```

```bash
python3 -m unittest discover -s tests -p "test_*.py" -v
```

## 5. Documentation Quality Rules

- Every Markdown file must begin with a level-1 heading (`# Title`).
- All internal relative links must resolve to existing files in the repository.
- Mermaid diagrams must use valid fenced blocks (` ```mermaid ... ``` `) and avoid raw syntax errors.
- Architectural changes affecting system boundaries or technology choices must be recorded as a new ADR in [Architecture Decisions](docs/03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md).
