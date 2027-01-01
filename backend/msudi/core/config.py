"""Environment-aware configuration management for MSU DI (WS-01 + Phase 07B).

Never hardcodes production secrets. Generates an ephemeral CSPRNG signing key
in dev/test when MSU_DI_JWT_SECRET is unset, rejects weak/missing secrets in
staging, and supports PostgreSQL DSN + pool + TLS configuration for staging.
"""

from __future__ import annotations

import json
import os
import secrets
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class AppConfig:
    env: str
    db_path: str
    jwt_secret: str
    jwt_issuer: str
    access_token_ttl_seconds: int
    refresh_token_ttl_seconds: int
    synthetic_data_only: bool
    rate_limit_login_per_min: int
    ai_enabled: bool = True
    ai_provider: str = "synthetic_mock"
    ai_min_confidence: float = 0.15
    ai_chunk_size: int = 400
    ai_chunk_overlap: int = 50
    db_backend: str = "sqlite"
    database_url: str | None = None
    readonly_database_url: str | None = None
    db_pool_min_size: int = 2
    db_pool_max_size: int = 10
    db_ssl_mode: str = "prefer"
    jwt_additional_keys: tuple[tuple[str, str], ...] = ()
    app_version: str = "2.0.0-prototype.3"
    baseline_id: str = "MSU-DI-REQ-BL-2.0.0"


def load_config(
    *,
    env: str | None = None,
    db_path: str | None = None,
    jwt_secret: str | None = None,
    db_backend: str | None = None,
    database_url: str | None = None,
) -> AppConfig:
    resolved_env = (env or os.getenv("MSU_DI_ENV", "development")).strip().lower()
    if resolved_env not in {"development", "test", "staging"}:
        raise ValueError(
            f"Unsupported MSU_DI_ENV '{resolved_env}'. Production launch is out of scope for prototype."
        )

    resolved_secret = jwt_secret or os.getenv("MSU_DI_JWT_SECRET")
    if not resolved_secret:
        if resolved_env == "staging":
            raise RuntimeError("MSU_DI_JWT_SECRET must be set explicitly in staging environments.")
        resolved_secret = secrets.token_urlsafe(48)
    elif len(resolved_secret) < 32:
        raise ValueError("MSU_DI_JWT_SECRET must be at least 32 characters long.")

    resolved_backend = (db_backend or os.getenv("MSU_DI_DB_BACKEND", "sqlite")).strip().lower()
    if resolved_backend not in {"sqlite", "postgresql"}:
        raise ValueError(f"Unsupported MSU_DI_DB_BACKEND '{resolved_backend}'. Expected 'sqlite' or 'postgresql'.")

    resolved_db_url = database_url or os.getenv("MSU_DI_DATABASE_URL")
    resolved_ro_url = os.getenv("MSU_DI_READONLY_DATABASE_URL")
    if resolved_backend == "postgresql":
        if not resolved_db_url:
            raise RuntimeError("MSU_DI_DATABASE_URL must be set when MSU_DI_DB_BACKEND=postgresql.")
        from backend.msudi.db.postgres_compat import validate_postgres_dsn

        validate_postgres_dsn(resolved_db_url, require_ssl=(resolved_env == "staging"))
        if resolved_ro_url:
            validate_postgres_dsn(resolved_ro_url, require_ssl=(resolved_env == "staging"))

    default_db = ":memory:" if resolved_env == "test" else str(Path("data") / "msudi_prototype.sqlite3")
    resolved_db = db_path or os.getenv("MSU_DI_DB_PATH", default_db)

    extra_keys_raw = os.getenv("MSU_DI_JWT_KEYS_JSON", "").strip()
    additional_keys: tuple[tuple[str, str], ...] = ()
    if extra_keys_raw:
        parsed = json.loads(extra_keys_raw)
        if not isinstance(parsed, dict):
            raise ValueError("MSU_DI_JWT_KEYS_JSON must be a JSON object mapping kid -> secret.")
        for kid, sec in parsed.items():
            if not isinstance(sec, str) or len(sec) < 32:
                raise ValueError(f"External JWT key '{kid}' must be at least 32 characters.")
        additional_keys = tuple(sorted((str(k), str(v)) for k, v in parsed.items()))

    ai_enabled = os.getenv("MSU_DI_AI_ENABLED", "true").strip().lower() in {"1", "true", "yes"}
    ai_provider = os.getenv("MSU_DI_AI_PROVIDER", "synthetic_mock").strip().lower()
    ai_min_confidence = float(os.getenv("MSU_DI_AI_MIN_CONFIDENCE", "0.15"))
    ai_chunk_size = int(os.getenv("MSU_DI_AI_CHUNK_SIZE", "400"))
    ai_chunk_overlap = int(os.getenv("MSU_DI_AI_CHUNK_OVERLAP", "50"))

    return AppConfig(
        env=resolved_env,
        db_path=resolved_db,
        jwt_secret=resolved_secret,
        jwt_issuer=os.getenv("MSU_DI_JWT_ISSUER", "https://prototype.msudi.local/auth"),
        access_token_ttl_seconds=int(os.getenv("MSU_DI_ACCESS_TTL", "900")),
        refresh_token_ttl_seconds=int(os.getenv("MSU_DI_REFRESH_TTL", "604800")),
        synthetic_data_only=True,
        rate_limit_login_per_min=int(os.getenv("MSU_DI_LOGIN_RATE_LIMIT", "10")),
        ai_enabled=ai_enabled,
        ai_provider=ai_provider,
        ai_min_confidence=ai_min_confidence,
        ai_chunk_size=ai_chunk_size,
        ai_chunk_overlap=ai_chunk_overlap,
        db_backend=resolved_backend,
        database_url=resolved_db_url,
        readonly_database_url=resolved_ro_url,
        db_pool_min_size=int(os.getenv("MSU_DI_DB_POOL_MIN", "2")),
        db_pool_max_size=int(os.getenv("MSU_DI_DB_POOL_MAX", "10")),
        db_ssl_mode=os.getenv("MSU_DI_DB_SSL_MODE", "require" if resolved_env == "staging" else "prefer"),
        jwt_additional_keys=additional_keys,
    )
