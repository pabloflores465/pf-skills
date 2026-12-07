#!/usr/bin/env node
// Visual review screenshots for the MVP frontend (or any page).
// Usage: node screenshots.mjs URL OUTPUT_DIR [--widths 1440,390] [--themes dark,light] [--wait 3000] [--routes "/,/live,/incidents"]
//        [--storage '{"token":"eyJ…","role":"admin"}']   ← stores keys in localStorage before capturing (apps with login)
//        [--slices 8]   ← max 1600 px screenshots per page (no limit if the URL is file://, e.g. the system HTML)
// Launches headless Chrome, walks each route × width × theme, saves PNGs in 1600 px slices and reports:
//   - horizontal overflow (the page must not be wider than the viewport)
//   - JavaScript and console errors
//   - clipped text (elements with scrollWidth > clientWidth without visible overflow)
//   - visible raw values: null, undefined, NaN, [object Object], Invalid Date, long decimals (8.0799),
//     snake_case identifiers (other_devices) and list-notation ranges ([2, 8]); pre/code is ignored
//   - on desktop (≥ 1000 px), containers that clip their content (overflow auto/hidden), including navigation
//     (on file://, the system HTML, neither this nor snake_case is checked: there they are legitimate)
//   - the root route (operations panel) without any series chart (SeriesChart)
//   - SVG texts overlapping each other or leaving the SVG (axis ticks, "now", threshold)
//   - the declared text font (--k-font-text or the body's) that did not load and falls back to the system font
//   - embedded iframes (the simulator panel is linked, not embedded); their text is also checked
//   - factors without a human label from the kit ("missing label: …")
//   - the page that "goes up" by itself: scroll to the bottom, wait --jump ms (8000; 0 = do not check) while live
//     data arrives, and warn if the scroll moved without anyone touching it (scroll anchoring, scrollIntoView, focus)
// Requires Google Chrome (or CHROME=/path) and Node 22+ (global WebSocket).
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, mkdtempSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createServer } from 'node:net';

const args = process.argv.slice(2);
if (args.length < 2) { console.error('Usage: node screenshots.mjs URL DIR [--widths 1440,390] [--themes dark,light] [--wait 3000] [--routes "/,/x"]'); process.exit(2); }
const [base, outDir] = args;
const opt = k => { const i = args.indexOf('--' + k); return i > 0 ? args[i + 1] : null; };
const widths = (opt('widths') || '1440,390').split(',').map(Number);
const themes = (opt('themes') || 'dark,light').split(',');
const wait = +(opt('wait') || 3000);
const jump = +(opt('jump') ?? 8000);
const routes = (opt('routes') || '').split(',').filter(Boolean);
const storage = opt('storage') ? JSON.parse(opt('storage')) : null;
const isDoc = base.startsWith('file:');   // the system HTML: shows identifiers and wide tables on purpose
const maxSlices = opt('slices') ? +opt('slices') : (isDoc ? Infinity : 8);
const urls = routes.length ? routes.map(r => new URL(r, base).href) : [base];
mkdirSync(outDir, { recursive: true });

const chrome = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '/Applications/Chromium.app/Contents/MacOS/Chromium',
  '/usr/bin/google-chrome', '/usr/bin/chromium', '/usr/bin/chromium-browser'].find(p => p && existsSync(p));
if (!chrome) { console.error('Chrome not found; set CHROME=/path/to/binary'); process.exit(2); }
const port = await new Promise(r => { const s = createServer(); s.listen(0, () => { const p = s.address().port; s.close(() => r(p)); }); });
const profile = mkdtempSync(join(tmpdir(), 'screenshots-'));
const proc = spawn(chrome, ['--headless=new', '--disable-gpu', '--no-first-run', `--user-data-dir=${profile}`, `--remote-debugging-port=${port}`, 'about:blank'], { stdio: 'ignore' });
const sleep = ms => new Promise(r => setTimeout(r, ms));
let targets; for (let i = 0; i < 60; i++) { try { targets = await (await fetch(`http://127.0.0.1:${port}/json`)).json(); if (targets.some(t => t.type === 'page')) break; } catch {} await sleep(200); }
const ws = new WebSocket(targets.find(t => t.type === 'page').webSocketDebuggerUrl);
let id = 0; const pend = {}; let log = [];
ws.onmessage = m => { const d = JSON.parse(m.data);
  if (d.id && pend[d.id]) { pend[d.id](d); delete pend[d.id]; }
  if (d.method === 'Runtime.exceptionThrown') log.push('Exception: ' + (d.params.exceptionDetails.exception?.description || d.params.exceptionDetails.text).split('\n')[0]);
  if (d.method === 'Runtime.consoleAPICalled' && d.params.type === 'error') log.push('console.error: ' + d.params.args.map(a => a.value ?? a.description).join(' ').slice(0, 200));
  if (d.method === 'Log.entryAdded' && d.params.entry.level === 'error' && !/favicon/.test(d.params.entry.url || '')) log.push('Network/browser: ' + d.params.entry.text.slice(0, 160) + (d.params.entry.url ? ' ← ' + d.params.entry.url : '')); };
await new Promise(r => ws.onopen = r);
const cdp = (method, params = {}) => new Promise(r => { const i = ++id; pend[i] = d => r(d.result); ws.send(JSON.stringify({ id: i, method, params })); });
await cdp('Runtime.enable'); await cdp('Page.enable'); await cdp('Log.enable');
if (storage) {   // session: write localStorage on the app origin before capturing
  await cdp('Page.navigate', { url: new URL('/', urls[0]).href }); await sleep(800);
  await cdp('Runtime.evaluate', { expression: `(${JSON.stringify(storage)} && Object.entries(${JSON.stringify(storage)}).forEach(([k, v]) => localStorage.setItem(k, typeof v === 'string' ? v : JSON.stringify(v))))` });
}

const inspect = `(() => { const W = innerWidth, overflow = document.documentElement.scrollWidth - W;
  const clipped = [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e);
    return e.children.length === 0 && e.textContent.trim() && e.scrollWidth > e.clientWidth + 2 && cs.overflow !== 'visible' && cs.textOverflow !== 'ellipsis' && !e.closest('pre,code,.k-table-wrap,[data-allow-clip]'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ': "' + e.textContent.trim().slice(0, 40) + '"');
  const overflowing = [...document.querySelectorAll('body *')].filter(e => { const r = e.getBoundingClientRect(); return r.width && r.right > W + 1 && !e.closest('.k-table-wrap,.k-nav,pre,[style*="overflow"]'); })
    .slice(0, 6).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ' (' + Math.round(e.getBoundingClientRect().right) + 'px)');
  const tw = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, { acceptNode: n => n.parentElement && !n.parentElement.closest('pre,code,kbd,script,style,svg title,[data-allow-raw]') && n.parentElement.offsetParent !== null ? 1 : 2 });
  let text = ''; while (tw.nextNode()) text += ' ' + tw.currentNode.nodeValue;
  const iframes = [...document.querySelectorAll('iframe')].map(f => { try { text += ' ' + (f.contentDocument?.body?.innerText || ''); } catch {} return f.getAttribute('src') || '(no src)'; });
  const badSvg = [];
  if (!${isDoc}) for (const svg of document.querySelectorAll('svg')) { const R = svg.getBoundingClientRect(); if (!R.width) continue;
    const ts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => [t.textContent.trim(), t.getBoundingClientRect()]).filter(([, r]) => r.width);
    ts.forEach(([a, r]) => { if (r.left < R.left - 2 || r.right > R.right + 2) badSvg.push('«' + a.slice(0, 20) + '» leaves the SVG'); });
    ts.forEach(([a, r], i) => ts.slice(i + 1).forEach(([b, q]) => { if (Math.min(r.right, q.right) - Math.max(r.left, q.left) > 2 && Math.min(r.bottom, q.bottom) - Math.max(r.top, q.top) > 2) badSvg.push('«' + a.slice(0, 20) + '» on top of «' + b.slice(0, 20) + '»'); })); }
  const decl = (getComputedStyle(document.documentElement).getPropertyValue('--k-font-text') || getComputedStyle(document.body).fontFamily).split(',')[0].trim().replace(/^["']|["']$/g, '');
  const generic = ['system-ui', 'ui-sans-serif', 'ui-serif', 'ui-monospace', 'sans-serif', 'serif', 'monospace', '-apple-system', 'BlinkMacSystemFont', 'inherit', ''];
  const cv = document.createElement('canvas').getContext('2d'), measure = f => { cv.font = '32px ' + f; return cv.measureText('Quick 0123 mmmWWWiii').width; };
  const missingFont = !${isDoc} && !generic.includes(decl) && ['monospace', 'serif'].every(g => measure('"' + decl + '", ' + g) === measure(g)) ? decl : '';
  const unlabeled = (text.match(/missing label: [^ ]+/g) || []).slice(0, 4);
  const rawValues = [...new Set([...(text.match(/(^|[^\\w])(null|undefined|NaN|\\[object Object\\]|Invalid Date)(?![\\w])/g) || []),
    ...(text.match(/(^|[^\\w.,])(\\d+[.,]\\d{4,}|0[.,]\\d{3,})(?![\\d])/g) || []),
    ...(${isDoc} ? [] : text.match(/(^|[^\\w@\\/.-])[a-z]+_[a-z0-9_]+(?![\\w@\\/.-])/g) || []),
    ...(text.match(/\\[\\s*-?\\d+(?:[.,]\\d+)?\\s*[,;]\\s*-?\\d+(?:[.,]\\d+)?\\s*\\]/g) || [])].map(s => s.trim()))].slice(0, 8);
  const clippers = W < 1000 || ${isDoc} ? [] : [...document.querySelectorAll('body *')].filter(e => { const cs = getComputedStyle(e);
    return /auto|hidden|scroll/.test(cs.overflowX) && e.scrollWidth > e.clientWidth + 2 && e.clientWidth > 0 && !e.closest('pre,code,.k-table-wrap,[data-allow-clip]'); })
    .slice(0, 4).map(e => e.tagName.toLowerCase() + '.' + (e.className || '') + ' (shows ' + e.clientWidth + ' of ' + e.scrollWidth + ' px)');
  const series = document.querySelectorAll('.k-chart svg, svg polyline, svg path[d*="L"]').length;
  return JSON.stringify({ height: document.documentElement.scrollHeight, overflow, clipped, overflowing, rawValues, clippers, series, iframes, badSvg: [...new Set(badSvg)].slice(0, 6), missingFont, unlabeled }); })()`;

let problems = 0;
for (const url of urls) for (const width of widths) for (const theme of themes) {
  log = [];
  await cdp('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: width < 600 });
  await cdp('Emulation.setEmulatedMedia', { features: [{ name: 'prefers-color-scheme', value: theme }] });
  await cdp('Page.navigate', { url }); await sleep(wait);
  const r = JSON.parse((await cdp('Runtime.evaluate', { expression: inspect, returnByValue: true })).result.value);
  const name = `${new URL(url).pathname.replace(/\W+/g, '_').replace(/^_|_$/g, '') || 'home'}-${width}-${theme}`;
  const slice = 1600, n = Math.min(maxSlices, Math.ceil(r.height / slice));
  for (let i = 0; i < n; i++) {
    const s = await cdp('Page.captureScreenshot', { format: 'png', captureBeyondViewport: true, clip: { x: 0, y: i * slice, width, height: Math.min(slice, r.height - i * slice), scale: 1 } });
    writeFileSync(join(outDir, `${name}-${i + 1}.png`), Buffer.from(s.data, 'base64'));
  }
  let jumps = [];   // only with the first theme: the jump does not depend on the theme and each test takes --jump ms
  if (jump > 0 && theme === themes[0] && r.height > 1000) {
    const v = await cdp('Runtime.evaluate', { awaitPromise: true, returnByValue: true, expression: `(async () => {
      const se = document.scrollingElement, s = []; se.scrollTop = se.scrollHeight; await new Promise(r => setTimeout(r, 300));
      let p = se.scrollTop; const f = () => { if (Math.abs(se.scrollTop - p) > 20) s.push(Math.round(p) + '→' + Math.round(se.scrollTop) + ' px'); p = se.scrollTop; };
      addEventListener('scroll', f, true); await new Promise(r => setTimeout(r, ${jump})); removeEventListener('scroll', f, true); return s.slice(0, 4); })()` });
    jumps = v.result.value || [];
  }
  const warnings = [...(jumps.length ? [`the page moves by itself (scroll ${jumps.join(', ')}) while live data arrives: use html { overflow-anchor: none } (kit.css already does), do not call scrollIntoView/focus on update and do not replace entire lists with partial batches`] : []),
    ...(r.overflow > 1 ? [`horizontal overflow of ${r.overflow}px; overflowing: ${r.overflowing.join(', ')}`] : []),
    ...(r.clipped.length ? ['clipped text: ' + r.clipped.join(' | ')] : []),
    ...(r.rawValues.length ? ['unformatted visible values (they must never be seen; format or round them): ' + r.rawValues.join(', ')] : []),
    ...(r.clippers.length ? ['container that clips its content on desktop (wrap it or give it room): ' + r.clippers.join(' | ')] : []),
    ...(r.badSvg.length ? ['chart texts overlapping or outside the SVG: ' + r.badSvg.join(' | ')] : []),
    ...(r.missingFont ? [`the font «${r.missingFont}» did not load (falls back to the system font): load it with a Google Fonts <link> in index.html or @fontsource, or declare a system font`] : []),
    ...(!isDoc && r.iframes.length ? ['iframe embedded in a product screen (' + r.iframes.join(', ') + '): the simulator panel is linked in another tab, not embedded'] : []),
    ...(r.unlabeled.length ? ['factors without a human label (complete the `labels` dictionary of Factors): ' + r.unlabeled.join(', ')] : []),
    ...(!base.startsWith('file:') && new URL(url).pathname === '/' && !r.series ? ['the operations panel (/) has no series chart: add a SeriesChart with real data (trend)'] : []),
    ...log];
  problems += warnings.length;
  console.log(`${warnings.length ? '✗' : '✓'} ${name}  (${n} screenshots)${warnings.map(a => '\n    - ' + a).join('')}`);
}
ws.close(); proc.kill();
console.log(problems ? `\n${problems} problem(s). Review the screenshots in ${outDir} and fix them.` : `\nNo automatic problems. Still look at the screenshots in ${outDir}.`);
process.exit(problems ? 1 : 0);
