# Mapa de cursos → aportes al MVP

Esta tabla sirve de punto de partida: dice qué aporta cada curso y en qué fase entra.
La fuente de verdad es el contenido embebido en `cursos/<curso>.md` y sus resúmenes en
`resumenes/<curso>.md` (con las reglas por video), y la síntesis está en `reglas-mvp.md`. Si un video dice algo distinto a esta tabla, manda el video.

Fases:
- **I** = implementación (código, esquema, pruebas e infraestructura que corre).
- **D** = documentación (HTML de arquitectura).
- **P** = producto y gestión (alcance, backlog y viabilidad, en `docs/`).

| Curso | Fase | Qué debe verse reflejado en el MVP |
|---|---|---|
| Análisis, Diseño y Fabricación de sistemas | I, D | Requerimientos MoSCoW. UML: casos de uso, clases, secuencia, estados, componentes y despliegue. Patrones GoF y de arquitectura (capas, MVC). Pruebas unitarias, de humo, de integración y de seguridad. Control de deuda técnica. |
| Arquitectura de sistemas comportamiento y optimización | I, D | Docker y contenedores. Estilo arquitectónico justificado (capas, cliente-servidor, broker, pub-sub, microservicios o SOA). Escenarios de calidad y ADD. API REST. Componentes web (DNS, balanceador, caché, CDN). CI/CD. RCA de incidencias. |
| Sistemas de bases de datos 1 | I, D | Modelo ER, normalización a 3FN o más, DDL con constraints e integridad referencial con acciones en cascada. Índices B-Tree o Hash justificados con EXPLAIN. Transacciones ACID. Vistas y procedimientos almacenados donde aporten. Defensa contra SQL injection con consultas parametrizadas. |
| Sistemas de Bases de Datos 2 | I, D | Motor de almacenamiento (InnoDB o equivalente). Logs y redo. Cuándo usar NoSQL (CAP/BASE): documento embebido o referenciado, o Redis/llave-valor como caché o sesiones. Transacciones en documentos. |
| Seguridad | I, D | CIA. OWASP en el código (validación, XSS, CSRF). Control de acceso (RBAC). Criptografía: hash de contraseñas, TLS y gestión de secretos. Hardening. BCP/DRP: backups y RTO/RPO. |
| Tecnología IP | D, I | Plan de direccionamiento con subnetting, VLAN, ACL, VPN y cortafuegos. Contenedores y nube. Almacenamiento (NAS/SAN, RAID) para los backups. |
| Redes de Telecomunicaciones | D | Diseño jerárquico (núcleo, distribución y acceso). Dimensionamiento de tráfico y QoS para el enlace y los usuarios esperados. |
| Sistemas Inalámbricos | D | Solo si hay acceso inalámbrico o IoT: tipo de enlace, propagación y presupuesto de enlace básico. |
| Administración de empresas de tecnología | D, P | **ITIL**: ciclo de vida, estrategia (utility y warranty), portafolio, gestión de la demanda (PBA), finanzas del servicio, catálogo y SLA/OLA/SLR. |
| Análisis y Administración de Riesgos | D, P | Activos, amenazas y vulnerabilidades. Matriz cualitativa o cuantitativa (ALE/SLE/ARO). Tratamiento del riesgo. Políticas y cumplimiento (PCI DSS o GDPR si aplica). Separación de funciones. |
| Sistemas operativos | I | Procesos e hilos en el backend. Concurrencia y sincronización (locks, colas). Evitar deadlocks en el acceso compartido. |
| Sistemas informáticos en tiempo real | I | Si hay tareas periódicas o colas: planificación (cron, workers o prioridades). Exclusión mutua. Comunicación entre tareas (cola de mensajes). |
| Métricas, Modelación y Simulación de Sistemas | D, I | Modelo de colas M/M/1 (o M/M/c) para dimensionar instancias o workers. Métricas del servicio. Script de simulación o prueba de carga. |
| Inteligencia Artificial | I | Una funcionalidad inteligente pequeña y medible si encaja: clasificación, regresión, recomendación o búsqueda. |
| Sistemas Inteligentes | I | Alternativas de IA (SVM, RNN o transformers) y su costo y desempeño. Elegir la más simple que funcione. |
| Curso Libre Configuración 2 (en las specs: «Análisis de datos») | I | Estadística del modelo: validación cruzada, métricas de clasificación y regularización. |
| Robótica y Automatización de Procesos | I, D | Solo si el MVP automatiza procesos o toca hardware: PLC/SCADA/IIoT y control. Si no aplica, se marca como no aplica. |
| Circuitos eléctricos 1 / Circuitos Eléctricos 2 | — | Normalmente no aplica a un MVP de software. Va a la trazabilidad como no aplica, salvo que haya hardware o IoT (lógica digital o sensores). |
| Elaboración de Proyectos 1 | P | Acta de constitución, interesados, EDT/WBS, cronograma con ruta crítica, RACI, costos y riesgos del proyecto. |
| Elaboración de Proyectos 2 | P, I | Scrum: backlog, sprint y Definition of Done. Kanban con WIP. CI y TDD/BDD; las pruebas se escriben con el código. |
| Emprendimiento y Realidad Guatemalteca | P | Definición del MVP, hipótesis validables (The Mom Test), Business Model Canvas y contexto guatemalteco. |
| Planeación Estratégica | P | Misión y visión del producto, propuesta de valor y OKR o BSC para medir el MVP. |
| Ingeniería Económica | P | Presupuesto, flujo de caja, VPN/TIR con TMAR y periodo de recuperación. |
| Factor Humano | P | Equipo y roles (RACI), liderazgo y ética en las decisiones del producto. |
| Software de colaboración y productividad, integración de equipos | P, D | Herramientas de colaboración. Flujos BPMN de los procesos que soporta el MVP (por ejemplo, el flujo de incidentes ITIL). |
| Fundamentos de Orden Social | P | Un solo video (legado de Grecia, Roma y la Edad Media). Como mucho aporta al marco ético del producto; normalmente va como no aplica. |
| Teoría general de sistemas | D, P | Vista de sistema (entradas, proceso, salidas, retroalimentación y frontera). Ingeniería y modelado de requerimientos. Proceso de software. |
