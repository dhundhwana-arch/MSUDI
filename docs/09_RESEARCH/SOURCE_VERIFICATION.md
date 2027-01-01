# Source Verification Policy — MSU DI

## 1. Evidence Classification Tiers

To enforce the **No False Claims** principle across all documentation and future AI/RAG datasets, every external fact or requirement basis is classified into one of four tiers:

| Tier | Description | Usage Rule in MSU DI |
|---|---|---|
| **Tier A — Verified Standard / Law** | Published technical RFCs, ISO/OWASP/NIST/WCAG standards, official statutory texts | Permitted directly as engineering and compliance references |
| **Tier B — Verified Public Institutional Source** | Official publicly accessible university circulars, ordinances, or prospectuses verified with publication date and URL | Permitted when accurately cited and dated; never modified |
| **Tier C — Synthetic Engineering Model** | Representative university entities, workflows, or synthetic test records designed for prototype engineering | Permitted **only** when explicitly labeled as synthetic/modeled |
| **Tier D — Unverified / Rumor / Internal Leak** | Unverified claims, private screenshots, or unauthorized internal records | **Strictly Prohibited** |

## 2. Verification Audit Log (Version 1.0.0)

- **Institutional Statistics:** Version `1.0.0` intentionally omits unverified student counts, faculty headcounts, fee figures, or internal organizational quotas to avoid publishing stale or unverified institutional claims.
- **Performance Benchmarks:** Version `1.0.0` contains **zero** fabricated performance benchmarks; all latency (`<= 300 ms`) and availability (`99.5%`) figures in `NON_FUNCTIONAL_REQUIREMENTS.md` are explicitly labeled as `Planned` design targets.
- **Tooling & Test Evidence:** Only actual executed results from `tools/project_validator.py` and `tests/test_project_validator.py` are reported as verified.
