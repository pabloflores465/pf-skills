# IoT simulator and mocks: a guide to adapting it to any case

**Everything in this folder is a reusable example.** `catalog.json`, the
`presets/` (hospitals, supermarkets, factory) and `devices.json` show what can be
done, but each case defines its own devices, ranges, failures and external systems.

In almost every case it is adapted **just by editing the JSON**. If a different
physical behavior is truly needed, a model is added in Python (at the end of this guide).

## 0. Reuse: the template catalog

`catalog.json` ships **31 ready-made devices and 17 mocks**: health, retail, industry,
agriculture, transport, buildings, energy, banking, networks and IT/cloud. To list them:

```bash
python3 simulator.py --catalog
```

To use one, call it by name and change only what the case needs:

```json
{"dispositivos": [
   {"usa": "camara_frio", "id": "frio-{tienda}-{i}", "cantidad": 8,
    "etiquetas": {"tienda": ["GT-01", "MX-02"]}, "rango": [-25, -15], "parametros": {"setpoint": -18}},
   {"usa": "maquina_produccion", "id": "maquina-{i}", "cantidad": 4},
   {"usa": "wearable", "iot": null}],
 "mocks": [{"usa": "pasarela_pago", "tasa_error": 0.1}, {"usa": "sms"}]}
```

- Whatever you write **replaces** the template.
- `parametros`, `iot`, `rangos`, `etiquetas` and `kalman` are merged field by field.
- `null` erases a field (for example, `"iot": null` on a wired device).
- If you use the same template twice, change the `id`; the simulator warns if it repeats.
- `"incluye": ["presets/hospitals.json", "other.json"]` joins whole configurations, for
  example a case's base plus the equipment at a new site.
- **If you create a device that is useful for other cases, add it to `catalog.json`** with
  `dominio` and `descripcion`. The `test_todas_las_plantillas_funcionan` test validates it automatically.

`presets/factory.json` is a complete case built only from templates.

## 1. Start from an example or from scratch

```bash
cp presets/supermarkets.json devices.json   # the one closest to the case
# or build one with templates: {"dispositivos": [{"usa": "..."}], "mocks": [{"usa": "..."}]}
python3 simulator.py --config devices.json --speedup 10   # panel at http://localhost:8090
```

For each physical thing in the case, ask yourself:
- what does it measure or do?
- how often?
- what range is normal?
- how does it fail?
- how many are there and where are they?

Each answer is a JSON field.

**Every device must be justified.** It must trace back to a sentence in the case and be consumed
by the backend or the UI; remove the ones from the preset that do not comply. What comes from a
**system** (shifts, admissions, accounting inventory, schedule) is a mock (§4), not a sensor.
If the case has no physical devices, the simulator limits itself to the domain events and the mocks it is asked for.

With `--api`, set `SIM_TOKEN` (the same value as the API): the simulator sends it as
`Authorization: Bearer …` on `/lecturas` and `/incidentes`, and the API rejects anonymous ingestion.

## 2. A device

```json
{"id": "horno-{linea}-{i}", "nombre": "Oven {i} · line {linea}", "cantidad": 6,
 "tipo": "sensor_temperatura", "modelo": "primer_orden", "unidad": "°C",
 "rango": [180, 230],
 "etiquetas": {"linea": ["A", "B", "C"], "planta": "Escuintla"},
 "variacion": 0.05, "variar": ["tau"],
 "parametros": {"inicial": 25, "objetivo": 210, "tau": 120, "ruido": 0.8, "deriva_por_s": 0.3},
 "kalman": {"q": 0.01, "r": 0.5},
 "iot": {"bateria": 100, "descarga_por_h": 0, "rssi": -65, "perdida": 0.01, "firmware": "plc-2.3", "protocolo": "Modbus→MQTT"},
 "topico": "planta/{planta}/linea/{linea}/{id}/telemetria",
 "confirmar": 2, "resolver": 3}
```

| Field | What it is for |
|---|---|
| `cantidad` + `etiquetas` | Fleet: creates N devices and distributes each tag list cyclically (region, store, site, line, floor…). `id` and `nombre` accept `{i}` and `{tag}`. |
| `variacion` / `variar` | Differences between units of the fleet (±%), only in the listed parameters. |
| `rango` / `rangos` | Anything out of range opens an **incident**. `rangos` is per channel (`{"fc": [50, 120]}`). |
| `estados_alarma` | With the `markov` model: the states that open an incident (e.g. `["falla", "atasco"]`). |
| `iot` | Battery, signal (RSSI), packet loss, firmware and protocol. Remove it if the device is wired and it does not matter. |
| `topico` | MQTT topic template. |
| `confirmar` / `resolver` / `resolver_s` | How many consecutive readings open or close the incident, and how many simulated seconds without violations are needed to close it (5 by default; it prevents opening and closing the same incident near the threshold). |
| `episodios_esperados` | `true` if the device opens incidents on purpose during normal operation (in addition to `markov` with `estados_alarma` and `signos_vitales`, which already count as episodes). |

### Baseline: no failures, no incidents

Before delivering the fleet, run the accelerated normal operation, with the same `--hz` and
`--speedup` as the deployment:

```bash
python3 simulator.py --config devices.json --baseline 120     # 120 simulated minutes
# → "0 false alarms, N declared episodes", exit code 0
```

A **false alarm** is an incident without an injected failure that is not a declared episode: the
range does not match the model (e.g. a normal door opening that goes past the maximum, a
device starting cold, or noise that crosses the minimum). Adjust the range or the parameters
until it reports 0 (it exits with code 1 if there is any). Declared episodes should be few:
the demo's incident queue has to be readable.

## 3. Available models

| Model | What it is for | Key parameters |
|---|---|---|
| `primer_orden` | temperature, level, pressure, battery charge | `inicial`, `objetivo`, `tau` |
| `segundo_orden` | scales, vibration, suspension, oscillations | `wn`, `zeta`, `setpoint` |
| `pid` | controlled actuators: HVAC, pumps, motors, valves | `kp`, `ki`, `kd`, `setpoint`, `tau`, `ganancia`, `ambiente` |
| `aleatorio` | independent measurements: glucose, consumption, weight | `media`, `sigma` |
| `poisson` | counts: customer arrivals, scans, vehicles, orders | `lambda` (per second) |
| `senoidal` | cycles: AC current, daily demand, tides | `offset`, `amplitud`, `frecuencia_hz` |
| `inventario` | stock on shelves or in warehouses with sales and replenishment | `capacidad`, `ventas_por_hora`, `reorden`, `lead_time_s` |
| `cadena_frio` | refrigerators with a door that opens | `setpoint`, `ambiente`, `tau`, `aperturas_por_hora` |
| `signos_vitales` | medical monitors and wearables (several channels) | `fc`, `spo2`, `pas`, `pad`, `temp`, `episodios_por_hora` |
| `enlace_rf` | quality of a wireless link | `distancia_km`, `frecuencia_mhz`, `ptx_dbm`, `sensibilidad_dbm` |
| **`expresion`** | **any behavior that fits in a formula** | `formula` + your own parameters |
| **`markov`** | **devices with states**: machine, door, traffic light, PLC, robot | `estados` with rates per hour, `estado_inicial` |

### `expresion`: your own formula without touching code

Variables:
- `t` (simulated seconds), `dt` and `x` (the previous value);
- `objetivo` and every numeric parameter you declare.

Functions:
- `sin`, `cos`, `exp`, `log`, `sqrt`, `abs`, `min`, `max`, `floor`, `round`, `pi`;
- `ruido(σ)`, `azar()` and `poisson(λ)`.

For safety, the formula only accepts arithmetic.

```json
{"id": "radiacion", "modelo": "expresion", "unidad": "W/m²", "rango": [0, 1100],
 "parametros": {"pico": 950, "formula": "max(0, pico*sin(pi*((t/3600) % 24 - 6)/12)) + ruido(15)"}}
```

```json
{"id": "humedad-suelo-{i}", "cantidad": 8, "modelo": "expresion", "unidad": "%", "rango": [25, 60],
 "parametros": {"inicial": 45, "evap": 0.002, "formula": "x - evap*dt + (8 if azar() < 0.001*dt else 0) + ruido(0.1)"}}
```

### `markov`: discrete states

```json
{"id": "maquina-{i}", "cantidad": 4, "modelo": "markov", "unidad": "piezas/min", "estados_alarma": ["falla", "atasco"],
 "parametros": {"estado_inicial": "operando", "estados": {
   "operando": {"valor": 42, "ruido": 2, "a": {"atasco": 1.5, "falla": 0.2, "mantenimiento": 0.1}},
   "atasco":   {"valor": 0, "a": {"operando": 20}},
   "falla":    {"valor": 0, "a": {"operando": 1}},
   "mantenimiento": {"valor": 0, "a": {"operando": 4}}}}}
```

`a` indicates how many times per hour, on average, it transitions to each state. The reading publishes the
current state in `canales.estado`.

## 4. Mocks of external systems

```json
{"id": "pasarela-pago", "nombre": "Payment gateway", "latencia_ms": 350, "latencia_sigma_ms": 80,
 "tasa_error": 0.03, "codigo_error": 502, "mensaje_error": "Payment gateway unavailable (simulated)",
 "respuesta": {"ok": true, "estado": "APROBADO"}}
```

They are called with `POST /mock/<id>`. For a legacy system, the `respuesta` must imitate its
real format (FHIR, SOAP converted to JSON, an ERP's CSV…), and the backend translates it with an
**Adapter**. The `latencia` and `error` failures are enabled from the panel.

**The case's data travels from the mock.** If the external system feeds the main thread
(records by site, by client or by id), the mock returns them according to the request body and
the backend's Adapter translates **that** response. Backend-side fixtures that replace the external
system are not accepted.

```json
{"id": "hce", "latencia_ms": 200,
 "respuestas_por": {"campo": "sede",
   "valores": {"SEDE-1": {"resourceType": "Bundle", "entry": [{"resource": {"id": "p-{n}", "name": "…"}}]},
               "SEDE-2": {"resourceType": "Bundle", "entry": []}},
   "defecto": {"resourceType": "Bundle", "entry": []}}}
```

- `respuestas_por` chooses the response based on the value of `campo` in the body; if it is missing, it uses
  `defecto` and, if that is also missing, `respuesta`.
- In any text of the response, `{uuid}` is replaced by a unique id, `{n}` by the call
  number and `{<campo>}` by that field of the request (e.g. `"sala": "sala-{uuid}"`, so that
  two appointments never share a room).

## 5. Ideas by type of case

| Case | Suggested devices | Mocks |
|---|---|---|
| Factory or plant | `markov` (machines), `pid` (ovens, pressure), `segundo_orden` (vibration), `poisson` (parts) | ERP, MES, supplier |
| Agriculture | `expresion` (radiation, soil moisture), `primer_orden` (greenhouse temperature), `enlace_rf` (LoRa) | weather, price market |
| Vehicle fleet | `aleatorio` (consumption), `expresion` (position or speed), `markov` (en route / stopped / shop), `iot` with 4G | maps, fuel |
| Smart building | `pid` (HVAC per floor), `markov` (doors, elevators), `poisson` (people), `senoidal` (power consumption) | access control, billing |
| Banking or wallet | `poisson` (transactions per channel), `markov` (ATMs: operating, out of cash, failure) | payment gateway, credit bureau, anti-fraud |
| Hospital | see `presets/hospitals.json` | EHR FHIR, lab, SMS |
| Retail or supermarket | see `presets/supermarkets.json` | supplier ERP, payments, social media |

## 6. If a Python model is needed

In `simulator.py`, inside `Dispositivo._modelo`, add a branch:

```python
elif m == "mi_modelo":
    self.valor = ...            # compute from self.valor, dt, self.t and p (parameters)
    self.canales = {...}        # optional: several values in one reading
```

Add its test in `test_simulator.py` and run `python3 -m unittest test_simulator`. If it is
continuous (differential equation), add it to `CONTINUOS` so it is integrated in stable
substeps.
