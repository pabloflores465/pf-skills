# Sistemas de Bases de Datos 2

Videos: 11. Nombre en las specs: Sistemas de Bases de Datos 2.

## 01 - Repaso de DB1 y álgebra relacional
*Spec:* `specs/Sistemas de Bases de Datos 2 - 01 - Repaso de DB1 y álgebra relacional.json` · Fuente: diapositivas de clase

### Repaso de DB1 y ==álgebra relacional==
*Los operadores detrás del SQL · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: repaso de bases de datos uno y álgebra relacional. Veremos los operadores que están detrás de cada consulta S Q L. Después, tres preguntas tipo examen y un caso aplicado.

### Repaso rápido de DB1
- **DBMS:** software que administra la base de datos y protege la integridad
- **Llaves:** primaria, foránea y única garantizan identidad y relaciones
- **Transacciones:** propiedades ACID: atomicidad, consistencia, aislamiento, durabilidad
- **Normalización:** quitar redundancia · **Índices:** acelerar búsquedas
- **Trigger, procedimiento y función:** lógica guardada dentro de la base
*Estas ideas son la base de todo DB2.*
> Narración: Primero, un repaso de lo visto en bases de datos uno. El D B M S es el software que administra la base y protege la integridad. Las llaves, primaria, foránea y única, dan identidad y relaciones. Las transacciones cumplen las propiedades A C I D. La normalización quita redundancia, los índices aceleran las búsquedas, y los triggers, procedimientos y funciones guardan lógica dentro de la base. Todo esto es la base de DB2.

### ¿Qué es el álgebra relacional?
- Lenguaje **formal y procedimental** propuesto por Codd
- Cada operación recibe relaciones y devuelve **otra relación**
- Por eso las operaciones se pueden **encadenar** (cerradura)
- El SQL se traduce internamente a álgebra relacional
- El **optimizador** reescribe esa expresión para hacerla más barata
> Narración: El álgebra relacional es un lenguaje formal y procedimental propuesto por Codd. Cada operación recibe relaciones y devuelve otra relación, y por eso se pueden encadenar. Cuando escribes S Q L, el gestor lo traduce a álgebra relacional, y el optimizador reescribe esa expresión para que sea más barata de ejecutar.

### Operadores básicos y su SQL
| Operador | Símbolo | Qué hace | SQL |
|---|---|---|---|
| Selección | σ | Filtra filas | WHERE |
| Proyección | π | Elige columnas | SELECT DISTINCT |
| Renombre | ρ | Cambia nombres | AS |
| Unión | ∪ | Filas de A o de B | UNION |
| Diferencia | − | En A y no en B | EXCEPT |
| Producto cartesiano | × | Todas las combinaciones | CROSS JOIN |

*Nota:* Son seis los **básicos**: con ellos se derivan todos los demás.
> Narración: Los operadores básicos son seis. La selección, sigma, filtra filas, como where. La proyección, pi, elige columnas, y elimina duplicados. El renombre, rho, equivale a as. La unión junta filas de A o de B, y la diferencia deja las de A que no están en B. El producto cartesiano genera todas las combinaciones. Con estos seis se pueden derivar todos los demás.

### Operadores derivados
| Operador | Qué hace | SQL equivalente |
|---|---|---|
| Intersección ∩ | Filas en ambas relaciones | INTERSECT |
| Join natural ⋈ | Une por atributos del mismo nombre | JOIN ... ON |
| Theta-join | Selección sobre un producto cartesiano | JOIN ... ON cond |
| Semijoin ⋉ / Antijoin ▷ | Filas de A con o sin pareja en B | EXISTS / NOT EXISTS |
| División ÷ | Los que se relacionan con TODOS | Doble NOT EXISTS |
> Narración: Los derivados se construyen con los básicos. La intersección, filas en ambas. El join natural une por atributos con el mismo nombre. El theta join es una selección sobre un producto cartesiano. El semijoin y el antijoin devuelven filas de A que sí, o que no, tienen pareja en B, y equivalen a exists y not exists. Y la división responde preguntas de todos: por ejemplo, alumnos que llevan todas las materias de una carrera.

### Del SQL al álgebra
```
-- SQL
SELECT nombre_alumno, nombre_apoderado
FROM Alumno a JOIN Apoderado p
  ON a.id_apod = p.id
WHERE a.grado = 5;

-- Álgebra relacional
π nombre_alumno, nombre_apoderado (
  σ grado=5 ( Alumno ⋈ id_apod=id Apoderado )
)
```
*Nota:* Un JOIN es una **selección sobre un producto cartesiano**; el SELECT es la proyección.
> Narración: Veamos el ejemplo de clase: alumnos con sus apoderados. En S Q L, un join con una condición y un where. En álgebra, es una proyección de nombres, sobre una selección de grado cinco, sobre el join de alumno con apoderado. Recuerda: un join es una selección sobre un producto cartesiano.

### Cómo optimiza el álgebra
**Reglas del optimizador**
- Empujar la selección antes del join
- Proyectar temprano: menos columnas
- Join conmutativo y asociativo: elige el mejor orden
- Selecciones en cascada se pueden separar
**Por qué importa**
*El resultado es el mismo: solo cambia el costo.*
> Narración: El optimizador usa propiedades algebraicas. Empuja la selección antes del join, proyecta temprano para llevar menos columnas, y aprovecha que el join es conmutativo y asociativo para elegir el orden más barato. La idea clave: filtrar antes de unir. Un join sobre un millón de filas es caro, pero si primero filtras a quinientas, trabaja con muy poco. El resultado es el mismo, solo cambia el costo.

### Quiz: Se necesitan los alumnos inscritos en TODOS los cursos de la carrera. ¿Qué operador usarías?
- a) Unión
- b) Intersección
- c) División
- d) Producto cartesiano
**Correcta: c** — La división responde preguntas de TODOS; en SQL es doble NOT EXISTS.

### Quiz: ¿Qué expresión equivale a SELECT nombre FROM Empleado WHERE sueldo > 5000?
- a) π nombre ( σ sueldo>5000 ( Empleado ) )
- b) σ nombre ( π sueldo>5000 ( Empleado ) )
- c) π sueldo>5000 ( Empleado ) ∪ nombre
- d) ρ nombre ( Empleado × sueldo )
**Correcta: a** — Primero σ filtra filas (WHERE) y luego π elige columnas (SELECT).

### Quiz: ¿Cuál optimización produce el mismo resultado pero es más eficiente?
- a) Ejecutar el producto cartesiano completo y filtrar al final
- b) Filtrar con σ cada relación antes de hacer el join
- c) Proyectar todas las columnas antes de filtrar
- d) Quitar la condición del join
**Correcta: b** — Empujar la selección antes del join reduce las filas que se unen.

### Caso práctico
**Enunciado:** Un colegio en Guatemala tiene Alumno(id, nombre, grado, id_apod), Apoderado(id, nombre, tel) y Curso. Le piden los **nombres de alumnos de 5.º grado con el teléfono de su apoderado**, y los alumnos **sin apoderado registrado**. ==¿Cómo lo expresa en álgebra?==
**Solución:**
- Filtrar primero: `σ grado=5 (Alumno)` reduce las filas
- Join con apoderado: `⋈ id_apod = id` y luego `π nombre, tel`
- Sin apoderado: **antijoin** `Alumno ▷ Apoderado` (en SQL, NOT EXISTS)
- El optimizador reordena: selección antes del join, proyección temprano

### Resumen para el examen
- Álgebra relacional: operaciones **cerradas**; el SQL se traduce a ella
- Básicos: **σ, π, ρ, ∪, −, ×**; el resto son derivados
- **Join** = selección sobre producto cartesiano; **÷** = preguntas de TODOS
- Optimizar: **filtrar antes de unir** y proyectar temprano
- Join conmutativo y asociativo: el optimizador elige el orden
> Narración: Para llevar al examen: el álgebra relacional tiene operaciones cerradas, y el S Q L se traduce a ella. Los básicos son sigma, pi, rho, unión, diferencia y producto. El join es una selección sobre un producto cartesiano, y la división responde preguntas de todos. Optimizar es filtrar antes de unir y proyectar temprano. ¡Éxito en tu privado!

## 02 - Redo log y logs de la base de datos
*Spec:* `specs/Sistemas de Bases de Datos 2 - 02 - Redo log y logs de la base de datos.json` · Fuente: diapositivas de clase

### ==Redo log== y logs de la base de datos
*Oracle: durabilidad, archivado y LogMiner · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: el redo log y los logs de la base de datos en Oracle. Veremos cómo garantizan la durabilidad, cómo se archivan y para qué sirve Log Miner. Después, tres preguntas y un caso aplicado.

### ¿Cómo funciona el redo log?
**Cambio → Redo log buffer → LGWR → Redo log files**
- **Cambio**: el usuario modifica datos
- **Redo log buffer**: memoria de la instancia
- **LGWR**: escribe al hacer COMMIT
- **Redo log files**: archivos en disco
*Primero al log (secuencial y rápido), después a los datafiles: **write-ahead logging**.*
> Narración: El redo log registra todos los cambios hechos a los datos, para poder rehacer lo confirmado si la instancia falla. Eso garantiza la D de A C I D, la durabilidad. El cambio va primero al redo log buffer, en memoria. Luego el proceso L G W R, el Log Writer, lo escribe en los redo log files al hacer commit. Se escribe primero al log, que es secuencial y rápido, y después a los datafiles. Esto se llama write ahead logging.

### Grupos, miembros y log switch
- Los archivos se usan de forma **circular**: al llenarse, hay log switch
- Mínimo **2 grupos**: uno se escribe mientras el otro se archiva o espera el checkpoint
- Un grupo tiene varios **miembros idénticos**, en discos distintos (multiplexación)
- Si falla un miembro, LGWR sigue con los demás
- Si ningún miembro del siguiente grupo sirve, la **instancia se detiene**
> Narración: Los redo log files se usan de forma circular. Cuando un grupo se llena, ocurre un log switch y se pasa al siguiente; al volver al primero, se sobrescribe. Se necesitan mínimo dos grupos, para que mientras uno se escribe, el otro pueda archivarse o esperar el checkpoint. Cada grupo tiene varios miembros idénticos, idealmente en discos distintos. Si falla uno, se sigue con los demás. Pero si todos los miembros del siguiente grupo no están disponibles, la instancia se detiene.

### Estados de un grupo de redo
| Estado | Significado |
|---|---|
| CURRENT | LGWR está escribiendo aquí |
| ACTIVE | Aún se necesita para recuperar la instancia |
| INACTIVE | Ya se puede reutilizar |
| UNUSED | Nunca se ha escrito |

*Nota:* El grupo pasa a INACTIVE cuando el checkpoint ya bajó a disco los bloques que protegía.
> Narración: Un grupo pasa por cuatro estados. Current: es donde L G W R escribe ahora. Active: aún se necesita para la recuperación de la instancia. Inactive: ya se puede reutilizar. Y unused: nunca se ha escrito. Un grupo queda inactivo cuando el checkpoint ya bajó a disco los bloques que protegía.

### ARCHIVELOG contra NOARCHIVELOG
**ARCHIVELOG**
- El proceso ARCn copia cada grupo lleno
- Recuperación a un punto en el tiempo
- Backups en caliente y standby
- Cuesta espacio y administración
**NOARCHIVELOG**
- El redo se sobrescribe sin copiarse
- Protege solo ante caída de la instancia
- No protege ante pérdida de disco
- Aceptable en pruebas, no en producción crítica
*Un banco o sistema crítico siempre va en ARCHIVELOG.*
> Narración: En modo archivelog, el proceso A R C n copia cada grupo lleno a un archived redo log antes de reutilizarlo. Permite recuperar a un punto en el tiempo, hacer backups en caliente y usar standby. El costo es espacio y administración. En noarchivelog, el redo se sobrescribe sin copiarse. Solo protege ante una caída de la instancia, no ante la pérdida de un disco. Un banco o un sistema crítico siempre usa archivelog.

### Redo contra Undo
**Redo**
- Durabilidad (la D de ACID)
- Recuperación hacia adelante
- Se aplica tras una falla
**Undo**
- Atomicidad: rollback
- Lecturas consistentes (MVCC)
- Guarda el valor anterior
*Otros logs: alert log, trace, listener, audit trail. En MySQL: binlog, error, general y slow query.*
> Narración: No confundas redo con undo. Redo rehace cambios confirmados: da durabilidad y recuperación hacia adelante. Undo deshace cambios no confirmados: da atomicidad con el rollback, y lecturas consistentes. Hay otros logs: el alert log, los trace files, el listener log y el audit trail. En MySQL están el binlog, el de errores, el general y el de consultas lentas.

### Log Miner: leer el redo con SQL
```
SELECT sql_redo, sql_undo
FROM v$logmnr_contents
WHERE table_name = 'CLIENTES';

-- Sin diccionario se ve así:
insert into "UNKNOWN"."OBJ# 45522"
  ("COL 1", "COL 2")
values (HEXTORAW('45465f4748'), ...);
```
*Nota:* Sirve para **auditoría**, deshacer un error lógico y replicación. Necesita un **diccionario** para traducir IDs a nombres.
> Narración: Log Miner es una utilidad para leer el redo y el archived log usando S Q L. Se consulta la vista v dólar logmnr contents, con las columnas sql redo y sql undo. Sirve para auditoría, para deshacer un error lógico y para replicación. Necesita un diccionario para traducir los identificadores a nombres; sin él, se ve como en la diapositiva: unknown, obj número, y valores en hexadecimal.

### Quiz: Un banco no puede perder ninguna transacción confirmada ni ante la falla de un disco. ¿Qué configuración elige?
- a) NOARCHIVELOG con un solo grupo
- b) NOARCHIVELOG con archivos grandes
- c) ARCHIVELOG con un solo miembro por grupo
- d) ARCHIVELOG con miembros multiplexados en discos distintos
**Correcta: d** — ARCHIVELOG permite recuperar a un punto en el tiempo; multiplexar protege contra la falla de un disco.

### Quiz: Un usuario ejecutó un DELETE equivocado y confirmó. ¿Qué herramienta ayuda a ver y revertir esos cambios?
- a) Log Miner leyendo el archived redo log
- b) El listener log
- c) El buffer pool
- d) Un grupo en estado UNUSED
**Correcta: a** — Log Miner muestra SQL_REDO y SQL_UNDO: con el SQL_UNDO se puede revertir el error lógico.

### Quiz: Se llenó el disco donde se archiva el redo y la base se congeló. ¿Qué pasó?
- a) Se corrompieron los datafiles
- b) Los usuarios perdieron sus permisos
- c) No se puede archivar el grupo lleno y LGWR no puede reutilizarlo
- d) El undo se borró automáticamente
**Correcta: c** — En ARCHIVELOG un grupo no se reutiliza hasta archivarse: por eso hay que monitorear el espacio.

### Caso práctico
**Enunciado:** Una cooperativa guatemalteca corre Oracle con **2 grupos de redo**, **1 miembro cada uno**, en **NOARCHIVELOG**. Un disco falla y pierden las transacciones de la última semana. ==¿Qué cambios propone?==
**Solución:**
- Pasar a **ARCHIVELOG**: ARCn copia cada grupo lleno
- **Multiplexar** el redo: 2 o más miembros por grupo, en discos distintos
- Backups periódicos + archived redo = recuperar a un punto en el tiempo
- **Monitorear** el espacio de archivado (OEM): si se llena, la base se congela
- Tamaño del redo equilibrado: ni muchos log switches ni recuperación lenta

### Resumen para el examen
- **Redo** = rehacer lo confirmado (durabilidad); **undo** = deshacer lo no confirmado
- Buffer → **LGWR** → redo files, al COMMIT (write-ahead)
- Mínimo **2 grupos**, circulares; miembros multiplexados en discos distintos
- **ARCHIVELOG**: punto en el tiempo y backups en caliente
- **Log Miner**: lee redo con SQL (SQL_REDO, SQL_UNDO)
> Narración: Para llevar al examen: redo rehace lo confirmado y da durabilidad, mientras undo deshace lo no confirmado. El cambio pasa del buffer a L G W R y a los redo files al hacer commit. Se necesitan mínimo dos grupos circulares, con miembros multiplexados en discos distintos. Archivelog permite recuperar a un punto en el tiempo, y Log Miner lee el redo con S Q L. ¡Éxito en tu privado!

## 03 - Páginas, bloques, extents, segmentos y ROWID
*Spec:* `specs/Sistemas de Bases de Datos 2 - 03 - Páginas, bloques, extents, segmentos y ROWID.json` · Fuente: diapositivas de clase

### Bloques, extents, segmentos y ==ROWID==
*Almacenamiento lógico en Oracle · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: páginas, bloques, extents, segmentos y rowid en Oracle. Veremos cómo se organiza el almacenamiento, cómo se reserva el espacio libre y cómo se ubica una fila. Después, tres preguntas y un caso aplicado.

### Jerarquía de almacenamiento lógico
**Tablespace → Segmento → Extent → Data block**
- **Tablespace**: contenedor lógico
- **Segmento**: todo un objeto
- **Extent**: bloques contiguos
- **Data block**: unidad mínima de E/S
*El tablespace se mapea a uno o más **datafiles** (físico). Bloque típico: **8 KB** en Oracle, **16 KB** en InnoDB.*
> Narración: De lo más grande a lo más pequeño: el tablespace es un contenedor lógico que se mapea a uno o más datafiles. Dentro hay segmentos: un segmento son todos los extents de un objeto, como una tabla, un índice o el undo. Un extent es un conjunto de bloques contiguos que se asigna de una vez. Y el data block, o página, es la unidad mínima de entrada y salida. En Oracle suele ser de ocho kilobytes, y en InnoDB, de dieciséis.

### ¿Por qué se lee por páginas?
- **Principio de localidad:** si consulto un dato, pronto pediré uno cercano
- Se lee la **página completa** y se deja en caché (buffer cache)
- Menos accesos a disco, más aciertos en memoria
- No confundir con la paginación web de "20 en 20"
*El tamaño de página es un compromiso con el hardware.*
> Narración: ¿Por qué se lee por páginas? Por el principio de localidad: si consulto un dato, es muy probable que pronto consulte uno cercano. Entonces se lee la página completa y se deja en caché. Así hay menos accesos a disco. Y no confundas esto con la paginación web, de veinte en veinte: aquí hablamos de cómo se parte el almacenamiento.

### Formato de un data block
| Parte | Contenido |
|---|---|
| Header | Dirección del bloque y tipo de segmento |
| Table directory | Qué tablas tienen filas en el bloque |
| Row directory | Dirección de cada fila (2 bytes por fila) |
| Free space | Espacio libre para inserts y updates |
| Row data | Las filas mismas |

*Nota:* Las tres primeras son el **overhead** (~84 a 107 bytes). El row directory **no se recupera** al borrar filas.
> Narración: Un bloque tiene un header con su dirección y tipo, un table directory que indica qué tablas tienen filas ahí, y un row directory con la dirección de cada fila, dos bytes por fila. Luego viene el espacio libre y los datos de las filas. Las tres primeras partes son el overhead. Y ojo, lo dicho en clase: el espacio del row directory no se recupera al borrar filas.

### PCTFREE contra PCTUSED
**PCTFREE (10)**
- % del bloque que se guarda libre
- Al llegar a 100 − PCTFREE, no acepta más INSERT
- Tabla que casi no cambia: PCTFREE bajo
- Filas que crecen: PCTFREE alto
**PCTUSED (40)**
- El bloque vuelve a aceptar INSERT
- Cuando su uso baja de este %
- Solo en administración manual (MSSM)
- ASSM usa bitmaps e ignora PCTUSED
*Ejemplo: PCTFREE 20 y PCTUSED 40 inserta hasta 80%, y reabre bajo 40%.*
> Narración: Pctfree es el porcentaje del bloque que se reserva para futuros updates; por defecto, diez. Al llegar a cien menos pctfree, el bloque deja de aceptar inserts. Si la tabla casi no se actualiza, pctfree bajo; si las filas crecen, alto. Pctused, por defecto cuarenta, indica cuándo el bloque vuelve a aceptar inserts: cuando su uso baja de ese porcentaje. Solo aplica con administración manual. Con A S S M, el modo automático y recomendado, se usan bitmaps y pctused se ignora. Ejemplo: con pctfree veinte y pctused cuarenta, se inserta hasta ochenta por ciento, y se reabre al bajar de cuarenta.

### Row migration contra row chaining
**Row migration**
**Row chaining**
*Reorganizar (MOVE, SHRINK SPACE) cambia los rowids e invalida índices.*
> Narración: Row migration: un update agranda la fila y ya no cabe, así que se mueve a otro bloque y deja un puntero. Eso cuesta más entrada y salida, y se reduce con un pctfree adecuado. Row chaining: la fila es más grande que un bloque entero, y se parte en varios bloques encadenados. Reorganizar con alter table move o shrink space compacta, pero cambia los rowids e invalida los índices, que hay que reconstruir.

### Anatomía del ROWID extendido
1. **OOOOOO · objeto** — número de objeto de datos (segmento)
2. **FFF · archivo** — datafile relativo
3. **BBBBBB · bloque** — bloque dentro del archivo
4. **RRR · fila** — posición en el row directory
> Narración: El rowid es la dirección física de una fila y el camino más rápido para llegar a ella. Los índices B tree de Oracle guardan el valor de la llave y su rowid. El formato extendido tiene dieciocho caracteres en base sesenta y cuatro. Seis caracteres para el objeto, tres para el archivo, seis para el bloque y tres para la fila dentro del bloque. Por ejemplo, A A A P e c, A A F, A A A A B S, A A A: objeto A A A P e c, archivo cinco, bloque ochenta y dos, fila cero.

### Cuándo el ROWID no sirve
- **IOT** (index-organized): las filas viven en el índice; usan rowid lógico (UROWID)
- Si la fila se mueve (MOVE, shrink, export/import) el rowid **cambia**
- **Nunca** uses el rowid como llave permanente en la aplicación
- **MySQL InnoDB:** no hay rowid físico; el índice clustered es la **PK**
- Sin PK, InnoDB crea un DB_ROW_ID oculto de 6 bytes
> Narración: El rowid no aplica siempre. En las tablas organizadas por índice, las filas viven en el índice y se mueven, así que usan un rowid lógico llamado U ROWID, basado en la llave primaria. Y cuando la fila se mueve, el rowid cambia: por eso nunca debe usarse como llave permanente en la aplicación. En MySQL InnoDB no hay rowid físico: la tabla está organizada por la llave primaria, y si no existe, InnoDB crea un identificador oculto de seis bytes.

### Quiz: Una tabla de empleados recibe muchos UPDATE que alargan las filas (comentarios, direcciones). ¿Qué ajuste reduce la row migration?
- a) Bajar PCTFREE a 0
- b) Subir PCTFREE para reservar más espacio
- c) Subir PCTUSED a 99
- d) Usar bloques más pequeños
**Correcta: b** — Un PCTFREE alto deja espacio para que las filas crezcan sin migrar a otro bloque.

### Quiz: Un programador guardó el ROWID de cada cliente como llave en otra aplicación. Tras un ALTER TABLE MOVE, ¿qué ocurre?
- a) Los rowids siguen válidos
- b) Solo cambian los de filas borradas
- c) Los rowids se duplican
- d) Los rowids cambian y las referencias quedan rotas
**Correcta: d** — MOVE reubica las filas: el ROWID cambia. Usa la PK como llave, no el ROWID.

### Quiz: En el ROWID extendido, ¿qué identifica la parte BBBBBB?
- a) El objeto de datos
- b) El datafile relativo
- c) El bloque dentro del archivo
- d) La fila dentro del bloque
**Correcta: c** — Orden: objeto (6), archivo (3), bloque (6), fila (3).

### Caso práctico
**Enunciado:** Un banco guatemalteco tiene una tabla **transacciones** con inserciones diarias y casi **ningún UPDATE**, y una tabla **clientes** cuyas filas crecen con frecuencia. Las consultas hacen muchas lecturas a disco. ==¿Qué parámetros de bloque recomienda?==
**Solución:**
- **transacciones:** PCTFREE bajo (p. ej. 5): más filas por bloque, menos E/S
- **clientes:** PCTFREE alto (p. ej. 25): evita row migration al crecer
- Usar **ASSM** (bitmaps): PCTUSED se ignora y se administra solo
- Más filas por bloque = más aciertos de **localidad** en el buffer cache
- Si hay MOVE o SHRINK: **reconstruir índices** porque cambian los rowids

### Resumen para el examen
- Tablespace → segmento → extent → **data block** (unidad mínima de E/S)
- Páginas por **localidad**: se lee el bloque completo y se cachea
- **PCTFREE** reserva para updates; **PCTUSED** reabre inserts; ASSM los automatiza
- **ROWID** = objeto + archivo + bloque + fila; cambia si la fila se mueve
- InnoDB: sin rowid físico, el índice clustered es la **PK**
> Narración: Para llevar al examen: tablespace, segmento, extent y data block, que es la unidad mínima de entrada y salida. Se lee por páginas por el principio de localidad. Pctfree reserva espacio para updates, pctused reabre los inserts, y A S S M los automatiza. El rowid es objeto, archivo, bloque y fila, y cambia si la fila se mueve. En InnoDB no hay rowid físico: el índice clustered es la llave primaria. ¡Éxito en tu privado!

## 04 - Almacenamiento físico y storage engines de MySQL (InnoDB)
*Spec:* `specs/Sistemas de Bases de Datos 2 - 04 - Almacenamiento físico y storage engines de MySQL (InnoDB).json` · Fuente: diapositivas de clase

### MySQL: ==storage engines== e InnoDB
*Capas, buffer pool, redo, doublewrite y motores · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: almacenamiento físico y motores de almacenamiento de My S Q L, con énfasis en InnoDB. Después, tres preguntas tipo examen y un caso aplicado.

### Arquitectura de capas de MySQL
**Cliente → Capa de servidor → Storage engine → Archivos**
- **Cliente**: conexión y consultas SQL
- **Capa de servidor**: parser, optimizador, caché, seguridad
- **Storage engine**: InnoDB, MyISAM, MEMORY…
- **Archivos**: datos en disco
*MySQL procesa el SQL; el **engine** resuelve el almacenamiento. Es **pluggable**: se elige por tabla.*
> Narración: Una tabla lógica, con filas y columnas, es independiente de cómo se guarda físicamente en archivos y páginas. My S Q L usa capas. La capa de servidor maneja conexiones, parser, optimizador, caché y seguridad. Debajo, un storage engine enchufable guarda y lee los datos. Así se separan los problemas: My S Q L procesa el S Q L, y el engine resuelve el almacenamiento. Y se puede elegir un engine distinto por tabla.

### InnoDB: el motor por defecto
- Por defecto desde MySQL **5.5**
- Transacciones **ACID**, bloqueo por fila y **MVCC**
- **Llaves foráneas** e integridad referencial
- Índice **clustered** por la llave primaria
- **Crash recovery** automático con redo log
*Los niveles de aislamiento y los locks los maneja InnoDB, no la capa de MySQL.*
> Narración: InnoDB es el motor por defecto desde la versión cinco punto cinco. Ofrece transacciones A C I D, bloqueo por fila, M V C C, llaves foráneas, un índice clustered por la llave primaria y recuperación automática ante fallas. Un detalle importante: los niveles de aislamiento y los locks los maneja InnoDB, no la capa de My S Q L.

### Componentes internos de InnoDB
| Componente | Qué hace |
|---|---|
| Buffer pool | Caché en memoria de páginas de datos e índices |
| Redo log | Registra cambios para recuperar (ib_logfile0 y 1) |
| Undo log | Valores anteriores: rollback y MVCC |
| Doublewrite buffer | Copia previa de la página para evitar páginas rotas |
| Integración con el SO | O_DIRECT, fsync, E/S asíncrona |
> Narración: El buffer pool es la caché en memoria de páginas de datos e índices; las páginas sucias se bajan a disco después, de forma automática. El redo log registra los cambios para recuperar, en dos archivos que rotan, igual que la idea de Oracle. El undo log guarda valores anteriores para rollback y M V C C. El doublewrite buffer es una copia previa de la página. E integra con el sistema operativo mediante o direct, fsync y entrada y salida asíncrona.

### ¿Por qué el doublewrite si ya hay redo?
**Problema**
**Solución**
*El redo no basta: necesita una página íntegra sobre la cual aplicar los cambios.*
> Narración: Una pregunta típica: si ya existe el redo, ¿para qué el doublewrite? Porque si el disco falla a mitad de escribir una página de dieciséis kilobytes, queda a medias, ni vieja ni nueva. InnoDB primero escribe la página en el área doublewrite, y al recuperar toma de ahí la copia íntegra. El redo no basta, porque necesita una página completa sobre la cual aplicar los cambios.

### Otros storage engines
| Engine | Característica | Uso |
|---|---|---|
| MyISAM | Sin transacciones ni FK; bloqueo por tabla | Legado, solo lectura |
| MEMORY | En RAM; volátil | Temporales, caché |
| CSV | Archivo .csv de texto plano | Intercambio de datos |
| ARCHIVE | Comprimido; solo INSERT y SELECT | Logs e históricos |
| BLACKHOLE | Descarta lo escrito (queda en binlog) | Relay de replicación |

*Nota:* **MariaDB** es un fork creado por Monty Widenius cuando Oracle compró Sun y MySQL.
> Narración: Otros motores. My I S A M: sin transacciones ni llaves foráneas, bloqueo por tabla, rápido en lectura; es legado. Memory: todo en R A M, volátil, para temporales y caché. C S V guarda datos en texto plano para intercambio. Archive comprime y solo permite insert y select, ideal para históricos. Y blackhole descarta lo que se escribe, aunque queda en el binlog, útil como relay de replicación. Maria D B es un fork de My S Q L, creado por Monty Widenius cuando Oracle compró Sun y My S Q L.

### Elegir el engine por tabla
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
*Nota:* El engine define **transaccionalidad, locks, durabilidad y rendimiento**: elíjalo según el uso.
> Narración: Así se elige el engine por tabla. Los pagos van en InnoDB, porque necesitan transacciones y durabilidad. Las sesiones temporales pueden ir en memory, porque son volátiles y rápidas. Show engines lista los motores disponibles. La conclusión: el motor define transaccionalidad, locks, durabilidad y rendimiento, y se elige según el uso.

### Quiz: Una app de pagos necesita transacciones, llaves foráneas y recuperación ante caídas. ¿Qué engine usa?
- a) InnoDB
- b) MyISAM
- c) MEMORY
- d) BLACKHOLE
**Correcta: a** — Solo InnoDB ofrece ACID, FK, bloqueo por fila y crash recovery entre estos.

### Quiz: Un corte de luz interrumpe a mitad la escritura de una página de 16 KB. ¿Qué mecanismo la repara?
- a) El binlog
- b) El slow query log
- c) El query cache
- d) El doublewrite buffer
**Correcta: d** — Se toma la copia íntegra del doublewrite; el redo se aplica sobre una página completa.

### Quiz: Se desea guardar bitácoras históricas, solo con INSERT y SELECT, ocupando el mínimo espacio. ¿Qué engine?
- a) CSV
- b) InnoDB con índices en todo
- c) ARCHIVE
- d) MEMORY
**Correcta: c** — ARCHIVE comprime y solo permite INSERT y SELECT: ideal para históricos.

### Caso práctico
**Enunciado:** Una tienda en línea usa **MyISAM** en todas las tablas. Tras una caída eléctrica, quedó un pedido sin sus líneas de detalle, y en temporada alta las consultas se bloquean entre sí. ==¿Qué corrige y cómo?==
**Solución:**
- Migrar pedidos y detalle a **InnoDB**: transacciones y rollback
- Bloqueo por **fila** (no por tabla) y MVCC: menos bloqueos entre consultas
- **Llaves foráneas** detalle → pedido para la integridad
- **Redo log + doublewrite**: recuperación ante caídas
- Dejar **MEMORY** para sesiones y **ARCHIVE** para históricos

### Resumen para el examen
- MySQL = capa de servidor + **storage engine** enchufable por tabla
- **InnoDB**: ACID, bloqueo por fila, MVCC, FK, clustered por PK
- Buffer pool · redo · undo · **doublewrite** (evita páginas rotas)
- MyISAM, MEMORY, CSV, ARCHIVE, BLACKHOLE: cada uno con su uso
- **MariaDB**: fork de MySQL por Monty Widenius
> Narración: Para llevar al examen: My S Q L tiene una capa de servidor y un motor de almacenamiento enchufable por tabla. InnoDB da A C I D, bloqueo por fila, M V C C, llaves foráneas y clustered por llave primaria. Sus piezas son buffer pool, redo, undo y doublewrite, que evita páginas rotas. Cada engine tiene su uso. Y Maria D B es un fork de My S Q L. ¡Éxito en tu privado!

## 05 - Tablas del sistema, diccionario de datos y DUAL
*Spec:* `specs/Sistemas de Bases de Datos 2 - 05 - Tablas del sistema, diccionario de datos y DUAL.json` · Fuente: diapositivas de clase

### Tablas del sistema y ==diccionario de datos==
*Metadata, vistas USER, ALL, DBA y V$, y la tabla DUAL · 3 preguntas y un caso*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: tablas del sistema, diccionario de datos y la tabla dual. Veremos qué guarda la metadata, cómo se consulta en Oracle y en My S Q L. Después, tres preguntas y un caso aplicado.

### ¿Qué es el diccionario de datos?
- Tablas y vistas con la **metadata**: datos sobre los datos
- Guarda tablas, columnas, índices, usuarios, privilegios y estadísticas
- Lo mantiene el DBMS cada vez que ejecutas **DDL**
- Para el usuario es de **solo lectura**: tocarlo a mano puede corromper la base
- Regla 4 de Codd: **catálogo en línea relacional**, consultable con el mismo SQL
> Narración: El diccionario de datos son las tablas y vistas con la metadata, es decir, datos sobre los datos: tablas, columnas, índices, usuarios, privilegios y estadísticas. Lo mantiene el D B M S cada vez que ejecutas D D L, y para el usuario es de solo lectura; modificarlo a mano puede corromper la base. Cumple la regla cuatro de Codd: un catálogo en línea, relacional, que se consulta con el mismo S Q L.

### ¿Para qué sirve la metadata?
1. **Optimizar** — las estadísticas guían el plan de ejecución
2. **Validar** — ¿existe la tabla o la columna?
3. **Proteger** — privilegios y seguridad
4. **Descubrir** — las herramientas leen la estructura
5. **Invalidar** — recompilar dependientes si cambia un objeto
> Narración: La metadata resuelve varias cosas. Optimizar: las estadísticas guían al optimizador para elegir el plan. Validar: comprobar si existe la tabla o la columna. Proteger: manejar privilegios y seguridad. Descubrir: las herramientas leen la estructura de la base. E invalidar: si cambia un objeto, se recompilan los dependientes.

### Prefijos de vistas en Oracle
| Prefijo | Qué muestra |
|---|---|
| USER_ | Objetos que yo poseo |
| ALL_ | Objetos a los que tengo acceso |
| DBA_ | Toda la base (requiere privilegios) |
| V$ | Vistas dinámicas: estado de la instancia en memoria |

*Nota:* Ejemplos: `USER_TABLES`, `ALL_TABLES`, `DBA_USERS`, `V$LOG`, `V$LOGFILE`, `V$SESSION`.
> Narración: En Oracle, los prefijos indican el alcance. User guion bajo: los objetos que yo poseo. All: los objetos a los que tengo acceso. D B A: toda la base, y requiere privilegios. Y las que empiezan con v dólar son vistas dinámicas de rendimiento: muestran el estado en memoria de la instancia, como sesiones, locks y el redo, con v dólar log y v dólar logfile.

### Tablas del sistema de TimesTen
| Tabla | Contenido |
|---|---|
| SYS.TABLES | Tablas; NUMTUPS = número de filas |
| SYS.COLUMNS | Columnas de cada tabla |
| SYS.VIEWS | Vistas definidas |
| SYS.COL_STATS | Estadísticas por columna: distintos, nulos, mín y máx |
| SYS.ALL_DEPENDENCIES | Qué objeto depende de cuál |

*Nota:* TimesTen es la base relacional **en memoria** de Oracle.
> Narración: En clase se vio TimesTen, la base relacional en memoria de Oracle. Sus tablas del sistema: sys tables, con el campo numtups, que es el número de filas; sys columns y sys views. Sys col stats guarda estadísticas por columna, como valores distintos, nulos, mínimo y máximo, que el optimizador usa. Y sys all dependencies dice qué objeto depende de cuál: una vista o procedimiento depende de una tabla, y el sistema lo usa para invalidar y recompilar.

### La tabla DUAL y consultas al catálogo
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
*Nota:* MySQL permite `SELECT NOW();` sin FROM; DUAL existe por compatibilidad. Otros esquemas: **performance_schema**, **mysql**, **sys**.
> Narración: Dual es una tabla de una fila y una columna, dummy igual a X, del usuario sys. Sirve en Oracle para evaluar expresiones o funciones que no necesitan una tabla, como select sysdate from dual. Para ver mis tablas, user tables. En My S Q L, el catálogo estándar es information schema. Además existen performance schema, mysql y sys. Y en My S Q L se puede hacer select now sin from; dual existe por compatibilidad.

### Quiz: Un DBA quiere listar TODAS las tablas de la base de datos Oracle, de cualquier usuario. ¿Qué vista consulta?
- a) USER_TABLES
- b) DBA_TABLES
- c) ALL_TABLES
- d) V$LOG
**Correcta: b** — DBA_ muestra toda la base (con privilegios); USER_ solo lo propio y ALL_ lo accesible.

### Quiz: Un desarrollador necesita ver qué sesiones están activas ahora mismo en la instancia. ¿Dónde mira?
- a) USER_TABLES
- b) DUAL
- c) La tabla de clientes
- d) V$SESSION
**Correcta: d** — Las vistas V$ son dinámicas: reflejan el estado en memoria de la instancia.

### Quiz: Se modifica una tabla y una vista que dependía de ella queda inválida. ¿Qué metadata permite al sistema detectarlo?
- a) COL_STATS
- b) DUAL
- c) ALL_DEPENDENCIES
- d) El binlog
**Correcta: c** — ALL_DEPENDENCIES registra qué objeto depende de cuál, para invalidar y recompilar.

### Caso práctico
**Enunciado:** Una empresa guatemalteca migra de Oracle a MySQL. Su script de auditoría usa `SELECT SYSDATE FROM dual` y consulta `USER_TABLES` y `DBA_USERS`. ==¿Cómo lo adapta y qué precauciones tiene?==
**Solución:**
- Fecha: `SELECT NOW();` sin FROM (DUAL funciona por compatibilidad)
- Tablas: `information_schema.tables` filtrando por **table_schema**
- Usuarios y privilegios: base **mysql** (usuarios) e information_schema
- Estado de la instancia (antes V$): **performance_schema** y **sys**
- Solo **leer** el catálogo; nunca modificarlo a mano

### Resumen para el examen
- Diccionario = **metadata** mantenida por el DBMS; solo lectura
- Codd regla 4: catálogo en línea consultable con **SQL**
- **USER_** lo mío · **ALL_** lo accesible · **DBA_** todo · **V$** dinámicas
- **DUAL**: 1 fila, 1 columna, para evaluar expresiones en Oracle
- MySQL: **information_schema**, performance_schema, mysql, sys
> Narración: Para llevar al examen: el diccionario es la metadata que mantiene el D B M S, de solo lectura, y cumple la regla cuatro de Codd. User es lo mío, all lo accesible, D B A todo, y v dólar las vistas dinámicas. Dual es una tabla de una fila para evaluar expresiones en Oracle. Y en My S Q L, el catálogo es information schema. ¡Éxito en tu privado!

## 06 - NoSQL: por qué, tipos, CAP-BASE y bases de documentos (+ autoestudio REST-SOAP-GraphQL-MEAN)
*Spec:* `specs/Sistemas de Bases de Datos 2 - 06 - NoSQL: por qué, tipos, CAP-BASE y bases de documentos (+ autoestudio REST-SOAP-GraphQL-MEAN).json` · Fuente: diapositivas de clase

### ==NoSQL==, CAP, BASE y bases de documentos
*Más REST, SOAP, GraphQL y MEAN · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: No S Q L, el teorema CAP, BASE, y las bases de datos de documentos. También repasamos REST, SOAP, GraphQL y el stack MEAN. Después, tres preguntas y un caso aplicado.

### ¿Por qué existe NoSQL?
- **Volumen** enorme de datos (big data) y **velocidad**
- **Variedad:** datos semi o no estructurados
- **Esquema flexible** que cambia sin migraciones pesadas
- **Escalabilidad horizontal:** muchos servidores baratos
- **Alta disponibilidad** global
*Tipos: documentos, llave-valor, columnares, jerárquicas, grafos, series de tiempo.*
> Narración: NoSQL nace de necesidades que el modelo relacional resuelve mal o caro: volumen enorme de datos, velocidad, variedad de datos semi estructurados, esquema flexible, escalabilidad horizontal con muchos servidores baratos, y alta disponibilidad global. Los tipos son: documentos, llave valor, columnares, jerárquicas, grafos y series de tiempo.

### ACID contra BASE y el teorema CAP
**ACID (relacional)**
- Atomicidad, Consistencia, Aislamiento, Durabilidad
- Escala vertical
- Esquema fijo, joins
**BASE (NoSQL)**
- Basically Available
- Soft state
- Eventual consistency
- Escala horizontal
***CAP:** ante una partición de red (P) se elige entre **Consistencia** y **Disponibilidad**.*
> Narración: Muchas bases NoSQL relajan ACID a favor de disponibilidad y escalabilidad. Su modelo se llama BASE: básicamente disponible, estado suave y consistencia eventual. El teorema CAP dice que, en un sistema distribuido, cuando ocurre una partición de red, hay que elegir entre consistencia y disponibilidad. Con matices: Mongo, por ejemplo, ya tiene transacciones.

### SQL contra NoSQL
| Aspecto | Relacional | NoSQL |
|---|---|---|
| Esquema | Fijo | Flexible |
| Escalado | Vertical | Horizontal |
| Relaciones | Joins | Datos embebidos o agregados |
| Consistencia | ACID | BASE (con matices) |
| Consultas ad hoc | Muy potentes | Más limitadas |

*Nota:* No hay una "mejor": **persistencia políglota** (Amazon usa varias a la vez) o sistemas **híbridos**.
> Narración: Comparando: el relacional tiene esquema fijo, escala en vertical, usa joins y garantiza A C I D, con consultas ad hoc muy potentes. NoSQL tiene esquema flexible, escala en horizontal, embebe datos, usa BASE con matices y tiene consultas más limitadas. Ninguna es la mejor en general. Amazon, por ejemplo, usa varias a la vez: eso se llama persistencia políglota. También hay sistemas híbridos.

### Documentos contra llave-valor
**Documentos**
- JSON, BSON, XML, YAML
- Consultas e índices por campo
- Un _id único por documento
- MongoDB, CouchDB
**Llave-valor**
- Solo se busca por llave
- Sin consultas sobre el valor
- Muy rápida y simple
- Redis, DynamoDB
*En documentos **no hay FK** con integridad impuesta por el motor: la referencia la mantiene la aplicación.*
> Narración: Una base de documentos guarda documentos completos y autodescriptivos, en J S O N, B S O N, X M L o Y A M L. La base entiende la estructura, así que se puede consultar e indexar por campos. Cada documento tiene un identificador único, pero no hay llaves foráneas con integridad impuesta por el motor: las referencias las mantiene la aplicación. En llave valor, en cambio, el valor es opaco: la base no sabe qué contiene, y solo se busca por la llave.

### Relacional contra documentos: comentarios
```
-- Relacional: tabla + joins recursivos
comentario(id, post_id, padre_id,
           usuario, texto)

// Documentos: un solo documento por post
{ _id: 1, titulo: "Hola",
  comentarios: [
    { usuario: "ana", texto: "Bien",
      respuestas: [ { usuario: "luis", texto: "Sí" } ] }
  ] }
```
*Nota:* Documentos: **una sola lectura**. Costo: duplicación y consultas entre colecciones más difíciles.
> Narración: El ejemplo de los comentarios. En relacional, se usa una tabla con llave al post y al comentario padre, y se leen con joins recursivos. En documentos, el post lleva un arreglo de comentarios anidados, con sus respuestas, y se obtiene todo en una sola lectura. El costo es la duplicación y que las consultas entre colecciones son más difíciles.

### Autoestudio: servicios web y MEAN
| Tema | Idea clave |
|---|---|
| REST | Estilo de arquitectura sin estado; verbos HTTP = CRUD; JSON |
| SOAP | Protocolo XML: Envelope, Header, Body; contrato WSDL |
| GraphQL | Un solo endpoint; el cliente pide solo los campos que necesita |
| MEAN | MongoDB + Express + Angular + Node.js: JSON de punta a punta |

*Nota:* REST: GET leer, POST crear, PUT reemplazar, PATCH modificar, DELETE borrar. SOAP encaja en banca y gobierno por seguridad y contratos formales.
> Narración: Del autoestudio. REST es un estilo de arquitectura, no un protocolo: sin estado, con verbos HTTP para el crud, y normalmente J S O N. SOAP es un protocolo basado en X M L, con envelope, header y body, y un contrato obligatorio llamado W S D L; se usa en banca y gobierno. GraphQL tiene un solo endpoint, y el cliente pide exactamente los campos que necesita, evitando traer de más o de menos. El stack MEAN es MongoDB, Express, Angular y Node punto J S: J S O N de punta a punta, con un solo lenguaje.

### Quiz: Un sistema global de carritos de compra debe seguir aceptando escrituras aunque haya una falla de red entre centros de datos. ¿Qué prioriza según CAP?
- a) Consistencia inmediata, aunque se detenga el servicio
- b) Disponibilidad, aceptando consistencia eventual
- c) Esquema fijo con joins
- d) Transacciones ACID en un único servidor
**Correcta: b** — Con partición de red, prioriza disponibilidad (BASE, consistencia eventual).

### Quiz: Una app guarda perfiles de usuario con campos distintos entre sí y necesita buscar por cualquier campo del perfil. ¿Qué tipo de BD conviene?
- a) Llave-valor pura, con el perfil como valor opaco
- b) Una tabla relacional con 200 columnas
- c) Una hoja de cálculo compartida
- d) De documentos, como MongoDB
**Correcta: d** — Esquema flexible + consultas e índices por campo = base de documentos.

### Quiz: Un banco integra sistemas con contratos formales, seguridad y transacciones entre empresas. ¿Qué estilo de servicio web encaja más?
- a) GraphQL con un endpoint
- b) REST sin contrato
- c) SOAP con WSDL
- d) Archivos CSV por correo
**Correcta: c** — SOAP aporta contrato WSDL, seguridad WS-* y transacciones: típico en banca y gobierno.

### Caso práctico
**Enunciado:** Una startup guatemalteca de e-commerce quiere guardar **catálogo** con atributos distintos por producto, **carritos** muy rápidos, y **facturación** con integridad estricta. ==¿Qué arquitectura propone?==
**Solución:**
- **Catálogo:** base de **documentos** (esquema flexible, índices por campo)
- **Carritos y sesiones:** **llave-valor** (respuesta rápida por llave)
- **Facturación:** base **relacional** (ACID, FK, SQL)
- Es **persistencia políglota** o sistema híbrido, como Amazon
- API con **REST** y JSON; el equipo puede usar el stack **MEAN**

### Resumen para el examen
- NoSQL: **volumen, velocidad, variedad**, escala horizontal, esquema flexible
- **CAP:** con partición se elige consistencia o disponibilidad · **BASE** vs ACID
- **Documentos:** la BD entiende el contenido; **llave-valor:** valor opaco
- Documentos: sin FK impuesta; la referencia la mantiene la aplicación
- **REST** (JSON) · **SOAP** (XML, WSDL) · **GraphQL** · **MEAN**
> Narración: Para llevar al examen: No S Q L nace por volumen, velocidad y variedad, con escala horizontal y esquema flexible. CAP obliga a elegir entre consistencia y disponibilidad, y BASE se opone a A C I D. En documentos la base entiende el contenido, y en llave valor el valor es opaco. REST usa J S O N, SOAP usa X M L con W S D L, GraphQL pide solo los campos necesarios, y MEAN es JavaScript de punta a punta. ¡Éxito en tu privado!

## 07 - MongoDB: CRUD, cursores, agregaciones, índices, atomicidad y transacciones
*Spec:* `specs/Sistemas de Bases de Datos 2 - 07 - MongoDB: CRUD, cursores, agregaciones, índices, atomicidad y transacciones.json` · Fuente: diapositivas de clase

### ==MongoDB==: CRUD, agregaciones y transacciones
*Documentos, índices y atomicidad · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: Mongo D B. Veremos su estructura, las operaciones crud, los cursores, el pipeline de agregación, los índices, y la atomicidad y las transacciones. Después, tres preguntas y un caso aplicado.

### Estructura de MongoDB
| Mongo | Equivale a | Detalle |
|---|---|---|
| Base de datos | Base de datos | Agrupa colecciones |
| Colección | Tabla | Sus documentos pueden tener campos distintos |
| Documento | Fila | BSON, máximo 16 MB |
| Campo | Columna | Tipos BSON: Date, ObjectId, NumberLong… |
| _id | Llave primaria | Obligatorio, único e inmutable |

*Nota:* Si no das `_id`, genera un **ObjectId** de 12 bytes. Es el índice por defecto.
> Narración: Mongo es una base de documentos orientada a disponibilidad con replica sets, escalabilidad con sharding, y flexibilidad de estructura. Una base agrupa colecciones; una colección es como una tabla, pero sus documentos pueden tener campos distintos. Un documento es como una fila, en formato B S O N, un J S O N binario con más tipos, y con un máximo de dieciséis megabytes. El campo _id es obligatorio, único e inmutable; si no lo das, se genera un ObjectId de doce bytes, y es el índice por defecto.

### CRUD: crear y leer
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
*Nota:* Segundo parámetro de `find` = **proyección**. Punto para subdocumentos; un valor sobre un arreglo busca **dentro** del arreglo.
> Narración: Para crear, insert one o insert many. Para leer, find: el primer parámetro es el filtro, y el segundo, la proyección. Aquí, estado A y cantidad menor a treinta, mostrando solo item. Con notación de punto se consulta dentro de subdocumentos, como size punto uom. Y si el campo es un arreglo, buscar un valor revisa dentro del arreglo.

### CRUD: actualizar y borrar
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
*Nota:* **$set** modifica campos; **replaceOne** sustituye TODO el documento (menos `_id`): los campos omitidos desaparecen.
> Narración: Para actualizar, update one y update many, con operadores como set e inc. Set modifica solo los campos indicados. Replace one, en cambio, sustituye el documento completo, excepto el _id, y los campos que no incluyas desaparecen. Para borrar, delete one y delete many.

### Operadores principales
| Tipo | Operadores |
|---|---|
| Comparación | $eq $ne $gt $gte $lt $lte $in $nin |
| Lógicos | $and $or $not $nor |
| Arreglos | $all $elemMatch $size |
| Actualización | $set $unset $inc $push $pull $addToSet |

*Nota:* `find()` devuelve un **cursor**, no los documentos: se itera con `forEach`, `hasNext`, `toArray`, y admite `sort`, `limit`, `skip`.
> Narración: Los operadores se agrupan así: de comparación, como gt, lt e in; lógicos, como and y or; de arreglos, como all, elem match y size; y de actualización, como set, unset, inc, push y pull. Importante: find devuelve un cursor, no los documentos. Se itera con for each, o con to array, y admite sort, limit y skip. Los resultados llegan por lotes y el cursor expira por inactividad, unos diez minutos.

### Pipeline de agregación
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
*Nota:* $match ≈ WHERE · $group ≈ GROUP BY · $project ≈ SELECT · $lookup ≈ LEFT JOIN · $unwind desarma arreglos.
> Narración: El aggregation pipeline encadena etapas. Match equivale a where, group a group by con sum o avg, sort ordena, project es el select, y limit recorta. Lookup equivale a un left join entre colecciones, y unwind desarma arreglos. Este ejemplo suma el monto por cliente y muestra los cinco mayores. Los índices se crean con create index: uno ascendente, menos uno descendente. Hay simples, compuestos, multikey sobre arreglos, de texto, geoespaciales, hashed para sharding, y T T L, que expiran documentos.

### Atomicidad y transacciones
**Por defecto**
- Incluye subdocumentos y arreglos
- Por eso se recomienda **embeber** lo que cambia junto
- Rápido, sin coordinación
**Multi-documento**
- Desde 4.0 (replica sets) y 4.2 (sharded)
- startTransaction, commit, abort
- Cuestan rendimiento y coordinación
*Sin joins complejos: lecturas rápidas, pero relaciones complejas difíciles ($lookup limitado, duplicación).*
> Narración: Por defecto, Mongo es atómico a nivel de un solo documento, incluidos sus subdocumentos y arreglos. Por eso se recomienda embeber lo que debe cambiar junto. Desde la versión cuatro punto cero en replica sets, y cuatro punto dos en sharded, existen transacciones multi documento, con start transaction, commit y abort. No son el default por su costo de rendimiento y coordinación distribuida. Y como ventaja y desventaja a la vez: no hay joins complejos, así que las lecturas son rápidas, pero las relaciones complejas se dificultan.

### Quiz: Se ejecuta replaceOne({item:"paper"}, {qty: 5}) sobre un documento con item, qty, status y tags. ¿Qué queda?
- a) Solo qty = 5 y el _id
- b) item, status y tags intactos y qty = 5
- c) Error: falta el operador $set
- d) El documento se borra
**Correcta: a** — replaceOne sustituye todo el documento (menos _id); los campos omitidos desaparecen.

### Quiz: Se necesita el total de ventas por cliente solo de pedidos activos, de mayor a menor. ¿Qué pipeline usa?
- a) $sort, $match, $group
- b) $group, $limit, $unwind
- c) $lookup, $project, $set
- d) $match, $group, $sort
**Correcta: d** — Primero filtrar ($match), luego agrupar con $sum ($group) y ordenar ($sort).

### Quiz: Una transferencia debe restar saldo en una cuenta y sumarlo en otra, en documentos distintos, todo o nada. ¿Qué hace?
- a) Dos updateOne seguidos, sin más
- b) Una transacción multi-documento con commit y abort
- c) Crear un índice TTL
- d) Usar replaceOne en ambas cuentas
**Correcta: b** — Dos documentos exigen transacción multi-documento (o rediseñar para embeber ambos).

### Caso práctico
**Enunciado:** Una app de pedidos en Mongo guarda los pedidos con sus líneas embebidas. Gerencia pide **total vendido por departamento (solo pedidos entregados)**, el **top 5**, y que las **sesiones de usuario expiren a la hora**. ==¿Cómo lo resuelve?==
**Solución:**
- `$match` con `status: "entregado"`
- `$unwind` de las **líneas** y `$group` por departamento con `$sum`
- `$sort` descendente y `$limit: 5`
- Índice **TTL** con `expireAfterSeconds: 3600` en las sesiones
- Índice compuesto en `status` y departamento para acelerar el `$match`

### Resumen para el examen
- BD → colección → documento (**BSON**, 16 MB) → campo; `_id` único
- **$set** modifica; **replaceOne** sustituye todo el documento
- `find()` devuelve un **cursor**; el pipeline: match, group, sort, project, lookup
- Índices: simple, compuesto, multikey, texto, geo, hashed, **TTL**
- Atómico por **documento**; transacciones multi-documento desde 4.0
> Narración: Para llevar al examen: base de datos, colección, documento B S O N de hasta dieciséis megabytes, y _id único. Set modifica, replace one sustituye todo. Find devuelve un cursor, y el pipeline encadena match, group, sort, project y lookup. Hay índices simples, compuestos, multikey, texto, geo, hashed y T T L. Y la atomicidad es por documento, con transacciones multi documento desde la versión cuatro. ¡Éxito en tu privado!

## 08 - Modelado de documentos: embebido vs referenciado y estructuras de árbol
*Spec:* `specs/Sistemas de Bases de Datos 2 - 08 - Modelado de documentos: embebido vs referenciado y estructuras de árbol.json` · Fuente: diapositivas de clase

### Modelado de documentos: ==embebido== o ==referenciado==
*Y cinco modelos de árbol · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: modelado de documentos. Veremos cuándo embeber y cuándo referenciar, y los cinco modelos de árbol de Mongo D B. Después, tres preguntas y un caso aplicado.

### Dos formas de vincular información
**Embebido**
- Subdocumentos o arreglos dentro del documento
- Una sola consulta: rápida
- Escritura atómica (un documento)
- Duplica datos compartidos
**Referenciado**
- Se guarda el _id de otro documento
- Varias consultas o $lookup
- Varias escrituras: transacción para atomicidad
- No duplica
*Decisión: **duplicidad contra velocidad**, según los patrones de acceso, no según el diagrama E-R.*
> Narración: Hay dos formas de vincular información. Embebido: subdocumentos o arreglos dentro del documento. Se lee con una sola consulta, la escritura es atómica porque es un solo documento, pero duplica los datos compartidos. Referenciado: se guarda el identificador de otro documento. Requiere varias consultas o lookup, varias escrituras que necesitan una transacción para ser atómicas, pero no duplica. La decisión es duplicidad contra velocidad, y se toma según cómo la aplicación consulta, no según el diagrama entidad relación.

### ¿Cuál elijo?
| Situación | Modelo |
|---|---|
| 1 a 1, o 1 a pocos | Embebido |
| Datos que se leen siempre juntos | Embebido |
| Relación "contiene" | Embebido |
| 1 a muchos grande o N a M | Referenciado |
| Datos compartidos o que cambian mucho | Referenciado |
| Documento que crecería sin límite (16 MB) | Referenciado |
> Narración: Embebe cuando la relación es uno a uno o uno a pocos, cuando los datos se leen siempre juntos, o cuando es una relación de contiene. Referencia cuando es uno a muchos grande o muchos a muchos, cuando los datos son compartidos o cambian mucho, o cuando el documento crecería sin límite, recordando que el máximo es dieciséis megabytes.

### Ejemplo: alumnos de la universidad
```
// Embebido: el carnet y la dirección van dentro
{ _id: 1, nombre: "Ana",
  direccion: { zona: 10, ciudad: "Guatemala" },
  telefonos: ["5555-1111", "5555-2222"] }

// Referenciado: el alumno apunta a sus cursos
{ _id: 1, nombre: "Ana", cursos: [101, 102, 103] }
{ _id: 101, nombre: "Bases de Datos 2" }
```
*Nota:* Dirección y teléfonos: **1 a pocos**, se leen con el alumno. Cursos: **compartidos** por muchos alumnos.
> Narración: Un ejemplo con alumnos. La dirección y los teléfonos se embeben: son uno a pocos y se leen junto con el alumno. Los cursos se referencian: son compartidos por muchos alumnos, y si cambia el nombre de un curso, se cambia en un solo lugar.

### Cinco modelos de árbol
| Modelo | Ejemplo | Ideal para |
|---|---|---|
| Referencia al padre | parent: "Databases" | Mover nodos fácil |
| Referencia a los hijos | children: ["MongoDB"] | Obtener hijos |
| Arreglo de ancestros | ancestors: ["Books", ...] | Ancestros y descendientes rápido |
| Path materializado | path: ",Books,Databases," | Búsqueda por prefijo (regex) |
| Nested sets | left y right | Subárbol rápido; árbol estático |
> Narración: Para árboles, Mongo documenta cinco modelos. Referencia al padre: es fácil mover nodos, pero buscar un subárbol requiere recursión. Referencia a los hijos: fácil obtener los hijos, bueno si el subárbol casi no cambia. Arreglo de ancestros: encontrar ancestros y descendientes es muy rápido, con un índice en ancestors. Path materializado: se guarda la ruta como texto y se busca con una expresión regular de prefijo. Nested sets, con valores izquierdo y derecho: el subárbol sale rapidísimo con un rango, pero modificar es muy caro porque hay que renumerar, así que sirve para árboles estáticos.

### Buenas prácticas
- Modela según **cómo consulta** la aplicación (patrones de acceso)
- Embebe lo que debe **cambiar junto** (atomicidad por documento)
- Referencia lo que crece sin límite o se comparte
- Puedes hacer modelos **a la medida** de la aplicación
- **Documenta** el modelo: colecciones, campos y por qué embebido o referencia
*La práctica más importante: dejar el modelo documentado para la siguiente persona.*
> Narración: Buenas prácticas: modela según cómo consulta la aplicación. Embebe lo que debe cambiar junto, por la atomicidad por documento. Referencia lo que crece sin límite o se comparte. Y puedes crear modelos a la medida. Y la práctica más importante: documentar el modelo, las colecciones, los campos y por qué se eligió embebido o referencia, para la siguiente persona.

### Quiz: Un blog guarda posts y miles de comentarios por post, que crecen sin parar. ¿Qué modelo conviene para los comentarios?
- a) Embebidos todos en el post
- b) Referenciados: documentos aparte con el _id del post
- c) Una sola colección sin _id
- d) Un campo de texto gigante
**Correcta: b** — Crecimiento sin límite: referenciar evita pasar los 16 MB y el documento enorme.

### Quiz: Un pedido siempre se lee junto con sus 3 o 4 líneas de detalle, y debe guardarse todo o nada. ¿Qué modelo usa?
- a) Referenciado con transacción
- b) Una colección por campo
- c) Nested sets
- d) Embebido: líneas como arreglo dentro del pedido
**Correcta: d** — 1 a pocos, se leen juntos y la escritura es atómica en un solo documento.

### Quiz: Un catálogo de categorías casi no cambia y se necesita obtener muy rápido todos los ancestros de una categoría. ¿Qué modelo?
- a) Referencia al padre con recursión
- b) Referencia a los hijos
- c) Arreglo de ancestros con índice
- d) Embebido total
**Correcta: c** — El arreglo de ancestros, indexado, encuentra ancestros y descendientes muy rápido.

### Caso práctico
**Enunciado:** Una universidad modela **Alumno**, **Curso** y **Facultad**. Cada alumno tiene dirección y 2 teléfonos; cursa unos 6 cursos compartidos por cientos de alumnos; las facultades forman un árbol de carreras. ==¿Cómo modela?==
**Solución:**
- **Dirección y teléfonos:** embebidos en el alumno (1 a pocos)
- **Cursos:** colección aparte; el alumno guarda un arreglo de `_id` (referenciado)
- **Facultades:** modelo de árbol con **arreglo de ancestros** o path materializado
- Índice en `ancestors` y consultas rápidas por rama
- **Documentar** el modelo y por qué cada decisión

### Resumen para el examen
- **Embebido:** una lectura, atómico, duplica · **Referenciado:** no duplica, más consultas
- Embebe **1 a pocos** y lo que se lee junto; referencia **N a M**, compartido o ilimitado
- Se modela por **patrones de acceso**, no por el diagrama E-R
- Árbol: padre, hijos, **ancestros**, path materializado, nested sets
- **Documenta** el modelo
> Narración: Para llevar al examen: embebido da una lectura y atomicidad pero duplica, referenciado no duplica pero requiere más consultas. Embebe uno a pocos y lo que se lee junto, y referencia muchos a muchos, lo compartido y lo ilimitado. Se modela por patrones de acceso. Los árboles pueden usar padre, hijos, ancestros, path materializado o nested sets. Y siempre documenta el modelo. ¡Éxito en tu privado!

## 09 - Bases de datos jerárquicas, JCR y Adobe Experience Manager (AEM)
*Spec:* `specs/Sistemas de Bases de Datos 2 - 09 - Bases de datos jerárquicas, JCR y Adobe Experience Manager (AEM).json` · Fuente: diapositivas de clase

### Bases ==jerárquicas==, JCR y AEM
*Árboles de contenido y Adobe Experience Manager · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Tema: bases de datos jerárquicas, J C R y Adobe Experience Manager, o A E M. Después, tres preguntas tipo examen y un caso aplicado.

### El modelo jerárquico
- Datos con estructura natural de **árbol**: sitios web, organigramas, archivos
- Nodos con propiedades y más nodos hijos: relación **1 a N**
- Cada hijo tiene **un solo padre**; se accede por un **path** desde la raíz
- Historia: **IBM IMS** (años 60, programa Apollo), antes del relacional
- Productos: registro de Windows, **JCR** (Jahia, Jackrabbit, AEM), LDAP, XML
> Narración: Una base jerárquica sirve para datos con estructura natural de árbol: sitios web, organigramas, sistemas de archivos y configuraciones. Son nodos con propiedades y más nodos hijos, con relación uno a muchos. Cada hijo tiene un solo padre, y se accede navegando por un path desde la raíz. Su historia empieza con I B M I M S, en los años sesenta, para el programa Apollo: el primer modelo comercial, antes del relacional. Hoy están el registro de Windows, los repositorios J C R, como Jahia, Jackrabbit y A E M, además de L D A P y X M L.

### Ventajas y desventajas
**Ventajas**
- Muy rápida con datos en árbol
- Navegación intuitiva: el **path** dice dónde está el dato
- Integridad dada por la jerarquía
- URL = path = contenido: buenas para SEO
**Desventajas**
- Relaciones N a M o entre ramas: difíciles
- Suele requerir mucha memoria
- Cargas altas: clusterización y replicación
- Consultas fuera de la jerarquía: costosas
*La integridad: un hijo no existe sin su padre; **borrar un padre borra su subárbol**.*
> Narración: Ventajas: muy rápida con datos en árbol, navegación intuitiva porque el path dice dónde está el dato, e integridad dada por la jerarquía: un hijo no existe sin padre, y borrar un padre borra su subárbol. Además, la U R L es el path, lo que da direcciones legibles y buenas para S E O. Desventajas: las relaciones muchos a muchos o entre ramas son difíciles, suele requerir mucha memoria, necesita clusterización y replicación para cargas altas, y las consultas fuera de la jerarquía son costosas.

### JCR: conceptos clave
| Concepto | Qué es |
|---|---|
| JCR | Java Content Repository: estándar de repositorio (JSR-170, JSR-283) |
| Consultas | JCR-SQL2 y XPath |
| Tipos de propiedad | String, Long, Date, Binary, Boolean, Reference, Path |
| Indexamiento | Lucene, Solr, Elasticsearch |
| Observation | Listeners: equivalen a los "triggers" |
> Narración: J C R es el Java Content Repository, un estándar de repositorio de contenido: J S R ciento setenta es la versión uno, y J S R doscientos ochenta y tres, la dos. Se consulta con J C R S Q L dos o con XPath, y soporta tipos como string, long, date, binary, boolean, reference y path. Para indexar se usa Lucene, Solr o Elasticsearch. Y lo equivalente a los triggers es observation: listeners que reaccionan a eventos sobre nodos, como agregar, cambiar o borrar.

### Reglas de modelado de David (JCR)
1. **Data first, structure later** — empezar con nodos sin tipo estricto
2. **Drive the hierarchy** — diseñar el árbol a propósito
3. **Beware of same name siblings** — hermanos con el mismo nombre
4. **References considered harmful** — mejor usar paths
5. **IDs are evil** — el path es el identificador natural
> Narración: Algunas reglas de modelado de David Nuescheler para J C R. Data first, structure later: empieza con nodos sin tipo estricto. Drive the hierarchy: diseña el árbol a propósito, porque es la A P I de la aplicación y afecta acceso y permisos. Cuidado con los hermanos con el mismo nombre. Las referencias se consideran dañinas: mejor usar paths. Y los identificadores son malos: el path es el identificador natural. Hay otras, como usar nt file para archivos.

### Pila de AEM (Adobe Experience Manager)
**Apache Felix → Apache Sling → Jackrabbit Oak → TarMK o MongoMK**
- **Apache Felix**: contenedor OSGi: bundles
- **Apache Sling**: URL → recurso → script
- **Jackrabbit Oak**: implementa el JCR (CRX)
- **TarMK o MongoMK**: almacenamiento físico
*Todo es **contenido en el árbol**: /content, /apps, /libs, /conf, /content/dam.*
> Narración: AEM es un CMS empresarial donde todo es contenido en el árbol: código, imágenes, textos y configuraciones, en rutas como content, apps, libs, conf y content dam. Su pila open source: Apache Felix, un contenedor O S G i de módulos; Apache Sling, que mapea la U R L a un recurso del repositorio y a un script que lo renderiza; y Jackrabbit Oak, que implementa el J C R. C R X es el repositorio comercial de Adobe. Oak guarda en TarMK, archivos tar, o en MongoMK, sobre Mongo D B: mismo árbol lógico, distinto almacenamiento físico.

### Author, Publish y niveles de caché
**Author → Replicación → Publish**
- **Author**: edición, en intranet
- **Replicación**: se activa el contenido
- **Publish**: sirve al público
*Caché: **navegador → aplicación → Dispatcher (web server) → CDN**. Otros CMS: Magnolia, Jahia, Bloomreach.*
> Narración: AEM separa edición de publicación. En Author se edita, normalmente en intranet. Al activar el contenido, se replica a Publish, que sirve al público. Para rendimiento hay varios niveles de caché: el navegador, la aplicación, el web server, que en AEM es el Dispatcher, y la C D N. También se usan balanceadores de carga y clusterización.

### Quiz: Un portal institucional organiza páginas como secciones y subsecciones, y quiere URLs legibles que reflejen la estructura. ¿Qué modelo le conviene?
- a) Jerárquico: el path es la URL
- b) Llave-valor sin estructura
- c) Columnar
- d) Una tabla relacional plana
**Correcta: a** — Contenido en árbol: URL = path = nodo; legible y bueno para SEO.

### Quiz: En el árbol de contenido se elimina el nodo de una sección. ¿Qué pasa con sus páginas hijas?
- a) Quedan huérfanas
- b) Se mueven a la raíz
- c) Se eliminan con el subárbol
- d) Se convierten en referencias
**Correcta: c** — Integridad jerárquica: un hijo no existe sin padre; borrar el padre borra el subárbol.

### Quiz: En AEM, ¿qué componente traduce la URL solicitada a un recurso del repositorio y al script que lo renderiza?
- a) Apache Felix
- b) Dispatcher
- c) Jackrabbit Oak
- d) Apache Sling
**Correcta: d** — Sling mapea URL → recurso → script (REST sobre contenido).

### Caso práctico
**Enunciado:** Un banco guatemalteco usa AEM para su sitio web. Editores trabajan en intranet y el público lo visita desde todo el país; en campañas el sitio se **satura** y los editores no quieren que el público vea borradores. ==¿Qué arquitectura propone?==
**Solución:**
- Separar **Author** (intranet, edición) de **Publish** (público)
- Activar el contenido: se **replica** de Author a Publish
- Varias instancias Publish con **balanceador de carga** y clúster
- Cachés en capas: **Dispatcher** y **CDN**
- Índices (Lucene o Solr) para las propiedades más consultadas

### Resumen para el examen
- Jerárquica: **árbol** de nodos, 1 a N, acceso por **path**; IBM IMS fue la primera
- Fuerte en datos en árbol y URLs; débil en **N a M** y consultas fuera de la jerarquía
- **JCR**: JCR-SQL2/XPath, Observation (triggers), índices con Lucene/Solr
- AEM: **Felix** (OSGi) · **Sling** (URL → recurso) · **Oak** (JCR; TarMK o MongoMK)
- **Author → Publish**; caché: navegador, app, Dispatcher, CDN
> Narración: Para llevar al examen: la base jerárquica es un árbol de nodos, uno a muchos, con acceso por path, y I B M I M S fue la primera. Es fuerte en datos en árbol y U R L, y débil en relaciones muchos a muchos. J C R se consulta con S Q L dos o XPath, y observation hace de trigger. AEM usa Felix, Sling y Oak, con Author y Publish, y cachés en capas. ¡Éxito en tu privado!

## 10 - Columnares y desnormalización
*Spec:* `specs/Sistemas de Bases de Datos 2 - 10 - Columnares y desnormalización.json` · Fuente: diapositivas de clase

### Bases de datos ==columnares== y desnormalización
*Clases DB2-14 y DB2-15 · explicación, 3 preguntas y un caso aplicado*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Hoy: bases de datos columnares y desnormalización. Primero la idea, luego tres preguntas tipo examen y al final un caso aplicado.

### ¿Qué necesidad resuelve?
**Relacional por fila · OLTP**
**Columnar · OLAP**
*Aplicaciones: big data · inteligencia de negocios (BI) · ETL · cubos*
> Narración: ¿Qué necesidad resuelve una base columnar? El ejemplo de clase: ¿cuántos panes compró Gio? Esa pregunta es sobre un individuo, y una base relacional por fila la responde muy bien. Pero si la pregunta es ¿cuántos panes se vendieron en el mes?, ya no importa de quién es el dato, sino el dato en sí, sumado sobre millones de filas. Por eso las columnares se usan en big data, inteligencia de negocios, procesos E T L y cubos.

### Misma tabla, dos formas de guardarla
```
Por fila (relacional):
001:10,Smith,Joe,40000; 002:12,Jones,Mary,50000;
003:11,Johnson,Cathy,44000; 004:22,Jones,Bob,55000;

Por columna (columnar):
EmpId:     10:001, 12:002, 11:003, 22:004
Lastname:  Smith:001, Jones:002, Johnson:003, Jones:004
Firstname: Joe:001, Mary:002, Cathy:003, Bob:004
Salary:    40000:001, 50000:002, 44000:003, 55000:004
```
*Nota:* El **RowId** (001…004) es el mapa que permite reconstruir cada tupla.
> Narración: Tomemos la tabla de empleados de la clase. En una base relacional se guarda por fila: cada tupla completa queda junta, ideal para leer o actualizar un registro. En una columnar se guarda cada columna de forma continua: todos los EmpId juntos, luego los apellidos, los nombres y al final los salarios. Cada valor lleva su RowId, que es el mapa para volver a armar la tupla.

### ¿Quién ganó más? — recorrido por fila
| RowId | EmpId | Lastname | Firstname | Salary |
|---|---|---|---|---|
| 001 | 10 | Smith | Joe | 40000 |
| 002 | 12 | Jones | Mary | 50000 |
| 003 | 11 | Johnson | Cathy | 44000 |
| 004 | 22 | Jones | Bob | 55000 |

*Nota:* Por fila: lee **16 valores** y descarta 12. Columnar: lee **solo Salary** (4 valores) → 55000:004 → Bob Jones.
> Narración: Ahora recorramos como lo haría el gestor. Pregunta: ¿quién ganó más? Por fila, leo la fila uno completa, guardo cuarenta mil como máximo, leo la fila dos completa, y así. Al final leí dieciséis valores y descarté doce. En columnar leo solo el bloque de salarios: cuatro valores. El máximo es cincuenta y cinco mil, con RowId cero cero cuatro, y con ese RowId busco el nombre: Bob Jones. Con millones de filas y decenas de columnas, la diferencia es enorme.

### Ventajas y desventajas
**Ventajas**
- Lee solo las columnas necesarias
- Mayor compresión (valores repetidos juntos)
- SUM, AVG, MAX por columna muy rápidos
**Desventajas**
- Insertar o actualizar **una fila** es lento
- Traer un registro completo cuesta más
- Se nota en **grandes** volúmenes
*Productos vistos en clase: **Cassandra** (Apache) y **Redshift** (Amazon)*
> Narración: Ventajas: lee solo las columnas que necesita, comprime mejor porque los valores del mismo tipo quedan juntos, y las operaciones por columna son muy rápidas. Desventajas: insertar o actualizar una sola fila es lento, y la ganancia se nota en grandes volúmenes, no en escalas pequeñas. Los productos vistos en clase son Cassandra, de Apache, y Redshift, de Amazon.

### Desnormalización con ETL
**7 tablas en 3FN → ETL nocturno → ventas_bi**
- **7 tablas en 3FN**: venta, detalle, producto, categoría…
- **ETL nocturno**: los joins se ejecutan una vez
- **ventas_bi**: tabla maestra con monto precalculado
*Tiene sentido con datos **históricos, poco cambiantes, de gran volumen** y consultas repetidas. Costo: más espacio y tolerancia a no tener integridad al 100%.*
> Narración: Desnormalizar es agregar redundancia a propósito para consultar más rápido. El join es caro: ¿para qué ejecutarlo una y otra vez sobre millones de tuplas si el resultado es el mismo? Lo generamos una vez, en un proceso E T L, y guardamos el resultado en una tabla maestra, como hace inteligencia de negocios. Tiene sentido con datos históricos, que casi no cambian. El costo es más espacio, aunque la compresión columnar lo mitiga.

### Operaciones de cubo OLAP
1. **Drill-down** — bajar al detalle: año → mes → día
2. **Roll-up** — subir / agregar: municipio → departamento
3. **Slice y dice** — fijar una dimensión, o tomar un subcubo con varios filtros
4. **Pivot** — rotar los ejes
> Narración: Los cubos organizan los datos por dimensiones, como tiempo, región y producto. Drill down es bajar al detalle, y roll up es subir y agregar. Slice fija una dimensión, dice toma un subcubo con varios filtros, y pivot rota los ejes. El drill down es más fácil desnormalizado, porque toda la jerarquía está en la misma fila.

### Quiz: ¿Para qué NO es buena una base de datos columnar?
- a) Sumar una columna de millones de filas
- b) Reportes de BI y cubos
- c) Insertar y actualizar registros individuales con alta frecuencia
- d) Comprimir datos repetidos
**Correcta: c** — Insertar/actualizar una fila toca todas las columnas: eso es OLTP, mejor por fila.

### Quiz: ¿Por qué las bases columnares comprimen mejor?
- a) Porque usan XML
- b) Valores del mismo tipo y repetidos se guardan juntos
- c) Porque no guardan los datos
- d) Porque eliminan las filas duplicadas
**Correcta: b** — Valores homogéneos y repetidos juntos → diccionario, RLE.

### Quiz: Desnormalizar tiene más sentido cuando…
- a) Los datos cambian constantemente y la integridad es crítica
- b) Hay pocas filas
- c) Se necesita ahorrar espacio
- d) Datos históricos, poco cambiantes, de gran volumen y consultados repetidamente
**Correcta: d** — Histórico + estable + gran volumen + consultas repetidas (BI).

### Caso práctico
**Enunciado:** Una empresa tiene ventas en 3FN en 7 tablas. Gerencia quiere un tablero por **departamento, mes y categoría**, con drill-down a municipio y día. Cada consulta tarda minutos por 6 joins sobre 300 millones de filas. ==¿Qué propones?==
**Solución:**
- Tabla maestra **ventas_bi** desnormalizada, cargada por **ETL** nocturno
- Joins ejecutados **una vez**; **monto** precalculado
- En una base **columnar** (Redshift): lee 3 columnas y comprime textos repetidos
- Ordenada por fecha; drill-down fácil: toda la jerarquía en la misma fila

### Resumen para el examen
- Columnar = almacenamiento continuo **por columna**; el RowId es el mapa
- Gana en **agregados** sobre grandes volúmenes; pierde en updates de una fila
- Desnormalizar = redundancia a propósito para leer rápido (ETL, BI, cubos)
- Drill-down · roll-up · slice · dice · pivot
> Narración: Para llevar al examen: columnar es almacenamiento continuo por columna, y el RowId es el mapa. Gana en agregados sobre grandes volúmenes y pierde en actualizaciones de una fila. Desnormalizar es redundancia a propósito para leer rápido. Y recuerda las operaciones de cubo. ¡Éxito en tu privado!

## 11 - Bases llave-valor (Redis, DynamoDB) y pregunta de examen: transacciones en MongoDB
*Spec:* `specs/Sistemas de Bases de Datos 2 - 11 - Bases llave-valor (Redis, DynamoDB) y pregunta de examen: transacciones en MongoDB.json` · Fuente: diapositivas de clase

### Bases ==llave-valor== y transacciones en MongoDB
*Redis, DynamoDB y la pregunta de examen de 20 puntos · 3 preguntas y un caso*
<sub>Repaso privados · Sistemas de Bases de Datos 2</sub>
> Narración: Repaso de bases de datos dos. Último tema: bases llave valor, con Redis y Dynamo D B, y la pregunta de examen sobre cómo lograr transacciones en Mongo D B. Después, tres preguntas y un caso aplicado.

### Llave-valor: el diccionario persistente
- Es un **diccionario** (hash map): llave única → valor
- El valor es **opaco**: cualquier objeto, un BLOB
- Operaciones: **GET**, **PUT**, **DELETE**; solo se busca por la llave
- Sin consultas sobre el contenido del valor (en documentos sí)
- Usos: **caché**, sesiones, carritos, archivos compartidos, configuración
> Narración: Una base llave valor es un diccionario, o hash map persistente: cada llave única apunta a un valor. El valor es opaco, puede ser cualquier objeto, y encaja con la programación orientada a objetos serializando el objeto. Las operaciones son get, put y delete, y solo se busca por la llave. No hay consultas sobre el contenido del valor, a diferencia de las bases de documentos. Se usa para caché, sesiones, carritos de compra, archivos compartidos y configuraciones.

### Ventajas y desventajas
**Ventajas**
- Menor uso de disco
- Ejecución liviana
- Respuesta muy rápida
- Escala horizontal: particionar por hash de la llave
**Desventajas**
- Alto uso de memoria si quieres rapidez
- Sin consultas complejas ni relaciones
- Atomicidad solo a nivel de **una llave**
*Se optimizan para compresión y lectura/escritura a disco, más que para procesar.*
> Narración: Ventajas: menor uso de disco, ejecución liviana, respuesta muy rápida, y escalado horizontal fácil, particionando por el hash de la llave. Desventajas: alto uso de memoria si se quiere respuesta rápida, no hay consultas complejas ni relaciones, y la atomicidad es solo a nivel de una llave. Se enfocan en optimizar compresión y lectura y escritura a disco, más que en procesar.

### Redis contra DynamoDB
| Aspecto | Redis | DynamoDB |
|---|---|---|
| Naturaleza | En memoria; persistencia opcional | Servicio administrado de AWS |
| Valores | Strings, listas, sets, hashes, sorted sets | Ítems de hasta 400 KB |
| Llave | Una llave por valor | Partition key + sort key opcional |
| Extras | TTL, INCR, MULTI/EXEC | Hashing consistente, replicación en 3 zonas |
| Consistencia | Atómico por llave | Eventual, o fuerte opcional |

*Nota:* DynamoDB nace del paper **Dynamo** (2007): el carrito de Amazon siempre disponible para escribir.
> Narración: Redis trabaja en memoria, con persistencia opcional R D B o A O F. Ofrece estructuras como strings, listas, sets, hashes y sorted sets, con T T L, y operaciones atómicas como incr y multi exec. Dynamo D B es un servicio administrado de Amazon. La llave es una partition key, y opcionalmente una sort key. Usa hashing consistente, replicación en tres zonas, y consistencia eventual, o fuerte si se pide. Nace del paper Dynamo, pensado para que el carrito de compras siempre acepte escrituras. Algunos productos limitan los tipos de valor, por tamaño máximo, rendimiento, y para ofrecer operaciones atómicas sobre el tipo.

### Pregunta de examen (20 puntos)
- Eres del equipo original de **MongoDB** (solo atomicidad por documento)
- Puedes modificar el código fuente
- Propón módulos para **commit y rollback** de cualquier conjunto de operaciones
- Aplica lo visto en las bases **relacionales**
*Idea: llevar a Mongo lo que da ACID en un relacional.*
> Narración: Ahora la pregunta de examen de veinte puntos. Eres parte del equipo original de Mongo D B, que solo tiene atomicidad por documento, y puedes modificar el código fuente. Propón esquema y módulos para garantizar integridad transaccional con commit y rollback de cualquier conjunto de operaciones, aplicando lo visto en relacionales. La idea: llevar a Mongo los mecanismos que dan A C I D en un relacional.

### Solución: módulos para ACID en Mongo
1. **Transaction Manager** — start, commit, abort; ID único y tabla de transacciones
2. **Log write-ahead** — imagen antes (undo) y después (redo); COMMIT con fsync
3. **Concurrencia** — locks por documento (2PL) o MVCC con snapshots
4. **Consistencia** — validaciones antes del commit; si fallan, rollback
5. **Distribución** — mayoría en replica set; 2PC entre shards
> Narración: Primero, un Transaction Manager con start transaction, commit y abort. Cada transacción recibe un identificador único y se registra en una tabla de transacciones. Sin transacción, sigue la atomicidad por documento. Segundo, un log write ahead: antes de modificar, se guarda la imagen antes, para undo, y la imagen después, para redo. El commit se escribe y se fuerza a disco con fsync, como el L G W R de Oracle. Tercero, concurrencia: locks por documento con two phase locking y detección de deadlocks, o mejor, M V C C con snapshots. Cuarto, consistencia: validaciones antes del commit, y si fallan, rollback. Quinto, distribución: en un replica set, mayoría de nodos; entre shards, commit en dos fases.

### Commit en dos fases (shards)
**Coordinador → Fase 1: PREPARE → Fase 2**
- **Coordinador**: inicia la transacción
- **Fase 1: PREPARE**: cada shard escribe en su log y bloquea
- **Fase 2**: COMMIT si todos dicen OK; si no, ABORT
*Mapeo ACID: **A** = undo + abort · **C** = validaciones · **I** = locks o MVCC · **D** = redo con fsync + mayoría.*
> Narración: En fragmentos, un coordinador ejecuta commit en dos fases. En la fase uno, prepare: cada shard escribe en su log, bloquea y responde ok o no. En la fase dos, commit si todos dijeron ok, y si no, abort en todos. El estado del coordinador también va a un log para recuperarse si cae. El mapeo de A C I D: la A, con undo y abort; la C, con validaciones antes del commit; la I, con locks o M V C C; y la D, con redo forzado a disco y replicación por mayoría. Si hay caída, con commit se hace redo; sin commit, undo.

### Quiz: Una tienda necesita guardar sesiones y carritos con respuesta en milisegundos, buscando siempre por el id de sesión. ¿Qué elige?
- a) Una base columnar
- b) Un almacén llave-valor como Redis
- c) Una base jerárquica
- d) Un cubo OLAP
**Correcta: b** — Acceso solo por llave y respuesta rápida: llave-valor, p. ej. Redis (en memoria, con TTL).

### Quiz: Se necesita buscar todos los usuarios cuyo perfil (valor) contenga ciudad = "Xela". ¿Qué limitación enfrenta una base llave-valor pura?
- a) No guarda más de una llave
- b) Exige esquema fijo
- c) No puede almacenar texto
- d) El valor es opaco: no se consulta su contenido, solo la llave
**Correcta: d** — En llave-valor el valor es opaco; para consultar por campos se usa una base de documentos.

### Quiz: En el diseño de transacciones para Mongo, tras una caída el log muestra una transacción SIN registro COMMIT. ¿Qué hace la recuperación?
- a) Redo: la aplica completa
- b) Ignora el log
- c) Undo: restaura las imágenes anteriores
- d) Hace commit automático
**Correcta: c** — Con COMMIT se hace redo; sin COMMIT se hace undo con las imágenes anteriores.

### Caso práctico
**Enunciado:** Una fintech guatemalteca usa MongoDB con **shards**. Una transferencia debe **restar en una cuenta y sumar en otra** (en shards distintos) y, si algo falla, **nada debe cambiar**. ==¿Qué mecanismos exige?==
**Solución:**
- **Transacción multi-documento:** start, commit y abort con ID único
- **Log write-ahead** con undo y redo; COMMIT con fsync
- **Commit en dos fases:** PREPARE en cada shard y luego COMMIT o ABORT
- Aislamiento con **MVCC o locks**: nadie ve la mitad de la transferencia
- Mayoría de nodos (**write concern majority**) para durabilidad

### Resumen para el examen
- Llave-valor: **diccionario**, valor opaco; GET, PUT, DELETE por llave
- Rápido y liviano; pero sin consultas por contenido y **atómico por llave**
- **Redis:** en memoria, estructuras, TTL · **DynamoDB:** partition key, eventual
- Transacciones en Mongo: **TM + log redo/undo + locks o MVCC + 2PC**
- Sin COMMIT en el log: **undo**; con COMMIT: **redo**
> Narración: Para llevar al examen: llave valor es un diccionario con valor opaco, con get, put y delete por llave. Es rápido y liviano, pero sin consultas por contenido, y atómico por llave. Redis trabaja en memoria con estructuras y T T L, y Dynamo D B usa partition key y consistencia eventual. Para transacciones en Mongo: un manejador de transacciones, un log redo y undo, locks o M V C C, y commit en dos fases. Sin commit en el log, undo; con commit, redo. ¡Éxito en tu privado!

