"""Zero-Dependency Versioned REST Router & Security Middleware (WS-04 / WS-08).

Runs natively on Python 3 standard library (Termux-compatible) and is also
wrapped cleanly by `fastapi_app.py` when FastAPI is installed.
Automatically records authentication and authorization denials into MOD-19
Tier 1 audit without storing raw tokens or secrets.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any, Callable

from backend.msudi.core.audit import record_tier1_audit
from backend.msudi.core.errors import PROBLEM_MEDIA_TYPE, ProblemError, forbidden, not_found, unauthorized
from backend.msudi.core.ids import generate_uuidv7

SECURITY_HEADERS: dict[str, str] = {
    "X-Content-Type-Options": "nosniff",
    "X-Frame-Options": "DENY",
    "Referrer-Policy": "no-referrer",
    "Cache-Control": "no-store",
    "Content-Security-Policy": "default-src 'none'; frame-ancestors 'none'",
}


@dataclass
class Request:
    method: str
    path: str
    headers: dict[str, str] = field(default_factory=dict)
    query: dict[str, str] = field(default_factory=dict)
    body: dict[str, Any] = field(default_factory=dict)
    path_params: dict[str, str] = field(default_factory=dict)
    correlation_id: str = ""
    principal: dict[str, Any] | None = None


@dataclass
class Response:
    status: int
    body: dict[str, Any]
    headers: dict[str, str] = field(default_factory=dict)


@dataclass
class RouteEntry:
    method: str
    template: str
    pattern: re.Pattern[str]
    handler: Callable[[Request], tuple[int, dict[str, Any]]]
    auth_required: bool = True
    required_permission: str | None = None
    require_mfa: bool = False


class MSUDIBackendApp:
    """Core modular monolith application container & REST dispatcher."""

    def __init__(self, *, config: Any, db: Any, tokens: Any) -> None:
        self.config = config
        self.db = db
        self.tokens = tokens
        self.routes: list[RouteEntry] = []

    def add_route(
        self,
        method: str,
        template: str,
        handler: Callable[[Request], tuple[int, dict[str, Any]]],
        *,
        auth_required: bool = True,
        required_permission: str | None = None,
        require_mfa: bool = False,
    ) -> None:
        regex = "^" + re.sub(r"\{([a-zA-Z_][a-zA-Z0-9_]*)\}", lambda m: f"(?P<{m.group(1)}>[^/]+)", template) + "$"
        self.routes.append(
            RouteEntry(
                method=method.upper(),
                template=template,
                pattern=re.compile(regex),
                handler=handler,
                auth_required=auth_required,
                required_permission=required_permission,
                require_mfa=require_mfa,
            )
        )

    def _authenticate(self, req: Request) -> dict[str, Any]:
        auth_hdr = ""
        for k, v in req.headers.items():
            if k.lower() == "authorization":
                auth_hdr = v
                break
        if not auth_hdr.startswith("Bearer "):
            raise unauthorized("Missing Bearer access token.")
        token = auth_hdr[7:].strip()
        claims = self.tokens.verify_jwt(token)
        # Verify session is still active (server-side revocation check)
        sess = self.db.connection.execute(
            "SELECT revoked_at FROM iam__sessions WHERE id = ?", (claims.get("sid"),)
        ).fetchone()
        if not sess or sess["revoked_at"] is not None:
            raise unauthorized("Session has been revoked.")
        return claims

    def _audit_access_denial(
        self,
        *,
        req: Request,
        action: str,
        reason: str,
        required_permission: str | None = None,
    ) -> None:
        """Record authorization/authentication denials into MOD-19 Tier 1 audit safely."""
        try:
            actor_id = req.principal.get("sub") if req.principal else None
            record_tier1_audit(
                self.db.connection,
                module_id="MOD-19",
                action=action,
                resource_type="api_route",
                resource_id=f"{req.method} {req.path}",
                outcome="DENIED",
                actor_user_id=actor_id,
                correlation_id=req.correlation_id,
                details={
                    "method": req.method,
                    "path": req.path,
                    "required_permission": required_permission or "",
                    "reason": reason,
                },
            )
            self.db.connection.commit()
        except Exception:
            # Never mask the original HTTP 401/403 response if audit logging fails
            pass

    def dispatch(
        self,
        method: str,
        path: str,
        *,
        headers: dict[str, str] | None = None,
        query: dict[str, str] | None = None,
        body: dict[str, Any] | None = None,
    ) -> Response:
        req_headers = dict(headers or {})
        corr_id = ""
        for k, v in req_headers.items():
            if k.lower() == "x-correlation-id" and v.strip():
                corr_id = v.strip()
                break
        if not corr_id:
            corr_id = generate_uuidv7()

        req = Request(
            method=method.upper(),
            path=path,
            headers=req_headers,
            query=dict(query or {}),
            body=dict(body or {}),
            correlation_id=corr_id,
        )

        resp_headers = dict(SECURITY_HEADERS)
        resp_headers["X-Correlation-ID"] = corr_id

        try:
            matched: RouteEntry | None = None
            for entry in self.routes:
                if entry.method == req.method:
                    m = entry.pattern.match(req.path)
                    if m:
                        matched = entry
                        req.path_params = m.groupdict()
                        break

            if matched is None:
                raise not_found(f"No route registered for {req.method} {req.path}")

            if matched.auth_required:
                try:
                    req.principal = self._authenticate(req)
                except ProblemError as auth_err:
                    self._audit_access_denial(
                        req=req,
                        action="security.auth.unauthenticated",
                        reason=auth_err.detail,
                    )
                    raise
                if matched.require_mfa and not req.principal.get("mfa"):
                    self._audit_access_denial(
                        req=req,
                        action="security.authz.mfa_denied",
                        reason="MFA-verified session required",
                        required_permission=matched.required_permission,
                    )
                    raise forbidden("MFA-verified session is required for this privileged operation.")
                if matched.required_permission:
                    perms = set(req.principal.get("perms", []))
                    if matched.required_permission not in perms:
                        self._audit_access_denial(
                            req=req,
                            action="security.authz.permission_denied",
                            reason=f"Missing required permission: {matched.required_permission}",
                            required_permission=matched.required_permission,
                        )
                        raise forbidden(f"Missing required permission: {matched.required_permission}")

            status, payload = matched.handler(req)
            resp_headers["Content-Type"] = "application/json"
            return Response(status=status, body=payload, headers=resp_headers)

        except ProblemError as err:
            resp_headers["Content-Type"] = PROBLEM_MEDIA_TYPE
            return Response(
                status=err.status,
                body=err.to_problem_dict(instance=req.path, correlation_id=corr_id),
                headers=resp_headers,
            )
        except Exception:
            # Never leak raw stack traces or internal SQL errors (COR-07 / OWASP)
            resp_headers["Content-Type"] = PROBLEM_MEDIA_TYPE
            internal = ProblemError(
                500,
                "Internal Server Error",
                "An unexpected internal error occurred.",
                "https://msudi.local/problems/internal-error",
            )
            return Response(
                status=500,
                body=internal.to_problem_dict(instance=req.path, correlation_id=corr_id),
                headers=resp_headers,
            )
