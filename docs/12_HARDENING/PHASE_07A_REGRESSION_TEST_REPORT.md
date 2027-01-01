# MSU DI — Phase 07A Regression Test Report

| Metadata | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-P7A-QA-001` |
| **Baseline Commit** | `5d5b3a2` -> Phase 07A Hardening |
| **Test Runner** | `python3 -B -m unittest discover -s tests -v` |
| **Validator** | `python3 -B tools/project_validator.py --strict-clean` |

---

## 1. Execution Summary

| Environment | Total Tests | Passed | Failed | Errors | Skipped | Validator Status |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Sandbox (Python 3.11 + FastAPI/httpx)** | **`41`** | **`41`** | `0` | `0` | **`0`** | **PASS (`0` errors, `0` warnings)** |
| **Termux (Stdlib-Only Expected)** | `41` | `40` | `0` | `0` | `1` (`test_fastapi_openapi_adapter_end_to_end`) | **PASS (`0` errors, `0` warnings)** |

> **Skipped Test Transparency:** Skipped tests are never counted as passed. On stdlib-only Termux environments without optional `fastapi`/`httpx`, `test_fastapi_openapi_adapter_end_to_end` is skipped by design; GitHub Actions CI installs `backend/requirements.txt` and executes all `41/41` tests with `0` skipped.

---

## 2. New Phase 07A Regression Tests (`tests/test_phase07a_hardening.py`)

| Test Method | Targeted Finding | Assertions Verified | Result |
| :--- | :---: | :--- | :---: |
| `test_01_p6_fnd_001_runbook_and_fastapi_factory_alignment` | `P6-FND-001` | Runbook Section 5 Option B references `build_fastapi_app`; `fastapi_app.py` exports `create_fastapi_app = build_fastapi_app`; live FastAPI OpenAPI schema includes `/api/v1/health`. | **PASS** |
| `test_02_p6_fnd_002_five_tables_wired_and_read_endpoints_zero_collisions` | `P6-FND-002` | `0` route collisions across all `123` routes; live `POST` + `GET` roundtrips for all `5` previously unreferenced tables; `200 OK` across all `15` `MOD-02`–`MOD-16` read endpoints; static check confirms `0` unreferenced tables remain among the `5`. | **PASS** |
| `test_03_p6_fnd_003_outbox_dispatcher_consumes_all_11_event_types_idempotently` | `P6-FND-003` | Enqueues all `11` emitted outbox event types; `POST /api/v1/integration/outbox/dispatch` dispatches all `11`, reduces `remaining_pending` to `0`, and returns `dispatched_count == 0` on immediate replay (strict idempotency). | **PASS** |
| `test_04_p6_fnd_004_sub_ai_01_readonly_facade_and_db_isolation` | `P6-FND-004` | Static check verifies `ai_rag/service.py` has zero references to `governance__policies` or `events__items`; `open_readonly_connection()` blocks `DELETE`/`INSERT` at SQLite engine level on both `:memory:` and file-backed DBs; `POST /api/v1/ai/index/sync` syncs via `source_facade: "MOD-20"`. | **PASS** |
| `test_05_p6_fnd_007_explicit_rbac_guards_reject_unauthorized_roles` | `P6-FND-007` | `STUDENT` receives `403` RFC 9457 Problem Details on `GET /api/v1/faculty/me/workspace`; `FACULTY` and `SYS_ADMIN` receive `403` on `POST /api/v1/placements/opportunities/{id}/apply`; `STUDENT` receives `201 Created`. | **PASS** |

---

## 3. Existing Suite Regression Check (`36/36` Unbroken)

All `36` pre-existing tests across `test_core_and_database.py`, `test_mod01_iam_and_api.py`, `test_batch02_modules_02_to_08.py`, `test_batch03_modules_09_to_16.py`, `test_batch04_modules_17_to_20.py`, `test_batch05_sub_ai_01_rag.py`, and `test_project_validator.py` passed with **zero failures and zero regressions**.
