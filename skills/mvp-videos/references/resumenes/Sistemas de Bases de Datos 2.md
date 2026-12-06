<!-- hash: 7f758fc0f080 -->
# Sistemas de Bases de Datos 2 — resumen

## 01 - Repaso de DB1 y álgebra relacional
**Conceptos clave**
- DBMS protege integridad; llaves primaria, foránea y única; ACID; normalización quita redundancia; índices aceleran búsquedas; triggers/procedimientos/funciones guardan lógica en la base.
- Álgebra relacional (Codd): formal y procedimental, operaciones cerradas (relación → relación), encadenables; el SQL se traduce a ella y el optimizador la reescribe.
- 6 básicos: σ selección (WHERE), π proyección (SELECT DISTINCT), ρ renombre (AS), ∪ (UNION), − (EXCEPT), × (CROSS JOIN).
- Derivados: ∩ (INTERSECT), ⋈ natural (JOIN ... ON), theta-join = σ sobre ×, semijoin/antijoin (EXISTS / NOT EXISTS), división ÷ = preguntas de "TODOS" (doble NOT EXISTS).
- Optimizador: empujar σ antes del join, proyectar temprano, join conmutativo y asociativo (elige orden), selecciones en cascada separables. Mismo resultado, distinto costo.

**Reglas para el producto**
- Filtrar antes de unir: toda consulta sobre tablas grandes aplica WHERE selectivo antes del JOIN (verificable con el plan).
- Seleccionar solo las columnas necesarias (no `SELECT *` en consultas de producción).
- Resolver "registros sin relación" con NOT EXISTS (antijoin) y "relacionados con todos" con doble NOT EXISTS.

**Artefactos**
- Traducción SQL → expresión en álgebra relacional de las consultas críticas.
- Comparación de planes antes/después de empujar la selección.

## 02 - Redo log y logs de la base de datos
**Conceptos clave**
- Redo log = durabilidad (D de ACID). Flujo: cambio → redo log buffer → LGWR (al COMMIT) → redo log files; write-ahead logging (primero el log secuencial, después datafiles).
- Uso circular con log switch; mínimo 2 grupos; miembros idénticos multiplexados en discos distintos; si ningún miembro del siguiente grupo sirve, la instancia se detiene.
- Estados de grupo: CURRENT, ACTIVE, INACTIVE (tras checkpoint), UNUSED.
- ARCHIVELOG: ARCn copia cada grupo lleno → recuperación a punto en el tiempo, backups en caliente, standby. NOARCHIVELOG solo protege ante caída de instancia, no ante pérdida de disco.
- Redo (rehacer confirmado, recuperación hacia adelante) vs undo (rollback, lecturas consistentes MVCC, valor anterior).
- Otros logs: alert log, trace, listener, audit trail; MySQL: binlog, error, general, slow query.
- LogMiner: `SELECT sql_redo, sql_undo FROM v$logmnr_contents`; auditoría, revertir error lógico, replicación; requiere diccionario.
- En ARCHIVELOG, si se llena el disco de archivado la base se congela.

**Reglas para el producto**
- La base de producción opera en modo con archivado de log (ARCHIVELOG o equivalente) y permite recuperación a un punto en el tiempo.
- Redo/log de transacciones multiplexado en al menos 2 discos distintos.
- Backups periódicos + logs archivados; probar la restauración a un punto en el tiempo.
- Alerta de espacio en el destino de archivado antes de que se llene.
- Habilitar slow query log y auditoría para poder revertir errores lógicos.

**Artefactos**
- Diagrama del flujo buffer → LGWR → redo files → archivado.
- Plan de respaldo y recuperación (RPO) con prueba de restauración.
- Tabla de logs habilitados y su propósito.

## 03 - Páginas, bloques, extents, segmentos y ROWID
**Conceptos clave**
- Jerarquía: tablespace (→ datafiles) → segmento → extent (bloques contiguos) → data block (unidad mínima de E/S); bloque típico 8 KB Oracle, 16 KB InnoDB.
- Lectura por páginas por principio de localidad; páginas en buffer cache.
- Formato de bloque: header, table directory, row directory (2 bytes/fila, no se recupera al borrar), free space, row data; overhead ~84–107 bytes.
- PCTFREE (def. 10): reserva para updates; PCTUSED (def. 40): reabre inserts, solo MSSM; ASSM usa bitmaps e ignora PCTUSED. Ej.: PCTFREE 20/PCTUSED 40 → inserta hasta 80 %, reabre bajo 40 %.
- Row migration (fila crece y se mueve dejando puntero) vs row chaining (fila mayor que un bloque). MOVE/SHRINK SPACE cambian rowids e invalidan índices.
- ROWID extendido: 18 caracteres base 64 = objeto (6) + archivo (3) + bloque (6) + fila (3). IOT usa UROWID. InnoDB: sin rowid físico, clustered por PK; sin PK crea DB_ROW_ID oculto de 6 bytes.

**Reglas para el producto**
- Nunca usar ROWID (ni direcciones físicas) como identificador persistente en la aplicación; usar la PK.
- Toda tabla InnoDB con PK explícita.
- Tablas de solo inserción (bitácoras, transacciones): reserva de espacio baja; tablas con filas que crecen: reserva alta.
- Tras reorganizar (MOVE/SHRINK) reconstruir índices.

**Artefactos**
- Tabla de parámetros de almacenamiento por tabla según patrón de escritura.

## 04 - Almacenamiento físico y storage engines de MySQL (InnoDB)
**Conceptos clave**
- Capas: cliente → capa de servidor (parser, optimizador, caché, seguridad) → storage engine pluggable por tabla → archivos.
- InnoDB por defecto desde 5.5: ACID, bloqueo por fila, MVCC, FK, clustered por PK, crash recovery; aislamiento y locks los maneja InnoDB.
- Componentes: buffer pool, redo log (ib_logfile0/1), undo log, doublewrite buffer (evita páginas rotas de 16 KB), O_DIRECT/fsync/E/S asíncrona.
- Otros: MyISAM (sin transacciones ni FK, bloqueo por tabla, legado), MEMORY (volátil), CSV, ARCHIVE (comprimido, solo INSERT/SELECT), BLACKHOLE (relay de replicación). MariaDB = fork de Monty Widenius.
- `ENGINE = InnoDB`, `ENGINE = MEMORY`, `SHOW ENGINES;`.

**Reglas para el producto**
- Toda tabla transaccional (pagos, pedidos, detalle) en InnoDB con FK explícitas; prohibido MyISAM para datos de negocio.
- Pedido y detalle se escriben en una sola transacción (sin pedidos huérfanos tras una caída).
- MEMORY solo para datos volátiles (sesiones temporales); ARCHIVE para históricos de solo inserción.

**Artefactos**
- Tabla de engine elegido por tabla y su justificación.
- Prueba de caída: interrumpir una transacción pedido+detalle y verificar que no quedan registros parciales.

## 05 - Tablas del sistema, diccionario de datos y DUAL
**Conceptos clave**
- Diccionario = metadata (tablas, columnas, índices, usuarios, privilegios, estadísticas) mantenida por el DBMS en cada DDL; solo lectura; regla 4 de Codd (catálogo en línea relacional).
- Usos: optimizar (estadísticas), validar, proteger, descubrir, invalidar dependientes.
- Oracle: USER_, ALL_, DBA_, V$ (dinámicas: V$LOG, V$LOGFILE, V$SESSION).
- TimesTen: SYS.TABLES (NUMTUPS), SYS.COLUMNS, SYS.VIEWS, SYS.COL_STATS, SYS.ALL_DEPENDENCIES.
- DUAL: 1 fila, 1 columna (DUMMY='X'); `SELECT SYSDATE FROM dual`. MySQL: `SELECT NOW();`, information_schema, performance_schema, mysql, sys.

**Reglas para el producto**
- Nunca modificar el catálogo del sistema a mano; solo consultarlo.
- Scripts de auditoría/verificación de esquema leen information_schema (filtrando por table_schema) y no dependen de sintaxis propietaria.
- Monitoreo de sesiones y estado con performance_schema/sys (o V$).

**Artefactos**
- Consulta de inventario de tablas/columnas desde information_schema para verificar el esquema desplegado.

## 06 - NoSQL: por qué, tipos, CAP-BASE y bases de documentos (+ autoestudio REST-SOAP-GraphQL-MEAN)
**Conceptos clave**
- NoSQL por volumen, velocidad, variedad, esquema flexible, escala horizontal, alta disponibilidad. Tipos: documentos, llave-valor, columnares, jerárquicas, grafos, series de tiempo.
- BASE: Basically Available, Soft state, Eventual consistency. CAP: ante partición se elige consistencia o disponibilidad.
- Relacional: esquema fijo, vertical, joins, ACID, ad hoc potente. NoSQL: flexible, horizontal, embebido, BASE, consultas limitadas. Persistencia políglota / híbridos.
- Documentos (JSON/BSON/XML/YAML, índices por campo, `_id` único, sin FK impuesta por el motor) vs llave-valor (valor opaco, solo por llave).
- REST (sin estado, GET/POST/PUT/PATCH/DELETE, JSON), SOAP (XML Envelope/Header/Body, WSDL, banca/gobierno), GraphQL (un endpoint, el cliente pide campos), MEAN.

**Reglas para el producto**
- Elegir el almacén por necesidad: facturación/dinero en relacional ACID; catálogo con atributos variables en documentos; sesiones/carritos en llave-valor.
- Si se usa base de documentos, la integridad referencial la valida la aplicación (validar existencia del `_id` referenciado).
- Documentar por componente distribuido si prioriza consistencia o disponibilidad ante partición.
- API REST con verbos HTTP semánticos (PATCH modifica, PUT reemplaza) y JSON.

**Artefactos**
- Diagrama de arquitectura de persistencia políglota.
- Tabla SQL vs NoSQL por módulo con decisión CAP.

## 07 - MongoDB: CRUD, cursores, agregaciones, índices, atomicidad y transacciones
**Conceptos clave**
- BD → colección → documento (BSON, máx. 16 MB) → campo; `_id` obligatorio, único, inmutable; ObjectId de 12 bytes.
- CRUD: insertOne/Many, find(filtro, proyección), notación de punto, arreglos; updateOne/Many con $set/$inc; replaceOne sustituye todo (menos `_id`); deleteOne/Many.
- Operadores: $eq $ne $gt $gte $lt $lte $in $nin; $and $or $not $nor; $all $elemMatch $size; $set $unset $inc $push $pull $addToSet.
- find() devuelve cursor (forEach, hasNext, toArray, sort, limit, skip); lotes; expira por inactividad (~10 min).
- Pipeline: $match (WHERE), $group (GROUP BY), $sort, $project, $limit, $lookup (LEFT JOIN), $unwind.
- Índices: simple, compuesto, multikey, texto, geo, hashed, TTL (`expireAfterSeconds: 3600`).
- Atomicidad por documento; transacciones multi-documento desde 4.0 (replica sets) y 4.2 (sharded), con costo.

**Reglas para el producto**
- Actualizaciones parciales con $set; replaceOne solo cuando se reemplaza el documento entero intencionalmente.
- Operaciones que afectan varios documentos y deben ser todo o nada usan transacción multi-documento (o se rediseña para embeber).
- Sesiones con índice TTL (p. ej. 3600 s).
- En agregaciones, $match primero; índice compuesto sobre los campos del $match.
- Documentos acotados por debajo de 16 MB.

**Artefactos**
- Pipelines de agregación de los reportes.
- Lista de índices por colección (incluido TTL).
- Prueba de transferencia entre dos documentos con abort.

## 08 - Modelado de documentos: embebido vs referenciado y estructuras de árbol
**Conceptos clave**
- Embebido: una consulta, escritura atómica, duplica. Referenciado: guarda `_id`, varias consultas/$lookup, transacción para atomicidad, no duplica. Decisión duplicidad vs velocidad según patrones de acceso, no según el E-R.
- Embebido: 1 a 1, 1 a pocos, leídos juntos, "contiene". Referenciado: 1 a muchos grande, N a M, compartidos/cambiantes, crecimiento sin límite (16 MB).
- Árboles: referencia al padre (mover fácil), a los hijos, arreglo de ancestros (rápido con índice), path materializado (regex de prefijo), nested sets (left/right, subárbol rápido, árbol estático).

**Reglas para el producto**
- Modelar cada colección según cómo consulta la aplicación.
- Embeber lo que cambia junto (p. ej. líneas de un pedido); referenciar lo que crece sin límite o se comparte (p. ej. comentarios, cursos).
- Árboles consultados por ancestros: arreglo de ancestros indexado.
- Documentar el modelo: colecciones, campos y por qué embebido o referenciado.

**Artefactos**
- Documento del modelo de datos con la justificación embebido/referenciado.
- Tabla de patrones de acceso por entidad.

## 09 - Bases de datos jerárquicas, JCR y Adobe Experience Manager (AEM)
**Conceptos clave**
- Modelo jerárquico: árbol, 1 a N, un solo padre, acceso por path; IBM IMS (años 60, Apollo); registro de Windows, JCR, LDAP, XML.
- Ventajas: rápido en árboles, path intuitivo, integridad jerárquica (borrar padre borra subárbol), URL = path (SEO). Desventajas: N a M y entre ramas, memoria, consultas fuera de jerarquía.
- JCR (JSR-170, JSR-283), JCR-SQL2 y XPath, tipos String/Long/Date/Binary/Boolean/Reference/Path, índices Lucene/Solr/Elasticsearch, Observation (listeners = triggers).
- Reglas de David Nuescheler: data first structure later; drive the hierarchy; cuidado con same name siblings; references considered harmful; IDs are evil.
- AEM: Felix (OSGi) → Sling (URL → recurso → script) → Jackrabbit Oak (CRX) → TarMK/MongoMK. Author → replicación → Publish. Caché: navegador → app → Dispatcher → CDN.

**Reglas para el producto**
- Separar entorno de edición (borradores) del de publicación; el público nunca ve borradores.
- Contenido en árbol con URLs legibles que reflejen la jerarquía.
- Borrar un nodo padre elimina (o bloquea) su subárbol; no dejar huérfanos.
- Cachés en capas (CDN + servidor) y balanceador para picos de carga.

**Artefactos**
- Diagrama Author/Publish con capas de caché.
- Árbol de contenido/rutas del sitio.

## 10 - Columnares y desnormalización
**Conceptos clave**
- Por fila = OLTP (consultas sobre un individuo); columnar = OLAP (agregados sobre millones de filas): BI, ETL, cubos.
- Columnar guarda cada columna continua con RowId para reconstruir la tupla; ejemplo "¿quién ganó más?": por fila 16 valores, columnar 4.
- Ventajas: lee solo columnas necesarias, compresión (diccionario, RLE), SUM/AVG/MAX rápidos. Desventajas: insertar/actualizar una fila lento. Cassandra, Redshift.
- Desnormalizar = redundancia a propósito; ETL nocturno de 7 tablas 3FN → ventas_bi con monto precalculado. Útil con datos históricos, estables, gran volumen, consultas repetidas.
- Cubos: drill-down, roll-up, slice, dice, pivot.

**Reglas para el producto**
- No ejecutar reportes analíticos pesados sobre la base transaccional: usar tabla desnormalizada cargada por ETL (o almacén columnar).
- Desnormalizar solo datos históricos/estables; la fuente de verdad sigue normalizada.
- Precalcular agregados (montos) en el ETL.

**Artefactos**
- Diseño de tabla maestra de BI y su proceso ETL.
- Medición de tiempo de reporte antes/después.

## 11 - Bases llave-valor (Redis, DynamoDB) y pregunta de examen: transacciones en MongoDB
**Conceptos clave**
- Llave-valor: hash map persistente, valor opaco, GET/PUT/DELETE solo por llave; usos caché, sesiones, carritos, configuración; escala por hash de la llave; atómico por una llave.
- Redis: en memoria, persistencia RDB/AOF, strings/listas/sets/hashes/sorted sets, TTL, INCR, MULTI/EXEC. DynamoDB: administrado, ítems hasta 400 KB, partition key + sort key, hashing consistente, 3 zonas, consistencia eventual o fuerte; paper Dynamo (2007).
- ACID en Mongo: Transaction Manager (start/commit/abort, ID único), log write-ahead con imagen antes (undo) y después (redo), COMMIT con fsync, locks por documento (2PL + detección de deadlocks) o MVCC, validaciones antes del commit, mayoría en replica set, 2PC entre shards (PREPARE → COMMIT/ABORT, log del coordinador).
- Recuperación: con COMMIT en log → redo; sin COMMIT → undo.

**Reglas para el producto**
- Sesiones y carritos en almacén llave-valor con TTL; nunca consultar por contenido del valor (si hace falta, base de documentos).
- Operaciones de dinero entre cuentas: todo o nada con transacción, aislamiento (nadie ve estados intermedios) y write concern majority.
- Validar reglas de consistencia antes del commit; si fallan, rollback.
- Toda transacción tiene ID único y queda registrada.

**Artefactos**
- Diagrama de commit en dos fases.
- Prueba de fallo a mitad de transferencia verificando que nada cambió.
- Tabla de mapeo ACID → mecanismo.

## Aplicación al MVP
1. Datos de dinero, pedidos y facturación en base relacional ACID (InnoDB), con PK explícita y FK en todas las relaciones; prohibido MyISAM para datos de negocio.
2. Operaciones multi-registro (pedido+detalle, transferencias) dentro de una transacción todo o nada; prueba automática que interrumpe a mitad y verifica que no quedan registros parciales.
3. Backups + log archivado con recuperación a un punto en el tiempo, log multiplexado y alerta de espacio; restauración probada.
4. Nunca usar ROWID/direcciones físicas como identificador; usar la PK.
5. Consultas: filtrar antes de unir, proyectar solo columnas necesarias, índices sobre campos de filtro; revisar planes de las consultas críticas.
6. Sesiones y carritos en llave-valor (p. ej. Redis) con TTL; catálogo variable en documentos si aplica (persistencia políglota documentada).
7. Si se usa MongoDB: modelar por patrones de acceso, embeber lo que cambia junto, referenciar lo ilimitado, $set para updates parciales, y documentar el modelo.
8. Reportes analíticos fuera de la base transaccional (tabla desnormalizada vía ETL).
9. API REST con verbos HTTP semánticos y JSON.
10. Separar borradores de contenido publicado y cachear en capas (CDN) si el producto publica contenido.
