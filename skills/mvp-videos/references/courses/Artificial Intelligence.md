# Artificial Intelligence

Videos: 8. Name in the specs: Artificial Intelligence.

## 01 - Introduction to AI and search algorithms
*Spec:* `specs/Artificial Intelligence - 01 - Introduction to AI and search algorithms.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Introduction to AI and search algorithms
*Rational agents, BFS, DFS, uniform cost and A**
<sub>Artificial Intelligence · Topic 1</sub>
> Narration: In this video we see what artificial intelligence is according to Russell and Norvig, the concept of a rational agent, and search algorithms: uninformed and informed, with A star.

### Four approaches to AI (Russell & Norvig)
|  | as human | Rationally |
|---|---|---|
| Think | Cognitive modeling | Laws of thought (logic) |
| Act | Turing test | rational agent |

*Note:* The dominant approach today: the rational agent, who acts to maximize his expected outcome
> Narration: Russell and Norvig describe four approaches to artificial intelligence: thinking like a human, with cognitive modeling; act like a human, with the Turing test; think rationally, with the laws of thought and logic; and act rationally, with the rational agent. The latter is the dominant approach today: an agent acting to maximize its expected outcome.

### Agent and environment
**Around → Sensors → agent → actuators**
- **Around**: agent world
- **Sensors**: Perceptions
- **agent**: Decide
- **actuators**: Actions
*Agent: function of perceptions to actions · Performance measure + PEAS*
> Narration: An agent perceives the environment with sensors, decides, and acts on it with actuators. It is a function of perceptions to actions. It is described with the performance measurement, environment, actuators and sensors, P E A S scheme.

### Environment properties
| Property | Easy | Difficult |
|---|---|---|
| Observability | Fully observable | Partially observable |
| Determinism | Deterministic | Stochastic |
| Episodes | Episodic | Sequential |
| Dynamism | static | dynamic |
| States | Discreet | Continuous |

*Note:* Ex: chess is observable, deterministic, sequential, static and discrete
> Narration: The environment is classified according to its observability, whether it is fully or partially observable; its determinism, deterministic or stochastic; whether it is episodic or sequential; static or dynamic; and discrete or continuous. Chess is totally observable, deterministic, sequential, static and discrete.

### uninformed search
| Algorithm | Complete | Optimum | time | space |
|---|---|---|---|---|
| BFS (width) | Yeah | If equal costs | O(b^d) | O(b^d) |
| DFS (depth) | No (cycles or infinity) | No | O(b^m) | O(b·m) |
| uniform cost | Yeah | Yeah | ≈ O(b^d) | ≈ O(b^d) |

*Note:* b: branching factor d: goal depth m: maximum depth
> Narration: In uninformed search, the width, or B F S, is full and optimal if the costs are equal, but it uses time and memory from b to d. The depth, or D F S, is neither full nor optimal, but it uses little memory: b times m. And the uniform cost always expands the node with the lowest accumulated cost, and is complete and optimal. With b of ten and d of five, B F S already explores about one hundred thousand nodes.

### Reported search: A*
- Evaluation function: `f(n) = g(n) + h(n)` — g: cost from start to n h: estimate from n to goal
- Acceptable heuristics: `h(n) ≤ h*(n)  (never overestimates)` — With h admissible, A* is optimal (in graphs: consistent h)
- Extreme cases: `h = 0 → uniform cost  ·  g = 0 → greedy` — A* combines cost traveled and estimated cost
> Narration: A star expands the node with the smallest f of n, which is g of n plus h of n: the cost from start plus estimate to goal. If the heuristic is admissible, that is, it never overestimates the true cost, A star is optimal. With h equal to zero it is reduced to uniform cost, and with g equal to zero, to greedy search.

### Example: graph S → A, B → G
| edge | Cost | Heuristic h | node |
|---|---|---|---|
| S → A | 2 | h(A) = 4 | f(A) = 2 + 4 = 6 |
| S → B | 3 | h(B) = 2 | f(B) = 3 + 2 = 5 |
| A → G | 5 | — | Route S-A-G = 7 |
| B → G | 2 | — | Route S-B-G = 5 (optimal) |

*Note:* A* expands B first (f = 5) and reaches G with cost 5; BFS could return S-A-G (7)
> Narration: In the example graph, from S to A costs two and from S to B costs three. From A to G, five, and from B to G, two. With the heuristics h of A equals four and h of B equals two, f of A is six and f of B is five. A star expands B first and reaches G with cost five, the optimal path. B F S, which ignores costs, could return S A G, of cost seven.

### Quiz: An acceptable heuristic is one that:
- a) Never underestimate the cost
- b) Never overestimate the real cost
- c) It is always zero
- d) It is always greater than g
**Correct: b** — Admissible: h(n) ≤ actual cost to goal.

### Quiz: The evaluation function of A* is:
- a) f(n) = g(n) + h(n)
- b) f(n) = h(n)
- c) f(n) = g(n) − h(n)
- d) f(n) = g(n) · h(n)
**Correct: a** — A* adds the cost incurred and the estimated cost.

### Quiz: Which algorithm uses the least memory?
- a) BFS
- b) uniform cost
- c) A*
- d) DFS
**Correct: d** — DFS uses O(b·m): it only saves one path.

### Case study
**Prompt:** With the graph of the example (S→A = 2, S→B = 3, A→G = 5, B→G = 2; h(A) = 4, h(B) = 2), indicate the order of expansion of A* and the final path. Then calculate how many nodes BFS scans in the worst case with b = 10 and d = 5.
**Solution:**
- Expand **S** → f(A) = 2 + 4 = **6**, f(B) = 3 + 2 = **5**
- Expand **B** (smallest f) → G with g = 3 + 2 = **5**, f = 5
- G (f = 5) leaves before A (f = 6): **path S-B-G, cost 5**
- **Optimal** because h is admissible (h(A) = 4 ≤ 5; h(B) = 2 ≤ 2)
- BFS: 1 + b + … + b^d ≈ **10⁵ ≈ 111 111 nodes** (b = 10, d = 5)

### Exam summary
- **4 approaches** to AI; today: **rational agent**
- Environment: observable, deterministic, episodic, static, discrete
- **BFS** full · **DFS** low memory · **UCS** optimal
- **A***: f = g + h, optimal with **admissible h**
- Typical complexity: **O(b^d)**
> Narration: Takeaway to the exam: There are four approaches to artificial intelligence, and today the rational agent dominates. The environment is described with observability, determinism, episodes, dynamism and states. B F S is complete, D F S uses little memory, and uniform cost is optimal. A star uses f equal to g plus h and is optimal with admissible heuristics. Typical complexity is b to d.

## 02 - Least squares and linear-polynomial regression
*Spec:* `specs/Artificial Intelligence - 02 - Least squares and linear-polynomial regression.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Least squares and linear and polynomial regression
*Fit models to data minimizing error*
<sub>Artificial Intelligence · Topic 2</sub>
> Narration: In this video we see the least squares criterion, simple and multiple linear regression, and polynomial regression, with their risks of overfitting.

### Least squares criterion
- Linear model: `ŷ = w₀ + w₁·x   ·   ŷ = Xw (matrix form)` — w₀: intercept · w₁: slope
- Cost function (sum of squared errors): `J(w) = Σ (yᵢ − ŷᵢ)² = ‖y − Xw‖²` — We choose w that minimizes J: the quadratic error
- normal equations: `w = (XᵀX)⁻¹ · Xᵀ · y` — Closed solution if XᵀX is investable
> Narration: The linear model is y hat equals w zero plus w one times x, or in matrix form, X times w. The least squares criterion chooses the weights that minimize the sum of the squared errors, J of w. By differentiating and equating to zero, the normal equations are obtained: w is the inverse of X transposed by

### Simple linear regression: formulas
- Earring: `w₁ = Σ (xᵢ − x̄)(yᵢ − ȳ) / Σ (xᵢ − x̄)²` — Covariance between x and y, on the variance of x
- Intercept: `w₀ = ȳ − w₁ · x̄` — The line passes through the point (x̄, ȳ)
- Goodness of fit: `R² = 1 − SSE / SST` — SSE = Σ(y − ŷ)² · SST = Σ(y − ȳ)² · R² close to 1 = good fit
> Narration: In simple linear regression, the slope is the sum of the products of the deviations from x and y, divided by the sum of the deviations from x squared. The intercept is the mean of y minus the slope times the mean of x, so the line passes through the point of the means. Goodness of fit is measured with R squared, one minus S S E over S S T: close to one is a good fit.

### Example: x = 1, 2, 3, 4 · y = 2, 3, 5, 6
| Passed | Calculation | Result |
|---|---|---|
| Socks | x̄ = 2.5 · ȳ = 4 | — |
| Σ(x−x̄)(y−ȳ) | 3 + 0.5 + 0.5 + 3 | 7 |
| Σ(x−x̄)² | 2.25 + 0.25 + 0.25 + 2.25 | 5 |
| Slope and intercept | w₁ = 7/5 · w₀ = 4 − 1.4·2.5 | w₁ = 1.4 · w₀ = 0.5 |
| Prediction at x = 5 | 0.5 + 1.4·5 | ŷ = 7.5 |

*Note:* Fitted line: ŷ = 0.5 + 1.4x
> Narration: With x equal to one, two, three and four, and with y equal to two, three, five and six, the means are two point five and four. The sum of products of deviations is seven, and the sum of deviations of x squared is five. The slope is seven times five, one point four, and the intercept is four minus one point four times two point five, zero point five. The line is y hat equals zero point five plus one point four x, and at x equals five predicts seven point five.

### Polynomial regression
**Idea**
- Model: **ŷ = w₀ + w₁x + w₂x² + … + w_d·x^d**
- Still **linear in w parameters**
- It is assembled with the matrix of **characteristics [1, x, x², …]**
- It is solved with the same **normal equations**
**risk**
- **low** degree: underfit (high bias)
- **high** degree: **overfitting** (high variance)
- With d = n − 1 it goes through all the points but **generalizes poorly**
- Choose the degree with **validation** or **regularization**
> Narration: Polynomial regression adjusts a polynomial of degree d, but is still linear in the parameters, because a matrix is assembled with the characteristics one, x, x squared, and so on up to x to d, and is solved with the same normal equations. The risk is overfitting: a low degree underfits, with high bias, and a high degree overfits, with high variance. With degree n minus one it goes through all the points, but generalizes poorly. The grade is chosen with validation or regularization.

### Quiz: The least squares criterion minimizes:
- a) The sum of the errors
- b) The maximum error
- c) The sum of the squared errors
- d) The number of parameters
**Correct: c** — Minimize J = Σ(y − ŷ)².

### Quiz: In simple linear regression, the intercept is:
- a) w₀ = ȳ − w₁·x̄
- b) w₀ = w₁ / x̄
- c) w₀ = x̄ − ȳ
- d) w₀ = Σy
**Correct: a** — The line passes through (x̄, ȳ): w₀ = ȳ − w₁·x̄.

### Quiz: The polynomial regression is:
- a) Nonlinear in parameters
- b) Impossible with normal equations
- c) Always better with high grade
- d) Linear in parameters
**Correct: d** — It is linear in w: only the characteristics change.

### Case study
**Prompt:** With the data x = 1, 2, 3, 4 and y = 2, 3, 5, 6, we already know that ŷ = 0.5 + 1.4x. Calculate the residuals, the SSE and the R².
**Solution:**
- Predicciones: **1.9, 3.3, 4.7, 6.1**
- Residuos (y − ŷ): **0.1, −0.3, 0.3, −0.1**
- **SSE** = 0.01 + 0.09 + 0.09 + 0.01 = **0.20**
- **SST** = (−2)² + (−1)² + 1² + 2² = **10**
- **R² = 1 − 0.20/10 = 0.98** → very good fit

### Exam summary
- **Least squares**: minimize **Σ(y − ŷ)²**
- **w = (XᵀX)⁻¹Xᵀy** (normal equations)
- **w₁ = Sxy/Sxx** · **w₀ = ȳ − w₁x̄**
- **R² = 1 − SSE/SST**
- Polynomial: **linear in w**, beware of **overfitting**
> Narration: Takeaway for the exam: least squares minimizes the sum of the squared errors. The normal equations give w equal to the inverse of X transposed X, times X transposed y. The slope is S x y between S x x, and the intercept is the mean of y minus the slope times the mean of x. R squared is one minus S S E over S S T. And the polynomial regression is linear in the parameters, but you have to take care of overfitting.

## 03 - Regularization (Tikhonov - Ridge, Lasso)
*Spec:* `specs/Artificial Intelligence - 03 - Regularization (Tikhonov - Ridge, Lasso).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Regularization: Tikhonov (Ridge) and Lasso
*Control model complexity and avoid overfitting*
<sub>Artificial Intelligence · Topic 3</sub>
> Narration: In this video we see regularization: why it is needed, Tikhonov, or Ridge, and Lasso regularization, with its effects on weights and overfitting.

### Why regularize?
- Many parameters → **overfitting** (high variance)
- **Multicolinearity**: XᵀX almost singular, huge and unstable weights
- Bad conditioning: small changes in data → **large changes in w**
- Idea: **penalize** large weights along with the error
- You pay a little **bias** to gain a lot **less variance**
> Narration: With many parameters there is overfitting and high variance. With multicollinearity, the matrix X transposed X becomes almost singular and the weights come out enormous and unstable. The problem is poorly conditioned: small changes in the data produce large changes in w. The idea is to penalize large weights along with error, paying for a little bias to gain much less variance.

### Ridge (Tikhonov regularization, L2 penalty)
- cost function: `J(w) = ‖y − Xw‖² + λ · ‖w‖²` — λ ≥ 0 controls the strength of the penalty
- closed solution: `w = (XᵀX + λI)⁻¹ · Xᵀ · y` — XᵀX + λI is always invertible for λ > 0
- Effect of λ: `λ = 0 → least squares  ·  λ → ∞ → w → 0` — You reduce weights towards 0, but almost never exactly 0
> Narration: Ridge, or Tikhonov regularization, adds a lambda term for the squared norm of the weights to the quadratic error, penalty L two. The closed solution is w equal to the inverse of X transposed X plus lambda times the identity, times X transposed y. That matrix is always invertible if lambda is positive. With zero lambda the least squares are recovered, and with very large lambda the weights tend to zero, although they almost never reach exact zero.

### Lasso (L1 penalty)
- cost function: `J(w) = ½‖y − Xw‖² + λ · ‖w‖₁ = ½‖y − Xw‖² + λ·Σ|wⱼ|` — There is no general closed solution: it is solved with optimization
- effect: `Lleva pesos exactamente a 0 → modelo disperso` — Makes automatic feature selection
- Elastic Net: `J = ½‖y − Xw‖² + λ₁‖w‖₁ + λ₂‖w‖²` — Combines L1 (dispersion) and L2 (stability)
> Narration: Lasso uses the penalty L one: the sum of the absolute values of the weights. It does not have a general closed solution and is solved with optimization. Its effect is to drive weights exactly to zero, so it produces sparse models and does automatic feature selection. Elastic Net combines L one and L two to have dispersion and stability.

### Ridge facing Lasso
| Features | Ridge (L2) | Lasso (L1) |
|---|---|---|
| Penalty | λ · Σ wⱼ² | λ · Σ \|wⱼ\| |
| Weights | They reduce, they are almost never 0 | Many remain at 0 (dispersion) |
| Variable selection | No | Yeah |
| closed solution | Yeah | No |
| better with | Many correlated variables | Few really important variables |

*Note:* The intercept w₀ is not penalized; variables must be standardized
> Narration: Ridge penalizes the sum of the squared weights, reduces the weights but almost never makes them zero, does not select variables, and has a closed solution. It works best with many correlated variables. Lasso penalizes absolute values, leaves many weights at zero, selects variables and does not have a closed solution. It works best when few variables are really important. In both, the intercept is not penalized and it is convenient to standardize the variables.

### Example with one variable (centered data): Sxy = 7, Sxx = 5
| λ | Ridge: w = Sxy / (Sxx + λ) | Lasso: w = max(Sxy − λ, 0) / Sxx |
|---|---|---|
| 0 | 7 / 5 = 1.40 | 7 / 5 = 1.40 |
| 1 | 7 / 6 ≈ 1.17 | 6 / 5 = 1.20 |
| 2 | 7 / 7 = 1.00 | 5 / 5 = 1.00 |
| 5 | 7 / 10 = 0.70 | 2 / 5 = 0.40 |
| 8 | 7 / 13 ≈ 0.54 | 0 / 5 = 0.00 |

*Note:* Ridge shrinks without reaching 0; Lasso reaches exactly 0 when λ ≥ |Sxy|
> Narration: With a centered variable, with S x y equal to seven and S x x equal to five, the least squares weight is one point four. With Ridge, the weight is seven times five plus lambda: with lambda five it is zero point seven, and with lambda eight, zero point fifty-four. With Lasso, the weight is the maximum between seven minus lambda and zero, between five: with lambda five it is zero point four, and with lambda eight it is exactly zero. Ridge shrinks without reaching zero, and Lasso reaches zero when lambda reaches the absolute value of S x y.

### Quiz: Ridge regularization penalties:
- a) The sum of |wⱼ|
- b) The sum of wⱼ² (L2 norm)
- c) The number of data
- d) The maximum error
**Correct: b** — Ridge uses the L2 norm: λ·Σwⱼ².

### Quiz: What regularization can bring pesos exactly to zero?
- a) Ridge (L2)
- b) least squares
- c) None
- d) Lasso (L1)
**Correct: d** — The L1 penalty generates sparse models.

### Quiz: If λ → ∞ on Ridge, the weights:
- a) tend to 0
- b) They tend to infinity
- c) They remain the same as at least squares
- d) They become negative
**Correct: a** — A huge penalty force w → 0.

### Case study
**Prompt:** A model with 50 variables, many correlated, overfits. With centered data, Sxy = 7 and Sxx = 5 for one variable. Calculate its weight with Ridge (λ = 5) and with Lasso (λ = 5), and choose the method according to the objective.
**Solution:**
- **Ridge**: w = 7 / (5 + 5) = **0.70**
- **Lasso**: w = max(7 − 5, 0) / 5 = **0.40**
- Both **shrink** the weight with respect to least squares (**1.40**)
- **Correlated** variables, all useful → **Ridge** (or Elastic Net)
- Objective **interpret / select** few variables → **Lasso**

### Exam summary
- Regularize = **error + λ·penalty**
- **Ridge (L2)**: w = (XᵀX + λI)⁻¹Xᵀy, shrink weights
- **Lasso (L1)**: weights **exactly 0**, select variables
- **λ = 0** → least squares; **λ → ∞** → w → 0
- **Bias ↑, variance ↓**: combat overfitting
> Narration: To take to the exam: regularizing is adding a penalty with lambda to the error. Ridge uses the L two norm, has a closed solution and shrinks the weights. Lasso uses the L one norm, takes weights exactly to zero and selects variables. With zero lambda the least squares are recovered, and with very large lambda the weights tend to zero. The bias is raised a little to reduce the variance and combat overfitting.

## 04 - Logistic regression, likelihood and classification
*Spec:* `specs/Artificial Intelligence - 04 - Logistic regression, likelihood and classification.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Logistic regression, likelihood and classification
*Probabilities, cross entropy and classification metrics*
<sub>Artificial Intelligence · Topic 4</sub>
> Narration: In this video we see logistic regression: the sigmoid function, likelihood and cross entropy, training with gradient descent, and metrics to evaluate a classifier.

### The logistics model
- sigmoid function: `σ(z) = 1 / (1 + e^(−z))` — Salida en (0, 1) · σ(0) = 0.5
- Class 1 probability: `P(y = 1 | x) = σ(wᵀx) = 1 / (1 + e^(−wᵀx))` — z = wᵀx = w₀ + w₁x₁ + … (linear combination)
- Decision boundary: `wᵀx = 0  ↔  P = 0.5` — Class 1 is predicted if P ≥ 0.5 (adjustable threshold)
> Narration: Logistic regression uses the sigmoid function, one over one plus e to the minus z, which gives an output between zero and one. The probability of class one is the sigmoid of w transposed by x, a linear combination. The decision boundary is where w transposed x is zero, that is probability zero point five. Class one is predicted if the probability is at least zero point five, although the threshold can be adjusted.

### Likelihood and cross entropy
- Verisimilitude: `L(w) = Π pᵢ^yᵢ · (1 − pᵢ)^(1−yᵢ)` — Probability of observing the data with the parameters w
- Negative log-likelihood = cross entropy: `J(w) = − Σ [ yᵢ·ln pᵢ + (1 − yᵢ)·ln(1 − pᵢ) ]` — Maximize L ≡ minimize J
- Gradient: `∇J = Xᵀ (p − y)  ·  w ← w − α·Xᵀ(p − y)` — No closed solution: gradient descent (α: learning rate)
> Narration: The likelihood is the product, over all data, of p i to y i times one minus p i to one minus y i: the probability of observing the data with the parameters w. Maximizing the likelihood is equivalent to minimizing its negative logarithm, which is the cross entropy. The gradient is X transposed by p minus y, and since there is no closed solution, it is trained with gradient descent: w is updated by subtracting alpha times that gradient.

### Example: w₀ = −4, w₁ = 1 (z = x − 4)
| x | z | P(y=1) = σ(z) | Class (threshold 0.5) |
|---|---|---|---|
| 3 | −1 | 0.269 | 0 |
| 4 | 0 | 0.500 | border |
| 5 | 1 | 0.731 | 1 |
| 7 | 3 | 0.953 | 1 |

*Note:* Odds = P/(1−P) = e^z · the boundary is at x = 4
> Narration: With w zero equals negative four and w one equals one, z is x minus four. With x equal to three, z is negative one and the probability is zero point two hundred sixty-nine: class zero. With x equal to four, z is zero and the probability is zero point five: the boundary. With x equal to five, zero point seven hundred thirty-one: class one. And with seven, zero point nine hundred fifty-three. The odds are e to z.

### Single data loss (cross entropy)
| case | predicted p | Loss −ln(·) |
|---|---|---|
| y = 1, p = 0.731 | Hit with confidence | −ln(0.731) = 0.31 |
| y = 0, p = 0.731 | You are wrong with confidence | −ln(0.269) = 1.31 |
| y = 1, p = 0.05 | very wrong | −ln(0.05) = 3.00 |

*Note:* Cross entropy strongly punishes safe but wrong predictions
> Narration: Cross entropy punishes safe but wrong predictions. If y is one and p is zero point seven hundred thirty-one, the loss is zero point thirty-one. If y is zero with that same probability, the loss rises to one point thirty-one. And if y is one but p is zero point zero five, the loss is three.

### Classification metrics (confusion matrix)
| Metrics | Formula | Example: TP 40, FP 10, FN 20, TN 130 |
|---|---|---|
| Accuracy | (TP + TN) / total | 170 / 200 = 0.85 |
| Precision | TP / (TP + FP) | 40 / 50 = 0.80 |
| Sensitivity (recall) | TP / (TP + FN) | 40 / 60 ≈ 0.67 |
| F1 | 2·P·R / (P + R) | ≈ 0.73 |

*Note:* With unbalanced classes, accuracy is deceiving: use precision, recall and F1
> Narration: The metrics are calculated with the confusion matrix. Accuracy is hits among total. The precision is true positives among all predicted positives. Sensitivity, or recall, is true positives among all true positives. And F one is its harmonic mean. With forty true positives, ten false positives, twenty false negatives and one hundred and thirty true negatives: accuracy zero point eighty-five, precision zero point eighty, recall zero point sixty-seven, and F one close to zero point seventy-three. With unbalanced classes, accuracy is deceiving.

### Quiz: The output of the sigmoid function is in the interval:
- a) (−∞, ∞)
- b) [−1, 1]
- c) (0, 1)
- d) [0, 100]
**Correct: c** — σ(z) ∈ (0, 1): it is interpreted as probability.

### Quiz: Maximizing likelihood in logistic regression is equivalent to:
- a) Minimize cross entropy
- b) Maximize error
- c) Minimize the number of data
- d) Hacer λ = 0
**Correct: a** — The cross entropy is the negative log-likelihood.

### Quiz: The accuracy of a classifier is calculated as:
- a) (TP + TN) / total
- b) TP / (TP + FN)
- c) FP / (FP + TN)
- d) TP / (TP + FP)
**Correct: d** — Accuracy = true positives among predicted positives.

### Case study
**Prompt:** A model with z = x − 4 evaluates x = 5. If the actual label is y = 0, it computes P(y = 1), the predicted class, and the loss. Then, with TP = 40, FP = 10, FN = 20 and TN = 130, calculate the accuracy, precision and recall.
**Solution:**
- z = 5 − 4 = 1 → **P(y=1) = σ(1) = 1/(1 + e⁻¹) ≈ 0.731**
- Predicted class (threshold 0.5): **1** → but y actual = 0: **error**
- Loss: −ln(1 − 0.731) = −ln(0.269) ≈ **1.31**
- **Accuracy** = (40 + 130)/200 = **0.85** · **Precision** = 40/50 = **0.80**
- **Recall** = 40/60 ≈ **0.67**

### Exam summary
- **σ(z) = 1/(1+e^(−z))** → probability at (0, 1)
- **Border**: wᵀx = 0 (P = 0.5)
- **Cross entropy** = −log-likelihood
- **Gradient descent**: w ← w − α·Xᵀ(p − y)
- **Precision, recall, F1** with unbalanced classes
> Narration: Takeaway for the exam: The sigmoid converts z into a probability between zero and one. The decision boundary is w transposed x equal to zero. The cross entropy is the negative log likelihood, and is minimized with gradient descent. And with unbalanced classes, you have to use precision, recall and F one instead of just accuracy.

## 05 - Support Vector Machines (SVM)
*Spec:* `specs/Artificial Intelligence - 05 - Support Vector Machines (SVM).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Support Vector Machines (SVM)
*Maximum margin, support vectors and kernels*
<sub>Artificial Intelligence · Topic 5</sub>
> Narration: In this video we see the support vector machines: the maximum margin hyperplane, the support vectors, the soft margin with the C parameter, and the kernel trick.

### Hard Margin Linear SVM
- Hyperplane and classification: `f(x) = wᵀx + b  ·  ŷ = signo(f(x))` — Boundary: f(x) = 0 · classes y ∈ {+1, −1}
- Margin: `margen = 2 / ‖w‖` — The lines f = +1 and f = −1 pass through the closest points
- Optimization problem: `min ½‖w‖²   sujeto a   yᵢ(wᵀxᵢ + b) ≥ 1` — Maximize margin ≡ minimize ‖w‖
> Narration: The linear SVM classifies with the sign of f of x, equal to w transposed x plus b. The boundary is where f is zero, and the classes are plus one and minus one. The margin is two over the norm of w: the lines f equal to plus one and minus one pass through the closest points. The problem is to minimize one-half of the norm of w squared, subject to each point satisfying y i times f of x i, greater than or equal to one. Maximizing the margin is equivalent to minimizing the norm of w.

### support vectors
- They are the points **on the margin** (yᵢ·f(xᵢ) = 1)
- They are the **closest** to the border
- **Only they** determine the hyperplane
- Removing other points **does not change** the solution
- In the dual form: they only have **αᵢ > 0**
> Narration: The support vectors are the points on the margin, those closest to the border. Only they determine the hyperplane: if other points are removed, the solution does not change. In the dual form, they only have alpha multiplier greater than zero.

### Soft margin and hinge loss
- Soft margin: `min ½‖w‖² + C · Σ ξᵢ   with   yᵢ f(xᵢ) ≥ 1 − ξᵢ,  ξᵢ ≥ 0` — ξᵢ: slack (margin violation) C: penalty
- Hinge loss: `ξᵢ = max(0, 1 − yᵢ · f(xᵢ))` — 0 if the point is well classified outside the margin · > 1 if it is misclassified
- Effect of C: `Large C → narrow margin, few errors   ·   small C → wide margin, more tolerance` — Large C: risk of overfitting Small C: risk of underfitting
> Narration: With data that are not perfectly separable, a soft margin is used: a slack ξ i is added for each point, penalized with the parameter C. The slack is the hinge loss: the maximum between zero and one minus y i times f of x i. It is zero if the point is well classified outside the margin, and greater than one if it is misclassified. A large C gives a narrow margin and few errors, with the risk of overfitting; a small C gives a wide margin and more tolerance, with the risk of underfitting.

### The kernel trick (non-linear data)
| Kernel | Formula K(x, z) | Features |
|---|---|---|
| Linear | xᵀz | linear border |
| Polynomial | (xᵀz + c)^d | Curves of degree d |
| RBF (Gaussian) | exp(−γ‖x − z‖²) | Very flexible borders; γ controls the range |

*Note:* RBF example: x = (0,0), z = (1,0), γ = 1 → K = e⁻¹ ≈ 0.37 · f(x) = Σ αᵢ yᵢ K(xᵢ, x) + b
> Narration: The kernel trick allows you to separate nonlinear data without explicitly computing the feature space: you replace the dot product with a kernel function K of x and z. The linear kernel gives a linear boundary. The polynomial uses x transposed z plus c, to the d, and gives curves of degree d. And the R B F, or Gaussian, uses e to the minus gamma times the distance squared, and gives very flexible boundaries, with gamma controlling the range. With x equal to zero zero, z equal to one zero and gamma one, K is e to the minus one, near zero point thirty-seven.

### Example: w = (1, 1), b = −3 → boundary x₁ + x₂ = 3
| spot | f(x) = x₁ + x₂ − 3 | Result |
|---|---|---|
| (2, 2) | 1 | Class +1, **over margin** (support vector) |
| (1, 1) | −1 | Class −1, **over the margin** (support vector) |
| (3, 2) | 2 | Class +1, out of range |
| Margin | 2 / ‖w‖ = 2 / √2 | ≈ 1.414 |

*Note:* Distance from a point to the border = |f(x)| /‖w‖
> Narration: With w equal to one, one and b equal to negative three, the boundary is x one plus x two equals three. The point two, two gives f equals one: class plus one and on the margin, a support vector. The point one, one gives f equals negative one: class minus one, also over the margin. The point three, two equals f equals two: class plus one, outside the margin. The margin is two over root two, about one point four hundred fourteen.

### Quiz: The margin of a linear SVM is:
- a) ‖w‖ / 2
- b) 2 / ‖w‖
- c) ‖w‖²
- d) 1 / b
**Correct: b** — margin = 2/‖w‖: maximizing margin is minimizing ‖w‖.

### Quiz: The support vectors are:
- a) The furthest points
- b) All training points
- c) Mislabeled points
- d) The points on the margin, those closest to the border
**Correct: d** — Only they determine the hyperplane.

### Quiz: The kernel hack allows:
- a) Separate nonlinear data without explicitly calculating feature space
- b) Remove parameter C
- c) Make SVM slower
- d) Use only linear data
**Correct: a** — The dot product is replaced by K(x, z).

### Case study
**Prompt:** With w = (1, 1) and b = −3, classify (3, 2) and (2, 0.5), calculate the distance of (3, 2) from the boundary and the slack of (2, 0.5) if its actual label is +1.
**Solution:**
- (3, 2): f = 3 + 2 − 3 = **2** → **clase +1**
- Distance = |f| / ‖w‖ = 2 / √2 ≈ **1.414** (outside the range)
- (2, 0.5): f = 2 + 0.5 − 3 = **−0.5** → predice **−1**
- With y = +1: ξ = max(0, 1 − (+1)(−0.5)) = **1.5**
- **ξ > 1** → is **misclassified**; a big C would penalize you heavily

### Exam summary
- **f(x) = wᵀx + b** · margin **2/‖w‖**
- Min **½‖w‖²** with **yᵢ f(xᵢ) ≥ 1**
- **Support vectors** define the hyperplane
- Soft margin: **ξ = max(0, 1 − y f(x))**, parameter **C**
- **Kernel** linear, polynomial, **RBF**
> Narration: To take to the exam: the SVM classifies with the sign of w transposed x plus b, with a margin of two between the norm of w. A half of the squared norm is minimized with the constraint y i by f of x i, greater than or equal to one. The support vectors define the hyperplane. In soft margin, slack is the hinge loss and C controls the penalty. And with the kernel trick, linear, polynomial or R B F, non-linear data is separated.

## 06 - Bayesian networks and probabilistic inference
*Spec:* `specs/Artificial Intelligence - 06 - Bayesian networks and probabilistic inference.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Bayesian networks and probabilistic inference
*Reasoning under uncertainty with graphs and probabilities*
<sub>Artificial Intelligence · Topic 6</sub>
> Narration: In this video we see Bayesian networks: Bayes' theorem, graph structure and conditional probability tables, conditional independence, and inference by enumeration with a numerical example.

### Probability bases
- Bayes theorem: `P(A | B) = P(B | A) · P(A) / P(B)` — posterior = plausibility × a priori / evidence
- Total probability: `P(B) = Σ P(B | Aᵢ) · P(Aᵢ)` — Aᵢ: mutually exclusive and exhaustive events
- chain rule: `P(x₁, …, xₙ) = Π P(xᵢ | x₁, …, xᵢ₋₁)` — Always valid; Bayesian networks simplify it
> Narration: Bayes' theorem says that the probability of A given B is the probability of B given A, times that of A, between that of B: the posterior is the likelihood times the a priori, between the evidence. Total probability sums over exclusive and exhaustive events. And the chain rule factors a joint as the product of conditional probabilities. Bayesian networks simplify this factorization.

### Bayesian network
- **Directed Acyclic Graph (DAG)**: nodes = variables, arrows = direct influence
- Each node has a **conditional probability table (CPT)** given its parents
- **Factorization**: P(x₁,…,xₙ) = Π P(xᵢ | parents(xᵢ))
- Each variable is **independent of its non-descendants** given its parents
- Saves parameters: **O(n·2^k)** instead of **2ⁿ**
> Narration: A Bayesian network is an acyclic directed graph, where the nodes are variables and the arrows indicate direct influence. Each node has a conditional probability table given its parents. The joint is factored as the product of the probability of each variable given its parents. Each variable is independent of its non-descendants given its parents, and that saves parameters: n times two to the k, with k parents, instead of two to the n.

### Three basic structures
| Structure | shape | independence |
|---|---|---|
| chain | X → Y → Z | X ⊥ Z \| And (note Y blocks the way) |
| Bifurcation (common cause) | X ← Y → Z | X ⊥ Z \| Y |
| Collider (common effect) | X → Y ← Z | X ⊥ Z, but observing Y makes them dependent |

*Note:* Collider: 'explaining away' (explaining the effect with one cause rules out the other)
> Narration: There are three basic structures. In the chain, X to Y to Z, notice Y blocks the path. At the fork, with common cause, too. In the collider, X to Y and Z to Y, X and Z are independent, but if Y, or a descendant, is observed, they become dependent. It is the effect of explaining: explaining the effect with one causes rules out the other.

### Example: theft (B) → alarm (A) ← earthquake (E)
| Variable | Probability |
|---|---|
| P(B) · P(E) | 0.01 · 0.02 |
| P(A \| B, E) · P(A \| B, ¬E) | 0.95 · 0.94 |
| P(A \| ¬B, E) · P(A \| ¬B, ¬E) | 0.29 · 0.001 |
| Joint | P(B,E,A) = P(B)·P(E)·P(A \| B,E) |

*Note:* Question: If the alarm goes off, what is P(B | A)?
> Narration: In the example, a burglary B and an earthquake E cause alarm A. The probability of theft is zero point zero one, and the probability of an earthquake is zero point zero two. The alarm sounds with probability zero point ninety-five if there is a robbery and an earthquake, zero point ninety-four with a robbery without an earthquake, zero point twenty-nine with an earthquake without theft, and zero point zero zero one without any. The joint is the product of P of B, P of E and P of A given B and E. The question is: if the alarm sounds, what is the probability of theft?

### Inference by enumeration
| Term | Calculation | Worth |
|---|---|---|
| P(A, B) | 0.01·[0.02·0.95 + 0.98·0.94] | 0.009402 |
| P(A, ¬B) | 0.99·[0.02·0.29 + 0.98·0.001] | 0.006712 |
| P(A) | 0.009402 + 0.006712 | 0.016114 |
| P(B \| A) | 0.009402 / 0.016114 | ≈ 0.583 |

*Note:* Normalize: P(B | A) = P(A, B) / [P(A, B) + P(A, ¬B)]
> Narration: By enumeration, it is added over the hidden variables. P of A and B is zero point zero one times the sum over earthquake: zero point zero two times zero point ninety-five plus zero point ninety-eight times zero point ninety-four, which gives zero point zero zero nine four zero two. P of A and not B is zero point ninety-nine times zero point zero two times zero point twenty-nine, plus zero point ninety-eight times zero point zero zero one, zero point zero zero six seven one two. The sum is zero point zero one six one one four, and the probability of theft given the alarm is zero point zero zero nine four zero two between that, about zero point five eighty-three.

### Quiz: The factorization of a Bayesian network is:
- a) P(x₁,…,xₙ) = Σ P(xᵢ)
- b) P(x₁,…,xₙ) = P(x₁)
- c) P(x₁,…,xₙ) = Π P(xᵢ | parents(xᵢ))
- d) P(x₁,…,xₙ) = Π P(xᵢ)² 
**Correct: c** — The joint is the product of each variable given its parents.

### Quiz: The graph of a Bayesian network is:
- a) Directed and Acyclic (DAG)
- b) Undirected and cyclical
- c) always a tree
- d) Complete and bidirectional
**Correct: a** — Nodes = variables; arrows = direct influence, no cycles.

### Quiz: In an X → Y ← Z collider, if Y is observed, then X and Z:
- a) They remain independent
- b) They become dependent
- c) They disappear
- d) They become the same
**Correct: b** — Observing the common effect makes the causes dependent.

### Case study
**Prompt:** With the example network, we already know that P(B | A) ≈ 0.583. If it is also known that there was an earthquake (E = true), calculate P(B | A, E) and explain the result.
**Solution:**
- P(A, B, E) = 0.01 · 0.02 · 0.95 = **0.00019**
- P(A, ¬B, E) = 0.99 · 0.02 · 0.29 = **0.005742**
- **P(B | A, E)** = 0.00019 / (0.00019 + 0.005742) ≈ **0.032**
- Theft probability **drops from 0.58 to 0.03**
- **Explaining away**: the earthquake explains the alarm, rules out the robbery

### Exam summary
- **Bayes**: posterior = plausibility × a priori / evidence
- Bayesian network = **DAG + CPT**
- **P(x₁,…,xₙ) = Π P(xᵢ | parents)**
- Chain, fork and **collider (explaining away)**
- Inference: **enumeration** and normalization
> Narration: To bring to the exam: Bayes' theorem gives the posterior as likelihood by a priori between evidence. A Bayesian network is an acyclic directed graph with conditional probability tables, and the joint is the product of each variable given its parents. There are three structures, chain, fork and collider, for the purpose of explanation. And the inference is made by enumeration and normalization.

## 07 - Neural networks, cross entropy and deep learning
*Spec:* `specs/Artificial Intelligence - 07 - Neural networks, cross entropy and deep learning.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Neural networks, cross entropy and deep learning
*Neurons, activations, backpropagation and deep learning*
<sub>Artificial Intelligence · Topic 7</sub>
> Narration: In this video we see neural networks: the artificial neuron, activation functions, entropy and cross-entropy as a loss function, backpropagation, and an introduction to deep learning.

### The artificial neuron
- linear combination: `z = Σ wⱼ·xⱼ + b = wᵀx + b` — w: weights b: bias
- Activation: `a = f(z)` — Without nonlinear activation, multiple layers equal to a single layer
- Multi-Layer Network (MLP): `a⁽ˡ⁾ = f( W⁽ˡ⁾ · a⁽ˡ⁻¹⁾ + b⁽ˡ⁾ )` — Input layer → hidden layers → output layer (forward propagation)
> Narration: The artificial neuron calculates a linear combination of the inputs with weights plus a bias, and applies an activation function. Without nonlinear activation, multiple layers would be equivalent to one. In a multi-layer network, each layer applies its weight matrix and bias to the output of the previous layer, and activation is applied: that's forward propagation.

### Activation functions
| function | Formula | Range / use |
|---|---|---|
| Sigmoid | 1 / (1 + e^(−z)) | (0, 1) · salida binaria |
| tanh | (e^z − e^(−z)) / (e^z + e^(−z)) | (−1, 1) · capas ocultas |
| ReLU | max(0, z) | [0, ∞) · the most used in hidden layers |
| softmax | e^(zᵢ) / Σ e^(zⱼ) | Probabilities that add up to 1 · multiclass output |

*Note:* ReLU avoids much of the sigmoid and tanh gradient fading
> Narration: The sigmoid outputs between zero and one and is used for binary output. The hyperbolic tangent gives values between negative one and one. ReLU is the maximum between zero and z, and is the most used in hidden layers, because it avoids much of the gradient fading. And softmax converts the output values into probabilities that add up to one, for multiclass classification.

### Entropy and cross entropy
- Entropy of a p distribution: `H(p) = − Σ p(x) · log₂ p(x)` — Average uncertainty fair coin: 1 bit
- Cross entropy between p (real) and q (predicted): `H(p, q) = − Σ p(x) · log q(x)` — With one-hot label: H = −log q(correct class)
- Binary: `L = −[ y·ln(a) + (1 − y)·ln(1 − a) ]` — H(p, q) ≥ H(p) · the difference is the KL divergence
> Narration: The entropy of a distribution measures the average uncertainty: it is minus the sum of p times the logarithm of p. A fair coin has one bit. The cross entropy between the actual distribution p and the predicted distribution q is minus the sum of p times the logarithm of q. With a one hot label, it is minus the log probability of the correct class. In the binary case it is minus and times ln of a, minus one minus and times ln of one minus a. The cross entropy is always greater than or equal to the entropy, and the difference is the K L divergence.

### Training: backpropagation
1. **Forward Propagation: Calculate Output**
2. **Calculate loss (cross entropy)**
3. **Backpropagate: gradients with the chain rule**
4. **Update: w ← w − α · ∂L/∂w**
5. **Repeat by epochs (batches / mini-batches)**
> Narration: The training has five steps. First the output is calculated with forward propagation. The loss is then calculated, for example with cross entropy. Backpropagation then calculates the gradients of the loss with respect to each weight with the chain rule. The weights are updated by subtracting alpha times the gradient. And it is repeated periodically, with batches or mini batches.

### Numerical example: x = (2, 1), w = (1, −2), b = 0.5
| Passed | Calculation | Result |
|---|---|---|
| linear combination | z = 1·2 + (−2)·1 + 0.5 | 0.5 |
| Activation | ReLU(0.5) · σ(0.5) | 0.5 · 0.622 |
| Sigmoid output (y = 1) | a = σ(0.5) | 0.622 |
| loss | −ln(0.622) | 0.474 |
| Gradient (σ + cross entropy) | ∂L/∂w = (a − y)·x = −0.378·(2, 1) | (−0.756, −0.378) |
| Update (α = 0.1) | w − α·∇ | (1.076, −1.962) |

*Note:* With σ + cross entropy: ∂L/∂z = a − y
> Narration: With x equals two, one, w equals one, minus two, and b equals zero point five, z is two minus two plus zero point five: zero point five. ReLU gives zero point five and the sigmoid gives zero point six hundred and twenty-two. Labeled one, the loss is minus the log of zero point six hundred twenty-two: zero point four hundred seventy-four. With sigmoid and cross entropy, the gradient with respect to z is a minus y, minus zero point three hundred seventy-eight, so the gradient of w is minus zero point seven hundred fifty-six, minus zero point three hundred seventy-eight. With alpha of zero point one, the new weights are one point zero seventy-six and minus one point nine hundred sixty-two.

### Deep learning
- **Many hidden layers**: learn hierarchical representations
- **CNN**: images (convolutions) · **RNN/LSTM/Transformers**: sequences
- Requires **a lot of data** and compute (**GPU**)
- Risk of **overfitting**: **dropout**, L2 regularization, early stopping
- Frameworks: **TensorFlow**, **PyTorch** optimizers: SGD, Adam
> Narration: Deep learning uses many hidden layers to learn hierarchical representations. Convolutional networks, or C N N, are used for images, and recurrent networks, L S T M and transformers, are for sequences. It requires a lot of data and computation, with G P U. It has the risk of overfitting, which is combated with dropout, L two regularization and early stopping. It is implemented with TensorFlow or PyTorch and optimizers such as stochastic gradient descent and Adam.

### Quiz: ReLU(−3) es:
- a) −3
- b) 3
- c) 1
- d) 0
**Correct: d** — ReLU(z) = max(0, z): for negative z gives 0.

### Quiz: Softmax outputs:
- a) They add up to 1 and are interpreted as probabilities
- b) They are between −1 and 1
- c) They don't add up to anything in particular.
- d) They are always whole
**Correct: a** — Softmax normalizes the outputs to a probability distribution.

### Quiz: Backpropagation calculates gradients using:
- a) L'Hôpital's rule
- b) Just the last weight
- c) The chain rules
- d) Bayes' theorem
**Correct: c** — Apply the chain rule layer by layer, from output to input.

### Case study
**Prompt:** A 3-class network produces the output values (logits) z = (2, 1, 0). Calculate the probabilities with softmax and the cross entropy if the real class is the first. Additionally, it calculates the entropy of a distribution (0.9, 0.1) in bits.
**Solution:**
- e² = 7.389 · e¹ = 2.718 · e⁰ = 1 → **sum = 11.107**
- **Softmax** = (7.389, 2.718, 1) / 11.107 = **(0.665, 0.245, 0.090)**
- Real class 1 (one-hot): **H = −ln(0.665) ≈ 0.408**
- **H(0.9, 0.1)** = −0.9 log₂0.9 − 0.1 log₂0.1 = 0.137 + 0.332 ≈ **0.469 bits**
- Less than 1 bit (fair currency): **less uncertainty**

### Exam summary
- **z = wᵀx + b**, **a = f(z)**: neuron
- Activations: **sigmoid, tanh, ReLU, softmax**
- **Cross entropy**: −Σ p log q (−log of the correct class)
- **Backpropagation**: chain rule + **w ← w − α·∇L**
- **Deep learning**: many layers, CNN/RNN, dropout
> Narration: Takeaway: The neuron calculates z equal to w transposed x plus b, and applies an activation. The main activations are sigmoid, hyperbolic tangent, ReLU and softmax. The cross entropy is minus the sum of p times the logarithm of q. Backpropagation uses the chain rule and updates the weights with the gradient. And deep learning uses many layers, convolutional and recurrent networks, and techniques like dropout against overfitting.

## 08 - Unsupervised learning- K-means and types of learning
*Spec:* `specs/Artificial Intelligence - 08 - Unsupervised learning- K-means and types of learning.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Unsupervised learning: K-means and types of learning
*Clustering, centroids and how to choose k*
<sub>Artificial Intelligence · Topic 8</sub>
> Narration: In this video we see the types of machine learning and the K means clustering algorithm: its steps, its objective function and how to choose the number of groups.

### Types of machine learning
| guy | Data | Aim | Examples |
|---|---|---|---|
| Supervised | With labels (x, y) | Predict y from x | Regression, classification, SVM |
| Unsupervised | No tags (x only) | Discover structure | K-means, dimension reduction |
| Semi-supervised | Few labels + lots of unlabeled data | Take advantage of both | Partial labeling |
| For reinforcement | Interaction: rewards | Maximize accumulated reward | Q-learning, robots, games |

*Note:* Supervised: learn with a 'teacher' · Unsupervised: no correct answers
> Narration: Supervised learning uses labeled data and seeks to predict y from x: regression, classification, S V M. Unsupervised learning uses only x and seeks to discover structure: K means or dimension reduction. Semi-supervised combines few labels with many unlabeled data. And reinforcement learning learns from interaction with an environment, maximizing the accumulated reward, like Q learning.

### K-means algorithm
1. **Choose k and initialize k centroids**
2. **Assign each point to the nearest centroid**
3. **Recalculate each centroid as the mean of its points**
4. **Repeat 2 and 3 until the assignments do not change**
5. **Result: k groups and their centroids**
> Narration: K means has five steps. K is chosen and k centroids are initialized. Each point is assigned to the nearest centroid. Each centroid is recalculated as the mean of its points. The assignment and update are repeated until the assignments do not change. The result is k groups with their centroids.

### K-means: objective function
- Euclidean distance: `d(x, μ) = ‖x − μ‖ = √( Σ (xⱼ − μⱼ)² )` — Assignment: cᵢ = argmin_k ‖xᵢ − μ_k‖
- Centroid update: `μ_k = (1 / |C_k|) · Σ_{x ∈ C_k} x` — The mean minimizes the sum of squares within the group
- Objective function (inertia): `J = Σ_k Σ_{x ∈ C_k} ‖x − μ_k‖²` — Each iteration does not increase J: it converges to a local minimum
> Narration: The distance is Euclidean, and each point is assigned to the centroid that minimizes that distance. The centroid is updated as the mean of the points in its group, which minimizes the sum of squares. The objective function, or inertia, is the sum of the squared distances of each point to its centroid. Each iteration does not increase it, so it converges to a local minimum.

### Example 1D: points 1, 2, 3, 10, 11, 12 · k = 2 · start μ₁ = 1, μ₂ = 10
| Passed | Result |
|---|---|
| Assignment | Grupo 1: {1, 2, 3} · Grupo 2: {10, 11, 12} |
| Update | μ₁ = (1+2+3)/3 = 2 · μ₂ = (10+11+12)/3 = 11 |
| New assignment | No changes → converges |
| J | (1² + 0² + 1²) + (1² + 0² + 1²) = 4 |

*Note:* If the start were different, it could remain at a worse local minimum
> Narration: With the points one, two, three, ten, eleven and twelve, and k equal to two, with initial centroids one and ten, the assignment forms group one with one, two and three, and group two with ten, eleven and twelve. The centroids become two and eleven. The new assignment doesn't change, so it converges. Inertia is two plus two, equals four. With another start it could remain at a worse local minimum.

### Choose k and limitations
- **Elbow Method**: Plot **J vs k** and look for the point where the improvement flattens out
- **Silhouette**: measures how well separated each point is from other groups
- **K-means++**: initialization that **spreads** the centroids and improves the result
- Sensitive to **scale** (normalize variables) and **outliers**
- It assumes **spherical groups** of similar size; you have to **set k** beforehand
> Narration: To choose k you use the elbow method, which plots inertia against k and looks for where the improvement flattens out, or the silhouette coefficient, which measures how well separated each point is from other groups. K means plus plus initializes the sparse centroids and improves the result. The algorithm is sensitive to scale, so the variables are normalized, and to outliers. It assumes spherical groups of similar size, and k must be set beforehand.

### Quiz: K-means is a learning algorithm:
- a) Supervised
- b) Unsupervised
- c) For reinforcement
- d) Semi-supervised with tags
**Correct: b** — Cluster data without labels: unsupervised learning.

### Quiz: In K-means, the new centroid of a cluster is calculated as:
- a) The furthest point
- b) The first point of the group
- c) The median of k
- d) The average of the group's points
**Correct: d** — μ_k = average of the points assigned to group k.

### Quiz: A common method for choosing the number of groups k is:
- a) The elbow method
- b) Bayes' theorem
- c) The chain rules
- d) The RBF kernel
**Correct: a** — We look for the elbow in the curve of inertia against k.

### Case study
**Prompt:** 2D points: A(1, 1), B(2, 1), C(4, 3), D(5, 4). With k = 2 and initial centroids μ₁ = (1, 1) and μ₂ = (5, 4), perform a K-means iteration: assign, recompute the centroids, and compute J.
**Solution:**
- A: d₁ = 0, d₂ = 5 → **group 1** · B: d₁ = 1, d₂ ≈ 4.24 → **group 1**
- C: d₁ ≈ 3.61, d₂ ≈ 1.41 → **group 2** · D: d₂ = 0 → **group 2**
- **μ₁** = ((1+2)/2, (1+1)/2) = **(1.5, 1)**
- **μ₂** = ((4+5)/2, (3+4)/2) = **(4.5, 3.5)**
- **J** = 0.25 + 0.25 + 0.5 + 0.5 = **1.5**

### Exam summary
- **Supervised**, **unsupervised**, **semi-supervised**, **by reinforcement**
- **K-means**: assign to nearest → **recalculate mean**
- **J = ΣΣ ‖x − μ_k‖²** (inertia), converges to local minimum
- **Choose k**: elbow, silhouette · **k-means++** to start
- Sensitive to **scale**, **outliers**, **spherical** groups
> Narration: Takeaway to the exam: There is supervised, unsupervised, semi-supervised, and reinforcement learning. K means maps each point to the nearest centroid and recalculates the centroids as the mean. It minimizes inertia, the sum of distances squared, and converges to a local minimum. Elbow and silhouette are used to choose k, and K means plus plus improves initialization. It is sensitive to scale, outliers, and assumes spherical groups.

