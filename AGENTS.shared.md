# Shared instructions (pf-skills)

This block is generated from `~/dev/pf-skills/AGENTS.shared.md` by
`sync_agents.py`. Edit that file and run `python3 sync_agents.py --apply`;
never edit inside the `begin/end generated content` markers, because the next
sync overwrites them.

- Skills are stored once in `~/dev/pf-skills/skills/<name>` and symlinked into
  each harness. Open a skill's `SKILL.md` only when a task matches its
  description; do not load every skill up front.
- Skill index and the add/remove workflow: `~/dev/pf-skills/README.md`.
- Which skill reaches which harness: `~/dev/pf-skills/targets.json`.
- Private skills and per-machine overrides: `targets.local.json` in the same
  directory, which stays out of git.
