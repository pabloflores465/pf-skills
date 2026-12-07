<!-- hash: db718e6d3ef6 -->
# Technology Company Management (summary)

## 01 - ITIL: what it is, what it is for and the service life cycle
**Key concepts**
- ITSM = discipline for delivering IT as a service (help desk, tickets, reports); ITIL = best practices that describe how to implement ITSM (governance, templates, processes, metrics, standards).
- Reasons for ITIL: governance and alignment with the business, continuous improvement, TCO (Total Cost of Ownership) and ROI (Return on Investment), outsourcing/insourcing, change management.
- Life cycle: Strategy (which services and why) → Design (how) → Transition (test and release) → Operation (operate and monitor) → CSI (continuous improvement; voice of the customer).
- Focus processes: service catalog, change management, assets and configuration, release and deployment, incidents/events/continuity.
- Context: SDLC with Scrum/agile and testing before releasing; DevOps = culture + practices + tools for delivering at high speed.

**Rules applicable to the product**
- Test and validate every change before releasing it (Transition phase).
- Monitor the service in production and log incidents (Operation phase).
- Collect customer feedback (surveys) and turn it into planned improvements (CSI).
- Control changes, releases and configurations with a defined process.

**Suggested artifacts**
- Table of activities classified by life-cycle phase (Strategy/Design/Transition/Operation/CSI).
- Justification of the TCO and ROI of the service.

## 02 - Service Strategy: governance, suppliers and value (utility and warranty)
**Key concepts**
- Purpose: define the provider's perspective, position, plans and patterns; "strategy defines the requirements, not the other way around".
- Components: service architecture, voice of the customer and Kano model, efficiency, effectiveness, competence (Lean, Six Sigma in the long term).
- Governance: directions, policies and rules; roles and responsibilities; measurement and reporting; corrective actions.
- Suppliers: Type I internal, Type II shared services unit, Type III external (outsourcing).
- Value = utility (what the customer gets: functionality, "does it serve?") + warranty (how it is delivered: availability, capacity, continuity, security, "does it work when I need it?"). Both are needed.

**Rules applicable to the product**
- Derive the requirements from the strategy and the defined business outcomes.
- Define for each service its utility (functions) and its warranty (availability, capacity, continuity, security) explicitly.
- Treat frequent outages as value destruction: functionality does not compensate for a failed warranty.
- Identify the type of each supplier (own team = Type I; external cloud = Type III).
- Assign roles and responsibilities, and measure and report compliance with policies.

**Suggested artifacts**
- Utility vs warranty table for the product (e.g. wallet: send/receive/pay vs availability, security, capacity at peak, continuity).
- Classification of suppliers by type.

## 03 - Service portfolio management, risks and business case
**Key concepts**
- Portfolio = complete set of managed services (what exists, what is in the pipeline, where the money goes).
- Activities: initiate → define services and investment → analyze (success/failure, demand, finances) → approve → approve change proposals and issue the charter.
- Decisions: retain, replace, rationalize, re-factor, renew, retire.
- Risks: identify (brainstorming, without quantifying) → analyze (impact and probability) → manage (periodic reviews). Qualitative = words; quantitative = numerical value.
- Exposure = probability × impact (e.g. 0.40 × Q50,000 = Q20,000).
- Business case: introduction, methods and assumptions, business impact, risks and contingencies, recommendations; then the project charter.

**Rules applicable to the product**
- Maintain a risk register with probability, impact and exposure = P × I, sorted by exposure.
- Periodically review that the mitigation actions were executed and work.
- Decide explicitly, for each service or module, one of the 6 Rs (eliminate duplicates = rationalize).
- Justify each investment with a business case before the charter.

**Suggested artifacts**
- Risk exposure calculation (P × I).
- Business case with its 5 sections.
- Portfolio decision table (6 Rs).

## 04 - Demand management: PBA and user profiles
**Key concepts**
- Purpose: understand, anticipate and influence demand; work with capacity management; establish whether demand exists.
- PBA (pattern of business activity): frequency, volume, location and duration are recorded; each service has its PBA.
- User profile = demand pattern that contains one or more PBAs (e.g. sales: contacting customers, taking orders, invoicing).
- Peaks: SAT (taxes), IGSS at year end, telephone systems.
- Activities: identify sources and forecast, identify PBAs and profiles, activity-based management, differentiated offerings.
- Example: 120 tickets/2 h = 60/h vs 40/8 h = 5/h → peak 12 times higher.

**Rules applicable to the product**
- Document the PBAs of each service with frequency, volume, location and duration.
- Define user profiles and associate each one with its PBAs.
- Size capacity for the measured peak load (per hour), not for the average.
- Mitigate peaks with self-service, proactive notices, staggering of requests and flexible capacity.

**Suggested artifacts**
- PBA table (frequency, volume, location, duration) and user profiles.
- Calculation of peak vs normal hourly load and the ratio between both.

## 05 - Financial management of IT services
**Key concepts**
- Purpose: ensure adequate funds to design, develop and deliver services; make IT an asset.
- Cost types: direct, indirect, capital (it depreciates), operational (recurring maintenance), per service.
- Straight-line depreciation = (cost − salvage) / useful life; tax shield = depreciation × rate (e.g. Q200,000/5 = Q40,000; × 25% = Q10,000).
- Cost-benefit analysis within the business case; B/C ratio = benefit / cost (e.g. 130,000/100,000 = 1.3).
- Activities: budgeting, accounting, charging.

**Rules applicable to the product**
- Classify each cost of the product as capital or operational (infrastructure vs support, licenses, energy).
- Calculate total annual cost = depreciation + operating costs and compare it with benefits (B/C > 1).
- Allocate costs per service to scale capacity according to demand.
- Define the charging model according to agreements with customers.

**Suggested artifacts**
- Cost classification table.
- Calculation of depreciation, tax shield, net benefit and B/C ratio.

## 06 - Service catalog
**Key concepts**
- A single consistent source of information on operational and in-preparation services, available to authorized users; it is part of the portfolio.
- Content: deliverables, prices, contact points, how to order, maintenance.
- KISS: do not overload database columns.
- Views: 2 (business / technical) or 3 (wholesale, retail, support).
- Uses: managers, sales, service desk, users, relative criticality.

**Rules applicable to the product**
- Maintain a single service catalog as the source of truth, with access restricted to authorized users.
- Limit each entry to essential columns: deliverables, price, contact, how to order.
- Review the catalog periodically and retire obsolete services.
- Separate the business view (customer) from the technical view (IT).
- Indicate the relative criticality of each service.

**Suggested artifacts**
- Table or database schema of the catalog.
- View diagram (2 or 3 levels).

## 07 - Service level management: SLA, OLA and SLR
**Key concepts**
- SLA (provider–customer: service, targets, responsibilities); OLA (with an internal area); SLR (customer requirements for a new service); support/underpinning contract (with an external third party).
- Sample SLA: 24/7 with maintenance 2–5 a.m. on weekdays, max. 5 h/week; restore in 2 h, max. 3 unplanned outages/week; P1 2 h, P2 8 h, P3 48 h, P4 planned; max. 100 concurrent users and response ≤ 2 s; disaster: restore in 2 h; desk 8 a.m.–6 p.m.; monthly report, review on the second Monday.
- Frameworks: service-based, customer-based, corporate, customer, service.
- SLR activity: understand the customer → verify whether it is achievable → negotiate an achievable and affordable level → document the SLA and monitor with a traffic light.
- Availability = (service hours − downtime) / service hours (e.g. (163 − 2)/163 = 98.77%, with 168 h − 5 h planned).

**Rules applicable to the product**
- Define an SLA with measurable metrics and targets: availability, restoration time, times by priority P1–P4, concurrent users and response time (e.g. ≤ 2 s).
- Exclude the declared planned maintenance windows from the availability calculation.
- Back the SLA with OLAs for internal areas and support contracts for external providers (cloud).
- Set only targets verified as achievable with the planned capacity.
- Monitor with a traffic light and issue monthly reports of levels vs targets.

**Suggested artifacts**
- SLA table by section (schedule, availability, incidents, capacity, continuity).
- Weekly availability calculation.
- Traffic light dashboard and monthly report.

## 08 - Integrative case: CTO applying ITIL to a digital wallet
**Key concepts**
- 5 CTO tasks (8–12 months): services of the development process, how and why ITIL, preparing for demand (availability and metrics), managing change and configurations, artifacts from all the stages.
- Roles: Board and CTO (approve), Finance, Development with QA, Sales and marketing (demand, PBA), Customer service (incidents, change requests).
- Applied phases: Design defines availability, capacity, continuity and SLA; Transition manages changes and configurations.
- Change management: request → assess impact → approve (Board and CTO) → analyze risks → apply and record; change and configuration database.
- Wallet demand: more movement at the start and end of each month.

**Rules applicable to the product**
- Channel every change through a formal request with impact assessment, approval and risk analysis before implementing.
- Record each change and configuration in a change database.
- Define SLA, availability, capacity and continuity in the design phase.
- Prepare capacity for the peaks at the start and end of the month.
- Include QA in the development team.

**Suggested artifacts**
- Organizational chart with roles and responsibilities.
- Change management flow.
- Artifacts by stage: vision/mission, portfolio, PBA (strategy); specifications, SLA, security policies (design); change plans, impact analysis, configuration reports (transition); procedures and incident reports (operation); performance reports and improvement plans (CSI).

## Application to the MVP
1. Define a measurable SLA: target availability, declared maintenance window, times by priority (P1 2 h, P2 8 h, P3 48 h) and response time ≤ 2 s with maximum concurrent users.
2. Specify the utility and warranty of each main feature; do not release without covering availability, capacity, continuity and security.
3. Pass every change through request → impact → approval → risks → apply, and record it in a change and configuration database.
4. Test and validate each release before releasing it, and monitor incidents in operation.
5. Document PBAs and user profiles and size capacity for the peak hourly load.
6. Keep a risk register with exposure = probability × impact and periodic reviews.
7. Maintain a single, simple service catalog (KISS) with the business view separate from the technical one.
8. Justify the MVP with a business case: capital vs operating costs, net benefit and B/C ratio > 1.
9. Collect feedback (surveys) and incorporate it into the continuous improvement plan.
