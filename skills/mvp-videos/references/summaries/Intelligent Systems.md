<!-- hash: faac7720a949 -->
# Intelligent Systems — summary

All the videos in this course were put together from the syllabus and general knowledge, with no class slides (see INDICE.md).

## 01 - Intelligent systems: classification and knowledge representation (source: general knowledge)
**Key concepts**
- An intelligent system learns, reasons, adapts, handles uncertainty and solves problems where traditional methods do not deliver results in reasonable time.
- Types: symbolic (rules, expert systems), connectionist (neural networks, SVM), evolutionary (selection, crossover, mutation), fuzzy (truth 0–1), hybrid (neuro-fuzzy).
- Representation: production rules (IF–THEN), propositional and first-order logic, semantic networks, frames with inheritance, ontologies. A good representation is expressive, inferable, efficient and maintainable.
- Rule-based system: rule base + working memory + inference engine + explanation module + interface.
- Forward chaining (data-driven: monitoring, diagnosis) vs backward chaining (goal-driven: verify a conclusion, ask only what is necessary).

**Rules for the product**
- If the product applies automatic business rules, separate them into a declarative rule base (IF–THEN) distinct from the engine that evaluates them.
- Every automatic rule-based decision includes an explanation of which rules fired.
- Use forward chaining for alerts/monitoring and backward chaining to validate a specific hypothesis.

**Artifacts**
- Architecture diagram of the rule-based system.
- Inference trace (like the R1–R3 case with facts A, B, E → F).

## 02 - Support vector machines (SVM) (source: general knowledge)
**Key concepts**
- Primal: min ½‖w‖² s.t. yᵢ(wᵀxᵢ + b) ≥ 1; margin = 2/‖w‖.
- Dual: max Σαᵢ − ½ΣΣαᵢαⱼyᵢyⱼ(xᵢᵀxⱼ), αᵢ ≥ 0, Σαᵢyᵢ = 0; w = Σαᵢyᵢxᵢ; support vectors with αᵢ > 0.
- 1D example (x=1 → −1, x=3 → +1): w = 1, α = 0.5, b = −2, boundary x = 2, margin 2.
- Soft margin: min ½‖w‖² + CΣξᵢ (hinge); large C = narrow margin/overfitting.
- Kernels: polynomial (xᵀz + c)^d; RBF exp(−γ‖x − z‖²), large γ = local boundary. C, γ and kernel by cross-validation (grid search).
- Multiclass: OvR k classifiers; OvO k(k−1)/2 with voting (k=4 → 4/6; k=5 → 5/10).

**Rules for the product**
- Hyperparameters of any classification model (C, γ, kernel) chosen by cross-validation, not by hand.
- Document the multiclass strategy used and the resulting number of classifiers.

**Artifacts**
- Grid search table with cross-validation metrics.
- Calculation of the number of OvR/OvO classifiers.

## 03 - Boltzmann machine and energy-based models (source: general knowledge)
**Key concepts**
- E(s) = −Σwᵢⱼsᵢsⱼ − Σbᵢsᵢ; P(s) = e^(−E/T)/Z, Z partition function; P(sᵢ=1) = σ(ΔEᵢ/T).
- Temperature (ΔE = 2): T→∞ → 0.5; T=2 → 0.731; T=1 → 0.881; T→0 → deterministic. Simulated annealing: high T and cool down.
- Hopfield (deterministic, associative memory, local minima) vs Boltzmann/RBM (stochastic, visible and hidden; bipartite RBM with no intra-layer connections).
- RBM: E(v,h) = −aᵀv − bᵀh − vᵀWh; P(hⱼ=1|v) = σ(bⱼ + ΣvᵢWᵢⱼ); block Gibbs sampling.
- CD-1: ΔW = ε(⟨vhᵀ⟩data − ⟨v′h′ᵀ⟩recon); stacking RBMs → DBN.

**Rules for the product**
- It does not apply directly to a general software product; only if generative models or stochastic optimization are implemented, document the temperature parameter and its cooling schedule.

**Artifacts**
- Table of activation probability vs temperature.
- Calculation of Z and joint probabilities of a small RBM.

## 04 - Entropy, cross-entropy and cross-correlation (source: general knowledge)
**Key concepts**
- H(X) = −Σp log₂p (bits); 0 ≤ H ≤ log₂n; I(x) = −log₂p(x). Examples: (0.5,0.25,0.25) = 1.5; uniform over 4 = 2; fair coin = 1; (0.9,0.1) ≈ 0.469.
- H(p,q) = −Σp log₂q; D_KL(p‖q) = H(p,q) − H(p) ≥ 0, = 0 only if p = q, not symmetric.
- Classification loss = cross-entropy (−Σyₖ log qₖ); minimizing it ≡ minimizing KL ≡ maximum likelihood.
- Cross-correlation r_xy[k] = Σx[n]y[n+k]; delay = argmax; in a CNN "convolution" is cross-correlation.

**Rules for the product**
- If the product includes a classifier, use cross-entropy as the loss and report calibration (e.g. KL between the true and predicted distribution).
- To align signals or series with a time offset, estimate the delay from the peak of the cross-correlation.

**Artifacts**
- Calculation of H, H(p,q) and D_KL to validate a model's calibration.
- Correlation-by-delay table.

## 05 - Recurrent networks: prediction and text generation (source: general knowledge)
**Key concepts**
- RNN: hₜ = tanh(Wₓxₜ + W_hhₜ₋₁ + b), shared weights; BPTT.
- Gradient vanishes (0.8^50 ≈ 1.4·10⁻⁵) or explodes (1.2^50 ≈ 9100). Solutions: LSTM/GRU, gradient clipping, ReLU, residual connections, transformers.
- LSTM: gates f, i, o; cₜ = fₜ⊙cₜ₋₁ + iₜ⊙gₜ; hₜ = oₜ⊙tanh(cₜ). GRU: 2 gates.
- Time series: window → next, MSE. Text: softmax per token, cross-entropy, autoregressive generation.
- Temperature: pᵢ = exp(zᵢ/T)/Σexp(zⱼ/T); z=(2,1,0): T=0.5 → (0.867,0.117,0.016); T=1 → (0.665,0.245,0.090); T=2 → (0.506,0.307,0.186).

**Rules for the product**
- If the product generates text, temperature is a configurable parameter: low for precise answers, high for creative content.
- Forecasting models are trained on windows of past values and evaluated with MSE.
- Apply gradient clipping when training recurrent models.

**Artifacts**
- Step-by-step calculation of the hidden state.
- Table of probabilities by temperature.

## 06 - AI performance: MLPerf, GPU and energy (source: general knowledge)
**Key concepts**
- MLPerf (MLCommons): training (time-to-train), inference (latency, queries/s), power (energy per task, efficiency per W); fixed rules, models and data.
- CPU: few cores, latency, sequential logic. GPU: thousands of cores, matrix parallelism, bandwidth, tensor cores. TPU/NPU/ASIC.
- Metrics: throughput, latency (ms), time to target accuracy, efficiency (samples/s per W).
- Speedup S = T_base/T_new; Amdahl S = 1/[(1 − p) + p/s]; E = P·t; η = throughput/P; cost = E·rate.
- Example: GPU 400 W·2 h = 0.8 kWh (0.12 USD) vs CPU 200 W·20 h = 4 kWh (0.60 USD) at 0.15 USD/kWh. Amdahl p = 0.9, s = 10 → 5.26×.

**Rules for the product**
- Every inference feature declares measurable latency (ms) and throughput (queries/s) targets.
- Compare hardware/service options by total energy (P × t) and cost per task, not by instantaneous power.
- Before optimizing, estimate the maximum gain with Amdahl according to the accelerable fraction.

**Artifacts**
- Hardware comparison table: power, time, energy, cost, efficiency per W.
- Amdahl calculation of the proposed optimization.

## 07 - Generative adversarial networks (GAN) (source: general knowledge)
**Key concepts**
- Generator G(z), z ~ N(0, I); discriminator D(x) ∈ (0,1).
- V(D,G) = E[ln D(x)] + E[ln(1 − D(G(z)))]; min_G max_D V; D* = p_data/(p_data + p_g); equilibrium D = ½, V = −ln 4 ≈ −1.386.
- Alternating training (k steps of D per 1 of G); non-saturating loss −ln D(G(z)).
- Problems: mode collapse, instability, vanishing gradient, evaluation (FID, Inception Score). Improvements: WGAN, spectral normalization. Applications: StyleGAN, super-resolution, data augmentation, CycleGAN, cGAN.

**Rules for the product**
- If synthetic data is generated (e.g. data augmentation), evaluate its quality with a declared metric (FID) and watch for mode collapse (sample diversity).

**Artifacts**
- Calculation of V and D* for training states.

## 08 - Transformers and reinforcement learning (source: general knowledge)
**Key concepts**
- Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V; self-attention; multi-head; sin/cos positional encoding with 10000^(2i/d).
- Example d_k = 2: weights (0.670, 0.330), output (1.340, 1.320).
- BERT: encoder only, bidirectional, MLM, understanding. GPT: decoder only, causal, next token, generation. Original: encoder-decoder (translation).
- MDP (S, A, P, R, γ); return G = Σγᵗrₜ (r=(1,1,1), γ=0.9 → 2.71); policy π, V, Q.
- Bellman: Q* = R + γ max Q*(s′,a′). Q-learning: Q ← Q + α[r + γ max Q′ − Q] (off-policy, TD error). ε-greedy (ε = 0.1, 4 actions → 0.925 / 0.025).

**Rules for the product**
- Choose the architecture according to the task: encoder (BERT-like) for classification/extraction; decoder (GPT-like) for generation.
- If the product learns from rewards (e.g. recommendations), include explicit exploration (configurable ε) and record the cumulative reward.

**Artifacts**
- Calculation of attention weights for a small example.
- Table of Q updates and ε-greedy probabilities.

## Application to the MVP
The course is about AI fundamentals (models, formulas and numerical examples), not about building products; it applies to the MVP only if the MVP includes AI features or decision automation, and all its content is general knowledge, not class slides. In that case:
1. For automatic rule-based decisions, keep a declarative rule base separate from the engine, with an explanation of which rules fired.
2. Choose the approach by task: rules (symbolic) when the knowledge is explicit; a learned model (connectionist) when there is data; encoder to classify/extract, decoder to generate.
3. Declare measurable latency (ms) and throughput (queries/s) targets for each inference endpoint.
4. Compare compute cost by total energy and cost per task (E = P·t, cost = E·rate), and estimate with Amdahl before optimizing.
5. Hyperparameters by cross-validation, with cross-entropy loss for classifiers and calibration measurement.
6. Expose the generation temperature as a configurable parameter (low = precise, high = creative).
7. If there is reward learning, configurable ε exploration and recording of the cumulative reward.
