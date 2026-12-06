#!/usr/bin/env python3
"""Extrae el texto de un caso escrito (.docx, .pdf, .md, .txt) para usarlo como requerimientos.

Uso:  python3 -I leer_caso.py RUTA_AL_CASO  > caso.md
- .docx: con la biblioteca estándar (lee word/document.xml).
- .pdf : usa `pdftotext` si está instalado (brew install poppler); si no, lo indica.
- .md / .txt: se copia tal cual.
"""
import re, shutil, subprocess, sys, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"


def docx(p):
    with zipfile.ZipFile(p) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for par in root.iter(W + "p"):
        txt = "".join(t.text or "" for t in par.iter(W + "t")).strip()
        if not txt:
            continue
        estilo = par.find(f"{W}pPr/{W}pStyle")
        nivel = re.search(r"(\d)", estilo.get(W + "val", "")) if estilo is not None else None
        es_lista = par.find(f"{W}pPr/{W}numPr") is not None
        if estilo is not None and "eading" in estilo.get(W + "val", "") and nivel:
            out.append("#" * (int(nivel.group(1)) + 1) + " " + txt)
        elif es_lista:
            out.append("- " + txt)
        else:
            out.append(txt)
    return "\n\n".join(out)


def main():
    p = Path(sys.argv[1])
    ext = p.suffix.lower()
    if ext == ".docx":
        print(docx(p))
    elif ext == ".pdf":
        if not shutil.which("pdftotext"):
            sys.exit("Falta pdftotext (brew install poppler). También puedes leer el PDF directamente con la herramienta Read.")
        print(subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=True).stdout)
    else:
        print(p.read_text(encoding="utf-8", errors="replace"))


if __name__ == "__main__":
    main()
