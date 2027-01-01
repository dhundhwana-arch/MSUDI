# Incident Response Plan — MSU DI

Aligned with **NIST SP 800-61** lifecycle principles, tailored for independent prototype stewardship now and structured for future institutional IT handoff.

## 1. Severity Classification

| Severity | Definition | Examples | Target Initial Response (Future Production) |
|---|---|---|---|
| **SEV-1 (Critical)** | Confirmed compromise of Tier-4 secrets/credentials, unauthorized grade/ledger tampering, or active PII breach | Compromised Exam Controller account; SQL injection exploit; leaked database backup | Immediate (`<= 30 minutes`) |
| **SEV-2 (High)** | Exploitable high-severity vulnerability without confirmed breach, or prolonged core portal outage | Broken RBAC boundary discovered; exam portal unavailable during active window | `<= 2 hours` |
| **SEV-3 (Medium)** | Localized service degradation, non-critical security misconfiguration, or repeated brute-force probes | Notification worker backlog; AI/RAG service timeout | `<= 24 hours` |
| **SEV-4 (Low)** | Minor documentation/security hardening findings or low-impact bugs | Missing non-critical HTTP header in staging | Next planned sprint |

## 2. Response Phases

1. **Preparation:** Maintain up-to-date asset inventory, contact roster, immutable audit logging, and verified offline backups.
2. **Detection & Analysis:** Correlate alerts (failed-login bursts, audit-chain mismatch, unexpected privilege changes), assign severity, and open an incident log with UTC timestamps.
3. **Containment:**
   - *Short-term:* Revoke compromised refresh-token families, disable affected accounts, block malicious IPs at reverse proxy, or place affected module into read-only maintenance mode.
   - *Evidence Preservation:* Snapshot affected logs and audit tables prior to remediation.
4. **Eradication & Recovery:** Patch root cause, rotate all potentially exposed keys/secrets, verify database/audit integrity, restore from clean backup if tampering occurred, and monitor closely after re-enabling traffic.
5. **Post-Incident Activity:** Publish a blameless post-mortem within 5 business days documenting root cause, timeline, impact, corrective actions, and updates to [Threat Model](THREAT_MODEL.md) and automated regression tests.
