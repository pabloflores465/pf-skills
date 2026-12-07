<!-- hash: f50ad69a12af -->
# Real-time computer systems — summary

## 01 - What is a real-time system? (source: general knowledge)
**Key concepts**
- Correctness = logically correct result + produced on time; each task has a deadline; a correct but late response is incorrect.
- Hard (catastrophic failure: airbag, pacemaker, ABS), firm (the expired result is no longer useful, without serious harm), soft (degrades quality: streaming, games).
- Real time prioritizes determinism and the worst case; a general-purpose OS prioritizes average performance and does not guarantee timing.
- RTOS: kernel, scheduler, interrupts, synchronization (semaphores, queues), memory.
- Project: interactive game with hardware (Arduino), autonomous, detects random events and responds within set times.

**Rules for the product**
- Every operation with a timing requirement declares its deadline and is classified as hard, firm or soft.
- Timing requirements are specified and verified for the worst case, not the average.
- Do not use a general-purpose OS for hard real-time functions.

**Suggested artifacts**
- Table function → type (hard/firm/soft) → deadline → consequence of missing it.

## 02 - High-quality software, modeling, time and timing (source: general knowledge)
**Key concepts**
- An RTOS divides the system into concurrent, independent tasks, each with a single responsibility: modular, easy to test and extend.
- Modeling: tasks, states (ready, running, blocked), events, flows; task, state and event-flow diagrams.
- Time = measuring (clocks, timers); timing = constraints (period, deadline, jitter, latency).
- Parameters: T (period), C (worst-case execution time), D (deadline), R (response time). Met if R ≤ D. U = C/T. Jitter: variation in the start/response instant, ideally ≈ 0.
- Example: T = 50 ms, C = 10 ms → U = 0,2; R = 35 ≤ D = 40 met; R = 45 not met.

**Rules for the product**
- Each task/component with a single responsibility.
- For each periodic task, document T, C (worst case), D and measured R, and verify R ≤ D.
- Measure the jitter of periodic tasks.

**Suggested artifacts**
- Task, state and event-flow diagrams.
- T/C/D/R/U table per task with the R ≤ D verification.

## 03 - Multiple jobs and interrupts (source: general knowledge)
**Key concepts**
- Simple job (one task in a loop), multiple (several tasks with different deadlines), complex (dependent tasks with shared resources) → concurrency.
- Interrupt: hardware signal → ISR via the interrupt vector, with priority. Sequence: event → save context → ISR → restore → continue.
- Golden rule: keep the ISR short; long work is deferred to a task.
- Latency = event → first instruction of the ISR (includes time with interrupts disabled). R = latency + ISR + deferred task (e.g. 20 µs + 30 µs + 2 ms = 2,05 ms ≤ 5 ms).
- Polling (simple, wastes CPU, slow with many devices) vs. interrupts (fast, frees the CPU, more complex).

**Rules for the product**
- Event/interrupt handlers do only what is urgent and delegate long processing to a task.
- Compute the total response time (latency + handler + deferred task) and compare it with the deadline.
- Prefer events/interrupts over polling when there are several devices or a fast response is required.
- Keep critical sections with interrupts disabled short.

**Suggested artifacts**
- Response time computation per event.
- Sequence diagram event → ISR → task.

## 04 - Scheduling: cyclic executive, cooperative, Round-Robin and priorities (source: general knowledge)
**Key concepts**
- Cyclic executive: fixed loop, major cycle and minor cycles; predictable, inflexible.
- Cooperative (non-preemptive): the task yields voluntarily; a task that does not yield blocks all of them; bad for strict deadlines.
- Round-Robin: fixed quantum (e.g. 10 ms), fair, does not respect urgency.
- Fixed priority; Rate Monotonic (shorter period = higher priority; U ≤ n(2^(1/n) − 1), tends to 69 %; n = 3 ≈ 0,78); EDF (earliest deadline; U ≤ 1). U = ΣCi/Ti.
- Example: A(1,4), B(2,8), C(1,5) → U = 0,70: schedulable with RM and EDF; RM priority: A > C > B.

**Rules for the product**
- Choose and document the scheduling policy according to how strict the deadlines are (non-cooperative for strict deadlines).
- Verify schedulability with the corresponding bound: RM U ≤ n(2^(1/n) − 1), EDF U ≤ 1.
- In RM, assign higher priority to the task with the shortest period.

**Suggested artifacts**
- Computation of U = ΣCi/Ti and the RM/EDF schedulability test.
- Gantt chart of the scheduling cycle.

## 05 - Preemptive scheduling, the TCB and the tick (source: general knowledge)
**Key concepts**
- Preemptive: the highest-priority task evicts immediately; the kernel decides; better response, requires protecting shared data.
- States: ready, running, blocked, suspended; ready queues (by priority) and blocked queues (events/delays).
- TCB: identifier, priority, state, stack pointer, context (registers, PC); it does not store source code.
- Tick: periodic timer interrupt (e.g. 1 ms); quantum = N ticks; higher priority → shorter response time.

**Rules for the product**
- With preemptive scheduling, protect all data shared between tasks.
- Assign priorities according to urgency: critical tasks at the highest priority.
- Define the tick and the quantum explicitly in the configuration.

**Suggested artifacts**
- Task state diagram with transitions.
- Timeline trace of an eviction scenario (e.g. a 5-tick delay).

## 06 - Shared resources: mutual exclusion, semaphores, mutexes and monitors (source: general knowledge)
**Key concepts**
- Shared resource, critical section, race condition (the result depends on the order; counter++ → 6 instead of 7), mutual exclusion.
- Binary semaphore (0/1; another task can release it) and counting semaphore (0..N; N identical resources, e.g. a pool of 3 buffers). wait/P decrements or blocks; signal/V increments and wakes up.
- Mutex: has an owner, only the one who takes it releases it. Monitor: data + procedures with exclusive access. Disabling interrupts: only very short sections (increases latency).
- Semaphore = signaling; mutex = exclusion with an owner.

**Rules for the product**
- Every concurrent access to shared data (counters, global variables) protected with a mutex or an atomic mechanism.
- Pools of identical resources (e.g. 5 connections) controlled with a counting semaphore initialized to N.
- Use mutexes for mutual exclusion and semaphores for signaling; do not interchange them.

**Suggested artifacts**
- Concurrency test that reproduces the race condition and verifies correctness.
- Inventory of shared resources and their protection mechanism.

## 07 - Deadlock, task blocking and priority inversion (source: general knowledge)
**Key concepts**
- Deadlock: tasks blocked forever waiting for each other; 4 Coffman conditions simultaneously (mutual exclusion, hold and wait, no preemption, circular wait); breaking one is enough.
- Prevention: shareable resources, request everything at once, allow removal or use timeouts, a global resource order.
- Priority inversion: L takes a mutex, H blocks, M preempts L → H waiting for M (Mars Pathfinder, 1997; watchdog reboots).
- Solutions: priority inheritance; priority ceiling (which also prevents deadlock).

**Rules for the product**
- Always acquire resources/locks in a fixed global order.
- Every wait for a lock has a timeout.
- Mutexes shared between tasks of different priority with priority inheritance or priority ceiling.

**Suggested artifacts**
- Resource allocation graph to detect circular wait.
- Table of the global lock acquisition order.

## 08 - Communication and synchronization between tasks (source: general knowledge)
**Key concepts**
- Communication (passing data), synchronization (waiting for events), coordination (organizing who does what and when).
- Mechanisms: message queue (FIFO, bounded capacity), mailbox (one message), pipe (byte stream), event flags (bits without data), signals.
- Synchronous/rendezvous (no buffer, guarantees reception, can block the sender) vs. asynchronous (buffer, decouples, overflow risk).
- Producer–consumer: the ISR enqueues with non-blocking operations, a task consumes. If they arrive every 2 ms and are processed in 5 ms, the queue fills up → speed up, batch or drop/notify.

**Rules for the product**
- Transfer data between components with FIFO queues of bounded capacity and define the policy when full (drop, notify or batch).
- Verify that the consumption rate ≥ production rate.
- Producers in interrupt/event context use non-blocking operations.
- Use event flags/signals only for notifications without data.

**Suggested artifacts**
- Production vs. consumption rate and queue size computation.
- Producer → queue → consumer diagram.

## 09 - Memory management in real-time systems (source: general knowledge)
**Key concepts**
- RAM (volatile: variables, stacks, buffers), ROM/Flash (non-volatile: code, constants), a stack per task, heap (dynamic).
- Static: at compile time, deterministic, no fragmentation, recommended for hard. Dynamic (malloc/free): non-deterministic, fragments and can fail; avoid in critical sections.
- External fragmentation: free memory not contiguous → malloc fails.
- Fixed-size block pools: allocation/release in constant time, no fragmentation.
- The MPU isolates regions per task; stack overflow is prevented with well-sized stacks, runtime checking, canary.
- Example: 4 stacks × 2 KB = 8 KB out of 20 KB.

**Rules for the product**
- On critical timing paths, no dynamic allocation: static memory or fixed-size pools.
- Documented memory budget (stacks per task + heap ≤ available RAM).
- Stack overflow detection (canary or MPU) enabled.

**Suggested artifacts**
- RAM budget table per task.
- Long-duration test that detects fragmentation.

## Application to the MVP
The course applies mainly to embedded systems with an RTOS; for a general software product it applies partially (concurrency, queues, response times). Prioritized bullets:
1. All data shared between threads/tasks protected with a mutex or atomic operation; race condition test.
2. Locks acquired in a fixed global order and with a timeout to avoid deadlocks.
3. Response-time requirements with an explicit deadline, classified hard/firm/soft and measured in the worst case (R ≤ D).
4. Short event handlers that delegate heavy work to background tasks/queues.
5. FIFO queues with bounded capacity and a defined policy when full; verify the consumption rate ≥ production rate.
6. Resource pools (connections, buffers) controlled with a counting semaphore.
7. If the MVP includes hardware/embedded: static memory or pools on critical paths and a schedulability test (RM/EDF).
