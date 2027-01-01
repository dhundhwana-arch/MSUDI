"""Standardized IETF RFC 9457 Problem Details error handling (COR-07 / AUD-FND-011)."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

PROBLEM_MEDIA_TYPE = "application/problem+json"


@dataclass
class ProblemError(Exception):
    status: int
    title: str
    detail: str
    error_type: str = "about:blank"
    instance: str = ""
    correlation_id: str = ""
    extensions: dict[str, Any] = field(default_factory=dict)

    def to_problem_dict(self, *, instance: str | None = None, correlation_id: str | None = None) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "type": self.error_type,
            "title": self.title,
            "status": self.status,
            "detail": self.detail,
            "instance": instance or self.instance or "/",
            "correlation_id": correlation_id or self.correlation_id or "",
        }
        for key, value in self.extensions.items():
            if key not in payload:
                payload[key] = value
        return payload


def bad_request(detail: str, **ext: Any) -> ProblemError:
    return ProblemError(400, "Bad Request", detail, "https://msudi.local/problems/bad-request", extensions=ext)


def unauthorized(detail: str = "Authentication required.") -> ProblemError:
    return ProblemError(401, "Unauthorized", detail, "https://msudi.local/problems/unauthorized")


def forbidden(detail: str = "You do not have permission to perform this action.") -> ProblemError:
    return ProblemError(403, "Forbidden", detail, "https://msudi.local/problems/forbidden")


def not_found(detail: str = "Requested resource was not found.") -> ProblemError:
    return ProblemError(404, "Not Found", detail, "https://msudi.local/problems/not-found")


def conflict(detail: str, **ext: Any) -> ProblemError:
    return ProblemError(409, "Conflict", detail, "https://msudi.local/problems/conflict", extensions=ext)


def unprocessable(detail: str, **ext: Any) -> ProblemError:
    return ProblemError(422, "Unprocessable Entity", detail, "https://msudi.local/problems/validation-error", extensions=ext)


def too_many_requests(detail: str = "Rate limit exceeded. Retry later.") -> ProblemError:
    return ProblemError(429, "Too Many Requests", detail, "https://msudi.local/problems/rate-limited")
