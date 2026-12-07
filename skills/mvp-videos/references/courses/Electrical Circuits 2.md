# Electrical Circuits 2

Videos: 12. Name in the specs: Electrical Circuits 2.

## 01 - Digital logic- mux, demux, flip-flops, counters and Karnaugh maps
*Spec:* `specs/Electrical Circuits 2 - 01 - Digital logic- mux, demux, flip-flops, counters and Karnaugh maps.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Digital logic: mux, flip-flops and Karnaugh
*Multiplexers, flip-flops, counters and simplification*
<sub>Electrical Circuits 2 · Topic 1</sub>
> Narration: In this video we review digital logic: multiplexers and demultiplexers, flip-flops, counters, and simplifying functions with Karnaugh maps.

### Multiplexer and demultiplexer
**MUX**
- **2^{n}:1**: n selection lines
- Choose **one of 2^{n} entries**
- only one exit
- 4:1 uses **2** lines; 8:1 uses **3**
**DEMUX**
- **1:2^{n}**: one entry
- Send input to **one of 2^{n} outputs**
- Selection lines choose output
- Does the inverse of the MUX
> Narration: A two to n to one multiplexer has n selection lines and chooses one of two to n inputs to output to a single output. A four to one uses two lines and an eight to one uses three. A demultiplexer does the reverse: it takes an input and sends it to one of two to n outputs, according to the selection lines.

### Flip-flops
| guy | Equation | note |
|---|---|---|
| SR | Q^{+} = S + R'Q | S = R = 1 prohibited |
| D | Q^{+} = D | Copy the entry |
| JK | Q^{+} = JQ' + K'Q | J = K = 1: switches |
| T | Q^{+} = T ⊕ Q | T = 1: conmuta |

*Note:* Q^{+} is the next state, after the clock pulse
> Narration: Flip-flops store one bit. The S R has the prohibited combination with S and R in one. The D copies its entry: Q next is equal to D. The J K is the most general: Q next is J times Q negated, plus K negated by Q, and with J and K in one commute. T commutes when T is one: next Q is T or exclusive Q.

### Accountants
- **Asynchronous (ripple)**: the output of one FF activates the clock of the next
- **Synchronous**: all FFs share **the same clock**
- To count N states: **2^{n} ≥ N**
- 3 flip-flops → module **8**; 4 flip-flops → module **16**
- Synchronous is **faster** and avoids accumulated delays
> Narration: In an asynchronous counter, the output of one flip-flop drives the clock of the next. In a synchronous one, everyone shares the same clock. To count N states, you need n flip-flops with two to the n greater than or equal to N: three flip-flops give modulo eight, and four flip-flops give modulo sixteen. Synchronous is faster because it avoids accumulated delays.

### From the truth table to the equation
1. **Output truth table**
2. **Take the rows where the output is 1**
3. **Write each minterm (product)**
4. **Add the minterms: SOP form**
5. **Simplify with Karnaugh**
> Narration: It starts from the truth table of each output. The rows where the output is one are taken, a product is written for each one, called minterm, and they are added: that is the sum of products form. It is then simplified with a Karnaugh map.

### 4-variable Karnaugh map
| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | m0 | m1 | m3 | m2 |
| 01 | m4 | m5 | m7 | m6 |
| 11 | m12 | m13 | m15 | m14 |
| 10 | m8 | m9 | m11 | m10 |

*Note:* Gray Order: 00, 01, 11, 10. Group 1, 2, 4, 8 or 16 adjacent cells
> Narration: The four-variable Karnaugh map arranges rows and columns in Gray code: zero zero, zero one, one one, one zero, so that neighboring cells change only one bit. Adjacent ones are grouped in powers of two: one, two, four, eight or sixteen. The larger the group, the more variables are eliminated. The edges are also adjacent.

### Quiz: How many selection lines does an 8:1 multiplexer need?
- a) 2
- b) 4
- c) 3
- d) 8
**Correct: c** — 2^{3} = 8, so 3 lines are needed.

### Quiz: In a JK flip-flop with J = K = 1, the output:
- a) Switches on each pulse
- b) It is set to 0
- c) It is set to 1
- d) It is prohibited
**Correct: a** — With J and K at one, the flip-flop switches.

### Quiz: What is the correct order of the columns of a Karnaugh map?
- a) 00, 01, 10, 11
- b) 00, 11, 01, 10
- c) 01, 00, 10, 11
- d) 00, 01, 11, 10
**Correct: d** — Gray code is used: 00, 01, 11, 10.

### Case study
**Prompt:** An output F(A,B,C,D) is 1 at minterms 0, 1, 2, 3, 8, 9, 10, and 11. Simplify F with a Karnaugh map and plot how many flip-flops are needed for a modulo 10 counter.
**Solution:**
- The 1's fill the rows **AB = 00** and **AB = 10**
- They form a **group of 8** (adjacent edges)
- In the group only **B = 0** is constant
- **F = B'**
- Counter modulo 10: **2^{4} = 16 ≥ 10 → 4 flip-flops**

### Exam summary
- **MUX** 2^{n}:1 and **DEMUX** 1:2^{n}
- **D**: Q^{+} = D · **JK**: JQ' + K'Q · **T**: T ⊕ Q
- **2^{n} ≥ N** for counters
- Truth table → **SOP** → Karnaugh
- **Gray** order and groups of powers of 2
> Narration: To take to the exam: two-to-n-to-one multiplexer and one-to-two-to-n demultiplexer. The D, the J K and the T have their equations. A counter needs two to the n greater than or equal to N. And from the truth table the sum of products is obtained, which is simplified with Karnaugh, using Gray order and groups of powers of two.

## 02 - Three-phase systems- generator and Y and Δ connections
*Spec:* `specs/Electrical Circuits 2 - 02 - Three-phase systems- generator and Y and Δ connections.json` · Source: class slides

### Three-phase systems: generator and Y and Δ connections
*Line and phase voltages and currents*
<sub>Electrical Circuits 2 · Topic 2</sub>
> Narration: In this video we see the three-phase generator and its two connections, star and delta, with the relationships between line and phase voltages and currents.

### Overview of a three-phase system
| elements | Options |
|---|---|
| generator | Star (Y) or Delta (Δ) |
| Burden | Star (Y) or Delta (Δ) |
| Balance | Balanced or unbalanced |
| sequence | Positive abc or negative cba |

*Note:* The neutral only exists if the source or load is in star
> Narration: A three-phase system has a generator and a load. Each one can be connected in star or delta. The load can be balanced or unbalanced, and the sequence can be positive, a b c, or negative, c b a. The neutral only exists if the source or load is in star.

### Star generator (Y)
- Phase voltages (sec. +): `Van = V∠0° · Vbn = V∠−120° · Vcn = V∠120°` — 120° out of phase with each other; Van + Vbn + Vcn = 0
- line voltage: `V_LL = √3 · V_LN` — With V_LN = 120 V: V_LL = 208 V
- Current: `I_L = I_F` — The line and the phase carry the same current
> Narration: In the star generator, the positive sequence phase voltages are V with angle zero, minus one hundred and twenty, and one hundred and twenty degrees. They are one hundred and twenty degrees out of phase with each other and their sum is zero. The line voltage is the root of three times the phase voltage: with one hundred and twenty phase volts, two hundred and eight line volts come out. And the line current is equal to the phase current.

### Line Voltages (sec. +, 120 V phase)
| Phase | Line by line |
|---|---|
| Van = 120∠0° | Vab = 208∠30° |
| Vbn = 120∠−120° | Vbc = 208∠−90° |
| Vcn = 120∠120° | Vca = 208∠150° |

*Note:* In sec. +, V_LN lags its V_LL by 30°; in sec. −, advance 30°
> Narration: In positive sequence, the line-to-line voltage Vab is two hundred and eight with an angle of thirty degrees, Vbc with minus ninety, and Vca with one hundred and fifty. In positive sequence the phase voltage lags its line voltage by thirty degrees, and in negative sequence it advances it.

### Delta connection (Δ)
- Voltages: `V_L = V_F` — There are only line-to-line voltages, 120° out of phase
- Currents: `I_L = √3 · I_F` — In sec. +, I_L lags its I_F 30°
- Neutral: `Does not exist` — There is only neutral in star
> Narration: In delta, the line voltage is equal to the phase voltage and there are only line-to-line voltages, one hundred and twenty degrees out of phase. The line current is the root of three times the phase current and, in positive sequence, the line current lags the phase current by thirty degrees. In delta there is not neutral.

### And in front of Δ
**Star Y**
- **V_LL = √3 V_F**
- **I_L = I_F**
- Has **neutral**
- Two voltages: line-neutral and line-line
**DeltaΔ**
- **V_L = V_F**
- **I_L = √3 I_F**
- **Sin neutro**
- Line-to-line voltages only
> Narration: In a star, the line voltage is the root of three times the phase voltage, the line current is equal to the phase current, and there is neutral, with two types of voltage. In delta the voltage is the same, the line current is root three times the phase current, and there is not neutral.

### Quiz: A Y generator has V_LN = 120 V. What is V_LL?
- a) 120 V
- b) 208 V
- c) 240 V
- d) 360 V
**Correct: b** — V_LL = √3 × 120 ≈ 208 V.

### Quiz: In a Δ connection, the relationship between line and phase current is:
- a) I_L = I_F
- b) I_L = I_F / √3
- c) I_L = 3 I_F
- d) I_L = √3 I_F
**Correct: d** — In delta the line current is √3 times that of the phase.

### Quiz: In a balanced three-phase system, the sum of the three phase voltages is:
- a) Zero
- b) 3 V
- c) √3 V
- d) V
**Correct: a** — Out of phase with each other by 120°, their phasor sum is zero.

### Case study
**Prompt:** A Y generator delivers 120 V phase (+ sequence) to a Δ balanced load of 30 Ω per phase (resistive). Calculates line voltage, phase current and line current.
**Solution:**
- **V_LL** = √3 × 120 ≈ **208 V**
- At load Δ: **V_F = V_L = 208 V**
- **I_F** = 208 / 30 ≈ **6.93 A**
- **I_L** = √3 × 6.93 ≈ **12 A**
- Non-neutral in Δ; the source And yes it has it

### Exam summary
- **Y**: V_LL = √3 V_F · I_L = I_F · with neutral
- **Δ**: V_L = V_F · I_L = √3 I_F · without neutral
- Phases out of phase **120°**; sum = 0
- Sec. + (abc) and sec. − (cba)
- 120 V phase → **208 V** line
> Narration: To take to the exam: in a star the line voltage is the root of three times the phase voltage, the current is the same and there is a neutral. In delta the voltage is the same, the line current is root three times the phase current and there is not neutral. The phases are one hundred and twenty degrees out of phase and add up to zero. And one hundred and twenty phase volts are equivalent to two hundred and eight line volts.

## 03 - Balanced three-phase loads, power and power factor correction
*Spec:* `specs/Electrical Circuits 2 - 03 - Balanced three-phase loads, power and power factor correction.json` · Source: class slides

### Balanced loads, power and power factor
*Three-phase power, wattmeters and correction with capacitors*
<sub>Electrical Circuits 2 · Topic 3</sub>
> Narration: In this video we see balanced three-phase loads, the calculation of three-phase power, measurement with wattmeters and how to correct the power factor with capacitors.

### Star balanced load
- **Z_AN = Z_BN = Z_CN**: same impedances
- Neutral current **I_N = 0**
- **I_A = V_AN / Z_AN**, 120° out of phase with each other
- It can be reduced to single-phase: one phase with neutral
- A delta is equivalent to a Y with **Z_Y = Z_Δ / 3**
> Narration: In a star balanced load the three impedances are equal, the neutral current is zero, and each line current is the phase voltage across the impedance, one hundred and twenty degrees out of phase. It can be reduced to a single-phase circuit, with one phase and neutral, and a delta is equivalent to a star with impedance equal to that of the delta divided by three.

### Three-phase power
- active power: `P_T = 3 V_F I_F cosθ = √3 V_L I_L cosθ` — θ = impedance angle in W
- Reactive power: `Q_T = √3 V_L I_L sinθ` — in VAR
- Apparent and power factor: `S_T = √3 V_L I_L · Fp = cosθ = P_T / S_T` — in VA
> Narration: Three-phase active power is three times the phase voltage times the phase current times the cosine of theta, which is equal to root three times the line voltage, times the line current, times the cosine of theta. The reactive uses the sine, and the apparent is root three times V L times I L. The power factor is the cosine of theta, the active power divided by the apparent.

### Example: Balanced Y, Z = 30∠45° Ω, V_L = 208 V
| Calculation | Result |
|---|---|
| V_F = 208 / √3 | 120 V |
| I = 120 / 30 | 4 A |
| P per phase = 120 · 4 · cos 45° | 339.4 W |
| P_T = 3 × 339.4 | ≈ 1019 W |

*Note:* Also: P_T = √3 · 208 · 4 · cos 45° ≈ 1019 W
> Narration: With a star load of thirty ohms at forty-five degrees and two hundred and eight line volts, the phase voltage is one hundred and twenty volts and the current is four amperes. The power per phase is one hundred twenty times four times the cosine of forty-five, three hundred thirty-nine point four watts. The total is three times that, about one thousand nineteen watts, the same result as the formula with line voltage.

### Measurement with wattmeters
**two wattmeters**
- Reference on one line (ex. B)
- **W_T = W_A + W_C**
- Serves with loads **balanced or not**
- Without neutral: 3 wires
**three wattmeters**
- One for **each phase**
- **W_T = W_A + W_B + W_C**
- Also works **unbalanced**
- With neutral: 4 wires
> Narration: With the two-wattmeter method, one line is taken as a reference and the total power is the sum of the two readings. Serves with balanced or unbalanced loads, without neutral. With three wattmeters, one is measured for each phase and they are added. It also works with unbalanced loads, in systems with neutral.

### Improve power factor
1. **Calculate current P, Q and angle**
2. **Set the new Fp: Q_new = P · tan θ_new**
3. **Capacitors: Q_C = Q_old − Q_new**
4. **Divide by 3: Q_C per phase**
5. **X_C = V_F² / Q_C1 and C = 1 / (ω X_C)**
> Narration: To improve the power factor, the current active power, reactive power and angle are calculated first. The new power factor is then set, with new Q equal to P times the tangent of the new angle. The capacitors provide Q C equal to the previous Q minus the new Q, it is divided by three for each phase, and the capacitive reactance and capacitance are calculated.

### Quiz: The three-phase active power of a balanced load is:
- a) √3 V_L I_L sinθ
- b) 3 V_L I_L
- c) √3 V_L I_L cosθ
- d) V_L I_L cosθ
**Correct: c** — P_T = √3 · V_L · I_L · cosθ.

### Quiz: A load in Δ of 30 Ω per phase is equivalent to a Y of:
- a) 10 Ω
- b) 30 Ω
- c) 90 Ω
- d) 3 Ω
**Correct: a** — Z_Y = Z_Δ / 3 = 10 Ω.

### Quiz: To correct the power factor of an inductive load, add:
- a) Series inductors
- b) Parallel Capacitors
- c) Resistors
- d) More inductive charging
**Correct: b** — The capacitors provide reactive and compensate for the inductive.

### Case study
**Prompt:** A three-phase plant consumes P = 100 kW with Fp = 0.8 lagging. We want to raise the Fp to 0.95 lagging with capacitors. Calculate the reactive power that the capacitors must provide.
**Solution:**
- Fp = 0.8 → θ = 36.87° → **Q_ant = 100 · tan 36.87° = 75 kVAR**
- Fp new = 0.95 → θ = 18.19° → **Q_new = 100 · tan 18.19° ≈ 32.9 kVAR**
- **Q_C = 75 − 32.9 ≈ 42.1 kVAR**
- Per phase: Q_C1 ≈ 14 kVAR
- With V_F: X_C = V_F² / Q_C1 and C = 1 / (ω X_C)

### Exam summary
- Balanced: **I_N = 0**, reduction to single phase
- **P_T = √3 V_L I_L cosθ**
- **Z_Y = Z_Δ / 3**
- Wattmeters: **two or three**
- Correct Fp: **Q_C = Q_old − Q_new**
> Narration: To take to the exam: in a balanced load the neutral current is zero and is reduced to single phase. Active power is root three times V L times I L times cosine of theta. A delta is equivalent to a star with impedance out of three. They are measured with two or three wattmeters. And to correct the power factor, the capacitors provide previous Q minus new Q.

## 04 - Unbalanced three-phase loads
*Spec:* `specs/Electrical Circuits 2 - 04 - Unbalanced three-phase loads.json` · Source: class slides

### Unbalanced three-phase loads
*Delta, 4-wire star and 3-wire star*
<sub>Electrical Circuits 2 · Topic 4</sub>
> Narration: In this video we see unbalanced three-phase loads: delta, four-wire star and three-wire star with neutral displacement.

### What changes when unbalancing?
- Phase impedances **are no longer the same**
- The currents **are not equal** nor are they at 120°
- In Y, **I_N ≠ 0** (with neutral connected)
- Reduction to single-phase does not work: it is resolved **phase by phase**
- The total power is the **sum of the three phases**
> Narration: In an unbalanced load the phase impedances are no longer equal, so the currents are not equal nor are they at one hundred and twenty degrees. In star with neutral, the neutral current is no longer zero. Reduction to single-phase does not work: it is resolved phase by phase, and the total power is the sum of the three phases.

### Unbalanced load in delta
- Phase currents: `I_AB = V_AB / Z_AB · I_BC = V_BC / Z_BC · I_CA = V_CA / Z_CA` — Each phase directly sees the line voltage
- Line currents (Kirchhoff): `I_A = I_AB − I_CA · I_B = I_BC − I_AB · I_C = I_CA − I_BC` — They no longer comply with I_L = √3 I_F
- Total power: `P_T = P_AB + P_BC + P_CA` — Each P = V · I · cosθ of its phase
> Narration: In delta, each phase sees the line voltage directly, so the phase current is the voltage across the impedance of that phase. The line currents are obtained by Kirchhoff: I A is I A B minus I C A, and so on. They no longer fulfill the root-three relationship. The total power is the sum of the power of each phase.

### 4-wire unbalanced star
- Line currents: `I_A = V_AN / Z_A · I_B = V_BN / Z_B · I_C = V_CN / Z_C` — The neutral keeps the phase voltages fixed
- neutral current: `I_N = I_A + I_B + I_C` — Phasor sum; ≠ 0 if there is imbalance
- power: `P_T = P_AN + P_BN + P_CN` — Q_T = Q_A + Q_B + Q_C · S_T = √(P² + Q²)
> Narration: In a four-wire star, the neutral keeps the phase voltages fixed, so each current is the phase voltage divided by its impedance. The neutral current is the phasor sum of the three currents, and is not zero if there is an imbalance. The power is the sum per phase, both active and reactive.

### 3-wire unbalanced star
- Admittances: `Y = 1 / Z` — More comfortable to add branches
- Neutral displacement: `V_on = (V_AN·Y_A + V_BN·Y_B + V_CN·Y_C) / (Y_A + Y_B + Y_C)` — Without neutral, the center of the load moves
- Current load voltages: `V_Ao = V_AN − V_on  ·  I_A = V_Ao · Y_A` — I_A + I_B + I_C = 0 is satisfied
> Narration: In a three-wire star there is no neutral to fix the center of the load, so it moves. With admittances, the neutral displacement voltage is the sum of each phase voltage times its admittance, divided by the sum of admittances. The actual voltages at the load are the phase voltage minus that offset, and the current in each phase is that voltage times its admittance. It is always true that the three currents add up to zero.

### Example Y 4-wire: 120 V phase, sec. +
| Phase | Z | I |
|---|---|---|
| A | 10 Ω | 12∠0° A |
| B | 20 Ω | 6∠−120° A |
| C | 20 Ω | 6∠120° A |
| Neutral | — | I_N = 6∠0° A |

*Note:* P_T = 1440 + 720 + 720 = 2880 W
> Narration: With a four-wire load of one hundred and twenty phase volts, resistances of ten, twenty and twenty ohms, the currents are twelve, six and six amperes. The two six amperes at plus and minus one hundred and twenty degrees add up to minus six, so the neutral current is twelve minus six, equal to six amperes. The total power is one thousand four hundred and forty plus seven hundred twenty plus seven hundred twenty, two thousand eight hundred and eighty watts.

### Quiz: In an unbalanced 4-wire star, the neutral current is:
- a) always zero
- b) The greatest current
- c) The average
- d) The phasor sum I_A + I_B + I_C
**Correct: d** — I_N is the phasor sum of the line currents.

### Quiz: In an unbalanced 3-wire star, V_on is called:
- a) Neutral displacement voltage
- b) line voltage
- c) Phase voltage
- d) Reference voltage
**Correct: a** — It is the displacement of the neutral.

### Quiz: In an unbalanced load Δ, the line current I_A is:
- a) √3 I_AB
- b) I_AB − I_CA
- c) I_AB + I_BC
- d) I_AB
**Correct: b** — By Kirchhoff at node A: I_A = I_AB − I_CA.

### Case study
**Prompt:** A 3-wire Y load has Z_A = 10 Ω, Z_B = Z_C = 20 Ω (resistive), supplied with 120 V phase, positive sequence. Calculate the neutral displacement V_on and the current I_A.
**Solution:**
- Admittances: **Y_A = 0.1 S**, **Y_B = Y_C = 0.05 S**
- V_BN·Y_B + V_CN·Y_C = 0.05 · (−120) = **−6**
- Numerador = 12 − 6 = 6; denominador = 0.2
- **V_on = 6 / 0.2 = 30 V ∠0°**
- **V_Ao = 120 − 30 = 90 V** → **I_A = 90 · 0.1 = 9 A**

### Exam summary
- Unbalanced: **resolve phase by phase**
- **Δ**: I_A = I_AB − I_CA (Kirchhoff)
- **And 4 wires**: I_N = I_A + I_B + I_C ≠ 0
- **Y 3 wires**: **V_on** = ΣV·Y / ΣY
- P_T, Q_T = **sum of phases**
> Narration: To take to the exam: unbalanced loads are resolved phase by phase. In delta, the line currents exit through Kirchhoff. In a four-wire star, the neutral current is the phasor sum. In a three-wire star, the neutral displacement is calculated with admittances. And the total powers are the sum of the phases.

## 05 - First-order transients- RL and RC circuits
*Spec:* `specs/Electrical Circuits 2 - 05 - First-order transients- RL and RC circuits.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### First-order transients: RL and RC circuits
*Time constant, natural and forced response*
<sub>Electrical Circuits 2 · Topic 5</sub>
> Narration: In this video we see the first order transients in R L and R C circuits: the energy storage, the time constant and the complete response.

### Capacitor and inductor
**Capacitor**
- Energy: **w_C = ½ C v²**
- **v_C does not change** instantly
- **i_C = C · dv/dt**
- In DC stable: **open circuit**
**Inductor**
- Energy: **w_L = ½ L i²**
- **i_L does not change** instantly
- **v_L = L · di/dt**
- In DC stable: **short circuit**
> Narration: The capacitor stores energy in an electric field: a half C V square. Its voltage cannot change instantaneously, and the current is C times the derivative of the voltage. In stable direct current it behaves as an open circuit. The inductor stores energy in a magnetic field: a half L I square. Its current cannot change instantaneously, and the voltage is L times the derivative of the current. In stable direct current it behaves like a short circuit.

### Time constant τ
| circuit | time constant | Continuous variable |
|---|---|---|
| RC | τ = R · C | v_C(t) |
| RL | τ = L / R | i_L(t) |

*Note:* After ≈ 5τ the circuit reaches the stable regime (≈ 99.3 %)
> Narration: The time constant of an R C circuit is R times C, and that of an R L circuit is L times R. The variable that cannot jump is the capacitor voltage or the inductor current. After about five time constants the circuit reaches the stable regime, about ninety-nine percent.

### Complete answer
- General form: `x(t) = x(∞) + [x(0^{+}) − x(∞)] · e^{−t/τ}` — x(∞) = final value x(0⁺) = initial value just after switching
- Decomposition: `x(t) = forced response + natural response` — Forced: the source · Natural: decays with e^(−t/τ)
- Tras t = τ: `63.2 % del cambio total` — At 5τ: 99.3%
> Narration: The full answer is the final value plus the difference between the initial and final value, multiplied by e to the minus t between tau. It can be seen as the sum of the forced response, which depends on the source, and the natural response, which decays exponentially. After a constant time, sixty-three percent of the change has been made, and at five, ninety-nine percent.

### Method to resolve a transient
1. **Find the initial condition v_C(0⁺) or i_L(0⁺)**
2. **Find the final value x(∞) with the steady state**
3. **Calculate τ with the equivalent resistance**
4. **Write x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ)**
5. **Obtain the other variables with v=L·di/dt or i=C·dv/dt**
> Narration: The initial condition, the capacitor voltage or inductor current just before switching, is found first because it is conserved. Second, the final value with the stable state. Third, the time constant with the equivalent resistance seen by the element. Fourth, write the general answer. And finally, the other variables are obtained with the derivative relationships.

### RC example: 12 V, 2 kΩ and 100 microfarads
| time | v_C(t) = 12(1 − e^(−t/0.2)) |
|---|---|
| τ = RC = 0.2 s | — |
| t = 0.2 s (1τ) | 7.58 V |
| t = 0.6 s (3τ) | 11.40 V |
| t = 1 s (5τ) | 11.92 V |

*Note:* Load: v_C(0⁺) = 0, v_C(∞) = 12 V
> Narration: If we charge a hundred microfarad capacitor with twelve volts through two kiloohms, tau is zero point two seconds. The voltage is twelve times one minus e to the minus t between zero point two. At a time constant it is worth seven point fifty-eight volts, at three, eleven point four, and at five, eleven point ninety-two volts.

### Quiz: The time constant of an RC circuit is:
- a) L / R
- b) R · C
- c) R / C
- d) 1 / (R · C)
**Correct: b** — For an R C circuit, τ = R C.

### Quiz: What variable cannot change instantaneously in an inductor?
- a) Its voltage
- b) The resistance
- c) The power
- d) Your current
**Correct: d** — The inductor current is continuous; the voltage can jump.

### Quiz: After t = 5τ, the response reaches approximately:
- a) 99.3% of final value
- b) 63.2% of final value
- c) 50 %
- d) 100% accurate
**Correct: a** — With e^(−5) ≈ 0.0067, it is about 99.3%.

### Case study
**Prompt:** In a series RL circuit, V = 20 V, R = 10 Ω, and L = 0.5 H. The switch closes at t = 0 with zero initial current. Find τ, i(t) and the current at t = τ.
**Solution:**
- **τ = L/R = 0.5 / 10 = 0.05 s**
- **i(0⁺) = 0** (the inductor conserves its current)
- **i(∞) = V/R = 20 / 10 = 2 A**
- **i(t) = 2(1 − e^(−20t)) A**
- At t = τ: **i = 2(1 − 0.368) ≈ 1.26 A**; stable regime at ≈ **0.25 s**

### Exam summary
- **w_C = ½Cv²**, **w_L = ½Li²**
- **v_C** and **i_L** do not jump
- **τ_RC = RC** · **τ_RL = L/R**
- **x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ)**
- Estable a ≈ **5τ**
> Narration: To take to the exam: the energy of the capacitor is a half C V square, and that of the inductor a half L I square. The capacitor voltage and inductor current do not jump. Tau is R C in an R C circuit, and L between R in an R L. The full answer is the final value plus the initial difference times the exponential, and the steady state comes to about five time constants.

## 06 - Second order RLC circuits
*Spec:* `specs/Electrical Circuits 2 - 06 - Second order RLC circuits.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Second order RLC circuits
*Natural response: overdamped, critical and underdamped*
<sub>Electrical Circuits 2 · Topic 6</sub>
> Narration: In this video we see second-order R L C circuits: their characteristic equation and the three types of natural response, depending on the damping.

### Dual energy circuits
- They have **two elements that store energy**: L and C
- The differential equation is **second order**
- Total response = **forced + natural**
- Two initial conditions: **v_C(0⁺)** and **i_L(0⁺)**
- There is **duality** series ↔ parallel
> Narration: R L C circuits have two elements that store energy, the coil and the capacitor, so the differential equation is second order. The total response is the sum of the forced and the natural. Two initial conditions are needed: the capacitor voltage and the inductor current. And there is duality between the series and parallel circuit.

### Serial RLC Parameters
- Characteristic equation: `s² + (R/L)·s + 1/(LC) = 0` — Its roots s₁ and s₂ determine the answer
- Damping coefficient: `α = R / (2L)` — In parallel: α = 1 / (2RC)
- natural frequency: `ω₀ = 1 / √(LC)` — Roots: s = −α ± √(α² − ω₀²)
> Narration: The characteristic equation of the R L C series is s squared plus R over L times s, plus one over L C, equal to zero. The damping coefficient alpha is R over two L, and in parallel it is one over two R C. The natural frequency omega zero is one over root L C. The roots are minus alpha, plus or minus the root of alpha squared minus omega zero squared.

### Three types of response
| case | Condition | roots | Answer |
|---|---|---|---|
| Overdamped | α > ω₀ | different reals | A₁e^(s₁t) + A₂e^(s₂t) |
| Criticism | α = ω₀ | royal double | (A₁ + A₂t)e^(−αt) |
| Underdamped | α < ω₀ | Complex | e^(−αt)(A cos ω_d t + B sin ω_d t) |

*Note:* ω_d = √(ω₀² − α²) · only the underdamped one oscillates
> Narration: If alpha is greater than omega zero, the response is overdamped: two distinct real roots and two decreasing exponentials. If they are equal, it is critically damped, with a double real root. And if alpha is less, it is underdamped: complex roots and a decaying oscillation, often omega d equal to the root of omega zero squared minus alpha squared. Only the underdamped one oscillates.

### How to solve an RLC
1. **Calculate α and ω₀**
2. **Compare to know the damping case**
3. **Obtain the roots of the characteristic equation**
4. **Total response = forced + natural**
5. **Find constants with v_C(0⁺) and i_L(0⁺)**
> Narration: First alpha and omega zero are calculated. They are compared to know the damping case and the roots of the characteristic equation are obtained. The total response is the forced plus the natural response, and finally the constants are found with the two initial conditions, the capacitor voltage and the inductor current.

### Quiz: If α < ω₀ in an RLC, the answer is:
- a) Overdamped
- b) Critically damped
- c) Underdamped (oscillatory)
- d) Unstable
**Correct: c** — With α < ω₀ the roots are complex and the response oscillates.

### Quiz: The natural frequency of a series RLC is:
- a) 1 / √(LC)
- b) R / 2L
- c) √(LC)
- d) 1 / (RC)
**Correct: a** — ω₀ = 1 / √(LC).

### Quiz: A series RLC with L = 0.1 H and C = 1 mF is critically damped with R equal to:
- a) 10 Ω
- b) 40 Ω
- c) 5 Ω
- d) 20 Ω
**Correct: d** — R_critical = 2√(L/C) = 2 · 10 = 20 Ω.

### Case study
**Prompt:** A RLC series has R = 40 Ω, L = 0.1 H, and C = 1 mF. Determine α, ω₀, the type of response and the roots.
**Solution:**
- **α = R / 2L = 40 / 0.2 = 200 s⁻¹**
- **ω₀ = 1/√(LC) = 1/√(10⁻⁴) = 100 rad/s**
- **α > ω₀** → **overdamped** response
- s = −200 ± √(200² − 100²) = −200 ± 173.2
- **s₁ ≈ −26.8** and **s₂ ≈ −373.2**; Critical R = **20 Ω**

### Exam summary
- RLC = **second order**, 2 initial conditions
- **α = R/2L** · **ω₀ = 1/√(LC)**
- **α > ω₀**: over · **α = ω₀**: critical · **α < ω₀**: sub
- Only the **underdamped** oscillates, with **ω_d**
- Total = **forced + natural**
> Narration: To take to the exam: the R L C is second order and needs two initial conditions. Alpha is R between two L and omega zero is one between root of L C. If alpha is greater, it is overdamped; if equal, criticism; and if it is smaller, underdamped, the only one that oscillates with omega d. The total response is the forced plus the natural one.

## 07 - Laplace transform and the transformed circuit
*Spec:* `specs/Electrical Circuits 2 - 07 - Laplace transform and the transformed circuit.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Laplace transform and the transformed circuit
*Going from differential equations to algebra*
<sub>Electrical Circuits 2 · Topic 7</sub>
> Narration: In this video we see the Laplace transform and how it is used to solve circuits: the circuit is transformed to the s domain, solved with algebra and returned to time.

### Definition and properties
- Laplace transformation: `F(s) = ∫₀^∞ f(t) · e^(−st) dt` — s = σ + jω · convert time into complex frequency
- Derivative: `L{ f′(t) } = s·F(s) − f(0)` — This is where the initial conditions come in.
- Comprehensive: `L{ ∫f dt } = F(s) / s` — Linearity: L{a·f + b·g} = a·F + b·G
> Narration: The Laplace transform is the integral from zero to infinity of f of t times e to the minus s t. The transform of a derivative is s times F of s minus f of zero, and that is where the initial conditions come in. That of an integral is F of s among s. And it is linear.

### basic pairs
| f(t) | F(s) |
|---|---|
| δ(t) impulse | 1 |
| u(t) step | 1 / s |
| trap | 1 / s² |
| e^(−at) | 1 / (s + a) |
| sin ωt | ω / (s² + ω²) |
| cos ωt | s / (s² + ω²) |

*Note:* Learn them: almost all problems use these pairs
> Narration: The basic pairs: the momentum becomes one. The step in one among s. The ramp in one square between each other. The exponential e a la minus a t in one over s plus a. The sine in omega divided by s squared plus omega squared, and the cosine in s divided by s squared plus omega squared.

### The transformed circuit
| elements | In the domain s | Source by initial condition |
|---|---|---|
| Resistor R | R | None |
| Inductor L | sL | L·i(0) source in series |
| Capacitor C | 1 / (sC) | Source v(0)/s in series |

*Note:* If the initial conditions are zero, only the impedance remains
> Narration: In the transformed circuit, the resistor remains R. The inductor becomes an impedance s L, with a source L times i of zero in series. The capacitor becomes one with each other C, with a source v of zero with each other in series. If the initial conditions are zero, only the impedance remains.

### How to solve with Laplace
1. **Find initial conditions i_L(0⁻) and v_C(0⁻)**
2. **Draw the transformed circuit in s**
3. **Solve with Kirchhoff's laws (algebra)**
4. **Decompose into partial fractions**
5. **Inverse transform: get f(t)**
> Narration: First the initial conditions are found. The transformed circuit is then drawn in the s domain and solved with Kirchhoff's laws, using only algebra. It is then decomposed into partial fractions and, with the inverse transform and the pair table, the response in time is obtained.

### Advantages
**classic method**
- Solve **differential equation**
- Constants for **initial conditions**
- Length in order 2 or more
- You have to add forced + natural
**Laplace**
- Just **algebra**
- Initial conditions **already included**
- Give the **full** answer at once
- Used for DC, AC and other excitations
> Narration: The classical method requires solving the differential equation, finding constants with the initial conditions, and adding the forced response to the natural one. With Laplace there is only algebra, the initial conditions are already included, it gives the total answer at once, and it works for direct current, alternating current and other excitations.

### Quiz: The Laplace transform of the unit step u(t) is:
- a) 1
- b) 1 / s
- c) 1 / s²
- d) yes
**Correct: b** — L{u(t)} = 1/s.

### Quiz: An inductor with i(0) = 0 is represented in the s domain as:
- a) 1 / (sL)
- b) L / s
- c) sC
- d) An impedance sL
**Correct: d** — The inductor is an impedance sL.

### Quiz: The transformation of the derivative f′(t) is:
- a) s·F(s) − f(0)
- b) F(s) / s
- c) s·F(s) + f(0)
- d) F(s) − f(0)
**Correct: a** — L{f′} = sF(s) − f(0).

### Case study
**Prompt:** A series RL circuit (R = 10 Ω, L = 0.5 H) is connected to a 20 V step with i(0) = 0. Use Laplace to find i(t).
**Solution:**
- Source: **V(s) = 20 / s**; impedance: **Z(s) = 10 + 0.5s**
- **I(s) = V(s) / Z(s) = 20 / [s(10 + 0.5s)] = 40 / [s(s + 20)]**
- Partial fractions: **I(s) = 2/s − 2/(s + 20)**
- Inverse: **i(t) = 2 − 2e^(−20t) = 2(1 − e^(−20t)) A**
- It matches the classical method: **τ = 0.05 s**

### Exam summary
- **F(s) = ∫₀^∞ f(t)e^(−st) dt**
- **L{f′} = sF(s) − f(0)**
- Pairs: **u → 1/s**, **e^(−at) → 1/(s+a)**
- **L → sL**, **C → 1/(sC)** with sources of initial conditions
- Transform → algebra → **partial fractions** → inverse
> Narration: To take to the exam: the Laplace transform is the integral of f times e to the minus s t. That of a derivative is s F of s minus f of zero. The step is one among s and the exponential is one among s plus a. The inductor is s L and the capacitor is one of s C, with sources due to the initial conditions. And the process is to transform, solve with algebra, partial fractions and inverse.

## 08 - Transfer function, poles, zeros and stability
*Spec:* `specs/Electrical Circuits 2 - 08 - Transfer function, poles, zeros and stability.json` · Source: class slides

### Transfer function, poles, zeros and stability
*How the location of the poles defines the answer*
<sub>Electrical Circuits 2 · Topic 8</sub>
> Narration: In this video we see the transfer function, how its poles and zeros are obtained, and how the location of the poles determines the stability of the system.

### Transfer function
- Definition: `H(s) = Y(s) / X(s)` — Output between input, with initial conditions at zero
- General form: `H(s) = N(s) / D(s) = K (s − z₁)(s − z₂)… / (s − p₁)(s − p₂)…` — z = zeros · p = poles
- impulse response: `h(t) = L⁻¹{ H(s) }` — With input δ(t): Y(s) = H(s)
> Narration: The transfer function is the output between the input in domain s, with zero initial conditions. It is written as a numerator between a denominator. The roots of the numerator are the zeros and those of the denominator are the poles. And the impulse response is the inverse transformation of H of s.

### Poles and zeros
**Zeros**
- Roots of **numerator N(s)**
- They make **H(s) = 0**
- Shape the response
- They do not define stability
**Poles**
- Roots of **denominator D(s)**
- They make **H(s) → ∞**
- They define **the free response**
- They determine **stability**
> Narration: The zeros are the roots of the numerator: they make H of s zero. They shape the response but do not define stability. The poles are the roots of the denominator: they make H of s tend to infinity. They define the free response and determine stability. The order of the system is the degree of the denominator.

### Free response according to the pole
| pole | Response in time | behavior |
|---|---|---|
| Negative real (−a) | e^(−at) | Decay |
| Complejo (−σ ± jω) | e^(−σt) cos(ωt + φ) | Oscillates and decays |
| Origin (0) | constant | Marginal |
| Imaginary (± jω) | Sinusoidal | Oscillates without decaying |
| Right half plane (+a) | e^(+at) | Grows: unstable |

*Note:* A pole in the right semiplane is enough for instability
> Narration: A negative real pole gives a decaying exponential. A complex pair with a negative real part gives a decaying oscillation. A pole at the origin gives a constant, and a pure imaginary pair a sustained oscillation: both are marginal. A pole in the right half-plane gives an increasing exponential: the system is unstable. Just one is enough.

### Stability criterion
| System type | Poles |
|---|---|
| Stable (strictly) | All in the left half plane (Re < 0) |
| Marginally stable | Simple on the jω axis; none in the right |
| Unstable | Some pole in the right half-plane, or repeated poles in jω |

*Note:* Stable: impulse response tends to zero with t → ∞
> Narration: A system is stable if all its poles are in the left half plane. It is marginally stable if it has simple poles on the omega j axis and none on the right. And it is unstable if any pole is in the right half plane, or if there are repeated poles on the imaginary axis. Stable means that the impulse response tends to zero.

### How to analyze H(s)
1. **Numerator and denominator factor**
2. **Numerator roots = zeros**
3. **Roots of the denominator = poles**
4. **Order = degree of the denominator**
5. **Locate the poles: are they at Re < 0?**
> Narration: First the numerator and denominator are factored. The roots of the numerator are the zeros and those of the denominator are the poles. The order is the degree of the denominator. And finally the poles are located: if they all have a negative real part, the system is stable.

### Quiz: The poles of H(s) are the roots of:
- a) The numerator
- b) The derivative
- c) The denominator
- d) The entrance
**Correct: c** — The poles are the roots of the denominator D(s).

### Quiz: A system is stable if all its poles are:
- a) In the left half plane
- b) In the right half plane
- c) At the origin
- d) Repeated over jω
**Correct: a** — Stability requires Re(p) < 0 for all poles.

### Quiz: H(s) = (s + 2) / [(s + 1)(s − 3)] is:
- a) Stable
- b) Marginally stable
- c) Critically damped
- d) Unstable
**Correct: d** — It has a pole at s = +3, in the right half plane.

### Case study
**Prompt:** Given H(s) = 10(s + 3) / [(s + 1)(s² + 2s + 5)], determine the order, zeros, poles, stability and gain in DC H(0).
**Solution:**
- **Order 3** (denominator degree: 1 + 2)
- **Cero**: s = −3
- **Poles**: s = −1 and s² + 2s + 5 = 0 → **s = −1 ± 2j**
- All with **Re = −1 < 0** → **stable system**
- **H(0) = 10 · 3 / (1 · 5) = 6**

### Exam summary
- **H(s) = Y/X** = N(s)/D(s)
- **Zeros**: roots of N · **Poles**: roots of D
- **Order** = grade of D(s)
- **Stable**: all poles with Re < 0
- Pole in the **right half plane** = unstable
> Narration: Takeaway to the exam: The transfer function is output between input, numerator between denominator. The zeros are the roots of the numerator and the poles are the roots of the denominator. The order is the degree of the denominator. It is stable if all the poles have a negative real part, and with one pole in the right half-plane it is unstable.

## 09 - Bode plots and passive filters
*Spec:* `specs/Electrical Circuits 2 - 09 - Bode plots and passive filters.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Bode plots and passive filters
*Frequency response: magnitude, phase and cutoff frequency*
<sub>Electrical Circuits 2 · Topic 9</sub>
> Narration: In this video we see Bode plots and passive filters: how the frequency response is graphed, what the cutoff frequency is, and the four types of filter.

### Frequency response
- H(s) is evaluated at s = jω: `H(jω) = |H(jω)| ∠ φ(ω)` — Magnitude and phase as a function of frequency
- Magnitude in decibels: `|H|_dB = 20 · log₁₀ |H(jω)|` — Horizontal axis on logarithmic scale (decade)
- Cutoff frequency: `|H(jω_c)| = |H|_max / √2   (−3 dB)` — RC: ω_c = 1/(RC) · RL: ω_c = R/L
> Narration: The frequency response is obtained by evaluating H of s in s equal to j omega: it gives a magnitude and a phase as a function of frequency. The magnitude is expressed in decibels, twenty times the logarithm, with the horizontal axis on a logarithmic scale. The cutoff frequency is where the magnitude falls to one root of two of its maximum, or minus three decibels. In an R C it is worth one between R C, and in an R L, R between L.

### Bode's rules (asymptotic approximation)
| elements | Magnitude | Phase |
|---|---|---|
| Pole in ω_c | 0 dB to ω_c and then −20 dB/decade | 0° → −90° (−45° en ω_c) |
| Zero in ω_c | 0 dB to ω_c and then +20 dB/decade | 0° → +90° (+45° en ω_c) |
| Constant K | 20 log K (horizontal line) | 0° |
| Pole at origin (1/s) | −20 dB/decade along the entire axis | −90° |

*Note:* With several poles and zeros, the slopes add up
> Narration: One pole at the cutoff frequency maintains zero decibels up to that point and then drops twenty decibels per decade; The phase goes from zero to minus ninety degrees, with minus forty-five at the cutoff frequency. A zero does the opposite: it rises twenty decibels per decade and the phase goes to plus ninety. A constant is a horizontal line of twenty log K. And with several poles and zeros, the slopes add up.

### The four passive filters
| Filter | Happens | Example with R, C |
|---|---|---|
| low pass | Low frequencies | Output on the capacitor |
| Highlights | High frequencies | Output on the resistor (with C in series) |
| bandpass | A band around ω₀ | Serial RLC, R output |
| reject band | Everything but a band | Serial RLC, output on L+C |

*Note:* Passives: R, L and C only; they do not amplify
> Narration: The low pass allows low frequencies to pass, for example with the output on the capacitor. The high passthrough lets the highs pass through, with the output at the resistor and capacitor in series. The bandpass passes a band around omega zero, with a series R L C and the output in the resistor. And the band rejecter lets everything pass but one band. They are passive: they use only R, L and C, and do not amplify.

### First order and bandpass filters
- RC Low Pass: `H(s) = 1 / (1 + sRC)` — DC gain 1; drops −20 dB/decade after ω_c
- RC High Passes: `H(s) = sRC / (1 + sRC)` — Gain 0 onDC; reaches 1 at high frequency
- Bandpass RLC series: `ω₀ = 1/√(LC) · Q = ω₀L/R · BW = R/L` — BW = bandwidth in rad/s; Q = ω₀ / BW
> Narration: The lowpass R C has H of s equal to one over one plus s R C: gain one in direct current, and drops twenty decibels per decade after the cutoff frequency. The high pass has s R C in the numerator: zero gain in direct current and one in high frequency. In a bandpass R L C series, the center frequency is one over root L C, the quality factor is omega zero L over R, and the bandwidth is R over L.

### Quiz: At the cutoff frequency of a first order filter, the gain is:
- a) 0 dB
- b) −3 dB
- c) −20 dB
- d) −6 dB
**Correct: b** — In ω_c the magnitude is 1/√2, that is, −3 dB.

### Quiz: An RC filter with the output taken at the capacitor is:
- a) low pass
- b) Highlights
- c) bandpass
- d) reject band
**Correct: a** — It lets the lows pass and attenuates the highs: pass lows.

### Quiz: After one pole, the slope of the magnitude in a Bode plot is:
- a) +20 dB/decade
- b) −40 dB/decade
- c) 0 dB/decade
- d) −20 dB/decade
**Correct: d** — Each pole contributes −20 dB per decade.

### Case study
**Prompt:** A low-pass RC filter has R = 1 kΩ and C = 1 microfarad. Find ω_c, f_c, and the magnitude and phase at ω = 10,000 rad/s.
**Solution:**
- **ω_c = 1/(RC) = 1 / (1000 · 10⁻⁶) = 1000 rad/s**
- **f_c = ω_c / 2π ≈ 159 Hz**
- At ω = 10,000: ω/ω_c = 10 → **|H| = 1/√(1 + 100) ≈ 0.0995**
- **|H|_dB = 20 log(0.0995) ≈ −20 dB** (one decade over ω_c)
- **Fase = −arctan(10) ≈ −84.3°**

### Exam summary
- **H(jω)**: magnitude in **dB = 20 log|H|** and phase
- **ω_c**: gain **−3 dB**; RC → 1/(RC)
- Pole: **−20 dB/decade**, phase 0° → −90°
- Zero: **+20 dB/decade**, phase 0° → +90°
- Filters: **low pass, high pass, band pass, band reject**
> Narration: To take to the exam: the frequency response is H of j omega, with magnitude in decibels and phase. At the cutoff frequency the gain is minus three decibels. One pole drops twenty decibels per decade and takes the phase from zero to minus ninety; a zero does the opposite. And the filters are low pass, high pass, band pass and band reject.

## 10 - Two-port networks- z and y parameters
*Spec:* `specs/Electrical Circuits 2 - 10 - Two-port networks- z and y parameters.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Two-port networks: z and y parameters
*Open circuit impedance, short circuit admittance*
<sub>Electrical Circuits 2 · Topic 10</sub>
> Narration: In this video we see two-port networks and two of their descriptions: the z parameters, for impedance, and the y parameters, for admittance.

### What is a two port?
- Network with **two pairs of terminals**: port 1 (input) and port 2 (output)
- Variables: **V₁, I₁, V₂, I₂** (currents entering the port)
- Only the relationship **between the ports** matters, not the interior
- It is described with a **array of parameters**
- There are **z, y, h and transmission parameters (ABCD)**
> Narration: A two-port network has two pairs of terminals: port one, input, and port two, output. The variables are the voltages V one and V two, and the currents I one and I two, entering each port. Only the relationship between the ports matters, not the interior, and is described with an array of parameters. There are z, y, h and transmission parameters.

### z parameters (impedance)
- Equations: `V₁ = z₁₁·I₁ + z₁₂·I₂   ·   V₂ = z₂₁·I₁ + z₂₂·I₂` — The currents are the independent variables
- How are they measured (open circuit): `z₁₁ = V₁/I₁ |I₂=0  ·  z₂₁ = V₂/I₁ |I₂=0` — z₂₂ = V₂/I₂ |I₁=0 · z₁₂ = V₁/I₂ |I₁=0
- Special cases: `Reciprocal: z₁₂ = z₂₁  ·  Symmetric: z₁₁ = z₂₂` — No dependent sources → reciprocal
> Narration: In the z parameters, the voltages depend on the currents: V one is z eleven I one plus z twelve I two, and V two is z twenty-one I one plus z twenty-two I two. They are measured with an open circuit port: z eleven is V one over I one with I two equal to zero. The network is reciprocal if z twelve is equal to z twenty-one, and symmetrical if z eleven is also equal to z twenty-two.

### Parameters and (admitance)
- Equations: `I₁ = y₁₁·V₁ + y₁₂·V₂   ·   I₂ = y₂₁·V₁ + y₂₂·V₂` — Voltages are the independent variables
- How are they measured (short circuit): `y₁₁ = I₁/V₁ |V₂=0  ·  y₂₁ = I₂/V₁ |V₂=0` — y₂₂ = I₂/V₂ |V₁=0 · y₁₂ = I₁/V₂ |V₁=0
- Relationship with z: `[y] = [z]⁻¹` — Reciprocal: y₁₂ = y₂₁ · Symmetric: y₁₁ = y₂₂
> Narration: In the y parameters, the currents depend on the voltages: I₁ is y₁₁V₁ + y₁₂V₂, and I₂ is y₂₁V₁ + y₂₂V₂. They are measured with one port shorted: y₁₁ is I₁ over V₁ with V₂ equal to zero. The y matrix is the inverse of the z matrix. The network is reciprocal if y₁₂ equals y₂₁.

### z vs y
| Parameters | Equations | Measurement condition |
|---|---|---|
| z (impedance) | V = [z]·I | Opposite port in open circuit (I = 0) |
| and (admitance) | I = [y]·V | Opposite port shorted (V = 0) |

*Note:* Not all two ports have z or y: they may not exist
> Narration: The z parameters relate voltages to currents and are measured with the other port in open circuit. The parameters and relate currents to voltages and are measured with the other port shorted. Not all two ports have z or y parameters: they may not exist.

### Quiz: To measure z₁₁, port 2 must be left:
- a) In short circuit (V₂ = 0)
- b) In open circuit (I₂ = 0)
- c) Con I₁ = 0
- d) Con V₁ = 0
**Correct: b** — z₁₁ = V₁/I₁ with I₂ = 0, i.e. port 2 open.

### Quiz: If z₁₂ = z₂₁, the network is:
- a) Symmetrical
- b) Activate
- c) No losses
- d) Reciprocal
**Correct: d** — That equality defines a reciprocal network.

### Quiz: The relationship between the parameter matrices y and z is:
- a) [y] = [z]⁻¹
- b) [y] = [z]ᵀ
- c) [y] = −[z]
- d) [y] = [z]
**Correct: a** — The y matrix is the inverse of the z matrix.

### Case study
**Prompt:** A T network has Z_a = 2 Ω in series at port 1, Z_b = 3 Ω in series at port 2, and Z_c = 4 Ω in shunt. Find the z parameters and the y parameters.
**Solution:**
- **z₁₁** = Z_a + Z_c = **6 Ω** · **z₂₂** = Z_b + Z_c = **7 Ω**
- **z₁₂ = z₂₁ = Z_c = 4 Ω** → reciprocal network
- det[z] = 6·7 − 4·4 = **26**
- **y₁₁** = z₂₂/det = **0.269 S** · **y₂₂** = z₁₁/det = **0.231 S**
- **y₁₂ = y₂₁** = −z₁₂/det = **−0.154 S**

### Exam summary
- Two ports: **V₁, I₁, V₂, I₂**
- **z**: V = [z]I, measurement with **open** port
- **y**: I = [y]V, measurement with port in **short**
- **[y] = [z]⁻¹**
- **Reciprocal**: z₁₂ = z₂₁; **symmetric**: z₁₁ = z₂₂
> Narration: To take to the exam: a two port is described by V one, I one, V two and I two. The z parameters are measured with the opposite port open and the y parameters with the opposite port shorted. The matrix y is the inverse of the z. And the network is reciprocal if z twelve is equal to z twenty-one, and symmetric if z eleven is equal to z twenty-two.

## 11 - Operational amplifiers
*Spec:* `specs/Electrical Circuits 2 - 11 - Operational amplifiers.json` · Source: class slides

### Operational amplifiers
*Golden rules, basic configurations, integrator and derivator*
<sub>Electrical Circuits 2 · Topic 11</sub>
> Narration: In this video we see operational amplifiers: the ideal amplifier, its golden rules with negative feedback, and the basic configurations.

### The ideal operational amplifier
| Features | Ideal | Real |
|---|---|---|
| Voltage gain | Infinite | ≈ 200 000 |
| input impedance | Infinite (no current enters) | ≈ 10^12 Ω (FET) |
| Output impedance | Zero | Low; max. 5–25mA |
| Bandwidth | Infinite | a few MHz |

*Note:* Two inputs: inverting (−) and non-inverting (+); an exit; V+ and V− power
> Narration: The ideal operational has infinite gain, infinite input impedance so no current inputs, zero output impedance, and infinite bandwidth. In reality the gain is around two hundred thousand, the input is about ten to twelve ohms in FET types, and the bandwidth is a few megahertz. It has two inputs, inverting and non-inverting, and one output.

### Feedback and golden rules
- Without feedback: **V_out = A · (V⁺ − V⁻)** → saturates almost always
- **Negative feedback** → stability
- **Rule 1**: inputs **do not absorb current**
- **Rule 2**: the output makes **V⁺ = V⁻** (zero difference)
- **Positive feedback** → goes to power rails
> Narration: Without feedback, the output is the gain times the difference between the inputs, so it almost always saturates. With negative feedback the circuit is stabilized, and two golden rules are met: the inputs do not absorb current, and the output does what is necessary so that the difference between both inputs is zero. Positive feedback, on the other hand, drives the output to the power rails.

### Basic amplifiers
- Investor: `V_out = −(R₂ / R₁) · V_in` — The input − is a virtual land; the profit is negative
- Non-investor: `V_out = (1 + R₂ / R₁) · V_in` — Gain ≥ 1 and positive follower: gain 1
- Investing adder: `V_out = −R_f · (V₁/R₁ + V₂/R₂)` — If R₁ = R₂ = R_f: V_out = −(V₁ + V₂)
> Narration: In the inverter the negative input is a virtual ground and the output is minus R two divided by R one times the input. In the non-inverter the gain is one plus R two between R one, always positive, and if the output is connected to the negative input, a follower with gain one is obtained. The inverting adder adds the currents from each input and gives minus R f times the sum of each voltage over its resistance.

### Differentiator and integrator
- Subtractor (differential): `V_out = (R₂ / R₁) · (V⁺ − V⁻)` — With equal R₁–R₂ dividers on both inputs
- Integrator (low pass): `V_out = −(1 / RC) · ∫ V_in dt` — Capacitor in the feedback
- Differentiator (high pass): `V_out = −RC · dV_in / dt` — Capacitor at the input; amplifies high frequency noise
> Narration: The subtractor gives the gain R two over R one times the difference between the inputs. The integrator, with a capacitor in the feedback, gives minus one over R C times the integral of the input, and behaves like a low pass. The differentiator, with the capacitor at the input, gives less R C times the derivative of the input, and acts as a high pass that amplifies high frequency noise.

### How to analyze a circuit with op-amp
1. **Check for negative feedback**
2. **Apply V⁺ = V⁻ (virtual ground if V⁺ = 0)**
3. **Apply I⁺ = I⁻ = 0 (no current input)**
4. **Write law of nodes in the investing input**
5. **Clear V_out and check saturation (±V_cc)**
> Narration: First, it is verified that there is negative feedback. Then it is applied that the voltage of the two inputs is equal, with virtual ground if the positive one is grounded. Then it is applied that no current enters the inputs, the node law is written at the inverting input, and the output is cleared, checking that it does not saturate the supply voltage.

### Quiz: The gain of the inverting amplifier is:
- a) −R₂ / R₁
- b) 1 + R₂ / R₁
- c) R₂ / R₁
- d) −R₁ / R₂
**Correct: a** — V_out = −(R₂/R₁)·V_in.

### Quiz: The gain of the non-inverting amplifier is:
- a) −R₂ / R₁
- b) R₂ / R₁
- c) 1 + R₂ / R₁
- d) 1 − R₂ / R₁
**Correct: c** — V_out = (1 + R₂/R₁)·V_in.

### Quiz: With negative feedback, the difference V⁺ − V⁻ of the ideal op-amp is:
- a) V_cc
- b) Infinite
- c) 200 000 V
- d) 0 V
**Correct: d** — The output is adjusted until V⁺ = V⁻.

### Case study
**Prompt:** An inverting amplifier with R₁ = 2 kΩ and R₂ = 10 kΩ is supplied with ±12 V. Calculate V_out for V_in = 0.5 V and for V_in = 3 V, and the output of a non-inverting amplifier with the same resistors for V_in = 0.5 V.
**Solution:**
- Investing profit: **−R₂/R₁ = −10k/2k = −5**
- V_in = 0.5 V → **V_out = −2.5 V**
- V_in = 3 V → −15 V calculated, but **saturates at ≈ −12 V**
- Non-inverting: gain **1 + 5 = 6** → **V_out = +3 V**
- The investor invests; the non-investor retains the sign

### Exam summary
- Ideal: **gain ∞**, **Z_in ∞**, **Z_out 0**
- Golden rules: **I = 0** and **V⁺ = V⁻**
- Inverter **−R₂/R₁** · Non-inverter **1 + R₂/R₁**
- Adder, subtractor, **integrator**, **differentiator**
- Check **saturation** in ±V_cc
> Narration: Takeaway to the exam: The ideal operational has infinite gain, infinite input impedance, and zero output impedance. The rules of thumb are zero current at the inputs and V plus equals V minus. The inverter has gain minus R two over R one, and the non-inverter has one plus R two over R one. There are the adder, the subtractor, the integrator and the differentiator, and the saturation in the supply voltage must be checked.

## 12 - Series and Fourier transform, harmonics and THD
*Spec:* `specs/Electrical Circuits 2 - 12 - Series and Fourier transform, harmonics and THD.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Series and Fourier transform, harmonics and THD
*Non-sinusoidal waveforms and their spectrum*
<sub>Electrical Circuits 2 · Topic 12</sub>
> Narration: In this video we see the Fourier series, which decomposes a periodic signal into harmonics, the Fourier transform for non-periodic signals, and the total harmonic distortion, T H D.

### Fourier series
- Trigonometric shape: `f(t) = a₀ + Σ [ aₙ cos(nω₀t) + bₙ sin(nω₀t) ]` — ω₀ = 2π/T · a₀ = average value (DC component)
- Amplitude–phase form: `f(t) = a₀ + Σ cₙ cos(nω₀t + φₙ)` — cₙ = √(aₙ² + bₙ²) · φₙ = −arctan(bₙ/aₙ)
- Coefficients: `aₙ = (2/T)∫ f cos(nω₀t) dt  ·  bₙ = (2/T)∫ f sin(nω₀t) dt` — Integration over a period
> Narration: Every periodic signal is decomposed into a constant, the average value, plus a sum of cosines and sines of multiple frequencies of the fundamental omega zero. It is also written as a sum of cosines with amplitude c n and phase phi n. The coefficients are obtained by integrating the signal by the cosine or sine over a period.

### Symmetries that simplify
| Symmetry | Condition | What does the series contain? |
|---|---|---|
| Pair | f(−t) = f(t) | Just cosines (bₙ = 0) and a₀ |
| Odd | f(−t) = −f(t) | Only sines (aₙ = 0, a₀ = 0) |
| half wave | f(t + T/2) = −f(t) | Odd harmonics only |

*Note:* Detecting symmetry saves calculating coefficients
> Narration: If the signal is even, it only has cosines and the constant. If it is odd, it only has sines and no constant. And if it has half-wave symmetry, it only contains odd harmonics. Detecting symmetry saves calculating many coefficients.

### Example: square wave of amplitude A (odd, half wave)
| Harmonic | Amplitude | With A = 10 V |
|---|---|---|
| 1 (fundamental) | 4A/π | 12.73 V |
| 3 | 4A/(3π) | 4.24 V |
| 5 | 4A/(5π) | 2.55 V |
| 7 | 4A/(7π) | 1.82 V |

*Note:* Odd harmonics only: amplitude goes down as 1/n
> Narration: A square wave of amplitude A is odd and half-wave, so it only has sines of odd harmonics. The amplitude of each one is four A between n pi. With A of ten volts, the fundamental is twelve point seventy-three, the third four point twenty-four, the fifth two point fifty-five, and the seventh one point eighty-two volts. The amplitude goes down as one in n.

### RMS value, THD and response of a circuit
- RMS value: `V_rms = √( a₀² + Σ cₙ²/2 )` — With cₙ as peak amplitudes
- Total harmonic distortion: `THD = √( V₂² + V₃² + … ) / V₁` — V₁ = fundamental · Pure sine: THD = 0 %
- Response of a circuit: `Superposition: each harmonic is solved with Z(jnω₀)` — Output = sum of responses over time
> Narration: The R M S value is the root of the constant squared plus the sum of the c n squared between two. The total harmonic distortion is the root of the sum of the squares of the higher harmonics, between the fundamental; a pure sinusoid has zero percent. And to find the response of a circuit, superposition is used: each harmonic is resolved with the impedance at n omega zero, and the responses are added over time.

### Series vs transformed
**Fourier series**
- For **periodic** signals
- **Discrete** spectrum: lines in nω₀
- Coefficients aₙ, bₙ or cₙ
- Sum of harmonics
**Fourier transformation**
- For **non-periodic** signals
- Espectro **continuo**
- **F(ω) = ∫ f(t)·e^(−jωt) dt**
- It is obtained as a limit with T → ∞
> Narration: The Fourier series is used for periodic signals, it has a discrete spectrum, with lines in multiples of omega zero, and it is a sum of harmonics. The Fourier transform is used for non-periodic signals, has a continuous spectrum, and is the integral of f of t times e to the minus j omega t. It is obtained as the limit when the period tends to infinity.

### Quiz: An even function contains in its Fourier series:
- a) just breasts
- b) Just things and the constant
- c) Odd harmonics only
- d) single phase
**Correct: b** — For f(−t) = f(t), bₙ = 0: a₀ and the cosines remain.

### Quiz: A signal with half-wave symmetry contains:
- a) Even harmonics
- b) all harmonics
- c) None
- d) Odd harmonics only
**Correct: d** — Half-wave symmetry eliminates even harmonics.

### Quiz: The THD of a pure sinusoidal signal is:
- a) 0 %
- b) 100 %
- c) 50 %
- d) Infinite
**Correct: a** — It has no higher harmonics, so THD = 0%.

### Case study
**Prompt:** A square wave of 10 V amplitude approaches with its first four harmonics (1, 3, 5 and 7). Calculate your THD with those terms.
**Solution:**
- V₁ = 4·10/π ≈ **12.73 V**
- V₃ ≈ **4.24 V** · V₅ ≈ **2.55 V** · V₇ ≈ **1.82 V**
- Sum of squares: 4.24² + 2.55² + 1.82² ≈ 18.0 + 6.5 + 3.3 = **27.8**
- √27.8 ≈ **5.27 V**
- **THD ≈ 5.27 / 12.73 ≈ 41 %** (with infinite harmonics: ≈ 48 %)

### Exam summary
- **Fourier series**: a₀ + Σ(aₙ cos + bₙ sin) for periodic signals
- **Even** → cosines · **odd** → sines · **half wave** → odd
- **V_rms = √(a₀² + Σcₙ²/2)**
- **THD = √(ΣVₙ²)/V₁** (n ≥ 2)
- **Transformed**: for non-periodic signals, continuous spectrum
> Narration: To take to the exam: the Fourier series decomposes a periodic signal into constant, cosines and sines. Even means cosines, odd sines, and half wave only odd harmonics. The R M S value is the root of a zero squared plus the sum of c n squared over two. The T H D is the root of the sum of the harmonics greater than the square of the fundamental. And the Fourier transform is used for non-periodic signals, with a continuous spectrum.

