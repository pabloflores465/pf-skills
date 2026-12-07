<!-- hash: d5a7537d6918 -->
# Electrical Circuits 2 — summary

Videos 01, 05, 06, 07, 09, 10 and 12 are based on the syllabus and general knowledge (no class slides). The rules "applicable to software" only hold if the product calculates, simulates or measures electrical systems; for a generic software product they do not apply, except for the Boolean logic in video 01.

## 01 - Digital logic: mux, demux, flip-flops, counters and Karnaugh maps (source: general knowledge)
**Key concepts**
- MUX 2ⁿ:1: n selection lines choose one of 2ⁿ inputs (4:1 uses 2; 8:1 uses 3). DEMUX 1:2ⁿ does the reverse.
- Flip-flops: SR Q⁺ = S + R'Q (S = R = 1 forbidden); D Q⁺ = D; JK Q⁺ = JQ' + K'Q (J = K = 1 toggles); T Q⁺ = T ⊕ Q.
- Counters: asynchronous (ripple) vs synchronous (same clock, faster, no accumulated delays); 2ⁿ ≥ N (3 FF → modulo 8; 4 FF → modulo 16; modulo 10 → 4 FF).
- Truth table → rows with output 1 → minterms → sum of products (SOP) → Karnaugh.
- 4-variable Karnaugh in Gray order 00, 01, 11, 10; groups of 1, 2, 4, 8 or 16 cells; adjacent edges. Example: minterms 0–3 and 8–11 → F = B'.

**Rules applicable to the product**
- For Boolean conditions with 3 or more variables, write the full truth table and simplify the expression (SOP/Karnaugh) before coding it.
- Test every input combination of the truth table (exhaustive test of the condition).
- Explicitly exclude the forbidden combinations (analogous to S = R = 1).
- For a counter with N states, size n bits with 2ⁿ ≥ N.

**Artifacts**
- Truth table and Karnaugh map.
- Parameterized test with all input combinations.

## 02 - Three-phase systems: generator and Y and Δ connections
**Key concepts**
- Generator and load in Y or Δ; balanced or unbalanced load; positive sequence abc or negative cba; neutral only if there is a star point.
- Y (seq. +): Van = V∠0°, Vbn = V∠−120°, Vcn = V∠120°; sum = 0; V_LL = √3·V_LN (120 V → 208 V); I_L = I_F.
- Line voltages with 120 V phase: Vab = 208∠30°, Vbc = 208∠−90°, Vca = 208∠150°; in seq. + V_LN lags V_LL by 30°, in seq. − it leads.
- Δ: V_L = V_F; I_L = √3·I_F (seq. +: I_L lags by 30°); no neutral.
- Case: Y 120 V → Δ resistive 30 Ω: V_LL = 208 V, I_F = 6.93 A, I_L = 12 A.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes three-phase systems: apply √3 according to the connection (Y for voltage, Δ for current) and record the phase sequence.

**Artifacts**
- Phasor diagram for phase and line.
- Calculation of V_L, I_F, I_L.

## 03 - Balanced three-phase loads, power and power factor correction
**Key concepts**
- Balanced in Y: equal impedances, I_N = 0, reduction to single-phase; Z_Y = Z_Δ/3 (30 Ω Δ → 10 Ω Y).
- P_T = 3·V_F·I_F·cos θ = √3·V_L·I_L·cos θ (W); Q_T = √3·V_L·I_L·sin θ (VAR); S_T = √3·V_L·I_L (VA); Fp = cos θ = P_T/S_T.
- Example Y, Z = 30∠45° Ω, V_L = 208 V: V_F = 120 V, I = 4 A, P per phase = 339.4 W, P_T ≈ 1019 W.
- Wattmeters: two (W_T = W_A + W_C; 3 wires; balanced or not) or three (one per phase; 4 wires).
- Fp correction: Q_new = P·tan θ_new; Q_C = Q_prev − Q_new; Q_C per phase = Q_C/3; X_C = V_F²/Q_C1; C = 1/(ω·X_C).
- Case: 100 kW, Fp 0.8 → 0.95 lagging: Q_prev = 75 kVAR, Q_new ≈ 32.9 kVAR, Q_C ≈ 42.1 kVAR (≈ 14 kVAR per phase).

**Rules applicable to the product**
- Does not apply to generic software.
- If the product sizes Fp correction: follow the 5 steps and report total and per-phase Q_C.

**Artifacts**
- Three-phase power calculation.
- Correction capacitor calculation.

## 04 - Unbalanced three-phase loads
**Key concepts**
- Unbalance: different impedances, currents neither equal nor 120° apart, I_N ≠ 0 in Y with neutral; solve phase by phase; total power = sum of phases.
- Δ: I_AB = V_AB/Z_AB, etc.; line currents by Kirchhoff: I_A = I_AB − I_CA, I_B = I_BC − I_AB, I_C = I_CA − I_BC (they do not satisfy √3).
- Y 4 wires: I_A = V_AN/Z_A …; I_N = I_A + I_B + I_C (phasor); P_T, Q_T per phase; S_T = √(P² + Q²).
- Y 3 wires: neutral displacement V_on = (V_AN·Y_A + V_BN·Y_B + V_CN·Y_C)/(Y_A + Y_B + Y_C); V_Ao = V_AN − V_on; I_A = V_Ao·Y_A; I_A + I_B + I_C = 0.
- Example 4 wires, 120 V, 10/20/20 Ω: 12∠0°, 6∠−120°, 6∠120° A; I_N = 6∠0° A; P_T = 2880 W. 3-wire case: V_on = 30∠0° V, V_Ao = 90 V, I_A = 9 A.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes unbalanced loads: solve phase by phase and verify I_A + I_B + I_C = 0 in 3-wire systems.

**Artifacts**
- Phase / Z / I / P table.
- Neutral displacement calculation.

## 05 - First-order transients: RL and RC circuits (source: general knowledge)
**Key concepts**
- Capacitor: w_C = ½Cv², v_C does not jump, i_C = C·dv/dt, open in steady-state DC. Inductor: w_L = ½Li², i_L does not jump, v_L = L·di/dt, short in steady-state DC.
- τ_RC = R·C; τ_RL = L/R; settled at ≈ 5τ (99.3 %); at 1τ, 63.2 % of the change.
- x(t) = x(∞) + [x(0⁺) − x(∞)]·e^(−t/τ) = forced + natural.
- Method: initial condition, final value, τ with equivalent R, write x(t), derive the other variables.
- Example RC 12 V, 2 kΩ, 100 µF: τ = 0.2 s; 7.58 V (1τ), 11.40 V (3τ), 11.92 V (5τ). RL case 20 V, 10 Ω, 0.5 H: τ = 0.05 s, i(t) = 2(1 − e^(−20t)) A, i(τ) ≈ 1.26 A, settled at ≈ 0.25 s.

**Rules applicable to the product**
- Does not apply to generic software.

**Artifacts**
- Calculation of τ and table of v_C(t)/i_L(t).
- Plot of the complete response.

## 06 - Second-order RLC circuits (source: general knowledge)
**Key concepts**
- Two energy elements (L and C), second-order equation, two initial conditions v_C(0⁺) and i_L(0⁺); series ↔ parallel duality.
- Series: s² + (R/L)s + 1/(LC) = 0; α = R/(2L) (parallel: 1/(2RC)); ω₀ = 1/√(LC); s = −α ± √(α² − ω₀²).
- α > ω₀ overdamped (A₁e^(s₁t) + A₂e^(s₂t)); α = ω₀ critically damped ((A₁ + A₂t)e^(−αt)); α < ω₀ underdamped (oscillates, ω_d = √(ω₀² − α²)).
- Case R = 40 Ω, L = 0.1 H, C = 1 mF: α = 200 s⁻¹, ω₀ = 100 rad/s, overdamped, s₁ ≈ −26.8, s₂ ≈ −373.2; R critical = 2√(L/C) = 20 Ω.

**Rules applicable to the product**
- Does not apply to generic software.

**Artifacts**
- Calculation of α, ω₀, roots and R critical.

## 07 - Laplace transform and the transformed circuit (source: general knowledge)
**Key concepts**
- F(s) = ∫₀^∞ f(t)·e^(−st) dt, s = σ + jω; L{f′} = sF(s) − f(0); L{∫f} = F(s)/s; linear.
- Pairs: δ → 1; u → 1/s; t → 1/s²; e^(−at) → 1/(s + a); sin ωt → ω/(s² + ω²); cos ωt → s/(s² + ω²).
- Circuit in s: R → R; L → sL with source L·i(0) in series; C → 1/(sC) with source v(0)/s in series.
- Method: initial conditions → circuit in s → Kirchhoff (algebra) → partial fractions → inverse.
- RL case 10 Ω, 0.5 H, 20 V: I(s) = 40/[s(s + 20)] = 2/s − 2/(s + 20) → i(t) = 2(1 − e^(−20t)) A (matches the classical method, τ = 0.05 s).

**Rules applicable to the product**
- Does not apply to generic software.
- If the product solves with Laplace: validate against the classical method on a known case (e.g. the RL with τ = 0.05 s).

**Artifacts**
- Table of transform pairs.
- Partial fraction expansion.

## 08 - Transfer function, poles, zeros and stability
**Key concepts**
- H(s) = Y(s)/X(s) with zero initial conditions = K(s − z₁)…/(s − p₁)…; h(t) = L⁻¹{H(s)}.
- Zeros: roots of N(s), they do not define stability. Poles: roots of D(s), they define the free response and stability; order = degree of D(s).
- Response per pole: negative real decays; complex with Re < 0 oscillates and decays; at the origin it is constant (marginal); purely imaginary oscillates without decaying; right half-plane grows (unstable).
- Stable: all poles with Re < 0; marginal: simple poles on jω and none to the right; unstable: any to the right or repeated on jω.
- Examples: (s + 2)/[(s + 1)(s − 3)] unstable; 10(s + 3)/[(s + 1)(s² + 2s + 5)]: order 3, zero −3, poles −1 and −1 ± 2j, stable, H(0) = 6.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product analyzes systems: declare stable only if all poles have Re < 0; a single pole in the right half-plane = unstable.

**Artifacts**
- Pole-zero diagram.
- Calculation of H(0) and stability classification.

## 09 - Bode plots and passive filters (source: general knowledge)
**Key concepts**
- H(jω) = |H|∠φ; |H|_dB = 20·log₁₀|H|; axis in decades.
- Cutoff: |H| = |H|_max/√2 (−3 dB); RC: ω_c = 1/(RC); RL: ω_c = R/L.
- Asymptotic Bode: pole −20 dB/decade and phase 0° → −90° (−45° at ω_c); zero +20 dB/decade and 0° → +90°; constant 20 log K; pole at the origin −20 dB/decade and −90°; slopes add up.
- Passive filters (only R, L, C, they do not amplify): low-pass (output at C), high-pass (output at R with C in series), band-pass (series RLC, output at R), band-stop (output at L + C).
- RC low-pass H = 1/(1 + sRC); high-pass H = sRC/(1 + sRC); band-pass: ω₀ = 1/√(LC), Q = ω₀L/R, BW = R/L, Q = ω₀/BW.
- Case R = 1 kΩ, C = 1 µF: ω_c = 1000 rad/s, f_c ≈ 159 Hz; at 10 000 rad/s |H| ≈ 0.0995 (≈ −20 dB), phase ≈ −84.3°.

**Rules applicable to the product**
- Does not apply to generic software.

**Artifacts**
- Bode plot (magnitude and phase).
- Calculation of ω_c and response at a given frequency.

## 10 - Two-port networks: z and y parameters (source: general knowledge)
**Key concepts**
- Two ports: V₁, I₁, V₂, I₂ (currents entering); z, y, h and ABCD parameters.
- z: V₁ = z₁₁I₁ + z₁₂I₂, V₂ = z₂₁I₁ + z₂₂I₂; measured with the opposite port open (I = 0).
- y: I₁ = y₁₁V₁ + y₁₂V₂, I₂ = y₂₁V₁ + y₂₂V₂; measured with the opposite port shorted (V = 0); [y] = [z]⁻¹.
- Reciprocal: z₁₂ = z₂₁ (no dependent sources); symmetric: z₁₁ = z₂₂. z or y may not exist.
- Case T network (2, 3, 4 Ω): z₁₁ = 6 Ω, z₂₂ = 7 Ω, z₁₂ = z₂₁ = 4 Ω, det = 26; y₁₁ = 0.269 S, y₂₂ = 0.231 S, y₁₂ = y₂₁ = −0.154 S.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product converts z ↔ y: obtain [y] as the inverse of [z] and handle the case where it does not exist (zero determinant).

**Artifacts**
- z and y matrices of the network.

## 11 - Operational amplifiers
**Key concepts**
- Ideal vs real: gain ∞ vs ≈ 200 000; Z_in ∞ vs ≈ 10¹² Ω (FET); Z_out 0 vs low (max. 5–25 mA); BW ∞ vs a few MHz. Inverting (−) and non-inverting (+) inputs.
- Without feedback V_out = A(V⁺ − V⁻) saturates; negative feedback stabilizes; positive feedback drives it to the rails.
- Golden rules: no current into the inputs; V⁺ = V⁻.
- Inverting −(R₂/R₁)·V_in (virtual ground); non-inverting (1 + R₂/R₁)·V_in (follower = 1); summing −R_f(V₁/R₁ + V₂/R₂); difference (R₂/R₁)(V⁺ − V⁻); integrator −(1/RC)∫V_in dt (low-pass); differentiator −RC·dV_in/dt (high-pass, amplifies noise).
- Method: verify negative feedback, V⁺ = V⁻, I = 0, nodes at the inverting input, solve and check saturation ±V_cc.
- Case R₁ = 2 kΩ, R₂ = 10 kΩ, ±12 V: gain −5; 0.5 V → −2.5 V; 3 V → −15 V computed but saturates at ≈ −12 V; non-inverting ×6 → +3 V.

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes op-amp outputs: clip the result to ±V_cc (saturation) instead of returning the linear value.

**Artifacts**
- Gain and output calculation with saturation check.

## 12 - Fourier series and transform, harmonics and THD (source: general knowledge)
**Key concepts**
- Series: f(t) = a₀ + Σ[aₙ cos(nω₀t) + bₙ sin(nω₀t)], ω₀ = 2π/T, a₀ = average; form cₙ cos(nω₀t + φₙ), cₙ = √(aₙ² + bₙ²), φₙ = −arctan(bₙ/aₙ); aₙ, bₙ = (2/T)∫ over one period.
- Symmetries: even → cosines and a₀ only; odd → sines only; half-wave → odd harmonics only.
- Square wave amplitude A: odd harmonics 4A/(nπ); A = 10 V: 12.73, 4.24, 2.55, 1.82 V (n = 1, 3, 5, 7).
- V_rms = √(a₀² + Σcₙ²/2); THD = √(V₂² + V₃² + …)/V₁ (pure sine 0 %); response by superposition with Z(jnω₀).
- Series (periodic, discrete spectrum) vs transform F(ω) = ∫f(t)e^(−jωt) dt (non-periodic, continuous, limit T → ∞).
- Case: THD with harmonics 1, 3, 5, 7 ≈ 5.27/12.73 ≈ 41 % (infinite harmonics ≈ 48 %).

**Rules applicable to the product**
- Does not apply to generic software.
- If the product computes THD: state how many harmonics were included, because the result changes (41 % with 4 terms vs ≈ 48 % with infinite).

**Artifacts**
- Harmonic table and spectrum.
- Calculation of V_rms and THD.

## Application to the MVP
- The course does not apply to a generic software product: it covers three-phase systems, transients, Laplace, stability, filters, two-ports, op-amps and Fourier, with no content on architecture, data, security or software processes. The only transferable part is the Boolean logic from video 01.
- In order of priority:
  1. (Any MVP) For business rules with several Boolean conditions, write the truth table, simplify it (SOP/Karnaugh) and cover all combinations with a parameterized test.
  2. (Any MVP) Exclude and test the forbidden or invalid input combinations.
  3. (Electrical calculation MVP only) Use the solved cases as tests with expected values (e.g. 120 V → 208 V, Q_C ≈ 42.1 kVAR, V_on = 30 V, H(0) = 6, THD ≈ 41 %).
  4. (Electrical calculation MVP only) Verify invariants: sum of currents = 0 in 3 wires, S² = P² + Q², stability only with all poles at Re < 0.
  5. (Electrical calculation MVP only) Model physical limits: op-amp saturation at ±V_cc and the number of harmonics used in THD.
