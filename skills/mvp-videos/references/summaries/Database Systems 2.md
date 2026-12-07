<!-- hash: c11b19d83460 -->
# Database Systems 2 — summary

## 01 - Review of DB1 and relational algebra
**Key concepts**
- DBMS protects integrity; primary, foreign and unique keys; ACID; normalization removes redundancy; indexes speed up searches; triggers/procedures/functions keep logic in the database.
- Relational algebra (Codd): formal and procedural, closed operations (relation → relation), chainable; SQL is translated into it and the optimizer rewrites it.
- 6 basic operations: σ selection (WHERE), π projection (SELECT DISTINCT), ρ rename (AS), ∪ (UNION), − (EXCEPT), × (CROSS JOIN).
- Derived: ∩ (INTERSECT), ⋈ natural (JOIN ... ON), theta-join = σ over ×, semijoin/antijoin (EXISTS / NOT EXISTS), division ÷ = "ALL" questions (double NOT EXISTS).
- Optimizer: push σ before the join, project early, join is commutative and associative (chooses the order), cascading selections are separable. Same result, different cost.

**Rules for the product**
- Filter before joining: every query on large tables applies a selective WHERE before the JOIN (verifiable with the plan).
- Select only the necessary columns (no `SELECT *` in production queries).
- Resolve "records without a relationship" with NOT EXISTS (antijoin) and "related to all" with double NOT EXISTS.

**Artifacts**
- SQL → relational algebra expression translation of the critical queries.
- Comparison of plans before/after pushing the selection.

## 02 - Redo log and database logs
**Key concepts**
- Redo log = durability (the D in ACID). Flow: change → redo log buffer → LGWR (on COMMIT) → redo log files; write-ahead logging (the sequential log first, then the datafiles).
- Circular use with log switch; at least 2 groups; identical members multiplexed on different disks; if no member of the next group works, the instance stops.
- Group states: CURRENT, ACTIVE, INACTIVE (after checkpoint), UNUSED.
- ARCHIVELOG: ARCn copies each full group → point-in-time recovery, hot backups, standby. NOARCHIVELOG only protects against instance failure, not disk loss.
- Redo (redo confirmed, forward recovery) vs undo (rollback, MVCC consistent reads, previous value).
- Other logs: alert log, trace, listener, audit trail; MySQL: binlog, error, general, slow query.
- LogMiner: `SELECT sql_redo, sql_undo FROM v$logmnr_contents`; auditing, reverting logical errors, replication; requires a dictionary.
- In ARCHIVELOG, if the archive disk fills up the database freezes.

**Rules for the product**
- The production database runs in a mode with log archiving (ARCHIVELOG or equivalent) and allows point-in-time recovery.
- Transaction redo/log multiplexed on at least 2 different disks.
- Periodic backups + archived logs; test point-in-time restore.
- Space alert on the archive destination before it fills up.
- Enable the slow query log and auditing to be able to revert logical errors.

**Artifacts**
- Diagram of the flow buffer → LGWR → redo files → archiving.
- Backup and recovery plan (RPO) with a restore test.
- Table of enabled logs and their purpose.

## 03 - Pages, blocks, extents, segments and ROWID
**Key concepts**
- Hierarchy: tablespace (→ datafiles) → segment → extent (contiguous blocks) → data block (minimum I/O unit); typical block 8 KB Oracle, 16 KB InnoDB.
- Page reads based on the principle of locality; pages in the buffer cache.
- Block format: header, table directory, row directory (2 bytes/row, not reclaimed on delete), free space, row data; overhead ~84–107 bytes.
- PCTFREE (default 10): reserve for updates; PCTUSED (default 40): reopens inserts, MSSM only; ASSM uses bitmaps and ignores PCTUSED. E.g.: PCTFREE 20/PCTUSED 40 → inserts up to 80%, reopens below 40%.
- Row migration (row grows and moves leaving a pointer) vs row chaining (row larger than a block). MOVE/SHRINK SPACE change rowids and invalidate indexes.
- Extended ROWID: 18 base-64 characters = object (6) + file (3) + block (6) + row (3). IOT uses UROWID. InnoDB: no physical rowid, clustered by PK; without a PK it creates a hidden 6-byte DB_ROW_ID.

**Rules for the product**
- Never use ROWID (or physical addresses) as a persistent identifier in the application; use the PK.
- Every InnoDB table with an explicit PK.
- Insert-only tables (logs, transactions): low space reserve; tables with growing rows: high reserve.
- After reorganizing (MOVE/SHRINK) rebuild indexes.

**Artifacts**
- Table of storage parameters per table according to the write pattern.

## 04 - Physical storage and MySQL storage engines (InnoDB)
**Key concepts**
- Layers: client → server layer (parser, optimizer, cache, security) → pluggable storage engine per table → files.
- InnoDB by default since 5.5: ACID, row-level locking, MVCC, FK, clustered by PK, crash recovery; isolation and locks are handled by InnoDB.
- Components: buffer pool, redo log (ib_logfile0/1), undo log, doublewrite buffer (avoids torn 16 KB pages), O_DIRECT/fsync/async I/O.
- Others: MyISAM (no transactions or FK, table-level locking, legacy), MEMORY (volatile), CSV, ARCHIVE (compressed, INSERT/SELECT only), BLACKHOLE (replication relay). MariaDB = fork by Monty Widenius.
- `ENGINE = InnoDB`, `ENGINE = MEMORY`, `SHOW ENGINES;`.

**Rules for the product**
- Every transactional table (payments, orders, detail) in InnoDB with explicit FKs; MyISAM forbidden for business data.
- Order and detail are written in a single transaction (no orphan orders after a crash).
- MEMORY only for volatile data (temporary sessions); ARCHIVE for insert-only historical data.

**Artifacts**
- Table of the engine chosen per table and its justification.
- Crash test: interrupt an order+detail transaction and verify that no partial records remain.

## 05 - System tables, data dictionary and DUAL
**Key concepts**
- Dictionary = metadata (tables, columns, indexes, users, privileges, statistics) maintained by the DBMS on every DDL; read-only; Codd's rule 4 (relational online catalog).
- Uses: optimize (statistics), validate, protect, discover, invalidate dependents.
- Oracle: USER_, ALL_, DBA_, V$ (dynamic: V$LOG, V$LOGFILE, V$SESSION).
- TimesTen: SYS.TABLES (NUMTUPS), SYS.COLUMNS, SYS.VIEWS, SYS.COL_STATS, SYS.ALL_DEPENDENCIES.
- DUAL: 1 row, 1 column (DUMMY='X'); `SELECT SYSDATE FROM dual`. MySQL: `SELECT NOW();`, information_schema, performance_schema, mysql, sys.

**Rules for the product**
- Never modify the system catalog by hand; only query it.
- Schema audit/verification scripts read information_schema (filtering by table_schema) and do not depend on proprietary syntax.
- Session and status monitoring with performance_schema/sys (or V$).

**Artifacts**
- Inventory query of tables/columns from information_schema to verify the deployed schema.

## 06 - NoSQL: why, types, CAP-BASE and document databases (+ self-study REST-SOAP-GraphQL-MEAN)
**Key concepts**
- NoSQL due to volume, velocity, variety, flexible schema, horizontal scaling, high availability. Types: document, key-value, columnar, hierarchical, graph, time series.
- BASE: Basically Available, Soft state, Eventual consistency. CAP: under a partition, choose consistency or availability.
- Relational: fixed schema, vertical, joins, ACID, powerful ad hoc. NoSQL: flexible, horizontal, embedded, BASE, limited queries. Polyglot persistence / hybrids.
- Documents (JSON/BSON/XML/YAML, field indexes, unique `_id`, no FK enforced by the engine) vs key-value (opaque value, key only).
- REST (stateless, GET/POST/PUT/PATCH/DELETE, JSON), SOAP (XML Envelope/Header/Body, WSDL, banking/government), GraphQL (one endpoint, the client requests fields), MEAN.

**Rules for the product**
- Choose the store by need: billing/money in relational ACID; catalog with variable attributes in documents; sessions/carts in key-value.
- If a document database is used, referential integrity is validated by the application (validate the existence of the referenced `_id`).
- Document per distributed component whether it prioritizes consistency or availability under a partition.
- REST API with semantic HTTP verbs (PATCH modifies, PUT replaces) and JSON.

**Artifacts**
- Polyglot persistence architecture diagram.
- SQL vs NoSQL table per module with the CAP decision.

## 07 - MongoDB: CRUD, cursors, aggregations, indexes, atomicity and transactions
**Key concepts**
- DB → collection → document (BSON, max. 16 MB) → field; `_id` mandatory, unique, immutable; 12-byte ObjectId.
- CRUD: insertOne/Many, find(filter, projection), dot notation, arrays; updateOne/Many with $set/$inc; replaceOne replaces everything (except `_id`); deleteOne/Many.
- Operators: $eq $ne $gt $gte $lt $lte $in $nin; $and $or $not $nor; $all $elemMatch $size; $set $unset $inc $push $pull $addToSet.
- find() returns a cursor (forEach, hasNext, toArray, sort, limit, skip); batches; expires on inactivity (~10 min).
- Pipeline: $match (WHERE), $group (GROUP BY), $sort, $project, $limit, $lookup (LEFT JOIN), $unwind.
- Indexes: single-field, compound, multikey, text, geo, hashed, TTL (`expireAfterSeconds: 3600`).
- Atomicity per document; multi-document transactions since 4.0 (replica sets) and 4.2 (sharded), at a cost.

**Rules for the product**
- Partial updates with $set; replaceOne only when the whole document is intentionally replaced.
- Operations that affect several documents and must be all or nothing use a multi-document transaction (or are redesigned to embed).
- Sessions with a TTL index (e.g. 3600 s).
- In aggregations, $match first; compound index on the $match fields.
- Documents bounded below 16 MB.

**Artifacts**
- Aggregation pipelines for the reports.
- List of indexes per collection (including TTL).
- Transfer test between two documents with abort.

## 08 - Document modeling: embedded vs referenced and tree structures
**Key concepts**
- Embedded: one query, atomic write, duplicates data. Referenced: stores `_id`, several queries/$lookup, transaction for atomicity, does not duplicate. Decision duplication vs speed according to access patterns, not according to the ER model.
- Embedded: 1 to 1, 1 to few, read together, "contains". Referenced: 1 to many large, N to M, shared/changing, unbounded growth (16 MB).
- Trees: parent reference (easy to move), children reference, ancestor array (fast with an index), materialized path (prefix regex), nested sets (left/right, fast subtree, static tree).

**Rules for the product**
- Model each collection according to how the application queries it.
- Embed what changes together (e.g. order lines); reference what grows without bound or is shared (e.g. comments, courses).
- Trees queried by ancestors: indexed ancestor array.
- Document the model: collections, fields and why embedded or referenced.

**Artifacts**
- Data model document with the embedded/referenced justification.
- Table of access patterns per entity.

## 09 - Hierarchical databases, JCR and Adobe Experience Manager (AEM)
**Key concepts**
- Hierarchical model: tree, 1 to N, a single parent, access by path; IBM IMS (1960s, Apollo); Windows registry, JCR, LDAP, XML.
- Advantages: fast on trees, intuitive path, hierarchical integrity (deleting a parent deletes the subtree), URL = path (SEO). Disadvantages: N to M and across branches, memory, queries outside the hierarchy.
- JCR (JSR-170, JSR-283), JCR-SQL2 and XPath, types String/Long/Date/Binary/Boolean/Reference/Path, Lucene/Solr/Elasticsearch indexes, Observation (listeners = triggers).
- David Nuescheler's rules: data first structure later; drive the hierarchy; beware of same name siblings; references considered harmful; IDs are evil.
- AEM: Felix (OSGi) → Sling (URL → resource → script) → Jackrabbit Oak (CRX) → TarMK/MongoMK. Author → replication → Publish. Cache: browser → app → Dispatcher → CDN.

**Rules for the product**
- Separate the editing environment (drafts) from the publishing one; the public never sees drafts.
- Content in a tree with readable URLs that reflect the hierarchy.
- Deleting a parent node removes (or blocks) its subtree; do not leave orphans.
- Layered caches (CDN + server) and a load balancer for traffic peaks.

**Artifacts**
- Author/Publish diagram with cache layers.
- Content tree/site paths.

## 10 - Columnar and denormalization
**Key concepts**
- Row-based = OLTP (queries about an individual); columnar = OLAP (aggregates over millions of rows): BI, ETL, cubes.
- Columnar stores each column contiguously with a RowId to reconstruct the tuple; example "who earned the most?": row-based 16 values, columnar 4.
- Advantages: reads only the necessary columns, compression (dictionary, RLE), fast SUM/AVG/MAX. Disadvantages: inserting/updating a row is slow. Cassandra, Redshift.
- Denormalize = redundancy on purpose; nightly ETL from 7 tables in 3NF → sales_bi with a precomputed amount. Useful with historical, stable, high-volume data and repeated queries.
- Cubes: drill-down, roll-up, slice, dice, pivot.

**Rules for the product**
- Do not run heavy analytical reports on the transactional database: use a denormalized table loaded by ETL (or a columnar warehouse).
- Denormalize only historical/stable data; the source of truth remains normalized.
- Precompute aggregates (amounts) in the ETL.

**Artifacts**
- Design of the BI master table and its ETL process.
- Report time measurement before/after.

## 11 - Key-value databases (Redis, DynamoDB) and exam question: transactions in MongoDB
**Key concepts**
- Key-value: persistent hash map, opaque value, GET/PUT/DELETE by key only; uses cache, sessions, carts, configuration; scales by key hash; atomic per key.
- Redis: in memory, RDB/AOF persistence, strings/lists/sets/hashes/sorted sets, TTL, INCR, MULTI/EXEC. DynamoDB: managed, items up to 400 KB, partition key + sort key, consistent hashing, 3 zones, eventual or strong consistency; Dynamo paper (2007).
- ACID in Mongo: Transaction Manager (start/commit/abort, unique ID), write-ahead log with before image (undo) and after image (redo), COMMIT with fsync, per-document locks (2PL + deadlock detection) or MVCC, validations before commit, majority in the replica set, 2PC between shards (PREPARE → COMMIT/ABORT, coordinator log).
- Recovery: with COMMIT in the log → redo; without COMMIT → undo.

**Rules for the product**
- Sessions and carts in a key-value store with TTL; never query by value content (if needed, a document database).
- Money operations between accounts: all or nothing with a transaction, isolation (nobody sees intermediate states) and write concern majority.
- Validate consistency rules before commit; if they fail, rollback.
- Every transaction has a unique ID and is recorded.

**Artifacts**
- Two-phase commit diagram.
- Failure test halfway through a transfer verifying that nothing changed.
- ACID → mechanism mapping table.

## Application to the MVP
1. Money, order and billing data in a relational ACID database (InnoDB), with an explicit PK and FK on all relationships; MyISAM forbidden for business data.
2. Multi-record operations (order+detail, transfers) inside an all-or-nothing transaction; automated test that interrupts halfway and verifies that no partial records remain.
3. Backups + archived log with point-in-time recovery, multiplexed log and space alert; tested restore.
4. Never use ROWID/physical addresses as an identifier; use the PK.
5. Queries: filter before joining, project only necessary columns, indexes on filter fields; review the plans of critical queries.
6. Sessions and carts in key-value (e.g. Redis) with TTL; variable catalog in documents if applicable (documented polyglot persistence).
7. If MongoDB is used: model by access patterns, embed what changes together, reference the unbounded, $set for partial updates, and document the model.
8. Analytical reports outside the transactional database (denormalized table via ETL).
9. REST API with semantic HTTP verbs and JSON.
10. Separate drafts from published content and cache in layers (CDN) if the product publishes content.
