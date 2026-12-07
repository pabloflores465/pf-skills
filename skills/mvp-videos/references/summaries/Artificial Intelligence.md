<!-- hash: 55294e543387 -->
# Artificial Intelligence — summary

## 01 - Introduction to AI and search algorithms (source: general knowledge)
**Key concepts**
- 4 approaches (Russell & Norvig): thinking like a human (cognitive modeling), acting like a human (Turing test), thinking rationally (logic), acting rationally (rational agent, dominant: maximizes the expected result).
- Agent: environment → sensors → decides → actuators; function from percepts to actions; described with PEAS (performance measure, environment, actuators, sensors).
- Environment: fully/partially observable, deterministic/stochastic, episodic/sequential, static/dynamic, discrete/continuous (chess: observable, deterministic, sequential, static, discrete).
- BFS: complete, optimal if costs are equal, O(b^d) time and space (b = 10, d = 5 → ≈ 111 111 nodes). DFS: not complete or optimal, O(b^m) time, O(b·m) space. Uniform cost: complete and optimal.
- A*: f(n) = g(n) + h(n); optimal with admissible h (h ≤ h*; in graphs, consistent). h = 0 → uniform cost; g = 0 → greedy.
- Example: S→A 2, S→B 3, A→G 5, B→G 2, h(A) 4, h(B) 2 → A* gives S-B-G cost 5; BFS might give S-A-G cost 7.

**Rules applicable to a software product**
- For routes with different costs, use uniform cost or A* instead of BFS.
- In A* use only admissible heuristics (never overestimate) and, in graphs, consistent ones; document why they are.
- Use DFS when memory is the constraint and optimality is not required, with cycle control.
- Describe any agent in the product with PEAS and classify its environment with the 5 properties.

**Suggested artifacts**
- PEAS table; comparative table of search algorithms; A* expansion trace with f = g + h; BFS node count.

## 02 - Least squares and linear-polynomial regression (source: general knowledge)
**Key concepts**
- ŷ = w₀ + w₁x = Xw; J(w) = Σ(y − ŷ)² = ‖y − Xw‖²; normal equations w = (XᵀX)⁻¹Xᵀy if XᵀX is invertible.
- w₁ = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²; w₀ = ȳ − w₁x̄ (passes through (x̄, ȳ)); R² = 1 − SSE/SST.
- Example x = 1..4, y = 2, 3, 5, 6: ŷ = 0.5 + 1.4x; ŷ(5) = 7.5; SSE = 0.20, SST = 10, R² = 0.98.
- Polynomial: linear in w with features [1, x, x², …]; low degree → underfitting (bias), high → overfitting (variance); d = n − 1 interpolates but generalizes poorly; choose the degree with validation or regularization.

**Rules applicable to a software product**
- Report R² (and SSE) for every regression model that is deployed.
- Choose the polynomial degree with validation or regularization, never by training fit alone.
- Verify that XᵀX is invertible before using the closed-form solution.
- Test the implementation with the course case (w₀ = 0.5, w₁ = 1.4, R² = 0.98).

**Suggested artifacts**
- Step-by-step calculation table; calculation of residuals, SSE and R²; fit plot by degree.

## 03 - Regularization (Tikhonov - Ridge, Lasso) (source: general knowledge)
**Key concepts**
- Reasons: overfitting, multicollinearity (XᵀX nearly singular), ill-conditioning; more bias is accepted for less variance.
- Ridge (L2): J = ‖y − Xw‖² + λ‖w‖²; w = (XᵀX + λI)⁻¹Xᵀy (invertible if λ > 0); λ = 0 → OLS; λ → ∞ → w → 0; almost never exactly 0.
- Lasso (L1): J = ½‖y − Xw‖² + λΣ|wⱼ|; no closed-form solution; weights exactly 0 → variable selection.
- Elastic Net: λ₁‖w‖₁ + λ₂‖w‖².
- Ridge is better with many correlated variables; Lasso with few important ones. Do not penalize w₀; standardize variables.
- Example Sxy = 7, Sxx = 5: Ridge w = 7/(5 + λ) (λ = 5 → 0.70); Lasso w = max(7 − λ, 0)/5 (λ = 5 → 0.40; λ = 8 → 0).

**Rules applicable to a software product**
- Standardize the variables before applying Ridge or Lasso and exclude the intercept from the penalty.
- Use Ridge (or Elastic Net) with correlated variables and Lasso when variable selection or interpretation is required.
- Expose λ as a configurable hyperparameter and choose it by validation.

**Suggested artifacts**
- Table of weights vs λ for Ridge and Lasso; comparative Ridge/Lasso table.

## 04 - Logistic regression, likelihood and classification (source: general knowledge)
**Key concepts**
- σ(z) = 1/(1 + e^(−z)) ∈ (0, 1), σ(0) = 0.5; P(y = 1|x) = σ(wᵀx); boundary wᵀx = 0; threshold 0.5 adjustable; odds = e^z.
- L(w) = Π pᵢ^yᵢ(1 − pᵢ)^(1−yᵢ); cross-entropy J = −Σ[y ln p + (1 − y) ln(1 − p)]; ∇J = Xᵀ(p − y); w ← w − α·Xᵀ(p − y) (no closed-form solution).
- Example z = x − 4: x = 3 → 0.269; x = 5 → 0.731; x = 7 → 0.953. Losses: 0.31 (correct), 1.31 (confident error), 3.00 (p = 0.05 with y = 1).
- Metrics: accuracy (TP + TN)/total; precision TP/(TP + FP); recall TP/(TP + FN); F1 = 2PR/(P + R). TP 40, FP 10, FN 20, TN 130 → 0.85, 0.80, 0.67, 0.73.
- With imbalanced classes, accuracy is misleading.

**Rules applicable to a software product**
- Report precision, recall and F1 (not just accuracy) for every classifier, especially with imbalanced classes.
- Make the decision threshold configurable, with 0.5 as the default value.
- Test the metrics with the course matrix (0.85 / 0.80 / 0.67 / 0.73).

**Suggested artifacts**
- Confusion matrix and metrics table; probability table by x; loss calculation.

## 05 - Support vector machines (SVM) (source: general knowledge)
**Key concepts**
- f(x) = wᵀx + b; ŷ = sign(f); margin = 2/‖w‖; min ½‖w‖² s.t. yᵢ(wᵀxᵢ + b) ≥ 1.
- Support vectors: points with yᵢf(xᵢ) = 1; only they define the hyperplane; in the dual, αᵢ > 0.
- Soft margin: min ½‖w‖² + CΣξᵢ; hinge ξ = max(0, 1 − y f(x)); ξ > 1 → misclassified. Large C → narrow margin (overfitting); small C → wide margin (underfitting).
- Kernels: linear xᵀz; polynomial (xᵀz + c)^d; RBF exp(−γ‖x − z‖²) (x = (0,0), z = (1,0), γ = 1 → 0.37).
- Example w = (1, 1), b = −3: (2, 2) and (1, 1) support vectors; margin ≈ 1.414; distance = |f|/‖w‖; (2, 0.5) with y = +1 → ξ = 1.5.

**Rules applicable to a software product**
- Treat C (and γ in RBF) as hyperparameters tuned by validation, watching for overfitting with large C.
- Use a linear kernel if the data are linearly separable and RBF/polynomial only if they are not.

**Suggested artifacts**
- Table of point classification with f(x); margin and slack calculation; kernel table.

## 06 - Bayesian networks and probabilistic inference (source: general knowledge)
**Key concepts**
- Bayes: P(A|B) = P(B|A)P(A)/P(B); total probability; chain rule.
- Bayesian network: DAG + CPT per node; P(x₁..xₙ) = Π P(xᵢ|parents); independent of non-descendants given the parents; O(n·2^k) parameters instead of 2ⁿ.
- Structures: chain and fork (observing Y blocks); collider (observing Y makes X and Z dependent: explaining away).
- Burglary/earthquake/alarm example: P(B) 0.01, P(E) 0.02, P(A|B,E) 0.95, P(A|B,¬E) 0.94, P(A|¬B,E) 0.29, P(A|¬B,¬E) 0.001 → P(A) = 0.016114; P(B|A) ≈ 0.583; P(B|A,E) ≈ 0.032.
- Inference by enumeration and normalization.

**Rules applicable to a software product**
- Model probabilistic dependencies as a directed acyclic graph; validate that there are no cycles.
- Ensure that each CPT sums to 1 for every combination of parents.
- Test the inference with the course case (P(B|A) ≈ 0.583; P(B|A,E) ≈ 0.032).

**Suggested artifacts**
- DAG diagram with CPT; inference-by-enumeration table.

## 07 - Neural networks, cross-entropy and deep learning (source: general knowledge)
**Key concepts**
- Neuron: z = wᵀx + b, a = f(z); without a nonlinear activation, several layers are equivalent to one. MLP: a⁽ˡ⁾ = f(W⁽ˡ⁾a⁽ˡ⁻¹⁾ + b⁽ˡ⁾).
- Activations: sigmoid (0, 1) binary output; tanh (−1, 1); ReLU max(0, z) the most used in hidden layers (avoids vanishing gradient); softmax (sums to 1) multiclass.
- Entropy H(p) = −Σ p log₂ p (fair coin 1 bit; (0.9, 0.1) ≈ 0.469 bits); cross-entropy H(p, q) = −Σ p log q; one-hot → −log q(correct); H(p, q) ≥ H(p), difference = KL.
- Training: forward → loss → backpropagation (chain rule) → w ← w − α∂L/∂w → epochs with batches/mini-batches. With σ + cross-entropy ∂L/∂z = a − y.
- Example x = (2, 1), w = (1, −2), b = 0.5: z = 0.5, σ = 0.622, loss 0.474, gradient (−0.756, −0.378), new w (1.076, −1.962) with α = 0.1. Softmax of (2, 1, 0) = (0.665, 0.245, 0.090), loss 0.408.
- Deep learning: many layers; CNN (images), RNN/LSTM/Transformers (sequences); lots of data and GPU; against overfitting: dropout, L2, early stopping; TensorFlow, PyTorch; SGD, Adam.

**Rules applicable to a software product**
- Use softmax + cross-entropy for multiclass output and sigmoid + binary cross-entropy for binary output.
- Use ReLU in hidden layers by default.
- Apply at least one anti-overfitting technique (dropout, L2 or early stopping) in every deep model.

**Suggested artifacts**
- Calculation of one forward/backward step; softmax and loss calculation; activation table.

## 08 - Unsupervised learning: K-means and types of learning (source: general knowledge)
**Key concepts**
- Types: supervised (labels; regression, classification, SVM), unsupervised (structure; K-means, dimensionality reduction), semi-supervised, reinforcement (accumulated reward; Q-learning).
- K-means: choose k and initialize → assign to the nearest centroid (Euclidean) → recompute the mean → repeat until assignments do not change.
- Inertia J = ΣΣ‖x − μ_k‖²; does not increase per iteration; converges to a local minimum.
- 1D example 1, 2, 3, 10, 11, 12 → μ = 2 and 11, J = 4. 2D example → μ₁ (1.5, 1), μ₂ (4.5, 3.5), J = 1.5.
- Choosing k: elbow (J vs k), silhouette; K-means++ for initialization. Sensitive to scale (normalize) and outliers; assumes spherical clusters; k fixed.

**Rules applicable to a software product**
- Normalize variables before K-means and handle outliers.
- Initialize with K-means++ and choose k with the elbow method or silhouette, documenting the choice.
- Stop the iteration when the assignments do not change.

**Suggested artifacts**
- Elbow plot (J vs k); trace of one K-means iteration; table of learning types.

## Application to the MVP
The whole course comes from general knowledge (no slides); verify with the professor. It applies if the MVP includes AI/ML or search functions.
1. Evaluate every classifier with a confusion matrix, precision, recall and F1, not just accuracy (video 04).
2. Separate validation data to choose hyperparameters (polynomial degree, λ, C, γ, k) and do not select by training fit (videos 02, 03, 05, 08).
3. Standardize/normalize variables before regularizing or clustering (videos 03 and 08).
4. Apply defenses against overfitting: L2/L1 regularization, dropout or early stopping (videos 03 and 07).
5. For routes or cost optimization, use A* with an admissible heuristic or uniform cost, not BFS (video 01).
6. Make the classifier decision threshold configurable (0.5 by default) (video 04).
7. Choose the output and loss function according to the problem: sigmoid/binary cross-entropy, softmax/multiclass cross-entropy (video 07).
8. Include unit tests with the course's numerical cases (regression R² = 0.98, metrics 0.85/0.80/0.67, P(B|A) ≈ 0.583, K-means J = 4) (videos 02, 04, 06, 08).
