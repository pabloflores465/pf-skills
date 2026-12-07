#!/usr/bin/env python3
"""Maintenance of the embedded summaries (only needed when the specs change).

Usage:
  python3 -I knowledge.py status    # course, size and freshness of its summary
  python3 -I knowledge.py pending   # courses whose summary is missing or out of date
  python3 -I knowledge.py hash COURSE  # hash of the course's embedded content
  python3 -I knowledge.py rules     # regenerate references/mvp-rules.md

Embedded content:  <skill>/references/courses/<course>.md
Embedded summary:  <skill>/references/summaries/<course>.md, whose first line is
                   <!-- hash: XXXXXXXXXXXX --> and which ends with `## Application to the MVP`.
"""
import hashlib, json, re, sys
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
COURSES = SK / "references" / "courses"
SUMMARIES = SK / "references" / "summaries"


def courses():
    return list(json.loads((COURSES / "index.json").read_text(encoding="utf-8")))


def h(c):
    return hashlib.sha256((COURSES / f"{c}.md").read_bytes()).hexdigest()[:12]


def state(c):
    f = SUMMARIES / f"{c}.md"
    if not f.exists():
        return "missing"
    return "ok" if h(c) in f.read_text(encoding="utf-8").split("\n", 1)[0] else "outdated"


def rules():
    out = ["# MVP rules: the 28 applications, one per course", "",
           "Extracted from the \"Application to the MVP\" section of each `summaries/<course>.md`. To see the detail",
           "of a video, go to `summaries/<course>.md`. For the literal content (tables, formulas and",
           "code), go to `courses/<course>.md`.", ""]
    for c in courses():
        f = SUMMARIES / f"{c}.md"
        s = f.read_text(encoding="utf-8") if f.exists() else ""
        m = re.search(r"^## Application to the MVP\s*\n(.*?)(?=^## |\Z)", s, re.S | re.M)
        out += [f"## {c}", m.group(1).strip() if m else "(summary missing)", ""]
    (SK / "references" / "mvp-rules.md").write_text("\n".join(out), encoding="utf-8")
    print("OK: references/mvp-rules.md")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "hash":
        print(h(sys.argv[2])); return
    if cmd == "rules":
        rules(); return
    for c in courses():
        e = state(c)
        if cmd == "status":
            print(f"{e:<15} {(COURSES / f'{c}.md').stat().st_size // 1024:>4} KB  {c}")
        elif cmd == "pending" and e != "ok":
            print(c)


if __name__ == "__main__":
    main()
