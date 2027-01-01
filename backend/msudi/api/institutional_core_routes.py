"""REST Route Registration for MOD-17 through MOD-20 (Batch 04 — Institutional Core)."""

from __future__ import annotations

from backend.msudi.api.router import MSUDIBackendApp
from backend.msudi.modules.institutional_core.services import (
    AnalyticsService,
    GovernanceService,
    IntegrationGatewayService,
    SecurityAuditService,
)


def register_institutional_core_routes(app: MSUDIBackendApp) -> None:
    conn = app.db.connection
    gov = GovernanceService(conn)
    anl = AnalyticsService(conn)
    sec = SecurityAuditService(conn)
    intg = IntegrationGatewayService(conn, db_manager=app.db)
    app.integration_gateway = intg

    # MOD-17: /api/v1/governance/*
    app.add_route("POST", "/api/v1/governance/bodies", lambda r: (201, {"data": gov.create_body(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="governance:manage")
    app.add_route("GET", "/api/v1/governance/bodies", lambda r: (200, {"data": gov.list_bodies(r.query)}), required_permission="governance:read")
    app.add_route("POST", "/api/v1/governance/policies", lambda r: (201, {"data": gov.create_policy(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="governance:manage")
    app.add_route("POST", "/api/v1/governance/policies/{policy_id}/transition", lambda r: (200, {"data": gov.transition_policy(r.path_params["policy_id"], r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="governance:approve", require_mfa=True)
    app.add_route("POST", "/api/v1/governance/decisions", lambda r: (201, {"data": gov.create_decision(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="governance:manage")
    app.add_route("POST", "/api/v1/governance/decisions/{decision_id}/transition", lambda r: (200, {"data": gov.transition_decision(r.path_params["decision_id"], r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="governance:approve", require_mfa=True)
    app.add_route("GET", "/api/v1/governance/history", lambda r: (200, {"data": gov.list_history(r.query)}), required_permission="governance:read")

    # MOD-18: /api/v1/analytics/*
    app.add_route("GET", "/api/v1/analytics/overview", lambda _r: (200, {"data": anl.institutional_overview()}), required_permission="analytics:read")
    app.add_route("GET", "/api/v1/analytics/academic-summary", lambda _r: (200, {"data": anl.academic_summary()}), required_permission="analytics:read")
    app.add_route("GET", "/api/v1/analytics/departments", lambda r: (200, {"data": anl.department_metrics(r.query)}), required_permission="analytics:read")
    app.add_route("POST", "/api/v1/analytics/reports", lambda r: (201, {"data": anl.generate_report(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="analytics:reports:generate")
    app.add_route("GET", "/api/v1/analytics/reports", lambda r: (200, {"data": anl.list_reports(r.query)}), required_permission="analytics:read")

    # MOD-19: /api/v1/security/*
    app.add_route("POST", "/api/v1/security/audit-events", lambda r: (201, {"data": sec.record_security_event(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="security:audit:write", require_mfa=True)
    app.add_route("GET", "/api/v1/security/audit-events/search", lambda r: (200, {"data": sec.search_audit_events(r.query)}), required_permission="audit:events:read", require_mfa=True)
    app.add_route("POST", "/api/v1/security/retention-policies", lambda r: (201, {"data": sec.upsert_retention_policy(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="security:audit:write", require_mfa=True)
    app.add_route("GET", "/api/v1/security/retention-policies", lambda _r: (200, {"data": sec.list_retention_policies()}), required_permission="audit:events:read", require_mfa=True)
    app.add_route("POST", "/api/v1/security/privacy-requests", lambda r: (201, {"data": sec.create_privacy_request(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), auth_required=True)
    app.add_route("POST", "/api/v1/security/privacy-requests/{request_id}/status", lambda r: (200, {"data": sec.update_privacy_request_status(r.path_params["request_id"], r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="security:privacy:manage", require_mfa=True)
    app.add_route("GET", "/api/v1/security/posture", lambda _r: (200, {"data": sec.security_posture_check()}), required_permission="audit:events:read", require_mfa=True)

    # MOD-20: /api/v1/integration/*
    app.add_route("POST", "/api/v1/integration/connectors", lambda r: (201, {"data": intg.register_connector(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="integration:manage", require_mfa=True)
    app.add_route("GET", "/api/v1/integration/connectors", lambda r: (200, {"data": intg.list_connectors(r.query)}), required_permission="integration:read")
    app.add_route("POST", "/api/v1/integration/connectors/{connector_id}/status", lambda r: (200, {"data": intg.update_connector_status(r.path_params["connector_id"], r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="integration:manage", require_mfa=True)
    app.add_route("POST", "/api/v1/integration/connectors/{connector_id}/invoke-mock", lambda r: (200, {"data": intg.invoke_mock_adapter(r.path_params["connector_id"], r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="integration:manage")
    app.add_route("POST", "/api/v1/integration/versions", lambda r: (201, {"data": intg.register_api_version(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)}), required_permission="integration:manage", require_mfa=True)
    app.add_route("GET", "/api/v1/integration/versions", lambda r: (200, {"data": intg.list_api_versions(actor_id=r.principal["sub"])}), required_permission="integration:read")
    app.add_route("GET", "/api/v1/integration/health/ready", lambda r: (200, {"data": intg.integration_health(actor_id=r.principal["sub"])}), required_permission="integration:read")
    app.add_route("GET", "/api/v1/integration/ownership-matrix", lambda _r: (200, {"data": intg.ownership_matrix()}), required_permission="integration:read")
    app.add_route("GET", "/api/v1/integration/outbox", lambda r: (200, {"data": intg.list_outbox_events(r.query)}), required_permission="integration:read")
    app.add_route("POST", "/api/v1/integration/outbox/dispatch", lambda r: (200, {"data": intg.dispatch_outbox_events(actor_id=r.principal["sub"], correlation_id=r.correlation_id, limit=int(r.body.get("limit", 100)))}), required_permission="integration:manage")
    app.add_route("GET", "/api/v1/integration/request-logs", lambda r: (200, {"data": intg.list_request_logs(r.query)}), required_permission="integration:read")
