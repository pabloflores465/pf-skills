#!/usr/bin/env python3
"""Write the "How to access: ports, URLs and credentials" section into the README from what is
actually running, so it is never out of date.

Usage: python3 -I readme_access.py OUT [--project COMPOSE_NAME] [--users OUT/demo-users.json] [--show-only]

Reads:
- `docker compose config` and `docker compose ps`: services, published host port, internal port and networks;
- each service's variables: users and passwords for DB, Grafana, RabbitMQ, MinIO, Mongo… (demo people's
  passwords are 123456 and are shown; machine secrets — JWT, tokens — are only named);
- the Nginx `location` paths (infra/nginx/*.conf or nginx/*.conf) and tests each URL with curl;
- `demo-users.json` ([{"username", "role", "can"}]) if it exists, for the users table.
Replaces the block between `<!-- access:start -->` and `<!-- access:end -->` (or inserts it after the
README title).
"""
import json, re, subprocess, sys, urllib.request, urllib.error
from pathlib import Path

IMAGE_PORTS = {"postgres": 5432, "mysql": 3306, "mariadb": 3306, "mongo": 27017, "redis": 6379, "mosquitto": 1883,
               "eclipse-mosquitto": 1883, "rabbitmq": 5672, "grafana": 3000, "prometheus": 9090, "nginx": 80, "minio": 9000}
MACHINE_SECRETS = re.compile(r"(JWT|TOKEN|SECRET|SECRETO|API_KEY|CLAVE_FIRMA|SALT)", re.I)
PAIRS = [  # (user variable, password variable, what it is)
    ("POSTGRES_USER", "POSTGRES_PASSWORD", "PostgreSQL"), ("MYSQL_USER", "MYSQL_PASSWORD", "MySQL"),
    ("GF_SECURITY_ADMIN_USER", "GF_SECURITY_ADMIN_PASSWORD", "Grafana"), ("RABBITMQ_DEFAULT_USER", "RABBITMQ_DEFAULT_PASS", "RabbitMQ"),
    ("MINIO_ROOT_USER", "MINIO_ROOT_PASSWORD", "MinIO"), ("MONGO_INITDB_ROOT_USERNAME", "MONGO_INITDB_ROOT_PASSWORD", "MongoDB"),
    ("PGUSER", "PGPASSWORD", "PostgreSQL (client)"), ("MQTT_USER", "MQTT_PASSWORD", "MQTT")]


def sh(cmd, cwd):
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=60)
    return r.stdout if r.returncode == 0 else ""


def status(url):
    try:
        req = urllib.request.Request(url, method="GET")
        with urllib.request.urlopen(req, timeout=4) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception:
        return None


def nginx_paths(out: Path):
    confs = [p for d in ("infra/nginx", "nginx", "infra") for p in (out / d).glob("*.conf")] if out.exists() else []
    paths, vars_ = [], {}
    for c in confs:
        t = c.read_text(encoding="utf-8", errors="ignore")
        vars_.update(dict(re.findall(r"set\s+\$(\w+)\s+([^;\s]+);", t)))
        for m in re.finditer(r"location\s+(=\s*|\^~\s*)?(/[^\s{]*)\s*\{(.*?)\}", t, re.S):
            path, body = m.group(2), m.group(3)
            pp = re.search(r"proxy_pass\s+([^;]+);", body)
            target = pp.group(1).strip() if pp else ("static" if re.search(r"\b(root|try_files)\b", body) else "")
            target = re.sub(r"\$(\w+)", lambda v: vars_.get(v.group(1), v.group(0)), target)
            if target and "return" not in body.split("proxy_pass")[0][:0]:
                paths.append((path, re.sub(r"^https?://", "", target).rstrip("/")))
    seen, result = set(), []
    for r in paths:
        if r[0] not in seen:
            seen.add(r[0]); result.append(r)
    return result


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    out = Path(sys.argv[1]).resolve()
    arg = lambda k: sys.argv[sys.argv.index(k) + 1] if k in sys.argv else None
    project = arg("--project")
    base = ["docker", "compose"] + (["-p", project] if project else [])
    cfg = json.loads(sh(base + ["config", "--format", "json"], out) or "{}")
    if not cfg.get("services"):
        sys.exit("Could not read docker compose config in " + str(out))
    ps = {}
    for l in sh(base + ["ps", "--format", "json"], out).splitlines():
        try:
            j = json.loads(l); ps[j["Service"]] = j
        except (ValueError, KeyError):
            pass
    host_port = None
    rows, creds, machine = [], [], set()
    for name, s in cfg["services"].items():
        pub = [(p.get("published"), p.get("target")) for p in (s.get("ports") or [])]
        internal = sorted({p.get("TargetPort") for p in ps.get(name, {}).get("Publishers", []) if p.get("TargetPort")} | {t for _, t in pub if t})
        if not internal:
            img = (s.get("image") or "").split("/")[-1].split(":")[0]
            internal = [v for k, v in IMAGE_PORTS.items() if img.startswith(k)][:1]
        published = [str(p) for p, _ in pub if p]
        if published and not host_port:
            host_port = published[0]
        service_state = ps.get(name, {}).get("Health") or ps.get(name, {}).get("State") or "stopped"
        rows.append((name, ", ".join(published) or "—", ", ".join(map(str, internal)) or "—", ", ".join((s.get("networks") or {}).keys()), service_state))
        env = s.get("environment") or {}
        for u, c, what in PAIRS:
            if c in env or u in env:
                creds.append((f"{what} · `{name}`", env.get(u, "—"), env.get(c, "—")))
        for k, v in env.items():
            if MACHINE_SECRETS.search(k):
                machine.add(k)
            m = re.match(r"^(postgres(?:ql)?|mysql|mongodb|amqp|redis)://([^:/@]+):([^@]+)@([^/]+)", str(v or ""))
            if m and (f"{m.group(1)}", m.group(2), m.group(3)) not in [(a.split(' ')[0].lower(), b, c) for a, b, c in creds]:
                creds.append((f"{ {'postgres': 'PostgreSQL', 'postgresql': 'PostgreSQL', 'mysql': 'MySQL', 'mongodb': 'MongoDB', 'amqp': 'RabbitMQ', 'redis': 'Redis'}[m.group(1)]} · use `{name}` ({k})", m.group(2), m.group(3)))
    h = f"http://localhost:{host_port}" if host_port else None
    md = ["<!-- access:start -->", "## How to access: ports, URLs and credentials", "",
          (f"Start it with **`./start.sh`** (stop: `./start.sh --stop`). " if (out / "start.sh").exists() else "Start it with `make up` (or `docker compose up -d`). ") + (f"**Only port `{host_port}` is published** on your machine; everything else lives on Docker's internal networks and is reached through Nginx." if host_port else ""), ""]
    paths = nginx_paths(out)
    if h and paths:
        md += ["### URLs", "", "| Path | Open | Goes to | Response |", "|---|---|---|---|"]
        MEANING = {200: "✓ opens", 301: "redirects", 302: "redirects", 401: "asks for a session (token)", 403: "asks for permission",
                   404: "prefix: use a concrete path", 405: "POST only", 502: "✗ the service does not respond", 503: "✗ unavailable"}
        for path, target in paths:
            if re.search(r"/assets/|/static/|/api/live|favicon|salud$|nginx", path):
                continue
            url = h + (path if path.startswith("/") else "/" + path)
            e = status(url)
            md.append(f"| `{path}` | [{url}]({url}) | `{target}` | {MEANING.get(e, e) if e else '✗ no response'} |")
        md.append("")
    md += ["### Services and ports", "", "| Service | Port on your machine | Internal port | Networks | State |", "|---|---|---|---|---|"]
    md += [f"| `{a}` | {b} | {c} | {d} | {e} |" for a, b, c, d, e in rows]
    md.append("")
    users = Path(arg("--users") or out / "demo-users.json")
    demo_password = next((s.get("environment", {}).get("DEMO_PASSWORD") for s in cfg["services"].values() if (s.get("environment") or {}).get("DEMO_PASSWORD")), "123456")
    if users.exists():
        us = json.loads(users.read_text(encoding="utf-8"))
        md += ["### Application users", "", f"All with password **`{demo_password}`**." + (f" Sign in at [{h}]({h})." if h else ""), "",
               "| User | Role | What they can do |", "|---|---|---|"] + [f"| `{u['username']}` | {u.get('role', '')} | {u.get('can', '')} |" for u in us] + [""]
    seen, unique = set(), []
    for q, u, c in creds:
        if (u, c, q.split(" ·")[0]) not in seen:
            seen.add((u, c, q.split(" ·")[0])); unique.append((q, u, c))
    creds = unique
    if creds:
        md += ["### Other credentials", "", "| What | User | Password |", "|---|---|---|"] + [f"| {q} | `{u}` | `{c}` |" for q, u, c in creds] + [""]
    if machine:
        md += [f"Machine secrets (not shown, they are in `.env`): {', '.join(f'`{k}`' for k in sorted(machine))}.", ""]
    if host_port:
        md += [f"If port `{host_port}` is taken, change it in `docker-compose.yml` (or in `.env` if the compose reads it from there) and run {'`./start.sh`' if (out / 'start.sh').exists() else '`make up`'} again.", ""]
    md.append("<!-- access:end -->")
    block = "\n".join(md)
    if "--show-only" in sys.argv:
        print(block); return
    rd = out / "README.md"
    txt = rd.read_text(encoding="utf-8") if rd.exists() else f"# {out.name}\n"
    if "<!-- access:start -->" in txt:
        txt = re.sub(r"<!-- access:start -->.*?<!-- access:end -->", lambda _: block, txt, flags=re.S)
    else:
        m = re.search(r"^# .*\n(\n?[^#\n].*\n)*", txt, re.M)   # after the title and its first paragraph
        pos = m.end() if m else 0
        txt = txt[:pos] + "\n" + block + "\n\n" + txt[pos:]
    rd.write_text(txt, encoding="utf-8")
    print(f"README updated: {len(rows)} services, {len(paths)} paths, {len(creds)} credentials"
          + ("" if users.exists() else " (no demo-users.json: add the users table)"))


if __name__ == "__main__":
    main()
