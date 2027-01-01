# Quality Assurance Standards — MSU DI

## 1. Quality Objectives

Ensure every artifact in MSU DI — whether documentation, schema, script, or future application code — is clear, internally consistent, verifiable, and suitable for audit by senior software engineers and university IT reviewers.

## 2. Mandatory Quality Gates

### Gate A: Documentation Quality Control

1. Every Markdown file starts with a clear `# Heading` and contains substantive technical content (zero empty or stub files).
2. Internal relative links resolve to real files in the repository.
3. Mermaid diagrams use valid fenced blocks and valid diagram declarations.
4. Status labels strictly match the official taxonomy (`Implemented`, `Tested`, `Partially Implemented`, `Planned`, `Blocked`, `Requires Institutional Authorization`).
5. No unverified institutional claims or fabricated benchmarks.

### Gate B: Code & Schema Quality Control

1. JSON schemas and config files parse cleanly with zero syntax errors.
2. Python code adheres to PEP 8, clear type annotations, explicit error handling, and zero `pass`-only stubs.
3. `python3 tools/project_validator.py` returns exit code `0`.
4. `python3 -m unittest discover -s tests -p "test_*.py" -v` executes cleanly with zero failures or skipped critical tests.

### Gate C: Release Packaging Quality Control

1. Release ZIP excludes `.git/`, `__pycache__/`, `*.pyc`, `.env`, caches, and temporary files.
2. ZIP archive passes integrity inspection (`ZipFile.testzip() is None`).
3. SHA-256 checksum is generated from the final archive and verified.

## 3. Definition of Done (DoD)

A task or phase is **Done** only when:

- Required documentation and traceability entries are updated.
- Implementation contains no placeholders or fake success responses.
- Automated validation and unit tests have been executed and passed.
- Known limitations and residual risks are explicitly recorded.
