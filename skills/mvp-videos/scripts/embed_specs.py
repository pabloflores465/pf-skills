#!/usr/bin/env python3
"""Embed the video scripts (JSON specs) into the skill.

Usage:  python3 -I embed_specs.py PATH_TO_specs.zip|FOLDER_WITH_JSON

Generates, inside the skill:
  references/specs/<Course> - NN - Topic.json  exact copy of each spec (NFC names)
  references/courses/<Course>.md               all of each course's content as Markdown
  references/courses/INDEX.md                 courses → videos → file, with the source note
  references/courses/index.json               {course: [ "NN - Topic", ... ]} (used by build_html.py)

The course comes from the filename prefix (same as the folder in "Private programs"),
except for the ALIAS entries. Running it again replaces everything it generated.
"""
import json, re, shutil, sys, tempfile, unicodedata, zipfile
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
ALIAS = {"Data Analysis": "Free Configuration Course 2"}
N = lambda s: unicodedata.normalize("NFC", s)


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def narr(e, out):
    n = e.get("narracion")
    if n:
        txt = " ".join(n) if isinstance(n, list) else str(n)
        out.append(f"> Narration: {txt}")


def items(lst, out, num=False):
    for i, it in enumerate(lst, 1):
        out.append(f"{i}. {it}" if num else f"- {it}")


def escena(e, out):
    t = e.get("tipo")
    k = e.get("kicker")
    if t == "title":
        out.append(f"### {e.get('titulo','')}")
        if e.get("subtitulo"): out.append(f"*{e['subtitulo']}*")
        if k: out.append(f"<sub>{k}</sub>")
    elif t == "bullets":
        out.append(f"### {k or 'Key points'}"); items(e.get("items", []), out)
    elif t == "two_cards":
        out.append(f"### {k or 'Comparison'}")
        for lado in ("a", "b"):
            c = e.get(lado) or {}
            out.append(f"**{c.get('tag', lado.upper())}**"); items(c.get("items", []), out)
    elif t == "table":
        out.append(f"### {k or 'Table'}")
        cols = e.get("columnas", [])
        out.append("| " + " | ".join(cell(c) for c in cols) + " |")
        out.append("|" + "---|" * len(cols))
        for f in e.get("filas", []):
            out.append("| " + " | ".join(cell(c) for c in f) + " |")
        if e.get("nota"): out.append(f"\n*Note:* {e['nota']}")
    elif t == "flow":
        out.append(f"### {k or 'Flow'}")
        nodos = e.get("nodos", [])
        out.append("**" + " → ".join(n.get("titulo", "") for n in nodos) + "**")
        for n in nodos:
            out.append(f"- **{n.get('titulo','')}**" + (f": {n['texto']}" if n.get("texto") else ""))
    elif t == "steps":
        out.append(f"### {k or 'Steps'}")
        for i, p in enumerate(e.get("pasos", []), 1):
            out.append(f"{i}. **{p.get('titulo','')}**" + (f" — {p['texto']}" if p.get("texto") else ""))
    elif t == "formula":
        out.append(f"### {k or 'Formulas'}")
        for f in e.get("formulas", []):
            out.append(f"- {f.get('nombre','')}: `{f.get('expr','')}`" + (f" — {f['nota']}" if f.get("nota") else ""))
    elif t == "code":
        out.append(f"### {k or 'Code'}"); out.append("```"); out.append(e.get("codigo", "")); out.append("```")
        if e.get("nota"): out.append(f"*Note:* {e['nota']}")
    elif t == "quiz":
        out.append(f"### Quiz: {e.get('pregunta','')}")
        for i, o in enumerate(e.get("opciones", [])):
            out.append(f"- {'abcdefgh'[i]}) {o}")
        out.append(f"**Correct: {e.get('correcta','')}** — {e.get('explicacion','')}")
    elif t == "case":
        out.append("### Case study"); out.append(f"**Prompt:** {e.get('enunciado','')}")
        out.append("**Solution:**")
        sol = e.get("solucion", [])
        items(sol if isinstance(sol, list) else [sol], out)
    elif t == "summary":
        out.append("### Exam summary"); items(e.get("items", []), out)
    else:
        out.append(f"### {k or t}"); out.append("```json"); out.append(json.dumps(e, ensure_ascii=False, indent=1)); out.append("```")
    if e.get("pie"): out.append(f"*{e['pie']}*")
    if t not in ("quiz", "case"):
        narr(e, out)
    out.append("")


def main():
    src = Path(sys.argv[1])
    tmp = None
    if src.suffix == ".zip":
        tmp = Path(tempfile.mkdtemp())
        with zipfile.ZipFile(src) as z:
            for info in z.infolist():
                if not info.flag_bits & 0x800:  # name without the UTF-8 flag: zipfile read it as cp437
                    try:
                        info.filename = info.filename.encode("cp437").decode("utf-8")
                    except UnicodeError:
                        pass
                if info.is_dir() or ".." in Path(info.filename).parts:
                    continue
                dest = tmp / info.filename
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(z.read(info))
        src = tmp
    files = [p for p in src.rglob("*.json") if "__MACOSX" not in p.parts]
    if not files:
        sys.exit("No .json files found")

    specs_dir, courses_dir = SK / "references/specs", SK / "references/courses"
    src_r = src.resolve()
    if any(src_r == d.resolve() or d.resolve() in src_r.parents or src_r in d.resolve().parents for d in (specs_dir, courses_dir)):
        sys.exit("Pass a staging folder or zip, not references/specs or references/courses: this script rewrites both.")
    for d in (specs_dir, courses_dir):
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)

    por_curso = {}
    for p in files:
        nombre = N(p.stem)
        m = re.match(r"(.+?) - (\d+) - (.+)$", nombre)
        if not m:
            print("WARNING: unexpected filename, skipping:", nombre); continue
        curso = ALIAS.get(m.group(1), m.group(1))
        data = json.loads(p.read_text(encoding="utf-8"))
        shutil.copyfile(p, specs_dir / (nombre + ".json"))
        por_curso.setdefault(curso, []).append((m.group(2), m.group(3), data, nombre + ".json", m.group(1)))

    indice_md = ["# Embedded content index", "",
                 "Each course has one file with **all** the content of its videos: scenes, tables,",
                 "formulas, code, narration, quizzes and solved cases. The original JSON specs are in",
                 "`../specs/`. The Source column says whether the script was built from the class",
                 "slides or only from the syllabus and general knowledge; in the second case, treat it",
                 "with more caution.", ""]
    indice = {}
    total = 0
    for curso in sorted(por_curso, key=lambda c: c.lower()):
        vids = sorted(por_curso[curso], key=lambda v: int(v[0]))
        indice[curso] = [f"{n} - {t}" for n, t, *_ in vids]
        nombres_spec = sorted({d.get("curso", "") for _, _, d, _, _ in vids})
        out = [f"# {curso}", ""]
        alias = sorted({v[4] for v in vids} - {curso})
        out.append(f"Videos: {len(vids)}. Name in the specs: {', '.join(nombres_spec)}"
                   + (f". File prefix: {', '.join(alias)}" if alias else "") + ".")
        out.append("")
        archivo = f"{curso}.md"
        indice_md += [f"## {curso}", f"File: `courses/{archivo}`", "", "| # | Topic | Source | Spec |", "|---|---|---|---|"]
        for n, tema, d, fn, _ in vids:
            aviso = d.get("aviso")
            out.append(f"## {n} - {tema}")
            out.append(f"*Spec:* `specs/{fn}`" + (f" · **Note:** {aviso}" if aviso else " · Source: class slides"))
            out.append("")
            for e in d.get("escenas", []):
                escena(e, out)
            indice_md.append(f"| {n} | {cell(tema)} | {'syllabus + general knowledge' if aviso else 'class slides'} | `{cell(fn)}` |")
            total += 1
        indice_md.append("")
        (courses_dir / archivo).write_text("\n".join(out) + "\n", encoding="utf-8")

    (courses_dir / "INDEX.md").write_text("\n".join(indice_md) + "\n", encoding="utf-8")
    (courses_dir / "index.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"OK: {total} videos from {len(indice)} courses embedded in {courses_dir}")


if __name__ == "__main__":
    main()
