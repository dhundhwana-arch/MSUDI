"""Comprehensive Automated Tests for Batch 04: MOD-17 through MOD-20.

Covers:
- Global route collision & API namespace checks across MOD-01..MOD-20
- MOD-17 governance workflows, FSM validation, SoD enforcement, and Tier 2 history
- MOD-18 analytics aggregation, k>=5 anonymity suppression, synthetic disclaimers, and access restrictions
- MOD-19 Tier 1 audit recording, sensitive-data exclusion, COR-06 boundaries, retention, DPDP privacy, and posture
- MOD-20 mock-only integration registry, API versioning, failure normalization, safe logs, and outbox inspection
- SQLite database constraints (CHECK / FK)
"""

from __future__ import annotations

import json
import sqlite3
import unittest

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.ids import generate_uuidv7
from backend.msudi.core.security import compute_totp


class TestBatch04InstitutionalCore(unittest.TestCase):
    def setUp(self) -> None:
        self.app, self.seed = create_application(env="test", db_path=":memory:", seed=True)
        self.admin_token = self._login_mfa(
            self.seed["admin_username"], self.seed["admin_password"], self.seed["admin_mfa_secret"]
        )
        self.student_token = self._login_simple(self.seed["student_username"], self.seed["student_password"])

    def tearDown(self) -> None:
        self.app.db.close()

    def _login_simple(self, username: str, password: str) -> str:
        res = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": username, "password": password})
        self.assertEqual(res.status, 200)
        return res.body["data"]["access_token"]

    def _login_mfa(self, username: str, password: str, secret: str) -> str:
        step1 = self.app.dispatch("POST", "/api/v1/auth/login", body={"username": username, "password": password})
        self.assertEqual(step1.status, 200)
        cid = step1.body["data"]["challenge_id"]
        step2 = self.app.dispatch(
            "POST", "/api/v1/auth/mfa/verify", body={"challenge_id": cid, "totp_code": compute_totp(secret)}
        )
        self.assertEqual(step2.status, 200)
        return step2.body["data"]["access_token"]

    def _auth(self, token: str) -> dict[str, str]:
        return {"Authorization": f"Bearer {token}"}

    def _create_second_mfa_admin(self) -> tuple[str, str]:
        """Provision a second distinct MFA-enabled SYS_ADMIN for SoD approval tests."""
        created = self.app.dispatch(
            "POST",
            "/api/v1/iam/users",
            headers=self._auth(self.admin_token),
            body={
                "username": "synth_approver_02",
                "email": "synth.approver02@msudi.example",
                "full_name": "Synthetic Governance Approver",
                "user_type": "STAFF",
                "password": "SynthApprover#2027!",
                "mfa_enabled": True,
            },
        )
        self.assertEqual(created.status, 201)
        uid = created.body["data"]["id"]
        row = self.app.db.connection.execute("SELECT mfa_secret FROM iam__users WHERE id = ?", (uid,)).fetchone()
        mfa_secret = row["mfa_secret"]
        assign = self.app.dispatch(
            "POST",
            f"/api/v1/iam/users/{uid}/assignments",
            headers=self._auth(self.admin_token),
            body={"role_code": "SYS_ADMIN"},
        )
        self.assertEqual(assign.status, 201)
        token = self._login_mfa("synth_approver_02", "SynthApprover#2027!", mfa_secret)
        return uid, token

    def test_01_zero_route_collisions_across_all_20_modules(self) -> None:
        seen: set[tuple[str, str]] = set()
        for entry in self.app.routes:
            key = (entry.method, entry.template)
            self.assertNotIn(key, seen, f"Duplicate route detected: {key}")
            seen.add(key)
        # Verify all 4 Batch 04 namespaces are registered
        templates = {e.template for e in self.app.routes}
        self.assertIn("/api/v1/governance/bodies", templates)
        self.assertIn("/api/v1/analytics/overview", templates)
        self.assertIn("/api/v1/security/audit-events/search", templates)
        self.assertIn("/api/v1/integration/connectors", templates)
        self.assertGreaterEqual(len(seen), 85)

    def test_02_mod17_governance_workflows_sod_and_history(self) -> None:
        # Unauthorized student blocked
        denied = self.app.dispatch(
            "POST",
            "/api/v1/governance/bodies",
            headers=self._auth(self.student_token),
            body={"code": "SYN-SEN", "name": "Synthetic Senate", "body_type": "SENATE"},
        )
        self.assertEqual(denied.status, 403)

        # Create parent & child governance bodies
        senate = self.app.dispatch(
            "POST",
            "/api/v1/governance/bodies",
            headers=self._auth(self.admin_token),
            body={"code": "SYN-SENATE", "name": "Synthetic Academic Senate", "body_type": "SENATE"},
        )
        self.assertEqual(senate.status, 201)
        senate_id = senate.body["data"]["id"]

        comm = self.app.dispatch(
            "POST",
            "/api/v1/governance/bodies",
            headers=self._auth(self.admin_token),
            body={
                "code": "SYN-AC-COM",
                "name": "Synthetic Curriculum Committee",
                "body_type": "COMMITTEE",
                "parent_body_id": senate_id,
            },
        )
        self.assertEqual(comm.status, 201)

        # Draft policy
        pol = self.app.dispatch(
            "POST",
            "/api/v1/governance/policies",
            headers=self._auth(self.admin_token),
            body={
                "policy_code": "POL-SYN-2027-01",
                "title": "Synthetic Academic Integrity Policy",
                "category": "ACADEMIC",
                "owner_body_id": senate_id,
                "content_summary": "Synthetic policy text for prototype workflow validation.",
            },
        )
        self.assertEqual(pol.status, 201)
        pol_id = pol.body["data"]["id"]

        # Invalid transition DRAFT -> PUBLISHED blocked
        bad_tr = self.app.dispatch(
            "POST",
            f"/api/v1/governance/policies/{pol_id}/transition",
            headers=self._auth(self.admin_token),
            body={"target_status": "PUBLISHED"},
        )
        self.assertEqual(bad_tr.status, 400)

        # Move DRAFT -> IN_REVIEW
        in_rev = self.app.dispatch(
            "POST",
            f"/api/v1/governance/policies/{pol_id}/transition",
            headers=self._auth(self.admin_token),
            body={"target_status": "IN_REVIEW", "note": "Submitted for senate review"},
        )
        self.assertEqual(in_rev.status, 200)

        # SoD: Creator cannot self-approve -> 409
        self_app = self.app.dispatch(
            "POST",
            f"/api/v1/governance/policies/{pol_id}/transition",
            headers=self._auth(self.admin_token),
            body={"target_status": "APPROVED"},
        )
        self.assertEqual(self_app.status, 409)

        # Distinct MFA approver approves & publishes
        _, approver_token = self._create_second_mfa_admin()
        approved = self.app.dispatch(
            "POST",
            f"/api/v1/governance/policies/{pol_id}/transition",
            headers=self._auth(approver_token),
            body={"target_status": "APPROVED", "note": "Approved by second governance officer"},
        )
        self.assertEqual(approved.status, 200)

        published = self.app.dispatch(
            "POST",
            f"/api/v1/governance/policies/{pol_id}/transition",
            headers=self._auth(approver_token),
            body={"target_status": "PUBLISHED", "note": "Published to institutional registry"},
        )
        self.assertEqual(published.status, 200)

        # Decision workflow + SoD
        dec = self.app.dispatch(
            "POST",
            "/api/v1/governance/decisions",
            headers=self._auth(self.admin_token),
            body={
                "decision_no": "RES-SYN-2027-01",
                "body_id": senate_id,
                "policy_id": pol_id,
                "title": "Adopt Synthetic Academic Calendar",
                "decision_type": "RESOLUTION",
                "rationale": "Prototype governance resolution test.",
            },
        )
        self.assertEqual(dec.status, 201)
        dec_id = dec.body["data"]["id"]

        self.assertEqual(
            self.app.dispatch(
                "POST",
                f"/api/v1/governance/decisions/{dec_id}/transition",
                headers=self._auth(approver_token),
                body={"target_status": "UNDER_REVIEW"},
            ).status,
            200,
        )
        # Proposer cannot self-approve decision
        self.assertEqual(
            self.app.dispatch(
                "POST",
                f"/api/v1/governance/decisions/{dec_id}/transition",
                headers=self._auth(self.admin_token),
                body={"target_status": "APPROVED"},
            ).status,
            409,
        )
        # Distinct approver approves -> implements
        self.assertEqual(
            self.app.dispatch(
                "POST",
                f"/api/v1/governance/decisions/{dec_id}/transition",
                headers=self._auth(approver_token),
                body={"target_status": "APPROVED"},
            ).status,
            200,
        )
        self.assertEqual(
            self.app.dispatch(
                "POST",
                f"/api/v1/governance/decisions/{dec_id}/transition",
                headers=self._auth(approver_token),
                body={"target_status": "IMPLEMENTED"},
            ).status,
            200,
        )

        # Traceable Tier 2 history
        hist = self.app.dispatch(
            "GET",
            "/api/v1/governance/history",
            headers=self._auth(self.admin_token),
            query={"entity_type": "POLICY", "entity_id": pol_id},
        )
        self.assertEqual(hist.status, 200)
        statuses = [h["to_status"] for h in hist.body["data"]["items"]]
        self.assertEqual(statuses, ["DRAFT", "IN_REVIEW", "APPROVED", "PUBLISHED"])

    def test_03_mod18_analytics_k_anonymity_and_access_control(self) -> None:
        # Student denied analytics access
        self.assertEqual(
            self.app.dispatch("GET", "/api/v1/analytics/overview", headers=self._auth(self.student_token)).status,
            403,
        )

        # Create 1 Academic Faculty + 2 Departments (Small: 2 students -> suppressed; Large: 5 students -> visible)
        fac = self.app.dispatch(
            "POST",
            "/api/v1/departments/academic-faculties",
            headers=self._auth(self.admin_token),
            body={"code": "SYN-SCI", "name": "Synthetic Faculty of Science"},
        )
        self.assertEqual(fac.status, 201)
        fac_id = fac.body["data"]["id"]

        d_small = self.app.dispatch(
            "POST",
            "/api/v1/departments",
            headers=self._auth(self.admin_token),
            body={"academic_faculty_id": fac_id, "code": "SYN-SMALL", "name": "Small Synthetic Dept"},
        ).body["data"]["id"]
        d_large = self.app.dispatch(
            "POST",
            "/api/v1/departments",
            headers=self._auth(self.admin_token),
            body={"academic_faculty_id": fac_id, "code": "SYN-LARGE", "name": "Large Synthetic Dept"},
        ).body["data"]["id"]

        p_small = self.app.dispatch(
            "POST",
            "/api/v1/academics/programs",
            headers=self._auth(self.admin_token),
            body={"department_id": d_small, "code": "BSC-SM", "name": "BSc Small", "degree_level": "UG", "duration_semesters": 6, "total_credits": 120},
        ).body["data"]["id"]
        p_large = self.app.dispatch(
            "POST",
            "/api/v1/academics/programs",
            headers=self._auth(self.admin_token),
            body={"department_id": d_large, "code": "BSC-LG", "name": "BSc Large", "degree_level": "UG", "duration_semesters": 6, "total_credits": 120},
        ).body["data"]["id"]

        for i in range(2):
            r = self.app.dispatch(
                "POST",
                "/api/v1/academics/students",
                headers=self._auth(self.admin_token),
                body={
                    "user_id": generate_uuidv7(),
                    "prn": f"SYNSM2027000{i}",
                    "program_id": p_small,
                    "academic_faculty_id": fac_id,
                    "department_id": d_small,
                    "admission_year": 2027,
                },
            )
            self.assertEqual(r.status, 201)
        for i in range(5):
            r = self.app.dispatch(
                "POST",
                "/api/v1/academics/students",
                headers=self._auth(self.admin_token),
                body={
                    "user_id": generate_uuidv7(),
                    "prn": f"SYNLG2027000{i}",
                    "program_id": p_large,
                    "academic_faculty_id": fac_id,
                    "department_id": d_large,
                    "admission_year": 2027,
                },
            )
            self.assertEqual(r.status, 201)

        depts = self.app.dispatch(
            "GET",
            "/api/v1/analytics/departments",
            headers=self._auth(self.admin_token),
            query={"page": "1", "page_size": "10"},
        )
        self.assertEqual(depts.status, 200)
        self.assertTrue(depts.body["data"]["synthetic_data_only"])
        self.assertIn("NOT official", depts.body["data"]["disclaimer"])
        by_code = {item["department_code"]: item for item in depts.body["data"]["items"]}
        self.assertTrue(by_code["SYN-SMALL"]["suppressed"])
        self.assertIsNone(by_code["SYN-SMALL"]["student_count"])
        self.assertFalse(by_code["SYN-LARGE"]["suppressed"])
        self.assertEqual(by_code["SYN-LARGE"]["student_count"], 5)

        # Ensure zero PII leaks in overview/summary/report JSON
        rep = self.app.dispatch(
            "POST",
            "/api/v1/analytics/reports",
            headers=self._auth(self.admin_token),
            body={"report_type": "INSTITUTIONAL_OVERVIEW"},
        )
        self.assertEqual(rep.status, 201)
        rep_str = json.dumps(rep.body)
        self.assertNotIn("SYNSM20270000", rep_str)
        self.assertNotIn("synth.student01@msudi.example", rep_str)

        summary = self.app.dispatch("GET", "/api/v1/analytics/academic-summary", headers=self._auth(self.admin_token))
        self.assertEqual(summary.status, 200)
        self.assertEqual(summary.body["data"]["metrics"]["programs_total"], 2)
        listed = self.app.dispatch("GET", "/api/v1/analytics/reports", headers=self._auth(self.admin_token))
        self.assertEqual(listed.status, 200)
        self.assertEqual(listed.body["data"]["pagination"]["total"], 1)

    def test_04_mod19_security_audit_redaction_cor06_and_privacy(self) -> None:
        # Student cannot read audit logs
        denied = self.app.dispatch(
            "GET", "/api/v1/security/audit-events/search", headers=self._auth(self.student_token)
        )
        self.assertEqual(denied.status, 403)

        # COR-06 boundary: domain ledger actions rejected in Tier 1 audit endpoint
        bad_cor06 = self.app.dispatch(
            "POST",
            "/api/v1/security/audit-events",
            headers=self._auth(self.admin_token),
            body={
                "module_id": "MOD-05",
                "action": "finance.ledger.post",
                "resource_type": "ledger_entry",
                "outcome": "SUCCESS",
            },
        )
        self.assertEqual(bad_cor06.status, 400)

        # Sensitive data redaction test: password, token, api_key must be scrubbed to [REDACTED]
        rec = self.app.dispatch(
            "POST",
            "/api/v1/security/audit-events",
            headers=self._auth(self.admin_token),
            body={
                "module_id": "MOD-19",
                "action": "security.policy.checked",
                "resource_type": "security_config",
                "outcome": "WARNING",
                "severity": "HIGH",
                "details": {
                    "note": "synthetic security check",
                    "password": "SUPER_SECRET_PASSWORD_123",
                    "raw_token": "eyJhbGciOiJIUzI1NiJ9.secret",
                    "nested": {"api_key": "sk-synthetic-999"},
                },
            },
        )
        self.assertEqual(rec.status, 201)

        # Verify raw secrets never exist in audit__audit_events
        search = self.app.dispatch(
            "GET",
            "/api/v1/security/audit-events/search",
            headers=self._auth(self.admin_token),
            query={"action": "security.policy.checked"},
        )
        self.assertEqual(search.status, 200)
        evt = search.body["data"]["items"][0]
        self.assertEqual(evt["details"]["password"], "[REDACTED]")
        self.assertEqual(evt["details"]["raw_token"], "[REDACTED]")
        self.assertEqual(evt["details"]["nested"]["api_key"], "[REDACTED]")
        self.assertNotIn("SUPER_SECRET_PASSWORD_123", json.dumps(evt))

        # Verify authorization denials were automatically recorded
        denials = self.app.dispatch(
            "GET",
            "/api/v1/security/audit-events/search",
            headers=self._auth(self.admin_token),
            query={"outcome": "DENIED"},
        )
        self.assertEqual(denials.status, 200)
        self.assertGreaterEqual(denials.body["data"]["pagination"]["total"], 1)

        # Retention policies & non-destructive preservation
        ret = self.app.dispatch(
            "POST",
            "/api/v1/security/retention-policies",
            headers=self._auth(self.admin_token),
            body={
                "category_code": "AUTH_SECURITY_LOGS",
                "severity": "HIGH",
                "retention_days": 365,
                "description": "Minimum 1-year retention for security authentication events.",
            },
        )
        self.assertEqual(ret.status, 201)
        ret_list = self.app.dispatch("GET", "/api/v1/security/retention-policies", headers=self._auth(self.admin_token))
        self.assertEqual(ret_list.status, 200)
        self.assertTrue(ret_list.body["data"]["audit_retention_evaluation"]["append_only_hash_chain_preserved"])

        # DPDP self-service privacy request: student creates own, blocked for other user, admin completes
        prv_other = self.app.dispatch(
            "POST",
            "/api/v1/security/privacy-requests",
            headers=self._auth(self.student_token),
            body={
                "subject_user_id": self.seed["admin_id"],
                "request_type": "ACCESS_EXPORT",
                "purpose": "Unauthorized cross-user export attempt",
            },
        )
        self.assertEqual(prv_other.status, 403)

        prv = self.app.dispatch(
            "POST",
            "/api/v1/security/privacy-requests",
            headers=self._auth(self.student_token),
            body={"request_type": "CONSENT_GRANT", "purpose": "Synthetic academic portal consent"},
        )
        self.assertEqual(prv.status, 201)
        prv_id = prv.body["data"]["id"]

        upd = self.app.dispatch(
            "POST",
            f"/api/v1/security/privacy-requests/{prv_id}/status",
            headers=self._auth(self.admin_token),
            body={"status": "COMPLETED", "notes": "Recorded synthetic consent"},
        )
        self.assertEqual(upd.status, 200)

        # Posture check & Tier 1 hash chain integrity
        posture = self.app.dispatch("GET", "/api/v1/security/posture", headers=self._auth(self.admin_token))
        self.assertEqual(posture.status, 200)
        self.assertEqual(posture.body["data"]["prototype_security_posture"], "OK")
        self.assertTrue(posture.body["data"]["checks"]["tier1_audit_chain_valid"])

        verify = self.app.dispatch("GET", "/api/v1/audit/verify", headers=self._auth(self.admin_token))
        self.assertEqual(verify.status, 200)
        self.assertTrue(verify.body["data"]["valid"])

    def test_05_mod20_integration_registry_versioning_failures_and_constraints(self) -> None:
        # Real university / production domain strictly blocked
        live_attempt = self.app.dispatch(
            "POST",
            "/api/v1/integration/connectors",
            headers=self._auth(self.admin_token),
            body={
                "connector_code": "LIVE-MSU",
                "name": "Real MSU Endpoint",
                "adapter_type": "MOCK_EXTERNAL",
                "base_endpoint": "https://api.msubaroda.ac.in/v1",
                "owner_module": "MOD-20",
            },
        )
        self.assertEqual(live_attempt.status, 403)

        # Register mock-only connector
        conn = self.app.dispatch(
            "POST",
            "/api/v1/integration/connectors",
            headers=self._auth(self.admin_token),
            body={
                "connector_code": "MOCK-DIGILOCKER",
                "name": "Synthetic Academic Credential Adapter",
                "adapter_type": "MOCK_EXTERNAL",
                "api_version": "v1",
                "base_endpoint": "mock://digilocker.msudi.example/v1",
                "owner_module": "MOD-04",
            },
        )
        self.assertEqual(conn.status, 201)
        cid = conn.body["data"]["id"]

        # Cannot invoke while REGISTERED -> 409
        blocked = self.app.dispatch(
            "POST",
            f"/api/v1/integration/connectors/{cid}/invoke-mock",
            headers=self._auth(self.admin_token),
            body={"operation": "verify_synthetic_credential"},
        )
        self.assertEqual(blocked.status, 409)

        # Activate connector -> invoke success -> missing operation (400) -> simulated upstream failure (502)
        self.assertEqual(
            self.app.dispatch(
                "POST",
                f"/api/v1/integration/connectors/{cid}/status",
                headers=self._auth(self.admin_token),
                body={"status": "ACTIVE"},
            ).status,
            200,
        )
        ok_call = self.app.dispatch(
            "POST",
            f"/api/v1/integration/connectors/{cid}/invoke-mock",
            headers=self._auth(self.admin_token),
            body={"operation": "verify_synthetic_credential"},
        )
        self.assertEqual(ok_call.status, 200)
        self.assertFalse(ok_call.body["data"]["external_network_called"])

        val_err = self.app.dispatch(
            "POST",
            f"/api/v1/integration/connectors/{cid}/invoke-mock",
            headers=self._auth(self.admin_token),
            body={},
        )
        self.assertEqual(val_err.status, 400)

        sim_fail = self.app.dispatch(
            "POST",
            f"/api/v1/integration/connectors/{cid}/invoke-mock",
            headers=self._auth(self.admin_token),
            body={"operation": "verify_synthetic_credential", "simulate_failure": True},
        )
        self.assertEqual(sim_fail.status, 502)
        self.assertEqual(sim_fail.headers.get("Content-Type"), "application/problem+json")

        # API versioning lifecycle
        bad_dep = self.app.dispatch(
            "POST",
            "/api/v1/integration/versions",
            headers=self._auth(self.admin_token),
            body={"api_version": "v0", "status": "DEPRECATED"},
        )
        self.assertEqual(bad_dep.status, 400)

        ok_dep = self.app.dispatch(
            "POST",
            "/api/v1/integration/versions",
            headers=self._auth(self.admin_token),
            body={"api_version": "v0", "status": "DEPRECATED", "sunset_date": "2027-12-31"},
        )
        self.assertEqual(ok_dep.status, 201)

        versions = self.app.dispatch("GET", "/api/v1/integration/versions", headers=self._auth(self.admin_token))
        self.assertEqual(versions.status, 200)
        ver_names = {v["api_version"] for v in versions.body["data"]["items"]}
        self.assertIn("v1", ver_names)
        self.assertIn("v0", ver_names)

        # Health, ownership matrix, and safe request logs
        health = self.app.dispatch("GET", "/api/v1/integration/health/ready", headers=self._auth(self.admin_token))
        self.assertEqual(health.status, 200)
        self.assertTrue(health.body["data"]["mock_only_mode"])

        matrix = self.app.dispatch("GET", "/api/v1/integration/ownership-matrix", headers=self._auth(self.admin_token))
        self.assertEqual(matrix.status, 200)
        self.assertEqual(matrix.body["data"]["total_registered_modules"], 21)

        logs = self.app.dispatch(
            "GET",
            "/api/v1/integration/request-logs",
            headers=self._auth(self.admin_token),
            query={"connector_id": cid},
        )
        self.assertEqual(logs.status, 200)
        self.assertEqual(logs.body["data"]["pagination"]["total"], 4)

        # DB-level CHECK constraint guards: is_mock_only=0 and k_anonymity_threshold<5 must fail
        with self.assertRaises(sqlite3.IntegrityError):
            self.app.db.connection.execute(
                """
                INSERT INTO integration__connectors (
                    id, connector_code, name, adapter_type, api_version, base_endpoint,
                    status, is_mock_only, owner_module, created_by, created_at, updated_at
                ) VALUES (?, 'BAD-LIVE', 'Bad', 'MOCK_EXTERNAL', 'v1', 'mock://x', 'REGISTERED', 0, 'MOD-20', 'u', '2027-01-01', '2027-01-01')
                """,
                (generate_uuidv7(),),
            )
        with self.assertRaises(sqlite3.IntegrityError):
            self.app.db.connection.execute(
                """
                INSERT INTO analytics__report_runs (
                    id, report_type, requested_by, k_anonymity_threshold,
                    synthetic_data_disclaimer, summary_json, generated_at
                ) VALUES (?, 'INSTITUTIONAL_OVERVIEW', 'u', 2, 'synth', '{}', '2027-01-01')
                """,
                (generate_uuidv7(),),
            )


if __name__ == "__main__":
    unittest.main()
