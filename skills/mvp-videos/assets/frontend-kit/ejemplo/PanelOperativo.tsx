// Ejemplo de referencia: panel operativo armado con el kit (caso hospitales). Para otro rubro cambian
// los datos y las palabras, no la anatomía: 1) qué requiere atención ahora, 2) indicadores con contexto,
// 3) capacidad con absolutos, 4) tendencia real vs pronóstico, 5) feed en vivo, 6) tabla accionable.
// Los datos de aquí son de muestra; en el MVP vienen de useRecurso(api) y useSSE('/api/stream').
import { useState } from 'react';
import {
  Aviso, Cabecera, EstadoConexion, Feed, GraficaSerie, Kpi, Lecturas, Medidores, Panel, Pill, ResumenPrioridad, ShellLateral, Tabla,
  TarjetaLectura, VenceEn, duracion, hora, useContexto, type ItemFeed,
} from '../ui';

const ahora = Date.now(), H = 3600_000;
const real = Array.from({ length: 7 }, (_, i) => ({ x: ahora - (6 - i) * H, y: [3.1, 3.8, 4.6, 5.2, 4.4, 3.6, 2.9][i] }));
const pron = Array.from({ length: 7 }, (_, i) => ({ x: ahora + i * H, y: [2.9, 3.3, 4.1, 5.6, 5.1, 4.2, 3.4][i] }));
const banda = { nombre: 'Rango probable (±36 %)', inferior: pron.map(q => ({ x: q.x, y: +(q.y * 0.64).toFixed(2) })), superior: pron.map(q => ({ x: q.x, y: +(q.y * 1.36).toFixed(2) })) };

type Incidente = { id: number; titulo: string; origen: string; prioridad: 'P1' | 'P2' | 'P3'; vence: number; estado: string };
const incidentes: Incidente[] = [
  { id: 41, titulo: 'SpO2 89 % y FC 131', origen: 'Monitor UCI 1 · Madrid', prioridad: 'P1', vence: ahora + 72 * 60000, estado: 'Abierto' },
  { id: 39, titulo: 'Refrigerador sobre 8 °C', origen: 'Vacunas · Boston', prioridad: 'P2', vence: ahora + 5.2 * H, estado: 'En progreso' },
  { id: 37, titulo: 'Wearable sin datos', origen: 'Paciente 7 · Nairobi', prioridad: 'P1', vence: ahora - 9 * 60000, estado: 'Abierto' },
];

export default function PanelOperativo() {
  const [ctx, setCtx] = useContexto();          // una sola fuente: selector del Shell y título
  const sede = ctx ?? 'Todas';
  const setSede = (v: string) => setCtx(v === 'Todas' ? null : v);
  const [alertas, setAlertas] = useState<ItemFeed[]>([
    { id: 1, tono: 'critico', etiqueta: 'P1', titulo: 'Deterioro en UCI 1', detalle: 'SpO2 89 % · FC 131 lpm · puntaje de riesgo 0,86', cuando: ahora - 40_000, nuevo: true },
    { id: 2, tono: 'atencion', etiqueta: 'P2', titulo: 'Cámara de vacunas a 8,4 °C', detalle: 'Puerta abierta 2 min 30 s', cuando: ahora - 11 * 60000 },
    { id: 3, tono: 'ok', etiqueta: 'Resuelto', titulo: 'Monitor de Emergencias 4 volvió a rango', cuando: ahora - 26 * 60000 },
  ]);
  const reconocer = (id: ItemFeed['id']) => setAlertas(a => a.map(x => (x.id === id ? { ...x, tono: 'info', etiqueta: 'Reconocida', nuevo: false } : x)));

  return (
    <ShellLateral
      marca="VitalNet"
      grupos={[
        { titulo: 'Operación', items: [{ etiqueta: 'Panel', href: '#', icono: 'panel', actual: true }, { etiqueta: 'En vivo', href: '#vivo', icono: 'vivo', cuenta: 2 }, { etiqueta: 'Triaje', href: '#triaje', icono: 'salud' }] },
        { titulo: 'Control', items: [{ etiqueta: 'Incidentes', href: '#incidentes', icono: 'alerta', cuenta: 3 }, { etiqueta: 'Auditoría', href: '#auditoria', icono: 'cadena' }] },
      ]}
      contexto={<label className="k-campo">Sede<select className="k-select" value={sede} onChange={e => setSede(e.target.value)}>{['Madrid', 'Boston', 'Nairobi', 'Tokio', 'Todas'].map(s => <option key={s}>{s}</option>)}</select></label>}
      derecha={<EstadoConexion estado="viva" />}
      usuario={{ nombre: 'Dra. Ana Ruiz', detalle: `Médica · ${sede}` }} onSalir={() => {}}
      simulador={{ href: '/sim/' }}>

      <Cabecera titulo={`Panel de ${sede === 'Todas' ? 'la red' : sede}`} descripcion="Lo que necesita atención ahora, la capacidad disponible y lo que se espera en las próximas 6 horas."
        conexion="viva" actualizado={new Date(ahora - 20_000)} />

      <Aviso tono="simulado"><b>Datos de dispositivos simulados.</b>&nbsp;Monitores, wearables y refrigeradores vienen del simulador; puedes provocar fallas desde el panel /sim/.</Aviso>

      <div className="k-rejilla">
        <div className="k-c3"><Kpi etiqueta="Incidentes abiertos" valor={3} tono="critico" estadoTexto="1 vencido"
          contexto={<>El más urgente: <b>SpO2 89 %</b> en UCI 1</>} meta="P1 se resuelve en 2 h · P2 en 8 h" href="#incidentes" /></div>
        <div className="k-c3"><Kpi etiqueta="Cumplimiento de SLA (30 días)" valor="96,4" unidad="%" tono="ok" estadoTexto="Sobre la meta"
          contexto="27 de 28 incidentes cerrados a tiempo" meta="Meta ≥ 95 %" tendencia={[91, 93, 92, 95, 97, 96, 96.4]} /></div>
        <div className="k-c3"><Kpi etiqueta="Saturación de urgencias" valor={75} unidad="%" tono="atencion" estadoTexto="Cerca del límite"
          contexto="12 llegadas/h para 4 médicos de triaje" meta="Se considera saturado sobre 85 %" /></div>
        <div className="k-c3"><Kpi etiqueta="Espera estimada en triaje" valor={duracion(7.6)} tono="ok" estadoTexto="Dentro de la meta"
          contexto="La mitad de los pacientes espera; con 5 médicos bajaría a 2 min" meta="Meta ≤ 10 min" /></div>

        <div className="k-c5"><Panel titulo="Camas ocupadas" descripcion="Ocupación actual por área. La marca indica el 85 %, donde conviene activar camas de reserva.">
          <Medidores unidad="camas" marca={0.85} items={[
            { etiqueta: 'UCI', valor: 19, total: 22, detalle: '3 libres · 2 altas previstas antes de las 18:00' },
            { etiqueta: 'Emergencias', valor: 14, total: 30 },
            { etiqueta: 'Hospitalización', valor: 51, total: 64 }]} />
        </Panel></div>

        <div className="k-c7"><Panel titulo="Llegadas a urgencias" descripcion="Pacientes por hora: últimas 6 h y pronóstico para las próximas 6 h."
          pie={<><Pill tono="atencion">Pronóstico orientativo</Pill>&nbsp; El error medio del modelo es 36 % (MAPE): úsalo para anticipar el pico de las {hora(ahora + 3 * H)}, no para cifras exactas.</>}>
          <GraficaSerie resumen="Llegadas por hora: bajaron a 2,9 y se espera un pico de 5,6 en 3 horas."
            series={[{ nombre: 'Real', puntos: real }, { nombre: 'Pronóstico', puntos: pron, estilo: 'punteada' }]} banda={banda}
            ejeY={{ titulo: 'Llegadas', unidad: 'pacientes/h' }} ejeX={{ titulo: 'Hora' }} ahora={ahora} umbral={{ valor: 6, etiqueta: 'Capacidad de triaje (6/h)' }} />
        </Panel></div>

        <div className="k-c5"><Panel titulo="Alertas en vivo" descripcion="Llegan por SSE en menos de 5 s desde la lectura del dispositivo." extra={<Pill tono="critico">1 sin reconocer</Pill>}>
          <Feed items={alertas} acciones={i => i.tono === 'critico' ? <button className="k-btn primario" onClick={() => reconocer(i.id)}>Reconocer</button> : null} />
        </Panel></div>

        <div className="k-c7"><Panel titulo="Incidentes abiertos" descripcion="Ordenados por vencimiento del SLA. Toca uno para ver el detalle.">
          <Tabla<Incidente> titulo="Incidentes abiertos" filas={incidentes} clave={i => i.id} onFila={() => {}}
            tono={i => (i.vence < ahora ? 'critico' : i.prioridad === 'P1' ? 'atencion' : undefined)}
            columnas={[
              { clave: 'prioridad', titulo: 'Prioridad', render: i => <Pill tono={i.prioridad === 'P1' ? 'critico' : 'atencion'} sinPunto>{i.prioridad}</Pill> },
              { clave: 'titulo', titulo: 'Qué pasa', render: i => <><b>{i.titulo}</b><span className="sec">{i.origen}</span></> },
              { clave: 'estado', titulo: 'Estado' },
              { clave: 'vence', titulo: 'SLA', render: i => <VenceEn fecha={i.vence} /> },
            ]} />
        </Panel></div>
      </div>
      <div className="k-rejilla" style={{ marginTop: 16 }}>
        <div className="k-c8"><Panel titulo="Dispositivos de UCI 1" descripcion="Último valor de cada dispositivo. Se resalta el que acaba de llegar.">
          <Lecturas>
            <TarjetaLectura titulo="Saturación de oxígeno" valor={89} unidad="%" estado={{ tono: 'critico', texto: 'Bajo el umbral' }} contexto="Umbral de alerta 92 %" origen="monitor-uci-1" cuando={ahora - 4000} nuevo simulado />
            <TarjetaLectura titulo="Temperatura del refrigerador de vacunas" valor={4.2} dec={1} unidad="°C" estado={{ tono: 'ok', texto: 'En rango' }} rango={{ min: -4, max: 14, seguro: [2, 8] }} origen="frio-vacunas-1" cuando={ahora - 20000} simulado />
            <TarjetaLectura titulo="Bomba de infusión" valor={12} unidad="ml/h" estado={{ tono: 'info', texto: 'Programada' }} contexto="Meta 12 ml/h" origen="bomba-uci-3" cuando={ahora - 60000} simulado />
          </Lecturas>
        </Panel></div>
        <div className="k-c4"><Panel titulo="Incidentes pendientes" descripcion="Todo lo no resuelto en la sede elegida.">
          <ResumenPrioridad conteos={{ P1: 2, P2: 1, P3: 0, P4: 0 }} masAntiguo={ahora - 9 * 60000} />
        </Panel></div>
      </div>
    </ShellLateral>
  );
}
