"""REST Route Registration for MOD-02 through MOD-08 (Batch 02 + Phase 07A Hardening)."""

from __future__ import annotations

from backend.msudi.api.router import MSUDIBackendApp
from backend.msudi.modules.academic_core.services import (
    AcademicService,
    AdmissionService,
    AttendanceService,
    ExamService,
    FacultyPortalService,
    FinanceService,
    OrgService,
)


def register_academic_core_routes(app: MSUDIBackendApp) -> None:
    conn = app.db.connection
    org = OrgService(conn)
    adm = AdmissionService(conn)
    acad = AcademicService(conn)
    att = AttendanceService(conn)
    exam = ExamService(conn)
    fin = FinanceService(conn)
    fac = FacultyPortalService(conn)

    # MOD-08: /api/v1/departments/*
    app.add_route("POST", "/api/v1/departments/academic-faculties", lambda r: (201, {"data": org.create_academic_faculty(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="org:departments:write")
    app.add_route("POST", "/api/v1/departments", lambda r: (201, {"data": org.create_department(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="org:departments:write")
    app.add_route("GET", "/api/v1/departments", lambda _r: (200, {"data": {"items": org.list_departments()}}), required_permission="org:departments:read")
    app.add_route("POST", "/api/v1/departments/workloads", lambda r: (201, {"data": org.allocate_workload(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="org:departments:write")
    app.add_route("POST", "/api/v1/departments/timetables", lambda r: (201, {"data": org.create_timetable_slot(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="org:departments:write")

    # MOD-02: /api/v1/admissions/*
    app.add_route("POST", "/api/v1/admissions/cycles", lambda r: (201, {"data": adm.create_cycle(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="admissions:manage")
    app.add_route("GET", "/api/v1/admissions/cycles", lambda _r: (200, {"data": {"items": adm.list_cycles()}}), auth_required=True)
    app.add_route("POST", "/api/v1/admissions/applications", lambda r: (201, {"data": adm.submit_application(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), auth_required=True)
    app.add_route("GET", "/api/v1/admissions/applications", lambda _r: (200, {"data": {"items": adm.list_applications()}}), required_permission="admissions:manage")
    app.add_route("POST", "/api/v1/admissions/applications/{application_id}/allot", lambda r: (200, {"data": adm.verify_and_allot(r.path_params["application_id"], actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="admissions:manage")

    # MOD-03: /api/v1/academics/*
    app.add_route("POST", "/api/v1/academics/programs", lambda r: (201, {"data": acad.create_program(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="academics:manage")
    app.add_route("GET", "/api/v1/academics/programs", lambda _r: (200, {"data": {"items": acad.list_programs()}}), auth_required=True)
    app.add_route("POST", "/api/v1/academics/courses", lambda r: (201, {"data": acad.create_course(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="academics:manage")
    app.add_route("GET", "/api/v1/academics/courses", lambda _r: (200, {"data": {"items": acad.list_courses()}}), auth_required=True)
    app.add_route("POST", "/api/v1/academics/students", lambda r: (201, {"data": acad.create_student_profile(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="academics:manage")
    app.add_route("POST", "/api/v1/academics/enrollments", lambda r: (201, {"data": acad.enroll_student(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="academics:manage")

    # MOD-06: /api/v1/attendance/*
    app.add_route("POST", "/api/v1/attendance/sessions", lambda r: (201, {"data": att.create_session(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="attendance:mark")
    app.add_route("GET", "/api/v1/attendance/sessions", lambda _r: (200, {"data": {"items": att.list_sessions()}}), required_permission="attendance:mark")
    app.add_route("POST", "/api/v1/attendance/records", lambda r: (201, {"data": att.mark_or_correct(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="attendance:mark")
    app.add_route("POST", "/api/v1/attendance/eligibility-snapshots", lambda r: (201, {"data": att.generate_eligibility_snapshot(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="attendance:mark")

    # MOD-04: /api/v1/exams/*
    app.add_route("POST", "/api/v1/exams/sessions", lambda r: (201, {"data": exam.create_session(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="exam:manage")
    app.add_route("GET", "/api/v1/exams/sessions", lambda _r: (200, {"data": {"items": exam.list_sessions()}}), required_permission="exam:manage")
    app.add_route("POST", "/api/v1/exams/registrations", lambda r: (201, {"data": exam.register_student(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="exam:manage")
    app.add_route("POST", "/api/v1/exams/grades", lambda r: (201, {"data": exam.enter_grades(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="exam:grades:enter")
    app.add_route("POST", "/api/v1/exams/grades/{grade_id}/approve", lambda r: (200, {"data": exam.approve_grades(r.path_params["grade_id"], actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="exam:grades:approve", require_mfa=True)

    # MOD-05: /api/v1/finance/*
    app.add_route("POST", "/api/v1/finance/fee-structures", lambda r: (201, {"data": fin.create_fee_structure(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="finance:manage")
    app.add_route("GET", "/api/v1/finance/fee-structures", lambda _r: (200, {"data": {"items": fin.list_fee_structures()}}), required_permission="finance:manage")
    app.add_route("POST", "/api/v1/finance/invoices", lambda r: (201, {"data": fin.create_invoice(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="finance:manage")
    app.add_route("GET", "/api/v1/finance/invoices", lambda _r: (200, {"data": {"items": fin.list_invoices()}}), required_permission="finance:manage")
    app.add_route("POST", "/api/v1/finance/payments", lambda r: (201, {"data": fin.record_payment(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="finance:ledger:write")

    # MOD-07: /api/v1/faculty/* (P6-FND-007: explicit faculty:workspace:read guard)
    app.add_route("POST", "/api/v1/faculty/profiles", lambda r: (201, {"data": fac.create_profile(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="faculty:workspace:write")
    app.add_route("GET", "/api/v1/faculty/me/workspace", lambda r: (200, {"data": fac.get_workspace(r.principal["sub"])}), required_permission="faculty:workspace:read")
    app.add_route("POST", "/api/v1/faculty/activities", lambda r: (201, {"data": fac.record_activity(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="faculty:workspace:write")
    app.add_route("GET", "/api/v1/faculty/activities", lambda r: (200, {"data": {"items": fac.list_activities(r.principal["sub"])}}), required_permission="faculty:workspace:read")
