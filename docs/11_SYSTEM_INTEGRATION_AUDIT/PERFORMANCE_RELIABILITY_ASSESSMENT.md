# MSU DI — Performance & Reliability Assessment (Phase 06)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-PERF-001` |
| **Audit Scope** | Concurrency, Query Complexity, Vector Search Scaling, State Durability, Observability |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Static & architectural assessment (no fabricated benchmarks) |

---

## 1. Executive Summary & Honesty Statement

> **Benchmark Transparency (`P6-OBS-002`):** Zero automated concurrency, latency, or load benchmarks currently exist in the repository. All `36` existing tests are single-threaded functional/security tests. Therefore, this assessment reports **verified code-level complexity and concurrency bottlenecks** rather than fabricated throughput or p99 latency numbers. **The prototype is NOT production-ready** for live university traffic (`50,000+` concurrent students/staff) until PostgreSQL migration, connection pooling, indexing, and load testing are completed.

---

## 2. Confirmed Performance & Reliability Bottlenecks

| Area | Location | Observed Behavior | Scale Impact | Finding ID |
| :--- | :--- | :--- | :--- | :---: |
| **Shared SQLite Connection & Audit Chain Race** | `backend/msudi/db/connection.py:23`, `backend/msudi/core/audit.py:72-93` | Single shared `sqlite3.Connection(check_same_thread=False)` with no write mutex or `BEGIN IMMEDIATE` transaction wrapping `audit_logs` hash chaining. | Under concurrent FastAPI/Uvicorn writes, threads can contend on cursors (`ProgrammingError`/`OperationalError: database is locked`) or read identical `prev_hash` values, breaking tamper-evident chain verification. | `P6-FND-005` (P2) |
| **Unindexed Correlated Analytics Subqueries** | `backend/msudi/modules/institutional_core/services.py:512-527` (`MOD-18` `department_metrics`) | Executes `3` correlated subqueries per department row over `academic__programs(department_id)`, `academic__courses(program_id)`, and `academic__student_profiles(program_id)` with zero secondary indexes on those FK columns. | Degrades to `O(D * N)` repeated full-table scans as departments and student profiles scale. | `P6-FND-008` (P2) |
| **`O(N)` Python Vector Scan** | `backend/msudi/modules/ai_rag/providers.py:92-132` (`SQLiteVectorStore.search`) | Fetches all candidate embedding rows, parses JSON arrays in Python, and computes cosine similarity linearly. | Acceptable for prototype (`< 5,000` chunks); saturates CPU/memory at university document scale (`100,000+` chunks). | `P6-FND-009` (P2) |
| **Ephemeral In-Memory Security State** | `backend/msudi/core/security.py:105-119` | HS256 JWT signing keys and login brute-force rate-limit counters live solely in process memory. | Any process restart invalidates all active JWTs and resets rate-limit lockouts; prevents multi-worker horizontal scaling (`uvicorn --workers N`). | `P6-FND-009` (P2) |
| **Unconsumed Event Outbox Backlog** | `event_outbox` (`9/11` event types unconsumed) | Events are durably persisted in `event_outbox`, but `9` of `11` event types have no polling/dispatch worker. | Unprocessed rows accumulate indefinitely in `event_outbox` unless a dispatcher/archiver runs. | `P6-FND-003` (P1) |

---

## 3. Reliability & Operational Readiness Checklist (Pre-Staging Gate)

| Capability | Current Prototype (`v0.5.0`) | Required for Staging / Pilot |
| :--- | :--- | :--- |
| **Database Engine** | Embedded SQLite (single connection) | PostgreSQL 16+ with connection pool (`psycopg_pool` / SQLAlchemy) & `pgvector` |
| **Concurrency Safety** | Single-threaded test verified only | Write serialization / row-level locking + concurrent ASGI stress test suite |
| **Horizontal Scaling** | Single process only (in-memory keys/rate limits) | Shared KMS/Vault signing keys (RS256/EdDSA) + Redis rate limiting |
| **Observability** | Structured audit logs & `/health` endpoint | OpenTelemetry traces, Prometheus metrics, `/ready` DB health probe |
| **Migration Safety** | Forward-only `V001`–`V005` | Checksum validation + reversible `down` migrations / Alembic (`P6-FND-012`) |
| **Load Verification** | None (`P6-OBS-002`) | `k6` / `locust` benchmark suite validating p95/p99 SLOs under peak exam/admission load |
