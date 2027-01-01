"""MOD-01 IAM Data Access Repository (WS-03)."""

from __future__ import annotations

import json
import sqlite3
from typing import Any


class IAMRepository:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def get_user_by_username(self, username: str) -> sqlite3.Row | None:
        return self.conn.execute(
            "SELECT * FROM iam__users WHERE username = ? AND deleted_at IS NULL", (username,)
        ).fetchone()

    def get_user_by_email(self, email: str) -> sqlite3.Row | None:
        return self.conn.execute(
            "SELECT * FROM iam__users WHERE email = ? AND deleted_at IS NULL", (email,)
        ).fetchone()

    def get_user_by_id(self, user_id: str) -> sqlite3.Row | None:
        return self.conn.execute(
            "SELECT * FROM iam__users WHERE id = ? AND deleted_at IS NULL", (user_id,)
        ).fetchone()

    def get_user_roles(self, user_id: str) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            """
            SELECT r.id AS role_id, r.code, r.name, r.requires_mfa,
                   a.id AS assignment_id, a.scope_academic_faculty_id, a.scope_department_id
            FROM iam__user_role_assignments a
            JOIN iam__roles r ON r.id = a.role_id
            WHERE a.user_id = ? AND a.revoked_at IS NULL
            ORDER BY r.code ASC
            """,
            (user_id,),
        ).fetchall()
        return [dict(r) for r in rows]

    def get_user_permissions(self, user_id: str, now_iso: str) -> set[str]:
        role_perms = self.conn.execute(
            """
            SELECT DISTINCT p.code
            FROM iam__user_role_assignments a
            JOIN iam__role_permissions rp ON rp.role_id = a.role_id
            JOIN iam__permissions p ON p.id = rp.permission_id
            WHERE a.user_id = ? AND a.revoked_at IS NULL
            """,
            (user_id,),
        ).fetchall()
        delegated = self.conn.execute(
            """
            SELECT DISTINCT permission_code
            FROM iam__delegated_access_grants
            WHERE grantee_user_id = ? AND revoked_at IS NULL
              AND starts_at <= ? AND expires_at >= ?
            """,
            (user_id, now_iso, now_iso),
        ).fetchall()
        return {r["code"] for r in role_perms} | {r["permission_code"] for r in delegated}

    def list_users(
        self,
        *,
        status: str | None = None,
        user_type: str | None = None,
        sort_by: str = "created_at",
        sort_dir: str = "desc",
        page: int = 1,
        page_size: int = 20,
    ) -> tuple[list[dict[str, Any]], int]:
        allowed_sorts = {"created_at", "username", "email", "status", "user_type"}
        col = sort_by if sort_by in allowed_sorts else "created_at"
        direction = "ASC" if sort_dir.lower() == "asc" else "DESC"

        where = ["deleted_at IS NULL"]
        params: list[Any] = []
        if status:
            where.append("status = ?")
            params.append(status)
        if user_type:
            where.append("user_type = ?")
            params.append(user_type)

        where_sql = " AND ".join(where)
        total = self.conn.execute(
            f"SELECT COUNT(*) AS cnt FROM iam__users WHERE {where_sql}", params
        ).fetchone()["cnt"]

        offset = (page - 1) * page_size
        rows = self.conn.execute(
            f"""
            SELECT id, username, email, full_name, user_type, prn, employee_code,
                   academic_faculty_id, department_id, status, mfa_enabled, created_at, updated_at
            FROM iam__users
            WHERE {where_sql}
            ORDER BY {col} {direction}
            LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        return [dict(r) for r in rows], int(total)

    def check_sod_conflict(self, existing_role_codes: set[str], target_role_code: str) -> str | None:
        rows = self.conn.execute("SELECT role_code_a, role_code_b, reason FROM iam__sod_policy_rules").fetchall()
        for r in rows:
            a, b = r["role_code_a"], r["role_code_b"]
            if (target_role_code == a and b in existing_role_codes) or (
                target_role_code == b and a in existing_role_codes
            ):
                return r["reason"]
        return None
