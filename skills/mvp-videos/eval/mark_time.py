#!/usr/bin/env python3
"""Reads the `claude -p` stream-json from stdin and adds the arrival time to each event ("_t", epoch)."""
import json, sys, time

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    try:
        ev = json.loads(line)
    except json.JSONDecodeError:
        ev = {"type": "raw_text", "text": line}
    ev["_t"] = round(time.time(), 3)
    sys.stdout.write(json.dumps(ev, ensure_ascii=False) + "\n")
    sys.stdout.flush()
