# Patterns

## 1. The question picks the visual

| The reader's question | Use | Not |
|---|---|---|
| How do categories compare? | Horizontal bars, sorted by value | A pie with nine slices |
| What changed over time? | Line, two to four series | Stacked area with six |
| How is it distributed? | Dot strip or histogram | A bar of averages only |
| What is the composition? | Stacked bar, 100% if the total matters less than the share | A donut |
| Are two things related? | Scatter with labeled outliers | Dual-axis line |
| What is the sequence? | Numbered steps or a timeline | A flowchart for three steps |
| What is the hierarchy? | Indented tree with counts | Org-chart boxes for forty nodes |
| I need the exact value | A table | A chart nobody can read precisely |

If the answer is one number, the visual is that number at 40 px. Not a chart.

## 2. Charts, in SVG

- Bars start at zero. Always. A truncated bar is a lie with good typography.
- One value axis, one unit, one scale. Two axes are two charts glued together.
- Ticks: four or five, round numbers, no minor gridlines.
- Grid lines lighter than the data (`--line` at 60% opacity); no 3D, no bevels, no gradient fills standing in for magnitude.
- Direct-label the endpoint or the bar you are arguing about; do not make the reader match colors to a legend.
- A legend is a failure of labeling. Put the name next to the line.
- Every chart has one sentence above it stating the takeaway. The chart proves it; the sentence says it.
- Color-blind-safe pair: `--accent` plus `--muted`. A third series is a warning sign.
- Missing data is a gap with a note, never a zero.

## 3. Tables

- Numeric columns right-aligned with `font-variant-numeric: tabular-nums`; text left.
- Units in the header (`Cost (USD)`), not in each cell.
- Hairline row separators; zebra only when rows are wide enough to lose the eye.
- Sticky header only above twelve rows; otherwise it floats over content on mobile.
- `<caption>` says what a row is. Screen readers announce it before the columns.
- Sort by what matters to the reader, not by insertion order. Say so if the order is not obvious.
- A table wider than the phone scrolls inside a wrapper with `overflow-x: auto`; the page itself never scrolls sideways.

## 4. Mockups

- Real copy, never lorem ipsum. The words are the design problem.
- One primary action per screen, visually dominant; everything else is secondary.
- Device frame optional and thin. A heavy frame sells the frame, not the screen.
- Annotate with numbered pins that map to a list below; do not draw arrows by hand.
- Show the empty state and the error state if the screen is about state.

## 5. Diagrams

- Orthogonal edges, 8 px grid, arrowheads small and consistent.
- Labels sit on the line or beside the node, never floating in the middle of a crossing.
- One direction: left to right, or top to bottom. Never both in the same diagram.
- Node count above twelve means the diagram is a list wearing a costume. Split it or use a table.

## 6. Timelines and steps

- Three to six steps. More means it is a schedule, and a schedule is a table.
- Each step: date, name, one consequence. Not a paragraph.
- The current step is marked by weight and a dot, not by color alone.
- Vertical below 900 px; horizontal above, with labels alternating sides if they collide.

## 7. Code and formulas

- Mono at 13 px, line height 20, no syntax-highlighting library — two tones (comment muted) are enough.
- Horizontal scroll inside `pre`; never wrap code, never shrink it to fit.
- A formula gets its variables defined immediately below, in the same order they appear.
- Copy buttons are optional and need a visible label change on success ("Copied"), not just an icon swap.

## 8. Empty and error states

An artifact about a decision will be read in a bad state — no data, a filter with no matches, a source that did not answer. Design those two states on purpose: one sentence of what happened, one of what to do. Never a blank card.
