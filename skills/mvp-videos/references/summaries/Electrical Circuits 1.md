<!-- hash: c1bdea084483 -->
# Electrical Circuits 1 — summary

All videos in this course are based on the syllabus and general knowledge (no class slides). The rules "applicable to software" only hold if the product calculates or simulates circuits; for a generic software product they do not apply.

## 01 - Systematic analysis, meshes, nodes and delta-star transformation (source: general knowledge)
**Key concepts**
- Ohm: V = I·R. KCL: sum of currents at a node = 0. KVL: sum of voltages around a mesh = 0.
- Power: P = V·I = I²·R = V²/R.
- Series: R_total = R₁ + R₂ + …; parallel: 1/R_total = 1/R₁ + 1/R₂ + …
- Voltage divider V₁ = V·R₁/(R₁+R₂); current divider I₁ = I·R₂/(R₁+R₂).
- Meshes: clockwise mesh current, KVL per mesh, shared resistors subtract the neighbouring current, solve the system.
- Nodes: reference node (ground), KCL per node, I = (V_node − V_neighbour)/R; preferable when there are more meshes than nodes.
- Δ→Y: R_Y = product of adjacent / sum of the three; Y→Δ: R_Δ = sum of pairwise products / opposite; equal: R_Y = R_Δ/3 (Δ 10, 20, 30 Ω → Y 5, 3.33, 10 Ω).
- Example: 12 V, R₁ = 2 Ω, R₂ = 4 Ω shared, R₃ = 6 Ω → 6I₁ − 4I₂ = 12, −4I₁ + 10I₂ = 0 → I₁ = 2.73 A, I₂ = 1.09 A; V_R₂ = 6.55 V; powers 14.88 + 10.71 + 7.14 = 32.73 W = source power.

**Rules applicable to the product**
- Does not apply to generic software (electrical analysis content).
- If the product solves circuits: verify each solution with the power balance (power delivered = sum of dissipated powers) and with KCL/KVL.

**Artifacts**
- Mesh/node equation system and its solution.
- Power balance calculation.

## 02 - First-order RL and RC circuits, time constant and step function (source: general knowledge)
**Key concepts**
- Capacitor: i = C·dv/dt; voltage does not change abruptly; in steady-state DC = open circuit.
- Inductor: v = L·di/dt; current does not change abruptly; in steady-state DC = short circuit.
- τ = R·C (RC); τ = L/R (RL).
- Natural: x(t) = x(0)·e^(−t/τ). Step: x(t) = x_final + (x_initial − x_final)·e^(−t/τ).
- RC charging: v(t) = V·(1 − e^(−t/τ)); RL: i(t) = (V/R)·(1 − e^(−t/τ)).
- Table: 1τ 63.2 % / 36.8 %; 2τ 86.5 % / 13.5 %; 3τ 95.0 % / 5.0 %; 5τ 99.3 % / 0.7 % (steady state at 5τ).
- Example: R = 10 kΩ, C = 100 µF, 12 V → τ = 1 s, v(1 s) = 7.59 V, v(5 s) = 11.92 V; RL L = 0.5 H, R = 100 Ω → τ = 5 ms, i(∞) = 0.12 A, i(τ) = 75.9 mA.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product models transients: consider the steady state reached at 5τ (99.3 %).

**Artifacts**
- Calculation of τ and of v(t)/i(t) at given instants.
- Plot of exponential charging/discharging.

## 03 - Second-order RLC circuits, overdamped, underdamped and critically damped (source: general knowledge)
**Key concepts**
- Series RLC: α = R/(2L) (Np/s); ω₀ = 1/√(L·C) (rad/s); s² + 2α·s + ω₀² = 0; s = −α ± √(α² − ω₀²).
- α > ω₀ overdamped (two exponentials); α = ω₀ critically damped ((A + B·t)·e^(−αt)); α < ω₀ underdamped (e^(−αt)·(A·cos ω_d t + B·sin ω_d t)), ω_d = √(ω₀² − α²).
- Parallel RLC: α = 1/(2RC), same ω₀.
- Analogy: mass ↔ L, damper ↔ R, spring ↔ 1/C; critical = fastest return without oscillating.
- R critical (series) = 2·√(L/C). Example L = 0.1 H, C = 10 µF: ω₀ = 1000 rad/s, R critical = 200 Ω; R = 40 Ω → ω_d = 979.8 rad/s (≈ 156 Hz); R = 400 Ω → roots −268 and −3732 s⁻¹.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product classifies RLC responses: decide the type by comparing α with ω₀.

**Artifacts**
- Calculation of α, ω₀, ω_d, roots and R critical.
- Plots of the three responses.

## 04 - Alternating current, phasors, impedance and admittance (source: general knowledge)
**Key concepts**
- v(t) = V_m·cos(ωt + φ), ω = 2πf; phasor V = V_m∠φ (e.g. 10·cos(1000t + 30°) → 10∠30° V, f = 159 Hz).
- R: V = R·I in phase; L: V = jωL·I, V leads by 90°; C: V = I/(jωC), V lags by 90° ("ELI the ICE man").
- Z = V/I = R + jX; X_L = ωL, X_C = 1/(ωC), X = X_L − X_C; Y = 1/Z = G + jB (siemens).
- V = Z·I; series impedances add; parallel admittances add.
- Example ω = 1000 rad/s, R = 30 Ω, L = 60 mH, C = 25 µF, V = 120∠0°: X_L = 60 Ω, X_C = 40 Ω, Z = 30 + j20 = 36.06∠33.69° Ω, I = 3.33∠−33.69° A, Y = 0.0231 − j0.0154 S; V_R = 99.8 V, V_L = 199.7 V, V_C = 133.1 V (inductive).

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes AC: operate with complex numbers (rectangular and polar form) and report magnitude and angle.

**Artifacts**
- Calculation of reactances, impedance, current and admittance.
- Phasor diagram.

## 05 - Power in sinusoidal steady state, active, reactive and apparent (source: general knowledge)
**Key concepts**
- P = V·I·cos φ = I²R (W); Q = V·I·sin φ = I²X (var); S = V·I = √(P² + Q²) (VA); S = V·I* = P + jQ (rms values).
- fp = cos φ = P/S (0 to 1); lagging if inductive, leading if capacitive.
- Low fp → more current, more losses and larger conductors; corrected with a parallel capacitor with Q_C = Q_load for fp = 1; C = Q/(ω·V²).
- Example 120 V rms, Z = 30 + j20 Ω: I = 3.328 A, P = 332.3 W, Q = 221.5 var, S = 399.4 VA, fp = 0.832 lagging, C = 15.4 µF at 1000 rad/s. Another load: P = 800 W, S = 1000 VA → Q = 600 var, fp = 0.8.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes powers: verify S² = P² + Q² in every result.

**Artifacts**
- Power triangle.
- Correction capacitor calculation.

## 06 - Frequency response and RLC resonance, quality factor (source: general knowledge)
**Key concepts**
- Series resonance: X_L = X_C, Z = R minimum, I = V/R maximum, fp = 1; ω₀ = 1/√(LC), f₀ = ω₀/2π (does not depend on R); below f₀ capacitive, above f₀ inductive.
- Q = ω₀L/R = 1/(ω₀RC); BW = ω₂ − ω₁ = ω₀/Q = R/L; half power: current at 70.7 % (−3 dB). High Q → narrow BW.
- Real vs ideal: current limited to V/R; V_L = V_C = Q·V (overvoltage).
- Example R = 20 Ω, L = 0.1 H, C = 10 µF, 10 V: ω₀ = 1000 rad/s, f₀ = 159.2 Hz, Q = 5, BW = 200 rad/s (≈ 31.8 Hz), ω₁ ≈ 905, ω₂ ≈ 1105 rad/s, I = 0.5 A, V_L = V_C = 50 V.

**Rules applicable to the product**
- Does not apply to generic software.

**Artifacts**
- Frequency response curve with ω₀ and bandwidth.
- Calculation of Q, BW and overvoltage.

## 07 - Two-ports, two-port networks and h and F parameters (source: general knowledge)
**Key concepts**
- Two-port: black box with ports 1 and 2; variables V₁, I₁, V₂, I₂ (currents entering).
- Reciprocal: z₁₂ = z₂₁, y₁₂ = y₂₁, AD − BC = 1; symmetric: z₁₁ = z₂₂, A = D; with dependent sources it may not be reciprocal.
- Parameters: z (open circuit), y (short circuit), h (hybrid; transistors), ABCD/F (cascade): V₁ = A·V₂ − B·I₂, I₁ = C·V₂ − D·I₂.
- Association: series adds z; parallel adds y; cascade multiplies ABCD in order (input → output); series-parallel adds h.
- Example: series 20 Ω [1 20; 0 1] × parallel 10 Ω [1 0; 0.1 1] = [3 20; 0.1 1]; AD − BC = 1; z₁₁ = 30 Ω, z₂₁ = 10 Ω, z₂₂ = 10 Ω; with R_L = 20 Ω, V₂/V₁ = 1/(A + B/R_L) = 0.25.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product combines two-ports: multiply ABCD matrices preserving the order and check AD − BC = 1 in passive reciprocal networks.

**Artifacts**
- ABCD matrices and their product.
- ABCD → z conversion.

## 08 - Decibels, impedance matching and maximum power transfer (source: general knowledge)
**Key concepts**
- dB power = 10·log₁₀(P₂/P₁); dB voltage = 20·log₁₀(V₂/V₁) (same impedance); 1 Np = 8.686 dB; 1 dB = 0.115 Np.
- ×2: +3 dB (P) / +6 dB (V); ×10: +10 / +20; ×100: +20 / +40; ×½: −3 / −6.
- dBm = 10·log₁₀(P/1 mW): 1 mW = 0 dBm, 1 W = 30 dBm; dBW referred to 1 W.
- Maximum transfer: R_L = R_th (AC: Z_L = conjugate Z_th); P_max = V_th²/(4R_th); efficiency 50 %. Example 12 V, 4 Ω: R_L 2 Ω → 8 W (33 %), 4 Ω → 9 W (50 %), 8 Ω → 8 W (67 %), 16 Ω → 5.76 W (80 %).
- Matching: maximum power and no reflections; L-section; Q = √(R_high/R_low − 1); 50 → 200 Ω: Q = 1.73, X_series = 86.6 Ω, X_parallel = 115.5 Ω; selective at one frequency.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product converts units: use 10·log for power and 20·log for voltage/current, and refer dBm to 1 mW.

**Artifacts**
- Table of dB values.
- Calculation of maximum transfer and of the L-network.

## Application to the MVP
- The course does not apply to a generic software product: it covers electrical circuit analysis (Kirchhoff, transients, phasors, power, resonance, two-ports, dB), with no content on architecture, data, security or software processes. Moreover, the whole course comes from the syllabus and general knowledge, not from class slides.
- Only if the MVP is an electrical calculation or simulation tool, in order of priority:
  1. Validate every result with physical invariants as automated tests: power balance, KCL/KVL and S² = P² + Q².
  2. Use the course's solved cases as test cases with expected values (e.g. I₁ = 2.73 A, τ = 1 s → 7.59 V, Z = 36.06∠33.69° Ω, P_max = 9 W).
  3. Handle complex numbers with output in rectangular and polar form.
  4. Classify RLC responses by comparing α with ω₀ and declare the steady state at 5τ.
  5. Apply the correct dB formulas (10·log power, 20·log voltage; dBm referred to 1 mW).
