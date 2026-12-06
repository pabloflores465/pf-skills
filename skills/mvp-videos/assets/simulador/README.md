# Simulador IoT y mocks: guía para adaptarlo a cualquier caso

**Todo lo que trae esta carpeta son ejemplos reutilizables.** `catalogo.json`, los
`presets/` (hospitales, supermercados, fábrica) y `dispositivos.json` muestran qué se puede
hacer, pero cada caso define sus propios dispositivos, rangos, fallas y sistemas externos.

En casi todos los casos se adapta **solo editando el JSON**. Si de verdad hace falta otro
comportamiento físico, se agrega un modelo en Python (al final de esta guía).

## 0. Reutilizar: el catálogo de plantillas

`catalogo.json` trae **31 dispositivos y 17 mocks listos**: salud, comercio, industria,
agricultura, transporte, edificios, energía, banca, redes y TI/nube. Para verlos:

```bash
python3 simulador.py --catalogo
```

Para usar uno, se llama por nombre y se cambia solo lo que el caso necesita:

```json
{"dispositivos": [
   {"usa": "camara_frio", "id": "frio-{tienda}-{i}", "cantidad": 8,
    "etiquetas": {"tienda": ["GT-01", "MX-02"]}, "rango": [-25, -15], "parametros": {"setpoint": -18}},
   {"usa": "maquina_produccion", "id": "maquina-{i}", "cantidad": 4},
   {"usa": "wearable", "iot": null}],
 "mocks": [{"usa": "pasarela_pago", "tasa_error": 0.1}, {"usa": "sms"}]}
```

- Lo que escribas **reemplaza** a la plantilla.
- `parametros`, `iot`, `rangos`, `etiquetas` y `kalman` se combinan campo por campo.
- `null` borra un campo (por ejemplo, `"iot": null` en un equipo cableado).
- Si usas dos veces la misma plantilla, cambia el `id`; el simulador avisa si se repite.
- `"incluye": ["presets/hospitales.json", "otro.json"]` junta configuraciones enteras, por
  ejemplo la base de un caso más los equipos de una sede nueva.
- **Si creas un dispositivo que sirve para otros casos, agrégalo a `catalogo.json`** con
  `dominio` y `descripcion`. La prueba `test_todas_las_plantillas_funcionan` lo valida solo.

`presets/fabrica.json` es un caso completo armado solo con plantillas.

## 1. Partir de un ejemplo o de cero

```bash
cp presets/supermercados.json dispositivos.json   # el más parecido al caso
# o arma uno con plantillas: {"dispositivos": [{"usa": "..."}], "mocks": [{"usa": "..."}]}
python3 simulador.py --config dispositivos.json --rapido 10   # panel en http://localhost:8090
```

Para cada cosa física del caso, pregúntate:
- ¿qué mide o hace?
- ¿cada cuánto?
- ¿qué rango es normal?
- ¿cómo falla?
- ¿cuántos hay y dónde están?

Cada respuesta es un campo del JSON.

**Cada dispositivo se justifica.** Debe poder trazarse a una frase del caso y lo debe consumir
el backend o la UI; quita los del preset que no cumplan. Lo que viene de un **sistema** (turnos,
admisiones, inventario contable, agenda) es un mock (§4), no un sensor. Si el caso no tiene
dispositivos físicos, el simulador se limita a los eventos del dominio y a los mocks que pide.

Con `--api`, define `SIM_TOKEN` (el mismo valor que la API): el simulador lo envía como
`Authorization: Bearer …` en `/lecturas` e `/incidentes`, y la API rechaza la ingesta anónima.

## 2. Un dispositivo

```json
{"id": "horno-{linea}-{i}", "nombre": "Horno {i} · línea {linea}", "cantidad": 6,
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

| Campo | Para qué |
|---|---|
| `cantidad` + `etiquetas` | Flota: crea N dispositivos y reparte cíclicamente cada lista de etiquetas (región, tienda, sede, línea, piso…). `id` y `nombre` aceptan `{i}` y `{etiqueta}`. |
| `variacion` / `variar` | Diferencias entre unidades de la flota (±%), solo en los parámetros listados. |
| `rango` / `rangos` | Lo que se sale de rango abre un **incidente**. `rangos` es por canal (`{"fc": [50, 120]}`). |
| `estados_alarma` | Con el modelo `markov`: los estados que abren incidente (p. ej. `["falla", "atasco"]`). |
| `iot` | Batería, señal (RSSI), pérdida de paquetes, firmware y protocolo. Quítalo si el equipo va cableado y no importa. |
| `topico` | Plantilla del tópico MQTT. |
| `confirmar` / `resolver` / `resolver_s` | Cuántas lecturas seguidas abren o cierran el incidente, y cuántos segundos simulados sin violaciones hacen falta para cerrarlo (5 por defecto; evita abrir y cerrar el mismo incidente cerca del umbral). |
| `episodios_esperados` | `true` si el dispositivo abre incidentes a propósito en operación normal (además de `markov` con `estados_alarma` y `signos_vitales`, que ya cuentan como episodios). |

### Línea base: sin fallas no hay incidentes

Antes de entregar la flota, corre la operación normal acelerada, con los mismos `--hz` y
`--rapido` del despliegue:

```bash
python3 simulador.py --config dispositivos.json --linea-base 120     # 120 min simulados
# → "0 falsas alarmas, N episodios declarados", código 0
```

Una **falsa alarma** es un incidente sin falla inyectada que no es un episodio declarado: el
rango no corresponde al modelo (p. ej. una apertura normal de puerta que pasa el máximo, un
equipo que arranca frío o un ruido que cruza el mínimo). Ajusta el rango o los parámetros
hasta que salga 0 (sale con código 1 si hay alguna). Los episodios declarados deben ser pocos:
la cola de incidentes de la demo tiene que poder leerse.

## 3. Modelos disponibles

| Modelo | Sirve para | Parámetros clave |
|---|---|---|
| `primer_orden` | temperatura, nivel, presión, carga de batería | `inicial`, `objetivo`, `tau` |
| `segundo_orden` | básculas, vibración, suspensión, oscilaciones | `wn`, `zeta`, `setpoint` |
| `pid` | actuadores con control: HVAC, bombas, motores, válvulas | `kp`, `ki`, `kd`, `setpoint`, `tau`, `ganancia`, `ambiente` |
| `aleatorio` | mediciones independientes: glucosa, consumo, peso | `media`, `sigma` |
| `poisson` | conteos: llegadas de clientes, escaneos, vehículos, pedidos | `lambda` (por segundo) |
| `senoidal` | ciclos: corriente AC, demanda diaria, mareas | `offset`, `amplitud`, `frecuencia_hz` |
| `inventario` | stock en estantes o bodegas con ventas y reposición | `capacidad`, `ventas_por_hora`, `reorden`, `lead_time_s` |
| `cadena_frio` | refrigeradores con puerta que se abre | `setpoint`, `ambiente`, `tau`, `aperturas_por_hora` |
| `signos_vitales` | monitores médicos y wearables (varios canales) | `fc`, `spo2`, `pas`, `pad`, `temp`, `episodios_por_hora` |
| `enlace_rf` | calidad de un enlace inalámbrico | `distancia_km`, `frecuencia_mhz`, `ptx_dbm`, `sensibilidad_dbm` |
| **`expresion`** | **cualquier comportamiento que quepa en una fórmula** | `formula` + tus propios parámetros |
| **`markov`** | **equipos con estados**: máquina, puerta, semáforo, PLC, robot | `estados` con tasas por hora, `estado_inicial` |

### `expresion`: tu propia fórmula sin tocar código

Variables:
- `t` (segundos simulados), `dt` y `x` (el valor anterior);
- `objetivo` y todos los parámetros numéricos que declares.

Funciones:
- `sin`, `cos`, `exp`, `log`, `sqrt`, `abs`, `min`, `max`, `floor`, `round`, `pi`;
- `ruido(σ)`, `azar()` y `poisson(λ)`.

Por seguridad, la fórmula solo admite aritmética.

```json
{"id": "radiacion", "modelo": "expresion", "unidad": "W/m²", "rango": [0, 1100],
 "parametros": {"pico": 950, "formula": "max(0, pico*sin(pi*((t/3600) % 24 - 6)/12)) + ruido(15)"}}
```

```json
{"id": "humedad-suelo-{i}", "cantidad": 8, "modelo": "expresion", "unidad": "%", "rango": [25, 60],
 "parametros": {"inicial": 45, "evap": 0.002, "formula": "x - evap*dt + (8 if azar() < 0.001*dt else 0) + ruido(0.1)"}}
```

### `markov`: estados discretos

```json
{"id": "maquina-{i}", "cantidad": 4, "modelo": "markov", "unidad": "piezas/min", "estados_alarma": ["falla", "atasco"],
 "parametros": {"estado_inicial": "operando", "estados": {
   "operando": {"valor": 42, "ruido": 2, "a": {"atasco": 1.5, "falla": 0.2, "mantenimiento": 0.1}},
   "atasco":   {"valor": 0, "a": {"operando": 20}},
   "falla":    {"valor": 0, "a": {"operando": 1}},
   "mantenimiento": {"valor": 0, "a": {"operando": 4}}}}}
```

`a` indica cuántas veces por hora, en promedio, pasa a cada estado. La lectura publica el
estado actual en `canales.estado`.

## 4. Mocks de sistemas externos

```json
{"id": "pasarela-pago", "nombre": "Pasarela de pago", "latencia_ms": 350, "latencia_sigma_ms": 80,
 "tasa_error": 0.03, "codigo_error": 502, "mensaje_error": "Pasarela no disponible (simulado)",
 "respuesta": {"ok": true, "estado": "APROBADO"}}
```

Se llaman con `POST /mock/<id>`. Para un sistema legado, la `respuesta` debe imitar su
formato real (FHIR, SOAP convertido a JSON, CSV de un ERP…), y el backend lo traduce con un
**Adapter**. Las fallas `latencia` y `error` se activan desde el panel.

**Los datos del caso viajan desde el mock.** Si el sistema externo alimenta el hilo conductor
(registros por sede, por cliente o por id), el mock los devuelve según el cuerpo del request y
el Adapter del backend traduce **esa** respuesta. No se aceptan fixtures del lado del backend
que reemplacen al sistema externo.

```json
{"id": "hce", "latencia_ms": 200,
 "respuestas_por": {"campo": "sede",
   "valores": {"SEDE-1": {"resourceType": "Bundle", "entry": [{"resource": {"id": "p-{n}", "name": "…"}}]},
               "SEDE-2": {"resourceType": "Bundle", "entry": []}},
   "defecto": {"resourceType": "Bundle", "entry": []}}}
```

- `respuestas_por` elige la respuesta por el valor de `campo` en el cuerpo; si no está, usa
  `defecto` y, si tampoco hay, `respuesta`.
- En cualquier texto de la respuesta, `{uuid}` se cambia por un id único, `{n}` por el número
  de llamada y `{<campo>}` por ese campo del request (p. ej. `"sala": "sala-{uuid}"`, para que
  dos citas nunca compartan sala).

## 5. Ideas por tipo de caso

| Caso | Dispositivos sugeridos | Mocks |
|---|---|---|
| Fábrica o planta | `markov` (máquinas), `pid` (hornos, presión), `segundo_orden` (vibración), `poisson` (piezas) | ERP, MES, proveedor |
| Agricultura | `expresion` (radiación, humedad del suelo), `primer_orden` (temperatura de invernadero), `enlace_rf` (LoRa) | clima, mercado de precios |
| Flota de vehículos | `aleatorio` (consumo), `expresion` (posición o velocidad), `markov` (en ruta / detenido / taller), `iot` con 4G | mapas, combustible |
| Edificio inteligente | `pid` (HVAC por piso), `markov` (puertas, ascensores), `poisson` (personas), `senoidal` (consumo eléctrico) | control de acceso, facturación |
| Banca o billetera | `poisson` (transacciones por canal), `markov` (cajeros: operando, sin efectivo, falla) | pasarela, buró de crédito, antifraude |
| Hospital | ver `presets/hospitales.json` | HCE FHIR, laboratorio, SMS |
| Retail o supermercado | ver `presets/supermercados.json` | ERP proveedor, pagos, redes sociales |

## 6. Si hace falta un modelo en Python

En `simulador.py`, dentro de `Dispositivo._modelo`, agrega una rama:

```python
elif m == "mi_modelo":
    self.valor = ...            # calcula a partir de self.valor, dt, self.t y p (parámetros)
    self.canales = {...}        # opcional: varios valores en una lectura
```

Agrega su prueba en `test_simulador.py` y corre `python3 -m unittest test_simulador`. Si es
continuo (ecuación diferencial), añádelo a `CONTINUOS` para que se integre en subpasos
estables.
