"""SQLite Prototype Database Connection Manager (WS-02 + Phase 07A/07B).

Enforces `PRAGMA foreign_keys = ON`, WAL journaling (for file-backed DBs),
`PRAGMA busy_timeout = 5000`, thread-safe write serialization (`RLock` for
concurrent ASGI/audit chain safety — P6-FND-005), explicit transaction
boundaries, Row dictionary access, and a DB-enforced read-only connection
helper (`open_readonly_connection` — P6-FND-004 / FR-AI-001).
"""

from __future__ import annotations

import sqlite3
import threading
import weakref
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

_CONN_LOCKS: dict[int, threading.RLock] = {}
_CONN_LOCKS_GUARD = threading.Lock()


def get_connection_lock(conn: sqlite3.Connection) -> threading.RLock:
    """Return a process-wide re-entrant lock associated with a SQLite connection (P6-FND-005)."""
    key = id(conn)
    with _CONN_LOCKS_GUARD:
        lock = _CONN_LOCKS.get(key)
        if lock is None:
            lock = threading.RLock()
            _CONN_LOCKS[key] = lock
            try:
                weakref.finalize(conn, _CONN_LOCKS.pop, key, None)
            except TypeError:
                pass
        return lock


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
        self._write_lock = get_connection_lock(self._conn)

    def _open_connection(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self.db_path, check_same_thread=False, timeout=10.0)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute("PRAGMA busy_timeout = 5000;")
        if self.db_path != ":memory:":
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.execute("PRAGMA synchronous = NORMAL;")
        return conn

    @property
    def connection(self) -> sqlite3.Connection:
        return self._conn

    @property
    def write_lock(self) -> threading.RLock:
        return self._write_lock

    @contextmanager
    def serialized_write(self) -> Iterator[sqlite3.Connection]:
        """Acquire connection-scoped RLock to serialize concurrent SQLite writes (P6-FND-005)."""
        with self._write_lock:
            yield self._conn

    @contextmanager
    def open_readonly_connection(self) -> Iterator[sqlite3.Connection]:
        """Yield a DB-enforced read-only SQLite connection (P6-FND-004 / FR-AI-001)."""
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
            with self._write_lock:
                self._conn.set_authorizer(_readonly_authorizer)
                try:
                    yield self._conn
                finally:
                    self._conn.set_authorizer(None)

    @contextmanager
    def transaction(self) -> Iterator[sqlite3.Connection]:
        with self._write_lock:
            try:
                yield self._conn
                self._conn.commit()
            except Exception:
                self._conn.rollback()
                raise

    def close(self) -> None:
        with self._write_lock:
            _CONN_LOCKS.pop(id(self._conn), None)
            self._conn.close()
