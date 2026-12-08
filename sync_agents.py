#!/usr/bin/env python3
"""Keep the shared instruction block at the top of every harness's AGENTS.md.

Reads targets.json (and targets.local.json when present), takes the markdown
from AGENTS.shared.md and splices it between two markers:

    <!-- begin generated content -->
    ...
    <!-- end generated content -->

Everything inside the markers belongs to this script and is overwritten.
Everything outside them belongs to the human and is never modified: the script
verifies that before writing and aborts when it would change. The diff it
prints covers only the generated block.

By default nothing is written; pass --apply to save the changes.
"""
import argparse
import difflib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = ROOT / "targets.json"
LOCAL = ROOT / "targets.local.json"

BEGIN_LINE = "<!-- begin generated content -->"
END_LINE = "<!-- end generated content -->"
BEGIN_RE = re.compile(r"<!--\s*begin\s+generated\s+content\s*-->", re.I)
END_RE = re.compile(r"<!--\s*end\s+generated\s+content\s*-->", re.I)


class MarkerError(Exception):
    pass


def load(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def instruction_targets() -> tuple:
    """Return (source filename, {harness: destination}) from both manifests."""
    section = load(TARGETS).get("instructions", {})
    source = section.get("source", "AGENTS.shared.md")
    targets = dict(section.get("targets", {}))
    if LOCAL.exists():
        local = load(LOCAL).get("instructions", {})
        if local.get("source"):
            source = local["source"]
        targets.update(local.get("targets", {}))
    return source, targets


def split_markers(text: str):
    """Return (prefix, block, suffix), or None when there are no markers."""
    begins = list(BEGIN_RE.finditer(text))
    ends = list(END_RE.finditer(text))
    if not begins and not ends:
        return None
    if len(begins) != 1 or len(ends) != 1:
        raise MarkerError(
            f"found {len(begins)} begin and {len(ends)} end marker(s); "
            "expected exactly one of each"
        )
    begin, end = begins[0], ends[0]
    if end.start() < begin.end():
        raise MarkerError("the end marker appears before the begin marker")

    tail = end.end()
    if text[tail:tail + 2] == "\r\n":
        tail += 2
    elif text[tail:tail + 1] == "\n":
        tail += 1

    return text[:begin.start()], text[begin.end():end.start()], text[tail:]


def user_part(text: str) -> str:
    """Everything that is not generated content, normalised for comparison."""
    parts = split_markers(text)
    raw = text if parts is None else parts[0] + parts[2]
    return raw.strip("\r\n")


def render(text: str, block: str) -> str:
    """Return text with the generated block in place."""
    newline = "\r\n" if "\r\n" in text else "\n"
    body = block.replace("\r\n", "\n").strip("\n").replace("\n", newline)
    staged = newline.join([BEGIN_LINE, body, END_LINE]) + newline

    parts = split_markers(text)
    if parts is not None:
        prefix, _, suffix = parts
        return prefix + staged + suffix

    rest = text.lstrip("\r\n")
    return staged + (newline + rest if rest else "")


def generated(text: str) -> str:
    parts = split_markers(text)
    return "" if parts is None else parts[1].strip("\r\n")


def diff(path: str, old: str, block: str) -> list:
    return list(
        difflib.unified_diff(
            [line + "\n" for line in generated(old).splitlines()],
            [line + "\n" for line in block.splitlines()],
            fromfile=f"{path}  [generated, current]",
            tofile=f"{path}  [generated, new]",
            n=2,
        )
    )


def sync(path: Path, block: str, apply: bool, check: bool, quiet: bool) -> str:
    try:
        if path.exists():
            with path.open(encoding="utf-8", newline="") as handle:
                old = handle.read()
        else:
            old = ""
    except OSError as exc:
        raise MarkerError(f"cannot read: {exc}") from exc

    new = render(old, block)
    if user_part(new) != user_part(old):
        raise MarkerError("content outside the markers would change")

    if new == old:
        return "="

    if check:
        return "!"

    if not apply:
        sys.stdout.writelines(diff(str(path), old, block))
        return "+" if not generated(old) else "~"

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8", newline="") as handle:
            handle.write(new)
    except OSError as exc:
        raise MarkerError(f"cannot write: {exc}") from exc
    return "+" if not generated(old) else "~"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Sync the shared AGENTS.md block into every harness."
    )
    parser.add_argument("--apply", action="store_true", help="write the changes (default: show the diff)")
    parser.add_argument("--check", action="store_true", help="exit 1 when a target is out of date")
    parser.add_argument("-q", "--quiet", action="store_true", help="only report changes")
    parser.add_argument("-s", "--source", metavar="PATH", help="override the shared markdown file")
    parser.add_argument("-t", "--target", action="append", metavar="PATH", help="extra destination (repeatable)")
    args = parser.parse_args()
    if args.apply and args.check:
        parser.error("--apply and --check are mutually exclusive")

    source_name, targets = instruction_targets()
    source = Path(os.path.expanduser(args.source)) if args.source else ROOT / source_name
    if not source.is_absolute():
        source = ROOT / source

    if not source.is_file():
        print(f"error: shared instructions not found: {source}", file=sys.stderr)
        return 2

    block = source.read_text(encoding="utf-8").strip("\r\n")
    if not block.strip():
        print(f"error: {source} is empty", file=sys.stderr)
        return 2

    destinations = [os.path.expanduser(path) for path in targets.values()]
    destinations += [os.path.expanduser(path) for path in (args.target or [])]
    if not destinations:
        print("No instruction targets configured.", file=sys.stderr)
        return 1

    if not args.quiet:
        print(f"Repo: {source}")
    changed = 0
    errors = 0
    for destination in destinations:
        path = Path(destination)
        try:
            status = sync(path, block, args.apply, args.check, args.quiet)
        except MarkerError as exc:
            print(f"  x {path}: {exc}", file=sys.stderr)
            errors += 1
            continue

        if status == "=":
            if not args.quiet and not args.check:
                print(f"  = {path}")
        else:
            changed += 1
            if status == "!":
                print(f"  ! {path}")
            elif args.apply:
                print(f"  {status} {path}")
            else:
                print()

    if errors:
        return 2
    if args.check and changed:
        return 1
    if not args.apply and not args.check and changed:
        print("\nDry run. Re-run with --apply to write these changes.")
        return 0
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
