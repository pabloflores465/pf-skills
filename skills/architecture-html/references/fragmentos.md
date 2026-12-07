# Map fragments: who writes what

The architecture map is a single `mapa` block, but several agents write it at the same time, each in its
fragment under `OUT/docs/arquitectura/mapa/`. `SK/scripts/unir_mapa.py` merges them by key and validates. The
full format of each field is in `MV/references/formato-contenido.md` (`arquitectura`,
`itil` and `seguridad` rows of the table, plus the `mapa`, `entidades` and `vlsm` blocks); the example assembled in
fragments is in `SK/assets/ejemplo/mapa/` (imitate its level of detail, **not** its architecture).

## Merge rules

- Elements are identified by key: `nodos` by `id`; `zonas`, `fronteras` and `acuerdos` by
  `titulo`; `etapas` by `corto`; `enlaces` by `de`+`a`; `tablas` and `grupos` by `id`; `seguridad` by
  `t`; `patrones` by `nombre`; `flujos` by `titulo`.
- A fragment **completes** an element that already exists with only its key and the new fields:
  `{"nodos": [{"id": "pagos", "modelo": "pagos"}]}`. One with a new key is added.
- `"_borrar": true` removes an element. A different simple value wins last (reported as a conflict:
  if it appears, someone overwrote a field that was not theirs).
- **Nobody invents ids:** all come from the id table in `OUT/DISENO.md`. If one is missing, it is reported.

## What to take and what to ignore from `formato-contenido.md`

That file belongs to `mvp-videos`, which also implements. Here the following do **not** apply: real `archivos`, the
"puertos" section, "sale del CONTRATO", mandatory `redes_docker`, the traceability of the 28 courses (with
`perfil: "arquitectura"` only those used are cited). The **physical network is mandatory** (see below). `contenedor` is a free
list `[[clave, valor]]` of how the part is operated (Runtime, Disparador, Escalado, Región, Imagen…), not
just Docker. In flows, `pantalla` and `endpoint` are optional: a step without a screen (a model that
decides, an event) carries its event or topic in `endpoint` and nothing in `pantalla`.

## Rules so that everything fits

- **Create each part in the base**, even if it is born later: with `desde_etapa` (or `solo_etapas`) and its real `id`.
  Thus the other agents complete it by `id` from their fragment. Use `cambios` per phase only to
  **modify** something that already exists (name, type, place, detail, scope) or to remove it (`null`). If a
  layer or part is born **only** inside `cambios`, its security, flow or data fields must also go
  inside that stage (`evolucion.etapas[F2].cambios.zonas[...]`): avoid it unless necessary.
- The **main boundary** is `frontera` (singular, the one that draws the system context); it is completed
  from a fragment with `{"frontera": {"seguridad": […]}}`. The others go in `fronteras` and each must
  have `zonas` or `nodos`.
- The `sub` of a stage rules **from that stage** until another one changes it.
- A flow also has a phase: `desde_etapa` or `solo_etapas` in the flow shows it only in those phases
  (e.g. today's flow only in Start). A flow whose route uses a part that is retired must have a phase.
- Fragments name layers and boundaries by their **original title** (or their `id`), even if `cambios` renames
  them in a phase: the merge happens before applying the changes. With the new title a ghost layer is created
  (without `col` or `fila`) and `unir_mapa.py` flags it as an error.
- `cambios` is not only for the Base: each agent can add the phase changes of **its** fields with
  `{"evolucion": {"etapas": [{"corto": "F4", "cambios": {"zonas": {"Datos": {"seguridad": […]}}}}]}}`
  (merged by `corto`); Security writes the changes of controls, Data the ones of models, etc.
- Normal form of a model or subset: `1FN`, `2FN`, `3FN`, `FNBC`, `desnormalizado`, `estrella`,
  `no cumple 1FN`, `crudo` or `sin verificar`, always with `forma_normal_nota`. A subset **does not** inherit
  the global model's: set its own. `"campos": {"tabla": ["col1", "col2"]}` in a subset leaves only those
  columns (expand/contract at column level, with `modelo_fases`).
- The **4 screen states** (`estados` of Frontend) go in a fan: `columnas: 3`, `filas: 3`,
  Cargando at `(0, 1)` and Con datos, Vacío and Error at `(2, 0)`, `(2, 1)` and `(2, 2)`, with one transition out and
  one back per state and `escenarios` to simulate. In a zigzag the arrows cross.
- Two things are named similarly: `fases` in a part (text per phase: why it changes) and `evolucion.fases`
  (optional bands over the timeline, almost never necessary). The part × phase matrix lives only in
  `DISENO.md`: the HTML **does not** carry a phase table (it is redundant with "Cómo cambia por fase" of the detail).
- Arrows are **routed by themselves**: if the direct curve crosses someone else's box, the engine tries other sides
  and curvatures without leaving the drawing. If in a dense map it still crosses something (`revisar_html.mjs` flags it per
  phase), move a box or give the link `"via": [[col, fila], …]`: waypoints in grid
  coordinates (`[1.5, 0.5]` is the gap between columns 1 and 2, between rows 0 and 1).
- A boundary by `nodos` is drawn as the rectangle that encloses its members: non-members must not
  fall inside (`unir_mapa.py` warns). If that is not possible, use a boundary by `zonas`.
- `legacy: true` marks what **is replaced** (LEGACY); `existente: true`, what already exists and **stays**
  (EXISTENTE), such as machines, PLCs or an ERP that is not touched.
- Pattern types with a card: `arquitectura`, `dominio`, `integración`, `migración`, `entrega continua`,
  `resiliencia`, `datos`, `mensajería`, `seguridad`, `concurrencia`, `presentación`, `despliegue`,
  `GoF creacional|estructural|comportamiento`. Another type needs its entry in `glosario`.
- Security references with a card: OWASP A01–A10, IEC 62443, ISA-95/Purdue, Sparkplug, PCI DSS,
  GDPR, privacidad, consentimiento, ISO 27001, NIST, zero trust and the principles (defense in depth,
  segmentation…). Another reference: `vuln` in the control or an entry in `glosario`.
- Network figures (VLSM hosts, ports) that the case does not give: marked as an assumption in `descripcion`.
- `nodo_acuerdos` is the component where the agreements live (a repository, a service catalog, an
  operations wiki): the one corresponding to the design.
- `ocultar_fronteras: [titles]` in a stage hides boundaries; in a boundary's context diagram,
  `cadena: false` avoids drawing arrows between layers that do not form a chain.

## Fragments and owners

| File | Agent | Content |
|---|---|---|
| `00-base.json` | Base | `_seccion` (order 20, id `arquitectura`, nav and title), `_bloques_despues` (empty: no phase table), `tipo: "mapa"`, `id: "arq"`, `titulo`, `interaccion: "detalle"`, `columnas`, `filas` (they can be fractional), `ancho_celda`, `alto_celda`, `ancho_nodo`, `alto_nodo`; **zonas** (`titulo`, `col: [c0, c1]`, `fila: [f0, f1]`, `sub`, `detalle`, `simulado`, `desde_etapa`, `solo_etapas`, `fases`); **nodos** (`id`, `tipo`, `titulo`, `sub`, `col`, `fila`, `detalle`, `porque`, `legacy`, `simulado`, `categoria`, `desde_etapa`, `solo_etapas`, `fases`, `curso`, `archivos` planned); **enlaces** (`de`, `a`, `etiqueta`, `estilo`, `curva`, `via`, `flujo`, `paquetes`); **fronteras** (`titulo`, `zonas` or `nodos`, `holgura`, `pad`, `etiqueta`, `estilo`, `detalle`, `desde_etapa`, `cadena`, `notas`); **evolucion** (`inicial`, `nota_kpis`, `problemas_titulos`, `etapas`: `titulo`, `corto`, `nota`, `ocultar`, `ocultar_zonas`, `ocultar_fronteras`, `sub`, `migra`, `problemas`, **`cambios`**) |
| `10-datos.json` | Data | `modelos` (global + one per store that is not a subset; with `titulo`, `titulo_corto`, `columnas`, `lienzo: true`, `tablas` with `campos` `{n, t, k, ref, i, nota}`, `relaciones` `{de, a, card, etiqueta}`, `grupos` `{id, titulo, color, fila, cols, tablas}`, `forma_normal`, `forma_normal_nota`, `indices`); in zonas and nodos: `modelo` (id or subset `{"de", "grupos", "tablas", "titulo", "forma_normal", "forma_normal_nota"}`) and `modelo_fases` (`{"F3": <model or subset>}`) |
| `20-flujos.json` | Flows | **Frontend** boundary (mandatory): `flujos`, `pantallas`, `casos`, `casos_rel` and `estados` (the 4 screen states, with scenarios); **Backend** boundary (mandatory): `endpoints`, `secuencia` and `capas`. User flows go in Frontend, not loose in the layers; only today's flow can go in the current system's layer. Format of `flujos` (`titulo`, `actor`, `pasos`: `titulo`, `tipo: ok|alt|error`, `desde`, `vuelve`, `ruta` of ids **connected by links**, `quien`, `usuario`, `sistema`, `endpoint`, `pantalla: {nombre, url, estado, mensaje, elementos}`), and if applicable `pantallas`, `estados`, `endpoints`, `secuencia`, `capas`; today's flow in the current system's layer |
| `30-seguridad-red.json` | Security and network | In zonas: `seguridad` (`t`, `ref`, `estado`, `d`, `vuln` optional), `equipos` (`id`, `tipo`, `titulo`, `sub`, `d`, `simulado`), `subredes`, `continuidad`; in fronteras: `seguridad`, `extras`, `cruces`; in nodos: `contenedor` (`[[clave, valor]]`: image or runtime, port, healthcheck, scaling, trigger), `continuidad`, `simulacion`; at the root: `vlsm`, `acl`, `redes_docker` (or the network table that applies), `enlaces_fisicos`, `flujos_fisicos`. **Equipment in all layers** (on-site or in the cloud) so that each one flips, physical links between them, network flows of the main use cases, VLSM and ACL; assumptions marked as assumption; the main boundary carries `"extras": ["flujos", "vlsm", "acl"]` |
| `40-patrones-acuerdos.json` | Patterns and agreements | In nodos: `patrones` (`nombre`, `tipo`, `estado`, `diagrama: {cols, enlaces?, base}`, `porque`); in `evolucion`: `acuerdos` (`tipo`, `titulo`, `meta`, `partes`, `metas`, `respalda`, `cubre`, `estados` one per stage) and `nodo_acuerdos`; at the root: `glosario` (`{"texto de la pill": ["Título", "una frase"]}`) |

An agent can add more of its own fragments (`50-…json`) if the case asks for it (e.g. extra `vistas` in
nodes, an extension). The text sections (`secciones/-10-caso.json`, `-5-problemas.json`,
`-3-estrategias.json`, `00-valor.json`) are written by the Base agent. `00-valor.json` carries the idea in one or two sentences (`texto`) and `partes` (4–7, `{titulo, md, resuelve: [problem no.]}`); see "Clear solution" in `principios-html.md`.

## Everything can change over time: `cambios` per phase

Each stage can bring `cambios`, which **accumulate from Start to the chosen phase**. The map of each phase
is drawn with its own specification, so the starting point can be totally different from the
end (other layers, other components, other boundaries):

```json
{"corto": "F1", "titulo": "Fase 1: separar canales", "cambios": {
  "mapa":      {"columnas": 5},
  "zonas":     {"Servidor único": {"titulo": "Legado", "col": [0, 0]}, "Nube": {"col": [2, 3], "fila": [0, 2], "detalle": "…"}},
  "nodos":     {"web": {"titulo": "App móvil", "tipo": "cliente", "col": 1, "legacy": false, "detalle": "…", "porque": "…"},
                "api": {"tipo": "servicio", "titulo": "API de pedidos", "col": 2, "fila": 0, "detalle": "…"},
                "app": null},
  "enlaces":   {"web>app": null, "web>api": {"etiqueta": "HTTPS"}},
  "fronteras": {"Sistema": {"nodos": ["web", "api", "db"]}, "Nube": {"nodos": ["api"]}},
  "modelos":   {"pedidos": {"tablas": […]}}
}}
```

- The key of a component is its `id`; that of a layer or boundary, its `id` or its **original title** (it still
  works after renaming it). A new key **adds** the part from that phase; `null`
  **removes** it (and its links go with it); an object is merged field by field; a list is replaced.
- Any field can change: title, type, layer and place (`col`, `fila`), `detalle`, `porque`,
  `contenedor`, `seguridad`, `patrones`, `modelo`, `flujos`, `equipos`, what a boundary spans
  (`nodos`, `zonas`, `holgura`), link labels, the grid (`mapa`) and network tables.
- "How it changes by phase" (in the detail of each part) describes only what changed
  ("it is now called…", "it changes place", "what it spans changes", "its controls change"…); its own
  text in `fases: {"F1": "…"}` goes first and explains **why** it changes.
- Use it for structural things; to show or hide something, `ocultar`, `desde_etapa` or
  `solo_etapas` are enough, and for a subtitle, `sub`. Small example: `SK/assets/ejemplo-cambios/`.
- `unir_mapa.py` validates **each phase** with its changes applied (cells, ids, boundaries, routes, models).

## Checking a fragment

```bash
python3 -I SK/scripts/unir_mapa.py OUT/docs/arquitectura     # une y valida todo lo que hay
python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura /tmp/prueba-<agente>.html
```

`unir_mapa.py` fails with nonexistent ids, cells occupied by two nodes at the same time, phases that do not exist in
`fases` or `modelo_fases`, subsets of areas that do not exist and agreements with a number of states different from
that of stages; it warns when a flow route jumps between nodes without a link.
