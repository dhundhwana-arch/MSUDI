"""Canonical Identifier Standard for MSU DI (COR-05 / AUD-FND-007).

Implements IETF RFC 9562 UUIDv7 as the single immutable surrogate primary-key
standard across all 20 modules and SUB-AI-01, with monotonic sub-millisecond
sequencing to prevent B-tree page splits and preserve strict ordering.

Security Boundary: UUIDv7 MUST NEVER be used for bearer/refresh/reset tokens
or API keys. Use `generate_opaque_token()` (256-bit+ CSPRNG) for all secrets.
"""

from __future__ import annotations

import secrets
import threading
import time
import uuid

_LOCK = threading.Lock()
_LAST_MS = 0
_LAST_RAND_A = 0


def generate_uuidv7() -> str:
    """Return a canonical lowercase RFC 9562 UUIDv7 string."""
    global _LAST_MS, _LAST_RAND_A

    with _LOCK:
        now_ms = time.time_ns() // 1_000_000
        if now_ms > _LAST_MS:
            _LAST_MS = now_ms
            _LAST_RAND_A = secrets.randbits(12)
        else:
            _LAST_RAND_A += 1
            if _LAST_RAND_A >= 0x1000:
                _LAST_MS += 1
                _LAST_RAND_A = 0
            now_ms = _LAST_MS

        rand_a = _LAST_RAND_A
        rand_b = secrets.randbits(62)

    # 48-bit timestamp | 4-bit version (0111 = 7) | 12-bit rand_a | 2-bit variant (10) | 62-bit rand_b
    value = (
        ((now_ms & 0xFFFFFFFFFFFF) << 80)
        | (0x7 << 76)
        | ((rand_a & 0xFFF) << 64)
        | (0x2 << 62)
        | (rand_b & 0x3FFFFFFFFFFFFFFF)
    )
    return str(uuid.UUID(int=value))


def is_valid_uuidv7(raw: str) -> bool:
    """Validate that `raw` is a syntactically valid RFC 9562 UUIDv7 string."""
    try:
        parsed = uuid.UUID(raw)
    except (ValueError, TypeError, AttributeError):
        return False
    return parsed.version == 7 and parsed.variant == uuid.RFC_4122


def generate_opaque_token(nbytes: int = 32) -> str:
    """Generate a CSPRNG opaque URL-safe secret token (>= 256 bits by default)."""
    if nbytes < 32:
        raise ValueError("Opaque security tokens require at least 32 random bytes (256 bits).")
    return secrets.token_urlsafe(nbytes)
