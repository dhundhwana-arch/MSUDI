"""SQLite Prototype Database Connection Manager (WS-02).

Enforces `PRAGMA foreign_keys = ON`, WAL journaling (for file-backed DBs),
explicit transaction boundaries, Row dictionary access, and a DB-enforced
read-only connection helper (`open_readonly_connection`) for `SUB-AI-01`
/ `MOD-20` read-only facades (P6-FND-004 / FR-AI-001).
"""

from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

_READ_ONLY_ALLOWED_ACTIONS = frozenset(
    {
        sqlite3.SQLITE_SELECT,
        sqlite3.SQLITE_READ,
        sqlite3.SQLITE_FUNCTION,
    }
)


def _readonly_authorizer(
    action_code: int,
    arg1: str | None,
    arg2: str | None,
    db_name: str | None,
    trigger_name: str | None,
) -> int:
    """SQLite engine-level authorizer allowing strictly SELECT/READ operations."""
    if action_code in _READ_ONLY_ALLOWED_ACTIONS:
        return sqlite3.SQLITE_OK
    if action_code == sqlite3.SQLITE_PRAGMA and (arg1 or "").lower() in {"query_only", "table_info"}:
        return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


class DatabaseManager:
    def __init__(self, db_path: str) -> None:
        self.db_path = db_path
        if db_path != ":memory:":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._conn = self._open_connection()

    def _open_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        if self.db_path != ":memory:":
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.execute("PRAGMA synchronous = NORMAL;")
        return conn

    @property
    def connection(self) -> sqlite3.Connection:
        return self._conn

    @contextmanager
    def open_readonly_connection(self) -> Iterator[sqlite3.Connection]:
        """Yield a DB-enforced read-only SQLite connection (P6-FND-004 / FR-AI-001).

        - For file-backed SQLite databases: opens a dedicated URI connection with
          `mode=ro`, `PRAGMA query_only = ON`, and a strict SELECT-only authorizer.
        - For `:memory:` databases (single-connection SQLite limitation): attaches
          the strict SELECT-only SQLite authorizer to the active connection for the
          duration of the context block and restores unrestricted access on exit.
        """
        if self.db_path != ":memory:":
            uri = f"file:{Path(self.db_path).resolve()}?mode=ro"
            ro_conn = sqlite3.connect(uri, uri=True, check_same_thread=False)
            ro_conn.row_factory = sqlite3.Row
            ro_conn.execute("PRAGMA query_only = ON;")
            ro_conn.set_authorizer(_readonly_authorizer)
            try:
                yield ro_conn
            finally:
                ro_conn.close()
        else:
            self._conn.set_authorizer(_readonly_authorizer)
            try:
                yield self._conn
            finally:
                self._conn.set_authorizer(None)

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        try:
            yield self._conn
            self._conn.commit()
        except Exception:
            self._conn.rollback()
            raise

    def close(self) -> None:
        self._conn.close()
