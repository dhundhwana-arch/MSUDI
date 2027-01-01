# MSU DI Releases

This directory documents release packaging standards, verification procedures, and official foundation release manifests for **MSU DI (MSU Digital Infrastructure)**.

Binary archive files (`.zip`) and checksum files (`.sha256`) are intentionally excluded from Git version tracking via `.gitignore` and distributed as release artifacts.

## 1. Versioning Policy

MSU DI follows **Semantic Versioning (`MAJOR.MINOR.PATCH`)**:

- **MAJOR:** Breaking architectural, schema, or foundation structural revisions.
- **MINOR:** New documented subsystems, validator capabilities, or prototype modules.
- **PATCH:** Documentation corrections, test additions, and non-breaking bug fixes.

## 2. Release Artifact Naming Convention

- Foundation Archive: `MSU-DI-FOUNDATION-v<MAJOR.MINOR.PATCH>.zip`
- SHA-256 Checksum: `MSU-DI-FOUNDATION-v<MAJOR.MINOR.PATCH>.sha256`

## 3. Release Verification Checklist

Before publishing any release archive:

1. Run `python3 tools/project_validator.py` and confirm exit code `0`.
2. Run `python3 -m unittest discover -s tests -p "test_*.py" -v` and confirm 100% pass.
3. Verify `schemas/requirements.schema.json` parses cleanly as valid JSON.
4. Exclude `__pycache__/`, `*.pyc`, `.git/`, `.env`, caches, and temporary files from the ZIP archive.
5. Verify ZIP archive integrity (`zipfile.ZipFile.testzip()` returns `None`).
6. Generate and verify the SHA-256 checksum file.

## 4. Verifying a Downloaded Release (Termux / Linux)

```bash
sha256sum -c MSU-DI-FOUNDATION-v1.0.0.sha256
```

If `sha256sum` is unavailable, verify with portable Python:

```bash
python3 -c "import hashlib; print(hashlib.sha256(open('MSU-DI-FOUNDATION-v1.0.0.zip','rb').read()).hexdigest())"
```

## 5. Release History

| Release | Date | Status | Scope |
|---|---|---|---|
| `v1.0.0` | 2027-01-01 | Foundation Complete | Complete 9-section documentation suite, JSON requirements schema, Python repository validator, automated `unittest` suite. |
