// Formatos para mostrar datos con unidades y en lenguaje humano (es por defecto; cambia LOCALE por caso).
export let LOCALE = 'es';
export const setLocale = (l: string) => { LOCALE = l; };

export const num = (v: number | null | undefined, dec = 0) =>
  v == null || Number.isNaN(v) ? '—' : v.toLocaleString(LOCALE, { minimumFractionDigits: dec, maximumFractionDigits: dec });

export const pct = (v: number | null | undefined, dec = 0) => (v == null ? '—' : `${num(v * 100, dec)} %`);

/** Porcentaje con su base: pctDe(3, 4) → "3 de 4 · 75 %"; pctDe(0, 0) → "sin casos" (nunca "100 % (0 de 0)") */
export const pctDe = (a: number, b: number, dec = 0, vacio = 'sin casos') =>
  !b ? vacio : `${num(a)} de ${num(b)} · ${pct(a / b, dec)}`;

export const dinero = (v: number, moneda = 'USD') =>
  v.toLocaleString(LOCALE, { style: 'currency', currency: moneda, maximumFractionDigits: 0 });

/** 75 → "1 h 15 min"; 119.6 → "2 h"; 0.4 → "< 1 min" (redondea el total antes de separar horas) */
export function duracion(minutos: number): string {
  if (minutos < 1) return '< 1 min';
  const t = Math.round(minutos), h = Math.floor(t / 60), m = t % 60;
  if (!h) return `${m} min`;
  return m ? `${h} h ${m} min` : `${h} h`;
}

/** Fecha SIN hora (nacimiento, vencimiento): fechaDia('1985-03-12') → "12 mar 1985" en cualquier zona horaria.
 *  Nunca uses new Date('YYYY-MM-DD'): se interpreta como UTC y al oeste de Greenwich muestra el día anterior. */
export function fechaDia(s: string | null | undefined, opciones: Intl.DateTimeFormatOptions = { day: 'numeric', month: 'short', year: 'numeric' }): string {
  const m = /^(\d{4})-(\d{2})-(\d{2})/.exec(s ?? '');
  if (!m) return '—';
  return new Date(+m[1], +m[2] - 1, +m[3]).toLocaleDateString(LOCALE, opciones);
}

/** Fecha → "hace 3 min", "en 2 h" */
export function relativo(fecha: Date | string | number, ahora = Date.now()): string {
  const t = new Date(fecha).getTime();
  const s = Math.round((t - ahora) / 1000);
  const rtf = new Intl.RelativeTimeFormat(LOCALE, { numeric: 'auto' });
  const a = Math.abs(s);
  if (a < 45) return rtf.format(Math.round(s), 'second');
  if (a < 2700) return rtf.format(Math.round(s / 60), 'minute');
  if (a < 86400) return rtf.format(Math.round(s / 3600), 'hour');
  return rtf.format(Math.round(s / 86400), 'day');
}

/** plural(1, 'incidente abierto', 'incidentes abiertos') → "1 incidente abierto" */
export const plural = (n: number, uno: string, varios: string) => `${num(n)} ${n === 1 ? uno : varios}`;

/** Une partes ignorando vacías/null: unir(['Dirección', null, 'Madrid']) → "Dirección · Madrid" */
export const unir = (partes: (string | number | null | undefined | false)[], sep = ' · ') =>
  partes.filter(p => p !== null && p !== undefined && p !== false && p !== '').join(sep);

export const hora = (fecha: Date | string | number, segundos = false) =>
  new Date(fecha).toLocaleTimeString(LOCALE, { hour: '2-digit', minute: '2-digit', ...(segundos ? { second: '2-digit' } : {}) });

/** Ticks "bonitos" para un eje: niceTicks(0, 5.6, 5) → [0, 1, 2, 3, 4, 5, 6] */
export function niceTicks(min: number, max: number, n = 5): number[] {
  if (max === min) { max = min + 1; }
  const paso0 = (max - min) / n, mag = 10 ** Math.floor(Math.log10(paso0));
  const paso = [1, 2, 2.5, 5, 10].map(f => f * mag).find(p => p >= paso0) ?? paso0;
  const ini = Math.floor(min / paso) * paso, fin = Math.ceil(max / paso) * paso;
  const out: number[] = [];
  for (let v = ini; v <= fin + paso / 2; v += paso) out.push(Number(v.toFixed(10)));
  return out;
}
