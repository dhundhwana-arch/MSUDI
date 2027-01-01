# Threat Model (STRIDE Methodology) — MSU DI

> **Security Disclaimer:** No complex software system can be guaranteed 100% secure. This threat model identifies foreseeable architectural threats, prioritizes mitigations, and documents residual risks so independent reviewers can verify security posture honestly.

## 1. Critical Assets

| Asset ID | Asset Description | Classification | Primary Security Priority |
|---|---|---|---|
| `AST-01` | Examination Question Papers, Raw Marks & Final Results | Tier 4 / Tier 3 | Integrity & Confidentiality |
| `AST-02` | Student & Faculty Personal Identity Records | Tier 3 / Tier 4 | Confidentiality & Privacy |
| `AST-03` | Financial Fee Ledgers & Payment Reconciliation Records | Tier 3 / Tier 4 | Integrity & Non-Repudiation |
| `AST-04` | Authentication Credentials, MFA Seeds & Session Tokens | Tier 4 | Confidentiality |
| `AST-05` | Append-Only Security Audit Logs | Tier 3 | Integrity & Availability |
| `AST-06` | Admission Merit Lists & Seat Allocations | Tier 3 | Integrity & Fairness |
| `AST-07` | AI/RAG Document Index & Inference Pipeline | Tier 1 / Tier 2 | Integrity (Anti-Poisoning / Anti-Leakage) |

## 2. Threat Actors

1. **External Unauthenticated Attacker:** Opportunistic or targeted adversaries attempting credential stuffing, SQL injection, DDoS during exam results, or public-portal defacement.
2. **Malicious Authenticated Student / User:** Attempting horizontal privilege escalation (IDOR) to view peer records or vertical escalation to alter grades/fees.
3. **Compromised or Rogue Insider (Staff/Admin):** Attempting unauthorized grade tampering, fraudulent fee waivers, or silent audit-log erasure.
4. **Prompt-Injection Adversary (AI Subsystem):** Attempting to manipulate the multilingual RAG assistant into leaking unauthorized data or fabricating university rules.
5. **Supply-Chain / Dependency Attacker:** Compromising third-party Python/npm packages.

## 3. Entry Points & Trust Boundaries

- Public HTTPS API endpoints (`/api/v1/auth/*`, `/api/v1/public/*`, `/api/v1/admissions/*`) — crosses `TB-1`.
- Authenticated portal API endpoints (`/api/v1/students/*`, `/api/v1/exam/*`, `/api/v1/finance/*`) — crosses `TB-1` & `TB-2`.
- File upload endpoints (synthetic admission documents, circulars) — crosses `TB-1` & `TB-2`.
- AI/RAG query and document ingestion pipeline — crosses `TB-4`.
- External payment/SMS webhooks (future authorized phase) — crosses `TB-5`.

## 4. STRIDE Threat Analysis Matrix

| ID | STRIDE Category | Threat Scenario | Target Asset | Impact | Planned Mitigation | Residual Risk |
|---|---|---|---|---|---|---|
| `THR-01` | **Spoofing** | Attacker uses stolen credentials or brute-force to impersonate an Exam Officer or Faculty member | `AST-01`, `AST-04` | Critical | Argon2id hashing, login rate limiting, mandatory TOTP/WebAuthn MFA for privileged roles, refresh-token reuse detection | Phishing of TOTP codes (mitigated further by favoring WebAuthn passkeys) |
| `THR-02` | **Tampering** | Insider or compromised account alters finalized examination marks or deletes fee ledger rows | `AST-01`, `AST-03` | Critical | 3-stage Separation of Duties (`FR-EXAM-002`), cryptographic result freeze hash, append-only DB ledger (no `UPDATE`/`DELETE`), hash-chained audit logs | Collusion among multiple privileged insiders (requires institutional governance oversight) |
| `THR-03` | **Repudiation** | Privileged user denies approving a fee refund, grade override, or merit-list change | `AST-01`, `AST-03`, `AST-06` | High | Immutable, hash-chained `audit.security_events` capturing actor UUID, MFA state, UTC timestamp, and before/after diffs | Clock-skew or log-shipping lag (mitigated via NTP sync and synchronous audit commit in same DB transaction) |
| `THR-04` | **Information Disclosure** | IDOR vulnerability allows a student to query another student's profile, marks, or welfare grievance; or AI/RAG leaks Tier-3/Tier-4 PII | `AST-02`, `AST-07` | Critical | Strict server-side ownership/scope ABAC checks on every query, UUID primary keys, AES-256-GCM field encryption for Tier-4 welfare data, strict exclusion of PII tables from RAG vector index | Logic bugs in newly added endpoints (mitigated by mandatory negative authorization tests in CI) |
| `THR-05` | **Denial of Service** | Massive traffic spike or automated flood during exam result publication or admission deadline overwhelms FastAPI/PostgreSQL | `AST-01`, `AST-06` | High | Reverse-proxy rate limiting, bounded pagination, read caching/static edge delivery for published results, PgBouncer connection pooling, per-user AI rate quotas | Sophisticated volumetric DDoS requires upstream CDN/WAF infrastructure in production |
| `THR-06` | **Elevation of Privilege** | Compromised `ROLE_SYS_ADMIN` or software flaw grants unrestricted grade/ledger modification or arbitrary code execution via dependency/upload | `AST-01`, `AST-03`, `AST-05` | Critical | Least-privilege DB roles, strict file-upload MIME/size validation & isolated object storage, pinned dependencies + `pip-audit` + `bandit` CI scans, read-only audit logs even for admins | Zero-day vulnerability in upstream runtime/framework (requires rapid patching cadence per Maintenance Plan) |
| `THR-07` | **Tampering / Info Disclosure (AI)** | Indirect prompt injection embedded in an uploaded circular tricks the RAG assistant into giving false exam dates or instructions | `AST-07` | Medium | Curated/approved-only ingestion workflow (`ROLE_ADMIN` signed circulars), strict system prompt isolation, mandatory verbatim source citations, no autonomous tool/write execution by RAG | Subtle factual misinterpretation by LLM (mitigated by UI disclaimer and mandatory link to original official circular) |

## 5. Threat Model Maintenance

This threat model must be reviewed and updated whenever:

- A new domain module or external adapter is introduced.
- Authentication, session, or RBAC logic changes.
- A security incident or penetration test uncovers a new attack vector.
