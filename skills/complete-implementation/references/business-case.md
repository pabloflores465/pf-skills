# Complete business case (45 min, before implementing; updated at the end)

Formal document in Spanish, in Word (`.docx`) and PDF, to present the case before a committee
(private exam). It defends an investment decision with numbers: **what is recommended to do,
how much it costs, what it returns, what risks it has and how it is executed**. It relies on what was
implemented (repo, diagrams, tests and screenshots) as proof of feasibility.

Sources per section: the summaries in `MV/references/summaries/` (cite `[Course NN]` in the
draft; in the final document they become APA references at the end, see "Citations").

## Version 1 (design) and final version

- **v1, before implementing.** It comes from the case, the CONTRACT and agent D's diagrams. It sets the document's thesis:
  quantified problem, solution, finance, risks, plan and KPIs with a goal.
  Any data that only exists at implementation time goes as `[pendiente: what data and where it comes from]`;
  for example, `[pendiente: p95 of POST /api/pedidos measured in the load test]`. It is never
  made up.
  **Only** what the implementation will measure is `[pendiente: …]`. An external data point that nobody
  will measure today (real IT budget, approval from a DPO, real inventory of
  applications) is not a pending item: it is an **assumption** with a conservative estimate and its source
  or reasoning, in the assumptions table. Otherwise the document never reaches 0 warnings.
- **Final, at the close.** All `[pendiente: …]` are replaced with what was measured (`REPORT.md`,
  `/metrics`, tests), the real screenshots and the corrected diagrams are added, and whatever the
  implementation changed is adjusted. If a goal was not achieved, the
  document says so and explains how it would be reached; the data is not adjusted. It is delivered with 0 warnings.

## Format (applied by `build_document.py`; you only write Markdown)

- Cover: UNIS logo **in color** centered, Universidad del Istmo, Facultad de Ingeniería, Ingeniería
  en Sistemas y Ciencias de la Computación, solution title (without the label "Business case"), subtitle,
  case, author, student ID, place and date. Data in `SK/assets/author.json`; **do not write them in the
  Markdown**.
- Letter size, 2.54 cm margins, Times New Roman 12, 1.5 line spacing, justified; numbered
  headings (1, 1.1, 1.1.1); tables and figures numbered with the title above and the note below (APA 7);
  automatic table of contents; header with the short title and page number.
- Indicative length: **35–55 pages** without appendices (≈ 9,000–14,000 words), including the technical design chapter. Professional
  prose, in the third person or impersonal, no bare bullet lists without explanation: every table and
  figure is introduced and interpreted in the text ("As Table 5 shows, …").
- Page breaks: every level-1 section starts on a new page and short tables
  (≤ 15 rows) are never split (they move whole to the next page with their title and note); in long ones the header appears only once (it is not repeated on the next page).
  `[[BREAK]]` is only needed before a **subsection** (never before a level-1 heading, which already
  starts a page; the generator ignores breaks that would leave a blank page). Put it before a subsection that is better read in one go (financial
  indicators, scenarios, risk register, RACI) or before a large figure, so
  that a heading does not end up alone at the foot of a page.
- Supported Markdown: see the header of `build_document.py`. Use `{-}` in headings without a
  number (Executive summary, References, Appendices).

## Mandatory structure

`[[INDEX]]` goes at the beginning. Each section states its sources.

| # | Section | What it must contain | Sources |
|---|---|---|---|
| — | **Executive summary** {-} (1–1.5 pages, written at the end) | Problem in figures, solution, total investment, NPV, IRR, B/C, payback, main risks and an **explicit recommendation** (approve / approve with conditions / do not approve) | The whole document |
| 1 | **Introduction** | Purpose of the document, scope of the analysis, methodology (how it was estimated: assumptions, sources, MVP/implementation as proof) | Technology Business Administration 03 (business case structure) |
| 2 | **Context and current situation** | Organization, current processes, legacy systems, stakeholders; **PESTEL** and **SWOT** in tables; market reality (if Guatemala/LatAm applies: Entrepreneurship and Guatemalan Reality) | Strategic Planning 04; Entrepreneurship 01–03; General Systems Theory |
| 3 | **Problem and opportunity** | Case problems quantified (baseline with explicit assumptions: hours, costs, waiting times, incidents), root causes (problem tree in a table), cost of doing nothing | Case; Systems Metrics, Modeling and Simulation (M/M/c queues for waiting times) |
| 4 | **Objectives** | General objective; **SMART** specifics; strategic alignment (mission/vision); **OKR** and/or **BSC** with 4 perspectives | Strategic Planning 03, 07 |
| 5 | **Scope** | Includes / excludes, assumptions, constraints (regulation, budget, time), stakeholders with a power-interest matrix | Project Development 1 03–04 |
| 6 | **Alternatives evaluated** | At least 3: **do nothing**, buy/SaaS or adapt, build (the proposal); weighted criteria matrix (cost, time, risk, fit, scalability) and **NPV of each alternative** at the MARR; portfolio decision (6 R: retain, replace, rationalize, refactor, renew, retire) per legacy system | Engineering Economics 08–10; Technology Business Administration 03 |
| 7 | **Proposed solution** | **Full development of the solution at the architecture and infrastructure level** (subsections 7.1–7.8 of "Level of detail"): value proposition and canvas, logical architecture, capabilities per module, data and integration (industry standards, e.g. HL7/FHIR, ISO 20022, EDI), infrastructure and network, security, continuity and **demonstrated feasibility** with measured results, with no files or code | Systems Architecture; Systems Analysis, Design and Manufacturing; IP Technology; Telecommunications Networks; Strategic Planning 05; CONTRACT, diagrams and project REPORT |
| 8 | **Technical design of the solution** | **Everything the architecture HTML covered**, at the architecture and infrastructure level and with no files or code (detail in "Technical design chapter"): end-to-end journey, components, data, services and patterns, user experience, infrastructure and deployment, **network** (Packet Tracer-style physical topology with flows, WAN, **VLSM table** from `vlsm_table.py` and ACL), IoT and simulation, ITIL, security, coverage of the case and of the courses. Each subsection with its figure or table | All technical courses; agent D's diagrams; CONTRACT |
| 9 | **Financial analysis** | Assumptions (table with the source of each figure), MARR (WACC if there is a capital structure), investment (CAPEX), fixed and variable operating costs (OPEX, with its driver), quantified benefits (savings, revenue, avoided costs), **cash flow**, NPV, IRR, B/C, simple and discounted payback, **sensitivity**, **scenarios** and break-even point. **All tables come from `finance.py`**; do not write figures by hand | Engineering Economics 03–12; Technology Business Administration 05 (financial management of services) |
| 10 | **Risk analysis** | Risk register (≥ 10): probability, impact, **exposure = P × I**, response (avoid, transfer, mitigate, accept), owner; security risks quantified with **SLE, ARO and ALE**; project, operations, adoption, regulatory and ethical risks | Risk Analysis and Management 07–09; Project Development 1 09; Technology Business Administration 03 |
| 11 | **Regulatory compliance and ethics** | Standards that apply to the case according to its industry and countries (e.g. GDPR, HIPAA, PCI DSS, SOX, local data protection law, ISO 27001) → control → where it is implemented; privacy (consent, anonymization, data subject rights); ethics and bias if there is AI (committee, explainability, fairness metrics) | Risk Analysis and Management 04; Security; Artificial Intelligence; Human Factor 08 |
| 12 | **Implementation plan** | Methodology (hybrid: predictive for the infrastructure phase and Scrum for the product), **WBS** in a table, schedule by phases with milestones and **critical path**, budget by phase, team and **RACI matrix**, exit criteria for each phase, progressive migration plan if there are legacy systems | Project Development 1 04–08; Project Development 2 05–08 |
| 13 | **Change management and human factor** | Impact per stakeholder group, training plan (by role, hours, modality), communication, handling resistance, adoption indicators, staff well-being | Human Factor 05–07; Collaboration and Productivity Software |
| 14 | **IT operations and governance** | Service catalog (utility and warranty), SLA/OLA/support contracts, incident management, continuity and DRP (**RTO/RPO**), observability, operational cybersecurity | Technology Business Administration 01–07; Security; IP Technology |
| 15 | **Success indicators** | KPIs with baseline, goal, frequency, source and owner; how they will be measured in the platform (real endpoints or dashboards of the project) | Systems Metrics, Modeling and Simulation; Strategic Planning 07 |
| 16 | **Conclusions and recommendation** | Decision justified with the indicators, conditions for approval, immediate next steps (30-60-90 days) | Everything |
| — | **References** {-} | APA 7: bibliography of the courses (books and standards cited in the summaries) and the applicable standards | See "Citations" |
| — | **Appendices** {-} | A. Traceability requirement → capability → how it was verified (table, no paths). B. Complete financial assumptions. C. System screenshots and remaining diagrams (ER, states, WAN). D. Link to the private repository; ports, accesses and how to run the system | Project |

## Charts before tables

A committee understands a chart in seconds and a table in minutes. That is why:
- **Explain with varied charts** (`SK/scripts/charts.py`, one JSON specification per chart in
  `OUT/business-case/charts/`). Tables are left only for what is read row by row:
  assumptions, VLSM, ACL, summarized risk register, standards → control.

| What you want to show | Chart (`tipo`) |
|---|---|
| Cash flow and cumulative | `barras` with `linea` (generated by `finance.py --charts`) |
| From investment to NPV | `cascada` (value bridge; generated by `finance.py`) |
| Sensitivity | `tornado` (generated by `finance.py`) |
| Scenarios or alternatives by NPV | `barras` |
| Compare alternatives by criterion | `radar` |
| Composition (investment by phase, costs by category) | `dona` or stacked `barras` |
| Trends (demand, shrinkage, adoption, KPI vs. goal) | `lineas` (with `area`) |
| Schedule and milestones | `gantt` |
| Problems or benefits by size | horizontal `barras` |

- **A matrix is drawn as a matrix**, never as a table:
  - risks → `matriz_riesgo` (5 × 5 heat grid with the risks placed);
  - power-interest and other 2 × 2 → `cuadrantes`;
  - SWOT → `foda`;
  - responsibilities → `raci` (R/A/C/I letters in colors).
  
  `build_document.py` warns if it finds a "matrix" in a table or if there are more tables than figures.
- **Orientation:** a wide chart or diagram (≥ 1.6:1, such as the Gantt or the WAN) goes only on a
  **landscape page**, automatically. Force it with `![…](img/x.png){horizontal}` or
  avoid it with `{vertical}`. A wide table can go landscape with `Tabla: title {horizontal}`.
  The section heading that comes right before travels with it.
- Each chart is presented in the text before it appears and interpreted afterwards: what it shows and
  what decision it supports.
- **Do not shrink the figures to save pages**: a chart's text must be legible at ≥ 9 pt.
  Leave the default width (16 cm). `build_document.py` does not go below 15 cm for a wide chart
  or 12.5 cm for a square one; to save pages, condense text or move detail to the appendices.

## Level of detail: architecture and infrastructure, not code

The reader is a committee, not a developer:
- **Never** mention files, folders, paths, test names, functions, endpoints or
  commands (`backend/…`, `test_…`, `POST /api/…`, `make smoke`). Say what the component does and
  what was verified: "the orders API", "the end-to-end tests of the replenishment flow
  (21 of 21 passed)".
- The code lives in the repository. Appendix D only gives the link, how to run the system and the
  accesses.
- `build_document.py` warns if the body mentions more than 3 files, paths or tests.

**Section 7 develops the solution** (with 8, technical design, and 9, financial, they are the longest):
- 7.1 vision and value proposition (Value Proposition Canvas and Business Model Canvas);
- 7.2 **logical architecture**: layers and components, what each one does and why that style
  (microservices, events, layers), with its diagram;
- 7.3 **functional capabilities**: one paragraph per business module (what case problem
  it solves, how it works at a high level, what it decides or automates, what indicator it moves);
- 7.4 **data and integration**: high-level data model, data platform, integration
  with legacy systems and third parties (industry standards, events, API), data quality and governance
  of the data;
- 7.5 **infrastructure**: cloud and regions, sites and edge (edge/IoT), **network** (WAN and
  type-site topology, VLAN segmentation, VPN and SD-WAN, with their figures), containers and
  orchestration, environments;
- 7.6 security by design (identity, encryption, segmentation, auditing) and compliance;
- 7.7 scalability, availability and continuity (replicas, RTO/RPO, observability);
- 7.8 **demonstrated feasibility**: what of the functional prototype proves it, with the measured
  results (no file names).

## Technical design chapter (section 8: everything the HTML covered)

This skill does not deliver the mvp-videos HTML: its full content lives here, explained for the
committee, with agent D's figures and calculated tables. One subsection per topic, each with its
figure or table and a paragraph that interprets it:

| Subsection | Content | Figure or table |
|---|---|---|
| 8.1 End-to-end journey | The primary flow step by step: what happens, in which component and what data travels | UML sequence of the primary flow |
| 8.2 Component architecture | Architectural style and why; components and how they communicate; the 5 key decisions (summarized ADRs) | Components (C4) and architecture map |
| 8.3 Data model | Main entities, relationships, integrity (keys, constraints, deletion), transactions, retention and backup | ER |
| 8.4 Services and patterns | Backend layers, services per module (what each offers, no paths), authentication and roles, design patterns with the problem they solve | Classes with patterns; authentication sequence |
| 8.5 User experience | Screens per role, navigation, states of each view, accessibility and languages | Navigation activity; screenshots |
| 8.6 Infrastructure and deployment | Containers and networks, environments, CI/CD, observability, backup and recovery (RTO/RPO) | Deployment; DRP table |
| 8.7 Network | Type site: equipment, VLANs, links and flows; WAN between sites, cloud and VPN/SD-WAN; addressing; access rules; service ports | **Packet Tracer-style physical topology** with flows; WAN topology; **VLSM table** (`python3 -I SK/scripts/vlsm_table.py <block> "<subnet>:<hosts>,…"`); ACL table (permit/deny) |
| 8.8 IoT and simulation | Device fleet (type, quantity, what it measures, range, frequency), how it is simulated and what failures can be triggered | Fleet table |
| 8.9 Service management (ITIL) | Catalog (utility and warranty), SLA/OLA/support contracts, incident life cycle | ITIL activity; incident states |
| 8.10 Security | Standard → control → component; OWASP Top 10 | Tables |
| 8.11 Coverage | Every case requirement → capability → status (Implemented, Simulated, Mock) and every course → what it contributed | Tables |

Ports and accesses (demo users, password `123456`) go in appendix D, not here.

## Content rules

1. **Numerical consistency.** Investment, NPV, IRR, B/C and payback appear the same in the
   executive summary, in section 8 and in the conclusions. They are copied from `finance.md` /
   `finance.json`. At the end: `grep` every figure in the document.
2. **Explicit and defensible assumptions.** Every benefit says where it comes from ("reduce waiting
   time by 20 % according to the M/M/c model with λ = 12/h and c = 4; 1 h of operator = USD 18").
   Prefer conservative estimates and say so. Never invent sources or studies.
3. **Viable with margin**, but honest: if the base NPV is negative, adjust the scope (by phases,
   fewer units or markets at the start) or recommend not approving; do not force the numbers.
4. **Currency and horizon**: the case's (or USD if multinational; GTQ if Guatemala), horizon
   of 5 years unless the case says otherwise, justified MARR (WACC or corporate rate + risk
   premium).
5. **Connect with what was built**, without code: every capability in section 7 says what was
   verified and with what result; screenshots are figures with titles; the indicators in
   section 14 are measured in the platform (say in which dashboard or report, not in which endpoint).
6. **No filler**: no "today, technology…". Every paragraph contributes a data point, a
   decision or an argument.
7. **Citations**: in the text, author-date (APA 7) for books and standards; courses are cited as
   course material: "(UNIS, Engineering Economics, 2024)". Do not cite URLs you have not verified.

## Split between agents (v1: 25 min of parallel writing)

Each agent writes **its file** `OUT/business-case/sections/NN-<id>.md` (only its level-1
headings and what hangs from them) and reads: the case, `OUT/CONTRACT.md`, this file and the
summaries of its sources (at the close, also `OUT/REPORT.md` and the tests).

| Agent | Sections | Also |
|---|---|---|
| B1 Strategy | 1, 2, 3, 4, 5 | Quantified baseline of the problem (problems by size in horizontal `barras`); SWOT as `foda`; brief PESTEL; OKR/BSC |
| B2 Finance | 6, 9 | Writes `OUT/business-case/assumptions.json`, runs `finance.py … --charts OUT/business-case/charts` (cash flow, value bridge, sensitivity and scenarios as charts) and pastes only the essential tables (assumptions and indicators); NPV of each alternative with the same script (one JSON per alternative) |
| B3 Solution and operations | 7, 14, 15 | Figures: the diagrams exported in `OUT/business-case/img/diagram-*.png` (see `img/diagrams.json`): use cases, components, classes, sequence, deployment and **physical network topology** in section 7; ITIL activity in 13. Plus 2–3 screenshots of the system |
| B5 Technical design | 8 (everything the HTML covered) | Uses agent D's figures (`img/diagrams.json`), runs `vlsm_table.py` for the VLSM table and writes 8.1–8.11 according to "Technical design chapter" |
| B4 Risk and execution | 10, 11, 12, 13 | Risk heat matrix (`matriz_riesgo`) plus a short register with ALE; WBS; schedule as `gantt`; RACI as `raci`; power-interest as `cuadrantes`; training |

You (the main agent): executive summary, 16, references and appendices; merge
(`cat sections/*.md > business-case.md` with `[[INDEX]]` at the beginning), build, review and
publish.
