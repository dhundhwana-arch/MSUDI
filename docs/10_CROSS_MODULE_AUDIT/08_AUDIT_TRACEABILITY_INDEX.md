# MSU DI — AUDIT TRACEABILITY INDEX (`MSU-DI-AUDIT-001`)

> **Independent Architecture Audit & Honesty Notice:** MSU DI (**MSU Digital Infrastructure** — *ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.*) is an independent research, planning, and prototype-development project by Divyesh Bambhaniya contextualized for The Maharaja Sayajirao University of Baroda. It is **not** officially commissioned, approved, endorsed, or operated by The Maharaja Sayajirao University of Baroda. This is a **specification-level architecture audit** (`MSU-DI-AUDIT-001`, Phase 01) inspected against repository commit `dd5fbb5` (`main`). Zero runtime code has been deployed or penetration-tested, no existing module specifications (`MOD-02`–`MOD-20`) were modified, and all illustrative examples use 100% synthetic data.

## 1. End-to-End Workflow Dependencies Diagram

### Diagram 7 — Critical End-to-End Cross-Module Workflow Dependencies
```mermaid
flowchart LR
    W1["WF1: Applicant -> Student (MOD-02 -> MOD-03)"] --> W2["WF2: Registration -> Attendance (MOD-03 -> MOD-06)"]
    W2 --> W3["WF3: Attendance -> Exam Eligibility & Results (MOD-06 -> MOD-04)"]
    W1 --> W4["WF4: Fee & Scholarship Settlement (MOD-09 -> MOD-05 -> MOD-20 ACL)"]
    W1 --> W5["WF5: Campus Services (MOD-10 Hostel, MOD-11 Library, MOD-12 Help Desk)"]
    W3 --> W6["WF6: Graduation -> Alumni & Placement (MOD-04 -> MOD-16)"]
    W5 --> W7["WF7: Notifications (MOD-13) & Events (MOD-14)"]
    W6 --> W8["WF8: Analytics (MOD-18), Governance (MOD-17) & Audit (MOD-19)"]
```

## 2. Module-Level Requirements-to-Design Traceability Coverage

| Module | FR Range / Count | NFR Count | Workflow IDs | Business Rules | Entities | REST APIs | Traceability Status |
| :--- | :--- | :---: | :---: | :---: | :---: | :---: | :--- |
| `MOD-01` | `FR-AUTH-001`–`003` (Foundation) | Foundation | `0` | `0` | Unspecified | Unspecified | **Missing Standalone Spec (`AUD-FND-002`)** |
| `MOD-02` | `FR-ADMIT-001`–`055` (`55`) | `9` | `0` (prose only) | `11` | `19` | `27` | Missing `WF-*` IDs (`AUD-FND-012`); not in RTM (`AUD-FND-005`). |
| `MOD-03` | `FR-ACAD-001`–`064` (`64`) | `12` | `12` | `0` | `25` | `27` | Missing `BR-*` IDs (`AUD-FND-012`); not in RTM. |
| `MOD-04` | `FR-EXAM-001`–`075` (`75`) | `14` | `17` | `0` | `28` | `35` | Missing `BR-*` IDs; misindexed in `MOD-20` (`AUD-FND-001`). |
| `MOD-05` | `FR-FIN-001`–`076` (`76`) | `15` | `19` | `0` | `28` | `35` | Missing `BR-*` IDs; misindexed in `MOD-20` (`AUD-FND-001`). |
| `MOD-06` | `FR-ATT-001`–`074` (`74+`) | `15` | `17` | `0` | `26` | `30` | Missing `BR-*` IDs; untyped `student_id` (`AUD-FND-007`). |
| `MOD-07` | `FR-FAC-001`–`076` (`76+`) | `15` | `19` | `0` | `28` | `34` | Missing `BR-*` IDs; misindexed in `MOD-20` (`AUD-FND-001`). |
| `MOD-08` | `FR-DEPT-001`–`080` (`80`) | `13` | `18` | `8` | `26` | `36` | Strong internal traceability; misindexed in `MOD-20`. |
| `MOD-09` | `FR-SWF-001`–`096` (`96`) | `13` | `20` | `10` | `34` | `49` | Strong internal traceability; misindexed in `MOD-20`. |
| `MOD-10` | `FR-HCM-001`–`099` (`99`) | `13` | `24` | `10` | `38` | `52` | Strong internal traceability; schema label drift in `MOD-20`. |
| `MOD-11` | `FR-LIB-001`–`100` (`100`) | `13` | `25` | `10` | `40` | `55` | Strong internal traceability; flat `/catalogue` prefix. |
| `MOD-12` | `FR-HLP-001`–`100` (`100`) | `13` | `25` | `0` | `32` | `40` | Missing `BR-*` IDs; misindexed in `MOD-20`. |
| `MOD-13` | `FR-NTF-001`–`104` (`104`) | `14` | `26` | `0` | `34` | `46` | Missing `BR-*` IDs; `MOD-20` AI ref (`AUD-FND-003`). |
| `MOD-14` | `FR-EVT-001`–`100` (`100`) | `13` | `26` | `0` | `32` | `43` | `/opportunities` collision (`AUD-FND-004`); `MOD-20` AI ref. |
| `MOD-15` | `FR-RIM-001`–`104` (`104`) | `14` | `28` | `0` | `38` | `41` | Missing `BR-*` IDs; flat API prefixes (`AUD-FND-008`). |
| `MOD-16` | `FR-ALUM-001`–`096` (`96`) | `14` | `26` | `16` | `35` | `43` | `/opportunities` collision (`AUD-FND-004`); `MOD-20` AI ref. |
| `MOD-17` | `FR-ADMIN-*` / `FR-RESO-*` (`100`) | `14` | `30` | `25` | `40` | `44` | Strong internal traceability; dual FR prefix (`AUD-FND-016`). |
| `MOD-18` | `FR-ANALYTICS-001`–`100` (`100`) | `16` | `0` (13 pipelines) | `25` | `38` | `43` | Missing `WF-*` IDs (`AUD-FND-012`); `MOD-20` AI ref. |
| `MOD-19` | `FR-SEC-001`–`105` (`105`) | `12` | `24` | `26` | `46` | `44` | Strong internal traceability; `MOD-20` AI ref (`AUD-FND-003`). |
| `MOD-20` | `FR-INT-001`–`100` (`100`) | `12` | `28` | `20` | `39` | `50` | Strong internal traceability; Sections `30`–`33` misalignment (`AUD-FND-001`). |

## 3. Critical Missing Traceability Summary
1. **Top-Level RTM Disconnection:** `docs/02_REQUIREMENTS/REQUIREMENTS_TRACEABILITY.md` (`34` lines) currently traces only `v1.0.0` foundation `FR-AUTH-*` IDs and does not link any of the `1,720+` requirements across `MOD-02`–`MOD-20` (`AUD-FND-005`).
2. **Missing `MOD-01` & `ai_rag_service` Traceability Chains:** Neither `MOD-01` nor `ai_rag_service` has a dedicated requirement-to-entity-to-API-to-test chain (`AUD-FND-002`, `AUD-FND-003`).
3. **Validator Scope Limitation:** Passing `tools/project_validator.py --strict-clean` proves documentation syntax and link hygiene only—it does not verify requirement-to-test or cross-module contract traceability (`AUD-FND-015`).
