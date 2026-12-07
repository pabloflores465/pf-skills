<!-- hash: f4b2ddab646f -->
# General systems theory — summary

Videos 01 to 11 are based on the class slides; 12 and 13, on the syllabus and general knowledge.

## 01 - Paradigms: reductionist approach vs. systems approach

**Key concepts**
- Paradigm: a model or pattern that serves as an example for solving problems (Kuhn). Bertalanffy introduced the systems paradigm around 1930, and it was accepted from 1945 onward.
- It models objects that have purposes, within a delimited environment, and that evolve without losing their identity (Le Moigne). When modeling, three aspects are considered: functional, organic and genetic.
- The reductionist approach analyzes the parts separately and then superimposes them. The systems approach considers the whole, the environment, the components and their interactions.
- Objectives of GST: with little ambition, to find isomorphisms between disciplines; with much, to build a "system of systems" with a gestalt function (the whole is different from the sum of its parts).
- Boulding's 9 levels of complexity:
  1. Static (atom)
  2. Simple dynamic (solar system)
  3. Cybernetic (thermostat)
  4. Open (cell)
  5. Genetic-social (plants)
  6. Animal
  7. Human
  8. Social structures (company)
  9. Transcendent

**Rules applicable to a software product**
- Analyze the product's problems by considering the interactions among its modules and with the environment (users, third parties), not only each module separately.

**Suggested artifacts**
- Context diagram: the system with its parts, its interactions and its environment.
- Table with the complexity levels.

## 02 - Areas of application of GST, synergy, conglomerate and recursiveness

**Key concepts**
- Areas of application:
  - Cybernetics (Wiener): communication and control, feedback, homeostasis.
  - Information theory: its formula is that of entropy with the sign changed.
  - Game theory (von Neumann and Morgenstern).
  - Decision theory: statistics and probabilities.
  - Factor analysis: reducing a multivariate problem to a few independent dimensions.
  - Systems engineering: human-machine systems.
  - Operations research: mathematical models and algorithms to optimize decisions.
- Synergy: the whole is different from the sum of its parts, because it arises from interactions (Fuller; Aristotelian postulate).
- Conglomerate: a set without synergy, where the whole equals the sum of its parts. What separates it from a system is the absence of relationships among the parts.
- For Drucker, the company is a whole with synergy.
- Recursiveness: a system is made up of subsystems, which in turn are made up of sub-subsystems. It is the hierarchization of systems.

**Rules applicable to a software product**
- Decompose the product recursively: system → subsystems or modules → components, each one as a whole with its own responsibility.
- To choose among alternatives under uncertainty, use data and probabilities (decision theory). To allocate resources, use optimization models (operations research).

**Suggested artifacts**
- Recursive decomposition tree of the system.
- Table relating each problem to its area of application.

## 03 - Basic systems concepts: entity, attribute, relationship, boundary, environment, entropy and types

**Key concepts**
- System according to Puleo: entities with attributes, related to one another, situated in an environment and oriented toward an objective. Functions: input, process and output.
- Entity: concrete (measurable) or abstract. Attribute: a property. Relationship: internal or external, reciprocal or one-way.
- Subsystem: elements with specialized functions. Boundary: what separates the system from its environment and defines what belongs to it. Environment: the conditions that influence the system. Model: an input-output type simplification. Structure: the stable interrelations among the elements.
- Entropy: disorder or uncertainty. Information is the main negentropic current. Circularity: self-causation (A → B → C → A).
- Properties:
  - Complexity.
  - Variety (number of elements) and variability (maximum possible relationships, n!).
  - Equifinality: the same final state from different initial conditions.
  - Multifinality: different final states from similar initial conditions.
  - Homeostasis.
  - Teleology.
  - Viability.
- Types of system: open (exchanges with the environment) or closed; cybernetic (self-regulating) or trivial (responds predictably).
- Feedback: negative feedback regulates and produces homeostasis; positive feedback reinforces variation and produces morphogenesis.
- Black box: the process is unknown. White box: it is known.

**Rules applicable to a software product**
- Explicitly define the system boundary: what belongs to it and what is environment (actors and external systems).
- Describe each domain entity with its attributes and relationships.
- Every system function has its inputs, process and outputs defined.

**Suggested artifacts**
- Boundary and environment diagram (context).
- Table of entities, attributes and relationships.
- Input-process-output diagram.

## 04 - System objectives and systems management

**Key concepts**
- Objectives make it possible to measure the system's performance and are defined from the start.
- There are strategic objectives (statements of principles that provide cohesion) and operational or tactical objectives (tasks that are achievable and measurable).
- SMART according to Drucker: specific, measurable (e.g., +10 % in sales), achievable and agreed, realistic with the available resources, and time-bound.
- Churchman's method for setting objectives: (1) propose candidate objectives according to the output streams; (2) apply the sacrifice test: are other objectives sacrificed to meet this one?; (3) if so, the candidate is a real objective. The common mistake is to settle for the obvious.
- Systems management: planning, organizing, integrating, directing and controlling resources. At the macro level the system is controlled; at the micro level, each subsystem.
- Self-learning: the system changes how it performs a task. Self-organization: it changes its structure.
- Legitimization: degree of interaction with the environment. The example is unfriendly software that the engineer refuses to modify and that nobody uses.
- Example of a SMART objective: "respond to tickets in under 4 hours in 90 % of cases during the next quarter."

**Rules applicable to a software product**
- Every product objective is formulated in SMART form, with a metric, a numerical target and a deadline. Objectives such as "improve the service" are prohibited.
- Separate the strategic objectives (purpose) from the operational ones (targets measurable per iteration).
- To confirm that a candidate objective is real, apply the sacrifice test: identify which other objective is given up for it.
- The product adapts according to user feedback (legitimization). There is no "closed" requirement that prevents adjusting usability.

**Suggested artifacts**
- Table of objectives with their type (strategic or operational), metric, target and deadline.
- Matrix of candidate objectives with the result of the sacrifice test.

## 05 - System control: levels, effectiveness-efficiency-effectivity and control subsystems

**Key concepts**
- Control: measuring performance, comparing it with the objectives and correcting deviations, at all three levels. It includes internal management control and external audits.
- Levels: strategic (long term), tactical (coordinates an area) and operational (routine tasks).
- According to Drucker: effectiveness = doing the right things (the "what", general objectives); efficiency = doing them well (the "how", resources versus results); effectivity = both at once (specific objectives).
- Control subsystems: sensitivity (measures and compares against a standard) → feedback channel (carries the corrective information) → motors (plan and execute the correction) → energy resources. In a thermostat: the thermometer, the air, the cooling and the electricity.

**Rules applicable to a software product**
- Each operational objective has a control mechanism: a measured metric, a comparison threshold and a defined corrective action.
- Measure effectiveness (whether the requested functionality is met) and efficiency (cost or resources per result) separately.
- Implement the control loop: telemetry (sensitivity) → alerts or reports (channel) → responsible party or automation that corrects (motor).

**Suggested artifacts**
- Quality dashboard with the 4 subsystems assigned.
- Table of effectiveness, efficiency and effectivity with their indicators.

## 06 - System dynamics: synergy diagrams, feedback and Forrester diagrams (Vensim)

**Key concepts**
- System dynamics: models and simulation of behavior over time, with endogenous and exogenous influences.
- Synergy diagram (of influences): an arrow H → C indicates that the output of H is an input of C. A + relationship goes in the same direction; a − relationship goes in the opposite direction.
- A simple structure has no closed paths; a complex one has loops.
- A positive cycle reinforces variation and has an even number of negative relationships. A negative cycle counteracts it and has an odd number.
- Forrester diagram: translates the causal diagram into equations and simulation. It has levels (accumulate, e.g., the population), flows (change the levels: births, deaths, sales) and auxiliaries (rates and constants). Vensim is used.
- Chicken example: initial level of 240; between 2 and 50 births per month; between 1 and 5 deaths; between 0 and 10 % are sold.

**Rules applicable to a software product**
- For each growth or saturation loop of the product, identify whether it is positive or negative by counting the negative relationships.
- To project cumulative metrics (users, inventory, debt), model levels and flows with explicit rates.

**Suggested artifacts**
- Causal diagram with its polarity.
- Forrester diagram.
- Simulation in Vensim.

## 07 - Organizational systems, types of information systems and the analyst's role

**Key concepts**
- The organization is an open sociotechnical system (Velásquez). The analyst investigates informal channels, interdependencies, key people and critical communication links.
- Types of information systems:
  - TPS: high-volume routine transactions; provides speed and accuracy.
  - KWS: creates and integrates knowledge.
  - OAS: productivity of data workers (documents, groupware, projects).
  - DSS: unstructured decisions with flexible reports; supports the decision, does not replace it.
  - MIS: periodic fixed-format reports, based on TPS data.
  - ESS: for senior management, with strategic trends; developed internally and incrementally.

**Rules applicable to a software product**
- Classify each product module by IS type (TPS, MIS, DSS, ESS…) and adjust its design to that type: a TPS prioritizes accuracy and volume; an MIS, fixed-format reports; a DSS, flexible user-defined queries.
- Decision modules (DSS) recommend and leave the final decision to the human.
- Before designing, map the information channels, the interdependencies and the key people.

**Suggested artifacts**
- Table of needs versus IS type (e.g., deposits → TPS, monthly report → MIS, branch location → DSS, 5-year trends → ESS).
- Map of the organization's information flows.

## 08 - The software product and process: framework activities and prescriptive models

**Key concepts**
- Software is both a product and a vehicle. According to Pressman, it consists of programs, documents and data.
- Software is developed, not manufactured. It does not wear out, but it deteriorates with changes. It tends toward reusable components.
- The 7 domains: systems, application, engineering and sciences, embedded, product line, web and AI.
- The process is organized as activity → action → task (e.g., a unit test). It is adaptable, not rigid.
- The 5 framework activities: communication, planning, modeling, construction (code and tests) and deployment (delivery and feedback).
- Umbrella activities: tracking and control, risk, quality assurance, technical reviews, measurement, configuration, reuse and work products.
- Flows: linear, iterative, evolutionary and parallel.
- Models:
  - Waterfall: for clear requirements; the client sees the product at the end. Its V variant links quality to each stage.
  - Incremental: delivers increments that already work.
  - Evolutionary: for requirements that change.

**Rules applicable to a software product**
- If the requirements are not clear or the client wants to see something soon, use an incremental or evolutionary model, not waterfall.
- Each delivered increment must work.
- Every modification goes through testing, because software deteriorates with changes.
- Keep the umbrella activities active throughout the entire project: risk management, quality assurance, configuration management (version control) and measurement.

**Suggested artifacts**
- Project plan with tasks, risks, resources and schedule.
- Diagram of the chosen process flow.
- Risk register.

## 09 - Specialized process models and the Unified Process

**Key concepts**
- Prototypes: rapid design of what is visible to refine the requirements. The risk is that the prototype ends up being the product, with low quality.
- Spiral (Boehm): combines iteration with the systematic nature of waterfall, reduces risk in each cycle and uses anchor points to ensure commitment.
- Specialized models: component-based (reuses prefabricated pieces); formal methods (mathematical specification, software with almost no defects, expensive); aspect-oriented (cross-cutting concerns such as security, fault tolerance or concurrency).
- Unified Process (Jacobson, Booch, Rumbaugh): use-case driven, architecture-centric, iterative and incremental.
- Phases of the Unified Process:
  - Inception: preliminary use cases, tentative architecture, risks.
  - Elaboration: 5 views of the architecture and its baseline.
  - Construction: code, unit tests, integration and acceptance.
  - Transition: user tests and manuals.
  - Production: monitoring and support.

**Rules applicable to a software product**
- Discard or redo prototypes with quality standards before taking them to production.
- Treat security and logging as cross-cutting aspects implemented at a single point, not repeated in each module.
- Reuse tested components (e.g., authentication) instead of building them from scratch.
- Establish the architecture baseline before building.
- Each iteration includes unit, integration and acceptance tests.

**Suggested artifacts**
- Preliminary use cases.
- Architecture document in 5 views, with its baseline.
- Iteration plan by phase of the Unified Process.

## 10 - Requirements engineering: tasks, stakeholders and quality function deployment

**Key concepts**
- A requirement is a characteristic that the system must have. Analysis seeks to understand the situation, because solving the wrong problem satisfies no one.
- The 7 tasks: inception (scope), elicitation, elaboration, negotiation (priorities and conflicts), specification, validation (technical review) and change management. Some occur in parallel.
- Elicitation problems (Christel and Kang): scope, understanding and volatility.
- Stakeholder: whoever benefits directly or indirectly from the system (Sommerville and Sawyer). Each one has their point of view. Conflicts are documented and decided by the person leading the project.
- QFD translates needs into technical requirements and distinguishes three types:
  - Normal: explicit; if present, the client is satisfied.
  - Expected: implicit, such as easy to use, reliable or easy to install; their absence generates great dissatisfaction.
  - Exciting: exceed expectations.

**Rules applicable to a software product**
- Classify each requirement as normal, expected or exciting. Make the expected ones explicit (e.g., "it does not go down at peak hours", "it is easy to use") as verifiable requirements.
- When the scope exceeds the budget, prioritize through negotiation with the stakeholders and document the decision.
- Validate the specification with a technical review involving engineers, clients and users.
- Record and control requirement changes throughout the project.

**Suggested artifacts**
- List of stakeholders with their point of view.
- Table of requirements classified according to QFD and with priority.
- Reviewed specification.
- Change log.

## 11 - Requirements modeling: scenarios, data, classes, flow and behavior

**Key concepts**
- Modeling is the first technical sketch and deals with the what, not the how. It has three objectives: describe the need, serve as a basis for design and produce verifiable requirements. It must be correct, complete and consistent.
- The 5 models: scenarios (use cases with actors), data (ERD), classes (attributes, operations, CRC, UML), flow (DFD) and behavior (states in response to events).
- Data object: data only, represented as a table with an identifier as key (e.g., the ISBN). Its attributes name or describe the instance, or reference another table.
- Approaches: structured (data and processes separately) and object-oriented. Domain analysis looks for reusable patterns.
- Arlow and Neustadt's rules: high abstraction; each element must contribute understanding; leave infrastructure and non-functional aspects for design; minimize coupling; keep it simple.

**Rules applicable to a software product**
- Every entity in the data model has a unique identifier that acts as a key, and its references to other entities are expressed as relationship attributes.
- Each main use case has actors and scenarios defined before designing.
- Every entity with a lifecycle (e.g., available → borrowed) has a state diagram with the events that cause each transition.
- Do not choose an engine or infrastructure during modeling: that decision is made in design.

**Suggested artifacts**
- Use case diagram.
- ERD.
- Class diagram or CRC cards.
- DFD.
- State diagram.

## 12 - Design concepts: architecture, components and user interface
(source: general knowledge)

**Key concepts**
- Design translates the requirements into a representation that can be evaluated before programming, moving from the what to the how. It covers data, architecture, interface and components, and proceeds from the general to the detailed.
- Concepts: abstraction, modularity, information hiding, functional independence (high cohesion and low coupling), refinement and refactoring (improving the design without changing its behavior).
- Architecture: the global structure, with styles such as layers, MVC or client-server, and the way quality attributes are met. Components: interfaces, data structures and algorithms of each module, designed for reuse.
- Mandel's golden rules for the interface: give control to the user (interrupt and undo), reduce their memory load (visible options, default values) and be consistent. Test with prototypes.

**Rules applicable to a software product**
- Each module or class has a single responsibility. "Manager" classes that schedule, charge and notify at the same time are prohibited; separate them into modules.
- Separate presentation, business logic and data (layers or MVC).
- Modules expose an interface and hide their internal details.
- User actions can be undone or interrupted where appropriate.
- Options are visible and have default values.
- Buttons, colors and patterns are consistent across all screens.
- Refactor only with tests that confirm the behavior does not change.

**Suggested artifacts**
- Layered or MVC architecture diagram.
- Specification of the component interfaces.
- Interface prototype and user testing.

## 13 - Software project management: the 4 Ps and process and project metrics
(source: general knowledge)

**Key concepts**
- The 4 Ps: people (the most important factor), product (scope and objectives), process (activities and model) and project (time, cost and risks).
- Managing is planning the scope, the schedule and the resources; monitoring against the plan; correcting; and managing the risks and the changes.
- Measure (a single value, e.g., 120 errors), metric (the quantitative degree of an attribute) and indicator (a view of the process, project or product).
- Process metrics are strategic, are taken from many projects and serve to improve the process (errors before delivery, defects delivered). Project metrics are tactical: effort, cost, progress and quality.
- LOC measures size and depends on the language. Function points measure functionality and do not depend on the language.
- An error is found before delivery; a defect, after.
- `DRE = E / (E + D)`, and the closer to 1, the better (e.g., 180 / (180 + 20) = 0,90).

**Rules applicable to a software product**
- Record separately the errors found before delivery and the defects reported in production, and calculate the DRE for each version with a target (e.g., ≥ 0,90).
- Estimate size and effort with function points when language independence is required.
- Track progress against the plan weekly (project metric) and apply corrective actions.

**Suggested artifacts**
- DRE calculation.
- Project metrics dashboard (progress, effort, cost).
- Plan with scope, schedule, resources and risks.

## Application to the MVP
1. Formulate the MVP objectives in SMART form, with a metric, a numerical target and a deadline (e.g., "90 % of tickets in under 4 h this quarter"). Reject vague objectives. (04)
2. Develop in increments that work (incremental, evolutionary or Unified Process), not waterfall, while the requirements are volatile. (08, 09)
3. Classify the requirements according to QFD and turn the expected ones (availability at peak hours, usability, installation) into verifiable criteria. Prioritize through negotiation and validate with a technical review. (10)
4. Model before designing: use cases, an ERD with one identifier per entity, and a state diagram for each entity with a lifecycle. (11)
5. Use a layered or MVC architecture with modules of high cohesion and low coupling. Treat security and logging as cross-cutting aspects, and reuse tested components such as authentication. (09, 12)
6. Apply Mandel's three rules to the interface: control and undo, low memory load and visual consistency. Test it with prototypes, which are redone with quality before going to production. (09, 12)
7. Implement a control loop for each objective: metric (sensitivity) → alert or report (channel) → correction (motor). Measure effectiveness and efficiency separately. (05)
8. Measure quality with the DRE = E / (E + D) for each version, with a target of at least 0,90, and track progress weekly. (13)
9. Define the system boundary and its environment (actors and external systems) in a context diagram, and classify each module by IS type (TPS, MIS, DSS) to guide its design. (03, 07)
