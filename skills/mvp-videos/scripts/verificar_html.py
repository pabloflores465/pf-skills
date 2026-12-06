#!/usr/bin/env python3
"""Abre el HTML en Chrome sin interfaz y comprueba que todos los bloques se dibujen sin errores.

Uso:  python3 -I verificar_html.py ARCHIVO.html
Sale con código 1 si algún bloque falla (imprime el error de cada uno) o si hay textos encimados
en los diagramas (título o sub de una zona sobre otro texto o sobre un nodo).
Necesita Google Chrome (o CHROME=/ruta/al/binario). No necesita internet (las fuentes tienen respaldo).
"""
import os, re, shutil, subprocess, sys, tempfile, html
from pathlib import Path

CANDIDATOS = [os.environ.get("CHROME", ""),
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""]


def main():
    f = Path(sys.argv[1]).resolve()
    chrome = next((c for c in CANDIDATOS if c and Path(c).exists()), None)
    if not chrome:
        sys.exit("No encontré Chrome; define CHROME=/ruta/al/binario.")
    with tempfile.TemporaryDirectory() as prof:
        out = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run",
                              f"--user-data-dir={prof}", "--virtual-time-budget=20000",
                              "--dump-dom", f.as_uri()],
                             capture_output=True, text=True, timeout=120).stdout
    m = re.search(r"<body([^>]*)>", out)
    attrs = dict(re.findall(r'data-([\w-]+)="([^"]*)"', m.group(1) if m else ""))
    if attrs.get("listo") != "1":
        sys.exit("El HTML no terminó de dibujarse (probable error de JavaScript: ábrelo en el navegador y mira la consola).")
    err = int(attrs.get("errores", 0))
    print(f"Bloques con error: {err}")
    if err:
        for e in html.unescape(attrs.get("detalle", "")).split(" | "):
            print(" -", e)
    sol = [s for s in html.unescape(attrs.get("solapes", "")).split(" | ") if s]
    print(f"Textos encimados en diagramas: {len(sol)}")
    for s in sol:
        print(" -", s, "(acorta el texto o cambia la zona o el nodo de celda)")
    if err or sol:
        sys.exit(1)


if __name__ == "__main__":
    main()
