# Data Governance Framework — MSU DI

## 1. Data Stewardship Model

Every logical database schema has an assigned **Domain Data Steward** (modeled in governance for future institutional deployment):

- **Academic & Curriculum Data:** Academic Registrar / Dean of Faculty
- **Examination & Transcript Data:** Controller of Examinations
- **Financial Ledger Data:** Chief Accounts / Finance Officer
- **Identity & Audit Data:** Chief Information Security Officer (CISO) / System Admin
- **Prototype Repository Stewardship (Current):** Divyesh Bambhaniya (strictly synthetic data)

## 2. Alignment with Data Protection Principles

While formal legal compliance requires institutional legal counsel prior to any live deployment, MSU DI is architected around the core principles of India's **Digital Personal Data Protection (DPDP) Act, 2023**:

1. **Lawful Purpose & Notice:** Every personal data field collected must map to a documented institutional purpose (admission, academic record, statutory reporting).
2. **Data Minimization:** Collect only attributes required for the stated workflow; avoid storing raw government IDs when verified status flags suffice.
3. **Accuracy & Correction:** Provide audited self-service and administrative correction workflows for student/faculty profile attributes.
4. **Retention & Archival Boundaries:**
   - Permanent / Statutory Retention (future institutional policy): Degree transcripts, academic conferral records, financial audit ledgers.
   - Time-Bound Retention: Unsuccessful admission applications, temporary OTP/session logs, expired grievance attachments — subject to automated purge schedules once statutory retention expires.
5. **Accountability:** Every access to Tier-3/Tier-4 data is traceable via immutable audit trails.

## 3. Synthetic Data Lifecycle Governance

During independent prototype phases:

- Synthetic datasets are versioned separately from production migration scripts.
- All synthetic emails use `.example` or `.invalid` TLDs; synthetic phone numbers use reserved non-routable test ranges.
- Any contributor accidentally committing real personal data must trigger immediate repository history scrubbing and incident notification per [SECURITY.md](../../SECURITY.md).
