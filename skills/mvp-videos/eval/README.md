# Evaluating and tuning the skill with cases

This cycle repeats case by case: **solve → time → evaluate → tune**. Each round
leaves the skill a little better and is recorded in `HISTORY.md` and in `git log`.

## 1. Solve a case with the real skill (≈ 40–60 min)

```bash
~/.claude/skills/mvp-videos/eval/run_case.sh 7            # eval/cases/case-07.md
~/.claude/skills/mvp-videos/eval/run_case.sh /path/other-case.md ~/mvp-evaluacion 30
```

The script opens a headless Claude Code session that invokes `/mvp-videos` just as
a person would. It leaves in `~/mvp-evaluacion/case-NN/`:
- `session.jsonl`: every event with its time;
- `SESSION_TIMES.md`: milestones, each subagent with its duration and how many ran in
  parallel, and the slowest tools;
- `ANSWER.md`;
- the MVP in `mvp/`, with its containers running on port `9000 + N × 10`.

## 2. Evaluate and tune (saved workflow)

In Claude Code, ask: "run the evaluate-refine-mvp workflow with args
`{case: "07", run: "~/mvp-evaluacion/case-07", port: 9070}`". It also works by passing
`scriptPath: ~/.claude/workflows/evaluate-refine-mvp.js`; there is a copy in this folder.

- **3 evaluators in parallel** (agent `evaluator-mvp`), each with one lens:
  - process and case;
  - technical (runs tests, smoke and failures);
  - visual (frontend and HTML screenshots).
  They score with `RUBRIC.md` (48 points) and explain which skill instruction caused each
  error.
- **1 tuner** (agent `refiner-mvp`):
  - applies only general fixes;
  - verifies the skill (simulator tests, HTML generator, scripts);
  - adds the row to `HISTORY.md` and makes the commit.

## 3. Clean up

```bash
docker compose -p eval-case-07 down -v
```

## Files

| File | What it is |
|---|---|
| `cases/case-01.md` … `case-15.md` | The 15 cases from the private exam practice material |
| `RUBRIC.md` | 24 criteria (A process · B case · C HTML · D implementation · E simulation · F frontend · G academic · H honesty) |
| `run_case.sh`, `mark_time.py`, `timer.py` | Timed run |
| `evaluate-refine-mvp.js`, `evaluator-mvp.md`, `refiner-mvp.md` | Copies of the workflow and the agents (the originals are in `~/.claude/workflows/` and `~/.claude/agents/`) |
| `HISTORY.md` | One row per evaluated case: scores, times and tuning commit |
