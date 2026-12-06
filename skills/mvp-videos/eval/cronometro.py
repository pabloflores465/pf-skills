#!/usr/bin/env python3
"""Cronometra una sesión de la skill a partir de sesion.jsonl (stream-json con "_t" por evento).

Uso: python3 -I cronometro.py sesion.jsonl [--json]

Informa:
- duración total, turnos y costo (si el evento final lo trae);
- hitos: CONTRATO escrito, HTML verificado (verificar_html con 0 errores), inicio de implementación,
  primera prueba en verde, arranque del sistema, humo;
- cada subagente (herramienta Agent): inicio → fin, duración y si corrió en paralelo con otros;
- herramientas más lentas.
"""
import json, re, sys
from pathlib import Path


def mmss(s):
    s = int(round(s)); return f"{s // 60}:{s % 60:02d}"


def main():
    ruta = Path(sys.argv[1]); como_json = "--json" in sys.argv
    evs = [json.loads(l) for l in ruta.read_text(encoding="utf-8").splitlines() if l.strip()]
    if not evs:
        sys.exit("Sesión vacía")
    t0 = evs[0]["_t"]; tf = evs[-1]["_t"]
    abiertos, herramientas, hitos, final = {}, [], {}, None
    for ev in evs:
        t = ev.get("_t", t0)
        if ev.get("parent_tool_use_id"):   # mensajes internos de subagentes: no se cronometran aquí
            continue
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []) or []:
                if c.get("type") == "tool_use":
                    inp = c.get("input", {}) or {}
                    desc = inp.get("description") or inp.get("command") or inp.get("file_path") or inp.get("skill") or ""
                    abiertos[c["id"]] = {"nombre": c["name"], "desc": str(desc)[:90], "ini": t, "input": inp}
                    if c["name"] in ("Write", "Edit") and str(inp.get("file_path", "")).endswith("CONTRATO.md"):
                        hitos.setdefault("CONTRATO escrito", t)
        elif ev.get("type") == "user":
            for c in ev.get("message", {}).get("content", []) or []:
                if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in abiertos:
                    h = abiertos.pop(c["tool_use_id"]); h["fin"] = t
                    txt = c.get("content")
                    txt = " ".join(x.get("text", "") for x in txt if isinstance(x, dict)) if isinstance(txt, list) else str(txt or "")
                    h["ok"] = not c.get("is_error")
                    herramientas.append(h)
                    cmd = str(h["input"].get("command", ""))
                    if "verificar_html" in cmd and re.search(r"con error: 0|Bloques con error: 0", txt):
                        hitos.setdefault("HTML verificado (primera vez)", t)
                    if h["nombre"] == "Artifact":
                        hitos.setdefault("HTML publicado", t)
                    if re.search(r"\b(pytest|unittest|vitest|npm test|go test)\b", cmd) and re.search(r"\b\d+ passed|OK\b|Tests:.*passed", txt) and not re.search(r"\bfailed\b|FAILED", txt):
                        hitos.setdefault("Primera suite en verde", t)
                    if "compose up" in cmd and h["ok"]:
                        hitos.setdefault("Sistema levantado (compose up)", t)
                    if "smoke" in cmd and h["ok"] and not re.search(r"FALL|ERROR|failed", txt):
                        hitos.setdefault("Humo en verde", t)
                    if ".inicio_impl" in cmd:
                        hitos.setdefault("Inicio de implementación", t)
        elif ev.get("type") == "result":
            final = ev
    agentes = [h for h in herramientas if h["nombre"] in ("Agent", "Task")]
    for a in agentes:
        a["paralelos"] = sum(1 for b in agentes if b is not a and b["ini"] < a["fin"] and a["ini"] < b["fin"])
    lentas = sorted([h for h in herramientas if h["nombre"] not in ("Agent", "Task")], key=lambda h: h["fin"] - h["ini"], reverse=True)[:8]
    datos = {"total_s": tf - t0, "turnos": (final or {}).get("num_turns"), "costo_usd": (final or {}).get("total_cost_usd"),
             "hitos": {k: v - t0 for k, v in sorted(hitos.items(), key=lambda kv: kv[1])},
             "agentes": [{"desc": a["desc"], "ini_s": a["ini"] - t0, "dur_s": a["fin"] - a["ini"], "paralelos": a["paralelos"], "ok": a["ok"]} for a in agentes],
             "sin_terminar": [h["nombre"] + ": " + h["desc"] for h in abiertos.values()]}
    if como_json:
        print(json.dumps(datos, ensure_ascii=False, indent=1)); return
    print(f"# Cronometraje de la sesión\n\n- Duración total: **{mmss(datos['total_s'])}**"
          + (f" · turnos: {datos['turnos']}" if datos['turnos'] else "") + (f" · costo: US$ {datos['costo_usd']:.2f}" if datos['costo_usd'] else ""))
    print("\n## Hitos (desde el inicio)\n\n| Hito | Minuto |\n|---|---|")
    for k, v in datos["hitos"].items():
        print(f"| {k} | {mmss(v)} |")
    if "HTML verificado (primera vez)" in datos["hitos"] and "Inicio de implementación" in datos["hitos"]:
        d = datos["hitos"]["Inicio de implementación"] - datos["hitos"]["HTML verificado (primera vez)"]
        print(f"\nHTML antes de implementar: {'sí' if d >= 0 else 'NO'} ({mmss(abs(d))} de diferencia)")
    print("\n## Subagentes\n\n| Inicio | Duración | En paralelo con | Estado | Encargo |\n|---|---|---|---|---|")
    for a in datos["agentes"]:
        print(f"| {mmss(a['ini_s'])} | {mmss(a['dur_s'])} | {a['paralelos']} | {'ok' if a['ok'] else 'error'} | {a['desc']} |")
    if not datos["agentes"]:
        print("| — | — | — | — | (no se lanzaron subagentes) |")
    print("\n## Herramientas más lentas\n\n| Duración | Herramienta | Detalle |\n|---|---|---|")
    for h in lentas:
        print(f"| {mmss(h['fin'] - h['ini'])} | {h['nombre']} | {h['desc'].replace('|', '/')} |")
    if datos["sin_terminar"]:
        print("\nSin terminar al cierre: " + "; ".join(datos["sin_terminar"]))


if __name__ == "__main__":
    main()
