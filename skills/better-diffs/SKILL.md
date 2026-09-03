---
name: better-diffs
description: "Create unified diffs and matching HTML artifacts only when the user explicitly asks to create, show, generate, or view changes in diff format."
---

# Create diffs

Use this skill only for an explicit request to create, show, generate, or view a diff. Always produce the summary first, then the file explanations, then the code diff.

## Chat output

1. Start with a project-level summary in 2 to 4 short paragraphs. Explain the behavior change, the risk addressed, and what the project gains. Do not write one paragraph per file.
2. Explain every modified file before showing the code. Include `file_path:line_number` and exactly three concise points:
   - `removed`: the removed lines or symbol
   - `added`: the added lines or symbol
   - `why`: the concrete reason for the change
3. Finish with one unified diff code block using `--- a/...`, `+++ b/...`, and `@@` headers. Keep each file in its own hunk and make the result compatible with `git apply`.

Use direct English and active voice in explanations. Do not repeat the diff literally, add filler, or split the unified diff with explanations between its file sections.

## HTML artifact

Whenever generating a diff, also create an HTML artifact. Use the project's existing artifact convention; otherwise write it under `artifacts/`.

The artifact must:

- Include a text search that searches all displayed code.
- Begin with `<h1>Diff - {short_hash}</h1>` followed immediately by one paragraph containing the commit description, date, and author. Do not add a subtitle.
- Use this order: header, collapsible Summary, collapsible Index, then one collapsible section per file containing its explanation followed by its highlighted diff.
- Put 2 to 4 general summary paragraphs in the Summary section. Keep Summary and Index open by default.
- Make the Index a numbered list with links to every file section. Each entry must show the file path and stats such as `+X −Y` or `new file`.
- Add `Expand All` and `Collapse All` buttons above the file list.
- Use native `<details open>` and `<summary>`. Show `▸` and `▾` state indicators inside compact outlined controls with a consistent hit area. Give keyboard focus on each summary a visible accent outline.
- Keep each file's header, explanation, and diff visually grouped. Put the explanation immediately below the file header and before all code. Keep each hunk header directly against its red/green code, separate file groups, and use responsive styling with no external dependencies.
- Give the `removed`, `added`, and `why` explanation items a small vertical gap so they read as separate descriptions. Leave a clear gap between the explanation and the diff.
- Render consecutive diff lines without artificial blank rows. Preserve blank lines that exist in the patch exactly once. When each line is a block `<span>` inside `<pre>`, prevent formatting newlines between spans from creating extra rendered lines, for example with `white-space: normal` on the `<pre>` and `white-space: pre` on each line span.
- Use a dark background, monospace typography for diffs, sans-serif typography for explanations, muted secondary text, and accent styling for file paths. Target: h1 20px bold, h2 12px uppercase muted, file paths 13px semibold, diffs 12.5px monospace, explanations 13px sans-serif.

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
6. Inspect the rendered page and confirm that the commit heading, search field, open Summary and Index, and every changed-file section are present. Exercise the search once and confirm that it filters displayed code. Keep the verified page visible or mark it as the deliverable when the browser API supports that.

Do not claim that the artifact was opened unless the browser returned the rendered page and the checks passed. If every available browser provider returns an explicit unavailable or unsupported error, report that blocker, provide the artifact path, and give the exact local URL and server command. A local file link alone does not satisfy a request to show the HTML in the browser.

## Workflow

Identify the files and hunks with `git diff`, `git show`, or focused file inspection. Build the summary and file explanations before formatting the diff. Create the HTML artifact with each explanation above its code, then self-audit the summary and explanations for direct, project-specific language. Rewrite any generic or AI-sounding wording before responding.
