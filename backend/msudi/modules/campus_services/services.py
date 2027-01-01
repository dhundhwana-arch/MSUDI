"""Domain Services for MOD-09 through MOD-16 & WS-09 Local Notification Worker.

Enforces COR-06 adjacent module handoffs:
- MOD-09 sanctions scholarships and emits `welfare.scholarship.sanctioned` to MOD-05
- MOD-12 emits `helpdesk.ticket.*` outbox events consumed by MOD-13 local worker
- MOD-15 research projects sponsor MOD-14 symposium events via read-only project ID reference
- COR-03 namespace separation: MOD-14 `/events/opportunities` vs MOD-16 `/placements/opportunities`
"""

from __future__ import annotations

import json
import sqlite3
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from typing import Any

from backend.msudi.core.audit import enqueue_outbox_event, record_tier1_audit, utc_now_iso
from backend.msudi.core.errors import bad_request, conflict, not_found
from backend.msudi.core.ids import generate_uuidv7


def _dec(raw: Any, field: str) -> Decimal:
    try:
        val = Decimal(str(raw)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    except (InvalidOperation, ValueError, TypeError) as exc:
        raise bad_request(f"Invalid decimal for '{field}'.") from exc
    if val <= Decimal("0.00"):
        raise bad_request(f"Field '{field}' must be positive.")
    return val


# ===========================================================================
# MOD-09: Scholarship & Student Welfare (`welfare` schema)
# ===========================================================================
class WelfareService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_scheme(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("code", "name", "max_award_amount", "academic_year"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        amt = _dec(payload["max_award_amount"], "max_award_amount")
        sid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO welfare__schemes (id, code, name, max_award_amount, academic_year, status, created_at) VALUES (?, ?, ?, ?, ?, 'OPEN', ?)",
                (sid, payload["code"].upper(), payload["name"], str(amt), payload["academic_year"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Scholarship scheme conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-09", action="welfare.scheme.create", resource_type="scholarship_scheme", resource_id=sid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": sid, "code": payload["code"].upper(), "max_award_amount": str(amt)}

    def sanction_award(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("scheme_id", "student_id", "sanctioned_amount"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        scheme = self.conn.execute("SELECT * FROM welfare__schemes WHERE id = ?", (payload["scheme_id"],)).fetchone()
        if not scheme:
            raise not_found("Scholarship scheme not found.")
        amt = _dec(payload["sanctioned_amount"], "sanctioned_amount")
        if amt > Decimal(scheme["max_award_amount"]):
            raise bad_request("sanctioned_amount exceeds scheme max_award_amount.")
        aid = generate_uuidv7()
        self.conn.execute(
            "INSERT INTO welfare__awards (id, scheme_id, student_id, sanctioned_amount, status, sanctioned_by, sanctioned_at) VALUES (?, ?, ?, ?, 'SANCTIONED', ?, ?)",
            (aid, payload["scheme_id"], payload["student_id"], str(amt), actor_id, utc_now_iso()),
        )
        # COR-06 handoff: MOD-09 never writes finance ledger directly; emits outbox event to MOD-05
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-09",
            event_type="welfare.scholarship.sanctioned",
            aggregate_id=aid,
            correlation_id=correlation_id,
            payload={"award_id": aid, "student_id": payload["student_id"], "amount": str(amt), "scheme_code": scheme["code"]},
        )
        record_tier1_audit(self.conn, module_id="MOD-09", action="welfare.award.sanction", resource_type="scholarship_award", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id, details={"amount": str(amt)})
        self.conn.commit()
        return {"id": aid, "status": "SANCTIONED", "sanctioned_amount": str(amt), "handoff_event": "welfare.scholarship.sanctioned"}


# ===========================================================================
# MOD-10: Hostel & Campus Management (`campus` schema)
# ===========================================================================
    def list_schemes(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, code, name, max_award_amount, academic_year, status, created_at FROM welfare__schemes ORDER BY code ASC"
        ).fetchall()
        return [dict(r) for r in rows]

    def submit_grievance(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("ticket_no", "category", "summary"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        gid = generate_uuidv7()
        student_user_id = str(payload.get("student_user_id") or actor_id)
        try:
            self.conn.execute(
                """
                INSERT INTO welfare__grievances (
                    id, ticket_no, student_user_id, category, summary, status, created_at
                ) VALUES (?, ?, ?, ?, ?, 'OPEN', ?)
                """,
                (gid, payload["ticket_no"], student_user_id, payload["category"], payload["summary"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Welfare grievance conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-09", action="welfare.grievance.create", resource_type="welfare_grievance", resource_id=gid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": gid, "ticket_no": payload["ticket_no"], "status": "OPEN"}

    def list_grievances(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, ticket_no, student_user_id, category, summary, status, created_at FROM welfare__grievances ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class CampusService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_hostel(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("code", "name", "gender_policy"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        hid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO campus__hostels (id, code, name, gender_policy, created_at) VALUES (?, ?, ?, ?, ?)",
                (hid, payload["code"].upper(), payload["name"], payload["gender_policy"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Hostel code conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-10", action="campus.hostel.create", resource_type="hostel", resource_id=hid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": hid, "code": payload["code"].upper()}

    def create_room(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("hostel_id", "room_number", "capacity"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        cap = int(payload["capacity"])
        if cap <= 0:
            raise bad_request("capacity must be positive.")
        rid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO campus__rooms (id, hostel_id, room_number, capacity, occupied_count) VALUES (?, ?, ?, ?, 0)",
                (rid, payload["hostel_id"], str(payload["room_number"]), cap),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Room conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-10", action="campus.room.create", resource_type="hostel_room", resource_id=rid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": rid, "room_number": str(payload["room_number"]), "capacity": cap}

    def allot_room(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("room_id", "student_id", "academic_year"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        room = self.conn.execute("SELECT * FROM campus__rooms WHERE id = ?", (payload["room_id"],)).fetchone()
        if not room:
            raise not_found("Hostel room not found.")
        if int(room["occupied_count"]) >= int(room["capacity"]):
            raise conflict("Hostel room is at full capacity.")
        aid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO campus__allotments (id, room_id, student_id, academic_year, status, allotted_at) VALUES (?, ?, ?, ?, 'ACTIVE', ?)",
                (aid, payload["room_id"], payload["student_id"], payload["academic_year"], utc_now_iso()),
            )
            self.conn.execute("UPDATE campus__rooms SET occupied_count = occupied_count + 1 WHERE id = ?", (payload["room_id"],))
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Allotment conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-10", action="campus.room.allot", resource_type="hostel_allotment", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": aid, "room_id": payload["room_id"], "status": "ACTIVE"}


# ===========================================================================
# MOD-11: Library Management (`library` schema)
# ===========================================================================
    def list_hostels(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, code, name, gender_policy, created_at FROM campus__hostels ORDER BY code ASC"
        ).fetchall()
        return [dict(r) for r in rows]

class LibraryService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def add_book(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("isbn", "title", "author", "total_copies"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        copies = int(payload["total_copies"])
        if copies <= 0:
            raise bad_request("total_copies must be positive.")
        bid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO library__books (id, isbn, title, author, total_copies, available_copies, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                (bid, payload["isbn"], payload["title"], payload["author"], copies, copies, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"ISBN already exists: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-11", action="library.book.create", resource_type="book", resource_id=bid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": bid, "isbn": payload["isbn"], "available_copies": copies}

    def issue_book(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("book_id", "borrower_user_id", "due_date"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        book = self.conn.execute("SELECT * FROM library__books WHERE id = ?", (payload["book_id"],)).fetchone()
        if not book:
            raise not_found("Book not found.")
        if int(book["available_copies"]) <= 0:
            raise conflict("No copies currently available for checkout.")
        lid = generate_uuidv7()
        self.conn.execute(
            "INSERT INTO library__loans (id, book_id, borrower_user_id, issued_at, due_date, status) VALUES (?, ?, ?, ?, ?, 'ISSUED')",
            (lid, payload["book_id"], payload["borrower_user_id"], utc_now_iso(), payload["due_date"]),
        )
        self.conn.execute("UPDATE library__books SET available_copies = available_copies - 1 WHERE id = ?", (payload["book_id"],))
        record_tier1_audit(self.conn, module_id="MOD-11", action="library.loan.issue", resource_type="loan", resource_id=lid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": lid, "book_id": payload["book_id"], "status": "ISSUED"}

    def return_book(self, loan_id: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        loan = self.conn.execute("SELECT * FROM library__loans WHERE id = ?", (loan_id,)).fetchone()
        if not loan:
            raise not_found("Loan record not found.")
        if loan["status"] == "RETURNED":
            raise conflict("Book loan is already returned.")
        self.conn.execute("UPDATE library__loans SET status = 'RETURNED', returned_at = ? WHERE id = ?", (utc_now_iso(), loan_id))
        self.conn.execute("UPDATE library__books SET available_copies = available_copies + 1 WHERE id = ?", (loan["book_id"],))
        record_tier1_audit(self.conn, module_id="MOD-11", action="library.loan.return", resource_type="loan", resource_id=loan_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": loan_id, "status": "RETURNED"}


# ===========================================================================
# MOD-12: Student Help Desk (`helpdesk` schema — Handoff to MOD-13 Outbox)
# ===========================================================================
    def list_books(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, isbn, title, author, total_copies, available_copies, created_at FROM library__books ORDER BY title ASC"
        ).fetchall()
        return [dict(r) for r in rows]

class HelpDeskService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_ticket(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("ticket_no", "category", "subject"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        tid = generate_uuidv7()
        now = utc_now_iso()
        try:
            self.conn.execute(
                "INSERT INTO helpdesk__tickets (id, ticket_no, requester_user_id, category, subject, priority, status, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, 'OPEN', ?, ?)",
                (tid, payload["ticket_no"], actor_id, payload["category"], payload["subject"], payload.get("priority", "NORMAL"), now, now),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Ticket number conflict: {exc}") from exc
        # COR-06 handoff: MOD-12 never calls SMTP/SMS directly; emits outbox event for MOD-13
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-12",
            event_type="notifications.helpdesk.ticket_created",
            aggregate_id=tid,
            correlation_id=correlation_id,
            payload={"recipient_user_id": actor_id, "subject": f"Ticket {payload['ticket_no']} opened", "body": payload["subject"]},
        )
        record_tier1_audit(self.conn, module_id="MOD-12", action="helpdesk.ticket.create", resource_type="ticket", resource_id=tid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": tid, "ticket_no": payload["ticket_no"], "status": "OPEN"}

    def resolve_ticket(self, ticket_id: str, resolution_note: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        row = self.conn.execute("SELECT * FROM helpdesk__tickets WHERE id = ?", (ticket_id,)).fetchone()
        if not row:
            raise not_found("Help desk ticket not found.")
        self.conn.execute(
            "UPDATE helpdesk__tickets SET status = 'RESOLVED', resolution_note = ?, updated_at = ? WHERE id = ?",
            (resolution_note, utc_now_iso(), ticket_id),
        )
        enqueue_outbox_event(
            self.conn,
            source_module="MOD-12",
            event_type="notifications.helpdesk.ticket_resolved",
            aggregate_id=ticket_id,
            correlation_id=correlation_id,
            payload={"recipient_user_id": row["requester_user_id"], "subject": f"Ticket {row['ticket_no']} resolved", "body": resolution_note},
        )
        record_tier1_audit(self.conn, module_id="MOD-12", action="helpdesk.ticket.resolve", resource_type="ticket", resource_id=ticket_id, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": ticket_id, "status": "RESOLVED"}


# ===========================================================================
# MOD-13: Notifications & Communication (`notifications` schema + WS-09 Local Worker)
# ===========================================================================
    def list_tickets(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, ticket_no, requester_user_id, category, subject, status, created_at FROM helpdesk__tickets ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class NotificationService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def process_outbox_notifications(self, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        """Local-safe background worker draining `notifications.*` outbox events into in-app inbox."""
        rows = self.conn.execute(
            "SELECT * FROM integration__outbox_events WHERE status = 'PENDING' AND event_type LIKE 'notifications.%' ORDER BY created_at ASC"
        ).fetchall()
        dispatched = 0
        now = utc_now_iso()
        for r in rows:
            data = json.loads(r["payload_json"])
            recipient = data.get("recipient_user_id") or data.get("user_id")
            if recipient:
                self.conn.execute(
                    """
                    INSERT OR IGNORE INTO notifications__messages (
                        id, recipient_user_id, channel, subject, body, source_event_id, status, created_at
                    ) VALUES (?, ?, 'IN_APP', ?, ?, ?, 'DELIVERED_LOCAL', ?)
                    """,
                    (
                        generate_uuidv7(),
                        recipient,
                        data.get("subject", r["event_type"]),
                        data.get("body", json.dumps(data)),
                        r["id"],
                        now,
                    ),
                )
            self.conn.execute(
                "UPDATE integration__outbox_events SET status = 'DISPATCHED', dispatched_at = ? WHERE id = ?",
                (now, r["id"]),
            )
            dispatched += 1
        record_tier1_audit(self.conn, module_id="MOD-13", action="notifications.worker.run", resource_type="outbox", actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id, details={"dispatched": dispatched})
        self.conn.commit()
        return {"dispatched_local_count": dispatched, "external_sent": False}

    def list_inbox(self, user_id: str) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, channel, subject, body, status, created_at FROM notifications__messages WHERE recipient_user_id = ? ORDER BY created_at DESC",
            (user_id,),
        ).fetchall()
        return [dict(r) for r in rows]


# ===========================================================================
# MOD-14: Events & Opportunities (`events` schema — /api/v1/events/opportunities)
# ===========================================================================
class EventsService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_event(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("code", "title", "venue", "event_date", "capacity"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        eid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO events__items (id, code, title, venue, event_date, capacity, source_research_project_id, created_at) VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
                (eid, payload["code"].upper(), payload["title"], payload["venue"], payload["event_date"], int(payload["capacity"]), payload.get("source_research_project_id"), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Event code conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-14", action="events.item.create", resource_type="event", resource_id=eid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": eid, "code": payload["code"].upper(), "source_research_project_id": payload.get("source_research_project_id")}

    def create_campus_opportunity(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("code", "title", "opportunity_type", "deadline_date"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        oid = generate_uuidv7()
        self.conn.execute(
            "INSERT INTO events__opportunities (id, code, title, opportunity_type, deadline_date, status, created_at) VALUES (?, ?, ?, ?, ?, 'OPEN', ?)",
            (oid, payload["code"].upper(), payload["title"], payload["opportunity_type"], payload["deadline_date"], utc_now_iso()),
        )
        record_tier1_audit(self.conn, module_id="MOD-14", action="events.opportunity.create", resource_type="campus_opportunity", resource_id=oid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": oid, "code": payload["code"].upper(), "namespace": "/api/v1/events/opportunities"}


# ===========================================================================
# MOD-15: Research & Innovation (`research` schema)
# ===========================================================================
    def list_events(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, code, title, venue, event_date, capacity, source_research_project_id, created_at FROM events__items ORDER BY event_date ASC"
        ).fetchall()
        return [dict(r) for r in rows]

    def register_for_event(self, event_id: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        ev = self.conn.execute("SELECT id, capacity FROM events__items WHERE id = ?", (event_id,)).fetchone()
        if not ev:
            raise not_found("Event not found.")
        rid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO events__registrations (id, event_id, user_id, registered_at) VALUES (?, ?, ?, ?)",
                (rid, event_id, actor_id, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Event registration conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-14", action="events.registration.create", resource_type="event_registration", resource_id=rid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": rid, "event_id": event_id, "user_id": actor_id}

    def list_event_registrations(self, event_id: str) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, event_id, user_id, registered_at FROM events__registrations WHERE event_id = ? ORDER BY registered_at DESC",
            (event_id,),
        ).fetchall()
        return [dict(r) for r in rows]

class ResearchService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_project(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("project_code", "title", "pi_employee_id", "grant_amount"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        grant = _dec(payload["grant_amount"], "grant_amount")
        pid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO research__projects (id, project_code, title, pi_employee_id, grant_amount, ethics_status, status, created_at) VALUES (?, ?, ?, ?, ?, 'APPROVED', 'ACTIVE', ?)",
                (pid, payload["project_code"].upper(), payload["title"], payload["pi_employee_id"], str(grant), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Research project code conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-15", action="research.project.create", resource_type="research_project", resource_id=pid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": pid, "project_code": payload["project_code"].upper(), "grant_amount": str(grant)}


# ===========================================================================
# MOD-16: Alumni & Placement Management (`alumni_placement` schema — /api/v1/placements/opportunities)
# ===========================================================================
    def list_projects(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, project_code, title, pi_employee_id, grant_amount, ethics_status, status, created_at FROM research__projects ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]

class AlumniPlacementService:
    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    def create_placement_opportunity(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("opportunity_code", "employer_name", "role_title", "min_cgpa"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        cgpa = _dec(payload["min_cgpa"], "min_cgpa")
        oid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO alumni_placement__opportunities (id, opportunity_code, employer_name, role_title, min_cgpa, status, created_at) VALUES (?, ?, ?, ?, ?, 'OPEN', ?)",
                (oid, payload["opportunity_code"].upper(), payload["employer_name"], payload["role_title"], str(cgpa), utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Placement opportunity conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-16", action="placements.opportunity.create", resource_type="placement_opportunity", resource_id=oid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": oid, "opportunity_code": payload["opportunity_code"].upper(), "namespace": "/api/v1/placements/opportunities"}

    def apply_placement(self, opportunity_id: str, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        opp = self.conn.execute("SELECT id FROM alumni_placement__opportunities WHERE id = ?", (opportunity_id,)).fetchone()
        if not opp:
            raise not_found("Placement opportunity not found.")
        aid = generate_uuidv7()
        try:
            self.conn.execute(
                "INSERT INTO alumni_placement__applications (id, opportunity_id, student_user_id, status, applied_at) VALUES (?, ?, ?, 'APPLIED', ?)",
                (aid, opportunity_id, actor_id, utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict("Student has already applied for this placement opportunity.") from exc
        record_tier1_audit(self.conn, module_id="MOD-16", action="placements.application.submit", resource_type="placement_application", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": aid, "opportunity_id": opportunity_id, "status": "APPLIED"}

    def register_alumni(self, payload: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        for f in ("user_id", "prn", "graduation_year", "degree_program"):
            if not payload.get(f):
                raise bad_request(f"Missing required field: {f}")
        aid = generate_uuidv7()
        try:
            self.conn.execute(
                """
                INSERT INTO alumni_placement__alumni (
                    id, user_id, prn, graduation_year, degree_program, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (aid, payload["user_id"], payload["prn"], int(payload["graduation_year"]), payload["degree_program"], utc_now_iso()),
            )
        except sqlite3.IntegrityError as exc:
            raise conflict(f"Alumni profile conflict: {exc}") from exc
        record_tier1_audit(self.conn, module_id="MOD-16", action="alumni.profile.create", resource_type="alumni_profile", resource_id=aid, actor_user_id=actor_id, outcome="SUCCESS", correlation_id=correlation_id)
        self.conn.commit()
        return {"id": aid, "user_id": payload["user_id"], "prn": payload["prn"], "graduation_year": int(payload["graduation_year"])}

    def list_alumni(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, user_id, prn, graduation_year, degree_program, created_at FROM alumni_placement__alumni ORDER BY graduation_year DESC"
        ).fetchall()
        return [dict(r) for r in rows]

    def list_opportunities(self) -> list[dict[str, Any]]:
        rows = self.conn.execute(
            "SELECT id, opportunity_code, employer_name, role_title, min_cgpa, status, created_at FROM alumni_placement__opportunities ORDER BY created_at DESC"
        ).fetchall()
        return [dict(r) for r in rows]
