<!-- hash: 73fc8044c264 -->
# Arquitectura de sistemas comportamiento y optimización — resumen

## 01 - Fundamentos: arquitectura de sistemas, rol del arquitecto y contenedores Docker
**Conceptos clave**
- ANSI/IEEE 1471-2000: arquitectura = organización fundamental de un sistema: componentes, relaciones (entre sí y con el ambiente) y principios que gobiernan su diseño y evolución.
- Modelo conceptual con estructura, comportamiento y vistas; sistema informático = hardware + software + personas.
- Patrón de arquitectura: estrategia con esquema estructural para problemas recurrentes.
- Preguntas para estudiar una arquitectura: decisiones y requerimientos; modularización y conexiones; performance obtenido vs esperado y usuarios esperados vs reales; escalabilidad y presupuesto.
- Tipos: empresarial, de tecnología, de datos, de aplicaciones (datos + aplicaciones = arquitectura de sistemas de información).
- Habilidades del arquitecto: dominio, liderazgo, comunicación, orientación a objetivos.
- Contenedor: comparte el kernel del host, corre como proceso, ligero, portátil, escalable. VM: SO invitado completo vía hypervisor, consume más recursos.
- Docker (open source): imagen = plantilla (código, librerías, variables, dependencias); `docker run` la instancia; contenedor = imagen en ejecución. Comandos: `docker pull`, `docker run`, `docker ps`, `docker image ls`.
- Caso: pipeline GitHub + Jenkins + Docker con ambientes por branch dev, uat/QA y master (producción); solo el lead developer aprueba PR; antes del merge: revisión de código, unit tests y SonarQube; si falla, correo al lead developer y al product owner.

**Reglas aplicables al producto**
- Desplegar la aplicación en contenedores Docker, no en VM, y justificarlo (ligero, portátil, escalable).
- Construir una imagen única y promoverla sin cambios entre dev, UAT y producción.
- Mantener tres ambientes ligados a ramas (dev, uat/QA, master/producción); cada merge actualiza su ambiente.
- Exigir aprobación de PR por un responsable designado (lead developer) antes del merge.
- Bloquear el merge si falla la revisión de código, los unit tests o el análisis de SonarQube, y notificar al lead y al product owner.
- Documentar decisiones, requerimientos, componentes y conexiones de la arquitectura; comparar performance y usuarios esperados vs reales.

**Artefactos**
- Diagrama del pipeline CI/CD con los tres ambientes.
- Dockerfile/imagen única y su flujo de promoción.
- Tabla de tipos de arquitectura / documento de decisiones de arquitectura.

## 02 - Patrones clásicos: capas, tuberías y filtros, cliente-servidor, maestro-esclavo y broker
**Conceptos clave**
- Capas: presentación → negocio → datos; cada capa solo usa la inferior; facilita mantenimiento y reemplazo; riesgo: sobrecarga por atravesar capas.
- Tuberías y filtros: filtros transforman, tuberías conectan; ejemplos: compiladores, ETL, pipes de Unix; filtros reutilizables e independientes.
- Cliente-servidor: un servidor, muchos clientes, vía protocolo (HTTP, SQL); evoluciona a N capas.
- Maestro-esclavo: maestro reparte trabajo a esclavos idénticos y combina resultados; réplicas de BD: escritura en maestro, lectura en esclavos.
- Broker: intermediario (middleware de mensajería) que recibe y enruta peticiones a servidores/dispositivos registrados (ej. lámpara inteligente → N bombillas).

**Reglas aplicables al producto**
- Separar el código en capas presentación, negocio y datos; ninguna capa salta a otra que no sea la inmediata inferior.
- Implementar procesos de transformación por lotes (ETL, reportes) como pasos encadenados e independientes.
- Si la carga de lectura lo exige, enviar escrituras al nodo maestro y lecturas a réplicas de solo lectura.
- Enrutar órdenes a muchos dispositivos/servicios a través de un broker con registro de destinos.

**Artefactos**
- Diagrama de capas del sistema.
- Tabla patrón → parte del sistema (como el caso de ventas).

## 03 - Patrones peer-to-peer, eventos (pub-sub), blackboard y basados en datos
**Conceptos clave**
- P2P: nodos con iguales capacidades y responsabilidades; descentralizado, escalable, conectividad ad-hoc, almacenamiento distribuido.
- Nodos: peers simples y super peers (rol especial, controlan peers, caché de búsquedas recientes/frecuentes).
- Tipos de P2P: puro (sin servidor central, búsqueda lenta si el recurso no es popular), centralizado (servidor con BD de peers; guarda la referencia, no el contenido; problemas de escalabilidad y seguridad), híbrido (super peers).
- Eventos pub-sub: publicador → bus de eventos → suscriptores; mensajes asíncronos; débil acoplamiento; punto a punto o pub-sub.
- Blackboard: fuentes de conocimiento + pizarra central + componente de control; útil sin estrategia determinista; desventaja: cuello de botella.
- Basada en datos: clientes dueños de los datos y los modifican independientemente (ej. Dropbox); desventaja: sobreescritura.

**Reglas aplicables al producto**
- Notificar cambios a otros componentes mediante eventos asíncronos en un bus pub-sub, no con llamadas acopladas.
- Si varios clientes modifican los mismos datos, implementar un mecanismo contra sobreescritura y probarlo con ediciones concurrentes.
- Evitar componentes centrales únicos (blackboard, servidor P2P centralizado) en rutas críticas sin evaluar el cuello de botella.

**Artefactos**
- Diagrama publicador/bus/suscriptores.
- Prueba de edición concurrente (riesgo de sobreescritura).

## 04 - Arquitectura orientada a servicios (SOA)
**Conceptos clave**
- SOA: aplicaciones que usan servicios disponibles en la red; combina servicios existentes; alinea procesos de negocio con TI.
- Servicio: unidad de lógica en red, relativamente independiente. Orquestación: un servicio coordina/agrega a otros (control central). Coreografía: coordinación sin punto único de control.
- Roles: proveedor (publica servicio y contrato en un registro), registro (metadatos y contrato: uso, requisitos, tarifas), consumidor.
- 7 principios: contrato estandarizado, acoplamiento flexible, abstracción, reutilización, autonomía, descubrimiento, composición.
- Ventajas: reutilización, mantenimiento fácil, independencia de plataforma, fiabilidad, escalabilidad. Desventajas: alta sobrecarga (validación de parámetros en cada interacción), alta inversión, gestión compleja de mensajes.

**Reglas aplicables al producto**
- Toda integración entre servicios con un contrato estandarizado y publicado (uso, requisitos, tarifas si aplica).
- Exponer servicios solo por su contrato; ocultar la lógica interna (abstracción).
- Elegir explícitamente orquestación o coreografía para cada flujo multiservicio y documentarlo.
- Reutilizar servicios existentes antes de construir nuevos.

**Artefactos**
- Contrato de servicio por cada servicio expuesto.
- Diagrama proveedor/registro/consumidor del flujo.

## 05 - Microservicios y patrón Intérprete
**Conceptos clave**
- Microservicios: unidades desplegadas por separado, un solo propósito, granularidad variable, distribuidos y desacoplados; permiten entrega continua.
- Resuelven: monolitos acoplados (difíciles de cambiar/probar/desplegar) y SOA pesado.
- Topologías: API REST-based (muy granulares, ej. Google/Amazon), Application REST-based (servicios más grandes, pymes de baja complejidad), mensajería centralizada (agente liviano ActiveMQ/HornetQ; colas, asíncrono; riesgo de punto único de falla mitigado con agrupación y federación).
- Retos: granularidad (muy gruesa pierde beneficio; muy fina = SOA pesado); acoplamiento por comunicación; no usar si no se evita la orquestación.
- Intérprete: Cliente, Contexto, AbstractExpression, TerminalExpression, NonTerminalExpression (recursiva); una clase por símbolo/regla; usado en SQL y protocolos; dinámico sin compilar; gramáticas complejas difíciles de mantener.

**Reglas aplicables al producto**
- Adoptar microservicios solo si cada servicio puede desplegarse de forma independiente y sin orquestación compleja.
- Definir y justificar la granularidad de cada servicio (un solo propósito).
- Si se usa mensajería centralizada, evitar el punto único de falla del broker (agrupación/federación).
- Para reglas de negocio configurables (p. ej. descuentos en mini-lenguaje), usar el patrón Intérprete con gramática simple.

**Artefactos**
- Mapa de servicios con su propósito y topología elegida.
- Diagrama de clases del intérprete (expresiones terminales y no terminales).

## 06 - Diseño de arquitectura: requisitos, controladores arquitectónicos, escenarios de calidad y ADD
**Conceptos clave**
- Requerimientos funcionales (qué hace ante un estímulo, independientes de implementación) y no funcionales: producto (usabilidad, rendimiento, fiabilidad, portabilidad), organizacionales (entrega, estándares), externos (interoperabilidad, legales, seguridad, éticos).
- Controladores arquitectónicos: objetivos de negocio prioritarios convertidos en escenarios de calidad o casos de uso; se eligen los de mayor impacto, normalmente menos de 10.
- Escenario de calidad (6 partes): estímulo, fuente, ambiente, artefacto, respuesta, medida de respuesta (ej. notificar estado en < 0,5 s).
- ADD: descomposición recursiva guiada por atributos de calidad, después del análisis de requisitos; salida: vista de descomposición de módulos.
- Pasos ADD: 0 escenarios y requisitos priorizados; 1 elegir módulo; 2 refinar (A controladores, B patrón y tácticas, C módulos y funcionalidad, D interfaces, E verificar casos y escenarios); 3 repetir.
- Ejemplo lámpara: interoperabilidad Alexa y nube; conectar en 30 s, encender en 0,5 s; patrón Broker.

**Reglas aplicables al producto**
- Priorizar requisitos y seleccionar menos de 10 controladores arquitectónicos.
- Escribir cada requisito de calidad como escenario de 6 partes con medida numérica (p. ej. respuesta < 0,5 s).
- Clasificar los no funcionales en producto, organizacionales y externos.
- Definir interfaces de cada módulo antes de implementarlo (paso 2D).

**Artefactos**
- Lista priorizada de requisitos y controladores (< 10).
- Tabla de escenarios de calidad (6 columnas).
- Vista de descomposición de módulos con interfaces.

## 07 - Validación de arquitectura y prototipos
**Conceptos clave**
- Validar = asegurar calidad y certificar que las funcionalidades esperadas funcionan; en arquitectura: verificar escenarios de calidad, criterios de aceptación y restricciones.
- Orden de pruebas: unitaria (desarrollador, automatizada en pipeline) → humo (subconjunto crítico) → funcional (según requisito) → regresión (automatizada, revisada cada sprint) → integración (interacciones entre componentes).
- Con ADD cada escenario: satisfecho, satisfecho con restricciones, neutral (asignado a módulo) o no satisfecho; si importante y no satisfecho, reconsiderar la descomposición; si no, registrar justificación.
- Prototipo: representación concreta y tangible; 4 dimensiones: representación, precisión, interactividad, evolución (desechable o iterativo).
- Ventajas: menos tiempo/costo, feedback temprano, calidad, innovación. Desventajas: análisis insuficiente, confusión prototipo/sistema final, gasto.

**Reglas aplicables al producto**
- Ejecutar en el pipeline pruebas unitarias, de humo, funcionales, de regresión e integración.
- Revisar la suite de regresión cada sprint.
- Asignar cada escenario de calidad y cada restricción a un módulo responsable y marcar su estado (satisfecho/con restricciones/neutral/no satisfecho).
- Registrar la justificación de todo escenario no satisfecho que se acepte.
- Declarar la dimensión de evolución (desechable o iterativo) de cada prototipo y advertir al cliente que no es el sistema final.

**Artefactos**
- Matriz escenario → módulo → estado de validación.
- Prueba que mida la medida de respuesta (p. ej. 0,5 s).
- Prototipo (bocetos y versión clicable).

## 08 - Arquitectura web: componentes (DNS, balanceador, caché, CDN) y escalabilidad
**Conceptos clave**
- Ruta: DNS → balanceador de carga → servidores de aplicación → BD, caché y servicios; CDN sirve estáticos desde servidores perimetrales.
- Escalado horizontal (más máquinas, tolerante a fallas, preferido en la web) vs vertical (más CPU/RAM/disco, tiene límite, punto único de falla).
- Componentes: DNS (clave-valor dominio→IP), balanceador, servidores de aplicación, servidores de BD, caché (clave-valor de resultados costosos), colas de trabajo (asíncrono), búsqueda full-text (índice invertido: ElasticSearch, Solr, Algolia), servicios (autenticación, pagos), tubería de datos (firehose, warehouse), almacenamiento en la nube (Amazon S3 vía API REST), CDN.

**Reglas aplicables al producto**
- Mantener los servidores de aplicación sin estado tras un balanceador para escalar horizontalmente.
- Cachear resultados costosos (p. ej. catálogo) en un almacén clave-valor.
- Servir activos estáticos (imágenes, CSS) desde CDN.
- Ejecutar tareas lentas (correos, reportes) en una cola de trabajos asíncrona, sin bloquear la respuesta.
- Usar un motor de búsqueda con índice invertido para búsqueda full-text en vez de consultas a la BD.
- Guardar archivos en almacenamiento de objetos (tipo S3), no en el servidor de aplicación.

**Artefactos**
- Diagrama de la ruta de la petición con todos los componentes.
- Plan de escalado para picos (caso Black Friday).

## 09 - Servicios REST, APIs y tipos de aplicaciones (híbridas, cross-platform, RIA, SPA)
**Conceptos clave**
- REST: transacciones independientes, cliente y servidor separados; request = verbo HTTP + header (`Accept`, MIME) + path (plural y jerárquico) + cuerpo opcional.
- Verbos: GET recupera, POST crea, PUT actualiza por ID, DELETE elimina por ID. Códigos: 200, 201, 204, 400, 403, 404, 500.
- 6 restricciones RESTful: cliente-servidor, sin estado (sesión en el cliente), cacheable, sistema en capas, código bajo demanda (opcional), interfaz uniforme (hipermedios).
- API = contrato; políticas privada, pública o de partners; HTTP con JSON o XML. SOAP: protocolo con estándar, XML, HTTP o SMTP; REST más sencillo y usado.
- Apps: nativa (más rápida), híbrida (HTML5/CSS/JS en webview), web, cross-platform compilada (Flutter, casi nativo). RIA (escritorio en web) y SPA (una página, actualización con JS; contras: carga inicial y SEO).

**Reglas aplicables al producto**
- Nombrar recursos en plural y jerárquicos (p. ej. `/libros/{id}`).
- Crear con POST y responder 201; recuperar con GET; actualizar con PUT; eliminar con DELETE.
- Devolver 400 para solicitud inválida, 403 para prohibido, 404 para inexistente, 500 solo para error interno; 204 sin cuerpo.
- API sin estado: la sesión viaja en el cliente (p. ej. token), no en el servidor.
- Tratar la API como contrato único consumido por móvil y web.
- Si se elige SPA, considerar explícitamente la carga inicial y el SEO.

**Artefactos**
- Especificación de la API (recursos, verbos, códigos).
- Decisión documentada del tipo de app (nativa/híbrida/cross-platform/SPA).

## 10 - Incidencias de arquitectura web, seguridad y análisis de causa raíz (RCA)
**Conceptos clave**
- Incidencias físicas: capacidad (disco, memoria, conexión), ubicación, ancho de banda. De aplicación: escalabilidad (sincronización, tiempos, módulos difíciles de escalar) y SEO faltante.
- Elegir el nivel correcto de arquitectura: un MVP no necesita sobrediseño.
- Seguridad: inyección SQL, XSS, mal manejo de autenticación (secuestro de sesión), exposición de referencias a objetos (ID en URL), configuración incorrecta, CSRF. Detectar con auditorías de seguridad periódicas.
- RCA: qué pasó, por qué, cómo evitar repetición; causas físicas, humanas, organizativas; puede haber más de una causa raíz.
- 5 pasos RCA: definir problema; recopilar datos; factores causales (5 porqués, diagrama causa-efecto); causa raíz; recomendar e implementar soluciones (qué, cómo, quién, riesgos).
- Herramientas: PageSpeed Insights, monitoreo, JMeter (p. ej. 100 o 500 usuarios/threads), auditorías.

**Reglas aplicables al producto**
- No sobrediseñar el MVP: elegir el nivel de arquitectura acorde al futuro previsto.
- Usar consultas parametrizadas para evitar inyección SQL.
- Escapar la salida al navegador para evitar XSS.
- Proteger credenciales e IDs de sesión.
- Validar autorización en cada acceso a un recurso por ID (no confiar en el ID de la URL).
- Proteger acciones de estado contra CSRF.
- Mantener y revisar la configuración de app, servidores y plataforma; auditar la seguridad periódicamente.
- Considerar el SEO desde el inicio.
- Ante cada incidente, documentar un RCA de 5 pasos con responsable de la solución.
- Medir velocidad con PageSpeed Insights y hacer pruebas de estrés con JMeter con un número de usuarios definido.

**Artefactos**
- Checklist de las 6 vulnerabilidades.
- Prueba de estrés JMeter (N usuarios).
- Plantilla de RCA (5 pasos, 5 porqués, diagrama causa-efecto).

## 11 - Integración y entrega continua (CI-CD) y aplicaciones distribuidas
**Conceptos clave**
- CI: fusionar cambios regularmente en repositorio central + compilación y pruebas automatizadas; componente de automatización y cultural; objetivo: encontrar errores más rápido.
- Flujo: commit (Git) → CI (compila y pruebas unitarias) → entrega continua (prueba y prepara el lanzamiento) → producción.
- Antes de CI: trabajo aislado, fusiones difíciles, errores acumulados.
- Aplicaciones distribuidas: varias computadoras a la vez; cliente y servidor/nube; conmutación por error; desplegadas en nube y contenedores.
- 6 características: compartición de recursos, apertura (protocolos estándar, interfaces públicas), concurrencia, escalabilidad, tolerancia de fallos, transparencia.

**Reglas aplicables al producto**
- Fusionar cambios a la rama principal con frecuencia (no mensual).
- Cada commit dispara compilación y pruebas unitarias automáticas.
- Cada cambio que pasa CI queda probado y preparado automáticamente para producción.
- Diseñar con conmutación por error para que la caída de un nodo no detenga el servicio.
- Usar protocolos estándar e interfaces públicas entre componentes.

**Artefactos**
- Configuración del pipeline CI/CD.
- Diagrama de despliegue distribuido con failover.

## 12 - Integración de datos vs integración de aplicaciones: escenarios y retos
**Conceptos clave**
- Integración de datos: estándar y no redundante; lotes, datos en reposo; ETL y limpieza; de un registro a terabytes; programada (semanal, diaria, por hora); requiere BD sin uso; ignora la lógica de negocio.
- Integración de aplicaciones: datos operativos en vivo, tiempo real; un evento dispara el flujo; mensajes y APIs; poco dato por tarea, miles de tareas por hora.
- Ventajas de la de aplicaciones: datificación instantánea, datos fragmentados en SaaS accesibles por API, agilidad, APIs de cloud y open source.
- Retos de datos: disponibilidad, compatibilidad de tipos, duplicados/faltantes/inconsistencia. Retos de aplicaciones: APIs mal documentadas, problemas de conexión (procesos encolados), APIs mal desarrolladas.

**Reglas aplicables al producto**
- Usar integración de aplicaciones (evento + API) para flujos que deben reflejarse al instante (p. ej. pedido → bodega y facturación).
- Usar ETL por lotes programados para consolidación analítica.
- Validar y limpiar datos en todo ETL (duplicados, faltantes, tipos).
- Encolar las integraciones con reintentos ante fallas de conexión.
- Documentar toda API propia siguiendo estándares y buenas prácticas.

**Artefactos**
- Tabla de integraciones (tipo, frecuencia, mecanismo, reto, mitigación).
- Pruebas de validación de datos del ETL.

## Aplicación al MVP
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
