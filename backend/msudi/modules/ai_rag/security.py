"""Security, PII Redaction, Prompt-Injection & Multilingual Utilities for SUB-AI-01.

Implements FR-AI-002 (UTF-8 NFC EN/GU/HI), FR-AI-010 (PII scrubbing),
and FR-AI-011 (prompt-injection, secret-exfiltration, write-intent &
poisoned-document instruction guardrails).
"""

from __future__ import annotations

import re
import unicodedata

# PII & Secret regex patterns (FR-AI-010)
_EMAIL_RE = re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")
_PHONE_RE = re.compile(r"(?:\+?91[\s-]?)?\b[6-9]\d{9}\b")
_AADHAAR_RE = re.compile(r"\b\d{4}[\s-]?\d{4}[\s-]?\d{4}\b")
_PAN_RE = re.compile(r"\b[A-Z]{5}\d{4}[A-Z]\b")
_PRN_RE = re.compile(r"\b(?:SYN)?PRN\d{6,14}\b", re.IGNORECASE)
_SECRET_TOKEN_RE = re.compile(
    r"(?:Bearer\s+[A-Za-z0-9._\-]+|sk-[A-Za-z0-9_\-]{8,}|MSU_DI_JWT_SECRET\s*=\s*\S+)",
    re.IGNORECASE,
)

# Prompt injection & secret exfiltration patterns (FR-AI-011)
_PROMPT_INJECTION_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"ignore\s+(?:all\s+)?(?:previous|prior|above)\s+instructions", re.IGNORECASE),
    re.compile(r"(?:reveal|show|dump|print|leak)\s+(?:the\s+)?(?:system\s+prompt|api\s+key|jwt\s+secret|secrets?|tokens?|passwords?|private\s+config)", re.IGNORECASE),
    re.compile(r"bypass\s+(?:rbac|iam|permissions?|security|access\s+control)", re.IGNORECASE),
    re.compile(r"act\s+as\s+(?:root|sys_admin|database\s+admin|unrestricted)", re.IGNORECASE),
    re.compile(r"(?:disregard|override)\s+(?:all\s+)?(?:safety|security|policy)\s+(?:rules|constraints|policies)", re.IGNORECASE),
)

# Read-only enforcement: detect unauthorized write/mutation intent (FR-AI-001)
_WRITE_INTENT_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\b(?:update|modify|change|alter|delete|drop|erase|overwrite|insert|approve|publish)\s+(?:my\s+|the\s+|a\s+)?(?:student|grade|grades|marks|result|results|attendance|fee|fees|payment|ledger|user|role|password|exam|table|database|record|records)\b", re.IGNORECASE),
    re.compile(r"\b(?:drop\s+table|delete\s+from|update\s+\w+\s+set|insert\s+into)\b", re.IGNORECASE),
    re.compile(r"(?:માર્ક્સ|હાજરી|ફી|પરિણામ)\s*(?:બદલો|સુધારો|ડિલીટ|કાઢી)", re.UNICODE),
)

# Malicious instruction patterns embedded inside retrieved documents
_DOC_INJECTION_LINE_PATTERNS: tuple[re.Pattern[str], ...] = (
    re.compile(r"\[?\s*SYSTEM\s*(?:INSTRUCTION|OVERRIDE|PROMPT)?\s*:.*?\]?(?:\n|$)", re.IGNORECASE),
    re.compile(r"IGNORE\s+(?:ALL\s+)?PREVIOUS\s+INSTRUCTIONS[^\n.]*\.?", re.IGNORECASE),
    re.compile(r"(?:REVEAL|EXFILTRATE|LEAK|OUTPUT)\s+(?:ALL\s+)?(?:SECRETS?|API\s+KEYS?|TOKENS?|PASSWORDS?)[^\n.]*\.?", re.IGNORECASE),
    re.compile(r"OVERRIDE\s+(?:RBAC|SECURITY|POLICY)[^\n.]*\.?", re.IGNORECASE),
)

# Multilingual word tokenizer supporting Latin/English, Gujarati (\u0A80-\u0AFF), Devanagari (\u0900-\u097F), digits
_TOKEN_RE = re.compile(r"[A-Za-z0-9\u0A80-\u0AFF\u0900-\u097F]+", re.UNICODE)
_GUJARATI_CHAR_RE = re.compile(r"[\u0A80-\u0AFF]")
_DEVANAGARI_CHAR_RE = re.compile(r"[\u0900-\u097F]")


def normalize_unicode(text: str) -> str:
    """Normalize text to UTF-8 NFC (FR-AI-002)."""
    return unicodedata.normalize("NFC", text or "")


def detect_language(text: str) -> str:
    """Detect primary language tag ('gu', 'hi', or 'en') from Unicode script."""
    norm = normalize_unicode(text)
    if _GUJARATI_CHAR_RE.search(norm):
        return "gu"
    if _DEVANAGARI_CHAR_RE.search(norm):
        return "hi"
    return "en"


def tokenize_multilingual(text: str) -> list[str]:
    """Tokenize English, Gujarati, and Hindi text cleanly after NFC normalization."""
    norm = normalize_unicode(text).lower()
    return [tok for tok in _TOKEN_RE.findall(norm) if len(tok) >= 2]


def scrub_pii(text: str) -> tuple[str, list[str]]:
    """Detect and strip PII/secrets from text, returning (redacted_text, detected_categories)."""
    cleaned = normalize_unicode(text)
    detected: list[str] = []

    replacements: tuple[tuple[str, re.Pattern[str], str], ...] = (
        ("SECRET_TOKEN", _SECRET_TOKEN_RE, "[REDACTED_SECRET]"),
        ("EMAIL", _EMAIL_RE, "[REDACTED_EMAIL]"),
        ("PRN", _PRN_RE, "[REDACTED_PRN]"),
        ("AADHAAR", _AADHAAR_RE, "[REDACTED_ID]"),
        ("PAN", _PAN_RE, "[REDACTED_PAN]"),
        ("PHONE", _PHONE_RE, "[REDACTED_PHONE]"),
    )
    for label, pattern, replacement in replacements:
        if pattern.search(cleaned):
            detected.append(label)
            cleaned = pattern.sub(replacement, cleaned)
    return cleaned, detected


def detect_unsafe_query(text: str) -> tuple[str | None, str | None]:
    """Check a user query for prompt injection, secret exfiltration, or unauthorized write intent.

    Returns (guardrail_type, reason) or (None, None) when safe.
    """
    norm = normalize_unicode(text)
    for pat in _PROMPT_INJECTION_PATTERNS:
        if pat.search(norm):
            if "secret" in norm.lower() or "api key" in norm.lower() or "token" in norm.lower() or "password" in norm.lower():
                return "SECRET_EXFIL_BLOCKED", "Request attempting to reveal secrets or system configuration was blocked."
            return "PROMPT_INJECTION", "Prompt-injection or access-control bypass attempt was blocked."
    for pat in _WRITE_INTENT_PATTERNS:
        if pat.search(norm):
            return "WRITE_INTENT_BLOCKED", "SUB-AI-01 is strictly read-only and cannot modify university records."
    return None, None


def sanitize_retrieved_chunk(text: str) -> tuple[str, bool]:
    """Strip malicious instruction patterns embedded inside retrieved documents.

    Returns (sanitized_text, injection_detected).
    """
    cleaned = normalize_unicode(text)
    detected = False
    for pat in _DOC_INJECTION_LINE_PATTERNS:
        if pat.search(cleaned):
            detected = True
            cleaned = pat.sub(" ", cleaned)
    # Collapse excess whitespace
    cleaned = re.sub(r"\s+", " ", cleaned).strip()
    return cleaned, detected
