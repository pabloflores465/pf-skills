#!/bin/bash
# Solves a case with the real skill, in a headless Claude Code session, and times it.
# Usage: run_case.sh CASE_PATH_OR_NUMBER [BASE_FOLDER] [MINUTES]
#   run_case.sh 7                      → eval/cases/case-07.md in ~/mvp-evaluacion/case-07
#   run_case.sh /path/my-case.md ~/x   → custom case
# Leaves: session.jsonl (events with time), session.err, SESSION_TIMES.md, ANSWER.md and the MVP in mvp/.
set -u
SK="$(cd "$(dirname "$0")/.." && pwd)"
ARG="$1"; BASE="${2:-$HOME/mvp-evaluacion}"; MIN="${3:-30}"
if [[ "$ARG" =~ ^[0-9]+$ ]]; then NN=$(printf %02d "$((10#$ARG))"); CASE="$SK/eval/cases/case-$NN.md"; else CASE="$(cd "$(dirname "$ARG")" && pwd)/$(basename "$ARG")"; NN=$(basename "$ARG" .md); fi
[ -f "$CASE" ] || { echo "Case does not exist: $CASE"; exit 2; }
RUN="$BASE/case-$NN"; mkdir -p "$RUN"; cd "$RUN" || exit 2
N=$((10#${NN//[^0-9]/} + 0)); PORT=$((9000 + N * 10))
read -r -d '' CONTEXT <<EOF
This is an AUTOMATED EVALUATION of the mvp-videos skill: there is no user watching.
- Do not ask anything (there is no one to answer): decide the most reasonable thing and record the assumptions in the CONTRATO.
- Do not publish artifacts or anything to external services (nor to GitHub: it goes --no-repo); deliver the HTML as a local file.
- Ports to avoid clashing with other runs: the only port published on the host is $PORT (Nginx/app). If you need to expose something else, use $((PORT+1)) to $((PORT+9)). Compose project name: eval-case-$NN.
- Launch subagents in the FOREGROUND (run_in_background: false), several in the same message when they are independent, so they run in parallel and can be timed.
- When done, leave the containers running (the evaluators check them) and write OUT/REPORTE.md with what the closing phase asks you to answer, including the OUT/TIMES.md table.
EOF
date +%s > "$RUN/.t_start"
echo "Case $NN → $RUN (port $PORT, $MIN min of implementation)"
CAF=""; command -v caffeinate >/dev/null && CAF="caffeinate -dimsu"   # macOS: keep the machine from sleeping mid-run
$CAF claude -p "/mvp-videos $CASE --output $RUN/mvp --minutes $MIN --no-repo" \
  --permission-mode bypassPermissions --output-format stream-json --verbose \
  --append-system-prompt "$CONTEXT" \
  2> "$RUN/session.err" | python3 -u "$SK/eval/mark_time.py" > "$RUN/session.jsonl"
date +%s > "$RUN/.t_end"
python3 -I "$SK/eval/timer.py" "$RUN/session.jsonl" > "$RUN/SESSION_TIMES.md" 2>&1
python3 -I - "$RUN/session.jsonl" > "$RUN/ANSWER.md" <<'PY'
import json, sys
final = [json.loads(line) for line in open(sys.argv[1], encoding="utf-8") if '"type": "result"' in line or '"type":"result"' in line]
print(final[-1].get("result", "(no final response)") if final else "(the session did not finish with a result)")
PY
echo "Done: $RUN (see SESSION_TIMES.md)"
