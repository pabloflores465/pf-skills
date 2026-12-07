#!/usr/bin/env bash
# Bring up the whole system with Docker and show how to get in.
#   ./start.sh            build and start everything, wait until healthy, print URLs, users and passwords
#   ./start.sh --open     also open the application in the browser
#   ./start.sh --fast     do not rebuild the images (faster if you did not change code)
#   ./start.sh --status   only show how to get in and the state of each service
#   ./start.sh --test     run the tests and the smoke check INSIDE Docker (profile "tests"; same as .\start.ps1 -Test on Windows)
#   ./start.sh --stop     stop everything (data is kept; to delete it: docker compose down -v)
set -uo pipefail
cd "${OUT_DIR:-$(cd "$(dirname "$0")" && pwd)}" || exit 1
ARGS=" $* "
ok() { printf '\033[32m✓\033[0m %s\n' "$*"; }; step() { printf '\033[36m→\033[0m %s\n' "$*"; }; fail() { printf '\033[31m✗\033[0m %s\n' "$*"; exit 1; }

command -v docker >/dev/null || fail "Docker is missing: install Docker Desktop or OrbStack."
docker info >/dev/null 2>&1 || fail "Docker is not running: open Docker Desktop or OrbStack and try again."
docker compose version >/dev/null 2>&1 || fail "docker compose v2 is missing."

if [[ "$ARGS" == *" --stop "* ]]; then step "Stopping…"; docker compose down && ok "Stopped (data is kept)."; exit 0; fi
if [[ "$ARGS" == *" --test "* ]]; then step "Tests and smoke check inside Docker (profile tests)"; docker compose --profile tests run --rm --build tests && ok "Tests and smoke check passed" || fail "Tests failed (details above)"; exit 0; fi

if [[ "$ARGS" != *" --status "* ]]; then
  # 1. .env (demo passwords 123456; machine secrets are generated)
  if [ ! -f .env ]; then
    step "Creating .env"
    if grep -q "^env:" Makefile 2>/dev/null; then make env >/dev/null
    elif [ -f scripts/gen_env.py ]; then python3 scripts/gen_env.py
    elif [ -f .env.example ]; then cp .env.example .env
    fi
    [ -f .env ] && ok ".env ready" || step "No .env.example: using the compose values"
  fi
  # 2. frontend: if the Nginx image copies frontend/dist, build it here
  if [ -f frontend/package.json ] && grep -rqs "frontend/dist" infra nginx docker-compose.yml 2>/dev/null; then
    if [[ "$ARGS" != *" --fast "* ]] || [ ! -d frontend/dist ]; then
      step "Building the frontend"
      (cd frontend && { [ -d node_modules ] || npm ci --no-audit --no-fund >/dev/null; } && npm run build >/dev/null) || fail "Frontend build failed (cd frontend && npm run build)"
      ok "Frontend built"
    fi
  fi
  # 3. bring up
  step "Starting the services"
  if [[ "$ARGS" == *" --fast "* ]]; then docker compose up -d >/dev/null 2>&1 || docker compose up -d; else docker compose up -d --build >/dev/null 2>&1 || docker compose up -d --build; fi
  # 4. wait until everything is healthy (3 minutes max)
  step "Waiting for all services to be healthy"
  for i in $(seq 1 90); do
    pending=$(docker compose ps --format json 2>/dev/null | python3 -c '
import json, sys
t = sys.stdin.read().strip(); s = json.loads(t) if t.startswith("[") else [json.loads(l) for l in t.splitlines() if l.strip()]
print(sum(1 for x in s if x.get("State") != "running" or x.get("Health") not in ("", "healthy")))' 2>/dev/null || echo 1)
    [ "$pending" = "0" ] && break; sleep 2
  done
  [ "$pending" = "0" ] && ok "Everything healthy" || step "$pending service(s) still starting: check with docker compose ps"
fi

# 5. how to get in
python3 - <<'PY'
import json, subprocess, pathlib
cfg = json.loads(subprocess.run(["docker", "compose", "config", "--format", "json"], capture_output=True, text=True).stdout or "{}")
port = next((str(p.get("published")) for s in cfg.get("services", {}).values() for p in (s.get("ports") or []) if p.get("published")), None)
url = f"http://localhost:{port}" if port else "(no published port)"
envs = {k: v for s in cfg.get("services", {}).values() for k, v in (s.get("environment") or {}).items()}
password = envs.get("DEMO_PASSWORD", "123456")
print(f"\n  \033[1mOpen {url}\033[0m")
for path, what in [("/sim/", "simulator panel"), ("/grafana/", "Grafana"), ("/health", "health"), ("/metrics", "metrics")]:
    if port and any(path.strip("/") in json.dumps(s) for s in cfg.get("services", {}).values()) or path in ("/health", "/metrics"):
        print(f"  {what:<20} {url}{path}")
u = pathlib.Path("demo-users.json")
if u.exists():
    print(f"\n  Users (password {password}):")
    for x in json.loads(u.read_text(encoding="utf-8")):
        print(f"    {x['usuario']:<36} {x.get('rol', '')}")
others = [(n, s["environment"]) for n, s in cfg.get("services", {}).items() if s.get("environment")]
for n, e in others:
    for user, pwd, what in [("GF_SECURITY_ADMIN_USER", "GF_SECURITY_ADMIN_PASSWORD", "Grafana"), ("POSTGRES_USER", "POSTGRES_PASSWORD", "PostgreSQL"), ("RABBITMQ_DEFAULT_USER", "RABBITMQ_DEFAULT_PASS", "RabbitMQ")]:
        if pwd in e:
            print(f"  {what:<20} {e.get(user, '—')} / {e[pwd]}")
print("\n  Stop: ./start.sh --stop · Status: ./start.sh --status · Tests: ./start.sh --test · Details: README.md (\"How to access\")\n")
PY
[[ "$ARGS" == *" --status "* ]] && docker compose ps --format 'table {{.Service}}\t{{.Status}}\t{{.Ports}}'
if [[ "$ARGS" == *" --open "* ]]; then
  P=$(docker compose config --format json | python3 -c 'import json,sys; c=json.load(sys.stdin); print(next((str(p["published"]) for s in c["services"].values() for p in (s.get("ports") or []) if p.get("published")), ""))')
  [ -n "$P" ] && { command -v open >/dev/null && open "http://localhost:$P" || xdg-open "http://localhost:$P" 2>/dev/null; }
fi
exit 0
