"""End-to-End & Cross-Module Tests for Batch 02 (MOD-02 through MOD-08)."""

from __future__ import annotations

import unittest

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.errors import PROBLEM_MEDIA_TYPE
from backend.msudi.core.security import compute_totp


class TestBatch02AcademicCoreModules(unittest.TestCase):
    def setUp(self) -> None:
        self.app, self.seed = create_application(env="test", db_path=":memory:", seed=True)
        # Login MFA-verified admin
        s1 = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": self.seed["admin_username"], "password": self.seed["admin_password"]})
        s2 = self.app.dispatch("POST", "/api/v1/auth/mfa/verify", body={"challenge_id": s1.body["data"]["challenge_id"], "totp_code": compute_totp(self.seed["admin_mfa_secret"])})
        self.admin_hdrs = {"Authorization": f"Bearer {s2.body['data']['access_token']}"}

        # Login standard student
        st = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": self.seed["student_username"], "password": self.seed["student_password"]})
        self.student_hdrs = {"Authorization": f"Bearer {st.body['data']['access_token']}"}

    def tearDown(self) -> None:
        self.app.db.close()

    def test_full_university_academic_lifecycle_mod02_through_mod08(self) -> None:
        # 1. MOD-08: Create Academic Faculty & Department
        af = self.app.dispatch("POST", "/api/v1/departments/academic-faculties", headers=self.admin_hdrs, body={"code": "FOS", "name": "Faculty of Science (Synthetic)"})
        self.assertEqual(af.status, 201)
        acad_faculty_id = af.body["data"]["id"]

        dept = self.app.dispatch("POST", "/api/v1/departments", headers=self.admin_hdrs, body={"academic_faculty_id": acad_faculty_id, "code": "COMP", "name": "Computer Science (Synthetic)"})
        self.assertEqual(dept.status, 201)
        dept_id = dept.body["data"]["id"]

        # 2. MOD-03: Create Program & Course
        prog = self.app.dispatch("POST", "/api/v1/academics/programs", headers=self.admin_hdrs, body={"department_id": dept_id, "code": "BSC-CS", "name": "B.Sc. Computer Science", "degree_level": "UG", "total_credits": 120})
        self.assertEqual(prog.status, 201)
        prog_id = prog.body["data"]["id"]

        course = self.app.dispatch("POST", "/api/v1/academics/courses", headers=self.admin_hdrs, body={"program_id": prog_id, "course_code": "CS101", "title": "Algorithms & Data Structures", "credits": 4, "semester": 1})
        self.assertEqual(course.status, 201)
        course_id = course.body["data"]["id"]

        # 3. MOD-02: Admission Cycle, Application (RFC 9457 validation check), Verification & Allotment
        cyc = self.app.dispatch("POST", "/api/v1/admissions/cycles", headers=self.admin_hdrs, body={"code": "ADM-2027", "academic_year": "2027-28"})
        self.assertEqual(cyc.status, 201)
        bad_app = self.app.dispatch("POST", "/api/v1/admissions/applications", headers=self.student_hdrs, body={"cycle_id": cyc.body["data"]["id"], "program_id": prog_id, "merit_score": "150.00", "application_no": "SYN-APP-BAD"})
        self.assertEqual(bad_app.status, 400)
        self.assertEqual(bad_app.headers["Content-Type"], PROBLEM_MEDIA_TYPE)

        app_ok = self.app.dispatch("POST", "/api/v1/admissions/applications", headers=self.student_hdrs, body={"cycle_id": cyc.body["data"]["id"], "program_id": prog_id, "merit_score": "91.50", "application_no": "SYN-APP-0001"})
        self.assertEqual(app_ok.status, 201)
        allot = self.app.dispatch("POST", f"/api/v1/admissions/applications/{app_ok.body['data']['id']}/allot", headers=self.admin_hdrs)
        self.assertEqual(allot.status, 200)
        self.assertEqual(allot.body["data"]["status"], "ALLOTTED")

        # 4. MOD-03: Student Academic Profile & Course Enrollment
        stud = self.app.dispatch("POST", "/api/v1/academics/students", headers=self.admin_hdrs, body={"user_id": self.seed["student_id"], "prn": "SYNPRN20270001", "program_id": prog_id, "academic_faculty_id": acad_faculty_id, "department_id": dept_id, "admission_year": 2027})
        self.assertEqual(stud.status, 201)
        student_profile_id = stud.body["data"]["id"]

        enr = self.app.dispatch("POST", "/api/v1/academics/enrollments", headers=self.admin_hdrs, body={"student_id": student_profile_id, "course_id": course_id, "academic_term": "2027-SEM1"})
        self.assertEqual(enr.status, 201)

        # 5. MOD-07 + MOD-08 Handoff: Provision Faculty Member, Allocate Workload & Timetable in MOD-08, Read via MOD-07 Workspace
        fac_user = self.app.dispatch("POST", "/api/v1/iam/users", headers=self.admin_hdrs, body={"username": "synth_prof_01", "email": "synth.prof01@msudi.example", "full_name": "Prof Synthetic One", "user_type": "FACULTY", "employee_code": "SYN-FAC-001", "academic_faculty_id": acad_faculty_id, "department_id": dept_id, "password": "SynthProf#2027!"})
        self.assertEqual(fac_user.status, 201)
        fac_uid = fac_user.body["data"]["id"]
        self.app.dispatch("POST", f"/api/v1/iam/users/{fac_uid}/assignments", headers=self.admin_hdrs, body={"role_code": "FACULTY"})

        fac_prof = self.app.dispatch("POST", "/api/v1/faculty/profiles", headers=self.admin_hdrs, body={"user_id": fac_uid, "employee_code": "SYN-FAC-001", "academic_faculty_id": acad_faculty_id, "department_id": dept_id, "designation": "Assistant Professor"})
        self.assertEqual(fac_prof.status, 201)
        emp_id = fac_prof.body["data"]["employee_id"]

        wl = self.app.dispatch("POST", "/api/v1/departments/workloads", headers=self.admin_hdrs, body={"department_id": dept_id, "employee_id": emp_id, "course_id": course_id, "academic_term": "2027-SEM1", "weekly_hours": "4.00"})
        self.assertEqual(wl.status, 201)
        tt = self.app.dispatch("POST", "/api/v1/departments/timetables", headers=self.admin_hdrs, body={"department_id": dept_id, "course_id": course_id, "employee_id": emp_id, "day_of_week": "MON", "start_time": "10:00", "end_time": "11:00", "room_code": "CS-101", "academic_term": "2027-SEM1"})
        self.assertEqual(tt.status, 201)

        fac_login = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": "synth_prof_01", "password": "SynthProf#2027!"})
        fac_hdrs = {"Authorization": f"Bearer {fac_login.body['data']['access_token']}"}
        ws = self.app.dispatch("GET", "/api/v1/faculty/me/workspace", headers=fac_hdrs)
        self.assertEqual(ws.status, 200)
        self.assertEqual(len(ws.body["data"]["workloads_from_mod08"]), 1)
        self.assertEqual(ws.body["data"]["timetable_from_mod08"][0]["room_code"], "CS-101")

        # 6. MOD-06: Attendance Sessions, Silent Overwrite Block, v1->v2 Correction, Exact Decimal Eligibility
        s_a = self.app.dispatch("POST", "/api/v1/attendance/sessions", headers=fac_hdrs, body={"course_id": course_id, "employee_id": emp_id, "session_date": "2027-01-05", "weight": "1.00"})
        s_b = self.app.dispatch("POST", "/api/v1/attendance/sessions", headers=fac_hdrs, body={"course_id": course_id, "employee_id": emp_id, "session_date": "2027-01-06", "weight": "1.00"})
        self.assertEqual(s_a.status, 201)
        self.assertEqual(s_b.status, 201)

        m1 = self.app.dispatch("POST", "/api/v1/attendance/records", headers=fac_hdrs, body={"session_id": s_a.body["data"]["id"], "student_id": student_profile_id, "status": "ABSENT"})
        self.assertEqual(m1.status, 201)
        # Silent overwrite without reason MUST fail
        bad_corr = self.app.dispatch("POST", "/api/v1/attendance/records", headers=fac_hdrs, body={"session_id": s_a.body["data"]["id"], "student_id": student_profile_id, "status": "PRESENT"})
        self.assertEqual(bad_corr.status, 400)
        # Audited correction creates v2 linked to v1
        m2 = self.app.dispatch("POST", "/api/v1/attendance/records", headers=fac_hdrs, body={"session_id": s_a.body["data"]["id"], "student_id": student_profile_id, "status": "PRESENT", "reason": "Verified biometric sync correction"})
        self.assertEqual(m2.status, 201)
        self.assertEqual(m2.body["data"]["version"], 2)
        self.assertEqual(m2.body["data"]["previous_version_id"], m1.body["data"]["id"])

        # Mark session B PRESENT -> 100.00% eligible
        self.app.dispatch("POST", "/api/v1/attendance/records", headers=fac_hdrs, body={"session_id": s_b.body["data"]["id"], "student_id": student_profile_id, "status": "PRESENT"})
        snap = self.app.dispatch("POST", "/api/v1/attendance/eligibility-snapshots", headers=fac_hdrs, body={"student_id": student_profile_id, "course_id": course_id, "academic_term": "2027-SEM1"})
        self.assertEqual(snap.status, 201)
        self.assertEqual(snap.body["data"]["percentage"], "100.00")
        self.assertTrue(snap.body["data"]["eligible"])

        # 7. MOD-04: Exam Session, Attendance-Gated Registration, Faculty Grade Entry, Admin/Controller SoD Approval
        ex_sess = self.app.dispatch("POST", "/api/v1/exams/sessions", headers=self.admin_hdrs, body={"code": "EX-2027-S1", "academic_term": "2027-SEM1"})
        self.assertEqual(ex_sess.status, 201)
        ex_reg = self.app.dispatch("POST", "/api/v1/exams/registrations", headers=self.admin_hdrs, body={"exam_session_id": ex_sess.body["data"]["id"], "student_id": student_profile_id, "course_id": course_id, "seat_number": "SYN-SEAT-1001"})
        self.assertEqual(ex_reg.status, 201)

        grade = self.app.dispatch("POST", "/api/v1/exams/grades", headers=fac_hdrs, body={"registration_id": ex_reg.body["data"]["id"], "marks_obtained": "88.50", "max_marks": "100.00"})
        self.assertEqual(grade.status, 201)
        self.assertEqual(grade.body["data"]["letter_grade"], "A+")

        # Admin (distinct from faculty enterer, MFA verified) approves grade -> succeeds
        approved = self.app.dispatch("POST", f"/api/v1/exams/grades/{grade.body['data']['id']}/approve", headers=self.admin_hdrs)
        self.assertEqual(approved.status, 200)
        self.assertEqual(approved.body["data"]["status"], "APPROVED")

        # 8. MOD-05: Immutable Double-Entry Decimal Invoice, Partial & Full Payment, Overpayment Block
        inv = self.app.dispatch("POST", "/api/v1/finance/invoices", headers=self.admin_hdrs, body={"invoice_no": "SYN-INV-0001", "student_id": student_profile_id, "academic_term": "2027-SEM1", "total_amount": "12500.50"})
        self.assertEqual(inv.status, 201)
        inv_id = inv.body["data"]["id"]

        p1 = self.app.dispatch("POST", "/api/v1/finance/payments", headers=self.admin_hdrs, body={"invoice_id": inv_id, "amount": "5000.50", "receipt_no": "SYN-RCPT-0001", "payment_mode": "MOCK_UPI"})
        self.assertEqual(p1.status, 201)
        self.assertEqual(p1.body["data"]["invoice_status"], "PARTIAL")

        # Overpayment MUST be rejected (409)
        overpay = self.app.dispatch("POST", "/api/v1/finance/payments", headers=self.admin_hdrs, body={"invoice_id": inv_id, "amount": "9000.00", "receipt_no": "SYN-RCPT-BAD", "payment_mode": "MOCK_UPI"})
        self.assertEqual(overpay.status, 409)

        p2 = self.app.dispatch("POST", "/api/v1/finance/payments", headers=self.admin_hdrs, body={"invoice_id": inv_id, "amount": "7500.00", "receipt_no": "SYN-RCPT-0002", "payment_mode": "MOCK_UPI"})
        self.assertEqual(p2.status, 201)
        self.assertEqual(p2.body["data"]["invoice_status"], "PAID")
        self.assertEqual(p2.body["data"]["paid_amount"], "12500.50")

        # 9. Verify Tier 1 MOD-19 Audit Hash Chain Integrity Across All 8 Modules
        chain = self.app.dispatch("GET", "/api/v1/audit/verify", headers=self.admin_hdrs)
        self.assertEqual(chain.status, 200)
        self.assertTrue(chain.body["data"]["valid"])
        self.assertGreaterEqual(chain.body["data"]["checked_count"], 18)


if __name__ == "__main__":
    unittest.main()
