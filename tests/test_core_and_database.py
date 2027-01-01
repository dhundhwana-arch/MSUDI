"""Automated Tests for WS-01 Core Architecture & WS-02 Database Engineering."""

from __future__ import annotations

import sqlite3
import tempfile
import unittest
from pathlib import Path

from backend.msudi.core.config import load_config
from backend.msudi.core.ids import generate_opaque_token, generate_uuidv7, is_valid_uuidv7
from backend.msudi.db.backup import backup_sqlite_database, restore_sqlite_database
from backend.msudi.db.connection import DatabaseManager
from backend.msudi.db.migrations import MIGRATIONS, apply_migrations
from backend.msudi.db.registry import ALL_CANONICAL_SCHEMAS, CANONICAL_SCHEMA_REGISTRY, physical_table_name
from backend.msudi.db.seed import seed_synthetic_iam


class TestCoreAndDatabase(unittest.TestCase):
    def test_uuidv7_validity_and_monotonic_ordering(self) -> None:
        ids = [generate_uuidv7() for _ in range(200)]
        self.assertEqual(len(ids), len(set(ids)))
        for item in ids:
            self.assertTrue(is_valid_uuidv7(item), f"Invalid UUIDv7: {item}")
        self.assertEqual(ids, sorted(ids), "UUIDv7 identifiers must be monotonically ordered")

    def test_opaque_token_minimum_entropy(self) -> None:
        tok = generate_opaque_token(32)
        self.assertGreaterEqual(len(tok), 40)
        with self.assertRaises(ValueError):
            generate_opaque_token(16)

    def test_canonical_schema_registry_covers_all_20_modules_and_sub_ai_01(self) -> None:
        self.assertEqual(len(CANONICAL_SCHEMA_REGISTRY), 21)
        self.assertEqual(len(ALL_CANONICAL_SCHEMAS), 22)  # MOD-19 owns security + audit
        self.assertEqual(physical_table_name("iam", "users", dialect="sqlite"), "iam__users")
        self.assertEqual(physical_table_name("iam", "users", dialect="postgresql"), "iam.users")
        with self.assertRaises(ValueError):
            physical_table_name("unknown_schema", "users")

    def test_config_rejects_missing_staging_secret_and_production_env(self) -> None:
        dev_cfg = load_config(env="development", db_path=":memory:")
        self.assertTrue(dev_cfg.synthetic_data_only)
        with self.assertRaises(RuntimeError):
            load_config(env="staging", db_path=":memory:")
        with self.assertRaises(ValueError):
            load_config(env="production", db_path=":memory:")

    def test_migrations_idempotency_foreign_keys_and_synthetic_seed(self) -> None:
        db = DatabaseManager(":memory:")
        try:
            first = apply_migrations(db.connection)
            second = apply_migrations(db.connection)
            self.assertEqual(first, [m.version for m in MIGRATIONS])
            self.assertEqual(second, [])

            # Foreign keys must be enforced
            with self.assertRaises(sqlite3.IntegrityError):
                db.connection.execute(
                    "INSERT INTO iam__sessions (id, user_id, refresh_token_hash, issued_at, expires_at) VALUES (?, ?, ?, ?, ?)",
                    (generate_uuidv7(), generate_uuidv7(), "fakehash", "2027-01-01T00:00:00Z", "2027-01-02T00:00:00Z"),
                )

            seed_a = seed_synthetic_iam(db.connection)
            seed_b = seed_synthetic_iam(db.connection)
            self.assertEqual(seed_a["admin_id"], seed_b["admin_id"])
            self.assertTrue(is_valid_uuidv7(seed_a["admin_id"]))
            self.assertTrue(is_valid_uuidv7(seed_a["student_id"]))
        finally:
            db.close()

    def test_online_backup_checksum_and_restore_roundtrip(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            src_path = Path(tmp) / "source.sqlite3"
            bak_path = Path(tmp) / "backup.sqlite3"
            rst_path = Path(tmp) / "restored.sqlite3"

            db = DatabaseManager(str(src_path))
            try:
                apply_migrations(db.connection)
                seed_synthetic_iam(db.connection)
                meta = backup_sqlite_database(db.connection, bak_path)
                self.assertGreater(meta["size_bytes"], 0)
                self.assertEqual(len(meta["sha256"]), 64)

                # Tampered checksum must fail
                with self.assertRaises(ValueError):
                    restore_sqlite_database(bak_path, rst_path, expected_sha256="0" * 64)

                res = restore_sqlite_database(bak_path, rst_path, expected_sha256=meta["sha256"])
                self.assertEqual(res["integrity_check"], "ok")

                # Verify restored DB actually contains seeded synthetic admin
                rst_db = DatabaseManager(str(rst_path))
                try:
                    row = rst_db.connection.execute(
                        "SELECT username FROM iam__users WHERE username = 'synth_admin'"
                    ).fetchone()
                    self.assertIsNotNone(row)
                finally:
                    rst_db.close()
            finally:
                db.close()


if __name__ == "__main__":
    unittest.main()
