"""End-to-End & Cross-Module Handoff Tests for Batch 03 (MOD-09 through MOD-16)."""

from __future__ import annotations

import unittest

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.security import compute_totp


class TestBatch03CampusAndResearchModules(unittest.TestCase):
    def setUp(self) -> None:
        self.app, self.seed = create_application(env="test", db_path=":memory:", seed=True)
        s1 = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": self.seed["admin_username"], "password": self.seed["admin_password"]})
        s2 = self.app.dispatch("POST", "/api/v1/auth/mfa/verify", body={"challenge_id": s1.body["data"]["challenge_id"], "totp_code": compute_totp(self.seed["admin_mfa_secret"])})
        self.admin_hdrs = {"Authorization": f"Bearer {s2.body['data']['access_token']}"}

        st = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": self.seed["student_username"], "password": self.seed["student_password"]})
        self.student_hdrs = {"Authorization": f"Bearer {st.body['data']['access_token']}"}

    def tearDown(self) -> None:
        self.app.db.close()

    def test_zero_route_collisions_across_all_registered_endpoints(self) -> None:
        seen = set()
        for r in self.app.routes:
            key = (r.method, r.template)
            self.assertNotIn(key, seen, f"Duplicate route detected: {key}")
            seen.add(key)

    def test_mod09_through_mod16_and_cor06_handoffs(self) -> None:
        # 1. MOD-09 -> MOD-05 Handoff (Scholarship Sanction emits outbox event; no direct ledger write)
        sch = self.app.dispatch("POST", "/api/v1/welfare/schemes", headers=self.admin_hdrs, body={"code": "MERIT-2027", "name": "Synthetic Merit Scholarship", "max_award_amount": "15000.00", "academic_year": "2027-28"})
        self.assertEqual(sch.status, 201)
        awd = self.app.dispatch("POST", "/api/v1/welfare/awards", headers=self.admin_hdrs, body={"scheme_id": sch.body["data"]["id"], "student_id": self.seed["student_id"], "sanctioned_amount": "10000.00"})
        self.assertEqual(awd.status, 201)
        outbox_fin = self.app.db.connection.execute("SELECT COUNT(*) AS cnt FROM integration__outbox_events WHERE event_type = 'welfare.scholarship.sanctioned'").fetchone()["cnt"]
        self.assertEqual(outbox_fin, 1)

        # 2. MOD-10: Hostel Room Capacity Enforcement
        h = self.app.dispatch("POST", "/api/v1/campus/hostels", headers=self.admin_hdrs, body={"code": "H-01", "name": "Synthetic Hostel North", "gender_policy": "BOYS"})
        rm = self.app.dispatch("POST", "/api/v1/campus/rooms", headers=self.admin_hdrs, body={"hostel_id": h.body["data"]["id"], "room_number": "101", "capacity": 1})
        a1 = self.app.dispatch("POST", "/api/v1/campus/allotments", headers=self.admin_hdrs, body={"room_id": rm.body["data"]["id"], "student_id": self.seed["student_id"], "academic_year": "2027-28"})
        self.assertEqual(a1.status, 201)
        a2 = self.app.dispatch("POST", "/api/v1/campus/allotments", headers=self.admin_hdrs, body={"room_id": rm.body["data"]["id"], "student_id": self.seed["admin_id"], "academic_year": "2027-28"})
        self.assertEqual(a2.status, 409)  # Full capacity blocked

        # 3. MOD-11: Library Checkout & Return Stock Accounting
        bk = self.app.dispatch("POST", "/api/v1/library/books", headers=self.admin_hdrs, body={"isbn": "978-0-00-000001-0", "title": "Distributed Systems (Synthetic)", "author": "Synthetic Author", "total_copies": 1})
        self.assertEqual(bk.status, 201)
        ln = self.app.dispatch("POST", "/api/v1/library/loans", headers=self.admin_hdrs, body={"book_id": bk.body["data"]["id"], "borrower_user_id": self.seed["student_id"], "due_date": "2027-01-20"})
        self.assertEqual(ln.status, 201)
        ln2 = self.app.dispatch("POST", "/api/v1/library/loans", headers=self.admin_hdrs, body={"book_id": bk.body["data"]["id"], "borrower_user_id": self.seed["admin_id"], "due_date": "2027-01-20"})
        self.assertEqual(ln2.status, 409)  # Out of stock
        ret = self.app.dispatch("POST", f"/api/v1/library/loans/{ln.body['data']['id']}/return", headers=self.admin_hdrs)
        self.assertEqual(ret.status, 200)

        # 4. MOD-12 -> MOD-13 Handoff & WS-09 Local Notification Worker
        tk = self.app.dispatch("POST", "/api/v1/helpdesk/tickets", headers=self.student_hdrs, body={"ticket_no": "SYN-HD-0001", "category": "ACADEMIC", "subject": "ID Card Reprint Inquiry"})
        self.assertEqual(tk.status, 201)
        res_tk = self.app.dispatch("POST", f"/api/v1/helpdesk/tickets/{tk.body['data']['id']}/resolve", headers=self.admin_hdrs, body={"resolution_note": "Approved for collection."})
        self.assertEqual(res_tk.status, 200)

        worker = self.app.dispatch("POST", "/api/v1/notifications/worker/run", headers=self.admin_hdrs)
        self.assertEqual(worker.status, 200)
        self.assertEqual(worker.body["data"]["dispatched_local_count"], 2)
        self.assertFalse(worker.body["data"]["external_sent"])

        inbox = self.app.dispatch("GET", "/api/v1/notifications/inbox", headers=self.student_hdrs)
        self.assertEqual(inbox.status, 200)
        self.assertEqual(len(inbox.body["data"]), 2)

        # 5. MOD-15 -> MOD-14 Symposium Handoff + COR-03 Non-Colliding Opportunities (MOD-14 vs MOD-16)
        proj = self.app.dispatch("POST", "/api/v1/research/projects", headers=self.admin_hdrs, body={"project_code": "RES-2027-01", "title": "Synthetic AI Research Grant", "pi_employee_id": self.seed["admin_id"], "grant_amount": "500000.00"})
        self.assertEqual(proj.status, 201)
        ev = self.app.dispatch("POST", "/api/v1/events/items", headers=self.admin_hdrs, body={"code": "SYMP-2027", "title": "Annual AI Symposium", "venue": "Auditorium A", "event_date": "2027-02-15", "capacity": 200, "source_research_project_id": proj.body["data"]["id"]})
        self.assertEqual(ev.status, 201)

        c_opp = self.app.dispatch("POST", "/api/v1/events/opportunities", headers=self.admin_hdrs, body={"code": "VOL-2027", "title": "Hackathon Volunteer", "opportunity_type": "VOLUNTEER", "deadline_date": "2027-02-01"})
        self.assertEqual(c_opp.status, 201)
        self.assertEqual(c_opp.body["data"]["namespace"], "/api/v1/events/opportunities")

        p_opp = self.app.dispatch("POST", "/api/v1/placements/opportunities", headers=self.admin_hdrs, body={"opportunity_code": "PLC-2027-01", "employer_name": "Synthetic Tech Corp", "role_title": "Software Engineer Intern", "min_cgpa": "7.50"})
        self.assertEqual(p_opp.status, 201)
        self.assertEqual(p_opp.body["data"]["namespace"], "/api/v1/placements/opportunities")

        app_p = self.app.dispatch("POST", f"/api/v1/placements/opportunities/{p_opp.body['data']['id']}/apply", headers=self.student_hdrs)
        self.assertEqual(app_p.status, 201)

        # 6. Verify Tier 1 MOD-19 Hash Chain Remains Valid
        chain = self.app.dispatch("GET", "/api/v1/audit/verify", headers=self.admin_hdrs)
        self.assertEqual(chain.status, 200)
        self.assertTrue(chain.body["data"]["valid"])


if __name__ == "__main__":
    unittest.main()
