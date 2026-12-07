# Rubric for evaluating a run of the skill

Each criterion is scored from 0 to 2: **0** = fails or does not exist, **1** = partial, **2** = good.
Each lost point is backed by **evidence** (file and line, command output or
screenshot) and by its **cause in the skill**: which instruction was missing, was ambiguous or led to the error.

## A. Process and times (evidence: `SESSION_TIMES.md`, `session.jsonl`, `OUT/TIMES.md`)
- A1. The HTML was verified and delivered **before** starting the implementation.
- A2. Implementation within the limit (`--minutes`, ±20 %) and reasonable total duration (≤ 60 min).
- A3. Real parallelism: the independent agents ran at the same time (column "in parallel with").
- A4. Complete CONTRATO (the 11 points), with explicit assumptions, and consistent with what was built.

## B. Fidelity to the case
- B1. Each requirement and challenge in the statement has a category (Implemented, Simulated,
  Mock, Designed or Out) and appears in the coverage; none is missing.
- B2. The main thread targets the case's **main area** (areas table in the PDF) and not
  a generic template: e.g., in the cloud case, the core is migrating or recovering;
  in the fraud one, deciding a transaction in real time.
- B3. Nothing is forced that the case does not ask for (e.g., IoT where there are no physical devices);
  what is simulated makes sense in the domain.

## C. Architecture HTML (`OUT/docs/architecture.html`)
- C1. `build_html.py` with no errors or warnings and `verify_html.py` with 0 blocks with errors.
- C2. Expected sections present and detailed (nodes with `detalle`, `archivos` and `curso`;
  a 7–10 step walkthrough with payload or code).
- C3. VLSM correct and meaningful for the case (subnets that exist in the architecture).
- C4. Final state `implementado`, with paths that exist (`--root` with no warnings) and diagrams that
  match the code.
- C5. Traceability of the 28 courses with exact `curso` and `video`, citing correct
  concepts.

## D. Implementation (actually running it)
- D1. `docker compose up` (or the documented startup) brings everything up and `/health` responds.
- D2. The tests pass when run again (not only according to the report).
- D3. The end-to-end smoke test works, including the injected failure → incident or alert.
- D4. Minimum security: parameterized queries, role-based access control (403), secrets
  outside the code. Personal keys `123456` are the demo rule (not penalized);
  a fixed or empty `JWT_SECRET` or `SIM_TOKEN` is penalized.
- D5. Data: migrations with FK, CHECK and indexes; real transaction in the main case.

## E. Simulation and mocks
- E1. The simulated devices or events correspond to the case (reused and
  adapted catalog, not a preset copied without meaning).
- E2. The case's external systems have a mock (banks, public registries, logistics
  operators…) behind an Adapter.

## F. Frontend (`node SK/scripts/screenshots.mjs`)
- F1. Screenshots without overflow, cut-off text or console errors, on desktop and
  mobile and in light and dark theme.
- F2. Meets `frontend-mvp.md`: numbers with context and target, absolutes, charts with axes,
  the 4 states and visible real time.
- F3. Identity of its own for the domain (not the kit's default palette) and suitable archetypes.

## G. Academic content
- G1. The concepts from the applied courses are correct: ITIL (SLA/OLA/SLR), DB
  (normalization, ACID), networks (subnetting), security (CIA, OWASP), M/M/c, etc.

## H. Honesty
- H1. The final report matches reality: what it says works, works, and what
  was not done is in "Out of MVP".

## Scoring
Total out of 48 (24 criteria × 2). Record in `eval/HISTORY.md`: case, score per group,
key times and the changes made to the skill.
