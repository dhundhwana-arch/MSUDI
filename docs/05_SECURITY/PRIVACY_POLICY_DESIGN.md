# Privacy Policy Design (Privacy by Design) — MSU DI

> **Legal Notice:** This document defines technical Privacy-by-Design engineering controls. Any future live institutional deployment requires formal legal review and approval of a published Privacy Notice by the university's legal counsel.

## 1. Seven Privacy-by-Design Engineering Controls

1. **Proactive, Not Reactive:** Privacy boundaries (data classification, PII redaction, RAG exclusion) are designed in Phase 1 before application code exists.
2. **Privacy as the Default Setting:** Student profiles, grievances, and welfare records default to private-to-owner; analytics default to aggregated/anonymized views.
3. **Privacy Embedded into Design:** Schema-level separation between operational PII tables and non-PII public/analytical views.
4. **Full Functionality (Positive-Sum):** Strong privacy controls coexist with fast self-service workflows via scoped tokens and pseudonymous internal UUIDs.
5. **End-to-End Lifecycle Protection:** Encrypted collection, minimal storage, purpose-tagged retention, and verifiable cryptographic erasure where legally permitted.
6. **Visibility & Transparency:** Users can inspect what personal attributes are stored and view their consent/request history.
7. **Respect for User Privacy:** Zero third-party advertising trackers, zero behavioral monetization, and multilingual (English, Gujarati, Hindi) privacy notices in future portals.

## 2. AI & Analytics Privacy Guardrails

- **No Raw PII in AI/RAG:** Student names, roll numbers, contact details, marksheets, and grievance texts are strictly excluded from vector embeddings and external LLM prompts.
- **K-Anonymity Threshold for Analytics:** Institutional analytics dashboards must suppress small-cohort breakdowns (e.g., cohort size `< 5`) where individuals could be re-identified.
- **Log Scrubbing:** Structured logging middleware masks emails, phone numbers, authorization headers, and cookies before writing to stdout or log aggregators.
