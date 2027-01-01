"""Optional FastAPI + OpenAPI 3.1 HTTP Adapter (WS-04).

Wraps `MSUDIBackendApp` so the exact same business logic, RBAC/SoD middleware,
security headers, and RFC 9457 Problem Details are exposed via FastAPI/OpenAPI 3.1
whenever `fastapi` is installed, without breaking zero-dependency Termux runs.
"""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI, Request as FastAPIRequest
from fastapi.responses import JSONResponse

from backend.msudi.api.iam_routes import create_application
from backend.msudi.api.router import MSUDIBackendApp


def build_fastapi_app(core_app: MSUDIBackendApp | None = None) -> FastAPI:
    if core_app is None:
        core_app, _ = create_application(env="development", db_path=":memory:", seed=True)

    api = FastAPI(
        title="MSU DI — Modular Monolith Prototype API",
        version=core_app.config.app_version,
        description=(
            "Independent research and prototype backend for MSU DI "
            "(Frozen Baseline MSU-DI-REQ-BL-2.0.0; synthetic data only)."
        ),
    )

    for entry in core_app.routes:
        def _make_endpoint(route_method: str):
            async def _endpoint(request: FastAPIRequest) -> JSONResponse:
                body: dict[str, Any] = {}
                if route_method in {"POST", "PUT", "PATCH"}:
                    try:
                        parsed = await request.json()
                        if isinstance(parsed, dict):
                            body = parsed
                    except Exception:
                        body = {}
                resp = core_app.dispatch(
                    route_method,
                    request.url.path,
                    headers=dict(request.headers),
                    query=dict(request.query_params),
                    body=body,
                )
                return JSONResponse(status_code=resp.status, content=resp.body, headers=resp.headers)
            return _endpoint

        api.add_api_route(
            entry.template,
            _make_endpoint(entry.method),
            methods=[entry.method],
            summary=f"{entry.method} {entry.template}",
        )

    return api


# Backward-compatible factory alias (P6-FND-001)
create_fastapi_app = build_fastapi_app
