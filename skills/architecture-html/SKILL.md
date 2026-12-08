---
name: architecture-html
description: Starting from a problem (text or a .docx/.pdf/.md case) it designs an architecture of its own —in any style: modular monolith, microservices, events, serverless, edge/IoT, data platform, mobile, Strangler Fig over a legacy system…— and delivers ONLY the interactive HTML (without implementing or creating a demo). It uses the HTML engine and the embedded knowledge of mvp-videos (28 courses), and the shell, design system and final check of html-artifacts. The HTML includes an animated map by layers with details for each component, a timeline by phases that shows how each part evolves (appears, changes, is retired, its migrations), data models per store that change by phase with their normal form, flows with screens, OWASP security per layer, physical network if applicable, patterns, SLA/OLA agreements and a description in each pill. It generates architecture variants and reviews the result with subagents. Everything is extensible: own template, views and extensions (three.js, compiled Svelte, D3).
disable-model-invocation: true
argument-hint: "[problem | path to the .docx/.pdf/.md case] [--output arquitectura/<slug>] [--variantes 3] [--repo <name>]"
---

# Architecture in HTML (only the HTML)

Arguments received: `$ARGUMENTS`

Deliver **one HTML** that explains an architecture designed for the problem and how it evolves over time.
It does **not** write solution code, a demo, a simulator or docker-compose. What is reused from
`mvp-videos` are the **principles and the HTML engine** and the knowledge from the courses; the architecture
is new in each case.

## Paths

- `SK` = `${CLAUDE_SKILL_DIR}` (if it appears unsubstituted: the folder of this `SKILL.md`).
- `MV` = the `mvp-videos` skill: `SK/../mvp-videos`, or `~/.claude/skills/mvp-videos`. Its template and scripts are the
  full HTML engine. If it does not exist, use the fallback below instead of stopping.
- `HA` = the `html-artifacts` skill: `SK/../html-artifacts`, or `~/.claude/skills/html-artifacts` (also
  `~/.codex/skills/html-artifacts`, `~/.config/opencode/skills/html-artifacts`). It supplies the design system,
  the theme, the print styles and the final check in **every** build, and it is the whole engine when `MV` is missing.
- `OUT` = `--output` or `arquitectura/<slug>` in the current directory, with an absolute path. The HTML lives in
  `OUT/docs/architecture/` (content, sections and fragments) and is output to `OUT/docs/architecture.html`.
- `N_VAR` = `--variantes` (3; with 1 no variants are generated).

Always pass absolute paths to subagents.

## Material

| File | What it is | Who reads it |
|---|---|---|
| `SK/references/method.md` | From the problem to the architecture: attributes, style catalog, layers, data and its evolution, flows, security, **phases** and patterns | You and all agents |
| `SK/references/html-principles.md` | The HTML principles reused in any architecture (reviewer's checklist) | Everyone |
| `SK/references/fragments.md` | Which map fragment each agent writes, its fields and how they are merged | Fragment agents |
| `SK/references/extensions.md` | Extra views, extensions (three.js, Svelte, D3) and own template | Whoever needs something the template does not provide |
| `SK/assets/example/` | A complete case in fragments (modernization of a distributor): imitate its **level of detail**, never its architecture, names or domain | Fragment agents |
| `SK/assets/example-changes/` | Minimal case where everything changes by phase (`cambios`): layers, components, links and boundaries | Base agent |
| `SK/assets/ext/vista3d.js` | Example extension with three.js | If the case asks for a spatial view |
| `MV/references/content-format.md` | Format of each block and field of the template | Fragment agents |
| `MV/references/mvp-rules.md`, `MV/references/course-map.md`, `MV/references/summaries/`, `MV/references/courses/INDEX.md` | Knowledge from the 28 courses (cite `[Course NN]`) | You and the agents, according to their area |
| `MV/references/cases/case-guide.md` | How to trim a written case | You, if there is a case |
| `SK/scripts/join_map.py` | Merges the fragments and validates ids, cells, routes, phases and models | Everyone |
| `MV/scripts/build_html.py`, `MV/scripts/verify_html.py` | Build the HTML and check that it renders without errors or overlapping texts | Everyone |
| `SK/scripts/check_html.mjs` | Walks the HTML like a person (layers, components, phases, flows, flips) and reports JS errors, pills without description and overflow on mobile | You and the reviewer |
| `HA/references/design.md` | Tokens, type scale, spacing, light/dark themes and print rules — the visual base the final HTML follows | You and the interface reviewer |
| `HA/references/patterns.md` | Which visual each question calls for, and the rules for diagrams, timelines and tables | You and the base agent |
| `HA/assets/starter.html` | The shell to start from: document frame, tokens, theme toggle, `data-ready` signal | You, when `MV` is missing or a single static file is asked for |
| `HA/scripts/check_artifact.mjs` | Headless-Chrome pass at 1600/390 px in light and dark: console errors, overflow, broken links and images | You and the reviewer |

**Without subagents** (if the tool is not available or the user asks for it): do the same steps in
order, on your own — brief variants in one file, `DESIGN.md`, the five fragments one after another and the
review with `check_html.mjs` and your own screenshots.

### If `mvp-videos` is missing

Do not stop and do not ask to install it. Build the document with `HA` and say in the final response that the
reduced engine was used. Do the same when the user asks for one static file with no build step:

1. Copy `HA/assets/starter.html` to `OUT` and keep its tokens, shell, print styles and `data-ready` signal.
2. Keep the architecture content from `references/method.md`: layers, components with stable ids, phases and the
   part × phase matrix, one model per store, flows, security per layer and agreements.
3. Draw the layer map as one inline SVG: rectangles on an 8 px grid, orthogonal edges, labels on the line, no
   crossing through nodes. It is static — phases become a table, not a timeline with stages.
4. Enforce `HA/references/design.md` and `HA/references/patterns.md` §5 and §6.
5. Run `node HA/scripts/check_artifact.mjs OUT --capture OUT/docs/shots` until it prints `0 issues`.
6. State what was lost: the fragment pipeline, the 28-course engine, `verify_html.py`, the stage animation, the
   boundary flips, the flow player and the two-reviewer pass.

## Phase 0 — Startup (≤ 2 min)

In a single message: `mkdir -p OUT/docs/architecture/{sections,map}`; read `SK/references/method.md` and
`SK/references/html-principles.md`; if the argument is a path, `python3 -I MV/scripts/read_case.py
"<ruta>" > OUT/CASE.md`; if it is text, save it to `OUT/CASE.md`. If there is no problem, ask once with
AskUserQuestion.

## Phase 1 — Architecture variants with subagents (≤ 6 min)

Launch **`N_VAR` subagents at once** (one message, in the background), each with a different style
from the catalog in `method.md` §2 that can truly solve the case (not three versions of the same one). Brief:

> Read `<OUT>/CASE.md`, `<SK>/references/method.md` and `<MV>/references/mvp-rules.md`. Propose an
> architecture in the **<style>** style for this case in `<OUT>/variantes/<k>-<style>.md`: problems it
> solves and how; layers and components (id, type, why); data stores with owner and normal form;
> phases Start → F1…Fn → End with the goal of each one and the part × phase matrix (`method.md` §7); risks;
> which quality attribute wins and which it sacrifices. Cite `[Course NN]`. Be concrete and brief (≤ 2 pages).
> Do not write JSON or HTML. You have 5 minutes.

When they return, compare the variants in a table with the case's quality attributes and choose one (or a
combination). If two are very close and the choice changes the result a lot, ask the user
with AskUserQuestion showing the table; if not, decide and continue. The discarded ones go to "Estrategias"
with one line on why not.

## Phase 2 — `OUT/DESIGN.md`, the single source of truth (you, ≤ 5 min)

1. Numbered problems (3–6) and constraints of the case.
2. Decision: chosen style, why, and why not the discarded variants.
3. **Id table:** layers (`titulo`, `col`, `fila`) and components (`id`, `tipo`, `titulo`, layer, `col`,
   `fila`), with no two components in the same cell in the same phase; links (`de → a`, label).
   Grid made to measure (columns and rows the design needs; fractional rows to separate).
4. **Phases** (`Start`, `F1`…, `End`): goal of each one and the complete part × phase matrix (components,
   layers **and boundaries**), with what changes in each cell that is not "same": appears, is retired, changes
   name, type, layer, technology, controls, operation or scope. The starting point can be very
   different from the end: what changes structurally goes in `cambios` per phase (`fragments.md`). Problems:
   in which phase they open, advance and are resolved.
5. Data: stores, owner of each datum, global model and per store, normal form and **how they change by
   phase** (`modelo_fases`) with the migration pattern used (`method.md` §4).
6. Flows (use cases per actor), security per layer, **physical network of each layer** (on-site or
   cloud equipment, links, network flows, VLSM and ACL, with marked assumptions), patterns with real roles,
   agreements with parties, goals and status per phase.

The visual layer is not designed here: it comes from `HA/references/design.md` (tokens, two surfaces, one
accent, type scale) and `HA/references/patterns.md` (§5 diagrams, §6 timelines). Do not invent a second palette
per section. If the case asks for a visual the HA references do not cover, extend them in the fragment, not in
the tokens.

## Phase 3 — Fragments in parallel (≤ 8 min)

Launch **at once** five subagents (one message, in the background); each writes only its fragment of
`OUT/docs/architecture/map/` according to `SK/references/fragments.md`:

| Agent | Writes |
|---|---|
| Base | `map/00-base.json` (layers, components, links, boundaries —always **Frontend** and **Backend**, with their `nodos` or `zonas`—, evolution with stages, `fases` per part) and the text sections `sections/-10-case.json`, `-5-problems.json`, `-3-strategies.json`, `00-value.json`; also `content.json` with `{titulo, marca, estado: "design", perfil: "arquitectura", secciones: [], trazabilidad: [rows of the courses used]}` (`perfil` turns off the warnings specific to an MVP: mandatory physical network and the 28 courses) |
| Data | `map/10-data.json` |
| Flows | `map/20-flows.json` |
| Security and network | `map/30-security-network.json` |
| Patterns and agreements | `map/40-patterns-agreements.json` (and extensions or `vistas` if the design asks for them, see `extensions.md`) |

Common brief:

> Read `<OUT>/DESIGN.md` (source of truth: use **only** its ids), `<SK>/references/fragments.md`,
> `<SK>/references/html-principles.md` and `<MV>/references/content-format.md`; look at the equivalent
> fragment of the example in `<SK>/assets/example/map/` for the level of detail (do not copy its domain or
> its architecture). Write only your file. Cite `[Course NN]` where it decides something. No figure that the case
> does not give. When finished, validate with `python3 -I <SK>/scripts/join_map.py <OUT>/docs/architecture` (fix what is
> yours; report others' issues) and with `python3 -I <MV>/scripts/build_html.py <OUT>/docs/architecture
> /tmp/test-<agent>.html`. You have 7 minutes. Finish with what you wrote and what was left pending.

## Phase 4 — Merge, build and review with subagents (≤ 8 min)

1. `python3 -I SK/scripts/join_map.py OUT/docs/architecture` until 0 errors (warnings are read and
   fixed if they matter). Chain the steps with `&&`: if one fails, do not review an old HTML.
2. `python3 -I MV/scripts/build_html.py OUT/docs/architecture OUT/docs/architecture.html`, then
   `python3 -I MV/scripts/verify_html.py OUT/docs/architecture.html` (0 and 0) and
   `node SK/scripts/check_html.mjs OUT/docs/architecture.html --capture OUT/docs/screenshots`
   (no problems). Finish with `node HA/scripts/check_artifact.mjs OUT/docs/architecture.html --capture
   OUT/docs/shots` (0 issues): it covers what `check_html.mjs` cannot see — horizontal overflow, a missing
   viewport meta, broken links and buttons without an accessible name, in both themes.
3. Launch **two reviewers at once** with fresh eyes (do not give them your conclusions, only paths):
   - **Interface:** open the HTML in headless Chrome (CDP, like `check_html.mjs`), on desktop
     (1600 px) and mobile (390 px), light and dark theme; open layers, components, boundaries, phases, flows and
     flips; look at the screenshots and report visual problems with evidence (screenshot and what looks wrong):
     cut or overlapping texts, misplaced arrows, labels that cover things, contrast, empty or
     crowded spaces, pills without a card, things that do not respond.
   - **Content:** compare the HTML (and `DESIGN.md`) with `html-principles.md` and `method.md`: invented
     figures, incoherent phases (something used before it is born, violated dependencies, two owners of
     a datum at the end), stores without their own model, agreements with "cumple la meta", patterns without their roles,
     biases of an architecture that the case does not ask for.
   Each reviewer delivers a prioritized list with evidence. You fix (or launch fixes in parallel
   per fragment) and repeat step 2.

## Phase 5 — Deliver

- With the Artifact tool: `python3 -I MV/scripts/build_html.py OUT/docs/architecture
  OUT/docs/architecture.artifact.html --artifact`, publish it and give the link. If not, `open
  OUT/docs/architecture.html` and give the absolute path.
- With `--repo`: `COMMIT_MSG="Architecture in HTML" bash MV/scripts/publish_repo.sh OUT REPO "<title>"`
  (repository **private**).
- Respond with: the chosen architecture and why (and the discarded ones), the phases in one line each,
  the HTML link, what the subagents reviewed and how it turned out, and any change to the template or
  extension created.

## If something does not fit the template

Nothing is fixed: layers, components, boundaries, phases, sections and views come from the design. If the case asks for
a view that does not exist, use `vistas`, an extension (three.js, compiled Svelte, D3) or your own copy of
the template, according to `SK/references/extensions.md`. What serves all cases is proposed for the
shared engine in the final response.
