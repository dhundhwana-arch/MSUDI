"""Automated unit tests for tools/project_validator.py.

Uses Python's built-in unittest framework and isolated temporary fixtures so
tests run cleanly on Android Termux and standard Linux/CI with zero external
dependencies.
"""

from __future__ import annotations

import io
import json
import sys
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
TOOLS_DIR = REPO_ROOT / "tools"
if str(TOOLS_DIR) not in sys.path:
    sys.path.insert(0, str(TOOLS_DIR))

import project_validator  # noqa: E402


def _create_valid_fixture(root: Path) -> None:
    """Populate a minimal, valid MSU-DI repository fixture inside `root`."""
    sample_schema = {
        "$schema": "https://json-schema.org/draft/2020-12/schema",
        "title": "Fixture Requirement Schema",
        "type": "object",
        "required": ["requirement_id"],
        "properties": {"requirement_id": {"type": "string"}},
    }
    for rel in project_validator.REQUIRED_FILES:
        target = root / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if rel.endswith(".md"):
            target.write_text(
                f"# {target.stem}\n\nSubstantive fixture documentation for `{rel}`.\n",
                encoding="utf-8",
            )
        elif rel.endswith(".json"):
            target.write_text(json.dumps(sample_schema, indent=2), encoding="utf-8")
        elif rel.endswith(".py"):
            target.write_text('"""Fixture Python module."""\nVALUE = 1\n', encoding="utf-8")
        else:
            target.write_text("root = true\n", encoding="utf-8")


class TestProjectValidator(unittest.TestCase):
    """Exercise required-file, empty-file, JSON, Markdown, naming, and CLI checks."""

    def test_valid_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            report = project_validator.validate_repository(root)
            self.assertTrue(report.passed, msg=project_validator.format_report(report))
            self.assertEqual(len(report.errors), 0)
            self.assertEqual(report.checked_files, len(project_validator.REQUIRED_FILES))

    def test_missing_required_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            missing = "docs/05_SECURITY/THREAT_MODEL.md"
            (root / missing).unlink()

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            error_paths = {e.path for e in report.errors if e.check == "required_files"}
            self.assertIn(missing, error_paths)

    def test_zero_byte_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            empty_rel = "docs/02_REQUIREMENTS/MASTER_SRS.md"
            (root / empty_rel).write_text("", encoding="utf-8")

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            error_paths = {e.path for e in report.errors if e.check == "empty_files"}
            self.assertIn(empty_rel, error_paths)

    def test_whitespace_only_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            ws_rel = "CHANGELOG.md"
            (root / ws_rel).write_text("   \n\t\n", encoding="utf-8")

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            error_paths = {e.path for e in report.errors if e.check == "empty_files"}
            self.assertIn(ws_rel, error_paths)

    def test_invalid_json_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            schema_rel = "schemas/requirements.schema.json"
            (root / schema_rel).write_text("{ invalid json", encoding="utf-8")

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            checks = {(e.check, e.path) for e in report.errors}
            self.assertIn(("json_validity", schema_rel), checks)

    def test_broken_relative_markdown_link_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            readme = root / "README.md"
            readme.write_text(
                "# README\n\nSee [Missing Doc](docs/01_PROJECT_FOUNDATION/DOES_NOT_EXIST.md).\n",
                encoding="utf-8",
            )

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            checks = {(e.check, e.path) for e in report.errors}
            self.assertIn(("markdown_links", "README.md"), checks)

    def test_invalid_mermaid_diagram_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            arch = root / "docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md"
            arch.write_text(
                "# System Architecture\n\n```mermaid\ninvalidDiagramType\n  A --> B\n```\n",
                encoding="utf-8",
            )

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            checks = {(e.check, e.path) for e in report.errors}
            self.assertIn(("mermaid_syntax", "docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md"), checks)

    def test_forbidden_secret_file_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            (root / ".env").write_text("SECRET_KEY=do-not-commit\n", encoding="utf-8")

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            checks = {(e.check, e.path) for e in report.errors}
            self.assertIn(("forbidden_artifacts", ".env"), checks)

    def test_naming_convention_violation_detected(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)
            bad_doc = root / "docs/01_PROJECT_FOUNDATION/bad_lowercase_name.md"
            bad_doc.write_text("# Bad Name\n\nContent.\n", encoding="utf-8")

            report = project_validator.validate_repository(root)
            self.assertFalse(report.passed)
            checks = {(e.check, e.path) for e in report.errors}
            self.assertIn(
                ("naming_conventions", "docs/01_PROJECT_FOUNDATION/bad_lowercase_name.md"),
                checks,
            )

    def test_cli_exit_codes_and_failure_reporting(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _create_valid_fixture(root)

            out_pass = io.StringIO()
            with redirect_stdout(out_pass):
                code_pass = project_validator.main(["--root", str(root)])
            self.assertEqual(code_pass, 0)
            self.assertIn("Status          : PASS", out_pass.getvalue())

            (root / "SECURITY.md").unlink()
            out_fail = io.StringIO()
            with redirect_stdout(out_fail):
                code_fail = project_validator.main(["--root", str(root)])
            self.assertEqual(code_fail, 1)
            self.assertIn("Status          : FAIL", out_fail.getvalue())
            self.assertIn("SECURITY.md", out_fail.getvalue())

    def test_actual_repository_passes_validation(self) -> None:
        report = project_validator.validate_repository(REPO_ROOT)
        self.assertTrue(report.passed, msg=project_validator.format_report(report))


if __name__ == "__main__":
    unittest.main()
