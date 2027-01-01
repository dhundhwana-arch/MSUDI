"""Registration of Health, Tier 1 Audit Verification, and All 20 MOD-01 Endpoints."""

from __future__ import annotations

from typing import Any

from backend.msudi.api.router import MSUDIBackendApp, Request
from backend.msudi.core.audit import verify_tier1_audit_chain
from backend.msudi.core.config import AppConfig, load_config
from backend.msudi.core.security import TokenManager
from backend.msudi.db.connection import DatabaseManager
from backend.msudi.db.migrations import apply_migrations
from backend.msudi.db.seed import seed_synthetic_iam
from backend.msudi.api.academic_core_routes import register_academic_core_routes
from backend.msudi.api.campus_services_routes import register_campus_services_routes
from backend.msudi.api.institutional_core_routes import register_institutional_core_routes
from backend.msudi.api.ai_rag_routes import register_ai_rag_routes
from backend.msudi.modules.iam.service import IAMService


def register_core_and_iam_routes(app: MSUDIBackendApp, iam: IAMService) -> None:
    # Platform Health Check (Public)
    def health(_req: Request) -> tuple[int, dict[str, Any]]:
        return 200, {
            "data": {
                "status": "ok",
                "env": app.config.env,
                "version": app.config.app_version,
                "baseline_id": app.config.baseline_id,
                "synthetic_data_only": app.config.synthetic_data_only,
            }
        }

    app.add_route("GET", "/api/v1/health", health, auth_required=False)

    # MOD-19 Tier 1 Audit Chain Verification (Admin + MFA)
    def audit_verify(_req: Request) -> tuple[int, dict[str, Any]]:
        return 200, {"data": verify_tier1_audit_chain(app.db.connection)}

    app.add_route(
        "GET",
        "/api/v1/audit/verify",
        audit_verify,
        auth_required=True,
        required_permission="audit:events:read",
        require_mfa=True,
    )

    # 01. POST /api/v1/auth/login
    def login(req: Request) -> tuple[int, dict[str, Any]]:
        client_key = req.headers.get("X-Client-ID", "local")
        res = iam.login(
            str(req.body.get("username", "")),
            str(req.body.get("password", "")),
            client_key=client_key,
            correlation_id=req.correlation_id,
        )
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/login", login, auth_required=False)

    # 02. POST /api/v1/auth/mfa/verify
    def mfa_verify(req: Request) -> tuple[int, dict[str, Any]]:
        res = iam.verify_mfa(
            str(req.body.get("challenge_id", "")),
            str(req.body.get("totp_code", "")),
            correlation_id=req.correlation_id,
        )
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/mfa/verify", mfa_verify, auth_required=False)

    # 03. POST /api/v1/auth/token/refresh
    def token_refresh(req: Request) -> tuple[int, dict[str, Any]]:
        res = iam.refresh_session(str(req.body.get("refresh_token", "")), correlation_id=req.correlation_id)
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/token/refresh", token_refresh, auth_required=False)

    # 04. POST /api/v1/auth/logout
    def logout(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.logout(req.principal["sid"], req.principal["sub"], correlation_id=req.correlation_id)
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/logout", logout, auth_required=True)

    # 05. POST /api/v1/auth/logout-all
    def logout_all(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.logout_all(req.principal["sub"], correlation_id=req.correlation_id)
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/logout-all", logout_all, auth_required=True)

    # 06. GET /api/v1/auth/jwks
    def jwks(_req: Request) -> tuple[int, dict[str, Any]]:
        return 200, app.tokens.jwks_metadata()

    app.add_route("GET", "/api/v1/auth/jwks", jwks, auth_required=False)

    # 07. POST /api/v1/auth/password/reset-request
    def pw_reset_req(req: Request) -> tuple[int, dict[str, Any]]:
        res = iam.request_password_reset(str(req.body.get("email", "")), correlation_id=req.correlation_id)
        return 202, {"data": res}

    app.add_route("POST", "/api/v1/auth/password/reset-request", pw_reset_req, auth_required=False)

    # 08. POST /api/v1/auth/password/reset-confirm
    def pw_reset_confirm(req: Request) -> tuple[int, dict[str, Any]]:
        res = iam.confirm_password_reset(
            str(req.body.get("reset_token", "")),
            str(req.body.get("new_password", "")),
            correlation_id=req.correlation_id,
        )
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/auth/password/reset-confirm", pw_reset_confirm, auth_required=False)

    # 09. GET /api/v1/auth/me
    def auth_me(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        return 200, {"data": iam.get_principal_profile(req.principal["sub"])}

    app.add_route("GET", "/api/v1/auth/me", auth_me, auth_required=True)

    # 10. POST /api/v1/iam/users
    def create_user(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        return 201, {"data": iam.create_user(req.body, actor_user_id=req.principal["sub"], correlation_id=req.correlation_id)}

    app.add_route("POST", "/api/v1/iam/users", create_user, required_permission="iam:users:write")

    # 11. GET /api/v1/iam/users ({data, meta} pagination + filtering + sorting)
    def list_users(req: Request) -> tuple[int, dict[str, Any]]:
        page = max(1, int(req.query.get("page", "1")))
        page_size = min(100, max(1, int(req.query.get("page_size", "20"))))
        items, total = iam.repo.list_users(
            status=req.query.get("status"),
            user_type=req.query.get("user_type"),
            sort_by=req.query.get("sort_by", "created_at"),
            sort_dir=req.query.get("sort_dir", "desc"),
            page=page,
            page_size=page_size,
        )
        return 200, {
            "data": items,
            "meta": {"page": page, "page_size": page_size, "total": total},
        }

    app.add_route("GET", "/api/v1/iam/users", list_users, required_permission="iam:users:read")

    # 12. PATCH /api/v1/iam/users/{user_id}/status
    def patch_user_status(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.update_user_status(
            req.path_params["user_id"],
            str(req.body.get("status", "")),
            actor_user_id=req.principal["sub"],
            correlation_id=req.correlation_id,
        )
        return 200, {"data": res}

    app.add_route("PATCH", "/api/v1/iam/users/{user_id}/status", patch_user_status, required_permission="iam:users:admin", require_mfa=True)

    # 13. GET /api/v1/iam/roles
    app.add_route("GET", "/api/v1/iam/roles", lambda _r: (200, {"data": iam.list_roles()}), required_permission="iam:roles:read")

    # 14. POST /api/v1/iam/roles
    def create_role(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        return 201, {"data": iam.create_role(req.body, actor_user_id=req.principal["sub"], correlation_id=req.correlation_id)}

    app.add_route("POST", "/api/v1/iam/roles", create_role, required_permission="iam:roles:write", require_mfa=True)

    # 15. GET /api/v1/iam/permissions
    app.add_route("GET", "/api/v1/iam/permissions", lambda _r: (200, {"data": iam.list_permissions()}), required_permission="iam:roles:read")

    # 16. POST /api/v1/iam/users/{user_id}/assignments
    def assign_role(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.assign_role(
            req.path_params["user_id"],
            str(req.body.get("role_code", "")),
            scope_academic_faculty_id=req.body.get("scope_academic_faculty_id"),
            scope_department_id=req.body.get("scope_department_id"),
            actor_user_id=req.principal["sub"],
            correlation_id=req.correlation_id,
        )
        return 201, {"data": res}

    app.add_route("POST", "/api/v1/iam/users/{user_id}/assignments", assign_role, required_permission="iam:roles:write", require_mfa=True)

    # 17. DELETE /api/v1/iam/users/{user_id}/assignments/{assignment_id}
    def revoke_assignment(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.revoke_assignment(
            req.path_params["user_id"],
            req.path_params["assignment_id"],
            actor_user_id=req.principal["sub"],
            correlation_id=req.correlation_id,
        )
        return 200, {"data": res}

    app.add_route("DELETE", "/api/v1/iam/users/{user_id}/assignments/{assignment_id}", revoke_assignment, required_permission="iam:roles:write", require_mfa=True)

    # 18. POST /api/v1/iam/delegations
    def create_delegation(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        return 201, {"data": iam.create_delegation(req.body, actor_user_id=req.principal["sub"], correlation_id=req.correlation_id)}

    app.add_route("POST", "/api/v1/iam/delegations", create_delegation, required_permission="iam:delegations:write", require_mfa=True)

    # 19. POST /api/v1/iam/service-accounts
    def create_sa(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        return 201, {"data": iam.create_service_account(req.body, actor_user_id=req.principal["sub"], correlation_id=req.correlation_id)}

    app.add_route("POST", "/api/v1/iam/service-accounts", create_sa, required_permission="iam:service_accounts:admin", require_mfa=True)

    # 20. POST /api/v1/iam/keys/rotate
    def rotate_keys(req: Request) -> tuple[int, dict[str, Any]]:
        assert req.principal is not None
        res = iam.rotate_signing_key(str(req.body.get("new_kid", "")), actor_user_id=req.principal["sub"], correlation_id=req.correlation_id)
        return 200, {"data": res}

    app.add_route("POST", "/api/v1/iam/keys/rotate", rotate_keys, required_permission="iam:keys:admin", require_mfa=True)


def create_application(
    *,
    env: str = "test",
    db_path: str = ":memory:",
    seed: bool = True,
) -> tuple[MSUDIBackendApp, dict[str, Any]]:
    """Bootstrap the modular monolith prototype application and return (app, seed_info)."""
    config: AppConfig = load_config(env=env, db_path=db_path)
    db = DatabaseManager(config.db_path)
    apply_migrations(db.connection)
    seed_info = seed_synthetic_iam(db.connection) if seed else {}
    tokens = TokenManager(config.jwt_secret, config.jwt_issuer, additional_keys=config.jwt_additional_keys)
    app = MSUDIBackendApp(config=config, db=db, tokens=tokens)
    iam = IAMService(db.connection, config, tokens)
    register_core_and_iam_routes(app, iam)
    register_academic_core_routes(app)
    register_campus_services_routes(app)
    register_institutional_core_routes(app)
    register_ai_rag_routes(app)
    return app, seed_info
