"""Optional FastAPI + OpenAPI 3.1 HTTP Adapter (WS-04 / Phase 07B P6-FND-006).

Wraps `MSUDIBackendApp` so the exact same business logic, RBAC/SoD middleware,
security headers, and RFC 9457 Problem Details are exposed via FastAPI/OpenAPI 3.1
whenever `fastapi` is installed, without breaking zero-dependency Termux runs.

Phase 07B (P6-FND-006) enriches the OpenAPI 3.1 specification with:
- Structured Pydantic response envelopes (`SuccessEnvelope`, `ProblemDetailsResponse`).
- Explicit RFC 9457 `application/problem+json` error response schemas.
- Module-scoped OpenAPI tags across all 20 modules + SUB-AI-01.
- `components.securitySchemes.BearerAuth` (`http` / `bearer` / `JWT`) attached
  to every protected route operation and omitted on public routes.
"""

from __future__ import annotations

from typing import Any

from fastapi import FastAPI, Request as FastAPIRequest
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field

from backend.msudi.api.iam_routes import create_application
from backend.msudi.api.router import MSUDIBackendApp, RouteEntry
from backend.msudi.core.errors import PROBLEM_MEDIA_TYPE


class SuccessEnvelope(BaseModel):
    """Standard MSU DI JSON success envelope."""

    data: Any = Field(..., description="Primary response payload.")
    meta: dict[str, Any] | None = Field(
        default=None,
        description="Optional pagination, correlation, or audit metadata.",
    )


class ProblemDetailsResponse(BaseModel):
    """RFC 9457 Problem Details error payload (`application/problem+json`)."""

    type: str = Field(..., examples=["https://msudi.local/problems/unauthorized"])
    title: str = Field(..., examples=["Unauthorized"])
    status: int = Field(..., examples=[401])
    detail: str = Field(..., examples=["Missing Bearer access token."])
    instance: str | None = Field(default=None, examples=["/api/v1/auth/me"])
    correlation_id: str | None = Field(default=None)
    errors: list[dict[str, Any]] | None = Field(default=None)


_TAG_PREFIX_MAP: tuple[tuple[str, str], ...] = (
    ("/api/v1/health", "Platform Core"),
    ("/api/v1/auth", "MOD-01 IAM & Authentication"),
    ("/api/v1/iam", "MOD-01 IAM & Governance"),
    ("/api/v1/academic", "MOD-02 Academic Structure"),
    ("/api/v1/admissions", "MOD-03 Admissions"),
    ("/api/v1/exams", "MOD-04 Examinations"),
    ("/api/v1/finance", "MOD-05 Finance & Fees"),
    ("/api/v1/research", "MOD-06 Research & Grants"),
    ("/api/v1/faculty", "MOD-07 Faculty & HR"),
    ("/api/v1/students", "MOD-08 Student Lifecycle"),
    ("/api/v1/hostels", "MOD-09 Hostels & Campus Housing"),
    ("/api/v1/scholarships", "MOD-10 Scholarships & Financial Aid"),
    ("/api/v1/library", "MOD-11 Library Services"),
    ("/api/v1/events", "MOD-12 Campus Events"),
    ("/api/v1/notifications", "MOD-13 Notifications"),
    ("/api/v1/welfare", "MOD-14 Student Welfare & Grievances"),
    ("/api/v1/helpdesk", "MOD-15 Institutional Helpdesk"),
    ("/api/v1/placements", "MOD-16 Training & Placements"),
    ("/api/v1/governance", "MOD-17 Institutional Governance"),
    ("/api/v1/analytics", "MOD-18 Analytics & Reporting"),
    ("/api/v1/audit", "MOD-19 Audit, Privacy & Compliance"),
    ("/api/v1/privacy", "MOD-19 Audit, Privacy & Compliance"),
    ("/api/v1/security", "MOD-19 Audit, Privacy & Compliance"),
    ("/api/v1/integrations", "MOD-20 Integration Platform"),
    ("/api/v1/ai", "SUB-AI-01 AI/RAG Assistant"),
)


def _infer_route_tag(template: str) -> str:
    for prefix, tag in _TAG_PREFIX_MAP:
        if template == prefix or template.startswith(prefix + "/"):
            return tag
    return "MSU DI General"


def _build_route_description(entry: RouteEntry) -> str:
    parts = [f"Authentication required: `{entry.auth_required}`."]
    if entry.required_permission:
        parts.append(f"Required permission: `{entry.required_permission}`.")
    if entry.require_mfa:
        parts.append("Step-up MFA verification required (`mfa_verified=true`).")
    return " ".join(parts)


def _problem_responses(auth_required: bool) -> dict[int | str, dict[str, Any]]:
    base: dict[int | str, dict[str, Any]] = {
        400: {
            "description": "Bad Request (RFC 9457 Problem Details)",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        },
        404: {
            "description": "Resource Not Found (RFC 9457 Problem Details)",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        },
        422: {
            "description": "Validation / Policy Error (RFC 9457 Problem Details)",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        },
        500: {
            "description": "Internal Server Error (RFC 9457 Problem Details)",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        },
    }
    if auth_required:
        base[401] = {
            "description": "Unauthorized — Missing or Invalid Bearer Token",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        }
        base[403] = {
            "description": "Forbidden — Insufficient Permission, SoD Violation, or MFA Required",
            "model": ProblemDetailsResponse,
            "content": {PROBLEM_MEDIA_TYPE: {"schema": ProblemDetailsResponse.model_json_schema()}},
        }
    return base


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

    protected_ops: set[tuple[str, str]] = set()

    for entry in core_app.routes:
        if entry.auth_required:
            protected_ops.add((entry.template, entry.method.lower()))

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
            description=_build_route_description(entry),
            tags=[_infer_route_tag(entry.template)],
            response_model=SuccessEnvelope,
            responses=_problem_responses(entry.auth_required),
        )

    def _custom_openapi() -> dict[str, Any]:
        if api.openapi_schema:
            return api.openapi_schema
        schema = get_openapi(
            title=api.title,
            version=api.version,
            description=api.description,
            routes=api.routes,
        )
        components = schema.setdefault("components", {})
        security_schemes = components.setdefault("securitySchemes", {})
        security_schemes["BearerAuth"] = {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "MSU DI Bearer JWT access token obtained from POST /api/v1/auth/login (and MFA verify if required).",
        }
        for path, path_item in schema.get("paths", {}).items():
            for method_name, operation in path_item.items():
                if not isinstance(operation, dict):
                    continue
                if (path, method_name.lower()) in protected_ops:
                    operation["security"] = [{"BearerAuth": []}]
        api.openapi_schema = schema
        return api.openapi_schema

    api.openapi = _custom_openapi  # type: ignore[method-assign]
    return api


# Backward-compatible factory alias (P6-FND-001)
create_fastapi_app = build_fastapi_app
