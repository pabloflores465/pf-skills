---
name: complete-implementation
description: Extended version of mvp-videos. Starting from a written case (.docx/.pdf/.md), it delivers in 2 h 45 min a COMPLETE system, not an MVP. It does not produce the mvp-videos HTML. First the CONTRACT; then, in 45 min, the formal business case (Word and PDF) with a UNIS cover, diagrams for everything (physical network with switches and flows, UML, ER, deployment), calculated financial analysis, risks, plan and recommendation; then the implementation of every requirement in the case, in three waves of parallel agents, with simulated devices and external systems as real-time mocks, tests, security, observability and deployment; at the end it updates the business case with what was measured. It is developed on the Mac and runs in Docker on macOS and Windows (start.sh / start.ps1 / start.cmd), with a portability test that simulates Windows from the Mac. It uploads the code and the document to a private GitHub repository. It uses the embedded content of the 28 mvp-videos courses.
disable-model-invocation: true
argument-hint: "[path to the case .docx/.pdf/.md | idea] [--salida sistema/<name>] [--repo <name>] [--sin-repo] [--minutos 85] [--minutos-bc 45]"
---

# Full implementation + business case

Arguments received: `$ARGUMENTS`

This skill **extends `mvp-videos`**: it uses its embedded knowledge (257 videos from 28 courses),
its diagram engine (only to draw the figures: this skill **does not deliver the HTML**), its simulator, its frontend kit, its tests and its scripts. Everything
`MV/SKILL.md` says applies here **except what this skill changes** (times, scope,
waves and business case).

## Paths

- `SK` = `${CLAUDE_SKILL_DIR}` (if it appears unsubstituted: this `SKILL.md`'s folder).
- `MV` = the `mvp-videos` skill: `SK/../mvp-videos`. If it does not exist, look for
  `~/.claude/skills/mvp-videos`. If that is missing too, stop and ask for it to be installed (it comes in the same zip).
- `OUT` = `--salida` or `sistema/<slug>` in the current directory (absolute path).
- `REPO` = `--repo` or `<slug>-completo`. `--sin-repo` publishes nothing.
- `T_IMPL` = `--minutos` (85: from min 60 to 145) and `T_BC` = `--minutos-bc` (45: from min 15 to 60). The minutes
  in this document assume those values. If they change, the following phases shift and the implementation
  is split in the same proportion: skeleton 5 min, wave 1 ≈ 30 %, wave 2 ≈ 50 % and wave 3 ≈ 20 % of the remainder.

When you read `MV/SKILL.md`, its `SK` is `MV`. Always pass absolute paths to the agents.

## Rules of the game

1. **Clock: 2 h 45 min total, in this order:**

   | Min | Phase |
   |---|---|
   | 0–15 | Kickoff and CONTRACT |
   | 15–60 | **Business case v1**, written from the design |
   | 60–145 | Implementation in 3 waves |
   | 145–165 | Close: README, report, **final business case with what was measured** and repo |

   Record every phase and every agent in `OUT/TIEMPOS.md`, as in mvp-videos. If a wave falls behind, cut the next wave, never the integration, the tests or the close.
2. **Design and business first, code after.** The kickoff and the CONTRACT (≤ 15 min between the two) and business case v1 with its diagrams (45 min) are delivered before implementing. That way the implementation pursues what the business case promises (KPIs, goals and scope), and at the end it is updated with the real data. **The architecture HTML** from mvp-videos **is not generated**: the diagrams go as figures in the document.
3. **Complete, not minimal.** Every requirement in the case (including the "additional
   challenges") ends **Implemented**, with code, test and screen or endpoint. Only
   the following may remain Simulated (hardware and devices), Mock (third-party external systems) or
   Designed (something that requires real infrastructure outside a laptop, e.g. physical
   multi-region; its local version is implemented and the path to production is documented). "Out" does not
   exist unless the case excludes it.
4. **Physical things are simulated and external ones are mocked, in real time** (`MV/assets/simulador/`).
5. **No stubs.** No endpoint returns fixed data; no button without an action; no
   AI model without training and without an evaluation metric.
6. **Always working.** At the close of each wave: `./start.sh`, `./start.sh --probar` (tests and smoke
   inside Docker) and `probar_portabilidad.py --solo-estatico` in green, and push to the repo (rule 9). Whatever breaks the smoke run is fixed or reverted before continuing.
7. **Everything comes from the courses**: every decision cites `[Curso NN]` (see `MV/references/`).
8. **Demo passwords: `123456`** (rule 6 of mvp-videos); machine secrets random.
9. **Private repository from the first step**, and it is pushed at every milestone (unless `--sin-repo`). Use
   `COMMIT_MSG="<hito>" bash MV/scripts/publicar_repo.sh OUT REPO "<solución>: <caso>"`, which is idempotent:
   it creates the private repo the first time and afterwards only commits and pushes.

   | When | `COMMIT_MSG` |
   |---|---|
   | Phase 0, before everything | `Inicio: caso y estructura` |
   | CONTRACT finished | `Diseño: CONTRATO y matriz de requerimientos` |
   | Business case v1 | `Business case v1 (diseño)` |
   | Module skeleton | `Esqueleto de módulos` |
   | Checkpoint 1 green | `Ola 1: núcleo` |
   | Checkpoint 2 green | `Ola 2: módulos` |
   | Wave 3 integrated | `Ola 3: seguridad, carga, resiliencia, UX y documentación` |
   | System close | `Sistema implementado` |
   | Final business case | `Business case final` |

   It is only pushed with the smoke run green. If `gh` fails, keep working and retry at the next milestone.
10. **Runs in Docker on macOS and Windows.** It is developed on the Mac, but whoever evaluates it may
    open it on Windows with Docker Desktop. The host only needs Docker: see "Docker on macOS and Windows".

## Docker on macOS and Windows

Everything runs in Linux containers; the host needs no Python, Node, `make` or bash. What works on the Mac
and breaks on Windows, and how it is avoided (the infrastructure agent and you comply with it from wave 1):

1. **Line endings.** `.gitattributes` from `SK/assets/plantillas/gitattributes` from the **first commit**:
   LF for everything that enters a container and CRLF only for `.ps1`, `.cmd` and `.bat`. Git for Windows
   converts to CRLF on clone and a `.sh` with CRLF fails inside the container (`/bin/sh^M: not found`).
2. **Architecture.** The Mac is arm64 and a Windows PC is amd64. Only official
   multi-architecture images; no fixed `platform:` or `FROM --platform=`; if a binary is downloaded, use
   `ARG TARGETARCH`; Python dependencies with wheels for both (`psycopg[binary]`, not `psycopg2`).
3. **Nothing is compiled or run on the host.** The frontend is built in a Docker stage
   (`node` → `nginx`); migrations, seed and model training run in containers.
4. **Data in named volumes**, never the Postgres folder on the host (it fails on Windows due to
   permissions). Host mounts only for configuration and read-only (`:ro`); never
   `node_modules` or `.venv`. A `.dockerignore` (template) in **every** build context.
5. **Ports** published from `.env` (`"${WEB_PUERTO:-8080}:80"`), only the necessary ones (the web; not the DB),
   from 8080 onward: 80, 5000, 7000 and 5432 are usually taken (IIS, AirPlay, a local DB).
   No `container_name` or `network_mode: host`. Between containers, by service name.
   **Networks without a fixed `subnet`:** Docker picks free ranges. If the CONTRACT's IP plan asks for subnets,
   they are parameterized (`${SUBRED_APP:-172.28.20.0/24}`) and the startup script, before `up`, checks
   `docker network inspect` and, if they clash with another network (another project, VPN), picks a free block and
   saves it in `.env`; otherwise `up` fails with "Pool overlaps" on the evaluator's machine.
6. **Scripts inside images:** `ENTRYPOINT ["sh", "/app/entrypoint.sh"]` or `RUN chmod +x` (the execute
   bit does not survive Windows). Healthchecks use what the image brings (`python`, `wget`). Use `127.0.0.1`, not `localhost`:
   in alpine `localhost` resolves to `::1` and nginx listens only on IPv4, so it stays *unhealthy* even though it works.
7. **Exact case** in file names and imports: Linux distinguishes it and macOS does not.
   `git config core.ignorecase false` in OUT.
8. **Startup and tests with one command on each system:**
   - `start.sh` (macOS/Linux, template `MV/assets/plantillas/start.sh`);
   - `start.ps1` and `start.cmd` (Windows; double-click `start.cmd`), templates in `SK/assets/plantillas/`;
   - the Docker path of these scripts **requires nothing more than Docker**: no Python, no Node on the host
     (the Mac ships Python 3.9 and Windows none). If a script delegates to Python for local mode, the Docker
     mode has its own path in sh/PowerShell (create `.env` with secrets, `up`, wait for `/health`);
   - the same options in all three: start, `--abrir`, `--rapido`, `--estado`, `--probar` and `--detener`
     (in PowerShell, `-Abrir`, `-Probar`…);
   - `--probar` runs the **`pruebas`** service of the `pruebas` profile of the compose: an image with bash, curl,
     python3 and pytest that runs the backend pytest and `scripts/smoke.sh` against the proxy over the internal
     network (`BASE=http://<servicio web>`) and exits with the test code. That way Windows tests
     exactly the same as the Mac.
9. **`make` is only a Mac shortcut.** Every target (`up`, `test`, `smoke`, `backup`, `restore`) has
   its equivalent `docker compose …` command in the README, which works the same in PowerShell.
10. **Memory:** the full stack starts with ≤ 4 GB (what Docker Desktop on Windows usually gives it).
    If Prometheus and Grafana do not fit, they go in an `observabilidad` profile.
11. **Verification from the Mac:** `python3 -I SK/scripts/probar_portabilidad.py OUT`.
    - With `--solo-estatico` (seconds) at every checkpoint.
    - Full, in the background, from checkpoint 2 (and again at the close if anything
      Docker-related changed): it clones with `core.autocrlf=true` (like Git for Windows), builds for
      `linux/amd64` (a Windows PC; emulated on Apple Silicon), starts with the real script (`pwsh
      start.ps1` if PowerShell 7 is on the Mac; otherwise `start.sh`) in its own project and ports,
      checks `/health`, runs `pruebas` and leaves `OUT/PORTABILIDAD.md`. It must finish with no FALLA.
    - There is no real Windows on the Mac: what could not be tested (Windows Docker Desktop, Windows
      PowerShell 5.1) is stated as such in the final answer.

## Material

| File | What for |
|---|---|
| `MV/SKILL.md` | Base method: CONTRACT, simulator, frontend, QA (ignore its HTML phases) |
| `MV/references/reglas-mvp.md`, `mapa-cursos.md`, `casos/guia-casos.md` | Rules of the 28 courses and method for reading cases (with two reference cases broken down, only as examples of method) |
| `MV/references/resumenes/`, `cursos/` | Per-video summaries and literal content (for `grep`) |
| `MV/references/formato-contenido.md` | Format of the diagram blocks: `mapa` (physical network topology with equipment, media, ports and `flujos`; WAN; deployment), `uml` (Mermaid), `entidades` (ER), `estados`. Examples in `MV/assets/plano/ejemplo-vitalnet.json` (format only) |
| `MV/assets/simulador/`, `frontend-kit/`, `pruebas/` | Simulator and mocks, UI kit, smoke |
| `MV/scripts/` | `leer_caso.py`, `construir_html.py`, `verificar_html.py`, `capturas.mjs`, `publicar_repo.sh` |
| `SK/references/business-case.md` | Structure, rules and split of the business case |
| `SK/scripts/finanzas.py` | NPV, IRR, B/C, payback, sensitivity and scenarios: **the figures come from here** |
| `SK/scripts/construir_documento.py` | Markdown → Word (.docx) + PDF with UNIS cover, table of contents and numbering |
| `SK/scripts/graficos.py` | Charts and matrices as PNG: bars, lines, value bridge, sensitivity, donut, Gantt, risk heat map, quadrants (power-interest), SWOT, RACI and radar. Marks widths for landscape pages |
| `SK/scripts/vlsm_tabla.py` | Calculated VLSM table (network, mask, gateway, broadcast, block usage) for the network section |
| `SK/scripts/diagramas.py` | Draws the diagrams from `OUT/business-case/diagramas/*.json` as PNG (validates syntax and overlapping text; leaves no HTML) |
| `SK/assets/autor.json`, `logo-unis.png` | Cover data (author, student ID, degree) and logo |
| `SK/assets/plantillas/` | `gitattributes` and `dockerignore` (copied with a leading dot), `start.ps1` and `start.cmd` for Windows |
| `SK/scripts/probar_portabilidad.py` | Checks and tests that the system runs in Docker on macOS and Windows; leaves `OUT/PORTABILIDAD.md` |

## Phase 0 — Kickoff (≤ 5 min)

First, **the repo**: `mkdir -p OUT`, a minimal `README.md` (case title), `cp SK/assets/plantillas/gitattributes OUT/.gitattributes`,
`cp SK/assets/plantillas/dockerignore OUT/.dockerignore` (before the first commit: so no file enters with CRLF) and `COMMIT_MSG="Inicio: caso y estructura" bash MV/scripts/publicar_repo.sh OUT REPO "<caso en una línea>"`; give the URL to the user; then `git -C OUT config core.ignorecase false`. Then, in one message, in parallel: `date +%s > OUT/.inicio`;
`which docker node npm python3 gh pwsh`; `docker info --format '{{.Architecture}}'`; `gh auth status`; if there is no Chrome or Chromium
(`construir_documento.py` and `diagramas.py` use them for the PDF and figures), warn right away, not at minute 40; `python3 -I MV/scripts/leer_caso.py
"<caso>" > OUT/CASO.md`; read `MV/SKILL.md`, `reglas-mvp.md`, `mapa-cursos.md` and
`guia-casos.md`. Then read `OUT/CASO.md` and build the **requirements matrix**: every
requirement, need and challenge in the case is an `R#` row with a verifiable acceptance criterion
and the **module** that solves it: 6 to 10 business modules, with names from the case's
domain. The skill works for **any industry**; the mvp-videos reference cases are only
examples of how to break things down, never a template to copy. Module patterns that usually
appear: a **core flow** (orders, requests, service cases, shipments), **prediction** (demand,
occupancy, fraud, failures), **optimization** (routes, shifts, inventory, scheduling), **customer
channels** (web, mobile, notifications), **real-time monitoring** (simulated IoT),
**data and analytics platform**, **traceability and auditing**, **compliance and privacy**,
**integration with legacy systems** (mocks and industry standards) and **change management**
(training and adoption).

## Phase 1 — CONTRACT (≤ 10 min)

Write the CONTRACT as in Phase 1a of mvp-videos (without its Phase 1b: **there is no HTML**), with these changes:

- The CONTRACT also carries:
  - the **requirements → module → test matrix**;
  - the **module table** with owner (wave 2 agent), folder, tables, endpoints, screens and acceptance test;
  - the **realistic seed data** (the volume the case asks for: its sites, stores or plants, thousands of customers, orders or transactions and 90 days of history, generated with a fixed seed);
  - the **non-functional requirements with a figure**: p95, availability, RTO/RPO and concurrent users.
- List in the CONTRACT the **diagrams** that will go in the business case (agent D draws them in Phase 2, format in `MV/references/formato-contenido.md`):
  - use cases;
  - components;
  - classes and sequence of the primary flow, plus **one sequence per module with its own logic**;
  - states of the entities with a life cycle;
  - activity of the business and ITIL processes;
  - deployment;
  - full ER;
  - **Packet Tracer-style physical network topology** (`"estilo": "packet-tracer"`): per site type (internet, router, firewall, L3 core switch, access switches, AP, servers, industry equipment), with hostname and model or IP of each device, ports (Gi0/1, Fa0/1, Se0/1/0), VLANs and media, and at least 3 **named flows**;
  - if there are several sites or regions, a **WAN topology** (sites, WAN/VPN links, cloud);
  - the VLSM table.
  
  No diagram has more than 12 nodes; if needed, split it.
- When the CONTRACT is finished: `COMMIT_MSG="Diseño: CONTRATO y matriz de requerimientos" bash MV/scripts/publicar_repo.sh OUT REPO` and `date +%s > OUT/.inicio_bc`. When Phase 3 starts: `date +%s > OUT/.inicio_impl`.

## Phase 2 — Business case v1 (min 15 → 60, before implementing)

Read `SK/references/business-case.md` (structure, rules and split). It is written from the
CONTRACT; anything that only exists after implementation is marked.

1. **(≤ 3 min)** Prepare the material:
   - `mkdir -p OUT/business-case/{secciones,img}`;
   - write `OUT/business-case/portada.json` with `tipo` "Business case", `titulo` (solution name), `subtitulo` (the promise in one line) and `caso` (the case title);
   - `mkdir -p OUT/business-case/diagramas`.
2. **(min 3 → 28)** Launch **at once** (one message, in the foreground) agents **D** and **B1–B5**:
   - **D (diagrams, ≤ 15 min).** Write one block per file in `OUT/business-case/diagramas/NN-<id>.json`, with `"seccion"` (7 solution, 8 technical design —most—, 12 plan, 14 operation…), following the CONTRACT list, `formato-contenido.md` and its legibility rules. Then run `python3 -I SK/scripts/diagramas.py OUT/business-case/diagramas OUT/business-case/img` until no errors or overlapping text remain. Leave `img/diagramas.json`, which B3 uses for the figures.
   - **B1–B5.** B5 writes chapter 8, **Technical design**: everything the HTML covered, with D's figures and the VLSM table from `SK/scripts/vlsm_tabla.py`. Each one:
   - writes its `secciones/NN-<id>.md`;
   - cites `[Curso NN]` in the draft;
   - where the data will only exist once implemented (p95, measured availability and RPO/RTO, model metrics, passing tests, system screenshots, link to the repo), writes **`[pendiente: what data and where it comes from]`**: never a made-up number;
   - B2 runs `python3 -I SK/scripts/finanzas.py OUT/business-case/supuestos.json OUT/business-case/finanzas --graficos OUT/business-case/graficos` and uses its figures without touching them. Finance does not depend on the code;
   - **charts before tables** and matrices drawn as matrices (see "Charts before tables" in `business-case.md`). Each agent writes its specifications in `OUT/business-case/graficos/` and you draw them when merging: `python3 -I SK/scripts/graficos.py OUT/business-case/graficos OUT/business-case/img`.
3. **(min 28 → 38)** You write:
   - the executive summary, the conclusions and the recommendation;
   - the APA references and the appendices.
   
   Then merge everything into `OUT/business-case/business-case.md`: `[[INDICE]]` and the sections in order.
4. **(min 38 → 43)** Build **v1**:
   ```bash
   python3 -I SK/scripts/construir_documento.py OUT/business-case/business-case.md \
     OUT/business-case/Business-Case-<Solucion> --portada OUT/business-case/portada.json --pdf \
     --requeridas "Resumen ejecutivo,Introducción,Contexto,Problema,Objetivos,Alcance,Alternativas,Solución,Diseño técnico,Análisis financiero,Riesgos,Cumplimiento,Plan de implementación,Gestión del cambio,Operación,Indicadores,Conclusiones,Referencias"
   ```
   In v1 only warnings about `[pendiente: …]` and screenshots that do not exist yet are accepted. Everything else is fixed.
5. **(min 43 → 45)** Run `COMMIT_MSG="Business case v1 (diseño)" bash MV/scripts/publicar_repo.sh OUT REPO`. Give the user the v1 `.docx` and `.pdf` and the repo URL, and start implementing.

## Phase 3 — Implementation in 3 waves (min 60 → 145)

### Architecture so many agents work at once without stepping on each other

You create the skeleton **before** wave 1 (min 60 → 65) and push it (`Esqueleto de módulos`). Create **all** the module folders from the CONTRACT, not just one:
- `backend/app/modulos/<modulo>/` with `__init__.py`, `rutas.py` (empty router), `servicio.py`, `repositorio.py` and `tests/`. `main.py` **discovers** the routers on its own (`importlib` over `modulos/*/rutas.py`), so nobody edits `main.py` in wave 2.
- `db/migraciones/001_nucleo.sql` (from wave 1) and `db/migraciones/1NN_<modulo>.sql`, one per module, with the number reserved in the CONTRACT.
- `frontend/src/modulos/<modulo>/index.tsx`, which exports `{ rutas, nav }`; `App.tsx` builds routes and menu from `modulos/*/index.tsx` (`import.meta.glob`).
- `simulador/dispositivos.json` and `mocks`, with one section per module.
- `tests/e2e/<modulo>.sh`, called by `scripts/smoke.sh`.
- In `docker-compose.yml` (with `name:`), the **`pruebas`** service of the `pruebas` profile (rule 8 of
  "Docker on macOS and Windows") and the ports published from `.env`; a `.dockerignore` in every
  build context (`backend/`, `frontend/`, `simulador/`).
- `start.sh` (from `MV/assets/plantillas/`), `start.ps1` and `start.cmd` (from `SK/assets/plantillas/`) from the
  skeleton, so every checkpoint is tested with them.

### Wave 1 — Core (min 65 → 90), up to 6 agents in one message

| Agent | Deliverable |
|---|---|
| Data | Core schema (organization and its units: sites, stores, plants or regions; users, roles and chained auditing), realistic seed, indexes with EXPLAIN, backup and restore |
| Core backend | `OUT/usuarios-demo.json` with each demo user, their role and what they can do; JWT Auth + RBAC + rate limit, auditing, `/health`, `/metrics` (CONTRACT formulas), SSE, simulator ingest with token, ITIL incidents, the **primary flow** end to end |
| Simulator and mocks | Fleet and mocks for the whole case (`MV/assets/simulador/README.md`), per module, with failures for the demo |
| Infra | Compose with networks per zone, Nginx with security headers, Prometheus + Grafana (or `/metrics` + own panel if there is no network), CI, `make up/test/smoke/backup/restore` with its `docker compose …` equivalent for Windows; complies with "Docker on macOS and Windows" (frontend built in a stage, named volumes, ports from `.env`, `pruebas` service, ≤ 4 GB) |
| Base frontend | Identity (`MV/references/frontend-design/SKILL.md` + `frontend-mvp.md`), kit, shell with dynamic menu, login, operations panel, live view, incidents, i18n (es/en) |
| QA | `scripts/smoke.sh` for the primary flow, `tests/e2e/` per module (templates), security tests (SQLi, XSS, access without a role), `tests/carga/`; the image and command of the `pruebas` service, so that `--probar` runs everything inside Docker |

If the environment launches the agents in the background even though you ask for the foreground, wait for the notification of **each** one before the checkpoint; never integrate with an agent still running.

**Checkpoint 1 (min 90):**
- `./start.sh && ./start.sh --probar` in green (or `make up && make test && make smoke`, which must do the same);
- `python3 -I SK/scripts/probar_portabilidad.py OUT --solo-estatico` with no FALLA;
- `COMMIT_MSG="Ola 1: núcleo" bash MV/scripts/publicar_repo.sh OUT REPO`;
- if something fails, an agent fixes it before launching wave 2.

### Wave 2 — Complete modules (min 90 → 130), 1 agent per module, up to 8 at a time

If the CONTRACT has 9 or 10 modules, merge the two smallest (by tables and screens) into a single agent
from the CONTRACT: never a second batch, it does not fit in the wave.

Common brief: "Implement module `<m>` **completely** according to the CONTRACT:
- **Your folders:** migration `1NN`, `backend/app/modulos/<m>/`, `frontend/src/modulos/<m>/`, `tests/e2e/<m>.sh` and your section of the simulator. Do not touch anything else; if you need something from the core, note it in `OUT/PEDIDOS.md`.
- **What it must have:**
  - real logic (algorithm, model or rule) with its unit test;
  - endpoints with RBAC and auditing;
  - screens with the 4 states;
  - seed data;
  - if there is AI: reproducible training and metrics (AUC/MAE/MAPE) with their chart, and **fairness by group** if it decides about people;
  - if there is optimization: the algorithm (heuristic, integer programming or greedy with local improvement) and the **measured before/after**.
- **What the business case promises:** if `OUT/business-case/` defines a KPI or a goal for your module, expose it in `/metrics` or on your screen with the same formula.
- **To finish:** `pytest` for your module and `tests/e2e/<m>.sh` in green. Record your row in TIEMPOS."

**Checkpoint 2 (min 130):**
- handle `PEDIDOS.md`;
- run the full tests and smoke (`./start.sh --probar`), `probar_portabilidad.py --solo-estatico` and `capturas.mjs` on all routes;
- with that green, launch **in the background** the full test `python3 -I SK/scripts/probar_portabilidad.py OUT`
  (the emulated `linux/amd64` build can take 10–20 min, especially the frontend one): that way the result is ready at the close;
- `COMMIT_MSG="Ola 2: módulos" bash MV/scripts/publicar_repo.sh OUT REPO`.

### Wave 3 — Harden (min 130 → 145), up to 5 agents

| Agent | Deliverable |
|---|---|
| Security | OWASP Top 10 review with evidence; headers; secrets; dependencies; compliance: standard → control → file |
| Performance | Load test with p95 against the goal; EXPLAIN of the 5 most used queries; caching where it pays off |
| Resilience | Backup and restore drill (measured RPO/RTO), incident runbook, DRP |
| UX | `capturas.mjs` with no issues at 1440 and 390 px, light and dark; basic accessibility (focus, contrast, labels) |
| Documentation | README (run on macOS **and on Windows**, users `123456`, URLs, `make` → `docker compose` table), exported OpenAPI, ADRs for the 5 key decisions, user manual per role |

## Phase 4 — Close: sync and update (min 145 → 165)

1. **(≤ 8 min)** Close the system:
   - **`OUT/start.sh`**, **`OUT/start.ps1`** and **`OUT/start.cmd`** (they already come from the skeleton; if not, from the templates; the compose declares `name:`): a single command that starts everything, waits until it is healthy and shows URLs, users and passwords (`--abrir`, `--rapido`, `--estado`, `--probar`, `--detener`). Test it with `--estado`;
   - check `OUT/PORTABILIDAD.md` from the test launched at checkpoint 2. If it has FALLA, or if you later changed a Dockerfile, the compose or the `start.*`, fix it and launch it again in the background while you do step 2;
   - **no HTML**: what mvp-videos puts in the HTML goes to the README and to `REPORTE.md`. The access section of the README is written by `python3 -I MV/scripts/accesos_readme.py OUT --proyecto <compose>`, with the system running and `OUT/usuarios-demo.json` left by the backend: verified URLs, services with published and internal ports, users with password `123456` and other credentials. Below that go how to run and how to stop **on macOS (`./start.sh`) and on Windows (`start.cmd` or `.\start.ps1`, with Docker Desktop in Linux mode)**, plus the `make` → `docker compose` table;
   - final coverage: Implemented only if a test proves it.

   Also write `OUT/REPORTE.md`:
   - requirement → module → test → result;
   - measured metrics (p95, availability, RPO and RTO from the drill, model metrics);
   - times.
2. **(≤ 10 min) Update the business case with the real data:**
   - `grep -n "\[pendiente" OUT/business-case/secciones/*.md`: replace each marker with the measured value from `REPORTE.md`, `/metrics` or the tests; if something was not achieved, say so and adjust the text, not the data;
   - if the implementation changed something in a diagram (ports, IPs, components), fix its JSON and run `diagramas.py` again; copy 4–6 final screenshots of the system to `img/`;
   - if the implementation changed an assumption (scope, cloud cost, number of modules), fix `supuestos.json` and run `finanzas.py` again. The figures in the summary and the conclusions (`grep`) must match `finanzas.json`;
   - rebuild until **0 warnings**, check the length (25–40 pages) and the cover.
   With `PORTABILIDAD.md` free of FALLA, run `COMMIT_MSG="Sistema implementado" bash MV/scripts/publicar_repo.sh OUT REPO`.
3. **(≤ 2 min)** With the business case rebuilt, run `COMMIT_MSG="Business case final" bash MV/scripts/publicar_repo.sh OUT REPO`.

## Final answer

- The link to the **private repo**.
- The paths of the `.docx` and the `.pdf` (final version; v1 stays in the repo history).
- The times table.
- How to run the system: on macOS `./start.sh` (and `./start.sh --detener`); on Windows `start.cmd` or `.\start.ps1` (and `-Detener`); URLs and users with password `123456`.
- Portability: the result of `PORTABILIDAD.md` and what could not be tested without a real Windows.
- Coverage: how many requirements ended up Implemented, Simulated or Mock.
- The measured metrics.
- The financial indicators: NPV, IRR, B/C and payback.
- The business case recommendation.
- What was missing, stated plainly.
