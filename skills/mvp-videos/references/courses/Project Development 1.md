# Project Development 1

Videos: 10. Name in the specs: Project Development 1.

## 01 - What is a project and the triple constraint
*Spec:* `specs/Project Development 1 - 01 - What is a project and the triple constraint.json` · Source: class slides

### What is a project and the triple constraint
*Definition of PMBOK 8, scope and changes to the project*
<sub>Project Development 1 · Topic 1</sub>
> Narration: In this video we see what a project is according to the PMBOK eighth edition, how it differs from operations, what scope is, and how the triple constraint of scope, cost and time works to evaluate change requests.

### Project Definition (PMBOK 8)
**Definition**
- “A **temporary initiative** in a **unique context**, undertaken to **create value**”
- Project management is a **system for value creation**
- Produces tangible or intangible **deliverables**
**Characteristics**
- **Temporality**: defined start and end, dates and conditions
- **Unique context**: specific conditions and environment
- **Value**: organizational and business value change
> Narration: According to the PMBOK eighth edition, a project is a temporary initiative in a unique context, undertaken to create value. Project management is a system for creating value, and projects produce tangible or intangible deliverables: products, services or other results. Its characteristics: temporality, with defined beginning and end; unique context, with specific conditions and environment; and value, because they result in organizational change.

### Projects vs operations
| Aspect | Project | operations |
|---|---|---|
| Duration | Temporary: start and end | Continuous, without defined end |
| Nature | Unique, not repetitive | Repetitive and routine |
| Result | Create a deliverable and change | Keeps the business running |
| Example | Launch a new app | Manage the daily help desk |

*Note:* There are gray areas: some cases combine both; each characteristic is analyzed
> Narration: Projects versus operations. The project is temporary, with a beginning and an end; operations are continuous. The project is unique and not repetitive; The operations are repetitive and routine. The project creates a deliverable and a change; operations keep the business running. For example, launching a new application is a project, and tending to the daily help desk is operations. There are gray areas, and each characteristic is analyzed.

### Scope: plan from deliverables
**No training in PM**
- They start the plan with **what needs to be done**
- They think about **tasks and activities**
- Plans **often fail**
**With PM training**
- They start with **what needs to be delivered**
- And the **criteria that must be met** (scope)
- **Scope** = sum of products, services and results of the project
> Narration: We all make plans, and plans often fail. People without training in project management start their plans with what needs to be done, the tasks and activities. Professionals start with what needs to be delivered and what criteria it must meet: the scope, which is the sum of the products, services and results to be provided as a project.

### Triple constraint
| Restriction | Definition | Ask |
|---|---|---|
| scope | Sum of products, services and results | What do we deliver? |
| Cost / budget | Approved estimate of the project or a component | What resources do we have? |
| Time / schedule | Activities with dates, durations, milestones and resources | How much time do we have? |

*Note:* Changing one constraint affects the others: more time = more cost
> Narration: The triple restriction. Scope: the sum of products, services and results; answer what we deliver. Cost or budget: The approved estimate for the project or a component; Answer what resources we have. And time or schedule: activities with dates, durations, milestones and resources; Answer with how much time we have. Changing one constraint affects the others: more time means more cost.

### How they affect each other
| If it changes... | Effect on others |
|---|---|
| More range (+) | More resources (cost) and more time |
| Less scope (−) | There are plenty of resources and plenty of time |
| More resources (+) | You can deliver more or deliver earlier |
| Less time (−) | More resources required or scope or quality reduced |

*Note:* 3 variables × 3 states (same, more, less) = 27 combinations
> Narration: How they affect each other. More reach requires more resources and more time. Less reach leaves resources and time left over. More resources allow you to deliver more or deliver sooner. And less time requires more resources, or scope or quality is reduced. With three variables and three states, more or less, there are twenty-seven combinations.

### Change Requests: Diagnostic Examples
| scope | Cost | time | Diagnosis |
|---|---|---|---|
| = | = | + | Accept: viable, feasible and probable |
| = | = | − | Reject: possible but risks quality |
| = | + | = | Accept: viable, feasible and probable |
| = | + | − | Accept: acceleration paid with more resources |
| + | = | = | Refuse: Extra work without compensation |

*Note:* = equal · + increases · − reduces
> Narration: Examples of change request diagnosis. Same scope and cost, more time: accept, it is viable. Same scope and cost, less time: rejecting is possible but risks quality. Same scope and time, more cost: accept. Same scope, more cost and less time: accept, it is an acceleration paid for with more resources. And more reach with the same cost and time: rejecting is extra work without compensation.

### Quiz: According to PMBOK 8, a project is:
- a) A set of repetitive activities
- b) A continuous operation of the business
- c) A task plan without an end date
- d) A temporary initiative in a unique context, undertaken to create value
**Correct: d** — That is the definition of a project from the PMBOK eighth edition.

### Quiz: Which is NOT a characteristic of a project?
- a) Temporality
- b) Repetitive and continuous activities
- c) unique context
- d) Create value
**Correct: b** — Repetitive and continuous activities describe operations, not projects.

### Quiz: Request: more reach with the same cost and the same time. The diagnosis is:
- a) Refuse: Extra work without compensation
- b) Accept without changes
- c) There are no changes
- d) Viable and sustainable
**Correct: a** — More reach without more resources or time is not sustainable.

### Case study
**Prompt:** A client asks: (a) to deliver the project 2 weeks early and will pay 15% extra; (b) add 3 new functions without changing budget or date. (c) How many combinations does the triple constraint have?
**Solution:**
- (a) Scope **=**, cost **+**, time **−** → **accept**: speedup paid for with more resources
- (b) Scope **+**, cost **=**, time **=** → **reject** or renegotiate: extra work without compensation
- You can offer: more functions in exchange for **more cost and/or more time**
- (c) 3 variables × 3 states = 3³ = **27 combinations**

### Exam summary
- **Project** = temporary initiative, unique context, creates value
- **Operations**: continuous and repetitive
- **Scope** = sum of products, services and results
- **Triple constraint**: scope, cost, time (27 combinations)
- Evaluate **each change request** for its effect on all three
> Narration: Takeaway to the exam: a project is a temporary initiative, in a unique context, that creates value. The operations are continuous and repetitive. Scope is the sum of products, services and results. The triple constraint is scope, cost, and time, with twenty-seven combinations. And each change request is evaluated by its effect on all three.

## 02 - PMBOK 8 life cycles and structure
*Spec:* `specs/Project Development 1 - 02 - PMBOK 8 life cycles and structure.json` · Source: class slides

### PMBOK 8 life cycles and structure
*How to choose the life cycle and how the guide is organized*
<sub>Project Development 1 · Topic 2</sub>
> Narration: In this video we see the life cycles of a project, how to choose the right one based on scope clarity, and the structure of the PMBOK eighth edition: focus areas, performance domains, processes and principles.

### Life cycles: depending on scope clarity
| Life cycle | When is it appropriate? | Features |
|---|---|---|
| Predictive | Detailed scope: we know exactly what we want | Everything is planned at the beginning |
| Iterative | High complexity, frequent changes, stakeholders with different points of view | Prototyping and timeboxing; learn more than fast |
| Incremental | Immediate delivery to the business is required, even if it is incomplete | Frequent deliveries of small deliverables |
| Agile | Ambiguous scope: the result shows the way | Combine iterations and increments |

*Note:* From detailed scoping (predictive) to ambiguous scoping (agile)
> Narration: Life cycles are chosen based on how clear the scope is. The predictive, when the scope is detailed: everything is planned at the beginning. The iterative one, with high complexity, frequent changes or stakeholders with different points of view: uses prototypes and timeboxing, and is optimized for learning, not for speed. The incremental, when immediate delivery to the business is required even if it is incomplete: frequent deliveries of small deliverables. And agile, when the scope is ambiguous and the results indicate the path. It goes from detailed, predictive scope to ambiguous, agile scope.

### Structure of PMBOK 8
**5 focus areas → 7 domains → 40 processes → Beginning**
- **5 focus areas**: When in the project
- **7 domains**: What is managed
- **40 processes**: How to do it
- **Beginning**: PM Mindset
*It can be studied by grid (areas × domains) or by order of processes and inputs/outputs.*
> Narration: The structure of the PMBOK eighth edition has five focus areas, which indicate when we are in the project; seven performance domains, which indicate what is managed; forty processes, which indicate how it is done; and the principles, which form the mentality of the project manager. It can be studied as a grid of areas by domains, or following the order of the processes and their inputs and outputs.

### Five focus areas and domain sevens
**5 Focus Areas (When)**
- **Initiation**
- **Planning**
- **Execution**
- **Monitoring and control**
- **Cierre**
**7 performance domains (what)**
- **Governance** · **Stakeholders**
- **Scope** · **Schedule**
- **Finance** · **Resources**
- **Risks**
- Each domain appears in several areas
> Narration: The five areas of focus, which indicate when we are in the project: initiation, planning, execution, monitoring and control, and closure. The seven performance domains, which indicate what is managed: governance, stakeholders, scope, schedule, finances, resources and risks. Each domain can appear in several focus areas.

### What occurs in each focus area
| Area | Typical products |
|---|---|
| start | Article of incorporation, registry of assumptions, registry of interested parties |
| Planning | Management plans, requirements, WBS, schedule, budget, risk register |
| execution | Deliverables, quality reports, lessons learned, issue log |
| Monitoring and control | Performance information, forecasts, change requests, accepted deliverables |
| Closing | final report |

*Note:* End-to-end (E2E) project narrative
> Narration: What is produced in each area. Beginning: the articles of incorporation, the register of assumptions and the register of interested parties. Planning: management plans, requirements, E D T, schedule, budget and risk register. Execution: deliverables, quality reports, lessons learned and the issues registry. Monitoring and control: performance information, forecasts, change requests and accepted deliverables. And closing: the final report.

### PMBOK 8 Principles (Project Mindset)
| principle | Idea |
|---|---|
| Take a holistic view | The whole is the result of how the parts are related. |
| Focus on value | Net benefit that the deliverables generate to the interested parties |
| Incorporate quality | In processes and deliverables, within scope, time and cost |
| Be a responsible leader | Be accountable, deliver what you promise and ensure ethics |
| Empowered culture · sustainability | Trust in the team and integrate sustainability in all areas |

*Note:* Six principles in total
> Narration: The principles, six in total. Adopt a holistic view: the whole is the result of how the parts relate. Focus on value: the net benefit that deliverables generate to stakeholders. Incorporate quality into processes and deliverables. Be a responsible leader, who is accountable and delivers what he promises. And build an empowered culture and integrate sustainability in all areas of the project.

### Quiz: What life cycle is appropriate when immediate delivery to the business is required, even if it is incomplete?
- a) Incremental
- b) Predictive
- c) Iterative
- d) None of the above
**Correct: a** — Incremental optimizes frequent delivery of small deliverables.

### Quiz: How many focus areas does PMBOK 8 have?
- a) 3
- b) 4
- c) 7
- d) 5
**Correct: d** — Initiation, planning, execution, monitoring and control, and closure.

### Quiz: Which of these is a principle of PMBOK 8?
- a) Always reduce the scope
- b) Avoid quality
- c) Focus on value
- d) Eliminate interested parties
**Correct: c** — Focusing on value is one of the principles.

### Case study
**Prompt:** Choose the life cycle: (a) a construction company will build a bridge with fully detailed plans and scope; (b) a startup will develop an app with ambiguous scope and frequent changes; (c) a bank needs to launch the payment module in 1 month even if the other modules are missing. Next, in which focus area is the charter issued and in which is the scope validated?
**Solution:**
- (a) Detailed scope → **predictive**
- (b) Ambiguous scope and frequent changes → **agile** (or iterative)
- (c) Early but incomplete delivery → **incremental**
- Article of incorporation → **Home** · validate the scope (accepted deliverables) → **Monitoring and control**

### Exam summary
- Cycle according to **scope**: **predictive → iterative → incremental → agile**
- PMBOK 8: **5 areas**, **7 domains**, **40 processes**
- Areas: **initiation, planning, execution, monitoring and control, closure**
- **6 principles**: holistic vision, value, quality, leadership...
- Each area **produces documents** (minutes, EDT, deliverables, final report)
> Narration: Takeaway to the exam: The lifecycle is chosen based on clarity of scope: predictive, iterative, incremental, or agile. The PMBOK Eighth Edition has five focus areas, seven domains, and forty processes. The areas are initiation, planning, execution, monitoring and control, and closure. There are six principles, such as holistic vision, value, quality and responsible leadership. And each area produces documents, such as the minutes, the E D T, the deliverables and the final report.

## 03 - Initiation- articles of incorporation and interested parties
*Spec:* `specs/Project Development 1 - 03 - Initiation- articles of incorporation and interested parties.json` · Source: class slides

### Initiation: articles of incorporation and interested parties
*How a project formally starts and how stakeholders are managed*
<sub>Project Development 1 · Topic 3</sub>
> Narration: In this video we see how a project begins: the charter, the identification of stakeholders, the analysis of power and interest, the levels of involvement, and the calculation of communication channels.

### At the beginning of the project
**what we do**
- **We formalize** the creation of the project and appoint the director
- **We identify** the interested parties (stakeholders)
- We **obtain** high-level requirements
- We document **what we know and what we don't know**
**Charter of incorporation (Project Charter)**
- Document of **initiator or sponsor**
- **Formally authorizes** the existence of the project
- Gives **project manager authority** to apply resources
- **High-level** information about the product or result
> Narration: At the beginning of the project we formalize its creation and name the director, identify the stakeholders, obtain the high-level requirements, and document what we know and what we do not know. The charter, or project charter, is the initiator or sponsor's document that formally authorizes the existence of the project and gives the director the authority to apply the organization's resources. Documents high-level information.

### Content of the articles of incorporation
| elements | What documents |
|---|---|
| Purpose and objectives | Measurable objectives and success criteria |
| High level reach | Description, limits and key deliverables |
| Risk and schedule | General risk and milestone summary |
| Resources and approval | Pre-approved financial resources; who approves and signs |
| Closure and authority | Exit criteria; director and sponsor with their level of authority |

*Note:* Also includes: high-level requirements and list of key stakeholders
> Narration: The minutes document the purpose and measurable objectives with their success criteria; the high-level scope, with limits and key deliverables; overall risk and milestone summary; pre-approved financial resources and who approves and signs; and the exit and closing criteria, with the director and the sponsor and their level of authority. It also includes high-level requirements and the list of key stakeholders.

### Power and interest matrix: strategy by quadrant
| Dog | Interest | Strategy | action example |
|---|---|---|---|
| Low | Low | Monitor | Check mentions on networks |
| Low | High | Keep informed | Bulletins and minutes |
| High | Low | Keep satisfied | Regular 1:1 meetings |
| High | High | Actively engage and engage | Co-create the plan; Steering Committee |

*Note:* From lowest to highest: frequency, level of detail and participation
> Narration: The power and interest matrix defines the strategy by quadrant. Low power and low interest: monitor, for example by checking mentions on networks. Low power and high interest: stay informed, with bulletins and minutes. High power and low interest: keep satisfied, with regular one-on-one meetings. And high power and high interest: actively involve and attract, co-creating the plan and incorporating them into the steering committee. From lowest to highest, frequency, level of detail and participation increase.

### Levels of involvement: current (C) vs. desired (D)
| level | Description |
|---|---|
| unknown | Don't know the project and its impacts |
| Reticent | Resist any change |
| Neutral | Get to know the project; neither supports nor rejects it |
| Supportive | Support the work and its results |
| leader | Actively involved in ensuring success |

*Note:* The gap between C and D defines the strategy (e.g. Reluctant → Neutral: listen and disarm objections)
> Narration: The levels of involvement, comparing the current one with the desired one. Unaware: unaware of the project and its impacts. Reticent: resist any change. Neutral: knows the project and neither supports nor rejects it. Supportive: supports the work and its results. And leader: actively involved in ensuring success. The gap between the current and desired level defines the strategy; For example, from reticent to neutral the aim is to listen to and disarm objections.

### Communication channels between interested parties
- Number of channels: `n(n − 1) / 2` — n = number of interested parties (each peer is a channel)
- Example: `10 stakeholders → 10 × 9 / 2 = 45 channels` — grows fast: that's why communications are planned
> Narration: The number of communication channels between interested parties is n times n minus one, divided by two, where n is the number of interested parties. Each pair is a channel. With ten interested parties it is ten times nine between two: forty-five channels. It grows fast, and that's why communications are planned.

### Quiz: The project's charter:
- a) List the team's daily tasks
- b) It is the detailed schedule
- c) Formally authorizes the project and gives authority to the director
- d) It is the final report
**Correct: c** — The minutes authorize the existence of the project and give authority to the director.

### Quiz: A stakeholder with high power and high interest is managed:
- a) Just monitoring it
- b) Actively engaging and engaging him
- c) With occasional newsletters
- d) Ignoring it
**Correct: b** — High power and high interest: actively engage and attract.

### Quiz: With 8 interested parties, how many communication channels are there?
- a) 16
- b) 56
- c) 8
- d) 28
**Correct: d** — 8 × 7 / 2 = 28.

### Case study
**Prompt:** Project for a recycling plant with 12 interested parties. (a) The municipality has high power and low interest: what strategy? (b) Neighbors have low power and high interest, but they are reticent and are desired to be neutral: strategy and action? (c) How many communication channels are there?
**Solution:**
- (a) High power, low interest → **keep satisfied**: regular 1:1 meetings and drafts before key decisions
- (b) Low power, high interest → **keep informed**; **Reluctant → Neutral** gap: **listen and disarm objections** (focus group, listening meetings)
- (c) n(n − 1)/2 = 12 × 11 / 2 = **66 channels**
- Everything is documented in the **engagement plan** and the **register of interested parties**

### Exam summary
- **Minutes**: authorizes the project and gives **authority** to the director
- Initiation: **interested parties**, **high level requirements**, assumptions
- **Power × interest** → monitor, inform, satisfy, involve
- Levels: **unaware, reluctant, neutral, supportive, leader**
- **Channels = n(n − 1)/2**
> Narration: To take the exam: the minutes authorize the project and give authority to the director. In initiation, stakeholders, high-level requirements, and assumptions are identified. The power and interest matrix defines whether to monitor, report, satisfy, or engage. The levels are unaware, reticent, neutral, supportive and leader. And the channels are n by n minus one, between two.

## 04 - Scope- SOW, EDT-WBS and traceability
*Spec:* `specs/Project Development 1 - 04 - Scope- SOW, EDT-WBS and traceability.json` · Source: class slides

### Scope: SOW, EDT/WBS and traceability
*From requirement to deliverable*
<sub>Project Development 1 · Topic 4</sub>
> Narration: In this video we look at the scope performance domain: the difference between product and project scope, the scope statement or S O W, the work breakdown structure, and the traceability matrix.

### Scope Domain: Processes
**Plan → Requirements → Define → Structure → Monitor**
- **Plan**: Scope management
- **Requirements**: Obtain and analyze
- **Define**: Scope statement
- **Structure**: EDT/WBS
- **Monitor**: Control and validate
*Scope = sum of products, services and results to be provided as a project*
> Narration: The scope domain has these processes. Scope management plan. Obtain and analyze requirements. Define the scope, with the statement. Develop the scope structure, the E D T. And monitor, control and validate the scope. The scope is the sum of products, services and results to be provided as a project.

### Product Scope vs Project Scope
**Product Scope**
- **What is** the product, service or result
- Its **features and functions**
- Measured against **requirements**
**Project Scope**
- **The work** necessary to deliver it
- Includes **deliverables and acceptance criteria**
- Also defines **exclusions**
> Narration: Product scope is what the product, service or result is, with its features and functions, and is measured against the requirements. The scope of the project is the work necessary to deliver it. Includes deliverables and acceptance criteria, and also defines exclusions.

### Scope statement (formerly: SOW)
| elements | What it contains |
|---|---|
| Product Description | Product Scope |
| Deliverables | Verifiable project results |
| Acceptance criteria | Conditions to validate each deliverable |
| Exclusions | What the project does NOT include |

*Note:* Documents the entire scope (project and product) originating from the contract, negotiation, requirements and business case
> Narration: The scope statement, formerly called S O W, documents the entire scope: of the project and of the product. It contains the product description, deliverables, acceptance criteria, and project exclusions. It originates in the negotiation, the contract or service agreement, the requirements and the business case.

### EDT/WBS: project decomposition
| level | Content | note |
|---|---|---|
| 0 | Project | Structure root |
| 1–2 | Phases or work blocks | Control accounts |
| 3–4 | Deliverables | Objects or results, tangible or intangible |
| Tasks | Verbs, actions | Outside EDT/WBS |

*Note:* WBS = Work Breakdown Structure · subdivides deliverables and work into smaller, more manageable components
> Narration: The E D T, or W B S, subdivides project deliverables and work into smaller, more manageable components. Level zero is the project. Levels one and two are phases or blocks of work, which are control accounts. Levels three and four are the deliverables: objects or results, tangible or intangible. Deliverables are broken down into tasks, which are verbs and actions, and are not included in the E D T.

### Traceability matrix (example)
| Interested | Requirement | EDT | Acceptance criteria |
|---|---|---|---|
| A | Requirement 1 | Deliverable 2.1 | Defined by interested |
| A | Requirement 2 | Deliverable 3.1 | Defined by interested |
| B | Requirement 3 | Deliverable 4.5 | Defined by interested |
| C | Requirement 2 | Deliverable 3.1 | Defined by interested |

*Note:* Map requirements against deliverables and vice versa: increase the probability of project success
> Narration: The traceability matrix maps stakeholders, requirements, E D T deliverables and acceptance criteria. For example, interested party A with requirement one and deliverable two point one; interested party C with requirement two and deliverable three point one. Map requirements against deliverables and vice versa, and increase the probability of project success.

### Quiz: The EDT/WBS is:
- a) A to-do list with dates
- b) The process of subdividing deliverables and working into smaller, more manageable components
- c) The project schedule
- d) The detailed budget
**Correct: b** — The WBS/WBS subdivides the project deliverables and work.

### Quiz: The traceability matrix relates:
- a) Requirements with deliverables (and with interested parties)
- b) Costs with risks
- c) Tasks with dates
- d) Roles with salaries
**Correct: a** — Map requirements against deliverables and vice versa.

### Quiz: What is NOT included in the EDT/WBS?
- a) Phases
- b) Work blocks or control accounts
- c) Deliverables
- d) The tasks
**Correct: d** — Deliverables are broken down into tasks, which are not included in the WBS.

### Case study
**Prompt:** Project: online store. (a) Write the scope statement (product, deliverables, an acceptance criterion, and an exclusion). (b) Propose a 3-level WBS. (c) Write a row of the traceability matrix.
**Solution:**
- **Product**: site with catalog, cart and payment · **Criteria**: full payment in max. 3 steps · **Exclusion**: mobile app and logistics
- **EDT**: 0 Online store → 1 Design (1.1 Approved prototype) · 2 Development (2.1 Catalog, 2.2 Cart and payment) · 3 Closing (3.1 User Manual)
- The deliverables are **nouns** (results); **tasks** (verbs) are left out of the WBS
- **Matrix**: Sales manager → requirement “pay by card” → deliverable **2.2** → criterion “payment in ≤ 3 steps”

### Exam summary
- **Scope** = sum of products, services and results
- **Statement of Scope (SOW)**: product, deliverables, acceptance, exclusions
- **EDT/WBS**: phases, blocks, deliverables (without tasks)
- **Traceability matrix**: requirements ↔ deliverables
- Flow: **stakeholders → requirements → SOW → EDT → traceability**
> Narration: Takeaway to the exam: Scope is the sum of products, services, and outcomes. The scope statement includes product, deliverables, acceptance, and exclusions. The E D T has phases, blocks and deliverables, without tasks. The traceability matrix relates requirements and deliverables. And the flow goes from stakeholders to requirements, scope statement, E D T and traceability.

## 05 - Schedule I- estimation of durations and dependencies
*Spec:* `specs/Project Development 1 - 05 - Schedule I- estimation of durations and dependencies.json` · Source: class slides

### Schedule I: estimation of durations and dependencies
*From the list of activities to the duration of each task*
<sub>Project Development 1 · Topic 5</sub>
> Narration: In this video we see the first part of the schedule: the basic process to build it, the dependency relationships between activities, the techniques to estimate durations including P E R T estimation, and the difference between duration and effort.

### Basic process to build the schedule
**Activities → sequence → Duration → Build → Optimize**
- **Activities**: Verbs and actions per deliverable
- **sequence**: Logical dependencies
- **Duration**: Estimate each activity
- **Build**: Resource and calendar conflicts
- **Optimize**: critical path
*Each WBS deliverable is broken down into activities: just verbs and actions, with all the steps*
> Narration: The basic process. First, the list of activities: for each E D T deliverable, only verbs and actions, with all the necessary steps. Second, the sequence, establishing logical dependencies. Third, estimate the duration of each activity. Fourth, build the schedule, identifying resources and calendar conflicts. And fifth, optimize, identifying the critical path.

### Dependency relationships between activities
| Relationship | Meaning | Example |
|---|---|---|
| End to start (FS/FC) | A ends so B starts | Cast the slab, then remove the formwork |
| Start to start (SS/CC) | When A starts, B starts | Dig and lay pipe in parallel |
| End to end (FF) | When A ends, B ends | Schedule and document |
| Start to finish (SF/CF) | B doesn't finish until A starts | Outgoing and incoming shift |

*Note:* The most common relationship is FS · sequence logically, without forcing by preference · all tasks with at least one predecessor or successor
> Narration: Dependence relationships. End to beginning: A ends so that B begins; It is the most common. Start to start: when A starts, B starts. End to end: when A ends, B ends. And beginning to end: B does not end until A begins. The sequence should be logical, not forced by preference, and all tasks should have at least one predecessor or successor.

### Techniques for estimating duration
| Technique | What does it consist of? |
|---|---|
| Expert judgment | Opinion of those who know the activity |
| Analogous estimation | Historical data of a similar project; gross value |
| Parametric estimation | Formula with statistical relationship between historical data and variables |
| Three values (triangular) | Optimistic, most likely and pessimistic: simple average |
| PERT (beta) | Weighted average: more weight to the most probable |

*Note:* The three values: most probable (M), optimistic (O) and pessimistic (P)
> Narration: Techniques to estimate duration. Expert judgment: the opinion of those who know the activity. The analogous estimate: historical data from a similar project, a gross value. The parametric: a formula with a statistical relationship between historical data and variables. The three values, or triangular: optimistic, most probable and pessimistic, with a simple average. And the P E R T estimate, or beta: a weighted average that gives more weight to the most probable value.

### Triangular vs PERT
- Triangular: `t_{e} = (O + M + P) / 3` — simple average of the three values
- PERT (beta): `t_{e} = (O + 4M + P) / 6` — the most probable value weighs 4 times
- Example: O = 4, M = 6, P = 14 days: `Triangular = 8 · PERT = (4 + 24 + 14)/6 = 7` — the pessimist further distances the triangular
> Narration: The triangular estimate is the simple average: optimistic plus most likely plus pessimistic, among three. The P E R T is optimistic plus four times the most probable plus pessimistic, among six: the most probable weighs four times. For example, with an optimistic of four days, a more probable of six and a pessimistic of fourteen: the triangular gives eight days, and the P E R T gives forty-two out of six: seven days.

### Duration vs effort
**Effort (work)**
- **Hours or days of work**
- = resources × hours per day × days
- Ex.: 2 resources × 8 h × 5 days = **80 h**
**Duration**
- **Calendar time** (translates to dates)
- **Effort-driven**: more resources reduce duration (crashing)
- **Duration-driven**: does not reduce (setting, customs)
> Narration: The effort is the hours or days of work: resources per hour per day per day. For example, two resources, eight hours, five days: eighty hours. Duration is calendar time, and is translated into dates. In an effort driven task, more resources reduce the duration, which is called crashing. In a duration driven, it cannot be reduced, such as cement setting or customs clearance. Milestones have zero duration.

### Quiz: The PERT (beta) estimate of the expected time is:
- a) (O + 4M + P) / 6
- b) (O + M + P) / 3
- c) (O + P) / 2
- d) O × P
**Correct: a** — PERT weights the most probable value with weight 4.

### Quiz: The end-to-start (FS) relationship means:
- a) When A starts, B starts
- b) When A ends, B ends
- c) B doesn't finish until A starts
- d) A ends so B starts
**Correct: d** — In FS the successor does not start until the predecessor finishes.

### Quiz: An effort-driven task of 80 hours with 2 resources of 8 hours a day lasts:
- a) 10 days
- b) 5 days
- c) 2.5 days
- d) 40 days
**Correct: b** — 80 / (2 × 8) = 5 days.

### Case study
**Prompt:** Estimates of an activity: O = 6 days, M = 9 days, P = 18 days. (a) Calculate the triangular duration and the PERT. (b) An effort-driven task needs 120 hours: how many days does it last with 3 resources of 8 hours a day? (c) Cement setting last 7 days: is it effort-driven?
**Solution:**
- Triangular = (6 + 9 + 18) / 3 = **11 days** · PERT = (6 + 4×9 + 18) / 6 = 60 / 6 = **10 days**
- Duration = 120 / (3 × 8) = 120 / 24 = **5 days**
- Setting is **duration-driven**: more resources **do not** shorten it
- The PERT weighs more the most probable value, that is why it is **less** than the triangular one here

### Exam summary
- Process: **activities → sequence → duration → build → optimize**
- Relationships: **FS, SS, FF, SF** (most common: FS)
- **Triangular** (O+M+P)/3 **PERT** (O+4M+P)/6
- **Effort** = resources × hours × days · **duration** = calendar
- **Effort-driven** (crashing) vs **duration-driven**
> Narration: Takeaway to the exam: The process goes from activities to sequence, duration, construction and optimization. Relationships are end to beginning, beginning to beginning, end to end and beginning to end. The triangular is the simple average, and the P E R T weighs four the most probable. The effort is resources per hour per day, and the duration is calendar. And the tasks can be effort driven, with crashing, or duration driven.

## 06 - Schedule II- network diagram, critical path and slack
*Spec:* `specs/Project Development 1 - 06 - Schedule II- network diagram, critical path and slack.json` · Source: class slides

### Schedule II: network diagram, critical path and slack
*How to know how long the project takes and which tasks cannot be delayed*
<sub>Project Development 1 · Topic 6</sub>
> Narration: In this video we see how the minimum duration of a project is calculated with the network diagram: the paths, the critical path, the earliest and latest times, and the slack.

### network diagram
**start → Tasks → Routes → Duration → End**
- **start**: Tasks without predecessor
- **Tasks**: Sorted by dependencies
- **Routes**: Paths from start to finish
- **Duration**: Add each route
- **End**: Termination
*Each possible path from start to finish is a route · a task can be on multiple routes*
> Narration: The network diagram orders the tasks according to their dependencies. It starts at the beginning, where the tasks without a predecessor are, and goes to the completion. Each possible path from start to finish is a route, and to know the duration of each one, the durations of its tasks are included.

### Example: four routes
| Route | Calculation | days |
|---|---|---|
| A, E, F, G, I | 5 + 1 + 4 + 14 + 2 | **26** |
| A, D, G, I | 5 + 3 + 14 + 2 | 24 |
| A, C, H, I | 5 + 4 + 12 + 2 | 23 |
| B, H, I | 6 + 12 + 2 | 20 |

*Note:* Critical path = longest duration path = A, E, F, G, I = 26 days
> Narration: An example with nine tasks and four routes. Route A, E, F, G, I adds five plus one plus four plus fourteen plus two: twenty-six days. Route A, D, G, I adds up to twenty-four. The A, C, H, I add up to twenty-three. And the B, H, I add up to twenty. The longest path is the critical path: twenty-six days, which is the minimum time to complete the project.

### Critical path vs non-critical paths
**critical path**
- **Longer duration** of the diagram
- Defines the **minimum duration** of the project
- Holgura = **0**
- If a task is delayed, the **project is delayed**
**Non-critical routes**
- Duration **shorter** than the review
- Your tasks have **slack**
- They can start or finish late without affecting the end date
- If the delay **exceeds the slack**, the critical path changes
> Narration: The critical path is the one with the longest duration, it defines the minimum time of the project and its slack is zero. If a critical task is delayed, the entire project is delayed. Non-critical paths are shorter and their tasks have slack: they can start or finish late without affecting the end date. But if the delay exceeds the slack, the critical path changes.

### Early, late and slack times
- Pass forward: `EF = ES + d` — ES = earliest start · EF = earliest end · d = duration
- Pass back: `LS = LF − d` — LS = latest start LF = latest finish
- Clearance: `Holgura = LS − ES = LF − EF` — on the critical path is zero
> Narration: Four times are calculated for each task. In the forward pass, the earliest end is the earliest start plus the duration. In the backward pass, the latest start is the latest finish minus the duration. Slack is the latest start minus the earliest start, or the latest finish minus the earliest finish. On the critical path the slack is zero.

### Slack in example
| Task | ES – EF | LS – LF | Clearance |
|---|---|---|---|
| A, E, F, G, I | criticism | criticism | **0** |
| D | 5 – 8 | 7 – 10 | 2 |
| C | 5 – 9 | 8 – 12 | 3 |
| H | 9 – 21 | 12 – 24 | 3 |
| B | 0 – 6 | 6 – 12 | 6 |

*Note:* Route A, D, G, I: 26 − 24 = 2 days of slack · critical tasks have 0 slack
> Narration: Let's calculate the clearance in the example. Critical path tasks have zero slack. Task D starts earliest on day five and latest on day seven: two days of slack. C and H are three days old. And B is six days old. Note that the path A, D, G, I lasts twenty-four, and twenty-six minus twenty-four is two: the slack of D.

### Quiz: The critical path is the path that:
- a) Has fewer tasks
- b) It lasts longer
- c) Have more resources
- d) Has greater clearance
**Correct: b** — It is the longest route and defines the minimum time of the project.

### Quiz: The critical path lasts 26 days and another path lasts 20. The slack of that other path is:
- a) 20 days
- b) 26 days
- c) 46 days
- d) 6 days
**Correct: d** — 26 − 20 = 6 days of slack.

### Quiz: A non-critical task is delayed more than its slack. What's happening?
- a) The critical path changes and the project is delayed
- b) No problem
- c) Slack becomes negative and is ignored
- d) The project ends early
**Correct: a** — When the slack is overcome, that route becomes the longest.

### Case study
**Prompt:** Tasks: A = 3 days (without predecessor), B = 5 (after A), C = 2 (after A), D = 4 (after B and C). (a) Find the paths and the critical path. (b) What is the slack of C? (c) If C is late by 5 days, how long will the project take?
**Solution:**
- A, B, D = 3 + 5 + 4 = **12 days** ← critical path
- A, C, D = 3 + 2 + 4 = 9 days
- C clearance = 12 − 9 = **3 days**
- If C is 5 days late: A, C, D = 3 + 7 + 4 = 14 days
- Backlog exceeds slack by 2 days: **critical path changes** and project lasts **14 days**

### Exam summary
- **Route** = path from start to finish · durations are added
- **Critical path** = longest duration = minimum project time
- **EF = ES + d** · **LS = LF − d**
- **Clearance = LS − ES = LF − EF** · critical = **0**
- Delay **greater than slack** → changes the critical path
> Narration: To take the exam: a route is a path from start to finish, and its durations are included. The critical path is the longest and sets the minimum time for the project. Earliest end is earliest start plus duration, and latest start is latest end minus duration. The slack is late start minus early start, and on the critical path it is zero. And if a delay exceeds the slack, the critical path changes.

## 07 - Resources- RACI, effort vs duration and resource calendars
*Spec:* `specs/Project Development 1 - 07 - Resources- RACI, effort vs duration and resource calendars.json` · **Note:** Based on the course syllabus and general knowledge (RACI and calendars without class slides)

### Resources: RACI, efforts and calendars
*Who does what, how much work it is and when each resource is available*
<sub>Project Development 1 · Topic 7</sub>
> Narration: In this video we see the domain of resources: the R A C I matrix and its rules, how the total effort and that of each resource are calculated, and what resource calendars are.

### RACI Matrix Roles
| letter | Role | What are you doing |
|---|---|---|
| **R** | Responsible (Responsible) | Run the activity |
| **A** | Approver (Accountable) | Account and approve |
| **C** | consulted | Provide opinion before |
| **I** | Informed | Find out the result |

*Note:* RACI crosses activities (rows) with people or roles (columns)
> Narration: The R A C I matrix crosses the activities with the people or roles of the project. R is responsible: the one who executes the activity. A is the approver, in English accountable: the one who is accountable and approves. C is the consulted: he provides his opinion before deciding. And I is the informed one: he finds out the result.

### Rules of a valid RACI matrix
**Good practices**
- **A single A** per activity
- At least one **R** per activity
- A can also be R
- Clear roles, no empty lines
**Common mistakes**
- **Two or more A** in the same activity
- Activity **without R**: no one executes it
- Activity **without A**: no one responds
- Too many C's and I's: it gets slow
> Narration: The rules of a valid matrix. Each activity has a single approver and at least one person in charge. The approver can also be the person responsible. And there should be no empty rows. Common errors: two approvers in the same activity, one activity without a person responsible, one activity without an approver, and too many consulted and informed, which makes the process slow.

### Effort and duration
- Effort (person-hours): `Effort = resources × hours/day × days` — It's work, not calendar time
- Duration (effort driven): `Duration = effort / (resources × hours/day)` — more resources → fewer days
- Example: 40 hours: `1 person, 8 h/day = 5 days · 2 people = 2.5 days` — the effort is maintained at 40 hours
> Narration: Effort is resources for hours a day for days: it is work, not calendar time. In an effort driven task, the duration is the effort between resources per hour per day: more resources, fewer days. For example, a forty-hour task with a person working eight hours a day last five days; With two people it lasts two point five days, and the effort is still forty hours.

### Effort driven vs duration driven
**Effort driven**
- More resources → **less duration**
- Ex: paint a wall
- Ex: write documentation
- It can be accelerated (crashing)
**Duration driven**
- The duration **does not decrease** with more resources
- Ex.: setting of concrete
- Ex: customs release
- It only changes with another technique or technology
> Narration: In effort driven tasks, more resources mean less duration, like painting a wall. They can be accelerated with crashing. In duration driven, the duration does not decrease even if we add people, such as concrete setting or customs clearance. It only changes with another technique or technology.

### Resource calendars
**Utilization**
- Hours assigned to each resource per day or week
- Overtime = **overallocated**
- Detected with resource conflicts
**Leisure**
- Hours available without assigned homework
- Used to **reassign** work
- Consider holidays, vacations and part time
> Narration: A resource's calendar shows its utilization: the hours allocated per day or week. If it exceeds its day, the resource is overallocated, and this is detected as a resource conflict. It also shows your free time: the hours available without homework, useful for reallocating work, considering holidays, vacations and part-time.

### Quiz: In a RACI matrix, each activity must have:
- a) Multiple approvers
- b) Exactly an approver (A)
- c) No one responsible
- d) Only consulted
**Correct: b** — A single A per activity, and at least one R.

### Quiz: 3 resources work 8 hours a day for 4 days. The total effort is:
- a) 12 hours
- b) 32 hours
- c) 24 hours
- d) 96 hours
**Correct: d** — 3 × 8 × 4 = 96 horas-persona.

### Quiz: What is a duration driven task?
- a) concrete curing
- b) paint a wall
- c) Write tests
- d) Dig trenches
**Correct: a** — Curing does not speed up with more people.

### Case study
**Prompt:** A lasts 5 days with Ana and Luis at 8 hours/day each. B lasts 4 days with Ana at 4 h/day. C lasts 3 days with Luis at 8 hours/day. (a) Total effort. (b) Effort of Ana and Luis. (c) An 80-h effort driven task must last 5 days with 8 h/day: how many people?
**Solution:**
- A = 2 × 8 × 5 = 80 h B = 1 × 4 × 4 = 16 h C = 1 × 8 × 3 = 24 h
- Total effort = 80 + 16 + 24 = **120 hours**
- Ana = 40 + 16 = **56 h** · Luis = 40 + 24 = **64 h** (56 + 64 = 120)
- Personas = 80 / (5 × 8) = **2 personas**

### Exam summary
- **RACI**: R executes · A approves · C consults · I informs
- **A single A** and at least one **R** per activity
- **Effort** = resources × hours/day × days
- **Effort driven** is shortened with resources · **duration driven** no
- Calendars: **use** and **free time**
> Narration: To take to the exam: in R A C I, R executes, A approves, C consults and I reports; each activity carries a single A and at least one R. Effort is resources per hour per day per day. Effort driven tasks are shorter with more resources and duration driven tasks are not. And resource calendars show utilization and free time.

## 08 - Costs- estimate, reserves and baseline
*Spec:* `specs/Project Development 1 - 08 - Costs- estimate, reserves and baseline.json` · Source: class slides

### Costs: estimate, reserves and baseline
*From cost per activity to budget and financing*
<sub>Project Development 1 · Topic 8</sub>
> Narration: In this video we see how project costs are estimated, the difference between contingency reserve and management reserve, the cost baseline and financing requirements.

### Bottom up cost estimate
**Activity → Deliverable → Phase → Total**
- **Activity**: Personnel, materials, equipment, licenses
- **Deliverable**: Sum of activities
- **Phase**: Sum of deliverables
- **Total**: Project estimate
*The cost of each identified resource is estimated and added upwards, from activity to total.*
> Narration: The estimate is bottom up. The cost of each activity is estimated according to its resources: personnel, materials, equipment and licenses. Then the activities of each deliverable, the deliverables of each phase, are added, and the total estimate of the project is obtained.

### Cost of an activity
- Staff: `Cost = rate × hours` — hours of effort for each resource
- Activity cost: `Personnel + materials + equipment` — licenses included if applicable
- Example: `40 h × Q150 + Q2,500 + Q1,000 = Q9,500` — 6,000 personnel + 2,500 materials + 1,000 equipment
> Narration: The cost of an activity adds personnel, which is the rate for the hours of effort, plus materials, equipment and licenses. For example, forty hours at one hundred and fifty quetzales is six thousand; plus two thousand five hundred materials and one thousand equipment: nine thousand five hundred quetzales.

### Reservations
**Contingency reserve**
- For **known risks** and cost variations
- It is defined after **risk analysis**
- This is usually % of the activity (e.g. 5%)
- The team can use it **without** additional authorization
**Management reserve**
- For the **unknown** (unforeseen events)
- According to the finance management plan
- Typically 5%–10% of **baseline**
- Requires **authorization** to use
> Narration: The contingency reserve covers known risks and cost variations. It is defined after risk analysis, is usually a percentage of the activity, and can be used by the team without additional authorization. The management reserve covers the unknown. It is defined by the financial management plan, is usually between five and ten percent of the baseline, and requires authorization to use.

### From estimates to budget
- Cost Baseline: `Estimaciones + contingencia` — It is what is controlled with the schedule
- Project budget: `Baseline + management reserve` — total amount approved
- Authorization: `Budget + authorization = baseline` — it is not changed without change control
> Narration: The cost baseline is the sum of the estimates plus the contingency. The project budget is the baseline plus the management reserve: the total amount. And the budget, along with the authorization, becomes the approved baseline, which only changes with change control.

### Financing requirements
1. **Export tasks and schedule dates**
2. **Assign cost and payment method (start, close or accumulated)**
3. **Sort by payment date and accumulate**
4. **Graph the cost curve and financing**
> Narration: To build the funding requirements: first, export the tasks and dates from the schedule. Second, assign the cost of each task and its payment method: at the beginning, at closing or accumulated. Third, sort by payment date and calculate the accumulated cost. And fourth, graph the cost curve and financing requirements by period.

### Quiz: The contingency reserve is used to:
- a) The unknown
- b) Scope changes
- c) Known risks and cost variations
- d) Pay bonuses
**Correct: c** — Covers identified risks; the unknown is the management reserve.

### Quiz: Baseline of Q52,500 and management reserve of 10%. The total budget is:
- a) Q57,750
- b) Q52,510
- c) Q5,250
- d) Q47,250
**Correct: a** — 52,500 + 5,250 = Q57,750.

### Quiz: The bottom up estimate is calculated:
- a) With a previous project
- b) With a percentage of the total
- c) With the customer's opinion
- d) Adding activities, deliverables and phases
**Correct: d** — Each activity is estimated and added upwards.

### Case study
**Prompt:** Three activities cost A = Q10,000, B = Q25,000 and C = Q15,000. The contingency is 5% of each activity and the management reserve is 5% of the baseline. (a) Baseline. (b) Management reserve. (c) Total budget.
**Solution:**
- Estimaciones = 10,000 + 25,000 + 15,000 = **Q50,000**
- Contingencia = 5 % × 50,000 = **Q2,500**
- Baseline = 50,000 + 2,500 = **Q52,500**
- Management reserve = 5% × 52,500 = **Q2,625**
- Presupuesto = 52,500 + 2,625 = **Q55,125**

### Exam summary
- Activity cost = **personnel + materials + equipment**
- Estimation **bottom up**: activity → deliverable → phase
- **Contingency**: known risks · team uses it
- **Management reserve**: the unknown · requires authorization
- **Baseline** = estimates + contingency · **budget** = baseline + management reserve
> Narration: Takeaway for the exam: The cost of an activity is personnel plus materials plus equipment, and is estimated from the bottom up. The contingency covers known risks and the team uses it. The management reserve covers the unknown and requires authorization. The baseline is the estimates plus the contingency, and the budget is the baseline plus the management reserve.

## 09 - Risks- qualitative-quantitative analysis and responses
*Spec:* `specs/Project Development 1 - 09 - Risks- qualitative-quantitative analysis and responses.json` · Source: class slides

### Risks: analysis and responses
*How project risks are identified, qualified and responded to*
<sub>Project Development 1 · Topic 9</sub>
> Narration: In this video we see what a risk is, how it is written, how it is analyzed qualitatively and quantitatively, how the rating and risk score are calculated, and the response strategies.

### What is a risk?
**Threat (negative effect)**
- Event or condition **uncertain**
- Affects at least one objective: time, cost, scope or quality
- If it happens, it becomes a **problem**
**Opportunity (positive effect)**
- Event or condition **uncertain**
- Same scope: time, cost, scope or quality
- If it happens, it becomes a **benefit**
- If the risk has already occurred, it is an **issue** (fact)
> Narration: A risk is an uncertain event or condition that, if it occurs, affects at least one objective: time, cost, scope, or quality. If the effect is negative it is a threat, and if it occurs it becomes a problem. If the effect is positive it is an opportunity, and if it occurs it becomes a benefit. And when the risk has already occurred, it stops being a risk and becomes an issue or fact, an issue.

### How to write at risk
**Correct**
- **If** <uncertain event> occurs, **task may** <impact>
- Ex: If the supplier delivers late, the task may finish late
- Indicate **what** the risk is and its effect
**Incorrect**
- “There is a risk of finishing late”
- “There is a risk that it will be more expensive”
- Only mention the **impact**, not the cause
> Narration: The correct wording is: if such an uncertain event occurs, the task can have such an impact. For example, if the supplier delivers late, the task may finish late. Indicates what the risk is and its effect. It is incorrect to say there is a risk of finishing late, or of it being more expensive: they only mention the impact, not the cause.

### Qualitative vs quantitative analysis
**Qualitative**
- **Probability** (cannot be 0)
- **Impact** on agreed scale (high/medium/low, 1–5…)
- Used to create categories
**Quantitative**
- Impact on **days** of the schedule
- Impact on **money** of the budget
- It must be **coherent** with the qualitative
- High impact → significant delay or cost
> Narration: Qualitative analysis assigns probability, which cannot be zero, and impact, on a scale agreed upon by the team. It is used to create categories. Quantitative analysis measures the impact in days of the schedule and in dollars of the budget, and must be consistent with the qualitative analysis: a high impact implies a significant delay or cost, or affecting the critical path.

### P × I rating (example 1–5 scale)
| risk | P | I | P × I | Category |
|---|---|---|---|---|
| R1 threatens | 4 | 5 | 20 | Extreme |
| R2 threatens | 3 | 3 | 9 | High |
| R3 threatens | 2 | 2 | 4 | Moderate |
| R4 opportunity | 3 | 2 | −6 | Moderate |

*Note:* Example categories: low 1–3 · moderate 4–6 · high 8–12 · extreme 15–25 · risk score = 20 + 9 + 4 − 6 = 27
> Narration: The rating is probability by impact. In this example with a scale of one to five: R1, four times five, twenty, extreme. R2, three times three, nine, stop. R3, two for two, four, moderate. And R4 is an opportunity: three times two, six, with a negative sign; To classify, the absolute, moderate value is used. The project risk score adds the threats and subtracts the opportunities: twenty plus nine plus four minus six, twenty-seven.

### Response strategies
| Answer | What are you doing |
|---|---|
| **Escalar** | Passes the risk to a higher level (program or organization) |
| **Evitar** | Change the process or deliverable to eliminate the risk |
| **Transferir** | Passes it on to someone else: insurance or provider |
| **Mitigar** | Add actions that reduce probability, impact, or both |
| **Aceptar** | Active (contingency reserve) or passive (no action) |

*Note:* Opportunities: exploit · improve · share · scale · accept
> Narration: Responses to a threat. Escalate: Moving the risk to a higher level, such as the program or organization. Avoid: Change the process or deliverable to eliminate the risk. Transfer: Pass it to another entity, such as an insurer or provider. Mitigate: Add actions that reduce the probability, the impact, or both. And accept: actively, with a contingency reserve, or passively, without any action. For opportunities it is exploited, improved, shared, scaled or accepted.

### After answering
**Derived risks**
- **Residual**: what remains after mitigating
- **Secondary**: new risk caused by mitigation
- They are recorded and monitored
**Not everything is answered**
- Reply adds **tasks and costs**
- There may be a lack of time or resources
- Sometimes responding costs **more** than the impact
- An **owner** monitors and updates the registry
> Narration: Residual risk is what remains after mitigation. Secondary risk is a new risk that arises from implementing mitigation. Both are recorded and monitored. Nor are all risks responded to: responding adds tasks and costs, time or resources may be lacking, and sometimes responding costs more than the impact. Each risk has an owner who monitors it and updates the registry.

### Quiz: What is a correct wording of a risk?
- a) There is a risk of finishing late
- b) The project will be more expensive
- c) There will be delays
- d) If the supplier delivers late, the task may finish late
**Correct: d** — Includes the uncertain event and its impact on the task.

### Quiz: Taking out insurance for a risk is a response to:
- a) Avoid
- b) Transfer
- c) Mitigate
- d) passively accept
**Correct: b** — Transfer passes the risk to another entity, such as an insurer.

### Quiz: Threats with a rating of 20 and 9, and an opportunity with a rating of 4. The risk score is:
- a) 25
- b) 33
- c) 17
- d) 29
**Correct: a** — The chances remain: 20 + 9 − 4 = 25.

### Case study
**Prompt:** Scale 1–5. R1 threat: P = 3, I = 4. R2 threat: P = 2, I = 5. R3 opportunity: P = 4, I = 2. (a) Rating of each risk. (b) Risk score. (c) R1 is mitigated and its probability drops to 1: new risk score?
**Solution:**
- R1 = 3 × 4 = **12** · R2 = 2 × 5 = **10** · R3 = 4 × 2 = 8, with negative sign = **−8**
- Risk score = 12 + 10 − 8 = **14**
- Mitigando R1: 1 × 4 = **4**
- New risk score = 4 + 10 − 8 = **6**
- Review if the mitigation creates a **secondary risk** and what remains as **residual**

### Exam summary
- Risk = **uncertain** event; if it happens it is an **issue**
- Wording: **If** <event> **task can** <impact>
- Grade = **P × I** · opportunities subtract from **risk score**
- Answers: **escalate, avoid, transfer, mitigate, accept**
- **Residual** (remains) · **secondary** (new) · not everything is answered
> Narration: Takeaway to the exam: a risk is an uncertain event, and if it occurs it is an issue. It is worded: if such an event occurs, the task can have such an impact. The rating is probability by impact, and the opportunities subtract from the risk score. The answers are escalate, avoid, transfer, mitigate and accept. The residual risk is what remains, the secondary risk is new, and not all risks are responded to.

## 10 - Execution, quality, procurement and closure
*Spec:* `specs/Project Development 1 - 10 - Execution, quality, procurement and closure.json` · Source: class slides

### Execution, quality, procurement and closure
*Latest areas of focus of the project*
<sub>Project Development 1 · Topic 10</sub>
> Narration: In this video we see the focus areas of execution, monitoring and control, and closure, the three quality processes, quality metrics, procurement strategy and the key documents for each area.

### The five areas of focus
**start → Plan → Execute → Monitor → Closing**
- **start**: Minutes and interested parties
- **Plan**: Plans and baseline
- **Execute**: Deliverables and equipment
- **Monitor**: Measurement and control
- **Closing**: final report
*Monitoring and control areas accompany execution: they measure performance and evaluate changes*
> Narration: Let's remember the five areas of focus: initiation, planning, execution, monitoring and control, and closing. Today we see the last three. Monitoring and control accompanies execution: measures performance and evaluates changes.

### Quality management processes
| process | What is done | Result |
|---|---|---|
| **Planificar** | Identify standards and metrics; document how compliance will be demonstrated | Metrics and criteria |
| **Gestionar** | Executable quality assurance activities | Quality report |
| **Controlar** | Measure, inspect, analyze and correct | Measurements and change requests |

*Note:* Requirements ↔ deliverables · acceptance criteria → traceability matrix → quality metrics
> Narration: The three quality processes. Plan: Identify standards and metrics, and document how compliance will be demonstrated. Manage: execute quality assurance activities, which produces quality reports. And control: measure, inspect, analyze and correct, which generates measurements and change requests. Everything starts from the requirements and acceptance criteria, connected by the traceability matrix.

### Quality metrics
**What is**
- Describes **an attribute** of the product or project
- Indicate **how compliance will be verified**
- Defined when planning quality
**Examples**
- % of tasks completed **on time**
- **Failure rate** · number of **defects**
- Downtime
- Errors per line of code · customer satisfaction
> Narration: A quality metric specifically describes a product or project attribute and how its compliance will be verified. It is defined when planning quality. Examples: percentage of tasks completed on time, failure rate, number of defects, downtime, errors per line of code, and customer satisfaction.

### Procurement strategy
**What is**
- **high level** plan
- How resources will be obtained, internally or externally
- Coordinates with schedule and budget
**What's included**
- Analysis **make or buy**
- List of **preferred suppliers**
- **Types of contracts** to use
- Procurement timeline and **milestones**
> Narration: The procurement strategy is a high-level plan that describes how project resources will be obtained, internally or externally, coordinated with schedule and budget. It includes the make-or-buy analysis, preferred supplier list, contract types to use, and procurement timeline and milestones.

### Documents by focus area
| Area | Key documents |
|---|---|
| **Execution** | Deliverables, performance data, quality reports, lessons learned, issues log |
| **Monitoring and control** | Performance information, quality measurements, change requests, forecasts |
| **Monitoring and control** | Change requests approved, deliverables accepted (validate scope) |
| **Cierre** | final report |

*Note:* Manage knowledge → lessons learned · implement risk response → issue log
> Narration: Documents by area. In execution: deliverables, work performance data, quality reports, lessons learned and issues registry. In monitoring and control: performance information, quality control measurements, change requests and forecasts. Evaluating changes results in approved requests, and validating the scope results in accepted deliverables. And in closing: the final report.

### Quiz: Measuring results, inspecting deliverables and correcting defects is:
- a) Quality plan
- b) Manage quality
- c) Quality control
- d) Close the project
**Correct: c** — To control is to measure, analyze and correct.

### Quiz: What is a quality metric?
- a) Number of defects per deliverable
- b) Number of meetings
- c) Sponsor name
- d) Minute date
**Correct: a** — You describe a measurable attribute and how it is verified.

### Quiz: The make or buy analysis belongs to:
- a) The final report
- b) The risk register
- c) The RACI matrix
- d) The acquisition strategy
**Correct: d** — Defines whether resources are obtained internally or with suppliers.

### Case study
**Prompt:** In a software project: (1) metrics and acceptance criteria are defined; (2) scheduled audits and tests are executed; (3) deliverables are inspected and defects are corrected. (a) Classify each activity as planning, managing, or controlling quality. (b) Give a metric for (3). (c) What document is generated upon closing?
**Solution:**
- (1) Define metrics and criteria = **plan** quality
- (2) Perform scheduled audits and tests = **manage** quality
- (3) Inspect and correct = **control** quality
- Metric for (3): **number of defects** per deliverable or failure rate
- At closing: **final report** (with lessons learned)

### Exam summary
- Quality: **plan** (metrics) · **manage** (assurance) · **control** (measure and correct)
- **Metric** = attribute + how to verify
- **Acquisitions**: make or buy · suppliers · contracts · milestones
- Monitoring and control: **change requests** and **accepted deliverables**
- Closing: **final report**
> Narration: To take to the exam: in quality, plan defines the metrics, manage executes the assurance and control measures and corrects. A metric is an attribute and the way to verify it. Procurement strategy includes make or buy, suppliers, contracts, and milestones. Monitoring and control produces change requests and accepted deliverables. And the closing produces the final report.

