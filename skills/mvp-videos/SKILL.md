---
name: mvp-videos
description: Builds in about 40 minutes a functional minimum viable product from an idea or a written case (.docx/.pdf/.md), using the embedded content of 257 review videos from 28 engineering courses (ITIL, DB, architecture, security, networks, AI, management). It first delivers an animated, explanatory HTML of the system (step-by-step walkthrough of the data, architecture, database, backend, frontend, infrastructure, network with a VLSM table, IoT, ITIL, security and patterns); only then does it implement with agents in parallel in 30 minutes. It simulates physical and IoT devices in real time (configurable per case) and mocks external systems.
disable-model-invocation: true
argument-hint: "[idea | path to the case .docx/.pdf/.md] [--output mvp/<name>] [--minutes 30] [--repo <name>] [--no-repo]"
---

# Fast MVP from the videos (and from a written case)

The HTML and the documents this skill produces must be written in Spanish.

Arguments received: `$ARGUMENTS`

## Rules of the game

1. **The HTML comes first, then the implementation.** The CONTRACT is written, several
   agents build the HTML in parallel (≈ 6 min), it is delivered to the user, and **only then**
   does the implementation start. The implementation has a **30-minute wall-clock** limit
   (or `--minutes N`) counted from the delivery of the HTML. When the limit is reached, no
   features are added: it is integrated, tested and delivered.
2. **Parallelize everything.** Use the Agent tool and launch all independent agents
   **in a single message**, in the background. While they work, you integrate.
3. **Physical things are simulated and external things are mocked, in real time.** Any device
   (sensors, wearables, medical equipment, shelves, cold chambers, vehicles, PLC, robots,
   gateways, radio links) is simulated with `SK/assets/simulator/`. Any external or legacy
   system (payments, ERP, EHR/FHIR, SMS, social networks, blockchain, exchange rate) is a
   mock. The included presets are **examples**: devices, models, ranges, failures and
   mocks are adapted or created for each case. See “Real-time simulation”.
4. **Every requirement of the case is addressed in some way:** implemented, simulated,
   mocked, designed or out of the MVP, in the “Case coverage” table.
5. **Everything comes from the videos.** Every decision cites `[Course NN]`. At the end, the
   HTML is synchronized with the real code.
6. **Demo passwords: they are all `123456`** (user decision: it is a demo). It applies
   to every key a person types: app users (`DEMO_PASSWORD=123456`), the database
   (`POSTGRES_PASSWORD=123456`) and consoles or brokers with login (Grafana, RabbitMQ,
   MQTT). It is fixed in `.env.example`, `.env` and the README, and in the “Ports and access” section of the README in plain
   sight (without `{{secret:…}}`). It is still stored with bcrypt and login still has rate limiting.
   Machine secrets (`JWT_SECRET`, `SIM_TOKEN`) remain random (CSPRNG) and
   mandatory. “Changing the demo passwords” goes in “Out of the MVP” as a production step.
7. **Keep time.** At the start and end of each phase and each agent, add a row to
   `OUT/TIMES.md` (`| phase or agent | start | end | minutes |`, with `date +%H:%M:%S`). The
   final response includes that table and flags what went past the limit. If an agent did not write a row,
   use the real start and duration from the Agent tool result; never
   copy the same start or end to several agents.

Paths:
- `SK` = `${CLAUDE_SKILL_DIR}`, the folder of this skill. If the variable appears
  unsubstituted, `SK` is the folder containing this `SKILL.md`.
- `OUT` = `--output` if present; otherwise, `mvp/<slug>` inside the current working directory,
  with an absolute path.

- `REPO` = `--repo` if present; otherwise, `<slug>-mvp`. With `--no-repo` nothing is published.

**Private repository from the first step** (except `--no-repo`). It is created in Phase 0 and pushed
at each milestone with `COMMIT_MSG="<milestone>" bash SK/scripts/publish_repo.sh OUT REPO "<solution>: <case>"`.
The script is idempotent: it creates the private repo the first time and afterwards only commits and pushes.

| When | `COMMIT_MSG` |
|---|---|
| Phase 0, before everything | `Start: case and structure` |
| HTML delivered | `Design: CONTRACT and architecture HTML` |
| Mid-implementation (min 15) | `Progress: <what already runs>` |
| Integration with green smoke | `Integrated implementation` |
| Close | `Delivery: <solution>` |

Never push with the smoke test broken in the middle of a fix, except for the progress push, which says so in
its message. If `gh` fails, keep working and retry at the next milestone: the commit stays local.

Always pass **absolute** paths to the agents.

## Embedded material

| File | What it is | When to read it |
|---|---|---|
| `SK/references/mvp-rules.md` (~33 KB) | “MVP application” rules for the 28 courses | **Always**, at the start |
| `SK/references/course-map.md` | What each course contributes | Always, at the start |
| `SK/references/cases/case-guide.md` | Method for trimming a written case, 5–10 min recipes (AI, blockchain, GDPR, CO2, FHIR…) and the already-solved breakdown of the 2 reference cases | **Always** when there is a case; also useful with an idea |
| `SK/references/cases/hospitals.md`, `supermarkets.md` | The two complete reference cases | If the case resembles one of them |
| `SK/assets/simulator/` | Real-time IoT simulator and mocks, ready to copy (see below) | Simulator agent |
| `SK/references/summaries/<course>.md` | Per video: concepts, rules and artifacts | The agents, according to their area |
| `SK/references/courses/<course>.md` | **Literal** content of each video | Only for a detail: `grep -n -i "<concept>" SK/references/courses/*.md` |
| `SK/references/courses/INDEX.md` | Courses → videos (`NN - Topic`) | For traceability |
| `SK/references/content-format.md` | HTML format (blocks, expected sections and quality rules) | HTML agents |
| `SK/assets/plano/example-vitalnet.json` | **Complete** HTML example for any case (hospitals): imitate its **level of detail**, never its domain, names, devices or figures | HTML agents |
| `SK/assets/simulator/README.md` | How to adapt or create devices, models (including a custom formula or states) and mocks | Simulator agent |
| `SK/references/frontend-design/SKILL.md` | Anthropic's official **frontend-design** skill (Apache 2.0): visual identity, typography and the plan-and-critique process | **Frontend agent, before designing** |
| `SK/references/frontend-mvp.md` | Information design for MVP screens in **any industry**: rules, screen archetypes, starting points by industry and a review checklist | Frontend agent |
| `SK/assets/frontend-kit/` | Dependency-free React + CSS kit (**SidebarShell** —the default style: sidebar with a grouped menu and context above—, ReadingCard, PrioritySummary, DemoLogin, Kpi, Meters, SeriesChart, Table, Feed, the 4 states, `useResource`, `useSSE`) plus a complete example | Frontend agent (copied to `frontend/src/ui/`) |
| `SK/assets/tests/smoke.sh` | End-to-end smoke template (failure → new incident → resolved, unauthenticated ingestion, data that does not persist) | QA agent |
| `SK/scripts/screenshots.mjs` | Desktop and mobile screenshots, light and dark theme, with detection of overflow, clipped text and console errors | Frontend agent and you, when integrating |

## Phase 0 — Startup (≤ 2 min)

In **a single message**, in parallel:
- `date +%s > OUT/.start` (create `OUT` first);
- `which docker node npm uv python3 pdftotext`;
- read `mvp-rules.md`, `course-map.md` and `cases/case-guide.md`;
- if `$ARGUMENTS` contains a **path to a file**:
  `python3 -I SK/scripts/read_case.py "<ruta>" > OUT/CASE.md`, and then read `OUT/CASE.md`.

As soon as `OUT/CASE.md` exists (or the idea in `OUT/CASE.md`), **create the repo**: write a minimal
`README.md` (title and one line about the case) and run
`COMMIT_MSG="Start: case and structure" bash SK/scripts/publish_repo.sh OUT REPO "<one-line case>"`.
Give the URL to the user from the start.

**What to build:**
- **Written case:** apply the method from `case-guide.md`. If it resembles hospitals or
  supermarkets, start from its already-solved breakdown; take from its preset only what the case
  justifies.
- **Loose idea:** use it as is.
- **Nothing:** ask **once** with AskUserQuestion and offer 3 options, with the
  recommended one first. For example, the two reference cases and the digital wallet with
  ITIL (Technology Business Administration, video 08).

**Stack:** the fastest to get running with what is installed. By default:
- FastAPI, or Node if Python is not available;
- PostgreSQL in Docker, or SQLite if Docker is not available;
- Vite + React if `npm view react version` responds (npm with network); otherwise, plain HTML/JS without a
  build. Never copy `node_modules` or files from other projects: `make up` must work
  from a clean checkout (with `package-lock.json` if there is npm);
- `docker compose` with Nginx and per-zone networks;
- the simulator in Python, with no dependencies.

## Phase 1 — CONTRACT and HTML (≤ 10 min, before implementing)

### 1a. `OUT/CONTRATO.md` (you, ≤ 4 min)

It is the single source of truth for all agents. Brief and concrete:

1. **Product:**
   - problem and users;
   - the **end-to-end main flow**;
   - 5 to 8 MoSCoW stories (only the Musts get in);
   - Definition of Done.
2. **Case coverage** (if there is a case): table with
   `R# · requirement · category (Implemented/Simulated/Mock/Designed/Out) · where`.
3. **Folders and owner of each** (agent table). No folder has two owners.
4. **DB:**
   - complete DDL (PK, FK with ON DELETE, UNIQUE, CHECK and indexes);
   - the main transaction;
   - region, site or store columns if the case is multi-country.
5. **API:** table with method, route, role, request, response and errors. Mandatory:
   - `/health` and `/metrics` with their formula written out: availability = time in service /
     window time (periodic probing of the main service; the label states the real window,
     e.g. “since startup”), not success rate; p95 of the main-flow route;
   - `POST /api/lecturas` and `POST /api/incidentes` to receive from the simulator, with a
     **mandatory service token** (`SIM_TOKEN`, with no empty default; without it, 401). The
     failures of `/sim/` are only exposed in the demo or after login;
   - `GET /api/stream` (SSE) if the UI shows live alerts.
6. **Frontend:** routes, screens and the 4 states. In every queue (incidents, orders) the
   initial filter is “Pending” (everything unresolved) and the API supports it
   (`?estado=pendientes`). Include a **live** view: alerts over
   SSE and readings with their magnitude and threshold. The simulator panel `/sim/` is a
   demo tool: it is **linked** in another tab, never embedded in a product screen.
7. **Infra and network:**
   - compose services with ports and networks, including `simulator` and, if there is MQTT,
     `mosquitto`;
   - dmz, app, data and **iot** zones;
   - IP plan with subnetting and rules.
8. **Simulation and mocks:**
   - devices (type, model, quantity, labels, ranges), each with the case sentence that
     justifies it and who consumes it;
   - MQTT topics or HTTP forwarding;
   - mocks with their JSON contract; those that feed the main flow return the case data per
     request (`respuestas_por`), and the backend translates that response;
   - failures that will demonstrate ITIL incidents.
9. **ITIL:**
   - catalog (utility and warranty);
   - SLA (customer), OLA (internal areas only), support contract (external third parties) and SLR,
     with a metric; each OLA or contract is stricter than the SLA it backs (a backup
     that sustains an RPO runs every ≤ RPO);
   - incident flow (simulator events open tickets).
10. **Patterns:** GoF and architecture patterns, with planned file and reason. For example, Adapter
    for devices and mocks, Observer or pub-sub for telemetry, Strategy for AI
    models, Repository. Name a pattern (GoF, resilience or integration) only if
    the code has its roles and states (State = one class per state; Circuit Breaker =
    closed/open/half-open cutting calls); otherwise, use its real name (transition table,
    canary gate, hash chain).
11. **Tests:** command for each part and end-to-end smoke per
    `SK/assets/tests/smoke.sh`: first the main flow; then the failure injected into a
    device with no open incident → a **new** incident for that device → resolved
    when it is removed (otherwise, FAIL).

Each point cites `[Course NN]`.

### 1b. HTML with 4 agents in parallel (one message, ≤ 6 min)

`mkdir -p OUT/docs/architecture/sections` and you write `OUT/docs/architecture/content.json`
with `{"titulo", "marca", "estado": "design", "secciones": [], "trazabilidad": []}`. Then
launch **at the same time** these 4 agents. Each one writes only its own files
`sections/<orden>-<id>.json`:

| Agent | Sections (order-id) |
|---|---|
| H1 | `00-valor` (first section after the statement, problems and strategies: the solution and its pitch, without a product name), `20-arquitectura` (**only** the animated `arq` map with `"interaccion": "detalle"`: clicking a layer or component shows its detail) |
| H2 | `30-datos`, `40-backend` (with **classes** and **sequence** UML), `50-frontend` (with **use cases** UML) |
| H3 | `60-infraestructura` (with **deployment** UML), `70-red` (with the **physical topology** of equipment, ports and flows, and the **`vlsm`** block: see its rules in `content-format.md`), `75-iot` (the CONTRACT fleet, with what was adapted from the simulator), and the “Ports and access” section of `README.md` (which port each thing uses and how it opens; it is no longer an HTML section) |
| H4 | `80-itil` (with the incident **activity** UML), `85-seguridad`, `90-patrones`, `100-cobertura`, plus `trazabilidad.json`, an array with the rows for the 28 courses |

Common brief:

> Agent H1 writes the **first section, `valor`**: the solution name and its value with a
> sales pitch in **a single paragraph** of business language (who gains what → how it shows
> → why this solution → how to start without risk). See `content-format.md`, block `valor`.
>
> Read `<OUT>/CONTRATO.md`, `<SK>/references/content-format.md` and the complete example
> `<SK>/assets/plano/example-vitalnet.json` (it is only an example from another industry: do not copy anything from its
> domain). Imitate its level of detail: each node with
> `detalle`, `archivos` and `curso`; walkthroughs with `payload` or `codigo`; concrete data (routes,
> ports, IPs, thresholds). Write your sections in `<OUT>/docs/architecture/sections/` with
> `"orden"` and `"id"` as in the table. Use `<SK>/references/mvp-rules.md` and copy `curso` and
> `video` from `<SK>/references/courses/INDEX.md`. Mark what is simulated. You have 5 minutes. At the
> start and at the end, add your row to `<OUT>/TIMES.md` (`| <agent> | start | end | minutes |`).
> Verify your part with
> `python3 -I <SK>/scripts/build_html.py <OUT>/docs/architecture /tmp/test-<agent>.html`
> (no errors in your blocks).

**You, when the 4 finish:**
- Move the rows from `sections/trazabilidad.json` to `content.json` and delete that file.
- Build and verify until 0 errors and 0 warnings:
  `python3 -I SK/scripts/build_html.py OUT/docs/architecture OUT/docs/architecture.html`
  and `python3 -I SK/scripts/verify_html.py OUT/docs/architecture.html`.
- **Deliver the HTML to the user immediately:**
  - With the Artifact tool: generate the variant with
    `build_html.py OUT/docs/architecture OUT/docs/architecture.artifact.html --artifact`,
    publish it and give the link.
  - If not, use `open OUT/docs/architecture.html` and give the absolute path.
- Push the design: `COMMIT_MSG="Design: CONTRACT and architecture HTML" bash SK/scripts/publish_repo.sh OUT REPO`.
- Only now save `date +%s > OUT/.impl_start` and move to Phase 2.

## Phase 2 — Implementation in parallel (30 minutes of clock from HTML delivery)

| Agent | Own folders | Also reads | Delivers |
|---|---|---|---|
| Backend + DB | `backend/`, `db/` | summaries of DB1, DB2, Security, Analysis, Design and Manufacturing, Architecture | `OUT/demo-users.json` (user, role, what they can do); Migrations; the CONTRACT API by layers with the patterns; ingestion `/api/lecturas` and `/api/incidentes` with service token (the incident opens an ITIL ticket); Adapters that translate the **real** mock response, with a test that requests it over HTTP from `$SIM_URL/mock/<id>` (`SIM_URL=http://simulator:8090`; the API also runs on the `iot` network) and **fails (does not skip)** if the simulator does not respond, inside `make test` (no backend-side fixtures replacing the external system); alerts SSE; ACID transaction; RBAC and password hashing; demo users seeded at startup with an **upsert** of the `DEMO_PASSWORD` hash (changing the key in `.env` and restarting is enough); `/health` and `/metrics` with the CONTRACT formula; no security headers (Nginx sets them); EXPLAIN in `db/explain/`; tests |
| IoT simulator + mocks | `simulator/` | `<SK>/assets/simulator/` and summaries of Robotics, Wireless, Real Time and Metrics | See “Real-time simulation” (≤ 10 min) |
| AI / analytics | `analitica/` | `case-guide.md` (recipes) and summaries of AI, Intelligent Systems and Free Configuration Course 2 | The main-flow model (forecast or explainable score) with a validation metric, a bias test if applicable and a function or endpoint that the backend uses |
| Frontend | `frontend/` | **`<SK>/references/frontend-design/SKILL.md`**, **`<SK>/references/frontend-mvp.md`**, `<SK>/assets/frontend-kit/` and the Architecture summary | The case's own identity in `tokens.css`; kit copied to `frontend/src/ui/`; CONTRACT screens built with the archetypes (operations panel, live monitor, queue, detail, form); every number with unit, context, target and state; SSE with a connection indicator; the 4 states; i18n if the case asks for it; **review with `screenshots.mjs` with no issues** |
| Infra + network + CI + ITIL ops | `docker-compose.yml`, `infra/`, `.github/`, `ops/` | summaries of IP Technology, Telecommunications Networks, Architecture, Technology Business Administration and Metrics | Compose with dmz, app, data and iot networks, Nginx (includes `/sim/` with unbuffered SSE), `mosquitto` if there is MQTT, healthchecks; `.env.example` (with `DEMO_PASSWORD=123456` and `POSTGRES_PASSWORD=123456` fixed, rule 6; `JWT_SECRET` and `SIM_TOKEN` random) and root `.gitignore` (`.env`, `node_modules`, `dist`, backups); security headers only in Nginx; CI; `ops/sla.sh`; backup and restore; short load test |
| QA + security | `tests/e2e/`, `scripts/smoke.sh` | summaries of Security, Risk and Analysis, Design and Manufacturing | Smoke from **`<SK>/assets/tests/smoke.sh`** (adapt what is marked: main flow first, failure → new incident → resolved, anonymous ingestion → 401/403, table counts before and after); SQLi, XSS and access without a role; `tests/e2e/OWASP.md`; **tests leave no data in the demo** (`test-` prefix and deletion on exit). **Do not wait for the system to run:** write, dry-run validate (`bash -n`, `py_compile`) and finish; you run them when integrating |

Skip agents that do not apply and split large areas. Common brief (fill in what
goes between `<>`):

> You are the <area> agent of a time-boxed MVP. Read `<OUT>/CONTRATO.md` and the
> summaries indicated in `<SK>/references/summaries/`. Work **only** in <folders>.
> If something is missing from the CONTRACT, decide the reasonable minimum and note it. If another part must
> change, do not touch it: report it. You have **<N> minutes** (`date +%s` against
> `<OUT>/.impl_start`). At <N−5> min stop adding features and make sure it runs and that
> your tests pass. Prioritize the end-to-end main flow. Cite `[Course NN]` only in
> non-obvious decisions. At the start and at the end, add **your own** row to
> `<OUT>/TIMES.md` (`| <area> | start | end | minutes |`, with `date +%H:%M:%S`).
>
> Finish with: what you did, how to run it, the test command and its real output
> (summarized), and deviations from the CONTRACT.

Compute `N` = minutes remaining before the limit − 8.

**Extra brief for the frontend agent** (added to the common one):

> Before writing code, read `<SK>/references/frontend-design/SKILL.md` and
> `<SK>/references/frontend-mvp.md`. The case can be from any industry: design for **this**
> case, not for the example.
> 1. Write the “Identidad” block of `tokens.css`, starting from §5 of `frontend-mvp.md`.
> 2. Copy `<SK>/assets/frontend-kit/ui` to `frontend/src/ui` and build each screen with an
>    archetype from §3. The complete example is in
>    `<SK>/assets/frontend-kit/example/OperationsPanel.tsx`.
> 3. Do not leave any number without unit, context, target and state, any percentage without its
>    absolute value, or any chart without axes and units. The operations panel and the entity
>    detail carry at least one `SeriesChart` with real data (trend or history).
> 4. When it runs, execute `node <SK>/scripts/screenshots.mjs http://localhost:<port>
>    <OUT>/docs/screenshots --routes "<your routes>"` (with login: `--storage '{"<key>":"<token>"}'`;
>    never a session shortcut in the code), fix what it flags and what you see in the
>    screenshots against the §6 checklist.
> 5. Deliver the list of screens and the path to the screenshots.

**You, meanwhile:**
- Write a `Makefile` or `scripts/dev.sh` (`up`, `test`, `smoke`, `demo`) and a `README.md`
  with one command. `demo` leaves the main flow **halfway** (one entity in progress and one
  open incident) and does not clean it up.
- At minute 15: progress push (`COMMIT_MSG="Progress: <what already runs>"`).
- At minute 22, or when the agents finish, integrate:
  - bring everything up;
  - run the tests and `scripts/smoke.sh`;
  - with the smoke green: `COMMIT_MSG="Integrated implementation" bash SK/scripts/publish_repo.sh OUT REPO`;
  - **visual review:**
    `node SK/scripts/screenshots.mjs http://localhost:<port> OUT/docs/screenshots --routes "<app routes>"`,
    **twice**: at rest and after `make demo` (the main-flow screens with
    data, not empty). Look at the screenshots against the checklist in `frontend-mvp.md` §6; whatever looks
    wrong is fixed or reported, it does not stay as a “minor detail”.
  - fix, with fix agents in parallel if there are several independent fixes (the
    interface ones, with the screenshots as evidence).
- **Minute 30: frozen.** What does not work is removed and goes to “Out of the MVP”.

**Gate (mandatory):** paste the real output of the tests, startup and smoke (the
main flow and failure → new incident → resolved, with `0 FAIL`) and `0 skipped` in the
Adapter tests (every other skip is justified in the response). If something could not be
run, say so.

## Real-time simulation (devices, IoT and mocks)

`SK/assets/simulator/` is an **already tested** simulator in Python with no dependencies (its tests
validate each template and its baseline with no false alarms). **Everything it ships is examples**:
the case decides. Each physical device in the case has its simulated device and each external
system its mock. The guide to adapt it is in `SK/assets/simulator/README.md`.

**What it includes:** `simulator.py` (real-time engine at `--hz`, with `--speedup` to speed up, and an
HTTP server with SSE and the live panel at `/` to inject failures and test mocks),
`catalog.json` (reusable templates from several domains: `python3 simulator.py --catalog`),
`presets/` (hospitals, supermarkets and factory), `README.md` and `test_simulator.py`.
**Models:** `primer_orden`, `segundo_orden`, `pid`, `senoidal`, `aleatorio`, `poisson`,
`enlace_rf`, `inventario`, `cadena_frio`, `signos_vitales`, **`expresion`** (a custom formula
in the JSON) and **`markov`** (states with `estados_alarma`), with a Kalman filter. **IoT:** fleets
with `cantidad` and `etiquetas`, an `iot` block (battery, RSSI, loss, firmware), real MQTT 3.1.1
(`--mqtt`) and/or HTTP forwarding (`--api` → `/lecturas` and `/incidentes`).

**Failures:** `desconexion`, `deriva`, `fuera_de_rango`, `ruido`, `latencia`, `error`,
`bateria_baja` and `sin_cobertura`, per device or per group (`POST /grupo/falla`).
Incidents open after 2 anomalous readings in a row and resolve after 3 normal ones and
5 simulated seconds without violations (hysteresis).

**Mocks** (`POST /mock/<id>`): configurable latency and error rate, with a realistic JSON
response and `latencia` or `error` failures. They respond according to a request field
(`respuestas_por`) and generate unique ids (`{uuid}`, `{n}`): the case data travels from the
mock (README §4).

**Brief for the simulator agent (≤ 10 min):**

1. `cp -R <SK>/assets/simulator <OUT>/simulator` and read its `README.md`. Write
   `devices.json` **for this case**:
   - **Reuse first:** `python3 simulator.py --catalog` and build the fleet with
     `{"usa": "template", "id": …, "cantidad": …, "etiquetas": …}`, changing only ranges,
     parameters and labels.
   - You can also start from the closest preset (`"incluye"` joins several).
   - Rename, remove or add devices, failures, topics and mocks according to the CONTRACT.
   - Everything physical in the case has its device, and each device maps to a case sentence
     and is consumed by the backend or the UI (remove preset ones that do not comply). What
     comes from a system (shifts, admissions, inventory) is a mock, not a sensor.
   - If no model fits, use `expresion` (formula) or `markov` (states).
   - Only as a last resort, add a model in Python with its test.
   - If you created a device or mock that is useful for other cases, also add it to
     `<SK>/assets/simulator/catalog.json` (with `dominio` and `descripcion`), one entry per
     line and without reformatting the file. Do not touch the example presets.
2. Run `python3 -m unittest test_simulator` in `<OUT>/simulator`, adjusting the preset
   tests to your configuration. They must be green. Then,
   `python3 simulator.py --config devices.json --baseline 120 --hz <H> --speedup <R>`
   must say `0 false alarms` (no failures, nothing opens incidents except the declared
   episodes); if not, adjust ranges or parameters.
3. Prepare the run:
   - a `Dockerfile` (`python:3.12-slim`, `CMD python simulator.py`);
   - variables `SIM_API_URL=http://api:8000/api`, `SIM_TOKEN` (the API's),
     `SIM_MQTT=mosquitto:1883` (if applicable), `SIM_HZ` and `SIM_SPEEDUP`;
   - a note for the infra agent: service `simulator` on the `iot` network, port 8090, and
     Nginx `location /sim/ { proxy_pass http://simulator:8090/; proxy_buffering off; }`.
4. Without Docker:
   `python3 simulator.py --config devices.json --api http://localhost:8000/api`.
5. Verify live:
   - `curl localhost:8090/salud`;
   - `curl -N -m 3 localhost:8090/stream`, which must show `event: lecturas`;
   - inject a failure and confirm the incident's `event: evento`.
6. Every screen or diagram that shows these components marks them **(simulated)** or
   **(mock)**. The backend Adapter interface (`DispositivoSimulated` / `DispositivoReal`
   stub, `PasarelaMock` / `PasarelaReal` stub) allows connecting real hardware later.

## Phase 3 — Synchronize the HTML and close (≤ 3 min)

1. Update `OUT/docs/architecture/` to **what was implemented**:
   - `"estado": "implemented"`;
   - `archivos`, `donde` and `codigo` with the real paths and code;
   - the IoT fleet table according to the final `simulator/devices.json`;
   - the **Ports and access section of the README** with the real ports (`docker compose -p <proyecto> ps` and the
     `docker-compose.yml`): the one published on the host, the internal ones of each service and the URLs that
     actually respond (as links), and the real **access**: demo users with their
     key `123456` (rule 6), tested with a login; `--root` warns if a
     compose port, links or access are missing;
   - the case coverage with its final category: **Implemented** only if a test or a
     `curl` proves it with a useful result; with a known defect it is Partial and the
     defect goes to “Out of the MVP”;
   - each `payload` in the walkthrough is copied from a labeled capture in `OUT/docs/evidence.txt`,
     including the mock responses (`content-format.md`, rule 7); what does not happen
     as drawn is fixed or carries “simplificado” in `payload_titulo`;
   - every metric, threshold or formula that the HTML or the UI states is searched in the code (`grep`)
     and must match; if not, the text is fixed or goes to “Out of the MVP”;
   - compare the CONTRACT with what was executed: what was not done is marked, removed from the HTML and goes to
     “Out of the MVP”; each noted deviation is searched (`grep`) in `sections/*.json` and the
     `detalle` is fixed; a CONTRACT section that contradicts an extension is fixed.
   If there are several diagrams to adjust, distribute them among agents by section.
2. Run
   `python3 -I SK/scripts/build_html.py OUT/docs/architecture OUT/docs/architecture.html --root OUT --evidence OUT/docs/evidence.txt`
   and `verify_html.py`, and fix until nothing is left. If you published the artifact,
   regenerate the `--artifact` variant and publish it again at the same link.
3. **`start.sh` to run everything:** `cp SK/assets/templates/start.sh OUT/start.sh && chmod +x OUT/start.sh`.
   The `docker-compose.yml` declares `name: <proyecto>` so that `start.sh` finds the containers.
   Test it with `OUT/start.sh --status`. It does this:
   - checks Docker and creates `.env` if missing;
   - builds the frontend if Nginx needs it;
   - starts and waits for all services to be healthy;
   - prints how to get in: URL, `/sim/` panel, users and keys.
   
   Options: `--open`, `--fast`, `--status`, `--stop`. In the README, “How to run” starts with `./start.sh`.
   **README with how to get in.** The backend agent leaves `OUT/demo-users.json`
   (`[{"usuario", "rol", "puede"}]`). With the system running, execute
   `python3 -I SK/scripts/readme_access.py OUT --project <proyecto compose>`. The script writes at the top
   of the README the section “How to enter: ports, URLs and credentials”, with:
   - each URL as a link, checked with curl;
   - services, published and internal port, and networks;
   - demo users with the key `123456`;
   - DB, Grafana and broker credentials;
   - machine secrets only by name.
   Below, by hand, go how to run it (`make up`, `make test`, `make smoke`) and how to stop it (`make down`).
4. **Final push to the private repository** (except `--no-repo`):
   `bash SK/scripts/publish_repo.sh OUT REPO "<solution name>: <one-line case>"`.
   The script completes the `.gitignore`, stops if it finds a secret (`.env`, keys,
   tokens), commits and creates the **private** repo with `gh` (or pushes if it already exists and is private).
   If it fails because `gh` is missing or there is no session, the commit stays local: say so in the response.
5. Answer with:
   - total time and implementation time;
   - the private repo link (the `REPO:` line from the script);
   - the HTML link or path;
   - the command to run everything: `./start.sh` (stop: `./start.sh --stop`);
   - the URLs (app, API and **simulator panel** `/sim/`);
   - the tests that pass;
   - **a 1-minute demo script** that first walks the case's main flow with its
     data (e.g. integrate → deduplicate → query, or order → dispatch → deliver); the
     injected failure → incident → resolution is an additional step, not the center;
   - what is simulated or mocked;
   - the case coverage;
   - what was left out of the MVP.

`OUT/docs/gestion.md` (charter, WBS, risks with ALE, RACI, Canvas, OKR, NPV and IRR) is written
only if there is time left and the user asks for it. Do not commit unless asked.

## Maintaining the embedded content

If new specs arrive:

```bash
python3 -I ${CLAUDE_SKILL_DIR}/scripts/embed_specs.py /ruta/a/_specs.zip
python3 -I ${CLAUDE_SKILL_DIR}/scripts/knowledge.py pendientes
```

For each pending course, launch in parallel an agent that reads all of
`references/courses/<course>.md` and rewrites `references/summaries/<course>.md` with this format:
- the first line `<!-- hash: H -->`, with H = `knowledge.py hash "<course>"`;
- a `## NN - Topic` section per video, with “Key concepts”, “Product rules” and
  “Artefactos sugeridos”;
- at the end, `## Application to the MVP`.

Then run `knowledge.py reglas`.
