# MVP frontend: information design for any industry

Read this **together with** `frontend-design/SKILL.md`, the official Anthropic skill included
here. That skill sets the visual identity: palette, typography, tone and the plan, review and
critique process. This guide sets how an MVP screen is **understood and operated**, whether it
is for hospitals, supermarkets, factories, banks, transport, agriculture, buildings or any
other case.

The `assets/frontend-kit/` kit already solves most of the rules: use it instead of drawing
components from scratch.

## 1. The 5-second test

Every screen answers, without clicking or reading code:

1. **What needs my attention now?** At the top go the overdue, critical and growing items.
2. **Are we doing well or badly?** Every number carries a target and a status (good, warning or
   critical) in words and in color.
3. **What do I do?** Actions go next to the data (Acknowledge, Assign, Restock, View detail).

## 2. Non-negotiable rules

| Typical problem | Rule | In the kit |
|---|---|---|
| A number on its own («1», «0.18») | Every number carries a unit, context in words, a target and a status. No untranslated jargon: «ρ 0.18» is written «Saturation 18%: 2,9 arrivals/h for 4 doctors». | `Kpi` (`context`, `goal`, `tone`, `statusText`) |
| Percentages without a base («18%») | Show the **absolute** and the percentage: «4 of 22 beds · 18%». | `Meters` |
| Charts without axes | Y axis with title and unit, X axis with unit or real hours, legend, "now" line, threshold or target and tooltip. Actual versus forecast, with an uncertainty band. | `SeriesChart` |
| Raw technical metrics (MAPE, p95, F1) | Translate them into a decision: «average error 36%, use it as guidance». The factors of an explainable model carry a human name from a dictionary («similar surnames», not `jw_apellidos`, «Jw surnames» or «intercept»; never a `replace('_', ' ')`), their contribution in percentage points of probability (not log-odds), and contributions of 0 are hidden. | `Panel` `footer` + `Pill`, `Factors` (`labels`) |
| Contradictory context («Madrid» at the top, «All» in the filter) | A single source of truth for context (site, store, plant, account), visible in the header and in the page title. A view that does not support «all» fixes the selector to the effective site. | `useAppContext()`, `useRequiredContext(fallback)` |
| Empty or half-loaded screen | All 4 states, always: skeleton while loading, an empty state that invites action, an error that says what happened and how to continue, and data. | `useResource` + `WithStates` |
| Invisible real time | Connection indicator («Live» or «Offline, retrying…»), «Updated X ago» and highlighting of the new event. | `useSSE`, `ConnectionStatus`, `Feed` |
| Lists you cannot act on | Tables sorted by urgency, with a status stripe per row, a clickable row and the SLA as a countdown. | `Table`, `DueIn` |
| Simulated data that looks real | A «Simulated data» notice and a label on every simulated component. | `Notice tone="simulated"`, `Pill tone="simulated"` |
| Dead space or uneven cards | 12-column grid with widths by importance (3/4/5/7/8); every row fills its width and the cards in a row have the same height. | `k-grid`, `k-c*` |
| Raw dates, currencies and numbers | Local formats: «3 min ago», «1 h 12 min», `Q 1 250`, `96,4 %`, tabular figures. Dates without a time (birth, expiry) only with `dateOnly()`: `new Date('AAAA-MM-DD')` shows the previous day west of Greenwich. A percentage over 0 cases says «no cases» (`pctOf`). Plurals with `plural()` or `unit={['bed', 'beds']}`. | `format.ts` |

## 3. App structure (default style)

Every app uses **`SidebarShell`**:
- **Sidebar**, dark with the accent tint, with:
  - the brand (name and an icon specific to the industry);
  - the menu in groups (e.g. «Operation» and «Control»), with an `Icon` per screen and counters of pending items;
  - at the bottom, the «Simulator (demo)» link.
- **Top bar** with:
  - the global context selectors (region, country, site, store or plant), which filter every screen;
  - on the right, «Live», the language if applicable, the user with their role and «Sign out».
- **Login** with `DemoLogin`: the product promise on the left; on the right, the form and the demo users one click away (password `123456`).
- **Live monitor**: `ReadingCard` grouped by site or store, next to «Alerts and incidents» (`Feed`) and «Pending incidents» (`PrioritySummary`).
- **Sidebar colors**: changed in `tokens.css` (`--k-sidebar`, `--k-sidebar-2`, `--k-sidebar-text`, `--k-sidebar-active`), according to the identity of the case.

`Shell` (top bar) is only used in an app with 4 screens or fewer.

## 4. Screen archetypes (they work for any industry)

| Archetype | Purpose | Anatomy (top to bottom) |
|---|---|---|
| **Operational dashboard** | Overall status of the site, store, plant or account | Header with context, connection and «updated» → notice if there is simulated data → 4 `Kpi` with status → capacity (`Meters`) next to the trend (`SeriesChart`) → live `Feed` next to the pending `Table` |
| **Live monitor** | See events instantly and act | Prominent connection → filters (site, severity) → large `Feed` with actions → side summary of counts. Every reading says what it measures, with unit, threshold and status. The simulator panel (`/sim/`) is linked in another tab, never in an iframe |
| **Work queue** | Triage, orders, tickets, credit requests | `Table` sorted by priority or due date → detail panel with the explanation (why it is at the top) and actions. The default filter is **«Pending» = everything unresolved** (open + in progress): taking a ticket never makes it disappear from the initial view; the status is shown in a column and the counters (nav, KPI) count the same |
| **Entity detail** | Patient, product, machine, customer, vehicle | Header with identity and status → key data → history (`SeriesChart`) → events → actions. Variable-length panels go in a column or in `k-grid k-top` (no gaps) |
| **Form or flow** | Register, schedule, approve | A single goal per screen, grouped fields, inline validation, a button that says exactly what it does and confirmation with the same verb |
| **Executive** | Management: compare sites or regions | KPIs by region in a `Table` with status stripes → compared trend → the 3 worst cases with a link |

## 5. Frontend agent process (within the 30 min)

1. **Design plan (2 min).** Write in `frontend/src/ui/tokens.css` the «Identity» block for this case: fonts, accent and tint of the neutrals. Use §6 as a starting point and follow `frontend-design/SKILL.md`: something specific to the industry, not the generic look. **Load** the fonts (`<link>` to Google Fonts in `index.html` or `@fontsource`; `screenshots.mjs` warns if they fall back to the system font) and add at least one visual element of the industry (iconography, graphic or motif), not just the accent.
2. **Copy the kit:** `cp -R <SK>/assets/frontend-kit/ui frontend/src/ui` and import `tokens.css` and `kit.css` in `main.tsx`. If the frontend is not React, use only `tokens.css` and `kit.css` with the same classes.
3. **Build each screen with the structure from §3 and an archetype from §4.** Write the texts from the user's side («Acknowledge alert», not «PATCH incident»). Look at the full example in `assets/frontend-kit/example/OperationsPanel.tsx`.
4. **Connect the real data:** `useResource(() => api.get(...))` for each panel and `useSSE('/api/stream', {...})` for real time.
5. **Visual review (mandatory, 2–3 min):** with the app running, at rest and again after `make demo` (the screens of the main thread with data),
   ```bash
   node <SK>/scripts/screenshots.mjs http://localhost:PORT <OUT>/docs/screenshots --routes "/,/vivo,/incidentes"
   ```
   If the app has a login, add `--storage '{"<token key>":"<token>"}'` (get the token by calling the login endpoint with `curl`) to capture the screens with a session started; never add a session shortcut to the code (e.g. a token in the URL). Fix everything it flags: overflow, cut-off text, clipped navigation, raw values (`null`, `NaN`, long decimals, `snake_case`, `[2, 8]`), overlapping chart texts, font not loaded, iframes, panel without a chart and console errors. Then **look at the screenshots**, on desktop and mobile and in light and dark theme, against the list in §6. Anything you see wrong is fixed or reported; it does not remain as a «minor detail».

## 6. Starting points by industry (adapt them; they are not templates)

| Industry | Tone | Suggested accent | Typography | Detail specific to the industry |
|---|---|---|---|---|
| Health | calm, clinical, high contrast in alerts | petroleum blue `#1f6f8b` | IBM Plex Sans / Plex Mono | vital signs with clinical units (bpm, %, mmHg) |
| Retail / supermarkets | agile, commercial | leaf green `#2f7d3a` or market orange `#c2561a` | Work Sans / DM Mono | SKU, units, stockouts, local currency |
| Industry / manufacturing | robust, shop-floor | safety yellow `#c99a06` on graphite | Barlow / JetBrains Mono | OEE, parts/min, machine states |
| Banking / fintech | sober, trustworthy | ink blue `#1d3f8f` | Source Sans 3 / IBM Plex Mono | amounts with currency, risk, anti-fraud |
| Logistics / transport | operational, map-like | route blue `#1a5fb4` | Archivo / Roboto Mono | ETA, km, routes and vehicle states |
| Agriculture | natural, field | olive green `#5b7a1e` | Figtree / Space Mono | soil moisture, radiation, irrigation |
| Buildings / energy | technical, clean | cyan `#0e7c86` | Manrope / IBM Plex Mono | kW, °C per floor, access |
| IT / cloud / platforms | precise, operations | indigo `#4338ca` on graphite | Inter / JetBrains Mono | state of deployments and migrations, monthly cost, p95 latency, dependency map |
| Education / government | accessible, clear | institutional blue `#2a4d9b` | Atkinson Hyperlegible | plain language and maximum legibility |

Semantic color (good, warning, critical, simulated) is **the same in every industry**:
it is not used as an accent or as decoration.

## 7. Screenshot review checklist

- [ ] At 5 seconds you can see what needs attention and what to do.
- [ ] No number goes without a unit, context and target; no acronym without being spelled out. Acronyms
      that are ambiguous in the domain (VPN, TCO, RPO) are written out in full («net present value»).
- [ ] Bars show the absolute («x of y»).
- [ ] The operational dashboard and the entity detail have at least one `SeriesChart` with
      real data; the charts have axes with units, a legend, «now» and a threshold, and are
      neither empty nor flat.
- [ ] The context (site, store or account) is consistent in the header, the title and the
      filters.
- [ ] The loading, empty and error states are designed (trigger one by turning off the API).
- [ ] The «Live» indicator works and the new event is highlighted.
- [ ] With data arriving live, the page does not «jump up»: the scroll stays where the
      user left it (`html { overflow-anchor: none }` from the kit; no `scrollIntoView` or
      `focus()` on update). `screenshots.mjs` scrolls to the bottom and measures it.
- [ ] What is simulated is marked.
- [ ] On mobile (390 px) there is no horizontal overflow; navigation is usable and tables
      scroll inside their box.
- [ ] The light and dark themes read well, and keyboard focus is visible.
- [ ] The cards in the same row have the same height and there are no large gaps or empty
      columns (variable-length panels: `k-top`).
- [ ] The same date looks the same in the list and in the detail.
- [ ] The text uses clear verbs and errors say what happened and how to continue.
- [ ] `null`, `undefined`, `NaN` or `[object Object]` are never shown (use `join()` and `num()`;
      `screenshots.mjs` detects it).
- [ ] Correct plurals (`plural(n, …)`), decimals with a comma and rounded figures (`num`,
      `pct`); no «8.0799 °C».
- [ ] Messages that come from systems or simulators are shown in human language.
- [ ] The demo does not show test data (sites, users or records created by the tests).
