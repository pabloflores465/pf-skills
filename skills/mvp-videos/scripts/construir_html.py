#!/usr/bin/env python3
"""Arma el HTML «plano del sistema» (animado y explicativo) a partir de contenido.json.

Uso:
  python3 -I construir_html.py DIR SALIDA.html [--raiz DIR_DEL_MVP] [--evidencia OUT/docs/evidencia.txt] [--artifact]

DIR contiene:
  contenido.json         {titulo, marca, estado, secciones:[...], trazabilidad:[...]}
  secciones/*.json       (opcional) una sección por archivo: {"orden": 30, "id": ..., "bloques": [...]}.
                         Sirve para que varios agentes escriban secciones en paralelo; se ordenan por "orden".

Formato completo y ejemplos: references/formato-contenido.md y assets/plano/ejemplo-vitalnet.json.
--raiz     verifica que existan los archivos citados (archivos de nodos, "donde", codigo.archivo, trazabilidad)
           y que cada puerto del docker-compose (ports y expose) aparezca en la sección «puertos».
--evidencia avisa si un payload del recorrido trae valores que no están en la evidencia capturada (curl/log);
           los pasos con «simplificado» en payload_titulo no se revisan.
--artifact quita <!doctype>/<html>/<head>/<body> para publicar con la herramienta Artifact y oculta los {{secreto:…}}.
--plantilla usa otra plantilla (por defecto DIR/plantilla.html si existe; si no, la de la skill): cada caso puede llevar su copia modificada.

Extensiones (contenido.json → "extensiones": [...]), para lo que la plantilla no trae (vistas 3D con three.js, un componente Svelte compilado, D3…):
  {"js": "ext/vista.js", "tipos": ["vista3d"]}  código inline dentro del script principal, antes del montaje: usa R, H, S, inline, prosa, conTip,
                                               GLOS y HOOKS; registra R.vista3d = (b, ctx) => el | {el, montar}; "tipos" habilita esos bloques.
  {"css": "ext/vista.css"}                     estilos inline.
  {"cdn": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"}   <script src> con versión exacta (cdnjs, jsdelivr o unpkg).
"""
import argparse, ipaddress, json, re, sys
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
PLANTILLA = SK / "assets" / "plano" / "plantilla.html"
INDICE = SK / "references" / "cursos" / "indice.json"
TIPOS = {"fases", "valor", "enunciado", "puntos", "portada", "texto", "nota", "mapa", "recorrido", "entidades", "estados", "tarjetas", "tabla",
         "metricas", "codigo", "comparar", "cobertura", "vlsm", "html", "uml"}
MERMAID = SK / "assets" / "plano" / "vendor" / "mermaid-11.4.1.min.js"
UML_INICIO = ("classDiagram", "sequenceDiagram", "stateDiagram", "stateDiagram-v2", "flowchart", "graph", "erDiagram", "C4Context",
              "C4Container", "C4Component", "C4Dynamic", "C4Deployment", "journey", "gantt", "mindmap", "timeline", "block-beta", "architecture-beta")
NODOS_RED = {"router", "switch", "switch3", "firewall", "servidor", "ap", "internet", "nube", "pc", "pos", "iot", "balanceador",
             "camara", "impresora", "nas", "telefono", "usuario"}
NODOS = {"servicio", "bd", "cliente", "dispositivo", "externo", "cola", "estado", "red"} | NODOS_RED
MEDIOS = {"troncal", "fibra", "cobre", "wan", "vpn", "inalambrico", "serial", "consola"}
# Diagramas que todo HTML debe traer (sección → qué); construir_html avisa si falta alguno
DIAGRAMAS = [
             ("red fisica", "arquitectura", "topología física con routers, switches, firewall y flujos con nombre")]
SECCIONES_RECOMENDADAS = ["valor", "arquitectura"]
CATEGORIAS = ("Implementado", "Simulado", "Mock", "Diseñado", "Fuera")


def vlsm(base, subredes):
    red = ipaddress.ip_network(base, strict=False)
    cursor, fin = int(red.network_address), int(red.broadcast_address) + 1
    out = []
    for s in sorted(subredes, key=lambda s: -s["hosts"]):
        p = 30
        while p > 0 and 2 ** (32 - p) - 2 < s["hosts"]:
            p -= 1
        tam = 2 ** (32 - p)
        ini = -(-cursor // tam) * tam
        if ini + tam > fin:
            raise ValueError(f"«{s['nombre']}» ({s['hosts']} hosts, /{p}) no cabe en {base}")
        out.append((s["nombre"], f"{ipaddress.ip_address(ini)}/{p}"))
        cursor = ini + tam
    return out


PUERTOS_IMAGEN = {"postgres": "5432", "mysql": "3306", "mariadb": "3306", "mongo": "27017", "redis": "6379",
                  "eclipse-mosquitto": "1883", "mosquitto": "1883", "rabbitmq": "5672", "influxdb": "8086",
                  "grafana": "3000", "prometheus": "9090", "nginx": "80"}


def puertos_compose(raiz):
    """{puerto: servicio} de ports/expose del docker-compose de RAIZ (lector mínimo de YAML, sin dependencias)."""
    f = next((Path(raiz) / n for n in ("docker-compose.yml", "docker-compose.yaml", "compose.yml", "compose.yaml")
              if (Path(raiz) / n).exists()), None)
    if not f:
        return {}
    out, en_services, servicio, clave, ind_clave = {}, False, None, None, -1
    for linea in f.read_text(encoding="utf-8").splitlines():
        sin = linea.split(" #")[0].rstrip()
        if not sin.strip() or sin.lstrip().startswith("#"):
            continue
        ind = len(sin) - len(sin.lstrip())
        if ind == 0:
            en_services, servicio, clave = sin.startswith("services:"), None, None
            continue
        if not en_services:
            continue
        m = re.match(r"\s+([\w.-]+):\s*(.*)$", sin)
        if m and (servicio is None or ind <= 2):
            servicio, clave = m.group(1), None
            continue
        img = re.match(r"\s+image:\s*[\"']?([\w./-]+)", sin)
        if img and servicio:
            base = img.group(1).split("/")[-1]
            for nombre, n in PUERTOS_IMAGEN.items():
                if base.startswith(nombre):
                    out.setdefault(n, servicio)
        if m and not sin.lstrip().startswith("-"):
            clave, ind_clave = (m.group(1) if m.group(1) in ("ports", "expose") else None), ind
            resto = m.group(2)
        elif clave and sin.lstrip().startswith("-") and ind >= ind_clave:
            resto = sin.lstrip()[1:]
        else:
            if ind <= ind_clave:
                clave = None
            continue
        if clave:
            resto = re.sub(r"\d+\.\d+\.\d+\.\d+:", "", resto)          # quita la IP de «127.0.0.1:9100:80»
            for n in re.findall(r"(?<![\w.])(\d{2,5})(?![\w.])", resto):
                out.setdefault(n, servicio)
    return out


def valores(x):
    """Hojas comparables de un payload: números y textos con contenido (sin «…», que marca un recorte)."""
    if isinstance(x, dict):
        return [v for y in x.values() for v in valores(y)]
    if isinstance(x, list):
        return [v for y in x for v in valores(y)]
    if isinstance(x, bool) or x is None:
        return []
    if isinstance(x, (int, float)):
        return [x]
    if isinstance(x, str) and len(x) >= 4 and "…" not in x and "..." not in x:
        return re.findall(r"-?\d+(?:\.\d+)?", x) if "\n" in x else [x]
    return []


def en_evidencia(v, texto):
    if isinstance(v, str):
        return v in texto or json.dumps(v, ensure_ascii=False)[1:-1] in texto
    formas = {repr(v), str(v)} | ({str(int(v))} if float(v).is_integer() else set())
    return any(re.search(r"(?<![\d.])" + re.escape(f) + r"(?![\d])", texto) for f in formas)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("salida")
    ap.add_argument("--raiz"); ap.add_argument("--evidencia"); ap.add_argument("--artifact", action="store_true"); ap.add_argument("--plantilla")
    a = ap.parse_args()
    base = Path(a.dir)
    evidencia = Path(a.evidencia).read_text(encoding="utf-8") if a.evidencia else None
    data = json.loads((base / "contenido.json").read_text(encoding="utf-8"))
    exts = data.pop("extensiones", []) or []
    TIPOS.update(t for x in exts for t in x.get("tipos", []))
    secs = list(data.get("secciones", []))
    for f in sorted((base / "secciones").glob("*.json")) if (base / "secciones").is_dir() else []:
        parte = json.loads(f.read_text(encoding="utf-8"))
        secs.extend(parte if isinstance(parte, list) else [parte])
    secs.sort(key=lambda s: s.get("orden", 0))
    data["secciones"] = secs
    E, W = [], []

    ids = [s.get("id") for s in secs]
    for i in set(x for x in ids if ids.count(x) > 1):
        E.append(f"Sección repetida: {i}")
    for r in SECCIONES_RECOMENDADAS:
        if r not in ids:
            W.append(f"Falta la sección recomendada «{r}»")
    # «caso» (enunciado), «problemas» y «estrategias» pueden ir antes de «valor»
    previas = [s for s in secs if s.get("id") in ("caso", "problemas", "estrategias")]
    pri = secs[len(previas)] if len(secs) > len(previas) and secs[:len(previas)] == previas else (secs[0] if secs else None)
    if pri is not None and not any(b.get("tipo") == "valor" for b in pri.get("bloques", [])):
        W.append("La primera sección debe ser «valor» (o «caso», «problemas» y «estrategias», y después «valor»): bloque tipo valor con el nombre de la solución y el párrafo de valor y pitch")

    mapas = {b["id"]: b for s in secs for b in s.get("bloques", []) if b.get("tipo") == "mapa" and b.get("id")}
    rutas = []
    for s in secs:
        for i, b in enumerate(s.get("bloques", [])):
            t, donde = b.get("tipo"), f"{s.get('id')}/{b.get('tipo')}#{i}"
            if t not in TIPOS:
                E.append(f"{donde}: tipo desconocido"); continue
            if t == "valor":
                v = (b.get("texto") or "").strip()
                if not v:
                    W.append(f"{donde}: el bloque «valor» necesita «texto»: un párrafo con el valor de la solución y su pitch de ventas")
                elif "\n" in v:
                    W.append(f"{donde}: «valor» debe ser UN solo párrafo (quita los saltos de línea)")
                elif len(v) > 700:
                    W.append(f"{donde}: «valor» es muy largo ({len(v)} caracteres); un pitch se lee en 20 segundos: déjalo en ≤ 700")
                elif len(v) < 160:
                    W.append(f"{donde}: «valor» es muy corto ({len(v)} caracteres) para ser pitch: agrega cómo se mide el beneficio y por qué esta solución")
            if t == "uml":
                cod = (b.get("codigo") or "").strip()
                if not cod:
                    E.append(f"{donde}: el bloque uml necesita «codigo» (Mermaid)")
                elif not cod.split()[0] in UML_INICIO:
                    E.append(f"{donde}: «codigo» debe empezar con un tipo de diagrama Mermaid ({', '.join(UML_INICIO[:9])}…), no con «{cod.split()[0]}»")
                if not b.get("diagrama"):
                    W.append(f"{donde}: indica «diagrama» (clases, secuencia, casos, estados, actividad, componentes, despliegue)")
            if t == "mapa":
                for n in b.get("nodos", []):
                    if n.get("tipo") and n["tipo"] not in NODOS:
                        W.append(f"{donde}: tipo de nodo desconocido «{n['tipo']}» (red: {', '.join(sorted(NODOS_RED))})")
                for e in b.get("enlaces", []):
                    if e.get("medio") and e["medio"] not in MEDIOS:
                        W.append(f"{donde}: medio desconocido «{e['medio']}» ({', '.join(sorted(MEDIOS))})")
                pares = {frozenset((e.get("de"), e.get("a"))) for e in b.get("enlaces", [])}
                for f in b.get("flujos", []):
                    ruta = f.get("ruta", [])
                    for x, y in zip(ruta, ruta[1:]):
                        if frozenset((x, y)) not in pares:
                            E.append(f"{donde}: flujo «{f.get('nombre')}»: no hay enlace entre «{x}» y «{y}»")
                nid = [n["id"] for n in b.get("nodos", [])]
                if len(nid) != len(set(nid)):
                    E.append(f"{donde}: ids de nodo repetidos")
                for e in b.get("enlaces", []):
                    for k in ("de", "a"):
                        if e.get(k) not in nid:
                            E.append(f"{donde}: enlace a nodo inexistente «{e.get(k)}»")
                for n in b.get("nodos", []):
                    if "col" not in n or "fila" not in n:
                        E.append(f"{donde}: el nodo «{n.get('id')}» necesita col y fila")
                    rutas += n.get("archivos", [])
                # dos nodos pueden compartir celda si nunca se ven en la misma etapa (solo_etapas, desde_etapa, ocultar);
                # con "cambios" por etapa las posiciones cambian: esa revisión la hace unir_mapa.py fase por fase
                ets = (b.get("evolucion") or {}).get("etapas", [])
                if not any(e.get("cambios") for e in ets):
                    def ve(n, i):
                        return not ((n.get("desde_etapa") is not None and i < n["desde_etapa"]) or (n.get("solo_etapas") is not None and i not in n["solo_etapas"])
                                    or n.get("id") in (ets[i].get("ocultar") or []))
                    for i in range(max(1, len(ets))):
                        pos = [(n.get("col"), n.get("fila")) for n in b.get("nodos", []) if not ets or ve(n, i)]
                        for p in set(x for x in pos if pos.count(x) > 1):
                            E.append(f"{donde}: dos nodos en la misma celda {p}" + (f" en la etapa {ets[i].get('corto', i)}" if ets else ""))
                if not b.get("id"):
                    W.append(f"{donde}: el mapa no tiene id (un recorrido no podrá usarlo)")
                n_etq = sum(1 for e in b.get("enlaces", []) if e.get("etiqueta"))
                if n_etq > 15:
                    W.append(f"{donde}: {n_etq} enlaces con etiqueta (máx. 15): las etiquetas se cruzan; divide en un mapa "
                             "de contexto y otro de detalle, o deja sin etiqueta los enlaces secundarios")
            elif t == "recorrido":
                m = mapas.get(b.get("mapa"))
                if not m:
                    E.append(f"{donde}: no existe el mapa «{b.get('mapa')}»"); continue
                nid = {n["id"] for n in m.get("nodos", [])}
                par = {(e["de"], e["a"]) for e in m.get("enlaces", [])}
                for k, p in enumerate(b.get("pasos", [])):
                    for x in ("de", "a"):
                        if p.get(x) and p[x] not in nid:
                            E.append(f"{donde} paso {k + 1}: nodo inexistente «{p[x]}»")
                    if p.get("de") and p.get("a") and (p["de"], p["a"]) not in par and (p["a"], p["de"]) not in par:
                        W.append(f"{donde} paso {k + 1}: no hay enlace {p['de']} → {p['a']} en el mapa (se resaltará solo el nodo)")
                    if p.get("codigo", {}).get("archivo"):
                        rutas.append(p["codigo"]["archivo"])
                    if evidencia is not None and p.get("payload") is not None \
                            and "simplificado" not in (p.get("payload_titulo") or "").lower():
                        faltan = [v for v in valores(p["payload"]) if not en_evidencia(v, evidencia)]
                        if faltan:
                            W.append(f"{donde} paso {k + 1}: el payload trae valores que no están en la evidencia "
                                     f"({', '.join(map(str, faltan[:4]))}): cópialo de una captura real o marca "
                                     "«simplificado» en payload_titulo")
            elif t == "entidades":
                tid = {x["id"] for x in b.get("tablas", [])}
                campos = {(x["id"], c["n"]) for x in b.get("tablas", []) for c in x.get("campos", [])}
                for r in b.get("relaciones", []):
                    for k in ("de", "a"):
                        if r.get(k) not in tid:
                            E.append(f"{donde}: relación con tabla inexistente «{r.get(k)}»")
                for x in b.get("tablas", []):
                    for c in x.get("campos", []):
                        if c.get("ref"):
                            tt, _, cc = c["ref"].partition(".")
                            if (tt, cc) not in campos:
                                W.append(f"{donde}: {x['id']}.{c['n']} referencia {c['ref']}, que no está dibujada")
            elif t == "estados":
                eid = {x["id"] for x in b.get("estados", [])}
                tr = {(x["de"], x["a"]) for x in b.get("transiciones", [])}
                for x in b.get("transiciones", []):
                    for k in ("de", "a"):
                        if x.get(k) not in eid:
                            E.append(f"{donde}: transición con estado inexistente «{x.get(k)}»")
                for esc in b.get("escenarios", []):
                    ps = [p if isinstance(p, str) else p.get("estado") for p in esc.get("pasos", [])]
                    for p in ps:
                        if p not in eid:
                            E.append(f"{donde}: escenario «{esc.get('titulo')}» usa estado inexistente «{p}»")
                    for u, v in zip(ps, ps[1:]):
                        if (u, v) not in tr:
                            W.append(f"{donde}: escenario «{esc.get('titulo')}» salta {u} → {v} sin transición")
            elif t == "vlsm":
                try:
                    vlsm(b["base"], b["subredes"])
                except (KeyError, ValueError) as e:
                    E.append(f"{donde}: {e}")
            elif t == "cobertura":
                for r in b.get("requerimientos", []):
                    if not r.get("categoria", "").startswith(CATEGORIAS):
                        W.append(f"{donde}: {r.get('r')} con categoría «{r.get('categoria')}» (usa {', '.join(CATEGORIAS)})")
            elif t == "tarjetas":
                rutas += [x["donde"] for x in b.get("items", []) if x.get("donde")]
            elif t == "codigo" and b.get("archivo"):
                rutas.append(b["archivo"])

    try:
        indice = json.loads(INDICE.read_text(encoding="utf-8"))
        data["videos_por_curso"] = {c: len(v) for c, v in indice.items()}
        usados = {r.get("curso") for r in data.get("trazabilidad", [])}
        faltan = [c for c in indice if c not in usados]
        if faltan and data.get("perfil") != "arquitectura":   # en un HTML solo de arquitectura se citan los cursos usados, no los 28
            W.append("Cursos sin trazabilidad: " + "; ".join(faltan))
        for r in data.get("trazabilidad", []):
            c, v = r.get("curso"), r.get("video")
            if c not in indice:
                W.append(f"Curso desconocido en la trazabilidad: {c!r}")
            elif v and v not in indice[c] and r.get("tipo") != "no aplica":
                W.append(f"Video desconocido en {c!r}: {v!r}")
            rutas.append(r.get("aplicado_en", ""))
    except FileNotFoundError:
        pass

    if a.raiz:
        for ruta in rutas:
            for x in re.split(r"[,·]\s*", str(ruta)):
                x = x.strip().strip("`").split(":")[0].strip()
                if x and ("/" in x or "." in x) and not x.startswith(("http", "/api", "—")) and " " not in x \
                        and not (Path(a.raiz) / x).exists():
                    W.append(f"No existe en el MVP: {x}")
        sec_p = next((sp for sp in secs if sp.get("id") == "puertos"), None)
        if sec_p:
            texto_p = json.dumps(sec_p, ensure_ascii=False)
            if "](http" not in texto_p:
                W.append("puertos: las URLs que se abren en el navegador van como enlace: [`http://localhost:PUERTO/ruta`](http://localhost:PUERTO/ruta)")
            if not re.search(r"(?i)clave|contraseña|usuario", texto_p):
                W.append("puertos: faltan los accesos (usuarios de la demo con su clave 123456, qué es público)")
            for n, srv in puertos_compose(a.raiz).items():
                if not re.search(rf"(?<!\d){n}(?!\d)", texto_p):
                    W.append(f"puertos: el puerto {n} del servicio «{srv}» (docker-compose) no aparece en la sección «puertos»")

    # diagramas obligatorios: UML por tipo y una topología física de red con equipos y flujos
    tipos_uml = {(b.get("diagrama") or "").lower() for sx in secs for b in sx.get("bloques", []) if b.get("tipo") == "uml"}
    red_fisica = any(b.get("tipo") == "mapa" and ((any(n.get("tipo") in NODOS_RED for n in b.get("nodos", [])) and b.get("flujos"))
                     or (any(z.get("equipos") for z in b.get("zonas", [])) and b.get("enlaces_fisicos")))
                     for sx in secs for b in sx.get("bloques", []))   # topología física propia, o capas del mapa que se voltean a sus equipos
    for clave, sec, que in DIAGRAMAS:
        if clave == "red fisica":
            if not red_fisica and data.get("perfil") != "arquitectura":   # la red física solo se pide si el caso la tiene
                W.append(f"Falta el diagrama de {que} (sección «{sec}»: mapa con nodos tipo router/switch/firewall… y «flujos»)")
        elif clave.split()[1] not in tipos_uml:
            W.append(f"Falta el diagrama UML de {que} (sección «{sec}»: bloque uml con \"diagrama\": \"{clave.split()[1]}\")")
    if E:
        print("ERRORES:\n- " + "\n- ".join(E)); sys.exit(1)
    plantilla = Path(a.plantilla) if a.plantilla else (base / "plantilla.html" if (base / "plantilla.html").exists() else PLANTILLA)
    html = plantilla.read_text(encoding="utf-8")
    cab, js = [], []
    for x in exts:
        if x.get("cdn"):
            if not re.match(r"https://(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net/npm|unpkg\.com)/", x["cdn"]):
                E.append(f"extensión cdn no permitida: {x['cdn']} (usa cdnjs, jsdelivr o unpkg con versión exacta)")
            cab.append(f'<script src="{x["cdn"]}"></script>')
        if x.get("css"):
            cab.append("<style>" + (base / x["css"]).read_text(encoding="utf-8") + "</style>")
        if x.get("js"):
            js.append(f"/* extensión {x['js']} */\ntry {{\n" + (base / x["js"]).read_text(encoding="utf-8") + f"\n}} catch (e) {{ errores.push('extensión {x['js']}: ' + e.message); }}")
    if E:
        print("ERRORES:\n- " + "\n- ".join(E)); sys.exit(1)
    html = html.replace("<!--__EXT_HEAD__-->", "\n".join(cab)).replace("/*__EXT_JS__*/", "\n".join(js).replace("</script", "<\\/script"))
    if a.artifact:
        html = re.sub(r"<!--doc:inicio-->.*?<!--doc:fin-->", "", html, flags=re.S)
    else:
        html = html.replace("<!--doc:inicio-->", "").replace("<!--doc:fin-->", "")
    titulo = (data.get("marca") or data.get("titulo") or "MVP").replace("<", "&lt;")
    datos = json.dumps(data, ensure_ascii=False)
    # {{secreto:VALOR}}: credenciales de la demo. Se ven en el HTML local; en --artifact (que se comparte) se ocultan.
    datos = re.sub(r"\{\{secreto:([^}]*)\}\}", (lambda m: "•••• (ver .env)") if a.artifact else (lambda m: m.group(1)), datos)
    usa_uml = any(b.get("tipo") == "uml" for sx in secs for b in sx.get("bloques", []))
    html = html.replace("<!--__MERMAID__-->", f"<script>{MERMAID.read_text(encoding='utf-8')}</script>" if usa_uml and MERMAID.exists() else "")
    html = html.replace("__TITULO__", titulo).replace("/*__DATA__*/", datos.replace("</", "<\\/"))
    Path(a.salida).parent.mkdir(parents=True, exist_ok=True)
    Path(a.salida).write_text(html, encoding="utf-8")
    nb = sum(len(s.get("bloques", [])) for s in secs)
    print(f"OK: {a.salida} ({len(secs)} secciones, {nb} bloques{', modo artifact' if a.artifact else ''})")
    for w in dict.fromkeys(W):
        print("AVISO:", w)


if __name__ == "__main__":
    main()
