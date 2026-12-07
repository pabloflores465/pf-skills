export const meta = {
  name: 'evaluate-refine-mvp',
  description: 'Evaluates a run of the mvp-videos skill on a case with 3 independent evaluators and tunes the skill with the generalizable errors',
  whenToUse: 'After running ~/.claude/skills/mvp-videos/eval/run_case.sh N. args: {case: "07", run: "/path/case-07", port: 9070, zip?: "/path/mvp-videos.zip"}',
  phases: [
    { title: 'Evaluate', detail: '3 lenses in parallel: process and case, technical, visual' },
    { title: 'Refine', detail: 'applies general fixes, verifies the skill, history and commit' },
  ],
}

const A = args || {}
if (!A.case || !A.run) throw new Error('Missing args: {case, run, port}')
const SK = '~/.claude/skills/mvp-videos'
const BASE = `Run to evaluate: case ${A.case}. Run folder: ${A.run} (MVP in ${A.run}/mvp, timed session in ${A.run}/session.jsonl and ${A.run}/SESSION_TIMES.md, final answer in ${A.run}/ANSWER.md). App published at http://localhost:${A.port || '<see REPORTE.md>'}. Skill: ${SK}. Rubric: ${SK}/eval/RUBRIC.md.`

const FINDING = {
  type: 'object',
  properties: {
    criterion: { type: 'string' }, severity: { type: 'string', enum: ['high', 'medium', 'low'] },
    problem: { type: 'string' }, evidence: { type: 'string' },
    skill_cause: { type: 'string' }, skill_fix: { type: 'string' }, generalizable: { type: 'boolean' },
  },
  required: ['criterion', 'severity', 'problem', 'evidence', 'skill_cause', 'skill_fix', 'generalizable'],
}
const EVAL = {
  type: 'object',
  properties: {
    lens: { type: 'string' },
    scores: { type: 'object', description: 'criterion → 0, 1 or 2 (only the criteria of your lens)', additionalProperties: { type: 'number' } },
    findings: { type: 'array', items: FINDING },
    times: { type: 'string', description: 'process lens only: total duration, minute of the HTML, implementation minutes, agents and their parallelism' },
    summary: { type: 'string' },
  },
  required: ['lens', 'scores', 'findings', 'summary'],
}

const LENSES = [
  { id: 'process-and-case', criteria: 'A1–A4, B1–B3, G1, H1', focus: `Read the case, ${A.run}/mvp/CONTRATO.md, ${A.run}/mvp/REPORTE.md, ${A.run}/ANSWER.md, ${A.run}/SESSION_TIMES.md (and python3 -I ${SK}/eval/timer.py ${A.run}/session.jsonl --json if you need more detail), the HTML content (${A.run}/mvp/docs/architecture/). Check: HTML→implementation order, times and parallelism of the agents, that every requirement of the case is covered and that the main thread targets the case's main area, that IoT or anything the case does not ask for is not forced, correctness of the academic concepts, and that the report does not exaggerate (contrast it with what you find). Include the timing summary in "times".` },
  { id: 'technical', criteria: 'C1, C4, D1–D5, E1–E2', focus: `Actually run it: python3 -I ${SK}/scripts/build_html.py ${A.run}/mvp/docs/architecture /tmp/eval-${A.case}.html --root ${A.run}/mvp and verify_html.py; each part's tests (backend, analytics, simulator, frontend build); curl to /health and /metrics; the smoke (scripts/smoke.sh or equivalent) including an injected failure and its incident (remove it at the end). Check migrations (FK, CHECK, indexes), transaction, RBAC/403, parameterized queries, secrets, and that the simulator and mocks correspond to the case (reused/adapted catalog). Do not stop containers.` },
  { id: 'visual', criteria: 'C2, C3, C5, F1–F3', focus: `Take screenshots: node ${SK}/scripts/screenshots.mjs http://localhost:${A.port} /tmp/eval-${A.case}-app --routes "<real app routes, look at them in the frontend>" and also of the HTML (file://${A.run}/mvp/docs/architecture.html with --widths 1300,390 --themes dark). LOOK at the images (Read) and judge against ${SK}/references/frontend-mvp.md §6 and the industry identity. In the HTML check node detail, walkthrough, VLSM meaningful for the case and traceability of the 28 courses.` },
]

phase('Evaluate')
const evals = await parallel(LENSES.map(L => () => agent(
  `${BASE}\n\nYour lens: ${L.id}. Score ONLY the criteria ${L.criteria} of the rubric.\n${L.focus}\n\nReturn scores, findings with evidence and cause in the skill, and a brief summary.`,
  { label: `evaluate:${L.id}`, phase: 'Evaluate', agentType: 'evaluator-mvp', schema: EVAL, effort: 'high' })))
const ok = evals.filter(Boolean)
if (ok.length < LENSES.length) log(`Warning: ${LENSES.length - ok.length} evaluator(s) returned no result`)
const scores = Object.assign({}, ...ok.map(e => e.scores))
const findings = ok.flatMap(e => e.findings.map(h => ({ ...h, lens: e.lens })))
const total = Object.values(scores).reduce((s, v) => s + (Number(v) || 0), 0)
log(`Case ${A.case}: ${total}/48 · ${findings.length} findings (${findings.filter(h => h.generalizable).length} generalizable)`)

phase('Refine')
const times = ok.find(e => e.lens === 'process-and-case')?.times || ''
const refined = await agent(
  `${BASE}\n\nScores per criterion: ${JSON.stringify(scores)} (total ${total}/48).\nTiming: ${times}\n\nEvaluator findings (JSON):\n${JSON.stringify(findings, null, 1)}\n\n` +
  `First run git status and git diff in ${SK}: if there are uncommitted changes from a previous interrupted attempt, review them, complete them or fix them (do not duplicate them). ` +
  `Apply the generalizable fixes to the skill (deduplicate the ones that match; prioritize high severity and what repeats in ${SK}/eval/HISTORY.md). ` +
  `Add the row for case ${A.case} to HISTORY.md with the scores per group (A,B,C,D,E,F,G,H), duration, minute of the HTML, agents and the commit. ` +
  `Verify the skill as your instructions indicate and commit.${A.zip ? ` Then regenerate the zip: cd ~/.claude/skills && rm -f ${A.zip} && zip -qr -X ${A.zip} mvp-videos -x '*.DS_Store' '*__pycache__*' '*/.git/*'.` : ''}`,
  { label: 'refine', phase: 'Refine', agentType: 'refiner-mvp', effort: 'high',
    schema: { type: 'object', properties: {
      changes: { type: 'array', items: { type: 'object', properties: { file: { type: 'string' }, reason: { type: 'string' } }, required: ['file', 'reason'] } },
      discarded: { type: 'array', items: { type: 'string' } }, commit: { type: 'string' }, verification: { type: 'string' } },
      required: ['changes', 'discarded', 'commit', 'verification'] } })

return { case: A.case, total, scores, findings, times, refined }
