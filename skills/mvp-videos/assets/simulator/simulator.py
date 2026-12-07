#!/usr/bin/env python3
"""Real-time simulator of physical devices, IoT fleets and external service mocks.

Uses only the Python standard library (3.9+). It is copied into the MVP and adapted by editing the
configuration JSON (see presets/). If a new model is needed, it is added in Dispositivo.avanzar.

Usage:
  python3 simulator.py [--config devices.json] [--port 8090] [--hz 5] [--speedup 1]
                       [--seed 42] [--api http://api:8000/api] [--mqtt mosquitto:1883] [--no-panel]
  python3 simulator.py --config devices.json --baseline 120   # no failures: 0 false alarms
  (all options also via the SIM_CONFIG, SIM_PORT, SIM_HZ, SIM_SPEEDUP,
   SIM_SEED, SIM_API_URL, SIM_MQTT environment variables; SIM_TOKEN = service token sent to
   the API as «Authorization: Bearer …» on /lecturas and /incidentes, which the API requires)

HTTP:
  GET  /                              live panel (panel.html)
  GET  /stream                        real-time Server-Sent Events: «lecturas» and «evento»
  GET  /dispositivos                  device and mock status
  GET  /eventos?n=50                  latest events (incidente, resuelto, falla, comando)
  POST /dispositivos/<id>/falla       {"tipo": "<falla>", "activa": true|false}
  POST /dispositivos/<id>/comando     {"setpoint": 22.5} | {"encendido": false} | {"reponer": true}
  POST /grupo/falla                   {"etiqueta": "tienda", "valor": "GT-01", "tipo": "...", "activa": true}
  POST /mock/<id>                     simulated external service (payments, printer, SMS, FHIR, ERP…); responds
                                      based on a request field with "respuestas_por" and fills {uuid}, {n}, {campo}
  GET  /salud

Outputs toward the MVP (optional, they do not block the simulation):
  --api URL   POST {URL}/lecturas  and  POST {URL}/incidentes  (JSON)
  --mqtt H:P  MQTT 3.1.1 QoS 0 to a real broker (e.g. eclipse-mosquitto). Topics according to
              each device's "topico" (default  sim/{id}/telemetria), incidents on
              sim/{id}/incidentes. It reconnects on its own.

Failures: desconexion, deriva, fuera_de_rango, ruido, latencia, error, bateria_baja, sin_cobertura.

Models ("modelo" field), with the course that backs them:
  primer_orden    x += (obj - x)·dt/τ                                      [Circuits 1 · 02]
  segundo_orden   ẍ = ωn²(obj - x) - 2ζωn·ẋ                               [Circuits 1 · 03]
  aleatorio       N(media, σ)                                              [Data analysis · 02]
  poisson         arrivals with rate λ per second                          [Metrics · 05]
  pid             first-order plant controlled by PID                      [Robotics · 04]
  senoidal        periodic signal                                          [Circuits 1 · 04]
  enlace_rf       link budget with free-space path loss                    [Wireless · 07]
  inventario      stock with Poisson sales and replenishment with lead time [Metrics · 05-06]
  cadena_frio     temperature with random door openings                    [Circuits 1 · 02]
  signos_vitales  HR, SpO2, pressure and temperature with critical episodes (wearables / monitors)
  expresion       custom formula in the JSON, e.g. "objetivo + 3*sin(2*pi*t/60) + ruido(0.2)"
  markov          discrete states with rates per hour (machines, doors, PLCs, traffic lights)
  "kalman": {"q","r"} adds «filtering».                                    [Robotics · 06]
All models are examples: see README.md to adapt them or create a new one.

Reuse: {"usa": "camara_frio", "id": "frio-{tienda}-{i}", "cantidad": 8} takes the template from catalog.json and
applies your changes (see --catalog). "incluye": ["presets/other.json"] joins configurations.
IoT fleets: an entry with "cantidad": N expands into N devices; "id" and "nombre" accept
{i} and {tag}; each list in "etiquetas" is distributed cyclically; "variacion": 0.1 varies ±10 %
the numeric parameters (or only those in "variar": [...]). The "iot" block adds battery, RSSI, packet loss and firmware.
"""
import argparse, ast, copy, json, math, os, random, socket, struct, sys, threading, time, queue, urllib.request
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from pathlib import Path

AQUI = Path(__file__).resolve().parent
CONTINUOS = ("primer_orden", "segundo_orden", "pid", "cadena_frio")
FALLAS = ("desconexion", "deriva", "fuera_de_rango", "ruido", "latencia", "error", "bateria_baja", "sin_cobertura")


class _Fmt(dict):
    def __missing__(self, k):
        return "{" + k + "}"


def fmt(s, **kw):
    return str(s).format_map(_Fmt(**kw))


# ---------------------------------------------------------------- reusable catalog and configuration
CATALOGO = AQUI / "catalog.json"
_FUSIONABLES = ("parametros", "iot", "rangos", "etiquetas", "kalman")


def combinar(base, extra):
    """Template + case changes: whatever `extra` brings replaces; for parametros/iot/rangos/etiquetas it is merged
    field by field. A null value erases the field."""
    out = copy.deepcopy(base)
    for k, v in extra.items():
        if v is None:
            out.pop(k, None)
        elif k in _FUSIONABLES and isinstance(v, dict) and isinstance(out.get(k), dict):
            m = {**out[k], **v}
            out[k] = {kk: vv for kk, vv in m.items() if vv is not None}
        else:
            out[k] = copy.deepcopy(v)
    for k in ("usa", "dominio", "descripcion"):
        out.pop(k, None)
    return out


def cargar_catalogo(ruta=CATALOGO):
    try:
        return json.loads(Path(ruta).read_text(encoding="utf-8"))
    except FileNotFoundError:
        return {"dispositivos": {}, "mocks": {}}


def resolver(cfg, catalogo=None):
    """Replaces each {"usa": "template", ...} with the catalog template combined with its changes."""
    catalogo = catalogo or cargar_catalogo()
    out = {**cfg}
    for clave in ("dispositivos", "mocks"):
        lista = []
        for d in cfg.get(clave, []):
            if "usa" in d:
                t = catalogo.get(clave, {}).get(d["usa"])
                if t is None:
                    raise ValueError(f"The template «{d['usa']}» does not exist in {clave}. Available: {', '.join(sorted(catalogo.get(clave, {})))}")
                d = combinar(t, d)
            lista.append(d)
        out[clave] = lista
    return out


def cargar_config(ruta, _pila=()):
    """Reads a configuration. "incluye": ["other.json", ...] joins devices and mocks from others (paths relative to the file)."""
    ruta = Path(ruta).resolve()
    if ruta in _pila:
        raise ValueError(f"Circular inclusion: {ruta}")
    cfg = json.loads(ruta.read_text(encoding="utf-8"))
    total = {"dispositivos": [], "mocks": []}
    for inc in cfg.get("incluye", []):
        sub = cargar_config(ruta.parent / inc, _pila + (ruta,))
        total["dispositivos"] += sub["dispositivos"]; total["mocks"] += sub["mocks"]
    total["dispositivos"] += cfg.get("dispositivos", []); total["mocks"] += cfg.get("mocks", [])
    return total


# ---------------------------------------------------------------- fleets
def expandir(lista, rnd):
    out = []
    for e in lista:
        n = int(e.get("cantidad", 1))
        if n <= 1 and "cantidad" not in e:
            out.append(e)
            continue
        for i in range(n):
            d = copy.deepcopy(e)
            d.pop("cantidad", None)
            et = {k: (v[i % len(v)] if isinstance(v, list) else v) for k, v in e.get("etiquetas", {}).items()}
            d["etiquetas"] = et
            d["id"] = fmt(e["id"], i=i + 1, **et)
            d["nombre"] = fmt(e.get("nombre", e["id"]), i=i + 1, **et)
            var = float(e.get("variacion", 0))
            if var:
                solo = e.get("variar")  # optional list of parameters to vary; by default, all numeric ones
                for k, v in list(d.get("parametros", {}).items()):
                    if isinstance(v, (int, float)) and not isinstance(v, bool) and (solo is None or k in solo):
                        d["parametros"][k] = v * (1 + rnd.uniform(-var, var))
            out.append(d)
    return out


# ---------------------------------------------------------------- custom formulas ("expresion" model)
_FUNCS = {"sin": math.sin, "cos": math.cos, "tan": math.tan, "exp": math.exp, "log": math.log, "sqrt": math.sqrt,
          "abs": abs, "min": min, "max": max, "floor": math.floor, "ceil": math.ceil, "round": round, "pi": math.pi, "e": math.e}
_NODOS = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Compare, ast.BoolOp, ast.IfExp, ast.Call, ast.Name, ast.Load,
          ast.Constant, ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Mod, ast.Pow, ast.FloorDiv, ast.USub, ast.UAdd, ast.Not,
          ast.Lt, ast.LtE, ast.Gt, ast.GtE, ast.Eq, ast.NotEq, ast.And, ast.Or)


def compilar_formula(texto):
    """Compiles a safe arithmetic formula: only numbers, variables, operators and functions from _FUNCS."""
    arbol = ast.parse(texto, mode="eval")
    for n in ast.walk(arbol):
        if not isinstance(n, _NODOS):
            raise ValueError(f"Element not allowed in the formula: {type(n).__name__}")
        if isinstance(n, ast.Call) and not (isinstance(n.func, ast.Name) and (n.func.id in _FUNCS or n.func.id in ("ruido", "azar", "poisson"))):
            raise ValueError("Only these functions are allowed: " + ", ".join(sorted(_FUNCS)) + ", ruido, azar, poisson")
    return compile(arbol, "<formula>", "eval")


# ---------------------------------------------------------------- models
class Kalman1D:
    def __init__(self, q=0.01, r=1.0, x0=0.0):
        self.q, self.r, self.x, self.p = q, r, x0, 1.0

    def paso(self, z):
        self.p += self.q
        k = self.p / (self.p + self.r)
        self.x += k * (z - self.x)
        self.p *= (1 - k)
        return self.x


def _n(v):
    """Readable number: rounds by magnitude and uses a decimal point."""
    if isinstance(v, bool) or not isinstance(v, (int, float)):
        return str(v)
    dec = 0 if abs(v) >= 100 or float(v).is_integer() else (1 if abs(v) >= 10 else 2)
    return f"{v:.{dec}f}"


def _fuera(v, lo, hi, unidad=""):
    u = f" {unidad}" if unidad else ""
    if lo is not None and v < lo:
        return f"{_n(v)}{u}, below the minimum of {_n(lo)}{u}"
    return f"{_n(v)}{u}, above the maximum of {_n(hi)}{u}"


def respuesta_mock(m, cuerpo):
    """A mock's response: fixed ("respuesta") or chosen by a request field
    ("respuestas_por": {"campo": "sede", "valores": {"A": {...}}, "defecto": {...}})."""
    rp = m.get("respuestas_por")
    if rp:
        clave = (cuerpo or {}).get(rp.get("campo", "id"))
        if str(clave) in rp.get("valores", {}):
            return rp["valores"][str(clave)]
        if "defecto" in rp:
            return rp["defecto"]
    return m.get("respuesta", {"ok": True})


def _rellenar(v, campos):
    """Replaces {uuid}, {n} and {<request field>} in the response texts."""
    if isinstance(v, str):
        try:
            return fmt(v, **campos) if "{" in v else v
        except (ValueError, IndexError, KeyError):
            return v
    if isinstance(v, list):
        return [_rellenar(x, campos) for x in v]
    if isinstance(v, dict):
        return {k: _rellenar(x, campos) for k, x in v.items()}
    return v


def poisson(r, lam):
    if lam <= 0:
        return 0
    if lam > 30:
        return max(0, int(round(r.gauss(lam, math.sqrt(lam)))))
    L, k, prod = math.exp(-lam), 0, r.random()
    while prod > L:
        k += 1
        prod *= r.random()
    return k


class Dispositivo:
    def __init__(self, cfg, rnd):
        self.cfg = cfg
        self.id = cfg["id"]
        self.tipo = cfg.get("tipo", "sensor")
        self.modelo = cfg.get("modelo", "aleatorio")
        self.unidad = cfg.get("unidad", "")
        self.rango = cfg.get("rango", [None, None])
        self.rangos = cfg.get("rangos", {})
        self.etiquetas = cfg.get("etiquetas", {})
        self.p = cfg.get("parametros", {})
        self.rnd = rnd
        p = self.p
        self.valor = float(p.get("inicial", p.get("media", p.get("capacidad", 0.0))))
        self.vel = self.integral = self.err_prev = self.u = 0.0
        self.setpoint = float(p.get("setpoint", p.get("objetivo", 0.0)))
        self.encendido = True
        self.fallas = {}
        self.deriva_acum = 0.0
        self.t = 0.0
        self.ultimo = None
        self.canales = {}
        self.pedido = None          # inventory: (units, arrival_t)
        self.puerta_hasta = -1.0    # cold chain
        self.episodio_hasta = -1.0  # vital signs
        iot = cfg.get("iot")
        self.iot = dict(iot) if iot else None
        if self.iot:
            self.iot.setdefault("bateria", 100.0)
            self.iot["seq"] = 0
            self.iot["perdidos"] = 0
        if self.modelo == "inventario":  # whole units
            p["capacidad"] = round(float(p.get("capacidad", 100)))
            p["reorden"] = round(float(p.get("reorden", 20)))
            self.valor = float(round(self.valor))
        self.kal = Kalman1D(**cfg["kalman"], x0=self.valor) if cfg.get("kalman") else None

    def _modelo(self, dt):
        p, r, m = self.p, self.rnd, self.modelo
        if m == "primer_orden":
            self.valor += (self.setpoint - self.valor) * dt / float(p.get("tau", 10.0))
        elif m == "segundo_orden":
            wn, z = float(p.get("wn", 1.0)), float(p.get("zeta", 0.3))
            self.vel += (wn * wn * (self.setpoint - self.valor) - 2 * z * wn * self.vel) * dt
            self.valor += self.vel * dt
        elif m == "aleatorio":
            self.valor = r.gauss(float(p.get("media", 0)), float(p.get("sigma", 1)))
        elif m == "poisson":
            self.valor = float(poisson(r, float(p.get("lambda", 1.0)) * dt))
        elif m == "pid":
            kp, ki, kd = float(p.get("kp", 1.0)), float(p.get("ki", 0.1)), float(p.get("kd", 0.0))
            err = self.setpoint - self.valor
            self.integral += err * dt
            der = (err - self.err_prev) / dt if dt else 0.0
            self.err_prev = err
            self.u = max(p.get("u_min", -100), min(p.get("u_max", 100), kp * err + ki * self.integral + kd * der))
            self.valor += ((float(p.get("ambiente", 0.0)) + float(p.get("ganancia", 1.0)) * self.u) - self.valor) \
                * dt / float(p.get("tau", 5.0))
        elif m == "senoidal":
            self.valor = float(p.get("offset", 0)) + float(p.get("amplitud", 1)) * math.sin(
                2 * math.pi * float(p.get("frecuencia_hz", 0.1)) * self.t)
        elif m == "enlace_rf":
            d_km, f = float(p.get("distancia_km", 1.0)), float(p.get("frecuencia_mhz", 2400))
            fspl = 20 * math.log10(d_km) + 20 * math.log10(f) + 32.44
            self.valor = (float(p.get("ptx_dbm", 20)) + float(p.get("gtx_dbi", 2)) + float(p.get("grx_dbi", 2))
                          - fspl + r.gauss(0, float(p.get("desvanecimiento_db", 3))))
            self.canales = {"margen_db": round(self.valor - float(p.get("sensibilidad_dbm", -90)), 2)}
        elif m == "inventario":
            # sales per hour with a daily profile; automatic replenishment at the reorder point
            hora = (self.t / 3600.0 + float(p.get("hora_inicio", 8))) % 24
            perfil = 1 + float(p.get("pico", 0.6)) * math.sin(math.pi * max(0.0, min(1.0, (hora - 8) / 13)))
            ventas = poisson(r, float(p.get("ventas_por_hora", 20)) * perfil * dt / 3600.0)
            self.valor = max(0.0, self.valor - ventas)
            if self.pedido is None and self.valor <= float(p.get("reorden", 20)):
                self.pedido = (float(p.get("capacidad", 100)) - self.valor, self.t + float(p.get("lead_time_s", 1800)))
            if self.pedido and self.t >= self.pedido[1]:
                self.valor = min(float(p.get("capacidad", 100)), self.valor + self.pedido[0])
                self.pedido = None
            self.canales = {"stock": self.valor, "ventas": ventas, "pedido_en_camino": self.pedido is not None}
        elif m == "cadena_frio":
            if self.t >= self.puerta_hasta and r.random() < float(p.get("aperturas_por_hora", 6)) * dt / 3600.0:
                self.puerta_hasta = self.t + r.uniform(10, float(p.get("apertura_max_s", 90)))
            abierta = self.t < self.puerta_hasta
            obj = float(p.get("ambiente", 25)) if abierta else self.setpoint
            tau = float(p.get("tau_abierta", 120)) if abierta else float(p.get("tau", 300))
            self.valor += (obj - self.valor) * dt / tau
            self.canales = {"temperatura": round(self.valor, 3), "puerta_abierta": abierta}
        elif m == "signos_vitales":
            if self.t >= self.episodio_hasta and r.random() < float(p.get("episodios_por_hora", 2)) * dt / 3600.0:
                self.episodio_hasta = self.t + r.uniform(30, float(p.get("episodio_max_s", 180)))
            crit = self.t < self.episodio_hasta
            g = r.gauss
            fc = float(p.get("fc", 75)) + (45 if crit else 0) + g(0, 3)
            spo2 = min(100.0, float(p.get("spo2", 97)) - (9 if crit else 0) + g(0, 0.6))
            pas = float(p.get("pas", 120)) + (35 if crit else 0) + g(0, 4)
            pad = float(p.get("pad", 78)) + (15 if crit else 0) + g(0, 3)
            tmp = float(p.get("temp", 36.8)) + (1.2 if crit else 0) + g(0, 0.08)
            self.canales = {"fc": round(fc), "spo2": round(spo2, 1), "pas": round(pas), "pad": round(pad),
                            "temp": round(tmp, 1), "episodio": crit}
            self.valor = float(self.canales[p.get("principal", "fc")])
        elif m == "expresion":
            # custom formula: variables t (s), dt, x (previous value), objetivo/setpoint and all parameters
            if not hasattr(self, "_formula"):
                self._formula = compilar_formula(p["formula"])
            ctx = {**{k: v for k, v in p.items() if isinstance(v, (int, float))}, **_FUNCS,
                   "t": self.t, "dt": dt, "x": self.valor, "objetivo": self.setpoint, "setpoint": self.setpoint,
                   "ruido": lambda s=1.0: r.gauss(0, s), "azar": r.random, "poisson": lambda lam: poisson(r, lam)}
            self.valor = float(eval(self._formula, {"__builtins__": {}}, ctx))
        elif m == "markov":
            # discrete states with transition rates per hour; each state emits a value
            est = p["estados"]
            if not hasattr(self, "estado_m"):
                self.estado_m = p.get("estado_inicial") or next(iter(est))
            for destino, tasa_h in est[self.estado_m].get("a", {}).items():
                if r.random() < float(tasa_h) * dt / 3600.0:
                    self.estado_m = destino
                    break
            info = est[self.estado_m]
            self.valor = float(info.get("valor", 0)) + (r.gauss(0, float(info["ruido"])) if info.get("ruido") else 0.0)
            self.canales = {"estado": self.estado_m}
        else:
            raise ValueError(f"Unknown model: {m}")

    def avanzar(self, dt):
        """Advances the model dt simulated seconds. Returns the reading, or None if it does not arrive."""
        self.t += dt
        if not self.encendido:
            return None
        if self.modelo in CONTINUOS:
            # stable Euler integration: substeps of at most min(0.2 s, τ/10)
            tau = float(self.p.get("tau", 1.0)) if self.modelo != "segundo_orden" else 1.0 / float(self.p.get("wn", 1.0))
            n = max(1, math.ceil(dt / max(1e-3, min(0.2, tau / 10))))
            for _ in range(n):
                self._modelo(dt / n)
        else:
            self._modelo(dt)
        p, r = self.p, self.rnd
        v = self.valor
        ruido = float(p.get("ruido", 0.0))
        if "ruido" in self.fallas:
            ruido = ruido * 5 + 1
        if ruido and self.modelo not in ("aleatorio", "poisson", "inventario", "signos_vitales", "markov"):
            v += r.gauss(0, ruido)
        if "deriva" in self.fallas:
            self.deriva_acum += float(p.get("deriva_por_s", 0.5)) * dt
            v += self.deriva_acum
        if "fuera_de_rango" in self.fallas:
            hi = self.rango[1] if self.rango and self.rango[1] is not None else abs(v) + 1
            v = hi * 1.5 + abs(v)
        if "desconexion" in self.fallas:
            return None
        if self.iot:
            io = self.iot
            io["bateria"] = max(0.0, io["bateria"] - float(io.get("descarga_por_h", 1.0)) * dt / 3600.0)
            if "bateria_baja" in self.fallas:
                io["bateria"] = min(io["bateria"], 4.0)
            if io["bateria"] <= 0:
                return None
            sin_cob = "sin_cobertura" in self.fallas
            io["rssi_actual"] = round(float(io.get("rssi", -70)) + r.gauss(0, 3) - (40 if sin_cob else 0), 1)
            perdida = 0.85 if sin_cob else float(io.get("perdida", 0.0))
            io["seq"] += 1
            if r.random() < perdida:
                io["perdidos"] += 1
                return None
        lectura = {"id": self.id, "tipo": self.tipo, "modelo": self.modelo, "valor": round(v, 4),
                   "unidad": self.unidad, "t_sim": round(self.t, 3), "ts": time.time(), "simulado": True}
        if self.etiquetas:
            lectura["etiquetas"] = self.etiquetas
        if self.canales:
            lectura["canales"] = dict(self.canales)
        if self.kal:
            lectura["filtrado"] = round(self.kal.paso(v), 4)
        if self.modelo in ("pid", "primer_orden", "segundo_orden", "cadena_frio"):
            lectura["setpoint"] = self.setpoint
        if self.modelo == "pid":
            lectura["u"] = round(self.u, 4)
        if self.modelo == "enlace_rf":
            lectura["margen_db"] = self.canales["margen_db"]
            lectura["enlace_ok"] = self.canales["margen_db"] > 0
        if self.iot:
            io = self.iot
            lectura["iot"] = {"bateria": round(io["bateria"], 1), "rssi": io["rssi_actual"], "seq": io["seq"],
                              "perdidos": io["perdidos"], "firmware": io.get("firmware", "1.0.0"),
                              "protocolo": io.get("protocolo", "mqtt")}
        self.ultimo = lectura
        return lectura

    def violaciones(self, l):
        """List of (key, message) for out-of-range values, including channels."""
        out = []
        lo, hi = (self.rango + [None, None])[:2] if self.rango else (None, None)
        v = l["valor"]
        if (lo is not None and v < lo) or (hi is not None and v > hi):
            out.append(("rango", f"{self.cfg.get('nombre', self.id)}: {_fuera(v, lo, hi, self.unidad)}"))
        for c, (clo, chi) in self.rangos.items():
            x = (l.get("canales") or {}).get(c)
            if isinstance(x, (int, float)) and not isinstance(x, bool) and ((clo is not None and x < clo) or (chi is not None and x > chi)):
                out.append((f"rango:{c}", f"{c.upper() if len(c) <= 4 else c.replace('_', ' ')} {_fuera(x, clo, chi)}"))
        if l.get("enlace_ok") is False:
            out.append(("rf", f"Insufficient radio signal: margin of {_n(l['margen_db'])} dB"))
        alarmas = self.cfg.get("estados_alarma") or []
        if (l.get("canales") or {}).get("estado") in alarmas:
            out.append((f"estado:{l['canales']['estado']}", f"State: {l['canales']['estado'].replace('_', ' ')}"))
        if l.get("iot") and l["iot"]["bateria"] < 10:
            out.append(("bateria", f"Low battery: {_n(l['iot']['bateria'])} %"))
        return out

    def estado(self):
        return {"id": self.id, "nombre": self.cfg.get("nombre", self.id), "tipo": self.tipo, "modelo": self.modelo,
                "unidad": self.unidad, "rango": self.rango, "rangos": self.rangos, "etiquetas": self.etiquetas,
                "encendido": self.encendido, "setpoint": self.setpoint, "fallas": sorted(self.fallas),
                "iot": bool(self.iot), "ultimo": self.ultimo, "simulado": True}


# ---------------------------------------------------------------- minimal MQTT 3.1.1 (QoS 0)
class MQTT:
    def __init__(self, destino, client_id):
        host, _, puerto = destino.partition(":")
        self.host, self.puerto, self.cid, self.sock = host, int(puerto or 1883), client_id, None

    @staticmethod
    def _len(n):
        out = bytearray()
        while True:
            b, n = n % 128, n // 128
            out.append(b | (0x80 if n else 0))
            if not n:
                return bytes(out)

    @staticmethod
    def _str(s):
        b = s.encode()
        return struct.pack("!H", len(b)) + b

    def conectar(self):
        s = socket.create_connection((self.host, self.puerto), timeout=3)
        var = self._str("MQTT") + bytes([4, 0x02]) + struct.pack("!H", 60)
        pay = self._str(self.cid)
        s.sendall(bytes([0x10]) + self._len(len(var) + len(pay)) + var + pay)
        ack = s.recv(4)
        if len(ack) < 4 or ack[0] != 0x20 or ack[3] != 0:
            s.close()
            raise ConnectionError(f"Invalid CONNACK: {ack!r}")
        self.sock = s

    def publicar(self, topico, payload):
        if self.sock is None:
            self.conectar()
        cuerpo = self._str(topico) + payload
        try:
            self.sock.sendall(bytes([0x30]) + self._len(len(cuerpo)) + cuerpo)
        except OSError:
            self.sock = None
            raise


# ---------------------------------------------------------------- engine
class Simulador:
    def __init__(self, cfg, hz=5.0, speedup=1.0, seed=42, api=None, mqtt=None):
        self.rnd = random.Random(seed)
        cfg = resolver(cfg)
        lista = expandir(cfg.get("dispositivos", []), random.Random(seed + 99))
        ids = [d["id"] for d in lista]
        rep_ = sorted({i for i in ids if ids.count(i) > 1})
        if rep_:
            raise ValueError(f"Duplicate device ids (change the \"id\" when reusing a template): {', '.join(rep_[:5])}")
        self.disp = {d["id"]: Dispositivo(d, random.Random(self.rnd.random())) for d in lista}
        self.mocks = {m["id"]: m for m in cfg.get("mocks", [])}
        self.mock_rnd = random.Random(seed + 1)
        self.hz, self.speedup, self.api, self.mqtt_dest = hz, speedup, api, mqtt
        self.subs, self.lock = [], threading.Lock()
        self.eventos, self.seq, self.alerta, self.racha, self.ultima_viol = [], 0, {}, {}, {}
        self.envios = queue.Queue(maxsize=5000)
        self.stats = {"lecturas": 0, "enviadas_api": 0, "enviadas_mqtt": 0, "errores_envio": 0}

    # --- SSE broadcast
    def suscribir(self):
        q = queue.Queue(maxsize=500)
        with self.lock:
            self.subs.append(q)
        return q

    def desuscribir(self, q):
        with self.lock:
            if q in self.subs:
                self.subs.remove(q)

    def publicar(self, tipo, data):
        msg = f"event: {tipo}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"
        with self.lock:
            for q in list(self.subs):
                try:
                    q.put_nowait(msg)
                except queue.Full:
                    pass

    def evento(self, tipo, dispositivo, detalle, severidad="info"):
        self.seq += 1
        d = self.disp.get(dispositivo)
        e = {"n": self.seq, "tipo": tipo, "dispositivo": dispositivo, "detalle": detalle, "severidad": severidad,
             "ts": time.time(), "etiquetas": d.etiquetas if d else {}, "simulado": True}
        self.eventos = (self.eventos + [e])[-1000:]
        self.publicar("evento", e)
        if tipo in ("incidente", "resuelto"):
            self.salida("incidentes", dispositivo, e)
        return e

    def salida(self, clase, did, data):
        if not (self.api or self.mqtt_dest):
            return
        try:
            self.envios.put_nowait((clase, did, data))
        except queue.Full:
            self.stats["errores_envio"] += 1

    def _enviador(self):
        cli = MQTT(self.mqtt_dest, f"simulador-{os.getpid()}") if self.mqtt_dest else None
        espera_mqtt = 0.0
        while True:
            clase, did, data = self.envios.get()
            if self.api:
                try:
                    cab = {"Content-Type": "application/json"}
                    if os.environ.get("SIM_TOKEN"):   # service token: the API rejects anonymous ingestion
                        cab["Authorization"] = f"Bearer {os.environ['SIM_TOKEN']}"
                    req = urllib.request.Request(f"{self.api.rstrip('/')}/{clase}", data=json.dumps(data).encode(),
                                                 headers=cab, method="POST")
                    urllib.request.urlopen(req, timeout=2).read()
                    self.stats["enviadas_api"] += 1
                except Exception:
                    self.stats["errores_envio"] += 1
            if cli and time.time() >= espera_mqtt:
                d = self.disp.get(did)
                plantilla = (d.cfg.get("topico") if d else None) or "sim/{id}/telemetria"
                topico = fmt(plantilla, id=did, **(d.etiquetas if d else {}))
                if clase == "incidentes":
                    topico = topico.rsplit("/", 1)[0] + "/incidentes"
                try:
                    cli.publicar(topico, json.dumps(data, ensure_ascii=False).encode())
                    self.stats["enviadas_mqtt"] += 1
                except Exception:
                    self.stats["errores_envio"] += 1
                    espera_mqtt = time.time() + 2  # retry connecting in 2 s

    # --- real time
    def paso(self, dt_sim):
        lecturas = []
        for d in self.disp.values():
            l = d.avanzar(dt_sim)
            if l is None:
                sin = "desconexion" in d.fallas or (d.iot and d.iot["bateria"] <= 0)
                if sin and not self.alerta.get((d.id, "sin_datos")):
                    self.alerta[(d.id, "sin_datos")] = True
                    self.evento("incidente", d.id, "No data: device disconnected or out of battery", "alta")
                if "sin_cobertura" in d.fallas and not self.alerta.get((d.id, "cobertura")):
                    self.alerta[(d.id, "cobertura")] = True
                    self.evento("incidente", d.id, "High packet loss: no coverage", "media")
                continue
            if self.alerta.pop((d.id, "sin_datos"), None):
                self.evento("resuelto", d.id, "Device reconnected")
            if "sin_cobertura" not in d.fallas and self.alerta.pop((d.id, "cobertura"), None):
                self.evento("resuelto", d.id, "Coverage restored")
            # event correlation: opens after `confirmar` consecutive readings out of range and
            # resolves after `resolver` consecutive normal readings and `resolver_s` simulated seconds without
            # violations (hysteresis: prevents opening and closing the same incident near the threshold)
            activas = set()
            for clave, msg in d.violaciones(l):
                activas.add(clave)
                k = (d.id, clave)
                self.ultima_viol[k] = d.t
                self.racha[k] = self.racha.get(k, 0) + 1 if self.racha.get(k, 0) >= 0 else 1
                if not self.alerta.get(k) and self.racha[k] >= int(d.cfg.get("confirmar", 2)):
                    self.alerta[k] = True
                    sev = "alta" if clave.startswith("rango:") and d.modelo == "signos_vitales" else "media"
                    self.evento("incidente", d.id, msg, sev)
            for k in [k for k in list(self.racha) if k[0] == d.id and k[1] not in activas]:
                self.racha[k] = min(0, self.racha[k]) - 1
                if self.alerta.get(k) and -self.racha[k] >= int(d.cfg.get("resolver", 3)) and \
                        d.t - self.ultima_viol.get(k, d.t) >= float(d.cfg.get("resolver_s", 5)):
                    self.alerta.pop(k)
                    self.evento("resuelto", d.id, f"Normalized: {k[1]}")
                if not self.alerta.get(k) and self.racha[k] <= -3:
                    self.racha.pop(k)
            lecturas.append(l)
            self.stats["lecturas"] += 1
            self.salida("lecturas", d.id, l)
        if lecturas:
            self.publicar("lecturas", lecturas)
        return lecturas

    def correr(self):
        threading.Thread(target=self._enviador, daemon=True).start()
        periodo = 1.0 / self.hz
        prox = time.monotonic()
        while True:
            # fixed-period cyclic executive; if it falls behind, it does not accumulate debt   [Real time · 04]
            self.paso(periodo * self.speedup)
            prox += periodo
            espera = prox - time.monotonic()
            if espera > 0:
                time.sleep(espera)
            else:
                prox = time.monotonic()

    # --- control
    def falla(self, did, tipo, activa=True):
        if did in self.mocks:
            if tipo not in ("latencia", "error"):
                raise ValueError("Mocks accept 'latencia' or 'error' failures")
            self.mocks[did]["_falla_" + tipo] = bool(activa)
            self.evento("falla", did, f"{'Injected' if activa else 'Removed'}: {tipo}", "baja")
            return {"id": did, "fallas": [f for f in ("latencia", "error") if self.mocks[did].get("_falla_" + f)]}
        d = self.disp[did]
        if tipo not in FALLAS:
            raise ValueError(f"Unknown failure: {tipo}. Options: {', '.join(FALLAS)}")
        if activa:
            d.fallas[tipo] = time.time()
        else:
            d.fallas.pop(tipo, None)
            if tipo == "deriva":
                d.deriva_acum = 0.0
            if tipo == "bateria_baja" and d.iot:
                d.iot["bateria"] = 100.0
        self.evento("falla", did, f"{'Injected' if activa else 'Removed'}: {tipo}", "baja")
        return d.estado()

    def falla_grupo(self, etiqueta, valor, tipo, activa=True):
        ids = [d.id for d in self.disp.values() if str(d.etiquetas.get(etiqueta)) == str(valor)]
        for i in ids:
            self.falla(i, tipo, activa)
        return {"afectados": ids}

    def comando(self, did, cmd):
        d = self.disp[did]
        if "setpoint" in cmd:
            d.setpoint = float(cmd["setpoint"])
        if "encendido" in cmd:
            d.encendido = bool(cmd["encendido"])
        if cmd.get("reponer") and d.modelo == "inventario":
            d.valor = float(d.p.get("capacidad", 100))
            d.pedido = None
        self.evento("comando", did, json.dumps(cmd, ensure_ascii=False))
        return d.estado()

    def mock(self, mid, cuerpo):
        """Simulated external service: configurable latency, error rate and response."""
        m, r = self.mocks[mid], self.mock_rnd
        lat = max(0.0, r.gauss(m.get("latencia_ms", 150), m.get("latencia_sigma_ms", 40))) / 1000
        if m.get("_falla_latencia"):
            lat *= 10
        time.sleep(min(lat, 5))
        if r.random() < (1.0 if m.get("_falla_error") else m.get("tasa_error", 0.02)):
            self.evento("incidente", mid, "The simulated external service responded with an error", "media")
            return m.get("codigo_error", 502), {"ok": False, "error": m.get("mensaje_error", "Service unavailable (simulated)"), "simulado": True}
        resp = copy.deepcopy(respuesta_mock(m, cuerpo))
        m["_n"] = m.get("_n", 0) + 1
        resp = _rellenar(resp, {**{k: v for k, v in (cuerpo or {}).items() if isinstance(v, (str, int, float))},
                                "n": m["_n"], "uuid": "%032x" % r.getrandbits(128)})
        if not isinstance(resp, dict):
            resp = {"datos": resp}
        resp.update({"simulado": True, "referencia": f"{mid.upper()}-{r.randrange(10**8):08d}",
                     "latencia_ms": round(lat * 1000), "eco": cuerpo})
        return 200, resp

    def baseline(self, minutes, dt=None):
        """Runs the given number of simulated minutes (`minutes`) WITHOUT failures and counts incidents per device.
        Returns (false_alarms, episodes): episodes are those declared on purpose
        (markov with estados_alarma, signos_vitales or "episodios_esperados": true)."""
        dt = dt or self.speedup / self.hz      # the same step the deployment will use (--hz, --speedup)
        for _ in range(int(minutes * 60 / dt)):
            self.paso(dt)
        falsas, episodios = {}, {}
        for e in self.eventos:
            if e["tipo"] != "incidente" or e["dispositivo"] not in self.disp:
                continue
            d = self.disp[e["dispositivo"]]
            declarado = d.cfg.get("episodios_esperados") or d.modelo == "signos_vitales" or \
                (d.modelo == "markov" and d.cfg.get("estados_alarma"))
            dest = episodios if declarado else falsas
            dest.setdefault(d.id, []).append(e["detalle"])
        return falsas, episodios


# ---------------------------------------------------------------- HTTP
class _Servidor(ThreadingHTTPServer):
    daemon_threads = True

    def handle_error(self, request, client_address):
        pass  # SSE clients that close the connection: not an error


def servidor(sim, puerto, panel=True):
    class H(BaseHTTPRequestHandler):
        protocol_version = "HTTP/1.1"

        def log_message(self, *a):
            pass

        def _json(self, code, data):
            b = json.dumps(data, ensure_ascii=False).encode()
            self.send_response(code)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.send_header("Access-Control-Allow-Origin", "*")
            self.send_header("Content-Length", str(len(b)))
            self.end_headers()
            self.wfile.write(b)

        def _body(self):
            n = int(self.headers.get("Content-Length") or 0)
            try:
                return json.loads(self.rfile.read(n) or b"{}") if n else {}
            except json.JSONDecodeError:
                return {}

        def do_OPTIONS(self):
            self.send_response(204)
            for k, v in (("Access-Control-Allow-Origin", "*"), ("Access-Control-Allow-Methods", "GET, POST, OPTIONS"),
                         ("Access-Control-Allow-Headers", "Content-Type"), ("Content-Length", "0")):
                self.send_header(k, v)
            self.end_headers()

        def do_GET(self):
            ruta = self.path.split("?")[0].rstrip("/") or "/"
            if ruta == "/" and panel:
                b = (AQUI / "panel.html").read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(b)))
                self.end_headers()
                self.wfile.write(b)
            elif ruta == "/salud":
                self._json(200, {"ok": True, "dispositivos": len(sim.disp), "mocks": len(sim.mocks), **sim.stats})
            elif ruta == "/dispositivos":
                self._json(200, {"dispositivos": [d.estado() for d in sim.disp.values()],
                                 "mocks": [{"id": k, "nombre": v.get("nombre", k),
                                            "fallas": [f for f in ("latencia", "error") if v.get("_falla_" + f)]}
                                           for k, v in sim.mocks.items()],
                                 "fallas": FALLAS, "hz": sim.hz, "speedup": sim.speedup,
                                 "salidas": {"api": sim.api, "mqtt": sim.mqtt_dest}})
            elif ruta == "/eventos":
                n = 50
                if "n=" in self.path:
                    try:
                        n = int(self.path.split("n=")[1].split("&")[0])
                    except ValueError:
                        pass
                self._json(200, sim.eventos[-n:])
            elif ruta == "/stream":
                self.send_response(200)
                for k, v in (("Content-Type", "text/event-stream"), ("Cache-Control", "no-cache"),
                             ("X-Accel-Buffering", "no"), ("Access-Control-Allow-Origin", "*"), ("Connection", "keep-alive")):
                    self.send_header(k, v)
                self.end_headers()
                q = sim.suscribir()
                try:
                    self.wfile.write(b"retry: 2000\n\n")
                    self.wfile.flush()
                    while True:
                        try:
                            msg = q.get(timeout=15)
                        except queue.Empty:
                            msg = ": ping\n\n"
                        self.wfile.write(msg.encode())
                        self.wfile.flush()
                except OSError:
                    pass
                finally:
                    sim.desuscribir(q)
            else:
                self._json(404, {"error": "not found"})

        def do_POST(self):
            partes = [p for p in self.path.split("?")[0].split("/") if p]
            b = self._body()
            try:
                if len(partes) == 3 and partes[0] == "dispositivos" and partes[2] == "falla":
                    return self._json(200, sim.falla(partes[1], b.get("tipo"), b.get("activa", True)))
                if len(partes) == 3 and partes[0] == "dispositivos" and partes[2] == "comando":
                    return self._json(200, sim.comando(partes[1], b))
                if partes == ["grupo", "falla"]:
                    return self._json(200, sim.falla_grupo(b["etiqueta"], b["valor"], b["tipo"], b.get("activa", True)))
                if len(partes) == 2 and partes[0] == "mock":
                    return self._json(*sim.mock(partes[1], b))
                self._json(404, {"error": "not found"})
            except KeyError as e:
                self._json(404, {"error": f"does not exist: {e}"})
            except ValueError as e:
                self._json(400, {"error": str(e)})

    return _Servidor(("0.0.0.0", puerto), H)


def main():
    env = os.environ.get
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default=env("SIM_CONFIG", str(AQUI / "devices.json")))
    ap.add_argument("--port", type=int, default=int(env("SIM_PORT", 8090)))
    ap.add_argument("--hz", type=float, default=float(env("SIM_HZ", 5)))
    ap.add_argument("--speedup", type=float, default=float(env("SIM_SPEEDUP", 1)),
                    help="simulated-time acceleration factor (1 = real time)")
    ap.add_argument("--seed", type=int, default=int(env("SIM_SEED", 42)))
    ap.add_argument("--api", default=env("SIM_API_URL"))
    ap.add_argument("--mqtt", default=env("SIM_MQTT"), help="host:port of an MQTT broker")
    ap.add_argument("--no-panel", action="store_true")
    ap.add_argument("--catalog", action="store_true", help="lists the reusable templates and exits")
    ap.add_argument("--baseline", type=float, metavar="MIN",
                    help="runs MIN simulated minutes without failures, reports incidents and exits (1 if there are false alarms)")
    a = ap.parse_args()
    if a.baseline:
        sim = Simulador(cargar_config(a.config), a.hz, a.speedup, a.seed)
        falsas, episodios = sim.baseline(a.baseline)
        for titulo, grupo in (("Declared episodes (on purpose)", episodios), ("FALSE ALARMS (no injected failure)", falsas)):
            if grupo:
                print(titulo)
                for did, det in grupo.items():
                    print(f"  {did:<28} {len(det):>3} incident(s) · e.g. {det[0]}")
        print(f"Baseline of {a.baseline:g} simulated min with {len(sim.disp)} devices: "
              f"{sum(map(len, falsas.values()))} false alarms, {sum(map(len, episodios.values()))} declared episodes.")
        sys.exit(1 if falsas else 0)
    if a.catalog:
        cat = cargar_catalogo()
        print("DEVICES  (use them with {\"usa\": \"<template>\", ...})")
        for k, v in cat["dispositivos"].items():
            print(f"  {k:<22} {v.get('modelo', ''):<15} {v.get('dominio', ''):<26} {v.get('descripcion', '')}")
        print("MOCKS")
        for k, v in cat["mocks"].items():
            print(f"  {k:<22} {v.get('nombre', '')}")
        return
    cfg = cargar_config(a.config)
    sim = Simulador(cfg, a.hz, a.speedup, a.seed, a.api, a.mqtt)
    threading.Thread(target=sim.correr, daemon=True).start()
    srv = servidor(sim, a.port, not a.no_panel)
    salidas = ", ".join(x for x in (a.api and f"API {a.api}", a.mqtt and f"MQTT {a.mqtt}") if x) or "panel/SSE only"
    print(f"Simulator at http://localhost:{a.port} · {len(sim.disp)} devices · {len(sim.mocks)} mocks · "
          f"{a.hz} Hz · x{a.speedup} · {salidas}", flush=True)
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
