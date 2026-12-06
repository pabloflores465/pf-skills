<!-- hash: e9693fc54389 -->
# Administración de empresas de tecnología (resumen)

## 01 - ITIL: qué es, para qué y ciclo de vida del servicio
**Conceptos clave**
- ITSM = disciplina para entregar TI como servicio (mesa de ayuda, tickets, reportes); ITIL = mejores prácticas que describen cómo implementar ITSM (gobierno, plantillas, procesos, métricas, estándares).
- Razones para ITIL: gobierno y alineación con el negocio, mejora continua, TCO (Total Cost of Ownership) y ROI (Return on Investment), outsourcing/insourcing, gestión del cambio.
- Ciclo de vida: Strategy (qué servicios y por qué) → Design (cómo) → Transition (probar y liberar) → Operation (operar y monitorear) → CSI (mejora continua; voz del cliente).
- Procesos foco: catálogo de servicios, change management, activos y configuración, release and deployment, incidentes/eventos/continuidad.
- Contexto: SDLC con Scrum/ágil y testing antes de liberar; DevOps = cultura + prácticas + herramientas para entregar a alta velocidad.

**Reglas aplicables al producto**
- Probar y validar todo cambio antes de liberarlo (fase Transition).
- Monitorear el servicio en producción y registrar incidentes (fase Operation).
- Recoger retroalimentación del cliente (encuestas) y convertirla en mejoras planificadas (CSI).
- Controlar cambios, releases y configuraciones con un proceso definido.

**Artefactos sugeridos**
- Tabla de actividades clasificadas por fase del ciclo de vida (Strategy/Design/Transition/Operation/CSI).
- Justificación de TCO y ROI del servicio.

## 02 - Service Strategy: gobierno, proveedores y valor (utility y warranty)
**Conceptos clave**
- Propósito: definir perspectiva, posición, planes y patrones del proveedor; «la estrategia define los requerimientos, no al revés».
- Componentes: arquitectura de servicio, voz del cliente y modelo Kano, eficiencia, eficacia, competencia (Lean, Six Sigma a largo plazo).
- Gobierno: direcciones, políticas y reglas; roles y responsabilidades; medición y reporte; acciones correctivas.
- Proveedores: Tipo I interno, Tipo II unidad de servicios compartidos, Tipo III externo (outsourcing).
- Valor = utility (lo que el cliente obtiene: funcionalidad, «¿sirve?») + warranty (cómo se entrega: disponibilidad, capacidad, continuidad, seguridad, «¿funciona cuando lo necesito?»). Se necesitan ambos.

**Reglas aplicables al producto**
- Derivar los requerimientos de la estrategia y los resultados de negocio definidos.
- Definir para cada servicio su utility (funciones) y su warranty (disponibilidad, capacidad, continuidad, seguridad) explícitas.
- Tratar las caídas frecuentes como destrucción de valor: la funcionalidad no compensa una warranty fallida.
- Identificar el tipo de cada proveedor (equipo propio = Tipo I; nube externa = Tipo III).
- Asignar roles y responsabilidades, y medir y reportar el cumplimiento de políticas.

**Artefactos sugeridos**
- Tabla utility vs warranty del producto (ej. billetera: enviar/recibir/pagar vs disponibilidad, seguridad, capacidad en pico, continuidad).
- Clasificación de proveedores por tipo.

## 03 - Gestión del portafolio de servicios, riesgos y business case
**Conceptos clave**
- Portafolio = conjunto completo de servicios gestionados (qué hay, qué hay en el pipeline, a dónde va el dinero).
- Actividades: iniciar → definir servicios e inversión → analizar (éxito/fracaso, demanda, finanzas) → aprobar → aprobar propuestas de cambio y emitir charter.
- Decisiones: retain, replace, rationalize, re-factor, renew, retire.
- Riesgos: identificar (lluvia de ideas, sin cuantificar) → analizar (impacto y probabilidad) → gestionar (revisiones periódicas). Cualitativo = palabras; cuantitativo = valor numérico.
- Exposición = probabilidad × impacto (ej. 0.40 × Q50,000 = Q20,000).
- Business case: introducción, métodos y supuestos, impacto de negocio, riesgos y contingencias, recomendaciones; luego project charter.

**Reglas aplicables al producto**
- Mantener un registro de riesgos con probabilidad, impacto y exposición = P × I, ordenado por exposición.
- Revisar periódicamente que las acciones de mitigación se ejecutaron y funcionan.
- Decidir de forma explícita, para cada servicio o módulo, una de las 6 R (eliminar duplicados = rationalize).
- Justificar cada inversión con un business case antes del charter.

**Artefactos sugeridos**
- Cálculo de exposición al riesgo (P × I).
- Business case con sus 5 secciones.
- Tabla de decisiones de portafolio (6 R).

## 04 - Gestión de la demanda: PBA y perfiles de usuario
**Conceptos clave**
- Propósito: entender, anticipar e influir en la demanda; trabajar con capacity management; establecer si existe demanda.
- PBA (patrón de actividad de negocio): se registra frecuencia, volumen, ubicación y duración; cada servicio tiene su PBA.
- Perfil de usuario = patrón de demanda que contiene uno o más PBA (ej. ventas: contactar clientes, tomar pedidos, facturar).
- Picos: SAT (impuestos), IGSS a fin de año, sistemas telefónicos.
- Actividades: identificar fuentes y pronosticar, identificar PBA y perfiles, gestión basada en actividad, ofertas diferenciadas.
- Ejemplo: 120 tickets/2 h = 60/h vs 40/8 h = 5/h → pico 12 veces mayor.

**Reglas aplicables al producto**
- Documentar los PBA de cada servicio con frecuencia, volumen, ubicación y duración.
- Definir perfiles de usuario y asociar a cada uno sus PBA.
- Dimensionar la capacidad para la carga pico medida (por hora), no para el promedio.
- Mitigar picos con autoservicio, avisos proactivos, escalonamiento de solicitudes y capacidad flexible.

**Artefactos sugeridos**
- Tabla de PBA (frecuencia, volumen, ubicación, duración) y perfiles de usuario.
- Cálculo de carga por hora pico vs normal y razón entre ambas.

## 05 - Gestión financiera de servicios de TI
**Conceptos clave**
- Propósito: asegurar fondos adecuados para diseñar, desarrollar y entregar servicios; hacer de TI un activo.
- Tipos de costo: directo, indirecto, capital (se deprecia), operacional (mantenimiento recurrente), por servicio.
- Depreciación lineal = (costo − salvamento) / vida útil; escudo fiscal = depreciación × tasa (ej. Q200,000/5 = Q40,000; × 25 % = Q10,000).
- Análisis costo-beneficio dentro del business case; razón B/C = beneficio / costo (ej. 130,000/100,000 = 1.3).
- Actividades: budgeting, accounting, charging.

**Reglas aplicables al producto**
- Clasificar cada costo del producto como capital u operacional (infraestructura vs soporte, licencias, energía).
- Calcular costo anual total = depreciación + costos operativos y compararlo con beneficios (B/C > 1).
- Asignar costos por servicio para escalar capacidad según demanda.
- Definir el modelo de cobro (charging) según acuerdos con clientes.

**Artefactos sugeridos**
- Tabla de clasificación de costos.
- Cálculo de depreciación, escudo fiscal, beneficio neto y razón B/C.

## 06 - Catálogo de servicios
**Conceptos clave**
- Una sola fuente consistente de información de los servicios operativos y en preparación, disponible a autorizados; es parte del portafolio.
- Contenido: entregables, precios, puntos de contacto, cómo ordenar, mantenimiento.
- KISS: no sobrecargar columnas de la base de datos.
- Vistas: 2 (negocio / técnico) o 3 (mayorista, minorista, soporte).
- Usos: gerentes, ventas, mesa de servicio, usuarios, criticidad relativa.

**Reglas aplicables al producto**
- Mantener un único catálogo de servicios como fuente de verdad, con acceso restringido a usuarios autorizados.
- Limitar cada entrada a columnas esenciales: entregables, precio, contacto, cómo ordenar.
- Revisar el catálogo periódicamente y retirar servicios obsoletos.
- Separar la vista de negocio (cliente) de la vista técnica (TI).
- Indicar la criticidad relativa de cada servicio.

**Artefactos sugeridos**
- Tabla o esquema de base de datos del catálogo.
- Diagrama de vistas (2 o 3 niveles).

## 07 - Gestión de niveles de servicio: SLA, OLA y SLR
**Conceptos clave**
- SLA (proveedor–cliente: servicio, metas, responsabilidades); OLA (con área interna); SLR (requisitos del cliente para un servicio nuevo); contrato de soporte/underpinning (con tercero externo).
- SLA de ejemplo: 24/7 con mantenimiento 2–5 a.m. entre semana, máx. 5 h/semana; restaurar en 2 h, máx. 3 caídas no planificadas/semana; P1 2 h, P2 8 h, P3 48 h, P4 planificado; máx. 100 usuarios concurrentes y respuesta ≤ 2 s; desastre: restaurar en 2 h; mesa 8 a.m.–6 p.m.; reporte mensual, revisión el segundo lunes.
- Marcos: basado en servicio, basado en cliente, corporativo, de cliente, de servicio.
- Actividad SLR: entender al cliente → verificar si es alcanzable → negociar nivel alcanzable y asequible → documentar SLA y monitorear con semáforo.
- Disponibilidad = (horas de servicio − caída) / horas de servicio (ej. (163 − 2)/163 = 98.77 %, con 168 h − 5 h planificadas).

**Reglas aplicables al producto**
- Definir un SLA con métricas medibles y objetivos: disponibilidad, tiempo de restauración, tiempos por prioridad P1–P4, usuarios concurrentes y tiempo de respuesta (ej. ≤ 2 s).
- Excluir del cálculo de disponibilidad las ventanas de mantenimiento planificado declaradas.
- Respaldar el SLA con OLA para áreas internas y contratos de soporte para proveedores externos (nube).
- Fijar solo metas verificadas como alcanzables con la capacidad planificada.
- Monitorear con semáforo y emitir reportes mensuales de niveles vs metas.

**Artefactos sugeridos**
- Tabla de SLA por sección (horario, disponibilidad, incidentes, capacidad, continuidad).
- Cálculo de disponibilidad semanal.
- Tablero semáforo y reporte mensual.

## 08 - Caso integrador: CTO aplicando ITIL a una billetera digital
**Conceptos clave**
- 5 tareas del CTO (8–12 meses): servicios del proceso de desarrollo, cómo y por qué ITIL, preparar para la demanda (disponibilidad y métricas), gestionar cambio y configuraciones, artefactos de todas las etapas.
- Roles: Junta y CTO (aprueban), Finanzas, Desarrollo con QA, Ventas y marketing (demanda, PBA), Atención al cliente (incidentes, solicitudes de cambio).
- Fases aplicadas: Design define disponibilidad, capacidad, continuidad y SLA; Transition gestiona cambios y configuraciones.
- Gestión de cambio: solicitud → evaluar impacto → aprobar (Junta y CTO) → analizar riesgos → aplicar y registrar; base de datos de cambios y configuraciones.
- Demanda de la billetera: más movimiento al inicio y fin de cada mes.

**Reglas aplicables al producto**
- Canalizar todo cambio mediante una solicitud formal con evaluación de impacto, aprobación y análisis de riesgos antes de implementar.
- Registrar cada cambio y configuración en una base de datos de cambios.
- Definir SLA, disponibilidad, capacidad y continuidad en la fase de diseño.
- Preparar capacidad para los picos de inicio y fin de mes.
- Incluir QA en el equipo de desarrollo.

**Artefactos sugeridos**
- Organigrama con roles y responsabilidades.
- Flujo de gestión de cambio.
- Artefactos por etapa: visión/misión, portafolio, PBA (estrategia); especificaciones, SLA, políticas de seguridad (diseño); planes de cambio, análisis de impacto, reportes de configuración (transición); procedimientos e informes de incidentes (operación); informes de desempeño y planes de mejora (CSI).

## Aplicación al MVP
1. Definir un SLA medible: disponibilidad objetivo, ventana de mantenimiento declarada, tiempos por prioridad (P1 2 h, P2 8 h, P3 48 h) y tiempo de respuesta ≤ 2 s con usuarios concurrentes máximos.
2. Especificar utility y warranty de cada funcionalidad principal; no lanzar sin cubrir disponibilidad, capacidad, continuidad y seguridad.
3. Pasar todo cambio por solicitud → impacto → aprobación → riesgos → aplicar, y registrarlo en una base de datos de cambios y configuraciones.
4. Probar y validar cada release antes de liberarla, y monitorear incidentes en operación.
5. Documentar PBA y perfiles de usuario y dimensionar la capacidad para la carga pico por hora.
6. Llevar un registro de riesgos con exposición = probabilidad × impacto y revisiones periódicas.
7. Mantener un catálogo de servicios único y simple (KISS) con vista de negocio separada de la técnica.
8. Justificar el MVP con un business case: costos de capital vs operativos, beneficio neto y razón B/C > 1.
9. Recoger retroalimentación (encuestas) e incorporarla al plan de mejora continua.
