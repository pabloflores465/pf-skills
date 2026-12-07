#!/usr/bin/env node
// Reviews the architecture HTML the way a person would: opens every layer, component and boundary, walks every
// stage of the timeline, flips the layers, opens every step of every flow and goes through all the pills.
// Reports: JavaScript errors, blocks with errors, overlapping texts, pills without a description, mobile overflow and a
// timeline that does not feel right (off-center labels, a cursor that does not snap or that covers its label).
//
// Usage: node check_html.mjs FILE.html [--width 1600] [--mobile 390] [--capture folder/]
// Exits with code 1 if it finds something. Needs Google Chrome (or CHROME=/path) and Node 22+.
import { spawn } from 'node:child_process'; import { mkdtempSync, writeFileSync, mkdirSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os'; import { join, resolve } from 'node:path'; import { pathToFileURL } from 'node:url';

const args = process.argv.slice(2); const opt = (k, d) => { const i = args.indexOf(k); return i >= 0 ? args[i + 1] : d; };
const file = args.find(a => !a.startsWith('--') && !/^\d+$/.test(a) && a !== opt('--capture'));
if (!file) { console.error('Usage: node check_html.mjs FILE.html [--width 1600] [--mobile 390] [--capture dir]'); process.exit(2); }
const WIDTH = +opt('--width', 1600), MOBILE = +opt('--mobile', 390), OUT = opt('--capture');
const chromes = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium', '/usr/bin/google-chrome', '/usr/bin/chromium'];
const bin = chromes.find(c => c && existsSync(c)); if (!bin) { console.error('Chrome not found; set CHROME=/path'); process.exit(2); }
const port = 9400 + Math.floor(Math.random() * 400);
const chrome = spawn(bin, ['--headless=new', `--remote-debugging-port=${port}`, `--user-data-dir=${mkdtempSync(join(tmpdir(), 'rev-'))}`, '--hide-scrollbars', 'about:blank'], {stdio: 'ignore'});
const sleep = ms => new Promise(r => setTimeout(r, ms));
let ws; for (let k = 0; k < 60 && !ws; k++) { try { const l = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); const p = l.find(x => x.type === 'page'); if (p) ws = new WebSocket(p.webSocketDebuggerUrl); } catch {} if (!ws) await sleep(250); }
await new Promise(r => ws.onopen = r); let id = 0; const pend = {}, jsErrors = [];
ws.onmessage = e => { const m = JSON.parse(e.data); if (m.id && pend[m.id]) { pend[m.id](m.result || m.error); delete pend[m.id]; }
  if (m.method === 'Runtime.exceptionThrown') jsErrors.push(m.params.exceptionDetails?.exception?.description?.split('\n')[0] || m.params.exceptionDetails?.text);
  if (m.method === 'Runtime.consoleAPICalled' && m.params.type === 'error') jsErrors.push(m.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 200)); };
const cmd = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = r; ws.send(JSON.stringify({id: i, method, params})); });
const evalJs = async expr => (await cmd('Runtime.evaluate', {expression: expr, awaitPromise: true, returnByValue: true}))?.result?.value;
const url = pathToFileURL(resolve(file)).href;
const openPage = async (w, h, mobile) => { await cmd('Emulation.setDeviceMetricsOverride', {width: w, height: h, deviceScaleFactor: 1, mobile});
  await cmd('Page.navigate', {url}); for (let k = 0; k < 80; k++) { await sleep(250); if (await evalJs('document.body && document.body.dataset.ready')) break; } await sleep(600); };
await cmd('Page.enable'); await cmd('Runtime.enable');

// full walk on desktop
await openPage(WIDTH, 1000, false);
const initial = await evalJs(`({errors: +document.body.dataset.errors || 0, details: document.body.dataset.details || '', overlaps: document.body.dataset.overlaps || ''})`);
const WALK = `(async()=>{ try {
const w=ms=>new Promise(z=>setTimeout(z,ms)); const inventory={}, states=[]; const click=el=>el.dispatchEvent(new MouseEvent('click',{bubbles:true}));
const hasInfo=el=>{for(let e=el;e&&e!==document.documentElement;e=e.parentElement||e.parentNode){ if(e.__tip||(e.style&&e.style.cursor==='help')||(e.getAttribute&&e.getAttribute('title'))) return true; if(e.matches&&e.matches('button, a, [role=button], [role=tab], label')) return true; } return false;};
const isPill=el=>{ if(el.closest('.tip-idx')||!el.getClientRects().length) return false; if(el.tagName==='CODE'&&!el.classList.contains('card')) return false; if(el.closest('pre, .codigo, .err-bloque, .tabla-bd header')||el.tagName==='HEADER') return false;
  const cs=getComputedStyle(el), r=el.getBoundingClientRect(), t=(el.textContent||'').trim(); if(!t||t.length>48||r.height>34||r.height<10||el.children.length>3) return false;
  const bw=parseFloat(cs.borderTopWidth), br=parseFloat(cs.borderTopLeftRadius), bg=cs.backgroundColor, bgOn=bg&&bg!=='rgba(0, 0, 0, 0)'&&bg!=='transparent';
  return r.width<=360 && !/^(H\d|P|LI|TD|TH|DIV)$/.test(el.tagName==='DIV'&&el.children.length?'DIV':'X') && ((bw>0&&br>=3)||(bgOn&&br>=3)); };
const collect=where=>{ document.querySelectorAll('body *:not(svg *)').forEach(el=>{ if(!isPill(el)||[...el.children].some(isPill)) return; const t=el.textContent.trim().replace(/\\s+/g,' ').slice(0,40);
  const k=t+' ['+(typeof el.className==='string'?el.className:'')+']'; const ok=hasInfo(el); if(!inventory[k]) inventory[k]={ok,where}; if(ok) inventory[k].ok=true; }); };
const geometry=[]; const checkGeometry=stage=>{ document.querySelectorAll('section svg').forEach(svg=>{ if(!svg.querySelector('g.nodo')) return;
  const boxes=[...svg.querySelectorAll('g.nodo:not(.evo-oculto)')].map(g=>{ const c=g.querySelector('.caja'); return c?{id:g.dataset.id,t:g.getAttribute('aria-label'),b:c.getBBox()}:null; }).filter(Boolean);
  svg.querySelectorAll('g.arista[data-de]:not(.evo-oculto)').forEach(a=>{ const p=a.querySelector('path.l'); if(!p) return; let L=0; try{L=p.getTotalLength();}catch(e){} if(!L) return;
    for(const c of boxes){ if(c.id===a.dataset.de||c.id===a.dataset.a) continue; const b=c.b, m=5; let inside=0;
      for(let k=1;k<40;k++){ const q=p.getPointAtLength(L*k/40); if(q.x>b.x+m&&q.x<b.x+b.width-m&&q.y>b.y+m&&q.y<b.y+b.height-m) inside++; }
      if(inside) geometry.push((stage?'['+stage+'] ':'')+'the arrow '+a.dataset.de+'→'+a.dataset.a+' crosses «'+c.t+'»'); } });
  const zt=[...svg.querySelectorAll('.zt, .zs')].filter(e=>e.getClientRects().length&&!e.closest('.evo-oculto')&&!e.classList.contains('evo-vacia'));
  const overlapsRect=(a,b)=>Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x)>2&&Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y)>2;
  const migrations=[...svg.querySelectorAll('.migra rect')].map(r=>[r.getBBox(), r.parentNode.querySelector('text')?.textContent||'migration']);
  svg.querySelectorAll('.frontera:not(.evo-oculto) .fr-tab').forEach(t=>{ const a=t.getBBox(), name=t.parentNode.getAttribute('aria-label');
    migrations.forEach(([b,tx])=>{ if(overlapsRect(a,b)) geometry.push((stage?'['+stage+'] ':'')+'the label «'+tx+'» covers the boundary «'+name+'»'); });
    zt.forEach(z=>{ if(overlapsRect(a,z.getBBox())) geometry.push((stage?'['+stage+'] ':'')+'the boundary label «'+name+'» covers «'+z.textContent+'»'); });
    boxes.forEach(c=>{ if(overlapsRect(a,c.b)) geometry.push((stage?'['+stage+'] ':'')+'the boundary label «'+name+'» covers «'+c.t+'»'); }); });
  svg.querySelectorAll('.arista:not(.evo-oculto) .et').forEach(e=>{ const a=e.getBBox(); zt.forEach(z=>{ const b=z.getBBox(); if(Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x)>2&&Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y)>2) geometry.push((stage?'['+stage+'] ':'')+'the label «'+e.textContent+'» covers the title «'+z.textContent+'»'); }); }); }); };
collect('page'); if(!document.querySelector('.evo-marcas button')) checkGeometry('');
const svgNodes=sel=>[...document.querySelectorAll(sel)];
for(const z of svgNodes('svg g.zona')){ click(z); await w(200); collect('layer'); states.push('layer');
  for(const b of document.querySelectorAll('.det-arq .fl-tabs button')){ b.click(); await w(100); for(const p of document.querySelectorAll('.det-arq .fl-svg g.fl-n')){ click(p); await w(50); collect('flow step'); states.push('step'); } }
  click(z); await w(40);}
for(const n of svgNodes('svg g.nodo')){ click(n); await w(200); collect('component'); states.push('component'); click(n); await w(40);}
for(const f of svgNodes('svg g.frontera')){ click(f); await w(260); collect('boundary'); states.push('boundary');
  for(const b of document.querySelectorAll('.fl-tabs button')){ b.click(); await w(100); for(const p of document.querySelectorAll('.fl-svg g.fl-n')){ click(p); await w(50); collect('flow step'); states.push('step'); } } click(f); await w(40);}
for(const b of document.querySelectorAll('.evo-marcas button')){ b.click(); await w(320); collect('stage'); states.push('stage'); checkGeometry(b.textContent.trim());
  for(const n of svgNodes('svg g.nodo').filter(g=>!g.classList.contains('evo-oculto')).slice(0,60)){ click(n); await w(90); collect('component in stage'); click(n); await w(20);} }
for(const b of svgNodes('svg g[role=button]').filter(b=>!b.matches('g.zona,g.nodo,g.frontera'))){ click(b); await w(350); collect('flipped layer'); states.push('flip'); }
const missing=Object.entries(inventory).filter(([k,v])=>!v.ok).map(([k,v])=>k+' (in '+v.where+')');
return {states: states.length, pills: Object.keys(inventory).length, missing, geometry:[...new Set(geometry)], errors: +document.body.dataset.errors||0};
} catch(e) { return {failure: String(e.stack||e)}; } })()`;
const walk = await evalJs(WALK);

// timeline: each stop with its label centered below, the cursor snaps to the stop (real click and drag) and does not cover the label
const timeline = [];
if (await evalJs(`!!document.querySelector('.evo')`)) {
  if (await evalJs(`!!document.querySelector('.evo input[type=range]')`)) timeline.push('the timeline uses a native range input: use the template rail');
  const measure = `(()=>{ const r=document.querySelector('.evo-riel'); if(!r) return null; const th=r.querySelector('.r-thumb').getBoundingClientRect(), i=+r.getAttribute('aria-valuenow');
    const bs=[...r.querySelectorAll('.evo-marcas button')], c=e=>{const q=e.getBoundingClientRect(); return {x:q.x+q.width/2, y:q.y+q.height/2, t:q.top, b:q.bottom};};
    return {i, n: bs.length, th: {x: th.x+th.width/2, b: th.bottom}, stops: bs.map(b=>({label: b.textContent.trim(), dot: c(b.querySelector('i')), lab: c(b.querySelector('span'))}))}; })()`;
  const m0 = await evalJs(measure);
  if (!m0) timeline.push('could not find the timeline rail (.evo-riel)');
  else {
    m0.stops.forEach(p => { if (Math.abs(p.dot.x - p.lab.x) > 1.5) timeline.push(`the label «${p.label}» is not centered under its stop (${Math.round(p.lab.x - p.dot.x)} px)`); });
    for (let k = 0; k < m0.n; k++) { await evalJs(`(()=>{document.querySelector('.evo-riel').scrollIntoView({block:'center'}); document.querySelectorAll('.evo-marcas button')[${k}].click(); return 1})()`); await sleep(700);
      const m = await evalJs(measure), p = m.stops[k];
      if (m.i !== k) timeline.push(`clicking «${p.label}» left stage ${m.i}`);
      if (Math.abs(m.th.x - p.dot.x) > 2) timeline.push(`on «${p.label}» the cursor is not over its stop (${Math.round(m.th.x - p.dot.x)} px)`);
      if (m.th.b > p.lab.t + 1) timeline.push(`on «${p.label}» the cursor covers the label`); }
    // no flicker when changing stages: right after the click (before transitions run), whatever is not visible in
    // either the source or the target stage must stay invisible (a map redrawn by "cambios" cannot be born showing everything)
    const flicker = await evalJs(`(async()=>{ const w=ms=>new Promise(z=>setTimeout(z,ms)); const bs=()=>document.querySelectorAll('.evo-marcas button'), n=bs().length, bad=new Set();
      const vis=()=>new Set([...document.querySelectorAll('section svg g.nodo[data-id]')].filter(g=>!g.classList.contains('evo-oculto')).map(g=>g.dataset.id));
      const op=()=>Object.fromEntries([...document.querySelectorAll('section svg g.nodo[data-id]')].map(g=>[g.dataset.id, +getComputedStyle(g).opacity]));
      for (const [a,b] of [[n-1,Math.floor(n/2)],[0,n-1],[n-1,0],[1,n-2]]) { bs()[a].click(); await w(800); const va=vis(); bs()[b].click(); const o=op(); await w(800); const vb=vis();
        for (const [id,v] of Object.entries(o)) if (v>.05 && !va.has(id) && !vb.has(id)) bad.add(bs()[b].textContent.trim()+': '+id); }
      return [...bad]; })()`);
    flicker.forEach(x => timeline.push('flickers when changing stages (something appears for an instant that is not there before or after) → ' + x));
    // real mouse drag to 60 % of the rail: on release it must land on the nearest stop
    const r = await evalJs(`(()=>{const e=document.querySelector('.evo-riel'); e.scrollIntoView({block:'center'}); const q=e.getBoundingClientRect(), t=e.querySelector('.r-thumb').getBoundingClientRect(); return {x:q.x,w:q.width,tx:t.x+t.width/2,ty:t.y+t.height/2};})()`);
    const ev = (type, x) => cmd('Input.dispatchMouseEvent', {type, x, y: r.ty, button: 'left', buttons: type === 'mouseReleased' ? 0 : 1, clickCount: 1});
    const xf = r.x + r.w * .6; await ev('mousePressed', r.tx); for (let k = 1; k <= 10; k++) { await ev('mouseMoved', r.tx + (xf - r.tx) * k / 10); await sleep(25); } await ev('mouseReleased', xf); await sleep(700);
    const m = await evalJs(measure), nearest = m.stops.reduce((a, p, k) => Math.abs(p.dot.x - xf) < Math.abs(m.stops[a].dot.x - xf) ? k : a, 0);
    if (m.i !== nearest) timeline.push(`dragging and releasing landed on stage ${m.i}, not on the nearest stop (${nearest})`);
    if (Math.abs(m.th.x - m.stops[m.i].dot.x) > 2) timeline.push('on release, the cursor does not snap to its stop'); } }
if (OUT) { mkdirSync(OUT, {recursive: true}); await openPage(WIDTH, 1000, false); await evalJs(`(()=>{const m=document.querySelector('section .lienzo'); if(m) m.scrollIntoView({block:'start'}); return 1})()`); await sleep(400); writeFileSync(join(OUT, 'desktop.png'), Buffer.from((await cmd('Page.captureScreenshot', {format: 'png'})).data, 'base64')); }

// mobile: no horizontal scroll, also with a detail open
await openPage(MOBILE, 800, true);
const mobile = await evalJs(`(async()=>{ const w=ms=>new Promise(z=>setTimeout(z,ms)); const out=[]; const measure=q=>{ if(document.documentElement.scrollWidth>innerWidth+1) out.push(q+': the page is '+document.documentElement.scrollWidth+' px wide'); };
  measure('at rest'); document.querySelectorAll('section svg').forEach(s=>{ if(!s.querySelector('g.nodo')) return; const vb=s.viewBox.baseVal; if(!vb||!vb.width) return; const e=s.getBoundingClientRect().width/vb.width; if(e<.7) out.push('the map is shown at '+Math.round(e*100)+' % of its size (letters of about '+Math.round(e*12)+' px)'); });
  const n=document.querySelector('svg g.nodo'); if(n){ n.dispatchEvent(new MouseEvent('click',{bubbles:true})); await w(500); measure('with a component open'); }
  return out; })()`);
if (OUT) await evalJs(`(()=>{const d=document.querySelector('.det-arq'); if(d&&d.children.length) d.scrollIntoView({block:'start'}); return 1})()`), await sleep(300);
if (OUT) writeFileSync(join(OUT, 'mobile.png'), Buffer.from((await cmd('Page.captureScreenshot', {format: 'png'})).data, 'base64'));
ws.close(); chrome.kill();

const problems = [];
if (initial?.errors) problems.push(`Blocks with errors: ${initial.errors} → ${initial.details}`);
if (initial?.overlaps) problems.push(...initial.overlaps.split(' | ').filter(Boolean).map(s => 'Overlapping text: ' + s));
if (walk?.failure) problems.push('The walk failed: ' + walk.failure);
(walk?.missing || []).forEach(s => problems.push('Pill without a description: ' + s));
(walk?.geometry || []).forEach(s => problems.push('Geometry: ' + s));
if (walk?.errors > (initial?.errors || 0)) problems.push(`Blocks with errors appeared while interacting (${walk.errors})`);
[...new Set(jsErrors)].forEach(e => problems.push('JavaScript error: ' + e));
(mobile || []).forEach(m => problems.push('Mobile: ' + m));
timeline.forEach(m => problems.push('Timeline: ' + m));
console.log(`States walked: ${walk?.states ?? 0} · pills reviewed: ${walk?.pills ?? 0}`);
console.log(problems.length ? 'PROBLEMS:\n- ' + problems.join('\n- ') : 'No problems: 0 errors, 0 overlapping texts, every pill has a description, no mobile overflow.');
process.exit(problems.length ? 1 : 0);
