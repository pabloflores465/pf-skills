# Systems Metrics, Modeling and Simulation

Videos: 10. Name in the specs: Systems Metrics, Modeling and Simulation.

## 01 - Systems- entities, attributes and state
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 01 - Systems- entities, attributes and state.json` · Source: class slides

### Systems: ==entities==, attributes and state
*Simulation as a methodology and technique · systemic approach · system state*
<sub>Systems Metrics, Modeling and Simulation · Topic 1</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic one: systems, with entities, attributes and state. Then, three exam-type questions and an applied case.

### Simulation: two perspectives
**As a methodology**
- Understanding a **phenomenon or problem** by building a computer **simulation model**
- The model is a **research instrument** that is continually **refined**
**As a technique**
- Establishes the **correspondence** between the **real system** and the **model** that represents it
- Generalizes scientific **experimentation**: it is experimented on a **dynamic model**, not on the real system
*It is used to **make decisions**, evaluate **performance before building** the system and estimate the impact of changes.*
> Narration: The simulation is approached from two perspectives. As a methodology, it allows us to understand a phenomenon by building a computer simulation model, which is a research instrument that is continually refined. As a technique, it establishes the correspondence between the real system and the model that represents it, and generalizes scientific experimentation: it is experimented on a dynamic model and not on the real system. It is used to make decisions, evaluate performance before building the system and estimate the impact of changes.

### What is a system?
- **Puleo:** set of **entities** with **attributes**, which have **relationships** with each other, in an **environment**, according to a **objective**
- Organized set of **interacting and interdependent** parts that form a whole
- Basic functions: **inputs, processes and outputs**
- **Systemic approach:** passage from **reductionist** to **holistic** philosophy: the whole **is not reduced** to the sum of its parts
> Narration: According to Puleo, a system is a set of entities with attributes, with relationships among themselves, in an environment and according to an objective. It is an organized set of interacting and interdependent parts, with inputs, processes and outputs. The systemic approach is the move from reductionist to holistic philosophy: the whole is not reduced to the sum of its parts.

### Entities, attributes, relationships and state
| concept | Meaning |
|---|---|
| **Entidad** | **Object of interest** that constitutes the system; **concrete** (measurable) or **abstract** |
| **Atributo** | **Property** that characterizes an entity (structural or functional) |
| **Relationship** | **Internal or external**; reciprocal (circular) or unidirectional; network **input/output** |
| **System Status** | Characterization of entities and their attributes **at a given moment** |

*Note:* In simulation, we are interested in the **dynamic character**: the **state changes over time** and what produces them.
> Narration: The entity is an object of interest that constitutes the system, concrete if it is measurable or abstract. The attribute is a property that characterizes an entity. The relationship can be internal or external, reciprocal or unidirectional. And the state of the system is the characterization of the entities and their attributes at a given instant. In simulation, the dynamic nature is of interest: state changes over time and what produces them.

### Example: a bank
**Entities and attributes**
- **Entity:** client → attributes: type of procedure, arrival time
- **Entity:** cashier → attributes: busy or free, service speed
- **Entity:** queue → attribute: number of customers waiting
**Status and changes**
- **Status** in an instant: 3 customers in queue, 2 cashiers busy, 1 free
- Changes when a customer **arrives** or **ends** a service
- Those **events** are what are simulated
> Narration: For example, in a bank: the client entity has attributes such as the type of procedure and the arrival time; the cashier, whether he is busy or free; and the queue, the number of customers waiting. The status at a moment's notice could be three customers in line, two cashiers busy and one free. It changes when a customer arrives or a service ends, and those events are what is simulated.

### Quiz: In a system, the characterization of its entities and attributes at a given instant is called:
- a) Relationship
- b) System status
- c) Border
- d) model
**Correct: b** — System state: entities and attributes at a given moment.

### Quiz: The properties that characterize the entities of a system are called:
- a) Attributes
- b) Events
- c) States
- d) Tickets
**Correct: a** — Attributes are the properties that characterize entities.

### Quiz: In modeling and simulation, what is especially interesting about the system?
- a) Make it static
- b) Its dynamic character: changes of state over time
- c) That has no entities
- d) That has no atmosphere
**Correct: b** — The dynamic character is of interest: the changes of state over time and their causes.

### Case study
**Prompt:** A clinic wants to simulate its emergency room. (1) Name two entities and one attribute of each. (2) Describe a possible state of the system. (3) What events change the state? (4) Why simulate instead of experimenting in the real clinic? ==Solve.==
**Solution:**
- (1) **Patient** (severity level) and **doctor** (free or busy)
- (2) Ex.: **4 patients** waiting, **2 doctors busy**, **1 free**
- (3) **Arrival** of a patient and **end of care**
- (4) Experimenting in the real is **risky, costly or harmful**; The model allows you to test changes **without risk**

### Exam summary
- **Simulation:** methodology (build models) and technique (model ↔ real system)
- **System:** entities, attributes, relationships, environment and objective
- **State:** entities and attributes in an instant
- **Interesting** dynamics: changes of state over time
- **holistic** approach, non-reductionist
> Narration: To take the exam. Simulation is methodology, when building models, and technique, when relating the model to the real system. A system has entities, attributes, relationships, environment and objective. State is the entities and attributes at an instant. The dynamics are interesting: the changes of state over time. And the approach is holistic, not reductionist.

## 02 - Modeling and construction of the conceptual model
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 02 - Modeling and construction of the conceptual model.json` · Source: class slides

### Modeling and ==conceptual model==
*Model construction · hidden variables · when not to experiment with the real system*
<sub>Systems Metrics, Modeling and Simulation · Topic 2</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic two: modeling and construction of the conceptual model. Then, three exam-type questions and an applied case.

### From conceptual model to executable model
- System analysis requires a **numerically manipulable** representation
- First, the **conceptual model** is built: **approximate logical** and **simplified** representation of the real system
- It is then translated into a **model suitable for running on a computer**
- The model is a **research instrument** that is reviewed and refined
> Narration: System analysis requires a representation that can be manipulated numerically. First, the conceptual model is built, a logical, approximate and simplified representation of the real system. It is then translated into a model that can be run on a computer. The model is a research instrument that is reviewed and refined.

### Model analysis and construction process
1. **1. Entities and attributes** — identify the main entities and their characteristic attributes
2. **2. Rules** — identify and represent the rules that govern the system
3. **3. Logical interactions** — capture the nature of system interactions
4. **4. Verification** — check that the rules are a valid representation of the real system
5. **5.Randomness** — represent random behavior
> Narration: The process has five steps. One, identify the main entities and their attributes. Two, identify and represent the rules that govern the system. Three, grasp the nature of logical interactions. Four, verify that the model rules are a valid representation of the real system. And five, represent random behavior.

### Hidden variables
**The risk**
- It must be guaranteed that **there are no hidden variables**
- Example: greater **influx of public** in one period than in another, when comparing **two service strategies**
- Example: greater **workload** in the experimental period
**Consequence**
- It is **attributed** to the change in strategy which actually caused **another variable**
- Experiment results **are not comparable**
> Narration: It must be ensured that there are no hidden variables. For example, if the influx of public is greater in the period in which one service strategy is tested than in the period of the other, or if the workload is greater. Then the change in strategy is attributed to what caused another variable, and the results are not comparable.

### When you can't experiment with the real system
| reason | Example |
|---|---|
| The system **does not exist yet** | A factory in design |
| **High economic cost** | Stop a production line |
| May cause **harm or discomfort** | Test changes with real customers |
| **Time** required not feasible | Years of operation |
| Es **peligroso** | Reactor tests |
| **Variables inaccessible** or out of range | They cannot be modified in reality |
> Narration: You cannot experiment with the real system when it does not yet exist, when the economic cost is high, when it can cause harm or discomfort, when the time required makes it unfeasible, when it is dangerous, or when inaccessible or out-of-range variables are required.

### Example: manufacturing workshop
**Entities**
- **Groups of machines** of the same type (identical to each other)
- **Pieces** of **three types of product**
- Each product follows a **sequence of operations** in defined order
**Attributes and rules**
- Attribute: **average time** of each operation
- Rule: the piece goes through **each group** in its order
- If there is no free machine, **wait in line**
- Randomness: service times **variables**
> Narration: For example, a manufacturing workshop: the entities are the groups of machines, identical to each other, and the parts of three types of product, each with a sequence of operations in a defined order. The attributes include the average time of each operation. The rules: the piece goes through each group in its order and, if there is no free machine, it waits in line. And service times are variable, that is, random.

### Quiz: The logical, approximate and simplified representation of the real system that is built first is the model:
- a) Executable
- b) Conceptual
- c) Numeric
- d) End
**Correct: b** — The conceptual model is a simplified abstraction of the real system.

### Quiz: What is NOT a reason to avoid experimenting with the real system?
- a) It's dangerous
- b) The system does not exist yet
- c) The cost is high
- d) It is easy to modify all the variables
**Correct: d** — If it were easy to modify all the variables, you could experiment.

### Quiz: Comparing two service strategies in periods with different influx of public is an example of:
- a) Entity
- b) Hidden variable
- c) Attribute
- d) State
**Correct: b** — Hidden variable: another variable causes the difference.

### Case study
**Prompt:** A pizzeria wants to test a second oven. (1) Why simulate before buying it? (2) Name entities and attributes of the conceptual model. (3) Two rules of the system. (4) They tried strategy A on the weekend and B on the weekday: what's the problem? ==Solve.==
**Solution:**
- (1) The system **does not exist yet** and purchasing the oven has **high cost**
- (2) **Order** (size, time), **oven** (free or busy, capacity), **queue** (orders waiting)
- (3) The order goes to the **first free oven**; if there is none, **wait**; cooking time is **random**
- (4) **Hidden variable**: the different **affluence** makes A and B not comparable

### Exam summary
- **Conceptual model:** logical and simplified abstraction of the system
- **5 steps:** entities, rules, interactions, verification, randomness
- **Hidden variables:** invalidate the comparison of experiments
- **Do not experiment in reality:** does not exist, cost, damage, time, danger, inaccessible variables
> Narration: To take the exam. The conceptual model is a logical and simplified abstraction of the system. Five steps: entities, rules, interactions, verification and randomness. Hidden variables invalidate the comparison of experiments. And it is not experienced in reality if it does not exist, is expensive, harmful, slow, dangerous or has inaccessible variables.

## 03 - Types of models
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 03 - Types of models.json` · Source: class slides

### Types of ==models==
*Mental · verbal · physical · mathematical · deterministic, stochastic, static, dynamic*
<sub>Systems Metrics, Modeling and Simulation · Topic 3</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic three: types of models. Then, three exam-type questions and an applied case.

### Models in everyday life
- We continually use **models** to **understand and predict** the behavior of systems (Urquía)
- A system can be modeled **in multiple ways**, depending on the **purpose**
- The purpose of the simulation: **check or answer a hypothesis**
> Narration: In everyday life we continually use models to understand and predict the behavior of systems. A system can be modeled in multiple ways, depending on the purpose. And the purpose of simulation is to verify or respond to a hypothesis.

### General classification of models
| model | Features | Example |
|---|---|---|
| **Mental** | Based on **experience, intuition** or known behaviors | Anticipate traffic |
| **Verbal** | The behavior is **described in words**; requires a description | A manual or instructions |
| **Physical** | **Scale model**; allows you to check **physical or aesthetic** properties | Model or prototype of a building |
| **Mathematical** | Relationships **described mathematically**; is solved **analytically** or by **simulation** | One-tailed equations |
> Narration: The mental model is based on experience, intuition or known behaviors. Verbal describes behavior in words and requires a description. The physical is a scale model that allows you to check physical or aesthetic properties, like a mock-up. And the mathematician describes the relationships mathematically and is solved analytically or by simulation.

### Deterministic and stochastic
**Deterministic**
- **All** input variables are **deterministic**: their value is known at every moment
- Example: service with **appointments** and **pre-established** service times
- **There is no uncertainty**
**Stochastic**
- **Some** input variable is **random**; the variables calculated from it also
- Example: **parking** with entries and exits at random times
- It is studied **probabilistically**: multiple experiments and **statistical techniques**
> Narration: In a deterministic model, all input variables are deterministic, that is, their value is known at each moment; for example, a service with pre-established appointments and service times. There is no uncertainty. In a stochastic model, some input variable is random, and the variables calculated from it are random. For example, a parking lot with entrances and exits at random times. It is studied in probabilistic terms, with multiple experiments and statistical techniques.

### Static and dynamic
**static**
- Represents a system **at a particular instant**
- Or a system where **time plays no role**
**dynamic**
- Represents a system that **evolves over time**
- This is the typical case of **simulation**
*Simulation is the logical-mathematical development of a system that **imitates the operation** of a real process **over time**.*
> Narration: A static model represents a system at a particular instant, or a system where time plays no role. A dynamic model represents a system that evolves over time, and is the typical case of simulation, which imitates the operation of a real process over time.

### Quiz: A service with fixed appointments and service times, without uncertainty, is represented with a model:
- a) Stochastic
- b) Deterministic
- c) Mental
- d) physical
**Correct: b** — Deterministic: all inputs are known.

### Quiz: A scale model of a building is a model:
- a) Verbal
- b) Mental
- c) physical
- d) Mathematical
**Correct: c** — Physical: scale model to check physical or aesthetic properties.

### Quiz: A model that represents a system that evolves over time is:
- a) static
- b) dynamic
- c) Verbal
- d) Deterministic
**Correct: b** — Dynamic: the system evolves over time.

### Case study
**Prompt:** A bank studies its checkout queue. (1) If customers arrive at random times, deterministic or stochastic model? (2) Static or dynamic? (3) A manager decides "from experience" to open another box: what kind of model did he use? (4) Why are multiple replicas needed? ==Solve.==
**Solution:**
- (1) **Stochastic**: there are random inputs
- (2) **Dynamic**: the system evolves over time
- (3) **Mental model** (experience and intuition)
- (4) Results **vary** between runs: you have to use **statistics** on several replicates

### Exam summary
- **Mental, verbal, physical, mathematical**
- **Deterministic:** without uncertainty; **stochastic:** random inputs
- **Static:** an instant; **dynamic:** evolves over time
- Stochastic → **multiple replications** and statistics
> Narration: To take the exam. Mental, verbal, physical and mathematical models. Deterministic, without uncertainty; stochastic, with random inputs. Static, in an instant; dynamic, evolves over time. And in stochastics multiple replications and statistics are needed.

## 04 - Simulation- concept, advantages and steps of a study
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 04 - Simulation- concept, advantages and steps of a study.json` · Source: class slides

### ==Simulation==: concept, advantages and steps
*Model development and experimentation · advantages and disadvantages · 12 steps of a study*
<sub>Systems Metrics, Modeling and Simulation · Topic 4</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic four: simulation, with its concept, advantages and disadvantages, and the steps of a study. Then, three exam-type questions and an applied case.

### What is simulation?
- **Logical-mathematical development** of a system that **imitates the operation** of a real process **over time**
- Generates an **artificial history** of the system; Observing it and **experiencing** allows **inferring** its operational characteristics
- Two basic steps: **model development** and **experimentation**
- The model must be **validated**
> Narration: Simulation is the mathematical logical development of a system that imitates the operation of a real process over time. Generates an artificial history of the system; Observing and experimenting with it allows us to infer its operational characteristics. It has two basic steps: development of the model, which must be validated, and experimentation.

### Advantages and disadvantages
**Advantages**
- Model **quickly modifiable** to test policies or scenarios
- **Cheaper** to change the model than the real system
- Easier to understand and visualize than purely analytical
- Analyze **more complex** systems (analytics involve simplifications)
- Sometimes it is **the only way**
**Disadvantages**
- Models **expensive** and slow to develop and validate
- Requires **many runs** for optimal solutions
- It is **difficult to accept** a simulation model
- **Does not always give optimal solutions**
- It can give a **false sense of security**
> Narration: The advantages: the model is quickly modified to test policies or scenarios, it is cheaper to change the model than the real system, it is easier to understand and visualize, it analyzes more complex systems than analytical methods, and sometimes it is the only way. The disadvantages: the models are expensive and slow to develop and validate, they require many runs, they are difficult to accept, they do not always provide optimal solutions, and they can give a false sense of security.

### Steps of a simulation study (1 of 2)
| Passed | What is done |
|---|---|
| 1. Definition of the problem | Why is it studied and what **questions** to answer |
| 2. Project planning | Estimate **resources**: money, personnel, hardware, software |
| 3. System definition | What aspects of reality constitute the system |
| 4. Conceptual formulation | Preliminary model: **components, variables and interactions** |
| 5. Preliminary design of the experiment | What **inputs and outputs** and how to measure them |
| 6. Preparation of input data | How to assign values to input variables |
> Narration: The steps of a study. One, definition of the problem: why it is studied and what questions to answer. Two, project planning: estimate resources. Three, system definition Four, conceptual formulation of the model, with components, variables and interactions. Five, preliminary design of the experiment, with inputs and outputs. And six, preparation of input data.

### Steps of a simulation study (2 of 2)
| Passed | What is done |
|---|---|
| 7. Model translation | Write it in a **simulation language** |
| 8. Verification and validation | Does it operate as it should? Is the output **credible and representative**? |
| 9. Final experimental design | Experiment with several **replicas** under defined conditions |
| 10. Experimentation | Run the designed experiment |
| 11. Analysis and interpretation | Infer **conclusions** from the data |
| 12. Implementation and documentation | Present results, **document** the model and take action |
> Narration: Seven, translation of the model into a simulation language. Eight, verification and validation: if it operates as it should and if the output is credible and representative. Nine, final experimental design, with several replications. Here, experimentation. Eleven, analysis and interpretation, to infer conclusions. And twelve, implementation and documentation: present results, document the model and take actions.

### Quiz: What are the two basic steps of simulation?
- a) Planning and analysis
- b) Model development and experimentation
- c) Verification and documentation
- d) Definition and translation
**Correct: b** — Model development and experimentation.

### Quiz: What is a disadvantage of simulation?
- a) Can be modified quickly
- b) Can give a false sense of security
- c) It's cheaper than changing the current system
- d) Allows complex systems to be analyzed
**Correct: b** — It can give the analyst a false sense of security.

### Quiz: The step that studies whether the model operates as it should and if its output is credible is:
- a) Model translation
- b) Verification and validation
- c) System definition
- d) Experimentation
**Correct: b** — Verification and validation.

### Case study
**Prompt:** A hospital wants to reduce the wait in the emergency room. (1) What is the first step and what does it include? (2) What is defined in the conceptual formulation? (3) How do you ensure that the model works? (4) Why make multiple replicas? (5) An advantage of simulation before hiring more doctors. ==Solve.==
**Solution:**
- (1) **Definition of the problem**: why it is studied and what questions to answer
- (2) **Components, variables and interactions** of the preliminary model
- (3) **Verification and validation**: operates as intended and outputs credible
- (4) **random** inputs cause results to **vary**
- (5) It is **cheaper and faster** to test scenarios in the model

### Exam summary
- **Simulation:** imitate a real process over time; model + experimentation
- **Advantages:** fast, cheap, for complex systems
- **Disadvantages:** expensive, lots of running, false sense of security
- **12 steps:** from problem to documentation
- **Verification and validation** before experimenting
> Narration: To take the exam. Simulation: imitate a real process over time, with a model and experimentation. Advantages: fast, cheap and for complex systems. Disadvantages: expensive, lots of running around, and false sense of security. Twelve steps, from problem to documentation. And verification and validation before experimenting.

## 05 - Queuing theory I- Poisson and exponential arrivals
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 05 - Queuing theory I- Poisson and exponential arrivals.json` · Source: class slides

### Theory of ==tails== I: Poisson and exponential
*Queuing network · source population · arrival process · Poisson distribution*
<sub>Systems Metrics, Modeling and Simulation · Topic 5</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic five: queuing theory, part one, with the arrival process, the Poisson distribution and the exponential. Then, three exam-type questions and an applied case.

### What is a queuing system?
- Situation where **people, equipment or materials arrive** at a **service unit** and **wait** if the server is **busy**
- The process is modeled as a **queue network**: **nodes** = groups of machines; **arcs** = itineraries between them
- Elements: **source population**, **arrival process**, queue, server
> Narration: A queuing system is a situation where people, equipment or materials arrive at a service unit and wait if the server is busy. The process is modeled as a queuing network: the nodes are groups of machines and the arcs are the paths between them. Its elements are the source population, the arrival process, the queue and the server.

### Source population and arrival process
**Source population**
- **Origin** of the entities requesting the service
- Its basic characteristic is its **dimension**: **finite or infinite**
**Arrivals process**
- Formalize **how** the units arrive in the system
- **Deterministic:** preset rules (maintenance schedule)
- **Random:** only the **probability** is known; is described with a distribution
> Narration: The source population is the origin of the entities that require the service; Its basic characteristic is its dimension, finite or infinite. The arrivals process formalizes how units arrive in the system. It can be deterministic, with preset rules such as a maintenance schedule, or random, where only the probability is known and described with a probability distribution.

### Poisson and exponential: two descriptions of arrivals
**Poisson (discreet)**
- Describes the **number of arrivals** in a time interval **T**
- **independent** arrivals between intervals
- An arrival in a very short interval is **proportional** to its duration; **more than one** is insignificant
**Exponential (continuous)**
- Describes the **time between successive arrivals**
- If the number of arrivals is **Poisson**, the time between arrivals is **exponential**
- Average rate **λ** arrivals per unit of time
***P(n arrivals in T) = e^{−λT}·(λT)^{n} / n!** · Average time between arrivals = **1/λ***
> Narration: The discrete Poisson distribution describes the number of arrivals in a time interval T. Arrivals are independent between intervals, the probability of one arrival in a very short interval is proportional to its duration, and the probability of more than one arrival is insignificant. The exponential, continuous, describes the time between successive arrivals. If the number of arrivals is Poisson, the time between arrivals is exponential, with average lambda rate. The probability of n arrivals at time T is e to the minus lambda T, times lambda T to the n, over n factorial. The mean time between arrivals is one in lambda.

### Calculus with Poisson
- Poisson: number of arrivals in T: `P(n) = e^{−λT} · (λT)^{n} / n!` — λ = average arrival rate
- Hourly rate (workshop: 50 jobs in 8 hours): `λ = 50 / 8 = 6.25 jobs per hour`
- Average time between arrivals: `1/λ = 0.16 h ≈ 9.6 minutes`
> Narration: An example, that of the workshop: fifty jobs arrive per eight-hour day. The hourly rate is fifty times eight, six point twenty five jobs per hour. The average time between arrivals is one in six point twenty-five, zero point sixteen hours, about nine point six minutes.

### Quiz: The distribution that describes the time between successive arrivals is:
- a) Poisson
- b) Exponential
- c) Binomial
- d) geometric
**Correct: b** — The exponential describes the time between arrivals; Poisson the number of arrivals.

### Quiz: The basic characteristic of the source population is its:
- a) speed
- b) Dimension: finite or infinite
- c) Priority
- d) Cost
**Correct: b** — The dimension: finite or infinite.

### Quiz: A preventive maintenance schedule is an example of an arrival process:
- a) Random
- b) Deterministic
- c) Poisson
- d) Exponential
**Correct: b** — Deterministic: predetermined rules that set the time of arrival.

### Case study
**Prompt:** An average of 12 customers per hour arrive at a window, as a Poisson process. (1) What is λ? (2) Average time between arrivals? (3) What distribution models the interarrival time? (4) Is the source population finite or infinite if anyone in the city can reach it? ==Solve.==
**Solution:**
- (1) **λ = 12 clients per hour**
- (2) **1/λ = 1/12 h = 5 minutes**
- (3) **Exponential**, with mean 1/λ
- (4) **Infinite** (or very large): anyone can reach

### Exam summary
- **Queuing system:** arrivals, waiting and server; queuing network
- **Source population:** finite or infinite
- **Arrivals:** deterministic or random
- **Poisson:** number of arrivals; **exponential:** time between arrivals
- **λ:** rate; **1/λ:** average time between arrivals
> Narration: To take the exam. A queuing system has arrivals, waiting and servers. The source population is finite or infinite. Arrivals can be deterministic or random. Poisson describes the number of arrivals, and exponential describes the time between arrivals. Lambda is the rate, and one lambda is the mean interarrival time.

## 06 - Queuing Theory II- Kendall and M-M-1 Notation
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 06 - Queuing Theory II- Kendall and M-M-1 Notation.json` · Source: class slides

### Theory of ==tails== II: Kendall and M/M/1
*Kendall notation · utilization factor · performance measures*
<sub>Systems Metrics, Modeling and Simulation · Topic 6</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic six: queuing theory, part two, with Kendall's notation and the M M model one. Then, three exam-type questions and an applied case.

### Kendall Notation: A/B/s/K/N/D
| symbol | Means | Common values |
|---|---|---|
| **A** | Distribution of **arrivals** | **M** (Markovian: Poisson or exponential), **D** (deterministic), **G** (general) |
| **B** | Distribution of **service** | M, D, G |
| **s** | Number of **servers** | 1, 2, … |
| **K** | System **Capacity** | Finite or infinite |
| **N** | **Population** source | Finite or infinite |
| **D** | **Discipline** of service | **FIFO**, LIFO, priority |

*Note:* **M/M/1** = Poisson arrivals, exponential service, **one** server, infinite capacity and population, **FIFO**.
> Narration: Kendall's notation describes a queue with six symbols: A, the distribution of arrivals; B, that of the service; s, the number of servers; K, the system capacity; N, the source population; and D, service discipline. M stands for Markovian, that is, Poisson or exponential; D, deterministic; and G, general. An M M one has Poisson arrivals, exponential service, one server, infinite capacity and population, and F I F O discipline.

### Parameters and stability of M/M/s
**Parameters**
- **λ:** arrival rate (**1/λ** = average time between arrivals)
- **μ:** service rate (**1/μ** = average service time)
- **Policy:** FIFO
**Utilization factor**
- **M/M/1:** **ρ = λ / μ**
- **M/M/s:** **ρ = λ / (s·μ)**
- The system is **stable** if **ρ < 1**
- If **ρ ≥ 1**, the queue **grows without limit**
> Narration: The parameters are lambda, the arrival rate, and mu, the service rate, with policy F I F O. The utilization factor is rho equal to lambda over mu for one server, and lambda over s times mu for s servers. The system is stable if rho is less than one; If not, the queue grows without limit.

### M/M/1: performance measures (ρ < 1)
- Utilization: `ρ = λ / μ`
- Customers in the system (L) and in the queue (Lq): `L = ρ / (1 − ρ)   ·   Lq = ρ² / (1 − ρ)`
- Time in system (W) and in queue (Wq): `W = 1 / (μ − λ)   ·   Wq = ρ / (μ − λ)`
- Little's Law: `L = λ · W   ·   Lq = λ · Wq`
> Narration: For M M one with rho less than one: the average number of customers in the system is L equals rho over one minus rho, and in the queue, Lq equals rho squared over one minus rho. The mean time in the system is W equal to one over mu minus lambda, and in the tail, Wq equal to rho over mu minus lambda. And Little's law: L equals lambda times W, and Lq equals lambda times Wq.

### Example: ATM
- Data: arrivals every 8 min, service 5 min: `λ = 1/8 = 7.5 per hour   ·   μ = 1/5 = 12 per hour`
- Utilization: `ρ = 7,5 / 12 = 0,625  (estable)`
- Queue: customers and time: `Lq = 0,625² / 0,375 ≈ 1,04   ·   Wq = 0,625 / 4,5 h ≈ 8,3 min`
- Probability that there is someone in the queue: `P(n ≥ 2) = ρ² ≈ 0,39`
> Narration: Cashier example: arrivals every eight minutes and service every five minutes. Lambda is seven point five per hour and mu is twelve per hour. Rho is seven point five times twelve, zero point six hundred twenty-five: the system is stable. There are, on average, one point zero four customers in the queue, and each customer waits eight point three minutes. The probability that there is someone in the queue is rho squared, close to zero point thirty-nine.

### Quiz: In the notation M/M/1, the first M indicates that the arrivals are:
- a) Determinists
- b) Markovian (Poisson/exponential)
- c) General
- d) By priority
**Correct: b** — M = Markovian: Poisson arrivals or exponential interarrival times.

### Quiz: An M/M/1 system is stable when the utilization factor meets:
- a) ρ > 1
- b) ρ = 1
- c) ρ < 1
- d) ρ < 0
**Correct: c** — It is stable if ρ < 1; If not, the queue grows without limit.

### Quiz: If λ = 6 per hour and μ = 10 per hour in an M/M/1 queue, what is ρ?
- a) 0,40
- b) 0,60
- c) 1,67
- d) 4,00
**Correct: b** — ρ = λ / μ = 6 / 10 = 0,60.

### Case study
**Prompt:** A window receives 10 customers per hour (Poisson) and serves 15 per hour (exponential), with only one employee. (1) What Kendall model is it? (2) Calculate ρ. (3) Calculate L. (4) Calculate W in minutes. (5) What happens if λ rises to 15? ==Solve.==
**Solution:**
- (1) **M/M/1** with FIFO discipline
- (2) **ρ = 10 / 15 ≈ 0,67** (estable)
- (3) **L = ρ/(1−ρ) = 0,67/0,33 = 2** customers
- (4) **W = 1/(μ−λ) = 1/5 h = 12 minutes**
- (5) **ρ = 1**: **unstable** system, the queue grows without limit

### Exam summary
- **Kendall:** A/B/s/K/N/D; **M** = Markovian
- **M/M/1:** Poisson, exponential, 1 server, FIFO
- **ρ = λ/μ** (M/M/s: λ/sμ); **stable if ρ < 1**
- **L = ρ/(1−ρ); Lq = ρ²/(1−ρ); W = 1/(μ−λ); Wq = ρ/(μ−λ)**
- **Little's Law:** L = λW
> Narration: To take the exam. Kendall: A, B, s, K, N, D, with M for Markovian. M M one: Poisson, exponential, a server and F I F O. Rho is lambda between mu, and is stable if it is less than one. L, Lq, W and Wq with their formulas, and Little's law: L equal to lambda times W.

## 07 - Simulation methodology and experimental design
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 07 - Simulation methodology and experimental design.json` · Source: class slides

### ==simulation== methodology and experimental design
*Formulation · model · program · validation · experimental design · analysis*
<sub>Systems Metrics, Modeling and Simulation · Topic 7</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic seven: simulation methodology and experimental design. Then, three exam-type questions and an applied case.

### Simulation methodology: six stages
1. **1. Problem formulation** — questions, hypotheses and results to evaluate
2. **2. Design of the mathematical model**
3. **3. Computer program** — flowchart, input data and data generation
4. **4. Validation**
5. **5. Experimental design** — factors and responses
6. **6. Data analysis**
> Narration: The methodology has six stages: problem formulation, mathematical model design, computer program, validation, experimental design and data analysis.

### Problem formulation
- Includes: **questions** to answer, **hypotheses** to test and **results** to evaluate
- Examples: effect of a **discount rate** on prices and unemployment; effect of a **production rule** on costs
- You have to know which variables **can be modified** and their **ranges**
- The objective may be to **test several hypotheses**
> Narration: The problem formulation includes the questions to answer, the hypotheses to test, and the results to evaluate. For example, the effect of a discount rate on prices and unemployment, or of a production rule on costs. You have to know which variables can be modified and their ranges, and the objective may be to test several hypotheses.

### Model and program design
**Mathematical model**
- Relates **endogenous** variables (that we can **control or estimate**) with **exogenous** (**outside** control; random or trends)
- It should be **neither too simple nor too complex**
- You have to **estimate parameters and ranges**
**program**
- **Flowchart** of the logical sequence of events
- **Input data and initial conditions** (trial and error)
- **Data generation**: random process for the distribution of exogenous variables
> Narration: The mathematical model relates endogenous variables, which we can control or estimate, with exogenous variables, which are beyond our control and may be random. It must be neither too simple nor too complex, and parameters and ranges must be estimated. The program requires a flowchart of the logical sequence of events, input data and initial conditions, and data generation, with a random process for the distribution of exogenous variables.

### Model validation
**Two tests**
- **Historical data:** good comparison between simulated values and historical data
- **Projection accuracy:** accuracy of predictions versus the real system
**Criteria**
- Using **trial and error**
- A **predictive proposition** is defined: its **degree of truth** (probability) is known
- Define **meaningful timing criteria** to not attribute results to **random**
> Narration: There are two validation tests: with historical data, comparing the simulated values with the historical ones, and projection accuracy, which evaluates the predictions against the real system. Trial and error is used, with a predictive proposition, of which its degree of truth is known as probability. And meaningful time criteria are defined so that results are not attributed to chance.

### experimental design
| concept | Idea |
|---|---|
| **Factor** and **response** | The **factor** is the variable that is manipulated; the **response**, the one that is measured (e.g. utility) |
| Factor **controlled / observed** | Controlled: the researcher sets their levels; observed: only measured and recorded |
| **quantitative / qualitative** factor | Quantitative: numerical levels; qualitative: p. e.g. policy |
| **Stochastic convergence** | More observations, averages closer to those of the population; can be **slow** → **Monte Carlo** type techniques |
| **Excess factors** | Many combinations (e.g. 1,500): analyze **main effects** |
| **Reason** and **multiple answers** | **Optimize** the response or **investigate** relationships; multiple answers → treat as multiple experiments |
> Narration: In the experimental design, the factor is the variable that is manipulated and the response is the one that is measured. The factor can be controlled, if the researcher sets its levels, or observed, if it is only measured. It can be quantitative or qualitative. Stochastic convergence indicates that with more observations the averages approach those of the population, although it may be slow; Monte Carlo type techniques are used. With excess factors, the main effects are analyzed. The reason may be to optimize the response or investigate relationships, and with multiple responses they are treated as multiple experiments.

### Quiz: The variables that are beyond the control of the modeler and may be random are:
- a) Endogenous
- b) Exogenous
- c) control
- d) Controlled factors
**Correct: b** — Exogenous ones escape control; endogenous ones can be controlled or estimated.

### Quiz: In an experiment, the variable that is measured as an outcome (e.g. utility) is:
- a) Factor
- b) Answer
- c) Convergence
- d) Hypothesis
**Correct: b** — Answer: what is measured; factor: what is manipulated.

### Quiz: Comparing simulated values to historical data is a test of:
- a) Formulation
- b) Validation
- c) Programming
- d) Optimization
**Correct: b** — Validation with historical data.

### Case study
**Prompt:** A company simulates the effect of 4 inventory policies on its costs. (1) What is factor and what is response? (2) Is the “politics” factor quantitative or qualitative? (3) How do you validate the model? (4) Why repeat the runs? (5) If there are 1,500 combinations of factors, what do they do? ==Solve.==
**Solution:**
- (1) **Factor:** inventory policy; **answer:** the cost
- (2) **Qualitative** (a policy, not a number)
- (3) Comparing to **historical data** and **projection accuracy**
- (4) There are **random variables**: **stochastic convergence** requires more observations
- (5) A **less complex** analysis, with only **main effects**

### Exam summary
- **6 stages:** problem, model, program, validation, experimental design, analysis
- **Endogenous** (controllable) vs **exogenous** (not controllable)
- **Validation:** historical data and projection accuracy
- **Factor** (manipulates) and **response** (measures)
- **Stochastic convergence** and **Monte Carlo techniques**
> Narration: To take the exam. Six stages: problem, model, program, validation, experimental design and analysis. Endogenous, controllable, and exogenous, non-controllable variables. Validation with historical data and projection accuracy. The factor is manipulated and the response is measured. And stochastic convergence is accelerated with Monte Carlo techniques.

## 08 - Simulation with Sand
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 08 - Simulation with Sand.json` · Source: class slides

### Simulation with ==Sand==
*Process orientation · SIMAN · basic modules · example of a productive cell*
<sub>Systems Metrics, Modeling and Simulation · Topic 8</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic eight: simulation with Arena. Then, three exam-type questions and an applied case.

### What is Sand?
- Combines the **ease of use** of high-level simulations with the **flexibility** of simulation languages
- **process-oriented** tool: describes the experience of the **entity** as it flows through the system
- More natural than **event** orientation, which requires controlling everything
- Built on **SIMAN** (Simulation Modeling and Analysis): allows you to modify the **underlying code**
> Narration: Arena combines the ease of use of high-level simulators with the flexibility of simulation languages. It is a process-oriented tool: it describes the entity's experience as it flows through the system, which is more natural than event-oriented. It is built on SIMAN, which allows the underlying code to be modified.

### Construction of models in Sand
**Two types of modules**
- **Flowchart:** Connected shapes describing the **logic of the process**, with animation
- **Data:** model information, editable parameters in **spreadsheet**
**Project bar**
- **Basic Process:** basic modules
- **Reports:** simulation results
- **Navigate:** views and submodels
- Others: Advanced Process, Advanced Transfer, Blocks and Elements
> Narration: In Arena there are two types of modules: flowchart, connected forms that describe the logic of the process, and data, with model information, editable in a spreadsheet. The project bar has the Basic Process panel, with the basic modules; Reports, with the results; and Navigate, for views and submodels. There are other panels, such as Advanced Process, Advanced Transfer, and Blocks and Elements.

### Entities
- People or objects, **real or imaginary**, that are **produced or attended to**
- Its movement through the system **changes the state**
- They are **dynamic**: they are **created**, circulate and **come out**
- They have **attributes** (arrival time, priority, color...) that differentiate them
> Narration: Entities are people or objects, real or imaginary, that are being produced or attended to. Its movement through the system changes the state. They are dynamic: they are created, circulate and come out. And they have attributes, such as arrival time, priority or color, that differentiate them.

### Basic modules of the Basic Process panel
| Module | function |
|---|---|
| **Create** | **Starting Point**: Create features based on **time between arrivals** |
| **Process** | **Main Processing**; capture and release **resources**; assign process time |
| **Dispose** | **Endpoint**: deletes entities, recording statistics |
| **Assign** | Assigns values to **variables, attributes**, entity types |
| **Decide** | **Decisions** by condition or by **probability** |
| **Record** | **Collect statistics** (time between departures, costs...) |
> Narration: The basic modules: Create, the starting point, creates entities based on an interarrival time. Process, the main processing, captures and releases resources and allocates process time. Dispose, the endpoint, removes entities by logging statistics. Assign assigns values to variables and attributes. Decide makes decisions by condition or by probability. And Record collects statistics.

### Data modules and examples
**data modules**
- **Schedule:** resource or arrival calendars
- **Failure:** resource failures
- **Statistics:** additional statistics and output files
**Example: productive cell**
- Lathe **NORM(3,1)** → drill **TRIA(2;3;4,5)** with **operator** → grinding machine **NORM(3,5;1,5)** (minutes)
- Piece arrivals: **EXPO(3.5)** minutes
- Simular **50 horas**
> Narration: Data modules include Schedule, for resource or arrival calendars; Failure, for resource failures; and Statistics, for additional statistics and output files. In the example of the production cell: a lathe with a normal time of average three and deviation one, a drill with a triangular time of two, three and four point five, which needs an operator, and a grinding machine with a normal time of three point five and one point five. The pieces arrive every exponentially in three point five minutes, and are simulated for fifty hours.

### Quiz: Arena is a simulation tool oriented:
- a) To the event
- b) To the process
- c) Just to the code
- d) To the database
**Correct: b** — Process-oriented: describes the entity's experience in the system.

### Quiz: Which Arena module is the starting point for entities?
- a) Dispose
- b) Create
- c) Decide
- d) Record
**Correct: b** — Create creates entities and is the starting point.

### Quiz: To decide that 30% of the parts go to reprocessing, the module is used:
- a) Decide
- b) Assign
- c) Dispose
- d) Create
**Correct: a** — Decide: decisions by condition or probability.

### Case study
**Prompt:** They model a supermarket box in Sand. (1) Which module creates clients? (2) What does the collection with the cashier as a resource represent? (3) How to send 20% of customers to express checkout? (4) Which module terminates the client? (5) What is Record for? ==Solve.==
**Solution:**
- (1) **Create**, with an interarrival time (e.g. EXPO)
- (2) **Process**, capturing and releasing the **cashier resource**
- (3) **Decide**, by **probability** (20% / 80%)
- (4) **Dispose**: entity endpoint
- (5) **Record** compiles **statistics** (times, costs...)

### Exam summary
- **Sand:** oriented to the **process**; about **SIMAN**
- **flowchart** and **data** modules
- **Create → Process → Decide → Assign → Record → Dispose**
- **Entities** with **attributes**; **resources** in Process
- **Schedule, Failure, Statistics**
> Narration: To take the exam. Arena is process-oriented and based on SIMAN. It has flowchart and data modules. The typical flow: Create, Process, Decide, Assign, Record and Dispose. Entities have attributes, and resources are used in Process. And the data modules are Schedule, Failure and Statistics.

## 09 - Random patterns, random numbers and discrete simulation algorithms
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 09 - Random patterns, random numbers and discrete simulation algorithms.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==random== patterns and discrete simulation
*Distributions · pseudorandom numbers · inverse transform · discrete events*
<sub>Systems Metrics, Modeling and Simulation · Topic 9</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic nine: random patterns, random numbers and discrete event simulation algorithms. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Most used probability distributions
| Distribution | guy | Typical use |
|---|---|---|
| **Exponencial** | Continue | Time **between arrivals** or service; parameter **λ**; average **1/λ** |
| **Normal** | Continue | Process times, measurement errors; **mean μ** and **deviation σ** |
| **Binomial** | Discreet | **Number of successes** in **n** independent trials with probability **p** |
| **Poisson** | Discreet | **Number of arrivals** in an interval; parameter **λ** |
| **Geometric** | Discreet | **Number of trials until first success** |
> Narration: The exponential is continuous and models the time between arrivals or service; Its mean is one over lambda. The normal is continuous and models process times or errors, with mean and deviation. The binomial is discrete and counts successes in n independent trials. The Poisson is discrete and counts arrivals at an interval. And the geometric counts the trials until the first success.

### Identify patterns in random systems
- **Data** is collected from the real system (arrivals, service times)
- **A histogram** is plotted to see the shape
- A distribution is proposed** and its parameters are estimated
- It is verified with **goodness of fit tests** (e.g. chi-square, Kolmogorov-Smirnov)
- That setting feeds the model's **input data**
> Narration: To identify patterns in random systems, data is collected from the real system, a histogram is plotted to see the shape, a distribution is proposed and its parameters estimated, and verified with goodness-of-fit tests, such as chi square or Kolmogorov Smirnov. That fit feeds the input data to the model.

### Random numbers and inverse transformation
**Pseudorandom numbers**
- They are generated by a **deterministic algorithm**: they appear random but are **reproducible** (seed)
- **Linear congruential:** **X(n+1) = (a·X(n) + c) mod m**
- **u = X/m** are normalized in the interval **(0, 1)**
- They must be **uniform and independent**
**Random variables: inverse transform**
- **u ~ Uniform(0,1)** is generated and the **distribution function** is inverted
- **Exponential:** **x = −ln(1 − u) / λ**
- This is how, for example, the simulated **time between arrivals** is obtained
> Narration: Pseudorandom numbers are generated by a deterministic algorithm; They seem random but are reproducible with a seed. The linear congruential method is X of n plus one equals a times X of n plus c, modulo m. They are normalized by dividing by m to obtain u between zero and one, and must be uniform and independent. To generate random variables, the inverse transform is used: u is generated uniform between zero and one and the distribution function is inverted. In the exponential, x is minus natural logarithm of one minus u, between lambda.

### Discrete event simulation
1. **1. Initialize** — clock at 0, initial state and first events in the list
2. **2. Take the next event** — from the list of events (the one with the shortest time)
3. **3. Advance the clock** — directly at the time of that event
4. **4. Run and update** — change status and schedule new events
5. **5. Repeat** — until the end of the simulation and report statistics
> Narration: In discrete event simulation: one, the clock is initialized to zero, the initial state and the first events in the list. Two, the next event on the list, the one with the shortest time, is taken. Three, the clock is advanced directly to the time of that event. Four, the event is executed, the state is updated, and new events are scheduled. And five, it is repeated until the end of the simulation and statistics are reported.

### Simulation languages
**Event-oriented**
- The modeler **describes each event** (arrival, end of service) and how the state changes
- **Full control**, but more work
**Process oriented**
- Describes the **experience of the entity** as it flows through the system
- More **natural** and faster; example: **Sand**
*General features: **simulation clock**, **event list**, **random number generation**, **statistics** collection.*
> Narration: Event-oriented languages require describing each event, such as an arrival or end of service, and how the state changes: they give full control but more work. Process-oriented describes the entity's experience as it flows through the system; They are more natural and faster, like Sand. They all have simulation clock, event list, random number generation and statistical collection.

### Quiz: The distribution that counts the trials until the first success is:
- a) Binomial
- b) Poisson
- c) geometric
- d) Normal
**Correct: c** — Geometric: number of trials until the first success.

### Quiz: The formula X(n+1) = (a·X(n) + c) mod m corresponds to the generator:
- a) De Poisson
- b) linear congruential
- c) From the inverse transformation
- d) Normal
**Correct: b** — Linear congruent: pseudorandom number generator.

### Quiz: In discrete event simulation, the clock ticks:
- a) one second at a time
- b) Directly at the time of the next event
- c) only in the end
- d) Randomly
**Correct: b** — The clock jumps to the time of the next event in the list.

### Case study
**Prompt:** They simulate arrivals at a box with λ = 0.5 per minute (exponential). (1) What distribution models the interarrival time and what is its mean? (2) With u = 0.63, calculate the interarrival time (ln(0.37) ≈ −1). (3) How do you check that the current data fits? (4) How does the model clock advance? ==Solve.==
**Solution:**
- (1) **Exponential**; average **1/λ = 2 minutes**
- (2) **x = −ln(1 − 0.63)/0.5 = −(−1)/0.5 = 2 minutes**
- (3) **Histogram** and **goodness of fit test** (chi-square or K-S)
- (4) **Jump to next event** in the event list

### Exam summary
- **Exponential, normal** (continuous); **binomial, Poisson, geometric** (discrete)
- **Fit:** histogram + goodness-of-fit tests
- **Pseudorandom:** linear congruent; **inverse transform**: x = −ln(1−u)/λ
- **Discrete events:** clock, event list, jumps to next event
- Languages by **events** or by **processes** (Arena)
> Narration: To take the exam. Exponential and normal are continuous; binomial, Poisson and geometry are discrete. The adjustment is done with histogram and goodness-of-fit tests. Pseudorandom with the linear congruent method and variables with the inverse transform. In discrete events, the clock jumps to the next event in the list. And languages can be event-based or process-based, like Arena.

## 10 - Econometrics and econometric models
*Spec:* `specs/Systems Metrics, Modeling and Simulation - 10 - Econometrics and econometric models.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Econometrics== and econometric models
*Linear regression · least squares · R² · forecast*
<sub>Systems Metrics, Modeling and Simulation · Topic 10</sub>
> Narration: Review of metrics, modeling and simulation of systems. Topic ten: econometrics and econometric models. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### What is econometrics?
- Combine **economics, mathematics and statistics** to **estimate relationships** between variables
- Apply **mathematical models** to real data
- Used to **forecast** and **evaluate policies**
- It is related to **simulation**: both use models to answer questions
> Narration: Econometrics combines economics, mathematics and statistics to estimate relationships between variables. It applies mathematical models to real data, and is used to forecast and evaluate policies. It is related to simulation, because both use models to answer questions.

### Simple linear regression model
- model: `Y = β0 + β1·X + ε` — Y: dependent variable · X: independent · ε: error
- Interpretation: `β1 = expected change in Y per unit of X`
- Least squares estimate: `minimizar Σ (Yi − β0 − β1·Xi)²`
- Goodness of fit: `R² = proportion of Y variation explained by X (0 to 1)`
> Narration: The simple linear regression model is Y equals beta zero plus beta one times X plus one epsilon error. Y is the dependent variable, X is the independent variable and epsilon is the error. Beta one is the expected change in Y for each unit of X. It is estimated by least squares, minimizing the sum of the squared errors. Y R square indicates the proportion of the variation in Y explained by X, between zero and one.

### Variables and assumptions
**Variables**
- **Dependent (Y):** the one that is **explained or predicted**
- **Independent (X):** the one that **explains**
- In multiple regression there are **several X**
**Classic assumptions**
- **Linearity** of the relationship
- Errors with **zero mean** and **constant variance**
- **Independent** and normal errors
- **No strong multicollinearity** between the Xs
> Narration: The dependent variable is the one that is explained or predicted, and the independent variable is the one that explains. In multiple regression there are several independent variables. The classic assumptions are: linearity of the relationship, errors with zero mean and constant variance, independent and normal errors, and no strong multicollinearity between the independent variables.

### Example: sales and advertising
- Estimated model: `Ventas = 20 + 3·Publicidad  (miles de Q)`
- Interpretation of β1 = 3: `each Q1,000 more in advertising → +Q3,000 in sales`
- Forecast with Advertising = 10: `Ventas = 20 + 3·10 = 50  (miles de Q)`
- Si R² = 0,85: `advertising explains 85 % of sales variation`
> Narration: An example: sales equal to twenty plus three for advertising, in thousands of quetzales. Beta one is three: every thousand more quetzales in advertising increases sales by three thousand. With advertising of ten, the sales forecast is twenty plus thirty, fifty thousand. And if R squared is zero point eighty-five, advertising explains eighty-five percent of the variation in sales.

### Quiz: At Y = β0 + β1X + ε, the variable Y is:
- a) Independent
- b) Dependent
- c) Mistake
- d) constant
**Correct: b** — Y is the dependent variable; X, the independent.

### Quiz: The most used method to estimate the coefficients of a linear regression is:
- a) least squares
- b) Inverse transformation
- c) linear congruential
- d) Histogram
**Correct: a** — Least squares: minimizes the sum of squared errors.

### Quiz: An R² of 0.90 means that:
- a) The model is 90% wrong.
- b) X explains 90% of the variation in Y
- c) The error is 0.90
- d) β1 is worth 0.90
**Correct: b** — R² is the proportion of the variation in Y explained by the model.

### Case study
**Prompt:** A store estimates: Sales = 40 + 2 Visits (sales in thousands of Q, visits in hundreds). (1) What is the dependent variable? (2) Interpret β1 = 2. (3) Predict with 15 hundreds of views. (4) With R² = 0.60, what do you conclude? (5) How is it related to simulation? ==Solve.==
**Solution:**
- (1) **Sales** (dependent); **visits** are independent
- (2) Every **100 more visits** → **+Q2,000** in sales
- (3) **40 + 2·15 = 70** → Q70.000
- (4) Visits explain **60%** of the variation; 40% depends on **other factors**
- (5) The estimated model can be **input to a simulation** to evaluate scenarios

### Exam summary
- **Econometrics:** economics + mathematics + statistics
- **Y = β0 + β1X + ε** (dependent and independent)
- **Least squares** estimates the coefficients
- **R²:** proportion of variation explained
- Used to **forecast** and **evaluate policies**
> Narration: To take the exam. Econometrics combines economics, mathematics and statistics. The model is Y equal to beta zero plus beta one X plus error, with dependent and independent variable. Least squares estimates the coefficients. R squared is the proportion of variation explained. And it serves to forecast and evaluate policies.

