# How to turn a written case into a 30-minute MVP

The exam cases (see `hospitals.md` and `supermarkets.md`) describe global companies with
10 to 15 huge requirements: AI, IoT, blockchain, compliance, multi-country, change
management… You do not build everything. You build **one main thread that works end to end**
and you show that **every requirement** of the case was addressed in some visible way.

## Method (Phase 1, while you write the CONTRACT)

1. **Number the requirements.** Every bullet in «Requirements and Needs» and in
   «Additional Challenges» is an `R1…Rn`. Copy them verbatim, briefly.
2. **Classify each one** into exactly one category:

| Category | Means | How it looks in the MVP |
|---|---|---|
| **Implemented** | Real code with a test | Working endpoint, screen, table or model |
| **Simulated** | Physical world or IoT | `simulator/` (real-time devices, injectable failures) |
| **Mock** | External or legacy system | Simulator mock (`/mock/<id>`) behind an Adapter |
| **Designed** | Organizational, scale-related or regulatory | Diagram or table in the HTML (ITIL, network, risks, change plan) |
| **Out of the MVP** | Does not fit | Note with the reason and the next step |

   The goal is that no requirement is left without a category and that, at a minimum, AI, IoT
   and security are **implemented or simulated**, not just designed.
3. **Choose the main thread:** a flow that crosses the largest number of requirements:
   IoT device (simulated) → ingestion in the backend → DB → rule or AI → alert or
   recommendation → ITIL incident → executive dashboard. Everything else hangs off that flow.
4. **Global scope is modeled with labels:** `region`, `pais`, `sede`, `tienda`, `idioma` and
   `moneda` as columns or labels, plus a selector in the dashboard. It is not deployed in
   several countries: it is shown in the network or infrastructure diagram.
5. **`cobertura` block** in the «Coverage» section of the HTML, with `R#`, requirement,
   category, where (file, endpoint or diagram) and course/video. It is the first thing the
   reader of the case evaluates.

## Quick recipes (each fits in 5–10 min of an agent)

| Case need | Minimum real recipe | Courses |
|---|---|---|
| AI / deep learning / prediction | Forecast by exponential smoothing or linear regression by region or site, with a metric (MAE/MAPE) in temporal validation. If there is no data, synthetic data is generated with the simulator. It explains why a deep model would be the next stage. | AI 02–04, Data Analysis 04–07, Intelligent Systems |
| Triage or prioritization | Risk score with logistic regression (coefficients trained with synthetic data) plus safety rules, showing the explanation of each factor: the API returns `variable`, human `etiqueta` and `aporte` in percentage points of probability (score with the factor − score with the factor at its reference value), never log-odds | AI 04, Intelligent Systems 01 |
| Bias and algorithmic ethics | A test that compares the model metric between groups (sex or region) and fails if the difference exceeds a threshold; table in the HTML | Human Factors 08, Security 08 |
| Optimization (beds, operating rooms, staff, transport) | Greedy or priority-based algorithm with constraints, with a test. M/M/c queue for sizing. | Metrics 05–06, Real Time 04 |
| Prescriptive / replenishment | Reorder point and safety stock; order suggestion calling the ERP mock | Metrics, Engineering Economics |
| Sustainability / carbon footprint | `CO2 = km × L/100km × factor (2.68 kg CO2/L diesel)` per route, plus a waste KPI (expired or discarded units) | Strategic Planning 07 (BSC/OKR) |
| Big Data / sentiment analysis | es/en lexicon over posts from the `redes-sociales` mock, with an aggregate by region; batch ingestion into a fact table | BD2 06–10 (NoSQL/columnar) |
| Blockchain / traceability / audit | **Append-only** table chained with SHA-256 (`hash = sha256(prev_hash + payload)`), endpoint `/verificar` that detects tampering and optional anchoring to the `nodo-blockchain` mock | Security 06 and 10 |
| Consents / who saw what | Consents table and access log (user, resource, when, purpose) written in the same transaction as the read | Security 03, Risks 04 |
| GDPR / HIPAA / PCI / environmental regulation | RBAC, encryption in transit, minimization and pseudonymization in the research export, and a «standard → control → where» table | Risks 04, Security 08 |
| Interoperability (HL7/FHIR, ERP, legacy systems) | Adapter that translates the mock resource (`ehr-legado-fhir`, `erp-proveedor`) to its own model, with a mapping test | Architecture 04 and 12 |
| Omnichannel / reminders / teleconsultation | Endpoint that schedules and fires the `sms-recordatorio` or `teleconsulta` mock (Observer pattern or queue) | Collaboration Software 07 |
| Multilingual / multicultural | es/en i18n in the frontend (JSON dictionary) and preferences by profile or region | — |
| Executive dashboards | KPI screen with filters by region: stock, stockouts, incidents and SLA, CO2, occupancy | Strategic Planning 07 |
| Cybersecurity / resilience / DRP | Rate limiting, security headers, DB backup with `pg_dump` and a tested restore script, RTO and RPO in the ITIL table | Security 07 and 09 |
| Migration / modernization (cloud, legacy) | Inventory with discovered dependencies (NetFlow or CMDB mock); 6R decision (retire, retain, rehost, replatform, refactor, replace) with explainable rules; waves by dependencies where the **first wave is a low-criticality, low-risk pilot** and risk and criticality also order **between** waves (not only break ties); canary 0→10→50→100 % with a health gate (error and p95 against the source) and automatic rollback that opens an incident; DR (RTO/RPO) of the migrated systems, not only of the tool's DB | Architecture 04, 07 and 11, IP Technology 09, Risks 08–09, Security 09 |
| Change management / training | **Designed**: brief plan in the HTML (ITIL Transition, RACI, communication); not coded | Project Development, Human Factors |
| Economic or political risks | **Designed**: risk matrix (probability × impact, ALE) in the HTML | Risks 07–09, Engineering Economics |

## Case 1 · International supermarkets (`supermarkets.md`)

**Simulator preset:** `assets/simulator/presets/supermarkets.json`. It has:
- 24 shelves with a weight or stock sensor (inventory with Poisson sales and replenishment);
- 8 cold rooms;
- 4 LoRaWAN gateways;
- customer counters;
- 3 trucks (consumption telemetry);
- mocks: supplier ERP, payment, social networks, blockchain node and exchange rate.

**Main thread:** the IoT shelf reports the stock (MQTT or HTTP) → the API stores it → the
forecast by store and category estimates demand → if the projected stock falls below the reorder
point, an order is suggested and sent to the ERP (mock) → the batch is recorded in the hash
chain (traceability) → the executive dashboard shows stockouts, waste and the
CO2 of routes by region. When a cold room goes out of range, an ITIL incident
with an SLA is opened.

| R | Requirement | Category | Where |
|---|---|---|---|
| R1 | AI for multi-regional and multicultural demand | Implemented | `analitica/` forecast by region and category, with MAPE |
| R2 | Sustainable supply chain | Implemented | CO2 KPI per route (simulated trucks) and waste KPI |
| R3 | Predictive and prescriptive analytics | Implemented | Forecast plus replenishment suggestion |
| R4 | Personalization by local preferences | Implemented (minimum) | Assortment suggested by region based on sales and sentiment |
| R5 | Real-time IoT | Simulated | Simulator: shelves, cold rooms and gateways (live panel) |
| R5b | Blockchain for transparency | Implemented + mock | Hash-chained ledger with SHA-256 and `/verificar`, plus the `nodo-blockchain` mock |
| R6 | Big Data and sentiment | Implemented | es/en lexicon over the `redes-sociales` mock |
| D1 | Environmental regulations by country | Designed | Standard → control table by country |
| D2 | Economic or political risk | Designed + mock | Risk matrix; the `tipo-cambio` mock feeds prices in local currency |
| D3 | Multilingual and multicultural | Implemented | es/en i18n |
| D4 | Global logistics and suppliers | Mock + designed | Supplier ERP (mock) and integration diagram |
| D5 | Reports and executive dashboards | Implemented | KPI screen with a filter by region |

## Case 2 · Global hospital network (`hospitals.md`)

**Simulator preset:** `assets/simulator/presets/hospitals.json`. It has:
- 12 vital-sign monitors (ICU, emergency and inpatient, in 4 sites);
- 10 wearables for patients at home (battery, BLE and packet loss);
- 5 glucometers;
- 4 infusion pumps (PID);
- vaccine refrigerators;
- emergency arrivals (Poisson);
- mocks: legacy FHIR EHR, laboratory, teleconsultation, SMS and immutable registry.

**Main thread:** the monitor or wearable transmits the vital signs in real time → the
API ingests them → the rule plus a risk score (logistic regression, with its
explanation) detects deterioration → an alert to staff and a prioritized ITIL
incident are generated → the triage queue is reordered → the dashboard shows occupancy, the
emergency saturation forecast by site and the SLAs. Every read of a record goes into the
chained access log and respects consent.

| R | Requirement | Category | Where |
|---|---|---|---|
| R1 | AI: occupancy, triage and diagnostic support | Implemented | Arrival forecast by site and explainable triage score; diagnostic support remains designed |
| R2 | Optimization of operating rooms, beds and staff | Implemented (minimum) | Greedy assignment of beds or operating rooms with constraints, and M/M/c in the emergency department |
| R3 | Omnichannel care and personalization | Implemented + mock | Appointments and reminders (SMS mock), teleconsultation (mock) and language preference |
| R4 | Medical IoT and wearables in real time | Simulated | Simulator: monitors, wearables, glucometers and pumps, with early alerts |
| R5 | Unified data platform | Implemented (minimum) | FHIR-like model (Patient and Observation) and pseudonymized export for research |
| R6 | Traceability and trust (blockchain) | Implemented + mock | Access and consent log chained with SHA-256, plus `blockchain-auditoria` |
| D1 | GDPR, HIPAA and local laws | Implemented + designed | RBAC, consent, pseudonymization and a standard → control table |
| D2 | Equity and bias | Implemented | Score parity test between groups |
| D3 | Interoperability and migration | Mock + implemented | FHIR Adapter from `ehr-legado-fhir`; progressive migration in the diagram |
| D4 | Change management and training | Designed | ITIL transition plan and RACI |
| D5 | Cybersecurity and continuity | Implemented + designed | Hardening, tested backup and restore, RTO and RPO, and DRP in the HTML |

## If the case is a different one

Apply the same method. If the case mentions devices (sensors, machines, vehicles,
medical equipment, tills, readers, robots, meters or drones), start from the closest preset or
from `assets/simulator/devices.json` and adjust `dispositivos` and `mocks`. For a fleet,
use `"cantidad"` with `"etiquetas"`.
