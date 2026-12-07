#!/usr/bin/env node
// Exporta cada diagrama del HTML de arquitectura (mapas, topología de red, UML, estados, ER) como PNG,
// para usarlos como figuras del business case.
// Uso: node exportar_diagramas.mjs OUT/docs/arquitectura.html OUT/business-case/img [--ancho 1400] [--tema light]
// Escribe diagrama-NN-<titulo>.png y diagramas.json ([{archivo, titulo, seccion, tipo}]).
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';
import { createServer } from 'node:net';
import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2);
if (args.length < 2) { console.error('Uso: node exportar_diagramas.mjs ARCHIVO.html CARPETA [--ancho 1400] [--tema light]'); process.exit(2); }
const opt = k => { const i = args.indexOf('--' + k); return i > 0 ? args[i + 1] : null; };
const [html, salida] = args; const ancho = +(opt('ancho') || 1400); const tema = opt('tema') || 'light';
mkdirSync(salida, { recursive: true });
const chrome = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => p && existsSync(p));
if (!chrome) { console.error('No encontré Chrome; define CHROME=/ruta'); process.exit(2); }
const puerto = await new Promise(r => { const s = createServer(); s.listen(0, () => { const p = s.address().port; s.close(() => r(p)); }); });
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', `--user-data-dir=${mkdtempSync(join(tmpdir(), 'diag-'))}`, `--remote-debugging-port=${puerto}`, 'about:blank'], { stdio: 'ignore' });
const dormir = ms => new Promise(r => setTimeout(r, ms));
let obj; for (let i = 0; i < 60; i++) { try { obj = await (await fetch(`http://127.0.0.1:${puerto}/json`)).json(); if (obj.some(t => t.type === 'page')) break; } catch {} await dormir(200); }
const ws = new WebSocket(obj.find(t => t.type === 'page').webSocketDebuggerUrl); let id = 0; const pend = {};
ws.onmessage = m => { const d = JSON.parse(m.data); if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; } };
await new Promise(r => ws.onopen = r);
const cdp = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = d => r(d.result); ws.send(JSON.stringify({ id: i, method, params })); });
await cdp('Page.enable'); await cdp('Runtime.enable');
await cdp('Emulation.setDeviceMetricsOverride', { width: ancho, height: 1000, deviceScaleFactor: 2, mobile: false });
await cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: tema }, { name: 'prefers-reduced-motion', value: 'reduce' }] });
await cdp('Page.navigate', { url: pathToFileURL(resolve(html)).href });
for (let i = 0; i < 60; i++) { await dormir(500); const r = await cdp('Runtime.evaluate', { expression: 'document.body && document.body.dataset.listo', returnByValue: true }); if (r.result.value === '1') break; }
await dormir(800);
// cada panel con un diagrama: el lienzo (svg) más su título; se ocultan fichas, código y botones
const lista = (await cdp('Runtime.evaluate', { returnByValue: true, expression: `(() => {
  document.querySelectorAll('.ficha-grid,.uml-src,.mini,header.barra,.flujo-det,.flujos,.desc-bloque,.herr .pill,.k-num').forEach(e => e.style.display = 'none'); document.querySelectorAll('.ruta-on').forEach(e => e.classList.remove('ruta-on')); document.querySelectorAll('circle.paquete').forEach(e => e.remove());   // figura limpia: sin botones, descripciones ni etiquetas de la interfaz
  const out = []; document.querySelectorAll('.panel').forEach((p, i) => { const svg = p.querySelector('.lienzo svg, .uml-lienzo svg, .er'); if (!svg) return;
    const t = (p.querySelector('.herr .t')?.textContent || 'Diagrama').trim(), sec = p.closest('section')?.id || '';
    const tipo = p.querySelector('.uml-lienzo') ? 'uml' : p.querySelector('.er') ? 'er' : 'mapa';
    p.setAttribute('data-exp', i); out.push({i, t, sec, tipo}); });
  return out; })()` })).result.value;
const meta = []; let n = 0;
for (const d of lista) {
  const r = (await cdp('Runtime.evaluate', { returnByValue: true, expression: `(() => { const p = document.querySelector('[data-exp="${d.i}"]'); p.scrollIntoView({block: 'start'});
    const b = p.getBoundingClientRect(); return {x: b.left + scrollX, y: b.top + scrollY, w: b.width, h: b.height}; })()` })).result.value;
  await dormir(250);
  const s = await cdp('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: r.x, y: r.y, width: r.w, height: r.h, scale: 1 } });
  const slug = d.t.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '').slice(0, 50);
  const archivo = `diagrama-${String(++n).padStart(2, '0')}-${slug}.png`;
  writeFileSync(join(salida, archivo), Buffer.from(s.data, 'base64'));
  meta.push({ archivo, titulo: d.t, seccion: d.sec, tipo: d.tipo });
  console.log(`✓ ${archivo}  (${d.sec} · ${d.tipo})`);
}
writeFileSync(join(salida, 'diagramas.json'), JSON.stringify(meta, null, 1));
ws.close(); proc.kill();
console.log(`${meta.length} diagramas en ${salida}`);
