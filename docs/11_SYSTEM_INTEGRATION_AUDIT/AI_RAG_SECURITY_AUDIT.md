# MSU DI — AI / RAG Security & Boundary Audit (`SUB-AI-01`)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-AI-001` |
| **Audit Scope** | `SUB-AI-01` (`backend/msudi/modules/ai_rag/`), `V005` Schema, `FR-AI-001`–`FR-AI-012` |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Zero AI/RAG code modifications |

---

## 1. Executive Summary

`SUB-AI-01` (`backend/msudi/modules/ai_rag/service.py`, `779` lines; `providers.py`; `routes.py`) implements a **strictly read-only (at the application layer), permission-aware, citation-grounded University AI Assistant** with deterministic local embedding/LLM provider abstractions, prompt-injection defense, RBAC document visibility filtering (`public`, `student`, `faculty`, `staff`, `admin`), and mandatory source citations.

All functional and security tests in `tests/test_batch05_sub_ai_01_rag.py` pass (`100%`). However, the Phase 06 audit identified **one P1 architectural/security boundary gap** and **one P2 scalability limit**:
1. **`P6-FND-004` (P1 — Architectural/Security Boundary):** `SUB-AI-01` shares the single writable `app.db.connection` and directly executes `SELECT` queries against `governance__policies` and `events__items` inside `sync_public_sources()` instead of enforcing read-only isolation at the database connection level (`mode=ro`) or consuming a `MOD-20` read-only service facade as specified in `FR-AI-001`.
2. **`P6-FND-009` (P2 — Retrieval Scalability):** `SQLiteVectorStore.search()` (`backend/msudi/modules/ai_rag/providers.py:92-132`) loads all candidate chunk embeddings as JSON blobs into Python memory and computes cosine similarity via an `O(N)` full-table scan.

---

## 2. Read-Only & Data-Isolation Boundary Verification

```mermaid
flowchart LR
    User["Authenticated User (JWT + Roles)"] --> AIRoutes["SUB-AI-01 Routes (/api/v1/ai/*)"]
    AIRoutes --> Guard["Prompt Injection & RBAC Visibility Filter"]
    Guard --> VectorStore["SQLiteVectorStore (ai__chunks / ai__embeddings)"]
    Sync["sync_public_sources()"] -.->|"P6-FND-004: Direct SQL on shared RW conn"| Gov["governance__policies & events__items"]
    Guard -->|"Read-only grounded answer + citations"| User
    AIRoutes -->|"Audit & Telemetry Write"| QueryLog["ai__query_logs / audit_logs"]
```

| Requirement | Expected Boundary (`MSU-DI-REQ-BL-2.0.0`) | Observed Implementation | Status |
| :--- | :--- | :--- | :--- |
| **`FR-AI-001` Read-Only Guarantee** | AI subsystem must never mutate core academic, financial, or IAM records. | Application layer exposes zero write paths to domain tables; write operations are restricted to `ai__*` index/telemetry tables. **However, DB connection is shared writable (`P6-FND-004`).** | **Partial (P1 Finding)** |
| **RBAC Visibility Filtering** | Users only retrieve chunks matching their role visibility scope. | `service.py` filters chunks by `visibility_scope` against the caller's verified JWT roles before context assembly. | **Pass** |
| **PII & Secret Exclusion** | No student PII, grades, financial records, or credentials indexed. | Ingestion allowlists only institutional policy, handbook, and public event metadata; PII redaction/rejection tests pass. | **Pass** |
| **Prompt Injection Defense** | Reject or neutralize system-prompt override, role-escalation, and tool-execution attempts. | Pattern-based injection guard detects and blocks adversarial instructions before LLM invocation and logs the security event. | **Pass** |
| **Grounded Citation Enforcement** | Every answer must cite retrieved document IDs/chunks or abstain when evidence is absent. | Deterministic grounded responder attaches explicit document/chunk citations and returns an abstention message when no relevant chunks meet threshold. | **Pass** |
| **Auditability** | Every AI query and ingestion/sync event is logged. | Persists query metadata in `ai__query_logs` and writes tamper-evident `audit_logs` records. | **Pass** |

---

## 3. Provider Abstraction & Retrieval Performance (`P6-FND-009`)

- **Pluggable Providers (`backend/msudi/modules/ai_rag/providers.py`):** Clean interface separation between `EmbeddingProvider`, `VectorStore`, and `LLMProvider`, allowing offline deterministic testing without external API keys or network calls.
- **Scalability Bottleneck:** `SQLiteVectorStore.search()` (`providers.py:92-132`) performs `SELECT ... FROM ai__embeddings` and deserializes JSON float arrays in Python for every query (`O(N)` memory and CPU). While fast for prototype corpora (`< 5,000` chunks), university-scale document repositories (`100,000+` chunks across decades of circulars, syllabi, and statutes) will require migration to PostgreSQL `pgvector` with `HNSW` indexing or a dedicated vector store.

---

## 4. Recommended Remediation (Phase 07+)

1. **Enforce DB-Level Read-Only Boundary (`P6-FND-004`):** Route `sync_public_sources()` through a read-only `MOD-20` internal facade or open a dedicated SQLite `file:...?mode=ro` connection (and a `SELECT`-only PostgreSQL role in staging/production) for any cross-module reads.
2. **Adopt Indexed Vector Search (`P6-FND-009`):** Implement a `PgVectorStore` adapter behind the existing `VectorStore` interface when migrating to PostgreSQL, keeping `SQLiteVectorStore` strictly for local development and CI unit tests.
