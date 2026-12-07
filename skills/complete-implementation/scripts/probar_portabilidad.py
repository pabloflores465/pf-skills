#!/usr/bin/env python3
"""Prueba, desde la Mac, que el sistema generado corre en Docker en macOS y en Windows.

Uso:
  python3 -I probar_portabilidad.py OUT [--solo-estatico] [--nativo] [--sin-pruebas] [--mantener]

1. Revisión estática (segundos): lo que rompe Docker en Windows aunque en la Mac funcione.
   - finales de línea: .gitattributes con eol=lf y ningún archivo con CRLF salvo .ps1/.cmd/.bat;
   - start.ps1 + start.cmd presentes, start.ps1 compatible con Windows PowerShell 5.1
     (ASCII o UTF-8 con BOM; sin &&, ||, ??, ?.), y que el parser de PowerShell lo acepte (si hay pwsh);
   - compose: sin `platform:` fijo, sin `network_mode: host`, sin `container_name`, datos de
     Postgres en volumen con nombre (no carpeta del host), puertos publicados con variable de .env,
     perfil `pruebas` con el servicio `pruebas`;
   - el frontend se compila DENTRO de Docker (nada de frontend/dist hecho en el host);
   - Dockerfiles: sin `FROM --platform=` fijo ni binarios descargados para una arquitectura.
2. Prueba dinámica (minutos), salvo --solo-estatico. Simula a Windows:
   - clona el repo con core.autocrlf=true (como Git para Windows) en una carpeta temporal;
   - construye y levanta con DOCKER_DEFAULT_PLATFORM=linux/amd64 (la arquitectura de un PC con
     Windows; en Apple Silicon corre emulado) salvo --nativo; usa un proyecto y puertos propios
     para no chocar con el sistema que ya corre;
   - arranca con el script real: `pwsh start.ps1` si hay PowerShell 7 instalado, si no `bash start.sh`;
   - comprueba /health por el puerto publicado y corre las pruebas y el humo del perfil `pruebas`;
   - baja todo y borra los volúmenes de la prueba (salvo --mantener).
Escribe OUT/PORTABILIDAD.md con el resultado. Sale con 1 si hay algún FALLA.
"""
import ipaddress, json, os, re, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

FILAS = []  # (estado, verificación, detalle)


def fila(estado, que, detalle=""):
    FILAS.append((estado, que, detalle))
    color = {"OK": "32", "AVISO": "33", "FALLA": "31", "INFO": "36"}.get(estado, "0")
    print(f"\033[{color}m{estado:<6}\033[0m {que}" + (f" — {detalle}" if detalle else ""), flush=True)


def subredes_docker(excluir_proyecto=None):
    """Subredes de las redes de Docker de esta máquina (salvo las del proyecto compose dado)."""
    c, ids = run(["docker", "network", "ls", "-q"])
    if c != 0 or not ids.split():
        return []
    c, s = run(["docker", "network", "inspect", *ids.split()])
    redes = []
    for red in (json.loads(s) if c == 0 and s.strip() else []):
        if excluir_proyecto and (red.get("Labels") or {}).get("com.docker.compose.project") == excluir_proyecto:
            continue
        for cf in (red.get("IPAM") or {}).get("Config") or []:
            try:
                redes.append((red.get("Name"), ipaddress.ip_network(cf.get("Subnet", ""), strict=False)))
            except ValueError:
                pass
    return redes


def run(cmd, cwd=None, env=None, timeout=None, capturar=True):
    r = subprocess.run(cmd, cwd=cwd, env=env, timeout=timeout, text=True,
                       capture_output=capturar, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout or "") + (r.stderr or "")


def archivos_compose(raiz: Path):
    return [p for p in (raiz / n for n in ("compose.yaml", "compose.yml", "docker-compose.yml", "docker-compose.yaml")) if p.exists()]


# ---------------------------------------------------------------- 1. estático
def estatico(out: Path):
    print("\n== Revisión estática ==")
    ga = out / ".gitattributes"
    if not ga.exists():
        fila("FALLA", ".gitattributes", "no existe: copia SK/assets/plantillas/gitattributes (eol=lf para todo lo que entra a un contenedor)")
    elif not re.search(r"^\*\s+text=auto\s+eol=lf", ga.read_text(encoding="utf-8"), re.M):
        fila("FALLA", ".gitattributes", "falta la línea `* text=auto eol=lf`")
    else:
        fila("OK", ".gitattributes con eol=lf")

    if (out / ".git").exists():
        c, s = run(["git", "ls-files", "--eol"], cwd=out)
        crlf = [l.split("\t")[-1] for l in s.splitlines() if "i/crlf" in l or "i/mixed" in l]
        malos = [f for f in crlf if not f.lower().endswith((".ps1", ".cmd", ".bat"))]
        if malos:
            fila("FALLA", "archivos con CRLF en el repo", ", ".join(malos[:8]) + (" …" if len(malos) > 8 else "") +
                 " → `git add --renormalize . && git commit`")
        else:
            fila("OK", "sin CRLF en archivos que entran a contenedores")
    else:
        fila("AVISO", "sin repo git", "no se pudieron revisar los finales de línea guardados")

    for n in ("start.sh", "start.ps1", "start.cmd"):
        fila("OK" if (out / n).exists() else "FALLA", n, "" if (out / n).exists() else
             "no existe: copia la plantilla (start.sh de MV/assets/plantillas; start.ps1 y start.cmd de SK/assets/plantillas)")
    ps1 = out / "start.ps1"
    if ps1.exists():
        b = ps1.read_bytes()
        if not b.startswith(b"\xef\xbb\xbf") and any(x > 127 for x in b):
            fila("FALLA", "start.ps1: codificación", "tiene acentos/ñ sin BOM: Windows PowerShell 5.1 los lee mal. Déjalo en ASCII o guárdalo UTF-8 con BOM")
        else:
            fila("OK", "start.ps1: codificación compatible con PowerShell 5.1")
        codigo = "\n".join(l for l in b.decode("utf-8", "replace").splitlines() if not l.lstrip().startswith("#"))
        codigo = re.sub(r"'[^'\n]*'|\"[^\"\n]*\"", "''", codigo)
        ps7 = [t for t, pat in (("&&", r"&&"), ("||", r"\|\|"), ("??", r"\?\?"), ("?.", r"\w\?\.")) if re.search(pat, codigo)]
        if ps7:
            fila("FALLA", "start.ps1: sintaxis solo de PowerShell 7", " ".join(ps7) + " no existe en Windows PowerShell 5.1")
        else:
            fila("OK", "start.ps1: sin sintaxis exclusiva de PowerShell 7")
        if shutil.which("pwsh"):
            c, s = run(["pwsh", "-NoProfile", "-Command",
                        "$e=$null;$t=$null;[void][System.Management.Automation.Language.Parser]::ParseFile($args[0],[ref]$t,[ref]$e);"
                        "if($e){$e|%{$_.ToString()};exit 1}", str(ps1)])
            fila("OK" if c == 0 else "FALLA", "start.ps1: el parser de PowerShell lo acepta", "" if c == 0 else s.strip()[:300])
        else:
            fila("INFO", "start.ps1: parser no probado", "instala PowerShell 7 (brew install powershell) para validarlo y correrlo de verdad")

    cf = archivos_compose(out)
    if not cf:
        fila("FALLA", "docker compose", "no hay docker-compose.yml")
        return
    crudo = "\n".join(p.read_text(encoding="utf-8") for p in cf)
    c, s = run(["docker", "compose", "--profile", "pruebas", "config", "--format", "json"], cwd=out)
    if c != 0:
        fila("FALLA", "docker compose config", s.strip()[:300])
        return
    cfg = json.loads(s)
    svcs = cfg.get("services", {})
    for nombre, sv in svcs.items():
        if sv.get("platform"):
            fila("FALLA", f"{nombre}: platform fijo", f"`platform: {sv['platform']}` obliga a emular en la otra máquina; quítalo")
        if sv.get("network_mode") == "host":
            fila("FALLA", f"{nombre}: network_mode host", "no funciona igual en Docker Desktop (Mac/Windows); usa redes y puertos")
        if sv.get("container_name"):
            fila("AVISO", f"{nombre}: container_name", "impide levantar dos copias (p. ej. esta prueba); quítalo salvo que sea indispensable")
        for v in sv.get("volumes") or []:
            if v.get("type") == "bind" and re.search(r"/var/lib/(postgresql|mysql)|/data/db", v.get("target", "")):
                fila("FALLA", f"{nombre}: datos de BD en carpeta del host",
                     f"{v.get('source')} → {v.get('target')}: en Windows falla por permisos; usa un volumen con nombre")
    redes_cfg = {n: [c.get("subnet") for c in ((r or {}).get("ipam") or {}).get("config") or [] if c.get("subnet")]
                 for n, r in (cfg.get("networks") or {}).items()}
    fijas = {n: sub for n, sub in redes_cfg.items() if sub}
    if fijas:
        if not re.search(r"subnet:\s*[\"']?\$\{", crudo):
            fila("FALLA", "subredes fijas en el compose",
                 "si el plan IP las pide, parametrízalas (`${SUBRED_APP:-172.28.20.0/24}`) y que el arranque elija otras si chocan")
        ajenas = subredes_docker(excluir_proyecto=cfg.get("name"))
        choques = sorted({f"{n} {sub} ↔ {otra}" for n, subs in fijas.items() for sub in subs
                          for otra, red in ajenas if ipaddress.ip_network(sub, strict=False).overlaps(red)})
        if choques:
            fila("AVISO", "subredes que ya usa otra red de Docker aquí",
                 "; ".join(choques[:4]) + " → `docker compose up` falla con «Pool overlaps»; el arranque debe elegir libres y guardarlas en .env")
        else:
            fila("OK", "subredes del compose libres en esta máquina")
    for nombre, sv in svcs.items():
        prueba = " ".join(map(str, (sv.get("healthcheck") or {}).get("test") or []))
        if re.search(r"(wget|curl)\b.*//localhost\b", prueba):
            fila("AVISO", f"{nombre}: healthcheck con localhost",
                 "en imágenes alpine localhost resuelve a ::1 y nginx/uvicorn suelen escuchar solo IPv4 → queda unhealthy; usa 127.0.0.1")
    if re.search(r"^\s*-\s*[\"']?\d{2,5}:\d{2,5}", crudo, re.M):
        fila("AVISO", "puertos publicados fijos", "usa `\"${WEB_PUERTO:-8080}:80\"` para poder cambiarlos en .env si Windows ya ocupa ese puerto")
    publicados = sorted({int(p["published"]) for sv in svcs.values() for p in (sv.get("ports") or []) if str(p.get("published", "")).isdigit()})
    riesgosos = [p for p in publicados if p < 1024 or p in (3000, 3306, 5000, 5432, 6379, 7000, 27017)]
    if riesgosos:
        fila("AVISO", "puertos que suelen estar ocupados", f"{riesgosos}: en Windows/Mac chocan con IIS, AirPlay o una BD local; prefiere 8080+ y no publiques la BD")
    elif publicados:
        fila("OK", f"puertos publicados {publicados}")
    if "pruebas" not in svcs or "pruebas" not in (svcs.get("pruebas", {}).get("profiles") or []):
        fila("FALLA", "servicio `pruebas` (perfil pruebas)",
             "falta: es lo que corre `start.ps1 -Probar` / `start.sh --probar` en Windows sin Python ni bash en el host")
    else:
        fila("OK", "servicio `pruebas` en el perfil pruebas")

    sospechoso = [str(p.relative_to(out)) for p in [*cf, *(out / "infra").rglob("*"), *(out / "nginx").rglob("*")]
                  if p.is_file() and p.stat().st_size < 200_000 and "frontend/dist" in p.read_text(encoding="utf-8", errors="ignore")]
    if sospechoso:
        fila("FALLA", "frontend compilado en el host", f"{sospechoso[:3]} usa frontend/dist: compílalo en un stage de Docker (node → nginx) para no exigir Node en Windows")
    else:
        fila("OK", "el frontend no depende de una compilación en el host")

    for df in out.rglob("Dockerfile*"):
        if "node_modules" in df.parts:
            continue
        t = df.read_text(encoding="utf-8", errors="ignore")
        rel = df.relative_to(out)
        if re.search(r"^FROM\s+--platform=(?!\$)", t, re.M | re.I):
            fila("FALLA", f"{rel}: FROM --platform fijo", "quítalo (o usa $BUILDPLATFORM solo en stages de compilación)")
        for l in t.splitlines():
            if re.search(r"\b(curl|wget|ADD)\b", l) and re.search(r"(amd64|x86_64|arm64|aarch64|darwin)", l, re.I) and "TARGETARCH" not in l:
                fila("AVISO", f"{rel}: descarga para una arquitectura", l.strip()[:140] + " → usa ARG TARGETARCH")
        if not (df.parent / ".dockerignore").exists():  # Docker solo lee el .dockerignore de la raíz del contexto de build
            fila("AVISO", f"{rel}: sin .dockerignore", "copia SK/assets/plantillas/dockerignore (node_modules/.venv del host rompen el build en Windows)")


# ---------------------------------------------------------------- 2. dinámico
def puerto_libre(base):
    for p in range(base, base + 200):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", p)) != 0:
                return p
    return base


def dinamico(out: Path, nativo: bool, sin_pruebas: bool, mantener: bool):
    print("\n== Prueba dinámica (simula Windows) ==")
    if not (out / ".git").exists():
        fila("FALLA", "clon limpio", "OUT no es un repo git: haz commit primero")
        return
    c, s = run(["git", "status", "--porcelain"], cwd=out)
    if s.strip():
        fila("AVISO", "cambios sin commit", "la prueba usa el último commit (HEAD), no la carpeta de trabajo")
    tmp = Path(tempfile.mkdtemp(prefix="portabilidad-"))
    clon = tmp / "repo"
    c, s = run(["git", "-c", "core.autocrlf=true", "clone", "-q", str(out), str(clon)])
    if c != 0:
        fila("FALLA", "clon con core.autocrlf=true", s.strip()[:300])
        return
    con_cr = []
    for p in clon.rglob("*"):
        if p.is_file() and ".git" not in p.parts and not p.name.lower().endswith((".ps1", ".cmd", ".bat")):
            try:
                if b"\r\n" in p.read_bytes()[:200_000] and p.suffix.lower() not in (".png", ".jpg", ".pdf", ".docx", ".zip", ".ico", ".woff", ".woff2"):
                    con_cr.append(str(p.relative_to(clon)))
            except OSError:
                pass
    fila("FALLA" if con_cr else "OK", "checkout estilo Windows sin CRLF en archivos de contenedor",
         ", ".join(con_cr[:6]) if con_cr else "")

    proyecto = re.sub(r"[^a-z0-9_-]", "", out.name.lower())[:40] + "-portabilidad"
    env = dict(os.environ, COMPOSE_PROJECT_NAME=proyecto)
    if not nativo:
        env["DOCKER_DEFAULT_PLATFORM"] = "linux/amd64"
    # puertos propios: las variables del shell ganan sobre .env en la interpolación de compose
    ejemplo = clon / ".env.example"
    claves = re.findall(r"^\s*([A-Z0-9_]*PUERTO[A-Z0-9_]*|[A-Z0-9_]*_PORT)\s*=\s*(\d+)", ejemplo.read_text(encoding="utf-8"), re.M) if ejemplo.exists() else []
    usados = set()
    for k, v in claves:
        p = puerto_libre(int(v) + 1000)
        while p in usados:
            p = puerto_libre(p + 1)
        usados.add(p); env[k] = str(p)
    if claves:
        fila("INFO", "puertos de la prueba", ", ".join(f"{k}={env[k]}" for k, _ in claves))
    else:
        fila("AVISO", "puertos de la prueba", "el .env.example no define *_PUERTO: si el sistema ya corre, puede chocar el puerto")
    # subredes propias: las del sistema original (si está levantado) chocarían con «Pool overlaps»
    variables = re.findall(r"subnet:\s*[\"']?\$\{(\w+):-([0-9.]+/\d+)\}", "\n".join(p.read_text(encoding="utf-8") for p in archivos_compose(clon)))
    if variables:
        ocupadas = [r for _, r in subredes_docker()]
        for base in [f"10.{n}" for n in range(250, 199, -1)]:
            plan = {k: f"{base}.{v.split('.')[2]}.0/24" for k, v in variables}
            if not any(ipaddress.ip_network(x).overlaps(o) for x in plan.values() for o in ocupadas):
                env.update(plan)
                fila("INFO", "subredes de la prueba", ", ".join(f"{k}={v}" for k, v in plan.items()))
                break

    arranque = ["pwsh", "-NoProfile", "-File", "start.ps1"] if shutil.which("pwsh") else ["bash", "start.sh"]
    plataforma = "nativa" if nativo else "linux/amd64 (emulada en Apple Silicon)"
    fila("INFO", "arranque", f"{' '.join(arranque)} · proyecto {proyecto} · plataforma {plataforma}")
    t0 = time.time()
    try:
        c, s = run(arranque, cwd=clon, env=env, timeout=2400)
        fila("OK" if c == 0 else "FALLA", f"levanta con {arranque[0]} ({int(time.time() - t0)} s)", "" if c == 0 else s.strip()[-600:])
        c, s = run(["docker", "compose", "ps", "--format", "json"], cwd=clon, env=env)
        t = s.strip()
        svc = json.loads(t) if t.startswith("[") else [json.loads(l) for l in t.splitlines() if l.strip().startswith("{")]
        malos = [x.get("Service") for x in svc if x.get("State") != "running" or x.get("Health") not in ("", "healthy")]
        fila("FALLA" if (malos or not svc) else "OK", "servicios sanos", ", ".join(map(str, malos)) if malos else f"{len(svc)} servicios")
        c, s = run(["docker", "compose", "config", "--format", "json"], cwd=clon, env=env)
        cfg = json.loads(s) if c == 0 else {}
        pub = next((str(p["published"]) for sv in cfg.get("services", {}).values() for p in (sv.get("ports") or []) if p.get("published")), None)
        if pub:
            try:
                with urllib.request.urlopen(f"http://localhost:{pub}/health", timeout=10) as r:
                    fila("OK" if r.status == 200 else "FALLA", f"GET /health por el puerto publicado {pub}", f"HTTP {r.status}")
            except Exception as e:  # noqa: BLE001
                fila("FALLA", f"GET /health por el puerto publicado {pub}", str(e)[:200])
        if not sin_pruebas:
            t1 = time.time()
            c, s = run(["docker", "compose", "--profile", "pruebas", "run", "--rm", "--build", "pruebas"], cwd=clon, env=env, timeout=1800)
            fila("OK" if c == 0 else "FALLA", f"pruebas y humo dentro de Docker ({int(time.time() - t1)} s)", "" if c == 0 else s.strip()[-800:])
    except subprocess.TimeoutExpired as e:
        fila("FALLA", "tiempo agotado", str(e)[:200])
    finally:
        if mantener:
            fila("INFO", "se mantuvo levantado", f"cd {clon} && COMPOSE_PROJECT_NAME={proyecto} docker compose down -v")
        else:
            run(["docker", "compose", "--profile", "pruebas", "down", "-v", "--remove-orphans"], cwd=clon, env=env, timeout=600)
            shutil.rmtree(tmp, ignore_errors=True)


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    out = Path(a[0]).resolve()
    if not shutil.which("docker"):
        print("Falta docker"); sys.exit(2)
    estatico(out)
    if "--solo-estatico" not in a:
        dinamico(out, "--nativo" in a, "--sin-pruebas" in a, "--mantener" in a)
    fallas = [f for f in FILAS if f[0] == "FALLA"]
    avisos = [f for f in FILAS if f[0] == "AVISO"]
    md = ["# Portabilidad: Docker en macOS y Windows", "",
          f"Resultado: **{'FALLA' if fallas else 'OK'}** · {len(fallas)} fallas · {len(avisos)} avisos · "
          f"{time.strftime('%Y-%m-%d %H:%M')}", "",
          "Generado por `probar_portabilidad.py`: revisión estática + clon con `core.autocrlf=true`, "
          "build `linux/amd64` y arranque con el script real.", "",
          "| Estado | Verificación | Detalle |", "|---|---|---|"]
    md += [f"| {e} | {q} | {d.replace('|', '/').replace(chr(10), ' ')} |" for e, q, d in FILAS]
    (out / "PORTABILIDAD.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\n{'FALLA' if fallas else 'OK'}: {len(fallas)} fallas, {len(avisos)} avisos → {out / 'PORTABILIDAD.md'}")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
