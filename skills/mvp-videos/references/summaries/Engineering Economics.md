<!-- hash: 1bc78f70e8d4 -->
# Engineering Economics — summary

## 01 - What engineering economics is: opportunity cost and decisions
**Key concepts**
- Economics = allocation of scarce resources. Engineering economics = economic principles applied to engineering: formulate, estimate and evaluate results when there are alternatives for a purpose.
- Opportunity cost = value of the second-best option (A Q600 vs B Q450 → opportunity cost of A = Q450; if C is chosen with no gain, it is Q600).
- Indifference curves: same satisfaction; convex to the origin; negative slope; they do not cross (transitivity); non-satiation (the one farthest from the origin).
- Loss aversion: losses hurt twice as much; decide with numbers and compare all alternatives.
- Process: understand the problem → gather information and define alternatives → estimate flows and choose criteria → evaluate with sensitivity analysis → choose, implement and monitor.

**Rules applicable to a software product**
- Every product investment decision (build, buy, hire) compares at least two alternatives plus doing nothing, with flows estimated in numbers.
- Record the opportunity cost (second-best option) alongside the chosen alternative.
- Include sensitivity analysis before deciding and monitor results after implementing.

**Suggested artifacts**
- Table of alternatives with gain and opportunity cost; diagram of the 5-step decision process.

## 02 - The interest rate: components and risks
**Key concepts**
- i = (Y − X) / X (Q10,000 → Q10,700: 7 %).
- r = k* + π + Ri + Rl + Rv: risk-free (safest borrower, U.S.), expected inflation, default, liquidity, maturity. More inflation, risk or term → higher rate.
- Example: 2 + 4 + 1 + 0.5 + 1.5 = 9 %; with π = 6 % → 11 %. Collateral that is easy to sell reduces liquidity risk (and default risk).
- Monetary policy: less liquidity → higher rate; central bank policy rate. Class example: rate ≈ 6 %, inflation ≈ 9 % in Guatemala.

**Rules applicable to a software product**
- If the product calculates rates, compose the rate as an explicit sum of k*, π, Ri, Rl and Rv, with each component configurable.
- Test the calculation with the course cases: 9 % and 11 %.

**Suggested artifacts**
- Table of rate components and their effect; rate calculation by components.

## 03 - Simple vs compound interest, nominal vs effective rate and continuous compounding
**Key concepts**
- Simple: F = P(1 + n·i) (linear). Compound: F = P(1 + i)^n (exponential). Q1,000 at 10 %: years 1-3 simple 1,100/1,200/1,300; compound 1,100/1,210/1,331.
- Nominal r (TPA) does not compound; effective i (RPA) does, usually annual.
- i per period = r/m; i_a = (1 + r/m)^m − 1. 18 % weekly: 0.346 % → 19.68 %. 12 % monthly: 1 % → 12.68 %; Q10,000 → Q11,268.25.
- Continuous: F = P·e^(rt); i_a = e^r − 1.
- Rule of 69 (or 72): years to double ≈ 69 / rate % (10 % → ≈ 7 years; 12 % → ≈ 5.75).

**Rules applicable to a software product**
- Show the user the effective annual rate alongside the nominal rate in any financial product, calculated with i_a = (1 + r/m)^m − 1.
- Label whether the interest is simple or compound and the number of compounding periods m.
- Test with the course values: 12 % monthly → 12.68 %; 18 % weekly → 19.68 %.

**Suggested artifacts**
- Simple vs compound table; effective rate calculation; tests with reference values.

## 04 - Single-payment factors: F-P and P-F
**Key concepts**
- Cash flow diagram: P in period 0, F in period n.
- (F/P, i, n) = (1 + i)^n; (P/F, i, n) = 1/(1 + i)^n (inverse).
- Examples: 5,000 at 8 % 5 years → Q7,346.64 (factor 1.4693); F 10,000 at 6 % 4 years → P Q7,920.94 (0.7921); Q15 at 1 % weekly → Q15.15; 20,000 at 7 % 6 years → Q30,014.60; 50,000 at 5 % 10 years → P Q30,695.66.
- Higher n or i → higher F and lower P. Excel: VF and VA.

**Rules applicable to a software product**
- Implement F/P and P/F as pure functions and verify that P/F × F/P = 1.
- Test with the course examples (Q7,346.64; Q7,920.94; Q30,014.60; Q30,695.66).

**Suggested artifacts**
- Single-amount cash flow diagram; table of numerical examples.

## 05 - Uniform series: P-A, A-P, F-A, A-F
**Key concepts**
- A = uniform payment at the end of each period for n periods.
- P/A = [(1 + i)^n − 1] / [i(1 + i)^n]; A/P (capital recovery, loan payment) = inverse.
- F/A = [(1 + i)^n − 1] / i; A/F (sinking fund) = i / [(1 + i)^n − 1].
- Examples: 500 × 5 years at 8 % → P Q1,996.36 (3.9927); loan 50,000, 5 years, 10 % → A Q13,189.87 (0.26380), total ≈ Q65,949, interest ≈ Q15,949; 1,000 × 10 years at 6 % → F Q13,180.79 (13.1808); goal 100,000 in 8 years at 5 % → A Q10,472.18 (0.10472).

**Rules applicable to a software product**
- Calculate a loan payment with A/P and show total paid and total interest.
- Assume payments at the end of each period unless otherwise stated, and document it.
- Test with the 4 worked examples from the course.

**Suggested artifacts**
- Table of the four factors; calculation of payment, total and interest.

## 06 - Arithmetic gradient: P-G and A-G
**Key concepts**
- Flow that changes by a constant amount G starting in period 2: b, b+G, …, b+(n−1)G. Total series = base b (annuity) + gradient.
- P/G = [(1 + i)^n − i·n − 1] / [i²(1 + i)^n]; A/G = 1/i − n / [(1 + i)^n − 1].
- P_t = b(P/A) + G(P/G) increasing; − if decreasing.
- Example: b = 10,000, G = 1,000, i = 1 % monthly, n = 12: P_b Q112,551 (11.2551), P_g Q60,567 (60.5667), P_t Q173,117; A = 10,000 + 5,382 = Q15,382 (A/G 5.3815).
- Maintenance b = 2,000, G = 500, 5 years, 10 %: P_t Q11,012.47.

**Rules applicable to a software product**
- Project flows that grow by a fixed amount as base + gradient, never with the base alone.
- Subtract the gradient when the flow decreases.

**Suggested artifacts**
- Decomposition table b + kG; calculation of P_t and annual equivalent.

## 07 - Geometric gradient
**Key concepts**
- Flow that changes by a percentage g: A₁(1 + g)^(k). 10,000 at 10 % monthly → month 3 Q12,100, month 12 ≈ 28,531.
- i ≠ g: P = A₁[1 − ((1 + g)/(1 + i))^n] / (i − g). i = g: P = n·A₁/(1 + i) (12 × 10,000 / 1.10 = Q109,090.91).
- i = 2 %, g = 10 %, n = 12 → P = Q184,328.67.
- Revenue and costs with different g are calculated separately: net VP = P revenue − P costs (the net is not geometric). Case: revenue 1,000,000 at 4 % and costs 800,000 at 6 %, 10 years, 10 % → Q7,155,029 − Q6,191,014 = Q964,015; constant flow 500,000 → Q3,072,284 (wins).

**Rules applicable to a software product**
- Handle the i = g case with its special formula (the general one divides by zero).
- Project revenue and costs with their own growth rates separately; do not apply a single g to the net flow.

**Suggested artifacts**
- Budget with revenue and costs separated; net VP calculation; test of the i = g case.

## 08 - TMAR-WACC and present value of alternatives with equal lives
**Key concepts**
- Independent: accept all with VP ≥ 0 (constraint: budget). Mutually exclusive: choose one, the one with the highest VP.
- Asset = Liability + Equity; WACC = Σ(weight × cost): 40 % debt at 10 % + 60 % equity at 15 % = 13 % → TMAR.
- VP = initial cost + operation(P/A) + salvage(P/F); choose the highest (least negative). Consider doing nothing.
- Lights (10 %, 5 years): LED −5,787.52; halogen −5,936.23; xenon −6,127.45 → LED. Machines (12 %, 4 years): A −26,569.98, B −27,397.04 → A.

**Rules applicable to a software product**
- Set the project TMAR from the WACC before evaluating alternatives.
- Evaluate mutually exclusive alternatives of equal life with VP and always include the do-nothing option.

**Suggested artifacts**
- Flow diagram per alternative; table of compared VPs; WACC calculation.

## 09 - Different lives (MCM), capitalized cost and payback period
**Key concepts**
- Different lives: repeat each alternative up to the MCM (3 and 2 → 6) and compare VP. Apartments at 8 %: A −32,102.52, B −43,631.09 → A.
- Infinite life: P = A/i; CC = one-time costs + A_total/i; periodic cost to annual with A/F. Bridge (6 %): A ≈ 52.7 M, B ≈ 40.8 M → B. Tank: CC = Q10,688,921.
- Payback = investment / periodic savings (40,000 / 2,500 = 16 months); guidance only: it ignores later flows and the time value of money; if the life (14 months) < payback, it does not recover.

**Rules applicable to a software product**
- Compare alternatives with different lives (e.g. 2- and 3-year licenses) only over the MCM or with annual value, never with VP directly.
- Do not choose among alternatives using only payback; use it as supporting data.
- Convert recurring periodic costs to annual with A/F before adding them.

**Suggested artifacts**
- Diagram with repetitions up to the MCM; capitalized cost calculation; payback calculation.

## 10 - Internal rate of return (TIR) and incremental analysis
**Key concepts**
- TIR: the rate with Σ flujo_t / (1 + TIR)^t = 0. One project: TIR ≥ TMAR → accept.
- Multiple TIRs: sign rule (k changes → up to k TIRs; class example 6 changes, TIR ≈ 6 % and ≈ 53 %); Norstrom: cumulative flow that starts negative and changes sign once → single TIR; otherwise, use VP.
- Incremental: sort by investment, validate the smaller one (TIR ≥ TMAR), higher − lower flow, incremental TIR ≥ TMAR → choose the larger.
- Example TMAR 10 %: A 15.24 %, B 13.82 %, B − A 12.38 % → B (VP B 1,987 > A 1,372). Case TMAR 15 %: X 16.37 %, Y 14.96 %, incremental 12.59 % → X.

**Rules applicable to a software product**
- Do not choose among mutually exclusive alternatives by the highest individual TIR; apply incremental analysis or VP.
- Before reporting a TIR, count sign changes and apply Norstrom; if there is no single TIR, report VP.

**Suggested artifacts**
- Table of individual and incremental TIR; verification of sign changes.

## 11 - Replacement analysis and economic useful life
**Key concepts**
- Reasons: diminished performance, altered requirements, obsolescence. Defender (current) vs challenger (best replacement). Initial cost of the defender = current market value + improvements; exclude sunk costs.
- VUE: n with minimum VA of costs. CRC_n = (P − S_n)(A/P, i, n) + S_n·i; COA_n = [Σ C_t/(1 + i)^t](A/P, i, n); VA_n = CRC_n + COA_n.
- Example P = $13,000, 10 %: VA 7,800 / 6,276.19 / 6,132.33 / 6,556.30 / 6,579.84 → VUE = 3 years.
- Case: defender Q7,612.69 vs challenger Q5,399.10 → replace; the original Q30,000 is a sunk cost.

**Rules applicable to a software product**
- When deciding to replace an existing component or system, value the current one at its current market value and exclude what has already been invested (sunk cost).
- Compare defender and challenger by VA of costs with current costs and choose the lower one.

**Suggested artifacts**
- Table of VA by year to find the VUE; defender-challenger comparison.

## 12 - Project: budget and viability of a business
**Key concepts**
- 4 sections: business model (value proposition, market, channels, relationships); cost estimation (investment, variable, fixed); demand and price (customers × fee); viability decision (VP, TIR, payback with TMAR). Evaluation 20 points (presentation, realism, Excel, relation to the value proposition, 5 each); groups of 3-4.
- Expenses: investment (at the start), fixed (do not change with demand; frequency, amount, modality), variable (depend on customers; identify the variable); sunk cost excluded.
- VR park: investment 760,040; variable 65,000; fixed 241,390.26; revenue Q14,750/day = Q442,500/month; profit Q136,109.74/month; payback 5.6 months; VP 36 months at 1 % Q3,337,885; break-even ≈ 1,918 customers/month.
- Cafeteria: revenue Q31,500, variable Q12,600, profit Q9,900, payback 12.1 months, VP 24 months at 1 % = Q90,310 → viable.
- Viable if VP ≥ 0 or TIR ≥ TMAR; payback only as a guide; show assumptions.

**Rules applicable to a software product**
- Accompany the MVP with a business case with the 4 sections: business model, costs, demand × price, viability.
- Classify each cost as investment, fixed or variable, and state which variable each variable depends on.
- State viability with VP ≥ 0 at the TMAR over an explicit horizon; payback only as a guide.
- Make all assumptions explicit (customers/day, fees, expense periodicity).

**Suggested artifacts**
- Tidy Excel sheet with budget, revenue, profit, payback, VP, TIR and break-even point.

## Application to the MVP
1. Prepare the MVP business case with the 4 project sections and decide viability with VP ≥ 0 at the TMAR over an explicit horizon (video 12).
2. Classify MVP costs (infrastructure, licenses, staff) as investment, fixed and variable, stating what each variable depends on (e.g. active users) (video 12).
3. Set the TMAR with the WACC and evaluate build/buy decisions with VP, including the do-nothing option (video 08).
4. Compare services with contracts of different durations over the MCM or with annual value; do not use payback as the only criterion (video 09).
5. Project revenue and costs with separate growth rates (geometric gradient), handling the i = g case (video 07).
6. Choose among mutually exclusive alternatives with incremental analysis, not with the highest individual TIR; verify uniqueness of the TIR (video 10).
7. In component replacement decisions, ignore sunk costs and compare VA of current costs (video 11).
8. If the MVP includes financial functions: implement factors F/P, P/F, P/A, A/P, F/A, A/F, P/G, A/G and geometric gradient as pure functions with tests on the course values (videos 04-07).
9. If the MVP shows rates: show the effective annual rate alongside the nominal one, indicating simple/compound and m (video 03).
