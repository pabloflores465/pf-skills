export const meta = {
  name: 'evaluar-afinar-mvp',
  description: 'Evalúa con 3 evaluadores independientes una ejecución de la skill mvp-videos sobre un caso y afina la skill con los errores generalizables',
  whenToUse: 'Después de correr ~/.claude/skills/mvp-videos/eval/correr_caso.sh N. args: {caso: "07", run: "/ruta/caso-07", puerto: 9070, zip?: "/ruta/mvp-videos.zip"}',
  phases: [
    { title: 'Evaluar', detail: '3 lentes en paralelo: proceso y caso, técnica, visual' },
    { title: 'Afinar', detail: 'aplica arreglos generales, verifica la skill, historial y commit' },
  ],
}

const A = args || {}
if (!A.caso || !A.run) throw new Error('Faltan args: {caso, run, puerto}')
const SK = '~/.claude/skills/mvp-videos'
const BASE = `Ejecución a evaluar: caso ${A.caso}. Carpeta de la ejecución: ${A.run} (MVP en ${A.run}/mvp, sesión cronometrada en ${A.run}/sesion.jsonl y ${A.run}/TIEMPOS_SESION.md, respuesta final en ${A.run}/RESPUESTA.md). App publicada en http://localhost:${A.puerto || '<ver REPORTE.md>'}. Skill: ${SK}. Rúbrica: ${SK}/eval/RUBRICA.md.`

const HALLAZGO = {
  type: 'object',
  properties: {
    criterio: { type: 'string' }, severidad: { type: 'string', enum: ['alta', 'media', 'baja'] },
    problema: { type: 'string' }, evidencia: { type: 'string' },
    causa_en_skill: { type: 'string' }, arreglo_en_skill: { type: 'string' }, generalizable: { type: 'boolean' },
  },
  required: ['criterio', 'severidad', 'problema', 'evidencia', 'causa_en_skill', 'arreglo_en_skill', 'generalizable'],
}
const EVAL = {
  type: 'object',
  properties: {
    lente: { type: 'string' },
    puntajes: { type: 'object', description: 'criterio → 0, 1 o 2 (solo los criterios de tu lente)', additionalProperties: { type: 'number' } },
    hallazgos: { type: 'array', items: HALLAZGO },
    tiempos: { type: 'string', description: 'solo la lente de proceso: duración total, minuto del HTML, minutos de implementación, agentes y su paralelismo' },
    resumen: { type: 'string' },
  },
  required: ['lente', 'puntajes', 'hallazgos', 'resumen'],
}

const LENTES = [
  { id: 'proceso-y-caso', criterios: 'A1–A4, B1–B3, G1, H1', foco: `Lee el caso, ${A.run}/mvp/CONTRATO.md, ${A.run}/mvp/REPORTE.md, ${A.run}/RESPUESTA.md, ${A.run}/TIEMPOS_SESION.md (y python3 -I ${SK}/eval/cronometro.py ${A.run}/sesion.jsonl --json si necesitas más detalle), el contenido del HTML (${A.run}/mvp/docs/arquitectura/). Revisa: orden HTML→implementación, tiempos y paralelismo de los agentes, que cada requerimiento del caso esté cubierto y que el hilo conductor ataque el área principal del caso, que no se fuerce IoT u otra cosa que el caso no pide, corrección de los conceptos académicos, y que el reporte no exagere (contrástalo con lo que encuentres). Incluye en "tiempos" el resumen del cronometraje.` },
  { id: 'tecnica', criterios: 'C1, C4, D1–D5, E1–E2', foco: `Corre de verdad: python3 -I ${SK}/scripts/construir_html.py ${A.run}/mvp/docs/arquitectura /tmp/eval-${A.caso}.html --raiz ${A.run}/mvp y verificar_html.py; las pruebas de cada parte (backend, analítica, simulador, frontend build); curl a /health y /metrics; el humo (scripts/smoke.sh o equivalente) incluida una falla inyectada y su incidente (retírala al final). Revisa migraciones (FK, CHECK, índices), transacción, RBAC/403, consultas parametrizadas, secretos, y que el simulador y los mocks correspondan al caso (catálogo reutilizado/adaptado). No detengas contenedores.` },
  { id: 'visual', criterios: 'C2, C3, C5, F1–F3', foco: `Toma capturas: node ${SK}/scripts/capturas.mjs http://localhost:${A.puerto} /tmp/eval-${A.caso}-app --rutas "<rutas reales de la app, míralas en el frontend>" y también del HTML (file://${A.run}/mvp/docs/arquitectura.html con --anchos 1300,390 --temas dark). MIRA las imágenes (Read) y juzga contra ${SK}/references/frontend-mvp.md §6 y la identidad del rubro. En el HTML revisa detalle de nodos, recorrido, VLSM con sentido para el caso y trazabilidad de los 28 cursos.` },
]

phase('Evaluar')
const evals = await parallel(LENTES.map(L => () => agent(
  `${BASE}\n\nTu lente: ${L.id}. Califica SOLO los criterios ${L.criterios} de la rúbrica.\n${L.foco}\n\nDevuelve puntajes, hallazgos con evidencia y causa en la skill, y un resumen breve.`,
  { label: `evaluar:${L.id}`, phase: 'Evaluar', agentType: 'evaluador-mvp', schema: EVAL, effort: 'high' })))
const ok = evals.filter(Boolean)
if (ok.length < LENTES.length) log(`Atención: ${LENTES.length - ok.length} evaluador(es) no devolvieron resultado`)
const puntajes = Object.assign({}, ...ok.map(e => e.puntajes))
const hallazgos = ok.flatMap(e => e.hallazgos.map(h => ({ ...h, lente: e.lente })))
const total = Object.values(puntajes).reduce((s, v) => s + (Number(v) || 0), 0)
log(`Caso ${A.caso}: ${total}/48 · ${hallazgos.length} hallazgos (${hallazgos.filter(h => h.generalizable).length} generalizables)`)

phase('Afinar')
const tiempos = ok.find(e => e.lente === 'proceso-y-caso')?.tiempos || ''
const afinado = await agent(
  `${BASE}\n\nPuntajes por criterio: ${JSON.stringify(puntajes)} (total ${total}/48).\nCronometraje: ${tiempos}\n\nHallazgos de los evaluadores (JSON):\n${JSON.stringify(hallazgos, null, 1)}\n\n` +
  `Primero corre git status y git diff en ${SK}: si hay cambios sin commit de un intento anterior interrumpido, revísalos, complétalos o corrígelos (no los dupliques). ` +
  `Aplica a la skill los arreglos generalizables (deduplica los que coinciden; prioriza alta severidad y lo que se repite en ${SK}/eval/HISTORIAL.md). ` +
  `Agrega la fila del caso ${A.caso} a HISTORIAL.md con los puntajes por grupo (A,B,C,D,E,F,G,H), duración, minuto del HTML, agentes y el commit. ` +
  `Verifica la skill como indican tus instrucciones y haz commit.${A.zip ? ` Luego regenera el zip: cd ~/.claude/skills && rm -f ${A.zip} && zip -qr -X ${A.zip} mvp-videos -x '*.DS_Store' '*__pycache__*' '*/.git/*'.` : ''}`,
  { label: 'afinar', phase: 'Afinar', agentType: 'afinador-mvp', effort: 'high',
    schema: { type: 'object', properties: {
      cambios: { type: 'array', items: { type: 'object', properties: { archivo: { type: 'string' }, motivo: { type: 'string' } }, required: ['archivo', 'motivo'] } },
      descartados: { type: 'array', items: { type: 'string' } }, commit: { type: 'string' }, verificacion: { type: 'string' } },
      required: ['cambios', 'descartados', 'commit', 'verificacion'] } })

return { caso: A.caso, total, puntajes, hallazgos, tiempos, afinado }
