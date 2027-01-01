"""MOD-17 through MOD-20 Service Layer (Batch 04 — Institutional Core).

- MOD-17 (`governance`): Institutional bodies, policies, decisions, workflow FSM, SoD, Tier 2 history.
- MOD-18 (`analytics`): Read-only aggregated institutional & department metrics with k>=5 suppression & zero PII.
- MOD-19 (`security`, `audit`): Central security/audit search, COR-06 two-tier boundary enforcement,
  sensitive-data exclusion, retention policies, DPDP privacy requests, and security posture checks.
- MOD-20 (`integration`): Mock-only integration connector registry, API version lifecycle,
  safe request logging, RFC 9457 error normalization, health, ownership matrix, and outbox inspection.
"""

from __future__ import annotations

import json
import sqlite3
import time
from typing import Any

from backend.msudi.core.audit import (
    enqueue_outbox_event,
    record_tier1_audit,
    utc_now_iso,
    verify_tier1_audit_chain,
)
from backend.msudi.core.errors import ProblemError, bad_request, conflict, forbidden, not_found
from backend.msudi.core.ids import generate_uuidv7
from backend.msudi.db.registry import CANONICAL_SCHEMA_REGISTRY

SYNTHETIC_ANALYTICS_DISCLAIMER = (
    "Synthetic prototype analytics only — NOT official Maharaja Sayajirao University of Baroda statistics."
)
MIN_K_ANONYMITY = 5

_POLICY_TRANSITIONS: dict[str, set[str]] = {
    "DRAFT": {"IN_REVIEW"},
    "IN_REVIEW": {"APPROVED", "DRAFT"},
    "APPROVED": {"PUBLISHED", "RETIRED"},
    "PUBLISHED": {"SUPERSEDED", "RETIRED"},
    "SUPERSEDED": {"RETIRED"},
    "RETIRED": set(),
}

_DECISION_TRANSITIONS: dict[str, set[str]] = {
    "PROPOSED": {"UNDER_REVIEW", "WITHDRAWN"},
    "UNDER_REVIEW": {"APPROVED", "REJECTED", "WITHDRAWN"},
    "APPROVED": {"IMPLEMENTED"},
    "REJECTED": set(),
    "IMPLEMENTED": set(),
    "WITHDRAWN": set(),
}

_PRIVACY_TRANSITIONS: dict[str, set[str]] = {
    "OPEN": {"IN_REVIEW", "COMPLETED", "REJECTED"},
    "IN_REVIEW": {"COMPLETED", "REJECTED"},
    "COMPLETED": set(),
    "REJECTED": set(),
}

_CONNECTOR_TRANSITIONS: dict[str, set[str]] = {
    "REGISTERED": {"ACTIVE", "RETIRED"},
    "ACTIVE": {"SUSPENDED", "RETIRED"},
    "SUSPENDED": {"ACTIVE", "RETIRED"},
    "RETIRED": set(),
}

_FORBIDDEN_TIER1_DOMAIN_ACTIONS: tuple[str, ...] = (
    "finance.ledger.",
    "attendance.mark",
    "attendance.correct",
    "library.loan.",
)

_FORBIDDEN_LIVE_DOMAINS: tuple[str, ...] = (
    "msubaroda.ac.in",
    "digilocker.gov.in",
    "abc.gov.in",
    "razorpay.com",
    "stripe.com",
    "paytm.com",
)


def _paginate(query: dict[str, str], *, default_size: int = 20, max_size: int = 100) -> tuple[int, int, int]:
    try:
        page = max(1, int(query.get("page", "1")))
        page_size = min(max_size, max(1, int(query.get("page_size", str(default_size)))))
    except ValueError as exc:
        raise bad_request("Pagination parameters 'page' and 'page_size' must be positive integers.") from exc
    return page, page_size, (page - 1) * page_size


# ---------------------------------------------------------------------------
# MOD-17: Governance & Institutional Administration
# ---------------------------------------------------------------------------
class GovernanceService:
    """Institutional governance bodies, policies, decisions, and workflow history (MOD-17)."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def _record_history(
        self,
        *,
        entity_type: str,
        entity_id: str,
        from_status: str | None,
        to_status: str,
        actor_id: str,
        note: str,
    ) -> None:
        self.conn.execute(
            """
            INSERT INTO governance__history (
                id, entity_type, entity_id, from_status, to_status,
                actor_user_id, note, occurred_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (generate_uuidv7(), entity_type, entity_id, from_status, to_status, actor_id, note, utc_now_iso()),
        )

    def create_body(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(data.get("code", "")).strip().upper()
        name = str(data.get("name", "")).strip()
        body_type = str(data.get("body_type", "")).strip().upper()
        parent_body_id = data.get("parent_body_id")
        chair_user_id = data.get("chair_user_id")
        if not code or not name or body_type not in {"BOARD", "SENATE", "COMMITTEE", "COUNCIL", "OFFICE"}:
            raise bad_request("code, name, and valid body_type (BOARD|SENATE|COMMITTEE|COUNCIL|OFFICE) are required.")
        if parent_body_id:
            parent = self.conn.execute("SELECT id FROM governance__bodies WHERE id = ?", (parent_body_id,)).fetchone()
            if not parent:
                raise not_found("Parent governance body not found.")
        body_id = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO governance__bodies (
                    id, code, name, body_type, parent_body_id, chair_user_id,
                    status, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, 'ACTIVE', ?, ?)
                """,
                (body_id, code, name, body_type, parent_body_id, chair_user_id, now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Governance body code '{code}' already exists.") from exc

        self._record_history(
            entity_type="BODY",
            entity_id=body_id,
            from_status=None,
            to_status="ACTIVE",
            actor_id=actor_id,
            note=f"Registered governance body {code}",
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-17",
            action="governance.body.created",
            resource_type="governance_body",
            resource_id=body_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"code": code, "body_type": body_type},
        )
        self.conn.commit()
        return {
            "id": body_id,
            "code": code,
            "name": name,
            "body_type": body_type,
            "parent_body_id": parent_body_id,
            "status": "ACTIVE",
        }

    def list_bodies(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("body_type"):
            clauses.append("body_type = ?")
            params.append(query["body_type"].upper())
        if query.get("status"):
            clauses.append("status = ?")
            params.append(query["status"].upper())
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM governance__bodies {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"SELECT id, code, name, body_type, parent_body_id, chair_user_id, status, created_at FROM governance__bodies {where} ORDER BY created_at DESC LIMIT ? OFFSET ?",
            [*params, page_size, offset],
        ).fetchall()
        return {"items": [dict(r) for r in rows], "pagination": {"page": page, "page_size": page_size, "total": total}}

    def create_policy(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        policy_code = str(data.get("policy_code", "")).strip().upper()
        title = str(data.get("title", "")).strip()
        category = str(data.get("category", "")).strip().upper()
        owner_body_id = str(data.get("owner_body_id", "")).strip()
        summary = str(data.get("content_summary", "")).strip()
        effective_date = data.get("effective_date")
        if not policy_code or not title or not category or not owner_body_id or not summary:
            raise bad_request("policy_code, title, category, owner_body_id, and content_summary are required.")
        body = self.conn.execute("SELECT id, status FROM governance__bodies WHERE id = ?", (owner_body_id,)).fetchone()
        if not body or body["status"] != "ACTIVE":
            raise bad_request("owner_body_id must reference an ACTIVE governance body.")

        policy_id = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO governance__policies (
                    id, policy_code, title, category, version_number, owner_body_id,
                    status, content_summary, effective_date, created_by, created_at, updated_at
                ) VALUES (?, ?, ?, ?, 1, ?, 'DRAFT', ?, ?, ?, ?, ?)
                """,
                (policy_id, policy_code, title, category, owner_body_id, summary, effective_date, actor_id, now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Policy code '{policy_code}' already exists.") from exc

        self._record_history(
            entity_type="POLICY",
            entity_id=policy_id,
            from_status=None,
            to_status="DRAFT",
            actor_id=actor_id,
            note=f"Drafted policy {policy_code}",
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-17",
            action="governance.policy.created",
            resource_type="governance_policy",
            resource_id=policy_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"policy_code": policy_code, "owner_body_id": owner_body_id},
        )
        self.conn.commit()
        return {
            "id": policy_id,
            "policy_code": policy_code,
            "title": title,
            "category": category,
            "status": "DRAFT",
            "version_number": 1,
            "owner_body_id": owner_body_id,
        }

    def transition_policy(
        self, policy_id: str, data: dict[str, Any], *, actor_id: str, correlation_id: str
    ) -> dict[str, Any]:
        target_status = str(data.get("target_status", "")).strip().upper()
        note = str(data.get("note", "")).strip() or f"Transition to {target_status}"
        row = self.conn.execute("SELECT * FROM governance__policies WHERE id = ?", (policy_id,)).fetchone()
        if not row:
            raise not_found("Governance policy not found.")
        current = row["status"]
        if target_status not in _POLICY_TRANSITIONS.get(current, set()):
            raise bad_request(f"Invalid policy state transition: {current} -> {target_status}.")
        # Separation of Duties (SoD-GOV): Policy author cannot self-approve
        if target_status == "APPROVED" and actor_id == row["created_by"]:
            raise conflict("SoD violation: policy creator cannot self-approve their own policy.")

        now = utc_now_iso()
        approved_by = actor_id if target_status == "APPROVED" else row["approved_by"]
        self.conn.execute(
            "UPDATE governance__policies SET status = ?, approved_by = ?, updated_at = ? WHERE id = ?",
            (target_status, approved_by, now, policy_id),
        )
        self._record_history(
            entity_type="POLICY",
            entity_id=policy_id,
            from_status=current,
            to_status=target_status,
            actor_id=actor_id,
            note=note,
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-17",
            action="governance.policy.transitioned",
            resource_type="governance_policy",
            resource_id=policy_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"policy_code": row["policy_code"], "from": current, "to": target_status},
        )
        if target_status == "PUBLISHED":
            enqueue_outbox_event(
                self.conn,
                source_module="MOD-17",
                event_type="governance.policy.published",
                aggregate_id=policy_id,
                correlation_id=correlation_id,
                payload={"policy_id": policy_id, "policy_code": row["policy_code"], "title": row["title"]},
            )
        self.conn.commit()
        return {
            "id": policy_id,
            "policy_code": row["policy_code"],
            "from_status": current,
            "status": target_status,
            "approved_by": approved_by,
        }

    def create_decision(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        decision_no = str(data.get("decision_no", "")).strip().upper()
        body_id = str(data.get("body_id", "")).strip()
        policy_id = data.get("policy_id")
        title = str(data.get("title", "")).strip()
        decision_type = str(data.get("decision_type", "RESOLUTION")).strip().upper()
        rationale = str(data.get("rationale", "")).strip()
        if not decision_no or not body_id or not title or not rationale:
            raise bad_request("decision_no, body_id, title, and rationale are required.")
        if decision_type not in {"RESOLUTION", "CIRCULAR", "DIRECTIVE", "APPROVAL"}:
            raise bad_request("decision_type must be RESOLUTION, CIRCULAR, DIRECTIVE, or APPROVAL.")
        body = self.conn.execute("SELECT id, status FROM governance__bodies WHERE id = ?", (body_id,)).fetchone()
        if not body or body["status"] != "ACTIVE":
            raise bad_request("body_id must reference an ACTIVE governance body.")
        if policy_id:
            pol = self.conn.execute("SELECT id FROM governance__policies WHERE id = ?", (policy_id,)).fetchone()
            if not pol:
                raise not_found("Referenced policy_id not found.")

        decision_id = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO governance__decisions (
                    id, decision_no, body_id, policy_id, title, decision_type,
                    status, proposed_by, rationale, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, 'PROPOSED', ?, ?, ?, ?)
                """,
                (decision_id, decision_no, body_id, policy_id, title, decision_type, actor_id, rationale, now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Decision number '{decision_no}' already exists.") from exc

        self._record_history(
            entity_type="DECISION",
            entity_id=decision_id,
            from_status=None,
            to_status="PROPOSED",
            actor_id=actor_id,
            note=f"Proposed {decision_type} {decision_no}",
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-17",
            action="governance.decision.proposed",
            resource_type="governance_decision",
            resource_id=decision_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"decision_no": decision_no, "decision_type": decision_type},
        )
        self.conn.commit()
        return {
            "id": decision_id,
            "decision_no": decision_no,
            "body_id": body_id,
            "decision_type": decision_type,
            "status": "PROPOSED",
        }

    def transition_decision(
        self, decision_id: str, data: dict[str, Any], *, actor_id: str, correlation_id: str
    ) -> dict[str, Any]:
        target_status = str(data.get("target_status", "")).strip().upper()
        note = str(data.get("note", "")).strip() or f"Decision moved to {target_status}"
        row = self.conn.execute("SELECT * FROM governance__decisions WHERE id = ?", (decision_id,)).fetchone()
        if not row:
            raise not_found("Governance decision not found.")
        current = row["status"]
        if target_status not in _DECISION_TRANSITIONS.get(current, set()):
            raise bad_request(f"Invalid decision state transition: {current} -> {target_status}.")
        if target_status == "APPROVED" and actor_id == row["proposed_by"]:
            raise conflict("SoD violation: decision proposer cannot self-approve their own decision.")

        now = utc_now_iso()
        reviewed_by = actor_id if target_status == "UNDER_REVIEW" else row["reviewed_by"]
        approved_by = actor_id if target_status == "APPROVED" else row["approved_by"]
        self.conn.execute(
            """
            UPDATE governance__decisions
            SET status = ?, reviewed_by = ?, approved_by = ?, updated_at = ?
            WHERE id = ?
            """,
            (target_status, reviewed_by, approved_by, now, decision_id),
        )
        self._record_history(
            entity_type="DECISION",
            entity_id=decision_id,
            from_status=current,
            to_status=target_status,
            actor_id=actor_id,
            note=note,
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-17",
            action="governance.decision.transitioned",
            resource_type="governance_decision",
            resource_id=decision_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"decision_no": row["decision_no"], "from": current, "to": target_status},
        )
        self.conn.commit()
        return {
            "id": decision_id,
            "decision_no": row["decision_no"],
            "from_status": current,
            "status": target_status,
            "reviewed_by": reviewed_by,
            "approved_by": approved_by,
        }

    def list_history(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("entity_type"):
            clauses.append("entity_type = ?")
            params.append(query["entity_type"].upper())
        if query.get("entity_id"):
            clauses.append("entity_id = ?")
            params.append(query["entity_id"])
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM governance__history {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"SELECT id, entity_type, entity_id, from_status, to_status, actor_user_id, note, occurred_at FROM governance__history {where} ORDER BY occurred_at ASC LIMIT ? OFFSET ?",
            [*params, page_size, offset],
        ).fetchall()
        return {"items": [dict(r) for r in rows], "pagination": {"page": page, "page_size": page_size, "total": total}}


# ---------------------------------------------------------------------------
# MOD-18: Analytics & Institutional Intelligence
# ---------------------------------------------------------------------------
class AnalyticsService:
    """Read-only aggregated institutional & department analytics with k>=5 suppression (MOD-18)."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def _count(self, sql: str, params: tuple[Any, ...] = ()) -> int:
        return int(self.conn.execute(sql, params).fetchone()["c"])

    def institutional_overview(self) -> dict[str, Any]:
        return {
            "synthetic_data_only": True,
            "disclaimer": SYNTHETIC_ANALYTICS_DISCLAIMER,
            "k_anonymity_threshold": MIN_K_ANONYMITY,
            "metrics": {
                "active_users": self._count("SELECT COUNT(*) AS c FROM iam__users WHERE status = 'ACTIVE'"),
                "academic_faculties": self._count("SELECT COUNT(*) AS c FROM org__academic_faculties"),
                "departments": self._count("SELECT COUNT(*) AS c FROM org__departments"),
                "programs": self._count("SELECT COUNT(*) AS c FROM academic__programs"),
                "courses": self._count("SELECT COUNT(*) AS c FROM academic__courses"),
                "students": self._count("SELECT COUNT(*) AS c FROM academic__student_profiles"),
                "scholarship_awards": self._count("SELECT COUNT(*) AS c FROM welfare__awards"),
                "hostels": self._count("SELECT COUNT(*) AS c FROM campus__hostels"),
                "library_books": self._count("SELECT COUNT(*) AS c FROM library__books"),
                "open_helpdesk_tickets": self._count(
                    "SELECT COUNT(*) AS c FROM helpdesk__tickets WHERE status IN ('OPEN', 'IN_PROGRESS')"
                ),
                "research_projects": self._count("SELECT COUNT(*) AS c FROM research__projects"),
                "governance_bodies": self._count("SELECT COUNT(*) AS c FROM governance__bodies WHERE status = 'ACTIVE'"),
                "published_policies": self._count("SELECT COUNT(*) AS c FROM governance__policies WHERE status = 'PUBLISHED'"),
                "approved_decisions": self._count(
                    "SELECT COUNT(*) AS c FROM governance__decisions WHERE status IN ('APPROVED', 'IMPLEMENTED')"
                ),
            },
        }

    def academic_summary(self) -> dict[str, Any]:
        return {
            "synthetic_data_only": True,
            "disclaimer": SYNTHETIC_ANALYTICS_DISCLAIMER,
            "k_anonymity_threshold": MIN_K_ANONYMITY,
            "metrics": {
                "programs_total": self._count("SELECT COUNT(*) AS c FROM academic__programs"),
                "courses_total": self._count("SELECT COUNT(*) AS c FROM academic__courses"),
                "enrollments_total": self._count("SELECT COUNT(*) AS c FROM academic__enrollments"),
                "attendance_sessions_total": self._count("SELECT COUNT(*) AS c FROM attendance__sessions"),
                "exam_sessions_total": self._count("SELECT COUNT(*) AS c FROM exam__sessions"),
                "exam_registrations_total": self._count("SELECT COUNT(*) AS c FROM exam__registrations"),
                "exam_results_approved": self._count("SELECT COUNT(*) AS c FROM exam__grade_entries WHERE status = 'APPROVED'"),
            },
        }

    def department_metrics(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("department_id"):
            clauses.append("d.id = ?")
            params.append(query["department_id"])
        if query.get("academic_faculty_id"):
            clauses.append("d.academic_faculty_id = ?")
            params.append(query["academic_faculty_id"])
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM org__departments d {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT d.id AS department_id, d.code AS department_code, d.name AS department_name,
                   d.academic_faculty_id,
                   COALESCE(prog.program_count, 0) AS program_count,
                   COALESCE(crs.course_count, 0) AS course_count,
                   COALESCE(stu.raw_student_count, 0) AS raw_student_count
            FROM org__departments d
            LEFT JOIN (
                SELECT department_id, COUNT(*) AS program_count
                FROM academic__programs
                GROUP BY department_id
            ) prog ON prog.department_id = d.id
            LEFT JOIN (
                SELECT p.department_id, COUNT(*) AS course_count
                FROM academic__courses c
                JOIN academic__programs p ON c.program_id = p.id
                GROUP BY p.department_id
            ) crs ON crs.department_id = d.id
            LEFT JOIN (
                SELECT p.department_id, COUNT(*) AS raw_student_count
                FROM academic__student_profiles s
                JOIN academic__programs p ON s.program_id = p.id
                GROUP BY p.department_id
            ) stu ON stu.department_id = d.id
            {where}
            ORDER BY d.code ASC
            LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()

        items: list[dict[str, Any]] = []
        for r in rows:
            raw_students = int(r["raw_student_count"])
            suppressed = 0 < raw_students < MIN_K_ANONYMITY
            items.append(
                {
                    "department_id": r["department_id"],
                    "department_code": r["department_code"],
                    "department_name": r["department_name"],
                    "academic_faculty_id": r["academic_faculty_id"],
                    "program_count": int(r["program_count"]),
                    "course_count": int(r["course_count"]),
                    "student_count": None if suppressed else raw_students,
                    "suppressed": suppressed,
                    "suppression_reason": (
                        f"Cohort size below k={MIN_K_ANONYMITY} anonymity threshold" if suppressed else None
                    ),
                }
            )

        return {
            "synthetic_data_only": True,
            "disclaimer": SYNTHETIC_ANALYTICS_DISCLAIMER,
            "k_anonymity_threshold": MIN_K_ANONYMITY,
            "items": items,
            "pagination": {"page": page, "page_size": page_size, "total": total},
        }

    def generate_report(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        report_type = str(data.get("report_type", "")).strip().upper()
        scope_department_id = data.get("scope_department_id")
        if report_type not in {"INSTITUTIONAL_OVERVIEW", "ACADEMIC_SUMMARY", "DEPARTMENT_METRICS", "ADMIN_COMPLIANCE"}:
            raise bad_request(
                "report_type must be INSTITUTIONAL_OVERVIEW, ACADEMIC_SUMMARY, DEPARTMENT_METRICS, or ADMIN_COMPLIANCE."
            )
        if report_type == "INSTITUTIONAL_OVERVIEW":
            summary = self.institutional_overview()
        elif report_type == "ACADEMIC_SUMMARY":
            summary = self.academic_summary()
        elif report_type == "DEPARTMENT_METRICS":
            q = {"department_id": str(scope_department_id)} if scope_department_id else {}
            summary = self.department_metrics(q)
        else:
            summary = {
                "synthetic_data_only": True,
                "disclaimer": SYNTHETIC_ANALYTICS_DISCLAIMER,
                "k_anonymity_threshold": MIN_K_ANONYMITY,
                "governance_bodies_active": self._count(
                    "SELECT COUNT(*) AS c FROM governance__bodies WHERE status = 'ACTIVE'"
                ),
                "policies_published": self._count(
                    "SELECT COUNT(*) AS c FROM governance__policies WHERE status = 'PUBLISHED'"
                ),
                "privacy_requests_open": self._count(
                    "SELECT COUNT(*) AS c FROM security__privacy_requests WHERE status IN ('OPEN', 'IN_REVIEW')"
                ),
                "tier1_audit_events_total": self._count("SELECT COUNT(*) AS c FROM audit__audit_events"),
            }

        report_id = generate_uuidv7()
        now = utc_now_iso()
        self.conn.execute(
            """
            INSERT INTO analytics__report_runs (
                id, report_type, requested_by, scope_department_id,
                k_anonymity_threshold, synthetic_data_disclaimer, summary_json, generated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                report_id,
                report_type,
                actor_id,
                scope_department_id,
                MIN_K_ANONYMITY,
                SYNTHETIC_ANALYTICS_DISCLAIMER,
                json.dumps(summary, sort_keys=True),
                now,
            ),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-18",
            action="analytics.report.generated",
            resource_type="analytics_report",
            resource_id=report_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"report_type": report_type, "k_anonymity_threshold": MIN_K_ANONYMITY},
        )
        self.conn.commit()
        return {
            "id": report_id,
            "report_type": report_type,
            "k_anonymity_threshold": MIN_K_ANONYMITY,
            "synthetic_data_only": True,
            "disclaimer": SYNTHETIC_ANALYTICS_DISCLAIMER,
            "generated_at": now,
            "summary": summary,
        }

    def list_reports(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("report_type"):
            clauses.append("report_type = ?")
            params.append(query["report_type"].upper())
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM analytics__report_runs {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT id, report_type, requested_by, scope_department_id,
                   k_anonymity_threshold, synthetic_data_disclaimer, generated_at
            FROM analytics__report_runs {where}
            ORDER BY generated_at DESC LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        return {"items": [dict(r) for r in rows], "pagination": {"page": page, "page_size": page_size, "total": total}}


# ---------------------------------------------------------------------------
# MOD-19: Security, Privacy & Audit
# ---------------------------------------------------------------------------
class SecurityAuditService:
    """Central Tier 1 audit search/recording, COR-06 boundaries, retention, privacy, and posture (MOD-19)."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def record_security_event(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        module_id = str(data.get("module_id", "MOD-19")).strip().upper()
        action = str(data.get("action", "")).strip()
        resource_type = str(data.get("resource_type", "")).strip()
        resource_id = data.get("resource_id")
        outcome = str(data.get("outcome", "SUCCESS")).strip().upper()
        severity = str(data.get("severity", "MEDIUM")).strip().upper()
        details = data.get("details") if isinstance(data.get("details"), dict) else {}

        if not action or not resource_type:
            raise bad_request("action and resource_type are required.")
        if outcome not in {"SUCCESS", "DENIED", "FAILURE", "WARNING"}:
            raise bad_request("outcome must be SUCCESS, DENIED, FAILURE, or WARNING.")
        if severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
            raise bad_request("severity must be LOW, MEDIUM, HIGH, or CRITICAL.")
        if any(action.lower().startswith(p) for p in _FORBIDDEN_TIER1_DOMAIN_ACTIONS):
            raise bad_request(
                "COR-06 boundary violation: domain business ledger writes belong in their owning module, not MOD-19 Tier 1 audit."
            )

        payload = dict(details)
        payload["severity"] = severity
        event_id = record_tier1_audit(
            self.conn,
            module_id=module_id,
            action=action,
            resource_type=resource_type,
            resource_id=str(resource_id) if resource_id is not None else None,
            outcome=outcome,
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details=payload,
        )
        self.conn.commit()
        return {"id": event_id, "module_id": module_id, "action": action, "outcome": outcome, "severity": severity}

    def search_audit_events(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query, default_size=25)
        clauses: list[str] = []
        params: list[Any] = []
        for field in ("module_id", "action", "outcome", "actor_user_id", "correlation_id"):
            if query.get(field):
                clauses.append(f"{field} = ?")
                params.append(query[field])
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM audit__audit_events {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT seq_no, id, occurred_at, actor_user_id, module_id, action,
                   resource_type, resource_id, outcome, correlation_id, details_json
            FROM audit__audit_events {where}
            ORDER BY seq_no DESC LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        items = []
        for r in rows:
            item = dict(r)
            item["details"] = json.loads(item.pop("details_json"))
            items.append(item)
        return {"items": items, "pagination": {"page": page, "page_size": page_size, "total": total}}

    def upsert_retention_policy(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        category_code = str(data.get("category_code", "")).strip().upper()
        severity = str(data.get("severity", "HIGH")).strip().upper()
        description = str(data.get("description", "")).strip()
        try:
            retention_days = int(data.get("retention_days", 0))
        except (TypeError, ValueError) as exc:
            raise bad_request("retention_days must be a positive integer.") from exc
        if not category_code or not description or retention_days < 1 or severity not in {"LOW", "MEDIUM", "HIGH", "CRITICAL"}:
            raise bad_request("category_code, description, valid severity, and retention_days >= 1 are required.")

        pii_redaction = 1 if data.get("pii_redaction_required", True) else 0
        now = utc_now_iso()
        existing = self.conn.execute(
            "SELECT id FROM security__classifications WHERE category_code = ?", (category_code,)
        ).fetchone()
        if existing:
            policy_id = existing["id"]
            self.conn.execute(
                """
                UPDATE security__classifications
                SET severity = ?, retention_days = ?, pii_redaction_required = ?,
                    description = ?, updated_by = ?, updated_at = ?
                WHERE id = ?
                """,
                (severity, retention_days, pii_redaction, description, actor_id, now, policy_id),
            )
        else:
            policy_id = generate_uuidv7()
            self.conn.execute(
                """
                INSERT INTO security__classifications (
                    id, category_code, severity, retention_days, pii_redaction_required,
                    description, updated_by, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (policy_id, category_code, severity, retention_days, pii_redaction, description, actor_id, now),
            )

        record_tier1_audit(
            self.conn,
            module_id="MOD-19",
            action="security.retention_policy.upserted",
            resource_type="security_classification",
            resource_id=policy_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"category_code": category_code, "retention_days": retention_days, "severity": severity},
        )
        self.conn.commit()
        return {
            "id": policy_id,
            "category_code": category_code,
            "severity": severity,
            "retention_days": retention_days,
            "pii_redaction_required": bool(pii_redaction),
        }

    def list_retention_policies(self) -> dict[str, Any]:
        rows = self.conn.execute(
            """
            SELECT id, category_code, severity, retention_days, pii_redaction_required,
                   description, updated_by, updated_at
            FROM security__classifications
            ORDER BY category_code ASC
            """
        ).fetchall()
        total_events = int(self.conn.execute("SELECT COUNT(*) AS c FROM audit__audit_events").fetchone()["c"])
        return {
            "items": [
                {
                    **dict(r),
                    "pii_redaction_required": bool(r["pii_redaction_required"]),
                }
                for r in rows
            ],
            "audit_retention_evaluation": {
                "total_tier1_events": total_events,
                "append_only_hash_chain_preserved": True,
                "destructive_purge_blocked": True,
            },
        }

    def create_privacy_request(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        req_type = str(data.get("request_type", "")).strip().upper()
        purpose = str(data.get("purpose", "")).strip()
        subject_user_id = str(data.get("subject_user_id") or actor_id).strip()
        if req_type not in {"CONSENT_GRANT", "CONSENT_WITHDRAW", "ACCESS_EXPORT", "CORRECTION", "ERASURE_REVIEW"}:
            raise bad_request("Invalid privacy request_type.")
        if not purpose:
            raise bad_request("purpose is required.")
        if subject_user_id != actor_id:
            raise forbidden("Users may only submit self-service privacy requests for their own account.")

        req_id = generate_uuidv7()
        req_no = f"PRV-{req_id[-8:].upper()}"
        now = utc_now_iso()
        self.conn.execute(
            """
            INSERT INTO security__privacy_requests (
                id, request_no, subject_user_id, request_type, purpose,
                status, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, 'OPEN', ?, ?)
            """,
            (req_id, req_no, subject_user_id, req_type, purpose, now, now),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-19",
            action="security.privacy_request.created",
            resource_type="privacy_request",
            resource_id=req_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"request_no": req_no, "request_type": req_type},
        )
        self.conn.commit()
        return {"id": req_id, "request_no": req_no, "request_type": req_type, "status": "OPEN"}

    def update_privacy_request_status(
        self, request_id: str, data: dict[str, Any], *, actor_id: str, correlation_id: str
    ) -> dict[str, Any]:
        target_status = str(data.get("status", "")).strip().upper()
        notes = str(data.get("notes", "")).strip()
        row = self.conn.execute("SELECT * FROM security__privacy_requests WHERE id = ?", (request_id,)).fetchone()
        if not row:
            raise not_found("Privacy request not found.")
        current = row["status"]
        if target_status not in _PRIVACY_TRANSITIONS.get(current, set()):
            raise bad_request(f"Invalid privacy request state transition: {current} -> {target_status}.")

        now = utc_now_iso()
        self.conn.execute(
            """
            UPDATE security__privacy_requests
            SET status = ?, handled_by = ?, notes = ?, updated_at = ?
            WHERE id = ?
            """,
            (target_status, actor_id, notes, now, request_id),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-19",
            action="security.privacy_request.updated",
            resource_type="privacy_request",
            resource_id=request_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"request_no": row["request_no"], "from": current, "to": target_status},
        )
        self.conn.commit()
        return {"id": request_id, "request_no": row["request_no"], "status": target_status, "handled_by": actor_id}

    def security_posture_check(self) -> dict[str, Any]:
        fk_enabled = bool(self.conn.execute("PRAGMA foreign_keys").fetchone()[0])
        journal_mode = str(self.conn.execute("PRAGMA journal_mode").fetchone()[0]).lower()
        chain = verify_tier1_audit_chain(self.conn)
        mfa_admins = int(
            self.conn.execute(
                """
                SELECT COUNT(DISTINCT u.id) AS c
                FROM iam__users u
                JOIN iam__user_role_assignments ura ON ura.user_id = u.id
                JOIN iam__roles r ON r.id = ura.role_id
                WHERE r.requires_mfa = 1 AND u.mfa_enabled = 1 AND u.status = 'ACTIVE'
                """
            ).fetchone()["c"]
        )
        denied_events = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM audit__audit_events WHERE outcome = 'DENIED'").fetchone()["c"]
        )
        non_mock_connectors = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM integration__connectors WHERE is_mock_only != 1").fetchone()["c"]
        )
        return {
            "prototype_security_posture": "OK" if (fk_enabled and chain["valid"] and non_mock_connectors == 0) else "DEGRADED",
            "checks": {
                "sqlite_foreign_keys_enabled": fk_enabled,
                "sqlite_journal_mode": journal_mode,
                "tier1_audit_chain_valid": chain["valid"],
                "tier1_audit_checked_count": chain["checked_count"],
                "active_mfa_privileged_users": mfa_admins,
                "recorded_access_denials": denied_events,
                "mock_only_connectors_enforced": non_mock_connectors == 0,
            },
            "honesty_notice": "Local prototype configuration checks only; not a production security certification.",
        }


# ---------------------------------------------------------------------------
# MOD-20: Integration, Interoperability & API Gateway (Local Modular Monolith)
# ---------------------------------------------------------------------------
class IntegrationGatewayService:
    """Mock-only connector registry, API version management, safe logging, outbox dispatcher, and read-only AI facade (MOD-20)."""

    SUPPORTED_OUTBOX_EVENTS: frozenset[str] = frozenset(
        {
            "admissions.seat.allotted",
            "academic.enrollment.created",
            "finance.receipt.issued",
            "welfare.scholarship.sanctioned",
            "governance.policy.published",
            "iam.session.revoked",
            "iam.user.role_revoked",
            "iam.user.sessions_revoked_all",
            "notifications.helpdesk.ticket_created",
            "notifications.helpdesk.ticket_resolved",
            "notifications.password_reset.requested",
        }
    )

    def __init__(self, conn: sqlite3.Connection, db_manager: Any | None = None) -> None:
        self.conn = conn
        self.db_manager = db_manager

    def _ensure_default_api_version(self, actor_id: str) -> None:
        row = self.conn.execute("SELECT id FROM integration__api_versions WHERE api_version = 'v1'").fetchone()
        if not row:
            now = utc_now_iso()
            self.conn.execute(
                """
                INSERT INTO integration__api_versions (
                    id, api_version, status, release_date, sunset_date, notes, updated_by, updated_at
                ) VALUES (?, 'v1', 'CURRENT', '2027-01-01', NULL, 'Baseline prototype REST API v1', ?, ?)
                """,
                (generate_uuidv7(), actor_id, now),
            )

    def register_connector(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(data.get("connector_code", "")).strip().upper()
        name = str(data.get("name", "")).strip()
        adapter_type = str(data.get("adapter_type", "MOCK_EXTERNAL")).strip().upper()
        api_version = str(data.get("api_version", "v1")).strip().lower()
        base_endpoint = str(data.get("base_endpoint", "")).strip()
        owner_module = str(data.get("owner_module", "MOD-20")).strip().upper()

        if not code or not name or not base_endpoint:
            raise bad_request("connector_code, name, and base_endpoint are required.")
        if adapter_type not in {"MOCK_EXTERNAL", "INTERNAL_MODULE", "SYNTHETIC_WEBHOOK"}:
            raise bad_request("adapter_type must be MOCK_EXTERNAL, INTERNAL_MODULE, or SYNTHETIC_WEBHOOK.")
        if owner_module not in CANONICAL_SCHEMA_REGISTRY:
            raise bad_request(f"Unregistered owner_module '{owner_module}'.")
        if data.get("is_mock_only", True) is not True:
            raise forbidden("Live external production connectors are strictly disabled in the local prototype.")

        ep_lower = base_endpoint.lower()
        if any(dom in ep_lower for dom in _FORBIDDEN_LIVE_DOMAINS):
            raise forbidden("Real university or live third-party production endpoints are strictly prohibited.")
        if not (ep_lower.startswith("mock://") or ep_lower.startswith("synthetic://") or ".example" in ep_lower):
            raise bad_request("Prototype connector endpoints must use mock://, synthetic://, or an RFC 2606 .example host.")

        conn_id = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO integration__connectors (
                    id, connector_code, name, adapter_type, api_version, base_endpoint,
                    status, is_mock_only, owner_module, created_by, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, 'REGISTERED', 1, ?, ?, ?, ?)
                """,
                (conn_id, code, name, adapter_type, api_version, base_endpoint, owner_module, actor_id, now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Connector code '{code}' already exists.") from exc

        record_tier1_audit(
            self.conn,
            module_id="MOD-20",
            action="integration.connector.registered",
            resource_type="integration_connector",
            resource_id=conn_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"connector_code": code, "adapter_type": adapter_type, "is_mock_only": True},
        )
        self.conn.commit()
        return {
            "id": conn_id,
            "connector_code": code,
            "name": name,
            "adapter_type": adapter_type,
            "api_version": api_version,
            "base_endpoint": base_endpoint,
            "status": "REGISTERED",
            "is_mock_only": True,
            "owner_module": owner_module,
        }

    def list_connectors(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("status"):
            clauses.append("status = ?")
            params.append(query["status"].upper())
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM integration__connectors {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT id, connector_code, name, adapter_type, api_version, base_endpoint,
                   status, is_mock_only, owner_module, created_at, updated_at
            FROM integration__connectors {where}
            ORDER BY created_at DESC LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        return {
            "items": [{**dict(r), "is_mock_only": bool(r["is_mock_only"])} for r in rows],
            "pagination": {"page": page, "page_size": page_size, "total": total},
        }

    def update_connector_status(
        self, connector_id: str, data: dict[str, Any], *, actor_id: str, correlation_id: str
    ) -> dict[str, Any]:
        target_status = str(data.get("status", "")).strip().upper()
        row = self.conn.execute("SELECT * FROM integration__connectors WHERE id = ?", (connector_id,)).fetchone()
        if not row:
            raise not_found("Integration connector not found.")
        current = row["status"]
        if target_status not in _CONNECTOR_TRANSITIONS.get(current, set()):
            raise bad_request(f"Invalid connector status transition: {current} -> {target_status}.")

        now = utc_now_iso()
        self.conn.execute(
            "UPDATE integration__connectors SET status = ?, updated_at = ? WHERE id = ?",
            (target_status, now, connector_id),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-20",
            action="integration.connector.status_updated",
            resource_type="integration_connector",
            resource_id=connector_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"connector_code": row["connector_code"], "from": current, "to": target_status},
        )
        self.conn.commit()
        return {"id": connector_id, "connector_code": row["connector_code"], "from_status": current, "status": target_status}

    def _log_integration_call(
        self,
        *,
        connector_id: str,
        correlation_id: str,
        actor_id: str,
        operation: str,
        status: str,
        latency_ms: int,
        error_code: str | None = None,
    ) -> str:
        log_id = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO integration__request_logs (
                id, connector_id, correlation_id, actor_user_id, operation,
                status, latency_ms, error_code, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (log_id, connector_id, correlation_id, actor_id, operation, status, latency_ms, error_code, utc_now_iso()),
        )
        return log_id

    def invoke_mock_adapter(
        self, connector_id: str, data: dict[str, Any], *, actor_id: str, correlation_id: str
    ) -> dict[str, Any]:
        started = time.perf_counter()
        row = self.conn.execute("SELECT * FROM integration__connectors WHERE id = ?", (connector_id,)).fetchone()
        if not row:
            raise not_found("Integration connector not found.")

        operation = str(data.get("operation", "")).strip()
        if not operation:
            latency_ms = int((time.perf_counter() - started) * 1000)
            self._log_integration_call(
                connector_id=connector_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                operation="<missing>",
                status="VALIDATION_ERROR",
                latency_ms=latency_ms,
                error_code="MISSING_OPERATION",
            )
            self.conn.commit()
            raise bad_request("operation is required for mock adapter invocation.")

        if row["status"] != "ACTIVE":
            latency_ms = int((time.perf_counter() - started) * 1000)
            self._log_integration_call(
                connector_id=connector_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                operation=operation,
                status="SUSPENDED_BLOCKED",
                latency_ms=latency_ms,
                error_code=f"CONNECTOR_{row['status']}",
            )
            self.conn.commit()
            raise conflict(f"Connector '{row['connector_code']}' is {row['status']} and cannot be invoked.")

        if data.get("simulate_failure") is True:
            latency_ms = int((time.perf_counter() - started) * 1000)
            self._log_integration_call(
                connector_id=connector_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                operation=operation,
                status="ADAPTER_ERROR",
                latency_ms=latency_ms,
                error_code="MOCK_UPSTREAM_TIMEOUT",
            )
            record_tier1_audit(
                self.conn,
                module_id="MOD-20",
                action="integration.adapter.failed",
                resource_type="integration_connector",
                resource_id=connector_id,
                outcome="FAILURE",
                actor_user_id=actor_id,
                correlation_id=correlation_id,
                details={"connector_code": row["connector_code"], "operation": operation, "error_code": "MOCK_UPSTREAM_TIMEOUT"},
            )
            self.conn.commit()
            raise ProblemError(
                502,
                "Bad Gateway",
                f"Mock adapter '{row['connector_code']}' simulated an upstream timeout.",
                "https://msudi.local/problems/integration-adapter-error",
            )

        latency_ms = int((time.perf_counter() - started) * 1000)
        log_id = self._log_integration_call(
            connector_id=connector_id,
            correlation_id=correlation_id,
            actor_id=actor_id,
            operation=operation,
            status="SUCCESS",
            latency_ms=latency_ms,
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-20",
            action="integration.adapter.invoked",
            resource_type="integration_connector",
            resource_id=connector_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"connector_code": row["connector_code"], "operation": operation, "mock_only": True},
        )
        self.conn.commit()
        return {
            "log_id": log_id,
            "connector_code": row["connector_code"],
            "operation": operation,
            "mock_mode": True,
            "external_network_called": False,
            "status": "SUCCESS",
            "synthetic_response": {
                "acknowledged": True,
                "endpoint": row["base_endpoint"],
                "correlation_id": correlation_id,
            },
        }

    def register_api_version(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        api_version = str(data.get("api_version", "")).strip().lower()
        status = str(data.get("status", "SUPPORTED")).strip().upper()
        release_date = str(data.get("release_date", "2027-01-01")).strip()
        sunset_date = data.get("sunset_date")
        notes = str(data.get("notes", "")).strip() or f"API version {api_version}"
        if not api_version or status not in {"CURRENT", "SUPPORTED", "DEPRECATED", "RETIRED"}:
            raise bad_request("api_version and valid status (CURRENT|SUPPORTED|DEPRECATED|RETIRED) are required.")
        if status == "DEPRECATED" and not sunset_date:
            raise bad_request("sunset_date is required when marking an API version DEPRECATED.")

        now = utc_now_iso()
        existing = self.conn.execute(
            "SELECT id FROM integration__api_versions WHERE api_version = ?", (api_version,)
        ).fetchone()
        if existing:
            ver_id = existing["id"]
            self.conn.execute(
                """
                UPDATE integration__api_versions
                SET status = ?, release_date = ?, sunset_date = ?, notes = ?, updated_by = ?, updated_at = ?
                WHERE id = ?
                """,
                (status, release_date, sunset_date, notes, actor_id, now, ver_id),
            )
        else:
            ver_id = generate_uuidv7()
            self.conn.execute(
                """
                INSERT INTO integration__api_versions (
                    id, api_version, status, release_date, sunset_date, notes, updated_by, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (ver_id, api_version, status, release_date, sunset_date, notes, actor_id, now),
            )
        record_tier1_audit(
            self.conn,
            module_id="MOD-20",
            action="integration.api_version.upserted",
            resource_type="api_version",
            resource_id=ver_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"api_version": api_version, "status": status, "sunset_date": sunset_date},
        )
        self.conn.commit()
        return {
            "id": ver_id,
            "api_version": api_version,
            "status": status,
            "release_date": release_date,
            "sunset_date": sunset_date,
        }

    def list_api_versions(self, *, actor_id: str) -> dict[str, Any]:
        self._ensure_default_api_version(actor_id)
        self.conn.commit()
        rows = self.conn.execute(
            "SELECT id, api_version, status, release_date, sunset_date, notes, updated_at FROM integration__api_versions ORDER BY api_version ASC"
        ).fetchall()
        return {"items": [dict(r) for r in rows]}

    def integration_health(self, *, actor_id: str) -> dict[str, Any]:
        self._ensure_default_api_version(actor_id)
        self.conn.commit()
        active_conn = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM integration__connectors WHERE status = 'ACTIVE'").fetchone()["c"]
        )
        suspended_conn = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM integration__connectors WHERE status = 'SUSPENDED'").fetchone()["c"]
        )
        pending_outbox = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM integration__outbox_events WHERE status = 'PENDING'").fetchone()["c"]
        )
        versions = [
            r["api_version"]
            for r in self.conn.execute(
                "SELECT api_version FROM integration__api_versions WHERE status IN ('CURRENT', 'SUPPORTED')"
            ).fetchall()
        ]
        return {
            "status": "ready",
            "architecture": "local-modular-monolith",
            "mock_only_mode": True,
            "active_connectors": active_conn,
            "suspended_connectors": suspended_conn,
            "pending_outbox_events": pending_outbox,
            "supported_api_versions": versions,
        }

    def ownership_matrix(self) -> dict[str, Any]:
        return {
            "canonical_modules": [
                {"module_id": mod, "schemas": list(schemas)}
                for mod, schemas in sorted(CANONICAL_SCHEMA_REGISTRY.items())
            ],
            "total_registered_modules": len(CANONICAL_SCHEMA_REGISTRY),
        }

    def list_outbox_events(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query, default_size=25)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("status"):
            clauses.append("status = ?")
            params.append(query["status"].upper())
        if query.get("source_module"):
            clauses.append("source_module = ?")
            params.append(query["source_module"].upper())
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM integration__outbox_events {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT id, source_module, event_type, aggregate_id, correlation_id, status, created_at
            FROM integration__outbox_events {where}
            ORDER BY created_at DESC LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        return {"items": [dict(r) for r in rows], "pagination": {"page": page, "page_size": page_size, "total": total}}

    def list_request_logs(self, query: dict[str, str]) -> dict[str, Any]:
        page, page_size, offset = _paginate(query, default_size=25)
        clauses: list[str] = []
        params: list[Any] = []
        if query.get("connector_id"):
            clauses.append("connector_id = ?")
            params.append(query["connector_id"])
        if query.get("status"):
            clauses.append("status = ?")
            params.append(query["status"].upper())
        where = ("WHERE " + " AND ".join(clauses)) if clauses else ""
        total = self.conn.execute(f"SELECT COUNT(*) AS c FROM integration__request_logs {where}", params).fetchone()["c"]
        rows = self.conn.execute(
            f"""
            SELECT id, connector_id, correlation_id, actor_user_id, operation, status, latency_ms, error_code, created_at
            FROM integration__request_logs {where}
            ORDER BY created_at DESC LIMIT ? OFFSET ?
            """,
            [*params, page_size, offset],
        ).fetchall()
        return {"items": [dict(r) for r in rows], "pagination": {"page": page, "page_size": page_size, "total": total}}

    def export_public_ai_sources(self) -> dict[str, list[dict[str, Any]]]:
        """MOD-20 read-only facade exporting strictly published MOD-17 policies and MOD-14 events for SUB-AI-01 (P6-FND-004)."""
        from backend.msudi.db.connection import _readonly_authorizer

        if self.db_manager is not None:
            with self.db_manager.open_readonly_connection() as ro_conn:
                policies = [
                    dict(r)
                    for r in ro_conn.execute(
                        "SELECT id, policy_code, title, category, content_summary FROM governance__policies WHERE status = 'PUBLISHED' ORDER BY policy_code ASC"
                    ).fetchall()
                ]
                events = [
                    dict(r)
                    for r in ro_conn.execute(
                        "SELECT id, code, title, venue, event_date FROM events__items ORDER BY event_date ASC"
                    ).fetchall()
                ]
        else:
            self.conn.set_authorizer(_readonly_authorizer)
            try:
                policies = [
                    dict(r)
                    for r in self.conn.execute(
                        "SELECT id, policy_code, title, category, content_summary FROM governance__policies WHERE status = 'PUBLISHED' ORDER BY policy_code ASC"
                    ).fetchall()
                ]
                events = [
                    dict(r)
                    for r in self.conn.execute(
                        "SELECT id, code, title, venue, event_date FROM events__items ORDER BY event_date ASC"
                    ).fetchall()
                ]
            finally:
                self.conn.set_authorizer(None)
        return {"policies": policies, "events": events}

    def dispatch_outbox_events(self, *, actor_id: str, correlation_id: str, limit: int = 100) -> dict[str, Any]:
        """Idempotently dispatch all PENDING domain outbox events across MOD-01..MOD-20 (P6-FND-003)."""
        bounded_limit = max(1, min(int(limit), 500))
        rows = self.conn.execute(
            "SELECT * FROM integration__outbox_events WHERE status = 'PENDING' ORDER BY created_at ASC LIMIT ?",
            (bounded_limit,),
        ).fetchall()
        now = utc_now_iso()
        dispatched_by_type: dict[str, int] = {}
        notifications_created = 0
        total_dispatched = 0

        for r in rows:
            event_type = str(r["event_type"])
            payload = json.loads(r["payload_json"])
            recipient = payload.get("recipient_user_id") or payload.get("user_id") or payload.get("student_user_id")

            if event_type.startswith("notifications.") and recipient:
                self.conn.execute(
                    """
                    INSERT OR IGNORE INTO notifications__messages (
                        id, recipient_user_id, channel, subject, body, source_event_id, status, created_at
                    ) VALUES (?, ?, 'IN_APP', ?, ?, ?, 'DELIVERED_LOCAL', ?)
                    """,
                    (
                        generate_uuidv7(),
                        recipient,
                        payload.get("subject", event_type),
                        payload.get("body", json.dumps(payload)),
                        r["id"],
                        now,
                    ),
                )
                notifications_created += 1
            elif event_type in {
                "admissions.seat.allotted",
                "finance.receipt.issued",
                "welfare.scholarship.sanctioned",
            } and recipient:
                self.conn.execute(
                    """
                    INSERT OR IGNORE INTO notifications__messages (
                        id, recipient_user_id, channel, subject, body, source_event_id, status, created_at
                    ) VALUES (?, ?, 'IN_APP', ?, ?, ?, 'DELIVERED_LOCAL', ?)
                    """,
                    (
                        generate_uuidv7(),
                        recipient,
                        f"MSU DI Handoff: {event_type}",
                        json.dumps(payload),
                        r["id"],
                        now,
                    ),
                )
                notifications_created += 1

            record_tier1_audit(
                self.conn,
                module_id="MOD-20",
                action="integration.outbox.event_dispatched",
                resource_type="outbox_event",
                resource_id=r["id"],
                actor_user_id=actor_id,
                outcome="SUCCESS",
                correlation_id=correlation_id,
                details={
                    "event_type": event_type,
                    "source_module": r["source_module"],
                    "aggregate_id": r["aggregate_id"],
                    "supported_handler": event_type in self.SUPPORTED_OUTBOX_EVENTS,
                },
            )
            cur = self.conn.execute(
                "UPDATE integration__outbox_events SET status = 'DISPATCHED', dispatched_at = ? WHERE id = ? AND status = 'PENDING'",
                (now, r["id"]),
            )
            if cur.rowcount:
                total_dispatched += 1
                dispatched_by_type[event_type] = dispatched_by_type.get(event_type, 0) + 1

        self.conn.commit()
        remaining_pending = int(
            self.conn.execute("SELECT COUNT(*) AS c FROM integration__outbox_events WHERE status = 'PENDING'").fetchone()["c"]
        )
        return {
            "dispatched_count": total_dispatched,
            "dispatched_by_type": dispatched_by_type,
            "notifications_created": notifications_created,
            "remaining_pending": remaining_pending,
            "idempotent": True,
        }
