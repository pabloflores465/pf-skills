# Sistemas operativos

Videos: 8. Nombre en las specs: Sistemas operativos.

## 01 - Introducción a los sistemas operativos, servicios, interfaz y llamadas al sistema
*Spec:* `specs/Sistemas operativos - 01 - Introducción a los sistemas operativos, servicios, interfaz y llamadas al sistema.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Introducción a los sistemas operativos
*Metas, servicios, interfaz de usuario y llamadas al sistema*
<sub>Sistemas operativos · Tema 1</sub>
> Narración: En este video vemos qué es un sistema operativo, sus metas, los servicios que ofrece, la interfaz de usuario y las llamadas al sistema.

### Abstracción y metas
**Qué es un SO**
- **Intermediario** entre el usuario y el hardware
- **Abstrae** el hardware: ofrece archivos, procesos y memoria
- Administra y **asigna recursos**: CPU, memoria, E/S
- El **kernel** es el núcleo que siempre está en ejecución
**Metas**
- **Comodidad**: facilitar el uso del computador
- **Eficiencia**: usar bien el hardware
- **Protección** y seguridad entre usuarios y procesos
- Permitir **desarrollar** programas sin conocer el hardware
> Narración: Un sistema operativo es el intermediario entre el usuario y el hardware. Abstrae el hardware, ofreciendo archivos, procesos y memoria, y asigna recursos como la C P U, la memoria y la entrada salida. El kernel es el núcleo que siempre está en ejecución. Sus metas son la comodidad, que facilita el uso del computador; la eficiencia, que aprovecha bien el hardware; la protección y seguridad entre usuarios y procesos; y permitir desarrollar programas sin conocer el hardware.

### Servicios que ofrece un SO
| Servicio | Qué hace |
|---|---|
| **Ejecución de programas** | Cargar y ejecutar programas |
| **Operaciones de E/S** | Acceso a dispositivos |
| **Sistema de archivos** | Crear, leer y borrar archivos |
| **Comunicación** | Entre procesos, local o por red |
| **Detección de errores** | Fallas de CPU, memoria o dispositivos |

*Nota:* Además: asignación de recursos, contabilidad y protección
> Narración: Los servicios que ofrece. Ejecución de programas: cargar y ejecutar. Operaciones de entrada salida: acceso a dispositivos. Sistema de archivos: crear, leer y borrar archivos. Comunicación entre procesos, local o por red. Y detección de errores en la C P U, la memoria o los dispositivos. Además están la asignación de recursos, la contabilidad y la protección.

### Interfaz de usuario y llamadas al sistema
**Interfaz de usuario**
- **Línea de comandos** (shell)
- **Gráfica** (GUI): ventanas e íconos
- **Por lotes** (batch): scripts de comandos
- Es la forma en que el usuario **interactúa** con el SO
**Llamadas al sistema**
- Interfaz entre un **programa** y el **kernel**
- Cambian de **modo usuario** a **modo kernel**
- Tipos: control de procesos, archivos, dispositivos, información y comunicación
- Se usan por medio de una **API** (ej.: `open`, `read`, `fork`)
> Narración: La interfaz de usuario puede ser de línea de comandos, con un shell; gráfica, con ventanas e íconos; o por lotes, con scripts de comandos. Las llamadas al sistema son la interfaz entre un programa y el kernel. Cambian de modo usuario a modo kernel. Sus tipos son control de procesos, archivos, dispositivos, información y comunicación, y se usan mediante una A P I, como open, read o fork.

### Quiz: El componente que siempre está en ejecución y controla el hardware es:
- a) El shell
- b) El kernel
- c) El compilador
- d) El editor
**Correcta: b** — Es el núcleo del sistema operativo.

### Quiz: Un programa pide al SO abrir un archivo mediante:
- a) Un virus
- b) Una hoja de cálculo
- c) Un compilador
- d) Una llamada al sistema
**Correcta: d** — Las llamadas al sistema son la puerta al kernel.

### Quiz: La interfaz de usuario con ventanas e íconos es:
- a) Gráfica (GUI)
- b) Por lotes
- c) De línea de comandos
- d) Un servicio de red
**Correcta: a** — GUI = Graphical User Interface.

### Caso práctico
**Enunciado:** Un programa en C necesita crear un proceso hijo, leer un archivo y mostrar el resultado. (a) ¿Qué servicios del SO usa? (b) ¿Qué tipo de llamadas al sistema aparecen? (c) ¿Qué cambia cuando entra en modo kernel? (d) ¿Qué meta del SO se cumple al evitar que un proceso lea la memoria de otro?
**Solución:**
- Servicios: **ejecución de programas**, **sistema de archivos** y **operaciones de E/S**
- Llamadas: **control de procesos** (`fork`), **archivos** (`open`, `read`) y **escritura** (`write`)
- Modo kernel: el código puede acceder a **instrucciones privilegiadas** y al hardware
- Al volver, se regresa al **modo usuario**
- Meta cumplida: **protección** entre procesos

### Resumen para el examen
- SO = **intermediario** que **abstrae** y asigna recursos
- Metas: **comodidad, eficiencia, protección**
- Servicios: **ejecución, E/S, archivos, comunicación, errores**
- Interfaz: **CLI, GUI, batch**
- **Llamadas al sistema**: de modo usuario a **modo kernel**
> Narración: Para llevar al examen: el sistema operativo es el intermediario que abstrae el hardware y asigna recursos. Sus metas son comodidad, eficiencia y protección. Ofrece servicios de ejecución, entrada salida, archivos, comunicación y detección de errores. La interfaz puede ser de línea de comandos, gráfica o por lotes. Y las llamadas al sistema pasan de modo usuario a modo kernel.

## 02 - Procesos, concepto, estados y planificación de CPU
*Spec:* `specs/Sistemas operativos - 02 - Procesos, concepto, estados y planificación de CPU.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Procesos: estados y planificación de CPU
*De proceso a algoritmo de planificación y tiempo de espera*
<sub>Sistemas operativos · Tema 2</sub>
> Narración: En este video vemos qué es un proceso, sus estados, y los algoritmos de planificación de C P U: primero en llegar, trabajo más corto primero, Round Robin y prioridades, con un cálculo del tiempo promedio de espera.

### Programa vs proceso
**Proceso**
- **Programa en ejecución**
- Tiene **código, datos, pila y heap**
- Registros y **contador de programa**
- Se describe en un **PCB** (bloque de control del proceso)
**Programa**
- Entidad **pasiva**: archivo en disco
- Se vuelve **proceso** al cargarse en memoria
- Un programa puede tener **varios procesos**
- El SO crea procesos con `fork` y los termina con `exit`
> Narración: Un proceso es un programa en ejecución. Tiene código, datos, pila y heap, registros y contador de programa, y se describe en un P C B, el bloque de control del proceso. Un programa es una entidad pasiva: un archivo en disco. Se vuelve proceso al cargarse en memoria. Un programa puede originar varios procesos, y el sistema operativo los crea con fork y los termina con exit.

### Estados de un proceso
**Nuevo → Listo → Ejecución → Espera → Terminado**
- **Nuevo**: Se crea
- **Listo**: Espera CPU
- **Ejecución**: Usa la CPU
- **Espera**: Bloqueado por E/S
- **Terminado**: Finaliza
*Listo → ejecución (despachador) · ejecución → listo (se acaba el quantum) · ejecución → espera (pide E/S) · espera → listo (termina la E/S)*
> Narración: Los estados de un proceso: nuevo, cuando se crea; listo, esperando la C P U; en ejecución, usando la C P U; en espera, bloqueado por entrada salida; y terminado. De listo pasa a ejecución por el despachador; de ejecución vuelve a listo si termina su quantum; pasa a espera si pide entrada salida; y de espera vuelve a listo cuando termina la operación.

### Algoritmos de planificación
| Algoritmo | Idea | Característica |
|---|---|---|
| **FCFS** | Primero en llegar, primero en servirse | Simple; efecto convoy |
| **SJF** | El trabajo más corto primero | Mínimo espera promedio |
| **Round Robin** | Quantum de tiempo por turno | Justo; bueno para tiempo compartido |
| **Prioridades** | Gana el de mayor prioridad | Riesgo de inanición; se usa envejecimiento |

*Nota:* Expulsivo (preemptive) vs no expulsivo: si el SO puede quitar la CPU antes de que el proceso termine
> Narración: Los algoritmos. F C F S: primero en llegar, primero en servirse; es simple, pero produce el efecto convoy. S J F: el trabajo más corto primero; da el mínimo tiempo de espera promedio. Round Robin: cada proceso recibe un quantum de tiempo por turno; es justo y bueno para tiempo compartido. Y prioridades: gana el de mayor prioridad, con riesgo de inanición, que se evita con envejecimiento. Pueden ser expulsivos o no, según si el sistema operativo puede quitar la C P U antes de que el proceso termine.

### Métricas de planificación
- Tiempo de espera: `Espera = Retorno − Ráfaga` — tiempo en la cola de listos
- Tiempo de retorno: `Retorno = Fin − Llegada` — de que llega hasta que termina
- Ejemplo: P1 = 5, P2 = 3, P3 = 8 (llegan en 0): `FCFS: 0 + 5 + 8 = 13 → 13 / 3 = 4.33` — SJF: 0 + 3 + 8 = 11 → 11 / 3 = 3.67 · RR (q = 4): 7 + 4 + 8 = 19 → 6.33
> Narración: El tiempo de espera es el retorno menos la ráfaga de CPU. Con tres procesos de ráfagas cinco, tres y ocho, que llegan en cero: en F C F S las esperas son cero, cinco y ocho, promedio cuatro punto treinta y tres. En S J F, cero, tres y ocho, promedio tres punto sesenta y siete. Y en Round Robin con quantum de cuatro, las esperas son siete, cuatro y ocho, promedio seis punto treinta y tres.

### Quiz: ¿Qué algoritmo da el menor tiempo de espera promedio?
- a) FCFS
- b) Round Robin
- c) SJF (trabajo más corto primero)
- d) Prioridades
**Correcta: c** — Es óptimo en espera promedio si se conocen las ráfagas.

### Quiz: Un proceso que pide una operación de E/S pasa de ejecución a:
- a) Terminado
- b) Listo
- c) Nuevo
- d) Espera (bloqueado)
**Correcta: d** — Espera hasta que termine la operación de E/S.

### Quiz: El riesgo principal de la planificación por prioridades es:
- a) La inanición de procesos de baja prioridad
- b) El quantum muy corto
- c) La fragmentación
- d) El efecto convoy
**Correcta: a** — Se mitiga con envejecimiento.

### Caso práctico
**Enunciado:** Tres procesos llegan en t = 0 con ráfagas P1 = 5, P2 = 3 y P3 = 8. (a) Calcula la espera promedio con FCFS en orden P1, P2, P3. (b) Con SJF. (c) ¿Cuál conviene y por qué? (d) ¿Qué problema hay con FCFS si P3 llega primero?
**Solución:**
- FCFS: esperas **0, 5, 8** → 13 / 3 = **4.33**
- SJF (orden P2, P1, P3): esperas **0, 3, 8** → 11 / 3 = **3.67**
- Conviene **SJF**: menor espera promedio
- Con FCFS si P3 llega primero, P1 y P2 esperan 8 → **efecto convoy**
- Desventaja de SJF: necesita **conocer la ráfaga** y puede causar **inanición**

### Resumen para el examen
- **Proceso** = programa en ejecución, descrito por el **PCB**
- Estados: **nuevo, listo, ejecución, espera, terminado**
- **FCFS** simple · **SJF** mínima espera · **RR** quantum · **prioridades**
- **Espera = retorno − ráfaga**
- Prioridades: **inanición** → **envejecimiento**
> Narración: Para llevar al examen: un proceso es un programa en ejecución, descrito por el P C B. Sus estados son nuevo, listo, ejecución, espera y terminado. F C F S es simple, S J F da la mínima espera, Round Robin usa un quantum y prioridades gana el más importante. La espera es el retorno menos la ráfaga. Y la inanición de las prioridades se evita con envejecimiento.

## 03 - Hilos, threads y modelos de concurrencia
*Spec:* `specs/Sistemas operativos - 03 - Hilos, threads y modelos de concurrencia.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Hilos (threads) y concurrencia
*Qué comparten, modelos de hilos y la ley de Amdahl*
<sub>Sistemas operativos · Tema 3</sub>
> Narración: En este video vemos qué es un hilo, en qué se diferencia de un proceso, los beneficios del multihilo, los modelos de hilos, la biblioteca pthreads y la ley de Amdahl.

### Hilo vs proceso
**Cada hilo tiene**
- Su propio **ID** de hilo
- Su **contador de programa** y **registros**
- Su propia **pila** (stack)
- Es la **unidad de ejecución** de la CPU
**Los hilos de un proceso comparten**
- El **código** del programa
- Los **datos** globales y el **heap**
- Los **archivos abiertos** y recursos
- Cambiar de hilo es **más barato** que cambiar de proceso
> Narración: Cada hilo tiene su propio identificador, su contador de programa y registros, y su propia pila. Es la unidad de ejecución de la C P U. Los hilos de un mismo proceso comparten el código, los datos globales y el heap, y los archivos abiertos. Por eso cambiar de hilo es más barato que cambiar de proceso.

### Beneficios y modelos
**Beneficios del multihilo**
- **Capacidad de respuesta**: la interfaz no se congela
- **Compartir recursos** de forma sencilla
- **Economía**: crear hilos cuesta menos que procesos
- **Escalabilidad** en procesadores multinúcleo
**Modelos de hilos**
- **Muchos a uno**: varios hilos de usuario sobre un hilo de kernel
- **Uno a uno**: cada hilo de usuario tiene su hilo de kernel
- **Muchos a muchos**: se multiplexan hilos de usuario en varios del kernel
> Narración: Los beneficios del multihilo: capacidad de respuesta, porque la interfaz no se congela; compartir recursos de forma sencilla; economía, porque crear hilos cuesta menos que procesos; y escalabilidad en procesadores multinúcleo. Los modelos de hilos. Muchos a uno: varios hilos de usuario sobre un hilo de kernel. Uno a uno: cada hilo de usuario tiene su hilo de kernel. Y muchos a muchos: se multiplexan hilos de usuario en varios hilos del kernel.

### Hilos con pthreads (C)
| Función | Para qué sirve |
|---|---|
| `pthread_create` | Crea un nuevo hilo |
| `pthread_join` | Espera a que un hilo termine |
| `pthread_exit` | Termina el hilo actual |
| `pthread_mutex_lock` | Protege una sección crítica |

*Nota:* Hilos de usuario (biblioteca) vs hilos de kernel (planificados por el SO)
> Narración: Con pthreads, en C: pthread_create crea un hilo, pthread_join espera a que termine, pthread_exit termina el hilo actual y pthread_mutex_lock protege una sección crítica. Los hilos de usuario los administra una biblioteca; los de kernel los planifica el sistema operativo.

### Ley de Amdahl
- Aceleración máxima: `Speedup = 1 / (S + (1 − S) / N)` — S = fracción serial · N = núcleos
- Ejemplo: S = 25 %, N = 4: `1 / (0.25 + 0.75 / 4) = 2.29` — aunque se tengan 4 núcleos
- Límite con infinitos núcleos: `Speedup máximo = 1 / S = 4` — la parte serial limita la mejora
> Narración: La ley de Amdahl dice que la aceleración máxima es uno entre la fracción serial más la fracción paralela dividida entre los núcleos. Por ejemplo, con veinticinco por ciento serial y cuatro núcleos: uno entre cero punto veinticinco más cero punto setenta y cinco entre cuatro, igual a dos punto veintinueve. Y con infinitos núcleos, el máximo es uno entre S: cuatro. La parte serial limita la mejora.

### Quiz: ¿Qué NO comparten los hilos de un mismo proceso?
- a) El código
- b) Los datos globales
- c) La pila (stack) de cada hilo
- d) Los archivos abiertos
**Correcta: c** — Cada hilo tiene su propia pila y registros.

### Quiz: El modelo donde cada hilo de usuario corresponde a un hilo de kernel es:
- a) Muchos a uno
- b) Muchos a muchos
- c) Híbrido sin kernel
- d) Uno a uno
**Correcta: d** — Aprovecha varios núcleos, pero crea más hilos de kernel.

### Quiz: Para esperar a que un hilo termine con pthreads se usa:
- a) pthread_join
- b) pthread_create
- c) pthread_exit
- d) pthread_kill
**Correcta: a** — join espera la finalización.

### Caso práctico
**Enunciado:** Un programa tiene 25 % de código serial y se ejecuta en 4 núcleos. (a) Calcula la aceleración máxima con Amdahl. (b) ¿Cuál es el máximo con infinitos núcleos? (c) ¿Qué recursos comparten los hilos que crea? (d) ¿Qué función de pthreads usarías para proteger un contador compartido?
**Solución:**
- Speedup = 1 / (0.25 + 0.75 / 4) = 1 / 0.4375 = **2.29**
- Con infinitos núcleos: 1 / 0.25 = **4**
- Comparten **código, datos globales, heap y archivos abiertos**
- Cada hilo tiene su propia **pila y registros**
- Proteger el contador: **`pthread_mutex_lock`** (mutex) para evitar **condiciones de carrera**

### Resumen para el examen
- Hilo = unidad de ejecución con **pila y registros propios**
- Comparten **código, datos, heap y archivos**
- Modelos: **muchos a uno, uno a uno, muchos a muchos**
- **pthreads**: create, join, exit, mutex
- **Amdahl**: 1 / (S + (1 − S) / N)
> Narración: Para llevar al examen: un hilo es una unidad de ejecución con pila y registros propios, y comparte código, datos, heap y archivos con su proceso. Los modelos son muchos a uno, uno a uno y muchos a muchos. Con pthreads se usa create, join, exit y mutex. Y la ley de Amdahl es uno entre S más uno menos S, entre N.

## 04 - Sincronización de procesos y deadlocks
*Spec:* `specs/Sistemas operativos - 04 - Sincronización de procesos y deadlocks.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Sincronización de procesos y deadlocks
*Condiciones de carrera, semáforos, monitores e interbloqueos*
<sub>Sistemas operativos · Tema 4</sub>
> Narración: En este video vemos las condiciones de carrera y la sección crítica, los semáforos y monitores, y los interbloqueos o deadlocks con sus cuatro condiciones y cómo manejarlos, incluido el algoritmo del banquero.

### Condición de carrera y sección crítica
**Problema**
- **Condición de carrera**: el resultado depende del **orden** en que se ejecutan los procesos
- Ocurre al acceder a **datos compartidos** sin control
- **Sección crítica**: código que accede al recurso compartido
**Requisitos de una solución**
- **Exclusión mutua**: solo uno en la sección crítica
- **Progreso**: quien quiere entrar no queda bloqueado sin razón
- **Espera limitada**: nadie espera indefinidamente
> Narración: Una condición de carrera ocurre cuando el resultado depende del orden en que se ejecutan los procesos al acceder a datos compartidos sin control. La sección crítica es el código que accede al recurso compartido. Una solución debe cumplir exclusión mutua, que solo uno esté en la sección crítica; progreso, que quien quiere entrar no quede bloqueado sin razón; y espera limitada, que nadie espere indefinidamente.

### Semáforos y monitores
**Semáforo**
- Variable entera con operaciones atómicas **wait (P)** y **signal (V)**
- **Binario** (mutex, 0 o 1) o **contador** (n recursos)
- `wait`: decrementa y **bloquea** si es negativo
- `signal`: incrementa y **despierta** a un proceso
**Monitor**
- Abstracción de **alto nivel**
- Solo **un proceso activo** dentro del monitor a la vez
- Usa **variables de condición**: `wait` y `signal`
- Más **seguro** que semáforos: el compilador impone la exclusión
> Narración: Un semáforo es una variable entera con operaciones atómicas wait, o P, y signal, o V. Puede ser binario, como un mutex, o contador, para varios recursos. Wait decrementa y bloquea si es negativo; signal incrementa y despierta a un proceso. Un monitor es una abstracción de alto nivel: solo un proceso está activo dentro del monitor a la vez. Usa variables de condición con wait y signal. Es más seguro que los semáforos porque el compilador impone la exclusión.

### Deadlock: condiciones de Coffman
| Condición | Significado |
|---|---|
| **Exclusión mutua** | Un recurso se usa por un solo proceso a la vez |
| **Retención y espera** | Retiene recursos mientras espera otros |
| **Sin expropiación** | No se le quita un recurso a la fuerza |
| **Espera circular** | Cadena cerrada de procesos esperándose |

*Nota:* Un deadlock exige las cuatro condiciones a la vez · romper una lo previene
> Narración: Un deadlock exige cuatro condiciones a la vez. Exclusión mutua: un recurso se usa por un solo proceso. Retención y espera: retiene recursos mientras espera otros. Sin expropiación: no se le quita un recurso a la fuerza. Y espera circular: una cadena cerrada de procesos esperándose. Romper una de ellas previene el deadlock.

### Manejo de deadlocks
**Estrategias**
- **Prevención**: negar una condición de Coffman
- **Evitación**: algoritmo del **banquero**, solo estados **seguros**
- **Detección y recuperación**: grafo de espera; terminar procesos o expropiar
- **Ignorar** (algoritmo del avestruz): lo hacen muchos SO
**Estado seguro (banquero)**
- Existe una **secuencia segura** en la que todos terminan
- Necesidad = **Máximo − Asignado**
- Se concede si hay **disponible ≥ necesidad**
- Ejemplo: total 10; asignados 3, 2, 2 → disponible **3**
> Narración: Las estrategias: prevención, que niega una condición de Coffman; evitación, con el algoritmo del banquero, que solo permite estados seguros; detección y recuperación, con grafo de espera y terminando procesos o expropiando; e ignorar el problema, el algoritmo del avestruz, que usan muchos sistemas. Un estado es seguro si existe una secuencia en la que todos terminan. La necesidad es el máximo menos lo asignado, y se concede si lo disponible es mayor o igual a la necesidad. Por ejemplo, con diez recursos y asignados tres, dos y dos, quedan tres disponibles.

### Quiz: ¿Cuál NO es una condición necesaria de Coffman?
- a) Exclusión mutua
- b) Espera circular
- c) Retención y espera
- d) Planificación Round Robin
**Correcta: d** — Las cuatro son: exclusión mutua, retención y espera, sin expropiación y espera circular.

### Quiz: Un semáforo binario se usa principalmente como:
- a) Cola de impresión
- b) Mutex para exclusión mutua
- c) Memoria virtual
- d) Reloj del sistema
**Correcta: b** — Vale 0 o 1 y protege la sección crítica.

### Quiz: Según el banquero, la necesidad de un proceso se calcula como:
- a) Asignado + Disponible
- b) Máximo + Asignado
- c) Máximo − Asignado
- d) Disponible − Asignado
**Correcta: c** — Necesidad = Máximo − Asignado.

### Caso práctico
**Enunciado:** Recursos totales = 10. P0: máximo 7, asignado 3. P1: máximo 4, asignado 2. P2: máximo 9, asignado 2. (a) ¿Cuántos recursos hay disponibles? (b) Calcula la necesidad de cada proceso. (c) ¿El estado es seguro? Da una secuencia. (d) ¿Qué condición de Coffman se rompe al exigir pedir todos los recursos de una vez?
**Solución:**
- Disponibles = 10 − (3 + 2 + 2) = **3**
- Necesidad: P0 = 7 − 3 = **4** · P1 = 4 − 2 = **2** · P2 = 9 − 2 = **7**
- P1 (2 ≤ 3) termina → disponible **5**; P0 (4 ≤ 5) → **8**; P2 (7 ≤ 8)
- Secuencia segura: **P1, P0, P2** → estado **seguro**
- Pedir todo de una vez rompe **retención y espera**

### Resumen para el examen
- **Condición de carrera**: resultado depende del orden
- Sección crítica: **exclusión mutua, progreso, espera limitada**
- **Semáforos** (wait/signal) y **monitores**
- **Coffman**: exclusión mutua, retención y espera, sin expropiación, espera circular
- Manejo: **prevenir, evitar (banquero), detectar, ignorar**
> Narración: Para llevar al examen: la condición de carrera depende del orden de ejecución. La sección crítica exige exclusión mutua, progreso y espera limitada. Se resuelve con semáforos y monitores. El deadlock requiere las cuatro condiciones de Coffman: exclusión mutua, retención y espera, sin expropiación y espera circular. Y se maneja previniendo, evitando con el banquero, detectando o ignorando.

## 05 - Administración de la memoria principal
*Spec:* `specs/Sistemas operativos - 05 - Administración de la memoria principal.json` · **Aviso:** Basado en el programa del curso, el proyecto SOSM y conocimiento general (sin diapositivas de clase)

### Administración de la memoria principal
*Asignación contigua, fragmentación, paginación y segmentación*
<sub>Sistemas operativos · Tema 5</sub>
> Narración: En este video vemos cómo el sistema operativo administra la memoria principal: asignación contigua con First-Fit y Best-Fit, fragmentación, paginación y segmentación.

### Asignación contigua: algoritmos de ajuste
| Algoritmo | Elige el hueco… |
|---|---|
| **First-Fit** | El primero que sea suficiente |
| **Best-Fit** | El más pequeño que sea suficiente |
| **Worst-Fit** | El más grande disponible |

*Nota:* First-Fit es rápido · Best-Fit aprovecha mejor el espacio pero deja huecos diminutos
> Narración: La asignación contigua usa algoritmos de ajuste. First-Fit elige el primer hueco que sea suficiente. Best-Fit, el hueco más pequeño que sea suficiente. Y Worst-Fit, el hueco más grande disponible. First-Fit es rápido; Best-Fit aprovecha mejor el espacio, pero deja huecos diminutos.

### Fragmentación
**Externa**
- Hay **suficiente memoria libre total**, pero en **huecos separados**
- Ocurre con **asignación contigua**
- Se reduce con **compactación**
- Se evita con **paginación**
**Interna**
- Se asigna **más** memoria de la solicitada
- El **desperdicio queda dentro** del bloque asignado
- Típica de la **paginación** (última página incompleta)
- Se reduce con **páginas más pequeñas**
> Narración: La fragmentación externa ocurre cuando hay suficiente memoria libre en total, pero en huecos separados. Es propia de la asignación contigua. Se reduce con compactación y se evita con paginación. La fragmentación interna ocurre cuando se asigna más memoria de la solicitada y el desperdicio queda dentro del bloque. Es típica de la paginación, por la última página incompleta, y se reduce con páginas más pequeñas.

### Paginación y segmentación
**Paginación**
- Memoria física en **marcos** y lógica en **páginas** del mismo tamaño
- **Tabla de páginas**: página → marco
- Dirección lógica = **página + desplazamiento (offset)**
- **Sin fragmentación externa**
**Segmentación**
- Divide según la **vista del programa**: código, datos, pila
- Segmentos de **tamaño variable**
- Dirección = **(segmento, desplazamiento)**
- Puede sufrir **fragmentación externa**
> Narración: En la paginación, la memoria física se divide en marcos y la lógica en páginas del mismo tamaño. Una tabla de páginas traduce página a marco. La dirección lógica es página más desplazamiento. No hay fragmentación externa. La segmentación divide según la vista del programa: código, datos y pila, en segmentos de tamaño variable. La dirección es segmento y desplazamiento, y puede sufrir fragmentación externa.

### Traducción de direcciones
- Página y offset: `página = dir ÷ tamaño de página` — offset = dir mod tamaño de página
- Dirección física: `física = marco × tamaño + offset` — se consulta la tabla de páginas
- Ejemplo: página de 4 KB (4096), dirección 10000: `página = 2 · offset = 10000 − 8192 = 1808` — si la página 2 está en el marco 3 → 3 × 4096 + 1808 = 14096
> Narración: La dirección lógica se divide en número de página, que es la división entera entre el tamaño de página, y desplazamiento, que es el residuo. La dirección física es el marco por el tamaño, más el desplazamiento. Por ejemplo, con páginas de cuatro kilobytes, o cuatro mil noventa y seis, la dirección diez mil da página dos y desplazamiento mil ochocientos ocho. Si la página dos está en el marco tres, la dirección física es tres por cuatro mil noventa y seis, más mil ochocientos ocho: catorce mil noventa y seis.

### Quiz: El algoritmo que elige el hueco más pequeño que sea suficiente es:
- a) First-Fit
- b) Best-Fit
- c) Worst-Fit
- d) Round Robin
**Correcta: b** — Best-Fit minimiza el hueco sobrante en cada asignación.

### Quiz: La paginación elimina la fragmentación:
- a) Interna
- b) De disco
- c) Externa
- d) De cache
**Correcta: c** — Pero puede producir fragmentación interna.

### Quiz: Con páginas de 4096 bytes, la dirección lógica 10000 corresponde a la página:
- a) 2
- b) 3
- c) 1
- d) 0
**Correcta: a** — 10000 ÷ 4096 = 2, con offset 1808.

### Caso práctico
**Enunciado:** Huecos libres de memoria (en KB): 100, 500, 200, 300 y 600. Llegan procesos de 212, 417, 112 y 426 KB. (a) ¿Qué ocurre con First-Fit? (b) ¿Y con Best-Fit? (c) ¿Cuál aprovecha mejor la memoria? (d) Con páginas de 4096 bytes, ¿qué página y offset tiene la dirección 10000?
**Solución:**
- **First-Fit**: 212 → 500 · 417 → 600 · 112 → 288 · **426 no cabe** (queda esperando)
- **Best-Fit**: 212 → 300 · 417 → 500 · 112 → 200 · 426 → 600: **los cuatro caben**
- Aquí **Best-Fit** aprovecha mejor la memoria
- Fragmentación externa: huecos sobrantes de **100, 83, 88, 88 y 174** KB
- Dirección 10000 con páginas de 4096: **página 2, offset 1808**

### Resumen para el examen
- **First-Fit** primero que cabe · **Best-Fit** el más ajustado · **Worst-Fit** el mayor
- **Externa**: huecos separados · **interna**: desperdicio dentro del bloque
- **Paginación**: marcos y páginas fijos, tabla de páginas
- **Segmentación**: segmentos variables (segmento, offset)
- **Página = dir ÷ tamaño** · **offset = dir mod tamaño**
> Narración: Para llevar al examen: First-Fit elige el primer hueco que cabe, Best-Fit el más ajustado y Worst-Fit el mayor. La fragmentación externa son huecos separados y la interna, desperdicio dentro del bloque. La paginación usa marcos y páginas fijos con tabla de páginas. La segmentación usa segmentos variables. Y la página es la dirección entre el tamaño, y el desplazamiento es el residuo.

## 06 - Memoria virtual, paginación por demanda y reemplazo de páginas
*Spec:* `specs/Sistemas operativos - 06 - Memoria virtual, paginación por demanda y reemplazo de páginas.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Memoria virtual: paginación por demanda y reemplazo de páginas
*Fallos de página, algoritmos de reemplazo, thrashing y tiempo efectivo de acceso*
<sub>Sistemas operativos · Tema 6</sub>
> Narración: En este video vemos la memoria virtual, la paginación por demanda y el fallo de página, los algoritmos de reemplazo F I F O, L R U y óptimo, el thrashing, y el tiempo efectivo de acceso.

### Memoria virtual
**Idea**
- Permite ejecutar procesos **más grandes que la memoria física**
- Solo se cargan en RAM las **páginas necesarias**
- Cada proceso ve un **espacio de direcciones lógico** propio
- Usa el **disco (swap)** como respaldo
**Paginación por demanda**
- Una página se carga **solo cuando se referencia**
- El **bit válido/inválido** de la tabla indica si está en memoria
- Si no está: **fallo de página** (page fault)
- Mejora la **multiprogramación** y reduce la E/S inicial
> Narración: La memoria virtual permite ejecutar procesos más grandes que la memoria física. Solo se cargan en memoria las páginas necesarias, cada proceso ve su propio espacio de direcciones lógico, y se usa el disco, o swap, como respaldo. En la paginación por demanda, una página se carga solo cuando se referencia. El bit válido o inválido de la tabla indica si está en memoria. Si no está, ocurre un fallo de página. Mejora la multiprogramación y reduce la entrada salida inicial.

### Atención de un fallo de página
1. **La CPU referencia una página con bit inválido: **trap** al SO**
2. **El SO verifica que la referencia sea **legal****
3. **Busca un **marco libre** (o elige una víctima)**
4. **Lee la página desde el **disco** al marco**
5. **Actualiza la **tabla de páginas** y **reinicia** la instrucción**
> Narración: Para atender un fallo de página: la C P U referencia una página con bit inválido y ocurre una trampa al sistema operativo. El sistema verifica que la referencia sea legal. Busca un marco libre, o elige una víctima. Lee la página desde el disco al marco. Y actualiza la tabla de páginas y reinicia la instrucción.

### Algoritmos de reemplazo de páginas
| Algoritmo | Víctima | Nota |
|---|---|---|
| **FIFO** | La página más antigua | Simple; puede sufrir la anomalía de Belady |
| **Óptimo (OPT)** | La que se usará más tarde | Mínimos fallos; no realizable, sirve de referencia |
| **LRU** | La menos usada recientemente | Buen rendimiento; requiere hardware o contadores |

*Nota:* Con la cadena 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 y 3 marcos: FIFO = 15 fallos · LRU = 12 · OPT = 9
> Narración: Los algoritmos de reemplazo. F I F O reemplaza la página más antigua; es simple, pero puede sufrir la anomalía de Belady. El óptimo reemplaza la que se usará más tarde; da los mínimos fallos, pero no es realizable y sirve de referencia. Y L R U reemplaza la menos usada recientemente; tiene buen rendimiento, pero requiere hardware o contadores. Con la cadena clásica de veinte referencias y tres marcos: F I F O da quince fallos, L R U doce y el óptimo nueve.

### Thrashing y tiempo efectivo de acceso
- Thrashing: `Demasiados procesos → pocos marcos por proceso` — el sistema pasa más tiempo paginando que ejecutando
- EAT: `EAT = (1 − p) × tmem + p × tfallo` — p = probabilidad de fallo de página
- Ejemplo: tmem = 200 ns, tfallo = 8 ms, p = 0.001: `EAT = 0.999 × 200 + 0.001 × 8,000,000 = 8,199.8 ns` — unas 41 veces más lento que sin fallos
> Narración: El thrashing ocurre cuando hay demasiados procesos y pocos marcos por proceso: el sistema pasa más tiempo paginando que ejecutando. El tiempo efectivo de acceso es uno menos p, por el tiempo de memoria, más p por el tiempo del fallo. Con doscientos nanosegundos de memoria, ocho milisegundos de fallo y p igual a cero punto cero cero uno: cero punto novecientos noventa y nueve por doscientos, más cero punto cero cero uno por ocho millones: ocho mil ciento noventa y nueve punto ocho nanosegundos, unas cuarenta y una veces más lento.

### Quiz: Un fallo de página ocurre cuando:
- a) La página referenciada no está en memoria
- b) El disco está lleno
- c) Falla la CPU
- d) Se cierra un proceso
**Correcta: a** — El bit de la tabla indica que la página es inválida o no está cargada.

### Quiz: El algoritmo de reemplazo que da el mínimo de fallos pero no es realizable es:
- a) FIFO
- b) LRU
- c) Clock
- d) Óptimo (OPT)
**Correcta: d** — Necesita conocer las referencias futuras.

### Quiz: El thrashing es:
- a) Un tipo de fragmentación
- b) Un algoritmo de disco
- c) Paginar en exceso: más tiempo paginando que ejecutando
- d) Una condición de carrera
**Correcta: c** — Se evita limitando el grado de multiprogramación o usando el conjunto de trabajo.

### Caso práctico
**Enunciado:** Cadena de referencias 7,0,1,2,0,3,0,4,2,3,0,3,2,1,2,0,1,7,0,1 con 3 marcos. (a) ¿Cuántos fallos da FIFO? (b) ¿Y LRU? (c) ¿Y el óptimo? (d) Con tmem = 200 ns, tfallo = 8 ms y p = 0.001, ¿cuál es el EAT?
**Solución:**
- **FIFO**: **15** fallos
- **LRU**: **12** fallos
- **Óptimo**: **9** fallos (el mínimo posible)
- EAT = 0.999 × 200 + 0.001 × 8,000,000 = **8,199.8 ns**
- Conclusión: **OPT < LRU < FIFO** en fallos; los fallos dominan el tiempo de acceso

### Resumen para el examen
- **Memoria virtual**: procesos mayores que la RAM, con **swap**
- **Paginación por demanda**: se carga al referenciar; **fallo de página**
- Reemplazo: **FIFO, LRU, óptimo** (OPT < LRU < FIFO)
- **Thrashing** = más paginar que ejecutar
- **EAT = (1 − p) × tmem + p × tfallo**
> Narración: Para llevar al examen: la memoria virtual permite procesos mayores que la memoria física, con swap. La paginación por demanda carga al referenciar y produce fallos de página. En reemplazo, óptimo es menor que L R U, y este menor que F I F O. El thrashing es paginar más que ejecutar. Y el tiempo efectivo de acceso es uno menos p por el tiempo de memoria, más p por el tiempo del fallo.

## 07 - Entrada-salida y almacenamiento masivo
*Spec:* `specs/Sistemas operativos - 07 - Entrada-salida y almacenamiento masivo.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Entrada/salida y almacenamiento masivo
*Técnicas de E/S, estructura del disco y planificación de disco*
<sub>Sistemas operativos · Tema 7</sub>
> Narración: En este video vemos las técnicas de entrada salida: sondeo, interrupciones y D M A; la estructura de un disco, el tiempo de acceso, y los algoritmos de planificación de disco.

### Técnicas de entrada/salida
| Técnica | Cómo funciona | Característica |
|---|---|---|
| **Polling (sondeo)** | La CPU consulta el estado del dispositivo una y otra vez | Simple; desperdicia CPU |
| **Interrupciones** | El dispositivo avisa a la CPU al terminar | Libera la CPU mientras espera |
| **DMA** | El controlador transfiere bloques directo a memoria | Ideal para grandes volúmenes; la CPU solo inicia y finaliza |

*Nota:* El manejador (driver) oculta las diferencias entre dispositivos al resto del SO
> Narración: Las técnicas de entrada salida. Polling, o sondeo: la C P U consulta el estado del dispositivo una y otra vez; es simple, pero desperdicia C P U. Interrupciones: el dispositivo avisa a la C P U al terminar, y la libera mientras espera. Y D M A: el controlador transfiere bloques directamente a memoria; es ideal para grandes volúmenes, y la C P U solo inicia y finaliza. El manejador, o driver, oculta las diferencias entre dispositivos al resto del sistema.

### Estructura del disco
**Geometría**
- **Platos** con **pistas** concéntricas
- Cada pista se divide en **sectores**
- El **cilindro** agrupa pistas de igual radio
- Cabezas de lectura/escritura sobre un **brazo**
**Tiempo de acceso**
- **Seek**: mover la cabeza a la pista
- **Latencia rotacional**: esperar el sector (≈ media vuelta)
- **Transferencia**: leer los datos
- Acceso = seek + latencia + transferencia
> Narración: Un disco tiene platos con pistas concéntricas, y cada pista se divide en sectores. El cilindro agrupa las pistas de igual radio, y las cabezas de lectura y escritura se mueven sobre un brazo. El tiempo de acceso se compone del seek, que mueve la cabeza a la pista; la latencia rotacional, que espera al sector, en promedio media vuelta; y la transferencia, que lee los datos. El acceso es la suma de los tres.

### Cálculo del tiempo de acceso
- Latencia rotacional promedio: `Latencia = ½ × (60 000 ms / RPM)` — media vuelta del disco
- Disco de 7200 RPM: `60 000 / 7200 = 8.33 ms por vuelta → latencia = 4.17 ms` — vuelta completa y media vuelta
- Ejemplo: seek 4 ms + 4.17 ms + 0.1 ms: `Acceso ≈ 8.27 ms` — la mayor parte es mecánica
> Narración: La latencia rotacional promedio es la mitad de una vuelta: un medio por sesenta mil milisegundos entre las revoluciones por minuto. En un disco de siete mil doscientas R P M, una vuelta dura ocho punto treinta y tres milisegundos, y la latencia es cuatro punto diecisiete. Con un seek de cuatro milisegundos y una transferencia de cero punto uno, el acceso es de unos ocho punto veintisiete milisegundos: la mayor parte es mecánica.

### Planificación de disco (cabeza en 53)
| Algoritmo | Idea | Movimiento total |
|---|---|---|
| **FCFS** | En orden de llegada | 640 cilindros |
| **SSTF** | El más cercano primero | 236 cilindros |
| **SCAN (ascensor)** | Barre hacia un extremo y regresa | 236 cilindros |
| **C-SCAN** | Barre en una sola dirección y vuelve al inicio | Tiempos de espera más uniformes |

*Nota:* Cola: 98, 183, 37, 122, 14, 124, 65, 67 · SSTF puede causar inanición
> Narración: Para la cola noventa y ocho, ciento ochenta y tres, treinta y siete, ciento veintidós, catorce, ciento veinticuatro, sesenta y cinco y sesenta y siete, con la cabeza en cincuenta y tres. F C F S atiende en orden de llegada: seiscientos cuarenta cilindros. S S T F atiende el más cercano primero: doscientos treinta y seis, pero puede causar inanición. SCAN, o ascensor, barre hacia un extremo y regresa: doscientos treinta y seis. Y C SCAN barre en una sola dirección y vuelve al inicio, con tiempos de espera más uniformes.

### Quiz: La técnica de E/S en la que el controlador transfiere bloques directo a memoria es:
- a) Polling
- b) Interrupción simple
- c) DMA
- d) Spooling
**Correcta: c** — La CPU solo inicia y finaliza la transferencia.

### Quiz: El tiempo de acceso a disco incluye:
- a) Seek + latencia rotacional + transferencia
- b) Solo transferencia
- c) Solo seek
- d) Planificación + paginación
**Correcta: a** — Los tres componentes se suman.

### Quiz: El algoritmo de disco que atiende primero la solicitud más cercana es:
- a) FCFS
- b) SCAN
- c) C-SCAN
- d) SSTF
**Correcta: d** — SSTF minimiza el movimiento, pero puede causar inanición.

### Caso práctico
**Enunciado:** Cabeza en el cilindro 53 y cola: 98, 183, 37, 122, 14, 124, 65, 67. (a) ¿Cuántos cilindros recorre FCFS? (b) ¿Y SSTF? (c) ¿Cuál es la latencia rotacional promedio de un disco de 7200 RPM? (d) ¿Qué técnica de E/S usarías para copiar un archivo grande?
**Solución:**
- **FCFS**: 45 + 85 + 146 + 85 + 108 + 110 + 59 + 2 = **640** cilindros
- **SSTF** (65, 67, 37, 14, 98, 122, 124, 183): 12 + 2 + 30 + 23 + 84 + 24 + 2 + 59 = **236**
- Latencia rotacional = ½ × 8.33 ms = **4.17 ms**
- Para un archivo grande: **DMA** (transferencia por bloques sin ocupar la CPU)
- SSTF mejora mucho a FCFS (**236 vs 640**), pero puede causar **inanición**

### Resumen para el examen
- **Polling** gasta CPU · **interrupciones** liberan · **DMA** transfiere bloques
- Disco: **pistas, sectores, cilindros**
- **Acceso = seek + latencia rotacional + transferencia**
- Latencia promedio = **½ vuelta**
- **FCFS, SSTF, SCAN, C-SCAN**: menos movimiento de cabeza
> Narración: Para llevar al examen: el polling gasta C P U, las interrupciones la liberan y el D M A transfiere bloques. El disco se organiza en pistas, sectores y cilindros. El acceso es seek más latencia rotacional más transferencia, y la latencia promedio es media vuelta. Y los algoritmos F C F S, S S T F, SCAN y C SCAN buscan reducir el movimiento de la cabeza.

## 08 - Sistema de archivos, estructura e implementación
*Spec:* `specs/Sistemas operativos - 08 - Sistema de archivos, estructura e implementación.json` · **Aviso:** Basado en el programa del curso, el proyecto SOSM y conocimiento general (sin diapositivas de clase)

### Sistema de archivos: estructura e implementación
*Archivos, directorios, métodos de asignación e inodos*
<sub>Sistemas operativos · Tema 8</sub>
> Narración: En este video vemos el sistema de archivos: qué es un archivo y sus atributos, la estructura de directorios, los métodos de asignación contigua, enlazada e indexada, los inodos, y el sistema de archivos virtual del proyecto S O S M.

### Archivos y directorios
**Archivo**
- Unidad lógica de **almacenamiento** con **nombre**
- Atributos: **nombre, tipo, tamaño, permisos, fechas, ubicación**
- Operaciones: **crear, abrir, leer, escribir, cerrar, borrar**
- El SO guarda los metadatos en el **FCB / inodo**
**Directorio**
- Organiza archivos: **un nivel, dos niveles o árbol**
- El **árbol** es el más usado (`/home/usuario/...`)
- **Enlaces** (links) permiten compartir archivos
- Se protege con **permisos**: lectura, escritura, ejecución
> Narración: Un archivo es una unidad lógica de almacenamiento con nombre. Tiene atributos como nombre, tipo, tamaño, permisos, fechas y ubicación. Sus operaciones son crear, abrir, leer, escribir, cerrar y borrar. El sistema guarda los metadatos en el F C B, o inodo. Un directorio organiza los archivos: puede ser de un nivel, de dos niveles o en árbol, que es el más usado. Los enlaces permiten compartir archivos, y se protege con permisos de lectura, escritura y ejecución.

### Métodos de asignación de espacio
| Método | Cómo funciona | Ventaja / desventaja |
|---|---|---|
| **Contigua** | Bloques consecutivos en disco | Acceso rápido; fragmentación externa |
| **Enlazada** | Cada bloque apunta al siguiente | Sin fragmentación externa; acceso directo lento |
| **Indexada** | Un bloque índice contiene los punteros | Acceso directo; costo del bloque índice |

*Nota:* Tablas FAT: la lista enlazada se guarda en una tabla en memoria · Unix usa inodos (indexada multinivel)
> Narración: Los métodos de asignación. Contigua: bloques consecutivos en disco; el acceso es rápido, pero hay fragmentación externa. Enlazada: cada bloque apunta al siguiente; no hay fragmentación externa, pero el acceso directo es lento. E indexada: un bloque índice contiene los punteros; permite acceso directo, con el costo del bloque índice. La tabla F A T guarda la lista enlazada en una tabla en memoria, y Unix usa inodos, que son indexación multinivel.

### Inodo: tamaño máximo de archivo
- Punteros por bloque: `punteros = tamaño de bloque / tamaño de puntero` — 4096 / 4 = 1024 punteros
- Capacidad del inodo: `(12 + 1024 + 1024²) × 4096 B` — 12 directos · 1 indirecto simple · 1 indirecto doble
- Resultado: `≈ 4.3 × 10⁹ B ≈ 4 GB` — 12 directos solos = 48 KB
> Narración: Con bloques de 4 KB y punteros de 4 bytes, cada bloque indirecto guarda mil veinticuatro punteros. Un inodo con doce punteros directos, uno indirecto simple y uno indirecto doble direcciona doce más mil veinticuatro más mil veinticuatro al cuadrado bloques, por cuatro mil noventa y seis bytes: unos cuatro mil trescientos millones de bytes, aproximadamente cuatro gigabytes. Los doce punteros directos solos cubren cuarenta y ocho kilobytes.

### Operaciones del sistema de archivos virtual (SOSM)
**Clase SimpleFileSystem**
- `createFile`: crea un archivo y su entrada en el directorio
- `writeFile`: escribe datos y asigna bloques
- `readFile`: lee los datos del archivo
- `deleteFile`: elimina el archivo y libera sus bloques
**Ideas clave**
- Emula **abrir, cerrar, leer y escribir**
- Mantiene una **tabla de archivos** y bloques libres
- Un archivo de **10 KB** con bloques de 4 KB usa **3 bloques**
- Desperdicio interno: **2 KB** en el último bloque
> Narración: El sistema de archivos virtual del proyecto tiene la clase SimpleFileSystem, con las operaciones createFile, que crea un archivo y su entrada en el directorio; writeFile, que escribe datos y asigna bloques; readFile, que lee los datos; y deleteFile, que elimina el archivo y libera sus bloques. Emula abrir, cerrar, leer y escribir, y mantiene una tabla de archivos y de bloques libres. Un archivo de diez kilobytes con bloques de cuatro kilobytes usa tres bloques, y desperdicia dos kilobytes en el último: fragmentación interna.

### Quiz: El método de asignación en que cada bloque apunta al siguiente es:
- a) Contigua
- b) Indexada
- c) Enlazada
- d) Directa
**Correcta: c** — La asignación enlazada evita la fragmentación externa.

### Quiz: Un inodo guarda principalmente:
- a) La contraseña del usuario
- b) Los metadatos del archivo y los punteros a sus bloques
- c) Solo el nombre del archivo
- d) El código del programa
**Correcta: b** — Es el equivalente al FCB en Unix.

### Quiz: ¿Qué método sufre de fragmentación externa?
- a) Indexada
- b) Enlazada
- c) Con inodos
- d) Contigua
**Correcta: d** — Necesita bloques consecutivos y deja huecos.

### Caso práctico
**Enunciado:** Un sistema usa bloques de 4 KB y punteros de 4 bytes; el inodo tiene 12 punteros directos, 1 indirecto simple y 1 indirecto doble. (a) ¿Cuántos punteros cabe en un bloque? (b) ¿Cuánto cubren los 12 directos? (c) ¿Cuántos bloques ocupa un archivo de 10 KB y cuánto desperdicia? (d) ¿Cuál es el tamaño máximo aproximado de archivo?
**Solución:**
- Punteros por bloque: 4096 / 4 = **1024**
- 12 directos: 12 × 4 KB = **48 KB**
- Archivo de 10 KB: ⌈10 / 4⌉ = **3 bloques** → 12 KB asignados, **2 KB** de fragmentación interna
- Máximo: (12 + 1024 + 1024²) × 4 KB ≈ 4.3 × 10⁹ B ≈ **4 GB**
- Un archivo de 50 KB (13 bloques) ya necesita el **indirecto simple**

### Resumen para el examen
- **Archivo**: nombre + atributos + operaciones; metadatos en **inodo/FCB**
- **Directorios** en árbol, con permisos y enlaces
- **Contigua** (rápida, frag. externa) · **enlazada** · **indexada**
- **Inodo**: 12 directos + indirecto simple + doble
- Punteros por bloque = **tamaño de bloque / tamaño de puntero**
> Narración: Para llevar al examen: un archivo tiene nombre, atributos y operaciones, y sus metadatos viven en el inodo o F C B. Los directorios se organizan en árbol, con permisos y enlaces. La asignación puede ser contigua, rápida pero con fragmentación externa, enlazada o indexada. El inodo tiene doce punteros directos, un indirecto simple y uno doble. Y los punteros por bloque son el tamaño de bloque entre el tamaño de puntero.

