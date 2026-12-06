#!/usr/bin/env node
// Capturas de revisión visual para el frontend del MVP (o cualquier página).
// Uso: node capturas.mjs URL CARPETA_SALIDA [--anchos 1440,390] [--temas dark,light] [--espera 3000] [--rutas "/,/vivo,/incidentes"]
//        [--storage '{"token":"eyJ…","rol":"admin"}']   ← guarda claves en localStorage antes de capturar (apps con login)
//        [--tramos 8]   ← máximo de capturas de 1600 px por página (sin tope si la URL es file://, p. ej. el HTML del sistema)
// Lanza Chrome sin interfaz, recorre cada ruta × ancho × tema, guarda PNG por tramos de 1600 px e informa:
//   - desborde horizontal (la página no debe ser más ancha que la ventana)
//   - errores de JavaScript y de consola
//   - textos cortados (elementos con scrollWidth > clientWidth sin overflow visible)
//   - valores crudos visibles: null, undefined, NaN, [object Object], Invalid Date, decimales largos (8,0799),
//     identificadores snake_case (otros_dispositivos) y rangos en notación de lista ([2, 8]); se ignora pre/code
//   - en escritorio (≥ 1000 px), contenedores que recortan su contenido (overflow auto/hidden), incluida la navegación
//     (en file://, el HTML del sistema, no se revisan ni esto ni los snake_case: ahí son legítimos)
//   - la ruta raíz (panel operativo) sin ninguna gráfica de serie (GraficaSerie)
//   - textos de un SVG encimados entre sí o que se salen del SVG (marcas del eje, «ahora», umbral)
//   - la fuente de texto declarada (--k-font-texto o la del body) que no cargó y cae a la del sistema
//   - iframes incrustados (el panel del simulador se enlaza, no se incrusta); su texto también se revisa
//   - factores sin etiqueta humana del kit («falta etiqueta: …»)
//   - la página que «se va para arriba» sola: baja al final, espera --salto ms (8000; 0 = no revisar) mientras llegan
//     datos en vivo y avisa si el scroll se movió sin que nadie lo tocara (anclaje de scroll, scrollIntoView, focus)
// Requiere Google Chrome (o CHROME=/ruta) y Node 22+ (WebSocket global).
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createServer } from 'node:net';

const args = process.argv.slice(2);
if (args.length < 2) { console.error('Uso: node capturas.mjs URL CARPETA [--anchos 1440,390] [--temas dark,light] [--espera 3000] [--rutas "/,/x"]'); process.exit(2); }
const [base, salida] = args;
const opt = k => { const i = args.indexOf('--' + k); return i > 0 ? args[i + 1] : null; };
const anchos = (opt('anchos') || '1440,390').split(',').map(Number);
const temas = (opt('temas') || 'dark,light').split(',');
const espera = +(opt('espera') || 3000);
const salto = +(opt('salto') ?? 8000);
const rutas = (opt('rutas') || '').split(',').filter(Boolean);
const storage = opt('storage') ? JSON.parse(opt('storage')) : null;
const esDoc = base.startsWith('file:');   // el HTML del sistema: muestra identificadores y tablas anchas a propósito
const maxTramos = opt('tramos') ? +opt('tramos') : (esDoc ? Infinity : 8);
const urls = rutas.length ? rutas.map(r => new URL(r, base).href) : [base];
mkdirSync(salida, { recursive: true });

const chrome = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => p && existsSync(p));
if (!chrome) { console.error('No encontré Chrome; define CHROME=/ruta/al/binario'); process.exit(2); }
const puerto = await new Promise(r => { const s = createServer(); s.listen(0, () => { const p = s.address().port; s.close(() => r(p)); }); });
const perfil = mkdtempSync(join(tmpdir(), 'capturas-'));
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', `--user-data-dir=${perfil}`, `--remote-debugging-port=${puerto}`, 'about:blank'], { stdio: 'ignore' });
const dormir = ms => new Promise(r => setTimeout(r, ms));
let objetivos; for (let i = 0; i < 60; i++) { try { objetivos = await (await fetch(`http://127.0.0.1:${puerto}/json`)).json(); if (objetivos.some(t => t.type === 'page')) break; } catch {} await dormir(200); }
const ws = new WebSocket(objetivos.find(t => t.type === 'page').webSocketDebuggerUrl);
let id = 0; const pend = {}; let registro = [];
ws.onmessage = m => { const d = JSON.parse(m.data);
  if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; }
  if (d.method === 'Runtime.exceptionThrown') registro.push('Excepción: ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text).split('\n')[0]);
  if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') registro.push('console.error: ' + d.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 200));
  if (d.method === 'Log.entryAdded' && d.params.entry.level === 'error' && !/favicon/.test(d.params.entry.url || '')) registro.push('Red/navegador: ' + d.params.entry.text.slice(0, 160) + (d.params.entry.url ? ' ← ' + d.params.entry.url : '')); };
await new Promise(r => ws.onopen = r);
const cdp = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = d => r(d.result); ws.send(JSON.stringify({ id: i, method, params })); });
await cdp('Runtime.enable'); await cdp('Page.enable'); await cdp('Log.enable');
if (storage) {   // sesión: escribe localStorage en el origen de la app antes de capturar
  await cdp('Page.navigate', { url: new URL('/', urls[0]).href }); await dormir(800);
  await cdp('Runtime.evaluate', { expression: `(${JSON.stringify(storage)} && Object.entries(${JSON.stringify(storage)}).forEach(([k, v]) => localStorage.setItem(k, typeof v === 'string' ? v : JSON.stringify(v))))` });
}

const revisar = `(() => { const W = innerWidth, desb = document.documentElement.scrollWidth - W;
  const cortados = [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e);
    return e.children.length === 0 && e.textContent.trim() && e.scrollWidth > e.clientWidth + 2 && cs.overflow !== 'visible' && cs.textOverflow !== 'ellipsis' && !e.closest('pre,code,.k-tabla-cont,[data-permitir-corte]'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ': "' + e.textContent.trim().slice(0, 40) + '"');
  const fuera = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > W + 1 && !e.closest('.k-tabla-cont,.k-nav,pre,[style*="overflow"]'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ' (' + Math.round(e.getBoundingClientRect().right) + 'px)');
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && !n.parentElement.closest('pre,code,kbd,script,style,svg title,[data-permitir-crudo]') && n.parentElement.offsetParent !== null ? 1 : 2 });
  let texto = ''; while (tw.nextNode()) texto += ' ' + tw.currentNode.nodeValue;
  const iframes = [...document.querySelectorAll('iframe')].map(f => { try { texto += ' ' + (f.contentDocument?.body?.innerText || ''); } catch {} return f.getAttribute('src') || '(sin src)'; });
  const svgMal = [];
  if (!${esDoc}) for (const svg of document.querySelectorAll('svg')) { const R = svg.getBoundingClientRect(); if (!R.width) continue;
    const ts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => [t.textContent.trim(), t.getBoundingClientRect()]).filter(([, r]) => r.width);
    ts.forEach(([a, r]) => { if (r.left < R.left - 2 || r.right > R.right + 2) svgMal.push('«' + a.slice(0, 20) + '» se sale del SVG'); });
    ts.forEach(([a, r], i) => ts.slice(i + 1).forEach(([b, q]) => { if (Math.min(r.right, q.right) - Math.max(r.left, q.left) > 2 && Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > 2) svgMal.push('«' + a.slice(0, 20) + '» encima de «' + b.slice(0, 20) + '»'); })); }
  const decl = (getComputedStyle(document.documentElement).getPropertyValue('--k-font-texto') || getComputedStyle(document.body).fontFamily).split(',')[0].trim().replace(/^["']|["']$/g, '');
  const genericas = ['system-ui', 'ui-sans-serif', 'ui-serif', 'ui-monospace', 'sans-serif', 'serif', 'monospace', '-apple-system', 'BlinkMacSystemFont', 'inherit', ''];
  const cv = document.createElement('canvas').getContext('2d'), ancho = f => { cv.font = '32px ' + f; return cv.measureText('Rápido 0123 mmmWWWiii').width; };
  const fuenteFalta = !${esDoc} && !genericas.includes(decl) && ['monospace', 'serif'].every(g => ancho('"' + decl + '", ' + g) === ancho(g)) ? decl : '';
  const sinEtiqueta = (texto.match(/falta etiqueta: [^ ]+/g) || []).slice(0, 4);
  const basura = [...new Set([...(texto.match(/(^|[^\\w])(null|undefined|NaN|\\[object Object\\]|Invalid Date)(?![\\w])/g) || []),
    ...(texto.match(/(^|[^\\w.,])(\\d+[.,]\\d{4,}|0[.,]\\d{3,})(?![\\d])/g) || []),
    ...(${esDoc} ? [] : texto.match(/(^|[^\\w@\\/.-])[a-z]+_[a-z0-9_]+(?![\\w@\\/.-])/g) || []),
    ...(texto.match(/\\[\\s*-?\\d+(?:[.,]\\d+)?\\s*[,;]\\s*-?\\d+(?:[.,]\\d+)?\\s*\\]/g) || [])].map(s => s.trim()))].slice(0, 8);
  const recortan = W < 1000 || ${esDoc} ? [] : [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e);
    return /auto|hidden|scroll/.test(cs.overflowX) && e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0 && !e.closest('pre,code,.k-tabla-cont,[data-permitir-corte]'); })
    .slice(0, 4).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ' (muestra ' + e.clientWidth + ' de ' + e.scrollWidth + ' px)');
  const series = document.querySelectorAll('.k-grafica svg, svg polyline, svg path[d*="L"]').length;
  return JSON.stringify({ alto: document.documentElement.scrollHeight, desborde: desb, cortados, fuera, basura, recortan, series, iframes, svgMal: [...new Set(svgMal)].slice(0, 6), fuenteFalta, sinEtiqueta }); })()`;

let problemas = 0;
for (const url of urls) for (const ancho of anchos) for (const tema of temas) {
  registro = [];
  await cdp('Emulation.setDeviceMetricsOverride', { width: ancho, height: 900, deviceScaleFactor: 1, mobile: ancho < 600 });
  await cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: tema }] });
  await cdp('Page.navigate', { url }); await dormir(espera);
  const r = JSON.parse((await cdp('Runtime.evaluate', { expression: revisar, returnByValue: true })).result.value);
  const nombre = `${new URL(url).pathname.replace(/\W+/g, '_').replace(/^_|_$/g, '') || 'inicio'}-${ancho}-${tema}`;
  const tramo = 1600, n = Math.min(maxTramos, Math.ceil(r.alto / tramo));
  for (let i = 0; i < n; i++) {
    const s = await cdp('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: i * tramo, width: ancho, height: Math.min(tramo, r.alto - i * tramo), scale: 1 } });
    writeFileSync(join(salida, `${nombre}-${i + 1}.png`), Buffer.from(s.data, 'base64'));
  }
  let saltos = [];   // solo con el primer tema: el salto no depende del tema y cada prueba tarda --salto ms
  if (salto > 0 && tema === temas[0] && r.alto > 1000) {
    const v = await cdp('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async () => {
      const se = document.scrollingElement, s = []; se.scrollTop = se.scrollHeight; await new Promise(r => setTimeout(r, 300));
      let p = se.scrollTop; const f = () => { if (Math.abs(se.scrollTop - p) > 20) s.push(Math.round(p) + '→' + Math.round(se.scrollTop) + ' px'); p = se.scrollTop; };
      addEventListener('scroll', f, true); await new Promise(r => setTimeout(r, ${salto})); removeEventListener('scroll', f, true); return s.slice(0, 4); })()` });
    saltos = v.result.value || [];
  }
  const avisos = [...(saltos.length ? [`la página se mueve sola (scroll ${saltos.join(', ')}) mientras llegan datos en vivo: usa html { overflow-anchor: none } (kit.css ya lo trae), no llames scrollIntoView/focus al actualizar y no reemplaces listas enteras por lotes parciales`] : []),
    ...(r.desborde > 1 ? [`desborde horizontal de ${r.desborde}px; se salen: ${r.fuera.join(', ')}`] : []),
    ...(r.cortados.length ? ['texto cortado: ' + r.cortados.join(' | ')] : []),
    ...(r.basura.length ? ['valores sin formatear visibles (no deben verse nunca; tradúcelos o redondéalos): ' + r.basura.join(', ')] : []),
    ...(r.recortan.length ? ['contenedor que recorta su contenido en escritorio (haz wrap o dale espacio): ' + r.recortan.join(' | ')] : []),
    ...(r.svgMal.length ? ['textos de gráfica encimados o fuera del SVG: ' + r.svgMal.join(' | ')] : []),
    ...(r.fuenteFalta ? [`la fuente «${r.fuenteFalta}» no cargó (cae a la del sistema): cárgala con <link> de Google Fonts en index.html o @fontsource, o declara una fuente del sistema`] : []),
    ...(!esDoc && r.iframes.length ? ['iframe incrustado en una pantalla del producto (' + r.iframes.join(', ') + '): el panel del simulador se enlaza en otra pestaña, no se incrusta'] : []),
    ...(r.sinEtiqueta.length ? ['factores sin etiqueta humana (completa el diccionario `etiquetas` de Factores): ' + r.sinEtiqueta.join(', ')] : []),
    ...(!base.startsWith('file:') && new URL(url).pathname === '/' && !r.series ? ['el panel operativo (/) no tiene ninguna gráfica de serie: agrega una GraficaSerie con datos reales (tendencia)'] : []),
    ...registro];
  problemas += avisos.length;
  console.log(`${avisos.length ? '✗' : '✓'} ${nombre}  (${n} capturas)${avisos.map(a => '\n    - ' + a).join('')}`);
}
ws.close(); proc.kill();
console.log(problemas ? `\n${problemas} problema(s). Revisa las capturas en ${salida} y corrige.` : `\nSin problemas automáticos. Igual mira las capturas en ${salida}.`);
process.exit(problemas ? 1 : 0);
