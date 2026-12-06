#!/usr/bin/env bash
# Levanta todo el sistema con Docker y dice cómo entrar.
#   ./start.sh            construye y levanta todo, espera a que esté sano y muestra URLs, usuarios y claves
#   ./start.sh --abrir    además abre la aplicación en el navegador
#   ./start.sh --rapido   no reconstruye las imágenes (más rápido si no cambiaste código)
#   ./start.sh --estado   solo muestra cómo entrar y el estado de cada servicio
#   ./start.sh --probar   corre las pruebas y el humo DENTRO de Docker (perfil «pruebas»; igual que .\start.ps1 -Probar en Windows)
#   ./start.sh --detener  detiene todo (los datos se conservan; para borrarlos: docker compose down -v)
set -uo pipefail
cd "${OUT_DIR:-$(cd "$(dirname "$0")" && pwd)}" || exit 1
ARGS=" $* "
ok() { printf '\033[32m✓\033[0m %s\n' "$*"; }; paso() { printf '\033[36m→\033[0m %s\n' "$*"; }; mal() { printf '\033[31m✗\033[0m %s\n' "$*"; exit 1; }

command -v docker >/dev/null || mal "Falta Docker: instala Docker Desktop u OrbStack."
docker info >/dev/null 2>&1 || mal "Docker no está corriendo: abre Docker Desktop u OrbStack y vuelve a intentar."
docker compose version >/dev/null 2>&1 || mal "Falta docker compose v2."

if [[ "$ARGS" == *" --detener "* ]]; then paso "Deteniendo…"; docker compose down && ok "Detenido (los datos se conservan)."; exit 0; fi
if [[ "$ARGS" == *" --probar "* ]]; then paso "Pruebas y humo dentro de Docker (perfil pruebas)"; docker compose --profile pruebas run --rm --build pruebas && ok "Pruebas y humo en verde" || mal "Fallaron las pruebas (detalle arriba)"; exit 0; fi

if [[ "$ARGS" != *" --estado "* ]]; then
  # 1. .env (claves de la demo 123456; los secretos de máquina se generan)
  if [ ! -f .env ]; then
    paso "Creando .env"
    if grep -q "^env:" Makefile 2>/dev/null; then make env >/dev/null
    elif [ -f scripts/gen_env.py ]; then python3 scripts/gen_env.py
    elif [ -f .env.example ]; then cp .env.example .env
    fi
    [ -f .env ] && ok ".env listo" || paso "Sin .env.example: se usan los valores del compose"
  fi
  # 2. frontend: si la imagen de Nginx copia frontend/dist, se compila aquí
  if [ -f frontend/package.json ] && grep -rqs "frontend/dist" infra nginx docker-compose.yml 2>/dev/null; then
    if [[ "$ARGS" != *" --rapido "* ]] || [ ! -d frontend/dist ]; then
      paso "Compilando el frontend"
      (cd frontend && { [ -d node_modules ] || npm ci --no-audit --no-fund >/dev/null; } && npm run build >/dev/null) || mal "Falló la compilación del frontend (cd frontend && npm run build)"
      ok "Frontend compilado"
    fi
  fi
  # 3. levantar
  paso "Levantando los servicios"
  if [[ "$ARGS" == *" --rapido "* ]]; then docker compose up -d >/dev/null 2>&1 || docker compose up -d; else docker compose up -d --build >/dev/null 2>&1 || docker compose up -d --build; fi
  # 4. esperar a que todo esté sano (máximo 3 minutos)
  paso "Esperando a que todos los servicios estén sanos"
  for i in $(seq 1 90); do
    pendientes=$(docker compose ps --format json 2>/dev/null | python3 -c '
import json, sys
t = sys.stdin.read().strip(); s = json.loads(t) if t.startswith("[") else [json.loads(l) for l in t.splitlines() if l.strip()]
print(sum(1 for x in s if x.get("State") != "running" or x.get("Health") not in ("", "healthy")))' 2>/dev/null || echo 1)
    [ "$pendientes" = "0" ] && break; sleep 2
  done
  [ "$pendientes" = "0" ] && ok "Todo sano" || paso "Aún hay $pendientes servicio(s) arrancando: revisa con docker compose ps"
fi

# 5. cómo entrar
python3 - <<'PY'
import json, subprocess, pathlib
cfg = json.loads(subprocess.run(["docker", "compose", "config", "--format", "json"], capture_output=True, text=True).stdout or "{}")
puerto = next((str(p.get("published")) for s in cfg.get("services", {}).values() for p in (s.get("ports") or []) if p.get("published")), None)
url = f"http://localhost:{puerto}" if puerto else "(sin puerto publicado)"
envs = {k: v for s in cfg.get("services", {}).values() for k, v in (s.get("environment") or {}).items()}
clave = envs.get("DEMO_CLAVE", "123456")
print(f"\n  \033[1mAbre {url}\033[0m")
for ruta, que in [("/sim/", "panel del simulador"), ("/grafana/", "Grafana"), ("/health", "salud"), ("/metrics", "métricas")]:
    if puerto and any(ruta.strip("/") in json.dumps(s) for s in cfg.get("services", {}).values()) or ruta in ("/health", "/metrics"):
        print(f"  {que:<20} {url}{ruta}")
u = pathlib.Path("usuarios-demo.json")
if u.exists():
    print(f"\n  Usuarios (clave {clave}):")
    for x in json.loads(u.read_text(encoding="utf-8")):
        print(f"    {x['usuario']:<36} {x.get('rol', '')}")
otras = [(n, s["environment"]) for n, s in cfg.get("services", {}).items() if s.get("environment")]
for n, e in otras:
    for us, cl, que in [("GF_SECURITY_ADMIN_USER", "GF_SECURITY_ADMIN_PASSWORD", "Grafana"), ("POSTGRES_USER", "POSTGRES_PASSWORD", "PostgreSQL"), ("RABBITMQ_DEFAULT_USER", "RABBITMQ_DEFAULT_PASS", "RabbitMQ")]:
        if cl in e:
            print(f"  {que:<20} {e.get(us, '—')} / {e[cl]}")
print("\n  Detener: ./start.sh --detener · Estado: ./start.sh --estado · Pruebas: ./start.sh --probar · Detalle: README.md («Cómo entrar»)\n")
PY
[[ "$ARGS" == *" --estado "* ]] && docker compose ps --format 'table {{.Service}}\t{{.Status}}\t{{.Ports}}'
if [[ "$ARGS" == *" --abrir "* ]]; then
  P=$(docker compose config --format json | python3 -c 'import json,sys; c=json.load(sys.stdin); print(next((str(p["published"]) for s in c["services"].values() for p in (s.get("ports") or []) if p.get("published")), ""))')
  [ -n "$P" ] && { command -v open >/dev/null && open "http://localhost:$P" || xdg-open "http://localhost:$P" 2>/dev/null; }
fi
exit 0
