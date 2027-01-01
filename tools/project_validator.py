#!/usr/bin/env python3
"""MSU DI — Repository Structure, Documentation & Schema Validator.

Portable Python 3 standard-library validation utility designed to run cleanly on
Android Termux as well as standard Linux/macOS/Windows environments and CI.

Inspects the actual filesystem to verify:
  1. Required directories and files exist.
  2. Zero-byte and whitespace-only files are absent.
  3. Markdown documents are readable UTF-8, have a top-level heading, valid
     relative internal links, and balanced Mermaid code fences with valid headers.
  4. JSON files parse cleanly and JSON Schema files include core meta-fields.
  5. Repository naming conventions are respected and forbidden artifacts
     (secrets, temporary files, and—under --strict-clean—Python caches) are absent.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Iterable, List, Sequence

REQUIRED_FILES: Sequence[str] = (
    "README.md",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".gitignore",
    ".editorconfig",
    "docs/01_PROJECT_FOUNDATION/PROJECT_CHARTER.md",
    "docs/01_PROJECT_FOUNDATION/PROJECT_VISION.md",
    "docs/01_PROJECT_FOUNDATION/PROJECT_SCOPE.md",
    "docs/01_PROJECT_FOUNDATION/PROJECT_GOVERNANCE.md",
    "docs/02_REQUIREMENTS/MASTER_SRS.md",
    "docs/02_REQUIREMENTS/FUNCTIONAL_REQUIREMENTS.md",
    "docs/02_REQUIREMENTS/NON_FUNCTIONAL_REQUIREMENTS.md",
    "docs/02_REQUIREMENTS/USER_ROLES.md",
    "docs/02_REQUIREMENTS/REQUIREMENTS_TRACEABILITY.md",
    "docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md",
    "docs/03_ARCHITECTURE/APPLICATION_ARCHITECTURE.md",
    "docs/03_ARCHITECTURE/API_ARCHITECTURE.md",
    "docs/03_ARCHITECTURE/INTEGRATION_ARCHITECTURE.md",
    "docs/03_ARCHITECTURE/ARCHITECTURE_DECISIONS.md",
    "docs/04_DATABASE/DATABASE_STRATEGY.md",
    "docs/04_DATABASE/DATA_CLASSIFICATION.md",
    "docs/04_DATABASE/DATA_GOVERNANCE.md",
    "docs/05_SECURITY/SECURITY_ARCHITECTURE.md",
    "docs/05_SECURITY/THREAT_MODEL.md",
    "docs/05_SECURITY/ACCESS_CONTROL_POLICY.md",
    "docs/05_SECURITY/PRIVACY_POLICY_DESIGN.md",
    "docs/05_SECURITY/INCIDENT_RESPONSE_PLAN.md",
    "docs/06_QUALITY/TESTING_STRATEGY.md",
    "docs/06_QUALITY/QUALITY_ASSURANCE.md",
    "docs/06_QUALITY/ACCEPTANCE_CRITERIA.md",
    "docs/07_OPERATIONS/DEPLOYMENT_STRATEGY.md",
    "docs/07_OPERATIONS/BACKUP_AND_RECOVERY.md",
    "docs/07_OPERATIONS/MONITORING_STRATEGY.md",
    "docs/07_OPERATIONS/MAINTENANCE_PLAN.md",
    "docs/08_ROADMAP/DEVELOPMENT_ROADMAP.md",
    "docs/08_ROADMAP/MILESTONES.md",
    "docs/08_ROADMAP/RISK_REGISTER.md",
    "docs/09_RESEARCH/RESEARCH_METHODOLOGY.md",
    "docs/09_RESEARCH/SOURCE_VERIFICATION.md",
    "docs/09_RESEARCH/OPEN_QUESTIONS.md",
    "tools/project_validator.py",
    "schemas/requirements.schema.json",
    "tests/test_project_validator.py",
    "releases/README.md",
)

CACHE_DIR_NAMES = frozenset(
    {"__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "node_modules"}
)
FORBIDDEN_FILE_NAMES = frozenset({".env", ".DS_Store", "Thumbs.db"})
FORBIDDEN_TEMP_SUFFIXES = (".tmp", ".bak", ".swp")
COMPILED_SUFFIXES = (".pyc", ".pyo")

DOC_SECTION_DIR_RE = re.compile(r"^[0-9]{2}_[A-Z0-9_]+$")
DOC_MARKDOWN_FILE_RE = re.compile(r"^[A-Z0-9_]+\.md$")
PYTHON_FILE_RE = re.compile(r"^[a-z][a-z0-9_]*\.py$")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")

VALID_MERMAID_HEADERS = (
    "flowchart",
    "graph",
    "sequenceDiagram",
    "classDiagram",
    "stateDiagram",
    "erDiagram",
    "gantt",
    "pie",
    "journey",
    "gitGraph",
    "mindmap",
    "timeline",
    "C4Context",
    "C4Container",
    "C4Component",
)


@dataclass
class ValidationIssue:
    severity: str  # "ERROR" or "WARNING"
    check: str
    path: str
    message: str


@dataclass
class ValidationReport:
    root: Path
    checked_files: int = 0
    markdown_files: int = 0
    json_files: int = 0
    mermaid_blocks: int = 0
    issues: List[ValidationIssue] = field(default_factory=list)

    @property
    def errors(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == "ERROR"]

    @property
    def warnings(self) -> List[ValidationIssue]:
        return [i for i in self.issues if i.severity == "WARNING"]

    @property
    def passed(self) -> bool:
        return len(self.errors) == 0

    def add_error(self, check: str, path: str, message: str) -> None:
        self.issues.append(ValidationIssue("ERROR", check, path, message))

    def add_warning(self, check: str, path: str, message: str) -> None:
        self.issues.append(ValidationIssue("WARNING", check, path, message))

    def to_dict(self) -> dict:
        return {
            "root": str(self.root),
            "passed": self.passed,
            "summary": {
                "checked_files": self.checked_files,
                "markdown_files": self.markdown_files,
                "json_files": self.json_files,
                "mermaid_blocks": self.mermaid_blocks,
                "error_count": len(self.errors),
                "warning_count": len(self.warnings),
            },
            "issues": [
                {
                    "severity": i.severity,
                    "check": i.check,
                    "path": i.path,
                    "message": i.message,
                }
                for i in self.issues
            ],
        }


def _iter_repo_files(root: Path) -> Iterable[Path]:
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        # Skip VCS internals and runtime cache directories when scanning source/doc files
        for skip_dir in (".git", *CACHE_DIR_NAMES):
            if skip_dir in dirnames:
                dirnames.remove(skip_dir)
        for filename in sorted(filenames):
            if any(filename.endswith(s) for s in COMPILED_SUFFIXES):
                continue
            yield current / filename


def _check_required_files(
    root: Path, report: ValidationReport, required_files: Sequence[str]
) -> None:
    for rel in required_files:
        target = root / rel
        if not target.exists():
            report.add_error("required_files", rel, "Required file is missing.")
        elif not target.is_file():
            report.add_error("required_files", rel, "Required path exists but is not a file.")


def _check_forbidden_artifacts(
    root: Path, report: ValidationReport, strict_clean: bool = False
) -> None:
    for dirpath, dirnames, filenames in os.walk(root):
        current = Path(dirpath)
        if ".git" in dirnames:
            dirnames.remove(".git")
        for dname in list(dirnames):
            if dname in CACHE_DIR_NAMES:
                rel = (current / dname).relative_to(root).as_posix()
                msg = f"Runtime cache/dependency directory present: {dname}"
                if strict_clean:
                    report.add_error("forbidden_artifacts", rel, msg)
                else:
                    report.add_warning("cache_artifacts", rel, msg)
                dirnames.remove(dname)
        for fname in filenames:
            fpath = current / fname
            rel = fpath.relative_to(root).as_posix()
            if fname in FORBIDDEN_FILE_NAMES or fname.startswith(".env."):
                if fname != ".env.example":
                    report.add_error(
                        "forbidden_artifacts",
                        rel,
                        f"Forbidden secret or OS artifact found: {fname}",
                    )
            elif any(fname.endswith(suffix) for suffix in FORBIDDEN_TEMP_SUFFIXES):
                report.add_error(
                    "forbidden_artifacts",
                    rel,
                    f"Forbidden temporary file found: {fname}",
                )
            elif any(fname.endswith(suffix) for suffix in COMPILED_SUFFIXES):
                msg = f"Compiled Python cache file present: {fname}"
                if strict_clean:
                    report.add_error("forbidden_artifacts", rel, msg)
                else:
                    report.add_warning("cache_artifacts", rel, msg)


def _check_naming_conventions(root: Path, report: ValidationReport) -> None:
    docs_dir = root / "docs"
    if docs_dir.is_dir():
        for entry in sorted(docs_dir.iterdir()):
            rel = entry.relative_to(root).as_posix()
            if entry.is_dir():
                if not DOC_SECTION_DIR_RE.match(entry.name):
                    report.add_error(
                        "naming_conventions",
                        rel,
                        "Docs section directory must match NN_UPPER_SNAKE_CASE.",
                    )
                for doc_file in sorted(entry.iterdir()):
                    if doc_file.is_file():
                        doc_rel = doc_file.relative_to(root).as_posix()
                        if not DOC_MARKDOWN_FILE_RE.match(doc_file.name):
                            report.add_error(
                                "naming_conventions",
                                doc_rel,
                                "Documentation file under docs/ must match UPPER_SNAKE_CASE.md.",
                            )

    for py_dir_name in ("tools", "tests"):
        py_dir = root / py_dir_name
        if py_dir.is_dir():
            for entry in sorted(py_dir.iterdir()):
                if entry.is_file() and entry.suffix == ".py":
                    rel = entry.relative_to(root).as_posix()
                    if not PYTHON_FILE_RE.match(entry.name):
                        report.add_error(
                            "naming_conventions",
                            rel,
                            "Python file must match lower_snake_case.py.",
                        )


def _strip_fenced_code_blocks(text: str) -> str:
    """Return text with fenced code blocks removed for accurate link scanning."""
    lines = text.splitlines()
    out: List[str] = []
    in_fence = False
    for line in lines:
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence:
            out.append(line)
    return "\n".join(out)


def _check_markdown_file(root: Path, file_path: Path, text: str, report: ValidationReport) -> None:
    rel = file_path.relative_to(root).as_posix()
    report.markdown_files += 1

    has_h1 = any(line.startswith("# ") for line in text.splitlines())
    if not has_h1:
        report.add_error(
            "markdown_structure",
            rel,
            "Markdown file is missing a level-1 heading ('# Title').",
        )

    lines = text.splitlines()
    in_mermaid = False
    mermaid_has_header = False
    mermaid_start_line = 0
    for idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not in_mermaid and stripped.startswith("```mermaid"):
            in_mermaid = True
            mermaid_has_header = False
            mermaid_start_line = idx
            report.mermaid_blocks += 1
        elif in_mermaid and stripped.startswith("```"):
            if not mermaid_has_header:
                report.add_error(
                    "mermaid_syntax",
                    rel,
                    f"Empty Mermaid block at line {mermaid_start_line}.",
                )
            in_mermaid = False
        elif in_mermaid and not mermaid_has_header:
            if stripped and not stripped.startswith("%%"):
                first_token = stripped.split()[0]
                if not any(first_token.startswith(h) for h in VALID_MERMAID_HEADERS):
                    report.add_error(
                        "mermaid_syntax",
                        rel,
                        f"Unrecognized Mermaid diagram header '{first_token}' at line {idx}.",
                    )
                mermaid_has_header = True

    if in_mermaid:
        report.add_error(
            "mermaid_syntax",
            rel,
            f"Unclosed Mermaid code fence starting at line {mermaid_start_line}.",
        )

    link_scan_text = _strip_fenced_code_blocks(text)
    for match in MD_LINK_RE.finditer(link_scan_text):
        raw_target = match.group(1).strip()
        if not raw_target or raw_target.startswith(("#", "http://", "https://", "mailto:")):
            continue
        target_path_str = raw_target.split("#", 1)[0].strip()
        if not target_path_str:
            continue
        resolved = (file_path.parent / target_path_str).resolve()
        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            report.add_error(
                "markdown_links",
                rel,
                f"Relative link escapes repository root: {raw_target}",
            )
            continue
        if not resolved.exists():
            report.add_error(
                "markdown_links",
                rel,
                f"Broken relative Markdown link target: {raw_target}",
            )


def _check_json_file(root: Path, file_path: Path, text: str, report: ValidationReport) -> None:
    rel = file_path.relative_to(root).as_posix()
    report.json_files += 1
    try:
        parsed = json.loads(text)
    except json.JSONDecodeError as exc:
        report.add_error(
            "json_validity",
            rel,
            f"Invalid JSON syntax at line {exc.lineno}, column {exc.colno}: {exc.msg}",
        )
        return

    if file_path.name.endswith(".schema.json"):
        if not isinstance(parsed, dict):
            report.add_error("json_schema", rel, "JSON Schema root must be a JSON object.")
            return
        for key in ("$schema", "title", "type", "required", "properties"):
            if key not in parsed:
                report.add_error(
                    "json_schema",
                    rel,
                    f"JSON Schema is missing required meta-field: '{key}'.",
                )


def validate_repository(
    root: Path,
    required_files: Sequence[str] = REQUIRED_FILES,
    strict_clean: bool = False,
) -> ValidationReport:
    """Run all filesystem, documentation, schema, and naming checks on `root`."""
    resolved_root = root.resolve()
    report = ValidationReport(root=resolved_root)

    if not resolved_root.exists() or not resolved_root.is_dir():
        report.add_error("repository_root", str(resolved_root), "Repository root does not exist.")
        return report

    _check_required_files(resolved_root, report, required_files)
    _check_forbidden_artifacts(resolved_root, report, strict_clean=strict_clean)
    _check_naming_conventions(resolved_root, report)

    for file_path in _iter_repo_files(resolved_root):
        rel = file_path.relative_to(resolved_root).as_posix()
        report.checked_files += 1

        size = file_path.stat().st_size
        if size == 0:
            report.add_error("empty_files", rel, "File is zero bytes (empty).")
            continue

        try:
            text = file_path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            report.add_error("file_encoding", rel, "File is not valid UTF-8 text.")
            continue

        if not text.strip():
            report.add_error("empty_files", rel, "File contains only whitespace.")
            continue

        if file_path.suffix == ".md":
            _check_markdown_file(resolved_root, file_path, text, report)
        elif file_path.suffix == ".json":
            _check_json_file(resolved_root, file_path, text, report)

    return report


def format_report(report: ValidationReport) -> str:
    """Render a clean human-readable validation report."""
    lines = [
        "============================================================",
        "MSU DI — PROJECT VALIDATION REPORT",
        "============================================================",
        f"Repository Root : {report.root}",
        f"Status          : {'PASS' if report.passed else 'FAIL'}",
        f"Files Checked   : {report.checked_files}",
        f"Markdown Files  : {report.markdown_files}",
        f"JSON Files      : {report.json_files}",
        f"Mermaid Blocks  : {report.mermaid_blocks}",
        f"Errors          : {len(report.errors)}",
        f"Warnings        : {len(report.warnings)}",
        "------------------------------------------------------------",
    ]
    if not report.issues:
        lines.append("All structural, documentation, schema, and naming checks passed.")
    else:
        for issue in report.issues:
            lines.append(
                f"[{issue.severity}] ({issue.check}) {issue.path}: {issue.message}"
            )
    lines.append("============================================================")
    return "\n".join(lines)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate MSU DI repository structure, Markdown docs, JSON schemas, and naming."
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to the MSU-DI repository root (defaults to parent of tools/).",
    )
    parser.add_argument(
        "--strict-clean",
        action="store_true",
        help="Treat runtime cache directories (__pycache__, *.pyc) as critical errors.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output the validation report in JSON format.",
    )
    args = parser.parse_args(argv)

    report = validate_repository(args.root, strict_clean=args.strict_clean)
    if args.as_json:
        print(json.dumps(report.to_dict(), indent=2))
    else:
        print(format_report(report))

    return 0 if report.passed else 1


if __name__ == "__main__":
    sys.exit(main())
