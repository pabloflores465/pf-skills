<!-- hash: 22bf4370b3d4 -->
# Project Development 2 — summary

Course on agile, predictive and hybrid approaches. No video has a notice in INDICE.md (all are based on class slides).

## 01 - Life cycles and how to choose the right one

**Key concepts**
- Goals per cycle: predictive manages costs (fixed design, final delivery); iterative seeks to correct the solution (present, receive feedback, improve); incremental seeks speed (delivery in parts); agile seeks customer value (small parts and continuous refinement).
- All cycles plan; what changes is how much and when: predictive at the start, iterative in each iteration, incremental in each increment, agile in each sprint.
- Diagnosis in 5 dimensions: requirements (specific or ambiguous), deliveries (final, partial or frequent), changes (is it feasible to incorporate them?), stakeholders (frequent feedback?), risks and costs (appetite and control).
- Stacey matrix (requirements uncertainty × technique): simple (linear approaches), complicated, complex (adaptive approaches), chaos.
- Agile suitability: culture (acceptance, trust), team (size, experience, access to the business), project (changes, incremental delivery, criticality).

**Rules for a software product**
- Choose the MVP life cycle with the 5 diagnosis dimensions and record the decision.
- Use agile or iterative when requirements are ambiguous, changes are frequent and stakeholders can give input every week; use predictive when requirements and budget are closed and there is a single delivery.
- Before adopting agile, verify that the culture, team and access to business representatives are adequate.

**Suggested artifacts**
- 5-dimension diagnosis table.
- Location of the project in the Stacey matrix.

## 02 - Agile Manifesto: 4 values and 12 principles

**Key concepts**
- 4 values: individuals and interactions over processes and tools; working software over comprehensive documentation; customer collaboration over contract negotiation; responding to change over following a plan (both sides are valued, but the left one more).
- Misinterpretations: overcompensation (document nothing, accept EVERY change, do not plan) and minimization (follow processes blindly, reject EVERY change, demand a fixed schedule).
- 12 principles: early and continuous delivery; accept changes even if late; working software every 2 weeks to 2 months; business people and developers together daily; motivated individuals; face-to-face communication; working software measures progress; sustainable pace; technical excellence; simplicity (maximizing the work not done); self-organizing teams; periodic reflection.
- Indicators of non-compliance: rejecting changes because the deadline is near; reporting progress by hours worked; constant overtime and resignations; rigid hierarchies or a single point of contact; errors that repeat without being documented.
- Agile is a mindset that manifests in practices: Scrum, Kanban, XP, Lean, Crystal, FDD, DSDM, AUP, ScrumBan.

**Rules for a software product**
- Deliver working software in cycles of between 2 weeks and 2 months.
- Measure progress by finished, working functionality, not by hours worked.
- Document what is necessary: "in agile we do not document" is overcompensation.
- Avoid constant overtime and maintain a sustainable pace.
- Apply simplicity: do not build what is not needed.

**Suggested artifacts**
- Table of values with overcompensation and minimization errors.
- Checklist of indicators of non-compliance with the principles.

## 03 - Kanban: flow, WIP and metrics

**Key concepts**
- Kan = visual, ban = card; it designs, manages and improves knowledge-work flow systems.
- 3 principles: start with what you do now, improve through evolutionary change, leadership at all levels.
- 6 properties: visualize the flow, limit WIP, manage the flow, make policies explicit, feedback loops, improve collaboratively.
- Board: ideas → proposals (commitment point) → development (in progress / ready) → approval → done; WIP limit per column.
- Lead time = from commitment to delivery (day 2 → day 12 = 10 days); delivery rate = items per period (12 in 4 weeks = 3/week).
- If a column reaches its WIP limit, no new work is started; a full column indicates a bottleneck.

**Rules for a software product**
- Define an explicit WIP limit per board column and do not exceed it: finish before starting something new.
- Measure lead time (commitment → delivery) and the delivery rate per period, and review them regularly.
- Make the policies of each column explicit (e.g., what "ready" or "approved" means).

**Suggested artifacts**
- Kanban board with WIP limits.
- Calculation of lead time and throughput; identification of the bottleneck.

## 04 - SDLC and when a predictive approach in IT is appropriate

**Key concepts**
- SDLC: requirements (analysis, planning) → design (solution, architecture) → development (construction) → testing (integration) → delivery (maintenance).
- Limits of agile: not every organization can adapt; not every IT project has ambiguous requirements; banking and healthcare require extensive documentation.
- Creating an IT service (software, platforms) vs implementing an existing commercial one; implementing allows predictive costing.
- Predictive: clear requirements and fixed cost, implementing a commercial product, regulated industry (or hybrid); agile: new product with ambiguous requirements.

**Rules for a software product**
- Choose the approach according to the context (create vs implement, regulation, requirements clarity), not according to fashion.
- If the MVP operates in a regulated sector (banking, healthcare), produce the documentation and audit evidence the sector requires.
- For commercial components that are only implemented, estimate the installation cost at the start, predictively.

**Suggested artifacts**
- SDLC phase diagram.
- Predictive vs agile decision table.

## 05 - Scrum (SBOK): principles, aspects, roles and processes

**Key concepts**
- 6 principles: empirical control (transparency, inspection, adaptation), self-organization, collaboration, value-based prioritization, time-boxing, iterative development.
- 5 aspects: organization, business justification, quality (acceptance criteria), change, risk (identify, assess, prioritize, mitigate, communicate).
- Main roles: Product Owner (voice of the customer, vision, prioritizes the backlog, defines Done), Scrum Master (facilitates, teaches, removes impediments), Scrum Team (estimates stories, creates deliverables); optional: business stakeholders and vendors.
- 19 processes in 5 phases: initiate (1–6), plan and estimate (7–12), implement (13–15), review and retrospective (16–17), release (18–19).
- Initiate: vision, Scrum Master and stakeholders, team, epics, prioritized backlog, release plan. Plan: stories, estimate, commit, tasks, sprint backlog. Implement: deliverables, daily, refine backlog. Review: demonstrate and validate the sprint, retrospective. Release: ship deliverables, release retrospective.

**Rules for a software product**
- Keep a product backlog prioritized by business value, with a single Product Owner ordering it.
- Define in writing the product's Definition of Done (DoD).
- Assign a Scrum Master responsible for removing impediments.
- Prepare the vision, the epics and the release plan before the first sprint.

**Suggested artifacts**
- Vision statement and epics.
- Prioritized backlog and release plan.
- Table of roles and responsibilities.

## 06 - Scrum events and artifacts: sprint, daily, review, burndown

**Key concepts**
- Time-boxes (4-week sprint): sprint 1–4 weeks; sprint planning 8 h; daily standup 15 min; sprint review 4 h; retrospective 4 h.
- Daily: what did I do?, what will I do?, what impediments do I have?; it is not a status meeting or a problem-solving meeting.
- Scrumboard: stories × to do / in progress / testing (optional) / complete; it is updated in the daily.
- Burndown: remaining work vs days; ideal remaining line = total − (total/days) × day (20 points, 10 days: 10 on day 5; if 14 remain, there are 4 points of delay).
- User story: "As a <role> I want <function> so that <benefit>", with acceptance criteria and estimated in story points.
- Retrospective: qualitative and quantitative data, few actions (Kaizen), without looking for someone to blame.

**Rules for a software product**
- Write each story as "As a… I want… so that…" with at least one verifiable acceptance criterion (e.g., "a link arrives at the registered email" for password recovery).
- Respect the time-boxes: daily ≤ 15 min, planning ≤ 8 h, review and retro ≤ 4 h in a 4-week sprint.
- Update the burndown daily and compare it with the ideal line to detect delays.
- Close each sprint with a retrospective of few actions and no blame.

**Suggested artifacts**
- Sprint scrumboard.
- Ideal vs actual burndown chart.
- User stories with acceptance criteria.

## 07 - Agile practices: retrospectives, refinement, CI and TDD-BDD

**Key concepts**
- Retrospective: when completing a delivery, if a few weeks have passed, if the team is stuck or when reaching a milestone; small improvements, root causes, few actions, no blame.
- Backlog: ordered list of stories (similar to the WBS), only with the work for the next delivery; just-in-time refinement (flow) or with a time-box (iterations).
- Flow daily: what is missing to move forward?, are there bottlenecks?; periodic demonstrations of the working product.
- Continuous integration: integrate work frequently and re-test after each integration.
- Testing at all levels: unit (blocks), smoke (the basics work), regression (everything after each integration), end to end (complete system).
- TDD: automated tests first, then the product; BDD: the same, described as expected behavior; ATDD: acceptance criterion → test → just enough code; spike: time-boxed experiment to estimate, define criteria or understand the user flow.

**Rules for a software product**
- Set up continuous integration that runs automated tests on every integration.
- Maintain unit, smoke, regression and end-to-end tests, and run regression after every integration.
- Write the automated test before the code (TDD/ATDD) and derive acceptance tests from the acceptance criteria.
- For an unknown technology or API, do a time-boxed spike before estimating the story.
- Keep only refined work for the next delivery in the backlog.

**Suggested artifacts**
- CI pipeline with unit, smoke, regression and end-to-end suites.
- Tests written before the code (TDD/BDD/ATDD).
- Spike report with its time-box.

## 08 - Hybrid models and the 3 PMI domains

**Key concepts**
- Hybrid: agile to develop under uncertainty and predictive to deploy a defined, repetitive process; agile practices (iterations, daily, retros) with predictive estimation and tracking; small trials with new material or technology; integrating an external vendor that is not incremental.
- Guiding question: what tasks, techniques and tools increase the probability of success?
- Map of approaches by breadth and depth: team methods (Scrum, XP, Kanban, FDD, Crystal), at scale (SAFe, LeSS, Scrum of Scrums), others (DSDM, Lean, Agile UP, Disciplined Agile).
- PMI: 3 domains → tasks → enablers: People (8 tasks: conflict, lead, empower, remove impediments, shared understanding, performance, stakeholders, virtual teams), Process (9: urgency to deliver value, communications, risks, stakeholders, budget and resources, schedule, quality, scope, issues), Business Environment (2: compliance, benefits and value).

**Rules for a software product**
- Use agile to build the uncertain parts of the MVP and a predictive, repeatable procedure to deploy it.
- Integrate external vendor modules (e.g., payments) with defined milestones and deliverables even if the vendor does not work incrementally.
- Plan and verify the project's regulatory compliance as an explicit task.

**Suggested artifacts**
- Map of hybrid model phases (agile development and predictive deployment).
- Vendor integration plan with milestones.

## Application to the MVP
1. Choose the life cycle with the 5 dimensions and the Stacey matrix; for an MVP with ambiguous requirements use agile and, to deploy, a predictive procedure (hybrid).
2. Set up continuous integration with unit, smoke, regression and end-to-end tests that run on every integration.
3. Write the stories as "As a… I want… so that…" with verifiable acceptance criteria, and turn them into acceptance tests (ATDD/BDD) before programming.
4. Keep a backlog prioritized by value with a single Product Owner and a written Definition of Done.
5. Deliver working software every 2 weeks to 2 months and measure progress by finished functionality, not by hours.
6. Limit WIP per column and measure lead time and delivery rate; use the daily burndown to detect delays.
7. Do a time-boxed spike before estimating work with unknown APIs or technologies.
8. Integrate external vendors with defined milestones and document whatever the sector's regulation requires.
9. Hold a retrospective after each delivery, with few actions and no blame.
