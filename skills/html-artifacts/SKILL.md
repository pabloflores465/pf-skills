---
name: html-artifacts
description: "Build a single self-contained HTML artifact —report, dashboard, chart, diagram, mockup or explainer— with inline CSS, SVG and JS, no build step or CDN, light and dark themes, and a headless-Chrome check before delivery. Use when the user asks for an HTML artifact, a visual one-pager, or something to open in the browser."
argument-hint: "[what the artifact shows] [--out path.html] [--theme light|dark|both]"
---

# HTML artifacts

One file. Double-click opens it. No network. It looks deliberate at 390 px and at 1600 px.

## The six rules that decide everything

| Rule | Because |
|---|---|
| One file, zero requests | `file://` works, sandboxes render it, no CDN dies in six months |
| Inline CSS, SVG and JS | No build step, no dependency tree, no version drift |
| System font stack | No webfont request, no flash of unstyled text, no license |
| Content first | Every section answers a question the reader already has |
| Every number carries a source or the word *estimate* | An artifact that lies is worse than no artifact |
| Verified, not assumed | Headless Chrome, two widths, two themes, zero console errors |

## Paths

- `SK` = the directory of this `SKILL.md`.
- `OUT` = `--out` or `./artifact.html`, absolute.
- `SHOTS` = `OUT` directory `/shots`.

## Phase 0 — Brief (one message, ≤ 2 min)

Write three lines before any markup:

1. The question the artifact answers.
2. Who reads it and on what screen.
3. The data and where it comes from.

Ask at most three questions, and only when the answer changes the artifact. Otherwise decide, and put the assumption in the footer. Do not start with an empty "what would you like?".

## Phase 1 — Outline (≤ 3 min)

Six to ten sections, one sentence each, in reading order. For each, finish the sentence *"after this, the reader knows ___"*. A section with no conclusion gets cut, not decorated.

The first screen must answer the main question: a claim, a number or a chart. Not a title and a paragraph about the document.

## Phase 2 — Build (the bulk)

1. `cp SK/assets/starter.html OUT` and work from it. It already has the tokens, the theme toggle, a chart, a table and print styles.
2. Replace the `:root` tokens with the palette in `references/design.md` §1. Do not invent a color per section.
3. Choose the visual per section with the table in `references/patterns.md` §1 — the question decides the chart, not taste.
4. Put the data in a single `const DATA = {...}` at the top of the script and render the DOM from it. No numbers buried in markup: that is how a stale figure survives a rewrite.
5. Charts are inline SVG generated from `DATA` (§2 of the patterns file). Bars start at zero, the axis is labeled, the last point is direct-labeled, and there is no 3D or gradient standing in for a value.
6. Interactions: reachable by keyboard, `:focus-visible` visible, `prefers-reduced-motion` respected, nothing important behind hover.
7. Footer: date, sources, assumptions, and one line on how to read the thing.

## Phase 3 — Verify (≤ 5 min)

```sh
node SK/scripts/check_artifact.mjs OUT --capture SHOTS
```

It opens the file in headless Chrome at 1600 and 390 px, in light and dark, and reports console errors, horizontal overflow, broken images, empty links and unlabeled buttons. It must print `0 issues`. The checker waits for `document.body.dataset.ready = "1"`; keep that line at the end of the script, after the first render.

Then open the four screenshots and look at them. The script sees geometry; only you see that the chart reads as decoration or that a paragraph is a wall of gray. Fix, rerun, and repeat until both agree.

Never deliver on the first pass.

## Phase 4 — Deliver

Give the absolute path, one line on what it answers, what the check found, and the assumptions. Do not paste the HTML into the chat.

## Content rules

- A figure without a source says *estimate* and how it was computed.
- No invented rows to fill a table. An empty state is content.
- Units live in the column header, not in every cell.
- Absolute dates (`2026-12-08`), never "last week".
- Body text under ~70 characters per line. Tables scroll inside their own box; the page never scrolls sideways.
- If the artifact compares options, the recommendation is stated once, at the top, and defended below.

## What not to do

| Anti-pattern | Why it fails |
|---|---|
| CDN chart libraries | Offline, sandbox and CSP break it |
| `height: 100vh` hero | Mobile browser chrome cuts the bottom |
| A carousel of conclusions | Nobody sees slide three |
| Decorative gradients under text | Contrast lottery |
| Fixed-position tooltips | Clip on mobile |
| Emoji as icons | Render differently per platform |
| Autoplay animation | Motion sickness, battery, no information |

## Boundaries

- A diff artifact → `better-diffs`.
- An architecture map with layers, phases and flows → `architecture-html`.
- Those two fall back to this skill when their own HTML engine is unavailable; their requirements still apply on top of the starter.
- Anything that needs a server, auth or live data → not an artifact; build an app.
