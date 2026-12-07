#!/usr/bin/env python3
"""Open the HTML in headless Chrome and check that every block draws without errors.

Usage:  python3 -I verify_html.py FILE.html
Exits with code 1 if any block fails (it prints each error) or if there are overlapping texts
in the diagrams (a zone's title or sub over other text or over a node).
It needs Google Chrome (or CHROME=/path/to/binary). No internet needed (fonts have fallbacks).
"""
import os, re, shutil, subprocess, sys, tempfile, html
from pathlib import Path

CANDIDATES = [os.environ.get("CHROME", ""),
              "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              "/Applications/Chromium.app/Contents/MacOS/Chromium",
              shutil.which("google-chrome") or "", shutil.which("chromium") or ""]


def main():
    f = Path(sys.argv[1]).resolve()
    chrome = next((c for c in CANDIDATES if c and Path(c).exists()), None)
    if not chrome:
        sys.exit("Chrome not found; set CHROME=/path/to/binary.")
    with tempfile.TemporaryDirectory() as prof:
        out = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-first-run",
                              f"--user-data-dir={prof}", "--virtual-time-budget=20000",
                              "--dump-dom", f.as_uri()],
                             capture_output=True, text=True, timeout=120).stdout
    m = re.search(r"<body([^>]*)>", out)
    attrs = dict(re.findall(r'data-([\w-]+)="([^"]*)"', m.group(1) if m else ""))
    if attrs.get("ready") != "1":
        sys.exit("The HTML did not finish drawing (probably a JavaScript error: open it in the browser and check the console).")
    err = int(attrs.get("errors", 0))
    print(f"Blocks with errors: {err}")
    if err:
        for e in html.unescape(attrs.get("details", "")).split(" | "):
            print(" -", e)
    overlaps = [s for s in html.unescape(attrs.get("overlaps", "")).split(" | ") if s]
    print(f"Overlapping texts in diagrams: {len(overlaps)}")
    for s in overlaps:
        print(" -", s, "(shorten the text or change the zone or the grid node)")
    if err or overlaps:
        sys.exit(1)


if __name__ == "__main__":
    main()
