<!-- hash: f55088be98c0 -->
# Elaboración de Proyectos 2 — resumen

Curso de enfoques ágiles, predictivos e híbridos. Ningún video tiene aviso en INDICE.md (todos se basan en diapositivas de clase).

## 01 - Ciclos de vida y cómo elegir el adecuado

**Conceptos clave**
- Metas por ciclo: predictivo gestiona costos (diseño fijo, entrega final); iterativo busca corregir la solución (presentar, recibir feedback, mejorar); incremental busca velocidad (entrega por partes); ágil busca valor para el cliente (partes pequeñas y refinamiento continuo).
- Todos los ciclos planifican; cambia cuánto y cuándo: predictivo al inicio, iterativo en cada iteración, incremental en cada incremento, ágil en cada sprint.
- Diagnóstico en 5 dimensiones: requisitos (específicos o ambiguos), entregas (final, parciales o frecuentes), cambios (¿es factible incorporarlos?), interesados (¿feedback frecuente?), riesgos y costos (apetito y control).
- Matriz de Stacey (incertidumbre de requisitos × técnica): sencillo (enfoques lineales), complicado, complejo (enfoques adaptativos), caos.
- Idoneidad del ágil: cultura (aceptación, confianza), equipo (tamaño, experiencia, acceso al negocio), proyecto (cambios, entrega incremental, criticidad).

**Reglas para un producto de software**
- Elige el ciclo de vida del MVP con las 5 dimensiones del diagnóstico y deja constancia de la decisión.
- Usa ágil o iterativo cuando los requisitos son ambiguos, los cambios frecuentes y los interesados pueden opinar cada semana; usa predictivo cuando los requisitos y el presupuesto están cerrados y hay una sola entrega.
- Antes de adoptar ágil, verifica que haya cultura, equipo y acceso a representantes del negocio adecuados.

**Artefactos sugeridos**
- Tabla de diagnóstico de 5 dimensiones.
- Ubicación del proyecto en la matriz de Stacey.

## 02 - Manifiesto Ágil: 4 valores y 12 principios

**Conceptos clave**
- 4 valores: individuos e interacciones sobre procesos y herramientas; software funcionando sobre documentación extensiva; colaboración con el cliente sobre negociación contractual; respuesta ante el cambio sobre seguir un plan (se valoran ambos lados, pero más el izquierdo).
- Errores de interpretación: sobrecompensación (no documentar nada, aceptar TODO cambio, no planificar) y minimización (seguir procesos ciegamente, rechazar TODO cambio, exigir cronograma fijo).
- 12 principios: entrega temprana y continua; aceptar cambios aunque sean tardíos; software funcional cada 2 semanas a 2 meses; negocio y desarrolladores juntos a diario; individuos motivados; comunicación cara a cara; el software funcionando mide el progreso; ritmo sostenible; excelencia técnica; simplicidad (maximizar el trabajo no realizado); equipos autoorganizados; reflexión periódica.
- Indicadores de incumplimiento: rechazar cambios por cercanía del cierre; reportar progreso por horas trabajadas; horas extras constantes y renuncias; jerarquías rígidas o un solo punto de contacto; errores que se repiten sin documentar.
- Ágil es una mentalidad que se manifiesta en prácticas: Scrum, Kanban, XP, Lean, Crystal, FDD, DSDM, AUP, ScrumBan.

**Reglas para un producto de software**
- Entrega software funcionando en ciclos de entre 2 semanas y 2 meses.
- Mide el progreso por funcionalidad terminada y funcionando, no por horas trabajadas.
- Documenta lo necesario: «en ágil no documentamos» es una sobrecompensación.
- Evita horas extras constantes y mantén un ritmo sostenible.
- Aplica la simplicidad: no construyas lo que no se necesita.

**Artefactos sugeridos**
- Tabla de valores con errores de sobrecompensación y minimización.
- Lista de verificación de indicadores de incumplimiento de principios.

## 03 - Kanban: flujo, WIP y métricas

**Conceptos clave**
- Kan = visual, ban = tarjeta; diseña, gestiona y mejora sistemas de flujo del trabajo del conocimiento.
- 3 principios: empezar con lo que haces ahora, mejora por cambio evolutivo, liderazgo en todos los niveles.
- 6 propiedades: visualizar el flujo, limitar el WIP, gestionar el flujo, hacer explícitas las políticas, ciclos de retroalimentación, mejorar colaborativamente.
- Tablero: ideas → propuestas (punto de compromiso) → desarrollo (en curso / listo) → aprobación → terminado; límite WIP por columna.
- Lead time = del compromiso a la entrega (día 2 → día 12 = 10 días); tasa de entrega = elementos por periodo (12 en 4 semanas = 3/semana).
- Si una columna llega a su límite WIP no se inicia trabajo nuevo; una columna llena indica un cuello de botella.

**Reglas para un producto de software**
- Define un límite WIP explícito por columna del tablero y no lo superes: termina antes de empezar algo nuevo.
- Mide el lead time (compromiso → entrega) y la tasa de entrega por periodo, y revísalos con regularidad.
- Haz explícitas las políticas de cada columna (p. ej., qué significa «listo» o «aprobado»).

**Artefactos sugeridos**
- Tablero Kanban con límites WIP.
- Cálculo de lead time y throughput; identificación del cuello de botella.

## 04 - SDLC y cuándo conviene un enfoque predictivo en TI

**Conceptos clave**
- SDLC: requisitos (análisis, planificación) → diseño (solución, arquitectura) → desarrollo (construcción) → pruebas (integración) → entrega (mantenimiento).
- Límites de ágil: no toda organización puede adaptarse; no todo proyecto TI tiene requisitos ambiguos; banca y salud exigen documentación extensa.
- Crear un servicio TI (software, plataformas) vs implementar uno comercial existente; implementar permite costear de forma predictiva.
- Predictivo: requisitos claros y costo fijo, implementar un producto comercial, industria regulada (o híbrido); ágil: producto nuevo con requisitos ambiguos.

**Reglas para un producto de software**
- Elige el enfoque según el contexto (crear vs implementar, regulación, claridad de requisitos), no según la moda.
- Si el MVP opera en un sector regulado (banca, salud), produce la documentación y las evidencias de auditoría que exige el sector.
- Para componentes comerciales que solo se implementan, estima el costo de instalación al inicio, de forma predictiva.

**Artefactos sugeridos**
- Diagrama de fases del SDLC.
- Tabla de decisión predictivo vs ágil.

## 05 - Scrum (SBOK): principios, aspectos, roles y procesos

**Conceptos clave**
- 6 principios: control empírico (transparencia, inspección, adaptación), autoorganización, colaboración, priorización basada en valor, time-boxing, desarrollo iterativo.
- 5 aspectos: organización, justificación del negocio, calidad (criterios de aceptación), cambio, riesgo (identificar, evaluar, priorizar, mitigar, comunicar).
- Roles principales: Product Owner (voz del cliente, visión, prioriza el backlog, define el Done), Scrum Master (facilita, enseña, elimina impedimentos), Scrum Team (estima historias, crea entregables); opcionales: interesados del negocio y proveedores.
- 19 procesos en 5 fases: iniciar (1–6), planificar y estimar (7–12), implementar (13–15), revisar y retrospectiva (16–17), liberar (18–19).
- Iniciar: visión, Scrum Master e interesados, equipo, épicas, backlog priorizado, plan de releases. Planificar: historias, estimar, comprometer, tareas, sprint backlog. Implementar: entregables, daily, refinar backlog. Revisar: demostrar y validar sprint, retrospectiva. Liberar: enviar entregables, retrospectiva del release.

**Reglas para un producto de software**
- Mantén un backlog de producto priorizado por valor de negocio, con un único Product Owner que lo ordene.
- Define por escrito la Definición de Terminado (Done) del producto.
- Asigna un Scrum Master responsable de eliminar impedimentos.
- Prepara la visión, las épicas y el plan de releases antes del primer sprint.

**Artefactos sugeridos**
- Declaración de visión y épicas.
- Backlog priorizado y plan de releases.
- Tabla de roles y responsabilidades.

## 06 - Eventos y artefactos de Scrum: sprint, daily, review, burndown

**Conceptos clave**
- Time-boxes (sprint de 4 semanas): sprint 1–4 semanas; sprint planning 8 h; daily standup 15 min; sprint review 4 h; retrospectiva 4 h.
- Daily: ¿qué hice?, ¿qué haré?, ¿qué impedimentos tengo?; no es reunión de estado ni de resolución de problemas.
- Scrumboard: historias × por hacer / en curso / pruebas (opcional) / completo; se actualiza en el daily.
- Burndown: trabajo restante vs días; línea ideal restante = total − (total/días) × día (20 puntos, 10 días: 10 al día 5; si quedan 14, hay 4 puntos de atraso).
- Historia de usuario: «Como <rol> quiero <función> para <beneficio>», con criterios de aceptación y estimada en story points.
- Retrospectiva: datos cualitativos y cuantitativos, pocas acciones (Kaizen), sin buscar culpables.

**Reglas para un producto de software**
- Escribe cada historia como «Como… quiero… para…» con al menos un criterio de aceptación verificable (p. ej., «llega un enlace al correo registrado» para recuperar contraseña).
- Respeta los time-boxes: daily ≤ 15 min, planning ≤ 8 h, review y retro ≤ 4 h en un sprint de 4 semanas.
- Actualiza el burndown a diario y compáralo con la línea ideal para detectar atrasos.
- Cierra cada sprint con una retrospectiva de pocas acciones y sin culpables.

**Artefactos sugeridos**
- Scrumboard del sprint.
- Burndown chart ideal vs real.
- Historias de usuario con criterios de aceptación.

## 07 - Prácticas ágiles: retrospectivas, refinamiento, CI y TDD-BDD

**Conceptos clave**
- Retrospectiva: al completar una entrega, si pasaron unas semanas, si el equipo está estancado o al alcanzar un hito; pequeñas mejoras, causas raíz, pocas acciones, sin culpables.
- Backlog: lista ordenada de historias (similar a la EDT), solo con el trabajo para la próxima entrega; refinamiento just-in-time (flujo) o con time-box (iteraciones).
- Daily de flujo: ¿qué falta para avanzar?, ¿hay cuellos de botella?; demostraciones periódicas del producto funcional.
- Integración continua: incorporar trabajo con frecuencia y volver a probar tras cada integración.
- Pruebas a todos los niveles: unitarias (bloques), smoke (lo básico funciona), regresión (todo tras cada integración), end to end (sistema completo).
- TDD: pruebas automatizadas primero, luego el producto; BDD: igual, descrito como comportamiento esperado; ATDD: criterio de aceptación → prueba → código justo; spike: experimento con time-box para estimar, definir criterios o entender el flujo del usuario.

**Reglas para un producto de software**
- Configura integración continua que ejecute pruebas automatizadas en cada integración.
- Mantén pruebas unitarias, de humo, de regresión y end to end, y ejecuta la regresión tras cada integración.
- Escribe la prueba automatizada antes del código (TDD/ATDD) y deriva las pruebas de aceptación de los criterios de aceptación.
- Ante una tecnología o API desconocida, haz un spike con time-box antes de estimar la historia.
- Mantén en el backlog solo el trabajo refinado para la próxima entrega.

**Artefactos sugeridos**
- Pipeline de CI con suites unitaria, smoke, regresión y end to end.
- Pruebas escritas antes del código (TDD/BDD/ATDD).
- Informe del spike con su time-box.

## 08 - Modelos híbridos y los 3 dominios del PMI

**Conceptos clave**
- Híbrido: ágil para desarrollar con incertidumbre y predictivo para desplegar un proceso definido y repetitivo; prácticas ágiles (iteraciones, daily, retros) con estimación y seguimiento predictivos; pruebas pequeñas ante material o tecnología nueva; integrar un proveedor externo no incremental.
- Pregunta guía: ¿qué tareas, técnicas y herramientas aumentan la probabilidad de éxito?
- Mapa de enfoques por amplitud y profundidad: métodos del equipo (Scrum, XP, Kanban, FDD, Crystal), a escala (SAFe, LeSS, Scrum de Scrums), otros (DSDM, Lean, Agile UP, Disciplined Agile).
- PMI: 3 dominios → tareas → habilitadores: Personas (8 tareas: conflicto, liderar, empoderar, eliminar impedimentos, entendimiento compartido, desempeño, interesados, equipos virtuales), Procesos (9: urgencia para dar valor, comunicaciones, riesgos, interesados, presupuesto y recursos, cronograma, calidad, alcance, issues), Ambiente de negocio (2: cumplimiento, beneficios y valor).

**Reglas para un producto de software**
- Usa ágil para construir las partes inciertas del MVP y un procedimiento predictivo y repetible para desplegarlo.
- Integra los módulos de proveedores externos (p. ej., pagos) con hitos y entregas definidos aunque el proveedor no trabaje de forma incremental.
- Planifica y verifica el cumplimiento normativo del proyecto como tarea explícita.

**Artefactos sugeridos**
- Mapa de fases del modelo híbrido (desarrollo ágil y despliegue predictivo).
- Plan de integración del proveedor con hitos.

## Aplicación al MVP
1. Elige el ciclo de vida con las 5 dimensiones y la matriz de Stacey; para un MVP con requisitos ambiguos usa ágil y, para desplegar, un procedimiento predictivo (híbrido).
2. Configura integración continua con pruebas unitarias, smoke, de regresión y end to end, que se ejecuten en cada integración.
3. Escribe las historias como «Como… quiero… para…» con criterios de aceptación verificables, y conviértelos en pruebas de aceptación (ATDD/BDD) antes de programar.
4. Mantén un backlog priorizado por valor con un único Product Owner y una Definición de Terminado escrita.
5. Entrega software funcionando cada 2 semanas a 2 meses y mide el progreso por funcionalidad terminada, no por horas.
6. Limita el WIP por columna y mide el lead time y la tasa de entrega; usa el burndown diario para detectar atrasos.
7. Haz un spike con time-box antes de estimar trabajo con APIs o tecnologías desconocidas.
8. Integra a los proveedores externos con hitos definidos y documenta lo que exija la regulación del sector.
9. Haz una retrospectiva tras cada entrega, con pocas acciones y sin culpables.
