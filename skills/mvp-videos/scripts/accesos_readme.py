#!/usr/bin/env python3
"""Escribe en el README la sección «Cómo entrar: puertos, URLs y credenciales» a partir de lo que de
verdad corre, para que nunca quede desactualizada.

Uso: python3 -I accesos_readme.py OUT [--proyecto NOMBRE_COMPOSE] [--usuarios OUT/usuarios-demo.json] [--solo-mostrar]

Lee:
- `docker compose config` y `docker compose ps`: servicios, puerto publicado en el host, puerto interno y redes;
- las variables de cada servicio: usuarios y claves de BD, Grafana, RabbitMQ, MinIO, Mongo… (las claves de
  personas de la demo son 123456 y se muestran; los secretos de máquina —JWT, tokens— solo se nombran);
- las rutas `location` de Nginx (infra/nginx/*.conf o nginx/*.conf) y prueba cada URL con curl;
- `usuarios-demo.json` ([{"usuario", "rol", "puede"}]) si existe, para la tabla de usuarios.
Reemplaza el bloque entre `<!-- accesos:inicio -->` y `<!-- accesos:fin -->` (o lo inserta después del
título del README).
"""
import json, re, subprocess, sys, urllib.request, urllib.error
from pathlib import Path

PUERTOS_IMAGEN = {"postgres": 5432, "mysql": 3306, "mariadb": 3306, "mongo": 27017, "redis": 6379, "mosquitto": 1883,
                  "eclipse-mosquitto": 1883, "rabbitmq": 5672, "grafana": 3000, "prometheus": 9090, "nginx": 80, "minio": 9000}
SECRETOS_MAQUINA = re.compile(r"(JWT|TOKEN|SECRET|SECRETO|API_KEY|CLAVE_FIRMA|SALT)", re.I)
PARES = [  # (variable de usuario, variable de clave, qué es)
    ("POSTGRES_USER", "POSTGRES_PASSWORD", "PostgreSQL"), ("MYSQL_USER", "MYSQL_PASSWORD", "MySQL"),
    ("GF_SECURITY_ADMIN_USER", "GF_SECURITY_ADMIN_PASSWORD", "Grafana"), ("RABBITMQ_DEFAULT_USER", "RABBITMQ_DEFAULT_PASS", "RabbitMQ"),
    ("MINIO_ROOT_USER", "MINIO_ROOT_PASSWORD", "MinIO"), ("MONGO_INITDB_ROOT_USERNAME", "MONGO_INITDB_ROOT_PASSWORD", "MongoDB"),
    ("PGUSER", "PGPASSWORD", "PostgreSQL (cliente)"), ("MQTT_USER", "MQTT_PASSWORD", "MQTT")]


def sh(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60)
    return r.stdout if r.returncode == 0 else ""


def estado(url):
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=4) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None


def rutas_nginx(out: Path):
    confs = [p for d in ("infra/nginx", "nginx", "infra") for p in (out / d).glob("*.conf")] if out.exists() else []
    rutas, vars_ = [], {}
    for c in confs:
        t = c.read_text(encoding="utf-8", errors="ignore")
        vars_.update(dict(re.findall(r"set\s+\$(\w+)\s+([^;\s]+);", t)))
        for m in re.finditer(r"location\s+(=\s*|\^~\s*)?(/[^\s{]*)\s*\{(.*?)\}", t, re.S):
            ruta, cuerpo = m.group(2), m.group(3)
            pp = re.search(r"proxy_pass\s+([^;]+);", cuerpo)
            destino = pp.group(1).strip() if pp else ("estáticos" if re.search(r"\b(root|try_files)\b", cuerpo) else "")
            destino = re.sub(r"\$(\w+)", lambda v: vars_.get(v.group(1), v.group(0)), destino)
            if destino and "return" not in cuerpo.split("proxy_pass")[0][:0]:
                rutas.append((ruta, re.sub(r"^https?://", "", destino).rstrip("/")))
    vistas, out_ = set(), []
    for r in rutas:
        if r[0] not in vistas:
            vistas.add(r[0]); out_.append(r)
    return out_


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    proyecto = arg("--proyecto")
    base = ["docker", "compose"] + (["-p", proyecto] if proyecto else [])
    cfg = json.loads(sh(base + ["config", "--format", "json"], out) or "{}")
    if not cfg.get("services"):
        sys.exit("No pude leer docker compose config en " + str(out))
    ps = {}
    for l in sh(base + ["ps", "--format", "json"], out).splitlines():
        try:
            j = json.loads(l); ps[j["Service"]] = j
        except (ValueError, KeyError):
            pass
    host_port = None
    filas, creds, maquina = [], [], set()
    for nombre, s in cfg["services"].items():
        pub = [(p.get("published"), p.get("target")) for p in (s.get("ports") or [])]
        internos = sorted({p.get("TargetPort") for p in ps.get(nombre, {}).get("Publishers", []) if p.get("TargetPort")} | {t for _, t in pub if t})
        if not internos:
            img = (s.get("image") or "").split("/")[-1].split(":")[0]
            internos = [v for k, v in PUERTOS_IMAGEN.items() if img.startswith(k)][:1]
        publicados = [str(p) for p, _ in pub if p]
        if publicados and not host_port:
            host_port = publicados[0]
        estado_c = ps.get(nombre, {}).get("Health") or ps.get(nombre, {}).get("State") or "detenido"
        filas.append((nombre, ", ".join(publicados) or "—", ", ".join(map(str, internos)) or "—", ", ".join((s.get("networks") or {}).keys()), estado_c))
        env = s.get("environment") or {}
        for u, c, que in PARES:
            if c in env or u in env:
                creds.append((f"{que} · `{nombre}`", env.get(u, "—"), env.get(c, "—")))
        for k, v in env.items():
            if SECRETOS_MAQUINA.search(k):
                maquina.add(k)
            m = re.match(r"^(postgres(?:ql)?|mysql|mongodb|amqp|redis)://([^:/@]+):([^@]+)@([^/]+)", str(v or ""))
            if m and (f"{m.group(1)}", m.group(2), m.group(3)) not in [(a.split(' ')[0].lower(), b, c) for a, b, c in creds]:
                creds.append((f"{ {'postgres': 'PostgreSQL', 'postgresql': 'PostgreSQL', 'mysql': 'MySQL', 'mongodb': 'MongoDB', 'amqp': 'RabbitMQ', 'redis': 'Redis'}[m.group(1)]} · usa `{nombre}` ({k})", m.group(2), m.group(3)))
    h = f"http://localhost:{host_port}" if host_port else None
    md = ["<!-- accesos:inicio -->", "## Cómo entrar: puertos, URLs y credenciales", "",
          (f"Se levanta con **`./start.sh`** (detener: `./start.sh --detener`). " if (out / "start.sh").exists() else "Se levanta con `make up` (o `docker compose up -d`). ") + (f"**Solo se publica el puerto `{host_port}`** en tu máquina; todo lo demás vive en las redes internas de Docker y se alcanza por Nginx." if host_port else ""), ""]
    rutas = rutas_nginx(out)
    if h and rutas:
        md += ["### URLs", "", "| Ruta | Abrir | Va a | Responde |", "|---|---|---|---|"]
        SIGNIFICA = {200: "✓ abre", 301: "redirige", 302: "redirige", 401: "pide sesión (token)", 403: "pide permiso",
                     404: "prefijo: usa una ruta concreta", 405: "solo POST", 502: "✗ el servicio no responde", 503: "✗ no disponible"}
        for ruta, destino in rutas:
            if re.search(r"/assets/|/static/|/api/live|favicon|salud$|nginx", ruta):
                continue
            url = h + (ruta if ruta.startswith("/") else "/" + ruta)
            e = estado(url)
            md.append(f"| `{ruta}` | [{url}]({url}) | `{destino}` | {SIGNIFICA.get(e, e) if e else '✗ sin respuesta'} |")
        md.append("")
    md += ["### Servicios y puertos", "", "| Servicio | Puerto en tu máquina | Puerto interno | Redes | Estado |", "|---|---|---|---|---|"]
    md += [f"| `{a}` | {b} | {c} | {d} | {e} |" for a, b, c, d, e in filas]
    md.append("")
    usuarios = Path(arg("--usuarios") or out / "usuarios-demo.json")
    clave_demo = next((s.get("environment", {}).get("DEMO_CLAVE") for s in cfg["services"].values() if (s.get("environment") or {}).get("DEMO_CLAVE")), "123456")
    if usuarios.exists():
        us = json.loads(usuarios.read_text(encoding="utf-8"))
        md += ["### Usuarios de la aplicación", "", f"Todos con clave **`{clave_demo}`**." + (f" Entra por [{h}]({h})." if h else ""), "",
               "| Usuario | Rol | Qué puede hacer |", "|---|---|---|"] + [f"| `{u['usuario']}` | {u.get('rol', '')} | {u.get('puede', '')} |" for u in us] + [""]
    vistos, unicas = set(), []
    for q, u, c in creds:
        if (u, c, q.split(" ·")[0]) not in vistos:
            vistos.add((u, c, q.split(" ·")[0])); unicas.append((q, u, c))
    creds = unicas
    if creds:
        md += ["### Otras credenciales", "", "| Qué | Usuario | Clave |", "|---|---|---|"] + [f"| {q} | `{u}` | `{c}` |" for q, u, c in creds] + [""]
    if maquina:
        md += [f"Secretos de máquina (no se muestran, están en `.env`): {', '.join(f'`{k}`' for k in sorted(maquina))}.", ""]
    if host_port:
        md += [f"Si el puerto `{host_port}` está ocupado, cámbialo en `docker-compose.yml` (o en `.env` si el compose lo lee de ahí) y vuelve a correr {'`./start.sh`' if (out / 'start.sh').exists() else '`make up`'}.", ""]
    md.append("<!-- accesos:fin -->")
    bloque = "\n".join(md)
    if "--solo-mostrar" in sys.argv:
        print(bloque); return
    rd = out / "README.md"
    txt = rd.read_text(encoding="utf-8") if rd.exists() else f"# {out.name}\n"
    if "<!-- accesos:inicio -->" in txt:
        txt = re.sub(r"<!-- accesos:inicio -->.*?<!-- accesos:fin -->", lambda _: bloque, txt, flags=re.S)
    else:
        m = re.search(r"^# .*\n(\n?[^#\n].*\n)*", txt, re.M)   # después del título y su primer párrafo
        pos = m.end() if m else 0
        txt = txt[:pos] + "\n" + bloque + "\n\n" + txt[pos:]
    rd.write_text(txt, encoding="utf-8")
    print(f"README actualizado: {len(filas)} servicios, {len(rutas)} rutas, {len(creds)} credenciales"
          + ("" if usuarios.exists() else " (sin usuarios-demo.json: agrega la tabla de usuarios)"))


if __name__ == "__main__":
    main()
