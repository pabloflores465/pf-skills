import { useMemo, useState, type ComponentType, type ReactNode } from 'react';
import { duration, time, niceTicks, num, relative } from './format';
import { useWidth, useClock, type Connection, type LoadState } from './hooks';

/** Unit with plural: 'beds' or ['bed', 'beds'] (chosen according to n). */
export type Unit = string | [string, string];
const uni = (u: Unit | undefined, n: number) => (Array.isArray(u) ? (n === 1 ? u[0] : u[1]) : u);

export type Tone = 'ok' | 'warning' | 'critical' | 'info' | 'simulated' | 'neutral';
const cx = (...c: (string | false | null | undefined)[]) => c.filter(Boolean).join(' ');

/* ================= Shell ================= */
export type NavItem = { label: string; href: string; active?: boolean; count?: number };
export function Shell(p: {
  brand: ReactNode; nav: NavItem[]; user?: { name: string; detail?: string }; context?: ReactNode; children: ReactNode;
  /** Router link component (e.g. react-router's Link with hrefProp="to"). Defaults to <a>. */
  LinkComponent?: ComponentType<any>; hrefProp?: string;
}) {
  const E = p.LinkComponent ?? 'a', hp = p.hrefProp ?? 'href';
  return (
    <div className="k-shell">
      <header className="k-topbar">
        <div className="k-topbar-row">
          <span className="k-brand">{p.brand}</span>
          <nav className="k-nav" aria-label="Sections">
            {p.nav.map(i => (
              <E key={i.href} {...{ [hp]: i.href }} aria-current={i.active ? 'page' : undefined}>
                {i.label}{i.count ? <span className="k-count" aria-label={`${i.count} pending`}>{i.count}</span> : null}
              </E>
            ))}
          </nav>
          <div className="k-context">
            {p.context}
            {p.user && <div className="k-user"><b>{p.user.name}</b>{p.user.detail && <span>{p.user.detail}</span>}</div>}
          </div>
        </div>
      </header>
      <main className="k-main">{p.children}</main>
    </div>
  );
}

export function PageHeader(p: { title: string; description?: ReactNode; actions?: ReactNode; updatedAt?: Date | null; connection?: Connection }) {
  useClock(30000);
  return (
    <div className="k-header">
      <div><h1>{p.title}</h1>{p.description && <p>{p.description}</p>}</div>
      <div className="k-actions">
        {p.connection && <ConnectionStatus state={p.connection} />}
        {p.updatedAt && <span className="k-updated">Updated {relative(p.updatedAt)}</span>}
        {p.actions}
      </div>
    </div>
  );
}

export function Panel(p: { title?: string; description?: ReactNode; extra?: ReactNode; footer?: ReactNode; className?: string; children: ReactNode }) {
  return (
    <section className={cx('k-panel', p.className)}>
      {(p.title || p.extra) && <div className="k-panel-head"><div>{p.title && <h2>{p.title}</h2>}{p.description && <p>{p.description}</p>}</div>{p.extra}</div>}
      <div className="k-panel-body">{p.children}</div>
      {p.footer && <div className="k-panel-footer">{p.footer}</div>}
    </section>
  );
}

/* ================= State ================= */
export const Pill = (p: { tone?: Tone; children: ReactNode; noDot?: boolean }) =>
  <span className={cx('k-pill', p.tone, p.noDot && 'nodot')}>{p.children}</span>;

export const ConnectionStatus = ({ state }: { state: Connection }) => (
  <span className={cx('k-connection', state)} role="status">
    <i />{state === 'live' ? 'Live' : state === 'down' ? 'No connection, retrying…' : 'Connecting…'}
  </span>
);

export const Notice = (p: { tone?: 'info' | 'simulated' | 'warning' | 'critical'; children: ReactNode }) =>
  <div className={cx('k-notice', p.tone)} role={p.tone === 'critical' ? 'alert' : undefined}>{p.children}</div>;

/* ================= KPI ================= */
/** A number never stands alone: it carries a unit, context in words, a goal and a state. */
export function Kpi(p: {
  label: string; value: string | number; unit?: Unit; context?: ReactNode; goal?: string;
  tone?: Tone; statusText?: string; trend?: number[]; href?: string; onClick?: () => void;
}) {
  const body = (
    <>
      <div className="k-kpi-top"><span className="k-kpi-label">{p.label}</span>{p.statusText && <Pill tone={p.tone}>{p.statusText}</Pill>}</div>
      <div className="k-kpi-value"><b>{typeof p.value === 'number' ? num(p.value, Number.isInteger(p.value) ? 0 : 1) : p.value}</b>{p.unit && <span>{uni(p.unit, typeof p.value === 'number' ? p.value : NaN)}</span>}</div>
      {p.context && <div className="k-kpi-ctx">{p.context}</div>}
      {p.goal && <div className="k-kpi-meta">{p.goal}</div>}
      {p.trend && p.trend.length > 1 && <Sparkline values={p.trend} />}
    </>
  );
  const cls = cx('k-panel', 'k-kpi', p.tone && p.tone !== 'neutral' && p.tone);
  if (p.href) return <a className={cls} href={p.href}>{body}</a>;
  if (p.onClick) return <button className={cls} style={{ textAlign: 'left', cursor: 'pointer' }} onClick={p.onClick}>{body}</button>;
  return <div className={cls}>{body}</div>;
}

export function Sparkline({ values }: { values: number[] }) {
  const w = 200, h = 30, min = Math.min(...values), max = Math.max(...values), r = max - min || 1;
  const pts = values.map((v, i) => [i / (values.length - 1) * w, h - 3 - (v - min) / r * (h - 6)]);
  const d = pts.map((q, i) => `${i ? 'L' : 'M'}${q[0].toFixed(1)} ${q[1].toFixed(1)}`).join(' ');
  const [ux, uy] = pts[pts.length - 1];
  return (
    <svg viewBox={`0 0 ${w} ${h}`} preserveAspectRatio="none" aria-hidden="true">
      <path d={`${d} L${w} ${h} L0 ${h} Z`} fill="var(--k-accent-soft)" stroke="none" />
      <path d={d} fill="none" stroke="var(--k-accent)" strokeWidth="1.5" vectorEffect="non-scaling-stroke" />
      <circle cx={ux} cy={uy} r="2.5" fill="var(--k-accent)" />
    </svg>
  );
}

/* ================= Meters (used capacity) ================= */
/** ALWAYS shows the absolute value ("4 of 22 beds") in addition to the percentage. */
export function Meters(p: {
  items: { label: string; value: number; total: number; detail?: string }[];
  unit: Unit; /** fraction from which it is a warning / critical */ warning?: number; critical?: number; mark?: number;
}) {
  const wa = p.warning ?? 0.75, cr = p.critical ?? 0.9;
  return (
    <ul className="k-meters">
      {p.items.map(i => {
        const f = i.total ? i.value / i.total : 0, tone = f >= cr ? 'critical' : f >= wa ? 'warning' : '';
        return (
          <li key={i.label} className="k-meter">
            <span className="n">{i.label}</span>
            <span className={cx('k-track', tone)} role="meter" aria-valuemin={0} aria-valuemax={i.total} aria-valuenow={i.value} aria-label={i.label}>
              <i style={{ width: `${Math.min(100, f * 100)}%` }} />{p.mark != null && <b style={{ left: `${p.mark * 100}%` }} title={`Threshold ${Math.round(p.mark * 100)} %`} />}
            </span>
            <span className="v">{num(i.value)} of {num(i.total)} {uni(p.unit, i.total)}<small>{Math.round(f * 100)} %</small></span>
            {i.detail && <span className="d">{i.detail}</span>}
          </li>
        );
      })}
    </ul>
  );
}

/* ================= Series chart (actual vs forecast) ================= */
export type Point = { x: number | Date; y: number | null };
export type Series = { name: string; points: Point[]; style?: 'line' | 'dashed'; color?: string };
export function SeriesChart(p: {
  series: Series[]; band?: { name: string; lower: Point[]; upper: Point[] };
  yAxis: { title: string; unit?: string; min?: number; max?: number; dec?: number };
  xAxis: { title: string; format?: (x: number) => string };
  threshold?: { value: number; label: string }; now?: number | Date; height?: number; summary: string;
}) {
  const [ref, W] = useWidth<HTMLDivElement>();
  const [hover, setHover] = useState<number | null>(null);
  const H = p.height ?? 240, m = { l: 52, r: 16, t: 14, b: 44 };
  const xv = (x: number | Date) => (x instanceof Date ? x.getTime() : x);
  const all = [...p.series.flatMap(s => s.points), ...(p.band ? [...p.band.lower, ...p.band.upper] : [])];
  const xs = [...new Set(p.series.flatMap(s => s.points.map(q => xv(q.x))))].sort((a, b) => a - b);
  const ys = all.map(q => q.y).filter((y): y is number => y != null).concat(p.threshold ? [p.threshold.value] : []);
  const ticksY = niceTicks(p.yAxis.min ?? Math.min(0, ...ys), p.yAxis.max ?? Math.max(...ys), 4);
  const y0 = ticksY[0], y1 = ticksY[ticksY.length - 1], x0 = xs[0], x1 = xs[xs.length - 1];
  // Time with seconds if the series lasts less than 10 min (otherwise every tick would show the same time).
  const fx = p.xAxis.format ?? ((x: number) => (x > 1e11 ? time(x, x1 - x0 < 600_000) : num(x)));
  const X = (x: number) => m.l + (x1 === x0 ? 0.5 : (x - x0) / (x1 - x0)) * (W - m.l - m.r);
  const Y = (y: number) => m.t + (1 - (y - y0) / (y1 - y0 || 1)) * (H - m.t - m.b);
  const path = (pts: Point[]) => pts.reduce((acc, q, i) => q.y == null ? acc : acc + `${acc && pts[i - 1]?.y != null ? 'L' : 'M'}${X(xv(q.x)).toFixed(1)} ${Y(q.y).toFixed(1)} `, '');
  const colors = ['var(--k-series-1)', 'var(--k-series-2)', 'var(--k-series-3)'];
  const nX = Math.max(2, Math.min(xs.length, Math.floor((W - m.l - m.r) / 90)));
  // X-axis ticks: spaced out, without repeated labels and without the next-to-last one if it overlaps the last.
  const ticksX = xs.filter((_, i) => xs.length <= nX || i % Math.ceil(xs.length / nX) === 0 || i === xs.length - 1)
    .filter((t, i, a) => i === 0 || fx(t) !== fx(a[i - 1]))
    .filter((t, i, a) => i !== a.length - 2 || X(a[a.length - 1]) - X(t) >= 70);
  // "now" inside the plot area; the text sticks to the left of the line if it does not fit on the right.
  const xNow = p.now != null ? Math.min(W - m.r, Math.max(m.l, X(xv(p.now)))) : null;
  const nowLeft = xNow != null && xNow > W - m.r - 40;
  const dec = p.yAxis.dec ?? (y1 - y0 < 10 ? 1 : 0);
  const move = (e: React.PointerEvent<SVGSVGElement>) => {
    const r = e.currentTarget.getBoundingClientRect(), x = (e.clientX - r.left) * (W / r.width);
    let best = 0; xs.forEach((v, i) => { if (Math.abs(X(v) - x) < Math.abs(X(xs[best]) - x)) best = i; }); setHover(best);
  };
  const xh = hover != null ? xs[hover] : null;
  return (
    <div className="k-chart" ref={ref}>
      <div className="k-legend">
        {p.series.map((s, i) => <span key={s.name}><i className={s.style === 'dashed' ? 'dashed' : ''} style={{ borderColor: s.color ?? colors[i % 3] }} />{s.name}</span>)}
        {p.band && <span><i className="band" style={{ background: 'var(--k-series-2)' }} />{p.band.name}</span>}
      </div>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} role="img" aria-label={p.summary} onPointerMove={move} onPointerLeave={() => setHover(null)}>
        <g className="grid">{ticksY.map(t => <line key={t} x1={m.l} x2={W - m.r} y1={Y(t)} y2={Y(t)} />)}</g>
        <g className="axis">
          {ticksY.map(t => <text key={t} x={m.l - 8} y={Y(t) + 4} textAnchor="end">{num(t, dec)}</text>)}
          {ticksX.map(t => <text key={t} x={X(t)} y={H - m.b + 18} textAnchor={X(t) > W - m.r - 30 ? 'end' : 'middle'}>{fx(t)}</text>)}
        </g>
        <line className="base" x1={m.l} x2={W - m.r} y1={H - m.b} y2={H - m.b} />
        <text className="axis-title" x={m.l} y={H - 6}>{p.xAxis.title}</text>
        <text className="axis-title" transform={`translate(12 ${m.t + (H - m.t - m.b) / 2}) rotate(-90)`} textAnchor="middle">{p.yAxis.title}{p.yAxis.unit ? ` (${p.yAxis.unit})` : ''}</text>
        {p.band && <path d={`${path(p.band.upper)} ${[...p.band.lower].reverse().map(q => q.y == null ? '' : `L${X(xv(q.x))} ${Y(q.y)}`).join(' ')} Z`} fill="var(--k-series-2)" opacity={0.15} />}
        {p.threshold && <g className="threshold"><line x1={m.l} x2={W - m.r} y1={Y(p.threshold.value)} y2={Y(p.threshold.value)} /><text x={W - m.r} y={Y(p.threshold.value) - 5} textAnchor="end">{p.threshold.label}</text></g>}
        {xNow != null && <g className="now"><line x1={xNow} x2={xNow} y1={m.t} y2={H - m.b} /><text x={nowLeft ? xNow - 4 : xNow + 4} y={m.t + 10} textAnchor={nowLeft ? 'end' : 'start'}>now</text></g>}
        {p.series.map((s, i) => <path key={s.name} d={path(s.points)} fill="none" stroke={s.color ?? colors[i % 3]} strokeWidth={2} strokeDasharray={s.style === 'dashed' ? '6 4' : undefined} strokeLinejoin="round" />)}
        {p.series.map((s, i) => { const u = [...s.points].reverse().find(q => q.y != null); return u && <circle key={s.name} cx={X(xv(u.x))} cy={Y(u.y!)} r={3.5} fill={s.color ?? colors[i % 3]} />; })}
        {xh != null && <line x1={X(xh)} x2={X(xh)} y1={m.t} y2={H - m.b} stroke="var(--k-border-strong)" />}
      </svg>
      {xh != null && (
        <div className="k-tooltip" style={{ left: `${X(xh) / W * 100}%`, top: m.t + 10 }}>
          <b>{fx(xh)}</b>
          {p.series.map(s => { const q = s.points.find(q => xv(q.x) === xh); return q && q.y != null ? <div key={s.name}><span>{s.name}</span><span>{num(q.y, dec)} {p.yAxis.unit ?? ''}</span></div> : null; })}
        </div>
      )}
    </div>
  );
}

/* ================= Factors of an explainable model ================= */
/** Why a score came out that way. `labels` is mandatory: it translates each variable into human
 *  language ("Unsupported operating system", not `unsupported_os` or "Unsupported os"); if one is
 *  missing you see "missing label" and screenshots.mjs flags it. `contribution` is in percentage
 *  points of probability (pp: how much the score changes with and without the factor), never in
 *  log-odds. Values with a contribution of ~0 are hidden. */
export function Factors(p: { items: { variable: string; contribution: number }[]; labels: Record<string, string>; higherIsBad?: boolean; max?: number }) {
  const items = p.items.filter(i => Math.abs(i.contribution) >= 0.05).sort((a, b) => Math.abs(b.contribution) - Math.abs(a.contribution)).slice(0, p.max ?? 6);
  const top = Math.max(1, ...items.map(i => Math.abs(i.contribution)));
  return (
    <ul className="k-meters">
      {items.map(i => (
        <li key={i.variable} className="k-meter">
          <span className="n">{p.labels[i.variable] ?? `missing label: ${i.variable}`}</span>
          <span className={cx('k-track', (i.contribution > 0) === (p.higherIsBad ?? true) ? 'critical' : '')}><i style={{ width: `${Math.abs(i.contribution) / top * 100}%` }} /></span>
          <span className="v">{i.contribution > 0 ? '+' : '−'}{num(Math.abs(i.contribution), 1)} pp</span>
        </li>))}
    </ul>
  );
}

/* ================= Table ================= */
export type Column<T> = { key: string; title: string; right?: boolean; value?: (f: T) => string | number; render?: (f: T) => ReactNode; sortable?: boolean };
export function Table<T>(p: { columns: Column<T>[]; rows: T[]; rowKey: (f: T) => string | number; tone?: (f: T) => Tone | undefined; onRow?: (f: T) => void; empty?: ReactNode; title: string }) {
  const [order, setOrder] = useState<{ c: string; asc: boolean } | null>(null);
  const rows = useMemo(() => {
    if (!order) return p.rows;
    const col = p.columns.find(c => c.key === order.c); if (!col) return p.rows;
    const v = (f: T) => col.value ? col.value(f) : (f as any)[col.key];
    return [...p.rows].sort((a, b) => (v(a) > v(b) ? 1 : v(a) < v(b) ? -1 : 0) * (order.asc ? 1 : -1));
  }, [p.rows, p.columns, order]);
  if (!p.rows.length && p.empty) return <>{p.empty}</>;
  return (
    <div className="k-table-wrap">
      <table className="k-table">
        <caption style={{ position: 'absolute', left: -9999 }}>{p.title}</caption>
        <thead><tr>{p.columns.map(c => (
          <th key={c.key} className={c.right ? 'right' : ''} aria-sort={order?.c === c.key ? (order.asc ? 'ascending' : 'descending') : undefined}>
            {c.sortable === false ? c.title : <button onClick={() => setOrder(o => ({ c: c.key, asc: o?.c === c.key ? !o.asc : true }))}>{c.title}{order?.c === c.key ? (order.asc ? ' ↑' : ' ↓') : ''}</button>}
          </th>))}</tr></thead>
        <tbody>{rows.map(f => (
          <tr key={p.rowKey(f)} className={cx(p.tone?.(f), p.onRow && 'clickable')} onClick={p.onRow ? () => p.onRow!(f) : undefined} tabIndex={p.onRow ? 0 : undefined}
            onKeyDown={p.onRow ? e => { if (e.key === 'Enter') p.onRow!(f); } : undefined}>
            {p.columns.map(c => <td key={c.key} className={c.right ? 'right' : ''}>{c.render ? c.render(f) : String(c.value ? c.value(f) : (f as any)[c.key] ?? '—')}</td>)}
          </tr>))}</tbody>
      </table>
    </div>
  );
}

/* ================= Empty / error / loading ================= */
export const Empty = (p: { title: string; children?: ReactNode; action?: ReactNode }) =>
  <div className="k-empty" role="status"><b>{p.title}</b>{p.children && <p>{p.children}</p>}{p.action}</div>;

/** The error says what happened and what to do; it does not apologize. */
export const ErrorBox = (p: { title?: string; detail?: string | null; onRetry?: () => void }) =>
  <div className="k-error" role="alert"><b>{p.title ?? 'The data could not be loaded'}</b>{p.detail && <p>{p.detail}</p>}
    {p.onRetry && <button className="k-btn" onClick={p.onRetry}>Retry</button>}</div>;

export const Skeleton = ({ lines = 4 }: { lines?: number }) =>
  <div className="k-skeleton" aria-busy="true" aria-label="Loading">{Array.from({ length: lines }, (_, i) => <i key={i} style={{ width: `${90 - (i % 3) * 18}%` }} />)}</div>;

/** Wraps a view with the 4 states of useResource. */
export function WithStates<T>(p: { r: { state: LoadState; data: T | null; error: string | null; reload: () => void }; empty: ReactNode; lines?: number; children: (d: T) => ReactNode }) {
  if (p.r.state === 'loading') return <Skeleton lines={p.lines} />;
  if (p.r.state === 'error') return <ErrorBox detail={p.r.error} onRetry={p.r.reload} />;
  if (p.r.state === 'empty' || p.r.data == null) return <>{p.empty}</>;
  return <>{p.children(p.r.data)}</>;
}

/* ================= Live feed ================= */
export type FeedItem = { id: string | number; tone: Tone; title: string; detail?: ReactNode; when: Date | string | number; label?: string; isNew?: boolean };
export function Feed(p: { items: FeedItem[]; actions?: (i: FeedItem) => ReactNode; empty?: ReactNode; max?: number }) {
  useClock(15000);
  if (!p.items.length) return <>{p.empty ?? <Empty title="No events yet">They will appear here in real time.</Empty>}</>;
  return (
    <ul className="k-feed" aria-live="polite">
      {p.items.slice(0, p.max ?? 30).map(i => (
        <li key={i.id} className={i.isNew ? 'new' : ''}>
          <Pill tone={i.tone}>{i.label ?? i.tone}</Pill>
          <span className="t">{i.title}</span>
          <time dateTime={new Date(i.when).toISOString()} title={new Date(i.when).toLocaleString()}>{relative(i.when)}</time>
          {i.detail && <span className="d">{i.detail}</span>}
          {p.actions && <span className="actions">{p.actions(i)}</span>}
        </li>
      ))}
    </ul>
  );
}

/** SLA countdown: "due in 1 h 12 min" or "overdue by 5 min". */
export function DueIn({ date }: { date: Date | string | number }) {
  useClock(30000);
  const min = (new Date(date).getTime() - Date.now()) / 60000;
  const tone: Tone = min < 0 ? 'critical' : min < 30 ? 'warning' : 'ok';
  return <Pill tone={tone}>{min < 0 ? `overdue by ${duration(-min)}` : `due in ${duration(min)}`}</Pill>;
}


/* ================= Shell with a sidebar (recommended style) =================
   Grouped vertical menu with icons and counters, top bar with the context (region, site, store…),
   live status, language and user, and the link to the simulator panel at the bottom. On mobile it
   becomes a drawer with a "Menu" button. Colors in tokens.css: --k-sidebar, --k-sidebar-2,
   --k-sidebar-text, --k-sidebar-active. */
export type SidebarItem = { label: string; href: string; icon?: string; count?: number; active?: boolean };
export type SidebarGroup = { title?: string; items: SidebarItem[] };
export function SidebarShell(p: {
  brand: ReactNode; groups: SidebarGroup[]; context?: ReactNode; right?: ReactNode;
  user?: { name: string; detail?: string }; onLogout?: () => void; logoutLabel?: string;
  simulator?: { href: string; label?: string } | null; children: ReactNode;
  LinkComponent?: ComponentType<any>; hrefProp?: string;
}) {
  const E = p.LinkComponent ?? 'a', hp = p.hrefProp ?? 'href';
  const [open, setOpen] = useState(false);
  return (
    <div className={cx('k-app', open && 'k-menu-open')}>
      <aside className="k-sidebar" aria-label="Main navigation">
        <div className="k-sidebar-head">{p.brand}</div>
        <nav className="k-sidebar-nav">
          {p.groups.map((g, gi) => (
            <div key={g.title ?? gi} className="k-sidebar-group">
              {g.title && <h2>{g.title}</h2>}
              <ul>{g.items.map(i => (
                <li key={i.href}>
                  <E {...{ [hp]: i.href }} className={i.active ? 'active' : undefined} aria-current={i.active ? 'page' : undefined} onClick={() => setOpen(false)}>
                    <Icon name={i.icon} /><span className="k-sidebar-nav-text">{i.label}</span>
                    {i.count ? <span className="k-sidebar-count" aria-label={`${i.count} pending`}>{i.count}</span> : null}
                  </E>
                </li>))}
              </ul>
            </div>
          ))}
        </nav>
        {p.simulator && <a className="k-sidebar-sim" href={p.simulator.href} target="_blank" rel="noopener noreferrer">
          <Icon name="simulator" /><span>{p.simulator.label ?? 'Simulator (demo)'}</span><small aria-hidden="true">↗</small></a>}
      </aside>
      <div className="k-veil" onClick={() => setOpen(false)} aria-hidden="true" />
      <div className="k-body">
        <header className="k-sidebar-topbar">
          <button className="k-btn k-hamburger" onClick={() => setOpen(a => !a)} aria-expanded={open}>Menu</button>
          {p.context && <div className="k-sidebar-context">{p.context}</div>}
          <div className="k-sidebar-topbar-right">
            {p.right}
            {p.user && <div className="k-user"><b>{p.user.name}</b>{p.user.detail && <span>{p.user.detail}</span>}</div>}
            {p.onLogout && <button className="k-btn" onClick={p.onLogout}>{p.logoutLabel ?? 'Sign out'}</button>}
          </div>
        </header>
        <main className="k-main">{p.children}</main>
      </div>
    </div>
  );
}

/** Stroke icons (24×24, text color). Generic + the most common ones per industry; add yours to the map. */
const ICONS: Record<string, ReactNode> = {
  dashboard: <><rect x="3" y="3" width="7" height="9" rx="1" /><rect x="14" y="3" width="7" height="5" rx="1" /><rect x="14" y="12" width="7" height="9" rx="1" /><rect x="3" y="16" width="7" height="5" rx="1" /></>,
  live: <><circle cx="12" cy="12" r="2.5" /><path d="M7.5 7.5a6.4 6.4 0 0 0 0 9M16.5 7.5a6.4 6.4 0 0 1 0 9M4.6 4.6a10.5 10.5 0 0 0 0 14.8M19.4 4.6a10.5 10.5 0 0 1 0 14.8" /></>,
  alert: <><path d="M12 3 2 20h20L12 3z" /><path d="M12 10v4M12 17v.5" /></>,
  chain: <><rect x="2" y="9" width="8" height="6" rx="3" /><rect x="14" y="9" width="8" height="6" rx="3" /><path d="M9 12h6" /></>,
  chart: <><path d="M3 3v18h18" /><path d="m7 14 4-4 3 3 5-6" /></>,
  globe: <><circle cx="12" cy="12" r="9" /><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18" /></>,
  list: <><path d="M8 6h13M8 12h13M8 18h13" /><circle cx="4" cy="6" r="1" /><circle cx="4" cy="12" r="1" /><circle cx="4" cy="18" r="1" /></>,
  document: <><path d="M6 2h9l5 5v15H6z" /><path d="M14 2v6h6M9 13h8M9 17h6" /></>,
  users: <><circle cx="9" cy="8" r="3.5" /><path d="M2 21c0-4 3-6.5 7-6.5s7 2.5 7 6.5" /><path d="M16 4.5a3.5 3.5 0 0 1 0 7M18.5 14.8c2 .8 3.5 2.7 3.5 6.2" /></>,
  settings: <><circle cx="12" cy="12" r="3" /><path d="M12 2v3M12 19v3M2 12h3M19 12h3M4.9 4.9 7 7M17 17l2.1 2.1M4.9 19.1 7 17M17 7l2.1-2.1" /></>,
  calendar: <><rect x="3" y="5" width="18" height="16" rx="2" /><path d="M3 10h18M8 3v4M16 3v4" /></>,
  map: <><path d="M9 4 3 6v14l6-2 6 2 6-2V4l-6 2-6-2z" /><path d="M9 4v14M15 6v14" /></>,
  money: <><rect x="2" y="6" width="20" height="12" rx="2" /><circle cx="12" cy="12" r="3" /><path d="M6 10v4M18 10v4" /></>,
  box: <><path d="M3 7h18M3 13h18M3 19h18M5 7v12M19 7v12" /><rect x="7" y="9" width="3" height="4" /><rect x="12" y="15" width="4" height="4" /></>,
  cart: <><path d="M2 3h3l3 12h11l3-8H7" /><circle cx="9" cy="19" r="1.6" /><circle cx="18" cy="19" r="1.6" /></>,
  truck: <><path d="M2 6h11v10H2zM13 10h5l3 3v3h-8" /><circle cx="6" cy="18" r="2" /><circle cx="17" cy="18" r="2" /></>,
  factory: <><path d="M2 21V10l6 4V10l6 4V6l8 4v11z" /><path d="M6 17h2M11 17h2M16 17h2" /></>,
  health: <><path d="M12 21s-8-4.8-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 6.2-8 11-8 11z" /><path d="M8 11h2l1.5-2.5L13 14l1.5-3H16" /></>,
  cold: <><path d="M12 2v20M4 7l16 10M20 7 4 17" /><path d="m9 4 3 2 3-2M9 20l3-2 3 2" /></>,
  leaf: <><path d="M5 19c2-9 8-13 15-14-1 8-5 14-13 14z" /><path d="M5 19c3-4 6-7 10-9" /></>,
  energy: <><path d="M13 2 4 14h7l-1 8 9-12h-7z" /></>,
  shield: <><path d="M12 2 4 5v6c0 5 3.4 9.4 8 11 4.6-1.6 8-6 8-11V5z" /><path d="m9 12 2 2 4-4" /></>,
  simulator: <><rect x="6" y="6" width="12" height="12" rx="2" /><rect x="10" y="10" width="4" height="4" /><path d="M9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4" /></>,
};
export function Icon({ name }: { name?: string }) {
  return <svg className="k-icon" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name ?? ''] ?? <circle cx="12" cy="12" r="3" />}</svg>;
}

/* ================= Device reading (live monitor) =================
   One card per device: what it measures in words, large value with unit, state in a pill,
   threshold or context, safe range drawn, and where it comes from (device id and how long ago). */
export function Range(p: { value: number; min: number; max: number; safe?: [number, number]; unit?: string; marks?: number[] }) {
  const pos = (v: number) => `${Math.max(0, Math.min(100, ((v - p.min) / (p.max - p.min || 1)) * 100))}%`;
  const out = p.safe ? p.value < p.safe[0] || p.value > p.safe[1] : false;
  const marks = p.marks ?? [p.min, ...(p.safe ?? []), p.max];
  return (
    <div className={cx('k-range', out && 'out')} aria-hidden="true">
      <div className="k-range-track">
        {p.safe && <span className="k-range-band" style={{ insetInlineStart: pos(p.safe[0]), width: `calc(${pos(p.safe[1])} - ${pos(p.safe[0])})` }} />}
        <span className="k-range-mark" style={{ insetInlineStart: pos(p.value) }} />
      </div>
      <div className="k-range-axis">{marks.map((m, i) => <span key={i}>{num(m)}{(i === 0 || i === marks.length - 1) && p.unit ? ` ${p.unit}` : ''}</span>)}</div>
    </div>
  );
}
export function ReadingCard(p: {
  title: string; value: number | string; unit?: Unit; dec?: number; state?: { tone: Tone; text: string };
  context?: ReactNode; source?: string; when?: Date | string | number; range?: { min: number; max: number; safe?: [number, number] };
  isNew?: boolean; simulated?: boolean;
}) {
  useClock(15000);
  const n = typeof p.value === 'number' ? p.value : NaN;
  return (
    <li className={cx('k-reading', p.isNew && 'new', p.state && `t-${p.state.tone}`)}>
      <header><b>{p.title}</b>{p.state && <Pill tone={p.state.tone}>{p.state.text}</Pill>}</header>
      <div className="k-reading-value k-num">{typeof p.value === 'number' ? num(p.value, p.dec ?? 0) : p.value}{p.unit && <small>{uni(p.unit, n)}</small>}</div>
      {p.range && typeof p.value === 'number' && <Range value={p.value} {...p.range} unit={typeof p.unit === 'string' ? p.unit : undefined} />}
      {p.context && <div className="k-reading-context">{p.context}</div>}
      {(p.source || p.when) && <div className="k-reading-source">{p.source}{p.source && p.when ? ', ' : ''}{p.when ? relative(p.when) : ''}{p.simulated ? ' · simulated' : ''}</div>}
    </li>
  );
}
export const Readings = ({ children }: { children: ReactNode }) => <ul className="k-readings">{children}</ul>;

/* ================= Pending items by priority ================= */
export function PrioritySummary(p: { counts: Record<string, number>; order?: string[]; tones?: Record<string, Tone>; unit?: Unit; oldest?: Date | string | number | null; href?: string }) {
  const order = p.order ?? ['P1', 'P2', 'P3', 'P4'];
  const tones = p.tones ?? { P1: 'critical', P2: 'warning', P3: 'info', P4: 'neutral' };
  return (
    <ul className="k-priorities">
      {order.map(k => { const n = p.counts[k] ?? 0; return (
        <li key={k}><Pill tone={tones[k] ?? 'neutral'} noDot>{k}</Pill><b className="k-num">{num(n)} {uni(p.unit ?? ['incident', 'incidents'], n)}</b></li>); })}
      {p.oldest && <li className="k-priorities-footer">Oldest open {relative(p.oldest)}</li>}
    </ul>
  );
}

/* ================= Demo login ================= */
export function DemoLogin(p: {
  brand: ReactNode; headline: string; text?: string; art?: ReactNode; error?: string | null; loading?: boolean;
  users?: { user: string; role: string }[]; password?: string; userField?: string;
  onSubmit: (user: string, password: string) => void;
}) {
  const [u, setU] = useState(''); const [c, setC] = useState('');
  return (
    <div className="k-login">
      <section className="k-login-art"><div>{p.brand}</div><div><h1>{p.headline}</h1>{p.text && <p>{p.text}</p>}</div>{p.art}</section>
      <section className="k-login-form">
        <form onSubmit={e => { e.preventDefault(); p.onSubmit(u, c); }}>
          <h2>Sign in</h2>
          <label className="k-field">{p.userField ?? 'User or email'}<input className="k-input" value={u} onChange={e => setU(e.target.value)} autoComplete="username" required /></label>
          <label className="k-field">Password<input className="k-input" type="password" value={c} onChange={e => setC(e.target.value)} autoComplete="current-password" required /></label>
          {p.error && <Notice tone="critical">{p.error}</Notice>}
          <button className="k-btn primary" disabled={p.loading}>{p.loading ? 'Signing in…' : 'Sign in'}</button>
        </form>
        {p.users?.length ? <div className="k-login-demo"><b>Demo users</b>{p.password && <> · password <code>{p.password}</code></>}
          <ul>{p.users.map(x => <li key={x.user}><button type="button" onClick={() => { setU(x.user); if (p.password) setC(p.password); }}>{x.user}<small>{x.role}</small></button></li>)}</ul></div> : null}
      </section>
    </div>
  );
}
