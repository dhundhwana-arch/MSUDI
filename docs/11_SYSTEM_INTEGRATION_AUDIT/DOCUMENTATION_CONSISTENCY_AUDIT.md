# MSU DI — Documentation Consistency Audit (Phase 06)

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P6-DOC-001` |
| **Audit Scope** | Runbook, Implementation Tracker, Frozen Baseline `MSU-DI-REQ-BL-2.0.0`, Phase 01 Audit Trail |
| **Target Milestone** | `v0.5.0-backend-prototype` (`4583c7397e1d10a1fc71063aeabec5d01d92c1b0`) |
| **Requirements Baseline** | `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`) |
| **Audit Mode** | Read-Only — Zero existing documentation modifications |

---

## 1. Executive Summary

The MSU DI documentation hierarchy (`docs/01_VISION/` through `docs/10_BASELINE_AND_GOVERNANCE/`) remains intact and strictly compliant with `MSU-DI-REQ-BL-2.0.0` (`v2.0.0-requirements-baseline`). All frozen requirements documents, change-control policies, and historical Phase 01 audit records are untouched and verifiable.

However, two documentation-to-code discrepancies were confirmed in the operational and roadmap docs introduced during Batches 01–05:
1. **`P6-FND-001` (P1 — Confirmed Runbook Startup Defect):** `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md` Section 5 Option B instructs developers/operators to launch the ASGI server via `uvicorn backend.msudi.api.fastapi_app:create_fastapi_app --factory`, whereas the actual factory function in `backend/msudi/api/fastapi_app.py:19` is named `build_fastapi_app`. Running the documented command fails immediately with `AttributeError`.
2. **`P6-FND-010` (P2 — Implementation Tracker Scope Framing):** `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md` marks `WS-05` as `"Complete (20/20 Modules)"` without distinguishing full prototype cores (`MOD-01`, `MOD-17`–`MOD-20`, `SUB-AI-01`) from vertical slices (`MOD-02`–`MOD-16`) relative to full frozen SRS functional requirement counts.

---

## 2. Document-by-Document Consistency Verification

| Document / Artifact | Expected Alignment | Verified Audit Status | Finding ID |
| :--- | :--- | :--- | :---: |
| **`docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md`** | CLI/Uvicorn commands must execute cleanly against `backend/` | **Defect:** Section 5 Option B references `create_fastapi_app` instead of `build_fastapi_app` (`fastapi_app.py:19`). | `P6-FND-001` (P1) |
| **`docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md`** | Accurate distinction between prototype slices vs. full SRS completion | **Framing Gap:** `WS-05` labeled `"Complete (20/20 Modules)"` without vertical-slice depth qualifier for `MOD-02`–`MOD-16`. | `P6-FND-010` (P2) |
| **`docs/04_DATABASE/SQLITE_POSTGRESQL_COMPATIBILITY.md`** | Accurate reflection of SQLite schema & Postgres migration rules | **Consistent:** Portable types followed; physical FKs & index additions needed before Postgres cutover (`P6-FND-008`). | — |
| **Frozen Baseline (`v2.0.0-requirements-baseline`)** | Immutable since commit `901df971dc747e16af4068539174490613dde0ba` | **Verified Intact:** Zero unauthorized edits to frozen requirements or historical tags (`v1.0.0`, `v1.1.0-mod02`, `v2.0.0-requirements-baseline`). | — |
| **Phase 01 Audit Trail (`AUD-FND-*`)** | Open Phase 01 findings & observations preserved transparently | **Verified Intact:** Preserved Phase 01 open P2 findings (`AUD-FND-012`, `015`/`COR-08` deferred, `016`) and `2` observations (`AUD-FND-018`, `019`) remain cleanly tracked and untouched. | `P6-OBS-001` (OBS) |

---

## 3. Recommended Documentation Updates (Phase 07)

1. Update `docs/07_OPERATIONS/PROTOTYPE_DEVELOPER_AND_ADMIN_RUNBOOK.md` Section 5 Option B to `uvicorn backend.msudi.api.fastapi_app:build_fastapi_app --factory` (or add a backward-compatible `create_fastapi_app = build_fastapi_app` alias in `fastapi_app.py` alongside the runbook fix).
2. Annotate `docs/08_ROADMAP/IMPLEMENTATION_TRACKER.md` with an explicit **Implementation Depth** column separating **Full Prototype Core** (`MOD-01`, `MOD-17`–`20`, `SUB-AI-01`) from **Vertical Slice** (`MOD-02`–`16`) and linking to the Phase 06 Findings Register (`P6-FND-002`, `P6-FND-003`).
