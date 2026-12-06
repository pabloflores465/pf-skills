#!/usr/bin/env python3
"""Embebe en la skill los guiones (specs JSON) de los videos de repaso.

Uso:  python3 -I embeber_specs.py RUTA_A_specs.zip|CARPETA_CON_JSON

Genera, dentro de la skill:
  references/specs/<Curso> - NN - Tema.json   copia fiel de cada spec (nombres en NFC)
  references/cursos/<Curso>.md                todo el contenido de cada curso en Markdown
  references/cursos/INDICE.md                 cursos → videos → archivo, con el aviso de fuente
  references/cursos/indice.json               {curso: [ "NN - Tema", ... ]} (lo usa construir_html.py)

El curso se toma del prefijo del nombre de archivo (igual que la carpeta en "Programas
privados"), salvo los alias de ALIAS. Volver a correrlo reemplaza todo lo generado.
"""
import json, re, shutil, sys, tempfile, unicodedata, zipfile
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
ALIAS = {"Análisis de datos": "Curso Libre Configuración 2"}
N = lambda s: unicodedata.normalize("NFC", s)


def cell(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def narr(e, out):
    n = e.get("narracion")
    if n:
        txt = " ".join(n) if isinstance(n, list) else str(n)
        out.append(f"> Narración: {txt}")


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
        out.append(f"### {k or 'Puntos'}"); items(e.get("items", []), out)
    elif t == "two_cards":
        out.append(f"### {k or 'Comparación'}")
        for lado in ("a", "b"):
            c = e.get(lado) or {}
            out.append(f"**{c.get('tag', lado.upper())}**"); items(c.get("items", []), out)
    elif t == "table":
        out.append(f"### {k or 'Tabla'}")
        cols = e.get("columnas", [])
        out.append("| " + " | ".join(cell(c) for c in cols) + " |")
        out.append("|" + "---|" * len(cols))
        for f in e.get("filas", []):
            out.append("| " + " | ".join(cell(c) for c in f) + " |")
        if e.get("nota"): out.append(f"\n*Nota:* {e['nota']}")
    elif t == "flow":
        out.append(f"### {k or 'Flujo'}")
        nodos = e.get("nodos", [])
        out.append("**" + " → ".join(n.get("titulo", "") for n in nodos) + "**")
        for n in nodos:
            out.append(f"- **{n.get('titulo','')}**" + (f": {n['texto']}" if n.get("texto") else ""))
    elif t == "steps":
        out.append(f"### {k or 'Pasos'}")
        for i, p in enumerate(e.get("pasos", []), 1):
            out.append(f"{i}. **{p.get('titulo','')}**" + (f" — {p['texto']}" if p.get("texto") else ""))
    elif t == "formula":
        out.append(f"### {k or 'Fórmulas'}")
        for f in e.get("formulas", []):
            out.append(f"- {f.get('nombre','')}: `{f.get('expr','')}`" + (f" — {f['nota']}" if f.get("nota") else ""))
    elif t == "code":
        out.append(f"### {k or 'Código'}"); out.append("```"); out.append(e.get("codigo", "")); out.append("```")
        if e.get("nota"): out.append(f"*Nota:* {e['nota']}")
    elif t == "quiz":
        out.append(f"### Quiz: {e.get('pregunta','')}")
        for i, o in enumerate(e.get("opciones", [])):
            out.append(f"- {'abcdefgh'[i]}) {o}")
        out.append(f"**Correcta: {e.get('correcta','')}** — {e.get('explicacion','')}")
    elif t == "case":
        out.append("### Caso práctico"); out.append(f"**Enunciado:** {e.get('enunciado','')}")
        out.append("**Solución:**")
        sol = e.get("solucion", [])
        items(sol if isinstance(sol, list) else [sol], out)
    elif t == "summary":
        out.append("### Resumen para el examen"); items(e.get("items", []), out)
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
                if not info.flag_bits & 0x800:  # nombre sin bandera UTF-8: zipfile lo leyó como cp437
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
        sys.exit("No encontré archivos .json")

    specs_dir, cursos_dir = SK / "references/specs", SK / "references/cursos"
    for d in (specs_dir, cursos_dir):
        shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True)

    por_curso = {}
    for p in files:
        nombre = N(p.stem)
        m = re.match(r"(.+?) - (\d+) - (.+)$", nombre)
        if not m:
            print("AVISO: nombre inesperado, lo salto:", nombre); continue
        curso = ALIAS.get(m.group(1), m.group(1))
        data = json.loads(p.read_text(encoding="utf-8"))
        shutil.copyfile(p, specs_dir / (nombre + ".json"))
        por_curso.setdefault(curso, []).append((m.group(2), m.group(3), data, nombre + ".json", m.group(1)))

    indice_md = ["# Índice del contenido embebido", "",
                 "Cada curso tiene un archivo con **todo** el contenido de sus videos: escenas, tablas,",
                 "fórmulas, código, narración, quizzes y casos resueltos. Las specs JSON originales están",
                 "en `../specs/`. La columna «Fuente» indica si el guion se armó con las diapositivas de",
                 "clase o solo con el programa y conocimiento general; en el segundo caso hay que tratarlo",
                 "con más cautela.", ""]
    indice = {}
    total = 0
    for curso in sorted(por_curso, key=lambda c: c.lower()):
        vids = sorted(por_curso[curso], key=lambda v: int(v[0]))
        indice[curso] = [f"{n} - {t}" for n, t, *_ in vids]
        nombres_spec = sorted({d.get("curso", "") for _, _, d, _, _ in vids})
        out = [f"# {curso}", ""]
        alias = sorted({v[4] for v in vids} - {curso})
        out.append(f"Videos: {len(vids)}. Nombre en las specs: {', '.join(nombres_spec)}"
                   + (f". Prefijo de archivo: {', '.join(alias)}" if alias else "") + ".")
        out.append("")
        archivo = f"{curso}.md"
        indice_md += [f"## {curso}", f"Archivo: `cursos/{archivo}`", "", "| # | Tema | Fuente | Spec |", "|---|---|---|---|"]
        for n, tema, d, fn, _ in vids:
            aviso = d.get("aviso")
            out.append(f"## {n} - {tema}")
            out.append(f"*Spec:* `specs/{fn}`" + (f" · **Aviso:** {aviso}" if aviso else " · Fuente: diapositivas de clase"))
            out.append("")
            for e in d.get("escenas", []):
                escena(e, out)
            indice_md.append(f"| {n} | {cell(tema)} | {'programa + conocimiento general' if aviso else 'diapositivas de clase'} | `{cell(fn)}` |")
            total += 1
        indice_md.append("")
        (cursos_dir / archivo).write_text("\n".join(out) + "\n", encoding="utf-8")

    (cursos_dir / "INDICE.md").write_text("\n".join(indice_md) + "\n", encoding="utf-8")
    (cursos_dir / "indice.json").write_text(json.dumps(indice, ensure_ascii=False, indent=1), encoding="utf-8")
    if tmp:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"OK: {total} videos de {len(indice)} cursos embebidos en {cursos_dir}")


if __name__ == "__main__":
    main()
