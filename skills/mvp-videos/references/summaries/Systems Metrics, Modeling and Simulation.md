<!-- hash: 33378f13b750 -->
# Metrics, Modeling and System Simulation — summary

## 01 - Systems: entities, attributes and state
**Key concepts**
- Simulation as a methodology (building a computer model that is refined) and as a technique (correspondence between real system ↔ model; experimenting on a dynamic model). It serves to decide, to evaluate performance before building and to estimate the impact of changes.
- System (Puleo): entities with attributes, relationships among them, in an environment, according to an objective; inputs, processes, outputs. Systemic approach: holistic, not reductionist.
- Entity: object of interest (concrete or abstract). Attribute: property (structural or functional). Relationship: internal/external, reciprocal/unidirectional, input/output network. State: entities and attributes at an instant.
- What matters is the dynamics: state changes over time caused by events.
- Bank: customer (transaction type, arrival time), teller (busy/free, speed), queue (number waiting); events: arrival and end of service.

**Rules applicable to a software product**
- Model the domain by identifying entities, their attributes and relationships before designing data.
- Explicitly define the system state and the events that change it.
- Evaluate the performance of changes in a model or test environment, not directly in production.

**Suggested artifacts**
- Entity → attributes table; description of a state and list of events that change it.

## 02 - Modeling and construction of the conceptual model
**Key concepts**
- Conceptual model: logical, approximate and simplified representation; it is then translated into an executable model; it is reviewed and refined.
- 5 steps: entities and attributes → rules → logical interactions → verification (rules valid with respect to the real system) → randomness.
- Hidden variables (e.g. different inflow or load between experimental periods) make results non-comparable.
- Do not experiment on the real system if: it does not exist, high cost, harm or discomfort, unfeasible time, danger, inaccessible or out-of-range variables.
- Examples: workshop (groups of machines, 3 types of parts, sequences, queue if no machine is free, random times); pizzeria (order, oven, queue; first free oven).

**Rules applicable to a software product**
- When comparing two strategies (e.g. A/B), run them in the same period and with the same load to avoid hidden variables.
- Verify that the implemented rules represent real behavior before using the model to decide.
- Explicitly represent randomness (variable times) in capacity models.

**Suggested artifacts**
- Conceptual model with entities, attributes and rules; table of reasons not to experiment on the real system.

## 03 - Types of models
**Key concepts**
- Models: mental (experience, intuition), verbal (words, manual), physical (to scale, mock-up), mathematical (analytical or by simulation). Purpose of simulation: to test or answer a hypothesis.
- Deterministic (all inputs known; appointments with fixed times) vs stochastic (some random input; parking) → multiple experiments and statistics.
- Static (an instant or without time) vs dynamic (evolves over time; the typical case in simulation).

**Rules applicable to a software product**
- In stochastic models (e.g. load tests with random arrivals), run several replications and report statistics, not a single run.
- State the hypothesis to be answered before building a simulation.

**Suggested artifacts**
- Model classification table; classification of a case (stochastic/dynamic).

## 04 - Simulation: concept, advantages and steps of a study
**Key concepts**
- Simulation: a logical-mathematical development that imitates a real process over time; it generates an artificial history; two basic steps: model development (validated) and experimentation.
- Advantages: quickly modifiable, cheaper than changing the real system, easy to understand, complex systems, sometimes the only means. Disadvantages: costly and slow to develop/validate, many runs, hard to accept, not always optimal, false sense of security.
- 12 steps: problem definition; planning (resources); system definition; conceptual formulation (components, variables, interactions); preliminary experiment design (inputs/outputs); input data; translation into a simulation language; verification and validation; final experimental design (replications); experimentation; analysis and interpretation; implementation and documentation.

**Rules applicable to a software product**
- Verify and validate every model or simulation before experimenting with it.
- Document the model and its results when closing the study.
- Do not treat a simulation as a guarantee: contrast it with real data (false sense of security).

**Suggested artifacts**
- Simulation study plan with the 12 steps; advantages/disadvantages table.

## 05 - Queueing theory I: Poisson and exponential arrivals
**Key concepts**
- Queueing system: arrivals at a service unit, wait if the server is busy; queueing network (nodes = groups of machines, arcs = itineraries). Elements: source population (finite/infinite), arrival process (deterministic or random), queue, server.
- Poisson (discrete): number of arrivals in T, P(n) = e^(−λT)(λT)^n / n!. Exponential (continuous): time between arrivals, mean 1/λ.
- Workshop: 50 jobs in 8 h → λ = 6,25/h; 1/λ = 0,16 h ≈ 9,6 min. Ticket window 12/h → 5 min.

**Rules applicable to a software product**
- Measure the system arrival rate λ (requests per unit time) and derive the mean time between arrivals 1/λ.
- Model random user/request arrivals as Poisson with exponential interarrival times, unless the data indicate otherwise.

**Suggested artifacts**
- Calculation of λ and 1/λ; calculation of P(n) with Poisson.

## 06 - Queueing theory II: Kendall notation and M-M-1
**Key concepts**
- Kendall A/B/s/K/N/D: arrivals, service (M Markovian, D deterministic, G general), servers, capacity, population, discipline (FIFO, LIFO, priority). M/M/1: Poisson, exponential, 1 server, infinite K and N, FIFO.
- ρ = λ/μ (M/M/s: λ/(sμ)); stable if ρ < 1; if ρ ≥ 1 the queue grows without bound.
- M/M/1: L = ρ/(1 − ρ); Lq = ρ²/(1 − ρ); W = 1/(μ − λ); Wq = ρ/(μ − λ); Little: L = λW, Lq = λWq.
- Teller: λ = 7,5/h, μ = 12/h, ρ = 0,625, Lq ≈ 1,04, Wq ≈ 8,3 min, P(n ≥ 2) = ρ² ≈ 0,39. Ticket window: λ = 10, μ = 15 → ρ ≈ 0,67, L = 2, W = 12 min; λ = 15 → ρ = 1 unstable.

**Rules applicable to a software product**
- Size servers/workers so that utilization ρ = λ/(s·μ) is < 1 with the expected peak load; alert as it approaches 1.
- Estimate wait times with W = 1/(μ − λ) and Wq = ρ/(μ − λ) and compare them with the latency target.
- Declare the job queue discipline (FIFO, LIFO or priority) explicitly.
- Use Little's law (L = λW) to verify the consistency of observed queue metrics.

**Suggested artifacts**
- Kendall notation of the system; calculation of ρ, L, Lq, W, Wq; instability test with ρ ≥ 1.

## 07 - Simulation methodology and experimental design
**Key concepts**
- 6 stages: formulation (questions, hypotheses, results; modifiable variables and ranges), mathematical model, program (flowchart, input data and initial conditions, data generation), validation, experimental design, analysis.
- Endogenous variables (controllable or estimable) vs exogenous (out of control, random or trends); model neither too simple nor too complex.
- Validation: historical data and projection accuracy; trial and error; predictive proposition with a degree of truth; significant time criteria so as not to attribute to chance.
- Experimental design: factor (manipulated) and response (measured); controlled/observed; quantitative/qualitative; stochastic convergence (can be slow → Monte Carlo); too many factors (e.g. 1.500 combinations) → main effects; multiple responses → several experiments.

**Rules applicable to a software product**
- In every experiment (e.g. performance or product), define factor, levels and a measurable response before running it.
- Validate forecasting models against historical data and measure projection accuracy.
- Define a minimum significant experiment duration so as not to attribute results to chance.
- With many factor combinations, analyze only main effects.

**Suggested artifacts**
- Factor/levels/response table; program flowchart; simulated vs historical comparison.

## 08 - Simulation with Arena
**Key concepts**
- Arena: process-oriented (entity experience), on SIMAN; flowchart and data modules (spreadsheet). Panels: Basic Process, Reports, Navigate, Advanced Process, Advanced Transfer, Blocks and Elements.
- Dynamic entities (created, circulate, exit) with attributes (arrival time, priority, color).
- Modules: Create (interarrival time), Process (seize/release resources), Dispose (end, statistics), Assign, Decide (condition or probability), Record. Data: Schedule, Failure, Statistics.
- Production cell: lathe NORM(3,1), drill TRIA(2;3;4,5) with operator, grinder NORM(3,5;1,5) min; arrivals EXPO(3,5) min; 50 hours.

**Rules applicable to a software product**
- If a flow is simulated, model it as Create → Process (with resources) → Decide → Dispose, with explicit distributions per stage.
- Record statistics on exit for each entity (time in system, costs).

**Suggested artifacts**
- Arena module flowchart; distribution table per station.

## 09 - Random patterns, random numbers and discrete simulation algorithms (source: general knowledge)
**Key concepts**
- Distributions: exponential (continuous, mean 1/λ), normal (μ, σ), binomial (successes in n trials, p), Poisson (arrivals in an interval), geometric (trials until the first success).
- Identify patterns: collect data → histogram → propose a distribution and estimate parameters → goodness of fit (chi-square, Kolmogorov-Smirnov) → input data.
- Pseudorandom: deterministic and reproducible with a seed; linear congruential X(n+1) = (a·X(n) + c) mod m; u = X/m ∈ (0, 1); uniform and independent.
- Inverse transform: exponential x = −ln(1 − u)/λ (λ = 0,5, u = 0,63 → 2 min).
- Discrete events: initialize (clock 0, state, events) → take the event with the smallest time → advance the clock to that time → execute and schedule new events → repeat and report.
- Event-oriented languages (total control, more work) vs process-oriented (Arena); common elements: clock, event list, random numbers, statistics.

**Rules applicable to a software product**
- Fix and record the seed of every pseudorandom generator used in simulations or tests so that they are reproducible.
- Fit the input distribution to real data with a histogram and a goodness-of-fit test (chi-square or K-S) before using it.
- In discrete-event simulators, use an event list ordered by time and advance the clock to the next event, not in fixed steps.

**Suggested artifacts**
- Histogram with goodness-of-fit test; inverse-transform calculation; flowchart of the discrete-event algorithm.

## 10 - Econometrics and econometric models (source: general knowledge)
**Key concepts**
- Econometrics: economics + mathematics + statistics to estimate relationships; forecast and evaluate policies; related to simulation.
- Y = β0 + β1X + ε; β1 = expected change in Y per unit of X; least squares minimizes Σ(Yi − β0 − β1Xi)²; R² ∈ [0, 1] = proportion of explained variation.
- Assumptions: linearity; errors with zero mean, constant variance, independent and normal; no strong multicollinearity.
- Examples: Sales = 20 + 3·Advertising → with 10, 50 thousand; R² = 0,85. Sales = 40 + 2·Visits → with 15, Q70.000; R² = 0,60 → 40 % from other factors. The estimated model can be an input to a simulation.

**Rules applicable to a software product**
- Report R² alongside every regression-based forecast and state the unexplained proportion.
- Check the classical assumptions (linearity, errors, multicollinearity) before using the regression to decide.

**Suggested artifacts**
- Estimated model with interpretation of β1, forecast and R².

## Application to the MVP
1. Size the backend capacity with queueing theory: measure λ and μ and require ρ = λ/(s·μ) < 1 at peak, with an alert before reaching 1 (video 06).
2. Estimate job queue latency with W and Wq of M/M/1 and validate with Little's law on observed metrics (video 06).
3. Design load tests with Poisson/exponential arrivals, several replications and statistics, not a single run (videos 03, 05).
4. In A/B or performance experiments, compare variants in the same period and load to avoid hidden variables; define factor, response and minimum duration (videos 02, 07).
5. Model the domain with entities, attributes, state and events that change it before data design (videos 01, 02).
6. Fix and record random generator seeds in simulations and tests (video 09).
7. Fit input distributions to real data with goodness of fit (chi-square or K-S) before using them (video 09).
8. Verify and validate any model or forecast against historical data before deciding with it, and document it (videos 04, 07, 10).
