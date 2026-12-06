"""Pruebas del simulador: python3 -m unittest -v test_simulador (desde esta carpeta)."""
import json, math, socket, threading, time, unittest, urllib.request
from pathlib import Path

import simulador as S

CFG = json.loads((Path(__file__).parent / "dispositivos.json").read_text(encoding="utf-8"))


def nuevo(**kw):
    return S.Simulador(CFG, semilla=7, **kw)


class Modelos(unittest.TestCase):
    def test_primer_orden_converge(self):
        sim = nuevo()
        d = sim.disp["nivel-tanque"]; d.p["ruido"] = 0
        for _ in range(int(5 * d.p["tau"] / 0.2)):
            d.avanzar(0.2)
        self.assertAlmostEqual(d.valor, d.setpoint, delta=1.0)  # 5τ ≈ 99 %

    def test_pid_llega_al_setpoint(self):
        sim = nuevo()
        d = sim.disp["temp-sala"]; d.p["ruido"] = 0
        for _ in range(3000):
            d.avanzar(0.1)
        self.assertAlmostEqual(d.valor, d.setpoint, delta=0.3)

    def test_segundo_orden_subamortiguado_sobrepasa(self):
        sim = nuevo()
        d = sim.disp["bascula"]; d.p["ruido"] = 0
        maximo = 0
        for _ in range(400):
            d.avanzar(0.05); maximo = max(maximo, d.valor)
        self.assertGreater(maximo, d.setpoint)  # zeta < 1 → sobrepaso

    def test_enlace_rf_fspl(self):
        # FSPL(2 km, 915 MHz) = 20log10(2)+20log10(915)+32.44 ≈ 97.69 dB
        fspl = 20 * math.log10(2) + 20 * math.log10(915) + 32.44
        self.assertAlmostEqual(fspl, 97.69, delta=0.05)

    def test_reproducible_con_semilla(self):
        a, b = nuevo(), nuevo()
        la = [a.paso(0.2) for _ in range(20)]
        lb = [b.paso(0.2) for _ in range(20)]
        val = lambda ls: [[(x["id"], x["valor"]) for x in l] for l in ls]
        self.assertEqual(val(la), val(lb))


class Fallas(unittest.TestCase):
    def test_desconexion_genera_incidente_y_sin_lecturas(self):
        sim = nuevo()
        sim.falla("nivel-tanque", "desconexion")
        ids = {l["id"] for l in sim.paso(0.2)}
        self.assertNotIn("nivel-tanque", ids)
        self.assertTrue(any(e["tipo"] == "incidente" and e["dispositivo"] == "nivel-tanque" for e in sim.eventos))

    def test_fuera_de_rango_y_resolucion(self):
        sim = nuevo()
        sim.falla("bascula", "fuera_de_rango"); sim.paso(0.2); sim.paso(0.2)
        sim.falla("bascula", "fuera_de_rango", False)
        for _ in range(50):
            sim.paso(0.2)
        tipos = [e["tipo"] for e in sim.eventos if e["dispositivo"] == "bascula"]
        self.assertIn("incidente", tipos); self.assertIn("resuelto", tipos)

    def test_mock_falla_error(self):
        sim = nuevo()
        sim.mocks["sms"]["latencia_ms"] = 1; sim.mocks["sms"]["_falla_error"] = True
        code, data = sim.mock("sms", {})
        self.assertGreaterEqual(code, 500); self.assertTrue(data["simulado"])


PRESETS = Path(__file__).parent / "presets"


def preset(nombre, **kw):
    return S.Simulador(json.loads((PRESETS / nombre).read_text(encoding="utf-8")), semilla=3, **kw)


class IoTYFlotas(unittest.TestCase):
    def test_flota_se_expande_con_etiquetas(self):
        sim = preset("supermercados.json")
        estantes = [d for d in sim.disp.values() if d.modelo == "inventario"]
        self.assertEqual(len(estantes), 24)
        self.assertEqual(len({d.id for d in estantes}), 24)
        self.assertEqual({d.etiquetas["tienda"] for d in estantes}, {"GT-01", "MX-02", "ES-03", "US-04"})
        self.assertIn("GT-01", estantes[0].id)

    def test_presets_corren_y_publican(self):
        for nombre in sorted(p.name for p in PRESETS.glob("*.json")):
            sim = preset(nombre)
            total = sum(len(sim.paso(1.0)) for _ in range(120))
            self.assertGreater(total, 0, nombre)

    def test_inventario_vende_y_repone(self):
        sim = preset("supermercados.json")
        d = next(x for x in sim.disp.values() if x.modelo == "inventario")
        d.p.update(ventas_por_hora=3600, reorden=20, lead_time_s=30, capacidad=100)
        minimo, repuso = 1e9, False
        for _ in range(400):
            antes = d.valor
            d.avanzar(1.0)
            minimo = min(minimo, d.valor)
            repuso |= d.valor > antes + 10
        self.assertLessEqual(minimo, 20)
        self.assertTrue(repuso)

    def test_cadena_frio_puerta_sube_temperatura(self):
        sim = preset("supermercados.json")
        d = next(x for x in sim.disp.values() if x.modelo == "cadena_frio")
        d.puerta_hasta = 10_000
        for _ in range(300):
            d.avanzar(1.0)
        self.assertGreater(d.valor, 8)

    def test_signos_vitales_episodio_genera_incidente_alto(self):
        sim = preset("hospitales.json")
        d = next(x for x in sim.disp.values() if x.cfg["tipo"] == "monitor_signos")
        d.episodio_hasta = 10_000
        sim.paso(1.0); sim.paso(1.0)
        ev = [e for e in sim.eventos if e["dispositivo"] == d.id and e["tipo"] == "incidente"]
        self.assertTrue(ev)
        self.assertIn("alta", {e["severidad"] for e in ev})

    def test_bateria_baja_y_sin_cobertura(self):
        sim = preset("hospitales.json")
        w = next(x for x in sim.disp.values() if x.cfg["tipo"] == "wearable")
        sim.falla(w.id, "bateria_baja")
        w.iot["perdida"] = 0
        sim.paso(1.0); sim.paso(1.0)
        sim.falla(w.id, "sin_cobertura")
        for _ in range(30):
            sim.paso(1.0)
        detalles = " ".join(e["detalle"] for e in sim.eventos if e["dispositivo"] == w.id)
        self.assertIn("Batería baja", detalles)
        self.assertIn("sin cobertura", detalles)
        self.assertGreater(w.iot["perdidos"], 10)

    def test_falla_por_grupo(self):
        sim = preset("supermercados.json")
        r = sim.falla_grupo("tienda", "GT-01", "desconexion")
        self.assertTrue(r["afectados"])
        ids = {l["id"] for l in sim.paso(1.0)}
        self.assertFalse(ids & set(r["afectados"]))


    def test_pid_estable_con_paso_grande(self):
        sim = preset("hospitales.json")
        b = next(x for x in sim.disp.values() if x.modelo == "pid")
        b.p["ruido"] = 0
        for _ in range(200):
            b.avanzar(5.0)  # x20 a 4 Hz
        self.assertAlmostEqual(b.valor, b.setpoint, delta=1.0)

    def test_variacion_respeta_lista(self):
        sim = preset("hospitales.json")
        temps = {round(x.p["temp"], 3) for x in sim.disp.values() if x.cfg["tipo"] == "monitor_signos"}
        self.assertEqual(temps, {36.8})

    def test_incidente_requiere_confirmacion(self):
        sim = preset("supermercados.json")
        d = next(x for x in sim.disp.values() if x.modelo == "cadena_frio")
        sim.falla(d.id, "fuera_de_rango")
        sim.paso(1.0)
        self.assertFalse([e for e in sim.eventos if e["dispositivo"] == d.id and e["tipo"] == "incidente"])
        sim.paso(1.0)
        self.assertTrue([e for e in sim.eventos if e["dispositivo"] == d.id and e["tipo"] == "incidente"])


class Personalizables(unittest.TestCase):
    def cfg(self, d):
        return S.Simulador({"dispositivos": [d]}, semilla=1)

    def test_expresion(self):
        sim = self.cfg({"id": "x", "modelo": "expresion", "rango": [0, 30],
                        "parametros": {"objetivo": 20, "amp": 3, "periodo": 60, "formula": "objetivo + amp*sin(2*pi*t/periodo)"}})
        vals = [sim.paso(5.0)[0]["valor"] for _ in range(24)]
        self.assertAlmostEqual(max(vals), 23, delta=0.2)
        self.assertAlmostEqual(min(vals), 17, delta=0.2)

    def test_expresion_rechaza_codigo(self):
        with self.assertRaises(ValueError):
            S.compilar_formula("__import__('os').system('echo hola')")
        with self.assertRaises(ValueError):
            S.compilar_formula("x.__class__")

    def test_markov_cambia_de_estado_y_alarma(self):
        sim = self.cfg({"id": "m", "modelo": "markov", "estados_alarma": ["falla"],
                        "parametros": {"estado_inicial": "operando", "estados": {
                            "operando": {"valor": 1, "a": {"falla": 3600}}, "falla": {"valor": 0, "a": {"operando": 0}}}}})
        sim.paso(1.0); sim.paso(1.0); sim.paso(1.0)
        self.assertEqual(sim.disp["m"].estado_m, "falla")
        self.assertTrue(any(e["tipo"] == "incidente" and "falla" in e["detalle"] for e in sim.eventos))


class Reutilizables(unittest.TestCase):
    def test_todas_las_plantillas_funcionan(self):
        cat = S.cargar_catalogo()
        cfg = {"dispositivos": [{"usa": k, "id": f"{k}-{{i}}", "cantidad": 2} for k in cat["dispositivos"]],
               "mocks": [{"usa": k, "id": k, "latencia_ms": 1} for k in cat["mocks"]]}
        sim = S.Simulador(cfg, semilla=4)
        self.assertEqual(len(sim.disp), 2 * len(cat["dispositivos"]))
        total = sum(len(sim.paso(10.0)) for _ in range(60))
        self.assertGreater(total, 0)
        for k in cat["mocks"]:
            sim.mocks[k]["tasa_error"] = 0
            self.assertEqual(sim.mock(k, {})[0], 200)

    def test_usa_con_cambios(self):
        sim = S.Simulador({"dispositivos": [{"usa": "camara_frio", "id": "frio-{tienda}", "cantidad": 2, "rango": [-25, -15],
                                             "etiquetas": {"tienda": ["A", "B"]}, "parametros": {"setpoint": -18, "inicial": -18}, "iot": None}]}, semilla=1)
        d = sim.disp["frio-A"]
        self.assertEqual(d.rango, [-25, -15]); self.assertEqual(d.setpoint, -18)
        self.assertEqual(d.p["tau"], 300)          # se conserva de la plantilla
        self.assertIsNone(d.iot)                    # null lo quitó

    def test_linea_base_sin_falsas_alarmas(self):
        # sin fallas inyectadas, ninguna plantilla ni preset abre incidentes salvo sus episodios declarados
        cat = S.cargar_catalogo()
        for k in cat["dispositivos"]:
            sim = S.Simulador({"dispositivos": [{"usa": k, "id": f"{k}-{{i}}", "cantidad": 3}]}, semilla=11)
            falsas, _ = sim.linea_base(30, dt=1.0)
            self.assertEqual(falsas, {}, k)
        for f in [*PRESETS.glob("*.json"), Path(__file__).parent / "dispositivos.json"]:
            falsas, _ = S.Simulador(S.cargar_config(f), semilla=3).linea_base(20)
            self.assertEqual(falsas, {}, f.name)

    def test_histeresis_un_incidente_por_episodio(self):
        sim = S.Simulador({"dispositivos": [{"usa": "monitor_signos", "id": "m1", "variacion": 0}]}, semilla=2)
        d = sim.disp["m1"]
        d.p["fc"] = 76                      # en el episodio queda en ≈ 121 lpm, pegado al umbral de 120
        d.episodio_hasta = 120
        for _ in range(600):
            sim.paso(0.2)
        n = sum(1 for e in sim.eventos if e["tipo"] == "incidente" and "FC" in e["detalle"])
        self.assertLessEqual(n, 2)

    def test_mock_respuestas_por_campo_y_marcadores(self):
        sim = S.Simulador({"mocks": [{"id": "hce", "latencia_ms": 1, "tasa_error": 0,
                                       "respuestas_por": {"campo": "sede", "valores": {"A": {"total": 2}, "B": {"total": 5}},
                                                          "defecto": {"total": 0}},
                                       "respuesta": {"x": 1}},
                                      {"id": "tele", "latencia_ms": 1, "tasa_error": 0,
                                       "respuesta": {"sala": "sala-{uuid}", "orden": "{n}", "cita": "cita-{cita_id}"}}]}, semilla=1)
        self.assertEqual(sim.mock("hce", {"sede": "B"})[1]["total"], 5)
        self.assertEqual(sim.mock("hce", {"sede": "Z"})[1]["total"], 0)
        a, b = sim.mock("tele", {"cita_id": 7})[1], sim.mock("tele", {"cita_id": 8})[1]
        self.assertNotEqual(a["sala"], b["sala"])
        self.assertEqual((a["orden"], b["orden"], b["cita"]), ("1", "2", "cita-8"))

    def test_plantilla_inexistente(self):
        with self.assertRaises(ValueError):
            S.Simulador({"dispositivos": [{"usa": "no_existe"}]})

    def test_ids_repetidos(self):
        with self.assertRaises(ValueError):
            S.Simulador({"dispositivos": [{"usa": "horno"}, {"usa": "horno"}]})

    def test_incluye(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as td:
            a = os.path.join(td, "a.json"); b = os.path.join(td, "b.json")
            open(a, "w").write(json.dumps({"dispositivos": [{"usa": "horno", "id": "h1"}]}))
            open(b, "w").write(json.dumps({"incluye": ["a.json"], "dispositivos": [{"usa": "hvac", "id": "c1"}], "mocks": [{"usa": "sms"}]}))
            cfg = S.cargar_config(b)
            sim = S.Simulador(cfg)
            self.assertEqual(set(sim.disp), {"h1", "c1"}); self.assertIn("sms", sim.mocks)


class MQTTPublica(unittest.TestCase):
    def test_publica_en_broker(self):
        srv = socket.socket(); srv.bind(("127.0.0.1", 0)); srv.listen(1)
        puerto, recibido = srv.getsockname()[1], {}

        def broker():
            c, _ = srv.accept()
            c.recv(1024)                     # CONNECT
            c.sendall(bytes([0x20, 2, 0, 0]))  # CONNACK aceptado
            data = b""
            c.settimeout(3)
            try:
                while len(data) < 40:
                    data += c.recv(4096)
            except socket.timeout:
                pass
            recibido["data"] = data
            c.close()
        t = threading.Thread(target=broker, daemon=True); t.start()
        cli = S.MQTT(f"127.0.0.1:{puerto}", "prueba")
        cli.publicar("cadena/LATAM/GT-01/estante/x/telemetria", b'{"valor": 1}')
        t.join(4); srv.close()
        self.assertEqual(recibido["data"][0], 0x30)
        self.assertIn(b"cadena/LATAM/GT-01/estante/x/telemetria", recibido["data"])


class HTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.sim = nuevo(hz=20)
        threading.Thread(target=cls.sim.correr, daemon=True).start()
        cls.srv = S.servidor(cls.sim, 0)
        cls.url = f"http://127.0.0.1:{cls.srv.server_address[1]}"
        threading.Thread(target=cls.srv.serve_forever, daemon=True).start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown(); cls.srv.server_close()

    def get(self, p):
        return json.loads(urllib.request.urlopen(self.url + p, timeout=3).read())

    def post(self, p, b):
        r = urllib.request.Request(self.url + p, data=json.dumps(b).encode(), headers={"Content-Type": "application/json"}, method="POST")
        return json.loads(urllib.request.urlopen(r, timeout=3).read())

    def test_salud_y_dispositivos(self):
        self.assertTrue(self.get("/salud")["ok"])
        self.assertEqual(len(self.get("/dispositivos")["dispositivos"]), len(CFG["dispositivos"]))

    def test_stream_en_tiempo_real(self):
        r = urllib.request.urlopen(self.url + "/stream", timeout=3)
        t0, visto = time.time(), False
        while time.time() - t0 < 2:
            linea = r.readline().decode()
            if linea.startswith("event: lecturas"):
                visto = True; break
        r.close()
        self.assertTrue(visto)

    def test_comando_setpoint(self):
        self.assertEqual(self.post("/dispositivos/temp-sala/comando", {"setpoint": 24})["setpoint"], 24.0)

    def test_panel(self):
        html = urllib.request.urlopen(self.url + "/", timeout=3).read().decode()
        self.assertIn("Simulador en vivo", html)


if __name__ == "__main__":
    unittest.main()
