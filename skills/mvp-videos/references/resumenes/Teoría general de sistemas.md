<!-- hash: e6e208451b92 -->
# Teoría general de sistemas — resumen

Los videos 01 a 11 se basan en las diapositivas de clase; el 12 y el 13, en el programa y conocimiento general.

## 01 - Paradigmas: enfoque reduccionista vs enfoque de sistemas

**Conceptos clave**
- Paradigma: modelo o patrón que sirve de ejemplo para resolver problemas (Kuhn). El paradigma de sistemas lo introdujo Bertalanffy hacia 1930 y se aceptó desde 1945.
- Modela objetos que tienen fines, en un entorno delimitado, y que evolucionan sin perder su identidad (Le Moigne). Al modelar se consideran tres aspectos: funcional, orgánico y genético.
- El enfoque reduccionista analiza las partes por separado y luego las superpone. El enfoque de sistemas considera la totalidad, el medio, los componentes y sus interacciones.
- Objetivos de la TGS: con poca ambición, encontrar isomorfismos entre disciplinas; con mucha, construir un «sistema de sistemas» con función de gestalt (el todo es distinto de la suma de sus partes).
- Los 9 niveles de complejidad de Boulding:
  1. Estático (átomo)
  2. Dinámico simple (sistema solar)
  3. Cibernético (termostato)
  4. Abierto (célula)
  5. Genético-social (plantas)
  6. Animal
  7. Hombre
  8. Estructuras sociales (empresa)
  9. Trascendente

**Reglas aplicables a un producto de software**
- Analiza los problemas del producto considerando las interacciones entre sus módulos y con el entorno (usuarios, terceros), no solo cada módulo por separado.

**Artefactos sugeridos**
- Diagrama de contexto: el sistema con sus partes, sus interacciones y su medio.
- Tabla con los niveles de complejidad.

## 02 - Áreas de aplicación de la TGS, sinergia, conglomerado y recursividad

**Conceptos clave**
- Áreas de aplicación:
  - Cibernética (Wiener): comunicación y control, retroalimentación, homeostasis.
  - Teoría de la información: su fórmula es la de la entropía con el signo cambiado.
  - Teoría de juegos (von Neumann y Morgenstern).
  - Teoría de la decisión: estadística y probabilidades.
  - Análisis factorial: reducir un problema multivariable a pocas dimensiones independientes.
  - Ingeniería de sistemas: sistemas hombre-máquina.
  - Investigación de operaciones: modelos matemáticos y algoritmos para optimizar decisiones.
- Sinergia: el todo es distinto de la suma de sus partes, porque surge de las interacciones (Fuller; postulado aristotélico).
- Conglomerado: un conjunto sin sinergia, donde el todo es igual a la suma de las partes. Lo que lo separa de un sistema es la ausencia de relaciones entre las partes.
- Para Drucker, la empresa es una totalidad con sinergia.
- Recursividad: un sistema se compone de subsistemas, que a su vez se componen de sub-subsistemas. Es la jerarquización de los sistemas.

**Reglas aplicables a un producto de software**
- Descompón el producto de forma recursiva: sistema → subsistemas o módulos → componentes, cada uno como una totalidad con su propia responsabilidad.
- Para elegir entre alternativas con incertidumbre, usa datos y probabilidades (teoría de la decisión). Para asignar recursos, usa modelos de optimización (investigación de operaciones).

**Artefactos sugeridos**
- Árbol de descomposición recursiva del sistema.
- Tabla que relacione cada problema con su área de aplicación.

## 03 - Conceptos básicos de sistemas: entidad, atributo, relación, frontera, ambiente, entropía y tipos

**Conceptos clave**
- Sistema según Puleo: entidades con atributos, relacionadas entre sí, situadas en un ambiente y orientadas a un objetivo. Funciones: entrada, proceso y salida.
- Entidad: concreta (medible) o abstracta. Atributo: una propiedad. Relación: interna o externa, recíproca o unidireccional.
- Subsistema: elementos con funciones especializadas. Frontera: lo que separa al sistema de su entorno y define qué le pertenece. Ambiente: las condiciones que influyen en el sistema. Modelo: una simplificación de tipo input-output. Estructura: las interrelaciones estables entre los elementos.
- Entropía: desorden o incertidumbre. La información es la principal corriente negentrópica. Circularidad: autocausación (A → B → C → A).
- Propiedades:
  - Complejidad.
  - Variedad (número de elementos) y variabilidad (máximo de relaciones posibles, n!).
  - Equifinalidad: el mismo estado final desde condiciones iniciales distintas.
  - Multifinalidad: estados finales distintos desde condiciones iniciales similares.
  - Homeostasis.
  - Teleología.
  - Viabilidad.
- Tipos de sistema: abierto (intercambia con el ambiente) o cerrado; cibernético (se autorregula) o trivial (responde de forma predecible).
- Retroalimentación: la negativa regula y produce homeostasis; la positiva refuerza la variación y produce morfogénesis.
- Caja negra: no se conoce el proceso. Caja blanca: sí se conoce.

**Reglas aplicables a un producto de software**
- Define de forma explícita la frontera del sistema: qué le pertenece y qué es ambiente (actores y sistemas externos).
- Describe cada entidad del dominio con sus atributos y relaciones.
- Toda función del sistema tiene definidas sus entradas, su proceso y sus salidas.

**Artefactos sugeridos**
- Diagrama de frontera y ambiente (contexto).
- Tabla de entidades, atributos y relaciones.
- Diagrama entrada-proceso-salida.

## 04 - Objetivos del sistema y administración de sistemas

**Conceptos clave**
- Los objetivos permiten medir la actuación del sistema y se definen desde el inicio.
- Hay objetivos estratégicos (declaraciones de principios que dan cohesión) y operativos o tácticos (tareas realizables y medibles).
- SMART según Drucker: específico, medible (p. ej. +10 % de ventas), alcanzable y acordado, realista con los recursos disponibles, y con plazo.
- Método de Churchman para fijar objetivos: (1) plantea objetivos candidatos según las corrientes de salida; (2) aplica la prueba del sacrificio: ¿se sacrifican otros objetivos para cumplir este?; (3) si es así, el candidato es un objetivo real. El error común es quedarse en lo obvio.
- Administración de sistemas: planificar, organizar, integrar, dirigir y controlar los recursos. En el nivel macro se controla el sistema; en el micro, cada subsistema.
- Autoaprendizaje: el sistema cambia cómo realiza una tarea. Autoorganización: cambia su estructura.
- Legalización: grado de interacción con el entorno. El ejemplo es un software poco amigable que el ingeniero se niega a modificar y que nadie usa.
- Ejemplo de objetivo SMART: «responder los tickets en menos de 4 horas en el 90 % de los casos durante el próximo trimestre».

**Reglas aplicables a un producto de software**
- Todo objetivo del producto se formula en forma SMART, con una métrica, una meta numérica y un plazo. Quedan prohibidos objetivos como «mejorar el servicio».
- Separa los objetivos estratégicos (propósito) de los operativos (metas medibles por iteración).
- Para confirmar que un objetivo candidato es real, aplica la prueba del sacrificio: identifica qué otro objetivo se resigna por él.
- El producto se adapta según la retroalimentación de los usuarios (legalización). No hay requisito «cerrado» que impida ajustar la usabilidad.

**Artefactos sugeridos**
- Tabla de objetivos con su tipo (estratégico u operativo), métrica, meta y plazo.
- Matriz de objetivos candidatos con el resultado de la prueba del sacrificio.

## 05 - Control de sistemas: niveles, eficacia-eficiencia-efectividad y subsistemas de control

**Conceptos clave**
- Control: medir el desempeño, compararlo con los objetivos y corregir los desvíos, en los tres niveles. Incluye control de gestión interno y auditorías externas.
- Niveles: estratégico (largo plazo), táctico (coordina un área) y operativo (tareas rutinarias).
- Según Drucker: eficacia = hacer las cosas correctas (el «qué», objetivos generales); eficiencia = hacerlas bien (el «cómo», recursos frente a resultados); efectividad = las dos a la vez (objetivos específicos).
- Subsistemas de control: sensibilidad (mide y compara con un patrón) → canal de retroalimentación (lleva la información correctiva) → motores (planifican y ejecutan la corrección) → recursos de energía. En un termostato: el termómetro, el aire, el enfriamiento y la electricidad.

**Reglas aplicables a un producto de software**
- Cada objetivo operativo tiene un mecanismo de control: una métrica medida, un umbral de comparación y una acción correctiva definida.
- Mide la eficacia (si se cumple la funcionalidad pedida) y la eficiencia (costo o recursos por resultado) por separado.
- Implementa el circuito de control: telemetría (sensibilidad) → alertas o reportes (canal) → responsable o automatismo que corrige (motor).

**Artefactos sugeridos**
- Tablero de calidad con los 4 subsistemas asignados.
- Tabla de eficacia, eficiencia y efectividad con sus indicadores.

## 06 - Dinámica de sistemas: diagramas sinérgicos, retroalimentación y diagramas de Forrester (Vensim)

**Conceptos clave**
- Dinámica de sistemas: modelos y simulación del comportamiento en el tiempo, con influencias endógenas y exógenas.
- Diagrama sinérgico (de influencias): una flecha H → C indica que la salida de H es entrada de C. Una relación + va en el mismo sentido; una relación − va en sentido contrario.
- Una estructura simple no tiene caminos cerrados; una compleja tiene bucles.
- Un ciclo positivo refuerza la variación y tiene un número par de relaciones negativas. Un ciclo negativo la contrarresta y tiene un número impar.
- Diagrama de Forrester: traduce el diagrama causal a ecuaciones y simulación. Tiene niveles (acumulan, p. ej. la población), flujos (cambian los niveles: nacimientos, muertes, ventas) y auxiliares (tasas y constantes). Se usa Vensim.
- Ejemplo de los pollos: nivel inicial de 240; entre 2 y 50 nacimientos al mes; entre 1 y 5 muertes; se vende entre el 0 y el 10 %.

**Reglas aplicables a un producto de software**
- Para cada bucle de crecimiento o de saturación del producto, identifica si es positivo o negativo contando las relaciones negativas.
- Para proyectar métricas acumulativas (usuarios, inventario, deuda), modela niveles y flujos con tasas explícitas.

**Artefactos sugeridos**
- Diagrama causal con su polaridad.
- Diagrama de Forrester.
- Simulación en Vensim.

## 07 - Sistemas organizacionales, tipos de sistemas de información y rol del analista

**Conceptos clave**
- La organización es un sistema sociotécnico abierto (Velásquez). El analista indaga los canales informales, las interdependencias, las personas clave y los enlaces críticos de comunicación.
- Tipos de sistemas de información:
  - TPS: transacciones rutinarias de gran volumen; aporta velocidad y exactitud.
  - KWS: crea e integra conocimiento.
  - OAS: productividad de los trabajadores de datos (documentos, groupware, proyectos).
  - DSS: decisiones no estructuradas con reportes flexibles; apoya la decisión, no la reemplaza.
  - MIS: reportes periódicos de formato fijo, a partir de los datos del TPS.
  - ESS: para la alta gerencia, con tendencias estratégicas; se desarrolla internamente y por incrementos.

**Reglas aplicables a un producto de software**
- Clasifica cada módulo del producto por tipo de SI (TPS, MIS, DSS, ESS…) y ajusta su diseño a ese tipo: un TPS prioriza la exactitud y el volumen; un MIS, reportes con formato fijo; un DSS, consultas flexibles definidas por el usuario.
- Los módulos de decisión (DSS) recomiendan y dejan la decisión final al humano.
- Antes de diseñar, levanta los canales de información, las interdependencias y las personas clave.

**Artefactos sugeridos**
- Tabla de necesidades frente a tipo de SI (p. ej. depósitos → TPS, reporte mensual → MIS, ubicación de sucursales → DSS, tendencias a 5 años → ESS).
- Mapa de los flujos de información de la organización.

## 08 - El producto y el proceso de software: actividades marco y modelos prescriptivos

**Conceptos clave**
- El software es a la vez producto y vehículo. Según Pressman, está formado por programas, documentos y datos.
- El software se desarrolla, no se fabrica. No se desgasta, pero se deteriora con los cambios. Tiende hacia los componentes reutilizables.
- Los 7 dominios: sistemas, aplicación, ingeniería y ciencias, incrustado, línea de productos, web e IA.
- El proceso se organiza en actividad → acción → tarea (p. ej. una prueba unitaria). Es adaptable, no rígido.
- Las 5 actividades estructurales: comunicación, planeación, modelado, construcción (código y pruebas) y despliegue (entrega y retroalimentación).
- Actividades sombrilla: seguimiento y control, riesgos, aseguramiento de la calidad, revisiones técnicas, medición, configuración, reutilización y productos de trabajo.
- Flujos: lineal, iterativo, evolutivo y paralelo.
- Modelos:
  - Cascada: para requerimientos claros; el cliente ve el producto al final. Su variante en V enlaza la calidad con cada etapa.
  - Incremental: entrega incrementos que ya funcionan.
  - Evolutivo: para requerimientos que cambian.

**Reglas aplicables a un producto de software**
- Si los requerimientos no son claros o el cliente quiere ver algo pronto, usa un modelo incremental o evolutivo, no la cascada.
- Cada incremento entregado debe funcionar.
- Toda modificación pasa por pruebas, porque el software se deteriora con los cambios.
- Mantén activas a lo largo de todo el proyecto las actividades sombrilla: gestión de riesgos, aseguramiento de la calidad, gestión de la configuración (control de versiones) y medición.

**Artefactos sugeridos**
- Plan del proyecto con tareas, riesgos, recursos y calendario.
- Diagrama del flujo de proceso elegido.
- Registro de riesgos.

## 09 - Modelos de proceso especializados y Proceso Unificado

**Conceptos clave**
- Prototipos: diseño rápido de lo visible para refinar los requerimientos. El riesgo es que el prototipo acabe siendo el producto, con baja calidad.
- Espiral (Boehm): combina la iteración con la sistematicidad de la cascada, reduce el riesgo en cada ciclo y usa puntos de anclaje para asegurar el compromiso.
- Modelos especializados: basado en componentes (reutiliza piezas prefabricadas); métodos formales (especificación matemática, software casi sin defectos, caro); orientado a aspectos (preocupaciones transversales como seguridad, tolerancia a fallas o concurrencia).
- Proceso Unificado (Jacobson, Booch, Rumbaugh): guiado por casos de uso, centrado en la arquitectura, iterativo e incremental.
- Fases del Proceso Unificado:
  - Concepción: casos de uso preliminares, arquitectura tentativa, riesgos.
  - Elaboración: 5 vistas de la arquitectura y su línea base.
  - Construcción: código, pruebas unitarias, integración y aceptación.
  - Transición: pruebas de los usuarios y manuales.
  - Producción: monitoreo y soporte.

**Reglas aplicables a un producto de software**
- Desecha o rehace los prototipos con estándares de calidad antes de llevarlos a producción.
- Trata la seguridad y el registro (logging) como aspectos transversales implementados en un único punto, no repetidos en cada módulo.
- Reutiliza componentes probados (p. ej. la autenticación) en lugar de construirlos desde cero.
- Establece la línea base de la arquitectura antes de construir.
- Cada iteración incluye pruebas unitarias, de integración y de aceptación.

**Artefactos sugeridos**
- Casos de uso preliminares.
- Documento de arquitectura en 5 vistas, con su línea base.
- Plan de iteraciones por fase del Proceso Unificado.

## 10 - Ingeniería de requerimientos: tareas, participantes y despliegue de la función de calidad

**Conceptos clave**
- Un requerimiento es una característica que debe tener el sistema. El análisis busca comprender la situación, porque resolver el problema equivocado no satisface a nadie.
- Las 7 tareas: concepción (alcance), indagación, elaboración, negociación (prioridades y conflictos), especificación, validación (revisión técnica) y administración de cambios. Algunas ocurren en paralelo.
- Problemas de la indagación (Christel y Kang): alcance, entendimiento y volatilidad.
- Participante: quien se beneficia directa o indirectamente del sistema (Sommerville y Sawyer). Cada uno tiene su punto de vista. Los conflictos se documentan y los decide quien dirige el proyecto.
- El DFC traduce las necesidades en requerimientos técnicos y distingue tres tipos:
  - Normales: explícitos; si están, el cliente queda satisfecho.
  - Esperados: implícitos, como fácil de usar, confiable o fácil de instalar; su ausencia genera mucha insatisfacción.
  - Emocionantes: superan las expectativas.

**Reglas aplicables a un producto de software**
- Clasifica cada requerimiento como normal, esperado o emocionante. Haz explícitos los esperados (p. ej. «no se cae en hora pico», «es fácil de usar») como requerimientos verificables.
- Cuando el alcance supere el presupuesto, prioriza mediante negociación con los participantes y documenta la decisión.
- Valida la especificación con una revisión técnica en la que participen ingenieros, clientes y usuarios.
- Registra y controla los cambios de requerimientos durante todo el proyecto.

**Artefactos sugeridos**
- Lista de participantes con su punto de vista.
- Tabla de requerimientos clasificados según el DFC y con prioridad.
- Especificación revisada.
- Registro de cambios.

## 11 - Modelado de requerimientos: escenarios, datos, clases, flujo y comportamiento

**Conceptos clave**
- El modelado es el primer bosquejo técnico y se ocupa del qué, no del cómo. Tiene tres objetivos: describir la necesidad, servir de base para el diseño y producir requerimientos validables. Debe ser correcto, completo y consistente.
- Los 5 modelos: escenarios (casos de uso con actores), datos (DER), clases (atributos, operaciones, CRC, UML), flujo (DFD) y comportamiento (estados ante eventos).
- Objeto de datos: solo datos, representados como tabla con un identificador como llave (p. ej. el ISBN). Sus atributos nombran o describen la instancia, o hacen referencia a otra tabla.
- Enfoques: estructurado (datos y procesos por separado) y orientado a objetos. El análisis de dominio busca patrones reutilizables.
- Reglas de Arlow y Neustadt: abstracción alta; cada elemento debe aportar entendimiento; dejar la infraestructura y lo no funcional para el diseño; minimizar el acoplamiento; mantenerlo simple.

**Reglas aplicables a un producto de software**
- Toda entidad del modelo de datos tiene un identificador único que actúa como llave, y sus referencias a otras entidades se expresan como atributos de relación.
- Cada caso de uso principal tiene actores y escenarios definidos antes de diseñar.
- Toda entidad con ciclo de vida (p. ej. disponible → prestado) tiene un diagrama de estados con los eventos que provocan cada transición.
- No elijas motor ni infraestructura durante el modelado: esa decisión se toma en el diseño.

**Artefactos sugeridos**
- Diagrama de casos de uso.
- DER.
- Diagrama de clases o tarjetas CRC.
- DFD.
- Diagrama de estados.

## 12 - Conceptos de diseño: arquitectura, componentes e interfaz de usuario
(fuente: conocimiento general)

**Conceptos clave**
- El diseño traduce los requerimientos en una representación que se puede evaluar antes de programar, pasando del qué al cómo. Abarca datos, arquitectura, interfaz y componentes, y avanza de lo general a lo detallado.
- Conceptos: abstracción, modularidad, ocultamiento de información, independencia funcional (alta cohesión y bajo acoplamiento), refinamiento y refactorización (mejorar el diseño sin cambiar su comportamiento).
- Arquitectura: la estructura global, con estilos como capas, MVC o cliente-servidor, y la forma en que se cumplen los atributos de calidad. Componentes: interfaces, estructuras de datos y algoritmos de cada módulo, pensados para reutilizarse.
- Reglas de oro de Mandel para la interfaz: dar el control al usuario (interrumpir y deshacer), reducir su carga de memoria (opciones visibles, valores por defecto) y ser consistente. Prueba con prototipos.

**Reglas aplicables a un producto de software**
- Cada módulo o clase tiene una sola responsabilidad. Quedan prohibidas las clases «Gestor» que agendan, cobran y notifican a la vez; sepáralas en módulos.
- Separa presentación, lógica de negocio y datos (capas o MVC).
- Los módulos exponen una interfaz y ocultan sus detalles internos.
- Las acciones del usuario se pueden deshacer o interrumpir donde corresponda.
- Las opciones están visibles y tienen valores por defecto.
- Botones, colores y patrones son consistentes en todas las pantallas.
- Refactoriza solo con pruebas que confirmen que el comportamiento no cambia.

**Artefactos sugeridos**
- Diagrama de arquitectura en capas o MVC.
- Especificación de las interfaces de los componentes.
- Prototipo de la interfaz y prueba con usuarios.

## 13 - Administración de proyectos de software: las 4 P y métricas de proceso y proyecto
(fuente: conocimiento general)

**Conceptos clave**
- Las 4 P: personal (el factor más importante), producto (alcance y objetivos), proceso (actividades y modelo) y proyecto (tiempo, costo y riesgos).
- Administrar es planear el alcance, el calendario y los recursos; monitorear contra el plan; corregir; y gestionar los riesgos y los cambios.
- Medida (un valor puntual, p. ej. 120 errores), métrica (el grado cuantitativo de un atributo) e indicador (una visión del proceso, proyecto o producto).
- Las métricas de proceso son estratégicas, se toman de muchos proyectos y sirven para mejorar el proceso (errores antes de la entrega, defectos entregados). Las de proyecto son tácticas: esfuerzo, costo, avance y calidad.
- LOC mide el tamaño y depende del lenguaje. Los puntos de función miden la funcionalidad y no dependen del lenguaje.
- Un error se encuentra antes de entregar; un defecto, después.
- `DRE = E / (E + D)`, y cuanto más cerca de 1, mejor (p. ej. 180 / (180 + 20) = 0,90).

**Reglas aplicables a un producto de software**
- Registra por separado los errores que se encuentran antes de entregar y los defectos reportados en producción, y calcula la DRE en cada versión con una meta (p. ej. ≥ 0,90).
- Estima el tamaño y el esfuerzo con puntos de función cuando se requiera independencia del lenguaje.
- Haz un seguimiento semanal del avance frente al plan (métrica de proyecto) y aplica correctivos.

**Artefactos sugeridos**
- Cálculo de la DRE.
- Tablero de métricas de proyecto (avance, esfuerzo, costo).
- Plan con alcance, calendario, recursos y riesgos.

## Aplicación al MVP
1. Formula los objetivos del MVP en forma SMART, con una métrica, una meta numérica y un plazo (p. ej. «el 90 % de los tickets en menos de 4 h este trimestre»). Rechaza objetivos vagos. (04)
2. Desarrolla en incrementos que funcionen (incremental, evolutivo o Proceso Unificado), no en cascada, mientras los requerimientos sean volátiles. (08, 09)
3. Clasifica los requerimientos según el DFC y convierte los esperados (disponibilidad en hora pico, usabilidad, instalación) en criterios verificables. Prioriza por negociación y valida con una revisión técnica. (10)
4. Modela antes de diseñar: casos de uso, un DER con un identificador por entidad, y un diagrama de estados para cada entidad con ciclo de vida. (11)
5. Usa una arquitectura en capas o MVC con módulos de alta cohesión y bajo acoplamiento. Trata la seguridad y el logging como aspectos transversales, y reutiliza componentes probados como la autenticación. (09, 12)
6. Aplica en la interfaz las tres reglas de Mandel: control y deshacer, poca carga de memoria y consistencia visual. Pruébala con prototipos, que se rehacen con calidad antes de pasar a producción. (09, 12)
7. Implementa un circuito de control para cada objetivo: métrica (sensibilidad) → alerta o reporte (canal) → corrección (motor). Mide la eficacia y la eficiencia por separado. (05)
8. Mide la calidad con la DRE = E / (E + D) en cada versión, con una meta de al menos 0,90, y haz un seguimiento semanal del avance. (13)
9. Define la frontera del sistema y su ambiente (actores y sistemas externos) en un diagrama de contexto, y clasifica cada módulo por tipo de SI (TPS, MIS, DSS) para orientar su diseño. (03, 07)
