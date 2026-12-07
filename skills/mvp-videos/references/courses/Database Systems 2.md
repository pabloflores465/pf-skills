# Database Systems 2

Videos: 11. Name in the specs: Database Systems 2.

## 01 - DB1 review and relational algebra
*Spec:* `specs/Database Systems 2 - 01 - DB1 review and relational algebra.json` · Source: class slides

### DB1 review and ==relational algebra==
*The behind operators SQL · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 1</sub>
> Narration: Database systems two review. Topic: database one review and relational algebra. We will look at the operators behind every S Q L query. Then, three exam-style questions and an applied case.

### Quick DB1 review
- **DBMS:** software that manages the database and protects integrity
- **Keys:** primary, foreign and unique guarantee identity and relationships
- **Transactions:** ACID properties: atomicity, consistency, isolation, durability
- **Normalization:** remove redundancy · **Indexes:** speed up searches
- **Trigger, procedure and function:** logic stored inside the database
*These ideas are the foundation of all of DB2.*
> Narration: First, a review of what we saw in database one. The D B M S is the software that manages the database and protects integrity. Keys, primary, foreign and unique, provide identity and relationships. Transactions meet the A C I D properties. Normalization removes redundancy, indexes speed up searches, and triggers, procedures and functions store logic inside the database. All of this is the foundation of DB2.

### What is relational algebra?
- A **formal and procedural** language proposed by Codd
- Each operation takes relations and returns **another relationship**
- That is why operations can be **chained** (closure)
- SQL is internally translated into relational algebra
- The **optimizer** rewrites that expression to make it cheaper
> Narration: Relational algebra is a formal and procedural language proposed by Codd. Each operation takes relations and returns another relation, and that is why they can be chained. When you write S Q L, the manager translates it into relational algebra, and the optimizer rewrites that expression so it is cheaper to execute.

### Basic operators and their SQL
| Operator | symbol | What it does | SQL |
|---|---|---|---|
| Selection | σ | Filter rows | WHERE |
| projection | π | Choose columns | SELECT DISTINCT |
| Rename | ρ | Changes names | AS |
| Union | ∪ | Rows from A or B | UNION |
| Difference | − | In A and not in B | EXCEPT |
| Cartesian product | × | All combinations | CROSS JOIN |

*Note:* There are six **basic** ones: all the others are derived from them.
> Narration: There are six basic operators. Selection, sigma, filters rows, like where. Projection, pi, chooses columns and removes duplicates. Rename, rho, is equivalent to as. Union joins rows from A or B, and difference keeps those from A that are not in B. The Cartesian product generates all combinations. With these six, all the others can be derived.

### Derived operators
| Operator | What it does | SQL Equivalent |
|---|---|---|
| Intersection ∩ | Rows in both relations | INTERSECT |
| Natural join ⋈ | Joins by attributes with the same name | JOIN ... ON |
| Theta-join | Selection over a Cartesian product | JOIN ... ON cond |
| Semijoin ⋉ / Antijoin ▷ | Rows of A with or without a match in B | EXISTS / NOT EXISTS |
| Division ÷ | Those related to ALL | Double NOT EXISTS |
> Narration: Derived operators are built from the basic ones. Intersection: rows in both. Natural join joins by attributes with the same name. Theta join is a selection over a Cartesian product. Semijoin and antijoin return rows of A that do, or do not, have a match in B, and they are equivalent to exists and not exists. And division answers all-questions: for example, students who take every subject in a degree.

### From SQL to algebra
```
-- SQL
SELECT nombre_alumno, nombre_apoderado
FROM Alumno a JOIN Apoderado p
  ON a.id_apod = p.id
WHERE a.grado = 5;

-- Relational algebra
π nombre_alumno, nombre_apoderado (
  σ grado=5 ( Alumno ⋈ id_apod=id Apoderado )
)
```
*Note:* A JOIN is a **selection over a Cartesian product**; the SELECT is the projection.
> Narration: Let's look at the class example: students with their guardians. In S Q L, a join with a condition and a where. In algebra, it is a projection of names over a selection of grade five, over the join of student with guardian. Remember: a join is a selection over a Cartesian product.

### How algebra optimizes
**Optimizer rules**
- Push the selection before the join
- Project early: fewer columns
- Join is commutative and associative: pick the best order
- Cascaded selections can be split
**Why it matters**
*The result is the same: only the cost changes.*
> Narration: The optimizer uses algebraic properties. It pushes the selection before the join, projects early to carry fewer columns, and takes advantage of the join being commutative and associative to choose the cheapest order. The key idea: filter before joining. A join over a million rows is expensive, but if you first filter to five hundred, it works with very little. The result is the same, only the cost changes.

### Quiz: You need the students enrolled in ALL the courses of the degree. Which operator would you use?
- a) Union
- b) intersection
- c) Division
- d) Cartesian product
**Correct: c** — Division answers ALL-questions; in SQL it is a double NOT EXISTS.

### Quiz: Which expression is equivalent to SELECT name FROM Employee WHERE salary > 5000?
- a) π name (σ salary>5000 (Employee))
- b) σ name (π salary>5000 (Employee))
- c) π salary>5000 (Employee) ∪ name
- d) ρ name (Employee × salary)
**Correct: a** — First σ filters rows (WHERE) and then π chooses columns (SELECT).

### Quiz: Which optimization produces the same result but is more efficient?
- a) Run the full Cartesian product and filter at the end
- b) Filter each relation with σ before doing the join
- c) Project all columns before filtering
- d) Remove the join condition
**Correct: b** — Pushing the selection before the join reduces the rows that get joined.

### Case study
**Prompt:** A school in Guatemala has Student(id, name, grade, id_apod), Representative(id, name, tel) and Course. They ask for the **names of 5th grade students with their guardian's phone number**, and the students **with no registered guardian**. ==How do you express it in algebra?==
**Solution:**
- Filter first: `σ grade=5 (Student)` reduces the rows
- Join with proxy: `⋈ apod_id = id` and then `π name, tel`
- No guardian: **antijoin** `Student ▷ Guardian` (in SQL, NOT EXISTS)
- The optimizer reorders: selection before the join, projection early

### Exam summary
- Relational algebra: **closed** operations; SQL is translated into it
- Basics: **σ, π, ρ, ∪, −, ×**; the rest are derived
- **Join** = selection over a Cartesian product; **÷** = ALL-questions
- Optimize: **filter before joining** and project early
- Join is commutative and associative: the optimizer chooses the order
> Narration: For the exam: relational algebra has closed operations, and S Q L is translated into it. The basics are sigma, pi, rho, union, difference and product. Join is a selection over a Cartesian product, and division answers all-questions. Optimizing means filtering before joining and projecting early. Good luck on your private exam!

## 02 - Redo log and database logs
*Spec:* `specs/Database Systems 2 - 02 - Redo log and database logs.json` · Source: class slides

### ==Redo log== and database logs
*Oracle: durability, archiving and LogMiner · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 2</sub>
> Narration: Database systems two review. Topic: the redo log and database logs in Oracle. We will see how they guarantee durability, how they are archived and what Log Miner is for. Then, three questions and an applied case.

### How does the redo log work?
**change → Redo log buffer → LGWR → Redo log files**
- **change**: the user modifies data
- **Redo log buffer**: instance memory
- **LGWR**: write on COMMIT
- **Redo log files**: files on disk
*First to the log (sequential and fast), then to the datafiles: **write-ahead logging**.*
> Narration: The redo log records every change made to the data, so that confirmed changes can be redone if the instance fails. That guarantees the D in A C I D: durability. The change goes first to the redo log buffer, in memory. Then the L G W R process, the Log Writer, writes it to the redo log files on commit. It is written first to the log, which is sequential and fast, and then to the datafiles. This is called write ahead logging.

### Groups, members and log switch
- The files are used in a **circular** way: when one fills up, there is a log switch
- At least **2 groups**: one is written while the other is archived or waits for the checkpoint
- A group has several **identical members**, on different disks (multiplexing)
- If one member fails, LGWR continues with the others
- If no member of the next group works, the **instance halts**
> Narration: The redo log files are used in a circular way. When a group fills up, a log switch occurs and it moves to the next one; when it comes back to the first, it is overwritten. At least two groups are needed, so that while one is being written, the other can be filed or wait for the checkpoint. Each group has several identical members, ideally on different disks. If one fails, the others are used. But if all the members of the next group are unavailable, the instance stops.

### States of a redo group
| State | Meaning |
|---|---|
| CURRENT | LGWR is writing here |
| ACTIVE | Still needed to recover the instance |
| INACTIVE | Can now be reused |
| UNUSED | never written |

*Note:* The group becomes INACTIVE when the checkpoint has already written the blocks it protected to disk.
> Narration: A group goes through four states. Current: it is where L G W R writes now. Active: still needed for instance recovery. Inactive: it can now be reused. And unused: it has never been written. A group becomes inactive when the checkpoint has already written the blocks it protected to disk.

### ARCHIVELOG versus NOARCHIVELOG
**ARCHIVELOG**
- The ARCn process copies every full group
- Point-in-time recovery
- Hot backups and standby
- Costs space and administration
**NOARCHIVELOG**
- The redo is overwritten without being copied
- Protects only against instance failure
- Does not protect against disk loss
- Acceptable in testing, not in critical production
*A bank or a critical system always runs in ARCHIVELOG.*
> Narration: In archivelog mode, the A R C n process copies every full group to an archived redo log before reusing it. It allows point-in-time recovery, hot backups and standby. The cost is space and administration. In noarchivelog, the redo is overwritten without being copied. It only protects against instance failure, not against losing a disk. A bank or a critical system always uses archivelog.

### Redo versus Undo
**Redo**
- Durability (the D in ACID)
- forward recovery
- Applied after a failure
**undo**
- Atomycity: rollback
- Consistent reads (MVCC)
- Stores the previous value
*Other logs: alert log, trace, listener, audit trail. In MySQL: binlog, error, general and slow query.*
> Narration: Do not confuse redo with undo. Redo redoes confirmed changes: it provides durability and forward recovery. Undo undoes unconfirmed changes: it provides atomicity through rollback, and consistent reads. There are other logs: the alert log, trace files, the listener log and the audit trail. In MySQL there are the binlog, the error log, the general log and the slow query log.

### Log Miner: reading the redo with SQL
```
SELECT sql_redo, sql_undo
FROM v$logmnr_contents
WHERE table_name = 'CUSTOMERS';

-- Without a dictionary it looks like this:
insert into "UNKNOWN"."OBJ# 45522"
  ("COL 1", "COL 2")
values (HEXTORAW('45465f4748'), ...);
```
*Note:* It is used for **auditing**, undoing a logical error and replication. It needs a **dictionary** to translate IDs into names.
> Narration: Log Miner is a utility for reading the redo and the archived log using S Q L. It queries the v dollar logmnr contents view, with the sql redo and sql undo columns. It is used for auditing, for undoing a logical error and for replication. It needs a dictionary to translate identifiers into names; without one, it looks like the slide: unknown, obj number, and values in hexadecimal.

### Quiz: A bank cannot lose any confirmed transaction, even if a disk fails. Which configuration does it choose?
- a) NOARCHIVELOG with a single group
- b) NOARCHIVELOG with large files
- c) ARCHIVELOG with a single member per group
- d) ARCHIVELOG with members multiplexed on different disks
**Correct: d** — ARCHIVELOG allows point-in-time recovery; multiplexing protects against disk failure.

### Quiz: A user ran a wrong DELETE and committed it. Which tool helps to view and revert those changes?
- a) Log Miner reading the archived redo log
- b) The listener log
- c) The buffer pool
- d) A group in UNUSED state
**Correct: a** — Log Miner shows SQL_REDO and SQL_UNDO: with SQL_UNDO the logical error can be reverted.

### Quiz: The disk where the redo is archived filled up and the database froze. What happened?
- a) The datafiles were corrupted
- b) The users lost their privileges
- c) The full group cannot be archived and LGWR cannot reuse it
- d) The undo was deleted automatically
**Correct: c** — In ARCHIVELOG a group is not reused until it is archived: that is why space must be monitored.

### Case study
**Prompt:** A Guatemalan cooperative runs Oracle with **2 redo groups**, **1 member each**, in **NOARCHIVELOG**. A disk fails and they lose the transactions from the last week. ==What changes do you propose?==
**Solution:**
- Switch to **ARCHIVELOG**: ARCn copies every full group
- **Multiplex** the redo: 2 or more members per group, on different disks
- Periodic backups + archived redo = point-in-time recovery
- **Monitor** the archive space (OEM): if it fills up, the database freezes
- Balanced redo size: neither too many log switches nor slow recovery

### Exam summary
- **Redo** = redo what is confirmed (durability); **undo** = undo what is not confirmed
- Buffer → **LGWR** → redo files, on COMMIT (write-ahead)
- At least **2 groups**, circular; members multiplexed on different disks
- **ARCHIVELOG**: point-in-time recovery and hot backups
- **Log Miner**: reads redo with SQL (SQL_REDO, SQL_UNDO)
> Narration: For the exam: redo redoes what is confirmed and provides durability, while undo undoes what is not confirmed. The change goes from the buffer to L G W R and to the redo files on commit. At least two circular groups are needed, with members multiplexed on different disks. Archivelog allows point-in-time recovery, and Log Miner reads the redo with S Q L. Good luck on your private exam!

## 03 - Pages, blocks, extents, segments and ROWID
*Spec:* `specs/Database Systems 2 - 03 - Pages, blocks, extents, segments and ROWID.json` · Source: class slides

### Blocks, extents, segments and ==ROWID==
*Logical storage in Oracle · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 3</sub>
> Narration: Database systems two review. Topic: pages, blocks, extents, segments and rowid in Oracle. We will see how storage is organized, how free space is reserved and how a row is located. Then, three questions and an applied case.

### Logical storage hierarchy
**Tablespace → Segment → Extend → data block**
- **Tablespace**: logical container
- **Segment**: an entire object
- **Extend**: contiguous blocks
- **data block**: minimum I/O unit
*The tablespace maps to one or more **datafiles** (physical). Typical block: **8 KB** in Oracle, **16 KB** in InnoDB.*
> Narration: From largest to smallest: the tablespace is a logical container that maps to one or more datafiles. Inside there are segments: a segment is all the extents of an object, such as a table, an index or the undo. An extent is a set of contiguous blocks that is allocated at once. And the data block, or page, is the minimum input and output unit. In Oracle it is usually eight kilobytes, and in InnoDB, sixteen.

### Why read by pages?
- **Principle of locality:** if I query one piece of data, I will soon request a nearby one
- The **whole page** is read and left in cache (buffer cache)
- Fewer disk accesses, more hits in memory
- Not to be confused with web pagination of "20 at a time"
*Page size is a compromise with the hardware.*
> Narration: Why read by pages? Because of the principle of locality: if I query one piece of data, it is very likely that I will soon query a nearby one. So the whole page is read and left in cache. That means fewer disk accesses. And do not confuse this with web pagination, twenty at a time: here we are talking about how storage is divided.

### Format of a data block
| Part | Content |
|---|---|
| Header | Block address and segment type |
| table directory | Which tables have rows in the block |
| row directory | Address of each row (2 bytes per row) |
| Free space | Free space for inserts and updates |
| Row data | The rows themselves |

*Note:* The first three are the **overhead** (~84 to 107 bytes). The row directory **is not reclaimed** when rows are deleted.
> Narration: A block has a header with its address and type, a table directory that indicates which tables have rows there, and a row directory with the address of each row, two bytes per row. Then comes the free space and the row data. The first three parts are the overhead. And note what was said in class: the row directory space is not reclaimed when rows are deleted.

### PCTFREE versus PCTUSED
**PCTFREE (10)**
- % of the block kept free
- When it reaches 100 − PCTFREE, it accepts no more INSERTs
- Table that hardly changes: low PCTFREE
- Rows that grow: high PCTFREE
**PCTUSED (40)**
- The block accepts INSERTs again
- When its usage drops below this %
- Only in manual administration (MSSM)
- ASSM uses bitmaps and ignores PCTUSED
*Example: PCTFREE 20 and PCTUSED 40 inserts up to 80%, and reopens below 40%.*
> Narration: Pctfree is the percentage of the block reserved for future updates; by default, have. When it reaches one hundred minus pctfree, the block stops accepting inserts. If the table is hardly updated, low pctfree; if the rows grow, high. Pctused, forty by default, indicates when the block accepts inserts again: when its usage drops below that percentage. It only applies with manual administration. With A S S M, the automatic and recommended mode, bitmaps are used and pctused is ignored. Example: with pctfree twenty and pctused forty, inserts go up to eighty percent, and it reopens when usage drops below forty.

### Row migration versus row chaining
**Row migration**
**Row chaining**
*Reorganizing (MOVE, SHRINK SPACE) changes the rowids and invalidates indexes.*
> Narration: Row migration: an update makes the row grow and it no longer fits, so it moves to another block and leaves a pointer. That costs more input and output, and it is reduced with an adequate PCT-free. Row chaining: the row is larger than a whole block, and it is split across several chained blocks. Reorganizing with alter table move or shrink space compacts, but it changes the rowids and invalidates the indexes, which must be rebuilt.

### Anatomy of the extended ROWID
1. **OOOOOO · object** — data object number (segment)
2. **FFF · file** — relative datafile
3. **BBBBBB · block** — block within the file
4. **RRR · row** — position in the row directory
> Narration: The rowid is the physical address of a row and the fastest path to reach it. Oracle B tree indexes store the key value and its rowid. The extended format has eighteen characters in base sixty-four. Six characters for the object, three for the file, six for the block and three for the row within the block. For example, A A A P e c, A A F, A A A A B S, A A A: object A A A P e c, file five, block eighty-two, row zero.

### When the ROWID is not useful
- **IOT** (index-organized): rows live in the index; they use a logical rowid (UROWID)
- If the row moves (MOVE, shrink, export/import) the rowid **changes**
- **Never** use the rowid as a permanent key in the application
- **MySQL InnoDB:** there is no physical rowid; the clustered index is the **PK**
- Without a PK, InnoDB creates a hidden 6-byte DB_ROW_ID
> Narration: The rowid does not always apply. In index-organized tables, rows live in the index and move, so they use a logical rowid called U ROWID, based on the primary key. And when the row moves, the rowid changes: that is why it should never be used as a permanent key in the application. In MySQL InnoDB there is no physical rowid: the table is organized by the primary key, and if none exists, InnoDB creates a hidden six-byte identifier.

### Quiz: An employees table receives many UPDATEs that length in the rows (comments, addresses). Which adjustment reduces row migration?
- a) Lower PCTFREE to 0
- b) Raise PCTFREE to reserve more space
- c) Raise PCTUSED to 99
- d) Use smaller blocks
**Correct: b** — A high PCTFREE leaves room for rows to grow without migrating to another block.

### Quiz: A programmer stored each client's ROWID as a key in another application. After an ALTER TABLE MOVE, what happens?
- a) The rowids are still valid
- b) Only those of deleted rows change
- c) The rowids are duplicated
- d) The rowids change and the references are broken
**Correct: d** — MOVE relocates the rows: the ROWID changes. Use the PK as the key, not the ROWID.

### Quiz: In the extended ROWID, what does the BBBBBB part identify?
- a) The data object
- b) The relative datafile
- c) The block within the file
- d) The row within the block
**Correct: c** — Order: object (6), file (3), block (6), row (3).

### Case study
**Prompt:** A Guatemalan bank has a **transactions** table with daily inserts and almost **no UPDATEs**, and a **clients** table whose rows grow often. The queries do many disk reads. ==Which block parameters do you recommend?==
**Solution:**
- **transactions:** low PCTFREE (e.g. 5): more rows per block, less I/O
- **clients:** high PCTFREE (e.g. 25): avoids row migration when they grow
- Use **ASSM** (bitmaps): PCTUSED is ignored and it is managed automatically
- More rows per block = more **locality** hits in the buffer cache
- If there is MOVE or SHRINK: **rebuild indexes** because the rowids change

### Exam summary
- Tablespace → segment → extent → **data block** (minimum I/O unit)
- Pages for **locality**: the whole block is read and cached
- **PCTFREE** reserves for updates; **PCTUSED** reopens inserts; ASSM automates them
- **ROWID** = object + file + block + row; changes if the row moves
- InnoDB: no physical rowid, the clustered index is the **PK**
> Narration: For the exam: tablespace, segment, extent and data block, which is the minimum input and output unit. Reads are by pages because of the principle of locality. Pctfree reserves space for updates, pctused reopens inserts, and A S S M automates them. The rowid is object, file, block and row, and it changes if the row moves. In InnoDB there is no physical rowid: the clustered index is the primary key. Good luck on your private exam!

## 04 - Physical storage and MySQL storage engines (InnoDB)
*Spec:* `specs/Database Systems 2 - 04 - Physical storage and MySQL storage engines (InnoDB).json` · Source: class slides

### MySQL: ==storage engines== and InnoDB
*Layers, buffer pool, redo, doublewrite and engines · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 4</sub>
> Narration: Database systems two review. Topic: physical storage and My S Q L storage engines, with emphasis on InnoDB. Then, three exam-style questions and an applied case.

### MySQL layer architecture
**client → Server layer → storage engine → Files**
- **client**: connection and SQL queries
- **Server layer**: parser, optimizer, cache, security
- **storage engine**: InnoDB, MyISAM, MEMORY…
- **Files**: data on disk
*MySQL processes the SQL; the **engine** handles storage. It is **pluggable**: it is chosen per table.*
> Narration: A logical table, with rows and columns, is independent of how it is physically stored in files and pages. My S Q L uses layers. The server layer handles connections, parser, optimizer, cache and security. Below, a pluggable storage engine stores and reads the data. This separates concerns: My S Q L processes the S Q L, and the engine handles storage. And a different engine can be chosen per table.

### InnoDB: the default engine
- Default since MySQL **5.5**
- **ACID** transactions, row locking and **MVCC**
- **Foreign keys** and referential integrity
- **Clustered** index on the primary key
- Automatic **crash recovery** with redo log
*Isolation levels and locks are handled by InnoDB, not by the MySQL layer.*
> Narration: InnoDB is the default engine since version five point five. It offers A C I D transactions, row locking, M V C C, foreign keys, a clustered index on the primary key and automatic crash recovery. An important detail: isolation levels and locks are handled by InnoDB, not by the My S Q L layer.

### Internal components of InnoDB
| components | What it does |
|---|---|
| Buffer pool | In-memory cache of data and index pages |
| Redo log | Records changes for recovery (ib_logfile0 and 1) |
| Undo log | Previous values: rollback and MVCC |
| Doublewrite buffer | Prior copy of the page to avoid torn pages |
| OS integration | O_DIRECT, fsync, asynchronous I/O |
> Narration: The buffer pool is the in-memory cache of data and index pages; dirty pages are written to disk later, automatically. The redo log records changes for recovery, in two files that rotate, like the Oracle idea. The undo log stores previous values for rollback and M V C C. The doublewrite buffer is a prior copy of the page. And it integrates with the operating system through direct, fsync and asynchronous input and output.

### Why doublewrite if there is already redo?
**problem**
**Solution**
*Redo is not enough: it needs a complete page on which to apply the changes.*
> Narration: A typical question: if redo already exists, what is doublewrite for? Because if the disk fails halfway through writing a sixteen-kilobyte page, it is left half done, neither old nor new. InnoDB first writes the page to the doublewrite area, and on recovery it takes the complete copy from there. Redo is not enough, because it needs a complete page on which to apply the changes.

### Other storage engines
| Engine | Features | Use |
|---|---|---|
| MyISAM | No transactions or FK; table locking | Legacy, read-only |
| MEMORY | InRAM; volatile | Temporary cache |
| CSV | Plain-text .csv file | Data exchange |
| ARCHIVE | Compressed; only INSERT and SELECT | Logs and historical data |
| BLACKHOLE | Discards what is written (it stays in the binlog) | Replication relay |

*Note:* **MariaDB** is a fork created by Monty Widenius when Oracle bought Sun and MySQL.
> Narration: Other engines. My I S A M: no transactions or foreign keys, table locking, fast for reads; it is legacy. Memory: everything in R A M, volatile, for temporary data and cache. C S V stores data in plain text for exchange. Archive compresses and only allows insert and select, ideal for historical data. And blackhole discards what is written, although it stays in the binlog, useful as a replication relay. Maria D B is a fork of My S Q L, created by Monty Widenius when Oracle bought Sun and My S Q L.

### Choosing the engine per table
```
CREATE TABLE pagos (
  id INT PRIMARY KEY,
  monto DECIMAL(10,2)
) ENGINE = InnoDB;

CREATE TABLE sesiones_tmp (
  token CHAR(32) PRIMARY KEY,
  usuario INT
) ENGINE = MEMORY;

SHOW ENGINES;
```
*Note:* The engine defines **transactionality, locks, durability and performance**: choose it according to use.
> Narration: This is how the engine is chosen per table. Payments go in InnoDB, because they need transactions and durability. Temporary sessions can go in memory, because they are volatile and fast. Show engines lists the available engines. The conclusion: the engine defines transactionality, locks, durability and performance, and it is chosen according to use.

### Quiz: A payments app needs transactions, foreign keys and crash recovery. Which engine does it use?
- a) InnoDB
- b) MyISAM
- c) MEMORY
- d) BLACKHOLE
**Correct: a** — Only InnoDB offers ACID, FK, row locking and crash recovery among these.

### Quiz: A power outage interrupts the writing of a 16 KB page halfway. Which mechanism repairs it?
- a) The binlog
- b) The slow query log
- c) The query cache
- d) The doublewrite buffer
**Correct: d** — The complete copy is taken from doublewrite; the redo is applied to a complete page.

### Quiz: You want to store historical logs, with only INSERT and SELECT, using the least space. Which engine?
- a) CSV
- b) InnoDB with indexes on everything
- c) ARCHIVE
- d) MEMORY
**Correct: c** — ARCHIVE compresses and only allows INSERT and SELECT: ideal for historical data.

### Case study
**Prompt:** An online store uses **MyISAM** in all its tables. After a power outage, one order was left without its detail lines, and in high season the queries block each other. ==What do you fix and how?==
**Solution:**
- Migrate orders and details to **InnoDB**: transactions and rollback
- **Row** locking (not table locking) and MVCC: fewer blocks between queries
- **Foreign keys** detail → order for integrity
- **Redo log + doublewrite**: crash recovery
- Leave **MEMORY** for sessions and **ARCHIVE** for historical data

### Exam summary
- MySQL = server layer + **storage engine** pluggable per table
- **InnoDB**: ACID, row locking, MVCC, FK, clustered by PK
- Buffer pool · redo · undo · **doublewrite** (avoids torn pages)
- MyISAM, MEMORY, CSV, ARCHIVE, BLACKHOLE: each with its use
- **MariaDB**: MySQL fork by Monty Widenius
> Narration: For the exam: My S Q L has a server layer and a storage engine pluggable per table. InnoDB provides A C I D, row locking, M V C C, foreign keys and clustering by primary key. Its pieces are buffer pool, redo, undo and doublewrite, which avoids torn pages. Each engine has its uses. And Maria D B is a fork of My S Q L. Good luck on your private exam!

## 05 - System tables, data dictionary and DUAL
*Spec:* `specs/Database Systems 2 - 05 - System tables, data dictionary and DUAL.json` · Source: class slides

### System tables and the ==data dictionary==
*Metadata, USER, ALL, DBA and V$ views, and the DUAL table · 3 questions and a case*
<sub>Database Systems 2 · Topic 5</sub>
> Narration: Database systems two review. Topic: system tables, the data dictionary and the dual table. We will see what metadata stores and how it is queried in Oracle and in My S Q L. Then, three questions and an applied case.

### What is the data dictionary?
- Tables and views with the **metadata**: data about data
- It stores tables, columns, indexes, users, privileges and statistics
- It is maintained by the DBMS every time you run **DDL**
- For the user it is **read-only**: changing it by hand can corrupt the database
- Codd's rule 4: **relational online catalog**, queryable with the same SQL
> Narration: The data dictionary is the tables and views with the metadata, that is, data about data: tables, columns, indexes, users, privileges and statistics. It is maintained by the D B M S every time you run D D L, and for the user it is read-only; modifying it by hand can corrupt the database. It fulfills Codd's rule four: an online, relational catalog that is queried with the same S Q L.

### What is the metadata for?
1. **Optimize** — statistics guide the execution plan
2. **Validate yourself** — does the table or column exist?
3. **Protect** — privileges and security
4. **Discover** — tools read the structure
5. **Invalidate yourself** — recompile dependents if an object changes
> Narration: Metadata solves several things. Optimize: statistics guide the optimizer to choose the plan. Validate: check whether the table or column exists. Protect: manage privileges and security. Discover: tools read the database structure. And invalidate: if an object changes, the dependents are recompiled.

### View prefixes in Oracle
| Prefix | What it shows |
|---|---|
| USER_ | Objects I own |
| ALL_ | Objects I have access to |
| DBA_ | The entire database (requires privileges) |
| V$ | Dynamic views: instance state in memory |

*Note:* Examples: `USER_TABLES`, `ALL_TABLES`, `DBA_USERS`, `V$LOG`, `V$LOGFILE`, `V$SESSION`.
> Narration: In Oracle, the prefixes indicate the scope. User underscore: the objects I own. All: the objects I have access to. D B A: the whole database, and it requires privileges. And those that start with v dollar are dynamic performance views: they show the instance state in memory, such as sessions, locks and the redo, with v dollar log and v dollar logfile.

### TimesTen system tables
| table | Content |
|---|---|
| SYS.TABLES | Tables; NUMTUPS = number of rows |
| SYS.COLUMNS | Columns of each table |
| SYS.VIEWS | Defined views |
| SYS.COL_STATS | Per-column statistics: distinct, nulls, min and max |
| SYS.ALL_DEPENDENCIES | Which object depends on which |

*Note:* TimesTen is Oracle's **in-memory** relational database.
> Narration: In class we saw TimesTen, Oracle's in-memory relational database. Its system tables: sys tables, with the numtups field, which is the number of rows; sys columns and sys views. Sys col stats stores per-column statistics, such as distinct values, nulls, minimum and maximum, which the optimizer uses. And sys all dependencies says which object depends on which: a view or procedure depends on a table, and the system uses it to invalidate and recompile.

### The DUAL table and catalog queries
```
-- DUAL: 1 fila, 1 columna (DUMMY = 'X'), de SYS
SELECT SYSDATE FROM dual;
SELECT mi_funcion(5) FROM dual;

-- Mis tablas (Oracle)
SELECT table_name FROM user_tables;

-- MySQL: information_schema
SELECT table_name, table_rows
FROM information_schema.tables
WHERE table_schema = 'tienda';
```
*Note:* MySQL allows `SELECT NOW();` without FROM; DUAL exists for compatibility. Other schemas: **performance_schema**, **mysql**, **sys**.
> Narration: Dual is a table with one row and one column, dummy equal to X, from the sys user. In Oracle it is used to evaluate expressions or functions that do not need a table, such as select sysdate from dual. To see my tables, user tables. In My S Q L, the standard catalog is information schema. There are also performance schema, mysql and sys. And in My S Q L you can do select now without from; dual exists for compatibility.

### Quiz: A DBA wants to list ALL the tables in the Oracle database, from any user. Which view do they want?
- a) USER_TABLES
- b) DBA_TABLES
- c) ALL_TABLES
- d) V$LOG
**Correct: b** — DBA_ shows the entire database (with privileges); USER_ only your own and ALL_ what is accessible.

### Quiz: A developer needs to see which sessions are active right now in the instance. Where do they look?
- a) USER_TABLES
- b) DUAL
- c) The clients table
- d) V$SESSION
**Correct: d** — V$ views are dynamic: they reflect the instance state in memory.

### Quiz: A table is modified and a view that depended on it becomes invalid. Which metadata lets the system detect it?
- a) COL_STATS
- b) DUAL
- c) ALL_DEPENDENCIES
- d) The binlog
**Correct: c** — ALL_DEPENDENCIES records which object depends on which, to invalidate and recompile.

### Case study
**Prompt:** A Guatemalan company migrates from Oracle to MySQL. Its audit script uses `SELECT SYSDATE FROM dual` and queries `USER_TABLES` and `DBA_USERS`. ==How do you adapt it and what precautions do you take?==
**Solution:**
- Date: `SELECT NOW();` without FROM (DUAL works for compatibility)
- Tables: `information_schema.tables` filtering by **table_schema**
- Users and privileges: **mysql** database (users) and information_schema
- Instance state (previously V$): **performance_schema** and **sys**
- Only **read** the catalogue; never modify it by hand

### Exam summary
- Dictionary = **metadata** maintained by the DBMS; read-only
- Codd rule 4: online catalog queryable with **SQL**
- **USER_** mine · **ALL_** accessible · **DBA_** everything · **V$** dynamic
- **DUAL**: 1 row, 1 column, to evaluate expressions in Oracle
- MySQL: **information_schema**, performance_schema, mysql, sys
> Narration: For the exam: the dictionary is the metadata maintained by the D B M S, read-only, and it fulfills Codd's rule four. User is mine, all is accessible, D B A is everything, and v dollar is the dynamic views. Dual is a one-row table for evaluating expressions in Oracle. And in My S Q L, the catalog is information schema. Good luck on your private exam!

## 06 - NoSQL- why, types, CAP-BASE and document databases (+ self-study REST-SOAP-GraphQL-MEAN)
*Spec:* `specs/Database Systems 2 - 06 - NoSQL- why, types, CAP-BASE and document databases (+ self-study REST-SOAP-GraphQL-MEAN).json` · Source: class slides

### ==NoSQL==, CAP, BASE and document databases
*Plus REST, SOAP, GraphQL and MEAN · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 6</sub>
> Narration: Database systems two review. Topic: No S Q L, the CAP theorem, BASE, and document databases. We also review REST, SOAP, GraphQL and the MEAN stack. Then, three questions and an applied case.

### Why does NoSQL exist?
- Huge **volume** of data (big data) and **velocity**
- **Variety:** semi-structured or unstructured data
- **Flexible schema** that changes without heavy migrations
- **Horizontal scalability:** many cheap servers
- Global **high availability**
*Types: document, key-value, columnar, hierarchical, graph, time series.*
> Narration: NoSQL arises from needs that the relational model solves poorly or expensively: huge data volume, velocity, variety of semi-structured data, flexible schema, horizontal scalability with many cheap servers, and global high availability. The types are: document, key value, columnar, hierarchical, graph and time series.

### ACID versus BASE and the CAP theorem
**ACID (relational)**
- Atomicity, Consistency, Isolation, Durability
- Vertical scaling
- Fixed schema, joins
**BASE (NoSQL)**
- Basically Available
- soft state
- eventual consistency
- Horizontal scaling
***CAP:** when there is a network partition (P), you choose between **Consistency** and **Availability**.*
> Narration: Many NoSQL databases relax ACID in favor of availability and scalability. Their model is called BASE: basically available, soft state and eventual consistency. The CAP theorem says that, in a distributed system, when a network partition occurs, you have to choose between consistency and availability. With nuances: Mongo, for example, already has transactions.

### SQL versus NoSQL
| Aspect | Relational | NoSQL |
|---|---|---|
| Scheme | Fixed | Flexible |
| Scaling | Vertical | Horizontal |
| Relationships | Joins | Embedded or aggregated data |
| Consistency | ACID | BASE (with nuances) |
| Ad hoc queries | Very powerful | More limited |

*Note:* There is no "best" one: **polyglot persistence** (Amazon uses several at once) or **hybrid** systems.
> Narration: Comparing: the relational one has a fixed schema, scales vertically, uses joins and guarantees A C I D, with very powerful ad hoc queries. NoSQL has a flexible schema, scales horizontally, embeds data, uses BASE with nuances and has more limited queries. Neither is the best overall. Amazon, for example, uses several at once: that is called polyglot persistence. There are also hybrid systems.

### Documents versus key-value
**Documents**
- JSON, BSON, XML, YAML
- Queries and indexes by field
- A unique _id per document
- MongoDB, CouchDB
**Key-value**
- Search is only by key
- You didn't want to over the value
- Very fast and simple
- Redis, DynamoDB
*In document databases **there is no FK** with integrity enforced by the engine: the application maintains the reference.*
> Narration: A document database stores complete, self-describing documents, in J S O N, B S O N, X M L or Y A M L. The database understands the structure, so it can be queried and indexed by fields. Each document has a unique identifier, but there are no foreign keys with integrity enforced by the engine: the application maintains the references. In key value, on the other hand, the value is opaque: the database does not know what it contains, and search is only by key.

### Relational versus documents: comments
```
-- Relational: table + recursive joins
comment(id, post_id, parent_id,
        user, text)

// Documents: a single document per post
{ _id: 1, title: "Hello",
  comments: [
    { user: "ana", text: "Good",
      replies: [ { user: "luis", text: "Yes" } ] }
  ] }
```
*Note:* Documents: **a single read**. Cost: duplication and harder cross-collection queries.
> Narration: The comments example. In relational, a table is used with a key to the post and to the parent comment, and they are read with recursive joins. In documents, the post carries an array of nested comments, with their replies, and everything is obtained in a single read. The cost is duplication and the fact that cross-collection queries are difficult.

### Self-study: web services and MEAN
| Topic | Key idea |
|---|---|
| REST | Stateless architectural style; HTTP verbs = CRUD; JSON |
| SOAP | XML protocol: Envelope, Header, Body; WSDL contract |
| GraphQL | A single endpoint; the client requests only the fields it needs |
| MEAN | MongoDB + Express + Angular + Node.js: JSON end to end |

*Note:* REST: GET read, POST create, PUT replace, PATCH modify, DELETE delete. SOAP fits banking and government because of security and formal contracts.
> Narration: From self-study. REST is an architectural style, not a protocol: stateless, with HTTP verbs for crud, and usually J S O N. SOAP is a protocol based on X M L, with envelope, header and body, and a mandatory contract called W S D L; it is used in banking and government. GraphQL has a single endpoint, and the client requests exactly the fields it needs, avoiding fetching too much or too little. The MEAN stack is MongoDB, Express, Angular and Node dot J S: J S O N end to end, with a single language.

### Quiz: A global shopping cart system must keep accepting writes even if there is a network failure between data centers. What does it prioritize according to CAP?
- a) Immediate consistency, even if the service stops
- b) Availability, accepting eventual consistency
- c) Fixed schema with joins
- d) ACID transactions on a single server
**Correct: b** — With a network partition, it prioritizes availability (BASE, eventual consistency).

### Quiz: An app stores user profiles with different fields each and needs to search by any field in the profile. Which type of DB is suitable?
- a) Pure key-value, with the profile as an opaque value
- b) A relational table with 200 columns
- c) A shared spreadsheet
- d) Document, such as MongoDB
**Correct: d** — Flexible schema + queries and indexes by field = document database.

### Quiz: A bank integrates systems with formal contracts, security and transactions between companies. Which web service style fits best?
- a) GraphQL with one endpoint
- b) REST without a contract
- c) SOAP with WSDL
- d) CSV files by email
**Correct: c** — SOAP provides a WSDL contract, WS-* security and transactions: typical in banking and government.

### Case study
**Prompt:** A Guatemalan e-commerce startup wants to store a **catalog** with different attributes per product, very fast **carts**, and **billing** with strict integrity. ==What architecture do you propose?==
**Solution:**
- **Catalog:** **document** database (flexible schema, indexes by field)
- **Carts and sessions:** **key-value** (fast response by key)
- **Billing:** **relational** database (ACID, FK, SQL)
- It is **polyglot persistence** or a hybrid system, like Amazon
- API with **REST** and JSON; the team can use the **MEAN** stack

### Exam summary
- NoSQL: **volume, velocity, variety**, horizontal scaling, flexible schema
- **CAP:** with a partition you choose consistency or availability · **BASE** vs ACID
- **Documents:** the DB understands the content; **key-value:** opaque value
- Documents: not enforced FK; the application maintains the reference
- **REST** (JSON) · **SOAP** (XML, WSDL) · **GraphQL** · **MEAN**
> Narration: For the exam: No S Q L arises from volume, velocity and variety, with horizontal scaling and flexible schema. CAP forces a choice between consistency and availability, and BASE opposes A C I D. In documents the database understands the content, and in key value the value is opaque. REST uses J S O N, SOAP uses X M L with W S D L, GraphQL requests only the necessary fields, and MEAN is JavaScript end to end. Good luck on your private exam!

## 07 - MongoDB- CRUD, cursors, aggregations, indexes, atomicity and transactions
*Spec:* `specs/Database Systems 2 - 07 - MongoDB- CRUD, cursors, aggregations, indexes, atomicity and transactions.json` · Source: class slides

### ==MongoDB==: CRUD, aggregations and transactions
*Documents, indexes and atomicity · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 7</sub>
> Narration: Database systems two review. Topic: Mongo D B. We will look at its structure, the crud operations, cursors, the aggregation pipeline, indexes, and atomicity and transactions. Then, three questions and an applied case.

### MongoDB structure
| mongo | Equivalent to | Details |
|---|---|---|
| Database | Database | Group collections |
| Collection | table | Its documents can have different fields |
| Document | row | BSON, 16 MB maximum |
| field | Column | BSON types: Date, ObjectId, NumberLong… |
| _id | primary key | Mandatory, unique and immutable |

*Note:* If you don't provide `_id`, it generates a 12-byte **ObjectId**. It is the default index.
> Narration: Mongo is a document database oriented toward availability with replica sets, scalability with sharding, and structural flexibility. A database groups collections; a collection is like a table, but its documents can have different fields. A document is like a row, in B S O N format, a binary J S O N with more types, and with a maximum of sixteen megabytes. The _id field is mandatory, unique and immutable; if you don't provide it, a twelve-byte ObjectId is generated, and it is the default index.

### CRUD: create and read
```
db.inventory.insertOne({ item: "paper", qty: 25,
  status: "A", size: { h: 8, uom: "in" },
  tags: ["red", "blank"] })

db.inventory.find(
  { status: "A", qty: { $lt: 30 } },
  { item: 1, _id: 0 }
)

db.inventory.find({ "size.uom": "in" })
db.inventory.find({ tags: "red" })
```
*Note:* The second parameter of `find` = **projection**. Dot notation for subdocuments; a value on an array searches **inside** the array.
> Narration: To create, insert one or insert many. To read, find: the first parameter is the filter, and the second, the projection. Here, status A and quantity less than thirty, showing only item. With dot notation you want inside subdocuments, like size dot uom. And if the field is an array, searching for a value checks inside the array.

### CRUD: update and delete
```
db.inventory.updateOne(
  { item: "paper" },
  { $set: { "size.uom": "cm", status: "P" } }
)

db.inventory.updateMany(
  { qty: { $lt: 50 } }, { $inc: { qty: 10 } })

db.inventory.replaceOne(
  { item: "paper" }, { item: "paper", qty: 5 })

db.inventory.deleteMany({ status: "D" })
```
*Note:* **$set** modifies fields; **replaceOne** replaces the ENTIRE document (except `_id`): omitted fields disappear.
> Narration: To update, update one and update many, with operators like set and inc. Set modifies only the indicated fields. Replace one, on the other hand, replaces the complete document, except the _id, and the fields you don't include disappear. To delete, delete one and delete many.

### Main operators
| Type | Operators |
|---|---|
| Comparison | $eq $ne $gt $gte $lt $lte $in $nin |
| Logical | $and $or $not $nor |
| Arrays | $all $elemMatch $size |
| Update | $set $unset $inc $push $pull $addToSet |

*Note:* `find()` returns a **cursor**, not the documents: it is iterated with `forEach`, `hasNext`, `toArray`, and supports `sort`, `limit`, `skip`.
> Narration: The operators are grouped like this: comparison, such as gt, lt and in; logical, such as and and or; array, such as all, element match and size; and update, such as set, unset, inc, push and pull. Important: find returns a cursor, not the documents. It is iterated with for each, or with to array, and supports sort, limit and skip. Results arrive in batches and the cursor expires from inactivity, about ten minutes.

### Aggregation pipeline
```
db.orders.aggregate([
  { $match: { status: "A" } },
  { $group: { _id: "$cust_id",
              total: { $sum: "$amount" } } },
  { $sort: { total: -1 } },
  { $limit: 5 }
])

db.col.createIndex({ name: 1 })
db.col.createIndex({ ts: 1 },
  { expireAfterSeconds: 3600 })
```
*Note:* $match ≈ WHERE · $group ≈ GROUP BY · $project ≈ SELECT · $lookup ≈ LEFT JOIN · $unwind unwinds arrays.
> Narration: The aggregation pipeline chains stages. Match is equivalent to where, group to group by with sum or avg, sort sorts, project is the select, and limit trims. Lookup is equivalent to a left join between collections, and unwind arrays. This example sums the amount per customer and shows the five largest. Indexes are created with create index: one ascending, minus one descending. There are simple, compound, multikey on arrays, text, geospatial, hashed for sharding, and T T L, which expire documents.

### Atomicity and transactions
**By default**
- Includes subdocuments and arrays
- That is why **embedding** what changes together is recommended
- Fast, no coordination
**Multi-document**
- Since 4.0 (replica sets) and 4.2 (sharded)
- startTransaction, commit, abort
- They cost performance and coordination
*No complex joins: fast reads, but complex relationships are hard ($lookup limited, duplication).*
> Narration: By default, Mongo is atomic at the level of a single document, including its subdocuments and arrays. That is why embedding what must change together is recommended. Since version four point zero on replica sets, and four point two on sharded, there are multi-document transactions, with start transaction, commit and abort. They are not the default because of their performance and distributed coordination cost. And as both an advantage and a disadvantage: there are no complex joins, so reads are fast, but complex relationships become difficult.

### Quiz: replaceOne({item:"paper"}, {qty: 5}) is run on a document with item, qty, status and tags. What remains?
- a) Only qty = 5 and the _id
- b) item, status and tags intact and qty = 5
- c) Error: the $set operator is missing
- d) The document is deleted
**Correct: a** — replaceOne replaces the whole document (except _id); omitted fields disappear.

### Quiz: You need total sales per customer only for active orders, from highest to lowest. Which pipeline do you use?
- a) $sort, $match, $group
- b) $group, $limit, $unwind
- c) $lookup, $project, $set
- d) $match, $group, $sort
**Correct: d** — First filter ($match), then group with $sum ($group) and sort ($sort).

### Quiz: A transfer must subtract the balance from one account and add it to another, in different documents, all or nothing. What do you do?
- a) Two updateOne calls in a row, nothing more
- b) A multi-document transaction with commit and abort
- c) Create a TTL index
- d) Use replaceOne on both accounts
**Correct: b** — Two documents require a multi-document transaction (or redesigning to embed both).

### Case study
**Prompt:** An order app in Mongo stores orders with their lines embedded. Management asks for **total sold per department (only delivered orders)**, the **top 5**, and that **user sessions expire after an hour**. ==How do you solve it?==
**Solution:**
- `$match` with `status: "delivered"`
- `$unwind` of the **lines** and `$group` by department with `$sum`
- `$sort` descending and `$limit: 5`
- **TTL** index with `expireAfterSeconds: 3600` on the sessions
- Compound index on `status` and department to speed up the `$match`

### Exam summary
- DB → collection → document (**BSON**, 16 MB) → field; `_id` unique
- **$set** modifies; **replaceOne** replaces the entire document
- `find()` returns a **cursor**; the pipeline: match, group, sort, project, lookup
- Indexes: simple, compound, multikey, text, geo, hashed, **TTL**
- Atomic per **document**; multi-document transactions since 4.0
> Narration: For the exam: database, collection, B S O N document of up to sixteen megabytes, and unique _id. Set modifies, replace one replaces everything. Find returns a cursor, and the pipeline chains match, group, sort, project and lookup. There are simple, compound, multikey, text, geo, hashed and T T L indexes. And atomicity is per document, with multi-document transactions since version four. Good luck on your private exam!

## 08 - Document modeling- embedded vs referenced and tree structures
*Spec:* `specs/Database Systems 2 - 08 - Document modeling- embedded vs referenced and tree structures.json` · Source: class slides

### Document modeling: ==embedded== or ==referenced==
*And five tree models · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 8</sub>
> Narration: Database systems two review. Topic: document modeling. We will look at when to embed and when to reference, and Mongo D B's five tree models. Then, three questions and an applied case.

### Two ways to link information
**Embedded**
- Subdocuments or arrays inside the document
- A single query: fast
- Atomic write (one document)
- Duplicates shared data
**Referenced**
- The _id of another document is stored
- Several queries or $lookup
- Several writes: transaction for atomicity
- Does not duplicate
*Decision: **duplication versus speed**, based on access patterns, not on the E-R diagram.*
> Narration: There are two ways to link information. Embedded: subdocuments or arrays inside the document. It is read with a single query, the write is atomic because it is a single document, but it duplicates shared data. Referenced: the identifier of another document is stored. It requires several queries or lookup, several writes that need a transaction to be atomic, but it does not duplicate. The decision is duplication versus speed, and it is made based on how the application queries, not on the entity-relationship diagram.

### Which one do I choose?
| Situation | model |
|---|---|
| 1 to 1, or 1 to few | Embedded |
| Data always read together | Embedded |
| "contains" relationship | Embedded |
| Large 1 to many or N to M | Referenced |
| Shared data or data that changes a lot | Referenced |
| Document that would grow without limit (16 MB) | Referenced |
> Narration: Embed when the relationship is one to one or one to few, when the data is always read together, or when it is a contains relationship. Reference when it is a large one to many or many to many, when the data is shared or changes a lot, or when the document would grow without limit, remembering that the maximum is sixteen megabytes.

### Example: university students
```
// Embedded: the student id and address go inside
{ _id: 1, nombre: "Ana",
  direccion: { zona: 10, ciudad: "Guatemala" },
  telefonos: ["5555-1111", "5555-2222"] }

// Referenced: the student points to their courses
{ _id: 1, nombre: "Ana", cursos: [101, 102, 103] }
{ _id: 101, nombre: "Database Systems 2" }
```
*Note:* Address and phones: **1 to few**, read with the student. Courses: **shared** by many students.
> Narration: An example with students. The address and phones are embedded: they are one to a few and are read together with the student. Courses are referenced: they are shared by many students, and if a course name changes, it is changed in a single place.

### Five tree models
| model | Example | Ideal for |
|---|---|---|
| Parent reference | parent: "Databases" | Move nodes easily |
| Child reference | children: ["MongoDB"] | Get children |
| Ancestors array | ancestors: ["Books", ...] | Ancestors and descendants fast |
| Materialized path | path: ",Books,Databases," | Prefix search (regex) |
| Nested sets | left and right | Fast subtree; static tree |
> Narration: For trees, Mongo documents five models. Parent reference: moving nodes is easy, but searching a subtree requires recursion. Child reference: easy to get the children, good if the subtree barely changes. Ancestors array: finding ancestors and descendants is very fast, with an index on ancestors. Materialized path: the path is stored as text and searched with a prefix regular expression. Nested sets, with left and right values: the subtree comes out very fast with a range, but modifying is very expensive because everything must be renumbered, so it works for static trees.

### Best practices
- Model according to **how the application queries** (access patterns)
- Embed what must **change together** (atomicity per document)
- Reference what grows without limit or is shared
- You can build models **tailored** to the application
- **Document** the model: collections, fields and why embedded or referenced
*The most important practice: leave the model documented for the next person.*
> Narration: Best practices: model according to how the application queries. Embed what must change together, for atomicity per document. Reference what grows without limit or is shared. And you can create tailored models. And the most important practice: documenting the model, the collections, the fields and why embedded or referenced was chosen, for the next person.

### Quiz: A blog stores posts and thousands of comments per post, which grow endlessly. Which model is best for the comments?
- a) All embedded in the post
- b) Referenced: separate documents with the post's _id
- c) A single collection without _id
- d) A giant text field
**Correct: b** — Unlimited growth: referencing avoids exceeding 16 MB and the enormous document.

### Quiz: An order is always read together with its 3 or 4 detail lines, and must be saved all or nothing. Which model do you use?
- a) Referenced with a transaction
- b) One collection per field
- c) Nested sets
- d) Embedded: lines as an array inside the order
**Correct: d** — 1 to a few, read together and the write is atomic in a single document.

### Quiz: A catalog of categories barely changes and you need to get all the ancestors of a category very quickly. Which model?
- a) Parent reference with recursion
- b) Child reference
- c) Ancestors array with an index
- d) Full embedding
**Correct: c** — The ancestors array, indexed, finds ancestors and descendants very quickly.

### Case study
**Prompt:** A university models **Student**, **Course** and **Faculty**. Each student has an address and 2 phones; takes about 6 courses shared by hundreds of students; the faculties form a tree of majors. ==How do you model it?==
**Solution:**
- **Address and phones:** embedded in the student (1 to few)
- **Courses:** separate collection; the student stores an array of `_id` (referenced)
- **Faculties:** tree model with an **ancestors array** or materialized path
- Index on `ancestors` and fast queries by branch
- **Document** the model and why each decision

### Exam summary
- **Embedded:** one read, atomic, duplicates · **Referenced:** no duplication, more queries
- Embed **1 to few** and what is read together; reference **N to M**, shared or unlimited
- Modeling is by **access patterns**, not by the E-R diagram
- Tree: parent, children, **ancestors**, materialized path, nested sets
- **Document** the model
> Narration: For the exam: embedded gives one read and atomicity but duplicates, referenced does not duplicate but requires more queries. Embed one to few and what is read together, and reference many to many, shared and unlimited. Modeling is by access patterns. Trees can use parent, children, ancestors, materialized path or nested sets. And always document the model. Good luck on your private exam!

## 09 - Hierarchical databases, JCR and Adobe Experience Manager (AEM)
*Spec:* `specs/Database Systems 2 - 09 - Hierarchical databases, JCR and Adobe Experience Manager (AEM).json` · Source: class slides

### ==Hierarchical== databases, JCR and AEM
*Content trees and Adobe Experience Manager · 3 questions and an applied case*
<sub>Database Systems 2 · Topic 9</sub>
> Narration: Database systems two review. Topic: hierarchical databases, J C R and Adobe Experience Manager, or A E M. Then, three exam-style questions and an applied case.

### The hierarchical model
- Data with a natural **tree** structure: websites, org charts, files
- Nodes with properties and more child nodes: **1 to N** relationship
- Each child has **a single parent**; it is accessed by a **path** from the root
- History: **IBM IMS** (1960s, Apollo program), before the relational model
- Products: Windows registry, **JCR** (Jahia, Jackrabbit, AEM), LDAP, XML
> Narration: A hierarchical database serves data with a natural tree structure: websites, org charts, file systems and configurations. They are nodes with properties and more child nodes, with one to many relationships. Each child has a single parent, and it is accessed by navigating a path from the root. Its history begins with I B M I M S, in the sixties, for the Apollo program: the first commercial model, before the relational one. Today there are the Windows registry, J C R repositories such as Jahia, Jackrabbit and A E M, plus L D A P and X M L.

### Advantages and disadvantages
**Advantages**
- Very fast with tree data
- Intuitive navigation: the **path** says where the data is
- Integrity given by the hierarchy
- URL = path = content: good for SEO
**Disadvantages**
- N to M or cross-branch relationships: difficult
- Usually requires a lot of memory
- High loads: clustering and replication
- Queries outside the hierarchy: costly
*Integrity: a child does not exist without its parent; **deleting a parent deletes its subtree**.*
> Narration: Advantages: very fast with tree data, intuitive navigation because the path says where the data is, and integrity given by the hierarchy: a child does not exist without a parent, and deleting a parent deletes its subtree. Also, the U R L is the path, which gives readable addresses that are good for S E O. Disadvantages: many to many or cross-branch relationships are difficult, it usually requires a lot of memory, it needs clustering and replication for high loads, and queries outside the hierarchy are costly.

### JCR: key concepts
| concept | What it is |
|---|---|
| JCR | Java Content Repository: repository standard (JSR-170, JSR-283) |
| Queries | JCR-SQL2 and XPath |
| Property types | String, Long, Date, Binary, Boolean, Reference, Path |
| Indexing | Lucene, Solr, Elasticsearch |
| Observation | Listeners: equivalent to "triggers" |
> Narration: J C R is the Java Content Repository, a content repository standard: J S R one hundred seventy is version one, and J S R two hundred eighty-three, version two. It is queried with J C R S Q L two or with XPath, and supports types like string, long, date, binary, boolean, reference and path. For indexing, Lucene, Solr or Elasticsearch are used. And the equivalent of triggers is observation: listeners that react to events on nodes, such as adding, changing or deleting.

### David's modeling rules (JCR)
1. **Data first, structure later** — start with nodes without a strict type
2. **Drive the hierarchy** — design the tree on purpose
3. **Beware of same name siblings** — siblings with the same name
4. **References considered harmful** — better to use paths
5. **IDs are evil** — the path is the natural identifier
> Narration: Some modeling rules by David Nuescheler for J C R. Data first, structure later: start with nodes without a strict type. Drive the hierarchy: design the tree on purpose, because it is the application's A P I and affects access and permissions. Beware of siblings with the same name. References are considered harmful: better to use paths. And identifiers are evil: the path is the natural identifier. There are others, such as using nt file for files.

### AEM stack (Adobe Experience Manager)
**Apache Felix → Apache Sling → Jackrabbit Oak → TarMK or MongoMK**
- **Apache Felix**: OSGi container: bundles
- **Apache Sling**: URL → resource → script
- **Jackrabbit Oak**: implements JCR (CRX)
- **TarMK or MongoMK**: physical storage
*Everything is **content in the tree**: /content, /apps, /libs, /conf, /content/dam.*
> Narration: AEM is an enterprise CMS where everything is content in the tree: code, images, texts and configurations, in paths like content, apps, libs, conf and content dam. Its open source stack: Apache Felix, an O S G i container of modules; Apache Sling, which maps the U R L to a repository resource and to a script that renders it; and Jackrabbit Oak, which implements J C R. C R X is Adobe's commercial repository. Oak stores in TarMK, tar files, or in MongoMK, on top of Mongo D B: same logical tree, different physical storage.

### Author, Publish and cache levels
**Author → Replication → publish**
- **Author**: editing, on the intranet
- **Replication**: the content is activated
- **publish**: serves the public
*Cache: **browser → application → Dispatcher (web server) → CDN**. Other CMS: Magnolia, Jahia, Bloomreach.*
> Narration: AEM separates editing from publishing. In Author you edit, usually on the intranet. When the content is activated, it is replicated to Publish, which serves the public. For performance there are several cache levels: the browser, the application, the web server, which in AEM is the Dispatcher, and the C D N. Load balancers and clustering are also used.

### Quiz: An institutional portal organizes pages as sections and subsections, and wants readable URLs that reflect the structure. Which model suits it?
- a) Hierarchical: the path is the URL
- b) Key-value without structure
- c) Columnar
- d) A flat relational table
**Correct: a** — Tree content: URL = path = node; readable and good for SEO.

### Quiz: In the content tree, the node of a section is deleted. What happens to its child pages?
- a) They are left orphaned
- b) They move to the root
- c) They are deleted with the subtree
- d) They become references
**Correct: c** — Hierarchical integrity: a child does not exist without a parent; deleting the parent deletes the subtree.

### Quiz: In AEM, which component translates the requested URL to a repository resource and to the script that renders it?
- a) Apache Felix
- b) dispatcher
- c) Jackrabbit Oak
- d) Apache Sling
**Correct: d** — Sling maps URL → resource → script (REST over content).

### Case study
**Prompt:** A Guatemalan bank uses AEM for its website. Editors work on the intranet and the public visits from all over the country; during campaigns the site **gets saturated** and editors don't want the public to see drafts. ==What architecture do you propose?==
**Solution:**
- Separate **Author** (intranet, editing) from **Publish** (public)
- Activate the content: it is **replicated** from Author to Publish
- Several Publish instances with a **load balancer** and cluster
- Layered caches: **Dispatcher** and **CDN**
- Indexes (Lucene or Solr) for the most wanted properties

### Exam summary
- Hierarchical: **tree** of nodes, 1 to N, access by **path**; IBM IMS was the first
- Strong with tree data and URLs; weak in **N to M** and queries outside the hierarchy
- **JCR**: JCR-SQL2/XPath, Observation (triggers), indexes with Lucene/Solr
- AEM: **Felix** (OSGi) · **Sling** (URL → resource) · **Oak** (JCR; TarMK or MongoMK)
- **Author → Publish**; cache: browser, app, Dispatcher, CDN
> Narration: For the exam: a hierarchical database is a tree of nodes, one to many, with access by path, and I B M I M S was the first. It is strong with tree data and U R L, and weak in many to many relationships. J C R is queried with S Q L two or XPath, and observation acts as a trigger. AEM uses Felix, Sling and Oak, with Author and Publish, and layered caches. Good luck on your private exam!

## 10 - Columnar databases and denormalization
*Spec:* `specs/Database Systems 2 - 10 - Columnar databases and denormalization.json` · Source: class slides

### ==Columnar== databases and denormalization
*DB2-14 and DB2-15 classes · explanation, 3 questions and an applied case*
<sub>Database Systems 2 · Topic 10</sub>
> Narration: Database systems two review. Today: columnar databases and denormalization. First the idea, then three exam-style questions and finally an applied case.

### What need does it solve?
**Relational row · OLTP**
**Columnar · OLAP**
*Applications: big data · business intelligence (BI) · ETL · cubes*
> Narration: What need does a columnar database solve? The class example: how many loaves did Gio buy? That question is about an individual, and a row relational database answers it very well. But if the question is how many loaves were sold in the month, it no longer matters whose data it is, but the data itself, summed over millions of rows. That is why columnar databases are used in big data, business intelligence, E T L processes and cubes.

### Same table, two ways to store it
```
By row (relational):
001:10,Smith,Joe,40000; 002:12,Jones,Mary,50000;
003:11,Johnson,Cathy,44000; 004:22,Jones,Bob,55000;

By column (columnar):
EmpId:     10:001, 12:002, 11:003, 22:004
Lastname:  Smith:001, Jones:002, Johnson:003, Jones:004
Firstname: Joe:001, Mary:002, Cathy:003, Bob:004
Salary:    40000:001, 50000:002, 44000:003, 55000:004
```
*Note:* The **RowId** (001…004) is the map that allows reconstructing each tuple.
> Narration: Let's take the class employees table. In a relational database it is stored by row: each complete tuple stays together, ideal for reading or updating a record. In a columnar one, each column is stored continuously: all the EmpId together, then the last names, the first names and finally the salaries. Each value carries its RowId, which is the map to rebuild the tuple.

### Who earned the most? —row traversal
| RowId | EmpId | Lastname | Firstname | Salary |
|---|---|---|---|---|
| 001 | 10 | Smith | Joe | 40000 |
| 002 | 12 | Jones | Maria | 50000 |
| 003 | 11 | Johnson | Cathy | 44000 |
| 004 | 22 | Jones | Bob | 55000 |

*Note:* By row: reads **16 values** and discards 12. Columnar: reads **only Salary** (4 values) → 55000:004 → Bob Jones.
> Narration: Now let's traverse as the manager would. Question: who earned the most? By row, I read row one completely, keep forty thousand as the maximum, read row two completely, and so on. At the end I read sixteen values and discarded twelve. In columnar I read only the salary block: four values. The maximum is fifty-five thousand, with RowId zero zero four, and with that RowId I look up the name: Bob Jones. With millions of rows and dozens of columns, the difference is enormous.

### Advantages and disadvantages
**Advantages**
- Reads only the necessary columns
- Greater compression (repeated values together)
- SUM, AVG, MAX per column very fast
**Disadvantages**
- Inserting or updating **a row** is slow
- Bringing a complete record costs more
- It shows at **large** volumes
*Products seen in class: **Cassandra** (Apache) and **Redshift** (Amazon)*
> Narration: Advantages: it reads only the columns it needs, compresses better because values of the same type stay together, and per-column operations are very fast. Disadvantages: inserting or updating a single row is slow, and the gain shows at large volumes, not at small scales. The products seen in class are Cassandra, from Apache, and Redshift, from Amazon.

### Denormalization with ETL
**7 tables in 3NF → Nightly ETL → sales_bi**
- **7 tables in 3NF**: sale, detail, product, category…
- **Nightly ETL**: the joins run once
- **sales_bi**: master table with precomputed amount
*It makes sense with **historical, slowly changing, high-volume** data and repeated queries. Cost: more space and tolerance for not having 100% integrity.*
> Narration: Denormalizing is adding redundancy on purpose to query faster. The join is expensive: why run it over and over on millions of tuples if the result is the same? We generate it once, in an E T L process, and store the result in a master table, as business intelligence does. It makes sense with historical data, which barely changes. The cost is more space, although columnar compression mitigates it.

### OLAP cube operations
1. **Drill down** — go down to detail: year → month → day
2. **Roll-up** — go up / aggregate: municipality → department
3. **Slice and dice** — fix one dimension, or take a subcube with several filters
4. **Pivot** — rotate the axes
> Narration: Cubes organize data by dimensions, such as time, region and product. Drill down is going down to detail, and roll up is going up and aggregating. Slice fixes one dimension, dice takes a subcube with several filters, and pivot rotates the axes. Drill down is easier denormalized, because the whole hierarchy is in the same row.

### Quiz: What is a columnar database NOT good for?
- a) Summing a column of millions of rows
- b) BI reports and cubes
- c) Inserting and updating individual records with high frequency
- d) Compressing repeated data
**Correct: c** — Inserting/updating a row touches all the columns: that is OLTP, better by row.

### Quiz: Why do columnar databases compress better?
- a) Because they use XML
- b) Values of the same type and repeated are stored together
- c) Because they don't store the data
- d) Because they eliminate duplicate rows
**Correct: b** — Homogeneous and repeated values together → dictionary, RLE.

### Quiz: Denormalizing makes more sense when…
- a) The data changes constantly and integrity is critical
- b) There are few rows
- c) You need to save space
- d) Historical, slowly changing, high-volume data queried repeatedly
**Correct: d** — Historical + stable + high volume + repeated queries (BI).

### Case study
**Prompt:** A company has sales in 3NF across 7 tables. Management wants a dashboard by **department, month and category**, with drill-down to municipality and day. Each query takes minutes due to 6 joins over 300 million rows. ==What do you propose?==
**Solution:**
- Denormalized **sales_bi** master table, loaded by nightly **ETL**
- Joins run **eleven**; **amount** precomputed
- In a **columnar** database (Redshift): reads 3 columns and compresses repeated texts
- Sorted by date; easy drill-down: the whole hierarchy in the same row

### Exam summary
- Columnar = continuous storage **by column**; the RowId is the map
- It wins in **aggregates** over large volumes; it loses in updates of a single row
- Denormalizing = redundancy on purpose to read fast (ETL, BI, cubes)
- Drill-down · roll-up · slice · dice · pivot
> Narration: For the exam: columnar is continuous storage by column, and the RowId is the map. It wins in aggregates over large volumes and losses in updates of a single row. Denormalizing is redundancy on purpose to read fast. And remember the cube operations. Good luck on your private exam!

## 11 - Key-value databases (Redis, DynamoDB) and exam question- transactions in MongoDB
*Spec:* `specs/Database Systems 2 - 11 - Key-value databases (Redis, DynamoDB) and exam question- transactions in MongoDB.json` · Source: class slides

### ==Key-value== databases and transactions in MongoDB
*Redis, DynamoDB and the 20-point exam question · 3 questions and a case*
<sub>Database Systems 2 · Topic 11</sub>
> Narration: Database systems two review. Last topic: key-value databases, with Redis and Dynamo D B, and the exam question on how to achieve transactions in Mongo D B. Then, three questions and an applied case.

### Key-value: the persistent dictionary
- It is a **dictionary** (hash map): unique key → value
- The value is **opaque**: any object, a BLOB
- Operations: **GET**, **PUT**, **DELETE**; you only search by the key
- No queries on the content of the value (in documents, yes)
- Uses: **cache**, sessions, carts, shared files, configuration
> Narration: A key-value database is a dictionary, or persistent hash map: each unique key points to a value. The value is opaque, it can be any object, and it fits object-oriented programming by serializing the object. The operations are get, put and delete, and you only search for the key. There are no queries on the content of the value, unlike document databases. It is used for cache, sessions, shopping carts, shared files and configurations.

### Advantages and disadvantages
**Advantages**
- Lower disk usage
- Lightweight execution
- Very fast response
- Horizontal scaling: partition by the hash of the key
**Disadvantages**
- High memory usage if you want speed
- No complex queries or relationships
- Atomicity only at the level of **a single key**
*They are optimized for compression and disk reads/writes, more than for processing.*
> Narration: Advantages: lower disk usage, lightweight execution, very fast response, and easy horizontal scaling, partitioning by the hash of the key. Disadvantages: high memory usage if fast response is wanted, there are no complex queries or relationships, and atomicity is only at the level of a single key. They focus on optimizing compression and disk reads and writes, more than on processing.

### Redis versus DynamoDB
| Aspect | Redis | DynamoDB |
|---|---|---|
| Nature | Inmemory; optional persistence | Managed AWS service |
| Values | Strings, lists, sets, hashes, sorted sets | Items up to 400 KB |
| Key | One key per value | Partition key + optional sort key |
| Extras | TTL, INCR, MULTI/EXEC | Consistent hashing, replication in 3 zones |
| Consistency | Atomic per key | Possible, or strong optional |

*Note:* DynamoDB is born from the **Dynamo** paper (2007): Amazon's cart always available for writing.
> Narration: Redis works in memory, with optional R D B or A O F persistence. It offers structures such as strings, lists, sets, hashes and sorted sets, with T T L, and atomic operations such as incr and multi exec. Dynamo D B is a managed Amazon service. The key is a partition key, and optionally a sort key. It uses consistent hashing, replication in three zones, and eventual consistency, or strong if requested. It is born from the Dynamo paper, designed so that the shopping cart always accepts writes. Some products limit the value types, by maximum size, performance, and to offer atomic operations on the type.

### Exam question (20 points)
- You are from the original **MongoDB** team (only atomicity per document)
- You can modify the source code
- Propose modules for **commit and rollback** of any set of operations
- Apply what was seen in **relational** databases
*Idea: bring to Mongo what gives ACID in a relational database.*
> Narration: Now the twenty-point exam question. You are part of the original Mongo D B team, which only has atomicity per document, and you can modify the source code. Propose a scheme and modules to guarantee transactional integrity with commit and rollback of any set of operations, applying what was seen in relational databases. The idea: bring to Mongo the mechanisms that give A C I D in a relational database.

### Solution: modules for ACID in Mongo
1. **Transaction Manager** — start, commit, abort; unique ID and transaction table
2. **Write-ahead log** — before image (undo) and after image (redo); COMMIT with fsync
3. **Concurrency** — locks per document (2PL) or MVCC with snapshots
4. **Consistency** — validations before commit; if they fail, rollback
5. **Distribution** — majority in replica set; 2PC between shards
> Narration: First, a Transaction Manager with start transaction, commit and abort. Each transaction receives a unique identifier and is recorded in a transaction table. Without a transaction, atomicity per document continues. Second, a write ahead log: before modifying, the before image is saved, for undo, and the after image, for redo. The commit is written and forced to disk with fsync, like Oracle's L G W R. Third, concurrency: locks per document with two phase locking and deadlock detection, or better, M V C C with snapshots. Fourth, consistency: validations before commit, and if they fail, rollback. Fifth, distribution: in a replica set, majority of nodes; between shards, two-phase commit.

### Two-phase commit (shards)
**Coordinator → Phase 1: PREPARE → Phase 2**
- **Coordinator**: starts the transaction
- **Phase 1: PREPARE**: each shard writes to its log and locks
- **Phase 2**: COMMIT if everyone says OK; otherwise, ABORT
*ACID mapping: **A** = undo + abort · **C** = validations · **I** = locks or MVCC · **D** = redo with fsync + majority.*
> Narration: Across shards, a coordinator runs two-phase commit. In phase one, prepare: each shard writes to its log, locks and responds ok or no. In phase two, commit if everyone said ok, and if not, abort on all. The coordinator's state also goes to a log to recover if it crashes. The A C I D mapping: the A, with undo and abort; the C, with validations before commit; the I, with locks or M V C C; and the D, with redo forced to disk and majority replication. If there is a crash, with commit redo is done; without commit, undo.

### Quiz: A store needs to save sessions and carts with response in milliseconds, always searching by the session id. What does it choose?
- a) A columnar database
- b) A key-value store like Redis
- c) A hierarchical database
- d) An OLAP cube
**Correct: b** — Access only by key and fast response: key-value, e.g. Redis (in memory, with TTL).

### Quiz: You need to find all users whose profile (value) contains city = "Xela". What limitation does a pure key-value database face?
- a) It doesn't store more than one key
- b) It requires a fixed schema
- c) It cannot store text
- d) The value is opaque: its content is not wanted, only the key
**Correct: d** — In key-value the value is opaque; to query by fields a document database is used.

### Quiz: In the transaction design for Mongo, after a crash the log shows a transaction WITHOUT a COMMIT record. What does recovery do?
- a) Redo: applies it completely
- b) It ignores the log
- c) Undo: restores the before images
- d) It commits automatically
**Correct: c** — With COMMIT, redo is done; without COMMIT, undo is done with the before images.

### Case study
**Prompt:** A Guatemalan fintech uses MongoDB with **shards**. A transfer must **subtract from one account and add to another** (on different shards) and, if something fails, **nothing must change**. ==What mechanisms does it require?==
**Solution:**
- **Multi-document transaction:** start, commit and abort with a unique ID
- **Write-ahead log** with undo and redo; COMMIT with fsync
- **Two-phase commit:** PREPARE on each shard and then COMMIT or ABORT
- Isolation with **MVCC or locks**: nobody sees half of the transfer
- Majority of nodes (**write concern majority**) for durability

### Exam summary
- Key-value: **dictionary**, opaque value; GET, PUT, DELETE by key
- Fast and lightweight; but no queries by content and **atomic per key**
- **Redis:** in memory, structures, TTL · **DynamoDB:** partition key, eventual
- Transactions in Mongo: **TM + redo/undo log + locks or MVCC + 2PC**
- Without COMMIT in the log: **undo**; with COMMIT: **redo**
> Narration: For the exam: key value is a dictionary with an opaque value, with get, put and delete by key. It is fast and lightweight, but without queries by content, and atomic per key. Redis works in memory with structures and T T L, and Dynamo D B uses a partition key and eventual consistency. For transactions in Mongo: a transaction manager, a redo and undo log, locks or M V C C, and two-phase commit. Without commit in the log, undo; with commit, redo. Good luck on your private exam!

