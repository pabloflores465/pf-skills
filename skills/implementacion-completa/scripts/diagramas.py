#!/usr/bin/env python3
"""Dibuja los diagramas del business case como PNG, sin entregar ningún HTML.

Uso: python3 -I diagramas.py OUT/business-case/diagramas OUT/business-case/img [--tema light]

Cada archivo `diagramas/NN-<id>.json` es UN bloque con el formato de mvp-videos
(MV/references/formato-contenido.md): un `mapa` (arquitectura, topología física de red con
equipos, medios, puertos y `flujos`; WAN; despliegue), un `uml` (Mermaid: casos, clases,
secuencia, estados, actividad, componentes, despliegue), `entidades` (ER) o `estados`.
Agrega "seccion" (en qué parte del business case va) si quieres agruparlos.

Valida con construir_html.py y verificar_html.py (errores, sintaxis UML, textos encimados),
exporta un PNG por diagrama con exportar_diagramas.mjs y borra el HTML temporal.
Deja img/diagrama-NN-<titulo>.png e img/diagramas.json ({archivo, titulo, seccion, tipo}).
"""
import json, shutil, subprocess, sys, tempfile
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
MV = next((p for p in [SK.parent / "mvp-videos", Path.home() / ".claude/skills/mvp-videos"] if p.exists()), None)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    entrada, salida = Path(sys.argv[1]), Path(sys.argv[2])
    tema = sys.argv[sys.argv.index("--tema") + 1] if "--tema" in sys.argv else "light"
    if not MV:
        sys.exit("No encuentro la skill mvp-videos (debe estar junto a esta).")
    archivos = sorted(entrada.glob("*.json"))
    if not archivos:
        sys.exit(f"No hay diagramas en {entrada}")
    secciones, orden = {}, []
    for f in archivos:
        b = json.loads(f.read_text(encoding="utf-8"))
        sec = b.pop("seccion", "diagramas")
        if sec not in secciones:
            secciones[sec] = []; orden.append(sec)
        if b.get("tipo") == "mapa" and not b.get("id"):
            b["id"] = f.stem
        secciones[sec].append(b)
    contenido = {"titulo": "Diagramas", "marca": "Diagramas", "estado": "diseño", "trazabilidad": [],
                 "secciones": [{"id": s, "nav": s, "titulo": "", "bloques": secciones[s]} for s in orden]}
    with tempfile.TemporaryDirectory() as tmp:
        t = Path(tmp); (t / "contenido").mkdir()
        (t / "contenido" / "contenido.json").write_text(json.dumps(contenido, ensure_ascii=False), encoding="utf-8")
        html = t / "diagramas.html"
        r = subprocess.run([sys.executable, "-I", str(MV / "scripts/construir_html.py"), str(t / "contenido"), str(html)], capture_output=True, text=True)
        avisos = [l for l in (r.stdout + r.stderr).splitlines() if ("AVISO" in l or "ERROR" in l or l.startswith("- ")) and "sección recomendada" not in l
                  and "La primera sección" not in l and "Falta el diagrama" not in l and "Falta la sección" not in l and "trazabilidad" not in l]
        if r.returncode != 0:
            sys.exit("Errores en los diagramas:\n" + "\n".join(avisos))
        v = subprocess.run([sys.executable, "-I", str(MV / "scripts/verificar_html.py"), str(html)], capture_output=True, text=True)
        problemas = [l for l in v.stdout.splitlines() if l.startswith(" - ")]
        if salida.exists():
            for viejo in salida.glob("diagrama-*.png"):
                viejo.unlink()
        salida.mkdir(parents=True, exist_ok=True)
        e = subprocess.run(["node", str(SK / "scripts/exportar_diagramas.mjs"), str(html), str(salida), "--tema", tema], capture_output=True, text=True)
        print(e.stdout.strip())
        if e.returncode != 0:
            sys.exit("Falló la exportación: " + e.stderr[-400:])
    for a in avisos:
        print("AVISO:", a)
    for pr in problemas:
        print("PROBLEMA:", pr.strip(" -"))
    print(f"{'Revisa y corrige los problemas de arriba.' if problemas else 'Sin textos encimados ni errores.'}")
    sys.exit(1 if problemas else 0)


if __name__ == "__main__":
    main()
