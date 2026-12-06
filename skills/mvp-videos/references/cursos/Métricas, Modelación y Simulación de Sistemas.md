# Métricas, Modelación y Simulación de Sistemas

Videos: 10. Nombre en las specs: Métricas, Modelación y Simulación de Sistemas.

## 01 - Sistemas: entidades, atributos y estado
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 01 - Sistemas: entidades, atributos y estado.json` · Fuente: diapositivas de clase

### Sistemas: ==entidades==, atributos y estado
*Simulación como metodología y técnica · enfoque sistémico · estado del sistema*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema uno: sistemas, con entidades, atributos y estado. Después, tres preguntas tipo examen y un caso aplicado.

### La simulación: dos perspectivas
**Como metodología**
- Comprender un **fenómeno o problema** construyendo un **modelo de simulación** por ordenador
- El modelo es un **instrumento de investigación** que se **refina** continuamente
**Como técnica**
- Establece la **correspondencia** entre el **sistema real** y el **modelo** que lo representa
- Generaliza la **experimentación** científica: se experimenta sobre un **modelo dinámico**, no sobre el sistema real
*Sirve para **tomar decisiones**, evaluar el **rendimiento antes de construir** el sistema y estimar el impacto de cambios.*
> Narración: La simulación se aborda desde dos perspectivas. Como metodología, permite comprender un fenómeno construyendo un modelo de simulación por ordenador, que es un instrumento de investigación que se refina continuamente. Como técnica, establece la correspondencia entre el sistema real y el modelo que lo representa, y generaliza la experimentación científica: se experimenta sobre un modelo dinámico y no sobre el sistema real. Sirve para tomar decisiones, evaluar el rendimiento antes de construir el sistema y estimar el impacto de los cambios.

### ¿Qué es un sistema?
- **Puleo:** conjunto de **entidades** con **atributos**, que tienen **relaciones** entre sí, en un **ambiente**, según un **objetivo**
- Conjunto organizado de partes **interactuantes e interdependientes** que forman un todo
- Funciones básicas: **entradas, procesos y salidas**
- **Enfoque sistémico:** paso de la filosofía **reduccionista** a la **holística**: el todo **no se reduce** a la suma de sus partes
> Narración: Según Puleo, un sistema es un conjunto de entidades con atributos, con relaciones entre sí, en un ambiente y de acuerdo con un objetivo. Es un conjunto organizado de partes interactuantes e interdependientes, con entradas, procesos y salidas. El enfoque sistémico es el paso de la filosofía reduccionista a la holística: el todo no se reduce a la suma de sus partes.

### Entidades, atributos, relaciones y estado
| Concepto | Significado |
|---|---|
| **Entidad** | **Objeto de interés** que constituye el sistema; **concreta** (medible) o **abstracta** |
| **Atributo** | **Propiedad** que caracteriza a una entidad (estructural o funcional) |
| **Relación** | **Interna o externa**; recíproca (circular) o unidireccional; red **input/output** |
| **Estado del sistema** | Caracterización de las entidades y sus atributos **en un instante dado** |

*Nota:* En simulación interesa el **carácter dinámico**: los **cambios de estado a lo largo del tiempo** y qué los produce.
> Narración: La entidad es un objeto de interés que constituye el sistema, concreta si es medible o abstracta. El atributo es una propiedad que caracteriza a una entidad. La relación puede ser interna o externa, recíproca o unidireccional. Y el estado del sistema es la caracterización de las entidades y sus atributos en un instante dado. En simulación interesa el carácter dinámico: los cambios de estado a lo largo del tiempo y qué los produce.

### Ejemplo: un banco
**Entidades y atributos**
- **Entidad:** cliente → atributos: tipo de trámite, tiempo de llegada
- **Entidad:** cajero → atributos: ocupado o libre, velocidad de servicio
- **Entidad:** cola → atributo: número de clientes esperando
**Estado y cambios**
- **Estado** en un instante: 3 clientes en cola, 2 cajeros ocupados, 1 libre
- Cambia cuando **llega** un cliente o **termina** un servicio
- Esos **eventos** son lo que se simula
> Narración: Por ejemplo, en un banco: la entidad cliente tiene atributos como el tipo de trámite y el tiempo de llegada; el cajero, si está ocupado o libre; y la cola, el número de clientes esperando. El estado en un instante podría ser tres clientes en cola, dos cajeros ocupados y uno libre. Cambia cuando llega un cliente o termina un servicio, y esos eventos son lo que se simula.

### Quiz: En un sistema, la caracterización de sus entidades y atributos en un instante dado se llama:
- a) Relación
- b) Estado del sistema
- c) Frontera
- d) Modelo
**Correcta: b** — Estado del sistema: entidades y atributos en un instante dado.

### Quiz: Las propiedades que caracterizan a las entidades de un sistema se llaman:
- a) Atributos
- b) Eventos
- c) Estados
- d) Entradas
**Correcta: a** — Los atributos son las propiedades que caracterizan a las entidades.

### Quiz: En modelación y simulación, ¿qué interesa especialmente del sistema?
- a) Que sea estático
- b) Su carácter dinámico: cambios de estado en el tiempo
- c) Que no tenga entidades
- d) Que no tenga ambiente
**Correcta: b** — Interesa el carácter dinámico: los cambios de estado en el tiempo y sus causas.

### Caso práctico
**Enunciado:** Una clínica quiere simular su sala de urgencias. (1) Nombre dos entidades y un atributo de cada una. (2) Describa un posible estado del sistema. (3) ¿Qué eventos cambian el estado? (4) ¿Por qué simular en vez de experimentar en la clínica real? ==Resuelva.==
**Solución:**
- (1) **Paciente** (nivel de gravedad) y **médico** (libre u ocupado)
- (2) Ej.: **4 pacientes** esperando, **2 médicos ocupados**, **1 libre**
- (3) **Llegada** de un paciente y **fin de la atención**
- (4) Experimentar en lo real es **riesgoso, costoso o dañino**; el modelo permite probar cambios **sin riesgo**

### Resumen para el examen
- **Simulación:** metodología (construir modelos) y técnica (modelo ↔ sistema real)
- **Sistema:** entidades, atributos, relaciones, ambiente y objetivo
- **Estado:** entidades y atributos en un instante
- **Interesa** la dinámica: cambios de estado en el tiempo
- Enfoque **holístico**, no reduccionista
> Narración: Para llevar al examen. La simulación es metodología, al construir modelos, y técnica, al relacionar el modelo con el sistema real. Un sistema tiene entidades, atributos, relaciones, ambiente y objetivo. El estado son las entidades y atributos en un instante. Interesa la dinámica: los cambios de estado en el tiempo. Y el enfoque es holístico, no reduccionista.

## 02 - Modelado y construcción del modelo conceptual
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 02 - Modelado y construcción del modelo conceptual.json` · Fuente: diapositivas de clase

### Modelado y ==modelo conceptual==
*Construcción del modelo · variables ocultas · cuándo no experimentar con el sistema real*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema dos: modelado y construcción del modelo conceptual. Después, tres preguntas tipo examen y un caso aplicado.

### Del modelo conceptual al modelo ejecutable
- El análisis del sistema requiere una representación **manipulable numéricamente**
- Primero se construye el **modelo conceptual**: representación **lógica aproximada** y **simplificada** del sistema real
- Luego se traduce a un **modelo apto para ejecutarse en un ordenador**
- El modelo es un **instrumento de investigación** que se revisa y refina
> Narración: El análisis del sistema requiere una representación que se pueda manipular numéricamente. Primero se construye el modelo conceptual, una representación lógica, aproximada y simplificada del sistema real. Luego se traduce a un modelo que se pueda ejecutar en un ordenador. El modelo es un instrumento de investigación que se revisa y refina.

### Proceso de análisis y construcción del modelo
1. **1. Entidades y atributos** — identificar las entidades principales y sus atributos característicos
2. **2. Reglas** — identificar y representar las reglas que gobiernan el sistema
3. **3. Interacciones lógicas** — captar la naturaleza de las interacciones del sistema
4. **4. Verificación** — comprobar que las reglas son una representación válida del sistema real
5. **5. Aleatoriedad** — representar el comportamiento aleatorio
> Narración: El proceso tiene cinco pasos. Uno, identificar las entidades principales y sus atributos. Dos, identificar y representar las reglas que gobiernan el sistema. Tres, captar la naturaleza de las interacciones lógicas. Cuatro, verificar que las reglas del modelo son una representación válida del sistema real. Y cinco, representar el comportamiento aleatorio.

### Variables ocultas
**El riesgo**
- Hay que garantizar que **no existen variables ocultas**
- Ejemplo: mayor **afluencia de público** en un periodo que en otro, al comparar **dos estrategias de servicio**
- Ejemplo: mayor **carga de trabajo** en el periodo experimental
**Consecuencia**
- Se **atribuye** al cambio de estrategia lo que en realidad causó **otra variable**
- Los resultados del experimento **no son comparables**
> Narración: Hay que garantizar que no existan variables ocultas. Por ejemplo, si la afluencia de público es mayor en el periodo en que se prueba una estrategia de servicio que en el periodo de la otra, o si la carga de trabajo es mayor. Entonces se atribuye al cambio de estrategia lo que causó otra variable, y los resultados no son comparables.

### Cuándo no se puede experimentar con el sistema real
| Razón | Ejemplo |
|---|---|
| El sistema **aún no existe** | Una fábrica en diseño |
| **Costo económico** elevado | Parar una línea de producción |
| Puede producir **perjuicio o incomodidad** | Probar cambios con clientes reales |
| **Tiempo** requerido irrealizable | Años de operación |
| Es **peligroso** | Pruebas con reactores |
| **Variables inaccesibles** o fuera de rango | No se pueden modificar en la realidad |
> Narración: No se puede experimentar con el sistema real cuando aún no existe, cuando el costo económico es elevado, cuando puede producir perjuicio o incomodidad, cuando el tiempo requerido lo hace irrealizable, cuando es peligroso, o cuando se requieren variables inaccesibles o fuera de rango.

### Ejemplo: taller de fabricación
**Entidades**
- **Grupos de máquinas** del mismo tipo (idénticas entre sí)
- **Piezas** de **tres tipos de producto**
- Cada producto sigue una **secuencia de operaciones** en orden definido
**Atributos y reglas**
- Atributo: **tiempo medio** de cada operación
- Regla: la pieza pasa por **cada grupo** en su orden
- Si no hay máquina libre, **espera en cola**
- Aleatoriedad: tiempos de servicio **variables**
> Narración: Por ejemplo, un taller de fabricación: las entidades son los grupos de máquinas, idénticas entre sí, y las piezas de tres tipos de producto, cada uno con una secuencia de operaciones en orden definido. Los atributos incluyen el tiempo medio de cada operación. Las reglas: la pieza pasa por cada grupo en su orden y, si no hay máquina libre, espera en cola. Y los tiempos de servicio son variables, es decir, aleatorios.

### Quiz: La representación lógica, aproximada y simplificada del sistema real que se construye primero es el modelo:
- a) Ejecutable
- b) Conceptual
- c) Numérico
- d) Final
**Correcta: b** — El modelo conceptual es una abstracción simplificada del sistema real.

### Quiz: ¿Cuál NO es una razón para evitar experimentar con el sistema real?
- a) Es peligroso
- b) El sistema aún no existe
- c) El costo es elevado
- d) Es fácil modificar todas las variables
**Correcta: d** — Si fuera fácil modificar todas las variables, sí se podría experimentar.

### Quiz: Comparar dos estrategias de servicio en periodos con distinta afluencia de público es un ejemplo de:
- a) Entidad
- b) Variable oculta
- c) Atributo
- d) Estado
**Correcta: b** — Variable oculta: otra variable causa la diferencia.

### Caso práctico
**Enunciado:** Una pizzería quiere probar un segundo horno. (1) ¿Por qué simular antes de comprarlo? (2) Nombre entidades y atributos del modelo conceptual. (3) Dos reglas del sistema. (4) Probaron la estrategia A en fin de semana y la B entre semana: ¿qué problema hay? ==Resuelva.==
**Solución:**
- (1) El sistema **aún no existe** y comprar el horno tiene **costo elevado**
- (2) **Pedido** (tamaño, hora), **horno** (libre u ocupado, capacidad), **cola** (pedidos esperando)
- (3) El pedido va al **primer horno libre**; si no hay, **espera**; el tiempo de cocción es **aleatorio**
- (4) **Variable oculta**: la **afluencia** distinta hace no comparables A y B

### Resumen para el examen
- **Modelo conceptual:** abstracción lógica y simplificada del sistema
- **5 pasos:** entidades, reglas, interacciones, verificación, aleatoriedad
- **Variables ocultas:** invalidan la comparación de experimentos
- **No experimentar en lo real:** no existe, costo, daño, tiempo, peligro, variables inaccesibles
> Narración: Para llevar al examen. El modelo conceptual es una abstracción lógica y simplificada del sistema. Cinco pasos: entidades, reglas, interacciones, verificación y aleatoriedad. Las variables ocultas invalidan la comparación de experimentos. Y no se experimenta en lo real si no existe, es costoso, dañino, lento, peligroso o tiene variables inaccesibles.

## 03 - Tipos de modelos
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 03 - Tipos de modelos.json` · Fuente: diapositivas de clase

### Tipos de ==modelos==
*Mentales · verbales · físicos · matemáticos · determinista, estocástico, estático, dinámico*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema tres: tipos de modelos. Después, tres preguntas tipo examen y un caso aplicado.

### Los modelos en la vida cotidiana
- Continuamente usamos **modelos** para **comprender y predecir** el comportamiento de sistemas (Urquía)
- Un sistema puede modelarse **de múltiples formas**, según la **finalidad**
- La finalidad de la simulación: **comprobar o responder una hipótesis**
> Narración: En la vida cotidiana usamos continuamente modelos para comprender y predecir el comportamiento de sistemas. Un sistema puede modelarse de múltiples formas, según la finalidad. Y la finalidad de la simulación es comprobar o responder a una hipótesis.

### Clasificación general de los modelos
| Modelo | Característica | Ejemplo |
|---|---|---|
| **Mental** | Basado en **experiencia, intuición** o comportamientos conocidos | Anticipar el tráfico |
| **Verbal** | El comportamiento se **describe con palabras**; requiere una descripción | Un manual o instructivo |
| **Físico** | **Modelo a escala**; permite comprobar propiedades **físicas o estéticas** | Maqueta o prototipo de un edificio |
| **Matemático** | Relaciones **descritas matemáticamente**; se resuelve **analíticamente** o por **simulación** | Ecuaciones de una cola |
> Narración: El modelo mental se basa en la experiencia, la intuición o comportamientos conocidos. El verbal describe el comportamiento con palabras y requiere una descripción. El físico es un modelo a escala que permite comprobar propiedades físicas o estéticas, como una maqueta. Y el matemático describe las relaciones matemáticamente y se resuelve de forma analítica o por simulación.

### Determinista y estocástico
**Determinista**
- **Todas** las variables de entrada son **deterministas**: su valor se conoce en cada instante
- Ejemplo: servicio con **citas** y tiempos de servicio **preestablecidos**
- **No hay incertidumbre**
**Estocástico**
- **Alguna** variable de entrada es **aleatoria**; las variables calculadas a partir de ella también
- Ejemplo: **parqueo** con entradas y salidas en instantes aleatorios
- Se estudia **probabilísticamente**: múltiples experimentos y **técnicas estadísticas**
> Narración: En un modelo determinista, todas las variables de entrada son deterministas, es decir, su valor se conoce en cada instante; por ejemplo, un servicio con citas y tiempos de servicio preestablecidos. No hay incertidumbre. En un modelo estocástico, alguna variable de entrada es aleatoria, y las variables calculadas a partir de ella también. Por ejemplo, un parqueo con entradas y salidas en instantes aleatorios. Se estudia en términos probabilísticos, con múltiples experimentos y técnicas estadísticas.

### Estático y dinámico
**Estático**
- Representa un sistema **en un instante** particular
- O un sistema donde el **tiempo no juega ningún papel**
**Dinámico**
- Representa un sistema que **evoluciona con el tiempo**
- Es el caso típico de la **simulación**
*La simulación es el desarrollo lógico-matemático de un sistema que **imita la operación** de un proceso real **a través del tiempo**.*
> Narración: Un modelo estático representa un sistema en un instante particular, o un sistema donde el tiempo no juega ningún papel. Un modelo dinámico representa un sistema que evoluciona con el tiempo, y es el caso típico de la simulación, que imita la operación de un proceso real a través del tiempo.

### Quiz: Un servicio con citas y tiempos de atención fijos, sin incertidumbre, se representa con un modelo:
- a) Estocástico
- b) Determinista
- c) Mental
- d) Físico
**Correcta: b** — Determinista: todas las entradas son conocidas.

### Quiz: Una maqueta a escala de un edificio es un modelo:
- a) Verbal
- b) Mental
- c) Físico
- d) Matemático
**Correcta: c** — Físico: modelo a escala para comprobar propiedades físicas o estéticas.

### Quiz: Un modelo que representa un sistema que evoluciona con el tiempo es:
- a) Estático
- b) Dinámico
- c) Verbal
- d) Determinista
**Correcta: b** — Dinámico: el sistema evoluciona con el tiempo.

### Caso práctico
**Enunciado:** Un banco estudia su cola de cajas. (1) Si los clientes llegan en instantes aleatorios, ¿modelo determinista o estocástico? (2) ¿Estático o dinámico? (3) Un gerente decide «por experiencia» abrir otra caja: ¿qué tipo de modelo usó? (4) ¿Por qué se necesitan varias réplicas? ==Resuelva.==
**Solución:**
- (1) **Estocástico**: hay entradas aleatorias
- (2) **Dinámico**: el sistema evoluciona con el tiempo
- (3) **Modelo mental** (experiencia e intuición)
- (4) Los resultados **varían** entre corridas: hay que usar **estadística** sobre varias réplicas

### Resumen para el examen
- **Mental, verbal, físico, matemático**
- **Determinista:** sin incertidumbre; **estocástico:** entradas aleatorias
- **Estático:** un instante; **dinámico:** evoluciona en el tiempo
- Estocástico → **múltiples réplicas** y estadística
> Narración: Para llevar al examen. Modelos mental, verbal, físico y matemático. Determinista, sin incertidumbre; estocástico, con entradas aleatorias. Estático, en un instante; dinámico, evoluciona en el tiempo. Y en los estocásticos se necesitan múltiples réplicas y estadística.

## 04 - Simulación: concepto, ventajas y pasos de un estudio
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 04 - Simulación: concepto, ventajas y pasos de un estudio.json` · Fuente: diapositivas de clase

### ==Simulación==: concepto, ventajas y pasos
*Desarrollo del modelo y experimentación · ventajas y desventajas · 12 pasos de un estudio*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema cuatro: simulación, con su concepto, ventajas y desventajas, y los pasos de un estudio. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es la simulación?
- **Desarrollo lógico-matemático** de un sistema que **imita la operación** de un proceso real **a través del tiempo**
- Genera una **historia artificial** del sistema; observarla y **experimentar** permite **inferir** sus características operacionales
- Dos pasos básicos: **desarrollo del modelo** y **experimentación**
- El modelo debe ser **validado**
> Narración: La simulación es el desarrollo lógico matemático de un sistema que imita la operación de un proceso real a través del tiempo. Genera una historia artificial del sistema; observarla y experimentar permite inferir sus características operacionales. Tiene dos pasos básicos: desarrollo del modelo, que debe ser validado, y experimentación.

### Ventajas y desventajas
**Ventajas**
- Modelo **modificable rápido** para probar políticas o escenarios
- **Más barato** cambiar el modelo que el sistema real
- Más **fácil de comprender y visualizar** que lo puramente analítico
- Analiza sistemas **más complejos** (los analíticos suponen simplificaciones)
- A veces es **el único medio**
**Desventajas**
- Modelos **costosos** y lentos de desarrollar y validar
- Requiere **muchas corridas** para soluciones óptimas
- Es **difícil aceptar** un modelo de simulación
- **No siempre da soluciones óptimas**
- Puede dar un **falso sentido de seguridad**
> Narración: Las ventajas: el modelo se modifica rápido para probar políticas o escenarios, es más barato cambiar el modelo que el sistema real, es más fácil de comprender y visualizar, analiza sistemas más complejos que los métodos analíticos, y a veces es el único medio. Las desventajas: los modelos son costosos y lentos de desarrollar y validar, requieren muchas corridas, es difícil aceptarlos, no siempre dan soluciones óptimas y pueden dar un falso sentido de seguridad.

### Pasos de un estudio de simulación (1 de 2)
| Paso | Qué se hace |
|---|---|
| 1. Definición del problema | Por qué se estudia y qué **preguntas** responder |
| 2. Planificación del proyecto | Estimar **recursos**: dinero, personal, hardware, software |
| 3. Definición del sistema | Qué aspectos de la realidad constituyen el sistema |
| 4. Formulación conceptual | Modelo preliminar: **componentes, variables e interacciones** |
| 5. Diseño preliminar del experimento | Qué **entradas y salidas** y cómo medirlas |
| 6. Preparación de datos de entrada | Cómo asignar valores a las variables de entrada |
> Narración: Los pasos de un estudio. Uno, definición del problema: por qué se estudia y qué preguntas responder. Dos, planificación del proyecto: estimar recursos. Tres, definición del sistema. Cuatro, formulación conceptual del modelo, con componentes, variables e interacciones. Cinco, diseño preliminar del experimento, con entradas y salidas. Y seis, preparación de los datos de entrada.

### Pasos de un estudio de simulación (2 de 2)
| Paso | Qué se hace |
|---|---|
| 7. Traducción del modelo | Escribirlo en un **lenguaje de simulación** |
| 8. Verificación y validación | ¿Opera como debe? ¿La salida es **creíble y representativa**? |
| 9. Diseño experimental final | Experimento con varias **réplicas** en condiciones definidas |
| 10. Experimentación | Ejecutar el experimento diseñado |
| 11. Análisis e interpretación | Inferir **conclusiones** de los datos |
| 12. Implementación y documentación | Presentar resultados, **documentar** el modelo y tomar acciones |
> Narración: Siete, traducción del modelo a un lenguaje de simulación. Ocho, verificación y validación: si opera como debe y si la salida es creíble y representativa. Nueve, diseño experimental final, con varias réplicas. Diez, experimentación. Once, análisis e interpretación, para inferir conclusiones. Y doce, implementación y documentación: presentar resultados, documentar el modelo y tomar acciones.

### Quiz: ¿Cuáles son los dos pasos básicos de la simulación?
- a) Planificación y análisis
- b) Desarrollo del modelo y experimentación
- c) Verificación y documentación
- d) Definición y traducción
**Correcta: b** — Desarrollo del modelo y experimentación.

### Quiz: ¿Cuál es una desventaja de la simulación?
- a) Se puede modificar rápido
- b) Puede dar un falso sentido de seguridad
- c) Es más barato que cambiar el sistema real
- d) Permite analizar sistemas complejos
**Correcta: b** — Puede dar al analista un falso sentido de seguridad.

### Quiz: El paso que estudia si el modelo opera como debe y si su salida es creíble es:
- a) Traducción del modelo
- b) Verificación y validación
- c) Definición del sistema
- d) Experimentación
**Correcta: b** — Verificación y validación.

### Caso práctico
**Enunciado:** Un hospital quiere reducir la espera en urgencias. (1) ¿Cuál es el primer paso y qué incluye? (2) ¿Qué se define en la formulación conceptual? (3) ¿Cómo se asegura de que el modelo sirve? (4) ¿Por qué hacer varias réplicas? (5) Una ventaja de simular antes de contratar más médicos. ==Resuelva.==
**Solución:**
- (1) **Definición del problema**: por qué se estudia y qué preguntas responder
- (2) **Componentes, variables e interacciones** del modelo preliminar
- (3) **Verificación y validación**: opera como debe y salida creíble
- (4) Las entradas **aleatorias** hacen que los resultados **varíen**
- (5) Es **más barato y rápido** probar escenarios en el modelo

### Resumen para el examen
- **Simulación:** imitar un proceso real en el tiempo; modelo + experimentación
- **Ventajas:** rápida, barata, para sistemas complejos
- **Desventajas:** costosa, muchas corridas, falso sentido de seguridad
- **12 pasos:** del problema a la documentación
- **Verificación y validación** antes de experimentar
> Narración: Para llevar al examen. Simulación: imitar un proceso real en el tiempo, con modelo y experimentación. Ventajas: rápida, barata y para sistemas complejos. Desventajas: costosa, muchas corridas y falso sentido de seguridad. Doce pasos, del problema a la documentación. Y verificación y validación antes de experimentar.

## 05 - Teoría de colas I: llegadas Poisson y exponencial
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 05 - Teoría de colas I: llegadas Poisson y exponencial.json` · Fuente: diapositivas de clase

### Teoría de ==colas== I: Poisson y exponencial
*Red de colas · población fuente · proceso de llegadas · distribución de Poisson*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema cinco: teoría de colas, primera parte, con el proceso de llegadas, la distribución de Poisson y la exponencial. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un sistema de colas?
- Situación donde **llegan** personas, equipos o materiales a una **unidad de servicio** y **esperan** si el servidor está **ocupado**
- El proceso se modela como una **red de colas**: **nodos** = grupos de máquinas; **arcos** = itinerarios entre ellos
- Elementos: **población fuente**, **proceso de llegadas**, cola, servidor
> Narración: Un sistema de colas es una situación donde llegan personas, equipos o materiales a una unidad de servicio y esperan si el servidor está ocupado. El proceso se modela como una red de colas: los nodos son grupos de máquinas y los arcos son los itinerarios entre ellos. Sus elementos son la población fuente, el proceso de llegadas, la cola y el servidor.

### Población fuente y proceso de llegadas
**Población fuente**
- **Origen** de las entidades que piden el servicio
- Su característica básica es su **dimensión**: **finita o infinita**
**Proceso de llegadas**
- Formaliza **cómo llegan** las unidades al sistema
- **Determinista:** reglas prefijadas (calendario de mantenimiento)
- **Aleatorio:** solo se conoce la **probabilidad**; se describe con una distribución
> Narración: La población fuente es el origen de las entidades que requieren el servicio; su característica básica es su dimensión, finita o infinita. El proceso de llegadas formaliza cómo llegan las unidades al sistema. Puede ser determinista, con reglas prefijadas como un calendario de mantenimiento, o aleatorio, donde solo se conoce la probabilidad y se describe con una distribución de probabilidad.

### Poisson y exponencial: dos descripciones de las llegadas
**Poisson (discreta)**
- Describe el **número de llegadas** en un intervalo de tiempo **T**
- Llegadas **independientes** entre intervalos
- Una llegada en un intervalo muy corto es **proporcional** a su duración; **más de una** es insignificante
**Exponencial (continua)**
- Describe el **tiempo entre llegadas** sucesivas
- Si el número de llegadas es **Poisson**, el tiempo entre llegadas es **exponencial**
- Tasa media **λ** llegadas por unidad de tiempo
***P(n llegadas en T) = e^{−λT}·(λT)^{n} / n!** · Tiempo medio entre llegadas = **1/λ***
> Narración: La distribución de Poisson, discreta, describe el número de llegadas en un intervalo de tiempo T. Las llegadas son independientes entre intervalos, la probabilidad de una llegada en un intervalo muy corto es proporcional a su duración, y la de más de una es insignificante. La exponencial, continua, describe el tiempo entre llegadas sucesivas. Si el número de llegadas es Poisson, el tiempo entre llegadas es exponencial, con tasa media lambda. La probabilidad de n llegadas en el tiempo T es e a la menos lambda T, por lambda T a la n, entre n factorial. El tiempo medio entre llegadas es uno entre lambda.

### Cálculo con Poisson
- Poisson: número de llegadas en T: `P(n) = e^{−λT} · (λT)^{n} / n!` — λ = tasa media de llegadas
- Tasa por hora (taller: 50 trabajos en 8 h): `λ = 50 / 8 = 6,25 trabajos por hora`
- Tiempo medio entre llegadas: `1/λ = 0,16 h ≈ 9,6 minutos`
> Narración: Un ejemplo, el del taller: llegan cincuenta trabajos por día de ocho horas. La tasa por hora es cincuenta entre ocho, seis coma veinticinco trabajos por hora. El tiempo medio entre llegadas es uno entre seis coma veinticinco, cero coma dieciséis horas, unos nueve coma seis minutos.

### Quiz: La distribución que describe el tiempo entre llegadas sucesivas es la:
- a) Poisson
- b) Exponencial
- c) Binomial
- d) Geométrica
**Correcta: b** — La exponencial describe el tiempo entre llegadas; Poisson el número de llegadas.

### Quiz: La característica básica de la población fuente es su:
- a) Velocidad
- b) Dimensión: finita o infinita
- c) Prioridad
- d) Costo
**Correcta: b** — La dimensión: finita o infinita.

### Quiz: Un calendario de mantenimiento preventivo es un ejemplo de proceso de llegadas:
- a) Aleatorio
- b) Determinista
- c) Poisson
- d) Exponencial
**Correcta: b** — Determinista: reglas prefijadas que fijan el momento de la llegada.

### Caso práctico
**Enunciado:** A una ventanilla llegan en promedio 12 clientes por hora, como un proceso de Poisson. (1) ¿Cuál es λ? (2) ¿Tiempo medio entre llegadas? (3) ¿Qué distribución modela el tiempo entre llegadas? (4) ¿La población fuente es finita o infinita si cualquier persona de la ciudad puede llegar? ==Resuelva.==
**Solución:**
- (1) **λ = 12 clientes por hora**
- (2) **1/λ = 1/12 h = 5 minutos**
- (3) **Exponencial**, con media 1/λ
- (4) **Infinita** (o muy grande): cualquier persona puede llegar

### Resumen para el examen
- **Sistema de colas:** llegadas, espera y servidor; red de colas
- **Población fuente:** finita o infinita
- **Llegadas:** deterministas o aleatorias
- **Poisson:** número de llegadas; **exponencial:** tiempo entre llegadas
- **λ:** tasa; **1/λ:** tiempo medio entre llegadas
> Narración: Para llevar al examen. Un sistema de colas tiene llegadas, espera y servidor. La población fuente es finita o infinita. Las llegadas pueden ser deterministas o aleatorias. Poisson describe el número de llegadas, y la exponencial, el tiempo entre llegadas. Lambda es la tasa, y uno entre lambda, el tiempo medio entre llegadas.

## 06 - Teoría de colas II: notación de Kendall y M-M-1
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 06 - Teoría de colas II: notación de Kendall y M-M-1.json` · Fuente: diapositivas de clase

### Teoría de ==colas== II: Kendall y M/M/1
*Notación de Kendall · factor de utilización · medidas de desempeño*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema seis: teoría de colas, segunda parte, con la notación de Kendall y el modelo M M uno. Después, tres preguntas tipo examen y un caso aplicado.

### Notación de Kendall: A / B / s / K / N / D
| Símbolo | Significa | Valores comunes |
|---|---|---|
| **A** | Distribución de **llegadas** | **M** (markoviana: Poisson o exponencial), **D** (determinista), **G** (general) |
| **B** | Distribución del **servicio** | M, D, G |
| **s** | Número de **servidores** | 1, 2, … |
| **K** | **Capacidad** del sistema | Finita o infinita |
| **N** | **Población** fuente | Finita o infinita |
| **D** | **Disciplina** de servicio | **FIFO**, LIFO, prioridad |

*Nota:* **M/M/1** = llegadas Poisson, servicio exponencial, **un** servidor, capacidad y población infinitas, **FIFO**.
> Narración: La notación de Kendall describe una cola con seis símbolos: A, la distribución de las llegadas; B, la del servicio; s, el número de servidores; K, la capacidad del sistema; N, la población fuente; y D, la disciplina de servicio. M significa markoviana, es decir, Poisson o exponencial; D, determinista; y G, general. Un M M uno tiene llegadas Poisson, servicio exponencial, un servidor, capacidad y población infinitas, y disciplina F I F O.

### Parámetros y estabilidad del M/M/s
**Parámetros**
- **λ:** tasa de llegada (**1/λ** = tiempo medio entre llegadas)
- **μ:** tasa de servicio (**1/μ** = tiempo medio de servicio)
- **Política:** FIFO
**Factor de utilización**
- **M/M/1:** **ρ = λ / μ**
- **M/M/s:** **ρ = λ / (s·μ)**
- El sistema es **estable** si **ρ < 1**
- Si **ρ ≥ 1**, la cola **crece sin límite**
> Narración: Los parámetros son lambda, la tasa de llegada, y mu, la tasa de servicio, con política F I F O. El factor de utilización es rho igual a lambda entre mu para un servidor, y lambda entre s por mu para s servidores. El sistema es estable si rho es menor que uno; si no, la cola crece sin límite.

### M/M/1: medidas de desempeño (ρ < 1)
- Utilización: `ρ = λ / μ`
- Clientes en el sistema (L) y en la cola (Lq): `L = ρ / (1 − ρ)   ·   Lq = ρ² / (1 − ρ)`
- Tiempo en el sistema (W) y en la cola (Wq): `W = 1 / (μ − λ)   ·   Wq = ρ / (μ − λ)`
- Ley de Little: `L = λ · W   ·   Lq = λ · Wq`
> Narración: Para M M uno con rho menor que uno: el número medio de clientes en el sistema es L igual a rho entre uno menos rho, y en la cola, Lq igual a rho al cuadrado entre uno menos rho. El tiempo medio en el sistema es W igual a uno entre mu menos lambda, y en la cola, Wq igual a rho entre mu menos lambda. Y la ley de Little: L igual a lambda por W, y Lq igual a lambda por Wq.

### Ejemplo: cajero automático
- Datos: llegadas cada 8 min, servicio 5 min: `λ = 1/8 = 7,5 por hora   ·   μ = 1/5 = 12 por hora`
- Utilización: `ρ = 7,5 / 12 = 0,625  (estable)`
- Cola: clientes y tiempo: `Lq = 0,625² / 0,375 ≈ 1,04   ·   Wq = 0,625 / 4,5 h ≈ 8,3 min`
- Probabilidad de que haya alguien en la cola: `P(n ≥ 2) = ρ² ≈ 0,39`
> Narración: Ejemplo del cajero: llegadas cada ocho minutos y servicio de cinco minutos. Lambda es siete coma cinco por hora y mu es doce por hora. Rho es siete coma cinco entre doce, cero coma seiscientos veinticinco: el sistema es estable. En la cola hay, en promedio, uno coma cero cuatro clientes, y cada cliente espera ocho coma tres minutos. La probabilidad de que haya alguien en la cola es rho al cuadrado, cerca de cero coma treinta y nueve.

### Quiz: En la notación M/M/1, el primer M indica que las llegadas son:
- a) Deterministas
- b) Markovianas (Poisson / exponencial)
- c) Generales
- d) Por prioridad
**Correcta: b** — M = markoviana: llegadas Poisson o tiempos entre llegadas exponenciales.

### Quiz: Un sistema M/M/1 es estable cuando el factor de utilización cumple:
- a) ρ > 1
- b) ρ = 1
- c) ρ < 1
- d) ρ < 0
**Correcta: c** — Es estable si ρ < 1; si no, la cola crece sin límite.

### Quiz: Si λ = 6 por hora y μ = 10 por hora en una cola M/M/1, ¿cuánto vale ρ?
- a) 0,40
- b) 0,60
- c) 1,67
- d) 4,00
**Correcta: b** — ρ = λ / μ = 6 / 10 = 0,60.

### Caso práctico
**Enunciado:** Una ventanilla recibe 10 clientes por hora (Poisson) y atiende a 15 por hora (exponencial), con un solo empleado. (1) ¿Qué modelo de Kendall es? (2) Calcule ρ. (3) Calcule L. (4) Calcule W en minutos. (5) ¿Qué pasa si λ sube a 15? ==Resuelva.==
**Solución:**
- (1) **M/M/1** con disciplina FIFO
- (2) **ρ = 10 / 15 ≈ 0,67** (estable)
- (3) **L = ρ/(1−ρ) = 0,67/0,33 = 2** clientes
- (4) **W = 1/(μ−λ) = 1/5 h = 12 minutos**
- (5) **ρ = 1**: sistema **inestable**, la cola crece sin límite

### Resumen para el examen
- **Kendall:** A/B/s/K/N/D; **M** = markoviana
- **M/M/1:** Poisson, exponencial, 1 servidor, FIFO
- **ρ = λ/μ** (M/M/s: λ/sμ); **estable si ρ < 1**
- **L = ρ/(1−ρ); Lq = ρ²/(1−ρ); W = 1/(μ−λ); Wq = ρ/(μ−λ)**
- **Ley de Little:** L = λW
> Narración: Para llevar al examen. Kendall: A, B, s, K, N, D, con M de markoviana. M M uno: Poisson, exponencial, un servidor y F I F O. Rho es lambda entre mu, y es estable si es menor que uno. L, Lq, W y Wq con sus fórmulas, y la ley de Little: L igual a lambda por W.

## 07 - Metodología de simulación y diseño experimental
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 07 - Metodología de simulación y diseño experimental.json` · Fuente: diapositivas de clase

### Metodología de ==simulación== y diseño experimental
*Formulación · modelo · programa · validación · diseño experimental · análisis*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema siete: metodología de simulación y diseño experimental. Después, tres preguntas tipo examen y un caso aplicado.

### Metodología de simulación: seis etapas
1. **1. Formulación del problema** — preguntas, hipótesis y resultados a evaluar
2. **2. Diseño del modelo matemático**
3. **3. Programa de ordenador** — diagrama de flujo, datos de entrada y generación de datos
4. **4. Validación**
5. **5. Diseño experimental** — factores y respuestas
6. **6. Análisis de datos**
> Narración: La metodología tiene seis etapas: formulación del problema, diseño del modelo matemático, programa de ordenador, validación, diseño experimental y análisis de datos.

### Formulación del problema
- Incluye: **preguntas** a responder, **hipótesis** a comprobar y **resultados** a evaluar
- Ejemplos: efecto de una **tasa de descuento** en precios y desempleo; efecto de una **regla de producción** en costos
- Hay que saber qué variables **pueden modificarse** y sus **rangos**
- El objetivo puede ser **comprobar varias hipótesis**
> Narración: La formulación del problema incluye las preguntas a responder, las hipótesis a comprobar y los resultados a evaluar. Por ejemplo, el efecto de una tasa de descuento en los precios y el desempleo, o de una regla de producción en los costos. Hay que saber qué variables pueden modificarse y sus rangos, y el objetivo puede ser comprobar varias hipótesis.

### Diseño del modelo y del programa
**Modelo matemático**
- Relaciona variables **endógenas** (que podemos **controlar o estimar**) con **exógenas** (**escapan** al control; aleatorias o tendencias)
- Debe ser **ni muy simple ni muy complejo**
- Hay que **estimar parámetros y rangos**
**Programa**
- **Diagrama de flujo** de la secuencia lógica de sucesos
- **Datos de entrada y condiciones iniciales** (prueba y error)
- **Generación de datos**: proceso aleatorio para la distribución de las variables exógenas
> Narración: El modelo matemático relaciona variables endógenas, que podemos controlar o estimar, con variables exógenas, que escapan a nuestro control y pueden ser aleatorias. Debe ser ni muy simple ni muy complejo, y hay que estimar parámetros y rangos. El programa requiere un diagrama de flujo de la secuencia lógica de sucesos, datos de entrada y condiciones iniciales, y generación de datos, con un proceso aleatorio para la distribución de las variables exógenas.

### Validación del modelo
**Dos pruebas**
- **Datos históricos:** buena comparación entre valores simulados y datos históricos
- **Exactitud de proyección:** exactitud de las predicciones frente al sistema real
**Criterios**
- Se usa **prueba y error**
- Se define una **proposición predictiva**: se conoce su **grado de verdad** (probabilidad)
- Definir **criterios de tiempo significativos** para no atribuir resultados al **azar**
> Narración: Hay dos pruebas de validación: con datos históricos, comparando los valores simulados con los históricos, y de exactitud de proyección, que evalúa las predicciones frente al sistema real. Se usa prueba y error, con una proposición predictiva, de la cual se conoce su grado de verdad como probabilidad. Y se definen criterios de tiempo significativos para que los resultados no se atribuyan al azar.

### Diseño experimental
| Concepto | Idea |
|---|---|
| **Factor** y **respuesta** | El **factor** es la variable que se manipula; la **respuesta**, la que se mide (p. ej. utilidad) |
| Factor **controlado / observado** | Controlado: el investigador fija sus niveles; observado: solo se mide y registra |
| Factor **cuantitativo / cualitativo** | Cuantitativo: niveles numéricos; cualitativo: p. ej. una política |
| **Convergencia estocástica** | Más observaciones, promedios más cercanos a los de la población; puede ser **lenta** → técnicas tipo **Montecarlo** |
| **Exceso de factores** | Muchas combinaciones (p. ej. 1.500): analizar **efectos principales** |
| **Motivo** y **respuestas múltiples** | **Optimizar** la respuesta o **investigar** relaciones; varias respuestas → tratar como varios experimentos |
> Narración: En el diseño experimental, el factor es la variable que se manipula y la respuesta es la que se mide. El factor puede ser controlado, si el investigador fija sus niveles, u observado, si solo se mide. Puede ser cuantitativo o cualitativo. La convergencia estocástica indica que con más observaciones los promedios se acercan a los de la población, aunque puede ser lenta; se usan técnicas tipo Montecarlo. Con exceso de factores, se analizan los efectos principales. El motivo puede ser optimizar la respuesta o investigar relaciones, y con respuestas múltiples se tratan como varios experimentos.

### Quiz: Las variables que escapan al control del modelador y pueden ser aleatorias son las:
- a) Endógenas
- b) Exógenas
- c) De control
- d) Factores controlados
**Correcta: b** — Las exógenas escapan al control; las endógenas se pueden controlar o estimar.

### Quiz: En un experimento, la variable que se mide como resultado (p. ej. la utilidad) es la:
- a) Factor
- b) Respuesta
- c) Convergencia
- d) Hipótesis
**Correcta: b** — Respuesta: lo que se mide; factor: lo que se manipula.

### Quiz: Comparar los valores simulados con los datos históricos es una prueba de:
- a) Formulación
- b) Validación
- c) Programación
- d) Optimización
**Correcta: b** — Validación con datos históricos.

### Caso práctico
**Enunciado:** Una empresa simula el efecto de 4 políticas de inventario sobre sus costos. (1) ¿Qué es factor y qué es respuesta? (2) ¿El factor «política» es cuantitativo o cualitativo? (3) ¿Cómo validan el modelo? (4) ¿Por qué repetir las corridas? (5) Si hay 1.500 combinaciones de factores, ¿qué hacen? ==Resuelva.==
**Solución:**
- (1) **Factor:** la política de inventario; **respuesta:** el costo
- (2) **Cualitativo** (una política, no un número)
- (3) Comparando con **datos históricos** y la **exactitud de proyección**
- (4) Hay **variables aleatorias**: la **convergencia estocástica** exige más observaciones
- (5) Un análisis **menos complejo**, solo con los **efectos principales**

### Resumen para el examen
- **6 etapas:** problema, modelo, programa, validación, diseño experimental, análisis
- **Endógenas** (controlables) vs **exógenas** (no controlables)
- **Validación:** datos históricos y exactitud de proyección
- **Factor** (manipula) y **respuesta** (mide)
- **Convergencia estocástica** y técnicas **Montecarlo**
> Narración: Para llevar al examen. Seis etapas: problema, modelo, programa, validación, diseño experimental y análisis. Variables endógenas, controlables, y exógenas, no controlables. Validación con datos históricos y exactitud de proyección. El factor se manipula y la respuesta se mide. Y la convergencia estocástica se acelera con técnicas Montecarlo.

## 08 - Simulación con Arena
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 08 - Simulación con Arena.json` · Fuente: diapositivas de clase

### Simulación con ==Arena==
*Orientación al proceso · SIMAN · módulos básicos · ejemplo de célula productiva*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema ocho: simulación con Arena. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es Arena?
- Combina la **facilidad de uso** de simuladores de alto nivel con la **flexibilidad** de los lenguajes de simulación
- Herramienta **orientada al proceso**: describe la experiencia de la **entidad** al fluir por el sistema
- Más natural que la orientación al **evento**, que exige controlar todo
- Construida sobre **SIMAN** (Simulation Modeling and Analysis): permite modificar el **código subyacente**
> Narración: Arena combina la facilidad de uso de los simuladores de alto nivel con la flexibilidad de los lenguajes de simulación. Es una herramienta orientada al proceso: describe la experiencia de la entidad al fluir por el sistema, lo cual es más natural que la orientación al evento. Está construida sobre SIMAN, que permite modificar el código subyacente.

### Construcción de modelos en Arena
**Dos tipos de módulos**
- **Diagrama de flujo:** formas conectadas que describen la **lógica del proceso**, con animación
- **Datos:** información del modelo, parámetros editables en **hoja de cálculo**
**Barra de proyectos**
- **Basic Process:** módulos básicos
- **Reports:** resultados de la simulación
- **Navigate:** vistas y submodelos
- Otros: Advanced Process, Advanced Transfer, Blocks and Elements
> Narración: En Arena hay dos tipos de módulos: de diagrama de flujo, formas conectadas que describen la lógica del proceso, y de datos, con la información del modelo, editable en una hoja de cálculo. La barra de proyectos tiene el panel Basic Process, con los módulos básicos; Reports, con los resultados; y Navigate, para vistas y submodelos. Hay otros paneles, como Advanced Process, Advanced Transfer y Blocks and Elements.

### Entidades
- Personas u objetos, **reales o imaginarios**, que son **producidos o atendidos**
- Su movimiento por el sistema **cambia el estado**
- Son **dinámicas**: se **crean**, circulan y **salen**
- Tienen **atributos** (tiempo de llegada, prioridad, color…) que las diferencian
> Narración: Las entidades son personas u objetos, reales o imaginarios, que están siendo producidos o atendidos. Su movimiento por el sistema cambia el estado. Son dinámicas: se crean, circulan y salen. Y tienen atributos, como el tiempo de llegada, la prioridad o el color, que las diferencian.

### Módulos básicos del panel Basic Process
| Módulo | Función |
|---|---|
| **Create** | **Punto de partida**: crea entidades según un **tiempo entre llegadas** |
| **Process** | **Procesamiento** principal; captura y libera **recursos**; asigna el tiempo de proceso |
| **Dispose** | **Punto final**: elimina entidades, registrando estadísticas |
| **Assign** | Asigna valores a **variables, atributos**, tipos de entidad |
| **Decide** | **Decisiones** por condición o por **probabilidad** |
| **Record** | **Recopila estadísticas** (tiempo entre salidas, costos…) |
> Narración: Los módulos básicos: Create, el punto de partida, crea entidades según un tiempo entre llegadas. Process, el procesamiento principal, captura y libera recursos y asigna el tiempo de proceso. Dispose, el punto final, elimina entidades registrando estadísticas. Assign asigna valores a variables y atributos. Decide toma decisiones por condición o por probabilidad. Y Record recopila estadísticas.

### Módulos de datos y ejemplo
**Módulos de datos**
- **Schedule:** calendarios de recursos o de llegadas
- **Failure:** fallas de recursos
- **Statistics:** estadísticas adicionales y archivos de salida
**Ejemplo: célula productiva**
- Torno **NORM(3,1)** → taladro **TRIA(2;3;4,5)** con **operador** → rectificadora **NORM(3,5;1,5)** (minutos)
- Llegadas de piezas: **EXPO(3,5)** minutos
- Simular **50 horas**
> Narración: Los módulos de datos incluyen Schedule, para calendarios de recursos o llegadas; Failure, para fallas de recursos; y Statistics, para estadísticas adicionales y archivos de salida. En el ejemplo de la célula productiva: un torno con tiempo normal de media tres y desviación uno, un taladro con tiempo triangular de dos, tres y cuatro coma cinco, que necesita un operador, y una rectificadora con tiempo normal de tres coma cinco y uno coma cinco. Las piezas llegan cada exponencial de tres coma cinco minutos, y se simula durante cincuenta horas.

### Quiz: Arena es una herramienta de simulación orientada:
- a) Al evento
- b) Al proceso
- c) Solo al código
- d) A la base de datos
**Correcta: b** — Orientada al proceso: describe la experiencia de la entidad en el sistema.

### Quiz: ¿Qué módulo de Arena es el punto de partida de las entidades?
- a) Dispose
- b) Create
- c) Decide
- d) Record
**Correcta: b** — Create crea entidades y es el punto de partida.

### Quiz: Para decidir que el 30 % de las piezas vaya a reproceso se usa el módulo:
- a) Decide
- b) Assign
- c) Dispose
- d) Create
**Correcta: a** — Decide: decisiones por condición o por probabilidad.

### Caso práctico
**Enunciado:** Modelan en Arena una caja de supermercado. (1) ¿Qué módulo crea a los clientes? (2) ¿Cuál representa el cobro con el cajero como recurso? (3) ¿Cómo mandar el 20 % de clientes a una caja rápida? (4) ¿Qué módulo da por terminado al cliente? (5) ¿Para qué sirve Record? ==Resuelva.==
**Solución:**
- (1) **Create**, con un tiempo entre llegadas (p. ej. EXPO)
- (2) **Process**, capturando y liberando el **recurso cajero**
- (3) **Decide**, por **probabilidad** (20 % / 80 %)
- (4) **Dispose**: punto final de la entidad
- (5) **Record** recopila **estadísticas** (tiempos, costos…)

### Resumen para el examen
- **Arena:** orientada al **proceso**; sobre **SIMAN**
- Módulos de **diagrama de flujo** y de **datos**
- **Create → Process → Decide → Assign → Record → Dispose**
- **Entidades** con **atributos**; **recursos** en Process
- **Schedule, Failure, Statistics**
> Narración: Para llevar al examen. Arena está orientada al proceso y se basa en SIMAN. Tiene módulos de diagrama de flujo y de datos. El flujo típico: Create, Process, Decide, Assign, Record y Dispose. Las entidades tienen atributos, y los recursos se usan en Process. Y los módulos de datos son Schedule, Failure y Statistics.

## 09 - Patrones aleatorios, números aleatorios y algoritmos de simulación discreta
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 09 - Patrones aleatorios, números aleatorios y algoritmos de simulación discreta.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Patrones ==aleatorios== y simulación discreta
*Distribuciones · números pseudoaleatorios · transformada inversa · eventos discretos*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema nueve: patrones aleatorios, números aleatorios y algoritmos de simulación de eventos discretos. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Distribuciones de probabilidad más usadas
| Distribución | Tipo | Uso típico |
|---|---|---|
| **Exponencial** | Continua | Tiempo **entre llegadas** o de servicio; parámetro **λ**; media **1/λ** |
| **Normal** | Continua | Tiempos de proceso, errores de medida; **media μ** y **desviación σ** |
| **Binomial** | Discreta | **Número de éxitos** en **n** ensayos independientes con probabilidad **p** |
| **Poisson** | Discreta | **Número de llegadas** en un intervalo; parámetro **λ** |
| **Geométrica** | Discreta | **Número de ensayos hasta el primer éxito** |
> Narración: La exponencial es continua y modela el tiempo entre llegadas o de servicio; su media es uno entre lambda. La normal es continua y modela tiempos de proceso o errores, con media y desviación. La binomial es discreta y cuenta éxitos en n ensayos independientes. La Poisson es discreta y cuenta llegadas en un intervalo. Y la geométrica cuenta los ensayos hasta el primer éxito.

### Identificar patrones en sistemas aleatorios
- Se **recogen datos** del sistema real (llegadas, tiempos de servicio)
- Se **grafica un histograma** para ver la forma
- Se **propone una distribución** y se estiman sus parámetros
- Se verifica con **pruebas de bondad de ajuste** (p. ej. chi-cuadrado, Kolmogorov-Smirnov)
- Ese ajuste alimenta los **datos de entrada** del modelo
> Narración: Para identificar patrones en sistemas aleatorios, se recogen datos del sistema real, se grafica un histograma para ver la forma, se propone una distribución y se estiman sus parámetros, y se verifica con pruebas de bondad de ajuste, como chi cuadrado o Kolmogorov Smirnov. Ese ajuste alimenta los datos de entrada del modelo.

### Números aleatorios y transformada inversa
**Números pseudoaleatorios**
- Los genera un **algoritmo determinista**: parecen aleatorios pero son **reproducibles** (semilla)
- **Congruencial lineal:** **X(n+1) = (a·X(n) + c) mod m**
- Se normalizan **u = X/m** en el intervalo **(0, 1)**
- Deben ser **uniformes e independientes**
**Variables aleatorias: transformada inversa**
- Se genera **u ~ Uniforme(0,1)** y se invierte la **función de distribución**
- **Exponencial:** **x = −ln(1 − u) / λ**
- Así se obtiene, por ejemplo, el **tiempo entre llegadas** simulado
> Narración: Los números pseudoaleatorios los genera un algoritmo determinista; parecen aleatorios pero son reproducibles con una semilla. El método congruencial lineal es X de n más uno igual a a por X de n más c, módulo m. Se normalizan dividiendo entre m para obtener u entre cero y uno, y deben ser uniformes e independientes. Para generar variables aleatorias se usa la transformada inversa: se genera u uniforme entre cero y uno y se invierte la función de distribución. En la exponencial, x es menos logaritmo natural de uno menos u, entre lambda.

### Simulación de eventos discretos
1. **1. Inicializar** — reloj en 0, estado inicial y primeros eventos en la lista
2. **2. Tomar el próximo evento** — de la lista de eventos (el de menor tiempo)
3. **3. Avanzar el reloj** — directamente al tiempo de ese evento
4. **4. Ejecutar y actualizar** — cambiar el estado y programar nuevos eventos
5. **5. Repetir** — hasta el fin de la simulación y reportar estadísticas
> Narración: En la simulación de eventos discretos: uno, se inicializa el reloj en cero, el estado inicial y los primeros eventos en la lista. Dos, se toma el próximo evento de la lista, el de menor tiempo. Tres, se avanza el reloj directamente al tiempo de ese evento. Cuatro, se ejecuta el evento, se actualiza el estado y se programan nuevos eventos. Y cinco, se repite hasta el fin de la simulación y se reportan estadísticas.

### Lenguajes de simulación
**Orientados a eventos**
- El modelador **describe cada evento** (llegada, fin de servicio) y cómo cambia el estado
- **Control total**, pero más trabajo
**Orientados a procesos**
- Se describe la **experiencia de la entidad** al fluir por el sistema
- Más **natural** y rápido; ejemplo: **Arena**
*Características generales: **reloj de simulación**, **lista de eventos**, generación de **números aleatorios**, recolección de **estadísticas**.*
> Narración: Los lenguajes orientados a eventos exigen describir cada evento, como una llegada o un fin de servicio, y cómo cambia el estado: dan control total pero más trabajo. Los orientados a procesos describen la experiencia de la entidad al fluir por el sistema; son más naturales y rápidos, como Arena. Todos tienen reloj de simulación, lista de eventos, generación de números aleatorios y recolección de estadísticas.

### Quiz: La distribución que cuenta los ensayos hasta el primer éxito es la:
- a) Binomial
- b) Poisson
- c) Geométrica
- d) Normal
**Correcta: c** — Geométrica: número de ensayos hasta el primer éxito.

### Quiz: La fórmula X(n+1) = (a·X(n) + c) mod m corresponde al generador:
- a) De Poisson
- b) Congruencial lineal
- c) De la transformada inversa
- d) Normal
**Correcta: b** — Congruencial lineal: generador de números pseudoaleatorios.

### Quiz: En la simulación de eventos discretos, el reloj avanza:
- a) Un segundo cada vez
- b) Directamente al tiempo del próximo evento
- c) Solo al final
- d) Aleatoriamente
**Correcta: b** — El reloj salta al tiempo del próximo evento de la lista.

### Caso práctico
**Enunciado:** Simulan las llegadas a una caja con λ = 0,5 por minuto (exponencial). (1) ¿Qué distribución modela el tiempo entre llegadas y cuál es su media? (2) Con u = 0,63, calcule el tiempo entre llegadas (ln(0,37) ≈ −1). (3) ¿Cómo comprueba que los datos reales se ajustan? (4) ¿Cómo avanza el reloj del modelo? ==Resuelva.==
**Solución:**
- (1) **Exponencial**; media **1/λ = 2 minutos**
- (2) **x = −ln(1 − 0,63)/0,5 = −(−1)/0,5 = 2 minutos**
- (3) **Histograma** y **prueba de bondad de ajuste** (chi-cuadrado o K-S)
- (4) **Salta al próximo evento** de la lista de eventos

### Resumen para el examen
- **Exponencial, normal** (continuas); **binomial, Poisson, geométrica** (discretas)
- **Ajuste:** histograma + pruebas de bondad de ajuste
- **Pseudoaleatorios:** congruencial lineal; **transformada inversa**: x = −ln(1−u)/λ
- **Eventos discretos:** reloj, lista de eventos, saltos al próximo evento
- Lenguajes por **eventos** o por **procesos** (Arena)
> Narración: Para llevar al examen. Exponencial y normal son continuas; binomial, Poisson y geométrica son discretas. El ajuste se hace con histograma y pruebas de bondad de ajuste. Pseudoaleatorios con el método congruencial lineal y variables con la transformada inversa. En eventos discretos, el reloj salta al próximo evento de la lista. Y los lenguajes pueden ser por eventos o por procesos, como Arena.

## 10 - Econometría y modelos econométricos
*Spec:* `specs/Métricas, Modelación y Simulación de Sistemas - 10 - Econometría y modelos econométricos.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Econometría== y modelos econométricos
*Regresión lineal · mínimos cuadrados · R² · pronóstico*
<sub>Repaso privados · Métricas, Modelación y Simulación de Sistemas</sub>
> Narración: Repaso de métricas, modelación y simulación de sistemas. Tema diez: econometría y modelos econométricos. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es la econometría?
- Combina **economía, matemática y estadística** para **estimar relaciones** entre variables
- Aplica **modelos matemáticos** a datos reales
- Sirve para **pronosticar** y **evaluar políticas**
- Se relaciona con la **simulación**: ambos usan modelos para responder preguntas
> Narración: La econometría combina economía, matemática y estadística para estimar relaciones entre variables. Aplica modelos matemáticos a datos reales, y sirve para pronosticar y evaluar políticas. Se relaciona con la simulación, porque ambas usan modelos para responder preguntas.

### Modelo de regresión lineal simple
- Modelo: `Y = β0 + β1·X + ε` — Y: variable dependiente · X: independiente · ε: error
- Interpretación: `β1 = cambio esperado en Y por cada unidad de X`
- Estimación por mínimos cuadrados: `minimizar Σ (Yi − β0 − β1·Xi)²`
- Bondad de ajuste: `R² = proporción de la variación de Y explicada por X (0 a 1)`
> Narración: El modelo de regresión lineal simple es Y igual a beta cero más beta uno por X más un error epsilon. Y es la variable dependiente, X la independiente y epsilon el error. Beta uno es el cambio esperado en Y por cada unidad de X. Se estima por mínimos cuadrados, minimizando la suma de los errores al cuadrado. Y R cuadrado indica la proporción de la variación de Y explicada por X, entre cero y uno.

### Variables y supuestos
**Variables**
- **Dependiente (Y):** la que se **explica o pronostica**
- **Independiente (X):** la que **explica**
- En regresión múltiple hay **varias X**
**Supuestos clásicos**
- **Linealidad** de la relación
- Errores con **media cero** y **varianza constante**
- Errores **independientes** y normales
- **Sin multicolinealidad** fuerte entre las X
> Narración: La variable dependiente es la que se explica o pronostica, y la independiente es la que explica. En regresión múltiple hay varias variables independientes. Los supuestos clásicos son: linealidad de la relación, errores con media cero y varianza constante, errores independientes y normales, y sin multicolinealidad fuerte entre las variables independientes.

### Ejemplo: ventas y publicidad
- Modelo estimado: `Ventas = 20 + 3·Publicidad  (miles de Q)`
- Interpretación de β1 = 3: `cada Q1.000 más en publicidad → +Q3.000 en ventas`
- Pronóstico con Publicidad = 10: `Ventas = 20 + 3·10 = 50  (miles de Q)`
- Si R² = 0,85: `la publicidad explica el 85 % de la variación de las ventas`
> Narración: Un ejemplo: ventas igual a veinte más tres por publicidad, en miles de quetzales. Beta uno es tres: cada mil quetzales más en publicidad aumentan las ventas en tres mil. Con publicidad de diez, el pronóstico de ventas es veinte más treinta, cincuenta mil. Y si R cuadrado es cero coma ochenta y cinco, la publicidad explica el ochenta y cinco por ciento de la variación de las ventas.

### Quiz: En Y = β0 + β1X + ε, la variable Y es la:
- a) Independiente
- b) Dependiente
- c) Error
- d) Constante
**Correcta: b** — Y es la variable dependiente; X, la independiente.

### Quiz: El método más usado para estimar los coeficientes de una regresión lineal es:
- a) Mínimos cuadrados
- b) Transformada inversa
- c) Congruencial lineal
- d) Histograma
**Correcta: a** — Mínimos cuadrados: minimiza la suma de errores al cuadrado.

### Quiz: Un R² de 0,90 significa que:
- a) El modelo se equivoca el 90 %
- b) X explica el 90 % de la variación de Y
- c) El error es 0,90
- d) β1 vale 0,90
**Correcta: b** — R² es la proporción de la variación de Y explicada por el modelo.

### Caso práctico
**Enunciado:** Una tienda estima: Ventas = 40 + 2·Visitas (ventas en miles de Q, visitas en cientos). (1) ¿Cuál es la variable dependiente? (2) Interprete β1 = 2. (3) Pronostique con 15 cientos de visitas. (4) Con R² = 0,60, ¿qué concluye? (5) ¿Cómo se relaciona con la simulación? ==Resuelva.==
**Solución:**
- (1) **Ventas** (dependiente); **visitas** es independiente
- (2) Cada **100 visitas más** → **+Q2.000** en ventas
- (3) **40 + 2·15 = 70** → Q70.000
- (4) Las visitas explican el **60 %** de la variación; el 40 % depende de **otros factores**
- (5) El modelo estimado puede ser **entrada de una simulación** para evaluar escenarios

### Resumen para el examen
- **Econometría:** economía + matemática + estadística
- **Y = β0 + β1X + ε** (dependiente e independiente)
- **Mínimos cuadrados** estima los coeficientes
- **R²:** proporción de variación explicada
- Sirve para **pronosticar** y **evaluar políticas**
> Narración: Para llevar al examen. La econometría combina economía, matemática y estadística. El modelo es Y igual a beta cero más beta uno X más error, con variable dependiente e independiente. Mínimos cuadrados estima los coeficientes. R cuadrado es la proporción de variación explicada. Y sirve para pronosticar y evaluar políticas.

