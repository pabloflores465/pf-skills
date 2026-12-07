# MVP rules: the 28 applications, one per course

Extracted from the "Application to the MVP" section of each `summaries/<course>.md`. To see the detail
of a video, go to `summaries/<course>.md`. For the literal content (tables, formulas and
code), go to `courses/<course>.md`.

## Artificial Intelligence
The whole course comes from general knowledge (no slides); verify with the professor. It applies if the MVP includes AI/ML or search functions.
1. Evaluate every classifier with a confusion matrix, precision, recall and F1, not just accuracy (video 04).
2. Separate validation data to choose hyperparameters (polynomial degree, λ, C, γ, k) and do not select by training fit (videos 02, 03, 05, 08).
3. Standardize/normalize variables before regularizing or clustering (videos 03 and 08).
4. Apply defenses against overfitting: L2/L1 regularization, dropout or early stopping (videos 03 and 07).
5. For routes or cost optimization, use A* with an admissible heuristic or uniform cost, not BFS (video 01).
6. Make the classifier decision threshold configurable (0.5 by default) (video 04).
7. Choose the output and loss function according to the problem: sigmoid/binary cross-entropy, softmax/multiclass cross-entropy (video 07).
8. Include unit tests with the course's numerical cases (regression R² = 0.98, metrics 0.85/0.80/0.67, P(B|A) ≈ 0.583, K-means J = 4) (videos 02, 04, 06, 08).

## Collaboration and Productivity Software
The course is about selecting and integrating collaboration tools and enterprise systems, not about building software; it applies to the MVP mainly in how the team is organized and, if the product is of the CRM/ERP/LMS/HRMS type or has approval flows, in its functional requirements. All of its content is general knowledge.
1. Justify each tool or dependency with the 5-criteria matrix and at least one measurable benefit.
2. Work with a prioritized backlog and sprints; launch a pilot with few users first, with training and a success metric.
3. A single source of truth per entity (customer, product, inventory): no duplicates and automatic propagation between modules.
4. Approval flows as form → approval → notification → record, modeled beforehand in BPMN with lanes per role.
5. Instrument KPIs with formula and target (churn = lost/initial, NPS = % promoters − % detractors, CSAT, resolution time).
6. Documents and deliverables with version control, group permissions and a change log with approval.
7. Asynchronous collaboration by default (comments, statuses, notifications) if users are in different time zones.
8. Validate any data migration with tests before go-live, and measure process time and errors before and after.

## Database Systems 1
1. Domain ER diagram with a PK on every table, declared FKs and junction tables for each N:M; schema in 3NF.
2. Every FK with explicit ON DELETE/ON UPDATE (RESTRICT for history, CASCADE for detail, SET NULL for optional) and the InnoDB engine.
3. Domain constraints in the DB: NOT NULL, UNIQUE (email), CHECK (amounts > 0, states in a closed list), DEFAULT.
4. Money in DECIMAL(10,2), never FLOAT/DOUBLE.
5. All SQL access with prepared statements; dynamic order/columns through an allowlist; DB user with least privilege.
6. Multi-row operations in short transactions, with a fixed lock order and retry on error 1213.
7. Indexes for frequent queries (equality first, range afterwards), verified with EXPLAIN; no functions on indexed columns.
8. Versioned schema migrations applied in stages (dev → QA → production).
9. Files (images, PDF) outside the main tables: external storage with a path + MIME type.
10. Lists with ORDER BY + LIMIT/OFFSET and the slow query log active for diagnosis.

## Database Systems 2
1. Money, order and billing data in a relational ACID database (InnoDB), with an explicit PK and FK on all relationships; MyISAM forbidden for business data.
2. Multi-record operations (order+detail, transfers) inside an all-or-nothing transaction; automated test that interrupts halfway and verifies that no partial records remain.
3. Backups + archived log with point-in-time recovery, multiplexed log and space alert; tested restore.
4. Never use ROWID/physical addresses as an identifier; use the PK.
5. Queries: filter before joining, project only necessary columns, indexes on filter fields; review the plans of critical queries.
6. Sessions and carts in key-value (e.g. Redis) with TTL; variable catalog in documents if applicable (documented polyglot persistence).
7. If MongoDB is used: model by access patterns, embed what changes together, reference the unbounded, $set for partial updates, and document the model.
8. Analytical reports outside the transactional database (denormalized table via ETL).
9. REST API with semantic HTTP verbs and JSON.
10. Separate drafts from published content and cache in layers (CDN) if the product publishes content.

## Electrical Circuits 1
- The course does not apply to a generic software product: it covers electrical circuit analysis (Kirchhoff, transients, phasors, power, resonance, two-ports, dB), with no content on architecture, data, security or software processes. Moreover, the whole course comes from the syllabus and general knowledge, not from class slides.
- Only if the MVP is an electrical calculation or simulation tool, in order of priority:
  1. Validate every result with physical invariants as automated tests: power balance, KCL/KVL and S² = P² + Q².
  2. Use the course's solved cases as test cases with expected values (e.g. I₁ = 2.73 A, τ = 1 s → 7.59 V, Z = 36.06∠33.69° Ω, P_max = 9 W).
  3. Handle complex numbers with output in rectangular and polar form.
  4. Classify RLC responses by comparing α with ω₀ and declare the steady state at 5τ.
  5. Apply the correct dB formulas (10·log power, 20·log voltage; dBm referred to 1 mW).

## Electrical Circuits 2
- The course does not apply to a generic software product: it covers three-phase systems, transients, Laplace, stability, filters, two-ports, op-amps and Fourier, with no content on architecture, data, security or software processes. The only transferable part is the Boolean logic from video 01.
- In order of priority:
  1. (Any MVP) For business rules with several Boolean conditions, write the truth table, simplify it (SOP/Karnaugh) and cover all combinations with a parameterized test.
  2. (Any MVP) Exclude and test the forbidden or invalid input combinations.
  3. (Electrical calculation MVP only) Use the solved cases as tests with expected values (e.g. 120 V → 208 V, Q_C ≈ 42.1 kVAR, V_on = 30 V, H(0) = 6, THD ≈ 41 %).
  4. (Electrical calculation MVP only) Verify invariants: sum of currents = 0 in 3 wires, S² = P² + Q², stability only with all poles at Re < 0.
  5. (Electrical calculation MVP only) Model physical limits: op-amp saturation at ±V_cc and the number of harmonics used in THD.

## Engineering Economics
1. Prepare the MVP business case with the 4 project sections and decide viability with VP ≥ 0 at the TMAR over an explicit horizon (video 12).
2. Classify MVP costs (infrastructure, licenses, staff) as investment, fixed and variable, stating what each variable depends on (e.g. active users) (video 12).
3. Set the TMAR with the WACC and evaluate build/buy decisions with VP, including the do-nothing option (video 08).
4. Compare services with contracts of different durations over the MCM or with annual value; do not use payback as the only criterion (video 09).
5. Project revenue and costs with separate growth rates (geometric gradient), handling the i = g case (video 07).
6. Choose among mutually exclusive alternatives with incremental analysis, not with the highest individual TIR; verify uniqueness of the TIR (video 10).
7. In component replacement decisions, ignore sunk costs and compare VA of current costs (video 11).
8. If the MVP includes financial functions: implement factors F/P, P/F, P/A, A/P, F/A, A/F, P/G, A/G and geometric gradient as pure functions with tests on the course values (videos 04-07).
9. If the MVP shows rates: show the effective annual rate alongside the nominal one, indicating simple/compound and m (video 03).

## Entrepreneurship and Guatemalan Reality
Videos 01–03 (history, economic systems, country indicators) do not apply to software: they are socioeconomic context that serves the business case, not technical decisions. Videos 04–07 do apply:
1. Formulate the customer hypothesis and the metric that validates it before building; build only the minimum to test it.
2. Validate the problem with interviews in The Mom Test style (past facts, not opinions) before programming features.
3. Instrument the AARRR funnel from the first release, with events for acquisition, activation, retention, referral and revenue.
4. Define explicit criteria for persisting or pivoting based on data (e.g. weekly repurchase, willingness to pay).
5. Complete the Business Model Canvas and the ERIC matrix to decide which features enter the MVP and which are eliminated.
6. Attack first the funnel stage with the largest drop through experiments with a defined success metric.
7. Develop in sprints of 1 to 4 weeks (or Kanban with WIP) with a backlog prioritized by a Product Owner.
8. Record the real traction metrics (customers, sales, growth) for the pitch and prioritize an architecture whose costs do not grow at the rate of users.

## Foundations of Social Order
The course does not apply to a software product: it is the history of ideas and institutions (Greece, Rome, Middle Ages), with no technical, process or product content that translates into requirements, rules or tests. At most it leaves general analogies that are not verifiable:
- Balance of powers (Rome's checks and balances) as a background idea for separating responsibilities; the course does not apply it to systems, so it is not an MVP requirement.
- No other bullets can be derived without going beyond the file's content.

## Free Configuration Course 2
The course covers statistics and data science; it applies to the MVP only if the product generates random numbers, measures performance or includes predictive models. By priority:
1. Generate tokens, passwords and keys with a CSPRNG; never use Mersenne Twister or LCG for security.
2. Define latency objectives as queue probability (P(latency > threshold)) and model the request load as Poisson(λ).
3. Report averaged performance metrics with their standard error σ/√n and at least 30 samples.
4. Fix and record seeds in tests, simulations and experiments so that they are reproducible.
5. If there is a classifier: threshold chosen by cost of errors, with confusion matrix, precision, recall, F1 and AUC; never accuracy alone with imbalanced classes.
6. Avoid data leakage: preprocess inside each CV block, use the test set only once and validate with future data in time series.
7. If there is regression: standardize, regularize (λ by CV) and document the assumption diagnosis (residuals, VIF).
8. If there is user segmentation: k-means with k chosen by elbow and silhouette; reduce dimensionality with PCA computed by SVD.

## General Systems Theory
1. Formulate the MVP objectives in SMART form, with a metric, a numerical target and a deadline (e.g., "90 % of tickets in under 4 h this quarter"). Reject vague objectives. (04)
2. Develop in increments that work (incremental, evolutionary or Unified Process), not waterfall, while the requirements are volatile. (08, 09)
3. Classify the requirements according to QFD and turn the expected ones (availability at peak hours, usability, installation) into verifiable criteria. Prioritize through negotiation and validate with a technical review. (10)
4. Model before designing: use cases, an ERD with one identifier per entity, and a state diagram for each entity with a lifecycle. (11)
5. Use a layered or MVC architecture with modules of high cohesion and low coupling. Treat security and logging as cross-cutting aspects, and reuse tested components such as authentication. (09, 12)
6. Apply Mandel's three rules to the interface: control and undo, low memory load and visual consistency. Test it with prototypes, which are redone with quality before going to production. (09, 12)
7. Implement a control loop for each objective: metric (sensitivity) → alert or report (channel) → correction (motor). Measure effectiveness and efficiency separately. (05)
8. Measure quality with the DRE = E / (E + D) for each version, with a target of at least 0,90, and track progress weekly. (13)
9. Define the system boundary and its environment (actors and external systems) in a context diagram, and classify each module by IS type (TPS, MIS, DSS) to guide its design. (03, 07)

## Human Factor
The course deals with people management, not software engineering; it applies only if the MVP manages personnel or as a team standard. Priorities:
1. Do not release with known security defects; record the decision and the alternatives evaluated (video 08).
2. If there is payroll or HR: parameterize Guatemalan legal rates (IGSS 4.83%/10.67%, overtime +50%, 15 vacation days) and verify them against current law (video 04).
3. Calculate aguinaldo, bono 14 and severance with the course rules and tests with the case Q6,000 × 3 years = Q18,000 (video 04).
4. Implement people KPIs with the exact formulas: turnover, absenteeism, time to hire (video 04).
5. Model the hiring flow planning → profile → recruitment → selection → onboarding, with hard/soft skills in the profile (video 03).
6. Apply rules without discrimination: same position, same salary conditions (video 01).
7. Offer work climate surveys and 360° evaluation if the scope includes performance (videos 02 and 06).
8. For the MVP team: common objective, explicit review criteria and private feedback (videos 05 and 07).

## Intelligent Systems
The course is about AI fundamentals (models, formulas and numerical examples), not about building products; it applies to the MVP only if the MVP includes AI features or decision automation, and all its content is general knowledge, not class slides. In that case:
1. For automatic rule-based decisions, keep a declarative rule base separate from the engine, with an explanation of which rules fired.
2. Choose the approach by task: rules (symbolic) when the knowledge is explicit; a learned model (connectionist) when there is data; encoder to classify/extract, decoder to generate.
3. Declare measurable latency (ms) and throughput (queries/s) targets for each inference endpoint.
4. Compare compute cost by total energy and cost per task (E = P·t, cost = E·rate), and estimate with Amdahl before optimizing.
5. Hyperparameters by cross-validation, with cross-entropy loss for classifiers and calibration measurement.
6. Expose the generation temperature as a configurable parameter (low = precise, high = creative).
7. If there is reward learning, configurable ε exploration and recording of the cumulative reward.

## IP Technology
1. Require HTTPS/TLS (443) with a valid certificate on all external traffic and do not allow any plaintext channel (HTTP, FTP, Telnet). Administration is done only over SSH or VPN. (05, 06)
2. Use SHA-256 or a stronger algorithm for integrity (HMAC when authentication is needed) and AES to encrypt data. MD5 and SHA-1 are forbidden. (05)
3. The deployment's network rules end in «deny all» and open only the necessary ports. The database and internal services sit in a private network (RFC 1918), with no direct access from the Internet. (03, 04, 05)
4. Put rate limits on public endpoints and anti-DDoS protection in front of the service. (06)
5. Make 3-2-1 backups, encrypted and verified by hash. Define numeric RPO and RTO and test restoration. (07)
6. Set a measurable availability target (e.g. 99,9 % = 8,76 h of downtime per year) and add redundancy, load balancing and failover according to that target. (09)
7. Package the services in containers (versioned Dockerfile). If the team is small, deploy on PaaS. (09)
8. Choose and document the transport for each channel: TCP for data that needs reliable delivery, UDP only for real time that tolerates loss. (01, 02)
9. Only if the MVP integrates IoT or voice: MQTT over TLS (8883) with unique credentials and OTA for the devices, and voice QoS targets (< 150 ms, jitter < 30 ms, loss < 1 %). (08, 10)

## Operating Systems
The course covers the internal operation of the OS, not application development, and all of its content is general knowledge; even so, several ideas translate into rules for the application:
1. All state shared under concurrency (counters, balances, inventory) protected with a lock, transaction or atomic operation; a concurrent test that verifies the exact result.
2. Avoid deadlocks: a fixed global lock acquisition order, reserve resources at once and use timeouts; no indefinite waits.
3. Background jobs with a declared queue policy, aging if priorities are used, and wait and turnaround time metrics.
4. Long operations outside the UI/request thread; estimate with Amdahl before parallelizing.
5. Caches with LRU eviction, a measured hit rate and a computed effective access time (EAT).
6. Prefer events/webhooks over continuous polling; transfer large files by streaming.
7. User files with separate metadata, explicit permissions, a size limit and complete space release on delete.
8. Isolation between users: no user accesses another's data; the application runs without elevated privileges.

## Project Development 1
1. Define the MVP scope with a statement (deliverables, measurable acceptance criteria and explicit exclusions) and a deliverable WBS.
2. Keep a traceability matrix requirement ↔ deliverable ↔ acceptance criterion; no requirement without a deliverable and no deliverable without a requirement.
3. Evaluate every scope change with the triple constraint; reject more scope without more time or more cost.
4. Keep a risk register with the "If… it may…" wording, P × I, category, response, owner and risk score.
5. Estimate with PERT (O + 4M + P)/6, build the network diagram and watch the critical path and slack.
6. Assign RACI with exactly one A and at least one R per deliverable; do not overallocate anyone.
7. Define verifiable quality metrics (defects, failure rate, downtime) with their measurement method.
8. Budget bottom-up, with separate contingency reserve and 5–10 % management reserve.
9. Document the make-or-buy analysis for each external service or third-party component.

## Project Development 2
1. Choose the life cycle with the 5 dimensions and the Stacey matrix; for an MVP with ambiguous requirements use agile and, to deploy, a predictive procedure (hybrid).
2. Set up continuous integration with unit, smoke, regression and end-to-end tests that run on every integration.
3. Write the stories as "As a… I want… so that…" with verifiable acceptance criteria, and turn them into acceptance tests (ATDD/BDD) before programming.
4. Keep a backlog prioritized by value with a single Product Owner and a written Definition of Done.
5. Deliver working software every 2 weeks to 2 months and measure progress by finished functionality, not by hours.
6. Limit WIP per column and measure lead time and delivery rate; use the daily burndown to detect delays.
7. Do a time-boxed spike before estimating work with unknown APIs or technologies.
8. Integrate external vendors with defined milestones and document whatever the sector's regulation requires.
9. Hold a retrospective after each delivery, with few actions and no blame.

## Real-Time Computer Systems
The course applies mainly to embedded systems with an RTOS; for a general software product it applies partially (concurrency, queues, response times). Prioritized bullets:
1. All data shared between threads/tasks protected with a mutex or atomic operation; race condition test.
2. Locks acquired in a fixed global order and with a timeout to avoid deadlocks.
3. Response-time requirements with an explicit deadline, classified hard/firm/soft and measured in the worst case (R ≤ D).
4. Short event handlers that delegate heavy work to background tasks/queues.
5. FIFO queues with bounded capacity and a defined policy when full; verify the consumption rate ≥ production rate.
6. Resource pools (connections, buffers) controlled with a counting semaphore.
7. If the MVP includes hardware/embedded: static memory or pools on critical paths and a schedulability test (RM/EDF).

## Risk Analysis and Management
1. Apply role-based access control and show only the necessary data (confidentiality).
2. Record every modification of critical data in an audit log and protect integrity with hashes or signatures.
3. Set an availability target (e.g., 99.9 % ≈ 8.76 h/year) and back it with verified backups and a recovery plan.
4. Separate duties in critical operations: the person who initiates cannot approve.
5. Immediately revoke all access and sessions of a terminated user.
6. If cards are processed, mask everything except the last 4 digits and encrypt at rest and in transit (PCI DSS); if there are European users, comply with GDPR.
7. Keep a risk register (asset, threat, vulnerability, protection) prioritized by severity, frequency and probability.
8. Justify each control with ALE before − ALE after − cost > 0 and assign a response (reduce, assign, avoid, accept).
9. Require SLAs with metrics and penalties from hosting providers.

## Robotics and Process Automation
The course is mainly about hardware and physical control; it applies to a software MVP only if it integrates devices, IoT, routes or vision. The transferable rules are:
1. Segment the network and apply access control and patches to every connected component (IEC 62443, DMZ) (video 08).
2. Use MQTT (publish/subscribe) or OPC UA to integrate devices/IoT (video 08).
3. Separate supervision (alarms, history, HMI) from the real-time control logic (video 08).
4. For routes: precomputed graph + A*/Dijkstra on static maps; RRT in changing environments; verify collisions segment by segment (video 05).
5. Fuse noisy data sources by weighting them by uncertainty (Kalman) and store the uncertainty with each estimate (video 06).
6. Structure computer vision as a pipeline of stages that can be tested separately, with configurable thresholds (video 07).
7. Run control loops with a fixed sampling period, configurable gains, anti-windup, and simulate before deploying (videos 03–04).
8. Validate geometric inputs (workspace, singularities) and return "no solution" explicitly (video 02).

## Security
1. SQL queries always parameterized, DB user with least privilege and server-side validation of all client data (OWASP A03).
2. Passwords with a slow salted hash (bcrypt), MFA for privileged accounts, lockout after failed attempts and rate limiting on login.
3. TLS on all traffic with a valid certificate + HSTS; sensitive data encrypted at rest.
4. Role-based authorization (RBAC matrix) and an audit trail of relevant actions (OWASP A01, A09).
5. Output encoding + CSP against XSS; anti-CSRF tokens and SameSite cookies.
6. Deployment hardening: no default credentials, DB not exposed, only 80/443 public, app behind a reverse proxy/WAF.
7. Defined RTO and RPO, automatic 3-2-1 backups with frequency ≤ RPO and restore testing.
8. Data classification and verification of applicable regulations (GDPR, PCI DSS) before handling personal data or payments.
9. Dependency review against CVEs and the OWASP Top 10 2021 checklist before every release.

## Strategic Planning
The course is about management, not technical topics; apply it to the MVP as a framework for product and measurement, not implementation.
1. Define 1 quarterly objective with 3–5 measurable KRs (baseline value → target) and instrument its measurement in the product.
2. Write the product mission with what, for whom, where, how and for what; score it ≥ 9/10.
3. Complete the Value Proposition Canvas and map each MVP feature to a customer pain or gain.
4. Apply ERIC to the scope: list what is eliminated and reduced (cost) and what is raised and created (value).
5. Choose an explicit Porter generic strategy to avoid becoming "stuck in the middle".
6. Assign one indicator per BSC perspective (retention, cycle time, revenue, learning).
7. Validate with a prototype and a pilot before scaling (innovation funnel).
8. Include data protection as a legal factor in the product's PESTEL.
9. Record deliberate and emergent initiatives per cycle to measure the deliberate %.

## Systems Analysis, Design and Manufacturing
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

## Systems Architecture- Behavior and Optimization
1. Write fewer than 10 architectural drivers as 6-part quality scenarios with numeric measures, and validate them with a scenario → module → status matrix.
2. Keep the architecture level in line with the MVP (no overdesign): a monolith with presentation/business/data layers, and microservices only if there is justified independent deployment.
3. Stateless REST API as the single contract: resources in plural, POST→201, GET/PUT/DELETE, correct 400/403/404/500 codes, session in a client token.
4. Apply the security checklist: parameterized queries (SQLi), output escaping (XSS), per-resource authorization (direct references), CSRF protection, protected session and maintained configuration.
5. CI/CD pipeline with GitHub/Jenkins or equivalent: each commit builds and runs tests; merge blocked if review, unit tests or SonarQube fail; dev, UAT and production environments.
6. Package a single image in Docker and promote it across environments.
7. Slow tasks (emails, reports) in an asynchronous job queue; expensive results in cache; static assets on a CDN.
8. Test suite: unit, smoke, functional, regression (reviewed every sprint) and integration; stress test with JMeter and measurement with PageSpeed Insights.
9. External integrations: events + API with queues and retries for real time; ETL with data validation for batches; document the APIs.
10. Record a 5-step RCA for every production incident.

## Systems Metrics, Modeling and Simulation
1. Size the backend capacity with queueing theory: measure λ and μ and require ρ = λ/(s·μ) < 1 at peak, with an alert before reaching 1 (video 06).
2. Estimate job queue latency with W and Wq of M/M/1 and validate with Little's law on observed metrics (video 06).
3. Design load tests with Poisson/exponential arrivals, several replications and statistics, not a single run (videos 03, 05).
4. In A/B or performance experiments, compare variants in the same period and load to avoid hidden variables; define factor, response and minimum duration (videos 02, 07).
5. Model the domain with entities, attributes, state and events that change it before data design (videos 01, 02).
6. Fix and record random generator seeds in simulations and tests (video 09).
7. Fit input distributions to real data with goodness of fit (chi-square or K-S) before using them (video 09).
8. Verify and validate any model or forecast against historical data before deciding with it, and document it (videos 04, 07, 10).

## Technology Business Administration
1. Define a measurable SLA: target availability, declared maintenance window, times by priority (P1 2 h, P2 8 h, P3 48 h) and response time ≤ 2 s with maximum concurrent users.
2. Specify the utility and warranty of each main feature; do not release without covering availability, capacity, continuity and security.
3. Pass every change through request → impact → approval → risks → apply, and record it in a change and configuration database.
4. Test and validate each release before releasing it, and monitor incidents in operation.
5. Document PBAs and user profiles and size capacity for the peak hourly load.
6. Keep a risk register with exposure = probability × impact and periodic reviews.
7. Maintain a single, simple service catalog (KISS) with the business view separate from the technical one.
8. Justify the MVP with a business case: capital vs operating costs, net benefit and B/C ratio > 1.
9. Collect feedback (surveys) and incorporate it into the continuous improvement plan.

## Telecommunications Networks
The course covers telecommunications infrastructure; it applies to the MVP in dimensioning, QoS and architecture principles, not in implementing operator protocols.
1. Define QoS/SLA with measurable target metrics: latency, jitter, loss, availability (video 03).
2. Apply AAA (authentication, authorization, accounting) at the entry point (video 02).
3. Encrypt data in transit (presentation layer, video 01).
4. Size with `usuarios × ancho de banda por usuario` in the worst case and calculate oversubscription (videos 02–03).
5. Continuously monitor traffic intensity (req/s, bps) and use it for dimensioning and usage-based billing (video 03).
6. Separate the control plane and the data plane; centralize identity in a single service (video 12).
7. Design the core as redundant, without business logic, and with fault management and real-time supervision (videos 02, 08).
8. Model sessions as an explicit state machine and add a checksum to messages (video 06).
9. Keep a device registry with blocking of stolen devices (video 10).
10. Test or simulate the load before deploying (video 03).

## Wireless Systems
The course covers the physical layer and radio propagation; it applies little to a typical software MVP, because those functions are handled by the hardware and the standards (Wi-Fi, LTE). It is relevant only if the product plans links, processes signals or depends on wireless connectivity. Transferable rules:
1. If the product depends on a wireless link, compute the link budget and require a positive margin with a reserve for fading (video 07).
2. Adapt the quality/rate to the connection state: with a weak signal, lower the order and prioritize robustness (video 04).
3. Add error detection and correction to data transmitted over noisy channels (video 01).
4. Make the dB ↔ linear and dBm ↔ mW conversions explicit and test them (videos 01, 07).
5. Verify that the required rate does not exceed the estimated channel capacity (Shannon, video 01).
6. Calibrate any coverage model with real measurements and reserve a statistical margin (1,28σ for 90 %) (video 08).
