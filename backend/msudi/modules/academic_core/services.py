"""Domain Services for MOD-02 through MOD-08 (WS-05 & WS-06).

Strictly enforces:
- Canonical schema ownership (`admissions`, `academic`, `exam`, `finance`, `attendance`, `faculty`, `org`)
- Single RFC 9562 UUIDv7 surrogate PKs separate from natural business codes (`PRN`, `application_no`, `receipt_no`, `seat_number`)
- Exact `Decimal` arithmetic for currency (`MOD-05`) and attendance percentages (`MOD-06`) — zero floating point
- Tier 2 immutable version history (`MOD-06` attendance corrections, `MOD-05` double-entry ledger) correlated with Tier 1 `MOD-19` audit
- `COR-06` adjacent module boundaries (`MOD-08` owns org/workload; `MOD-07` consumes read-only)
- `FR-EXAM-002` Separation of Duties (`entered_by != approved_by`)
"""

from __future__ import annotations

import sqlite3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any

from backend.msudi.core.audit import enqueue_outbox_event, record_tier1_audit, utc_now_iso
from backend.msudi.core.errors import bad_request, conflict, not_found
from backend.msudi.core.ids import generate_uuidv7


def _parse_decimal(raw: Any, field_name: str, *, allow_zero: bool = False) -> Decimal:
    try:
        val = Decimal(str(raw)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise bad_request(f"Field '{field_name}' must be a valid decimal number.") from exc
    if val < Decimal("0.00") or (not allow_zero and val == Decimal("0.00")):
        raise bad_request(f"Field '{field_name}' must be positive.")
    return val


# ===========================================================================
# MOD-08: Department & Organizational Management (`org` schema)
# ===========================================================================
class OrgService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_academic_faculty(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(payload.get("code", "")).strip().upper()
        name = str(payload.get("name", "")).strip()
        if not code or not name:
            raise bad_request("code and name are required for academic faculty.")
        fid = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                "INSERT INTO org__academic_faculties (id, code, name, dean_employee_id, created_at) VALUES (?, ?, ?, ?, ?)",
                (fid, code, name, payload.get("dean_employee_id"), now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Academic faculty code '{code}' already exists.") from exc
        record_tier1_audit(self.conn, module_id="MOD-08", action="org.academic_faculty.create", resource_type="academic_faculty", resource_id=fid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": fid, "code": code, "name": name}

    def create_department(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        acad_fac_id = str(payload.get("academic_faculty_id", "")).strip()
        code = str(payload.get("code", "")).strip().upper()
        name = str(payload.get("name", "")).strip()
        if not acad_fac_id or not code or not name:
            raise bad_request("academic_faculty_id, code, and name are required.")
        did = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                "INSERT INTO org__departments (id, academic_faculty_id, code, name, hod_employee_id, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (did, acad_fac_id, code, name, payload.get("hod_employee_id"), now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Department creation failed: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-08", action="org.department.create", resource_type="department", resource_id=did, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": did, "academic_faculty_id": acad_fac_id, "code": code, "name": name}

    def allocate_workload(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("department_id", "employee_id", "course_id", "academic_term", "weekly_hours"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        hours = _parse_decimal(payload["weekly_hours"], "weekly_hours")
        wid = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO org__workload_allocations (
                    id, department_id, employee_id, course_id, academic_term, weekly_hours, allocated_by, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (wid, payload["department_id"], payload["employee_id"], payload["course_id"], payload["academic_term"], str(hours), actor_id, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Workload allocation conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-08", action="org.workload.allocate", resource_type="workload_allocation", resource_id=wid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": wid, "employee_id": payload["employee_id"], "course_id": payload["course_id"], "weekly_hours": str(hours)}

    def create_timetable_slot(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("department_id", "course_id", "employee_id", "day_of_week", "start_time", "end_time", "room_code", "academic_term"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        tid = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO org__timetables (
                id, department_id, course_id, employee_id, day_of_week, start_time, end_time, room_code, academic_term, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (tid, payload["department_id"], payload["course_id"], payload["employee_id"], payload["day_of_week"], payload["start_time"], payload["end_time"], payload["room_code"], payload["academic_term"], utc_now_iso()),
        )
        record_tier1_audit(self.conn, module_id="MOD-08", action="org.timetable.create", resource_type="timetable_slot", resource_id=tid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": tid, "room_code": payload["room_code"], "day_of_week": payload["day_of_week"]}


# ===========================================================================
# MOD-02: Admission Management (`admissions` schema — RFC 9457 aligned)
# ===========================================================================
    def list_departments(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, academic_faculty_id, code, name, created_at FROM org__departments ORDER BY code ASC"
        ).fetchall()
        return [dict(r) for r in rows]

class AdmissionService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_cycle(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(payload.get("code", "")).strip().upper()
        year = str(payload.get("academic_year", "")).strip()
        if not code or not year:
            raise bad_request("code and academic_year are required.")
        cid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO admissions__cycles (id, code, academic_year, status, created_at) VALUES (?, ?, ?, 'OPEN', ?)",
                (cid, code, year, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Admission cycle '{code}' already exists.") from exc
        record_tier1_audit(self.conn, module_id="MOD-02", action="admissions.cycle.create", resource_type="admission_cycle", resource_id=cid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": cid, "code": code, "academic_year": year, "status": "OPEN"}

    def submit_application(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("cycle_id", "program_id", "merit_score", "application_no"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        score = _parse_decimal(payload["merit_score"], "merit_score", allow_zero=True)
        if score > Decimal("100.00"):
            raise bad_request("merit_score cannot exceed 100.00.")
        aid = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO admissions__applications (
                    id, application_no, cycle_id, applicant_user_id, program_id, merit_score,
                    document_status, status, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, 'PENDING', 'SUBMITTED', ?, ?)
                """,
                (aid, payload["application_no"], payload["cycle_id"], actor_id, payload["program_id"], str(score), now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Application conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-02", action="admissions.application.submit", resource_type="application", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": aid, "application_no": payload["application_no"], "status": "SUBMITTED", "merit_score": str(score)}

    def verify_and_allot(self, app_id: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        row = self.conn.execute("SELECT * FROM admissions__applications WHERE id = ?", (app_id,)).fetchone()
        if not row:
            raise not_found("Admission application not found.")
        now = utc_now_iso()
        self.conn.execute(
            "UPDATE admissions__applications SET document_status = 'VERIFIED', status = 'ALLOTTED', updated_at = ? WHERE id = ?",
            (now, app_id),
        )
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-02",
            event_type="admissions.seat.allotted",
            aggregate_id=app_id,
            correlation_id=correlation_id,
            payload={"application_id": app_id, "applicant_user_id": row["applicant_user_id"], "program_id": row["program_id"]},
        )
        record_tier1_audit(self.conn, module_id="MOD-02", action="admissions.application.allot", resource_type="application", resource_id=app_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": app_id, "document_status": "VERIFIED", "status": "ALLOTTED"}


# ===========================================================================
# MOD-03: Academic Management (`academic` schema)
# ===========================================================================
    def list_cycles(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, code, academic_year, status, created_at FROM admissions__cycles ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

    def list_applications(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, application_no, cycle_id, applicant_user_id, program_id, merit_score, document_status, status, created_at FROM admissions__applications ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class AcademicService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_program(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("department_id", "code", "name", "degree_level", "total_credits"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        pid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO academic__programs (id, department_id, code, name, degree_level, total_credits, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (pid, payload["department_id"], payload["code"].upper(), payload["name"], payload["degree_level"], int(payload["total_credits"]), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Program code conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-03", action="academic.program.create", resource_type="program", resource_id=pid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": pid, "code": payload["code"].upper(), "name": payload["name"]}

    def create_course(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("program_id", "course_code", "title", "credits", "semester"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        cid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO academic__courses (id, program_id, course_code, title, credits, semester, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (cid, payload["program_id"], payload["course_code"].upper(), payload["title"], int(payload["credits"]), int(payload["semester"]), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Course creation failed: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-03", action="academic.course.create", resource_type="course", resource_id=cid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": cid, "course_code": payload["course_code"].upper(), "title": payload["title"]}

    def create_student_profile(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("user_id", "prn", "program_id", "academic_faculty_id", "department_id", "admission_year"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        sid = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO academic__student_profiles (
                    id, user_id, prn, program_id, academic_faculty_id, department_id, admission_year, status, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, 'ACTIVE', ?)
                """,
                (sid, payload["user_id"], payload["prn"], payload["program_id"], payload["academic_faculty_id"], payload["department_id"], int(payload["admission_year"]), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Student profile conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-03", action="academic.student.create", resource_type="student_profile", resource_id=sid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": sid, "prn": payload["prn"], "status": "ACTIVE"}

    def enroll_student(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("student_id", "course_id", "academic_term"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        eid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO academic__enrollments (id, student_id, course_id, academic_term, status, enrolled_at) VALUES (?, ?, ?, ?, 'ENROLLED', ?)",
                (eid, payload["student_id"], payload["course_id"], payload["academic_term"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Enrollment failed: {exc}") from exc
        enqueue_outbox_event(self.conn, source_module="MOD-03", event_type="academic.enrollment.created", aggregate_id=eid, correlation_id=correlation_id, payload={"student_id": payload["student_id"], "course_id": payload["course_id"]})
        record_tier1_audit(self.conn, module_id="MOD-03", action="academic.enrollment.create", resource_type="enrollment", resource_id=eid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": eid, "student_id": payload["student_id"], "course_id": payload["course_id"], "status": "ENROLLED"}


# ===========================================================================
# MOD-06: Attendance Management (`attendance` schema — Tier 2 Version History + Exact Decimal)
# ===========================================================================
    def list_programs(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, department_id, code, name, degree_level, total_credits, created_at FROM academic__programs ORDER BY code ASC"
        ).fetchall()
        return [dict(r) for r in rows]

    def list_courses(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, program_id, course_code, title, credits, semester, created_at FROM academic__courses ORDER BY course_code ASC"
        ).fetchall()
        return [dict(r) for r in rows]

class AttendanceService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_session(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("course_id", "employee_id", "session_date"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        weight = _parse_decimal(payload.get("weight", "1.00"), "weight")
        sid = generate_uuidv7()
        self.conn.execute(
            "INSERT INTO attendance__sessions (id, course_id, employee_id, session_date, weight, created_at) VALUES (?, ?, ?, ?, ?, ?)",
            (sid, payload["course_id"], payload["employee_id"], payload["session_date"], str(weight), utc_now_iso()),
        )
        record_tier1_audit(self.conn, module_id="MOD-06", action="attendance.session.create", resource_type="attendance_session", resource_id=sid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": sid, "course_id": payload["course_id"], "weight": str(weight)}

    def mark_or_correct(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        session_id = str(payload.get("session_id", "")).strip()
        student_id = str(payload.get("student_id", "")).strip()
        status = str(payload.get("status", "")).strip().upper()
        if not session_id or not student_id or status not in {"PRESENT", "ABSENT", "EXEMPT"}:
            raise bad_request("Valid session_id, student_id, and status (PRESENT|ABSENT|EXEMPT) are required.")

        prev = self.conn.execute(
            "SELECT id, version FROM attendance__records WHERE session_id = ? AND student_id = ? AND is_current = 1",
            (session_id, student_id),
        ).fetchone()

        new_version = 1
        prev_id = None
        if prev:
            if not payload.get("reason"):
                raise bad_request("Attendance correction requires a non-empty audit reason (zero silent overwrites).")
            new_version = int(prev["version"]) + 1
            prev_id = prev["id"]
            self.conn.execute("UPDATE attendance__records SET is_current = 0 WHERE id = ?", (prev_id,))

        rid = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO attendance__records (
                id, session_id, student_id, status, version, previous_version_id, is_current, marked_by, reason, recorded_at
            ) VALUES (?, ?, ?, ?, ?, ?, 1, ?, ?, ?)
            """,
            (rid, session_id, student_id, status, new_version, prev_id, actor_id, payload.get("reason"), utc_now_iso()),
        )
        record_tier1_audit(
            self.conn,
            module_id="MOD-06",
            action="attendance.record.corrected" if prev else "attendance.record.marked",
            resource_type="attendance_record",
            resource_id=rid,
            actor_user_id=actor_id,
            outcome="SUCCESS",
            correlation_id=correlation_id,
            details={"version": new_version, "previous_version_id": prev_id, "status": status},
        )
        self.conn.commit()
        return {"id": rid, "version": new_version, "previous_version_id": prev_id, "status": status}

    def generate_eligibility_snapshot(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        student_id = str(payload.get("student_id", "")).strip()
        course_id = str(payload.get("course_id", "")).strip()
        term = str(payload.get("academic_term", "")).strip()
        min_pct = _parse_decimal(payload.get("min_percentage", "75.00"), "min_percentage", allow_zero=True)
        if not student_id or not course_id or not term:
            raise bad_request("student_id, course_id, and academic_term are required.")

        rows = self.conn.execute(
            """
            SELECT r.status, s.weight
            FROM attendance__records r
            JOIN attendance__sessions s ON s.id = r.session_id
            WHERE r.student_id = ? AND s.course_id = ? AND r.is_current = 1
            """,
            (student_id, course_id),
        ).fetchall()

        total_w = Decimal("0.00")
        attended_w = Decimal("0.00")
        for r in rows:
            w = Decimal(r["weight"])
            total_w += w
            if r["status"] in {"PRESENT", "EXEMPT"}:
                attended_w += w

        pct = Decimal("0.00") if total_w == Decimal("0.00") else ((attended_w * Decimal("100")) / total_w).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        eligible = 1 if pct >= min_pct else 0
        snap_id = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO attendance__eligibility_snapshots (
                id, student_id, course_id, academic_term, attended_weight, total_weight, percentage, eligible, generated_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (snap_id, student_id, course_id, term, str(attended_w), str(total_w), str(pct), eligible, utc_now_iso()),
        )
        record_tier1_audit(self.conn, module_id="MOD-06", action="attendance.eligibility.snapshot", resource_type="eligibility_snapshot", resource_id=snap_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id, details={"percentage": str(pct), "eligible": bool(eligible)})
        self.conn.commit()
        return {"id": snap_id, "percentage": str(pct), "eligible": bool(eligible), "attended_weight": str(attended_w), "total_weight": str(total_w)}


# ===========================================================================
# MOD-04: Examination Management (`exam` schema — Attendance Gate + SoD Grade Approval)
# ===========================================================================
    def list_sessions(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, course_id, employee_id, session_date, weight, created_at FROM attendance__sessions ORDER BY session_date DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class ExamService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_session(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        code = str(payload.get("code", "")).strip().upper()
        term = str(payload.get("academic_term", "")).strip()
        min_att = _parse_decimal(payload.get("min_attendance_pct", "75.00"), "min_attendance_pct", allow_zero=True)
        if not code or not term:
            raise bad_request("code and academic_term are required.")
        eid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO exam__sessions (id, code, academic_term, min_attendance_pct, status, created_at) VALUES (?, ?, ?, ?, 'OPEN', ?)",
                (eid, code, term, str(min_att), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Exam session '{code}' already exists.") from exc
        record_tier1_audit(self.conn, module_id="MOD-04", action="exam.session.create", resource_type="exam_session", resource_id=eid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": eid, "code": code, "status": "OPEN", "min_attendance_pct": str(min_att)}

    def register_student(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("exam_session_id", "student_id", "course_id", "seat_number"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        sess = self.conn.execute("SELECT * FROM exam__sessions WHERE id = ?", (payload["exam_session_id"],)).fetchone()
        if not sess:
            raise not_found("Exam session not found.")

        # Cross-module read-only check against MOD-06 latest eligibility snapshot
        snap = self.conn.execute(
            """
            SELECT percentage, eligible FROM attendance__eligibility_snapshots
            WHERE student_id = ? AND course_id = ?
            ORDER BY generated_at DESC LIMIT 1
            """,
            (payload["student_id"], payload["course_id"]),
        ).fetchone()
        if not snap or not snap["eligible"]:
            raise conflict("Student is not eligible for exam registration based on MOD-06 attendance snapshot.", attendance_ineligible=True)

        rid = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO exam__registrations (
                    id, exam_session_id, student_id, course_id, seat_number, attendance_pct, status, registered_at
                ) VALUES (?, ?, ?, ?, ?, ?, 'REGISTERED', ?)
                """,
                (rid, payload["exam_session_id"], payload["student_id"], payload["course_id"], payload["seat_number"], snap["percentage"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Exam registration conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-04", action="exam.registration.create", resource_type="exam_registration", resource_id=rid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": rid, "seat_number": payload["seat_number"], "attendance_pct": snap["percentage"]}

    def enter_grades(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        reg_id = str(payload.get("registration_id", "")).strip()
        marks = _parse_decimal(payload.get("marks_obtained"), "marks_obtained", allow_zero=True)
        max_m = _parse_decimal(payload.get("max_marks", "100.00"), "max_marks")
        if marks > max_m:
            raise bad_request("marks_obtained cannot exceed max_marks.")
        pct = (marks * Decimal("100")) / max_m
        letter = "A+" if pct >= 85 else "A" if pct >= 70 else "B" if pct >= 55 else "C" if pct >= 40 else "F"
        gid = generate_uuidv7()
        self.conn.execute(
            """
            INSERT INTO exam__grade_entries (
                id, registration_id, marks_obtained, max_marks, letter_grade, status, entered_by, entered_at
            ) VALUES (?, ?, ?, ?, ?, 'ENTERED', ?, ?)
            """,
            (gid, reg_id, str(marks), str(max_m), letter, actor_id, utc_now_iso()),
        )
        record_tier1_audit(self.conn, module_id="MOD-04", action="exam.grades.enter", resource_type="grade_entry", resource_id=gid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": gid, "marks_obtained": str(marks), "letter_grade": letter, "status": "ENTERED"}

    def approve_grades(self, grade_id: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        row = self.conn.execute("SELECT * FROM exam__grade_entries WHERE id = ?", (grade_id,)).fetchone()
        if not row:
            raise not_found("Grade entry not found.")
        if row["entered_by"] == actor_id:
            record_tier1_audit(self.conn, module_id="MOD-04", action="exam.grades.sod_blocked", resource_type="grade_entry", resource_id=grade_id, actor_user_id=actor_id, outcome="DENIED", correlation_id=correlation_id)
            self.conn.commit()
            raise conflict("FR-EXAM-002 Separation of Duties violation: grade enterer cannot self-approve.", sod_rule_violated=True)

        self.conn.execute(
            "UPDATE exam__grade_entries SET status = 'APPROVED', approved_by = ?, approved_at = ? WHERE id = ?",
            (actor_id, utc_now_iso(), grade_id),
        )
        record_tier1_audit(self.conn, module_id="MOD-04", action="exam.grades.approve", resource_type="grade_entry", resource_id=grade_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": grade_id, "status": "APPROVED", "approved_by": actor_id}


# ===========================================================================
# MOD-05: Fee & Financial Management (`finance` schema — Immutable Decimal Ledger)
# ===========================================================================
    def list_sessions(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, code, academic_term, min_attendance_pct, status, created_at FROM exam__sessions ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class FinanceService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_invoice(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("invoice_no", "student_id", "academic_term", "total_amount"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        total = _parse_decimal(payload["total_amount"], "total_amount")
        inv_id = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                """
                INSERT INTO finance__invoices (
                    id, invoice_no, student_id, academic_term, total_amount, paid_amount, status, created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, '0.00', 'PENDING', ?, ?)
                """,
                (inv_id, payload["invoice_no"], payload["student_id"], payload["academic_term"], str(total), now, now),
            )
            # Post matching Tier 2 DEBIT ledger entry
            self.conn.execute(
                """
                INSERT INTO finance__ledger_entries (
                    id, invoice_id, student_id, entry_type, amount, currency, reference_code, correlation_id, posted_by, posted_at
                ) VALUES (?, ?, ?, 'DEBIT', ?, 'INR', ?, ?, ?, ?)
                """,
                (generate_uuidv7(), inv_id, payload["student_id"], str(total), payload["invoice_no"], correlation_id, actor_id, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Invoice conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-05", action="finance.invoice.create", resource_type="invoice", resource_id=inv_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id, details={"total_amount": str(total)})
        self.conn.commit()
        return {"id": inv_id, "invoice_no": payload["invoice_no"], "total_amount": str(total), "status": "PENDING"}

    def record_payment(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("invoice_id", "amount", "receipt_no", "payment_mode"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        inv = self.conn.execute("SELECT * FROM finance__invoices WHERE id = ?", (payload["invoice_id"],)).fetchone()
        if not inv:
            raise not_found("Invoice not found.")
        amt = _parse_decimal(payload["amount"], "amount")
        total = Decimal(inv["total_amount"])
        already_paid = Decimal(inv["paid_amount"])
        if already_paid + amt > total:
            raise conflict("Payment exceeds remaining invoice balance.")

        new_paid = (already_paid + amt).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        new_status = "PAID" if new_paid == total else "PARTIAL"
        now = utc_now_iso()
        ledger_id = generate_uuidv7()
        receipt_id = generate_uuidv7()

        self.conn.execute(
            """
            INSERT INTO finance__ledger_entries (
                id, invoice_id, student_id, entry_type, amount, currency, reference_code, correlation_id, posted_by, posted_at
            ) VALUES (?, ?, ?, 'CREDIT', ?, 'INR', ?, ?, ?, ?)
            """,
            (ledger_id, inv["id"], inv["student_id"], str(amt), payload["receipt_no"], correlation_id, actor_id, now),
        )
        self.conn.execute(
            """
            INSERT INTO finance__receipts (id, receipt_no, invoice_id, ledger_entry_id, amount, payment_mode, issued_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (receipt_id, payload["receipt_no"], inv["id"], ledger_id, str(amt), payload["payment_mode"], now),
        )
        self.conn.execute(
            "UPDATE finance__invoices SET paid_amount = ?, status = ?, updated_at = ? WHERE id = ?",
            (str(new_paid), new_status, now, inv["id"]),
        )
        enqueue_outbox_event(self.conn, source_module="MOD-05", event_type="finance.receipt.issued", aggregate_id=receipt_id, correlation_id=correlation_id, payload={"invoice_id": inv["id"], "amount": str(amt), "receipt_no": payload["receipt_no"]})
        record_tier1_audit(self.conn, module_id="MOD-05", action="finance.payment.recorded", resource_type="receipt", resource_id=receipt_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id, details={"amount": str(amt), "new_status": new_status})
        self.conn.commit()
        return {"receipt_id": receipt_id, "receipt_no": payload["receipt_no"], "ledger_entry_id": ledger_id, "paid_amount": str(new_paid), "invoice_status": new_status}


# ===========================================================================
# MOD-07: Faculty & Professor Portal (`faculty` schema — Read-Only MOD-08 Consumer)
# ===========================================================================
    def create_fee_structure(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("program_id", "academic_term", "fee_head", "amount"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        amt = _parse_decimal(payload["amount"], "amount")
        fid = generate_uuidv7()
        currency = str(payload.get("currency", "INR")).upper()
        try:
            self.conn.execute(
                """
                INSERT INTO finance__fee_structures (
                    id, program_id, academic_term, fee_head, amount, currency, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (fid, payload["program_id"], payload["academic_term"], payload["fee_head"], str(amt), currency, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Fee structure conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-05", action="finance.fee_structure.create", resource_type="fee_structure", resource_id=fid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": fid, "program_id": payload["program_id"], "academic_term": payload["academic_term"], "fee_head": payload["fee_head"], "amount": str(amt), "currency": currency}

    def list_fee_structures(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, program_id, academic_term, fee_head, amount, currency, created_at FROM finance__fee_structures ORDER BY academic_term DESC, fee_head ASC"
        ).fetchall()
        return [dict(r) for r in rows]

    def list_invoices(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, invoice_no, student_id, academic_term, total_amount, paid_amount, status, created_at FROM finance__invoices ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class FacultyPortalService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_profile(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("user_id", "employee_code", "academic_faculty_id", "department_id", "designation"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        emp_id = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO faculty__profiles (
                    id, user_id, employee_code, academic_faculty_id, department_id, designation, specialization, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (emp_id, payload["user_id"], payload["employee_code"], payload["academic_faculty_id"], payload["department_id"], payload["designation"], payload.get("specialization"), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Faculty profile conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-07", action="faculty.profile.create", resource_type="faculty_profile", resource_id=emp_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"employee_id": emp_id, "employee_code": payload["employee_code"], "academic_faculty_id": payload["academic_faculty_id"]}

    def get_workspace(self, user_id: str) -> dict[str, Any]:
        prof = self.conn.execute("SELECT * FROM faculty__profiles WHERE user_id = ?", (user_id,)).fetchone()
        if not prof:
            raise not_found("Faculty profile not found for current user.")
        # Read-only consumption of MOD-08 org workload & timetables (COR-06 handoff contract)
        workloads = [
            dict(r)
            for r in self.conn.execute(
                "SELECT id, course_id, academic_term, weekly_hours FROM org__workload_allocations WHERE employee_id = ?",
                (prof["id"],),
            ).fetchall()
        ]
        timetable = [
            dict(r)
            for r in self.conn.execute(
                "SELECT id, course_id, day_of_week, start_time, end_time, room_code, academic_term FROM org__timetables WHERE employee_id = ?",
                (prof["id"],),
            ).fetchall()
        ]
        return {
            "employee_id": prof["id"],
            "employee_code": prof["employee_code"],
            "academic_faculty_id": prof["academic_faculty_id"],
            "department_id": prof["department_id"],
            "designation": prof["designation"],
            "workloads_from_mod08": workloads,
            "timetable_from_mod08": timetable,
            "academic_activities": [
                dict(r)
                for r in self.conn.execute(
                    "SELECT id, activity_type, title, activity_date, created_at FROM faculty__academic_activities WHERE employee_id = ? ORDER BY activity_date DESC",
                    (prof["id"],),
                ).fetchall()
            ],
        }

    def record_activity(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("employee_id", "activity_type", "title", "activity_date"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        aid = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO faculty__academic_activities (
                    id, employee_id, activity_type, title, activity_date, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (aid, payload["employee_id"], payload["activity_type"], payload["title"], payload["activity_date"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Faculty activity conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-07", action="faculty.activity.create", resource_type="faculty_activity", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": aid, "employee_id": payload["employee_id"], "activity_type": payload["activity_type"], "title": payload["title"], "activity_date": payload["activity_date"]}

    def list_activities(self, user_id: str) -> list[dict[str, Any]]:
        prof = self.conn.execute("SELECT id FROM faculty__profiles WHERE user_id = ?", (user_id,)).fetchone()
        if not prof:
            return []
        rows = self.conn.execute(
            "SELECT id, employee_id, activity_type, title, activity_date, created_at FROM faculty__academic_activities WHERE employee_id = ? ORDER BY activity_date DESC",
            (prof["id"],),
        ).fetchall()
        return [dict(r) for r in rows]
