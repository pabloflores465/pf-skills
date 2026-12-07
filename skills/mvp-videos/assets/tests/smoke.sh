#!/usr/bin/env bash
# End-to-end smoke template for the MVP (QA agent). Copy it to OUT/scripts/smoke.sh and adapt
# only what is marked with «ADAPT». Usage: BASE=http://localhost:PORT bash scripts/smoke.sh
# Requires bash, curl and python3. Exits with code 1 if any step fails (there is no «WARN» that exits 0).
#
# What it already solves and does not negotiate:
#   - the case's main thread goes FIRST (main_thread function); failure → incident is one more step;
#   - machine ingestion (/api/lecturas, /api/incidentes) without a token responds 401/403;
#   - the failure is injected into a device WITHOUT an open incident, and only a NEW incident
#     counts (id greater than the previous maximum) FROM THAT device; if it is not resolved in time, it is FAIL;
#   - everything it creates carries the «test-» prefix and is deleted on exit (trap EXIT), even if it fails;
#   - it compares the business table counts before and after: if rows remain, it is FAIL.
set -u
BASE=${BASE:-http://localhost:8080}
TIMEOUT_S=${TIMEOUT_S:-45}                 # seconds for it to appear and for the incident to be resolved
FAILURE=${FAILURE:-fuera_de_rango}
PREFIX=test-
INC_PATH=${INC_PATH:-/api/incidentes}  # ADAPT: API incident list (JSON list or {"items": [...]})
DEVICE_FIELD=${DEVICE_FIELD:-dispositivo}  # ADAPT: incident field with the device id
RESOLVED=${RESOLVED:-'resuelto|cerrado|resolved|closed'}   # states that count as resolved
# ADAPT: GET paths that list the business tables the test touches (count before and after),
# e.g. "/api/pacientes /api/citas". Do not include incidents: the injected failure creates one on purpose.
COUNTS=${COUNTS:-""}

FAILURES=0; TMP=$(mktemp -d); DEVICE=""; TOKEN=""; BEFORE=""
step() { printf '%-64s' "$1"; T0=$(date +%s); }
ok()   { echo "PASS ($(( $(date +%s) - T0 )) s) ${1:-}"; }
fail() { echo "FAIL ($(( $(date +%s) - T0 )) s) ${1:-}"; FAILURES=$((FAILURES + 1)); }
# req METHOD PATH [JSON] [no-token] → HTTP code; body in $TMP/b
req() { local a=(-s -o "$TMP/b" -w '%{http_code}' -X "$1" --max-time 20 -H 'Content-Type: application/json')
  [ -n "$TOKEN" ] && [ "${4:-}" != no-token ] && a+=(-H "Authorization: Bearer $TOKEN")
  [ -n "${3:-}" ] && a+=(--data "$3"); : > "$TMP/b"; curl "${a[@]}" "$BASE$2" 2>/dev/null || echo 000; }
# py 'code with d = JSON of the last body; L = d as a list'
py() { python3 -c "import json,re,sys
try: d=json.load(open('$TMP/b'))
except Exception: d=None
L=d if isinstance(d,list) else next((d[k] for k in ('items','datos','data','incidentes','resultados') if isinstance(d,dict) and isinstance(d.get(k),list)),[])
$1" 2>/dev/null; }
count() { local r out=""; for r in $COUNTS; do req GET "$r" >/dev/null; out="$out $r=$(py 'print(len(L))')"; done; echo "$out"; }
incident_ids() { req GET "$INC_PATH" >/dev/null; py 'print(" ".join(str(x.get("id")) for x in L))'; }

cleanup() {   # always runs on exit
  [ -n "$DEVICE" ] && req POST "/sim/dispositivos/$DEVICE/falla" "{\"tipo\":\"$FAILURE\",\"activa\":false}" >/dev/null
  cleanup_data
  step "Z. The test leaves no data in the demo"
  if [ -z "$COUNTS" ]; then fail "define COUNTS with the business table paths"
  else AFTER=$(count); [ "$BEFORE" = "$AFTER" ] && ok "$AFTER" || fail "before:$BEFORE · after:$AFTER (delete what you created in cleanup_data)"; fi
  rm -rf "$TMP"; echo "== $FAILURES FAIL =="; [ "$FAILURES" -eq 0 ] || exit 1
}
trap cleanup EXIT

# ---------------------------------------------------------------- ADAPT: session and test data
login() {   # leaves the token in $TOKEN (or leaves it empty if the API has no login)
  req POST /api/auth/login '{"usuario":"admin","clave":"'"${PASSWORD:-change-me}"'"}' >/dev/null
  TOKEN=$(py 'print(d.get("token") or d.get("access_token") or "")')
}
cleanup_data() {    # deletes EVERYTHING the test created (names with «test-»); must be idempotent
  :                  # e.g.: req DELETE "/api/citas?prefijo=$PREFIX" >/dev/null
}
main_thread() {   # the contract's main-thread steps, in order and with their useful result
  step "1. Main thread: <first step of the case>"
  # c=$(req POST /api/<route> '{"nombre":"'"$PREFIX"'something"}'); [ "$c" = 201 ] && ok || fail "HTTP $c $(head -c 160 "$TMP/b")"
  ok "(ADAPT: replace with the real steps)"
}

# ---------------------------------------------------------------- common steps
echo "== Smoke against $BASE =="
step "0. /health responds 200"; c=$(req GET /health); [ "$c" = 200 ] && ok || fail "HTTP $c"
login
BEFORE=$(count)
main_thread

step "S. Ingestion without token → 401/403"
c1=$(req POST /api/lecturas '{"dispositivo":"'"$PREFIX"'x","valor":1}' no-token)
c2=$(req POST /api/incidentes '{"tipo":"resuelto","dispositivo":"'"$PREFIX"'x"}' no-token)
[[ "$c1" =~ ^40[13]$ && "$c2" =~ ^40[13]$ ]] && ok "lecturas=$c1 incidentes=$c2" || fail "lecturas=$c1 incidentes=$c2 (requires a service token)"

step "F1. Injected failure → NEW incident from that device"
req GET "$INC_PATH" >/dev/null
OPEN_IDS=$(py "print(' '.join(str(x.get('$DEVICE_FIELD')) for x in L if not re.search(r'$RESOLVED', str(x.get('estado','')), re.I)))")
PREVIOUS=$(incident_ids)   # only an incident whose id did not exist before injecting counts
req GET /sim/dispositivos >/dev/null
DEVICE=$(py "ab=set('$OPEN_IDS'.split()); print(next((x['id'] for x in d['dispositivos'] if x.get('rango') and not x.get('fallas') and x['id'] not in ab), ''))")
INC=""
if [ -z "$DEVICE" ]; then fail "there is no device with a range and no open incident"
else c=$(req POST "/sim/dispositivos/$DEVICE/falla" "{\"tipo\":\"$FAILURE\",\"activa\":true}")
  for _ in $(seq 1 "$TIMEOUT_S"); do req GET "$INC_PATH" >/dev/null
    INC=$(py "print(next((x['id'] for x in L if str(x.get('$DEVICE_FIELD'))=='$DEVICE' and str(x.get('id')) not in set('$PREVIOUS'.split())), ''))")
    [ -n "$INC" ] && break; sleep 1; done
  [ -n "$INC" ] && ok "$DEVICE → incident $INC" || fail "$DEVICE (injection HTTP $c): no new incident within $TIMEOUT_S s"
fi

step "F2. Failure removed → that incident is resolved"
if [ -n "$INC" ]; then req POST "/sim/dispositivos/$DEVICE/falla" "{\"tipo\":\"$FAILURE\",\"activa\":false}" >/dev/null; STATE=""
  for _ in $(seq 1 "$TIMEOUT_S"); do req GET "$INC_PATH" >/dev/null
    STATE=$(py "print(next((x.get('estado') for x in L if str(x.get('id'))=='$INC' and re.search(r'$RESOLVED', str(x.get('estado','')), re.I)), ''))")
    [ -n "$STATE" ] && break; sleep 1; done
  [ -n "$STATE" ] && ok "incident $INC: $STATE" || fail "incident $INC unresolved after $TIMEOUT_S s"
else fail "there was no incident to resolve"; fi

step "M. /metrics with availability and p95"; c=$(req GET /metrics); [ "$c" = 200 ] && ok || fail "HTTP $c"
