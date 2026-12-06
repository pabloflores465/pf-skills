import { useMemo, useState, type ComponentType, type ReactNode } from 'react';
import { duracion, hora, niceTicks, num, relativo } from './formato';
import { useAncho, useReloj, type Conexion, type Estado } from './hooks';

/** Unidad con plural: 'camas' o ['cama', 'camas'] (elige según n). */
export type Unidad = string | [string, string];
const uni = (u: Unidad | undefined, n: number) => (Array.isArray(u) ? (n === 1 ? u[0] : u[1]) : u);

export type Tono = 'ok' | 'atencion' | 'critico' | 'info' | 'simulado' | 'neutro';
const cx = (...c: (string | false | null | undefined)[]) => c.filter(Boolean).join(' ');

/* ================= Shell ================= */
export type ItemNav = { etiqueta: string; href: string; actual?: boolean; cuenta?: number };
export function Shell(p: {
  marca: ReactNode; nav: ItemNav[]; usuario?: { nombre: string; detalle?: string }; contexto?: ReactNode; children: ReactNode;
  /** Componente de enlace del router (p. ej. Link de react-router con hrefProp="to"). Por defecto <a>. */
  Enlace?: ComponentType<any>; hrefProp?: string;
}) {
  const E = p.Enlace ?? 'a', hp = p.hrefProp ?? 'href';
  return (
    <div className="k-shell">
      <header className="k-barra">
        <div className="k-barra-fila">
          <span className="k-marca">{p.marca}</span>
          <nav className="k-nav" aria-label="Secciones">
            {p.nav.map(i => (
              <E key={i.href} {...{ [hp]: i.href }} aria-current={i.actual ? 'page' : undefined}>
                {i.etiqueta}{i.cuenta ? <span className="k-cuenta" aria-label={`${i.cuenta} pendientes`}>{i.cuenta}</span> : null}
              </E>
            ))}
          </nav>
          <div className="k-contexto">
            {p.contexto}
            {p.usuario && <div className="k-usuario"><b>{p.usuario.nombre}</b>{p.usuario.detalle && <span>{p.usuario.detalle}</span>}</div>}
          </div>
        </div>
      </header>
      <main className="k-main">{p.children}</main>
    </div>
  );
}

export function Cabecera(p: { titulo: string; descripcion?: ReactNode; acciones?: ReactNode; actualizado?: Date | null; conexion?: Conexion }) {
  useReloj(30000);
  return (
    <div className="k-cabecera">
      <div><h1>{p.titulo}</h1>{p.descripcion && <p>{p.descripcion}</p>}</div>
      <div className="k-acciones">
        {p.conexion && <EstadoConexion estado={p.conexion} />}
        {p.actualizado && <span className="k-actualizado">Actualizado {relativo(p.actualizado)}</span>}
        {p.acciones}
      </div>
    </div>
  );
}

export function Panel(p: { titulo?: string; descripcion?: ReactNode; extra?: ReactNode; pie?: ReactNode; className?: string; children: ReactNode }) {
  return (
    <section className={cx('k-panel', p.className)}>
      {(p.titulo || p.extra) && <div className="k-panel-cab"><div>{p.titulo && <h2>{p.titulo}</h2>}{p.descripcion && <p>{p.descripcion}</p>}</div>{p.extra}</div>}
      <div className="k-panel-cuerpo">{p.children}</div>
      {p.pie && <div className="k-panel-pie">{p.pie}</div>}
    </section>
  );
}

/* ================= Estado ================= */
export const Pill = (p: { tono?: Tono; children: ReactNode; sinPunto?: boolean }) =>
  <span className={cx('k-pill', p.tono, p.sinPunto && 'sinpunto')}>{p.children}</span>;

export const EstadoConexion = ({ estado }: { estado: Conexion }) => (
  <span className={cx('k-conexion', estado)} role="status">
    <i />{estado === 'viva' ? 'En vivo' : estado === 'caida' ? 'Sin conexión, reintentando…' : 'Conectando…'}
  </span>
);

export const Aviso = (p: { tono?: 'info' | 'simulado' | 'atencion' | 'critico'; children: ReactNode }) =>
  <div className={cx('k-aviso', p.tono)} role={p.tono === 'critico' ? 'alert' : undefined}>{p.children}</div>;

/* ================= KPI ================= */
/** Un número nunca va solo: lleva unidad, contexto en palabras, meta y estado. */
export function Kpi(p: {
  etiqueta: string; valor: string | number; unidad?: Unidad; contexto?: ReactNode; meta?: string;
  tono?: Tono; estadoTexto?: string; tendencia?: number[]; href?: string; onClick?: () => void;
}) {
  const cuerpo = (
    <>
      <div className="k-kpi-top"><span className="k-kpi-etq">{p.etiqueta}</span>{p.estadoTexto && <Pill tono={p.tono}>{p.estadoTexto}</Pill>}</div>
      <div className="k-kpi-valor"><b>{typeof p.valor === 'number' ? num(p.valor, Number.isInteger(p.valor) ? 0 : 1) : p.valor}</b>{p.unidad && <span>{uni(p.unidad, typeof p.valor === 'number' ? p.valor : NaN)}</span>}</div>
      {p.contexto && <div className="k-kpi-ctx">{p.contexto}</div>}
      {p.meta && <div className="k-kpi-meta">{p.meta}</div>}
      {p.tendencia && p.tendencia.length > 1 && <Sparkline valores={p.tendencia} />}
    </>
  );
  const cls = cx('k-panel', 'k-kpi', p.tono && p.tono !== 'neutro' && p.tono);
  if (p.href) return <a className={cls} href={p.href}>{cuerpo}</a>;
  if (p.onClick) return <button className={cls} style={{ textAlign: 'left', cursor: 'pointer' }} onClick={p.onClick}>{cuerpo}</button>;
  return <div className={cls}>{cuerpo}</div>;
}

export function Sparkline({ valores }: { valores: number[] }) {
  const w = 200, h = 30, min = Math.min(...valores), max = Math.max(...valores), r = max - min || 1;
  const pts = valores.map((v, i) => [i / (valores.length - 1) * w, h - 3 - (v - min) / r * (h - 6)]);
  const d = pts.map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(' ');
  const [ux, uy] = pts[pts.length - 1];
  return (
    <svg viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="none" aria-hidden="true">
      <path d={`${d} L${w} ${h} L0 ${h} Z`} fill="var(--k-acento-suave)" stroke="none" />
      <path d={d} fill="none" stroke="var(--k-acento)" strokeWidth="1.5" vectorEffect="non-scaling-stroke" />
      <circle cx={ux} cy={uy} r="2.5" fill="var(--k-acento)" />
    </svg>
  );
}

/* ================= Medidores (capacidad usada) ================= */
/** Muestra SIEMPRE el absoluto ("4 de 22 camas") además del porcentaje. */
export function Medidores(p: {
  items: { etiqueta: string; valor: number; total: number; detalle?: string }[];
  unidad: Unidad; /** fracción a partir de la cual es atención / crítico */ atencion?: number; critico?: number; marca?: number;
}) {
  const at = p.atencion ?? 0.75, cr = p.critico ?? 0.9;
  return (
    <ul className="k-medidores">
      {p.items.map(i => {
        const f = i.total ? i.valor / i.total : 0, tono = f >= cr ? 'critico' : f >= at ? 'atencion' : '';
        return (
          <li key={i.etiqueta} className="k-medidor">
            <span className="n">{i.etiqueta}</span>
            <span className={cx('k-pista', tono)} role="meter" aria-valuemin={0} aria-valuemax={i.total} aria-valuenow={i.valor} aria-label={i.etiqueta}>
              <i style={{ width: `${Math.min(100, f * 100)}%` }} />{p.marca != null && <b style={{ left: `${p.marca * 100}%` }} title={`Umbral ${Math.round(p.marca * 100)} %`} />}
            </span>
            <span className="v">{num(i.valor)} de {num(i.total)} {uni(p.unidad, i.total)}<small>{Math.round(f * 100)} %</small></span>
            {i.detalle && <span className="d">{i.detalle}</span>}
          </li>
        );
      })}
    </ul>
  );
}

/* ================= Gráfica de series (real vs pronóstico) ================= */
export type Punto = { x: number | Date; y: number | null };
export type Serie = { nombre: string; puntos: Punto[]; estilo?: 'linea' | 'punteada'; color?: string };
export function GraficaSerie(p: {
  series: Serie[]; banda?: { nombre: string; inferior: Punto[]; superior: Punto[] };
  ejeY: { titulo: string; unidad?: string; min?: number; max?: number; dec?: number };
  ejeX: { titulo: string; formato?: (x: number) => string };
  umbral?: { valor: number; etiqueta: string }; ahora?: number | Date; alto?: number; resumen: string;
}) {
  const [ref, W] = useAncho<HTMLDivElement>();
  const [hover, setHover] = useState<number | null>(null);
  const H = p.alto ?? 240, m = { l: 52, r: 16, t: 14, b: 44 };
  const xv = (x: number | Date) => (x instanceof Date ? x.getTime() : x);
  const todos = [...p.series.flatMap(s => s.puntos), ...(p.banda ? [...p.banda.inferior, ...p.banda.superior] : [])];
  const xs = [...new Set(p.series.flatMap(s => s.puntos.map(q => xv(q.x))))].sort((a, b) => a - b);
  const ys = todos.map(q => q.y).filter((y): y is number => y != null).concat(p.umbral ? [p.umbral.valor] : []);
  const ticksY = niceTicks(p.ejeY.min ?? Math.min(0, ...ys), p.ejeY.max ?? Math.max(...ys), 4);
  const y0 = ticksY[0], y1 = ticksY[ticksY.length - 1], x0 = xs[0], x1 = xs[xs.length - 1];
  // Hora con segundos si la serie dura menos de 10 min (si no, todas las marcas dirían la misma hora).
  const fx = p.ejeX.formato ?? ((x: number) => (x > 1e11 ? hora(x, x1 - x0 < 600_000) : num(x)));
  const X = (x: number) => m.l + (x1 === x0 ? 0.5 : (x - x0) / (x1 - x0)) * (W - m.l - m.r);
  const Y = (y: number) => m.t + (1 - (y - y0) / (y1 - y0 || 1)) * (H - m.t - m.b);
  const camino = (pts: Punto[]) => pts.reduce((acc, q, i) => q.y == null ? acc : acc + `${acc && pts[i - 1]?.y != null ? 'L' : 'M'}${X(xv(q.x)).toFixed(1)} ${Y(q.y).toFixed(1)} `, '');
  const colores = ['var(--k-serie-1)', 'var(--k-serie-2)', 'var(--k-serie-3)'];
  const nX = Math.max(2, Math.min(xs.length, Math.floor((W - m.l - m.r) / 90)));
  // Marcas del eje X: espaciadas, sin etiquetas repetidas y sin la penúltima si se encima con la última.
  const ticksX = xs.filter((_, i) => xs.length <= nX || i % Math.ceil(xs.length / nX) === 0 || i === xs.length - 1)
    .filter((t, i, a) => i === 0 || fx(t) !== fx(a[i - 1]))
    .filter((t, i, a) => i !== a.length - 2 || X(a[a.length - 1]) - X(t) >= 70);
  // «ahora» dentro del área de trazado; el texto se pega a la izquierda de la línea si no cabe a la derecha.
  const xAhora = p.ahora != null ? Math.min(W - m.r, Math.max(m.l, X(xv(p.ahora)))) : null;
  const ahoraIzq = xAhora != null && xAhora > W - m.r - 40;
  const dec = p.ejeY.dec ?? (y1 - y0 < 10 ? 1 : 0);
  const mover = (e: React.PointerEvent<SVGSVGElement>) => {
    const r = e.currentTarget.getBoundingClientRect(), x = (e.clientX - r.left) * (W / r.width);
    let mejor = 0; xs.forEach((v, i) => { if (Math.abs(X(v) - x) < Math.abs(X(xs[mejor]) - x)) mejor = i; }); setHover(mejor);
  };
  const xh = hover != null ? xs[hover] : null;
  return (
    <div className="k-grafica" ref={ref}>
      <div className="k-leyenda">
        {p.series.map((s, i) => <span key={s.nombre}><i className={s.estilo === 'punteada' ? 'punteada' : ''} style={{ borderColor: s.color ?? colores[i % 3] }} />{s.nombre}</span>)}
        {p.banda && <span><i className="banda" style={{ background: 'var(--k-serie-2)' }} />{p.banda.nombre}</span>}
      </div>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} role="img" aria-label={p.resumen} onPointerMove={mover} onPointerLeave={() => setHover(null)}>
        <g className="rejilla">{ticksY.map(t => <line key={t} x1={m.l} x2={W - m.r} y1={Y(t)} y2={Y(t)} />)}</g>
        <g className="eje">
          {ticksY.map(t => <text key={t} x={m.l - 8} y={Y(t) + 4} textAnchor="end">{num(t, dec)}</text>)}
          {ticksX.map(t => <text key={t} x={X(t)} y={H - m.b + 18} textAnchor={X(t) > W - m.r - 30 ? 'end' : 'middle'}>{fx(t)}</text>)}
        </g>
        <line className="base" x1={m.l} x2={W - m.r} y1={H - m.b} y2={H - m.b} />
        <text className="eje-titulo" x={m.l} y={H - 6}>{p.ejeX.titulo}</text>
        <text className="eje-titulo" transform={`translate(12 ${m.t + (H - m.t - m.b) / 2}) rotate(-90)`} textAnchor="middle">{p.ejeY.titulo}{p.ejeY.unidad ? ` (${p.ejeY.unidad})` : ''}</text>
        {p.banda && <path d={`${camino(p.banda.superior)} ${[...p.banda.inferior].reverse().map(q => q.y == null ? '' : `L${X(xv(q.x))} ${Y(q.y)}`).join(' ')} Z`} fill="var(--k-serie-2)" opacity={0.15} />}
        {p.umbral && <g className="umbral"><line x1={m.l} x2={W - m.r} y1={Y(p.umbral.valor)} y2={Y(p.umbral.valor)} /><text x={W - m.r} y={Y(p.umbral.valor) - 5} textAnchor="end">{p.umbral.etiqueta}</text></g>}
        {xAhora != null && <g className="ahora"><line x1={xAhora} x2={xAhora} y1={m.t} y2={H - m.b} /><text x={ahoraIzq ? xAhora - 4 : xAhora + 4} y={m.t + 10} textAnchor={ahoraIzq ? 'end' : 'start'}>ahora</text></g>}
        {p.series.map((s, i) => <path key={s.nombre} d={camino(s.puntos)} fill="none" stroke={s.color ?? colores[i % 3]} strokeWidth={2} strokeDasharray={s.estilo === 'punteada' ? '6 4' : undefined} strokeLinejoin="round" />)}
        {p.series.map((s, i) => { const u = [...s.puntos].reverse().find(q => q.y != null); return u && <circle key={s.nombre} cx={X(xv(u.x))} cy={Y(u.y!)} r={3.5} fill={s.color ?? colores[i % 3]} />; })}
        {xh != null && <line x1={X(xh)} x2={X(xh)} y1={m.t} y2={H - m.b} stroke="var(--k-borde-fuerte)" />}
      </svg>
      {xh != null && (
        <div className="k-tooltip" style={{ left: `${X(xh) / W * 100}%`, top: m.t + 10 }}>
          <b>{fx(xh)}</b>
          {p.series.map(s => { const q = s.puntos.find(q => xv(q.x) === xh); return q && q.y != null ? <div key={s.nombre}><span>{s.nombre}</span><span>{num(q.y, dec)} {p.ejeY.unidad ?? ''}</span></div> : null; })}
        </div>
      )}
    </div>
  );
}

/* ================= Factores de un modelo explicable ================= */
/** Por qué un puntaje salió así. `etiquetas` es obligatorio: traduce cada variable a lenguaje humano
 *  («Sistema operativo sin soporte», no `so_fin_soporte` ni «So fin soporte»); si falta una, se ve
 *  «falta etiqueta» y capturas.mjs lo marca. `aporte` va en puntos porcentuales de probabilidad (pp:
 *  cuánto cambia el puntaje con y sin el factor), nunca en log-odds. Se ocultan los de aporte ~0. */
export function Factores(p: { items: { variable: string; aporte: number }[]; etiquetas: Record<string, string>; subeEsMalo?: boolean; max?: number }) {
  const items = p.items.filter(i => Math.abs(i.aporte) >= 0.05).sort((a, b) => Math.abs(b.aporte) - Math.abs(a.aporte)).slice(0, p.max ?? 6);
  const tope = Math.max(1, ...items.map(i => Math.abs(i.aporte)));
  return (
    <ul className="k-medidores">
      {items.map(i => (
        <li key={i.variable} className="k-medidor">
          <span className="n">{p.etiquetas[i.variable] ?? `falta etiqueta: ${i.variable}`}</span>
          <span className={cx('k-pista', (i.aporte > 0) === (p.subeEsMalo ?? true) ? 'critico' : '')}><i style={{ width: `${Math.abs(i.aporte) / tope * 100}%` }} /></span>
          <span className="v">{i.aporte > 0 ? '+' : '−'}{num(Math.abs(i.aporte), 1)} pp</span>
        </li>))}
    </ul>
  );
}

/* ================= Tabla ================= */
export type Columna<T> = { clave: string; titulo: string; der?: boolean; valor?: (f: T) => string | number; render?: (f: T) => ReactNode; ordenable?: boolean };
export function Tabla<T>(p: { columnas: Columna<T>[]; filas: T[]; clave: (f: T) => string | number; tono?: (f: T) => Tono | undefined; onFila?: (f: T) => void; vacio?: ReactNode; titulo: string }) {
  const [orden, setOrden] = useState<{ c: string; asc: boolean } | null>(null);
  const filas = useMemo(() => {
    if (!orden) return p.filas;
    const col = p.columnas.find(c => c.clave === orden.c); if (!col) return p.filas;
    const v = (f: T) => col.valor ? col.valor(f) : (f as any)[col.clave];
    return [...p.filas].sort((a, b) => (v(a) > v(b) ? 1 : v(a) < v(b) ? -1 : 0) * (orden.asc ? 1 : -1));
  }, [p.filas, p.columnas, orden]);
  if (!p.filas.length && p.vacio) return <>{p.vacio}</>;
  return (
    <div className="k-tabla-cont">
      <table className="k-tabla">
        <caption style={{ position: 'absolute', left: -9999 }}>{p.titulo}</caption>
        <thead><tr>{p.columnas.map(c => (
          <th key={c.clave} className={c.der ? 'der' : ''} aria-sort={orden?.c === c.clave ? (orden.asc ? 'ascending' : 'descending') : undefined}>
            {c.ordenable === false ? c.titulo : <button onClick={() => setOrden(o => ({ c: c.clave, asc: o?.c === c.clave ? !o.asc : true }))}>{c.titulo}{orden?.c === c.clave ? (orden.asc ? ' ↑' : ' ↓') : ''}</button>}
          </th>))}</tr></thead>
        <tbody>{filas.map(f => (
          <tr key={p.clave(f)} className={cx(p.tono?.(f), p.onFila && 'clic')} onClick={p.onFila ? () => p.onFila!(f) : undefined} tabIndex={p.onFila ? 0 : undefined}
            onKeyDown={p.onFila ? e => { if (e.key === 'Enter') p.onFila!(f); } : undefined}>
            {p.columnas.map(c => <td key={c.clave} className={c.der ? 'der' : ''}>{c.render ? c.render(f) : String(c.valor ? c.valor(f) : (f as any)[c.clave] ?? '—')}</td>)}
          </tr>))}</tbody>
      </table>
    </div>
  );
}

/* ================= Vacío / error / carga ================= */
export const Vacio = (p: { titulo: string; children?: ReactNode; accion?: ReactNode }) =>
  <div className="k-vacio" role="status"><b>{p.titulo}</b>{p.children && <p>{p.children}</p>}{p.accion}</div>;

/** El error dice qué pasó y qué hacer; no pide disculpas. */
export const ErrorCaja = (p: { titulo?: string; detalle?: string | null; onReintentar?: () => void }) =>
  <div className="k-error" role="alert"><b>{p.titulo ?? 'No se pudieron cargar los datos'}</b>{p.detalle && <p>{p.detalle}</p>}
    {p.onReintentar && <button className="k-btn" onClick={p.onReintentar}>Reintentar</button>}</div>;

export const Esqueleto = ({ lineas = 4 }: { lineas?: number }) =>
  <div className="k-esqueleto" aria-busy="true" aria-label="Cargando">{Array.from({ length: lineas }, (_, i) => <i key={i} style={{ width: `${90 - (i % 3) * 18}%` }} />)}</div>;

/** Envuelve una vista con los 4 estados de useRecurso. */
export function ConEstados<T>(p: { r: { estado: Estado; datos: T | null; error: string | null; recargar: () => void }; vacio: ReactNode; lineas?: number; children: (d: T) => ReactNode }) {
  if (p.r.estado === 'cargando') return <Esqueleto lineas={p.lineas} />;
  if (p.r.estado === 'error') return <ErrorCaja detalle={p.r.error} onReintentar={p.r.recargar} />;
  if (p.r.estado === 'vacio' || p.r.datos == null) return <>{p.vacio}</>;
  return <>{p.children(p.r.datos)}</>;
}

/* ================= Feed en vivo ================= */
export type ItemFeed = { id: string | number; tono: Tono; titulo: string; detalle?: ReactNode; cuando: Date | string | number; etiqueta?: string; nuevo?: boolean };
export function Feed(p: { items: ItemFeed[]; acciones?: (i: ItemFeed) => ReactNode; vacio?: ReactNode; max?: number }) {
  useReloj(15000);
  if (!p.items.length) return <>{p.vacio ?? <Vacio titulo="Sin eventos por ahora">Aquí aparecerán en tiempo real.</Vacio>}</>;
  return (
    <ul className="k-feed" aria-live="polite">
      {p.items.slice(0, p.max ?? 30).map(i => (
        <li key={i.id} className={i.nuevo ? 'nuevo' : ''}>
          <Pill tono={i.tono}>{i.etiqueta ?? i.tono}</Pill>
          <span className="t">{i.titulo}</span>
          <time dateTime={new Date(i.cuando).toISOString()} title={new Date(i.cuando).toLocaleString()}>{relativo(i.cuando)}</time>
          {i.detalle && <span className="d">{i.detalle}</span>}
          {p.acciones && <span className="acc">{p.acciones(i)}</span>}
        </li>
      ))}
    </ul>
  );
}

/** Cuenta regresiva de SLA: "vence en 1 h 12 min" o "vencido hace 5 min". */
export function VenceEn({ fecha }: { fecha: Date | string | number }) {
  useReloj(30000);
  const min = (new Date(fecha).getTime() - Date.now()) / 60000;
  const tono: Tono = min < 0 ? 'critico' : min < 30 ? 'atencion' : 'ok';
  return <Pill tono={tono}>{min < 0 ? `vencido hace ${duracion(-min)}` : `vence en ${duracion(min)}`}</Pill>;
}


/* ================= Shell con barra lateral (estilo recomendado) =================
   Menú vertical agrupado con íconos y contadores, barra superior con el contexto (región, sede, tienda…),
   estado en vivo, idioma y usuario, y el enlace al panel del simulador abajo. En celular se vuelve un
   cajón con botón «Menú». Colores en tokens.css: --k-lateral, --k-lateral-2, --k-lateral-texto, --k-lateral-activo. */
export type ItemLateral = { etiqueta: string; href: string; icono?: string; cuenta?: number; actual?: boolean };
export type GrupoLateral = { titulo?: string; items: ItemLateral[] };
export function ShellLateral(p: {
  marca: ReactNode; grupos: GrupoLateral[]; contexto?: ReactNode; derecha?: ReactNode;
  usuario?: { nombre: string; detalle?: string }; onSalir?: () => void; textoSalir?: string;
  simulador?: { href: string; etiqueta?: string } | null; children: ReactNode;
  Enlace?: ComponentType<any>; hrefProp?: string;
}) {
  const E = p.Enlace ?? 'a', hp = p.hrefProp ?? 'href';
  const [abierto, setAbierto] = useState(false);
  return (
    <div className={cx('k-app', abierto && 'k-menu-abierto')}>
      <aside className="k-lateral" aria-label="Navegación principal">
        <div className="k-lateral-cab">{p.marca}</div>
        <nav className="k-lnav">
          {p.grupos.map((g, gi) => (
            <div key={g.titulo ?? gi} className="k-lgrupo">
              {g.titulo && <h2>{g.titulo}</h2>}
              <ul>{g.items.map(i => (
                <li key={i.href}>
                  <E {...{ [hp]: i.href }} className={i.actual ? 'activo' : undefined} aria-current={i.actual ? 'page' : undefined} onClick={() => setAbierto(false)}>
                    <Icono nombre={i.icono} /><span className="k-lnav-t">{i.etiqueta}</span>
                    {i.cuenta ? <span className="k-lcuenta" aria-label={`${i.cuenta} pendientes`}>{i.cuenta}</span> : null}
                  </E>
                </li>))}
              </ul>
            </div>
          ))}
        </nav>
        {p.simulador && <a className="k-lsim" href={p.simulador.href} target="_blank" rel="noopener noreferrer">
          <Icono nombre="simulador" /><span>{p.simulador.etiqueta ?? 'Simulador (demo)'}</span><small aria-hidden="true">↗</small></a>}
      </aside>
      <div className="k-velo" onClick={() => setAbierto(false)} aria-hidden="true" />
      <div className="k-cuerpo">
        <header className="k-lbarra">
          <button className="k-btn k-hamburguesa" onClick={() => setAbierto(a => !a)} aria-expanded={abierto}>Menú</button>
          {p.contexto && <div className="k-lctx">{p.contexto}</div>}
          <div className="k-lbarra-der">
            {p.derecha}
            {p.usuario && <div className="k-usuario"><b>{p.usuario.nombre}</b>{p.usuario.detalle && <span>{p.usuario.detalle}</span>}</div>}
            {p.onSalir && <button className="k-btn" onClick={p.onSalir}>{p.textoSalir ?? 'Cerrar sesión'}</button>}
          </div>
        </header>
        <main className="k-main">{p.children}</main>
      </div>
    </div>
  );
}

/** Íconos de trazo (24×24, color del texto). Genéricos + los más comunes por rubro; agrega los tuyos al mapa. */
const ICONOS: Record<string, ReactNode> = {
  panel: <><rect x="3" y="3" width="7" height="9" rx="1" /><rect x="14" y="3" width="7" height="5" rx="1" /><rect x="14" y="12" width="7" height="9" rx="1" /><rect x="3" y="16" width="7" height="5" rx="1" /></>,
  vivo: <><circle cx="12" cy="12" r="2.5" /><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9M16.5 7.5a6.4 6.4 0 0 1 0 9M4.6 4.6a10.5 10.5 0 0 0 0 14.8M19.4 4.6a10.5 10.5 0 0 1 0 14.8" /></>,
  alerta: <><path d="M12 3 2 20h20L12 3z" /><path d="M12 10v4M12 17v.5" /></>,
  cadena: <><rect x="2" y="9" width="8" height="6" rx="3" /><rect x="14" y="9" width="8" height="6" rx="3" /><path d="M9 12h6" /></>,
  grafica: <><path d="M3 3v18h18" /><path d="m7 14 4-4 3 3 5-6" /></>,
  globo: <><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18" /></>,
  lista: <><path d="M8 6h13M8 12h13M8 18h13" /><circle cx="4" cy="6" r="1" /><circle cx="4" cy="12" r="1" /><circle cx="4" cy="18" r="1" /></>,
  documento: <><path d="M6 2h9l5 5v15H6z" /><path d="M14 2v6h6M9 13h8M9 17h6" /></>,
  usuarios: <><circle cx="9" cy="8" r="3.5" /><path d="M2 21c0-4 3-6.5 7-6.5s7 2.5 7 6.5" /><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18.5 14.8c2 .8 3.5 2.7 3.5 6.2" /></>,
  config: <><circle cx="12" cy="12" r="3" /><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1" /></>,
  calendario: <><rect x="3" y="5" width="18" height="16" rx="2" /><path d="M3 10h18M8 3v4M16 3v4" /></>,
  mapa: <><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z" /><path d="M9 4v14M15 6v14" /></>,
  dinero: <><rect x="2" y="6" width="20" height="12" rx="2" /><circle cx="12" cy="12" r="3" /><path d="M6 10v4M18 10v4" /></>,
  caja: <><path d="M3 7h18M3 13h18M3 19h18M5 7v12M19 7v12" /><rect x="7" y="9" width="3" height="4" /><rect x="12" y="15" width="4" height="4" /></>,
  carrito: <><path d="M2 3h3l3 12h11l3-8H7" /><circle cx="9" cy="19" r="1.6" /><circle cx="18" cy="19" r="1.6" /></>,
  camion: <><path d="M2 6h11v10H2zM13 10h5l3 3v3h-8" /><circle cx="6" cy="18" r="2" /><circle cx="17" cy="18" r="2" /></>,
  fabrica: <><path d="M2 21V10l6 4V10l6 4V6l8 4v11z" /><path d="M6 17h2M11 17h2M16 17h2" /></>,
  salud: <><path d="M12 21s-8-4.8-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.2-8 11-8 11z" /><path d="M8 11h2l1.5-2.5L13 14l1.5-3H16" /></>,
  frio: <><path d="M12 2v20M4 7l16 10M20 7 4 17" /><path d="m9 4 3 2 3-2M9 20l3-2 3 2" /></>,
  hoja: <><path d="M5 19c2-9 8-13 15-14-1 8-5 14-13 14z" /><path d="M5 19c3-4 6-7 10-9" /></>,
  energia: <><path d="M13 2 4 14h7l-1 8 9-12h-7z" /></>,
  escudo: <><path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z" /><path d="m9 12 2 2 4-4" /></>,
  simulador: <><rect x="6" y="6" width="12" height="12" rx="2" /><rect x="10" y="10" width="4" height="4" /><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4" /></>,
};
export function Icono({ nombre }: { nombre?: string }) {
  return <svg className="k-icono" viewBox="0 0 24 24" aria-hidden="true">{ICONOS[nombre ?? ''] ?? <circle cx="12" cy="12" r="3" />}</svg>;
}

/* ================= Lectura de un dispositivo (monitor en vivo) =================
   Una tarjeta por dispositivo: qué mide en palabras, valor grande con unidad, estado en una pill,
   umbral o contexto, rango seguro dibujado y de dónde viene (id del dispositivo y hace cuánto). */
export function Rango(p: { valor: number; min: number; max: number; seguro?: [number, number]; unidad?: string; marcas?: number[] }) {
  const pos = (v: number) => `${Math.max(0, Math.min(100, ((v - p.min) / (p.max - p.min || 1)) * 100))}%`;
  const fuera = p.seguro ? p.valor < p.seguro[0] || p.valor > p.seguro[1] : false;
  const marcas = p.marcas ?? [p.min, ...(p.seguro ?? []), p.max];
  return (
    <div className={cx('k-rango', fuera && 'fuera')} aria-hidden="true">
      <div className="k-rango-pista">
        {p.seguro && <span className="k-rango-banda" style={{ insetInlineStart: pos(p.seguro[0]), width: `calc(${pos(p.seguro[1])} - ${pos(p.seguro[0])})` }} />}
        <span className="k-rango-marca" style={{ insetInlineStart: pos(p.valor) }} />
      </div>
      <div className="k-rango-eje">{marcas.map((m, i) => <span key={i}>{num(m)}{(i === 0 || i === marcas.length - 1) && p.unidad ? ` ${p.unidad}` : ''}</span>)}</div>
    </div>
  );
}
export function TarjetaLectura(p: {
  titulo: string; valor: number | string; unidad?: Unidad; dec?: number; estado?: { tono: Tono; texto: string };
  contexto?: ReactNode; origen?: string; cuando?: Date | string | number; rango?: { min: number; max: number; seguro?: [number, number] };
  nuevo?: boolean; simulado?: boolean;
}) {
  useReloj(15000);
  const n = typeof p.valor === 'number' ? p.valor : NaN;
  return (
    <li className={cx('k-lectura', p.nuevo && 'nuevo', p.estado && `t-${p.estado.tono}`)}>
      <header><b>{p.titulo}</b>{p.estado && <Pill tono={p.estado.tono}>{p.estado.texto}</Pill>}</header>
      <div className="k-lectura-v k-num">{typeof p.valor === 'number' ? num(p.valor, p.dec ?? 0) : p.valor}{p.unidad && <small>{uni(p.unidad, n)}</small>}</div>
      {p.rango && typeof p.valor === 'number' && <Rango valor={p.valor} {...p.rango} unidad={typeof p.unidad === 'string' ? p.unidad : undefined} />}
      {p.contexto && <div className="k-lectura-c">{p.contexto}</div>}
      {(p.origen || p.cuando) && <div className="k-lectura-o">{p.origen}{p.origen && p.cuando ? ', ' : ''}{p.cuando ? relativo(p.cuando) : ''}{p.simulado ? ' · simulado' : ''}</div>}
    </li>
  );
}
export const Lecturas = ({ children }: { children: ReactNode }) => <ul className="k-lecturas">{children}</ul>;

/* ================= Pendientes por prioridad ================= */
export function ResumenPrioridad(p: { conteos: Record<string, number>; orden?: string[]; tonos?: Record<string, Tono>; unidad?: Unidad; masAntiguo?: Date | string | number | null; href?: string }) {
  const orden = p.orden ?? ['P1', 'P2', 'P3', 'P4'];
  const tonos = p.tonos ?? { P1: 'critico', P2: 'atencion', P3: 'info', P4: 'neutro' };
  return (
    <ul className="k-prioridades">
      {orden.map(k => { const n = p.conteos[k] ?? 0; return (
        <li key={k}><Pill tono={tonos[k] ?? 'neutro'} sinPunto>{k}</Pill><b className="k-num">{num(n)} {uni(p.unidad ?? ['incidente', 'incidentes'], n)}</b></li>); })}
      {p.masAntiguo && <li className="k-prioridades-pie">Más antiguo abierto {relativo(p.masAntiguo)}</li>}
    </ul>
  );
}

/* ================= Login de la demo ================= */
export function LoginDemo(p: {
  marca: ReactNode; titular: string; texto?: string; arte?: ReactNode; error?: string | null; cargando?: boolean;
  usuarios?: { usuario: string; rol: string }[]; clave?: string; campoUsuario?: string;
  onEntrar: (usuario: string, clave: string) => void;
}) {
  const [u, setU] = useState(''); const [c, setC] = useState('');
  return (
    <div className="k-login">
      <section className="k-login-arte"><div>{p.marca}</div><div><h1>{p.titular}</h1>{p.texto && <p>{p.texto}</p>}</div>{p.arte}</section>
      <section className="k-login-form">
        <form onSubmit={e => { e.preventDefault(); p.onEntrar(u, c); }}>
          <h2>Iniciar sesión</h2>
          <label className="k-campo">{p.campoUsuario ?? 'Usuario o correo'}<input className="k-input" value={u} onChange={e => setU(e.target.value)} autoComplete="username" required /></label>
          <label className="k-campo">Clave<input className="k-input" type="password" value={c} onChange={e => setC(e.target.value)} autoComplete="current-password" required /></label>
          {p.error && <Aviso tono="critico">{p.error}</Aviso>}
          <button className="k-btn primario" disabled={p.cargando}>{p.cargando ? 'Entrando…' : 'Entrar'}</button>
        </form>
        {p.usuarios?.length ? <div className="k-login-demo"><b>Usuarios de la demo</b>{p.clave && <> · clave <code>{p.clave}</code></>}
          <ul>{p.usuarios.map(x => <li key={x.usuario}><button type="button" onClick={() => { setU(x.usuario); if (p.clave) setC(p.clave); }}>{x.usuario}<small>{x.rol}</small></button></li>)}</ul></div> : null}
      </section>
    </div>
  );
}
