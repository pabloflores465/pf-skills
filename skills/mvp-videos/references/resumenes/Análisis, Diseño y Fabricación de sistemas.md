<!-- hash: 0605a9be9bd3 -->
# Análisis, Diseño y Fabricación de sistemas (resumen)

## 01 - Sistemas, ciclo de vida del software y conceptos de proyecto
**Conceptos clave**
- Sistema informático = hardware + software + personas; lo que el cliente explicó casi nunca es lo que necesitaba.
- ISO/IEC 12207, 6 procesos: análisis (requerimientos, factibilidad, riesgos, calidad) → diseño (arquitectura, diagramas) → implementación → integración → pruebas → entrega (aceptación del cliente).
- Tradicional/waterfall: secuencial, cliente ve el final, cambiar es costoso; ágil: iterativo e incremental, entregas cortas, cliente participa.
- Proyecto (PMBOK, ICB/IPMA, PRINCE2): temporal con resultado único.
- Matriz poder/interés: alto/alto gestionar de cerca; alto poder/bajo interés mantener satisfecho; bajo poder/alto interés mantener informado; bajo/bajo monitorear.
- Retrospective: qué funcionó, qué mejorar, qué se aprendió, impedimentos.

**Reglas aplicables al producto**
- Recolectar requerimientos con todos los interesados antes de construir; no programar a partir de una sola frase vaga.
- Registrar a los interesados y clasificarlos en la matriz poder/interés.
- Documentar cada requerimiento con interesado, descripción, categoría, prioridad y criterio de aceptación.
- Entregar en iteraciones cortas que el cliente valide antes del final.
- Cerrar cada iteración con una retrospective que produzca acciones de mejora.
- Exigir aceptación del cliente antes de la entrega a producción.

**Artefactos sugeridos**
- Matriz poder/interés de interesados.
- Tabla de procesos del ciclo con sus outputs.
- Acta de retrospective.

## 02 - Recolección y priorización de requerimientos (técnicas, MoSCoW, QFT)
**Conceptos clave**
- Requerimiento (SWEBOK): propiedad que debe exhibir el software; funcional vs no funcional.
- Buen requerimiento: claro, necesario, completo, verificable, consistente, priorizado, modificable, factible, correcto.
- Técnicas: entrevistas, encuestas (usuarios remotos, estadísticas rápidas), sesiones facilitadas/JAD, prototipos (requerimientos confusos), observación.
- Mínimo por requerimiento: interesado, descripción, categoría, prioridad, criterios de aceptación (ej. autenticación REST: cada usuario tiene password; sin autenticar no accede a nada; autenticado solo pedidos y catálogo).
- Factores de priorización: valor, costo, riesgo, aprendizaje, dependencias.
- MoSCoW: Must, Should (alternativa temporal), Could, Would/Won't.
- QFT (6 pasos): foco → producir (sin juzgar) → mejorar (abiertas/cerradas) → priorizar → próximos pasos → reflexión.

**Reglas aplicables al producto**
- Clasificar cada requerimiento con MoSCoW y entregar primero los Must.
- Escribir criterios de aceptación verificables por requerimiento.
- Denegar todo acceso a usuarios no autenticados y limitar a los autenticados a las acciones de su rol.
- Priorizar primero las preguntas que cambian el diseño o el alcance (web o móvil, integraciones bancarias, acceso de usuarios).
- Usar prototipos cuando los requerimientos sean confusos.

**Artefactos sugeridos**
- Tabla de requerimientos (interesado, descripción, categoría, prioridad, criterios).
- Lista MoSCoW.
- Lista de preguntas QFT priorizadas.

## 03 - Clasificación y documentación de requerimientos + mapas mentales
**Conceptos clave**
- De usuario (lenguaje natural, cualquiera los entiende) vs de sistema (detallados, base del diseño, pueden ir al contrato).
- Funcionales (qué hace e incluso qué NO debe hacer) vs no funcionales (fiabilidad, tiempo de respuesta, almacenamiento; pueden ser más críticos; conflictos frecuentes).
- No funcionales: del producto (usabilidad, eficiencia, rendimiento, espacio, fiabilidad, portabilidad), organizacionales (estándares, metodología, entrega), externos (interoperabilidad, legales, privacidad, seguridad, éticos).
- Verificable: «fácil de usar» → tras 2 h de entrenamiento se usan todas las funciones y los errores bajan a la mitad.
- De dominio: por privacidad no guardar números de tarjeta.
- Documento de requisitos: QUÉ, no CÓMO; estructura IEEE (introducción, índice, descripción general, requisitos específicos, apéndices).
- Mapa mental: idea central → ideas secundarias → subtemas (XMind, MindMeister, Lucidchart, OmniGraffle).

**Reglas aplicables al producto**
- Expresar cada no funcional con una métrica medible (ej. «con 50 usuarios simultáneos, cada búsqueda responde en < 2 s»; «< 2 s con 500 usuarios concurrentes»).
- No almacenar números de tarjeta de crédito.
- Mantener el documento de requisitos libre de decisiones de diseño (sin diagrama de clases ni motor de BD).
- Clasificar cada no funcional como del producto, organizacional o externo.

**Artefactos sugeridos**
- Documento de requisitos con estructura IEEE.
- Tabla de clasificación de requerimientos.
- Mapa mental del proyecto.

## 04 - Metodologías: Waterfall, Scrum, XP y otras (APF, PRINCE2, PRISM)
**Conceptos clave**
- Tradicional: secuencial, PMI/PMBOK. Manifiesto Ágil: individuos > procesos, software funcionando > documentación extensiva, colaboración > contrato, respuesta al cambio > plan.
- Scrum: Product Owner, Scrum Master, Developers; Product Backlog, Sprint Backlog, incremento, Definition of Done, historias; sprint 1–4 semanas; Planning, Daily (≤ 15 min), Refinement, Review, Retrospective.
- XP (Kent Beck, iteraciones 1–3 semanas): historias con story points (dividir si > 3 semanas), velocidad, KIS, tarjetas CRC, spikes, refactorización, pruebas unitarias antes del código, pair programming, integración continua, regresión diaria automatizada, pruebas de aceptación desde historias.
- APF (alcance cambiante), PRINCE2 (ambiente controlado, caso de negocio, junta), PRISM (sostenibilidad).

**Reglas aplicables al producto**
- Definir una Definition of Done: una historia termina solo si está probada y aprobada por el Product Owner.
- Usar sprints de duración fija (ej. 2 semanas) con Planning, Daily ≤ 15 min, Review y Retrospective.
- Dividir toda historia estimada en más de 3 semanas.
- Escribir pruebas unitarias antes del código e integrar de forma continua.
- Ejecutar la regresión de forma diaria y automatizada.
- Derivar pruebas de aceptación de cada historia de usuario.

**Artefactos sugeridos**
- Product Backlog y Sprint Backlog.
- Definition of Done.
- Tarjetas CRC.

## 05 - Diagramas UML: casos de uso, clases, objetos, estados, componentes, implementación, secuencia y colaboración
**Conceptos clave**
- Casos de uso: actores, casos con frase verbal; documentar nombre, descripción, requisitos, restricciones, pre y postcondiciones.
- Clases: nombre, atributos, métodos; interfaz con al menos una implementación; multiplicidad 1, 0..1, *, 0..*, 1..*.
- Relaciones: asociación bi/unidireccional, agregación (rombo vacío, la parte sobrevive), composición (rombo lleno, la parte depende del todo), herencia, tripartita.
- Estados: Created → Shipping (request shipment) → Delivered (confirm arrival) → Closed; Created → Cancelled (cancel order); transición disparador [guarda] / efecto.
- Componentes (interfaces requeridas, puertos) e implementación (nodos físicos, qué componentes corren en cada nodo).
- Secuencia: síncrono (espera retorno), asíncrono, retorno, reflexivo, perdido/encontrado; colaboración = mismos mensajes como enlaces.

**Reglas aplicables al producto**
- Modelar como composición (borrado en cascada de las partes) las entidades cuya vida depende del todo (ej. Pedido → LíneaDePedido) y como agregación las que sobreviven.
- Declarar la multiplicidad de cada relación (ej. Persona 1 — 0..* Carro; Paciente 1 — 0..* Cita).
- Modelar los estados de las entidades con ciclo de vida y permitir solo las transiciones definidas (ej. cancelar solo desde Created).
- Documentar cada caso de uso con pre y postcondiciones y restricciones.
- Especificar qué componentes se despliegan en cada nodo.

**Artefactos sugeridos**
- Diagramas de casos de uso, clases, estados, secuencia e implementación.

## 06 - Estimación de software: métodos tradicionales y ágiles (tallas de camiseta, Planning Poker)
**Conceptos clave**
- Estimar = valor de un evento futuro; documentar los supuestos.
- Tradicionales: histórico, consenso grupal (promedio), juicio de expertos (el más usado).
- Ágil: estima funciones completas; hay que convertir a puntos para la velocidad.
- Tallas: XS 0–1, S 2–3, M 5–8, L 13–20, XL 40, XXL 100–∞.
- Planning Poker (Fibonacci modificada): 1, 2, 3, 5, 8, 13, 20, 40, 100, ∞, ?; pasos: preparar → entender → votar → discutir mínimo y máximo → votar de nuevo.

**Reglas aplicables al producto**
- Registrar por escrito los supuestos de cada estimación.
- Convertir las tallas a story points con la tabla para calcular la velocidad.
- Ante votos muy distintos, discutir mínimo y máximo y volver a votar; no promediar ni descartar.
- Calcular la velocidad con los puntos completados por sprint.

**Artefactos sugeridos**
- Tabla de conversión talla → story points.
- Estimación de historias (ej. botón XS 1, login S 3, reporte PDF M 8, pasarela de pago L 20).

## 07 - Planificación: EDT, CPM-ruta crítica, PERT y Gantt
**Conceptos clave**
- Planificar (por consenso): definir actividades (EDT/WBS) → ordenar y dependencias → asignar recursos y estimar → calcular programación.
- Actividades discretas vs continuas.
- CPM: holgura = tardío − temprano; ruta crítica = holgura 0; su duración = duración del proyecto.
- PERT: te = (a + 4m + b) / 6; σ² = ((b − a)/6)² (ej. (4 + 24 + 14)/6 = 7 días).
- Gantt: barras por fechas, paralelismo, dependencias; matriz de responsabilidades sin sobreasignar.
- Planeación ágil: Sprint Planning, compromiso, autoasignación, duración del sprint fija de antemano.

**Reglas aplicables al producto**
- Descomponer el trabajo con una EDT antes de programar.
- Calcular la ruta crítica y vigilar que sus actividades no se retrasen.
- Asignar un responsable a cada tarea sin sobreasignar a nadie.
- Estimar tareas inciertas con PERT (tres estimaciones).

**Artefactos sugeridos**
- EDT, grafo CPM con holguras, cálculo PERT, Gantt, matriz de responsabilidades.

## 08 - Gestión de riesgos: análisis, matrices y estrategias de respuesta
**Conceptos clave**
- Riesgo = P(x) × severidad (ej. 0.3 × 8 = 2.4); registro de riesgos; fiabilidad.
- Categorías: conocidos, predecibles, impredecibles; aspectos operacionales, financieros, de seguridad, de reputación.
- Proceso iterativo: identificar → analizar → priorizar (matriz impacto/severidad) → responder con plan de contingencia; documentado en el plan de administración de riesgos.
- Identificación: histórico, lluvia de ideas/expertos, análisis por fase.
- Respuestas: aceptar, transferir (seguro, proveedor), anular (tecnología que el equipo domina), disminuir (respaldos diarios).
- Transferencia: cobertura, aseguramiento (prima), diversificación.

**Reglas aplicables al producto**
- Mantener una matriz de riesgos con probabilidad, severidad y riesgo = P × S, ordenada de mayor a menor.
- Asignar a cada riesgo una estrategia y un plan de contingencia.
- Hacer respaldos diarios de la base de datos.
- Controlar los cambios de alcance con un proceso de control de cambios y entregas ágiles.
- Reevaluar los riesgos durante todo el proyecto, cada vez que haya información nueva.

**Artefactos sugeridos**
- Matriz de riesgos y plan de administración de riesgos con contingencias.

## 09 - Patrones de diseño GoF: creacionales, estructurales y de comportamiento
**Conceptos clave**
- GoF (Gamma, Helm, Johnson, Vlissides, 1994): 23 patrones en creacionales, estructurales y de comportamiento; apoyados en responsabilidad única y abierto/cerrado.
- Creacionales: Factory Method, Abstract Factory, Builder, Prototipo, Singleton (una instancia, acceso global; cuidado con hilos; vulnera responsabilidad única).
- Estructurales: Adaptador (cliente, interfaz destino, adaptador, adaptado; terceros o código heredado), Puente, Compuesto, Decorador, Fachada, Flyweight, Proxy.
- Comportamiento (11): Cadena, Comando, Iterador, Observador, Estado, Estrategia, Intérprete, Mediador, Memento, Visitante, Método de plantilla.
- Contra común: más clases e interfaces, más complejidad.

**Reglas aplicables al producto**
- Envolver toda biblioteca o API de terceros incompatible (pagos, envíos) con un Adaptador en vez de modificarla.
- Implementar algoritmos intercambiables en tiempo de ejecución (descuentos, métodos de pago) con Estrategia.
- Notificar a suscriptores (stock, eventos) con Observador.
- Si se usa Singleton (configuración, logs), hacerlo seguro ante múltiples hilos.
- Aplicar un patrón solo cuando el problema lo justifique.

**Artefactos sugeridos**
- Tabla necesidad → patrón → categoría.
- Diagrama de clases del Adaptador.

## 10 - Patrones de arquitectura: capas, tuberías y filtros, cliente-servidor y MVC
**Conceptos clave**
- Patrón de arquitectura = estructura global (componentes y comunicación) vs diseño = problema local.
- Capas: presentación → negocio → datos; cada capa usa solo la inferior.
- Tuberías y filtros: filtros transforman, tuberías conectan (compiladores, ETL, `|` de Unix).
- Cliente-servidor: protocolo definido; base de Internet; evoluciona a N capas.
- MVC: modelo (datos y reglas), vista (usuario), controlador (entrada, une ambos).
- Maestro-esclavo (réplicas de BD) y orientada a servicios.

**Reglas aplicables al producto**
- Separar presentación, lógica de negocio y acceso a datos; cada capa solo llama a la inmediatamente inferior.
- Impedir que la vista modifique datos directamente: pasar por el controlador.
- Implementar procesos batch de transformación (ETL, reportes nocturnos) como pipeline de pasos encadenados de una sola responsabilidad.
- Definir explícitamente el protocolo cliente-servidor.

**Artefactos sugeridos**
- Diagrama de arquitectura con patrones combinados.

## 11 - Pruebas de software: unitarias, humo, funcionales, regresión, integración y seguridad
**Conceptos clave**
- Orden: unitaria → humo → funcional → regresión → integración; seguridad en todo el ciclo.
- Unitarias: las escribe desarrollo, automatizadas en el pipeline antes de desplegar, test-first.
- Humo: subconjunto de funciones clave del build; si falla se detiene y se pide nuevo build.
- Regresión: todo (más costoso), selección, priorización (criticidad, impacto, frecuencia), híbrido; automatizadas, revisadas cada sprint.
- Integración: top-down, bottom-up, híbrido, big bang; unitarias verdes no garantizan el conjunto.
- Seguridad: cada rol ve solo sus módulos, pantallas y menús; cada usuario solo sus datos; cifrado en BD y en tránsito; SQL injection, XSS, sesiones, servicios de terceros.

**Reglas aplicables al producto**
- Ejecutar pruebas unitarias automatizadas en el pipeline y bloquear el despliegue si fallan.
- Correr un smoke test por cada build y detener las pruebas si falla.
- Mantener una suite de regresión automatizada priorizada por criticidad.
- Probar con varias cuentas de distinto rol que cada rol vea solo sus módulos y menús.
- Verificar que cada usuario solo accede a sus propios datos.
- Cifrar contraseñas y tarjetas en la BD y en tránsito.
- Probar SQL injection, XSS y manejo de sesiones.
- Definir los estándares de seguridad al inicio del proyecto.

**Artefactos sugeridos**
- Plan de pruebas por tipo, suite de humo, suite de regresión, pruebas de control de acceso por rol.

## 12 - Documentación de software y deuda técnica
**Conceptos clave**
- Técnica (arquitectura, BD, UML, estructura, clases; Javadoc, DocFX, PHP Documentor; Confluence, Markdown, LaTeX) vs de usuario final (manual de referencia = cada función; guía = tarea paso a paso; PDF, impreso, en línea).
- Documentación específica, concisa y relevante.
- Deuda técnica: trabajo extra futuro por atajos; causas time to market, mala revisión de código, poco testing, desconocimiento; se paga con refactorización.
- Si no se paga: baja calidad, fallas en producción, más ciclos de QA, desarrollo lento.
- Gestión: visibilizar (registrar), priorizar con matriz valor/esfuerzo, árbol de deuda técnica.

**Reglas aplicables al producto**
- Documentar arquitectura, BD y UML, y comentar el código con una herramienta de documentación generada.
- Registrar cada atajo tomado como deuda técnica visible en el backlog.
- Priorizar la deuda con matriz valor/esfuerzo y pagarla con refactorización planificada.
- Exigir revisión de código y testing para no acumular deuda.
- Entregar documentación de usuario (guía paso a paso o manual de referencia).

**Artefactos sugeridos**
- Documento técnico, manual o guía de usuario, registro de deuda técnica con matriz valor/esfuerzo.

## Aplicación al MVP
1. Documentar cada requerimiento con interesado, descripción, categoría, prioridad MoSCoW y criterios de aceptación verificables; construir primero los Must.
2. Escribir los no funcionales con métricas (ej. respuesta < 2 s con N usuarios concurrentes) y no guardar números de tarjeta.
3. Separar capas presentación / negocio / datos (MVC: la vista no toca datos) y envolver APIs de terceros con Adaptador.
4. Modelar las entidades con multiplicidad, composición o agregación explícitas y una máquina de estados con solo las transiciones válidas.
5. Pipeline con pruebas unitarias test-first, smoke por build, regresión automatizada e integración; bloquear el despliegue si fallan.
6. Pruebas de seguridad por rol: cada rol ve solo sus menús, cada usuario solo sus datos, sin acceso sin autenticar; cifrado en BD y en tránsito; probar SQL injection y XSS.
7. Trabajar en sprints fijos con Definition of Done (probada y aprobada por el PO) y retrospective al cierre.
8. Mantener una matriz de riesgos (P × S) con estrategia y contingencia; respaldos diarios de la BD.
9. Estimar con Planning Poker/tallas, registrar supuestos y calcular la velocidad.
10. Registrar la deuda técnica, priorizarla con valor/esfuerzo y pagarla con refactorización.
