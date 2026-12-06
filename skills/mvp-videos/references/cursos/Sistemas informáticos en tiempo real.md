# Sistemas informáticos en tiempo real

Videos: 9. Nombre en las specs: Sistemas informáticos en tiempo real.

## 01 - ¿Qué es un sistema de tiempo real?
*Spec:* `specs/Sistemas informáticos en tiempo real - 01 - ¿Qué es un sistema de tiempo real?.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ¿Qué es un sistema de ==tiempo real==?
*Deadline · hard, firm y soft · determinismo · RTOS*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema uno: qué es un sistema de tiempo real. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Definición
- La **corrección** depende del **resultado lógico** y del **instante** en que se produce
- Cada tarea tiene un **plazo límite** o **deadline**
- Una respuesta **correcta pero tardía** es una respuesta **incorrecta**
- Importa la **predictibilidad**, no solo la velocidad
> Narración: Un sistema de tiempo real es aquel donde la corrección depende no solo del resultado lógico, sino también del instante en que se produce. Cada tarea tiene un plazo límite, o deadline. Una respuesta correcta pero tardía es una respuesta incorrecta. Por eso importa la predictibilidad, no solo la velocidad.

### Hard, firm y soft
| Tipo | Si se pierde el deadline | Ejemplo |
|---|---|---|
| **Hard** (duro) | **Falla catastrófica** | Airbag, marcapasos, frenos ABS |
| **Firm** (firme) | El resultado **ya no sirve**, sin daño grave | Una lectura de sensor vencida |
| **Soft** (blando) | **Degrada la calidad**, sigue siendo útil | Streaming de video, juegos |

*Nota:* Cuanto más grave la consecuencia, más estricto el tipo de tiempo real
> Narración: Hay tres tipos. En tiempo real duro, hard, perder el deadline provoca una falla catastrófica: un airbag, un marcapasos, los frenos ABS. En el firme, firm, el resultado tardío ya no sirve, pero no causa un daño grave, como una lectura de sensor vencida. Y en el blando, soft, perder el plazo solo degrada la calidad, como en el streaming de video.

### Tiempo real vs propósito general
**Sistema de tiempo real**
- Prioriza **determinismo**
- Mide el **peor caso**
- Suele ser **embebido**
- Usa un **RTOS**
**SO de propósito general**
- Prioriza **rendimiento promedio** y comodidad
- Tiempos **no garantizados**
- Corre en PC y servidores
- Ejemplos: Windows, Linux de escritorio
> Narración: Un sistema de tiempo real prioriza el determinismo y mide el peor caso. Suele ser embebido y usa un sistema operativo de tiempo real, o R T O S. Un sistema operativo de propósito general prioriza el rendimiento promedio y la comodidad, y no garantiza tiempos. Corre en computadoras y servidores, como Windows o Linux de escritorio.

### Componentes básicos de un RTOS
**Kernel → Planificador → Interrupciones → Sincronización → Memoria**
- **Kernel**: Núcleo del RTOS
- **Planificador**: Decide qué tarea corre
- **Interrupciones**: Responden a eventos
- **Sincronización**: Semáforos, colas
- **Memoria**: Asignación controlada
*El RTOS simplifica el diseño: el software se divide en tareas con plazos claros*
> Narración: Los componentes básicos de un RTOS son: el kernel, que es el núcleo; el planificador, que decide qué tarea corre; el manejo de interrupciones, que responde a eventos; los servicios de sincronización y comunicación, como semáforos y colas; y la gestión de memoria. El RTOS simplifica el diseño porque el software se divide en tareas con plazos claros.

### Proyecto del curso
- **Juego interactivo** con hardware, por ejemplo **Arduino**
- Opera de forma **autónoma**, sin usuario durante la ejecución
- **Monitorea** el entorno y detecta **eventos aleatorios**
- Responde dentro de **tiempos de respuesta establecidos**
> Narración: El proyecto del curso es un juego interactivo con hardware, por ejemplo Arduino. Opera de forma autónoma, monitorea el entorno, detecta eventos aleatorios y responde dentro de tiempos de respuesta establecidos.

### Quiz: En un sistema de tiempo real, una respuesta correcta que llega después del deadline es:
- a) Aceptable siempre
- b) Incorrecta desde el punto de vista del sistema
- c) Más rápida que el promedio
- d) Propia de un SO de escritorio
**Correcta: b** — La corrección incluye el cumplimiento del plazo.

### Quiz: ¿Cuál es un ejemplo de tiempo real duro (hard)?
- a) Streaming de video
- b) Reproductor de música
- c) Sistema de airbag
- d) Navegador web
**Correcta: c** — Un airbag que llega tarde causa una falla catastrófica.

### Quiz: Lo más importante en un sistema de tiempo real es:
- a) El rendimiento promedio
- b) El determinismo y la predictibilidad
- c) El tamaño de la memoria
- d) La interfaz gráfica
**Correcta: b** — Se diseña para el peor caso, de forma predecible.

### Caso práctico
**Enunciado:** Clasifique cada sistema como hard, firm o soft y justifique: (1) control de frenos ABS, (2) videollamada con pérdida ocasional de cuadros, (3) lectura de temperatura que ya venció y se descarta. (4) ¿Por qué un SO de escritorio no sirve para (1)? ==Resuelva.==
**Solución:**
- (1) **Hard**: un retraso puede causar un **accidente**
- (2) **Soft**: perder cuadros solo **degrada la calidad**
- (3) **Firm**: el dato vencido **ya no sirve**, sin daño grave
- (4) No **garantiza tiempos**: prioriza el **promedio**, no el **peor caso**

### Resumen para el examen
- **Tiempo real:** corrección = resultado **correcto + a tiempo**
- **Hard / firm / soft** según la gravedad de perder el deadline
- Prioriza **determinismo**, no velocidad promedio
- **RTOS:** kernel, planificador, interrupciones, sincronización, memoria
> Narración: Para llevar al examen. En tiempo real la corrección es resultado correcto y a tiempo. Se clasifica en hard, firm y soft según la gravedad de perder el deadline. Prioriza el determinismo, no la velocidad promedio. Y un RTOS tiene kernel, planificador, interrupciones, sincronización y memoria.

## 02 - Software de alta calidad, modelado, time y timing
*Spec:* `specs/Sistemas informáticos en tiempo real - 02 - Software de alta calidad, modelado, time y timing.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Software de alta calidad, ==time== y timing
*Tareas · modelado · periodo · deadline · jitter*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema dos: software de alta calidad, modelado, time y timing. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Cómo un RTOS mejora la calidad del software
- Divide el sistema en **tareas concurrentes independientes**
- Cada tarea tiene **una sola responsabilidad**
- El diseño es **modular** y más fácil de **probar**
- Se agregan funciones **sin romper** las existentes
> Narración: Un RTOS mejora la calidad del software porque divide el sistema en tareas concurrentes e independientes. Cada tarea tiene una sola responsabilidad. El diseño es modular y más fácil de probar, y se agregan funciones sin romper las existentes.

### Modelado del software
**Tareas → Estados → Eventos → Flujos**
- **Tareas**: Qué trabajos existen
- **Estados**: Lista, ejecución, bloqueada
- **Eventos**: Qué los dispara
- **Flujos**: Cómo se comunican
*Se modela con diagramas de tareas, de estados y de flujo de eventos*
> Narración: Para modelar el software se identifican las tareas, sus estados, los eventos que las disparan y los flujos de comunicación entre ellas. Se usan diagramas de tareas, de estados y de flujo de eventos.

### Time vs timing
**Time (tiempo)**
- **Medir** el tiempo
- **Relojes** y **timers**
- Responde: ¿**qué hora** o cuánto pasó?
**Timing (temporización)**
- **Restricciones** temporales
- **Periodo**, **deadline**, **jitter**, **latencia**
- Responde: ¿**se cumple** a tiempo?
> Narración: Time es medir el tiempo: relojes y timers. Responde qué hora es o cuánto tiempo pasó. Timing son las restricciones temporales: periodo, deadline, jitter y latencia. Responde si el sistema cumple a tiempo.

### Parámetros de una tarea
| Símbolo | Nombre | Significado |
|---|---|---|
| **T** | Periodo | Cada cuánto se **activa** la tarea |
| **C** | Tiempo de ejecución | Cuánto **CPU** necesita (peor caso) |
| **D** | Deadline | Plazo **máximo** para terminar |
| **R** | Tiempo de respuesta | Desde la activación hasta **terminar** |

*Nota:* Condición para cumplir: R ≤ D
> Narración: Parámetros de una tarea. T es el periodo: cada cuánto se activa. C es el tiempo de ejecución en el peor caso. D es el deadline, el plazo máximo para terminar. Y R es el tiempo de respuesta, desde la activación hasta terminar. La tarea cumple si R es menor o igual que D.

### Jitter y utilización
- Cumplimiento del plazo: `R ≤ D`
- Utilización de una tarea: `U = C / T` — Fracción del CPU que consume
- Jitter: `variación del instante de inicio o de respuesta entre activaciones` — Idealmente cercano a cero
> Narración: La condición de cumplimiento es R menor o igual que D. La utilización de una tarea es C entre T, la fracción del procesador que consume. Y el jitter es la variación del instante de inicio o de respuesta entre una activación y otra. Idealmente es cercano a cero.

### Quiz: ¿Qué describe el término «timing» en tiempo real?
- a) La hora del reloj del sistema
- b) Las restricciones temporales como periodo y deadline
- c) El tamaño de la memoria
- d) La velocidad del bus
**Correcta: b** — Timing = restricciones temporales; time = medir el tiempo.

### Quiz: Una tarea cumple su plazo cuando:
- a) C > T
- b) R > D
- c) D = 0
- d) R ≤ D
**Correcta: d** — El tiempo de respuesta no debe superar el deadline.

### Quiz: El jitter es:
- a) La variación del instante de ejecución entre activaciones
- b) El periodo de la tarea
- c) El tiempo de ejecución en el peor caso
- d) El plazo máximo
**Correcta: a** — Mide cuánto varía el momento de ejecución o respuesta.

### Caso práctico
**Enunciado:** Una tarea tiene T = 50 ms, C = 10 ms y D = 40 ms. Medido en el peor caso, R = 35 ms. (1) ¿Cuál es su utilización? (2) ¿Cumple su plazo? (3) Si R sube a 45 ms, ¿qué pasa? (4) ¿Qué ventaja da dividir el sistema en tareas? ==Resuelva.==
**Solución:**
- (1) **U = C/T = 10/50 = 0,2** → usa el **20 %** del CPU
- (2) **Sí**: R = 35 ≤ D = 40
- (3) **No cumple**: 45 > 40, se **pierde el deadline**
- (4) Diseño **modular**, más fácil de **probar** y ampliar

### Resumen para el examen
- **RTOS:** tareas concurrentes e independientes → software modular
- Modelado: **tareas, estados, eventos y flujos**
- **Time** mide el tiempo; **timing** son las restricciones
- **T, C, D, R**; cumple si **R ≤ D**; **U = C/T**
> Narración: Para llevar al examen. Un RTOS divide el sistema en tareas concurrentes e independientes, lo que da software modular. Se modela con tareas, estados, eventos y flujos. Time mide el tiempo; timing son las restricciones. Y recuerda T, C, D y R: la tarea cumple si R es menor o igual que D, y la utilización es C entre T.

## 03 - Trabajos múltiples e interrupciones
*Spec:* `specs/Sistemas informáticos en tiempo real - 03 - Trabajos múltiples e interrupciones.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Trabajos múltiples e ==interrupciones==
*Concurrencia · ISR · latencia · polling*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema tres: trabajos múltiples e interrupciones. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Tipos de trabajo
| Tipo | Descripción | Ejemplo |
|---|---|---|
| **Simple** | Una sola tarea en **bucle** | Parpadear un LED |
| **Múltiple** | **Varias tareas** con plazos distintos | Leer sensor y mostrar en pantalla |
| **Complejo** | Tareas que **dependen** unas de otras y comparten recursos | Control de un robot |

*Nota:* Más tareas con plazos propios → se necesita concurrencia
> Narración: Un trabajo simple es una sola tarea en un bucle, como parpadear un LED. Un trabajo múltiple tiene varias tareas con plazos distintos, como leer un sensor y mostrar el valor en pantalla. Y un trabajo complejo tiene tareas que dependen unas de otras y comparten recursos, como el control de un robot. A más tareas con plazos propios, se necesita concurrencia.

### ¿Qué es una interrupción?
- Una **señal de hardware** que **detiene** lo que hace el CPU
- El CPU ejecuta una **rutina de servicio**, la **ISR**
- El **vector de interrupciones** guarda la **dirección** de cada ISR
- Cada interrupción tiene una **prioridad**
> Narración: Una interrupción es una señal de hardware que detiene lo que está haciendo el procesador. El procesador ejecuta entonces una rutina de servicio, la I S R. El vector de interrupciones guarda la dirección de cada I S R, y cada interrupción tiene una prioridad.

### Qué pasa cuando llega una interrupción
**Evento → Guarda contexto → ISR → Restaura → Continúa**
- **Evento**: Llega la señal
- **Guarda contexto**: Registros y PC
- **ISR**: Atiende el evento
- **Restaura**: Recupera el contexto
- **Continúa**: Sigue la tarea
*Regla de oro: la ISR debe ser corta y diferir el trabajo largo a una tarea*
> Narración: Cuando llega una interrupción: se recibe la señal, se guarda el contexto, se ejecuta la I S R, se restaura el contexto y continúa la tarea. La regla de oro es que la I S R sea corta y difiera el trabajo largo a una tarea.

### Latencia de interrupción
- Latencia de interrupción: `tiempo entre el evento y la primera instrucción de la ISR` — Incluye el tiempo con interrupciones deshabilitadas
- Efecto en la respuesta: `R = latencia + ISR + tarea diferida`
- Para reducirla: `ISR corta · secciones críticas breves · prioridades bien asignadas`
> Narración: La latencia de interrupción es el tiempo entre el evento y la primera instrucción de la I S R. Incluye el tiempo con interrupciones deshabilitadas. Afecta la respuesta total: latencia, más la I S R, más la tarea diferida. Se reduce con I S R cortas, secciones críticas breves y prioridades bien asignadas.

### Polling vs interrupciones
**Polling**
- El CPU **pregunta** una y otra vez
- **Simple** de programar
- **Desperdicia** CPU
- Respuesta **lenta** si hay muchos dispositivos
**Interrupciones**
- El dispositivo **avisa** cuando hay evento
- **Respuesta rápida**
- CPU libre para otras tareas
- Más **complejo**: contexto, prioridades
> Narración: En el polling, el procesador pregunta una y otra vez. Es simple de programar, pero desperdicia procesador y responde lento si hay muchos dispositivos. Con interrupciones, el dispositivo avisa cuando hay un evento. La respuesta es rápida y el procesador queda libre, pero es más complejo, por el contexto y las prioridades.

### Quiz: ¿Qué debe hacer una buena ISR?
- a) Ejecutar todo el procesamiento largo
- b) Ser corta y diferir el trabajo a una tarea
- c) Deshabilitar siempre las interrupciones
- d) Esperar con un bucle
**Correcta: b** — ISR corta: atiende lo urgente y deja el resto a una tarea.

### Quiz: La latencia de interrupción es el tiempo entre:
- a) Dos interrupciones consecutivas
- b) El inicio y el fin de la ISR
- c) El evento y la primera instrucción de la ISR
- d) El reinicio y el arranque del CPU
**Correcta: c** — Mide cuánto tarda en comenzar la atención del evento.

### Quiz: Una desventaja del polling es que:
- a) Desperdicia tiempo de CPU
- b) Necesita vector de interrupciones
- c) No funciona con sensores
- d) Requiere prioridades de hardware
**Correcta: a** — El CPU consulta constantemente aunque no haya eventos.

### Caso práctico
**Enunciado:** Un sistema recibe un pulso de un sensor cada 10 ms. La latencia de interrupción es 20 µs, la ISR dura 30 µs y la tarea diferida 2 ms. (1) ¿Cuál es la respuesta total? (2) ¿Cumple un deadline de 5 ms? (3) ¿Qué hacer si la ISR procesara 4 ms de cálculo? (4) ¿Polling o interrupciones? ==Resuelva.==
**Solución:**
- (1) **20 µs + 30 µs + 2 ms = 2,05 ms**
- (2) **Sí**: 2,05 ms ≤ 5 ms
- (3) **Mover el cálculo** a una tarea; la ISR queda corta
- (4) **Interrupciones**: respuesta rápida y CPU libre

### Resumen para el examen
- Trabajo **simple, múltiple, complejo**: más tareas → **concurrencia**
- **Interrupción** → ISR vía **vector**, con prioridad
- **ISR corta**; el trabajo largo, a una **tarea**
- **Latencia** = evento → primera instrucción de la ISR
- **Polling** desperdicia CPU; **interrupciones** responden rápido
> Narración: Para llevar al examen. Los trabajos pueden ser simples, múltiples o complejos, y más tareas piden concurrencia. Una interrupción ejecuta una I S R a través del vector, con prioridad. La I S R debe ser corta y diferir el trabajo largo a una tarea. La latencia va del evento a la primera instrucción de la I S R. Y el polling desperdicia procesador, mientras que las interrupciones responden rápido.

## 04 - Planificación: ejecutivo cíclico, cooperativa, Round-Robin y prioridades
*Spec:* `specs/Sistemas informáticos en tiempo real - 04 - Planificación: ejecutivo cíclico, cooperativa, Round-Robin y prioridades.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Planificación==: cíclico, Round-Robin y prioridades
*Ejecutivo cíclico · cooperativa · quantum · Rate Monotonic · EDF*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema cuatro: planificación. Ejecutivo cíclico, cooperativa, Round-Robin y prioridades. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Ejecutivo cíclico
- Un **bucle fijo** que ejecuta las tareas en **orden predefinido**
- **Ciclo mayor:** el patrón completo que se repite
- **Ciclos menores:** las ranuras de tiempo dentro del ciclo mayor
- Muy **predecible** y simple, pero **poco flexible**
> Narración: El ejecutivo cíclico es un bucle fijo que ejecuta las tareas en un orden predefinido. El ciclo mayor es el patrón completo que se repite, y los ciclos menores son las ranuras de tiempo dentro de él. Es muy predecible y simple, pero poco flexible.

### Planificación cooperativa
**Cómo funciona**
- Es **no apropiativa**
- La tarea **cede el CPU voluntariamente**
- Cambio de contexto **solo en puntos definidos**
- Menos problemas de **datos compartidos**
**Riesgo**
- Una tarea que **no cede** bloquea a todas
- El **tiempo de respuesta** depende de la tarea más larga
- Mal para **plazos estrictos**
> Narración: En la planificación cooperativa, que es no apropiativa, la tarea cede el procesador voluntariamente. El cambio de contexto ocurre solo en puntos definidos, lo que reduce problemas con datos compartidos. El riesgo es que una tarea que no cede bloquea a todas, y el tiempo de respuesta depende de la tarea más larga. Es mala para plazos estrictos.

### Round-Robin con quantum fijo
1. **1. Cola de tareas listas** — Se atienden en orden
2. **2. Ejecuta un quantum** — Tiempo fijo, por ejemplo 10 ms
3. **3. Si no termina** — Va al final de la cola
4. **4. Siguiente tarea** — Se repite el ciclo
> Narración: Round-Robin con quantum fijo. Uno: las tareas listas están en una cola y se atienden en orden. Dos: cada una ejecuta durante un quantum, un tiempo fijo. Tres: si no termina, va al final de la cola. Cuatro: pasa la siguiente tarea y se repite. Es equitativo, pero no respeta urgencias.

### Planificación por prioridades
| Algoritmo | Regla | Condición |
|---|---|---|
| **Prioridad fija** | La prioridad **no cambia** en ejecución | Simple y predecible |
| **Rate Monotonic (RM)** | **Menor periodo** = mayor prioridad | U ≤ n(2^(1/n) − 1) |
| **EDF** | Gana el **deadline más cercano** (dinámica) | U ≤ 1 |

*Nota:* U = ΣCi/Ti. Para n grande, el límite de RM tiende a 69 %
> Narración: En prioridad fija, la prioridad no cambia durante la ejecución. En Rate Monotonic, a menor periodo, mayor prioridad, y es planificable si la utilización es menor o igual que n por dos a la uno sobre n menos uno. En E D F, gana el deadline más cercano, es dinámico y es planificable si la utilización es menor o igual que uno. La utilización es la suma de C entre T de cada tarea. Para n grande, el límite de Rate Monotonic tiende a sesenta y nueve por ciento.

### Quiz: En la planificación cooperativa, el cambio de tarea ocurre cuando:
- a) El reloj lo fuerza
- b) La tarea cede el CPU voluntariamente
- c) Llega una tarea de mayor prioridad
- d) Se agota el quantum
**Correcta: b** — Es no apropiativa: la tarea decide cuándo ceder.

### Quiz: En Rate Monotonic, ¿qué tarea tiene mayor prioridad?
- a) La de mayor tiempo de ejecución
- b) La de deadline más lejano
- c) La que llegó primero
- d) La de menor periodo
**Correcta: d** — A menor periodo, mayor prioridad.

### Quiz: Con EDF, un conjunto de tareas es planificable si:
- a) U ≤ 1
- b) U ≤ 0,69
- c) U ≥ 1
- d) U = 0,5
**Correcta: a** — EDF alcanza hasta el 100 % de utilización.

### Caso práctico
**Enunciado:** Tres tareas (C, T en ms): A (1, 4), B (2, 8), C (1, 5). (1) Calcule U. (2) ¿Pasa la prueba de RM con n = 3 (límite ≈ 0,78)? (3) ¿Pasa con EDF? (4) ¿Qué prioridad tiene cada una en RM? ==Resuelva.==
**Solución:**
- (1) U = 1/4 + 2/8 + 1/5 = 0,25 + 0,25 + 0,20 = **0,70**
- (2) **Sí**: 0,70 ≤ 0,78 → planificable con RM
- (3) **Sí**: 0,70 ≤ 1 → planificable con EDF
- (4) **A (T=4)** más alta, luego **C (T=5)**, luego **B (T=8)**

### Resumen para el examen
- **Ejecutivo cíclico:** ciclo mayor + ciclos menores, predecible
- **Cooperativa:** la tarea cede; una tarea mala bloquea a todas
- **Round-Robin:** quantum fijo, equitativo pero sin urgencias
- **RM:** menor periodo = mayor prioridad; **U ≤ n(2^(1/n)−1)**
- **EDF:** deadline más cercano; **U ≤ 1**
> Narración: Para llevar al examen. El ejecutivo cíclico tiene ciclo mayor y ciclos menores, y es predecible. En la cooperativa la tarea cede, y una tarea mala bloquea a todas. Round-Robin usa quantum fijo: es equitativo, pero no respeta urgencias. Rate Monotonic da mayor prioridad al menor periodo, con la cota n por dos a la uno sobre n menos uno. Y E D F elige el deadline más cercano, con utilización menor o igual que uno.

## 05 - Scheduling apropiativo, TCB y el tick
*Spec:* `specs/Sistemas informáticos en tiempo real - 05 - Scheduling apropiativo, TCB y el tick.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Scheduling ==apropiativo==, TCB y el tick
*Preemptive · colas · estados · contexto · quantum*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema cinco: scheduling apropiativo, T C B y el tick. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Apropiativo vs cooperativo
**Apropiativo (preemptive)**
- Una tarea de **mayor prioridad** desaloja **de inmediato** a la que corre
- El **kernel** decide el cambio
- **Mejor respuesta** a eventos urgentes
- Exige **proteger datos compartidos**
**Cooperativo**
- La tarea **cede** el CPU por voluntad propia
- Cambio solo en **puntos definidos**
- Una tarea que no cede **bloquea** a las demás
> Narración: En el scheduling apropiativo, una tarea de mayor prioridad desaloja de inmediato a la que corre. El kernel decide el cambio, la respuesta a eventos urgentes es mejor, pero hay que proteger los datos compartidos. En el cooperativo, la tarea cede el procesador por voluntad propia, y una tarea que no cede bloquea a las demás.

### Estados de una tarea
**Lista → Ejecutando → Bloqueada → Suspendida**
- **Lista**: Espera el CPU
- **Ejecutando**: Tiene el CPU
- **Bloqueada**: Espera evento o tiempo
- **Suspendida**: Detenida a propósito
*Lista ↔ Ejecutando por el planificador · Ejecutando → Bloqueada al esperar · Bloqueada → Lista al llegar el evento*
> Narración: Una tarea puede estar lista, esperando el procesador; ejecutando, con el procesador; bloqueada, esperando un evento o un tiempo; o suspendida, detenida a propósito. El planificador mueve las tareas entre lista y ejecutando. Al esperar, pasan a bloqueada, y al llegar el evento, vuelven a lista.

### Uso de colas
- **Cola de listas:** ordenada por **prioridad**
- El planificador toma la **primera** de la cola de listas
- **Cola de bloqueadas:** espera de eventos o de un **retardo**
- Al cumplirse la espera, la tarea pasa a la cola de **listas**
> Narración: La cola de listas está ordenada por prioridad, y el planificador toma la primera. La cola de bloqueadas guarda las tareas que esperan eventos o un retardo. Al cumplirse la espera, la tarea pasa a la cola de listas.

### Bloque de control de tareas (TCB)
| Campo | Para qué sirve |
|---|---|
| **Identificador y nombre** | Distinguir la tarea |
| **Prioridad** | Orden de planificación |
| **Estado** | Lista, ejecutando, bloqueada o suspendida |
| **Puntero de pila** | Dónde guardó su **contexto** |
| **Contexto** | Registros y contador de programa |

*Nota:* El TCB (descriptor) permite guardar y restaurar la tarea en un cambio de contexto
> Narración: El bloque de control de tareas, o T C B, también llamado descriptor, guarda el identificador, la prioridad, el estado, el puntero de pila y el contexto, que son los registros y el contador de programa. Gracias a él se guarda y restaura la tarea en un cambio de contexto.

### El tick y el quantum
- Tick: `interrupción periódica del temporizador` — Ejemplo: 1 ms. Cuenta el tiempo y despierta al planificador
- Quantum: `quantum = N ticks` — Tiempo máximo antes de ceder entre tareas de igual prioridad
- Respuesta: `mayor prioridad → menor tiempo de respuesta` — Las de baja prioridad esperan más y sufren más interferencia
> Narración: El tick es una interrupción periódica del temporizador, por ejemplo cada milisegundo. Cuenta el tiempo y despierta al planificador. El quantum es un número de ticks: el tiempo máximo antes de ceder entre tareas de igual prioridad. Y a mayor prioridad, menor tiempo de respuesta: las de baja prioridad esperan más.

### Quiz: En un scheduler apropiativo, cuando una tarea de mayor prioridad queda lista:
- a) Espera a que termine la actual
- b) Desaloja de inmediato a la que corre
- c) Se pone en la cola de bloqueadas
- d) Se suspende
**Correcta: b** — Preempt: la de mayor prioridad toma el CPU enseguida.

### Quiz: ¿Cuál de estos datos NO guarda normalmente el TCB?
- a) Prioridad
- b) Puntero de pila
- c) Estado
- d) Código fuente de la tarea
**Correcta: d** — El TCB guarda datos de control, no el código fuente.

### Quiz: El tick del sistema es:
- a) Una interrupción periódica del temporizador
- b) Un error de la tarea
- c) La prioridad más alta
- d) Una cola de bloqueadas
**Correcta: a** — Marca el paso del tiempo y activa al planificador.

### Caso práctico
**Enunciado:** Tick = 1 ms. La tarea A (alta prioridad) llama a un retardo de 5 ticks; B (media) y C (baja) están listas. (1) ¿Quién corre cuando A se bloquea? (2) ¿Qué pasa a los 5 ms? (3) ¿Qué datos se guardan al desalojar a B? (4) ¿Dónde está A durante el retardo? ==Resuelva.==
**Solución:**
- (1) **B**: la de mayor prioridad en la cola de listas
- (2) A **vuelve a lista** y, al ser mayor, **desaloja a B**
- (3) **Contexto** de B (registros, PC) en su **pila**, referenciado por su **TCB**
- (4) En la **cola de bloqueadas**, hasta cumplir el retardo

### Resumen para el examen
- **Apropiativo:** la mayor prioridad **desaloja** de inmediato
- Estados: **lista, ejecutando, bloqueada, suspendida**
- **TCB:** prioridad, estado, puntero de pila, contexto
- **Tick:** interrupción periódica; **quantum** = N ticks
- A mayor prioridad, **menor tiempo de respuesta**
> Narración: Para llevar al examen. En el apropiativo, la mayor prioridad desaloja de inmediato. Los estados son lista, ejecutando, bloqueada y suspendida. El T C B guarda prioridad, estado, puntero de pila y contexto. El tick es una interrupción periódica y el quantum son N ticks. Y a mayor prioridad, menor tiempo de respuesta.

## 06 - Recursos compartidos: exclusión mutua, semáforos, mutex y monitores
*Spec:* `specs/Sistemas informáticos en tiempo real - 06 - Recursos compartidos: exclusión mutua, semáforos, mutex y monitores.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Recursos compartidos: ==exclusión mutua==
*Sección crítica · semáforos · mutex · monitores*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema seis: recursos compartidos, exclusión mutua, semáforos, mutex y monitores. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Sección crítica y condición de carrera
- **Recurso compartido:** variable, buffer o periférico usado por **varias tareas**
- **Sección crítica:** código que accede a ese recurso
- **Condición de carrera:** el resultado **depende del orden** de ejecución
- **Exclusión mutua:** solo **una tarea a la vez** en la sección crítica
> Narración: Un recurso compartido es una variable, un buffer o un periférico usado por varias tareas. La sección crítica es el código que accede a él. Hay condición de carrera cuando el resultado depende del orden de ejecución. Y la exclusión mutua garantiza que solo una tarea a la vez esté en la sección crítica.

### Ejemplo de condición de carrera: contador++
1. **1. Tarea A lee contador = 5**
2. **2. Llega una interrupción y entra B**
3. **3. B lee 5, suma 1 y escribe 6**
4. **4. A retoma, suma 1 sobre su 5 y escribe 6**
5. **Resultado: 6 en vez de 7** — Se perdió una actualización
> Narración: Ejemplo con contador más más. La tarea A lee cinco. Llega una interrupción y entra B. B lee cinco, suma uno y escribe seis. A retoma, suma uno sobre su cinco y escribe seis. El resultado es seis en vez de siete: se perdió una actualización.

### Semáforos
**Binario**
- Valor **0 o 1**
- Protege un **único recurso**
- Puede liberarlo **otra tarea** distinta a la que lo tomó
**Contador**
- Valor **0 a N**
- Controla **N recursos idénticos**
- Ejemplo: **pool de 3 buffers**
> Narración: El semáforo binario toma valor cero o uno y protege un único recurso. Puede liberarlo otra tarea distinta a la que lo tomó. El semáforo contador toma valores de cero a N y controla N recursos idénticos, por ejemplo un pool de tres buffers.

### Operaciones y mecanismos
| Mecanismo | Cómo funciona | Nota |
|---|---|---|
| **wait / P** | Si el valor > 0, lo **decrementa**; si es 0, la tarea se **bloquea** | Pedir el recurso |
| **signal / V** | **Incrementa** el valor y despierta a una tarea en espera | Liberar el recurso |
| **Mutex** | Tiene **dueño**: solo quien lo toma lo libera | Para **exclusión mutua** |
| **Monitor** | Encapsula **datos + procedimientos** con acceso exclusivo | Más seguro y ordenado |
| **Deshabilitar interrupciones** | Nada interrumpe la sección crítica | Solo para secciones **muy cortas** |

*Nota:* Semáforo = señalización · Mutex = exclusión con dueño
> Narración: Wait, o P, decrementa el valor si es mayor que cero; si es cero, la tarea se bloquea. Signal, o V, incrementa el valor y despierta a una tarea en espera. El mutex tiene dueño: solo quien lo toma lo libera, y sirve para exclusión mutua. El monitor encapsula datos y procedimientos con acceso exclusivo. Y deshabilitar interrupciones sirve solo para secciones muy cortas, porque aumenta la latencia. Resumen: semáforo es señalización; mutex es exclusión con dueño.

### Quiz: La condición de carrera ocurre cuando:
- a) Dos tareas tienen distinta prioridad
- b) El resultado depende del orden de ejecución sobre un recurso compartido
- c) El quantum es muy largo
- d) Una tarea termina antes de su deadline
**Correcta: b** — El acceso sin protección hace que el orden altere el resultado.

### Quiz: ¿Qué diferencia a un mutex de un semáforo binario?
- a) El mutex tiene dueño: solo quien lo toma lo libera
- b) El mutex cuenta hasta N
- c) El mutex no bloquea tareas
- d) El mutex solo existe en hardware
**Correcta: a** — La propiedad del dueño es la diferencia clave.

### Quiz: Para controlar 3 buffers idénticos se usa:
- a) Un mutex
- b) Un semáforo binario
- c) Deshabilitar interrupciones
- d) Un semáforo contador inicializado en 3
**Correcta: d** — El contador lleva la cuenta de los recursos libres.

### Caso práctico
**Enunciado:** Dos tareas incrementan una variable global «ventas» y a veces se pierden registros. (1) ¿Qué problema ocurre? (2) ¿Qué mecanismo usaría y cómo? (3) ¿Cuándo bastaría deshabilitar interrupciones? (4) ¿Qué semáforo para un pool de 5 conexiones? ==Resuelva.==
**Solución:**
- (1) **Condición de carrera** en una **sección crítica** sin proteger
- (2) **Mutex**: tomarlo antes del incremento y **liberarlo** después
- (3) Si la sección es **muy corta** y no hay otro recurso involucrado
- (4) **Semáforo contador** inicializado en **5**

### Resumen para el examen
- **Sección crítica** + **exclusión mutua** evitan condiciones de carrera
- **Semáforo:** binario (0/1) o contador (0..N); **wait/P** y **signal/V**
- **Mutex:** tiene **dueño**; el semáforo sirve para **señalizar**
- **Monitor:** datos + procedimientos con acceso exclusivo
- Deshabilitar interrupciones: **solo secciones muy cortas**
> Narración: Para llevar al examen. La sección crítica y la exclusión mutua evitan condiciones de carrera. El semáforo puede ser binario o contador, con wait y signal. El mutex tiene dueño, y el semáforo sirve para señalizar. El monitor encapsula datos y procedimientos con acceso exclusivo. Y deshabilitar interrupciones solo es válido en secciones muy cortas.

## 07 - Deadlock, bloqueo de tareas e inversión de prioridad
*Spec:* `specs/Sistemas informáticos en tiempo real - 07 - Deadlock, bloqueo de tareas e inversión de prioridad.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Deadlock== e inversión de prioridad
*Condiciones de Coffman · prevención · herencia y techo de prioridad*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema siete: deadlock, bloqueo de tareas e inversión de prioridad. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un deadlock?
- Dos o más tareas **se bloquean para siempre**
- Cada una **espera un recurso** que tiene la otra
- Ninguna avanza: se pierden **todos los deadlines** involucrados
- Ejemplo: A tiene el recurso 1 y pide el 2; B tiene el 2 y pide el 1
> Narración: Un deadlock ocurre cuando dos o más tareas se bloquean para siempre. Cada una espera un recurso que tiene la otra. Ninguna avanza y se pierden todos los deadlines involucrados. Por ejemplo: A tiene el recurso uno y pide el dos; B tiene el dos y pide el uno.

### Condiciones de Coffman (se dan las 4 a la vez)
| Condición | Significado | Cómo romperla |
|---|---|---|
| **Exclusión mutua** | El recurso lo usa **una sola tarea** | Recursos compartibles |
| **Retención y espera** | Tiene un recurso y **pide otro** | Pedir **todo a la vez** |
| **No apropiación** | No se le **quita** el recurso a la fuerza | Permitir **quitar** o usar **timeouts** |
| **Espera circular** | Cadena **cerrada** de tareas esperándose | **Orden global** de recursos |

*Nota:* Basta romper UNA condición para prevenir el deadlock
> Narración: Las cuatro condiciones de Coffman se dan a la vez. Exclusión mutua: el recurso lo usa una sola tarea. Retención y espera: la tarea tiene un recurso y pide otro. No apropiación: no se le quita el recurso a la fuerza. Y espera circular: una cadena cerrada de tareas esperándose. Basta romper una para prevenir el deadlock: pedir todo a la vez, usar timeouts, o fijar un orden global de recursos.

### Inversión de prioridad
**Baja (L) → Alta (H) → Media (M) → H espera**
- **Baja (L)**: Toma el mutex
- **Alta (H)**: Pide el mutex y se bloquea
- **Media (M)**: Desaloja a L
- **H espera**: Bloqueada por M, de menor prioridad
*Caso real: Mars Pathfinder (1997) se reiniciaba por inversión de prioridad*
> Narración: Inversión de prioridad. La tarea de baja prioridad toma el mutex. La de alta prioridad lo pide y se bloquea. Entonces la de prioridad media desaloja a la baja, y la alta queda esperando, bloqueada indirectamente por una tarea de menor prioridad. Un caso real fue el Mars Pathfinder, en mil novecientos noventa y siete, que se reiniciaba por este problema.

### Soluciones a la inversión de prioridad
**Herencia de prioridad**
- L **hereda la prioridad de H** mientras tiene el mutex
- M **ya no puede desalojar** a L
- Al liberar, L **vuelve a su prioridad**
**Techo de prioridad (ceiling)**
- Cada recurso tiene un **techo**: la prioridad máxima de quien lo usa
- Quien toma el recurso **sube al techo**
- También **previene el deadlock**
> Narración: En la herencia de prioridad, la tarea baja hereda la prioridad de la alta mientras tiene el mutex. Así la media ya no puede desalojarla, y al liberar vuelve a su prioridad. En el techo de prioridad, cada recurso tiene un techo: la prioridad máxima de quien lo usa. Quien toma el recurso sube al techo. Además previene el deadlock.

### Quiz: ¿Cuál NO es una condición de Coffman para el deadlock?
- a) Exclusión mutua
- b) Espera circular
- c) Retención y espera
- d) Herencia de prioridad
**Correcta: d** — La herencia de prioridad es una solución, no una condición.

### Quiz: Un orden global para pedir los recursos previene:
- a) La espera circular
- b) La exclusión mutua
- c) La latencia de interrupción
- d) El quantum
**Correcta: a** — Si todos piden en el mismo orden, no se cierra el ciclo.

### Quiz: En la inversión de prioridad, la tarea de alta prioridad espera porque:
- a) Tiene el quantum agotado
- b) Una tarea media desaloja a la baja que tiene el mutex
- c) Está suspendida
- d) No tiene TCB
**Correcta: b** — La media retrasa a la baja, y la alta queda esperando.

### Caso práctico
**Enunciado:** El sistema se reinicia por el watchdog. L (baja) toma el mutex del bus, H (alta) lo pide y se bloquea, y M (media) corre sin parar. (1) ¿Qué problema es? (2) ¿Por qué se pierde el deadline de H? (3) Proponga una solución. (4) Si A y B piden los recursos R1 y R2 en orden opuesto, ¿qué riesgo hay y cómo se previene? ==Resuelva.==
**Solución:**
- (1) **Inversión de prioridad**
- (2) H espera a L, y **M desaloja a L**: H queda **bloqueada por una tarea de menor prioridad**
- (3) **Herencia de prioridad** (o **techo de prioridad**) en el mutex
- (4) **Deadlock** por **espera circular** → **orden global**: todos piden R1 y luego R2

### Resumen para el examen
- **Deadlock:** tareas bloqueadas para siempre esperándose
- **Coffman:** exclusión mutua, retención y espera, no apropiación, espera circular
- **Prevención:** orden global, pedir todo a la vez, timeouts
- **Inversión de prioridad:** la alta espera por una media (Mars Pathfinder)
- **Soluciones:** herencia o techo de prioridad
> Narración: Para llevar al examen. El deadlock deja tareas bloqueadas para siempre. Las condiciones de Coffman son exclusión mutua, retención y espera, no apropiación y espera circular. Se previene con orden global, pidiendo todo a la vez o con timeouts. La inversión de prioridad hace que la alta espere por una media, como en el Mars Pathfinder. Y se resuelve con herencia o techo de prioridad.

## 08 - Comunicación y sincronización entre tareas
*Spec:* `specs/Sistemas informáticos en tiempo real - 08 - Comunicación y sincronización entre tareas.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Comunicación== y sincronización entre tareas
*Colas · mailbox · event flags · productor-consumidor*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema ocho: comunicación y sincronización entre tareas. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Coordinación, sincronización y comunicación
| Concepto | Qué resuelve | Ejemplo |
|---|---|---|
| **Comunicación** | **Pasar datos** de una tarea a otra | Sensor envía una lectura |
| **Sincronización** | **Ordenar en el tiempo**: esperar un evento | La tarea espera a que llegue un dato |
| **Coordinación** | **Organizar** quién hace qué y cuándo | Pasos de un proceso en orden |

*Nota:* Las tareas rara vez trabajan solas: interactúan
> Narración: Comunicación es pasar datos de una tarea a otra, por ejemplo un sensor que envía una lectura. Sincronización es ordenar en el tiempo, esperando un evento. Y coordinación es organizar quién hace qué y cuándo. Las tareas rara vez trabajan solas: interactúan.

### Mecanismos de comunicación
| Mecanismo | Qué transporta | Característica |
|---|---|---|
| **Cola de mensajes** | Varios mensajes | **FIFO**, con capacidad limitada |
| **Mailbox (buzón)** | Un mensaje | Se **sobrescribe** o se espera |
| **Pipe (tubería)** | Flujo de bytes | Lectura y escritura continuas |
| **Event flags** | Banderas de bits | Señalan **eventos**, sin datos |
| **Señal** | Notificación simple | Avisa que algo ocurrió |

*Nota:* Datos → colas, mailbox, pipes · Solo avisar → event flags y señales
> Narración: La cola de mensajes transporta varios mensajes en orden FIFO, con capacidad limitada. El mailbox o buzón guarda un mensaje. El pipe transporta un flujo de bytes. Los event flags son banderas de bits que señalan eventos, sin datos. Y la señal es una notificación simple. Para datos se usan colas, mailbox y pipes; para solo avisar, event flags y señales.

### Síncrona vs asíncrona
**Síncrona (rendezvous)**
- Emisor y receptor **se esperan** mutuamente
- **Sin buffer** intermedio
- Garantiza que el dato **fue recibido**
- Puede **bloquear** al emisor
**Asíncrona (con buffer)**
- El emisor **deja el mensaje** y sigue
- Usa **cola o buffer**
- **Desacopla** los ritmos de las tareas
- Riesgo de **desbordamiento** si el buffer se llena
> Narración: En la comunicación síncrona, o rendezvous, emisor y receptor se esperan mutuamente, sin buffer intermedio. Garantiza que el dato fue recibido, pero puede bloquear al emisor. En la asíncrona, el emisor deja el mensaje y sigue, usando una cola o buffer. Desacopla los ritmos de las tareas, pero hay riesgo de desbordamiento si el buffer se llena.

### Productor–consumidor con ISR
**ISR (productor) → Cola → Tarea (consumidor)**
- **ISR (productor)**: Recibe el dato y lo encola
- **Cola**: Buffer FIFO
- **Tarea (consumidor)**: Despierta y procesa
*La ISR no se bloquea: usa operaciones no bloqueantes y la tarea procesa con calma*
> Narración: En productor consumidor, la I S R recibe el dato y lo encola. La cola es un buffer FIFO. Y la tarea consumidora despierta y procesa. La I S R no se bloquea: usa operaciones no bloqueantes, y la tarea procesa con calma.

### Quiz: ¿Qué mecanismo sirve para señalar un evento sin transportar datos?
- a) Cola de mensajes
- b) Pipe
- c) Event flags
- d) Mailbox
**Correcta: c** — Los event flags son banderas que indican que algo ocurrió.

### Quiz: En el rendezvous (comunicación síncrona):
- a) Hay un buffer grande intermedio
- b) El emisor nunca espera
- c) Emisor y receptor se esperan mutuamente
- d) Solo se usan interrupciones
**Correcta: c** — Ambos deben encontrarse para intercambiar el dato.

### Quiz: Una cola de mensajes entrega los datos en orden:
- a) Aleatorio
- b) LIFO
- c) Por tamaño
- d) FIFO
**Correcta: d** — El primero que entra es el primero que sale.

### Caso práctico
**Enunciado:** Una ISR recibe bytes de un sensor cada 2 ms; una tarea los procesa en 5 ms por mensaje. (1) ¿Qué mecanismo usaría entre ambas? (2) ¿Qué pasa con el buffer a largo plazo? (3) ¿Cómo evitar el desbordamiento? (4) ¿Qué event flag usaría para avisar «lote completo»? ==Resuelva.==
**Solución:**
- (1) **Cola de mensajes** asíncrona (productor ISR → consumidor tarea)
- (2) Llegan **cada 2 ms** pero se procesan **cada 5 ms** → la cola **se llena**
- (3) **Acelerar** el consumidor, **agrupar** mensajes o **descartar/avisar** al llenarse
- (4) Un **bit del event flag** que la tarea espera, activado al completar el lote

### Resumen para el examen
- **Comunicación** = datos · **sincronización** = esperar eventos · **coordinación** = organizar
- Mecanismos: **cola, mailbox, pipe, event flags, señales**
- **Síncrona (rendezvous)** sin buffer · **asíncrona** con buffer
- **Productor–consumidor:** ISR encola, tarea procesa
> Narración: Para llevar al examen. Comunicación es pasar datos, sincronización es esperar eventos y coordinación es organizar. Los mecanismos son cola, mailbox, pipe, event flags y señales. La síncrona, o rendezvous, no usa buffer; la asíncrona sí. Y en productor consumidor, la I S R encola y la tarea procesa.

## 09 - Administración de memoria en sistemas de tiempo real
*Spec:* `specs/Sistemas informáticos en tiempo real - 09 - Administración de memoria en sistemas de tiempo real.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Administración de ==memoria== en tiempo real
*RAM y Flash · pila · malloc · pools · MPU*
<sub>Repaso privados · Sistemas informáticos en tiempo real</sub>
> Narración: Repaso de sistemas informáticos en tiempo real. Tema nueve: administración de memoria en sistemas de tiempo real. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Tipos de memoria en un sistema embebido
| Memoria | Característica | Qué guarda |
|---|---|---|
| **RAM** | **Volátil**, rápida | Variables, pilas, buffers |
| **ROM / Flash** | **No volátil** | Código y constantes |
| **Pila (stack)** | Una **por tarea** | Variables locales y contexto |
| **Heap** | Memoria **dinámica** | Bloques pedidos en ejecución |

*Nota:* Los microcontroladores tienen poca RAM: se planifica con cuidado
> Narración: La RAM es volátil y rápida, y guarda variables, pilas y buffers. La ROM o Flash es no volátil y guarda el código y las constantes. Cada tarea tiene su propia pila, con variables locales y contexto. Y el heap es la memoria dinámica, con bloques pedidos en ejecución. Los microcontroladores tienen poca RAM, así que se planifica con cuidado.

### Memoria estática vs dinámica
**Estática**
- Se reserva **en compilación**
- Tiempo **determinista**
- **Sin fragmentación**
- Recomendada en **tiempo real duro**
**Dinámica (malloc/free)**
- Se pide **en ejecución**
- Tiempo **no determinista**
- Puede **fragmentarse** y fallar
- Evitar en secciones **críticas**
> Narración: La memoria estática se reserva en compilación, tiene tiempo determinista, no se fragmenta, y es la recomendada en tiempo real duro. La dinámica, con malloc y free, se pide en ejecución. Su tiempo no es determinista, puede fragmentarse y fallar, y hay que evitarla en secciones críticas.

### Cómo se fragmenta el heap
1. **1. Se asignan bloques A, B y C**
2. **2. Se libera B** — Queda un hueco en medio
3. **3. Se pide un bloque grande**
4. **4. No cabe en el hueco** — Hay memoria libre, pero no contigua
5. **Resultado: malloc falla** — Fragmentación externa
> Narración: Cómo se fragmenta el heap. Se asignan los bloques A, B y C. Se libera B y queda un hueco en medio. Se pide un bloque grande, y no cabe en el hueco. Hay memoria libre, pero no contigua. El resultado es que malloc falla: es la fragmentación externa.

### Pools de bloques de tamaño fijo
**Pool → Pedir → Usar → Devolver**
- **Pool**: N bloques del mismo tamaño
- **Pedir**: Toma un bloque libre
- **Usar**: La tarea lo utiliza
- **Devolver**: Regresa al pool
*Asignar y liberar toma un tiempo constante y no fragmenta: es determinista*
> Narración: Un pool tiene N bloques del mismo tamaño. La tarea pide un bloque libre, lo usa y lo devuelve al pool. Asignar y liberar toma un tiempo constante y no fragmenta, así que es determinista.

### Protección y control de memoria
- **MPU:** unidad de protección de memoria que **aísla** regiones por tarea
- Una tarea que invade memoria ajena provoca una **falla controlada**
- **Desbordamiento de pila:** la pila crece más de lo reservado
- Se previene con **pilas bien dimensionadas** y **verificación en ejecución**
> Narración: La M P U, unidad de protección de memoria, aísla regiones por tarea. Una tarea que invade memoria ajena provoca una falla controlada. El desbordamiento de pila ocurre cuando la pila crece más de lo reservado. Se previene con pilas bien dimensionadas y verificación en ejecución.

### Quiz: ¿Por qué se evita malloc en tiempo real duro?
- a) Usa demasiada Flash
- b) Su tiempo no es determinista y puede fragmentar
- c) No funciona con tareas
- d) Solo sirve para ROM
**Correcta: b** — El tiempo de asignación varía y puede fallar por fragmentación.

### Quiz: Un pool de bloques de tamaño fijo ofrece:
- a) Asignación con tiempo constante y sin fragmentación
- b) Memoria infinita
- c) Bloques de cualquier tamaño
- d) Menos velocidad que malloc
**Correcta: a** — Siempre se entrega un bloque del mismo tamaño en tiempo constante.

### Quiz: ¿Dónde se guardan normalmente las variables locales de una tarea?
- a) En la Flash
- b) En la ROM
- c) En el registro de interrupciones
- d) En la pila de la tarea
**Correcta: d** — Cada tarea tiene su propia pila para variables locales y contexto.

### Caso práctico
**Enunciado:** Un sistema con 20 KB de RAM corre 4 tareas con pilas de 2 KB cada una y un heap con malloc para mensajes de distinto tamaño. Tras horas de uso, malloc falla pese a tener memoria libre. (1) ¿Cuánta RAM ocupan las pilas? (2) ¿Qué causa el fallo? (3) ¿Qué solución propone? (4) ¿Cómo detectaría un desbordamiento de pila? ==Resuelva.==
**Solución:**
- (1) **4 × 2 KB = 8 KB** de los 20 KB (queda 12 KB para el resto)
- (2) **Fragmentación** del heap: hay memoria libre, pero **no contigua**
- (3) **Pools** de bloques de tamaño fijo para los mensajes
- (4) **Marca (canary)** en el fondo de la pila o **MPU** que detecte la invasión

### Resumen para el examen
- **RAM** volátil · **Flash/ROM** guarda código · **pila por tarea**
- **Estática:** determinista · **dinámica (malloc):** no determinista y fragmenta
- **Pools de tamaño fijo:** asignación en tiempo constante
- **MPU** protege regiones · vigilar el **desbordamiento de pila**
> Narración: Para llevar al examen. La RAM es volátil, la Flash guarda el código y cada tarea tiene su pila. La memoria estática es determinista; la dinámica con malloc no lo es y fragmenta. Los pools de tamaño fijo asignan en tiempo constante. Y la M P U protege regiones, mientras se vigila el desbordamiento de pila.

