#!/usr/bin/env python3
"""Gráficos y matrices del business case como PNG (SVG propio → PNG con Chrome). Sin dependencias.

Uso: python3 -I graficos.py OUT/business-case/graficos OUT/business-case/img
     (cada archivo graficos/NN-<id>.json es un gráfico; también acepta un .json con una lista)

Tipos y campos (todos aceptan "unidad" y "nota"):
  barras        categorias, series:[{nombre, valores}], horizontal?, apiladas?, linea?:{nombre, valores}
  lineas        categorias, series:[{nombre, valores}], area?
  cascada       pasos:[{nombre, valor}], total:"VPN"        (puente: inversión, beneficios, costos → resultado)
  tornado       base, variables:[{nombre, bajo, alto}]      (sensibilidad del VPN)
  dona          partes:[{nombre, valor}], centro?
  gantt         fases:[{nombre, inicio, fin, grupo?}], hitos?:[{nombre, en}], unidad:"mes"
  matriz_riesgo riesgos:[{id, p (1-5), i (1-5)}]           (matriz de calor probabilidad × impacto)
  cuadrantes    x, y, cuadrantes:[sup-izq, sup-der, inf-izq, inf-der], puntos:[{nombre, x (0-1), y (0-1)}]
  foda          fortalezas, debilidades, oportunidades, amenazas (listas)
  raci          actividades, roles, matriz:[[R/A/C/I/""…]]
  radar         ejes, series:[{nombre, valores (0-5)}]
Deja img/grafico-NN-<id>.png e img/graficos.json ({archivo, titulo, tipo, horizontal}). "horizontal": true
marca los gráficos anchos: construir_documento.py los pone en una página apaisada.
"""
import html, json, math, re, shutil, subprocess, sys, tempfile
from pathlib import Path

C = ["#1F3A5F", "#2A9D8F", "#E9A23B", "#C0392B", "#6C5CE7", "#8A99A6", "#2E8B57", "#D35400"]
F = "font-family:Arial,Helvetica,sans-serif"
x = lambda t: html.escape(str(t))


DEC = [1]   # decimales del gráfico en curso (se fija según su valor más grande)


def fmt(v, dec=None):
    if v is None:
        return "—"
    return f"{v:,.{DEC[0] if dec is None else dec}f}"


def fijar_decimales(valores):
    m = max([abs(v) for v in valores if isinstance(v, (int, float))] or [1])
    DEC[0] = 0 if m >= 100 or all(float(v).is_integer() for v in valores if isinstance(v, (int, float))) else 1 if m >= 1 else 2


def dec_paso(ticks):
    paso = abs(ticks[1] - ticks[0]) if len(ticks) > 1 else 1
    return 0 if paso >= 1 else 1 if paso >= .1 else 2


def nice(lo, hi, n=5):
    if hi == lo:
        hi = lo + 1
    paso = 10 ** math.floor(math.log10((hi - lo) / n))
    for m in (1, 2, 2.5, 5, 10):
        if (hi - lo) / (paso * m) <= n:
            paso *= m; break
    a, b = math.floor(lo / paso) * paso, math.ceil(hi / paso) * paso
    t, out = a, []
    while t <= b + paso / 2:
        out.append(round(t, 10)); t += paso
    return out


def texto(xx, yy, t, size=13, anchor="middle", color="#1c2730", peso="normal", rot=None):
    r = f' transform="rotate({rot} {xx} {yy})"' if rot else ""
    return f'<text x="{xx:.1f}" y="{yy:.1f}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{peso}" style="{F}"{r}>{x(t)}</text>'


def envolver(t, n):
    pal, lineas, l = str(t).split(), [], ""
    for w in pal:
        if len(l) + len(w) + 1 > n and l:
            lineas.append(l); l = w
        else:
            l = (l + " " + w).strip()
    return lineas + ([l] if l else [])


def leyenda(series, W, y):
    items, xx = [], 0
    for k, s in enumerate(series):
        items.append((xx, s, C[k % len(C)])); xx += 26 + len(s) * 7.2 + 18
    x0 = (W - xx) / 2
    return "".join(f'<rect x="{x0 + a:.1f}" y="{y - 10}" width="14" height="14" rx="2" fill="{c}"/>' + texto(x0 + a + 20, y + 1.5, s, 12.5, "start") for a, s, c in items)


def ejes_y(ticks, y0, y1, X0, X1, unidad, vmin, vmax):
    Y = lambda v: y1 - (v - vmin) / (vmax - vmin) * (y1 - y0)
    out = []
    for t in ticks:
        out.append(f'<line x1="{X0}" x2="{X1}" y1="{Y(t):.1f}" y2="{Y(t):.1f}" stroke="{"#5c6b77" if t == 0 else "#e2e7ec"}" stroke-width="{1.2 if t == 0 else 1}"/>')
        out.append(texto(X0 - 8, Y(t) + 4, fmt(t, dec_paso(ticks)), 12, "end", "#4a5a66"))
    if unidad:
        out.append(texto(10, y0 - 18, unidad, 12, "start", "#4a5a66"))
    return out, Y


def g_barras(g):
    cats, series = g["categorias"], g["series"]; W, H = g.get("ancho", 900), g.get("alto", 480)
    hor, apil = g.get("horizontal"), g.get("apiladas")
    vals = [v for s in series for v in s["valores"]] + ([v for v in g["linea"]["valores"]] if g.get("linea") else [])
    if apil:
        pos = [sum(max(0, s["valores"][i]) for s in series) for i in range(len(cats))]; neg = [sum(min(0, s["valores"][i]) for s in series) for i in range(len(cats))]
        vals += pos + neg
    vmin, vmax = min(0, min(vals)), max(0, max(vals)); ticks = nice(vmin, vmax); vmin, vmax = ticks[0], ticks[-1]
    o = []; nombres = [s["nombre"] for s in series] + ([g["linea"]["nombre"]] if g.get("linea") else [])
    if hor:
        X0, X1, y0, y1 = 210, W - 40, 30, H - 70
        X = lambda v: X0 + (v - vmin) / (vmax - vmin) * (X1 - X0)
        for t in ticks:
            o.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y0}" y2="{y1}" stroke="{"#5c6b77" if t == 0 else "#e2e7ec"}"/>'); o.append(texto(X(t), y1 + 18, fmt(t, dec_paso(ticks)), 12, "middle", "#4a5a66"))
        bh = (y1 - y0) / len(cats)
        for i, c in enumerate(cats):
            yc = y0 + bh * i; o += [texto(X0 - 10, yc + bh / 2 + 4 - 7 * (len(envolver(c, 26)) - 1) + 14 * k, l, 12.5, "end") for k, l in enumerate(envolver(c, 26))]
            n = len(series); h = bh * .7 / (1 if apil else n); acc = 0
            for k, s in enumerate(series):
                v = s["valores"][i]; a, b = (acc, acc + v) if apil else (0, v)
                yy = yc + bh * .15 + (0 if apil else h * k)
                o.append(f'<rect x="{min(X(a), X(b)):.1f}" y="{yy:.1f}" width="{abs(X(b) - X(a)):.1f}" height="{h:.1f}" fill="{C[k % len(C)]}" rx="2"/>')
                if not apil or n == 1: o.append(texto(X(b) + (6 if v >= 0 else -6), yy + h / 2 + 4, fmt(v), 11.5, "start" if v >= 0 else "end", "#1c2730"))
                if apil: acc += v
        if g.get("unidad"): o.append(texto((X0 + X1) / 2, y1 + 38, g["unidad"], 12, "middle", "#4a5a66"))
    else:
        X0, X1, y0, y1 = 80, W - 30, 40, H - 95
        lineas, Y = ejes_y(ticks, y0, y1, X0, X1, g.get("unidad"), vmin, vmax); o += lineas
        bw = (X1 - X0) / len(cats); n = len(series)
        for i, c in enumerate(cats):
            xc = X0 + bw * i; o += [texto(xc + bw / 2, y1 + 18 + 14 * k, l, 12, "middle") for k, l in enumerate(envolver(c, max(8, int(bw / 7.5))))]
            w = bw * .66 / (1 if apil else n); accp = accn = 0
            for k, s in enumerate(series):
                v = s["valores"][i]
                if apil:
                    a = accn if v < 0 else accp; b = a + v
                    if v < 0: accn = b
                    else: accp = b
                else:
                    a, b = 0, v
                xx = xc + bw * .17 + (0 if apil else w * k)
                o.append(f'<rect x="{xx:.1f}" y="{min(Y(a), Y(b)):.1f}" width="{w:.1f}" height="{abs(Y(b) - Y(a)):.1f}" fill="{C[k % len(C)]}" rx="2"/>')
                if not apil and n <= 2: o.append(texto(xx + w / 2, (Y(b) - 6) if v >= 0 else (Y(b) + 15), fmt(v), 11, "middle"))
        if g.get("linea"):
            L = g["linea"]; pts = [(X0 + bw * (i + .5), Y(v)) for i, v in enumerate(L["valores"])]; c = C[len(series) % len(C)]
            o.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="2.6"/>')
            o += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4.5" fill="#fff" stroke="{c}" stroke-width="2.2"/>' for a, b in pts]
            a, b = pts[-1]; o.append(texto(a + 10, b + 4, fmt(L["valores"][-1]), 11.5, "start", c, "bold"))
    if len(nombres) > 1: o.append(leyenda(nombres, W, H - 18))
    return W, H, o


def g_lineas(g):
    cats, series = g["categorias"], g["series"]; W, H = g.get("ancho", 900), g.get("alto", 460)
    vals = [v for s in series for v in s["valores"] if v is not None]; ticks = nice(min(0, min(vals)), max(vals)); vmin, vmax = ticks[0], ticks[-1]
    X0, X1, y0, y1 = 80, W - 40, 40, H - 80
    o, Y = ejes_y(ticks, y0, y1, X0, X1, g.get("unidad"), vmin, vmax)
    Xc = lambda i: X0 + (X1 - X0) * (i / max(1, len(cats) - 1))
    o += [texto(Xc(i), y1 + 20, c, 12) for i, c in enumerate(cats)]
    for k, s in enumerate(series):
        pts = [(Xc(i), Y(v)) for i, v in enumerate(s["valores"]) if v is not None]; c = C[k % len(C)]
        if g.get("area"): o.append(f'<polygon points="{pts[0][0]:.1f},{Y(max(vmin, 0)):.1f} ' + " ".join(f"{a:.1f},{b:.1f}" for a, b in pts) + f' {pts[-1][0]:.1f},{Y(max(vmin, 0)):.1f}" fill="{c}" opacity=".13"/>')
        o.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{c}" stroke-width="2.6"/>')
        o += [f'<circle cx="{a:.1f}" cy="{b:.1f}" r="4" fill="{c}"/>' for a, b in pts]
        a, b = pts[-1]; o.append(texto(a + 8, b + 4, fmt(s["valores"][-1]), 11.5, "start", c, "bold"))
    if len(series) > 1: o.append(leyenda([s["nombre"] for s in series], W, H - 18))
    return W, H, o


def g_cascada(g):
    pasos = g["pasos"]; W, H = g.get("ancho", 900), g.get("alto", 480)
    acc, barras = 0, []
    for p_ in pasos:
        a, acc = acc, acc + p_["valor"]; barras.append((p_["nombre"], a, acc, p_["valor"]))
    barras.append((g.get("total", "Total"), 0, acc, acc))
    ticks = nice(min(0, *[min(a, b) for _, a, b, _ in barras]), max(0, *[max(a, b) for _, a, b, _ in barras])); vmin, vmax = ticks[0], ticks[-1]
    X0, X1, y0, y1 = 80, W - 30, 40, H - 80
    o, Y = ejes_y(ticks, y0, y1, X0, X1, g.get("unidad"), vmin, vmax); bw = (X1 - X0) / len(barras)
    for i, (n, a, b, v) in enumerate(barras):
        xx = X0 + bw * i + bw * .18; w = bw * .64; total = i == len(barras) - 1
        col = C[0] if total else (C[6] if v >= 0 else C[3])
        o.append(f'<rect x="{xx:.1f}" y="{min(Y(a), Y(b)):.1f}" width="{w:.1f}" height="{max(1, abs(Y(b) - Y(a))):.1f}" fill="{col}" rx="2"/>')
        o.append(texto(xx + w / 2, min(Y(a), Y(b)) - 6, ("+" if v > 0 and not total else "") + fmt(v), 11.5, "middle", "#1c2730", "bold"))
        if not total: o.append(f'<line x1="{xx + w:.1f}" x2="{xx + bw:.1f}" y1="{Y(b):.1f}" y2="{Y(b):.1f}" stroke="#8a99a6" stroke-dasharray="3 3"/>')
        o += [texto(xx + w / 2, y1 + 18 + 14 * k, l, 12) for k, l in enumerate(envolver(n, max(8, int(bw / 7.5))))]
    return W, H, o


def g_tornado(g):
    base, vs = g["base"], sorted(g["variables"], key=lambda v: -abs(v["alto"] - v["bajo"])); W, H = g.get("ancho", 900), 90 + 46 * len(vs)
    vals = [base] + [v["bajo"] for v in vs] + [v["alto"] for v in vs]; ticks = nice(min(vals + [0]), max(vals)); vmin, vmax = ticks[0], ticks[-1]
    X0, X1, y0 = 230, W - 50, 30; y1 = H - 50; X = lambda v: X0 + (v - vmin) / (vmax - vmin) * (X1 - X0); o = []
    for t in ticks:
        o.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y0}" y2="{y1}" stroke="{"#5c6b77" if t == 0 else "#e2e7ec"}"/>'); o.append(texto(X(t), y1 + 18, fmt(t, dec_paso(ticks)), 12, "middle", "#4a5a66"))
    for i, v in enumerate(vs):
        yy = y0 + 10 + 46 * i; o.append(texto(X0 - 10, yy + 18, v["nombre"], 12.5, "end"))
        for val, col in ((v["bajo"], C[3]), (v["alto"], C[1])):
            o.append(f'<rect x="{min(X(base), X(val)):.1f}" y="{yy:.1f}" width="{abs(X(val) - X(base)):.1f}" height="26" fill="{col}" rx="2"/>')
            o.append(texto(X(val) + (6 if val >= base else -6), yy + 18, fmt(val), 11.5, "start" if val >= base else "end"))
    o.append(f'<line x1="{X(base):.1f}" x2="{X(base):.1f}" y1="{y0 - 6}" y2="{y1}" stroke="#1F3A5F" stroke-width="2"/>'); o.append(texto(X(base), y0 - 10, f"Base {fmt(base)}", 12, "middle", "#1F3A5F", "bold"))
    if g.get("unidad"): o.append(texto((X0 + X1) / 2, H - 10, g["unidad"], 12, "middle", "#4a5a66"))
    return W, H, o


def g_dona(g):
    partes = g["partes"]; W, H = g.get("ancho", 820), g.get("alto", 420); cx, cy, R, r = 210, H / 2, 165, 95; tot = sum(p_["valor"] for p_ in partes); a0 = -math.pi / 2; o = []
    for k, p_ in enumerate(partes):
        a1 = a0 + 2 * math.pi * p_["valor"] / tot; large = 1 if a1 - a0 > math.pi else 0
        pt = lambda rr, a: (cx + rr * math.cos(a), cy + rr * math.sin(a)); (x1, y1), (x2, y2), (x3, y3), (x4, y4) = pt(R, a0), pt(R, a1), pt(r, a1), pt(r, a0)
        o.append(f'<path d="M{x1:.1f} {y1:.1f} A{R} {R} 0 {large} 1 {x2:.1f} {y2:.1f} L{x3:.1f} {y3:.1f} A{r} {r} 0 {large} 0 {x4:.1f} {y4:.1f}Z" fill="{C[k % len(C)]}" stroke="#fff" stroke-width="2"/>'); a0 = a1
    if g.get("centro"): o += [texto(cx, cy - 2 + 18 * k, l, 15 if k == 0 else 12, "middle", "#1c2730", "bold" if k == 0 else "normal") for k, l in enumerate(str(g["centro"]).split("\n"))]
    for k, p_ in enumerate(partes):
        yy = cy - 14 * len(partes) + 30 * k; o.append(f'<rect x="420" y="{yy - 11}" width="16" height="16" rx="3" fill="{C[k % len(C)]}"/>')
        o.append(texto(444, yy + 2, f'{p_["nombre"]}: {fmt(p_["valor"])} ({p_["valor"] / tot * 100:.0f} %)', 13, "start"))
    return W, H, o


def g_gantt(g):
    fases = g["fases"]; hitos = g.get("hitos", []); fin = max([f_["fin"] for f_ in fases] + [h["en"] for h in hitos]); ini = min(f_["inicio"] for f_ in fases)
    W, H = g.get("ancho", 1200), 80 + 34 * len(fases) + (40 if hitos else 0); X0, X1, y0 = 290, W - 30, 40
    X = lambda t: X0 + (t - ini) / (fin - ini) * (X1 - X0); o = []; paso = max(1, round((fin - ini) / 12))
    grupos = list(dict.fromkeys(f_.get("grupo", "") for f_ in fases))
    for t in range(int(ini), int(fin) + 1, paso):
        o.append(f'<line x1="{X(t):.1f}" x2="{X(t):.1f}" y1="{y0 - 6}" y2="{H - 30}" stroke="#e2e7ec"/>'); o.append(texto(X(t), y0 - 12, f'{g.get("unidad", "mes")} {t}', 11.5, "middle", "#4a5a66"))
    for i, f_ in enumerate(fases):
        yy = y0 + 8 + 34 * i; col = C[grupos.index(f_.get("grupo", "")) % len(C)]
        if i % 2 == 0: o.append(f'<rect x="10" y="{yy - 5}" width="{W - 20}" height="34" fill="#f5f7f9"/>')
        o.append(texto(X0 - 12, yy + 16, f_["nombre"], 12.5, "end")); o.append(f'<rect x="{X(f_["inicio"]):.1f}" y="{yy:.1f}" width="{max(4, X(f_["fin"]) - X(f_["inicio"])):.1f}" height="22" rx="4" fill="{col}"/>')
        o.append(texto(X(f_["fin"]) + 6, yy + 16, f'{f_["fin"] - f_["inicio"]:g} {g.get("unidad", "mes")}{"es" if g.get("unidad", "mes") == "mes" and f_["fin"] - f_["inicio"] != 1 else ""}', 11, "start", "#4a5a66"))
    for h in hitos:
        xx, yy = X(h["en"]), y0 + 8 + 34 * len(fases) + 14
        o.append(f'<path d="M{xx:.1f} {yy - 9:.1f} l9 9 -9 9 -9 -9z" fill="{C[3]}"/>'); o.append(texto(xx, yy + 26, h["nombre"], 11.5, "middle", C[3], "bold"))
    if len(grupos) > 1 and grupos[0]: o.append(leyenda(grupos, W, H - 8))
    return W, H, o


def g_matriz_riesgo(g):
    W, H, X0, Y0, cel = 760, 640, 150, 40, 104; o = []
    for p_ in range(1, 6):
        for i in range(1, 6):
            v = p_ * i; col = "#2E8B57" if v <= 4 else "#9BC53D" if v <= 8 else "#F2C14E" if v <= 12 else "#F28C28" if v <= 16 else "#C0392B"
            xx, yy = X0 + (i - 1) * cel, Y0 + (5 - p_) * cel
            o.append(f'<rect x="{xx}" y="{yy}" width="{cel}" height="{cel}" fill="{col}" fill-opacity=".85" stroke="#fff" stroke-width="3"/>')
            o.append(texto(xx + cel - 8, yy + 16, v, 11, "end", "#ffffff" if v > 12 else "#1c2730"))
            ids = [r["id"] for r in g["riesgos"] if r["p"] == p_ and r["i"] == i]
            for k, rid in enumerate(ids[:6]):
                cxx, cyy = xx + 26 + (k % 3) * 27, yy + 42 + (k // 3) * 30
                o.append(f'<circle cx="{cxx}" cy="{cyy}" r="13" fill="#fff" stroke="#1c2730" stroke-width="1.2"/>' + texto(cxx, cyy + 4, rid.replace("R", "").lstrip("0") or rid, 11, "middle", "#1c2730", "bold"))
    nivel = ["Muy baja", "Baja", "Media", "Alta", "Muy alta"]
    for k in range(5):
        o.append(texto(X0 + k * cel + cel / 2, Y0 + 5 * cel + 22, f"{k + 1} · {nivel[k]}", 12)); o.append(texto(X0 - 10, Y0 + (4 - k) * cel + cel / 2 + 4, f"{nivel[k]} · {k + 1}", 12, "end"))
    o.append(texto(X0 + 2.5 * cel, Y0 + 5 * cel + 50, g.get("eje_i", "Impacto"), 14, "middle", "#1c2730", "bold"))
    o.append(texto(26, Y0 + 2.5 * cel, g.get("eje_p", "Probabilidad"), 14, "middle", "#1c2730", "bold", -90))
    return W, H, o


def g_cuadrantes(g):
    W, H, X0, Y0, S = 860, 640, 110, 30, 520; o = []; cols = ["#EAF2FB", "#FDECEA", "#F3F5F7", "#FFF6E5"]
    for k, (t, (cx, cy)) in enumerate(zip(g["cuadrantes"], [(0, 0), (1, 0), (0, 1), (1, 1)])):
        o.append(f'<rect x="{X0 + cx * S / 2}" y="{Y0 + cy * S / 2}" width="{S / 2}" height="{S / 2}" fill="{cols[k]}" stroke="#9aa8b4"/>'); o.append(texto(X0 + cx * S / 2 + S / 4, Y0 + cy * S / 2 + 22, t, 13.5, "middle", "#41505c", "bold"))
    for k, p_ in enumerate(g["puntos"]):
        px, py = X0 + p_["x"] * S, Y0 + (1 - p_["y"]) * S; o.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="8" fill="{C[k % len(C)]}" stroke="#fff" stroke-width="2"/>')
        o.append(texto(px + 12, py + 4, p_["nombre"], 12, "start"))
    o.append(texto(X0 + S / 2, Y0 + S + 34, g.get("x", "Interés") + " →", 14, "middle", "#1c2730", "bold")); o.append(texto(X0 - 40, Y0 + S / 2, g.get("y", "Poder") + " →", 14, "middle", "#1c2730", "bold", -90))
    return W, H, o


def g_foda(g):
    """FODA de consultoría: 2 × 2 con la letra grande en un bloque de color y los puntos en blanco."""
    W, X0, Y0, gap, lado = 1100, 64, 50, 14, 118; cw = (W - X0 - 20 - gap) / 2; o = []
    cfg = [("fortalezas", "Fortalezas", "F", "#2E7D4F", 0, 0), ("debilidades", "Debilidades", "D", "#B23A2E", 1, 0),
           ("oportunidades", "Oportunidades", "O", "#1F5FA8", 0, 1), ("amenazas", "Amenazas", "A", "#C8641B", 1, 1)]
    anchot = int((cw - lado - 36) / 7.9)
    lineas = {k: [envolver(it, anchot) for it in g.get(k, [])[:7]] for k, *_ in cfg}
    alto = lambda ks: max(160, 26 + max(sum(19 * len(l) + 12 for l in lineas[k]) for k in ks) + 10)
    h0, h1 = alto(["fortalezas", "debilidades"]), alto(["oportunidades", "amenazas"]); H = Y0 + h0 + gap + h1 + 16
    for k, (t, xx) in enumerate([("POSITIVO · ayuda a lograr el objetivo", X0), ("NEGATIVO · lo dificulta", X0 + cw + gap)]):
        o.append(f'<rect x="{xx}" y="10" width="{cw}" height="28" rx="6" fill="#E9EDF1"/>' + texto(xx + cw / 2, 29, t, 12.5, "middle", "#41505c", "bold"))
    for t, yy, hh in [("ORIGEN INTERNO", Y0, h0), ("ORIGEN EXTERNO", Y0 + h0 + gap, h1)]:
        o.append(f'<rect x="14" y="{yy}" width="36" height="{hh}" rx="6" fill="#E9EDF1"/>' + texto(37, yy + hh / 2, t, 12.5, "middle", "#41505c", "bold", -90))
    for clave, tit, letra, col, cx, cy in cfg:
        xx, yy, hh = X0 + cx * (cw + gap), Y0 + cy * (h0 + gap), (h0 if cy == 0 else h1)
        o.append(f'<rect x="{xx}" y="{yy}" width="{cw}" height="{hh}" rx="8" fill="#fff" stroke="{col}" stroke-width="1.8"/>')
        o.append(f'<path d="M{xx + 8} {yy}h{lado - 8}v{hh}h-{lado - 8}a8 8 0 0 1-8-8v-{hh - 16}a8 8 0 0 1 8-8z" fill="{col}"/>')
        o.append(texto(xx + lado / 2, yy + hh / 2 + 6, letra, 62, "middle", "#fff", "bold")); o.append(texto(xx + lado / 2, yy + hh / 2 + 34, tit, 13, "middle", "#fff", "bold"))
        yl = yy + 32
        for n, ls in enumerate(lineas[clave], 1):
            o.append(f'<circle cx="{xx + lado + 20}" cy="{yl - 5}" r="9" fill="{col}"/>' + texto(xx + lado + 20, yl - 1, n, 11, "middle", "#fff", "bold"))
            o += [texto(xx + lado + 38, yl + 19 * k, l, 14.5, "start", "#1c2730") for k, l in enumerate(ls)]
            yl += 19 * len(ls) + 12
            if n < len(lineas[clave]): o.append(f'<line x1="{xx + lado + 14}" x2="{xx + cw - 16}" y1="{yl - 15}" y2="{yl - 15}" stroke="#e6ebef"/>')
    return W, H, o


def g_raci(g):
    acts, roles, M = g["actividades"], g["roles"], g["matriz"]; cw, rh, X0, Y0 = 108, 34, 330, 96; W, H = X0 + cw * len(roles) + 20, Y0 + rh * len(acts) + 60
    col = {"R": "#1F6FB5", "A": "#C0392B", "C": "#E9A23B", "I": "#8A99A6"}; o = []
    for j, r in enumerate(roles):
        o += [texto(X0 + cw * j + cw / 2, Y0 - 14 - 15 * (len(envolver(r, 13)) - 1 - k), l, 12, "middle", "#1c2730", "bold") for k, l in enumerate(envolver(r, 13))]
    for i, a in enumerate(acts):
        yy = Y0 + rh * i
        if i % 2 == 0: o.append(f'<rect x="10" y="{yy}" width="{W - 20}" height="{rh}" fill="#f5f7f9"/>')
        o.append(texto(X0 - 12, yy + rh / 2 + 4, a, 12.5, "end"))
        for j in range(len(roles)):
            v = (M[i][j] if i < len(M) and j < len(M[i]) else "").strip().upper()
            for k, letra in enumerate(v.replace("/", "").replace(",", "")[:2]):
                cx = X0 + cw * j + cw / 2 + (k - (len(v.replace('/', '').replace(',', '')[:2]) - 1) / 2) * 30
                o.append(f'<rect x="{cx - 13}" y="{yy + 5}" width="26" height="24" rx="5" fill="{col.get(letra, "#5c6b77")}"/>' + texto(cx, yy + 22, letra, 13, "middle", "#fff", "bold"))
    ley = [("R", "Responsable"), ("A", "Aprueba"), ("C", "Consultado"), ("I", "Informado")]; xl = 20
    for k_, t in ley:
        o.append(f'<rect x="{xl}" y="{H - 34}" width="22" height="20" rx="4" fill="{col[k_]}"/>' + texto(xl + 11, H - 19, k_, 12, "middle", "#fff", "bold") + texto(xl + 30, H - 19, t, 12.5, "start")); xl += 150
    return W, H, o


def g_radar(g):
    ejes, series = g["ejes"], g["series"]; W, H, cx, cy, R = 860, 600, 330, 300, 220; n = len(ejes); o = []
    ang = lambda k: -math.pi / 2 + 2 * math.pi * k / n
    for nivel in range(1, 6):
        pts = " ".join(f"{cx + R * nivel / 5 * math.cos(ang(k)):.1f},{cy + R * nivel / 5 * math.sin(ang(k)):.1f}" for k in range(n)); o.append(f'<polygon points="{pts}" fill="none" stroke="#dfe5ea"/>')
    for k, e in enumerate(ejes):
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{cx + R * math.cos(ang(k)):.1f}" y2="{cy + R * math.sin(ang(k)):.1f}" stroke="#dfe5ea"/>')
        lx, ly = cx + (R + 26) * math.cos(ang(k)), cy + (R + 26) * math.sin(ang(k)); o.append(texto(lx, ly + 4, e, 12.5, "middle" if abs(math.cos(ang(k))) < .3 else ("start" if math.cos(ang(k)) > 0 else "end")))
    for s_, s in enumerate(series):
        pts = " ".join(f"{cx + R * v / 5 * math.cos(ang(k)):.1f},{cy + R * v / 5 * math.sin(ang(k)):.1f}" for k, v in enumerate(s["valores"])); c = C[s_ % len(C)]
        o.append(f'<polygon points="{pts}" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-width="2.4"/>')
    for s_, s in enumerate(series):
        yy = 120 + 30 * s_; o.append(f'<rect x="640" y="{yy - 11}" width="16" height="16" rx="3" fill="{C[s_ % len(C)]}"/>' + texto(664, yy + 2, s["nombre"], 13, "start"))
    return W, H, o


TIPOS = {"barras": g_barras, "lineas": g_lineas, "cascada": g_cascada, "tornado": g_tornado, "dona": g_dona, "gantt": g_gantt,
         "matriz_riesgo": g_matriz_riesgo, "cuadrantes": g_cuadrantes, "foda": g_foda, "raci": g_raci, "radar": g_radar}


def chrome():
    return next((p for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
                             shutil.which("google-chrome") or "", shutil.which("chromium") or ""] if p and Path(p).exists()), None)


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    ent, sal = Path(sys.argv[1]), Path(sys.argv[2]); sal.mkdir(parents=True, exist_ok=True)
    specs = []
    for f in ([ent] if ent.is_file() else sorted(ent.glob("*.json"))):
        d = json.loads(f.read_text(encoding="utf-8")); specs += d if isinstance(d, list) else [{**d, "id": d.get("id") or f.stem}]
    ch = chrome()
    if not ch:
        sys.exit("Falta Chrome para convertir los gráficos a PNG")
    meta, errores = [], []
    for viejo in sal.glob("grafico-*.png"):
        viejo.unlink()
    for n, g in enumerate(specs, 1):
        if g.get("tipo") not in TIPOS:
            errores.append(f"{g.get('id')}: tipo desconocido «{g.get('tipo')}» ({', '.join(TIPOS)})"); continue
        try:
            def numeros(v):   # solo valores numéricos, nunca dígitos dentro de un nombre («Fase 1 · 220 tiendas»)
                if isinstance(v, bool): return []
                if isinstance(v, (int, float)): return [float(v)]
                if isinstance(v, list): return [n for e in v for n in numeros(e)]
                if isinstance(v, dict): return [n for k2, e in v.items() if k2 in ("valores", "valor", "bajo", "alto") for n in numeros(e)]
                return []
            nums = [n for k_ in ("series", "linea", "pasos", "partes", "variables") for n in numeros(g.get(k_, []))]
            fijar_decimales(nums + ([g["base"]] if "base" in g else []))
            W, H, o = TIPOS[g["tipo"]](g)
        except (KeyError, IndexError, ValueError, ZeroDivisionError, TypeError) as e:
            errores.append(f"{g.get('id')}: datos incompletos para «{g['tipo']}» ({e!r})"); continue
        svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="100%" height="100%" fill="#fff"/>{"".join(o)}</svg>'
        slug = re.sub(r"[^a-z0-9]+", "-", str(g.get("id", n)).lower()).strip("-")[:40]
        png = sal / f"grafico-{n:02d}-{slug}.png"
        with tempfile.TemporaryDirectory() as t:
            sv = Path(t) / "g.html"; sv.write_text(f'<!doctype html><html><head><style>html,body{{margin:0;background:#fff}}</style></head><body>{svg}</body></html>', encoding="utf-8")
            subprocess.run([ch, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={t}/p", "--force-device-scale-factor=2", f"--window-size={W},{H}", f"--screenshot={png}", sv.as_uri()],
                           capture_output=True, timeout=90)
        if not png.exists():
            errores.append(f"{g.get('id')}: Chrome no generó el PNG"); continue
        horizontal = g.get("horizontal", W / H >= 1.6 and W >= 1150)
        meta.append({"archivo": png.name, "titulo": g.get("titulo", ""), "tipo": g["tipo"], "horizontal": horizontal})
        print(f"✓ {png.name}  ({g['tipo']}{' · página horizontal' if horizontal else ''})")
    (sal / "graficos.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    for e in errores:
        print("ERROR:", e)
    sys.exit(1 if errores else 0)


if __name__ == "__main__":
    main()
