#!/usr/bin/env python3
"""Une los fragmentos del mapa de arquitectura y valida que todo cuadre.

Uso:
  python3 -I unir_mapa.py DIR [--seccion secciones/20-arquitectura.json] [--partir MAPA.json]

DIR es la carpeta del HTML (la que tiene contenido.json). Los fragmentos viven en DIR/mapa/*.json y se
aplican en orden de nombre (00-base.json primero). Cada fragmento es un mapa parcial:

  {"_parte": "datos", "nodos": [{"id": "db", "modelo": "relevo"}], "modelos": {...}}

Reglas de unión:
  - objetos: se unen campo por campo (recursivo);
  - listas de elementos con clave (nodos por id, zonas y fronteras por titulo, etapas por corto, enlaces por de→a,
    acuerdos por titulo, tablas por id, …): el elemento con la misma clave se completa; uno nuevo se agrega al final;
    {"id": "x", "_borrar": true} lo quita;
  - otras listas: se concatenan sin duplicados;
  - un valor simple distinto al anterior gana el último fragmento y se avisa («conflicto»).

00-base.json lleva además "_seccion" ({orden, id, nav, titulo, lead}) y "_bloques_despues" (bloques que van
debajo del mapa en la misma sección; normalmente ninguno).

Escribe DIR/secciones/20-arquitectura.json (o --seccion) y sale con código 1 si hay errores.
--partir MAPA.json hace lo inverso con un mapa ya armado (para estudiar el ejemplo): escribe sus fragmentos en DIR/mapa.
"""
import argparse, copy, json, sys
from pathlib import Path

CLAVES = {"nodos": "id", "zonas": "titulo", "fronteras": "titulo", "etapas": "corto", "enlaces": ("de", "a"),
          "enlaces_fisicos": ("de", "a"), "flujos_fisicos": "nombre", "acuerdos": "titulo", "tablas": "id",
          "relaciones": ("de", "a"), "grupos": "id", "equipos": "id", "seguridad": "t", "patrones": "nombre",
          "subredes": "nombre", "flujos": "titulo", "indices": "id", "migra": ("de", "a"), "problemas": ("n", "nodo")}
TIPOS_NODO = {"servicio", "bd", "cliente", "dispositivo", "externo", "cola", "estado", "red", "router", "switch", "switch3",
              "firewall", "servidor", "ap", "internet", "nube", "pc", "pos", "iot", "balanceador", "camara", "impresora",
              "nas", "telefono", "usuario"}
avisos, errores = [], []


def clave(lista, item):
    k = CLAVES.get(lista)
    if not k or not isinstance(item, dict):
        return None
    if isinstance(k, tuple):
        return tuple(item.get(x) for x in k) if all(x in item for x in k) else None
    return item.get(k, item.get("id"))


def unir(a, b, ruta, origen):
    if isinstance(a, dict) and isinstance(b, dict):
        for k, v in b.items():
            if k.startswith("_") and k not in ("_borrar",):
                continue
            a[k] = unir(a[k], v, f"{ruta}.{k}", origen) if k in a else copy.deepcopy(v)
        return a
    if isinstance(a, list) and isinstance(b, list):
        nombre = ruta.rsplit(".", 1)[-1].split("[")[0]
        if CLAVES.get(nombre) and all(isinstance(x, dict) for x in a + b):
            idx = {clave(nombre, x): i for i, x in enumerate(a) if clave(nombre, x) is not None}
            for x in b:
                c = clave(nombre, x)
                if c is not None and c in idx:
                    if x.get("_borrar"):
                        a[idx[c]] = None
                    else:
                        unir(a[idx[c]], x, f"{ruta}[{c}]", origen)
                elif not x.get("_borrar"):
                    a.append(copy.deepcopy(x))
                    if c is not None:
                        idx[c] = len(a) - 1
            return [x for x in a if x is not None]
        return a + [copy.deepcopy(x) for x in b if x not in a]
    if a != b:
        avisos.append(f"conflicto en {ruta}: {json.dumps(a, ensure_ascii=False)[:60]} → {json.dumps(b, ensure_ascii=False)[:60]} ({origen})")
    return copy.deepcopy(b)


def clave_z(z):
    return z.get("_k", z.get("id", z.get("titulo")))


def mezclar(a, p):
    if p is None:
        return None
    if not isinstance(p, dict) or not isinstance(a, dict):
        return copy.deepcopy(p)
    o = dict(a)
    for k, v in p.items():
        o[k] = mezclar(o[k], v) if k in o else copy.deepcopy(v)
    return o


def spec_en_fase(m, i):
    """La misma semántica que la plantilla: base + "cambios" de las etapas 0..i (null quita, clave nueva agrega, objetos se mezclan)."""
    etapas = (m.get("evolucion") or {}).get("etapas", [])
    s = copy.deepcopy(m)
    s["zonas"] = [dict(z, _k=clave_z(z)) for z in s.get("zonas", [])]
    s["fronteras"] = [dict(f, _k=clave_z(f)) for f in s.get("fronteras", [])]

    def por_clave(lista, cambios, clave, nuevo):
        L = list(lista)
        for k, p in (cambios or {}).items():
            j = next((q for q, x in enumerate(L) if clave(x) == k), None)
            if p is None:
                if j is not None:
                    L.pop(j)
            elif j is not None:
                L[j] = mezclar(L[j], p)
            else:
                L.append(nuevo(k, p))
        return L
    for E in etapas[:i + 1]:
        c = E.get("cambios")
        if not c:
            continue
        s.update(c.get("mapa", {}))
        s["nodos"] = por_clave(s.get("nodos", []), c.get("nodos"), lambda n: n.get("id"), lambda k, p: {"id": k, **copy.deepcopy(p)})
        s["zonas"] = por_clave(s["zonas"], c.get("zonas"), clave_z, lambda k, p: {"titulo": k, "_k": k, **copy.deepcopy(p)})
        s["fronteras"] = por_clave(s["fronteras"], c.get("fronteras"), clave_z, lambda k, p: {"titulo": k, "_k": k, **copy.deepcopy(p)})
        s["enlaces"] = por_clave(s.get("enlaces", []), c.get("enlaces"), lambda e: f"{e.get('de')}>{e.get('a')}",
                                 lambda k, p: {"de": k.split(">")[0], "a": k.split(">")[1], **copy.deepcopy(p)})
        if c.get("modelos"):
            s["modelos"] = mezclar(s.get("modelos") or {}, c["modelos"])
        for k in ("vlsm", "acl", "redes_docker", "enlaces_fisicos", "flujos_fisicos", "frontera", "glosario"):
            if k in c:
                s[k] = mezclar(s.get(k), c[k])
    ids = {n.get("id") for n in s.get("nodos", [])}
    quitados = [e for e in s.get("enlaces", []) if e.get("de") not in ids or e.get("a") not in ids]
    s["enlaces"] = [e for e in s.get("enlaces", []) if e not in quitados]
    return s, quitados


def visible(n, i, etapas, tipo="nodo"):
    if not etapas:
        return True
    if n.get("desde_etapa") is not None and i < n["desde_etapa"]:
        return False
    if n.get("solo_etapas") is not None and i not in n["solo_etapas"]:
        return False
    E = etapas[i]
    if tipo == "nodo":
        return n.get("id") not in (E.get("ocultar") or [])
    if tipo == "frontera":
        return n.get("titulo") not in (E.get("ocultar_fronteras") or [])
    if tipo == "flujo":
        return True
    return n.get("titulo") not in (E.get("ocultar_zonas") or [])


def validar(m):
    etapas = (m.get("evolucion") or {}).get("etapas", [])
    cortos = {e.get("corto") for e in etapas} | {str(i) for i in range(len(etapas))}
    hay_cambios = any(E.get("cambios") for E in etapas)
    for E in etapas:
        for k in (E.get("cambios") or {}):
            if k not in ("nodos", "zonas", "fronteras", "enlaces", "modelos", "mapa", "vlsm", "acl", "redes_docker", "enlaces_fisicos", "flujos_fisicos", "frontera", "glosario"):
                errores.append(f"etapa {E.get('corto')}: «cambios.{k}» no existe (nodos, zonas, fronteras, enlaces, modelos, mapa, vlsm, acl, …)")
    fases = [spec_en_fase(m, i) for i in range(len(etapas))] if hay_cambios else [(m, [])] * max(1, len(etapas))
    ids_todos = set()
    for i, (s, quitados) in enumerate(fases):
        et = f"[{etapas[i].get('corto', i)}] " if hay_cambios and etapas else ""
        for e in quitados:
            avisos.append(f"{et}el enlace {e.get('de')}→{e.get('a')} se quita porque uno de sus extremos ya no existe")
        ids_todos |= {n.get("id") for n in s.get("nodos", [])}
        validar_estructura(s, et, cortos, etapas, i if etapas else None)
        if etapas:   # una migración solo se dibuja si sus dos extremos se ven en esa fase
            vis_i = {n.get("id") for n in s.get("nodos", []) if visible(n, i, etapas)}
            for mg in etapas[i].get("migra", []) or []:
                falta = [x for x in (mg.get("de"), mg.get("a")) if x not in vis_i]
                if falta:
                    avisos.append(f"[{etapas[i].get('corto', i)}] la migración {mg.get('de')}→{mg.get('a')} no se dibuja: «{falta[0]}» no se ve en esa fase (retíralo en la fase siguiente)")
    for j, E in enumerate(etapas):   # un enlace de «cambios» hacia algo que no existe en ninguna fase es casi siempre un error de tipeo
        for k, p in ((E.get("cambios") or {}).get("enlaces") or {}).items():
            if ">" not in k:
                errores.append(f"etapa {E.get('corto', j)}: cambios.enlaces «{k}» debe ser «de>a»"); continue
            for x in k.split(">", 1):
                if x not in ids_todos:
                    errores.append(f"etapa {E.get('corto', j)}: cambios.enlaces «{k}»: «{x}» no existe en ninguna fase")
    ev = m.get("evolucion") or {}
    for j, E in enumerate(etapas):
        for i in E.get("ocultar", []) or []:
            if i not in ids_todos:
                errores.append(f"etapa {E.get('corto', j)}: ocultar «{i}», que no es un nodo")
        for i in (E.get("sub") or {}):
            if i not in ids_todos:
                errores.append(f"etapa {E.get('corto', j)}: sub de «{i}», que no es un nodo")
        for mg in E.get("migra", []) or []:
            for k in ("de", "a"):
                if mg.get(k) not in ids_todos:
                    errores.append(f"etapa {E.get('corto', j)}: migra {k} «{mg.get(k)}», que no es un nodo")
        for pb in E.get("problemas", []) or []:
            if pb.get("nodo") not in ids_todos:
                errores.append(f"etapa {E.get('corto', j)}: problema {pb.get('n')} en «{pb.get('nodo')}», que no es un nodo")
    for a in ev.get("acuerdos", []) or []:
        for i in a.get("cubre", []):
            if i not in ids_todos:
                errores.append(f"acuerdo «{a.get('titulo')}»: cubre «{i}», que no es un nodo")
        if etapas and len(a.get("estados", [])) != len(etapas):
            errores.append(f"acuerdo «{a.get('titulo')}»: {len(a.get('estados', []))} estados para {len(etapas)} etapas")
        if "ok" in a.get("estados", []) and not a.get("metas") and not a.get("meta"):
            avisos.append(f"acuerdo «{a.get('titulo')}» sin meta")
    if ev.get("nodo_acuerdos") and ev["nodo_acuerdos"] not in ids_todos:
        errores.append(f"evolucion.nodo_acuerdos «{ev['nodo_acuerdos']}» no es un nodo")
    # Frontend y Backend obligatorios, con sus vistas (solo un ejemplo mínimo puede declarar "sin_front_back": "<motivo>")
    todas = [F for s_, _ in fases for F in s_.get("fronteras", []) + ([s_["frontera"]] if s_.get("frontera") else [])]
    def frontera(pref):
        return next((F for F in todas if str(F.get("titulo", "")).lower().startswith(pref)), None)
    for pref, campos, que in () if m.get("sin_front_back") else (("frontend", ("flujos", "pantallas", "casos", "estados"), "lo que usa la gente: flujos, pantallas, casos de uso y los 4 estados"),
                              ("backend", ("endpoints", "secuencia", "capas"), "lo del servidor: endpoints o eventos, secuencia del caso principal y capas")):
        F = frontera(pref)
        if not F:
            errores.append(f"falta la frontera «{pref.capitalize()}» ({que}); es obligatoria en cualquier arquitectura (metodo.md §3)")
        else:
            faltan = [c for c in campos if not F.get(c)]
            if faltan:
                errores.append(f"la frontera «{F.get('titulo')}» no tiene: {', '.join(faltan)} ({que})")
    # vista física obligatoria: cada capa se voltea a sus equipos (salvo "sin_red_fisica" con motivo)
    if not m.get("sin_red_fisica"):
        sin = []
        for i, (s_, _) in enumerate(fases):
            for z in s_.get("zonas", []):
                if not z.get("equipos") and not z.get("sin_equipos") and (not etapas or visible(z, i, etapas, "zona")) and z.get("titulo") not in sin:
                    sin.append(z.get("titulo"))
        if not any(z.get("equipos") for s_, _ in fases for z in s_.get("zonas", [])):
            errores.append("ninguna capa tiene equipos físicos: no hay nada que voltear. La vista física es obligatoria (metodo.md §6); solo se omite con \"sin_red_fisica\": \"<motivo>\" en el mapa")
        elif sin:
            errores.append("capas sin equipos físicos ni motivo: " + ", ".join(sin) + ". Dales sus equipos (en sitio o en la nube) o, si de verdad no aplica (un tercero cuya red no controlas), \"sin_equipos\": \"<motivo>\"")
        if not any(s_.get("enlaces_fisicos") for s_, _ in fases):
            errores.append("sin «enlaces_fisicos»: la vista física necesita los cables o enlaces entre equipos, con su medio")
        if not m.get("vlsm"):
            avisos.append("sin «vlsm»: agrega el plan de direcciones (con supuestos marcados si el caso no da cifras)")
        if not m.get("acl"):
            avisos.append("sin «acl»: agrega las reglas entre redes")
    texto = json.dumps(m, ensure_ascii=False)
    if " Ola " in texto or "«Ola" in texto or '"Ola ' in texto:
        avisos.append("aparece «Ola»: usa «Fase»")


def validar_estructura(m, et, cortos, etapas, i):
    ids = {n.get("id") for n in m.get("nodos", [])}
    zonas = {z.get("titulo") for z in m.get("zonas", [])} | {z.get("_k") for z in m.get("zonas", []) if z.get("_k")}
    modelos = m.get("modelos", {}) or {}
    ancho, alto = m.get("columnas"), m.get("filas")
    pos = {}
    for n in m.get("nodos", []):
        nid = n.get("id")
        if not nid:
            errores.append(f"{et}nodo sin id: {n.get('titulo')}"); continue
        for c in ("titulo", "col", "fila"):
            if c not in n:
                errores.append(f"{et}nodo «{nid}» sin «{c}»")
        if n.get("tipo") and n["tipo"] not in TIPOS_NODO:
            errores.append(f"nodo «{nid}»: tipo desconocido «{n['tipo']}» ({', '.join(sorted(TIPOS_NODO))})")
        if "col" in n and "fila" in n:
            p = (float(n["col"]), float(n["fila"]))
            vis = visible(n, i, etapas) if i is not None else True
            if vis and p in pos:
                errores.append(f"{et}nodos «{pos[p]['id']}» e «{nid}» en la misma celda {p}")
            if vis:
                pos[p] = n
            if (ancho and not (0 <= p[0] < ancho)) or (alto and not (0 <= p[1] < alto)):
                errores.append(f"{et}nodo «{nid}» fuera de la cuadrícula ({p}; columnas {ancho}, filas {alto})")
            if vis and not [z for z in m.get("zonas", []) if en_zona(n, z)]:
                avisos.append(f"{et}nodo «{nid}» no cae en ninguna zona")
        for f in (n.get("fases") or {}):
            if f not in cortos:
                errores.append(f"nodo «{nid}»: «fases» usa la fase «{f}», que no existe")
        if n.get("tipo") in ("externo", "dispositivo", "iot", "pos", "camara") and "simulado" not in n:
            errores.append(f"nodo «{nid}» ({n.get('tipo')}): di si se simula — \"simulado\": true (mock o simulador) o false con su razón")
        revisar_modelo(n, f"{et}nodo «{nid}»", modelos, cortos)
    for z in m.get("zonas", []):
        if "col" not in z or "fila" not in z:
            errores.append(f"{et}zona «{z.get('titulo')}» sin col o fila: si la renombraste con «cambios», los fragmentos deben nombrarla por su título original (o su «id»)")
        revisar_modelo(z, f"{et}zona «{z.get('titulo')}»", modelos, cortos)
        for f in (z.get("fases") or {}):
            if f not in cortos:
                errores.append(f"zona «{z.get('titulo')}»: «fases» usa la fase «{f}», que no existe")
        for fl in z.get("flujos", []) or []:
            if i is None or visible(fl, i, etapas, "flujo"):
                revisar_flujo(fl, ids, m, f"{et}zona «{z.get('titulo')}»")
    for e in m.get("enlaces", []):
        for k in ("de", "a"):
            if e.get(k) not in ids:
                errores.append(f"{et}enlace {e.get('de')}→{e.get('a')}: «{e.get(k)}» no es un nodo")
    vis_ids = {n.get("id") for n in m.get("nodos", []) if i is None or visible(n, i, etapas)}
    for F in m.get("fronteras", []) + ([m["frontera"]] if m.get("frontera") else []):
        if i is not None and not visible(F, i, etapas, "frontera"):
            continue   # una frontera que aún no existe (o ya no) en esta fase no se revisa en ella
        if not F.get("nodos") and not F.get("zonas"):
            errores.append(f"{et}frontera «{F.get('titulo')}» sin «nodos» ni «zonas»: no tiene qué rodear (¿querías completar la frontera principal «frontera»?)")
        miembros = [n for n in m.get("nodos", []) if n.get("id") in (F.get("nodos") or []) and n.get("id") in vis_ids and "col" in n]
        if miembros:   # se dibuja como el rectángulo que encierra a sus miembros: avisa si encierra a otros
            c0, c1 = min(float(n["col"]) for n in miembros), max(float(n["col"]) for n in miembros)
            f0, f1 = min(float(n["fila"]) for n in miembros), max(float(n["fila"]) for n in miembros)
            for n in m.get("nodos", []):
                if n.get("id") in vis_ids and n not in miembros and "col" in n and c0 <= float(n["col"]) <= c1 and f0 <= float(n["fila"]) <= f1:
                    avisos.append(f"{et}frontera «{F.get('titulo')}»: su rectángulo encierra a «{n.get('id')}», que no es miembro (mueve uno de los dos o usa «zonas»)")
        for x in F.get("nodos", []) or []:
            if x not in ids:
                errores.append(f"{et}frontera «{F.get('titulo')}»: nodo «{x}» no existe")
        for t in F.get("zonas", []) or []:
            if t not in zonas:
                errores.append(f"{et}frontera «{F.get('titulo')}»: zona «{t}» no existe en esta fase (usa su título original o el actual)")
        for fl in F.get("flujos", []) or []:
            if i is None or visible(fl, i, etapas, "flujo"):
                revisar_flujo(fl, ids, m, f"{et}frontera «{F.get('titulo')}»")


def etapas_disjuntas(n1, n2, etapas):
    if not etapas:
        return False
    def vis(n, i):
        if n.get("desde_etapa") is not None and i < n["desde_etapa"]:
            return False
        if n.get("solo_etapas") is not None and i not in n["solo_etapas"]:
            return False
        return n.get("id") not in (etapas[i].get("ocultar") or [])
    return not any(vis(n1, i) and vis(n2, i) for i in range(len(etapas)))


def en_zona(n, z):
    c = z.get("col"); f = z.get("fila")
    c0, c1 = (c[0], c[-1]) if isinstance(c, list) else (c, c)
    f0, f1 = (f[0], f[-1]) if isinstance(f, list) else (f, f)
    try:
        return float(c0) <= float(n["col"]) <= float(c1) and float(f0) <= float(n["fila"]) <= float(f1)
    except (TypeError, ValueError, KeyError):
        return False


def revisar_modelo(o, quien, modelos, cortos):
    specs = [o.get("modelo")] + list((o.get("modelo_fases") or {}).values())
    for f in (o.get("modelo_fases") or {}):
        if f not in cortos:
            errores.append(f"{quien}: modelo_fases usa la fase «{f}», que no existe")
    for s in specs:
        if s is None:
            continue
        if isinstance(s, str):
            if s not in modelos:
                errores.append(f"{quien}: modelo «{s}» no está en «modelos»")
        elif isinstance(s, dict):
            base = modelos.get(s.get("de"))
            if base is None:
                errores.append(f"{quien}: recorte de «{s.get('de')}», que no está en «modelos»")
                continue
            grupos = {g.get("id") for g in base.get("grupos", [])}
            tablas = {t.get("id") for t in base.get("tablas", [])}
            for g in s.get("grupos", []):
                if g not in grupos:
                    errores.append(f"{quien}: recorte con el área «{g}», que no existe en «{s.get('de')}»")
            for t in s.get("tablas", []):
                if t not in tablas:
                    errores.append(f"{quien}: recorte con la tabla «{t}», que no existe en «{s.get('de')}»")


def revisar_flujo(fl, ids, m, donde):
    aristas = {(e.get("de"), e.get("a")) for e in m.get("enlaces", [])}
    for j, p in enumerate(fl.get("pasos", [])):
        r = p.get("ruta", []) or []
        for i in r:
            if i not in ids:
                errores.append(f"{donde}, flujo «{fl.get('titulo')}», paso {j + 1}: «{i}» no es un nodo")
        for x, y in zip(r, r[1:]):
            if (x, y) not in aristas and (y, x) not in aristas:
                avisos.append(f"{donde}, flujo «{fl.get('titulo')}», paso {j + 1}: no hay enlace entre «{x}» y «{y}» (la animación salta ese tramo)")
        for k in ("desde", "vuelve"):
            if p.get(k) is not None and not (0 <= p[k] < len(fl.get("pasos", []))):
                errores.append(f"{donde}, flujo «{fl.get('titulo')}», paso {j + 1}: «{k}» apunta a un paso que no existe")


PARTES = {  # qué campos van en cada fragmento al partir un mapa armado
    "10-datos": {"raiz": ["modelos"], "nodos": ["modelo", "modelo_fases"], "zonas": ["modelo", "modelo_fases"], "fronteras": []},
    "20-flujos": {"raiz": [], "nodos": [], "zonas": ["flujos"],
                  "fronteras": ["flujos", "casos", "casos_rel", "pantallas", "estados", "endpoints", "secuencia", "capas"]},
    "30-seguridad-red": {"raiz": ["vlsm", "acl", "redes_docker", "enlaces_fisicos", "flujos_fisicos"],
                         "nodos": ["contenedor", "continuidad", "simulacion"],
                         "zonas": ["seguridad", "equipos", "subredes", "continuidad"], "fronteras": ["seguridad", "extras", "cruces"]},
    "40-patrones-acuerdos": {"raiz": ["glosario"], "nodos": ["patrones"], "zonas": [], "fronteras": [], "evolucion": ["acuerdos", "nodo_acuerdos"]},
}


def partir(mapa, destino):
    m = copy.deepcopy(mapa)
    destino.mkdir(parents=True, exist_ok=True)
    for nombre, P in PARTES.items():
        frag = {"_parte": nombre.split("-", 1)[1]}
        for k in P["raiz"]:
            if k in m:
                frag[k] = m.pop(k)
        for lista, campo_clave in (("nodos", "id"), ("zonas", "titulo"), ("fronteras", "titulo")):
            items = []
            for x in m.get(lista, []):
                sub = {k: x.pop(k) for k in P.get(lista, []) if k in x}
                if sub:
                    items.append({campo_clave: x[campo_clave], **sub})
            if items:
                frag[lista] = items
        if P.get("evolucion") and m.get("evolucion"):
            ev = {k: m["evolucion"].pop(k) for k in P["evolucion"] if k in m["evolucion"]}
            if ev:
                frag["evolucion"] = ev
        (destino / f"{nombre}.json").write_text(json.dumps(frag, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    m["_parte"] = "base"
    (destino / "00-base.json").write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir"); ap.add_argument("--seccion", default="secciones/20-arquitectura.json"); ap.add_argument("--partir")
    a = ap.parse_args()
    base = Path(a.dir)
    if a.partir:
        sec = json.loads(Path(a.partir).read_text(encoding="utf-8"))
        bloques = sec.get("bloques", [sec])
        mapa = next(b for b in bloques if b.get("tipo") == "mapa")
        partir(mapa, base / "mapa")
        meta = {k: sec[k] for k in ("orden", "id", "nav", "titulo", "lead") if k in sec}
        b0 = json.loads((base / "mapa" / "00-base.json").read_text(encoding="utf-8"))
        b0 = {"_parte": "base", "_seccion": meta, "_bloques_despues": [b for b in bloques if b is not mapa], **{k: v for k, v in b0.items() if k != "_parte"}}
        (base / "mapa" / "00-base.json").write_text(json.dumps(b0, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        print(f"OK: fragmentos en {base / 'mapa'}"); return
    frags = sorted((base / "mapa").glob("*.json"))
    if not frags:
        sys.exit(f"No hay fragmentos en {base / 'mapa'}")
    mapa, seccion, despues = {}, {"orden": 20, "id": "arquitectura", "nav": "Arquitectura", "titulo": "Arquitectura"}, []
    for f in frags:
        try:
            d = json.loads(f.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            errores.append(f"{f.name}: JSON inválido ({e})"); continue
        seccion.update(d.get("_seccion", {}))
        despues += d.get("_bloques_despues", [])
        mapa = unir(mapa, d, "mapa", f.name) if mapa else {k: v for k, v in copy.deepcopy(d).items() if not k.startswith("_")}
    mapa.setdefault("tipo", "mapa"); mapa.setdefault("id", "arq"); mapa.setdefault("interaccion", "detalle")
    # la Solución: idea corta + partes claras, cada problema resuelto por alguna parte
    fv, fp = base / "secciones" / "00-valor.json", base / "secciones" / "-5-problemas.json"
    if fv.exists():
        v = next((x for x in json.loads(fv.read_text(encoding="utf-8")).get("bloques", []) if x.get("tipo") == "valor"), {})
        partes = v.get("partes") or []
        if len(partes) < 4:
            errores.append("la Solución necesita «partes» (4 a 7, cada una con titulo, md y resuelve): un párrafo solo no se entiende (principios-html.md)")
        if len(v.get("texto", "")) > 420:
            errores.append("el «texto» de la Solución es muy largo: deja la idea en una o dos frases y pasa el detalle a «partes»")
        if fp.exists() and partes:
            n = len(next((x for x in json.loads(fp.read_text(encoding="utf-8")).get("bloques", []) if x.get("tipo") == "puntos"), {}).get("items", []))
            cubiertos = {k for x in partes for k in x.get("resuelve", [])}
            sin = [str(k) for k in range(1, n + 1) if k not in cubiertos]
            if sin:
                errores.append("problemas que ninguna parte de la Solución resuelve: " + ", ".join(sin))
    if any(b.get("tipo") == "fases" for b in despues):
        errores.append("el bloque «fases» (tabla de fases) no va en el HTML: es redundante con «Cómo cambia por fase» del detalle; quítalo de _bloques_despues")
    validar(mapa)
    out = base / a.seccion
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({**seccion, "bloques": [mapa] + despues}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    ev = mapa.get("evolucion") or {}
    print(f"OK: {out} · {len(frags)} fragmentos · {len(mapa.get('zonas', []))} capas · {len(mapa.get('nodos', []))} componentes · "
          f"{len(mapa.get('enlaces', []))} enlaces · {len(ev.get('etapas', []))} fases · {len(mapa.get('modelos', {}) or {})} modelos")
    for w in dict.fromkeys(avisos):
        print("AVISO:", w)
    if errores:
        print("ERRORES:\n- " + "\n- ".join(dict.fromkeys(errores))); sys.exit(1)


if __name__ == "__main__":
    main()
