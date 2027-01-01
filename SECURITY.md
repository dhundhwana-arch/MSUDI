# Security Policy — MSU DI

## 1. Scope & Institutional Boundary Notice

**MSU DI** is an independent research, planning, and prototype software engineering project owned by **Divyesh Bambhaniya**.

- This security policy applies **exclusively** to the code, schemas, documentation, and prototype artifacts inside this repository.
- **DO NOT** perform security testing, scanning, or reconnaissance against any live websites, portals, networks, or systems belonging to The Maharaja Sayajirao University of Baroda.
- This repository contains **zero** real student, faculty, or administrative data.

## 2. Supported Versions

| Version | Status | Security Maintenance |
|---|---|---|
| `1.0.0` | Foundation Release (Docs, Schema, Validator) | Active |
| `< 1.0.0` | Not applicable | Unsupported |

## 3. Reporting a Vulnerability

If you discover a security flaw in the MSU DI architecture, threat model, repository tooling, or future prototype code:

1. **Do not** disclose exploitable details in public issues before triage.
2. Prepare a concise report containing:
   - Affected file path, component, or requirement/ADR ID.
   - Reproduction steps or architectural attack scenario.
   - Potential impact and recommended mitigation.
3. Submit the report privately to the project owner (**Divyesh Bambhaniya**) through the repository's private security advisory channel (GitHub Security Advisories) once hosted on GitHub.

### Target Triage Timelines (Best-Effort Independent Project)

- **Acknowledgment:** Within 5 business days.
- **Initial Assessment:** Within 10 business days.
- **Remediation / Advisory Update:** Prioritized by severity (`SEV-1` Critical to `SEV-4` Low) as defined in [Incident Response Plan](docs/05_SECURITY/INCIDENT_RESPONSE_PLAN.md).

## 4. Prohibited Repository Content

Contributors must never commit:

- API keys, tokens, passwords, private certificates, or `.env` files.
- Real personal identifiable information (PII) of any individual.
- Proprietary or internal institutional documents obtained without authorization.

## 5. Related Security Documentation

- [Security Architecture](docs/05_SECURITY/SECURITY_ARCHITECTURE.md)
- [Threat Model (STRIDE)](docs/05_SECURITY/THREAT_MODEL.md)
- [Access Control Policy](docs/05_SECURITY/ACCESS_CONTROL_POLICY.md)
- [Privacy Policy Design](docs/05_SECURITY/PRIVACY_POLICY_DESIGN.md)
- [Incident Response Plan](docs/05_SECURITY/INCIDENT_RESPONSE_PLAN.md)
