# UI kit for MVPs (React + CSS, no dependencies)

It is reusable in any industry: the components are generic (indicator, meters, time series,
table, feed, states) and each case's identity is defined only in `tokens.css`.

## Install in a Vite + React frontend

```bash
cp -R <SK>/assets/frontend-kit/ui frontend/src/ui
```
```tsx
// main.tsx
import './ui/tokens.css';
import './ui/kit.css';
```
Change the "Identity" block in `tokens.css` and **load** its fonts (`<link>` to Google Fonts in
`index.html` or `@fontsource`): otherwise everything falls back to the system font and `screenshots.mjs` flags it.

## Components

| Component | What it is for | Key props |
|---|---|---|
| **`SidebarShell`** (default) | Dark sidebar with a grouped menu, icons and counters; top bar with the context (region, site…), "Live", language, user and sign out; simulator link at the bottom; drawer with "Menu" on mobile | `groups=[{title, items:[{label, href, icon, count, active}]}]`, `context`, `right`, `user`, `onLogout`, `simulator={href}`, `LinkComponent={NavLink} hrefProp="to"`; colors `--k-sidebar*` in tokens.css |
| `Icon` | Stroke icons for the menu: dashboard, live, alert, chain, chart, globe, list, document, users, settings, calendar, map, money, box, cart, truck, factory, health, cold, leaf, energy, shield, simulator | `name` |
| `ReadingCard` + `Readings` | Live monitor: one card per device with what it measures, value and unit, state in a pill, threshold, safe range drawn and source ("sensor-1, 4 s ago") | `state={tone, text}`, `context`, `range={min, max, safe:[a, b]}`, `source`, `when`, `isNew`, `simulated` |
| `PrioritySummary` | Pending items by priority (P1–P4) and the oldest one | `counts={P1: 2…}`, `oldest` |
| `DemoLogin` | Split login (art with the promise + form) with the demo users one click away and the password visible | `users=[{user, role}]`, `password="123456"`, `onSubmit` |
| `Shell` | Simple top bar (only for apps with ≤ 4 screens) | `nav=[{label, href, active, count}]`, `context={<select/>}`, `LinkComponent={Link} hrefProp="to"` for react-router |
| `PageHeader` | Title, description, "Live" and "updated … ago" | `connection`, `updatedAt`, `actions` |
| `Panel` | Container with title, description and footer | `extra` (pill or button on the right), `footer` (explanation of metrics) |
| `Kpi` | Number with unit, context, goal, state and trend | `tone: ok/warning/critical`, `statusText`, `trend=[…]`, `href` |
| `Meters` | Used capacity with the absolute value ("x of y") and threshold | `items=[{label, value, total, detail}]`, `unit`, `mark=0.85` |
| `SeriesChart` | Actual vs forecast time series, with band, threshold, "now" and tooltip | `series`, `band`, `yAxis={title, unit}`, `xAxis`, `threshold`, `now`, `summary` (accessible text) |
| `Factors` | Why a score came out that way (explainable model) | `items=[{variable, contribution}]` with `contribution` in **percentage points** (never log-odds), `labels={variable: 'human name'}` mandatory, `higherIsBad` |
| `Table` | Sortable table with a state stripe and clickable rows | `columns=[{key, title, render, right}]`, `tone=(f)=>…`, `onRow` |
| `Feed` | Live events with relative time, highlight and actions | `items=[{id, tone, label, title, detail, when, isNew}]`, `actions` |
| `DueIn` | SLA or deadline countdown | `date` |
| `Pill`, `Notice`, `ConnectionStatus` | State in words and color | `tone` |
| `Empty`, `ErrorBox`, `Skeleton`, `WithStates` | The 4 states of a view | `WithStates r={useResource(...)} empty={…}>{data => …}` |

## Hooks and formats

- `useResource(load, deps, isEmpty?)` → `{state, data, error, updatedAt, reload}`.
- `useSSE(url, {event: fn})` → connection state, with automatic reconnection.
- `useClock(ms)` re-renders to update relative times.
- `useAppContext()` → `[value, set]`: the global context (site, store, plant; `null` = all), a single
  source for the `Shell` selector and the screens. A view that needs a specific value uses
  `useRequiredContext(fallback)`, which also moves the selector: header and title never contradict each other.
- `num`, `pct`, `pctOf(a, b)` ("3 of 4 · 75 %", or "no cases" if b is 0), `money`, `duration`,
  `dateOnly('YYYY-MM-DD')` (dates without time: birth, due date; never `new Date('YYYY-MM-DD')`,
  which west of Greenwich shows the previous day), `relative`, `time(x, seconds?)`, `plural`, `join` and `niceTicks`
  (all with a locale configurable through `setLocale`).
- `Kpi` and `Meters` accept `unit={['bed', 'beds']}` and choose the plural according to the number.

## Grid

`<div className="k-grid">` with children `k-c3`, `k-c4`, `k-c5`, `k-c6`, `k-c7` or `k-c8`
(12 columns). On mobile everything becomes one column, and `k-c3` becomes 2 columns on tablets.
Cards in a row match their height; in a row with panels of variable length (entity detail:
history, consent, appointments) use `k-grid k-top` so there are no gaps.

## Example

`example/OperationsPanel.tsx` is a complete panel (hospital case) that uses all the
components. For another industry the data and the words change, not the anatomy. It compiles in
strict TypeScript and was reviewed at 1440 px and 390 px, in light and dark themes.
