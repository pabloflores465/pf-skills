import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from 'react';

export type LoadState = 'loading' | 'empty' | 'error' | 'ok';

/** Loads a resource and ALWAYS exposes one of the 4 screen states. */
export function useResource<T>(load: () => Promise<T>, deps: unknown[] = [], isEmpty?: (d: T) => boolean) {
  const [state, setState] = useState<LoadState>('loading');
  const [data, setData] = useState<T | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [updatedAt, setUpdatedAt] = useState<Date | null>(null);
  const alive = useRef(true);
  const reload = useCallback(async (silent = false) => {
    if (!silent) setState('loading');
    try {
      const d = await load();
      if (!alive.current) return;
      setData(d); setError(null); setUpdatedAt(new Date());
      const empty = isEmpty ? isEmpty(d) : Array.isArray(d) && d.length === 0;
      setState(empty ? 'empty' : 'ok');
    } catch (e) {
      if (!alive.current) return;
      setError(e instanceof Error ? e.message : String(e)); setState('error');
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  useEffect(() => { alive.current = true; reload(); return () => { alive.current = false; }; }, [reload]);
  return { state, data, error, updatedAt, reload };
}

export type Connection = 'connecting' | 'live' | 'down';

/** Server-Sent Events with reconnection. handlers: { alert: (data) => …, incident: … } */
export function useSSE(url: string, handlers: Record<string, (data: any) => void>) {
  const [connection, setConnection] = useState<Connection>('connecting');
  const ref = useRef(handlers); ref.current = handlers;
  useEffect(() => {
    let es: EventSource | null = null, closed = false, t: ReturnType<typeof setTimeout> | undefined;
    const open = () => {
      es = new EventSource(url);
      es.onopen = () => setConnection('live');
      es.onerror = () => { setConnection('down'); es?.close(); if (!closed) t = setTimeout(open, 3000); };
      Object.keys(ref.current).forEach(ev => es!.addEventListener(ev, m => {
        try { ref.current[ev]?.(JSON.parse((m as MessageEvent).data)); } catch { ref.current[ev]?.((m as MessageEvent).data); }
      }));
    };
    open();
    return () => { closed = true; clearTimeout(t); es?.close(); };
  }, [url]);
  return connection;
}

/** Re-renders every `ms` (for relative times such as "2 min ago"). */
export function useClock(ms = 30000) {
  const [, set] = useState(0);
  useEffect(() => { const i = setInterval(() => set(x => x + 1), ms); return () => clearInterval(i); }, [ms]);
}

/** Width of a container (for responsive charts). */
export function useWidth<T extends HTMLElement>() {
  const ref = useRef<T>(null);
  const [width, setWidth] = useState(600);
  useEffect(() => {
    if (!ref.current) return;
    const ro = new ResizeObserver(([e]) => setWidth(Math.max(240, Math.round(e.contentRect.width))));
    ro.observe(ref.current);
    return () => ro.disconnect();
  }, []);
  return [ref, width] as const;
}

/* ---------- global context (site, store, plant, account): a single source of truth ---------- */
let currentContext: string | null = null;
const contextSubs = new Set<() => void>();
export const ALL = null;   // context value for "the whole network" / "all"
export function setContext(v: string | null) { currentContext = v; contextSubs.forEach(f => f()); }

/** The shell selector and every screen read and write the context with this hook. */
export function useAppContext(): [string | null, (v: string | null) => void] {
  const v = useSyncExternalStore(f => { contextSubs.add(f); return () => { contextSubs.delete(f); }; }, () => currentContext, () => currentContext);
  return [v, setContext];
}

/** For views that need ONE specific value (not "all"): if the selector is on "all", it switches it to
 *  `fallback`, so the header and the page title always say the same thing. */
export function useRequiredContext(fallback: string): string {
  const [v] = useAppContext();
  useEffect(() => { if (v == null) setContext(fallback); }, [v, fallback]);
  return v ?? fallback;
}
