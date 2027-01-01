# Monitoring & Observability Strategy — MSU DI

> **Status:** Planned (Phases 6 & 12).

## 1. Three Pillars of Observability

1. **Structured Logging:** All backend services emit JSON logs to `stdout` containing `timestamp_utc`, `level`, `service`, `correlation_id`, `route`, `status_code`, and `duration_ms`. Mandatory middleware strips PII, cookies, passwords, and JWTs.
2. **Metrics (Prometheus-Compatible):**
   - *RED Metrics (API):* Request Rate, Error Rate (4xx/5xx), Duration (P50/P95/P99 latency).
   - *USE Metrics (Infra/DB):* CPU, RAM, Disk I/O, PostgreSQL active connections, slow query count, replication lag.
   - *Security Metrics:* Failed logins per minute, MFA failures, HTTP 403 denials, rate-limit triggers.
3. **Distributed Tracing (OpenTelemetry):** End-to-end `trace_id` / `correlation_id` propagation from reverse proxy through FastAPI to PostgreSQL and isolated AI/notification workers.

## 2. Health & Readiness Endpoints (Planned)

- `GET /health/live`: Lightweight process liveness check (no external calls).
- `GET /health/ready`: Verifies PostgreSQL connectivity and critical configuration readiness; returns HTTP `503` if degraded so load balancers drain traffic cleanly.

## 3. Alerting Priorities

- **Page / Critical Alert:** API 5xx error rate `> 2%` for 5 minutes; primary DB unreachable; backup job failed; audit-log hash chain anomaly; sustained auth brute-force spike.
- **Warning Alert:** Disk usage `> 75%`; P95 latency `> 300 ms` sustained; notification dead-letter queue growing.
