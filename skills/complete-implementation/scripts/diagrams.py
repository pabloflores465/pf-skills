#!/usr/bin/env python3
"""Draw the business case diagrams as PNG, without delivering any HTML.

Usage: python3 -I diagrams.py OUT/business-case/diagrams OUT/business-case/img [--theme light]

Each `diagrams/NN-<id>.json` file is ONE block in the mvp-videos format
(MV/references/content-format.md): a `mapa` (architecture, physical network topology with
devices, media, ports and `flujos`; WAN; deployment), a `uml` (Mermaid: use cases, classes,
sequence, states, activity, components, deployment), `entidades` (ER) or `estados`.
Add "seccion" (where in the business case it goes) if you want to group them.

Validates with build_html.py and verify_html.py (errors, UML syntax, overlapping text),
exports one PNG per diagram with export_diagrams.mjs and deletes the temporary HTML.
Leaves img/diagram-NN-<titulo>.png and img/diagrams.json ({file, title, section, type}).
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
MV = next((p for p in [SK.parent / "mvp-videos", Path.home() / ".claude/skills/mvp-videos"] if p.exists()), None)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    source, outdir = Path(sys.argv[1]), Path(sys.argv[2])
    theme = sys.argv[sys.argv.index("--theme") + 1] if "--theme" in sys.argv else "light"
    if not MV:
        sys.exit("Cannot find the mvp-videos skill (it must be next to this one).")
    files = sorted(source.glob("*.json"))
    if not files:
        sys.exit(f"No diagrams in {source}")
    sections, order = {}, []
    for f in files:
        b = json.loads(f.read_text(encoding="utf-8"))
        sec = b.pop("seccion", "diagrams")
        if sec not in sections:
            sections[sec] = []; order.append(sec)
        if b.get("tipo") == "mapa" and not b.get("id"):
            b["id"] = f.stem
        sections[sec].append(b)
    content = {"titulo": "Diagrams", "marca": "Diagrams", "estado": "designed", "trazabilidad": [],
                 "secciones": [{"id": s, "nav": s, "titulo": "", "bloques": sections[s]} for s in order]}
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp); (t / "content").mkdir()
        (t / "content" / "content.json").write_text(json.dumps(content, ensure_ascii=False), encoding="utf-8")
        html = t / "diagrams.html"
        r = subprocess.run([sys.executable, "-I", str(MV / "scripts/build_html.py"), str(t / "content"), str(html)], capture_output=True, text=True)
        warnings = [l for l in (r.stdout + r.stderr).splitlines() if ("WARNING" in l or "ERROR" in l or l.startswith("- ")) and "Missing recommended section" not in l
                  and "The first section" not in l and "Missing the diagram" not in l and "Missing the section" not in l and "trazabilidad" not in l]
        if r.returncode != 0:
            sys.exit("Errors in the diagrams:\n" + "\n".join(warnings))
        v = subprocess.run([sys.executable, "-I", str(MV / "scripts/verify_html.py"), str(html)], capture_output=True, text=True)
        problems = [l for l in v.stdout.splitlines() if l.startswith(" - ")]
        if outdir.exists():
            for old in outdir.glob("diagram-*.png"):
                old.unlink()
        outdir.mkdir(parents=True, exist_ok=True)
        res = subprocess.run(["node", str(SK / "scripts/export_diagrams.mjs"), str(html), str(outdir), "--theme", theme], capture_output=True, text=True)
        print(res.stdout.strip())
        if res.returncode != 0:
            sys.exit("Export failed: " + res.stderr[-400:])
    for a in warnings:
        print("WARNING:", a)
    for pr in problems:
        print("PROBLEM:", pr.strip(" -"))
    print(f"{'Review and fix the problems above.' if problems else 'No overlapping text or errors.'}")
    sys.exit(1 if problems else 0)


if __name__ == "__main__":
    main()
