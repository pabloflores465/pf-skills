# Shared instructions (pf-skills)

This block is generated from `~/dev/pf-skills/AGENTS.shared.md` by
`sync_agents.py`. Edit that file and run `python3 sync_agents.py --apply`;
never edit inside the `begin/end generated content` markers, because the next
sync overwrites them.

## Skills are shared

- Every skill lives once in `~/dev/pf-skills/skills/<name>/` and is symlinked
  into every harness's skills directory. Nothing is copied, so one edit reaches
  all of them.
- Create a new skill in that repo, never inside a harness directory. Run
  `python3 link.py` afterwards and it is linked everywhere by default.
- A skill is opened only when a task matches its description; read its
  `SKILL.md` at that point, not before.
- Manifest: `~/dev/pf-skills/targets.json`, where `"skills": "*"` links every
  skill in the repo. Per-harness exceptions and private skills go in
  `targets.local.json`.

## Working style

- Explain with an HTML artifact instead of a wall of text whenever the client
  renders one (T3 Code does): charts, diagrams, flows, before/after comparisons.
- Make it interactive and animated when that helps: toggles, buttons, staged
  transitions, live state. The reader should be able to poke the thing.
- Keep artifacts self-contained and themed with the client's CSS variables, and
  check light and dark before showing one.
- If there is no artifact surface in the current client, ordinary prose is fine.
- Use native capabilities when the harness has them: computer use, artifact
  generation, browser control. If it does not, fall back to the integrated T3
  browser, Chrome DevTools (CDP), Open Computer Use, and the artifact
  generation skills or MCPs.
- Ask only when the answer changes what you would do, or when the action is
  destructive or externally visible.

## T3 Code

Inside T3 Code, reach for its tools before the shell:

- The chat renders HTML. Explain with `html_render` — charts, diagrams, flows,
  before/after comparisons — instead of a wall of text, and check the layout
  with `html_preview` when it is uncertain.
- `preview_*` drives the in-app browser and dev servers, `device_*` the
  simulators and emulators, `t3_thread_*` other threads, `pull_request_*` pull
  requests, `t3_mcp_server_update` MCP servers.
- `delegate_task` is for another provider's model, a separate checkout, or
  another machine; native subagents cover the rest.
- Other machines: `t3_environment_links`, then that environment's tools.
