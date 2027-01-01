"""Forward-only versioned database migration runner for MSU DI (WS-02).

All tables use immutable RFC 9562 UUIDv7 surrogate primary keys (`TEXT` in SQLite,
native `UUID` in PostgreSQL) and follow `<schema>__<plural_table>` naming.
"""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass
from datetime import datetime, timezone


@dataclass(frozen=True)
class Migration:
    version: str
    description: str
    sql: str


MIGRATIONS: tuple[Migration, ...] = (
    Migration(
        version="V001",
        description="Core IAM (MOD-01), Tier 1 Audit (MOD-19), and Transactional Outbox (MOD-20)",
        sql="""
        CREATE TABLE IF NOT EXISTS iam__users (
            id TEXT PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            full_name TEXT NOT NULL,
            user_type TEXT NOT NULL,
            prn TEXT UNIQUE,
            employee_code TEXT UNIQUE,
            academic_faculty_id TEXT,
            department_id TEXT,
            password_hash TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'LOCKED', 'SUSPENDED', 'DEACTIVATED')),
            mfa_enabled INTEGER NOT NULL DEFAULT 0,
            mfa_secret TEXT,
            failed_login_attempts INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            deleted_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__roles (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            name TEXT NOT NULL,
            description TEXT NOT NULL,
            requires_mfa INTEGER NOT NULL DEFAULT 0,
            is_system INTEGER NOT NULL DEFAULT 0,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__permissions (
            id TEXT PRIMARY KEY,
            code TEXT NOT NULL UNIQUE,
            module_id TEXT NOT NULL,
            description TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__role_permissions (
            role_id TEXT NOT NULL REFERENCES iam__roles(id) ON DELETE CASCADE,
            permission_id TEXT NOT NULL REFERENCES iam__permissions(id) ON DELETE CASCADE,
            PRIMARY KEY (role_id, permission_id)
        );

        CREATE TABLE IF NOT EXISTS iam__user_role_assignments (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            role_id TEXT NOT NULL REFERENCES iam__roles(id) ON DELETE CASCADE,
            scope_academic_faculty_id TEXT,
            scope_department_id TEXT,
            assigned_by TEXT REFERENCES iam__users(id),
            assigned_at TEXT NOT NULL,
            revoked_at TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_iam_assignments_user
            ON iam__user_role_assignments(user_id, revoked_at);

        CREATE TABLE IF NOT EXISTS iam__sod_policy_rules (
            id TEXT PRIMARY KEY,
            role_code_a TEXT NOT NULL,
            role_code_b TEXT NOT NULL,
            reason TEXT NOT NULL,
            UNIQUE (role_code_a, role_code_b)
        );

        CREATE TABLE IF NOT EXISTS iam__sessions (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            refresh_token_hash TEXT NOT NULL UNIQUE,
            mfa_verified INTEGER NOT NULL DEFAULT 0,
            issued_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            revoked_at TEXT,
            replaced_by_session_id TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_iam_sessions_user
            ON iam__sessions(user_id, revoked_at);

        CREATE TABLE IF NOT EXISTS iam__mfa_challenges (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            expires_at TEXT NOT NULL,
            consumed_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__password_reset_tokens (
            id TEXT PRIMARY KEY,
            user_id TEXT NOT NULL REFERENCES iam__users(id) ON DELETE CASCADE,
            token_hash TEXT NOT NULL UNIQUE,
            expires_at TEXT NOT NULL,
            consumed_at TEXT
        );

        CREATE TABLE IF NOT EXISTS iam__delegated_access_grants (
            id TEXT PRIMARY KEY,
            grantor_user_id TEXT NOT NULL REFERENCES iam__users(id),
            grantee_user_id TEXT NOT NULL REFERENCES iam__users(id),
            permission_code TEXT NOT NULL,
            scope_department_id TEXT,
            reason TEXT NOT NULL,
            starts_at TEXT NOT NULL,
            expires_at TEXT NOT NULL,
            revoked_at TEXT,
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS iam__service_accounts (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            owner_module TEXT NOT NULL,
            allowed_permissions_json TEXT NOT NULL,
            api_key_hash TEXT NOT NULL UNIQUE,
            status TEXT NOT NULL DEFAULT 'ACTIVE' CHECK (status IN ('ACTIVE', 'REVOKED')),
            created_by TEXT REFERENCES iam__users(id),
            created_at TEXT NOT NULL
        );

        CREATE TABLE IF NOT EXISTS audit__audit_events (
            seq_no INTEGER PRIMARY KEY AUTOINCREMENT,
            id TEXT NOT NULL UNIQUE,
            occurred_at TEXT NOT NULL,
            actor_user_id TEXT,
            module_id TEXT NOT NULL,
            action TEXT NOT NULL,
            resource_type TEXT NOT NULL,
            resource_id TEXT,
            outcome TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            details_json TEXT NOT NULL,
            prev_hash TEXT NOT NULL,
            entry_hash TEXT NOT NULL
        );

        CREATE INDEX IF NOT EXISTS idx_audit_events_module_action
            ON audit__audit_events(module_id, action, occurred_at);

        CREATE TABLE IF NOT EXISTS integration__outbox_events (
            id TEXT PRIMARY KEY,
            source_module TEXT NOT NULL,
            event_type TEXT NOT NULL,
            aggregate_id TEXT NOT NULL,
            correlation_id TEXT NOT NULL,
            payload_json TEXT NOT NULL,
            status TEXT NOT NULL DEFAULT 'PENDING' CHECK (status IN ('PENDING', 'DISPATCHED', 'FAILED')),
            created_at TEXT NOT NULL,
            dispatched_at TEXT
        );

        CREATE INDEX IF NOT EXISTS idx_outbox_status
            ON integration__outbox_events(status, created_at);
        """,
    ),
)


def apply_migrations(conn: sqlite3.Connection) -> list[str]:
    """Apply all pending forward-only migrations idempotently."""
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS schema_migrations (
            version TEXT PRIMARY KEY,
            description TEXT NOT NULL,
            applied_at TEXT NOT NULL
        );
        """
    )
    applied_rows = conn.execute("SELECT version FROM schema_migrations").fetchall()
    already_applied = {r["version"] for r in applied_rows}

    newly_applied: list[str] = []
    for mig in MIGRATIONS:
        if mig.version in already_applied:
            continue
        conn.executescript(mig.sql)
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.execute(
            "INSERT INTO schema_migrations (version, description, applied_at) VALUES (?, ?, ?)",
            (mig.version, mig.description, datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")),
        )
        conn.commit()
        newly_applied.append(mig.version)
    return newly_applied
