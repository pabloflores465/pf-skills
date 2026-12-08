#!/usr/bin/env node
// Checks a single-file HTML artifact the way a reader meets it: opens it in headless Chrome
// at desktop and phone widths, in light and dark, and reports what breaks.
//
// Reports: console and page errors, horizontal page overflow, elements past the viewport,
// broken images, empty links, buttons without an accessible name, and a missing ready signal.
// With --capture it also writes one screenshot per width and theme.
//
// Usage: node check_artifact.mjs FILE.html [--capture dir] [--width 1600] [--mobile 390]
// Exit codes: 0 clean, 1 issues, 2 usage or missing Chrome.
import { spawn } from "node:child_process";
import { existsSync, mkdirSync, mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { dirname, join, resolve } from "node:path";
import { pathToFileURL } from "node:url";

const args = process.argv.slice(2);
const opt = (k, d) => {
  const i = args.indexOf(k);
  return i >= 0 ? args[i + 1] : d;
};
const file = args.find((a) => !a.startsWith("--") && !/^\d+$/.test(a) && a !== opt("--capture"));
if (!file) {
  console.error("Usage: node check_artifact.mjs FILE.html [--capture dir] [--width 1600] [--mobile 390]");
  process.exit(2);
}

const DESKTOP = Number(opt("--width", 1600));
const MOBILE = Number(opt("--mobile", 390));
const SHOTS = opt("--capture");
const target = resolve(file);
if (!existsSync(target)) {
  console.error(`Not found: ${target}`);
  process.exit(2);
}

const candidates = [
  process.env.CHROME,
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
  "/Applications/Chromium.app/Contents/MacOS/Chromium",
  "/usr/bin/google-chrome",
  "/usr/bin/chromium",
  "/usr/bin/chromium-browser",
];
const chrome = candidates.find((c) => c && existsSync(c));
if (!chrome) {
  console.error("Chrome not found. Set CHROME=/path/to/chrome.");
  process.exit(2);
}

const port = 9400 + Math.floor(Math.random() * 500);
const profile = mkdtempSync(join(tmpdir(), "artifact-check-"));
const browser = spawn(
  chrome,
  [
    "--headless=new",
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${profile}`,
    "--hide-scrollbars",
    "--disable-gpu",
    "--no-first-run",
    "about:blank",
  ],
  { stdio: "ignore" },
);

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
let socket;
for (let i = 0; i < 80 && !socket; i++) {
  try {
    const list = await (await fetch(`http://127.0.0.1:${port}/json`)).json();
    const page = list.find((x) => x.type === "page");
    if (page) socket = new WebSocket(page.webSocketDebuggerUrl);
  } catch {}
  if (!socket) await sleep(200);
}
if (!socket) {
  console.error("Chrome did not expose a debugging port.");
  browser.kill();
  process.exit(2);
}
await new Promise((r) => (socket.onopen = r));

let id = 0;
const pending = new Map();
let errors = [];
socket.onmessage = (event) => {
  const msg = JSON.parse(event.data);
  if (msg.id && pending.has(msg.id)) {
    pending.get(msg.id)(msg.result || msg.error);
    pending.delete(msg.id);
  }
  if (msg.method === "Runtime.exceptionThrown") {
    const d = msg.params.exceptionDetails;
    errors.push((d.exception?.description || d.text || "exception").split("\n")[0].slice(0, 180));
  }
  if (msg.method === "Runtime.consoleAPICalled" && msg.params.type === "error") {
    errors.push(msg.params.args.map((a) => a.value ?? a.description).join(" ").slice(0, 180));
  }
};

const cmd = (method, params = {}) =>
  new Promise((r) => {
    const i = ++id;
    pending.set(i, r);
    socket.send(JSON.stringify({ id: i, method, params }));
  });
const evaluate = async (expression) => {
  const res = await cmd("Runtime.evaluate", { expression, awaitPromise: true, returnByValue: true });
  return res?.result?.value;
};

await cmd("Page.enable");
await cmd("Runtime.enable");

const audit = (vw) => `(() => {
  const issues = [];
  const root = document.documentElement;

  if (!document.querySelector('meta[name="viewport"]')) {
    issues.push("no viewport meta: phones lay the page out at ~980px and zoom out");
  }

  const overflow = root.scrollWidth - ${vw};
  if (overflow > 1) issues.push("horizontal overflow: " + overflow + "px beyond ${vw}px (document)");

  const scrollable = (el) => {
    for (let n = el.parentElement; n; n = n.parentElement) {
      const s = getComputedStyle(n);
      if (/(auto|scroll)/.test(s.overflowX)) return true;
    }
    return false;
  };
  const path = (el) => {
    const parts = [];
    for (let n = el; n && n.nodeType === 1 && parts.length < 4; n = n.parentElement) {
      let s = n.tagName.toLowerCase();
      if (n.id) s += "#" + n.id;
      else if (typeof n.className === "string" && n.className.trim()) s += "." + n.className.trim().split(/\\s+/)[0];
      parts.unshift(s);
    }
    return parts.join(" > ");
  };
  const past = [];
  for (const el of document.querySelectorAll("body *")) {
    const r = el.getBoundingClientRect();
    if (r.width > 0 && r.height > 0 && r.right > ${vw} + 1 && !scrollable(el) && !el.closest("svg") && !el.closest(".toggle")) {
      past.push(path(el));
      if (past.length >= 4) break;
    }
  }
  for (const p of past) issues.push("past the viewport: " + p);

  let broken = 0;
  for (const img of document.images) {
    if (img.complete && img.naturalWidth === 0) {
      broken++;
      if (broken <= 3) issues.push("broken image: " + (img.getAttribute("src") || "(no src)").slice(0, 80));
    }
  }
  for (const a of document.querySelectorAll("a")) {
    const href = (a.getAttribute("href") || "").trim();
    if (!href || href === "#") issues.push("link without a destination: " + (a.textContent || "").trim().slice(0, 40));
  }
  for (const b of document.querySelectorAll("button")) {
    const name = (b.getAttribute("aria-label") || b.textContent || "").trim();
    if (!name) issues.push("button without an accessible name");
  }
  if (document.body.dataset.ready !== "1") issues.push("artifact never signaled ready (body[data-ready])");
  if (!document.title || document.title === "Document") issues.push("missing or default <title>");
  return issues;
})()`;

const runs = [
  { theme: "light", width: DESKTOP },
  { theme: "dark", width: DESKTOP },
  { theme: "light", width: MOBILE },
  { theme: "dark", width: MOBILE },
];

if (SHOTS) mkdirSync(SHOTS, { recursive: true });
console.log(`File: ${target}`);
let total = 0;

for (const run of runs) {
  errors = [];
  await cmd("Emulation.setEmulatedMedia", {
    features: [{ name: "prefers-color-scheme", value: run.theme }],
  });
  await cmd("Emulation.setDeviceMetricsOverride", {
    width: run.width,
    height: run.width < 600 ? 844 : 1000,
    deviceScaleFactor: 1,
    mobile: run.width < 600,
  });
  await cmd("Page.navigate", { url: pathToFileURL(target).href });
  for (let i = 0; i < 32; i++) {
    await sleep(250);
    if (await evaluate("document.body && document.body.dataset.ready === '1'")) break;
  }
  await sleep(400);

  const issues = [...errors.map((e) => `console error: ${e}`), ...(((await evaluate(audit(run.width))) || []))];
  const label = `${run.theme.padEnd(5)} ${String(run.width).padStart(4)}px`;
  if (issues.length === 0) {
    console.log(`[${label}] ok`);
  } else {
    console.log(`[${label}] ${issues.length} issue${issues.length === 1 ? "" : "s"}`);
    for (const issue of issues) console.log(`  - ${issue}`);
  }
  total += issues.length;

  if (SHOTS) {
    const shot = await cmd("Page.captureScreenshot", { format: "png", captureBeyondViewport: false });
    if (shot?.data) {
      const out = join(SHOTS, `${run.theme}-${run.width}.png`);
      mkdirSync(dirname(out), { recursive: true });
      writeFileSync(out, Buffer.from(shot.data, "base64"));
    }
  }
}

browser.kill();
if (SHOTS) console.log(`Shots: ${resolve(SHOTS)}`);
console.log(total === 0 ? "0 issues" : `${total} issues`);
process.exit(total === 0 ? 0 : 1);
