---
name: architecture-html
description: Starting from a problem (text or a .docx/.pdf/.md case) it designs an architecture of its own —in any style: modular monolith, microservices, events, serverless, edge/IoT, data platform, mobile, Strangler Fig over a legacy system…— and delivers ONLY the interactive HTML (without implementing or creating a demo). It uses the HTML engine and the embedded knowledge of mvp-videos (28 courses). The HTML includes an animated map by layers with details for each component, a timeline by phases that shows how each part evolves (appears, changes, is retired, its migrations), data models per store that change by phase with their normal form, flows with screens, OWASP security per layer, physical network if applicable, patterns, SLA/OLA agreements and a description in each pill. It generates architecture variants and reviews the result with subagents. Everything is extensible: own template, views and extensions (three.js, compiled Svelte, D3).
disable-model-invocation: true
argument-hint: "[problem | path to the .docx/.pdf/.md case] [--salida arquitectura/<slug>] [--variantes 3] [--repo <name>]"
---

# Architecture in HTML (only the HTML)

Arguments received: `$ARGUMENTS`

Deliver **one HTML** that explains an architecture designed for the problem and how it evolves over time.
It does **not** write solution code, a demo, a simulator or docker-compose. What is reused from
`mvp-videos` are the **principles and the HTML engine** and the knowledge from the courses; the architecture
is new in each case.

## Paths

- `SK` = `${CLAUDE_SKILL_DIR}` (if it appears unsubstituted: the folder of this `SKILL.md`).
- `MV` = the `mvp-videos` skill: `SK/../mvp-videos`, or `~/.claude/skills/mvp-videos`. If it does not exist, stop and
  ask to install it: its template and scripts are the HTML engine.
- `OUT` = `--salida` or `arquitectura/<slug>` in the current directory, with an absolute path. The HTML lives in
  `OUT/docs/arquitectura/` (content, sections and fragments) and is output to `OUT/docs/arquitectura.html`.
- `N_VAR` = `--variantes` (3; with 1 no variants are generated).

Always pass absolute paths to subagents.

## Material

| File | What it is | Who reads it |
|---|---|---|
| `SK/references/metodo.md` | From the problem to the architecture: attributes, style catalog, layers, data and its evolution, flows, security, **phases** and patterns | You and all agents |
| `SK/references/principios-html.md` | The HTML principles reused in any architecture (reviewer's checklist) | Everyone |
| `SK/references/fragmentos.md` | Which map fragment each agent writes, its fields and how they are merged | Fragment agents |
| `SK/references/extensiones.md` | Extra views, extensions (three.js, Svelte, D3) and own template | Whoever needs something the template does not provide |
| `SK/assets/ejemplo/` | A complete case in fragments (modernization of a distributor): imitate its **level of detail**, never its architecture, names or domain | Fragment agents |
| `SK/assets/ejemplo-cambios/` | Minimal case where everything changes by phase (`cambios`): layers, components, links and boundaries | Base agent |
| `SK/assets/ext/vista3d.js` | Example extension with three.js | If the case asks for a spatial view |
| `MV/references/formato-contenido.md` | Format of each block and field of the template | Fragment agents |
| `MV/references/reglas-mvp.md`, `MV/references/mapa-cursos.md`, `MV/references/resumenes/`, `MV/references/cursos/INDICE.md` | Knowledge from the 28 courses (cite `[Curso NN]`) | You and the agents, according to their area |
| `MV/references/casos/guia-casos.md` | How to trim a written case | You, if there is a case |
| `SK/scripts/unir_mapa.py` | Merges the fragments and validates ids, cells, routes, phases and models | Everyone |
| `MV/scripts/construir_html.py`, `MV/scripts/verificar_html.py` | Build the HTML and check that it renders without errors or overlapping texts | Everyone |
| `SK/scripts/revisar_html.mjs` | Walks the HTML like a person (layers, components, phases, flows, flips) and reports JS errors, pills without description and overflow on mobile | You and the reviewer |

**Without subagents** (if the tool is not available or the user asks for it): do the same steps in
order, on your own — brief variants in one file, `DISENO.md`, the five fragments one after another and the
review with `revisar_html.mjs` and your own screenshots.

## Phase 0 — Startup (≤ 2 min)

In a single message: `mkdir -p OUT/docs/arquitectura/{secciones,mapa}`; read `SK/references/metodo.md` and
`SK/references/principios-html.md`; if the argument is a path, `python3 -I MV/scripts/leer_caso.py
"<ruta>" > OUT/CASO.md`; if it is text, save it to `OUT/CASO.md`. If there is no problem, ask once with
AskUserQuestion.

## Phase 1 — Architecture variants with subagents (≤ 6 min)

Launch **`N_VAR` subagents at once** (one message, in the background), each with a different style
from the catalog in `metodo.md` §2 that can truly solve the case (not three versions of the same one). Brief:

> Read `<OUT>/CASO.md`, `<SK>/references/metodo.md` and `<MV>/references/reglas-mvp.md`. Propose an
> architecture in the **<style>** style for this case in `<OUT>/variantes/<k>-<style>.md`: problems it
> solves and how; layers and components (id, type, why); data stores with owner and normal form;
> phases Start → F1…Fn → End with the goal of each one and the part × phase matrix (`metodo.md` §7); risks;
> which quality attribute wins and which it sacrifices. Cite `[Curso NN]`. Be concrete and brief (≤ 2 pages).
> Do not write JSON or HTML. You have 5 minutes.

When they return, compare the variants in a table with the case's quality attributes and choose one (or a
combination). If two are very close and the choice changes the result a lot, ask the user
with AskUserQuestion showing the table; if not, decide and continue. The discarded ones go to "Estrategias"
with one line on why not.

## Phase 2 — `OUT/DISENO.md`, the single source of truth (you, ≤ 5 min)

1. Numbered problems (3–6) and constraints of the case.
2. Decision: chosen style, why, and why not the discarded variants.
3. **Id table:** layers (`titulo`, `col`, `fila`) and components (`id`, `tipo`, `titulo`, layer, `col`,
   `fila`), with no two components in the same cell in the same phase; links (`de → a`, label).
   Grid made to measure (columns and rows the design needs; fractional rows to separate).
4. **Phases** (`Start`, `F1`…, `End`): goal of each one and the complete part × phase matrix (components,
   layers **and boundaries**), with what changes in each cell that is not "same": appears, is retired, changes
   name, type, layer, technology, controls, operation or scope. The starting point can be very
   different from the end: what changes structurally goes in `cambios` per phase (`fragmentos.md`). Problems:
   in which phase they open, advance and are resolved.
5. Data: stores, owner of each datum, global model and per store, normal form and **how they change by
   phase** (`modelo_fases`) with the migration pattern used (`metodo.md` §4).
6. Flows (use cases per actor), security per layer, **physical network of each layer** (on-site or
   cloud equipment, links, network flows, VLSM and ACL, with marked assumptions), patterns with real roles,
   agreements with parties, goals and status per phase.

## Phase 3 — Fragments in parallel (≤ 8 min)

Launch **at once** five subagents (one message, in the background); each writes only its fragment of
`OUT/docs/arquitectura/mapa/` according to `SK/references/fragmentos.md`:

| Agent | Writes |
|---|---|
| Base | `mapa/00-base.json` (layers, components, links, boundaries —always **Frontend** and **Backend**, with their `nodos` or `zonas`—, evolution with stages, `fases` per part) and the text sections `secciones/-10-caso.json`, `-5-problemas.json`, `-3-estrategias.json`, `00-valor.json`; also `contenido.json` with `{titulo, marca, estado: "diseño", perfil: "arquitectura", secciones: [], trazabilidad: [rows of the courses used]}` (`perfil` turns off the warnings specific to an MVP: mandatory physical network and the 28 courses) |
| Data | `mapa/10-datos.json` |
| Flows | `mapa/20-flujos.json` |
| Security and network | `mapa/30-seguridad-red.json` |
| Patterns and agreements | `mapa/40-patrones-acuerdos.json` (and extensions or `vistas` if the design asks for them, see `extensiones.md`) |

Common brief:

> Read `<OUT>/DISENO.md` (source of truth: use **only** its ids), `<SK>/references/fragmentos.md`,
> `<SK>/references/principios-html.md` and `<MV>/references/formato-contenido.md`; look at the equivalent
> fragment of the example in `<SK>/assets/ejemplo/mapa/` for the level of detail (do not copy its domain or
> its architecture). Write only your file. Cite `[Curso NN]` where it decides something. No figure that the case
> does not give. When finished, validate with `python3 -I <SK>/scripts/unir_mapa.py <OUT>/docs/arquitectura` (fix what is
> yours; report others' issues) and with `python3 -I <MV>/scripts/construir_html.py <OUT>/docs/arquitectura
> /tmp/prueba-<agente>.html`. You have 7 minutes. Finish with what you wrote and what was left pending.

## Phase 4 — Merge, build and review with subagents (≤ 8 min)

1. `python3 -I SK/scripts/unir_mapa.py OUT/docs/arquitectura` until 0 errors (warnings are read and
   fixed if they matter). Chain the steps with `&&`: if one fails, do not review an old HTML.
2. `python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura OUT/docs/arquitectura.html`, then
   `python3 -I MV/scripts/verificar_html.py OUT/docs/arquitectura.html` (0 and 0) and
   `node SK/scripts/revisar_html.mjs OUT/docs/arquitectura.html --captura OUT/docs/capturas`
   (no problems).
3. Launch **two reviewers at once** with fresh eyes (do not give them your conclusions, only paths):
   - **Interface:** open the HTML in headless Chrome (CDP, like `revisar_html.mjs`), on desktop
     (1600 px) and mobile (390 px), light and dark theme; open layers, components, boundaries, phases, flows and
     flips; look at the screenshots and report visual problems with evidence (screenshot and what looks wrong):
     cut or overlapping texts, misplaced arrows, labels that cover things, contrast, empty or
     crowded spaces, pills without a card, things that do not respond.
   - **Content:** compare the HTML (and `DISENO.md`) with `principios-html.md` and `metodo.md`: invented
     figures, incoherent phases (something used before it is born, violated dependencies, two owners of
     a datum at the end), stores without their own model, agreements with "cumple la meta", patterns without their roles,
     biases of an architecture that the case does not ask for.
   Each reviewer delivers a prioritized list with evidence. You fix (or launch fixes in parallel
   per fragment) and repeat step 2.

## Phase 5 — Deliver

- With the Artifact tool: `python3 -I MV/scripts/construir_html.py OUT/docs/arquitectura
  OUT/docs/arquitectura.artifact.html --artifact`, publish it and give the link. If not, `open
  OUT/docs/arquitectura.html` and give the absolute path.
- With `--repo`: `COMMIT_MSG="Arquitectura en HTML" bash MV/scripts/publicar_repo.sh OUT REPO "<título>"`
  (repository **private**).
- Respond with: the chosen architecture and why (and the discarded ones), the phases in one line each,
  the HTML link, what the subagents reviewed and how it turned out, and any change to the template or
  extension created.

## If something does not fit the template

Nothing is fixed: layers, components, boundaries, phases, sections and views come from the design. If the case asks for
a view that does not exist, use `vistas`, an extension (three.js, compiled Svelte, D3) or your own copy of
the template, according to `SK/references/extensiones.md`. What serves all cases is proposed for the
shared engine in the final response.
