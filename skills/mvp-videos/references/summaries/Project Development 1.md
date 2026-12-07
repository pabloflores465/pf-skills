<!-- hash: 531074fcb37f -->
# Project Development 1 — summary

Project management course according to PMBOK 8. Only video 07 has a notice in INDICE.md (syllabus plus general knowledge).

## 01 - What a project is and the triple constraint

**Key concepts**
- PMBOK 8: a project is "a temporary initiative in a unique context, undertaken to create value"; project management is a system for creating value; it produces tangible or intangible deliverables.
- Characteristics: temporariness (defined start and end), unique context, value (organizational change).
- Project vs operations: temporary and unique (launching an app) vs continuous and repetitive (daily help desk); there are gray areas.
- Planning starts from what must be delivered and its criteria (scope), not from the tasks.
- Triple constraint: scope (what do we deliver?), cost (with what resources?), time (with how much time?); 3 variables × 3 states = 27 combinations.
- Change diagnosis: (=, =, +time) accept; (=, =, −time) reject, it risks quality; (=, +cost, =) accept; (=, +cost, −time) accept, paid acceleration; (+scope, =, =) reject, extra work without compensation.

**Rules for a software product**
- Start the MVP plan from the deliverables and their acceptance criteria, not from the task list.
- Evaluate every change request by its effect on scope, cost and time, and record the diagnosis.
- Reject or renegotiate any scope increase that does not bring more cost or more time.
- Do not accept cutting time without adding resources or reducing scope; otherwise quality is lost.

**Suggested artifacts**
- Change request diagnosis table (scope/cost/time → accept/reject).
- Project vs operations table.

## 02 - Life cycles and the structure of PMBOK 8

**Key concepts**
- Life cycle according to scope clarity: predictive (detailed scope, everything planned at the start), iterative (high complexity, frequent changes; prototypes and timeboxing; optimized for learning), incremental (immediate but incomplete delivery; frequent, small deliveries), agile (ambiguous scope; combines iterations and increments).
- PMBOK 8 structure: 5 focus areas (when) → 7 domains (what) → 40 processes (how) → principles (mindset).
- Areas: initiation, planning, execution, monitoring and control, closing. Domains: governance, stakeholders, scope, schedule, finance, resources, risks.
- Products by area: initiation (charter, assumptions log, stakeholder register); planning (plans, requirements, WBS, schedule, budget, risk register); execution (deliverables, quality reports, lessons learned, issue log); monitoring and control (performance, forecasts, change requests, accepted deliverables); closing (final report).
- 6 principles: holistic vision, focus on value, incorporate quality, responsible leader, empowered culture, sustainability.

**Rules for a software product**
- Choose and justify the life cycle according to scope clarity: agile or iterative if it is ambiguous and changes a lot, incremental if delivery is needed soon even if incomplete, predictive only if it is fully detailed.
- Associate each project document with its focus area: the charter in initiation and scope validation (accepted deliverables) in monitoring and control.

**Suggested artifacts**
- Life cycle selection table.
- Areas × domains grid with the products of each area.

## 03 - Initiation: project charter and stakeholders

**Key concepts**
- At initiation: formalize the project and appoint a project manager, identify stakeholders, obtain high-level requirements, document what is known and what is unknown.
- Project charter: document from the sponsor that authorizes the project and gives authority to the project manager; it contains purpose and measurable objectives with success criteria, high-level scope (boundaries, key deliverables), overall risk, milestone summary, pre-approved resources, who approves and signs, exit criteria, project manager and sponsor with their authority, high-level requirements and the list of key stakeholders.
- Power × interest matrix: low/low monitor; low/high keep informed (newsletters, minutes); high/low keep satisfied (1:1 meetings); high/high engage actively (co-create the plan, steering committee).
- Current (C) vs desired (D) engagement: unaware, resistant, neutral, supportive, leading; the gap defines the strategy.
- Communication channels: n(n − 1)/2 (10 stakeholders → 45; 12 → 66).

**Rules for a software product**
- Draft an MVP charter with measurable objectives, success criteria, scope boundaries, milestones, pre-approved budget and exit criteria.
- Keep a stakeholder register with power, interest, current level and desired level, and a strategy per quadrant.
- Calculate the n(n − 1)/2 channels and plan communications based on that number.

**Suggested artifacts**
- Project charter.
- Power and interest matrix and C vs D engagement table.
- Communication channel calculation.

## 04 - Scope: SOW, WBS and traceability

**Key concepts**
- Scope domain processes: plan → collect requirements → define (statement) → structure (WBS) → monitor, control and validate.
- Product scope (what it is, features and functions; measured against requirements) vs project scope (the work to deliver it; deliverables, acceptance criteria, exclusions).
- Scope statement (formerly SOW): product description, deliverables, acceptance criteria, exclusions.
- WBS: level 0 project; 1–2 phases or blocks (control accounts); 3–4 deliverables (nouns); tasks (verbs) are left out of the WBS.
- Traceability matrix: stakeholder ↔ requirement ↔ WBS deliverable ↔ acceptance criterion.
- Online store example: criterion "full payment in max. 3 steps"; exclusion "mobile app and logistics".

**Rules for a software product**
- Write a scope statement with deliverables, measurable acceptance criteria and explicit exclusions.
- Name the WBS deliverables as nouns and leave tasks out.
- Each requirement is traced to at least one deliverable and one acceptance criterion, and each deliverable traces back to a requirement.

**Suggested artifacts**
- Scope statement.
- 3-level WBS.
- Traceability matrix.

## 05 - Schedule I: estimating durations and dependencies

**Key concepts**
- Process: activities (verbs per deliverable) → sequence (logical dependencies) → duration → build (resource and calendar conflicts) → optimize (critical path).
- Dependencies: FS finish-to-start (the most common), SS start-to-start, FF finish-to-finish, SF start-to-finish; every task has at least one predecessor or successor.
- Techniques: expert judgment, analogous, parametric, three-point (triangular), PERT (beta).
- Triangular tₑ = (O + M + P)/3; PERT tₑ = (O + 4M + P)/6 (O = 4, M = 6, P = 14 → 8 and 7).
- Effort = resources × hours/day × days (2 × 8 × 5 = 80 h); duration is calendar time; effort-driven shrinks with more resources (crashing); duration-driven does not (concrete curing, customs); milestones last 0.

**Rules for a software product**
- Estimate each task with three values (O, M, P) and use PERT (O + 4M + P)/6.
- Every task in the schedule has at least one predecessor or successor, with logical dependencies rather than preference.
- Record effort (person-hours) and duration (calendar) separately, and state whether each task is effort-driven or duration-driven.

**Suggested artifacts**
- Activity list with dependencies (FS/SS/FF/SF).
- Triangular vs PERT estimation table.
- Effort → duration calculation.

## 06 - Schedule II: network diagram, critical path and slack

**Key concepts**
- Network diagram: paths from start to finish; path duration = sum of its tasks.
- Critical path = longest path = minimum project duration; slack 0; if a critical task is delayed, the project is delayed.
- Forward pass EF = ES + d; backward pass LS = LF − d; slack = LS − ES = LF − EF.
- If a delay exceeds the slack, the critical path changes (example: 12 days → 14 days).
- Example: paths of 26, 24, 23 and 20 days; critical A, E, F, G, I = 26; slack of D = 2.

**Rules for a software product**
- Calculate and publish the critical path of the MVP plan and the slack of each task.
- Watch tasks with zero slack first; recalculate the critical path when a delay exceeds the slack.

**Suggested artifacts**
- Network diagram with all paths.
- ES/EF/LS/LF table and slack per task.

## 07 - Resources: RACI, effort vs duration and resource calendars
(source: general knowledge)

**Key concepts**
- RACI: R responsible (executes), A accountable (is answerable and approves), C consulted (gives input beforehand), I informed (is kept aware of the result); activities in rows × roles in columns.
- Rules: a single A per activity, at least one R, the A can also be R, no empty rows; errors: two As, no R, no A, too many Cs and Is.
- Effort = resources × hours/day × days; effort-driven duration = effort/(resources × hours/day) (40 h: 1 person 5 days, 2 people 2.5 days).
- Resource calendar: utilization (more than the workday = overallocated) and free time (holidays, vacation, part-time).

**Rules for a software product**
- Each activity or deliverable has exactly one A and at least one R in the RACI matrix.
- No resource is assigned above its workday; check the resource calendar to detect overallocations.
- Calculate the number of people as effort/(duration × hours/day) (80 h in 5 days at 8 h/day = 2 people).

**Suggested artifacts**
- Validated RACI matrix.
- Total and per-person effort calculation.
- Utilization and free-time calendar.

## 08 - Costs: estimation, reserves and baseline

**Key concepts**
- Bottom-up estimation: activity (personnel, materials, equipment, licenses) → deliverable → phase → total.
- Personnel = rate × hours (40 h × Q150 + Q2,500 + Q1,000 = Q9,500).
- Contingency reserve: known risks, after risk analysis, % of the activity (e.g. 5 %), the team uses it without authorization.
- Management reserve: the unknown, 5 %–10 % of the baseline, requires authorization.
- Baseline = estimates + contingency; budget = baseline + management reserve; the baseline only changes with change control.
- Financing: export tasks and dates → cost and payment mode (start, closing, cumulative) → sort and accumulate → cost curve.
- Case: Q50,000 + 5 % = Q52,500 baseline; + 5 % = Q55,125 budget.

**Rules for a software product**
- Estimate the MVP cost bottom-up, including licenses and services.
- Separate the contingency reserve (identified risks) from the management reserve (5–10 % of the baseline, with authorization).
- Do not modify the cost baseline without an approved change request.

**Suggested artifacts**
- Bottom-up cost sheet.
- Baseline → budget calculation.
- Cumulative cost curve and financing requirements.

## 09 - Risks: qualitative-quantitative analysis and responses

**Key concepts**
- Risk = uncertain event or condition that affects time, cost, scope or quality; threat (→ problem) or opportunity (→ benefit); if it has already occurred it is an issue.
- Wording: "If <uncertain event> occurs, the task may <impact>"; incorrect: "there is a risk of finishing late".
- Qualitative: probability (never 0) and impact on an agreed scale; quantitative: days and money, consistent with the qualitative one.
- Rating P × I (scale 1–5): low 1–3, moderate 4–6, high 8–12, extreme 15–25; opportunities carry a negative sign; risk score = sum of threats − opportunities (20 + 9 + 4 − 6 = 27).
- Threat responses: escalate, avoid, transfer (insurance, vendor), mitigate, accept (active with contingency or passive); opportunity responses: exploit, enhance, share, escalate, accept.
- Residual risk (remaining after mitigation) and secondary risk (new, caused by the mitigation); not everything is responded to; each risk has an owner.

**Rules for a software product**
- Write each risk in the form "If <cause>, <task> may <impact>".
- Rate each risk with P × I on an agreed scale, assign a category and calculate the project risk score.
- Assign each risk a response strategy and an owner, and record residual and secondary risks.
- Do not respond to a risk when the response costs more than its impact; accept it explicitly.

**Suggested artifacts**
- Risk register with P, I, P × I, category, response and owner.
- Risk score calculation before and after mitigation (14 → 6).

## 10 - Execution, quality, procurement and closing

**Key concepts**
- Monitoring and control accompanies execution: it measures performance and evaluates changes.
- Quality: plan (standards, metrics and how compliance will be demonstrated) → manage (assurance; quality report) → control (measure, inspect, analyze, correct; measurements and change requests).
- Quality metric = an attribute + how it will be verified; examples: % of tasks on time, failure rate, number of defects, downtime, errors per line of code, customer satisfaction.
- Procurement strategy: make or buy, preferred vendors, contract types, procurement schedule and milestones.
- Documents: execution (deliverables, performance data, quality reports, lessons learned, issue log); monitoring and control (performance, quality measurements, change requests, forecasts, accepted deliverables); closing (final report).

**Rules for a software product**
- Define each quality metric with its attribute, its verification method and its target (e.g. defects per deliverable, downtime).
- Separate the execution of tests and audits (manage) from the inspection and correction of defects (control), and produce a report for each.
- Document a make-or-buy analysis for each external component or service.
- Close with a final report that includes lessons learned.

**Suggested artifacts**
- Quality plan with metrics.
- Make-or-buy analysis.
- Issue log, lessons learned and final report.

## Application to the MVP
1. Define the MVP scope with a statement (deliverables, measurable acceptance criteria and explicit exclusions) and a deliverable WBS.
2. Keep a traceability matrix requirement ↔ deliverable ↔ acceptance criterion; no requirement without a deliverable and no deliverable without a requirement.
3. Evaluate every scope change with the triple constraint; reject more scope without more time or more cost.
4. Keep a risk register with the "If… it may…" wording, P × I, category, response, owner and risk score.
5. Estimate with PERT (O + 4M + P)/6, build the network diagram and watch the critical path and slack.
6. Assign RACI with exactly one A and at least one R per deliverable; do not overallocate anyone.
7. Define verifiable quality metrics (defects, failure rate, downtime) with their measurement method.
8. Budget bottom-up, with separate contingency reserve and 5–10 % management reserve.
9. Document the make-or-buy analysis for each external service or third-party component.
