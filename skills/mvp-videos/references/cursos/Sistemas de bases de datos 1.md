# Sistemas de bases de datos 1

Videos: 12. Nombre en las specs: Sistemas de Bases de Datos 1.

## 01 - Bases de datos, DBMS y modelo relacional (reglas de Codd)
*Spec:* `specs/Sistemas de bases de datos 1 - 01 - Bases de datos, DBMS y modelo relacional (reglas de Codd).json` · Fuente: diapositivas de clase

### Bases de datos, ==DBMS== y modelo relacional
*Reglas de Codd · llaves · explicación, 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: qué es una base de datos, qué es un D B M S, y cómo funciona el modelo relacional con las reglas de Codd. Después, tres preguntas tipo examen y un caso aplicado.

### Dos conceptos que se confunden
**Base de datos**
- Conjunto organizado de datos relacionados entre sí
- Se almacena de forma digital
- Facilita buscar, consultar y recuperar
**DBMS / SGBD**
- Insertar, actualizar y eliminar datos
- Seguridad y control de acceso
- Ejemplos: MySQL, Oracle, SQL Server
*Instalar MySQL es instalar un **DBMS**; la base de datos son las tablas que creas con él.*
> Narración: Primero, dos conceptos que se confunden. Una base de datos es un conjunto organizado de datos relacionados entre sí, almacenado de forma digital para buscar, consultar y recuperar información rápidamente. El D B M S, o sistema de gestión de bases de datos, es el software que la administra: permite insertar, actualizar y eliminar datos, y además da seguridad. MySQL, Oracle y SQL Server son D B M S. Por eso, instalar MySQL es instalar un D B M S. La base de datos son las tablas y los datos que creas con él.

### Modelo relacional: vocabulario
| En la práctica | Término formal | Qué es |
|---|---|---|
| Tabla | Relación | Conjunto de tuplas |
| Fila / registro | Tupla | Un dato completo, sin orden ni duplicados |
| Columna / campo | Atributo | Una propiedad con su tipo de dato |
| Llave primaria (PK) | Identificador | Única y no nula en cada fila |
| Llave foránea (FK) | Referencia | Apunta a la PK de otra tabla |
> Narración: Una base de datos relacional organiza la información en tablas. Su fundamento matemático es la teoría de conjuntos: una tabla es una relación, y una relación es un conjunto de tuplas, es decir, sin orden y sin duplicados. Cada fila es una tupla y cada columna es un atributo. Las tablas se conectan con llaves. La llave primaria identifica cada fila y es única y no nula. La llave foránea apunta a la llave primaria de otra tabla, y así se mantiene la integridad referencial.

### Cardinalidad en un diagrama entidad-relación
**Cliente → 1 a muchos → Mascota**
- **Cliente**: PK id_cliente
- **1 a muchos**: un cliente tiene varias mascotas
- **Mascota**: FK id_cliente (*)
*Uno a uno · uno a muchos · muchos a muchos (con tabla intermedia). En el diagrama: entidades en cuadro, relaciones en rombo, FK con asterisco.*
> Narración: Para diseñar, se usa el diagrama entidad-relación: las entidades van en un cuadro con su nombre, las relaciones en un rombo, los atributos dentro de cada entidad, y las llaves foráneas con un asterisco. La cardinalidad dice cuántos de un lado se relacionan con cuántos del otro: uno a uno, uno a muchos y muchos a muchos. Un cliente con varias mascotas es uno a muchos, y la llave foránea queda en el lado de muchos. Una relación muchos a muchos necesita una tabla intermedia.

### Reglas de Codd (las más preguntadas)
- **Información:** todo dato se representa como valores en tablas
- **Acceso garantizado:** tabla + llave primaria + nombre de columna
- **NULL sistemático:** desconocido o no aplica, no es 0 ni vacío
- **Catálogo en línea:** la metadata también está en tablas
- **Independencia física y lógica** de los datos
- **No subversión:** no se puede saltar la integridad por otra vía
*Sirven para medir qué tan relacional es un DBMS: son 12 reglas más la regla cero.*
> Narración: Las reglas de Codd sirven para medir qué tan relacional es un D B M S. Son doce reglas más la regla cero. La de información dice que todo se representa como valores en tablas, y la de acceso garantizado, que cada dato se alcanza con tabla, llave primaria y nombre de columna. La de tratamiento sistemático del NULL dice que NULL significa desconocido o no aplicable, y que no es cero ni cadena vacía. La del catálogo en línea dice que la metadata también se guarda en tablas y se consulta con el mismo lenguaje. También están la independencia física y lógica de los datos, y la regla de no subversión: nadie puede saltarse la integridad por otro camino.

### Tipos de bases de datos
| Tipo | Idea central | Ejemplo de uso |
|---|---|---|
| Relacionales | Tablas relacionadas por llaves | Facturación, bancos |
| No relacionales | Esquema flexible | Catálogos, caché |
| Jerárquicas | Árbol padre-hijo | Sitios web, registro |
| Orientadas a objetos | Guardan objetos | Aplicaciones OOP |
| Multidimensionales | Cubos con dimensiones | Inteligencia de negocios |
> Narración: Hay varios tipos de bases de datos. Las relacionales usan tablas y llaves, y son lo normal en facturación y bancos. Las no relacionales, como documentos o llave valor, tienen esquema flexible. Las jerárquicas guardan un árbol de padres e hijos, las orientadas a objetos guardan objetos, y las multidimensionales organizan cubos para inteligencia de negocios.

### Modelo relacional: ventajas y desventajas
**Ventajas**
- Menos redundancia de datos
- Mejor integridad y consistencia
- SQL: lenguaje estándar para consultas complejas
**Desventajas**
- Esquema rígido: cambiarlo cuesta
- Escalar horizontalmente es difícil
- Los joins con volúmenes enormes son caros
> Narración: Ventajas del modelo relacional: reduce la redundancia, mejora la integridad y la consistencia, y permite consultas complejas con S Q L, que es un lenguaje estándar. Desventajas: el esquema es rígido, escalar horizontalmente es difícil y los joins sobre volúmenes enormes son caros.

### Quiz: Una ferretería quiere que sea imposible registrar un pedido de un cliente que no existe. ¿Qué usa?
- a) Un índice sobre la tabla de pedidos
- b) Una llave foránea hacia la llave primaria del cliente
- c) Una vista con los clientes activos
- d) Un respaldo diario de la base de datos
**Correcta: b** — La FK garantiza la integridad referencial: no puede apuntar a una PK inexistente.

### Quiz: Un compañero dice: instalé MySQL, ya tengo mi base de datos. ¿Qué es lo preciso?
- a) MySQL es la base de datos y las tablas son el DBMS
- b) Base de datos y DBMS son exactamente lo mismo
- c) MySQL es el lenguaje con el que se consulta
- d) MySQL es el DBMS; la base de datos son los datos que creas con él
**Correcta: d** — DBMS = software que gestiona; base de datos = datos organizados.

### Quiz: En empleados, fecha_baja está vacía para quienes siguen activos. Según Codd, ¿cómo se trata?
- a) Como NULL: desconocido o no aplica, distinto de cero y de vacío
- b) Con el valor cero
- c) Con una cadena vacía
- d) Se elimina la columna de esas filas
**Correcta: a** — Regla de Codd: tratamiento sistemático de NULL, distinto de 0 y de ''.

### Caso práctico
**Enunciado:** Una veterinaria lleva clientes, mascotas y citas en hojas de Excel. El teléfono de un dueño aparece distinto en varias hojas, y hay citas de mascotas que ya no existen. ==¿Cómo la resuelve con el modelo relacional?==
**Solución:**
- Tablas **Cliente**, **Mascota** y **Cita**, cada una con su llave primaria
- El teléfono se guarda **una sola vez**, en Cliente: menos redundancia
- FK Mascota → Cliente (1 a muchos) y FK Cita → Mascota (1 a muchos)
- La **integridad referencial** impide citas de mascotas inexistentes
- El DBMS (por ejemplo MySQL) permite consultar todo con SQL

### Resumen para el examen
- Base de datos = datos organizados; **DBMS** = software que la gestiona
- Relacional: tablas (relaciones), filas (tuplas), columnas (atributos)
- **PK** única y no nula · **FK** apunta a la PK de otra tabla
- Codd: información, acceso garantizado, NULL, catálogo en línea
- Cardinalidad: 1:1 · 1:N · N:M (con tabla intermedia)
> Narración: Para llevar al examen: la base de datos son los datos, el D B M S es el software que la gestiona. En el modelo relacional, las tablas son relaciones, las filas son tuplas y las columnas son atributos. La llave primaria es única y no nula, y la foránea apunta a la primaria de otra tabla. Recuerda las reglas de Codd, sobre todo el NULL y el catálogo en línea, y las cardinalidades. ¡Éxito en tu privado!

## 02 - Modelo entidad-relación: llaves, cardinalidad y tipos de datos
*Spec:* `specs/Sistemas de bases de datos 1 - 02 - Modelo entidad-relación: llaves, cardinalidad y tipos de datos.json` · Fuente: diapositivas de clase

### Modelo ==entidad-relación==: llaves, cardinalidad y tipos de datos
*Cómo se diseña una base de datos antes de crearla · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: el modelo entidad relación. Veremos sus elementos, los tipos de llaves, la cardinalidad y los tipos de datos. Después, tres preguntas tipo examen y un caso aplicado.

### Elementos del diagrama entidad-relación
**Entidad → Relación → Entidad**
- **Entidad**: cuadro con su nombre y sus atributos adentro
- **Relación**: rombo, con la cardinalidad en los extremos
- **Entidad**: llaves foráneas marcadas con asterisco (*)
*Ejemplo de clase: inventario de venta de repuestos de vehículos.*
> Narración: El diagrama entidad relación es el plano de la base de datos. Cada entidad se dibuja como un cuadro con su nombre, y sus atributos van dentro del cuadro. Las relaciones se dibujan con un rombo, y en los extremos se indica la cardinalidad. En la notación de clase, las llaves foráneas se marcan con un asterisco. El ejemplo que vimos fue un inventario de venta de repuestos de vehículos.

### Tipos de llaves
| Llave | Qué es | Ejemplo |
|---|---|---|
| Primaria (PK) | Única y no nula; identifica la fila | id_estudiante |
| Foránea (FK) | Apunta a la PK de otra tabla | Mascota.id_cliente |
| Simple | Un solo campo | id_curso |
| Compuesta | Varios campos juntos | id_estudiante + id_curso |
| Candidata | Posible PK; las demás se vuelven únicas | DPI, correo |
> Narración: Las llaves identifican y conectan. La llave primaria es única y no nula, e identifica cada fila. La llave foránea apunta a la llave primaria de otra tabla, y eso permite la integridad referencial. Una llave puede ser simple, con un solo campo, o compuesta, con varios campos juntos. Y una llave candidata es cualquier campo que podría ser la primaria; la que no se elige queda como única.

### Cardinalidad
| Cardinalidad | Ejemplo | En tablas |
|---|---|---|
| Uno a uno (1:1) | Persona y DPI | FK única en una tabla |
| Uno a muchos (1:N) | Cliente y mascotas | FK en el lado muchos |
| Muchos a uno (N:1) | Mascotas y cliente | Lo mismo, leído al revés |
| Muchos a muchos (N:M) | Estudiante y curso | Tabla intermedia |
| Mínima cero | Cliente sin pedidos | Participación opcional |
> Narración: La cardinalidad dice cuántos registros de un lado se relacionan con cuántos del otro. Puede ser uno a uno, uno a muchos, muchos a uno, o muchos a muchos. En uno a muchos, la llave foránea va en el lado de muchos. En muchos a muchos, no se puede con una sola llave: se necesita una tabla intermedia. Y la cardinalidad cero significa que la participación es opcional, por ejemplo, un cliente que todavía no tiene pedidos.

### Muchos a muchos se resuelve con una tabla intermedia
**Estudiante → Inscripción → Curso**
- **Estudiante**: PK id_estudiante
- **Inscripción**: id_estudiante*, id_curso*, período, nota
- **Curso**: PK id_curso
*Dos relaciones uno a muchos; la llave primaria de la tabla intermedia suele ser compuesta.*
> Narración: Un estudiante se inscribe en muchos cursos, y un curso tiene muchos estudiantes. Eso es muchos a muchos. Se resuelve con una tabla intermedia, aquí llamada inscripción, que lleva una llave foránea hacia estudiante y otra hacia curso, además de datos propios como el período y la nota. Así quedan dos relaciones uno a muchos, y la llave primaria de la tabla intermedia suele ser compuesta.

### Tipos de datos en MySQL
| Tipo | Úsalo para | Ojo |
|---|---|---|
| VARCHAR(n) | Texto variable, como nombres | CHAR es longitud fija |
| INT / BIGINT | Enteros e identificadores | El más pequeño que alcance |
| DECIMAL(p,s) | Dinero y valores exactos | No usar FLOAT |
| DATE / DATETIME | Fechas y fecha con hora | DATETIME incluye la hora |
| BOOLEAN | Verdadero o falso | En MySQL es TINYINT(1) |
> Narración: Cada atributo necesita un tipo de dato. Varchar sirve para texto variable, como nombres, mientras que char tiene longitud fija. Int y big int son para enteros e identificadores, y conviene el más pequeño que alcance. Para dinero se usa decimal, porque guarda valores exactos; float no es recomendable porque redondea. Date guarda fechas, datetime guarda fecha con hora, y boolean guarda verdadero o falso.

### Redundancia de datos y anomalías
| Anomalía | Ejemplo con el proveedor repetido en cada fila |
|---|---|
| De inserción | No puedo registrar un proveedor si aún no vende ningún repuesto |
| De actualización | Cambiar su teléfono obliga a editar cientos de filas |
| De borrado | Al borrar su último repuesto pierdo los datos del proveedor |

*Nota:* Se resuelve separando en tablas y relacionándolas con llaves.
> Narración: Cuando los mismos datos se repiten en muchas filas, aparecen anomalías. La anomalía de inserción impide registrar un dato sin otro. La de actualización obliga a corregir el mismo dato en muchos lugares. Y la de borrado hace perder información al eliminar una fila. La solución es separar los datos en tablas y relacionarlas con llaves.

### Quiz: Un estudiante se inscribe en muchos cursos y un curso tiene muchos estudiantes. ¿Cómo se implementa?
- a) Una llave foránea de curso dentro de la tabla Estudiante
- b) Una columna con la lista de cursos separada por comas
- c) Tabla intermedia Inscripción con llaves foráneas a Estudiante y a Curso
- d) Una sola tabla sin llaves
**Correcta: c** — Muchos a muchos se resuelve con una tabla intermedia con dos llaves foráneas.

### Quiz: Para guardar el precio de un repuesto con centavos, sin perder exactitud, ¿qué tipo usa?
- a) DECIMAL(10,2)
- b) FLOAT
- c) VARCHAR(10)
- d) DATETIME
**Correcta: a** — Dinero = DECIMAL: valores exactos. FLOAT redondea.

### Quiz: Un estudiante puede llevar el mismo curso en períodos distintos, pero no dos veces en el mismo período. ¿Qué llave primaria conviene en Inscripción?
- a) Solo el id del estudiante
- b) Solo el id del curso
- c) Solo la nota
- d) Compuesta: estudiante, curso y período
**Correcta: d** — La combinación estudiante + curso + período es única y no se repite.

### Caso práctico
**Enunciado:** Un taller guarda repuestos y proveedores en una sola hoja: cada fila repite el nombre, teléfono y dirección del proveedor. Un proveedor surte muchos repuestos y un repuesto puede venir de varios proveedores. ==Rediseñe con un diagrama entidad-relación.==
**Solución:**
- Entidades **Repuesto** y **Proveedor**, cada una con su llave primaria
- Relación **muchos a muchos** → tabla intermedia **Suministro**
- Suministro lleva id_repuesto* e id_proveedor* (llave compuesta) y precio
- Precio en **DECIMAL(10,2)**, fecha en **DATE**, teléfono en **VARCHAR**
- Los datos del proveedor se guardan **una sola vez**: sin anomalías

### Resumen para el examen
- ER: **entidad** (cuadro) · **relación** (rombo) · FK con asterisco
- **PK** única y no nula · **FK** apunta a otra PK · llave simple o compuesta
- 1:1 · 1:N · N:M → **tabla intermedia**; mínima cero = opcional
- **DECIMAL** para dinero · VARCHAR texto · DATE/DATETIME fechas
- Redundancia → anomalías de inserción, actualización y borrado
> Narración: Para llevar al examen: el diagrama usa cuadros para las entidades, rombos para las relaciones y asterisco para las llaves foráneas. La llave primaria es única y no nula, y puede ser compuesta. Muchos a muchos siempre se resuelve con una tabla intermedia. Para dinero, decimal. Y la redundancia causa anomalías de inserción, actualización y borrado. ¡Éxito en tu privado!

## 03 - Normalización: de 1FN a 5FN
*Spec:* `specs/Sistemas de bases de datos 1 - 03 - Normalización: de 1FN a 5FN.json` · Fuente: diapositivas de clase

### ==Normalización==: de la primera a la quinta forma normal
*Del ejercicio de clase a un diseño sin anomalías · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: normalización, de la primera a la quinta forma normal. Partiremos del ejercicio de clase, después tres preguntas tipo examen y un caso aplicado.

### ¿Para qué normalizar?
- Evitar la **redundancia** de datos
- Mantener la **consistencia** de la información
- Evitar **anomalías** al insertar, actualizar y borrar
*Cada forma normal incluye todas las reglas de la anterior.*
> Narración: Normalizar sirve para evitar la redundancia de datos y mantener la consistencia, es decir, que un mismo dato no aparezca distinto en varios lugares. También evita las anomalías al insertar, actualizar y borrar. Y recuerda: cada forma normal exige cumplir todas las anteriores.

### Las formas normales
| Forma | Regla clave |
|---|---|
| Primera (1FN) | Valores atómicos; llave primaria única y no nula |
| Segunda (2FN) | 1FN y sin dependencias parciales de la llave |
| Tercera (3FN) | 2FN y sin dependencias transitivas |
| Boyce-Codd (BCNF) | Todo determinante es llave candidata: quien determina manda |
| Cuarta (4FN) | Sin dependencias multivaluadas: no mezclar listas independientes |
| Quinta (5FN) | Sin dependencias de unión complejas (casos muy avanzados) |
> Narración: Estas son las formas normales. La primera pide valores atómicos y una llave primaria única y no nula. La segunda, además, no permite dependencias parciales de la llave. La tercera elimina las dependencias transitivas. La forma normal de Boyce Codd dice: quien determina manda, es decir, todo determinante debe ser llave candidata. La cuarta elimina las dependencias multivaluadas, y la quinta trata dependencias de unión complejas, solo en casos muy específicos.

### Ejercicio de clase: tabla sin normalizar
| IdAlumno | Nombre | Carrera | Materias | Teléfonos |
|---|---|---|---|---|
| 101 | Ana Pérez | Ingeniería | Matemáticas, Física | 555-1234, 555-5678 |
| 102 | Luis Gómez | Arquitectura | Dibujo, Historia, Matemáticas | 555-8765 |
| 103 | María López | Ingeniería | Física | 555-1111, 555-2222 |

*Nota:* **Materias** y **Teléfonos** guardan varios valores en una celda: viola la 1FN.
> Narración: Este es el ejercicio de clase. Una tabla de alumnos con identificador, nombre, carrera, materias y teléfonos. Fíjate en las columnas de materias y teléfonos: guardan varios valores dentro de una misma celda. Eso viola la primera forma normal, porque los valores deben ser atómicos.

### Segunda y tercera forma normal
**2FN · dependencia parcial**
**3FN · dependencia transitiva**
*1FN → 2FN → 3FN: cada paso exige el anterior.*
> Narración: En la segunda forma normal no puede haber dependencias parciales. Por ejemplo, en el detalle de un pedido con llave compuesta de pedido y producto, el nombre del producto depende solo del producto. Se mueve a la tabla producto. En la tercera forma normal no puede haber dependencias transitivas. En empleado, el nombre del departamento depende del identificador del departamento, que no es llave. Se mueve a la tabla departamento.

### Resultado del ejercicio: tablas separadas
**Carrera → Alumno → AlumnoMateria → TelefonoAlumno**
- **Carrera**: IdCarrera, Nombre
- **Alumno**: IdAlumno, Nombre, IdCarrera*
- **AlumnoMateria**: IdAlumno*, Materia
- **TelefonoAlumno**: IdAlumno*, Teléfono
*Una fila por materia y una fila por teléfono: valores atómicos y sin redundancia.*
> Narración: Aplicando todo al ejercicio, la carrera sale a su propia tabla, y alumno queda con su identificador, su nombre y una llave foránea hacia carrera. Las materias van a una tabla alumno materia, con una fila por cada materia. Y los teléfonos van a una tabla teléfono alumno, con una fila por cada teléfono. Ahora los valores son atómicos y no hay redundancia.

### Boyce-Codd y cuarta forma normal
**BCNF**
**4FN**
> Narración: En Boyce Codd, quien determina manda: si un campo determina a otro, ese campo debe ser llave candidata. La cuarta forma normal evita mezclar listas independientes. Las materias de un alumno y sus teléfonos no tienen relación entre sí, así que van en tablas separadas.

### Quiz: En DetallePedido(id_pedido, id_producto, cantidad, nombre_producto) la llave es (id_pedido, id_producto) y nombre_producto depende solo de id_producto. ¿Qué viola?
- a) La 1FN: los valores no son atómicos
- b) La 3FN: dependencia transitiva
- c) Únicamente la BCNF
- d) La 2FN: dependencia parcial de la llave
**Correcta: d** — Depende de parte de la llave compuesta: dependencia parcial → 2FN.

### Quiz: En Empleado(id_empleado, nombre, id_depto, nombre_depto), con llave id_empleado, ¿cuál es el problema?
- a) Viola 1FN: hay campos repetidos
- b) Viola 3FN: nombre_depto depende de id_depto, que no es llave
- c) Viola 2FN: la llave es compuesta
- d) Está en 3FN: no tiene problemas
**Correcta: b** — id_empleado → id_depto → nombre_depto: dependencia transitiva → 3FN.

### Quiz: Una tabla guarda las materias de cada alumno como "Matemáticas, Física" en una sola celda. ¿Qué forma normal viola y cómo se arregla?
- a) Viola la 3FN; se separa el departamento
- b) Viola la 2FN; se agrega otra llave primaria
- c) Viola la 1FN; una fila por materia, en una tabla aparte
- d) Viola la 5FN; se unen las tablas
**Correcta: c** — Varios valores en una celda no son atómicos: 1FN. Una fila por materia.

### Caso práctico
**Enunciado:** Una academia de idiomas lleva una sola hoja con IdAlumno, Nombre, Teléfonos y Cursos (varios por celda) y el NombreProfesor de cada curso. ==Normalícela hasta 3FN y explique qué aporta la 4FN.==
**Solución:**
- **1FN:** teléfonos y cursos con un valor por fila, en tablas aparte
- **Alumno**(IdAlumno, Nombre) y **TelefonoAlumno**(IdAlumno*, Teléfono)
- **Inscripcion**(IdAlumno*, IdCurso*) · **Curso**(IdCurso, Nombre, IdProfesor*)
- **3FN:** el nombre del profesor sale a **Profesor**(IdProfesor, Nombre)
- **4FN:** teléfonos y cursos son listas independientes: nunca en la misma tabla

### Resumen para el examen
- **1FN:** valores atómicos · PK única y no nula
- **2FN:** sin dependencias **parciales** de la llave compuesta
- **3FN:** sin dependencias **transitivas** · **BCNF:** quien determina manda
- **4FN:** no mezclar listas independientes · 5FN: uniones avanzadas
- Normalizar = menos redundancia y sin anomalías
> Narración: Para llevar al examen: primera forma normal, valores atómicos. Segunda, sin dependencias parciales. Tercera, sin dependencias transitivas, y en Boyce Codd, quien determina manda. Cuarta, no mezclar listas independientes. Normalizar reduce la redundancia y evita anomalías. ¡Éxito en tu privado!

## 04 - SQL básico: DDL, CRUD, constraints y álgebra relacional
*Spec:* `specs/Sistemas de bases de datos 1 - 04 - SQL básico: DDL, CRUD, constraints y álgebra relacional.json` · Fuente: diapositivas de clase

### ==SQL== básico: crear, consultar y la teoría detrás
*DDL · CRUD · constraints · álgebra relacional · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: S Q L básico. Veremos cómo se crean tablas con restricciones, el ciclo completo de consultas, y la teoría de álgebra relacional que hay detrás. Después, tres preguntas tipo examen y un caso aplicado.

### SQL es declarativo: dices qué, no cómo
| Sublenguaje | Para qué sirve | Comandos |
|---|---|---|
| DDL | Definir la estructura | CREATE, ALTER, DROP |
| DML | Manipular los datos | INSERT, SELECT, UPDATE, DELETE |
| DCL | Controlar permisos | GRANT, REVOKE |
| TCL | Controlar transacciones | COMMIT, ROLLBACK |
> Narración: S Q L es un lenguaje declarativo: tú dices qué quieres, y el motor decide cómo obtenerlo. Se divide en sublenguajes. D D L define la estructura, con create, alter y drop. D M L manipula los datos, con insert, select, update y delete, y de ahí viene la sigla CRUD. D C L controla los permisos, con grant y revoke. Y T C L controla las transacciones, con commit y rollback.

### DDL: crear una tabla con restricciones (ejemplo de clase)
```
CREATE TABLE usuarios (
  id_usuario INT PRIMARY KEY,
  nombre     VARCHAR(100) NOT NULL,
  correo     VARCHAR(100) UNIQUE,
  edad       INT CHECK (edad >= 18),
  estado     VARCHAR(20) DEFAULT 'ACTIVO'
);
```
*Nota:* **PRIMARY KEY** única y no nula · **NOT NULL** obligatorio · **UNIQUE** sin repetidos · **CHECK** regla de valores · **DEFAULT** valor por omisión.
> Narración: Este es el ejemplo de clase. La llave primaria es única y no nula. Not null hace obligatorio el nombre. Unique impide correos repetidos. Check obliga a que la edad sea mayor o igual a dieciocho, y default asigna el estado activo cuando no se indica otro. Las llaves foráneas se declaran con foreign key, para la integridad referencial.

### DML: el ciclo CRUD
```
INSERT INTO usuarios (id_usuario, nombre, correo, edad)
VALUES (1, 'Ana', 'ana@mail.com', 25);

SELECT nombre, edad FROM usuarios WHERE estado = 'ACTIVO';

UPDATE usuarios SET edad = 26 WHERE id_usuario = 1;

DELETE FROM usuarios WHERE id_usuario = 1;
```
*Nota:* Ojo: UPDATE y DELETE **sin WHERE** afectan **todas** las filas de la tabla.
> Narración: Insert into agrega un registro. Select consulta las columnas que pidas, y where filtra las filas. Update modifica registros existentes y delete los borra. Cuidado: si olvidas la cláusula where, update y delete afectan todas las filas de la tabla.

### Filtrar, ordenar y paginar
| Cláusula | Ejemplo | Qué hace |
|---|---|---|
| BETWEEN | edad BETWEEN 18 AND 30 | Rango, incluye los extremos |
| IN | estado IN ('ACTIVO','PENDIENTE') | Cualquiera de una lista |
| LIKE | nombre LIKE 'A%' | Patrón: % varios caracteres, _ uno |
| ORDER BY | ORDER BY edad DESC | Ordena; ascendente por defecto |
| LIMIT / OFFSET | LIMIT 10 OFFSET 20 | Pagina: omite 20 y trae 10 |
> Narración: Para filtrar, between toma un rango e incluye los extremos. In acepta cualquier valor de una lista. Like busca patrones: el porcentaje reemplaza varios caracteres y el guion bajo reemplaza uno solo. Order by ordena, y por defecto es ascendente. Limit y offset sirven para paginar: offset veinte omite los primeros veinte registros y limit diez trae los siguientes diez.

### Álgebra relacional: la base teórica de SQL
| Operador | Nombre | En SQL |
|---|---|---|
| σ | Selección | WHERE |
| π | Proyección | Columnas del SELECT |
| × | Producto cartesiano | CROSS JOIN |
| ∪ ∩ − | Unión, intersección, diferencia | UNION, INTERSECT, EXCEPT |
| ⋈ | Join | JOIN … ON |
| ρ | Renombrar | AS |
> Narración: El álgebra relacional es la base teórica de S Q L. La selección, sigma, equivale a where: filtra filas. La proyección, pi, equivale a las columnas del select. El producto cartesiano genera todas las combinaciones, que es el cross join. Unión, intersección y diferencia trabajan con conjuntos de filas. El join combina tablas relacionadas, y renombrar equivale a as.

### Teoría de conjuntos aplicada a los joins
**INNER JOIN**
**LEFT JOIN**
*RIGHT JOIN es lo mismo, pero conservando todo lo de la tabla derecha.*
> Narración: Los joins se entienden con teoría de conjuntos. El inner join devuelve solo las coincidencias, como una intersección. El left join conserva todo lo de la tabla izquierda y agrega las coincidencias de la derecha; si no hay pareja, queda null. El right join hace lo mismo desde el lado derecho.

### Quiz: Se necesita que edad nunca sea menor de 18 y que estado valga 'ACTIVO' si no se indica. ¿Qué restricciones usa?
- a) CHECK (edad >= 18) y DEFAULT 'ACTIVO'
- b) UNIQUE y PRIMARY KEY
- c) NOT NULL y FOREIGN KEY
- d) INDEX y VIEW
**Correcta: a** — CHECK valida la regla de la edad; DEFAULT da el valor por omisión.

### Quiz: Una pantalla muestra 10 usuarios por página, ordenados por nombre. ¿Cómo consulta la página 3?
- a) ORDER BY nombre LIMIT 3
- b) WHERE pagina = 3
- c) ORDER BY nombre LIMIT 10 OFFSET 20
- d) GROUP BY nombre LIMIT 30
**Correcta: c** — Página 3 = omitir 20 (páginas 1 y 2) y traer 10.

### Quiz: La expresión σ edad>=18 (Usuarios) del álgebra relacional equivale en SQL a:
- a) SELECT edad FROM usuarios
- b) SELECT * FROM usuarios WHERE edad >= 18
- c) SELECT * FROM usuarios ORDER BY edad
- d) DELETE FROM usuarios WHERE edad >= 18
**Correcta: b** — σ (selección) = WHERE: filtra filas y no cambia las columnas.

### Caso práctico
**Enunciado:** Una librería guarda libros y su autor (un autor por libro). ==Escriba las restricciones de la tabla libro== (id, título obligatorio, ISBN único, precio mayor que 0, autor) ==y la consulta de los 5 libros más caros entre Q50 y Q200.==
**Solución:**
- **id** INT PRIMARY KEY · **titulo** VARCHAR(150) NOT NULL
- **isbn** VARCHAR(20) UNIQUE · **precio** DECIMAL(8,2) CHECK (precio > 0)
- **id_autor** INT con FOREIGN KEY hacia autor(id_autor)
- `SELECT * FROM libro WHERE precio BETWEEN 50 AND 200`
- `ORDER BY precio DESC LIMIT 5`

### Resumen para el examen
- **DDL** estructura · **DML** datos · **DCL** permisos · **TCL** transacciones
- Constraints: PRIMARY KEY, NOT NULL, UNIQUE, CHECK, DEFAULT, FOREIGN KEY
- UPDATE y DELETE **sin WHERE** afectan todas las filas
- BETWEEN · IN · LIKE · ORDER BY · LIMIT + OFFSET para paginar
- σ = WHERE · π = columnas del SELECT · ⋈ = JOIN
> Narración: Para llevar al examen: D D L define la estructura y D M L maneja los datos. Las restricciones son primary key, not null, unique, check, default y foreign key. Update y delete sin where afectan todas las filas. Para paginar se usa limit con offset. Y en álgebra relacional, sigma es where, pi son las columnas del select, y el join une tablas. ¡Éxito en tu privado!

## 05 - Integridad de datos: referencial, de dominio y acciones en cascada
*Spec:* `specs/Sistemas de bases de datos 1 - 05 - Integridad de datos: referencial, de dominio y acciones en cascada.json` · Fuente: diapositivas de clase

### ==Integridad== de datos: referencial, de dominio y cascada
*Qué pasa con los hijos cuando se borra el padre · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: integridad de datos. Veremos los tipos de integridad y qué pasa con los registros hijos cuando se borra o se cambia el padre. Después, tres preguntas tipo examen y un caso aplicado.

### Tres tipos de integridad
| Tipo | Qué garantiza | Mecanismo |
|---|---|---|
| De entidad | Cada fila es única e identificable | PRIMARY KEY: única y no nula |
| Referencial | Toda FK apunta a una PK que existe, o es NULL | FOREIGN KEY ... REFERENCES |
| De dominio | Cada columna solo acepta valores válidos | Tipo de dato, NOT NULL, CHECK, DEFAULT |
> Narración: La integridad de datos tiene tres tipos. La de entidad garantiza que cada fila sea única e identificable, y se logra con la llave primaria, que es única y no nula. La referencial garantiza que toda llave foránea apunte a una llave primaria que existe, o sea nula. Y la de dominio garantiza que cada columna solo acepte valores válidos, con el tipo de dato, not null, check y default.

### Integridad referencial: llave foránea con acciones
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
*Nota:* **ON DELETE** y **ON UPDATE** definen qué hace el DBMS con los hijos cuando el padre se borra o cambia su llave.
> Narración: En la tabla factura, la llave foránea apunta a cliente. Fíjate en las dos cláusulas finales: on delete y on update. Definen qué hace el motor con las facturas, que son los hijos, cuando el cliente, que es el padre, se borra o cambia su llave. Aquí, borrar el cliente se rechaza, y cambiar su llave se propaga a las facturas.

### Acciones al borrar el padre
| Acción | Qué pasa con los hijos | Úsala cuando |
|---|---|---|
| RESTRICT / NO ACTION | Rechaza el borrado si hay hijos | El historial no se puede perder |
| CASCADE | Borra también a los hijos | Los hijos no tienen sentido sin el padre |
| SET NULL | Deja la FK en NULL | Los hijos se conservan; la FK acepta NULL |
| SET DEFAULT | Pone el valor por defecto | InnoDB no lo soporta |
> Narración: Restrict o no action rechaza el borrado del padre si todavía tiene hijos. Se usa cuando el historial no se puede perder. Cascade borra también a los hijos, y se usa cuando los hijos no tienen sentido sin el padre. Set null deja la llave foránea en nulo, así los hijos se conservan, pero la columna debe aceptar nulos. Y set default pone un valor por defecto, aunque InnoDB, el motor de MySQL, no lo soporta.

### Ejemplo: borrar un cliente que tiene 3 facturas
1. **RESTRICT** — el DELETE falla: el cliente tiene facturas
2. **CASCADE** — se borra el cliente y también sus 3 facturas
3. **SET NULL** — se borra el cliente; las 3 facturas quedan con id_cliente en NULL
> Narración: Veamos el caso típico: borrar un cliente que tiene tres facturas. Con restrict, el borrado falla. Con cascade, se borra el cliente y también sus tres facturas. Y con set null, se borra el cliente, y las facturas quedan sin cliente asignado, con la llave foránea en nulo.

### Integridad de dominio y constraints
**Dominio**
**Constraint**
*En MySQL las llaves foráneas solo se aplican con el motor InnoDB: MyISAM las ignora.*
> Narración: El dominio es el conjunto de valores válidos de una columna, por ejemplo, una edad entre dieciocho y ciento veinte. Los constraints son el mecanismo con el que el motor impone ese dominio: check, not null, default y el tipo de dato. Un detalle importante: en MySQL las llaves foráneas solo se aplican con el motor InnoDB. El motor MyISAM las ignora.

### Quiz: Se debe impedir que se borre un cliente que ya tiene facturas emitidas. ¿Qué acción ON DELETE usa?
- a) CASCADE
- b) SET NULL
- c) RESTRICT
- d) SET DEFAULT
**Correcta: c** — RESTRICT rechaza el borrado del padre mientras tenga hijos.

### Quiz: Al borrar un pedido deben desaparecer automáticamente sus renglones de detalle. ¿Qué configura?
- a) ON DELETE CASCADE en la FK del detalle hacia el pedido
- b) ON DELETE RESTRICT en la FK del detalle
- c) ON DELETE SET NULL en la FK del detalle
- d) Un índice sobre la tabla de pedidos
**Correcta: a** — CASCADE propaga el borrado del padre a los hijos.

### Quiz: En MySQL se declara una FK, pero se pueden borrar padres que tienen hijos. ¿Cuál es la causa más probable?
- a) CASCADE es la acción por defecto
- b) Falta un índice hash en la FK
- c) La PK del padre no es única
- d) La tabla usa MyISAM, que ignora las FK
**Correcta: d** — Solo InnoDB aplica las llaves foráneas; MyISAM las ignora.

### Caso práctico
**Enunciado:** Una biblioteca tiene socios, libros, ejemplares, préstamos y bibliotecarios. No se puede borrar un socio con préstamos; al quitar un libro se borran sus ejemplares; si se elimina un bibliotecario, sus préstamos se conservan sin asignar. ==Defina las acciones ON DELETE y el dominio del estado del préstamo.==
**Solución:**
- **Préstamo → Socio:** ON DELETE **RESTRICT**: no se pierde el historial
- **Ejemplar → Libro:** ON DELETE **CASCADE**: sin libro no hay ejemplares
- **Préstamo → Bibliotecario:** ON DELETE **SET NULL** (la columna acepta NULL)
- Dominio: `estado VARCHAR(10) CHECK (estado IN ('ACTIVO','DEVUELTO'))`
- Todas las tablas con motor **InnoDB**, para que las FK se apliquen

### Resumen para el examen
- Integridad: **de entidad** (PK) · **referencial** (FK) · **de dominio** (CHECK, tipo)
- **RESTRICT** impide borrar · **CASCADE** borra hijos · **SET NULL** los deja huérfanos
- **SET DEFAULT** no lo soporta InnoDB
- Dominio = valores válidos; **constraint** = mecanismo que lo impone
- En MySQL las FK solo funcionan con **InnoDB**
> Narración: Para llevar al examen: hay integridad de entidad, referencial y de dominio. Restrict impide borrar al padre, cascade borra los hijos, y set null los deja sin padre. Set default no lo soporta InnoDB. El dominio son los valores válidos, y el constraint es el mecanismo que los impone. Y en MySQL, las llaves foráneas solo funcionan con InnoDB. ¡Éxito en tu privado!

## 06 - Índices: B-Tree vs Hash y optimización de índices
*Spec:* `specs/Sistemas de bases de datos 1 - 06 - Índices: B-Tree vs Hash y optimización de índices.json` · Fuente: diapositivas de clase

### ==Índices==: B-Tree, Hash y cómo optimizarlos
*Qué aceleran, qué cuestan y cuándo usarlos · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: índices. Veremos qué son, la diferencia entre B Tree y hash, los tipos de índice y cómo optimizarlos. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un índice?
- Estructura auxiliar que **acelera las búsquedas**: evita recorrer toda la tabla
- Cuesta **espacio extra** en disco y memoria
- Hace más lentos **INSERT, UPDATE y DELETE**: hay que actualizar el índice
*Ganas en lectura y pagas en escritura.*
> Narración: Un índice es una estructura auxiliar que acelera las búsquedas, porque evita recorrer toda la tabla fila por fila. Pero tiene un costo: ocupa espacio extra, y hace más lentas las escrituras, porque cada insert, update o delete también debe actualizar el índice. Ganas en lectura y pagas en escritura.

### B-Tree contra Hash
**B-Tree**
- Búsqueda logarítmica
- Sirve para =, <, >, BETWEEN y ORDER BY
- También para LIKE 'abc%' (prefijo)
- Es el tipo por defecto
**Hash**
- Búsqueda en tiempo constante
- Solo sirve para igualdad (=)
- No sirve para rangos ni para ordenar
- Típico del motor MEMORY
*En InnoDB, el índice B-Tree es en realidad un B+Tree.*
> Narración: El B Tree es un árbol balanceado y ordenado. La búsqueda es logarítmica, y sirve para igualdad, comparaciones, between, order by, y también para like cuando el patrón empieza con texto fijo. Es el tipo por defecto. El hash aplica una función que lleva el valor a un bucket. La búsqueda es en tiempo constante, pero solo sirve para igualdad: no sirve para rangos ni para ordenar. Es típico del motor MEMORY. Y en InnoDB, el B Tree es en realidad un B más Tree.

### Crear y revisar índices
```
CREATE INDEX idx_apellido
  ON empleados (apellido);

CREATE UNIQUE INDEX idx_correo
  ON empleados (correo);

CREATE INDEX idx_depto_fecha
  ON empleados (id_depto, fecha_ingreso);

SHOW INDEX FROM empleados;
```
*Nota:* El índice compuesto sigue la **regla del prefijo izquierdo**: sirve para (id_depto) y para (id_depto, fecha_ingreso), pero no para fecha_ingreso sola.
> Narración: Así se crean índices. Create index sobre apellido acelera búsquedas por ese campo, y create unique index además impide correos repetidos. Show index lista los índices de una tabla. El índice compuesto sigue la regla del prefijo izquierdo. Este índice, de departamento y fecha, sirve para buscar por departamento, o por departamento y fecha juntos, pero no sirve para buscar solo por fecha.

### Tipos de índice
| Tipo | Qué hace |
|---|---|
| Primario / clustered | InnoDB ordena físicamente la tabla por la PK; solo hay uno |
| Secundario | Estructura aparte que apunta a la fila; en InnoDB apunta a la PK |
| Único | Como el secundario, pero sin valores repetidos |
| Compuesto | Varias columnas; aplica la regla del prefijo izquierdo |
| Full-text | Búsqueda de palabras dentro de textos largos |
> Narración: El índice primario, o clustered, hace que InnoDB ordene físicamente la tabla por la llave primaria, y por eso solo puede haber uno. El secundario es una estructura aparte que apunta a la fila, y en InnoDB apunta a la llave primaria. El único evita repetidos. El compuesto cubre varias columnas, con la regla del prefijo izquierdo. Y el full text sirve para buscar palabras dentro de textos largos.

### Optimizar índices: qué hacer y qué evitar
**Indexa**
- Columnas de WHERE, JOIN y ORDER BY
- Alta selectividad: muchos valores distintos
- En compuestos: igualdad primero, rango después
**Evita**
- Índices redundantes o que nunca se usan
- Funciones sobre la columna: WHERE YEAR(fecha) = 2025
- Columnas con pocos valores, como el género
- Tablas con muchas escrituras y casi sin lecturas
> Narración: Para optimizar, indexa las columnas que usas en where, join y order by, sobre todo si tienen alta selectividad, es decir, muchos valores distintos. En un índice compuesto, pon primero las columnas con igualdad y después la de rango. Evita los índices redundantes que nunca se usan. Evita aplicar funciones sobre la columna indexada, como year de fecha, porque el motor ya no puede usar el índice. Evita indexar columnas con pocos valores, como el género. Y no indexes de más las tablas con muchas escrituras y casi sin lecturas.

### Verificar con EXPLAIN
| Campo | Qué indica |
|---|---|
| type: ALL | Recorre toda la tabla (full table scan): mala señal |
| type: ref / range | Usa un índice para buscar |
| key | El índice que el motor eligió |
| rows | Filas que estima revisar: mientras menos, mejor |

*Nota:* Se escribe **EXPLAIN** antes del SELECT para ver el plan sin ejecutarlo.
> Narración: Para comprobar si un índice se usa, escribe explain antes del select. Si el tipo es all, el motor recorre toda la tabla, y es mala señal. Si es ref o range, está usando un índice. La columna key indica qué índice eligió, y rows, cuántas filas estima revisar: mientras menos, mejor.

### Quiz: Una consulta busca pedidos con total entre 100 y 500, ordenados por total. ¿Qué índice conviene?
- a) Hash sobre total
- b) B-Tree sobre total
- c) Full-text sobre total
- d) Ninguno puede ayudar
**Correcta: b** — B-Tree mantiene el orden: sirve para rangos y para ORDER BY.

### Quiz: Existe un índice compuesto (id_depto, fecha_ingreso). ¿Qué consulta NO lo aprovecha eficientemente?
- a) WHERE id_depto = 5
- b) WHERE id_depto = 5 AND fecha_ingreso > '2025-01-01'
- c) WHERE fecha_ingreso > '2025-01-01'
- d) ORDER BY id_depto, fecha_ingreso
**Correcta: c** — Regla del prefijo izquierdo: sin id_depto el índice no sirve.

### Quiz: Una bitácora recibe miles de inserciones por segundo, casi no se consulta y tiene 8 índices. ¿Qué recomienda?
- a) Quitar los índices innecesarios: cada índice encarece cada INSERT
- b) Agregar más índices para consultar mejor
- c) Convertir todos los índices en únicos
- d) Cambiar todos a hash
**Correcta: a** — Cada índice se actualiza en cada INSERT: con pocas lecturas, sobran.

### Caso práctico
**Enunciado:** Una tienda en línea tiene pedidos(id_pedido, id_cliente, fecha, estado, total) con 5 millones de filas. La consulta más frecuente: pedidos de un cliente en un rango de fechas, ordenados por fecha. Un reporte con WHERE YEAR(fecha) = 2025 es lentísimo. ==¿Qué índices crea y cómo corrige el reporte?==
**Solución:**
- La PK id_pedido ya es el índice **clustered** en InnoDB
- `CREATE INDEX idx_cli_fecha ON pedidos (id_cliente, fecha)`: igualdad primero, rango después
- Ese índice también resuelve el **ORDER BY fecha** de cada cliente
- Reporte: `WHERE fecha >= '2025-01-01' AND fecha < '2026-01-01'`, sin función sobre la columna
- No indexar **estado** (pocos valores); verificar con **EXPLAIN**

### Resumen para el examen
- Índice = búsquedas más rápidas, pero más espacio y **escrituras más lentas**
- **B-Tree:** igualdad, rangos y ORDER BY · **Hash:** solo igualdad
- **Clustered:** orden físico por PK, uno por tabla · compuesto: **prefijo izquierdo**
- Indexa WHERE, JOIN y ORDER BY con alta selectividad; no uses funciones sobre la columna
- Verifica con **EXPLAIN**: type ALL = recorre toda la tabla
> Narración: Para llevar al examen: un índice acelera las búsquedas, pero ocupa espacio y hace más lentas las escrituras. El B Tree sirve para igualdad, rangos y order by, y el hash solo para igualdad. El clustered ordena la tabla por la llave primaria, y el compuesto sigue el prefijo izquierdo. Indexa las columnas de where, join y order by, y no apliques funciones sobre ellas. Y verifica siempre con explain. ¡Éxito en tu privado!

## 07 - Consultas avanzadas: funciones, GROUP BY-HAVING, JOINs, subqueries y CTE (BD employees)
*Spec:* `specs/Sistemas de bases de datos 1 - 07 - Consultas avanzadas: funciones, GROUP BY-HAVING, JOINs, subqueries y CTE (BD employees).json` · Fuente: diapositivas de clase

### Consultas ==avanzadas==: agrupar, unir y subconsultas
*Ejercicios de clase con la base employees · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: consultas avanzadas. Veremos funciones de agregación, group by y having, joins con el patrón anti join, subconsultas y C T E, usando los ejercicios de clase con la base de datos employees. Después, tres preguntas tipo examen y un caso aplicado.

### Funciones de agregación y de fecha
| Función | Qué hace | Ejemplo |
|---|---|---|
| COUNT | Cuenta filas | COUNT(*) |
| SUM | Suma valores | SUM(salary) |
| AVG | Promedio; ignora los NULL | AVG(salary) |
| MAX / MIN | Mayor y menor valor | MAX(salary) |
| NOW() | Fecha y hora actuales | WHERE hire_date < NOW() |
| DATE_FORMAT | Da formato a una fecha | DATE_FORMAT(hire_date, '%Y') |
> Narración: Las funciones de agregación resumen varias filas en un solo valor. Count cuenta filas, sum suma, avg calcula el promedio e ignora los nulos, y max y min devuelven el mayor y el menor. También hay funciones de fecha: now devuelve la fecha y hora actuales, y date format da formato a una fecha, por ejemplo, para sacar solo el año.

### WHERE contra HAVING
**WHERE**
**HAVING**
*Orden lógico: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.*
> Narración: Where filtra filas, y lo hace antes de agrupar, por eso no puede usar funciones de agregación. Por ejemplo, para quedarte solo con los registros vigentes. Having filtra grupos, después de agrupar, y sí puede usar agregaciones, como conservar solo los grupos con más de veinte mil empleados. El orden lógico es: from, where, group by, having, select, order by y limit.

### GROUP BY con HAVING (base employees)
```
SELECT dept_no, COUNT(*) AS empleados
FROM dept_emp
WHERE to_date = '9999-01-01'
GROUP BY dept_no
HAVING COUNT(*) > 20000
ORDER BY empleados DESC;
```
*Nota:* En esta base, un registro **vigente** tiene `to_date = '9999-01-01'`.
> Narración: Este ejemplo cuenta los empleados actuales de cada departamento. Where deja solo los registros vigentes, que en esta base tienen to date igual a nueve mil novecientos noventa y nueve. Group by agrupa por departamento, having conserva los que tienen más de veinte mil, y order by los ordena de mayor a menor.

### Anti-join: los que NO tienen pareja (Ejercicio 3)
```
SELECT e.first_name, e.last_name, dm.dept_no
FROM dept_manager dm
LEFT JOIN dept_emp de
  ON dm.emp_no = de.emp_no
 AND dm.dept_no = de.dept_no
JOIN employees e ON dm.emp_no = e.emp_no
WHERE de.emp_no IS NULL;
```
*Nota:* **Anti-join:** LEFT JOIN y luego WHERE derecha IS NULL = filas **sin** pareja. INNER solo trae coincidencias; LEFT conserva todo el lado izquierdo.
> Narración: Recuerda: inner join trae solo coincidencias, y left join conserva todas las filas de la izquierda, con nulos del otro lado cuando no hay pareja. Eso permite el patrón anti join, del ejercicio tres: gerentes que no aparecen como empleados de su propio departamento. Se hace un left join, y luego un where que pide que la columna de la derecha sea nula. Esas son las filas sin pareja.

### Subconsulta en FROM contra CTE
**Subconsulta en FROM**
**CTE · WITH**
> Narración: Una subconsulta en el from funciona como una tabla derivada: la consulta interna va entre paréntesis y se usa como si fuera una tabla. En el ejercicio uno, primero se agrupan los salarios por empleado y luego se une con el resto. Un C T E se define con la palabra with, antes de la consulta principal, y le pone nombre a la subconsulta. Hace el código más legible que anidar subconsultas, como en el ejercicio cinco.

### CTE: promedio de los 10 salarios más bajos y más altos (Ejercicio 5)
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
> Narración: Aquí el C T E llamado bajos calcula el promedio de los diez salarios más bajos, y el llamado altos, el de los diez más altos. La consulta final los combina y calcula qué porcentaje representa el promedio bajo respecto al alto. Cada paso tiene nombre, y se lee de arriba hacia abajo.

### Quiz: Se quieren los departamentos con más de 20,000 empleados actuales. ¿Dónde va la condición del conteo?
- a) En WHERE con COUNT(*) > 20000
- b) En GROUP BY
- c) En HAVING COUNT(*) > 20000
- d) En ORDER BY
**Correcta: c** — La condición sobre un agregado filtra grupos: va en HAVING.

### Quiz: Se necesitan los gerentes que NO aparecen como empleados de su departamento. ¿Qué patrón usa?
- a) INNER JOIN y WHERE IS NOT NULL
- b) CROSS JOIN con DISTINCT
- c) UNION con la tabla dept_emp
- d) LEFT JOIN y WHERE de.emp_no IS NULL
**Correcta: d** — Anti-join: LEFT JOIN y luego IS NULL en la tabla derecha.

### Quiz: Se quiere comparar el promedio de los 10 salarios más bajos con el de los 10 más altos, sin anidar subconsultas. ¿Qué usa?
- a) Un cursor
- b) Un CTE con WITH
- c) Una vista materializada
- d) Un trigger
**Correcta: b** — El CTE nombra cada paso y evita subconsultas anidadas.

### Caso práctico
**Enunciado:** En la base employees, gerencia pide el departamento cuyo gerente actual administra la mayor planilla: nombre del gerente, departamento y total de salarios vigentes. ==Describa los joins, los filtros y la agrupación.==
**Solución:**
- **JOIN** dept_manager → employees (nombre) y departments (nombre del depto)
- **JOIN** dept_emp y salaries: empleados del departamento y sus salarios
- Solo lo vigente: `to_date = '9999-01-01'` en gerente, empleado y salario
- `SUM(s.salary)` con **GROUP BY** gerente y departamento
- `ORDER BY total DESC LIMIT 1`: se queda con la mayor planilla

### Resumen para el examen
- **COUNT, SUM, AVG, MAX, MIN** resumen filas · AVG ignora NULL
- **WHERE** filtra filas antes de agrupar · **HAVING** filtra grupos
- **INNER** = coincidencias · **LEFT** = todo el lado izquierdo
- **Anti-join:** LEFT JOIN + WHERE derecha IS NULL
- **CTE (WITH):** subconsultas con nombre, más legibles que anidarlas
> Narración: Para llevar al examen: las funciones de agregación resumen filas, y avg ignora los nulos. Where filtra filas antes de agrupar, y having filtra grupos. Inner join trae coincidencias, y left join conserva todo el lado izquierdo. El anti join es un left join con where derecha is null. Y un C T E, con with, da nombre a las subconsultas y las hace más legibles. ¡Éxito en tu privado!

## 08 - Vistas, sesiones y transacciones: ACID, COMMIT-ROLLBACK y deadlocks
*Spec:* `specs/Sistemas de bases de datos 1 - 08 - Vistas, sesiones y transacciones: ACID, COMMIT-ROLLBACK y deadlocks.json` · Fuente: diapositivas de clase

### Vistas, ==transacciones== y deadlocks
*ACID · COMMIT y ROLLBACK · condiciones de Coffman · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: vistas, transacciones y deadlocks. Veremos para qué sirve una vista, las propiedades A C I D, commit y rollback, y por qué ocurre un deadlock. Después, tres preguntas tipo examen y un caso aplicado.

### Vista: una consulta guardada con nombre
```
CREATE VIEW v_directorio AS
SELECT e.emp_no, e.first_name, e.last_name, d.dept_name
FROM employees e
JOIN dept_emp de ON de.emp_no = e.emp_no
 AND de.to_date = '9999-01-01'
JOIN departments d ON d.dept_no = de.dept_no;

SELECT * FROM v_directorio WHERE dept_name = 'Sales';
```
*Nota:* No guarda datos: se ejecuta cada vez. Sirve para **simplificar** consultas, dar **seguridad** (ocultar columnas, como el salario) y **abstraer** el esquema.
> Narración: Una vista es una consulta almacenada con nombre, que se usa como si fuera una tabla virtual. Aquí, la vista directorio une empleados con su departamento actual. La vista no guarda datos: ejecuta la consulta cada vez que se usa. Sirve para simplificar consultas repetidas, para dar seguridad, ocultando columnas como el salario, y para abstraer el esquema.

### Transacción: una unidad lógica de trabajo
```
START TRANSACTION;

UPDATE cuentas SET saldo = saldo - 100 WHERE id = 1;
UPDATE cuentas SET saldo = saldo + 100 WHERE id = 2;

COMMIT;      -- confirma todo
-- ROLLBACK; -- deshace todo
```
*Nota:* **Todo o nada.** Cada conexión a la base es una **sesión**; sus bloqueos se liberan al terminar la transacción.
> Narración: Una transacción es una unidad lógica de trabajo. Start transaction la abre. Aquí se debita una cuenta y se acredita otra. Commit confirma todo, y rollback deshace todo. Es todo o nada. Cada conexión a la base de datos es una sesión, y los bloqueos que toma una transacción se liberan cuando termina.

### Propiedades ACID
| Propiedad | Significa | Mecanismo |
|---|---|---|
| Atomicidad | Todo o nada | Undo / rollback |
| Consistencia | De un estado válido a otro válido | Restricciones: PK, FK, CHECK |
| Aislamiento | Las transacciones concurrentes no se estorban | Bloqueos y niveles de aislamiento |
| Durabilidad | Lo confirmado sobrevive a una caída | Redo log, escritura a disco |
> Narración: Las propiedades A C I D son cuatro. Atomicidad: todo o nada, y se logra con el undo y el rollback. Consistencia: la base pasa de un estado válido a otro válido, respetando las restricciones. Aislamiento: las transacciones concurrentes no se estorban entre sí, con bloqueos y niveles de aislamiento. Y durabilidad: lo confirmado sobrevive a una caída, gracias al redo log.

### Deadlock: las 4 condiciones de Coffman
| Condición | En una base de datos |
|---|---|
| Exclusión mutua | Un bloqueo exclusivo: una sola transacción a la vez |
| Retención y espera | Retiene un bloqueo mientras espera otro |
| No apropiación | El bloqueo no se puede quitar a la fuerza |
| Espera circular | A espera a B y B espera a A |

*Nota:* Deben cumplirse las **cuatro** a la vez para que haya deadlock.
> Narración: Un deadlock ocurre cuando dos transacciones se esperan mutuamente y ninguna puede avanzar. Para que suceda, deben cumplirse las cuatro condiciones de Coffman. Exclusión mutua: un bloqueo exclusivo lo tiene una sola transacción. Retención y espera: retiene un bloqueo mientras espera otro. No apropiación: el bloqueo no se puede quitar a la fuerza. Y espera circular: A espera a B, y B espera a A.

### Demo de clase: cómo se produce un deadlock
1. **Sesión 1** — actualiza la cuenta 1 y bloquea esa fila
2. **Sesión 2** — actualiza la cuenta 2 y bloquea esa fila
3. **Sesión 1** — pide la fila 2 y espera a la sesión 2
4. **Sesión 2** — pide la fila 1 y espera a la sesión 1: espera circular
5. **InnoDB** — detecta el deadlock y hace ROLLBACK a una víctima (error 1213)
> Narración: En la demo de clase hay una tabla de cuentas. La sesión uno actualiza la cuenta uno, y la sesión dos actualiza la cuenta dos. Cada una bloquea su fila. Después, la sesión uno pide la fila dos y espera, y la sesión dos pide la fila uno y también espera. Es una espera circular. InnoDB detecta el deadlock y hace rollback a una de las transacciones, la víctima, con el error mil doscientos trece.

### Cómo prevenir deadlocks
- Acceder a las filas **siempre en el mismo orden**
- Mantener las transacciones **cortas**
- Usar **índices** adecuados: bloquean menos filas
- Reintentar la transacción que fue elegida como víctima
*Romper la espera circular es la forma más práctica de evitarlos.*
> Narración: Para prevenir deadlocks: accede a las filas siempre en el mismo orden, mantén las transacciones cortas, y usa índices adecuados, porque así se bloquean menos filas. Y si de todos modos ocurre, haz que la aplicación reintente la transacción víctima. Lo más práctico es romper la espera circular.

### Quiz: RR. HH. debe consultar nombre y departamento de los empleados, pero no ver los salarios. ¿Qué es lo más adecuado?
- a) Darles acceso a todas las tablas
- b) Una vista con las columnas permitidas, con permiso solo sobre ella
- c) Duplicar las tablas para ellos
- d) Un trigger que oculte los salarios
**Correcta: b** — Una vista expone solo las columnas permitidas: seguridad y abstracción.

### Quiz: Una transferencia debita la cuenta A y el servidor cae antes de acreditar la B. Al reiniciar, el débito se deshizo. ¿Qué propiedad ACID se cumplió?
- a) Atomicidad
- b) Durabilidad
- c) Aislamiento
- d) Consistencia
**Correcta: a** — Atomicidad: todo o nada. Si no se completó, se deshace por completo.

### Quiz: La sesión 1 tiene la fila 1 y pide la 2; la sesión 2 tiene la fila 2 y pide la 1. ¿Qué condición de Coffman es y cómo se previene?
- a) Exclusión mutua; eliminar todos los bloqueos
- b) No apropiación; quitar los bloqueos a la fuerza
- c) Espera circular; acceder a las filas siempre en el mismo orden
- d) Retención y espera; agregar más memoria
**Correcta: c** — A espera a B y B espera a A: espera circular. Se evita con un orden fijo.

### Caso práctico
**Enunciado:** Un banco guarda cuentas(id, saldo). Dos procesos nocturnos transfieren entre las mismas cuentas en sentido opuesto y a veces fallan con el error 1213. Además, auditoría debe ver los movimientos sin ver los saldos. ==Diagnostique el error y proponga la solución.==
**Solución:**
- El error 1213 es un **deadlock**: espera circular entre dos transacciones
- Bloquear siempre las cuentas en el **mismo orden** (primero la de menor id)
- Transacciones **cortas**: START TRANSACTION … COMMIT sin pasos innecesarios
- La aplicación **reintenta** la transacción que InnoDB eligió como víctima
- Auditoría: una **vista** con los movimientos y sin saldos, con permiso solo sobre ella

### Resumen para el examen
- **Vista** = consulta guardada: simplifica, da seguridad y abstrae
- **Transacción:** START TRANSACTION → **COMMIT** confirma · **ROLLBACK** deshace
- **ACID:** atomicidad · consistencia · aislamiento · durabilidad
- **Deadlock:** Coffman = exclusión mutua, retención y espera, no apropiación, espera circular
- Prevención: **mismo orden**, transacciones cortas, buenos índices, reintentar
> Narración: Para llevar al examen: una vista es una consulta guardada que simplifica, da seguridad y abstrae. Una transacción se confirma con commit y se deshace con rollback. Las propiedades A C I D son atomicidad, consistencia, aislamiento y durabilidad. El deadlock necesita las cuatro condiciones de Coffman, y se previene accediendo siempre en el mismo orden, con transacciones cortas y buenos índices. ¡Éxito en tu privado!

## 09 - Procedimientos almacenados, funciones de usuario, cursores y handlers
*Spec:* `specs/Sistemas de bases de datos 1 - 09 - Procedimientos almacenados, funciones de usuario, cursores y handlers.json` · Fuente: diapositivas de clase

### Procedimientos, ==funciones==, cursores y handlers
*Programar dentro de la base de datos · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: programación dentro de la base de datos. Veremos procedimientos almacenados, funciones de usuario, cursores y el manejo de errores con handlers. Después, tres preguntas tipo examen y un caso aplicado.

### Procedimiento almacenado contra función
**Procedimiento · CALL**
- Parámetros IN, OUT e INOUT
- Puede ejecutar DML y transacciones
- Puede devolver varios resultsets
**Función (UDF) · RETURNS**
- Devuelve un único valor
- Se usa dentro de un SELECT o WHERE
- No debería modificar datos
*Los dos se ejecutan dentro de la base de datos: menos tráfico de red y lógica reutilizable.*
> Narración: Un procedimiento almacenado se crea con create procedure y se ejecuta con call. Acepta parámetros de entrada, de salida y de entrada y salida, puede ejecutar inserciones, actualizaciones y transacciones, y puede devolver varios resultados. Una función de usuario se crea con create function y devuelve un único valor con returns. Por eso se puede usar dentro de un select o de un where, y no debería modificar datos. En ambos casos, la lógica se ejecuta dentro de la base de datos, así que hay menos tráfico de red y se puede reutilizar.

### Un procedimiento con parámetros IN y OUT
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
*Nota:* **DELIMITER //** cambia el terminador para poder usar `;` dentro del cuerpo del procedimiento.
> Narración: Este procedimiento recibe un departamento como parámetro de entrada y devuelve el total de empleados vigentes en un parámetro de salida. El cuerpo va entre begin y end. Delimiter cambia el terminador, para poder usar punto y coma dentro del cuerpo. Se ejecuta con call, y el resultado se lee de la variable de salida.

### Estructuras de control
| Estructura | Para qué sirve |
|---|---|
| IF / ELSEIF / CASE | Tomar decisiones |
| LOOP … END LOOP | Ciclo que se corta con LEAVE |
| WHILE … DO | Repite mientras la condición sea verdadera |
| REPEAT … UNTIL | Repite hasta que la condición sea verdadera |
| LEAVE / ITERATE | Salir del ciclo / pasar a la siguiente vuelta |
> Narración: Dentro de un procedimiento hay estructuras de control. If, elseif y case sirven para tomar decisiones. Loop es un ciclo que se corta con leave. While repite mientras la condición sea verdadera, y repeat repite hasta que lo sea. Leave sale del ciclo, e iterate pasa a la siguiente vuelta.

### Cursor: recorrer filas una por una (ejemplo de clase)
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
*Nota:* Orden obligatorio de los DECLARE: **variables → cursores → handlers**.
> Narración: Un cursor recorre el resultado de una consulta fila por fila. Se declara con declare cursor for select, se abre con open, se lee dentro de un ciclo con fetch, y se cierra con close. Para saber cuándo se acabaron las filas, se declara un handler para not found que activa una variable, aquí llamada done. Dentro del ciclo, si done es verdadero, se sale con leave. Y recuerda el orden de los declare: primero variables, luego cursores y al final handlers.

### Handlers: manejo de errores
| Handler / condición | Qué hace |
|---|---|
| CONTINUE | Maneja el error y sigue ejecutando |
| EXIT | Maneja el error y termina el bloque |
| SQLEXCEPTION | Captura errores |
| SQLWARNING | Captura advertencias |
| NOT FOUND | Detecta el fin de un cursor |
| 1062 / SQLSTATE '23000' | Llave duplicada |

*Nota:* **SIGNAL** lanza un error propio. Los handlers se declaran después de las variables.
> Narración: Los handlers manejan errores y condiciones. Continue maneja el error y sigue ejecutando, y exit maneja el error y termina el bloque. Las condiciones pueden ser sqlexception, que captura errores, sqlwarning, que captura advertencias, y not found, que detecta el fin de un cursor. También se puede usar el código de MySQL, como mil sesenta y dos para llave duplicada, o un sqlstate. Y signal permite lanzar un error propio.

### El Ejercicio 6: cursor contra consulta por conjuntos
**Cursor**
**Por conjuntos**
*SQL está pensado para trabajar por conjuntos: el cursor es el último recurso.*
> Narración: En el ejercicio seis, un procedimiento con cursor recorre unos trescientos mil empleados y hace dos consultas por cada uno, para encontrar el mayor aumento de salario. Funciona, pero es lento. Se resuelve mejor por conjuntos, con una sola consulta que use la función lag o una unión de la tabla consigo misma. S Q L está pensado para trabajar por conjuntos, así que el cursor es el último recurso.

### Quiz: Se necesita una rutina que reciba un departamento y devuelva su total de empleados, para usarla dentro de un SELECT. ¿Qué crea?
- a) Un procedimiento que se ejecuta con CALL
- b) Una vista
- c) Un trigger
- d) Una función con RETURNS
**Correcta: d** — La función devuelve un valor y se usa dentro de un SELECT; el procedimiento se invoca con CALL.

### Quiz: En un procedimiento con cursor, ¿cómo se detecta que ya no hay más filas?
- a) DECLARE CONTINUE HANDLER FOR NOT FOUND SET done = TRUE
- b) IF cursor IS NULL THEN LEAVE
- c) Con un COMMIT dentro del ciclo
- d) Con CLOSE antes del FETCH
**Correcta: a** — El handler NOT FOUND activa la bandera cuando FETCH ya no devuelve filas.

### Quiz: Un procedimiento debe mostrar un mensaje y terminar su bloque si se intenta insertar una llave duplicada (error 1062). ¿Qué declara?
- a) DECLARE CONTINUE HANDLER FOR NOT FOUND
- b) DECLARE cur CURSOR FOR 1062
- c) DECLARE EXIT HANDLER FOR 1062
- d) SIGNAL SQLSTATE '00000'
**Correcta: c** — EXIT termina el bloque tras manejar el error; 1062 es la llave duplicada.

### Caso práctico
**Enunciado:** En la base employees se pide un procedimiento que dé de alta a un empleado en dept_emp. Si la llave se repite (error 1062) debe responder 'ya existe' sin detener al llamador, y además devolver el total vigente del departamento. ==Describa su estructura.==
**Solución:**
- `CREATE PROCEDURE sp_alta_empleado(IN p_emp INT, IN p_dept CHAR(4), OUT p_total INT)`
- `DECLARE EXIT HANDLER FOR 1062 SELECT 'ya existe'`, después de las variables
- `INSERT INTO dept_emp ...` dentro del bloque BEGIN … END
- `SELECT COUNT(*) INTO p_total` de los registros vigentes del departamento
- Se invoca con `CALL sp_alta_empleado(10001, 'd005', @total)`

### Resumen para el examen
- **Procedimiento:** CALL, parámetros IN/OUT/INOUT · **Función:** RETURNS, un valor, dentro del SELECT
- **Cursor:** DECLARE → OPEN → FETCH en un ciclo → CLOSE
- Fin del cursor: **CONTINUE HANDLER FOR NOT FOUND**
- **CONTINUE** sigue · **EXIT** termina el bloque · **SIGNAL** lanza errores propios
- Orden de DECLARE: **variables → cursores → handlers** · mejor por conjuntos que por cursor
> Narración: Para llevar al examen: el procedimiento se ejecuta con call y admite parámetros de entrada y salida, y la función devuelve un valor y se usa dentro de un select. El cursor se declara, se abre, se lee con fetch en un ciclo y se cierra, y el fin se detecta con un handler para not found. Continue sigue ejecutando, exit termina el bloque, y signal lanza errores propios. Declara primero variables, luego cursores y al final handlers, y prefiere siempre las consultas por conjuntos. ¡Éxito en tu privado!

## 10 - Queries dinámicos, SQL injection y planes de ejecución (EXPLAIN)
*Spec:* `specs/Sistemas de bases de datos 1 - 10 - Queries dinámicos, SQL injection y planes de ejecución (EXPLAIN).json` · Fuente: diapositivas de clase

### Queries ==dinámicos==, SQL injection y EXPLAIN
*Armar consultas en tiempo de ejecución sin abrir la puerta a ataques · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: queries dinámicos. Veremos cómo se arman consultas en tiempo de ejecución, el riesgo de S Q L injection, cómo evitarlo con prepared statements, y cómo leer un plan de ejecución con explain. Después, tres preguntas tipo examen y un caso aplicado.

### Query dinámico en MySQL (ejemplo de clase)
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
*Nota:* **PREPARE** compila el texto · **EXECUTE** lo corre · **DEALLOCATE PREPARE** libera. Útil cuando los filtros, las tablas o el orden cambian.
> Narración: Un query dinámico es una consulta cuyo texto se arma en tiempo de ejecución. En este ejemplo de clase, set arma el texto con concat, usando los parámetros mínimo y máximo. Luego, prepare compila ese texto, execute lo ejecuta, y deallocate prepare libera la sentencia. Es útil cuando los filtros, las tablas o el orden cambian según lo que pida el usuario.

### ¿Dónde se ejecuta el SQL?
**En la base de datos**
- Menos tráfico de red
- Permisos por procedimiento
- Lógica reutilizable por varias aplicaciones
**En la aplicación**
- Más fácil de versionar y probar
- El SQL vive en el **Modelo**, separado de la vista
- Usa prepared statements del lenguaje
*Ambas opciones existen: se decide por seguridad, mantenimiento y rendimiento.*
> Narración: El SQL dinámico puede ejecutarse dentro de la base de datos, en un procedimiento almacenado, o en la aplicación. En la base de datos hay menos tráfico de red y se pueden dar permisos por procedimiento. En la aplicación, el S Q L vive en la capa modelo del patrón M V C, y es más fácil de versionar y probar. Se decide según seguridad, mantenimiento y rendimiento.

### El riesgo: SQL injection
```
-- Código inseguro: se concatena la entrada del usuario
"SELECT * FROM usuarios WHERE correo = '" + entrada + "'"

-- El atacante escribe:   ' OR '1'='1
SELECT * FROM usuarios WHERE correo = '' OR '1'='1'

-- La condición siempre es verdadera: devuelve TODOS los usuarios
```
*Nota:* La entrada del usuario se interpreta como **código SQL**, no como un dato.
> Narración: El riesgo de concatenar es el S Q L injection. Aquí el código une el texto que escribe el usuario dentro de la consulta. Si el atacante escribe comilla, or, comilla uno comilla igual comilla uno, la condición siempre es verdadera y la consulta devuelve todos los usuarios. La entrada se interpretó como código S Q L, no como un dato.

### La solución: prepared statements con parámetros
```
PREPARE stmt FROM
  'SELECT * FROM usuarios WHERE correo = ?';
SET @c = 'ana@mail.com';
EXECUTE stmt USING @c;
DEALLOCATE PREPARE stmt;
```
*Nota:* El valor viaja como **dato**, nunca como código. Complementa con **validación** de la entrada y **mínimo privilegio** para el usuario de la aplicación.
> Narración: La solución son los prepared statements con parámetros. El signo de interrogación marca el lugar del valor, y execute using le entrega el dato aparte. Así, aunque el usuario escriba comillas o palabras reservadas, el valor viaja como dato y nunca como código. Se complementa con validar la entrada y con dar mínimo privilegio al usuario de la aplicación.

### Leer un plan de ejecución con EXPLAIN
| Campo | Qué indica |
|---|---|
| type: ALL | Full scan: recorre toda la tabla |
| type: const / ref / range | Usa un índice para buscar |
| key | El índice que eligió el optimizador |
| rows | Filas que estima revisar |
| Extra: Using filesort / temporary | Ordena o usa tabla temporal: costoso |
> Narración: Explain muestra cómo ejecutará el optimizador una consulta. Si el tipo es all, es un full scan: recorre toda la tabla. Si es const, ref o range, está usando un índice. La columna key indica qué índice eligió, y rows, cuántas filas estima revisar. Y en extra, using filesort o using temporary indican que ordena o crea una tabla temporal, y eso es costoso.

### Optimización de queries
- Evitar **SELECT ***: pedir solo las columnas necesarias
- Filtrar temprano y usar **índices** en WHERE y en JOIN
- No aplicar **funciones** sobre columnas indexadas
- Preferir **JOIN** a subconsultas correlacionadas costosas
*Mide siempre con EXPLAIN antes y después de cambiar una consulta.*
> Narración: Para optimizar queries: evita select asterisco y pide solo las columnas necesarias. Filtra temprano y usa índices en el where y en los joins. No apliques funciones sobre columnas indexadas, y prefiere un join a una subconsulta correlacionada costosa. Y mide siempre con explain antes y después de cambiar una consulta.

### Quiz: Un buscador arma el SQL concatenando lo que escribe el usuario. ¿Cuál es el riesgo principal y su solución?
- a) Lentitud; agregar más índices
- b) SQL injection; usar prepared statements con parámetros
- c) Deadlocks; subir el nivel de aislamiento
- d) No hay riesgo si la tabla es pequeña
**Correcta: b** — La entrada se ejecuta como código SQL. Los parámetros la tratan como dato.

### Quiz: Un EXPLAIN muestra type: ALL y rows: 2,844,047. ¿Qué significa?
- a) Usa un índice único
- b) El resultado tiene exactamente 2.8 millones de filas
- c) Hay un error de sintaxis
- d) Recorre toda la tabla (full scan)
**Correcta: d** — type ALL = full scan; rows es la estimación de filas a revisar.

### Quiz: El usuario elige por cuál columna ordenar un reporte. ¿Cómo arma el ORDER BY de forma segura?
- a) Validando contra una lista blanca de columnas permitidas
- b) Concatenando directamente el texto recibido
- c) Con un parámetro ? para el nombre de la columna
- d) Con SELECT * y ordenando en la aplicación
**Correcta: a** — Los parámetros ? sirven para valores, no para nombres de columna: usa una lista blanca.

### Caso práctico
**Enunciado:** Un buscador de productos tiene filtros opcionales (nombre, categoría, precio) y orden elegido por el usuario. Concatena todo, y con el nombre ' OR '1'='1 lista todos los productos. Además tarda 8 s: EXPLAIN muestra type ALL. ==Corrija el diseño.==
**Solución:**
- **Prepared statements:** valores con `?` y `EXECUTE ... USING`, sin concatenar
- Orden y columnas: **lista blanca** (por ejemplo `nombre`, `precio`), nunca texto libre
- Filtros opcionales: cada condición se agrega **con su `?`** solo si el filtro viene
- Usuario de la aplicación con **mínimo privilegio**: solo SELECT sobre productos
- Rendimiento: índice en categoría y precio y confirmar con **EXPLAIN** que ya no es ALL

### Resumen para el examen
- **Query dinámico:** CONCAT + PREPARE → EXECUTE → DEALLOCATE
- Concatenar la entrada del usuario = **SQL injection**
- Solución: **prepared statements** (`?` + EXECUTE USING), validación y mínimo privilegio
- Nombres de columna: **lista blanca**, no parámetros
- **EXPLAIN:** type ALL = full scan · key = índice usado · rows = filas estimadas
> Narración: Para llevar al examen: un query dinámico se arma con concat, y se ejecuta con prepare, execute y deallocate. Concatenar la entrada del usuario permite S Q L injection. La solución son los prepared statements con parámetros, más validación de la entrada y mínimo privilegio. Los nombres de columnas no se pasan como parámetros: se validan con una lista blanca. Y explain muestra el plan: type all es un full scan, key es el índice usado y rows son las filas estimadas. ¡Éxito en tu privado!

## 11 - Almacenamiento y estructuras: BLOBs, páginas, clusterización, distribución y 2PC
*Spec:* `specs/Sistemas de bases de datos 1 - 11 - Almacenamiento y estructuras: BLOBs, páginas, clusterización, distribución y 2PC.json` · Fuente: diapositivas de clase

### ==Almacenamiento== y distribución de datos
*BLOBs · páginas · clúster · sharding · commit de dos fases · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Tema: almacenamiento y distribución de datos. Veremos cómo se guardan los archivos binarios, qué son las páginas, la diferencia entre clúster y copia, la distribución horizontal y vertical, y el commit de dos fases. Después, tres preguntas tipo examen y un caso aplicado.

### BLOB: guardar archivos binarios en la base
| Tipo | Tamaño máximo | Se usa para |
|---|---|---|
| TINYBLOB | 255 bytes | Íconos muy pequeños |
| BLOB | 64 KB | Documentos pequeños |
| MEDIUMBLOB | 16 MB | Fotos y PDFs |
| LONGBLOB | 4 GB | Videos y archivos grandes |

*Nota:* El **MIME type** (image/png, application/pdf) indica cómo interpretar el binario. Alternativa común: guardar el archivo afuera y en la base solo su **ruta**.
> Narración: Un blob, binary large object, guarda archivos binarios dentro de la base. Hay cuatro tamaños: tiny blob, hasta doscientos cincuenta y cinco bytes; blob, hasta sesenta y cuatro kilobytes; medium blob, hasta dieciséis megabytes; y long blob, hasta cuatro gigabytes. Junto al binario se guarda el mime type, por ejemplo image barra png o application barra pdf, para saber cómo interpretarlo. Una alternativa común es guardar el archivo afuera y en la base solo su ruta.

### Páginas: la unidad de almacenamiento en disco
- Unidad mínima de lectura y escritura en disco (InnoDB: **16 KB**)
- Se lee la página completa: aprovecha la **localidad** de los datos
- Los índices **B+Tree** también se guardan en páginas
- Los BLOB grandes usan páginas de **desbordamiento** (overflow)
*Más filas por página significa menos lecturas de disco.*
> Narración: Una página es la unidad mínima de lectura y escritura en disco. En InnoDB mide dieciséis kilobytes. Se lee la página completa porque es probable que pronto se necesiten datos cercanos, y eso es la localidad. Los índices B más tree también se guardan en páginas, y los blobs grandes usan páginas de desbordamiento. Mientras más filas quepan en una página, menos lecturas de disco hacen falta.

### Clusterización contra copia
**Clúster**
- Disponibilidad: un nodo toma el lugar de otro
- Reparte la carga
- Los nodos están coordinados
**Copia / réplica**
- Sirve de respaldo
- Reparte las lecturas
- Por sí sola no da alta disponibilidad
*Clúster = sistema que trabaja junto · copia = datos duplicados.*
> Narración: Un clúster son varios nodos trabajando como un solo sistema. Da disponibilidad, porque si un nodo falla otro toma su lugar, y reparte la carga. Una copia o réplica solo duplica los datos. Sirve de respaldo y para repartir lecturas, pero por sí sola no da alta disponibilidad.

### Distribución horizontal contra vertical
**Horizontal · sharding**
**Vertical**
> Narración: En la distribución horizontal, llamada sharding, se reparten las filas entre nodos según un criterio, por ejemplo, los clientes de las zonas uno a cinco en un nodo y los de las zonas seis a diez en otro. En la distribución vertical se reparten columnas o tablas, por ejemplo, los datos del perfil en un nodo y las fotos en otro.

### Commit de dos fases (2PC): transacciones distribuidas
1. **Fase 1 · PREPARE** — el coordinador pide a todos los nodos que se preparen
2. **Votación** — cada nodo guarda en su log y responde «listo» o «no puedo»
3. **Fase 2 · COMMIT** — si todos votaron «listo»: commit global
4. **Fase 2 · ABORT** — si alguno falla: abort global y todos hacen rollback
5. **Riesgo** — el coordinador es un punto crítico: si cae, los nodos quedan esperando
> Narración: El commit de dos fases sirve para transacciones distribuidas. En la fase uno, el coordinador pide a todos los nodos que se preparen, y cada nodo guarda en su log y vota listo o no puedo. En la fase dos, si todos votaron listo, el coordinador ordena un commit global. Si alguno falla, ordena un abort, y todos hacen rollback. El riesgo es que el coordinador es un punto crítico: si cae entre las fases, los nodos quedan esperando.

### Optimización de estructuras
- Elegir el **tipo de dato** más pequeño que alcance
- Normalizar con criterio y **desnormalizar** solo si se mide la mejora
- **Particionar** las tablas grandes, por ejemplo por rango de fechas
- Archivar históricos y mantener los BLOB aparte
*Estructuras bien pensadas hacen que las consultas lean menos páginas.*
> Narración: Para optimizar estructuras: elige el tipo de dato más pequeño que alcance, normaliza con criterio y desnormaliza solo si mides una mejora. Particiona las tablas grandes, por ejemplo por rango de fechas, archiva los históricos y mantén los blobs aparte. Así las consultas leen menos páginas.

### Quiz: Una app guarda fotos de perfil de 3 MB dentro de la base. ¿Qué tipo de dato es el adecuado?
- a) TINYBLOB
- b) BLOB
- c) MEDIUMBLOB
- d) VARCHAR(255)
**Correcta: c** — MEDIUMBLOB admite hasta 16 MB; BLOB solo 64 KB.

### Quiz: Una tienda reparte sus clientes entre dos servidores según la zona: zonas 1 a 5 en el A y 6 a 10 en el B. ¿Qué distribución es?
- a) Horizontal (sharding): se reparten filas
- b) Vertical: se reparten columnas
- c) Un clúster de alta disponibilidad
- d) Una réplica de respaldo
**Correcta: a** — Repartir filas según un criterio es sharding: distribución horizontal.

### Quiz: En un 2PC, un nodo respondió «listo» y otro no pudo prepararse. ¿Qué decide el coordinador?
- a) COMMIT global
- b) COMMIT solo en el nodo que estaba listo
- c) Esperar indefinidamente sin decidir
- d) ABORT global: todos hacen rollback
**Correcta: d** — Basta un voto negativo para abortar: la transacción es todo o nada en todos los nodos.

### Caso práctico
**Enunciado:** Una app de expedientes médicos guarda pacientes y sus radiografías (8 MB cada una). Dos sedes, norte y sur, consultan casi solo a sus propios pacientes y la base se satura. ==Proponga cómo guardar las imágenes, cómo repartir los datos y cómo transferir un paciente entre sedes sin dejarlo a medias.==
**Solución:**
- Radiografías: **MEDIUMBLOB** (hasta 16 MB) con su **MIME type**, o archivo externo y solo la **ruta**
- Imágenes en una tabla aparte (**vertical**): el perfil se lee rápido sin cargar BLOBs
- Una base por sede: **sharding horizontal** por sede, cada una con sus pacientes
- Una **réplica** de cada sede como respaldo y para repartir lecturas
- Transferir un paciente = transacción distribuida: **2PC** (prepare en ambas, commit o abort global)

### Resumen para el examen
- **BLOB** guarda binarios + **MIME type**; MEDIUMBLOB hasta 16 MB, LONGBLOB hasta 4 GB
- **Página:** unidad de E/S en disco (InnoDB 16 KB); aprovecha la localidad
- **Clúster** = nodos como un sistema · **copia** = datos duplicados
- **Horizontal** (sharding) reparte filas · **vertical** reparte columnas o tablas
- **2PC:** prepare → todos «listo» = commit; uno falla = abort global
> Narración: Para llevar al examen: un blob guarda binarios junto con su mime type, y medium blob llega a dieciséis megabytes. La página es la unidad de lectura en disco, de dieciséis kilobytes en InnoDB. Un clúster son nodos que funcionan como un solo sistema, y una copia solo duplica datos. La distribución horizontal, o sharding, reparte filas, y la vertical reparte columnas o tablas. Y en el commit de dos fases, si todos están listos hay commit global, y si uno falla, abort global. ¡Éxito en tu privado!

## 12 - Tablas in-memory, homologación y troubleshooting
*Spec:* `specs/Sistemas de bases de datos 1 - 12 - Tablas in-memory, homologación y troubleshooting.json` · **Aviso:** Basado en el programa del curso (sin diapositivas de clase)

### Tablas ==in-memory==, homologación y troubleshooting
*Velocidad en memoria, ambientes iguales y cómo diagnosticar fallos · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 1</sub>
> Narración: Repaso de bases de datos uno. Último tema del curso: tablas en memoria, homologación entre ambientes y troubleshooting. Este video se basa en el programa del curso. Después, tres preguntas tipo examen y un caso aplicado.

### Tablas in-memory: el motor MEMORY
**MEMORY · RAM**
- Datos en RAM: lecturas y escrituras muy rápidas
- Índices hash por defecto
- Se pierden al reiniciar el servidor
- Sin transacciones ni llaves foráneas
**InnoDB · disco**
- Los datos sobreviven a un reinicio
- Más lento que la memoria
- Soporta FK, ACID y bloqueo por fila
*Uso típico de MEMORY: caché, sesiones y tablas temporales.*
> Narración: En MySQL, el motor MEMORY guarda los datos en la memoria RAM. Las lecturas y escrituras son muy rápidas, y los índices son hash por defecto. Pero es volátil: los datos se pierden al reiniciar el servidor, y no tiene transacciones ni llaves foráneas. InnoDB, en cambio, guarda en disco: es más lento, pero persistente, con A C I D y bloqueo por fila. El motor MEMORY se usa para caché, sesiones y tablas temporales.

### Crear una tabla en memoria y una temporal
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
*Nota:* Tras un reinicio, la tabla MEMORY queda **vacía**: la estructura se conserva, los datos no. La tabla **TEMPORARY** vive solo durante la sesión.
> Narración: Para crear una tabla en memoria basta con indicar engine igual a memory. Aquí, una tabla de sesiones activas. También se pueden crear tablas temporales, que viven solo durante la sesión. Y recuerda: tras un reinicio, la tabla memory queda vacía; la estructura se conserva, pero los datos no.

### ¿Cuándo usar una tabla en memoria?
| Caso | ¿En memoria? | Por qué |
|---|---|---|
| Sesiones de usuarios | Sí | Dato efímero y muy consultado |
| Caché de resultados | Sí | Se puede reconstruir si se pierde |
| Cálculo intermedio de un procedimiento | Sí | Tabla temporal de la sesión |
| Historial de salarios | No | Debe ser durable y es voluminoso |
| Pagos y facturas | No | Requiere transacciones y durabilidad |
> Narración: Se usa memoria para lo efímero y lo muy consultado: sesiones de usuarios, cachés de resultados que se pueden reconstruir, y cálculos intermedios dentro de un procedimiento. No se usa para datos que deben ser durables, como el historial de salarios, ni para datos que requieren transacciones, como pagos y facturas.

### Homologación: alinear ambientes y sistemas
1. **Inventariar** — diferencias de tablas, columnas, tipos, índices y nombres entre ambientes
2. **Definir el estándar** — nomenclatura y tipos comunes (por ejemplo DECIMAL para dinero)
3. **Scripts versionados** — ALTER e INSERT de migración, revisados y guardados en el control de versiones
4. **Aplicar por etapas** — primero desarrollo y QA, y al final producción
5. **Validar** — conteos, llaves y datos coinciden entre ambientes
> Narración: Homologar es alinear estructuras, tipos de datos, nomenclatura y datos entre ambientes, como desarrollo, QA y producción, o entre sistemas distintos. Se empieza inventariando las diferencias, y definiendo un estándar común, por ejemplo, decimal para dinero. Luego se escriben scripts de migración versionados, se aplican primero en desarrollo y QA, y al final en producción. Y se valida que los conteos, las llaves y los datos coincidan.

### Troubleshooting: ¿qué herramienta uso?
| Síntoma | Herramienta o comando |
|---|---|
| Consulta lenta | Slow query log y EXPLAIN |
| Consultas largas o conexiones colgadas | SHOW PROCESSLIST |
| Bloqueos y deadlocks | SHOW ENGINE INNODB STATUS |
| Caídas o fallos al iniciar | El error log del servidor |
| Errores de integridad | Revisar FK, UNIQUE y los códigos de error (1062, 1213) |
> Narración: Para diagnosticar una consulta lenta, usa el slow query log y explain. Para ver consultas largas o conexiones colgadas, usa show processlist. Para bloqueos y deadlocks, show engine innodb status muestra el último deadlock detectado. Las caídas se revisan en el error log, y los errores de integridad se resuelven revisando las llaves foráneas, las restricciones únicas y los códigos de error, como mil sesenta y dos y mil doscientos trece.

### Metodología de troubleshooting
**Reproducir → Medir → Aislar la causa → Corregir**
- **Reproducir**: con los mismos datos y la misma carga
- **Medir**: slow log, EXPLAIN, PROCESSLIST
- **Aislar la causa**: ¿red, aplicación o base de datos?
- **Corregir**: índice, reescritura o configuración
*Y siempre **verificar** que el problema desapareció y no apareció otro.*
> Narración: La metodología es siempre la misma. Primero reproducir el problema, con los mismos datos y la misma carga. Luego medir, con el slow log, explain y processlist. Después aislar la causa: ¿es la red, la aplicación o la base de datos? Luego corregir, con un índice, una reescritura o un cambio de configuración. Y al final, verificar que el problema desapareció.

### Quiz: Una web guarda sesiones de usuarios con lecturas constantes, y puede perderlas al reiniciar. ¿Qué conviene?
- a) InnoDB con llaves foráneas
- b) Una tabla con motor MEMORY
- c) Una columna LONGBLOB
- d) Una vista materializada
**Correcta: b** — Dato efímero y muy leído: MEMORY da velocidad; si se pierde, el usuario inicia sesión de nuevo.

### Quiz: Se sospecha de un deadlock. ¿Qué comando muestra el último deadlock detectado por InnoDB?
- a) SHOW TABLES
- b) EXPLAIN
- c) SHOW ENGINE INNODB STATUS
- d) SHOW INDEX
**Correcta: c** — SHOW ENGINE INNODB STATUS incluye la sección del último deadlock.

### Quiz: Desarrollo usa DOUBLE para precios y producción DECIMAL(10,2). ¿Qué proceso corrige la diferencia?
- a) Homologación con scripts de migración versionados
- b) Truncar la tabla en producción
- c) Cambiar solo desarrollo, sin script
- d) Crear una vista con CAST
**Correcta: a** — Homologar = alinear ambientes con scripts versionados, probados antes de producción.

### Caso práctico
**Enunciado:** En una aseguradora, QA guarda 'monto' como DOUBLE y producción como DECIMAL(10,2). Un reporte semanal tarda 40 s solo en producción, y la tabla de sesiones del portal, en InnoDB, lo vuelve lento. ==Proponga el plan.==
**Solución:**
- Homologar a **DECIMAL(10,2)** con un script de migración **versionado**, probado primero en QA
- Reporte lento: **slow query log** y **EXPLAIN** para buscar `type: ALL` y falta de índice
- Corregir con un **índice** o reescritura y volver a medir con EXPLAIN
- Sesiones: tabla **MEMORY** (o caché); se acepta perderlas al reiniciar
- Verificar en producción: tiempos, conteos de filas y errores

### Resumen para el examen
- **MEMORY:** datos en RAM, índices hash, **volátil**; sin transacciones ni FK
- Úsala para **sesiones, caché y tablas temporales**; no para pagos ni historiales
- **Homologación:** inventariar → estándar → **scripts versionados** → QA → producción
- Herramientas: **slow log, EXPLAIN, PROCESSLIST, INNODB STATUS, error log**
- Método: **reproducir → medir → aislar → corregir → verificar**
> Narración: Para llevar al examen: el motor memory guarda en RAM, usa índices hash y es volátil. Sirve para sesiones, caché y tablas temporales, pero no para pagos ni historiales. La homologación alinea ambientes con scripts de migración versionados, primero en QA y al final en producción. Para diagnosticar, usa el slow log, explain, processlist, innodb status y el error log. Y sigue siempre el método: reproducir, medir, aislar, corregir y verificar. Con esto terminas bases de datos uno. ¡Éxito en tu privado!

