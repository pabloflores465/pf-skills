# Reglas para el MVP: las 28 aplicaciones, una por curso

Extraído de la sección «Aplicación al MVP» de cada `resumenes/<curso>.md`. Para ver el detalle
de un video, ve a `resumenes/<curso>.md`. Para el contenido literal (tablas, fórmulas y
código), ve a `cursos/<curso>.md`.

## Administración de empresas de tecnología
1. Definir un SLA medible: disponibilidad objetivo, ventana de mantenimiento declarada, tiempos por prioridad (P1 2 h, P2 8 h, P3 48 h) y tiempo de respuesta ≤ 2 s con usuarios concurrentes máximos.
2. Especificar utility y warranty de cada funcionalidad principal; no lanzar sin cubrir disponibilidad, capacidad, continuidad y seguridad.
3. Pasar todo cambio por solicitud → impacto → aprobación → riesgos → aplicar, y registrarlo en una base de datos de cambios y configuraciones.
4. Probar y validar cada release antes de liberarla, y monitorear incidentes en operación.
5. Documentar PBA y perfiles de usuario y dimensionar la capacidad para la carga pico por hora.
6. Llevar un registro de riesgos con exposición = probabilidad × impacto y revisiones periódicas.
7. Mantener un catálogo de servicios único y simple (KISS) con vista de negocio separada de la técnica.
8. Justificar el MVP con un business case: costos de capital vs operativos, beneficio neto y razón B/C > 1.
9. Recoger retroalimentación (encuestas) e incorporarla al plan de mejora continua.

## Análisis y Administración de Riesgos
1. Aplicar control de acceso por rol y mostrar solo los datos necesarios (confidencialidad).
2. Registrar en bitácora de auditoría toda modificación de datos críticos y proteger la integridad con hashes o firmas.
3. Fijar un objetivo de disponibilidad (ej. 99.9 % ≈ 8.76 h/año) y respaldarlo con backups verificados y plan de recuperación.
4. Separar funciones en operaciones críticas: quien inicia no puede aprobar.
5. Revocar de inmediato todos los accesos y sesiones de un usuario dado de baja.
6. Si se procesan tarjetas, enmascarar todo excepto los últimos 4 dígitos y cifrar en reposo y en tránsito (PCI DSS); si hay usuarios europeos, cumplir GDPR.
7. Mantener un registro de riesgos (activo, amenaza, vulnerabilidad, protección) priorizado por severidad, frecuencia y probabilidad.
8. Justificar cada control con ALE antes − ALE después − costo > 0 y asignar una respuesta (reducir, asignar, evitar, aceptar).
9. Exigir SLA con métricas y penalización a los proveedores de hosting.

## Análisis, Diseño y Fabricación de sistemas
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

## Arquitectura de sistemas comportamiento y optimización
1. Escribir menos de 10 controladores arquitectónicos como escenarios de calidad de 6 partes con medida numérica, y validarlos con una matriz escenario → módulo → estado.
2. Mantener el nivel de arquitectura acorde al MVP (sin sobrediseño): monolito en capas presentación/negocio/datos, y microservicios solo si hay despliegue independiente justificado.
3. API REST sin estado como contrato único: recursos en plural, POST→201, GET/PUT/DELETE, códigos 400/403/404/500 correctos, sesión en token del cliente.
4. Aplicar el checklist de seguridad: consultas parametrizadas (SQLi), escape de salida (XSS), autorización por recurso (referencias directas), protección CSRF, sesión protegida y configuración mantenida.
5. Pipeline CI/CD con GitHub/Jenkins o equivalente: cada commit compila y ejecuta pruebas; merge bloqueado si fallan revisión, unit tests o SonarQube; ambientes dev, UAT y producción.
6. Empaquetar en Docker una imagen única promovida entre ambientes.
7. Tareas lentas (correos, reportes) en cola de trabajos asíncrona; resultados costosos en caché; estáticos en CDN.
8. Suite de pruebas unitarias, humo, funcionales, regresión (revisada cada sprint) e integración; prueba de estrés con JMeter y medición con PageSpeed Insights.
9. Integraciones externas: eventos + API con colas y reintentos para tiempo real; ETL con validación de datos para lotes; documentar las API.
10. Registrar un RCA de 5 pasos por incidente en producción.

## Circuitos eléctricos 1
- El curso no aplica a un producto de software genérico: trata análisis de circuitos eléctricos (Kirchhoff, transitorios, fasores, potencia, resonancia, cuadripolos, dB), sin contenido sobre arquitectura, datos, seguridad ni procesos de software. Además, todo el curso proviene del programa y de conocimiento general, no de diapositivas de clase.
- Solo si el MVP es una herramienta de cálculo o simulación eléctrica, en orden de prioridad:
  1. Validar cada resultado con invariantes físicos como pruebas automáticas: balance de potencia, KCL/KVL y S² = P² + Q².
  2. Usar los casos resueltos del curso como casos de prueba con valores esperados (p. ej. I₁ = 2.73 A, τ = 1 s → 7.59 V, Z = 36.06∠33.69° Ω, P_max = 9 W).
  3. Manejar números complejos con salida en forma rectangular y polar.
  4. Clasificar respuestas RLC comparando α con ω₀ y declarar el estado estable a 5τ.
  5. Aplicar las fórmulas de dB correctas (10·log potencia, 20·log voltaje; dBm referido a 1 mW).

## Circuitos Eléctricos 2
- El curso no aplica a un producto de software genérico: trata trifásica, transitorios, Laplace, estabilidad, filtros, cuadripolos, op-amps y Fourier, sin contenido de arquitectura, datos, seguridad ni procesos de software. La única parte transferible es la lógica booleana del video 01.
- En orden de prioridad:
  1. (Cualquier MVP) Para reglas de negocio con varias condiciones booleanas, escribir la tabla de verdad, simplificarla (SOP/Karnaugh) y cubrir todas las combinaciones con una prueba parametrizada.
  2. (Cualquier MVP) Excluir y probar las combinaciones de entrada prohibidas o inválidas.
  3. (Solo MVP de cálculo eléctrico) Usar los casos resueltos como pruebas con valores esperados (p. ej. 120 V → 208 V, Q_C ≈ 42.1 kVAR, V_on = 30 V, H(0) = 6, THD ≈ 41 %).
  4. (Solo MVP de cálculo eléctrico) Verificar invariantes: suma de corrientes = 0 en 3 hilos, S² = P² + Q², estabilidad solo con todos los polos en Re < 0.
  5. (Solo MVP de cálculo eléctrico) Modelar límites físicos: saturación del op-amp en ±V_cc y número de armónicos usado en el THD.

## Curso Libre Configuración 2
El curso es de estadística y ciencia de datos; aplica al MVP solo si el producto genera números aleatorios, mide rendimiento o incluye modelos predictivos. Por prioridad:
1. Genera tokens, secretos de máquina y claves de producción con un CSPRNG (las claves de demo son `123456`); nunca uses Mersenne Twister ni LCG para seguridad.
2. Define los objetivos de latencia como probabilidad de cola (P(latencia > umbral)) y modela la carga de peticiones como Poisson(λ).
3. Reporta las métricas de rendimiento promediadas con su error estándar σ/√n y al menos 30 muestras.
4. Fija y registra las semillas en pruebas, simulaciones y experimentos para que sean reproducibles.
5. Si hay un clasificador: umbral elegido por costo de errores, con matriz de confusión, precisión, recall, F1 y AUC; nunca solo exactitud con clases desbalanceadas.
6. Evita la fuga de datos: preprocesa dentro de cada bloque de CV, usa el conjunto de prueba una sola vez y valida con datos futuros en series temporales.
7. Si hay regresión: estandariza, regulariza (λ por CV) y documenta el diagnóstico de supuestos (residuos, VIF).
8. Si hay segmentación de usuarios: k-means con k elegido por codo y silueta; reduce la dimensión con PCA calculado por SVD.

## Elaboración de Proyectos 1
1. Define el alcance del MVP con un enunciado (entregables, criterios de aceptación medibles y exclusiones explícitas) y una EDT de entregables.
2. Mantén una matriz de trazabilidad requisito ↔ entregable ↔ criterio de aceptación; ningún requisito sin entregable ni entregable sin requisito.
3. Evalúa cada cambio de alcance con la triple restricción; rechaza más alcance sin más tiempo o más costo.
4. Lleva un registro de riesgos con la redacción «Si… puede…», P × I, categoría, respuesta, dueño y risk score.
5. Estima con PERT (O + 4M + P)/6, arma el diagrama de red y vigila la ruta crítica y las holguras.
6. Asigna RACI con exactamente un A y al menos un R por entregable; no sobreasignes a nadie.
7. Define métricas de calidad verificables (defectos, tasa de fallas, tiempo de inactividad) con su forma de medición.
8. Presupuesta de abajo hacia arriba, con reserva de contingencia y reserva de gestión del 5–10 % separadas.
9. Documenta el análisis hacer o comprar para cada servicio externo o componente de terceros.

## Elaboración de Proyectos 2
1. Elige el ciclo de vida con las 5 dimensiones y la matriz de Stacey; para un MVP con requisitos ambiguos usa ágil y, para desplegar, un procedimiento predictivo (híbrido).
2. Configura integración continua con pruebas unitarias, smoke, de regresión y end to end, que se ejecuten en cada integración.
3. Escribe las historias como «Como… quiero… para…» con criterios de aceptación verificables, y conviértelos en pruebas de aceptación (ATDD/BDD) antes de programar.
4. Mantén un backlog priorizado por valor con un único Product Owner y una Definición de Terminado escrita.
5. Entrega software funcionando cada 2 semanas a 2 meses y mide el progreso por funcionalidad terminada, no por horas.
6. Limita el WIP por columna y mide el lead time y la tasa de entrega; usa el burndown diario para detectar atrasos.
7. Haz un spike con time-box antes de estimar trabajo con APIs o tecnologías desconocidas.
8. Integra a los proveedores externos con hitos definidos y documenta lo que exija la regulación del sector.
9. Haz una retrospectiva tras cada entrega, con pocas acciones y sin culpables.

## Emprendimiento y Realidad Guatemalteca
Los videos 01–03 (historia, sistemas económicos, indicadores del país) no aplican al software: son contexto socioeconómico que sirve para el caso de negocio, no para decisiones técnicas. Los videos 04–07 sí aplican:
1. Formula la hipótesis del cliente y la métrica que la valida antes de construir; construye solo lo mínimo para probarla.
2. Valida el problema con entrevistas al estilo The Mom Test (hechos pasados, no opiniones) antes de programar funcionalidades.
3. Instrumenta el embudo AARRR desde el primer release, con eventos para adquisición, activación, retención, referencia e ingresos.
4. Define criterios explícitos de persistir o pivotar basados en datos (p. ej., recompra semanal, disposición a pagar).
5. Completa el Business Model Canvas y la matriz ERIC para decidir qué funcionalidades entran al MVP y cuáles se eliminan.
6. Ataca primero la etapa del embudo con mayor caída mediante experimentos con métrica de éxito definida.
7. Desarrolla en sprints de 1 a 4 semanas (o Kanban con WIP) con backlog priorizado por un Product Owner.
8. Registra las métricas de tracción reales (clientes, ventas, crecimiento) para el pitch y prioriza una arquitectura cuyos costos no crezcan al ritmo de los usuarios.

## Factor Humano
El curso trata gestión de personas, no ingeniería de software; aplica solo si el MVP gestiona personal o como norma del equipo. Prioridades:
1. No liberar con defectos de seguridad conocidos; registrar la decisión y las alternativas evaluadas (video 08).
2. Si hay nómina o RR. HH.: parametrizar tasas legales de Guatemala (IGSS 4.83 %/10.67 %, horas extra +50 %, 15 días de vacaciones) y verificarlas con la ley vigente (video 04).
3. Calcular aguinaldo, bono 14 e indemnización con las reglas del curso y pruebas con el caso Q6,000 × 3 años = Q18,000 (video 04).
4. Implementar KPIs de personas con las fórmulas exactas: rotación, ausentismo, tiempo de contratación (video 04).
5. Modelar el flujo de contratación planeación → perfil → reclutamiento → selección → inducción, con hard/soft skills en el perfil (video 03).
6. Aplicar reglas sin discriminación: mismo puesto, mismas condiciones salariales (video 01).
7. Ofrecer encuestas de clima laboral y evaluación 360° si el alcance incluye desempeño (videos 02 y 06).
8. Para el equipo del MVP: objetivo común, criterios de revisión explícitos y feedback privado (videos 05 y 07).

## Fundamentos de Orden Social
El curso no aplica a un producto de software: es historia de las ideas y de las instituciones (Grecia, Roma, Edad Media), sin contenido técnico, de proceso ni de producto que se traduzca en requisitos, reglas o pruebas. A lo sumo deja analogías generales que no son verificables:
- Equilibrio de poderes (contrapesos de Roma) como idea de fondo para separar responsabilidades; el curso no la aplica a sistemas, así que no es requisito del MVP.
- No se derivan otras viñetas sin salir del contenido del archivo.

## Ingeniería Económica
1. Elaborar el business case del MVP con las 4 secciones del proyecto y decidir viabilidad con VP ≥ 0 a la TMAR en un horizonte explícito (video 12).
2. Clasificar costos del MVP (infraestructura, licencias, personal) en inversión, fijos y variables, indicando de qué depende cada variable (p. ej. usuarios activos) (video 12).
3. Fijar la TMAR con el WACC y evaluar decisiones de construir/comprar con VP, incluida la opción de no hacer nada (video 08).
4. Comparar servicios con contratos de distinta duración sobre el MCM o con valor anual; no usar payback como único criterio (video 09).
5. Proyectar ingresos y costos con tasas de crecimiento separadas (gradiente geométrico), manejando el caso i = g (video 07).
6. Elegir entre alternativas excluyentes con análisis incremental, no con la TIR individual más alta; verificar unicidad de la TIR (video 10).
7. En decisiones de reemplazo de componentes, ignorar costos hundidos y comparar VA de costos actuales (video 11).
8. Si el MVP incluye funciones financieras: implementar factores F/P, P/F, P/A, A/P, F/A, A/F, P/G, A/G y gradiente geométrico como funciones puras con pruebas sobre los valores del curso (videos 04-07).
9. Si el MVP muestra tasas: mostrar la efectiva anual junto a la nominal, indicando simple/compuesto y m (video 03).

## Inteligencia Artificial
Todo el curso proviene de conocimiento general (sin diapositivas); verificar con el catedrático. Aplica si el MVP incluye funciones de IA/ML o búsqueda.
1. Evaluar todo clasificador con matriz de confusión, precisión, recall y F1, no solo exactitud (video 04).
2. Separar datos de validación para elegir hiperparámetros (grado polinomial, λ, C, γ, k) y no seleccionar por ajuste en entrenamiento (videos 02, 03, 05, 08).
3. Estandarizar/normalizar variables antes de regularizar o agrupar (videos 03 y 08).
4. Aplicar defensas contra sobreajuste: regularización L2/L1, dropout o parada temprana (videos 03 y 07).
5. Para rutas u optimización con costos, usar A* con heurística admisible o costo uniforme, no BFS (video 01).
6. Hacer configurable el umbral de decisión de clasificadores (por defecto 0.5) (video 04).
7. Elegir la función de salida y pérdida acorde al problema: sigmoide/entropía cruzada binaria, softmax/entropía cruzada multiclase (video 07).
8. Incluir pruebas unitarias con los casos numéricos del curso (regresión R² = 0.98, métricas 0.85/0.80/0.67, P(B|A) ≈ 0.583, K-means J = 4) (videos 02, 04, 06, 08).

## Métricas, Modelación y Simulación de Sistemas
1. Dimensionar la capacidad del backend con teoría de colas: medir λ y μ y exigir ρ = λ/(s·μ) < 1 en el pico, con alerta antes de llegar a 1 (video 06).
2. Estimar latencia de colas de trabajos con W y Wq de M/M/1 y validar con la ley de Little sobre métricas observadas (video 06).
3. Diseñar pruebas de carga con llegadas Poisson/exponenciales, varias réplicas y estadísticas, no una corrida única (videos 03, 05).
4. En experimentos A/B o de rendimiento, comparar variantes en el mismo periodo y carga para evitar variables ocultas; definir factor, respuesta y duración mínima (videos 02, 07).
5. Modelar el dominio con entidades, atributos, estado y eventos que lo cambian antes del diseño de datos (videos 01, 02).
6. Fijar y registrar semillas de generadores aleatorios en simulaciones y pruebas (video 09).
7. Ajustar distribuciones de entrada a datos reales con bondad de ajuste (chi-cuadrado o K-S) antes de usarlas (video 09).
8. Verificar y validar cualquier modelo o pronóstico contra datos históricos antes de decidir con él, y documentarlo (videos 04, 07, 10).

## Planeación Estratégica
El curso es de gestión, no técnico; aplica al MVP como marco de producto y medición, no de implementación.
1. Define 1 objetivo trimestral con 3–5 KR medibles (valor inicial → meta) e instrumenta su medición en el producto.
2. Redacta la misión del producto con qué, para quién, dónde, cómo y para qué; puntúala ≥ 9/10.
3. Completa Value Proposition Canvas y mapea cada funcionalidad del MVP a una frustración o alegría del cliente.
4. Aplica ERIC al alcance: lista qué se elimina y reduce (costo) y qué se incrementa y crea (valor).
5. Elige una estrategia genérica de Porter explícita para evitar quedar "atascado en el medio".
6. Asigna un indicador por perspectiva del BSC (retención, tiempo de ciclo, ingresos, aprendizaje).
7. Valida con prototipo y piloto antes de escalar (embudo de innovación).
8. Incluye protección de datos como factor legal del PESTEL del producto.
9. Registra iniciativas deliberadas y emergentes por ciclo para medir el % deliberado.

## Redes de Telecomunicaciones
El curso es de infraestructura de telecomunicaciones; aplica al MVP en dimensionamiento, QoS y principios de arquitectura, no en implementación de protocolos de operador.
1. Define QoS/SLA con métricas medibles y objetivo: latencia, jitter, pérdida, disponibilidad (video 03).
2. Aplica AAA (autenticación, autorización, contabilización) en el punto de entrada (video 02).
3. Cifra los datos en tránsito (capa de presentación, video 01).
4. Dimensiona con `usuarios × ancho de banda por usuario` en peor caso y calcula la sobresuscripción (videos 02–03).
5. Monitorea continuamente la intensidad de tráfico (req/s, bps) y úsala para dimensionar y facturar por uso (video 03).
6. Separa plano de control y plano de datos; centraliza identidad en un servicio único (video 12).
7. Diseña el núcleo redundante, sin lógica de negocio, y con gestión de fallas y supervisión en tiempo real (videos 02, 08).
8. Modela sesiones como máquina de estados explícita y añade checksum a los mensajes (video 06).
9. Mantén un registro de dispositivos con bloqueo de dispositivos robados (video 10).
10. Prueba o simula la carga antes de desplegar (video 03).

## Robótica y Automatización de Procesos
El curso es principalmente de hardware y control físico; aplica a un MVP de software solo si integra dispositivos, IoT, rutas o visión. Las reglas transferibles son:
1. Segmenta la red y aplica control de acceso y parches a todo componente conectado (IEC 62443, DMZ) (video 08).
2. Usa MQTT (publish/subscribe) u OPC UA para integrar dispositivos/IoT (video 08).
3. Separa supervisión (alarmas, histórico, HMI) de la lógica de control en tiempo real (video 08).
4. Para rutas: grafo precalculado + A*/Dijkstra en mapas estáticos; RRT en entornos cambiantes; verifica colisión por tramo (video 05).
5. Fusiona fuentes de datos ruidosas ponderando por incertidumbre (Kalman) y guarda la incertidumbre con cada estimación (video 06).
6. Estructura la visión por computadora como pipeline de etapas probables por separado, con umbrales configurables (video 07).
7. Ejecuta bucles de control con periodo de muestreo fijo, ganancias configurables, anti-windup, y simula antes de desplegar (videos 03–04).
8. Valida entradas geométricas (espacio de trabajo, singularidades) y devuelve "sin solución" explícitamente (video 02).

## Seguridad
1. Consultas SQL siempre parametrizadas, usuario de BD con mínimo privilegio y validación en servidor de todo dato del cliente (OWASP A03).
2. Contraseñas con hash lento con sal (bcrypt), MFA para cuentas privilegiadas, bloqueo tras intentos fallidos y rate limiting en login.
3. TLS en todo el tráfico con certificado válido + HSTS; datos sensibles cifrados en reposo.
4. Autorización por roles (matriz RBAC) y bitácora de auditoría de acciones relevantes (OWASP A01, A09).
5. Codificación de salida + CSP contra XSS; tokens anti-CSRF y cookies SameSite.
6. Hardening del despliegue: sin credenciales por defecto en producción (en la demo las claves de personas son `123456` por decisión del usuario y se anotan como pendiente de producción), BD no expuesta, solo 80/443 públicos, app detrás de reverse proxy/WAF.
7. RTO y RPO definidos, respaldos automáticos 3-2-1 con frecuencia ≤ RPO y prueba de restauración.
8. Clasificación de datos y verificación de normativa aplicable (GDPR, PCI DSS) antes de manejar datos personales o pagos.
9. Revisión de dependencias contra CVE y checklist OWASP Top 10 2021 antes de cada release.

## Sistemas de bases de datos 1
1. Diagrama ER del dominio con PK en todas las tablas, FK declaradas y tablas intermedias para cada N:M; esquema en 3FN.
2. Toda FK con ON DELETE/ON UPDATE explícito (RESTRICT para historial, CASCADE para detalle, SET NULL para opcionales) y motor InnoDB.
3. Constraints de dominio en la BD: NOT NULL, UNIQUE (correo), CHECK (montos > 0, estados en lista cerrada), DEFAULT.
4. Dinero en DECIMAL(10,2), nunca FLOAT/DOUBLE.
5. Todo acceso a SQL con prepared statements; orden/columnas dinámicas por lista blanca; usuario de BD con mínimo privilegio.
6. Operaciones multi-fila en transacciones cortas, con orden de bloqueo fijo y reintento ante error 1213.
7. Índices para las consultas frecuentes (igualdad primero, rango después), verificados con EXPLAIN; sin funciones sobre columnas indexadas.
8. Migraciones de esquema versionadas y aplicadas por etapas (dev → QA → producción).
9. Archivos (imágenes, PDF) fuera de las tablas principales: almacenamiento externo con ruta + MIME type.
10. Listados con ORDER BY + LIMIT/OFFSET y slow query log activo para diagnosticar.

## Sistemas de Bases de Datos 2
1. Datos de dinero, pedidos y facturación en base relacional ACID (InnoDB), con PK explícita y FK en todas las relaciones; prohibido MyISAM para datos de negocio.
2. Operaciones multi-registro (pedido+detalle, transferencias) dentro de una transacción todo o nada; prueba automática que interrumpe a mitad y verifica que no quedan registros parciales.
3. Backups + log archivado con recuperación a un punto en el tiempo, log multiplexado y alerta de espacio; restauración probada.
4. Nunca usar ROWID/direcciones físicas como identificador; usar la PK.
5. Consultas: filtrar antes de unir, proyectar solo columnas necesarias, índices sobre campos de filtro; revisar planes de las consultas críticas.
6. Sesiones y carritos en llave-valor (p. ej. Redis) con TTL; catálogo variable en documentos si aplica (persistencia políglota documentada).
7. Si se usa MongoDB: modelar por patrones de acceso, embeber lo que cambia junto, referenciar lo ilimitado, $set para updates parciales, y documentar el modelo.
8. Reportes analíticos fuera de la base transaccional (tabla desnormalizada vía ETL).
9. API REST con verbos HTTP semánticos y JSON.
10. Separar borradores de contenido publicado y cachear en capas (CDN) si el producto publica contenido.

## Sistemas Inalámbricos
El curso es de capa física y propagación de radio; aplica poco a un MVP de software típico, porque esas funciones las resuelven el hardware y los estándares (Wi-Fi, LTE). Solo es relevante si el producto planifica enlaces, procesa señales o depende de conectividad inalámbrica. Reglas transferibles:
1. Si el producto depende de un enlace inalámbrico, calcula el presupuesto de enlace y exige margen positivo con reserva para desvanecimiento (video 07).
2. Adapta la calidad/tasa al estado de la conexión: con señal baja, baja el orden y prioriza robustez (video 04).
3. Agrega detección y corrección de errores a los datos transmitidos por canales ruidosos (video 01).
4. Haz explícitas y prueba las conversiones dB ↔ lineal y dBm ↔ mW (videos 01, 07).
5. Verifica que la tasa requerida no supere la capacidad estimada del canal (Shannon, video 01).
6. Calibra con mediciones reales cualquier modelo de cobertura y reserva un margen estadístico (1,28σ para 90 %) (video 08).

## Sistemas informáticos en tiempo real
El curso aplica sobre todo a sistemas embebidos con RTOS; para un producto de software general aplica parcialmente (concurrencia, colas, tiempos de respuesta). Viñetas priorizadas:
1. Todo dato compartido entre hilos/tareas protegido con mutex u operación atómica; prueba de condición de carrera.
2. Locks adquiridos en orden global fijo y con timeout para evitar deadlocks.
3. Requisitos de tiempo de respuesta con deadline explícito, clasificados hard/firm/soft y medidos en peor caso (R ≤ D).
4. Manejadores de eventos cortos que delegan el trabajo pesado a tareas/colas en segundo plano.
5. Colas FIFO con capacidad limitada y política definida al llenarse; verificar tasa de consumo ≥ producción.
6. Pools de recursos (conexiones, buffers) controlados con semáforo contador.
7. Si el MVP incluye hardware/embebido: memoria estática o pools en rutas críticas y prueba de planificabilidad (RM/EDF).

## Sistemas Inteligentes
El curso es sobre fundamentos de IA (modelos, fórmulas y ejemplos numéricos), no sobre construir productos; aplica al MVP solo si este incluye funciones de IA o automatización de decisiones, y todo su contenido es de conocimiento general, no de diapositivas de clase. En ese caso:
1. Para decisiones automáticas basadas en reglas, mantener una base de reglas declarativa separada del motor, con explicación de qué reglas se dispararon.
2. Elegir el enfoque por tarea: reglas (simbólico) cuando el conocimiento es explícito; modelo aprendido (conexionista) cuando hay datos; encoder para clasificar/extraer, decoder para generar.
3. Declarar objetivos medibles de latencia (ms) y throughput (consultas/s) para cada endpoint de inferencia.
4. Comparar costo de cómputo por energía total y costo por tarea (E = P·t, costo = E·tarifa), y estimar con Amdahl antes de optimizar.
5. Hiperparámetros por validación cruzada, con pérdida de entropía cruzada para clasificadores y medición de calibración.
6. Exponer la temperatura de generación como parámetro configurable (baja = preciso, alta = creativo).
7. Si hay aprendizaje por recompensa, exploración ε configurable y registro de recompensa acumulada.

## Sistemas operativos
El curso trata el funcionamiento interno del SO, no el desarrollo de aplicaciones, y todo su contenido es de conocimiento general; aun así varias ideas se traducen a reglas para la aplicación:
1. Todo estado compartido bajo concurrencia (contadores, saldos, inventario) protegido con lock, transacción u operación atómica; prueba concurrente que verifica el resultado exacto.
2. Evitar deadlocks: orden global fijo de adquisición de locks, reservar recursos de una vez y usar timeouts; ninguna espera indefinida.
3. Trabajos en segundo plano con política de cola declarada, envejecimiento si hay prioridades y métricas de tiempo de espera y de retorno.
4. Operaciones largas fuera del hilo de UI/peticiones; estimar con Amdahl antes de paralelizar.
5. Cachés con expulsión LRU, tasa de aciertos medida y tiempo efectivo de acceso calculado (EAT).
6. Preferir eventos/webhooks sobre sondeo continuo; transferir archivos grandes por streaming.
7. Archivos de usuario con metadatos separados, permisos explícitos, límite de tamaño y liberación completa de espacio al borrar.
8. Aislamiento entre usuarios: ningún usuario accede a datos de otro; la aplicación corre sin privilegios elevados.

## Software de colaboración y productividad, integración de equipos
El curso trata de seleccionar e integrar herramientas de colaboración y sistemas empresariales, no de construir software; aplica al MVP sobre todo en cómo se organiza el equipo y, si el producto es de tipo CRM/ERP/LMS/HRMS o tiene flujos de aprobación, en sus requisitos funcionales. Todo su contenido es de conocimiento general.
1. Justificar cada herramienta o dependencia con la matriz de 5 criterios y al menos un beneficio medible.
2. Trabajar con backlog priorizado y sprints; lanzar primero un piloto con pocos usuarios, con capacitación y una métrica de éxito.
3. Una sola fuente de verdad por entidad (cliente, producto, inventario): sin duplicados y con propagación automática entre módulos.
4. Flujos de aprobación como formulario → aprobación → notificación → registro, modelados antes en BPMN con carriles por rol.
5. Instrumentar KPIs con fórmula y meta (churn = perdidos/iniciales, NPS = % promotores − % detractores, CSAT, tiempo de resolución).
6. Documentos y entregables con control de versiones, permisos por grupo y registro de cambios con aprobación.
7. Colaboración asíncrona por defecto (comentarios, estados, notificaciones) si los usuarios están en husos horarios distintos.
8. Validar con pruebas cualquier migración de datos antes de la salida en vivo, y medir tiempo de proceso y errores antes y después.

## Tecnología IP
1. Exige HTTPS/TLS (443) con certificado válido en todo el tráfico externo y no permitas ningún canal en claro (HTTP, FTP, Telnet). La administración se hace solo por SSH o VPN. (05, 06)
2. Usa SHA-256 o un algoritmo superior para integridad (HMAC cuando haya que autenticar) y AES para cifrar datos. MD5 y SHA-1 quedan prohibidos. (05)
3. Las reglas de red del despliegue terminan en «denegar todo» y solo abren los puertos necesarios. La base de datos y los servicios internos quedan en una red privada (RFC 1918), sin acceso directo desde Internet. (03, 04, 05)
4. Pon límites de tasa en los endpoints públicos y protección anti-DDoS delante del servicio. (06)
5. Haz respaldos 3-2-1, cifrados y con verificación por hash. Define un RPO y un RTO numéricos y prueba la restauración. (07)
6. Fija un objetivo de disponibilidad medible (p. ej. 99,9 % = 8,76 h de caída al año) y añade redundancia, balanceo y failover según ese objetivo. (09)
7. Empaqueta los servicios en contenedores (Dockerfile versionado). Si el equipo es pequeño, despliega en PaaS. (09)
8. Elige y documenta el transporte de cada canal: TCP para datos que necesitan entrega confiable, UDP solo para tiempo real tolerante a pérdidas. (01, 02)
9. Solo si el MVP integra IoT o voz: MQTT sobre TLS (8883) con credenciales únicas y OTA para los dispositivos, y objetivos de QoS de voz (< 150 ms, jitter < 30 ms, pérdida < 1 %). (08, 10)

## Teoría general de sistemas
1. Formula los objetivos del MVP en forma SMART, con una métrica, una meta numérica y un plazo (p. ej. «el 90 % de los tickets en menos de 4 h este trimestre»). Rechaza objetivos vagos. (04)
2. Desarrolla en incrementos que funcionen (incremental, evolutivo o Proceso Unificado), no en cascada, mientras los requerimientos sean volátiles. (08, 09)
3. Clasifica los requerimientos según el DFC y convierte los esperados (disponibilidad en hora pico, usabilidad, instalación) en criterios verificables. Prioriza por negociación y valida con una revisión técnica. (10)
4. Modela antes de diseñar: casos de uso, un DER con un identificador por entidad, y un diagrama de estados para cada entidad con ciclo de vida. (11)
5. Usa una arquitectura en capas o MVC con módulos de alta cohesión y bajo acoplamiento. Trata la seguridad y el logging como aspectos transversales, y reutiliza componentes probados como la autenticación. (09, 12)
6. Aplica en la interfaz las tres reglas de Mandel: control y deshacer, poca carga de memoria y consistencia visual. Pruébala con prototipos, que se rehacen con calidad antes de pasar a producción. (09, 12)
7. Implementa un circuito de control para cada objetivo: métrica (sensibilidad) → alerta o reporte (canal) → corrección (motor). Mide la eficacia y la eficiencia por separado. (05)
8. Mide la calidad con la DRE = E / (E + D) en cada versión, con una meta de al menos 0,90, y haz un seguimiento semanal del avance. (13)
9. Define la frontera del sistema y su ambiente (actores y sistemas externos) en un diagrama de contexto, y clasifica cada módulo por tipo de SI (TPS, MIS, DSS) para orientar su diseño. (03, 07)
