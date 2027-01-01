# MSU DI Releases

This directory documents release packaging standards, verification procedures, baseline integrity records, and official release manifests for **MSU DI (MSU Digital Infrastructure)**.

Binary archive files (`.zip`) and checksum files (`.sha256`) are intentionally excluded from Git version tracking via `.gitignore` and distributed as release artifacts.

## 1. Versioning Policy

MSU DI follows **Semantic Versioning (`MAJOR.MINOR.PATCH`)**:

- **MAJOR:** Breaking architectural, schema, or requirements baseline structural revisions.
- **MINOR:** New documented subsystems, validator capabilities, or prototype modules.
- **PATCH:** Documentation corrections, test additions, and non-breaking bug fixes.
- **Requirements Baseline Suffix:** Frozen specification milestones use `-requirements-baseline` (e.g., `v2.0.0-requirements-baseline`) to distinguish specification baselines from runtime software releases. Existing tags are never overwritten.

## 2. Release Artifact Naming Convention

- Foundation Archive: `MSU-DI-FOUNDATION-v<MAJOR.MINOR.PATCH>.zip`
- Requirements Baseline Archive: `MSU-DI-REQUIREMENTS-BASELINE-v<MAJOR.MINOR.PATCH>.zip`
- SHA-256 Checksum: `MSU-DI-<TYPE>-v<MAJOR.MINOR.PATCH>.sha256`

## 3. Release Verification Checklist

Before publishing any release archive or applying a release tag:

1. Run `python3 -B tools/project_validator.py --strict-clean` and confirm exit code `0` (`0` errors, `0` warnings).
2. Run `python3 -B -m unittest discover -s tests -v` and confirm 100% pass.
3. Verify `schemas/requirements.schema.json` parses cleanly as valid JSON.
4. Exclude `__pycache__/`, `*.pyc`, `.git/`, `.env`, caches, and temporary files from the ZIP archive.
5. Verify ZIP archive integrity (`zipfile.ZipFile.testzip()` returns `None`).
6. Generate and verify SHA-256 checksums against [Requirements Baseline Integrity Record](REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md).

## 4. Verifying a Downloaded Release (Termux / Linux)

```bash
sha256sum -c MSU-DI-FOUNDATION-v1.0.0.sha256
```

If `sha256sum` is unavailable, verify with portable Python:

```bash
python3 -c "import hashlib; print(hashlib.sha256(open('MSU-DI-FOUNDATION-v1.0.0.zip','rb').read()).hexdigest())"
```

## 5. Release & Baseline History

| Release / Tag | Source Commit | Date | Status | Scope |
| :--- | :---: | :---: | :--- | :--- |
| `v1.0.0` | `e54f648` | `2027-01-01` | Released (Tagged) | Complete 9-section documentation suite, JSON requirements schema, Python repository validator, automated `unittest` suite. |
| `v1.1.0-mod02` | `7aef5ab` | `2027-01-01` | Released (Tagged) | Added `WP-001` University Ecosystem Research Register and `MOD-02` Admission Management specification. |
| `v2.0.0-requirements-baseline` *(Proposed)* | `73ccb57` *(pre-freeze)* | `2027-01-01` | Prepared for Freeze Approval *(Pending Owner Tag Authorization)* | Complete harmonized 20-module (`MOD-01`–`MOD-20`) + `SUB-AI-01` requirements baseline (`MSU-DI-REQ-BL-2.0.0`), Phase 01 Audit (`MSU-DI-AUDIT-001`), Phase 02 P0/P1 Harmonization (`COR-01`–`COR-07`), Change-Control Policy, and [Integrity Record](REQUIREMENTS_BASELINE_INTEGRITY_RECORD.md). `COR-08` explicitly deferred. |
