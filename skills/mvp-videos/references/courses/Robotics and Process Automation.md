# Robotics and Process Automation

Videos: 8. Name in the specs: Robotics and Process Automation.

## 01 - Homogeneous transformations and direct kinematics (DH)
*Spec:* `specs/Robotics and Process Automation - 01 - Homogeneous transformations and direct kinematics (DH).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Homogeneous transformations and direct kinematics (DH)
*From joint variables to the pose of the end effector*
<sub>Robotics and Process Automation · Topic 1</sub>
> Narration: In this video we see the rotation matrices, the homogeneous transformations, and the Denavit Hartenberg notation to calculate the direct kinematics of a robotic arm.

### Rotations
- 2D rotation (angle θ): `R(θ) = [[cosθ, −sinθ], [sinθ, cosθ]]` — Rotate to vector counterclockwise
- 3D rotation around z: `R_z(θ) = [[cosθ, −sinθ, 0], [sinθ, cosθ, 0], [0, 0, 1]]` — Analogous R_x(θ) and R_y(θ)
- Properties: `R⁻¹ = Rᵀ  ·  det(R) = +1` — Orthogonal matrices: lengths and angles do not change
> Narration: The two-dimensional rotation matrix has cosine and minus sine in the first row, and sine and cosine in the second. In three dimensions, rotation about z adds a one on the diagonal. Rotation matrices are orthogonal: their inverse is their transpose and their determinant is one, so they do not change lengths or angles.

### 4×4 homogeneous transformation
- Structure: `T = [[R, p], [0 0 0, 1]]` — A: 3×3 rotation · p: 3×1 translation
- Application to a point: `[x′ y′ z′ 1]ᵀ = T · [x y z 1]ᵀ` — Equivalent to x′ = R·x + p
- link chain: `T₀ₙ = T₀₁ · T₁₂ · … · T₍ₙ₋₁₎ₙ` — Order matters: the product is not commutative
> Narration: The homogeneous transformation is a four-by-four matrix with the rotation at the top left, the translation at the right, and a row of zeros and a one. When applied to a point, we obtain R times the point plus p. For a robot with several links, the chain transformations are multiplied, and the order matters because the product is not commutative.

### Denavit–Hartenberg parameters
| parameters | Meaning | It is measured |
|---|---|---|
| θᵢ | Joint angle | Spin around z_(i−1) |
| dᵢ | Link displacement | Translation along z_(i−1) |
| aᵢ | Link length | Translation along x_i |
| αᵢ | Link Twist | Spin around x_i |

*Note:* Articulation of revolution: θ is variable · prismatic: d is variable
> Narration: Denavit Hartenberg's notation describes each link with four parameters. Theta is the joint angle, the twist around z. D is the displacement along z. A is the length of the link, along x. And alpha is the twist, the twist around x. In a revolution joint the variable is theta, and in a prismatic joint the variable is d.

### Direct kinematics with DH
1. **Assign z axes to each joint**
2. **Assign x-axes and origins of each frame**
3. **Fill the table DH (θ, d, a, α)**
4. **Calculate A_i = Rot_z(θ)·Trans_z(d)·Trans_x(a)·Rot_x(α)**
5. **Multiply T₀ₙ = A₁·A₂·…·Aₙ: end effector pose**
> Narration: First the z axes are assigned to each joint. Then the x axes and the origins of each frame, and the table is filled with the four parameters of each link. For each one, the matrix A i is calculated, as rotation in z by theta, translation in z by d, translation in x by a and rotation in x by alpha. And they are all multiplied: the result gives the position and orientation of the end effector.

### Example: 2-joint flat arm (l₁ = 1 m, l₂ = 0.5 m)
| Result | Formula |
|---|---|
| x of the effector | l₁·cosθ₁ + l₂·cos(θ₁ + θ₂) |
| and of the effector | l₁·sinθ₁ + l₂·sin(θ₁ + θ₂) |
| Orientation | φ = θ₁ + θ₂ |
| θ₁ = 30°, θ₂ = 60° | x ≈ 0.866 m · y = 1.0 m |

*Note:* Direct kinematics: joint variables → effector pose
> Narration: In a two-jointed flat arm, with one-and-a-half-meter links, the position of the effector is The orientation is theta one plus theta two. With thirty and sixty degrees x comes from zero point eight hundred sixty-six meters and y from one meter.

### Quiz: The determinant of a rotation matrix is:
- a) 0
- b) −1
- c) +1
- d) Depends on the angle
**Correct: c** — The proper rotation matrices have det(R) = +1.

### Quiz: The inverse of a rotation matrix is:
- a) Its transposed
- b) It's opposite
- c) Herself
- d) Its determinant
**Correct: a** — R⁻¹ = Rᵀ, because it is orthogonal.

### Quiz: In DH, the parameter that represents the link length is:
- a) θ
- b) d
- c) α
- d) to
**Correct: d** — aᵢ is the length of the link, measured along x.

### Case study
**Prompt:** A plane arm has l₁ = 1 m and l₂ = 0.5 m, with θ₁ = 30° and θ₂ = 60°. Calculates the position of the end effector and its orientation. Then apply a 90° rotation in z with translation p = (2, 1, 0) to the point (1, 0, 0).
**Solution:**
- **x** = 1·cos30° + 0.5·cos90° = 0.866 + 0 = **0.866 m**
- **y** = 1·sin30° + 0.5·sin90° = 0.5 + 0.5 = **1.0 m**
- **Orientation** φ = 30° + 60° = **90°**
- Point: R_z(90°)·(1,0,0) = **(0, 1, 0)**
- More translation: (0,1,0) + (2,1,0) = **(2, 2, 0)**

### Exam summary
- **R⁻¹ = Rᵀ** and **det R = +1**
- **T = [[R, p],[0, 1]]**; string **T₀ₙ = T₀₁·T₁₂·…**
- DH: **θ, d, a, α**
- **Direct kinematics**: joints → effector pose
- Arm 2R: **x = l₁cosθ₁ + l₂cos(θ₁+θ₂)**
> Narration: To take to the exam: the rotations satisfy R inverse equal to R transposed and determinant one. The homogeneous transformation combines rotation and translation, and the chains are multiplied in order. Denavit Hartenberg's four parameters are theta, d, a, and alpha. Direct kinematics lead from the joint variables to the pose of the end effector.

## 02 - Inverse kinematics, Jacobian and mobile robots
*Spec:* `specs/Robotics and Process Automation - 02 - Inverse kinematics, Jacobian and mobile robots.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Inverse kinematics, Jacobian and mobile robots
*From the desired position to the angles, and from the angles to the velocities*
<sub>Robotics and Process Automation · Topic 2</sub>
> Narration: In this video we see the inverse kinematics of an arm, the Jacobian matrix that relates joint speeds to effector speeds, and the kinematics of mobile robots.

### Direct and inverse
**direct kinematics**
- **Input**: joint angles
- **Output**: position and orientation of the effector
- **unique** solution
- It is solved by multiplying matrices
**Inverse kinematics**
- **Input**: desired pose of the effector
- **Output**: joint angles
- There may be **several solutions or none**
- **analytical** and **numerical** methods
> Narration: Direct kinematics starts from the joint angles and gives the pose of the effector, with a unique solution. Inverse kinematics starts from the desired pose and looks for the angles. It can have several solutions or none, and is solved with analytical or numerical methods.

### 2R flat arm inverse kinematics
- Second joint: `cosθ₂ = (x² + y² − l₁² − l₂²) / (2·l₁·l₂)` — Achievable only if −1 ≤ cosθ₂ ≤ 1 · θ₂ = ± arccos(·)
- First joint: `θ₁ = atan2(y, x) − atan2(l₂·sinθ₂, l₁ + l₂·cosθ₂)` — Two solutions: down elbow (θ₂ > 0) and up elbow (θ₂ < 0)
- Workspace: `|l₁ − l₂| ≤ √(x² + y²) ≤ l₁ + l₂` — Outside this ring there is no solution
> Narration: For the two-jointed flat arm, the cosine of theta two is x squared plus y squared minus l one squared minus l two squared, over two l one l two. It is only achievable if it is between minus one and one. Theta one is the arctangent of y between x, minus the arctangent of l two sine theta two between l one plus l two cosine theta two. There are two solutions, elbow down and elbow up. And the workspace is a ring between the difference and the sum of the links.

### Jacobian
- speed ratio: `v = J(q) · q̇` — v: effector velocity · q̇: joint velocities
- Arm Jacobian 2R: `J = [[−l₁s₁ − l₂s₁₂, −l₂s₁₂], [l₁c₁ + l₂c₁₂, l₂c₁₂]]` — s₁₂ = sin(θ₁ + θ₂) · c₁₂ = cos(θ₁ + θ₂)
- Singularities: `det J = l₁·l₂·sinθ₂ = 0  →  θ₂ = 0 or π` — Extended or folded arm: one degree of freedom is lost
> Narration: The Jacobian relates the joint velocities to the velocity of the effector: v is J times q point. For the two-jointed arm it has the shape of the screen, with sines and cosines of theta one and the sum. Its determinant is l one times l two times sine of theta two. Singularities occur when it is zero, that is, with theta two equal to zero or pi: the extended or folded arm, where a degree of freedom is lost.

### Differential drive mobile robot
| Variable | Formula | With v_R = 0.6, v_L = 0.4 m/s, L = 0.5 m |
|---|---|---|
| linear speed | v = (v_R + v_L) / 2 | 0.5 m/s |
| Angular velocity | ω = (v_R − v_L) / L | 0.4 rad/s |
| model | ẋ = v·cosφ · ẏ = v·sinφ · φ̇ = ω | Go forward and turn left |

*Note:* Radius of gyration R = v/ω · same speeds → straight line
> Narration: In a differential traction robot, the linear speed is the average of the wheel speeds, and the angular speed is the difference between right and left, between the distance L between wheels. The model is x dot equals v cosine phi, y dot equals v sine phi, and phi dot equals omega. With zero point six and zero point four meters per second and L of zero point five, v is zero point five and omega zero point four radians per second. If the wheels are the same, move in a straight line.

### Holonomic and non-holonomic
**Holonomic**
- Can be moved **in any direction** instantly
- Ex.: **omnidirectional or mecanum** wheels
- Controllable degrees of freedom = total degrees of freedom
**Non-holonomic**
- **Restrictions** on speed (does not move sideways)
- Ex.: **differential drive**, auto
- Requires **maneuvers** to reach any pose
> Narration: A holonomic robot can move instantly in any direction, for example with omnidirectional wheels. A non-holonomic robot, such as a differential drive robot or a car, has restrictions on speed: it does not move sideways, and requires maneuvers to reach any pose.

### Quiz: The inverse kinematics of a 2R arm usually have:
- a) A single solution always
- b) Up to two solutions (elbow up and down)
- c) Infinite solutions always
- d) No solution
**Correct: b** — There are two configurations: elbow up and elbow down.

### Quiz: A robot is in a singularity when:
- a) The speed is zero
- b) The links are the same
- c) The effector does not move
- d) det(J) = 0
**Correct: d** — With det(J) = 0 one degree of freedom is lost.

### Quiz: The linear speed of a differential robot is:
- a) (v_R + v_L) / 2
- b) v_R − v_L
- c) (v_R − v_L) / L
- d) v_R · v_L
**Correct: a** — v is the average of the wheel speeds.

### Case study
**Prompt:** A plane arm 2R with l₁ = l₂ = 1 m must reach the point (1, 1). Find θ₁ and θ₂ for elbow below and elbow above, and check for singularity.
**Solution:**
- cosθ₂ = (1 + 1 − 1 − 1) / 2 = **0** → θ₂ = **±90°**
- **Elbow down**: θ₂ = +90° → θ₁ = 45° − atan2(1, 1) = 45° − 45° = **0°**
- **Elbow up**: θ₂ = −90° → θ₁ = 45° − atan2(−1, 1) = 45° + 45° = **90°**
- Down elbow verification: x = 1 + 0 = 1 · y = 0 + 1 = 1 ✓
- det J = l₁l₂sinθ₂ = ±1 ≠ 0 → **no singularity**

### Exam summary
- **Inverse**: pose → angles; **various solutions**
- 2R: **cosθ₂ = (x²+y²−l₁²−l₂²)/(2l₁l₂)**
- **v = J·q̇**; singularity when **det J = 0**
- Differential: **v = (v_R+v_L)/2**, **ω = (v_R−v_L)/L**
- **Holonomic** vs **non-holonomic**
> Narration: To take the exam: inverse kinematics starts from the pose and looks for the angles, with several possible solutions. In the two-jointed arm, the cosine of theta two comes out of the law of cosines. The Jacobian relates velocities and there is singularity when its determinant is zero. In a differential robot, v is the average of the wheels and omega is their difference between L. And robots can be holonomic or non-holonomic.

## 03 - Embedded systems and control fundamentals
*Spec:* `specs/Robotics and Process Automation - 03 - Embedded systems and control fundamentals.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Embedded systems and control fundamentals
*Microcontrollers, PLC, FPGA, open and closed loop*
<sub>Robotics and Process Automation · Topic 3</sub>
> Narration: In this video we see embedded systems, microcontrollers, P L C and F P G A, and the control fundamentals: open and closed loop, transfer functions and block diagrams.

### Embedded platforms
| Platform | What is | Typical use |
|---|---|---|
| Microcontroller | CPU + memory + peripherals on one chip | Arduino, STM32, ESP32: robots and prototypes |
| PLC | Rugged industrial controller, 24V I/O | Plant automation (ladder logic) |
| FPGA | Reconfigurable logic in hardware | Parallel processing and high speed |

*Note:* An embedded system is a computer dedicated to a specific function.
> Narration: An embedded system is a computer dedicated to a specific function. The microcontroller integrates processor, memory and peripherals on a chip, such as Arduino, S T M thirty-two or E S P thirty-two, and is used in robots and prototypes. The P L C is a robust industrial controller with twenty-four volt inputs and outputs, programmed in ladder logic. And the F P G A is hardware reconfigurable logic, ideal for parallel processing and high speed.

### Open loop and closed loop
**open loop**
- **Does not measure** output
- No feedback
- Simple and cheap
- Sensitive to **disturbances**
- Ex: toaster with timer
**closed loop**
- **Measures** the output and compares it to the reference
- **Feedback**: e = r − y
- Corrige **perturbaciones**
- Risk of instability
- Ex: oven with thermostat
> Narration: In open loop the output is not measured: it is simple and cheap, but sensitive to disturbances, like a toaster with a timer. In closed loop the output is measured and compared with the reference: the error is reference minus output. Corrects disturbances, but can become unstable. An example is an oven with a thermostat.

### Transfer functions and block diagrams
- Transfer function: `G(s) = Y(s) / U(s)` — Output between input, zero initial conditions
- Blocks in series: `G = G₁ · G₂` — In parallel: G = G₁ + G₂
- Closed loop (negative feedback): `T(s) = G / (1 + G·H)` — With H = 1 (unitary): T = G / (1 + G)
> Narration: The transfer function is output between input. In a block diagram, blocks in series are multiplied and in parallel they are added. And with negative feedback, the closed-loop function is G times one plus G times H, and with unitary feedback, G times one plus G.

### Example: DC motor, G(s) = 10 / (s + 2)
| Features | open loop | Closed loop (H = 1) |
|---|---|---|
| function | 10 / (s + 2) | 10 / (s + 12) |
| pole | s = −2 (τ = 0.5 s) | s = −12 (τ ≈ 0.083 s) |
| DC Gain | 5 | 10/12 ≈ 0.83 |
| Error before step | — | 1 − 0.83 ≈ 0.17 (1/(1+5)) |

*Note:* The closed loop is faster, but there is still an error in the stable state (it is corrected with I/PID control)
> Narration: For a motor with G of s equal to ten over s plus two, the open loop pole is at minus two, with tau of zero point five seconds, and the gain in direct current is five. In closed loop with unit feedback, the function is ten over s plus twelve: the pole is at minus twelve, much faster, but the gain is zero point eighty-three. There remains an error before the step of one in one plus five, about seventeen percent, which is corrected with integral action or a P I D.

### Mini-project: position control of a DC motor
1. **Read the position with an encoder**
2. **Calculate the error e = reference − position**
3. **Apply the control law (e.g. P: u = K·e)**
4. **Generate PWM to the motor driver**
5. **Repeat at fixed sampling period**
> Narration: In a motor position control mini-project, the position is first read with an encoder. The error is calculated as a reference minus position, the control law is applied, for example proportional, u equal to K times e, and a signal P W M is generated towards the motor driver. All of this is repeated with a fixed sampling period.

### Quiz: An oven with a thermostat that measures the temperature and corrects it is a loop system:
- a) Open
- b) No feedback
- c) Manual
- d) Closed
**Correct: d** — Measures the output and compares it to the reference: closed loop.

### Quiz: With unit negative feedback, the closed loop function is:
- a) G / (1 + G)
- b) G / (1 − G)
- c) G · (1 + G)
- d) 1 / G
**Correct: a** — T(s) = G / (1 + G·H) with H = 1.

### Quiz: Which device is designed for industrial environments with ladder logic?
- a) Breadboard
- b) Servomotor
- c) PLC
- d) LED
**Correct: c** — The PLC is the robust industrial controller programmed in ladder.

### Case study
**Prompt:** By motor you have G(s) = 10 / (s + 2). The loop is closed with unitary feedback. Calculates the closed-loop function, its time constant and the steady-state error over a unit step.
**Solution:**
- **T(s) = G/(1+G) = [10/(s+2)] / [1 + 10/(s+2)] = 10/(s+12)**
- Pole at **s = −12** → **τ = 1/12 ≈ 0.083 s**
- DC gain: **T(0) = 10/12 ≈ 0.833**
- Error before step: **e_ss = 1 − 0.833 ≈ 0.167**
- It is equivalent to **1/(1 + K_p)** with **K_p = G(0) = 5** → 1/6 ✓

### Exam summary
- **Microcontroller**, **PLC**, **FPGA**
- **Open loop**: without measurement · **closed loop**: with feedback
- **G = Y/U**; series ×, parallel +
- **T = G/(1+GH)**
- Steady state error: **1/(1+K_p)**
> Narration: Takeaway to the exam: Microcontrollers, P L C and F P G A are embedded platforms. The open loop does not measure the output and the closed loop does, with feedback. In block diagrams, the series is multiplied and the parallel is added. The closed loop is G over one plus G times H, and the steady-state step error is one over one plus K p.

## 04 - Robot dynamics and PID control
*Spec:* `specs/Robotics and Process Automation - 04 - Robot dynamics and PID control.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Robot dynamics and PID control
*Euler–Lagrange, PID and Ziegler–Nichols tuning*
<sub>Robotics and Process Automation · Topic 4</sub>
> Narration: In this video we see the dynamics of a robot with the Euler Lagrange formulation, P I D control and how to tune it with the Ziegler Nichols method.

### Dynamics: Euler–Lagrange formulation
- Lagrangian: `L = K − P` — K: kinetic energy P: potential energy
- Euler–Lagrange equation: `d/dt (∂L/∂q̇ᵢ) − ∂L/∂qᵢ = τᵢ` — τᵢ: torque or force at joint i
- Standard Manipulator Shape: `M(q)·q̈ + C(q, q̇)·q̇ + g(q) = τ` — M: inertia · C: Coriolis and centrifuge · g: gravity
> Narration: Euler Lagrange's formulation is based on the Lagrangian, kinetic energy minus potential energy. The equation says that the derivative of the Lagrangian with respect to velocity, minus its derivative with respect to position, equals the torque at the joint. The standard form is obtained: M of q times acceleration, plus Coriolis and centrifugal, plus gravity, equals torque.

### PID control
- control law: `u(t) = K_p·e(t) + K_i·∫e dt + K_d·de/dt` — e = reference − output
- Form with times: `u = K_p [ e + (1/T_i)∫e dt + T_d·de/dt ]` — K_i = K_p/T_i · K_d = K_p · T_d
- In Laplace: `C(s) = K_p + K_i/s + K_d·s` — PD: without integral · PI: without derivative
> Narration: The P I D control law adds three terms: proportional to the error, proportional to its integral, and proportional to its derivative. It is also written with integral and derivative times: K i is K p between T i, and K d is K p times T d. In Laplace it is K p plus K i between s plus K d times s. If the integral is omitted it is a P D, and without a derivative a P I.

### Effect of each win
| Revenue | main effect | risk |
|---|---|---|
| K_p ↑ | Faster response, less error | Overshoot, instability |
| K_i ↑ | Eliminate the error in steady state | Overshoot, saturation (windup) |
| K_d ↑ | Dampens and reduces overshoot | Amplifies the noise |

*Note:* P → speed · I → accuracy · D → stability
> Narration: Increasing K p gives a faster response and lower error, but can cause overshoot and instability. Increasing K i eliminates the error in the stable state, with the risk of overshoot and saturation of the integral, or windup. Raising K d dampens and reduces overshoot, but amplifies noise. In summary: P gives speed, I gives accuracy and D gives stability.

### Ziegler–Nichols (closed loop, critical gain K_u and period T_u)
| Controller | K_p | You | T_d |
|---|---|---|---|
| P | 0.5·K_u | — | — |
| PI | 0.45·K_u | T_u / 1.2 | — |
| PID | 0.6·K_u | T_u / 2 | T_u / 8 |

*Note:* K_p (only P) is until raised sustained oscillation: that is K_u, and its period T_u
> Narration: In the Ziegler Nichols method, only proportional action is used and K p is raised until a sustained oscillation is obtained: that is the critical gain K u, with period T u. For a P, K p is zero point five K u. For a P I, zero point forty-five K u and T i equal to T u divided by one point two. And for a P I D, K p is zero point six K u, T i is T u between two and T d is T u between eight.

### Control of a manipulator
1. **Model the dynamics: M q̈ + C q̇ + g = τ**
2. **Compensate for gravity: τ = g(q) + u**
3. **Apply joint PID/PD on position error**
4. **Tune (Ziegler–Nichols or other method)**
5. **Simulate in MATLAB/Simulink or Python and validate**
> Narration: To control a manipulator, you model the dynamics, compensate for gravity by adding g of q to the torque, apply a P I D or joint P D on the position error, tune with Ziegler Nichols or another method, and simulate in MATLAB, Simulink, or Python before validating.

### Quiz: What main effect does the integral action (K_i) have?
- a) Reduce noise
- b) Eliminate the error in steady state
- c) Dampens oscillations
- d) Speed up the derivative
**Correct: b** — The integral term eliminates the steady state error.

### Quiz: The derivative action (K_d) is mainly used to:
- a) Eliminate stationary error
- b) Increase DC gain
- c) Gravity offset
- d) Dampen and reduce overshoot
**Correct: d** — Anticipate the error trend: cushion.

### Quiz: The Lagrangian of a mechanical system is:
- a) L = K − P
- b) L = K + P
- c) L = K · P
- d) L = P − K
**Correct: a** — L = kinetic energy minus potential energy.

### Case study
**Prompt:** With only proportional action, a motor oscillates steadily with K_u = 10 and T_u = 2 s. Calculates K_p, T_i, T_d, K_i and K_d of a Ziegler–Nichols PID.
**Solution:**
- **K_p** = 0.6 · K_u = 0.6 · 10 = **6**
- **T_i** = T_u / 2 = **1 s** → **K_i** = K_p / T_i = **6**
- **T_d** = T_u / 8 = **0.25 s** → **K_d** = K_p · T_d = **1.5**
- Law: **u = 6·e + 6·∫e dt + 1.5·de/dt**
- It is then **tuned** by hand: Z–N usually gives high overshoot

### Exam summary
- **L = K − P** → **M q̈ + C q̇ + g = τ**
- **PID**: u = K_p e + K_i ∫e + K_d ė
- **P** speed · **I** accuracy · **D** stability
- **Z–N PID**: K_p = 0.6K_u, T_i = T_u/2, T_d = T_u/8
- **Windup** of the integral and noise in D
> Narration: To bring to the exam: the Lagrangian is kinetic minus potential energy, and gives the dynamics M q double dot plus C q dot plus g equals tau. The P I D adds proportional, integral and derivative: P gives speed, I accuracy and D stability. In Ziegler Nichols for P I D, K p is zero point six K u, T i is T u over two, and T d is T u over eight. You have to take care of the windup of the integral and the noise in the derivative.

## 05 - Robust, adaptive control and route planning
*Spec:* `specs/Robotics and Process Automation - 05 - Robust, adaptive control and route planning.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Robust, adaptive control and route planning
*Uncertainty, MRAC, RRT and PRM*
<sub>Robotics and Process Automation · Topic 5</sub>
> Narration: In this video we see robust and adaptive control to face uncertainty, and the R R T and P R M trajectory planning algorithms for mobile robots.

### Robust vs adaptive
**Robust control**
- **A single fixed controller** designed for an entire **band of uncertainty**
- Ensures stability and performance **in the worst case**
- Ex.: **sliding modes**, **H∞**
- May be **conservative**
**adaptive control**
- The controller **adjusts its parameters online**
- Estimate the plant while it operates
- Ex: **MRAC**, MIT rule
- More complex; requires **excitation** and stability analysis
> Narration: Robust control uses a single fixed controller, designed for one band of uncertainty, and ensures stability and worst-case performance. For example, sliding modes or infinite H. It can be conservative. Adaptive control adjusts its parameters online and estimates the plant as it operates. For example, the M R A C and the M I T rule. It is more complex and requires stability analysis.

### MRAC: adaptive control with reference model
**Reference r → Controller → plants → model → adaptation**
- **Reference r**: entrance
- **Controller**: θadjustable
- **plants**: uncertain
- **model**: Desired answer y_m
- **adaptation**: dθ/dt = −γ·e·y_m
*The error e = y − y_m feeds the adaptation law that adjusts the parameters*
> Narration: In the M R A C, the reference enters the controller with adjustable parameters, which acts on an uncertain plant. A reference model defines the desired response. The error between the output of the plant and that of the model feeds the adaptation law, for example the M I T rule: the derivative of the parameter is minus gamma times the error due to the model output. In this way, the parameters are adjusted until the plant behaves like the model.

### RRT: Rapidly-exploring Random Tree
1. **Sample a random point q_rand in free space**
2. **Find the closest node of the q_near tree**
3. **Move one step δ towards q_rand: q_new**
4. **If the span does not collide, add q_new to the tree**
5. **Repeat until you reach the goal**
> Narration: The R R T samples a random point, finds the closest node in the tree, moves one delta step towards the point to get new q, and if the leg does not hit obstacles it adds it to the tree. It is repeated until the goal is reached. It is efficient in high-dimensional spaces, but it is not optimal.

### RRT vs PRM
| Features | RRT | PRM |
|---|---|---|
| Idea | Tree that grows from the beginning | Graph (road map) of free nodes |
| Phases | A single query | Aprendizaje + consulta |
| best for | A consultation, changing environment | Many queries, static environment |
| Final Search | Follow the tree to the finish line | A* or Dijkstra in the graph |
| Optimum | No (RRT* yes, asymptotically) | No (PRM* yes, asymptotically) |

*Note:* Both are probabilistically complete.
> Narration: The R R T builds a tree that grows from the beginning, is a single query, and is suitable for changing environments. The P R M has two phases: learning, where a graph of free nodes is sampled and connected, and query, where start and finish are connected and searched with A star or Dijkstra. It is better with many queries in a static environment. Neither is optimal, although R R T star and P R M star are asymptotically optimal, and both are probabilistically complete.

### When to use each technique
- Charge mass **unknown or variable** → **adaptive**
- Perturbations and model errors **bounded** → **robust**
- Static map, **many queries** → **PRM**
- A query, **high dimension** or dynamic environment → **RRT**
- Combine: **global planning** + robust local **control**
> Narration: If the mass of the load is unknown or variable, adaptive control is appropriate. If there are perturbations and bounded model errors, the robust one. With a static map and many queries, P R M. With a single query, high dimension or a dynamic environment, R R T. And in practice global planning is combined with robust local control.

### Quiz: RRT means:
- a) Robot Routing Tool
- b) Random Route Table
- c) Rapidly-exploring Random Tree
- d) Real-time Robot Trajectory
**Correct: c** — Rapidly-exploring Random Tree: Rapidly-exploring random tree.

### Quiz: The two phases of PRM are:
- a) Learning (roadmap) and consultation
- b) Sampling and deletion
- c) Control and adaptation
- d) Simulation and calibration
**Correct: a** — First the graph is built and then it is queried with start and finish.

### Quiz: Adaptive control is characterized by:
- a) A fixed controller for the worst case
- b) Do not use sensors
- c) Delete the model
- d) Adjust your parameters online
**Correct: d** — The adaptive controller adjusts parameters while operating.

### Case study
**Prompt:** A manipulator robot picks up loads of unknown and changing mass, and its mobile base must reach a goal in a warehouse with obstacles. Choose control and planning techniques. Furthermore, in an RRT with step δ = 0.5 m, the nearest node is (2, 0) and the sample is (2, 4): which is q_new?
**Solution:**
- Unknown and variable mass → **adaptive control (MRAC)**
- Alternative: **robust** if the mass varies in a limited range
- Static warehouse and multiple deliveries → **PRM** (repeated queries)
- Changing environment or single query → **RRT**
- RRT: direction = (0, 4)/4 = (0, 1) → **q_new = (2, 0) + 0.5·(0, 1) = (2, 0.5)**

### Exam summary
- **Robust**: fixed controller for a range of uncertainty
- **Adaptive**: adjust parameters online (**MRAC**)
- **RRT**: tree, one query, high dimension
- **PRM**: graph, learning + query
- **global** planning + **local** control
> Narration: To bring to the exam: robust control uses a fixed controller for a range of uncertainty, and adaptive adjusts parameters online, like the M R A C. The R R T grows a tree and is good for one query and high dimension. The P R M constructs a graph with a learning phase and a query phase. And global planning is combined with local control.

## 06 - Advanced sensors and sensory fusion (Kalman, SLAM)
*Spec:* `specs/Robotics and Process Automation - 06 - Advanced sensors and sensory fusion (Kalman, SLAM).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Advanced sensors and sensory fusion (Kalman, SLAM)
*LIDAR, cameras, IMU, GPS and how to combine them*
<sub>Robotics and Process Automation · Topic 6</sub>
> Narration: In this video we see the advanced sensors of a robot, how they are combined with the Kalman filter, and what S L A M is, simultaneous localization and mapping.

### Sensors in robotics
| Sensor | Measure | advantage | Limitation |
|---|---|---|---|
| LIDAR | Laser distances (2D/3D) | Accurate maps | Cost; reflective surfaces |
| RGB camera | Color and texture | Lots of information, cheap | No direct depth |
| stereo camera | Disparity Depth | Passive depth | Calibration; little texture |
| IMU | Acceleration and turning | High frequency | Drifts over time |
| GPS | global position | No drift | Exteriors only; make mistake |

*Note:* No sensor is perfect: they are combined by sensory fusion
> Narration: LIDAR measures distances with lasers and provides accurate maps, but it is expensive. The R G B camera gives color and texture, but not direct depth. Stereo obtains depth by disparity, and requires calibration. The I M U measures acceleration and rotation with high frequency, but has drift. And the G P S gives global position without drift, but only outdoors and with an error of meters. No sensor is perfect, that's why they are combined.

### Depth with stereo camera
- Disparity Depth: `Z = f · B / d` — f: focal (px) · B: baseline (m) · d: disparity (px)
- Example: `Z = 700 · 0.12 / 20 = 4.2 m` — The greater the disparity, the shorter the distance
- sensory fusion: `Kalman · particles · complementary` — Combine noisy sensors to better estimate status
> Narration: In a stereo camera, the Z depth is the focal times the baseline between disparity. With a focal length of seven hundred pixels, a baseline of twelve centimeters and a disparity of twenty pixels, Z is four point two meters. The greater the disparity, the shorter the distance. And sensory fusion combines noisy sensors with Kalman, particle or complementary filters.

### Kalman filter (1 dimension)
- Prediction: `x̂⁻ = x̂ · P⁻ = P + Q` — Q: process noise (model uncertainty)
- Kalman gain: `K = P⁻ / (P⁻ + R)` — R: measurement noise · 0 ≤ K ≤ 1
- Correction: `x̂ = x̂⁻ + K·(z − x̂⁻) · P = (1 − K)·P⁻` — z: measurement · (z − x̂⁻): innovation
> Narration: The Kalman filter predicts and corrects. In prediction, the state is maintained and the uncertainty P rises with the process noise Q. The Kalman gain is P minus P minus P plus R, with R the measurement noise. In the correction, the state is updated by adding K times the innovation, which is the measurement minus the prediction, and the uncertainty drops to one minus K times P minus.

### Kalman numerical example
| Passed | Calculation | Result |
|---|---|---|
| Previous state | x̂ = 10, P = 4, Q = 1, R = 5 | — |
| Prediction | P⁻ = 4 + 1 | 5 |
| Revenue | K = 5 / (5 + 5) | 0.5 |
| Correction (z = 12) | x̂ = 10 + 0.5·(12 − 10) | 11 |
| Uncertainty | P = (1 − 0.5)·5 | 2.5 |

*Note:* The uncertainty drops from 5 to 2.5 after incorporating the measurement
> Narration: With previous state ten, P of four, Q of one and R of five: the prediction gives P of five, the gain is five out of ten, zero point five. With a measurement of twelve, the correct state is ten plus zero point five times two, eleven. And the uncertainty drops from five to two point five.

### SLAM
- **S**imultaneous **L**ocalization **A**nd **M**apping
- The robot **builds the map** and **locates** itself on it at the same time
- Variants: **EKF-SLAM**, **FastSLAM** (particles), **graph-SLAM**
- **Loop closure**: recognizing a place already visited reduces the error
- In ROS: **gmapping**, **Cartographer** with LIDAR
> Narration: S L A M stands for simultaneous localization and mapping: the robot builds the map and localizes it at the same time. There are variants such as E K F S L A M, Fast S L A M with particles, and graph S L A M. Loop closure, recognizing a place already visited, reduces the accumulated error. Packages such as gmapping and Cartographer with LIDAR are used in R O S.

### Quiz: In a stereo camera, depth is calculated with:
- a) Z = d / (f·B)
- b) Z = f + B + d
- c) Z = f·d / B
- d) Z = f·B / d
**Correct: d** — Z = f·B/d: focal per baseline between disparity.

### Quiz: If the measurement noise R is very large, the Kalman gain K tends to:
- a) 0: prediction is trusted
- b) 1: measurement is trusted
- c) ∞
- d) Q
**Correct: a** — K = P⁻/(P⁻ + R) → 0 when R is large.

### Quiz: SLAM means:
- a) Sensor Link and Mapping
- b) Servo Logic and Motion
- c) Simultaneous Localization and Mapping
- d) Simple Laser Arrangement Model
**Correct: c** — Simultaneous localization and mapping.

### Case study
**Prompt:** A robot estimates its position with x̂ = 8 m and P = 3 m². The model adds Q = 1 m², and a sensor measures z = 9 m with R = 4 m². Calculate the new estimate and its uncertainty. What sensors would you use for outdoors and indoors?
**Solution:**
- Prediction: **P⁻ = 3 + 1 = 4**; x̂⁻ = 8
- **K = 4 / (4 + 4) = 0.5**
- **x̂ = 8 + 0.5·(9 − 8) = 8.5 m**
- **P = (1 − 0.5)·4 = 2 m²**
- Outdoors: **GPS + IMU**; interiors: **LIDAR + IMU** (SLAM)

### Exam summary
- **LIDAR**, **cameras**, **IMU**, **GPS**: none are perfect
- Stereo: **Z = f·B/d**
- **Kalman**: prediction + correction with **K = P⁻/(P⁻+R)**
- **SLAM**: map and locate at the same time
- **Loop closure** reduces error
> Narration: Takeaway to the exam: LIDAR, cameras, I M U and G P S have advantages and limits. Stereo depth is focal by baseline between disparity. The Kalman filter predicts and corrects with the gain P minus between P minus plus R. S L A M maps and localizes at the same time, and loop closure reduces the error.

## 07 - Computer vision and AI applied to robotics
*Spec:* `specs/Robotics and Process Automation - 07 - Computer vision and AI applied to robotics.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Computer vision and AI applied to robotics
*OpenCV, object detection, neural networks and Q-learning*
<sub>Robotics and Process Automation · Topic 7</sub>
> Narration: In this video we see the fundamentals of image processing with OpenCV, an object detection pipeline, and artificial intelligence applied to robotics: supervised learning, neural networks and Q learning.

### Image processing
| stage | Technique | Result |
|---|---|---|
| Filtered | Average, Gaussian, median | Reduce noise |
| borders | Sobel, Canny | Outlines of objects |
| Segmentation | Threshold, color HSV, Otsu | Separate object and background |
| Characteristics | Corners (Harris), ORB, SIFT | Points to recognize and follow |

*Note:* An image is an array of pixels; filters are convolutions with a kernel
> Narration: An image is an array of pixels, and filters are convolutions with a kernel. Filtering reduces noise, with average, Gaussian or median. Edges are detected with Sobel or Canny. Segmentation separates the object from the background with thresholds, color in H S V or Otsu. And features, such as Harris corners, O R B or S I F T, give points for recognizing and tracking objects.

### Object detection pipeline with OpenCV
1. **Capture the frame from the camera**
2. **Preprocess: gray + blur**
3. **Segment: threshold or edges (Canny)**
4. **Find contours and filter by area**
5. **Draw box and send position to control**
> Narration: The simple detection pipeline with OpenCV captures a frame from the camera, preprocesses it to grayscale with blur, segments it with threshold or Canny edges, finds contours and filters by area, and finally draws a box and sends the position of the object to the control system.

### Example: 3×3 averaging filter
| pixel neighborhood | Calculation | Result |
|---|---|---|
| 10  20  30 / 40  50  60 / 70  80  90 | (10+20+…+90) / 9 | New center pixel = 50 |
| average core | Each weight = 1/9 | Softens the image |
| Sobel nucleus (horizontal) | [−1 0 1; −2 0 2; −1 0 1] | Highlight vertical edges |

*Note:* Convolution: slides the kernel over the entire image
> Narration: With a three by three neighborhood with values from ten to ninety, the averaging filter calculates the sum over nine and gives fifty as the new center pixel. Each core weight is one-ninth, and softens the image. The horizontal Sobel kernel has minus one, zero and one, with double weights at the center, and highlights vertical edges. Convolution slides the kernel over the entire image.

### Machine learning
**Supervised**
- Data **with labels**
- Learn input → output
- Ex: **classify** objects, regression
- Neural networks (CNN)
**Unsupervised**
- Data **without labels**
- Busca **estructura**
- Ex: **clustering** (k-means), dimension reduction
- Useful for exploring sensor data
> Narration: Supervised learning uses labeled data and learns the relationship between input and output, for example to classify objects, with convolutional neural networks. Unsupervised uses unlabeled data and looks for structure, such as k-means clustering. It is useful for exploring sensor data.

### AI in robotics: Q-learning (reinforcement)
- Q update: `Q(s,a) ← Q(s,a) + α·[ r + γ·max Q(s′,a′) − Q(s,a) ]` — α: learning rate · γ: discount factor · r: reward
- Numerical examples: `Q = 0.5 + 0.1·[1 + 0.9·2 − 0.5] = 0.73` — α = 0.1, γ = 0.9, r = 1, max Q′ = 2
- Frameworks: `TensorFlow · PyTorch · scikit-learn · OpenCV` — Applications: autonomous navigation, intelligent control, pattern recognition
> Narration: In Q learning, the Q value of a state and action is updated by adding alpha times the reward plus gamma times the next best Q, minus the current Q. With alpha of zero point one, gamma of zero point nine, reward one and next best Q two, Q goes from zero point five to zero point seventy-three. It is implemented with frameworks such as TensorFlow and PyTorch, and is used for autonomous navigation, intelligent control and pattern recognition.

### Quiz: What technique detects edges in an image?
- a) Average
- b) Sobel
- c) Binary threshold
- d) Color histogram
**Correct: b** — Sobel (and Canny) detect edges.

### Quiz: Q-learning is an example of learning:
- a) Supervised
- b) Unsupervised
- c) By clustering
- d) For reinforcement
**Correct: d** — Learn from rewards for interaction with the environment.

### Quiz: OpenCV is:
- a) A computer vision library
- b) One type of sensor
- c) To PLC controller
- d) An industrial protocol
**Correct: a** — OpenCV is the most used computer vision library.

### Case study
**Prompt:** A sorting robot must detect red pieces on a belt and move toward them. Describe a pipeline with OpenCV and calculate the Q-learning update with Q = 1.0, α = 0.2, γ = 0.8, r = 2 and max Q′ = 3.
**Solution:**
- Capture frame → convert to **HSV** and blur
- **Segment red** with color threshold (inRange)
- Find **contours**, filter by area, calculate **centroid**
- Send the centroid to **control** to orient the robot
- **Q = 1.0 + 0.2·[2 + 0.8·3 − 1.0] = 1.0 + 0.2·3.4 = 1.68**

### Exam summary
- Image = **array**; filters = **convolution**
- **Sobel/Canny** edges · **threshold/HSV** segmentation
- Pipeline: **capture → preprocess → segment → contours**
- **Supervised** (tags) vs **unsupervised**
- **Q-learning**: reinforcement with **Q ← Q + α[r + γ·maxQ′ − Q]**
> Narration: Takeaway to the exam: an image is a matrix and filters are convolutions. Sobel and Canny detect edges, and threshold or color H S V segment. The pipeline is to capture, preprocess, segment and find contours. Supervised learning uses labels and unsupervised learning does not. And Q learning is reinforcement learning with the Q update rule.

## 08 - Industrial automation- PLC, SCADA, IIoT and cobots
*Spec:* `specs/Robotics and Process Automation - 08 - Industrial automation- PLC, SCADA, IIoT and cobots.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Industrial automation: PLC, SCADA, IIoT and cobots
*Plant control, connectivity and security*
<sub>Robotics and Process Automation · Topic 8</sub>
> Narration: In this video we see industrial automation: the P L C and its scan cycle, the SCADA system, the industrial internet of things, cybersecurity, and collaborative robots with their safety standards.

### Scan cycle of a PLC
**Read entries → Run program → Write outputs → Communication**
- **Read entries**: Sensors
- **Run program**: logical
- **Write outputs**: actuators
- **Communication**: and diagnosis
*The cycle repeats itself continually; scan time is usually a few milliseconds*
> Narration: The P L C executes a scan cycle continuously. It first reads the inputs from the sensors, then executes the logic program, then writes the outputs to the actuators, and finally handles communication and diagnostics. The scan time is usually a few milliseconds.

### IEC 61131-3 programming languages
| Language | guy | Typical use |
|---|---|---|
| Ladder (LD) | Graphic, ladder diagram type | Discrete control logic |
| Block Diagram (FBD) | Graphic, connected blocks | Continuous control, PID |
| Structured Text (ST) | Text, Pascal type | Algorithms and calculations |
| SFC | Steps and transitions chart | Sequences and processes by stages |

*Note:* There is also the Instruction List (IL), now deprecated
> Narration: The I E C six one one three one three standard defines the programming languages of a P L C. Ladder is graphical, like a ladder diagram, and is used for discrete logic. The functional block diagram is for continuous control, like P I D. Structured text, similar to Pascal, is for algorithms. And the S F C describes sequences by stages and transitions. There is also the list of instructions, now obsolete.

### Ladder example: starting and stopping a motor (self-hold)
- **Start**: contact normally **open** (NO)
- **Stop**: Normally **closed** (NC) contact, in series
- **Seal contact** of the motor in **parallel** with Start
- The motor **coil** energizes and **maintains** itself
- Pressing **Stop** opens the circuit and turns off
> Narration: In a ladder motor start and stop, the Start button is a normally open contact and the Stop is a normally closed contact, in series. A signal contact from the engine itself goes in parallel with Start. When you press Start, the coil is energized and remains on its own, by self-retention. Pressing Stop opens the circuit and the motor turns off.

### Automation levels (pyramid)
| level | Teams | function |
|---|---|---|
| field | Sensors and actuators | Measure and act on the process |
| Control | PLC and RTU | Run logic in real time |
| Supervision | SCADA and HMI | Monitor, alarms, history |
| Company | MES and ERP | Production, quality and business |

*Note:* SCADA: Supervisory Control And Data Acquisition · HMI: human-machine interface
> Narration: Automation is organized in levels. In the field are the sensors and actuators. At the control level, the P L C and R T U execute the logic in real time. In supervision, the S C A D A and the H M I allow monitoring, viewing alarms and history. And at the company level, M E S and E R P systems manage production, quality and business. S C A D A stands for supervisory control and data acquisition.

### IIoT and industrial cybersecurity
- **IIoT**: sensors and machines connected to **edge and cloud**
- Protocols: **Modbus**, **Profinet**, **OPC UA**, **MQTT** (lightweight publish/subscribe)
- More connectivity → **more attack surface**
- Cybersecurity standard: **IEC 62443**
- Defense: **segmentation** (Purdue model), **DMZ**, patching, access control
> Narration: The industrial internet of things connects sensors and machines to the edge and cloud, using protocols such as Modbus, Profinet, O P C U A and M Q T T, a lightweight publish-subscribe protocol. More connectivity means more attack surface. The industrial cybersecurity standard is the I E C sixty-two four four three. Defense includes segmentation based on the Purdue model, demilitarized zones, patching, and access control.

### Collaborative robots (cobots): ISO 10218 and ISO/TS 15066
| Collaboration mode | Idea |
|---|---|
| Safety Monitored Shutdown | The robot stops if a person enters; resumes on exit |
| manual guidance | The person moves the robot with his hand |
| Speed and separation monitoring | Reduce speed based on distance from the person |
| Power and force limitation | Contact permitted with forces below pain/injury limits |

*Note:* Before you operate: risk analysis and validation of the collaborative cell
> Narration: Cobots share space with people and are governed by I S O ten thousand eighteen and I S O T S fifteen thousand sixty-six standards. There are four collaboration modes: monitored safety stop, where the robot stops if a person enters; manual guidance, where the person moves the robot; speed and separation monitoring, which reduces speed based on distance; and power and force limitation, which allows contact with forces below injury limits. Before surgery, a risk analysis and validation of the cell is carried out.

### Quiz: The correct order of the scan cycle of a PLC is:
- a) Write outputs → execute → read inputs
- b) Execute → read inputs → write outputs
- c) Read input → run program → write output
- d) Read outputs → write inputs → execute
**Correct: c** — First the inputs are read, then the logic is executed and at the end the outputs are written.

### Quiz: Which lightweight publish/subscribe protocol is widely used in IIoT?
- a) MQTT
- b) HTTP/FTP
- c) USB
- d) HDMI
**Correct: a** — MQTT is the typical lightweight IIoT publish/subscribe protocol.

### Quiz: The cybersecurity standard for industrial automation systems is:
- a) ISO 9001
- b) IEC 61131
- c) ISO 14001
- d) IEC 62443
**Correct: d** — IEC 62443 defines cybersecurity of industrial control systems.

### Case study
**Prompt:** In a collaborative cell, a person approaches at 1.6 m/s and the cobot moves at 0.25 m/s. The reaction time plus braking time is 0.3 s. Calculates the minimum protection distance (without additional margins). Also, indicate which contacts you would use on the ladder to start and stop a motor.
**Solution:**
- Distance ≈ **(v_person + v_robot) · (T_reaction + T_braking)**
- = (1.6 + 0.25) · 0.3 = **0.555 m** (plus safety margins)
- Applied mode: **speed and separation monitoring**
- Ladder: **Start NO** in parallel with **seal contact**, in series with **Stop NC**
- The motor **coil** maintains the circuit by self-locking

### Exam summary
- **PLC scan**: read → execute → write
- **IEC 61131-3**: LD, FBD, ST, SFC
- **SCADA/HMI** monitor; **PLC/RTU** control
- **IIoT**: OPC UA, MQTT · cybersecurity **IEC 62443**
- **Cobots**: ISO 10218 / ISO/TS 15066, 4 modes
> Narration: Takeaway to the exam: The P L C reads inputs, executes the program, and writes outputs. The I E C standard six one one three one three defines the ladder, blocks, structured text and S F C languages. The S C A D A and the H M I supervise, and the P L C and R T U control. In IIoT, O P C U A and M Q T T are used, cybersecurity with according to the I E C sixty-two four four three. And the cobots follow the I S O ten thousand eighteen and the I S O T S fifteen thousand sixty-six, with four collaboration modes.

