"""End-to-End Automated Tests for WS-03 (MOD-01 IAM), WS-04 (REST API), and WS-08 (Audit/Security)."""

from __future__ import annotations

import importlib.util
import unittest

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.errors import PROBLEM_MEDIA_TYPE
from backend.msudi.core.security import compute_totp


class TestMod01IAMAndBackendAPI(unittest.TestCase):
    def setUp(self) -> None:
        self.app, self.seed = create_application(env="test", db_path=":memory:", seed=True)

    def tearDown(self) -> None:
        self.app.db.close()

    def _login_admin(self) -> dict[str, str]:
        step1 = self.app.dispatch(
            "POST",
            "/api/v1/auth/login",
            body={"username": self.seed["admin_username"], "password": self.seed["admin_password"]},
        )
        self.assertEqual(step1.status, 200)
        self.assertTrue(step1.body["data"]["mfa_required"])
        challenge_id = step1.body["data"]["challenge_id"]

        code = compute_totp(self.seed["admin_mfa_secret"])
        step2 = self.app.dispatch(
            "POST",
            "/api/v1/auth/mfa/verify",
            body={"challenge_id": challenge_id, "totp_code": code},
        )
        self.assertEqual(step2.status, 200)
        return step2.body["data"]

    def _login_student(self) -> dict[str, str]:
        resp = self.app.dispatch(
            "POST",
            "/api/v1/auth/login",
            body={"username": self.seed["student_username"], "password": self.seed["student_password"]},
        )
        self.assertEqual(resp.status, 200)
        self.assertFalse(resp.body["data"]["mfa_required"])
        return resp.body["data"]

    def test_health_jwks_and_security_headers(self) -> None:
        health = self.app.dispatch("GET", "/api/v1/health")
        self.assertEqual(health.status, 200)
        self.assertEqual(health.body["data"]["baseline_id"], "MSU-DI-REQ-BL-2.0.0")
        self.assertEqual(health.headers["X-Content-Type-Options"], "nosniff")
        self.assertEqual(health.headers["X-Frame-Options"], "DENY")
        self.assertIn("X-Correlation-ID", health.headers)

        jwks = self.app.dispatch("GET", "/api/v1/auth/jwks")
        self.assertEqual(jwks.status, 200)
        self.assertEqual(jwks.body["keys"][0]["status"], "active")

    def test_student_rbac_denial_returns_rfc9457_problem_json(self) -> None:
        tokens = self._login_student()
        hdrs = {"Authorization": f"Bearer {tokens['access_token']}"}

        me = self.app.dispatch("GET", "/api/v1/auth/me", headers=hdrs)
        self.assertEqual(me.status, 200)
        self.assertEqual(me.body["data"]["prn"], "SYNPRN20270001")

        # Student must NOT be allowed to list all users
        denied = self.app.dispatch("GET", "/api/v1/iam/users", headers=hdrs)
        self.assertEqual(denied.status, 403)
        self.assertEqual(denied.headers["Content-Type"], PROBLEM_MEDIA_TYPE)
        self.assertIn("correlation_id", denied.body)

    def test_refresh_token_rotation_and_reuse_revokes_all_sessions(self) -> None:
        tokens = self._login_student()
        old_refresh = tokens["refresh_token"]

        refreshed = self.app.dispatch("POST", "/api/v1/auth/token/refresh", body={"refresh_token": old_refresh})
        self.assertEqual(refreshed.status, 200)
        new_access = refreshed.body["data"]["access_token"]

        # Reusing rotated refresh token must trigger reuse detection & revoke all sessions
        reused = self.app.dispatch("POST", "/api/v1/auth/token/refresh", body={"refresh_token": old_refresh})
        self.assertEqual(reused.status, 401)
        self.assertEqual(reused.headers["Content-Type"], PROBLEM_MEDIA_TYPE)

        # Even the newly minted session must now be revoked server-side
        me_after = self.app.dispatch("GET", "/api/v1/auth/me", headers={"Authorization": f"Bearer {new_access}"})
        self.assertEqual(me_after.status, 401)

    def test_admin_user_provisioning_pagination_sod_delegation_sa_and_key_rotation(self) -> None:
        admin = self._login_admin()
        hdrs = {"Authorization": f"Bearer {admin['access_token']}"}

        # Provision synthetic staff user
        created = self.app.dispatch(
            "POST",
            "/api/v1/iam/users",
            headers=hdrs,
            body={
                "username": "synth_officer_01",
                "email": "synth.officer01@msudi.example",
                "full_name": "Synthetic Officer One",
                "user_type": "STAFF",
                "employee_code": "SYN-EMP-0002",
                "academic_faculty_id": self.seed["academic_faculty_id"],
                "department_id": self.seed["department_id"],
                "password": "SynthOfficer#2027!",
            },
        )
        self.assertEqual(created.status, 201)
        officer_id = created.body["data"]["id"]

        # Paginated/filtered list
        listed = self.app.dispatch(
            "GET",
            "/api/v1/iam/users",
            headers=hdrs,
            query={"user_type": "STAFF", "page": "1", "page_size": "10", "sort_by": "username", "sort_dir": "asc"},
        )
        self.assertEqual(listed.status, 200)
        self.assertEqual(listed.body["meta"]["total"], 2)

        # Assign FINANCE_OFFICER -> succeeds
        a1 = self.app.dispatch(
            "POST",
            f"/api/v1/iam/users/{officer_id}/assignments",
            headers=hdrs,
            body={"role_code": "FINANCE_OFFICER"},
        )
        self.assertEqual(a1.status, 201)

        # Assign WELFARE_OFFICER to same user -> MUST BE BLOCKED by COR-06 SoD rule (409 Conflict)
        a2 = self.app.dispatch(
            "POST",
            f"/api/v1/iam/users/{officer_id}/assignments",
            headers=hdrs,
            body={"role_code": "WELFARE_OFFICER"},
        )
        self.assertEqual(a2.status, 409)
        self.assertTrue(a2.body.get("sod_rule_violated"))

        # Revoke FINANCE_OFFICER -> succeeds and queues outbox event
        rev = self.app.dispatch(
            "DELETE",
            f"/api/v1/iam/users/{officer_id}/assignments/{a1.body['data']['assignment_id']}",
            headers=hdrs,
        )
        self.assertEqual(rev.status, 200)
        outbox_cnt = self.app.db.connection.execute(
            "SELECT COUNT(*) AS cnt FROM integration__outbox_events WHERE event_type = 'iam.user.role_revoked'"
        ).fetchone()["cnt"]
        self.assertEqual(outbox_cnt, 1)

        # Create time-bound delegation
        deleg = self.app.dispatch(
            "POST",
            "/api/v1/iam/delegations",
            headers=hdrs,
            body={"grantee_user_id": officer_id, "permission_code": "iam:users:read", "reason": "Synthetic audit cover", "ttl_hours": 12},
        )
        self.assertEqual(deleg.status, 201)

        # Register least-privilege service account for SUB-AI-01
        sa = self.app.dispatch(
            "POST",
            "/api/v1/iam/service-accounts",
            headers=hdrs,
            body={"name": "sub-ai-01-reader", "owner_module": "SUB-AI-01", "allowed_permissions": ["iam:users:read"]},
        )
        self.assertEqual(sa.status, 201)
        self.assertIn("api_key_once", sa.body["data"])

        # Rotate signing key (grace window keeps current token valid)
        rot = self.app.dispatch(
            "POST",
            "/api/v1/iam/keys/rotate",
            headers=hdrs,
            body={"new_kid": "kid-2027-02"},
        )
        self.assertEqual(rot.status, 200)
        self.assertEqual(rot.body["data"]["active_kid"], "kid-2027-02")

        # Verify Tier 1 MOD-19 Audit Hash Chain is 100% valid
        verify_ok = self.app.dispatch("GET", "/api/v1/audit/verify", headers=hdrs)
        self.assertEqual(verify_ok.status, 200)
        self.assertTrue(verify_ok.body["data"]["valid"])
        self.assertGreater(verify_ok.body["data"]["checked_count"], 5)

        # Simulate direct DB tampering of an audit row -> chain verifier MUST detect it!
        self.app.db.connection.execute(
            "UPDATE audit__audit_events SET outcome = 'TAMPERED' WHERE seq_no = 1"
        )
        self.app.db.connection.commit()
        verify_bad = self.app.dispatch("GET", "/api/v1/audit/verify", headers=hdrs)
        self.assertEqual(verify_bad.status, 200)
        self.assertFalse(verify_bad.body["data"]["valid"])
        self.assertEqual(verify_bad.body["data"]["broken_at_seq"], 1)

    def test_password_reset_revokes_existing_sessions_and_updates_credentials(self) -> None:
        student = self._login_student()
        req = self.app.dispatch(
            "POST",
            "/api/v1/auth/password/reset-request",
            body={"email": "synth.student01@msudi.example"},
        )
        self.assertEqual(req.status, 202)
        reset_tok = req.body["data"]["_test_reset_token"]

        conf = self.app.dispatch(
            "POST",
            "/api/v1/auth/password/reset-confirm",
            body={"reset_token": reset_tok, "new_password": "NewSynthPassword#2027!"},
        )
        self.assertEqual(conf.status, 200)

        # Old session must now be revoked
        me = self.app.dispatch("GET", "/api/v1/auth/me", headers={"Authorization": f"Bearer {student['access_token']}"})
        self.assertEqual(me.status, 401)

        # Login with new password succeeds
        relogin = self.app.dispatch(
            "POST",
            "/api/v1/auth/login",
            body={"username": "synth_student_01", "password": "NewSynthPassword#2027!"},
        )
        self.assertEqual(relogin.status, 200)

    @unittest.skipUnless(
        importlib.util.find_spec("fastapi") is not None and importlib.util.find_spec("httpx") is not None,
        "Optional FastAPI/httpx adapter test skipped on stdlib-only environments",
    )
    def test_fastapi_openapi_adapter_end_to_end(self) -> None:
        from fastapi.testclient import TestClient
        from backend.msudi.api.fastapi_app import build_fastapi_app

        client = TestClient(build_fastapi_app(self.app))
        r_health = client.get("/api/v1/health")
        self.assertEqual(r_health.status_code, 200)
        self.assertEqual(r_health.json()["data"]["status"], "ok")

        r_openapi = client.get("/openapi.json")
        self.assertEqual(r_openapi.status_code, 200)
        paths = r_openapi.json()["paths"]
        self.assertIn("/api/v1/auth/login", paths)
        self.assertIn("/api/v1/iam/users/{user_id}/assignments", paths)


if __name__ == "__main__":
    unittest.main()
