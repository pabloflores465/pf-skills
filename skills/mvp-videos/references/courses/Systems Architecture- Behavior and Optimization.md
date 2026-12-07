# Systems Architecture- Behavior and Optimization

Videos: 12. Name in the specs: Systems Architecture: Behavior and Optimization.

## 01 - Foundations of systems architecture, the architect's role and Docker containers
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 01 - Foundations of systems architecture, the architect's role and Docker containers.json` · Source: class slides

### Fundamentals of ==architecture== and Docker
*Architecture · the architect's role · containers · 3 questions and a case*
<sub>Systems Architecture: Behavior and Optimization · Topic 1</sub>
> Narration: A review of systems architecture, behavior, and optimization. Topic one: fundamentals of architecture, the architect's role, and Docker containers. Then three exam-style questions and an applied case.

### What is systems architecture?
- **ANSI/IEEE 1471-2000:** the fundamental organization of a system: its **components**, their **relationships** with each other and with the environment, and the **principles** that govern its design and evolution
- It is a **conceptual model** with structure, behavior, and views
- **Computer system** = hardware + software + people
- **Architecture pattern:** a strategy with a structural scheme that solves recurring problems
> Narration: According to the ANSI/IEEE 1471 standard, architecture is the fundamental organization of a system: its components, their relationships with each other and with the environment, and the principles that govern its design and evolution. It is a conceptual model with structure, behavior, and views. A computer system is hardware, software, and people. And an architectural pattern is a strategy, with a structural scheme, that solves recurring problems.

### Questions for studying an architecture
1. **Decisions and requirements** — What decisions defined it? What were the requirements?
2. **Modularization and connections** — How was it decomposed? Are the connections between components clear?
3. **Outcome and users** — performance achieved vs. expected; expected vs. current users
4. **Scalability and budget** — Is it scalable? Was the budget in line with the requirements?
> Narration: To study an architecture there are key questions. What decisions defined it and what the requirements were. How it was decomposed and modularized, and whether the connections between components are clear. What the outcome was versus the expected one, and how many users were expected versus the actual number. And whether the system is scalable and whether the budget was in line with the requirements.

### Types of architecture
| Type | What it defines |
|---|---|
| Enterprise | Business strategy, governance, organization, and key processes |
| technology | Hardware and software needed to deploy the services |
| Data | Logical and physical structure of data and information resources |
| Applications | Plan of the systems, their interaction, and their relationship with business processes |

*Note:* Data and applications form the **information systems architecture**.
> Narration: There are several types of architecture. Enterprise architecture defines business strategy, governance, and key processes. Technology architecture describes the hardware and software for deploying the services. Information systems architecture includes data architecture, which defines the logical and physical structure of data, and applications architecture, which is the plan of the systems, their interaction, and their relationship with business processes.

### Skills of the software architect
- **Domain experience** with the problem, to provide optimal solutions
- **Leadership** and authority to make technical decisions
- **Communication:** earning trust, persuading, and guiding; the respect of the team, the PM, and stakeholders
- **Goal orientation** and proactivity, focused on results
> Narration: The architect needs four skills. Domain experience with the problem. Leadership, with authority to make technical decisions. Communication, to earn trust, persuade, and guide, with the respect of the team, the PM, and the stakeholders. And goal orientation and proactivity, focusing on results.

### Container vs. virtual machine
**Container**
- Shares the **host kernel**
- Runs as a discrete **process**: **lightweight**
- Portable, scalable, and interchangeable
**virtual machines**
- Runs a **complete guest OS**
- Accesses resources through the **hypervisor**
- You consume **more resources** than the application needs
> Narration: A container shares the host machine's kernel and runs as a discrete process, which is why it is lightweight, portable, and scalable. A virtual machine, by contrast, runs a complete guest operating system, accesses resources through the hypervisor, and consumes more resources than the application needs.

### Docker: from image to container
**Image → docker run → Container**
- **Image**: template with code, libraries, variables, and dependencies
- **docker run**: the image is instantiated
- **Container**: a running image
*Basic commands: `docker pull`, `docker run`, `docker ps`, `docker image ls`. Docker is an **open source** platform.*
> Narration: Docker is an open source platform for packaging applications into containers. The image is the template with everything needed: code, libraries, environment variables, and dependencies. A container is an instantiated image, that is, one that is running. The basic commands are docker pull, docker run, docker ps, and docker image ls.

### Quiz: What distinguishes a Docker container from a virtual machine?
- a) The container runs a complete guest OS
- b) The container shares the host kernel
- c) The container requires a hypervisor
- d) The container consumes more resources
**Correct: b** — The container shares the host kernel and runs as a process: it is lightweight.

### Quiz: A Docker container is, in essence:
- a) A template that is not running
- b) A configuration file
- c) An instantiated image, running
- d) To hypervisor
**Correct: c** — The image is the template; the container is that image running.

### Quiz: Defines an organization's business strategy, governance, and key processes:
- a) Data architecture
- b) Application architecture
- c) technology architecture
- d) Enterprise architecture
**Correct: d** — Enterprise architecture defines strategy, governance, and key business processes.

### Case study
**Prompt:** As architects, a company asks you for: (1) a pipeline with GitHub, Jenkins, and Docker with three environments, (2) only one person to approve pull requests, (3) code review, unit tests, and SonarQube to pass before the merge, (4) a justification of why to use containers instead of virtual machines. ==Propose the solution.==
**Solution:**
- (1) Environments per branch: **dev**, **uat/QA**, and **master (production)**; each merge updates its environment
- (2) Only the **lead developer** approves pull requests, ensuring that QA is complete
- (3) If code review, unit tests, or SonarQube fails: an **email** to the lead developer and the product owner
- (4) Containers: **lightweight**, **portable**, and **scalable**; they share the kernel
- A single image promoted across environments: the same behavior in dev, UAT, and production

### Exam summary
- **Architecture:** components, relationships, and principles of design and evolution (IEEE 1471)
- **Types:** enterprise, technology, data, and applications
- **Architect:** domain, leadership, communication, goal orientation
- **Container** shares the kernel (lightweight); **VM** runs a complete OS
- **Image** = template; **container** = running image
> Narration: To take the exam. Architecture: components, relationships, and principles of design and evolution. Types: enterprise, technology, data, and applications. The architect needs domain, leadership, communication, and goal orientation. A container shares the kernel and is lightweight; a virtual machine runs a complete operating system. And the image is the template, while the container is the running image.

## 02 - Classic patterns - layers, pipes and filters, client-server, master-slave, and broker
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 02 - Classic patterns - layers, pipes and filters, client-server, master-slave, and broker.json` · Source: class slides

### ==Classic== architecture patterns
*Layers · pipes and filters · client-server · master-slave · broker*
<sub>Systems Architecture: Behavior and Optimization · Topic 2</sub>
> Narration: A review of systems architecture. Topic two: classic architectural patterns. We will look at layers, pipes and filters, client-server, master-slave, and broker. Then three exam-style questions and an applied case.

### Layers
**Presentation → Business → Data**
- **Presentation**: user interface
- **Business**: rules and logic
- **Data**: persistence
***Stacked** levels of abstraction; each layer **only uses the one below**. It makes **maintenance and replacement** easier. Risk: **overhead** from traversing layers.*
> Narration: In layers, levels of abstraction are stacked: presentation, business, and data. Each layer only uses the layer below. This makes maintenance and replacement of a layer easier. The risk is the overhead of having to traverse all the layers.

### Pipes and filters
**Input → Filter → Filter → Output**
- **Input**: source data
- **Filter**: transforms
- **Filter**: transforms
- **Output**: result
***Filters** transform, **pipes** connect. Examples: compilers, **ETL**, Unix pipes. **Reusable and independent** filters.*
> Narration: In pipes and filters, data flows through filters that transform it, joined by pipes that connect them. Examples: compilers, ETL processes, and Unix pipes. The filters are reusable and independent of one another.

### Client-server
**Clients → protocol → server**
- **Clients**: many, they request services
- **protocol**: HTTP, SQL
- **server**: offers the services
*One server serves **many clients**. It evolves into **N layers**.*
> Narration: In client-server, a server offers services to many clients through a protocol, such as HTTP or SQL. This architecture evolves toward N layers.

### Master-slave
**How it works**
- The **master** distributes the work among **identical slaves**
- The master **combines** the results
- Useful in **parallel computing**
**DB replicas**
- **Writes** to the master
- **Reads** from the slaves
- Distributes the query load
> Narration: In master-slave, the master distributes the work among identical slaves and combines the results. It is used in parallel computing. In database replicas, writes go to the master and reads are spread across the slaves.

### Broker
**client → Broker → Servers / devices**
- **client**: sends a request
- **Broker**: receives and routes
- **Servers / devices**: registered with the broker
*Messaging middleware. ADD example: the **smart lamp** forwards orders to **N bulbs**.*
> Narration: The broker is an intermediary component that receives requests and routes them to the registered servers or devices. It is messaging middleware. For example, in the smart lamp, the broker forwards the orders to many bulbs.

### Comparative summary
| pattern | Key idea |
|---|---|
| Layers | Stacked levels; each one uses the one below |
| Pipes and filters | Data transformed step by step |
| Client-server | One server, many clients |
| Master-slave | Work distribution and replicas |
| Broker | Intermediary that routes requests |
> Narration: To summarize: layers are stacked levels. Pipes and filters transform data step by step. Client-server has one server and many clients. Master-slave distributes work and replicates. And the broker is an intermediary that routes requests.

### Quiz: A database receives all writes on one node and spreads reads across several replicas. Which pattern is it?
- a) Broker
- b) Layers
- c) Pipes and filters
- d) Master-slave
**Correct: d** — Writes on the master and reads on the slaves: master-slave.

### Quiz: An intermediary component receives requests and routes them to the registered devices. Which pattern is it?
- a) Broker
- b) Client-server
- c) Layers
- d) Master-slave
**Correct: a** — The broker receives and routes requests to the registered servers or devices.

### Quiz: What is the main risk of layered architecture?
- a) The filters are not reusable
- b) A single server serves everyone
- c) Overhead from traversing several layers
- d) It does not allow replacing a layer
**Correct: c** — Each request must traverse layers: there can be overhead.

### Case study
**Prompt:** A sales system: (1) a browser requests pages from a central server, (2) the nightly report cleans, converts, and loads data in chained steps, (3) heavy queries are spread across read-only replicas, (4) orders to thousands of sensors go through an intermediary. ==Assign the pattern to each point.==
**Solution:**
- (1) **Client-server**: the server offers services to many clients
- (2) **Pipes and filters**: chained steps, ETL style
- (3) **Master-slave**: writes on the master, reads on replicas
- (4) **Broker**: routes the orders to the registered devices
- The complete system can also use **layers** internally

### Exam summary
- **Layers:** stacked; risk of overhead
- **Pipes and filters:** filters transform, pipes connect
- **Client-server:** one server, many clients; evolves into N layers
- **Master-slave:** distributes work; writes to master, reads from slaves
- **Broker:** intermediary that routes requests
> Narration: To take the exam. Layers: stacked, with risk of overhead. Pipes and filters: filters transform and pipes connect. Client-server: one server and many clients, evolves into N layers. Master-slave: distributes the work, writes on the master and reads on the slaves. And broker: an intermediary that routes requests.

## 03 - Peer-to-peer, event (pub-sub), blackboard, and data-based patterns
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 03 - Peer-to-peer, event (pub-sub), blackboard, and data-based patterns.json` · Source: class slides

### Peer-to-peer, ==events==, and blackboard
*P2P · publish-subscribe · blackboard · data-based*
<sub>Systems Architecture: Behavior and Optimization · Topic 3</sub>
> Narration: A review of systems architecture. Topic three: peer-to-peer, events, and blackboard patterns, and data-based architectures. Then three exam-style questions and an applied case.

### Peer-to-peer (P2P)
**Idea**
- **Peer-to-peer** network: each node has the **same capabilities and responsibilities**
- **Resources and requests** are shared
- Common use: **distributing content**
**Characteristics**
- **Decentralized**: no global view
- **Scalable**: unlimited nodes
- **Ad-hoc** connectivity
- **Distributed** storage
> Narration: In peer-to-peer, or a peer-to-peer network, each node has the same capabilities and responsibilities. Resources and requests are shared, and its most common use is distributing content. It is decentralized, with no global view of the resources. It is scalable, allows an unlimited number of nodes, and has ad-hoc connectivity and distributed storage.

### Types of nodes
**Simple peers**
- Nodes connected to the network, each with its own resources
- They connect **dynamically**
- **Different** capabilities
**Super peers**
- Nodes with a **special role** and large capacity
- They control a number of **simple peers**
- They **cache** recent or frequent searches
> Narration: There are two types of nodes. Simple peers connect dynamically and can have different capabilities. Super peers have a special role and large capacity, control several simple peers, and cache the most recent or frequent searches.

### Types of P2P
| Type | Characteristics |
|---|---|
| Pure or decentralized | Everyone knows the connections; not central server; slow search if the resource is not popular |
| Centralized | Central server with a DB of peers and addresses; it stores the **reference**, not the content; **scalability and security** problems |
| Hybrid | Some nodes are **super peers**; each node is associated with one, which decides whether to share the information |
> Narration: Pure or decentralized P2P needs no central server; everyone knows the connections, and search is slow for unpopular resources. The centralized one has a server with a database of peers and addresses. It stores only the reference, not the content, and it presents scalability and security problems. The hybrid one uses super peers, and each node is associated with one of them.

### Events: publish-subscribe
**Publisher component → event bus → Subscribed components**
- **Publisher component**: announces an event
- **event bus**: connects all the components
- **Subscribed components**: receive the event and react
*Interaction through **events or asynchronous messages**; **loosely coupled** components. It can be point-to-point or pub-sub.*
> Narration: In event architecture, components interact through events or asynchronous messages. In publish-subscribe, connectors subscribe to events, there is a bus that connects all the components, the components announce events to the bus, and the bus delivers them to the subscribers.

### blackboard
**Knowledge sources → blackboard → component control**
- **Knowledge sources**: independent algorithms
- **blackboard**: central data and control store
- **component control**: loop that monitors the changes
*Useful when **there is no deterministic solution strategy**: image analysis, expert systems. Disadvantage: **bottleneck** and low efficiency.*
> Narration: The blackboard is useful when deterministic solution strategies are not known, as in image analysis or expert systems. It has three parts: the blackboard, a central data store; the knowledge sources, which are independent algorithms; and the control component, which runs a loop monitoring the changes. Its disadvantage is that it can be a bottleneck, with low efficiency if the algorithms are poorly designed.

### Data-based architecture
- **Centralized or distributed** data
- **Clients modify** the data they require
- **The clients own the information**
- Data is accessed **independently** of other clients' actions
- Example: **Dropbox**. Disadvantage: **overwriting**
> Narration: In data-based architecture, the data can be centralized or distributed. Clients modify the data they need, and they own the information. Data is accessed independently of other clients' actions. The example is Dropbox, and its disadvantage is overwriting.

### Quiz: In a network where all nodes have the same capabilities and there is no central server, what type of architecture is it?
- a) Client-server
- b) Pure peer-to-peer
- c) blackboard
- d) Master-slave
**Correct: b** — Equal nodes and no central server: pure or decentralized P2P.

### Quiz: A problem with no deterministic solution strategy is solved with independent algorithms that read from and write to a common repository. Which pattern is it?
- a) Data-based
- b) Events
- c) Peer-to-peer
- d) blackboard
**Correct: d** — Knowledge sources on a central blackboard: blackboard.

### Quiz: Components subscribe to a bus that delivers the events announced by others. Which pattern is it?
- a) Publish-subscribe
- b) blackboard
- c) Centralized P2P
- d) Layers
**Correct: a** — Event bus with subscribers: publish-subscribe.

### Case study
**Prompt:** A cloud file app: (1) clients own their files and modify them, (2) they share content directly between devices, with powerful nodes that cache searches, (3) each change is announced and notified to the subscribed devices. ==Identify the architecture of each point and one risk.==
**Solution:**
- (1) **Data-based** (Dropbox type): the clients own the data
- (2) **Hybrid P2P**: **super peers** with search caching
- (3) **Events (pub-sub)**: the bus delivers the change to the subscribers
- Risk: **overwriting** of data modified by several clients

### Exam summary
- **P2P:** equal nodes; pure, centralized, or hybrid (super peers)
- **Events:** asynchronous messages; bus and subscribers
- **Blackboard:** blackboard + knowledge sources + control
- **Data-based:** clients are the owners; risk of overwriting
> Narration: To take the exam. P2P: equal nodes, which can be pure, centralized, or hybrid with super peers. Events: asynchronous messages with a bus and subscribers. Blackboard: blackboard, knowledge sources, and control. And data-based: clients own the data, with risk of overwriting.

## 04 - Service-oriented architecture (SOA)
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 04 - Service-oriented architecture (SOA).json` · Source: class slides

### Service-oriented ==architecture==
*SOA · concepts · roles · principles · advantages and disadvantages*
<sub>Systems Architecture: Behavior and Optimization · Topic 4</sub>
> Narration: A review of systems architecture. Topic four: service-oriented architecture, or SOA. We will look at concepts, roles, principles, advantages, and disadvantages. Then three exam-style questions and an applied case.

### What is SOA?
- Applications **use services available on the network**, called through communication over the Internet
- It allows **combining existing services** to form applications
- Design principles for integrating components into a **coherent and decentralized** system
- **Aligns business processes with IT systems**
> Narration: SOA is an approach in which applications make use of services available on the network, called through communication over the Internet. It allows combining existing services to form applications, integrates components into a coherent and decentralized system, and aligns business processes with IT systems.

### Key concepts
| concept | Meaning |
|---|---|
| Service | Unit of logic that runs on a network; it handles a business process or technical task; **relatively independent** |
| Orchestration | A service **aggregates data from others** or creates workflows to serve the consumer |
| Choreography | Coordinated interaction of services **without a single point of control** |
> Narration: A service is a unit of logic that runs on a network, handles a business process or a technical task, and is relatively independent of other software. Orchestration occurs when a service aggregates data from others or creates workflows to serve the consumer. Choreography is the coordinated interaction of services without a single point of control.

### Roles in SOA
**Provider → Registry → consumer**
- **Provider**: publishes services and their contract in a registry
- **Registry**: metadata and contract: usage, requirements, fees
- **consumer**: locates the service and binds to and uses it
> Narration: There are two roles. The service provider makes it available and can publish it in a registry, with a contract that specifies its nature, its usage, the requirements, and the fees. The consumer locates the metadata in the registry and develops the client to bind to and use the service.

### SOA principles (1 of 2)
| principle | Idea |
|---|---|
| Standardized contract | Described in service description documents |
| loose coupling | Autonomous components with few dependencies |
| abstraction | The service is defined by its contract; it **hides its logic** |
| Reuse | Reusable components: less time and cost |
> Narration: There are seven principles. First, a standardized service contract. Second, loose coupling, with autonomous services and few dependencies. Third, abstraction: the service is defined by its contract and hides its logic. And fourth, reuse, which reduces development time and costs.

### SOA principles (2 of 2)
| principle | Idea |
|---|---|
| Autonomy | Control over the logic it encapsulates |
| Discoverability | Described with metadata so they can be found |
| Composability | They are combined through orchestration and choreography |
> Narration: Fifth, autonomy: the service controls the logic it encapsulates. Sixth, discoverability: they are described with metadata so they can be found. And seventh, composability: services are building blocks that are combined through orchestration and choreography.

### Advantages and disadvantages of SOA
**Advantages**
- **Reuse** of services
- **Easy maintenance**: independent services
- **Platform-independent**
- More **reliable**: small services are easy to debug
- **Scalable**: services on different servers
**Disadvantages**
- **High overhead**: parameters are validated on every interaction
- **High initial investment**
- **Complex management**: millions of messages
> Narration: The advantages are: reuse, easy maintenance, platform independence, greater reliability because small services are easy to debug, and scalability by running on different servers. The disadvantages are: high overhead, because parameters are validated on every interaction, high initial investment, and the complex management of an enormous number of messages.

### Quiz: In SOA, what is the coordinated interaction of services without a single point of control called?
- a) Orchestration
- b) Choreography
- c) Discoverability
- d) abstraction
**Correct: b** — Choreography: coordinated interaction without a single point of control. Orchestration does have a central control.

### Quiz: Which SOA principle indicates that the service hides its logic and is defined only by its contract?
- a) Reuse
- b) Discoverability
- c) loose coupling
- d) abstraction
**Correct: d** — Abstraction: the service is defined by its contract and encapsulates its logic.

### Quiz: What is a disadvantage of SOA?
- a) Platform dependency
- b) High overhead from validating parameters on every interaction
- c) Inability to reuse services
- d) Low scalability
**Correct: b** — Constant parameter validation generates high overhead; it also requires a large investment.

### Case study
**Prompt:** A bank wants to build its loan app from existing customer, scoring, and payment services, published in a registry. (1) Who are the provider and the consumer? (2) What document describes how to use each service? (3) Orchestration or choreography if one service coordinates the others? (4) One risk. ==Solve it.==
**Solution:**
- (1) **Providers**: the customer, scoring, and payment teams; **consumer**: the loan app
- (2) The **service contract** published in the registry (usage, requirements, fees)
- (3) **Orchestration**: one service coordinates the flow of the others
- (4) Risk: **overhead** and management of many messages; it requires a large investment
- Benefit: **reuse** and independent maintenance

### Exam summary
- **SOA:** applications that consume services from the network
- **Roles:** provider and consumer, with a **registry and contract**
- **Orchestration** with control; **choreography** without a single point of control
- **7 principles:** contract, loose coupling, abstraction, reuse, autonomy, discoverability, composability
- **Against:** overhead, high investment, and complex management
> Narration: To take the exam. SOA: applications that consume services from the network. Roles: provider and consumer, with a registry and contract. Orchestration has control; choreography has no single point of control. Seven principles: contract, loose coupling, abstraction, reuse, autonomy, discoverability, and composability. And its drawbacks: overhead, high investment, and complex management.

## 05 - Microservices and Interpreter pattern
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 05 - Microservices and Interpreter pattern.json` · Source: class slides

### ==Microservices== and Interpreter
*Topologies · challenges · SOA vs microservices · Interpreter pattern*
<sub>Systems Architecture: Behavior and Optimization · Topic 5</sub>
> Narration: Systems architecture review. Topic five: microservices and the interpreter pattern. We will see their topologies, their challenges, the difference with S O A and the components of the interpreter. Then, three exam-type questions and an applied case.

### Microservices
- Each component is a **separate unit and deployed separately**
- Allows **continuous delivery**: only the component that changes is deployed
- **Variable-granularity, **single-purpose** service components**
- **Distributed** and highly decoupled architecture, with remote access
> Narration: In microservices, each component is a separate unit, deployed separately. This allows continuous delivery, because only the component that changes is put into production. Service components have variable granularity and a single purpose. It is a distributed and highly decoupled architecture, with remote access.

### What problems does it solve?
**Monolithic applications**
- **Tightly coupled** components
- Difficult to change, test and deploy with continuous delivery
**Heavy SOA**
- Complex, expensive and overkill for most applications
- Microservices **simplify** orchestration, connectivity and services
*It evolved from **monolithic layered** applications and distributed applications with **SOA**.*
> Narration: Microservices solve two problems. Monolithic applications, with closely coupled components, difficult to change, test and deploy. And heavy SOA, which is complex, expensive and overkill for most applications. This style evolved from monolithic layered applications and distributed applications with S O A.

### Three microservices topologies
| Topology | Characteristics |
|---|---|
| REST-based API | Very granular services with one or two modules, accessed by a **REST web API**; e.g. Google and Amazon cloud services |
| REST-based application | Requests for a **web application or fat client**; **larger** services; low complexity SMEs |
| Centralized messaging | Use a **lightweight message broker** (ActiveMQ, HornetQ); queuing, asynchronous, better balancing; risk of **single point of failure** |
> Narration: There are three topologies. REST based API: Very granular services, accessed by a REST web API, such as Google and Amazon services. Application REST based: requests come through a web or thick client application, and services are larger; It is common in low complexity SMEs. Centralized messaging: Use a lightweight message broker, such as ActiveMQ, with queues, asynchronous messages, and better balancing. Your single point of failure risk is managed with broker pooling and federation.

### Challenges and comparison with SOA
**Microservices challenges**
- Define **granularity**: too coarse loses the benefit; very thin looks like heavy SOA
- Communication between services can force **couplings**
- **Do not use** if service orchestration is not avoided
**SOA vs. microservices**
- **SOA:** orchestration, complex messaging, high investment
- **Microservices:** simple services, independent deployment, light transport
> Narration: The big challenge is defining the granularity. If it is too thick, the benefit is lost; If it is very thin, it looks like a heavy and expensive S O A. Additionally, communication between services can force couplings, and you should not use microservices if orchestration cannot be avoided. Compared to S O A, microservices use simpler services, independent deployment and lightweight transport, without complex orchestration.

### Pattern Performer: components
| components | function |
|---|---|
| customer | Triggers execution of the interpreter |
| Context | Carries the **global information** used by the interpreter |
| AbstractExpression | Interface with the basic structure of an expression |
| TerminalExpression | Expression that **ends** a branch or subtree |
| NonTerminalExpression | **compound** expression; is interpreted by **recursion** until reaching a terminal |

*Note:* One class for each symbol or rule of the language. It is used in DB languages (**SQL**) and protocols. **Advantage:** dynamic, uncompiled. **Disadvantage:** complex grammars difficult to maintain.
> Narration: The interpreter pattern evaluates expressions of a language, with a class for each symbol or rule. It is used in database languages, such as S Q L, and in protocols. Its components are: the client, which starts the execution; the context, with global information; the abstract expression, which is the interface; the terminal expression, which ends a branch; and the non-terminal, compound, which is interpreted by recursion until reaching a terminal. Its advantage is dynamic behavior, without compiling after changes. Its disadvantage is that complex grammars are difficult to maintain.

### Quiz: A microservices topology uses a lightweight message broker such as ActiveMQ to access services. Which is it?
- a) REST-based API
- b) REST-based application
- c) Centralized messaging
- d) Layered monolithic
**Correct: c** — Centralized Messaging: Lightweight agent with queues and asynchronous messages.

### Quiz: What is the main challenge of microservices architecture?
- a) Determine the granularity of service components
- b) That does not allow continuous delivery
- c) Which cannot be deployed separately
- d) Which requires a single server
**Correct: a** — Granularity: too coarse loses the benefit; Very thin looks like heavy SOA.

### Quiz: In the Interpreter pattern, which component is a compound expression that is interpreted by recursion?
- a) TerminalExpression
- b) Context
- c) NonTerminalExpression
- d) customer
**Correct: c** — The non-terminal expression contains other expressions and is evaluated recursively to a terminal.

### Case study
**Prompt:** A store has a layered monolith that is difficult to deploy. (1) They want to deploy only the payments module when it changes, (2) expose small services through an API to their partners, (3) interpret discount rules written by the business in a mini-language. ==Propose architecture and pattern for each point.==
**Solution:**
- (1) **Microservices**: separately deployed units and continuous delivery
- (2) **REST-based API** topology: granular services behind a web API
- (3) Pattern **Interpreter**: one class per symbol; terminal and non-terminal expressions
- Take care of **granularity** so as not to end up in a heavy SOA

### Exam summary
- **Microservices:** separate units, independent deployment, continuous delivery
- **Topologies:** REST-based API, REST-based Application, centralized messaging
- **Challenge:** granularity; do not use if orchestration is not avoided
- **Interpreter:** client, context, abstract expression, terminal and non-terminal
- Advantage: dynamic; disadvantages: complex grammars
> Narration: To take the exam. Microservices: separate units, independent deployment and continuous delivery. Three topologies: API REST based, Application REST based and centralized messaging. The challenge is granularity. And the interpreter has client, context, abstract expression, terminal and non-terminal; It is dynamic, but complex grammars are difficult to maintain.

## 06 - Architecture design- requirements, architectural drivers, quality scenarios and ADD
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 06 - Architecture design- requirements, architectural drivers, quality scenarios and ADD.json` · Source: class slides

### Architecture design and ==ADD==
*Requirements · drivers · quality scenarios · Attribute-Driven Design*
<sub>Systems Architecture: Behavior and Optimization · Topic 6</sub>
> Narration: Systems architecture review. Topic six: architectural design. We will see requirements, architectural drivers, quality scenarios and the A D D method, Attribute Driven Design. Then, three exam-type questions and an applied case.

### Functional and non-functional requirements
**Functional**
- Interaction between the **system and its environment**
- What you should do (or not do) when faced with a stimulus
- **Independent** of implementation
**Non-functional**
- **Restrictions** that limit the solution
- **Product:** usability, performance, reliability, portability
- **Organizational:** delivery, standards
- **External:** interoperability, legal, security, ethical
> Narration: Functional requirements describe the interaction between the system and its environment, what it must do when faced with a stimulus, and are independent of the implementation. The non-functional ones are restrictions. They can be about the product, such as usability, performance and reliability; organizational, such as delivery and standards; or external, such as interoperability, legal aspects, security and ethics.

### Architectural drivers
- Every good architecture starts from **functional, quality and business** requirements.
- The **highest priority business objectives** are identified
- They become **quality scenarios or use cases**
- Those with the **greatest impact** on the architecture are chosen: normally **less than 10**
*You cannot design architecture without requirements: you have to **prioritize them**.*
> Narration: All good architecture starts from functional, quality and business requirements. To find architectural drivers, you identify the highest-priority business objectives, convert them into quality scenarios or use cases, and choose the ones with the highest impact, typically fewer than ten.

### Quality scenario: six parts
| Part | Example (smart switch) |
|---|---|
| Stimulus | Turn the switch on or off through the app |
| Stimulus source | The user, from the manufacturer's app |
| Atmosphere | Switch installed anywhere in the house |
| Artifact | The switch and its light bulbs |
| Answer | The switch turns the light bulbs on or off |
| Response Measurement | The app notifies the current status (e.g. in less than 0.5 s) |
> Narration: A quality scenario is expressed as stimulus and response, with six parts: stimulus, stimulus source, environment, artifact, response, and response measure. For example, in the smart switch: the stimulus is to turn it on or off through the app, the source is the user, the environment is the switch installed in the house, the response is that it turns the light bulbs on or off, and the measure is that the app notifies the current state.

### Attribute-Driven Design (ADD)
**What is**
- Defines the architecture **based on quality attributes**
- **recursive** decomposition: at each stage **tactics and patterns** are chosen
- Goes **after requirements analysis**
- Output: first levels of the **decomposition view** of modules
**Key idea**
- Part of **architectural drivers**
- Functionality is assigned to the pattern modules
- It is not a ready-to-implement architecture: detailed decisions are missing
> Narration: ADD is an approach that defines architecture based on quality attributes. It is a recursive decomposition: at each stage, tactics and architectural patterns are chosen to satisfy quality scenarios, and then functionality is assigned to the modules. It is applied after requirements analysis, and its output is the first levels of the module decomposition view.

### Steps of ADD
1. **0. Quality cases** — prioritized requirements and ready quality scenarios
2. **1. Choose the module** — usually the complete system; then subsystems and submodules
3. **2. Refine the module** — A controllers B pattern and tactics C modules and functionality D interfaces E verify cases and scenarios
4. **3.Repeat** — for each module that requires further decomposition
> Narration: The steps of ADD. Step zero: have quality scenarios and prioritized requirements. Step one: choose the module to decompose, usually the complete system. Step two: refine the module. A, choose the architectural drivers. B, choose a pattern and tactics. C, instantiate modules and assign functionality with multiple views. D, defines the interfaces of the secondary modules. And E, verify and refine use cases and quality scenarios. Step three: repeat for each module that needs decomposition.

### ADD example: smart lamp
- Restrictions: **interoperability** with Alexa and the cloud; connect in **30 s**, turn on in **0.5 s**
- **Controllers:** network connection via app, efficient communication with the cloud, several assistants, real time
- **Tactics and pattern:** separate interface, communication and light bulb; **Broker** pattern that forwards orders to N bulbs
- **Modules:** user interface, cloud system (requests, sending, data, monitoring) and light bulb (reception, network, remote connection)
> Narration: In the smart lamp example, the constraints are interoperability with Alexa and the cloud, connecting in thirty seconds, and turning on in half a second. The drivers are: connection to the network through the app, efficient communication with the cloud, support of several assistants and real time. The tactic is to separate interface, communication and bulb, and the chosen pattern is the broker, which forwards orders to many bulbs. The modules are the user interface, the cloud system and the light bulb.

### Quiz: How many architectural drivers are typically chosen?
- a) All system requirements
- b) More than 100
- c) exactly one
- d) Less than 10, those with the greatest impact
**Correct: d** — Those with the greatest impact on the architecture are chosen, usually less than 10.

### Quiz: Which is NOT one of the parts of a quality scenario?
- a) Stimulus
- b) Response Measurement
- c) Project budget
- d) Stimulus source
**Correct: c** — The parts are stimulus, source, environment, artifact, response, and response measurement.

### Quiz: In ADD, what is done in step 2B of module refinement?
- a) Verify quality scenarios
- b) Choose an architectural pattern that satisfies the drivers
- c) Define the interfaces
- d) Repeat decomposition
**Correct: b** — 2B: Choose an architectural pattern (and tactics) that satisfy the drivers.

### Case study
**Prompt:** They design the architecture of a smart switch with dimmer that is controlled by app and voice assistant, and must respond in less than 0.5 s. (1) What is ADD step 0? (2) Name two drivers. (3) What pattern already seen is used to forward orders to many devices? (4) What is defined in the 2D step? ==Solve.==
**Solution:**
- (1) Have **prioritized requirements** and **quality scenarios** (stimulus-response)
- (2) Ex.: **response time < 0.5 s** and **interoperability** with multiple assistants
- (3) **Broker** pattern: passes orders through a central system to N devices
- (4) The **interfaces of the secondary modules** (functional, quality and business)
- Then **repeat** the process in the modules that need it

### Exam summary
- **Requirements:** functional, quality and business
- **Drivers:** priority objectives converted into scenarios; less than 10
- **Quality scenario:** stimulus, source, environment, artifact, response, measurement
- **ADD:** recursive decomposition guided by quality attributes
- **Steps:** 0 quality cases, 1 choose module, 2 refine (A–E), 3 repeat
> Narration: To take the exam. Requirements: functional, quality and business. Drivers: priority objectives converted into scenarios, less than ten. Quality scenario: stimulus, source, environment, artifact, response and measurement. A D D: recursive decomposition guided by quality attributes. And the steps: zero, quality cases; one, choose module; two, refine from A to E; three, repeat.

## 07 - Architecture and prototype validation
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 07 - Architecture and prototype validation.json` · Source: class slides

### Validation of ==architecture== and prototypes
*Validation · quality scenarios · prototypes: dimensions, advantages and disadvantages*
<sub>Systems Architecture: Behavior and Optimization · Topic 7</sub>
> Narration: Systems architecture review. Topic seven: validation of the architecture and prototypes. We will see what validation is, how an architecture is validated and what prototypes are. Then, three exam-type questions and an applied case.

### Validation in software and architecture
**Insoftware**
- Application of **tests** and **scenario tests**
- Unitary, smoke, functional, regression, integration
**In architecture**
- **Check quality scenarios**
- Acceptance criteria
- **Restrictions and limitations**
*Validating is **ensuring quality** and **certifying** that the expected functionalities work.*
> Narration: Validation means ensuring quality and certifying that the expected functionalities work. In software it is done with tests and scenario tests: unit, smoke, functional, regression and integration. In architecture it is done by verifying the quality scenarios, the acceptance criteria and the restrictions or limitations.

### Software testing, in order
| guy | When and how |
|---|---|
| Unitary | At the beginning of the cycle; it is written by the developer; automated in the pipeline |
| Smoke | After the unitary; subset of cases that covers the most important |
| Functional | After the smoke; verifies that a feature works as required |
| regression | After the functional ones; automated; reviewed every sprint |
| Integration | After functionals and regression; test interactions between components |
> Narration: The order of software testing: unitary, early in the cycle, written by the developer, and automated. Smoke, a subset of cases that covers the most important things. Functional, which checks a feature based on its requirement. Regression, automated and reviewed every sprint. And integration, which tests the interactions between components.

### Validate the architecture with ADD
- Each **quality scenario** is marked as: **satisfied**, satisfied **with restrictions**, **neutral** (is assigned to a module) or **not satisfied**
- If a scenario is not satisfied and is important, the decomposition is **reconsidered**; If not, **justification is recorded**
- The **constraints** can be satisfied by decomposition, by **one** child module or by **several**
- Knowing which module meets each constraint allows you to **validate it after development**; everything is **documented**
> Narration: With ADD, each quality scenario is marked as satisfied, satisfied with constraints, neutral, in which case it is assigned to a module, or not satisfied. If an important one is not satisfied, the decomposition is reconsidered; if not, the justification is recorded. The constraints can be met by decomposition, by one child module or by several. Knowing which module meets each constraint allows it to be validated after development, and everything must be documented.

### What is a prototype?
- **concrete** representation of part or all of a system: a **tangible artifact**, not an abstract description
- Allows users, clients and developers to **visualize and reflect** on the system
- More oriented to **discover and generate ideas** than to evaluate existing ones
- Architects use them to study **technical feasibility**; the successful ones **evolve towards the final product**
> Narration: A prototype is a concrete representation of part or all of a system; It is a tangible artifact, not an abstract description. It allows users, clients and developers to visualize and reflect on the system, and is more aimed at discovering new ideas than evaluating existing ones. Architects use them to study technical feasibility, and successful prototypes evolve into the final product.

### Four dimensions of a prototype
| Dimension | What does it describe? |
|---|---|
| Representation | The way: paper sketches or computer simulations |
| Precision | Level of detail: informal or very refined |
| Interactivity | How much the user can interact: visual only or interactive |
| Evolution | Expected life cycle: disposable or iterative |
> Narration: The prototypes are analyzed in four dimensions. The representation, or form: sketches on paper or simulations. Precision, or level of detail. Interactivity, how much the user can interact. And evolution, which can be disposable or iterative.

### Advantages and disadvantages of prototypes
**Advantages**
- **Less time and cost**: they better estimate the next effort
- **More user participation** and early feedback
- **They ensure quality**: they reveal oversights and limitations
- **Innovation**: they explore new ideas
**Disadvantages**
- **Insufficient analysis** due to overconfidence in the prototype
- **User confusion** between prototype and finished system
- **Expenses** of the prototyping phase
> Narration: The advantages: less time and cost, greater user participation with early feedback, quality assurance because they reveal oversights and limitations, and innovation. The disadvantages: insufficient analysis due to overconfidence in the prototype, user confusion between the prototype and the finished system, and the expense of the prototyping phase.

### Quiz: A quality scenario is not satisfied with the current decomposition and is important. What should be done?
- a) ignore it
- b) Rethink decomposition
- c) Remove it from the requirements
- d) Mark it as satisfied
**Correct: b** — If it is important, the decomposition is reconsidered; if not, the justification is recorded.

### Quiz: The dimension of a prototype that indicates whether it is disposable or iterative is:
- a) Representation
- b) Evolution
- c) Precision
- d) Interactivity
**Correct: b** — Evolution describes the life cycle of the prototype: disposable or iterative.

### Quiz: What is a disadvantage of prototypes?
- a) Increased user engagement
- b) Lower cost
- c) User confusion between the prototype and the final system
- d) Better innovation
**Correct: c** — The user may confuse the prototype with the finished system, especially if the end differs greatly.

### Case study
**Prompt:** A team designed the architecture of a home automation app. (1) How do you validate the “power on in less than 0.5 s” scenario? (2) They want to show the idea to clients with paper sketches and then a clickable version. What dimensions vary? (3) A prototype risk. ==Solve.==
**Solution:**
- (1) Verify the **quality scenario** with its **response measure** (0.5 s) in the responsible module
- (2) They change **representation** (paper to digital) and **interactivity** (visual to clickable)
- (3) Risk: the client **confuses the prototype with the final system**, or **insufficient analysis is done**
- Document scenarios, responsibilities and restrictions

### Exam summary
- **Validate:** ensure quality; software tests, architecture scenarios
- **Scenarios:** satisfied, with restrictions, neutral or not satisfied
- **Prototype:** concrete representation of part or all of the system
- **4 dimensions:** representation, precision, interactivity, evolution
- **Pros:** less cost and early feedback; **cons:** confusion and insufficient analysis
> Narration: To take the exam. Validating is ensuring quality: software tests, quality scenarios in architecture. Scenarios can be satisfied, constrained, neutral or unsatisfied. A prototype is a concrete representation of part or all of the system, with four dimensions: representation, precision, interactivity and evolution. Its advantages: less cost and early feedback; Its disadvantages: user confusion and insufficient analysis.

## 08 - Web architecture- components (DNS, balancer, cache, CDN) and scalability
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 08 - Web architecture- components (DNS, balancer, cache, CDN) and scalability.json` · Source: class slides

### Architecture ==web== and scalability
*DNS · balancer · servers · cache · queues · search · data · CDN*
<sub>Systems Architecture: Behavior and Optimization · Topic 8</sub>
> Narration: Systems architecture review. Topic eight: web architecture. We will see its components: D N S, load balancer, servers, cache, work queues, search, data, cloud storage and C D N, in addition to scalability. Then, three exam-type questions and an applied case.

### Route of a web request
**DNS → load balancer → Application servers → DB, cache and services**
- **DNS**: domain name to IP address
- **load balancer**: distributed between servers
- **Application servers**: business logic
- **DB, cache and services**: data and support
*The **CDN** serves static assets from **perimeter** servers close to the user.*
> Narration: This is how a petition travels. The D N S translates the domain name to an IP address. The load balancer distributes the requests between the application servers, which execute the business logic and are supported by databases, caches and services. The C D N serves static assets from edge servers close to the user.

### Horizontal and vertical scaling
**Horizontal**
- **More machines** are added to the group
- **Fault Tolerant**
- Allows you to **plan interruptions**
- It is what is **preferred** on the web
**Vertical**
- **More power** is added to a machine (CPU, RAM, disk)
- It has a **limit**
- Single point of failure
*The **load balancer** distributes requests so that no server is overloaded.*
> Narration: There are two ways to scale. The horizontal adds more machines; It is fault tolerant and allows interruptions to be planned, which is why it is preferred on the web. The vertical adds more power to a machine, but it has a limit. The load balancer makes horizontal scaling possible, spreading out requests so that no server is overloaded.

### Components of web architecture (1 of 2)
| components | function |
|---|---|
| DNS | Key-value lookup: domain to IP address |
| load balancer | Route requests and avoid overloading servers |
| Application servers | They execute business logic and respond to the user |
| DB servers | Defines, insert, query, update and delete data |
| Cache service | Key-value store for expensive results: faster response |
> Narration: The D N S is a key value lookup from domain to IP address. The balancer routes requests and avoids overloading servers. Application servers execute the business logic. Database servers store and query data. And the cache service saves expensive-to-compute results to return them faster.

### Components of web architecture (2 of 2)
| components | function |
|---|---|
| Work queues and servers | **asynchronous** background job: a queue of jobs and servers that run them |
| Full-text search | Use an **inverted index** (ElasticSearch, Solr, Algolia) |
| Services | Separate applications: authentication, payments, data conversion |
| Data | Pipeline: **firehose**, **warehouse** and converted storage |
| cloud storage | Save and share files via REST API over HTTP (Amazon S3) |
| CDN | Static assets served from **perimeter** servers |
> Narration: Work queues run asynchronous tasks in the background. Full text search uses an inverted index, with tools like ElasticSearch. Services are separate applications, such as authentication and payments. The data pipeline has firehose, warehouse, and transformed storage. Cloud storage, such as Amazon S3, saves files with a REST API. And C D N serves static assets from edge servers.

### Quiz: Why is horizontal scaling preferred on the web?
- a) Because you don't need a balancer
- b) Because it has a growth limit
- c) Because it provides fault tolerance and does not have the vertical limit
- d) Because it uses a single more powerful machine
**Correct: c** — Adding machines provides fault tolerance and avoids the vertical scaling limit.

### Quiz: Which component reduces latency by serving images and CSS from servers close to the user?
- a) CDN
- b) DNS
- c) Job queue
- d) Inverted index
**Correct: a** — The CDN distributes static assets to edge servers.

### Quiz: Sending emails and generating reports in the background, without blocking the response to the user, is solved with:
- a) Cache service
- b) load balancer
- c) DNS Server
- d) Job queue and job servers
**Correct: d** — The job queue runs asynchronous tasks with job servers.

### Case study
**Prompt:** An online store suffers slowness on Black Friday. (1) How to distribute traffic? (2) How to avoid consulting the DB on each visit to the catalog? (3) How to speed up photos and CSS for distant users? (4) Where to process the sending of confirmation emails? ==Propose components.==
**Solution:**
- (1) **Load balancer** + **horizontal** scaling of application servers
- (2) **Cache service** for catalog and expensive results
- (3) **CDN** with edge servers for static assets
- (4) **Job Queue** with job servers (asynchronous)
- Bonus: **separate full-text search** for the catalog

### Exam summary
- **Path:** DNS → balancer → application servers → DB, cache, services
- **Horizontal Scaling** preferred: Fault tolerant, no vertical limit
- **Cache** speeds up; **job queue** does the asynchronous thing
- **Full-text:** inverted index; **data:** firehose, warehouse
- **CDN:** static assets from edge servers
> Narration: To take the exam. The path: D N S, balancer, application servers, and database, cache and services. Horizontal scaling is preferred, because it is fault tolerant. The cache does the accelerating thing and the job queue does the asynchronous thing. Full text search uses inverted index, and the data pipeline has firehose and warehouse. And C D N serves static assets from edge servers.

## 09 - REST services, APIs and application types (hybrid, cross-platform, RIA, SPA)
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 09 - REST services, APIs and application types (hybrid, cross-platform, RIA, SPA).json` · Source: class slides

### REST, ==APIs== and application types
*REST · verbs and codes · API · hybrid · cross-platform · RIA · SPA*
<sub>Systems Architecture: Behavior and Optimization · Topic 9</sub>
> Narration: Systems architecture review. Topic nine: REST services, A P I s and types of applications: hybrid, cross platform, R I A and S P A. Then, three exam-type questions and an applied case.

### REST: architectural style
**Idea**
- **REpresentational State Transfer**
- Standards for communication between web systems
- Transacciones **independientes**
- **Separate client and server**: evolve separately
**Request**
- **HTTP verb**: the operation
- **Header**: content type (`Accept`, MIME types)
- **Path** of the resource (plural and hierarchical)
- **Body** (optional), e.g. e.g. in POST
> Narration: REST is an architectural style that establishes standards for communication between web systems, with independent transactions and separate client and server, so that each one evolves on its own. A request consists of an H T T P verb, a header with the content type, the path of the resource, which must be plural and hierarchical, and an optional body.

### HTTP verbs and response codes
| Verb/code | Meaning |
|---|---|
| GET | Retrieve a resource or collection |
| POST | Create a new resource |
| PUT | Update a resource by ID |
| DELETE | Delete a resource by ID |
| 200 / 201 / 204 | OK / created / no content |
| 400 / 403 / 404 / 500 | Bad request/forbidden/not found/internal error |
> Narration: The four verbs: GET retrieves, POST creates, PUT updates and DELETE deletes. The most common codes: two hundred, OK; two hundred and one, created; two hundred and four, without content; four hundred, incorrect request; four hundred and three, prohibited; four hundred and four, not found; and five hundred, internal server error.

### The 6 restrictions of RESTful
- **Client-server**
- **Stateless:** the session state is saved by the **client**
- **Cache capacity**
- **Layered system**
- **Code on demand** (optional)
- **Uniform interface:** identified resources, representations, self-describing messages and **hypermedia**
> Narration: The six restrictions of RESTful: client server; stateless, where the session state is saved by the client; cache capacity; layered system; code on demand, which is optional; and uniform interface, with identified resources, representations, self-describing messages and hypermedia.

### API, SOAP and REST
**API**
- Set of **definitions and protocols** for integrating software
- They function as a **contract** between the parties
- Policies: **private, public or partner**
- Websites use **HTTP** with **JSON or XML**
**SOAP vs. REST**
- **SOAP:** protocol with official standard; **XML** messages; HTTP or SMTP
- **REST:** architecture style; JSON or XML; **simplest** and the most used
> Narration: An A P I is a set of definitions and protocols for integrating software, and functions as a contract between the parties. Depending on your policy, it can be private, public or partner. Web APIs use H T T P and J S O N or X M L formats. SOAP is a protocol with an official standard and X M L messages. REST is an architectural style, simpler and the most used today.

### Hybrid, native and web
| guy | Characteristics |
|---|---|
| Native | Platform specific; use all hardware; **faster**; in the store |
| Hybrid | HTML5, CSS and JavaScript in a **native shell** (webview); a single code base; somewhat slower; in the store |
| Web | Runs in the browser; not installed; limited resources |
| Cross-platform (compiled) | A **compiled to native** codebase; near-native performance (e.g. Flutter); not suitable for web |
> Narration: The native app is platform-specific, uses all the hardware, and is faster. The hybrid uses H T M L five, C S S and JavaScript within a native shell, with a single code base, and is somewhat slower. The website runs in the browser and is not installed. And cross platform compiles a single code base to native, with near-native performance, like Flutter.

### RIA and SPA
**RIA**
- Web application with **desktop features**
- Part of the calculation is transferred to the **client**
- **Single page** interface, without reloading everything
- Info in **real time**, advanced visualization
**SPA (Single Page Application)**
- **A single page** is loaded and **dynamically updated** with JavaScript
- Few requests, smooth experience
- Cons: initial load and **SEO**
> Narration: A R I A, Rich Internet Application, is a web application with desktop features. It moves part of the calculation to the client, uses a single-page interface without complete reloads, and offers real-time information and advanced visualization. A S P A, single page application, loads a page and dynamically updates it with JavaScript. It has few requests and a smooth experience; Its cons are the initial load and S E O positioning.

### Quiz: To create a new resource in a REST API, use the verb:
- a) GET
- b) PUT
- c) DELETE
- d) POST
**Correct: d** — POST creates; GET retrieves; PUT updates; DELETE deletes.

### Quiz: The server responds that the requested resource does not exist. What code does it return?
- a) 200
- b) 404
- c) 500
- d) 201
**Correct: b** — 404 Not Found: The resource could not be found.

### Quiz: A mobile app written in HTML5, CSS and JavaScript within a native shell for Android and iOS is:
- a) Native
- b) Cross compiled
- c) Hybrid
- d) RIA
**Correct: c** — Hybrids are web apps within a native shell with a single code base.

### Case study
**Prompt:** A startup wants a mobile app for Android and iOS with a single code base and near-native performance, consuming a book API. (1) What type of app is best? (2) What verb and code when creating a book? (3) What REST restriction implies not saving the session on the server? (4) And for the administration web panel? ==Solve.==
**Solution:**
- (1) **Cross-platform compiled** (e.g. Flutter): one codebase, near-native performance
- (2) **POST** and response **201 (Created)**
- (3) **Stateless**: the session is saved by the client (e.g. with a token)
- (4) A **SPA/RIA** that consumes the same REST API
- The API acts as a **contract** between mobile and web

### Exam summary
- **REST:** style with separate client-server, **stateless**, layered
- **Verbs:** GET, POST, PUT, DELETE; codes 200, 201, 204, 400, 403, 404, 500
- **API:** contract; private, public or partners; SOAP vs REST
- **Mobile:** native, hybrid (shell + web), cross-platform (compiled)
- **Web:** RIA (desktop on web) and SPA (single page)
> Narration: To take the exam. REST: separate, stateless and layered client servers. Verbs: GET, POST, PUT and DELETE, with codes two hundred, two hundred one, two hundred four, four hundred, four hundred three, four hundred four and five hundred. An A P I is a contract; It can be private, public or partner. On mobile: native, hybrid and cross platform. On the web: R I A and S P A.

## 10 - Web architecture, security, and root cause analysis (RCA) issues
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 10 - Web architecture, security, and root cause analysis (RCA) issues.json` · Source: class slides

### Web incidents, security and ==RCA==
*Physical and application incidents · security · root cause analysis*
<sub>Systems Architecture: Behavior and Optimization · Topic 10</sub>
> Narration: Systems architecture review. Topic ten: web architecture incidents, security and root cause analysis, R C A. Then, three exam-type questions and an applied case.

### Physical and application incidents
**physics**
- **Server capacity:** disk, memory, connection
- **Location:** response time and connection between servers
- **Bandwidth** and Internet protocols
**Application**
- **Scalability:** synchronize servers, times between them, locations, modules that are difficult to scale
- **Incorrect or missing SEO**: you must think from the beginning
*A good architect understands the **future of the system** and chooses the **right level** of architecture: an MVP does not need over-design.*
> Narration: Physical incidents arise from the capacity of the server, such as disk, memory and connection, from the location, which affects response time, and from bandwidth. Application problems include scalability problems: synchronizing servers, response times between them, different locations and modules that are difficult to scale. And the incorrect or missing S E O, which must be thought about from the beginning. A good architect understands the future of the system and chooses the right level of architecture; an M V P does not need overdesign.

### Security incidents (1 of 2)
| stroke | What does it consist of? |
|---|---|
| SQL injection | The attacker uses the application code to **read, alter or delete data** from the database |
| Cross-Site Scripting (XSS) | Injects **client-side scripts** that run in the victim's browser: hijacks sessions or redirects |
| Mishandling of authentication | Unprotected credentials or session IDs: **session is hijacked** and identity is assumed |
> Narration: S Q L injection uses application code to read, alter, or delete data from the database. Cross site scripting, or X S S, injects client-side scripts that run in the victim's browser. And mishandled authentication leaves credentials or session identifiers unprotected, allowing the session to be hijacked.

### Security incidents (2 of 2)
| stroke | What does it consist of? |
|---|---|
| Exposure of object references | The URL exposes files, records or internal keys and the hacker manipulates them to see **data of others** |
| Incorrect configuration | Lack of maintenance of the app, servers and platform configuration: it can lead to **total compromise** |
| CSRF | A third-party site **tricks the authenticated user** into performing an action they did not intend |

*Note:* The best way to know if there are vulnerabilities: **regular security audits**.
> Narration: Object reference exposure occurs when the U R L displays internal files or records, and the hacker manipulates them to view data from other users. Misconfiguration is a lack of configuration maintenance, and can compromise the entire system. And C S R F tricks an authenticated user into performing an action they didn't want. The best way to detect vulnerabilities is to do regular security audits.

### Root Cause Analysis (RCA)
**What is**
- Technique to answer **why the problem occurred**
- Determine **what happened**, **why** and **how to reduce** recurrence
- It assumes **interrelated** systems; may reveal **more than one root cause**
**Types of causes**
- **Physics:** something material failed
- **Human:** someone did something wrong or didn't do what was necessary
- **Organizational:** a defective system, process or policy
> Narration: Root cause analysis answers why the problem occurred. Determine what happened, why it happened, and what to do to reduce the likelihood of it happening again. It assumes that systems are interrelated and can reveal more than one root cause. There are three types of causes: physical, when something material fails; human, when someone did something wrong or did not do what was necessary; and organizational, when a system, process or policy is defective.

### The 5 steps of RCA
1. **1. Define the problem** — What do you see? What are the symptoms?
2. **2. Collect data** — What proof is there? Since when? What is the impact?
3. **3. Identify causal factors** — 5 whys, drill down, appreciation, cause and effect diagram
4. **4. Identify the root cause(s)** — Why does each factor exist?
5. **5. Recommend and implement solutions** — what, how, who and what risks
> Narration: The R C A has five steps. One, define the problem and its symptoms. Two, collect data: evidence, duration and impact. Three, identify causal factors with tools such as the five whys, drill down, appreciation, and cause and effect diagrams. Four, identify the root causes. And five, recommend and implement solutions, defining who is responsible and what risks there are.

### Tools to analyze a web architecture
- **Page Speed:** PageSpeed Insights
- **Monitoring** of the site and servers
- **Stress tests:** JMeter (e.g. 100 users or threads)
- **Periodic security audits**
> Narration: To analyze a web architecture, page speed tools are used, such as PageSpeed Insights; monitoring; stress tests, like JMeter, with, for example, a hundred users; and periodic security audits.

### Quiz: An attacker injects JavaScript into the output of an application to execute it in the victim's browser. What attack is it?
- a) SQL injection
- b) CSRF
- c) Bad configuration
- d) Cross-Site Scripting (XSS)
**Correct: d** — XSS: injection of client-side scripts into the victim's browser.

### Quiz: A third-party site causes a user already authenticated at your bank to inadvertently execute a transfer. What attack is it?
- a) CSRF
- b) SQL injection
- c) Reference exhibition
- d) XSS
**Correct: a** — CSRF: Authenticated user is tricked into performing an unwanted action.

### Quiz: In RCA, what tool is asking “why?” repeatedly until you get to the root?
- a) Gantt chart
- b) The 5 whys
- c) PageSpeed Insights
- d) stress test
**Correct: b** — The 5 whys: ask why until you get to the root of the problem.

### Case study
**Prompt:** A university site takes 12 seconds to load and sometimes shows another student's data when the ID in the URL changes. (1) What tool measures speed? (2) How to simulate 500 users? (3) What vulnerability is the case of ID in URL? (4) What technique would you use to find the source of the slowness? ==Solve.==
**Solution:**
- (1) **PageSpeed Insights**
- (2) **JMeter**: stress test with 500 users (threads)
- (3) **Exposure of direct object references**: missing authorization validation
- (4) **RCA**: define, collect data, causal factors (5 whys, cause-effect), root cause and solution
- Additionally: **periodic security audits**

### Exam summary
- **Physical incidents:** capacity, location, bandwidth
- **Application:** scalability and SEO
- **Security:** SQL injection, XSS, authentication, references, configuration, CSRF
- **RCA:** physical, human and organizational causes; 5 steps
- **Tools:** PageSpeed, monitoring, JMeter
> Narration: To take the exam. Physical incidents: capacity, location and bandwidth. Application: scalability and S E O. Security: S Q L injection, X S S, authentication, references, configuration and C S R F. The R C A has physical, human and organizational causes, and five steps. And the tools are PageSpeed, monitoring and JMeter.

## 11 - Continuous integration and delivery (CI-CD) and distributed applications
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 11 - Continuous integration and delivery (CI-CD) and distributed applications.json` · Source: class slides

### ==CI/CD== and distributed applications
*Continuous integration · continuous delivery · characteristics of distributed systems*
<sub>Systems Architecture: Behavior and Optimization · Topic 11</sub>
> Narration: Systems architecture review. Topic eleven: integration and continuous delivery, and distributed applications. Then, three exam-type questions and an applied case.

### Continuous Integration (CI)
- Developers **merge their changes regularly** into a central repository; **automated builds and tests** are then executed
- Born from **agile methodologies** and continuous delivery
- It has an **automation** component and a **cultural** component
- Goals: **find bugs faster**, improve quality and reduce time to validate and release
> Narration: In continuous integration, developers merge their changes regularly into a central repository, and then automated builds and tests are run. It was born from agile methodologies, and has an automation component and a cultural component. Your goals are to find bugs faster, improve quality, and reduce time to validate and release.

### How CI/CD works
**Commit → CI → Continuous delivery → Production**
- **Commit**: changes to the shared repository (Git)
- **CI**: compile and run unit tests automatically
- **Continuous delivery**: test and prepare for launch
- **Production**: deployment
***Continuous delivery:** changes are created, tested, and **ready** for production. CI expands into delivery.*
> Narration: Developers make frequent commits to a shared repository, such as Git. The continuous integration service builds and runs unit tests automatically to detect errors immediately. Continuous delivery expands continuous integration: changes are automatically created, tested, and prepared for release to production.

### Benefits of continuous integration
**Benefits**
- **Bugs** found and fixed **faster**
- **Faster** and frequent updates
- Greater **productivity**: fewer manual tasks and fewer errors for clients
**Before CI**
- Working **isolated** for long periods
- Fusions **difficult and slow**
- Errors **accumulated** without correction
> Narration: The benefits: bugs found and fixed faster, faster and more frequent updates, and greater productivity because manual tasks are eliminated. Previously, developers worked in isolation for long periods, mergers were difficult, and bugs piled up unfixed.

### Distributed applications
- They run on **several computers on a network at the same time**, on servers or in the cloud
- Two programs: **client software** (accesses the data) and **server software** or cloud (processes it)
- If one component goes down, it can **failover** to another
- They are usually deployed in the **cloud** and with **containers** (Docker)
> Narration: Distributed applications run on multiple computers on a network at the same time, on servers or in the cloud. They are divided into client software, which accesses the data, and server or cloud software, which processes it. If one component goes down, it can fail over to another. They are usually deployed in the cloud and with containers such as Docker.

### Six characteristics of distributed systems
| Features | Idea |
|---|---|
| Resource sharing | Shared hardware and software, with a **resource manager** |
| Openness | Standard protocols and **public interfaces**; hardware and software from different manufacturers |
| Concurrence | Several processes in parallel: **M computers, up to M processes** |
| Scalability | Grow by adding resources |
| fault tolerance | Continue operating if a component fails |
| Transparency | Hide the distribution from the user |
> Narration: Six features: resource sharing, with a resource manager; openness, with standard protocols and public interfaces; concurrency, several processes in parallel; scalability; fault tolerance; and transparency, which hides the distribution from the user.

### Quiz: What is a key objective of continuous integration?
- a) Remove version control
- b) Find and fix bugs faster
- c) Avoid automated tests
- d) Working in isolation for months
**Correct: b** — CI seeks to find bugs quickly, improve quality, and shorten release.

### Quiz: What does continuous delivery add over continuous integration?
- a) Nothing
- b) Compilation only
- c) Automatically prepare changes for release to production
- d) Eliminate unit tests
**Correct: c** — Continuous delivery creates, tests, and prepares changes for production.

### Quiz: A system uses standard protocols and published interfaces to combine hardware from different manufacturers. What feature is it?
- a) Transparency
- b) Concurrence
- c) Opening
- d) Scalability
**Correct: c** — Openness: standard protocols and public interfaces.

### Case study
**Prompt:** A team merges its changes once a month and there are always conflicts and bugs accumulating. (1) What practice to adopt? (2) What happens in each commit? (3) What does continuous delivery add? (4) The app runs on several servers and a node goes down: what feature keeps it alive? ==Solve.==
**Solution:**
- (1) **Continuous Integration**: Merge changes frequently into a central repository
- (2) Automatically **compiles and runs tests** to detect errors immediately
- (3) Changes are automatically **tested and prepared** for production
- (4) **Fault Tolerance**: Failover to another component
- Result: faster errors, more frequent deliveries

### Exam summary
- **CI:** merge followed, compile and test automatically
- **CD:** the changes are ready for production
- **Benefits:** Fast errors, frequent deliveries, more productivity
- **Distributed:** client and server on multiple machines; failover
- **6 characteristics:** resources, openness, concurrency, scalability, fault tolerance, transparency
> Narration: To take the exam. Continuous integration: merge followed, build and test automatically. Continuous delivery: changes are ready for production. Benefits: fast errors, frequent deliveries and more productivity. Distributed applications have client and server on multiple machines, with failover. And six characteristics: resources, openness, concurrency, scalability, fault tolerance and transparency.

## 12 - Data integration vs application integration- scenarios and challenges
*Spec:* `specs/Systems Architecture- Behavior and Optimization - 12 - Data integration vs application integration- scenarios and challenges.json` · Source: class slides

### Integration of ==data== versus applications
*ETL · real time · advantages · scenarios and challenges*
<sub>Systems Architecture: Behavior and Optimization · Topic 12</sub>
> Narration: Systems architecture review. Topic twelve: data integration versus application integration, with its common scenarios and challenges. Then, three exam-type questions and an applied case.

### Data integration and application integration
**data**
- Gather data in a **standard and non-redundant** way, without sacrificing quality
- Oriented to **batch** and **data at rest**
- Uses: **ETL** and data cleaning
- Quantity: from one record to **terabytes**
**From applications**
- Integrates **live operational data**, in **real time**
- An **event** triggers a stream that updates other applications
- **Reliable and timely** exchange of messages between applications
- Little data per task, **thousands of tasks per hour**
> Narration: Data integration brings data together in a standard, non-redundant way, without sacrificing its quality. It is oriented towards batches and data at rest, and its uses are E T L and data cleansing. You can move from one record to terabytes. Application integration integrates live, real-time operational data. An event triggers a flow that updates other applications, with a reliable and timely exchange of messages. Each task moves little data, but there can be thousands per hour.

### Comparison
| Aspect | Data integration | Application integration |
|---|---|---|
| approach | Move and transform data; ignore business logic | Links systems at the **application logic** level; data is spectators |
| mode | **Batches**, data at rest | **Real time**, messages |
| Mechanism | Databases and their migration modules | **APIs** |
| Frequency | Scheduled: weekly, daily, hourly | Many times per hour |
| Availability | Requires that the DB not be in use | Data available at all times |
> Narration: Let's compare. Data integration moves and transforms data and ignores business logic; Applications link systems at the application logic level. The data works in batches, with data at rest, through the databases. The applications one works in real time, with messages and APIs. The data one requires that the database is not in use; In applications, data is available at all times.

### Advantages of application integration
- **Instant data:** real-time integration to detect anomalies and decide with data
- **Fragmented data** between applications (SaaS): consulted by **API**
- **Agility:** respond quickly to new sources, logic changes and new applications
- **Cloud and open source APIs:** reduce the complexity of integrating in real time
> Narration: Its advantages: instant dataification, because by integrating in real time anomalies are detected and decisions are made with data. Fragmented data between applications, due to the use of SaaS, which is consulted by A P I. Agility, to respond quickly to new sources and changes. And cloud and open source APIs, which reduce complexity.

### Common challenges and scenarios
**Data integration**
- **Lack of availability:** the database must not be in use
- **Compatibility:** different data types between bases
- **Difficulty:** duplicates, missing and **inconsistency** when joining sources
**Application integration**
- **Poorly documented APIs:** delay integration
- **Connection problems:** queued processes to be resolved
- **Poorly developed APIs:** without standards or good practices
> Narration: In data integration the challenges are: lack of availability, because the database must not be in use; compatibility, because each database handles data types differently; and the difficulty of matching sources, which causes duplicates, missing data, and inconsistency. In application integration: poorly documented APIs, which delay integration; connection problems, which leave processes queued; and poorly developed APIs, without standards or good practices.

### Quiz: Every night millions of records are extracted, transformed and uploaded from various databases to a warehouse. What is it?
- a) Application integration
- b) Data integration (ETL)
- c) Event architecture
- d) Load balancing
**Correct: b** — Batch processing with data at rest: data integration (ETL).

### Quiz: When a sale is recorded, an event instantly updates inventory and billing in other applications. What is it?
- a) Application integration
- b) Data Cleaning
- c) Batch migration
- d) Nighttime replication
**Correct: a** — An event triggers real-time flow between applications: application integration.

### Quiz: What is a typical data integration challenge?
- a) Poorly documented APIs
- b) Processes queued due to connection failure
- c) Duplicates and inconsistency when joining sources
- d) APIs without standards
**Correct: c** — When joining sources, duplicates, missing parts, and inconsistencies may appear; the other options are application integration challenges.

### Case study
**Prompt:** A chain of stores needs: (1) to consolidate the sales of 50 branches in a central warehouse every morning, (2) for the website to notify the order to the warehouse and billing instantly, (3) to integrate a payment API with poor documentation. ==Indicate the type of integration and a challenge for each point.==
**Solution:**
- (1) **Data Integration** (Batch ETL); Challenge: **duplicates and inconsistencies**, database availability
- (2) Real-time **Application Integration** (event + API); challenge: **connection problems**
- (3) **Application Integration**; Challenge: **Poorly documented API** that delays integration
- Mitigate: validate and clean data, retry queues, and document APIs

### Exam summary
- **Data:** batch, data at rest, ETL; ignore business logic
- **Applications:** real time, messages and APIs; bind application logic
- **Application advantages:** instant data, agility, APIs
- **Data challenges:** availability, compatibility, duplicates
- **Application challenges:** Poorly documented or developed APIs, connection
> Narration: To take the exam. Data integration: batch, data at rest, E T L, and ignores business logic. Application integration: real time, messages and A P I s, linking application logic. Advantages of application: instant data, agility and A P I s. Data challenges: availability, compatibility and duplicates. Application challenges: Poorly documented or developed APIs, and connection problems.

