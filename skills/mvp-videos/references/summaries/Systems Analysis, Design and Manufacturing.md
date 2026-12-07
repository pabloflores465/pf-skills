<!-- hash: 18feb48a8cf3 -->
# Systems Analysis, Design and Manufacturing (summary)

## 01 - Systems, software life cycle and project concepts
**Key concepts**
- Computer system = hardware + software + people; what the client explained is almost never what they needed.
- ISO/IEC 12207, 6 processes: analysis (requirements, feasibility, risks, quality) → design (architecture, diagrams) → implementation → integration → testing → delivery (client acceptance).
- Traditional/waterfall: sequential, the client sees the end result, change is expensive; agile: iterative and incremental, short deliveries, the client participates.
- Project (PMBOK, ICB/IPMA, PRINCE2): temporary with a unique result.
- Power/interest matrix: high/high manage closely; high power/low interest keep satisfied; low power/high interest keep informed; low/low monitor.
- Retrospective: what worked, what to improve, what was learned, impediments.

**Rules applicable to the product**
- Gather requirements from all stakeholders before building; do not program from a single vague sentence.
- Register the stakeholders and classify them in the power/interest matrix.
- Document each requirement with stakeholder, description, category, priority and acceptance criteria.
- Deliver in short iterations that the client validates before the end.
- Close each iteration with a retrospective that produces improvement actions.
- Require client acceptance before delivery to production.

**Suggested artifacts**
- Stakeholder power/interest matrix.
- Table of life-cycle processes with their outputs.
- Retrospective minutes.

## 02 - Requirements gathering and prioritization (techniques, MoSCoW, QFT)
**Key concepts**
- Requirement (SWEBOK): a property the software must exhibit; functional vs non-functional.
- Good requirement: clear, necessary, complete, verifiable, consistent, prioritized, modifiable, feasible, correct.
- Techniques: interviews, surveys (remote users, quick statistics), facilitated sessions/JAD, prototypes (confusing requirements), observation.
- Minimum per requirement: stakeholder, description, category, priority, acceptance criteria (e.g. REST authentication: each user has a password; unauthenticated users access nothing; authenticated users only orders and catalog).
- Prioritization factors: value, cost, risk, learning, dependencies.
- MoSCoW: Must, Should (temporary alternative), Could, Would/Won't.
- QFT (6 steps): focus → produce (without judging) → improve (open/closed) → prioritize → next steps → reflection.

**Rules applicable to the product**
- Classify each requirement with MoSCoW and deliver the Musts first.
- Write verifiable acceptance criteria per requirement.
- Deny all access to unauthenticated users and limit authenticated users to the actions of their role.
- Prioritize first the questions that change the design or the scope (web or mobile, banking integrations, user access).
- Use prototypes when the requirements are confusing.

**Suggested artifacts**
- Requirements table (stakeholder, description, category, priority, criteria).
- MoSCoW list.
- List of prioritized QFT questions.

## 03 - Requirements classification and documentation + mind maps
**Key concepts**
- User requirements (natural language, anyone understands them) vs system requirements (detailed, the basis of the design, they may go into the contract).
- Functional (what it does and even what it must NOT do) vs non-functional (reliability, response time, storage; they may be more critical; frequent conflicts).
- Non-functional: product (usability, efficiency, performance, space, reliability, portability), organizational (standards, methodology, delivery), external (interoperability, legal, privacy, security, ethical).
- Verifiable: "easy to use" → after 2 h of training all functions are used and errors drop by half.
- Domain: for privacy, do not store card numbers.
- Requirements document: WHAT, not HOW; IEEE structure (introduction, index, general description, specific requirements, appendices).
- Mind map: central idea → secondary ideas → subtopics (XMind, MindMeister, Lucidchart, OmniGraffle).

**Rules applicable to the product**
- Express each non-functional requirement with a measurable metric (e.g. "with 50 simultaneous users, each search responds in < 2 s"; "< 2 s with 500 concurrent users").
- Do not store credit card numbers.
- Keep the requirements document free of design decisions (no class diagram or DB engine).
- Classify each non-functional requirement as product, organizational or external.

**Suggested artifacts**
- Requirements document with IEEE structure.
- Requirements classification table.
- Project mind map.

## 04 - Methodologies: Waterfall, Scrum, XP and others (APF, PRINCE2, PRISM)
**Key concepts**
- Traditional: sequential, PMI/PMBOK. Agile Manifesto: individuals > processes, working software > extensive documentation, collaboration > contract, responding to change > plan.
- Scrum: Product Owner, Scrum Master, Developers; Product Backlog, Sprint Backlog, increment, Definition of Done, stories; sprint 1–4 weeks; Planning, Daily (≤ 15 min), Refinement, Review, Retrospective.
- XP (Kent Beck, iterations 1–3 weeks): stories with story points (split if > 3 weeks), velocity, KIS, CRC cards, spikes, refactoring, unit tests before the code, pair programming, continuous integration, automated daily regression, acceptance tests from stories.
- APF (changing scope), PRINCE2 (controlled environment, business case, board), PRISM (sustainability).

**Rules applicable to the product**
- Define a Definition of Done: a story is finished only if it is tested and approved by the Product Owner.
- Use fixed-length sprints (e.g. 2 weeks) with Planning, Daily ≤ 15 min, Review and Retrospective.
- Split any story estimated at more than 3 weeks.
- Write unit tests before the code and integrate continuously.
- Run regression daily and automatically.
- Derive acceptance tests from each user story.

**Suggested artifacts**
- Product Backlog and Sprint Backlog.
- Definition of Done.
- CRC cards.

## 05 - UML diagrams: use cases, classes, objects, states, components, deployment, sequence and collaboration
**Key concepts**
- Use cases: actors, cases with a verb phrase; document name, description, requirements, constraints, pre- and postconditions.
- Classes: name, attributes, methods; interface with at least one implementation; multiplicity 1, 0..1, *, 0..*, 1..*.
- Relationships: bidirectional/unidirectional association, aggregation (empty diamond, the part survives), composition (filled diamond, the part depends on the whole), inheritance, ternary.
- States: Created → Shipping (request shipment) → Delivered (confirm arrival) → Closed; Created → Cancelled (cancel order); transition trigger [guard] / effect.
- Components (required interfaces, ports) and deployment (physical nodes, which components run on each node).
- Sequence: synchronous (waits for return), asynchronous, return, reflexive, lost/found; collaboration = the same messages as links.

**Rules applicable to the product**
- Model as composition (cascading deletion of the parts) the entities whose life depends on the whole (e.g. Order → OrderLine) and as aggregation those that survive.
- Declare the multiplicity of each relationship (e.g. Person 1 — 0..* Car; Patient 1 — 0..* Appointment).
- Model the states of entities with a life cycle and allow only the defined transitions (e.g. cancel only from Created).
- Document each use case with pre- and postconditions and constraints.
- Specify which components are deployed on each node.

**Suggested artifacts**
- Use case, class, state, sequence and deployment diagrams.

## 06 - Software estimation: traditional and agile methods (T-shirt sizes, Planning Poker)
**Key concepts**
- Estimating = the value of a future event; document the assumptions.
- Traditional: historical, group consensus (average), expert judgment (the most used).
- Agile: it estimates complete functions; they must be converted to points for velocity.
- Sizes: XS 0–1, S 2–3, M 5–8, L 13–20, XL 40, XXL 100–∞.
- Planning Poker (modified Fibonacci): 1, 2, 3, 5, 8, 13, 20, 40, 100, ∞, ?; steps: prepare → understand → vote → discuss minimum and maximum → vote again.

**Rules applicable to the product**
- Record in writing the assumptions of each estimate.
- Convert sizes to story points with the table to calculate velocity.
- When votes differ greatly, discuss the minimum and maximum and vote again; do not average or discard.
- Calculate velocity with the points completed per sprint.

**Suggested artifacts**
- Size → story points conversion table.
- Story estimation (e.g. XS button 1, S login 3, M PDF report 8, L payment gateway 20).

## 07 - Planning: WBS, CPM-critical path, PERT and Gantt
**Key concepts**
- Plan (by consensus): define activities (WBS) → order and dependencies → assign resources and estimate → calculate the schedule.
- Discrete vs continuous activities.
- CPM: slack = late − early; critical path = slack 0; its duration = project duration.
- PERT: te = (a + 4m + b) / 6; σ² = ((b − a)/6)² (e.g. (4 + 24 + 14)/6 = 7 days).
- Gantt: bars by dates, parallelism, dependencies; responsibility matrix without overassignment.
- Agile planning: Sprint Planning, commitment, self-assignment, sprint length fixed in advance.

**Rules applicable to the product**
- Break down the work with a WBS before scheduling.
- Calculate the critical path and ensure that its activities are not delayed.
- Assign an owner to each task without overassigning anyone.
- Estimate uncertain tasks with PERT (three estimates).

**Suggested artifacts**
- WBS, CPM graph with slack, PERT calculation, Gantt, responsibility matrix.

## 08 - Risk management: analysis, matrices and response strategies
**Key concepts**
- Risk = P(x) × severity (e.g. 0.3 × 8 = 2.4); risk register; reliability.
- Categories: known, predictable, unpredictable; operational, financial, security, reputational aspects.
- Iterative process: identify → analyze → prioritize (impact/severity matrix) → respond with a contingency plan; documented in the risk management plan.
- Identification: historical, brainstorming/experts, analysis by phase.
- Responses: accept, transfer (insurance, supplier), avoid (technology the team masters), reduce (daily backups).
- Transfer: coverage, insurance (premium), diversification.

**Rules applicable to the product**
- Maintain a risk matrix with probability, severity and risk = P × S, sorted from highest to lowest.
- Assign each risk a strategy and a contingency plan.
- Make daily backups of the database.
- Control scope changes with a change control process and agile deliveries.
- Reassess the risks throughout the project, whenever there is new information.

**Suggested artifacts**
- Risk matrix and risk management plan with contingencies.

## 09 - GoF design patterns: creational, structural and behavioral
**Key concepts**
- GoF (Gamma, Helm, Johnson, Vlissides, 1994): 23 patterns in creational, structural and behavioral; supported by single responsibility and open/closed.
- Creational: Factory Method, Abstract Factory, Builder, Prototype, Singleton (one instance, global access; beware of threads; it violates single responsibility).
- Structural: Adapter (client, target interface, adapter, adaptee; third-party or legacy code), Bridge, Composite, Decorator, Facade, Flyweight, Proxy.
- Behavioral (11): Chain, Command, Iterator, Observer, State, Strategy, Interpreter, Mediator, Memento, Visitor, Template Method.
- Common downside: more classes and interfaces, more complexity.

**Rules applicable to the product**
- Wrap any incompatible third-party library or API (payments, shipping) with an Adapter instead of modifying it.
- Implement algorithms that are interchangeable at runtime (discounts, payment methods) with Strategy.
- Notify subscribers (stock, events) with Observer.
- If Singleton is used (configuration, logs), make it safe against multiple threads.
- Apply a pattern only when the problem justifies it.

**Suggested artifacts**
- Need → pattern → category table.
- Adapter class diagram.

## 10 - Architecture patterns: layers, pipes and filters, client-server and MVC
**Key concepts**
- Architecture pattern = global structure (components and communication) vs design = local problem.
- Layers: presentation → business → data; each layer uses only the one below.
- Pipes and filters: filters transform, pipes connect (compilers, ETL, Unix `|`).
- Client-server: defined protocol; the basis of the Internet; it evolves into N layers.
- MVC: model (data and rules), view (user), controller (input, joins both).
- Master-slave (DB replicas) and service-oriented.

**Rules applicable to the product**
- Separate presentation, business logic and data access; each layer calls only the one immediately below.
- Prevent the view from modifying data directly: go through the controller.
- Implement batch transformation processes (ETL, nightly reports) as a pipeline of chained steps with a single responsibility.
- Define the client-server protocol explicitly.

**Suggested artifacts**
- Architecture diagram with combined patterns.

## 11 - Software testing: unit, smoke, functional, regression, integration and security
**Key concepts**
- Order: unit → smoke → functional → regression → integration; security throughout the cycle.
- Unit: written by development, automated in the pipeline before deploying, test-first.
- Smoke: a subset of key functions of the build; if it fails, stop and request a new build.
- Regression: all (the most expensive), selection, prioritization (criticality, impact, frequency), hybrid; automated, reviewed every sprint.
- Integration: top-down, bottom-up, hybrid, big bang; green unit tests do not guarantee the whole.
- Security: each role sees only its modules, screens and menus; each user only their data; encryption in the DB and in transit; SQL injection, XSS, sessions, third-party services.

**Rules applicable to the product**
- Run automated unit tests in the pipeline and block deployment if they fail.
- Run a smoke test for each build and stop testing if it fails.
- Maintain an automated regression suite prioritized by criticality.
- Test with several accounts of different roles that each role sees only its modules and menus.
- Verify that each user only accesses their own data.
- Encrypt passwords and cards in the DB and in transit.
- Test SQL injection, XSS and session handling.
- Define security standards at the start of the project.

**Suggested artifacts**
- Test plan by type, smoke suite, regression suite, access control tests by role.

## 12 - Software documentation and technical debt
**Key concepts**
- Technical (architecture, DB, UML, structure, classes; Javadoc, DocFX, PHP Documentor; Confluence, Markdown, LaTeX) vs end-user (reference manual = every function; guide = step-by-step task; PDF, printed, online).
- Specific, concise and relevant documentation.
- Technical debt: future extra work due to shortcuts; causes time to market, poor code review, little testing, lack of knowledge; it is paid with refactoring.
- If it is not paid: lower quality, production failures, more QA cycles, slow development.
- Management: make it visible (register it), prioritize with a value/effort matrix, technical debt tree.

**Rules applicable to the product**
- Document architecture, DB and UML, and comment the code with a generated documentation tool.
- Register each shortcut taken as visible technical debt in the backlog.
- Prioritize debt with a value/effort matrix and pay it with planned refactoring.
- Require code review and testing so as not to accumulate debt.
- Deliver user documentation (step-by-step guide or reference manual).

**Suggested artifacts**
- Technical document, user manual or guide, technical debt register with value/effort matrix.

## Application to the MVP
1. Document each requirement with stakeholder, description, category, MoSCoW priority and verifiable acceptance criteria; build the Musts first.
2. Write the non-functional requirements with metrics (e.g. response < 2 s with N concurrent users) and do not store card numbers.
3. Separate presentation / business / data layers (MVC: the view does not touch data) and wrap third-party APIs with an Adapter.
4. Model entities with explicit multiplicity, composition or aggregation and a state machine with only valid transitions.
5. Pipeline with test-first unit tests, smoke per build, automated regression and integration; block deployment if they fail.
6. Security tests by role: each role sees only its menus, each user only their data, no unauthenticated access; encryption in the DB and in transit; test SQL injection and XSS.
7. Work in fixed sprints with a Definition of Done (tested and approved by the PO) and a retrospective at closing.
8. Maintain a risk matrix (P × S) with strategy and contingency; daily DB backups.
9. Estimate with Planning Poker/sizes, record assumptions and calculate velocity.
10. Register technical debt, prioritize it by value/effort and pay it with refactoring.
