<!-- hash: 2e8e39d8ee94 -->
# Sistemas de bases de datos 1 — resumen

## 01 - Bases de datos, DBMS y modelo relacional (reglas de Codd)
**Conceptos clave**
- Base de datos = datos organizados; DBMS/SGBD = software que la gestiona (MySQL, Oracle, SQL Server).
- Relación = tabla (conjunto de tuplas, sin orden ni duplicados); tupla = fila; atributo = columna. PK única y no nula; FK apunta a la PK de otra tabla (integridad referencial).
- Cardinalidad 1:1, 1:N (FK en el lado muchos), N:M (tabla intermedia). Diagrama ER: entidad en cuadro, relación en rombo, FK con asterisco.
- Reglas de Codd (12 + regla 0): información, acceso garantizado (tabla + PK + columna), NULL sistemático (≠ 0 y ≠ ''), catálogo en línea, independencia física y lógica, no subversión.
- Tipos de BD: relacionales, no relacionales, jerárquicas, orientadas a objetos, multidimensionales. Relacional: menos redundancia y más integridad, pero esquema rígido, difícil escalar horizontalmente, joins caros a gran volumen.

**Reglas para el producto**
- Toda tabla con PK única y no nula.
- Toda relación entre entidades implementada con FK declarada (no solo por convención en código).
- Usa NULL para «desconocido / no aplica»; nunca 0 ni cadena vacía como sustituto.
- Guarda cada dato una sola vez (p. ej. teléfono solo en Cliente).

**Artefactos sugeridos**
- Diagrama entidad-relación con cardinalidades y FK marcadas.

## 02 - Modelo entidad-relación: llaves, cardinalidad y tipos de datos
**Conceptos clave**
- Llaves: primaria, foránea, simple, compuesta, candidata (las no elegidas quedan como UNIQUE).
- Cardinalidad 1:1 (FK única), 1:N (FK en el lado muchos), N:M (tabla intermedia con PK compuesta habitual), mínima cero = participación opcional.
- Tipos MySQL: VARCHAR(n) (CHAR fijo), INT/BIGINT (el más pequeño que alcance), DECIMAL(p,s) para dinero (no FLOAT), DATE/DATETIME, BOOLEAN = TINYINT(1).
- Redundancia → anomalías de inserción, actualización y borrado.

**Reglas para el producto**
- Toda relación N:M con tabla intermedia y dos FK; nunca listas separadas por comas en una columna.
- Montos de dinero en DECIMAL (p. ej. DECIMAL(10,2)); prohibido FLOAT/DOUBLE para dinero.
- Declara como UNIQUE las llaves candidatas no elegidas como PK (p. ej. DPI, correo).
- Define la PK compuesta que exprese la regla de negocio (p. ej. estudiante + curso + período).
- Usa el tipo entero más pequeño que alcance.

**Artefactos sugeridos**
- Diagrama ER con tabla intermedia para cada N:M.
- Diccionario de datos (columna, tipo, restricción).

## 03 - Normalización: de 1FN a 5FN
**Conceptos clave**
- 1FN: valores atómicos, PK única y no nula. 2FN: sin dependencias parciales de la llave compuesta. 3FN: sin dependencias transitivas. BCNF: todo determinante es llave candidata. 4FN: sin dependencias multivaluadas (no mezclar listas independientes). 5FN: dependencias de unión.
- Cada forma normal incluye las anteriores.
- Ejemplo: Alumno con materias y teléfonos en una celda → Carrera, Alumno, AlumnoMateria, TelefonoAlumno.

**Reglas para el producto**
- El esquema cumple al menos 3FN; cualquier desnormalización se justifica con medición.
- Un valor por celda: los atributos multivaluados van en tabla aparte con una fila por valor.
- Listas independientes (p. ej. teléfonos y cursos) en tablas separadas (4FN).

**Artefactos sugeridos**
- Tabla de dependencias funcionales y la descomposición paso a paso hasta 3FN.

## 04 - SQL básico: DDL, CRUD, constraints y álgebra relacional
**Conceptos clave**
- SQL declarativo. DDL (CREATE, ALTER, DROP), DML (INSERT, SELECT, UPDATE, DELETE = CRUD), DCL (GRANT, REVOKE), TCL (COMMIT, ROLLBACK).
- Constraints: PRIMARY KEY, NOT NULL, UNIQUE, CHECK (edad >= 18), DEFAULT 'ACTIVO', FOREIGN KEY.
- UPDATE y DELETE sin WHERE afectan todas las filas.
- BETWEEN (incluye extremos), IN, LIKE (% varios, _ uno), ORDER BY (ASC por defecto), LIMIT/OFFSET (página 3 de 10 = LIMIT 10 OFFSET 20).
- Álgebra relacional: σ = WHERE, π = columnas del SELECT, × = CROSS JOIN, ∪ ∩ − = UNION/INTERSECT/EXCEPT, ⋈ = JOIN, ρ = AS. INNER = intersección; LEFT conserva la izquierda con NULL.

**Reglas para el producto**
- Toda regla de dominio expresable en BD se declara como constraint (NOT NULL, UNIQUE, CHECK, DEFAULT).
- Ningún UPDATE/DELETE sin WHERE en código de la aplicación.
- Toda lista paginada usa ORDER BY + LIMIT/OFFSET.
- Precios con CHECK (precio > 0).

**Artefactos sugeridos**
- Script DDL con constraints.
- Consultas CRUD de ejemplo y prueba de paginación.

## 05 - Integridad de datos: referencial, de dominio y acciones en cascada
**Conceptos clave**
- Integridad de entidad (PK), referencial (FK → PK existente o NULL), de dominio (tipo, NOT NULL, CHECK, DEFAULT).
- ON DELETE / ON UPDATE: RESTRICT/NO ACTION (rechaza si hay hijos), CASCADE (borra/propaga a hijos), SET NULL (FK queda NULL; columna debe aceptar NULL), SET DEFAULT (InnoDB no lo soporta).
- En MySQL las FK solo se aplican con InnoDB; MyISAM las ignora.

**Reglas para el producto**
- Toda FK con ON DELETE y ON UPDATE explícitos.
- RESTRICT cuando el historial no se puede perder (p. ej. cliente con facturas, socio con préstamos).
- CASCADE solo cuando los hijos no tienen sentido sin el padre (p. ej. detalle de pedido).
- SET NULL solo en FK que admiten NULL y cuyos hijos deben conservarse.
- Todas las tablas con motor InnoDB.
- Estados como dominio cerrado: CHECK (estado IN (...)).

**Artefactos sugeridos**
- Tabla FK → acción ON DELETE/ON UPDATE → justificación.
- Prueba: borrar un padre con hijos y verificar el comportamiento esperado.

## 06 - Índices: B-Tree vs Hash y optimización de índices
**Conceptos clave**
- Índice acelera lectura; cuesta espacio y hace más lentos INSERT/UPDATE/DELETE.
- B-Tree (B+Tree en InnoDB): logarítmico; =, <, >, BETWEEN, ORDER BY, LIKE 'abc%'; tipo por defecto. Hash: constante, solo igualdad; típico de MEMORY.
- Tipos: clustered (orden físico por PK, uno por tabla), secundario (en InnoDB apunta a la PK), único, compuesto (prefijo izquierdo), full-text.
- Indexar columnas de WHERE, JOIN, ORDER BY con alta selectividad; en compuestos igualdad primero, rango después. Evitar índices redundantes, funciones sobre la columna (YEAR(fecha)), columnas de baja selectividad, sobreindexar tablas de mucha escritura.
- EXPLAIN: type ALL = full scan; ref/range = usa índice; key; rows.

**Reglas para el producto**
- Toda consulta frecuente tiene un índice que cubra sus columnas de WHERE/JOIN/ORDER BY, verificado con EXPLAIN (type ≠ ALL).
- Índices compuestos ordenados: columnas de igualdad primero, rango después (p. ej. (id_cliente, fecha)).
- Filtros por fecha con rangos (fecha >= '2025-01-01' AND fecha < '2026-01-01'), nunca funciones sobre la columna indexada.
- No indexes columnas de baja selectividad ni sobreindexes tablas de bitácora con muchas escrituras.
- Usa UNIQUE INDEX para garantizar unicidad (p. ej. correo).

**Artefactos sugeridos**
- Tabla consulta frecuente → índice → resultado de EXPLAIN antes/después.

## 07 - Consultas avanzadas: funciones, GROUP BY-HAVING, JOINs, subqueries y CTE (BD employees)
**Conceptos clave**
- Agregados COUNT, SUM, AVG (ignora NULL), MAX, MIN; fechas NOW(), DATE_FORMAT.
- WHERE filtra filas antes de agrupar; HAVING filtra grupos con agregados. Orden lógico: FROM → WHERE → GROUP BY → HAVING → SELECT → ORDER BY → LIMIT.
- Registro vigente en employees: to_date = '9999-01-01'.
- Anti-join: LEFT JOIN + WHERE derecha IS NULL = filas sin pareja.
- Subconsulta en FROM (tabla derivada) vs CTE (WITH): el CTE nombra pasos y es más legible.

**Reglas para el producto**
- Condiciones sobre agregados en HAVING, no en WHERE.
- Para «registros sin relación» usa anti-join (LEFT JOIN ... IS NULL).
- Consultas de reporte con varios pasos escritas con CTE (WITH) nombrados.

**Artefactos sugeridos**
- Consultas de reporte con GROUP BY/HAVING y CTE, con resultado esperado.

## 08 - Vistas, sesiones y transacciones: ACID, COMMIT-ROLLBACK y deadlocks
**Conceptos clave**
- Vista: consulta guardada, no almacena datos; simplifica, da seguridad (oculta columnas como salario) y abstrae el esquema.
- Transacción: START TRANSACTION … COMMIT / ROLLBACK; todo o nada; cada conexión es una sesión; bloqueos se liberan al terminar.
- ACID: atomicidad (undo/rollback), consistencia (PK, FK, CHECK), aislamiento (bloqueos, niveles), durabilidad (redo log).
- Deadlock: 4 condiciones de Coffman (exclusión mutua, retención y espera, no apropiación, espera circular); InnoDB elige víctima y hace ROLLBACK (error 1213).
- Prevención: mismo orden de acceso, transacciones cortas, índices adecuados, reintentar la víctima.

**Reglas para el producto**
- Toda operación que modifica varias filas relacionadas (p. ej. transferencia débito/crédito) va en una transacción explícita.
- Accede a las filas siempre en el mismo orden (p. ej. menor id primero) en transacciones concurrentes.
- Transacciones cortas, sin pasos innecesarios dentro.
- La aplicación reintenta la transacción ante el error 1213.
- Expón datos restringidos mediante vistas con solo las columnas permitidas y otorga permiso solo sobre la vista.

**Artefactos sugeridos**
- Prueba de concurrencia que reproduzca y verifique el manejo de deadlock.
- Definición de vistas por rol.

## 09 - Procedimientos almacenados, funciones de usuario, cursores y handlers
**Conceptos clave**
- Procedimiento (CALL; IN/OUT/INOUT; DML y transacciones; varios resultsets) vs función (RETURNS un valor; usable en SELECT/WHERE; no debería modificar datos). Menos tráfico de red, lógica reutilizable.
- DELIMITER // para usar ; en el cuerpo. Control: IF/ELSEIF/CASE, LOOP/LEAVE, WHILE, REPEAT…UNTIL, ITERATE.
- Cursor: DECLARE → OPEN → FETCH en ciclo → CLOSE; fin con CONTINUE HANDLER FOR NOT FOUND. Orden de DECLARE: variables → cursores → handlers.
- Handlers: CONTINUE, EXIT; SQLEXCEPTION, SQLWARNING, NOT FOUND, 1062 / SQLSTATE '23000' (llave duplicada); SIGNAL lanza errores propios.
- Cursor sobre ~300 000 filas es lento; mejor por conjuntos (LAG o self-join).

**Reglas para el producto**
- Prefiere operaciones por conjuntos; cursores solo como último recurso.
- Todo procedimiento que inserta maneja la llave duplicada (1062) con un handler explícito.
- Funciones de usuario sin efectos secundarios (no modifican datos).

**Artefactos sugeridos**
- Procedimiento con parámetros IN/OUT y handler, con prueba de error 1062.

## 10 - Queries dinámicos, SQL injection y planes de ejecución (EXPLAIN)
**Conceptos clave**
- Query dinámico: CONCAT + PREPARE → EXECUTE → DEALLOCATE PREPARE.
- SQL en la BD (menos tráfico, permisos por procedimiento) vs en la aplicación (capa Modelo de MVC, más fácil de versionar y probar).
- Inyección: ' OR '1'='1 devuelve todos los usuarios. Solución: prepared statements con ? y EXECUTE … USING, validación, mínimo privilegio.
- Nombres de columna/orden no se parametrizan: lista blanca.
- EXPLAIN: type ALL (full scan), const/ref/range, key, rows, Extra: Using filesort/temporary (costoso).
- Optimizar: evitar SELECT *, filtrar temprano, índices en WHERE/JOIN, sin funciones sobre columnas indexadas, JOIN en vez de subconsultas correlacionadas; medir antes y después.

**Reglas para el producto**
- Todo valor de entrada del usuario llega a SQL como parámetro (?); prohibido concatenar.
- Columnas de orden o filtros dinámicos validados contra lista blanca.
- Filtros opcionales agregados cada uno con su propio parámetro.
- Usuario de BD de la aplicación con mínimo privilegio (p. ej. solo SELECT donde corresponde).
- Sin SELECT * en código de producción; pide solo las columnas necesarias.

**Artefactos sugeridos**
- Prueba de inyección (' OR '1'='1) sobre cada búsqueda/login.
- EXPLAIN antes/después de cada optimización.

## 11 - Almacenamiento y estructuras: BLOBs, páginas, clusterización, distribución y 2PC
**Conceptos clave**
- BLOB: TINYBLOB 255 B, BLOB 64 KB, MEDIUMBLOB 16 MB, LONGBLOB 4 GB; guardar MIME type; alternativa: archivo externo y solo la ruta en BD.
- Página InnoDB = 16 KB, unidad de E/S; localidad; B+Tree en páginas; BLOB grandes en páginas de overflow.
- Clúster (nodos coordinados, disponibilidad, reparto de carga) vs copia/réplica (respaldo, reparte lecturas, no da HA por sí sola).
- Distribución horizontal (sharding, reparte filas) vs vertical (reparte columnas/tablas).
- 2PC: PREPARE → votación → COMMIT global si todos «listo», ABORT global si uno falla; coordinador es punto crítico.
- Optimizar: tipo más pequeño, desnormalizar solo si se mide, particionar por rango de fechas, archivar históricos, BLOB aparte.

**Reglas para el producto**
- Archivos binarios guardados con su MIME type; preferir almacenamiento externo con la ruta en BD, o BLOB en tabla aparte.
- Elige el tipo de BLOB por tamaño máximo (p. ej. fotos de 3 MB → MEDIUMBLOB).
- Una réplica no se considera alta disponibilidad; la HA requiere clúster.
- Toda operación que modifique varios nodos/bases se hace con 2PC (o mecanismo atómico equivalente).
- Particiona tablas grandes por rango de fechas cuando el volumen lo justifique.

**Artefactos sugeridos**
- Diagrama de distribución (sharding/vertical, réplicas).
- Diagrama de secuencia del 2PC.

## 12 - Tablas in-memory, homologación y troubleshooting (fuente: conocimiento general)
**Conceptos clave**
- Motor MEMORY: datos en RAM, índices hash, volátil (vacía tras reinicio, conserva estructura), sin transacciones ni FK. InnoDB: persistente, ACID, FK, bloqueo por fila. TEMPORARY vive solo durante la sesión.
- MEMORY para sesiones, caché y cálculos intermedios; no para historiales, pagos ni facturas.
- Homologación: inventariar diferencias → definir estándar (DECIMAL para dinero) → scripts de migración versionados → aplicar en desarrollo y QA, luego producción → validar conteos, llaves y datos.
- Troubleshooting: slow query log + EXPLAIN (lento), SHOW PROCESSLIST (consultas/conexiones colgadas), SHOW ENGINE INNODB STATUS (deadlocks), error log (caídas), FK/UNIQUE y códigos 1062/1213 (integridad).
- Método: reproducir → medir → aislar (red, app o BD) → corregir → verificar.

**Reglas para el producto**
- Datos efímeros reconstruibles (sesiones, caché) pueden ir en memoria; pagos y datos durables siempre en InnoDB.
- Todo cambio de esquema mediante script de migración versionado, aplicado primero en desarrollo/QA y luego en producción.
- Mismos tipos y nomenclatura en todos los ambientes (p. ej. DECIMAL(10,2) en QA y producción).
- Slow query log habilitado en producción.

**Artefactos sugeridos**
- Carpeta de migraciones versionadas.
- Checklist de validación post-migración (conteos, llaves).
- Runbook de troubleshooting por síntoma.

## Aplicación al MVP
1. Diagrama ER del dominio con PK en todas las tablas, FK declaradas y tablas intermedias para cada N:M; esquema en 3FN.
2. Toda FK con ON DELETE/ON UPDATE explícito (RESTRICT para historial, CASCADE para detalle, SET NULL para opcionales) y motor InnoDB.
3. Constraints de dominio en la BD: NOT NULL, UNIQUE (correo), CHECK (montos > 0, estados en lista cerrada), DEFAULT.
4. Dinero en DECIMAL(10,2), nunca FLOAT/DOUBLE.
5. Todo acceso a SQL con prepared statements; orden/columnas dinámicas por lista blanca; usuario de BD con mínimo privilegio.
6. Operaciones multi-fila en transacciones cortas, con orden de bloqueo fijo y reintento ante error 1213.
7. Índices para las consultas frecuentes (igualdad primero, rango después), verificados con EXPLAIN; sin funciones sobre columnas indexadas.
8. Migraciones de esquema versionadas y aplicadas por etapas (dev → QA → producción).
9. Archivos (imágenes, PDF) fuera de las tablas principales: almacenamiento externo con ruta + MIME type.
10. Listados con ORDER BY + LIMIT/OFFSET y slow query log activo para diagnosticar.
