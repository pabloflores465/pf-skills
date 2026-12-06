<!-- hash: c87fdd5874a2 -->
# Sistemas informáticos en tiempo real — resumen

## 01 - ¿Qué es un sistema de tiempo real? (fuente: conocimiento general)
**Conceptos clave**
- Corrección = resultado lógico correcto + producido a tiempo; cada tarea tiene deadline; una respuesta correcta pero tardía es incorrecta.
- Hard (falla catastrófica: airbag, marcapasos, ABS), firm (el resultado vencido ya no sirve, sin daño grave), soft (degrada la calidad: streaming, juegos).
- Tiempo real prioriza determinismo y peor caso; SO de propósito general prioriza rendimiento promedio y no garantiza tiempos.
- RTOS: kernel, planificador, interrupciones, sincronización (semáforos, colas), memoria.
- Proyecto: juego interactivo con hardware (Arduino), autónomo, detecta eventos aleatorios y responde dentro de tiempos establecidos.

**Reglas para el producto**
- Toda operación con requisito temporal declara su deadline y se clasifica como hard, firm o soft.
- Los requisitos de tiempo se especifican y verifican para el peor caso, no para el promedio.
- No uses un SO de propósito general para funciones de tiempo real duro.

**Artefactos sugeridos**
- Tabla función → tipo (hard/firm/soft) → deadline → consecuencia de perderlo.

## 02 - Software de alta calidad, modelado, time y timing (fuente: conocimiento general)
**Conceptos clave**
- RTOS divide el sistema en tareas concurrentes e independientes, cada una con una sola responsabilidad: modular, fácil de probar y ampliar.
- Modelado: tareas, estados (lista, ejecución, bloqueada), eventos, flujos; diagramas de tareas, estados y flujo de eventos.
- Time = medir (relojes, timers); timing = restricciones (periodo, deadline, jitter, latencia).
- Parámetros: T (periodo), C (tiempo de ejecución en peor caso), D (deadline), R (tiempo de respuesta). Cumple si R ≤ D. U = C/T. Jitter: variación del instante de inicio/respuesta, idealmente ≈ 0.
- Ejemplo: T = 50 ms, C = 10 ms → U = 0,2; R = 35 ≤ D = 40 cumple; R = 45 no cumple.

**Reglas para el producto**
- Cada tarea/componente con una sola responsabilidad.
- Para cada tarea periódica documenta T, C (peor caso), D y R medido, y verifica R ≤ D.
- Mide el jitter de las tareas periódicas.

**Artefactos sugeridos**
- Diagrama de tareas, de estados y de flujo de eventos.
- Tabla T/C/D/R/U por tarea con verificación R ≤ D.

## 03 - Trabajos múltiples e interrupciones (fuente: conocimiento general)
**Conceptos clave**
- Trabajo simple (una tarea en bucle), múltiple (varias tareas con plazos distintos), complejo (tareas dependientes con recursos compartidos) → concurrencia.
- Interrupción: señal de hardware → ISR vía vector de interrupciones, con prioridad. Secuencia: evento → guardar contexto → ISR → restaurar → continuar.
- Regla de oro: ISR corta; el trabajo largo se difiere a una tarea.
- Latencia = evento → primera instrucción de la ISR (incluye tiempo con interrupciones deshabilitadas). R = latencia + ISR + tarea diferida (ej. 20 µs + 30 µs + 2 ms = 2,05 ms ≤ 5 ms).
- Polling (simple, desperdicia CPU, lento con muchos dispositivos) vs interrupciones (rápidas, CPU libre, más complejas).

**Reglas para el producto**
- Los manejadores de eventos/interrupciones hacen solo lo urgente y delegan el procesamiento largo a una tarea.
- Calcula el tiempo de respuesta total (latencia + manejador + tarea diferida) y compáralo con el deadline.
- Prefiere eventos/interrupciones sobre polling cuando hay varios dispositivos o se requiere respuesta rápida.
- Mantén breves las secciones críticas con interrupciones deshabilitadas.

**Artefactos sugeridos**
- Cálculo de tiempo de respuesta por evento.
- Diagrama de secuencia evento → ISR → tarea.

## 04 - Planificación: ejecutivo cíclico, cooperativa, Round-Robin y prioridades (fuente: conocimiento general)
**Conceptos clave**
- Ejecutivo cíclico: bucle fijo, ciclo mayor y ciclos menores; predecible, poco flexible.
- Cooperativa (no apropiativa): la tarea cede voluntariamente; una tarea que no cede bloquea a todas; mala para plazos estrictos.
- Round-Robin: quantum fijo (p. ej. 10 ms), equitativo, no respeta urgencias.
- Prioridad fija; Rate Monotonic (menor periodo = mayor prioridad; U ≤ n(2^(1/n) − 1), tiende a 69 %; n = 3 ≈ 0,78); EDF (deadline más cercano; U ≤ 1). U = ΣCi/Ti.
- Ejemplo: A(1,4), B(2,8), C(1,5) → U = 0,70: planificable con RM y EDF; prioridad RM: A > C > B.

**Reglas para el producto**
- Elige y documenta la política de planificación según la estrictez de los plazos (no cooperativa para plazos estrictos).
- Verifica la planificabilidad con la cota correspondiente: RM U ≤ n(2^(1/n) − 1), EDF U ≤ 1.
- En RM asigna mayor prioridad a la tarea de menor periodo.

**Artefactos sugeridos**
- Cálculo de U = ΣCi/Ti y prueba de planificabilidad RM/EDF.
- Diagrama de Gantt del ciclo de planificación.

## 05 - Scheduling apropiativo, TCB y el tick (fuente: conocimiento general)
**Conceptos clave**
- Apropiativo: la tarea de mayor prioridad desaloja de inmediato; el kernel decide; mejor respuesta, exige proteger datos compartidos.
- Estados: lista, ejecutando, bloqueada, suspendida; colas de listas (por prioridad) y de bloqueadas (eventos/retardos).
- TCB: identificador, prioridad, estado, puntero de pila, contexto (registros, PC); no guarda código fuente.
- Tick: interrupción periódica del temporizador (p. ej. 1 ms); quantum = N ticks; mayor prioridad → menor tiempo de respuesta.

**Reglas para el producto**
- Con planificación apropiativa, protege todo dato compartido entre tareas.
- Asigna prioridades según urgencia: las tareas críticas en la prioridad más alta.
- Define el tick y el quantum explícitamente en la configuración.

**Artefactos sugeridos**
- Diagrama de estados de tarea con transiciones.
- Traza temporal de un escenario de desalojo (ej. retardo de 5 ticks).

## 06 - Recursos compartidos: exclusión mutua, semáforos, mutex y monitores (fuente: conocimiento general)
**Conceptos clave**
- Recurso compartido, sección crítica, condición de carrera (resultado depende del orden; contador++ → 6 en vez de 7), exclusión mutua.
- Semáforo binario (0/1; puede liberarlo otra tarea) y contador (0..N; N recursos idénticos, p. ej. pool de 3 buffers). wait/P decrementa o bloquea; signal/V incrementa y despierta.
- Mutex: tiene dueño, solo quien lo toma lo libera. Monitor: datos + procedimientos con acceso exclusivo. Deshabilitar interrupciones: solo secciones muy cortas (aumenta latencia).
- Semáforo = señalización; mutex = exclusión con dueño.

**Reglas para el producto**
- Todo acceso concurrente a un dato compartido (contadores, variables globales) protegido con mutex o mecanismo atómico.
- Pools de recursos idénticos (p. ej. 5 conexiones) controlados con semáforo contador inicializado en N.
- Usa mutex para exclusión mutua y semáforos para señalización; no los intercambies.

**Artefactos sugeridos**
- Prueba de concurrencia que reproduzca la condición de carrera y verifique la corrección.
- Inventario de recursos compartidos y su mecanismo de protección.

## 07 - Deadlock, bloqueo de tareas e inversión de prioridad (fuente: conocimiento general)
**Conceptos clave**
- Deadlock: tareas bloqueadas para siempre esperándose; 4 condiciones de Coffman simultáneas (exclusión mutua, retención y espera, no apropiación, espera circular); basta romper una.
- Prevención: recursos compartibles, pedir todo a la vez, permitir quitar o usar timeouts, orden global de recursos.
- Inversión de prioridad: L toma mutex, H se bloquea, M desaloja a L → H esperando por M (Mars Pathfinder, 1997; reinicios por watchdog).
- Soluciones: herencia de prioridad; techo de prioridad (ceiling, también previene deadlock).

**Reglas para el producto**
- Adquiere los recursos/locks siempre en un orden global fijo.
- Toda espera por un lock tiene timeout.
- Mutex compartidos entre tareas de distinta prioridad con herencia o techo de prioridad.

**Artefactos sugeridos**
- Grafo de asignación de recursos para detectar espera circular.
- Tabla de orden global de adquisición de locks.

## 08 - Comunicación y sincronización entre tareas (fuente: conocimiento general)
**Conceptos clave**
- Comunicación (pasar datos), sincronización (esperar eventos), coordinación (organizar quién hace qué y cuándo).
- Mecanismos: cola de mensajes (FIFO, capacidad limitada), mailbox (un mensaje), pipe (flujo de bytes), event flags (bits sin datos), señales.
- Síncrona/rendezvous (sin buffer, garantiza recepción, puede bloquear al emisor) vs asíncrona (buffer, desacopla, riesgo de desbordamiento).
- Productor–consumidor: ISR encola con operaciones no bloqueantes, tarea consume. Si llegan cada 2 ms y se procesan en 5 ms, la cola se llena → acelerar, agrupar o descartar/avisar.

**Reglas para el producto**
- Transfiere datos entre componentes con colas FIFO de capacidad limitada y define la política al llenarse (descartar, avisar o agrupar).
- Verifica que la tasa de consumo ≥ tasa de producción.
- Los productores en contexto de interrupción/evento usan operaciones no bloqueantes.
- Usa event flags/señales solo para avisos sin datos.

**Artefactos sugeridos**
- Cálculo de tasa de producción vs consumo y tamaño de cola.
- Diagrama productor → cola → consumidor.

## 09 - Administración de memoria en sistemas de tiempo real (fuente: conocimiento general)
**Conceptos clave**
- RAM (volátil: variables, pilas, buffers), ROM/Flash (no volátil: código, constantes), pila por tarea, heap (dinámica).
- Estática: en compilación, determinista, sin fragmentación, recomendada en hard. Dinámica (malloc/free): no determinista, fragmenta y puede fallar; evitar en secciones críticas.
- Fragmentación externa: memoria libre no contigua → malloc falla.
- Pools de bloques de tamaño fijo: asignación/liberación en tiempo constante, sin fragmentación.
- MPU aísla regiones por tarea; desbordamiento de pila se previene con pilas bien dimensionadas, verificación en ejecución, canary.
- Ejemplo: 4 pilas × 2 KB = 8 KB de 20 KB.

**Reglas para el producto**
- En rutas críticas de tiempo, sin asignación dinámica: memoria estática o pools de tamaño fijo.
- Presupuesto de memoria documentado (pilas por tarea + heap ≤ RAM disponible).
- Detección de desbordamiento de pila (canary o MPU) activada.

**Artefactos sugeridos**
- Tabla de presupuesto de RAM por tarea.
- Prueba de larga duración que detecte fragmentación.

## Aplicación al MVP
El curso aplica sobre todo a sistemas embebidos con RTOS; para un producto de software general aplica parcialmente (concurrencia, colas, tiempos de respuesta). Viñetas priorizadas:
1. Todo dato compartido entre hilos/tareas protegido con mutex u operación atómica; prueba de condición de carrera.
2. Locks adquiridos en orden global fijo y con timeout para evitar deadlocks.
3. Requisitos de tiempo de respuesta con deadline explícito, clasificados hard/firm/soft y medidos en peor caso (R ≤ D).
4. Manejadores de eventos cortos que delegan el trabajo pesado a tareas/colas en segundo plano.
5. Colas FIFO con capacidad limitada y política definida al llenarse; verificar tasa de consumo ≥ producción.
6. Pools de recursos (conexiones, buffers) controlados con semáforo contador.
7. Si el MVP incluye hardware/embebido: memoria estática o pools en rutas críticas y prueba de planificabilidad (RM/EDF).
