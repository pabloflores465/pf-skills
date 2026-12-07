# Course map → contributions to the MVP

This table is a starting point: it says what each course contributes and in which phase it enters.
The source of truth is the content embedded in `cursos/<curso>.md` and its summaries in
`resumenes/<curso>.md` (with the per-video rules), and the synthesis is in `reglas-mvp.md`. If a video says something different from this table, the video wins.

Phases:
- **I** = implementation (code, schema, tests and infrastructure that runs).
- **D** = documentation (architecture HTML).
- **P** = product and management (scope, backlog and viability, in `docs/`).

| Course | Phase | What should be reflected in the MVP |
|---|---|---|
| Systems Analysis, Design and Manufacturing | I, D | MoSCoW requirements. UML: use cases, classes, sequence, states, components and deployment. GoF and architecture patterns (layers, MVC). Unit, smoke, integration and security tests. Technical debt control. |
| Systems Architecture: Behavior and Optimization | I, D | Docker and containers. Justified architectural style (layers, client-server, broker, pub-sub, microservices or SOA). Quality scenarios and ADD. REST API. Web components (DNS, load balancer, cache, CDN). CI/CD. Incident RCA. |
| Database Systems 1 | I, D | ER model, normalization to 3NF or higher, DDL with constraints and referential integrity with cascade actions. B-Tree or Hash indexes justified with EXPLAIN. ACID transactions. Views and stored procedures where they add value. Defense against SQL injection with parameterized queries. |
| Database Systems 2 | I, D | Storage engine (InnoDB or equivalent). Logs and redo. When to use NoSQL (CAP/BASE): embedded or referenced document, or Redis/key-value as cache or sessions. Transactions in documents. |
| Security | I, D | CIA. OWASP in the code (validation, XSS, CSRF). Access control (RBAC). Cryptography: password hashing, TLS and secret management. Hardening. BCP/DRP: backups and RTO/RPO. |
| IP Technology | D, I | Addressing plan with subnetting, VLAN, ACL, VPN and firewall. Containers and cloud. Storage (NAS/SAN, RAID) for backups. |
| Telecommunications Networks | D | Hierarchical design (core, distribution and access). Traffic sizing and QoS for the expected link and users. |
| Wireless Systems | D | Only if there is wireless access or IoT: link type, propagation and basic link budget. |
| Technology Business Administration | D, P | **ITIL**: lifecycle, strategy (utility and warranty), portfolio, demand management (PBA), service finance, catalog and SLA/OLA/SLR. |
| Risk Analysis and Management | D, P | Assets, threats and vulnerabilities. Qualitative or quantitative matrix (ALE/SLE/ARO). Risk treatment. Policies and compliance (PCI DSS or GDPR if applicable). Separation of duties. |
| Operating Systems | I | Processes and threads in the backend. Concurrency and synchronization (locks, queues). Avoid deadlocks in shared access. |
| Real-Time Computer Systems | I | If there are periodic tasks or queues: scheduling (cron, workers or priorities). Mutual exclusion. Inter-task communication (message queue). |
| Metrics, Modeling and System Simulation | D, I | M/M/1 (or M/M/c) queueing model to size instances or workers. Service metrics. Simulation script or load test. |
| Artificial Intelligence | I | A small, measurable intelligent feature if it fits: classification, regression, recommendation or search. |
| Intelligent Systems | I | AI alternatives (SVM, RNN or transformers) and their cost and performance. Choose the simplest that works. |
| Free Configuration Course 2 (in the specs: “Análisis de datos”) | I | Model statistics: cross-validation, classification metrics and regularization. |
| Robotics and Process Automation | I, D | Only if the MVP automates processes or touches hardware: PLC/SCADA/IIoT and control. If it does not apply, mark it as not applicable. |
| Electrical Circuits 1 / Electrical Circuits 2 | — | Usually does not apply to a software MVP. It goes to traceability as not applicable, unless there is hardware or IoT (digital logic or sensors). |
| Project Elaboration 1 | P | Project charter, stakeholders, WBS, schedule with critical path, RACI, costs and project risks. |
| Project Elaboration 2 | P, I | Scrum: backlog, sprint and Definition of Done. Kanban with WIP. CI and TDD/BDD; tests are written with the code. |
| Entrepreneurship and the Guatemalan Reality | P | MVP definition, validatable hypotheses (The Mom Test), Business Model Canvas and Guatemalan context. |
| Strategic Planning | P | Product mission and vision, value proposition and OKR or BSC to measure the MVP. |
| Engineering Economics | P | Budget, cash flow, NPV/IRR with MARR and payback period. |
| Human Factor | P | Team and roles (RACI), leadership and ethics in product decisions. |
| Collaboration and Productivity Software, Team Integration | P, D | Collaboration tools. BPMN flows for the processes the MVP supports (for example, the ITIL incident flow). |
| Fundamentals of Social Order | P | A single video (legacy of Greece, Rome and the Middle Ages). At most it contributes to the product's ethical framework; it usually goes as not applicable. |
| General Systems Theory | D, P | System view (inputs, process, outputs, feedback and boundary). Requirements engineering and modeling. Software process. |
