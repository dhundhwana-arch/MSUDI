"""Environment-aware configuration management for MSU DI (WS-01).

Never hardcodes production secrets. Generates an ephemeral CSPRNG signing key
in dev/test when MSU_DI_JWT_SECRET is unset, and rejects weak/missing secrets
if MSU_DI_ENV is set to staging or production.
"""

from __future__ import annotations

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
    app_version: str = "2.0.0-prototype.2"
    baseline_id: str = "MSU-DI-REQ-BL-2.0.0"


def load_config(
    *,
    env: str | None = None,
    db_path: str | None = None,
    jwt_secret: str | None = None,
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
        # Ephemeral CSPRNG secret for local development / isolated tests
        resolved_secret = secrets.token_urlsafe(48)
    elif len(resolved_secret) < 32:
        raise ValueError("MSU_DI_JWT_SECRET must be at least 32 characters long.")

    default_db = ":memory:" if resolved_env == "test" else str(Path("data") / "msudi_prototype.sqlite3")
    resolved_db = db_path or os.getenv("MSU_DI_DB_PATH", default_db)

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
    )
