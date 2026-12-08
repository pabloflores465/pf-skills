# pf-skills

Skills maintained by Pablo Flores, stored once and linked into each coding
harness.

The repository is a module, not a mirror: every harness gets only the skills
listed for it in a manifest. Today the four managed harnesses get the same five
skills; the manifest still allows a skill to live in one harness, in all of
them, or in none.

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
  override a harness directory.

```json
{
  "harnesses": {
    "claude":   { "dir": "~/.claude/skills",         "skills": ["better-diffs", "html-artifacts"] },
    "codex":    { "dir": "~/.codex/skills",          "skills": ["better-diffs", "html-artifacts"] },
    "opencode": { "dir": "~/.config/opencode/skills", "skills": ["better-diffs", "html-artifacts"] }
  }
}
```

Default harness directories:

| Harness | Skills directory |
|---|---|
| Claude | `~/.claude/skills` |
| Codex | `~/.codex/skills` |
| OpenCode | `~/.config/opencode/skills` |
| Agents | `~/.agents/skills` |
| Cursor | `~/.cursor/skills-cursor` (built-in, not managed here) |

## Install

```sh
git clone https://github.com/pabloflores465/pf-skills.git ~/dev/pf-skills
cd ~/dev/pf-skills
python3 link.py
```

Useful flags:

```sh
python3 link.py --dry-run   # show what would change
python3 link.py --prune     # remove links to skills no longer in the manifest
```

`link.py` never replaces a real directory. If it finds one at the target path,
it reports it and leaves it alone, so a harness's own copy is never destroyed.

## Add a skill

1. Create `skills/<name>/SKILL.md` with `name` and `description` frontmatter.
2. Add `<name>` to the harnesses that should see it.
3. Run `python3 link.py`.

For a skill that must stay private, put its directory in `.gitignore` and its
manifest entry in `targets.local.json`, never in `targets.json`.

## Remove a skill from one harness

Delete its name from that harness's `skills` list and run:

```sh
python3 link.py --prune
```

The skill stays in the repository and in every other harness that lists it.

## Notes

- T3 Code does not load skills globally: it exposes each harness's own skills
  directory and can only hide them (`disabledSkills`). Linking is the portable
  way to share one copy.
- `reverse-engineer-anything` is not in this repository. It ships with the REA
  plugin, so it is symlinked by hand into each harness and `link.py` never
  touches it.
- Symlinked skills are read at session start, so open a new session after
  changing the manifest.
