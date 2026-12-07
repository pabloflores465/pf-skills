#!/usr/bin/env python3
"""Build the "system blueprint" HTML (animated and explanatory) from content.json.

Usage:
  python3 -I build_html.py DIR OUTPUT.html [--root MVP_DIR] [--evidence OUT/docs/evidence.txt] [--artifact]

DIR contains:
  content.json           {titulo, marca, estado, secciones:[...], trazabilidad:[...]}
  sections/*.json        (optional) one section per file: {"orden": 30, "id": ..., "bloques": [...]}.
                         Lets several agents write sections in parallel; they are sorted by "orden".

Full format and examples: references/content-format.md and assets/plano/example-vitalnet.json.
--root     checks that the cited files exist (node files, "donde", codigo.archivo, trazabilidad)
           and that every docker-compose port (ports and expose) appears in the "ports" section.
--evidence warns if a walkthrough payload carries values that are not in the captured evidence (curl/log);
           steps with "simplified" in payload_titulo are not checked.
--artifact strips <!doctype>/<html>/<head>/<body> to publish with the Artifact tool and hides the {{secret:…}} values.
--template uses another template (default: DIR/template.html if it exists; otherwise the skill's): each case may carry its own modified copy.

Extensions (content.json → "extensiones": [...]), for what the template does not ship (3D views with three.js, a compiled Svelte component, D3…):
  {"js": "ext/view.js", "tipos": ["vista3d"]}  inline code inside the main script, before mounting: uses R, H, S, inline, prosa, conTip,
                                               GLOS and HOOKS; register R.vista3d = (b, ctx) => el | {el, mount}; "tipos" enables those blocks.
  {"css": "ext/view.css"}                     inline styles.
  {"cdn": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"}   <script src> with an exact version (cdnjs, jsdelivr or unpkg).
"""
import argparse, ipaddress, json, re, sys
from pathlib import Path

SK = Path(__file__).resolve().parent.parent
PLANTILLA = SK / "assets" / "plano" / "template.html"
INDEX = SK / "references" / "courses" / "index.json"
TIPOS = {"fases", "valor", "enunciado", "puntos", "portada", "texto", "nota", "mapa", "recorrido", "entidades", "estados", "tarjetas", "tabla",
         "metricas", "codigo", "comparar", "cobertura", "vlsm", "html", "uml"}
MERMAID = SK / "assets" / "plano" / "vendor" / "mermaid-11.4.1.min.js"
UML_INICIO = ("classDiagram", "sequenceDiagram", "stateDiagram", "stateDiagram-v2", "flowchart", "graph", "erDiagram", "C4Context",
              "C4Container", "C4Component", "C4Dynamic", "C4Deployment", "journey", "gantt", "mindmap", "timeline", "block-beta", "architecture-beta")
NODOS_RED = {"router", "switch", "switch3", "firewall", "servidor", "ap", "internet", "nube", "pc", "pos", "iot", "balanceador",
             "camara", "impresora", "nas", "telefono", "usuario"}
NODOS = {"servicio", "bd", "cliente", "dispositivo", "externo", "cola", "estado", "red"} | NODOS_RED
MEDIOS = {"troncal", "fibra", "cobre", "wan", "vpn", "inalambrico", "serial", "consola"}
# Diagrams every HTML must bring (section → what); build_html warns if one is missing
DIAGRAMAS = [
             ("red fisica", "arquitectura", "physical topology with routers, switches, firewall and named flows")]
SECCIONES_RECOMENDADAS = ["valor", "arquitectura"]
CATEGORIAS = ("Implemented", "Simulated", "Mock", "Designed", "Out")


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
            raise ValueError(f"\"{s['nombre']}\" ({s['hosts']} hosts, /{p}) does not fit in {base}")
        out.append((s["nombre"], f"{ipaddress.ip_address(ini)}/{p}"))
        cursor = ini + tam
    return out


PUERTOS_IMAGEN = {"postgres": "5432", "mysql": "3306", "mariadb": "3306", "mongo": "27017", "redis": "6379",
                  "eclipse-mosquitto": "1883", "mosquitto": "1883", "rabbitmq": "5672", "influxdb": "8086",
                  "grafana": "3000", "prometheus": "9090", "nginx": "80"}


def puertos_compose(raiz):
    """{port: service} from the ports/expose of ROOT's docker-compose (minimal YAML reader, no dependencies)."""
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
            resto = re.sub(r"\d+\.\d+\.\d+\.\d+:", "", resto)          # strips the IP from «127.0.0.1:9100:80»
            for n in re.findall(r"(?<![\w.])(\d{2,5})(?![\w.])", resto):
                out.setdefault(n, servicio)
    return out


def valores(x):
    """Comparable leaves of a payload: numbers and non-empty texts (without "…", which marks a truncation)."""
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
    ap.add_argument("dir"); ap.add_argument("output")
    ap.add_argument("--root"); ap.add_argument("--evidence"); ap.add_argument("--artifact", action="store_true"); ap.add_argument("--template")
    a = ap.parse_args()
    base = Path(a.dir)
    evidencia = Path(a.evidence).read_text(encoding="utf-8") if a.evidence else None
    data = json.loads((base / "content.json").read_text(encoding="utf-8"))
    exts = data.pop("extensiones", []) or []
    TIPOS.update(t for x in exts for t in x.get("tipos", []))
    secs = list(data.get("secciones", []))
    for f in sorted((base / "sections").glob("*.json")) if (base / "sections").is_dir() else []:
        parte = json.loads(f.read_text(encoding="utf-8"))
        secs.extend(parte if isinstance(parte, list) else [parte])
    secs.sort(key=lambda s: s.get("orden", 0))
    data["secciones"] = secs
    E, W = [], []

    ids = [s.get("id") for s in secs]
    for i in set(x for x in ids if ids.count(x) > 1):
        E.append(f"Repeated section: {i}")
    for r in SECCIONES_RECOMENDADAS:
        if r not in ids:
            W.append(f"Missing recommended section \"{r}\"")
    # «caso» (statement), «problemas» and «estrategias» may come before «valor»
    previas = [s for s in secs if s.get("id") in ("caso", "problemas", "estrategias")]
    pri = secs[len(previas)] if len(secs) > len(previas) and secs[:len(previas)] == previas else (secs[0] if secs else None)
    if pri is not None and not any(b.get("tipo") == "valor" for b in pri.get("bloques", [])):
        W.append("The first section must be \"valor\" (or \"caso\", \"problemas\" and \"estrategias\", then \"valor\"): a valor-type block with the solution name and the value-and-pitch paragraph")

    mapas = {b["id"]: b for s in secs for b in s.get("bloques", []) if b.get("tipo") == "mapa" and b.get("id")}
    rutas = []
    for s in secs:
        for i, b in enumerate(s.get("bloques", [])):
            t, donde = b.get("tipo"), f"{s.get('id')}/{b.get('tipo')}#{i}"
            if t not in TIPOS:
                E.append(f"{donde}: unknown type"); continue
            if t == "valor":
                v = (b.get("texto") or "").strip()
                if not v:
                    W.append(f"{donde}: the \"valor\" block needs \"texto\": one paragraph with the solution's value and its sales pitch")
                elif "\n" in v:
                    W.append(f"{donde}: \"valor\" must be a SINGLE paragraph (remove the line breaks)")
                elif len(v) > 700:
                    W.append(f"{donde}: \"valor\" is too long ({len(v)} characters); a pitch is read in 20 seconds: keep it to ≤ 700")
                elif len(v) < 160:
                    W.append(f"{donde}: \"valor\" is too short ({len(v)} characters) to be a pitch: add how the benefit is measured and why this solution")
            if t == "uml":
                cod = (b.get("codigo") or "").strip()
                if not cod:
                    E.append(f"{donde}: the uml block needs \"codigo\" (Mermaid)")
                elif not cod.split()[0] in UML_INICIO:
                    E.append(f"{donde}: \"codigo\" must start with a Mermaid diagram type ({', '.join(UML_INICIO[:9])}…), not with \"{cod.split()[0]}\"")
                if not b.get("diagrama"):
                    W.append(f"{donde}: set \"diagrama\" (classes, sequence, use cases, states, activity, components, deployment)")
            if t == "mapa":
                for n in b.get("nodos", []):
                    if n.get("tipo") and n["tipo"] not in NODOS:
                        W.append(f"{donde}: unknown node type \"{n['tipo']}\" (network: {', '.join(sorted(NODOS_RED))})")
                for e in b.get("enlaces", []):
                    if e.get("medio") and e["medio"] not in MEDIOS:
                        W.append(f"{donde}: unknown medium \"{e['medio']}\" ({', '.join(sorted(MEDIOS))})")
                pares = {frozenset((e.get("de"), e.get("a"))) for e in b.get("enlaces", [])}
                for f in b.get("flujos", []):
                    ruta = f.get("ruta", [])
                    for x, y in zip(ruta, ruta[1:]):
                        if frozenset((x, y)) not in pares:
                            E.append(f"{donde}: flow \"{f.get('nombre')}\": no edge between \"{x}\" and \"{y}\"")
                nid = [n["id"] for n in b.get("nodos", [])]
                if len(nid) != len(set(nid)):
                    E.append(f"{donde}: duplicate node ids")
                for e in b.get("enlaces", []):
                    for k in ("de", "a"):
                        if e.get(k) not in nid:
                            E.append(f"{donde}: edge to a non-existent node \"{e.get(k)}\"")
                for n in b.get("nodos", []):
                    if "col" not in n or "fila" not in n:
                        E.append(f"{donde}: node \"{n.get('id')}\" needs col and fila")
                    rutas += n.get("archivos", [])
                # two nodes may share a cell if they are never visible in the same stage (solo_etapas, desde_etapa, ocultar);
                # with per-stage "cambios" positions change: join_map.py does that check stage by stage
                ets = (b.get("evolucion") or {}).get("etapas", [])
                if not any(e.get("cambios") for e in ets):
                    def ve(n, i):
                        return not ((n.get("desde_etapa") is not None and i < n["desde_etapa"]) or (n.get("solo_etapas") is not None and i not in n["solo_etapas"])
                                    or n.get("id") in (ets[i].get("ocultar") or []))
                    for i in range(max(1, len(ets))):
                        pos = [(n.get("col"), n.get("fila")) for n in b.get("nodos", []) if not ets or ve(n, i)]
                        for p in set(x for x in pos if pos.count(x) > 1):
                            E.append(f"{donde}: two nodes in the same cell {p}" + (f" at stage {ets[i].get('corto', i)}" if ets else ""))
                if not b.get("id"):
                    W.append(f"{donde}: the map has no id (a walkthrough will not be able to use it)")
                n_etq = sum(1 for e in b.get("enlaces", []) if e.get("etiqueta"))
                if n_etq > 15:
                    W.append(f"{donde}: {n_etq} labeled links (max. 15): the labels cross; split into one map "
                             "context map and a detail map, or leave the secondary edges unlabeled")
            elif t == "recorrido":
                m = mapas.get(b.get("mapa"))
                if not m:
                    E.append(f"{donde}: map \"{b.get('mapa')}\" does not exist"); continue
                nid = {n["id"] for n in m.get("nodos", [])}
                par = {(e["de"], e["a"]) for e in m.get("enlaces", [])}
                for k, p in enumerate(b.get("pasos", [])):
                    for x in ("de", "a"):
                        if p.get(x) and p[x] not in nid:
                            E.append(f"{donde} step {k + 1}: non-existent node \"{p[x]}\"")
                    if p.get("de") and p.get("a") and (p["de"], p["a"]) not in par and (p["a"], p["de"]) not in par:
                        W.append(f"{donde} step {k + 1}: no edge {p['de']} → {p['a']} in the map (only the node will be highlighted)")
                    if p.get("codigo", {}).get("archivo"):
                        rutas.append(p["codigo"]["archivo"])
                    if evidencia is not None and p.get("payload") is not None \
                            and "simplificado" not in (p.get("payload_titulo") or "").lower():
                        faltan = [v for v in valores(p["payload"]) if not en_evidencia(v, evidencia)]
                        if faltan:
                            W.append(f"{donde} step {k + 1}: the payload carries values that are not in the evidence "
                                     f"({', '.join(map(str, faltan[:4]))}): copy it from a real capture or mark "
                                     "\"simplified\" in payload_titulo")
            elif t == "entidades":
                tid = {x["id"] for x in b.get("tablas", [])}
                campos = {(x["id"], c["n"]) for x in b.get("tablas", []) for c in x.get("campos", [])}
                for r in b.get("relaciones", []):
                    for k in ("de", "a"):
                        if r.get(k) not in tid:
                            E.append(f"{donde}: relation to a non-existent table \"{r.get(k)}\"")
                for x in b.get("tablas", []):
                    for c in x.get("campos", []):
                        if c.get("ref"):
                            tt, _, cc = c["ref"].partition(".")
                            if (tt, cc) not in campos:
                                W.append(f"{donde}: {x['id']}.{c['n']} references {c['ref']}, which is not drawn")
            elif t == "estados":
                eid = {x["id"] for x in b.get("estados", [])}
                tr = {(x["de"], x["a"]) for x in b.get("transiciones", [])}
                for x in b.get("transiciones", []):
                    for k in ("de", "a"):
                        if x.get(k) not in eid:
                            E.append(f"{donde}: transition with a non-existent state \"{x.get(k)}\"")
                for esc in b.get("escenarios", []):
                    ps = [p if isinstance(p, str) else p.get("estado") for p in esc.get("pasos", [])]
                    for p in ps:
                        if p not in eid:
                            E.append(f"{donde}: scenario \"{esc.get('titulo')}\" uses a non-existent state \"{p}\"")
                    for u, v in zip(ps, ps[1:]):
                        if (u, v) not in tr:
                            W.append(f"{donde}: scenario \"{esc.get('titulo')}\" jumps {u} → {v} with no transition")
            elif t == "vlsm":
                try:
                    vlsm(b["base"], b["subredes"])
                except (KeyError, ValueError) as e:
                    E.append(f"{donde}: {e}")
            elif t == "cobertura":
                for r in b.get("requerimientos", []):
                    if not r.get("categoria", "").startswith(CATEGORIAS):
                        W.append(f"{donde}: {r.get('r')} with category \"{r.get('categoria')}\" (use {', '.join(CATEGORIAS)})")
            elif t == "tarjetas":
                rutas += [x["donde"] for x in b.get("items", []) if x.get("donde")]
            elif t == "codigo" and b.get("archivo"):
                rutas.append(b["archivo"])

    try:
        indice = json.loads(INDEX.read_text(encoding="utf-8"))
        data["videos_por_curso"] = {c: len(v) for c, v in indice.items()}
        usados = {r.get("curso") for r in data.get("trazabilidad", [])}
        faltan = [c for c in indice if c not in usados]
        if faltan and data.get("perfil") != "arquitectura":   # in an architecture-only HTML the courses used are cited, not all 28
            W.append("Cursos sin trazabilidad: " + "; ".join(faltan))
        for r in data.get("trazabilidad", []):
            c, v = r.get("curso"), r.get("video")
            if c not in indice:
                W.append(f"Unknown course in the traceability: {c!r}")
            elif v and v not in indice[c] and r.get("tipo") != "no aplica":
                W.append(f"Unknown video in {c!r}: {v!r}")
            rutas.append(r.get("aplicado_en", ""))
    except FileNotFoundError:
        pass

    if a.root:
        for ruta in rutas:
            for x in re.split(r"[,·]\s*", str(ruta)):
                x = x.strip().strip("`").split(":")[0].strip()
                if x and ("/" in x or "." in x) and not x.startswith(("http", "/api", "—")) and " " not in x \
                        and not (Path(a.root) / x).exists():
                    W.append(f"Does not exist in the MVP: {x}")
        sec_p = next((sp for sp in secs if sp.get("id") == "puertos"), None)
        if sec_p:
            texto_p = json.dumps(sec_p, ensure_ascii=False)
            if "](http" not in texto_p:
                W.append("ports: URLs opened in the browser go as links: [`http://localhost:PORT/path`](http://localhost:PORT/path)")
            if not re.search(r"(?i)clave|contraseña|usuario|password|user", texto_p):
                W.append("ports: missing the access details (demo users with their password 123456, what is public)")
            for n, srv in puertos_compose(a.root).items():
                if not re.search(rf"(?<!\d){n}(?!\d)", texto_p):
                    W.append(f"ports: port {n} of service \"{srv}\" (docker-compose) does not appear in the \"ports\" section")

    # mandatory diagrams: UML by type and a physical network topology with equipment and flows
    tipos_uml = {(b.get("diagrama") or "").lower() for sx in secs for b in sx.get("bloques", []) if b.get("tipo") == "uml"}
    red_fisica = any(b.get("tipo") == "mapa" and ((any(n.get("tipo") in NODOS_RED for n in b.get("nodos", [])) and b.get("flujos"))
                     or (any(z.get("equipos") for z in b.get("zonas", [])) and b.get("enlaces_fisicos")))
                     for sx in secs for b in sx.get("bloques", []))   # its own physical topology, or map layers flipped to their equipment
    for clave, sec, que in DIAGRAMAS:
        if clave == "red fisica":
            if not red_fisica and data.get("perfil") != "arquitectura":   # the physical network is only required if the case has one
                W.append(f"Missing the diagram of {que} (section \"{sec}\": map with router/switch/firewall nodes… and \"flujos\")")
        elif clave.split()[1] not in tipos_uml:
            W.append(f"Missing the UML diagram of {que} (section \"{sec}\": uml block with \"diagrama\": \"{clave.split()[1]}\")")
    if E:
        print("ERRORS:\n- " + "\n- ".join(E)); sys.exit(1)
    plantilla = Path(a.template) if a.template else (base / "template.html" if (base / "template.html").exists() else PLANTILLA)
    html = plantilla.read_text(encoding="utf-8")
    cab, js = [], []
    for x in exts:
        if x.get("cdn"):
            if not re.match(r"https://(cdnjs\.cloudflare\.com|cdn\.jsdelivr\.net/npm|unpkg\.com)/", x["cdn"]):
                E.append(f"cdn extension not allowed: {x['cdn']} (use cdnjs, jsdelivr or unpkg with an exact version)")
            cab.append(f'<script src="{x["cdn"]}"></script>')
        if x.get("css"):
            cab.append("<style>" + (base / x["css"]).read_text(encoding="utf-8") + "</style>")
        if x.get("js"):
            js.append(f"/* extension {x['js']} */\ntry {{\n" + (base / x["js"]).read_text(encoding="utf-8") + f"\n}} catch (e) {{ errores.push('extension {x['js']}: ' + e.message); }}")
    if E:
        print("ERRORS:\n- " + "\n- ".join(E)); sys.exit(1)
    html = html.replace("<!--__EXT_HEAD__-->", "\n".join(cab)).replace("/*__EXT_JS__*/", "\n".join(js).replace("</script", "<\\/script"))
    if a.artifact:
        html = re.sub(r"<!--doc:inicio-->.*?<!--doc:fin-->", "", html, flags=re.S)
    else:
        html = html.replace("<!--doc:inicio-->", "").replace("<!--doc:fin-->", "")
    titulo = (data.get("marca") or data.get("titulo") or "MVP").replace("<", "&lt;")
    datos = json.dumps(data, ensure_ascii=False)
    # {{secret:VALUE}}: demo credentials. They are visible in the local HTML; with --artifact (which is shared) they are hidden.
    datos = re.sub(r"\{\{secret:([^}]*)\}\}", (lambda m: "•••• (ver .env)") if a.artifact else (lambda m: m.group(1)), datos)
    usa_uml = any(b.get("tipo") == "uml" for sx in secs for b in sx.get("bloques", []))
    html = html.replace("<!--__MERMAID__-->", f"<script>{MERMAID.read_text(encoding='utf-8')}</script>" if usa_uml and MERMAID.exists() else "")
    html = html.replace("__TITULO__", titulo).replace("/*__DATA__*/", datos.replace("</", "<\\/"))
    Path(a.output).parent.mkdir(parents=True, exist_ok=True)
    Path(a.output).write_text(html, encoding="utf-8")
    nb = sum(len(s.get("bloques", [])) for s in secs)
    print(f"OK: {a.output} ({len(secs)} sections, {nb} blocks{', artifact mode' if a.artifact else ''})")
    for w in dict.fromkeys(W):
        print("WARNING:", w)


if __name__ == "__main__":
    main()
