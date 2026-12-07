<!-- hash: 15ec73084d6e -->
# Robotics and Process Automation — summary for the MVP

## 01 - Homogeneous transformations and forward kinematics (DH)
(source: general knowledge)

**Key concepts**
- 2D rotation `R(θ) = [[cosθ, −sinθ], [sinθ, cosθ]]`; 3D `R_z(θ)` with 1 on the diagonal; `R⁻¹ = Rᵀ`, `det(R) = +1`.
- Homogeneous transformation `T = [[R, p], [0 0 0, 1]]`; `x′ = R·x + p`; chain `T₀ₙ = T₀₁·T₁₂·…` (non-commutative).
- DH: θ (rotation about z), d (translation along z), a (length along x), α (twist about x); revolute → θ variable, prismatic → d variable.
- `A_i = Rot_z(θ)·Trans_z(d)·Trans_x(a)·Rot_x(α)`; `T₀ₙ = A₁·…·Aₙ`.
- 2R arm: `x = l₁cosθ₁ + l₂cos(θ₁+θ₂)`, `y = l₁sinθ₁ + l₂sin(θ₁+θ₂)`, `φ = θ₁+θ₂`; l₁ = 1, l₂ = 0.5, 30°/60° → (0.866, 1.0), φ = 90°.

**Rules applicable to a software product**
- If the software composes transformations, multiply them in the defined order (the product is not commutative) and test it.
- Verify that rotation matrices satisfy `det = +1` and `R⁻¹ = Rᵀ` within a tolerance.

**Suggested artifacts**
- DH table (θ, d, a, α) per link; computation of the end-effector pose; test with the case (1,0,0) → (2,2,0).

## 02 - Inverse kinematics, the Jacobian and mobile robots
(source: general knowledge)

**Key concepts**
- Forward: unique solution. Inverse: several solutions or none; analytical and numerical methods.
- 2R: `cosθ₂ = (x²+y²−l₁²−l₂²)/(2l₁l₂)` reachable if −1 ≤ cosθ₂ ≤ 1; `θ₁ = atan2(y,x) − atan2(l₂sinθ₂, l₁+l₂cosθ₂)`; elbow down/up; workspace `|l₁−l₂| ≤ √(x²+y²) ≤ l₁+l₂`.
- Jacobian `v = J(q)·q̇`; `det J = l₁l₂sinθ₂`; singular at θ₂ = 0 or π.
- Differential drive: `v = (v_R+v_L)/2`, `ω = (v_R−v_L)/L`; 0.6/0.4/0.5 → 0.5 m/s, 0.4 rad/s; radius `R = v/ω`.
- Holonomic (omnidirectional, mecanum) vs. non-holonomic (differential, car).

**Rules applicable to a software product**
- Before solving an inverse problem, verify that the target is inside the workspace; if not, return "no solution" explicitly.
- Return all valid solutions (elbow up and down) and document the selection criterion.
- Detect singularities (`det J = 0`) and avoid or report them.

**Suggested artifacts**
- Inverse kinematics computation for (1,1) with l₁ = l₂ = 1 (θ = 0°/90° and 90°/−90°) as a test case.

## 03 - Embedded systems and control fundamentals
(source: general knowledge)

**Key concepts**
- Platforms: microcontroller (Arduino, STM32, ESP32), PLC (24 V I/O, ladder), FPGA (reconfigurable logic, parallel).
- Open loop (does not measure the output, sensitive to disturbances) vs. closed loop (`e = r − y`, corrects disturbances, risk of instability).
- `G(s) = Y/U`; series `G₁·G₂`; parallel `G₁+G₂`; closed loop `T = G/(1+GH)`; unity `G/(1+G)`.
- Motor `10/(s+2)` → closed loop `10/(s+12)`, τ ≈ 0.083 s, gain 0.83, step error `1/(1+K_p)` ≈ 0.17.
- Position control: encoder → error → law (P: `u = K·e`) → PWM → repeat at a fixed sampling period.

**Rules applicable to a software product**
- Implement the control loops with a fixed sampling period.
- Use feedback (measure the output and compare it with the reference) when there are disturbances.

**Suggested artifacts**
- Block diagram of the loop; computation of T(s), τ and steady-state error.

## 04 - Robot dynamics and PID control
(source: general knowledge)

**Key concepts**
- `L = K − P`; Euler–Lagrange `d/dt(∂L/∂q̇) − ∂L/∂q = τ`; `M(q)q̈ + C(q,q̇)q̇ + g(q) = τ`.
- PID `u = K_p e + K_i ∫e + K_d de/dt`; `K_i = K_p/T_i`, `K_d = K_p·T_d`; `C(s) = K_p + K_i/s + K_d s`.
- K_p ↑ response speed (overshoot); K_i ↑ eliminates steady-state error (windup); K_d ↑ damps (amplifies noise).
- Ziegler–Nichols: P `0.5K_u`; PI `0.45K_u`, `T_u/1.2`; PID `0.6K_u`, `T_u/2`, `T_u/8`. Ex.: K_u = 10, T_u = 2 → K_p = 6, K_i = 6, K_d = 1.5.
- Manipulator: model → compensate gravity `τ = g(q) + u` → PID/PD → tune → simulate (MATLAB/Simulink or Python).

**Rules applicable to a software product**
- If the software implements a PID, include anti-windup protection for the integral and filtering of the derivative term.
- Simulate and validate the controller before deploying it.
- Parameterize the gains (K_p, K_i, K_d) as configuration, not as constants in code.

**Suggested artifacts**
- Ziegler–Nichols tuning table and gain computation; response simulation.

## 05 - Robust and adaptive control, and path planning
(source: general knowledge)

**Key concepts**
- Robust: fixed controller for an uncertainty band, worst case (sliding modes, H∞); it can be conservative.
- Adaptive: adjusts parameters online (MRAC, MIT rule `dθ/dt = −γ·e·y_m`, `e = y − y_m`).
- RRT: sample q_rand → q_near → advance δ → add if there is no collision → repeat; efficient in high dimensions, not optimal.
- PRM: learning (graph) + query (A* or Dijkstra); many queries, static environment. RRT*/PRM* asymptotically optimal; both probabilistically complete.
- Ex.: q_near (2,0), q_rand (2,4), δ = 0.5 → q_new (2, 0.5).

**Rules applicable to a software product**
- For routes on static maps with many queries, precompute a graph and query it with A* or Dijkstra.
- For changing environments or one-off queries, use sampling-based planning (RRT).
- Check for collisions on each segment before accepting it into the route.
- Combine global planning with local control.

**Suggested artifacts**
- RRT vs. PRM comparison table; computation of q_new.

## 06 - Advanced sensors and sensor fusion (Kalman, SLAM)
(source: general knowledge)

**Key concepts**
- LIDAR (accurate, expensive), RGB camera (no depth), stereo (calibration), IMU (drift), GPS (outdoors only, error of meters).
- Stereo `Z = f·B/d`; 700·0.12/20 = 4.2 m.
- 1D Kalman: `P⁻ = P + Q`; `K = P⁻/(P⁻+R)`; `x̂ = x̂⁻ + K(z − x̂⁻)`; `P = (1−K)P⁻`; ex. 10, P = 4, Q = 1, R = 5, z = 12 → 11, P = 2.5. Large R → K → 0.
- SLAM: map and localize at the same time; EKF-SLAM, FastSLAM, graph-SLAM; loop closure reduces error; ROS: gmapping, Cartographer.

**Rules applicable to a software product**
- Combine noisy data sources by weighting them by their uncertainty (Kalman filter) instead of trusting a single one.
- Model and store uncertainty together with each estimate.
- Use GPS + IMU outdoors and LIDAR + IMU indoors.

**Suggested artifacts**
- Step-by-step Kalman filter computation table; sensor comparison table.

## 07 - Computer vision and AI applied to robotics
(source: general knowledge)

**Key concepts**
- Image = matrix of pixels; filters = convolution with a kernel. Filtering (average, Gaussian, median), edges (Sobel, Canny), segmentation (threshold, HSV, Otsu), features (Harris, ORB, SIFT).
- OpenCV pipeline: capture → gray + blur → threshold or Canny → contours filtered by area → box and position to the controller.
- 3×3 average (10…90) → 50; horizontal Sobel `[−1 0 1; −2 0 2; −1 0 1]`.
- Supervised (labels, CNN) vs. unsupervised (k-means).
- Q-learning `Q ← Q + α[r + γ·maxQ′ − Q]`; 0.5 → 0.73; 1.0 → 1.68. Frameworks: TensorFlow, PyTorch, scikit-learn, OpenCV.

**Rules applicable to a software product**
- Structure detection as a pipeline of separate stages (capture, preprocessing, segmentation, contours, output) so each one can be tested.
- Filter detections by an explicit, configurable area threshold.
- Use supervised learning only with labeled data.

**Suggested artifacts**
- Pipeline diagram; 3×3 convolution computation; Q-update computation.

## 08 - Industrial automation: PLC, SCADA, IIoT and cobots
(source: general knowledge)

**Key concepts**
- Scan cycle: read inputs → execute the program → write outputs → communication and diagnostics (a few ms).
- IEC 61131-3: Ladder (LD), FBD, Structured Text (ST), SFC; IL deprecated.
- Start/stop ladder: Start NO in parallel with a seal-in contact, in series with Stop NC; self-holding.
- Pyramid: field (sensors/actuators) → control (PLC, RTU) → supervision (SCADA, HMI: alarms, history) → enterprise (MES, ERP).
- IIoT: edge and cloud; Modbus, Profinet, OPC UA, MQTT (publish/subscribe); larger attack surface; IEC 62443; segmentation (Purdue model), DMZ, patches, access control.
- Cobots: ISO 10218, ISO/TS 15066; monitored stop, manual guidance, speed and separation monitoring, power and force limiting; prior risk assessment. Distance ≈ (v_person + v_robot)·(T_reaction + T_braking) = 0.555 m.

**Rules applicable to a software product**
- If the product integrates industrial or IoT equipment, use MQTT or OPC UA and segment the network (DMZ between plant and cloud).
- Apply IEC 62443: access control, patches and segmentation for every component connected to industrial control.
- Separate the levels: supervision/business software (SCADA, MES, ERP) does not execute the real-time control logic.
- Record alarms and history in the supervision layer.
- Require a risk assessment before operating any function that acts physically near people.

**Suggested artifacts**
- Automation pyramid diagram; ladder diagram; protective distance computation.

## Application to the MVP
The course is mainly about hardware and physical control; it applies to a software MVP only if it integrates devices, IoT, routes or vision. The transferable rules are:
1. Segment the network and apply access control and patches to every connected component (IEC 62443, DMZ) (video 08).
2. Use MQTT (publish/subscribe) or OPC UA to integrate devices/IoT (video 08).
3. Separate supervision (alarms, history, HMI) from the real-time control logic (video 08).
4. For routes: precomputed graph + A*/Dijkstra on static maps; RRT in changing environments; verify collisions segment by segment (video 05).
5. Fuse noisy data sources by weighting them by uncertainty (Kalman) and store the uncertainty with each estimate (video 06).
6. Structure computer vision as a pipeline of stages that can be tested separately, with configurable thresholds (video 07).
7. Run control loops with a fixed sampling period, configurable gains, anti-windup, and simulate before deploying (videos 03–04).
8. Validate geometric inputs (workspace, singularities) and return "no solution" explicitly (video 02).
