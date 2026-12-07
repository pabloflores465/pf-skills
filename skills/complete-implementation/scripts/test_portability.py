#!/usr/bin/env python3
"""Test, from the Mac, that the generated system runs in Docker on macOS and on Windows.

Usage:
  python3 -I test_portability.py OUT [--static-only] [--native] [--no-tests] [--keep]

1. Static review (seconds): what breaks Docker on Windows even if it works on the Mac.
   - line endings: .gitattributes with eol=lf and no file with CRLF except .ps1/.cmd/.bat;
   - start.ps1 + start.cmd present, start.ps1 compatible with Windows PowerShell 5.1
     (ASCII or UTF-8 with BOM; no &&, ||, ??, ?.), and accepted by the PowerShell parser (if pwsh is available);
   - compose: no fixed `platform:`, no `network_mode: host`, no `container_name`, Postgres data
     in a named volume (not a host folder), ports published through a variable from .env,
     `tests` profile with the `tests` service;
   - the frontend is built INSIDE Docker (no frontend/dist built on the host);
   - Dockerfiles: no fixed `FROM --platform=` or binaries downloaded for one architecture.
2. Dynamic test (minutes), unless --static-only. Simulates Windows:
   - clones the repo with core.autocrlf=true (like Git for Windows) into a temporary folder;
   - builds and starts with DOCKER_DEFAULT_PLATFORM=linux/amd64 (the architecture of a Windows PC;
     emulated on Apple Silicon) unless --native; it uses its own project and ports so it does not
     clash with the system already running;
   - starts with the real script: `pwsh start.ps1` if PowerShell 7 is installed, otherwise `bash start.sh`;
   - checks /health on the published port and runs the tests and smoke check of the `tests` profile;
   - tears everything down and deletes the test volumes (unless --keep).
Writes OUT/PORTABILITY.md with the result. Exits with 1 if there is any FAIL.
"""
import ipaddress, json, os, re, shutil, socket, subprocess, sys, tempfile, time, urllib.request
from pathlib import Path

FILAS = []  # (status, check, detail)


def fila(estado, que, detalle=""):
    FILAS.append((estado, que, detalle))
    color = {"OK": "32", "WARNING": "33", "FAIL": "31", "INFO": "36"}.get(estado, "0")
    print(f"\033[{color}m{estado:<6}\033[0m {que}" + (f" — {detalle}" if detalle else ""), flush=True)


def subredes_docker(excluir_proyecto=None):
    """Subnets of this machine's Docker networks (except those of the given compose project)."""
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


# ---------------------------------------------------------------- 1. static
def estatico(out: Path):
    print("\n== Static review ==")
    ga = out / ".gitattributes"
    if not ga.exists():
        fila("FAIL", ".gitattributes", "missing: copy SK/assets/templates/gitattributes (eol=lf for everything that enters a container)")
    elif not re.search(r"^\*\s+text=auto\s+eol=lf", ga.read_text(encoding="utf-8"), re.M):
        fila("FAIL", ".gitattributes", "missing the line `* text=auto eol=lf`")
    else:
        fila("OK", ".gitattributes with eol=lf")

    if (out / ".git").exists():
        c, s = run(["git", "ls-files", "--eol"], cwd=out)
        crlf = [l.split("\t")[-1] for l in s.splitlines() if "i/crlf" in l or "i/mixed" in l]
        malos = [f for f in crlf if not f.lower().endswith((".ps1", ".cmd", ".bat"))]
        if malos:
            fila("FAIL", "files with CRLF in the repo", ", ".join(malos[:8]) + (" …" if len(malos) > 8 else "") +
                 " → `git add --renormalize . && git commit`")
        else:
            fila("OK", "no CRLF in files that enter containers")
    else:
        fila("WARNING", "no git repo", "the stored line endings could not be reviewed")

    for n in ("start.sh", "start.ps1", "start.cmd"):
        fila("OK" if (out / n).exists() else "FAIL", n, "" if (out / n).exists() else
             "missing: copy the template (start.sh from MV/assets/plantillas; start.ps1 and start.cmd from SK/assets/plantillas)")
    ps1 = out / "start.ps1"
    if ps1.exists():
        b = ps1.read_bytes()
        if not b.startswith(b"\xef\xbb\xbf") and any(x > 127 for x in b):
            fila("FAIL", "start.ps1: encoding", "it has accented characters/ñ without a BOM: Windows PowerShell 5.1 reads them wrong. Keep it in ASCII or save it as UTF-8 with BOM")
        else:
            fila("OK", "start.ps1: encoding compatible with PowerShell 5.1")
        codigo = "\n".join(l for l in b.decode("utf-8", "replace").splitlines() if not l.lstrip().startswith("#"))
        codigo = re.sub(r"'[^'\n]*'|\"[^\"\n]*\"", "''", codigo)
        ps7 = [t for t, pat in (("&&", r"&&"), ("||", r"\|\|"), ("??", r"\?\?"), ("?.", r"\w\?\.")) if re.search(pat, codigo)]
        if ps7:
            fila("FAIL", "start.ps1: PowerShell 7-only syntax", " ".join(ps7) + " does not exist in Windows PowerShell 5.1")
        else:
            fila("OK", "start.ps1: no PowerShell 7-only syntax")
        if shutil.which("pwsh"):
            c, s = run(["pwsh", "-NoProfile", "-Command",
                        "$e=$null;$t=$null;[void][System.Management.Automation.Language.Parser]::ParseFile($args[0],[ref]$t,[ref]$e);"
                        "if($e){$e|%{$_.ToString()};exit 1}", str(ps1)])
            fila("OK" if c == 0 else "FAIL", "start.ps1: accepted by the PowerShell parser", "" if c == 0 else s.strip()[:300])
        else:
            fila("INFO", "start.ps1: parser not tested", "install PowerShell 7 (brew install powershell) to validate it and actually run it")

    cf = archivos_compose(out)
    if not cf:
        fila("FAIL", "docker compose", "there is no docker-compose.yml")
        return
    crudo = "\n".join(p.read_text(encoding="utf-8") for p in cf)
    c, s = run(["docker", "compose", "--profile", "tests", "config", "--format", "json"], cwd=out)
    if c != 0:
        fila("FAIL", "docker compose config", s.strip()[:300])
        return
    cfg = json.loads(s)
    svcs = cfg.get("services", {})
    for nombre, sv in svcs.items():
        if sv.get("platform"):
            fila("FAIL", f"{nombre}: fixed platform", f"`platform: {sv['platform']}` forces emulation on the other machine; remove it")
        if sv.get("network_mode") == "host":
            fila("FAIL", f"{nombre}: network_mode host", "it does not work the same in Docker Desktop (Mac/Windows); use networks and ports")
        if sv.get("container_name"):
            fila("WARNING", f"{nombre}: container_name", "it prevents running two copies (e.g. this test); remove it unless it is essential")
        for v in sv.get("volumes") or []:
            if v.get("type") == "bind" and re.search(r"/var/lib/(postgresql|mysql)|/data/db", v.get("target", "")):
                fila("FAIL", f"{nombre}: database data in a host folder",
                     f"{v.get('source')} → {v.get('target')}: it fails on Windows because of permissions; use a named volume")
    redes_cfg = {n: [c.get("subnet") for c in ((r or {}).get("ipam") or {}).get("config") or [] if c.get("subnet")]
                 for n, r in (cfg.get("networks") or {}).items()}
    fijas = {n: sub for n, sub in redes_cfg.items() if sub}
    if fijas:
        if not re.search(r"subnet:\s*[\"']?\$\{", crudo):
            fila("FAIL", "fixed subnets in the compose",
                 "if the IP plan asks for them, parameterize them (`${SUBRED_APP:-172.28.20.0/24}`) and make startup choose others if they clash")
        ajenas = subredes_docker(excluir_proyecto=cfg.get("name"))
        choques = sorted({f"{n} {sub} ↔ {otra}" for n, subs in fijas.items() for sub in subs
                          for otra, red in ajenas if ipaddress.ip_network(sub, strict=False).overlaps(red)})
        if choques:
            fila("WARNING", "subnets already used by another Docker network here",
                 "; ".join(choques[:4]) + " → `docker compose up` fails with \"Pool overlaps\"; startup must choose free ones and save them in .env")
        else:
            fila("OK", "compose subnets free on this machine")
    for nombre, sv in svcs.items():
        prueba = " ".join(map(str, (sv.get("healthcheck") or {}).get("test") or []))
        if re.search(r"(wget|curl)\b.*//localhost\b", prueba):
            fila("WARNING", f"{nombre}: healthcheck with localhost",
                 "in alpine images localhost resolves to ::1 and nginx/uvicorn usually listen only on IPv4 → it stays unhealthy; use 127.0.0.1")
    if re.search(r"^\s*-\s*[\"']?\d{2,5}:\d{2,5}", crudo, re.M):
        fila("WARNING", "fixed published ports", "use `\"${WEB_PORT:-8080}:80\"` so they can be changed in .env if Windows already uses that port")
    publicados = sorted({int(p["published"]) for sv in svcs.values() for p in (sv.get("ports") or []) if str(p.get("published", "")).isdigit()})
    riesgosos = [p for p in publicados if p < 1024 or p in (3000, 3306, 5000, 5432, 6379, 7000, 27017)]
    if riesgosos:
        fila("WARNING", "ports that are usually taken", f"{riesgosos}: on Windows/Mac they clash with IIS, AirPlay or a local DB; prefer 8080+ and do not publish the DB")
    elif publicados:
        fila("OK", f"published ports {publicados}")
    if "tests" not in svcs or "tests" not in (svcs.get("tests", {}).get("profiles") or []):
        fila("FAIL", "`tests` service (tests profile)",
             "missing: this is what runs `start.ps1 -Test` / `start.sh --test` on Windows without Python or bash on the host")
    else:
        fila("OK", "`tests` service in the tests profile")

    sospechoso = [str(p.relative_to(out)) for p in [*cf, *(out / "infra").rglob("*"), *(out / "nginx").rglob("*")]
                  if p.is_file() and p.stat().st_size < 200_000 and "frontend/dist" in p.read_text(encoding="utf-8", errors="ignore")]
    if sospechoso:
        fila("FAIL", "frontend built on the host", f"{sospechoso[:3]} uses frontend/dist: build it in a Docker stage (node → nginx) so Node is not required on Windows")
    else:
        fila("OK", "the frontend does not depend on a build on the host")

    for df in out.rglob("Dockerfile*"):
        if "node_modules" in df.parts:
            continue
        t = df.read_text(encoding="utf-8", errors="ignore")
        rel = df.relative_to(out)
        if re.search(r"^FROM\s+--platform=(?!\$)", t, re.M | re.I):
            fila("FAIL", f"{rel}: fixed FROM --platform", "remove it (or use $BUILDPLATFORM only in build stages)")
        for l in t.splitlines():
            if re.search(r"\b(curl|wget|ADD)\b", l) and re.search(r"(amd64|x86_64|arm64|aarch64|darwin)", l, re.I) and "TARGETARCH" not in l:
                fila("WARNING", f"{rel}: architecture-specific download", l.strip()[:140] + " → use ARG TARGETARCH")
        if not (df.parent / ".dockerignore").exists():  # Docker only reads the .dockerignore at the build context root
            fila("WARNING", f"{rel}: missing .dockerignore", "copy SK/assets/templates/dockerignore (host node_modules/.venv break the build on Windows)")


# ---------------------------------------------------------------- 2. dynamic
def puerto_libre(base):
    for p in range(base, base + 200):
        with socket.socket() as s:
            if s.connect_ex(("127.0.0.1", p)) != 0:
                return p
    return base


def dynamic(out: Path, native: bool, no_tests: bool, keep: bool):
    print("\n== Dynamic test (simulates Windows) ==")
    if not (out / ".git").exists():
        fila("FAIL", "clean clone", "OUT is not a git repo: commit first")
        return
    c, s = run(["git", "status", "--porcelain"], cwd=out)
    if s.strip():
        fila("WARNING", "uncommitted changes", "the test uses the last commit (HEAD), not the working folder")
    tmp = Path(tempfile.mkdtemp(prefix="portabilidad-"))
    clon = tmp / "repo"
    c, s = run(["git", "-c", "core.autocrlf=true", "clone", "-q", str(out), str(clon)])
    if c != 0:
        fila("FAIL", "clone with core.autocrlf=true", s.strip()[:300])
        return
    con_cr = []
    for p in clon.rglob("*"):
        if p.is_file() and ".git" not in p.parts and not p.name.lower().endswith((".ps1", ".cmd", ".bat")):
            try:
                if b"\r\n" in p.read_bytes()[:200_000] and p.suffix.lower() not in (".png", ".jpg", ".pdf", ".docx", ".zip", ".ico", ".woff", ".woff2"):
                    con_cr.append(str(p.relative_to(clon)))
            except OSError:
                pass
    fila("FAIL" if con_cr else "OK", "Windows-style checkout without CRLF in container files",
         ", ".join(con_cr[:6]) if con_cr else "")

    proyecto = re.sub(r"[^a-z0-9_-]", "", out.name.lower())[:40] + "-portabilidad"
    env = dict(os.environ, COMPOSE_PROJECT_NAME=proyecto)
    if not nativo:
        env["DOCKER_DEFAULT_PLATFORM"] = "linux/amd64"
    # own ports: shell variables win over .env in compose interpolation
    ejemplo = clon / ".env.example"
    claves = re.findall(r"^\s*([A-Z0-9_]*_PORT)\s*=\s*(\d+)", ejemplo.read_text(encoding="utf-8"), re.M) if ejemplo.exists() else []
    usados = set()
    for k, v in claves:
        p = puerto_libre(int(v) + 1000)
        while p in usados:
            p = puerto_libre(p + 1)
        usados.add(p); env[k] = str(p)
    if claves:
        fila("INFO", "test ports", ", ".join(f"{k}={env[k]}" for k, _ in claves))
    else:
        fila("WARNING", "test ports", ".env.example does not define *_PORT: if the system is already running, the port may clash")
    # own subnets: those of the original system (if running) would clash with "Pool overlaps"
    variables = re.findall(r"subnet:\s*[\"']?\$\{(\w+):-([0-9.]+/\d+)\}", "\n".join(p.read_text(encoding="utf-8") for p in archivos_compose(clon)))
    if variables:
        ocupadas = [r for _, r in subredes_docker()]
        for base in [f"10.{n}" for n in range(250, 199, -1)]:
            plan = {k: f"{base}.{v.split('.')[2]}.0/24" for k, v in variables}
            if not any(ipaddress.ip_network(x).overlaps(o) for x in plan.values() for o in ocupadas):
                env.update(plan)
                fila("INFO", "test subnets", ", ".join(f"{k}={v}" for k, v in plan.items()))
                break

    arranque = ["pwsh", "-NoProfile", "-File", "start.ps1"] if shutil.which("pwsh") else ["bash", "start.sh"]
    plataforma = "native" if nativo else "linux/amd64 (emulated on Apple Silicon)"
    fila("INFO", "startup", f"{' '.join(arranque)} · project {proyecto} · platform {plataforma}")
    t0 = time.time()
    try:
        c, s = run(arranque, cwd=clon, env=env, timeout=2400)
        fila("OK" if c == 0 else "FAIL", f"starts with {arranque[0]} ({int(time.time() - t0)} s)", "" if c == 0 else s.strip()[-600:])
        c, s = run(["docker", "compose", "ps", "--format", "json"], cwd=clon, env=env)
        t = s.strip()
        svc = json.loads(t) if t.startswith("[") else [json.loads(l) for l in t.splitlines() if l.strip().startswith("{")]
        malos = [x.get("Service") for x in svc if x.get("State") != "running" or x.get("Health") not in ("", "healthy")]
        fila("FAIL" if (malos or not svc) else "OK", "healthy services", ", ".join(map(str, malos)) if malos else f"{len(svc)} services")
        c, s = run(["docker", "compose", "config", "--format", "json"], cwd=clon, env=env)
        cfg = json.loads(s) if c == 0 else {}
        pub = next((str(p["published"]) for sv in cfg.get("services", {}).values() for p in (sv.get("ports") or []) if p.get("published")), None)
        if pub:
            try:
                with urllib.request.urlopen(f"http://localhost:{pub}/health", timeout=10) as r:
                    fila("OK" if r.status == 200 else "FAIL", f"GET /health on published port {pub}", f"HTTP {r.status}")
            except Exception as e:  # noqa: BLE001
                fila("FAIL", f"GET /health on published port {pub}", str(e)[:200])
        if not no_tests:
            t1 = time.time()
            c, s = run(["docker", "compose", "--profile", "tests", "run", "--rm", "--build", "tests"], cwd=clon, env=env, timeout=1800)
            fila("OK" if c == 0 else "FAIL", f"tests and smoke check inside Docker ({int(time.time() - t1)} s)", "" if c == 0 else s.strip()[-800:])
    except subprocess.TimeoutExpired as e:
        fila("FAIL", "timed out", str(e)[:200])
    finally:
        if mantener:
            fila("INFO", "left running", f"cd {clon} && COMPOSE_PROJECT_NAME={proyecto} docker compose down -v")
        else:
            run(["docker", "compose", "--profile", "tests", "down", "-v", "--remove-orphans"], cwd=clon, env=env, timeout=600)
            shutil.rmtree(tmp, ignore_errors=True)


def main():
    a = sys.argv[1:]
    if not a or a[0].startswith("-"):
        print(__doc__); sys.exit(2)
    out = Path(a[0]).resolve()
    if not shutil.which("docker"):
        print("Docker is missing"); sys.exit(2)
    estatico(out)
    if "--static-only" not in a:
        dynamic(out, "--native" in a, "--no-tests" in a, "--keep" in a)
    fallas = [f for f in FILAS if f[0] == "FAIL"]
    avisos = [f for f in FILAS if f[0] == "WARNING"]
    md = ["# Portability: Docker on macOS and Windows", "",
          f"Result: **{'FAIL' if fallas else 'OK'}** · {len(fallas)} failures · {len(avisos)} warnings · "
          f"{time.strftime('%Y-%m-%d %H:%M')}", "",
          "Generated by `test_portability.py`: static review + clone with `core.autocrlf=true`, "
          "`linux/amd64` build and startup with the real script.", "",
          "| Status | Check | Detail |", "|---|---|---|"]
    md += [f"| {e} | {q} | {d.replace('|', '/').replace(chr(10), ' ')} |" for e, q, d in FILAS]
    (out / "PORTABILITY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(f"\n{'FAIL' if fallas else 'OK'}: {len(fallas)} failures, {len(avisos)} warnings → {out / 'PORTABILITY.md'}")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
