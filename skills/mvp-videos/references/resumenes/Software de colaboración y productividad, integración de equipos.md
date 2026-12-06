<!-- hash: 12062f5d6375 -->
# Software de colaboración y productividad, integración de equipos — resumen

Todos los videos de este curso se armaron con el programa, el examen de casos (y en 08 el proyecto final) y conocimiento general, sin diapositivas de clase (ver INDICE.md).

## 01 - Fundamentos y tipos de software de colaboración (fuente: conocimiento general)
**Conceptos clave**
- Síncrona (videollamadas, chat en tiempo real, respuesta inmediata, exige coincidir en horario) vs asíncrona (correo, documentos compartidos, tableros, comentarios; ideal con husos horarios distintos).
- 5 categorías: comunicación (Teams, Slack, Zoom), gestión de proyectos (Jira, Trello, Project), repositorio (SharePoint, OneDrive, Drive), automatización (Power Automate, Zapier), análisis (Power BI, Looker Studio).
- Sistemas empresariales: ERP (finanzas y operaciones), CRM (clientes y ventas), HRMS (nómina y reclutamiento), LMS (cursos, tareas, exámenes).
- Criterios de selección: necesidad y funcionalidades, integración con lo existente, costo y licencias, seguridad y cumplimiento, curva de aprendizaje y escalabilidad. Justificar con beneficios medibles.

**Reglas para el producto**
- Toda herramienta o dependencia externa se elige con una matriz de los 5 criterios (necesidad, integración, costo, seguridad, escalabilidad).
- Toda elección se justifica con al menos un beneficio medible (tiempo ahorrado, errores reducidos).
- Si los usuarios están en husos horarios distintos, la función colaborativa principal debe ser asíncrona (comentarios, estados, notificaciones), no depender de presencia en vivo.

**Artefactos**
- Matriz de selección de herramientas con los 5 criterios.
- Tabla herramienta por categoría.

## 02 - Software de gestión de proyectos, waterfall vs ágil (fuente: conocimiento general)
**Conceptos clave**
- Waterfall: fases, cronograma detallado, entregables documentados, cumplimiento → MS Project (Gantt, dependencias, ruta crítica, líneas base).
- Ágil: entregas iterativas, backlog, sprints, tableros → Jira (Scrum/Kanban), Trello (Kanban simple), Miro (pizarra, retrospectivas).
- Híbrido: fases, hitos y línea base en Project + ejecución por sprints en Jira + Miro; hitos sincronizados para cumplimiento.
- Implementación: definir necesidades → piloto con equipo pequeño → capacitación → adopción y gestión del cambio → medir beneficios.

**Reglas para el producto**
- Mantener backlog priorizado y trabajar por sprints con tablero visible.
- Si hay un área de cumplimiento, mantener hitos y línea base sincronizados con el avance de los sprints.
- Lanzar primero un piloto con un grupo pequeño de usuarios antes del despliegue general, con capacitación y una métrica de beneficio definida.

**Artefactos**
- Diagrama de Gantt con hitos y ruta crítica.
- Backlog y tablero de sprint.
- Plan de piloto y adopción.

## 03 - CRM, gestión de la relación con clientes (fuente: conocimiento general)
**Conceptos clave**
- Hojas de cálculo: duplicados, sin historial compartido, reclamos sin seguimiento, reportes manuales. CRM: base única sin duplicados, vista 360°, ticketing, reportes y trazabilidad automáticos.
- Funcionalidades: contactos e historial, embudo de ventas, ticketing post-venta, marketing automatizado (campañas segmentadas), omnicanalidad. Salesforce, HubSpot, Dynamics.
- KPIs: retención/churn (churn = perdidos / clientes al inicio), CSAT, NPS (% promotores − % detractores), tiempo de resolución, recompra y CLV. Ej.: 40/500 = 8 % churn, 92 % retención.

**Reglas para el producto**
- Un único registro por cliente (deduplicación) con historial completo de interacciones.
- Todo reclamo genera un ticket con estado, responsable y tiempo de resolución medido.
- Instrumentar churn, CSAT y NPS con fórmula y objetivo definidos.

**Artefactos**
- Tabla de KPIs con fórmula y meta.
- Cálculo de churn y retención.

## 04 - ERP, integración de finanzas y operaciones (fuente: conocimiento general)
**Conceptos clave**
- Sistemas separados: datos duplicados, errores de stock, pagos tardíos, reportes que no coinciden. ERP: base de datos única, inventario en tiempo real, compras y contabilidad conectadas, reportes consolidados.
- Módulos: inventario, compras, contabilidad/finanzas (CxP, CxC), ventas (pedidos, facturación), producción. SAP, Oracle, Dynamics, Odoo.
- Beneficios: menos errores de captura, pagos a tiempo, stock confiable, ahorro en reportes. Riesgos: costo, resistencia al cambio, migración de datos con errores, personalización excesiva y dependencia del proveedor.
- Fases: análisis → configurar → migrar → probar → salida (capacitar y arrancar).

**Reglas para el producto**
- Una sola fuente de verdad: un evento de negocio (p. ej. una compra) actualiza todos los módulos afectados (inventario y cuenta por pagar) sin recaptura.
- Toda migración de datos se valida con pruebas antes de la salida en vivo.
- Evitar personalización que genere dependencia del proveedor.
- Medir % de errores de stock y días de retraso en pagos antes y después.

**Artefactos**
- Diagrama de integración de módulos sobre base única.
- Plan de migración y pruebas.
- Tabla de métricas antes/después.

## 05 - LMS y HRMS, educación y recursos humanos (fuente: conocimiento general)
**Conceptos clave**
- LMS (Blackboard, Moodle, Canvas): cursos y materiales, asistencia, tareas, exámenes en línea, retroalimentación inmediata, foros, analítica. Indicadores: tasa de finalización, calificaciones promedio, participación, tiempo en plataforma.
- HRMS (Workday, BambooHR, SAP SuccessFactors): nómina automatizada, reclutamiento (ATS), expediente del empleado, desempeño, autoservicio (boletas, vacaciones, permisos).
- Beneficios: menos trabajo administrativo y retroalimentación más rápida (LMS); menos errores en nómina, candidatos organizados, ahorro de tiempo, acceso inmediato del empleado (HRMS).

**Reglas para el producto**
- Cálculos repetitivos (p. ej. nómina) automatizados, sin captura manual.
- Ofrecer autoservicio para que el usuario consulte su propia información sin trámites.
- Centralizar el historial de candidatos/registros para no perder información.
- Instrumentar indicadores de uso (finalización, participación, tiempo en plataforma).

**Artefactos**
- Tabla de funcionalidades vs problema que resuelven.
- Tablero de indicadores de uso.

## 06 - SharePoint como repositorio y centro de colaboración (fuente: conocimiento general)
**Conceptos clave**
- Componentes: sitio del proyecto (objetivos, integrantes, visión), bibliotecas (versiones, permisos), listas (registro de cambios, tareas), wiki/manual (FAQs), vistas y dashboards.
- Biblioteca: archivos, control de versiones (historial y recuperación), metadatos, permisos por persona o grupo. Lista: registros estructurados, vistas filtradas, puede disparar flujo de aprobación.
- Integraciones: Teams → OneDrive → SharePoint → Power Automate → Power BI.

**Reglas para el producto**
- Documentos del producto con control de versiones y posibilidad de recuperar versiones anteriores.
- Permisos por persona o grupo sobre cada repositorio.
- Registro de cambios estructurado con flujo de aprobación.
- Documentación colaborativa (manual y FAQ) mantenida en un repositorio central.

**Artefactos**
- Estructura del sitio/repositorio (bibliotecas, listas, permisos).
- Registro de cambios con aprobación.
- Dashboard de avance.

## 07 - Formularios, workflows y BPMN (fuente: conocimiento general)
**Conceptos clave**
- Formulario (Forms, Google Forms) → disparador → aprobación (Power Automate, Zapier) → notificación → registro (lista o base de datos): menos trabajo manual, menos errores, respuestas más rápidas.
- BPMN (Business Process Model and Notation): eventos (inicio, intermedio, fin), actividades/tareas, compuertas (exclusiva XOR, paralela AND), flujos de secuencia, pools y carriles (responsables).
- Ejemplo admisión hospitalaria: inicio → registro → asignación → atención → facturación; carriles recepción, médico, facturación; compuerta "¿hay cama disponible?".
- BPMN hace visibles esperas, retrabajos, traspasos y pasos manuales → cuellos de botella; medir tiempo de proceso antes y después.

**Reglas para el producto**
- Toda solicitud que requiere aprobación sigue el flujo formulario → aprobación → notificación al solicitante → registro persistente.
- Modelar en BPMN los procesos principales del producto, con un carril por rol responsable, antes de automatizarlos.
- Medir el tiempo de proceso antes y después de cada automatización.

**Artefactos**
- Diagrama BPMN del proceso principal con carriles y compuertas.
- Diagrama del workflow de aprobación.
- Medición de tiempo de proceso antes/después.

## 08 - Oficina digital para equipos remotos (fuente: conocimiento general)
**Conceptos clave**
- Ecosistema de 5 capas: comunicación, gestión de tareas, repositorio, automatización, análisis; el valor está en integrarlas.
- SharePoint obligatorio: sitio con página inicial, bibliotecas con versiones, registro de cambios con aprobación (Power Automate), manual y wiki de FAQs, seguimiento de tareas y dashboard en Power BI.
- Flujo ágil: backlog (Jira/Trello) → sprint (plan y daily en Teams) → entrega (SharePoint) → revisión (aprobación con flujo) → métricas (Power BI); datos sin retrabajo.
- Rúbrica 20 puntos: estructura, integración, SharePoint, documentación, presentación (4 c/u). Entregables: ecosistema, sitio, reporte PDF con justificación, presentación con simulación de flujos.

**Reglas para el producto**
- El equipo del MVP define una herramienta por capa (comunicación, tareas, repositorio, automatización, análisis) integradas entre sí.
- Cada entrega de sprint queda versionada en el repositorio y pasa por revisión con aprobación registrada.
- Métricas del sprint visibles en un dashboard.
- Justificar el diseño con dos beneficios medibles (menos tiempo buscando documentos, menos errores de versión, aprobaciones más rápidas).

**Artefactos**
- Diagrama del ecosistema de herramientas.
- Reporte de justificación de herramientas.
- Simulación del flujo backlog → métricas.

## Aplicación al MVP
El curso trata de seleccionar e integrar herramientas de colaboración y sistemas empresariales, no de construir software; aplica al MVP sobre todo en cómo se organiza el equipo y, si el producto es de tipo CRM/ERP/LMS/HRMS o tiene flujos de aprobación, en sus requisitos funcionales. Todo su contenido es de conocimiento general.
1. Justificar cada herramienta o dependencia con la matriz de 5 criterios y al menos un beneficio medible.
2. Trabajar con backlog priorizado y sprints; lanzar primero un piloto con pocos usuarios, con capacitación y una métrica de éxito.
3. Una sola fuente de verdad por entidad (cliente, producto, inventario): sin duplicados y con propagación automática entre módulos.
4. Flujos de aprobación como formulario → aprobación → notificación → registro, modelados antes en BPMN con carriles por rol.
5. Instrumentar KPIs con fórmula y meta (churn = perdidos/iniciales, NPS = % promotores − % detractores, CSAT, tiempo de resolución).
6. Documentos y entregables con control de versiones, permisos por grupo y registro de cambios con aprobación.
7. Colaboración asíncrona por defecto (comentarios, estados, notificaciones) si los usuarios están en husos horarios distintos.
8. Validar con pruebas cualquier migración de datos antes de la salida en vivo, y medir tiempo de proceso y errores antes y después.
