# HTML format “system blueprint”

The HTML is not a collection of loose UML diagrams. It is an **animated explanation of the
system**: whoever opens it must understand what the MVP does, how a piece of data travels end to end and
why each decision was made, without reading the code.

`construir_html.py` takes `contenido.json` (and optionally `secciones/*.json`), validates all
references and generates a self-contained page, with no dependencies except Google fonts,
which have a fallback.

**Complete reference example:** `assets/plano/ejemplo-vitalnet.json` (a hospitals case). It is only a sample of the format and level of detail: the content of each HTML comes from the case being solved, whatever the industry.
Open it and copy its level of detail.

## Structure

```json
{"titulo": "VitalNet", "marca": "VitalNet", "estado": "diseño",
 "secciones": [{"id": "valor", "nav": "Solución", "orden": 0, "ceja": "…", "titulo": "…", "lead": "…", "bloques": [ … ]}],
 "trazabilidad": [{"curso": "…", "video": "NN - Tema", "concepto": "…", "aplicado_en": "ruta/archivo", "tipo": "código"}]}
```

- `estado`: `"diseño"` when it comes from the CONTRACT, before implementing; `"implementado"` when
  synchronizing with the code.
- **Sections in parallel:** each agent writes `secciones/<orden>-<id>.json` with **one**
  section (`{"orden": 30, "id": "datos", …}`). The generator joins them, sorted by `orden`,
  with those from `contenido.json`.
- **Text:** accepts `**bold**`, `` `code` ``, lists with `- ` or `1. `, paragraphs separated
  by a blank line, `[[Implementado]]` (it becomes a colored tag) and
  `[text](https://…)`.

**Navigation:** the page has no sidebar or index (there are few sections) and no help text under the map; the content uses the full width. The architecture map uses a loose grid (`"ancho_celda": 300`, `"alto_celda": 150`, `"ancho_nodo": 212`, `"alto_nodo": 62`) so there is space between boxes and names are not clipped, and it fills the available width (up to 1.15× its natural size).

## Expected sections (ids)

| id | What it must make clear | Minimum blocks |
|---|---|---|
| `caso` | **First if there is a written case** (`"orden": -10`, `"nav": "Enunciado"`, without a section `titulo`): the case statement, as is | A single `enunciado` block: `{"tipo": "enunciado", "titulo": "Enunciado", "texto": "<enunciado literal en un párrafo>"}`. It looks the same as `valor` (large title and paragraph with a rule) |
| `problemas` | **After `caso`** (`"orden": -5`, `"titulo"` and `"nav"`: «Problemas»): what today prevents fulfilling the case | `lead` of one line and a `puntos` block: one item per problem, in plain language (title = the problem; `md` = what happens and what it causes, 1–2 sentences) without `cifra`: the statement rarely brings numbers and an assumed figure reads as case data. No tags or pills |
| `estrategias` | **After `problemas`** (`"orden": -3`, `"titulo"` and `"nav"`: «Estrategias»): how each problem is attacked | `lead` of one line and a `puntos` block with **one item per problem, in the same order**: `ataca` = «Problema 0N · <problema>», `titulo` = the strategy in simple words, `md` = what is done and why it solves that problem (2–3 sentences, without assumed figures) |
| `valor` | **First section** (or right after `caso`, `problemas` and `estrategias`). The solution and its value with a sales pitch in one paragraph, **without a product name**: `"nav": "Solución"` | `valor` block with `"titulo": "Solución"` and no `ceja` |
| `recorrido` | **No longer its own section**: the user prefers a single architecture. The `recorrido` block is still available, but by default it is not used | — |
| `arquitectura` | **One single view of the system**: the animated map and nothing else | A single `mapa` block (`"id": "arq"`) with `"interaccion": "detalle"`: network zones (each zone with `detalle`: a one-line summary and a short list), and in **each** node `detalle` (what it does: one line and a list, in plain language), `porque` (why it exists, one or two sentences), `archivos` and `curso`, labeled links and `flujo` in the data ones. When a layer (zone) or a component is clicked, its detail (“Qué hace” and “Por qué”) and a diagram of what goes in and out are shown below the map; files are not shown. No “user flow” bar above the map: **flows go on the Frontend boundary** as `"flujos": [{"titulo","actor","pasos": [{"titulo","tipo": "ok|alt|error","desde": <índice del paso del que sale la rama>,"vuelve": <índice al que regresa>,"ruta": [ids de nodos conectados],"quien","usuario","sistema","endpoint","pantalla": {"nombre","url","estado": "cargando|datos|vacio|error","mensaje","elementos": [...]}}]}]`: one per use case (enter, each action of each role), with its normal path in a row and its **alternatives (amber) and errors (red)** as branches below the step they come from, taken from the endpoints' error codes. When a step is clicked, its detail is shown (what the user does, what happens in the system, endpoint and a sketch of the screen in its state) and its route is animated **on the map** with the color of its type. Today's flow (current system) goes as `flujos` of the current-system layer. It replaces the old “How it works” section. **Each layer flips separately** (⟲ button in its corner) to show its physical equipment inside the same diagram: zone with `"equipos": [{"id","tipo": "router|switch|switch3|firewall|servidor|bd|nas|ap|pc|iot|nube|internet","titulo","sub","d": "qué hace este equipo en este sistema, una frase","simulado"?}]` (when hovering over the type label you see what that equipment type is, which the template already knows, and its `d`) and `"subredes": [nombres del VLSM]`; the map carries `"enlaces_fisicos": [{"de","a","medio","etiqueta"}]` (the logical connections of a flipped layer are dimmed and the physical ones between flipped layers are drawn) and `"vlsm": {base, subredes…}`: the physical face of a layer shows its VLSM highlighted and the boundary shows the full VLSM. (`"reverso"` flips the whole card; it is no longer used by default.) The data model goes **inside the map**: `"modelos": {"modelo": {<mismo formato que el bloque entidades, sin tipo>}}`, and the data zone carries `"modelo": "modelo"` (the global model). **Each database node carries its own model**, also the current system's database and any separate schema (e.g. a CMDB): `"modelo": {"de": "modelo", "grupos": [ids de áreas], "tablas"?: [ids], "titulo": "Esquema X"}` trims only its tables from the global one and leaves the relationships to other schemas in the footer of each table; a database that is not in the global one (the current system's) carries its own model in `modelos` with the tables given by the case or the CONTRACT, only with its keys and a `desc` of who writes and who reads it. When clicked, the model is shown there on a canvas, titled “Modelo de datos · <titulo del recorte o `titulo_corto` del modelo>”. **The header of each model comes from its own data**: number of tables (with areas, internal relationships and relationships to other schemas, and indexes on hover), its normal form and only the key marks that actually appear. Each model or trim carries its `forma_normal` (`"sin verificar"` when the real schema is not documented, like the current system's; the global one's is never copied) and `forma_normal_nota`: a sentence on why it is in that form, with real tables from the model. There is no separate `datos` section anymore. The order of intervention is explained in `estrategias` (without a separate waves section); use cases go in `frontend` |
| `datos` | **It is not a separate section**: the model lives in the Data layer of the architecture map (see `arquitectura`). `entidades` with **all** tables (constraint notes and FK with their action), `tabla` of indexes with the query they speed up, `comparar` cascade vs protection. The `entidades` block goes with `"lienzo": true` and `grupos` (`[{"id","titulo","color": "azul|morado|amarillo|verde|gris","fila","cols","tablas":[ids]}]`): a board with areas by domain, tables freely dragged with their relationships and zoom. It opens showing the **complete** model (table names grow when zooming out to remain readable); you go deeper with +, pinch/Ctrl+wheel or double click (on a table it sets it to 100%). Choose `cols` per area so the whole set is landscape (e.g. a large area in a single row). The block carries `indices: [{"id","nombre","columnas","tipo","para","mejora"}]` (those of the indexes table) and each indexed field `"i": "<id del índice>"`: it is marked with an **I** that, on hover, shows the name, type and the query it speeds up; `"forma_normal": "3FN"` is shown next to the number of tables |
| `backend` | **Not a separate section**: it is a boundary around the backend components on the map | In `fronteras`: `{"titulo": "Backend", "nodos": [ids], "etiqueta": "centro", "detalle": "una línea", "capas": {diagrama animado}, "secuencia": {"actores": [...], "mensajes": [{"de","a","t","ret"?}]} (se anima mensaje por mensaje), "endpoints": [{"ruta": "POST /api/…","rol","hace","errores"}] (chips por recurso; el detalle va en el tooltip)}` |
| `frontend` | **Not a separate section**: boundary around the SPA on the map | In `fronteras`: `{"titulo": "Frontend", "nodos": ["spa"], "detalle", "pantallas": {diagrama animado de navegación}, "casos": [{"actor","casos": [...]}] + "casos_rel": [{"de","a","t": "«include»|«extend»"}] (diagrama de casos de uso animado: actor por actor, se trazan sus líneas y se resaltan sus relaciones), "estados": {bloque estados con escenarios simulables}}`. Less text, more graphics: each small diagram (`cols`) has an animated dot that runs along its arrows |
| `infraestructura` | **Not a separate section**: it lives in the architecture map | Each node that is a container carries `"contenedor": [["Imagen","…"],["Puerto","…"],["Healthcheck","…"],["Redes","…"]]`; the data zone and the DB node carry `"continuidad": {"titulo","ficha","diagrama","tabla": DRP con RTO/RPO}`; the CI is in the GitHub Actions node and the Docker networks in the solution boundary |
| `red` | **Not a separate section**: the physical network lives in the architecture map (layers that flip to their equipment) | On the map: `equipos` and `subredes` per zone, `enlaces_fisicos` (with `puerto_de`/`puerto_a`, visible on hover and on the physical face), `flujos_fisicos` (`[{"nombre","protocolo","descripcion","ruta":[ids]}]`, on the boundary; clicking flips the layers and animates the packet), `vlsm`, `acl` and `redes_docker` (`tabla` blocks, on the boundary) |
| `iot` | **Not a separate section**: simulated things and mocks are detailed in their architecture-map nodes | In each simulated or mock node, `"simulacion": {"titulo": "Simulación|Mock", "ficha": [["clave","valor"]], "tabla"?: {"columnas","filas"}, "diagrama": {"titulo","cols","enlaces"?,"base"}, "fallas": [{"titulo","etiqueta","md","diagrama"}]}` (it comes from the real `dispositivos.json`); it is shown full width below the component detail |
| `itil` | **Not a separate section**: agreements and their evolution go on the map (timeline and agreements component in the repo) | On the architecture map, `"evolucion": {"inicial","nota_kpis","etapas": [{"titulo","corto","nota","ocultar": [ids],"sub": {id: texto}}],"kpis": [{"titulo","valores": [uno por etapa]}],"acuerdos": [{"tipo": "SLA|OLA|Contrato|SLR","titulo","meta": "resumen en una línea","partes": "quién se compromete con quién (TI ↔ Dirección comercial, equipo interno, proveedor externo)","metas": [["qué se mide", "valor"], …],"respalda"?: "qué SLA sostiene (OLA, contrato) o a cuál da origen (SLR)","cubre": [ids, también del repo/CI],"estados": ["na|med|ok|dis" por etapa]}]}` (the card shows type and state, title, parties, the goal in rows, supports and covers; `ok` reads as «vigente»: it applies and is measured against its target, **never «cumple la meta»**, because nobody has measured it): slider by phases outside the map (no title or ▶ button: only the track with its phases; the template draws it as its own rail with the feel of a three.js control: continuous position with damping in a rAF cycle, one stop per stage with its label centered below, full title on hover, drag that moves through the phases live and settles on the stop when released, click on the rail and keyboard with arrows, Home and End; no flicker when a phase with `cambios` redraws the map) that shows or hides components and changes subtitles (e.g. the modules left to the current system); **no indicators with figures** (`kpis`) unless the case provides them: what changes in each phase is already visible on the map; agreements are **a single component in the repository** (node in the GitHub layer, `ops/acuerdos.yml`, with `"nodo_acuerdos": "<id>"` in `evolucion`): clicking it draws animated lines to the services it covers and shows the cards with their state in the chosen stage; when hovering over a card only that agreement's lines remain. Stages are labeled **by phase**, never “wave”: `corto` is `Start`, `F1`, `F2`, … `End` (label under each slider dot) and `titulo` is «Fase N: …»; the title and note of the stage go **above** the timeline; **no invented months or dates**; the case only sets the total deadline. The first stage (“Hoy”) shows the **current system with its problems**: zones and nodes with `"solo_etapas": [0]` (they can share a cell with the new ones), the new ones with `"desde_etapa": 1` (also boundaries) and `"problemas": [{"n","nodo","estado": "abierto|curso|resuelto","t"}]` with `"problemas_titulos"`: ! / ✓ marks over the diagram that change from red to green over time. In addition `"migra": [{"de","a","t"}]` per stage (animated orange arrow from the legacy to the new service) and `"legacy": true` in nodes or equipment (LEGACY label and dotted border). The ITIL CMDB goes as a data-layer node: same PostgreSQL instance, separate schema (`itsm`: `cambios`, `elementos_config`, `relaciones_ci`), because the change is recorded in the same transaction as publication. External sources and systems (GitHub, Internet, external backup, providers) go in their own boundary (`"estilo": "ext"`, `"etiqueta": "abajo"`). To visually separate it from the whole-system boundary, its layers and nodes can go in fractional rows (e.g. `"fila": 4.25` and `"filas": 6.25`): leave ~40 px of air between both boundaries. |
| `seguridad` | **Not a separate section**: controls are distributed across the map layers and the system boundary | In each zone, `"seguridad": [{"t": "control", "ref": "OWASP A01…", "estado"?: "Diseñado", "d": "una frase"}]`. When hovering over the `ref` label (or the state), you see what the reference is and the vulnerability it covers; the template already knows them for OWASP A01–A10 (also «OWASP A01 · A07») and for defense in depth, segmentation, perimeter, integrity, non-repudiation, internal control, continuity, network and ACL. For another reference, or to specify the risk, add `"vuln": "una frase"`. **Every pill or tag carries a hover description**: the template ships a glossary (states Implementado/Simulado/Mock/Diseñado/Fuera/Demo, SLA/OLA/SLR/Contrato, pattern types, physical media, protocols and ports, allow/deny, base network and VLSM use, step types and screen states, agreement states (vigente, en medición, aún no aplica), relationship cardinalities, SIMULADO and LEGACY); agreements show goal, state in the phase and what they cover, and the model areas their tables. For a label specific to the case, add to the map `"glosario": {"texto de la pill": ["Título", "una frase"]}`; at the end, check that no visible pill is left without a card. On the map, `"frontera": {"titulo", "zonas": [capas que son el sistema], "detalle", "seguridad", "notas": {capa: "subtítulo"}, "cruces": [{"desde","sub","hacia","lado": "izq|der","sale"?}]}`: clickable dotted outline around the system with a context diagram (external actors, internal layers and a lock where it crosses). In addition `"fronteras": [...]` with more boundaries; with `"holgura": n` or `[arriba, derecha, abajo, izquierda]` they are drawn as an outer rectangle (e.g. «the whole system»); `"extras": ["flujos","vlsm","acl","redes_docker"]` chooses which tables each boundary shows and `"cadena": false` removes the arrows between layers in its context diagram |
| `patrones` | **Not a separate section**: each pattern goes in the architecture-map node that uses it | In the node, `"patrones": [{"nombre","tipo","estado"?,"porque": "una frase","diagrama": {"cols": [["A"],["B"],["C","D"]],"enlaces"?: [["A","B","etiqueta"]],"base": "B"}}]`: when the component is clicked, each pattern is shown with its diagram and only the brief reason |
| `puertos` | **It does not go in the HTML: it goes in `README.md`** (section “Puertos y accesos”, in Markdown) | The same tables as before, as Markdown tables: with columns `Qué` · `Desde tu máquina` · `Puerto interno` · `Red` · `Para qué / quién`: one row per compose service (also those not published: “solo interno”) and one per useful route behind Nginx (app, `/api/`, `/health`, `/metrics`, `/api/stream`, `/sim/`), with the full URL **as a link** (`[`http://localhost:9100/sim/`](http://localhost:9100/sim/)`; what does not open with GET, such as a POST or an internal route, goes without a link) and an **`Acceso`** column: what to enter with (demo user and key, JWT, service token, “público”, “sin login (demo)”). Below, a `tabla` “Usuarios de la demo” with user, key, role and what they can do, plus the link to login. Demo keys are all `123456` and are written in plain sight (also the database one). Machine secrets (`JWT_SECRETO`, `SIM_TOKEN`) never go in the HTML: only where they are (`.env`); if some other value should not appear in the shared variant, wrap it in `{{secreto:VALOR}}` (the local HTML shows it and `--artifact` hides it). If the case brings its own ports (legacy systems, firewall, VPN, MQTT), a second `tabla` “Puertos del caso” marking what is simulated or designed. Close with a `nota` of the command to change the published port. With `--raiz`, every port in `docker-compose.yml` must appear here and the section must have links and access |
| `cobertura` | Case requirements and courses | `cobertura` with the requirements; the traceability of the 28 courses is read from `trazabilidad`. **Optional**: if the user does not want it in the HTML, coverage stays only in the CONTRACT |

> Sections without a map (`caso`, `problemas`, `estrategias`, `valor`) are drawn on their own in **a centered 1000 px column** and their text occupies that whole width; the architecture uses the full width.

## Blocks

### `valor` (first section)
```json
{"tipo": "valor", "titulo": "Solución", "texto": "Un párrafo de valor y pitch, sin el nombre del producto."}
```
`texto` is the **first** thing read, under the name: the solution's value and
its **sales pitch**, in **a single paragraph** (≈ 300–600 characters; read in 20 seconds).
It goes in business language, without acronyms or technology names, and in this order:
1. **Who gains what:** the case problem that disappears, stated as a result.
2. **How it shows:** a measurable or verifiable result that the MVP actually demonstrates. Do not
   invent market figures.
3. **Why this solution:** the differentiator. For example, it builds on what already
   exists, works offline or leaves auditable evidence.
4. **How to start without risk:** a pilot, staged growth or what can be tested
   today.

The generator warns if it is missing, if it has more than one paragraph, if it exceeds 700 characters or if the
`valor` section is not the first.

### `portada`
When there is a `valor` section, the cover does not repeat the title: it shows `pitch` (what it is),
`datos` and `hilo`.
```json
{"tipo": "portada", "ceja": "Caso: …", "titulo": "Nombre",
  "pitch": "Qué es, en una frase con **lo esencial**.",
 "datos": [{"k": "Sedes", "v": "4"}], "hilo": [{"t": "Monitor", "d": "Envía FC y SpO2 **(simulado)**."}]}
```

### `mapa` (architecture, layers, deployment, network, screens, CI/CD)
`"interaccion": "detalle"`: instead of the grid of cards under the map, a panel that shows the detail of the layer (zone: `titulo`, `sub`, `detalle`, `simulado` and its components) or of the component that was clicked. Use it in the architecture map.
Positions are **explicit** in a grid (`col`, `fila`, starting at 0), so nothing
overlaps. Cell: 200 × 118 px (`ancho_celda` and `alto_celda` to change it). Use 4 to 6
columns.
```json
{"tipo": "mapa", "id": "arq", "titulo": "…", "descripcion": "…", "columnas": 6, "filas": 3,
 "zonas": [{"titulo": "DMZ · VLAN 10", "sub": "10.60.10.0/24", "col": [2, 2], "fila": [0, 1]}],
 "nodos": [{"id": "api", "titulo": "API FastAPI", "sub": "/api · JWT", "tipo": "servicio", "col": 3, "fila": 0,
            "simulado": false, "detalle": "Qué hace y por qué.", "archivos": ["backend/app/main.py"], "curso": "Curso · NN - Tema"}],
 "enlaces": [{"de": "nginx", "a": "api", "etiqueta": "proxy /api", "flujo": true, "paquetes": 2, "estilo": "async", "curva": 0}]}
```
- Node `tipo`: `servicio`, `bd`, `cliente`, `dispositivo`, `externo`, `cola`, `red`, or a network
  device with an icon (see “Physical network topology”).
- `flujo: true` animates data packets over the link; `estilo: "async"` draws it dotted.
- Under the map, the cards for all nodes appear automatically.
- At most **15 labeled links** per map (the generator warns): with more,
  labels cross. Split into a context map and a detail map, or leave secondary links
  unlabeled.

### Physical network topology (a `mapa` with equipment, media, ports and flows)
It is the diagram that makes clear **where each packet goes**. Use the same `mapa` with equipment
nodes (they draw their icon) and links with `medio`:
```json
{"tipo": "mapa", "id": "red-fisica", "titulo": "Topología física de la sede", "columnas": 5, "filas": 4,
 "zonas": [{"titulo": "Borde", "sub": "DMZ", "col": [0, 2], "fila": [0, 0]}],
 "nodos": [{"id": "core", "tipo": "switch3", "titulo": "Switch núcleo", "sub": "L3 · enruta VLAN", "col": 2, "fila": 1, "detalle": "…", "curso": "…"}],
 "enlaces": [{"de": "core", "a": "acc1", "medio": "troncal", "etiqueta": "VLAN 10,20", "puerto_de": "Te1/0/3", "puerto_a": "Te1/0/49"}],
 "flujos": [{"nombre": "Venta en caja", "ruta": ["pos", "acc1", "core", "srv", "bd"], "protocolo": "HTTPS", "descripcion": "…"}]}
```
- Equipment (`tipo`): `internet`, `router`, `firewall`, `switch3` (layer 3), `switch` (layer 2),
  `ap`, `balanceador`, `servidor`, `bd`, `nas`, `nube`, `pc`, `pos`, `iot`, `camara`,
  `impresora`, `telefono`, `usuario`.
- **Packet Tracer style** (recommended for the typical site): `"estilo": "packet-tracer"` draws each
  equipment as a Cisco-style icon (blue routers and switches, red firewall, servers, PC, AP,
  cloud) on a white canvas, with the name below; `sub` holds the hostname and model or the IP
  (`R1 · ISR 4331`, `10.60.30.10`). Cables take Packet Tracer colors (black copper, orange fiber,
  red serial, light-blue console) and each end carries its green link-active light.
- Media (`medio`): `troncal` (802.1Q), `fibra`, `cobre`, `serial`, `consola`, `wan`, `vpn`, `inalambrico`. A link
  with `medio` has no arrow (it is a cable); the legend appears automatically.
- `puerto_de` / `puerto_a`: interface at each end (`Gi0/1`, `Te1/0/49`, `eth2`).
- `flujos`: each one is a button; the packet jumps equipment by equipment along the `ruta` (consecutive
  pairs with a link, in either direction) and the hops are listed with ports, VLAN and
  medium. Put **at least 3**: the main flow, a user's access and the exit to the cloud,
  internet or backup.
- One typical site per diagram (core, access, edge and data center). If the case has
  several sites or regions, make another WAN map (sites as `router` joined by `wan`/`vpn`).

### `uml` (UML and other diagrams, with Mermaid included in the HTML)
```json
{"tipo": "uml", "diagrama": "secuencia", "titulo": "Secuencia del hilo conductor",
 "descripcion": "Qué muestra y cómo leerlo.", "codigo": "sequenceDiagram\n  participant A as API\n  …"}
```
| `diagrama` | Mermaid | For |
|---|---|---|
| `casos` | `flowchart LR`: actors `A((Cajero))`, use cases `UC1([Registrar venta])` inside `subgraph S[Sistema]`, `-.->|include|` | Who uses the system and for what |
| `clases` | `classDiagram` with `<<interface>>`, `<|..` (implements), `o--` (aggregates), multiplicity `"1" --> "*"` | Domain and patterns (label the relationship with the pattern: `: Strategy`) |
| `secuencia` | `sequenceDiagram` with `participant X as Nombre`, `->>`, `-->>`, `Note over` | Main flow and authentication |
| `estados` | `stateDiagram-v2` | Lifecycle of an entity |
| `actividad` | `flowchart TD` with `([Inicio])`, decisions `{¿Pregunta?}` and `-- Sí -->` | Business and ITIL processes |
| `componentes` | `flowchart LR` with `subgraph` per zone and `[(BD)]` | C4 containers |
| `despliegue` | `flowchart TB` with nested `subgraph`: host → network → container with image and port | Infrastructure |
| `er` | `erDiagram` | Only if you do not use `entidades` |

**Legibility (mandatory):**
- at most **12 nodes or participants** per diagram (if more, split);
- node texts of 2 to 5 words (use `<br/>` for a second line);
- decisions `{…}` with **1 to 3 words**: a diamond with long text becomes huge;
- `LR` for wide diagrams and `TD`/`TB` for processes;
- no emojis or HTML apart from `<br/>`;
- no typographic quotes inside nodes.

`construir_html.py` validates that the code starts with a Mermaid type and warns if any of
the mandatory diagrams is missing. `verificar_html.py` fails if a diagram has a syntax error.
On the page, each diagram has **Ampliar** (fullscreen) and **Ver el código**.

### `recorrido` (animated step by step over a map)
```json
{"tipo": "recorrido", "mapa": "arq", "titulo": "…", "ms": 4500,
 "pasos": [{"de": "gw", "a": "api", "titulo": "Ingesta", "md": "Qué pasa y por qué.",
            "payload": {"id": "monitor-1", "valor": 131}, "payload_titulo": "Mensaje",
            "codigo": {"archivo": "backend/app/routers/lecturas.py", "texto": "…"}}]}
```
- Each step highlights the link `de → a`, moves a packet and shows the explanation.
- If there is no link between those nodes, use `"nodo": "id"` to highlight only that node.

### `entidades` (database)
```json
{"tipo": "entidades", "columnas": 4,
 "tablas": [{"id": "paciente", "col": 1, "fila": 1, "desc": "…",
   "campos": [{"n": "id", "t": "serial", "k": "PK"}, {"n": "sede_id", "t": "int", "k": "FK", "ref": "sede.id", "nota": "ON DELETE RESTRICT"}]}],
 "relaciones": [{"de": "paciente", "a": "sede", "card": "N:1", "etiqueta": "atendido en"}]}
```
Place the hub tables (the most referenced) in the center so fewer lines cross.

### `estados` (simulable state machine)
```json
{"tipo": "estados", "columnas": 4, "filas": 2, "inicial": "abierto",
 "reloj": {"etiqueta": "SLA P1", "limite": 120},
 "estados": [{"id": "abierto", "titulo": "Abierto", "col": 0, "fila": 0, "desc": "…", "final": false}],
 "transiciones": [{"de": "abierto", "a": "en_progreso", "etiqueta": "reconoce"}],
 "escenarios": [{"titulo": "P1 a tiempo", "pasos": [{"estado": "abierto", "nota": "…"}, {"estado": "en_progreso", "min": 9}]}]}
```
`min` adds minutes to the clock; if it goes past the `limite`, the bar turns red.

### `vlsm` (calculated address table)
```json
{"tipo": "vlsm", "titulo": "…", "base": "10.80.0.0/16", "gateway": "primera",
 "subredes": [{"nombre": "Madrid · clínica", "zona": "Madrid", "hosts": 900, "vlan": 110}]}
```
- Sort from largest to smallest number of hosts and calculate prefix, mask, network, first and last
  host, broadcast, gateway and unused addresses.
- Show a to-scale bar and the step-by-step calculation.
- The generator verifies it with Python and fails if something does not fit.
- The plan allocates **the address space the case actually assigns**: in a multi-site case,
  one user subnet and one IoT subnet per site, with different hosts according to size; in a
  cloud case, the VPC per availability zone and per layer. Equal blocks for everyone are not
  VLSM.
- What lives in another space (the compose networks, a data center network, the `/30`
  tunnel addresses in `169.254.0.0/16`) goes in its own `vlsm` block or is cited on the map;
  never put into a base that contradicts the map addresses of the same section.

### Other blocks
- `tarjetas`: `{"items": [{"titulo", "etiqueta", "estado", "md", "campos": [["Problema", "…"]], "donde", "curso"}], "min": 240}`
- `tabla`: `{"titulo", "descripcion", "columnas": [], "filas": [[]], "nota"}`. Cells accept markdown and `[[etiqueta]]`.
- `metricas`: `{"items": [{"titulo", "valor", "unidad", "objetivo", "mejor": "mayor|menor", "max", "nota"}]}`
- `codigo`: `{"archivo", "texto", "nota"}`
- `comparar`: `{"a": {"titulo", "md"}, "b": {"titulo", "md"}}`
- `nota`: `{"clase": "atencion|curso", "titulo", "md"}`
- `texto`: `{"titulo", "md"}`
- `puntos`: `{"titulo", "items": [{"ataca": "Problema 01 · …", "titulo", "md", "cifra": "40 min", "cifra_nota": "de despacho detenido por cambio"}]}` (`ataca` is optional: a small line above the title). Numbered list; `cifra` is optional (on the right) and only used with a number that comes from the case; if no item has it, the list uses the full width
- `cobertura`: `{"requerimientos": [{"r": "R1", "texto", "categoria": "Implementado + Mock", "donde", "curso"}]}`.
  The valid categories are Implementado, Simulado, Mock, Diseñado and Fuera.
- `html`: `{"html": "…"}`. It is the escape hatch for something no block covers.

## Quality rules

1. **Explain, do not enumerate.** Every map has `descripcion`, every node has `detalle` (what it
   does and why) and every walkthrough step says what happens and what would happen if it failed.
2. **Concrete data:** ports, routes, IPs, table names, thresholds and SLA times. No
   “the database stores the data”.
3. **Simulated things are marked:** `simulado: true` in nodes and “(simulado)” in text.
4. **Traceability:** `curso` in nodes and cards, plus `trazabilidad` with several rows
   per course when applicable (one per concept used). `curso` and `video` are copied from
   `references/cursos/INDICE.md`.
5. **Real sources:** `archivos`, `donde` and `codigo.archivo` point to paths in the MVP. When
   synchronizing, `--raiz OUT` warns about those that do not exist.
6. **Exact terms.** SLA is with the customer, OLA only between internal areas and with a
   third party it is a **support contract**; each OLA or contract is stricter than the SLA it
   backs (a backup that sustains an RPO of 15 min cannot be daily). Availability
   is time in service / window time, not request success rate. Any
   named pattern (GoF, resilience or integration: State, Circuit Breaker, Bulkhead,
   Saga) is named only if the code has its roles and states (State = one class per state;
   Circuit Breaker = closed/open/half-open that cuts calls); otherwise, its real name
   (transition table, canary gate, hash chain, reverse proxy).
7. **The walkthrough shows what actually travels:** when synchronizing, each `payload` is copied from
   a labeled capture in `OUT/docs/evidencia.txt` (`### POST /api/...` and below the
   response). Internal calls to a mock are not seen in a `curl` to the API: capture them with
   `curl -s -X POST <base>/sim/mock/<id> -d '<el body que manda el backend>'`. With
   `--evidencia OUT/docs/evidencia.txt`, the generator warns about values that do not appear in
   the evidence; a trimmed or illustrative payload carries “simplificado” in `payload_titulo`.
8. Run `verificar_html.py` and leave **0 blocks with errors**, 0 overlapping texts and 0 warnings from
   `construir_html.py`. If a zone has a long `sub`, the generator moves it to a second line.
