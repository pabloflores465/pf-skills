#!/usr/bin/env python3
"""Evaluación financiera del business case [Ingeniería Económica 04-12; Admin. empresas de TI 05].
Calcula flujo de caja, VPN a la TMAR, TIR, periodo de recuperación (simple y descontado), B/C, ROI,
sensibilidad, escenarios y el margen de caída de beneficios que aguanta el proyecto. Escribe tablas
Markdown listas para pegar (las cifras del documento SIEMPRE salen de aquí) y un JSON con los números.

Uso: python3 -I finanzas.py supuestos.json SALIDA_SIN_EXTENSION [--graficos OUT/business-case/graficos]
     → SALIDA.md, SALIDA.json y (con --graficos) las especificaciones de flujo, puente de valor, sensibilidad y escenarios

supuestos.json (montos por periodo; periodo 0 = inversión inicial):
{
  "moneda": "USD", "periodo": "año", "horizonte": 5,
  "tmar": 0.12,                       // o "wacc": {"deuda": 0.4, "costo_deuda": 0.10, "capital": 0.6, "costo_capital": 0.15, "impuesto": 0.25}
  "inversion":  [{"concepto": "Desarrollo", "monto": 900000, "periodo": 0}],
  "costos":     [{"concepto": "Nube", "tipo": "fijo", "monto": 120000, "crecimiento": 0.03, "desde": 1},
                 {"concepto": "Soporte por unidad", "tipo": "variable", "unitario": 1800, "variable": "unidades", "desde": 1}],
  "beneficios": [{"concepto": "Menos horas de espera", "monto": [200000, 450000, 700000, 750000, 800000], "fuente": "…"}],
  "variables":  {"unidades": [10, 25, 50, 50, 50]},
  "salvamento": 0
}
monto puede ser un número (con "crecimiento" anual opcional desde "desde") o una lista por periodo 1..N.
"""
import json, sys
from pathlib import Path


def fmt(v, mon="", dec=0):
    s = f"{abs(v):,.{dec}f}"
    return f"{'-' if v < 0 else ''}{mon + ' ' if mon else ''}{s}"


def bcs(v):
    return "—" if v is None else f"{v:.2f}"


def pct(v, dec=1):
    return "no existe" if v is None else f"{v * 100:.{dec}f} %"


def serie(item, N, variables):
    out = [0.0] * (N + 1)
    desde = int(item.get("desde", 1))
    if item.get("tipo") == "variable":
        var = variables[item["variable"]]
        for t in range(max(1, desde), N + 1):
            out[t] = item["unitario"] * (var[t - 1] if t - 1 < len(var) else var[-1])
        return out
    m = item.get("monto", 0)
    if isinstance(m, list):
        for t in range(1, N + 1):
            out[t] = float(m[t - 1]) if t - 1 < len(m) else float(m[-1])
        return out
    g = float(item.get("crecimiento", 0))
    for t in range(max(1, desde), N + 1):
        out[t] = m * (1 + g) ** (t - desde)
    return out


def flujos(S, f_inv=1.0, f_ben=1.0, f_cos=1.0):
    N, var = int(S["horizonte"]), S.get("variables", {})
    inv = [0.0] * (N + 1)
    for i in S.get("inversion", []):
        inv[int(i.get("periodo", 0))] += i["monto"] * f_inv
    cos = [sum(c) * f_cos for c in zip(*[serie(c, N, var) for c in S.get("costos", [])])] if S.get("costos") else [0.0] * (N + 1)
    ben = [sum(b) * f_ben for b in zip(*[serie(b, N, var) for b in S.get("beneficios", [])])] if S.get("beneficios") else [0.0] * (N + 1)
    neto = [ben[t] - cos[t] - inv[t] for t in range(N + 1)]
    neto[N] += S.get("salvamento", 0)
    return inv, cos, ben, neto


def vpn(neto, i):
    return sum(f / (1 + i) ** t for t, f in enumerate(neto))


def tir(neto):
    lo, hi = -0.99, 10.0
    flo, fhi = vpn(neto, lo), vpn(neto, hi)
    if flo * fhi > 0:
        return None
    for _ in range(200):
        mid = (lo + hi) / 2; fm = vpn(neto, mid)
        if flo * fm <= 0: hi = mid
        else: lo, flo = mid, fm
    return (lo + hi) / 2


def payback(neto, i=None):
    acum = 0.0
    for t, f in enumerate(neto):
        v = f / (1 + i) ** t if i is not None else f
        if acum < 0 <= acum + v and t > 0:
            return t - 1 + (-acum / v)
        acum += v
    return None


def indicadores(S, i, **f):
    inv, cos, ben, neto = flujos(S, **f)
    vp_b = sum(b / (1 + i) ** t for t, b in enumerate(ben))
    vp_c = sum((c + v) / (1 + i) ** t for t, (c, v) in enumerate(zip(cos, inv)))
    return {"vpn": vpn(neto, i), "tir": tir(neto), "payback": payback(neto), "payback_desc": payback(neto, i),
            "bc": vp_b / vp_c if vp_c else None, "roi": (sum(neto) / sum(inv)) if sum(inv) else None}


def main():
    S = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8")); base = Path(sys.argv[2])
    mon, per, N = S.get("moneda", "USD"), S.get("periodo", "año"), int(S["horizonte"])
    md = []
    if "wacc" in S:
        w = S["wacc"]; t = w.get("impuesto", 0)
        i = w["deuda"] * w["costo_deuda"] * (1 - t) + w["capital"] * w["costo_capital"]
        md += ["Tabla: Cálculo de la TMAR a partir del costo de capital (WACC)", "",
               "| Fuente | Peso | Costo | Aporte |", "|---|--:|--:|--:|",
               f"| Deuda (después de impuestos, t = {pct(t, 0)}) | {pct(w['deuda'], 0)} | {pct(w['costo_deuda'])} | {pct(w['deuda'] * w['costo_deuda'] * (1 - t), 2)} |",
               f"| Capital propio | {pct(w['capital'], 0)} | {pct(w['costo_capital'])} | {pct(w['capital'] * w['costo_capital'], 2)} |",
               f"| **TMAR = WACC** | | | **{pct(i, 2)}** |", ""]
    else:
        i = float(S["tmar"])
    inv, cos, ben, neto = flujos(S)
    cab = "| Concepto | " + " | ".join(f"{per.capitalize()} {t}" for t in range(N + 1)) + " |"
    sep = "|---|" + "--:|" * (N + 1)
    fila = lambda n, v, b=False: f"| {'**' + n + '**' if b else n} | " + " | ".join(("**" + fmt(x) + "**") if b else fmt(x) for x in v) + " |"
    var = S.get("variables", {})
    md += [f"Tabla: Flujo de caja proyectado ({mon}, horizonte de {N} {per}s, TMAR {pct(i)})", "", cab, sep]
    for it in S.get("inversion", []):
        v = [0.0] * (N + 1); v[int(it.get("periodo", 0))] = -it["monto"]; md.append(fila(f"Inversión: {it['concepto']}", v))
    for it in S.get("costos", []):
        md.append(fila(f"Costo {'variable' if it.get('tipo') == 'variable' else 'fijo'}: {it['concepto']}", [-x for x in serie(it, N, var)]))
    for it in S.get("beneficios", []):
        md.append(fila(f"Beneficio: {it['concepto']}", serie(it, N, var)))
    if S.get("salvamento"):
        v = [0.0] * (N + 1); v[N] = S["salvamento"]; md.append(fila("Valor de salvamento", v))
    acum, a = [], 0.0
    for x in neto: a += x; acum.append(a)
    desc = [x / (1 + i) ** t for t, x in enumerate(neto)]
    acum_d, a = [], 0.0
    for x in desc: a += x; acum_d.append(a)
    md += [fila("Flujo neto", neto, True), fila("Flujo neto acumulado", acum), fila(f"Flujo descontado al {pct(i)}", desc), fila("Descontado acumulado", acum_d), ""]
    nota = [f"{it['concepto']}: {it['fuente']}" for it in S.get("beneficios", []) if it.get("fuente")]
    if nota:
        md += ["Nota: Origen de los beneficios. " + "; ".join(nota) + ".", ""]

    I = indicadores(S, i)
    pb = lambda v: "no se recupera en el horizonte" if v is None else f"{v:.1f} {per}s"
    viable = I["vpn"] >= 0 and (I["tir"] is None or I["tir"] >= i)
    md += [f"Tabla: Indicadores de rentabilidad (TMAR {pct(i)})", "", "| Indicador | Valor | Criterio | Resultado |", "|---|--:|---|---|",
           f"| Valor presente neto (VPN) | {fmt(I['vpn'], mon)} | VPN ≥ 0 | {'Cumple' if I['vpn'] >= 0 else 'No cumple'} |",
           f"| Tasa interna de retorno (TIR) | {pct(I['tir'])} | TIR ≥ TMAR ({pct(i)}) | {'Cumple' if I['tir'] is not None and I['tir'] >= i else 'No cumple'} |",
           f"| Relación beneficio/costo (B/C) | {bcs(I['bc'])} | B/C ≥ 1 | {'Cumple' if (I['bc'] or 0) >= 1 else 'No cumple'} |",
           f"| Periodo de recuperación simple | {pb(I['payback'])} | Referencia | Guía, no criterio de decisión |",
           f"| Periodo de recuperación descontado | {pb(I['payback_desc'])} | ≤ horizonte ({N} {per}s) | {'Cumple' if I['payback_desc'] is not None else 'No cumple'} |",
           f"| ROI acumulado del horizonte | {pct(I['roi'])} | > 0 | {'Cumple' if (I['roi'] or 0) > 0 else 'No cumple'} |", ""]

    # sensibilidad de un factor
    filas = []
    for nombre, clave, vals in [("Beneficios", "f_ben", [-0.30, -0.20, -0.10, 0.10, 0.20]), ("Inversión", "f_inv", [0.10, 0.20, 0.30]), ("Costos de operación", "f_cos", [0.10, 0.20, 0.30])]:
        for d in vals:
            r = indicadores(S, i, **{clave: 1 + d})
            filas.append(f"| {nombre} {'+' if d > 0 else '−'}{abs(d) * 100:.0f} % | {fmt(r['vpn'], mon)} | {pct(r['tir'])} | {pb(r['payback_desc'])} | {'Viable' if r['vpn'] >= 0 else 'No viable'} |")
    for tm in sorted({max(0.01, i - 0.05), i + 0.05, i + 0.10}):
        r = indicadores(S, tm)
        filas.append(f"| TMAR {pct(tm)} | {fmt(r['vpn'], mon)} | {pct(r['tir'])} | {pb(payback(flujos(S)[3], tm))} | {'Viable' if r['vpn'] >= 0 else 'No viable'} |")
    md += ["Tabla: Análisis de sensibilidad (una variable a la vez)", "", "| Cambio | VPN | TIR | Recuperación descontada | Decisión |", "|---|--:|--:|--:|---|", *filas, ""]

    # escenarios
    esc = [("Pesimista", dict(f_ben=0.75, f_inv=1.15, f_cos=1.10), "beneficios −25 %, inversión +15 %, costos +10 %"),
           ("Base", {}, "supuestos del caso"), ("Optimista", dict(f_ben=1.15, f_inv=0.95, f_cos=0.95), "beneficios +15 %, inversión −5 %, costos −5 %")]
    md += ["Tabla: Escenarios", "", "| Escenario | Supuestos | VPN | TIR | B/C | Decisión |", "|---|---|--:|--:|--:|---|"]
    res_esc = {}
    for n, f, d in esc:
        r = indicadores(S, i, **f); res_esc[n] = r
        md.append(f"| {n} | {d} | {fmt(r['vpn'], mon)} | {pct(r['tir'])} | {bcs(r['bc'])} | {'Viable' if r['vpn'] >= 0 else 'No viable'} |")
    # margen: cuánto pueden caer los beneficios con VPN ≥ 0
    lo, hi = 0.0, 1.0
    if indicadores(S, i, f_ben=0.0)["vpn"] >= 0:
        margen = 1.0
    elif I["vpn"] < 0:
        margen = 0.0
    else:
        for _ in range(60):
            mid = (lo + hi) / 2
            if indicadores(S, i, f_ben=1 - mid)["vpn"] >= 0: lo = mid
            else: hi = mid
        margen = lo
    md += ["", f"Punto de quiebre: los beneficios pueden caer hasta **{margen * 100:.1f} %** respecto del escenario base antes de que el VPN sea negativo.", ""]
    md += [f"**Decisión financiera:** {'el proyecto es viable' if viable else 'el proyecto NO es viable'} a la TMAR de {pct(i)}: VPN {fmt(I['vpn'], mon)}, TIR {pct(I['tir'])}, B/C {bcs(I['bc'])} y recuperación descontada en {pb(I['payback_desc'])}."]

    base.parent.mkdir(parents=True, exist_ok=True)
    base.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")
    base.with_suffix(".json").write_text(json.dumps({"tmar": i, "moneda": mon, "horizonte": N, "inversion_total": sum(inv), "flujo_neto": neto,
                                                    "indicadores": I, "escenarios": res_esc, "margen_caida_beneficios": margen, "viable": viable},
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
    alertas = []
    if I["tir"] is not None and I["tir"] > 0.6: alertas.append(f"TIR de {pct(I['tir'])}")
    if I["bc"] and I["bc"] > 2.5: alertas.append(f"B/C de {bcs(I['bc'])}")
    if I["payback_desc"] is not None and I["payback_desc"] < 1.5: alertas.append(f"recuperación descontada de {pb(I['payback_desc'])}")
    if alertas:
        print("ALERTA: cifras muy optimistas (" + ", ".join(alertas) + "). Un comité las cuestionará: usa curva de adopción "
              "(beneficio parcial los primeros años), fuentes conservadoras por beneficio y costos de cambio y operación completos; "
              "si se mantienen, justifícalas en el texto con el escenario pesimista.")
    print(f"TMAR {pct(i)} · VPN {fmt(I['vpn'], mon)} · TIR {pct(I['tir'])} · B/C {bcs(I['bc'])} · "
          f"recuperación {pb(I['payback_desc'])} (descontada) · margen {margen * 100:.1f} % · {'VIABLE' if viable else 'NO VIABLE'}")
    print(f"→ {base.with_suffix('.md')} y {base.with_suffix('.json')}")
    # gráficos para el documento (graficos.py los dibuja): flujo, puente de valor, sensibilidad y escenarios
    if "--graficos" in sys.argv:
        gd = Path(sys.argv[sys.argv.index("--graficos") + 1]); gd.mkdir(parents=True, exist_ok=True)
        esc = 1e6 if max(abs(v) for v in neto) >= 1e6 else 1e3 if max(abs(v) for v in neto) >= 1e4 else 1
        u = f"{mon} {'millones' if esc == 1e6 else 'miles' if esc == 1e3 else ''}".strip()
        r = lambda v: round(v / esc, 1)
        acum2, a2 = [], 0.0
        for v in neto: a2 += v; acum2.append(r(a2))
        vp = lambda serie_: sum(v / (1 + i) ** t for t, v in enumerate(serie_))
        var = S.get("variables", {})
        pasos = [{"nombre": "Inversión", "valor": -r(sum(v / (1 + i) ** t for t, v in enumerate(inv)))}]
        def agrupar(items, signo, top, otros):   # los más grandes por nombre y el resto junto: el puente se lee
            corto = lambda t_: t_ if len(t_) <= 30 else t_[:30].rsplit(" ", 1)[0] + "…"
            vals = sorted(((corto(it["concepto"]), vp(serie(it, N, var))) for it in items), key=lambda x_: -abs(x_[1]))
            out_ = [{"nombre": n_, "valor": signo * r(v)} for n_, v in vals[:top]]
            if len(vals) > top:
                out_.append({"nombre": otros, "valor": signo * r(sum(v for _, v in vals[top:]))})
            return out_
        pasos += agrupar(S.get("beneficios", []), 1, 4, "Otros beneficios") + agrupar(S.get("costos", []), -1, 3, "Otros costos")
        def rango(clave, d):
            a_, b_ = indicadores(S, i, **{clave: 1 - d})["vpn"], indicadores(S, i, **{clave: 1 + d})["vpn"]
            return r(min(a_, b_)), r(max(a_, b_))
        tor = [{"nombre": n_, "bajo": lo, "alto": hi} for n_, (lo, hi) in [("Beneficios ±20 %", rango("f_ben", .2)), ("Inversión ±20 %", rango("f_inv", .2)), ("Costos de operación ±20 %", rango("f_cos", .2))]]
        t_lo, t_hi = indicadores(S, i + .05)["vpn"], indicadores(S, max(.01, i - .05))["vpn"]
        tor.append({"nombre": f"TMAR {pct(max(.01, i - .05), 0)} / {pct(i + .05, 0)}", "bajo": r(min(t_lo, t_hi)), "alto": r(max(t_lo, t_hi))})
        specs = [
            {"id": "fin-flujo", "tipo": "barras", "titulo": "Flujo neto anual y acumulado", "unidad": u, "categorias": [f"{per.capitalize()} {t}" for t in range(N + 1)],
             "series": [{"nombre": "Flujo neto", "valores": [r(v) for v in neto]}], "linea": {"nombre": "Acumulado", "valores": acum2}},
            {"id": "fin-puente", "tipo": "cascada", "titulo": "Puente de valor: de la inversión al VPN", "unidad": f"{u} (valor presente)", "pasos": pasos, "total": "VPN"},
            {"id": "fin-sensibilidad", "tipo": "tornado", "titulo": "Sensibilidad del VPN", "unidad": f"VPN en {u}", "base": r(I["vpn"]), "variables": tor},
            {"id": "fin-escenarios", "tipo": "barras", "titulo": "VPN por escenario", "unidad": u, "categorias": list(res_esc), "series": [{"nombre": "VPN", "valores": [r(x_["vpn"]) for x_ in res_esc.values()]}]},
        ]
        for sp in specs:
            (gd / f"{sp['id']}.json").write_text(json.dumps(sp, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"→ {len(specs)} gráficos en {gd} (dibújalos con graficos.py)")


if __name__ == "__main__":
    main()
