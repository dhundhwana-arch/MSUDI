"""REST Route Registration for MOD-09 through MOD-16 (Batch 03 + Phase 07A Hardening)."""

from __future__ import annotations

from backend.msudi.api.router import MSUDIBackendApp
from backend.msudi.modules.campus_services.services import (
    AlumniPlacementService,
    CampusService,
    EventsService,
    HelpDeskService,
    LibraryService,
    NotificationService,
    ResearchService,
    WelfareService,
)


def register_campus_services_routes(app: MSUDIBackendApp) -> None:
    conn = app.db.connection
    wel = WelfareService(conn)
    cam = CampusService(conn)
    lib = LibraryService(conn)
    hd = HelpDeskService(conn)
    notif = NotificationService(conn)
    ev = EventsService(conn)
    res = ResearchService(conn)
    alu = AlumniPlacementService(conn)

    # MOD-09: /api/v1/welfare/*
    app.add_route("POST", "/api/v1/welfare/schemes", lambda r: (201, {"data": wel.create_scheme(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="welfare:manage")
    app.add_route("GET", "/api/v1/welfare/schemes", lambda _r: (200, {"data": {"items": wel.list_schemes()}}), auth_required=True)
    app.add_route("POST", "/api/v1/welfare/awards", lambda r: (201, {"data": wel.sanction_award(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="welfare:scholarship:approve", require_mfa=True)
    app.add_route("POST", "/api/v1/welfare/grievances", lambda r: (201, {"data": wel.submit_grievance(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), auth_required=True)
    app.add_route("GET", "/api/v1/welfare/grievances", lambda _r: (200, {"data": {"items": wel.list_grievances()}}), required_permission="welfare:manage")

    # MOD-10: /api/v1/campus/*
    app.add_route("POST", "/api/v1/campus/hostels", lambda r: (201, {"data": cam.create_hostel(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="campus:manage")
    app.add_route("GET", "/api/v1/campus/hostels", lambda _r: (200, {"data": {"items": cam.list_hostels()}}), required_permission="campus:manage")
    app.add_route("POST", "/api/v1/campus/rooms", lambda r: (201, {"data": cam.create_room(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="campus:manage")
    app.add_route("POST", "/api/v1/campus/allotments", lambda r: (201, {"data": cam.allot_room(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="campus:manage")

    # MOD-11: /api/v1/library/*
    app.add_route("POST", "/api/v1/library/books", lambda r: (201, {"data": lib.add_book(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="library:manage")
    app.add_route("GET", "/api/v1/library/books", lambda _r: (200, {"data": {"items": lib.list_books()}}), auth_required=True)
    app.add_route("POST", "/api/v1/library/loans", lambda r: (201, {"data": lib.issue_book(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="library:manage")
    app.add_route("POST", "/api/v1/library/loans/{loan_id}/return", lambda r: (200, {"data": lib.return_book(r.path_params["loan_id"], actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="library:manage")

    # MOD-12: /api/v1/helpdesk/*
    app.add_route("POST", "/api/v1/helpdesk/tickets", lambda r: (201, {"data": hd.create_ticket(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), auth_required=True)
    app.add_route("GET", "/api/v1/helpdesk/tickets", lambda _r: (200, {"data": {"items": hd.list_tickets()}}), required_permission="helpdesk:manage")
    app.add_route("POST", "/api/v1/helpdesk/tickets/{ticket_id}/resolve", lambda r: (200, {"data": hd.resolve_ticket(r.path_params["ticket_id"], str(r.body.get("resolution_note", "")), actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="helpdesk:manage")

    # MOD-13: /api/v1/notifications/*
    app.add_route("POST", "/api/v1/notifications/worker/run", lambda r: (200, {"data": notif.process_outbox_notifications(actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="notifications:dispatch")
    app.add_route("GET", "/api/v1/notifications/inbox", lambda r: (200, {"data": notif.list_inbox(r.principal["sub"])}), auth_required=True)

    # MOD-14: /api/v1/events/* (COR-03 scoped /events/opportunities)
    app.add_route("POST", "/api/v1/events/items", lambda r: (201, {"data": ev.create_event(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="events:manage")
    app.add_route("GET", "/api/v1/events/items", lambda _r: (200, {"data": {"items": ev.list_events()}}), auth_required=True)
    app.add_route("POST", "/api/v1/events/items/{event_id}/register", lambda r: (201, {"data": ev.register_for_event(r.path_params["event_id"], actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), auth_required=True)
    app.add_route("GET", "/api/v1/events/items/{event_id}/registrations", lambda r: (200, {"data": {"items": ev.list_event_registrations(r.path_params["event_id"])}}), required_permission="events:manage")
    app.add_route("POST", "/api/v1/events/opportunities", lambda r: (201, {"data": ev.create_campus_opportunity(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="events:manage")

    # MOD-15: /api/v1/research/*
    app.add_route("POST", "/api/v1/research/projects", lambda r: (201, {"data": res.create_project(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="research:manage")
    app.add_route("GET", "/api/v1/research/projects", lambda _r: (200, {"data": {"items": res.list_projects()}}), required_permission="research:manage")

    # MOD-16: /api/v1/alumni/* & /api/v1/placements/* (P6-FND-002 + P6-FND-007)
    app.add_route("POST", "/api/v1/alumni/profiles", lambda r: (201, {"data": alu.register_alumni(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="placements:manage")
    app.add_route("GET", "/api/v1/alumni/profiles", lambda _r: (200, {"data": {"items": alu.list_alumni()}}), required_permission="placements:manage")
    app.add_route("POST", "/api/v1/placements/opportunities", lambda r: (201, {"data": alu.create_placement_opportunity(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="placements:manage")
    app.add_route("GET", "/api/v1/placements/opportunities", lambda _r: (200, {"data": {"items": alu.list_opportunities()}}), auth_required=True)
    app.add_route("POST", "/api/v1/placements/opportunities/{opportunity_id}/apply", lambda r: (201, {"data": alu.apply_placement(r.path_params["opportunity_id"], actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="placements:apply")
