// Reference example: operations panel built with the kit (hospital case). For another industry the
// data and the words change, not the anatomy: 1) what needs attention now, 2) indicators with context,
// 3) capacity with absolutes, 4) actual vs forecast trend, 5) live feed, 6) actionable table.
// The data here is sample data; in the MVP it comes from useResource(api) and useSSE('/api/stream').
import { useState } from 'react';
import {
  Notice, PageHeader, ConnectionStatus, Feed, SeriesChart, Kpi, Readings, Meters, Panel, Pill, PrioritySummary, SidebarShell, Table,
  ReadingCard, DueIn, duration, time, useAppContext, type FeedItem,
} from '../ui';

const now = Date.now(), H = 3600_000;
const actual = Array.from({ length: 7 }, (_, i) => ({ x: now - (6 - i) * H, y: [3.1, 3.8, 4.6, 5.2, 4.4, 3.6, 2.9][i] }));
const forecast = Array.from({ length: 7 }, (_, i) => ({ x: now + i * H, y: [2.9, 3.3, 4.1, 5.6, 5.1, 4.2, 3.4][i] }));
const band = { name: 'Likely range (±36 %)', lower: forecast.map(q => ({ x: q.x, y: +(q.y * 0.64).toFixed(2) })), upper: forecast.map(q => ({ x: q.x, y: +(q.y * 1.36).toFixed(2) })) };

type Incident = { id: number; title: string; source: string; priority: 'P1' | 'P2' | 'P3'; due: number; status: string };
const incidents: Incident[] = [
  { id: 41, title: 'SpO2 89 % and HR 131', source: 'ICU monitor 1 · Madrid', priority: 'P1', due: now + 72 * 60000, status: 'Open' },
  { id: 39, title: 'Refrigerator above 8 °C', source: 'Vaccines · Boston', priority: 'P2', due: now + 5.2 * H, status: 'In progress' },
  { id: 37, title: 'Wearable without data', source: 'Patient 7 · Nairobi', priority: 'P1', due: now - 9 * 60000, status: 'Open' },
];

export default function OperationsPanel() {
  const [ctx, setCtx] = useAppContext();          // single source: shell selector and title
  const site = ctx ?? 'All';
  const setSite = (v: string) => setCtx(v === 'All' ? null : v);
  const [alerts, setAlerts] = useState<FeedItem[]>([
    { id: 1, tone: 'critical', label: 'P1', title: 'Deterioration in ICU 1', detail: 'SpO2 89 % · HR 131 bpm · risk score 0.86', when: now - 40_000, isNew: true },
    { id: 2, tone: 'warning', label: 'P2', title: 'Vaccine chamber at 8.4 °C', detail: 'Door open 2 min 30 s', when: now - 11 * 60000 },
    { id: 3, tone: 'ok', label: 'Resolved', title: 'Emergency monitor 4 back in range', when: now - 26 * 60000 },
  ]);
  const acknowledge = (id: FeedItem['id']) => setAlerts(a => a.map(x => (x.id === id ? { ...x, tone: 'info', label: 'Acknowledged', isNew: false } : x)));

  return (
    <SidebarShell
      brand="VitalNet"
      groups={[
        { title: 'Operations', items: [{ label: 'Dashboard', href: '#', icon: 'dashboard', active: true }, { label: 'Live', href: '#live', icon: 'live', count: 2 }, { label: 'Triage', href: '#triage', icon: 'health' }] },
        { title: 'Control', items: [{ label: 'Incidents', href: '#incidents', icon: 'alert', count: 3 }, { label: 'Audit', href: '#audit', icon: 'chain' }] },
      ]}
      context={<label className="k-field">Site<select className="k-select" value={site} onChange={e => setSite(e.target.value)}>{['Madrid', 'Boston', 'Nairobi', 'Tokyo', 'All'].map(s => <option key={s}>{s}</option>)}</select></label>}
      right={<ConnectionStatus state="live" />}
      user={{ name: 'Dr. Ana Ruiz', detail: `Physician · ${site}` }} onLogout={() => {}}
      simulator={{ href: '/sim/' }}>

      <PageHeader title={`${site === 'All' ? 'Network' : site} dashboard`} description="What needs attention now, the available capacity and what is expected in the next 6 hours."
        connection="live" updatedAt={new Date(now - 20_000)} />

      <Notice tone="simulated"><b>Simulated device data.</b>&nbsp;Monitors, wearables and refrigerators come from the simulator; you can trigger failures from the /sim/ panel.</Notice>

      <div className="k-grid">
        <div className="k-c3"><Kpi label="Open incidents" value={3} tone="critical" statusText="1 overdue"
          context={<>The most urgent: <b>SpO2 89 %</b> in ICU 1</>} goal="P1 resolved in 2 h · P2 in 8 h" href="#incidents" /></div>
        <div className="k-c3"><Kpi label="SLA compliance (30 days)" value="96.4" unit="%" tone="ok" statusText="Above target"
          context="27 of 28 incidents closed on time" goal="Target ≥ 95 %" trend={[91, 93, 92, 95, 97, 96, 96.4]} /></div>
        <div className="k-c3"><Kpi label="Emergency saturation" value={75} unit="%" tone="warning" statusText="Near the limit"
          context="12 arrivals/h for 4 triage physicians" goal="Considered saturated above 85 %" /></div>
        <div className="k-c3"><Kpi label="Estimated triage wait" value={duration(7.6)} tone="ok" statusText="Within target"
          context="Half of patients wait; with 5 physicians it would drop to 2 min" goal="Target ≤ 10 min" /></div>

        <div className="k-c5"><Panel title="Occupied beds" description="Current occupancy by area. The mark shows 85 %, where it is worth activating reserve beds.">
          <Meters unit="beds" mark={0.85} items={[
            { label: 'ICU', value: 19, total: 22, detail: '3 free · 2 discharges expected before 18:00' },
            { label: 'Emergency', value: 14, total: 30 },
            { label: 'Inpatient', value: 51, total: 64 }]} />
        </Panel></div>

        <div className="k-c7"><Panel title="Emergency arrivals" description="Patients per hour: last 6 h and forecast for the next 6 h."
          footer={<><Pill tone="warning">Indicative forecast</Pill>&nbsp; The model's mean error is 36 % (MAPE): use it to anticipate the peak at {time(now + 3 * H)}, not for exact figures.</>}>
          <SeriesChart summary="Arrivals per hour: dropped to 2.9 and a peak of 5.6 is expected in 3 hours."
            series={[{ name: 'Actual', points: actual }, { name: 'Forecast', points: forecast, style: 'dashed' }]} band={band}
            yAxis={{ title: 'Arrivals', unit: 'patients/h' }} xAxis={{ title: 'Time' }} now={now} threshold={{ value: 6, label: 'Triage capacity (6/h)' }} />
        </Panel></div>

        <div className="k-c5"><Panel title="Live alerts" description="They arrive via SSE in under 5 s from the device reading." extra={<Pill tone="critical">1 unacknowledged</Pill>}>
          <Feed items={alerts} actions={i => i.tone === 'critical' ? <button className="k-btn primary" onClick={() => acknowledge(i.id)}>Acknowledge</button> : null} />
        </Panel></div>

        <div className="k-c7"><Panel title="Open incidents" description="Sorted by SLA due date. Tap one to see the detail.">
          <Table<Incident> title="Open incidents" rows={incidents} rowKey={i => i.id} onRow={() => {}}
            tone={i => (i.due < now ? 'critical' : i.priority === 'P1' ? 'warning' : undefined)}
            columns={[
              { key: 'priority', title: 'Priority', render: i => <Pill tone={i.priority === 'P1' ? 'critical' : 'warning'} noDot>{i.priority}</Pill> },
              { key: 'title', title: 'What is happening', render: i => <><b>{i.title}</b><span className="secondary">{i.source}</span></> },
              { key: 'status', title: 'Status' },
              { key: 'due', title: 'SLA', render: i => <DueIn date={i.due} /> },
            ]} />
        </Panel></div>
      </div>
      <div className="k-grid" style={{ marginTop: 16 }}>
        <div className="k-c8"><Panel title="ICU 1 devices" description="Latest value from each device. The one that just arrived is highlighted.">
          <Readings>
            <ReadingCard title="Oxygen saturation" value={89} unit="%" state={{ tone: 'critical', text: 'Below threshold' }} context="Alert threshold 92 %" source="icu-monitor-1" when={now - 4000} isNew simulated />
            <ReadingCard title="Vaccine refrigerator temperature" value={4.2} dec={1} unit="°C" state={{ tone: 'ok', text: 'In range' }} range={{ min: -4, max: 14, safe: [2, 8] }} source="vaccine-cold-1" when={now - 20000} simulated />
            <ReadingCard title="Infusion pump" value={12} unit="ml/h" state={{ tone: 'info', text: 'Programmed' }} context="Target 12 ml/h" source="icu-pump-3" when={now - 60000} simulated />
          </Readings>
        </Panel></div>
        <div className="k-c4"><Panel title="Pending incidents" description="Everything unresolved at the selected site.">
          <PrioritySummary counts={{ P1: 2, P2: 1, P3: 0, P4: 0 }} oldest={now - 9 * 60000} />
        </Panel></div>
      </div>
    </SidebarShell>
  );
}
