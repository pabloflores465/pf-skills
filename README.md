# pf-skills

Codex skills maintained by Pablo Flores.

## Available skills

### better-diffs

Creates a project-level change summary, explains every modified file, emits a
`git apply`-compatible unified diff, and builds a searchable HTML version. The
HTML artifact includes collapsible file sections, change statistics, syntax
highlighting, and a required browser check.

The skill runs only when the user explicitly asks for a diff.

## Install

Clone the repository and copy the skill into your Codex skills directory:

```sh
git clone https://github.com/pabloflores465/pf-skills.git
mkdir -p "$CODEX_HOME/skills"
cp -R pf-skills/skills/better-diffs "$CODEX_HOME/skills/better-diffs"
```

If `CODEX_HOME` is not set, use `~/.codex`:

```sh
mkdir -p ~/.codex/skills
cp -R pf-skills/skills/better-diffs ~/.codex/skills/better-diffs
```

Restart Codex after installation.

## Use

Invoke the skill by name:

```text
$better-diffs generate a diff for the previous commit
```

The generated HTML is written to the target project's artifact directory and
opened in an available browser for verification.

## Repository layout

```text
skills/
└── better-diffs/
    ├── SKILL.md
    └── agents/
        └── openai.yaml
```

## License

This repository is available under the [MIT License](LICENSE).
