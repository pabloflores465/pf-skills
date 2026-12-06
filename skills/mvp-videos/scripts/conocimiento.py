#!/usr/bin/env python3
"""Mantenimiento de los resúmenes embebidos (solo hace falta si cambian las specs).

Uso:
  python3 -I conocimiento.py estado      # curso, tamaño y vigencia de su resumen
  python3 -I conocimiento.py pendientes  # cursos cuyo resumen falta o quedó desactualizado
  python3 -I conocimiento.py hash CURSO  # hash del contenido embebido del curso
  python3 -I conocimiento.py reglas      # regenera references/reglas-mvp.md

Contenido embebido:  <skill>/references/cursos/<curso>.md
Resumen embebido:    <skill>/references/resumenes/<curso>.md, cuya primera línea es
                     <!-- hash: XXXXXXXXXXXX --> y que termina en «## Aplicación al MVP».
"""
import hashlib, json, re, sys
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
CURSOS = SK / "references" / "cursos"
RES = SK / "references" / "resumenes"


def cursos():
    return list(json.loads((CURSOS / "indice.json").read_text(encoding="utf-8")))


def h(c):
    return hashlib.sha256((CURSOS / f"{c}.md").read_bytes()).hexdigest()[:12]


def estado(c):
    f = RES / f"{c}.md"
    if not f.exists():
        return "falta"
    return "ok" if h(c) in f.read_text(encoding="utf-8").split("\n", 1)[0] else "desactualizado"


def reglas():
    out = ["# Reglas para el MVP: las 28 aplicaciones, una por curso", "",
           "Extraído de la sección «Aplicación al MVP» de cada `resumenes/<curso>.md`. Para ver el detalle",
           "de un video, ve a `resumenes/<curso>.md`. Para el contenido literal (tablas, fórmulas y",
           "código), ve a `cursos/<curso>.md`.", ""]
    for c in cursos():
        f = RES / f"{c}.md"
        s = f.read_text(encoding="utf-8") if f.exists() else ""
        m = re.search(r"^## Aplicación al MVP\s*\n(.*?)(?=^## |\Z)", s, re.S | re.M)
        out += [f"## {c}", m.group(1).strip() if m else "(falta el resumen)", ""]
    (SK / "references" / "reglas-mvp.md").write_text("\n".join(out), encoding="utf-8")
    print("OK: references/reglas-mvp.md")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "estado"
    if cmd == "hash":
        print(h(sys.argv[2])); return
    if cmd == "reglas":
        reglas(); return
    for c in cursos():
        e = estado(c)
        if cmd == "estado":
            print(f"{e:<15} {(CURSOS / f'{c}.md').stat().st_size // 1024:>4} KB  {c}")
        elif cmd == "pendientes" and e != "ok":
            print(c)


if __name__ == "__main__":
    main()
