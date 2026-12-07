# Database Systems 1

Videos: 12. Name in the specs: Database Systems 1.

## 01 - Databases, DBMS and relational model
*Spec:* `specs/Database Systems 1 - 01 - Databases, DBMS and relational model.json` · Source: class slides

### Databases, ==DBMS== and relational model
*Codd's rules · keys · explanation, 3 questions and an applied case*
<sub>Database Systems 1 · Topic 1</sub>
> Narration: Database review one. Topic: what is a database, what is a D B M S, and how the relational model works with Codd's rules. Then, three exam-type questions and an applied case.

### Two concepts that are confused
**Database**
- Organized set of related data
- It is stored digitally
- Makes it easy to search, consult and retrieve
**DBMS / SGBD**
- Insert, update and delete data
- Security and access control
- Examples: MySQL, Oracle, SQL Server
*Installing MySQL is installing a **DBMS**; The database is the tables you create with it.*
> Narration: First, two concepts that are confused. A database is an organized set of related data, stored digitally for quick searching, querying and retrieval of information. The D B M S, or database management system, is the software that manages it: it allows you to insert, update and delete data, and also provides security. MySQL, Oracle and SQL Server are D B M S. Therefore, installing MySQL is installing a D B M S. The database is the tables and data that you create with it.

### Relational model: vocabulary
| In practice | formal term | What is |
|---|---|---|
| board | Relationship | Set of tuples |
| Fila / registro | Tuple | A complete data, without order or duplicates |
| Columna / campo | Attribute | A property with its data type |
| Primary key (PK) | Identifier | Unique and not null in each row |
| Foreign key (FK) | Reference | Point to the PK of another table |
> Narration: A relational database organizes information in tables. Its mathematical foundation is set theory: a table is a relation, and a relation is a set of tuples, that is, without order and without duplicates. Each row is a tuple and each column is an attribute. The tables are connected with braces. The primary key identifies each row and is unique and not null. The foreign key points to the primary key of another table, thus maintaining referential integrity.

### Cardinality in an entity-relationship diagram
**customer → 1 to many → Pet**
- **customer**: PK client_id
- **1 to many**: a client has several pets
- **Pet**: FK client_id (*)
*One to one · one to many · many to many (with intermediate table). In the diagram: entities in a box, relationships in a diamond, FK with an asterisk.*
> Narration: To design, the entity-relationship diagram is used: the entities are in a box with their name, the relationships in a rhombus, the attributes within each entity, and the foreign keys with an asterisk. Cardinality says how many on one side relate to how many on the other: one to one, one to many, and many to many. A client with multiple pets is one to many, and the foreign key is on the many side. A many-to-many relationship needs an intermediate table.

### Codd's rules (most asked)
- **Information:** all data is represented as values in tables
- **Guaranteed access:** table + primary key + column name
- **Systematic NULL:** unknown or not applicable, not 0 or empty
- **Online catalog:** the metadata is also in tables
- **Physical and logical independence** of data
- **No subversion:** integrity cannot be bypassed by any other means
*They serve to measure how relational a DBMS is: there are 12 rules plus rule zero.*
> Narration: Codd's rules are used to measure how relational a D B M S is. There are twelve rules plus rule zero. The information one says that everything is represented as values in tables, and the guaranteed access one says that each data is reached with a table, primary key and column name. The systematic treatment of NULL says that NULL means unknown or not applicable, and that it is neither zero nor an empty string. The one in the online catalog says that the metadata is also saved in tables and consulted with the same language. There are also the physical and logical independence of the data, and the rule of non-subversion: no one can bypass integrity by another means.

### Types of databases
| guy | central idea | Example of use |
|---|---|---|
| Relational | Tables related by keys | Billing, banks |
| Non-relational | Flexible scheme | Catalogs, cache |
| Hierarchical | father-son tree | Websites, registration |
| Object oriented | They store objects | OOP applications |
| Multidimensional | Cubes with dimensions | business intelligence |
> Narration: There are several types of databases. Relational ones use tables and keys, and are normal in billing and banking. Non-relational ones, such as documents or key values, have a flexible scheme. Hierarchical ones store a tree of parents and children, object-oriented ones store objects, and multidimensional ones organize cubes for business intelligence.

### Relational model: advantages and disadvantages
**Advantages**
- Less data redundancy
- Better integrity and consistency
- SQL: standard language for complex queries
**Disadvantages**
- Rigid scheme: changing it costs
- Scaling horizontally is difficult
- Joins with huge volumes are expensive
> Narration: Advantages of the relational model: reduces redundancy, improves completeness and consistency, and allows complex queries with S Q L, which is a standard language. Disadvantages: the schema is rigid, scaling horizontally is difficult, and joins over huge volumes are expensive.

### Quiz: A hardware store wants to make it impossible to record an order for a customer that does not exist. What do you use?
- a) An index on the order table
- b) A foreign key to the client's primary key
- c) A view with active clients
- d) A daily backup of the database
**Correct: b** — The FK guarantees referential integrity: it cannot point to a non-existent PK.

### Quiz: A colleague says: I installed MySQL, I already have my database. What is necessary?
- a) MySQL is the database and the tables are the DBMS
- b) Database and DBMS are exactly the same
- c) MySQL is the language with which queries are made
- d) MySQL is the DBMS; the database is the data you create with it
**Correct: d** — DBMS = managing software; database = organized data.

### Quiz: In employees, leave_date is empty for those who are still active. According to Codd, how is it treated?
- a) As NULL: unknown or not applicable, non-zero and empty
- b) With the value zero
- c) With an empty string
- d) The column is removed from those rows
**Correct: a** — Codd's rule: systematic treatment of NULL, other than 0 and ''.

### Case study
**Prompt:** A veterinarian keeps clients, pets and appointments in Excel sheets. An owner's phone number appears different on several pages, and there are appointments for pets that no longer exist. ==How do you solve it with the relational model?==
**Solution:**
- **Customer**, **Pet** and **Appointment** tables, each with its primary key
- The phone is saved **one time**, in Client: less redundancy
- FK Pet → Customer (1 to many) and FK Appointment → Pet (1 to many)
- **Referential integrity** prevents appointments of non-existent pets
- The DBMS (for example MySQL) allows you to query everything with SQL

### Exam summary
- Database = organized data; **DBMS** = software that manages it
- Relational: tables (relations), rows (tuples), columns (attributes)
- **PK** unique and not null · **FK** points to the PK of another table
- Codd: information, guaranteed access, NULL, online catalog
- Cardinality: 1:1 · 1:N · N:M (with intermediate table)
> Narration: To take to the exam: the database is the data, the D B M S is the software that manages it. In the relational model, tables are relations, rows are tuples, and columns are attributes. The primary key is unique and not null, and the foreign key points to the primary of another table. Remember Codd's rules, especially NULL and the online catalog, and cardinalities. Success in your private life!

## 02 - Entity-relationship model, keys, cardinality and data types
*Spec:* `specs/Database Systems 1 - 02 - Entity-relationship model, keys, cardinality and data types.json` · Source: class slides

### Model ==entity-relationship==: keys, cardinality and data types
*How to design a database before creating it · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 2</sub>
> Narration: Database review one. Topic: the entity relationship model. We will see its elements, the types of keys, the cardinality and the data types. Then, three exam-type questions and an applied case.

### Elements of the entity-relationship diagram
**Entity → Relationship → Entity**
- **Entity**: box with your name and attributes inside
- **Relationship**: rhombus, with cardinality at the ends
- **Entity**: foreign keys marked with an asterisk (*)
*Class example: vehicle parts sales inventory.*
> Narration: The entity relationship diagram is the blueprint of the database. Each entity is drawn as a box with its name, and its attributes go inside the box. The relationships are drawn with a rhombus, and the cardinality is indicated at the ends. In class notation, foreign keys are marked with an asterisk. The example we saw was a sales inventory of vehicle parts.

### Types of keys
| Key | What is | Example |
|---|---|---|
| Primary (PK) | Unique and not null; identify the row | student_id |
| Foreign (FK) | Point to the PK of another table | Pet.client_id |
| Simple | a single field | course_id |
| Composite | Several fields together | student_id + course_id |
| Candidate | Possible PK; the others become unique | DPI, email |
> Narration: The keys identify and connect. The primary key is unique and not null, and identifies each row. The foreign key points to the primary key of another table, and that allows referential integrity. A key can be simple, with a single field, or compound, with several fields together. And a candidate key is any field that could be the primary one; the one that is not chosen remains the only one.

### Cardinality
| Cardinality | Example | Tables |
|---|---|---|
| One to one (1:1) | Person and IPR | Unique FK in a table |
| One to many (1:N) | Client and pets | FK on the many sides |
| Many to one (N:1) | Pets and client | The same thing, read backwards |
| Many to many (N:M) | Student and course | Intermediate table |
| Minimum zero | Customer without orders | Optional participation |
> Narration: Cardinality tells how many records on one side relate to how many on the other. It can be one to one, one to many, many to one, or many to many. In one-to-many, the foreign key goes on the many side. In many-to-many, you can't do it with a single key: you need an intermediate table. And zero cardinality means that participation is optional, for example a customer who has no orders yet.

### Many-to-many is solved with an intermediate table
**Student → Registration → course**
- **Student**: PK student_id
- **Registration**: student_id*, course_id*, period, grade
- **course**: PK course_id
*Two one-to-many relationships; the primary key of the intermediate table is usually composite.*
> Narration: A student enrolls in many courses, and a course has many students. That's many to many. It is resolved with an intermediate table, here called enrollment, which has a foreign key towards the student and another towards the course, in addition to its own data such as the period and the grade. This leaves two one-to-many relationships, and the primary key of the intermediate table is usually composite.

### Data types in MySQL
| guy | use it for | eye |
|---|---|---|
| VARCHAR(n) | Variable text, such as names | CHAR is fixed length |
| INT / BIGINT | Integers and identifiers | The smallest one I can reach |
| DECIMAL(p,s) | Money and exact values | Do not use FLOAT |
| DATE / DATETIME | Dates and date with time | DATETIME includes the time |
| BOOLEAN | True or false | In MySQL it is TINYINT(1) |
> Narration: Each attribute needs a data type. Varchar is for variable text, such as names, while char is fixed length. Int and big int are for integers and identifiers, and the smallest one is suitable. Decimal is used for money, because it keeps exact values; float is not recommended because it rounds. Date stores dates, datetime stores date with time, and boolean stores true or false.

### Data redundancy and anomalies
| Anomaly | Example with supplier repeated in each row |
|---|---|
| Insertion | I cannot register a supplier if they do not yet sell any spare parts |
| Upgrade | Changing your phone forces you to edit hundreds of rows |
| erasure | When I delete your last spare part I lose the supplier data |

*Note:* It is solved by separating into tables and relating them with keys.
> Narration: When the same data is repeated in many rows, anomalies appear. The insertion anomaly prevents recording one piece of information without another. The update requires correcting the same data in many places. And the delete option causes you to lose information when deleting a row. The solution is to separate the data into tables and relate them with keys.

### Quiz: A student enrolls in many courses and a course has many students. How is it implemented?
- a) A course foreign key within the Student table
- b) A column with the list of courses separated by commas
- c) Intermediate table Registration with foreign keys to Student and Course
- d) A single table without keys
**Correct: c** — Many-to-many is solved with an intermediate table with two foreign keys.

### Quiz: To save the price of a spare part in cents, without losing accuracy, what type do you use?
- a) DECIMAL(10,2)
- b) FLOAT
- c) VARCHAR(10)
- d) DATETIME
**Correct: a** — Money = DECIMAL: exact values. FLOAT rounds.

### Quiz: A student may take the same course in different periods, but not twice in the same period. What primary key is suitable for Registration?
- a) Only the student ID
- b) Only the course id
- c) Just the note
- d) Composite: student, course and period
**Correct: d** — The combination student + course + period is unique and is not repeated.

### Case study
**Prompt:** A workshop keeps spare parts and suppliers on a single sheet: each row repeats the name, telephone number and address of the supplier. One supplier supplies many parts and one part can come from several suppliers. ==Redesign with an entity-relationship diagram.==
**Solution:**
- Entities **Spare** and **Supplier**, each with its primary key
- Relationship **many-to-many** → intermediate table **Supply**
- Supply carries spare_id* and supplier_id* (composite key) and price
- Price in **DECIMAL(10.2)**, date in **DATE**, telephone in **VARCHAR**
- Provider data is saved **once** - no anomalies

### Exam summary
- ER: **entity** (box) · **relationship** (diamond) · FK with asterisk
- **PK** unique and not null · **FK** points to another PK · simple or compound key
- 1:1 · 1:N · N:M → **intermediate table**; zero minimum = optional
- **DECIMAL** for money · VARCHAR text · DATE/DATETIME dates
- Redundancy → insert, update and delete anomalies
> Narration: Takeaway: The diagram uses boxes for entities, diamonds for relationships, and asterisks for foreign keys. The primary key is unique and not null, and can be composite. Many-to-many is always solved with an intermediate table. For money, decimal. And redundancy causes insert, update and delete anomalies. Success in your private life!

## 03 - Normalization- from 1FN to 5FN
*Spec:* `specs/Database Systems 1 - 03 - Normalization- from 1FN to 5FN.json` · Source: class slides

### ==Normalization==: from the first to the fifth normal form
*From class exercise to a design without anomalies · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 3</sub>
> Narration: Database review one. Topic: normalization, from the first to the fifth normal form. We will start with the class exercise, then three exam-type questions and an applied case.

### Why normalize?
- Avoid data **redundancy**
- Maintain **consistency** of information
- Avoid **anomalies** when inserting, updating and deleting
*Each normal form includes all the rules of the previous one.*
> Narration: Normalizing serves to avoid data redundancy and maintain consistency, that is, ensuring that the same data does not appear different in several places. It also prevents anomalies when inserting, updating and deleting. And remember: each normal form requires compliance with all the previous ones.

### The normal forms
| shape | key rule |
|---|---|
| First (1NF) | Atomic values; unique and non-null primary key |
| Second (2NF) | 1FN and no partial key dependencies |
| Third (3NF) | 2NF and no transitive dependencies |
| Boyce-Codd (BCNF) | Every determinant is a candidate key: whoever determines commands |
| Fourth (4FN) | No multivalued dependencies: don't mix independent lists |
| Fifth (5FN) | No complex join dependencies (very advanced cases) |
> Narration: These are the normal ways. The first asks for atomic values and a unique, non-null primary key. The second, furthermore, does not allow partial dependencies on the key. The third eliminates transitive dependencies. Boyce Codd's normal form says: he who determines rules, that is, every determinant must be a candidate key. The fourth removes multivalued dependencies, and the fifth deals with complex join dependencies, only in very specific cases.

### Class exercise: unnormalized table
| StudentId | Yam | Career | Subjects | Telephones |
|---|---|---|---|---|
| 101 | Ana Perez | Engineering | Mathematics, Physics | 555-1234, 555-5678 |
| 102 | Luis Gomez | Architecture | Drawing, History, Mathematics | 555-8765 |
| 103 | Maria Lopez | Engineering | physics | 555-1111, 555-2222 |

*Note:* **Matters** and **Phones** store multiple values in a cell: violates 1NF.
> Narration: This is the class exercise. A table of students with identifier, name, major, subjects and telephone numbers. Look at the subject and telephone columns: they store several values within the same cell. That violates first normal form, because the values must be atomic.

### Second and third normal form
**2NF · partial dependency**
**3NF · transitive dependence**
*1FN → 2FN → 3FN: each step requires the previous one.*
> Narration: In second normal form there cannot be partial dependencies. For example, in the detail of an order with a key composed of order and product, the product name depends only on the product. Moves to the product table. In third normal form there can be no transitive dependencies. In employee, the department name depends on the department identifier, which is not a key. It is moved to the department table.

### Exercise result: separate tables
**Career → Student → StudentSubject → PhoneStudent**
- **Career**: CareerId, Name
- **Student**: StudentId, Name, CareerId*
- **StudentSubject**: IdAlumno*, Materia
- **PhoneStudent**: StudentId*, Telephone
*One row per subject and one row per telephone: atomic values and no redundancy.*
> Narration: Applying everything to the exercise, the race appears on its own table, and the student is left with his identifier, his name and a foreign key to the race. The subjects go to a student subject table, with a row for each subject. And the phones go to a student phone table, with a row for each phone. Now the values are atomic and there is no redundancy.

### Boyce-Codd and fourth normal form
**BCNF**
**4FN**
> Narration: In Boyce Codd, he who determines rules: if one field determines another, that field must be a candidate key. Fourth normal form avoids mixing independent lists. A student's subjects and their phones have no relationship with each other, so they go in separate tables.

### Quiz: In OrderDetail(order_id, product_id, quantity, product_name) the key is (order_id, product_id) and product_name depends only on product_id. What do you violate?
- a) The 1NF: values are not atomic
- b) The 3NF: transitive dependence
- c) Only the BCNF
- d) The 2NF: partial dependence on the key
**Correct: d** — It depends on part of the compound key: partial dependence → 2FN.

### Quiz: In Employee(employee_id, name, dept_id, dept_name), with employee_id key, what is the problem?
- a) Viola 1FN: there are repeated fields
- b) Violates 3FN: dept_name depends on dept_id, which is not a key
- c) Viola 2FN: the key is compound
- d) It's in 3FN: no problems
**Correct: b** — employee_id → dept_id → dept_name: transitive dependency → 3FN.

### Quiz: A table stores each student's subjects such as "Mathematics, Physics" in a single cell. What normal form does it violate and how is it fixed?
- a) Violates 3NF; the department is separated
- b) Violates 2NF; another primary key is added
- c) Violates 1NF; one row per subject, in a separate table
- d) Violates 5FN; the tables are joined
**Correct: c** — Multiple values in a cell are not atomic: 1FN. One row per subject.

### Case study
**Prompt:** A language academy has a single sheet with StudentId, Name, Phone Numbers and Courses (several per cell) and the TeacherName of each course. ==Normalize it to 3NF and explain what 4NF provides.==
**Solution:**
- **1FN:** phones and courses with a value per row, in separate tables
- **Student**(StudentId, Name) and **StudentPhone**(StudentId*, Phone)
- **Registration**(StudentId*, CourseId*) · **Course**(CourseId, Name, TeacherId*)
- **3FN:** the teacher's name is output to **Teacher**(TeacherId, Name)
- **4FN:** phones and courses are independent lists: never in the same table

### Exam summary
- **1FN:** atomic values · Unique and non-zero PK
- **2FN:** without **partial** dependencies on the composite key
- **3FN:** without **transitive** dependencies · **BCNF:** he who determines commands
- **4FN:** do not mix independent lists · 5FN: advanced joins
- Normalize = less redundancy and no anomalies
> Narration: To take to the exam: first normal form, atomic values. Second, without partial dependencies. Third, without transitive dependencies, and in Boyce Codd, whoever determines rules. Fourth, do not mix independent lists. Normalizing reduces redundancy and prevents anomalies. Success in your private life!

## 04 - Basic SQL- DDL, CRUD, constraints and relational algebra
*Spec:* `specs/Database Systems 1 - 04 - Basic SQL- DDL, CRUD, constraints and relational algebra.json` · Source: class slides

### ==SQL== basic: create, query and the theory behind
*DDL · CRUD · constraints · relational algebra · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 4</sub>
> Narration: Database review one. Theme: S Q L basic. We will see how tables with constraints are created, the complete query cycle, and the relational algebra theory behind it. Then, three exam-type questions and an applied case.

### SQL is declarative: you say what, not how
| Sublanguage | What is it for? | Commands |
|---|---|---|
| DDL | Define the structure | CREATE, ALTER, DROP |
| DML | Manipulate data | INSERT, SELECT, UPDATE, DELETE |
| DCL | Control permissions | GRANT, REVOKE |
| TCL | Control transactions | COMMIT, ROLLBACK |
> Narration: S Q L is a declarative language: you say what you want, and the engine decides how to get it. It is divided into sublanguages. D D L defines the structure, with create, alter and drop. D M L manipulates the data, with insert, select, update and delete, and that's where the acronym CRUD comes from. D C L controls the permissions, with grant and revoke. And T C L controls the transactions, with commit and rollback.

### DDL: Create a table with constraints (example class)
```
CREATE TABLE usuarios (
  id_usuario INT PRIMARY KEY,
  nombre     VARCHAR(100) NOT NULL,
  correo     VARCHAR(100) UNIQUE,
  edad       INT CHECK (edad >= 18),
  estado     VARCHAR(20) DEFAULT 'ACTIVO'
);
```
*Note:* **PRIMARY KEY** unique and not null · **NOT NULL** required · **UNIQUE** without repetitions · **CHECK** value rule · **DEFAULT** default value.
> Narration: This is the class example. The primary key is unique and not null. Not null makes the name mandatory. Unique prevents repeated emails. Check forces the age to be greater than or equal to eighteen, and default assigns the active status when no other status is indicated. Foreign keys are declared with foreign key, for referential integrity.

### DML: the CRUD cycle
```
INSERT INTO usuarios (id_usuario, nombre, correo, edad)
VALUES (1, 'Ana', 'ana@mail.com', 25);

SELECT nombre, edad FROM usuarios WHERE estado = 'ACTIVO';

UPDATE usuarios SET edad = 26 WHERE id_usuario = 1;

DELETE FROM usuarios WHERE id_usuario = 1;
```
*Note:* Note: UPDATE and DELETE **without WHERE** affect **all** the rows in the table.
> Narration: Insert into adds a record. Select queries the columns you request, and where filters the rows. Update modifies existing records and deletes them. Be careful: if you forget the where clause, update and delete affect all rows in the table.

### Filter, sort and paginate
| Clause | Example | What are you doing |
|---|---|---|
| BETWEEN | age BETWEEN 18 AND 30 | Range, includes extremes |
| IN | state IN ('ACTIVE','PENDING') | Any from a list |
| LIKE | name LIKE 'A%' | Pattern: % multiple characters, _ one |
| ORDER BY | ORDER BY age DESC | Order; ascending by default |
| LIMIT / OFFSET | LIMIT 10 OFFSET 20 | Page: omit 20 and bring 10 |
> Narration: To filter, between takes a range and includes the extremes. In accepts any value from a list. Like looks for patterns: the percentage replaces multiple characters and the underscore replaces a single character. Order by orders, and by default is ascending. Limit and offset are used for pagination: offset twenty skips the first twenty records and limit ten brings in the next ten.

### Relational algebra: the theoretical basis of SQL
| Operator | Yam | In SQL |
|---|---|---|
| σ | Selection | WHERE |
| π | projection | SELECT columns |
| × | Cartesian product | CROSS JOIN |
| ∪ ∩ − | Union, intersection, difference | UNION, INTERSECT, EXCEPT |
| ⋈ | Join | JOIN … ON |
| ρ | Rename | AS |
> Narration: Relational algebra is the theoretical basis of S Q L. Selection, sigma, is equivalent to where: filters rows. The projection, pi, is equivalent to the columns of the select. The Cartesian product generates all the combinations, which is the cross join. Union, intersection, and difference work with sets of rows. Join combines related tables, and rename is equivalent to as.

### Set theory applied to joins
**INNER JOIN**
**LEFT JOIN**
*RIGHT JOIN is the same, but preserving everything in the right table.*
> Narration: Joins are understood with set theory. The inner join returns only matches, like an intersection. The left join keeps everything in the left table and adds the matches from the right; If there is no pair, null remains. The right join does the same from the right side.

### Quiz: The age must never be less than 18 and the status must be 'ACTIVE' if not indicated. What restrictions do you use?
- a) CHECK (age >= 18) and DEFAULT 'ACTIVE'
- b) UNIQUE and PRIMARY KEY
- c) NOT NULL and FOREIGN KEY
- d) INDEX and VIEW
**Correct: a** — CHECK validates the age rule; DEFAULT gives the default value.

### Quiz: A screen shows 10 users per page, sorted by name. How do you check page 3?
- a) ORDER BY name LIMIT 3
- b) WHERE pagina = 3
- c) ORDER BY name LIMIT 10 OFFSET 20
- d) GROUP BY name LIMIT 30
**Correct: c** — Page 3 = skip 20 (pages 1 and 2) and bring in 10.

### Quiz: The expression σ age>=18 (Users) from relational algebra is equivalent in SQL to:
- a) SELECT age FROM users
- b) SELECT * FROM users WHERE age >= 18
- c) SELECT * FROM users ORDER BY age
- d) DELETE FROM users WHERE age >= 18
**Correct: b** — σ (selection) = WHERE: Filters rows and does not change columns.

### Case study
**Prompt:** A bookstore stores books and their authors (one author per book). ==Write the restrictions of the book table== (id, required title, unique ISBN, price greater than 0, author) ==and the query of the 5 most expensive books between Q50 and Q200.==
**Solution:**
- **id** INT PRIMARY KEY · **title** VARCHAR(150) NOT NULL
- **isbn** VARCHAR(20) UNIQUE · **price** DECIMAL(8,2) CHECK (price > 0)
- **author_id** INT with FOREIGN KEY to author(author_id)
- `SELECT * FROM book WHERE price BETWEEN 50 AND 200`
- `ORDER BY price DESC LIMIT 5`

### Exam summary
- **DDL** structure · **DML** data · **DCL** permissions · **TCL** transactions
- Constraints: PRIMARY KEY, NOT NULL, UNIQUE, CHECK, DEFAULT, FOREIGN KEY
- UPDATE and DELETE **without WHERE** affect all rows
- BETWEEN · IN · LIKE · ORDER BY · LIMIT + OFFSET to paginate
- σ = WHERE · π = SELECT columns · ⋈ = JOIN
> Narration: Takeaway for the exam: D D L defines the structure and D M L handles the data. The restrictions are primary key, not null, unique, check, default and foreign key. Update and delete without where affect all rows. To paginate, limit with offset is used. And in relational algebra, sigma is where, pi is the columns of the select, and join joins tables. Success in your private life!

## 05 - Data integrity- referential, domain, and cascading actions
*Spec:* `specs/Database Systems 1 - 05 - Data integrity- referential, domain, and cascading actions.json` · Source: class slides

### ==Data integrity==: referential, domain and waterfall
*What happens to the children when the parent is deleted · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 5</sub>
> Narration: Database review one. Topic: data integrity. We will look at integrity types and what happens to child records when the parent is deleted or changed. Then, three exam-type questions and an applied case.

### Three types of integrity
| guy | What guarantees | Mechanism |
|---|---|---|
| Of entity | Each row is unique and identifiable | PRIMARY KEY: unique and not null |
| Referential | Every FK points to a PK that exists, or is NULL | FOREIGN KEY ... REFERENCES |
| Domain | Each column only accepts valid values | Data type, NOT NULL, CHECK, DEFAULT |
> Narration: Data integrity has three types. The entity guarantees that each row is unique and identifiable, and is achieved with the primary key, which is unique and not null. The referential guarantees that every foreign key points to a primary key that exists, or is null. And the domain guarantees that each column only accepts valid values, with the data type, not null, check and default.

### Referential integrity: foreign key with actions
```
CREATE TABLE factura (
  id_factura INT PRIMARY KEY,
  id_cliente INT,
  total      DECIMAL(10,2) CHECK (total >= 0),
  FOREIGN KEY (id_cliente)
    REFERENCES cliente (id_cliente)
    ON DELETE RESTRICT
    ON UPDATE CASCADE
);
```
*Note:* **ON DELETE** and **ON UPDATE** define what the DBMS does with the children when the parent is deleted or changes their key.
> Narration: In the invoice table, the foreign key points to customer. Look at the final two clauses: on delete and on update. They define what the engine does with the invoices, which are the children, when the client, who is the parent, deletes or changes their key. Here, deleting the customer is rejected, and changing its key is propagated to the invoices.

### Actions when deleting the parent
| action | What happens to the children | use it when |
|---|---|---|
| RESTRICT / NO ACTION | Reject deletion if there are children | History cannot be lost |
| CASCADE | Also delete the children | Children have no meaning without the father |
| SET NULL | Leave the FK at NULL | The children are preserved; the FK accepts NULL |
| SET DEFAULT | Set the default value | InnoDB does not support it |
> Narration: Restrict or no action rejects deleting the parent if it still has children. Used when history cannot be lost. Cascade also deletes children, and is used when children are meaningless without the parent. Set null leaves the foreign key null, so the children are preserved, but the column must accept nulls. And set default sets a default value, although InnoDB, the MySQL engine, does not support it.

### Example: delete a customer that has 3 invoices
1. **RESTRICT** — DELETE fails: customer has invoices
2. **CASCADE** — The client is deleted and also his 3 invoices
3. **SET NULL** — the client is deleted; the 3 invoices remain with client_id in NULL
> Narration: Let's look at the typical case: deleting a customer who has three invoices. With restrict, the delete fails. With cascade, the client is deleted and also its three invoices. And with set null, the client is deleted, and the invoices are left without an assigned client, with the foreign key set to null.

### Domain integrity and constraints
**Domain**
**Constraint**
*In MySQL, foreign keys are only applied with the InnoDB engine: MyISAM ignores them.*
> Narration: The domain is the set of valid values in a column, for example, an age between eighteen and one hundred and twenty. The constraints are the mechanism with which the engine imposes that domain: check, not null, default and the data type. An important detail: in MySQL foreign keys are only applied with the InnoDB engine. The MyISAM engine ignores them.

### Quiz: You must prevent the deletion of a client that has already issued invoices. What ON DELETE action does it use?
- a) CASCADE
- b) SET NULL
- c) RESTRICT
- d) SET DEFAULT
**Correct: c** — RESTRICT rejects deletion of the parent as long as it has children.

### Quiz: When you delete an order, its detail lines should automatically disappear. What do you configure?
- a) ON DELETE CASCADE in the FK of the detail towards the order
- b) ON DELETE RESTRICT in the FK of the detail
- c) ON DELETE SET NULL in the detail FK
- d) An index on the order table
**Correct: a** — CASCADE propagates deletion from the parent to the children.

### Quiz: In MySQL an FK is declared, but parents who have children can be deleted. What is the most likely cause?
- a) CASCADE is the default action
- b) Missing hash index in FK
- c) Father's PK is not unique
- d) The table uses MyISAM, which ignores FKs
**Correct: d** — Only InnoDB applies foreign keys; MyISAM ignores them.

### Case study
**Prompt:** A library has members, books, copies, loans and librarians. You cannot delete a partner with loans; When you remove a book, its copies are deleted; If a librarian is removed, their loans remain unassigned. ==Define the ON DELETE actions and the loan status domain.==
**Solution:**
- **Loan → Member:** ON DELETE **RESTRICT**: history is not lost
- **Copy → Book:** ON DELETE **CASCADE**: without a book there are no copies
- **Loan → Librarian:** ON DELETE **SET NULL** (column accepts NULL)
- Domain: `state VARCHAR(10) CHECK (state IN ('ACTIVE','RETURNED'))`
- All tables with **InnoDB** engine, so that the FKs are applied

### Exam summary
- Integrity: **entity** (PK) · **referential** (FK) · **domain** (CHECK, type)
- **RESTRICT** prevents deletion **CASCADE** deletes children · **SET NULL** leaves them orphaned
- **SET DEFAULT** is not supported by InnoDB
- Domain = valid values; **constraint** = mechanism that imposes it
- In MySQL the FKs only work with **InnoDB**
> Narration: Takeaway to the exam: there is entity, referential, and domain integrity. Restrict prevents deleting the parent, cascade deletes the children, and set null leaves them without a parent. Set default is not supported by InnoDB. The domain is the valid values, and the constraint is the mechanism that enforces them. And in MySQL, foreign keys only work with InnoDB. Success in your private life!

## 06 - Indexes- B-Tree vs Hash and index optimization
*Spec:* `specs/Database Systems 1 - 06 - Indexes- B-Tree vs Hash and index optimization.json` · Source: class slides

### ==Indices==: B-Tree, Hash and how to optimize them
*What they speed up, what they cost and when to use them · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 6</sub>
> Narration: Database review one. Topic: indexes. We will see what they are, the difference between B Tree and hash, the index types and how to optimize them. Then, three exam-type questions and an applied case.

### What is an index?
- Auxiliary structure that **speeds up searches**: avoids traversing the entire table
- Costs **extra space** on disk and memory
- Makes **INSERT, UPDATE and DELETE** slower: the index must be updated
*You win in reading and you pay in writing.*
> Narration: An index is an auxiliary structure that speeds up searches, because it avoids traversing the entire table row by row. But it has a cost: it takes up extra space, and it makes writes slower, because each insert, update or delete must also update the index. You win in reading and you pay in writing.

### B-Tree vs. Hash
**B-Tree**
- Logarithmic search
- Used for =, <, >, BETWEEN and ORDER BY
- Also to LIKE 'abc%' (prefix)
- It is the default type
**Hash**
- Constant time search
- It only works for equality (=)
- Does not work for ranges or ordering
- Typical MEMORY engine
*In InnoDB, the B-Tree index is actually a B+Tree.*
> Narration: The B Tree is a balanced and ordered tree. The search is logarithmic, and is used for equality, comparisons, between, order by, and also for like when the pattern begins with fixed text. It is the default type. The hash applies a function that takes the value to a bucket. The search is in constant time, but it only works for equality: it does not work for ranges or ordering. It is typical of the MEMORY engine. And in InnoDB, the B Tree is actually a B plus Tree.

### Create and review indexes
```
CREATE INDEX idx_apellido
  ON empleados (apellido);

CREATE UNIQUE INDEX idx_correo
  ON empleados (correo);

CREATE INDEX idx_depto_fecha
  ON empleados (id_depto, fecha_ingreso);

SHOW INDEX FROM empleados;
```
*Note:* The composite index follows the **left prefix rule**: it works for (dept_id) and (dept_id, entry_date), but not for entry_date alone.
> Narration: This is how indexes are created. Create index on last name speeds up searches for that field, and create unique index also prevents repeated emails. Show index lists the indexes of a table. The composite index follows the left prefix rule. This department and date index is used to search by department, or by department and date together, but it is not used to search by date alone.

### Index types
| guy | What are you doing |
|---|---|
| Primario / clustered | InnoDB physically sorts the table by PK; there is only one |
| Secondary | Separate structure that points to the row; in InnoDB points to the PK |
| Only | Like the secondary one, but without repeated values |
| Compound | Multiple columns; applies the left prefix rule |
| Full-text | Search for words within long texts |
> Narration: The primary, or clustered, index causes InnoDB to physically sort the table by the primary key, and that is why there can only be one. The secondary is a separate structure that points to the row, and in InnoDB it points to the primary key. The only one avoids repeated ones. The compound covers several columns, with the left prefix rule. And full text is used to search for words within long texts.

### Optimize indexes: what to do and what to avoid
**Index**
- WHERE, JOIN and ORDER BY columns
- High selectivity: many different values
- In compounds: equality first, rank after
**Avoid**
- Redundant or never used indexes
- Functions on the column: WHERE YEAR(date) = 2025
- Columns with few values, such as gender
- Tables with many writes and almost no reads
> Narration: To optimize, index the columns you use in where, join and order by, especially if they have high selectivity, that is, many different values. In a composite index, put the columns with equality first and then the range column. Avoid redundant indexes that are never used. Avoid applying functions on the indexed column, such as date year, because the engine can no longer use the index. Avoid indexing columns with few values, such as gender. And don't over-index tables with lots of writes and almost no reads.

### Verify with EXPLAIN
| field | What does it indicate? |
|---|---|
| type: ALL | Scans the entire table (full table scan): bad signal |
| type: ref/range | Use an index to search |
| key | The index that the engine chose |
| rows | Rows you plan to review: the fewer, the better |

*Note:* **EXPLAIN** is written before the SELECT to see the plan without executing it.
> Narration: To check if an index is used, type explain before the select. If the type is there, the motor runs through the entire table, and it is a bad sign. If it is ref or range, you are using an index. The key column indicates which index you chose, and rows, how many rows you plan to review: the fewer, the better.

### Quiz: A query searches for orders with totals between 100 and 500, sorted by total. What index is appropriate?
- a) Total hash over
- b) B-Tree over total
- c) Full-text over total
- d) no one can help
**Correct: b** — B-Tree maintains the order: it is used for ranges and ORDER BY.

### Quiz: There is a composite index (dept_id, entry_date). What query does NOT take advantage of it efficiently?
- a) WHERE dept_id = 5
- b) WHERE dept_id = 5 AND entry_date > '2025-01-01'
- c) WHERE entry_date > '2025-01-01'
- d) ORDER BY dept_id, entry_date
**Correct: c** — Left prefix rule: without dept_id the index is useless.

### Quiz: A blog receives thousands of entries per second, is hardly consulted and has 8 indexes. What do you recommend?
- a) Remove unnecessary indexes: each index makes each INSERT more expensive
- b) Add more indexes to query better
- c) Make all indexes unique
- d) Change all to hash
**Correct: a** — Each index is updated on each INSERT: with few reads, there are plenty.

### Case study
**Prompt:** An online store has orders(order_id, customer_id, date, status, total) with 5 million rows. The most frequent query: orders from a customer in a range of dates, sorted by date. A report with WHERE YEAR(date) = 2025 is very slow. ==What indexes do you create and how do you correct the report?==
**Solution:**
- The PK order_id is already the **clustered** index in InnoDB
- `CREATE INDEX idx_cli_fecha ON orders (customer_id, date)`: equality first, range later
- That index also resolves the **ORDER BY date** of each customer
- Report: `WHERE date >= '2025-01-01' AND date < '2026-01-01'`, no function on column
- Do not index **state** (few values); check with **EXPLAIN**

### Exam summary
- Index = faster searches, but more space and **slower writes**
- **B-Tree:** equality, ranges and ORDER BY · **Hash:** equality only
- **Clustered:** physical order by PK, one per table · composite: **left prefix**
- Indexes WHERE, JOIN and ORDER BY with high selectivity; don't use functions on the column
- Check with **EXPLAIN**: type ALL = iterates through the entire table
> Narration: Takeaway for the exam: An index speeds up searches, but it takes up space and slows down writes. The B Tree is used for equality, ranges and order by, and the hash only for equality. Clustered sorts the table by the primary key, and compound follows the left prefix. Index the where, join and order by columns, and do not apply functions on them. And always check with explain. Success in your private life!

## 07 - Advanced queries- functions, GROUP BY and HAVING, JOINs, subqueries and CTE
*Spec:* `specs/Database Systems 1 - 07 - Advanced queries- functions, GROUP BY and HAVING, JOINs, subqueries and CTE.json` · Source: class slides

### Queries ==advanced==: group, join and subqueries
*Class exercises with the employees base · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 7</sub>
> Narration: Database review one. Topic: advanced queries. We will see aggregation functions, group by and having, joins with the anti join pattern, subqueries and C T E, using the class exercises with the employees database. Then, three exam-type questions and an applied case.

### Aggregation and date functions
| function | What are you doing | Example |
|---|---|---|
| COUNT | row count | COUNT(*) |
| SUM | Sum values | SUM(salary) |
| AVG | Average; ignore NULLs | AVG(salary) |
| MAX / MIN | Highest and lowest value | MAX(salary) |
| NOW() | Current date and time | WHERE hire_date < NOW() |
| DATE_FORMAT | Format a date | DATE_FORMAT(hire_date, '%Y') |
> Narration: Aggregation functions summarize multiple rows into a single value. Count counts rows, sum sums, avg calculates the average and ignores nulls, and max and min return the largest and smallest. There are also date functions: now returns the current date and time, and date format formats a date, for example to output only the year.

### WHERE vs. HAVING
**WHERE**
**HAVING**
*Logical order: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.*
> Narration: Where filters rows, and it does so before grouping, which is why it can't use aggregation functions. For example, to keep only current records. Having filters groups, after grouping, and yes you can use aggregations, such as keeping only groups with more than twenty thousand employees. The logical order is: from, where, group by, having, select, order by and limit.

### GROUP BY with HAVING (base employees)
```
SELECT dept_no, COUNT(*) AS empleados
FROM dept_emp
WHERE to_date = '9999-01-01'
GROUP BY dept_no
HAVING COUNT(*) > 20000
ORDER BY empleados DESC;
```
*Note:* On this basis, a **current** record has `to_date = '9999-01-01'`.
> Narration: This example counts the current employees in each department. Where leaves only the current records, which in this base have a date equal to nine thousand nine hundred ninety-nine. Group by groups by department, having keeps those that have more than twenty thousand, and ordering them from largest to smallest.

### Anti-join: those who DO NOT have a partner (Exercise 3)
```
SELECT e.first_name, e.last_name, dm.dept_no
FROM dept_manager dm
LEFT JOIN dept_emp de
  ON dm.emp_no = de.emp_no
 AND dm.dept_no = de.dept_no
JOIN employees e ON dm.emp_no = e.emp_no
WHERE de.emp_no IS NULL;
```
*Note:* **Anti-join:** LEFT JOIN and then right WHERE IS NULL = rows **without** partner. INNER only brings matches; LEFT preserves the entire left side.
> Narration: Remember: inner join returns only matches, and left join keeps all rows on the left, with nulls on the other side when there is no match. This allows the anti-join pattern from exercise three: managers who do not appear as employees of their own department. A left join is done, and then a where that asks that the right column be null. Those are the rows without a partner.

### Subquery in FROM against CTE
**Subquery in FROM**
**CTE · WITH**
> Narration: A subquery in the from works like a derived table: the inner query is enclosed in parentheses and is used as if it were a table. In exercise one, first the salaries per employee are grouped and then combined with the rest. A C T E is defined with the word with, before the main query, and gives a name to the subquery. It makes the code more readable than nesting subqueries, as in exercise five.

### CTE: average of the 10 lowest and highest salaries (Exercise 5)
```
WITH bajos AS (
  SELECT AVG(salary) AS prom FROM (
    SELECT salary FROM salaries
    ORDER BY salary ASC LIMIT 10) t
), altos AS (
  SELECT AVG(salary) AS prom FROM (
    SELECT salary FROM salaries
    ORDER BY salary DESC LIMIT 10) t
)
SELECT bajos.prom / altos.prom * 100 AS porcentaje
FROM bajos, altos;
```
> Narration: Here the so-called low C T E calculates the average of the ten lowest salaries, and the so-called high one, the average of the ten highest. The final query combines them and calculates what percentage the low average represents compared to the high average. Each step has a name, and is read from top to bottom.

### Quiz: Departments with more than 20,000 current employees are wanted. Where does the counting condition go?
- a) In WHERE with COUNT(*) > 20000
- b) In GROUP BY
- c) In HAVING COUNT(*) > 20000
- d) In ORDER BY
**Correct: c** — The condition on an aggregate filters groups: it goes in HAVING.

### Quiz: Managers who are NOT listed as employees of their department are needed. What pattern do you use?
- a) INNER JOIN and WHERE IS NOT NULL
- b) CROSS JOIN with DISTINCT
- c) UNION with the dept_emp table
- d) LEFT JOIN and WHERE de.emp_no IS NULL
**Correct: d** — Anti-join: LEFT JOIN and then IS NULL on the right table.

### Quiz: We want to compare the average of the 10 lowest salaries with that of the 10 highest, without nesting subqueries. What do you use?
- a) to cursor
- b) A CTE with WITH
- c) A materialized view
- d) to trigger
**Correct: b** — The CTE names each step and avoids nested subqueries.

### Case study
**Prompt:** In the employees base, management asks for the department whose current manager manages the largest payroll: name of the manager, department, and total current salaries. ==Describes joins, filters, and grouping.==
**Solution:**
- **JOIN** dept_manager → employees (name) and departments (dept name)
- **JOIN** dept_emp and salaries: department employees and their salaries
- Only current: `to_date = '9999-01-01'` in manager, employee and salary
- `SUM(s.salary)` with **GROUP BY** manager and department
- `ORDER BY total DESC LIMIT 1`: keeps the largest spreadsheet

### Exam summary
- **COUNT, SUM, AVG, MAX, MIN** summary rows · AVG ignores NULL
- **WHERE** filters rows before grouping · **HAVING** filters groups
- **INNER** = matches **LEFT** = entire left side
- **Anti-join:** LEFT JOIN + right WHERE IS NULL
- **CTE (WITH):** named subqueries, more readable than nesting them
> Narration: Takeaway: Aggregation functions summarize rows, and avg ignores nulls. Where filters rows before grouping, and having filters groups. Inner join brings in matches, and left join keeps the entire left side. The anti join is a left join with right where is null. And a C T E, with with, gives names to the subqueries and makes them more readable. Success in your private life!

## 08 - Views, sessions and transactions- ACID, COMMIT and ROLLBACK, deadlocks
*Spec:* `specs/Database Systems 1 - 08 - Views, sessions and transactions- ACID, COMMIT and ROLLBACK, deadlocks.json` · Source: class slides

### Views, ==transactions== and deadlocks
*ACID · COMMIT and ROLLBACK · Coffman conditions · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 8</sub>
> Narration: Database review one. Topic: views, transactions and deadlocks. We will see what a view is for, the A C I D, commit and rollback properties, and why a deadlock occurs. Then, three exam-type questions and an applied case.

### View: a named saved query
```
CREATE VIEW v_directorio AS
SELECT e.emp_no, e.first_name, e.last_name, d.dept_name
FROM employees e
JOIN dept_emp de ON de.emp_no = e.emp_no
 AND de.to_date = '9999-01-01'
JOIN departments d ON d.dept_no = de.dept_no;

SELECT * FROM v_directorio WHERE dept_name = 'Sales';
```
*Note:* Does not save data: runs every time. It serves to **simplify** queries, provide **security** (hide columns, such as salary) and **abstract** the schema.
> Narration: A view is a named stored query, used as if it were a virtual table. Here, the directory view links employees to their current department. The view does not save data: it runs the query every time it is used. It serves to simplify repeated queries, to provide security, hiding columns such as salary, and to abstract the schema.

### Transaction: a logical unit of work
```
START TRANSACTION;

UPDATE accounts SET balance = balance - 100 WHERE id = 1;
UPDATE accounts SET balance = balance + 100 WHERE id = 2;

COMMIT;      -- confirms everything
-- ROLLBACK; -- undoes everything
```
*Note:* **All or nothing.** Each connection to the base is a **session**; its locks are released upon completion of the transaction.
> Narration: A transaction is a logical unit of work. Start transaction opens it. Here one account is debited and another is credited. Commit commits everything, and rollback undoes everything. It's all or nothing. Each connection to the database is a session, and the locks taken by a transaction are released when it ends.

### ACID Properties
| Property | Means | Mechanism |
|---|---|---|
| Atomicity | all or nothing | Undo / rollback |
| Consistency | From a valid state to a valid state | Restrictions: PK, FK, CHECK |
| Isolation | Concurrent transactions do not interfere | Locks and isolation levels |
| Durability | The confirmed survives to fall | Redo log, write to disk |
> Narration: The A C I D properties are four. Atomicity: all or nothing, and is achieved with undo and rollback. Consistency: the base goes from one valid state to another valid state, respecting the constraints. Isolation: Concurrent transactions do not interfere with each other, with locks and isolation levels. And durability: what is confirmed survives a fall, thanks to the redo log.

### Deadlock: Coffman's 4 Conditions
| Condition | in a database |
|---|---|
| Mutual exclusion | An exclusive lock: a single transaction at a time |
| Holding and waiting | Holds a lock while waiting for another |
| Non-appropriation | The lock cannot be removed by force |
| circular wait | A waits for B and B waits for A |

*Note:* **Four** must be met at the same time for there to be a deadlock.
> Narration: A deadlock occurs when two transactions wait for each other and neither can move forward. For this to happen, Coffman's four conditions must be met. Mutual exclusion: An exclusive lock is held by a single transaction. Hold and wait: Holds one lock while waiting for another. Non-appropriation: The lock cannot be forcibly removed. And circular waiting: A waits for B, and B waits for A.

### Class demo: how a deadlock occurs
1. **Session 1** — update account 1 and lock that row
2. **Session 2** — update account 2 and lock that row
3. **Session 1** — ask for row 2 and wait for session 2
4. **Session 2** — ask for row 1 and wait for session 1: circular wait
5. **InnoDB** — detects deadlock and ROLLBACK a victim (error 1213)
> Narration: In the demo class there is a table of accounts. Session one updates account one, and session two updates account two. Each one blocks their row. Then session one orders row two and waits, and session two orders row one and also waits. It's a circular wait. InnoDB detects the deadlock and rolls back one of the transactions, the victim, with error one thousand two hundred and thirteen.

### How to prevent deadlocks
- Access the rows **always in the same order**
- Keep transactions **short**
- Use proper **indexes**: they lock fewer rows
- Retry the transaction that was chosen as a victim
*Breaking the circular wait is the most practical way to avoid them.*
> Narration: To prevent deadlocks: always access rows in the same order, keep transactions short, and use appropriate indexes, because fewer rows are locked this way. And if it happens anyway, have the application retry the victim transaction. The most practical thing is to break the circular wait.

### Quiz: HR HH. You should check the name and department of the employees, but not see the salaries. What is the most appropriate?
- a) Give them access to all tables
- b) A view with the columns allowed, with permission only on it
- c) Duplicate the tables for them
- d) A trigger that hides salaries
**Correct: b** — A view exposes only allowed columns - security and abstraction.

### Quiz: A transfer debits account A and the server goes down before crediting account B. Upon restart, the debit was undone. Which ACID property was satisfied?
- a) Atomicity
- b) Durability
- c) Isolation
- d) Consistency
**Correct: a** — Atomicity: all or nothing. If it was not completed, it is completely undone.

### Quiz: Session 1 has row 1 and requests row 2; session 2 has row 2 and asks for 1. What Coffman's condition is and how is it prevented?
- a) Mutual exclusion; remove all locks
- b) Non-appropriation; remove blockages by force
- c) Circular wait; access rows always in the same order
- d) Holding and waiting; add more memory
**Correct: c** — A waits for B and B waits for A: circular wait. It is avoided with a fixed order.

### Case study
**Prompt:** A bank keeps accounts (id, balance). Two nightly processes transfer between the same accounts in opposite directions and sometimes fail with error 1213. Additionally, audit must see the movements without seeing the balances. ==Diagnose the error and propose the solution.==
**Solution:**
- Error 1213 is a **deadlock**: circular wait between two transactions
- Always block accounts in the **same order** (first the one with the lowest ID)
- **Short** transactions: START TRANSACTION … COMMIT without unnecessary steps
- The application **retries** the transaction that InnoDB chose as a victim
- Audit: a **view** with the movements and without balances, with permission only on it

### Exam summary
- **View** = saved query: simplifies, secures and abstracts
- **Transaction:** START TRANSACTION → **COMMIT** confirm · **ROLLBACK** undo
- **ACID:** atomicity · consistency · insulation · durability
- **Deadlock:** Coffman = mutex, hold and wait, non-preemption, circular wait
- Prevention: **same order**, short transactions, good indexes, retry
> Narration: Takeaway for the exam: A view is a saved query that simplifies, secures, and abstracts. A transaction is committed with commit and rolled back with rollback. The A C I D properties are atomicity, consistency, isolation and durability. Deadlock requires Coffman's four conditions, and is prevented by always accessing in the same order, with short transactions and good indexes. Success in your private life!

## 09 - Stored procedures, user functions, cursors and handlers
*Spec:* `specs/Database Systems 1 - 09 - Stored procedures, user functions, cursors and handlers.json` · Source: class slides

### Procedures, ==functions==, cursors and handlers
*Programming within the database · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 9</sub>
> Narration: Database review one. Topic: programming within the database. We will look at stored procedures, user functions, cursors, and error handling with handlers. Then, three exam-type questions and an applied case.

### Stored procedure vs function
**Procedimiento · CALL**
- IN, OUT and INOUT parameters
- Can execute DML and transactions
- Can return multiple resultsets
**Function (UDF) RETURNS**
- Returns a single value
- Used within a SELECT or WHERE
- You should not modify data
*Both run inside the database: less network traffic and reusable logic.*
> Narration: A stored procedure is created with create procedure and executed with call. It accepts input, output, and I/O parameters, can execute inserts, updates, and transactions, and can return multiple results. A user function is created with create function and returns a single value with returns. That is why it can be used within a select or a where, and should not modify data. In both cases, the logic runs inside the database, so there is less network traffic and it can be reused.

### A procedure with IN and OUT parameters
```
DELIMITER //
CREATE PROCEDURE sp_depto_empleados(
  IN p_depto CHAR(4), OUT p_total INT)
BEGIN
  SELECT COUNT(*) INTO p_total
  FROM dept_emp
  WHERE dept_no = p_depto AND to_date = '9999-01-01';
END //
DELIMITER ;

CALL sp_depto_empleados('d005', @total);
SELECT @total;
```
*Note:* **DELIMITER //** changes the terminator so that `;` can be used within the procedure body.
> Narration: This procedure receives a department as an input parameter and returns the total number of current employees in an output parameter. The body goes between begin and end. Delimiter changes the terminator, so that semicolons can be used inside the body. It is executed with call, and the result is read from the output variable.

### Control structures
| Structure | What is it for? |
|---|---|
| IF / ELSEIF / CASE | make decisions |
| LOOP … END LOOP | Cycle that is cut with LEAVE |
| WHILE … DO | Repeat as long as the condition is true |
| REPEAT … UNTIL | Repeat until the condition is true |
| LEAVE / ITERATE | Exit the cycle / go to the next lap |
> Narration: Within a procedure there are control structures. If, elseif and case are used to make decisions. Loop is a loop that is cut with leave. While repeats as long as the condition is true, and repeat repeats until it is true. Leave exits the loop, and iterate moves on to the next loop.

### Cursor: go through rows one by one (example class)
```
DECLARE done BOOLEAN DEFAULT FALSE;
DECLARE b INT;
DECLARE cur1 CURSOR FOR
  SELECT emp_no FROM dept_emp;
DECLARE CONTINUE HANDLER FOR NOT FOUND
  SET done = TRUE;

OPEN cur1;
read_loop: LOOP
  FETCH cur1 INTO b;
  IF done THEN LEAVE read_loop; END IF;
END LOOP;
CLOSE cur1;
```
*Note:* Mandatory order of DECLARE: **variables → cursors → handlers**.
> Narration: A cursor cycles through the result of a query row by row. It is declared with declare cursor for select, opened with open, read within a loop with fetch, and closed with close. To know when the rows are finished, a handler is declared for not found that activates a variable, here called done. Within the loop, if done is true, exit with leave. And remember the order of the declarations: first variables, then cursors and finally handlers.

### Handlers: error handling
| Handler/condition | What are you doing |
|---|---|
| CONTINUE | Handle the error and continue running |
| EXIT | Handle the error and terminate the block |
| SQLEXCEPTION | Catch errors |
| SQLWARNING | Capture warnings |
| NOT FOUND | Detects the end of a cursor |
| 1062 / SQLSTATE '23000' | Duplicate key |

*Note:* **SIGNAL** throws an error of its own. Handlers are declared after variables.
> Narration: Handlers handle errors and conditions. Continue handles the error and continues executing, and exit handles the error and ends the block. Conditions can be sqlexception, which catches errors, sqlwarning, which catches warnings, and not found, which catches the end of a cursor. You can also use MySQL code, such as 162 for duplicate key, or a sqlstate. And signal allows you to throw your own error.

### Exercise 6: cursor versus set query
**Cursor**
**By sets**
*SQL is designed to work in sets: the cursor is the last resort.*
> Narration: In exercise six, a cursor procedure goes through about three hundred thousand employees and makes two queries for each one, to find the largest salary increase. It works, but it's slow. It is best solved by sets, with a single query that uses the lag function or a join of the table with itself. S Q L is designed to work in sets, so the cursor is the last resort.

### Quiz: A routine is needed that receives a department and returns its total employees, to use within a SELECT. What do you believe?
- a) A procedure that is executed with CALL
- b) A view
- c) to trigger
- d) A function with RETURNS
**Correct: d** — The function returns a value and is used within a SELECT; the procedure is invoked with CALL.

### Quiz: In a cursor procedure, how do you detect that there are no more rows?
- a) DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE
- b) IF cursor IS NULL THEN LEAVE
- c) With a COMMIT inside the loop
- d) With CLOSE before the FETCH
**Correct: a** — The NOT FOUND handler sets the flag when FETCH no longer returns rows.

### Quiz: A procedure must display a message and terminate its block if an attempt is made to insert a duplicate key (error 1062). What does it declare?
- a) DECLARE CONTINUE HANDLER FOR NOT FOUND
- b) DECLARE cur CURSOR FOR 1062
- c) DECLARE EXIT HANDLER FOR 1062
- d) SIGNAL SQLSTATE '00000'
**Correct: c** — EXIT ends the block after handling the error; 1062 is the duplicate key.

### Case study
**Prompt:** In the employees base, a procedure is requested to register an employee in dept_emp. If the key is repeated (error 1062) it must respond 'already exists' without stopping the caller, and also return the current department total. ==Describe its structure.==
**Solution:**
- `CREATE PROCEDURE sp_employee_registration(IN p_emp INT, IN p_dept CHAR(4), OUT p_total INT)`
- `DECLARE EXIT HANDLER FOR 1062 SELECT 'already exists'`, after variables
- `INSERT INTO dept_emp...` inside the BEGIN…END block
- `SELECT COUNT(*) INTO p_total` of the current records of the department
- It is invoked with `CALL sp_high_employee(10001, 'd005', @total)`

### Exam summary
- **Procedure:** CALL, IN/OUT/INOUT parameters · **Function:** RETURNS, a value, within the SELECT
- **Cursor:** DECLARE → OPEN → FETCH in a loop → CLOSE
- End of cursor: **CONTINUE HANDLER FOR NOT FOUND**
- **CONTINUE** continues · **EXIT** ends the block · **SIGNAL** throws its own errors
- DECLARE order: **variables → cursors → handlers** · better by sets than by cursor
> Narration: Takeaway for the exam: the procedure is executed with call and takes input and output parameters, and the function returns a value and is used within a select. The cursor is declared, opened, fetched in a loop, and closed, and the end is detected with a handler for not found. Continue continues executing, exit ends the block, and signal throws its own errors. Declare variables first, then cursors and finally handlers, and always prefer set queries. Success in your private life!

## 10 - Dynamic queries, SQL injection and execution plans (EXPLAIN)
*Spec:* `specs/Database Systems 1 - 10 - Dynamic queries, SQL injection and execution plans (EXPLAIN).json` · Source: class slides

### Queries ==dynamic==, SQL injection and EXPLAIN
*Build queries at runtime without opening the door to attacks · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 10</sub>
> Narration: Database review one. Topic: dynamic queries. We will see how queries are put together at runtime, the risk of S Q L injection, how to avoid it with prepared statements, and how to read an execution plan with explain. Then, three exam-type questions and an applied case.

### Dynamic query in MySQL (class example)
```
CREATE PROCEDURE sp_test_dynamic_sql(_min INT, _max INT)
BEGIN
  SET @s = CONCAT('SELECT * FROM authors WHERE id BETWEEN ',
                  _min, ' AND ', _max);
  PREPARE stmt1 FROM @s;
  EXECUTE stmt1;
  DEALLOCATE PREPARE stmt1;
END
```
*Note:* **PREPARE** compiles the text · **EXECUTE** runs it · **DEALLOCATE PREPARE** releases. Useful when filters, tables or order changes.
> Narration: A dynamic query is a query whose text is assembled at runtime. In this class example, set assembles the text with concat, using the minimum and maximum parameters. Prepare then compiles that text, execute executes it, and deallocate prepare releases the statement. It is useful when filters, tables or order changes depending on what the user requests.

### Where is the SQL executed?
**in the database**
- Less network traffic
- Permissions by procedure
- Logic reusable by various applications
**in the app**
- Easier to version and test
- The SQL lives in the **Model**, separate from the view
- Use prepared language statements
*Both options exist: it is decided by security, maintenance and performance.*
> Narration: Dynamic SQL can be executed within the database, in a stored procedure, or in the application. There is less network traffic in the database and permissions can be given by procedure. In the application, the S Q L lives in the model layer of the M V C pattern, and is easier to version and test. It is decided based on safety, maintenance and performance.

### The risk: SQL injection
```
-- Unsafe code: user input is concatenated
"SELECT * FROM usuarios WHERE correo = '" + entrada + "'"

-- The attacker writes:   ' OR '1'='1
SELECT * FROM users WHERE email = '' OR '1'='1'

-- The condition is always true: it returns ALL users
```
*Note:* User input is interpreted as **SQL code**, not data.
> Narration: The risk of concatenating is S Q L injection. Here the code joins the text that the user types into the query. If the attacker types quote, or, quote one quote equals quote one, the condition is always true and the query returns all users. The input was interpreted as code S Q L, not as data.

### The solution: prepared statements with parameters
```
PREPARE stmt FROM
  'SELECT * FROM usuarios WHERE correo = ?';
SET @c = 'ana@mail.com';
EXECUTE stmt USING @c;
DEALLOCATE PREPARE stmt;
```
*Note:* The value travels as **data**, never as code. Complements with **validation** of the input and **least privilege** for the application user.
> Narration: The solution is prepared statements with parameters. The question mark marks the place of the value, and execute using it gives you the data separately. Thus, even if the user writes quotes or reserved words, the value travels as data and never as code. It is complemented by validating the input and giving minimum privilege to the application user.

### Read an execution plan with EXPLAIN
| field | What does it indicate? |
|---|---|
| type: ALL | Full scan: scan the entire table |
| type: const/ref/range | Use an index to search |
| key | The index that the optimizer chose |
| rows | Rows you plan to review |
| Extra: Using filesort / temporary | Sort or use temporary table: expensive |
> Narration: Explain shows how the optimizer will execute a query. If the type is all, it is a full scan: it scans the entire table. If it is const, ref, or range, you are using an index. The key column indicates which index you chose, and rows, how many rows you plan to review. And on top of that, using filesort or using temporary indicates that you sort or create a temporary table, and that's expensive.

### Query optimization
- Avoid **SELECT ***: request only necessary columns
- Filter early and use **indexes** in WHERE and in JOIN
- Do not apply **functions** on indexed columns
- Prefer **JOIN** over expensive correlated subqueries
*Always measure with EXPLAIN before and after changing a query.*
> Narration: To optimize queries: avoid select asterisk and request only the necessary columns. Filter early and use indexes in where and joins. Don't apply functions on indexed columns, and prefer a join to an expensive correlated subquery. And always measure with explain before and after changing a query.

### Quiz: A search engine creates the SQL by concatenating what the user writes. What is the main risk and its solution?
- a) Slowness; add more indexes
- b) SQLinjection; use prepared with statements parameters
- c) Deadlocks; increase the isolation level
- d) There is no risk if the table is small
**Correct: b** — The input is executed as SQL code. The parameters treat it as data.

### Quiz: An EXPLAIN shows type: ALL and rows: 2,844,047. What does it mean?
- a) Use a unique index
- b) The result has exactly 2.8 million rows
- c) There is a syntax error
- d) Scan the entire table (full scan)
**Correct: d** — type ALL = full scan; rows is the estimate of rows to review.

### Quiz: The user chooses which column to sort a report by. How do you set the ORDER BY safely?
- a) Validating against a whitelist of allowed columns
- b) Directly concatenating the received text
- c) With a parameter? for column name
- d) With SELECT * and sorting in the app
**Correct: a** — The parameters? They are for values, not column names: use a whitelist.

### Case study
**Prompt:** A product finder has optional filters (name, category, price) and order chosen by the user. Concatenate everything, and with the name ' OR '1'='1 list all the products. Also it takes 8 s: EXPLAIN shows type ALL. ==Correct the layout.==
**Solution:**
- **Prepared statements:** values with `?` and `EXECUTE ... USING`, without concatenating
- Order and columns: **whitelist** (e.g. `name`, `price`), never free text
- Optional filters: each condition is added **with its `?`** only if the filter comes
- Application user with **least privilege**: only SELECT on products
- Performance: index in category and price and confirm with **EXPLAIN** that it is no longer ALL

### Exam summary
- **Dynamic query:** CONCAT + PREPARE → EXECUTE → DEALLOCATE
- Concatenate user input = **SQL injection**
- Solution: **prepared statements** (`?` + EXECUTE USING), validation and least privilege
- Column names: **whitelist**, not parameters
- **EXPLAIN:** type ALL = full scan · key = used index · rows = estimated rows
> Narration: To bring to the exam: a dynamic query is assembled with concat, and executed with prepare, execute and deallocate. Concatenating user input allows S Q L injection. The solution is prepared statements with parameters, more input validation and least privilege. Column names are not passed as parameters: they are validated against a whitelist. And explain shows the plan: type all is a full scan, key is the index used and rows are the estimated rows. Success in your private life!

## 11 - Storage and structures- BLOBs, pages, clustering, distribution and 2PC
*Spec:* `specs/Database Systems 1 - 11 - Storage and structures- BLOBs, pages, clustering, distribution and 2PC.json` · Source: class slides

### ==Storage== and data distribution
*BLOBs · pages · cluster · sharding · two-phase commit · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 11</sub>
> Narration: Database review one. Topic: data storage and distribution. We will see how binaries are saved, what pages are, the difference between cluster and copy, horizontal and vertical distribution, and two-phase commit. Then, three exam-type questions and an applied case.

### BLOB: save binary files in the database
| guy | maximum size | It is used for |
|---|---|---|
| TINYBLOB | 255 bytes | Very small icons |
| BLOB | 64 KB | Small documents |
| MEDIUMBLOB | 16 MB | Photos and PDFs |
| LONGBLOB | 4 GB | Videos and large files |

*Note:* The **MIME type** (image/png, application/pdf) indicates how to interpret the binary. Common alternative: save the file outside and in the base only its **path**.
> Narration: A blob, binary large object, stores binary files within the database. There are four sizes: tiny blob, up to two hundred and fifty-five bytes; blob, up to sixty-four kilobytes; medium blob, up to sixteen megabytes; and long blob, up to four gigabytes. Next to the binary, the mime type is saved, for example image slash png or application slash pdf, to know how to interpret it. A common alternative is to save the file outside and only its path in the base.

### Pages: the disk storage unit
- Minimum disk read and write unit (InnoDB: **16 KB**)
- The entire page is read: take advantage of the **locality** of the data
- **B+Tree** indexes are also saved on pages
- Large BLOBs use overflow pages
*More rows per page means fewer disk reads.*
> Narration: A page is the minimum unit of disk reading and writing. In InnoDB it measures sixteen kilobytes. The entire page is read because it is likely that nearby data will be needed soon, and that is locality. B plus tree indexes are also stored in pages, and large blobs use overflow pages. The more rows that fit on a page, the fewer disk reads are required.

### Clustering vs. copy
**Cluster**
- Availability: one node takes the place of another
- Share the load
- The nodes are coordinated
**Copy/replica**
- Serves as a backup
- Distribute the readings
- By itself it does not provide high availability
*Cluster = system that works together · copy = duplicate data.*
> Narration: A cluster is several nodes working as a single system. It provides availability, because if one node fails, another takes its place and distributes the load. A copy or replica only duplicates the data. It serves as a backup and to distribute readings, but by itself it does not provide high availability.

### Horizontal vs. Vertical Distribution
**Horizontal · sharding**
**Vertical**
> Narration: In horizontal distribution, called sharding, rows are distributed between nodes according to a criterion, for example, customers from zones one to five in one node and those from zones six to ten in another. In the vertical distribution, columns or tables are distributed, for example, the profile data in one node and the photos in another.

### Two-Phase Commit (2PC): Distributed Transactions
1. **Fase 1 · PREPARE** — the coordinator asks all nodes to prepare
2. **Vote** — each node saves in its log and responds "ready" or "can't"
3. **Fase 2 · COMMIT** — if everyone voted "done": global commit
4. **Fase 2 · ABORT** — if one fails: global abort and all rollback
5. **risk** — the coordinator is a critical point: if it falls, the nodes are left waiting
> Narration: Two-phase commit is for distributed transactions. In phase one, the coordinator asks all nodes to get ready, and each node saves to its log and votes ready or can't. In phase two, if everyone voted ready, the coordinator orders a global commit. If one fails, it orders an abort, and everyone rolls back. The risk is that the coordinator is a critical point: if it falls between phases, the nodes are left waiting.

### Structure optimization
- Choose the smallest **data type** you can reach
- Normalize judiciously and **denormalize** only if improvement is measured
- **Partition** large tables, for example by date range
- Archive history and keep BLOBs separate
*Well thought out structures mean that you want to read fewer pages.*
> Narration: To optimize structures: choose the smallest data type you can reach, normalize judiciously, and denormalize only if you measure an improvement. Partition large tables, for example by date range, archive the history tables and keep the blobs separate. This way queries read fewer pages.

### Quiz: An app saves 3 MB profile photos inside the base. What type of data is appropriate?
- a) TINYBLOB
- b) BLOB
- c) MEDIUMBLOB
- d) VARCHAR(255)
**Correct: c** — MEDIUMBLOB supports up to 16 MB; BLOB only 64KB.

### Quiz: A store distributes its customers between two servers according to the zone: zones 1 to 5 in A and 6 to 10 in B. What is the distribution?
- a) Horizontal (sharding): rows are distributed
- b) Vertical: columns are distributed
- c) A highly available cluster
- d) A backup replica
**Correct: a** — Distributing rows according to a criterion is sharding: horizontal distribution.

### Quiz: In a 2PC, one node responded “ready” and another could not get ready. What does the coordinator decide?
- a) global COMMIT
- b) COMMIT only on the node that was ready
- c) Wait indefinitely without deciding
- d) Global ABORT: everyone rolls back
**Correct: d** — A negative vote is enough to abort: the transaction is all or nothing on all nodes.

### Case study
**Prompt:** A medical records app saves patients and their x-rays (8 MB each). Two offices, north and south, consult almost only their own patients and the base becomes saturated. ==Propose how to save the images, how to distribute the data and how to transfer a patient between locations without leaving it halfway.==
**Solution:**
- Radiographs: **MEDIUMBLOB** (up to 16 MB) with its **MIME type**, or external file and only the **path**
- Images in a separate table (**vertical**): the profile is read quickly without loading BLOBs
- One base per location: **horizontal sharding** per location, each one with its patients
- A **replica** of each headquarters as a backup and to distribute readings
- Transfer a patient = distributed transaction: **2PC** (prepare on both commit or global abort)

### Exam summary
- **BLOB** saves binaries + **MIME type**; MEDIUMBLOB up to 16 MB, LONGBLOB up to 4 GB
- **Page:** disk I/O unit (InnoDB 16 KB); take advantage of the locality
- **Cluster** = nodes as a system · **copy** = duplicate data
- **Horizontal** (sharding) distributes rows · **vertical** distributes columns or tables
- **2PC:** prepare → all “ready” = commit; one fails = global abort
> Narration: Takeaway for the exam: a blob stores binaries along with their mime type, and medium blob reaches sixteen megabytes. The page is the unit of reading on disk, sixteen kilobytes in InnoDB. A cluster is nodes that function as a single system, and a copy only duplicates data. Horizontal distribution, or sharding, distributes rows, and vertical distribution distributes columns or tables. And in two-phase commit, if all are ready there is global commit, and if one fails, global abort. Success in your private life!

## 12 - In-memory tables, approval and troubleshooting
*Spec:* `specs/Database Systems 1 - 12 - In-memory tables, approval and troubleshooting.json` · **Note:** Based on course syllabus (no class slides)

### ==in-memory== tables, approval and troubleshooting
*Memory speed, equal environments and how to diagnose failures · 3 questions and an applied case*
<sub>Database Systems 1 · Topic 12</sub>
> Narration: Database review one. Last topic of the course: tables in memory, homologation between environments and troubleshooting. This video is based on the course syllabus. Then, three exam-type questions and an applied case.

### In-memory tables: the MEMORY engine
**MEMORY · RAM**
- Data in RAM: very fast reads and writes
- Default hash indexes
- They are lost when the server is restarted
- No transactions or foreign keys
**InnoDB · disco**
- Data survives a reboot
- Slower than memory
- Supports FK, ACID and row locking
*Typical use of MEMORY: cache, sessions and temporary tables.*
> Narration: In MySQL, the MEMORY engine saves data in RAM. Reads and writes are very fast, and indexes are hashed by default. But it is volatile: data is lost when the server is restarted, and it has no transactions or foreign keys. InnoDB, on the other hand, saves to disk: it is slower, but persistent, with A C I D and row locking. The MEMORY engine is used for cache, sessions and temporary tables.

### Create an in-memory table and a temporary table
```
CREATE TABLE sesiones_activas (
  token      CHAR(32) PRIMARY KEY,
  id_usuario INT,
  expira     DATETIME
) ENGINE = MEMORY;

CREATE TEMPORARY TABLE resultados_tmp
  ENGINE = MEMORY
  SELECT emp_no, salary FROM salaries
  WHERE to_date = '9999-01-01';
```
*Note:* After a restart, the MEMORY table is **empty**: the structure is preserved, the data is not. The **TEMPORARY** table lives only during the session.
> Narration: To create a table in memory, simply indicate engine equal to memory. Here, a table of active sessions. Temporary tables can also be created, which live only during the session. And remember: after a reboot, the memory table is empty; The structure is preserved, but the data is not.

### When to use an in-memory table?
| case | In memory? | Because |
|---|---|---|
| User sessions | Yeah | Ephemeral and highly consulted data |
| Results cache | Yeah | Can be rebuilt if lost |
| Intermediate calculation of a procedure | Yeah | Session Temporary Table |
| Salary history | No | It must be durable and is bulky |
| Payments and invoices | No | Requires transactions and durability |
> Narration: Memory is used for the ephemeral and the highly consulted: user sessions, caches of results that can be reconstructed, and intermediate calculations within a procedure. It is not used for data that must be durable, such as salary history, or for data that requires transactions, such as payments and invoices.

### Homologation: align environments and systems
1. **Inventory** — differences in tables, columns, types, indexes and names between environments
2. **Define the standard** — nomenclature and common types (for example DECIMAL for money)
3. **Versioned scripts** — Migration ALTER and INSERT, reviewed and saved in version control
4. **Apply in stages** — first development and QA, and finally production
5. **Validate yourself** — counts, keys and data match between environments
> Narration: Homologation is aligning structures, data types, nomenclature and data between environments, such as development, QA and production, or between different systems. It begins by inventorying the differences, and defining a common standard, for example, decimal for money. Versioned migration scripts are then written, applied first in development and QA, and finally in production. And it is validated that the counts, keys and data match.

### Troubleshooting: what tool do I use?
| Symptom | Tool or command |
|---|---|
| Slow query | Slow query log and EXPLAIN |
| Long queries or hung connections | SHOW PROCESSLIST |
| Locks and deadlocks | SHOW ENGINE INNODB STATUS |
| Crashes or failures when starting | The server log error |
| Integrity errors | Check FK, UNIQUE and error codes (1062, 1213) |
> Narration: To diagnose a slow query, use the slow query log and explain. To view long queries or hung connections, use show processlist. For locks and deadlocks, show engine innodb status shows the last deadlock detected. Crashes are checked in the error log, and integrity errors are resolved by checking foreign keys, unique constraints, and error codes, such as 162 and 1213.

### Troubleshooting methodology
**Play → Measure → Isolate the cause → Correct**
- **Play**: with the same data and the same load
- **Measure**: slow log, EXPLAIN, PROCESSLIST
- **Isolate the cause**: network, application or database?
- **Correct**: index, rewrite or configuration
*And always **verify** that the problem disappeared and another one did not appear.*
> Narration: The methodology is always the same. First reproduce the problem, with the same data and the same load. Then measure, with the slow log, explain and process list. Then isolate the cause: is it the network, the application or the database? Then correct, with an index, a rewrite or a configuration change. And at the end, verify that the problem disappeared.

### Quiz: A website saves user sessions with constant readings, and can lose them when restarting. What is appropriate?
- a) InnoDB with foreign keys
- b) A board with a MEMORY engine
- c) A LONGBLOB column
- d) A materialized view
**Correct: b** — Ephemeral and widely read fact: MEMORY gives speed; if lost, the user logs in again.

### Quiz: A deadlock is suspected. Which command shows the last deadlock detected by InnoDB?
- a) SHOW TABLES
- b) EXPLAIN
- c) SHOW ENGINE INNODB STATUS
- d) SHOW INDEX
**Correct: c** — SHOW ENGINE INNODB STATUS includes the last deadlock section.

### Quiz: Development uses DOUBLE for prices and production DECIMAL(10,2). What process corrects the difference?
- a) Approval with versioned migration scripts
- b) Truncate table in production
- c) Change development only, no script
- d) Create a view with CAST
**Correct: a** — Homologate = align environments with versioned scripts, tested before production.

### Case study
**Prompt:** In an insurance company, QA stores 'amount' as DOUBLE and production as DECIMAL(10,2). A weekly report takes 40 s in production alone, and the portal sessions table, in InnoDB, makes it slow. ==Propose the plan.==
**Solution:**
- Support **DECIMAL(10,2)** with a **versioned** migration script, tested first in QA
- Slow report: **slow query log** and **EXPLAIN** to search for `type: ALL` and missing index
- Correct with an **index** or rewrite and remeasure with EXPLAIN
- Sessions: table **MEMORY** (or cache); it is acceptable to lose them when restarting
- Check in production: times, row counts and errors

### Exam summary
- **MEMORY:** data in RAM, hash indexes, **volatile**; no transactions or FK
- Use it for **sessions, cache and temporary tables**; not for payments or histories
- **Approval:** inventory → standard → **versioned scripts** → QA → production
- Tools: **slow log, EXPLAIN, PROCESSLIST, INNODB STATUS, error log**
- Method: **reproduce → measure → isolate → correct → verify**
> Narration: Takeaway for the exam: the memory engine stores in RAM, uses hash indexes, and is volatile. It is used for sessions, cache and temporary tables, but not for payments or histories. Certification aligns environments with versioned migration scripts, first in QA and finally in production. To diagnose, use the slow log, explain, processlist, innodb status and the error log. And always follow the method: reproduce, measure, isolate, correct and verify. With this you finish databases one. Success in your private life!

