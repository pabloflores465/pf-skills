---
name: implementacion-completa
description: Versión extensa de mvp-videos. A partir de un caso escrito (.docx/.pdf/.md) entrega en 2 h 45 min un sistema COMPLETO, no un MVP. No produce el HTML de mvp-videos. Primero el CONTRATO; después, en 45 min, el business case formal (Word y PDF) con portada UNIS, diagramas de todo (red física con switches y flujos, UML, ER, despliegue), análisis financiero calculado, riesgos, plan y recomendación; luego la implementación de todos los requerimientos del caso, en tres olas de agentes en paralelo, con dispositivos simulados y sistemas externos como mocks en tiempo real, pruebas, seguridad, observabilidad y despliegue; al final actualiza el business case con lo medido. Se desarrolla en la Mac y corre en Docker en macOS y en Windows (start.sh / start.ps1 / start.cmd), con una prueba de portabilidad que simula Windows desde la Mac. Sube el código y el documento a un repositorio privado de GitHub. Usa el contenido embebido de los 28 cursos de mvp-videos.
disable-model-invocation: true
argument-hint: "[ruta al caso .docx/.pdf/.md | idea] [--salida sistema/<nombre>] [--repo <nombre>] [--sin-repo] [--minutos 85] [--minutos-bc 45]"
---

# Implementación completa + business case

Argumentos recibidos: `$ARGUMENTS`

Esta skill **extiende `mvp-videos`**: usa su conocimiento embebido (257 videos de 28 cursos),
su motor de diagramas (solo para dibujar las figuras: esta skill **no entrega el HTML**), su simulador, su kit de frontend, sus pruebas y sus scripts. Todo lo
que dice `MV/SKILL.md` aplica aquí **salvo lo que esta skill cambia** (tiempos, alcance,
olas y business case).

## Rutas

- `SK` = `${CLAUDE_SKILL_DIR}` (si aparece sin sustituir: la carpeta de este `SKILL.md`).
- `MV` = la skill `mvp-videos`: `SK/../mvp-videos`. Si no existe, busca
  `~/.claude/skills/mvp-videos`. Si tampoco, detente y pide instalarla (viene en el mismo zip).
- `OUT` = `--salida` o `sistema/<slug>` en el directorio actual (ruta absoluta).
- `REPO` = `--repo` o `<slug>-completo`. `--sin-repo` no publica nada.
- `T_IMPL` = `--minutos` (85: del min 60 al 145) y `T_BC` = `--minutos-bc` (45: del min 15 al 60). Los minutos
  de este documento asumen esos valores. Si cambian, las fases siguientes se desplazan y la implementación
  se reparte en la misma proporción: esqueleto 5 min, ola 1 ≈ 30 %, ola 2 ≈ 50 % y ola 3 ≈ 20 % del resto.

Cuando leas `MV/SKILL.md`, su `SK` es `MV`. Pasa siempre rutas absolutas a los agentes.

## Reglas del juego

1. **Reloj: 2 h 45 min en total, en este orden:**

   | Min | Fase |
   |---|---|
   | 0–15 | Arranque y CONTRATO |
   | 15–60 | **Business case v1**, escrito desde el diseño |
   | 60–145 | Implementación en 3 olas |
   | 145–165 | Cierre: README, reporte, **business case final con lo medido** y repo |

   Anota cada fase y cada agente en `OUT/TIEMPOS.md`, igual que en mvp-videos. Si una ola se atrasa, recorta la ola siguiente, nunca la integración, las pruebas ni el cierre.
2. **Primero el diseño y el negocio, después el código.** El arranque y el CONTRATO (≤ 15 min entre los dos) y el business case v1 con sus diagramas (45 min) se entregan antes de implementar. Así la implementación persigue lo que el business case promete (KPIs, metas y alcance), y al final se actualiza con lo real. **No se genera el HTML de arquitectura** de mvp-videos: los diagramas van como figuras del documento.
3. **Completo, no mínimo.** Cada requerimiento del caso (incluidos los «desafíos
   adicionales») termina **Implementado**, con código, prueba y pantalla o endpoint. Solo
   puede quedar Simulado (hardware y dispositivos), Mock (sistemas externos de terceros) o
   Diseñado (algo que exige infraestructura real fuera de una laptop, p. ej. multi-región
   física; se implementa su versión local y se documenta el paso a producción). «Fuera» no
   existe salvo que el caso lo excluya.
4. **Lo físico se simula y lo externo es mock, en tiempo real** (`MV/assets/simulador/`).
5. **Nada de stubs.** Ningún endpoint devuelve datos fijos; ningún botón sin acción; ningún
   modelo de IA sin entrenar y sin métrica de evaluación.
6. **Siempre funcionando.** Al cierre de cada ola: `./start.sh`, `./start.sh --probar` (pruebas y humo
   dentro de Docker) y `probar_portabilidad.py --solo-estatico` en verde, y push al repo (regla 9). Lo que rompa el humo se arregla o se revierte antes de seguir.
7. **Todo sale de los cursos**: cada decisión cita `[Curso NN]` (ver `MV/references/`).
8. **Contraseñas de la demo: `123456`** (regla 6 de mvp-videos); secretos de máquina aleatorios.
9. **Repositorio privado desde el primer paso**, y se sube en cada hito (salvo `--sin-repo`). Se usa
   `COMMIT_MSG="<hito>" bash MV/scripts/publicar_repo.sh OUT REPO "<solución>: <caso>"`, que es idempotente:
   crea el repo privado la primera vez y después solo hace commit y push.

   | Cuándo | `COMMIT_MSG` |
   |---|---|
   | Fase 0, antes de todo | `Inicio: caso y estructura` |
   | CONTRATO terminado | `Diseño: CONTRATO y matriz de requerimientos` |
   | Business case v1 | `Business case v1 (diseño)` |
   | Esqueleto de módulos | `Esqueleto de módulos` |
   | Punto de control 1 en verde | `Ola 1: núcleo` |
   | Punto de control 2 en verde | `Ola 2: módulos` |
   | Ola 3 integrada | `Ola 3: seguridad, carga, resiliencia, UX y documentación` |
   | Cierre del sistema | `Sistema implementado` |
   | Business case final | `Business case final` |

   Se sube solo con el humo en verde. Si `gh` falla, se sigue trabajando y se reintenta en el siguiente hito.
10. **Corre en Docker en macOS y en Windows.** Se desarrolla en la Mac, pero quien lo evalúa puede
    abrirlo en Windows con Docker Desktop. El host solo necesita Docker: ver «Docker en macOS y Windows».

## Docker en macOS y Windows

Todo corre en contenedores Linux; el host no necesita Python, Node, `make` ni bash. Lo que en la Mac
funciona y en Windows se rompe, y cómo se evita (el agente de infra y tú lo cumplen desde la ola 1):

1. **Finales de línea.** `.gitattributes` de `SK/assets/plantillas/gitattributes` desde el **primer commit**:
   LF para todo lo que entra a un contenedor y CRLF solo para `.ps1`, `.cmd` y `.bat`. Git para Windows
   convierte a CRLF al clonar y un `.sh` con CRLF falla dentro del contenedor (`/bin/sh^M: not found`).
2. **Arquitectura.** La Mac es arm64 y un PC con Windows es amd64. Solo imágenes oficiales
   multiarquitectura; nada de `platform:` ni `FROM --platform=` fijos; si se descarga un binario, con
   `ARG TARGETARCH`; dependencias de Python con wheels para las dos (`psycopg[binary]`, no `psycopg2`).
3. **Nada se compila ni se ejecuta en el host.** El frontend se compila en un stage de Docker
   (`node` → `nginx`); migraciones, semilla y entrenamiento de modelos corren en contenedores.
4. **Datos en volúmenes con nombre**, nunca la carpeta de Postgres en el host (en Windows falla por
   permisos). Montajes del host solo para configuración y de solo lectura (`:ro`); nunca
   `node_modules` ni `.venv`. Un `.dockerignore` (plantilla) en **cada** contexto de build.
5. **Puertos** publicados desde `.env` (`"${WEB_PUERTO:-8080}:80"`), solo los necesarios (la web; la BD
   no), de 8080 en adelante: 80, 5000, 7000 y 5432 suelen estar ocupados (IIS, AirPlay, una BD local).
   Sin `container_name` ni `network_mode: host`. Entre contenedores, por nombre de servicio.
   **Redes sin `subnet` fija:** Docker elige rangos libres. Si el plan IP del CONTRATO pide subredes,
   van parametrizadas (`${SUBRED_APP:-172.28.20.0/24}`) y el script de arranque, antes de `up`, revisa
   `docker network inspect` y, si chocan con otra red (otro proyecto, VPN), elige un bloque libre y lo
   guarda en `.env`; si no, `up` falla con «Pool overlaps» en la máquina del evaluador.
6. **Scripts dentro de imágenes:** `ENTRYPOINT ["sh", "/app/entrypoint.sh"]` o `RUN chmod +x` (el bit de
   ejecución no sobrevive a Windows). Los healthchecks usan lo que trae la imagen (`python`, `wget`). Con `127.0.0.1`, no `localhost`:
   en alpine `localhost` resuelve a `::1` y nginx escucha solo IPv4, así que queda *unhealthy* aunque funcione.
7. **Mayúsculas exactas** en nombres de archivo e imports: Linux las distingue y macOS no.
   `git config core.ignorecase false` en OUT.
8. **Arranque y pruebas con un comando en cada sistema:**
   - `start.sh` (macOS/Linux, plantilla `MV/assets/plantillas/start.sh`);
   - `start.ps1` y `start.cmd` (Windows; doble clic en `start.cmd`), plantillas en `SK/assets/plantillas/`;
   - el camino Docker de estos scripts **no requiere nada más que Docker**: ni Python, ni Node en el host
     (la Mac trae Python 3.9 y Windows ninguno). Si un script delega en Python para el modo local, el modo
     Docker tiene su propia ruta en sh/PowerShell (crear `.env` con secretos, `up`, esperar `/health`);
   - las mismas opciones en los tres: levantar, `--abrir`, `--rapido`, `--estado`, `--probar` y `--detener`
     (en PowerShell, `-Abrir`, `-Probar`…);
   - `--probar` corre el servicio **`pruebas`** del perfil `pruebas` del compose: una imagen con bash, curl,
     python3 y pytest que ejecuta el pytest del backend y `scripts/smoke.sh` contra el proxy por la red
     interna (`BASE=http://<servicio web>`) y sale con el código de las pruebas. Así Windows prueba
     exactamente lo mismo que la Mac.
9. **`make` es solo un atajo de la Mac.** Cada objetivo (`up`, `test`, `smoke`, `backup`, `restore`) tiene
   en el README su comando `docker compose …` equivalente, que funciona igual en PowerShell.
10. **Memoria:** el stack completo arranca con ≤ 4 GB (lo que suele darle Docker Desktop en Windows).
    Si Prometheus y Grafana no caben, van en un perfil `observabilidad`.
11. **Verificación desde la Mac:** `python3 -I SK/scripts/probar_portabilidad.py OUT`.
    - Con `--solo-estatico` (segundos) en cada punto de control.
    - Completo, en segundo plano, desde el punto de control 2 (y otra vez en el cierre si cambió algo de
      Docker): clona con `core.autocrlf=true` (como Git para Windows), construye en
      `linux/amd64` (un PC con Windows; emulado en Apple Silicon), arranca con el script real (`pwsh
      start.ps1` si hay PowerShell 7 en la Mac; si no, `start.sh`) en un proyecto y puertos propios,
      comprueba `/health`, corre `pruebas` y deja `OUT/PORTABILIDAD.md`. Debe terminar sin FALLA.
    - No hay un Windows real en la Mac: lo que no se pudo probar (Docker Desktop de Windows, Windows
      PowerShell 5.1) se dice tal cual en la respuesta final.

## Material

| Archivo | Para qué |
|---|---|
| `MV/SKILL.md` | Método base: CONTRATO, simulador, frontend, QA (ignora sus fases del HTML) |
| `MV/references/reglas-mvp.md`, `mapa-cursos.md`, `casos/guia-casos.md` | Reglas de los 28 cursos y método para leer casos (con dos casos de referencia desglosados, solo como ejemplos de método) |
| `MV/references/resumenes/`, `cursos/` | Resúmenes por video y contenido literal (para `grep`) |
| `MV/references/formato-contenido.md` | Formato de los bloques de diagrama: `mapa` (topología física de red con equipos, medios, puertos y `flujos`; WAN; despliegue), `uml` (Mermaid), `entidades` (ER), `estados`. Ejemplos en `MV/assets/plano/ejemplo-vitalnet.json` (solo el formato) |
| `MV/assets/simulador/`, `frontend-kit/`, `pruebas/` | Simulador y mocks, kit de UI, humo |
| `MV/scripts/` | `leer_caso.py`, `construir_html.py`, `verificar_html.py`, `capturas.mjs`, `publicar_repo.sh` |
| `SK/references/business-case.md` | Estructura, reglas y reparto del business case |
| `SK/scripts/finanzas.py` | VPN, TIR, B/C, recuperación, sensibilidad y escenarios: **las cifras salen de aquí** |
| `SK/scripts/construir_documento.py` | Markdown → Word (.docx) + PDF con portada UNIS, índice y numeración |
| `SK/scripts/graficos.py` | Gráficos y matrices como PNG: barras, líneas, puente de valor, sensibilidad, dona, Gantt, matriz de calor de riesgos, cuadrantes (poder-interés), FODA, RACI y radar. Marca los anchos para página horizontal |
| `SK/scripts/vlsm_tabla.py` | Tabla VLSM calculada (red, máscara, puerta de enlace, broadcast, uso del bloque) para la sección de red |
| `SK/scripts/diagramas.py` | Dibuja como PNG los diagramas de `OUT/business-case/diagramas/*.json` (valida sintaxis y textos encimados; no deja HTML) |
| `SK/assets/autor.json`, `logo-unis.png` | Datos de la portada (autor, carné, carrera) y logo |
| `SK/assets/plantillas/` | `gitattributes` y `dockerignore` (se copian con punto al inicio), `start.ps1` y `start.cmd` para Windows |
| `SK/scripts/probar_portabilidad.py` | Revisa y prueba que el sistema corre en Docker en macOS y Windows; deja `OUT/PORTABILIDAD.md` |

## Fase 0 — Arranque (≤ 5 min)

Primero, **el repo**: `mkdir -p OUT`, un `README.md` mínimo (título del caso), `cp SK/assets/plantillas/gitattributes OUT/.gitattributes`,
`cp SK/assets/plantillas/dockerignore OUT/.dockerignore` (antes del primer commit: así ningún archivo entra con CRLF) y `COMMIT_MSG="Inicio: caso y estructura" bash MV/scripts/publicar_repo.sh OUT REPO "<caso en una línea>"`; da la URL al usuario; después `git -C OUT config core.ignorecase false`. Luego, en un mensaje, en paralelo: `date +%s > OUT/.inicio`;
`which docker node npm python3 gh pwsh`; `docker info --format '{{.Architecture}}'`; `gh auth status`; si no hay Chrome ni Chromium
(`construir_documento.py` y `diagramas.py` los usan para el PDF y las figuras), avisa ya, no en el minuto 40; `python3 -I MV/scripts/leer_caso.py
"<caso>" > OUT/CASO.md`; leer `MV/SKILL.md`, `reglas-mvp.md`, `mapa-cursos.md` y
`guia-casos.md`. Luego lee `OUT/CASO.md` y haz la **matriz de requerimientos**: cada
requerimiento, necesidad y desafío del caso es una fila `R#` con criterio de aceptación
verificable y el **módulo** que lo resuelve: de 6 a 10 módulos de negocio, con nombres del dominio
del caso. La skill sirve para **cualquier rubro**; los casos de referencia de mvp-videos son solo
ejemplos de cómo desglosar, nunca una plantilla que copiar. Patrones de módulo que suelen
aparecer: un **flujo central** (pedidos, solicitudes, atenciones, envíos), **predicción** (demanda,
ocupación, fraude, fallas), **optimización** (rutas, turnos, inventario, agenda), **canales con el
cliente** (web, móvil, notificaciones), **monitoreo en tiempo real** (IoT simulado),
**plataforma de datos y analítica**, **trazabilidad y auditoría**, **cumplimiento y privacidad**,
**integración con sistemas heredados** (mocks y estándares del sector) y **gestión del cambio**
(capacitación y adopción).

## Fase 1 — CONTRATO (≤ 10 min)

Escribe el CONTRATO como en la Fase 1a de mvp-videos (sin su Fase 1b: **no hay HTML**), con estos cambios:

- El CONTRATO lleva además:
  - la **matriz de requerimientos → módulo → prueba**;
  - la **tabla de módulos** con dueño (agente de la ola 2), carpeta, tablas, endpoints, pantallas y prueba de aceptación;
  - los **datos semilla realistas** (el volumen que pide el caso: sus sedes, tiendas o plantas, miles de clientes, pedidos o transacciones y 90 días de historia, generados con semilla fija);
  - los **requisitos no funcionales con cifra**: p95, disponibilidad, RTO/RPO y usuarios concurrentes.
- Lista en el CONTRATO los **diagramas** que irán en el business case (los dibuja el agente D en la Fase 2, formato en `MV/references/formato-contenido.md`):
  - casos de uso;
  - componentes;
  - clases y secuencia del hilo conductor, más **una secuencia por cada módulo con lógica propia**;
  - estados de las entidades con ciclo de vida;
  - actividad de los procesos de negocio e ITIL;
  - despliegue;
  - ER completo;
  - **topología física de red estilo Packet Tracer** (`"estilo": "packet-tracer"`): por sede tipo (internet, router, firewall, switch núcleo L3, switches de acceso, AP, servidores, equipos del rubro), con hostname y modelo o IP de cada equipo, puertos (Gi0/1, Fa0/1, Se0/1/0), VLAN y medios, y al menos 3 **flujos con nombre**;
  - si hay varias sedes o regiones, una **topología WAN** (sedes, enlaces WAN/VPN, nube);
  - la tabla VLSM.
  
  Ningún diagrama pasa de 12 nodos; si hace falta, se divide.
- Al terminar el CONTRATO: `COMMIT_MSG="Diseño: CONTRATO y matriz de requerimientos" bash MV/scripts/publicar_repo.sh OUT REPO` y `date +%s > OUT/.inicio_bc`. Al empezar la Fase 3: `date +%s > OUT/.inicio_impl`.

## Fase 2 — Business case v1 (min 15 → 60, antes de implementar)

Lee `SK/references/business-case.md` (estructura, reglas y reparto). Se escribe desde el
CONTRATO; lo que solo existe después de implementar queda marcado.

1. **(≤ 3 min)** Prepara el material:
   - `mkdir -p OUT/business-case/{secciones,img}`;
   - escribe `OUT/business-case/portada.json` con `tipo` «Business case», `titulo` (nombre de la solución), `subtitulo` (la promesa en una línea) y `caso` (el título del caso);
   - `mkdir -p OUT/business-case/diagramas`.
2. **(min 3 → 28)** Lanza **a la vez** (un mensaje, en primer plano) los agentes **D** y **B1–B5**:
   - **D (diagramas, ≤ 15 min).** Escribe un bloque por archivo en `OUT/business-case/diagramas/NN-<id>.json`, con `"seccion"` (7 solución, 8 diseño técnico —la mayoría—, 12 plan, 14 operación…), siguiendo la lista del CONTRATO, `formato-contenido.md` y sus reglas de legibilidad. Después corre `python3 -I SK/scripts/diagramas.py OUT/business-case/diagramas OUT/business-case/img` hasta que no queden errores ni textos encimados. Deja `img/diagramas.json`, que B3 usa para las figuras.
   - **B1–B5.** B5 escribe el capítulo 8, **Diseño técnico**: todo lo que cubría el HTML, con las figuras de D y la tabla VLSM de `SK/scripts/vlsm_tabla.py`. Cada uno:
   - escribe su `secciones/NN-<id>.md`;
   - cita `[Curso NN]` en el borrador;
   - donde el dato solo existirá al implementar (p95, disponibilidad y RPO/RTO medidos, métricas de los modelos, pruebas que pasan, capturas del sistema, enlace al repo), escribe **`[pendiente: qué dato y de dónde sale]`**: nunca un número inventado;
   - B2 corre `python3 -I SK/scripts/finanzas.py OUT/business-case/supuestos.json OUT/business-case/finanzas --graficos OUT/business-case/graficos` y usa sus cifras sin tocarlas. Las finanzas no dependen del código;
   - **gráficos antes que tablas** y matrices dibujadas como matriz (ver «Gráficos antes que tablas» en `business-case.md`). Cada agente escribe sus especificaciones en `OUT/business-case/graficos/` y tú las dibujas al unir: `python3 -I SK/scripts/graficos.py OUT/business-case/graficos OUT/business-case/img`.
3. **(min 28 → 38)** Escribe tú:
   - el resumen ejecutivo, las conclusiones y la recomendación;
   - las referencias APA y los anexos.
   
   Después une todo en `OUT/business-case/business-case.md`: `[[INDICE]]` y las secciones en orden.
4. **(min 38 → 43)** Construye la **v1**:
   ```bash
   python3 -I SK/scripts/construir_documento.py OUT/business-case/business-case.md \
     OUT/business-case/Business-Case-<Solucion> --portada OUT/business-case/portada.json --pdf \
     --requeridas "Resumen ejecutivo,Introducción,Contexto,Problema,Objetivos,Alcance,Alternativas,Solución,Diseño técnico,Análisis financiero,Riesgos,Cumplimiento,Plan de implementación,Gestión del cambio,Operación,Indicadores,Conclusiones,Referencias"
   ```
   En la v1 solo se aceptan los avisos de `[pendiente: …]` y de imágenes de capturas que aún no existen. Todo lo demás se corrige.
5. **(min 43 → 45)** Ejecuta `COMMIT_MSG="Business case v1 (diseño)" bash MV/scripts/publicar_repo.sh OUT REPO`. Entrega al usuario el `.docx` y el `.pdf` v1 y la URL del repo, y empieza a implementar.

## Fase 3 — Implementación en 3 olas (min 60 → 145)

### Arquitectura para que muchos agentes trabajen a la vez sin pisarse

Tú creas el esqueleto **antes** de la ola 1 (min 60 → 65) y lo subes (`Esqueleto de módulos`). Crea **todas** las carpetas de módulo del CONTRATO, no solo una:
- `backend/app/modulos/<modulo>/` con `__init__.py`, `rutas.py` (router vacío), `servicio.py`, `repositorio.py` y `tests/`. El `main.py` **descubre** los routers solo (`importlib` sobre `modulos/*/rutas.py`), así nadie edita `main.py` en la ola 2.
- `db/migraciones/001_nucleo.sql` (de la ola 1) y `db/migraciones/1NN_<modulo>.sql`, una por módulo, con el número reservado en el CONTRATO.
- `frontend/src/modulos/<modulo>/index.tsx`, que exporta `{ rutas, nav }`; `App.tsx` arma rutas y menú desde `modulos/*/index.tsx` (`import.meta.glob`).
- `simulador/dispositivos.json` y `mocks`, con una sección por módulo.
- `tests/e2e/<modulo>.sh`, llamados por `scripts/smoke.sh`.
- En el `docker-compose.yml` (con `name:`), el servicio **`pruebas`** del perfil `pruebas` (regla 8 de
  «Docker en macOS y Windows») y los puertos publicados desde `.env`; un `.dockerignore` en cada
  contexto de build (`backend/`, `frontend/`, `simulador/`).
- `start.sh` (de `MV/assets/plantillas/`), `start.ps1` y `start.cmd` (de `SK/assets/plantillas/`) desde el
  esqueleto, para que cada punto de control se pruebe con ellos.

### Ola 1 — Núcleo (min 65 → 90), hasta 6 agentes en un mensaje

| Agente | Entrega |
|---|---|
| Datos | Esquema núcleo (organización y sus unidades: sedes, tiendas, plantas o regiones; usuarios, roles y auditoría encadenada), semilla realista, índices con EXPLAIN, respaldo y restauración |
| Backend núcleo | `OUT/usuarios-demo.json` con cada usuario de la demo, su rol y qué puede hacer; Auth JWT + RBAC + rate limit, auditoría, `/health`, `/metrics` (fórmulas del CONTRATO), SSE, ingesta del simulador con token, incidentes ITIL, el **hilo conductor** de punta a punta |
| Simulador y mocks | Flota y mocks de todo el caso (`MV/assets/simulador/README.md`), por módulo, con fallas para la demo |
| Infra | Compose con redes por zona, Nginx con cabeceras de seguridad, Prometheus + Grafana (o `/metrics` + panel propio si no hay red), CI, `make up/test/smoke/backup/restore` con su equivalente `docker compose …` para Windows; cumple «Docker en macOS y Windows» (frontend compilado en un stage, volúmenes con nombre, puertos desde `.env`, servicio `pruebas`, ≤ 4 GB) |
| Frontend base | Identidad (`MV/references/frontend-design/SKILL.md` + `frontend-mvp.md`), kit, shell con menú dinámico, login, panel operativo, vista en vivo, incidentes, i18n (es/en) |
| QA | `scripts/smoke.sh` del hilo conductor, `tests/e2e/` por módulo (plantillas), pruebas de seguridad (SQLi, XSS, acceso sin rol), `tests/carga/`; la imagen y el comando del servicio `pruebas`, para que `--probar` corra todo dentro de Docker |

Si el entorno lanza los agentes en segundo plano aunque pidas primer plano, espera la notificación de **cada** uno antes del punto de control; nunca integres con un agente todavía corriendo.

**Punto de control 1 (min 90):**
- `./start.sh && ./start.sh --probar` en verde (o `make up && make test && make smoke`, que deben hacer lo mismo);
- `python3 -I SK/scripts/probar_portabilidad.py OUT --solo-estatico` sin FALLA;
- `COMMIT_MSG="Ola 1: núcleo" bash MV/scripts/publicar_repo.sh OUT REPO`;
- si algo falla, un agente lo arregla antes de lanzar la ola 2.

### Ola 2 — Módulos completos (min 90 → 130), 1 agente por módulo, hasta 8 a la vez

Si el CONTRATO tiene 9 o 10 módulos, junta los dos más chicos (por tablas y pantallas) en un solo agente
desde el CONTRATO: nunca una segunda tanda, que no cabe en la ola.

Encargo común: «Implementa el módulo `<m>` **completo** según el CONTRATO:
- **Carpetas tuyas:** migración `1NN`, `backend/app/modulos/<m>/`, `frontend/src/modulos/<m>/`, `tests/e2e/<m>.sh` y tu sección del simulador. No toques nada más; si necesitas algo del núcleo, anótalo en `OUT/PEDIDOS.md`.
- **Qué debe tener:**
  - lógica real (algoritmo, modelo o regla) con su prueba unitaria;
  - endpoints con RBAC y auditoría;
  - pantallas con los 4 estados;
  - datos semilla;
  - si hay IA: entrenamiento reproducible y métricas (AUC/MAE/MAPE) con su gráfica, y **equidad por grupo** si decide sobre personas;
  - si hay optimización: el algoritmo (heurística, programación entera o greedy con mejora local) y el **antes/después medido**.
- **Lo que promete el business case:** si `OUT/business-case/` define un KPI o una meta para tu módulo, expónlo en `/metrics` o en tu pantalla con la misma fórmula.
- **Para terminar:** `pytest` de tu módulo y `tests/e2e/<m>.sh` en verde. Anota tu fila en TIEMPOS.»

**Punto de control 2 (min 130):**
- atiende `PEDIDOS.md`;
- corre las pruebas completas y el humo (`./start.sh --probar`), `probar_portabilidad.py --solo-estatico` y `capturas.mjs` en todas las rutas;
- con eso en verde, lanza **en segundo plano** la prueba completa `python3 -I SK/scripts/probar_portabilidad.py OUT`
  (el build `linux/amd64` emulado puede tardar 10–20 min, sobre todo el del frontend): así el resultado está listo en el cierre;
- `COMMIT_MSG="Ola 2: módulos" bash MV/scripts/publicar_repo.sh OUT REPO`.

### Ola 3 — Endurecer (min 130 → 145), hasta 5 agentes

| Agente | Entrega |
|---|---|
| Seguridad | Revisión OWASP Top 10 con evidencia; cabeceras; secretos; dependencias; cumplimiento: tabla norma → control → archivo |
| Rendimiento | Prueba de carga con p95 contra la meta; EXPLAIN de las 5 consultas más usadas; caché donde convenga |
| Resiliencia | Simulacro de respaldo y restauración (RPO/RTO medidos), runbook de incidentes, DRP |
| UX | `capturas.mjs` sin problemas en 1440 y 390 px, claro y oscuro; accesibilidad básica (foco, contraste, etiquetas) |
| Documentación | README (correr en macOS **y en Windows**, usuarios `123456`, URLs, tabla `make` → `docker compose`), OpenAPI exportado, ADRs de las 5 decisiones clave, manual de usuario por rol |

## Fase 4 — Cierre: sincronizar y actualizar (min 145 → 165)

1. **(≤ 8 min)** Cierra el sistema:
   - **`OUT/start.sh`**, **`OUT/start.ps1`** y **`OUT/start.cmd`** (ya vienen del esqueleto; si no, de las plantillas; el compose declara `name:`): un solo comando que levanta todo, espera a que esté sano y muestra URLs, usuarios y claves (`--abrir`, `--rapido`, `--estado`, `--probar`, `--detener`). Pruébalo con `--estado`;
   - revisa `OUT/PORTABILIDAD.md` de la prueba lanzada en el punto de control 2. Si tiene FALLA, o si después cambiaste un Dockerfile, el compose o los `start.*`, corrígelo y vuelve a lanzarla en segundo plano mientras haces el paso 2;
   - **sin HTML**: lo que mvp-videos pone en el HTML va al README y a `REPORTE.md`. La sección de acceso del README la escribe `python3 -I MV/scripts/accesos_readme.py OUT --proyecto <compose>`, con el sistema corriendo y `OUT/usuarios-demo.json` dejado por el backend: URLs comprobadas, servicios con puerto publicado e interno, usuarios con clave `123456` y demás credenciales. Debajo van cómo correr y cómo detener **en macOS (`./start.sh`) y en Windows (`start.cmd` o `.\start.ps1`, con Docker Desktop en modo Linux)**, más la tabla `make` → `docker compose`;
   - cobertura final: Implementado solo si una prueba lo demuestra.

   Escribe también `OUT/REPORTE.md`:
   - requerimiento → módulo → prueba → resultado;
   - métricas medidas (p95, disponibilidad, RPO y RTO del simulacro, métricas de los modelos);
   - tiempos.
2. **(≤ 10 min) Actualiza el business case con lo real:**
   - `grep -n "\[pendiente" OUT/business-case/secciones/*.md`: reemplaza cada marcador con el dato medido de `REPORTE.md`, `/metrics` o las pruebas; si algo no se logró, dilo y ajusta el texto, no el dato;
   - si la implementación cambió algo de un diagrama (puertos, IP, componentes), corrige su JSON y vuelve a correr `diagramas.py`; copia 4–6 capturas finales del sistema a `img/`;
   - si la implementación cambió un supuesto (alcance, costo de nube, número de módulos), corrige `supuestos.json` y vuelve a correr `finanzas.py`. Las cifras del resumen y de las conclusiones (`grep`) deben coincidir con `finanzas.json`;
   - reconstruye hasta **0 avisos**, revisa la extensión (25–40 páginas) y la portada.
   Con `PORTABILIDAD.md` sin FALLA, ejecuta `COMMIT_MSG="Sistema implementado" bash MV/scripts/publicar_repo.sh OUT REPO`.
3. **(≤ 2 min)** Con el business case reconstruido, ejecuta `COMMIT_MSG="Business case final" bash MV/scripts/publicar_repo.sh OUT REPO`.

## Respuesta final

- El enlace del **repo privado**.
- Las rutas del `.docx` y del `.pdf` (versión final; la v1 queda en el historial del repo).
- La tabla de tiempos.
- Cómo correr el sistema: en macOS `./start.sh` (y `./start.sh --detener`); en Windows `start.cmd` o `.\start.ps1` (y `-Detener`); URLs y usuarios con clave `123456`.
- La portabilidad: el resultado de `PORTABILIDAD.md` y lo que no se pudo probar sin un Windows real.
- La cobertura: cuántos requerimientos quedaron Implementados, Simulados o Mock.
- Las métricas medidas.
- Los indicadores financieros: VPN, TIR, B/C y recuperación.
- La recomendación del business case.
- Lo que faltó, dicho tal cual.
