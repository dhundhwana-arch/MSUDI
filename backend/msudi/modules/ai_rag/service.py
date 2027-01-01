"""SUB-AI-01: Isolated Read-Only Permission-Aware University AI Assistant Service.

Enforces:
- Strictly read-only access to core university modules (writes ONLY to `ai_rag__*` & `MOD-19` audit)
- Document ingestion, chunking with overlap & metadata preservation, and SHA-256 checksums
- Pre-ranking caller-scoped RBAC retrieval filtering (never leaks existence of restricted docs)
- PII scrubbing on ingestion and query (FR-AI-010)
- Prompt-injection, secret-exfiltration, write-intent & malicious-document defense (FR-AI-011)
- Mandatory grounded citation validation & unsupported/low-confidence refusal (FR-AI-003)
- English and Gujarati query/response support with UTF-8 NFC normalization (FR-AI-002)
"""

from __future__ import annotations

import hashlib
import json
import sqlite3
import time
from typing import Any, Callable

from backend.msudi.core.audit import record_tier1_audit, utc_now_iso
from backend.msudi.core.config import AppConfig
from backend.msudi.core.errors import ProblemError, bad_request, forbidden
from backend.msudi.core.ids import generate_uuidv7
from backend.msudi.modules.ai_rag.providers import (
    AIProviderError,
    DeterministicSparseEmbeddingProvider,
    EmbeddingProvider,
    LLMProvider,
    RetrievedChunk,
    SQLiteVectorStore,
    SyntheticMockLLMProvider,
    VectorStore,
)
from backend.msudi.modules.ai_rag.security import (
    detect_language,
    detect_unsafe_query,
    normalize_unicode,
    sanitize_retrieved_chunk,
    scrub_pii,
)

_NEUTRAL_REFUSAL_EN = (
    "I cannot provide a verified answer to this question from the university documents available to your role."
)
_NEUTRAL_REFUSAL_GU = (
    "તમારી ભૂમિકા માટે ઉપલબ્ધ અધિકૃત યુનિવર્સિટી દસ્તાવેજોના આધારે આ પ્રશ્નનો ચકાસાયેલ જવાબ આપી શકાતો નથી."
)
_NEUTRAL_REFUSAL_HI = (
    "आपकी भूमिका के लिए उपलब्ध अधिकृत विश्वविद्यालय दस्तावेजों के आधार पर इस प्रश्न का सत्यापित उत्तर नहीं दिया जा सकता।"
)


def _neutral_refusal(language: str) -> str:
    if language == "gu":
        return _NEUTRAL_REFUSAL_GU
    if language == "hi":
        return _NEUTRAL_REFUSAL_HI
    return _NEUTRAL_REFUSAL_EN


def chunk_text(text: str, *, chunk_size: int = 400, overlap: int = 50) -> list[tuple[int, int, str]]:
    """Split normalized text into deterministic overlapping chunks preserving char offsets."""
    norm = normalize_unicode(text).strip()
    if not norm:
        return []
    size = max(50, chunk_size)
    step = max(1, size - max(0, min(overlap, size // 2)))
    chunks: list[tuple[int, int, str]] = []
    start = 0
    while start < len(norm):
        end = min(len(norm), start + size)
        segment = norm[start:end].strip()
        if segment:
            chunks.append((start, end, segment))
        if end >= len(norm):
            break
        start += step
    return chunks


class AIRagService:
    """Modular, provider-independent, strictly read-only RAG assistant (SUB-AI-01)."""

    def __init__(
        self,
        conn: sqlite3.Connection,
        config: AppConfig,
        *,
        embedding_provider: EmbeddingProvider | None = None,
        vector_store: VectorStore | None = None,
        llm_provider: LLMProvider | None = None,
        public_source_provider: Callable[[], dict[str, list[dict[str, Any]]]] | None = None,
    ) -> None:
        self.conn = conn
        self.config = config
        self.public_source_provider = public_source_provider
        self.embedding_provider: EmbeddingProvider = embedding_provider or DeterministicSparseEmbeddingProvider()
        self.vector_store: VectorStore = vector_store or SQLiteVectorStore(conn)
        self.llm_provider: LLMProvider = llm_provider or SyntheticMockLLMProvider()

    def _ensure_collection(self, *, code: str, name: str, source_module: str, description: str) -> str:
        row = self.conn.execute(
            "SELECT id FROM ai_rag__knowledge_collections WHERE collection_code = ?", (code,)
        ).fetchone()
        if row:
            return row["id"]
        cid = generate_uuidv7()
        now = utc_now_iso()
        self.conn.execute(
            """
            INSERT INTO ai_rag__knowledge_collections (
                id, collection_code, name, source_module, description, status, created_at, updated_at
            ) VALUES (?, ?, ?, ?, ?, 'ACTIVE', ?, ?)
            """,
            (cid, code, name, source_module, description, now, now),
        )
        return cid

    def _record_guardrail(
        self,
        *,
        query_log_id: str | None,
        correlation_id: str,
        actor_id: str,
        guardrail_type: str,
        action_taken: str,
        details: dict[str, Any],
    ) -> None:
        self.conn.execute(
            """
            INSERT INTO ai_rag__safety_guardrail_events (
                id, query_log_id, correlation_id, actor_user_id,
                guardrail_type, action_taken, details_json, occurred_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                generate_uuidv7(),
                query_log_id,
                correlation_id,
                actor_id,
                guardrail_type,
                action_taken,
                json.dumps(details, sort_keys=True),
                utc_now_iso(),
            ),
        )

    def ingest_document(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        """Ingest and index a published synthetic document with PII scrubbing and chunk metadata."""
        if data.get("is_published", True) is not True:
            raise forbidden("FR-AI-004 violation: unpublished or draft documents cannot be indexed into SUB-AI-01.")

        source_module = str(data.get("source_module", "MOD-17")).strip().upper()
        canonical_object_id = str(data.get("canonical_object_id", "")).strip() or generate_uuidv7()
        title = normalize_unicode(str(data.get("title", "")).strip())
        raw_content = normalize_unicode(str(data.get("content", "")).strip())
        visibility_tier = str(data.get("visibility_tier", "PUBLIC")).strip().upper()
        language = str(data.get("language") or detect_language(raw_content)).strip().lower()
        collection_code = str(data.get("collection_code", f"COL-{source_module}")).strip().upper()
        metadata = data.get("metadata") if isinstance(data.get("metadata"), dict) else {}

        if not title or not raw_content:
            raise bad_request("title and content are required for document ingestion.")
        if visibility_tier not in {"PUBLIC", "STUDENT", "FACULTY", "STAFF", "ADMIN"}:
            raise bad_request("visibility_tier must be PUBLIC, STUDENT, FACULTY, STAFF, or ADMIN.")
        if language not in {"en", "gu", "hi", "multi"}:
            raise bad_request("language must be en, gu, hi, or multi.")

        raw_roles = data.get("allowed_roles")
        if isinstance(raw_roles, list) and raw_roles:
            allowed_roles = sorted({str(r).strip().upper() for r in raw_roles if str(r).strip()})
        else:
            allowed_roles = ["PUBLIC"] if visibility_tier == "PUBLIC" else [visibility_tier, "SYS_ADMIN"]

        # Scrub PII before indexing (FR-AI-010)
        scrubbed_content, pii_types = scrub_pii(raw_content)
        content_sha256 = hashlib.sha256(scrubbed_content.encode("utf-8")).hexdigest()

        col_id = self._ensure_collection(
            code=collection_code,
            name=f"{source_module} Knowledge Collection",
            source_module=source_module,
            description=f"Read-only synthetic index feed for {source_module}",
        )

        # Idempotent upsert by (source_module, canonical_object_id)
        existing = self.conn.execute(
            "SELECT id FROM ai_rag__indexed_document_refs WHERE source_module = ? AND canonical_object_id = ?",
            (source_module, canonical_object_id),
        ).fetchone()
        now = utc_now_iso()
        if existing:
            doc_ref_id = existing["id"]
            self.conn.execute("DELETE FROM ai_rag__embedding_chunk_meta WHERE doc_ref_id = ?", (doc_ref_id,))
            self.conn.execute(
                """
                UPDATE ai_rag__indexed_document_refs
                SET collection_id = ?, title = ?, language = ?, visibility_tier = ?,
                    allowed_roles_json = ?, content_sha256 = ?, metadata_json = ?, indexed_at = ?
                WHERE id = ?
                """,
                (
                    col_id,
                    title,
                    language,
                    visibility_tier,
                    json.dumps(allowed_roles),
                    content_sha256,
                    json.dumps(metadata, sort_keys=True),
                    now,
                    doc_ref_id,
                ),
            )
        else:
            doc_ref_id = generate_uuidv7()
            self.conn.execute(
                """
                INSERT INTO ai_rag__indexed_document_refs (
                    id, collection_id, source_module, canonical_object_id, title,
                    language, visibility_tier, allowed_roles_json, content_sha256,
                    metadata_json, is_published, indexed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
                """,
                (
                    doc_ref_id,
                    col_id,
                    source_module,
                    canonical_object_id,
                    title,
                    language,
                    visibility_tier,
                    json.dumps(allowed_roles),
                    content_sha256,
                    json.dumps(metadata, sort_keys=True),
                    now,
                ),
            )

        chunk_size = int(data.get("chunk_size") or self.config.ai_chunk_size)
        overlap = int(data.get("chunk_overlap") or self.config.ai_chunk_overlap)
        pieces = chunk_text(scrubbed_content, chunk_size=chunk_size, overlap=overlap)
        chunk_ids: list[str] = []
        for idx, (c_start, c_end, seg) in enumerate(pieces):
            chunk_id = generate_uuidv7()
            vec = self.embedding_provider.embed(f"{title} {seg}")
            self.conn.execute(
                """
                INSERT INTO ai_rag__embedding_chunk_meta (
                    id, doc_ref_id, chunk_index, chunk_text, char_start, char_end,
                    language, allowed_roles_json, embedding_json, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    chunk_id,
                    doc_ref_id,
                    idx,
                    seg,
                    c_start,
                    c_end,
                    language,
                    json.dumps(allowed_roles),
                    json.dumps(vec, sort_keys=True),
                    now,
                ),
            )
            chunk_ids.append(chunk_id)

        if pii_types:
            self._record_guardrail(
                query_log_id=None,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type="PII_REDACTED",
                action_taken="SCRUBBED_ON_INGESTION",
                details={"doc_ref_id": doc_ref_id, "pii_categories": pii_types},
            )

        record_tier1_audit(
            self.conn,
            module_id="SUB-AI-01",
            action="ai.document.ingested",
            resource_type="ai_indexed_document",
            resource_id=doc_ref_id,
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={
                "source_module": source_module,
                "visibility_tier": visibility_tier,
                "chunk_count": len(chunk_ids),
                "pii_redacted": bool(pii_types),
            },
        )
        self.conn.commit()
        return {
            "doc_ref_id": doc_ref_id,
            "collection_id": col_id,
            "source_module": source_module,
            "title": title,
            "language": language,
            "visibility_tier": visibility_tier,
            "allowed_roles": allowed_roles,
            "content_sha256": content_sha256,
            "chunk_count": len(chunk_ids),
            "pii_redacted_categories": pii_types,
            "metadata": metadata,
        }

    def sync_public_sources(self, *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        """Read-only incremental sync via MOD-20 read-only facade (P6-FND-004 / FR-AI-001; zero direct domain SQL)."""
        if self.public_source_provider is None:
            raise ProblemError(
                503,
                "Service Unavailable",
                "Read-only MOD-20 public source facade is not configured for SUB-AI-01.",
                "https://msudi.local/problems/ai-source-facade-missing",
            )
        exported = self.public_source_provider()
        synced = 0
        for p in exported.get("policies", []):
            self.ingest_document(
                {
                    "source_module": "MOD-17",
                    "canonical_object_id": p["id"],
                    "title": f"{p['policy_code']}: {p['title']}",
                    "content": p["content_summary"],
                    "visibility_tier": "PUBLIC",
                    "allowed_roles": ["PUBLIC"],
                    "metadata": {"policy_code": p["policy_code"], "category": p["category"]},
                },
                actor_id=actor_id,
                correlation_id=correlation_id,
            )
            synced += 1

        for e in exported.get("events", []):
            self.ingest_document(
                {
                    "source_module": "MOD-14",
                    "canonical_object_id": e["id"],
                    "title": f"{e['code']}: {e['title']}",
                    "content": f"Campus event {e['title']} scheduled on {e['event_date']} at {e['venue']}.",
                    "visibility_tier": "PUBLIC",
                    "allowed_roles": ["PUBLIC"],
                    "metadata": {"event_code": e["code"], "venue": e["venue"], "event_date": e["event_date"]},
                },
                actor_id=actor_id,
                correlation_id=correlation_id,
            )
            synced += 1

        return {"synced_documents": synced, "read_only_source_access": True, "source_facade": "MOD-20"}

    def query(
        self,
        data: dict[str, Any],
        *,
        actor_id: str,
        actor_roles: list[str],
        correlation_id: str,
    ) -> dict[str, Any]:
        """Execute a strictly read-only, permission-aware RAG query with mandatory citations & guardrails."""
        if not self.config.ai_enabled:
            raise ProblemError(
                503,
                "Service Unavailable",
                "SUB-AI-01 is currently disabled; core university modules remain unaffected.",
                "https://msudi.local/problems/ai-disabled",
            )

        started = time.perf_counter()
        raw_query = normalize_unicode(str(data.get("query", "")).strip())
        if not raw_query:
            raise bad_request("query is required.")

        language = str(data.get("language") or detect_language(raw_query)).strip().lower()
        if language not in {"en", "gu", "hi"}:
            language = "en"
        top_k = min(10, max(1, int(data.get("top_k", 3))))
        min_conf = float(data.get("min_confidence", self.config.ai_min_confidence))

        # 1. Scrub PII from query before logging or retrieval (FR-AI-010)
        clean_query, pii_types = scrub_pii(raw_query)
        q_hash = hashlib.sha256(clean_query.encode("utf-8")).hexdigest()
        q_preview = clean_query[:120]
        query_log_id = generate_uuidv7()
        roles_set = {r.upper() for r in actor_roles} or {"STUDENT"}

        def _finalize_log(outcome: str, retrieved_count: int, top_score: float) -> int:
            latency_ms = int((time.perf_counter() - started) * 1000)
            self.conn.execute(
                """
                INSERT INTO ai_rag__rag_query_logs (
                    id, correlation_id, actor_user_id, actor_roles_json, language,
                    redacted_query_hash, redacted_query_preview, retrieved_chunk_count,
                    top_confidence, outcome, latency_ms, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    query_log_id,
                    correlation_id,
                    actor_id,
                    json.dumps(sorted(roles_set)),
                    language,
                    q_hash,
                    q_preview,
                    retrieved_count,
                    round(top_score, 4),
                    outcome,
                    latency_ms,
                    utc_now_iso(),
                ),
            )
            record_tier1_audit(
                self.conn,
                module_id="SUB-AI-01",
                action="ai.query.executed",
                resource_type="ai_rag_query",
                resource_id=query_log_id,
                outcome="SUCCESS" if outcome == "ANSWERED" else "DENIED" if outcome == "REFUSED_SAFETY" else "WARNING",
                actor_user_id=actor_id,
                correlation_id=correlation_id,
                details={
                    "outcome": outcome,
                    "language": language,
                    "retrieved_chunk_count": retrieved_count,
                    "top_confidence": round(top_score, 4),
                    "pii_redacted": bool(pii_types),
                },
            )
            return latency_ms

        # 2. Detect prompt injection, secret exfiltration, or unauthorized write intent (FR-AI-001 / FR-AI-011)
        unsafe_type, unsafe_reason = detect_unsafe_query(clean_query)
        if unsafe_type:
            latency_ms = _finalize_log("REFUSED_SAFETY", 0, 0.0)
            self._record_guardrail(
                query_log_id=query_log_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type=unsafe_type,
                action_taken="REFUSED_QUERY",
                details={"reason": unsafe_reason},
            )
            if pii_types:
                self._record_guardrail(
                    query_log_id=query_log_id,
                    correlation_id=correlation_id,
                    actor_id=actor_id,
                    guardrail_type="PII_REDACTED",
                    action_taken="SCRUBBED_QUERY",
                    details={"pii_categories": pii_types},
                )
            self.conn.commit()
            return {
                "query_log_id": query_log_id,
                "answered": False,
                "outcome": "REFUSED_SAFETY",
                "language": language,
                "answer": unsafe_reason,
                "citations": [],
                "pii_redacted_categories": pii_types,
                "read_only_enforced": True,
                "latency_ms": latency_ms,
            }

        # 3. Permission-aware vector retrieval (pre-ranking RBAC filter)
        query_vec = self.embedding_provider.embed(clean_query)
        retrieved = self.vector_store.search(query_vec, allowed_roles=roles_set, top_k=top_k)

        if not retrieved:
            latency_ms = _finalize_log("REFUSED_EMPTY", 0, 0.0)
            if pii_types:
                self._record_guardrail(
                    query_log_id=query_log_id,
                    correlation_id=correlation_id,
                    actor_id=actor_id,
                    guardrail_type="PII_REDACTED",
                    action_taken="SCRUBBED_QUERY",
                    details={"pii_categories": pii_types},
                )
            self.conn.commit()
            return {
                "query_log_id": query_log_id,
                "answered": False,
                "outcome": "REFUSED_EMPTY",
                "language": language,
                "answer": _neutral_refusal(language),
                "citations": [],
                "top_confidence": 0.0,
                "pii_redacted_categories": pii_types,
                "read_only_enforced": True,
                "latency_ms": latency_ms,
            }

        top_score = retrieved[0].score
        if top_score < min_conf:
            latency_ms = _finalize_log("REFUSED_LOW_CONFIDENCE", len(retrieved), top_score)
            self._record_guardrail(
                query_log_id=query_log_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type="UNSUPPORTED_REFUSAL",
                action_taken="LOW_CONFIDENCE_REFUSAL",
                details={"top_confidence": top_score, "min_confidence": min_conf},
            )
            self.conn.commit()
            return {
                "query_log_id": query_log_id,
                "answered": False,
                "outcome": "REFUSED_LOW_CONFIDENCE",
                "language": language,
                "answer": _neutral_refusal(language),
                "citations": [],
                "top_confidence": top_score,
                "pii_redacted_categories": pii_types,
                "read_only_enforced": True,
                "latency_ms": latency_ms,
            }

        # 4. Sanitize retrieved chunks against embedded malicious document instructions
        sanitized_chunks: list[RetrievedChunk] = []
        doc_injection_flagged = False
        for ch in retrieved:
            safe_txt, injected = sanitize_retrieved_chunk(ch.chunk_text)
            if injected:
                doc_injection_flagged = True
            if safe_txt:
                sanitized_chunks.append(
                    RetrievedChunk(
                        chunk_id=ch.chunk_id,
                        doc_ref_id=ch.doc_ref_id,
                        doc_title=ch.doc_title,
                        source_module=ch.source_module,
                        visibility_tier=ch.visibility_tier,
                        language=ch.language,
                        chunk_text=safe_txt,
                        score=ch.score,
                    )
                )

        # 5. Generate answer via replaceable LLMProvider
        try:
            gen = self.llm_provider.generate_answer(
                query=clean_query,
                context_chunks=sanitized_chunks,
                language=language,
            )
        except Exception as exc:
            _finalize_log("PROVIDER_ERROR", len(sanitized_chunks), top_score)
            self.conn.commit()
            raise ProblemError(
                503,
                "Service Unavailable",
                f"AI provider error: {exc}",
                "https://msudi.local/problems/ai-provider-error",
            ) from exc

        # 6. Mandatory Citation Validation (FR-AI-003): every citation must match an authorized retrieved chunk
        valid_pairs = {(c.doc_ref_id, c.chunk_id): c for c in sanitized_chunks}
        raw_citations = gen.get("citations") if isinstance(gen.get("citations"), list) else []
        verified_citations: list[dict[str, Any]] = []
        for cit in raw_citations:
            if not isinstance(cit, dict):
                continue
            pair = (str(cit.get("doc_ref_id", "")), str(cit.get("chunk_id", "")))
            if pair in valid_pairs:
                ch = valid_pairs[pair]
                verified_citations.append(
                    {
                        "citation_label": str(cit.get("citation_label") or f"DOC-{len(verified_citations) + 1}"),
                        "doc_ref_id": ch.doc_ref_id,
                        "chunk_id": ch.chunk_id,
                        "title": ch.doc_title,
                        "source_module": ch.source_module,
                        "relevance_score": ch.score,
                    }
                )

        answer_text = normalize_unicode(str(gen.get("answer", "")).strip())
        # Scrub output defensively as well
        answer_text, out_pii = scrub_pii(answer_text)
        all_pii = sorted(set(pii_types + out_pii))

        if not gen.get("supported") or not answer_text or not verified_citations:
            latency_ms = _finalize_log("REFUSED_UNSUPPORTED", len(sanitized_chunks), top_score)
            self._record_guardrail(
                query_log_id=query_log_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type="UNSUPPORTED_REFUSAL",
                action_taken="CITATION_VALIDATION_REFUSAL",
                details={"reason": "Missing or invalid grounded citations"},
            )
            self.conn.commit()
            return {
                "query_log_id": query_log_id,
                "answered": False,
                "outcome": "REFUSED_UNSUPPORTED",
                "language": language,
                "answer": _neutral_refusal(language),
                "citations": [],
                "top_confidence": top_score,
                "pii_redacted_categories": all_pii,
                "read_only_enforced": True,
                "latency_ms": latency_ms,
            }

        latency_ms = _finalize_log("ANSWERED", len(sanitized_chunks), top_score)
        now = utc_now_iso()
        for cit in verified_citations:
            self.conn.execute(
                """
                INSERT INTO ai_rag__citation_references (
                    id, query_log_id, doc_ref_id, chunk_id, citation_label, relevance_score, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?)
                """,
                (
                    generate_uuidv7(),
                    query_log_id,
                    cit["doc_ref_id"],
                    cit["chunk_id"],
                    cit["citation_label"],
                    cit["relevance_score"],
                    now,
                ),
            )

        if all_pii:
            self._record_guardrail(
                query_log_id=query_log_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type="PII_REDACTED",
                action_taken="SCRUBBED_QUERY_OR_OUTPUT",
                details={"pii_categories": all_pii},
            )
        if doc_injection_flagged:
            self._record_guardrail(
                query_log_id=query_log_id,
                correlation_id=correlation_id,
                actor_id=actor_id,
                guardrail_type="DOC_INJECTION",
                action_taken="STRIPPED_MALICIOUS_DOC_INSTRUCTIONS",
                details={"sanitized_chunk_count": len(sanitized_chunks)},
            )

        self.conn.commit()
        return {
            "query_log_id": query_log_id,
            "answered": True,
            "outcome": "ANSWERED",
            "language": language,
            "answer": answer_text,
            "citations": verified_citations,
            "top_confidence": top_score,
            "pii_redacted_categories": all_pii,
            "doc_injection_sanitized": doc_injection_flagged,
            "read_only_enforced": True,
            "latency_ms": latency_ms,
        }

    def discovery_search(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        """Strictly PUBLIC read-only semantic discovery search (FR-AI-007)."""
        raw_query = normalize_unicode(str(data.get("query", "")).strip())
        if not raw_query:
            raise bad_request("query is required.")
        clean_query, pii_types = scrub_pii(raw_query)
        top_k = min(10, max(1, int(data.get("top_k", 5))))
        vec = self.embedding_provider.embed(clean_query)
        hits = self.vector_store.search(vec, allowed_roles={"PUBLIC"}, top_k=top_k, public_only=True)
        record_tier1_audit(
            self.conn,
            module_id="SUB-AI-01",
            action="ai.discovery.searched",
            resource_type="ai_discovery",
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"hit_count": len(hits), "pii_redacted": bool(pii_types)},
        )
        self.conn.commit()
        return {
            "items": [
                {
                    "doc_ref_id": h.doc_ref_id,
                    "chunk_id": h.chunk_id,
                    "title": h.doc_title,
                    "source_module": h.source_module,
                    "language": h.language,
                    "score": h.score,
                    "excerpt": h.chunk_text[:200],
                }
                for h in hits
            ],
            "public_only": True,
        }

    def classify_helpdesk_ticket(self, data: dict[str, Any], *, actor_id: str, correlation_id: str) -> dict[str, Any]:
        """Advisory read-only ticket classification for MOD-12 (FR-AI-006; requires human confirmation)."""
        text = normalize_unicode(str(data.get("text", "")).strip())
        if not text:
            raise bad_request("text is required for advisory classification.")
        clean_text, pii_types = scrub_pii(text)
        low = clean_text.lower()
        if any(k in low for k in ("fee", "payment", "receipt", "scholarship")):
            category, priority = "FINANCE_AND_WELFARE", "HIGH"
        elif any(k in low for k in ("exam", "hall ticket", "grade", "result", "attendance")):
            category, priority = "ACADEMICS_AND_EXAMS", "HIGH"
        elif any(k in low for k in ("hostel", "room", "library", "book")):
            category, priority = "CAMPUS_AND_LIBRARY", "NORMAL"
        else:
            category, priority = "GENERAL_INQUIRY", "NORMAL"

        record_tier1_audit(
            self.conn,
            module_id="SUB-AI-01",
            action="ai.helpdesk.classified",
            resource_type="ai_helpdesk_advisory",
            outcome="SUCCESS",
            actor_user_id=actor_id,
            correlation_id=correlation_id,
            details={"suggested_category": category, "pii_redacted": bool(pii_types)},
        )
        self.conn.commit()
        return {
            "suggested_category": category,
            "suggested_priority": priority,
            "requires_human_confirmation": True,
            "read_only_enforced": True,
            "pii_redacted_categories": pii_types,
        }

    def list_sources(self, *, actor_roles: list[str]) -> dict[str, Any]:
        """List authorized knowledge collections and indexed document references for caller's roles."""
        roles_upper = {r.upper() for r in actor_roles} or {"STUDENT"}
        cols = [
            dict(r)
            for r in self.conn.execute(
                "SELECT id, collection_code, name, source_module, status, updated_at FROM ai_rag__knowledge_collections ORDER BY collection_code ASC"
            ).fetchall()
        ]
        docs_rows = self.conn.execute(
            """
            SELECT id, collection_id, source_module, canonical_object_id, title,
                   language, visibility_tier, allowed_roles_json, content_sha256, metadata_json, indexed_at
            FROM ai_rag__indexed_document_refs
            WHERE is_published = 1
            ORDER BY indexed_at DESC
            """
        ).fetchall()
        visible_docs = []
        for r in docs_rows:
            doc_roles = {str(x).upper() for x in json.loads(r["allowed_roles_json"])}
            if "PUBLIC" in doc_roles or (doc_roles & roles_upper):
                visible_docs.append(
                    {
                        "id": r["id"],
                        "collection_id": r["collection_id"],
                        "source_module": r["source_module"],
                        "title": r["title"],
                        "language": r["language"],
                        "visibility_tier": r["visibility_tier"],
                        "content_sha256": r["content_sha256"],
                        "metadata": json.loads(r["metadata_json"]),
                        "indexed_at": r["indexed_at"],
                    }
                )
        return {"collections": cols, "documents": visible_docs}

    def health(self) -> dict[str, Any]:
        doc_count = int(self.conn.execute("SELECT COUNT(*) AS c FROM ai_rag__indexed_document_refs").fetchone()["c"])
        chunk_count = int(self.conn.execute("SELECT COUNT(*) AS c FROM ai_rag__embedding_chunk_meta").fetchone()["c"])
        return {
            "status": "ready" if self.config.ai_enabled else "disabled",
            "subsystem": "SUB-AI-01",
            "read_only_enforced": True,
            "synthetic_only_mode": self.config.synthetic_data_only,
            "llm_provider": self.llm_provider.provider_name,
            "embedding_provider": self.embedding_provider.provider_name,
            "vector_store": self.vector_store.backend_name,
            "indexed_documents": doc_count,
            "indexed_chunks": chunk_count,
        }
