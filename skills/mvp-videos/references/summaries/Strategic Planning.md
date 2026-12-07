<!-- hash: ae1bd2f83069 -->
# Strategic planning — summary for MVP

## 01 - Origin of strategy: classical vs. modern
(source: general knowledge)

**Key concepts**
- Military origin: strategos ("general"), Sun Tzu (know the rival, win without fighting), Clausewitz (1832, uncertainty).
- Company: Chandler (1962) and Ansoff (1965): strategy = long-term goals + resource allocation; Porter (1980) competitive advantage; Mintzberg (1994) emergent strategy.
- Classical: formal, deliberate, top-down, SWOT, 3–5-year plans, stable environment. Modern: emergent, participative, agile, short cycles, VUCA environment.
- Mintzberg: `Pretendida = Deliberada + No realizada`; `Realizada = Deliberada + Emergente`; 5 Ps: plan, ploy, pattern, position, perspective.
- Example: 10 intended, 6 executed, 4 unrealized, 3 emergent → realized 9, deliberate % 6/9 ≈ 67 %.
- Levels: corporate (in which businesses?) → business (how to compete?) → functional (marketing, operations, finance, IT); each level aligned with the one above.

**Rules applicable to a software product**
- Record the roadmap as intended initiatives and mark each one as executed, unrealized or emergent at the close of each cycle.
- Calculate and report the deliberate % (deliberate / realized) per cycle.
- Work in short cycles with experimentation (modern view) instead of a fixed 3–5-year plan.
- Link each functional IT decision to the business strategy it supports.

**Suggested artifacts**
- Intended/deliberate/unrealized/emergent table with the deliberate % calculation.
- Table of strategy levels (corporate, business, functional) with examples.

## 02 - Corporate, generic and competitive strategies
(source: general knowledge)

**Key concepts**
- Corporate: growth (penetration, expansion, diversification, mergers), integration (vertical/horizontal), stability, reduction (restructuring, divestment, liquidation).
- Ansoff: penetration (current product and market, low risk), market development and product development (medium risk), diversification (both new, high risk). E.g., 10 M × +5 % = 10.5 M.
- Porter: cost leadership, differentiation, cost focus, differentiation focus; "stuck in the middle" = without an advantage.
- Costs: lower unit cost, scale, standardization; risk of copying. Differentiation: unique product, premium price; risk that it is not valued or is imitated.
- Positions: leader ≈ 40 %, challenger ≈ 25 %, follower ≈ 20 %, niche ≈ 15 %. Offensive: frontal, flank, encirclement, guerrilla; defensive: position, flank, preventive, counteroffensive.
- Margin = price − cost; e.g., A: 80 − 60 = 20 (25 %); B: 130 − 90 = 40 (30.8 %).

**Rules applicable to a software product**
- Choose and document a single generic strategy (cost, differentiation or focus) for the product; do not become "stuck in the middle".
- Classify each new feature or market in the Ansoff matrix and assign it a risk level.
- Calculate margin = price − cost and margin/price for each pricing plan.

**Suggested artifacts**
- Ansoff matrix with the growth options ordered by risk.
- Margin table per plan (cost, price, margin, margin/price).

## 03 - Vision, mission, values and culture
(source: general knowledge)

**Key concepts**
- Vision: where to get to? (5–10 years or more). Mission: what do we exist for? (what, for whom, how). Values: how do we behave? Objectives: measurable and time-bound.
- Good vision: brief, inspiring but achievable, clear horizon (e.g., 2030), scope and ambition, shared.
- Mission: what we do, for whom, where, how, for what.
- Schein: artifacts (visible) → espoused values (what is said) → basic assumptions (unconscious).
- Cameron and Quinn: clan, adhocracy, market, hierarchy; "culture eats strategy for breakfast".
- Mission checklist: 0/1/2 per criterion; e.g., 9/10 = 90 % → solid.

**Rules applicable to a software product**
- Write the product mission with the 5 elements (what, for whom, where, how, for what) and score it with the 0–2 checklist; target ≥ 9/10.
- Set a vision with an explicit time horizon and scope.
- Express the product objectives as measurable targets with a deadline.

**Suggested artifacts**
- Mission evaluation table (criterion, score 0–2, total %).
- Vision statement with target year.

## 04 - The strategist's toolkit: PESTEL, Porter, SWOT and matrices
(source: general knowledge)

**Key concepts**
- PESTEL: political, economic, social, technological, ecological, legal (e.g., data protection); each factor as an opportunity or threat, with impact and probability.
- Five forces: rivalry, new entrants, substitutes, supplier power, customer power; high forces → less attractive industry.
- SWOT: S/W internal, O/T external; crossed: SO offensive, ST defensive, WO reorientation, WT survival.
- BCG: star, cash cow, question mark, dog; relative share = own share / largest competitor's share (cutoff 1.0); typical growth cutoff 10 %.
- EFE: Σ weight × rating (1–4), weights sum to 1.00; average 2.5; e.g., total 3.00 > 2.5 → responds well.

**Rules applicable to a software product**
- Include the legal data protection factor in the product's PESTEL analysis.
- Build a crossed SWOT and derive at least one strategy per quadrant (SO, ST, WO, WT).
- Verify that the EFE weights sum to 1.00 and compare the total against 2.5.

**Suggested artifacts**
- PESTEL table with impact and probability.
- Five forces table, crossed SWOT, BCG matrix with relative share calculation and EFE matrix.

## 05 - Value-based strategy and the canvases
(source: general knowledge)

**Key concepts**
- Value Proposition Canvas: customer profile (jobs, pains, gains) and value map (products and services, pain relievers, gain creators); fit when pain relievers/gain creators respond to pains/gains.
- Business Model Canvas, 9 blocks: segments, value proposition, channels, relationships, revenue (customer side); resources, activities, partners, costs (operation side).
- Red ocean (competing in a saturated market) vs. blue ocean (new space, differentiation and low cost at the same time).
- ERIC: eliminate and reduce lower costs; raise and create increase value. Process: current curve → ERIC → new curve → canvas.

**Rules applicable to a software product**
- Map each feature to a specific customer pain or gain; eliminate the ones that do not fit.
- Complete the 9 BMC blocks before committing the MVP scope.
- Apply ERIC to the scope: explicitly list what is eliminated, reduced, raised and created relative to the competition.

**Suggested artifacts**
- Value Proposition Canvas, Business Model Canvas, ERIC matrix and value curve.

## 06 - Innovation as strategy and competitive advantage
(source: general knowledge)

**Key concepts**
- Incremental (gradual improvements, low risk) vs. disruptive (Christensen: redefines the market from underserved niches, high risk).
- Types: product, process, business model (e.g., subscription instead of sale), organizational; the advantage that is hardest to copy is usually in the business model.
- Funnel: ideas → filter → prototype → pilot → scale.
- Three horizons: H1 core (short), H2 adjacent (medium), H3 transformational (long).
- VRIO: not valuable → disadvantage; not rare → parity; imitable → temporary advantage; not organized → not exploited; yes to all 4 → sustainable.

**Rules applicable to a software product**
- Validate each idea with a prototype and a pilot in the real market before scaling it.
- Filter the idea backlog with explicit strategic criteria.
- Evaluate the product's differentiating resource with VRIO and document the result.

**Suggested artifacts**
- Innovation funnel with stages, VRIO table, H1/H2/H3 portfolio.

## 07 - Business models, execution and measurement: BSC and OKR
(source: general knowledge)

**Key concepts**
- Sequence: business model → validated value proposition → business plan → financial projections → execution and control.
- BSC (Kaplan and Norton): financial (profitability, revenue), customer (satisfaction, retention), internal processes (cycle time, quality), learning and growth (training, innovation).
- Cause-effect strategy map: learning → processes → customer → financial (from the bottom up).
- OKR: qualitative, ambitious objective with a deadline; 3 to 5 measurable KRs with a number and a target; quarterly cycles; ~70 % achievement is already good.
- BSC measures the system; OKR focuses the change. E.g., KR: NPS from 40 to 60, sales +15 %, delivery < 3 min.

**Rules applicable to a software product**
- Define each product objective with 3 to 5 measurable KRs (baseline value, target and quarterly deadline).
- Assign at least one indicator to each BSC perspective (e.g., retention under customer, cycle time under processes).
- Instrument the product to automatically measure the defined KPIs/KRs.
- Validate the value proposition with customers before the plan and the projections.

**Suggested artifacts**
- OKR table (objective, KR, current value, target), BSC table with one indicator per perspective and strategy map.

## Application to the MVP
The course is about management, not technical topics; apply it to the MVP as a framework for product and measurement, not implementation.
1. Define 1 quarterly objective with 3–5 measurable KRs (baseline value → target) and instrument its measurement in the product.
2. Write the product mission with what, for whom, where, how and for what; score it ≥ 9/10.
3. Complete the Value Proposition Canvas and map each MVP feature to a customer pain or gain.
4. Apply ERIC to the scope: list what is eliminated and reduced (cost) and what is raised and created (value).
5. Choose an explicit Porter generic strategy to avoid becoming "stuck in the middle".
6. Assign one indicator per BSC perspective (retention, cycle time, revenue, learning).
7. Validate with a prototype and a pilot before scaling (innovation funnel).
8. Include data protection as a legal factor in the product's PESTEL.
9. Record deliberate and emergent initiatives per cycle to measure the deliberate %.
