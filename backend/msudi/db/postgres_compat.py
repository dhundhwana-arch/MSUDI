"""PostgreSQL Compatibility, Dialect Translation & Migration Runner (Phase 07B).

Enables deterministic validation and execution of MSU DI migrations (V001–V006)
and parameterized queries against PostgreSQL 15/16+ while preserving 100%
zero-dependency SQLite parity on Android Termux and local developer machines.
"""

from __future__ import annotations

import re
from typing import Any
from urllib.parse import parse_qs, urlparse

from backend.msudi.core.audit import utc_now_iso
from backend.msudi.db.migrations import MIGRATIONS

_AUTOINC_RE = re.compile(r"\bINTEGER\s+PRIMARY\s+KEY\s+AUTOINCREMENT\b", re.IGNORECASE)
_INSERT_OR_IGNORE_RE = re.compile(r"\bINSERT\s+OR\s+IGNORE\s+INTO\b", re.IGNORECASE)
_ALLOWED_SSL_MODES = frozenset({"disable", "allow", "prefer", "require", "verify-ca", "verify-full"})


def translate_sqlite_ddl_to_postgres(sql: str) -> str:
    """Translate portable MSU DI SQLite DDL into valid PostgreSQL 15/16+ DDL."""
    out = _AUTOINC_RE.sub("BIGSERIAL PRIMARY KEY", sql)
    return out


def translate_qmark_to_pyformat(sql: str) -> str:
    """Convert SQLite `?` bind placeholders outside single-quoted string literals to PostgreSQL `%s`."""
    result: list[str] = []
    in_single = False
    i = 0
    n = len(sql)
    while i < n:
        ch = sql[i]
        if ch == "'":
            result.append(ch)
            if in_single and i + 1 < n and sql[i + 1] == "'":
                result.append("'")
                i += 2
                continue
            in_single = not in_single
        elif ch == "?" and not in_single:
            result.append("%s")
        elif ch == "%" and not in_single:
            result.append("%%")
        else:
            result.append(ch)
        i += 1
    return "".join(result)


def split_sql_statements(sql: str) -> list[str]:
    """Split a migration script into individual SQL statements, ignoring comments and blanks."""
    statements: list[str] = []
    buf: list[str] = []
    in_single = False
    for line in sql.splitlines():
        stripped = line.strip()
        if not in_single and stripped.startswith("--"):
            continue
        for ch in line:
            if ch == "'":
                in_single = not in_single
            if ch == ";" and not in_single:
                stmt = "".join(buf).strip()
                if stmt:
                    statements.append(stmt)
                buf = []
            else:
                buf.append(ch)
        buf.append("\n")
    tail = "".join(buf).strip()
    if tail:
        statements.append(tail)
    return statements


def redact_dsn(dsn: str) -> str:
    """Return a log-safe PostgreSQL DSN with credentials redacted."""
    parsed = urlparse(dsn)
    if not parsed.scheme:
        return "[REDACTED_DSN]"
    host = parsed.hostname or "localhost"
    port = f":{parsed.port}" if parsed.port else ""
    db = parsed.path or ""
    user = parsed.username or ""
    auth = f"{user}:[REDACTED]@" if user else ""
    return f"{parsed.scheme}://{auth}{host}{port}{db}"


def validate_postgres_dsn(dsn: str, *, require_ssl: bool = False) -> dict[str, Any]:
    """Validate PostgreSQL connection URL syntax, isolation, and optional TLS enforcement."""
    if not dsn or not isinstance(dsn, str):
        raise ValueError("PostgreSQL DSN must be a non-empty string.")
    parsed = urlparse(dsn.strip())
    if parsed.scheme not in {"postgresql", "postgres"}:
        raise ValueError(f"Unsupported PostgreSQL URL scheme: {parsed.scheme!r}")
    if not parsed.hostname:
        raise ValueError("PostgreSQL DSN must specify a hostname.")
    if not parsed.path or parsed.path == "/":
        raise ValueError("PostgreSQL DSN must specify a database name.")
    query = parse_qs(parsed.query)
    sslmode = (query.get("sslmode", ["prefer"])[0] or "prefer").lower()
    if sslmode not in _ALLOWED_SSL_MODES:
        raise ValueError(f"Invalid PostgreSQL sslmode: {sslmode!r}")
    if require_ssl and sslmode not in {"require", "verify-ca", "verify-full"}:
        raise ValueError(
            f"Staging PostgreSQL DSN requires sslmode in ('require', 'verify-ca', 'verify-full'), got {sslmode!r}."
        )
    return {
        "scheme": parsed.scheme,
        "host": parsed.hostname,
        "port": parsed.port or 5432,
        "database": parsed.path.lstrip("/"),
        "sslmode": sslmode,
        "redacted_dsn": redact_dsn(dsn),
    }


def apply_postgres_migrations(pg_conn: Any) -> list[str]:
    """Apply all MSU DI migrations (V001–V006) idempotently against a live PostgreSQL connection."""
    with pg_conn.cursor() as cur:
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS schema_migrations (
                version TEXT PRIMARY KEY,
                description TEXT NOT NULL,
                applied_at TEXT NOT NULL
            )
            """
        )
        cur.execute("SELECT version FROM schema_migrations")
        applied = {row[0] for row in cur.fetchall()}
    pg_conn.commit()

    newly_applied: list[str] = []
    for mig in MIGRATIONS:
        if mig.version in applied:
            continue
        pg_sql = translate_sqlite_ddl_to_postgres(mig.sql)
        statements = split_sql_statements(pg_sql)
        try:
            with pg_conn.cursor() as cur:
                for stmt in statements:
                    cur.execute(stmt)
                cur.execute(
                    "INSERT INTO schema_migrations (version, description, applied_at) VALUES (%s, %s, %s)",
                    (mig.version, mig.description, utc_now_iso()),
                )
            pg_conn.commit()
        except Exception:
            pg_conn.rollback()
            raise
        newly_applied.append(mig.version)
    return newly_applied
