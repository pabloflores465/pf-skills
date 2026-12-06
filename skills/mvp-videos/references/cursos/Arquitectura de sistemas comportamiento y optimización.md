# Arquitectura de sistemas comportamiento y optimización

Videos: 12. Nombre en las specs: Arquitectura de Sistemas, Comportamiento y Optimización.

## 01 - Fundamentos: arquitectura de sistemas, rol del arquitecto y contenedores Docker
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 01 - Fundamentos: arquitectura de sistemas, rol del arquitecto y contenedores Docker.json` · Fuente: diapositivas de clase

### Fundamentos de ==arquitectura== y Docker
*Arquitectura · rol del arquitecto · contenedores · 3 preguntas y un caso*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas, comportamiento y optimización. Tema uno: fundamentos de arquitectura, el rol del arquitecto y contenedores Docker. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es arquitectura de sistemas?
- **ANSI/IEEE 1471-2000:** la organización fundamental de un sistema: sus **componentes**, sus **relaciones** entre sí y con el ambiente, y los **principios** que gobiernan su diseño y evolución
- Es un **modelo conceptual** con estructura, comportamiento y vistas
- **Sistema informático** = hardware + software + personas
- **Patrón de arquitectura:** estrategia con esquema estructural que resuelve problemas recurrentes
> Narración: Según el estándar A N S I I E E E mil cuatrocientos setenta y uno, la arquitectura es la organización fundamental de un sistema: sus componentes, sus relaciones entre sí y con el ambiente, y los principios que gobiernan su diseño y evolución. Es un modelo conceptual con estructura, comportamiento y vistas. Un sistema informático es hardware, software y personas. Y un patrón de arquitectura es una estrategia, con un esquema estructural, que resuelve problemas recurrentes.

### Preguntas para estudiar una arquitectura
1. **Decisiones y requerimientos** — ¿qué decisiones la definieron? ¿cuáles fueron los requerimientos?
2. **Modularización y conexiones** — ¿cómo se descompuso? ¿están claras las conexiones entre componentes?
3. **Resultado y usuarios** — performance obtenido vs esperado; usuarios esperados vs reales
4. **Escalabilidad y presupuesto** — ¿es escalable? ¿el presupuesto era acorde a los requerimientos?
> Narración: Para estudiar una arquitectura hay preguntas clave. Qué decisiones la definieron y cuáles fueron los requerimientos. Cómo se descompuso y modularizó, y si están claras las conexiones entre componentes. Cuál es el resultado obtenido contra el esperado, y cuántos usuarios se esperaban contra los reales. Y si el sistema es escalable y si el presupuesto era acorde a los requerimientos.

### Tipos de arquitectura
| Tipo | Qué define |
|---|---|
| Empresarial | Estrategia de negocio, gobernabilidad, organización y procesos clave |
| De tecnología | Hardware y software necesarios para desplegar los servicios |
| De datos | Estructura lógica y física de los datos y recursos de información |
| De aplicaciones | Plan de los sistemas, su interacción y su relación con los procesos de negocio |

*Nota:* Datos y aplicaciones forman la **arquitectura de sistemas de información**.
> Narración: Hay varios tipos de arquitectura. La empresarial define la estrategia de negocio, la gobernabilidad y los procesos clave. La de tecnología describe el hardware y software para desplegar los servicios. La arquitectura de sistemas de información incluye la de datos, que define la estructura lógica y física de los datos, y la de aplicaciones, que es el plan de los sistemas, su interacción y su relación con los procesos de negocio.

### Habilidades del arquitecto de software
- **Experiencia en el dominio** del problema, para dar soluciones óptimas
- **Liderazgo** y autoridad para tomar decisiones técnicas
- **Comunicación:** ganar confianza, persuadir y orientar; respeto del equipo, el PM y los stakeholders
- **Orientación a objetivos** y proactividad, centrada en resultados
> Narración: El arquitecto necesita cuatro habilidades. Experiencia en el dominio del problema. Liderazgo, con autoridad para tomar decisiones técnicas. Comunicación, para ganar confianza, persuadir y orientar, con el respeto del equipo, del P M y de los interesados. Y orientación a objetivos y proactividad, centrándose en los resultados.

### Contenedor frente a máquina virtual
**Contenedor**
- Comparte el **kernel del host**
- Corre como un **proceso** discreto: **ligero**
- Portátil, escalable e intercambiable
**Máquina virtual**
- Ejecuta un **SO invitado completo**
- Accede a recursos mediante el **hypervisor**
- Consume **más recursos** de los que la aplicación necesita
> Narración: Un contenedor comparte el kernel de la máquina host y corre como un proceso discreto, por eso es ligero, portátil y escalable. Una máquina virtual, en cambio, ejecuta un sistema operativo invitado completo, accede a los recursos mediante el hypervisor y consume más recursos de los que la aplicación necesita.

### Docker: de la imagen al contenedor
**Imagen → docker run → Contenedor**
- **Imagen**: plantilla con código, librerías, variables y dependencias
- **docker run**: se instancia la imagen
- **Contenedor**: imagen en ejecución
*Comandos básicos: `docker pull`, `docker run`, `docker ps`, `docker image ls`. Docker es una plataforma **open source**.*
> Narración: Docker es una plataforma open source para empaquetar aplicaciones en contenedores. La imagen es la plantilla con todo lo necesario: código, librerías, variables de entorno y dependencias. Un contenedor es una imagen instanciada, o sea, en ejecución. Los comandos básicos son docker pull, docker run, docker ps y docker image ls.

### Quiz: ¿Qué diferencia a un contenedor Docker de una máquina virtual?
- a) El contenedor ejecuta un SO invitado completo
- b) El contenedor comparte el kernel del host
- c) El contenedor requiere un hypervisor
- d) El contenedor consume más recursos
**Correcta: b** — El contenedor comparte el kernel del host y corre como proceso: es ligero.

### Quiz: Un contenedor Docker es, en esencia:
- a) Una plantilla sin ejecutar
- b) Un archivo de configuración
- c) Una imagen instanciada, en ejecución
- d) Un hypervisor
**Correcta: c** — La imagen es la plantilla; el contenedor es esa imagen en ejecución.

### Quiz: Define la estrategia de negocio, la gobernabilidad y los procesos clave de una organización:
- a) Arquitectura de datos
- b) Arquitectura de aplicaciones
- c) Arquitectura de tecnología
- d) Arquitectura empresarial
**Correcta: d** — La arquitectura empresarial define estrategia, gobernabilidad y procesos de negocio clave.

### Caso práctico
**Enunciado:** Como arquitectos, una empresa les pide: (1) un pipeline con GitHub, Jenkins y Docker con tres ambientes, (2) que solo una persona apruebe los pull requests, (3) que antes del merge pasen revisión de código, unit tests y SonarQube, (4) justificar por qué usar contenedores y no máquinas virtuales. ==Proponga la solución.==
**Solución:**
- (1) Ambientes por branch: **dev**, **uat/QA** y **master (producción)**; cada merge actualiza su ambiente
- (2) Solo el **lead developer** aprueba los pull requests, asegurando que QA se complete
- (3) Si falla revisión, unit tests o SonarQube: **correo** al lead developer y al product owner
- (4) Contenedores: **ligeros**, **portátiles** y **escalables**; comparten el kernel
- Imagen única promovida entre ambientes: mismo comportamiento en dev, UAT y producción

### Resumen para el examen
- **Arquitectura:** componentes, relaciones y principios de diseño y evolución (IEEE 1471)
- **Tipos:** empresarial, tecnología, datos y aplicaciones
- **Arquitecto:** dominio, liderazgo, comunicación, orientación a objetivos
- **Contenedor** comparte el kernel (ligero); **VM** corre un SO completo
- **Imagen** = plantilla; **contenedor** = imagen en ejecución
> Narración: Para llevar al examen. Arquitectura: componentes, relaciones y principios de diseño y evolución. Tipos: empresarial, tecnología, datos y aplicaciones. El arquitecto necesita dominio, liderazgo, comunicación y orientación a objetivos. El contenedor comparte el kernel y es ligero; la máquina virtual corre un sistema operativo completo. Y la imagen es la plantilla, mientras que el contenedor es la imagen en ejecución.

## 02 - Patrones clásicos: capas, tuberías y filtros, cliente-servidor, maestro-esclavo y broker
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 02 - Patrones clásicos: capas, tuberías y filtros, cliente-servidor, maestro-esclavo y broker.json` · Fuente: diapositivas de clase

### Patrones ==clásicos== de arquitectura
*Capas · tuberías y filtros · cliente-servidor · maestro-esclavo · broker*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema dos: patrones clásicos de arquitectura. Veremos capas, tuberías y filtros, cliente servidor, maestro esclavo y broker. Después, tres preguntas tipo examen y un caso aplicado.

### Capas
**Presentación → Negocio → Datos**
- **Presentación**: interfaz de usuario
- **Negocio**: reglas y lógica
- **Datos**: persistencia
*Niveles de abstracción **apilados**; cada capa **solo usa la inferior**. Facilita **mantenimiento y reemplazo**. Riesgo: **sobrecarga** por atravesar capas.*
> Narración: En capas, los niveles de abstracción se apilan: presentación, negocio y datos. Cada capa solo usa a la capa inferior. Esto facilita el mantenimiento y el reemplazo de una capa. El riesgo es la sobrecarga por tener que atravesar todas las capas.

### Tuberías y filtros
**Entrada → Filtro → Filtro → Salida**
- **Entrada**: datos de origen
- **Filtro**: transforma
- **Filtro**: transforma
- **Salida**: resultado
***Filtros** transforman, **tuberías** conectan. Ejemplos: compiladores, **E T L**, pipes de Unix. Filtros **reutilizables e independientes**.*
> Narración: En tuberías y filtros, los datos fluyen por filtros que los transforman, unidos por tuberías que los conectan. Ejemplos: compiladores, procesos E T L y los pipes de Unix. Los filtros son reutilizables e independientes entre sí.

### Cliente-servidor
**Clientes → Protocolo → Servidor**
- **Clientes**: muchos, piden servicios
- **Protocolo**: HTTP, SQL
- **Servidor**: ofrece los servicios
*Un servidor atiende a **muchos clientes**. Evoluciona a **N capas**.*
> Narración: En cliente servidor, un servidor ofrece servicios a muchos clientes mediante un protocolo, como H T T P o S Q L. Esta arquitectura evoluciona hacia N capas.

### Maestro-esclavo
**Funcionamiento**
- El **maestro** reparte el trabajo entre **esclavos idénticos**
- El maestro **combina** los resultados
- Útil en **computación paralela**
**Réplicas de BD**
- **Escritura** en el maestro
- **Lectura** en los esclavos
- Reparte la carga de consultas
> Narración: En maestro esclavo, el maestro reparte el trabajo entre esclavos idénticos y combina los resultados. Se usa en computación paralela. En réplicas de bases de datos, la escritura va al maestro y la lectura se reparte entre los esclavos.

### Broker (corredor)
**Cliente → Broker → Servidores / dispositivos**
- **Cliente**: envía una petición
- **Broker**: recibe y enruta
- **Servidores / dispositivos**: registrados en el broker
*Middleware de mensajería. Ejemplo ADD: la **lámpara inteligente** reenvía órdenes a **N bombillas**.*
> Narración: El broker es un componente intermedio que recibe las peticiones y las enruta a los servidores o dispositivos registrados. Es un middleware de mensajería. Por ejemplo, en la lámpara inteligente, el broker reenvía las órdenes a muchas bombillas.

### Resumen comparativo
| Patrón | Idea clave |
|---|---|
| Capas | Niveles apilados; cada una usa la inferior |
| Tuberías y filtros | Datos transformados paso a paso |
| Cliente-servidor | Un servidor, muchos clientes |
| Maestro-esclavo | Reparto de trabajo y réplicas |
| Broker | Intermediario que enruta peticiones |
> Narración: Resumiendo: capas son niveles apilados. Tuberías y filtros transforman datos paso a paso. Cliente servidor tiene un servidor y muchos clientes. Maestro esclavo reparte trabajo y réplicas. Y el broker es un intermediario que enruta peticiones.

### Quiz: Una base de datos recibe todas las escrituras en un nodo y reparte las lecturas entre varias réplicas. ¿Qué patrón es?
- a) Broker
- b) Capas
- c) Tuberías y filtros
- d) Maestro-esclavo
**Correcta: d** — Escritura en el maestro y lectura en los esclavos: maestro-esclavo.

### Quiz: Un componente intermedio recibe peticiones y las enruta a los dispositivos registrados. ¿Qué patrón es?
- a) Broker
- b) Cliente-servidor
- c) Capas
- d) Maestro-esclavo
**Correcta: a** — El broker recibe y enruta peticiones a los servidores o dispositivos registrados.

### Quiz: ¿Cuál es el principal riesgo de la arquitectura en capas?
- a) Los filtros no son reutilizables
- b) Un único servidor atiende a todos
- c) Sobrecarga por atravesar varias capas
- d) No permite reemplazar una capa
**Correcta: c** — Cada petición debe atravesar capas: puede haber sobrecarga.

### Caso práctico
**Enunciado:** Un sistema de ventas: (1) un navegador pide páginas a un servidor central, (2) el reporte nocturno limpia, convierte y carga datos en pasos encadenados, (3) las consultas pesadas se reparten entre réplicas de solo lectura, (4) las órdenes a miles de sensores pasan por un intermediario. ==Asigne el patrón a cada punto.==
**Solución:**
- (1) **Cliente-servidor**: el servidor ofrece servicios a muchos clientes
- (2) **Tuberías y filtros**: pasos encadenados, estilo E T L
- (3) **Maestro-esclavo**: escritura en el maestro, lectura en réplicas
- (4) **Broker**: enruta las órdenes a los dispositivos registrados
- El sistema completo puede además usar **capas** internamente

### Resumen para el examen
- **Capas:** apiladas; riesgo de sobrecarga
- **Tuberías y filtros:** filtros transforman, tuberías conectan
- **Cliente-servidor:** un servidor, muchos clientes; evoluciona a N capas
- **Maestro-esclavo:** reparte trabajo; escritura maestro, lectura esclavos
- **Broker:** intermediario que enruta peticiones
> Narración: Para llevar al examen. Capas: apiladas, con riesgo de sobrecarga. Tuberías y filtros: los filtros transforman y las tuberías conectan. Cliente servidor: un servidor y muchos clientes, evoluciona a N capas. Maestro esclavo: reparte el trabajo, escritura en el maestro y lectura en los esclavos. Y broker: un intermediario que enruta peticiones.

## 03 - Patrones peer-to-peer, eventos (pub-sub), blackboard y basados en datos
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 03 - Patrones peer-to-peer, eventos (pub-sub), blackboard y basados en datos.json` · Fuente: diapositivas de clase

### Peer-to-peer, ==eventos== y blackboard
*P2P · publicación-suscripción · blackboard · basados en datos*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema tres: patrones peer to peer, eventos, blackboard y arquitecturas basadas en datos. Después, tres preguntas tipo examen y un caso aplicado.

### Peer-to-peer (P2P)
**Idea**
- Red de **igual a igual**: cada nodo tiene las **mismas capacidades y responsabilidades**
- Se comparten **recursos y requests**
- Uso común: **distribuir contenido**
**Características**
- **Descentralizada**: sin visión global
- **Escalable**: nodos ilimitados
- Conectividad **ad-hoc**
- Almacenamiento **distribuido**
> Narración: En peer to peer, o red de igual a igual, cada nodo tiene las mismas capacidades y responsabilidades. Se comparten recursos y requests, y su uso más común es distribuir contenido. Es descentralizada, sin una visión global de los recursos. Es escalable, permite un número ilimitado de nodos, tiene conectividad ad hoc y almacenamiento distribuido.

### Tipos de nodos
**Peers simples**
- Nodos conectados a la red, cada uno con sus recursos
- Se conectan **dinámicamente**
- Capacidades **diferentes**
**Super peers**
- Nodos con **rol especial** y gran capacidad
- Controlan un número de **peers simples**
- Guardan en **caché** las búsquedas recientes o frecuentes
> Narración: Hay dos tipos de nodos. Los peers simples se conectan dinámicamente y pueden tener capacidades distintas. Los super peers tienen un rol especial y gran capacidad, controlan varios peers simples y guardan en caché las búsquedas más recientes o frecuentes.

### Tipos de P2P
| Tipo | Características |
|---|---|
| Puro o descentralizado | Todos conocen las conexiones; sin servidor central; búsqueda lenta si el recurso no es popular |
| Centralizado | Servidor central con BD de peers y direcciones; guarda la **referencia**, no el contenido; problemas de **escalabilidad y seguridad** |
| Híbrido | Algunos nodos son **super peers**; cada nodo se asocia a uno, que decide si comparte la información |
> Narración: El P2P puro o descentralizado no necesita servidor central; todos conocen las conexiones, y la búsqueda es lenta con recursos poco populares. El centralizado tiene un servidor con una base de datos de peers y direcciones. Guarda solo la referencia, no el contenido, y presenta problemas de escalabilidad y seguridad. El híbrido usa super peers, y cada nodo se asocia a uno de ellos.

### Eventos: publicación-suscripción
**Componente publicador → Bus de eventos → Componentes suscritos**
- **Componente publicador**: anuncia un evento
- **Bus de eventos**: conecta a todos los componentes
- **Componentes suscritos**: reciben el evento y reaccionan
*Interacción mediante **eventos o mensajes asíncronos**; componentes **débilmente acoplados**. Puede ser punto a punto o pub-sub.*
> Narración: En la arquitectura de eventos, los componentes interactúan con eventos o mensajes asíncronos. En publicación suscripción, los conectores se suscriben a eventos, hay un bus que conecta a todos los componentes, los componentes anuncian eventos al bus y el bus los entrega a los suscritos.

### Blackboard (pizarra)
**Fuentes de conocimiento → Blackboard → Componente de control**
- **Fuentes de conocimiento**: algoritmos independientes
- **Blackboard**: almacén central de datos y de control
- **Componente de control**: bucle que monitorea los cambios
*Útil cuando **no hay estrategia de solución determinista**: análisis de imágenes, sistemas expertos. Desventaja: **cuello de botella** y baja eficiencia.*
> Narración: El blackboard sirve cuando no se conocen estrategias de solución deterministas, como en análisis de imágenes o sistemas expertos. Tiene tres partes: la pizarra, un almacén central de datos; las fuentes de conocimiento, que son algoritmos independientes; y el componente de control, que ejecuta un bucle monitoreando los cambios. Su desventaja es que puede ser un cuello de botella, con baja eficiencia si los algoritmos están mal diseñados.

### Arquitectura basada en datos
- Datos **centralizados o distribuidos**
- Los **clientes modifican** los datos que requieren
- Los **dueños de la información son los clientes**
- Se accede a los datos **independientemente** de las acciones de otros clientes
- Ejemplo: **Dropbox**. Desventaja: **sobreescritura**
> Narración: En la arquitectura basada en datos, los datos pueden estar centralizados o distribuidos. Los clientes modifican los datos que necesitan, y son los dueños de la información. Se accede a los datos de forma independiente de las acciones de otros clientes. El ejemplo es Dropbox, y su desventaja es la sobreescritura.

### Quiz: En una red donde todos los nodos tienen las mismas capacidades y no hay servidor central, ¿qué tipo de arquitectura es?
- a) Cliente-servidor
- b) Peer-to-peer puro
- c) Blackboard
- d) Maestro-esclavo
**Correcta: b** — Nodos iguales y sin servidor central: P2P puro o descentralizado.

### Quiz: Un problema sin estrategia de solución determinista se resuelve con algoritmos independientes que leen y escriben en un repositorio común. ¿Qué patrón es?
- a) Basado en datos
- b) Eventos
- c) Peer-to-peer
- d) Blackboard
**Correcta: d** — Fuentes de conocimiento sobre una pizarra central: blackboard.

### Quiz: Los componentes se suscriben a un bus que les entrega los eventos anunciados por otros. ¿Qué patrón es?
- a) Publicación-suscripción
- b) Blackboard
- c) P2P centralizado
- d) Capas
**Correcta: a** — Bus de eventos con suscriptores: publicación-suscripción.

### Caso práctico
**Enunciado:** Una app de archivos en la nube: (1) los clientes son dueños de sus archivos y los modifican, (2) comparten contenido directamente entre equipos, con nodos potentes que guardan en caché las búsquedas, (3) cada cambio se anuncia y notifica a los dispositivos suscritos. ==Identifique la arquitectura de cada punto y un riesgo.==
**Solución:**
- (1) **Basada en datos** (tipo Dropbox): los clientes son dueños de los datos
- (2) **P2P híbrida**: **super peers** con caché de búsquedas
- (3) **Eventos (pub-sub)**: el bus entrega el cambio a los suscritos
- Riesgo: **sobreescritura** de datos modificados por varios clientes

### Resumen para el examen
- **P2P:** nodos iguales; puro, centralizado o híbrido (super peers)
- **Eventos:** mensajes asíncronos; bus y suscriptores
- **Blackboard:** pizarra + fuentes de conocimiento + control
- **Basada en datos:** los clientes son dueños; riesgo de sobreescritura
> Narración: Para llevar al examen. P2P: nodos iguales, que puede ser puro, centralizado o híbrido con super peers. Eventos: mensajes asíncronos con un bus y suscriptores. Blackboard: pizarra, fuentes de conocimiento y control. Y basada en datos: los clientes son dueños de los datos, con riesgo de sobreescritura.

## 04 - Arquitectura orientada a servicios (SOA)
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 04 - Arquitectura orientada a servicios (SOA).json` · Fuente: diapositivas de clase

### Arquitectura orientada a ==servicios==
*SOA · conceptos · roles · principios · ventajas y desventajas*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema cuatro: arquitectura orientada a servicios, o S O A. Veremos conceptos, roles, principios, ventajas y desventajas. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es SOA?
- Las aplicaciones **usan servicios disponibles en la red**, llamados por comunicación a través de Internet
- Permite **combinar servicios existentes** para formar aplicaciones
- Principios de diseño para integrar componentes en un sistema **coherente y descentralizado**
- **Alinea los procesos de negocio con los sistemas de T I**
> Narración: S O A es un enfoque en el que las aplicaciones hacen uso de servicios disponibles en la red, llamados mediante comunicación por Internet. Permite combinar servicios existentes para formar aplicaciones, integra componentes en un sistema coherente y descentralizado, y alinea los procesos de negocio con los sistemas de T I.

### Conceptos clave
| Concepto | Significado |
|---|---|
| Servicio | Unidad de lógica que corre en una red; maneja un proceso de negocio o tarea técnica; **relativamente independiente** |
| Orquestación | Un servicio **agrega datos de otros** o crea flujos de trabajo para atender al consumidor |
| Coreografía | Interacción coordinada de servicios **sin un único punto de control** |
> Narración: Un servicio es una unidad de lógica que corre en una red, maneja un proceso de negocio o una tarea técnica, y es relativamente independiente de otro software. La orquestación ocurre cuando un servicio agrega datos de otros o crea flujos de trabajo para atender al consumidor. La coreografía es la interacción coordinada de servicios sin un único punto de control.

### Roles en SOA
**Proveedor → Registro → Consumidor**
- **Proveedor**: publica servicios y su contrato en un registro
- **Registro**: metadatos y contrato: uso, requisitos, tarifas
- **Consumidor**: localiza el servicio y lo vincula y usa
> Narración: Hay dos roles. El proveedor del servicio lo pone a disposición y puede publicarlo en un registro, con un contrato que especifica su naturaleza, su uso, los requisitos y las tarifas. El consumidor localiza los metadatos en el registro y desarrolla el cliente para vincular y usar el servicio.

### Principios de SOA (1 de 2)
| Principio | Idea |
|---|---|
| Contrato estandarizado | Descrito en documentos de descripción del servicio |
| Acoplamiento flexible | Componentes autónomos con pocas dependencias |
| Abstracción | El servicio se define por su contrato; **oculta su lógica** |
| Reutilización | Componentes reutilizables: menos tiempo y costo |
> Narración: Los principios son siete. Primero, contrato de servicio estandarizado. Segundo, acoplamiento flexible, con servicios autónomos y pocas dependencias. Tercero, abstracción: el servicio se define por su contrato y oculta su lógica. Y cuarto, reutilización, que reduce tiempo y costos de desarrollo.

### Principios de SOA (2 de 2)
| Principio | Idea |
|---|---|
| Autonomía | Control sobre la lógica que encapsula |
| Descubrimiento | Descritos con metadatos para poder encontrarlos |
| Compatibilidad (composición) | Se combinan por orquestación y coreografía |
> Narración: Quinto, autonomía: el servicio controla la lógica que encapsula. Sexto, descubrimiento: se describen con metadatos para poder encontrarlos. Y séptimo, composición: los servicios son bloques de construcción que se combinan con orquestación y coreografía.

### Ventajas y desventajas de SOA
**Ventajas**
- **Reutilización** de servicios
- **Fácil mantenimiento**: servicios independientes
- **Independiente de la plataforma**
- Más **fiable**: es fácil depurar servicios pequeños
- **Escalable**: servicios en distintos servidores
**Desventajas**
- **Alta sobrecarga**: se validan parámetros en cada interacción
- **Alta inversión** inicial
- **Gestión compleja**: millones de mensajes
> Narración: Las ventajas son: reutilización, fácil mantenimiento, independencia de la plataforma, mayor fiabilidad porque es fácil depurar servicios pequeños, y escalabilidad al ejecutarse en distintos servidores. Las desventajas son: alta sobrecarga, porque se validan los parámetros en cada interacción, alta inversión inicial, y la gestión compleja de una cantidad enorme de mensajes.

### Quiz: En SOA, ¿cómo se llama la interacción coordinada de servicios sin un único punto de control?
- a) Orquestación
- b) Coreografía
- c) Descubrimiento
- d) Abstracción
**Correcta: b** — Coreografía: interacción coordinada sin punto único de control. La orquestación sí tiene un control central.

### Quiz: ¿Qué principio de SOA indica que el servicio oculta su lógica y se define solo por su contrato?
- a) Reutilización
- b) Descubrimiento
- c) Acoplamiento flexible
- d) Abstracción
**Correcta: d** — Abstracción: el servicio se define por su contrato y encapsula su lógica.

### Quiz: ¿Cuál es una desventaja de SOA?
- a) Dependencia de la plataforma
- b) Alta sobrecarga por validar parámetros en cada interacción
- c) Imposibilidad de reutilizar servicios
- d) Baja escalabilidad
**Correcta: b** — La validación constante de parámetros genera alta sobrecarga; además requiere gran inversión.

### Caso práctico
**Enunciado:** Un banco quiere armar la app de préstamos con servicios ya existentes de clientes, scoring y pagos, publicados en un registro. (1) ¿Quiénes son proveedor y consumidor? (2) ¿Qué documento describe cómo usar cada servicio? (3) ¿Orquestación o coreografía si un servicio coordina a los demás? (4) Un riesgo. ==Resuelva.==
**Solución:**
- (1) **Proveedores**: equipos de clientes, scoring y pagos; **consumidor**: la app de préstamos
- (2) El **contrato de servicio** publicado en el registro (uso, requisitos, tarifas)
- (3) **Orquestación**: un servicio coordina el flujo de los demás
- (4) Riesgo: **sobrecarga** y gestión de muchos mensajes; requiere gran inversión
- Beneficio: **reutilización** y mantenimiento independiente

### Resumen para el examen
- **SOA:** aplicaciones que consumen servicios de la red
- **Roles:** proveedor y consumidor, con **registro y contrato**
- **Orquestación** con control; **coreografía** sin punto único de control
- **7 principios:** contrato, acoplamiento flexible, abstracción, reutilización, autonomía, descubrimiento, composición
- **Contra:** sobrecarga, inversión alta y gestión compleja
> Narración: Para llevar al examen. S O A: aplicaciones que consumen servicios de la red. Roles: proveedor y consumidor, con registro y contrato. Orquestación tiene control; coreografía no tiene punto único de control. Siete principios: contrato, acoplamiento flexible, abstracción, reutilización, autonomía, descubrimiento y composición. Y sus contras: sobrecarga, inversión alta y gestión compleja.

## 05 - Microservicios y patrón Intérprete
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 05 - Microservicios y patrón Intérprete.json` · Fuente: diapositivas de clase

### ==Microservicios== e Intérprete
*Topologías · retos · SOA vs microservicios · patrón Intérprete*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema cinco: microservicios y el patrón intérprete. Veremos sus topologías, sus retos, la diferencia con S O A y los componentes del intérprete. Después, tres preguntas tipo examen y un caso aplicado.

### Microservicios
- Cada componente es una **unidad separada y desplegada por separado**
- Permite **entrega continua**: se despliega solo el componente que cambia
- **Componentes de servicio** de granularidad variable, de **un solo propósito**
- Arquitectura **distribuida** y muy desacoplada, con acceso remoto
> Narración: En microservicios, cada componente es una unidad separada, desplegada por separado. Esto permite entrega continua, porque solo se pone en producción el componente que cambia. Los componentes de servicio tienen granularidad variable y un solo propósito. Es una arquitectura distribuida y muy desacoplada, con acceso remoto.

### Qué problemas resuelve
**Aplicaciones monolíticas**
- Componentes **estrechamente acoplados**
- Difícil cambiar, probar e implementar con entrega continua
**SOA pesado**
- Complejo, costoso y excesivo para la mayoría de aplicaciones
- Microservicios **simplifican** orquestación, conectividad y servicios
*Evolucionó de aplicaciones **monolíticas en capas** y de aplicaciones distribuidas con **SOA**.*
> Narración: Los microservicios resuelven dos problemas. Las aplicaciones monolíticas, con componentes muy acoplados, difíciles de cambiar, probar y desplegar. Y SOA pesado, que es complejo, costoso y excesivo para la mayoría de aplicaciones. Este estilo evolucionó de aplicaciones monolíticas en capas y de aplicaciones distribuidas con S O A.

### Tres topologías de microservicios
| Topología | Características |
|---|---|
| API REST-based | Servicios muy granulares con uno o dos módulos, accedidos por una **API web REST**; ej. servicios cloud de Google y Amazon |
| Application REST-based | Solicitudes por una **aplicación web o cliente pesado**; servicios **más grandes**; pymes de baja complejidad |
| Mensajería centralizada | Usa un **agente de mensajes liviano** (ActiveMQ, HornetQ); colas, asíncrono, mejor balanceo; riesgo de **punto único de falla** |
> Narración: Hay tres topologías. API REST based: servicios muy granulares, accedidos por una API web REST, como los servicios de Google y Amazon. Application REST based: las solicitudes llegan por una aplicación web o de cliente pesado, y los servicios son más grandes; es común en pymes de baja complejidad. Mensajería centralizada: usa un agente de mensajes liviano, como ActiveMQ, con colas, mensajes asíncronos y mejor balanceo. Su riesgo de punto único de falla se maneja con agrupación y federación de intermediarios.

### Retos y comparación con SOA
**Retos de microservicios**
- Definir la **granularidad**: muy gruesa pierde el beneficio; muy fina se parece a SOA pesado
- La comunicación entre servicios puede forzar **acoplamientos**
- **No usar** si no se evita la orquestación de servicios
**SOA frente a microservicios**
- **SOA:** orquestación, mensajería compleja, alta inversión
- **Microservicios:** servicios simples, despliegue independiente, transporte ligero
> Narración: El gran reto es definir la granularidad. Si es muy gruesa, se pierde el beneficio; si es muy fina, se parece a un S O A pesado y costoso. Además, la comunicación entre servicios puede forzar acoplamientos, y no conviene usar microservicios si no se puede evitar la orquestación. Frente a S O A, los microservicios usan servicios más simples, despliegue independiente y un transporte ligero, sin orquestación compleja.

### Patrón Intérprete: componentes
| Componente | Función |
|---|---|
| Cliente | Desencadena la ejecución del intérprete |
| Contexto | Lleva la **información global** que usa el intérprete |
| AbstractExpression | Interfaz con la estructura básica de una expresión |
| TerminalExpression | Expresión que **finaliza** una rama o subárbol |
| NonTerminalExpression | Expresión **compuesta**; se interpreta por **recursividad** hasta llegar a una terminal |

*Nota:* Una clase por cada símbolo o regla del lenguaje. Se usa en lenguajes de BD (**SQL**) y protocolos. **Ventaja:** dinámico, sin compilar. **Desventaja:** gramáticas complejas difíciles de mantener.
> Narración: El patrón intérprete evalúa expresiones de un lenguaje, con una clase por cada símbolo o regla. Se usa en lenguajes de bases de datos, como S Q L, y en protocolos. Sus componentes son: el cliente, que inicia la ejecución; el contexto, con información global; la expresión abstracta, que es la interfaz; la expresión terminal, que finaliza una rama; y la no terminal, compuesta, que se interpreta por recursividad hasta llegar a una terminal. Su ventaja es el comportamiento dinámico, sin compilar tras los cambios. Su desventaja es que las gramáticas complejas son difíciles de mantener.

### Quiz: Una topología de microservicios usa un agente de mensajes liviano como ActiveMQ para acceder a los servicios. ¿Cuál es?
- a) API REST-based
- b) Application REST-based
- c) Mensajería centralizada
- d) Monolítica en capas
**Correcta: c** — Mensajería centralizada: agente liviano con colas y mensajes asíncronos.

### Quiz: ¿Cuál es el principal reto de la arquitectura de microservicios?
- a) Determinar la granularidad de los componentes de servicio
- b) Que no permite entrega continua
- c) Que no se puede desplegar por separado
- d) Que requiere un único servidor
**Correcta: a** — La granularidad: muy gruesa pierde el beneficio; muy fina se parece a SOA pesado.

### Quiz: En el patrón Intérprete, ¿qué componente es una expresión compuesta que se interpreta por recursividad?
- a) TerminalExpression
- b) Contexto
- c) NonTerminalExpression
- d) Cliente
**Correcta: c** — La expresión no terminal contiene otras expresiones y se evalúa recursivamente hasta una terminal.

### Caso práctico
**Enunciado:** Una tienda tiene un monolito en capas difícil de desplegar. (1) Quieren desplegar solo el módulo de pagos cuando cambie, (2) exponer servicios pequeños por una API para sus socios, (3) interpretar reglas de descuento escritas por el negocio en un mini-lenguaje. ==Proponga arquitectura y patrón para cada punto.==
**Solución:**
- (1) **Microservicios**: unidades desplegadas por separado y entrega continua
- (2) Topología **API REST-based**: servicios granulares tras una API web
- (3) Patrón **Intérprete**: una clase por símbolo; expresiones terminales y no terminales
- Cuidar la **granularidad** para no acabar en un SOA pesado

### Resumen para el examen
- **Microservicios:** unidades separadas, despliegue independiente, entrega continua
- **Topologías:** API REST-based, Application REST-based, mensajería centralizada
- **Reto:** la granularidad; no usar si no se evita la orquestación
- **Intérprete:** cliente, contexto, expresión abstracta, terminal y no terminal
- Ventaja: dinámico; desventaja: gramáticas complejas
> Narración: Para llevar al examen. Microservicios: unidades separadas, despliegue independiente y entrega continua. Tres topologías: API REST based, Application REST based y mensajería centralizada. El reto es la granularidad. Y el intérprete tiene cliente, contexto, expresión abstracta, terminal y no terminal; es dinámico, pero las gramáticas complejas son difíciles de mantener.

## 06 - Diseño de arquitectura: requisitos, controladores arquitectónicos, escenarios de calidad y ADD
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 06 - Diseño de arquitectura: requisitos, controladores arquitectónicos, escenarios de calidad y ADD.json` · Fuente: diapositivas de clase

### Diseño de arquitectura y ==ADD==
*Requisitos · controladores · escenarios de calidad · Attribute-Driven Design*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema seis: diseño de arquitectura. Veremos requisitos, controladores arquitectónicos, escenarios de calidad y el método A D D, Attribute Driven Design. Después, tres preguntas tipo examen y un caso aplicado.

### Requerimientos funcionales y no funcionales
**Funcionales**
- Interacción entre el **sistema y su ambiente**
- Qué **debe hacer** (o no) ante un estímulo
- **Independientes** de la implementación
**No funcionales**
- **Restricciones** que limitan la solución
- **Producto:** usabilidad, rendimiento, fiabilidad, portabilidad
- **Organizacionales:** entrega, estándares
- **Externos:** interoperabilidad, legales, seguridad, éticos
> Narración: Los requerimientos funcionales describen la interacción entre el sistema y su ambiente, lo que debe hacer ante un estímulo, y son independientes de la implementación. Los no funcionales son restricciones. Pueden ser del producto, como usabilidad, rendimiento y fiabilidad; organizacionales, como entrega y estándares; o externos, como interoperabilidad, aspectos legales, seguridad y ética.

### Controladores arquitectónicos
- Toda buena arquitectura parte de requisitos **funcionales, de calidad y de negocio**
- Se identifican los **objetivos de negocio de mayor prioridad**
- Se convierten en **escenarios de calidad o casos de uso**
- Se eligen los de **mayor impacto** en la arquitectura: normalmente **menos de 10**
*No se puede diseñar la arquitectura sin requisitos: hay que **priorizarlos**.*
> Narración: Toda buena arquitectura parte de requisitos funcionales, de calidad y de negocio. Para hallar los controladores arquitectónicos, se identifican los objetivos de negocio de mayor prioridad, se convierten en escenarios de calidad o casos de uso, y se eligen los de mayor impacto, normalmente menos de diez.

### Escenario de calidad: seis partes
| Parte | Ejemplo (switch inteligente) |
|---|---|
| Estímulo | Encender o apagar el switch por la app |
| Fuente del estímulo | El usuario, desde la app del fabricante |
| Ambiente | Switch instalado en cualquier lugar de la casa |
| Artefacto | El switch y sus bombillas |
| Respuesta | El switch enciende o apaga las bombillas |
| Medida de la respuesta | La app notifica el estado actual (p. ej. en menos de 0,5 s) |
> Narración: Un escenario de calidad se expresa como estímulo y respuesta, con seis partes: estímulo, fuente del estímulo, ambiente, artefacto, respuesta y medida de la respuesta. Por ejemplo, en el switch inteligente: el estímulo es encender o apagar por la app, la fuente es el usuario, el ambiente es el switch instalado en la casa, la respuesta es que enciende o apaga las bombillas, y la medida es que la app notifique el estado actual.

### Attribute-Driven Design (ADD)
**Qué es**
- Define la arquitectura **basada en atributos de calidad**
- Descomposición **recursiva**: en cada etapa se eligen **tácticas y patrones**
- Va **después del análisis de requisitos**
- Salida: primeros niveles de la **vista de descomposición** de módulos
**Idea clave**
- Parte de los **controladores arquitectónicos**
- Se asigna funcionalidad a los módulos del patrón
- No es una arquitectura lista para implementar: faltan decisiones detalladas
> Narración: ADD es un enfoque que define la arquitectura basándose en los atributos de calidad. Es una descomposición recursiva: en cada etapa se eligen tácticas y patrones arquitectónicos para satisfacer escenarios de calidad, y luego se asigna funcionalidad a los módulos. Se aplica después del análisis de requisitos, y su salida son los primeros niveles de la vista de descomposición de módulos.

### Pasos de ADD
1. **0. Casos de calidad** — requisitos priorizados y escenarios de calidad listos
2. **1. Elegir el módulo** — normalmente el sistema completo; luego subsistemas y submódulos
3. **2. Refinar el módulo** — A controladores · B patrón y tácticas · C módulos y funcionalidad · D interfaces · E verificar casos y escenarios
4. **3. Repetir** — para cada módulo que requiera más descomposición
> Narración: Los pasos de ADD. Paso cero: contar con los escenarios de calidad y requisitos priorizados. Paso uno: elegir el módulo a descomponer, normalmente el sistema completo. Paso dos: refinar el módulo. A, elegir los controladores arquitectónicos. B, elegir un patrón y tácticas. C, instanciar módulos y asignar funcionalidad con múltiples vistas. D, definir las interfaces de los módulos secundarios. Y E, verificar y refinar casos de uso y escenarios de calidad. Paso tres: repetir para cada módulo que necesite descomposición.

### Ejemplo ADD: lámpara inteligente
- Restricciones: **interoperabilidad** con Alexa y con la nube; conectarse en **30 s**, encender en **0,5 s**
- **Controladores:** conexión a la red por app, comunicación eficiente con la nube, varios asistentes, tiempo real
- **Táctica y patrón:** separar interfaz, comunicación y bombillo; patrón **Broker** que reenvía órdenes a N bombillas
- **Módulos:** interfaz de usuario, sistema en la nube (peticiones, envío, datos, monitoreo) y bombilla (recepción, red, conexión remota)
> Narración: En el ejemplo de la lámpara inteligente, las restricciones son la interoperabilidad con Alexa y la nube, conectarse en treinta segundos y encender en medio segundo. Los controladores son: conexión a la red por la app, comunicación eficiente con la nube, soporte de varios asistentes y tiempo real. La táctica es separar interfaz, comunicación y bombillo, y el patrón elegido es el broker, que reenvía las órdenes a muchas bombillas. Los módulos son la interfaz de usuario, el sistema en la nube y la bombilla.

### Quiz: ¿Cuántos controladores arquitectónicos se eligen normalmente?
- a) Todos los requisitos del sistema
- b) Más de 100
- c) Exactamente uno
- d) Menos de 10, los de mayor impacto
**Correcta: d** — Se eligen los de mayor impacto en la arquitectura, normalmente menos de 10.

### Quiz: ¿Cuál NO es una de las partes de un escenario de calidad?
- a) Estímulo
- b) Medida de la respuesta
- c) Presupuesto del proyecto
- d) Fuente del estímulo
**Correcta: c** — Las partes son estímulo, fuente, ambiente, artefacto, respuesta y medida de la respuesta.

### Quiz: En ADD, ¿qué se hace en el paso 2B del refinamiento de un módulo?
- a) Verificar los escenarios de calidad
- b) Elegir un patrón arquitectónico que satisfaga los controladores
- c) Definir las interfaces
- d) Repetir la descomposición
**Correcta: b** — 2B: elegir un patrón arquitectónico (y tácticas) que satisfagan los controladores.

### Caso práctico
**Enunciado:** Diseñan la arquitectura de un switch inteligente con dimmer que se controla por app y por asistente de voz, y debe responder en menos de 0,5 s. (1) ¿Qué es el paso 0 de ADD? (2) Nombre dos controladores. (3) ¿Qué patrón ya visto sirve para reenviar órdenes a muchos dispositivos? (4) ¿Qué se define en el paso 2D? ==Resuelva.==
**Solución:**
- (1) Contar con **requisitos priorizados** y **escenarios de calidad** (estímulo-respuesta)
- (2) Ej.: **tiempo de respuesta < 0,5 s** y **interoperabilidad** con varios asistentes
- (3) Patrón **Broker**: pasa las órdenes por un sistema central hacia N dispositivos
- (4) Las **interfaces de los módulos secundarios** (funcionales, de calidad y de negocio)
- Luego **repetir** el proceso en los módulos que lo necesiten

### Resumen para el examen
- **Requisitos:** funcionales, de calidad y de negocio
- **Controladores:** objetivos prioritarios convertidos en escenarios; menos de 10
- **Escenario de calidad:** estímulo, fuente, ambiente, artefacto, respuesta, medida
- **ADD:** descomposición recursiva guiada por atributos de calidad
- **Pasos:** 0 casos de calidad, 1 elegir módulo, 2 refinar (A–E), 3 repetir
> Narración: Para llevar al examen. Requisitos: funcionales, de calidad y de negocio. Controladores: objetivos prioritarios convertidos en escenarios, menos de diez. Escenario de calidad: estímulo, fuente, ambiente, artefacto, respuesta y medida. A D D: descomposición recursiva guiada por atributos de calidad. Y los pasos: cero, casos de calidad; uno, elegir módulo; dos, refinar de la A a la E; tres, repetir.

## 07 - Validación de arquitectura y prototipos
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 07 - Validación de arquitectura y prototipos.json` · Fuente: diapositivas de clase

### Validación de ==arquitectura== y prototipos
*Validación · escenarios de calidad · prototipos: dimensiones, ventajas y desventajas*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema siete: validación de la arquitectura y prototipos. Veremos qué es validar, cómo se valida una arquitectura y qué son los prototipos. Después, tres preguntas tipo examen y un caso aplicado.

### Validación en software y en arquitectura
**En software**
- Aplicación de **tests** y de **test de escenarios**
- Unitarias, humo, funcionales, regresión, integración
**En arquitectura**
- **Verificar escenarios de calidad**
- Criterios de aceptación
- **Restricciones y limitaciones**
*Validar es **asegurar la calidad** y **certificar** que las funcionalidades esperadas funcionan.*
> Narración: Validar es asegurar la calidad y certificar que las funcionalidades esperadas funcionan. En software se hace con tests y pruebas de escenarios: unitarias, humo, funcionales, regresión e integración. En arquitectura se hace verificando los escenarios de calidad, los criterios de aceptación y las restricciones o limitaciones.

### Pruebas de software, en orden
| Tipo | Cuándo y cómo |
|---|---|
| Unitaria | Al inicio del ciclo; la escribe el desarrollador; automatizada en el pipeline |
| Humo (smoke) | Después de la unitaria; subconjunto de casos que cubre lo más importante |
| Funcional | Después del humo; verifica que una característica funcione según el requisito |
| Regresión | Después de las funcionales; automatizada; revisada cada sprint |
| Integración | Después de las funcionales y regresión; prueba las interacciones entre componentes |
> Narración: El orden de las pruebas de software: unitaria, al inicio del ciclo, escrita por el desarrollador y automatizada. Humo, un subconjunto de casos que cubre lo más importante. Funcional, que verifica una característica según su requisito. Regresión, automatizada y revisada cada sprint. E integración, que prueba las interacciones entre componentes.

### Validar la arquitectura con ADD
- Cada **escenario de calidad** se marca como: **satisfecho**, satisfecho **con restricciones**, **neutral** (se asigna a un módulo) o **no satisfecho**
- Si un escenario no se satisface y es importante, se **reconsidera la descomposición**; si no, se **registra la justificación**
- Las **restricciones** pueden cumplirse por la descomposición, por **un** módulo hijo o por **varios**
- Saber qué módulo cumple cada restricción permite **validarlo después de su desarrollo**; todo se **documenta**
> Narración: Con ADD, cada escenario de calidad se marca como satisfecho, satisfecho con restricciones, neutral, caso en el cual se asigna a un módulo, o no satisfecho. Si uno importante no se satisface, se reconsidera la descomposición; si no, se registra la justificación. Las restricciones pueden cumplirse por la descomposición, por un módulo hijo o por varios. Saber qué módulo cumple cada restricción permite validarlo después de su desarrollo, y todo debe documentarse.

### ¿Qué es un prototipo?
- Representación **concreta** de parte o de todo un sistema: un **artefacto tangible**, no una descripción abstracta
- Permite a usuarios, clientes y desarrolladores **visualizar y reflexionar** sobre el sistema
- Más orientado a **descubrir y generar ideas** que a evaluar las existentes
- Los arquitectos los usan para estudiar la **viabilidad técnica**; los exitosos **evolucionan hacia el producto final**
> Narración: Un prototipo es una representación concreta de parte o de todo un sistema; es un artefacto tangible, no una descripción abstracta. Permite a usuarios, clientes y desarrolladores visualizar y reflexionar sobre el sistema, y está más orientado a descubrir ideas nuevas que a evaluar las existentes. Los arquitectos los usan para estudiar la viabilidad técnica, y los prototipos exitosos evolucionan hacia el producto final.

### Cuatro dimensiones de un prototipo
| Dimensión | Qué describe |
|---|---|
| Representación | La forma: bocetos en papel o simulaciones por computadora |
| Precisión | Nivel de detalle: informal o muy refinado |
| Interactividad | Qué tanto puede interactuar el usuario: solo visual o interactivo |
| Evolución | Ciclo de vida esperado: desechable o iterativo |
> Narración: Los prototipos se analizan en cuatro dimensiones. La representación, o forma: bocetos en papel o simulaciones. La precisión, o nivel de detalle. La interactividad, qué tanto puede interactuar el usuario. Y la evolución, que puede ser desechable o iterativa.

### Ventajas y desventajas de los prototipos
**Ventajas**
- **Menos tiempo y costo**: estiman mejor el siguiente esfuerzo
- **Más participación del usuario** y feedback temprano
- **Aseguran calidad**: revelan descuidos y limitaciones
- **Innovación**: exploran ideas nuevas
**Desventajas**
- **Análisis insuficiente** por exceso de confianza en el prototipo
- **Confusión del usuario** entre prototipo y sistema terminado
- **Gastos** de la fase de prototipado
> Narración: Las ventajas: menos tiempo y costo, mayor participación del usuario con feedback temprano, aseguramiento de calidad porque revelan descuidos y limitaciones, e innovación. Las desventajas: análisis insuficiente por exceso de confianza en el prototipo, confusión del usuario entre el prototipo y el sistema terminado, y los gastos de la fase de prototipado.

### Quiz: Un escenario de calidad no se satisface con la descomposición actual y es importante. ¿Qué se debe hacer?
- a) Ignorarlo
- b) Reconsiderar la descomposición
- c) Eliminarlo de los requisitos
- d) Marcarlo como satisfecho
**Correcta: b** — Si es importante, se reconsidera la descomposición; si no, se registra la justificación.

### Quiz: La dimensión de un prototipo que indica si es desechable o iterativo es:
- a) Representación
- b) Evolución
- c) Precisión
- d) Interactividad
**Correcta: b** — La evolución describe el ciclo de vida del prototipo: desechable o iterativo.

### Quiz: ¿Cuál es una desventaja de los prototipos?
- a) Mayor participación del usuario
- b) Menor costo
- c) Confusión del usuario entre el prototipo y el sistema final
- d) Mejor innovación
**Correcta: c** — El usuario puede confundir el prototipo con el sistema terminado, sobre todo si el final difiere mucho.

### Caso práctico
**Enunciado:** Un equipo diseñó la arquitectura de una app de domótica. (1) ¿Cómo validan el escenario «encender en menos de 0,5 s»? (2) Quieren mostrar la idea a clientes con bocetos en papel y luego una versión clicable. ¿Qué dimensiones varían? (3) Un riesgo del prototipo. ==Resuelva.==
**Solución:**
- (1) Verificar el **escenario de calidad** con su **medida de respuesta** (0,5 s) en el módulo responsable
- (2) Cambian la **representación** (papel a digital) y la **interactividad** (visual a clicable)
- (3) Riesgo: el cliente **confunde el prototipo con el sistema final**, o se hace **análisis insuficiente**
- Documentar escenarios, responsabilidades y restricciones

### Resumen para el examen
- **Validar:** asegurar calidad; tests en software, escenarios en arquitectura
- **Escenarios:** satisfecho, con restricciones, neutral o no satisfecho
- **Prototipo:** representación concreta de parte o todo el sistema
- **4 dimensiones:** representación, precisión, interactividad, evolución
- **Pros:** menos costo y feedback temprano; **contras:** confusión y análisis insuficiente
> Narración: Para llevar al examen. Validar es asegurar la calidad: tests en software, escenarios de calidad en arquitectura. Los escenarios pueden quedar satisfechos, con restricciones, neutrales o no satisfechos. Un prototipo es una representación concreta de parte o todo el sistema, con cuatro dimensiones: representación, precisión, interactividad y evolución. Sus ventajas: menos costo y feedback temprano; sus desventajas: confusión del usuario y análisis insuficiente.

## 08 - Arquitectura web: componentes (DNS, balanceador, caché, CDN) y escalabilidad
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 08 - Arquitectura web: componentes (DNS, balanceador, caché, CDN) y escalabilidad.json` · Fuente: diapositivas de clase

### Arquitectura ==web== y escalabilidad
*DNS · balanceador · servidores · caché · colas · búsqueda · datos · CDN*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema ocho: arquitectura web. Veremos sus componentes: D N S, balanceador de carga, servidores, caché, colas de trabajo, búsqueda, datos, almacenamiento en la nube y C D N, además de la escalabilidad. Después, tres preguntas tipo examen y un caso aplicado.

### Ruta de una petición web
**DNS → Balanceador de carga → Servidores de aplicación → BD, caché y servicios**
- **DNS**: nombre de dominio a dirección IP
- **Balanceador de carga**: reparte entre servidores
- **Servidores de aplicación**: lógica de negocio
- **BD, caché y servicios**: datos y apoyo
*El **CDN** sirve los activos estáticos desde servidores **perimetrales** cercanos al usuario.*
> Narración: Así viaja una petición. El D N S traduce el nombre de dominio a una dirección I P. El balanceador de carga reparte las solicitudes entre los servidores de aplicación, que ejecutan la lógica de negocio y se apoyan en bases de datos, caché y servicios. El C D N sirve los activos estáticos desde servidores perimetrales cercanos al usuario.

### Escalado horizontal y vertical
**Horizontal**
- Se **agregan más máquinas** al grupo
- **Tolerante a fallas**
- Permite **planificar interrupciones**
- Es lo que se **prefiere** en la web
**Vertical**
- Se agrega **más potencia** a una máquina (CPU, RAM, disco)
- Tiene un **límite**
- Punto único de falla
*El **balanceador de carga** reparte las solicitudes para que ningún servidor se sobrecargue.*
> Narración: Hay dos formas de escalar. La horizontal agrega más máquinas; es tolerante a fallas y permite planificar interrupciones, por eso es la preferida en la web. La vertical agrega más potencia a una máquina, pero tiene un límite. El balanceador de carga hace posible el escalado horizontal, repartiendo las solicitudes para que ningún servidor se sobrecargue.

### Componentes de la arquitectura web (1 de 2)
| Componente | Función |
|---|---|
| DNS | Búsqueda clave-valor: dominio a dirección IP |
| Balanceador de carga | Enruta solicitudes y evita sobrecargar servidores |
| Servidores de aplicación | Ejecutan la lógica de negocio y responden al usuario |
| Servidores de BD | Definen, insertan, consultan, actualizan y eliminan datos |
| Servicio de caché | Almacén clave-valor para resultados costosos: respuesta más rápida |
> Narración: El D N S es una búsqueda clave valor de dominio a dirección I P. El balanceador enruta solicitudes y evita sobrecargar servidores. Los servidores de aplicación ejecutan la lógica de negocio. Los servidores de base de datos almacenan y consultan los datos. Y el servicio de caché guarda resultados costosos de calcular para devolverlos más rápido.

### Componentes de la arquitectura web (2 de 2)
| Componente | Función |
|---|---|
| Colas de trabajo y servidores | Trabajo **asíncrono** en segundo plano: una cola de trabajos y servidores que los ejecutan |
| Búsqueda full-text | Usa un **índice invertido** (ElasticSearch, Solr, Algolia) |
| Servicios | Aplicaciones separadas: autenticación, pagos, conversión de datos |
| Datos | Tubería: **firehose**, **warehouse** y almacenamiento transformado |
| Almacenamiento en la nube | Guardar y compartir archivos por API REST sobre HTTP (Amazon S3) |
| CDN | Activos estáticos servidos desde servidores **perimetrales** |
> Narración: Las colas de trabajo ejecutan tareas asíncronas en segundo plano. La búsqueda full text usa un índice invertido, con herramientas como ElasticSearch. Los servicios son aplicaciones separadas, como autenticación y pagos. La tubería de datos tiene firehose, warehouse y almacenamiento transformado. El almacenamiento en la nube, como Amazon S3, guarda archivos con una A P I REST. Y el C D N sirve activos estáticos desde servidores perimetrales.

### Quiz: ¿Por qué en la web se prefiere el escalado horizontal?
- a) Porque no necesita balanceador
- b) Porque tiene límite de crecimiento
- c) Porque da tolerancia a fallas y no tiene el límite del vertical
- d) Porque usa una sola máquina más potente
**Correcta: c** — Agregar máquinas da tolerancia a fallas y evita el límite del escalado vertical.

### Quiz: ¿Qué componente reduce la latencia sirviendo imágenes y CSS desde servidores cercanos al usuario?
- a) CDN
- b) DNS
- c) Cola de trabajos
- d) Índice invertido
**Correcta: a** — El CDN distribuye activos estáticos en servidores perimetrales.

### Quiz: Enviar correos y generar reportes en segundo plano, sin bloquear la respuesta al usuario, se resuelve con:
- a) Servicio de caché
- b) Balanceador de carga
- c) Servidor DNS
- d) Cola de trabajos y servidores de trabajo
**Correcta: d** — La cola de trabajos ejecuta tareas asíncronas con servidores de trabajo.

### Caso práctico
**Enunciado:** Una tienda en línea sufre lentitud en Black Friday. (1) ¿Cómo repartir el tráfico? (2) ¿Cómo evitar consultar la BD en cada visita al catálogo? (3) ¿Cómo acelerar fotos y CSS para usuarios lejanos? (4) ¿Dónde procesar el envío de correos de confirmación? ==Proponga componentes.==
**Solución:**
- (1) **Balanceador de carga** + escalado **horizontal** de servidores de aplicación
- (2) **Servicio de caché** para el catálogo y resultados costosos
- (3) **CDN** con servidores perimetrales para activos estáticos
- (4) **Cola de trabajos** con servidores de trabajo (asíncrono)
- Bonus: **búsqueda full-text** separada para el catálogo

### Resumen para el examen
- **Ruta:** DNS → balanceador → servidores de aplicación → BD, caché, servicios
- **Escalado horizontal** preferido: tolerante a fallas, sin límite del vertical
- **Caché** acelera; **cola de trabajos** hace lo asíncrono
- **Full-text:** índice invertido; **datos:** firehose, warehouse
- **CDN:** activos estáticos desde servidores perimetrales
> Narración: Para llevar al examen. La ruta: D N S, balanceador, servidores de aplicación, y base de datos, caché y servicios. El escalado horizontal es el preferido, porque es tolerante a fallas. La caché acelera y la cola de trabajos hace lo asíncrono. La búsqueda full text usa índice invertido, y la tubería de datos tiene firehose y warehouse. Y el C D N sirve activos estáticos desde servidores perimetrales.

## 09 - Servicios REST, APIs y tipos de aplicaciones (híbridas, cross-platform, RIA, SPA)
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 09 - Servicios REST, APIs y tipos de aplicaciones (híbridas, cross-platform, RIA, SPA).json` · Fuente: diapositivas de clase

### REST, ==APIs== y tipos de aplicaciones
*REST · verbos y códigos · API · híbridas · cross-platform · RIA · SPA*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema nueve: servicios REST, A P I s y tipos de aplicaciones: híbridas, cross platform, R I A y S P A. Después, tres preguntas tipo examen y un caso aplicado.

### REST: estilo arquitectónico
**Idea**
- **REpresentational State Transfer**
- Estándares para la comunicación entre sistemas web
- Transacciones **independientes**
- **Cliente y servidor separados**: evolucionan por separado
**Request**
- **Verbo HTTP**: la operación
- **Header**: tipo de contenido (`Accept`, tipos MIME)
- **Path** del recurso (plural y jerárquico)
- **Cuerpo** (opcional), p. ej. en POST
> Narración: REST es un estilo arquitectónico que establece estándares para la comunicación entre sistemas web, con transacciones independientes y cliente y servidor separados, de modo que cada uno evoluciona por su cuenta. Un request consta de un verbo H T T P, un header con el tipo de contenido, el path del recurso, que debe ser plural y jerárquico, y un cuerpo opcional.

### Verbos HTTP y códigos de respuesta
| Verbo / código | Significado |
|---|---|
| GET | Recuperar un recurso o una colección |
| POST | Crear un nuevo recurso |
| PUT | Actualizar un recurso por ID |
| DELETE | Eliminar un recurso por ID |
| 200 / 201 / 204 | OK / creado / sin contenido |
| 400 / 403 / 404 / 500 | Solicitud incorrecta / prohibido / no encontrado / error interno |
> Narración: Los cuatro verbos: GET recupera, POST crea, PUT actualiza y DELETE elimina. Los códigos más comunes: doscientos, OK; doscientos uno, creado; doscientos cuatro, sin contenido; cuatrocientos, solicitud incorrecta; cuatrocientos tres, prohibido; cuatrocientos cuatro, no encontrado; y quinientos, error interno del servidor.

### Las 6 restricciones de RESTful
- **Cliente-servidor**
- **Sin estado:** el estado de la sesión lo guarda el **cliente**
- **Capacidad de caché**
- **Sistema en capas**
- **Código bajo demanda** (opcional)
- **Interfaz uniforme:** recursos identificados, representaciones, mensajes autodescriptivos e **hipermedios**
> Narración: Las seis restricciones de RESTful: cliente servidor; sin estado, donde el estado de la sesión lo guarda el cliente; capacidad de caché; sistema en capas; código bajo demanda, que es opcional; e interfaz uniforme, con recursos identificados, representaciones, mensajes autodescriptivos e hipermedios.

### API, SOAP y REST
**API**
- Conjunto de **definiciones y protocolos** para integrar software
- Funcionan como **contrato** entre las partes
- Políticas: **privada, pública o de partners**
- Las web usan **HTTP** con **JSON o XML**
**SOAP frente a REST**
- **SOAP:** protocolo con estándar oficial; mensajes **XML**; HTTP o SMTP
- **REST:** estilo de arquitectura; JSON o XML; **más sencillo** y el más usado
> Narración: Una A P I es un conjunto de definiciones y protocolos para integrar software, y funciona como un contrato entre las partes. Según su política, puede ser privada, pública o de partners. Las A P I web usan H T T P y formatos J S O N o X M L. SOAP es un protocolo con estándar oficial y mensajes X M L. REST es un estilo de arquitectura, más sencillo y el más usado hoy.

### Híbrida, nativa y web
| Tipo | Características |
|---|---|
| Nativa | Específica de una plataforma; usa todo el hardware; **más rápida**; en la tienda |
| Híbrida | HTML5, CSS y JavaScript en un **shell nativo** (webview); una sola base de código; algo más lenta; en la tienda |
| Web | Corre en el navegador; no se instala; recursos limitados |
| Cross-platform (compilada) | Una base de código **compilada a nativo**; rendimiento casi nativo (ej. Flutter); no sirve para web |
> Narración: La aplicación nativa es específica de una plataforma, usa todo el hardware y es más rápida. La híbrida usa H T M L cinco, C S S y JavaScript dentro de un shell nativo, con una sola base de código, y es algo más lenta. La web corre en el navegador y no se instala. Y la cross platform compila una sola base de código a nativo, con rendimiento casi nativo, como Flutter.

### RIA y SPA
**RIA**
- Aplicación web con **características de escritorio**
- Parte del cálculo se traslada al **cliente**
- Interfaz de **una sola página**, sin recargar todo
- Info en **tiempo real**, visualización avanzada
**SPA (Single Page Application)**
- Se carga **una sola página** y se **actualiza dinámicamente** con JavaScript
- Pocas peticiones, experiencia fluida
- Contras: carga inicial y **SEO**
> Narración: Una R I A, aplicación de Internet enriquecida, es una aplicación web con características de escritorio. Traslada parte del cálculo al cliente, usa una interfaz de una sola página sin recargas completas, y ofrece información en tiempo real y visualización avanzada. Una S P A, aplicación de una sola página, carga una página y la actualiza dinámicamente con JavaScript. Tiene pocas peticiones y una experiencia fluida; sus contras son la carga inicial y el posicionamiento S E O.

### Quiz: Para crear un nuevo recurso en una API REST se usa el verbo:
- a) GET
- b) PUT
- c) DELETE
- d) POST
**Correcta: d** — POST crea; GET recupera; PUT actualiza; DELETE elimina.

### Quiz: El servidor responde que el recurso solicitado no existe. ¿Qué código devuelve?
- a) 200
- b) 404
- c) 500
- d) 201
**Correcta: b** — 404 Not Found: el recurso no se pudo encontrar.

### Quiz: Una app móvil escrita en HTML5, CSS y JavaScript dentro de un shell nativo para Android e iOS es:
- a) Nativa
- b) Cross compiled
- c) Híbrida
- d) RIA
**Correcta: c** — Las híbridas son web apps dentro de un shell nativo con una sola base de código.

### Caso práctico
**Enunciado:** Una startup quiere una app móvil para Android e iOS con una sola base de código y rendimiento casi nativo, que consuma una API de libros. (1) ¿Qué tipo de app conviene? (2) ¿Qué verbo y código al crear un libro? (3) ¿Qué restricción REST implica no guardar la sesión en el servidor? (4) ¿Y para el panel web de administración? ==Resuelva.==
**Solución:**
- (1) **Cross-platform compilada** (ej. Flutter): una base de código, rendimiento casi nativo
- (2) **POST** y respuesta **201 (Created)**
- (3) **Sin estado**: la sesión la guarda el cliente (p. ej. con un token)
- (4) Una **SPA/RIA** que consume la misma API REST
- La API actúa como **contrato** entre móvil y web

### Resumen para el examen
- **REST:** estilo con cliente-servidor separados, **sin estado**, en capas
- **Verbos:** GET, POST, PUT, DELETE; códigos 200, 201, 204, 400, 403, 404, 500
- **API:** contrato; privada, pública o de partners; SOAP vs REST
- **Móviles:** nativa, híbrida (shell + web), cross-platform (compilada)
- **Web:** RIA (escritorio en web) y SPA (una sola página)
> Narración: Para llevar al examen. REST: cliente servidor separados, sin estado y en capas. Verbos: GET, POST, PUT y DELETE, con códigos doscientos, doscientos uno, doscientos cuatro, cuatrocientos, cuatrocientos tres, cuatrocientos cuatro y quinientos. Una A P I es un contrato; puede ser privada, pública o de partners. En móviles: nativa, híbrida y cross platform. En web: R I A y S P A.

## 10 - Incidencias de arquitectura web, seguridad y análisis de causa raíz (RCA)
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 10 - Incidencias de arquitectura web, seguridad y análisis de causa raíz (RCA).json` · Fuente: diapositivas de clase

### Incidencias web, seguridad y ==RCA==
*Incidencias físicas y de aplicación · seguridad · análisis de causa raíz*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema diez: incidencias de arquitectura web, seguridad y análisis de causa raíz, R C A. Después, tres preguntas tipo examen y un caso aplicado.

### Incidencias físicas y de aplicación
**Físicas**
- **Capacidad del servidor:** disco, memoria, conexión
- **Ubicación:** tiempo de respuesta y conexión entre servidores
- **Ancho de banda** y protocolos de Internet
**De aplicación**
- **Escalabilidad:** sincronizar servidores, tiempos entre ellos, ubicaciones, módulos difíciles de escalar
- **SEO incorrecto o faltante**: se debe pensar desde el inicio
*Un buen arquitecto entiende el **futuro del sistema** y elige el **nivel correcto** de arquitectura: un MVP no necesita sobrediseño.*
> Narración: Las incidencias físicas nacen de la capacidad del servidor, como disco, memoria y conexión, de la ubicación, que afecta el tiempo de respuesta, y del ancho de banda. Las de aplicación incluyen problemas de escalabilidad: sincronizar servidores, tiempos de respuesta entre ellos, diferentes ubicaciones y módulos difíciles de escalar. Y el S E O incorrecto o faltante, que debe pensarse desde el inicio. Un buen arquitecto entiende el futuro del sistema y elige el nivel correcto de arquitectura; un M V P no necesita sobrediseño.

### Incidencias de seguridad (1 de 2)
| Ataque | En qué consiste |
|---|---|
| Inyección SQL | El atacante usa el código de la aplicación para **leer, alterar o eliminar datos** de la BD |
| Cross-Site Scripting (XSS) | Inyecta **scripts del lado del cliente** que se ejecutan en el navegador de la víctima: secuestra sesiones o redirige |
| Mal manejo de autenticación | Credenciales o ID de sesión desprotegidos: se **secuestra la sesión** y se asume la identidad |
> Narración: La inyección S Q L usa el código de la aplicación para leer, alterar o eliminar datos de la base de datos. El cross site scripting, o X S S, inyecta scripts del lado del cliente que se ejecutan en el navegador de la víctima. Y el mal manejo de autenticación deja credenciales o identificadores de sesión sin proteger, permitiendo secuestrar la sesión.

### Incidencias de seguridad (2 de 2)
| Ataque | En qué consiste |
|---|---|
| Exposición de referencias a objetos | La URL expone archivos, registros o claves internas y el hacker las manipula para ver **datos de otros** |
| Configuración incorrecta | Falta de mantenimiento de la configuración de app, servidores y plataforma: puede dar **compromiso total** |
| CSRF | Un sitio de terceros **engaña al usuario autenticado** para ejecutar una acción que no quería |

*Nota:* La mejor forma de saber si hay vulnerabilidades: **auditorías de seguridad periódicas**.
> Narración: La exposición de referencias a objetos ocurre cuando la U R L muestra archivos o registros internos, y el hacker los manipula para ver datos de otros usuarios. La configuración incorrecta es la falta de mantenimiento de la configuración, y puede comprometer todo el sistema. Y el C S R F engaña a un usuario autenticado para que ejecute una acción que no quería. La mejor forma de detectar vulnerabilidades es hacer auditorías de seguridad periódicas.

### Análisis de causa raíz (RCA)
**Qué es**
- Técnica para responder **por qué ocurrió el problema**
- Determina **qué pasó**, **por qué** y **cómo reducir** que se repita
- Supone sistemas **interrelacionados**; puede revelar **más de una causa raíz**
**Tipos de causas**
- **Físicas:** falló algo material
- **Humanas:** alguien hizo algo mal o no hizo lo necesario
- **Organizativas:** un sistema, proceso o política defectuoso
> Narración: El análisis de causa raíz responde por qué ocurrió el problema. Determina qué pasó, por qué sucedió y qué hacer para reducir la probabilidad de que se repita. Supone que los sistemas están interrelacionados y puede revelar más de una causa raíz. Hay tres tipos de causas: físicas, cuando falla algo material; humanas, cuando alguien hizo algo mal o no hizo lo necesario; y organizativas, cuando un sistema, proceso o política es defectuoso.

### Los 5 pasos del RCA
1. **1. Definir el problema** — ¿Qué ves? ¿Cuáles son los síntomas?
2. **2. Recopilar datos** — ¿Qué prueba hay? ¿Desde cuándo? ¿Cuál es el impacto?
3. **3. Identificar factores causales** — 5 porqués, profundizar, apreciación, diagrama de causa y efecto
4. **4. Identificar la(s) causa(s) raíz** — ¿Por qué existe cada factor?
5. **5. Recomendar e implementar soluciones** — qué, cómo, quién y qué riesgos
> Narración: El R C A tiene cinco pasos. Uno, definir el problema y sus síntomas. Dos, recopilar datos: pruebas, duración e impacto. Tres, identificar factores causales con herramientas como los cinco porqués, profundizar, apreciación y diagramas de causa y efecto. Cuatro, identificar las causas raíz. Y cinco, recomendar e implementar soluciones, definiendo quién es responsable y qué riesgos hay.

### Herramientas para analizar una arquitectura web
- **Velocidad de página:** PageSpeed Insights
- **Monitoreo** del sitio y los servidores
- **Pruebas de estrés:** JMeter (p. ej. 100 usuarios o threads)
- **Auditorías de seguridad** periódicas
> Narración: Para analizar una arquitectura web se usan herramientas de velocidad de página, como PageSpeed Insights; de monitoreo; de pruebas de estrés, como JMeter, con por ejemplo cien usuarios; y auditorías de seguridad periódicas.

### Quiz: Un atacante inyecta JavaScript en la salida de una aplicación para ejecutarlo en el navegador de la víctima. ¿Qué ataque es?
- a) Inyección SQL
- b) CSRF
- c) Mala configuración
- d) Cross-Site Scripting (XSS)
**Correcta: d** — XSS: inyección de scripts del lado del cliente en el navegador de la víctima.

### Quiz: Un sitio de terceros hace que un usuario ya autenticado en su banco ejecute una transferencia sin querer. ¿Qué ataque es?
- a) CSRF
- b) Inyección SQL
- c) Exposición de referencias
- d) XSS
**Correcta: a** — CSRF: se engaña al usuario autenticado para ejecutar una acción no deseada.

### Quiz: En el RCA, ¿qué herramienta consiste en preguntar «¿por qué?» repetidamente hasta llegar a la raíz?
- a) Diagrama de Gantt
- b) Los 5 porqués
- c) PageSpeed Insights
- d) Prueba de estrés
**Correcta: b** — Los 5 porqués: preguntar por qué hasta llegar a la raíz del problema.

### Caso práctico
**Enunciado:** El sitio de una universidad tarda 12 s en cargar en matrícula y a veces muestra datos de otro alumno al cambiar el ID en la URL. (1) ¿Qué herramienta mide la velocidad? (2) ¿Cómo simular 500 usuarios? (3) ¿Qué vulnerabilidad es el caso del ID en la URL? (4) ¿Qué técnica usarían para hallar el origen de la lentitud? ==Resuelva.==
**Solución:**
- (1) **PageSpeed Insights**
- (2) **JMeter**: prueba de estrés con 500 usuarios (threads)
- (3) **Exposición de referencias directas a objetos**: falta validar la autorización
- (4) **RCA**: definir, recopilar datos, factores causales (5 porqués, causa-efecto), causa raíz y solución
- Además: **auditorías de seguridad periódicas**

### Resumen para el examen
- **Incidencias físicas:** capacidad, ubicación, ancho de banda
- **Aplicación:** escalabilidad y SEO
- **Seguridad:** SQL injection, XSS, autenticación, referencias, configuración, CSRF
- **RCA:** causas físicas, humanas y organizativas; 5 pasos
- **Herramientas:** PageSpeed, monitoreo, JMeter
> Narración: Para llevar al examen. Incidencias físicas: capacidad, ubicación y ancho de banda. De aplicación: escalabilidad y S E O. De seguridad: inyección S Q L, X S S, autenticación, referencias, configuración y C S R F. El R C A tiene causas físicas, humanas y organizativas, y cinco pasos. Y las herramientas son PageSpeed, monitoreo y JMeter.

## 11 - Integración y entrega continua (CI-CD) y aplicaciones distribuidas
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 11 - Integración y entrega continua (CI-CD) y aplicaciones distribuidas.json` · Fuente: diapositivas de clase

### ==CI/CD== y aplicaciones distribuidas
*Integración continua · entrega continua · características de los sistemas distribuidos*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema once: integración y entrega continua, y aplicaciones distribuidas. Después, tres preguntas tipo examen y un caso aplicado.

### Integración continua (CI)
- Los desarrolladores **fusionan sus cambios regularmente** en un repositorio central; luego se ejecutan **compilaciones y pruebas automatizadas**
- Nació de las **metodologías ágiles** y la entrega continua
- Tiene un componente de **automatización** y uno **cultural**
- Objetivos: **encontrar errores más rápido**, mejorar la calidad y reducir el tiempo de validar y lanzar
> Narración: En la integración continua, los desarrolladores fusionan sus cambios regularmente en un repositorio central, y luego se ejecutan compilaciones y pruebas automatizadas. Nació de las metodologías ágiles, y tiene un componente de automatización y otro cultural. Sus objetivos son encontrar errores más rápido, mejorar la calidad y reducir el tiempo de validar y lanzar.

### Cómo funciona CI/CD
**Commit → CI → Entrega continua → Producción**
- **Commit**: cambios al repositorio compartido (Git)
- **CI**: compila y ejecuta pruebas unitarias automáticamente
- **Entrega continua**: prueba y prepara el lanzamiento
- **Producción**: despliegue
***Entrega continua:** los cambios se crean, prueban y **preparan** para producción. La CI se expande hacia la entrega.*
> Narración: Los desarrolladores hacen commits frecuentes a un repositorio compartido, como Git. El servicio de integración continua compila y ejecuta las pruebas unitarias automáticamente para detectar errores de inmediato. La entrega continua expande la integración continua: los cambios se crean, prueban y preparan automáticamente para su lanzamiento a producción.

### Beneficios de la integración continua
**Beneficios**
- **Errores** encontrados y corregidos **más rápido**
- Actualizaciones **más rápidas** y frecuentes
- Mayor **productividad**: menos tareas manuales y menos errores a clientes
**Antes de CI**
- Trabajo **aislado** por largos periodos
- Fusiones **difíciles y lentas**
- Errores **acumulados** sin corrección
> Narración: Los beneficios: errores encontrados y corregidos más rápido, actualizaciones más rápidas y frecuentes, y mayor productividad, porque se eliminan tareas manuales. Antes, los desarrolladores trabajaban aislados por largos periodos, las fusiones eran difíciles y los errores se acumulaban sin corregir.

### Aplicaciones distribuidas
- Se ejecutan en **varias computadoras de una red al mismo tiempo**, en servidores o en la nube
- Dos programas: **software cliente** (accede a los datos) y **software servidor** o nube (los procesa)
- Si un componente cae, puede **conmutar por error** a otro
- Se suelen desplegar en la **nube** y con **contenedores** (Docker)
> Narración: Las aplicaciones distribuidas se ejecutan en varias computadoras de una red al mismo tiempo, en servidores o en la nube. Se dividen en software cliente, que accede a los datos, y software servidor o nube, que los procesa. Si un componente cae, puede conmutar por error a otro. Suelen desplegarse en la nube y con contenedores como Docker.

### Seis características de los sistemas distribuidos
| Característica | Idea |
|---|---|
| Compartición de recursos | Hardware y software compartidos, con un **gestor de recursos** |
| Apertura (openness) | Protocolos estándar e **interfaces públicas**; hardware y software de distintos fabricantes |
| Concurrencia | Varios procesos en paralelo: **M computadores, hasta M procesos** |
| Escalabilidad | Crecer agregando recursos |
| Tolerancia de fallos | Seguir operando si un componente falla |
| Transparencia | Ocultar la distribución al usuario |
> Narración: Seis características: compartición de recursos, con un gestor de recursos; apertura, con protocolos estándar e interfaces públicas; concurrencia, varios procesos en paralelo; escalabilidad; tolerancia de fallos; y transparencia, que oculta la distribución al usuario.

### Quiz: ¿Cuál es un objetivo clave de la integración continua?
- a) Eliminar el control de versiones
- b) Encontrar y corregir errores más rápido
- c) Evitar las pruebas automatizadas
- d) Trabajar de forma aislada por meses
**Correcta: b** — CI busca hallar errores rápido, mejorar la calidad y acortar el lanzamiento.

### Quiz: ¿Qué agrega la entrega continua sobre la integración continua?
- a) Nada
- b) Solo la compilación
- c) Prepara automáticamente los cambios para lanzarlos a producción
- d) Elimina las pruebas unitarias
**Correcta: c** — La entrega continua crea, prueba y prepara los cambios para producción.

### Quiz: Un sistema usa protocolos estándar e interfaces publicadas para combinar hardware de distintos fabricantes. ¿Qué característica es?
- a) Transparencia
- b) Concurrencia
- c) Apertura
- d) Escalabilidad
**Correcta: c** — Apertura (openness): protocolos estándar e interfaces públicas.

### Caso práctico
**Enunciado:** Un equipo fusiona sus cambios una vez al mes y siempre hay conflictos y errores acumulados. (1) ¿Qué práctica adoptar? (2) ¿Qué ocurre en cada commit? (3) ¿Qué agrega la entrega continua? (4) La app corre en varios servidores y un nodo cae: ¿qué característica la mantiene viva? ==Resuelva.==
**Solución:**
- (1) **Integración continua**: fusionar cambios con frecuencia en un repositorio central
- (2) Se **compila y ejecutan pruebas** automáticamente para detectar errores de inmediato
- (3) Los cambios se **prueban y preparan** automáticamente para producción
- (4) **Tolerancia de fallos**: conmutación por error a otro componente
- Resultado: errores más rápido, entregas más frecuentes

### Resumen para el examen
- **CI:** fusionar seguido, compilar y probar automáticamente
- **CD:** los cambios quedan listos para producción
- **Beneficios:** errores rápido, entregas frecuentes, más productividad
- **Distribuidas:** cliente y servidor en varias máquinas; conmutación por error
- **6 características:** recursos, apertura, concurrencia, escalabilidad, tolerancia de fallos, transparencia
> Narración: Para llevar al examen. Integración continua: fusionar seguido, compilar y probar automáticamente. Entrega continua: los cambios quedan listos para producción. Beneficios: errores rápido, entregas frecuentes y más productividad. Las aplicaciones distribuidas tienen cliente y servidor en varias máquinas, con conmutación por error. Y seis características: recursos, apertura, concurrencia, escalabilidad, tolerancia de fallos y transparencia.

## 12 - Integración de datos vs integración de aplicaciones: escenarios y retos
*Spec:* `specs/Arquitectura de sistemas comportamiento y optimización - 12 - Integración de datos vs integración de aplicaciones: escenarios y retos.json` · Fuente: diapositivas de clase

### Integración de ==datos== frente a aplicaciones
*ETL · tiempo real · ventajas · escenarios y retos*
<sub>Repaso privados · Arquitectura de Sistemas, Comportamiento y Optimización</sub>
> Narración: Repaso de arquitectura de sistemas. Tema doce: integración de datos frente a integración de aplicaciones, con sus escenarios comunes y retos. Después, tres preguntas tipo examen y un caso aplicado.

### Integración de datos e integración de aplicaciones
**De datos**
- Reúne los datos de forma **estándar y no redundante**, sin sacrificar calidad
- Orientada a **lotes** y a **datos en reposo**
- Usos: **ETL** y limpieza de datos
- Cantidad: de un registro a **terabytes**
**De aplicaciones**
- Integra **datos operativos en vivo**, en **tiempo real**
- Un **evento** dispara un flujo que actualiza otras aplicaciones
- Intercambio **confiable y oportuno de mensajes** entre aplicaciones
- Poco dato por tarea, **miles de tareas por hora**
> Narración: La integración de datos reúne los datos de forma estándar y no redundante, sin sacrificar su calidad. Está orientada a lotes y datos en reposo, y sus usos son E T L y limpieza de datos. Puede mover desde un registro hasta terabytes. La integración de aplicaciones integra datos operativos en vivo, en tiempo real. Un evento dispara un flujo que actualiza otras aplicaciones, con un intercambio confiable y oportuno de mensajes. Cada tarea mueve poco dato, pero puede haber miles por hora.

### Comparación
| Aspecto | Integración de datos | Integración de aplicaciones |
|---|---|---|
| Enfoque | Mueve y transforma datos; ignora la lógica de negocio | Vincula sistemas a nivel de la **lógica de aplicación**; los datos son espectadores |
| Modo | **Lotes**, datos en reposo | **Tiempo real**, mensajes |
| Mecanismo | Bases de datos y sus módulos de migración | **APIs** |
| Frecuencia | Programada: semanal, diaria, por hora | Muchas veces por hora |
| Disponibilidad | Requiere que la BD no esté en uso | Datos disponibles en todo momento |
> Narración: Comparemos. La integración de datos mueve y transforma datos e ignora la lógica de negocio; la de aplicaciones vincula sistemas al nivel de la lógica de aplicación. La de datos trabaja por lotes, con datos en reposo, a través de las bases de datos. La de aplicaciones trabaja en tiempo real, con mensajes y A P I s. La de datos requiere que la base no esté en uso; en la de aplicaciones, los datos están disponibles en todo momento.

### Ventajas de la integración de aplicaciones
- **Datificación instantánea:** integración en tiempo real para detectar anomalías y decidir con datos
- **Datos fragmentados** entre aplicaciones (SaaS): se consultan por **API**
- **Agilidad:** responder rápido a nuevas fuentes, cambios de lógica y nuevas aplicaciones
- **APIs de cloud y open source:** reducen la complejidad de integrar en tiempo real
> Narración: Sus ventajas: datificación instantánea, porque al integrar en tiempo real se detectan anomalías y se decide con datos. Datos fragmentados entre aplicaciones, por el uso de SaaS, que se consultan por A P I. Agilidad, para responder rápido a nuevas fuentes y cambios. Y A P I s de nube y open source, que reducen la complejidad.

### Retos y escenarios comunes
**Integración de datos**
- **Falta de disponibilidad:** la BD no debe estar en uso
- **Compatibilidad:** tipos de datos distintos entre bases
- **Dificultad:** duplicados, faltantes e **inconsistencia** al unir fuentes
**Integración de aplicaciones**
- **APIs mal documentadas:** retrasan la integración
- **Problemas de conexión:** procesos encolados por resolver
- **APIs mal desarrolladas:** sin estándares ni buenas prácticas
> Narración: En la integración de datos los retos son: la falta de disponibilidad, porque la base no debe estar en uso; la compatibilidad, porque cada base maneja los tipos de datos distinto; y la dificultad de unir fuentes, que causa duplicados, datos faltantes e inconsistencia. En la integración de aplicaciones: A P I s mal documentadas, que retrasan la integración; problemas de conexión, que dejan procesos encolados; y A P I s mal desarrolladas, sin estándares ni buenas prácticas.

### Quiz: Cada noche se extraen, transforman y cargan millones de registros desde varias bases a un almacén. ¿Qué es?
- a) Integración de aplicaciones
- b) Integración de datos (ETL)
- c) Arquitectura de eventos
- d) Balanceo de carga
**Correcta: b** — Proceso por lotes con datos en reposo: integración de datos (ETL).

### Quiz: Cuando se registra una venta, un evento actualiza al instante el inventario y la facturación en otras aplicaciones. ¿Qué es?
- a) Integración de aplicaciones
- b) Limpieza de datos
- c) Migración por lotes
- d) Replicación nocturna
**Correcta: a** — Un evento dispara el flujo en tiempo real entre aplicaciones: integración de aplicaciones.

### Quiz: ¿Cuál es un reto típico de la integración de datos?
- a) APIs mal documentadas
- b) Procesos encolados por falla de conexión
- c) Duplicados e inconsistencia al unir fuentes
- d) APIs sin estándares
**Correcta: c** — Al unir fuentes pueden aparecer duplicados, faltantes e inconsistencia; las otras opciones son retos de integración de aplicaciones.

### Caso práctico
**Enunciado:** Una cadena de tiendas necesita: (1) consolidar cada madrugada las ventas de 50 sucursales en un almacén central, (2) que la web notifique el pedido a bodega y facturación al instante, (3) integrar un API de pagos con documentación pobre. ==Indique el tipo de integración y un reto para cada punto.==
**Solución:**
- (1) **Integración de datos** (ETL por lotes); reto: **duplicados e inconsistencias**, disponibilidad de la BD
- (2) **Integración de aplicaciones** en tiempo real (evento + API); reto: **problemas de conexión**
- (3) **Integración de aplicaciones**; reto: **API mal documentada** que retrasa la integración
- Mitigar: validar y limpiar datos, colas con reintentos y documentar las API

### Resumen para el examen
- **Datos:** lotes, datos en reposo, ETL; ignora la lógica de negocio
- **Aplicaciones:** tiempo real, mensajes y APIs; vincula la lógica de aplicación
- **Ventajas de aplicaciones:** datificación instantánea, agilidad, APIs
- **Retos de datos:** disponibilidad, compatibilidad, duplicados
- **Retos de aplicaciones:** APIs mal documentadas o desarrolladas, conexión
> Narración: Para llevar al examen. Integración de datos: lotes, datos en reposo, E T L, e ignora la lógica de negocio. Integración de aplicaciones: tiempo real, mensajes y A P I s, vinculando la lógica de aplicación. Ventajas de la de aplicaciones: datificación instantánea, agilidad y A P I s. Retos de datos: disponibilidad, compatibilidad y duplicados. Retos de aplicaciones: A P I s mal documentadas o desarrolladas, y problemas de conexión.

