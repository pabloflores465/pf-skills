<!-- hash: 1e0f6027af72 -->
# Systems architecture, behavior and optimization — summary

## 01 - Fundamentals: systems architecture, the architect's role and Docker containers
**Key concepts**
- ANSI/IEEE 1471-2000: architecture = fundamental organization of a system: components, relationships (among themselves and with the environment) and the principles that govern its design and evolution.
- Conceptual model with structure, behavior and views; computer system = hardware + software + people.
- Architecture pattern: strategy with a structural scheme for recurring problems.
- Questions for studying an architecture: decisions and requirements; modularization and connections; achieved vs. expected performance and expected vs. actual users; scalability and budget.
- Types: enterprise, technology, data, application (data + applications = information systems architecture).
- Architect's skills: domain, leadership, communication, goal orientation.
- Container: shares the host kernel, runs as a process, lightweight, portable, scalable. VM: full guest OS via a hypervisor, consumes more resources.
- Docker (open source): image = template (code, libraries, variables, dependencies); `docker run` instantiates it; container = image running. Commands: `docker pull`, `docker run`, `docker ps`, `docker image ls`.
- Case: GitHub + Jenkins + Docker pipeline with per-branch environments dev, uat/QA and master (production); only the lead developer approves PRs; before the merge: code review, unit tests and SonarQube; if it fails, email to the lead developer and the product owner.

**Rules applicable to the product**
- Deploy the application in Docker containers, not VMs, and justify it (lightweight, portable, scalable).
- Build a single image and promote it unchanged across dev, UAT and production.
- Maintain three environments tied to branches (dev, uat/QA, master/production); each merge updates its environment.
- Require PR approval by a designated owner (lead developer) before the merge.
- Block the merge if code review, unit tests or SonarQube analysis fail, and notify the lead and the product owner.
- Document the architecture's decisions, requirements, components and connections; compare achieved vs. expected performance and users.

**Artifacts**
- CI/CD pipeline diagram with the three environments.
- Dockerfile/single image and its promotion flow.
- Table of architecture types / architecture decision record.

## 02 - Classic patterns: layers, pipes and filters, client-server, master-slave and broker
**Key concepts**
- Layers: presentation → business → data; each layer only uses the one below it; facilitates maintenance and replacement; risk: overhead from traversing layers.
- Pipes and filters: filters transform, pipes connect; examples: compilers, ETL, Unix pipes; reusable and independent filters.
- Client-server: one server, many clients, via a protocol (HTTP, SQL); evolves into N layers.
- Master-slave: the master distributes work to identical slaves and combines the results; DB replicas: writes on the master, reads on the slaves.
- Broker: intermediary (messaging middleware) that receives and routes requests to registered servers/devices (e.g. smart lamp → N bulbs).

**Rules applicable to the product**
- Separate the code into presentation, business and data layers; no layer skips to anything other than the immediately lower layer.
- Implement batch transformation processes (ETL, reports) as chained, independent steps.
- If read load requires it, send writes to the master node and reads to read-only replicas.
- Route commands to many devices/services through a broker with a registry of destinations.

**Artifacts**
- System layer diagram.
- Pattern → part of the system table (as in the sales case).

## 03 - Peer-to-peer patterns, events (pub-sub), blackboard and data-based
**Key concepts**
- P2P: nodes with equal capabilities and responsibilities; decentralized, scalable, ad-hoc connectivity, distributed storage.
- Nodes: simple peers and super peers (special role, they control peers, cache of recent/frequent searches).
- P2P types: pure (no central server, slow search if the resource is not popular), centralized (server with a peer DB; stores the reference, not the content; scalability and security problems), hybrid (super peers).
- Pub-sub events: publisher → event bus → subscribers; asynchronous messages; loose coupling; point-to-point or pub-sub.
- Blackboard: knowledge sources + central blackboard + control component; useful without a deterministic strategy; disadvantage: bottleneck.
- Data-based: clients own the data and modify it independently (e.g. Dropbox); disadvantage: overwriting.

**Rules applicable to the product**
- Notify changes to other components through asynchronous events on a pub-sub bus, not with coupled calls.
- If several clients modify the same data, implement a mechanism against overwriting and test it with concurrent edits.
- Avoid single central components (blackboard, centralized P2P server) on critical paths without evaluating the bottleneck.

**Artifacts**
- Publisher/bus/subscribers diagram.
- Concurrent edit test (overwriting risk).

## 04 - Service-oriented architecture (SOA)
**Key concepts**
- SOA: applications that use services available on the network; combines existing services; aligns business processes with IT.
- Service: unit of logic on the network, relatively independent. Orchestration: one service coordinates/aggregates others (central control). Choreography: coordination without a single point of control.
- Roles: provider (publishes the service and its contract in a registry), registry (metadata and contract: usage, requirements, fees), consumer.
- 7 principles: standardized contract, loose coupling, abstraction, reusability, autonomy, discoverability, composability.
- Advantages: reuse, easy maintenance, platform independence, reliability, scalability. Disadvantages: high overhead (parameter validation on every interaction), high investment, complex message management.

**Rules applicable to the product**
- Every integration between services with a standardized, published contract (usage, requirements, fees if applicable).
- Expose services only through their contract; hide the internal logic (abstraction).
- Explicitly choose orchestration or choreography for each multi-service flow and document it.
- Reuse existing services before building new ones.

**Artifacts**
- Service contract for each exposed service.
- Provider/registry/consumer diagram of the flow.

## 05 - Microservices and the Interpreter pattern
**Key concepts**
- Microservices: separately deployed units, single purpose, variable granularity, distributed and decoupled; they enable continuous delivery.
- They solve: coupled monoliths (hard to change/test/deploy) and heavy SOA.
- Topologies: REST-based API (very granular, e.g. Google/Amazon), REST-based application (larger services, low-complexity SMBs), centralized messaging (lightweight agent ActiveMQ/HornetQ; queues, asynchronous; single point of failure risk mitigated with clustering and federation).
- Challenges: granularity (too coarse loses the benefit; too fine = heavy SOA); coupling through communication; do not use if orchestration cannot be avoided.
- Interpreter: Client, Context, AbstractExpression, TerminalExpression, NonTerminalExpression (recursive); one class per symbol/rule; used in SQL and protocols; dynamic without compiling; complex grammars hard to maintain.

**Rules applicable to the product**
- Adopt microservices only if each service can be deployed independently and without complex orchestration.
- Define and justify the granularity of each service (single purpose).
- If centralized messaging is used, avoid the broker's single point of failure (clustering/federation).
- For configurable business rules (e.g. discounts in a mini-language), use the Interpreter pattern with a simple grammar.

**Artifacts**
- Service map with its purpose and chosen topology.
- Interpreter class diagram (terminal and non-terminal expressions).

## 06 - Architecture design: requirements, architectural drivers, quality scenarios and ADD
**Key concepts**
- Functional requirements (what it does in response to a stimulus, independent of implementation) and non-functional ones: product (usability, performance, reliability, portability), organizational (delivery, standards), external (interoperability, legal, security, ethical).
- Architectural drivers: prioritized business goals converted into quality scenarios or use cases; the highest-impact ones are chosen, normally fewer than 10.
- Quality scenario (6 parts): stimulus, source, environment, artifact, response, response measure (e.g. notify status in < 0,5 s).
- ADD: recursive decomposition guided by quality attributes, after requirements analysis; output: module decomposition view.
- ADD steps: 0 prioritized scenarios and requirements; 1 choose a module; 2 refine (A drivers, B pattern and tactics, C modules and functionality, D interfaces, E verify use cases and scenarios); 3 repeat.
- Lamp example: Alexa and cloud interoperability; connect in 30 s, turn on in 0,5 s; Broker pattern.

**Rules applicable to the product**
- Prioritize requirements and select fewer than 10 architectural drivers.
- Write each quality requirement as a 6-part scenario with a numeric measure (e.g. response < 0,5 s).
- Classify non-functional requirements as product, organizational and external.
- Define the interfaces of each module before implementing it (step 2D).

**Artifacts**
- Prioritized list of requirements and drivers (< 10).
- Quality scenario table (6 columns).
- Module decomposition view with interfaces.

## 07 - Architecture validation and prototypes
**Key concepts**
- Validate = ensure quality and certify that the expected functionalities work; in architecture: verify quality scenarios, acceptance criteria and constraints.
- Test order: unit (developer, automated in the pipeline) → smoke (critical subset) → functional (per requirement) → regression (automated, reviewed every sprint) → integration (interactions between components).
- With ADD, each scenario is: satisfied, satisfied with constraints, neutral (assigned to a module) or not satisfied; if important and not satisfied, reconsider the decomposition; if not, record the justification.
- Prototype: concrete and tangible representation; 4 dimensions: representation, precision, interactivity, evolution (throwaway or iterative).
- Advantages: less time/cost, early feedback, quality, innovation. Disadvantages: insufficient analysis, confusion between prototype and final system, expense.

**Rules applicable to the product**
- Run unit, smoke, functional, regression and integration tests in the pipeline.
- Review the regression suite every sprint.
- Assign each quality scenario and each constraint to a responsible module and mark its status (satisfied/with constraints/neutral/not satisfied).
- Record the justification for every accepted unsatisfied scenario.
- Declare the evolution dimension (throwaway or iterative) of each prototype and warn the client that it is not the final system.

**Artifacts**
- Scenario → module → validation status matrix.
- Test that measures the response measure (e.g. 0,5 s).
- Prototype (sketches and clickable version).

## 08 - Web architecture: components (DNS, load balancer, cache, CDN) and scalability
**Key concepts**
- Route: DNS → load balancer → application servers → DB, cache and services; the CDN serves static assets from edge servers.
- Horizontal scaling (more machines, fault-tolerant, preferred on the web) vs. vertical (more CPU/RAM/disk, has a limit, single point of failure).
- Components: DNS (domain→IP key-value), load balancer, application servers, DB servers, cache (key-value of expensive results), job queues (asynchronous), full-text search (inverted index: ElasticSearch, Solr, Algolia), services (authentication, payments), data pipeline (firehose, warehouse), cloud storage (Amazon S3 via REST API), CDN.

**Rules applicable to the product**
- Keep application servers stateless behind a load balancer so they scale horizontally.
- Cache expensive results (e.g. catalog) in a key-value store.
- Serve static assets (images, CSS) from a CDN.
- Run slow tasks (emails, reports) in an asynchronous job queue without blocking the response.
- Use a search engine with an inverted index for full-text search instead of DB queries.
- Store files in object storage (S3-like), not on the application server.

**Artifacts**
- Request path diagram with all components.
- Scaling plan for peaks (Black Friday case).

## 09 - REST services, APIs and application types (hybrid, cross-platform, RIA, SPA)
**Key concepts**
- REST: independent transactions, client and server separated; request = HTTP verb + header (`Accept`, MIME) + path (plural and hierarchical) + optional body.
- Verbs: GET retrieves, POST creates, PUT updates by ID, DELETE deletes by ID. Codes: 200, 201, 204, 400, 403, 404, 500.
- 6 RESTful constraints: client-server, stateless (session on the client), cacheable, layered system, code on demand (optional), uniform interface (hypermedia).
- API = contract; private, public or partner policies; HTTP with JSON or XML. SOAP: protocol with a standard, XML, HTTP or SMTP; REST is simpler and more widely used.
- Apps: native (fastest), hybrid (HTML5/CSS/JS in a webview), web, compiled cross-platform (Flutter, almost native). RIA (desktop on the web) and SPA (single page, updated with JS; cons: initial load and SEO).

**Rules applicable to the product**
- Name resources in plural and hierarchically (e.g. `/libros/{id}`).
- Create with POST and respond 201; retrieve with GET; update with PUT; delete with DELETE.
- Return 400 for an invalid request, 403 for forbidden, 404 for nonexistent, 500 only for internal error; 204 without a body.
- Stateless API: the session travels on the client (e.g. token), not on the server.
- Treat the API as a single contract consumed by mobile and web.
- If SPA is chosen, explicitly consider initial load and SEO.

**Artifacts**
- API specification (resources, verbs, codes).
- Documented decision on the app type (native/hybrid/cross-platform/SPA).

## 10 - Web architecture incidents, security and root cause analysis (RCA)
**Key concepts**
- Physical incidents: capacity (disk, memory, connection), location, bandwidth. Application incidents: scalability (synchronization, timing, modules that are hard to scale) and missing SEO.
- Choose the correct architecture level: an MVP does not need overdesign.
- Security: SQL injection, XSS, poor authentication handling (session hijacking), exposure of object references (ID in the URL), misconfiguration, CSRF. Detect them with periodic security audits.
- RCA: what happened, why, how to avoid repetition; physical, human, organizational causes; there may be more than one root cause.
- 5 RCA steps: define the problem; gather data; causal factors (5 whys, cause-effect diagram); root cause; recommend and implement solutions (what, how, who, risks).
- Tools: PageSpeed Insights, monitoring, JMeter (e.g. 100 or 500 users/threads), audits.

**Rules applicable to the product**
- Do not overdesign the MVP: choose the architecture level in line with the expected future.
- Use parameterized queries to prevent SQL injection.
- Escape output to the browser to prevent XSS.
- Protect credentials and session IDs.
- Validate authorization on every access to a resource by ID (do not trust the ID in the URL).
- Protect state-changing actions against CSRF.
- Maintain and review the configuration of the app, servers and platform; audit security periodically.
- Consider SEO from the start.
- For every incident, document a 5-step RCA with an owner for the solution.
- Measure speed with PageSpeed Insights and run stress tests with JMeter using a defined number of users.

**Artifacts**
- Checklist of the 6 vulnerabilities.
- JMeter stress test (N users).
- RCA template (5 steps, 5 whys, cause-effect diagram).

## 11 - Continuous integration and delivery (CI-CD) and distributed applications
**Key concepts**
- CI: merge changes regularly into a central repository + automated build and tests; an automation and cultural component; goal: find errors faster.
- Flow: commit (Git) → CI (builds and runs unit tests) → continuous delivery (tests and prepares the release) → production.
- Before CI: isolated work, difficult merges, accumulated errors.
- Distributed applications: several computers at once; client and server/cloud; failover; deployed in the cloud and in containers.
- 6 characteristics: resource sharing, openness (standard protocols, public interfaces), concurrency, scalability, fault tolerance, transparency.

**Rules applicable to the product**
- Merge changes into the main branch frequently (not monthly).
- Each commit triggers an automated build and unit tests.
- Every change that passes CI is automatically tested and prepared for production.
- Design with failover so that the failure of one node does not stop the service.
- Use standard protocols and public interfaces between components.

**Artifacts**
- CI/CD pipeline configuration.
- Distributed deployment diagram with failover.

## 12 - Data integration vs. application integration: scenarios and challenges
**Key concepts**
- Data integration: standard and non-redundant; batches, data at rest; ETL and cleansing; from one record to terabytes; scheduled (weekly, daily, hourly); requires a DB that is not in use; ignores business logic.
- Application integration: live operational data, real time; an event triggers the flow; messages and APIs; little data per task, thousands of tasks per hour.
- Advantages of application integration: instant datafication, fragmented data in SaaS accessible via API, agility, cloud and open-source APIs.
- Data challenges: availability, type compatibility, duplicates/missing values/inconsistency. Application challenges: poorly documented APIs, connection problems (queued processes), poorly developed APIs.

**Rules applicable to the product**
- Use application integration (event + API) for flows that must be reflected instantly (e.g. order → warehouse and billing).
- Use scheduled batch ETL for analytical consolidation.
- Validate and cleanse data in every ETL (duplicates, missing values, types).
- Queue integrations with retries on connection failures.
- Document every in-house API following standards and best practices.

**Artifacts**
- Integration table (type, frequency, mechanism, challenge, mitigation).
- ETL data validation tests.

## Application to the MVP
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
