# Operating Systems

Videos: 8. Name in the specs: Operating Systems.

## 01 - Introduction to operating systems- services, interface and system calls
*Spec:* `specs/Operating Systems - 01 - Introduction to operating systems- services, interface and system calls.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Introduction to operating systems
*Goals, services, user interface and system calls*
<sub>Operating Systems · Topic 1</sub>
> Narration: In this video we see what an operating system is, its goals, the services it offers, the user interface and system calls.

### Abstraction and goals
**What is an OS**
- **Intermediary** between the user and the hardware
- **Abstracts** the hardware: offers files, processes and memory
- Manages and **allocates resources**: CPU, memory, I/O
- The **kernel** is the kernel that is always running
**Goals**
- **Convenience**: facilitate the use of the computer
- **Efficiency**: use hardware well
- **Protection** and security between users and processes
- Allow **developing** programs without knowing the hardware
> Narration: An operating system is the intermediary between the user and the hardware. It abstracts the hardware, offering files, processes, and memory, and allocates resources such as CPU, memory, and I/O. The kernel is the core that is always running. Its goals are comfort, which facilitates the use of the computer; efficiency, which makes good use of the hardware; protection and security between users and processes; and allow developing programs without knowing the hardware.

### Services offered by an OS
| Service | What are you doing |
|---|---|
| **Program Execution** | Load and run programs |
| **I/O operations** | Device access |
| **File system** | Create, read and delete files |
| **Communication** | Between processes, local or network |
| **Error Detection** | CPU, memory or device failures |

*Note:* Additionally: resource allocation, accounting and protection
> Narration: The services it offers. Running programs: load and run. Input-output operations: access to devices. File system: create, read and delete files. Communication between processes, local or via network. And error detection in the CPU, memory or devices. There are also resource allocation, accounting and protection.

### User interface and system calls
**User interface**
- **Command line** (shell)
- **Graphics** (GUI): windows and icons
- **Batch** (batch): command scripts
- It is the way the user **interacts** with the OS
**System calls**
- Interface between a **program** and the **kernel**
- Change from **user mode** to **kernel mode**
- Types: control of processes, files, devices, information and communication
- They are used through an **API** (e.g.: `open`, `read`, `fork`)
> Narration: The user interface can be command line, with a shell; graphic, with windows and icons; or batch, with command scripts. System calls are the interface between a program and the kernel. They change from user mode to kernel mode. Its types are process control, files, devices, information and communication, and they are used through an API, such as open, read or fork.

### Quiz: The component that is always running and controls the hardware is:
- a) The shell
- b) The kernel
- c) The compiler
- d) The editor
**Correct: b** — It is the core of the operating system.

### Quiz: A program asks the OS to open a file using:
- a) to viruses
- b) To spreadsheet
- c) to compiler
- d) A system call
**Correct: d** — System calls are the gateway to the kernel.

### Quiz: The user interface with windows and icons is:
- a) Graphic (GUI)
- b) batch
- c) Command line
- d) A network service
**Correct: a** — GUI = Graphical User Interface.

### Case study
**Prompt:** A C program needs to create a child process, read a file, and display the result. (a) What OS services do you use? (b) What types of system calls appear? (c) What changes when you enter kernel mode? (d) What OS goal is met by preventing one process from reading the memory of another?
**Solution:**
- Services: **program execution**, **file system** and **I/O operations**
- Calls: **process control** (`fork`), **files** (`open`, `read`) and **writing** (`write`)
- Kernel mode: code can access **privileged instructions** and hardware
- When you return, you return to **user mode**
- Goal achieved: **protection** between processes

### Exam summary
- SO = **intermediary** that **abstracts** and allocates resources
- Goals: **comfort, efficiency, protection**
- Services: **execution, I/O, files, communication, errors**
- Interface: **CLI, GUI, batch**
- **System calls**: from user mode to **kernel mode**
> Narration: Takeaway to the exam: The operating system is the middleman that abstracts the hardware and allocates resources. Its goals are comfort, efficiency and protection. It offers execution, input-output, file, communication and error detection services. The interface can be command line, graphical or batch. And system calls go from user mode to kernel mode.

## 02 - Processes- concept, states and CPU planning
*Spec:* `specs/Operating Systems - 02 - Processes- concept, states and CPU planning.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Processes: CPU states and scheduling
*From process to scheduling algorithm and waiting time*
<sub>Operating Systems · Topic 2</sub>
> Narration: In this video we see what a process is, its states, and the C P U scheduling algorithms: first come, shortest job first, Round Robin and priorities, with a calculation of the average waiting time.

### Program vs process
**process**
- **Program running**
- It has **code, data, stack and heap**
- Registers and **program counter**
- It is described on a **PCB** (process control block)
**program**
- **passive** entity: file on disk
- Becomes **process** when loaded into memory
- A program can have **several processes**
- The OS creates processes with `fork` and terminates them with `exit`
> Narration: A process is a running program. It has code, data, stack and heap, registers and program counter, and is described in a P C B, the process control block. A program is a passive entity: a file on disk. It becomes a process when loaded into memory. A program can originate several processes, and the operating system creates them with fork and terminates them with exit.

### States of a process
**New → Ready → execution → wait → Finished**
- **New**: It is created
- **Ready**: CPU Wait
- **execution**: Use the CPU
- **wait**: Blocked by I/O
- **Finished**: Ends
*Ready → execution (dispatcher) · execution → ready (quantum runs out) · execution → wait (requests I/O) · wait → ready (I/O ends)*
> Narration: The states of a process: new, when it is created; ready, waiting for the C P U; running, using the C P U; waiting, blocked by input output; and finished. From ready it goes to execution by the dispatcher; execution returns to ready if its quantum ends; goes to wait if it requests entry exit; and from standby it returns to ready when the operation is finished.

### Planning algorithms
| Algorithm | Idea | Features |
|---|---|---|
| **FCFS** | First come, first serve | Simple; convoy effect |
| **SJF** | Shortest job first | Minimum average wait |
| **Round Robin** | Time quantum per turn | Fair; good for timeshare |
| **Prioridades** | The one with the highest priority wins | Risk of starvation; aging is used |

*Note:* Ejective (preemptive) vs non-expulsive: whether the OS can remove the CPU before the process terminates
> Narration: The algorithms. F C F S: first come, first served; It's simple, but it produces the convoy effect. S J F: shortest job first; gives the minimum average waiting time. Round Robin: each process receives a quantum of time per turn; It is fair and good for timeshare. And priorities: the one with the highest priority wins, with the risk of starvation, which is avoided with aging. They may or may not be ejective, depending on whether the operating system can remove the CPU before the process completes.

### Planning metrics
- Waiting time: `Wait = Return − Burst` — time in ready queue
- Return time: `Retorno = Fin − Llegada` — from what you eat until it ends
- Example: P1 = 5, P2 = 3, P3 = 8 (they arrive at 0): `FCFS: 0 + 5 + 8 = 13 → 13 / 3 = 4.33` — SJF: 0 + 3 + 8 = 11 → 11 / 3 = 3.67 · RR (q = 4): 7 + 4 + 8 = 19 → 6.33
> Narration: The wait time is the return minus the CPU burst. With three burst processes five, three and eight, which arrive at zero: in F C F S the waits are zero, five and eight, average four point thirty-three. In S J F, zero, three and eight, average three point sixty-seven. And in Round Robin with a quantum of four, the waits are seven, four and eight, average six point thirty-three.

### Quiz: Which algorithm gives the shortest average wait time?
- a) FCFS
- b) Round Robin
- c) SJF (shortest job first)
- d) Priorities
**Correct: c** — It is optimal in average hold if the tastes are known.

### Quiz: A process that requests an I/O operation goes from execution to:
- a) Finished
- b) Ready
- c) New
- d) Wait (locked)
**Correct: d** — Wait until the I/O operation finishes.

### Quiz: The main risk of priority planning is:
- a) Starvation of low priority processes
- b) The very short quantum
- c) The fragmentation
- d) The convoy effect
**Correct: a** — It is mitigated with aging.

### Case study
**Prompt:** Three processes arrive at t = 0 with bursts P1 = 5, P2 = 3 and P3 = 8. (a) Calculate the average wait with FCFS in order P1, P2, P3. (b) With SJF. (c) Which one is best and why? (d) What is the problem with FCFS if P3 arrives first?
**Solution:**
- FCFS: esperas **0, 5, 8** → 13 / 3 = **4.33**
- SJF (order P2, P1, P3): waits **0, 3, 8** → 11 / 3 = **3.67**
- **SJF** suitable: shorter average wait
- With FCFS if P3 arrives first, P1 and P2 wait 8 → **convoy effect**
- SJF Disadvantage: Needs **to know the burst** and can cause **starvation**

### Exam summary
- **Process** = running program, described by the **PCB**
- Statuses: **new, ready, running, waiting, finished**
- **FCFS** simple · **SJF** minimum wait · **RR** quantum · **priorities**
- **Wait = return − burst**
- Priorities: **starvation** → **aging**
> Narration: Takeaway for the exam: A process is a running program, described by the P C B. Its states are new, ready, running, waiting, and finished. F C F S is simple, S J F gives the minimum wait, Round Robin uses a quantum and priorities the most important wins. The wait is the return minus the burst. And starvation of priorities is avoided with aging.

## 03 - Threads and concurrency models
*Spec:* `specs/Operating Systems - 03 - Threads and concurrency models.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Threads and concurrency
*What they share, thread models and Amdahl's law*
<sub>Operating Systems · Topic 3</sub>
> Narration: In this video we see what a thread is, how it is different from a process, the benefits of multithreading, thread models, the pthreads library and Amdahl's law.

### Thread vs process
**Each thread has**
- Your own thread **ID**
- Your **program counter** and **registers**
- Your own **stack**
- It is the **execution unit** of the CPU
**The threads of a process share**
- The **code** of the program
- The global **data** and the **heap**
- **open files** and resources
- Changing threads is **cheaper** than changing processes
> Narration: Each thread has its own identifier, its program counter and registers, and its own stack. It is the execution unit of the C P U. The threads of the same process share the code, the global data and the heap, and the open files. That's why changing the thread is cheaper than changing the process.

### Benefits and models
**Benefits of multithreading**
- **Responsiveness**: Interface does not freeze
- **Share resources** in a simple way
- **Economy**: creating threads costs less than processes
- **Scalability** on multi-core processors
**Thread models**
- **Many to One**: Multiple user threads on top of one kernel thread
- **One to one**: each user thread has its kernel thread
- **Many-to-many**: user threads are multiplexed into several kernel threads
> Narration: The benefits of multithreading: responsiveness, because the interface does not freeze; easy sharing of resources; economy, because creating threads costs less than processes; and scalability on multicore processors. The thread models. Many to One: Multiple user threads on top of a kernel thread. One by one: each user thread has its kernel thread. And many to many: user threads are multiplexed into multiple kernel threads.

### Threads with pthreads (C)
| function | What is it for? |
|---|---|
| `pthread_create` | Create a new thread |
| `pthread_join` | Wait for a thread to end |
| `pthread_exit` | End current thread |
| `pthread_mutex_lock` | Protect a critical section |

*Note:* User threads (library) vs kernel threads (OS-scheduled)
> Narration: With pthreads, in C: pthread_create creates a thread, pthread_join waits for it to finish, pthread_exit terminates the current thread, and pthread_mutex_lock protects a critical section. User threads are managed by a library; kernel ones are planned by the operating system.

### Amdahl's Law
- Maximum acceleration: `Speedup = 1 / (S + (1 − S) / N)` — S = serial fraction N = nuclei
- Example: S = 25%, N = 4: `1 / (0.25 + 0.75 / 4) = 2.29` — even if you have 4 cores
- Limit with infinite cores: `Maximum speedup = 1 / S = 4` — the serial part limits the improvement
> Narration: Amdahl's law says that the maximum acceleration is one of the serial fraction plus the parallel fraction divided by the nuclei. For example, with twenty-five percent serial and four cores: one over zero point twenty-five plus zero point seventy-five over four, equals two point twenty-nine. And with infinite cores, the maximum is one in S: four. The serial part limits the improvement.

### Quiz: What do the threads of the same process NOT share?
- a) The code
- b) The global data
- c) The stack of each thread
- d) open files
**Correct: c** — Each thread has its own stack and registers.

### Quiz: The model where each user thread corresponds to a kernel thread is:
- a) many to one
- b) many to many
- c) Hybrid without kernel
- d) one by one
**Correct: d** — It takes advantage of multiple cores, but creates more kernel threads.

### Quiz: To wait for a thread to finish with pthreads use:
- a) pthread_join
- b) pthread_create
- c) pthread_exit
- d) pthread_kill
**Correct: a** — join waits for completion.

### Case study
**Prompt:** A program has 25% serial code and runs on 4 cores. (a) Calculate the maximum acceleration with Amdahl. (b) What is the maximum with infinite nuclei? (c) What resources do the threads you create share? (d) Which pthreads function would you use to protect a shared counter?
**Solution:**
- Speedup = 1 / (0.25 + 0.75 / 4) = 1 / 0.4375 = **2.29**
- With infinite cores: 1 / 0.25 = **4**
- They share **code, global data, heap and open files**
- Each thread has its own **stack and registers**
- Protect counter: **`pthread_mutex_lock`** (mutex) to avoid **race conditions**

### Exam summary
- Thread = execution unit with **stack and own registers**
- They share **code, data, heap and files**
- Models: **many to one, one to one, many to many**
- **pthreads**: create, join, exit, mutex
- **Amdahl**: 1 / (S + (1 − S) / N)
> Narration: Takeaway for the exam: a thread is a unit of execution with its own stack and registers, and shares code, data, heap and files with its process. The models are many-to-one, one-to-one, and many-to-many. With pthreads you use create, join, exit and mutex. And Amdahl's law is one over S plus one minus S, over N.

## 04 - Process synchronization and deadlocks
*Spec:* `specs/Operating Systems - 04 - Process synchronization and deadlocks.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Process synchronization and deadlocks
*Race conditions, traffic lights, monitors and interlocks*
<sub>Operating Systems · Topic 4</sub>
> Narration: In this video we see the race conditions and the critical section, the traffic lights and monitors, and the deadlocks with their four conditions and how to handle them, including the banker's algorithm.

### Race condition and critical section
**problem**
- **Race condition**: the result depends on the **order** in which the processes are executed
- Occurs when accessing **shared data** without control
- **Critical section**: code that accesses the share
**Solution requirements**
- **Mutual exclusion**: only one in the critical section
- **Progress**: whoever wants to enter is not blocked for no reason
- **Limited wait**: no one waits indefinitely
> Narration: A race condition occurs when the outcome depends on the order in which processes are executed when accessing shared data without control. The critical section is the code that accesses the shared resource. A solution must satisfy mutual exclusion, that only one is in the critical section; progress, that whoever wants to enter is not blocked for no reason; and limited waiting, that no one waits indefinitely.

### Traffic lights and monitors
**traffic lights**
- Integer variable with atomic operations **wait (P)** and **signal (V)**
- **Binary** (mutex, 0 or 1) or **counter** (n resources)
- `wait`: decrements and **blocks** if negative
- `signal`: increment and **wake up** a process
**Monitor**
- **high level** abstraction
- Only **one active process** within the monitor at a time
- Use **condition variables**: `wait` and `signal`
- Safer than semaphores: compiler enforces exclusion
> Narration: A semaphore is an integer variable with atomic operations wait, or P, and signal, or V. It can be binary, like a mutex, or counter, for various resources. Wait decrements and blocks if negative; signal increases and wakes up a process. A monitor is a high-level abstraction: only one process is active within the monitor at a time. Use condition variables with wait and signal. It is safer than semaphores because the exclusion is enforced by the compiler.

### Deadlock: Coffman's conditions
| Condition | Meaning |
|---|---|
| **Mutual exclusion** | A resource is used by only one process at a time |
| **Hold and wait** | Holds resources while waiting for others |
| **No expropriation** | A resource is not taken away from force |
| **Espera circular** | Closed chain of processes waiting |

*Note:* A deadlock requires all four conditions at once - breaking one prevents it
> Narration: A deadlock requires four conditions at the same time. Mutual exclusion: A resource is used by only one process. Hold and wait: Holds resources while waiting for others. Without expropriation: a resource is not taken away by force. And circular waiting: a closed chain of processes waiting for each other. Breaking one of them prevents deadlock.

### Handling deadlocks
**Strategies**
- **Prevention**: Denying a Coffman Condition
- **Avoidance**: **banker** algorithm, only **safe** states
- **Detection and recovery**: waiting graph; terminate processes or expropriate
- **Ignore** (ostrich algorithm): many OSes do it
**Safe status (banker)**
- There is a **safe sequence** in which everyone ends
- Need = **Maximum − Assigned**
- Granted if **available ≥ need**
- Example: total 10; assigned 3, 2, 2 → available **3**
> Narration: The strategies: prevention, which denies a Coffman condition; avoidance, with the banker's algorithm, which only allows safe states; detection and recovery, with a waiting graph and ending processes or expropriating; and ignore the problem, the ostrich algorithm, which many systems use. A state is safe if there exists a sequence in which everyone ends. The need is the maximum minus what is allocated, and is granted if what is available is greater than or equal to the need. For example, with ten resources and three, two and two assigned, there are three available.

### Quiz: Which is NOT a necessary Coffman condition?
- a) Mutual exclusion
- b) circular wait
- c) Holding and waiting
- d) Round Robin Planning
**Correct: d** — The four are: mutual exclusion, retention and waiting, without expropriation and circular waiting.

### Quiz: A binary semaphore is mainly used as:
- a) Print queue
- b) Mutex for mutual exclusion
- c) virtual memory
- d) system clock
**Correct: b** — It is worth 0 or 1 and protects the critical section.

### Quiz: According to the banker, the need for a process is calculated as:
- a) Asignado + Disponible
- b) Maximum + Allocated
- c) Maximum − Assigned
- d) Disponible − Asignado
**Correct: c** — Need = Maximum − Assigned.

### Case study
**Prompt:** Total resources = 10. P0: maximum 7, allocated 3. P1: maximum 4, allocated 2. P2: maximum 9, allocated 2. (a) How many resources are available? (b) Calculate the need for each process. (c) Is the state safe? Give a sequence. (d) Which Coffman condition is broken by requiring all resources to be requested at once?
**Solution:**
- Disponibles = 10 − (3 + 2 + 2) = **3**
- Need: P0 = 7 − 3 = **4** · P1 = 4 − 2 = **2** · P2 = 9 − 2 = **7**
- P1 (2 ≤ 3) ends → available **5**; P0 (4 ≤ 5) → **8**; P2 (7 ≤ 8)
- Safe sequence: **P1, P0, P2** → state **safe**
- Ordering everything at once breaks **hold and wait**

### Exam summary
- **Race condition**: result depends on order
- Critical section: **mutual exclusion, progress, limited waiting**
- **Traffic lights** (wait/signal) and **monitors**
- **Coffman**: mutual exclusion, hold and wait, no expropriation, circular wait
- Management: **prevent, avoid (banker), detect, ignore**
> Narration: Takeaway to the exam: The race condition depends on the order of execution. The critical section requires mutual exclusion, progress, and limited waiting. It is solved with traffic lights and monitors. Deadlock requires Coffman's four conditions: mutual exclusion, hold and wait, no expropriation, and circular wait. And it is managed by preventing, avoiding with the banker, detecting or ignoring.

## 05 - Main memory management
*Spec:* `specs/Operating Systems - 05 - Main memory management.json` · **Note:** Based on course syllabus, SOSM project and general knowledge (no class slides)

### Main memory management
*Contiguous allocation, chunking, pagination and segmentation*
<sub>Operating Systems · Topic 5</sub>
> Narration: In this video we see how the operating system manages main memory: contiguous allocation with First-Fit and Best-Fit, fragmentation, paging and segmentation.

### Contiguous assignment: adjustment algorithms
| Algorithm | Choose the space… |
|---|---|
| **First-Fit** | The first one is enough |
| **Best-Fit** | The smallest that is enough |
| **Worst-Fit** | The largest available |

*Note:* First-Fit is fast · Best-Fit makes better use of space but leaves tiny gaps
> Narration: Contiguous assignment uses adjustment algorithms. First-Fit chooses the first space that is sufficient. Best-Fit, the smallest gap that is sufficient. And Worst-Fit, the largest gap available. First-Fit is fast; Best-Fit makes better use of space, but leaves tiny gaps.

### Fragmentation
**external**
- There is **enough total free memory**, but in **separate slots**
- Occurs with **contiguous assignment**
- Reduces with **compaction**
- Avoided with **pagination**
**Internal**
- **more** memory is allocated than requested
- The **waste remains within** the assigned block
- Typical **pagination** (incomplete last page)
- Reduces with **smaller pages**
> Narration: External fragmentation occurs when there is enough free memory in total, but in separate pockets. It is specific to the adjacent assignment. It is reduced with compaction and avoided with pagination. Internal fragmentation occurs when more memory is allocated than requested and the waste remains within the block. It is typical of pagination, due to the incomplete last page, and is reduced with smaller pages.

### Pagination and segmentation
**Pagination**
- Physical memory in **frames** and logical memory in **pages** of the same size
- **Page table**: page → frame
- Logical address = **page + offset (offset)**
- **No external fragmentation**
**Segmentation**
- Splits based on **program view**: code, data, stack
- **Variable Size** Segments
- Direction = **(segment, offset)**
- May suffer **external fragmentation**
> Narration: In paging, physical memory is divided into frames and logical memory into pages of the same size. A page table translates page to frame. The logical direction is page plus scroll. There is no external fragmentation. Segmentation divides according to the view of the program: code, data and stack, into segments of variable size. The address is segment and offset, and may suffer from external fragmentation.

### Address Translation
- Page and offset: `page = addr ÷ page size` — offset = dir mod page size
- physical address: `physical = frame × size + offset` — the page table is consulted
- Example: 4 KB page (4096), address 10000: `page = 2 · offset = 10000 − 8192 = 1808` — if page 2 is in frame 3 → 3 × 4096 + 1808 = 14096
> Narration: The logical address is divided into page number, which is the integer division by the page size, and offset, which is the remainder. The physical address is the frame times the size, plus the offset. For example, with pages of four kilobytes, or four thousand ninety-six, the address ten thousand gives page two and offset one thousand eight hundred eight. If page two is in frame three, the physical address is three times four thousand ninety-six, plus one thousand eight hundred eight: fourteen thousand ninety-six.

### Quiz: The algorithm that chooses the smallest sufficient gap is:
- a) First-Fit
- b) Best-Fit
- c) Worst-Fit
- d) Round Robin
**Correct: b** — Best-Fit minimizes the excess gap in each assignment.

### Quiz: Pagination eliminates fragmentation:
- a) Internal
- b) disk
- c) external
- d) cache
**Correct: c** — But it can produce internal fragmentation.

### Quiz: With 4096-byte pages, logical address 10000 corresponds to the page:
- a) 2
- b) 3
- c) 1
- d) 0
**Correct: a** — 10000 ÷ 4096 = 2, con offset 1808.

### Case study
**Prompt:** Free memory spaces (in KB): 100, 500, 200, 300 and 600. Processes of 212, 417, 112 and 426 KB arrive. (a) What about First-Fit? (b) What about Best-Fit? (c) Which one makes better use of memory? (d) With pages of 4096 bytes, what page and offset is at address 10000?
**Solution:**
- **First-Fit**: 212 → 500 · 417 → 600 · 112 → 288 · **426 does not fit** (waiting)
- **Best-Fit**: 212 → 300 · 417 → 500 · 112 → 200 · 426 → 600: **all four fit**
- Here **Best-Fit** makes better use of memory
- External fragmentation: excess gaps of **100, 83, 88, 88 and 174** KB
- Address 10000 with pages of 4096: **page 2, offset 1808**

### Exam summary
- **First-Fit** first that fits · **Best-Fit** the tightest · **Worst-Fit** the largest
- **External**: separate spaces · **internal**: waste inside the block
- **Pagination**: fixed frames and pages, page table
- **Segmentation**: variable segments (segment, offset)
- **Page = dir ÷ size** · **offset = dir mod size**
> Narration: To take the exam: First-Fit chooses the first gap that fits, Best-Fit the tightest and Worst-Fit the largest. External fragmentation is separate holes and internal fragmentation is waste within the block. Pagination uses fixed frames and pages with page table. Segmentation uses variable segments. And the page is the direction between the size, and the offset is the remainder.

## 06 - Virtual memory- demand paging and page replacement
*Spec:* `specs/Operating Systems - 06 - Virtual memory- demand paging and page replacement.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Virtual memory: demand paging and page replacement
*Page faults, replacement algorithms, thrashing and effective access time*
<sub>Operating Systems · Topic 6</sub>
> Narration: In this video we see virtual memory, demand paging and page fault, F I F O, L R U and optimal replacement algorithms, thrashing, and effective access time.

### virtual memory
**Idea**
- Allows you to run processes **larger than physical memory**
- Only the **necessary pages** are loaded into RAM
- Each process sees its own **logical address space**
- Use the **disk (swap)** as a backup
**On-demand paging**
- A page loads **only when referenced**
- The **valid/invalid bit** of the table indicates whether it is in memory
- If not: **page fault**
- Improves **multiprogramming** and reduces initial I/O
> Narration: Virtual memory allows larger processes to run than physical memory. Only the necessary pages are loaded into memory, each process sees its own logical address space, and disk, or swap, is used as a backup. In demand paging, a page is loaded only when it is referenced. The valid or invalid bit in the table indicates whether it is in memory. If it is not there, a page fault occurs. Improves multiprogramming and reduces initial input/output.

### Attention to a page fault
1. **CPU references page with invalid bit: **trap** to OS**
2. **The OS verifies that the reference is **legal****
3. **Find a **free frame** (or choose a victim)**
4. **Read page from **disk** to frame**
5. **Updates the **page table** and **restarts** the statement**
> Narration: To address a page fault: the CPU references a page with an invalid bit and a trap occurs to the operating system. The system verifies that the reference is legal. Look for a free frame, or choose a victim. Reads the page from disk to frame. And updates the page table and restarts the statement.

### Page replacement algorithms
| Algorithm | Victim | note |
|---|---|---|
| **FIFO** | The oldest page | Simple; may suffer from Belady's anomaly |
| **Optimal (OPT)** | The one that will be used later | Minimal errors; not feasible, serves as a reference |
| **LRU** | The least used recently | Good performance; requires hardware or counters |

*Note:* With chain 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 and 3 frames: FIFO = 15 failures LRU = 12 OPT = 9
> Narration: The replacement algorithms. F I F O replaces the oldest page; It is simple, but you can suffer from Belady's anomaly. The optimal one replaces the one that will be used later; It has minimal errors, but it is not feasible and serves as a reference. And L R U replaces the least recently used one; It has good performance, but requires hardware or counters. With the classic chain of twenty references and three frames: F I F O gives fifteen failures, L R U twelve and the optimal nine.

### Thrashing and effective access time
- Thrashing: `Too many processes → few frames per process` — the system spends more time paging than executing
- EAT: `EAT = (1 − p) × tmem + p × tfallo` — p = probability of page fault
- Example: tmem = 200 ns, tfail = 8 ms, p = 0.001: `EAT = 0.999 × 200 + 0.001 × 8,000,000 = 8,199.8 ns` — about 41 times slower than without failures
> Narration: Thrashing occurs when there are too many processes and too few frames per process: the system spends more time paging than executing. The effective access time is one minus p, times the memory time, plus p times the failure time. With two hundred nanoseconds of memory, eight milliseconds of failure and p equal to zero point zero zero one: zero point nine hundred ninety-nine times two hundred, plus zero point zero zero one times eight million: eight thousand one hundred ninety-nine point eight nanoseconds, about forty-one times slower.

### Quiz: A page fault occurs when:
- a) The referenced page is not in memory
- b) The disk is full
- c) CPU fails
- d) A process is closed
**Correct: a** — The table bit indicates that the page is invalid or not loaded.

### Quiz: The replacement algorithm that gives the minimum number of failures but is not feasible is:
- a) FIFO
- b) LRU
- c) Clock
- d) Optimal (OPT)
**Correct: d** — You need to know future references.

### Quiz: Thrashing is:
- a) A type of fragmentation
- b) A disk algorithm
- c) Excessive paging: more time paging than executing
- d) race condition
**Correct: c** — It is avoided by limiting the degree of multiprogramming or by using the working set.

### Case study
**Prompt:** Reference chain 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 with 3 frames. (a) How many failures does FIFO give? (b) And LRU? (c) And the optimal one? (d) With tmem = 200 ns, tfailure = 8 ms, and p = 0.001, what is the EAT?
**Solution:**
- **FIFO**: **15** fallos
- **LRU**: **12** fallos
- **Optimal**: **9** failures (the minimum possible)
- EAT = 0.999 × 200 + 0.001 × 8,000,000 = **8,199.8 ns**
- Conclusion: **OPT < LRU < FIFO** on failures; failures dominate access time

### Exam summary
- **Virtual memory**: processes larger than RAM, with **swap**
- **Paging on demand**: loaded upon referencing; **page fault**
- Replacement: **FIFO, LRU, optimal** (OPT < LRU < FIFO)
- **Thrashing** = more paging than executing
- **EAT = (1 − p) × tmem + p × tfailure**
> Narration: To take to the exam: virtual memory allows larger processes than physical memory, with swap. Demand paging loads when referencing and produces page faults. Instead, optimal is less than L R U, and this is less than F I F O. Thrashing is paging rather than executing. And the effective access time is one minus p times the memory time, plus p times the failure time.

## 07 - I-O and mass storage
*Spec:* `specs/Operating Systems - 07 - I-O and mass storage.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### I/O and mass storage
*I/O Techniques, Disk Structure, and Disk Planning*
<sub>Operating Systems · Topic 7</sub>
> Narration: In this video we see the input output techniques: polling, interruptions and D M A; the structure of a disk, access time, and disk scheduling algorithms.

### Entry/exit techniques
| Technique | How it works | Features |
|---|---|---|
| **Polling (sondeo)** | CPU queries device status again and again | Simple; CPU waste |
| **Interrupciones** | The device notifies the CPU when finished | Free the CPU while waiting |
| **DMA** | The controller transfers blocks directly to memory | Ideal for large volumes; CPU only starts and ends |

*Note:* The driver hides the differences between devices from the rest of the OS
> Narration: Entry-exit techniques. Polling: the CPU queries the status of the device over and over again; It's simple, but it wastes C P U. Interrupts: the device notifies the C P U when it is finished, and releases it while it waits. Y D M A: the controller transfers blocks directly to memory; It is ideal for large volumes, and the C P U only starts and ends. The driver hides the differences between devices from the rest of the system.

### Disc structure
**geometry**
- **Plates** with concentric **tracks**
- Each track is divided into **sectors**
- The **cylinder** groups tracks of equal radius
- Read/write heads on an **arm**
**Access time**
- **Seek**: move your head to the track
- **Rotational latency**: wait for the sector (≈ half a turn)
- **Transfer**: read the data
- Access = seek + latency + transfer
> Narration: A disc has platters with concentric tracks, and each track is divided into sectors. The cylinder groups tracks of equal radius, and the reading and writing heads move on an arm. The access time is made up of the seek, which moves the head to the track; the rotational latency, which waits for the sector, on average half a turn; and the transfer, which reads the data. Access is the sum of the three.

### Calculation of access time
- Average rotational latency: `Latencia = ½ × (60 000 ms / RPM)` — half turn of the disk
- 7200 RPM disc: `60 000 / 7200 = 8.33 ms per revolution → latency = 4.17 ms` — full turn and half turn
- Example: seek 4 ms + 4.17 ms + 0.1 ms: `Acceso ≈ 8.27 ms` — most of it is mechanical
> Narration: The average rotational latency is half a revolution: one half per sixty thousand milliseconds between revolutions per minute. On a seven thousand two hundred R P M disk, one revolution lasts eight point thirty-three milliseconds, and the latency is four point seventeen. With a search of four milliseconds and a transfer of zero point one, access is about eight point twenty-seven milliseconds: most of it is mechanical.

### Disk planning (head at 53)
| Algorithm | Idea | Total movements |
|---|---|---|
| **FCFS** | In order of arrival | 640 cylinders |
| **SSTF** | Closest first | 236 cylinders |
| **SCAN (ascensor)** | Sweep to one end and return | 236 cylinders |
| **C-SCAN** | Sweep in one direction and return to the beginning | More consistent wait times |

*Note:* Queue: 98, 183, 37, 122, 14, 124, 65, 67 SSTF can cause starvation
> Narration: For the tail ninety-eight, one hundred eighty-three, thirty-seven, one hundred twenty-two, fourteen, one hundred twenty-four, sixty-five and sixty-seven, with the head at fifty-three. F C F S serves in order of arrival: six hundred and forty cylinders. S S T F serves the closest first: two hundred and thirty-six, but it can cause starvation. SCAN, or elevator, sweeps to one end and back: two hundred and thirty-six. And C SCAN scans in one direction and returns to the beginning, with more uniform waiting times.

### Quiz: The I/O technique in which the controller transfers blocks directly to memory is:
- a) Polling
- b) Simple interrupt
- c) DMA
- d) Spooling
**Correct: c** — The CPU only starts and ends the transfer.

### Quiz: Disk access time includes:
- a) Seek + rotational latency + transfer
- b) Transfer only
- c) Just seek
- d) Planning + pagination
**Correct: a** — The three components add up.

### Quiz: The disk algorithm that serves the closest request first is:
- a) FCFS
- b) SCAN
- c) C-SCAN
- d) SSTF
**Correct: d** — SSTF minimizes movement, but can cause starvation.

### Case study
**Prompt:** Head on cylinder 53 and tail: 98, 183, 37, 122, 14, 124, 65, 67. (a) How many cylinders does FCFS run through? (b) What about SSTF? (c) What is the average rotational latency of a 7200 RPM disk? (d) What I/O technique would you use to copy a large file?
**Solution:**
- **FCFS**: 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = **640** cilindros
- **SSTF** (65, 67, 37, 14, 98, 122, 124, 183): 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = **236**
- Rotational latency = ½ × 8.33 ms = **4.17 ms**
- For a large file: **DMA** (block transfer without occupying the CPU)
- SSTF greatly improves FCFS (**236 vs 640**), but can cause **starvation**

### Exam summary
- **Polling** spends CPU · **interrupts** free · **DMA** transfers blocks
- Disk: **tracks, sectors, cylinders**
- **Access = seek + rotational latency + transfer**
- Average latency = **½ turn**
- **FCFS, SSTF, SCAN, C-SCAN**: Less head movement
> Narration: To bring to the exam: polling spends CPU, interrupts release it, and DM A transfers blocks. The disk is organized into tracks, sectors and cylinders. Access is seek plus rotational latency plus transfer, and the average latency is half a turn. And the F C F S, S S T F, SCAN and C SCAN algorithms seek to reduce head movement.

## 08 - File system- structure and implementation
*Spec:* `specs/Operating Systems - 08 - File system- structure and implementation.json` · **Note:** Based on course syllabus, SOSM project and general knowledge (no class slides)

### File system: structure and implementation
*Files, directories, allocation methods and inodes*
<sub>Operating Systems · Topic 8</sub>
> Narration: In this video we see the file system: what a file is and its attributes, the directory structure, the contiguous, linked and indexed allocation methods, inodes, and the virtual file system of the S O S M project.

### Files and directories
**Archive**
- Logical **storage** unit with **name**
- Attributes: **name, type, size, permissions, dates, location**
- Operations: **create, open, read, write, close, delete**
- The OS saves the metadata in the **FCB / inode**
**Directory**
- Organize files: **one level, two levels or tree**
- The **tree** is the most used (`/home/user/...`)
- **Links** (links) allow you to share files
- It is protected with **permissions**: read, write, execute
> Narration: A file is a named logical unit of storage. It has attributes such as name, type, size, permissions, dates and location. Its operations are create, open, read, write, close and delete. The system saves the metadata in the F C B, or inode. A directory organizes files: it can be one level, two levels or in a tree, which is the most used. Links allow file sharing, and are protected with read, write and execute permissions.

### Space allocation methods
| method | How it works | Ventaja / desventaja |
|---|---|---|
| **Contigua** | Consecutive blocks on disk | Quick access; external fragmentation |
| **Enlazada** | Each block points to the next | No external fragmentation; slow shortcut |
| **Indexada** | An index block contains the pointers | direct access; index block cost |

*Note:* FAT tables: the linked list is stored in an in-memory table · Unix uses inodes (multilevel indexed)
> Narration: Assignment methods. Contiguous: consecutive blocks on disk; Access is fast, but there is external fragmentation. Linked: each block points to the next; there is no external fragmentation, but direct access is slow. And indexed: an index block contains the pointers; allows direct access, with the cost of the index block. The F A T table stores the linked list in an in-memory table, and Unix uses inodes, which are multilevel indexing.

### Inode: maximum file size
- Pointers per block: `pointers = block size / pointer size` — 4096 / 4 = 1024 punteros
- inode capacity: `(12 + 1024 + 1024²) × 4096 B` — 12 direct · 1 simple indirect · 1 double indirect
- Result: `≈ 4.3 × 10⁹ B ≈ 4 GB` — 12 direct ones alone = 48 KB
> Narration: With 4 KB blocks and 4-byte pointers, each indirect block stores one thousand twenty-four pointers. An inode with twelve direct pointers, one single indirect pointer, and one double indirect pointer addresses twelve plus one thousand twenty-four plus one thousand twenty-four squared blocks, times four thousand ninety-six bytes: about four billion three hundred million bytes, approximately four gigabytes. The twelve direct pointers alone cover forty-eight kilobytes.

### Virtual File System Operations (SOSM)
**SimpleFileSystem class**
- `createFile`: Create a file and its directory entry
- `writeFile`: write data and allocate blocks
- `readFile`: read file data
- `deleteFile`: deletes the file and frees its blocks
**Key ideas**
- Emulates **open, close, read and write**
- Maintains a **file table** and free blocks
- A **10 KB** file with 4 KB blocks uses **3 blocks**
- Internal waste: **2 KB** in last block
> Narration: The project's virtual file system has the SimpleFileSystem class, with the createFile operations, which creates a file and its directory entry; writeFile, which writes data and allocates blocks; readFile, which reads the data; and deleteFile, which deletes the file and frees its blocks. It emulates opening, closing, reading and writing, and maintains a table of files and free blocks. A ten kilobyte file with four kilobyte blocks uses three blocks, and wastes two kilobytes on the last one: internal fragmentation.

### Quiz: The assignment method in which each block points to the next is:
- a) Adjacent
- b) Indexed
- c) Linked
- d) Direct
**Correct: c** — Bound allocation avoids external fragmentation.

### Quiz: An inode mainly stores:
- a) The user's password
- b) The file's metadata and pointers to its blocks
- c) Just the file name
- d) The program code
**Correct: b** — It is the equivalent of FCB on Unix.

### Quiz: Which method suffers from external fragmentation?
- a) Indexed
- b) Linked
- c) with inodes
- d) Adjacent
**Correct: d** — It needs consecutive blocks and leaves gaps.

### Case study
**Prompt:** A system uses 4 KB blocks and 4-byte pointers; the inode has 12 direct pointers, 1 single indirect and 1 double indirect. (a) How many pointers can fit in a block? (b) How much do the direct 12 cover? (c) How many blocks does a 10 KB file take up and how much does it waste? (d) What is the approximate maximum file size?
**Solution:**
- Pointers per block: 4096 / 4 = **1024**
- 12 direct: 12 × 4 KB = **48 KB**
- 10 KB file: ⌈10 / 4⌉ = **3 blocks** → 12 KB allocated, **2 KB** internal fragmentation
- Maximum: (12 + 1024 + 1024²) × 4 KB ≈ 4.3 × 10⁹ B ≈ **4 GB**
- A 50 KB file (13 blocks) already needs the **simple indirect**

### Exam summary
- **File**: name + attributes + operations; metadata in **inode/FCB**
- **Directories** in tree, with permissions and links
- **Contiguous** (fast, external frag.) · **linked** · **indexed**
- **Inode**: 12 direct + simple + double indirect
- Pointers per block = **block size / pointer size**
> Narration: Takeaway for the exam: a file has a name, attributes, and operations, and its metadata lives in the inode or F C B. Directories are organized in a tree, with permissions and links. The allocation can be contiguous, fast but with external fragmentation, linked or indexed. The inode has twelve direct pointers, one single indirect pointer, and one double indirect pointer. And pointers per block are the block size divided by the pointer size.

