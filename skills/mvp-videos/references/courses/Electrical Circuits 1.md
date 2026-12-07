# Electrical Circuits 1

Videos: 8. Name in the specs: Electrical Circuits 1.

## 01 - Systematic circuit analysis- meshes, knots and triangle-star transformation
*Spec:* `specs/Electrical Circuits 1 - 01 - Systematic circuit analysis- meshes, knots and triangle-star transformation.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Systematic analysis: meshes, knots and triangle-star transformation
*Kirchhoff's laws, mesh method, knot method and Δ–Y*
<sub>Electrical Circuits 1 · Topic 1</sub>
> Narration: In this video we review Kirchhoff's laws, the mesh method, the knot method and the star triangle transformation.

### Fundamental laws
**Ohm and Kirchhoff's Law**
- **Ohm**: V = I · R
- **KCL** (currents): the sum of currents in a node is **zero**
- **KVL** (voltages): the sum of voltages in a mesh is **zero**
- Power: P = V I = I² R = V² / R
**Series and parallel**
- **Series**: the same current · R total = R₁ + R₂ + …
- **Parallel**: the same voltage · 1/R total = 1/R₁ + 1/R₂ + …
- **Voltage divider**: V₁ = V · R₁ / (R₁ + R₂)
- **Current divider**: I₁ = I · R₂ / (R₁ + R₂)
> Narration: Ohm's law says that voltage is current times resistance. Kirchhoff's current law says that the sum of currents in a node is zero, and his voltage law says that the sum of voltages in a mesh is zero. Power is voltage times current, or current squared times resistance. In series, the current is the same and the resistances add up. In parallel, the voltage is the same and the inverses are added. The voltage divider distributes the voltage in proportion to the resistance, and the current divider, in inverse proportion.

### mesh method
1. **Identify **meshes** and assign a mesh current (clockwise)**
2. **Write **KVL** on each mesh**
3. **Shared resistances subtract current from neighboring mesh**
4. **Solve the **system of equations****
5. **Obtain voltages, branch currents and **powers****
> Narration: In the mesh method: first, identify the meshes and assign a clockwise mesh current. Second, write the voltage law on each mesh. Third, remember that shared resistances subtract the current from the neighboring mesh. Fourth, solve the system of equations. And fifth, obtain voltages, branch currents and powers.

### Example of meshes
- Data: `Fuente 12 V · R₁ = 2 Ω · R₂ = 4 Ω (compartida) · R₃ = 6 Ω` — two meshes; the second without source
- Equations: `6·I₁ − 4·I₂ = 12 · −4·I₁ + 10·I₂ = 0` — (R₁ + R₂) and (R₂ + R₃) on the diagonal
- Solution: `I₁ = 2.73 A · I₂ = 1.09 A` — Source power: 12 × 2.73 = 32.7 W
> Narration: With a twelve volt supply, R one of two ohms, R two shared of four, and R three of six. The equations: six I one minus four I two equals twelve, and minus four I one plus ten I two equals zero. Solving, I one is two point seventy-three amperes and I two, one point zero nine. The source delivers thirty-two point seven watts, equal to the sum of the powers of the three resistors.

### Knot method and triangle-star transformation
**Knotting method**
- Choose a **reference** knot (ground)
- Write **KCL** on each remaining knot
- Currents = (V knot − V neighbor) / R
- Solve for **knot voltages**
- It is convenient when there are **more meshes than knots**
**Triangle-star (Δ–Y)**
- Δ → Y: **R_Y = product of the two adjacent / sum of the three**
- Y → Δ: **R_Δ = (sum of products of two) / opposite resistance**
- If all three are equal: **R_Y = R_Δ / 3**
- Ex.: Δ of 10, 20 and 30 Ω → Y of **5, 3.33 and 10 Ω**
> Narration: In the node method, a reference node, or ground, is chosen, the current law is written in each remaining node, with currents equal to the voltage difference between the resistance, and it is solved for the node voltages. It is convenient when there are more meshes than knots. In the star triangle transformation, each star resistance is the product of the two adjacent delta, divided by the sum of the three. If the three are equal, the resistance of the star is one third of that of the delta. For example, a delta of ten, twenty and thirty ohms gives a star of five, three point thirty-three and ten ohms.

### Quiz: Kirchhoff's voltage law (KVL) states that, in a mesh, the sum of voltages is:
- a) Same as current
- b) Equal to power
- c) Zero
- d) Infinite
**Correct: c** — It is energy conservation in a closed loop.

### Quiz: A delta with three 30 Ω resistors is equivalent to a star with:
- a) 10Ω each
- b) 90Ω each
- c) 15Ω each
- d) 30Ω each
**Correct: a** — R_Y = R_Δ / 3 = 10 Ω.

### Quiz: The knot method mainly applies the law of:
- a) Kirchhoff voltages
- b) Kirchhoff currents
- c) Faraday
- d) lenz
**Correct: b** — KCL is written on each node.

### Case study
**Prompt:** Two mesh circuit: 12 V source, R₁ = 2 Ω, R₂ = 4 Ω shared and R₃ = 6 Ω. (a) Write the mesh equations. (b) Find I₁ and I₂. (c) What voltage drops across R₂? (d) Check the power balance.
**Solution:**
- Mesh 1: **6·I₁ − 4·I₂ = 12** · Mesh 2: **−4·I₁ + 10·I₂ = 0**
- From the second: I₂ = 0.4·I₁ → 4.4·I₁ = 12 → **I₁ = 2.73 A**, **I₂ = 1.09 A**
- V at R₂ = 4 × (I₁ − I₂) = 4 × 1.64 = **6.55 V**
- Powers: R₁ = **14.88 W**, R₂ = **10.71 W**, R₃ = **7.14 W** → total **32.73 W**
- The source delivers 12 × 2.73 = **32.73 W**: the balance **squares**

### Exam summary
- **KCL**: currents in a node = 0 · **KVL**: voltages in a mesh = 0
- **Meshes**: KVL per mesh; shared remain
- **Knots**: KCL per knot with reference
- **Δ → Y**: product of adjacents / sum
- Equal value: **R_Y = R_Δ / 3**
> Narration: To take to the exam: the law of currents says that in a node the sum is zero, and the law of voltages, that in a mesh the sum is zero. Meshes apply voltages per mesh, and the shared resistances subtract. Knots apply currents per knot with a reference knot. From delta to star, product of adjacent between the sum. And if they are equal, the star is the delta between three.

## 02 - First-order RL and RC circuits- time constant and step function
*Spec:* `specs/Electrical Circuits 1 - 02 - First-order RL and RC circuits- time constant and step function.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### First order RL and RC circuits
*Time constant, natural response and step response*
<sub>Electrical Circuits 1 · Topic 2</sub>
> Narration: In this video we see the first order circuits R L and R C: the time constant, the natural response, the unit step response and the most forced natural response.

### Elements that store energy
**Capacitor (C)**
- Stores energy in an **electric field**
- i = C · dv/dt
- The **voltage cannot change abruptly**
- In stable CD it behaves like an **open circuit**
**Inductor (L)**
- Stores energy in a **magnetic field**
- v = L · di/dt
- The **current cannot change abruptly**
- In stable CD it behaves like a **short circuit**
> Narration: The capacitor stores energy in an electric field. Its current is C times the derivative of the voltage, the voltage cannot change abruptly, and in stable direct current it behaves like an open circuit. The inductor stores energy in a magnetic field. Its voltage is L times the derivative of the current, the current cannot change abruptly, and in stable direct current it behaves like a short circuit.

### Time constant and natural response
- time constant: `τ = R · C (circuito RC) · τ = L / R (circuito RL)` — in seconds
- Natural response (non-source): `x(t) = x(0) · e^(−t / τ)` — decays to 36.8% at t = τ
- Rule of thumb: `at 5τ the circuit reaches steady state` — 99.3% change completed
> Narration: The time constant is R times C in an R C circuit, and L times R in an R L circuit. The natural response, without a source, is the initial value times e at minus t over tau: it decays to thirty-six point eight percent at t equals tau. As a rule of thumb, at five tau the circuit reaches steady state, with ninety-nine point three percent of the change completed.

### Unit step response
- General form: `x(t) = x_final + (x_inicial − x_final) · e^(−t / τ)` — natural response + forced response
- Loading an RC from 0: `v(t) = V · (1 − e^(−t / τ))` — tends to V
- Current of an RL from 0: `i(t) = (V / R) · (1 − e^(−t / τ))` — tends to V/R
> Narration: The general form of the step response is the final value plus the difference between the initial and the final, for e to the minus t between tau. It is the sum of the natural and forced response. In charging an R C from zero, the voltage is V times one minus e to the minus t across tau, and tends to V. In an R L, the current is V times R times one minus e to the minus t across tau, and tends to V across R.

### Key Values of the Exponential
| time | Load (% of final) | Download (% of initial) |
|---|---|---|
| **1 τ** | 63.2 % | 36.8 % |
| **2 τ** | 86.5 % | 13.5 % |
| **3 τ** | 95.0 % | 5.0 % |
| **5 τ** | 99.3 % | 0.7 % |

*Note:* Example: RC with τ = 1 s and 12 V → at 1 τ: 7.59 V · at 5 τ: 11.92 V
> Narration: Key values of the exponential. In a tau, the charge reaches sixty-three point two percent and the discharge drops to thirty-six point eight. In two tau, eighty-six point five and thirteen point five. In three tau, ninety-five and five. And in five tau, ninety-nine point three and zero point seven. For example, an R C with tau of one second and twelve volts reaches seven point fifty-nine volts in one tau, and eleven point ninety-two in five tau.

### Quiz: The time constant of an RL circuit is:
- a) R · L
- b) R / L
- c) L / R
- d) L · C
**Correct: c** — τ = L/R; in an RC it is τ = R · C.

### Quiz: After a time equal to τ, a charging capacitor reaches approximately:
- a) 63% of final voltage
- b) 37% of final voltage
- c) 100% of final voltage
- d) 10% of final voltage
**Correct: a** — 1 − e⁻¹ = 0.632.

### Quiz: In an inductor, it cannot change abruptly:
- a) The voltage
- b) The resistance
- c) The capacitance
- d) The current
**Correct: d** — A sudden change in current would imply infinite voltage.

### Case study
**Prompt:** RC with R = 10 kΩ, C = 100 µF and 12 V source (capacitor initially discharged). (a) Calculate τ. (b) What is v(t) at 1 s and 5 s? (c) In an RL with L = 0.5 H and R = 100 Ω, calculate τ and the final current with 12 V. (d) What is i(t) at t = τ?
**Solution:**
- τ = R·C = 10,000 × 100×10⁻⁶ = **1 s**
- v(1 s) = 12 · (1 − e⁻¹) = **7.59 V** · v(5 s) = 12 · (1 − e⁻⁵) = **11.92 V**
- RL: τ = L / R = 0.5 / 100 = **5 ms** · i(∞) = 12 / 100 = **0.12 A**
- i(τ) = 0.12 · (1 − e⁻¹) = **75.9 mA**
- At 5τ (25 ms) the current already reaches **99.3%** of 0.12 A

### Exam summary
- **τ = RC** · **τ = L / R**
- Natural: **x(0) · e^(−t/τ)**
- Step: **x_f + (x_0 − x_f) · e^(−t/τ)**
- **1 τ**: 63.2 % · **5 τ**: estado estable
- **C**: continuous voltage **L**: direct current
> Narration: To take to the exam: tau is R times C, or L times R. The natural answer is the initial value times e to the minus t times tau. That of the step is the final value plus the difference by e to the minus t between tau. In one tau you reach sixty-three point two percent, and at five tau, you reach the stable state. The capacitor keeps the voltage continuous and the inductor keeps the current.

## 03 - Second-order RLC circuits- overdamped, underdamped and critical response
*Spec:* `specs/Electrical Circuits 1 - 03 - Second-order RLC circuits- overdamped, underdamped and critical response.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### RLC Second Order Circuits
*Overdamped, critically damped and underdamped*
<sub>Electrical Circuits 1 · Topic 3</sub>
> Narration: In this video we see the second-order R L C circuits: the characteristic equation, the damping coefficient, the natural frequency and the three types of response, with their analogy with damped motion.

### Serial RLC Parameters
- Damping coefficient: `α = R / (2L)` — in nepers per second
- Undamped natural frequency: `ω₀ = 1 / √(L·C)` — in radians per second
- Characteristic equation: `s² + 2α·s + ω₀² = 0` — roots: s = −α ± √(α² − ω₀²)
> Narration: In an R L C series, the damping coefficient alpha is R over two L. The undamped natural frequency omega zero is one over the root of L times C. The characteristic equation is s squared plus two alpha s plus omega zero squared, equal to zero, and its roots are minus alpha plus or minus the root of alpha squared minus omega zero squared.

### Types of natural responses
| case | Condition | roots | Response form |
|---|---|---|---|
| **Sobreamortiguado** | α > ω₀ | different reals | Sum of two decreasing exponentials |
| **Critical** | α = ω₀ | royal double | (A + B·t)·e^(−α·t) |
| **Subamortiguado** | α < ω₀ | Conjugated complexes | e^(−α·t)·(A·cos ω_d·t + B·sin ω_d·t) |

*Note:* ω_d = √(ω₀² − α²) is the damped oscillation frequency
> Narration: The types of natural responses. Overdamped: alpha greater than omega zero; different real roots; sum of two decreasing exponentials. Critical: alpha equals omega zero; a double royal root; The answer is A plus B t, for e to the minus alpha t. And underdamped: alpha less than omega zero; complex conjugate roots; the answer ranges with e to the minus alpha t times cosine and sine of omega d t, where omega d is the root of omega zero squared minus alpha squared.

### Mechanical analogy and parallel circuit
**Analogy with damped movement**
- **Mass** ↔ inductance **L**
- **Shock absorber** ↔ resistance **R**
- **Spring** ↔ inverse of capacitance (**1/C**)
- Underdamped = **swing off**; overdamped = **slow return without oscillation**
**Parallel RLC (comparison)**
- α = **1 / (2·R·C)**
- ω₀ = **1 / √(L·C)** (same as series)
- Same **three conditions** (α vs ω₀)
- **Critical damping** gives **faster return without oscillation**
> Narration: The analogy with damped movement: the mass corresponds to the inductance, the damper to the resistance, and the spring to the inverse of the capacitance. Underdamped is an oscillation that is turned off; overdamped, a slow return without oscillation. In a parallel R L C, alpha is one between two R Cs, and omega zero is the same as in series. All three conditions are the same, alpha versus omega zero. Critical damping gives the fastest return without oscillation.

### Numerical example with L and C
- natural frequency: `ω₀ = 1 / √(0.1 × 10×10⁻⁶) = 1000 rad/s` — Critical R = 2·√(L/C) = 200 Ω
- R = 40 Ω → subamortiguado: `α = 200 < 1000 · ω_d = √(1000² − 200²) = 979.8 rad/s` — oscillates at ≈ 156 Hz and turns off
- R = 400 Ω → sobreamortiguado: `α = 2000 > 1000 · s = −2000 ± 1732 = −268 y −3732 s⁻¹` — no oscillation; two time constants
> Narration: With L of zero point one henry and C of ten microfarads, zero omega is one thousand radians per second, and the critical resistance is two times the root of L divided by C: two hundred ohms. With R of forty ohms, alpha is two hundred, less than a thousand: underdamped, with omega d of nine hundred and seventy-nine point eight radians per second, about one hundred and fifty-six hertz. With R of four hundred ohms, alpha is two thousand, greater than one thousand: overdamped, with roots minus two thousand plus or minus one thousand seven hundred thirty-two, that is, minus two hundred sixty-eight and minus three thousand seven hundred thirty-two.

### Quiz: If α > ω₀, the RLC circuit is:
- a) Underdamped
- b) Critically damped
- c) Overdamped
- d) Lossless Oscillating
**Correct: c** — The roots are real and distinct: without oscillation.

### Quiz: The natural frequency of an RLC is:
- a) R / (2L)
- b) 1 / √(L·C)
- c) L / R
- d) R · C
**Correct: b** — ω₀ = 1 / √(LC).

### Quiz: The response that oscillates with decreasing amplitude is:
- a) Overdamped
- b) Underdamped
- c) Criticism
- d) Forced
**Correct: b** — Complex conjugated roots.

### Case study
**Prompt:** RLC series with L = 0.1 H and C = 10 µF. (a) Calculate ω₀ and the critical resistance. (b) With R = 40 Ω, what type of response is there and what is ω_d? (c) With R = 400 Ω, what type of response and what are the roots? (d) What R achieves the fastest return without oscillation?
**Solution:**
- ω₀ = 1 / √(0.1 × 10⁻⁵) = **1000 rad/s** · Critical R = 2·√(0.1 / 10⁻⁵) = **200 Ω**
- R = 40 Ω → α = 200 < 1000: **underdamped**, ω_d = **979.8 rad/s**
- R = 400 Ω → α = 2000 > 1000: **overdamped**, roots **−268 and −3732 s⁻¹**
- Fastest return without oscillation: **R = 200 Ω** (critical damping, α = ω₀)

### Exam summary
- **α = R / 2L** · **ω₀ = 1 / √LC**
- **α > ω₀** overdamped · **α = ω₀** critical · **α < ω₀** underdamped
- **ω_d = √(ω₀² − α²)**
- **Critical R = 2·√(L/C)** (series)
- Analogy: mass ↔ L · shock absorb ↔ R · spring ↔ 1/C
> Narration: To take to the exam: alpha is R between two L and omega zero is one between the root of L C. Alpha greater than omega zero is overdamped, equal is critical and less is underdamped. Omega d is the root of omega zero squared minus alpha squared. The critical resistance is two times the root of L over C. And in the mechanical analogy, the mass is L, the damper is R, and the spring is one over C.

## 04 - Alternating current- phasors, impedance and admittance
*Spec:* `specs/Electrical Circuits 1 - 04 - Alternating current- phasors, impedance and admittance.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Alternating current: phasors, impedance and admittance
*From the sinusoidal signal to the phasor and the complex Ohm's law*
<sub>Electrical Circuits 1 · Topic 4</sub>
> Narration: In this video we look at sinusoidal excitation, phasor transformation, phasor relationships of R, L and C, and the concepts of complex impedance and admittance.

### Sine and phasor signal
- Sign in time: `v(t) = V_m · cos(ω·t + φ)` — ω = 2π·f in rad/s · φ = phase
- Phasor (maximum value): `V = V_m ∠ φ` — a complex number that summarizes amplitude and phase
- Example: `v(t) = 10·cos(1000·t + 30°) → V = 10 ∠ 30° V` — ω = 1000 rad/s → f = 159 Hz
> Narration: A sinusoidal signal is V maximum times cosine of omega t plus phase, with omega equal to two pi f. Its phasor is a complex number that summarizes amplitude and phase: V maximum with angle fi. For example, ten cosine of one thousand t plus thirty degrees corresponds to the ten phasor with an angle of thirty degrees, with omega of one thousand radians per second, that is, one hundred and fifty-nine hertz.

### Phasor relations of R, L and C
| elements | Phasor relationship | Phase between V and I |
|---|---|---|
| **Resistor R** | V = R · I | V and I **in phase** |
| **Inductor L** | V = jωL · I | V **leads** I 90° |
| **Condensador C** | V = I / (jωC) | V **lags** I 90° |

*Note:* Mnemonic rule: «ELI the ICE man» → in L the voltage (E) leads the current (I); At C the current leads the voltage
> Narration: Phasor relationships. In the resistor, V equal to R times I, in phase. In the inductor, V equals j omega L times I: the voltage leads the current by ninety degrees. In the capacitor, V equal to I between j omega C: the voltage lags the current ninety degrees. Mnemonic rule: ELI the ICE man. At L, voltage leads current; at C, the current leads the voltage.

### Impedance and admittance
| concept | Definition | Components |
|---|---|---|
| **Impedancia Z** | Z = V/I (ohms) | Z = R + jX · X = reactance |
| **Reactancias** | X_L = ω·L · X_C = 1 / (ω·C) | X = X_L − X_C |
| **Admitancia Y** | Y = 1 / Z (siemens) | Y = G + jB · G = conductance · B = susceptance |

*Note:* Ohm's phasor law: V = Z · I · Z in series add up · And in parallel they add
> Narration: Impedance and admittance. The impedance Z is V divided by I, in ohms; is R plus j X, where X is the reactance. The reactances are X L equal to omega L, and X C equal to one over omega C; the net reactance is X L minus X C. The admittance Y is one over Z, in Siemens; is G plus j B, with conductance and susceptance. Ohm's phasor law is V equals Z times I. The series impedances add, and the parallel admittances add.

### Example: serial RLC at 1000 rad/s
- Reactances: `X_L = 1000 × 0.06 = 60 Ω · X_C = 1 / (1000 × 25×10⁻⁶) = 40 Ω` — R = 30 Ω · net = 60 − 40 = +20 Ω (inductive)
- Impedance: `Z = 30 + j20 = 36.06 ∠ 33.69° Ω` — the current lags 33.69°
- Current with V = 120 ∠ 0° V: `I = 120 / Z = 3.33 ∠ −33.69° A` — Y = 1/Z = 0.0231 − j0.0154 S
> Narration: With omega of one thousand radians per second, R of thirty ohms, L of sixty millihenries and C of twenty-five microfarads. The inductive reactance is sixty ohms and the capacitive reactance is forty, so the net reactance is twenty ohms, inductive. The impedance is thirty plus j twenty, that is, thirty-six point zero six with an angle of thirty-three point sixty-nine degrees. With a source of one hundred and twenty volts, the current is three point thirty-three amperes with an angle of minus thirty-three point sixty-nine degrees. And the admittance is zero point zero two three one minus j zero point zero one five four siemens.

### Quiz: In an ideal inductor, the voltage with respect to current:
- a) It is in phase
- b) 90° lags
- c) Slows down 180°
- d) Moves forward 90°
**Correct: d** — V = jωL·I: the voltage advances 90°.

### Quiz: The impedance of a capacitor is:
- a) jωC
- b) 1 / (jωC)
- c) R + jωL
- d) ωC
**Correct: b** — Z_C = 1 / (jωC) = −j / (ωC).

### Quiz: The admittance Y is defined as:
- a) V · I
- b) R + jX
- c) 1 / Z
- d) Z²
**Correct: c** — It is measured in Siemens (S).

### Case study
**Prompt:** Series circuit at ω = 1000 rad/s with R = 30 Ω, L = 60 mH and C = 25 µF, supplied by V = 120 ∠ 0° V. (a) Calculate X_L and X_C. (b) Find the impedance in rectangular and polar form. (c) Calculate the current. (d) Is the circuit inductive or capacitive and what phase is the current in?
**Solution:**
- X_L = ω·L = 1000 × 0.06 = **60 Ω** · X_C = 1/(ω·C) = **40 Ω**
- Z = 30 + j(60 − 40) = **30 + j20 Ω** = **36.06 ∠ 33.69° Ω**
- I = V / Z = 120 / 36.06 ∠ −33.69° = **3.33 ∠ −33.69° A**
- **Positive** net reactance → **inductive** circuit: the current **lags** 33.69° with respect to the voltage
- Voltages: V_R = **99.8 V**, V_L = **199.7 V**, V_C = **133.1 V** (V_L and V_C can exceed the source)

### Exam summary
- **Phasor**: amplitude and phase of a sinusoidal signal
- **R** in phase · **L** V advances 90° · **C** V retards 90°
- **Z = R + jX** · **X = X_L − X_C**
- **Y = 1/Z = G + jB**
- **V = Z · I** (Ohm's phasor law)
> Narration: Takeaway for the exam: The phasor summarizes the amplitude and phase of a sinusoidal signal. At R, voltage and current are in phase; at L, the voltage advances ninety degrees; in C, it goes back ninety degrees. The impedance is R plus j X, with

## 05 - Power in sinusoidal regime- active, reactive and apparent
*Spec:* `specs/Electrical Circuits 1 - 05 - Power in sinusoidal regime- active, reactive and apparent.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Power in sinusoidal regime
*Active, reactive, apparent power and power factor*
<sub>Electrical Circuits 1 · Topic 5</sub>
> Narration: In this video we see the power in sinusoidal steady state: active, reactive and apparent power, the power triangle, the power factor and its correction.

### The three types of power
| power | Formula | unit | Meaning |
|---|---|---|---|
| **Activa P** | V·I·cos φ = I²·R | W | Power that does useful work |
| **Reactiva Q** | V·I·sin φ = I²·X | var | It is exchanged with L and C, without net work |
| **Aparente S** | V·I = √(P² + Q²) | VA | Total power delivered by the source |

*Note:* With rms values · φ = impedance angle · Complex power: S = V · I* = P + jQ
> Narration: The three types of power, with effective values. The active power P is V times I times the cosine of fi, or I squared times R; It is measured in watts and is what does useful work. The reactant Q is V times I times sine of fi, or I squared times X; It is measured in vars, exchanges with inductors and capacitors and produces no net work. And the apparent S is V times I, the root of P squared plus Q squared, in voltampere; is the total power delivered by the source. The complex power is V times the conjugate of I, equal to P plus j Q.

### power factor
**Definition**
- **fp = cos φ = P / S**
- Goes from **0 to 1**
- **Lagging** if the load is **inductive** (I lags V)
- **Advanced** if the load is **capacitive**
**Why it matters and its correction**
- A **low fp** requires more **current** for the same P
- Increases **losses** and conductor size
- It is corrected with a **parallel capacitor** that provides negative Q
- **Q_C = Q_load** to bring the fp to **1**
> Narration: The power factor is the cosine of fi, equal to P divided by S. It goes from zero to one. It is lagging if the load is inductive, because the current lags the voltage, and it is leading if the load is capacitive. A low power factor requires more current for the same active power, which increases losses and conductor size. It is corrected with a parallel capacitor that provides negative reactive power. To bring the power factor to one, the reactive value of the capacitor must equal that of the load.

### Example: V = 120 V rms, Z = 30 + j20 Ω
- Current: `I = 120 / (30 + j20) = 3.33 ∠ −33.69° A` — |Z| = 36.06 Ω
- Powers: `P = I²·R = 332.3 W · Q = I²·X = 221.5 var · S = 399.4 VA` — S = V·I = 120 × 3.328 = 399.4 VA
- power factor: `fp = P / S = cos 33.69° = 0.832 (atrasado)` — correction at fp = 1: C = Q / (ω·V²) = 15.4 µF at 1000 rad/s
> Narration: With one hundred and twenty effective volts and Z of thirty plus j twenty ohms, the current is three point thirty-three amperes with an angle of minus thirty-three point sixty-nine. Active power is current squared times R: three hundred thirty-two point three watts; the reactive, two hundred twenty-one point five vares; and the apparent, three hundred ninety-nine point four voltampere. The power factor is P divided by S: zero point eight hundred thirty-two, lagging. And to correct one you need a capacitor of Q between omega V square: fifteen point four microfarads to one thousand radians per second.

### Quiz: The power that does useful work is:
- a) Reactive
- b) Activate
- c) Apparent
- d) Complex
**Correct: b** — It is measured in watts (W).

### Quiz: If P = 800 W and S = 1000 VA, the power factor is:
- a) 0.6
- b) 1.25
- c) 0.8
- d) 0.2
**Correct: c** — fp = P/S = 0.8; furthermore Q = 600 var.

### Quiz: A capacitor in parallel with an inductive load serves to:
- a) Increase reactive power
- b) Decrease the source voltage
- c) Convert AC to CD
- d) Improve (correct) power factor
**Correct: d** — It provides capacitive Q that compensates for the inductive one.

### Case study
**Prompt:** A load with Z = 30 + j20 Ω is supplied with 120 V rms. (a) Calculate P, Q, and S. (b) What is the power factor and is it lagging or leading? (c) What reactive power must a capacitor provide to bring the fp to 1? (d) If P = 800 W and S = 1000 VA at another load, what is Q?
**Solution:**
- I = 120 / 36.06 = **3.328 A** · P = I²·R = 11.08 × 30 = **332.3 W**
- Q = I²·X = 11.08 × 20 = **221.5 var** · S = V·I = **399.4 VA**
- fp = P/S = **0.832 lagging** (inductive load)
- Capacitor: must provide **Q_C = 221.5 var** → fp = 1; with ω = 1000 rad/s, **C = 15.4 µF**
- Other charge: Q = √(S² − P²) = √(1000² − 800²) = **600 var** (fp = 0.8)

### Exam summary
- **P** (W) useful work · **Q** (var) exchange · **S** (VA) total
- **S² = P² + Q²** · **S = V · I\***
- **fp = cos φ = P / S**
- Inductive → **lagging** · capacitive → **leading**
- Correction: **parallel capacitor**, **Q_C = Q_charge**
> Narration: To take to the exam: P, in watts, is the useful work; Q, in vars, is the exchange; and S, in voltampere, is the total. S squared is P squared plus Q squared. The power factor is the cosine of fi, equal to P divided by S. Inductive is lagging and capacitive is leading. And the correction is made with a parallel capacitor that provides the Q of the load.

## 06 - Frequency response and RLC resonance- quality factor
*Spec:* `specs/Electrical Circuits 1 - 06 - Frequency response and RLC resonance- quality factor.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Frequency response and RLC resonance
*Resonance frequency, quality factor and bandwidth*
<sub>Electrical Circuits 1 · Topic 6</sub>
> Narration: In this video we see the frequency response of an R L C resonant circuit: the resonance frequency, the quality factor, the bandwidth and what happens to the current and voltages at resonance.

### serial resonance
**What happens in resonance**
- **X_L = X_C**: reactances cancel
- The impedance is **minimum**: Z = R
- The **current is maximum**: I = V / R
- The **voltage and current** are in **phase** (fp = 1)
**Resonance frequency**
- **ω₀ = 1 / √(L·C)**
- **f₀ = ω₀ / 2π**
- It depends only on **L and C**, not on R
- Below f₀ the circuit is **capacitive**; above, **inductive**
> Narration: In series resonance, the inductive and capacitive reactances are equal and cancel each other. The impedance is minimum, equal to R; the current is maximum, V between R; and voltage and current remain in phase, with power factor one. The resonant frequency is omega zero equal to one over the root of L times C, and f zero is omega zero over two pi. It depends only on L and C, not on R. Below f zero the circuit is capacitive, and above it, inductive.

### Quality factor and bandwidth
- Quality factor (series): `Q = ω₀·L / R = 1 / (ω₀·R·C)` — how selective is the circuit
- Bandwidth: `BW = ω₂ − ω₁ = ω₀ / Q = R / L` — between the half power points
- Half power points: `ω₁,₂ ≈ ω₀ ∓ BW / 2 · current = 70.7 % of maximum` — a −3 dB
> Narration: The quality factor of a series circuit is omega zero L over R, or one over omega zero R C; indicates how selective the circuit is. The bandwidth is omega two minus omega one, equal to omega zero over Q, or R over L, measured between the half-power points. At those points the current is seventy point seven percent of the maximum, minus three decibels. A high Q means a narrow bandwidth.

### Ideal circuit vs real circuit
| Aspect | Ideal | Real |
|---|---|---|
| **Resistencia** | R = 0 → Q infinite | R small but not zero (coil, cables) |
| **Current at resonance** | Infinite (theoretical) | Limited: I = V/R |
| **Voltages in L and C** | Infinities (theoretical) | V_L = V_C = Q · V (surge) |
| **Response** | Infinitely sharp peak | Curve with finite bandwidth |

*Note:* The quality factor Q also indicates how many times the source voltage appears at L and at C
> Narration: Ideal vs. real circuit. In the ideal, R is zero and Q infinite; In real, there is a small resistance of the coil and wires. At resonance, the theoretical current is infinite in the ideal, and in the real it is limited to V between R. The voltages at L and C are infinite in the ideal; in the real they are equal to Q times V, a arises. And the response goes from an infinitely sharp peak to a curve with finite bandwidth. The quality factor indicates how many times the source voltage appears at L and at C.

### Example: R = 20 Ω, L = 0.1 H, C = 10 microfarads
- Resonance: `ω₀ = 1 / √(0.1 × 10×10⁻⁶) = 1000 rad/s` — f₀ = 1000 / 2π = 159.2 Hz
- Q and bandwidth: `Q = ω₀·L / R = 100 / 20 = 5 · BW = R / L = 200 rad/s` — ≈ 31.8 Hz · ω₁ ≈ 905 and ω₂ ≈ 1105 rad/s
- With V = 10 V at resonance: `I = V / R = 0.5 A · V_L = V_C = 100 × 0.5 = 50 V` — =Q V: 5 times overvoltage
> Narration: With R of twenty ohms, L of zero point one henry and C of ten microfarads: omega zero is one thousand radians per second, and f zero is one hundred fifty-nine point two hertz. Q is one hundred times twenty: five, and the bandwidth is R times L: two hundred radians per second, about thirty-one point eight hertz, with half-power frequencies of nine hundred five and one thousand one hundred five. With ten volts at resonance, the current is zero point five amperes, and the voltages across L and C are fifty volts each: Q times V, a five-fold surge.

### Quiz: In a series RLC circuit at resonance:
- a) The impedance is maximum
- b) The current is minimal
- c) The reactances cancel (X_L = X_C)
- d) Voltage advances 90°
**Correct: c** — The impedance is minimum (Z = R) and the current is maximum.

### Quiz: The bandwidth of a serial RLC is:
- a) ω₀ · Q
- b) R / L
- c) L / R
- d) 1 / (R·C)
**Correct: b** — BW = ω₀ / Q = R / L.

### Quiz: If the quality factor Q increases, the bandwidth:
- a) Decreases (more selective)
- b) Increase
- c) Doesn't change
- d) It becomes infinite
**Correct: a** — BW = ω₀ / Q.

### Case study
**Prompt:** Series RLC with R = 20 Ω, L = 0.1 H and C = 10 µF, supplied with 10 V. (a) Calculate ω₀ and f₀. (b) Calculate Q and the bandwidth. (c) How much is the current at resonance? (d) What is the voltage across the inductor at resonance and what does it mean?
**Solution:**
- ω₀ = 1 / √(L·C) = **1000 rad/s** · f₀ = 1000 / 2π = **159.2 Hz**
- Q = ω₀·L / R = 100 / 20 = **5** · BW = R / L = **200 rad/s** (≈ 31.8 Hz)
- At resonance Z = R → I = 10 / 20 = **0.5 A**, in phase with V
- V_L = X_L · I = 100 × 0.5 = **50 V** = **Q · V**
- It means a **5 times arise**: the inductor and capacitor support more than the source

### Exam summary
- **Resonance**: X_L = X_C · Z = R · I maximum · fp = 1
- **ω₀ = 1 / √(LC)** · **f₀ = ω₀ / 2π**
- **Q = ω₀L / R** · **BW = ω₀ / Q = R / L**
- **V_L = V_C = Q · V** at resonance
- High Q → **more selective**, **narrow** bandwidth
> Narration: To take to the exam: at resonance, X L equals X C, the impedance is R, the current is maximum and the power factor is one. Omega zero is one over the root of L C. The quality factor is omega zero L over R, and the bandwidth is omega zero over Q, or R over L. The voltages at L and C are worth Q times V. And a high Q means a more selective circuit, with narrow bandwidth.

## 07 - Quadrupoles- two-port networks and parameters h and F
*Spec:* `specs/Electrical Circuits 1 - 07 - Quadrupoles- two-port networks and parameters h and F.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Quadrupoles: two-port networks
*Parameters z, y, h and ABCD (F), reciprocity and association*
<sub>Electrical Circuits 1 · Topic 7</sub>
> Narration: In this video we see quadrupoles or two-port networks: the impedance, admittance, hybrid and cascade parameters, the reciprocity theorem and the series, parallel and cascade association.

### What is a quadrupole
**Two port network**
- Black box with **input (port 1)** and **output (port 2)**
- Variables: **V₁, I₁, V₂, I₂** (incoming currents)
- It is described by **parameters**, without knowing its interior
- Condition: the current that **enters** through one terminal **leaves** through the other of the same port
**Reciprocity and symmetry**
- **Bilateral**: behaves the same in both directions
- **Reciprocal** (reciprocity theorem): **z₁₂ = z₂₁** · **y₁₂ = y₂₁** · **AD − BC = 1**
- **Symmetric**: can be inverted without changing anything: **z₁₁ = z₂₂** · **A = D**
- Networks with **dependent sources** may not be reciprocal
> Narration: A quadrupole is a two-port network: one input, port one, and one output, port two. Its variables are V one, I one, V two and I two, with the currents entering. It is described with parameters, without knowing its interior. It is bilateral if it behaves the same in both directions. It is reciprocal, by the reciprocity theorem, if z twelve is equal to z twenty-one, and A D minus B C is equal to one. It is symmetric if it can be reversed without changing anything, with z eleven equal to z twenty-two and A equal to D. Networks with dependent sources may not be reciprocal.

### Parameter sets
| Parameters | Equations | They are obtained with |
|---|---|---|
| **z (impedancia)** | V₁ = z₁₁I₁ + z₁₂I₂ · V₂ = z₂₁I₁ + z₂₂I₂ | Open circuit ports |
| **y (admitancia)** | I₁ = y₁₁V₁ + y₁₂V₂ · I₂ = y₂₁V₁ + y₂₂V₂ | Shorted ports |
| **h (hybrids)** | V₁ = h₁₁I₁ + h₁₂V₂ · I₂ = h₂₁I₁ + h₂₂V₂ | Short entry, open exit (mixed) |
| **F or ABCD (cascade)** | V₁ = A·V₂ − B·I₂ · I₁ = C·V₂ − D·I₂ | Match the input with the output |

*Note:* h is widely used in transistors ABCD (F) is ideal for cascading networks
> Narration: The parameter sets. The z parameters, impedance: V one and V two as a function of I one and I two; are obtained with the ports in open circuit. The y, of admittance: I one and I two as a function of V one and V two; with ports shorted. The h, hybrids: V one and I two as a function of I one and V two; widely used in transistors. And the F or A B C D, cascade: relate the input to the output and are ideal for connecting cascade networks.

### Quadrupole Association
| Connection | What is added or multiplied | Parameters to use |
|---|---|---|
| **Serie** | The matrices are **added** | z |
| **Paralelo** | The matrices are **added** | and |
| **Cascada** | Matrices are **multiplied** in order | ABCD (F) |
| **Serie-paralelo** | Se **suman** | h |

*Note:* For the waterfall, the order matters: from the entrance to the exit
> Narration: The association of quadrupoles. The z matrices are added in series. In parallel, the matrices and are added. In cascade, the matrices A B C D are multiplied, in order from the input to the output, and the order matters. And in parallel series the matrices h are added.

### Cascade example: 20 Ω series resistor and 10 Ω parallel resistor
- ABCD Matrices: `[1 20; 0 1] (serie) y [1 0; 0.1 1] (paralelo)` — parallel: C = 1/R = 0.1 S
- Product (cascade): `[1 20; 0 1] × [1 0; 0.1 1] = [3 20; 0.1 1]` — A = 3 · B = 20 Ω · C = 0.1 S · D = 1
- Verification and conversion: `AD − BC = 3 − 2 = 1 → reciprocal · z₁₁ = A/C = 30 Ω` — z₂₁ = 1/C = 10 Ω · z₂₂ = D/C = 10 Ω
> Narration: A series resistor of twenty ohms followed by a parallel resistor of ten. The matrices A B C D are one, twenty, zero, one for the series, and one, zero, zero point one, one for the parallel, where C is one over R. The cascade product is three, twenty, zero point one, one. We verify: A D minus B C is three minus two, one: it is reciprocal. And converting: z eleven is A between C, thirty ohms; z twenty-one is one over C, ten ohms; and z twenty-two is D between C, ten ohms.

### Quiz: To connect quadrupoles in cascade, it is convenient to use the parameters:
- a) z
- b) and
- c) ABCD (F)
- d) Just h
**Correct: c** — The ABCD matrices are multiplied in order.

### Quiz: A reciprocal network fulfills:
- a) A = D
- b) z₁₁ = z₂₂
- c) AD + BC = 1
- d) z₁₂ = z₂₁
**Correct: d** — Also y₁₂ = y₂₁ and AD − BC = 1.

### Quiz: Two quadrupoles connected in parallel are solved by adding their matrices:
- a) z
- b) and
- c) h
- d) ABCD
**Correct: b** — In parallel, the admittances (y) are added.

### Case study
**Prompt:** A 20 Ω series resistor followed by a 10 Ω parallel resistor forms a quadrupole. (a) Write the ABCD matrix of each. (b) Calculate the waterfall matrix. (c) Is it reciprocal? (d) Calculate z₁₁, z₂₁, and z₂₂. (e) With a 20 Ω load, what is V₂/V₁?
**Solution:**
- Serie 20 Ω: **[1 20; 0 1]** · Paralelo 10 Ω: **[1 0; 0.1 1]**
- Cascade: **[3 20; 0.1 1]** → A = 3, B = 20, C = 0.1, D = 1
- AD − BC = 3 × 1 − 20 × 0.1 = **1** → **is reciprocal**
- z₁₁ = A/C = **30 Ω** · z₂₁ = 1/C = **10 Ω** · z₂₂ = D/C = **10 Ω**
- V₂/V₁ = 1 / (A + B/R_L) = 1 / (3 + 1) = **0.25**

### Exam summary
- **Quadrupole**: entry and exit; V₁, I₁, V₂, I₂
- **z, y, h, ABCD** describe the network
- **Reciprocal**: z₁₂ = z₂₁ · AD − BC = 1 · **symmetric**: A = D
- **Series** sum z · **parallel** sum y · **cascade** multiplies ABCD
- Cascade: **order** matters
> Narration: Takeaway for the exam: A quadrupole has an entrance and an exit, with V one, I one, V two, and I two. It is described with parameters z, y, h and A B C D. It is reciprocal if z twelve is equal to z twenty-one, or A D minus B C is one, and symmetrical if A is equal to D. In series the z are added, in parallel the y are added, and in cascade the A B C D are multiplied, where the order matters.

## 08 - Decibels, impedance mismatch and maximum power transfer
*Spec:* `specs/Electrical Circuits 1 - 08 - Decibels, impedance mismatch and maximum power transfer.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Decibels, impedance mismatch and maximum power transfer
*Gain in dB, impedance matching and adapter networks*
<sub>Electrical Circuits 1 · Topic 8</sub>
> Narration: In this video we see the transmission units: neperium and decibel, the decibel as an absolute measurement, the maximum power transfer theorem and impedance adaptation with simple networks.

### Neperium and decibel
- Decibel (power): `G(dB) = 10 · log₁₀(P₂ / P₁)` — each ×10 in power = +10 dB
- Decibel (voltage or current): `G(dB) = 20 · log₁₀(V₂ / V₁)` — with the same impedance: each ×10 in voltage = +20 dB
- Neperium and equivalents: `1 Np = 8.686 dB · 1 dB = 0.115 Np` — loss = negative profit
> Narration: The decibel measures the gain in power as ten times the logarithm of P two over P one, and in voltage or current as twenty times the logarithm of V two over V one, with the same impedance. Each multiplication by ten in power is ten decibels, and by ten in voltage, twenty. One neperium is equivalent to eight point six hundred eighty-six decibels. And a loss is a negative gain.

### Memory values
| Relationship | In power | in voltage |
|---|---|---|
| **×2** | +3 dB | +6 dB |
| **×10** | +10 dB | +20 dB |
| **×100** | +20 dB | +40 dB |
| **×½** | −3 dB | −6 dB |

*Note:* Absolute measurements: dBm = 10 log₁₀(P / 1 mW) → 1 mW = 0 dBm · 1 W = 30 dBm · dBW referred to 1 W
> Narration: Values to memorize. Doubling the power gives you plus three decibels, and doubling the voltage gives you plus six. Multiply by ten, plus ten and plus twenty. For a hundred, plus twenty and plus forty. And hold, minus three and minus six. As an absolute measure, dBm is ten times the logarithm of P divided by one milliwatt: one milliwatt is zero dBm and one watt is thirty dBm.

### Maximum power transfer theorem
**Statement**
- The source (**V_th, R_th**) delivers **maximum power** to the load when **R_L = R_th**
- In CA: **Z_L = conjugate of Z_th** (conjugate)
- Maximum power: **P_max = V_th² / (4·R_th)**
- With **R_L = R_th** the performance is only **50%**
**Example: V_th = 12 V and R_th = 4 Ω**
- R_L = 2 Ω → P = **8 W** (performance 33 %)
- **R_L = 4 Ω → P = 9 W** (maximum, 50%)
- R_L = 8 Ω → P = **8 W** (efficiency 67%)
- R_L = 16 Ω → P = **5.76 W** (80% performance)
> Narration: The theorem says that the source, with its voltage and Thévenin resistance, delivers the maximum power to the load when the load resistance is equal to the Thévenin resistance. In alternating current, the load impedance must be the conjugate of the Thévenin impedance. The maximum power is V squared by four R, and with the load equal to the source the efficiency is only fifty percent. For example, with twelve volts and four ohms: with a two-ohm load, the power is eight watts; with four ohms, nine watts, the maximum, with fifty percent efficiency; with eight ohms, eight watts; and with sixteen ohms, five point seventy-six watts, with an efficiency of eighty percent.

### Impedance matching
**Why adapt**
- **Maximum power** towards the load (antennas, lines, amplifiers)
- Avoid **reflections** in transmission lines
- **Simple adapter networks**: L section (one inductor and one capacitor)
- Adaptation can be **selective**: only at one frequency
**L section: 50 Ω to 200 Ω**
- Q = √(R_high / R_low − 1) = √(200/50 − 1) = **1.73**
- Element in **series** with low R: X = Q · 50 = **86.6 Ω**
- Element in **parallel** with high R: X = 200 / Q = **115.5 Ω**
- One is **inductive** and the other **capacitive** (resonates at the desired frequency)
> Narration: Matching impedances delivers maximum power to the load, such as in antennas, lines and amplifiers, and avoids reflections in transmission lines. Simple adapter networks are used, such as the L section, with an inductor and a capacitor, and the adaptation can be selective, only at one frequency. For example, to adapt from fifty to two hundred ohms: Q is the root of two hundred divided by fifty minus one, one point seventy-three. The series element with the low resistance has reactance of Q times fifty: eighty-six point six ohms. The element in parallel with the high resistance, two hundred between Q: one hundred fifteen point five. One is inductive and the other capacitive.

### Quiz: A 100x power gain is equivalent to:
- a) 10dB
- b) 20dB
- c) 40 dB
- d) 100dB
**Correct: b** — 10·log₁₀(100) = 20 dB.

### Quiz: For maximum DC power transfer, the load resistance must be:
- a) Much smaller than R_th
- b) Much larger than R_th
- c) Equal to R_th
- d) Zero
**Correct: c** — R_L = R_th; the yield is 50%.

### Quiz: 1 mW referred to 1 mW is equivalent to:
- a) 0 dBm
- b) 1 dBm
- c) 3 dBm
- d) 30 dBm
**Correct: a** — dBm = 10 log₁₀(P / 1 mW) = 0.

### Case study
**Prompt:** (a) An amplifier steps up the signal from 0.5 V to 5 V over the same impedance: how many dB of gain? (b) At 1 mW signal outputs at 1 W: output gain and power in dBm? (c) A 12 V source with R_th = 4 Ω: which R_L gives the maximum power and how much is it worth? (d) What is the performance in that case?
**Solution:**
- Voltage: 20 log₁₀(5 / 0.5) = 20 log₁₀(10) = **20 dB**
- Power: 10 log₁₀(1 W / 1 mW) = 10 log₁₀(1000) = **30 dB** · output = **30 dBm**
- Maximum power with **R_L = R_th = 4 Ω**: P_max = 12² / (4 × 4) = **9 W**
- Yield = R_L / (R_L + R_th) = 4 / 8 = **50%**
- For more performance, a higher R_L is used, although **delivered power is lost**

### Exam summary
- **dB power = 10·log₁₀(P₂/P₁)** · **dB voltage = 20·log₁₀(V₂/V₁)**
- **+3 dB** = ×2 power · **+10 dB** = ×10 · **1 Np = 8.686 dB**
- **dBm** referred to 1 mW (1 mW = 0 dBm; 1 W = 30 dBm)
- **Maximum transfer**: R_L = R_th (CA: Z_L = conjugate of Z_th) **performance 50%**
- **Adapter networks**: section L; Q = √(R_high/R_low − 1)
> Narration: To take to the exam: the decibel in power is ten times the logarithm of the quotient, and in voltage, twenty. Plus three decibels is twice the power, plus ten is ten times, and one neperium is eight point six hundred and eighty-six decibels. dBm refers to one milliwatt. Maximum transfer requires a load equal to the Thévenin resistance, with a fifty percent efficiency. And adapter networks, like the L section, use Q equal to the root of the high resistance over the low resistance minus one.

