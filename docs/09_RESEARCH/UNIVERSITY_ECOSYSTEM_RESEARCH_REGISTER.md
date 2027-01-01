# University Ecosystem Research & Reverse Engineering Analysis — Master Research Register

| Metadata Field | Value |
|---|---|
| **Document ID** | `WP-001-TASK-001` |
| **Project** | MSU DI — MSU Digital Infrastructure |
| **Project Owner & Research Lead** | Divyesh Bambhaniya |
| **Institution Context** | The Maharaja Sayajirao University of Baroda (MSUB), Vadodara, Gujarat |
| **Repository** | `https://github.com/dhundhwana-arch/MSUDI` (`main`, baseline `v1.0.0`) |
| **Research Access Date** | `2027-01-01` |
| **Development Status** | Independent Research, Planning, and Prototype Development |
| **Institutional Authorization** | **None** — Independent passive public-web research only |

> **Non-Affiliation & Passive Research Notice:** This research register analyzes strictly **publicly accessible web pages and official public documents** observable by an ordinary visitor. MSU DI is **not** an officially commissioned, authorized, or endorsed system of The Maharaja Sayajirao University of Baroda. Zero authentication bypass, API probing, vulnerability scanning, credential testing, or private data collection was performed. Where an institutional feature, policy, or internal workflow is not visible publicly, this document records it as **"Not publicly verified during this research"** or **`UNKNOWN`** rather than assuming absence internally.

---

## 1. Executive Research Summary

An evidence-based passive investigation of **20 public institutional and government sources** (`SRC-001`–`SRC-020`; **14 directly browsed and verified**, **4 verified via official search-indexed snippets**, and **2 recorded as inaccessible/login-gated/LAN-only**) reveals that The Maharaja Sayajirao University of Baroda operates a substantial, multi-platform digital footprint spanning both in-house and external systems:

1. **Multi-Platform Ecosystem:** Publicly observable student and institutional workflows are distributed across at least **seven distinct web surfaces**: the main institutional CMS (`msubaroda.ac.in`), the in-house **MSU Integrated System (MSU-IS)** / **Vidhyarthi Login** & **ePramanPatra** (`admission.msubaroda.ac.in`), the external **MKCL Digital University** portal (`msub.digitaluniversity.ac`), the **Government of Gujarat GCAS** portal (`gcas.gujgov.edu.in`), the vendor-hosted **Hostel Information System** (`hostels.msubaroda.ac.in`, powered by ADEPTSTATION), **Moodle** (LMS), and **INFLIBNET SOUL / SOUL 2.0** across central and faculty libraries (`SRC-001`, `SRC-002`, `SRC-005`, `SRC-006`, `SRC-008`, `SRC-012`).
2. **Explicit Public vs. LAN Network Segmentation:** The university's official `Useful Links` directory (`SRC-002`) explicitly documents that core internal administrative systems — **MSUB Examination Portal (MEP)**, **MSUB Payroll System**, and **Audit and Account Management System** — are restricted exclusively to the **MSU LAN**, while the Computer Centre manages eight internet-facing portals including `MSU-IS`, `MSUB Exam Manager`, `MSUB PhD Portal`, and `Recruitment Portals`.
3. **Strong Emerging State & National DPI Touchpoints:** Admissions for 77 MSUB programs across 17 units are integrated into Gujarat's centralized **GCAS** portal (`SRC-012`), which offers English/Gujarati localization and a voice/AI helpline; the Examination Section publishes **Academic Bank of Credits (ABC)** guidance (`SRC-004`, `SRC-014`); and `Useful Links` references the Ministry of Education's **Samarth Portal** (`SRC-002`, `SRC-013`).
4. **High-Value Architectural Opportunities for MSU DI:** Passive analysis identifies concrete opportunities in **service consolidation/discoverability**, **unified identity abstraction** (bridging PRN-based MSU-IS, Digital University, Hostel, and Library identities), **multilingual & WCAG 2.1 AA accessibility** (benchmarking against GCAS and ABC), **public policy transparency** (the `/ICT_Policy` page currently renders empty body content in static HTML), and **structured workflow tracking** for scholarships, grievances, and placements.

---

## 2. Research Scope

This research work package (`WP-001`, Task `001`) investigates **20 publicly observable institutional ecosystem dimensions**:

1. Official university website (`msubaroda.ac.in`)
2. Student-facing digital services
3. Admission-related public services (MSU-IS & GCAS)
4. Examination-related public services
5. Result-related & credential services (`ePramanPatra`, Digital University)
6. Academic information systems & LMS (`Moodle`, Academic Calendar, Syllabus)
7. Faculty and department information (14 Faculties, Institutes, Colleges, Schools)
8. Finance and fee-related public information
9. Student welfare services (Health Centre, MARG Counselling, DRC, Anti-Ragging, WGRC)
10. Scholarship information (DSW & AICTE)
11. Hostel information (`hostels.msubaroda.ac.in`)
12. Library services (Smt. Hansa Mehta Library & 13+ Faculty Libraries)
13. Research and innovation (Research Profile, PhD Portal, SSIP 2.0, MSISEC)
14. Placement and career services (Office of Career Advancement for Students — OCAS)
15. University notifications and circulars
16. Public administrative information (Governance, IQAC, NAAC, NIRF, AISHE, RTI)
17. Publicly documented digital identity and authentication models
18. Publicly documented cybersecurity and privacy information
19. Public accessibility and multilingual support
20. Digital service integration opportunities (State & National DPI)

**Explicit Exclusions:** No login attempts, no form submissions, no hidden endpoint discovery, no vulnerability testing, and no collection of personal records of students or staff.

---

## 3. Research Methodology

Conducted in strict compliance with [Research Methodology](RESEARCH_METHODOLOGY.md) and [Source Verification Policy](SOURCE_VERIFICATION.md):

1. **Baseline Alignment:** Inspected existing v1.0.0 repository documents (`README.md`, `RESEARCH_METHODOLOGY.md`, `SOURCE_VERIFICATION.md`, `OPEN_QUESTIONS.md`, `DEVELOPMENT_ROADMAP.md`) prior to authoring.
2. **Primary-Source-First Investigation:** Located official institutional (`msubaroda.ac.in`, `hostels.msubaroda.ac.in`, `msub.digitaluniversity.ac`) and government (`gcas.gujgov.edu.in`, `samarth.edu.in`, `abc.gov.in`) URLs via search, then directly browsed each accessible primary URL on `2027-01-01` to inspect full page content rather than relying solely on search snippets.
3. **Evidence Classification:** Every institutional claim is mapped to a Source ID (`SRC-001`–`SRC-020`) and classified using the task's four-tier evidence scale:
   - **`E1` — Official Verified:** Direct information from an official institutional or government source.
   - **`E2` — Authoritative Secondary:** Reliable public reporting or recognized institutional documentation.
   - **`E3` — General Technical Reference:** Public standards, architectures, and established technical documentation.
   - **`E4` — Unverified Observation:** Information requiring additional verification.
4. **Honest Access Logging:** Login-gated or LAN-restricted portals (`SRC-015`, `SRC-020`) are explicitly logged as inaccessible without attempting circumvention.

---

## 4. Institutional Source Directory

| Source ID | Source Name | Exact URL | Publishing Organization | Source Type | Pub Date | Access Date | Reliability | Verification Status |
|---|---|---|---|---|---|---|---|---|
| `SRC-001` | MSUB Official Main Website | `https://www.msubaroda.ac.in/` | The Maharaja Sayajirao University of Baroda | Official Institutional Portal | Live (notices to `31-12-2026`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-002` | MSUB Useful Links & Computer Centre Portals | `https://msubaroda.ac.in/Useful_Links` | MSUB / Computer Centre | Official Portal Directory | Live (CAS forms `26-12-2025`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-003` | Admission through MSUB Portal | `https://msubaroda.ac.in/Admission_MSUB` | MSUB | Official Institutional Page | Not stated | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-004` | MSUB Examination Section | `https://msubaroda.ac.in/examination_section` | MSUB Examination Section | Official Institutional Page | Live (NEP circular `20-04-2024`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-005` | MSUB Digital University Portal | `https://msub.digitaluniversity.ac/` | MSUB / MKCL | Official Partner Portal | Live (display date `31-12-2026`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-006` | MSU Halls of Residence (Hostel Information System) | `https://hostels.msubaroda.ac.in/` | MSUB / ADEPTSTATION | Official Vendor-Hosted Portal | Live (`© 2027`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-007` | MSUB Scholarship (DSW & AICTE) | `https://msubaroda.ac.in/Scholarship` | MSUB Directorate of Students' Welfare | Official Institutional Page | Stats to AY `2020-21` | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-008` | Smt. Hansa Mehta Library & Faculty Libraries | `https://msubaroda.ac.in/Libraries` | MSUB University Library System | Official Institutional Page | Not stated | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-009` | Office of Career Advancement for Students (OCAS) | `https://msubaroda.ac.in/Offices/110` | MSUB OCAS | Official Institutional Page | T&P contact `2022-23` | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-010` | MSUB Research Profile | `https://msubaroda.ac.in/Research` | MSUB Research & Consultancy | Official Institutional Page | Metrics `2016-2021` | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-011` | MSUB ICT Policy Page | `https://msubaroda.ac.in/ICT_Policy` | MSUB | Official Policy Page | Not stated | `2027-01-01` | `E1` | Verified (Browsed — Body Empty) |
| `SRC-012` | Gujarat Common Admission Services (GCAS) | `https://gcas.gujgov.edu.in/` | Education Dept., Govt. of Gujarat | Official State Govt Portal | Live (`AY 2026-27` notices to `11/2026`) | `2027-01-01` | `E1` | Verified (Directly Browsed) |
| `SRC-013` | Samarth eGov Suite — About | `https://samarth.edu.in/about/` | Ministry of Education, Govt. of India | Official National ERP Docs | Live (`© 2027`) | `2027-01-01` | `E1` / `E3` | Verified (Directly Browsed) |
| `SRC-014` | Academic Bank of Credits (ABC) & APAAR ID | `https://www.abc.gov.in/` | MoE / UGC / Digital India Corp. (MeitY) | Official National DPI Portal | Live (data `2021–2026`) | `2027-01-01` | `E1` / `E3` | Verified (Directly Browsed) |
| `SRC-015` | MSUIS Vidhyarthi Login | `https://admission.msubaroda.ac.in/vidhyarthi/` | MSUB Computer Centre | Official Auth Portal | Not stated | `2027-01-01` | `E1` / `E4` | **Inaccessible** (Direct browse blocked/login-gated; title/links via search index only) |
| `SRC-016` | Women's Grievance Redressal & Counselling Cell (WGRC) | `https://msubaroda.ac.in/Cells/102` | MSUB WGRC | Official Institutional Page | Events to `21-01-2026` | `2027-01-01` | `E1` | Verified via Official Search Snippet (Not directly browsed) |
| `SRC-017` | Anti-Ragging Committee | `https://msubaroda.ac.in/Anti_Ragging_Committee` | MSUB | Official Institutional Page | Not stated | `2027-01-01` | `E1` | Verified via Official Search Snippet (Not directly browsed) |
| `SRC-018` | Examination Help Centre | `https://msubaroda.ac.in/helpcentre` | MSUB Examination Section | Official Institutional Page | Not stated | `2027-01-01` | `E1` | Verified via Official Search Snippet (Not directly browsed) |
| `SRC-019` | MSU Halls of Residence Rules & Regulations (2025 PDF) | `https://hostels.msubaroda.ac.in/assets/form_rules_regulation_2025.pdf` | MSUB Halls of Residence | Official Policy PDF | `2025` | `2027-01-01` | `E1` | Verified via Official Search Snippet (PDF not directly browsed) |
| `SRC-020` | MSUB LAN-Only Internal Portals (MEP, Payroll, Audit & Accounts) | Referenced at `https://msubaroda.ac.in/Useful_Links` | MSUB Computer Centre | Internal LAN-Only Portals | Not stated | `2027-01-01` | `E1` | **Inaccessible** (Explicitly restricted to MSU LAN) |

---

## 5. Public Digital Service Inventory

| Service ID | Service Name | Verified Dept / Owner | Publicly Observable Purpose | Intended Users | Public Entry URL | Observable Features & Workflow | Auth Required (Observable) | Languages | Accessibility / Mobile Notes | Integration Possibilities | Limitations & Evidence |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `SVC-001` | MSUB Main Institutional Portal | MSUB Head Office / Computer Centre | Central public information hub, academic structure, notifications, circulars, governance, IQAC/NAAC/NIRF | Public, Students, Faculty, Staff, Regulators | `https://www.msubaroda.ac.in/` | Mega-menu navigation, live circulars/notifications feed, news clippings, links to portals | None (Public) | English UI (Gujarati news clippings) | No visible language toggle or accessibility widget; some JS stat counters render `0` statically | Unified portal shell, structured circular API, RAG corpus | Static HTML inspected; client-side JS widgets not executed (`SRC-001`) |
| `SVC-002` | MSU Integrated System (MSU-IS) / Vidhyarthi Login | MSUB Computer Centre | Student Life Cycle Portal (admissions, profile correction, reassessment/rechecking/answer-book inspection) | Students, Applicants, Admin | `https://admission.msubaroda.ac.in/vidhyarthi/` | Login via PRN + Password; `Forgot PRN` and `Forgot Password` recovery links | Yes (PRN + Password; MFA not publicly verified) | English (observed in search title) | Not directly inspectable due to login gate | Core target for unified identity/SSO & lifecycle API | Direct browse blocked/login-gated; post-login UI unknown (`SRC-002`, `SRC-004`, `SRC-015`) |
| `SVC-003` | ePramanPatra Certificate Portal | MSUB Examination Section / Computer Centre | Online application for Passing, Rank, Attempt, and Medium of Instruction (MOI) certificates | Students, Alumni | `https://admission.msubaroda.ac.in/epramanpatra` | Online certificate request portal referenced from Examination Section & Useful Links | Yes (`ePramanPatra Login`) | Not publicly verified | Not directly browsed | Digital credential issuance + NAD/DigiLocker/WES workflow | Login-gated; internal processing SLA unknown (`SRC-002`, `SRC-004`) |
| `SVC-004` | MSUB Digital University Portal | MSUB / MKCL (Partner) | Online admission (legacy/parallel cycles), inward exam form, exam timetable download, exam results, convocation updates | Students, Colleges, University Staff | `https://msub.digitaluniversity.ac/` | `University Login`, `College Login`, `Student Login`, timetable & result links | Partial (Public info + role logins) | English | Older layout; copyright `© 2023 MKCL`; parallel admission year labels (`AY 2023-24`, `AY 2024-25`) | Consolidate result & timetable APIs or bridge via adapter | Behind-login student flows not accessed (`SRC-005`) |
| `SVC-005` | GCAS Centralized Admission Portal (MSUB Listings) | Govt. of Gujarat (Education Dept.) | Statewide UG/PG/Allied Healthcare admission registration, eligibility search, merit/entrance notices for 77 MSUB programs | Prospective Applicants (UG/PG) | `https://gcas.gujgov.edu.in/` | Program/university search, PDF circulars, Password/OTP login + math CAPTCHA, GCAS AI Agent helpline | Yes (for applicant forms; public search open) | **English & ગુજરાતી** | Bilingual UI, structured search filters, AI helpline phone | Read-only admission sync adapter (`Requires Institutional Authorization`) | Post-login applicant dashboard not accessed (`SRC-012`) |
| `SVC-006` | MSU Halls of Residence (Hostel Information System) | MSUB Halls of Residence (ADEPTSTATION) | Online hostel registration, application status check, renewal login, rules & fee guidance | New & Renewal Hostel Applicants, Wardens | `https://hostels.msubaroda.ac.in/` | New Registration, Application Status lookup by form number, Student & Faculty/Hostel logins, Rules PDF | Yes (Student & Faculty/Hostel logins; status lookup public) | English | Clean single-purpose portal; `© 2027` | Link admission/PRN verification & unified fee ledger | Payment gateway & post-login warden workflows not accessed (`SRC-006`, `SRC-019`) |
| `SVC-007` | DSW Scholarship Application Portal | Directorate of Students' Welfare (DSW) | Need-based financial assistance for economically weaker MSUB students (`< ₹3.5L` income, `55%` marks) | Eligible MSUB Students | `https://msubaroda.ac.in/Scholarship` (references `msubaroda.ac.in/dsw`) | Eligibility rules, required documents list, online application + multi-committee scrutiny + interview + DBT | Not publicly verified on sub-portal | English | Informational page last updated with `2020-21` stats | Digital document verification & workflow status tracker | Sub-portal `msubaroda.ac.in/dsw` not directly browsed (`SRC-007`) |
| `SVC-008` | University Library System (H. M. Library & Faculty Libraries) | MSUB Library System | Central & 13+ faculty libraries; catalog discovery (OPAC), smart-card/barcode book circulation, e-resources, digitized manuscripts | Students, Faculty, Researchers | `https://msubaroda.ac.in/Libraries` | Static directory of 14 libraries; documents INFLIBNET **SOUL / SOUL 2.0** automation & OPAC | Physical smart-card / member code; web OPAC auth not verified | English | Very long unpaginated single-page directory with image carousels & inconsistent contact tables | Unified federated OPAC search & fine-ledger API bridge | External H. M. Library sub-website not separately browsed (`SRC-008`) |
| `SVC-009` | Moodle LMS & MSUB Exam Manager | MSUB Computer Centre | Learning management (Moodle) and exam scheduling/management links exposed from main site | Students, Faculty | Referenced on `https://www.msubaroda.ac.in/` & `Useful_Links` | Linked from top carousel & Useful Links; functional details behind portal links | Yes (presumed LMS/Exam login; not accessed) | Not publicly verified | Not directly browsed | Course roster sync & academic calendar integration | Direct portal URLs not separately browsed (`SRC-001`, `SRC-002`) |
| `SVC-010` | Recruitment, PhD, Annual Report, MBP, CCC & Tablet Portals | MSUB Computer Centre | Specialized institutional portals listed under Computer Centre-managed systems | Applicants, PhD Scholars, Faculty, Staff | Listed at `https://msubaroda.ac.in/Useful_Links` | Separate dedicated portals per administrative function | Yes (role-specific; not accessed) | Not publicly verified | High portal sprawl across standalone apps | Candidate modules for modular monolith unification | Individual sub-portal UIs not directly browsed (`SRC-002`) |
| `SVC-011` | MSUB LAN-Only Systems (MEP, Payroll, Audit & Accounts) | MSUB Computer Centre / Accounts / Exam | Internal exam processing, staff payroll, and audit/account management | Internal University Staff | Referenced at `https://msubaroda.ac.in/Useful_Links` | Explicitly marked "Following Portals will only open on MSU LAN" | LAN + Internal Auth (not observable) | `UNKNOWN` | Not publicly accessible | Out of bounds without formal institutional authorization | Strictly inaccessible from public internet (`SRC-002`, `SRC-020`) |
| `SVC-012` | Grievance, Anti-Ragging & Career/Placement Pages | WGRC, Anti-Ragging Committee, OCAS | Public awareness, statutory committee directories, POSH/Anti-Ragging helplines, incubation & placement info | Students, Women Employees, Recruiters | `Cells/102`, `Anti_Ragging_Committee`, `Offices/110` | Static committee rosters, email/phone contacts, historical startup/incubation counts | None (Public info; no self-service grievance portal verified) | English | Several OCAS roles listed as `Vacant` / `NA`; T&P contact references `2022-23` | Confidential ticketed grievance & placement workflow module | No public online grievance submission form verified (`SRC-009`, `SRC-016`, `SRC-017`) |

---

## 6. Public Interface Analysis

Passive inspection of `msubaroda.ac.in` (`SRC-001`–`SRC-004`, `SRC-007`–`SRC-011`) and adjacent portals (`SRC-005`, `SRC-006`, `SRC-012`) reveals the following public information-architecture characteristics:

1. **Deep Multi-Level Mega-Menu Navigation:** Every subpage on `msubaroda.ac.in` repeats an extensive global navigation header spanning 8+ top-level categories (`About MSUB`, `Governance and Administration`, `Academics`, `Students Corner`, `IQAC`, `Research`, `Central Facilities`, `NIRF`) containing over 100 menu entries. While comprehensive, high link density increases cognitive load and scroll overhead on mobile screens (`SRC-001`, `SRC-008`).
2. **Distributed Service Discovery:** A student seeking core services must navigate across multiple distinct hostnames and navigation paths:
   - Admissions: `msubaroda.ac.in/Admission_MSUB` → `admission.msubaroda.ac.in` (MSU-IS) AND `gcas.gujgov.edu.in` (GCAS) AND legacy notices on `msub.digitaluniversity.ac` (`SRC-003`, `SRC-005`, `SRC-012`).
   - Examinations & Certificates: `msubaroda.ac.in/examination_section` → `admission.msubaroda.ac.in/vidhyarthi/` (reassessment) + `admission.msubaroda.ac.in/epramanpatra` (certificates) + `msub.digitaluniversity.ac` (timetables/results) + `verification@msubaroda.ac.in` (email-based WES forwarding) (`SRC-004`, `SRC-005`).
   - Hostels: Standalone vendor portal `hostels.msubaroda.ac.in` with its own registration number and login (`SRC-006`).
3. **Static vs. Dynamic Content Currency Variance:** Notifications and Circulars on the homepage are actively updated (entries dated `31-12-2026` as of `2027-01-01`), whereas several informational subpages show older data snapshots (Research Profile `2016–2021`, DSW Scholarship stats `2020–21`, OCAS T&P cell contact `2022–23`, footer copyright `© 2023`) (`SRC-001`, `SRC-007`, `SRC-009`, `SRC-010`).
4. **Public Policy & Accessibility Surface:** The `ICT Policy` page (`SRC-011`) renders without body content in static HTML. Unlike `gcas.gujgov.edu.in` (English/Gujarati toggle) and `abc.gov.in` (22 Bhashini languages + 18-feature accessibility widget), `msubaroda.ac.in` does not publicly display a built-in language switcher or WCAG accessibility toolbar (`SRC-001`, `SRC-012`, `SRC-014`).

---

## 7. Reverse Engineering Findings (Passive Public-Interface Architecture)

Strictly from passive observation of public URLs, page footers, and official `Useful Links` descriptions (zero active probing):

```mermaid
flowchart TB
    Visitor["Public Visitor / Student / Applicant"]
    Main["msubaroda.ac.in (Central Institutional CMS & Circular Hub)"]
    GCAS["gcas.gujgov.edu.in (Govt. of Gujarat Admission Portal)"]
    MSUIS["admission.msubaroda.ac.in (MSU-IS: Vidhyarthi + ePramanPatra)"]
    MKCL["msub.digitaluniversity.ac (MKCL Digital University Portal)"]
    Hostel["hostels.msubaroda.ac.in (ADEPTSTATION Hostel System)"]
    Lib["H. M. Library & 13+ Faculty Libraries (INFLIBNET SOUL / SOUL 2.0)"]
    LAN["MSU LAN-Only Portals (MEP, Payroll, Audit & Accounts)"]

    Visitor --> Main
    Visitor --> GCAS
    Main --> MSUIS
    Main --> MKCL
    Main --> Hostel
    Main --> Lib
    Main -. "LAN-Restricted Reference Only" .-> LAN
```

**Key Passive Architectural Observations:**

1. **Hybrid Build-vs.-Buy-vs.-State Ecosystem:** MSUB combines (a) **in-house Computer Centre applications** (`MSU-IS`, `ePramanPatra`, `MSUB Exam Manager`, `PhD Portal`, `Recruitment`, `MBP`, `CCC`, `Tablet Portal`, plus LAN-only `MEP`, `Payroll`, `Audit & Accounts`), (b) **third-party/partner platforms** (`MKCL Digital University`, `ADEPTSTATION` for Hostels, `INFLIBNET SOUL` for Libraries, `Moodle` for LMS), and (c) **state/national government platforms** (`GCAS`, `Samarth`, `ABC/NAD`) (`SRC-002`, `SRC-005`, `SRC-006`, `SRC-008`, `SRC-012`, `SRC-014`).
2. **Identity Fragmentation Indicators:** Public login interfaces reveal distinct credentials/identifiers across portals — PRN + Password on `MSU-IS Vidhyarthi` (`SRC-015`), GCAS Password/OTP (`SRC-012`), MKCL `Student/College/University Login` (`SRC-005`), Hostel `Application Form Number` / `Student Login` (`SRC-006`), and Library `Member Code` / Smart Card (`SRC-008`). Whether an internal SSO bridge synchronizes any subset of these is **not publicly verified**.
3. **Document-Centric Workflows:** Many critical academic and administrative procedures (ordinances, WES credential forwarding, Ph.D. thesis/viva SOPs, CAS promotion forms, admission merit lists) rely heavily on downloadable PDFs and email submissions (`SRC-002`, `SRC-004`, `SRC-012`).
4. **Clear Security Boundary for Sensitive Core Processing:** Keeping `MEP` (Examination Portal), `Payroll`, and `Audit & Account Management` strictly on the MSU LAN (`SRC-002`, `SRC-020`) demonstrates deliberate network-level air-gapping/isolation of high-sensitivity internal systems.

---

## 8. Original 20-Module Mapping (Reconciling 20-Module Blueprint vs. v1.0.0 16-Domain Matrix)

In MSU DI `v1.0.0` (`README.md`), the system was summarized in a **16-domain status matrix** by grouping closely related areas (e.g., combining Examinations + Results, grouping Scholarships under Student Welfare, and treating Accessibility/Multilingual as cross-cutting NFRs). To preserve full traceability without silently dropping or merging any module, the table below maps **all 20 original blueprint modules** to the `v1.0.0` domains and verified public research findings:

| Original Mod ID | Original Module Name | v1.0.0 16-Domain Mapping | Publicly Verified Existing Services | Unverified / Not Publicly Observed | Identified Functional Gaps (Public View) | Potential Prototype Scope (Synthetic) | Institutional Auth Dependency | Research Status |
|---|---|---|---|---|---|---|---|---|
| `MOD-01` | Official University Website & CMS | University Administration | `msubaroda.ac.in` (`SRC-001`) | Internal CMS authoring workflow | Static content staleness on select pages; dense mega-menu | Public information & versioned circular API | Low (Public prototype); High for live cutover | Verified (`E1`) |
| `MOD-02` | Student Services & Lifecycle | Student Services | `MSU-IS / Vidhyarthi` (`SRC-002`, `SRC-015`), Students Facilitation Centre | Post-login student dashboard features | Login-gated; fragmented across MSU-IS, MKCL, Hostel, Library | Unified synthetic student profile & self-service requests | High (Requires institutional authorization for live PRN/ERP) | Partially Verified (`E1`/`E4`) |
| `MOD-03` | Admission Management | Admission Management | `GCAS` (`SRC-012`), `Admission_MSUB` (`SRC-003`), `MSU-IS`, `PhD Portal` | Internal merit-processing & seat-lock rules | Multi-portal applicant journey (GCAS + MSU-IS + PDF notices) | Synthetic admission intake & merit workflow + GCAS adapter spec | High (Govt/University authorization required) | Verified (`E1`) |
| `MOD-04` | Examination Management | Examination Management | `examination_section` (`SRC-004`), `MSUB Exam Manager`, `MEP` (LAN), `MKCL` inward form | Internal marks entry, moderation & LAN `MEP` | LAN-isolated internal processing; split public touchpoints | 3-stage SoD synthetic exam & hall-ticket engine | Critical (Statutory Examination Section authority) | Partially Verified (`E1` + LAN Inaccessible) |
| `MOD-05` | Results & Digital Credentials | Examination Management *(merged in v1.0.0)* | `ePramanPatra` (`SRC-004`), `MKCL` results (`SRC-005`), WES email forwarding, ABC ID guide | Real-time ABC/NAD automated credit push | Separate portals for results vs. certificates; email-based WES | Verifiable synthetic result freeze + certificate request workflow | Critical (Examination Section + UGC NAD/ABC auth) | Verified (`E1`) |
| `MOD-06` | Academic Information & LMS | Academic Management | Academic Calendar, Syllabus, `Moodle` (`SRC-001`) | Course registration & attendance internals | Attendance/academic circulars published as scattered PDFs | Program/course catalog, term calendar & synthetic attendance | High (Academic Section approval) | Partially Verified (`E1`) |
| `MOD-07` | Faculty & Department Administration | Faculty Services + Department Admin *(split in v1.0.0)* | 14 Faculty listings, `MSUB Staff`, `MBP`, `CAS` forms (`SRC-001`, `SRC-002`) | Internal timetable, workload & leave workflows | PDF-based CAS forms; no public faculty workload portal observed | Faculty roster, course allocation & departmental approvals | High (ADE / Deans approval) | Partially Verified (`E1`) |
| `MOD-08` | Financial & Fee Management | Financial Management | Fee notices (`SRC-012`, `SRC-019`), `Form 16`, LAN `Payroll` & `Audit/Accounts` (`SRC-002`) | Unified student fee ledger & payment gateway internals | Fee payment windows announced via PDF notices; internal ledger LAN-only | Append-only synthetic fee ledger + mock payment adapter | Critical (Accounts Section + Banking gateway auth) | Partially Verified (`E1` + LAN Inaccessible) |
| `MOD-09` | Student Welfare, Health & Counselling | Student Welfare | Health Centre, MARG Counselling, DRC, WGRC (`SRC-016`), Anti-Ragging (`SRC-017`) | Digital counseling booking & confidential grievance tracker | Static contact directories; no online grievance ticket workflow verified | Confidential ticketed welfare/grievance module (AES-256-GCM) | High (DSW / WGRC / Health Centre approval) | Verified (`E1`) |
| `MOD-10` | Scholarship & Financial Aid | Student Welfare *(merged in v1.0.0)* | `DSW Scholarship` (`SRC-007`), `AICTE Scholarship` | Current-year (`2025–27`) DSW portal UI & disbursement status | Public page stats stop at `2020–21`; manual interview stage | Online scholarship eligibility, review queue & status tracking | High (DSW & Finance approval) | Verified (`E1`) |
| `MOD-11` | Hostel & Halls of Residence | Hostel Services | `hostels.msubaroda.ac.in` (`SRC-006`), `2025 Rules PDF` (`SRC-019`) | Post-login warden room-allocation & maintenance UI | Separate vendor portal (`ADEPTSTATION`); manual faculty recommendation step | Hostel allotment, room inventory & maintenance ticket prototype | High (Chief Warden office approval) | Verified (`E1`) |
| `MOD-12` | Library & Digital Resources | Library Services | `Smt. Hansa Mehta Library` & 13+ Faculty Libraries (`SRC-008`), `INFLIBNET SOUL 2.0` | Live web OPAC API & e-journal remote-access SSO | Fragmented descriptions across 14 libraries on one long page | Unified catalog search & synthetic circulation/fine bridge | Medium–High (University Librarian approval) | Verified (`E1`) |
| `MOD-13` | Research, Innovation & Consultancy | Research and Innovation | `Research` profile (`SRC-010`), `Publication` index, `PhD Portal`, `SSIP 2.0`, `MSISEC` (`SRC-009`) | Live grant accounting & ethics review tracking | Research profile metrics static (`2016–2021`); impact factor shows `0` | Research project, publication & seed-grant registry prototype | Medium–High (Research & Consultancy Cell approval) | Verified (`E1`) |
| `MOD-14` | Placement, Career & Incubation | Student Welfare / Services *(implicit in v1.0.0; now explicitly tracked)* | `Office of Career Advancement for Students (OCAS)` (`SRC-009`), `Anubandham`, `MATS` | Live campus placement drive & recruiter portal | Multiple OCAS directory roles `Vacant`; T&P contact from `2022–23` | Synthetic placement drive, student resume & internship tracker | Medium–High (OCAS / Faculty T&P Cells approval) | Verified (`E1`) |
| `MOD-15` | University Notifications & Communication | Communication | Homepage Notifications, Circulars, Events, News (`SRC-001`), `MSUB Connect` | Push notifications, SMS/email targeting & delivery receipts | Unfiltered global feeds requiring manual scanning across faculties | Targeted role/faculty notification engine + mock SMS/email | Medium (Communication Cell approval) | Verified (`E1`) |
| `MOD-16` | Public Administration, Governance & Compliance | University Administration | Governance bodies, `IQAC`, `NAAC`, `NIRF`, `AISHE`, `RTI Act`, `Annual Report System` (`SRC-001`, `SRC-002`) | Internal e-office file tracking & Senate/Syndicate minutes workflow | Public compliance docs spread across deep menus | Policy/circular governance registry & compliance dashboard | High (Registrar / IQAC approval) | Verified (`E1`) |
| `MOD-17` | Digital Identity, SSO & Authentication | Cybersecurity & Governance *(core auth in v1.0.0)* | `Vidhyarthi` PRN login (`SRC-015`), `MKCL` login, `Hostel` login, `MSUB Webmail` | MFA, SSO/OIDC federation, password policies | Separate logins observed across multiple portals; no public SSO docs | Phase 04 Argon2id + Rotating JWT + TOTP MFA + Scoped RBAC | Critical (Computer Centre & CISO authority) | Partially Verified (`E1` + Login-Gated) |
| `MOD-18` | Cybersecurity, Privacy & Audit Governance | Cybersecurity & Governance | `ICT Policy` (`SRC-011`), `Website Policy` link, LAN isolation (`SRC-002`) | Public Privacy Policy, DPDP notice, vulnerability disclosure, security controls | `/ICT_Policy` page renders empty body text in static HTML | STRIDE-verified controls + hash-chained append-only audit log | Critical (University IT & Legal Counsel authority) | Verified Gap (`E1`) |
| `MOD-19` | Accessibility & Multilingual Experience | Cross-cutting NFRs (`NFR-ACCESS-001`, `NFR-L10N-001`) | `DRC` (Disability Resource Centre) (`SRC-001`); Gujarati news clips; GCAS bilingual benchmark (`SRC-012`) | WCAG 2.1 AA audit status; Gujarati/Hindi UI on `msubaroda.ac.in` | No public language switcher or accessibility toolbar on main site | WCAG 2.1 AA semantic PWA architecture + `en`/`gu`/`hi` i18n | Medium (Institutional web standards approval) | Verified (`E1`) |
| `MOD-20` | Integration Hub, Analytics & AI Services | Institutional Analytics + AI *(split in v1.0.0)* | `Samarth Portal` link (`SRC-002`), `ABC ID` steps (`SRC-004`); GCAS AI helpline (`SRC-012`) | Internal data warehouse, institutional BI, or MSUB AI assistant | No MSUB-hosted AI circular assistant or unified API hub publicly observed | Isolated multilingual (EN/GU/HI) cited RAG + anonymized analytics | High (Institutional + Legal + DPI API approval) | Verified (`E1`/`E3`) |

---

## 9. University Workflow Analysis (14 Institutional Lifecycles)

Every workflow below strictly separates **verified public facts** (with `SRC-*` citations) from **`UNKNOWN`** internal institutional steps. No internal approval chains are invented.

| # | Lifecycle | Trigger | Primary Stakeholders | Publicly Documented Steps | Expected Inputs | Expected Outputs | Verified Responsible Function | Existing Digital Touchpoints | Manual / Unclear Steps | Integration Requirements | Unknown Institutional Rules |
|---|---|---|---|---|---|---|---|---|---|---|---|
| **A** | **Student Lifecycle** | Admission confirmation | Student, Faculty Office, Academic & Exam Sections | Admission -> PRN issuance -> `MSU-IS Vidhyarthi` login -> coursework/attendance -> exams -> convocation/certificates (`SRC-001`, `SRC-004`, `SRC-015`) | Admission record, PRN, identity docs | Active enrollment, marksheets, degree | Academic Section, Examination Section, Faculties | `MSU-IS`, `MKCL`, `Moodle`, `ePramanPatra` | Profile correction via e-request/query form; exact handoff between GCAS & MSU-IS unclear | Unified PRN/APAAR identity sync | `UNKNOWN`: Internal PRN generation & cross-faculty transfer rules |
| **B** | **Admission Lifecycle** | Admission cycle notification | Prospective Applicant, Admissions Officers, Faculties | Register on `GCAS` or `MSU-IS` -> select program -> entrance test (where applicable, e.g., B.Com/PG/Nursing) -> merit list PDF -> fee payment window (`SRC-003`, `SRC-012`) | Academic transcripts, category/eligibility docs, entrance score | Merit rank, provisional admission, fee receipt | Respective Faculties, GCAS (State), Admission Helpline | `gcas.gujgov.edu.in`, `admission.msubaroda.ac.in`, `MSUB PhD Portal` | Physical document verification & faculty-specific counseling rounds | GCAS-to-MSU-IS applicant data sync (`Requires Auth`) | `UNKNOWN`: Internal seat-matrix override & spot-round approval chain |
| **C** | **Academic Lifecycle** | Semester commencement circular | Students, Faculty, HODs, Deans | Academic calendar & class commencement circular -> division distribution -> attendance tracking (e.g., 50% compulsory notice on `SRC-001`) -> Moodle/classroom delivery | Curriculum, faculty allocation, attendance sheets | Course completion, exam eligibility | Academic Section, Faculties, Departments | `msubaroda.ac.in` circulars, `Moodle` | Division/attendance notices distributed as static PDFs | Calendar + Course Catalog + LMS roster sync | `UNKNOWN`: Internal attendance condonation & credit-transfer approval chain |
| **D** | **Examination Lifecycle** | Exam schedule notification | Students, Exam Section, Faculty, Controller of Exam | Exam schedule -> inward exam form -> exam -> evaluation -> results -> optional reassessment/inspection/certified copy via `Vidhyarthi Login` -> certificates via `ePramanPatra` (`SRC-004`, `SRC-005`) | Exam form, eligibility, answer books, reassessment fee | Hall ticket, result, marksheet, degree/MOI/WES | Examination Section (CoE, DR, AR) | `msub.digitaluniversity.ac`, `Vidhyarthi`, `ePramanPatra`, LAN `MEP` | WES forwarding via email (`verification@msubaroda.ac.in`); LAN-only `MEP` | Secure SoD exam workflow + ABC/NAD credit deposit | `UNKNOWN`: Internal paper-setting, moderation, and LAN `MEP` architecture |
| **E** | **Fee Lifecycle** | Admission, semester, exam, or hostel allotment | Students, Accounts Section, Hostel Office | Fee payment window announced via notice/email (e.g., 7-day hostel fee window after allotment; B.Com fee window PDF on GCAS) -> online payment (`SRC-006`, `SRC-012`, `SRC-019`) | Student/Form ID, fee head, payment instrument | Fee receipt, clearance status | Accounts Section, Directorate of Higher Payment Programme, Hostels | Portal payment gateways (behind login), LAN `Audit & Accounts` | Late-fee/refund rules spread across PDFs; internal ledger LAN-only | Unified immutable fee ledger + bank gateway webhook | `UNKNOWN`: Internal bank reconciliation & refund approval hierarchy |
| **F** | **Scholarship Lifecycle** | DSW / AICTE annual call | Economically weaker students, Faculty Committee, DSW Core Committee | Online application on `msubaroda.ac.in/dsw` -> Faculty Committee scrutiny -> Core Committee verification -> personal interview -> Direct Bank Transfer (`SRC-007`) | Income proof (`< ₹3.5L`), marks (`>= 55%`), Aadhaar, bank details, electricity bill | Recommendation status, DBT scholarship credit | Directorate of Students' Welfare (DSW) | `msubaroda.ac.in/Scholarship` / `dsw`, AICTE links | Month-long in-person interview; static public page (`2020–21` stats) | Student eligibility verification + secure document upload | `UNKNOWN`: Current `2026–27` income ceiling or disbursement SLA |
| **G** | **Faculty Administration** | Recruitment, CAS promotion, or annual reporting | Faculty, ADE Section, IQAC | Recruitment via `MSUB Recruitment Portals`; CAS promotion via downloadable Word/PDF formats (`26-12-2025`); WiFi registration & Form 16 via `Useful Links` (`SRC-002`) | Application/CAS dossier, publications, teaching record | Appointment, CAS promotion, payroll/Form 16 | Administration & Establishment (ADE), Accounts | `Recruitment Portals`, `Annual Report System`, `MBP`, LAN `Payroll` | CAS forms distributed as static downloads; payroll LAN-only | Unified HR/Faculty profile & publication feed | `UNKNOWN`: Internal Senate/Syndicate selection & leave approval chain |
| **H** | **Department Administration** | Term planning or administrative notice | HODs, Faculty Offices, Deans | Issue department circulars/notifications (e.g., Law quotation inquiry, Psychology M.Ed. calendar on `SRC-001`), manage labs/timetables | Faculty/dept schedules, procurement requests | Published circulars, class schedules | Respective Faculties & Departments | Main website Notifications/Circulars publisher | Decentralised PDF uploads; no public dept workflow portal verified | Department-scoped RBAC & approval queues | `UNKNOWN`: Internal budget sanction & file-movement rules |
| **I** | **Student Grievance Lifecycle** | Incident, harassment, or ragging complaint | Students, Women Employees, WGRC/ICC, Anti-Ragging Committee | Contact WGRC Director/Member Secretary or National Anti-Ragging Helpline (`1800-180-5522`) / committee officials via email or phone (`SRC-016`, `SRC-017`) | Written/verbal complaint, supporting evidence | Inquiry, counseling, redressal action | WGRC / ICC, Anti-Ragging Committee, Equal Opportunity Cell | Static committee directory pages, UGC `antiragging.in` | No dedicated MSUB online grievance tracking portal publicly verified | Encrypted confidential grievance ticketing with SLA timers | `UNKNOWN`: Internal ICC inquiry timeline & escalation records |
| **J** | **Library Lifecycle** | Student/faculty enrollment or book request | Students, Faculty, Librarians | Register member code/smart card -> search `SOUL` OPAC -> barcode issue/return (e.g., 3 books/30 days students, 8 books/year teachers at Polytechnic) (`SRC-008`) | Smart card / Member Code, Book Barcode | Issued books, e-resource access, due dates | Smt. Hansa Mehta Library & 13+ Faculty Libraries | `INFLIBNET SOUL / SOUL 2.0`, OPAC | Separate administration across faculty libraries; closed access for students in some units | Federated OPAC search + automated overdue fine posting | `UNKNOWN`: Cross-library borrowing & centralized overdue fine policy |
| **K** | **Hostel Lifecycle** | New/renewal academic year hostel call | Students, Faculty Authorities, Wardens, Chief Warden | Consult faculty authorities -> New Registration on `hostels.msubaroda.ac.in` -> email application no. -> submit form + ₹250 fee -> merit/faculty-quota allotment -> email -> pay fees in 7 days (`SRC-006`, `SRC-019`) | Student details, faculty recommendation, local guardian address proof (women's hostels) | Hostel & room allotment, fee receipt | Halls of Residence (Chief Warden, Wardens) | `hostels.msubaroda.ac.in` (ADEPTSTATION) | Manual faculty recommendation prior to applying; mess accounts managed separately by contractors | PRN enrollment check + unified fee ledger | `UNKNOWN`: Exact faculty-wise quota percentages & room-change workflow |
| **L** | **Research Lifecycle** | PhD admission, grant call, or publication | PhD Scholars, Faculty, Research & Consultancy Cell | PET / `MSUB PhD Portal` -> synopsis fee & thesis submission per UGC 2016/2022 regs -> open viva-voce SOP -> publications/patents/seed grants tracked (`SRC-002`, `SRC-004`, `SRC-010`) | Research proposal, synopsis, thesis, grant reports | PhD degree, funded project, patent/publication record | Research & Consultancy Cell, PhD Facilitation Center, Exam Section | `MSUB PhD Portal`, `Publication` page, `Research` page | Thesis/viva workflows documented via PDF SOPs; static 2016–21 stats | Research project, ethics review & ORCID/SCOPUS metadata sync | `UNKNOWN`: Internal ethics committee & seed-grant evaluation rubric |
| **M** | **Placement & Innovation Lifecycle** | Recruitment drive or SSIP startup proposal | Students, Recruiters, OCAS, Faculty T&P Cells | OCAS coordinates Career Counseling, T&P, Incubation, SSIP 2.0 startup support & MSISEC; external Gujarat portals (`Anubandham`, `MATS`) linked (`SRC-002`, `SRC-009`) | Student profile/resume, startup/IPR proposal | Internship/placement offer, seed mentoring, IPR filing | Office of Career Advancement for Students (OCAS), Faculty T&P Cells | `msubaroda.ac.in/Offices/110`, `Anubandham`, `MATS` | Decentralized faculty T&P cells; many OCAS coordinator posts listed `Vacant` | Centralized recruiter/drive portal & internship tracker | `UNKNOWN`: Active campus placement statistics & recruiter onboarding SLA |
| **N** | **University Communication** | Official circular, exam notice, or event | Administration, Faculties, Students, Public | Publish items to `Notifications`, `Circulars`, `Events`, or `MSUB in News` on homepage; GCAS publishes admission circulars separately (`SRC-001`, `SRC-012`) | Notice text/PDF, issuing faculty/department | Public web notice | Communication Cell, Administrative Sections, Faculties | `msubaroda.ac.in`, `gcas.gujgov.edu.in`, Facebook/Twitter embeds | Students must poll multiple sites/feeds manually; no personalized alert subscription verified | Event-driven role/faculty notification & multilingual circular RAG | `UNKNOWN`: Internal circular approval & archival retention workflow |

---

## 10. Gap Analysis (Publicly Observable Surface vs. MSU DI Target Ecosystem)

> **Analytical Caution:** Every observation below reflects **publicly observable web surfaces only**. A capability marked *"Not publicly verified during this research"* may exist internally behind university logins or on the MSU LAN.

| Gap Category | Publicly Observable Finding (Evidence-Backed) | Relevance to MSU DI Target Ecosystem |
|---|---|---|
| **1. Information Discoverability** | Critical portals are split across homepage carousels, `Students Corner`, `Useful Links`, and `examination_section`; `Libraries` packs 14 libraries onto one long unpaginated page (`SRC-001`, `SRC-002`, `SRC-008`). | Motivates unified role-based service directory and structured search in MSU DI. |
| **2. Service Fragmentation** | Student journeys span at least 6 public/partner platforms (`msubaroda.ac.in`, `MSU-IS`, `ePramanPatra`, `MKCL Digital University`, `GCAS`, `ADEPTSTATION Hostels`) plus `Moodle` and `SOUL` (`SRC-002`, `SRC-005`, `SRC-006`, `SRC-008`, `SRC-012`). | Directly validates MSU DI's Modular Monolith + Anti-Corruption Layer integration architecture. |
| **3. Workflow Continuity** | Several online workflows still require out-of-band manual/email steps (e.g., faculty approval before hostel registration, email-based WES forwarding, PDF CAS forms) (`SRC-002`, `SRC-004`, `SRC-006`). | Supports end-to-end stateful digital workflows with verifiable audit trails (`FR-STUDENT-002`, `FR-EXAM-001`). |
| **4. User Experience** | Deep 100+ item mega-menu repeats on every subpage; homepage counters show `0` statically; some pages display `2020–21` or `2022–23` figures alongside `2026` notices (`SRC-001`, `SRC-007`, `SRC-009`, `SRC-010`). | Highlights need for structured API-driven data freshness (visual UI design itself remains deferred to Project Owner in Phase 07). |
| **5. Accessibility** | Built-in accessibility controls (contrast, font scaling, skip-to-content, screen-reader profiles) were **not publicly verified** on `msubaroda.ac.in`, unlike `abc.gov.in` (`Ctrl+F2` 18-feature widget) (`SRC-001`, `SRC-014`). | Reinforces mandatory WCAG 2.1 Level AA architectural requirement (`NFR-ACCESS-001`). |
| **6. Multilingual Support** | `msubaroda.ac.in` navigation is English-only (consistent with English medium of instruction), whereas Gujarat's `GCAS` offers English + ગુજરાતી and `ABC` offers 22 languages via Bhashini (`SRC-001`, `SRC-012`, `SRC-014`). | Validates `NFR-L10N-001` (English, Gujarati, Hindi) especially for admissions, parents, circulars, and RAG assistance. |
| **7. Communication** | Notices are published to chronological feeds without verified personalized filtering, push alerts, or SMS/email subscription (`SRC-001`). | Supports `FR-COMM-001` targeted notification engine. |
| **8. Data Consistency** | Homepage prose cites `more than 35000 students` while the same page's counter displays `47,000+ Happy Students`; Research Impact Factor renders `0`; MKCL portal still highlights `AY 2023-24` / `AY 2024-25` admissions (`SRC-001`, `SRC-005`, `SRC-010`). | Demonstrates value of a single-source-of-truth relational database (`DATABASE_STRATEGY.md`). |
| **9. Integration** | Public portals do not visibly expose unified SSO or cross-portal status propagation (e.g., admission -> hostel -> library -> exam); internal integration state is **not publicly verified**. | Motivates OIDC-ready auth boundary and event-driven outbox integration pattern (`INTEGRATION_ARCHITECTURE.md`). |
| **10. Security Documentation** | The official `/ICT_Policy` page rendered empty body text during passive browsing (`SRC-011`); no public vulnerability disclosure policy or DPDP privacy notice was publicly verified. | Validates MSU DI's upfront `SECURITY.md`, `SECURITY_ARCHITECTURE.md`, `THREAT_MODEL.md`, and `PRIVACY_POLICY_DESIGN.md`. |
| **11. Operational Transparency** | Public service uptime/status pages, public SLA commitments for certificates/grievances, and archived historical APIs were **not publicly verified during this research**. | Motivates `/health/ready` observability, SLA-tracked workflows, and transparent status reporting (`MONITORING_STRATEGY.md`). |

---

## 11. Comparative Architecture Research

Authoritative public architectures relevant to Indian public university digital infrastructure:

| Reference Platform | Governing Body / Origin | Architectural Pattern (Verified Public Docs) | Key Strengths | Key Lessons for MSU DI | Evidence |
|---|---|---|---|---|---|
| **Samarth eGov Suite** | Ministry of Education, Govt. of India (NMEICT-II/III) | Cloud-hosted, open-standards modular university ERP (9 packages, 40+ modules across 5 domains: Academics/Student, HR, Finance/Supply Chain, Governance/RTI/Grievance, Facilities/Hostel/Library) | Unified core org-unit & designation-to-role RBAC chain (`Core Module -> User Mgmt -> Employees -> Academics`); national HEI adoption | Confirms MSU DI's modular-monolith core-first sequencing (Org/Identity -> Academics -> Portals) and highlights Samarth coexistence/interoperability (`SRC-002` already links Samarth). | `SRC-013` (`E1`/`E3`) |
| **Academic Bank of Credits (ABC) / APAAR / NAD** | MoE / UGC / Digital India Corp. (MeitY) | National Digital Public Infrastructure (DPI) for lifelong learner identity (`APAAR ID`), credit accumulation/transfer (NCrF), and DigiLocker-verified awards | Interoperable national credential standard; 3,255 awarding institutions (148 in Gujarat); Bhashini 22-language UI & 18-feature accessibility widget | MSU DI's student and examination schemas should reserve an optional `apaar_id` / ABC credit-export adapter boundary (`Requires Institutional Authorization`) and adopt comparable accessibility/multilingual rigor. | `SRC-014` (`E1`/`E3`) |
| **GCAS (Gujarat Common Admission Services)** | Education Dept., Govt. of Gujarat | Centralized multi-university state admission gateway serving public & private Gujarat universities (including 77 MSUB programs) | Single state entry point, bilingual English/Gujarati UI, Password+OTP auth, dedicated AI Agent helpline (`07969799680`) | Proves MSU DI should **not** duplicate state admission policy logic blindly; instead model a clean GCAS intake adapter boundary while handling post-admission university lifecycle. | `SRC-012` (`E1`) |
| **MKCL Digital University** | Maharashtra Knowledge Corporation Limited | Hosted partner e-governance platform for admissions, exam forms, timetables, and results | Rapid institutional rollout of exam/result publication without building from scratch | Illustrates coexistence risk when legacy partner portals remain live alongside in-house systems (`MSU-IS`), causing duplicate entry points unless cleanly retired or federated. | `SRC-005` (`E1`) |
| **INFLIBNET SOUL / Moodle** | INFLIBNET (UGC) / Open-Source LMS | Specialized domain systems for library automation (MARC/OPAC/barcode) and course LMS | Deep domain maturity that custom ERPs rarely replicate cheaply | Validates ADR-001 & Integration Architecture: integrate with specialized Library (`SOUL`) and LMS (`Moodle`) systems via adapters rather than rebuilding full bibliographic/LMS engines from scratch. | `SRC-001`, `SRC-008` (`E1`/`E3`) |

---

## 12. Evidence Register

| Evidence Tier | Code | Definition | Sources Mapped in This Register | Count |
|---|---|---|---|---|
| **Official Verified (Direct Browse)** | `E1` | Direct primary content retrieved by browsing official MSUB, Gujarat Govt, or Govt. of India URLs on `2027-01-01` | `SRC-001`–`SRC-014` | 14 |
| **Official Verified (Search-Indexed Only)** | `E1` | Official `msubaroda.ac.in` / `hostels.msubaroda.ac.in` pages verified via official domain search snippets (not directly browsed) | `SRC-016`, `SRC-017`, `SRC-018`, `SRC-019` | 4 |
| **General Technical Reference** | `E3` | Public national architecture documentation used for comparative benchmarking | `SRC-013`, `SRC-014` *(dual-tagged `E1`/`E3`)* | 2 *(overlap)* |
| **Inaccessible / Unverified Observation** | `E4` / Inaccessible | Login-gated or LAN-restricted portals where internal UI/behavior could not be observed passively | `SRC-015` (login-gated), `SRC-020` (LAN-only) | 2 |

*Total distinct sources investigated and logged: **20** (`SRC-001`–`SRC-020`).*

---

## 13. Research Findings Register

| Finding ID | Title | Description | Evidence | Confidence | Impact | Relevance to MSU DI | Recommended Next Investigation |
|---|---|---|---|---|---|---|---|
| `RES-001` | **Multi-Portal Fragmentation Across 7+ Web Surfaces** | Publicly observable MSUB services span `msubaroda.ac.in`, `MSU-IS/Vidhyarthi`, `ePramanPatra`, `MKCL Digital University`, `GCAS`, `ADEPTSTATION Hostels`, `Moodle`, and `SOUL` libraries. | `SRC-001`, `SRC-002`, `SRC-005`, `SRC-006`, `SRC-008`, `SRC-012` | High | High | Primary architectural justification for MSU DI's unified Modular Monolith + ACL adapters. | Map exact student touchpoint transitions between GCAS and MSU-IS from public circulars. |
| `RES-002` | **Explicit Public vs. MSU LAN Network Segmentation** | Official `Useful Links` explicitly isolates `MSUB Examination Portal (MEP)`, `MSUB Payroll System`, and `Audit and Account Management System` to the MSU LAN only. | `SRC-002`, `SRC-020` | High | High | Confirms high-sensitivity exam/finance cores require strict network/trust-boundary isolation (`TB-3`). | Model optional LAN-only / VPN-gated admin tier in Deployment Strategy. |
| `RES-003` | **Active State & National DPI Integration Surface (GCAS, ABC, Samarth)** | MSUB actively participates in Gujarat's `GCAS` (77 programs), publishes `ABC ID` guidance, and links the MoE `Samarth Portal`. | `SRC-002`, `SRC-004`, `SRC-012`, `SRC-013`, `SRC-014` | High | High | MSU DI must design first-class adapter contracts for GCAS intake and ABC/APAAR credit export (`Requires Institutional Authorization`). | Review public UGC ABC/NAD API data standards (`E3`). |
| `RES-004` | **Empty Public `/ICT_Policy` Body Content** | Direct browsing of `https://msubaroda.ac.in/ICT_Policy` returned the global page shell with an empty `ICT Policy:` section and no inline text or PDF link. | `SRC-011` | High | Medium | Reinforces publishing clear, versioned security, ICT, and DPDP privacy policies in MSU DI. | Check whether `Website Policy` or `Annual Reports` host ICT governance details publicly. |
| `RES-005` | **PRN as Core Student Identifier Across Multiple Workflows** | Public `Vidhyarthi Login` recovery links (`Forgot PRN`) and Examination Section forms indicate Permanent Registration Number (PRN) is the institutional student identifier, while Hostels/GCAS use separate form numbers. | `SRC-004`, `SRC-006`, `SRC-012`, `SRC-015` | High | High | Phase 05 database schema should use immutable internal UUIDs mapped to unique synthetic `prn` and optional external IDs (`gcas_id`, `apaar_id`). | Verify public PRN format constraints from official public admission/exam PDFs. |
| `RES-006` | **Hybrid Automated + Manual Workflows in Hostels, Scholarships & WES** | Hostel applications require prior faculty consultation; DSW scholarships include a month-long personal interview; WES credential forwarding uses email (`verification@msubaroda.ac.in`). | `SRC-004`, `SRC-006`, `SRC-007` | High | Medium | Prototype workflows must support hybrid human-in-the-loop approval states (`Submitted -> Faculty Recommended -> Committee Approved`). | Document state-machine transitions for Phase 06/08 workflow engines. |
| `RES-007` | **Content Currency Drift & Metric Inconsistencies on Static Pages** | While daily circulars are fresh (`31-12-2026`), Research Profile (`2016–2021`), DSW stats (`2020–21`), OCAS contacts (`2022–23`), and conflicting student counts (`35,000+` vs `47,000+`) persist publicly. | `SRC-001`, `SRC-007`, `SRC-009`, `SRC-010` | High | Medium | Motivates automated database-backed aggregate views (`FR-ANALYTICS-001`) instead of manually edited static HTML counters. | Design read-only aggregated stats views in Phase 05/08. |
| `RES-008` | **Multilingual & Accessibility Gap Relative to State/National Benchmarks** | Unlike `GCAS` (English/Gujarati) and `ABC` (22 Bhashini languages + 18-feature accessibility widget), `msubaroda.ac.in` exposes no visible language switcher or WCAG toolbar. | `SRC-001`, `SRC-012`, `SRC-014` | High | High | Validates `NFR-ACCESS-001` (WCAG 2.1 AA) and `NFR-L10N-001` (`en`/`gu`/`hi`) as high-impact differentiators for MSU DI. | Define `i18n` message-catalog keys during Phase 06/07 prep. |
| `RES-009` | **Decentralized Library Ecosystem Standardized on INFLIBNET SOUL** | University Library System comprises Smt. Hansa Mehta Library plus 13+ faculty/institute libraries using `SOUL / SOUL 2.0` automation and barcode/smart-card circulation. | `SRC-008` | High | Medium | MSU DI should expose a Library Integration Adapter (following Samarth's pattern) rather than replacing `SOUL` cataloging internals. | Research public INFLIBNET SOUL / OPAC integration standards (`E3`). |
| `RES-010` | **No Publicly Verified Self-Service Grievance Tracking Portal** | WGRC/ICC and Anti-Ragging pages provide statutory committee rosters, emails, and phone helplines, but no online ticketed grievance submission/tracking portal was publicly verified. | `SRC-016`, `SRC-017` | Medium | Medium | Strong candidate for MSU DI's confidential, encrypted Student Welfare module (`FR-WELFARE-001`). | Confirm UGC e-Samadhaan / institutional grievance portal alignment. |
| `RES-011` | **Blueprint Traceability Gap: 20 Original Modules vs. 16 v1.0.0 Domains** | Comparing the 20-module blueprint against `v1.0.0` revealed that Placements/Career (OCAS), Results/Credentials, Scholarships, and Accessibility/Multilingual were previously implicit or merged. | `README.md`, `SRC-004`, `SRC-007`, `SRC-009` | High | Medium | Section 8 of this register restores 100% 1-to-1 traceability across all 20 original modules without breaking `v1.0.0`. | Consider reflecting explicit Placement (`FR-PLACE-001`) and Credential (`FR-CRED-001`) IDs in v1.1.0 SRS update. |
| `RES-012` | **Emergence of Public AI Helpline in Gujarat Higher Education (GCAS)** | Gujarat's official GCAS portal already deploys a bilingual **GCAS AI Agent** helpline (`07969799680`) for admission support. | `SRC-012` | High | Medium | Validates regional institutional readiness for MSU DI's grounded, multilingual (EN/GU/HI) citation-backed circular RAG assistant (`FR-AI-001`). | Collect a small corpus of verified public MSUB ordinances/circulars for Phase 09 synthetic RAG evaluation. |

---

## 14. Open Questions

### Preserved Baseline Questions (`OQ-001`–`OQ-007`)

All seven baseline questions from [OPEN_QUESTIONS.md](OPEN_QUESTIONS.md) are preserved intact without overwrite:

- **`OQ-001`:** Project Owner's approved UI/UX visual design tokens (Blocking Phase 07).
- **`OQ-002`:** Exact CBCS/NEP-2020 grading, credit-transfer, and ATKT formulas per faculty.
- **`OQ-003`:** Institutional preference for federated OIDC/SAML SSO vs. greenfield IdP (`Requires Institutional Authorization`).
- **`OQ-004`:** Approved banking/payment gateway and statutory receipt formats (`Requires Institutional Authorization`).
- **`OQ-005`:** University legal counsel retention and DPDP Act 2023 consent notice requirements (`Requires Institutional Authorization`).
- **`OQ-006`:** Phase 09 AI/RAG prototype inference hosting choice (Project Owner technical decision).
- **`OQ-007`:** Institutional pilot hosting preference (on-premise vs. MeitY-empanelled Indian cloud; `Requires Institutional Authorization`).

### New Research-Driven Open Questions (`OQ-008`–`OQ-016`)

| ID | Domain | Open Question | Required Resolution Path | Status |
|---|---|---|---|---|
| `OQ-008` | Admissions Integration | How are finalized applicant records currently transferred from Gujarat's `GCAS` portal into `MSU-IS` (API, batch CSV, or manual entry)? | University Authority Confirmation | Requires Institutional Authorization |
| `OQ-009` | Platform Coexistence | What is MSUB's institutional roadmap between `MSU-IS` (in-house), `MKCL Digital University`, and `Samarth eGov` (all three appear on official pages)? | University Authority Confirmation | Requires Institutional Authorization |
| `OQ-010` | Identity & Security | Does `MSU-IS Vidhyarthi` or internal staff portals enforce MFA, password complexity, or single sign-on behind login? | University Authority Confirmation (do not probe) | Requires Institutional Authorization |
| `OQ-011` | Policy Governance | Where is the authoritative text of MSUB's `ICT Policy` and `Website Policy` published, given `/ICT_Policy` rendered empty statically? | Additional Public Research / Authority Confirmation | Open |
| `OQ-012` | Examination & ABC | Is MSUB already depositing semester credits into the UGC Academic Bank of Credits (ABC/NAD) via automated batch/API uploads? | Additional Public Research / Authority Confirmation | Open |
| `OQ-013` | Library Integration | Which exact version of `INFLIBNET SOUL` is deployed across Smt. Hansa Mehta Library vs. faculty libraries, and does it expose a read-only OPAC/Z39.50/REST endpoint? | Technical Validation / University Librarian | Open |
| `OQ-014` | Scholarship Currency | Have DSW scholarship eligibility thresholds (`₹3.5 lakh` income, `55%` marks) or the `msubaroda.ac.in/dsw` online process changed since the `2020–21` figures published on `/Scholarship`? | Additional Public Research | Open |
| `OQ-015` | Placement & SRS Scope | Should MSU DI `v1.1.0` add dedicated requirement IDs (`FR-PLACE-001` for OCAS/Placements and `FR-CRED-001` for `ePramanPatra`/WES) to `MASTER_SRS.md`? | Project Owner Decision (Divyesh Bambhaniya) | Open |
| `OQ-016` | Privacy & Legal | What institutional data-processing agreement and DPDP Act 2023 Data Fiduciary disclosures are required before any pilot involving real student records? | Legal Review | Requires Institutional Authorization |

---

## 15. Limitations

1. **Public-Surface Visibility Only:** Login-gated portals (`MSU-IS Vidhyarthi`, `ePramanPatra`, `GCAS` applicant dashboard, `Hostel` post-login, `Moodle`) and LAN-only internal systems (`MEP`, `Payroll`, `Audit & Accounts`) could not be inspected; internal capabilities may be more advanced than public pages suggest.
2. **Static HTML Browsing Constraints:** Server-rendered/static content was verified via `google:browse`; client-side JavaScript counters (several rendering `0`) and interactive modal flows were not executed in an interactive browser.
3. **PDF & Sub-Portal Depth:** Four official pages (`SRC-016`–`SRC-019`, including the 2025 Hostel Rules PDF) were verified via official domain search snippets rather than full document downloads; individual faculty sub-sites (all 14 faculties) were not exhaustively crawled in Task `001`.
4. **Point-in-Time Snapshot:** All observations reflect publicly observable state on **`2027-01-01`** and may change as the university updates portals or circulars.

---

## 16. Recommended Next Research Tasks

1. **`WP-001-TASK-002` — Public Ordinance & NEP-2020 Academic Rule Extraction:** Systematically catalog public examination ordinances (`O.195`, `O.282`, `O.286`) and NEP-2020 credit-progression circulars linked on `SRC-004` to inform synthetic academic rule modeling in Phase 05/06.
2. **`WP-001-TASK-003` — Faculty-Level Digital Touchpoint Audit (Sampling):** Passively inspect 3–4 representative faculty pages (e.g., Technology & Engineering, Commerce, Science, Arts) to identify faculty-specific variations in circulars, attendance, and T&P workflows.
3. **`WP-001-TASK-004` — National DPI & Open-Standards Interface Spec (`E3`):** Document public technical specifications for UGC ABC/APAAR/NAD data formats and Samarth eGov module boundaries so MSU DI's adapter contracts align with Indian higher-education standards.
4. **SRS Baseline Sync (Owner Decision `OQ-015`):** Decide whether to promote `MOD-14` (Placements/OCAS) and `MOD-05` (Digital Credentials) into explicit `FR-*` IDs before starting Phase 04/05 coding.

---

## 17. Final Research Assessment

This Master Research Register establishes an **evidence-backed, ethically bounded baseline** of The Maharaja Sayajirao University of Baroda's publicly observable digital ecosystem as of `2027-01-01`.

- **Key Strategic Takeaway:** MSU DI should **not** be framed as replacing a "zero-digital" campus; MSUB already operates a multi-system digital ecosystem (`MSU-IS`, `ePramanPatra`, `MKCL`, `GCAS`, `ADEPTSTATION Hostels`, `SOUL`, `Moodle`, and LAN-isolated `MEP`/`Payroll`/`Accounts`). Instead, MSU DI's highest technical value lies in demonstrating a **unified, security-first, WCAG 2.1 AA, multilingual (English/Gujarati/Hindi), modular-monolith architecture** with **clean adapter boundaries** for state/national DPI (`GCAS`, `ABC/APAAR`, `Samarth`) and **strictly synthetic, verifiable engineering rigor**.
- **Readiness Verdict:** Sufficiently grounded to proceed to **Milestone M1 (Phase 04 — Identity, Authentication, Scoped RBAC & Audit Logging)** on synthetic data while continuing targeted public research tasks in parallel.
