#!/usr/bin/env python3
"""Extract the text of a written case (.docx, .pdf, .md, .txt) to use it as requirements.

Usage:  python3 -I read_case.py PATH_TO_CASE  > case.md
- .docx: with the standard library (reads word/document.xml).
- .pdf : uses `pdftotext` if installed (brew install poppler); otherwise it says so.
- .md / .txt: copied as is.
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
        style = par.find(f"{W}pPr/{W}pStyle")
        level = re.search(r"(\d)", style.get(W + "val", "")) if style is not None else None
        is_list = par.find(f"{W}pPr/{W}numPr") is not None
        if style is not None and "eading" in style.get(W + "val", "") and level:
            out.append("#" * (int(level.group(1)) + 1) + " " + txt)
        elif is_list:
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
            sys.exit("pdftotext is missing (brew install poppler). You can also read the PDF directly with the Read tool.")
        print(subprocess.run(["pdftotext", "-layout", str(p), "-"], capture_output=True, text=True, check=True).stdout)
    else:
        print(p.read_text(encoding="utf-8", errors="replace"))


if __name__ == "__main__":
    main()
