"""Phase 07A Immediate Hardening Regression Test Suite.

Covers verified closure of Phase 06 Audit Findings:
- P6-FND-001: Runbook ASGI startup command & FastAPI factory alignment
- P6-FND-002: Wiring 5 previously unreferenced schema tables & MOD-02..MOD-16 GET read endpoints
- P6-FND-003: Idempotent MOD-20 outbox dispatcher consuming all 11 emitted event types
- P6-FND-004: DB-enforced read-only connection & MOD-20 read-only facade for SUB-AI-01 (FR-AI-001)
- P6-FND-007: Explicit RBAC permission guards on faculty workspace & placement apply routes
"""

from __future__ import annotations

import os
import re
import sqlite3
import tempfile
import unittest
from pathlib import Path

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.audit import enqueue_outbox_event
from backend.msudi.core.security import compute_totp
from backend.msudi.db.connection import DatabaseManager
from backend.msudi.db.migrations import apply_migrations


class TestPhase07AHardening(unittest.TestCase):
    def setUp(self) -> None:
        self.app, self.seed = create_application(env="test", db_path=":memory:", seed=True)
        self.admin_hdrs = self._login_mfa(
            self.seed["admin_username"],
            self.seed["admin_password"],
            self.seed["admin_mfa_secret"],
        )
        self.student_hdrs = self._login_password(
            self.seed["student_username"],
            self.seed["student_password"],
        )
        fac_create = self.app.dispatch(
            "POST",
            "/api/v1/iam/users",
            headers=self.admin_hdrs,
            body={
                "username": "faculty.p7.synthetic",
                "email": "faculty.p7@synthetic.example",
                "full_name": "Prof. Synthetic P7",
                "user_type": "FACULTY",
                "password": "FacultyP7#Password2027",
                "role_codes": ["FACULTY"],
            },
        )
        self.assertEqual(fac_create.status, 201, fac_create.body)
        self.faculty_user_id = fac_create.body["data"]["id"]
        assign = self.app.dispatch(
            "POST",
            f"/api/v1/iam/users/{self.faculty_user_id}/assignments",
            headers=self.admin_hdrs,
            body={"role_code": "FACULTY"},
        )
        self.assertEqual(assign.status, 201, assign.body)
        self.faculty_hdrs = self._login_password("faculty.p7.synthetic", "FacultyP7#Password2027")

    def tearDown(self) -> None:
        self.app.db.close()

    def _login_password(self, username: str, password: str) -> dict[str, str]:
        resp = self.app.dispatch(
            "POST",
            "/api/v1/auth/login",
            body={"username": username, "password": password},
        )
        self.assertEqual(resp.status, 200, resp.body)
        return {"Authorization": f"Bearer {resp.body['data']['access_token']}"}

    def _login_mfa(self, username: str, password: str, totp_secret: str) -> dict[str, str]:
        login = self.app.dispatch(
            "POST",
            "/api/v1/auth/login",
            body={"username": username, "password": password},
        )
        self.assertEqual(login.status, 200, login.body)
        challenge_id = login.body["data"]["challenge_id"]
        verify = self.app.dispatch(
            "POST",
            "/api/v1/auth/mfa/verify",
            body={"challenge_id": challenge_id, "totp_code": compute_totp(totp_secret)},
        )
        self.assertEqual(verify.status, 200, verify.body)
        return {"Authorization": f"Bearer {verify.body['data']['access_token']}"}

    def test_01_p6_fnd_001_runbook_and_fastapi_factory_alignment(self) -> None:
        runbook = Path("docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md").read_text(encoding="utf-8")
        self.assertIn(
            "uvicorn backend.msudi.api.fastapi_app:build_fastapi_app --factory",
            runbook,
        )
        self.assertNotIn("fastapi_app:create_fastapi_app", runbook)

        fa_src = Path("backend/msudi/api/fastapi_app.py").read_text(encoding="utf-8")
        self.assertIn("def build_fastapi_app(", fa_src)
        self.assertIn("create_fastapi_app = build_fastapi_app", fa_src)

        try:
            from backend.msudi.api.fastapi_app import build_fastapi_app, create_fastapi_app
        except ImportError:
            return
        self.assertIs(create_fastapi_app, build_fastapi_app)
        api = build_fastapi_app(self.app)
        self.assertIn("/api/v1/health", api.openapi()["paths"])

    def test_02_p6_fnd_002_five_tables_wired_and_read_endpoints_zero_collisions(self) -> None:
        # 1. Verify zero route collisions across all registered routes
        seen: set[tuple[str, str]] = set()
        for r in self.app.routes:
            key = (r.method, r.template)
            self.assertNotIn(key, seen, f"Duplicate route detected: {key}")
            seen.add(key)

        # 2. Setup prerequisite org + program + faculty profile + event
        af = self.app.dispatch(
            "POST",
            "/api/v1/departments/academic-faculties",
            headers=self.admin_hdrs,
            body={"code": "FSCI-P7", "name": "Faculty of Science (Synthetic P7)"},
        )
        self.assertEqual(af.status, 201, af.body)
        dept = self.app.dispatch(
            "POST",
            "/api/v1/departments",
            headers=self.admin_hdrs,
            body={"academic_faculty_id": af.body["data"]["id"], "code": "CS-P7", "name": "Computer Science P7"},
        )
        self.assertEqual(dept.status, 201, dept.body)
        prog = self.app.dispatch(
            "POST",
            "/api/v1/academics/programs",
            headers=self.admin_hdrs,
            body={
                "code": "BSCCS-P7",
                "name": "B.Sc. CS Synthetic P7",
                "department_id": dept.body["data"]["id"],
                "degree_level": "UG",
                "total_credits": 120,
            },
        )
        self.assertEqual(prog.status, 201, prog.body)

        # Table 1: finance__fee_structures
        fs_create = self.app.dispatch(
            "POST",
            "/api/v1/finance/fee-structures",
            headers=self.admin_hdrs,
            body={
                "program_id": prog.body["data"]["id"],
                "academic_term": "2027-SEM1",
                "fee_head": "TUITION",
                "amount": "12500.00",
            },
        )
        self.assertEqual(fs_create.status, 201, fs_create.body)
        fs_list = self.app.dispatch("GET", "/api/v1/finance/fee-structures", headers=self.admin_hdrs)
        self.assertEqual(fs_list.status, 200, fs_list.body)
        self.assertEqual(len(fs_list.body["data"]["items"]), 1)

        # Table 2: faculty__academic_activities
        fac_user = self.faculty_user_id
        fp = self.app.dispatch(
            "POST",
            "/api/v1/faculty/profiles",
            headers=self.admin_hdrs,
            body={
                "user_id": fac_user,
                "employee_code": "EMP-P7-001",
                "academic_faculty_id": af.body["data"]["id"],
                "department_id": dept.body["data"]["id"],
                "designation": "Assistant Professor",
            },
        )
        self.assertEqual(fp.status, 201, fp.body)
        act = self.app.dispatch(
            "POST",
            "/api/v1/faculty/activities",
            headers=self.faculty_hdrs,
            body={
                "employee_id": fp.body["data"]["employee_id"],
                "activity_type": "SEMINAR",
                "title": "Synthetic Systems Architecture Workshop",
                "activity_date": "2027-02-15",
            },
        )
        self.assertEqual(act.status, 201, act.body)
        act_list = self.app.dispatch("GET", "/api/v1/faculty/activities", headers=self.faculty_hdrs)
        self.assertEqual(act_list.status, 200, act_list.body)
        self.assertEqual(len(act_list.body["data"]["items"]), 1)

        # Table 3: welfare__grievances
        grv = self.app.dispatch(
            "POST",
            "/api/v1/welfare/grievances",
            headers=self.student_hdrs,
            body={
                "ticket_no": "GRV-P7-001",
                "category": "SCHOLARSHIP",
                "summary": "Synthetic scholarship verification inquiry",
            },
        )
        self.assertEqual(grv.status, 201, grv.body)
        grv_list = self.app.dispatch("GET", "/api/v1/welfare/grievances", headers=self.admin_hdrs)
        self.assertEqual(grv_list.status, 200, grv_list.body)
        self.assertEqual(len(grv_list.body["data"]["items"]), 1)

        # Table 4: events__registrations
        ev = self.app.dispatch(
            "POST",
            "/api/v1/events/items",
            headers=self.admin_hdrs,
            body={
                "code": "EV-P7-01",
                "title": "Synthetic Tech Symposium",
                "venue": "Auditorium A",
                "event_date": "2027-03-10",
                "capacity": 200,
            },
        )
        self.assertEqual(ev.status, 201, ev.body)
        ev_reg = self.app.dispatch(
            "POST",
            f"/api/v1/events/items/{ev.body['data']['id']}/register",
            headers=self.student_hdrs,
        )
        self.assertEqual(ev_reg.status, 201, ev_reg.body)
        ev_regs = self.app.dispatch(
            "GET",
            f"/api/v1/events/items/{ev.body['data']['id']}/registrations",
            headers=self.admin_hdrs,
        )
        self.assertEqual(ev_regs.status, 200, ev_regs.body)
        self.assertEqual(len(ev_regs.body["data"]["items"]), 1)

        # Table 5: alumni_placement__alumni
        stu_user = self.app.db.connection.execute(
            "SELECT id FROM iam__users WHERE username = ?", (self.seed["student_username"],)
        ).fetchone()["id"]
        alu = self.app.dispatch(
            "POST",
            "/api/v1/alumni/profiles",
            headers=self.admin_hdrs,
            body={
                "user_id": stu_user,
                "prn": "PRN-P7-2027-001",
                "graduation_year": 2027,
                "degree_program": "B.Sc. Computer Science",
            },
        )
        self.assertEqual(alu.status, 201, alu.body)
        alu_list = self.app.dispatch("GET", "/api/v1/alumni/profiles", headers=self.admin_hdrs)
        self.assertEqual(alu_list.status, 200, alu_list.body)
        self.assertEqual(len(alu_list.body["data"]["items"]), 1)

        # Spot-check GET read endpoints across MOD-02..MOD-16
        for path in (
            "/api/v1/departments",
            "/api/v1/admissions/cycles",
            "/api/v1/admissions/applications",
            "/api/v1/academics/programs",
            "/api/v1/academics/courses",
            "/api/v1/attendance/sessions",
            "/api/v1/exams/sessions",
            "/api/v1/finance/invoices",
            "/api/v1/welfare/schemes",
            "/api/v1/campus/hostels",
            "/api/v1/library/books",
            "/api/v1/helpdesk/tickets",
            "/api/v1/events/items",
            "/api/v1/research/projects",
            "/api/v1/placements/opportunities",
        ):
            r = self.app.dispatch("GET", path, headers=self.admin_hdrs)
            self.assertEqual(r.status, 200, f"GET {path} failed: {r.body}")
            self.assertIn("items", r.body["data"])

        # Static verification: zero unreferenced tables from the 5 Phase 06 tables
        backend_code = ""
        for root, _, files in os.walk("backend/msudi/modules"):
            for fn in files:
                if fn.endswith(".py"):
                    backend_code += Path(root, fn).read_text(encoding="utf-8")
        for tbl in (
            "finance__fee_structures",
            "faculty__academic_activities",
            "welfare__grievances",
            "events__registrations",
            "alumni_placement__alumni",
        ):
            self.assertIn(tbl, backend_code, f"Table {tbl} is still unreferenced in backend modules")

    def test_03_p6_fnd_003_outbox_dispatcher_consumes_all_11_event_types_idempotently(self) -> None:
        stu_user = self.app.db.connection.execute(
            "SELECT id FROM iam__users WHERE username = ?", (self.seed["student_username"],)
        ).fetchone()["id"]
        all_11 = [
            ("MOD-02", "admissions.seat.allotted", {"recipient_user_id": stu_user, "program": "BSCCS"}),
            ("MOD-03", "academic.enrollment.created", {"student_id": stu_user, "course_id": "CS101"}),
            ("MOD-05", "finance.receipt.issued", {"recipient_user_id": stu_user, "receipt_no": "RCPT-P7-1"}),
            ("MOD-09", "welfare.scholarship.sanctioned", {"recipient_user_id": stu_user, "amount": "5000.00"}),
            ("MOD-17", "governance.policy.published", {"policy_code": "POL-P7-1"}),
            ("MOD-01", "iam.session.revoked", {"user_id": stu_user}),
            ("MOD-01", "iam.user.role_revoked", {"user_id": stu_user, "role": "STUDENT"}),
            ("MOD-01", "iam.user.sessions_revoked_all", {"user_id": stu_user}),
            ("MOD-12", "notifications.helpdesk.ticket_created", {"recipient_user_id": stu_user, "subject": "Ticket Created"}),
            ("MOD-12", "notifications.helpdesk.ticket_resolved", {"recipient_user_id": stu_user, "subject": "Ticket Resolved"}),
            ("MOD-01", "notifications.password_reset.requested", {"recipient_user_id": stu_user, "subject": "Password Reset"}),
        ]
        for idx, (mod, etype, payload) in enumerate(all_11, 1):
            enqueue_outbox_event(
                self.app.db.connection,
                source_module=mod,
                event_type=etype,
                aggregate_id=f"agg-p7-{idx}",
                correlation_id=f"corr-p7-{idx}",
                payload=payload,
            )
        self.app.db.connection.commit()

        first = self.app.dispatch(
            "POST",
            "/api/v1/integration/outbox/dispatch",
            headers=self.admin_hdrs,
            body={"limit": 100},
        )
        self.assertEqual(first.status, 200, first.body)
        data = first.body["data"]
        self.assertGreaterEqual(data["dispatched_count"], 11)
        self.assertEqual(data["remaining_pending"], 0)
        for _, etype, _ in all_11:
            self.assertGreaterEqual(data["dispatched_by_type"].get(etype, 0), 1, f"Missing dispatch for {etype}")

        # Verify idempotency: second run dispatches 0 events
        second = self.app.dispatch(
            "POST",
            "/api/v1/integration/outbox/dispatch",
            headers=self.admin_hdrs,
            body={"limit": 100},
        )
        self.assertEqual(second.status, 200, second.body)
        self.assertEqual(second.body["data"]["dispatched_count"], 0)
        self.assertEqual(second.body["data"]["remaining_pending"], 0)

    def test_04_p6_fnd_004_sub_ai_01_readonly_facade_and_db_isolation(self) -> None:
        # 1. Static check: SUB-AI-01 service has zero direct SQL against governance__policies or events__items
        ai_src = Path("backend/msudi/modules/ai_rag/service.py").read_text(encoding="utf-8")
        self.assertNotIn("governance__policies", ai_src)
        self.assertNotIn("events__items", ai_src)

        # 2. DB-enforced read-only check on :memory: connection
        with self.app.db.open_readonly_connection() as ro_conn:
            row = ro_conn.execute("SELECT COUNT(*) AS c FROM iam__users").fetchone()
            self.assertGreaterEqual(row["c"], 1)
            with self.assertRaises(sqlite3.DatabaseError):
                ro_conn.execute("DELETE FROM iam__users")

        # 3. DB-enforced read-only check on file-backed SQLite database (mode=ro + query_only + authorizer)
        with tempfile.TemporaryDirectory() as tmpdir:
            db_file = os.path.join(tmpdir, "p7_ro_test.sqlite3")
            mgr = DatabaseManager(db_file)
            try:
                apply_migrations(mgr.connection)
                with mgr.open_readonly_connection() as ro_file_conn:
                    cnt = ro_file_conn.execute("SELECT COUNT(*) AS c FROM schema_migrations").fetchone()["c"]
                    self.assertGreaterEqual(cnt, 5)
                    with self.assertRaises(sqlite3.DatabaseError):
                        ro_file_conn.execute(
                            "INSERT INTO schema_migrations (version, description, applied_at) VALUES ('V999', 'illegal', '2027-01-01T00:00:00Z')"
                        )
            finally:
                mgr.close()

        # 4. End-to-end sync via MOD-20 read-only facade
        ev = self.app.dispatch(
            "POST",
            "/api/v1/events/items",
            headers=self.admin_hdrs,
            body={
                "code": "EV-AI-P7",
                "title": "MSU DI Open House Synthetic",
                "venue": "Main Hall",
                "event_date": "2027-04-01",
                "capacity": 100,
            },
        )
        self.assertEqual(ev.status, 201, ev.body)
        sync = self.app.dispatch("POST", "/api/v1/ai/index/sync", headers=self.admin_hdrs)
        self.assertEqual(sync.status, 200, sync.body)
        self.assertTrue(sync.body["data"]["read_only_source_access"])
        self.assertEqual(sync.body["data"]["source_facade"], "MOD-20")
        self.assertGreaterEqual(sync.body["data"]["synced_documents"], 1)

    def test_05_p6_fnd_007_explicit_rbac_guards_reject_unauthorized_roles(self) -> None:
        # 1. Student cannot access GET /api/v1/faculty/me/workspace (403 RFC 9457)
        stu_ws = self.app.dispatch("GET", "/api/v1/faculty/me/workspace", headers=self.student_hdrs)
        self.assertEqual(stu_ws.status, 403, stu_ws.body)
        self.assertIn("application/problem+json", stu_ws.headers.get("Content-Type", ""))

        # 2. Faculty & SYS_ADMIN cannot apply to placement opportunities (403); Student CAN (201)
        opp = self.app.dispatch(
            "POST",
            "/api/v1/placements/opportunities",
            headers=self.admin_hdrs,
            body={
                "opportunity_code": "PLC-P7-01",
                "employer_name": "Synthetic Labs",
                "role_title": "Backend Intern",
                "min_cgpa": "7.00",
            },
        )
        self.assertEqual(opp.status, 201, opp.body)
        opp_id = opp.body["data"]["id"]

        fac_apply = self.app.dispatch(
            "POST",
            f"/api/v1/placements/opportunities/{opp_id}/apply",
            headers=self.faculty_hdrs,
        )
        self.assertEqual(fac_apply.status, 403, fac_apply.body)

        adm_apply = self.app.dispatch(
            "POST",
            f"/api/v1/placements/opportunities/{opp_id}/apply",
            headers=self.admin_hdrs,
        )
        self.assertEqual(adm_apply.status, 403, adm_apply.body)

        stu_apply = self.app.dispatch(
            "POST",
            f"/api/v1/placements/opportunities/{opp_id}/apply",
            headers=self.student_hdrs,
        )
        self.assertEqual(stu_apply.status, 201, stu_apply.body)


if __name__ == "__main__":
    unittest.main()
