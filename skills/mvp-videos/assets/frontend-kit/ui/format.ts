// Formatting helpers to show data with units in plain language (Spanish by default; change LOCALE per case).
export let LOCALE = 'es';
export const setLocale = (l: string) => { LOCALE = l; };

export const num = (v: number | null | undefined, dec = 0) =>
  v == null || Number.isNaN(v) ? '—' : v.toLocaleString(LOCALE, { minimumFractionDigits: dec, maximumFractionDigits: dec });

export const pct = (v: number | null | undefined, dec = 0) => (v == null ? '—' : `${num(v * 100, dec)} %`);

/** Percentage with its base: pctOf(3, 4) → "3 of 4 · 75 %"; pctOf(0, 0) → "no cases" (never "100 % (0 of 0)") */
export const pctOf = (a: number, b: number, dec = 0, empty = 'no cases') =>
  !b ? empty : `${num(a)} of ${num(b)} · ${pct(a / b, dec)}`;

export const money = (v: number, currency = 'USD') =>
  v.toLocaleString(LOCALE, { style: 'currency', currency, maximumFractionDigits: 0 });

/** 75 → "1 h 15 min"; 119.6 → "2 h"; 0.4 → "< 1 min" (rounds the total before splitting hours) */
export function duration(minutes: number): string {
  if (minutes < 1) return '< 1 min';
  const t = Math.round(minutes), h = Math.floor(t / 60), m = t % 60;
  if (!h) return `${m} min`;
  return m ? `${h} h ${m} min` : `${h} h`;
}

/** Date WITHOUT time (birth, due date): dateOnly('1985-03-12') → "12 Mar 1985" in any time zone.
 *  Never use new Date('YYYY-MM-DD'): it is parsed as UTC and west of Greenwich shows the previous day. */
export function dateOnly(s: string | null | undefined, options: Intl.DateTimeFormatOptions = { day: 'numeric', month: 'short', year: 'numeric' }): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(s ?? '');
  if (!m) return '—';
  return new Date(+m[1], +m[2] - 1, +m[3]).toLocaleDateString(LOCALE, options);
}

/** Date → "3 min ago", "in 2 h" */
export function relative(date: Date | string | number, now = Date.now()): string {
  const t = new Date(date).getTime();
  const s = Math.round((t - now) / 1000);
  const rtf = new Intl.RelativeTimeFormat(LOCALE, { numeric: 'auto' });
  const a = Math.abs(s);
  if (a < 45) return rtf.format(Math.round(s), 'second');
  if (a < 2700) return rtf.format(Math.round(s / 60), 'minute');
  if (a < 86400) return rtf.format(Math.round(s / 3600), 'hour');
  return rtf.format(Math.round(s / 86400), 'day');
}

/** plural(1, 'open incident', 'open incidents') → "1 open incident" */
export const plural = (n: number, one: string, many: string) => `${num(n)} ${n === 1 ? one : many}`;

/** Joins parts ignoring empty/null: join(['Address', null, 'Madrid']) → "Address · Madrid" */
export const join = (parts: (string | number | null | undefined | false)[], sep = ' · ') =>
  parts.filter(p => p !== null && p !== undefined && p !== false && p !== '').join(sep);

export const time = (date: Date | string | number, seconds = false) =>
  new Date(date).toLocaleTimeString(LOCALE, { hour: '2-digit', minute: '2-digit', ...(seconds ? { second: '2-digit' } : {}) });

/** "Nice" ticks for an axis: niceTicks(0, 5.6, 5) → [0, 1, 2, 3, 4, 5, 6] */
export function niceTicks(min: number, max: number, n = 5): number[] {
  if (max === min) { max = min + 1; }
  const step0 = (max - min) / n, mag = 10 ** Math.floor(Math.log10(step0));
  const step = [1, 2, 2.5, 5, 10].map(f => f * mag).find(p => p >= step0) ?? step0;
  const start = Math.floor(min / step) * step, end = Math.ceil(max / step) * step;
  const out: number[] = [];
  for (let v = start; v <= end + step / 2; v += step) out.push(Number(v.toFixed(10)));
  return out;
}
