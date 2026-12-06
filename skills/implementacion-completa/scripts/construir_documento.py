#!/usr/bin/env python3
"""Convierte un Markdown (subconjunto) en un documento formal: .docx (Word, sin dependencias),
.html y, si hay Chrome, .pdf. Pensado para el business case: portada con logo centrado,
índice, títulos numerados, tablas y figuras con número (APA 7), encabezado y número de página.

Uso:
  python3 -I construir_documento.py ENTRADA.md SALIDA_SIN_EXTENSION --portada portada.json [--pdf]
         [--autor autor.json] [--requeridas "Resumen ejecutivo,Análisis financiero,..."]

portada.json: {"tipo": "Business case", "titulo": "...", "subtitulo": "...", "caso": "...", "fecha": "opcional"}
autor.json (por defecto ../assets/autor.json): universidad, facultad, carrera, nombre, carne, lugar, logo.

Markdown admitido:
  # / ## / ###      títulos numerados (1, 1.1, 1.1.1); agrega {-} al final para uno sin número
  [[INDICE]]       tabla de contenido (Word la actualiza al abrir)   [[SALTO]] salto de página
  párrafos con **negrita**, *cursiva*, `código` y [texto](https://…)
  - viñetas (anida con 2 espacios), 1. listas numeradas, > cita
  Tabla: título    (línea justo antes de una tabla | a | b |) → «Tabla N» con su título arriba
  ![título](ruta.png){ancho=14}   figura con «Figura N» arriba; ancho en cm (máx. 16)
  Nota: texto      (línea justo después de una tabla o figura) → nota en letra pequeña
"""
import argparse, datetime, html, json, re, shutil, struct, subprocess, sys, zipfile
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
MESES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
EMU_CM = 360000
PLACEHOLDER = re.compile(r"\b(TODO|TBD|XXX|lorem ipsum|\[completar[^\]]*\]|\[pendiente[^\]]*\])", re.I)


# ---------------------------------------------------------------- parser
def leer_bloques(md: str):
    lineas, B, i = md.replace("\r", "").split("\n"), [], 0
    while i < len(lineas):
        l = lineas[i]
        s = l.strip()
        if not s:
            i += 1; continue
        if s == "[[INDICE]]":
            B.append(("indice",)); i += 1; continue
        if s == "[[SALTO]]":
            B.append(("salto",)); i += 1; continue
        m = re.match(r"^(#{1,3})\s+(.*)$", s)
        if m:
            t = m.group(2).strip(); num = not t.endswith("{-}")
            B.append(("titulo", len(m.group(1)), t.replace("{-}", "").strip(), num)); i += 1; continue
        m = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)(\{([^}]*)\})?$", s)
        if m:
            op = m.group(4) or ""; an = re.search(r"ancho=([\d.]+)", op)
            ori = "horizontal" if "horizontal" in op else "vertical" if "vertical" in op else None
            B.append(("figura", m.group(1), m.group(2), float(an.group(1)) if an else None, ori)); i += 1; continue
        if s.lower().startswith("tabla:"):
            j = i + 1
            while j < len(lineas) and not lineas[j].strip(): j += 1
            if j < len(lineas) and lineas[j].strip().startswith("|"):
                tt = s.split(":", 1)[1].strip(); hz = "{horizontal}" in tt
                B.append(("titulo_tabla", tt.replace("{horizontal}", "").strip(), hz)); i = j; continue
        if s.lower().startswith("nota:") and B and B[-1][0] in ("tabla", "figura"):
            B.append(("nota", s.split(":", 1)[1].strip())); i += 1; continue
        if s.startswith("|"):
            filas = []
            while i < len(lineas) and lineas[i].strip().startswith("|"):
                filas.append(lineas[i].strip()); i += 1
            celdas = [[c.strip() for c in f.strip("|").split("|")] for f in filas]
            alin = []
            if len(celdas) > 1 and all(re.match(r"^:?-{2,}:?$", c) for c in celdas[1] if c):
                alin = ["der" if c.endswith(":") and not c.startswith(":") else "centro" if c.startswith(":") and c.endswith(":") else "izq" for c in celdas[1]]
                celdas = [celdas[0]] + celdas[2:]
            B.append(("tabla", celdas, alin)); continue
        if re.match(r"^\s*([-*])\s+", l) or re.match(r"^\s*\d+[.)]\s+", l):
            items, orden = [], bool(re.match(r"^\s*\d+[.)]\s+", l))
            es_item = lambda t: re.match(r"^\s*\d+[.)]\s+", t) if orden else re.match(r"^\s*([-*])\s+", t)
            otro = lambda t: re.match(r"^\s*([-*])\s+", t) if orden else re.match(r"^\s*\d+[.)]\s+", t)
            while i < len(lineas) and (es_item(lineas[i]) or (otro(lineas[i]) and lineas[i].startswith("  "))):
                li = lineas[i]; nivel = min(2, (len(li) - len(li.lstrip())) // 2)
                items.append((nivel, re.sub(r"^\s*([-*]|\d+[.)])\s+", "", li))); i += 1
            B.append(("lista", orden, items)); continue
        if s.startswith(">"):
            txt = []
            while i < len(lineas) and lineas[i].strip().startswith(">"):
                txt.append(lineas[i].strip()[1:].strip()); i += 1
            B.append(("cita", " ".join(txt))); continue
        txt = []
        while i < len(lineas) and lineas[i].strip() and not re.match(r"^(#{1,3}\s|\||!\[|>|\[\[|\s*[-*]\s|\s*\d+[.)]\s)", lineas[i].strip()):
            txt.append(lineas[i].strip()); i += 1
        if not txt:   # línea que no encaja en nada: párrafo suelto
            txt = [s]; i += 1
        B.append(("parrafo", " ".join(txt)))
    return B


def marcar_apaisadas(bloques, base_dir: Path):
    """Pone en página horizontal las figuras anchas (≥ 1,6:1 y ≥ 2 300 px, salvo {vertical}), las marcadas
    con {horizontal} y las tablas con «Tabla: … {horizontal}»; su título y su nota van con ellas."""
    out, i = [], 0
    while i < len(bloques):
        b = bloques[i]; grupo = None
        if b[0] == "titulo_tabla" and b[3] and i + 1 < len(bloques) and bloques[i + 1][0] == "tabla":
            grupo = [b, bloques[i + 1]]
        elif b[0] == "figura":
            ori = b[5]
            if ori is None:
                r = (base_dir / b[3]) if not Path(b[3]).is_absolute() else Path(b[3])
                try:
                    w, h, _ = medidas_imagen(r); ori = "horizontal" if w / h >= 1.6 and w >= 2300 else None
                except (OSError, ValueError):
                    ori = None
            if ori == "horizontal":
                grupo = [b]
        if grupo:
            previos = []   # un título que quedaría solo antes de la página apaisada viaja con ella
            while out and out[-1][0] == "titulo":
                previos.insert(0, out.pop())
            grupo = previos + grupo; i -= len(previos)
            j = i + len(grupo)
            if j < len(bloques) and bloques[j][0] == "nota":
                grupo.append(bloques[j])
            out += [("apaisada_ini",), *grupo, ("apaisada_fin",)]; i += len(grupo)
        else:
            out.append(b); i += 1
    return out


def limpiar_saltos(bloques):
    """Quita los saltos que dejarían una página en blanco: antes de un título de nivel 1 (ya empieza
    página), antes de una página horizontal (ya es sección nueva), repetidos, al inicio o tras el índice."""
    out = []
    for k, b in enumerate(bloques):
        if b[0] == "salto":
            sig = next((x for x in bloques[k + 1:]), None)
            if (not out or out[-1][0] in ("salto", "indice", "apaisada_fin") or sig is None
                    or (sig[0] == "titulo" and sig[1] == 1) or sig[0] == "apaisada_ini"):
                continue
        out.append(b)
    return out


def numerar(B):
    """Agrega números a títulos, tablas y figuras."""
    c, nt, nf, out = [0, 0, 0], 0, 0, []
    for b in B:
        if b[0] == "titulo":
            _, n, t, num = b
            if num:
                c[n - 1] += 1
                for k in range(n, 3): c[k] = 0
                etq = ".".join(str(x) for x in c[:n])
                out.append(("titulo", n, t, f"{etq}." if n == 1 else etq))
            else:
                out.append(("titulo", n, t, ""))
        elif b[0] == "titulo_tabla":
            nt += 1; out.append(("titulo_tabla", f"Tabla {nt}", b[1], b[2]))
        elif b[0] == "figura":
            nf += 1; out.append(("figura", f"Figura {nf}", b[1], b[2], b[3], b[4]))
        else:
            out.append(b)
    return out


INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*\s][^*]*\*|`[^`]+`|\[[^\]]+\]\(https?://[^)\s]+\))")


def trozos(texto):
    """[(texto, {'b','i','c','url'})]"""
    out = []
    for p in INLINE.split(texto):
        if not p:
            continue
        if p.startswith("**") and p.endswith("**"):
            out.append((p[2:-2], {"b": 1}))
        elif p.startswith("`") and p.endswith("`"):
            out.append((p[1:-1], {"c": 1}))
        elif p.startswith("[") and "](" in p:
            t, u = re.match(r"\[([^\]]+)\]\(([^)]+)\)", p).groups(); out.append((t, {"url": u}))
        elif p.startswith("*") and p.endswith("*") and len(p) > 2:
            out.append((p[1:-1], {"i": 1}))
        else:
            out.append((p, {}))
    return out


def medidas_imagen(ruta: Path):
    d = ruta.read_bytes()
    if d[:8] == b"\x89PNG\r\n\x1a\n":
        w, h = struct.unpack(">II", d[16:24]); return w, h, "png"
    if d[:2] == b"\xff\xd8":
        i = 2
        while i < len(d):
            if d[i] != 0xFF: i += 1; continue
            m = d[i + 1]
            if m in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", d[i + 5:i + 9]); return w, h, "jpeg"
            i += 2 + struct.unpack(">H", d[i + 2:i + 4])[0]
    raise ValueError(f"imagen no soportada (usa PNG o JPEG): {ruta}")


ANCHO_TEXTO = 9360   # twips: carta con márgenes de 2,54 cm


def anchos_twips(filas, total=ANCHO_TEXTO):
    """Ancho de cada columna en twips: suma exactamente `total`, cada columna cabe su palabra más larga
    (las rutas sí se cortan) y el resto se reparte según cuánto texto lleva cada columna."""
    ncol = max(len(f) for f in filas)
    deseado, minimo = [], []
    for c in range(ncol):
        textos = [re.sub(r"[`*]|\[([^\]]+)\]\([^)]+\)", r"\1", f[c]) if c < len(f) else "" for f in filas]
        largos = sorted(len(t) for t in textos[1:]) or [0]
        p90 = largos[max(0, int(len(largos) * .9) - 1)]
        palabras = [w for t in textos for w in t.split() if not re.search(r"[/_.=]", w)]
        palabra = min(18, max((len(w) for w in palabras), default=2))
        minimo.append(max(470, palabra * 118 + 200))                     # ~10 pt: 118 twips por carácter + márgenes
        deseado.append(max(5.0, min(42.0, max(len(textos[0]) * .8, p90 * .75, palabra * 1.15 + 1))))
    if sum(minimo) >= total:                                             # demasiadas columnas: mínimos a escala
        tw = [int(m * total / sum(minimo)) for m in minimo]
    else:
        tw = [int(d * total / sum(deseado)) for d in deseado]
        for _ in range(ncol):                                            # sube las que no llegan a su mínimo y quita a las demás
            falta = sum(max(0, m - w) for m, w in zip(minimo, tw))
            if falta <= 0:
                break
            holgura = [max(0, w - m) for m, w in zip(minimo, tw)]
            if sum(holgura) <= 0:
                break
            tw = [m if w < m else int(w - falta * h / sum(holgura)) for m, w, h in zip(minimo, tw, holgura)]
    tw[tw.index(max(tw))] += total - sum(tw)                             # redondeo en la columna más ancha
    return tw


def anchos_columnas(filas):
    return [w / ANCHO_TEXTO for w in anchos_twips(filas)]


def cortable(t):
    """Permite cortar rutas, identificadores y URLs largas dentro de una celda (espacio de ancho cero)."""
    partes = re.split(r"(\]\(https?://[^)\s]+\))", t)   # las URL de los enlaces no se tocan
    return "".join(x if i % 2 else re.sub(r"([/_.,=:])(?=\S)", "\\1\u200b", x) for i, x in enumerate(partes))


# ---------------------------------------------------------------- DOCX
def x(t):
    return html.escape(str(t), quote=False)


class Docx:
    def __init__(self):
        self.medios, self.links, self.nums = [], [], []   # nums: listas numeradas que reinician
        self.rid = 10

    def nuevo_rid(self):
        self.rid += 1; return f"rId{self.rid}"

    def runs(self, texto, base=None):
        base = base or {}
        out = []
        for t, f in trozos(texto):
            f = {**base, **f}
            pr = ""
            if f.get("b"): pr += "<w:b/>"
            if f.get("i"): pr += "<w:i/>"
            if f.get("c"): pr += '<w:rFonts w:ascii="Consolas" w:hAnsi="Consolas"/><w:sz w:val="20"/>'
            if f.get("sz"): pr += f'<w:sz w:val="{f["sz"]}"/>'
            if f.get("color"): pr += f'<w:color w:val="{f["color"]}"/>'
            if f.get("url"):
                rid = self.nuevo_rid(); self.links.append((rid, f["url"]))
                out.append(f'<w:hyperlink r:id="{rid}"><w:r><w:rPr><w:rStyle w:val="Hipervinculo"/>{pr}</w:rPr><w:t xml:space="preserve">{x(t)}</w:t></w:r></w:hyperlink>')
            else:
                out.append(f'<w:r><w:rPr>{pr}</w:rPr><w:t xml:space="preserve">{x(t)}</w:t></w:r>')
        return "".join(out)

    def p(self, contenido, estilo=None, alin=None, extra="", runs_listos=False, base=None):
        ppr = ""
        if estilo: ppr += f'<w:pStyle w:val="{estilo}"/>'
        ppr += extra
        if alin: ppr += f'<w:jc w:val="{alin}"/>'
        cuerpo = contenido if runs_listos else self.runs(contenido, base)
        return f"<w:p><w:pPr>{ppr}</w:pPr>{cuerpo}</w:p>"

    def imagen(self, ruta: Path, ancho_cm):
        w, h, tipo = medidas_imagen(ruta)
        nombre = f"img{len(self.medios) + 1}.{ 'png' if tipo == 'png' else 'jpeg'}"
        rid = self.nuevo_rid(); self.medios.append((rid, nombre, ruta.read_bytes(), tipo))
        cx = int(ancho_cm * EMU_CM); cy = int(cx * h / w)
        n = len(self.medios)
        return (f'<w:r><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
                f'<wp:docPr id="{n}" name="Imagen {n}"/><a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">'
                f'<a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture"><pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">'
                f'<pic:nvPicPr><pic:cNvPr id="{n}" name="{nombre}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
                f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>')


def docx(bloques, portada, autor, base_dir: Path, salida: Path, avisos):
    D = Docx(); cuerpo = []
    logo = SK / "assets" / autor.get("logo", "logo-unis.png")
    # ---- portada (sección 1, sin encabezado ni número)
    sp = lambda n: f'<w:spacing w:before="{n}" w:after="0"/>'
    if logo.exists():
        cuerpo.append(D.p(D.imagen(logo, 4.2), alin="center", runs_listos=True, extra=sp(0)))
    for t, tam, b, antes in [(autor.get("universidad", ""), 30, 1, 240), (autor.get("facultad", ""), 26, 0, 60),
                             (autor.get("carrera", ""), 26, 0, 60)]:
        if t: cuerpo.append(D.p(t, alin="center", extra=sp(antes), base={"sz": tam, "b": b}))
    # sin rótulo de tipo («BUSINESS CASE»): el título de la solución encabeza la portada
    cuerpo.append(D.p(portada.get("titulo", ""), alin="center", extra=sp(1700), base={"sz": 40, "b": 1}))
    if portada.get("subtitulo"): cuerpo.append(D.p(portada["subtitulo"], alin="center", extra=sp(120), base={"sz": 26, "i": 1}))
    if portada.get("caso"): cuerpo.append(D.p(f'Caso: {portada["caso"]}', alin="center", extra=sp(120), base={"sz": 22, "color": "555555"}))
    cuerpo.append(D.p(autor.get("nombre", ""), alin="center", extra=sp(1600), base={"sz": 26, "b": 1}))
    cuerpo.append(D.p(f'Carné {autor.get("carne", "")}', alin="center", extra=sp(60), base={"sz": 24}))
    cuerpo.append(D.p(f'{autor.get("lugar", "Guatemala")}, {portada["fecha"]}', alin="center", extra=sp(600), base={"sz": 24}))
    cuerpo.append('<w:p><w:pPr><w:sectPr><w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/><w:vAlign w:val="top"/></w:sectPr></w:pPr></w:p>')

    titulos = [b for b in bloques if b[0] == "titulo"]
    n_titulo = 0
    primera = [True]; ancho_txt = [ANCHO_TEXTO]; recien_seccion = [False]
    def cierre(apaisada):   # cierra la sección en curso (vertical o apaisada) con encabezado y pie
        pg = '<w:pgSz w:w="15840" w:h="12240" w:orient="landscape"/>' if apaisada else '<w:pgSz w:w="12240" w:h="15840"/>'
        num = '<w:pgNumType w:start="1"/>' if primera[0] and not apaisada else ""
        if not apaisada: primera[0] = False
        return ('<w:p><w:pPr><w:sectPr><w:headerReference w:type="default" r:id="rIdH"/><w:footerReference w:type="default" r:id="rIdF"/>'
                f'{pg}<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/>{num}</w:sectPr></w:pPr></w:p>')
    for b in bloques:
        if b[0] == "apaisada_ini":
            cuerpo.append(cierre(False)); ancho_txt[0] = 12960; recien_seccion[0] = True; continue
        if b[0] == "apaisada_fin":
            cuerpo.append(cierre(True)); ancho_txt[0] = ANCHO_TEXTO; recien_seccion[0] = True; continue
        recien_seccion_antes = recien_seccion[0]; recien_seccion[0] = False
        t = b[0]
        if t == "indice":
            cuerpo.append(D.p("Índice", estilo="TituloIndice"))
            ini = '<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-3" \\h \\z \\u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            filas = [f'{(n + " ") if n else ""}{tt}' for _, lv, tt, n in titulos if lv <= 3]
            for k, (fila, tb) in enumerate(zip(filas, titulos)):
                pre = ini if k == 0 else ""
                fin = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if k == len(filas) - 1 else ""
                # cada entrada es un hipervínculo a su título (marcador _TocN) con relleno de puntos y número de página
                pag = (f'<w:r><w:tab/></w:r><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> PAGEREF _Toc{k} \\h </w:instrText></w:r>'
                       f'<w:r><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:t></w:t></w:r><w:r><w:fldChar w:fldCharType="end"/></w:r>')
                enlace = f'<w:hyperlink w:anchor="_Toc{k}" w:history="1">{D.runs(re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", fila))}{pag}</w:hyperlink>'
                cuerpo.append(D.p(pre + enlace + fin, estilo=f"TOC{tb[1]}", runs_listos=True))
            # el primer título de nivel 1 ya empieza en página nueva (pageBreakBefore)
        elif t == "salto":
            cuerpo.append('<w:p><w:r><w:br w:type="page"/></w:r></w:p>')
        elif t == "titulo":
            _, n, tt, num = b
            texto = f"{num} {tt}" if num else tt
            k = n_titulo; n_titulo += 1   # marcador que usa el índice
            sin_salto = '<w:pageBreakBefore w:val="0"/>' if n == 1 and recien_seccion_antes else ""
            cuerpo.append(D.p(f'<w:bookmarkStart w:id="{k}" w:name="_Toc{k}"/>{D.runs(texto)}<w:bookmarkEnd w:id="{k}"/>', estilo=f"Heading{n}", runs_listos=True, extra=sin_salto))
        elif t == "parrafo":
            cuerpo.append(D.p(b[1], estilo="Normal"))
        elif t == "cita":
            cuerpo.append(D.p(b[1], estilo="Cita"))
        elif t == "lista":
            _, orden, items = b
            if orden:
                D.nums.append(len(D.nums) + 3); numid = D.nums[-1]
            for nivel, txt in items:
                nid = numid if orden else 1
                cuerpo.append(D.p(txt, estilo="Lista", extra=f'<w:numPr><w:ilvl w:val="{nivel}"/><w:numId w:val="{nid}"/></w:numPr>'))
        elif t == "titulo_tabla":
            cuerpo.append(D.p(f"**{b[1]}**", estilo="Leyenda"))
            cuerpo.append(D.p(f"*{b[2]}*", estilo="LeyendaTitulo"))
        elif t == "tabla":
            _, filas, alin = b
            ncol = max(len(f) for f in filas)
            tw = anchos_twips(filas, ancho_txt[0])
            filas_xml = []
            corta = len(filas) <= 15   # una tabla corta nunca se parte: si no cabe, pasa entera a la página siguiente
            for ri, f in enumerate(filas):
                f = f + [""] * (ncol - len(f)); celdas = []
                junta = ri == 0 or corta
                for ci, c in enumerate(f):
                    a = {"der": "right", "centro": "center"}.get(alin[ci] if ci < len(alin) else "izq", "left")
                    sh = '<w:shd w:val="clear" w:color="auto" w:fill="E7E9EC"/>' if ri == 0 else ""
                    base = {"sz": 20, "b": 1} if ri == 0 else {"sz": 20}
                    # la fila de encabezado se queda con la primera fila de datos (nunca sola al pie de una página)
                    celdas.append(f'<w:tc><w:tcPr><w:tcW w:w="{tw[ci]}" w:type="dxa"/>{sh}</w:tcPr>{D.p(cortable(c), estilo="Celda", alin=a, base=base, extra="<w:keepNext/>" if junta else "")}</w:tc>')
                trpr = '<w:trPr><w:cantSplit/></w:trPr>'   # el encabezado no se repite al cambiar de página: parecerían dos tablas
                filas_xml.append(f"<w:tr>{trpr}{''.join(celdas)}</w:tr>")
            grid = "".join(f'<w:gridCol w:w="{w}"/>' for w in tw)
            cuerpo.append(f'<w:tbl><w:tblPr><w:tblStyle w:val="TablaFormal"/><w:tblW w:w="{ancho_txt[0]}" w:type="dxa"/><w:tblLayout w:type="fixed"/><w:tblLook w:val="04A0" w:firstRow="1" w:noVBand="1"/></w:tblPr><w:tblGrid>{grid}</w:tblGrid>{"".join(filas_xml)}</w:tbl>')
            cuerpo.append(D.p("", estilo="Celda"))
        elif t == "figura":
            _, etq, tit, ruta, ancho, _ori = b
            r = (base_dir / ruta) if not Path(ruta).is_absolute() else Path(ruta)
            maxcm = 22.8 if ancho_txt[0] > ANCHO_TEXTO else 16
            cuerpo.append(D.p(f"**{etq}**", estilo="Leyenda"))
            cuerpo.append(D.p(f"*{tit}*", estilo="LeyendaTitulo"))
            if r.exists():
                try:
                    w, h, _ = medidas_imagen(r)
                    minimo = 15 if w / h >= 1.3 else 12.5   # legible: un gráfico ancho nunca se achica bajo 15 cm
                    ancho_cm = min(maxcm, max(minimo, ancho or maxcm), w / 96 * 2.54 * 1.6)
                    cuerpo.append(D.p(D.imagen(r, ancho_cm), alin="center", runs_listos=True, extra='<w:keepLines/>'))
                except ValueError as e:
                    avisos.append(str(e))
            else:
                avisos.append(f"no existe la imagen {r}")
                cuerpo.append(D.p(f"[Falta la imagen {ruta}]", alin="center"))
        elif t == "nota":
            cuerpo.append(D.p(f"*Nota.* {b[1]}", estilo="Nota"))

    titulo_corto = portada.get("titulo_corto") or portada.get("titulo", "")[:70]
    sect = ('<w:sectPr><w:headerReference w:type="default" r:id="rIdH"/><w:footerReference w:type="default" r:id="rIdF"/>'
            '<w:pgSz w:w="12240" w:h="15840"/><w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" w:header="708" w:footer="708" w:gutter="0"/>'
            '</w:sectPr>')
    if primera[0]:
        sect = sect.replace("</w:sectPr>", '<w:pgNumType w:start="1"/></w:sectPr>')
    NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
          'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
          'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
    documento = f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:document {NS}><w:body>{"".join(cuerpo)}{sect}</w:body></w:document>'
    encabezado = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:hdr {NS}><w:p><w:pPr><w:jc w:val="right"/></w:pPr>'
                  f'<w:r><w:rPr><w:sz w:val="18"/><w:color w:val="777777"/></w:rPr><w:t xml:space="preserve">{x(titulo_corto)}</w:t></w:r></w:p></w:hdr>')
    pie = (f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:ftr {NS}><w:p><w:pPr><w:jc w:val="center"/></w:pPr>'
           '<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>'
           '<w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r><w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:t>1</w:t></w:r><w:r><w:rPr><w:sz w:val="20"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r></w:p></w:ftr>')
    F = "Times New Roman"
    estilos = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:docDefaults><w:rPrDefault><w:rPr><w:rFonts w:ascii="{F}" w:hAnsi="{F}" w:eastAsia="{F}" w:cs="{F}"/><w:sz w:val="24"/><w:szCs w:val="24"/><w:lang w:val="es-GT"/></w:rPr></w:rPrDefault>
<w:pPrDefault><w:pPr><w:spacing w:after="120" w:line="360" w:lineRule="auto"/></w:pPr></w:pPrDefault></w:docDefaults>
<w:style w:type="paragraph" w:default="1" w:styleId="Normal"><w:name w:val="Normal"/><w:pPr><w:jc w:val="both"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading1"><w:name w:val="heading 1"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:keepLines/><w:pageBreakBefore/><w:spacing w:before="0" w:after="240"/><w:jc w:val="left"/><w:outlineLvl w:val="0"/></w:pPr><w:rPr><w:b/><w:sz w:val="32"/><w:color w:val="1F3A5F"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading2"><w:name w:val="heading 2"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="280" w:after="120"/><w:jc w:val="left"/><w:outlineLvl w:val="1"/></w:pPr><w:rPr><w:b/><w:sz w:val="28"/><w:color w:val="1F3A5F"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Heading3"><w:name w:val="heading 3"/><w:basedOn w:val="Normal"/><w:next w:val="Normal"/><w:pPr><w:keepNext/><w:keepLines/><w:spacing w:before="200" w:after="80"/><w:jc w:val="left"/><w:outlineLvl w:val="2"/></w:pPr><w:rPr><w:b/><w:i/><w:sz w:val="24"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="TituloIndice"><w:name w:val="TOC Heading"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="240"/><w:jc w:val="left"/></w:pPr><w:rPr><w:b/><w:sz w:val="32"/><w:color w:val="1F3A5F"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="TOC1"><w:name w:val="toc 1"/><w:basedOn w:val="Normal"/><w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs><w:spacing w:before="80" w:after="0" w:line="276" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr><w:rPr><w:b/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="TOC2"><w:name w:val="toc 2"/><w:basedOn w:val="Normal"/><w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs><w:spacing w:after="0" w:line="276" w:lineRule="auto"/><w:ind w:left="360"/><w:jc w:val="left"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="TOC3"><w:name w:val="toc 3"/><w:basedOn w:val="Normal"/><w:pPr><w:tabs><w:tab w:val="right" w:leader="dot" w:pos="9350"/></w:tabs><w:spacing w:after="0" w:line="276" w:lineRule="auto"/><w:ind w:left="720"/><w:jc w:val="left"/></w:pPr><w:rPr><w:sz w:val="22"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Lista"><w:name w:val="List Paragraph"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="60"/><w:ind w:left="720"/><w:jc w:val="left"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Cita"><w:name w:val="Quote"/><w:basedOn w:val="Normal"/><w:pPr><w:ind w:left="720" w:right="720"/><w:pBdr><w:left w:val="single" w:sz="12" w:space="8" w:color="1F3A5F"/></w:pBdr></w:pPr><w:rPr><w:i/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Leyenda"><w:name w:val="caption"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:before="200" w:after="0"/><w:jc w:val="left"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="LeyendaTitulo"><w:name w:val="Caption Title"/><w:basedOn w:val="Normal"/><w:pPr><w:keepNext/><w:spacing w:after="80"/><w:jc w:val="left"/></w:pPr></w:style>
<w:style w:type="paragraph" w:styleId="Celda"><w:name w:val="Table Text"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:before="20" w:after="20" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr><w:rPr><w:sz w:val="20"/></w:rPr></w:style>
<w:style w:type="paragraph" w:styleId="Nota"><w:name w:val="Note"/><w:basedOn w:val="Normal"/><w:pPr><w:spacing w:after="200" w:line="240" w:lineRule="auto"/><w:jc w:val="left"/></w:pPr><w:rPr><w:sz w:val="20"/></w:rPr></w:style>
<w:style w:type="character" w:styleId="Hipervinculo"><w:name w:val="Hyperlink"/><w:rPr><w:color w:val="1F5FA8"/><w:u w:val="single"/></w:rPr></w:style>
<w:style w:type="table" w:styleId="TablaFormal"><w:name w:val="Tabla formal"/><w:tblPr><w:tblBorders><w:top w:val="single" w:sz="8" w:color="1F3A5F"/><w:bottom w:val="single" w:sz="8" w:color="1F3A5F"/><w:insideH w:val="single" w:sz="4" w:color="C9CED6"/></w:tblBorders><w:tblCellMar><w:top w:w="40" w:type="dxa"/><w:left w:w="100" w:type="dxa"/><w:bottom w:w="40" w:type="dxa"/><w:right w:w="100" w:type="dxa"/></w:tblCellMar></w:tblPr></w:style>
</w:styles>'''
    lvl = lambda i, fmt, txt, ind: (f'<w:lvl w:ilvl="{i}"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/><w:lvlText w:val="{txt}"/><w:lvlJc w:val="left"/>'
                                    f'<w:pPr><w:ind w:left="{ind}" w:hanging="360"/></w:pPr></w:lvl>')
    numeracion = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:numbering xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                  f'<w:abstractNum w:abstractNumId="0">{lvl(0, "bullet", "•", 720)}{lvl(1, "bullet", "◦", 1080)}{lvl(2, "bullet", "▪", 1440)}</w:abstractNum>'
                  f'<w:abstractNum w:abstractNumId="1">{lvl(0, "decimal", "%1.", 720)}{lvl(1, "lowerLetter", "%2)", 1080)}{lvl(2, "lowerRoman", "%3.", 1440)}</w:abstractNum>'
                  '<w:num w:numId="1"><w:abstractNumId w:val="0"/></w:num>'
                  + "".join(f'<w:num w:numId="{n}"><w:abstractNumId w:val="1"/><w:lvlOverride w:ilvl="0"><w:startOverride w:val="1"/></w:lvlOverride></w:num>' for n in D.nums)
                  + '</w:numbering>')
    rels = ['<Relationship Id="rIdS" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>',
            '<Relationship Id="rIdN" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/numbering" Target="numbering.xml"/>',
            '<Relationship Id="rIdT" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>',
            '<Relationship Id="rIdH" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/header" Target="header1.xml"/>',
            '<Relationship Id="rIdF" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>']
    rels += [f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/{n}"/>' for rid, n, _, _ in D.medios]
    rels += [f'<Relationship Id="{rid}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="{html.escape(u)}" TargetMode="External"/>' for rid, u in D.links]
    ahora = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    with zipfile.ZipFile(salida, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
                   '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/>'
                   '<Default Extension="png" ContentType="image/png"/><Default Extension="jpeg" ContentType="image/jpeg"/>'
                   '<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>'
                   '<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>'
                   '<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>'
                   '<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>'
                   '<Override PartName="/word/header1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>'
                   '<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>'
                   '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/></Types>')
        z.writestr("_rels/.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
                   '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>'
                   '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/></Relationships>')
        z.writestr("docProps/core.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                   'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                   f'<dc:title>{x(portada.get("titulo", ""))}</dc:title><dc:creator>{x(autor.get("nombre", ""))}</dc:creator><dc:language>es-GT</dc:language>'
                   f'<dcterms:created xsi:type="dcterms:W3CDTF">{ahora}</dcterms:created></cp:coreProperties>')
        z.writestr("word/_rels/document.xml.rels", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(rels) + "</Relationships>")
        z.writestr("word/document.xml", documento)
        z.writestr("word/styles.xml", estilos)
        z.writestr("word/numbering.xml", numeracion)
        z.writestr("word/settings.xml", '<?xml version="1.0" encoding="UTF-8" standalone="yes"?><w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">'
                   '<w:updateFields w:val="true"/><w:defaultTabStop w:val="708"/><w:themeFontLang w:val="es-GT"/></w:settings>')
        z.writestr("word/header1.xml", encabezado)
        z.writestr("word/footer1.xml", pie)
        for _, n, datos, _ in D.medios:
            z.writestr(f"word/media/{n}", datos)


# ---------------------------------------------------------------- HTML / PDF
def html_inline(t):
    out = []
    for s, f in trozos(t):
        s = html.escape(s)
        if f.get("b"): s = f"<strong>{s}</strong>"
        if f.get("i"): s = f"<em>{s}</em>"
        if f.get("c"): s = f"<code>{s}</code>"
        if f.get("url"): s = f'<a href="{html.escape(f["url"])}">{s}</a>'
        out.append(s)
    return "".join(out)


def html_doc(bloques, portada, autor, base_dir: Path, salida: Path, paginas=None):
    import base64
    logo = SK / "assets" / autor.get("logo", "logo-unis.png")
    src = "data:image/png;base64," + base64.b64encode(logo.read_bytes()).decode() if logo.exists() else ""
    h = [f'''<section class="portada">{f'<img class="logo" src="{src}" alt="Logo">' if src else ''}
<p class="uni">{html.escape(autor.get("universidad", ""))}</p><p>{html.escape(autor.get("facultad", ""))}</p><p>{html.escape(autor.get("carrera", ""))}</p>
<h1 class="tit">{html.escape(portada.get("titulo", ""))}</h1>
{f'<p class="sub">{html.escape(portada["subtitulo"])}</p>' if portada.get("subtitulo") else ''}{f'<p class="caso">Caso: {html.escape(portada["caso"])}</p>' if portada.get("caso") else ''}
<p class="autor">{html.escape(autor.get("nombre", ""))}</p><p>Carné {html.escape(str(autor.get("carne", "")))}</p>
<p class="fecha">{html.escape(autor.get("lugar", "Guatemala"))}, {html.escape(portada["fecha"])}</p></section>''']
    titulos = [b for b in bloques if b[0] == "titulo"]
    en_apaisada = False
    ids = {}
    for k, b in enumerate(titulos): ids[id(b)] = f"t{k}"
    for b in bloques:
        t = b[0]
        if t == "indice":
            h.append('<section class="indice"><h2 class="ti">Índice</h2><ol>' + "".join(
                f'<li class="n{tb[1]}"><a href="#{ids[id(tb)]}"><span class="te">{html.escape((tb[3] + " ") if tb[3] else "")}{html_inline(tb[2])}</span>'
                f'{f"<span class=\"pg\">{paginas[k]}</span>" if paginas and k < len(paginas) and paginas[k] else ""}</a></li>' for k, tb in enumerate(titulos)) + "</ol></section>")
        elif t == "salto":
            h.append('<div class="salto"></div>')
        elif t == "titulo":
            _, n, tt, num = b
            h.append(f'<h{n + 1} id="{ids[id(b)]}">{html.escape((num + " ") if num else "")}{html_inline(tt)}</h{n + 1}>')
        elif t == "parrafo":
            h.append(f"<p>{html_inline(b[1])}</p>")
        elif t == "cita":
            h.append(f"<blockquote>{html_inline(b[1])}</blockquote>")
        elif t == "lista":
            tag = "ol" if b[1] else "ul"
            h.append(f"<{tag}>" + "".join(f'<li style="margin-left:{n * 1.2}em">{html_inline(s)}</li>' for n, s in b[2]) + f"</{tag}>")
        elif t == "titulo_tabla":
            h.append(f'<p class="leyenda"><strong>{b[1]}</strong></p><p class="leyenda-t"><em>{html_inline(b[2])}</em></p>')
        elif t == "tabla":
            _, filas, alin = b
            al = lambda i: {"der": "right", "centro": "center"}.get(alin[i] if i < len(alin) else "izq", "left")
            cols = "".join(f'<col style="width:{w * 100:.1f}%">' for w in anchos_columnas(filas))
            th = "".join(f'<th style="text-align:{al(i)}">{html_inline(c)}</th>' for i, c in enumerate(filas[0]))
            tr = "".join("<tr>" + "".join(f'<td style="text-align:{al(i)}">{html_inline(c)}</td>' for i, c in enumerate(f)) + "</tr>" for f in filas[1:])
            h.append(f"<table{' class=\"corta\"' if len(filas) <= 15 else ''}><colgroup>{cols}</colgroup><thead><tr>{th}</tr></thead><tbody>{tr}</tbody></table>")
        elif t == "apaisada_ini":
            h.append('<section class="apaisada">'); en_apaisada = True
        elif t == "apaisada_fin":
            h.append('</section>'); en_apaisada = False
        elif t == "figura":
            _, etq, tit, ruta, ancho, _ori = b
            r = (base_dir / ruta) if not Path(ruta).is_absolute() else Path(ruta)
            img = ""
            if r.exists():
                mime = "image/png" if r.suffix.lower() == ".png" else "image/jpeg"
                img = f'<img src="data:{mime};base64,{base64.b64encode(r.read_bytes()).decode()}" style="max-width:100%;width:{22.8 if en_apaisada else max(ancho or 16, 15 if medidas_imagen(r)[0] / medidas_imagen(r)[1] >= 1.3 else 12.5)}cm">'
            h.append(f'<figure><p class="leyenda"><strong>{etq}</strong></p><p class="leyenda-t"><em>{html_inline(tit)}</em></p>{img}</figure>')
        elif t == "nota":   # la nota va dentro del bloque de su tabla o figura: nunca queda sola en otra página
            nota = f'<p class="nota"><em>Nota.</em> {html_inline(b[1])}</p>'
            if h and (h[-1].endswith("</table>") or h[-1].endswith("</figure>")):
                h[-1] = f'<div class="con-nota">{h[-1]}{nota}</div>'
            else:
                h.append(nota)
    css = '''@page{size:Letter;margin:2.54cm;@bottom-center{content:counter(page);font:10pt "Times New Roman",serif}}
@page :first{@bottom-center{content:none}}
@page apaisada{size:Letter landscape;margin:2.54cm;@bottom-center{content:counter(page);font:10pt "Times New Roman",serif}}
.apaisada{page:apaisada;break-before:page;break-after:page}.apaisada figure img{max-width:22.8cm!important;max-height:14.2cm;object-fit:contain}
@media print{body{max-width:none}}
body{font:12pt/1.5 "Times New Roman",Times,serif;color:#111;max-width:16.5cm;margin:auto;text-align:justify}
.portada{height:22.4cm;display:flex;flex-direction:column;align-items:center;text-align:center;page-break-after:always}
.portada p{margin:.15em 0}.logo{width:4.2cm;margin-bottom:.6cm}.uni{font-weight:bold;font-size:15pt}
.tit{font-size:20pt;margin:2.6cm 0 .3em}.sub{font-style:italic;font-size:13pt}
.caso{color:#555;font-size:11pt}.autor{margin-top:auto!important;font-weight:bold;font-size:13pt}.fecha{margin-top:.8cm!important}
.indice{page-break-after:always}.indice ol{list-style:none;padding:0}.indice a{color:#111;text-decoration:none;display:flex;align-items:baseline;gap:4px}.indice .te{flex:none;max-width:88%}.indice a::after{content:'';flex:1;border-bottom:1px dotted #777;order:1;margin:0 2px}.indice .pg{order:2;flex:none}.indice .n1{font-weight:bold;margin-top:.4em}.indice .n2{margin-left:1.2em}.indice .n3{margin-left:2.4em;font-size:11pt}
h2{font-size:16pt;color:#1F3A5F;page-break-before:always;text-align:left}h3{font-size:14pt;color:#1F3A5F;text-align:left;page-break-after:avoid}h4{font-size:12pt;font-style:italic;text-align:left;page-break-after:avoid}
.ti{page-break-before:avoid}table{border-collapse:collapse;width:100%;table-layout:fixed;font-size:10pt;line-height:1.25;margin:.2em 0 1em;page-break-inside:auto}
th{background:#E7E9EC;border-top:1.5px solid #1F3A5F;border-bottom:1px solid #1F3A5F;padding:4px 6px}td{border-bottom:.5px solid #C9CED6;padding:3px 6px;vertical-align:top;overflow-wrap:anywhere}th{overflow-wrap:anywhere}
tr{page-break-inside:avoid}.con-nota{break-inside:avoid;page-break-inside:avoid}.con-nota table:not(.corta){break-inside:auto}.nota{break-before:avoid;page-break-before:avoid}table.corta{break-inside:avoid;page-break-inside:avoid}.leyenda,.leyenda-t{break-after:avoid;page-break-after:avoid}h2,h3,h4{break-after:avoid}thead{display:table-row-group}.leyenda{margin:1em 0 0;text-align:left}.leyenda-t{margin:0 0 .3em;text-align:left}
figure{margin:0;text-align:center;page-break-inside:avoid}figure p{text-align:left}figure img{max-width:100%}.nota{font-size:10pt;line-height:1.3;text-align:left}
blockquote{border-left:3px solid #1F3A5F;margin:0 1.2cm;padding-left:.4cm;font-style:italic}.salto{page-break-after:always}code{font:10pt Consolas,monospace}a{color:#1F5FA8}'''
    salida.write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{html.escape(portada.get("titulo", ""))}</title><style>{css}</style></head><body>{"".join(h)}</body></html>', encoding="utf-8")


SWIFT_PAGINAS = r"""
import PDFKit
let a = CommandLine.arguments; let doc = PDFDocument(url: URL(fileURLWithPath: a[1]))!
let textos = try! String(contentsOfFile: a[2], encoding: .utf8).split(separator: "\n").map(String.init)
for t in textos { let ps = doc.findString(t, withOptions: [.caseInsensitive]).compactMap { $0.pages.first.map { doc.index(for: $0) + 1 } }
  print(Array(Set(ps)).sorted().map(String.init).joined(separator: ",")) }
"""


def paginas_pdf(pdf_path: Path, textos):
    """Página de cada título en el PDF: la primera aparición después del índice. Solo en macOS (swift + PDFKit)."""
    import tempfile
    if not shutil.which("swift"):
        return None
    with tempfile.TemporaryDirectory() as t:
        sw, tx = Path(t) / "p.swift", Path(t) / "t.txt"
        sw.write_text(SWIFT_PAGINAS); tx.write_text("\n".join(textos), encoding="utf-8")
        r = subprocess.run(["swift", str(sw), str(pdf_path), str(tx)], capture_output=True, text=True, timeout=180)
    filas = [[int(x) for x in l.split(",") if x] for l in r.stdout.splitlines()]
    if len(filas) != len(textos) or not filas or not filas[-1]:
        return None
    fin_indice = filas[-1][0]   # el último título aparece primero en el índice
    return [next((p for p in f if p > fin_indice), None) for f in filas]


def pdf(html_path: Path, pdf_path: Path):
    chrome = next((p for p in ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Chromium.app/Contents/MacOS/Chromium",
                               shutil.which("google-chrome") or "", shutil.which("chromium") or "", shutil.which("chromium-browser") or ""] if p and Path(p).exists()), None)
    if not chrome:
        return "no hay Chrome: se omitió el PDF (el .docx es la entrega)"
    r = subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", html_path.resolve().as_uri()],
                       capture_output=True, timeout=120)
    return None if pdf_path.exists() else f"Chrome no generó el PDF: {r.stderr.decode()[-300:]}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("entrada"); ap.add_argument("salida")
    ap.add_argument("--portada", required=True); ap.add_argument("--autor", default=str(SK / "assets" / "autor.json"))
    ap.add_argument("--pdf", action="store_true"); ap.add_argument("--requeridas", default="")
    a = ap.parse_args()
    md_path = Path(a.entrada); md = md_path.read_text(encoding="utf-8")
    portada = json.loads(Path(a.portada).read_text(encoding="utf-8")); autor = json.loads(Path(a.autor).read_text(encoding="utf-8"))
    if not portada.get("fecha"):
        hoy = datetime.date.today(); portada["fecha"] = f"{hoy.day} de {MESES[hoy.month - 1]} de {hoy.year}"
    bloques = limpiar_saltos(marcar_apaisadas(numerar(leer_bloques(md)), md_path.parent))
    avisos = []
    for m in PLACEHOLDER.finditer(md):
        avisos.append(f"texto pendiente: «{m.group(0)}» (línea {md[:m.start()].count(chr(10)) + 1})")
    nombres = [b[2].lower() for b in bloques if b[0] == "titulo"]
    for r in [s.strip() for s in a.requeridas.split(",") if s.strip()]:
        if not any(r.lower() in n for n in nombres):
            avisos.append(f"falta la sección «{r}»")
    if not any(b[0] == "indice" for b in bloques):
        avisos.append("no hay [[INDICE]]")
    base = Path(a.salida); base.parent.mkdir(parents=True, exist_ok=True)
    docx(bloques, portada, autor, md_path.parent, base.with_suffix(".docx"), avisos)
    html_doc(bloques, portada, autor, md_path.parent, base.with_suffix(".html"))
    if a.pdf:
        e = pdf(base.with_suffix(".html"), base.with_suffix(".pdf"))
        if e: avisos.append(e)
        elif any(b[0] == "indice" for b in bloques):   # segunda pasada: números de página en el índice del PDF
            tits = [b for b in bloques if b[0] == "titulo"]
            pags = paginas_pdf(base.with_suffix(".pdf"), [(f"{b[3]} {b[2]}" if b[3] else b[2])[:60] for b in tits])
            if pags:
                html_doc(bloques, portada, autor, md_path.parent, base.with_suffix(".html"), pags)
                pdf(base.with_suffix(".html"), base.with_suffix(".pdf"))
    palabras = len(re.findall(r"\w+", re.sub(r"[|#*`>\-]", " ", md)))
    cuerpo_md = re.split(r"^#\s+Anexos", md, flags=re.M)[0]
    pal_cuerpo = len(re.findall(r"\w+", re.sub(r"[|#*`>\-]", " ", cuerpo_md)))
    if pal_cuerpo > 15000:
        avisos.append(f"el cuerpo tiene {pal_cuerpo} palabras (meta 9 000–14 000, 35–55 páginas sin anexos, con el diseño técnico): resume, pasa tablas de detalle a los anexos y quita repeticiones")
    codigo = re.findall(r"`[^`\n]*(?:/[\w.-]+\.(?:py|tsx?|jsx?|sql|json|sh|ya?ml)|\btest_\w+|\w+\.(?:py|tsx?|sql|sh))[^`\n]*`|\b(?:backend|frontend|db|tests?|scripts|infra|simulador)/[\w./-]+", cuerpo_md)
    if len(codigo) > 3:
        avisos.append(f"el cuerpo menciona {len(codigo)} archivos, rutas o pruebas del código (p. ej. {codigo[0]}): un business case habla de arquitectura, componentes, infraestructura y resultados; deja los archivos fuera (el repo es el anexo)")
    n_tab, n_fig = sum(1 for b in bloques if b[0] == "tabla"), sum(1 for b in bloques if b[0] == "figura")
    if n_tab > 12 and n_tab > 1.2 * n_fig:
        avisos.append(f"{n_tab} tablas y {n_fig} figuras: explica más con gráficos (graficos.py: barras, líneas, puente, sensibilidad, dona, Gantt) y deja en tabla solo lo que se lee fila por fila")
    matrices = [b[2] for b in bloques if b[0] == "titulo_tabla" and re.search(r"(?i)matriz|raci|foda|poder.inter|calor", b[2])]
    if matrices:
        avisos.append(f"{len(matrices)} matrices como tabla (p. ej. «{matrices[0]}»): dibújalas como matriz con graficos.py (matriz_riesgo, cuadrantes, foda, raci)")
    citas = re.findall(r"\[[A-ZÁÉÍÓÚ][^\]\[]{3,80}\b\d{2}(?:[-–]\d{2})?\]", md)
    if citas:
        avisos.append(f"quedan {len(citas)} citas de borrador tipo [Curso NN] (p. ej. {citas[0]}): en la versión final pásalas a citas APA (autor, año)")
    cuenta = {k: sum(1 for b in bloques if b[0] == k) for k in ("titulo", "tabla", "figura")}
    print(f"OK: {base.with_suffix('.docx')}  ({palabras} palabras · {cuenta['titulo']} títulos · {cuenta['tabla']} tablas · {cuenta['figura']} figuras)")
    for s in (".html", ".pdf"):
        if base.with_suffix(s).exists(): print(f"OK: {base.with_suffix(s)}")
    for w in avisos:
        print("AVISO:", w)
    sys.exit(0)


if __name__ == "__main__":
    main()
