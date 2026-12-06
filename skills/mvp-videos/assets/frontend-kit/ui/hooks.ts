import { useCallback, useEffect, useRef, useState, useSyncExternalStore } from 'react';

export type Estado = 'cargando' | 'vacio' | 'error' | 'ok';

/** Carga un recurso y expone SIEMPRE uno de los 4 estados de pantalla. */
export function useRecurso<T>(cargar: () => Promise<T>, deps: unknown[] = [], esVacio?: (d: T) => boolean) {
  const [estado, setEstado] = useState<Estado>('cargando');
  const [datos, setDatos] = useState<T | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [actualizado, setActualizado] = useState<Date | null>(null);
  const vivo = useRef(true);
  const recargar = useCallback(async (silencioso = false) => {
    if (!silencioso) setEstado('cargando');
    try {
      const d = await cargar();
      if (!vivo.current) return;
      setDatos(d); setError(null); setActualizado(new Date());
      const vacio = esVacio ? esVacio(d) : Array.isArray(d) && d.length === 0;
      setEstado(vacio ? 'vacio' : 'ok');
    } catch (e) {
      if (!vivo.current) return;
      setError(e instanceof Error ? e.message : String(e)); setEstado('error');
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, deps);
  useEffect(() => { vivo.current = true; recargar(); return () => { vivo.current = false; }; }, [recargar]);
  return { estado, datos, error, actualizado, recargar };
}

export type Conexion = 'conectando' | 'viva' | 'caida';

/** Server-Sent Events con reconexión. handlers: { alerta: (data) => …, incidente: … } */
export function useSSE(url: string, handlers: Record<string, (data: any) => void>) {
  const [conexion, setConexion] = useState<Conexion>('conectando');
  const ref = useRef(handlers); ref.current = handlers;
  useEffect(() => {
    let es: EventSource | null = null, cerrado = false, t: ReturnType<typeof setTimeout> | undefined;
    const abrir = () => {
      es = new EventSource(url);
      es.onopen = () => setConexion('viva');
      es.onerror = () => { setConexion('caida'); es?.close(); if (!cerrado) t = setTimeout(abrir, 3000); };
      Object.keys(ref.current).forEach(ev => es!.addEventListener(ev, m => {
        try { ref.current[ev]?.(JSON.parse((m as MessageEvent).data)); } catch { ref.current[ev]?.((m as MessageEvent).data); }
      }));
    };
    abrir();
    return () => { cerrado = true; clearTimeout(t); es?.close(); };
  }, [url]);
  return conexion;
}

/** Re-renderiza cada `ms` (para tiempos relativos como "hace 2 min"). */
export function useReloj(ms = 30000) {
  const [, set] = useState(0);
  useEffect(() => { const i = setInterval(() => set(x => x + 1), ms); return () => clearInterval(i); }, [ms]);
}

/** Ancho de un contenedor (para gráficas responsivas). */
export function useAncho<T extends HTMLElement>() {
  const ref = useRef<T>(null);
  const [ancho, setAncho] = useState(600);
  useEffect(() => {
    if (!ref.current) return;
    const ro = new ResizeObserver(([e]) => setAncho(Math.max(240, Math.round(e.contentRect.width))));
    ro.observe(ref.current);
    return () => ro.disconnect();
  }, []);
  return [ref, ancho] as const;
}

/* ---------- contexto global (sede, tienda, planta, cuenta): una sola fuente de verdad ---------- */
let contextoActual: string | null = null;
const subsContexto = new Set<() => void>();
export const TODOS = null;   // valor del contexto para «toda la red» / «todas»
export function setContexto(v: string | null) { contextoActual = v; subsContexto.forEach(f => f()); }

/** El selector del Shell y cada pantalla leen y escriben el contexto con este hook. */
export function useContexto(): [string | null, (v: string | null) => void] {
  const v = useSyncExternalStore(f => { subsContexto.add(f); return () => { subsContexto.delete(f); }; }, () => contextoActual, () => contextoActual);
  return [v, setContexto];
}

/** Para vistas que necesitan UN valor concreto (no «todas»): si el selector está en «todas», lo cambia a
 *  `defecto`, de modo que el encabezado y el título de la página siempre dicen lo mismo. */
export function useContextoRequerido(defecto: string): string {
  const [v] = useContexto();
  useEffect(() => { if (v == null) setContexto(defecto); }, [v, defecto]);
  return v ?? defecto;
}
