#!/bin/bash
# Resuelve un caso con la skill real, en una sesión de Claude Code sin interfaz, y la cronometra.
# Uso: correr_caso.sh RUTA_O_NUMERO_DE_CASO [CARPETA_BASE] [MINUTOS]
#   correr_caso.sh 7                      → eval/casos/caso-07.md en ~/mvp-evaluacion/caso-07
#   correr_caso.sh /ruta/mi-caso.md ~/x   → caso propio
# Deja: sesion.jsonl (eventos con hora), sesion.err, TIEMPOS_SESION.md, RESPUESTA.md y el MVP en mvp/.
set -u
SK="$(cd "$(dirname "$0")/.." && pwd)"
ARG="$1"; BASE="${2:-$HOME/mvp-evaluacion}"; MIN="${3:-30}"
if [[ "$ARG" =~ ^[0-9]+$ ]]; then NN=$(printf %02d "$((10#$ARG))"); CASO="$SK/eval/casos/caso-$NN.md"; else CASO="$(cd "$(dirname "$ARG")" && pwd)/$(basename "$ARG")"; NN=$(basename "$ARG" .md); fi
[ -f "$CASO" ] || { echo "No existe el caso: $CASO"; exit 2; }
RUN="$BASE/caso-$NN"; mkdir -p "$RUN"; cd "$RUN" || exit 2
N=$((10#${NN//[^0-9]/} + 0)); PUERTO=$((9000 + N * 10))
read -r -d '' CONTEXTO <<EOF
Esta es una EVALUACIÓN AUTOMATIZADA de la skill mvp-videos: no hay ningún usuario mirando.
- No preguntes nada (no hay quién responda): decide lo más razonable y anota los supuestos en el CONTRATO.
- No publiques artifacts ni nada en servicios externos (tampoco en GitHub: va --sin-repo); entrega el HTML como archivo local.
- Puertos para no chocar con otras ejecuciones: el único puerto publicado en el host es $PUERTO (Nginx/app). Si necesitas exponer algo más, usa $((PUERTO+1)) a $((PUERTO+9)). Nombre del proyecto de compose: eval-caso-$NN.
- Lanza los subagentes en PRIMER PLANO (run_in_background: false), varios en un mismo mensaje cuando sean independientes, para que corran en paralelo y se puedan cronometrar.
- Al terminar deja los contenedores corriendo (los evaluadores los revisan) y escribe OUT/REPORTE.md con lo que la Fase de cierre pide responder, incluida la tabla de OUT/TIEMPOS.md.
EOF
date +%s > "$RUN/.t_inicio"
echo "Caso $NN → $RUN (puerto $PUERTO, $MIN min de implementación)"
CAF=""; command -v caffeinate >/dev/null && CAF="caffeinate -dimsu"   # macOS: que no se duerma la máquina a mitad de la corrida
$CAF claude -p "/mvp-videos $CASO --salida $RUN/mvp --minutos $MIN --sin-repo" \
  --permission-mode bypassPermissions --output-format stream-json --verbose \
  --append-system-prompt "$CONTEXTO" \
  2> "$RUN/sesion.err" | python3 -u "$SK/eval/marcar_tiempo.py" > "$RUN/sesion.jsonl"
date +%s > "$RUN/.t_fin"
python3 -I "$SK/eval/cronometro.py" "$RUN/sesion.jsonl" > "$RUN/TIEMPOS_SESION.md" 2>&1
python3 -I - "$RUN/sesion.jsonl" > "$RUN/RESPUESTA.md" <<'PY'
import json, sys
fin = [json.loads(l) for l in open(sys.argv[1], encoding="utf-8") if '"type": "result"' in l or '"type":"result"' in l]
print(fin[-1].get("result", "(sin respuesta final)") if fin else "(la sesión no terminó con un resultado)")
PY
echo "Listo: $RUN (ver TIEMPOS_SESION.md)"
