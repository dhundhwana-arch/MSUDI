"""Tier 1 Centralized Hash-Chained Audit Store (MOD-19) & Outbox Helper (MOD-20).

Implements COR-06 Two-Tier Audit Architecture:
- Tier 1 (`audit__audit_events`): Append-only, SHA-256 hash-chained security,
  authentication, RBAC/SoD, approval, and administrative audit store.
- Sensitive-data redaction: Never stores passwords, raw tokens, secrets, or
  credentials in audit records.
- Transactional Outbox (`integration__outbox_events`): Durable domain event
  handoff table written inside the same database transaction.
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import datetime, timezone
from typing import Any

from backend.msudi.core.ids import generate_uuidv7
from backend.msudi.db.connection import get_connection_lock

GENESIS_HASH = "0" * 64

_SENSITIVE_KEY_TOKENS: tuple[str, ...] = (
    "password",
    "secret",
    "token",
    "authorization",
    "api_key",
    "apikey",
    "credential",
    "private_key",
    "passphrase",
    "totp_code",
    "otp",
)


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


def redact_sensitive_payload(value: Any) -> Any:
    """Recursively redact sensitive keys so secrets/tokens/passwords never reach Tier 1 audit logs."""
    if isinstance(value, dict):
        cleaned: dict[str, Any] = {}
        for k, v in value.items():
            k_lower = str(k).lower()
            if any(tok in k_lower for tok in _SENSITIVE_KEY_TOKENS):
                cleaned[str(k)] = "[REDACTED]"
            else:
                cleaned[str(k)] = redact_sensitive_payload(v)
        return cleaned
    if isinstance(value, list):
        return [redact_sensitive_payload(item) for item in value]
    return value


def _compute_entry_hash(
    *,
    event_id: str,
    prev_hash: str,
    occurred_at: str,
    actor_user_id: str | None,
    module_id: str,
    action: str,
    resource_type: str,
    resource_id: str | None,
    outcome: str,
    correlation_id: str,
    details_json: str,
) -> str:
    canonical = "|".join(
        [
            event_id,
            prev_hash,
            occurred_at,
            actor_user_id or "",
            module_id,
            action,
            resource_type,
            resource_id or "",
            outcome,
            correlation_id,
            details_json,
        ]
    )
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def record_tier1_audit(
    conn: sqlite3.Connection,
    *,
    module_id: str,
    action: str,
    resource_type: str,
    outcome: str,
    correlation_id: str,
    actor_user_id: str | None = None,
    resource_id: str | None = None,
    details: dict[str, Any] | None = None,
) -> str:
    """Append a tamper-evident hash-chained Tier 1 audit event (with mandatory secret redaction)."""
    with get_connection_lock(conn):
        row = conn.execute(
            "SELECT entry_hash FROM audit__audit_events ORDER BY seq_no DESC LIMIT 1"
        ).fetchone()
        prev_hash = row["entry_hash"] if row else GENESIS_HASH

        event_id = generate_uuidv7()
        occurred_at = utc_now_iso()
        safe_details = redact_sensitive_payload(details or {})
        details_json = json.dumps(safe_details, sort_keys=True, separators=(",", ":"))
        entry_hash = _compute_entry_hash(
            event_id=event_id,
            prev_hash=prev_hash,
            occurred_at=occurred_at,
            actor_user_id=actor_user_id,
            module_id=module_id,
            action=action,
            resource_type=resource_type,
            resource_id=resource_id,
            outcome=outcome,
            correlation_id=correlation_id,
            details_json=details_json,
        )
        conn.execute(
            """
            INSERT INTO audit__audit_events (
                id, occurred_at, actor_user_id, module_id, action,
                resource_type, resource_id, outcome, correlation_id,
                details_json, prev_hash, entry_hash
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                event_id,
                occurred_at,
                actor_user_id,
                module_id,
                action,
                resource_type,
                resource_id,
                outcome,
                correlation_id,
                details_json,
                prev_hash,
                entry_hash,
            ),
        )
        return event_id

def verify_tier1_audit_chain(conn: sqlite3.Connection) -> dict[str, Any]:
    """Verify SHA-256 hash chain integrity across all Tier 1 audit events."""
    rows = conn.execute(
        """
        SELECT seq_no, id, occurred_at, actor_user_id, module_id, action,
               resource_type, resource_id, outcome, correlation_id,
               details_json, prev_hash, entry_hash
        FROM audit__audit_events
        ORDER BY seq_no ASC
        """
    ).fetchall()

    expected_prev = GENESIS_HASH
    for r in rows:
        if r["prev_hash"] != expected_prev:
            return {
                "valid": False,
                "checked_count": r["seq_no"],
                "broken_at_seq": r["seq_no"],
                "reason": "prev_hash mismatch",
            }
        recomputed = _compute_entry_hash(
            event_id=r["id"],
            prev_hash=r["prev_hash"],
            occurred_at=r["occurred_at"],
            actor_user_id=r["actor_user_id"],
            module_id=r["module_id"],
            action=r["action"],
            resource_type=r["resource_type"],
            resource_id=r["resource_id"],
            outcome=r["outcome"],
            correlation_id=r["correlation_id"],
            details_json=r["details_json"],
        )
        if recomputed != r["entry_hash"]:
            return {
                "valid": False,
                "checked_count": r["seq_no"],
                "broken_at_seq": r["seq_no"],
                "reason": "entry_hash tamper detected",
            }
        expected_prev = r["entry_hash"]

    return {
        "valid": True,
        "checked_count": len(rows),
        "head_hash": expected_prev,
    }


def enqueue_outbox_event(
    conn: sqlite3.Connection,
    *,
    source_module: str,
    event_type: str,
    aggregate_id: str,
    correlation_id: str,
    payload: dict[str, Any],
) -> str:
    """Persist a transactional outbox event in `integration__outbox_events`."""
    event_id = generate_uuidv7()
    conn.execute(
        """
        INSERT INTO integration__outbox_events (
            id, source_module, event_type, aggregate_id, correlation_id,
            payload_json, status, created_at
        ) VALUES (?, ?, ?, ?, ?, ?, 'PENDING', ?)
        """,
        (
            event_id,
            source_module,
            event_type,
            aggregate_id,
            correlation_id,
            json.dumps(payload, sort_keys=True, separators=(",", ":")),
            utc_now_iso(),
        ),
    )
    return event_id
