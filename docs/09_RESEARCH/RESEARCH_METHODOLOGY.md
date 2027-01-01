# Research Methodology — MSU DI

## 1. Research Positioning

MSU DI is conducted as an **independent applied software engineering and systems architecture research project**. Its methodology combines enterprise systems analysis, open-source higher-education architecture benchmarking, and iterative synthetic prototyping.

## 2. Permitted Research Sources

1. **Publicly Available Standards & Specifications:** ISO/IEC/IEEE 29148 (SRS), OWASP ASVS / API Security Top 10, NIST SP 800-61 (Incident Response), WCAG 2.1 Level AA, RFC 9457 (Problem Details), RFC 6238 (TOTP), and India's DPDP Act, 2023.
2. **Open-Source Higher-Education & ERP Reference Architectures:** Public architectural patterns for modular monoliths, double-entry financial ledgers, role-based academic workflows, and retrieval-augmented generation.
3. **Publicly Published Institutional Information Only:** High-level public understanding of multidisciplinary Indian public university workflows (faculties, departments, semesters, examinations, hostels, libraries).

## 3. Strictly Prohibited Research Practices

- Zero scraping, probing, credential testing, or unauthorized access to internal systems of The Maharaja Sayajirao University of Baroda.
- Zero collection or processing of real student, faculty, or staff personal data.
- Zero presentation of speculative institutional metrics or unverified internal policies as confirmed facts.

## 4. Iterative Validation Loop

Every architectural hypothesis follows a four-step engineering cycle:

1. **Specify:** Document requirement (`FR-*`/`NFR-*`) and ADR rationale.
2. **Prototype (Synthetic):** Build minimal, real, working code against synthetic fixtures.
3. **Verify:** Execute automated unit, contract, and security tests and record actual outputs.
4. **Audit & Refine:** Log limitations in [Open Questions](OPEN_QUESTIONS.md) and update the threat model.
