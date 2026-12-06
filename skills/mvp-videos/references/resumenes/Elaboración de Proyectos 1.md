<!-- hash: a06d2e1deaa5 -->
# Elaboración de Proyectos 1 — resumen

Curso de gestión de proyectos según el PMBOK 8. Solo el video 07 tiene aviso en INDICE.md (programa más conocimiento general).

## 01 - Qué es un proyecto y la triple restricción

**Conceptos clave**
- PMBOK 8: un proyecto es «una iniciativa temporal en un contexto único, emprendida para crear valor»; la gestión de proyectos es un sistema para crear valor; produce entregables tangibles o intangibles.
- Características: temporalidad (inicio y fin definidos), contexto único, valor (cambio organizacional).
- Proyecto vs operaciones: temporal y único (lanzar una app) vs continuas y repetitivas (mesa de ayuda diaria); hay áreas grises.
- Se planifica empezando por lo que hay que entregar y sus criterios (alcance), no por las tareas.
- Triple restricción: alcance (¿qué entregamos?), costo (¿con qué recursos?), tiempo (¿con cuánto tiempo?); 3 variables × 3 estados = 27 combinaciones.
- Diagnóstico de cambios: (=, =, +tiempo) aceptar; (=, =, −tiempo) rechazar, arriesga la calidad; (=, +costo, =) aceptar; (=, +costo, −tiempo) aceptar, aceleración pagada; (+alcance, =, =) rechazar, trabajo extra sin compensación.

**Reglas para un producto de software**
- Empieza el plan del MVP por los entregables y sus criterios de aceptación, no por la lista de tareas.
- Evalúa toda solicitud de cambio por su efecto en alcance, costo y tiempo, y registra el diagnóstico.
- Rechaza o renegocia todo aumento de alcance que no traiga más costo o más tiempo.
- No aceptes recortar el tiempo sin agregar recursos o reducir el alcance; si no, se pierde calidad.

**Artefactos sugeridos**
- Tabla de diagnóstico de solicitudes de cambio (alcance/costo/tiempo → aceptar/rechazar).
- Tabla proyecto vs operaciones.

## 02 - Ciclos de vida y estructura del PMBOK 8

**Conceptos clave**
- Ciclo de vida según la claridad del alcance: predictivo (alcance detallado, todo se planifica al inicio), iterativo (alta complejidad, cambios frecuentes; prototipos y timeboxing; optimizado para aprender), incremental (entrega inmediata aunque incompleta; entregas frecuentes y pequeñas), ágil (alcance ambiguo; combina iteraciones e incrementos).
- Estructura PMBOK 8: 5 áreas de enfoque (cuándo) → 7 dominios (qué) → 40 procesos (cómo) → principios (mentalidad).
- Áreas: inicio, planificación, ejecución, monitoreo y control, cierre. Dominios: gobernanza, interesados, alcance, cronograma, finanzas, recursos, riesgos.
- Productos por área: inicio (acta, registro de supuestos, registro de interesados); planificación (planes, requisitos, EDT/WBS, cronograma, presupuesto, registro de riesgos); ejecución (entregables, reportes de calidad, lecciones aprendidas, registro de issues); monitoreo y control (desempeño, pronósticos, solicitudes de cambio, entregables aceptados); cierre (informe final).
- 6 principios: visión holística, enfocarse en el valor, incorporar calidad, líder responsable, cultura empoderada, sostenibilidad.

**Reglas para un producto de software**
- Elige y justifica el ciclo de vida según la claridad del alcance: ágil o iterativo si es ambiguo y cambia mucho, incremental si se necesita entregar pronto aunque esté incompleto, predictivo solo si está totalmente detallado.
- Asocia cada documento del proyecto a su área de enfoque: el acta en inicio y la validación del alcance (entregables aceptados) en monitoreo y control.

**Artefactos sugeridos**
- Tabla de selección de ciclo de vida.
- Cuadrícula áreas × dominios con los productos de cada área.

## 03 - Iniciación: acta de constitución e interesados

**Conceptos clave**
- En el inicio: formalizar el proyecto y nombrar director, identificar interesados, obtener requisitos de alto nivel, documentar lo que se sabe y lo que se desconoce.
- Acta de constitución (project charter): documento del patrocinador que autoriza el proyecto y da autoridad al director; contiene propósito y objetivos medibles con criterios de éxito, alcance de alto nivel (límites, entregables clave), riesgo general, resumen de hitos, recursos preaprobados, quién aprueba y firma, criterios de salida, director y patrocinador con su autoridad, requisitos de alto nivel y lista de interesados clave.
- Matriz poder × interés: bajo/bajo monitorear; bajo/alto mantener informados (boletines, minutas); alto/bajo mantener satisfechos (reuniones 1:1); alto/alto involucrar activamente (co-crear el plan, comité directivo).
- Involucramiento actual (C) vs deseado (D): desconocedor, reticente, neutral, de apoyo, líder; la brecha define la estrategia.
- Canales de comunicación: n(n − 1)/2 (10 interesados → 45; 12 → 66).

**Reglas para un producto de software**
- Redacta un acta del MVP con objetivos medibles, criterios de éxito, límites de alcance, hitos, presupuesto preaprobado y criterios de salida.
- Mantén un registro de interesados con poder, interés, nivel actual y nivel deseado, y una estrategia por cuadrante.
- Calcula los canales n(n − 1)/2 y planifica las comunicaciones en función de ese número.

**Artefactos sugeridos**
- Acta de constitución.
- Matriz de poder e interés y tabla de involucramiento C vs D.
- Cálculo de canales de comunicación.

## 04 - Alcance: SOW, EDT-WBS y trazabilidad

**Conceptos clave**
- Procesos del dominio de alcance: planificar → obtener requisitos → definir (enunciado) → estructurar (EDT/WBS) → monitorear, controlar y validar.
- Alcance del producto (qué es, características y funciones; se mide contra requisitos) vs alcance del proyecto (trabajo para entregarlo; entregables, criterios de aceptación, exclusiones).
- Enunciado del alcance (antes SOW): descripción del producto, entregables, criterios de aceptación, exclusiones.
- EDT/WBS: nivel 0 proyecto; 1–2 fases o bloques (cuentas de control); 3–4 entregables (sustantivos); las tareas (verbos) quedan fuera de la EDT.
- Matriz de trazabilidad: interesado ↔ requisito ↔ entregable de la EDT ↔ criterio de aceptación.
- Ejemplo de tienda en línea: criterio «pago completo en máx. 3 pasos»; exclusión «app móvil y logística».

**Reglas para un producto de software**
- Escribe un enunciado del alcance con entregables, criterios de aceptación medibles y exclusiones explícitas.
- Nombra los entregables de la EDT como sustantivos y deja las tareas fuera.
- Cada requisito se traza a al menos un entregable y a un criterio de aceptación, y cada entregable vuelve a un requisito.

**Artefactos sugeridos**
- Enunciado del alcance.
- EDT/WBS de 3 niveles.
- Matriz de trazabilidad.

## 05 - Cronograma I: estimación de duraciones y dependencias

**Conceptos clave**
- Proceso: actividades (verbos por entregable) → secuencia (dependencias lógicas) → duración → construir (conflictos de recursos y calendarios) → optimizar (ruta crítica).
- Dependencias: FS fin a comienzo (la más común), SS comienzo a comienzo, FF fin a fin, SF comienzo a fin; toda tarea con al menos un predecesor o sucesor.
- Técnicas: juicio de expertos, análoga, paramétrica, tres valores (triangular), PERT (beta).
- Triangular tₑ = (O + M + P)/3; PERT tₑ = (O + 4M + P)/6 (O = 4, M = 6, P = 14 → 8 y 7).
- Esfuerzo = recursos × horas/día × días (2 × 8 × 5 = 80 h); la duración es calendario; effort-driven se reduce con más recursos (crashing); duration-driven no (fraguado, aduana); los hitos duran 0.

**Reglas para un producto de software**
- Estima cada tarea con tres valores (O, M, P) y usa PERT (O + 4M + P)/6.
- Toda tarea del cronograma tiene al menos un predecesor o sucesor, con dependencias lógicas y no por preferencia.
- Registra por separado esfuerzo (horas-persona) y duración (calendario), e indica si cada tarea es effort-driven o duration-driven.

**Artefactos sugeridos**
- Lista de actividades con dependencias (FS/SS/FF/SF).
- Tabla de estimación triangular vs PERT.
- Cálculo esfuerzo → duración.

## 06 - Cronograma II: diagrama de red, ruta crítica y holgura

**Conceptos clave**
- Diagrama de red: rutas de inicio a fin; duración de una ruta = suma de sus tareas.
- Ruta crítica = ruta de mayor duración = duración mínima del proyecto; holgura 0; si una tarea crítica se retrasa, el proyecto se retrasa.
- Pase hacia adelante EF = ES + d; pase hacia atrás LS = LF − d; holgura = LS − ES = LF − EF.
- Si un retraso supera la holgura, la ruta crítica cambia (ejemplo: 12 días → 14 días).
- Ejemplo: rutas de 26, 24, 23 y 20 días; crítica A, E, F, G, I = 26; holgura de D = 2.

**Reglas para un producto de software**
- Calcula y publica la ruta crítica del plan del MVP y la holgura de cada tarea.
- Vigila primero las tareas con holgura 0; recalcula la ruta crítica cuando un retraso supere la holgura.

**Artefactos sugeridos**
- Diagrama de red con todas las rutas.
- Tabla ES/EF/LS/LF y holgura por tarea.

## 07 - Recursos: RACI, esfuerzo vs duración y calendarios de recursos
(fuente: conocimiento general)

**Conceptos clave**
- RACI: R responsable (ejecuta), A aprobador/accountable (rinde cuentas y aprueba), C consultado (opina antes), I informado (se entera del resultado); actividades en filas × roles en columnas.
- Reglas: un solo A por actividad, al menos un R, el A puede ser también R, sin filas vacías; errores: dos A, sin R, sin A, demasiados C e I.
- Esfuerzo = recursos × horas/día × días; duración effort-driven = esfuerzo/(recursos × horas/día) (40 h: 1 persona 5 días, 2 personas 2.5 días).
- Calendario de recursos: utilización (más de la jornada = sobreasignado) y tiempo libre (feriados, vacaciones, tiempo parcial).

**Reglas para un producto de software**
- Cada actividad o entregable tiene exactamente un A y al menos un R en la matriz RACI.
- Ningún recurso queda asignado por encima de su jornada; revisa el calendario de recursos para detectar sobreasignaciones.
- Calcula el número de personas como esfuerzo/(duración × horas/día) (80 h en 5 días a 8 h/día = 2 personas).

**Artefactos sugeridos**
- Matriz RACI validada.
- Cálculo de esfuerzo total y por persona.
- Calendario de utilización y tiempo libre.

## 08 - Costos: estimación, reservas y línea base

**Conceptos clave**
- Estimación bottom up: actividad (personal, materiales, equipos, licencias) → entregable → fase → total.
- Personal = tarifa × horas (40 h × Q150 + Q2,500 + Q1,000 = Q9,500).
- Reserva de contingencia: riesgos conocidos, tras el análisis de riesgos, % de la actividad (ej. 5 %), el equipo la usa sin autorización.
- Reserva de gestión: lo desconocido, 5 %–10 % de la línea base, requiere autorización.
- Línea base = estimaciones + contingencia; presupuesto = línea base + reserva de gestión; la línea base solo cambia con control de cambios.
- Financiamiento: exportar tareas y fechas → costo y modo de pago (inicio, cierre, acumulado) → ordenar y acumular → curva de costo.
- Caso: Q50,000 + 5 % = Q52,500 de línea base; + 5 % = Q55,125 de presupuesto.

**Reglas para un producto de software**
- Estima el costo del MVP de abajo hacia arriba, incluyendo licencias y servicios.
- Separa la reserva de contingencia (riesgos identificados) de la reserva de gestión (5–10 % de la línea base, con autorización).
- No modifiques la línea base de costos sin una solicitud de cambio aprobada.

**Artefactos sugeridos**
- Hoja de costos bottom up.
- Cálculo línea base → presupuesto.
- Curva de costo acumulado y requisitos de financiamiento.

## 09 - Riesgos: análisis cualitativo-cuantitativo y respuestas

**Conceptos clave**
- Riesgo = evento o condición incierta que afecta tiempo, costo, alcance o calidad; amenaza (→ problema) u oportunidad (→ beneficio); si ya ocurrió es un issue.
- Redacción: «Si <evento incierto> ocurre, la tarea puede <impacto>»; incorrecto: «existe el riesgo de terminar tarde».
- Cualitativo: probabilidad (nunca 0) e impacto en escala acordada; cuantitativo: días y dinero, coherente con el cualitativo.
- Calificación P × I (escala 1–5): bajo 1–3, moderado 4–6, alto 8–12, extremo 15–25; las oportunidades llevan signo negativo; risk score = suma de amenazas − oportunidades (20 + 9 + 4 − 6 = 27).
- Respuestas a amenazas: escalar, evitar, transferir (seguro, proveedor), mitigar, aceptar (activa con contingencia o pasiva); a oportunidades: explotar, mejorar, compartir, escalar, aceptar.
- Riesgo residual (queda tras mitigar) y secundario (nuevo, causado por la mitigación); no se responde a todo; cada riesgo tiene un dueño.

**Reglas para un producto de software**
- Redacta cada riesgo con la forma «Si <causa>, <tarea> puede <impacto>».
- Califica cada riesgo con P × I en una escala acordada, asigna una categoría y calcula el risk score del proyecto.
- Asigna a cada riesgo una estrategia de respuesta y un dueño, y registra los riesgos residuales y secundarios.
- No respondas a un riesgo cuando la respuesta cueste más que su impacto; acéptalo de forma explícita.

**Artefactos sugeridos**
- Registro de riesgos con P, I, P × I, categoría, respuesta y dueño.
- Cálculo del risk score antes y después de mitigar (14 → 6).

## 10 - Ejecución, calidad, adquisiciones y cierre

**Conceptos clave**
- El monitoreo y control acompaña a la ejecución: mide el desempeño y evalúa los cambios.
- Calidad: planificar (estándares, métricas y cómo se demostrará el cumplimiento) → gestionar (aseguramiento; reporte de calidad) → controlar (medir, inspeccionar, analizar, corregir; mediciones y solicitudes de cambio).
- Métrica de calidad = un atributo + cómo se verificará; ejemplos: % de tareas a tiempo, tasa de fallas, número de defectos, tiempo de inactividad, errores por línea de código, satisfacción del cliente.
- Estrategia de adquisiciones: hacer o comprar, proveedores preferidos, tipos de contrato, cronograma e hitos de adquisiciones.
- Documentos: ejecución (entregables, datos de desempeño, reportes de calidad, lecciones aprendidas, registro de issues); monitoreo y control (desempeño, mediciones de calidad, solicitudes de cambio, pronósticos, entregables aceptados); cierre (informe final).

**Reglas para un producto de software**
- Define cada métrica de calidad con su atributo, su forma de verificación y su objetivo (p. ej., defectos por entregable, tiempo de inactividad).
- Separa la ejecución de pruebas y auditorías (gestionar) de la inspección y corrección de defectos (controlar), y genera un reporte de cada una.
- Documenta un análisis hacer o comprar para cada componente o servicio externo.
- Cierra con un informe final que incluya las lecciones aprendidas.

**Artefactos sugeridos**
- Plan de calidad con métricas.
- Análisis hacer o comprar.
- Registro de issues, lecciones aprendidas e informe final.

## Aplicación al MVP
1. Define el alcance del MVP con un enunciado (entregables, criterios de aceptación medibles y exclusiones explícitas) y una EDT de entregables.
2. Mantén una matriz de trazabilidad requisito ↔ entregable ↔ criterio de aceptación; ningún requisito sin entregable ni entregable sin requisito.
3. Evalúa cada cambio de alcance con la triple restricción; rechaza más alcance sin más tiempo o más costo.
4. Lleva un registro de riesgos con la redacción «Si… puede…», P × I, categoría, respuesta, dueño y risk score.
5. Estima con PERT (O + 4M + P)/6, arma el diagrama de red y vigila la ruta crítica y las holguras.
6. Asigna RACI con exactamente un A y al menos un R por entregable; no sobreasignes a nadie.
7. Define métricas de calidad verificables (defectos, tasa de fallas, tiempo de inactividad) con su forma de medición.
8. Presupuesta de abajo hacia arriba, con reserva de contingencia y reserva de gestión del 5–10 % separadas.
9. Documenta el análisis hacer o comprar para cada servicio externo o componente de terceros.
