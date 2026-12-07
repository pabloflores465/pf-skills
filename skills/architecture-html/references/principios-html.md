# HTML principles (what is reused in any architecture)

These rules come from iterating the HTML with the user. They are independent of the architecture: they apply equally
to a monolith, microservices, functions, IoT or a data platform. The reviewer (subagent) uses them
as a checklist.

## Page structure

- Sections, in order: **Enunciado** (the case, quoted), **Problemas** (numbered), **Estrategias** (what is
  done and why this architecture and not the discarded variants), **Solución** (`valor` block: the
  pitch in a business paragraph, without an invented product name as protagonist) and **Arquitectura**
  (a single interactive map; no phase table: each part tells its evolution in its detail).
- Text sections go in a centered 1000 px column; the map uses the full width.
- **Less text, more graphic and animation:** everything that can be shown on the map goes on the map (layers,
  flows, phases, agreements, data), not in separate sections.

## Clear solution

- The **Solución** section is not a dense paragraph: it is **the idea in one or two sentences** (`texto`) and below
  **4 to 7 parts** (`partes: [{titulo, md, resuelve: [problem no.]}]`), each with a title that
  is understood on its own ("What is built", "What happens when buying", "What is not touched", "How it is launched"),
  two or three sentences in plain language and the problem it solves. Each problem is resolved by at
  least one part. No unexplained jargon (outbox, thenable, canary): say what it does.

## Frontend and Backend, always

- Every architecture has a **Frontend** boundary (what people use) with all the flows, the
  screens, the use cases and the 4 states, and a **Backend** boundary (the server side) with endpoints or
  events, the sequence of the main case and the layers. What they surround changes, not the fact that they exist.

## Animated by default

- Everything moves without anyone asking: packets on **all** data links of the map (a link is
  turned off with `"flujo": false`), use cases that are traversed per actor, animated sequences and patterns, and the
  timeline that animates what is born or changes. It respects `prefers-reduced-motion`.

## The map

- Layers (zonas) with their name and network or subtitle; components in cells that do not overlap; deliberate
  space between groups (fractional rows such as `4.25` to separate blocks).
- Click on a layer, component or boundary = its detail below the map, in a centered 1000 px column, in
  this order: type and title → **Por qué** → **Esquema** (subtitle, enters from / exits to) → Qué hace
  → **Cómo cambia por fase** → agreements that cover it → container or operation → patterns → data
  model → extra views. **Clicking the same thing again closes it** (toggle).
- The detail lists and schemas show only what exists in the chosen phase.
- **Legacy** is marked (LEGACY), what already exists and stays (EXISTENTE), and **everything that can be
  simulated** —external systems and physical devices— says **SIMULADO**.
- Boundary and migration labels do not cover titles or components; arrows enter their
  box straight and **none crosses a box other than its origin or destination**, in any phase; no text
  overlaps (checked by `verificar_html.py` and `revisar_html.mjs`).

## Physical view

- **Each layer flips (⟲) to its physical network**: its equipment (on-site or in the cloud), the cables or links
  with their medium, and its highlighted VLSM subnet. The main boundary shows the network flows, the full VLSM
  and the ACLs. Without case figures, assumptions marked as assumption; never omitted.

## Timeline

- No title or play button: title and note of the phase **above**, the track below with
  `Start · F1 … · End`. "Fase", never "Ola". No invented months.
- **The track feels like a three.js control, not a form** (the template's own rail, never a native
  `<input type="range">`): the position is a **continuous value** that chases its target with exponential
  damping independent of frames per second (`x += (y − x)·(1 − e^(−λ·dt))`, like `THREE.MathUtils.damp`),
  drawn in a `requestAnimationFrame` loop, without fixed-duration CSS transitions. Each phase is a
  **visible stop** with its label **centered just below**; fill and traversed dots in accent color; the
  current phase with its label in a pill; full phase title on hover, **below** the stop.
  **Dragging traverses the phases live**: the cursor follows the pointer with a bit of inertia and the map changes when
  crossing each stop; on release it settles on the nearest one. A click on the rail goes to the nearest stop;
  keyboard with arrows, Home and End (`role="slider"`, `aria-valuetext` = phase title).
- **Nothing flickers when changing phase.** A phase with `cambios` redraws the map: the new map is born showing the
  previous phase (without transitions) and from there animates only what changes; the rail position and the ongoing
  drag live outside the map and survive the redraw; focus moves to the new rail only if the keyboard was used (without a
  focus ring after a click). `revisar_html.mjs` checks it (stops, snap, real drag and flicker).
- Changing phase changes the map: components appear and disappear, subtitles change, migrations are drawn,
  problem badges advance and agreements change status. With `cambios`, each
  phase can have other layers, boundaries, links and details: **everything visible can evolve**, and
  the detail of each part tells how it changed and why. When flipping a layer to
  its physical view, marks that do not apply are hidden.

## Pills and labels

- **Every pill has a description on hover** (and with keyboard): states, agreement types, OWASP and
  security principles, equipment types, media, protocols and ports, cardinalities, pattern
  types, phase states. The template brings a glossary; case-specific ones go in the map's `"glosario"`.
- Agreements go in structured cards: type and status, title, parties, the goal in rows (what is measured
  → value), what they support and what they cover. Status `vigente`, never "cumple la meta".

## Data

- Each store with its own model (in addition to the global one), with its normal form, its real keys, its
  relations (and those that go out to other schemas) and its indexes. If a model changes by phase, the one of
  the chosen phase is shown ("desde F3").

## Text

- Neutral Spanish, short sentences, no unnecessary jargon; short lists instead of paragraphs.
- No invented figures; machine secrets by name only (`JWT_SECRETO`), never their value.
- `porque` and `detalle` of each component in language that a business person understands.

## Quality checked before delivery

`unir_mapa.py` without errors · `construir_html.py` without errors · `verificar_html.py`: 0 blocks with errors and
0 overlapping texts · `revisar_html.mjs`: 0 JS errors, 0 pills without description, no overflow at 390 px ·
visual review by a subagent (desktop and mobile, light and dark) without open problems, which also
**drags, releases and clicks** the timeline (the cursor snaps, no label is covered by
the cursor or by a focus box).
