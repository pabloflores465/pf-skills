<!-- hash: af8507c53e71 -->
# Database Systems 1 — summary

## 01 - Databases, DBMS and the relational model (Codd's rules)
**Key concepts**
- Database = organized data; DBMS = software that manages it (MySQL, Oracle, SQL Server).
- Relation = table (set of tuples, unordered, no duplicates); tuple = row; attribute = column. PK unique and not null; FK points to another table's PK (referential integrity).
- Cardinality 1:1, 1:N (FK on the many side), N:M (junction table). ER diagram: entity in a box, relationship in a diamond, FK with an asterisk.
- Codd's rules (12 + rule 0): information, guaranteed access (table + PK + column), systematic NULL (≠ 0 and ≠ ''), online catalog, physical and logical independence, no subversion.
- Types of DB: relational, non-relational, hierarchical, object-oriented, multidimensional. Relational: less redundancy and more integrity, but rigid schema, hard to scale horizontally, expensive joins at high volume.

**Rules for the product**
- Every table with a unique, non-null PK.
- Every relationship between entities implemented with a declared FK (not just by convention in code).
- Use NULL for "unknown / not applicable"; never 0 or an empty string as a substitute.
- Store each piece of data only once (e.g. phone only in Customer).

**Suggested artifacts**
- Entity-relationship diagram with cardinalities and FKs marked.

## 02 - Entity-relationship model: keys, cardinality and data types
**Key concepts**
- Keys: primary, foreign, simple, composite, candidate (the ones not chosen remain as UNIQUE).
- Cardinality 1:1 (unique FK), 1:N (FK on the many side), N:M (junction table with the usual composite PK), minimum zero = optional participation.
- MySQL types: VARCHAR(n) (fixed CHAR), INT/BIGINT (the smallest that fits), DECIMAL(p,s) for money (not FLOAT), DATE/DATETIME, BOOLEAN = TINYINT(1).
- Redundancy → insertion, update and deletion anomalies.

**Rules for the product**
- Every N:M relationship with a junction table and two FKs; never comma-separated lists in a column.
- Money amounts in DECIMAL (e.g. DECIMAL(10,2)); FLOAT/DOUBLE forbidden for money.
- Declare as UNIQUE the candidate keys not chosen as PK (e.g. DPI, email).
- Define the composite PK that expresses the business rule (e.g. student + course + term).
- Use the smallest integer type that fits.

**Suggested artifacts**
- ER diagram with a junction table for each N:M.
- Data dictionary (column, type, constraint).

## 03 - Normalization: from 1NF to 5NF
**Key concepts**
- 1NF: atomic values, unique and non-null PK. 2NF: no partial dependencies on the composite key. 3NF: no transitive dependencies. BCNF: every determinant is a candidate key. 4NF: no multivalued dependencies (do not mix independent lists). 5NF: join dependencies.
- Each normal form includes the previous ones.
- Example: Student with subjects and phones in one cell → Degree, Student, StudentSubject, StudentPhone.

**Rules for the product**
- The schema meets at least 3NF; any denormalization is justified with measurement.
- One value per cell: multivalued attributes go in a separate table with one row per value.
- Independent lists (e.g. phones and courses) in separate tables (4NF).

**Suggested artifacts**
- Table of functional dependencies and the step-by-step decomposition to 3NF.

## 04 - Basic SQL: DDL, CRUD, constraints and relational algebra
**Key concepts**
- Declarative SQL. DDL (CREATE, ALTER, DROP), DML (INSERT, SELECT, UPDATE, DELETE = CRUD), DCL (GRANT, REVOKE), TCL (COMMIT, ROLLBACK).
- Constraints: PRIMARY KEY, NOT NULL, UNIQUE, CHECK (edad >= 18), DEFAULT 'ACTIVO', FOREIGN KEY.
- UPDATE and DELETE without WHERE affect all rows.
- BETWEEN (includes endpoints), IN, LIKE (% several, _ one), ORDER BY (ASC by default), LIMIT/OFFSET (page 3 of 10 = LIMIT 10 OFFSET 20).
- Relational algebra: σ = WHERE, π = SELECT columns, × = CROSS JOIN, ∪ ∩ − = UNION/INTERSECT/EXCEPT, ⋈ = JOIN, ρ = AS. INNER = intersection; LEFT preserves the left side with NULL.

**Rules for the product**
- Every domain rule expressible in the DB is declared as a constraint (NOT NULL, UNIQUE, CHECK, DEFAULT).
- No UPDATE/DELETE without WHERE in application code.
- Every paginated list uses ORDER BY + LIMIT/OFFSET.
- Prices with CHECK (precio > 0).

**Suggested artifacts**
- DDL script with constraints.
- Example CRUD queries and a pagination test.

## 05 - Data integrity: referential, domain and cascading actions
**Key concepts**
- Entity integrity (PK), referential (FK → existing PK or NULL), domain (type, NOT NULL, CHECK, DEFAULT).
- ON DELETE / ON UPDATE: RESTRICT/NO ACTION (rejects if there are children), CASCADE (deletes/propagates to children), SET NULL (FK becomes NULL; the column must accept NULL), SET DEFAULT (InnoDB does not support it).
- In MySQL, FKs are only enforced with InnoDB; MyISAM ignores them.

**Rules for the product**
- Every FK with explicit ON DELETE and ON UPDATE.
- RESTRICT when history cannot be lost (e.g. customer with invoices, member with loans).
- CASCADE only when children make no sense without the parent (e.g. order detail).
- SET NULL only on FKs that accept NULL and whose children must be preserved.
- All tables with the InnoDB engine.
- States as a closed domain: CHECK (estado IN (...)).

**Suggested artifacts**
- Table FK → ON DELETE/ON UPDATE action → justification.
- Test: delete a parent with children and verify the expected behavior.

## 06 - Indexes: B-Tree vs Hash and index optimization
**Key concepts**
- An index speeds up reads; it costs space and slows down INSERT/UPDATE/DELETE.
- B-Tree (B+Tree in InnoDB): logarithmic; =, <, >, BETWEEN, ORDER BY, LIKE 'abc%'; default type. Hash: constant, equality only; typical of MEMORY.
- Types: clustered (physical order by PK, one per table), secondary (in InnoDB points to the PK), unique, composite (left prefix), full-text.
- Index the columns used in WHERE, JOIN, ORDER BY with high selectivity; in composites, equality first, range afterwards. Avoid redundant indexes, functions on the column (YEAR(fecha)), low-selectivity columns, over-indexing write-heavy tables.
- EXPLAIN: type ALL = full scan; ref/range = uses index; key; rows.

**Rules for the product**
- Every frequent query has an index covering its WHERE/JOIN/ORDER BY columns, verified with EXPLAIN (type ≠ ALL).
- Composite indexes ordered: equality columns first, range afterwards (e.g. (id_cliente, fecha)).
- Date filters with ranges (fecha >= '2025-01-01' AND fecha < '2026-01-01'), never functions on the indexed column.
- Do not index low-selectivity columns or over-index log tables with many writes.
- Use UNIQUE INDEX to guarantee uniqueness (e.g. email).

**Suggested artifacts**
- Table frequent query → index → EXPLAIN result before/after.

## 07 - Advanced queries: functions, GROUP BY-HAVING, JOINs, subqueries and CTEs (employees DB)
**Key concepts**
- Aggregates COUNT, SUM, AVG (ignores NULL), MAX, MIN; dates NOW(), DATE_FORMAT.
- WHERE filters rows before grouping; HAVING filters groups with aggregates. Logical order: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.
- Current record in employees: to_date = '9999-01-01'.
- Anti-join: LEFT JOIN + WHERE right IS NULL = rows without a match.
- Subquery in FROM (derived table) vs CTE (WITH): the CTE names steps and is more readable.

**Rules for the product**
- Conditions on aggregates in HAVING, not in WHERE.
- For "records without a relationship" use an anti-join (LEFT JOIN ... IS NULL).
- Report queries with several steps written using named CTEs (WITH).

**Suggested artifacts**
- Report queries with GROUP BY/HAVING and CTEs, with the expected result.

## 08 - Views, sessions and transactions: ACID, COMMIT-ROLLBACK and deadlocks
**Key concepts**
- View: a saved query, stores no data; simplifies, provides security (hides columns such as salary) and abstracts the schema.
- Transaction: START TRANSACTION … COMMIT / ROLLBACK; all or nothing; each connection is a session; locks are released when it ends.
- ACID: atomicity (undo/rollback), consistency (PK, FK, CHECK), isolation (locks, levels), durability (redo log).
- Deadlock: 4 Coffman conditions (mutual exclusion, hold and wait, no preemption, circular wait); InnoDB picks a victim and performs ROLLBACK (error 1213).
- Prevention: same access order, short transactions, adequate indexes, retry the victim.

**Rules for the product**
- Every operation that modifies several related rows (e.g. debit/credit transfer) goes in an explicit transaction.
- Always access rows in the same order (e.g. lowest id first) in concurrent transactions.
- Short transactions, with no unnecessary steps inside.
- The application retries the transaction on error 1213.
- Expose restricted data through views with only the allowed columns and grant permission only on the view.

**Suggested artifacts**
- Concurrency test that reproduces and verifies deadlock handling.
- View definitions per role.

## 09 - Stored procedures, user functions, cursors and handlers
**Key concepts**
- Procedure (CALL; IN/OUT/INOUT; DML and transactions; several result sets) vs function (RETURNS one value; usable in SELECT/WHERE; should not modify data). Less network traffic, reusable logic.
- DELIMITER // to use ; in the body. Control: IF/ELSEIF/CASE, LOOP/LEAVE, WHILE, REPEAT…UNTIL, ITERATE.
- Cursor: DECLARE → OPEN → FETCH in a loop → CLOSE; end with CONTINUE HANDLER FOR NOT FOUND. DECLARE order: variables → cursors → handlers.
- Handlers: CONTINUE, EXIT; SQLEXCEPTION, SQLWARNING, NOT FOUND, 1062 / SQLSTATE '23000' (duplicate key); SIGNAL raises custom errors.
- A cursor over ~300,000 rows is slow; better set-based (LAG or self-join).

**Rules for the product**
- Prefer set-based operations; cursors only as a last resort.
- Every procedure that inserts handles the duplicate key (1062) with an explicit handler.
- User functions without side effects (they do not modify data).

**Suggested artifacts**
- Procedure with IN/OUT parameters and a handler, with a test for error 1062.

## 10 - Dynamic queries, SQL injection and execution plans (EXPLAIN)
**Key concepts**
- Dynamic query: CONCAT + PREPARE → EXECUTE → DEALLOCATE PREPARE.
- SQL in the DB (less traffic, per-procedure permissions) vs in the application (MVC Model layer, easier to version and test).
- Injection: ' OR '1'='1 returns all users. Solution: prepared statements with ? and EXECUTE … USING, validation, least privilege.
- Column/order names are not parameterized: allowlist.
- EXPLAIN: type ALL (full scan), const/ref/range, key, rows, Extra: Using filesort/temporary (costly).
- Optimize: avoid SELECT *, filter early, indexes on WHERE/JOIN, no functions on indexed columns, JOIN instead of correlated subqueries; measure before and after.

**Rules for the product**
- Every user input value reaches SQL as a parameter (?); concatenation forbidden.
- Order columns or dynamic filters validated against an allowlist.
- Optional filters added each with its own parameter.
- The application's DB user with least privilege (e.g. SELECT only where appropriate).
- No SELECT * in production code; request only the necessary columns.

**Suggested artifacts**
- Injection test (' OR '1'='1) on every search/login.
- EXPLAIN before/after each optimization.

## 11 - Storage and structures: BLOBs, pages, clustering, distribution and 2PC
**Key concepts**
- BLOB: TINYBLOB 255 B, BLOB 64 KB, MEDIUMBLOB 16 MB, LONGBLOB 4 GB; store the MIME type; alternative: external file and only the path in the DB.
- InnoDB page = 16 KB, I/O unit; locality; B+Tree in pages; large BLOBs in overflow pages.
- Cluster (coordinated nodes, availability, load distribution) vs copy/replica (backup, distributes reads, does not provide HA on its own).
- Horizontal distribution (sharding, distributes rows) vs vertical (distributes columns/tables).
- 2PC: PREPARE → voting → global COMMIT if all are "ready", global ABORT if one fails; the coordinator is a critical point.
- Optimize: smallest type, denormalize only if measured, partition by date range, archive historical data, BLOBs separately.

**Rules for the product**
- Binary files stored with their MIME type; prefer external storage with the path in the DB, or a BLOB in a separate table.
- Choose the BLOB type by maximum size (e.g. 3 MB photos → MEDIUMBLOB).
- A replica is not considered high availability; HA requires a cluster.
- Every operation that modifies several nodes/databases is done with 2PC (or an equivalent atomic mechanism).
- Partition large tables by date range when the volume justifies it.

**Suggested artifacts**
- Distribution diagram (sharding/vertical, replicas).
- 2PC sequence diagram.

## 12 - In-memory tables, standardization and troubleshooting (source: general knowledge)
**Key concepts**
- MEMORY engine: data in RAM, hash indexes, volatile (emptied after restart, structure preserved), no transactions or FKs. InnoDB: persistent, ACID, FK, row-level locking. TEMPORARY lives only during the session.
- MEMORY for sessions, cache and intermediate calculations; not for histories, payments or invoices.
- Standardization: inventory differences → define a standard (DECIMAL for money) → versioned migration scripts → apply in development and QA, then production → validate counts, keys and data.
- Troubleshooting: slow query log + EXPLAIN (slow), SHOW PROCESSLIST (hanging queries/connections), SHOW ENGINE INNODB STATUS (deadlocks), error log (crashes), FK/UNIQUE and codes 1062/1213 (integrity).
- Method: reproduce → measure → isolate (network, app or DB) → fix → verify.

**Rules for the product**
- Reconstructible ephemeral data (sessions, cache) can live in memory; payments and durable data always in InnoDB.
- Every schema change through a versioned migration script, applied first in development/QA and then in production.
- Same types and naming in all environments (e.g. DECIMAL(10,2) in QA and production).
- Slow query log enabled in production.

**Suggested artifacts**
- Folder of versioned migrations.
- Post-migration validation checklist (counts, keys).
- Troubleshooting runbook by symptom.

## Application to the MVP
1. Domain ER diagram with a PK on every table, declared FKs and junction tables for each N:M; schema in 3NF.
2. Every FK with explicit ON DELETE/ON UPDATE (RESTRICT for history, CASCADE for detail, SET NULL for optional) and the InnoDB engine.
3. Domain constraints in the DB: NOT NULL, UNIQUE (email), CHECK (amounts > 0, states in a closed list), DEFAULT.
4. Money in DECIMAL(10,2), never FLOAT/DOUBLE.
5. All SQL access with prepared statements; dynamic order/columns through an allowlist; DB user with least privilege.
6. Multi-row operations in short transactions, with a fixed lock order and retry on error 1213.
7. Indexes for frequent queries (equality first, range afterwards), verified with EXPLAIN; no functions on indexed columns.
8. Versioned schema migrations applied in stages (dev → QA → production).
9. Files (images, PDF) outside the main tables: external storage with a path + MIME type.
10. Lists with ORDER BY + LIMIT/OFFSET and the slow query log active for diagnosis.
