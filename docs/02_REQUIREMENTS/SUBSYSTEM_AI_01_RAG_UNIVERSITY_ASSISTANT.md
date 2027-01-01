# MSU DI — SUB-AI-01: SUPPORTING AI/RAG UNIVERSITY ASSISTANT SUBSYSTEM SPECIFICATION

> **Independent Research, Planning & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. Authored under **Phase 02 Harmonization (`COR-04`, resolving `AUD-FND-003`)** per explicit Project Owner condition: designated **`SUB-AI-01`** (Supporting AI/RAG Subsystem, **not** `MOD-21`), preserving the 20-module core series (`MOD-01`–`MOD-20`) with `MOD-20` dedicated strictly to Integration, Interoperability & API Gateway Management. Operates strictly in `SYNTHETIC_ONLY` mock mode during prototyping.

## 1. Document Control

| Attribute | Value |
| :--- | :--- |
| **Project Name** | MSU DI — MSU Digital Infrastructure |
| **Subsystem Identifier** | `SUB-AI-01` — Supporting AI/RAG University Assistant Subsystem (`ai_rag_service`, NOT `MOD-21`) |
| **Harmonization Reference** | Phase 02 Correction `COR-04` (resolves `AUD-FND-003` from `MSU-DI-AUDIT-001`) |
| **Target File** | `docs/02_REQUIREMENTS/SUBSYSTEM_AI_01_RAG_UNIVERSITY_ASSISTANT.md` |
| **Document Version** | `1.0.0` |
| **Effective Date** | `01 January 2027` |
| **Developer / Project Owner** | Divyesh Bambhaniya |
| **Logical Storage Schema** | `ai_rag` (index metadata, citation logs, synthetic fixtures only — zero master PII tables) |
| **Canonical API Prefix** | `/api/v1/ai/*` (mediated exclusively through `MOD-20` API Gateway) |
| **UI/UX Status** | Strictly deferred — zero UI mockups or frontend code |

## 2. Architectural Role & Strict Isolation Guarantees

Per `docs/03_ARCHITECTURE/SYSTEM_ARCHITECTURE.md` and `MOD-20` (`FR-INT-027`), `SUB-AI-01` (`ai_rag_service`) is an **isolated, optional, read-only supporting subsystem**:
- Connects to core MSU DI modules (`MOD-03`, `MOD-11`, `MOD-12`, `MOD-14`, `MOD-15`, `MOD-16`, `MOD-17`, `MOD-18`) **exclusively** through `MOD-20` scoped read-only APIs and event feeds.
- Holds **zero direct database connections** and **zero write privileges** to any `MOD-01`–`MOD-19` schema.
- Enforces `MOD-19` PII redaction, consent verification, and safety auditing on every query.
- Degrades cleanly: disabling `SUB-AI-01` has zero impact on core university operations.

### Diagram 2.1 — `SUB-AI-01` Isolated Read-Only RAG Boundary
```mermaid
flowchart LR
    USR["Authorized User (EN / GU / HI)"] --> GW["MOD-20 API Gateway (/api/v1/ai/*)"]
    GW -->|"Verified Claims + PII Scrub + Rate Limit"| AI["SUB-AI-01: ai_rag_service (Read-Only)"]
    AI -->|"Scoped Read-Only Feeds Only"| FEEDS["MOD-03, MOD-11, MOD-12, MOD-14, MOD-15, MOD-17, MOD-18"]
    AI -->|"SYNTHETIC_ONLY Mock Default"| LLM["LLM / Embedding Adapter (MOD-20 ACL)"]
    AI -->|"Redacted Safety & Citation Telemetry"| M19["MOD-19: Security & Audit"]
```

## 3. Functional Requirements (`FR-AI-001` to `FR-AI-015`)

| Requirement ID | Title | Specification Summary | Priority |
| :--- | :--- | :--- | :---: |
| `FR-AI-001` | Strictly Read-Only Downstream Access | `SUB-AI-01` shall operate strictly with read-only scopes mediated by `MOD-20` (`/api/v1/ai/*`) and shall never hold direct write access to `MOD-01`–`MOD-19` tables. | `Must Have` |
| `FR-AI-002` | Multilingual Query & Response Support (EN / GU / HI) | Support natural-language queries and grounded responses in English, Gujarati, and Hindi using UTF-8 (`NFC`) preservation. | `Must Have` |
| `FR-AI-003` | Mandatory Grounded Citation Policy | Every factual institutional answer produced by `SUB-AI-01` shall include explicit source document/policy citations; ungrounded claims shall trigger safe abstention. | `Must Have` |
| `FR-AI-004` | Zero Confidential & Unpublished Leakage | Index strictly `PUBLIC` or caller-authorized `PUBLISHED` documents; unpublished exam papers (`MOD-04`), confidential research disclosures (`MOD-15`), and draft governance resolutions (`MOD-17`) are permanently excluded. | `Must Have` |
| `FR-AI-005` | Caller-Scoped RBAC/ABAC Retrieval Filtering | Propagate verified `MOD-01` user claims via `MOD-20` so vector/hybrid retrieval filters chunks strictly to documents the requesting principal is authorized to read. | `Must Have` |
| `FR-AI-006` | Human-in-the-Loop Advisory Assistance (`MOD-12`) | Provide optional advisory ticket classification and long-thread (`>= 5` messages) summaries for `MOD-12` Help Desk staff requiring explicit human confirmation before action. | `Should Have` |
| `FR-AI-007` | Public Discovery Assistance (`MOD-14`, `MOD-15`, `MOD-17`) | Consume strictly filtered read-only discovery feeds for verified campus events/opportunities (`MOD-14`), public research outputs (`MOD-15`), and published policies (`MOD-17`). | `Should Have` |
| `FR-AI-008` | Approved Aggregate KPI Q&A (`MOD-18`) | Query strictly pre-approved, anonymized aggregate KPI views from `MOD-18` without ever accessing raw student-level OLTP records. | `Should Have` |
| `FR-AI-009` | Privacy-Preserving Career & Mentor Guidance (`MOD-16`) | Support opt-in, consent-verified (`MOD-19`) career guidance without exposing restricted personal student data to external LLM providers. | `Could Have` |
| `FR-AI-010` | PII Scrubbing Before External LLM Calls (`MOD-19`) | Automatically redact names, PRNs, phone numbers, emails, and government IDs prior to any external LLM/embedding provider invocation. | `Must Have` |
| `FR-AI-011` | Prompt-Injection & Jailbreak Guardrails | Apply input/output policy filters detecting prompt-injection attempts and rejecting unauthorized tool/data exfiltration requests. | `Must Have` |
| `FR-AI-012` | Outbound Token & Cost Budget Enforcement (`MOD-20`) | Enforce daily/monthly LLM token and API call caps via `MOD-20` `OutboundBudgetPolicy` (`FR-INT-094`). | `Must Have` |
| `FR-AI-013` | Synthetic-Only Mock LLM & Embedding Mode | Operate with deterministic local `SyntheticMockLlmAdapter` during research and prototype testing with zero live external LLM calls. | `Must Have` |
| `FR-AI-014` | Graceful Fallback When AI Subsystem Is Disabled | All core MSU DI modules (`MOD-01`–`MOD-20`) shall continue operating at 100% core functionality if `SUB-AI-01` is disabled or circuit-open. | `Must Have` |
| `FR-AI-015` | Auditable Query & Safety Telemetry to MOD-19 | Emit redacted query metadata (actor, scopes, retrieved source IDs, latency, safety-filter outcomes—never raw sensitive prompts) to `MOD-19`. | `Must Have` |

## 4. Conceptual Data Model (`ai_rag` Logical Schema — 6 Metadata Entities)

| # | Entity | Primary Key | Purpose | Classification |
| :--- | :--- | :--- | :--- | :--- |
| `01` | **`KnowledgeCollection`** | `collection_id` (UUID) | Tracks approved read-only source feeds (`MOD-14`, `MOD-15`, `MOD-17`, `MOD-18`). | Internal Operational |
| `02` | **`IndexedDocumentRef`** | `doc_ref_id` (UUID) | Stores source module, canonical object ID, SHA-256 checksum, and visibility tier. | Internal Operational |
| `03` | **`EmbeddingChunkMeta`** | `chunk_id` (UUID) | Stores chunk offset, language tag (`en`/`gu`/`hi`), and access scope tags. | Internal Operational |
| `04` | **`RagQueryLog`** | `query_log_id` (UUID) | Stores redacted query metadata, `correlation_id`, latency, and safety outcome (zero PII). | Internal Operational |
| `05` | **`CitationReference`** | `citation_id` (UUID) | Links generated answer IDs to verified `IndexedDocumentRef` records. | Internal Operational |
| `06` | **`SafetyGuardrailEvent`** | `guardrail_event_id` (UUID) | Records blocked prompt-injection or PII-redaction triggers forwarded to `MOD-19`. | Internal Security |

## 5. Conceptual REST API Specification (`/api/v1/ai/*` — 6 Endpoints)

| # | Method | Path | Purpose | Required Scope |
| :--- | :---: | :--- | :--- | :--- |
| `01` | `POST` | `/api/v1/ai/query` | Submit a multilingual RAG query with caller-scoped retrieval and citations | `ai:query:execute` |
| `02` | `POST` | `/api/v1/ai/helpdesk/classify` | Advisory ticket classification & summary for `MOD-12` (human-in-the-loop) | `ai:helpdesk:assist` |
| `03` | `POST` | `/api/v1/ai/discovery/search` | Semantic search over strictly `PUBLIC`/`PUBLISHED` feeds (`MOD-14`, `MOD-15`, `MOD-17`) | `ai:discovery:read` |
| `04` | `GET` | `/api/v1/ai/sources` | List indexed public/authorized knowledge collections and freshness timestamps | `ai:sources:read` |
| `05` | `POST` | `/api/v1/ai/index/sync` | Trigger read-only incremental re-indexing of approved public documents | `ai:index:admin` + MFA |
| `06` | `GET` | `/api/v1/ai/health` | Check `SUB-AI-01` readiness, mock/provider mode, and budget status | `ai:health:read` |

## 6. Document Revision History

| Version | Date | Author | Summary |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `2027-01-01` | Divyesh Bambhaniya | Initial specification for `SUB-AI-01` (Supporting AI/RAG Subsystem, not `MOD-21`) authored under Phase 02 Harmonization (`COR-04`, resolving `AUD-FND-003`). |
