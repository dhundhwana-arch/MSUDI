"""REST Route Registration for SUB-AI-01 (/api/v1/ai/* — Batch 05)."""

from __future__ import annotations

from backend.msudi.api.router import MSUDIBackendApp
from backend.msudi.modules.ai_rag.service import AIRagService


def register_ai_rag_routes(app: MSUDIBackendApp) -> AIRagService:
    gateway = getattr(app, 'integration_gateway', None)
    facade = gateway.export_public_ai_sources if gateway is not None else None
    ai = AIRagService(app.db.connection, app.config, public_source_provider=facade)
    app.ai_rag_service = ai  # Exposed for deterministic provider injection in tests

    # 1. POST /api/v1/ai/query (FR-AI-001..005, FR-AI-010..015)
    app.add_route(
        "POST",
        "/api/v1/ai/query",
        lambda r: (
            200,
            {
                "data": ai.query(
                    r.body,
                    actor_id=r.principal["sub"],
                    actor_roles=list(r.principal.get("roles", [])),
                    correlation_id=r.correlation_id,
                )
            },
        ),
        required_permission="ai:query:execute",
    )

    # 2. POST /api/v1/ai/helpdesk/classify (FR-AI-006 advisory only)
    app.add_route(
        "POST",
        "/api/v1/ai/helpdesk/classify",
        lambda r: (
            200,
            {"data": ai.classify_helpdesk_ticket(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)},
        ),
        required_permission="ai:helpdesk:assist",
    )

    # 3. POST /api/v1/ai/discovery/search (FR-AI-007 public feeds only)
    app.add_route(
        "POST",
        "/api/v1/ai/discovery/search",
        lambda r: (
            200,
            {"data": ai.discovery_search(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)},
        ),
        required_permission="ai:discovery:read",
    )

    # 4. GET /api/v1/ai/sources (caller-scoped source listing)
    app.add_route(
        "GET",
        "/api/v1/ai/sources",
        lambda r: (200, {"data": ai.list_sources(actor_roles=list(r.principal.get("roles", [])))}),
        required_permission="ai:sources:read",
    )

    # 5. POST /api/v1/ai/index/sync (MFA admin read-only sync of published sources)
    app.add_route(
        "POST",
        "/api/v1/ai/index/sync",
        lambda r: (
            200,
            {"data": ai.sync_public_sources(actor_id=r.principal["sub"], correlation_id=r.correlation_id)},
        ),
        required_permission="ai:index:admin",
        require_mfa=True,
    )

    # 6. POST /api/v1/ai/documents (MFA admin synthetic document ingestion)
    app.add_route(
        "POST",
        "/api/v1/ai/documents",
        lambda r: (
            201,
            {"data": ai.ingest_document(r.body, actor_id=r.principal["sub"], correlation_id=r.correlation_id)},
        ),
        required_permission="ai:index:admin",
        require_mfa=True,
    )

    # 7. GET /api/v1/ai/health
    app.add_route(
        "GET",
        "/api/v1/ai/health",
        lambda _r: (200, {"data": ai.health()}),
        required_permission="ai:health:read",
    )

    return ai
