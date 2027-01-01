# Data Classification Policy — MSU DI

All data processed by future MSU DI modules is classified into four sensitivity tiers. Classification governs encryption, access control, logging, backup handling, and AI/RAG eligibility.

## 1. Classification Tiers

| Tier | Label | Examples | Encryption in Transit | Encryption at Rest | AI / RAG Indexing Allowed? |
|---|---|---|---|---|---|
| **Tier 1** | **Public** | University notices, public academic calendar, course catalog, public admission brochures | TLS 1.3 | Standard storage encryption | Yes (Primary RAG Corpus) |
| **Tier 2** | **Internal** | Departmental timetables, faculty directories (official work contact), non-sensitive circulars, anonymized aggregate statistics | TLS 1.3 | Full-disk / volume encryption | Only with RBAC filter |
| **Tier 3** | **Confidential** | Student enrollment records, attendance logs, fee payment histories, library circulation, hostel room allotments, exam schedules prior to release | TLS 1.3 | Volume encryption + strict RBAC/ABAC | **No** |
| **Tier 4** | **Restricted (High-Sensitivity)** | Password hashes, MFA secrets, session tokens, unreleased exam question papers/answer keys, student grievance details, counseling/medical welfare notes, government ID numbers, financial bank/payment tokens | TLS 1.3 | Volume encryption + Application-level AES-256-GCM field encryption | **Strictly Prohibited** |

## 2. Handling & Logging Rules

1. **Zero Secret or Tier-4 Logging:** Application logs, crash traces, and monitoring metrics must automatically scrub tokens, passwords, MFA seeds, and Tier-3/Tier-4 personal identifiers.
2. **Download & Export Controls:** Exporting Tier-3 datasets (e.g., marksheets or fee reports) requires explicit role authorization, generates a mandatory audit log entry, and applies watermarking/metadata tags where appropriate.
3. **Environment Segregation:** Tier-3 and Tier-4 real institutional data may never enter development or staging environments; non-production environments use Tier-1 public data or synthetic fixtures only.
