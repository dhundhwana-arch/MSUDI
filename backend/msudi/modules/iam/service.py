"""MOD-01 Identity, Authentication, RBAC/ABAC & SoD Service (WS-03)."""

from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timedelta, timezone
from typing import Any

from backend.msudi.core.audit import enqueue_outbox_event, record_tier1_audit, utc_now_iso
from backend.msudi.core.config import AppConfig
from backend.msudi.core.errors import bad_request, conflict, forbidden, not_found, too_many_requests, unauthorized
from backend.msudi.core.ids import generate_opaque_token, generate_uuidv7
from backend.msudi.core.security import (
    SlidingWindowRateLimiter,
    TokenManager,
    generate_totp_secret,
    hash_password,
    hash_token,
    verify_password,
    verify_totp,
)
from backend.msudi.modules.iam.repository import IAMRepository


def _iso_after(seconds: int) -> str:
    return (datetime.now(timezone.utc) + timedelta(seconds=seconds)).strftime("%Y-%m-%dT%H:%M:%S.%fZ")


class IAMService:
    def __init__(self, conn: sqlite3.Connection, config: AppConfig, tokens: TokenManager) -> None:
        self.conn = conn
        self.config = config
        self.tokens = tokens
        self.repo = IAMRepository(conn)
        self.login_limiter = SlidingWindowRateLimiter(config.rate_limit_login_per_min, 60)

    def _mint_session_tokens(self, user_row: sqlite3.Row, *, mfa_verified: bool, correlation_id: str) -> dict[str, Any]:
        user_id = user_row["id"]
        now = utc_now_iso()
        roles = self.repo.get_user_roles(user_id)
        perms = sorted(self.repo.get_user_permissions(user_id, now))

        session_id = generate_uuidv7()
        refresh_token = generate_opaque_token(32)
        self.conn.execute(
            """
            INSERT INTO iam__sessions (id, user_id, refresh_token_hash, mfa_verified, issued_at, expires_at)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (
                session_id,
                user_id,
                hash_token(refresh_token),
                1 if mfa_verified else 0,
                now,
                _iso_after(self.config.refresh_token_ttl_seconds),
            ),
        )
        access_token = self.tokens.issue_jwt(
            {
                "sub": user_id,
                "sid": session_id,
                "username": user_row["username"],
                "user_type": user_row["user_type"],
                "academic_faculty_id": user_row["academic_faculty_id"],
                "department_id": user_row["department_id"],
                "roles": [r["code"] for r in roles],
                "perms": perms,
                "mfa": mfa_verified,
            },
            self.config.access_token_ttl_seconds,
        )
        return {
            "token_type": "Bearer",
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_in": self.config.access_token_ttl_seconds,
            "session_id": session_id,
            "mfa_verified": mfa_verified,
        }

    # 01. POST /api/v1/auth/login
    def login(self, username: str, password: str, *, client_key: str, correlation_id: str) -> dict[str, Any]:
        if not self.login_limiter.allow(f"login:{client_key}:{username}"):
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.login.rate_limited",
                resource_type="user",
                outcome="DENIED",
                correlation_id=correlation_id,
                details={"username": username},
            )
            self.conn.commit()
            raise too_many_requests("Too many login attempts. Please wait before retrying.")

        user = self.repo.get_user_by_username(username)
        if not user or not verify_password(password, user["password_hash"]):
            if user:
                attempts = int(user["failed_login_attempts"]) + 1
                new_status = "LOCKED" if attempts >= 5 else user["status"]
                self.conn.execute(
                    "UPDATE iam__users SET failed_login_attempts = ?, status = ?, updated_at = ? WHERE id = ?",
                    (attempts, new_status, utc_now_iso(), user["id"]),
                )
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.login",
                resource_type="user",
                resource_id=user["id"] if user else None,
                outcome="FAILED",
                correlation_id=correlation_id,
                details={"username": username},
            )
            self.conn.commit()
            raise unauthorized("Invalid username or password.")

        if user["status"] != "ACTIVE":
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.login",
                resource_type="user",
                resource_id=user["id"],
                outcome="DENIED",
                correlation_id=correlation_id,
                details={"status": user["status"]},
            )
            self.conn.commit()
            raise forbidden(f"Account is currently {user['status']}.")

        # Reset failed attempts on valid password
        self.conn.execute(
            "UPDATE iam__users SET failed_login_attempts = 0, updated_at = ? WHERE id = ?",
            (utc_now_iso(), user["id"]),
        )

        roles = self.repo.get_user_roles(user["id"])
        requires_mfa = bool(user["mfa_enabled"]) or any(r["requires_mfa"] for r in roles)
        if requires_mfa:
            challenge_id = generate_uuidv7()
            self.conn.execute(
                "INSERT INTO iam__mfa_challenges (id, user_id, expires_at) VALUES (?, ?, ?)",
                (challenge_id, user["id"], _iso_after(300)),
            )
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.mfa.challenge_issued",
                resource_type="mfa_challenge",
                resource_id=challenge_id,
                actor_user_id=user["id"],
                outcome="SUCCESS",
                correlation_id=correlation_id,
            )
            self.conn.commit()
            return {
                "mfa_required": True,
                "challenge_id": challenge_id,
                "methods": ["totp"],
            }

        bundle = self._mint_session_tokens(user, mfa_verified=False, correlation_id=correlation_id)
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.login",
            resource_type="session",
            resource_id=bundle["session_id"],
            actor_user_id=user["id"],
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return {"mfa_required": False, **bundle}

    # 02. POST /api/v1/auth/mfa/verify
    def verify_mfa(self, challenge_id: str, totp_code: str, *, correlation_id: str) -> dict[str, Any]:
        ch = self.conn.execute(
            "SELECT * FROM iam__mfa_challenges WHERE id = ?", (challenge_id,)
        ).fetchone()
        if not ch or ch["consumed_at"] is not None or ch["expires_at"] < utc_now_iso():
            raise unauthorized("MFA challenge is invalid or expired.")

        user = self.repo.get_user_by_id(ch["user_id"])
        if not user or not user["mfa_secret"] or not verify_totp(user["mfa_secret"], totp_code):
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.mfa.verify",
                resource_type="mfa_challenge",
                resource_id=challenge_id,
                actor_user_id=ch["user_id"],
                outcome="FAILED",
                correlation_id=correlation_id,
            )
            self.conn.commit()
            raise unauthorized("Invalid TOTP verification code.")

        self.conn.execute(
            "UPDATE iam__mfa_challenges SET consumed_at = ? WHERE id = ?",
            (utc_now_iso(), challenge_id),
        )
        bundle = self._mint_session_tokens(user, mfa_verified=True, correlation_id=correlation_id)
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.mfa.verify",
            resource_type="session",
            resource_id=bundle["session_id"],
            actor_user_id=user["id"],
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return bundle

    # 03. POST /api/v1/auth/token/refresh
    def refresh_session(self, refresh_token: str, *, correlation_id: str) -> dict[str, Any]:
        tok_hash = hash_token(refresh_token)
        sess = self.conn.execute(
            "SELECT * FROM iam__sessions WHERE refresh_token_hash = ?", (tok_hash,)
        ).fetchone()
        if not sess:
            raise unauthorized("Invalid refresh token.")

        if sess["revoked_at"] is not None:
            # Reuse detection: revoke all sessions for this user immediately
            now = utc_now_iso()
            self.conn.execute(
                "UPDATE iam__sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL",
                (now, sess["user_id"]),
            )
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.refresh.reuse_detected",
                resource_type="session",
                resource_id=sess["id"],
                actor_user_id=sess["user_id"],
                outcome="DENIED",
                correlation_id=correlation_id,
            )
            self.conn.commit()
            raise unauthorized("Refresh token reuse detected; all active sessions revoked.")

        if sess["expires_at"] < utc_now_iso():
            raise unauthorized("Refresh token has expired.")

        user = self.repo.get_user_by_id(sess["user_id"])
        if not user or user["status"] != "ACTIVE":
            raise unauthorized("Account is not active.")

        bundle = self._mint_session_tokens(user, mfa_verified=bool(sess["mfa_verified"]), correlation_id=correlation_id)
        self.conn.execute(
            "UPDATE iam__sessions SET revoked_at = ?, replaced_by_session_id = ? WHERE id = ?",
            (utc_now_iso(), bundle["session_id"], sess["id"]),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.token.refresh",
            resource_type="session",
            resource_id=bundle["session_id"],
            actor_user_id=user["id"],
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return bundle

    # 04. POST /api/v1/auth/logout
    def logout(self, session_id: str, user_id: str, *, correlation_id: str) -> dict[str, Any]:
        now = utc_now_iso()
        self.conn.execute(
            "UPDATE iam__sessions SET revoked_at = ? WHERE id = ? AND user_id = ? AND revoked_at IS NULL",
            (now, session_id, user_id),
        )
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-01",
            event_type="iam.session.revoked",
            aggregate_id=session_id,
            correlation_id=correlation_id,
            payload={"user_id": user_id, "session_id": session_id},
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.logout",
            resource_type="session",
            resource_id=session_id,
            actor_user_id=user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return {"revoked": True, "session_id": session_id}

    # 05. POST /api/v1/auth/logout-all
    def logout_all(self, user_id: str, *, correlation_id: str) -> dict[str, Any]:
        now = utc_now_iso()
        cur = self.conn.execute(
            "UPDATE iam__sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL",
            (now, user_id),
        )
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-01",
            event_type="iam.user.sessions_revoked_all",
            aggregate_id=user_id,
            correlation_id=correlation_id,
            payload={"user_id": user_id, "revoked_count": cur.rowcount},
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.logout_all",
            resource_type="user",
            resource_id=user_id,
            actor_user_id=user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"revoked_count": cur.rowcount},
        )
        self.conn.commit()
        return {"revoked_all": True, "revoked_count": cur.rowcount}

    # 07. POST /api/v1/auth/password/reset-request
    def request_password_reset(self, email: str, *, correlation_id: str) -> dict[str, Any]:
        user = self.repo.get_user_by_email(email)
        issued_token: str | None = None
        if user:
            issued_token = generate_opaque_token(32)
            tok_id = generate_uuidv7()
            self.conn.execute(
                "INSERT INTO iam__password_reset_tokens (id, user_id, token_hash, expires_at) VALUES (?, ?, ?, ?)",
                (tok_id, user["id"], hash_token(issued_token), _iso_after(900)),
            )
            enqueue_outbox_event(
                self.conn,
                source_module="MOD-01",
                event_type="notifications.password_reset.requested",
                aggregate_id=user["id"],
                correlation_id=correlation_id,
                payload={"user_id": user["id"], "email": user["email"], "delivery_mode": "local_mock"},
            )
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="auth.password.reset_requested",
                resource_type="user",
                resource_id=user["id"],
                outcome="SUCCESS",
                correlation_id=correlation_id,
            )
            self.conn.commit()
        result: dict[str, Any] = {"accepted": True, "message": "If an account matches, a reset notice was queued."}
        # Expose token ONLY in test environment for automated verification; never in staging
        if self.config.env == "test" and issued_token:
            result["_test_reset_token"] = issued_token
        return result

    # 08. POST /api/v1/auth/password/reset-confirm
    def confirm_password_reset(self, reset_token: str, new_password: str, *, correlation_id: str) -> dict[str, Any]:
        row = self.conn.execute(
            "SELECT * FROM iam__password_reset_tokens WHERE token_hash = ?", (hash_token(reset_token),)
        ).fetchone()
        if not row or row["consumed_at"] is not None or row["expires_at"] < utc_now_iso():
            raise bad_request("Password reset token is invalid or expired.")

        try:
            new_hash = hash_password(new_password)
        except ValueError as exc:
            raise bad_request(str(exc)) from exc

        now = utc_now_iso()
        self.conn.execute(
            "UPDATE iam__users SET password_hash = ?, failed_login_attempts = 0, updated_at = ? WHERE id = ?",
            (new_hash, now, row["user_id"]),
        )
        self.conn.execute("UPDATE iam__password_reset_tokens SET consumed_at = ? WHERE id = ?", (now, row["id"]))
        self.conn.execute(
            "UPDATE iam__sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL",
            (now, row["user_id"]),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="auth.password.reset_confirmed",
            resource_type="user",
            resource_id=row["user_id"],
            actor_user_id=row["user_id"],
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return {"password_updated": True, "sessions_revoked": True}

    # 09. GET /api/v1/auth/me
    def get_principal_profile(self, user_id: str) -> dict[str, Any]:
        user = self.repo.get_user_by_id(user_id)
        if not user:
            raise not_found("User account not found.")
        now = utc_now_iso()
        return {
            "id": user["id"],
            "username": user["username"],
            "email": user["email"],
            "full_name": user["full_name"],
            "user_type": user["user_type"],
            "prn": user["prn"],
            "employee_code": user["employee_code"],
            "academic_faculty_id": user["academic_faculty_id"],
            "department_id": user["department_id"],
            "status": user["status"],
            "mfa_enabled": bool(user["mfa_enabled"]),
            "roles": self.repo.get_user_roles(user_id),
            "permissions": sorted(self.repo.get_user_permissions(user_id, now)),
        }

    # 10. POST /api/v1/iam/users
    def create_user(self, payload: dict[str, Any], *, actor_user_id: str, correlation_id: str) -> dict[str, Any]:
        for req_field in ("username", "email", "full_name", "user_type", "password"):
            if not payload.get(req_field):
                raise bad_request(f"Missing required field: {req_field}")

        try:
            pw_hash = hash_password(str(payload["password"]))
        except ValueError as exc:
            raise bad_request(str(exc)) from exc

        user_id = generate_uuidv7()
        now = utc_now_iso()
        mfa_enabled = 1 if payload.get("mfa_enabled") else 0
        mfa_secret = generate_totp_secret() if mfa_enabled else None

        try:
            self.conn.execute(
                """
                INSERT INTO iam__users (
                    id, username, email, full_name, user_type, prn, employee_code,
                    academic_faculty_id, department_id, password_hash, status,
                    mfa_enabled, mfa_secret, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 'ACTIVE', ?, ?, ?, ?)
                """,
                (
                    user_id,
                    payload["username"],
                    payload["email"],
                    payload["full_name"],
                    payload["user_type"],
                    payload.get("prn"),
                    payload.get("employee_code"),
                    payload.get("academic_faculty_id"),
                    payload.get("department_id"),
                    pw_hash,
                    mfa_enabled,
                    mfa_secret,
                    now,
                    now,
                ),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"User with duplicate unique identifier already exists: {exc}") from exc

        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.users.create",
            resource_type="user",
            resource_id=user_id,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"username": payload["username"], "user_type": payload["user_type"]},
        )
        self.conn.commit()
        return self.get_principal_profile(user_id)

    # 12. PATCH /api/v1/iam/users/{user_id}/status
    def update_user_status(
        self, target_user_id: str, new_status: str, *, actor_user_id: str, correlation_id: str
    ) -> dict[str, Any]:
        if new_status not in {"ACTIVE", "LOCKED", "SUSPENDED", "DEACTIVATED"}:
            raise bad_request("Invalid status value.")
        user = self.repo.get_user_by_id(target_user_id)
        if not user:
            raise not_found("User account not found.")

        now = utc_now_iso()
        self.conn.execute(
            "UPDATE iam__users SET status = ?, failed_login_attempts = CASE WHEN ? = 'ACTIVE' THEN 0 ELSE failed_login_attempts END, updated_at = ? WHERE id = ?",
            (new_status, new_status, now, target_user_id),
        )
        if new_status in {"SUSPENDED", "DEACTIVATED", "LOCKED"}:
            self.conn.execute(
                "UPDATE iam__sessions SET revoked_at = ? WHERE user_id = ? AND revoked_at IS NULL",
                (now, target_user_id),
            )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.users.status_changed",
            resource_type="user",
            resource_id=target_user_id,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"old_status": user["status"], "new_status": new_status},
        )
        self.conn.commit()
        return {"id": target_user_id, "status": new_status}

    # 13-15. Roles & Permissions
    def list_roles(self) -> list[dict[str, Any]]:
        rows = self.conn.execute("SELECT id, code, name, description, requires_mfa, is_system FROM iam__roles ORDER BY code ASC").fetchall()
        return [dict(r) for r in rows]

    def create_role(self, payload: dict[str, Any], *, actor_user_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(payload.get("code", "")).strip().upper()
        name = str(payload.get("name", "")).strip()
        desc = str(payload.get("description", "")).strip()
        if not code or not name:
            raise bad_request("Role code and name are required.")
        rid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO iam__roles (id, code, name, description, requires_mfa, is_system, created_at) VALUES (?, ?, ?, ?, ?, 0, ?)",
                (rid, code, name, desc or name, 1 if payload.get("requires_mfa") else 0, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Role code '{code}' already exists.") from exc
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.roles.create",
            resource_type="role",
            resource_id=rid,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"code": code},
        )
        self.conn.commit()
        return {"id": rid, "code": code, "name": name, "requires_mfa": bool(payload.get("requires_mfa"))}

    def list_permissions(self) -> list[dict[str, Any]]:
        rows = self.conn.execute("SELECT id, code, module_id, description FROM iam__permissions ORDER BY code ASC").fetchall()
        return [dict(r) for r in rows]

    # 16. POST /api/v1/iam/users/{user_id}/assignments (Enforces SoDPolicyRule)
    def assign_role(
        self,
        target_user_id: str,
        role_code: str,
        *,
        scope_academic_faculty_id: str | None = None,
        scope_department_id: str | None = None,
        actor_user_id: str,
        correlation_id: str,
    ) -> dict[str, Any]:
        user = self.repo.get_user_by_id(target_user_id)
        if not user:
            raise not_found("User account not found.")
        role = self.conn.execute("SELECT * FROM iam__roles WHERE code = ?", (role_code,)).fetchone()
        if not role:
            raise not_found(f"Role '{role_code}' not found.")

        existing = {r["code"] for r in self.repo.get_user_roles(target_user_id)}
        if role_code in existing:
            raise conflict(f"User already holds active role '{role_code}'.")

        sod_reason = self.repo.check_sod_conflict(existing, role_code)
        if sod_reason:
            record_tier1_audit(
                self.conn,
                module_id="MOD-01",
                action="iam.assignments.sod_blocked",
                resource_type="user",
                resource_id=target_user_id,
                actor_user_id=actor_user_id,
                outcome="DENIED",
                correlation_id=correlation_id,
                details={"target_role": role_code, "reason": sod_reason},
            )
            self.conn.commit()
            raise conflict(f"Separation of Duties violation: {sod_reason}", sod_rule_violated=True)

        aid = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO iam__user_role_assignments (
                id, user_id, role_id, scope_academic_faculty_id, scope_department_id, assigned_by, assigned_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (aid, target_user_id, role["id"], scope_academic_faculty_id, scope_department_id, actor_user_id, utc_now_iso()),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.assignments.create",
            resource_type="role_assignment",
            resource_id=aid,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"target_user_id": target_user_id, "role_code": role_code},
        )
        self.conn.commit()
        return {"assignment_id": aid, "user_id": target_user_id, "role_code": role_code}

    # 17. DELETE /api/v1/iam/users/{user_id}/assignments/{assignment_id}
    def revoke_assignment(
        self, target_user_id: str, assignment_id: str, *, actor_user_id: str, correlation_id: str
    ) -> dict[str, Any]:
        cur = self.conn.execute(
            "UPDATE iam__user_role_assignments SET revoked_at = ? WHERE id = ? AND user_id = ? AND revoked_at IS NULL",
            (utc_now_iso(), assignment_id, target_user_id),
        )
        if cur.rowcount == 0:
            raise not_found("Active role assignment not found.")
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-01",
            event_type="iam.user.role_revoked",
            aggregate_id=target_user_id,
            correlation_id=correlation_id,
            payload={"user_id": target_user_id, "assignment_id": assignment_id},
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.assignments.revoke",
            resource_type="role_assignment",
            resource_id=assignment_id,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return {"revoked": True, "assignment_id": assignment_id}

    # 18. POST /api/v1/iam/delegations
    def create_delegation(self, payload: dict[str, Any], *, actor_user_id: str, correlation_id: str) -> dict[str, Any]:
        grantee = payload.get("grantee_user_id")
        perm = payload.get("permission_code")
        reason = payload.get("reason", "")
        ttl_hours = int(payload.get("ttl_hours", 24))
        if not grantee or not perm or ttl_hours <= 0 or ttl_hours > 168:
            raise bad_request("Valid grantee_user_id, permission_code, and ttl_hours (1..168) are required.")
        if not self.repo.get_user_by_id(grantee):
            raise not_found("Grantee user not found.")
        now = utc_now_iso()
        exp = _iso_after(ttl_hours * 3600)
        gid = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO iam__delegated_access_grants (
                id, grantor_user_id, grantee_user_id, permission_code,
                scope_department_id, reason, starts_at, expires_at, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (gid, actor_user_id, grantee, perm, payload.get("scope_department_id"), reason, now, exp, now),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.delegations.create",
            resource_type="delegation",
            resource_id=gid,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"grantee_user_id": grantee, "permission_code": perm},
        )
        self.conn.commit()
        return {"id": gid, "grantee_user_id": grantee, "permission_code": perm, "expires_at": exp}

    # 19. POST /api/v1/iam/service-accounts
    def create_service_account(self, payload: dict[str, Any], *, actor_user_id: str, correlation_id: str) -> dict[str, Any]:
        name = str(payload.get("name", "")).strip()
        owner_mod = str(payload.get("owner_module", "")).strip()
        perms = payload.get("allowed_permissions", [])
        if not name or not owner_mod or not isinstance(perms, list):
            raise bad_request("name, owner_module, and allowed_permissions list are required.")
        sa_id = generate_uuidv7()
        raw_key = generate_opaque_token(32)
        try:
            self.conn.execute(
                """
                INSERT INTO iam__service_accounts (
                    id, name, owner_module, allowed_permissions_json, api_key_hash, status, created_by, created_at
                ) VALUES (?, ?, ?, ?, ?, 'ACTIVE', ?, ?)
                """,
                (sa_id, name, owner_mod, json.dumps(perms), hash_token(raw_key), actor_user_id, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Service account '{name}' already exists.") from exc
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.service_accounts.create",
            resource_type="service_account",
            resource_id=sa_id,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"name": name, "owner_module": owner_mod},
        )
        self.conn.commit()
        return {
            "id": sa_id,
            "name": name,
            "owner_module": owner_mod,
            "allowed_permissions": perms,
            "api_key_once": raw_key,
        }

    # 20. POST /api/v1/iam/keys/rotate
    def rotate_signing_key(self, new_kid: str, *, actor_user_id: str, correlation_id: str) -> dict[str, Any]:
        if not new_kid or len(new_kid) < 4:
            raise bad_request("A valid new_kid identifier is required.")
        res = self.tokens.rotate_key(new_kid)
        record_tier1_audit(
            self.conn,
            module_id="MOD-01",
            action="iam.keys.rotate",
            resource_type="signing_key",
            resource_id=new_kid,
            actor_user_id=actor_user_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
        )
        self.conn.commit()
        return res
