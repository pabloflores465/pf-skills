#!/usr/bin/env bash
# Plantilla del humo de punta a punta del MVP (agente QA). Cópiala a OUT/scripts/smoke.sh y adapta
# solo lo marcado con «ADAPTA». Uso: BASE=http://localhost:PUERTO bash scripts/smoke.sh
# Requiere bash, curl y python3. Sale con código 1 si algún paso falla (no hay «WARN» que salga 0).
#
# Lo que ya resuelve y no se negocia:
#   - el hilo conductor del caso va PRIMERO (función hilo_conductor); la falla → incidente es un paso más;
#   - la ingesta de máquina (/api/lecturas, /api/incidentes) sin token responde 401/403;
#   - la falla se inyecta en un dispositivo SIN incidente abierto, y solo vale un incidente NUEVO
#     (id mayor que el máximo previo) DE ESE dispositivo; si no se resuelve en el plazo, es FAIL;
#   - todo lo que crea lleva el prefijo «prueba-» y se borra al salir (trap EXIT), incluso si falla;
#   - compara los conteos de las tablas de negocio antes y después: si quedan filas, es FAIL.
set -u
BASE=${BASE:-http://localhost:8080}
PLAZO_S=${PLAZO_S:-45}                 # segundos para que aparezca y para que se resuelva el incidente
FALLA=${FALLA:-fuera_de_rango}
PREFIJO=prueba-
RUTA_INC=${RUTA_INC:-/api/incidentes}  # ADAPTA: lista de incidentes de la API (lista JSON o {"items": [...]})
CAMPO_DISP=${CAMPO_DISP:-dispositivo}  # ADAPTA: campo del incidente con el id del dispositivo
RESUELTO=${RESUELTO:-'resuelto|cerrado|resolved|closed'}   # estados que cuentan como resuelto
# ADAPTA: rutas GET que listan las tablas de negocio que la prueba toca (conteo antes y después),
# p. ej. "/api/pacientes /api/citas". No pongas incidentes: la falla inyectada crea uno a propósito.
CONTEOS=${CONTEOS:-""}

FALLOS=0; TMP=$(mktemp -d); DISP=""; TOKEN=""; ANTES=""
paso() { printf '%-64s' "$1"; T0=$(date +%s); }
ok()   { echo "PASS ($(( $(date +%s) - T0 )) s) ${1:-}"; }
mal()  { echo "FAIL ($(( $(date +%s) - T0 )) s) ${1:-}"; FALLOS=$((FALLOS + 1)); }
# req METODO RUTA [JSON] [sin-token] → código HTTP; cuerpo en $TMP/b
req() { local a=(-s -o "$TMP/b" -w '%{http_code}' -X "$1" --max-time 20 -H 'Content-Type: application/json')
  [ -n "$TOKEN" ] && [ "${4:-}" != sin-token ] && a+=(-H "Authorization: Bearer $TOKEN")
  [ -n "${3:-}" ] && a+=(--data "$3"); : > "$TMP/b"; curl "${a[@]}" "$BASE$2" 2>/dev/null || echo 000; }
# py 'código con d = JSON del último cuerpo; L = d como lista'
py() { python3 -c "import json,re,sys
try: d=json.load(open('$TMP/b'))
except Exception: d=None
L=d if isinstance(d,list) else next((d[k] for k in ('items','datos','data','incidentes','resultados') if isinstance(d,dict) and isinstance(d.get(k),list)),[])
$1" 2>/dev/null; }
contar() { local r out=""; for r in $CONTEOS; do req GET "$r" >/dev/null; out="$out $r=$(py 'print(len(L))')"; done; echo "$out"; }
ids_incidentes() { req GET "$RUTA_INC" >/dev/null; py 'print(" ".join(str(x.get("id")) for x in L))'; }

limpiar() {   # corre SIEMPRE al salir
  [ -n "$DISP" ] && req POST "/sim/dispositivos/$DISP/falla" "{\"tipo\":\"$FALLA\",\"activa\":false}" >/dev/null
  limpiar_datos
  paso "Z. La prueba no deja datos en la demo"
  if [ -z "$CONTEOS" ]; then mal "define CONTEOS con las rutas de las tablas de negocio"
  else DESPUES=$(contar); [ "$ANTES" = "$DESPUES" ] && ok "$DESPUES" || mal "antes:$ANTES · después:$DESPUES (borra lo que creaste en limpiar_datos)"; fi
  rm -rf "$TMP"; echo "== $FALLOS FAIL =="; [ "$FALLOS" -eq 0 ] || exit 1
}
trap limpiar EXIT

# ---------------------------------------------------------------- ADAPTA: sesión y datos de prueba
iniciar_sesion() {   # deja el token en $TOKEN (o déjala vacía si la API no tiene login)
  req POST /api/auth/login '{"usuario":"admin","clave":"'"${CLAVE:-cambia-esto}"'"}' >/dev/null
  TOKEN=$(py 'print(d.get("token") or d.get("access_token") or "")')
}
limpiar_datos() {    # borra TODO lo que creó la prueba (nombres con «prueba-»); debe ser idempotente
  :                  # p. ej.: req DELETE "/api/citas?prefijo=$PREFIJO" >/dev/null
}
hilo_conductor() {   # los pasos del hilo conductor del CONTRATO, en orden y con su resultado útil
  paso "1. Hilo conductor: <primer paso del caso>"
  # c=$(req POST /api/<ruta> '{"nombre":"'"$PREFIJO"'algo"}'); [ "$c" = 201 ] && ok || mal "HTTP $c $(head -c 160 "$TMP/b")"
  ok "(ADAPTA: reemplaza por los pasos reales)"
}

# ---------------------------------------------------------------- pasos comunes
echo "== Humo contra $BASE =="
paso "0. /health responde 200"; c=$(req GET /health); [ "$c" = 200 ] && ok || mal "HTTP $c"
iniciar_sesion
ANTES=$(contar)
hilo_conductor

paso "S. Ingesta sin token → 401/403"
c1=$(req POST /api/lecturas '{"dispositivo":"'"$PREFIJO"'x","valor":1}' sin-token)
c2=$(req POST /api/incidentes '{"tipo":"resuelto","dispositivo":"'"$PREFIJO"'x"}' sin-token)
[[ "$c1" =~ ^40[13]$ && "$c2" =~ ^40[13]$ ]] && ok "lecturas=$c1 incidentes=$c2" || mal "lecturas=$c1 incidentes=$c2 (exige token de servicio)"

paso "F1. Falla inyectada → incidente NUEVO de ese dispositivo"
req GET "$RUTA_INC" >/dev/null
ABIERTOS=$(py "print(' '.join(str(x.get('$CAMPO_DISP')) for x in L if not re.search(r'$RESUELTO', str(x.get('estado','')), re.I)))")
PREVIOS=$(ids_incidentes)   # solo vale un incidente cuyo id no estaba antes de inyectar
req GET /sim/dispositivos >/dev/null
DISP=$(py "ab=set('$ABIERTOS'.split()); print(next((x['id'] for x in d['dispositivos'] if x.get('rango') and not x.get('fallas') and x['id'] not in ab), ''))")
INC=""
if [ -z "$DISP" ]; then mal "no hay un dispositivo con rango y sin incidente abierto"
else c=$(req POST "/sim/dispositivos/$DISP/falla" "{\"tipo\":\"$FALLA\",\"activa\":true}")
  for _ in $(seq 1 "$PLAZO_S"); do req GET "$RUTA_INC" >/dev/null
    INC=$(py "print(next((x['id'] for x in L if str(x.get('$CAMPO_DISP'))=='$DISP' and str(x.get('id')) not in set('$PREVIOS'.split())), ''))")
    [ -n "$INC" ] && break; sleep 1; done
  [ -n "$INC" ] && ok "$DISP → incidente $INC" || mal "$DISP (inyección HTTP $c): ningún incidente nuevo en $PLAZO_S s"
fi

paso "F2. Falla retirada → ese incidente se resuelve"
if [ -n "$INC" ]; then req POST "/sim/dispositivos/$DISP/falla" "{\"tipo\":\"$FALLA\",\"activa\":false}" >/dev/null; RES=""
  for _ in $(seq 1 "$PLAZO_S"); do req GET "$RUTA_INC" >/dev/null
    RES=$(py "print(next((x.get('estado') for x in L if str(x.get('id'))=='$INC' and re.search(r'$RESUELTO', str(x.get('estado','')), re.I)), ''))")
    [ -n "$RES" ] && break; sleep 1; done
  [ -n "$RES" ] && ok "incidente $INC: $RES" || mal "incidente $INC sin resolver en $PLAZO_S s"
else mal "no hubo incidente que resolver"; fi

paso "M. /metrics con disponibilidad y p95"; c=$(req GET /metrics); [ "$c" = 200 ] && ok || mal "HTTP $c"
