# Business case completo (45 min, antes de implementar; se actualiza al final)

Documento formal en español, en Word (`.docx`) y PDF, para presentar el caso ante un comité
(examen privado). Defiende con números una decisión de inversión: **qué se recomienda hacer,
cuánto cuesta, qué devuelve, qué riesgos tiene y cómo se ejecuta**. Se apoya en lo que se
implementó (repo, diagramas, pruebas y capturas) como prueba de factibilidad.

Fuentes por sección: los resúmenes de `MV/references/resumenes/` (cita `[Curso NN]` en el
borrador; en el documento final se convierten en referencias APA al final, ver «Citas»).

## Versión 1 (diseño) y versión final

- **v1, antes de implementar.** Sale del caso, el CONTRATO y los diagramas del agente D. Fija la tesis
  del documento: problema cuantificado, solución, finanzas, riesgos, plan y KPIs con meta.
  Todo dato que solo existe al implementar va como `[pendiente: qué dato y de dónde sale]`;
  por ejemplo, `[pendiente: p95 de POST /api/pedidos medido en la prueba de carga]`. Nunca se
  inventa.
  **Solo** es `[pendiente: …]` lo que la implementación va a medir. Un dato externo que nadie
  va a medir hoy (presupuesto real de TI, aprobación de un DPO, inventario real de
  aplicaciones) no es pendiente: es un **supuesto** con una estimación conservadora y su fuente
  o razonamiento, en la tabla de supuestos. Si no, el documento nunca llega a 0 avisos.
- **Final, al cierre.** Se reemplazan todos los `[pendiente: …]` con lo medido (`REPORTE.md`,
  `/metrics`, pruebas), se agregan las capturas reales y los diagramas
  corregidos, y se ajusta lo que la implementación cambió. Si una meta no se logró, el
  documento lo dice y explica cómo se alcanzaría; no se ajusta el dato. Se entrega con 0 avisos.

## Formato (lo aplica `construir_documento.py`; tú solo escribes Markdown)

- Portada: logo de la UNIS **a color** centrado, Universidad del Istmo, Facultad de Ingeniería, Ingeniería
  en Sistemas y Ciencias de la Computación, título de la solución (sin rótulo «Business case»), subtítulo,
  caso, autor, carné, lugar y fecha. Datos en `SK/assets/autor.json`; **no los escribas en el
  Markdown**.
- Tamaño carta, márgenes de 2,54 cm, Times New Roman 12, interlineado 1,5, justificado; títulos
  numerados (1, 1.1, 1.1.1); tablas y figuras numeradas con título arriba y nota abajo (APA 7);
  índice automático; encabezado con el título corto y número de página.
- Extensión orientativa: **35–55 páginas** sin anexos (≈ 9 000–14 000 palabras), con el capítulo de diseño técnico. Prosa
  profesional, en tercera persona o impersonal, sin viñetas sueltas sin explicar: cada tabla y
  figura se introduce y se interpreta en el texto («Como muestra la Tabla 5, …»).
- Saltos de página: cada sección de nivel 1 empieza en página nueva y las tablas cortas
  (≤ 15 filas) nunca se parten (pasan enteras a la página siguiente con su título y su nota); en las largas el encabezado aparece una sola vez (no se repite en la página siguiente).
  `[[SALTO]]` solo hace falta antes de una **subsección** (nunca antes de un título de nivel 1, que ya
  empieza página; el generador ignora los saltos que dejarían una página en blanco). Ponlo antes de una subsección que conviene leer de corrido (los indicadores
  financieros, los escenarios, el registro de riesgos, la RACI) o antes de una figura grande, para
  que no quede un título solo al pie de una página.
- Markdown admitido: ver el encabezado de `construir_documento.py`. Usa `{-}` en los títulos sin
  número (Resumen ejecutivo, Referencias, Anexos).

## Estructura obligatoria

`[[INDICE]]` va al principio. Cada sección indica sus fuentes.

| # | Sección | Qué debe contener | Fuentes |
|---|---|---|---|
| — | **Resumen ejecutivo** {-} (1–1,5 págs., se escribe al final) | Problema en cifras, solución, inversión total, VPN, TIR, B/C, recuperación, riesgos principales y **recomendación explícita** (aprobar / aprobar con condiciones / no aprobar) | Todo el documento |
| 1 | **Introducción** | Propósito del documento, alcance del análisis, metodología (cómo se estimó: supuestos, fuentes, MVP/implementación como prueba) | Admin. empresas de TI 03 (estructura del business case) |
| 2 | **Contexto y situación actual** | Organización, procesos actuales, sistemas heredados, interesados; **PESTEL** y **FODA** en tablas; realidad del mercado (si aplica Guatemala/LatAm: Emprendimiento y Realidad Guatemalteca) | Planeación Estratégica 04; Emprendimiento 01–03; Teoría general de sistemas |
| 3 | **Problema y oportunidad** | Problemas del caso cuantificados (línea base con supuestos explícitos: horas, costos, tiempos de espera, incidentes), causas raíz (árbol de problemas en tabla), costo de no hacer nada | Caso; Métricas y Simulación (colas M/M/c para tiempos de espera) |
| 4 | **Objetivos** | Objetivo general; específicos **SMART**; alineación estratégica (misión/visión); **OKR** y/o **BSC** con 4 perspectivas | Planeación Estratégica 03, 07 |
| 5 | **Alcance** | Incluye / excluye, supuestos, restricciones (regulación, presupuesto, tiempo), interesados con matriz poder-interés | Elaboración de Proyectos 1 03–04 |
| 6 | **Alternativas evaluadas** | Mínimo 3: **no hacer nada**, comprar/SaaS o adaptar, construir (la propuesta); matriz ponderada de criterios (costo, tiempo, riesgo, ajuste, escalabilidad) y **VP de cada alternativa** a la TMAR; decisión de portafolio (6 R: retain, replace, rationalize, refactor, renew, retire) por sistema heredado | Ingeniería Económica 08–10; Admin. TI 03 |
| 7 | **Solución propuesta** | **Desarrollo completo de la solución a nivel de arquitectura e infraestructura** (subsecciones 7.1–7.8 de «Nivel de detalle»): propuesta de valor y canvas, arquitectura lógica, capacidades por módulo, datos e integración (estándares del sector, p. ej. HL7/FHIR, ISO 20022, EDI), infraestructura y red, seguridad, continuidad y **factibilidad demostrada** con resultados medidos, sin archivos ni código | Arquitectura de sistemas; Análisis y Diseño; Tecnología IP; Redes de Telecomunicaciones; Planeación 05; CONTRATO, diagramas y REPORTE del proyecto |
| 8 | **Diseño técnico de la solución** | **Todo lo que cubría el HTML de arquitectura**, a nivel de arquitectura e infraestructura y sin archivos ni código (detalle en «Capítulo de diseño técnico»): recorrido de punta a punta, componentes, datos, servicios y patrones, experiencia de usuario, infraestructura y despliegue, **red** (topología física estilo Packet Tracer con flujos, WAN, **tabla VLSM** de `vlsm_tabla.py` y ACL), IoT y simulación, ITIL, seguridad, cobertura del caso y de los cursos. Cada subsección con su figura o tabla | Todos los cursos técnicos; diagramas del agente D; CONTRATO |
| 9 | **Análisis financiero** | Supuestos (tabla con fuente de cada cifra), TMAR (WACC si hay estructura de capital), inversión (CAPEX), costos de operación fijos y variables (OPEX, con su variable), beneficios cuantificados (ahorros, ingresos, costos evitados), **flujo de caja**, VPN, TIR, B/C, recuperación simple y descontada, **sensibilidad**, **escenarios** y punto de quiebre. **Todas las tablas salen de `finanzas.py`**; no escribas cifras a mano | Ingeniería Económica 03–12; Admin. TI 05 (gestión financiera de servicios) |
| 10 | **Análisis de riesgos** | Registro de riesgos (≥ 10): probabilidad, impacto, **exposición = P × I**, respuesta (evitar, transferir, mitigar, aceptar), dueño; riesgos de seguridad cuantificados con **SLE, ARO y ALE**; riesgos de proyecto, operación, adopción, regulatorios y éticos | Riesgos 07–09; Elaboración de Proyectos 1 09; Admin. TI 03 |
| 11 | **Cumplimiento normativo y ética** | Normas que aplican al caso según su rubro y países (p. ej. GDPR, HIPAA, PCI DSS, SOX, ley local de protección de datos, ISO 27001) → control → dónde se implementa; privacidad (consentimiento, anonimización, derechos del titular); ética y sesgos si hay IA (comité, explicabilidad, métricas de equidad) | Riesgos 04; Seguridad; Inteligencia Artificial; Factor Humano 08 |
| 12 | **Plan de implementación** | Metodología (híbrida: predictivo para la fase de infraestructura y Scrum para el producto), **EDT** en tabla, cronograma por fases con hitos y **ruta crítica**, presupuesto por fase, equipo y **matriz RACI**, criterios de salida de cada fase, plan de migración progresiva si hay heredados | Elaboración de Proyectos 1 04–08; Proyectos 2 05–08 |
| 13 | **Gestión del cambio y factor humano** | Impacto por grupo de interesados, plan de capacitación (por rol, horas, modalidad), comunicación, manejo de la resistencia, indicadores de adopción, bienestar del personal | Factor Humano 05–07; Software de colaboración |
| 14 | **Operación y gobierno de TI** | Catálogo de servicios (utility y warranty), SLA/OLA/contratos de soporte, gestión de incidentes, continuidad y DRP (**RTO/RPO**), observabilidad, ciberseguridad operativa | Admin. TI 01–07; Seguridad; Tecnología IP |
| 15 | **Indicadores de éxito** | KPIs con línea base, meta, frecuencia, fuente y responsable; cómo se medirán en la plataforma (endpoints o paneles reales del proyecto) | Métricas, Modelación y Simulación; Planeación 07 |
| 16 | **Conclusiones y recomendación** | Decisión justificada con los indicadores, condiciones para aprobar, próximos pasos inmediatos (30-60-90 días) | Todo |
| — | **Referencias** {-} | APA 7: bibliografía de los cursos (libros y normas citadas en los resúmenes) y las normas aplicables | Ver «Citas» |
| — | **Anexos** {-} | A. Trazabilidad requerimiento → capacidad → cómo se comprobó (tabla, sin rutas). B. Supuestos financieros completos. C. Capturas del sistema y diagramas restantes (ER, estados, WAN). D. Enlace al repositorio privado; puertos, accesos y cómo correr el sistema | Proyecto |

## Gráficos antes que tablas

Un comité entiende un gráfico en segundos y una tabla en minutos. Por eso:
- **Explica con gráficos variados** (`SK/scripts/graficos.py`, una especificación JSON por gráfico en
  `OUT/business-case/graficos/`). Las tablas quedan solo para lo que se lee fila por fila:
  supuestos, VLSM, ACL, registro de riesgos resumido, normas → control.

| Qué se quiere mostrar | Gráfico (`tipo`) |
|---|---|
| Flujo de caja y acumulado | `barras` con `linea` (lo genera `finanzas.py --graficos`) |
| De la inversión al VPN | `cascada` (puente de valor; lo genera `finanzas.py`) |
| Sensibilidad | `tornado` (lo genera `finanzas.py`) |
| Escenarios o alternativas por VP | `barras` |
| Comparar alternativas por criterio | `radar` |
| Composición (inversión por fase, costos por rubro) | `dona` o `barras` apiladas |
| Tendencias (demanda, merma, adopción, KPI vs. meta) | `lineas` (con `area`) |
| Cronograma e hitos | `gantt` |
| Problemas o beneficios por tamaño | `barras` horizontales |

- **Una matriz se dibuja como matriz**, nunca como tabla:
  - riesgos → `matriz_riesgo` (cuadrícula 5 × 5 de calor con los riesgos ubicados);
  - poder-interés y otras de 2 × 2 → `cuadrantes`;
  - FODA → `foda`;
  - responsabilidades → `raci` (letras R/A/C/I en colores).
  
  `construir_documento.py` avisa si encuentra una «matriz» en tabla o si hay más tablas que figuras.
- **Orientación:** un gráfico o diagrama ancho (≥ 1,6:1, como el Gantt o la WAN) va solo en una
  **página horizontal**, de forma automática. Fuérzalo con `![…](img/x.png){horizontal}` o
  evítalo con `{vertical}`. Una tabla ancha puede ir horizontal con `Tabla: título {horizontal}`.
  El título de sección que queda justo antes viaja con ella.
- Cada gráfico se presenta en el texto antes de aparecer y se interpreta después: qué muestra y
  qué decisión apoya.
- **No achiques las figuras para ahorrar páginas**: el texto de un gráfico debe leerse a ≥ 9 pt.
  Deja el ancho por defecto (16 cm). `construir_documento.py` no baja de 15 cm un gráfico ancho
  ni de 12,5 cm uno cuadrado; para ahorrar páginas, resume texto o pasa detalle a los anexos.

## Nivel de detalle: arquitectura e infraestructura, no código

El lector es un comité, no un desarrollador:
- **Nunca** menciones archivos, carpetas, rutas, nombres de pruebas, funciones, endpoints ni
  comandos (`backend/…`, `test_…`, `POST /api/…`, `make smoke`). Di qué hace el componente y
  qué se comprobó: «la API de pedidos», «las pruebas de extremo a extremo del flujo de
  reposición (21 de 21 aprobadas)».
- El código vive en el repositorio. El anexo D solo da el enlace, cómo correr el sistema y los
  accesos.
- `construir_documento.py` avisa si el cuerpo menciona más de 3 archivos, rutas o pruebas.

**La sección 7 desarrolla la solución** (con la 8, de diseño técnico, y la 9, financiera, son las más largas):
- 7.1 visión y propuesta de valor (Value Proposition Canvas y Business Model Canvas);
- 7.2 **arquitectura lógica**: capas y componentes, qué hace cada uno y por qué ese estilo
  (microservicios, eventos, capas), con su diagrama;
- 7.3 **capacidades funcionales**: un párrafo por módulo de negocio (qué problema del caso
  resuelve, cómo funciona a alto nivel, qué decide o automatiza, qué indicador mueve);
- 7.4 **datos e integración**: modelo de datos a alto nivel, plataforma de datos, integración
  con sistemas heredados y terceros (estándares del sector, eventos, API), calidad y gobierno
  del dato;
- 7.5 **infraestructura**: nube y regiones, sedes y borde (edge/IoT), **red** (topología WAN y
  de la sede tipo, segmentación por VLAN, VPN y SD-WAN, con sus figuras), contenedores y
  orquestación, entornos;
- 7.6 seguridad por diseño (identidad, cifrado, segmentación, auditoría) y cumplimiento;
- 7.7 escalabilidad, disponibilidad y continuidad (réplicas, RTO/RPO, observabilidad);
- 7.8 **factibilidad demostrada**: qué del prototipo funcional lo prueba, con los resultados
  medidos (sin nombres de archivos).

## Capítulo de diseño técnico (sección 8: todo lo que cubría el HTML)

Esta skill no entrega el HTML de mvp-videos: su contenido completo vive aquí, explicado para el
comité, con figuras del agente D y tablas calculadas. Una subsección por tema, cada una con su
figura o tabla y un párrafo que la interpreta:

| Subsección | Contenido | Figura o tabla |
|---|---|---|
| 8.1 Recorrido de punta a punta | El hilo conductor paso a paso: qué pasa, en qué componente y qué dato viaja | Secuencia UML del hilo conductor |
| 8.2 Arquitectura de componentes | Estilo arquitectónico y por qué; componentes y cómo se comunican; las 5 decisiones clave (ADR resumidas) | Componentes (C4) y mapa de arquitectura |
| 8.3 Modelo de datos | Entidades principales, relaciones, integridad (claves, restricciones, borrado), transacciones, retención y respaldo | ER |
| 8.4 Servicios y patrones | Capas del backend, servicios por módulo (qué ofrece cada uno, sin rutas), autenticación y roles, patrones de diseño con el problema que resuelven | Clases con patrones; secuencia de autenticación |
| 8.5 Experiencia de usuario | Pantallas por rol, navegación, estados de cada vista, accesibilidad e idiomas | Actividad de navegación; capturas |
| 8.6 Infraestructura y despliegue | Contenedores y redes, entornos, CI/CD, observabilidad, respaldo y recuperación (RTO/RPO) | Despliegue; tabla DRP |
| 8.7 Red | Sede tipo: equipos, VLAN, enlaces y flujos; WAN entre sedes, nube y VPN/SD-WAN; direccionamiento; reglas de acceso; puertos de servicio | **Topología física estilo Packet Tracer** con flujos; topología WAN; **tabla VLSM** (`python3 -I SK/scripts/vlsm_tabla.py <bloque> "<subred>:<hosts>,…"`); tabla de ACL (permitir/denegar) |
| 8.8 IoT y simulación | Flota de dispositivos (tipo, cantidad, qué mide, rango, frecuencia), cómo se simula y qué fallas se pueden provocar | Tabla de la flota |
| 8.9 Gestión de servicios (ITIL) | Catálogo (utility y warranty), SLA/OLA/contratos de soporte, ciclo del incidente | Actividad ITIL; estados del incidente |
| 8.10 Seguridad | Norma → control → componente; OWASP Top 10 | Tablas |
| 8.11 Cobertura | Cada requerimiento del caso → capacidad → estado (Implementado, Simulado, Mock) y cada curso → qué aportó | Tablas |

Los puertos y accesos (usuarios de la demo, clave `123456`) van en el anexo D, no aquí.

## Reglas de contenido

1. **Coherencia numérica.** Inversión, VPN, TIR, B/C y recuperación aparecen igual en el
   resumen ejecutivo, en la sección 8 y en las conclusiones. Se copian de `finanzas.md` /
   `finanzas.json`. Al final: `grep` de cada cifra en el documento.
2. **Supuestos explícitos y defendibles.** Cada beneficio dice de dónde sale («reducir 20 % el
   tiempo de espera según el modelo M/M/c con λ = 12/h y c = 4; 1 h de operador = USD 18»).
   Prefiere estimaciones conservadoras y dilo. Nunca inventes fuentes ni estudios.
3. **Viable con margen**, pero honesto: si el VPN base es negativo, ajusta el alcance (por fases,
   menos unidades o mercados al inicio) o recomienda no aprobar; no fuerces los números.
4. **Moneda y horizonte**: la del caso (o USD si es multinacional; GTQ si es Guatemala), horizonte
   de 5 años salvo que el caso diga otro, TMAR justificada (WACC o tasa corporativa + prima de
   riesgo).
5. **Conecta con lo construido**, sin código: cada capacidad de la sección 7 dice qué se
   comprobó y con qué resultado; las capturas son figuras con título; los indicadores de la
   sección 14 se miden en la plataforma (di en qué panel o reporte, no en qué endpoint).
6. **Sin relleno**: nada de «en la actualidad, la tecnología…». Cada párrafo aporta un dato, una
   decisión o un argumento.
7. **Citas**: en el texto, autor-fecha (APA 7) para libros y normas; los cursos se citan como
   material de curso: «(UNIS, Ingeniería Económica, 2024)». No cites URLs que no verificaste.

## Reparto entre agentes (v1: 25 min de escritura en paralelo)

Cada agente escribe **su archivo** `OUT/business-case/secciones/NN-<id>.md` (solo sus títulos de
nivel 1 y lo que cuelga de ellos) y lee: el caso, `OUT/CONTRATO.md`, este archivo y los
resúmenes de sus fuentes (al cierre, también `OUT/REPORTE.md` y las pruebas).

| Agente | Secciones | Además |
|---|---|---|
| B1 Estrategia | 1, 2, 3, 4, 5 | Línea base cuantificada del problema (problemas por tamaño en `barras` horizontales); FODA como `foda`; PESTEL breve; OKR/BSC |
| B2 Finanzas | 6, 9 | Escribe `OUT/business-case/supuestos.json`, corre `finanzas.py … --graficos OUT/business-case/graficos` (flujo, puente de valor, sensibilidad y escenarios como gráficos) y pega solo las tablas imprescindibles (supuestos e indicadores); VP de cada alternativa con el mismo script (un JSON por alternativa) |
| B3 Solución y operación | 7, 14, 15 | Figuras: los diagramas exportados en `OUT/business-case/img/diagrama-*.png` (ver `img/diagramas.json`): casos de uso, componentes, clases, secuencia, despliegue y **topología física de red** en la sección 7; actividad ITIL en la 13. Más 2–3 capturas del sistema |
| B5 Diseño técnico | 8 (todo lo que cubría el HTML) | Usa las figuras del agente D (`img/diagramas.json`), corre `vlsm_tabla.py` para la tabla VLSM y escribe 8.1–8.11 según «Capítulo de diseño técnico» |
| B4 Riesgo y ejecución | 10, 11, 12, 13 | Matriz de calor de riesgos (`matriz_riesgo`) más un registro corto con ALE; EDT; cronograma como `gantt`; RACI como `raci`; poder-interés como `cuadrantes`; capacitación |

Tú (el agente principal): resumen ejecutivo, 16, referencias y anexos; unir
(`cat secciones/*.md > business-case.md` con `[[INDICE]]` al inicio), construir, revisar y
publicar.
