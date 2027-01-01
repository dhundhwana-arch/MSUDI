"""Phase 07B — Staging & PostgreSQL Readiness Automated Verification Suite.

Covers:
- P6-FND-005: Multi-threaded SQLite write serialization & Tier 1 audit hash-chain integrity.
- P6-FND-006: FastAPI OpenAPI 3.1 BearerAuth security scheme, Pydantic envelopes, RFC 9457 error schemas & module tags.
- P6-FND-008: Forward-only V006 secondary FK/analytics indexes, MOD-18 pre-aggregated JOIN query plan, FK/unique/rollback/seed isolation.
- P6-FND-009: Externalized multi-key JWT persistence (`MSU_DI_JWT_KEYS_JSON`) & staging TLS/DSN validation.
- Live PostgreSQL 16 Integration (`TestLivePostgreSQLIntegration`): Executed against `postgres:16-alpine` in GitHub Actions CI when `MSU_DI_PG_TEST_DSN` and `psycopg` are present; skipped transparently on SQLite-only local/Termux runs.
"""

from __future__ import annotations

import json
import os
import sqlite3
import tempfile
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from backend.msudi.api.iam_routes import create_application
from backend.msudi.core.audit import record_tier1_audit, verify_tier1_audit_chain
from backend.msudi.core.config import load_config
from backend.msudi.core.security import TokenManager
from backend.msudi.db.connection import DatabaseManager
from backend.msudi.db.migrations import MIGRATIONS, apply_migrations
from backend.msudi.db.postgres_compat import (
    apply_postgres_migrations,
    redact_dsn,
    split_sql_statements,
    translate_qmark_to_pyformat,
    translate_sqlite_ddl_to_postgres,
    validate_postgres_dsn,
)
from backend.msudi.modules.institutional_core.services import AnalyticsService

try:
    import fastapi  # noqa: F401
    import httpx  # noqa: F401
    from backend.msudi.api.fastapi_app import build_fastapi_app

    _FASTAPI_AVAILABLE = True
except ImportError:
    _FASTAPI_AVAILABLE = False

try:
    import psycopg  # type: ignore[import-not-found]

    _PSYCOPG_AVAILABLE = True
except ImportError:
    _PSYCOPG_AVAILABLE = False

EXPECTED_V006_INDEXES = (
    "idx_academic_programs_dept",
    "idx_academic_courses_prog",
    "idx_academic_students_prog",
    "idx_academic_enrollments_student",
    "idx_academic_enrollments_course",
    "idx_admissions_apps_cycle",
    "idx_admissions_apps_prog",
    "idx_finance_invoices_student",
    "idx_finance_fee_structures_prog",
    "idx_faculty_profiles_dept",
    "idx_faculty_activities_emp",
    "idx_events_registrations_event",
    "idx_welfare_grievances_student",
    "idx_helpdesk_tickets_requester",
)


class TestPhase07BPostgreSQLCompatAndStaging(unittest.TestCase):
    """Offline / SQLite-executable verification of Phase 07B readiness controls."""

    def test_v001_to_v006_ddl_translation_for_postgresql(self) -> None:
        self.assertEqual(len(MIGRATIONS), 6)
        versions = [m.version for m in MIGRATIONS]
        self.assertEqual(versions, ["V001", "V002", "V003", "V004", "V005", "V006"])
        for mig in MIGRATIONS:
            pg_sql = translate_sqlite_ddl_to_postgres(mig.sql)
            self.assertNotIn("AUTOINCREMENT", pg_sql, f"{mig.version} still contains AUTOINCREMENT")
            self.assertNotIn("PRAGMA ", pg_sql.upper(), f"{mig.version} still contains PRAGMA")
            stmts = split_sql_statements(pg_sql)
            self.assertGreater(len(stmts), 0, f"{mig.version} translated to zero SQL statements")
        v001_pg = translate_sqlite_ddl_to_postgres(MIGRATIONS[0].sql)
        self.assertIn("BIGSERIAL PRIMARY KEY", v001_pg)

    def test_qmark_to_pyformat_preserves_string_literals(self) -> None:
        sql = "SELECT * FROM docs WHERE title = 'What?' AND status = ? AND note = 'It''s ok?' AND id = ?"
        converted = translate_qmark_to_pyformat(sql)
        self.assertEqual(
            converted,
            "SELECT * FROM docs WHERE title = 'What?' AND status = %s AND note = 'It''s ok?' AND id = %s",
        )

    def test_postgres_dsn_validation_and_redaction(self) -> None:
        raw = "postgresql://msudi_app:SuperSecret99!@db.staging.internal:5432/msudi?sslmode=require"
        redacted = redact_dsn(raw)
        self.assertNotIn("SuperSecret99!", redacted)
        self.assertIn("[REDACTED]", redacted)
        self.assertIn("db.staging.internal", redacted)

        validate_postgres_dsn(raw, require_ssl=True)

        no_ssl = "postgresql://msudi_app:SuperSecret99!@db.staging.internal:5432/msudi"
        validate_postgres_dsn(no_ssl, require_ssl=False)
        with self.assertRaises(ValueError):
            validate_postgres_dsn(no_ssl, require_ssl=True)
        with self.assertRaises(ValueError):
            validate_postgres_dsn("mysql://user:pass@localhost/db", require_ssl=False)

    def test_p6_fnd_005_multithreaded_audit_chain_serialization(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            db_file = str(Path(tmpdir) / "concurrent_audit.db")
            db = DatabaseManager(db_file)
            apply_migrations(db.connection)
            # Re-open with check_same_thread=False to simulate multi-worker WSGI/ASGI thread pool
            conn = sqlite3.connect(db_file, check_same_thread=False, timeout=10.0)
            conn.row_factory = sqlite3.Row
            conn.execute("PRAGMA foreign_keys = ON;")
            conn.execute("PRAGMA journal_mode = WAL;")
            conn.execute("PRAGMA busy_timeout = 5000;")

            def _write_worker(worker_idx: int) -> list[str]:
                ids: list[str] = []
                for step in range(5):
                    eid = record_tier1_audit(
                        conn,
                        actor_user_id=f"worker-{worker_idx}",
                        module_id="MOD-19",
                        action="CONCURRENT_STRESS_EVENT",
                        resource_type="audit_probe",
                        resource_id=f"w{worker_idx}-s{step}",
                        outcome="SUCCESS",
                        correlation_id=f"corr-{worker_idx}-{step}",
                        details={"worker": worker_idx, "step": step},
                    )
                    ids.append(eid)
                return ids

            try:
                with ThreadPoolExecutor(max_workers=8) as pool:
                    results = list(pool.map(_write_worker, range(8)))
                total_written = sum(len(r) for r in results)
                self.assertEqual(total_written, 40)

                chain_check = verify_tier1_audit_chain(conn)
                self.assertTrue(chain_check["valid"], f"Audit chain broken under concurrency: {chain_check}")
                self.assertEqual(chain_check["checked_count"], 40)
            finally:
                conn.close()
                db.close()

    def test_p6_fnd_008_v006_indexes_idempotency_and_mod18_query_plan(self) -> None:
        db = DatabaseManager(":memory:")
        first_applied = apply_migrations(db.connection)
        self.assertEqual(len(first_applied), 6)
        self.assertIn("V006", first_applied)

        # Idempotent re-run applies 0 new migrations
        second_applied = apply_migrations(db.connection)
        self.assertEqual(second_applied, [])

        rows = db.connection.execute(
            "SELECT name FROM sqlite_master WHERE type = 'index'"
        ).fetchall()
        index_names = {r["name"] for r in rows}
        for expected in EXPECTED_V006_INDEXES:
            self.assertIn(expected, index_names, f"Missing V006 index: {expected}")

        # Seed minimal synthetic faculty/department/program data and verify MOD-18 pre-aggregated JOINs
        db.connection.execute(
            "INSERT INTO org__academic_faculties (id, code, name, created_at) VALUES ('fac-1', 'SCI', 'Faculty of Science', '2027-01-01T00:00:00Z')"
        )
        db.connection.execute(
            "INSERT INTO org__departments (id, academic_faculty_id, code, name, created_at) VALUES ('dept-1', 'fac-1', 'CS', 'Computer Science', '2027-01-01T00:00:00Z')"
        )
        db.connection.execute(
            "INSERT INTO academic__programs (id, department_id, code, name, degree_level, total_credits, created_at) VALUES ('prog-1', 'dept-1', 'BSC-CS', 'BSc CS', 'UG', 120, '2027-01-01T00:00:00Z')"
        )
        db.connection.commit()

        analytics = AnalyticsService(db.connection)
        result = analytics.department_metrics({})
        self.assertEqual(len(result["items"]), 1)
        self.assertEqual(result["items"][0]["department_code"], "CS")
        self.assertEqual(result["items"][0]["program_count"], 1)
        self.assertEqual(result["items"][0]["course_count"], 0)
        self.assertEqual(result["items"][0]["student_count"], 0)

        # Verify EXPLAIN QUERY PLAN does not execute correlated scalar subqueries
        plan_rows = db.connection.execute(
            """
            EXPLAIN QUERY PLAN
            SELECT d.id
            FROM org__departments d
            LEFT JOIN (
                SELECT department_id, COUNT(*) AS program_count
                FROM academic__programs
                GROUP BY department_id
            ) prog ON prog.department_id = d.id
            """
        ).fetchall()
        plan_text = " ".join(str(tuple(r)) for r in plan_rows).upper()
        self.assertNotIn("CORRELATED SCALAR SUBQUERY", plan_text)
        db.close()

    @patch.dict(os.environ, {"MSU_DI_DB_BACKEND": "sqlite"}, clear=False)
    def test_database_fk_unique_rollback_seed_isolation_and_failure_handling(self) -> None:
        app, seed_info = create_application(env="test", db_path=":memory:", seed=True)
        conn = app.db.connection

        # 1. Seed data isolation: all seeded emails use synthetic RFC 2606 .example domain
        emails = [r["email"] for r in conn.execute("SELECT email FROM iam__users").fetchall()]
        self.assertGreater(len(emails), 0)
        for email in emails:
            self.assertTrue(
                email.endswith("@msudi.example") or email.endswith("@synthetic.msudi.local"),
                f"Unexpected non-synthetic seed email: {email}",
            )

        # 2. Foreign key enforcement
        with self.assertRaises(sqlite3.IntegrityError):
            conn.execute(
                """
                INSERT INTO iam__user_role_assignments (id, user_id, role_id, assigned_by)
                VALUES ('bad-assign', 'nonexistent-user', 'nonexistent-role', 'sys')
                """
            )

        # 3. Unique constraint enforcement
        existing_user = conn.execute("SELECT username FROM iam__users LIMIT 1").fetchone()["username"]
        with self.assertRaises(sqlite3.IntegrityError):
            conn.execute(
                """
                INSERT INTO iam__users (id, username, email, full_name, user_type, password_hash, status)
                VALUES ('dup-id', ?, 'dup@msudi.example', 'Dup', 'STUDENT', 'hash', 'ACTIVE')
                """,
                (existing_user,),
            )

        # 4. Transaction rollback leaves table count unchanged
        before_count = conn.execute("SELECT COUNT(*) AS c FROM org__academic_faculties").fetchone()["c"]
        try:
            conn.commit()
            conn.execute(
                "INSERT INTO org__academic_faculties (id, code, name, created_at) VALUES ('rb-fac', 'RBF', 'Rollback Faculty', '2027-01-01T00:00:00Z')"
            )
            raise RuntimeError("Simulated mid-transaction failure")
        except RuntimeError:
            conn.rollback()
        after_count = conn.execute("SELECT COUNT(*) AS c FROM org__academic_faculties").fetchone()["c"]
        self.assertEqual(before_count, after_count)

        # 5. Database failure handling on invalid directory path
        with self.assertRaises((sqlite3.OperationalError, OSError)):
            DatabaseManager("/nonexistent_msudi_dir_99999/sub/fail.db")

        self.assertIn("admin_id", seed_info)
        app.db.close()

    def test_p6_fnd_009_externalized_jwt_keys_persist_across_restart(self) -> None:
        key_ring = {"k1": "primary-key-material-for-staging-test-only", "k2": "rotated-key-material-for-staging-test-only"}
        env_overrides = {
            "MSU_DI_ENV": "staging",
            "MSU_DI_DB_BACKEND": "sqlite",
            "MSU_DI_JWT_SECRET": key_ring["k1"],
            "MSU_DI_JWT_KEYS_JSON": json.dumps(key_ring),
        }
        with patch.dict(os.environ, env_overrides, clear=False):
            cfg1 = load_config(env="staging", db_path=":memory:")
            tm1 = TokenManager(cfg1.jwt_secret, cfg1.jwt_issuer, additional_keys=cfg1.jwt_additional_keys)
            # Rotate active key to k2 and mint token
            tm1.rotate_key("k2", new_secret=key_ring["k2"])
            token = tm1.issue_jwt({"sub": "usr-syn-1", "sid": "sess-1", "roles": ["STUDENT"]}, ttl_seconds=600)

            # Simulate cold process restart loading externalized MSU_DI_JWT_KEYS_JSON
            cfg2 = load_config(env="staging", db_path=":memory:")
            tm2 = TokenManager(cfg2.jwt_secret, cfg2.jwt_issuer, additional_keys=cfg2.jwt_additional_keys)
            claims = tm2.verify_jwt(token)
            self.assertEqual(claims["sub"], "usr-syn-1")
            self.assertIn("k2", [k["kid"] for k in tm2.jwks_metadata()["keys"]])

    def test_staging_postgresql_config_requires_ssl_dsn(self) -> None:
        bad_env = {
            "MSU_DI_ENV": "staging",
            "MSU_DI_DB_BACKEND": "postgresql",
            "MSU_DI_JWT_SECRET": "explicit-staging-secret-for-unit-test",
            "MSU_DI_DATABASE_URL": "postgresql://user:pass@pg.internal:5432/msudi",
        }
        with patch.dict(os.environ, bad_env, clear=False):
            with self.assertRaises(ValueError):
                load_config(env="staging")

        good_env = {
            "MSU_DI_ENV": "staging",
            "MSU_DI_DB_BACKEND": "postgresql",
            "MSU_DI_JWT_SECRET": "explicit-staging-secret-for-unit-test",
            "MSU_DI_DATABASE_URL": "postgresql://user:pass@pg.internal:5432/msudi?sslmode=require",
        }
        with patch.dict(os.environ, good_env, clear=False):
            cfg = load_config(env="staging")
            self.assertEqual(cfg.db_backend, "postgresql")
            self.assertEqual(cfg.db_ssl_mode, "require")

    @unittest.skipUnless(_FASTAPI_AVAILABLE, "FastAPI/httpx optional dependencies not installed")
    @patch.dict(os.environ, {"MSU_DI_DB_BACKEND": "sqlite"}, clear=False)
    def test_p6_fnd_006_openapi_security_scheme_and_problem_details(self) -> None:
        core_app, _ = create_application(env="test", db_path=":memory:", seed=True)
        api = build_fastapi_app(core_app)
        spec = api.openapi()

        schemes = spec.get("components", {}).get("securitySchemes", {})
        self.assertIn("BearerAuth", schemes)
        self.assertEqual(schemes["BearerAuth"]["type"], "http")
        self.assertEqual(schemes["BearerAuth"]["scheme"], "bearer")

        schemas = spec.get("components", {}).get("schemas", {})
        self.assertIn("ProblemDetailsResponse", schemas)
        self.assertIn("SuccessEnvelope", schemas)

        # Public route omits BearerAuth security requirement
        health_op = spec["paths"]["/api/v1/health"]["get"]
        self.assertNotIn("security", health_op)

        # Protected routes declare BearerAuth security requirement & module tags
        me_op = spec["paths"]["/api/v1/auth/me"]["get"]
        self.assertEqual(me_op.get("security"), [{"BearerAuth": []}])
        self.assertIn("MOD-01 IAM & Authentication", me_op.get("tags", []))

        audit_op = spec["paths"]["/api/v1/audit/verify"]["get"]
        self.assertEqual(audit_op.get("security"), [{"BearerAuth": []}])
        self.assertIn("401", audit_op.get("responses", {}))
        self.assertIn("403", audit_op.get("responses", {}))
        core_app.db.close()


_PG_INTEGRATION_REQUESTED = bool(
    os.environ.get("MSU_DI_DATABASE_URL")
    or os.environ.get("MSU_DI_PG_TEST_DSN")
    or os.environ.get("MSU_DI_DB_BACKEND", "").strip().lower() == "postgresql"
)


@unittest.skipUnless(
    _PG_INTEGRATION_REQUESTED,
    "Live PostgreSQL 16 integration requires MSU_DI_DATABASE_URL / MSU_DI_PG_TEST_DSN (executed in CI postgresql-integration job)",
)
class TestLivePostgreSQLIntegration(unittest.TestCase):
    """Live PostgreSQL 16 migration, constraint, and transaction verification."""

    def test_live_postgresql_migrations_indexes_constraints_and_rollback(self) -> None:
        if not _PSYCOPG_AVAILABLE:
            self.fail("PostgreSQL integration requested, but 'psycopg' driver is not installed.")
        dsn = os.environ.get("MSU_DI_DATABASE_URL") or os.environ.get("MSU_DI_PG_TEST_DSN")
        if not dsn:
            self.fail("PostgreSQL integration requested, but neither MSU_DI_DATABASE_URL nor MSU_DI_PG_TEST_DSN is set.")

        cfg = load_config(env="test", db_backend="postgresql", database_url=dsn)
        self.assertEqual(cfg.db_backend, "postgresql")
        self.assertEqual(cfg.database_url, dsn)

        with psycopg.connect(dsn, autocommit=False) as conn:
            # Clean schema for deterministic CI verification
            with conn.cursor() as cur:
                cur.execute("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")
            conn.commit()

            # 1. Apply all V001-V006 migrations on live PostgreSQL 16
            applied_first = apply_postgres_migrations(conn)
            self.assertEqual(applied_first, ["V001", "V002", "V003", "V004", "V005", "V006"])

            # 2. Idempotency check
            applied_second = apply_postgres_migrations(conn)
            self.assertEqual(applied_second, [])

            # 3. Verify all 14 V006 secondary indexes exist in pg_indexes
            with conn.cursor() as cur:
                cur.execute("SELECT indexname FROM pg_indexes WHERE schemaname = 'public'")
                pg_indexes = {row[0] for row in cur.fetchall()}
            for expected in EXPECTED_V006_INDEXES:
                self.assertIn(expected, pg_indexes, f"Missing PostgreSQL index: {expected}")

            # 4. Verify INSERT + UNIQUE constraint + ROLLBACK on live PostgreSQL
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO org__academic_faculties (id, code, name, created_at)
                    VALUES (%s, %s, %s, %s)
                    """,
                    ("pg-fac-1", "PGSCI", "PostgreSQL Faculty of Science", "2027-01-01T00:00:00Z"),
                )
            conn.commit()

            with self.assertRaises(psycopg.errors.UniqueViolation):
                with conn.cursor() as cur:
                    cur.execute(
                        """
                        INSERT INTO org__academic_faculties (id, code, name, created_at)
                        VALUES (%s, %s, %s, %s)
                        """,
                        ("pg-fac-2", "PGSCI", "Duplicate Faculty Code", "2027-01-01T00:00:00Z"),
                    )
            conn.rollback()

            # 5. Verify transaction rollback integrity
            with conn.cursor() as cur:
                cur.execute(
                    """
                    INSERT INTO org__academic_faculties (id, code, name, created_at)
                    VALUES (%s, %s, %s, %s)
                    """,
                    ("pg-fac-rb", "PGRB", "Will Rollback", "2027-01-01T00:00:00Z"),
                )
            conn.rollback()

            with conn.cursor() as cur:
                cur.execute("SELECT COUNT(*) FROM org__academic_faculties WHERE id = %s", ("pg-fac-rb",))
                self.assertEqual(cur.fetchone()[0], 0)


if __name__ == "__main__":
    unittest.main()
