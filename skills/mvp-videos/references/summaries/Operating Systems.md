<!-- hash: 1ccf07ae24c0 -->
# Operating systems — summary

All the videos in this course were built with the program (and, in 05 and 08, the SOSM project) and general knowledge, without class slides (see INDICE.md).

## 01 - Introduction to operating systems, services, interface and system calls (source: general knowledge)
**Key concepts**
- OS = user–hardware intermediary; it abstracts (files, processes, memory) and allocates CPU, memory, I/O; the kernel is always running.
- Goals: convenience, efficiency, protection and security, developing without knowing the hardware.
- Services: program execution, I/O, file system, communication (local or network), error detection; plus allocation, accounting, protection.
- Interface: CLI (shell), GUI, batch. System calls: program → kernel, switching from user mode to kernel mode; types: process control, files, devices, information, communication; via API (`open`, `read`, `fork`, `write`).

**Rules for the product**
- Application code accesses files, processes and the network only through the OS/runtime API, without requiring elevated privileges (user mode).
- Isolate data between users/processes: no process or tenant reads another's memory or files (protection).
- Every I/O operation handles and logs errors (error detection).

**Artifacts**
- Table of the system calls/OS services used by the product.

## 02 - Processes: concept, states and CPU scheduling (source: general knowledge)
**Key concepts**
- Process = program in execution (code, data, stack, heap, registers, PC) described by the PCB; program = passive entity; `fork`/`exit`.
- States: new → ready → running → waiting → terminated (dispatcher; end of quantum; requests I/O; finishes I/O).
- Algorithms: FCFS (convoy effect), SJF (minimum average wait, requires knowing the burst, starvation), Round Robin (quantum, fair), priorities (starvation → aging). Preemptive vs. non-preemptive.
- Wait = turnaround − burst; turnaround = finish − arrival. Example P1=5, P2=3, P3=8: FCFS 4.33, SJF 3.67, RR (q=4) 6.33.

**Rules for the product**
- Background job queues with a declared scheduling policy (FIFO, priority or time slices) and aging if priorities are used, so that no job waits indefinitely.
- Measure the wait and turnaround times of queued jobs as metrics.
- Avoid the convoy effect: long tasks do not block short ones (separate queue or time slices with a quantum).

**Artifacts**
- State diagram of a job's life cycle.
- Average wait computation for different policies (Gantt chart).

## 03 - Threads and concurrency models (source: general knowledge)
**Key concepts**
- Thread: own ID, PC, registers and stack; shares code, global data, heap and open files; a thread switch is cheaper than a process switch.
- Benefits: responsiveness, resource sharing, economy, multicore scalability.
- Models: many-to-one, one-to-one, many-to-many. User vs. kernel threads.
- pthreads: `pthread_create`, `pthread_join`, `pthread_exit`, `pthread_mutex_lock`.
- Amdahl: Speedup = 1/(S + (1 − S)/N); S = 25 %, N = 4 → 2.29; maximum 1/S = 4.

**Rules for the product**
- Long operations outside the UI/request thread: the UI does not freeze.
- All state shared between threads (e.g. counters) protected with a mutex or an atomic operation.
- Before parallelizing, estimate the gain with Amdahl based on the serial fraction.

**Artifacts**
- Amdahl computation of the parallelizable part.
- Concurrent test that increments a shared counter from N threads and verifies the exact total.

## 04 - Process synchronization and deadlocks (source: general knowledge)
**Key concepts**
- Race condition: the result depends on the order of access to shared data without control; critical section.
- Requirements: mutual exclusion, progress, bounded waiting.
- Semaphore: atomic wait (P) / signal (V); binary (mutex) or counting. Monitor: one active process at a time, condition variables, safer.
- Coffman (all 4 at once): mutual exclusion, hold and wait, no preemption, circular wait.
- Handling: prevention (deny one condition; e.g. requesting everything at once breaks hold and wait), avoidance (banker's algorithm: need = maximum − allocated; grant if available ≥ need), detection and recovery (wait-for graph), ignore (ostrich).
- Case: total 10, allocated 3/2/2 → available 3; needs 4/2/7; safe sequence P1, P0, P2.

**Rules for the product**
- Every concurrent update of a shared resource happens inside a critical section (lock, transaction or atomic operation).
- Always acquire locks in a fixed global order (breaks circular wait).
- Operations that need several resources reserve them all at once or with a timeout (breaks hold and wait / allows recovery).
- No wait is indefinite: locks with a time limit and retry.

**Artifacts**
- Resource allocation/wait graph.
- Banker's algorithm table (maximum, allocated, need, available) and safe sequence.
- Concurrency test that reproduces and eliminates the race condition.

## 05 - Main memory management (source: general knowledge)
**Key concepts**
- Contiguous allocation: First-Fit (first sufficient, fast), Best-Fit (smallest sufficient, tiny holes), Worst-Fit (largest).
- External fragmentation (separate holes; compaction; avoided with paging) vs. internal fragmentation (waste inside the block; last page; smaller pages).
- Paging: frames and pages of equal size, page table, address = page + offset, no external fragmentation. Segmentation: variable segments (code, data, stack), (segment, offset), with external fragmentation.
- Translation: page = addr ÷ size; offset = addr mod size; physical = frame × size + offset. Ex.: 4096 B, addr 10000 → page 2, offset 1808; frame 3 → 14096.
- Case: holes 100/500/200/300/600 and processes 212/417/112/426: First-Fit leaves 426 with no place; Best-Fit places all four.

**Rules for the product**
- To allocate fixed-capacity resources (space, seats, slots), document the allocation policy and measure the resulting waste.
- Prefer fixed-size blocks when external fragmentation is a problem.

**Artifacts**
- First-Fit vs. Best-Fit simulation table.
- Address translation computation.

## 06 - Virtual memory, demand paging and page replacement (source: general knowledge)
**Key concepts**
- Virtual memory: processes larger than RAM, only the necessary pages, own logical space, swap.
- Demand paging: valid/invalid bit; page fault: trap → verify legality → free or victim frame → read from disk → update the table and restart the instruction.
- Replacement: FIFO (Belady's anomaly), Optimal (minimum, not realizable, reference), LRU (good performance). Reference string 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 with 3 frames: FIFO 15, LRU 12, OPT 9.
- Thrashing: more time paging than executing; avoided by limiting multiprogramming or with a working set.
- EAT = (1 − p)·tmem + p·tfault; 200 ns, 8 ms, p = 0.001 → 8199.8 ns (~41× slower).

**Rules for the product**
- Limited-capacity caches with a declared LRU (not FIFO) eviction policy.
- Measure the cache hit rate and compute the effective access time with the EAT formula; define a miss-rate target.
- Limit job concurrency according to available memory to avoid thrashing.

**Artifacts**
- FIFO/LRU/OPT fault simulation over an access trace.
- EAT computation with the measured miss rate.

## 07 - Input/output and mass storage (source: general knowledge)
**Key concepts**
- I/O: polling (wastes CPU), interrupts (free the CPU), DMA (blocks directly to memory, large volumes); the driver hides differences.
- Disk: platters, tracks, sectors, cylinders, arm. Access = seek + rotational latency + transfer.
- Latency = ½ × (60 000 ms / RPM); 7200 RPM → 8.33 ms/revolution, 4.17 ms; example 4 + 4.17 + 0.1 ≈ 8.27 ms.
- Scheduling (head 53, queue 98,183,37,122,14,124,65,67): FCFS 640, SSTF 236 (starvation), SCAN 236, C-SCAN more uniform wait.

**Rules for the product**
- Prefer event notifications (interrupts, webhooks, callbacks) over continuous active polling.
- Transfer large files in blocks/streaming without occupying the main thread.
- Group and order I/O operations to reduce random access.

**Artifacts**
- Storage access time computation.
- Comparison table of total movement per scheduling algorithm.

## 08 - File system: structure and implementation (source: general knowledge)
**Key concepts**
- File: name, type, size, permissions, dates, location; operations create, open, read, write, close, delete; metadata in the FCB/inode.
- Directories: single level, two level, tree (`/home/usuario/...`); links; read/write/execute permissions.
- Allocation: contiguous (fast, external fragmentation), linked (no external frag., slow direct access; FAT), indexed (index block; multilevel inodes).
- Inode with 4 KB blocks and 4 B pointers: 1024 pointers/block; 12 direct = 48 KB; (12 + 1024 + 1024²) × 4096 ≈ 4 GB.
- SOSM SimpleFileSystem: createFile, writeFile, readFile, deleteFile; file and free-block table; 10 KB in 4 KB blocks = 3 blocks, 2 KB of internal fragmentation.

**Rules for the product**
- Files uploaded by users with metadata (name, type, size, dates, owner, location) stored separately from the content.
- Explicit read/write permissions per file or folder.
- Deleting a file frees its blocks/storage and its index entry (no orphans).
- Declare a maximum file size limit.

**Artifacts**
- Maximum file size and occupied blocks computation.
- Design of the file metadata table.
- create/write/read/delete tests that verify space is freed.

## Application to the MVP
The course covers the internal operation of the OS, not application development, and all of its content is general knowledge; even so, several ideas translate into rules for the application:
1. All state shared under concurrency (counters, balances, inventory) protected with a lock, transaction or atomic operation; a concurrent test that verifies the exact result.
2. Avoid deadlocks: a fixed global lock acquisition order, reserve resources at once and use timeouts; no indefinite waits.
3. Background jobs with a declared queue policy, aging if priorities are used, and wait and turnaround time metrics.
4. Long operations outside the UI/request thread; estimate with Amdahl before parallelizing.
5. Caches with LRU eviction, a measured hit rate and a computed effective access time (EAT).
6. Prefer events/webhooks over continuous polling; transfer large files by streaming.
7. User files with separate metadata, explicit permissions, a size limit and complete space release on delete.
8. Isolation between users: no user accesses another's data; the application runs without elevated privileges.
