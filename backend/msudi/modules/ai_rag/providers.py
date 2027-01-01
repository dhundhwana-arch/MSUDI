"""Provider-Independent RAG Abstractions & Local Synthetic Implementations (SUB-AI-01).

Provides replaceable ABCs for:
- `EmbeddingProvider` (default: `DeterministicSparseEmbeddingProvider` — zero external deps, EN/GU/HI)
- `VectorStore` (default: `SQLiteVectorStore` — pre-ranking RBAC role filtering)
- `LLMProvider` (default: `SyntheticMockLLMProvider` — strictly grounded, mandatory citations)
"""

from __future__ import annotations

import json
import math
import sqlite3
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import Any

from backend.msudi.modules.ai_rag.security import normalize_unicode, tokenize_multilingual


class AIProviderError(RuntimeError):
    """Raised when a configured external or mock AI provider fails."""


@dataclass(frozen=True)
class RetrievedChunk:
    chunk_id: str
    doc_ref_id: str
    doc_title: str
    source_module: str
    visibility_tier: str
    language: str
    chunk_text: str
    score: float


class EmbeddingProvider(ABC):
    """Replaceable embedding provider interface."""

    @property
    @abstractmethod
    def provider_name(self) -> str: ...

    @abstractmethod
    def embed(self, text: str) -> dict[str, float]: ...


class DeterministicSparseEmbeddingProvider(EmbeddingProvider):
    """Zero-dependency multilingual sparse TF + character trigram L2-normalized embedding provider."""

    @property
    def provider_name(self) -> str:
        return "deterministic_sparse_local"

    def embed(self, text: str) -> dict[str, float]:
        tokens = tokenize_multilingual(text)
        if not tokens:
            return {}
        weights: dict[str, float] = {}
        for tok in tokens:
            weights[f"w:{tok}"] = weights.get(f"w:{tok}", 0.0) + 1.5
            # Add character trigrams for partial stem / Gujarati inflection matching
            if len(tok) >= 4:
                for i in range(len(tok) - 2):
                    tri = f"g:{tok[i : i + 3]}"
                    weights[tri] = weights.get(tri, 0.0) + 0.35
        norm = math.sqrt(sum(v * v for v in weights.values()))
        if norm == 0.0:
            return {}
        return {k: round(v / norm, 6) for k, v in weights.items()}


def cosine_similarity(vec_a: dict[str, float], vec_b: dict[str, float]) -> float:
    if not vec_a or not vec_b:
        return 0.0
    if len(vec_a) > len(vec_b):
        vec_a, vec_b = vec_b, vec_a
    dot = sum(v * vec_b.get(k, 0.0) for k, v in vec_a.items())
    return max(0.0, min(1.0, float(dot)))


class VectorStore(ABC):
    """Replaceable permission-aware vector retrieval abstraction."""

    @property
    @abstractmethod
    def backend_name(self) -> str: ...

    @abstractmethod
    def search(
        self,
        query_vector: dict[str, float],
        *,
        allowed_roles: set[str],
        top_k: int = 5,
        public_only: bool = False,
    ) -> list[RetrievedChunk]: ...


class SQLiteVectorStore(VectorStore):
    """SQLite-backed vector store enforcing caller-scoped RBAC filtering BEFORE similarity ranking."""

    def __init__(self, conn: sqlite3.Connection) -> None:
        self.conn = conn

    @property
    def backend_name(self) -> str:
        return "sqlite_vector_store"

    def search(
        self,
        query_vector: dict[str, float],
        *,
        allowed_roles: set[str],
        top_k: int = 5,
        public_only: bool = False,
    ) -> list[RetrievedChunk]:
        if not query_vector:
            return []
        where = "WHERE d.is_published = 1"
        if public_only:
            where += " AND d.visibility_tier = 'PUBLIC'"
        rows = self.conn.execute(
            f"""
            SELECT c.id AS chunk_id, c.doc_ref_id, c.chunk_text, c.language,
                   c.allowed_roles_json, c.embedding_json,
                   d.title AS doc_title, d.source_module, d.visibility_tier
            FROM ai_rag__embedding_chunk_meta c
            JOIN ai_rag__indexed_document_refs d ON d.id = c.doc_ref_id
            {where}
            """
        ).fetchall()

        scored: list[RetrievedChunk] = []
        caller_roles_upper = {r.upper() for r in allowed_roles}
        for r in rows:
            doc_roles = {str(x).upper() for x in json.loads(r["allowed_roles_json"])}
            # Strict permission filter BEFORE ranking (FR-AI-005)
            if "PUBLIC" not in doc_roles and not (doc_roles & caller_roles_upper):
                continue
            chunk_vec = json.loads(r["embedding_json"])
            score = cosine_similarity(query_vector, chunk_vec)
            if score > 0.0:
                scored.append(
                    RetrievedChunk(
                        chunk_id=r["chunk_id"],
                        doc_ref_id=r["doc_ref_id"],
                        doc_title=r["doc_title"],
                        source_module=r["source_module"],
                        visibility_tier=r["visibility_tier"],
                        language=r["language"],
                        chunk_text=r["chunk_text"],
                        score=round(score, 4),
                    )
                )

        scored.sort(key=lambda item: item.score, reverse=True)
        return scored[: max(1, top_k)]


class LLMProvider(ABC):
    """Replaceable LLM generation provider interface."""

    @property
    @abstractmethod
    def provider_name(self) -> str: ...

    @abstractmethod
    def generate_answer(
        self,
        *,
        query: str,
        context_chunks: list[RetrievedChunk],
        language: str,
    ) -> dict[str, Any]: ...


class SyntheticMockLLMProvider(LLMProvider):
    """Deterministic grounded extractive mock LLM with mandatory citations & EN/GU support (FR-AI-013)."""

    @property
    def provider_name(self) -> str:
        return "synthetic_mock"

    def generate_answer(
        self,
        *,
        query: str,
        context_chunks: list[RetrievedChunk],
        language: str,
    ) -> dict[str, Any]:
        if not context_chunks:
            return {"supported": False, "answer": "", "citations": []}

        q_tokens = set(tokenize_multilingual(query))
        selected_lines: list[str] = []
        citations: list[dict[str, Any]] = []

        for idx, chunk in enumerate(context_chunks, start=1):
            c_tokens = set(tokenize_multilingual(chunk.chunk_text))
            overlap = q_tokens & c_tokens
            if not overlap and chunk.score < 0.25:
                continue
            label = f"DOC-{idx}"
            excerpt = normalize_unicode(chunk.chunk_text).strip()
            if len(excerpt) > 260:
                excerpt = excerpt[:257].rstrip() + "..."
            selected_lines.append(f"[{label}] {excerpt}")
            citations.append(
                {
                    "citation_label": label,
                    "doc_ref_id": chunk.doc_ref_id,
                    "chunk_id": chunk.chunk_id,
                    "title": chunk.doc_title,
                    "source_module": chunk.source_module,
                    "relevance_score": chunk.score,
                }
            )

        if not citations:
            return {"supported": False, "answer": "", "citations": []}

        if language == "gu":
            prefix = "અધિકૃત યુનિવર્સિટી દસ્તાવેજોના આધારે માહિતી: "
        elif language == "hi":
            prefix = "अधिकृत विश्वविद्यालय दस्तावेजों के आधार पर जानकारी: "
        else:
            prefix = "Based on authorized university documents: "

        return {
            "supported": True,
            "answer": prefix + " ".join(selected_lines),
            "citations": citations,
        }


class FailingMockLLMProvider(LLMProvider):
    """Test helper provider simulating an upstream AI provider failure."""

    @property
    def provider_name(self) -> str:
        return "failing_mock"

    def generate_answer(
        self,
        *,
        query: str,
        context_chunks: list[RetrievedChunk],
        language: str,
    ) -> dict[str, Any]:
        raise AIProviderError("Simulated upstream AI provider timeout.")
