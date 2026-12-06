#!/usr/bin/env python3
"""Lee el stream-json de `claude -p` por stdin y agrega a cada evento la hora de llegada ("_t", epoch)."""
import json, sys, time

for linea in sys.stdin:
    linea = linea.strip()
    if not linea:
        continue
    try:
        ev = json.loads(linea)
    except json.JSONDecodeError:
        ev = {"type": "texto_crudo", "texto": linea}
    ev["_t"] = round(time.time(), 3)
    sys.stdout.write(json.dumps(ev, ensure_ascii=False) + "\n")
    sys.stdout.flush()
