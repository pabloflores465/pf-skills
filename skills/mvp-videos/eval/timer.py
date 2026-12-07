#!/usr/bin/env python3
"""Times a skill session from session.jsonl (stream-json with "_t" per event).

Usage: python3 -I timer.py session.jsonl [--json]

Reports:
- total duration, turns and cost (if the final event has it);
- milestones: CONTRATO written, HTML verified (verify_html with 0 errors), implementation start,
  first test suite green, system startup, smoke;
- each subagent (Agent tool): start → end, duration and whether it ran in parallel with others;
- slowest tools.
"""
import json, re, sys
from pathlib import Path


def mmss(s):
    s = int(round(s)); return f"{s // 60}:{s % 60:02d}"


def main():
    path = Path(sys.argv[1]); as_json = "--json" in sys.argv
    events = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not events:
        sys.exit("Empty session")
    t0 = events[0]["_t"]; tf = events[-1]["_t"]
    open_tools, tools, milestones, final = {}, [], {}, None
    for ev in events:
        t = ev.get("_t", t0)
        if ev.get("parent_tool_use_id"):   # internal subagent messages: not timed here
            continue
        if ev.get("type") == "assistant":
            for c in ev.get("message", {}).get("content", []) or []:
                if c.get("type") == "tool_use":
                    inp = c.get("input", {}) or {}
                    desc = inp.get("description") or inp.get("command") or inp.get("file_path") or inp.get("skill") or ""
                    open_tools[c["id"]] = {"name": c["name"], "desc": str(desc)[:90], "start": t, "input": inp}
                    if c["name"] in ("Write", "Edit") and str(inp.get("file_path", "")).endswith("CONTRATO.md"):
                        milestones.setdefault("CONTRATO written", t)
        elif ev.get("type") == "user":
            for c in ev.get("message", {}).get("content", []) or []:
                if isinstance(c, dict) and c.get("type") == "tool_result" and c.get("tool_use_id") in open_tools:
                    h = open_tools.pop(c["tool_use_id"]); h["end"] = t
                    txt = c.get("content")
                    txt = " ".join(x.get("text", "") for x in txt if isinstance(x, dict)) if isinstance(txt, list) else str(txt or "")
                    h["ok"] = not c.get("is_error")
                    tools.append(h)
                    cmd = str(h["input"].get("command", ""))
                    if "verify_html" in cmd and re.search(r"Blocks with errors: 0", txt):
                        milestones.setdefault("HTML verified (first time)", t)
                    if h["name"] == "Artifact":
                        milestones.setdefault("HTML published", t)
                    if re.search(r"\b(pytest|unittest|vitest|npm test|go test)\b", cmd) and re.search(r"\b\d+ passed|OK\b|Tests:.*passed", txt) and not re.search(r"\bfailed\b|FAILED", txt):
                        milestones.setdefault("First suite green", t)
                    if "compose up" in cmd and h["ok"]:
                        milestones.setdefault("System up (compose up)", t)
                    if "smoke" in cmd and h["ok"] and not re.search(r"FAIL|ERROR|failed", txt):
                        milestones.setdefault("Smoke green", t)
                    if ".impl_start" in cmd:
                        milestones.setdefault("Implementation start", t)
        elif ev.get("type") == "result":
            final = ev
    agents = [h for h in tools if h["name"] in ("Agent", "Task")]
    for a in agents:
        a["parallel"] = sum(1 for b in agents if b is not a and b["start"] < a["end"] and a["start"] < b["end"])
    slow = sorted([h for h in tools if h["name"] not in ("Agent", "Task")], key=lambda h: h["end"] - h["start"], reverse=True)[:8]
    data = {"total_s": tf - t0, "turns": (final or {}).get("num_turns"), "cost_usd": (final or {}).get("total_cost_usd"),
            "milestones": {k: v - t0 for k, v in sorted(milestones.items(), key=lambda kv: kv[1])},
            "agents": [{"desc": a["desc"], "start_s": a["start"] - t0, "duration_s": a["end"] - a["start"], "parallel": a["parallel"], "ok": a["ok"]} for a in agents],
            "unfinished": [h["name"] + ": " + h["desc"] for h in open_tools.values()]}
    if as_json:
        print(json.dumps(data, ensure_ascii=False, indent=1)); return
    print(f"# Session timing\n\n- Total duration: **{mmss(data['total_s'])}**"
          + (f" · turns: {data['turns']}" if data['turns'] else "") + (f" · cost: US$ {data['cost_usd']:.2f}" if data['cost_usd'] else ""))
    print("\n## Milestones (from the start)\n\n| Milestone | Minute |\n|---|---|")
    for k, v in data["milestones"].items():
        print(f"| {k} | {mmss(v)} |")
    if "HTML verified (first time)" in data["milestones"] and "Implementation start" in data["milestones"]:
        d = data["milestones"]["Implementation start"] - data["milestones"]["HTML verified (first time)"]
        print(f"\nHTML before implementing: {'yes' if d >= 0 else 'NO'} ({mmss(abs(d))} apart)")
    print("\n## Subagents\n\n| Start | Duration | In parallel with | Status | Task |\n|---|---|---|---|---|")
    for a in data["agents"]:
        print(f"| {mmss(a['start_s'])} | {mmss(a['duration_s'])} | {a['parallel']} | {'ok' if a['ok'] else 'error'} | {a['desc']} |")
    if not data["agents"]:
        print("| — | — | — | — | (no subagents were launched) |")
    print("\n## Slowest tools\n\n| Duration | Tool | Detail |\n|---|---|---|")
    for h in slow:
        print(f"| {mmss(h['end'] - h['start'])} | {h['name']} | {h['desc'].replace('|', '/')} |")
    if data["unfinished"]:
        print("\nUnfinished at closing: " + "; ".join(data["unfinished"]))


if __name__ == "__main__":
    main()
