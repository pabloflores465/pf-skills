<!-- hash: 2fa4a27d73c5 -->
# Sistemas operativos — resumen

Todos los videos de este curso se armaron con el programa (y en 05 y 08 el proyecto SOSM) y conocimiento general, sin diapositivas de clase (ver INDICE.md).

## 01 - Introducción a los sistemas operativos, servicios, interfaz y llamadas al sistema (fuente: conocimiento general)
**Conceptos clave**
- SO = intermediario usuario–hardware; abstrae (archivos, procesos, memoria) y asigna CPU, memoria, E/S; el kernel siempre está en ejecución.
- Metas: comodidad, eficiencia, protección y seguridad, desarrollar sin conocer el hardware.
- Servicios: ejecución de programas, E/S, sistema de archivos, comunicación (local o red), detección de errores; además asignación, contabilidad, protección.
- Interfaz: CLI (shell), GUI, batch. Llamadas al sistema: programa → kernel, cambio de modo usuario a modo kernel; tipos control de procesos, archivos, dispositivos, información, comunicación; vía API (`open`, `read`, `fork`, `write`).

**Reglas para el producto**
- El código de la aplicación accede a archivos, procesos y red solo mediante la API del SO/runtime, sin requerir privilegios elevados (modo usuario).
- Aislar datos entre usuarios/procesos: ningún proceso o tenant lee la memoria o archivos de otro (protección).
- Toda operación de E/S maneja y registra errores (detección de errores).

**Artefactos**
- Tabla de llamadas al sistema/servicios del SO que usa el producto.

## 02 - Procesos, concepto, estados y planificación de CPU (fuente: conocimiento general)
**Conceptos clave**
- Proceso = programa en ejecución (código, datos, pila, heap, registros, PC) descrito por el PCB; programa = entidad pasiva; `fork`/`exit`.
- Estados: nuevo → listo → ejecución → espera → terminado (despachador; fin de quantum; pide E/S; termina E/S).
- Algoritmos: FCFS (efecto convoy), SJF (mínima espera promedio, requiere conocer ráfaga, inanición), Round Robin (quantum, justo), prioridades (inanición → envejecimiento). Expulsivo vs no expulsivo.
- Espera = retorno − ráfaga; retorno = fin − llegada. Ejemplo P1=5, P2=3, P3=8: FCFS 4.33, SJF 3.67, RR (q=4) 6.33.

**Reglas para el producto**
- Colas de trabajos en segundo plano con política de planificación declarada (FIFO, prioridad o turnos) y envejecimiento si hay prioridades, para que ningún trabajo espere indefinidamente.
- Medir tiempo de espera y de retorno de los trabajos en cola como métricas.
- Evitar el efecto convoy: tareas largas no bloquean a las cortas (cola separada o turnos con quantum).

**Artefactos**
- Diagrama de estados del ciclo de vida de un trabajo.
- Cálculo de espera promedio para distintas políticas (diagrama de Gantt).

## 03 - Hilos, threads y modelos de concurrencia (fuente: conocimiento general)
**Conceptos clave**
- Hilo: ID, PC, registros y pila propios; comparte código, datos globales, heap y archivos abiertos; cambio de hilo más barato que de proceso.
- Beneficios: capacidad de respuesta, compartir recursos, economía, escalabilidad multinúcleo.
- Modelos: muchos a uno, uno a uno, muchos a muchos. Hilos de usuario vs de kernel.
- pthreads: `pthread_create`, `pthread_join`, `pthread_exit`, `pthread_mutex_lock`.
- Amdahl: Speedup = 1/(S + (1 − S)/N); S = 25 %, N = 4 → 2.29; máximo 1/S = 4.

**Reglas para el producto**
- Operaciones largas fuera del hilo de interfaz/peticiones: la UI no se congela.
- Todo estado compartido entre hilos (p. ej. contadores) protegido con mutex u operación atómica.
- Antes de paralelizar, estimar la ganancia con Amdahl según la fracción serial.

**Artefactos**
- Cálculo de Amdahl de la parte paralelizable.
- Prueba concurrente que incrementa un contador compartido desde N hilos y verifica el total exacto.

## 04 - Sincronización de procesos y deadlocks (fuente: conocimiento general)
**Conceptos clave**
- Condición de carrera: resultado depende del orden al acceder datos compartidos sin control; sección crítica.
- Requisitos: exclusión mutua, progreso, espera limitada.
- Semáforo: wait (P) / signal (V) atómicos; binario (mutex) o contador. Monitor: un proceso activo a la vez, variables de condición, más seguro.
- Coffman (las 4 a la vez): exclusión mutua, retención y espera, sin expropiación, espera circular.
- Manejo: prevención (negar una condición; p. ej. pedir todo de una vez rompe retención y espera), evitación (banquero: necesidad = máximo − asignado; conceder si disponible ≥ necesidad), detección y recuperación (grafo de espera), ignorar (avestruz).
- Caso: total 10, asignados 3/2/2 → disponible 3; necesidades 4/2/7; secuencia segura P1, P0, P2.

**Reglas para el producto**
- Toda actualización concurrente de un recurso compartido se hace dentro de una sección crítica (lock, transacción o operación atómica).
- Adquirir locks siempre en un orden global fijo (rompe la espera circular).
- Operaciones que necesitan varios recursos los reservan de una vez o con timeout (rompe retención y espera / permite recuperación).
- Ninguna espera es indefinida: locks con tiempo límite y reintento.

**Artefactos**
- Grafo de asignación/espera de recursos.
- Tabla del banquero (máximo, asignado, necesidad, disponible) y secuencia segura.
- Prueba de concurrencia que reproduce y descarta la condición de carrera.

## 05 - Administración de la memoria principal (fuente: conocimiento general)
**Conceptos clave**
- Ajuste contiguo: First-Fit (primero suficiente, rápido), Best-Fit (más pequeño suficiente, huecos diminutos), Worst-Fit (mayor).
- Fragmentación externa (huecos separados; compactación; se evita con paginación) vs interna (desperdicio dentro del bloque; última página; páginas más pequeñas).
- Paginación: marcos y páginas de igual tamaño, tabla de páginas, dirección = página + offset, sin fragmentación externa. Segmentación: segmentos variables (código, datos, pila), (segmento, offset), con fragmentación externa.
- Traducción: página = dir ÷ tamaño; offset = dir mod tamaño; física = marco × tamaño + offset. Ej.: 4096 B, dir 10000 → página 2, offset 1808; marco 3 → 14096.
- Caso huecos 100/500/200/300/600 y procesos 212/417/112/426: First-Fit deja 426 sin lugar; Best-Fit coloca los cuatro.

**Reglas para el producto**
- Para asignar recursos de capacidad fija (espacio, cupos, slots), documentar la política de ajuste y medir el desperdicio resultante.
- Preferir bloques de tamaño fijo cuando la fragmentación externa sea un problema.

**Artefactos**
- Tabla de simulación First-Fit vs Best-Fit.
- Cálculo de traducción de direcciones.

## 06 - Memoria virtual, paginación por demanda y reemplazo de páginas (fuente: conocimiento general)
**Conceptos clave**
- Memoria virtual: procesos mayores que la RAM, solo páginas necesarias, espacio lógico propio, swap.
- Paginación por demanda: bit válido/inválido; fallo de página: trap → verificar legalidad → marco libre o víctima → leer de disco → actualizar tabla y reiniciar instrucción.
- Reemplazo: FIFO (anomalía de Belady), Óptimo (mínimo, no realizable, referencia), LRU (buen rendimiento). Cadena 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 con 3 marcos: FIFO 15, LRU 12, OPT 9.
- Thrashing: más tiempo paginando que ejecutando; se evita limitando multiprogramación o con conjunto de trabajo.
- EAT = (1 − p)·tmem + p·tfallo; 200 ns, 8 ms, p = 0.001 → 8199.8 ns (~41× más lento).

**Reglas para el producto**
- Cachés de capacidad limitada con política de expulsión LRU (no FIFO) declarada.
- Medir la tasa de aciertos de la caché y calcular el tiempo efectivo de acceso con la fórmula EAT; definir un objetivo de tasa de fallos.
- Limitar la concurrencia de trabajos según la memoria disponible para evitar thrashing.

**Artefactos**
- Simulación de fallos FIFO/LRU/OPT sobre una traza de accesos.
- Cálculo de EAT con la tasa de fallos medida.

## 07 - Entrada-salida y almacenamiento masivo (fuente: conocimiento general)
**Conceptos clave**
- E/S: polling (desperdicia CPU), interrupciones (liberan CPU), DMA (bloques directo a memoria, grandes volúmenes); el driver oculta diferencias.
- Disco: platos, pistas, sectores, cilindros, brazo. Acceso = seek + latencia rotacional + transferencia.
- Latencia = ½ × (60 000 ms / RPM); 7200 RPM → 8.33 ms/vuelta, 4.17 ms; ejemplo 4 + 4.17 + 0.1 ≈ 8.27 ms.
- Planificación (cabeza 53, cola 98,183,37,122,14,124,65,67): FCFS 640, SSTF 236 (inanición), SCAN 236, C-SCAN espera más uniforme.

**Reglas para el producto**
- Preferir notificaciones por evento (interrupciones, webhooks, callbacks) sobre sondeo activo continuo.
- Transferencias de archivos grandes por bloques/streaming sin ocupar el hilo principal.
- Agrupar y ordenar operaciones de E/S para reducir accesos aleatorios.

**Artefactos**
- Cálculo de tiempo de acceso a almacenamiento.
- Tabla comparativa de movimiento total por algoritmo de planificación.

## 08 - Sistema de archivos, estructura e implementación (fuente: conocimiento general)
**Conceptos clave**
- Archivo: nombre, tipo, tamaño, permisos, fechas, ubicación; operaciones crear, abrir, leer, escribir, cerrar, borrar; metadatos en FCB/inodo.
- Directorios: un nivel, dos niveles, árbol (`/home/usuario/...`); enlaces; permisos lectura/escritura/ejecución.
- Asignación: contigua (rápida, fragmentación externa), enlazada (sin frag. externa, acceso directo lento; FAT), indexada (bloque índice; inodos multinivel).
- Inodo con bloques 4 KB y punteros 4 B: 1024 punteros/bloque; 12 directos = 48 KB; (12 + 1024 + 1024²) × 4096 ≈ 4 GB.
- SOSM SimpleFileSystem: createFile, writeFile, readFile, deleteFile; tabla de archivos y bloques libres; 10 KB en bloques de 4 KB = 3 bloques, 2 KB de fragmentación interna.

**Reglas para el producto**
- Archivos subidos por usuarios con metadatos (nombre, tipo, tamaño, fechas, propietario, ubicación) guardados aparte del contenido.
- Permisos explícitos de lectura/escritura por archivo o carpeta.
- Al borrar un archivo se liberan sus bloques/almacenamiento y su entrada de índice (sin huérfanos).
- Declarar límite máximo de tamaño de archivo.

**Artefactos**
- Cálculo de tamaño máximo de archivo y bloques ocupados.
- Diseño de la tabla de metadatos de archivos.
- Pruebas de create/write/read/delete que verifican la liberación de espacio.

## Aplicación al MVP
El curso trata el funcionamiento interno del SO, no el desarrollo de aplicaciones, y todo su contenido es de conocimiento general; aun así varias ideas se traducen a reglas para la aplicación:
1. Todo estado compartido bajo concurrencia (contadores, saldos, inventario) protegido con lock, transacción u operación atómica; prueba concurrente que verifica el resultado exacto.
2. Evitar deadlocks: orden global fijo de adquisición de locks, reservar recursos de una vez y usar timeouts; ninguna espera indefinida.
3. Trabajos en segundo plano con política de cola declarada, envejecimiento si hay prioridades y métricas de tiempo de espera y de retorno.
4. Operaciones largas fuera del hilo de UI/peticiones; estimar con Amdahl antes de paralelizar.
5. Cachés con expulsión LRU, tasa de aciertos medida y tiempo efectivo de acceso calculado (EAT).
6. Preferir eventos/webhooks sobre sondeo continuo; transferir archivos grandes por streaming.
7. Archivos de usuario con metadatos separados, permisos explícitos, límite de tamaño y liberación completa de espacio al borrar.
8. Aislamiento entre usuarios: ningún usuario accede a datos de otro; la aplicación corre sin privilegios elevados.
