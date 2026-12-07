#!/usr/bin/env node
// Exports each diagram from the architecture HTML (maps, network topology, UML, states, ER) as PNG,
// to use them as figures in the business case.
// Usage: node export_diagrams.mjs OUT/docs/architecture.html OUT/business-case/img [--width 1400] [--theme light]
// Writes diagram-NN-<titulo>.png and diagrams.json ([{file, title, section, type}]).
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { createServer } from 'node:net';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
if (args.length < 2) { console.error('Usage: node export_diagrams.mjs FILE.html FOLDER [--width 1400] [--theme light]'); process.exit(2); }
const opt = k => { const i = args.indexOf('--' + k); return i > 0 ? args[i + 1] : null; };
const [html, outDir] = args; const width = +(opt('width') || 1400); const theme = opt('theme') || 'light';
mkdirSync(outDir, { recursive: true });
const chrome = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => p && existsSync(p));
if (!chrome) { console.error('Chrome not found; set CHROME=/path'); process.exit(2); }
const puerto = await new Promise(r => { const s = createServer(); s.listen(0, () => { const p = s.address().port; s.close(() => r(p)); }); });
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'diag-'))}`, `--remote-debugging-port=${puerto}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let obj; for (let i = 0; i < 60; i++) { try { obj = await (await fetch(`http://127.0.0.1:${puerto}/json`)).json(); if (obj.some(t => t.type === 'page')) break; } catch {} await sleep(200); }
const ws = new WebSocket(obj.find(t => t.type === 'page').webSocketDebuggerUrl); let id = 0; const pend = {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; } };
await new Promise(r => ws.onopen = r);
const cdp = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = d => r(d.result); ws.send(JSON.stringify({ id: i, method, params })); });
await cdp('Page.enable'); await cdp('Runtime.enable');
await cdp('Emulation.setDeviceMetricsOverride', { width: width, height: 1000, deviceScaleFactor: 2, mobile: false });
await cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: theme }, { name: 'prefers-reduced-motion', value: 'reduce' }] });
await cdp('Page.navigate', { url: pathToFileURL(resolve(html)).href });
for (let i = 0; i < 60; i++) { await sleep(500); const r = await cdp('Runtime.evaluate', { expression: 'document.body && document.body.dataset.listo', returnByValue: true }); if (r.result.value === '1') break; }
await sleep(800);
// each panel with a diagram: the canvas (svg) plus its title; cards, code and buttons are hidden
const lista = (await cdp('Runtime.evaluate', { returnByValue: true, expression: `(() => {
  document.querySelectorAll('.ficha-grid,.uml-src,.mini,header.barra,.flujo-det,.flujos,.desc-bloque,.herr .pill,.k-num').forEach(e => e.style.display = 'none'); document.querySelectorAll('.ruta-on').forEach(e => e.classList.remove('ruta-on')); document.querySelectorAll('circle.paquete').forEach(e => e.remove());   // clean figure: no buttons, descriptions or interface labels
  const out = []; document.querySelectorAll('.panel').forEach((p, i) => { const svg = p.querySelector('.lienzo svg, .uml-lienzo svg, .er'); if (!svg) return;
    const t = (p.querySelector('.herr .t')?.textContent || 'Diagrama').trim(), sec = p.closest('section')?.id || '';
    const tipo = p.querySelector('.uml-lienzo') ? 'uml' : p.querySelector('.er') ? 'er' : 'mapa';
    p.setAttribute('data-exp', i); out.push({i, t, sec, tipo}); });
  return out; })()` })).result.value;
const meta = []; let n = 0;
for (const d of lista) {
  const r = (await cdp('Runtime.evaluate', { returnByValue: true, expression: `(() => { const p = document.querySelector('[data-exp="${d.i}"]'); p.scrollIntoView({block: 'start'});
    const b = p.getBoundingClientRect(); return {x: b.left + scrollX, y: b.top + scrollY, w: b.width, h: b.height}; })()` })).result.value;
  await sleep(250);
  const s = await cdp('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h, scale: 1 } });
  const slug = d.t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50);
  const file = `diagram-${String(++n).padStart(2, '0')}-${slug}.png`;
  writeFileSync(join(outDir, file), Buffer.from(s.data, 'base64'));
  meta.push({ file, title: d.t, section: d.sec, type: d.tipo });
  console.log(`✓ ${file}  (${d.sec} · ${d.tipo})`);
}
writeFileSync(join(outDir, 'diagrams.json'), JSON.stringify(meta, null, 1));
ws.close(); proc.kill();
console.log(`${meta.length} diagrams in ${outDir}`);
