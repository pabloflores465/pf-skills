#!/usr/bin/env python3
"""Link pf-skills into each harness's skills directory.

Reads targets.json (and targets.local.json when present) and creates one
symlink per configured skill inside the harness directory. Nothing is copied,
so editing a skill in this repo updates every harness that links to it.
"""
import argparse
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = ROOT / "targets.json"
LOCAL = ROOT / "targets.local.json"
SKILLS = ROOT / "skills"


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def all_skills() -> list:
    """Every directory under skills/ that has a SKILL.md."""
    if not SKILLS.is_dir():
        return []
    return sorted(entry.name for entry in SKILLS.iterdir() if (entry / "SKILL.md").is_file())


def expand(skills) -> list:
    """Resolve the `*` shorthand to every skill in the repository."""
    if skills == "*":
        return all_skills()
    return list(skills)


def merged() -> dict:
    config = load(TARGETS)
    harnesses = {
        name: {"dir": value.get("dir"), "skills": expand(value.get("skills", []))}
        for name, value in config.get("harnesses", {}).items()
    }
    if LOCAL.exists():
        local = load(LOCAL)
        for name, value in local.get("harnesses", {}).items():
            entry = harnesses.setdefault(name, {"dir": None, "skills": []})
            if value.get("dir"):
                entry["dir"] = value["dir"]
            for skill in expand(value.get("skills", [])):
                if skill not in entry["skills"]:
                    entry["skills"].append(skill)
    return harnesses


def link(skill: str, dest_dir: Path, dry_run: bool) -> str:
    src = SKILLS / skill
    dst = dest_dir / skill
    if not (src / "SKILL.md").is_file():
        return f"missing {skill}/SKILL.md (skipped)"
    if dst.is_symlink():
        current = Path(os.path.realpath(dst))
        if current == src.resolve():
            return f"= {skill}"
        if not dry_run:
            dst.unlink()
            dst.symlink_to(src, target_is_directory=True)
        return f"~ {skill} (relinked)"
    if dst.exists():
        return f"! {skill}: a real directory is already there, fix it by hand"
    if not dry_run:
        dst.symlink_to(src, target_is_directory=True)
    return f"+ {skill} -> {src}"


def prune(harness_dir: Path, keep: set, dry_run: bool) -> list:
    removed = []
    if not harness_dir.is_dir():
        return removed
    for entry in harness_dir.iterdir():
        if not entry.is_symlink():
            continue
        target = Path(os.path.realpath(entry))
        try:
            target.relative_to(SKILLS.resolve())
        except ValueError:
            continue
        if entry.name in keep:
            continue
        if not dry_run:
            entry.unlink()
        removed.append(entry.name)
    return removed


def main() -> int:
    parser = argparse.ArgumentParser(description="Link pf-skills into every harness.")
    parser.add_argument("--dry-run", action="store_true", help="show what would change without touching anything")
    parser.add_argument("--prune", action="store_true", help="remove links to skills no longer in the manifest")
    parser.add_argument("-q", "--quiet", action="store_true", help="only report errors")
    args = parser.parse_args()

    harnesses = merged()
    if not harnesses:
        print("No harnesses configured.", file=sys.stderr)
        return 1

    def emit(*value, **kwargs):
        if not args.quiet:
            print(*value, **kwargs)

    emit(f"Repo: {ROOT}")
    for name, config in harnesses.items():
        subdir = config.get("dir")
        if not subdir:
            emit(f"\n[{name}] no dir configured, skipped")
            continue
        dest_dir = Path(os.path.expanduser(subdir))
        emit(f"\n[{name}] {dest_dir}")
        if not dest_dir.exists() and not args.dry_run:
            dest_dir.mkdir(parents=True, exist_ok=True)
        for skill in config["skills"]:
            emit("  " + link(skill, dest_dir, args.dry_run))
        if args.prune:
            removed = prune(dest_dir, set(config["skills"]), args.dry_run)
            for name_removed in removed:
                emit(f"  - {name_removed} (pruned)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
