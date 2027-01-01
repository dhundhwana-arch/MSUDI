# MODULE 13 — NOTIFICATIONS & COMMUNICATION MANAGEMENT (MOD-13)

**Project:** MSU DI — MSU Digital Infrastructure (`ONE UNIVERSITY. ONE DIGITAL INFRASTRUCTURE.`)
**Institution Context:** The Maharaja Sayajirao University of Baroda (Independent Research, Planning & Prototype Development — Not Officially Endorsed)
**Development ID:** `MSU-DI-DEV-013`
**Target File:** `docs/02_REQUIREMENTS/MODULE_13_NOTIFICATIONS_COMMUNICATION.md`
**Version:** `1.0.0`
**Date:** `01 January 2027`
**Developer & Project Owner:** Divyesh Bambhaniya
**Repository:** `https://github.com/dhundhwana-arch/MSUDI` (`main`)

## 1. Document Control

| Field | Value |
| :--- | :--- |
| **Document ID** | `MSU-DI-SRS-MOD-13` |
| **Development ID** | `MSU-DI-DEV-013` |
| **Module Name** | MOD-13 — Notifications & Communication Management |
| **Version** | `1.0.0` |
| **Status** | Independent Research, Planning & Prototype Specification (`Draft — Pending Institutional Review`) |
| **Effective Date** | `01 January 2027` |
| **Author & Owner** | Divyesh Bambhaniya |
| **Evidence Baseline** | Repository `origin/main` (Foundation `v1.0.0`, `WP-001`, `MOD-02`–`MOD-12`), CloudEvents v1.0.2, IETF RFC 9457, TRAI TCCCPR 2018, OWASP Cheat Sheet Series, DPDP Act 2023, Public `msubaroda.ac.in` Contact Disclosures |
| **Target Schema** | PostgreSQL `notifications` schema (with SQLite local Termux test parity) |
| **API Prefix** | `/api/v1/notifications/events/*`, `/api/v1/notifications/*`, `/api/v1/notifications/templates/*`, `/api/v1/notifications/announcements/*`, `/api/v1/notifications/channels/*` |
| **UI / Visual Scope** | Strictly Excluded (Backend, Event Orchestration, Data, API, Security & Reliability Architecture Only) |

### Version History

| Version | Date | Author | Summary of Changes |
| :--- | :--- | :--- | :--- |
| `1.0.0` | `01 January 2027` | Divyesh Bambhaniya | Initial complete enterprise-grade Software Requirements Specification (SRS) for MOD-13 Notifications & Communication Management aligned with Foundation `v1.0.0` and `MOD-02`–`MOD-12`. |

## 2. Executive Summary

MOD-13 (**Notifications & Communication Management**) is the centralized, provider-independent, policy-governed communication orchestration backbone of **MSU DI**. Across `MOD-01` through `MOD-20`, university subsystems continuously emit time-sensitive academic, examination, financial, attendance, hostel, library, helpdesk, and security events. Allowing individual modules to embed SMTP credentials, SMS gateway integrations, ad-hoc message templates, or bulk broadcast scripts creates security risks, inconsistent messaging, spam abuse, and fragmented audit trails.

MOD-13 enforces a single deterministic orchestration principle: **ONE EVENT → POLICY-BASED ROUTING → APPROVED MESSAGE → CHANNEL DELIVERY → DELIVERY TRACKING → AUDITABLE RECORD**. Grounded in `CloudEvents v1.0.2` (`SRC-NTF-001`), `IETF RFC 9457` (`SRC-NTF-002`), `TRAI TCCCPR 2018` (`SRC-NTF-003`), `OWASP XSS/Injection Prevention` (`SRC-NTF-004`), and `DPDP Act 2023` (`SRC-NTF-005`), MOD-13 delivers:

1. **14-Stage Event-to-Delivery Orchestration Pipeline:** Authenticated event ingestion, JSON Schema validation, normalization, policy evaluation, authorized recipient resolution, preference/consent checks, versioned multilingual (`English`, `Gujarati`, `Hindi`) template rendering, priority scheduling, transactional outbox queuing, provider-agnostic channel adapters, retry/dead-letter handling, and tamper-evident auditing.
2. **Channel-Agnostic Adapter Layer & Honest Delivery Semantics:** Configurable adapters for `EMAIL`, `SMS`, `IN_APP`, `PUSH`, and future approved messaging platforms, explicitly distinguishing `PROVIDER_ACCEPTED` from `DELIVERED`, `READ`, and `ACKNOWLEDGED` without falsely claiming receipt or exactly-once external delivery.
3. **Authorized Institutional Announcements:** Dual-control (`SoD-NTF-02`) drafting, audience scoping, approval, scheduled publication, and cancellation for official university notices without permitting unrestricted mass messaging.
4. **Zero-Leakage Privacy & Strict Module Boundaries:** Source modules (`MOD-01`–`MOD-12`, `MOD-15`, `MOD-17`, `MOD-19`, `MOD-20`) retain 100% ownership of business records and business decisions; MOD-13 prohibits passwords, raw OTPs in logs, payment credentials, raw exam marks, full welfare dossiers, or forensic security details from ever entering notification bodies or lock-screen previews.
5. **Implementation-Ready Specification:** `104` testable functional requirements (`FR-NTF-001`–`FR-NTF-104`), `14` non-functional requirements (`NFR-NTF-001`–`NFR-NTF-014`), `12` RBAC roles (`RL-N01`–`RL-N12`) with `4` SoD rules, `34` conceptual entities in the `notifications` schema, `46` REST API endpoints, `26` detailed workflows (`WF-NTF-01`–`WF-NTF-26`), `4` Mermaid diagrams, `16` analytics metrics, `22` synthetic test scenarios (`Planned`), and `12` open institutional research questions.

## 3. Purpose and Objectives

| Objective ID | Objective Statement | Verification Mechanism |
| :--- | :--- | :--- |
| `OBJ-NTF-01` | Centralize all university event-driven notifications and institutional announcements behind authenticated, schema-validated, policy-governed APIs. | `FR-NTF-001`–`FR-NTF-020`, `TS-NTF-001`–`TS-NTF-005` |
| `OBJ-NTF-02` | Decouple business modules from external email/SMS/push providers through a clean Channel Adapter interface and transactional outbox. | `FR-NTF-055`–`FR-NTF-076`, `TS-NTF-012`–`TS-NTF-017` |
| `OBJ-NTF-03` | Guarantee multilingual (`English`, `Gujarati`, `Hindi`), injection-safe, approval-gated message rendering with deterministic language fallback. | `FR-NTF-037`–`FR-NTF-046`, `TS-NTF-007`–`TS-NTF-008` |
| `OBJ-NTF-04` | Respect user preferences, quiet hours, and consent for optional notices while guaranteeing delivery of policy-mandated institutional and security alerts. | `FR-NTF-047`–`FR-NTF-054`, `TS-NTF-009`–`TS-NTF-011` |
| `OBJ-NTF-05` | Prevent unauthorized bulk messaging, template injection, lock-screen PII leaks, and retry storms through rate limiting, SoD approvals, circuit breakers, and DLQs. | `FR-NTF-077`–`FR-NTF-104`, `TS-NTF-018`–`TS-NTF-021` |
| `OBJ-NTF-06` | Provide accurate, channel-honest delivery tracking and privacy-preserving aggregate analytics for `MOD-18` and operational monitoring. | `FR-NTF-095`–`FR-NTF-104`, Section 24 |

## 4. Scope

MOD-13 encompasses:
1. Event Producer registration, authentication, and CloudEvents-aligned schema validation.
2. Notification Policy Engine mapping registered event types to channels, priorities, mandatory/optional flags, retry rules, and quiet-hour overrides.
3. Dynamic & direct Recipient Resolution referencing `MOD-01`, `MOD-03`, `MOD-07`, `MOD-08`, `MOD-10`, and `MOD-11` without duplicating identity masters.
4. Version-controlled multilingual (`en`, `gu`, `hi`, extensible) Notification Template lifecycle (`DRAFT` → `UNDER_REVIEW` → `APPROVED` → `PUBLISHED` → `RETIRED`) with strict variable validation and escaping.
5. User Notification Preferences, quiet hours, digest grouping, and auditable consent records.
6. Provider-independent Channel Adapters (`EMAIL`, `SMS`, `IN_APP`, `PUSH`, and extensible future channels) with secure vault credential references.
7. 14-state Delivery Orchestration (`CREATED` through `DEAD_LETTER`), scheduling, exponential backoff retries, circuit breakers, and controlled dead-letter replay.
8. Dual-control Institutional Announcement authoring, audience targeting, scheduling, publication, and cancellation.
9. Immutable hash-chained audit logging, delivery receipts, and privacy-preserving operational analytics (`MOD-18` feed).

## 5. Out-of-Scope

1. **Frontend & Visual Design:** Zero HTML/CSS/JS UI components, inbox layouts, push-card styling, or visual themes.
2. **Live External Provider Integrations & Credentials:** No live SMTP, SMS/DLT, FCM/APNs, or WhatsApp API keys or vendor contracts; prototype uses sandbox/mock adapters only.
3. **Source Module Business Logic:** MOD-13 never evaluates admission eligibility (`MOD-02`), marks/results (`MOD-04`), fee balances (`MOD-05`), attendance percentages (`MOD-06`), welfare eligibility (`MOD-09`), or helpdesk ticket workflows (`MOD-12`).
4. **Two-Way Chat / Conversational Messaging:** Interactive real-time chat or helpdesk ticket replies belong to `MOD-12` or dedicated messaging systems, not MOD-13.
5. **Cybersecurity Incident Adjudication:** Threat detection and incident response belong to `MOD-19`; MOD-13 only dispatches authorized security alerts.

## 6. Assumptions and Constraints

| ID | Assumption / Constraint | Evidence Class | Impact |
| :--- | :--- | :---: | :--- |
| `ASM-NTF-01` | No official MSUB SMS gateway, SMTP relay, DLT entity ID, or push notification provider contract is publicly disclosed (`E3`); all provider configurations in MOD-13 are abstract adapter contracts (`E4`). | `E3`/`E4` | Institution must bind approved vendor adapters prior to production. |
| `ASM-NTF-02` | Public MSUB pages confirm official web contact `info@msubaroda.ac.in` and Facilitation Centre telephone `0265-2795555` (`SRC-NTF-006`); no official institutional notification SLA or consent policy is published. | `E1`/`E3` | All SLA, quiet-hour, and consent defaults are configurable proposals (`E4`). |
| `ASM-NTF-03` | Indian institutional SMS delivery requires TRAI TCCCPR 2018 DLT header and template registration (`SRC-NTF-003`); MOD-13 templates therefore include optional `external_dlt_template_id` and `sender_header_code` metadata. | `E1`/`E4` | Enables seamless regulatory compliance when SMS goes live. |
| `ASM-NTF-04` | Initial prototype runs inside the Python 3 / FastAPI modular monolith with PostgreSQL `notifications` schema and SQLite local Termux parity (internal DB-backed transactional outbox and worker queue rather than requiring Kafka/RabbitMQ on Termux). | `E4` | Keeps local testing zero-Docker while preserving clean broker upgrade seams. |
| `ASM-NTF-05` | All test identities, email addresses (`*.example.invalid`), phone numbers (`+91-90000-00000` synthetic range), and device tokens are 100% synthetic. | `E4` | Zero real user contact PII permitted in prototype environments. |

## 7. Architecture Overview

### 7.1 14-Stage Logical Orchestration Pipeline

```mermaid
flowchart TD
    S1["1. Module Event (MOD-01..MOD-20)"] --> S2["2. Event Validation (Auth + Schema + Dedup)"]
    S2 --> S3["3. Event Normalization (Canonical Envelope)"]
    S3 --> S4["4. Notification Policy Engine"]
    S4 --> S5["5. Recipient Resolution (MOD-01 / MOD-08 / Domain Refs)"]
    S5 --> S6["6. Preference & Consent Check"]
    S6 --> S7["7. Template Selection (Channel + Lang Fallback)"]
    S7 --> S8["8. Message Rendering (Escaping + Secret Guard)"]
    S8 --> S9["9. Priority & Scheduling (Quiet Hours / Digest)"]
    S9 --> S10["10. Delivery Queue (Transactional Outbox)"]
    S10 --> S11["11. Channel Adapter (Email / SMS / In-App / Push)"]
    S11 --> S12["12. External Provider / In-App Store"]
    S12 --> S13["13. Delivery Status, Receipts & Retry / DLQ"]
    S13 --> S14["14. Immutable Audit & Analytics (MOD-18)"]
```

### 7.2 Pipeline Stage Specifications

| Stage | Component | Inputs | Outputs | Failure Handling |
| :---: | :--- | :--- | :--- | :--- |
| 1–2 | **Ingestion & Validation** | Signed HTTP/outbox event | Validated `NotificationEvent` or `4xx` rejection | Invalid producer (`401`/`403`), schema error (`422`), duplicate (`200` idempotent replay). |
| 3 | **Normalization** | Producer payload | Canonical CloudEvents v1.0 envelope (`UTC`, `correlation_id`) | Malformed timestamps/IDs rejected before persistence. |
| 4 | **Policy Engine** | `event_type`, `classification` | Matched `NotificationPolicy` (channels, priority, mandatory flag, retry policy) | Unmapped event type quarantined to `DeadLetterRecord` + alert. |
| 5 | **Recipient Resolution** | `recipient_refs` / `audience_spec` | Deduplicated list of `NotificationRecipientReference` | Invalid/inactive identities logged and skipped without aborting valid recipients. |
| 6 | **Preference & Consent** | Recipients + `NotificationPolicy` | Permitted `(recipient, channel)` dispatch pairs | Mandatory/security events override opt-outs; suppressed optional notices logged cleanly. |
| 7–8 | **Template & Rendering** | Approved `NotificationTemplateVersion` + variables | Sanitized, escaped localized message payload | Missing variable or injection pattern aborts job → `FAILED` + ops alert (never sends raw `{{var}}`). |
| 9–10 | **Scheduling & Outbox** | Rendered payload + priority + quiet hours | `DeliveryJob` (`QUEUED` or `SCHEDULED`) + `TransactionalOutboxRecord` | Quiet-hour deferral sets `scheduled_for` to next allowed window (bypassed for `CRITICAL`). |
| 11–12 | **Channel Adapters** | `DeliveryJob` + vault credential ref | `DeliveryAttempt` + `PROVIDER_ACCEPTED` or `IN_APP` insert | Provider outage trips circuit breaker; transient `5xx`/`429` schedules exponential backoff retry. |
| 13–14 | **Tracking, Audit & Metrics** | Provider webhooks / in-app reads | `DeliveryReceipt`, `DeliveryStatusHistory`, `CommunicationAuditEvent`, `DeliveryMetricSnapshot` | Exhausted retries move to `DEAD_LETTER`; webhook HMAC mismatch rejected (`401`). |

### 7.3 Prototype vs. Enterprise Queue Architecture Evaluation

Using an **event-driven architecture with a database-backed Transactional Outbox (`transactional_outbox_records`) and polling/async worker consumers** is optimal for MSU DI:
- **Prototype Fit:** Runs natively on PostgreSQL (`SELECT ... FOR UPDATE SKIP LOCKED`) and SQLite (Termux local dev) with zero external Kafka/Redis/RabbitMQ installation overhead.
- **Reliability Guarantee:** Domain writes and outbox records commit in the same ACID transaction, guaranteeing at-least-once dispatch even across process crashes.
- **Upgrade Path:** The outbox dispatcher interface can later publish to Kafka/RabbitMQ/PubSub without altering any producer contract, policy engine, or database schema.

## 8. Event Model

### 8.1 Standardized Notification Event Envelope (CloudEvents v1.0.2 Aligned [`SRC-NTF-001`])

Every inbound event conforms to a strict JSON Schema envelope:
- `event_id` (UUIDv7, globally unique)
- `spec_version` (`"1.0"`)
- `event_type` (namespaced, e.g., `msudi.exam.result.published.v1`, `msudi.helpdesk.ticket.created.v1`)
- `event_schema_version` (SemVer string, e.g., `"1.0.0"`)
- `source_module` (`MOD-01`..`MOD-20`)
- `source_record_ref` (opaque UUID/reference in source module — never full business record)
- `event_timestamp` (RFC 3339 UTC with uppercase `T` and `Z`)
- `recipient_ref` (single `subject_id` or structured audience selector)
- `correlation_id` (UUID tracing cross-module call chain)
- `idempotency_key` (producer-supplied unique key; `source_module + idempotency_key` unique)
- `priority` (`CRITICAL`, `HIGH`, `NORMAL`, `LOW`)
- `classification` (`MANDATORY_INSTITUTIONAL`, `SECURITY_ACCOUNT`, `OPERATIONAL_SERVICE`, `OPTIONAL_INFO`, `RESTRICTED_SENSITIVE`)
- `context_ref` (validated flat key-value template variables — zero raw secrets/PII dumps)

### 8.2 Event Ingestion & Validation Functional Requirements (`FR-NTF-001`–`FR-NTF-012`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-001` | The system shall expose a versioned event ingestion endpoint accepting CloudEvents-aligned `NotificationEvent` payloads only from registered, authenticated `EventProducer` modules. | Source Modules | Must | `TS-NTF-001`, `TS-NTF-002` |
| `FR-NTF-002` | The system shall validate every inbound event against its registered `EventSchemaVersion` JSON Schema before persisting or queuing; schema failures shall return HTTP `422` (`RFC 9457`) and log `EVENT_REJECTED`. | System | Must | `TS-NTF-003` |
| `FR-NTF-003` | The system shall enforce duplicate event detection using a unique composite key on `(source_module, idempotency_key)` stored in `idempotency_records`, returning idempotent `200 OK` with the original `event_id` on safe retries. | System | Must | `TS-NTF-004`, `TS-NTF-005` |
| `FR-NTF-004` | If an identical `(source_module, idempotency_key)` arrives with a different payload SHA-256 hash, the system shall reject it with HTTP `409 Conflict` (`ERR_NTF_IDEMPOTENCY_MISMATCH`). | System | Must | `TS-NTF-005` |
| `FR-NTF-005` | The system shall normalize all event timestamps to UTC, enforce valid RFC 3339 syntax, and reject events older than configurable replay tolerance (proposed default: `24` hours) unless explicitly marked as authorized replay. | System | Must | `TS-NTF-003` |
| `FR-NTF-006` | The system shall support concurrent active minor schema versions (`v1.0`, `v1.1`) per `event_type` and cleanly reject deprecated/retired schema versions with upgrade error codes. | `RL-N02`, System | Must | `TS-NTF-003` |
| `FR-NTF-007` | The system shall scan inbound `context_ref` values for prohibited secret patterns (passwords, 16-digit payment cards, CVVs, raw Bearer tokens) and reject violating events (`422 ERR_NTF_SENSITIVE_PAYLOAD_BLOCKED`). | System | Must | `TS-NTF-020` |
| `FR-NTF-008` | For `RESTRICTED_SENSITIVE` events (`MOD-04` marks/withheld results, `MOD-09` welfare, `MOD-19` security incidents), the system shall enforce strict minimal-variable schemas containing zero clinical, mark, or forensic details. | System | Must | `TS-NTF-020` |
| `FR-NTF-009` | The system shall restrict event replay exclusively to `RL-N03` (Notification Operations Manager) and `RL-N09` (System Administrator) with a mandatory `replay_reason` and duplicate-delivery safeguard. | `RL-N03`, `RL-N09` | Must | `TS-NTF-015` |
| `FR-NTF-010` | Events failing non-recoverable internal processing after ingestion shall be routed to `dead_letter_records` with full error diagnostics (scrubbed of secrets) without silently dropping the event. | System | Must | `TS-NTF-015` |
| `FR-NTF-011` | The system shall preserve `correlation_id` across every derived `NotificationRequest`, `DeliveryJob`, `DeliveryAttempt`, and `CommunicationAuditEvent` for end-to-end distributed tracing. | System | Must | `TS-NTF-021` |
| `FR-NTF-012` | The system shall reject events referencing an unapproved or inactive `NotificationPolicy` with HTTP `403`/`422` so modules cannot send uncontrolled ad-hoc messages. | System | Must | `TS-NTF-002`, `TS-NTF-022` |

## 9. Event Producer Management

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-013` | The system shall maintain an `event_producers` registry binding each authorized module (`MOD-01`–`MOD-20`) to its service principal ID, allowed `event_type` prefixes, per-minute rate quota, and status (`ACTIVE`, `SUSPENDED`, `REVOKED`). | `RL-N02`, `RL-N09` | Must | `TS-NTF-002` |
| `FR-NTF-014` | Every inbound event call shall authenticate via signed `MOD-01` service JWT or mTLS client certificate; unauthenticated or mismatched producer-to-event-prefix calls shall return `401`/`403`. | System | Must | `TS-NTF-002`, `TS-NTF-022` |
| `FR-NTF-015` | `RL-N02` (Communication Policy Administrator) shall register and version `EventSchemaVersion` contracts per producer before that producer can emit the event type. | `RL-N02` | Must | `TS-NTF-003` |
| `FR-NTF-016` | The system shall enforce per-producer ingestion rate limits and burst caps to prevent a malfunctioning upstream module from flooding the notification queue (`429 Too Many Requests`). | System | Must | `TS-NTF-012` |
| `FR-NTF-017` | Suspending a compromised `EventProducer` (`RL-N09`/`RL-N10`) shall take effect immediately, blocking new ingestion while preserving in-flight audit logs. | `RL-N09`, `RL-N10` | Must | `TS-NTF-002` |
| `FR-NTF-018` | Each producer registration shall explicitly declare whether it is authorized to emit `SECURITY_ACCOUNT` or `MANDATORY_INSTITUTIONAL` classifications (principle of least privilege). | `RL-N02`, `RL-N10` | Must | `TS-NTF-022` |

## 10. Recipient Resolution

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-019` | The system shall resolve individual recipients strictly via verified `MOD-01` `subject_id` references, fetching active channel endpoints (email/phone/device token ref) just-in-time or via short-TTL encrypted cache without duplicating identity master tables. | System, `MOD-01` | Must | `TS-NTF-006` |
| `FR-NTF-020` | The system shall support dynamic audience resolution for authorized group targets: department cohorts (`MOD-08`), faculty/program/semester cohorts (`MOD-03`), hostel residents (`MOD-10`), library members (`MOD-11`), and role groups (`MOD-01`). | System | Must | `TS-NTF-006`, `TS-NTF-018` |
| `FR-NTF-021` | When an event or announcement targets overlapping audiences (e.g., Faculty of Science + Department of Computer Science), the system shall deduplicate recipients by `subject_id` before creating `DeliveryJob` records. | System | Must | `TS-NTF-006` |
| `FR-NTF-022` | The system shall verify audience eligibility and scope authorization (e.g., a Department Coordinator `RL-N07` can target only their own `MOD-08` department ID), blocking out-of-scope bulk targeting with `403 Forbidden`. | System | Must | `TS-NTF-019` |
| `FR-NTF-023` | Invalid, deactivated, or unverified recipient references shall be recorded in `recipient_resolution_records` with `INVALID_RECIPIENT` status without failing delivery for valid recipients in the same batch. | System | Must | `TS-NTF-006` |
| `FR-NTF-024` | If a recipient lacks a verified contact address for a selected channel (e.g., no verified mobile number for SMS), the system shall apply the policy's configured fallback channel (e.g., `IN_APP` + `EMAIL`) and record `CHANNEL_UNAVAILABLE`. | System | Must | `TS-NTF-006` |
| `FR-NTF-025` | Bulk audience resolutions exceeding a configurable recipient threshold (proposed default: `> 500` recipients) shall execute asynchronously in chunked batches (`500` recipients/chunk) to prevent memory/DB exhaustion. | System | Must | `TS-NTF-018` |
| `FR-NTF-026` | Resolved raw email addresses and phone numbers shall never be written to general application logs or analytics snapshots; audit logs record `subject_id` and masked/hashed contact tokens only. | System | Must | `TS-NTF-020`, `TS-NTF-021` |

## 11. Notification Policy Engine

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-027` | The system shall evaluate every normalized event against an active `NotificationPolicy` bound to its `event_type` and `classification`. | System | Must | `TS-NTF-001` |
| `FR-NTF-028` | Every `NotificationPolicy` shall define: permitted delivery channels (ordered primary/fallback), priority level, `is_mandatory` flag, `quiet_hours_exempt` flag, `digest_eligible` flag, `template_code`, `retry_policy_id`, and `ttl_seconds` (expiry). | `RL-N02` | Must | `TS-NTF-010` |
| `FR-NTF-029` | Policies marked `MANDATORY_INSTITUTIONAL` or `SECURITY_ACCOUNT` shall override user opt-out preferences and optionally bypass quiet hours when `quiet_hours_exempt = true`. | System | Must | `TS-NTF-010`, `TS-NTF-011` |
| `FR-NTF-030` | Policies marked `RESTRICTED_SENSITIVE` shall enforce `safe_preview_only = true`, prohibiting sensitive variables from SMS/Email/Push lock-screen payloads and delivering only generic authenticated portal-check prompts. | System | Must | `TS-NTF-020` |
| `FR-NTF-031` | The policy engine shall support channel fallback rules (e.g., if `PUSH` token is invalid, fall back to `IN_APP`; if `EMAIL` hard-bounces on a mandatory notice, fall back to `SMS` + `IN_APP`). | System | Should | `TS-NTF-017` |
| `FR-NTF-032` | Changes to `NotificationPolicy` records shall be versioned and audited with before/after diffs; marking a policy `MANDATORY_INSTITUTIONAL` shall require approval from `RL-N06` (Announcement/Communication Approver). | `RL-N02`, `RL-N06` | Must | `TS-NTF-021` |
| `FR-NTF-033` | The policy engine shall enforce message expiry (`ttl_seconds`) so stale time-bound alerts (e.g., expired OTP notices or past-window exam reminders) transition to `EXPIRED` instead of delivering late. | System | Must | `TS-NTF-014` |
| `FR-NTF-034` | The system shall support per-category recipient frequency caps (anti-fatigue throttling) for non-mandatory notifications, automatically bundling eligible notices into a `NotificationDigest`. | System | Should | `TS-NTF-009` |
| `FR-NTF-035` | Every policy evaluation decision (selected channels, suppressed channels, fallback applied) shall be recorded deterministically for audit traceability. | System | Must | `TS-NTF-021` |
| `FR-NTF-036` | The system shall allow dry-run policy simulation by `RL-N02` using synthetic events without triggering real channel dispatch. | `RL-N02` | Could | `TS-NTF-001` |

## 12. Template Management

### 12.1 Template Lifecycle

```text
DRAFT ──► UNDER_REVIEW ──► APPROVED ──► PUBLISHED ──► RETIRED
               │
               └──► (REJECTED → returns to DRAFT with review remarks)
```

### 12.2 Template Functional Requirements (`FR-NTF-037`–`FR-NTF-046`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-037` | The system shall allow `RL-N04` (Template Editor) to author versioned `NotificationTemplate` and `NotificationTemplateVersion` records mapped to an `event_type`, `channel`, and BCP-47 `language_code` (`en`, `gu`, `hi`, extensible). | `RL-N04` | Must | `TS-NTF-007` |
| `FR-NTF-038` | Every template version shall declare an explicit `TemplateVariableDefinition` schema (variable name, data type, max length, required flag, escaping mode, `pii_restricted` flag). | `RL-NTF-04` | Must | `TS-NTF-007` |
| `FR-NTF-039` | Template publication shall follow the controlled 5-state lifecycle (`DRAFT` → `UNDER_REVIEW` → `APPROVED` → `PUBLISHED` → `RETIRED`) with strict Segregation of Duties (`SoD-NTF-01`: `approved_by != created_by`). | `RL-N04`, `RL-N05` | Must | `TS-NTF-018` |
| `FR-NTF-040` | The template renderer shall use a logic-less, sandboxed placeholder engine (strictly disallowing arbitrary code execution, loops, or file includes) to prevent Server-Side Template Injection (SSTI) (`SRC-NTF-004`). | System | Must | `TS-NTF-007`, `TS-NTF-020` |
| `FR-NTF-041` | All substituted variables shall undergo context-aware output encoding: HTML entity escaping for HTML email bodies, strict URL scheme allowlisting (`https://` institutional domains only) for links, and control-character stripping for SMS/Push (`SRC-NTF-004`). | System | Must | `TS-NTF-020` |
| `FR-NTF-042` | If an event omits any required template variable or supplies a type/length mismatch, rendering shall fail closed (`ERR_NTF_TEMPLATE_VAR_MISMATCH`) and never transmit unresolved `{{placeholder}}` syntax. | System | Must | `TS-NTF-007` |
| `FR-NTF-043` | When a recipient's preferred language (`gu` or `hi`) lacks an active `PUBLISHED` template version, the system shall apply a deterministic fallback chain (`preferred_lang` → `en` default → policy-configured fallback) and log `LANG_FALLBACK_USED`. | System | Must | `TS-NTF-008` |
| `FR-NTF-044` | The system shall provide a safe template preview endpoint allowing `RL-N04` and `RL-N05` to test-render drafts against synthetic variable fixtures and inspect SMS segment counts (`GSM-7` vs. `UCS-2` Unicode). | `RL-N04`, `RL-N05` | Must | `TS-NTF-007` |
| `FR-NTF-045` | Every `PUBLISHED` template version shall support `effective_from` and optional `expires_at` timestamps, plus optional regulatory metadata (`external_dlt_template_id`, `sender_header_code` for TRAI SMS compliance [`SRC-NTF-003`]). | `RL-N04`, `RL-N05` | Must | `TS-NTF-007` |
| `FR-NTF-046` | Updating a live template shall create `version + 1` in `DRAFT`; in-flight and historical `DeliveryJob` records shall permanently reference the immutable `template_version_id` used at render time. | System | Must | `TS-NTF-021` |

## 13. User Preferences and Consent

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-047` | Authenticated users (`RL-N01`) shall be able to view and update their `NotificationPreference` settings: `preferred_language` (`en`/`gu`/`hi`), channel opt-ins per optional category, quiet-hour windows (IANA timezone `Asia/Kolkata`), and digest cadence (`IMMEDIATE`, `DAILY_DIGEST`, `WEEKLY_DIGEST`). | `RL-N01` | Must | `TS-NTF-009` |
| `FR-NTF-048` | The system shall classify every notification into five distinct governance tiers: `MANDATORY_INSTITUTIONAL`, `SECURITY_ACCOUNT`, `OPERATIONAL_SERVICE`, `OPTIONAL_INFO`, and `NON_ESSENTIAL_PROMO`. | System | Must | `TS-NTF-010` |
| `FR-NTF-049` | Users shall **not** be permitted to disable `MANDATORY_INSTITUTIONAL` (e.g., exam schedule changes, fee demand legal notices) or `SECURITY_ACCOUNT` alerts; attempts to opt out shall be rejected (`422 ERR_NTF_MANDATORY_CATEGORY`). | `RL-N01`, System | Must | `TS-NTF-010` |
| `FR-NTF-050` | During a user's configured quiet hours (e.g., `22:00–07:00 IST`), non-exempt notifications (`OPTIONAL_INFO`, `OPERATIONAL_SERVICE` when non-critical) shall automatically defer to `SCHEDULED` at the end of quiet hours. | System | Must | `TS-NTF-011` |
| `FR-NTF-051` | Where operational or legal policy requires explicit opt-in consent (e.g., `SMS` optional alerts, `NON_ESSENTIAL_PROMO`, or future messaging platforms under DPDP Act 2023 [`SRC-NTF-005`]), the system shall record immutable `NotificationConsentRecord` entries (timestamp, purpose version, granted/withdrawn status). | `RL-N01`, System | Must | `TS-NTF-009` |
| `FR-NTF-052` | Withdrawal of consent for an optional channel or category shall take effect immediately for all newly queued jobs and cancel pending `SCHEDULED` optional deliveries for that user. | System | Must | `TS-NTF-009` |
| `FR-NTF-053` | Every preference or consent update shall preserve full change history in `communication_audit_events` for user transparency and compliance verification. | System | Must | `TS-NTF-021` |
| `FR-NTF-054` | Functional preference controls shall clearly expose which categories are mandatory vs. configurable without prescribing UI layout or visual styling. | System | Must | `TS-NTF-010` |

## 14. Channel Adapter Architecture

All delivery channels implement a uniform `ChannelAdapter` contract (`validate_payload()`, `dispatch()`, `parse_receipt()`, `health_check()`), isolating provider protocols and credentials from core orchestration.

### 14.1 Channel Capabilities & Honest Delivery Semantics

| Channel | Encoding & Limits | Confirmable States | Unconfirmable / Cautious States | Privacy Safeguard |
| :--- | :--- | :--- | :--- | :--- |
| **`EMAIL`** | UTF-8 (`en`/`gu`/`hi`), MIME multipart (`text/plain` + sanitized `text/html`), attachment-free default (`<= 256 KB`). | `PROVIDER_ACCEPTED`, `DELIVERED` (via SMTP/provider DSN webhook), `FAILED` (hard/soft bounce). | **`READ` is NOT reliably confirmable** (tracking pixels are blocked/unreliable and avoided by default for privacy). | No raw marks, passwords, OTPs in logs, or welfare details in subject/body. |
| **`SMS`** | `GSM-7` (`160` chars/seg) or `UCS-2` Unicode (`70` chars/seg, `67` concatenated for Gujarati/Hindi); max `3` segments default. | `PROVIDER_ACCEPTED`, `DELIVERED` (only if telecom DLR webhook supported), `FAILED`. | **`READ` is NOT confirmable** over standard SMS. | Strictly short reference prompts only; DLT template/header bound (`SRC-NTF-003`). |
| **`IN_APP`** | UTF-8 structured JSON (`title`, `body`, `action_ref`, `expires_at`), persisted inside `in_app_notifications`. | `DELIVERED` (on DB commit), `READ` (explicit authenticated API call), `ACKNOWLEDGED` (explicit user confirmation). | None — full authoritative state within MSU DI. | Row-level RBAC (`recipient_subject_id == caller`); auto-expires on TTL. |
| **`PUSH`** | UTF-8 compact JSON (`<= 4 KB` payload cap), bound to active `DeviceTokenReference`. | `PROVIDER_ACCEPTED` (push service ack), `FAILED` (`UNREGISTERED` / invalid token). | **`DELIVERED`/`READ` on OS lock screen** only confirmable if client app sends authenticated receipt callback. | **Lock-screen privacy default:** Generic title/body only (`"You have a new MSU DI update"` — zero student PII or sensitive category). |
| **`FUTURE`** | Pluggable adapter interface (e.g., approved institutional messaging platform). | Declared explicitly per adapter capability manifest. | Must never fabricate states unsupported by provider. | Requires `RL-N02` + `RL-N10` security review & opt-in consent before activation. |

### 14.2 Channel Adapter Functional Requirements (`FR-NTF-055`–`FR-NTF-066`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-055` | The Email adapter shall support configurable verified sender identities (`From`, `Reply-To`), recipient RFC 5322 syntax checks, multipart plain/HTML rendering, and webhook-driven hard/soft bounce classification. | System | Must | `TS-NTF-013`, `TS-NTF-016` |
| `FR-NTF-056` | Hard email bounces (`5xx` permanent mailbox errors) shall flag the recipient's email endpoint status and suppress repeated blind retries until re-verified via `MOD-01`. | System | Must | `TS-NTF-016` |
| `FR-NTF-057` | The SMS adapter shall accurately detect `GSM-7` vs. `UCS-2` Unicode (Gujarati/Hindi) character sets, calculate segment counts, enforce configurable max-segment caps, and classify provider error codes. | System | Must | `TS-NTF-008` |
| `FR-NTF-058` | The SMS adapter shall process provider Delivery Receipt (`DLR`) callbacks asynchronously after verifying webhook HMAC signatures, never equating initial HTTP `202` acceptance with handset delivery. | System | Must | `TS-NTF-016` |
| `FR-NTF-059` | The In-App adapter shall persist notifications into `in_app_notifications` supporting cursor-paginated inbox retrieval, `READ` state marking, mandatory `ACKNOWLEDGED` recording, and automatic TTL expiration. | `RL-N01`, System | Must | `TS-NTF-001` |
| `FR-NTF-060` | The Push adapter shall manage `DeviceTokenReference` lifecycles (register, refresh, revoke on logout), enforce `<= 4 KB` payload caps, and automatically invalidate tokens returning `UNREGISTERED`/`INVALID_TOKEN`. | `RL-N01`, System | Must | `TS-NTF-017` |
| `FR-NTF-061` | Push notification payloads shall enforce lock-screen privacy by default: sensitive or student-specific details shall **never** be embedded in push alert text; only an opaque `in_app_notification_id` deep-link reference is sent. | System | Must | `TS-NTF-020` |
| `FR-NTF-062` | Channel adapters shall store only opaque vault secret references (`credential_vault_ref`) in `provider_configuration_references`; raw SMTP passwords or API keys shall never exist in database tables or API responses. | `RL-N09`, System | Must | `TS-NTF-020` |
| `FR-NTF-063` | Each channel adapter shall enforce per-provider rate limits and concurrency caps configured in `channel_configurations` to respect external gateway quotas. | System | Must | `TS-NTF-012` |
| `FR-NTF-064` | Every adapter shall support a `SANDBOX_MOCK` execution mode for deterministic local Termux and CI testing without making external network calls. | System | Must | `TS-NTF-001` |
| `FR-NTF-065` | New future communication channels shall integrate exclusively by implementing the standard `ChannelAdapter` interface and registering a `ChannelConfiguration` without modifying core event/policy tables. | System | Should | `TS-NTF-001` |
| `FR-NTF-066` | Provider health status (`HEALTHY`, `DEGRADED`, `OPEN_CIRCUIT`) shall be continuously recorded in `provider_health_records` to inform fallback routing and ops alerts. | System | Must | `TS-NTF-013` |

## 15. Delivery Orchestration

### 15.1 14-State Delivery Lifecycle Diagram

```mermaid
stateDiagram-v2
    [*] --> CREATED: NotificationRequest generated
    CREATED --> VALIDATED: Recipient & template validated
    CREATED --> FAILED: Validation / rendering error
    VALIDATED --> QUEUED: Immediate dispatch
    VALIDATED --> SCHEDULED: Quiet hours / future schedule / digest
    SCHEDULED --> QUEUED: Scheduled time reached
    SCHEDULED --> CANCELLED: Consent revoked / announcement cancelled
    SCHEDULED --> EXPIRED: TTL elapsed before dispatch
    QUEUED --> PROCESSING: Worker claims job
    QUEUED --> EXPIRED: TTL elapsed in queue
    QUEUED --> CANCELLED: Admin/announcement cancel
    PROCESSING --> PROVIDER_ACCEPTED: External provider accepts
    PROCESSING --> DELIVERED: In-App persisted directly
    PROCESSING --> RETRY_PENDING: Transient failure / timeout / 429
    PROCESSING --> FAILED: Permanent non-retryable error (4xx/invalid)
    RETRY_PENDING --> QUEUED: Exponential backoff elapsed
    RETRY_PENDING --> DEAD_LETTER: Max retries exhausted
    RETRY_PENDING --> EXPIRED: TTL elapsed during backoff
    PROVIDER_ACCEPTED --> DELIVERED: Verified DLR / DSN receipt
    PROVIDER_ACCEPTED --> FAILED: Async bounce / provider failure callback
    DELIVERED --> READ: Authenticated In-App read event
    DELIVERED --> ACKNOWLEDGED: Direct acknowledgement
    READ --> ACKNOWLEDGED: User confirms mandatory notice
    FAILED --> DEAD_LETTER: Escalated for ops review
    DEAD_LETTER --> QUEUED: Authorized controlled replay
    ACKNOWLEDGED --> [*]
    EXPIRED --> [*]
    CANCELLED --> [*]
```

### 15.2 Orchestration & Retry Functional Requirements (`FR-NTF-067`–`FR-NTF-076`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-067` | The system shall enforce the 14-state `DeliveryJob` lifecycle (`CREATED`, `VALIDATED`, `QUEUED`, `SCHEDULED`, `PROCESSING`, `PROVIDER_ACCEPTED`, `DELIVERED`, `READ`, `ACKNOWLEDGED`, `RETRY_PENDING`, `FAILED`, `EXPIRED`, `CANCELLED`, `DEAD_LETTER`) and log every transition in `delivery_status_history`. | System | Must | `TS-NTF-014` |
| `FR-NTF-068` | Queue consumers shall dequeue `QUEUED` jobs strictly in priority order (`CRITICAL` > `HIGH` > `NORMAL` > `LOW`) and oldest-first within the same priority tier to prevent bulk announcements from starving urgent OTP/security alerts. | System | Must | `TS-NTF-012` |
| `FR-NTF-069` | Scheduled jobs (`SCHEDULED`) shall transition to `QUEUED` once `now_utc >= scheduled_for`, provided `now_utc < expires_at`. | System | Must | `TS-NTF-011` |
| `FR-NTF-070` | Transient provider failures (network timeouts, HTTP `429`, HTTP `5xx`) shall transition jobs to `RETRY_PENDING` using configurable exponential backoff with full jitter (`base_delay * 2^attempt + jitter`, e.g., `30s`, `2m`, `8m`, `30m`, `2h`) up to `max_attempts` (proposed default: `5`). | System | Must | `TS-NTF-013`, `TS-NTF-014` |
| `FR-NTF-071` | Permanent failures (invalid recipient address, `UNREGISTERED` device token, rejected DLT template, `400` payload error) shall transition directly to `FAILED` without futile retries. | System | Must | `TS-NTF-017` |
| `FR-NTF-072` | Every outbound adapter call shall enforce a strict configurable network timeout (proposed default: `10s`) and attach a deterministic `attempt_idempotency_key` to prevent duplicate external sends on uncertain timeouts. | System | Must | `TS-NTF-013` |
| `FR-NTF-073` | Jobs exhausting `max_attempts` shall move to `DEAD_LETTER` and create a `DeadLetterRecord` containing failure classification, attempt count, and last sanitized provider error. | System | Must | `TS-NTF-015` |
| `FR-NTF-074` | `RL-N03` (Notification Operations Manager) shall be able to inspect `DeadLetterRecord` items and trigger controlled replay (single or bounded batch) with mandatory reason and expiry re-validation. | `RL-N03` | Must | `TS-NTF-015` |
| `FR-NTF-075` | Delivery receipt webhooks (`POST /api/v1/notifications/channels/{channel}/receipts`) shall verify provider cryptographic signatures and ignore out-of-order stale receipts (e.g., never regress `DELIVERED` back to `PROVIDER_ACCEPTED`). | System | Must | `TS-NTF-016` |
| `FR-NTF-076` | Every delivery attempt shall be persisted in `delivery_attempts` with `attempt_no`, `started_at`, `completed_at`, `latency_ms`, `provider_status_code`, and `provider_message_id`. | System | Must | `TS-NTF-014` |

## 16. Reliability and Distributed Systems

1. **At-Least-Once Delivery & Honest Semantics:** MOD-13 guarantees **at-least-once** internal processing via the transactional outbox and worker lease mechanism. It explicitly does **not** claim exactly-once delivery across external email/SMS/push providers, because external gateways cannot participate in distributed 2PC transactions; instead, MOD-13 minimizes duplicates via `IdempotencyRecord` keys and provider idempotency headers.
2. **Transactional Outbox:** Event ingestion writes `NotificationEvent`, `IdempotencyRecord`, and `TransactionalOutboxRecord` inside one ACID transaction. Workers claim outbox rows using atomic lease locking (`locked_until`, `worker_id`) so crashed workers recover automatically once leases expire.
3. **Circuit Breakers & Backpressure:** Each provider adapter maintains a sliding-window failure tracker in `provider_health_records`. When error rates exceed threshold (proposed default: `>= 50%` over `20` calls or `10` consecutive timeouts), the circuit opens (`OPEN_CIRCUIT`), pausing outbound calls for a cooldown window (`60s`), allowing half-open probes, and preventing thread-pool starvation.
4. **Retry-Storm Prevention:** Full randomized jitter on exponential backoff + per-provider token-bucket concurrency caps prevent synchronized thundering-herd retries when a degraded provider recovers.
5. **Ordering & Recovery:** Strict global FIFO ordering is unnecessary and harmful to throughput; MOD-13 preserves **per-recipient, per-source-record causal ordering** where required via sequence metadata, and supports crash recovery by reclaiming expired worker leases on startup without losing queued jobs.

## 17. Announcement Management

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-077` | Authorized drafters (`RL-N07` Announcement Author) shall be able to create `CommunicationAnnouncement` records in `DRAFT` state across configurable categories (Academic, Examination, Admission, Department, Library, Hostel/Campus, Events, General Institutional). | `RL-N07` | Must | `TS-NTF-018` |
| `FR-NTF-078` | Every announcement shall specify target `AnnouncementAudience` rules (scoped strictly within the author's permitted department/faculty/university authority), priority, delivery channels, multilingual variants (`en`/`gu`/`hi`), `publish_at`, and `expires_at`. | `RL-N07` | Must | `TS-NTF-018`, `TS-NTF-019` |
| `FR-NTF-079` | Announcements shall require independent formal approval (`AnnouncementApproval`) by `RL-N06` (Announcement Approver) before publication, enforcing `SoD-NTF-02` (`approved_by != created_by`). | `RL-N06` | Must | `TS-NTF-018` |
| `FR-NTF-080` | University-wide broadcasts (`ALL_STUDENTS` or `ALL_USERS`) shall require elevated institutional approval (`RL-N06` with `UNIVERSITY_WIDE` scope governed by `MOD-17`); lower-scoped roles shall receive `403 Forbidden`. | `RL-N06`, `MOD-17` | Must | `TS-NTF-019` |
| `FR-NTF-081` | Upon reaching `publish_at`, an `APPROVED` announcement shall create a `AnnouncementPublication` record, resolve and deduplicate the target audience in chunked batches, and dispatch via the standard MOD-13 orchestration pipeline. | System | Must | `TS-NTF-018` |
| `FR-NTF-082` | `RL-N06` or `RL-N03` shall be able to cancel a `SCHEDULED` or in-progress announcement with a mandatory `cancel_reason`, halting all unsent `QUEUED`/`SCHEDULED` jobs and logging `ANNOUNCEMENT_CANCELLED`. | `RL-N06`, `RL-N03` | Must | `TS-NTF-018` |
| `FR-NTF-083` | Post-publication corrections shall create a linked revision record (`supersedes_announcement_id`) rather than silently mutating published historical notice text. | `RL-N07`, `RL-N06` | Must | `TS-NTF-021` |
| `FR-NTF-084` | Every announcement creation, audience estimation, approval, rejection, publication, and cancellation shall be recorded in `communication_audit_events`. | System | Must | `TS-NTF-021` |

## 18. Module Integration and Ownership

### 18.1 Complete Ecosystem Event Integration Matrix (`MOD-01`–`MOD-20`)

| Module | Source Responsibility | MOD-13 Responsibility | Contract & Privacy Rule |
| :--- | :--- | :--- | :--- |
| **`MOD-01`** | Identity, SSO, account/MFA events, contact verification | Authorized account & security alerts (`SECURITY_ACCOUNT`) | Read-only contact endpoint resolution; zero passwords/OTPs logged in MOD-13. |
| **`MOD-02`** | Admission registration, merit, offer, seat confirmation | Bilingual (`en`/`gu`) applicant & admission notices | Receives `application_ref` + safe vars; returns `mod13_message_ref`. |
| **`MOD-03`** | Semester registration, add/drop, calendar, progression locks | Academic alerts & private progression prompts | Never transmits raw SGPA/marks in SMS/email bodies (`FR-ACAD-064`). |
| **`MOD-04`** | Exam registration, timetable revisions, hall tickets, results | Exam reminders, schedule updates, private result prompts | Never transmits raw marks or `WITHHELD` causes in plaintext channels (`FR-EXAM-074`). |
| **`MOD-05`** | Fee demands, receipts, failed payments, refund milestones | Financial notification orchestration | Zero bank account numbers, card PANs, or full balances in unencrypted SMS. |
| **`MOD-06`** | Attendance threshold warnings & condonation decisions | Attendance-related student & faculty communications | References course/threshold category only; zero attendance roster duplication. |
| **`MOD-07`** | Faculty portal requests, workload/schedule notifications | Authorized faculty communications | Respects faculty channel preferences & quiet hours for non-urgent notices. |
| **`MOD-08`** | Department hierarchy & department-level notices | Department-scoped announcements & audience resolution | Consumes `MOD-08` department IDs to enforce audience scope authorization. |
| **`MOD-09`** | Scholarship milestones & confidential welfare cases | Restricted, privacy-aware generic portal-check alerts | `RESTRICTED_SENSITIVE` policy: zero medical, counseling, or WGRC details in payloads. |
| **`MOD-10`** | Hostel allotments, maintenance updates, campus alerts | Campus & hostel communications (incl. `CRITICAL` safety alerts) | Uses `MOD-10` resident cohort references without duplicating room ledgers. |
| **`MOD-11`** | Library circulation due reminders, holds, repository reviews | Library member notifications | References opaque accession/request IDs; zero borrowing history analytics leakage. |
| **`MOD-12`** | Helpdesk ticket lifecycle & escalation events | Ticket ack, info-request, escalation & resolution alerts | Never includes ticket body text or internal notes in notification previews (`FR-HLP-085`). |
| **`MOD-13`** | **Notifications & Communication Infrastructure** | **Primary Owner** | Owns events, policies, templates, preferences, adapters, jobs, receipts, announcements & comms audit. |
| **`MOD-14`** | Future ecosystem module | Integrate via registered `EventProducer` & `EventSchemaVersion` | Zero hardcoded coupling; plug-in schema registration. |
| **`MOD-15`** | Research grants, ethics/IRB & innovation milestones | Research-related communications | Standard event producer contract. |
| **`MOD-16`** | Future ecosystem module | Integrate via registered `EventProducer` & `EventSchemaVersion` | Zero hardcoded coupling; plug-in schema registration. |
| **`MOD-17`** | Central administrative governance & authority policies | Enforces configured announcement & mandatory-policy approvals | Consumes authority scope bindings from `MOD-17`. |
| **`MOD-18`** | University-wide analytics & institutional dashboards | Exports anonymized `DeliveryMetricSnapshot` aggregates | Zero recipient PII exported; `MOD-13` remains system of record for delivery logs. |
| **`MOD-19`** | Cybersecurity controls, incident response & vault governance | Dispatches authorized security alerts under restricted policies | Zero vulnerability/forensic details in alerts; coordinates webhook/rate-limit security. |
| **`SUB-AI-01`** | AI University Assistant | Approved communication orchestration & multilingual draft assist | AI may draft templates/summaries for human review (`RL-N04`/`RL-N05`), never publish or dispatch autonomously. |

### 18.2 Mandatory Ownership Boundaries

1. Source modules own their business records and business decisions; MOD-13 never mutates source records.
2. MOD-13 owns notification orchestration, templates, preferences, and delivery tracking records.
3. MOD-13 never duplicates admission, examination, academic, financial, attendance, hostel, library, or welfare masters.
4. MOD-13 does not independently decide whether a source business event is legally or academically valid; it validates producer authenticity and schema conformance.
5. `MOD-12` owns helpdesk ticket workflows; `MOD-13` delivers authorized ticket notifications.
6. `MOD-17` owns institutional governance; `MOD-13` enforces configured announcement authorization scopes.
7. `MOD-19` owns cybersecurity incident response; `MOD-13` only dispatches authorized security alerts.
8. `MOD-18` consumes approved anonymized aggregates; `MOD-13` remains the authoritative source of delivery records.

## 19. Roles and RBAC

### 19.1 Role-Permission Matrix (`RL-N01`–`RL-N12`)

Legend: `C` = Create, `R` = Read, `U` = Update, `D` = Retire/Cancel, `Own` = Own records only, `Scope` = Authorized dept/faculty scope only, `Agg` = Anonymized aggregate only, `—` = Denied.

| Resource / Capability | `RL-N01` End User | `RL-N02` Policy Admin | `RL-N03` Comms Ops Mgr | `RL-N04` Tpl Editor | `RL-N05` Tpl Approver | `RL-N06` Ann Approver | `RL-N07` Ann Author | `RL-N08` Service Producer | `RL-N09` Sys Admin | `RL-N10` Sec Auditor | `RL-N11` Analytics Viewer | `RL-N12` Channel Admin |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Event Ingestion** | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `C (Reg)` | `—` | `—` | `—` | `—` |
| **Producers & Schemas** | `—` | `CRUD` | `R` | `R` | `R` | `—` | `—` | `—` | `RU` | `R` | `—` | `R` |
| **Notification Policies** | `—` | `CRU` | `R` | `R` | `R` | `U (Mand)` | `—` | `—` | `R` | `R` | `—` | `R` |
| **Templates & Versions** | `—` | `R` | `R` | `CRU` | `RU (Appr)` | `R` | `R` | `—` | `—` | `R` | `—` | `—` |
| **User Preferences & Consent** | `CRU (Own)` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `R (Audit)` | `—` | `—` |
| **In-App Inbox & Read/Ack** | `RU (Own)` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` |
| **Device Token Refs** | `CRUD (Own)` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` | `—` |
| **Channel & Provider Config** | `—` | `R` | `R` | `—` | `—` | `—` | `—` | `—` | `RU` | `R (No Sec)` | `—` | `CRU` |
| **Delivery Jobs & DLQ Replay** | `—` | `—` | `RU (Replay)` | `—` | `—` | `—` | `—` | `R (Own Ref)` | `RU` | `R` | `—` | `R` |
| **Announcements** | `R (Pub)` | `R` | `RU (Cancel)` | `—` | `—` | `RU (Appr/Can)` | `CRU (Scope)` | `—` | `—` | `R` | `R (Agg)` | `—` |
| **Audit Events** | `—` | `—` | `R (Ops)` | `—` | `—` | `—` | `—` | `—` | `—` | `R (All)` | `—` | `—` |
| **Delivery Metric Snapshots** | `—` | `R (Agg)` | `R (Agg)` | `—` | `—` | `R (Agg)` | `R (Scope)` | `—` | `R (Agg)` | `R (Agg)` | `R (Agg)` | `R (Agg)` |

### 19.2 Mandatory Segregation of Duties (`SoD-NTF-01`–`SoD-NTF-04`)

1. **`SoD-NTF-01` (Template Dual Control):** `RL-N04` (Template Editor) who created a `NotificationTemplateVersion` shall never approve or publish that version (`CHECK approved_by <> created_by`).
2. **`SoD-NTF-02` (Announcement Dual Control):** `RL-N07` (Announcement Author) shall never self-approve their own `CommunicationAnnouncement` (`CHECK approved_by <> created_by`).
3. **`SoD-NTF-03` (Auditor Independence):** `RL-N10` (Security Auditor) holds strictly read-only privileges across audit logs and configurations with zero mutation or replay authority.
4. **`SoD-NTF-04` (Credential & Content Isolation):** `RL-N12` (Channel Admin) and `RL-N09` (System Admin) manage vault references and adapter health without viewing raw decrypted secrets or routine personal message contents.

## 20. Data Architecture

MOD-13 defines **`34` conceptual entities** within the PostgreSQL `notifications` schema (with SQLite local test parity).

### 20.1 Conceptual Entity-Relationship Diagram

```mermaid
erDiagram
    EVENT_PRODUCERS ||--o{ EVENT_SCHEMA_VERSIONS : registers
    EVENT_PRODUCERS ||--o{ NOTIFICATION_EVENTS : emits
    NOTIFICATION_EVENTS ||--|| IDEMPOTENCY_RECORDS : deduplicated_by
    NOTIFICATION_EVENTS ||--o{ TRANSACTIONAL_OUTBOX_RECORDS : enqueues
    NOTIFICATION_POLICIES ||--o{ NOTIFICATION_REQUESTS : governs
    NOTIFICATION_EVENTS ||--o{ NOTIFICATION_REQUESTS : spawns
    NOTIFICATION_REQUESTS ||--o{ NOTIFICATION_RECIPIENT_REFERENCES : targets
    NOTIFICATION_TEMPLATES ||--o{ NOTIFICATION_TEMPLATE_VERSIONS : versions
    NOTIFICATION_TEMPLATE_VERSIONS ||--o{ TEMPLATE_VARIABLE_DEFINITIONS : requires
    NOTIFICATION_TEMPLATE_VERSIONS ||--o{ TEMPLATE_APPROVALS : approved_via
    CHANNEL_CONFIGURATIONS ||--o{ PROVIDER_CONFIGURATION_REFERENCES : binds
    RETRY_POLICIES ||--o{ NOTIFICATION_POLICIES : configures
    NOTIFICATION_REQUESTS ||--o{ DELIVERY_JOBS : fans_out
    DELIVERY_JOBS ||--o{ DELIVERY_ATTEMPTS : executes
    DELIVERY_JOBS ||--o{ DELIVERY_STATUS_HISTORY : tracks
    DELIVERY_JOBS ||--o{ DELIVERY_RECEIPTS : confirmed_by
    DELIVERY_JOBS ||--o| IN_APP_NOTIFICATIONS : materializes
    DELIVERY_JOBS ||--o| DEAD_LETTER_RECORDS : escalates_to
    COMMUNICATION_ANNOUNCEMENTS ||--o{ ANNOUNCEMENT_AUDIENCES : defines
    COMMUNICATION_ANNOUNCEMENTS ||--o{ ANNOUNCEMENT_APPROVALS : reviewed_by
    COMMUNICATION_ANNOUNCEMENTS ||--o{ ANNOUNCEMENT_PUBLICATIONS : publishes
```

### 20.2 Conceptual Entity Catalogue (`34` Entities)

| # | Entity Name (Table) | Purpose | Primary Key | Key Attributes & Constraints | Relationships | Owner / Sensitivity / Retention |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `NotificationEvent` (`notification_events`) | Immutable CloudEvents-aligned inbound event record. | `event_id` (UUIDv7) | `producer_id`, `event_type`, `schema_version`, `source_record_ref`, `correlation_id`, `idempotency_key`, `priority`, `classification`, `context_ref_json`, `event_timestamp`, `received_at`. | FK `producer_id`; 1:N `notification_requests`. | `MOD-13` / Internal / `3` yrs |
| 2 | `EventProducer` (`event_producers`) | Registered authorized source modules (`MOD-01`–`MOD-20`). | `producer_id` (UUID) | `module_code` (UNIQUE), `service_principal_id`, `allowed_event_prefixes_json`, `allowed_classifications_json`, `rate_limit_per_min`, `status`. | 1:N `event_schema_versions`, `notification_events`. | `MOD-13` / Internal Config / Indefinite |
| 3 | `EventSchemaVersion` (`event_schema_versions`) | JSON Schema contracts per `event_type`. | `schema_version_id` (UUID) | `producer_id`, `event_type`, `version` (UNIQUE triplet), `json_schema_doc`, `status` (`ACTIVE`, `DEPRECATED`, `RETIRED`). | FK `producer_id`. | `MOD-13` / Internal Config / Indefinite |
| 4 | `NotificationPolicy` (`notification_policies`) | Event-to-channel routing, priority & mandatory rules. | `policy_id` (UUID) | `policy_code` (UNIQUE), `event_type`, `classification`, `channels_ordered_json`, `default_priority`, `is_mandatory`, `quiet_hours_exempt`, `safe_preview_only`, `digest_eligible`, `template_code`, `retry_policy_id`, `ttl_seconds`, `is_active`. | FK `retry_policy_id`. | `MOD-13` / Internal Config / Versioned indefinite |
| 5 | `NotificationRequest` (`notification_requests`) | Normalized orchestration work unit derived from event or announcement. | `request_id` (UUIDv7) | `event_id` (nullable), `announcement_pub_id` (nullable), `policy_id`, `correlation_id`, `status`, `created_at`. | FK `event_id`, `policy_id`. | `MOD-13` / Internal / `3` yrs |
| 6 | `NotificationRecipientReference` (`notification_recipient_references`) | Deduplicated recipient reference for a request (zero identity duplication). | `recipient_ref_id` (UUIDv7) | `request_id`, `subject_id` (`MOD-01`), `resolved_lang`, `suppression_reason` (nullable), UNIQUE(`request_id`, `subject_id`). | FK `request_id`. | `MOD-13` / Internal Ref / `3` yrs |
| 7 | `RecipientResolutionRecord` (`recipient_resolution_records`) | Audit summary of audience resolution & invalid/unavailable counts. | `resolution_id` (UUIDv7) | `request_id`, `audience_source_module`, `total_candidates`, `deduplicated_count`, `invalid_count`, `channel_unavailable_count`, `resolved_at`. | FK `request_id`. | `MOD-13` / Internal Ops / `3` yrs |
| 8 | `NotificationTemplate` (`notification_templates`) | Logical template container across channels & languages. | `template_id` (UUID) | `template_code` (UNIQUE), `event_type`, `owner_role_code`, `is_active`, `created_at`. | 1:N `notification_template_versions`. | `MOD-13` / Internal Config / Indefinite |
| 9 | `NotificationTemplateVersion` (`notification_template_versions`) | Immutable localized template body & lifecycle state. | `template_version_id` (UUIDv7) | `template_id`, `channel`, `language_code`, `version_number` (UNIQUE quad), `subject_template`, `body_template`, `lifecycle_status`, `external_dlt_template_id`, `sender_header_code`, `effective_from`, `expires_at`, `created_by`, `approved_by` (`CHECK approved_by <> created_by`). | FK `template_id`; 1:N `template_variable_definitions`. | `MOD-13` / Internal Config / Indefinite |
| 10 | `TemplateApproval` (`template_approvals`) | Review & approval audit trail for template versions. | `approval_id` (UUIDv7) | `template_version_id`, `reviewer_subject_id`, `decision` (`APPROVED`, `REJECTED`), `remarks`, `decided_at`. | FK `template_version_id`. | `MOD-13` / Audit / `7` yrs |
| 11 | `TemplateVariableDefinition` (`template_variable_definitions`) | Strict variable contract preventing injection & missing fields. | `var_def_id` (UUID) | `template_version_id`, `var_name`, `var_type`, `max_length`, `is_required`, `escaping_mode`, `pii_restricted`. | FK `template_version_id`. | `MOD-13` / Internal Config / Indefinite |
| 12 | `NotificationPreference` (`notification_preferences`) | User channel, language, quiet-hour & digest preferences. | `preference_id` (UUID) | `subject_id` (UNIQUE `MOD-01`), `preferred_lang`, `timezone` (`Asia/Kolkata`), `quiet_start_local`, `quiet_end_local`, `category_channel_matrix_json`, `digest_cadence`, `updated_at`. | Logical ref `MOD-01`. | `MOD-13` / Internal PII / Active + `1` yr |
| 13 | `NotificationConsentRecord` (`notification_consent_records`) | Immutable opt-in/opt-out consent log (DPDP aligned). | `consent_id` (UUIDv7) | `subject_id`, `channel`, `category_code`, `purpose_version`, `consent_status` (`GRANTED`, `WITHDRAWN`), `recorded_at`. | Logical ref `MOD-01`. | `MOD-13` / Compliance / `7` yrs |
| 14 | `ChannelConfiguration` (`channel_configurations`) | Channel enablement, rate caps & payload limits. | `channel_config_id` (UUID) | `channel_code` (UNIQUE `EMAIL`/`SMS`/`IN_APP`/`PUSH`/`FUTURE_*`), `is_enabled`, `max_rate_per_sec`, `max_payload_bytes`, `supports_delivery_receipt`, `supports_read_receipt`, `sandbox_mode`. | 1:N `provider_configuration_references`. | `MOD-13` / Internal Config / Indefinite |
| 15 | `ProviderConfigurationReference` (`provider_configuration_references`) | Provider adapter metadata & opaque vault secret pointer. | `provider_ref_id` (UUID) | `channel_config_id`, `provider_code` (UNIQUE), `adapter_class`, `endpoint_url`, `credential_vault_ref` (no raw secret), `timeout_ms`, `is_primary`, `is_active`. | FK `channel_config_id`. | `MOD-13` / Restricted Config / Indefinite |
| 16 | `DeliveryJob` (`delivery_jobs`) | Per-recipient, per-channel dispatch state machine record. | `job_id` (UUIDv7) | `request_id`, `recipient_ref_id`, `channel_code`, `template_version_id`, `priority`, `current_status`, `rendered_payload_hash`, `scheduled_for`, `expires_at`, `attempt_count`, `next_retry_at`, `locked_until`, `worker_id`, `version`. | FK `request_id`, `recipient_ref_id`, `template_version_id`. | `MOD-13` / Internal Ops / `2` yrs |
| 17 | `DeliveryAttempt` (`delivery_attempts`) | Immutable log of each provider dispatch attempt. | `attempt_id` (UUIDv7) | `job_id`, `attempt_no`, `provider_ref_id`, `attempt_idempotency_key` (UNIQUE), `provider_message_id`, `http_status`, `error_class`, `error_code`, `latency_ms`, `started_at`, `completed_at`. | FK `job_id`, `provider_ref_id`. | `MOD-13` / Internal Ops / `2` yrs |
| 18 | `DeliveryStatusHistory` (`delivery_status_history`) | Append-only state transitions for every `DeliveryJob`. | `status_history_id` (UUIDv7) | `job_id`, `from_status`, `to_status`, `reason`, `occurred_at`. | FK `job_id`. | `MOD-13` / Internal Audit / `3` yrs |
| 19 | `DeliveryReceipt` (`delivery_receipts`) | Verified asynchronous provider DLR / DSN / bounce callbacks. | `receipt_id` (UUIDv7) | `job_id`, `provider_message_id`, `receipt_type` (`DELIVERED`, `BOUNCE_HARD`, `BOUNCE_SOFT`, `FAILED`), `signature_verified` (BOOL), `provider_timestamp`, `received_at`. | FK `job_id`. | `MOD-13` / Internal Ops / `2` yrs |
| 20 | `InAppNotification` (`in_app_notifications`) | User's authenticated in-app notification inbox item. | `in_app_id` (UUIDv7) | `job_id` (UNIQUE), `recipient_subject_id`, `category_code`, `priority`, `title`, `body`, `action_ref`, `requires_ack` (BOOL), `read_at`, `acknowledged_at`, `expires_at`, `created_at`. | FK `job_id`. | `MOD-13` / Internal PII / `1` yr or `expires_at` |
| 21 | `DeviceTokenReference` (`device_token_references`) | Registered push device token lifecycle record. | `device_token_id` (UUIDv7) | `subject_id`, `platform` (`ANDROID`, `IOS`, `WEB_PUSH`), `token_hash` (UNIQUE), `encrypted_token`, `status` (`ACTIVE`, `INVALIDATED`, `REVOKED`), `last_seen_at`, `invalidated_at`. | Logical ref `MOD-01`. | `MOD-13` / Restricted / Until revoked + `90d` |
| 22 | `CommunicationAnnouncement` (`communication_announcements`) | Institutional announcement master record. | `announcement_id` (UUIDv7) | `announcement_code` (UNIQUE), `category_code`, `priority`, `channels_json`, `title_en`, `title_gu`, `title_hi`, `body_en`, `body_gu`, `body_hi`, `lifecycle_status`, `supersedes_announcement_id`, `created_by`, `publish_at`, `expires_at`. | 1:N `announcement_audiences`, `announcement_approvals`, `announcement_publications`. | `MOD-13` / Public or Internal / `7` yrs |
| 23 | `AnnouncementAudience` (`announcement_audiences`) | Scoped audience targeting predicates for an announcement. | `audience_id` (UUID) | `announcement_id`, `scope_type` (`UNIVERSITY`, `FACULTY`, `DEPARTMENT`, `PROGRAM`, `HOSTEL`, `ROLE`), `scope_ref_id`, `estimated_recipient_count`. | FK `announcement_id`. | `MOD-13` / Internal / `7` yrs |
| 24 | `AnnouncementApproval` (`announcement_approvals`) | Dual-control approval record (`SoD-NTF-02`). | `ann_approval_id` (UUIDv7) | `announcement_id`, `approver_subject_id` (`CHECK <> created_by`), `decision`, `remarks`, `decided_at`. | FK `announcement_id`. | `MOD-13` / Audit / `7` yrs |
| 25 | `AnnouncementPublication` (`announcement_publications`) | Execution record of a published/cancelled announcement run. | `publication_id` (UUIDv7) | `announcement_id`, `status` (`PUBLISHED`, `CANCELLED`, `COMPLETED`), `total_jobs_created`, `published_at`, `cancelled_at`, `cancel_reason`. | FK `announcement_id`. | `MOD-13` / Internal Ops / `7` yrs |
| 26 | `RetryPolicy` (`retry_policies`) | Reusable exponential-backoff retry configuration. | `retry_policy_id` (UUID) | `policy_code` (UNIQUE), `max_attempts`, `initial_delay_secs`, `backoff_multiplier` (`NUMERIC(4,2)`), `max_delay_secs`, `jitter_enabled` (BOOL). | 1:N `notification_policies`. | `MOD-13` / Internal Config / Indefinite |
| 27 | `DeadLetterRecord` (`dead_letter_records`) | Failed events/jobs awaiting ops inspection & replay. | `dlq_id` (UUIDv7) | `entity_type` (`EVENT`, `JOB`), `entity_id`, `failure_category`, `sanitized_error_summary`, `replay_count`, `status` (`OPEN`, `REPLAYED`, `DISCARDED`), `created_at`, `resolved_by`. | Logical ref to event/job. | `MOD-13` / Internal Ops / `1` yr |
| 28 | `IdempotencyRecord` (`idempotency_records`) | Deduplication store for inbound producer events. | `idempotency_id` (UUIDv7) | `source_module`, `idempotency_key` (UNIQUE pair), `payload_sha256`, `event_id`, `expires_at`, `created_at`. | FK `event_id`. | `MOD-13` / Internal Ops / `30`–`90` days |
| 29 | `TransactionalOutboxRecord` (`transactional_outbox_records`) | ACID outbox guaranteeing at-least-once orchestration dispatch. | `outbox_id` (UUIDv7) | `aggregate_type`, `aggregate_id`, `event_type`, `payload_json`, `status` (`PENDING`, `CLAIMED`, `PROCESSED`), `locked_until`, `created_at`, `processed_at`. | Logical ref. | `MOD-13` / Internal Ops / `14` days post-process |
| 30 | `CommunicationAuditEvent` (`communication_audit_events`) | Immutable SHA-256 hash-chained security & governance log. | `audit_event_id` (UUIDv7) | `event_type`, `entity_type`, `entity_id`, `actor_subject_id`, `actor_role_code`, `correlation_id`, `payload_diff_json`, `prev_hash`, `record_hash`, `occurred_at`. | Logical ref to all entities. | `MOD-13` / Security Audit / `7` yrs WORM |
| 31 | `DeliveryMetricSnapshot` (`delivery_metric_snapshots`) | Pre-aggregated anonymized KPI snapshots for `MOD-18`. | `snapshot_id` (UUIDv7) | `period_type` (`HOURLY`, `DAILY`, `MONTHLY`), `period_start`, `period_end`, `channel_code`, `source_module`, `events_received`, `jobs_queued`, `provider_accepted`, `confirmed_delivered`, `failed_count`, `dlq_count`, `p95_latency_ms`. | Logical ref. | `MOD-13` / Anonymized Aggregate / `7` yrs |
| 32 | `LanguageConfiguration` (`language_configurations`) | Supported BCP-47 languages & fallback ordering. | `language_code` (VARCHAR) | `display_name`, `is_default`, `fallback_language_code`, `requires_ucs2_sms` (BOOL), `is_active`. | Referenced by templates & preferences. | `MOD-13` / Public Config / Indefinite |
| 33 | `NotificationDigest` (`notification_digests`) | Batched digest container for non-urgent notifications. | `digest_id` (UUIDv7) | `subject_id`, `cadence`, `window_start`, `window_end`, `included_request_ids_json`, `status` (`COLLECTING`, `DISPATCHED`), `dispatched_job_id`. | FK `dispatched_job_id`. | `MOD-13` / Internal Ops / `90` days |
| 34 | `ProviderHealthRecord` (`provider_health_records`) | Sliding-window circuit-breaker & latency telemetry per provider. | `health_id` (UUIDv7) | `provider_ref_id`, `circuit_state` (`CLOSED`, `OPEN`, `HALF_OPEN`), `window_success_count`, `window_failure_count`, `avg_latency_ms`, `state_changed_at`, `checked_at`. | FK `provider_ref_id`. | `MOD-13` / Internal Ops / `90` days |

### 20.3 Indexes & ACID Transaction Boundaries

- **Key Indexes:** `uq_idempotency_module_key (source_module, idempotency_key)`, `idx_jobs_dequeue (current_status, priority, scheduled_for, created_at)`, `idx_inapp_user_unread (recipient_subject_id, read_at, created_at DESC)`, `idx_attempts_provider_msg (provider_message_id)`, `idx_audit_corr_time (correlation_id, occurred_at DESC)`.
- **ACID Boundaries:** Event ingestion (`NotificationEvent` + `IdempotencyRecord` + `TransactionalOutboxRecord` + `CommunicationAuditEvent`) commits atomically. Outbound provider HTTP/SMTP calls always execute **outside** DB transactions to prevent connection-pool exhaustion.

## 21. API Specification

MOD-13 defines **`46` conceptual REST endpoints** (`/api/v1/*`, JSON UTF-8, `MOD-01` JWT/mTLS, `Idempotency-Key`, RFC 9457 Problem Details). No endpoint ever returns raw provider credentials or internal secrets.

### 21.1 Event Ingestion, Producers & Schemas (`1`–`9`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Idempotency & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `POST` | `/api/v1/notifications/events` | Ingest a standardized notification event from a source module. | `RL-N08` | **Req:** CloudEvents envelope + `Idempotency-Key`. **Res:** `202 Accepted` (`event_id`, `status`). | Schema + secret guard; `200` on exact dup, `409` hash mismatch, `422` schema error. Audit: `EVENT_INGESTED`. |
| 2 | `GET` | `/api/v1/notifications/events/{event_id}` | Inspect ingestion & orchestration summary of an event. | `RL-N08` (Own), `RL-N03`, `RL-N10` | **Res:** `200 OK` event status & aggregate job counts. | Scoped to producer for `RL-N08`; `403`/`404`. |
| 3 | `POST` | `/api/v1/notifications/events/producers` | Register a new authorized `EventProducer` module. | `RL-N02`, `RL-N09` | **Req:** `module_code`, `service_principal_id`, `allowed_event_prefixes`, `rate_limit_per_min`. **Res:** `201 Created`. | Unique `module_code` (`409`). Audit: `PRODUCER_REGISTERED`. |
| 4 | `GET` | `/api/v1/notifications/events/producers` | List registered event producers and quota states. | `RL-N02`, `RL-N03`, `RL-N09`, `RL-N10` | **Res:** `200 OK` paginated producers. | Read-only; zero secrets exposed. |
| 5 | `PATCH` | `/api/v1/notifications/events/producers/{producer_id}` | Update producer prefixes, rate limits, or suspend/revoke. | `RL-N02`, `RL-N09` | **Req:** `status?`, `rate_limit_per_min?`, `reason`. **Res:** `200 OK`. | Immediate enforcement. Audit: `PRODUCER_UPDATED`. |
| 6 | `POST` | `/api/v1/notifications/events/schemas` | Register a versioned JSON Schema for an `event_type`. | `RL-N02` | **Req:** `producer_id`, `event_type`, `version`, `json_schema_doc`. **Res:** `201 Created`. | Validates valid Draft 2020-12 JSON Schema (`422`). Audit: `SCHEMA_REGISTERED`. |
| 7 | `GET` | `/api/v1/notifications/events/schemas` | List active and deprecated event schemas. | `RL-N02`, `RL-N03`, `RL-N04`, `RL-N10` | **Res:** `200 OK` schema versions. | Filter by `event_type` / `status`. |
| 8 | `POST` | `/api/v1/notifications/events/schemas/validate` | Dry-run validate a synthetic event payload against a schema. | `RL-N02`, `RL-N08` | **Req:** `event_type`, `version`, `sample_payload`. **Res:** `200 OK` (`valid`, `errors[]`). | Zero persistence; safe CI test hook. |
| 9 | `POST` | `/api/v1/notifications/events/{event_id}/replay` | Controlled authorized replay of a previously ingested event. | `RL-N03`, `RL-N09` | **Req:** `replay_reason`, `target_failed_only`. **Res:** `202 Accepted`. | Mandatory reason; blocks duplicate sends to already-delivered recipients. Audit: `EVENT_REPLAYED`. |

### 21.2 Policies, Templates & Languages (`10`–`20`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Idempotency & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 10 | `POST` | `/api/v1/notifications/policies` | Create a new `NotificationPolicy`. | `RL-N02` | **Req:** `event_type`, `classification`, `channels_ordered`, `template_code`, `retry_policy_id`, `ttl_seconds`. **Res:** `201 Created`. | Validates template & retry policy exist (`422`). Audit: `POLICY_CREATED`. |
| 11 | `GET` | `/api/v1/notifications/policies` | List configured notification policies. | `RL-N02`–`RL-N06`, `RL-N10` | **Res:** `200 OK` paginated policies. | Filter by `event_type`/`classification`. |
| 12 | `PUT` | `/api/v1/notifications/policies/{policy_id}` | Update a notification policy (mandatory flag gated by `RL-N06`). | `RL-N02`, `RL-N06` | **Req:** Updated policy fields + `change_reason`. **Res:** `200 OK`. | Audit diff recorded (`POLICY_UPDATED`). |
| 13 | `POST` | `/api/v1/notifications/templates` | Create a logical `NotificationTemplate` container. | `RL-N04` | **Req:** `template_code`, `event_type`, `owner_role_code`. **Res:** `201 Created`. | Unique `template_code` (`409`). Audit: `TEMPLATE_CREATED`. |
| 14 | `GET` | `/api/v1/notifications/templates` | List templates and published version statuses. | `RL-N02`–`RL-N07`, `RL-N10` | **Query:** `event_type`, `channel`, `lang`, `status`. **Res:** `200 OK`. | Read-only. |
| 15 | `POST` | `/api/v1/notifications/templates/{template_id}/versions` | Create a new localized `DRAFT` template version + variable schema. | `RL-N04` | **Req:** `channel`, `language_code`, `subject_template`, `body_template`, `variables[]`, `external_dlt_template_id?`. **Res:** `201 Created`. | Rejects unsafe template syntax (`422`). Audit: `TEMPLATE_VERSION_CREATED`. |
| 16 | `POST` | `/api/v1/notifications/templates/versions/{version_id}/submit` | Submit a `DRAFT` template version to `UNDER_REVIEW`. | `RL-N04` | **Res:** `200 OK` (`lifecycle_status: UNDER_REVIEW`). | Requires `>= 1` validated body. Audit: `TEMPLATE_SUBMITTED`. |
| 17 | `POST` | `/api/v1/notifications/templates/versions/{version_id}/review` | Approve/publish or reject a template version (`SoD-NTF-01`). | `RL-N05` | **Req:** `decision` (`APPROVE_PUBLISH`/`REJECT`), `remarks`, `effective_from?`. **Res:** `200 OK`. | `403` if `approved_by == created_by`. Audit: `TEMPLATE_REVIEWED`. |
| 18 | `POST` | `/api/v1/notifications/templates/versions/{version_id}/retire` | Retire an active template version. | `RL-N05`, `RL-N02` | **Req:** `retire_reason`. **Res:** `200 OK` (`RETIRED`). | Preserves historical references. Audit: `TEMPLATE_RETIRED`. |
| 19 | `POST` | `/api/v1/notifications/templates/versions/{version_id}/preview` | Safe sandbox render preview with SMS segment calculation. | `RL-N04`, `RL-N05` | **Req:** `sample_variables_json`. **Res:** `200 OK` (`rendered_subject`, `rendered_body`, `sms_encoding`, `sms_segments`). | Zero dispatch; validates variable schema. |
| 20 | `GET` | `/api/v1/notifications/templates/languages` | List supported BCP-47 languages and fallback rules. | All authenticated roles | **Res:** `200 OK` (`en`, `gu`, `hi` configs). | Cacheable read-only. |

### 21.3 Preferences, Consent, In-App Inbox & Device Tokens (`21`–`29`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Idempotency & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 21 | `GET` | `/api/v1/notifications/preferences/me` | Retrieve caller's current notification preferences & mandatory categories. | `RL-N01` | **Res:** `200 OK` preferences + read-only mandatory category list. | Scoped strictly to `caller.subject_id`. |
| 22 | `PUT` | `/api/v1/notifications/preferences/me` | Update language, optional channels, quiet hours, or digest cadence. | `RL-N01` | **Req:** Preference payload. **Res:** `200 OK`. | Rejects opt-out on mandatory/security categories (`422`). Audit: `PREFERENCES_UPDATED`. |
| 23 | `POST` | `/api/v1/notifications/consents/me` | Record explicit consent grant or withdrawal for an optional channel/category. | `RL-N01` | **Req:** `channel`, `category_code`, `purpose_version`, `consent_status`. **Res:** `201 Created`. | Immediate suppression on `WITHDRAWN`. Audit: `CONSENT_RECORDED`. |
| 24 | `GET` | `/api/v1/notifications/in-app` | List caller's in-app notifications with cursor pagination & unread filter. | `RL-N01` | **Query:** `unread_only`, `category`, `cursor`, `limit`. **Res:** `200 OK` + `unread_count`. | Excludes expired items; strict `recipient_subject_id == caller`. |
| 25 | `POST` | `/api/v1/notifications/in-app/{in_app_id}/read` | Mark an in-app notification as `READ`. | `RL-N01` (Own) | **Res:** `200 OK` (`read_at`). | Idempotent; updates linked `DeliveryJob` to `READ`. |
| 26 | `POST` | `/api/v1/notifications/in-app/{in_app_id}/acknowledge` | Record explicit user acknowledgement of a mandatory notice. | `RL-N01` (Own) | **Res:** `200 OK` (`acknowledged_at`). | Idempotent; updates `DeliveryJob` to `ACKNOWLEDGED`. Audit: `NOTICE_ACKNOWLEDGED`. |
| 27 | `POST` | `/api/v1/notifications/devices` | Register or refresh an authenticated push `DeviceTokenReference`. | `RL-N01` | **Req:** `platform`, `device_token`. **Res:** `201 Created` (`device_token_id`). | Encrypts token at rest; deduplicates by `token_hash`. |
| 28 | `DELETE` | `/api/v1/notifications/devices/{device_token_id}` | Revoke a push device token (e.g., on logout or device loss). | `RL-N01` (Own) | **Res:** `204 No Content`. | Marks `REVOKED` immediately. Audit: `DEVICE_TOKEN_REVOKED`. |
| 29 | `POST` | `/api/v1/notifications/recipients/resolve-preview` | Estimate deduplicated recipient count for an authorized audience selector. | `RL-N06`, `RL-N07`, `RL-N02` | **Req:** `audience_rules[]`. **Res:** `200 OK` (`estimated_count`, `scope_authorized`). | Returns count only — zero student PII; `403` out-of-scope. |

### 21.4 Channel Config, Delivery Orchestration, Receipts & DLQ (`30`–`38`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Idempotency & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 30 | `GET` | `/api/v1/notifications/channels` | List channel configurations, enabled states, and provider health. | `RL-N02`, `RL-N03`, `RL-N09`, `RL-N10`, `RL-N12` | **Res:** `200 OK` channels + `circuit_state` (zero credentials). | Read-only. |
| 31 | `PUT` | `/api/v1/notifications/channels/{channel_code}` | Update channel rate caps, sandbox flag, or enablement. | `RL-N12`, `RL-N09` | **Req:** `is_enabled`, `max_rate_per_sec`, `sandbox_mode`, `reason`. **Res:** `200 OK`. | Audit: `CHANNEL_CONFIG_UPDATED`. |
| 32 | `POST` | `/api/v1/notifications/channels/{channel_code}/providers` | Register or update a provider adapter reference (`credential_vault_ref` only). | `RL-N12`, `RL-N09` | **Req:** `provider_code`, `adapter_class`, `endpoint_url`, `credential_vault_ref`, `timeout_ms`. **Res:** `201 Created`. | Rejects raw secrets (`422`). Audit: `PROVIDER_CONFIG_UPDATED`. |
| 33 | `GET` | `/api/v1/notifications/jobs` | Query delivery jobs by status, channel, event, or correlation ID. | `RL-N03`, `RL-N09`, `RL-N10`, `RL-N12` | **Query:** `status`, `channel`, `correlation_id`, `cursor`. **Res:** `200 OK`. | Returns metadata only — no decrypted contact PII. |
| 34 | `GET` | `/api/v1/notifications/jobs/{job_id}/attempts` | Retrieve attempt history and sanitized provider responses for a job. | `RL-N03`, `RL-N09`, `RL-N10` | **Res:** `200 OK` `DeliveryAttempt[]` + `DeliveryStatusHistory[]`. | Read-only. |
| 35 | `POST` | `/api/v1/notifications/jobs/{job_id}/cancel` | Cancel a `QUEUED` or `SCHEDULED` job prior to dispatch. | `RL-N03`, `RL-N06` | **Req:** `cancel_reason`. **Res:** `200 OK` (`CANCELLED`). | `409` if already dispatched. Audit: `JOB_CANCELLED`. |
| 36 | `POST` | `/api/v1/notifications/channels/{channel_code}/receipts` | Provider webhook endpoint for verified delivery/bounce receipts. | Signed Provider Webhook | **Req:** Provider payload + HMAC signature header. **Res:** `202 Accepted`. | `401` invalid signature; idempotent dedup. Audit: `RECEIPT_PROCESSED`. |
| 37 | `GET` | `/api/v1/notifications/dead-letter` | List open `DeadLetterRecord` entries for operational triage. | `RL-N03`, `RL-N09`, `RL-N10` | **Query:** `entity_type`, `status`, `cursor`. **Res:** `200 OK`. | Sanitized error summaries only. |
| 38 | `POST` | `/api/v1/notifications/dead-letter/{dlq_id}/replay` | Replay or discard a dead-lettered event or delivery job. | `RL-N03` | **Req:** `action` (`REPLAY`/`DISCARD`), `reason`. **Res:** `202 Accepted`. | Re-checks TTL expiry before requeuing. Audit: `DLQ_ACTION_EXECUTED`. |

### 21.5 Announcements, Audit & Analytics (`39`–`46`)

| # | Method | Endpoint | Purpose | Authorized Roles | Request / Response Summary | Validation, Idempotency & Audit |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 39 | `POST` | `/api/v1/notifications/announcements` | Create a new `DRAFT` institutional announcement with scoped audience. | `RL-N07` | **Req:** `category_code`, `priority`, `channels[]`, multilingual titles/bodies, `audiences[]`, `publish_at`, `expires_at`. **Res:** `201 Created`. | Enforces author's `MOD-08` scope (`403` out-of-scope). Audit: `ANNOUNCEMENT_CREATED`. |
| 40 | `GET` | `/api/v1/notifications/announcements` | List announcements (published for `RL-N01`; drafts/pending for authorized staff). | `RL-N01` (Pub), `RL-N06`, `RL-N07`, `RL-N03` | **Query:** `category`, `status`, `lang`, `cursor`. **Res:** `200 OK`. | Role-filtered projection. |
| 41 | `POST` | `/api/v1/notifications/announcements/{announcement_id}/submit` | Submit a `DRAFT` announcement for approval. | `RL-N07` (Own) | **Res:** `200 OK` (`UNDER_REVIEW`). | Validates audience & multilingual fields. Audit: `ANNOUNCEMENT_SUBMITTED`. |
| 42 | `POST` | `/api/v1/notifications/announcements/{announcement_id}/review` | Approve (schedule/publish) or reject an announcement (`SoD-NTF-02`). | `RL-N06` | **Req:** `decision` (`APPROVE`/`REJECT`), `remarks`. **Res:** `200 OK`. | `403` if self-approval or insufficient scope for university-wide broadcast. Audit: `ANNOUNCEMENT_REVIEWED`. |
| 43 | `POST` | `/api/v1/notifications/announcements/{announcement_id}/cancel` | Cancel a scheduled or in-progress announcement. | `RL-N06`, `RL-N03` | **Req:** `cancel_reason`. **Res:** `200 OK` (`CANCELLED`). | Cancels remaining `QUEUED`/`SCHEDULED` jobs. Audit: `ANNOUNCEMENT_CANCELLED`. |
| 44 | `POST` | `/api/v1/notifications/announcements/{announcement_id}/revise` | Create a linked corrective revision of a published announcement. | `RL-N07` | **Req:** Updated fields + `revision_reason`. **Res:** `201 Created` (`supersedes_announcement_id`). | Preserves original published notice immutably. Audit: `ANNOUNCEMENT_REVISED`. |
| 45 | `GET` | `/api/v1/notifications/audit-events` | Query hash-chained `communication_audit_events` & verify integrity. | `RL-N10`, `RL-N03` (Ops) | **Query:** `correlation_id`, `event_type`, `from`, `to`, `verify_chain`. **Res:** `200 OK` + `chain_valid`. | Strictly read-only (`SoD-NTF-03`). Audit: `AUDIT_LOG_QUERIED`. |
| 46 | `GET` | `/api/v1/notifications/metrics` | Retrieve anonymized `DeliveryMetricSnapshot` aggregates (`MOD-18` feed). | `RL-N02`, `RL-N03`, `RL-N06`, `RL-N11` | **Query:** `period_type`, `channel`, `source_module`, `from`, `to`. **Res:** `200 OK` metrics. | Zero recipient PII; distinguishes accepted vs. delivered vs. read. |

## 22. Workflow Specifications

### 22.1 End-to-End Event-to-Delivery Sequence Diagram

```mermaid
sequenceDiagram
    participant Producer as Source Module (e.g. MOD-04 / MOD-12)
    participant API as MOD-13 Ingestion & Policy Engine
    participant DB as PostgreSQL (notifications + Outbox)
    participant Worker as Async Delivery Worker
    participant Adapter as Channel Adapter (Email / SMS / Push / In-App)
    participant Provider as External Provider / Inbox

    Producer->>API: POST /api/v1/notifications/events (JWT + Idempotency-Key + CloudEvent)
    API->>API: Authenticate Producer, Validate JSON Schema & Secret Guard
    API->>DB: ACID Txn: Insert Event + IdempotencyRecord + Outbox + Audit
    API-->>Producer: 202 Accepted (event_id, correlation_id)
    Worker->>DB: Claim Outbox -> Evaluate Policy, Resolve Recipients, Check Preferences
    Worker->>Worker: Select Approved Template (Lang Fallback) & Safe Render
    Worker->>DB: Create DeliveryJobs (QUEUED or SCHEDULED)
    Worker->>Adapter: Dispatch Job (attempt_idempotency_key + timeout)
    Adapter->>Provider: Send Message (mTLS / Vault Credential Ref)
    Provider-->>Adapter: 202 Accepted (provider_message_id)
    Adapter-->>DB: Record DeliveryAttempt + Status = PROVIDER_ACCEPTED
    Provider-->>API: Async Signed Webhook DLR/DSN Receipt
    API->>DB: Verify HMAC -> Update Status = DELIVERED + Audit
```

### 22.2 Complete Workflow Specification Matrix (`WF-NTF-01`–`WF-NTF-26`)

| WF ID | Workflow Name | Trigger & Preconditions | Actors | Core Execution Steps | Data Changes & Authorization | Failure Conditions, Audit & Outcome |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`WF-NTF-01`** | **Source Module Publishes an Event** | Domain milestone in `MOD-01`–`MOD-20`. Pre: Registered producer & schema. | `RL-N08`, System | 1. Producer signs CloudEvent with `Idempotency-Key`. 2. Calls `POST /notification-events`. 3. MOD-13 validates & commits atomically to outbox. 4. Returns `202 Accepted`. | Inserts `notification_events`, `idempotency_records`, `transactional_outbox_records`. Auth: `RL-N08`. | Fail: `401`/`422`/`429`. Audit: `EVENT_INGESTED`. Outcome: Event durably persisted. |
| **`WF-NTF-02`** | **Event Producer Authentication** | Every inbound event API request. Pre: Active `EventProducer`. | System, `MOD-01` | 1. Verify `MOD-01` JWT/mTLS identity. 2. Confirm producer `status == 'ACTIVE'`. 3. Verify `event_type` matches `allowed_event_prefixes` and `classification` is permitted. | Read-only (logs denials). Auth: `MOD-01` trust anchor. | Fail: `401` bad token, `403` suspended/unpermitted prefix. Audit: `PRODUCER_AUTH_FAILED`. Outcome: Zero spoofed events. |
| **`WF-NTF-03`** | **Event Schema Validation** | Authenticated event received. Pre: Active `EventSchemaVersion`. | System | 1. Lookup schema by `(event_type, schema_version)`. 2. Validate types, RFC 3339 timestamps, required fields, and secret-pattern guard. 3. Reject invalid payloads cleanly. | None on failure. Auth: System. | Fail: `422` schema error or secret detected. Audit: `EVENT_REJECTED`. Outcome: Strictly typed input. |
| **`WF-NTF-04`** | **Duplicate Event Detection** | Retry or duplicate submission with existing `(source_module, idempotency_key)`. | System | 1. Lookup `idempotency_records`. 2. Compare `payload_sha256`. 3. If identical, return `200 OK` with original `event_id`; if different, return `409 Conflict`. | Read-only on duplicate. Auth: System. | Fail: `409 ERR_NTF_IDEMPOTENCY_MISMATCH`. Audit: `DUPLICATE_EVENT_HANDLED`. Outcome: Zero duplicate fan-out. |
| **`WF-NTF-05`** | **Notification Policy Evaluation** | Worker claims outbox event. Pre: Active `NotificationPolicy`. | System | 1. Match `NotificationPolicy` by `event_type`. 2. Determine ordered channels, priority, mandatory/quiet-hours/safe-preview flags, and TTL. 3. Create `NotificationRequest`. | Inserts `notification_requests`. Auth: System worker. | Fail: No active policy → `DeadLetterRecord`. Audit: `POLICY_EVALUATED`. Outcome: Routing blueprint locked. |
| **`WF-NTF-06`** | **Recipient Resolution** | `NotificationRequest` created. Pre: Valid `recipient_ref` or audience rule. | System, `MOD-01`, `MOD-08` | 1. Resolve individual `subject_id` or dynamic cohort (`MOD-03`/`08`/`10`/`11`). 2. Deduplicate `subject_id`s. 3. Fetch active verified channel endpoints. 4. Log invalid/unavailable counts. | Inserts `notification_recipient_references`, `recipient_resolution_records`. Auth: Scoped service token. | Fail: Partial invalid recipients skipped & logged; cohort source outage retries via outbox. Audit: `RECIPIENTS_RESOLVED`. Outcome: Clean deduplicated list. |
| **`WF-NTF-07`** | **Preference Evaluation** | Resolved recipient list ready. Pre: `NotificationPolicy` loaded. | System | 1. Load `NotificationPreference` & `NotificationConsentRecord`. 2. If `is_mandatory`, bypass opt-outs; else suppress opted-out/unconsented channels. 3. Check quiet hours & digest eligibility. | Updates `suppression_reason` or assigns `scheduled_for` / `digest_id`. Auth: System. | Fail: Missing user pref record → apply safe institutional defaults. Audit: `PREFERENCE_EVALUATED`. Outcome: Compliant dispatch set. |
| **`WF-NTF-08`** | **Template Selection** | Permitted `(recipient, channel)` pair determined. Pre: Published template exists. | System | 1. Lookup `PUBLISHED` `NotificationTemplateVersion` for `(template_code, channel, preferred_lang)`. 2. If missing, step through `LanguageConfiguration` fallback (`en`). | Binds `template_version_id`. Auth: System. | Fail: No published version in any fallback language → `FAILED` + ops alert. Audit: `LANG_FALLBACK_USED` (when triggered). Outcome: Approved version bound. |
| **`WF-NTF-09`** | **Template Variable Validation** | Template version selected. Pre: `TemplateVariableDefinition` rows exist. | System | 1. Verify all `is_required` variables present in `context_ref`. 2. Validate data types, max lengths, and `pii_restricted` constraints. 3. Reject mismatches fail-closed. | Marks job `FAILED` on error. Auth: System. | Fail: `ERR_NTF_TEMPLATE_VAR_MISMATCH`. Audit: `TEMPLATE_VAR_FAILED`. Outcome: Zero broken placeholders. |
| **`WF-NTF-10`** | **Multilingual Message Rendering** | Variables validated. Pre: Logic-less sandbox renderer active. | System | 1. Render `en`/`gu`/`hi` subject & body with context-aware HTML/URL/control-char escaping. 2. Run post-render secret scan & length/segment check. 3. Store `rendered_payload_hash`. | Updates `delivery_jobs` (`VALIDATED`). Auth: System. | Fail: Injection/secret detected → abort & alert `MOD-19`. Audit: `MESSAGE_RENDERED`. Outcome: Safe localized payload. |
| **`WF-NTF-11`** | **Notification Queue Creation** | Validated jobs ready. Pre: `now_utc < expires_at`. | System | 1. Set status `QUEUED` (immediate) or `SCHEDULED` (quiet hours / future time). 2. Persist `delivery_jobs` & initial `delivery_status_history` in batch transaction. | Inserts `delivery_jobs`, `delivery_status_history`. Auth: System. | Fail: DB contention → retry batch idempotently. Audit: `JOBS_QUEUED`. Outcome: Ready for priority workers. |
| **`WF-NTF-12`** | **Scheduled Delivery** | Scheduler tick (`30s` interval). Pre: `SCHEDULED` jobs due. | System | 1. Query `SCHEDULED` jobs where `scheduled_for <= now_utc`. 2. Expire any past `expires_at` (`EXPIRED`). 3. Re-verify consent for optional notices; transition eligible jobs to `QUEUED`. | Updates `delivery_jobs.current_status`. Auth: System worker. | Fail: Consent withdrawn → transition to `CANCELLED`. Audit: `SCHEDULED_JOB_PROMOTED`. Outcome: Timely deferred dispatch. |
| **`WF-NTF-13`** | **Email Delivery** | Email worker claims `QUEUED` job. Pre: Email channel enabled & circuit closed. | System, Email Adapter | 1. Fetch vault ref & render MIME multipart (`plain` + `html`). 2. Dispatch with `10s` timeout & `attempt_idempotency_key`. 3. Record `DeliveryAttempt` & set `PROVIDER_ACCEPTED`. | Inserts `delivery_attempts`; updates `delivery_jobs`. Auth: Adapter service role. | Fail: Timeout/`5xx` → `WF-NTF-17`; `5xx` hard bounce → `FAILED`. Audit: `EMAIL_DISPATCHED`. Outcome: Handed to mail relay. |
| **`WF-NTF-14`** | **SMS Delivery** | SMS worker claims `QUEUED` job. Pre: SMS enabled, DLT metadata valid. | System, SMS Adapter | 1. Detect `GSM-7` vs. `UCS-2` (Gujarati/Hindi) & enforce segment cap. 2. Attach `external_dlt_template_id` & `sender_header_code`. 3. Dispatch under rate limit & record `PROVIDER_ACCEPTED`. | Inserts `delivery_attempts`; updates `delivery_jobs`. Auth: Adapter service role. | Fail: Rate limit/timeout → `WF-NTF-17`; invalid DLT/number → `FAILED`. Audit: `SMS_DISPATCHED`. Outcome: Queued at SMS gateway. |
| **`WF-NTF-15`** | **In-App Notification Creation** | In-App worker claims `QUEUED` job. Pre: Valid `recipient_subject_id`. | System, In-App Adapter | 1. Insert row into `in_app_notifications` with `expires_at` and `requires_ack`. 2. Atomically set `DeliveryJob` status to `DELIVERED`. | Inserts `in_app_notifications`; updates `delivery_jobs`. Auth: System. | Fail: Unique `job_id` constraint guarantees idempotency. Audit: `IN_APP_DELIVERED`. Outcome: Immediately visible in user inbox. |
| **`WF-NTF-16`** | **Push Notification Delivery** | Push worker claims `QUEUED` job. Pre: Active `DeviceTokenReference`. | System, Push Adapter | 1. Construct privacy-safe lock-screen payload (`<= 4 KB`, opaque `in_app_id` only). 2. Dispatch to push service. 3. If `UNREGISTERED`, mark token `INVALIDATED` and trigger `IN_APP` fallback. | Updates `device_token_references` (if invalid), inserts `delivery_attempts`. Auth: Adapter role. | Fail: Invalid token → `FAILED` (no retry); transient `5xx` → `WF-NTF-17`. Audit: `PUSH_DISPATCHED`. Outcome: Safe push alert. |
| **`WF-NTF-17`** | **Provider Failure and Retry** | Adapter returns transient error/timeout/`429`. Pre: `attempt_count < max_attempts`. | System | 1. Increment `attempt_count` & update `provider_health_records` (trip circuit if threshold hit). 2. Compute `next_retry_at` via exponential backoff + full jitter. 3. Transition to `RETRY_PENDING`. | Updates `delivery_jobs`, `provider_health_records`. Auth: System. | Fail: `attempt_count >= max_attempts` → `WF-NTF-18`; TTL passed → `EXPIRED`. Audit: `RETRY_SCHEDULED`. Outcome: Resilient non-storm retry. |
| **`WF-NTF-18`** | **Dead-Letter Handling** | Retries exhausted or unmapped event policy. | System, `RL-N03` | 1. Transition job to `DEAD_LETTER` & insert `dead_letter_records` with sanitized summary. 2. Alert `RL-N03`. 3. `RL-N03` inspects & triggers controlled replay or discard with reason. | Inserts `dead_letter_records`; updates job on replay. Auth: System / `RL-N03`. | Fail: Expired job blocked from blind replay without override. Audit: `DLQ_RECORDED`, `DLQ_REPLAYED`. Outcome: Zero silent message loss. |
| **`WF-NTF-19`** | **Delivery Receipt Processing** | Provider sends async DLR/DSN webhook. Pre: Signed webhook secret configured. | Provider, System | 1. Verify HMAC signature (`401` on mismatch). 2. Lookup job by `provider_message_id`. 3. Persist `delivery_receipts` & advance status monotonically (`DELIVERED` or `FAILED`). | Inserts `delivery_receipts`; updates `delivery_jobs` & `delivery_status_history`. Auth: Signed webhook. | Fail: Bad HMAC (`401`), unknown ID (`202` logged anomaly). Audit: `RECEIPT_PROCESSED`. Outcome: Accurate delivery telemetry. |
| **`WF-NTF-20`** | **User Reads In-App Notification** | User opens/acknowledges notification in portal. Pre: `recipient_subject_id == caller`. | `RL-N01` | 1. Validate ownership (`403` otherwise). 2. Set `read_at` (and `acknowledged_at` if confirmed). 3. Advance linked `DeliveryJob` to `READ`/`ACKNOWLEDGED`. | Updates `in_app_notifications` & `delivery_jobs`. Auth: `RL-N01` (`Own`). | Fail: `403` peer ID, `404` expired. Audit: `NOTICE_ACKNOWLEDGED` (for mandatory notices). Outcome: Verified human read/ack. |
| **`WF-NTF-21`** | **Announcement Approval** | `RL-N07` submits `DRAFT` announcement. Pre: `RL-N06` has required audience scope & `!= created_by`. | `RL-N07`, `RL-N06` | 1. Validate `SoD-NTF-02` & scope authority (`UNIVERSITY` requires central `RL-N06`). 2. Review multilingual text & estimated recipient count. 3. Record `AnnouncementApproval` (`APPROVED`/`REJECTED`). | Inserts `announcement_approvals`; updates announcement status. Auth: `RL-N06`. | Fail: `403` self-approval or insufficient scope. Audit: `ANNOUNCEMENT_APPROVED`. Outcome: Authorized for publication. |
| **`WF-NTF-22`** | **Targeted Announcement Publication** | `APPROVED` announcement reaches `publish_at`. Pre: Not cancelled or expired. | System | 1. Create `AnnouncementPublication`. 2. Resolve & deduplicate `AnnouncementAudience` in `500`-recipient chunks. 3. Fan out `DeliveryJob`s at configured priority without starving `CRITICAL` queues. | Inserts `announcement_publications`, `notification_requests`, `delivery_jobs`. Auth: System. | Fail: Partial chunk failure retried idempotently. Audit: `ANNOUNCEMENT_PUBLISHED`. Outcome: Controlled, audited reach. |
| **`WF-NTF-23`** | **Announcement Cancellation** | Approver/Ops cancels scheduled or active announcement. Pre: Not fully completed. | `RL-N06`, `RL-N03` | 1. Record mandatory `cancel_reason`. 2. Mark `AnnouncementPublication` `CANCELLED`. 3. Bulk-cancel all remaining `QUEUED`/`SCHEDULED` jobs for that publication. | Updates publication & pending `delivery_jobs`. Auth: `RL-N06`/`RL-N03`. | Fail: Already-sent external emails/SMS cannot be recalled (reported honestly). Audit: `ANNOUNCEMENT_CANCELLED`. Outcome: Remaining fan-out halted. |
| **`WF-NTF-24`** | **User Updates Notification Preferences** | User edits language, quiet hours, or optional channels. Pre: Authenticated `RL-N01`. | `RL-N01` | 1. Validate mandatory categories remain enabled (`422` if opt-out attempted). 2. Persist `notification_preferences` & any `notification_consent_records`. 3. Cancel pending optional scheduled jobs on opt-out. | Updates `notification_preferences`, inserts `notification_consent_records`. Auth: `RL-N01` (`Own`). | Fail: `422 ERR_NTF_MANDATORY_CATEGORY`. Audit: `PREFERENCES_UPDATED`. Outcome: Preferences enforced immediately. |
| **`WF-NTF-25`** | **Security-Sensitive Notification Handling** | `MOD-01`, `MOD-09`, or `MOD-19` emits `SECURITY_ACCOUNT` or `RESTRICTED_SENSITIVE` event. | `RL-N08`, System | 1. Enforce `safe_preview_only = true` & secret-pattern guard. 2. Override opt-outs/quiet hours per policy. 3. Send generic portal-check prompt on Email/SMS/Push (`zero` sensitive details). 4. Mask audit payload. | Inserts masked event, jobs & `communication_audit_events`. Auth: Authorized producer. | Fail: Secret detected in context → reject `422` + alert `MOD-19`. Audit: `SENSITIVE_NOTICE_DISPATCHED`. Outcome: Urgent alert with zero leakage. |
| **`WF-NTF-26`** | **Notification Analytics Generation** | Hourly/daily/monthly aggregation job. Pre: Completed window logs. | System, `RL-N11`, `MOD-18` | 1. Compute all 16 metrics (Section 24) per channel & source module. 2. Keep `provider_accepted`, `confirmed_delivered`, `read`, and `acknowledged` strictly separate. 3. Persist `delivery_metric_snapshots` & publish to `MOD-18`. | Inserts `delivery_metric_snapshots`. Auth: System / `RL-N11`. | Fail: Job retries idempotently per `(period_type, period_start)`. Audit: `METRICS_SNAPSHOT_GENERATED`. Outcome: Accurate, privacy-safe KPIs. |

## 23. Security and Privacy

### 23.1 Security & Privacy Functional Requirements (`FR-NTF-085`–`FR-NTF-094`)

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-085` | All module-to-module ingestion calls and provider webhooks shall enforce TLS 1.3 and cryptographic authentication (signed JWT/mTLS or HMAC-SHA256 webhook signatures). | System | Must | `TS-NTF-002`, `TS-NTF-016` |
| `FR-NTF-086` | The system shall prohibit raw passwords, OTP codes in persistent logs, payment card PANs/CVVs, full welfare/medical narratives, and cybersecurity exploit/forensic details across all event payloads, templates, and logs. | System | Must | `TS-NTF-020` |
| `FR-NTF-087` | All notifications shall be attachment-free by default; where an institutional document must be viewed, notifications shall contain only an authenticated portal reference (`action_ref`) rather than emailing sensitive PDFs. | System | Must | `TS-NTF-020` |
| `FR-NTF-088` | Links embedded in templates shall pass strict domain allowlist validation (configured institutional HTTPS domains only), blocking `javascript:`, `data:`, and arbitrary open-redirect URLs (`SRC-NTF-004`). | System | Must | `TS-NTF-020` |
| `FR-NTF-089` | Provider credentials shall reside exclusively in an external secret vault referenced via `credential_vault_ref`, supporting zero-downtime secret rotation without redeploying code. | `RL-N09`, `RL-N12` | Must | `TS-NTF-020` |
| `FR-NTF-090` | Sensitive fields at rest (`encrypted_token`, `context_ref_json` where needed, encrypted backups) shall be protected with AES-256 encryption. | System | Must | `TS-NTF-020` |
| `FR-NTF-091` | Bulk communication rate limits and anomaly detectors shall alert `RL-N03` and `MOD-19` if any producer or announcement triggers abnormal volume spikes or high recipient bounce rates (`> 10%`). | System, `MOD-19` | Must | `TS-NTF-019` |
| `FR-NTF-092` | `communication_audit_events` shall be append-only (`REVOKE UPDATE, DELETE`) with SHA-256 hash chaining (`record_hash = SHA256(prev_hash || canonical_payload)`). | System | Must | `TS-NTF-021` |
| `FR-NTF-093` | Automated retention jobs shall purge expired `in_app_notifications`, `idempotency_records` (`30–90d`), and `transactional_outbox_records` (`14d`), while preserving `7`-year WORM audit and consent records. | System | Must | `TS-NTF-021` |
| `FR-NTF-094` | Application logs shall automatically redact email addresses, phone numbers, device tokens, and OTP-like digits before writing to stdout/log collectors. | System | Must | `TS-NTF-020` |

## 24. Analytics and Monitoring

### 24.1 Delivery State Semantics Rule

MOD-13 strictly separates four distinct telemetry states and **never** conflates them:
- **`PROVIDER_ACCEPTED`:** External relay/gateway returned HTTP `2xx`/SMTP `250` (proves handoff only, NOT handset/inbox receipt).
- **`DELIVERED`:** Verified by signed provider DLR/DSN callback (Email/SMS) or atomic DB commit (`IN_APP`).
- **`READ`:** Verified **only** by an authenticated `IN_APP` read API call (never inferred from email tracking pixels or SMS).
- **`ACKNOWLEDGED`:** Verified **only** by an explicit authenticated user confirmation call.

### 24.2 Operational Metrics (`MET-NTF-01`–`MET-NTF-16`) & Functional Requirements (`FR-NTF-095`–`FR-NTF-104`)

| Metric ID | Metric Name | Exact Formula | Source Table(s) |
| :--- | :--- | :--- | :--- |
| `MET-NTF-01` | **Events Received** | `COUNT(event_id)` in period | `notification_events` |
| `MET-NTF-02` | **Events Rejected** | `COUNT(audit_event_id)` where `event_type = 'EVENT_REJECTED'` | `communication_audit_events` |
| `MET-NTF-03` | **Notifications Created** | `COUNT(request_id)` in period | `notification_requests` |
| `MET-NTF-04` | **Notifications Queued** | `COUNT(job_id)` entering `QUEUED` | `delivery_jobs` |
| `MET-NTF-05` | **Delivery Attempts** | `COUNT(attempt_id)` | `delivery_attempts` |
| `MET-NTF-06` | **Provider Acceptance Rate (%)** | `(COUNT(status IN ('PROVIDER_ACCEPTED','DELIVERED','READ','ACKNOWLEDGED')) / COUNT(dispatched_jobs)) * 100` | `delivery_jobs` |
| `MET-NTF-07` | **Confirmed Delivery Rate (%)** | `(COUNT(status IN ('DELIVERED','READ','ACKNOWLEDGED')) / COUNT(dispatched_jobs)) * 100` *(channels supporting DLR/In-App only)* | `delivery_jobs`, `delivery_receipts` |
| `MET-NTF-08` | **Failed Delivery Rate (%)** | `(COUNT(status = 'FAILED') / COUNT(dispatched_jobs)) * 100` | `delivery_jobs` |
| `MET-NTF-09` | **Retry Count & Ratio** | `SUM(GREATEST(attempt_count - 1, 0))` | `delivery_jobs` |
| `MET-NTF-10` | **Dead-Letter Count** | `COUNT(dlq_id)` where `status = 'OPEN'` | `dead_letter_records` |
| `MET-NTF-11` | **Channel-Wise Performance** | Acceptance, delivery, failure, and `P95` latency grouped by `channel_code` | `delivery_jobs`, `delivery_attempts` |
| `MET-NTF-12` | **Provider Error Rate (%)** | `(COUNT(error_class IS NOT NULL) / COUNT(attempt_id)) * 100` per `provider_ref_id` | `delivery_attempts` |
| `MET-NTF-13` | **Queue Processing Latency** | `P50` & `P95(attempt.started_at - job.created_at)` (excluding intentional `SCHEDULED` delay) | `delivery_jobs`, `delivery_attempts` |
| `MET-NTF-14` | **Template Usage** | `COUNT(job_id)` grouped by `template_version_id` & `language_code` | `delivery_jobs` |
| `MET-NTF-15` | **Announcement Reach** | `total_jobs_created`, `confirmed_delivered`, and `in_app_read` per `publication_id` | `announcement_publications`, `delivery_jobs` |
| `MET-NTF-16` | **Preference Distribution** | Anonymized counts by `preferred_lang` & channel opt-in (`k >= 10` suppression) | `notification_preferences` |

| Req ID | Requirement Statement | Primary Actors | Priority | Verification |
| :--- | :--- | :--- | :---: | :--- |
| `FR-NTF-095` | The system shall compute all 16 metrics (`MET-NTF-01`–`MET-NTF-16`) using exact decimal arithmetic (`NUMERIC(10,2)`) and persist periodic `delivery_metric_snapshots`. | System | Must | `TS-NTF-021` |
| `FR-NTF-096` | The system shall never report Email or SMS deliveries as `READ`; read metrics shall be populated strictly from authenticated `in_app_notifications.read_at` timestamps. | System | Must | `TS-NTF-016` |
| `FR-NTF-097` | Preference distribution and cohort analytics shall enforce `k >= 10` suppression and strip all `subject_id` identifiers before exposing to `RL-N11` or `MOD-18`. | System, `MOD-18` | Must | `TS-NTF-020` |
| `FR-NTF-098` | The system shall expose Prometheus-compatible operational gauges (queue depth per priority, DLQ open count, provider circuit state, webhook error rate). | `RL-N03`, `RL-N09` | Must | `TS-NTF-012` |
| `FR-NTF-099` | Automated operational alerts shall trigger when `CRITICAL` queue latency exceeds `60s`, any provider circuit opens, or DLQ growth exceeds configurable thresholds. | System, `RL-N03` | Must | `TS-NTF-013`, `TS-NTF-015` |
| `FR-NTF-100` | The system shall provide `RL-N10` (Security Auditor) read-only filtered audit queries and cryptographic hash-chain verification over `communication_audit_events`. | `RL-N10` | Must | `TS-NTF-021` |
| `FR-NTF-101` | Source modules (`RL-N08`) may query aggregate delivery status by their own `event_id` without accessing raw recipient contact addresses. | `RL-N08` | Must | `TS-NTF-022` |
| `FR-NTF-102` | The system shall track language-fallback frequency (`LANG_FALLBACK_USED`) so `RL-N04` can prioritize missing Gujarati/Hindi template translations. | `RL-N04`, System | Should | `TS-NTF-008` |
| `FR-NTF-103` | The system shall enforce bounded retention on raw delivery attempts while retaining anonymized `delivery_metric_snapshots` for longitudinal university benchmarking. | System | Must | `TS-NTF-021` |
| `FR-NTF-104` | The system shall support exporting scheduled anonymized metric batches to `MOD-18` via authenticated pull/push contract without exposing recipient PII. | System, `MOD-18` | Must | `TS-NTF-022` |

## 25. Non-Functional Requirements

> **Governance Notice:** All quantitative targets below are **proposed engineering targets (`E4`)** and do not constitute official university service commitments.

| NFR ID | Category | Requirement Specification | Proposed Target Metric (`E4`) |
| :--- | :--- | :--- | :--- |
| `NFR-NTF-001` | **Performance** | Event ingestion (`POST /notification-events`) and in-app inbox reads shall remain fast and non-blocking. | `P95 <= 150 ms` (ingestion), `P95 <= 200 ms` (inbox read) |
| `NFR-NTF-002` | **Scalability** | Architecture shall handle exam-result and admission-merit bursts without dropping events. | `>= 100,000` notifications/hour sustained; `>= 500` events/sec burst |
| `NFR-NTF-003` | **Availability** | Core ingestion, outbox persistence, and in-app notifications shall remain available even during external provider outages. | `99.9%` ingestion/in-app uptime target |
| `NFR-NTF-004` | **Reliability** | Transactional outbox + worker lease recovery guarantees at-least-once processing for every accepted event. | `0` silently dropped accepted events |
| `NFR-NTF-005` | **Durability** | All accepted events, consent records, and audit entries shall be durably committed to ACID storage before returning `202`. | `100%` ACID commit prior to `202` response |
| `NFR-NTF-006` | **Recovery** | Automated encrypted backups and worker crash recovery via lease expiry. | `RPO <= 15` mins, `RTO <= 1` hr; worker lease reclaim `<= 60s` |
| `NFR-NTF-007` | **Security** | Strict producer auth, mTLS/HMAC verification, SSTI/XSS prevention, vault-only secrets, and zero secret logging. | `0` high/critical security findings |
| `NFR-NTF-008` | **Privacy** | Strict lock-screen privacy, attachment-free defaults, redacted logs, and `k >= 10` aggregate suppression. | `100%` automated privacy-guard pass rate |
| `NFR-NTF-009` | **Maintainability** | Clean adapter interfaces separating core orchestration from provider-specific SDKs. | `100%` provider-agnostic core domain tests |
| `NFR-NTF-010` | **Observability** | End-to-end `correlation_id` propagation, structured JSON logs, Prometheus metrics, `/health/live` & `/health/ready`. | `100%` traced jobs and attempts |
| `NFR-NTF-011` | **Accessibility** | Plain-text email alternatives, semantic UTF-8 headings, concise readable language, and screen-reader-friendly metadata fields (WCAG 2.2 AA content guidance). | `100%` multipart plain+HTML email templates |
| `NFR-NTF-012` | **Internationalization** | Full UTF-8 and Unicode (`UCS-2` SMS) fidelity for `English`, `Gujarati`, `Hindi`, and BCP-47 extensible locales, plus `Asia/Kolkata` timezone scheduling. | `100%` Indic script round-trip integrity |
| `NFR-NTF-013` | **Compatibility** | PostgreSQL production schema with full SQLite local Termux test parity and zero Docker dependency for local validation. | `100%` unit/validator pass on Termux |
| `NFR-NTF-014` | **API Responsiveness** | Consistent OpenAPI 3.1 contracts, RFC 9457 error objects, and cursor pagination across all 46 endpoints. | `100%` OpenAPI contract conformance |

## 26. Error Handling

All API errors follow **IETF RFC 9457 Problem Details** (`SRC-NTF-002`) with `correlation_id` and zero leaked stack traces or secrets:

| HTTP Status | Error Code | Condition | Recovery Guidance |
| :--- | :--- | :--- | :--- |
| `400 Bad Request` | `ERR_NTF_MALFORMED_REQUEST` | Invalid JSON, malformed UUID, or invalid RFC 3339 timestamp. | Fix payload syntax. |
| `401 Unauthorized` | `ERR_NTF_AUTH_FAILED` | Invalid/expired producer JWT, missing mTLS cert, or invalid webhook HMAC. | Refresh credentials / verify webhook secret. |
| `403 Forbidden` | `ERR_NTF_FORBIDDEN` | Unpermitted `event_type` prefix, out-of-scope audience, `SoD-NTF-01`/`02` violation, or suspended producer. | Request proper role/scope authorization. |
| `404 Not Found` | `ERR_NTF_NOT_FOUND` | Unknown event, job, template, or in-app notification ID. | Verify reference ID. |
| `409 Conflict` | `ERR_NTF_IDEMPOTENCY_MISMATCH` / `ERR_NTF_INVALID_STATE` | Reused `Idempotency-Key` with different payload hash, or cancelling already-dispatched job. | Generate new key for distinct event or inspect existing status. |
| `422 Unprocessable Entity` | `ERR_NTF_SCHEMA_INVALID` / `ERR_NTF_SENSITIVE_PAYLOAD_BLOCKED` / `ERR_NTF_MANDATORY_CATEGORY` | Event fails JSON Schema, contains prohibited secret pattern, missing template variable, or mandatory opt-out attempted. | Correct payload or policy compliance. |
| `429 Too Many Requests` | `ERR_NTF_RATE_LIMITED` | Producer ingestion quota exceeded. | Honor `Retry-After` header with backoff. |
| `503 Service Unavailable` | `ERR_NTF_PROVIDER_CIRCUIT_OPEN` | Downstream dependency temporarily degraded (internal ingestion still queues if DB healthy). | Retry after cooldown. |

## 27. Testing and Acceptance Criteria

### 27.1 Synthetic Test Scenarios (`TS-NTF-001`–`TS-NTF-022`)

> **Execution Status Notice:** All `22` test scenarios below are **specification-level planned tests (`Status: Planned` — not yet executed)** using 100% synthetic identities (`SYN-STU-2001`), fake contacts (`syn.user@example.invalid`, `+91-90000-00001`), and `SANDBOX_MOCK` channel adapters.

| Test ID | Scenario | Synthetic Input / Action | Expected Outcome | Status |
| :--- | :--- | :--- | :--- | :---: |
| `TS-NTF-001` | Valid event ingestion | Registered `MOD-12` emits valid `msudi.helpdesk.ticket.created.v1` event. | `202 Accepted`, outbox row committed, `IN_APP` & `SANDBOX_MOCK` email dispatched. | `Planned` |
| `TS-NTF-002` | Invalid producer | Unregistered module or suspended producer calls `POST /notification-events`, or `MOD-11` emits `msudi.exam.*`. | `401`/`403`; `PRODUCER_AUTH_FAILED` audit logged; zero rows queued. | `Planned` |
| `TS-NTF-003` | Invalid event schema | Event missing required `source_record_ref` or bad RFC 3339 timestamp. | `422` RFC 9457 error; `EVENT_REJECTED` audited. | `Planned` |
| `TS-NTF-004` | Duplicate event | Same `(source_module, idempotency_key)` + identical payload sent twice. | First returns `202`; second returns `200` with identical `event_id`; zero duplicate jobs. | `Planned` |
| `TS-NTF-005` | Idempotency hash mismatch | Same `(source_module, idempotency_key)` resent with altered `context_ref`. | Rejected with `409 ERR_NTF_IDEMPOTENCY_MISMATCH`. | `Planned` |
| `TS-NTF-006` | Recipient authorization & dedup | Overlapping Faculty + Dept audience with 1 invalid `subject_id` and 1 overlapping student. | Overlapping student receives `1` job; invalid ID logged in `recipient_resolution_records`. | `Planned` |
| `TS-NTF-007` | Template variable mismatch & SSTI | Event omits required `ticket_ref` or passes `{{7*7}}<script>`. | Missing var fails closed (`FAILED`); script payload HTML-escaped, never executed. | `Planned` |
| `TS-NTF-008` | Missing language template & UCS-2 SMS | User prefers `gu`; `gu` template missing (falls back to `en`), and second test renders `gu` SMS. | Fallback logs `LANG_FALLBACK_USED` and renders `en`; `gu` SMS detects `UCS-2` segment count accurately. | `Planned` |
| `TS-NTF-009` | Preference suppression & consent withdrawal | User withdraws opt-in consent for `OPTIONAL_INFO` email while a job is `SCHEDULED`. | Pending scheduled job transitions to `CANCELLED`; new optional emails suppressed. | `Planned` |
| `TS-NTF-010` | Mandatory notification policy | User attempts opt-out of `SECURITY_ACCOUNT` or `MANDATORY_INSTITUTIONAL`. | API rejects opt-out (`422`); mandatory notice delivers regardless of optional opt-outs. | `Planned` |
| `TS-NTF-011` | Quiet-hours handling | `OPTIONAL_INFO` event arrives at `23:15 IST` (quiet hours `22:00–07:00`); `CRITICAL` alert arrives at `23:20 IST`. | Optional job `SCHEDULED` for `07:00 IST`; `CRITICAL` job `QUEUED` immediately. | `Planned` |
| `TS-NTF-012` | Queue priority & rate limiting | `1,000` `LOW` announcement jobs queued; `1` `CRITICAL` security job arrives. | `CRITICAL` job dequeues ahead of `LOW` backlog; excessive producer burst returns `429`. | `Planned` |
| `TS-NTF-013` | Provider timeout & circuit breaker | Mock email provider times out `10` consecutive times (`> 10s`). | Jobs transition to `RETRY_PENDING`; `provider_health_records` opens circuit (`OPEN_CIRCUIT`). | `Planned` |
| `TS-NTF-014` | Retry scheduling & TTL expiry | Transient `503` triggers exponential backoff; job reaches `expires_at` before retry 4. | Backoff delays increase with jitter; expired job transitions cleanly to `EXPIRED`. | `Planned` |
| `TS-NTF-015` | Dead-letter processing & replay | Job exhausts `5` attempts → `DEAD_LETTER`; `RL-N03` triggers replay after mock recovery. | `DeadLetterRecord` created; authorized replay requeues and succeeds; audit logged. | `Planned` |
| `TS-NTF-016` | Delivery receipt validation | Signed DLR webhook updates `PROVIDER_ACCEPTED` → `DELIVERED`; forged HMAC sent; stale receipt arrives. | Valid webhook advances to `DELIVERED`; bad HMAC `401`; stale receipt ignored; `READ` remains unset for Email/SMS. | `Planned` |
| `TS-NTF-017` | Invalid device token | Push adapter receives `UNREGISTERED` error for `SYN-DEV-01`. | Token marked `INVALIDATED`, job `FAILED` (no retry), `IN_APP` fallback triggered per policy. | `Planned` |
| `TS-NTF-018` | Announcement authorization & `SoD-NTF-02` | `RL-N07` attempts self-approval; independent `RL-N06` approves & publishes, then cancels. | Self-approval `403`; `RL-N06` publishes cleanly; cancel halts remaining `QUEUED` jobs. | `Planned` |
| `TS-NTF-019` | Unauthorized bulk communication | Department-scoped `RL-N07` attempts targeting `UNIVERSITY` wide or another department. | Rejected with `403 Forbidden`; `ACCESS_DENIED` audited. | `Planned` |
| `TS-NTF-020` | Sensitive-data leakage prevention | Event carries 16-digit card pattern; `RESTRICTED_SENSITIVE` push sent; logs inspected. | Card pattern blocked (`422`); push payload contains generic text only; logs contain zero raw email/phone/tokens. | `Planned` |
| `TS-NTF-021` | Audit completeness & hash chain | Full event → policy → render → delivery → receipt cycle; `RL-N10` runs `verify_chain=true`. | All lifecycle events present in `communication_audit_events`; `chain_valid: true`. | `Planned` |
| `TS-NTF-022` | Cross-module ownership enforcement | Verify `notifications` schema & APIs contain zero admission/exam/fee/ticket business tables or mutation hooks. | Zero duplicated domain tables; producer scope strictly enforced. | `Planned` |

### 27.2 Measurable Acceptance Criteria (`AC-NTF-001`–`AC-NTF-012`)

1. **`AC-NTF-001` (Producer & Policy Gatekeeping):** 100% of unregistered producers, invalid schemas, and unmapped event types are rejected or dead-lettered cleanly.
2. **`AC-NTF-002` (Zero Duplicate Fan-Out):** Repeated retries of the same `(source_module, idempotency_key)` produce zero duplicate `DeliveryJob` rows.
3. **`AC-NTF-003` (Dual-Control Governance):** `SoD-NTF-01` (template) and `SoD-NTF-02` (announcement) self-approval attempts return `403` in 100% of tests.
4. **`AC-NTF-004` (Honest Delivery Semantics):** Zero Email or SMS jobs are ever falsely marked `READ`; `PROVIDER_ACCEPTED` and `DELIVERED` remain strictly distinct.
5. **`AC-NTF-005` (Multilingual & Unicode Fidelity):** English, Gujarati, and Hindi templates render with 100% UTF-8 integrity, deterministic fallback, and accurate `UCS-2` SMS segment counting.
6. **`AC-NTF-006` (Preference & Mandatory Enforcement):** Optional opt-outs and quiet hours work accurately while `MANDATORY_INSTITUTIONAL` and `SECURITY_ACCOUNT` bypass opt-out blocks.
7. **`AC-NTF-007` (Lock-Screen & Sensitive Privacy):** Zero sensitive text, raw marks, welfare details, passwords, or payment credentials appear in push payloads, notification previews, or application logs.
8. **`AC-NTF-008` (Resilient Retry & Circuit Breaker):** Transient provider outages trigger jittered backoff, circuit opening, and clean DLQ capture without blocking ingestion.
9. **`AC-NTF-009` (Bulk Authorization Enforcement):** Out-of-scope department or university-wide broadcast attempts return `403`.
10. **`AC-NTF-010` (Tamper-Evident Audit):** Hash-chain verification passes across all lifecycle mutations; `RL-N10` has zero write privileges.
11. **`AC-NTF-011` (Module Ownership Purity):** Zero duplicated business master tables from `MOD-01`–`MOD-12` exist inside `notifications` schema.
12. **`AC-NTF-012` (Repository Validation):** `project_validator.py --strict-clean` and all repository unit tests pass with `0` errors and `0` warnings.

## 28. Deployment and Operational Considerations

1. **Modular Monolith Integration:** Packaged as `modules/notifications` within the MSU DI FastAPI service with dedicated `notifications` PostgreSQL schema and SQLite local dev parity.
2. **Worker Topology:** Four lightweight, horizontally scalable workers: `outbox_orchestrator_worker`, `channel_dispatch_worker` (per-channel pools), `scheduler_digest_worker`, and `metrics_retention_worker`.
3. **Phased Implementation Roadmap:**
   - **Phase 1:** Core schema, `EventProducer`, `EventSchemaVersion`, `IdempotencyRecord`, `TransactionalOutboxRecord`, and `IN_APP` adapter.
   - **Phase 2:** `NotificationPolicy`, versioned multilingual `NotificationTemplate` with `SoD-NTF-01`, `NotificationPreference`, and `SANDBOX_MOCK` Email/SMS adapters.
   - **Phase 3:** Priority queues, quiet hours, retry/backoff, circuit breakers, signed receipt webhooks, `PUSH` adapter, and `DeadLetterRecord` replay.
   - **Phase 4:** Dual-control `CommunicationAnnouncement`, chunked bulk fan-out, `MOD-18` metric snapshots, and production vault-backed provider adapters.

## 29. Risks and Mitigations

| Risk ID | Risk Description | Likelihood | Impact | Mitigation Strategy |
| :--- | :--- | :---: | :---: | :--- |
| `RSK-NTF-01` | **Unauthorized Mass Broadcast / Spam:** Compromised account triggers university-wide announcement. | Medium | Critical | `SoD-NTF-02` dual approval, `MOD-08`/`MOD-17` scope checks, producer rate caps, instant cancellation (`WF-NTF-23`). |
| `RSK-NTF-02` | **Sensitive Data Leakage on Lock Screens / SMS:** Exam marks, welfare info, or ticket bodies exposed in plaintext alerts. | High | Critical | `RESTRICTED_SENSITIVE` safe-preview policy, secret-pattern ingestion guard (`FR-NTF-007`), lock-screen generic push rule (`FR-NTF-061`). |
| `RSK-NTF-03` | **Template Injection (SSTI) / Phishing Links:** Malicious variable or template introduces scripts or external phishing URLs. | Medium | High | Logic-less sandboxed renderer (`FR-NTF-040`), HTML/URL escaping, strict institutional HTTPS domain allowlist (`FR-NTF-088`). |
| `RSK-NTF-04` | **Bulk Announcement Starving Urgent Alerts:** 50,000-student notice delays `CRITICAL` OTP or exam-emergency alerts. | High | High | Strict priority dequeuing (`CRITICAL` > `HIGH` > `NORMAL` > `LOW`), chunked announcement fan-out (`500`/chunk), isolated channel worker pools. |
| `RSK-NTF-05` | **External Provider Outage & Retry Storms:** SMS/Email gateway downtime causes synchronized retry flood. | High | Medium | Sliding-window circuit breakers (`provider_health_records`), exponential backoff with full jitter, DLQ isolation, automatic `IN_APP` fallback. |
| `RSK-NTF-06` | **TRAI DLT SMS Rejection in India:** Unregistered SMS template or Unicode truncation causes telecom carrier blocks. | Medium | High | Built-in `external_dlt_template_id`, `sender_header_code`, and `UCS-2` segment preview validation (`FR-NTF-044`, `FR-NTF-045`, `SRC-NTF-003`). |

## 30. Open Questions

| ORQ ID | Institutional Open Question | Affected Requirements | Interim Prototype Design Default (`E4`) |
| :--- | :--- | :--- | :--- |
| `ORQ-NTF-001` | Which institutional email relay, Indian DLT SMS gateway, and mobile push services will MSUB officially procure and authorize? | `ASM-NTF-01`, Section 14 | Provider-agnostic adapter contracts with `SANDBOX_MOCK` default. |
| `ORQ-NTF-002` | What official TRAI DLT Entity ID and sender headers will be registered for university SMS communications (`SRC-NTF-003`)? | `FR-NTF-045`, `FR-NTF-057` | Configurable `external_dlt_template_id` & `sender_header_code` fields. |
| `ORQ-NTF-003` | Which university authorities hold approval rights (`RL-N06`) for university-wide vs. faculty-wide vs. department-wide announcements? | `FR-NTF-079`, `FR-NTF-080` | Configurable `MOD-08`/`MOD-17` scope bindings with `SoD-NTF-02`. |
| `ORQ-NTF-004` | Which exact notification categories will institutional governance classify as `MANDATORY_INSTITUTIONAL` (non-opt-out)? | `FR-NTF-048`, `FR-NTF-049` | Policy-driven `is_mandatory` flag; proposed defaults for exam, fee legal, and security notices. |
| `ORQ-NTF-005` | What are the institutionally approved default quiet-hour windows and timezone rules? | `FR-NTF-050` | Configurable per user; proposed default `22:00–07:00 Asia/Kolkata` (`CRITICAL` exempt). |
| `ORQ-NTF-006` | Will WhatsApp Business API or another messaging platform be formally approved as a future channel adapter? | Section 14.1, `FR-NTF-065` | Deferred behind pluggable `ChannelAdapter` interface requiring explicit opt-in consent. |
| `ORQ-NTF-007` | Who reviews and approves Gujarati and Hindi message template translations (`RL-N05`) for official institutional accuracy? | `FR-NTF-039` | `RL-N05` (Template Approver) with `SoD-NTF-01`. |
| `ORQ-NTF-008` | What retention durations are mandated for delivery attempts, in-app notifications, consent records, and communication audit logs? | `FR-NTF-093` | Proposed defaults: `1` yr in-app, `2` yrs attempts, `7` yrs consent & WORM audit. |
| `ORQ-NTF-009` | What exact institutional consent wording and purpose versions are required under DPDP Act 2023 (`SRC-NTF-005`) for optional SMS/promotional alerts? | `FR-NTF-051` | Versioned `purpose_version` field in `notification_consent_records` pending legal counsel text. |
| `ORQ-NTF-010` | Should `MOD-13` support SMS fallback for hard-bounced mandatory emails automatically, or alert `MOD-01` for contact re-verification first? | `FR-NTF-031`, `FR-NTF-056` | Configurable per-policy fallback + `MOD-01` contact-status flag. |
| `ORQ-NTF-011` | What per-student daily/hourly anti-fatigue caps should govern non-mandatory notifications before digest bundling activates? | `FR-NTF-034` | Configurable policy threshold; `IMMEDIATE` default in Phase 1, digest optional. |
| `ORQ-NTF-012` | At what event volume threshold should the transactional outbox dispatcher switch from DB polling to a dedicated message broker (e.g., RabbitMQ/Kafka)? | Section 7.3 | DB-backed outbox for prototype & initial deployment; broker seam preserved for `> 500` events/sec sustained. |

## 31. Research Evidence Register

| Source ID | Title / Issuing Organization | URL | Evidence Class | Access Date | How Used in MOD-13 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `SRC-NTF-001` | **CloudEvents Specification v1.0 / v1.0.2** (Cloud Native Computing Foundation — CNCF Graduated) | `https://github.com/cloudevents/spec/blob/main/cloudevents/spec.md` | `E1` | `2027-01-01` | Grounded canonical event envelope (`id`, `source`, `specversion`, `type`, RFC 3339 timestamps, `source + id` uniqueness) in Section 8. |
| `SRC-NTF-002` | **RFC 9457 — Problem Details for HTTP APIs** (IETF, July 2023) | `https://datatracker.ietf.org/doc/rfc9457/` | `E1` | `2027-01-01` | Grounded standardized machine-readable HTTP error contracts across all 46 REST endpoints (Section 26). |
| `SRC-NTF-003` | **Telecom Commercial Communications Customer Preference Regulations, 2018 (TCCCPR 2018)** (TRAI, Government of India) | `https://www.trai.gov.in/sites/default/files/2024-09/RegulationUcc19072018.pdf` | `E1` | `2027-01-01` | Grounded registered SMS sender headers, DLT template metadata (`external_dlt_template_id`), and consent/preference architecture for Indian SMS delivery. |
| `SRC-NTF-004` | **OWASP Cross Site Scripting Prevention Cheat Sheet** (OWASP Foundation) | `https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html` | `E1` | `2027-01-01` | Grounded context-aware HTML escaping, safe URL/href encoding, and injection defense in email/in-app template rendering (`FR-NTF-040`–`041`, `FR-NTF-088`). |
| `SRC-NTF-005` | **Digital Personal Data Protection Act, 2023** (MeitY, Government of India) | `https://www.meity.gov.in/static/uploads/2024/06/2bf1f0e9f04e6fb4f8fef35e82c42aa5.pdf` | `E1` | `2027-01-01` | Grounded purpose-versioned opt-in consent (`NotificationConsentRecord`), data minimization, and privacy-aware log redaction. |
| `SRC-NTF-006` | **Help Centre — The Maharaja Sayajirao University of Baroda** | `https://msubaroda.ac.in/helpcentre` | `E1` | `2027-01-01` | Verified public institutional contact channels (`info@msubaroda.ac.in`, `0265-2795555`); confirmed absence of publicly disclosed messaging vendor contracts (`E3`). |
| `SRC-NTF-007` | **MSU DI Repository — Foundation `v1.0.0` & Modules `MOD-02`–`MOD-12`** (Divyesh Bambhaniya) | `https://github.com/dhundhwana-arch/MSUDI` | `E4` | `2027-01-01` | Authoritative ecosystem baseline for upstream `MOD-13` event contracts (`FR-ADMIT-047`, `FR-ACAD-061`–`064`, `FR-EXAM-072`–`075`, `FR-HLP-084`–`085`). |

## 32. Traceability Matrix

| Functional Domain | Requirement IDs | Primary Entities | API Endpoints | Workflows | Test Scenarios |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Event Ingestion & Validation** | `FR-NTF-001`–`FR-NTF-012` | `NotificationEvent`, `IdempotencyRecord`, `TransactionalOutboxRecord` | `#1`, `#2`, `#6`–`#9` | `WF-NTF-01`–`04` | `TS-NTF-001`, `003`, `004`, `005` |
| **Event Producer Management** | `FR-NTF-013`–`FR-NTF-018` | `EventProducer`, `EventSchemaVersion` | `#3`–`#7` | `WF-NTF-02` | `TS-NTF-002`, `012`, `022` |
| **Recipient Resolution** | `FR-NTF-019`–`FR-NTF-026` | `NotificationRecipientReference`, `RecipientResolutionRecord` | `#29` | `WF-NTF-06` | `TS-NTF-006`, `019` |
| **Notification Policy Engine** | `FR-NTF-027`–`FR-NTF-036` | `NotificationPolicy`, `RetryPolicy`, `NotificationDigest` | `#10`–`#12` | `WF-NTF-05`, `25` | `TS-NTF-001`, `010`, `020` |
| **Template Management** | `FR-NTF-037`–`FR-NTF-046` | `NotificationTemplate`, `NotificationTemplateVersion`, `TemplateApproval`, `TemplateVariableDefinition`, `LanguageConfiguration` | `#13`–`#20` | `WF-NTF-08`–`10` | `TS-NTF-007`, `008` |
| **Preferences & Consent** | `FR-NTF-047`–`FR-NTF-054` | `NotificationPreference`, `NotificationConsentRecord` | `#21`–`#23` | `WF-NTF-07`, `24` | `TS-NTF-009`, `010`, `011` |
| **Channel Adapters** | `FR-NTF-055`–`FR-NTF-066` | `ChannelConfiguration`, `ProviderConfigurationReference`, `InAppNotification`, `DeviceTokenReference`, `ProviderHealthRecord` | `#24`–`#28`, `#30`–`#32`, `#36` | `WF-NTF-13`–`16`, `20` | `TS-NTF-013`, `016`, `017`, `020` |
| **Delivery Orchestration & DLQ** | `FR-NTF-067`–`FR-NTF-076` | `DeliveryJob`, `DeliveryAttempt`, `DeliveryStatusHistory`, `DeliveryReceipt`, `DeadLetterRecord` | `#33`–`#38` | `WF-NTF-11`, `12`, `17`–`19` | `TS-NTF-012`–`016` |
| **Announcement Management** | `FR-NTF-077`–`FR-NTF-084` | `CommunicationAnnouncement`, `AnnouncementAudience`, `AnnouncementApproval`, `AnnouncementPublication` | `#39`–`#44` | `WF-NTF-21`–`23` | `TS-NTF-018`, `019` |
| **Security, Privacy, Audit & Analytics** | `FR-NTF-085`–`FR-NTF-104` | `CommunicationAuditEvent`, `DeliveryMetricSnapshot` | `#45`, `#46` | `WF-NTF-25`, `26` | `TS-NTF-020`, `021`, `022` |

## 33. Future Enhancements

1. **Approved Messaging-Platform Adapters:** Plug-in support for institutionally approved messaging platforms (e.g., WhatsApp Business API) gated by explicit user opt-in consent and vault credentials.
2. **Dedicated Message Broker Seam:** Optional outbox-to-Kafka/RabbitMQ bridge when sustained campus notification throughput exceeds modular-monolith DB polling capacity (`ORQ-NTF-012`).
3. **AI-Assisted Multilingual Template Drafting (`SUB-AI-01`):** Advisory Gujarati/Hindi translation drafting for `RL-N04` editors while preserving strict human approval (`SoD-NTF-01`).
4. **Adaptive Send-Time Optimization:** Delivering non-urgent digest summaries during peak student portal engagement windows while strictly respecting quiet hours.
5. **Emergency Campus Broadcast Mode:** Dedicated `CRITICAL` multi-channel campus safety broadcast workflow coordinated with `MOD-10` and `MOD-19`.

## 34. Glossary

| Term | Definition |
| :--- | :--- |
| **At-Least-Once Delivery** | Distributed systems guarantee ensuring an accepted event is processed one or more times without silent loss, paired with idempotency to minimize duplicates. |
| **Channel Adapter** | Provider-independent interface translating canonical rendered messages into channel-specific protocols (`EMAIL`, `SMS`, `IN_APP`, `PUSH`). |
| **Circuit Breaker** | Resilience pattern that temporarily halts calls to a failing external provider (`OPEN_CIRCUIT`) to prevent cascading timeouts and retry storms. |
| **CloudEvents** | CNCF vendor-neutral specification (`v1.0.2`) for describing event metadata in a standardized JSON envelope (`SRC-NTF-001`). |
| **Dead-Letter Queue (DLQ)** | Quarantine store (`dead_letter_records`) capturing events or jobs that exhausted retries or failed policy routing for authorized operational review and replay. |
| **DLT (Distributed Ledger Technology)** | Indian telecom regulatory registry mandated by TRAI TCCCPR 2018 (`SRC-NTF-003`) for SMS sender headers and pre-approved message templates. |
| **DLR / DSN** | Delivery Receipt (SMS) / Delivery Status Notification (Email) asynchronous callback confirming downstream delivery or bounce. |
| **MOD-13** | MSU DI Module 13 — Notifications & Communication Management. |
| **Provider Accepted** | Delivery state indicating an external gateway accepted a message for transmission — explicitly distinct from confirmed human receipt (`DELIVERED`) or reading (`READ`). |
| **Quiet Hours** | User-configured local time window during which non-mandatory, non-exempt notifications are deferred to `SCHEDULED`. |
| **Transactional Outbox** | Database table (`transactional_outbox_records`) written in the same ACID transaction as event ingestion to guarantee reliable asynchronous dispatch. |
| **UCS-2** | 16-bit Unicode SMS encoding required for Gujarati and Hindi scripts (`70` characters per single SMS segment, `67` per concatenated segment). |

> **Phase 02 Harmonization Note (`MSU-DI-AUDIT-001`, 2027-01-01):** Applied approved P0 corrections (COR-03: `/api/v1/notifications/announcements` -> `/api/v1/notifications/announcements` (7 occurrences); COR-03: `/api/v1/notifications/channels` -> `/api/v1/notifications/channels` (6 occurrences); COR-03: `/api/v1/notifications/events` -> `/api/v1/notifications/events` (11 occurrences); COR-03: `/api/v1/notifications/templates` -> `/api/v1/notifications/templates` (9 occurrences); COR-04: Realigned `2` AI Assistant references from `MOD-20` -> `SUB-AI-01`) without altering unrelated functional requirements.
