---
name: better-diffs
description: "Create unified diffs and matching HTML artifacts only when the user explicitly asks to create, show, generate, or view changes in diff format."
---

# Create diffs

Use this skill only for an explicit request to create, show, generate, or view a diff. Always produce the project summary first. For each file, present its Summary, code diff, and Detailed description in that order. Add a dependency graph to the HTML artifact so readers can see how changed files relate and jump directly to their diffs.

## Chat output

1. Start with a project-level summary in 2 to 4 short paragraphs. Explain the behavior change, the risk addressed, and what the project gains. Do not write one paragraph per file.
2. Introduce every modified file with `file_path:line_number` and a `Summary` containing exactly three concise points:
   - `removed`: the removed lines or symbol
   - `added`: the added lines or symbol
   - `why`: the concrete reason for the change
3. Show that file's unified diff immediately after its Summary. Use `--- a/...`, `+++ b/...`, and `@@` headers and keep the complete result compatible with `git apply`.
4. Put a `Detailed description` immediately below the diff for that file. Explain the resulting behavior, the implementation mechanism, and the affected interfaces, state, tests, or failure paths when they matter. Refer to concrete symbols and contracts instead of paraphrasing every changed line.

Write the Detailed description as focused technical prose. Prefer clear words, short sentences, and active voice. Define a specialized term if readers need it to understand the change. Do not repeat the Summary or diff, speculate beyond the patch, use promotional language, stack abstract nouns, or add filler. Clarity and readability take priority over complex vocabulary and length.

## HTML artifact

Whenever generating a diff, also create an HTML artifact. Use the project's existing artifact convention; otherwise write it under `artifacts/`.

The artifact must:

- Include a text search that searches all displayed code.
- Begin with `<h1>Diff - {short_hash}</h1>` followed immediately by one paragraph containing the commit description, date, and author. Do not add a subtitle.
- Use this order: header, collapsible Summary, collapsible Change-risk guide, collapsible Index, collapsible Dependency graph, then one collapsible section per file. Inside each file section, use this order: file header, `Summary`, highlighted diff, then `Detailed description`.
- Put 2 to 4 general summary paragraphs in the Summary section. Keep Summary and Index open by default.
- Assess the review and regression risk of every changed file. Score four factors from 0 to 3: code criticality and trust boundary, dependency reach, effect on business logic or state, and gaps in verification or rollback. Use the patch, inspected source, dependency graph, and available test evidence. Do not infer risk from file size or extension alone.
- Map the total to `Green` 0–2, `Yellow` 3–5, `Orange` 6–8, and `Red` 9–12. A change to authorization, payment, valuable state, persistence, schema, secrets, or another authoritative boundary is at least Orange; make it Red when its reach is broad or verification and rollback controls are inadequate. Explain overrides instead of silently changing the score.
- State that the rating measures change risk, not proof of a defect or vulnerability. Base the method on likelihood and technical/business impact, affected scope, and verification evidence. The Change-risk guide must show the four colors, score bands, factors, and any automatic minimums or overrides used.
- Show each file's risk as a colored dot plus its written level. Never encode the level by color alone. Include the indicator in the Index entry, dependency-graph node, and file title. Give it an accessible label and a tooltip or nearby concise reason containing the score and the factors that drove it.
- Use consistent colors with sufficient contrast on the dark artifact: green `#22c55e`, yellow `#eab308`, orange `#f97316`, and red `#ef4444`.
- Make the Index a numbered list with links to every file section. Each entry must show the file path and stats such as `+X −Y` or `new file`.
- Add one toggle above the file list. When every file is open, its action label must be `Collapse All`; otherwise its action label must be `Expand All`. Activating it must update every file section together, then update its visible label and accessible pressed state. Keep the control synchronized when a reader opens or closes an individual file.
- Build the Dependency graph from relationships demonstrated by the patch. Show relevant runtime, composition, styling, test, configuration, and evidence links. Do not invent dependencies from file proximity or naming alone.
- Derive one dependency order from the graph and use it everywhere instead of Git's edit order. Prefer upstream inputs and configuration first, then composition or orchestration, rendered or called implementations, tests, and evidence. When files are independent at the same level, keep their repository-path order stable.
- Number the Index and file sections from 1 through N using that dependency order. The Index order, visible file-section numbers, section IDs, and graph links must all refer to the same file numbers.
- Make every file node in the graph a link to that file's section in the artifact. If one visual node represents multiple files, give each file its own clickable area and accessible name. Use the same `#file-N` targets as the Index.
- Provide a compact stacked version of the graph for narrow screens. Its file nodes must remain separate links, preserve the page gutters, wrap long paths, and avoid horizontal page overflow.
- Give graph links visible hover and keyboard-focus states. SVG links need an accessible name and keyboard focus; do not rely on pointer-only transparent hit areas.
- Use native `<details open>` and `<summary>`. Show `▸` and `▾` state indicators inside compact outlined controls with a consistent hit area. Give keyboard focus on each summary a visible accent outline.
- Keep each file's header, Summary, diff, and Detailed description visually grouped. Put the Summary immediately below the file header. Keep each hunk header directly against its red/green code, separate file groups, and use responsive styling with no external dependencies.
- Turn every blue hunk header (`@@ ... @@`) into a compact disclosure control with a one- or two-sentence description of that hunk. Keep the description collapsed by default. Explain the behavior or contract changed by that hunk, not its line count or a generic restatement of the header. Preserve the original hunk header text and its position immediately before the affected lines.
- Give each hunk disclosure an accurate `aria-expanded` state, keyboard operation, visible focus, and a small `Description` affordance. Opening one hunk must not open the others or alter the file-level collapsible section.
- Give the `removed`, `added`, and `why` items a small vertical gap so they read as separate descriptions. Label the block `Summary` and leave a clear gap before the diff.
- Put `Detailed description` immediately after the diff with a clear visual boundary and comfortable padding. Use sans-serif body text and readable line length. Its technical content must follow the same clarity rules as the chat output.
- Preserve visible page and section gutters at every viewport width. Use responsive outer padding such as `clamp(1rem, 3vw, 1.5rem)` and at least `1rem` of inline padding inside Summary and Detailed description. Do not remove these gutters in narrow-screen media queries.
- Keep prose inside the viewport with `min-width: 0`, `max-width: 100%`, and `overflow-wrap: anywhere` where needed. Limit horizontal scrolling to the diff `<pre>`; a long code line must not make the page, file header, Summary, or Detailed description wider than the viewport.
- Render consecutive diff lines without artificial blank rows. Preserve blank lines that exist in the patch exactly once. When each line is a block `<span>` inside `<pre>`, prevent formatting newlines between spans from creating extra rendered lines, for example with `white-space: normal` on the `<pre>` and `white-space: pre` on each line span.
- Use a dark background, monospace typography for diffs, sans-serif typography for Summary and Detailed description, muted secondary text, and accent styling for file paths. Target: h1 20px bold, h2 12px uppercase muted, file paths 13px semibold, diffs 12.5px monospace, explanations 13px sans-serif.

## Browser check

Opening the artifact is part of completion, not an optional attempt.

1. Resolve the artifact's absolute path and its path relative to the directory being served.
2. Check whether port 8000 already serves that exact artifact. Do not treat a listening process as sufficient evidence. Request the artifact URL and confirm the response contains its expected `<h1>`.
3. If port 8000 is free, start `python3 -m http.server 8000 --directory <workdir>` in a persistent background session. If another directory or service owns port 8000, leave it untouched and start the server on the first free port from 8001 through 8010.
4. Inspect the tools exposed by the current host before choosing a browser. Prefer a browser embedded in the application where the user is working so the result appears beside the conversation:
   - In T3 Code, check the product preview status first, open or attach the preview when needed, navigate it to the verified URL, and inspect its snapshot.
   - In Codex or Cowork, use the host's artifact preview, collaborative browser, or in-app browser when one is exposed.
   - In another host, use its native preview or embedded browser when the available tools describe one.
   Tool availability is authoritative. Do not infer that an integration exists from the product name alone, and do not declare it unavailable without checking the host's browser or preview inventory.
5. If no host-integrated browser can open the page, use the browser named by the user, then an attached Chrome or Edge browser. Try the generic in-app browser only when it was not already attempted as the host-integrated option. Failure of one browser provider does not prove that browser access is unavailable.
6. Inspect the rendered page and confirm that the commit heading, search field, open project Summary and Index, Change-risk guide, Dependency graph, and every changed-file section are present. Confirm that every file has the same written risk level in the Index, graph, and file title, and that the guide includes all four levels even when the current diff does not use each one. Confirm that Index entries and file sections have the same 1-through-N dependency order and that each graph link lands on the matching numbered section. Confirm that every file shows its Summary above the diff and its Detailed description below the diff. Exercise the file-list toggle in both directions: it must collapse every file and change to `Expand All`, then expand every file and change to `Collapse All`; its accessible pressed state must match, including after one file is toggled independently. Confirm that all hunk descriptions start collapsed; open one by pointer and keyboard, verify its text and `aria-expanded` state, then close it without affecting another hunk. Exercise the search once and confirm that it filters displayed code. At a 320 px viewport, confirm that the stacked graph is visible, its links work, risk labels remain readable, hunk controls and descriptions stay within the diff area, the page has no horizontal overflow, prose wraps inside its section, and Summary plus Detailed description retain at least 16 px of inline space from their section borders. Keep the verified page visible or mark it as the deliverable when the browser API supports that.

Do not claim that the artifact was opened unless the browser returned the rendered page and the checks passed. If every available browser provider returns an explicit unavailable or unsupported error, report that blocker, provide the artifact path, and give the exact local URL and server command. A local file link alone does not satisfy a request to show the HTML in the browser.

## Workflow

Identify the files and hunks with `git diff`, `git show`, or focused file inspection. Build each file's Summary and Detailed description before formatting the diff. Derive the dependency graph from imports, selectors, configuration references, test targets, and evidence files visible in the patch or inspected source. Score each file only after the graph establishes its reach, and record a concrete reason for the rating. Create the HTML artifact with the Summary above the code and the Detailed description below it. Self-audit the prose, graph, and risk ratings for technical accuracy, direct project-specific language, and unnecessary complexity. Rewrite vague or inflated wording before responding.
