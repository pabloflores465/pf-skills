<!-- hash: 6938e3a96806 -->
# Free Configuration Course 2 (Data Analysis) — summary

All videos in this course have a notice in INDICE.md: script based on the course syllabus and general knowledge, without class slides.

## 01 - Probability, sets and combinatorics
(source: general knowledge)

**Key concepts**
- Sets: union A ∪ B, intersection A ∩ B, complement Aᶜ, difference A \ B; De Morgan: (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ, (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ. Events = sets of outcomes; Ω = sample space.
- Kolmogorov axioms: P(A) ≥ 0, P(Ω) = 1, additivity for disjoint events; hence 0 ≤ P(A) ≤ 1 and P(Aᶜ) = 1 − P(A).
- Sum rule: P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Equiprobable: favorable/possible (sum 7 with two dice = 6/36).
- Conditional: P(A|B) = P(A ∩ B)/P(B), with P(B) > 0; independence: P(A ∩ B) = P(A)·P(B).
- Bayes: P(A|B) = P(B|A)·P(A)/P(B), with P(B) from the law of total probability. Spam filter example: prior 0.30, P(word|spam) = 0.6, P(word|not spam) = 0.1 → P(word) = 0.25 → posterior 0.72.
- Combinatorics: nPr = n!/(n−r)! (order matters), nCr = n!/(r!(n−r)!), nCr = nPr/r!, with repetition nʳ, 2ⁿ subsets. Example: 5P3 = 60, 5C3 = 10.

**Rules for a software product**
- Calculate P(A ∪ B) by subtracting the intersection; do not add probabilities of events that are not disjoint.
- Treat two events as independent only if P(A ∩ B) = P(A)·P(B) holds in the data.
- A Bayesian classifier (e.g. a spam filter) must compute the posterior with total probability in the denominator and start from an explicit prior.
- Choose permutations when order matters (distinct positions) and combinations when it does not (committees).

**Suggested artifacts**
- Set operations table with De Morgan.
- Bayes calculation of the spam filter (prior → posterior).
- Combinatorics table with n = 5, r = 3; practical case 8C3 = 56, 8P3 = 336, P = 21/56 = 0.375.

## 02 - Random variables and distributions
(source: general knowledge)

**Key concepts**
- Discrete: PMF p(x) = P(X = x); continuous: PDF f(x) ≥ 0, ∫f = 1, P(X = x) = 0; CDF F(x) = P(X ≤ x), non-decreasing, from 0 to 1.
- E[X] = Σ x·p(x); E[aX + b] = aE[X] + b; Var(X) = E[X²] − (E[X])²; Var(aX + b) = a²Var(X); the variance of a sum only adds if X and Y are independent.
- Distributions (mean; variance): Bernoulli(p) p; p(1−p) · Binomial(n,p) np; np(1−p) · Poisson(λ) λ; λ · Normal(μ,σ²) μ; σ² · Exponential(λ) 1/λ; 1/λ².
- Binomial P(X=k) = C(n,k)pᵏ(1−p)ⁿ⁻ᵏ; Poisson P(X=k) = e^(−λ)λᵏ/k!; standardization Z = (X − μ)/σ; 68-95-99.7 rule.
- Examples: Bin(10, 0.3) P(X=3) ≈ 0.267; Poisson(4) P(X=2) ≈ 0.147; N(100,15²) P(X<115) ≈ 0.841.

**Rules for a software product**
- Model requests per second as Poisson(λ) and the time between events as exponential with mean 1/λ.
- Express latency objectives as the probability of exceeding a threshold: z = (threshold − μ)/σ and P = 1 − Φ(z) (with μ = 200 ms, σ = 40 ms, P(latency > 280 ms) ≈ 2.3 %).
- Do not add variances of metrics that are not independent.

**Suggested artifacts**
- Table of common distributions with mean and variance.
- Calculation of E[X], Var and σ for a given PMF (2.1; 0.49; 0.7).
- Practical case calculation: Poisson for requests and normal latency queue.

## 03 - Central limit theorem and pseudorandom numbers
(source: general knowledge)

**Key concepts**
- CLT: X₁…Xₙ i.i.d. with finite variance → X̄ ≈ N(μ, σ²/n); standard error SE = σ/√n (quadrupling n halves the error); practical rule n ≥ 30 (more if the distribution is very skewed).
- LLN: X̄ₙ → μ (the value it converges to); CLT: shape and dispersion of X̄ (useful for confidence intervals and hypothesis tests).
- 95 % CI: x̄ ± 1.96·SE (example 50 ± 1.96·2 = (46.08, 53.92)).
- PRNG: deterministic, seed (same seed → same sequence), huge period, quality = uniformity, apparent independence and passing test batteries.
- LCG: X_{n+1} = (a·Xₙ + c) mod m, U = Xₙ/m; period ≤ m, visible patterns.
- Mersenne Twister MT19937: state of 624 32-bit words, period 2^19937 − 1, NOT cryptographically secure; for cryptography a CSPRNG is used.
- Inverse transform X = F⁻¹(U); exponential X = −ln(1 − U)/λ; Box–Muller Z = √(−2 ln U₁)·cos(2πU₂).

**Rules for a software product**
- Use a CSPRNG (never Mersenne Twister or LCG) for tokens, passwords, keys or any security value.
- Fix and record the seed in experiments, simulations and tests so that they are reproducible.
- Report averaged metrics (e.g. load time) with their standard error σ/√n and use n ≥ 30 samples before applying the normal approximation.

**Suggested artifacts**
- LLN vs CLT comparison table.
- Load time case calculation: μ = 3 s, σ = 1.2 s, n = 64 → SE = 0.15, P(X̄ > 3.3) ≈ 0.0228.
- LCG trace (a = 5, c = 3, m = 16, X₀ = 7 → 6, 1, 8, 11) and exponential transformation (≈ 0.235).

## 04 - Simple and multiple linear regression (assumptions)
(source: general knowledge)

**Key concepts**
- Simple: Y = β₀ + β₁X + ε, ε ~ N(0, σ²); β₁ = Cov(X,Y)/Var(X), β₀ = Ȳ − β₁X̄.
- Multiple: β̂ = (XᵀX)⁻¹Xᵀy; β_j = expected change in Y per unit of X_j with the others fixed.
- R² = 1 − SSE/SST (never decreases when adding variables); R²_aj = 1 − (1 − R²)(n − 1)/(n − p − 1).
- LINE assumptions + no multicollinearity: linearity (residuals vs fitted), independence (Durbin–Watson ≈ 2), normality (Q–Q), homoscedasticity (Breusch–Pagan), multicollinearity (VIF > 5–10; VIF = 1/(1 − R_j²)).
- Funnel-shaped residuals = heteroscedasticity; remedies: log(Y), weighted least squares, robust errors.

**Rules for a software product**
- Every regression model that goes into production must come with a documented diagnosis of the assumptions (residuals, Q–Q, Durbin–Watson, VIF).
- Compare models with adjusted R², not with R².
- Flag as multicollinear and review any predictor with VIF > 5–10.

**Suggested artifacts**
- Assumptions table with its checking test.
- Residuals vs fitted plot and Q–Q plot.
- Prediction and residual calculation (ŷ = 64, e = −4) and of R²_aj (≈ 0.763) and VIF (= 10).

## 05 - L1 and L2 regularization
(source: general knowledge)

**Key concepts**
- Ridge (L2): min ‖y − Xβ‖² + λΣβⱼ², β̂ = (XᵀX + λI)⁻¹Xᵀy; shrinks, almost never yields zeros; Gaussian prior; circular region.
- Lasso (L1): min ½‖y − Xβ‖² + λΣ|βⱼ|; drives coefficients exactly to 0 (variable selection); Laplace prior; diamond region with corners on the axes.
- Elastic Net: mixes L1 and L2 with α; useful with correlated predictors.
- A centered variable: Ridge Sxy/(Sxx + λ); Lasso max(Sxy − λ, 0)/Sxx (with Sxy = 12, Sxx = 8, λ = 8: 0.75 and 0.50).
- p > n or multicollinearity → regularize.

**Rules for a software product**
- Standardize the predictors (mean 0, deviation 1) before regularizing.
- Do not penalize the intercept β₀.
- Choose λ with a grid on a logarithmic scale and k-fold cross-validation; apply the one-standard-error rule.
- With more predictors than observations, use Lasso (few relevant variables) or Elastic Net (correlated predictors).

**Suggested artifacts**
- Ridge vs Lasso coefficient table for λ = 0, 2, 4, 8, 12.
- Geometric circle vs diamond diagram.
- Cross-validation error curve vs λ.

## 06 - Logistic regression and classification metrics
(source: general knowledge)

**Key concepts**
- P(Y=1|x) = 1/(1 + e^−(β₀ + Σβⱼxⱼ)); default threshold 0.5; logit ln[p/(1−p)] linear; odds ratio OR = e^β (e^0.7 ≈ 2.01).
- Confusion matrix: accuracy (TP+TN)/n, precision TP/(TP+FP), recall TP/(TP+FN), specificity TN/(TN+FP), F1 = 2PR/(P+R), FPR = 1 − specificity.
- Example TP 60, FP 20, FN 15, TN 105: accuracy 0.825, precision 0.75, recall 0.80, specificity 0.84, F1 ≈ 0.774.
- Raising the threshold → more precision, less recall; lowering it → the opposite.
- ROC: TPR vs FPR; AUC 0.5 = chance, 1 = perfect; AUC = P(score of a positive > that of a negative).

**Rules for a software product**
- Choose the decision threshold according to the cost of errors and document it; in fraud or health, prioritize recall.
- Do not evaluate a classifier with accuracy alone; with imbalanced classes report precision–recall and F1.
- Report the confusion matrix and AUC of every deployed classifier.

**Suggested artifacts**
- Confusion matrix with all metrics calculated.
- ROC curve with AUC and precision–recall curve.
- Logit → p → odds table (z = −2 + 0.7x); pairwise AUC calculation (3 of 4 = 0.75).

## 07 - Cross-validation and k-means
(source: general knowledge)

**Key concepts**
- k-fold: k blocks, train with k−1, validate with 1, repeat k times; each observation validates exactly once; CV_k = (1/k)ΣErrorᵢ; SE ≈ s/√k.
- Grid cost = combinations × k (4 values of λ × 5 blocks = 20 fits).
- Variants: k = 5 or 10 (general use), stratified (imbalanced classes), LOOCV (k = n, little data, costly), time series (train with the past, validate with the future).
- Data leakage: e.g. normalizing with data that is later used for validation; preprocess inside each block.
- k-means: k centroids (k-means++), assign to the nearest one, recompute means, repeat; minimizes J = ΣΣ‖x − μ_k‖².
- Choosing k: elbow method (drops 60, 20, 3, 2 → elbow at k = 3); silhouette s = (b − a)/max(a, b): near 1 well clustered, near 0 boundary, negative misassigned.

**Rules for a software product**
- Fit all preprocessing (normalization, imputation) only with the training data of each block.
- Use the final test set only once, when model selection is finished.
- With temporal data, always validate with data later than the training data.
- Use stratified validation in imbalanced classification.
- Report the CV error as mean ± SE (e.g. 5.0 ± 0.35).

**Suggested artifacts**
- MSE table per block with mean, s and SE.
- Elbow plot (inertia vs k) and silhouette calculation.
- k-means trace over points 1, 2, 6, 7 (centroids 1.5 and 6.5, J = 1.0).

## 08 - Matrix factorization and PCA
(source: general knowledge)

**Key concepts**
- LU (A = LU): solve Ax = b and determinant; factor once and reuse for many b.
- QR (A = QR, QᵀQ = I, R upper triangular): stable least squares; Gram–Schmidt.
- Eigendecomposition A = VΛV⁻¹ (basis of PCA); SVD A = UΣVᵀ (PCA, compression, recommendation).
- PCA: center/standardize → C = XᵀX/(n − 1) → eigenvalues and eigenvectors → sort (PC₁ = largest λ) → Z = XW.
- Explained variance λ_k/Σλ_j; retain up to ≈ 80–95 % cumulative or by the elbow of the scree plot.
- SVD relationship: λ_k = σ_k²/(n − 1); in practice PCA is computed with SVD (more stable).
- Example C = [[3,1],[1,3]]: λ = 4 and 2, PC₁ explains 66.7 %.

**Rules for a software product**
- Center and standardize the variables before applying PCA.
- Compute PCA with SVD, not by inverting matrices directly.
- Set the number of components by an explicit cumulative variance threshold (e.g. ≥ 90 %).
- To solve many systems with the same matrix, factor once (LU) and reuse.

**Suggested artifacts**
- Step-by-step LU and QR calculation.
- Scree plot with cumulative explained variance.
- Table of eigenvalues, eigenvectors and projection.

## Application to the MVP
The course covers statistics and data science; it applies to the MVP only if the product generates random numbers, measures performance or includes predictive models. By priority:
1. Generate tokens, passwords and keys with a CSPRNG; never use Mersenne Twister or LCG for security.
2. Define latency objectives as queue probability (P(latency > threshold)) and model the request load as Poisson(λ).
3. Report averaged performance metrics with their standard error σ/√n and at least 30 samples.
4. Fix and record seeds in tests, simulations and experiments so that they are reproducible.
5. If there is a classifier: threshold chosen by cost of errors, with confusion matrix, precision, recall, F1 and AUC; never accuracy alone with imbalanced classes.
6. Avoid data leakage: preprocess inside each CV block, use the test set only once and validate with future data in time series.
7. If there is regression: standardize, regularize (λ by CV) and document the assumption diagnosis (residuals, VIF).
8. If there is user segmentation: k-means with k chosen by elbow and silhouette; reduce dimensionality with PCA computed by SVD.
