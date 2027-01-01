"""Cryptographic, Token, MFA (TOTP RFC 6238), and Rate-Limiting Primitives (WS-03 / WS-08).

Uses Python 3 standard-library `hashlib.scrypt` (memory-hard KDF) for Termux
portability with a pluggable algorithm tag (`scrypt$...`) so Argon2id can be
enabled seamlessly in server deployments without breaking existing hashes.
"""

from __future__ import annotations

import base64
import hashlib
import hmac
import json
import secrets
import struct
import time
from collections import defaultdict, deque
from typing import Any

from backend.msudi.core.errors import unauthorized


# ---------------------------------------------------------------------------
# Password Hashing (Never stores plaintext passwords)
# ---------------------------------------------------------------------------
def hash_password(password: str) -> str:
    """Hash a password with memory-hard scrypt and a 16-byte CSPRNG salt."""
    if not password or len(password) < 8:
        raise ValueError("Password must be at least 8 characters long.")
    salt = secrets.token_bytes(16)
    n, r, p = 2**14, 8, 1
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=n, r=r, p=p, dklen=32)
    return f"scrypt${n}${r}${p}${base64.urlsafe_b64encode(salt).decode()}${base64.urlsafe_b64encode(derived).decode()}"


def verify_password(password: str, stored_hash: str) -> bool:
    """Constant-time password verification against a stored scrypt hash."""
    try:
        algo, n_s, r_s, p_s, salt_b64, dk_b64 = stored_hash.split("$")
        if algo != "scrypt":
            return False
        salt = base64.urlsafe_b64decode(salt_b64.encode())
        expected = base64.urlsafe_b64decode(dk_b64.encode())
        derived = hashlib.scrypt(
            password.encode("utf-8"),
            salt=salt,
            n=int(n_s),
            r=int(r_s),
            p=int(p_s),
            dklen=len(expected),
        )
        return hmac.compare_digest(derived, expected)
    except Exception:
        return False


def hash_token(raw_token: str) -> str:
    """One-way SHA-256 hash for storing refresh/reset tokens safely at rest."""
    return hashlib.sha256(raw_token.encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# RFC 6238 TOTP MFA (Pure Python stdlib)
# ---------------------------------------------------------------------------
def generate_totp_secret() -> str:
    return base64.b32encode(secrets.token_bytes(20)).decode("ascii").rstrip("=")


def compute_totp(secret_b32: str, *, for_time: int | None = None, step: int = 30, digits: int = 6) -> str:
    padded = secret_b32.upper() + "=" * ((8 - len(secret_b32) % 8) % 8)
    key = base64.b32decode(padded, casefold=True)
    counter = int((for_time if for_time is not None else time.time()) // step)
    msg = struct.pack(">Q", counter)
    digest = hmac.new(key, msg, hashlib.sha1).digest()
    offset = digest[-1] & 0x0F
    code_int = (struct.unpack(">I", digest[offset : offset + 4])[0] & 0x7FFFFFFF) % (10**digits)
    return str(code_int).zfill(digits)


def verify_totp(secret_b32: str, code: str, *, window: int = 1, now: int | None = None) -> bool:
    if not code or not code.isdigit() or len(code) != 6:
        return False
    base_time = int(now if now is not None else time.time())
    for delta in range(-window, window + 1):
        expected = compute_totp(secret_b32, for_time=base_time + delta * 30)
        if hmac.compare_digest(expected, code):
            return True
    return False


# ---------------------------------------------------------------------------
# Compact JWT (HS256 with Key Rotation Support + JWKS Metadata)
# Note: Production RS256/EdDSA asymmetric signing is documented in MOD-01;
# HS256 with rotating kid registry provides zero-dependency Termux parity.
# ---------------------------------------------------------------------------
def _b64url_encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("ascii")


def _b64url_decode(data: str) -> bytes:
    padding = "=" * ((4 - len(data) % 4) % 4)
    return base64.urlsafe_b64decode((data + padding).encode("ascii"))


class TokenManager:
    def __init__(
        self,
        primary_secret: str,
        issuer: str,
        *,
        additional_keys: tuple[tuple[str, str], ...] = (),
    ) -> None:
        self.issuer = issuer
        self._keys: dict[str, str] = {"kid-initial-01": primary_secret}
        for kid, sec in additional_keys:
            self._keys[kid] = sec
        self._active_kid: str = "kid-initial-01"

    @property
    def active_kid(self) -> str:
        return self._active_kid

    def rotate_key(self, new_kid: str, new_secret: str | None = None) -> dict[str, Any]:
        secret_val = new_secret or secrets.token_urlsafe(48)
        self._keys[new_kid] = secret_val
        self._active_kid = new_kid
        return {"active_kid": self._active_kid, "retained_kids": list(self._keys.keys())}

    def jwks_metadata(self) -> dict[str, Any]:
        """Publish non-secret key identifiers and algorithms (never exposes raw HMAC secrets)."""
        return {
            "keys": [
                {
                    "kid": kid,
                    "kty": "oct",
                    "alg": "HS256",
                    "use": "sig",
                    "status": "active" if kid == self._active_kid else "grace",
                }
                for kid in self._keys
            ]
        }

    def issue_jwt(self, claims: dict[str, Any], ttl_seconds: int) -> str:
        now = int(time.time())
        header = {"alg": "HS256", "typ": "JWT", "kid": self._active_kid}
        payload = dict(claims)
        payload.setdefault("iss", self.issuer)
        payload["iat"] = now
        payload["exp"] = now + ttl_seconds

        header_b64 = _b64url_encode(json.dumps(header, separators=(",", ":")).encode("utf-8"))
        payload_b64 = _b64url_encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
        signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
        sig = hmac.new(self._keys[self._active_kid].encode("utf-8"), signing_input, hashlib.sha256).digest()
        return f"{header_b64}.{payload_b64}.{_b64url_encode(sig)}"

    def verify_jwt(self, token: str) -> dict[str, Any]:
        try:
            parts = token.split(".")
            if len(parts) != 3:
                raise unauthorized("Malformed access token.")
            header_b64, payload_b64, sig_b64 = parts
            header = json.loads(_b64url_decode(header_b64).decode("utf-8"))
            kid = header.get("kid")
            if header.get("alg") != "HS256" or kid not in self._keys:
                raise unauthorized("Unknown or unsupported token signing key.")
            signing_input = f"{header_b64}.{payload_b64}".encode("ascii")
            expected_sig = hmac.new(self._keys[kid].encode("utf-8"), signing_input, hashlib.sha256).digest()
            actual_sig = _b64url_decode(sig_b64)
            if not hmac.compare_digest(expected_sig, actual_sig):
                raise unauthorized("Invalid token signature.")
            payload = json.loads(_b64url_decode(payload_b64).decode("utf-8"))
            if int(payload.get("exp", 0)) < int(time.time()):
                raise unauthorized("Access token has expired.")
            if payload.get("iss") != self.issuer:
                raise unauthorized("Invalid token issuer.")
            return payload
        except Exception as exc:
            if hasattr(exc, "status") and getattr(exc, "status") == 401:
                raise
            raise unauthorized("Invalid or expired access token.") from exc


# ---------------------------------------------------------------------------
# Sliding-Window In-Memory Rate Limiter (WS-08)
# ---------------------------------------------------------------------------
class SlidingWindowRateLimiter:
    def __init__(self, max_requests: int, window_seconds: int = 60) -> None:
        self.max_requests = max_requests
        self.window_seconds = window_seconds
        self._hits: dict[str, deque[float]] = defaultdict(deque)

    def allow(self, key: str, *, now: float | None = None) -> bool:
        ts = now if now is not None else time.monotonic()
        bucket = self._hits[key]
        cutoff = ts - self.window_seconds
        while bucket and bucket[0] <= cutoff:
            bucket.popleft()
        if len(bucket) >= self.max_requests:
            return False
        bucket.append(ts)
        return True
