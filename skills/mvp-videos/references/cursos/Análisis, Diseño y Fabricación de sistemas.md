# Análisis, Diseño y Fabricación de sistemas

Videos: 12. Nombre en las specs: Análisis, Diseño y Fabricación de Sistemas.

## 01 - Sistemas, ciclo de vida del software y conceptos de proyecto
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 01 - Sistemas, ciclo de vida del software y conceptos de proyecto.json` · Fuente: diapositivas de clase

### Sistemas, ==ciclo de vida== del software y proyectos
*Fases, tradicional contra ágil, interesados y retrospective · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: qué es un sistema, el ciclo de vida del software, la diferencia entre el enfoque tradicional y el ágil, qué es un proyecto, los interesados y la retrospective. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un sistema?
- RAE: conjunto de cosas relacionadas entre sí **ordenadamente** que contribuyen a un objeto
- **Sistema informático** = hardware + software + personas
- **Hardware:** componentes electrónicos · **Software:** programas y procedimientos · **Personas:** usuarios finales
*La caricatura de clase: lo que el cliente explicó casi nunca es lo que realmente necesitaba.*
> Narración: Según la Real Academia, un sistema es un conjunto de cosas que, relacionadas entre sí ordenadamente, contribuyen a determinado objeto. Un sistema informático es un conjunto de hardware, software y personas. El hardware son los componentes electrónicos, el software son los programas y los procedimientos para usarlos, y las personas son los usuarios finales. Recuerda la caricatura de clase: lo que el cliente explicó casi nunca es lo que realmente necesitaba. Por eso se analiza antes de construir.

### Ciclo de desarrollo de software (ISO/IEC 12207): 6 procesos
| Proceso | Qué se hace | Output |
|---|---|---|
| 1 · Análisis | Requerimientos, factibilidad, riesgos y calidad | Documentación de requerimientos |
| 2 · Diseño | Estructura interna y arquitectura | Diagramas y documentación técnica |
| 3 · Implementación | Se desarrolla y se integra el código | Código y documentación técnica |
| 4 · Integración | Se combinan los componentes en el producto final | Partes del producto integradas |
| 5 · Pruebas | Validar que no falle y cumpla la calidad | Producto probado e informes |
| 6 · Entrega | Entrega final, con aceptación del cliente | Producto en producción |
> Narración: El ciclo de desarrollo de software tiene seis procesos bien delimitados, y la norma I S O I E C doce mil doscientos siete busca estandarizar su calidad. El análisis es el paso inicial: se toman los requerimientos, y se hace el análisis de factibilidad, de riesgos y de calidad. Su resultado es la documentación. En el diseño, los arquitectos definen la estructura interna y la arquitectura, y producen diagramas. En la implementación se desarrolla el código. En la integración se combinan los componentes en el producto final. En las pruebas se valida que no falle y que cumpla la calidad definida en el análisis. Y en la entrega se sale a producción, con la aceptación del cliente.

### Enfoque tradicional contra enfoque ágil
**Tradicional · Waterfall**
- Una fase termina para que empiece la siguiente
- Todo se planifica al inicio
- El cliente ve el producto al final
- Cambiar un requerimiento es costoso
**Ágil**
- Entregas cortas y frecuentes
- El cliente participa durante todo el proyecto
- Se adapta a los cambios
*Ambos recorren las mismas actividades; cambia cómo y cuándo se repiten.*
> Narración: En el enfoque tradicional, o waterfall, las fases son secuenciales: una termina para que empiece la siguiente. Todo se planifica al inicio, el cliente ve el producto al final, y cambiar un requerimiento es costoso. En el enfoque ágil el desarrollo es iterativo e incremental: hay entregas cortas y frecuentes, el cliente participa durante todo el proyecto, y el equipo se adapta a los cambios. Ambos recorren las mismas actividades; cambia cómo y cuándo se repiten.

### ¿Qué es un proyecto?
| Fuente | Un proyecto es… |
|---|---|
| PMBOK | Un esfuerzo temporal para crear un producto, servicio o resultado único |
| ICB (IPMA) | Una operación limitada en tiempo y costo para realizar entregables definidos |
| PRINCE2 | Una organización temporal creada para entregar productos basados en un caso de negocio |

*Nota:* Lo que tienen en común: es **temporal** y entrega un resultado **único**.
> Narración: Un proyecto, según el P M B O K, es un esfuerzo temporal que se lleva a cabo para crear un producto, servicio o resultado único. Según el I C B, de I P M A, es una operación limitada en tiempo y costo para realizar entregables definidos. Y según PRINCE dos, es una organización temporal creada para entregar productos basados en un caso de negocio. Lo común es que es temporal y entrega un resultado único.

### Interesados: matriz poder / interés
| Poder / Interés | Interés bajo | Interés alto |
|---|---|---|
| Poder alto | Mantener satisfecho | Gestionar de cerca |
| Poder bajo | Monitorear | Mantener informado |

*Nota:* **Interesado:** quien puede afectar, verse afectado o sentirse afectado por una decisión, actividad o resultado del proyecto.
> Narración: Un interesado, o stakeholder, es un individuo, grupo u organización que puede afectar, verse afectado o sentirse afectado por una decisión, actividad o resultado del proyecto. Se registran todos y se priorizan con la matriz de poder e interés. Alto poder y alto interés: se gestiona de cerca. Alto poder y bajo interés: se mantiene satisfecho. Bajo poder y alto interés: se mantiene informado. Y bajo poder y bajo interés: solo se monitorea.

### Retrospective: aprender del equipo
- **Qué cosas funcionaron bien**
- **Qué hay que mejorar**
- **Qué se aprendió**
- **Problemas** surgidos o que pueden impedir el avance
*Resultado: acciones de mejora, mejores prácticas, acuerdos del equipo e impedimentos a escalar.*
> Narración: La retrospective es una reunión para mejorar la productividad y la calidad del producto, la motivación del equipo y la interacción entre sus miembros. El equipo analiza qué cosas funcionaron bien, qué hay que mejorar, qué se aprendió, y qué problemas surgieron o pueden impedir el avance. Como resultado se obtienen acciones de mejora, mejores prácticas, acuerdos del equipo, e impedimentos que deben escalarse.

### Quiz: Un equipo entrega todo de una sola vez al final y, si el cliente cambia un requerimiento, rehacerlo es muy costoso. ¿Qué enfoque describe?
- a) Ágil e incremental
- b) Prototipado evolutivo
- c) Retrospective
- d) Tradicional (waterfall)
**Correcta: d** — Fases secuenciales y entrega al final: enfoque tradicional (waterfall).

### Quiz: La gerente general decide el presupuesto pero casi no se involucra; el jefe de bodega está muy involucrado pero no decide. ¿Cómo los clasifica la matriz?
- a) Gerente: mantener satisfecha · Bodega: mantener informado
- b) Gerente: gestionar de cerca · Bodega: monitorear
- c) Ambos: gestionar de cerca
- d) Ambos: monitorear
**Correcta: a** — Poder alto e interés bajo = mantener satisfecho. Poder bajo e interés alto = mantener informado.

### Quiz: Ya se combinaron los módulos en el producto final y ahora se ejecutan casos para validar que no falle y cumpla la calidad definida. ¿En qué proceso está?
- a) Diseño
- b) Integración
- c) Pruebas
- d) Entrega
**Correcta: c** — Validar que no falle y cumpla la calidad definida en el análisis es el proceso de pruebas.

### Caso práctico
**Enunciado:** Una universidad pide un sistema de inscripción. El director solo dijo «lo quiero rápido»; el equipo programó sin reunirse con nadie más y, al entregar, coordinación rechazó el sistema: no contempla los cursos de verano ni el pago en línea. ==Diagnostique qué falló y cómo evitarlo.==
**Solución:**
- Falló el **análisis**: no se recolectaron requerimientos con los interesados
- Identificar a los interesados y priorizarlos con la **matriz poder/interés**
- Documentar cada requerimiento: interesado, descripción, categoría, prioridad y **criterio de aceptación**
- Entregas **ágiles** cortas, para que el cliente valide antes del final
- Cerrar cada iteración con una **retrospective** y acciones de mejora

### Resumen para el examen
- **Sistema informático** = hardware + software + personas
- **Ciclo (ISO/IEC 12207):** análisis → diseño → implementación → integración → pruebas → entrega
- **Tradicional** = secuencial · **ágil** = iterativo e incremental
- **Proyecto:** esfuerzo **temporal** con resultado **único** · interesados: matriz poder/interés
- **Retrospective:** qué funcionó, qué mejorar, qué se aprendió, impedimentos
> Narración: Para llevar al examen: un sistema informático es hardware, software y personas. El ciclo de desarrollo tiene seis procesos: análisis, diseño, implementación, integración, pruebas y entrega. El enfoque tradicional es secuencial, y el ágil es iterativo e incremental. Un proyecto es un esfuerzo temporal con un resultado único, y los interesados se priorizan con la matriz de poder e interés. Y la retrospective revisa qué funcionó, qué mejorar, qué se aprendió y qué impedimentos hay. ¡Éxito en tu privado!

## 02 - Recolección y priorización de requerimientos (técnicas, MoSCoW, QFT)
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 02 - Recolección y priorización de requerimientos (técnicas, MoSCoW, QFT).json` · Fuente: diapositivas de clase

### ==Requerimientos==: recolectar y priorizar
*Técnicas de recolección · MoSCoW · QFT · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: requerimientos. Veremos qué es un buen requerimiento, las técnicas para recolectarlos, cómo priorizarlos con el método Moscow, y la técnica de formulación de preguntas. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un requerimiento?
- SWEBOK: **propiedad que debe exhibir el software** para resolver un problema del mundo real
- **Funcional:** lo que el sistema debe hacer · **No funcional:** restricciones de calidad, organización o ley
- Buen requerimiento: claro, necesario, completo, verificable, consistente, priorizado, modificable, factible y correcto
*Frase de clase: el éxito del proyecto depende del cuidado al capturar y gestionar los requisitos.*
> Narración: Según el S W E B O K, un requerimiento es una propiedad que debe exhibir el software para resolver un problema del mundo real. Se clasifican en funcionales, que dicen lo que el sistema debe hacer, y no funcionales, que son restricciones. Un buen requerimiento es claro, necesario, completo, verificable, consistente, priorizado, modificable, factible y correcto. Y la frase de clase lo resume: el éxito del proyecto depende del cuidado al capturar y gestionar los requisitos.

### Técnicas para recolectar requerimientos
| Técnica | Cómo se usa | A tener en cuenta |
|---|---|---|
| Entrevistas | Individuales o en grupo, planificadas | Las primeras dan visión general; las siguientes, detalle |
| Encuestas y cuestionarios | Usuarios remotos o con poca participación | Dan estadísticas rápidas y prioridades relativas |
| Sesiones facilitadas y JAD | Un grupo grande con un propósito común | En JAD no se sale hasta acordar y documentar todo |
| Prototipos | Implementación parcial iterada con el cliente | Útil cuando los requerimientos son confusos |
| Observación | Ver cómo funcionan los procesos reales | Información de primera mano, pero más lenta |
> Narración: Las principales técnicas de recolección son cinco. Las entrevistas, individuales o en grupo, que deben planificarse: las primeras dan una visión general y las siguientes buscan detalle. Las encuestas y cuestionarios sirven para usuarios remotos o con poca participación, y dan estadísticas rápidas. Las sesiones facilitadas reúnen a un grupo grande; en una sesión J A D, el grupo no sale hasta acordar y documentar todo. Los prototipos son una implementación parcial que se itera con el cliente, y ayudan cuando los requerimientos son confusos. Y la observación da información de primera mano, aunque es más lenta.

### Lo mínimo que se recolecta por requerimiento
| Campo | Ejemplo: autenticación por REST |
|---|---|
| Interesado | Product Owner |
| Descripción | El sistema debe autenticar y gestionar usuarios mediante servicios REST |
| Categoría | Funcional |
| Prioridad | Must have |
| Criterios de aceptación | Cada usuario tiene password · sin autenticar no accede a nada · autenticado solo hace pedidos y ve el catálogo |
> Narración: Por cada requerimiento hay que recolectar como mínimo cinco datos: el interesado, la descripción, la categoría, la prioridad y los criterios de aceptación. El ejemplo de clase es un módulo de autenticación por servicios REST. Cada usuario tiene un password, los usuarios sin autenticar no acceden a nada, y el autenticado solo puede hacer pedidos y ver el catálogo. Esos son los criterios de aceptación.

### Priorización de requerimientos
**¿Para qué?**
**Factores**
- **Valor** para el usuario
- **Costo** de implementarlo
- **Riesgo** de desarrollarlo
- **Aprendizaje** que gana el equipo
- **Dependencias** con otros requerimientos
> Narración: Se priorizan los requerimientos para que las características más importantes lleguen primero al cliente, y así empiece a recibir valor desde el inicio. Los factores son el valor para el usuario, el costo de implementarlo, el riesgo de desarrollarlo, el aprendizaje que gana el equipo, y las dependencias con otros requerimientos.

### Método MoSCoW
| Categoría | Significado | Ejemplo: sistema de ventas |
|---|---|---|
| Must have | Imprescindible: sin esto el producto no sirve | Registrar la venta |
| Should have | Importante, pero hay una alternativa temporal | Enviar la factura por correo |
| Could have | Deseable si sobra tiempo y presupuesto | Modo oscuro de la interfaz |
| Would / Won't have | Queda fuera de esta entrega; quizá en otra | Login con huella dactilar |
> Narración: El método Moscow es una técnica de priorización basada en el valor. Aunque todos los requisitos parezcan importantes, hay que destacar los que aportan más valor. Must have es lo imprescindible, sin lo cual el producto no sirve. Should have es importante, pero hay una alternativa temporal. Could have es deseable, si sobra tiempo y presupuesto. Y would have queda fuera de esta entrega, y quizá se haga en otra.

### QFT: Técnica de Formulación de Preguntas (6 pasos)
| Paso | Qué se hace |
|---|---|
| 1 · Foco de la pregunta | Un estímulo: tema, imagen, frase o situación que dispare preguntas |
| 2 · Producir preguntas | Anotar todas, sin discutir, juzgar ni responder |
| 3 · Mejorar las preguntas | Clasificarlas en abiertas o cerradas y practicar el cambio entre ambas |
| 4 · Priorizar | Elegir las de mayor prioridad y justificar por qué |
| 5 · Próximos pasos | Convertirlas en acciones (action items) |
| 6 · Reflexión | Qué se aprendió y cómo usarlo: una especie de retrospective |
> Narración: La técnica de formulación de preguntas, o Q F T, es un proceso de seis pasos que facilita hacer muchas preguntas durante el descubrimiento de requisitos. Primero, el foco de la pregunta: un estímulo como un tema o una situación. Segundo, producir preguntas: se anotan todas, sin discutir, juzgar ni responder. Tercero, mejorar: se clasifican en abiertas o cerradas y se practica cambiar de tipo. Cuarto, priorizar las más importantes y justificar. Quinto, los próximos pasos: convertirlas en acciones. Y sexto, la reflexión sobre lo aprendido, una especie de retrospective.

### QFT, ejemplo de clase: app para administrar un condominio
**Pregunta cerrada**
**Pregunta abierta**
*Cambiar de tipo: «¿Cómo sectorizan el condominio?» ⇄ «¿Tienen sectorizado el condominio?». Se prioriza lo que cambia el diseño o amplía el alcance.*
> Narración: El ejemplo de clase es una aplicación para administrar un condominio, con cuotas, amenidades, multas y notificaciones por sector. Una pregunta cerrada se responde con sí o no, por ejemplo, si los residentes tendrán acceso a la aplicación. Una abierta pide aclaración, por ejemplo, qué tipo de reportes esperan generar. Se puede cambiar una pregunta de un tipo al otro, y se prioriza las que cambian la estructura del diseño o amplían mucho el alcance.

### Quiz: Se deben recopilar requisitos de 200 sucursales remotas, con usuarios que darán una entrada menor, y se quieren estadísticas rápidas. ¿Qué técnica conviene?
- a) Observación directa
- b) Una sesión JAD
- c) Encuestas o cuestionarios
- d) Prototipos
**Correcta: c** — Los cuestionarios sirven para usuarios remotos y dan estadísticas rápidas.

### Quiz: En un sistema de ventas, «registrar la venta» es indispensable, «enviar la factura por correo» es importante pero puede ser manual al inicio, y «modo oscuro» es deseable. ¿Cómo se clasifican en MoSCoW, en ese orden?
- a) Must · Should · Could
- b) Should · Must · Won't
- c) Must · Could · Should
- d) Could · Should · Must
**Correcta: a** — Indispensable = Must · importante con alternativa = Should · deseable = Could.

### Quiz: En la técnica QFT, el equipo anota todas las preguntas que se le ocurren sin discutirlas, juzgarlas ni responderlas. ¿Qué paso es?
- a) El foco de la pregunta
- b) Producir preguntas
- c) Mejorar las preguntas
- d) Priorizar las preguntas
**Correcta: b** — Paso 2: producir preguntas, sin discutir, juzgar ni responder.

### Caso práctico
**Enunciado:** Un condominio quiere una app para cuotas, rentas de amenidades y multas, con notificaciones por sector. El administrador solo dijo «quiero algo que me ahorre tiempo». ==Defina cómo recolectaría y priorizaría los requerimientos.==
**Solución:**
- **QFT:** foco = «el administrador pierde mucho tiempo en cuotas, amenidades y multas»; producir 10 o más preguntas
- Recolectar: **entrevista** al administrador, **encuesta** a los residentes, **observación** de un cobro y **prototipo** de pantallas
- Priorizar preguntas: primero las que cambian el diseño (¿web o móvil?, ¿conexión bancaria?, ¿acceso de residentes?)
- Documentar: interesado, descripción, categoría, prioridad y **criterios de aceptación**
- **MoSCoW:** Must registrar pagos · Should notificaciones por sector · Could reportes · Won't (ahora) multas automáticas

### Resumen para el examen
- **Requerimiento** (SWEBOK): propiedad que debe exhibir el software; funcional y no funcional
- **Técnicas:** entrevistas, encuestas, sesiones facilitadas/JAD, prototipos, observación
- Mínimo por requerimiento: **interesado, descripción, categoría, prioridad, criterios de aceptación**
- Priorizar por **valor, costo, riesgo, aprendizaje y dependencias** · **MoSCoW**: Must, Should, Could, Would
- **QFT:** foco → producir → mejorar → priorizar → próximos pasos → reflexión
> Narración: Para llevar al examen: un requerimiento es una propiedad que debe exhibir el software, funcional o no funcional. Las técnicas de recolección son entrevistas, encuestas, sesiones facilitadas, prototipos y observación. Cada requerimiento lleva interesado, descripción, categoría, prioridad y criterios de aceptación. Se prioriza por valor, costo, riesgo, aprendizaje y dependencias, y con Moscow: must, should, could y would. Y la técnica Q F T tiene seis pasos: foco, producir, mejorar, priorizar, próximos pasos y reflexión. ¡Éxito en tu privado!

## 03 - Clasificación y documentación de requerimientos + mapas mentales
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 03 - Clasificación y documentación de requerimientos + mapas mentales.json` · Fuente: diapositivas de clase

### Clasificar y ==documentar== requerimientos
*Usuario y sistema · funcionales y no funcionales · documento de requisitos · mapas mentales*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: clasificación y documentación de requerimientos, y mapas mentales. Veremos requerimientos de usuario y de sistema, funcionales y no funcionales, el documento de requisitos y cómo apoyarse en un mapa mental. Después, tres preguntas tipo examen y un caso aplicado.

### Requerimientos de usuario contra requerimientos de sistema
**De usuario**
- Declaraciones en lenguaje natural, tablas y diagramas
- Cualquier usuario los entiende
- Incluyen las restricciones operacionales
**De sistema**
- Más detalle: funciones, servicios y restricciones
- Son la base para diseñar el sistema
- Pueden incorporarse al contrato
- Se dividen en funcionales y no funcionales
> Narración: Los requerimientos se clasifican, primero, en requerimientos de usuario y de sistema. Los de usuario son declaraciones, en lenguaje natural, tablas y diagramas, de los servicios que se espera del sistema y de las restricciones bajo las cuales debe funcionar. Los entiende cualquier usuario. Los de sistema son especificaciones más detalladas, y son la base para diseñar el sistema. Pueden incorporarse al contrato, y se dividen en funcionales y no funcionales.

### Funcionales contra no funcionales
**Funcionales**
- Una interacción del sistema con su ambiente ante un estímulo
- También lo que NO debe hacer
- Independientes de la implementación
**No funcionales**
- Fiabilidad, tiempo de respuesta, almacenamiento
- Pueden ser **más críticos** que los funcionales
- Entre ellos hay conflictos frecuentes
*Si no se cumplen los no funcionales, el sistema puede ser inútil. Ejemplo de conflicto: un robot espacial necesita pocos chips por el peso, pero chips de bajo consumo que pueden ser más.*
> Narración: Los requerimientos funcionales describen lo que el sistema debe hacer ante determinado estímulo, e incluso lo que no debe hacer. Los no funcionales definen propiedades y restricciones, como la fiabilidad, el tiempo de respuesta y el almacenamiento. Ojo: pueden ser más críticos que los funcionales, porque si no se cumplen, el sistema puede ser inútil. Los conflictos entre ellos son comunes. En el ejemplo de clase, un robot espacial necesita pocos chips para reducir el peso, pero chips de bajo consumo, que pueden ser más numerosos.

### Clasificación de los requerimientos no funcionales
| Tipo | Se originan en | Ejemplos |
|---|---|---|
| Del producto | Cómo debe comportarse el producto final | Usabilidad, eficiencia, rendimiento, espacio, fiabilidad, portabilidad |
| Organizacionales | Políticas y procedimientos de la organización | Estándares, metodología, entrega, implementación |
| Externos | Factores ajenos al sistema y a su desarrollo | Interoperabilidad, legales, privacidad, seguridad, éticos |
> Narración: Los requerimientos no funcionales se clasifican en tres tipos. Los del producto especifican cómo debe comportarse el producto final: usabilidad, eficiencia, rendimiento, espacio, fiabilidad y portabilidad. Los organizacionales son consecuencia de las políticas y procedimientos de la organización, como estándares, metodología y entrega. Y los externos surgen de factores ajenos al sistema y a su desarrollo: interoperabilidad, requisitos legales, privacidad y requisitos éticos.

### Verificables y de dominio
**No funcional verificable**
**De dominio**
> Narración: Un problema de los no funcionales es que a veces son difíciles de verificar. Un objetivo como que el sistema sea fácil de usar se vuelve verificable con una medida: tras dos horas de entrenamiento, los controladores usan todas las funciones, y los errores se reducen a la mitad. Los requerimientos de dominio se derivan del dominio de la aplicación. Por ejemplo, por privacidad, no se deben guardar los números de tarjetas de crédito. Si no se satisfacen, el sistema puede no funcionar.

### El documento de requisitos
- Es la declaración **oficial** de lo que se requiere de los desarrolladores
- Incluye los requisitos de **usuario** y la especificación de los de **sistema**
- Dice **QUÉ** debe hacer el sistema, no **CÓMO**: no es un documento de diseño
*Estándar IEEE: introducción · índice · descripción general · requisitos específicos · apéndices.*
> Narración: El documento de requisitos es la declaración oficial de lo que se requiere de los desarrolladores. Incluye tanto los requisitos de usuario como la especificación de los de sistema. No es un documento de diseño: debe establecer qué debe hacer el sistema, no cómo hacerlo. El estándar I triple E define una estructura genérica: introducción, índice, descripción general, requisitos específicos y apéndices.

### Mapa mental: ordenar las ideas del proyecto
**Idea central → Ideas secundarias → Subtemas**
- **Idea central**: el concepto principal en el centro
- **Ideas secundarias**: los temas, unidos por ramas con una palabra clave
- **Subtemas**: tantas capas como hagan falta
*Sirve para lluvias de ideas y para mapear un proyecto en sus fases iniciales. Herramientas: XMind, MindMeister, Lucidchart y OmniGraffle.*
> Narración: Un mapa mental es una forma de tomar notas que captura ideas en un diagrama no lineal. Tiene una idea principal central, respaldada por ideas secundarias, y tantas capas de subtemas como hagan falta. Las ramas conectan las ideas, y normalmente llevan una palabra clave que explica la conexión. Sirve para lluvias de ideas y para empezar a mapear un proyecto en sus fases iniciales. Se puede hacer con X Mind, Mind Meister, Lucidchart u Omni Graffle.

### Quiz: «El sistema debe responder cualquier consulta en menos de 2 segundos con 500 usuarios concurrentes». ¿Qué tipo de requerimiento es?
- a) No funcional del producto (rendimiento)
- b) Funcional
- c) No funcional organizacional
- d) De usuario, sin restricciones
**Correcta: a** — Tiempo de respuesta bajo carga es una propiedad del producto: no funcional de rendimiento.

### Quiz: Un requerimiento dice «el sistema debe ser fácil de usar». ¿Cómo se vuelve verificable?
- a) Agregándole la palabra «muy»
- b) Dibujándolo en un diagrama
- c) Pasándolo a requerimiento funcional
- d) Con una medida: 2 h de entrenamiento y la mitad de errores
**Correcta: d** — Un no funcional verificable se expresa con una medida comprobable.

### Quiz: Un desarrollador propone incluir en el documento de requisitos el diagrama de clases y el motor de base de datos. ¿Es correcto?
- a) Sí: el documento de requisitos es el de diseño
- b) No: dice QUÉ debe hacer el sistema, no CÓMO
- c) Sí, siempre que siga el estándar IEEE
- d) No: solo debe incluir no funcionales
**Correcta: b** — El documento de requisitos no es de diseño: establece QUÉ, no CÓMO.

### Caso práctico
**Enunciado:** Una clínica pide un sistema de citas y recibe: (1) «los pacientes agendan citas por internet», (2) «el sistema debe ser rápido», (3) «no se guardan números de tarjeta», (4) «debe seguir la política de seguridad de la clínica». ==Clasifíquelos y vuelva verificable el (2).==
**Solución:**
- (1) **Funcional**: lo que el sistema debe hacer
- (2) **No funcional del producto** (rendimiento): así no es verificable
- (3) Requisito de **dominio / externo** (privacidad): restringe qué se guarda
- (4) **No funcional organizacional**: viene de las políticas de la clínica
- Corregir (2): «con 50 usuarios simultáneos, cada búsqueda de citas responde en menos de 2 segundos»

### Resumen para el examen
- **Usuario:** lenguaje natural, lo entiende todo usuario · **Sistema:** detallado, base del diseño
- **Funcionales:** qué hace · **No funcionales:** propiedades y restricciones, pueden ser más críticos
- No funcionales: **producto**, **organizacionales** y **externos** · deben ser **verificables**
- **Documento de requisitos:** QUÉ, no CÓMO · estructura IEEE
- **Mapa mental:** idea central → temas → subtemas, con ramas y palabras clave
> Narración: Para llevar al examen: los requerimientos de usuario se escriben en lenguaje natural, y los de sistema son detallados y base del diseño. Los funcionales dicen qué hace el sistema, y los no funcionales son propiedades y restricciones, que pueden ser más críticos. Se clasifican en del producto, organizacionales y externos, y deben ser verificables. El documento de requisitos dice qué, no cómo, y sigue la estructura I triple E. Y el mapa mental ordena las ideas desde una idea central. ¡Éxito en tu privado!

## 04 - Metodologías: Waterfall, Scrum, XP y otras (APF, PRINCE2, PRISM)
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 04 - Metodologías: Waterfall, Scrum, XP y otras (APF, PRINCE2, PRISM).json` · Fuente: diapositivas de clase

### ==Metodologías== de proyectos: Scrum, XP y más
*Tradicional y ágiles · Manifiesto Ágil · roles y eventos · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: metodologías de proyectos. Veremos el enfoque tradicional, el Manifiesto Ágil, Scrum, Extreme Programming y otras como APF, PRINCE dos y PRISM. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es una metodología de proyectos?
- Modelos para **iniciar, planificar, ejecutar, controlar y cerrar** el trabajo de un equipo
- Dan **estructura**, herramientas, técnicas y estándares, y mejoran la colaboración
- **Tradicional (waterfall):** secuencial; la rige el **PMI** con su libro **PMBOK**
*Frente al tradicional están las metodologías ágiles, que se basan en el Manifiesto Ágil.*
> Narración: Las metodologías de proyectos son modelos para iniciar, planificar, ejecutar, controlar y cerrar el trabajo de un equipo. Organizan el proyecto en una estructura, dan herramientas, técnicas y estándares, y mejoran la colaboración. La metodología tradicional, o waterfall, es secuencial, y la rige el P M I mediante el libro P M B O K. Frente a ella están las metodologías ágiles, que se basan en el Manifiesto Ágil.

### Manifiesto Ágil: se valora más…
| Se valora más | Que |
|---|---|
| Individuos e interacciones | Procesos y herramientas |
| Software funcionando | Documentación extensiva |
| Colaboración con el cliente | Negociación contractual |
| Respuesta ante el cambio | Seguir un plan |

*Nota:* Se valoran también los elementos de la derecha, pero **más los de la izquierda**.
> Narración: El Manifiesto Ágil valora más a los individuos y sus interacciones que a los procesos y herramientas. Valora más el software funcionando que la documentación extensiva. Valora más la colaboración con el cliente que la negociación contractual, y la respuesta ante el cambio más que seguir un plan. Aunque se valoran los elementos de la derecha, se valoran más los de la izquierda.

### Scrum: roles, artefactos y eventos
| Elemento | Contenido |
|---|---|
| Roles | Product Owner · Scrum Master · Developers (autoorganizados y multifuncionales) |
| Artefactos | Product Backlog · Sprint Backlog · Incremento · Definition of Done · historias de usuario |
| Eventos | Sprint (1 a 4 semanas) · Planning · Daily · Refinement · Review · Retrospective |
| Pros y contras | Se prueba y repara fácil · la salida de un integrante puede ser fatal y el alcance crece fácil |
> Narración: Scrum es una metodología ágil cuya premisa es la productividad. Tiene tres roles: el Product Owner, el Scrum Master, y los Developers, que son autoorganizados y multifuncionales. Scrum no reconoce títulos: todos son desarrolladores. Sus artefactos son el Product Backlog, el Sprint Backlog, el incremento, la definición de hecho, y las historias de usuario. Los eventos son el sprint, de una a cuatro semanas, y las reuniones de planning, daily, refinement, review y retrospective. Como ventaja, lo nuevo se prueba y se repara fácil. Como desventaja, la salida de un integrante puede ser fatal, y es fácil expandir el alcance.

### Eventos de Scrum dentro de cada Sprint
1. **Sprint Planning** — el equipo elige las historias que se compromete a completar y genera el Sprint Backlog
2. **Daily** — 15 minutos como máximo, mismo lugar y hora: inspeccionar el Sprint Backlog y quitar impedimentos
3. **Refinement** — el Product Owner aclara dudas y el equipo estima las historias
4. **Sprint Review** — se presentan las historias completadas y el Product Owner las aprueba
5. **Retrospective** — qué funcionó, qué mejorar, qué se aprendió: acciones de mejora
> Narración: En el sprint planning, el equipo toma la lista priorizada, elige las historias de usuario que se compromete a completar, y genera el sprint backlog y el objetivo del sprint. La daily dura quince minutos como máximo, a la misma hora y en el mismo sitio: se inspecciona el sprint backlog, se adapta el plan y se eliminan impedimentos. En el refinement, el product owner aclara dudas y el equipo estima las historias. En el sprint review, el equipo presenta lo completado y el product owner lo aprueba. Y en la retrospective se analiza qué funcionó, qué mejorar y qué se aprendió, para sacar acciones de mejora.

### Extreme Programming (XP): Kent Beck, iteraciones de 1 a 3 semanas
| Proceso XP | Prácticas |
|---|---|
| Planificación | Historias de usuario con story points; si pasan de 3 semanas se dividen; velocidad del proyecto |
| Diseño | Simple (KIS), tarjetas CRC, spikes (prototipos para reducir riesgo) y refactorización |
| Codificación | Pruebas unitarias antes del código, pair programming e integración continua |
| Pruebas | Regresión diaria y automatizada; pruebas de aceptación derivadas de las historias |
> Narración: Extreme Programming, o X P, fue propuesta por Kent Beck, con iteraciones de una a tres semanas. Tiene cuatro procesos. En planificación se crean historias de usuario con story points; si una pasa de tres semanas, se divide. Después de la primera entrega se calcula la velocidad del proyecto. En diseño se sigue el principio de mantenerlo simple, K I S, con tarjetas C R C, spikes, que son prototipos para reducir riesgos, y refactorización. En codificación se escriben las pruebas unitarias antes del código, se programa en parejas y se integra de forma continua. Y en pruebas, se ejecutan las pruebas de regresión a diario y de forma automatizada, y se hacen pruebas de aceptación derivadas de las historias.

### Otras metodologías
| Metodología | Premisa | Contra |
|---|---|---|
| APF · Adaptive Project Framework | Aprender de la experiencia: se conoce la meta pero no el camino; el alcance cambia en cada etapa | Retrasos y aumentos de presupuesto |
| PRINCE2 | Proyectos en ambientes controlados, con justificación de negocio; la junta es dueña del proyecto | Mucha documentación; cuesta adaptarse a cambios |
| PRISM | Aprender a ser verde: planeación con medidas ambientales sostenibles | Falla si la sostenibilidad no es prioridad en todos los niveles |
> Narración: El A P F, Adaptive Project Framework, busca aprender de la experiencia. Es bueno cuando se conoce la meta pero no cómo llegar, y los interesados pueden cambiar el alcance al inicio de cada etapa. Su contra son los retrasos y los aumentos de presupuesto. PRINCE dos es para proyectos en ambientes controlados: requiere justificación de negocio, y el proyecto pertenece a una junta responsable del éxito. Genera mucha documentación, pero cuesta adaptarse a cambios. PRISM busca aprender a ser verde: incorpora medidas ambientales sostenibles a la planeación. Reduce costos y mejora la reputación, pero no funciona si la sostenibilidad no es prioridad en todos los niveles.

### Quiz: Un equipo se reúne cada día 15 minutos, a la misma hora y lugar, para inspeccionar el Sprint Backlog y eliminar impedimentos. ¿Qué evento de Scrum es?
- a) Sprint Review
- b) Daily Scrum
- c) Refinement
- d) Sprint Planning
**Correcta: b** — La Daily dura máximo 15 minutos y revisa el Sprint Backlog y los impedimentos.

### Quiz: Un equipo quiere escribir primero las pruebas unitarias, programar en parejas e integrar el código de forma continua. ¿Qué metodología describe?
- a) Scrum
- b) PRINCE2
- c) APF
- d) Extreme Programming (XP)
**Correcta: d** — Pruebas antes del código, pair programming e integración continua son prácticas de XP.

### Quiz: Una entidad pública necesita un proyecto en ambiente controlado, con justificación de negocio y una junta responsable del éxito. ¿Qué metodología encaja?
- a) Scrum
- b) XP
- c) PRINCE2
- d) PRISM
**Correcta: c** — PRINCE2: ambientes controlados, caso de negocio y una junta dueña del proyecto.

### Caso práctico
**Enunciado:** Una startup de reparto desarrolla una app: los requisitos cambian cada semana, el dueño del producto está disponible a diario y quieren entregar valor cada 2 semanas. Un cliente corporativo, en cambio, exige alcance, plazo y presupuesto fijos. ==Recomiende metodología para cada caso y defina roles y eventos para la startup.==
**Solución:**
- Startup: **Scrum** (requisitos cambiantes y entregas cortas) · cliente corporativo de alcance fijo: **tradicional / PMBOK**
- Roles: **Product Owner**, **Scrum Master** y **Developers** autoorganizados
- Sprints de **2 semanas**: Planning → Daily de 15 min → Review → Retrospective
- **Refinement** del Product Backlog: historias de usuario priorizadas y estimadas
- **Definition of Done:** una historia termina solo si está probada y aprobada por el Product Owner

### Resumen para el examen
- **Tradicional (waterfall):** secuencial, PMI y PMBOK · **ágil:** Manifiesto Ágil, responde al cambio
- **Scrum:** Product Owner, Scrum Master, Developers · sprints de 1 a 4 semanas · Daily de 15 min
- **XP:** historias y story points, KIS, CRC, spikes, pruebas antes del código, pair programming
- **APF:** alcance cambiante · **PRINCE2:** ambiente controlado y documentado · **PRISM:** sostenible
- Elegir según qué tan **estables** son los requisitos, el cliente y el contrato
> Narración: Para llevar al examen: la metodología tradicional es secuencial, y la rige el P M I con el P M B O K, mientras que las ágiles responden al cambio, según el Manifiesto Ágil. Scrum tiene tres roles, sprints de una a cuatro semanas y una daily de quince minutos. X P usa historias, story points, diseño simple, pruebas antes del código y pair programming. A P F admite alcance cambiante, PRINCE dos es para ambientes controlados y documentados, y PRISM es sostenible. Y se elige según qué tan estables sean los requisitos, el cliente y el contrato. ¡Éxito en tu privado!

## 05 - Diagramas UML: casos de uso, clases, objetos, estados, componentes, implementación, secuencia y colaboración
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 05 - Diagramas UML: casos de uso, clases, objetos, estados, componentes, implementación, secuencia y colaboración.json` · Fuente: diapositivas de clase

### Diagramas ==UML==: modelar el sistema
*Casos de uso · clases · objetos · estados · componentes · implementación · secuencia · colaboración*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: diagramas U M L, el lenguaje unificado de modelado. Es un lenguaje gráfico para visualizar, construir y documentar un sistema. Veremos los diagramas de casos de uso, clases, objetos, estados, componentes, implementación, secuencia y colaboración. Después, tres preguntas tipo examen y un caso aplicado.

### Diagrama de casos de uso: los requisitos desde el usuario
**Elementos**
- **Actores:** usuarios u otros sistemas
- **Casos de uso:** el comportamiento ante un estímulo del actor; se nombran con una frase verbal
- Límite del sistema y asociaciones
**Cada caso se documenta con**
- Nombre y descripción
- **Requisitos:** lo que debe proveer
- **Restricciones:** cómo NO debe comportarse
- Condiciones **pre y post**
*Es el modelo más simple y efectivo para modelar los requisitos desde la perspectiva del usuario.*
> Narración: El diagrama de casos de uso es el modelo más simple y efectivo para modelar los requisitos desde la perspectiva del usuario. Está compuesto por actores, que representan usuarios u otros sistemas, y casos de uso, que representan el comportamiento del sistema ante un estímulo de un actor. Cada caso se nombra con una frase verbal. Cada caso de uso se documenta con nombre y descripción, requisitos, que son lo que debe proveer, restricciones, que son cómo no debe comportarse, y condiciones previas y posteriores.

### Diagrama de clases: multiplicidad
| Símbolo | Significa |
|---|---|
| 1 | Exactamente una instancia |
| 0..1 | Cero o una |
| * | Muchas |
| 0..* | De cero a muchas |
| 1..* | De una a muchas |

*Nota:* Una clase tiene **nombre, atributos y métodos**; una **interfaz** necesita al menos una clase que la implemente. El diagrama de **objetos** muestra instancias de esas clases en un momento dado.
> Narración: El diagrama de clases visualiza las relaciones entre las clases del sistema. Cada clase tiene un nombre, atributos y métodos. Una interfaz define métodos generales y debe tener al menos una clase que la implemente. Y los paquetes organizan las clases en espacios de nombres. La multiplicidad indica cuántas instancias se vinculan: uno, cero o uno, muchas, de cero a muchas, y de una a muchas. Por ejemplo, una persona puede tener varios carros, pero un carro no puede tener varios dueños. El diagrama de objetos, por su parte, muestra instancias de las clases en un momento dado.

### Tipos de relación en el diagrama de clases
| Relación | Cómo se dibuja | Significado |
|---|---|---|
| Asociación bidireccional | Línea continua | Ambas clases saben que la relación existe |
| Asociación unidireccional | Línea con flecha | Solo una clase conoce la relación |
| Agregación | Rombo vacío | La parte puede sobrevivir sin el todo |
| Composición | Rombo lleno | El ciclo de vida de la parte depende del todo |
| Herencia | Flecha con triángulo vacío | La subclase hereda de la superclase |
| Tripartita | Línea punteada a una clase de asociación | Una asociación entre dos clases crea una instancia de una tercera |
> Narración: Las asociaciones pueden ser bidireccionales, cuando ambas clases saben que la relación existe, o unidireccionales, cuando solo una la conoce y se dibuja con una flecha. La agregación se dibuja con un rombo vacío: la parte puede sobrevivir sin el todo. La composición, con un rombo lleno, es más fuerte: el ciclo de vida de la parte depende del todo. La herencia relaciona una subclase con su superclase. Y la asociación tripartita crea una instancia de una tercera clase a partir de una asociación entre dos.

### Diagrama de estados: el ciclo de vida de un objeto (ejemplo: pedido)
**Created → Shipping → Delivered → Closed**
- **Created**: estado tras crear el pedido
- **Shipping**: tras la transición request shipment
- **Delivered**: tras confirm arrival
- **Closed**: estado final
*Desde Created también se puede ir a **Cancelled** con cancel order. Cada transición tiene **disparador [guarda] / efecto**; puede volver al mismo estado (recursiva) y los estados pueden ser compuestos.*
> Narración: El diagrama de estados muestra el comportamiento de un solo objeto: la secuencia de eventos que atraviesa durante su vida. Tiene un estado inicial, estados intermedios y un estado final. En el ejemplo del pedido, pasa de created a shipping con request shipment, luego a delivered con confirm arrival, y termina en closed. Desde created también puede ir a cancelled con cancel order. Las transiciones se dibujan con flechas y pueden tener un disparador, una guarda y un efecto. Una transición puede volver al mismo estado, y los estados compuestos incluyen diagramas dentro de un estado.

### Componentes e implementación
**Diagrama de componentes**
- Mayor abstracción que una clase: un componente se implementa con una o más clases
- **Interfaces requeridas** (conector de ensamble)
- Componentes con **puertos**
**Diagrama de implementación**
- La configuración en tiempo de ejecución
- **Nodos físicos** y asociaciones de comunicación
- Qué instancias de componentes se ejecutan en cada nodo
> Narración: El diagrama de componentes muestra todas las partes que integran el software. Tiene un nivel de abstracción más alto que el de clases, porque un componente se implementa con una o más clases. Incluye interfaces requeridas, con conectores de ensamble, y componentes con puertos. El diagrama de implementación modela la configuración en tiempo de ejecución, con nodos físicos y las asociaciones de comunicación entre ellos. Es importante especificar qué instancias de componentes se ejecutan en cada nodo.

### Diagrama de secuencia: los mensajes
| Mensaje | Qué es |
|---|---|
| Síncrono | El emisor envía el mensaje y espera uno de retorno |
| Asíncrono | El emisor envía y continúa de inmediato con el siguiente |
| Retorno | La respuesta esperada tras una llamada síncrona |
| Reflexivo | Un objeto se envía un mensaje a sí mismo |
| Perdido / encontrado | Se desconoce el destino / se desconoce el origen (poco comunes) |

*Nota:* Participan **actores** y **líneas de vida**. El diagrama de **colaboración** muestra los mismos mensajes como enlaces entre objetos.
> Narración: El diagrama de secuencia modela la interacción entre objetos, en el orden en que ocurre. Participan actores, que son roles de usuarios u otros sistemas, y líneas de vida, que representan a cada participante. Un mensaje síncrono espera un mensaje de retorno, y uno asíncrono continúa de inmediato. El retorno es la respuesta esperada. El mensaje reflexivo es cuando un objeto se escribe a sí mismo. Los perdidos y encontrados son poco comunes. Y el diagrama de colaboración muestra los mismos mensajes, pero como enlaces entre objetos.

### Quiz: Un diagrama muestra Pedido y LíneaDePedido: si se elimina el pedido, sus líneas dejan de existir. ¿Qué relación UML corresponde?
- a) Composición (rombo lleno)
- b) Agregación (rombo vacío)
- c) Asociación unidireccional
- d) Herencia
**Correcta: a** — El ciclo de vida de la parte depende del todo: composición, rombo lleno.

### Quiz: Una persona puede tener varios carros, pero cada carro tiene un solo dueño. ¿Qué multiplicidad corresponde?
- a) Persona 0..* · Carro 0..*
- b) Persona 1 · Carro 1
- c) Persona 1 · Carro 0..*
- d) Persona 0..1 · Carro 1..*
**Correcta: c** — Cada carro se relaciona con una persona (1); cada persona, con cero o muchos carros (0..*).

### Quiz: Se quiere mostrar, en orden, cómo viaja el mensaje de inicio de sesión entre el usuario, la app y el servidor, con la respuesta esperada. ¿Qué diagrama usa?
- a) De clases
- b) De estados
- c) De componentes
- d) De secuencia
**Correcta: d** — Mensajes entre participantes en el tiempo, con retorno: diagrama de secuencia.

### Caso práctico
**Enunciado:** Un hospital modela su módulo de citas: el paciente solicita una cita, la recepcionista la confirma y el sistema notifica. Una cita puede estar Solicitada, Confirmada, Atendida o Cancelada. Un paciente tiene muchas citas. ==Indique qué diagramas UML usaría y qué mostraría cada uno.==
**Solución:**
- **Casos de uso:** actores Paciente y Recepcionista; casos «Solicitar cita» y «Confirmar cita»
- **Clases:** Paciente 1 — 0..* Cita, con atributos y métodos de cada clase
- **Estados** de Cita: Solicitada → Confirmada → Atendida, o Cancelada
- **Secuencia:** Paciente → App → Servidor → Recepcionista, con mensajes síncronos y retorno
- **Implementación:** nodos servidor y celular, con los componentes que corren en cada uno

### Resumen para el examen
- **UML:** lenguaje gráfico para visualizar, construir y documentar sistemas
- **Casos de uso:** actores y casos (frase verbal) · **clases:** nombre, atributos, métodos, multiplicidad
- **Agregación** = rombo vacío (la parte sobrevive) · **composición** = rombo lleno (depende del todo)
- **Estados:** un objeto y sus transiciones · **componentes / implementación:** partes y nodos físicos
- **Secuencia:** mensajes en el tiempo (síncrono espera retorno) · **colaboración:** enlaces
> Narración: Para llevar al examen: U M L es un lenguaje gráfico para visualizar, construir y documentar sistemas. El caso de uso tiene actores y casos con frase verbal, y el diagrama de clases tiene nombre, atributos, métodos y multiplicidad. La agregación es un rombo vacío, y la composición un rombo lleno. El diagrama de estados sigue a un objeto; los de componentes e implementación muestran partes y nodos físicos. Y el de secuencia muestra mensajes en el tiempo, donde el síncrono espera retorno, y el de colaboración los muestra como enlaces. ¡Éxito en tu privado!

## 06 - Estimación de software: métodos tradicionales y ágiles (tallas de camiseta, Planning Poker)
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 06 - Estimación de software: métodos tradicionales y ágiles (tallas de camiseta, Planning Poker).json` · Fuente: diapositivas de clase

### ==Estimación== de software: tradicional y ágil
*Histórico, consenso, expertos · tallas de camiseta · Planning Poker · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: estimación de software. Veremos qué es estimar, los métodos tradicionales, y los métodos ágiles de tallas de camiseta y Planning Poker. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es estimar?
- Establecer el valor de un **evento futuro**: no es necesariamente el valor real
- Por eso se deja por escrito **lo que se asume** al estimar
- Un proyecto de software requiere **experiencia** y **claridad en los requerimientos**
*Estimar sirve para planificar: sin una estimación razonable no se puede coordinar el trabajo.*
> Narración: Estimar es establecer el valor de un evento futuro. Eso indica que no será precisamente el valor real, y por eso es importante dejar por escrito lo que se asume al momento de estimar. La estimación de un proyecto de software requiere experiencia y claridad en los requerimientos.

### Métodos de estimación tradicionales
| Método | Cómo funciona |
|---|---|
| Histórico | Se asume que el proyecto es similar a proyectos pasados y se toma la estimación real de aquellos |
| Consenso grupal | Se consulta a un grupo; cada uno estima con la información conocida y se saca el promedio |
| Juicio de expertos | Se consulta a quienes más conocen el tema: es la forma más utilizada |
> Narración: Los métodos tradicionales más utilizados son tres. El histórico asume que el proyecto es similar a proyectos pasados, y toma la estimación real de aquellos. El consenso grupal consulta a un grupo, donde cada persona estima con la información conocida, y se saca el promedio. Y el juicio de expertos consulta a las personas que más conocen del tema, y es la forma más utilizada.

### Estimación tradicional contra estimación ágil
**Tradicional**
- Histórico, consenso y juicio de expertos
- Busca acercarse a un valor concreto
- Más precisión numérica
**Ágil**
- Estima funciones completas, no tareas
- Rápida y de baja curva de aprendizaje
- Hay que convertir a puntos para la velocidad
- Puede perder precisión
> Narración: En la estimación ágil se estiman funciones o características completas, y no tareas. Es rápida y tiene una baja curva de aprendizaje. A cambio, hay que convertir las estimaciones a puntos para calcular la velocidad del equipo, y en algunos equipos puede perder precisión.

### Ágil: método de tallas de camiseta
| Talla | Story points |
|---|---|
| XS | 0 – 1 |
| S | 2 – 3 |
| M | 5 – 8 |
| L | 13 – 20 |
| XL | 40 |
| XXL | 100 – ∞ |

*Nota:* Estima el **tamaño relativo** de funciones completas, sin asociar tiempo absoluto. Para trazar la **velocidad** del equipo hay que convertir las tallas a story points con esta tabla.
> Narración: En el método de tallas de camiseta, el equipo estima funciones completas según su tamaño relativo: X S, S, M, L, X L y X X L, sin asociar un tiempo absoluto. Al eliminar la precisión numérica, el equipo piensa de forma más abstracta sobre el esfuerzo. Pero requiere un esfuerzo adicional: hay que convertir las tallas a story points con una tabla de conversión, para poder trazar la velocidad estimada del equipo. X S vale de cero a uno, S de dos a tres, M de cinco a ocho, L de trece a veinte, X L cuarenta, y X X L de cien a infinito.

### Ágil: Planning Poker, las cartas
| Cartas | Interpretación |
|---|---|
| 1, 2, 3 | Tareas pequeñas |
| 5, 8, 13 | Tareas medianas |
| 20, 40 | Tareas largas o grandes |
| 100 | Tarea muy larga |
| ∞ | Tarea demasiado grande |
| ? | No se tiene idea de qué implica ni qué tan grande es |

*Nota:* Usa la secuencia de **Fibonacci modificada**: a mayor tamaño, **mayor incertidumbre**.
> Narración: En Planning Poker, todas las personas comprometidas con el desarrollo opinan para estimar el esfuerzo de cada historia de usuario de un sprint. Se usa la secuencia de Fibonacci modificada, porque a mayor tamaño hay mayor incertidumbre. Las cartas uno, dos y tres son para tareas pequeñas. Cinco, ocho y trece, para medianas. Veinte y cuarenta, para tareas grandes. Cien, para una tarea muy larga. Infinito, para una demasiado grande. Y el signo de interrogación significa que no se tiene idea de qué implica la tarea.

### Planning Poker paso a paso
1. **Preparar** — reunir al equipo y establecer la unidad de medida
2. **Entender** — leer las historias de usuario y preguntar para aclarar requisitos, criterios de aceptación y escenarios
3. **Votar** — todos estiman la complejidad de cada historia con sus cartas
4. **Discutir** — se explican el mínimo y el máximo y se unifican criterios
5. **Votar de nuevo** — el equipo estima otra vez hasta converger
> Narración: Los pasos son: reunir al equipo y establecer la unidad de medida; leer las historias de usuario y hacer preguntas para aclarar requisitos, criterios de aceptación y escenarios. Luego, todos estiman la complejidad de cada historia con sus cartas. Se discute en base al mínimo y al máximo, y se unifican criterios. Y el equipo estima de nuevo.

### Quiz: Un equipo asume que su nueva app será parecida a tres que ya entregó y toma las estimaciones reales de aquellos proyectos. ¿Qué método usa?
- a) Juicio de expertos
- b) Consenso grupal
- c) Histórico
- d) Planning Poker
**Correcta: c** — Se apoya en proyectos pasados similares: método histórico.

### Quiz: Un equipo estima funciones completas como «M» o «XL», sin asignar horas. ¿Qué método es y qué debe hacer para calcular su velocidad?
- a) Planning Poker; convertir a horas
- b) Tallas de camiseta; convertir a story points con una tabla
- c) Histórico; promediar los proyectos
- d) Consenso; repetir la votación
**Correcta: b** — Tallas de camiseta: tamaño relativo; se convierte a story points para trazar la velocidad.

### Quiz: En Planning Poker, la mayoría muestra 5 y 8, pero una persona muestra 40. ¿Qué se hace?
- a) Discutir el mínimo y el máximo, unificar criterios y votar de nuevo
- b) Promediar los votos y seguir
- c) Descartar el voto de 40
- d) Pasar la historia al final sin discutirla
**Correcta: a** — Se discuten los extremos, se unifican criterios y el equipo vota otra vez.

### Caso práctico
**Enunciado:** Un equipo de 5 personas debe estimar 4 historias para su sprint: login, reporte en PDF, integración con una pasarela de pago y cambio de color de un botón. Hay poco tiempo y un desarrollador nuevo. ==Proponga el método, los valores y qué hacer si los votos difieren mucho.==
**Solución:**
- **Tallas de camiseta** para ordenar rápido: botón = XS, login = S, reporte PDF = M, pasarela de pago = L
- Convertir a **story points** con la tabla: XS 1, S 3, M 8, L 20
- Refinar con **Planning Poker**, leyendo cada historia y aclarando los criterios de aceptación
- Votos muy distintos (por ejemplo 3 y 20): explican **mínimo y máximo**, aclaran dudas y **votan de nuevo**
- Documentar los **supuestos** y calcular la **velocidad** con los puntos completados

### Resumen para el examen
- **Estimar** = valor de un evento futuro; se documentan los **supuestos**
- **Tradicionales:** histórico · consenso grupal · juicio de expertos (el más usado)
- **Tallas de camiseta:** XS, S, M, L, XL, XXL → story points con tabla de conversión
- **Planning Poker:** Fibonacci modificada (1, 2, 3, 5, 8, 13, 20, 40, 100, ∞, ?)
- Votos distintos: **discutir mínimo y máximo** y votar de nuevo
> Narración: Para llevar al examen: estimar es establecer el valor de un evento futuro, y se documentan los supuestos. Los métodos tradicionales son el histórico, el consenso grupal y el juicio de expertos, que es el más usado. Las tallas de camiseta se convierten a story points con una tabla. Planning Poker usa la secuencia de Fibonacci modificada, y cuando los votos son distintos, se discuten el mínimo y el máximo y se vota de nuevo. ¡Éxito en tu privado!

## 07 - Planificación: EDT, CPM-ruta crítica, PERT y Gantt
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 07 - Planificación: EDT, CPM-ruta crítica, PERT y Gantt.json` · Fuente: diapositivas de clase

### ==Planificación== de proyectos: EDT, CPM, PERT y Gantt
*Ruta crítica, holguras y cronograma · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: planificación de proyectos. Veremos la estructura de descomposición del trabajo, el método de la ruta crítica, PERT, el diagrama de Gantt y la planeación ágil. Después, tres preguntas tipo examen y un caso aplicado.

### Planificar: el programa de actuación para alcanzar los objetivos (basado en consenso)
1. **1 · Definir las actividades** — con la EDT, se divide el proyecto en partes manejables
2. **2 · Ordenar las actividades** — identificar las dependencias entre ellas
3. **3 · Asignar recursos y estimar la duración** — quién hace cada actividad y cuánto tarda
4. **4 · Calcular la programación** — cuándo debe hacerse cada actividad
> Narración: Planificar es realizar el programa de actuación para alcanzar unos objetivos previamente definidos. Es el elemento que permite coordinar a todas las partes, y por eso debe basarse en el consenso. Los pasos tradicionales son cuatro. Primero, definir las actividades. Segundo, ordenarlas e identificar las dependencias entre ellas. Tercero, asignar recursos a las actividades y estimar su duración. Y cuarto, calcular la programación: cuándo tiene que hacerse cada actividad.

### Definición de actividades: la EDT
**EDT / WBS**
- Divide el proyecto en partes pequeñas y manejables
- Permite ganar nivel de detalle
- Es la base para definir las actividades
**Tipos de actividades**
- **Discretas:** tareas interrelacionadas con inicio y fin bien definidos
- **Continuas:** tareas sin un inicio o un fin bien establecido
> Narración: Para definir las actividades se usa la EDT, la estructura de descomposición del trabajo, que divide el proyecto en partes pequeñas y manejables, para ganar nivel de detalle. Las actividades pueden ser discretas, cuando tienen un inicio y un fin bien definidos, o continuas, cuando no tienen un inicio o un fin bien establecido.

### CPM: método de la ruta crítica
**Actividades → Grafo → Holguras → Ruta crítica**
- **Actividades**: identificarlas y relacionar las predecesoras
- **Grafo**: construirlo y definir tiempos y costos
- **Holguras**: holgura = tardío − temprano
- **Ruta crítica**: las actividades con holgura 0
*La duración de la **ruta crítica** es la duración del proyecto: cualquier retraso en ella retrasa la fecha final, porque no hay holgura.*
> Narración: El CPM permite programar la ejecución y el control de proyectos, y establecer la ruta crítica. Sus pasos son identificar las actividades, establecer la relación entre ellas, construir un grafo, definir costos y tiempos, determinar las holguras y determinar la ruta crítica. La holgura es la diferencia entre el tiempo tardío y el temprano de una actividad. La ruta crítica está formada por las actividades con holgura cero, y su duración determina la duración de todo el proyecto. Cualquier retraso en ella afecta la fecha de término.

### CPM, ejemplo de clase: la producción de un libro de texto
| Actividad | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Holgura | 0 | 1 | 7 | 5 | 0 | 0 | 0 | 5 | 0 | 0 |

*Nota:* La **ruta crítica es A-E-F-G-I-J**: las actividades con holgura 0. Hay que asegurar que no haya retrasos en ella; B, C, D y H tienen margen.
> Narración: En el ejemplo de clase, un editor tiene un contrato con un autor para publicar un libro de texto, y se pide encontrar la ruta crítica. La tabla de holguras muestra cero para las actividades A, E, F, G, I y J. Por eso la ruta crítica es A, E, F, G, I, J, y hay que asegurarse de que no tenga retrasos. Las demás actividades tienen margen, de uno a siete.

### PERT: método probabilístico
- Tiempo esperado (media): `t_{e} = (a + 4m + b) / 6` — a = tiempo optimista · m = tiempo más probable · b = tiempo pesimista
- Varianza de la actividad: `σ^{2} = ((b − a) / 6)^{2}` — Mide la incertidumbre: crece cuando optimista y pesimista están lejos
*PERT supone que la duración de cada actividad es una **variable aleatoria**, por eso usa tres estimaciones.*
> Narración: PERT es un método probabilístico: supone que la duración de una actividad es una variable aleatoria, y por eso toma tres estimaciones de tiempo. El tiempo optimista, a, es la duración en las condiciones más favorables. El pesimista, b, en las peores condiciones. Y el más probable, m, es el valor más probable de la duración. El tiempo esperado es a más cuatro veces m más b, todo dividido entre seis. Y la varianza es b menos a, entre seis, al cuadrado.

### Gantt y matriz de responsabilidades
**Diagrama de Gantt**
- Muestra las tareas que se hacen en paralelo
- Muestra las dependencias entre tareas
- Se pueden dejar las holguras al final
**Matriz de responsabilidades**
- Cada tarea tiene un recurso o talento asignado
- Recursos = materiales · talento = personas
- No se deben sobreasignar
*Programación basada en redes: CPM/PERT y ROY. Basada en barras: Gantt.*
> Narración: El diagrama de Gantt permite tener un cronograma basado en fechas, observar las tareas que se pueden realizar en paralelo, y ver las dependencias entre las tareas. La matriz de responsabilidades asigna a cada tarea un recurso o un talento: los recursos son materiales, y el talento es humano. No deben estar sobreasignados. La programación puede basarse en redes, como CPM, PERT y ROY, o en barras, como Gantt.

### Planeación ágil
- **Sprint Planning** antes de iniciar cada sprint, con la lista de historias **priorizadas**
- Se define el **Sprint Backlog** y el objetivo del sprint
- El equipo se **compromete** a completar las historias en el tiempo del sprint
- Cada miembro se **autoasigna** tareas estimadas en conjunto por el equipo
*La duración del sprint debe estar definida de antemano.*
> Narración: En la planeación ágil, se realiza una sesión antes de cada sprint, llamada sprint planning. Dada una lista de historias priorizadas, el equipo define las historias a realizar, que forman el sprint backlog, adquiere el compromiso de completarlas en el tiempo del sprint, y establece el objetivo. Cada miembro del equipo se autoasigna las tareas, estimadas previamente en conjunto. Y la duración del sprint debe estar establecida de antemano.

### Quiz: La actividad C tiene holgura 7 y la actividad E, holgura 0. ¿Qué se concluye?
- a) C está en la ruta crítica
- b) E puede retrasarse 7 unidades sin afectar el proyecto
- c) Ambas son críticas
- d) E es crítica; C puede retrasarse 7 unidades sin afectar el fin
**Correcta: d** — Holgura 0 = ruta crítica; holgura 7 = margen de 7 unidades sin retrasar el proyecto.

### Quiz: Una actividad tiene tiempo optimista 4 días, más probable 6 y pesimista 14. ¿Cuál es su tiempo esperado en PERT?
- a) 7 días
- b) 8 días
- c) 6 días
- d) 9 días
**Correcta: a** — te = (4 + 4·6 + 14) / 6 = 42 / 6 = 7 días.

### Quiz: Se quiere un cronograma por fechas que muestre qué tareas pueden hacerse en paralelo y sus dependencias. ¿Qué técnica usa?
- a) Planning Poker
- b) PERT
- c) Diagrama de Gantt
- d) Matriz de responsabilidades
**Correcta: c** — Gantt: cronograma de barras por fechas, con paralelismo y dependencias.

### Caso práctico
**Enunciado:** Un proyecto de inventario tiene 5 actividades: A analizar (2 semanas), B diseñar (3, depende de A), C programar (5, depende de B), D preparar el servidor (4, depende de A) y E pruebas (2, depende de C y D). ==Halle la ruta crítica, las holguras y cómo mostraría el plan.==
**Solución:**
- Rutas: **A-B-C-E** = 2 + 3 + 5 + 2 = **12 semanas** · A-D-E = 2 + 4 + 2 = 8 semanas
- **Ruta crítica: A-B-C-E**; el proyecto dura **12 semanas**
- Holguras: A, B, C y E = **0** · D = **4** semanas (puede atrasarse sin afectar el fin)
- Mostrarlo en un **Gantt**: D en paralelo con B y C, con su holgura al final
- Asignar responsables en la **matriz de responsabilidades**, sin sobreasignar a nadie

### Resumen para el examen
- **Planificar:** definir actividades (EDT) → ordenarlas → asignar recursos y estimar → calcular
- **CPM:** holgura = tardío − temprano · **ruta crítica** = holgura 0 = duración del proyecto
- **PERT:** te = (a + 4m + b) / 6 · probabilístico, con tres estimaciones
- **Gantt:** barras por fechas, paralelismo y dependencias · **matriz de responsabilidades**
- **Ágil:** Sprint Planning → Sprint Backlog, compromiso y autoasignación
> Narración: Para llevar al examen: se planifica definiendo actividades con la EDT, ordenándolas, asignando recursos y calculando la programación. En CPM, la holgura es tardío menos temprano, y la ruta crítica son las actividades con holgura cero: su duración es la del proyecto. PERT calcula el tiempo esperado como a más cuatro m más b, entre seis. Gantt muestra barras por fechas, con paralelismo y dependencias. Y en lo ágil, el sprint planning define el sprint backlog con compromiso y autoasignación. ¡Éxito en tu privado!

## 08 - Gestión de riesgos: análisis, matrices y estrategias de respuesta
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 08 - Gestión de riesgos: análisis, matrices y estrategias de respuesta.json` · Fuente: diapositivas de clase

### Gestión de ==riesgos==: analizar y responder
*Identificación · matrices · estrategias · transferencia · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: gestión de riesgos. Veremos qué es un riesgo, cómo se identifican y se analizan, las matrices de riesgo, las estrategias de respuesta y las formas de transferencia. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un riesgo?
- La **probabilidad** de que ocurra un evento o condición con potencial de perjudicar
- **Riesgo = P(x) × Severidad**: magnitud de los daños ante una situación peligrosa
- **Peligro:** evento o condición que puede perjudicar · **Probabilidad:** posibilidad de que se concrete
- **Registro de riesgos:** documento que acredita que los peligros fueron identificados
*Fiabilidad: probabilidad de que un proyecto se desarrolle de acuerdo con lo planificado.*
> Narración: Un riesgo es la probabilidad de que ocurra un evento o condición con el potencial de perjudicar. Se mide con la fórmula: riesgo es igual a la probabilidad por la severidad, que es la magnitud de los daños frente a una situación peligrosa. El peligro es cualquier evento o condición que pueda perjudicar un proyecto. La probabilidad mide la posibilidad de que se concrete. El registro de riesgos es el documento que acredita que los peligros fueron identificados. Y la fiabilidad es la probabilidad de que un proyecto se desarrolle de acuerdo con lo planificado.

### Categorías y aspectos de los riesgos
**Categorías**
- **Conocidos:** se identifican analizando con cuidado el plan y el proyecto
- **Predecibles:** se deducen del histórico de proyectos anteriores
- **Impredecibles:** difíciles de anticipar
**Aspectos**
- Operacionales
- Financieros
- De seguridad
- De reputación
> Narración: Los riesgos se clasifican en tres categorías. Los conocidos se identifican analizando cuidadosamente el plan del proyecto y el proyecto. Los predecibles se identifican por el histórico de proyectos anteriores. Y los impredecibles son difíciles de anticipar. Además, un único riesgo puede involucrar distintos aspectos: operacionales, financieros, de seguridad, de reputación, y otros.

### Administración de riesgos: un proceso iterativo
**Identificar → Analizar → Priorizar → Responder**
- **Identificar**: ¿qué podría poner en peligro el proyecto?
- **Analizar**: probabilidad, severidad y perfil de riesgo
- **Priorizar**: matriz de impacto / severidad
- **Responder**: estrategia y plan de contingencia
*Se aplica **durante todo el proyecto**: cada vez que haya información de un riesgo se analiza y se prioriza. Queda documentado en el **plan de administración de riesgos**.*
> Narración: La administración de riesgos es un proceso iterativo que se aplica a lo largo de todo el proyecto. Cada vez que se tenga información de un riesgo, se debe analizar y establecer prioridades. Se identifica qué podría poner en peligro el proyecto, se analiza la probabilidad y la severidad, se prioriza con la matriz de impacto y severidad, y se define la respuesta con su plan de contingencia. Todo queda documentado en el plan de administración de riesgos.

### Identificación de riesgos: los métodos más usados
| Método | En qué consiste |
|---|---|
| Histórico de proyectos similares | Se revisan los riesgos que ya ocurrieron en proyectos anteriores |
| Lluvia de ideas y juicio de expertos | El equipo y los expertos proponen los peligros posibles |
| Análisis por fase | Se revisan los riesgos durante la ejecución, fase por fase |

*Nota:* Los riesgos se listan en una **matriz de riesgos** con su probabilidad de ocurrencia.
> Narración: La identificación de riesgos responde a la pregunta: ¿qué podría poner en peligro el proyecto? Los métodos más utilizados son el histórico de proyectos similares, la lluvia de ideas y el juicio de expertos, y el análisis por fase durante la ejecución del proyecto. Los riesgos se van listando en una matriz de riesgos, y se establece su probabilidad de ocurrencia.

### Análisis de riesgos
| Herramienta | Para qué sirve |
|---|---|
| Perfil de riesgo | Muestra, para cada alternativa de decisión, los resultados posibles con sus probabilidades |
| Severidad | Magnitud de las consecuencias: ¿qué tan graves son los posibles daños? |
| Matriz de impacto / severidad | Cruza probabilidad e impacto para priorizar los riesgos |

*Nota:* El perfil de riesgo ayuda a **identificar peligros relevantes, establecer prioridades, fijar políticas, elegir normas de seguridad** y definir la estrategia.
> Narración: El análisis de riesgos ayuda a reconocer la diferencia entre el valor esperado de una alternativa de decisión y el resultado real. El perfil de riesgo muestra, para cada alternativa, los resultados posibles junto con sus probabilidades. La severidad es la magnitud de las consecuencias de una situación de peligro: ¿qué tan graves son los posibles daños? Y la matriz de impacto y severidad cruza la probabilidad con el impacto para priorizar los riesgos.

### Estrategias de respuesta al riesgo
| Estrategia | Qué hace | Ejemplo |
|---|---|---|
| Aceptar | Se asume el riesgo porque es muy pequeño | Un retraso de un día en una tarea sin impacto |
| Transferir | Se busca otro responsable | Contratar un seguro o un proveedor responsable |
| Anular | Reduce la probabilidad de que el riesgo surja | Elegir una tecnología que el equipo ya domina |
| Disminuir | Aminora el impacto si ocurre | Respaldos diarios de la base de datos |

*Nota:* Según la estrategia, se prepara un **plan de contingencia** por si el riesgo ocurre.
> Narración: Las estrategias de respuesta son cuatro. Aceptar el riesgo, si es muy pequeño. Transferirlo, buscando otro responsable. Anularlo, reduciendo la probabilidad de que surja. Y disminuirlo, aminorando su impacto. Por ejemplo, contratar un seguro es transferir, elegir una tecnología que el equipo domina es anular, y hacer respaldos diarios es disminuir. Dependiendo de la estrategia, se debe preparar una contingencia en caso de que el riesgo ocurra.

### Formas de transferir un riesgo
| Forma | Qué implica |
|---|---|
| Cobertura | Reduce la exposición al riesgo a cambio de ceder potencial de ganancia |
| Aseguramiento | Se paga una prima para reducir la pérdida potencial; se mantiene el potencial de ganancia |
| Diversificación | Invertir en un conjunto de inversiones para reducir la exposición al riesgo |
> Narración: Hay tres formas de transferir un riesgo. La cobertura reduce la exposición al riesgo, a cambio de ceder un potencial de ganancia. El aseguramiento implica el pago de una prima para reducir el potencial de pérdida, y a diferencia de la cobertura, se mantiene el potencial de ganancia. Y la diversificación es la inversión en un conjunto de inversiones para reducir la exposición al riesgo.

### Quiz: Un riesgo de falla del servidor tiene probabilidad 0.3 y severidad 8. ¿Cuál es el riesgo según la fórmula de clase?
- a) 8.3
- b) 2.4
- c) 0.38
- d) 24
**Correcta: b** — Riesgo = probabilidad × severidad = 0.3 × 8 = 2.4.

### Quiz: Una empresa paga una prima por un seguro que cubre pérdidas si cae su sitio, y mantiene su potencial de ganancia. ¿Qué forma de transferencia es?
- a) Cobertura
- b) Diversificación
- c) Aceptación
- d) Aseguramiento
**Correcta: d** — Pagar una prima para reducir la pérdida y conservar la ganancia: aseguramiento.

### Quiz: El equipo hará respaldos diarios para que, si el servidor falla, la pérdida de datos sea mínima. ¿Qué estrategia de respuesta es?
- a) Disminuir el impacto
- b) Anular la probabilidad
- c) Aceptar el riesgo
- d) Transferir el riesgo
**Correcta: a** — El respaldo no evita la falla, pero reduce su impacto: disminuir.

### Caso práctico
**Enunciado:** Una empresa desarrolla el sistema de citas de un hospital en 6 meses. El líder puede renunciar, el servidor de pruebas es compartido y a veces falla, y el hospital puede cambiar el alcance. ==Arme una matriz con 3 riesgos (probabilidad, severidad, estrategia) y un plan de contingencia.==
**Solución:**
- **Renuncia del líder:** 0.3 × 8 = **2.4** → **disminuir** (documentar y preparar un suplente)
- **Falla del servidor compartido:** 0.5 × 5 = **2.5** → **anular** (servidor propio) o **transferir** (proveedor en la nube)
- **Cambio de alcance:** 0.6 × 7 = **4.2** → **disminuir** con control de cambios y entregas ágiles
- Prioridad: primero el **cambio de alcance (4.2)**, luego el servidor y el líder
- **Contingencia** del cambio de alcance: reserva de tiempo y presupuesto y renegociar el alcance

### Resumen para el examen
- **Riesgo = probabilidad × severidad** · peligro, registro de riesgos y fiabilidad
- Categorías: **conocidos, predecibles, impredecibles** · aspectos: operacionales, financieros, seguridad, reputación
- Identificar: **histórico, lluvia de ideas/expertos, análisis por fase** → matriz de riesgos
- Estrategias: **aceptar, transferir, anular, disminuir** + plan de contingencia
- Transferir: **cobertura**, **aseguramiento** (prima), **diversificación**
> Narración: Para llevar al examen: el riesgo es la probabilidad por la severidad. Los riesgos pueden ser conocidos, predecibles o impredecibles. Se identifican con el histórico, la lluvia de ideas y el juicio de expertos, y el análisis por fase, y se listan en una matriz. Las estrategias son aceptar, transferir, anular y disminuir, con un plan de contingencia. Y se transfiere con cobertura, aseguramiento o diversificación. ¡Éxito en tu privado!

## 09 - Patrones de diseño GoF: creacionales, estructurales y de comportamiento
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 09 - Patrones de diseño GoF: creacionales, estructurales y de comportamiento.json` · Fuente: diapositivas de clase

### Patrones de ==diseño== GoF
*Creacionales · estructurales · de comportamiento · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: patrones de diseño de la pandilla de los cuatro, conocidos como G o F. Veremos los tres grupos: creacionales, estructurales y de comportamiento, con sus patrones más importantes. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué es un patrón de diseño?
- **Patrón:** un modelo que se toma para reproducir un elemento igual o similar
- **Patrón de diseño:** una estrategia que ofrece una **solución a un problema**, con un esquema estructural
- **Gang of Four** (Gamma, Helm, Johnson, Vlissides, 1994): **23 patrones**
- Tres grupos: **creación**, **estructura** y **comportamiento**
*Se apoyan en los principios de responsabilidad única y abierto/cerrado. Contra frecuente: más clases e interfaces, más complejidad.*
> Narración: Un patrón es un modelo que se toma para reproducir otro elemento igual o similar. Un patrón de diseño es una estrategia que ofrece soluciones a problemas, y se expresa con un esquema estructural para construir un sistema. Los patrones G o F fueron definidos por Gamma, Helm, Johnson y Vlissides en mil novecientos noventa y cuatro. Son veintitrés, en tres grupos según la naturaleza del problema: creación, estructura y comportamiento. Se apoyan en los principios de responsabilidad única y de abierto y cerrado. Y su contra más frecuente es que agregan clases e interfaces, y por tanto, complejidad.

### Patrones creacionales: cómo se crean los objetos
| Patrón | Qué hace |
|---|---|
| Factory Method | Define una interfaz para crear un objeto y deja que las subclases decidan qué instanciar |
| Abstract Factory | Crea familias de objetos relacionados sin especificar sus clases concretas |
| Constructor (Builder) | Separa la construcción de un objeto de su representación |
| Prototipo | Crea un objeto duplicado, un clon de otro |
| Singleton | Asegura que una clase tenga una sola instancia |
> Narración: Los patrones creacionales tratan con los mecanismos de creación de objetos, para crearlos de forma controlada. Factory Method define una interfaz para crear un objeto, y deja que las subclases decidan qué clase instanciar. Abstract Factory crea familias de objetos relacionados, sin especificar sus clases concretas, y garantiza que los productos de una fábrica sean compatibles. El constructor, o builder, separa la construcción de un objeto de su representación. El prototipo crea un objeto duplicado, un clon. Y el singleton asegura que una clase tenga una única instancia.

### Singleton: una sola instancia
**Pros**
- Certeza de que la clase tiene una única instancia
- Un punto de acceso global a ella
- Se inicializa solo la primera vez (inicialización en el primer uso)
**Contras**
- Hay que resolver el problema de **múltiples hilos (threads)**
- Vulnera el principio de **responsabilidad única**: el patrón resuelve dos problemas
*Problema típico: la aplicación necesita una, y solo una, instancia de un objeto con inicialización lenta y acceso global.*
> Narración: El singleton se usa cuando la aplicación necesita una, y solo una, instancia de un objeto, con acceso global y una inicialización lenta. Asegura una única instancia, da un punto de acceso global, y se inicializa solo la primera vez. Pero hay que resolver el problema de los múltiples hilos, y además vulnera el principio de responsabilidad única, porque el patrón resuelve dos problemas.

### Patrones estructurales: cómo se relacionan las entidades
| Patrón | Qué hace |
|---|---|
| Adaptador | Convierte la interfaz de una clase en otra que el cliente espera |
| Puente | Separa la abstracción de un objeto de su implementación |
| Compuesto | Árbol de objetos simples y compuestos tratados de forma uniforme (ej. directorios) |
| Decorador | Añade responsabilidades a los objetos dinámicamente |
| Fachada | Una sola clase que simplifica un subsistema complejo completo |
| Flyweight | Minimiza la memoria compartiendo datos entre objetos similares |
| Proxy | Un objeto sustituto que hace referencia a otro objeto |
> Narración: Los patrones estructurales facilitan el diseño, identificando una forma sencilla de relacionar entidades. El adaptador convierte la interfaz de una clase en otra que el cliente espera. El puente separa la abstracción de su implementación. El compuesto forma un árbol de objetos simples y compuestos, que se tratan de forma uniforme, como los directorios. El decorador añade responsabilidades a los objetos de forma dinámica. La fachada es una sola clase que simplifica un subsistema complejo, aunque puede convertirse en un objeto todopoderoso. Flyweight minimiza el uso de memoria compartiendo datos. Y el proxy es un objeto sustituto que hace referencia a otro.

### Adaptador: sus cuatro componentes
**Cliente → Interfaz de destino → Adaptador → Adaptado**
- **Cliente**: usa la interfaz de destino
- **Interfaz de destino**: las operaciones que el cliente espera
- **Adaptador**: implementa el destino y envuelve al adaptado
- **Adaptado**: clase existente con interfaz incompatible
*Muy útil para integrar **bibliotecas de terceros o código heredado**. Contra: añade nuevas interfaces y clases, y a veces es más simple cambiar la clase de servicio.*
> Narración: El adaptador sirve de puente entre dos clases que no podrían comunicarse por tener interfaces incompatibles. Es muy útil para incorporar bibliotecas de terceros o código heredado. Tiene cuatro componentes: el cliente, que usa la interfaz de destino; la interfaz de destino, con las operaciones que el cliente espera; el adaptado, que es la clase existente con la interfaz incompatible; y el adaptador, que implementa el destino y usa internamente al adaptado. Su contra es que aumenta la complejidad.

### Patrones de comportamiento: comunicación y responsabilidades
| Patrón | Qué hace |
|---|---|
| Cadena de responsabilidad | Pasa una solicitud por una cadena de objetos |
| Comando | Encapsula una solicitud como un objeto y la pasa al invocador |
| Iterador | Recorre una colección secuencialmente sin conocer su estructura |
| Observador | Notifica automáticamente a los dependientes cuando el sujeto cambia |
| Estado | Cambia el comportamiento de un objeto cuando cambia su estado interno |
| Estrategia | Elige un algoritmo de una familia en tiempo de ejecución |

*Nota:* También: **Intérprete**, **Mediador**, **Memento**, **Visitante** y **Método de plantilla**: 11 en total.
> Narración: Los patrones de comportamiento tratan con la comunicación y las responsabilidades entre objetos. Son once. La cadena de responsabilidad pasa una solicitud por una cadena de objetos. El comando encapsula una solicitud como un objeto. El iterador recorre una colección de forma secuencial sin conocer su estructura. El observador notifica automáticamente a los dependientes cuando el sujeto cambia. El estado cambia el comportamiento de un objeto cuando cambia su estado interno. Y la estrategia elige un algoritmo de una familia en tiempo de ejecución. Los otros cinco son intérprete, mediador, memento, visitante y método de plantilla.

### Observador contra Estrategia
**Observador**
- Un sujeto publica sus cambios y los observadores se actualizan solos
- Abierto/cerrado: nuevos suscriptores sin tocar al notificador
- Contra: los suscriptores se notifican en orden aleatorio
**Estrategia**
- El cliente elige un algoritmo de una familia en tiempo de ejecución
- Sustituye la herencia por composición
- Contra: no vale la pena con pocos algoritmos que rara vez cambian
> Narración: En el observador, un objeto sujeto publica los cambios de su estado, y los observadores que dependen de él son notificados automáticamente. Permite agregar suscriptores sin tocar al notificador, pero los suscriptores se notifican en un orden aleatorio. En la estrategia, el cliente elige un algoritmo de una familia, en tiempo de ejecución. Permite sustituir la herencia por composición, pero si hay pocos algoritmos que casi no cambian, complica el programa sin necesidad.

### Quiz: Una app necesita exactamente una instancia del gestor de configuración, accesible desde todo el código. ¿Qué patrón conviene?
- a) Factory Method
- b) Adaptador
- c) Singleton
- d) Observador
**Correcta: c** — Una única instancia con acceso global: Singleton (creacional).

### Quiz: Se debe integrar una biblioteca de pagos de terceros cuya interfaz no coincide con la que espera el sistema, sin modificarla. ¿Qué patrón usa?
- a) Adaptador
- b) Fachada
- c) Estrategia
- d) Prototipo
**Correcta: a** — Adaptador: envuelve la clase incompatible con la interfaz que el cliente espera.

### Quiz: Un sistema de ventas debe calcular descuentos con distintos algoritmos (por temporada, por cliente) y elegirlos en tiempo de ejecución. ¿Qué patrón conviene?
- a) Singleton
- b) Compuesto
- c) Observador
- d) Estrategia
**Correcta: d** — Algoritmos intercambiables en tiempo de ejecución: Estrategia (comportamiento).

### Caso práctico
**Enunciado:** Una tienda en línea necesita: (1) avisar por correo y push a los clientes suscritos cuando un producto vuelve a tener stock, (2) integrar un servicio de envío con API incompatible, (3) elegir el pago por tarjeta, transferencia o billetera según el cliente, (4) una única instancia del registro de logs. ==Asigne el patrón GoF y su categoría a cada necesidad.==
**Solución:**
- (1) **Observador** (comportamiento): los clientes suscritos se notifican solos
- (2) **Adaptador** (estructural): envuelve la API del servicio con la interfaz esperada
- (3) **Estrategia** (comportamiento): se intercambia el algoritmo de pago en tiempo de ejecución
- (4) **Singleton** (creacional): una sola instancia con acceso global; cuidado con los hilos
- Riesgo común: más clases e interfaces = más complejidad; aplicar solo si el problema lo justifica

### Resumen para el examen
- **GoF:** 23 patrones en 3 grupos: **creación**, **estructura**, **comportamiento**
- **Creacionales:** Factory Method, Abstract Factory, Builder, Prototipo, **Singleton**
- **Estructurales:** **Adaptador**, Puente, Compuesto, Decorador, Fachada, Flyweight, Proxy
- **Comportamiento:** Cadena, Comando, Iterador, **Observador**, Estado, **Estrategia**, Visitante…
- Contra común: **más clases e interfaces = más complejidad**
> Narración: Para llevar al examen: son veintitrés patrones en tres grupos. Los creacionales incluyen Factory Method, Abstract Factory, Builder, Prototipo y Singleton. Los estructurales incluyen Adaptador, Puente, Compuesto, Decorador, Fachada, Flyweight y Proxy. Y los de comportamiento incluyen Cadena de responsabilidad, Comando, Iterador, Observador, Estado, Estrategia y Visitante. El contra común es que más clases e interfaces significan más complejidad. ¡Éxito en tu privado!

## 10 - Patrones de arquitectura: capas, tuberías y filtros, cliente-servidor y MVC
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 10 - Patrones de arquitectura: capas, tuberías y filtros, cliente-servidor y MVC.json` · Fuente: diapositivas de clase

### Patrones de ==arquitectura==
*Capas · tuberías y filtros · cliente-servidor · MVC · 3 preguntas y un caso aplicado*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: patrones de arquitectura. Veremos capas, tuberías y filtros, cliente servidor y M V C, además de maestro esclavo y orientada a servicios. Después, tres preguntas tipo examen y un caso aplicado.

### Patrón de arquitectura frente a patrón de diseño
- Un **patrón de arquitectura** organiza la **estructura global** del sistema
- Define **componentes** y la forma en que **se comunican**
- Un patrón de diseño GoF resuelve un problema **local** de clases y objetos
- Elegirlo bien facilita **mantenimiento, escalabilidad y pruebas**
*Los patrones del programa: capas, tuberías y filtros, cliente-servidor, MVC, maestro-esclavo y orientada a servicios.*
> Narración: Un patrón de arquitectura organiza la estructura global del sistema. Define sus componentes y cómo se comunican. En cambio, un patrón de diseño, como los de la pandilla de los cuatro, resuelve un problema local entre clases y objetos. Elegir bien la arquitectura facilita el mantenimiento, la escalabilidad y las pruebas.

### Arquitectura en capas
**Presentación → Negocio → Datos**
- **Presentación**: interfaz con el usuario
- **Negocio**: reglas y lógica del dominio
- **Datos**: acceso y almacenamiento
*Cada capa es un **nivel de abstracción**: se entiende **sin las otras**, minimiza dependencias y estandariza servicios. Contra: separar mal las capas.*
> Narración: En la arquitectura en capas, cada capa es un nivel de abstracción. Una capa solo usa los servicios de la capa inferior. El ejemplo clásico: presentación, negocio y datos. Sus ventajas: cada capa se entiende sin las otras, se minimizan las dependencias y se estandarizan los servicios. El riesgo es separar mal las capas, mezclando responsabilidades.

### Tuberías y filtros
**Datos de entrada → Filtro 1 → Filtro 2 → Salida**
- **Datos de entrada**: fuente
- **Filtro 1**: transforma
- **Filtro 2**: transforma
- **Salida**: resultado final
***Filtros** = componentes que transforman; **tuberías** = conexiones por donde viajan los datos. Ej.: compiladores, pipelines **E T L**, comandos Unix con `|`.*
> Narración: En tuberías y filtros, los datos fluyen y se transforman sucesivamente. Los filtros son los componentes que transforman los datos, y las tuberías son las conexiones por donde viajan. Es fácil detectar errores y dar mantenimiento, porque cada filtro hace una sola cosa. Ejemplos: compiladores, pipelines E T L y los comandos de Unix encadenados con la barra vertical.

### Cliente-servidor
**Cliente → Protocolo → Servidor**
- **Cliente**: solicita un servicio
- **Protocolo**: reglas de comunicación definidas
- **Servidor**: provee el servicio
*Es la base de **Internet**. Evoluciona a arquitecturas de **N capas**.*
> Narración: En cliente servidor hay un protocolo de comunicación definido. El servidor provee los servicios y el cliente los solicita. Es la base de Internet, y evoluciona hacia arquitecturas de N capas.

### MVC: Modelo, Vista, Controlador
| Componente | Responsabilidad |
|---|---|
| Modelo | Datos y reglas del dominio |
| Vista | Lo que interactúa con el usuario |
| Controlador | Recibe la entrada, decide y une modelo y vista: el cerebro |

*Nota:* Separa **interfaz**, **datos** y **lógica de control** para cambiar una sin afectar a las otras.
> Narración: M V C divide la aplicación en tres. El modelo contiene los datos y las reglas del dominio. La vista es lo que interactúa con el usuario. Y el controlador recibe la entrada, decide y une modelo y vista; es el cerebro. Así se puede cambiar la interfaz sin tocar los datos ni la lógica.

### Maestro-esclavo y orientada a servicios
**Maestro-esclavo**
- Los esclavos procesan partes en paralelo
- El maestro **combina** los resultados
- Ej.: réplicas de bases de datos
**Orientada a servicios**
- Servicios reutilizables con interfaz definida
- Se comunican por la red
- Se amplía en Arquitectura de sistemas
> Narración: En maestro esclavo, un maestro reparte el trabajo a varios esclavos y combina los resultados. Un ejemplo son las réplicas de bases de datos. En la arquitectura orientada a servicios, el sistema se compone de servicios independientes y reutilizables, con interfaz definida, que se comunican por la red.

### Quiz: En un compilador los datos pasan por análisis léxico, sintáctico y generación de código, cada etapa transformando la salida de la anterior. ¿Qué patrón es?
- a) Capas
- b) Tuberías y filtros
- c) Cliente-servidor
- d) M V C
**Correcta: b** — Transformaciones sucesivas de un flujo de datos: tuberías y filtros.

### Quiz: En MVC, ¿qué componente recibe la entrada del usuario y une el modelo con la vista?
- a) Vista
- b) Modelo
- c) Servidor
- d) Controlador
**Correcta: d** — El controlador recibe la entrada, decide y une modelo y vista.

### Quiz: Un sistema se divide en presentación, lógica de negocio y acceso a datos, cada nivel usando solo al inferior. ¿Qué patrón es?
- a) Maestro-esclavo
- b) Tuberías y filtros
- c) Capas
- d) Observador
**Correcta: c** — Niveles de abstracción apilados: arquitectura en capas.

### Caso práctico
**Enunciado:** Una universidad construye un portal de matrícula: (1) navegador que pide páginas a un servidor central, (2) separar pantallas, reglas de matrícula y base de datos en tres niveles, (3) pantallas web que no deben alterar los datos directamente, (4) procesar cada noche el reporte de notas con pasos encadenados de limpieza y conversión. ==Asigne el patrón a cada necesidad.==
**Solución:**
- (1) **Cliente-servidor**: el navegador solicita, el servidor provee
- (2) **Capas**: presentación, negocio y datos
- (3) **M V C**: el controlador media entre vista y modelo
- (4) **Tuberías y filtros**: limpieza y conversión encadenadas, como un E T L
- Una arquitectura real **combina** varios patrones

### Resumen para el examen
- **Capas:** niveles de abstracción; presentación, negocio, datos
- **Tuberías y filtros:** filtros transforman, tuberías conectan (E T L, compiladores)
- **Cliente-servidor:** el servidor provee, el cliente solicita; base de Internet
- **M V C:** modelo = datos, vista = usuario, controlador = cerebro
- **Maestro-esclavo** y **orientada a servicios** completan el programa
> Narración: Para llevar al examen. Capas: niveles de abstracción, como presentación, negocio y datos. Tuberías y filtros: los filtros transforman y las tuberías conectan. Cliente servidor: el servidor provee y el cliente solicita. M V C: modelo son los datos, vista es el usuario y controlador es el cerebro. Y maestro esclavo y orientada a servicios completan el programa.

## 11 - Pruebas de software: unitarias, humo, funcionales, regresión, integración y seguridad
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 11 - Pruebas de software: unitarias, humo, funcionales, regresión, integración y seguridad.json` · Fuente: diapositivas de clase

### Pruebas de ==software==
*Unitarias · humo · funcionales · regresión · integración · seguridad*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: pruebas de software. Veremos las pruebas unitarias, de humo, funcionales, de regresión, de integración y de seguridad. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Qué son las pruebas de software?
- Permiten **asegurar la calidad** del software en las distintas etapas
- Certifican que las funcionalidades esperadas por los **stakeholders** funcionan
- Cada tipo de prueba tiene su **momento** y su **forma**
- Orden típico: **unitaria → humo → funcional → regresión → integración**; la de **seguridad** va en todo el ciclo
> Narración: Las pruebas de software permiten asegurar la calidad del software en las distintas etapas, y certificar que las funcionalidades esperadas por los interesados funcionan bien. Cada tipo de prueba tiene su momento y su forma. El orden típico es: unitaria, humo, funcional, regresión e integración. La prueba de seguridad se aplica en todo el ciclo.

### Pruebas unitarias
**Qué son**
- **Primer nivel**: prueban unidades individuales de código
- Las escribe el **equipo de desarrollo**
- **Automatizadas** en el pipeline, antes de instalar en los servidores
- Útiles al hacer **refactor**
**Test-first**
- Al pensar el test se **mejora el diseño** de la funcionalidad
- Los **requerimientos se traducen a pruebas**
- Garantiza el cumplimiento de todos los requerimientos
> Narración: Las pruebas unitarias son el primer nivel: prueban unidades individuales del código. Las escribe el equipo de desarrollo, se automatizan en el pipeline para correr siempre antes de instalar en los servidores, y son muy útiles al hacer refactor. Se busca seguir el principio test first: escribir el test antes de la funcionalidad. Así se mejora el diseño y los requerimientos se traducen a pruebas.

### Pruebas de humo (smoke testing)
1. **Nuevo build** — llega una nueva compilación (build)
2. **Subconjunto clave** — QA ejecuta los casos de las funciones más importantes
3. **Si falla** — se detienen las pruebas y se pide un nuevo build
4. **Si pasa** — se continúa con las pruebas funcionales
*Cubren las funciones principales, **nunca en profundidad**. Exponen problemas de integración de forma temprana. Se automatizan si los builds son frecuentes.*
> Narración: La prueba de humo es una revisión rápida de las funciones clave de una compilación. Si la compilación nueva falla, se detienen las pruebas y se pide un nuevo build. Si pasa, se continúa con las pruebas funcionales. Cubre las funciones principales, pero nunca en profundidad. Si la aplicación está muy dañada, probar a detalle sería una pérdida de tiempo.

### Pruebas de regresión: cuatro enfoques
| Enfoque | Qué hace |
|---|---|
| Volver a probar todo | Se re-ejecutan todos los casos; el más **costoso** |
| Selección | Solo los casos afectados por el cambio de código del módulo |
| Priorización | Primero los de prioridad alta: criticidad, impacto y frecuencia de uso |
| Híbrido | Selección + priorización: solo los seleccionados, por prioridad |

*Nota:* Verifican que un **cambio** (mejora, corrección o nuevo desarrollo) **no rompa** lo que ya funcionaba. Suelen **automatizarse**.
> Narración: La regresión verifica que un cambio de código no afecte la funcionalidad existente. Se re-ejecutan casos previos. Hay cuatro enfoques: volver a probar todo, que es el más costoso; selección, solo los casos afectados por el cambio; priorización, primero los de alta prioridad según criticidad, impacto y frecuencia de uso; e híbrido, que combina selección y priorización. Suelen automatizarse y revisarse cada sprint.

### Pruebas de integración: orden de las pruebas
| Enfoque | Cómo se prueba |
|---|---|
| Arriba a abajo (Top Down) | Primero los módulos de nivel superior, luego los inferiores |
| Abajo a arriba (Bottom Up) | Primero los de nivel inferior; se simulan los superiores |
| Híbrido | Combinación, según las prioridades del sistema |
| Big Bang | Todas o casi todas las unidades se prueban de una sola vez |

*Nota:* Segundo nivel, tras las unitarias. Buscan defectos en **interfaces** e **interacciones** entre componentes. Que las unitarias pasen **no garantiza** que el conjunto funcione.
> Narración: La prueba de integración combina unidades individuales y las prueba como grupo. Es el segundo nivel, después de las unitarias, y busca defectos en las interfaces y en las interacciones entre componentes. Los enfoques son: arriba a abajo, abajo a arriba, híbrido y big bang, donde todo se prueba de una sola vez. Aunque las pruebas unitarias pasen, el sistema puede fallar al integrarse.

### Pruebas de seguridad
- Aseguran la **información** y el **acceso según el rol** del usuario
- **Acceso:** varias cuentas con distintos roles; cada rol ve **solo sus módulos, pantallas y menús**
- **Datos:** cada usuario ve solo sus datos; datos sensibles **cifrados** en la BD y en tránsito
- Se valida también: SQL Injection, cross site scripting, manejo de sesiones y servicios de terceros
*Se definen los estándares de seguridad **al inicio** del proyecto y se prueba en **todo el ciclo**.*
> Narración: Las pruebas de seguridad aseguran la información y el acceso según el rol del usuario. En el acceso se prueban varias cuentas con roles distintos, y cada rol debe ver solo sus propios módulos, pantallas y menús. En la protección de la información, cada usuario ve solo sus datos, y los datos sensibles, como contraseñas y tarjetas, se cifran en la base de datos y en tránsito. También se validan inyección de S Q L, cross site scripting, manejo de sesiones y servicios de terceros.

### Quiz: Tras recibir un nuevo build, QA ejecuta rápido un subconjunto de casos clave; si falla, se detienen las demás pruebas. ¿Qué prueba es?
- a) Regresión
- b) Integración
- c) Humo (smoke)
- d) Unitaria
**Correcta: c** — Revisión rápida de funciones clave que decide si el build es estable: prueba de humo.

### Quiz: Tras corregir un error, se vuelven a ejecutar casos previos para confirmar que no se dañó lo que ya funcionaba. ¿Qué prueba es?
- a) Regresión
- b) Seguridad
- c) Unitaria
- d) Big Bang
**Correcta: a** — Verifica que un cambio no afecte la funcionalidad existente: regresión.

### Quiz: Todas las pruebas unitarias pasaron, pero el sistema falla al combinar los módulos. ¿Qué nivel de prueba detectaría esos defectos de interfaces?
- a) Unitarias
- b) Humo
- c) Seguridad
- d) Integración
**Correcta: d** — Las pruebas de integración exponen defectos en interfaces e interacciones entre componentes.

### Caso práctico
**Enunciado:** Un equipo entrega un build de la app de ventas. (1) Primero verifican en minutos que login y registro de venta funcionen, (2) corrigen un error en descuentos y quieren confirmar que nada más se dañó, priorizando lo más crítico, (3) un vendedor logra ver el menú de administración, (4) el desarrollador valida cada función de cálculo antes de subir el código. ==Identifique el tipo de prueba de cada situación.==
**Solución:**
- (1) **Humo**: subconjunto rápido de funciones clave del build
- (2) **Regresión** con **priorización**: críticos primero
- (3) Falla de **seguridad** (control de acceso por rol): se registra el problema
- (4) **Unitaria**: unidades individuales, automatizada en el pipeline
- Después de las unitarias llega la **integración** entre componentes

### Resumen para el examen
- **Unitaria:** unidad individual, la escribe el desarrollador, test-first
- **Humo:** revisión rápida del build; si falla, se detiene todo
- **Regresión:** un cambio no debe romper lo existente; 4 enfoques
- **Integración:** interfaces entre componentes; top-down, bottom-up, híbrido, big bang
- **Seguridad:** roles, cifrado y acceso; en todo el ciclo
> Narración: Para llevar al examen. Unitaria: una unidad individual, escrita por el desarrollador, con test first. Humo: revisión rápida del build; si falla, se detiene todo. Regresión: un cambio no debe romper lo existente, con cuatro enfoques. Integración: interfaces entre componentes, con arriba a abajo, abajo a arriba, híbrido y big bang. Y seguridad: roles, cifrado y acceso, durante todo el ciclo.

## 12 - Documentación de software y deuda técnica
*Spec:* `specs/Análisis, Diseño y Fabricación de sistemas - 12 - Documentación de software y deuda técnica.json` · Fuente: diapositivas de clase

### Documentación y ==deuda técnica==
*Documentación técnica · manuales de usuario · deuda técnica · 3 preguntas y un caso*
<sub>Repaso privados · Análisis, Diseño y Fabricación de Sistemas</sub>
> Narración: Repaso de análisis, diseño y fabricación de sistemas. Tema: documentación de software y deuda técnica. Veremos los dos tipos de documentación, cómo se elaboran, y qué es la deuda técnica y cómo se paga. Después, tres preguntas tipo examen y un caso aplicado.

### Dos ramas de documentación
**Técnica**
- Especificaciones y **arquitectura**
- Base de datos y diagramas **UML**
- Estructura del proyecto, clases, funciones y variables
**Usuario final**
- **Manuales** de uso
- Referencia o guía paso a paso
- Lenguaje sencillo, sin detalles internos
*Toda documentación debe ser **específica, concisa y relevante**.*
> Narración: Hay dos ramas de documentación. La técnica, dirigida a desarrolladores y a QA, incluye especificaciones, arquitectura, base de datos, diagramas U M L, estructura del proyecto, clases, funciones y variables. La de usuario final son los manuales para quien usa el sistema. Toda documentación debe ser específica, concisa y relevante.

### Documentación técnica: tres decisiones
1. **1. Qué incluir** — arquitectura, BD, UML, estructura del proyecto
2. **2. Qué va en el código** — comentarios y documentación generada: Javadoc, DocFX, PHP Documentor
3. **3. Qué herramienta usar** — Word o Google Docs, Confluence, RoboHelp, LaTeX, Markdown
> Narración: Para la documentación técnica se toman tres decisiones. Primero, qué incluir: arquitectura, base de datos, U M L y estructura del proyecto. Segundo, qué va dentro del código, como comentarios, con herramientas como Javadoc en Java, DocFX en C sharp y PHP Documentor. Y tercero, qué herramienta usar: Word o Google Docs, Confluence, RoboHelp, LaTeX o Markdown.

### Documentación para el usuario final
| Elemento | Qué se define |
|---|---|
| Objetivo | Para qué sirve el documento |
| Usuarios | Quiénes lo usarán y su nivel técnico |
| Formato | Manual de referencia: cada función o botón. Guía de usuario: una tarea paso a paso |
| Presentación | Impreso, PDF o ayuda, en línea |
| Herramienta | Con qué se elabora |
> Narración: Para el usuario final se define el objetivo, los usuarios, el formato, la presentación y la herramienta. En el formato, un manual de referencia describe cada función o botón, mientras que una guía de usuario explica cómo hacer una tarea paso a paso. La presentación puede ser impresa, en P D F o ayuda, o en línea.

### Deuda técnica
- **Trabajo extra futuro** por elegir una solución fácil a corto plazo en vez de la mejor global
- También se llama **deuda de diseño**
- Se paga con **refactorización**
- **Causas:** presión de entrega (time to market), mala revisión de código, poco testing y desconocimiento
*No siempre es mala, pero **debe pagarse**.*
> Narración: La deuda técnica es el trabajo extra futuro por elegir una solución fácil a corto plazo, en lugar de la mejor solución global. También se llama deuda de diseño, y se paga con refactorización. Sus causas son la presión de entrega, o time to market, la mala revisión de código, el poco testing y el desconocimiento. No siempre es mala, pero debe pagarse.

### Si no se paga la deuda
**Consecuencias**
- **Baja calidad** del software
- Más **fallas en producción**
- Más ciclos de **QA**
- Desarrollo **más lento**
**Cómo gestionarla**
- **Visibilizarla**: registrarla
- **Priorizarla** con la matriz valor/esfuerzo
- Usar un **árbol de deuda técnica**
- Pagarla con **refactorización**
> Narración: Si la deuda no se paga, baja la calidad, hay más fallas en producción, más ciclos de QA y el desarrollo se vuelve más lento. Para gestionarla hay que visibilizarla, priorizarla con una matriz de valor contra esfuerzo, usar un árbol de deuda técnica y pagarla con refactorización.

### Quiz: Un manual que describe cada botón y función del sistema, uno por uno, es:
- a) Guía de usuario
- b) Manual de referencia
- c) Documentación técnica
- d) Javadoc
**Correcta: b** — El manual de referencia describe cada función o botón; la guía explica tareas paso a paso.

### Quiz: Por la presión de entregar rápido, un equipo omite pruebas y revisiones, sabiendo que deberá corregirlo después. ¿Qué se genera?
- a) Refactorización
- b) Documentación técnica
- c) Un manual de usuario
- d) Deuda técnica
**Correcta: d** — Elegir la solución fácil hoy a cambio de trabajo extra futuro es deuda técnica.

### Quiz: ¿Qué práctica se usa para pagar la deuda técnica?
- a) Entregar más rápido
- b) Refactorización
- c) Eliminar las pruebas
- d) Quitar la documentación
**Correcta: b** — La deuda técnica se paga con refactorización.

### Caso práctico
**Enunciado:** Un equipo entregó un sistema de farmacia en tiempo récord. Hoy tarda semanas en agregar funciones, hay fallas en producción y nadie entiende el código. (1) ¿Qué problema acumularon? (2) Nombre dos causas probables. (3) ¿Qué documentación técnica faltó? (4) ¿Cómo la priorizarían y pagarían? ==Resuelva.==
**Solución:**
- (1) **Deuda técnica**: soluciones fáciles que cobran intereses después
- (2) Causas: **presión de entrega** y **poco testing o mala revisión de código**
- (3) Faltó **documentación técnica**: arquitectura, BD, UML y comentarios o Javadoc
- (4) **Visibilizarla**, priorizar con **matriz valor/esfuerzo** y pagarla con **refactorización**
- Si no se paga: menor calidad, más fallas y desarrollo lento

### Resumen para el examen
- **Documentación:** técnica (desarrolladores, QA) y de usuario final
- **Técnica:** qué incluir, qué va en el código (Javadoc), qué herramienta
- **Usuario:** manual de referencia (cada función) o guía (paso a paso)
- **Deuda técnica:** trabajo extra futuro por atajos; se paga con refactorización
- Prioriza con **matriz valor/esfuerzo**; si no se paga, baja la calidad
> Narración: Para llevar al examen. La documentación puede ser técnica, para desarrolladores y QA, o de usuario final. La técnica define qué incluir, qué va en el código, como Javadoc, y qué herramienta usar. La de usuario es manual de referencia, con cada función, o guía, paso a paso. La deuda técnica es trabajo extra futuro por tomar atajos, se paga con refactorización y se prioriza con la matriz de valor contra esfuerzo. Si no se paga, baja la calidad.

