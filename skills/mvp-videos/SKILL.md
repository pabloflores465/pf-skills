---
name: mvp-videos
description: Construye en unos 40 minutos un producto mínimo viable funcional a partir de una idea o de un caso escrito (.docx/.pdf/.md), usando el contenido embebido de 257 videos de repaso de 28 cursos de ingeniería (ITIL, BD, arquitectura, seguridad, redes, IA, gestión). Primero entrega un HTML animado y explicativo del sistema (recorrido paso a paso del dato, arquitectura, base de datos, backend, frontend, infraestructura, red con tabla VLSM, IoT, ITIL, seguridad y patrones); solo después implementa con agentes en paralelo en 30 minutos. Simula en tiempo real los dispositivos físicos e IoT (configurables por caso) y hace mocks de los sistemas externos.
disable-model-invocation: true
argument-hint: "[idea | ruta al caso .docx/.pdf/.md] [--salida mvp/<nombre>] [--minutos 30] [--repo <nombre>] [--sin-repo]"
---

# MVP rápido a partir de los videos (y de un caso escrito)

Argumentos recibidos: `$ARGUMENTS`

## Reglas del juego

1. **El HTML va primero, y después la implementación.** Se escribe el CONTRATO, varios
   agentes arman el HTML en paralelo (≈ 6 min), se entrega al usuario y **recién entonces**
   arranca la implementación. La implementación tiene un límite de **30 minutos de reloj**
   (o `--minutos N`) contados desde la entrega del HTML. Al llegar al límite no se agregan
   funcionalidades: se integra, se prueba y se entrega.
2. **Paraleliza todo.** Usa la herramienta Agent y lanza todos los agentes independientes
   **en un solo mensaje**, en segundo plano. Mientras trabajan, tú integras.
3. **Lo físico se simula y lo externo se hace mock, en tiempo real.** Cualquier dispositivo
   (sensores, wearables, equipos médicos, estantes, cámaras de frío, vehículos, PLC, robots,
   gateways, enlaces de radio) se simula con `SK/assets/simulador/`. Cualquier sistema externo
   o legado (pagos, ERP, HCE/FHIR, SMS, redes sociales, blockchain, tipo de cambio) es un
   mock. Los presets incluidos son **ejemplos**: los dispositivos, modelos, rangos, fallas y
   mocks se adaptan o se crean para cada caso. Ver «Simulación en tiempo real».
4. **Cada requerimiento del caso queda atendido de alguna forma:** implementado, simulado,
   mock, diseñado o fuera del MVP, en la tabla «Cobertura del caso».
5. **Todo sale de los videos.** Cada decisión cita `[Curso NN]`. Al final, el HTML se
   sincroniza con el código real.
6. **Contraseñas de la demo: todas son `123456`** (decisión del usuario: es una demo). Vale
   para toda clave que una persona escribe: usuarios de la app (`DEMO_CLAVE=123456`), la base
   de datos (`POSTGRES_PASSWORD=123456`) y consolas o brokers con login (Grafana, RabbitMQ,
   MQTT). Va fija en `.env.example`, `.env` y el README, y en la sección «Puertos y accesos» del README a la
   vista (sin `{{secreto:…}}`). Se sigue guardando con bcrypt y el login sigue con rate limit.
   Los secretos de máquina (`JWT_SECRETO`, `SIM_TOKEN`) siguen aleatorios (CSPRNG) y
   obligatorios. «Cambiar las claves de demo» va en «Fuera del MVP» como paso de producción.
7. **Cronometra.** Al empezar y al terminar cada fase y cada agente, agrega una fila a
   `OUT/TIEMPOS.md` (`| fase o agente | inicio | fin | minutos |`, con `date +%H:%M:%S`). La
   respuesta final incluye esa tabla y marca lo que pasó del límite. Si una fila no la escribió
   el agente, usa el inicio y la duración reales del resultado de la herramienta Agent; nunca
   copies el mismo inicio o fin a varios agentes.

Rutas:
- `SK` = `${CLAUDE_SKILL_DIR}`, la carpeta de esta skill. Si la variable aparece sin
  sustituir, `SK` es la carpeta que contiene este `SKILL.md`.
- `OUT` = `--salida` si viene; si no, `mvp/<slug>` dentro del directorio de trabajo actual,
  con ruta absoluta.

- `REPO` = `--repo` si viene; si no, `<slug>-mvp`. Con `--sin-repo` no se publica nada.

**Repositorio privado desde el primer paso** (salvo `--sin-repo`). Se crea en la Fase 0 y se sube
en cada hito con `COMMIT_MSG="<hito>" bash SK/scripts/publicar_repo.sh OUT REPO "<solución>: <caso>"`.
El script es idempotente: crea el repo privado la primera vez y después solo hace commit y push.

| Cuándo | `COMMIT_MSG` |
|---|---|
| Fase 0, antes de todo | `Inicio: caso y estructura` |
| HTML entregado | `Diseño: CONTRATO y HTML de arquitectura` |
| A mitad de la implementación (min 15) | `Avance: <qué ya corre>` |
| Integración con humo en verde | `Implementación integrada` |
| Cierre | `Entrega: <solución>` |

Nunca se sube con el humo roto a mitad de un arreglo, salvo en el push de avance, que lo dice en
su mensaje. Si `gh` falla, sigue trabajando y reintenta en el siguiente hito: el commit queda local.

Pasa siempre rutas **absolutas** a los agentes.

## Material embebido

| Archivo | Qué es | Cuándo leerlo |
|---|---|---|
| `SK/references/reglas-mvp.md` (~33 KB) | Reglas «Aplicación al MVP» de los 28 cursos | **Siempre**, al empezar |
| `SK/references/mapa-cursos.md` | Qué aporta cada curso | Siempre, al empezar |
| `SK/references/casos/guia-casos.md` | Método para recortar un caso escrito, recetas de 5–10 min (IA, blockchain, GDPR, CO2, FHIR…) y el desglose ya resuelto de los 2 casos de referencia | **Siempre** que haya caso; útil también con una idea |
| `SK/references/casos/hospitales.md`, `supermercados.md` | Los dos casos de referencia completos | Si el caso se parece a alguno |
| `SK/assets/simulador/` | Simulador IoT y mocks en tiempo real, listo para copiar (ver abajo) | Agente simulador |
| `SK/references/resumenes/<curso>.md` | Por video: conceptos, reglas y artefactos | Los agentes, según su área |
| `SK/references/cursos/<curso>.md` | Contenido **literal** de cada video | Solo para un detalle: `grep -n -i "<concepto>" SK/references/cursos/*.md` |
| `SK/references/cursos/INDICE.md` | Cursos → videos (`NN - Tema`) | Para la trazabilidad |
| `SK/references/formato-contenido.md` | Formato del HTML (bloques, secciones esperadas y reglas de calidad) | Agentes HTML |
| `SK/assets/plano/ejemplo-vitalnet.json` | Ejemplo **completo** de HTML de un caso cualquiera (hospitales): imita su **nivel de detalle**, nunca su dominio, nombres, dispositivos ni cifras | Agentes HTML |
| `SK/assets/simulador/README.md` | Cómo adaptar o crear dispositivos, modelos (incluida una fórmula propia o estados) y mocks | Agente simulador |
| `SK/references/frontend-design/SKILL.md` | Skill oficial **frontend-design** de Anthropic (Apache 2.0): identidad visual, tipografía y proceso de plan y crítica | **Agente frontend, antes de diseñar** |
| `SK/references/frontend-mvp.md` | Diseño de información para pantallas de MVP de **cualquier rubro**: reglas, arquetipos de pantalla, puntos de partida por rubro y lista de revisión | Agente frontend |
| `SK/assets/frontend-kit/` | Kit React + CSS sin dependencias (**ShellLateral** —el estilo por defecto: barra lateral con menú agrupado y contexto arriba—, TarjetaLectura, ResumenPrioridad, LoginDemo, Kpi, Medidores, GraficaSerie, Tabla, Feed, los 4 estados, `useRecurso`, `useSSE`) más un ejemplo completo | Agente frontend (se copia a `frontend/src/ui/`) |
| `SK/assets/pruebas/smoke.sh` | Plantilla del humo de punta a punta (falla → incidente nuevo → resuelto, ingesta sin token, datos que no quedan) | Agente QA |
| `SK/scripts/capturas.mjs` | Capturas en escritorio y celular, tema claro y oscuro, con detección de desborde, texto cortado y errores de consola | Agente frontend y tú, al integrar |

## Fase 0 — Arranque (≤ 2 min)

En **un solo mensaje**, en paralelo:
- `date +%s > OUT/.inicio` (crea `OUT` antes);
- `which docker node npm uv python3 pdftotext`;
- leer `reglas-mvp.md`, `mapa-cursos.md` y `casos/guia-casos.md`;
- si `$ARGUMENTS` contiene una **ruta a un archivo**:
  `python3 -I SK/scripts/leer_caso.py "<ruta>" > OUT/CASO.md`, y después leer `OUT/CASO.md`.

Apenas exista `OUT/CASO.md` (o la idea en `OUT/CASO.md`), **crea el repo**: escribe un `README.md`
mínimo (título y una línea del caso) y corre
`COMMIT_MSG="Inicio: caso y estructura" bash SK/scripts/publicar_repo.sh OUT REPO "<caso en una línea>"`.
Da la URL al usuario desde el principio.

**Qué construir:**
- **Caso escrito:** aplica el método de `guia-casos.md`. Si se parece a hospitales o a
  supermercados, parte de su desglose ya resuelto; de su preset toma solo lo que el caso
  justifica.
- **Idea suelta:** úsala tal cual.
- **Nada:** pregunta **una vez** con AskUserQuestion y ofrece 3 opciones, con la
  recomendada primero. Por ejemplo, los dos casos de referencia y la billetera digital con
  ITIL (Administración de empresas de tecnología, video 08).

**Stack:** el más rápido de levantar con lo instalado. Por defecto:
- FastAPI, o Node si no hay Python;
- PostgreSQL en Docker, o SQLite si no hay Docker;
- Vite + React si `npm view react version` responde (npm con red); si no, HTML/JS plano sin
  build. Nunca copies `node_modules` ni archivos de otros proyectos: `make up` debe funcionar
  desde un checkout limpio (con `package-lock.json` si hay npm);
- `docker compose` con Nginx y redes por zona;
- el simulador en Python, sin dependencias.

## Fase 1 — CONTRATO y HTML (≤ 10 min, antes de implementar)

### 1a. `OUT/CONTRATO.md` (tú, ≤ 4 min)

Es la única fuente de verdad para todos los agentes. Breve y concreto:

1. **Producto:**
   - problema y usuarios;
   - el **hilo conductor** de punta a punta;
   - de 5 a 8 historias MoSCoW (solo los Must entran);
   - Definition of Done.
2. **Cobertura del caso** (si hay caso): tabla con
   `R# · requerimiento · categoría (Implementado/Simulado/Mock/Diseñado/Fuera) · dónde`.
3. **Carpetas y dueño de cada una** (tabla de agentes). Ninguna carpeta tiene dos dueños.
4. **BD:**
   - DDL completo (PK, FK con ON DELETE, UNIQUE, CHECK e índices);
   - la transacción principal;
   - columnas de región, sede o tienda si el caso es multi-país.
5. **API:** tabla con método, ruta, rol, request, response y errores. Obligatorios:
   - `/health` y `/metrics` con su fórmula escrita: disponibilidad = tiempo en servicio /
     tiempo de la ventana (sondeo periódico del servicio principal; la etiqueta dice la ventana
     real, p. ej. «desde el arranque»), no tasa de éxito; p95 de la ruta del hilo conductor;
   - `POST /api/lecturas` y `POST /api/incidentes` para recibir del simulador, con **token de
     servicio obligatorio** (`SIM_TOKEN`, sin valor vacío por defecto; sin él, 401). Las fallas
     de `/sim/` solo se exponen en la demo o tras login;
   - `GET /api/stream` (SSE) si la UI muestra alertas en vivo.
6. **Frontend:** rutas, pantallas y los 4 estados. En toda cola (incidentes, pedidos) el filtro
   inicial es «Pendientes» (todo lo no resuelto) y la API lo soporta (`?estado=pendientes`). Incluye una vista **en vivo**: alertas por
   SSE y lecturas con su magnitud y umbral. El panel del simulador `/sim/` es herramienta de
   demo: se **enlaza** en otra pestaña, nunca se incrusta en una pantalla del producto.
7. **Infra y red:**
   - servicios del compose con puertos y redes, incluidos `simulador` y, si hay MQTT,
     `mosquitto`;
   - zonas dmz, app, datos e **iot**;
   - plan IP con subnetting y reglas.
8. **Simulación y mocks:**
   - dispositivos (tipo, modelo, cantidad, etiquetas, rangos), cada uno con la frase del
     caso que lo justifica y quién lo consume;
   - tópicos MQTT o reenvío HTTP;
   - mocks con su contrato JSON; los que alimentan el hilo conductor devuelven los datos del
     caso por petición (`respuestas_por`), y el backend traduce esa respuesta;
   - fallas que demostrarán incidentes ITIL.
9. **ITIL:**
   - catálogo (utility y warranty);
   - SLA (cliente), OLA (solo áreas internas), contrato de soporte (terceros externos) y SLR,
     con métrica; cada OLA o contrato es más estricto que el SLA que respalda (un respaldo
     que sostiene un RPO se hace cada ≤ RPO);
   - flujo de incidente (los eventos del simulador abren tickets).
10. **Patrones:** GoF y de arquitectura, con archivo planeado y motivo. Por ejemplo, Adapter
    para dispositivos y mocks, Observer o pub-sub para la telemetría, Strategy para los
    modelos de IA, Repository. Nombra un patrón (GoF, de resiliencia o de integración) solo si
    el código tiene sus roles y estados (State = una clase por estado; Circuit Breaker =
    cerrado/abierto/semiabierto cortando llamadas); si no, usa su nombre real (tabla de
    transiciones, compuerta de canary, cadena de hashes).
11. **Pruebas:** comando de cada parte y humo de punta a punta según
    `SK/assets/pruebas/smoke.sh`: primero el hilo conductor; después la falla inyectada en un
    dispositivo sin incidente abierto → un incidente **nuevo** de ese dispositivo → resuelto
    al retirarla (si no, FAIL).

Cada punto cita `[Curso NN]`.

### 1b. HTML con 4 agentes en paralelo (un mensaje, ≤ 6 min)

`mkdir -p OUT/docs/arquitectura/secciones` y escribe tú `OUT/docs/arquitectura/contenido.json`
con `{"titulo", "marca", "estado": "diseño", "secciones": [], "trazabilidad": []}`. Luego
lanza **a la vez** estos 4 agentes. Cada uno escribe solo sus archivos
`secciones/<orden>-<id>.json`:

| Agente | Secciones (orden-id) |
|---|---|
| H1 | `00-valor` (primera sección tras enunciado, problemas y estrategias: la solución y su pitch, sin nombre de producto), `20-arquitectura` (**solo** el mapa `arq` animado con `"interaccion": "detalle"`: clic en capa o componente muestra su detalle) |
| H2 | `30-datos`, `40-backend` (con **clases** y **secuencia** UML), `50-frontend` (con **casos de uso** UML) |
| H3 | `60-infraestructura` (con **despliegue** UML), `70-red` (con la **topología física** de equipos, puertos y flujos, y el bloque **`vlsm`**: ver sus reglas en `formato-contenido.md`), `75-iot` (la flota del CONTRATO, con lo que se adaptó del simulador), y la sección «Puertos y accesos» del `README.md` (qué puerto usa cada cosa y cómo se abre; ya no es sección del HTML) |
| H4 | `80-itil` (con **actividad** UML del incidente), `85-seguridad`, `90-patrones`, `100-cobertura`, más `trazabilidad.json`, un arreglo con las filas de los 28 cursos |

Encargo común:

> El agente H1 escribe la **primera sección, `valor`**: el nombre de la solución y su valor con
> pitch de ventas en **un solo párrafo** de lenguaje de negocio (qué gana quién → cómo se nota
> → por qué esta solución → cómo empezar sin riesgo). Ver `formato-contenido.md`, bloque `valor`.
>
> Lee `<OUT>/CONTRATO.md`, `<SK>/references/formato-contenido.md` y el ejemplo completo
> `<SK>/assets/plano/ejemplo-vitalnet.json` (es solo un ejemplo de otro rubro: no copies nada de su
> dominio). Imita su nivel de detalle: cada nodo con
> `detalle`, `archivos` y `curso`; recorridos con `payload` o `codigo`; datos concretos (rutas,
> puertos, IP, umbrales). Escribe tus secciones en `<OUT>/docs/arquitectura/secciones/` con
> `"orden"` e `"id"` como en la tabla. Usa `<SK>/references/reglas-mvp.md` y copia `curso` y
> `video` de `<SK>/references/cursos/INDICE.md`. Marca lo simulado. Tienes 5 minutos. Al
> empezar y al terminar, agrega tu fila a `<OUT>/TIEMPOS.md` (`| <agente> | inicio | fin | minutos |`).
> Verifica tu parte con
> `python3 -I <SK>/scripts/construir_html.py <OUT>/docs/arquitectura /tmp/prueba-<agente>.html`
> (sin errores en tus bloques).

**Tú, al terminar los 4:**
- Mueve las filas de `secciones/trazabilidad.json` a `contenido.json` y borra ese archivo.
- Construye y verifica hasta 0 errores y 0 avisos:
  `python3 -I SK/scripts/construir_html.py OUT/docs/arquitectura OUT/docs/arquitectura.html`
  y `python3 -I SK/scripts/verificar_html.py OUT/docs/arquitectura.html`.
- **Entrega el HTML al usuario de inmediato:**
  - Con la herramienta Artifact: genera la variante con
    `construir_html.py OUT/docs/arquitectura OUT/docs/arquitectura.artifact.html --artifact`,
    publícala y da el enlace.
  - Si no, usa `open OUT/docs/arquitectura.html` y da la ruta absoluta.
- Sube el diseño: `COMMIT_MSG="Diseño: CONTRATO y HTML de arquitectura" bash SK/scripts/publicar_repo.sh OUT REPO`.
- Recién ahora guarda `date +%s > OUT/.inicio_impl` y pasa a la Fase 2.

## Fase 2 — Implementación en paralelo (30 min de reloj desde la entrega del HTML)

| Agente | Carpetas propias | Lee además | Entrega |
|---|---|---|---|
| Backend + BD | `backend/`, `db/` | resúmenes de BD1, BD2, Seguridad, Análisis Diseño y Fabricación, Arquitectura | `OUT/usuarios-demo.json` (usuario, rol, qué puede hacer); Migraciones; API del CONTRATO por capas con los patrones; ingesta `/api/lecturas` e `/api/incidentes` con token de servicio (el incidente abre un ticket ITIL); Adapters que traducen la respuesta **real** del mock, con una prueba que la pide por HTTP a `$SIM_URL/mock/<id>` (`SIM_URL=http://simulador:8090`; la API también va en la red `iot`) y **falla (no se salta)** si el simulador no responde, dentro de `make test` (nada de fixtures del lado del backend que reemplacen al sistema externo); SSE de alertas; transacción ACID; RBAC y hash de contraseñas; usuarios de la demo sembrados al arrancar con **upsert** del hash de `DEMO_CLAVE` (cambiar la clave en `.env` y reiniciar basta); `/health` y `/metrics` con la fórmula del CONTRATO; sin cabeceras de seguridad (las pone Nginx); EXPLAIN en `db/explain/`; pruebas |
| Simulador IoT + mocks | `simulador/` | `<SK>/assets/simulador/` y resúmenes de Robótica, Inalámbricos, Tiempo real y Métricas | Ver «Simulación en tiempo real» (≤ 10 min) |
| IA / analítica | `analitica/` | `guia-casos.md` (recetas) y resúmenes de IA, Sistemas Inteligentes y Curso Libre Configuración 2 | El modelo del hilo conductor (pronóstico o puntaje explicable) con métrica de validación, prueba de sesgo si aplica y una función o endpoint que usa el backend |
| Frontend | `frontend/` | **`<SK>/references/frontend-design/SKILL.md`**, **`<SK>/references/frontend-mvp.md`**, `<SK>/assets/frontend-kit/` y el resumen de Arquitectura | Identidad propia del caso en `tokens.css`; kit copiado a `frontend/src/ui/`; pantallas del CONTRATO armadas con los arquetipos (panel operativo, monitor en vivo, cola, detalle, formulario); cada número con unidad, contexto, meta y estado; SSE con indicador de conexión; los 4 estados; i18n si el caso lo pide; **revisión con `capturas.mjs` sin problemas** |
| Infra + red + CI + ITIL ops | `docker-compose.yml`, `infra/`, `.github/`, `ops/` | resúmenes de Tecnología IP, Redes de Telecomunicaciones, Arquitectura, Administración de empresas de tecnología y Métricas | Compose con redes dmz, app, datos e iot, Nginx (incluye `/sim/` con SSE sin buffer), `mosquitto` si hay MQTT, healthchecks; `.env.example` (con `DEMO_CLAVE=123456` y `POSTGRES_PASSWORD=123456` fijos, regla 6; `JWT_SECRETO` y `SIM_TOKEN` aleatorios) y `.gitignore` raíz (`.env`, `node_modules`, `dist`, respaldos); las cabeceras de seguridad, solo en Nginx; CI; `ops/sla.sh`; backup y restauración; prueba de carga corta |
| QA + seguridad | `tests/e2e/`, `scripts/smoke.sh` | resúmenes de Seguridad, Riesgos y Análisis Diseño y Fabricación | Humo a partir de **`<SK>/assets/pruebas/smoke.sh`** (adapta lo marcado: hilo conductor primero, falla → incidente nuevo → resuelto, ingesta anónima → 401/403, conteo de tablas antes y después); SQLi, XSS y acceso sin rol; `tests/e2e/OWASP.md`; **las pruebas no dejan datos en la demo** (prefijo `prueba-` y borrado al salir). **No esperes a que el sistema corra:** escribe, valida en seco (`bash -n`, `py_compile`) y termina; tú las corres al integrar |

Omite los agentes que no apliquen y divide las áreas grandes. Encargo común (rellena lo que
va entre `<>`):

> Eres el agente <área> de un MVP con límite de tiempo. Lee `<OUT>/CONTRATO.md` y los
> resúmenes indicados en `<SK>/references/resumenes/`. Trabaja **solo** en <carpetas>.
> Si falta algo en el CONTRATO, decide lo mínimo razonable y anótalo. Si otra parte debe
> cambiar, no la toques: repórtalo. Tienes **<N> minutos** (`date +%s` contra
> `<OUT>/.inicio_impl`). A los <N−5> min deja de agregar funcionalidades y asegura que corre y que
> tus pruebas pasan. Prioriza el hilo conductor de punta a punta. Cita `[Curso NN]` solo en
> las decisiones no obvias. Al empezar y al terminar, agrega **tu propia** fila a
> `<OUT>/TIEMPOS.md` (`| <área> | inicio | fin | minutos |`, con `date +%H:%M:%S`).
>
> Termina con: qué hiciste, cómo correrlo, el comando de pruebas y su salida real
> (resumida), y las desviaciones del CONTRATO.

Calcula `N` = minutos restantes del límite − 8.

**Encargo extra del agente frontend** (se suma al común):

> Antes de escribir código, lee `<SK>/references/frontend-design/SKILL.md` y
> `<SK>/references/frontend-mvp.md`. El caso puede ser de cualquier rubro: diseña para **este**
> caso, no para el ejemplo.
> 1. Escribe el bloque «Identidad» de `tokens.css`, partiendo de §5 de `frontend-mvp.md`.
> 2. Copia `<SK>/assets/frontend-kit/ui` a `frontend/src/ui` y arma cada pantalla con un
>    arquetipo de §3. El ejemplo completo está en
>    `<SK>/assets/frontend-kit/ejemplo/PanelOperativo.tsx`.
> 3. No dejes ningún número sin unidad, contexto, meta y estado, ningún porcentaje sin su
>    absoluto ni ninguna gráfica sin ejes y unidades. El panel operativo y el detalle de
>    entidad llevan al menos una `GraficaSerie` con datos reales (tendencia o historial).
> 4. Cuando corra, ejecuta `node <SK>/scripts/capturas.mjs http://localhost:<puerto>
>    <OUT>/docs/capturas --rutas "<tus rutas>"` (con login: `--storage '{"<clave>":"<token>"}'`;
>    nunca un atajo de sesión en el código), corrige lo que marque y lo que veas en las
>    capturas contra la lista §6.
> 5. Entrega la lista de pantallas y la ruta de las capturas.

**Tú, mientras tanto:**
- Escribe un `Makefile` o `scripts/dev.sh` (`up`, `test`, `smoke`, `demo`) y un `README.md`
  con un comando. `demo` deja el hilo conductor **a mitad** (una entidad en curso y un
  incidente abierto) y no lo limpia.
- Al minuto 15: push de avance (`COMMIT_MSG="Avance: <qué ya corre>"`).
- Al minuto 22, o cuando terminen los agentes, integra:
  - levanta todo;
  - corre las pruebas y `scripts/smoke.sh`;
  - con el humo en verde: `COMMIT_MSG="Implementación integrada" bash SK/scripts/publicar_repo.sh OUT REPO`;
  - **revisión visual:**
    `node SK/scripts/capturas.mjs http://localhost:<puerto> OUT/docs/capturas --rutas "<rutas de la app>"`,
    **dos veces**: en reposo y después de `make demo` (las pantallas del hilo conductor con
    datos, no vacías). Mira las capturas contra la lista de `frontend-mvp.md` §6; lo que veas
    mal se corrige o se reporta, no queda como «detalle menor».
  - arregla, con agentes de arreglo en paralelo si hay varios arreglos independientes (los de
    interfaz, con las capturas como evidencia).
- **Minuto 30: congelado.** Lo que no funcione se quita y va a «Fuera del MVP».

**Puerta (obligatoria):** pega la salida real de las pruebas, del arranque y del humo (el
hilo conductor y la falla → incidente nuevo → resuelto, con `0 FAIL`) y `0 skipped` en las
pruebas de Adapters (todo otro skip se justifica en la respuesta). Si algo no se pudo
ejecutar, dilo.

## Simulación en tiempo real (dispositivos, IoT y mocks)

`SK/assets/simulador/` es un simulador **ya probado** en Python sin dependencias (sus pruebas
validan cada plantilla y su línea base sin falsas alarmas). **Todo lo que trae son ejemplos**:
el caso manda. Cada dispositivo físico del caso tiene su dispositivo simulado y cada sistema
externo su mock. La guía para adaptarlo está en `SK/assets/simulador/README.md`.

**Qué trae:** `simulador.py` (motor en tiempo real a `--hz`, con `--rapido` para acelerar, y
servidor HTTP con SSE y el panel en vivo en `/` para inyectar fallas y probar mocks),
`catalogo.json` (plantillas reutilizables de varios dominios: `python3 simulador.py --catalogo`),
`presets/` (hospitales, supermercados y fábrica), `README.md` y `test_simulador.py`.
**Modelos:** `primer_orden`, `segundo_orden`, `pid`, `senoidal`, `aleatorio`, `poisson`,
`enlace_rf`, `inventario`, `cadena_frio`, `signos_vitales`, **`expresion`** (una fórmula propia
en el JSON) y **`markov`** (estados con `estados_alarma`), con filtro de Kalman. **IoT:** flotas
con `cantidad` y `etiquetas`, bloque `iot` (batería, RSSI, pérdida, firmware), MQTT 3.1.1 real
(`--mqtt`) y/o reenvío HTTP (`--api` → `/lecturas` e `/incidentes`).

**Fallas:** `desconexion`, `deriva`, `fuera_de_rango`, `ruido`, `latencia`, `error`,
`bateria_baja` y `sin_cobertura`, por dispositivo o por grupo (`POST /grupo/falla`).
Los incidentes se abren tras 2 lecturas anómalas seguidas y se resuelven tras 3 normales y
5 s simulados sin violaciones (histéresis).

**Mocks** (`POST /mock/<id>`): latencia y tasa de error configurables, con respuesta JSON
realista y fallas `latencia` o `error`. Responden según un campo del request
(`respuestas_por`) y generan ids únicos (`{uuid}`, `{n}`): los datos del caso viajan desde el
mock (README §4).

**Encargo del agente simulador (≤ 10 min):**

1. `cp -R <SK>/assets/simulador <OUT>/simulador` y lee su `README.md`. Escribe
   `dispositivos.json` **para este caso**:
   - **Reutiliza primero:** `python3 simulador.py --catalogo` y arma la flota con
     `{"usa": "plantilla", "id": …, "cantidad": …, "etiquetas": …}`, cambiando solo rangos,
     parámetros y etiquetas.
   - También puedes partir del preset más cercano (`"incluye"` sirve para juntar varios).
   - Renombra, quita o agrega dispositivos, fallas, tópicos y mocks según el CONTRATO.
   - Todo lo físico del caso tiene su dispositivo, y cada dispositivo se traza a una frase
     del caso y lo consume el backend o la UI (quita los del preset que no cumplan). Lo que
     viene de un sistema (turnos, admisiones, inventario) es un mock, no un sensor.
   - Si ningún modelo encaja, usa `expresion` (fórmula) o `markov` (estados).
   - Solo como último recurso, agrega un modelo en Python con su prueba.
   - Si creaste un dispositivo o mock que sirve para otros casos, agrégalo también a
     `<SK>/assets/simulador/catalogo.json` (con `dominio` y `descripcion`), una entrada por
     línea y sin reformatear el archivo. No toques los presets de ejemplo.
2. Corre `python3 -m unittest test_simulador` en `<OUT>/simulador`, ajustando las pruebas de
   presets a tu configuración. Deben quedar en verde. Después,
   `python3 simulador.py --config dispositivos.json --linea-base 120 --hz <H> --rapido <R>`
   debe decir `0 falsas alarmas` (sin fallas, nada abre incidentes salvo los episodios
   declarados); si no, ajusta rangos o parámetros.
3. Prepara la ejecución:
   - un `Dockerfile` (`python:3.12-slim`, `CMD python simulador.py`);
   - variables `SIM_API_URL=http://api:8000/api`, `SIM_TOKEN` (el de la API),
     `SIM_MQTT=mosquitto:1883` (si aplica), `SIM_HZ` y `SIM_RAPIDO`;
   - una nota para el agente de infra: servicio `simulador` en la red `iot`, puerto 8090, y
     Nginx `location /sim/ { proxy_pass http://simulador:8090/; proxy_buffering off; }`.
4. Sin Docker:
   `python3 simulador.py --config dispositivos.json --api http://localhost:8000/api`.
5. Verifica en vivo:
   - `curl localhost:8090/salud`;
   - `curl -N -m 3 localhost:8090/stream`, que debe mostrar `event: lecturas`;
   - inyecta una falla y confirma el `event: evento` del incidente.
6. Toda pantalla o diagrama que muestre estos componentes los marca **(simulado)** o
   **(mock)**. La interfaz Adapter del backend (`DispositivoSimulado` / `DispositivoReal`
   stub, `PasarelaMock` / `PasarelaReal` stub) permite conectar el hardware real después.

## Fase 3 — Sincronizar el HTML y cerrar (≤ 3 min)

1. Actualiza `OUT/docs/arquitectura/` a **lo implementado**:
   - `"estado": "implementado"`;
   - `archivos`, `donde` y `codigo` con las rutas y el código reales;
   - la tabla de la flota IoT según el `simulador/dispositivos.json` final;
   - la sección **Puertos y accesos del README** con los puertos reales (`docker compose -p <proyecto> ps` y el
     `docker-compose.yml`): el publicado en el host, los internos de cada servicio y las URLs que
     de verdad responden (como enlaces), y los **accesos** reales: usuarios de la demo con su
     clave `123456` (regla 6), probados con un login; `--raiz` avisa si falta un
     puerto del compose, los enlaces o los accesos;
   - la cobertura del caso con su categoría final: **Implementado** solo si una prueba o un
     `curl` lo demuestra con un resultado útil; con un defecto conocido es Parcial y el
     defecto va a «Fuera del MVP»;
   - cada `payload` del recorrido se copia de una captura etiquetada en `OUT/docs/evidencia.txt`,
     incluidas las respuestas de los mocks (`formato-contenido.md`, regla 7); lo que no ocurre
     tal como se dibuja se corrige o lleva «simplificado» en `payload_titulo`;
   - cada métrica, umbral o fórmula que el HTML o la UI afirman se busca en el código (`grep`)
     y debe coincidir; si no, se corrige el texto o va a «Fuera del MVP»;
   - contrasta el CONTRATO con lo ejecutado: lo no hecho se marca, se quita del HTML y va a
     «Fuera del MVP»; cada desviación anotada se busca (`grep`) en `secciones/*.json` y se
     corrige el `detalle`; una sección del CONTRATO que contradiga una extensión se corrige.
   Si hay varios diagramas que ajustar, reparte entre agentes por sección.
2. Corre
   `python3 -I SK/scripts/construir_html.py OUT/docs/arquitectura OUT/docs/arquitectura.html --raiz OUT --evidencia OUT/docs/evidencia.txt`
   y `verificar_html.py`, y corrige hasta que no quede nada. Si publicaste el artifact,
   regenera la variante `--artifact` y vuelve a publicarla en el mismo enlace.
3. **`start.sh` para correrlo todo:** `cp SK/assets/plantillas/start.sh OUT/start.sh && chmod +x OUT/start.sh`.
   El `docker-compose.yml` declara `name: <proyecto>` para que `start.sh` encuentre los contenedores.
   Pruébalo con `OUT/start.sh --estado`. Hace esto:
   - revisa Docker y crea `.env` si falta;
   - compila el frontend si Nginx lo necesita;
   - levanta y espera a que todos los servicios estén sanos;
   - imprime cómo entrar: URL, panel `/sim/`, usuarios y claves.
   
   Opciones: `--abrir`, `--rapido`, `--estado`, `--detener`. En el README, «Cómo correr» empieza con `./start.sh`.
   **README con cómo entrar.** El agente de backend deja `OUT/usuarios-demo.json`
   (`[{"usuario", "rol", "puede"}]`). Con el sistema corriendo, ejecuta
   `python3 -I SK/scripts/accesos_readme.py OUT --proyecto <proyecto compose>`. El script escribe arriba
   del README la sección «Cómo entrar: puertos, URLs y credenciales», con:
   - cada URL como enlace, comprobada con curl;
   - servicios, puerto publicado e interno, y redes;
   - usuarios de la demo con la clave `123456`;
   - credenciales de BD, Grafana y broker;
   - los secretos de máquina solo por nombre.
   Debajo, a mano, van cómo correr (`make up`, `make test`, `make smoke`) y cómo detenerlo (`make down`).
4. **Último push al repositorio privado** (salvo `--sin-repo`):
   `bash SK/scripts/publicar_repo.sh OUT REPO "<nombre de la solución>: <una línea del caso>"`.
   El script completa el `.gitignore`, se detiene si encuentra un secreto (`.env`, llaves,
   tokens), hace commit y crea el repo **privado** con `gh` (o empuja si ya existe y es privado).
   Si falla por falta de `gh` o de sesión, el commit queda local: dilo en la respuesta.
5. Responde con:
   - el tiempo total y el de implementación;
   - el enlace del repo privado (la línea `REPO:` del script);
   - el enlace o la ruta del HTML;
   - el comando para correr todo: `./start.sh` (detener: `./start.sh --detener`);
   - las URLs (app, API y **panel del simulador** `/sim/`);
   - las pruebas que pasan;
   - **un guion de demo de 1 minuto** que recorre primero el hilo conductor del caso con sus
     datos (p. ej. integrar → deduplicar → consultar, o pedir → despachar → entregar); la
     falla inyectada → incidente → resolución es un paso adicional, no el centro;
   - qué está simulado o es mock;
   - la cobertura del caso;
   - lo que quedó fuera del MVP.

`OUT/docs/gestion.md` (acta, EDT, riesgos con ALE, RACI, Canvas, OKR, VPN y TIR) se escribe
solo si sobra tiempo y el usuario lo pide. No hagas commit salvo que lo pida.

## Mantenimiento del contenido embebido

Si llegan specs nuevas:

```bash
python3 -I ${CLAUDE_SKILL_DIR}/scripts/embeber_specs.py /ruta/a/_specs.zip
python3 -I ${CLAUDE_SKILL_DIR}/scripts/conocimiento.py pendientes
```

Por cada curso pendiente, lanza en paralelo un agente que lea completo
`references/cursos/<curso>.md` y reescriba `references/resumenes/<curso>.md` con este formato:
- la primera línea `<!-- hash: H -->`, con H = `conocimiento.py hash "<curso>"`;
- una sección `## NN - Tema` por video, con «Conceptos clave», «Reglas para el producto» y
  «Artefactos sugeridos»;
- al final, `## Aplicación al MVP`.

Después corre `conocimiento.py reglas`.
