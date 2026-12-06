#!/usr/bin/env node
// Revisa el HTML de arquitectura como lo usaría una persona: abre cada capa, componente y frontera, recorre cada
// fase de la línea de tiempo, voltea las capas, abre cada paso de cada flujo y pasa por todas las pills.
// Informa: errores de JavaScript, bloques con error, textos encimados, pills sin descripción, desbordes en celular y una
// línea de tiempo que no se sienta bien (etiquetas descentradas, cursor que no se imanta o que tapa su etiqueta).
//
// Uso: node revisar_html.mjs ARCHIVO.html [--ancho 1600] [--movil 390] [--captura carpeta/]
// Sale con código 1 si encuentra algo. Necesita Google Chrome (o CHROME=/ruta) y Node 22+.
import { spawn } from 'node:child_process'; import { mkdtempSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os'; import { join, resolve } from 'node:path'; import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2); const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const archivo = args.find(a => !a.startsWith('--') && !/^\d+$/.test(a) && a !== opt('--captura'));
if (!archivo) { console.error('Uso: node revisar_html.mjs ARCHIVO.html [--ancho 1600] [--movil 390] [--captura dir]'); process.exit(2); }
const ANCHO = +opt('--ancho', 1600), MOVIL = +opt('--movil', 390), CAP = opt('--captura');
const chromes = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium', '/usr/bin/google-chrome', '/usr/bin/chromium'];
const bin = chromes.find(c => c && existsSync(c)); if (!bin) { console.error('No encontré Chrome; define CHROME=/ruta'); process.exit(2); }
const puerto = 9400 + Math.floor(Math.random() * 400);
const chrome = spawn(bin, ['--headless=new', `--remote-debugging-port=${puerto}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'rev-'))}`, '--hide-scrollbars', 'about:blank'], {stdio: 'ignore'});
const dormir = ms => new Promise(r => setTimeout(r, ms));
let ws; for (let k = 0; k < 60 && !ws; k++) { try { const l = await (await fetch(`http://127.0.0.1:${puerto}/json`)).json(); const p = l.find(x => x.type === 'page'); if (p) ws = new WebSocket(p.webSocketDebuggerUrl); } catch {} if (!ws) await dormir(250); }
await new Promise(r => ws.onopen = r); let id = 0; const pend = {}, jsErr = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id]; }
  if (m.method === 'Runtime.exceptionThrown') jsErr.push(m.params.exceptionDetails?.exception?.description?.split('\n')[0] || m.params.exceptionDetails?.text);
  if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') jsErr.push(m.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 200)); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({id: i, method, params})); });
const evalJs = async expr => (await cmd('Runtime.evaluate', {expression: expr, awaitPromise: true, returnByValue: true}))?.result?.value;
const url = pathToFileURL(resolve(archivo)).href;
const abrir = async (w, h, movil) => { await cmd('Emulation.setDeviceMetricsOverride', {width: w, height: h, deviceScaleFactor: 1, mobile: movil});
  await cmd('Page.navigate', {url}); for (let k = 0; k < 80; k++) { await dormir(250); if (await evalJs('document.body && document.body.dataset.listo')) break; } await dormir(600); };
await cmd('Page.enable'); await cmd('Runtime.enable');

// recorrido completo en escritorio
await abrir(ANCHO, 1000, false);
const base = await evalJs(`({errores: +document.body.dataset.errores || 0, detalle: document.body.dataset.detalle || '', solapes: document.body.dataset.solapes || ''})`);
const RECORRIDO = `(async()=>{ try {
const w=ms=>new Promise(z=>setTimeout(z,ms)); const inv={}, estados=[]; const clic=el=>el.dispatchEvent(new MouseEvent('click',{bubbles:true}));
const conFicha=el=>{for(let e=el;e&&e!==document.documentElement;e=e.parentElement||e.parentNode){ if(e.__tip||(e.style&&e.style.cursor==='help')||(e.getAttribute&&e.getAttribute('title'))) return true; if(e.matches&&e.matches('button, a, [role=button], [role=tab], label')) return true; } return false;};
const pastilla=el=>{ if(el.closest('.tip-idx')||!el.getClientRects().length) return false; if(el.tagName==='CODE'&&!el.classList.contains('card')) return false; if(el.closest('pre, .codigo, .err-bloque, .tabla-bd header')||el.tagName==='HEADER') return false;
  const cs=getComputedStyle(el), r=el.getBoundingClientRect(), t=(el.textContent||'').trim(); if(!t||t.length>48||r.height>34||r.height<10||el.children.length>3) return false;
  const bw=parseFloat(cs.borderTopWidth), br=parseFloat(cs.borderTopLeftRadius), bg=cs.backgroundColor, fondo=bg&&bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent';
  return r.width<=360 && !/^(H\d|P|LI|TD|TH|DIV)$/.test(el.tagName==='DIV'&&el.children.length?'DIV':'X') && ((bw>0&&br>=3)||(fondo&&br>=3)); };
const juntar=d=>{ document.querySelectorAll('body *:not(svg *)').forEach(el=>{ if(!pastilla(el)||[...el.children].some(pastilla)) return; const t=el.textContent.trim().replace(/\\s+/g,' ').slice(0,40);
  const k=t+' ['+(typeof el.className==='string'?el.className:'')+']'; const ok=conFicha(el); if(!inv[k]) inv[k]={ok,d}; if(ok) inv[k].ok=true; }); };
const geo=[]; const geom=fase=>{ document.querySelectorAll('section svg').forEach(svg=>{ if(!svg.querySelector('g.nodo')) return;
  const cajas=[...svg.querySelectorAll('g.nodo:not(.evo-oculto)')].map(g=>{ const c=g.querySelector('.caja'); return c?{id:g.dataset.id,t:g.getAttribute('aria-label'),b:c.getBBox()}:null; }).filter(Boolean);
  svg.querySelectorAll('g.arista[data-de]:not(.evo-oculto)').forEach(a=>{ const p=a.querySelector('path.l'); if(!p) return; let L=0; try{L=p.getTotalLength();}catch(e){} if(!L) return;
    for(const c of cajas){ if(c.id===a.dataset.de||c.id===a.dataset.a) continue; const b=c.b, m=5; let dentro=0;
      for(let k=1;k<40;k++){ const q=p.getPointAtLength(L*k/40); if(q.x>b.x+m&&q.x<b.x+b.width-m&&q.y>b.y+m&&q.y<b.y+b.height-m) dentro++; }
      if(dentro) geo.push((fase?'['+fase+'] ':'')+'la flecha '+a.dataset.de+'→'+a.dataset.a+' atraviesa «'+c.t+'»'); } });
  const zt=[...svg.querySelectorAll('.zt, .zs')].filter(e=>e.getClientRects().length&&!e.closest('.evo-oculto')&&!e.classList.contains('evo-vacia'));
  const cz=(a,b)=>Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x)>2&&Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y)>2;
  const mig=[...svg.querySelectorAll('.migra rect')].map(r=>[r.getBBox(), r.parentNode.querySelector('text')?.textContent||'migración']);
  svg.querySelectorAll('.frontera:not(.evo-oculto) .fr-tab').forEach(t=>{ const a=t.getBBox(), nom=t.parentNode.getAttribute('aria-label');
    mig.forEach(([b,tx])=>{ if(cz(a,b)) geo.push((fase?'['+fase+'] ':'')+'la etiqueta «'+tx+'» tapa la de la frontera «'+nom+'»'); });
    zt.forEach(z=>{ if(cz(a,z.getBBox())) geo.push((fase?'['+fase+'] ':'')+'la etiqueta de la frontera «'+nom+'» tapa «'+z.textContent+'»'); });
    cajas.forEach(c=>{ if(cz(a,c.b)) geo.push((fase?'['+fase+'] ':'')+'la etiqueta de la frontera «'+nom+'» tapa «'+c.t+'»'); }); });
  svg.querySelectorAll('.arista:not(.evo-oculto) .et').forEach(e=>{ const a=e.getBBox(); zt.forEach(z=>{ const b=z.getBBox(); if(Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x)>2&&Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y)>2) geo.push((fase?'['+fase+'] ':'')+'la etiqueta «'+e.textContent+'» tapa el título «'+z.textContent+'»'); }); }); }); };
juntar('página'); if(!document.querySelector('.evo-marcas button')) geom('');
const svgDe=sel=>[...document.querySelectorAll(sel)];
for(const z of svgDe('svg g.zona')){ clic(z); await w(200); juntar('capa'); estados.push('capa');
  for(const b of document.querySelectorAll('.det-arq .fl-tabs button')){ b.click(); await w(100); for(const p of document.querySelectorAll('.det-arq .fl-svg g.fl-n')){ clic(p); await w(50); juntar('paso de flujo'); estados.push('paso'); } }
  clic(z); await w(40);}
for(const n of svgDe('svg g.nodo')){ clic(n); await w(200); juntar('componente'); estados.push('componente'); clic(n); await w(40);}
for(const f of svgDe('svg g.frontera')){ clic(f); await w(260); juntar('frontera'); estados.push('frontera');
  for(const b of document.querySelectorAll('.fl-tabs button')){ b.click(); await w(100); for(const p of document.querySelectorAll('.fl-svg g.fl-n')){ clic(p); await w(50); juntar('paso de flujo'); estados.push('paso'); } } clic(f); await w(40);}
for(const b of document.querySelectorAll('.evo-marcas button')){ b.click(); await w(320); juntar('fase'); estados.push('fase'); geom(b.textContent.trim());
  for(const n of svgDe('svg g.nodo').filter(g=>!g.classList.contains('evo-oculto')).slice(0,60)){ clic(n); await w(90); juntar('componente en fase'); clic(n); await w(20);} }
for(const b of svgDe('svg g[role=button]').filter(b=>!b.matches('g.zona,g.nodo,g.frontera'))){ clic(b); await w(350); juntar('capa volteada'); estados.push('volteo'); }
const sin=Object.entries(inv).filter(([k,v])=>!v.ok).map(([k,v])=>k+' (en '+v.d+')');
return {estados: estados.length, pills: Object.keys(inv).length, sin, geo:[...new Set(geo)], errores: +document.body.dataset.errores||0};
} catch(e) { return {fallo: String(e.stack||e)}; } })()`;
const rec = await evalJs(RECORRIDO);

// línea de tiempo: cada parada con su etiqueta centrada debajo, el cursor se imanta a la parada (clic y arrastre real) y no tapa la etiqueta
const linea = [];
if (await evalJs(`!!document.querySelector('.evo')`)) {
  if (await evalJs(`!!document.querySelector('.evo input[type=range]')`)) linea.push('la línea de tiempo usa un input range nativo: usa el riel de la plantilla');
  const medir = `(()=>{ const r=document.querySelector('.evo-riel'); if(!r) return null; const th=r.querySelector('.r-thumb').getBoundingClientRect(), i=+r.getAttribute('aria-valuenow');
    const bs=[...r.querySelectorAll('.evo-marcas button')], c=e=>{const q=e.getBoundingClientRect(); return {x:q.x+q.width/2, y:q.y+q.height/2, t:q.top, b:q.bottom};};
    return {i, n: bs.length, th: {x: th.x+th.width/2, b: th.bottom}, paradas: bs.map(b=>({et: b.textContent.trim(), dot: c(b.querySelector('i')), lab: c(b.querySelector('span'))}))}; })()`;
  const m0 = await evalJs(medir);
  if (!m0) linea.push('no encontré el riel de la línea de tiempo (.evo-riel)');
  else {
    m0.paradas.forEach(p => { if (Math.abs(p.dot.x - p.lab.x) > 1.5) linea.push(`la etiqueta «${p.et}» no queda centrada bajo su parada (${Math.round(p.lab.x - p.dot.x)} px)`); });
    for (let k = 0; k < m0.n; k++) { await evalJs(`(()=>{document.querySelector('.evo-riel').scrollIntoView({block:'center'}); document.querySelectorAll('.evo-marcas button')[${k}].click(); return 1})()`); await dormir(700);
      const m = await evalJs(medir), p = m.paradas[k];
      if (m.i !== k) linea.push(`clic en «${p.et}» dejó la fase ${m.i}`);
      if (Math.abs(m.th.x - p.dot.x) > 2) linea.push(`en «${p.et}» el cursor no queda sobre su parada (${Math.round(m.th.x - p.dot.x)} px)`);
      if (m.th.b > p.lab.t + 1) linea.push(`en «${p.et}» el cursor tapa la etiqueta`); }
    // sin parpadeo al cambiar de fase: justo después del clic (antes de que corran las transiciones), lo que no se ve ni en la fase
    // de origen ni en la de destino debe seguir invisible (un mapa redibujado por "cambios" no puede nacer mostrando todo)
    const parpadeo = await evalJs(`(async()=>{ const w=ms=>new Promise(z=>setTimeout(z,ms)); const bs=()=>document.querySelectorAll('.evo-marcas button'), n=bs().length, malos=new Set();
      const vis=()=>new Set([...document.querySelectorAll('section svg g.nodo[data-id]')].filter(g=>!g.classList.contains('evo-oculto')).map(g=>g.dataset.id));
      const op=()=>Object.fromEntries([...document.querySelectorAll('section svg g.nodo[data-id]')].map(g=>[g.dataset.id, +getComputedStyle(g).opacity]));
      for (const [a,b] of [[n-1,Math.floor(n/2)],[0,n-1],[n-1,0],[1,n-2]]) { bs()[a].click(); await w(800); const va=vis(); bs()[b].click(); const o=op(); await w(800); const vb=vis();
        for (const [id,v] of Object.entries(o)) if (v>.05 && !va.has(id) && !vb.has(id)) malos.add(bs()[b].textContent.trim()+': '+id); }
      return [...malos]; })()`);
    parpadeo.forEach(x => linea.push('parpadea al cambiar de fase (aparece un instante algo que no está ni antes ni después) → ' + x));
    // arrastre real con el ratón hasta el 60 % del riel: al soltar debe quedar en la parada más cercana
    const r = await evalJs(`(()=>{const e=document.querySelector('.evo-riel'); e.scrollIntoView({block:'center'}); const q=e.getBoundingClientRect(), t=e.querySelector('.r-thumb').getBoundingClientRect(); return {x:q.x,w:q.width,tx:t.x+t.width/2,ty:t.y+t.height/2};})()`);
    const ev = (type, x) => cmd('Input.dispatchMouseEvent', {type, x, y: r.ty, button: 'left', buttons: type === 'mouseReleased' ? 0 : 1, clickCount: 1});
    const xf = r.x + r.w * .6; await ev('mousePressed', r.tx); for (let k = 1; k <= 10; k++) { await ev('mouseMoved', r.tx + (xf - r.tx) * k / 10); await dormir(25); } await ev('mouseReleased', xf); await dormir(700);
    const m = await evalJs(medir), cerca = m.paradas.reduce((a, p, k) => Math.abs(p.dot.x - xf) < Math.abs(m.paradas[a].dot.x - xf) ? k : a, 0);
    if (m.i !== cerca) linea.push(`al arrastrar y soltar quedó en la fase ${m.i}, no en la parada más cercana (${cerca})`);
    if (Math.abs(m.th.x - m.paradas[m.i].dot.x) > 2) linea.push('al soltar, el cursor no se imanta a su parada'); } }
if (CAP) { mkdirSync(CAP, {recursive: true}); await abrir(ANCHO, 1000, false); await evalJs(`(()=>{const m=document.querySelector('section .lienzo'); if(m) m.scrollIntoView({block:'start'}); return 1})()`); await dormir(400); writeFileSync(join(CAP, 'escritorio.png'), Buffer.from((await cmd('Page.captureScreenshot', {format: 'png'})).data, 'base64')); }

// celular: sin scroll horizontal, también con un detalle abierto
await abrir(MOVIL, 800, true);
const movil = await evalJs(`(async()=>{ const w=ms=>new Promise(z=>setTimeout(z,ms)); const des=[]; const mide=q=>{ if(document.documentElement.scrollWidth>innerWidth+1) des.push(q+': la página mide '+document.documentElement.scrollWidth+' px de ancho'); };
  mide('reposo'); document.querySelectorAll('section svg').forEach(s=>{ if(!s.querySelector('g.nodo')) return; const vb=s.viewBox.baseVal; if(!vb||!vb.width) return; const e=s.getBoundingClientRect().width/vb.width; if(e<.7) des.push('el mapa se ve al '+Math.round(e*100)+' % de su tamaño (letras de unos '+Math.round(e*12)+' px)'); });
  const n=document.querySelector('svg g.nodo'); if(n){ n.dispatchEvent(new MouseEvent('click',{bubbles:true})); await w(500); mide('con un componente abierto'); }
  return des; })()`);
if (CAP) await evalJs(`(()=>{const d=document.querySelector('.det-arq'); if(d&&d.children.length) d.scrollIntoView({block:'start'}); return 1})()`), await dormir(300);
if (CAP) writeFileSync(join(CAP, 'movil.png'), Buffer.from((await cmd('Page.captureScreenshot', {format: 'png'})).data, 'base64'));
ws.close(); chrome.kill();

const problemas = [];
if (base?.errores) problemas.push(`Bloques con error: ${base.errores} → ${base.detalle}`);
if (base?.solapes) problemas.push(...base.solapes.split(' | ').filter(Boolean).map(s => 'Texto encimado: ' + s));
if (rec?.fallo) problemas.push('El recorrido falló: ' + rec.fallo);
(rec?.sin || []).forEach(s => problemas.push('Pill sin descripción: ' + s));
(rec?.geo || []).forEach(s => problemas.push('Geometría: ' + s));
if (rec?.errores > (base?.errores || 0)) problemas.push(`Aparecieron bloques con error al interactuar (${rec.errores})`);
[...new Set(jsErr)].forEach(e => problemas.push('Error de JavaScript: ' + e));
(movil || []).forEach(m => problemas.push('Celular: ' + m));
linea.forEach(m => problemas.push('Línea de tiempo: ' + m));
console.log(`Estados recorridos: ${rec?.estados ?? 0} · pills revisadas: ${rec?.pills ?? 0}`);
console.log(problemas.length ? 'PROBLEMAS:\n- ' + problemas.join('\n- ') : 'Sin problemas: 0 errores, 0 textos encimados, todas las pills con descripción, sin desborde en celular.');
process.exit(problemas.length ? 1 : 0);
