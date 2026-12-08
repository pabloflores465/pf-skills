# pf-skills

Skills maintained by Pablo Flores, stored once and linked into each coding
harness.

The repository is a module, not a mirror: every skill lives here once and is
symlinked into each harness. By default a harness gets **every** skill in the
repo (`"skills": "*"`), so adding one is a directory plus one command. A harness
can still be pinned to an explicit list when it should see only some.

It also owns one shared instruction block. `AGENTS.shared.md` is spliced into
each harness's `AGENTS.md` (or `CLAUDE.md`) by `sync_agents.py`, so the "where
the skills live" guidance is written once.

## Available skills

| Skill | What it does |
|---|---|
| `better-diffs` | Project summary, per-file review, `git apply`-compatible unified diff and a searchable HTML artifact. Runs only when a diff is requested. |
| `mvp-videos` | Builds a working MVP from an idea or a written case, starting with an animated HTML walkthrough and then parallel implementation. |
| `complete-implementation` | Extended version of `mvp-videos`: contract first, formal business case, then the complete system with tests, security, observability and deployment. |
| `architecture-html` | Turns a problem or case into an interactive architecture HTML with layers, phases, data models, flows, security and SLA/OLA agreements. |
| `html-artifacts` | Builds one self-contained HTML artifact —report, dashboard, chart, diagram, mockup or explainer— with inline CSS/SVG/JS, light and dark themes, and a headless-Chrome check before delivery. |

`targets.json` decides which harness sees each one. Nothing is copied.

## How the linking works

`skills/<name>/SKILL.md` is the only copy. `link.py` reads the manifests and
creates a symlink in each harness directory, so editing a skill updates every
harness at once.

Manifests:

- `targets.json` — public, versioned. Which skills each harness gets.
- `targets.local.json` — optional, gitignored. Adds private skills and can
  override a harness directory or pin its list.

```json
{
  "harnesses": {
    "claude":   { "dir": "~/.claude/skills",          "skills": "*" },
    "codex":    { "dir": "~/.codex/skills",           "skills": "*" },
    "opencode": { "dir": "~/.config/opencode/skills", "skills": "*" }
  }
}
```

`"*"` means every skill under `skills/`. A list of names instead links only
those, for a harness that should stay narrow.

Default harness directories:

| Harness | Skills directory |
|---|---|
| Claude | `~/.claude/skills` |
| Codex | `~/.codex/skills` |
| OpenCode | `~/.config/opencode/skills` |
| Agents | `~/.agents/skills` |
| Cursor | `~/.cursor/skills-cursor` (built-in, not managed here) |

## Shared instructions

`AGENTS.shared.md` holds the guidance every harness should start with: where
the skills live, how to find one, and the rule that a `SKILL.md` is only opened
when a task matches its description. `sync_agents.py` copies it between two
markers at the top of each harness's instruction file:

```markdown
<!-- begin generated content -->
...
<!-- end generated content -->
```

- Everything inside the markers is generated and overwritten on every sync.
- Everything outside them is yours and is never touched. The script compares the
  text outside the markers before writing and aborts if it would change.
- With no flags the script only prints the diff of the generated block; nothing
  is written until `--apply`.

Targets come from `targets.json`:

```json
{
  "instructions": {
    "source": "AGENTS.shared.md",
    "targets": {
      "claude": "~/.claude/CLAUDE.md",
      "codex": "~/.codex/AGENTS.md",
      "opencode": "~/.config/opencode/AGENTS.md"
    }
  }
}
```

`targets.local.json` can add harnesses or override those paths.

```sh
python3 sync_agents.py            # dry run, print the diff
python3 sync_agents.py --apply    # write the block into every target
python3 sync_agents.py --check    # exit 1 when out of date, for CI
python3 sync_agents.py -t PATH    # extra destination (repeatable)
```

If a file has a broken or duplicated marker pair, the script refuses to touch
it, prints the reason and exits 2, so a half-pasted block never gets rewritten
silently.

## Install

```sh
git clone https://github.com/pabloflores465/pf-skills.git ~/dev/pf-skills
cd ~/dev/pf-skills
python3 link.py
python3 sync_agents.py --apply
git config core.hooksPath .githooks
```

The last two lines write the shared block into each harness and point git at
`.githooks/`, so `post-merge` and `post-checkout` resync both the skills and the
instruction block after a pull or a branch switch.

Useful `link.py` flags:

```sh
python3 link.py --dry-run   # show what would change
python3 link.py --prune     # remove links to skills no longer in the manifest
```

`link.py` never replaces a real directory. If it finds one at the target path,
it reports it and leaves it alone, so a harness's own copy is never destroyed.

## Add a skill

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
2. Run `python3 link.py`.

That is the whole flow. With `"skills": "*"` the new directory is linked into
every configured harness, so there is no list to update per harness.

For a skill that must stay private, put its directory in `.gitignore`; it will
still be linked locally, because `"*"` means what is on disk. To keep it away
from one harness too, pin that harness to an explicit list in
`targets.local.json`.

## Remove a skill from one harness

Pin that harness to an explicit list without the skill, in `targets.local.json`,
then run:

```sh
python3 link.py --prune
```

The skill stays in the repository and in every other harness.

## Remove a skill everywhere

Delete `skills/<name>/` and run `python3 link.py --prune`. Every harness drops
its symlink; no file was ever copied, so nothing else needs cleaning up.

## Notes

- T3 Code does not load skills globally: it exposes each harness's own skills
  directory and can only hide them (`disabledSkills`). Linking is the portable
  way to share one copy.
- `reverse-engineer-anything` is not in this repository. It ships with the REA
  plugin, so it is symlinked by hand into each harness and `link.py` never
  touches it.
- The `agents` harness gets its skills directory but no instruction target:
  nothing reads `~/.agents/AGENTS.md` today. Add it to `instructions.targets`
  if a tool starts doing so.
- Symlinked skills are read at session start, so open a new session after
  changing the manifest.
