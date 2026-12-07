# Real-Time Computer Systems

Videos: 9. Name in the specs: Real-Time Computer Systems.

## 01 - What is a real-time system
*Spec:* `specs/Real-Time Computer Systems - 01 - What is a real-time system.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### What is a ==real-time== system?
*Deadline · hard, firm and soft · determinism · RTOS*
<sub>Real-Time Computer Systems · Topic 1</sub>
> Narration: Review of computer systems in real time. Topic one: what is a real-time system. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Definition
- The **correction** depends on the **logical result** and the **instant** in which it occurs
- Each task has a **deadline** or **deadline**
- A **correct but late** answer is a **incorrect** answer
- **Predictability** matters, not just speed
> Narration: A real-time system is one where the correction depends not only on the logical result, but also on the instant at which it occurs. Each task has a deadline, or deadline. A correct but late answer is a wrong answer. That's why predictability matters, not just speed.

### Hard, firm and soft
| guy | If you miss the deadline | Example |
|---|---|---|
| **Hard** (duro) | **Catastrophic failure** | Airbag, pacemaker, ABS brakes |
| **Firm** (firme) | The result is **no longer useful**, without serious damage | An expired sensor reading |
| **Soft** (blando) | **Degrades quality**, still useful | Video streaming, gaming |

*Note:* The more serious the consequence, the stricter the real time rate
> Narration: There are three types. In hard real time, missing the deadline causes a catastrophic failure: an airbag, a pacemaker, the ABS brakes. On firm, firm, the late result is no longer useful, but it does not cause serious damage, such as an expired sensor reading. And in soft, missing the deadline only degrades the quality, as in video streaming.

### Real time vs general purpose
**real time system**
- Prioriza **determinismo**
- Measures the **worst case**
- It is usually **embedded**
- Use an **RTOS**
**General Purpose OS**
- Prioritize **average performance** and comfort
- Times **not guaranteed**
- Runs on PC and servers
- Examples: Windows, desktop Linux
> Narration: A real-time system prioritizes determinism and measures the worst case. It is usually embedded and uses a real-time operating system, or R T O S. A general-purpose operating system prioritizes average performance and convenience, and does not guarantee timing. It runs on computers and servers, such as Windows or Linux desktop.

### Basic components of an RTOS
**Kernel → planner → Interruptions → Synchronization → Memory**
- **Kernel**: RTOS core
- **planner**: Decide what task you run
- **Interruptions**: They respond to events
- **Synchronization**: Traffic lights, queues
- **Memory**: Controlled allocation
*RTOS simplifies design: software is divided into tasks with clear deadlines*
> Narration: The basic components of an RTOS are: the kernel, which is the core; the planner, who decides which task runs; interrupt handling, which responds to events; synchronization and communication services, such as traffic lights and queues; and memory management. The RTOS simplifies design because the software is divided into tasks with clear deadlines.

### course project
- **Interactive game** with hardware, e.g. **Arduino**
- Operates **autonomously**, without user during execution
- **Monitors** the environment and detects **random events**
- Respond within **established response times**
> Narration: The course project is an interactive game with hardware, for example Arduino. It operates autonomously, monitors the environment, detects random events, and responds within set response times.

### Quiz: In a real-time system, a correct answer that arrives after the deadline is:
- a) Always acceptable
- b) Incorrect from the system's point of view
- c) Faster than average
- d) Typical of a desktop OS
**Correct: b** — The correction includes meeting the deadline.

### Quiz: What is an example of hard real time?
- a) video streaming
- b) music player
- c) airbag system
- d) web browser
**Correct: c** — A late-arriving airbag causes a catastrophic failure.

### Quiz: The most important thing in a real-time system is:
- a) The average performance
- b) Determinism and predictability
- c) Memory size
- d) The graphical interface
**Correct: b** — It is designed for the worst case, in a predictable way.

### Case study
**Prompt:** Classify each system as hard, firm or soft and justify: (1) ABS brake control, (2) video call with occasional loss of frames, (3) temperature reading that has already expired and is discarded. (4) Why isn't a desktop OS good for (1)? ==Solve.==
**Solution:**
- (1) **Hard**: a delay can cause an **accident**
- (2) **Soft**: losing frames only **degrades quality**
- (3) **Firm**: the expired data is **no longer useful**, without serious damage
- (4) Does not **guarantee times**: prioritize the **average**, not the **worst case**

### Exam summary
- **Real time:** correction = result **correct + on time**
- **Hard / firm / soft** depending on the severity of missing the deadline
- Prioritize **determinism**, not average speed
- **RTOS:** kernel, scheduler, interrupts, synchronization, memory
> Narration: To take the exam. In real time the correction is a correct and timely result. It is classified as hard, firm and soft depending on the severity of missing the deadline. Prioritize determinism, not average speed. And an RTOS has kernel, scheduler, interrupts, synchronization and memory.

## 02 - High quality software, modeling, time and timing
*Spec:* `specs/Real-Time Computer Systems - 02 - High quality software, modeling, time and timing.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### High quality software, ==time== and timing
*Tasks · modeling · period · deadline · jitter*
<sub>Real-Time Computer Systems · Topic 2</sub>
> Narration: Review of computer systems in real time. Topic two: high quality software, modeling, time and timing. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### How an RTOS improves software quality
- Divide the system into **independent concurrent tasks**
- Each task has **single responsibility**
- The design is **modular** and easier to **test**
- Functions are added **without breaking** existing ones
> Narration: An RTOS improves software quality because it divides the system into concurrent and independent tasks. Each task has only one responsibility. The design is modular and easier to test, and features are added without breaking existing ones.

### modeling software
**Tasks → States → Events → Flows**
- **Tasks**: What jobs exist
- **States**: Ready, running, blocked
- **Events**: What triggers them?
- **Flows**: How they communicate
*It is modeled with task, state and event flow diagrams.*
> Narration: To model the software, the tasks, their states, the events that trigger them and the communication flows between them are identified. Task, state and event flow diagrams are used.

### Time vs timing
**time**
- **Time
- **Clocks** and **timers**
- Answer: **what time** or how long did it take?
**Timing**
- **Restricciones** temporales
- **Period**, **deadline**, **jitter**, **latency**
- Answer: **is it fulfilled** on time?
> Narration: Time is measuring time: clocks and timers. Answer what time it is or how much time passed. Timing are the temporal restrictions: period, deadline, jitter and latency. Respond if the system delivers on time.

### Parameters of a task
| symbol | Yam | Meaning |
|---|---|---|
| **T** | Period | How often is the task **activated** |
| **C** | Execution time | How much **CPU** do you need (worst case) |
| **D** | deadline | **maximum** deadline to finish |
| **R** | Response time | From activation to **completion** |

*Note:* Condition to meet: R ≤ D
> Narration: Parameters of a task. T is the period: how often it is activated. C is the worst case execution time. D is the deadline, the maximum period to finish. And R is the response time, from activation to completion. The task completes if R is less than or equal to D.

### Jitter and utilization
- Compliance with the deadline: `R ≤ D`
- Using a task: `U = C / T` — Fraction of CPU consumed
- Jitter: `variation of the start or response instant between activations` — Ideally close to zero
> Narration: The fulfillment condition is R less than or equal to D. The utilization of a task is C divided by T, the fraction of the processor it consumes. And jitter is the variation in the start or response instant between one activation and another. Ideally it is close to zero.

### Quiz: What does the term “timing” describe in real time?
- a) System clock time
- b) Temporary restrictions such as period and deadline
- c) Memory size
- d) bus speed
**Correct: b** — Timing = temporal restrictions; time = measure time.

### Quiz: A task meets its deadline when:
- a) C > T
- b) R > D
- c) D = 0
- d) R ≤ D
**Correct: d** — The response time must not exceed the deadline.

### Quiz: The jitter is:
- a) The variation of the execution time between activations
- b) The task period
- c) Worst case execution time
- d) The maximum term
**Correct: a** — Measures how much the time of execution or response varies.

### Case study
**Prompt:** A task has T = 50 ms, C = 10 ms, and D = 40 ms. Measured in the worst case, R = 35 ms. (1) What is its use? (2) Does it meet its deadline? (3) If R goes up to 45 ms, what happens? (4) What is the advantage of dividing the system into tasks? ==Solve.==
**Solution:**
- (1) **U = C/T = 10/50 = 0.2** → uses **20%** of the CPU
- (2) **Yes**: R = 35 ≤ D = 40
- (3) **Does not comply**: 45 > 40, deadline is **missed**
- (4) **modular** design, easier to **test** and expand

### Exam summary
- **RTOS:** concurrent and independent tasks → modular software
- Modeling: **tasks, states, events and flows**
- **Time** measures time; **timing** are the restrictions
- **T, C, D, R**; meets if **R ≤ D**; **U = C/T**
> Narration: To take the exam. An RTOS divides the system into concurrent and independent tasks, giving modular software. It is modeled with tasks, states, events and flows. Time measures time; timing are the restrictions. And remember T, C, D, and R: the task completes if R is less than or equal to D, and the utilization is C over T.

## 03 - Multiple jobs and interruptions
*Spec:* `specs/Real-Time Computer Systems - 03 - Multiple jobs and interruptions.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Multiple jobs and ==interruptions==
*Concurrency · ISR · latency · polling*
<sub>Real-Time Computer Systems · Topic 3</sub>
> Narration: Review of computer systems in real time. Topic three: multiple jobs and interruptions. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Types of work
| guy | Description | Example |
|---|---|---|
| **Simple** | Single task in **loop** | Flash an LED |
| **Multiple** | **Various tasks** with different deadlines | Read sensor and display on screen |
| **Complejo** | Tasks that **depend** on each other and share resources | Control of a robot |

*Note:* More tasks with their own deadlines → concurrency is needed
> Narration: A simple job is a single task in a loop, such as flashing an LED. A multiple job has several tasks with different deadlines, such as reading a sensor and displaying the value on the screen. And a complex job has tasks that depend on each other and share resources, such as controlling a robot. More tasks with their own deadlines require concurrency.

### What is an interruption?
- A **hardware signal** that **stops** what the CPU is doing
- The CPU executes a **service routine**, the **ISR**
- The **interrupt vector** stores the **address** of each ISR
- Each interrupt has a **priority**
> Narration: An interrupt is a hardware signal that stops what the processor is doing. The processor then executes a service routine, the I S R. The interrupt vector stores the address of each I S R, and each interrupt has a priority.

### What happens when an interruption comes
**Event → Save context → ISR → Restores → Continue**
- **Event**: The signal arrives
- **Save context**: Records and PC
- **ISR**: Attend the event
- **Restores**: Recover the context
- **Continue**: Follow the task
*Golden rule: ISR should be short and defer long work to a task*
> Narration: When an interrupt arrives: the signal is received, the context is saved, the I S R is executed, the context is restored, and the task continues. The golden rule is to keep the I S R short and defer long work to a task.

### Interrupt latency
- Interrupt latency: `time between the event and the first ISR instruction` — Includes time with interruptions disabled
- Effect on response: `R = latencia + ISR + tarea diferida`
- To reduce it: `short ISR · brief critical sections · well-assigned priorities`
> Narration: Interrupt latency is the time between the event and the first instruction of the I S R. It includes the time with interrupts disabled. It affects the total response: latency, plus the I S R, plus the delayed task. It is reduced with short I S Rs, short critical sections, and well-assigned priorities.

### Polling vs interruptions
**Polling**
- The CPU **asks** over and over again
- **Simple** to program
- **Desperdicia** CPU
- **slow** response if there are many devices
**Interruptions**
- The device **notify** when there is an event
- **Quick response**
- Free CPU for other tasks
- More **complex**: context, priorities
> Narration: In polling, the processor asks again and again. It is simple to program, but wastes processor and responds slowly if there are many devices. With interruptions, the device notifies when there is an event. The response is fast and the processor is free, but it is more complex, due to the context and priorities.

### Quiz: What should a good ISR do?
- a) Run all long processing
- b) Be short and defer work to a task
- c) Always disable interruptions
- d) Wait with a loop
**Correct: b** — Short ISR: attend to what is urgent and leave the rest to a task.

### Quiz: Interrupt latency is the time between:
- a) Two consecutive interruptions
- b) The beginning and end of the ISR
- c) The event and the first instruction of the ISR
- d) Rebooting and booting the CPU
**Correct: c** — Measures how long it takes for event attention to begin.

### Quiz: A disadvantage of polling is that:
- a) Wastes CPU time
- b) Need interrupt vector
- c) Does not work with sensors
- d) Requires hardware priorities
**Correct: a** — The CPU polls constantly even if there are no events.

### Case study
**Prompt:** A system receives a pulse from a sensor every 10 ms. The interrupt latency is 20 µs, the ISR lasts 30 µs, and the deferred task lasts 2 ms. (1) What is the total answer? (2) Does it meet a deadline of 5 ms? (3) What to do if the ISR processed 4 ms of calculation? (4) Polling or interruptions? ==Solve.==
**Solution:**
- (1) **20 µs + 30 µs + 2 ms = 2.05 ms**
- (2) **Yes**: 2.05 ms ≤ 5 ms
- (3) **Move the calculation** to a task; ISR falls short
- (4) **Interrupts**: fast response and free CPU

### Exam summary
- **simple, multiple, complex** work: more tasks → **concurrency**
- **Interrupt** → ISR via **vector**, with priority
- **Short ISR**; long work, a **task**
- **Latency** = event → first ISR instruction
- **Polling** wastes CPU; **interruptions** respond quickly
> Narration: To take the exam. Jobs can be simple, multiple or complex, and more tasks require concurrency. An interrupt executes an I S R through the vector, with priority. The I S R should be short and defer long work to a task. The latency goes from the event to the first instruction of the I S R. And polling wastes processor, while interrupts respond quickly.

## 04 - Planning- cyclical executive, cooperative, Round-Robin and priorities
*Spec:* `specs/Real-Time Computer Systems - 04 - Planning- cyclical executive, cooperative, Round-Robin and priorities.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Planning==: cyclical, Round-Robin and priorities
*Cyclical executive · cooperative · quantum · Rate Monotonic · EDF*
<sub>Real-Time Computer Systems · Topic 4</sub>
> Narration: Review of computer systems in real time. Topic four: planning. Cyclical executive, cooperative, Round-Robin and priorities. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### cyclic executive
- A **fixed loop** that executes tasks in **predefined order**
- **Major cycle:** the complete repeating pattern
- **Minor cycles:** the time slots within the major cycle
- Very **predictable** and simple, but **not very flexible**
> Narration: The cyclic executive is a fixed loop that executes tasks in a predefined order. The major cycle is the complete repeating pattern, and the minor cycles are the time slots within it. It is very predictable and simple, but not very flexible.

### Cooperative planning
**How it works**
- It is **non-appropriative**
- The task **voluntarily gives up the CPU**
- Context switching **only at defined points**
- Fewer **data sharing** issues
**risk**
- A task that **does not yield** blocks everyone
- **Response time** depends on the longest task
- Bad for **strict deadlines**
> Narration: In cooperative scheduling, which is non-preemptive, the task is handed over to the processor voluntarily. Context switching occurs only at defined points, which reduces problems with shared data. The risk is that a non-yielding task blocks all of them, and the response time depends on the longest task. It's bad for strict deadlines.

### Round-Robin with fixed quantum
1. **1. Ready task queue** — They are served in order
2. **2. Run a quantum** — Fixed time, for example 10 ms
3. **3. If it doesn't end** — Goes to the end of the queue
4. **4. Next task** — The cycle repeats
> Narration: Round-Robin with fixed quantum. One: Ready tasks are in a queue and are served in order. Two: each one executes for a quantum, a fixed time. Three: if it doesn't finish, it goes to the back of the queue. Four: pass the next task and repeat. It is equitable, but it does not respect emergencies.

### Planning by priorities
| Algorithm | ruler | Condition |
|---|---|---|
| **Prioridad fija** | Priority **does not change** during execution | Simple and predictable |
| **Rate Monotonic (RM)** | **Shorter period** = higher priority | U ≤ n(2^(1/n) − 1) |
| **EDF** | The **closest deadline** wins (dynamic) | U ≤ 1 |

*Note:* U = ΣCi/Ti. For large n, the RM limit tends to 69%
> Narration: In fixed priority, the priority does not change during execution. In Rate Monotonic, the shorter the period, the higher the priority, and it is schedulable if the utilization is less than or equal to n times two to the power of one over n minus one. In E D F, the closest deadline wins, it is dynamic and is schedulable if the utilization is less than or equal to one. Utilization is the sum of C over T of each task. For large n, the Rate Monotonic limit tends to be sixty-nine percent.

### Quiz: In cooperative planning, task switching occurs when:
- a) The clock forces it
- b) The task gives up the CPU voluntarily
- c) A higher priority task arrives
- d) The quantum is exhausted
**Correct: b** — It is non-appropriative: the task decides when to give in.

### Quiz: In Rate Monotonic, which task has the highest priority?
- a) The one with the longest execution time
- b) The one with the furthest deadline
- c) The one who arrived first
- d) The one with the shortest period
**Correct: d** — The shorter the period, the higher the priority.

### Quiz: With EDF, a set of tasks is schedulable if:
- a) U ≤ 1
- b) U ≤ 0,69
- c) U ≥ 1
- d) U = 0,5
**Correct: a** — EDF reaches up to 100% utilization.

### Case study
**Prompt:** Three tasks (C, T in ms): A (1, 4), B (2, 8), C (1, 5). (1) Calculate U. (2) Does it pass the MR test with n = 3 (limit ≈ 0.78)? (3) What about EDF? (4) What priority does each have in RM? ==Solve.==
**Solution:**
- (1) U = 1/4 + 2/8 + 1/5 = 0,25 + 0,25 + 0,20 = **0,70**
- (2) **Yes**: 0.70 ≤ 0.78 → plannable with MRI
- (3) **Yes**: 0.70 ≤ 1 → schedulable with EDF
- (4) **A (T=4)** highest, then **C (T=5)**, then **B (T=8)**

### Exam summary
- **Cyclic executive:** major cycle + minor cycles, predictable
- **Cooperative:** the task yields; a bad task blocks all
- **Round-Robin:** fixed quantum, equitable but without emergencies
- **RM:** shorter period = higher priority; **U ≤ n(2^(1/n)−1)**
- **EDF:** nearest deadline; **U ≤ 1**
> Narration: To take the exam. The cyclical executive has a major cycle and minor cycles, and is predictable. In the cooperative the task gives way, and a bad task blocks all of them. Round-Robin uses fixed quantum: it is equitable, but does not respect emergencies. Rate Monotonic gives the highest priority to the shortest period, with the bound n times two to the power of one over n minus one. And E D F chooses the closest deadline, with utilization less than or equal to one.

## 05 - Appropriative scheduling, TCB and the tick
*Spec:* `specs/Real-Time Computer Systems - 05 - Appropriative scheduling, TCB and the tick.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Scheduling ==appropriative==, TCB and the tick
*Preemptive · queues · states · context · quantum*
<sub>Real-Time Computer Systems · Topic 5</sub>
> Narration: Review of computer systems in real time. Topic five: appropriative scheduling, T C B and the tick. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Appropriative vs cooperative
**Appropriative (preemptive)**
- A **higher priority** task **immediately** evicts the one it runs
- The **kernel** decides the change
- **Best response** to urgent events
- Requires **protecting shared data**
**Cooperative**
- The task **gives up** the CPU of its own volition
- Change only in **defined points**
- A task that does not yield **blocks** the others
> Narration: In preemptive scheduling, a higher priority task immediately evicts the runner. The kernel decides the change, the response to urgent events is better, but the shared data must be protected. In the cooperative, the task gives up the processor of its own volition, and a task that does not give up blocks the others.

### States of a task
**List → Running → Locked → Suspend**
- **List**: Wait for the CPU
- **Running**: It has the CPU
- **Locked**: Wait for event or time
- **Suspend**: Detained on purpose
*Ready ↔ Running by scheduler · Running → Blocked while waiting · Blocked → Ready when event arrives*
> Narration: A task may be ready, waiting for the processor; running, with the processor; blocked, waiting for an event or time; or suspended, stopped on purpose. The scheduler moves tasks between ready and running. When waiting, they become blocked, and when the event arrives, they return to the list.

### Using queues
- **List queue:** sorted by **priority**
- The scheduler takes the **first** of the list queue
- **Blocked queue:** waiting for events or a **delay**
- When the wait is over, the task moves to the **lists** queue.
> Narration: The list queue is sorted by priority, and the scheduler takes the first one. The blocked queue holds tasks that are waiting for events or a delay. When the wait is over, the task moves to the list queue.

### Task Control Block (TCB)
| field | What is it for? |
|---|---|
| **Identifier and name** | Distinguish the task |
| **Prioridad** | Planning order |
| **Estado** | Ready, running, blocked or suspended |
| **Stack pointer** | Where did you save your **context** |
| **Contexto** | Registers and program counter |

*Note:* The TCB (descriptor) allows saving and restoring the task on a context switch
> Narration: The task control block, or T C B, also called the descriptor, stores the identifier, priority, state, stack pointer, and context, which are the program registers and counter. Thanks to it, the task is saved and restored in a context change.

### The tick and the quantum
- Tick: `periodic timer interrupt` — Example: 1 ms. Count time and wake up the planner
- Quantum: `quantum = N ticks` — Maximum time before handling over between tasks of equal priority
- Answer: `higher priority → shorter response time` — Low priority ones wait longer and suffer more interference
> Narration: The tick is a periodic interruption of the timer, for example every millisecond. Count time and wake up the planner. The quantum is a number of ticks: the maximum time before handing over between tasks of equal priority. And the higher the priority, the shorter the response time: those with low priority wait longer.

### Quiz: In a preemptive scheduler, when a higher priority task becomes ready:
- a) Wait for the current one to end
- b) Immediately evict the one who runs
- c) Puts itself in the blocked queue
- d) It is suspended
**Correct: b** — Preempt: The one with the highest priority takes the CPU right away.

### Quiz: Which of these data does the TCB NOT normally store?
- a) Priority
- b) stack pointer
- c) State
- d) Task source code
**Correct: d** — The TCB stores control data, not the source code.

### Quiz: The system tick is:
- a) A periodic timer interruption
- b) a homework mistake
- c) The highest priority
- d) A blocked queue
**Correct: a** — Mark the passage of time and activate the planner.

### Case study
**Prompt:** Tick = 1ms. Task A (high priority) calls a 5 tick delay; B (medium) and C (low) are ready. (1) Who runs when A blocks? (2) What happens at 5 ms? (3) What data is saved when evicting B? (4) Where is A during the delay? ==Solve.==
**Solution:**
- (1) **B**: the one with the highest priority in the list queue
- (2) A **returns to the list** and, being older, **evicts B**
- (3) **Context** of B (records, PC) in its **stack**, referenced by its **TCB**
- (4) In the **blocked queue**, until the delay is met

### Exam summary
- **Appropriative:** highest priority **evict** immediately
- Statuses: **ready, running, blocked, suspended**
- **TCB:** priority, state, stack pointer, context
- **Tick:** periodic interruption; **quantum** = N ticks
- The higher the priority, the **shorter response time**
> Narration: To take the exam. In the appropriative, the highest priority immediately displaces. The states are ready, running, blocked, and suspended. The T C B stores priority, state, stack pointer and context. The tick is a periodic interruption and the quantum is N ticks. And the higher the priority, the shorter the response time.

## 06 - Shared resources- mutual exclusion, semaphores, mutexes and monitors
*Spec:* `specs/Real-Time Computer Systems - 06 - Shared resources- mutual exclusion, semaphores, mutexes and monitors.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Shared resources: ==mutual exclusion==
*Critical section · semaphores · mutex · monitors*
<sub>Real-Time Computer Systems · Topic 6</sub>
> Narration: Review of computer systems in real time. Topic six: shared resources, mutual exclusion, semaphores, mutexes and monitors. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Critical section and race condition
- **Shared resource:** variable, buffer or peripheral used by **several tasks**
- **Critical section:** code that accesses that resource
- **Race condition:** the result **depends on the order** of execution
- **Mutual exclusion:** only **one task at a time** in the critical section
> Narration: A shared resource is a variable, buffer, or peripheral used by multiple tasks. The critical section is the code that accesses it. There is a race condition when the result depends on the order of execution. And mutual exclusion ensures that only one task at a time is in the critical section.

### Race condition example: counter++
1. **1. Task A reads counter = 5**
2. **2. An interruption arrives and B enters**
3. **3. B reads 5, adds 1 and writes 6**
4. **4. To return, add 1 over its 5 and write 6**
5. **Result: 6 instead of 7** — Missed an update
> Narration: Example with counter plus more. Task A reads five. An interruption comes and B comes in. B reads five, adds one and writes six. Next, add one over your five and write six. The result is six instead of seven: an update was missed.

### Traffic lights
**Binary**
- Value **0 or 1**
- Protect a **single resource**
- You can release it **another task** other than the one that took it
**Counter**
- Value **0 to N**
- Controls **N identical resources**
- Example: **pool of 3 buffers**
> Narration: The binary semaphore takes a value of zero or one and protects a single resource. It can be released by another task other than the one that took it. The counter semaphore takes values from zero to N and controls N identical resources, for example a pool of three buffers.

### Operations and mechanisms
| Mechanism | How it works | note |
|---|---|---|
| **wait / P** | If the value > 0, it **decrements** it; if 0, the task is **blocked** | Request the resource |
| **signal / V** | **Increments** the value and wakes up a waiting task | Release the resource |
| **Mutex** | It has **owner**: only he who takes it releases it | For **mutual exclusion** |
| **Monitor** | Encapsulates **data + procedures** with exclusive access | Safe and orderly |
| **Deshabilitar interrupciones** | Nothing interrupts the critical section | Only for **very short** sections |

*Note:* Traffic light = signaling Mutex = exclusion with owner
> Narration: Wait, or P, decrements the value if it is greater than zero; if it is zero, the task is blocked. Signal, or V, increments the value and wakes up a waiting task. The mutex has an owner: only whoever takes it releases it, and it serves for mutual exclusion. The monitor encapsulates data and procedures with exclusive access. And disabling interrupts is only useful for very short sections, because it increases latency. Summary: traffic light is signaling; mutex is exclusion with owner.

### Quiz: The race condition occurs when:
- a) Two tasks have different priorities
- b) The result depends on the order of execution on a shared resource
- c) The quantum is very long
- d) A task finishes before its deadline
**Correct: b** — Unprotected access causes the order to alter the outcome.

### Quiz: What differentiates a mutex from a binary semaphore?
- a) The mutex has an owner: only whoever takes it releases it
- b) The mutex counts up to N
- c) Mutex does not block tasks
- d) The mutex only exists in hardware
**Correct: a** — Owner ownership is the key difference.

### Quiz: To control 3 identical buffers, use:
- a) to mutex
- b) A binary semaphore
- c) Disable interrupts
- d) A semaphore counter initialized to 3
**Correct: d** — The accountant keeps track of free resources.

### Case study
**Prompt:** Two tasks increment a global variable "sales" and sometimes records are lost. (1) What problem occurs? (2) What mechanism would you use and how? (3) When would it be enough to disable interrupts? (4) What semaphore for a pool of 5 connections? ==Solve.==
**Solution:**
- (1) **Race condition** in an unprotected **critical section**
- (2) **Mutex**: take it before the increment and **release it** after
- (3) If the section is **very short** and there is no other resource involved
- (4) **Counter semaphore** initialized to **5**

### Exam summary
- **Critical section** + **mutual exclusion** avoid race conditions
- **Semaphore:** binary (0/1) or counter (0..N); **wait/P** and **signal/V**
- **Mutex:** has **owner**; The traffic light is used to **signal**
- **Monitor:** data + procedures with exclusive access
- Disable interruptions: **very short sections only**
> Narration: To take the exam. Critical section and mutual exclusion avoid race conditions. The semaphore can be binary or counter, with wait and signal. The mutex has an owner, and the semaphore serves to signal. The monitor encapsulates data and procedures with exclusive access. And disabling interruptions is only valid in very short sections.

## 07 - Deadlock, task blocking and priority inversion
*Spec:* `specs/Real-Time Computer Systems - 07 - Deadlock, task blocking and priority inversion.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Deadlock== and priority inversion
*Coffman conditions · prevention · inheritance and priority ceiling*
<sub>Real-Time Computer Systems · Topic 7</sub>
> Narration: Review of computer systems in real time. Topic seven: deadlock, task blocking and priority investment. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### What is a deadlock?
- Two or more tasks **are blocked forever**
- Each **waits for a resource** that the other has
- None advances: **all deadlines** involved are lost
- Example: A has resource 1 and requests resource 2; B has 2 and asks for 1
> Narration: A deadlock occurs when two or more tasks are blocked forever. Each one waits for a resource that the other has. None of them advance and all the deadlines involved are lost. For example: A has resource one and requests resource two; B has two and asks for one.

### Coffman conditions (all 4 occur at the same time)
| Condition | Meaning | How to break it |
|---|---|---|
| **Mutual exclusion** | The resource is used by **a single task** | Shareable resources |
| **Hold and wait** | You have one resource and **ask for another** | Order **everything at once** |
| **Non-appropriation** | The use of force is not **taken away** | Allow **remove** or use **timeouts** |
| **Espera circular** | **closed** chain of tasks waiting | **Global order** of resources |

*Note:* It is enough to break ONE condition to prevent deadlock
> Narration: Coffman's four conditions occur at the same time. Mutual exclusion: The resource is used by a single task. Hold and wait: The task has one resource and requests another. Non-appropriation: the resource of force is not taken away. And circular waiting: a closed chain of tasks waiting. It is enough to break one to prevent deadlock: request everything at once, use timeouts, or set a global order of resources.

### Investment priority
**Low (L) → High (H) → Medium (M) → H wait**
- **Low (L)**: Take the mutex
- **High (H)**: Requests the mutex and blocks
- **Medium (M)**: Evict L
- **H wait**: Locked by M, lower priority
*Real case: Mars Pathfinder (1997) was restarted due to priority investment*
> Narration: Priority investment. The low priority task takes the mutex. The high priority one asks for it and is blocked. Then the medium priority evicts the low one, and the high one is left waiting, indirectly blocked by a lower priority task. A real case was the Mars Pathfinder, in 1997, which was restarted due to this problem.

### Priority investment solutions
**Priority inheritance**
- L **inherits priority from H** while holding the mutex
- M **can no longer evict** L
- Upon release, L **returns to its priority**
**Priority ceiling (ceiling)**
- Each resource has a **ceiling**: the highest priority of whoever uses it
- Whoever takes the resource **goes up to the roof**
- Also **prevents deadlock**
> Narration: In priority inheritance, the low task inherits the priority of the high task while it has the mutex. Thus the media can no longer dislodge it, and upon releasing it returns to its priority. In priority ceiling, each resource has a ceiling: the highest priority of whoever uses it. Whoever takes the resource goes up to the roof. It also prevents deadlock.

### Quiz: What is NOT a Coffman condition for deadlock?
- a) Mutual exclusion
- b) circular wait
- c) Holding and waiting
- d) Priority inheritance
**Correct: d** — Priority inheritance is a solution, not a condition.

### Quiz: A global order for requesting resources prevents:
- a) The circular wait
- b) mutual exclusion
- c) Interrupt latency
- d) The quantum
**Correct: a** — If everyone orders in the same order, the cycle is not closed.

### Quiz: In priority investment, the high priority task waits because:
- a) The quantum is exhausted
- b) A medium task evicts the downward that has the mutex
- c) It is suspended
- d) Does not have TCB
**Correct: b** — The average delays the low, and the high is waiting.

### Case study
**Prompt:** The system is rebooted by the watchdog. L (low) takes the bus mutex, H (high) requests it and blocks, and M (medium) runs without stopping. (1) What problem is it? (2) Why is H's deadline missed? (3) Propose a solution. (4) If A and B request resources R1 and R2 in opposite order, what risk is there and how is it prevented? ==Solve.==
**Solution:**
- (1) **Priority inversion**
- (2) H waits for L, and **M evicts L**: H becomes **blocked by a lower priority task**
- (3) **Priority inheritance** (or **priority ceiling**) in the mutex
- (4) **Deadlock** by **circular wait** → **global order**: everyone calls for R1 and then R2

### Exam summary
- **Deadlock:** tasks locked forever waiting
- **Coffman:** mutual exclusion, hold and wait, non-appropriation, circular wait
- **Prevention:** global order, order everything at once, timeouts
- **Priority investment:** the high wait for a medium (Mars Pathfinder)
- **Solutions:** inheritance or priority ceiling
> Narration: To take the exam. Deadlock leaves tasks blocked forever. Coffman's conditions are mutual exclusion, hold and wait, non-appropriation, and circular wait. It is prevented with global order, requesting everything at once or with timeouts. Priority inversion makes the high wait for a medium, like on Mars Pathfinder. And it is resolved with inheritance or priority ceiling.

## 08 - Communication and synchronization between tasks
*Spec:* `specs/Real-Time Computer Systems - 08 - Communication and synchronization between tasks.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Communication== and synchronization between tasks
*Queues mailbox event flags producer-consumer*
<sub>Real-Time Computer Systems · Topic 8</sub>
> Narration: Review of computer systems in real time. Topic eight: communication and synchronization between tasks. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Coordination, synchronization and communication
| concept | What solves | Example |
|---|---|---|
| **Communication** | **Pass data** from one task to another | Sensor sends a reading |
| **Synchronization** | **Sort in time**: wait for an event | The task waits for data to arrive |
| **Coordination** | **Organize** who does what and when | Steps of a process in order |

*Note:* Tasks rarely work alone: they interact
> Narration: Communication is passing data from one task to another, for example a sensor sending a reading. Synchronization is ordering in time, waiting for an event. And coordination is organizing who does what and when. Tasks rarely work alone: they interact.

### Communication mechanisms
| Mechanism | What does it transport? | Features |
|---|---|---|
| **Message queue** | Various messages | **FIFO**, with limited capacity |
| **Mailbox** | a message | **overwritten** or waiting |
| **Pipe** | Byte stream | Continuous reading and writing |
| **Event flags** | Bit flags | They indicate **events**, without data |
| **Sign** | Simple notification | Notify that something happened |

*Note:* Data → queues, mailbox, pipes · Notify only → event flags and signals
> Narration: The message queue carries multiple messages in FIFO order, with limited capacity. The mailbox or mailbox stores a message. The pipe transports a stream of bytes. Event flags are bit flags that signal events, without data. And the signal is a simple notification. Queues, mailboxes and pipes are used for data; to only warn, event flags and signals.

### Synchronous vs asynchronous
**Synchronous (rendezvous)**
- Sender and receiver **expect** each other
- **No intermediate buffer**
- Guarantee that the data **was received**
- You can **block** the sender
**Asynchronous (buffered)**
- The sender **leaves the message** and continues
- Use **queue or buffer**
- **Decouples** task rhythms
- Risk of **overflow** if the buffer is full
> Narration: In synchronous communication, or rendezvous, sender and receiver wait for each other, without an intermediate buffer. It guarantees that the data was received, but can block the sender. In asynchronous, the sender leaves the message and continues, using a queue or buffer. It decouples task rhythms, but there is a risk of overflow if the buffer fills.

### Producer-consumer with ISR
**ISR (producer) → line → Task (consumer)**
- **ISR (producer)**: Receives the data and queues it
- **line**: FIFO buffer
- **Task (consumer)**: Wake up and process
*ISR is non-blocking: it uses non-blocking operations and the task processes calmly*
> Narration: In consumer producer, the I S R receives the data and queues it. The queue is a FIFO buffer. And the consuming task wakes up and processes. I S R is non-blocking: it uses non-blocking operations, and the task processes calmly.

### Quiz: What mechanism is used to signal an event without transporting data?
- a) message queue
- b) Pipe
- c) Event flags
- d) mailbox
**Correct: c** — Event flags are flags that indicate that something has occurred.

### Quiz: In rendezvous (synchronous communication):
- a) There is a large intermediate buffer
- b) The sender never waits
- c) Sender and receiver wait for each other
- d) Only interruptions are used
**Correct: c** — Both must meet to exchange data.

### Quiz: A message queue delivers data in order:
- a) Random
- b) LIFO
- c) By size
- d) FIFO
**Correct: d** — The first one in is the first one out.

### Case study
**Prompt:** An ISR receives bytes from a sensor every 2 ms; a task processes them in 5 ms per message. (1) What mechanism would you use between the two? (2) What happens to the long-term buffer? (3) How to avoid overflow? (4) What event flag would you use to report “batch complete”? ==Solve.==
**Solution:**
- (1) **Message queue** asynchronous (ISR producer → task consumer)
- (2) They arrive **every 2 ms** but are processed **every 5 ms** → the queue **fills**
- (3) **Speed up** the consumer, **group** messages, or **discard/warn** when full
- (4) A **bit of the event flag** that the task expects, activated upon completion of the batch

### Exam summary
- **Communication** = data · **synchronization** = waiting for events · **coordination** = organizing
- Mechanisms: **queue, mailbox, pipe, event flags, signals**
- **Synchronous (rendezvous)** without buffer · **asynchronous** with buffer
- **Producer–consumer:** ISR queue, task processes
> Narration: To take the exam. Communication is passing data, synchronization is waiting for events, and coordination is organizing. The mechanisms are queue, mailbox, pipe, event flags and signals. Synchronous, or rendezvous, does not use a buffer; the asynchronous one does. And in consumer producer, the I S R queues and the task processes.

## 09 - Memory management in real-time systems
*Spec:* `specs/Real-Time Computer Systems - 09 - Memory management in real-time systems.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==memory== real-time management
*RAM and Flash · stack · malloc · pools · MPU*
<sub>Real-Time Computer Systems · Topic 9</sub>
> Narration: Review of computer systems in real time. Topic nine: memory management in real-time systems. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Types of memory in an embedded system
| Memory | Features | What does it keep |
|---|---|---|
| **RAM** | **Volatile**, fast | Variables, stacks, buffers |
| **ROM / Flash** | **Non-volatile** | Code and constants |
| **Pila (stack)** | One **per task** | Local variables and context |
| **Heap** | **dynamic** memory | Blocks ordered in execution |

*Note:* Microcontrollers are low on RAM - plan carefully
> Narration: RAM is volatile and fast, and stores variables, stacks and buffers. The ROM or Flash is non-volatile and saves the code and constants. Each task has its own stack, with local variables and context. And the heap is dynamic memory, with requested blocks in execution. Microcontrollers have little RAM, so plan carefully.

### Static vs dynamic memory
**static**
- Reserved **in compilation**
- **Deterministic** time
- **No fragmentation**
- Recommended in **hard real time**
**Dynamic (malloc/free)**
- Requested **in execution**
- **non-deterministic** time
- Can **fragment** and fail
- Avoid in **critical** sections
> Narration: Static memory is reserved at compilation, has deterministic timing, is not fragmented, and is recommended in hard real time. The dynamic, with malloc and free, is requested in execution. Its timing is not deterministic, it can fragment and fail, and should be avoided in critical sections.

### How the heap is fragmented
1. **1. Blocks A, B and C are assigned**
2. **2. B is released** — There is a gap in the middle
3. **3. A large block is requested**
4. **4. It doesn't fit in the hole** — There is free memory, but not contiguous
5. **Result: malloc fails** — External fragmentation
> Narration: How the heap is fragmented. Blocks A, B and C are assigned. B is released and there is a gap in the middle. A large block is ordered, and it does not fit in the space. There is free memory, but not contiguous. The result is that malloc fails: it is external fragmentation.

### Fixed size block pools
**Pool → Ask → Wear → return**
- **Pool**: N blocks of the same size
- **Ask**: Take a free block
- **Wear**: The task uses it
- **return**: Return to the pool
*Allocate and release takes a constant time and does not fragment: it is deterministic*
> Narration: A pool has N blocks of the same size. The task requests a free block, uses it, and returns it to the pool. Allocate and release takes a constant time and does not fragment, so it is deterministic.

### Memory protection and control
- **MPU:** memory protection unit that **isolates** regions per task
- A task that invades foreign memory causes a **controlled failure**
- **Stack overflow:** the stack grows larger than reserved
- It is prevented with **well-sized batteries** and **running verification**
> Narration: The M P U, memory protection unit, isolates regions per task. A task that invades foreign memory causes a controlled failure. Stack overflow occurs when the stack grows larger than reserved. It is prevented with well-sized piles and running verification.

### Quiz: Why is malloc avoided in hard realtime?
- a) Use too much Flash
- b) Its time is not deterministic and can fragment
- c) Does not work with tasks
- d) Only works for ROM
**Correct: b** — Allocation time varies and may fail due to fragmentation.

### Quiz: A fixed size block pool offers:
- a) Allocation with constant time and without fragmentation
- b) Infinite memory
- c) Blocks of any size
- d) Less speed than malloc
**Correct: a** — A block of the same size is always delivered in constant time.

### Quiz: Where are a task's local variables typically stored?
- a) in the flash
- b) In the ROM
- c) In the interrupt log
- d) In the homework pile
**Correct: d** — Each task has its own stack for local variables and context.

### Case study
**Prompt:** A system with 20 KB of RAM runs 4 tasks with stacks of 2 KB each and a heap with malloc for messages of different sizes. After hours of use, malloc fails despite having free memory. (1) How much RAM do the batteries take up? (2) What causes the failure? (3) What solution do you propose? (4) How would you detect a stack overflow? ==Solve.==
**Solution:**
- (1) **4 × 2 KB = 8 KB** of the 20 KB (12 KB left for the rest)
- (2) **Fragmentation** of the heap: there is free memory, but **not contiguous**
- (3) **Pools** of fixed size blocks for messages
- (4) **Mark (canary)** at the bottom of the stack or **MPU** that detects the invasion

### Exam summary
- **Volatile RAM** · **Flash/ROM** saves code · **stack per task**
- **Static:** deterministic · **dynamic (malloc):** non-deterministic and fragments
- **Fixed size pools:** constant time allocation
- **MPU** protect regions · watch for **stack overflow**
> Narration: To take the exam. RAM is volatile, Flash stores the code and each task has its stack. Static memory is deterministic; the dynamic with malloc is not and fragments. Fixed size pools allocated in constant time. And the M P U protects regions, while monitoring stack overflow.

