# Design system

The artifact should look like a document someone designed, not like a framework demo. That means one accent color, one type scale, generous vertical rhythm, and restraint everywhere else.

## 1. Tokens

```css
:root {
  --bg: #fbfbfa; --surface: #ffffff; --ink: #16181d; --muted: #5b6270;
  --line: #e4e6ea; --accent: #2f6feb; --accent-ink: #ffffff;
  --ok: #15803d; --warn: #b45309; --bad: #b91c1c;
  --r: 10px;
  --s1: 4px; --s2: 8px; --s3: 16px; --s4: 24px; --s5: 40px; --s6: 64px;
  --measure: 68ch;
}
[data-theme="dark"] {
  --bg: #0f1115; --surface: #161920; --ink: #e8eaee; --muted: #9aa3b2;
  --line: #262b36; --accent: #6ea8ff; --accent-ink: #0b0d11;
  --ok: #4ade80; --warn: #fbbf24; --bad: #f87171;
}
```

Rules:

- **One accent.** Semantic colors (`ok`, `warn`, `bad`) only for state, never for decoration.
- **Two surfaces.** Page background and card background. A third shade is a mistake.
- Dark mode is not an inversion: reduce saturation, lift the accent, keep text at `--ink`, never pure white on pure black.

## 2. Type

System stack, no webfont:

```css
font-family: ui-sans-serif, -apple-system, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
font-family: ui-monospace, SFMono-Regular, Menlo, Consolas, monospace; /* code, numbers in tables */
```

| Role | Size / line height | Weight | Notes |
|---|---|---|---|
| Page title | 40 / 46 (32 / 38 mobile) | 600 | Max 90 characters |
| Section title | 24 / 30 | 600 | Sentence case |
| Body | 17 / 27 | 400 | Max `--measure` |
| Small / metadata | 14 / 21 | 400 | `--muted` |
| KPI value | 40 / 44 | 600 | `font-variant-numeric: tabular-nums` |
| Code | 13 / 20 | 400 | Mono |

The title says what the artifact found, not what it is. *"Cuatro de cada diez aplicantes no llegan a marzo"* beats *"Informe de aplicaciones"*.

## 3. Layout

- Shell: `max-width: 1080px`, margin inline auto, padding `--s3` on mobile and `--s5` on desktop.
- Rhythm: sections separated by `--s6`; blocks inside a section by `--s4`. Uneven spacing reads as an accident.
- Two columns only above 900 px, and only when the two columns are read together. A sidebar that repeats the body is furniture.
- Cards: `background: var(--surface)`, `border: 1px solid var(--line)`, `border-radius: var(--r)`, `padding: var(--s4)`. No shadow by default; if used, one soft shadow, never two.
- Full-bleed sections are allowed for a single hero chart; everything else stays in the shell.

## 4. Components

The starter file ships all of these; keep their class names so later edits stay predictable.

| Component | Contract |
|---|---|
| Header | Kicker (what this is), title (the finding), lede (one sentence), meta line (date · sources) |
| KPI row | 2–4 values, each with label and unit; the comparison lives in the label, not in a subscript |
| Chart card | Section title, one-line takeaway, the SVG, optional `details` with the data table |
| Table | Caption, header with units, right-aligned numbers, hairline rules |
| Callout | Three tones: neutral (context), warn (risk), ok (what to do). One per screen maximum |
| Timeline | Vertical on mobile, horizontal above 900 px; 3–6 steps, no more |
| Footer | Date, sources, assumptions, how to read |

## 5. Theme

`<html data-theme="light|dark">`; with no attribute, follow `prefers-color-scheme`. The toggle has three states — auto, light, dark — and must work with `localStorage` unavailable (sandboxed iframes throw):

```js
try { localStorage.setItem("theme", value); } catch {}
```

## 6. Print

`@media print`: white background, hide the toggle and any interactive control, `break-inside: avoid` on cards, and print the URL of external links after the text. Artifacts get printed to PDF more often than they get deployed.

## 7. Accessibility

- Contrast ≥ 4.5:1 for body, 3:1 for large text and UI borders.
- Visible focus ring: `outline: 2px solid var(--accent); outline-offset: 2px`.
- Icon-only buttons need `aria-label`.
- Tables need `<caption>`; charts need `<title>` and `<desc>`, plus the data table inside `<details>`.
- Color never carries meaning alone: pair it with a label or a shape.
- Respect `prefers-reduced-motion`: no transform or opacity loops.
