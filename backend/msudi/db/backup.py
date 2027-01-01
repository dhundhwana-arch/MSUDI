"""Online SQLite Backup, SHA-256 Verification, and Restore Utilities (WS-02)."""

from __future__ import annotations

import hashlib
import sqlite3
from pathlib import Path
from typing import Any


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def backup_sqlite_database(source_conn: sqlite3.Connection, dest_path: str | Path) -> dict[str, Any]:
    """Create a consistent online backup of SQLite and return its SHA-256 checksum."""
    target = Path(dest_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists():
        target.unlink()

    dest_conn = sqlite3.connect(str(target))
    try:
        source_conn.backup(dest_conn)
    finally:
        dest_conn.close()

    digest = sha256_file(target)
    return {
        "backup_path": str(target),
        "size_bytes": target.stat().st_size,
        "sha256": digest,
    }


def restore_sqlite_database(
    backup_path: str | Path,
    target_path: str | Path,
    *,
    expected_sha256: str | None = None,
) -> dict[str, Any]:
    """Verify backup integrity (optional SHA-256) and restore into `target_path`."""
    src = Path(backup_path)
    if not src.is_file():
        raise FileNotFoundError(f"Backup file not found: {src}")

    actual_sha = sha256_file(src)
    if expected_sha256 and actual_sha != expected_sha256:
        raise ValueError(f"Backup checksum mismatch: expected {expected_sha256}, got {actual_sha}")

    dst = Path(target_path)
    dst.parent.mkdir(parents=True, exist_ok=True)
    src_conn = sqlite3.connect(str(src))
    dst_conn = sqlite3.connect(str(dst))
    try:
        src_conn.backup(dst_conn)
        integrity = dst_conn.execute("PRAGMA integrity_check;").fetchone()[0]
        if integrity != "ok":
            raise RuntimeError(f"Restored database failed PRAGMA integrity_check: {integrity}")
    finally:
        src_conn.close()
        dst_conn.close()

    return {
        "restored_path": str(dst),
        "verified_sha256": actual_sha,
        "integrity_check": "ok",
    }
