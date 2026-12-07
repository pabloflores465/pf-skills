# Intelligent Systems

Videos: 8. Name in the specs: Intelligent Systems.

## 01 - Intelligent systems- classification and representation of knowledge
*Spec:* `specs/Intelligent Systems - 01 - Intelligent systems- classification and representation of knowledge.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Intelligent systems: classification and representation of knowledge
*Types of systems, ways of representing knowledge and rule-based systems*
<sub>Intelligent Systems · Topic 1</sub>
> Narration: In this video we see what characterizes an intelligent system, how they are classified, the ways of representing knowledge, and how a rule-based system with forward and backward chaining works.

### Characteristics of an intelligent system
- **Learn** from experience or data
- **Reason**: infers conclusions from knowledge
- **Adapts** to changing environments
- Handles **uncertainty** and incomplete information
- Solve problems where traditional methods **do not give results in reasonable times**
> Narration: An intelligent system learns from experience or data, reasons and infers conclusions from knowledge, and adapts to changing environments. It also handles uncertainty and incomplete information, and solves problems where traditional methods do not give results in reasonable times.

### Classification of intelligent systems
| guy | Idea | Examples |
|---|---|---|
| Symbolic | Explicit rules and logic | Expert systems |
| Connectionists | They learn from data | Neural networks, SVM |
| Evolutionary | Selection, crossover, mutation | Genetic algorithms |
| Diffuse | Degrees of truth 0–1 | fuzzy control |
| Hybrids | They combine approaches | Neuro-diffuse |

*Note:* Key distinction: symbolic (explicit knowledge) vs connectionist (knowledge in learned weights)
> Narration: Knowledge-based, or symbolic, systems use explicit rules and logic, like expert systems. Connectionists learn from data with networks of simple units: neural networks, S V M, and deep learning. Evolutionaries optimize with selection, crossover and mutation, like genetic algorithms. The diffuse reason with degrees of truth between zero and one. And hybrids combine approaches, such as neuro-fuzzy. The key distinction is symbolic, with explicit knowledge, versus connectionist, with knowledge in learned weights.

### Knowledge representation
| shape | Description | Example |
|---|---|---|
| Production rules | IF condition THEN action/conclusion | IF fever AND cough THEN flu |
| logical | Propositional and first order | ∀x Human(x) → Mortal(x) |
| Semantic networks | Nodes (concepts) and arcs (relationships) | Canary —is-a→ Bird —has→ Wings |
| Frames | Items with slots and inheritance | Frame 'Bird': flies = yes, legs = 2 |
| Ontologies | Concepts and formal relationships of a domain | Medical taxonomies |

*Note:* Good representation: expressive, inferable, efficient and maintainable
> Narration: Production rules have the form if condition then conclusion. Logic can be propositional or first order. Semantic networks use nodes for concepts and arcs for relationships, for example canary is a bird, and the bird has wings. Frames are objects with slots and inheritance. And ontologies formally define concepts and relationships of a domain. A good representation must be expressive, inferable, efficient and maintainable.

### Architecture of a rules-based system
**Rule Base → working memory → inference engine → Explanation → User**
- **Rule Base**: IF-THEN Knowledge
- **working memory**: Current events
- **inference engine**: reason
- **Explanation**: Why?
- **User**: Interface
*The inference engine combines rules with facts to derive new conclusions*
> Narration: A rule-based system has a knowledge base with if-then rules, a working memory with current facts, an inference engine that reasons, an explanation module that tells why a conclusion was reached, and a user interface. The inference engine combines rules with facts to derive new conclusions.

### Forward and reverse chaining
**Forwards**
- Guided by **data** (data-driven)
- Start from the **facts** and apply rules
- It stops because there are no **applicable rules**
- Useful for **monitoring and diagnosis**
**Backward**
- Guided by the **goal** (goal-driven)
- Start from the **hypothesis** and look for its premises
- Ask only what is **necessary**
- Useful for **verifying** a specific conclusion
> Narration: In forward chaining, guided by data, you start from the facts and apply the rules whose conditions are met, until there are no more applicable rules. It is useful for monitoring and diagnosis. In backward chaining, guided by the goal, we start from the hypothesis and look for the premises that support it, asking only what is necessary. It is useful to verify a specific conclusion.

### Quiz: Forward chaining is reasoning guided by:
- a) The goal
- b) The user
- c) The data (facts)
- d) chance
**Correct: c** — Start from the facts and derive new conclusions.

### Quiz: The two core components of a rules-based expert system are:
- a) Knowledge base and inference engine
- b) Database and compiler
- c) Neural network and GPU
- d) Sensor and actuator
**Correct: a** — Rules (knowledge) + mechanism that applies them (inference).

### Quiz: A representation with nodes (concepts) and arcs (relationships) is one:
- a) Production rule
- b) Relational database
- c) Binary ontology
- d) semantic network
**Correct: d** — Semantic networks represent concepts and their relationships.

### Case study
**Prompt:** Rules: R1: A ∧ B → C · R2: C → D · R3: D ∧ E → F. Initial facts: A, B, E. (a) Apply forward chaining. (b) Verify goal F with backward chaining.
**Solution:**
- **Forward**: R1 fires (A, B) → **C**
- R2 fires (C) → **D** · R3 fires (D, E) → **F**
- Final Facts: **A, B, E, C, D, F**
- **Back**: goal F ← R3 needs **D** and **E**
- E is fact ✓ · D ← R2 needs **C** ← R1 needs **A, B** (facts ✓) → **F verified**

### Exam summary
- Intelligent system: **learns, reasons, adapts**
- Types: **symbolic, connectionist, evolutionary, diffuse, hybrid**
- Representation: **rules, logic, semantic networks, frameworks, ontologies**
- SBR = **knowledge base + inference engine**
- **Forward** (data) vs **back** (meta)
> Narration: Takeaway to the exam: an intelligent system learns, reasons and adaptations. They are classified as symbolic, connectionist, evolutionary, diffuse and hybrid. Knowledge is represented with rules, logic, semantic networks, frameworks and ontologies. A rule-based system has a knowledge base and an inference engine. And the chaining can be forward, guided by the data, or backward, guided by the goal.

## 02 - Support Vector Machines (SVM)
*Spec:* `specs/Intelligent Systems - 02 - Support Vector Machines (SVM).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Support Vector Machines (SVM)
*Dual form, kernels, soft margin and multiclass classification*
<sub>Intelligent Systems · Topic 2</sub>
> Narration: In this video we review support vector machines from the perspective of intelligent systems: the maximum margin, the dual form with support vectors, the soft margin, kernels, and how to extend them to various classes.

### Maximum margin: primal form and dual form
- Primal (hard margin): `min ½‖w‖²   sujeto a   yᵢ(wᵀxᵢ + b) ≥ 1` — Margin = 2/‖w‖ · y ∈ {+1, −1}
- Dual: `max Σαᵢ − ½ ΣΣ αᵢαⱼ yᵢyⱼ (xᵢᵀxⱼ)   with αᵢ ≥ 0,  Σαᵢyᵢ = 0` — Data appears only as dot products: allows using kernels
- Recover the model: `w = Σ αᵢ yᵢ xᵢ   ·   f(x) = Σ αᵢ yᵢ (xᵢᵀx) + b` — Support vectors: the xᵢ with αᵢ > 0
> Narration: In the primal form, one-half the norm of w squared is minimized with the constraint y i times w transposed x i plus b, greater than or equal to one. The margin is two over the norm of w. In the dual form, the sum of the alpha minus one-half of the double sum of alpha i alpha j and i and j times the dot product of x i and x j is maximized, with alpha greater than or equal to zero and the sum of alpha times y equal to zero. The data appears only as dot products, which allows kernels to be used. The model is recovered with w equal to the sum of alpha i and i x i, and the support vectors are the points with alpha greater than zero.

### Example 1D: x = 1 (y = −1) · x = 3 (y = +1)
| elements | Calculation | Result |
|---|---|---|
| Dual constraint | α₁·(−1) + α₂·(+1) = 0 | α₁ = α₂ = α |
| Weights | w = α(+1)(3) + α(−1)(1) = 2α | w = 2α |
| Margin (both active points) | y(wx + b) = 1 → w·3 + b = 1 and w·1 + b = −1 | w = 1, α = 0.5 |
| Bias | b = 1 − w·3 | b = −2 |
| Border and margin | f(x) = x − 2 = 0 · margin = 2/\|w\| | x = 2 · margen = 2 |

*Note:* Both points are support vectors (α > 0)
> Narration: With one point in x equal to one of class minus one and another in x equal to three of class plus one: the dual constraint forces alpha one to be equal to alpha two, let's call it alpha. So w is two alpha. Since both points are on the margin, w times three plus b is one and w times one plus b is minus one: w is equal to one, so alpha is zero point five. The bias is one minus three, minus two. The boundary is x equals two, and the margin is two. Both points are support vectors.

### Soft margin and kernels
| concept | Formula/idea | effect |
|---|---|---|
| Soft margin | min ½‖w‖² + C·Σξᵢ (ξᵢ = max(0, 1 − yᵢf(xᵢ))) | Large C: narrow margin; Small C: wide range |
| Polynomial kernel | K(x,z) = (xᵀz + c)^d | Curves of degree d |
| RBF Kernel | K(x,z) = exp(−γ‖x − z‖²) | large γ: very local boundary (overfitting) |
| Example | K(x,z) = (xᵀz + 1)², x = (1,2), z = (3,1) | xᵀz = 5 → K = 36 |

*Note:* C, γ and the kernel are chosen with cross validation (grid search)
> Narration: The soft margin minimizes one-half of the squared norm plus C times the sum of clearances, where the clearance is the hinge loss. A large C gives a narrow margin, and a small C gives a wide margin. The polynomial kernel is x transposed z plus c, to d, and gives curves of degree d. The R B F is e to the minus gamma times the distance squared, and with large gamma the boundary is very local, with the risk of overfitting. For example, with the polynomial of degree two, x equals one, two and z equals three, one, the dot product is five and K is thirty-six. C, gamma and the cross-validated kernel are chosen.

### Multiclass SVM (k classes)
| Strategy | Classifiers | Decision | With k = 4 / k = 5 |
|---|---|---|---|
| One against all (OvR) | k (class i vs the rest) | The class with the largest f(x) | 4 / 5 |
| One on one (OvO) | k(k − 1)/2 (one for each pair) | Majority vote | 6 / 10 |

*Note:* OvR: more unbalanced OvO: more classifiers, each with less data
> Narration: An SVM is binary, so for k classes there are two strategies. One against all trains k classifiers, each class against the rest, and the class with the highest value of f of x wins. One against one trains k times k minus one between two classifiers, one for each pair of classes, and decides by majority vote. With four classes there are four or six classifiers, and with five classes, five or ten. One against all is more unbalanced, and one against one uses more classifiers, but each with less data.

### Quiz: With the one-on-one strategy and 5 classes they train:
- a) 5 classifiers
- b) 10 classifiers
- c) 20 classifiers
- d) 4 classifiers
**Correct: b** — k(k − 1)/2 = 5·4/2 = 10.

### Quiz: In the dual form, the support vectors are the points with:
- a) All points
- b) α = 0
- c) The misclassified
- d) αᵢ > 0
**Correct: d** — Only αᵢ > 0 contribute to w = Σαᵢyᵢxᵢ.

### Quiz: A very large C in the soft margin produces:
- a) Narrow margin and risk of overfitting
- b) Very wide margin
- c) Does not support vector
- d) Always linear border
**Correct: a** — Big C penalizes violations a lot: narrow margin.

### Case study
**Prompt:** A system classifies 4 types of faults with SVM. (a) How many binary classifiers do you need with OvR and with OvO? (b) Using Example 1D (x = 1 is −1 and x = 3 is +1), classify x = 2.6 and calculate the margin.
**Solution:**
- **OvR**: k = **4** classifiers · **OvO**: 4·3/2 = **6**
- Example model: **f(x) = x − 2**
- f(2.6) = **0.6** > 0 → **clase +1**
- |f| < 1 → is **within the range** (between x = 1 and x = 3)
- Margin = 2/‖w‖ = **2**; distance to border = 0.6

### Exam summary
- **Primal**: min ½‖w‖² · **Dual**: only dot products → **kernels**
- **w = Σαᵢyᵢxᵢ**; support: **αᵢ > 0**
- **C** (soft margin) and **γ** (RBF) with **cross validation**
- **OvR**: k classifiers · **OvO**: k(k−1)/2
- Margen = **2/‖w‖**
> Narration: To bring to the examination: in the primal form a half of the norm of w squared is minimized, and in the dual the data appear only as dot products, which allows the use of kernels. The vector w is the sum of alpha i and i x i, and the support vectors have alpha greater than zero. C and gamma are chosen with cross validation. For multiple classes, one against all uses k classifiers and one against one uses k times k minus one between two. And the margin is two between the norm of w.

## 03 - Boltzmann machine and energy-based models
*Spec:* `specs/Intelligent Systems - 03 - Boltzmann machine and energy-based models.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Boltzmann machine and energy-based models
*Energy, temperature, RBM and contrastive divergence*
<sub>Intelligent Systems · Topic 3</sub>
> Narration: In this video we see the Boltzmann machine and energy-based models: the energy function, the Boltzmann distribution, the restricted Boltzmann machine, its training with contrastive divergence, and its relationship with Hopfield networks.

### Energy-based models
- Energy of a configuration s (binary units): `E(s) = − Σ_{i<j} wᵢⱼ sᵢ sⱼ − Σ bᵢ sᵢ` — Low energy settings = more likely
- Boltzmann distribution: `P(s) = e^(−E(s)/T) / Z` — T: temperature · Z = Σ e^(−E/T): partition function (normalizes)
- Stochastic activation of unit i: `P(sᵢ = 1) = σ(ΔEᵢ / T) = 1 / (1 + e^(−ΔEᵢ/T))` — ΔEᵢ: energy difference between sᵢ = 0 and sᵢ = 1
> Narration: An energy-based model assigns an energy to each configuration: minus the sum of the weights times the products of the units, minus the biases times the units. Low power configurations are more likely. The Boltzmann distribution says that the probability is e to the minus the energy over T, divided by Z, the partition function that normalizes. Each unit is activated stochastically with the sigmoid of the energy difference between T.

### Effect of temperature (ΔE = 2)
| Temperature T | P(unit = 1) = σ(2 / T) | behavior |
|---|---|---|
| T → ∞ | → 0.5 | Totally random |
| T = 2 | σ(1) = 0.731 | Very exploratory |
| T = 1 | σ(2) = 0.881 | Moderate |
| T → 0 | → 1 | Deterministic (like Hopfield) |

*Note:* Simulated annealing: start with high T and cool to escape local minima
> Narration: Temperature controls randomness. With T very large, the probability tends to zero point five: totally random. With T equal to two and energy difference of two, the probability is the sigmoid of one, zero point seven hundred thirty-one. With T equal to one, zero point eight hundred eighty-one. And with T tending to zero, the unit becomes deterministic, as in a Hopfield network. Simulated annealing starts with high temperature and cools, to minimize local exhaust.

### Hopfield, Boltzmann and R.B.M.
**Hopfield**
- Binary units **deterministic**
- Minimizes **energy** (associative memory)
- May be trapped in **local minimum**
- No hidden units or temperature
**Boltzmann / RBM**
- **stochastic** units with temperature
- Units **visible and hidden**
- **RBM**: bipartite, **no connections within a layer**
- Learn a **probability distribution**
> Narration: The Hopfield network uses deterministic binary units, minimizes energy as associative memory, and can be trapped in local minima. It has no hidden units or temperature. The Boltzmann machine uses stochastic units with temperature, with visible and hidden units. The restricted machine, or R B M, is bipartite: it has no connections within the same layer. Learn a probability distribution.

### Restricted Boltzmann Machine (RBM)
- Energy: `E(v, h) = − aᵀv − bᵀh − vᵀ W h` — v: visible · h: hidden · a, b: biases · W: visible–hidden weights
- Joint probability: `P(v, h) = e^(−E(v,h)) / Z` — P(v) = Σₕ P(v, h) (marginal)
- Conditionals factorize (because there are no intra-layer connections): `P(hⱼ = 1 | v) = σ(bⱼ + Σᵢ vᵢ Wᵢⱼ)   ·   P(vᵢ = 1 | h) = σ(aᵢ + Σⱼ Wᵢⱼ hⱼ)` — Allows block Gibbs sampling: efficient
> Narration: In the R B M, the energy is minus a transposed v, minus b transposed h, minus v transposed by W times h. The joint probability is e at minus the energy, between Z, and the marginal probability is obtained by adding over the hidden ones. As there are no connections within a layer, the conditionals factor: the probability that a hidden one is worth one, given v, is the sigmoid of b j plus the sum of v i times W i j, and analogously for the visible ones. This allows for very efficient block Gibbs sampling.

### Training: contrastive divergence (CD-1)
1. **Positive phase: take v (data) and sample h ~ P(h | v)**
2. **Negative phase: rebuild v′ ~ P(v | h) and then h′ ~ P(h | v′)**
3. **Calculate ⟨v hᵀ⟩ in data and ⟨v′ h′ᵀ⟩ in reconstruction**
4. **Update: ΔW = ε ( ⟨v hᵀ⟩_data − ⟨v′ h′ᵀ⟩_recon )**
5. **Repeat in batches; stack RBM for deep networks (DBN)**
> Narration: Contrastive divergence training has five steps. In the positive phase, a data v is taken and h is sampled given v. In the negative phase v prime is reconstructed from h, and then h prime. Correlations are calculated in the data and in the reconstruction, and the weights are updated with epsilon for the difference between the two. It is repeated in batches, and R B M can be stacked to form deep belief networks.

### RBM example: 2 visible, 1 hidden · a = (0, 0) · b = −0.5 · W = (1, 1)
| Calculation | Result |
|---|---|
| P(h = 1 \| v = (1,1)) = σ(−0.5 + 2) | σ(1.5) = 0.818 |
| P(h = 1 \| v = (1,0)) = σ(−0.5 + 1) | σ(0.5) = 0.622 |
| P(h = 1 \| v = (0,0)) = σ(−0.5) | σ(−0.5) = 0.378 |
| E(v=(1,1), h=1) = −b − 2 | 0.5 − 2 = −1.5 → e^(1.5) = 4.48 |
| Z = 4 + (0.607 + 2·1.649 + 4.482) | ≈ 12.39 → P(v=(1,1), h=1) ≈ 0.362 |

*Note:* More visible actives push h = 1 and reduce its energy
> Narration: In the example of the R B M, with two visible, one hidden, a equals zero, b equals negative zero point five and W equals one, one: with v equals one, one, the probability of h equals one is the sigmoid of one point five, zero point eight hundred eighteen. With v equal to one, zero, the sigmoid of zero point five, zero point six hundred twenty-two. With v equal to zero, zero, the sigmoid of negative zero point five, zero point three hundred seventy-eight. The energy of v equals one, one with h equals one is minus one point five, and e at one point five is four point forty-eight. Adding all the configurations, Z is about twelve point thirty-nine, and the joint probability is about zero point three hundred sixty-two.

### Quiz: In an RBM, the restriction is that:
- a) There are no hidden units
- b) All units connect to each other
- c) No connections within the same layer
- d) The units are continuous
**Correct: c** — There are only visible-hidden connections: bipartite graph.

### Quiz: At P(s) = e^(−E(s)/T) / Z, the constant Z is:
- a) The partition function (normalization)
- b) The temperature
- c) The minimum energy
- d) The number of units
**Correct: a** — Z sums e^(−E/T) over all configurations.

### Quiz: When T → 0, a Boltzmann unit behaves as follows:
- a) totally random
- b) With probability 0.5
- c) Energy independent
- d) Deterministic
**Correct: d** — With T → 0, σ(ΔE/T) tends to 0 or 1.

### Case study
**Prompt:** With the RBM of the example (a = (0,0), b = −0.5, W = (1,1)) and v = (1, 0): calculate P(h = 1 | v). Then, for a unit with ΔE = 2 and T = 1, calculate P(unit = 1) and say what happens if T drops to 0.1.
**Solution:**
- **P(h = 1 | v = (1,0))** = σ(b + v₁W₁ + v₂W₂) = σ(−0.5 + 1 + 0) = σ(0.5) ≈ **0.622**
- Unit with **ΔE = 2, T = 1**: P = σ(2) = 1/(1 + e⁻²) ≈ **0.881**
- With **T = 0.1**: P = σ(20) ≈ **1.000**
- Lower T → **almost deterministic** behavior
- Greater T → more **exploration** (useful for escaping local minima)

### Exam summary
- **P(s) = e^(−E/T)/Z**: low energy = more likely
- **Boltzmann**: stochastic units · **Hopfield**: deterministic
- **RBM**: bipartite, conditionals **σ(·)** factor
- **CD-1**: ΔW = ε(⟨vhᵀ⟩_data − ⟨v′h′ᵀ⟩_recon)
- **High T** explore · **T → 0** deterministic (annealed)
> Narration: To bring to the exam: the probability of a configuration is e to the minus E over T, over Z, and the low energy ones are more probable. Boltzmann uses stochastic units, and Hopfield uses deterministic units. The R B M is bipartite and its conditionals are sigmoids that factor. Contrastive divergence updates the weights with the difference between the correlations in the data and in the reconstruction. And a high temperature explores, while at zero temperature it is deterministic.

## 04 - Entropy, cross entropy and cross correlation
*Spec:* `specs/Intelligent Systems - 04 - Entropy, cross entropy and cross correlation.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Entropy, cross entropy and cross correlation
*Measure information, compare distributions and compare signals*
<sub>Intelligent Systems · Topic 4</sub>
> Narration: In this video we look at Shannon entropy, cross entropy, and K L divergence for comparing distributions, and cross correlation for comparing signals, which is the basis of convolutions in convolutional neural networks.

### Shannon entropy
- Definition (in bits): `H(X) = − Σ p(x) · log₂ p(x)` — Average uncertainty measures the expected information per symbol
- Properties: `0 ≤ H(X) ≤ log₂ n` — Minimum (0) if a result is certain · maximum if it is uniform
- Event information: `I(x) = − log₂ p(x)` — Rare events provide more information (surprise)
> Narration: Shannon entropy is minus the sum of p of x times the base two logarithm of p of x, and is measured in bits. It is the average uncertainty or expected information per symbol. It is between zero and the logarithm of n: zero if a result is certain, and maximum if the distribution is uniform. The information of an event is minus the logarithm of its probability: rare events provide more information.

### Examples of entropy
| p distribution | Calculation | H (bits) |
|---|---|---|
| (1, 0, 0) | Sure result | 0 |
| (0.5, 0.25, 0.25) | 0.5·1 + 0.25·2 + 0.25·2 | 1.5 |
| 4 symbol uniform | 4 · (¼ · 2) | 2 |
| Fair Coin (0.5, 0.5) | 2 · (½ · 1) | 1 |
| Biased currency (0.9, 0.1) | 0.137 + 0.332 | ≈ 0.469 |

*Note:* More uniform → more uncertainty → higher entropy
> Narration: A certain outcome has zero entropy. With zero point five, zero point twenty-five, and zero point twenty-five, the entropy is zero point five times one, plus two times zero point twenty-five times two: one point five bits. A uniform distribution of four symbols has two bits. A fair coin, a bit. And a skewed coin with zero point nine and zero point one, close to zero point four hundred and sixty-nine bits. The more uniform, the greater entropy.

### Cross entropy and KL divergence
- Cross entropy (p real, q model): `H(p, q) = − Σ p(x) · log₂ q(x)` — Average bits if encoded with q data following p
- Kullback–Leibler divergence: `D_KL(p ‖ q) = H(p, q) − H(p) = Σ p · log₂(p / q)` — ≥ 0 · = 0 only if p = q · is not symmetric
- Loss in classification: `L = − Σ yₖ · log q_k   (etiqueta one-hot)` — Minimize cross entropy ≡ minimize D_KL ≡ maximum likelihood
> Narration: The cross entropy between the real distribution p and the model q is minus the sum of p times the logarithm of q: the average bits when encoding with q data that follows p. The Kullback Leibler divergence is the cross entropy minus the entropy of p. It is always greater than or equal to zero, it is zero only if p is equal to q, and it is not symmetric. In classification, the loss is minus the sum of the label times the log of the prediction. Minimizing it is equivalent to minimizing the divergence K L and maximum likelihood.

### Example: p = (0.5, 0.25, 0.25) · q = (0.25, 0.25, 0.5)
| Magnitude | Calculation | Value (bits) |
|---|---|---|
| H(p) | 0.5·1 + 0.25·2 + 0.25·2 | 1.5 |
| H(p,q) | 0.5·2 + 0.25·2 + 0.25·1 | 1.75 |
| D_KL(p ‖ q) | H(p, q) − H(p) | 0.25 |
| D_KL(q ‖ p) | 0.25·(−1) + 0.25·0 + 0.5·(+1) | 0.25 (match here) |

*Note:* In general D_KL(p‖q) ≠ D_KL(q‖p)
> Narration: With p equal to zero point five, zero point twenty-five, zero point twenty-five, and q equal to zero point twenty-five, zero point twenty-five, zero point five: the entropy of p is one point five bits. The cross entropy is zero point five times two, plus zero point twenty-five times two, plus zero point twenty-five times one: one point seventy-five. The divergence K L is the difference, zero point twenty-five bits. In general the divergence is not symmetrical.

### Signal cross-correlation
- Discrete cross correlation: `r_xy[k] = Σₙ x[n] · y[n + k]` — Similarity between x and y shifted k samples
- Estimated delay: `k* = argmax_k r_xy[k]` — The peak indicates how much y is delayed with respect to x
- Convolution vs Correlation: `(x ∗ y)[k] = Σ x[n]·y[k − n]   ·   correlation = convolution without flipping y` — In CNNs, 'convolution' is actually cross-correlation
> Narration: Discrete cross-correlation is the sum of x of n times y of n plus k: it measures the similarity between x and y shifted by k samples. The estimated delay is the value of k where the correlation has its peak. The convolution is the same, but inverting one of the signals. In convolutional networks, what is called convolution is actually cross-correlation, with a kernel that slides over the input.

### Example: x = [1, 2, 3, 0] · y = [0, 1, 2, 3] (y[n] = x[n−1])
| Delay k | Calculation r_xy[k] | Worth |
|---|---|---|
| 0 | 1·0 + 2·1 + 3·2 + 0·3 | 8 |
| 1 | 1·1 + 2·2 + 3·3 + 0·0 | 14 (peak) |
| 2 | 1·2 + 2·3 | 8 |

*Note:* Peak at k = 1: signal y is 1 sample behind x
> Narration: With x equal to one, two, three, zero, and y equal to x lagged one sample, zero, one, two, three: with lag zero, the correlation is two plus six, eight. With delay one, one plus four plus nine, fourteen: the peak. Delayed two, two plus six, eight. The peak at k equal to one indicates that y is one sample behind x.

### Quiz: The entropy of a fair coin is:
- a) 0 bits
- b) 1 bit
- c) 2 bits
- d) 0.5 bits
**Correct: b** — H = −2·(½·log₂½) = 1 bit.

### Quiz: The KL divergence D_KL(p‖q) satisfies:
- a) It's always negative
- b) It is symmetrical
- c) It is worth H(p) + H(q)
- d) ≥ 0 and is 0 only if p = q
**Correct: d** — D_KL(p‖q) = H(p,q) − H(p) ≥ 0, with equality if p = q.

### Quiz: In convolutional networks (CNN), the operation called 'convolution' is actually:
- a) Cross correlation
- b) Fourier transformation
- c) A derivative
- d) A normalization
**Correct: a** — The nucleus slides without inverting: cross correlation.

### Case study
**Prompt:** p = (0.5, 0.5) is the current distribution of a coin and a model predicts q = (0.9, 0.1). Calculate H(p), the cross entropy H(p, q) and D_KL(p‖q). Then, with x = [1, 2, 3, 0] and y = [0, 1, 2, 3], determine the delay.
**Solution:**
- **H(p)** = 1 bit
- **H(p, q)** = −[0.5·log₂0.9 + 0.5·log₂0.1] = 0.5·0.152 + 0.5·3.322 ≈ **1.737 bits**
- **D_KL(p‖q)** = 1.737 − 1 ≈ **0.737 bits** (the model is poorly calibrated)
- Correlation: r[0] = 8, **r[1] = 14**, r[2] = 8
- **Lag = 1 sample** (peak of correlation)

### Exam summary
- **H(X) = −Σ p·log₂ p**: maximum if uniform
- **H(p, q) = −Σ p·log q** · **D_KL = H(p, q) − H(p) ≥ 0**
- Cross entropy = classification **loss**
- **r_xy[k] = Σ x[n]·y[n+k]**: peak = delay
- CNN: **'convolution' = cross correlation**
> Narration: Takeaway: Shannon entropy is minus the sum of p times the logarithm of p, and is maximum if the distribution is uniform. The cross entropy is minus the sum of p times the logarithm of q, and the K L divergence is that cross entropy minus the entropy of p, always greater than or equal to zero. Cross entropy is used as a loss in classification. Cross correlation measures similarity between signals, and its peak indicates the delay. And in C N N, convolution is actually cross correlation.

## 05 - Recurrent networks- prediction and text generation
*Spec:* `specs/Intelligent Systems - 05 - Recurrent networks- prediction and text generation.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Recurrent networks: prediction and text generation
*RNN, LSTM, time series and temperature sampling*
<sub>Intelligent Systems · Topic 5</sub>
> Narration: In this video we see recurrent neural networks: how they process sequences with a hidden state, the vanishing gradient problem and L S T M gates, and their applications in time series prediction and text generation.

### The recurring network (RNN)
- hidden status: `hₜ = tanh( Wₓ·xₜ + W_h·hₜ₋₁ + b )` — Same weights at all time steps (shared)
- exit: `yₜ = W_y·hₜ + c` — Prediction at every step or just the last one
- Training: `BPTT: backpropagation through time` — The network is 'unrolled' in T steps and the chain rule is applied
> Narration: In a recurrent network, the hidden state h t is the hyperbolic tangent of W x times x t, plus W h times the previous state, plus a bias. The same weights are shared across all time steps. The output is W and for h t plus c, in each step or only in the last one. It is trained with backpropagation over time: the network is unrolled in T steps and the chain rule is applied.

### Example: h₀ = 0 · hₜ = tanh(0.5 ·xₜ + 0.8 ·hₜ₋₁) · x = (1, −1)
| Step t | Calculation | hₜ |
|---|---|---|
| 1 | tanh(0.5·1 + 0.8·0) = tanh(0.5) | 0.462 |
| 2 | tanh(0.5·(−1) + 0.8·0.462) = tanh(−0.130) | −0.129 |

*Note:* The h state summarizes the history of the sequence
> Narration: With h zero equal to zero and the rule h t equal to the hyperbolic tangent of zero point five times x t plus zero point eight times h above, and the sequence one, minus one: In step one, h one is the hyperbolic tangent of zero point five, zero point four hundred and sixty-two. In step two, it is the hyperbolic tangent of negative zero point five plus zero point eight times zero point four hundred sixty-two, that is, negative zero point thirteen: minus zero point one hundred twenty-nine. State h summarizes the history of the sequence.

### Fading or exploding gradient
**problem**
- The gradient traverses **T steps**: product of T factors
- Factor **< 1** → **fades**: 0.8^10 ≈ 0.11 · 0.8^50 ≈ 1.4·10⁻⁵
- Factor **> 1** → **explota**: 1.2^50 ≈ 9100
- Does not learn **long dependencies**
**Solutions**
- **LSTM** and **GRU**: gates that control the flow
- **Gradient clipping** (clipping) against explosion
- Proper initialization, **ReLU**, residual connections
- **Transformers**: attention instead of recurrence
> Narration: The gradient traverses T steps, as a product of T factors. If the factor is less than one, it vanishes: zero point eight to the tenth is close to zero point eleven, and at fifty, one point four times ten to the minus five. If it is greater than one, it explodes: one point two to the fifty is about nine thousand one hundred. Thus the network does not learn long dependencies. The solutions are L S T M and G R U, with gates, gradient clipping against explosion, and transformers, with attention instead of recurrence.

### LSTM: gates
- Gates (σ ∈ (0,1)): `fₜ = σ(·)  olvido  ·  iₜ = σ(·)  entrada  ·  oₜ = σ(·)  salida` — Each = σ(W·[hₜ₋₁, xₜ] + b)
- memory cell: `cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ gₜ     (gₜ = tanh(·), candidato)` — If fₜ ≈ 1: memory passes almost intact → stable gradient
- hidden status: `hₜ = oₜ ⊙ tanh(cₜ)` — GRU: 2 gates (refresh and reset), no separate cell
> Narration: The L S T M has three sigmoid gates: forget, input and output. The memory cell is the forgetting gate for the previous cell, plus the input gate for the candidate. If the forgetting gate is closed to one, the memory passes almost intact and the gradient is stable. The hidden state is the exit gate along the hyperbolic tangent of the cell. The G R U simplifies with two gates, update and reset, without a separate cell.

### Applications: prediction and text generation
| Task | Entry → exit | loss |
|---|---|---|
| Time series prediction | Window (x_{t−k}, …, x_{t−1}) → x_t | Mean square error (MSE) |
| Text generation | Previous text → distribution of the next token (softmax) | Cross entropy |
| Step by step generation | A token is sampled and fed again | — |

*Note:* Sampling with temperature: pᵢ = exp(zᵢ / T) / Σ exp(zⱼ / T)
> Narration: In time series prediction, one window of past values predicts the next, with root mean square error. In text generation, the previous text produces a distribution over the next token with softmax, with cross entropy. It is generated step by step: a token is sampled and fed back to the network. Temperature sampling divides the output values by T before applying softmax.

### Temperature when generating text: logits z = (2, 1, 0)
| T | Probabilities (softmax(z / T)) | effect |
|---|---|---|
| 0.5 | (0.867, 0.117, 0.016) | Almost deterministic, repetitive |
| 1 | (0.665, 0.245, 0.090) | Original distribution |
| 2 | (0.506, 0.307, 0.186) | More diverse and risky |

*Note:* T → 0: always the most probable (greedy) Large T: almost uniform
> Narration: With output values two, one, zero: with temperature zero point five, the probabilities are zero point eight hundred sixty-seven, zero point one hundred seventeen and zero point zero sixteen: almost deterministic and repetitive. With temperature one, the original distribution: zero point six hundred sixty-five, zero point two hundred forty-five and zero point ninety. And with temperature two, zero point five hundred six, zero point three hundred seven and zero point one hundred eighty-six: more diverse and risky.

### Quiz: Which LSTM mechanism combats gradient fading?
- a) The bias
- b) Batch normalization
- c) The gates and the memory cell
- d) The loss function
**Correct: c** — The cell with forget gate ≈ 1 preserves the gradient.

### Quiz: By lowering the temperature T in text generation, the sampling becomes:
- a) More deterministic
- b) More random
- c) uniform
- d) Impossible
**Correct: a** — Low T accentuates the most probable token.

### Quiz: A key feature of an RNN is that:
- a) Use a convolution kernel
- b) Only works with images
- c) you have no state
- d) Share the same weights at all time steps
**Correct: d** — The same weights are applied to each step in the sequence.

### Case study
**Prompt:** A scalar RNN uses h_t = tanh(0.5·x_t + 0.8·h_{t−1}) with h₀ = 0. Calculate h₁ and h₂ for x = (2, 1). Then, for logits z = (2, 1, 0), calculate the probabilities with T = 0.5 and decide whether T = 0.5 or T = 2 is better for generating creative text.
**Solution:**
- **h₁** = tanh(0.5·2 + 0) = tanh(1) ≈ **0.762**
- **h₂** = tanh(0.5·1 + 0.8·0.762) = tanh(1.110) ≈ **0.804**
- z/T with T = 0.5: (4, 2, 0) → e: (54.60, 7.389, 1), sum 62.99
- **Probabilities** ≈ **(0.867, 0.117, 0.016)** → almost deterministic
- **creative** text: **T = 2** (more diverse); T = 0.5 for **accurate** responses

### Exam summary
- **hₜ = tanh(Wₓxₜ + W_h hₜ₋₁ + b)**: shared weights
- **BPTT**; gradient **fades or explodes**
- **LSTM**: gates **f, i, o** and cell **cₜ** · **GRU**
- Prediction: window → next · text: **softmax** per token
- **Temperature**: Low T = deterministic, High T = diverse
> Narration: Takeaway: the recurrent network computes h t with hyperbolic tangent and shared weights, and is trained with backpropagation over time, where the gradient can fade or explode. The L S T M uses forget, input and output gates and a memory cell, and the G R U is a simplified version. They are used to predict time series and generate text with softmax per token. And temperature controls diversity: low is deterministic and high is diverse.

## 06 - AI Performance- MLPerf, GPU, and Power
*Spec:* `specs/Intelligent Systems - 06 - AI Performance- MLPerf, GPU, and Power.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### AI Performance: MLPerf, GPU, and Power
*How to measure and compare machine learning systems*
<sub>Intelligent Systems · Topic 6</sub>
> Narration: In this video we see how the performance of artificial intelligence systems is measured: the MLPerf benchmark, why GPUs accelerate machine learning, and how to compare speed, cost and energy consumption.

### MLPerf (MLCommons): standard AI benchmark
| Part | What does it measure? | Primary Metric |
|---|---|---|
| Training | Train a model to a target accuracy | Time to precision (time-to-train) |
| Inference | Serve predictions with an already trained model | Latency, performance (queries/s) |
| Power/energy | Consumption measured during execution | Energy per task, efficiency per watt |

*Note:* Common rules, models and fixed data sets → fair comparisons between hardware
> Narration: MLPerf, from MLCommons, is the standard artificial intelligence benchmark. In training it measures the time to train a model to a target accuracy. In inference it measures latency and performance in queries per second with an already trained model. And in power it measures energy consumption per task and efficiency per watt. Use common rules, models, and fixed data sets for fair comparisons between hardware.

### CPU vs GPU
**CPU**
- **Few powerful cores** (dozens)
- Optimized for **latency** and complex control
- Good at **sequential logic**
- Lower memory bandwidth
**GPU**
- Simple **Thousands of cores**
- Optimized for **parallel performance**
- Excellent in **matrix multiplication** (base of neural networks)
- High memory bandwidth; **tensor cores**
> Narration: The C P U has few powerful cores, is optimized for low latency and complex control, and is good at sequential logic, with lower memory bandwidth. The GPU has thousands of single cores and is optimized for parallel performance. It is excellent for matrix multiplication, the basis of neural networks, with high memory bandwidth and tensor cores.

### Accelerators and performance metrics
- **TPU / NPU / ASIC**: hardware specialized in neural network operations
- **Throughput**: samples or queries per second
- **Latency**: query response time (ms), key in real time
- **Time to Target Accuracy**: Full Training
- **Energy efficiency**: samples per second per watt · **energy = power × time**
> Narration: Accelerators such as T P U, N P U and A S I C are hardware specialized in neural network operations. The main metrics are performance, samples or queries per second; latency, the response time of a query, key in real time; time to target accuracy in training; and energy efficiency, samples per second per watt. Energy is power times time.

### Formulas to compare systems
- Acceleration (speedup): `S = T_base / T_new` — How many times faster is the new system?
- Amdahl's Law: `S = 1 / [ (1 − p) + p / s ]` — p: accelerable fraction · s: acceleration of that fraction · the rest limits
- Energy, efficiency and cost: `E = P · t   ·   η = efficiency / P   ·   cost = E · rate` — E in kWh if P in kW and t in hours
> Narration: The acceleration is the base time divided by the new time. Amdahl's law says that the total acceleration is one over one minus p, plus p over s, where p is the accelerable fraction and s its acceleration: the non-accelerable part limits the result. Energy is power times time, efficiency is performance times power, and cost is energy times rate.

### Example: train the same model to the same precision
| Metrics | GPU | CPU cluster | Comparison |
|---|---|---|---|
| power | 400 W | 200 W | GPU consumes more power |
| time | 2 hours | 8 p.m. | Acceleration S = 20/2 = 10× |
| Energy E = P·t | 0.4 kW · 2 h = 0.8 kWh | 0.2 kW · 20 h = 4 kWh | CPU spends 5x more energy |
| Cost (0.15 USD/kWh) | 0.12 USD | 0.60 USD | 5x cheaper on GPU |
| Inference (img/s per W) | 10 000 / 400 = 25 | 500 / 200 = 2.5 | 10x more efficient GPU |

*Note:* Higher instantaneous power ≠ higher total consumption: power × time matters
> Narration: To train the same model to the same accuracy, the GPU consumes four hundred watts for two hours, and the CPU cluster consumes two hundred watts for twenty hours. The acceleration is twenty times two, ten times. The energy of the G P U is zero point four kilowatts per two hours, zero point eight kilowatt hours, and that of the C P U, zero point two times twenty, four kilowatt hours: five times more. At fifteen cents per kilowatt hour, it costs twelve cents versus sixty. In inference, the GPU processes ten thousand images per second with four hundred watts, twenty-five per watt, and the CPU, five hundred and two hundred, two point five: ten times more efficient. Greater instantaneous power does not mean greater total consumption.

### Quiz: MLPerf is:
- a) A programming language
- b) A standard benchmark to measure AI performance
- c) A type of GPU
- d) A neural network framework
**Correct: b** — MLPerf (MLCommons) standardizes training and inference benchmarks.

### Quiz: Why do GPUs speed up neural network training?
- a) They have less memory
- b) They always consume less power
- c) They only execute sequential logic
- d) Offer massive parallelism for matrix operations
**Correct: d** — Thousands of cores do matrix multiplications in parallel.

### Quiz: The energy consumed is calculated as:
- a) E = P · t
- b) E = P/t
- c) E = P + t
- d) E = t / P²
**Correct: a** — Energy = power × time (kWh).

### Case study
**Prompt:** An inference server processes 6,000 queries/s at 300 W; another processes 1,500 queries/s at 100 W. Calculate the efficiency (queries/s per W) of each. Also, with Amdahl, what total speedup is achieved if 90% of the program is sped up 10×?
**Solution:**
- Server 1: **6,000 / 300 = 20 queries/s per W**
- Server 2: **1,500 / 100 = 15 queries/s per W**
- Server 1 is **more efficient**, although it consumes more power
- Amdahl: S = 1 / [(1 − 0.9) + 0.9/10] = 1 / (0.1 + 0.09) = **5.26×**
- **10% non-accelerable** limits the improvement (maximum 10×)

### Exam summary
- **MLPerf**: standard benchmark (**training**, **inference**, **energy**)
- **GPU**: thousands of cores, **matrix parallelism** · **CPU**: few, low latency
- Metrics: **throughput**, **latency**, **time-to-train**, **efficiency per W**
- **E = P · t** · **Amdahl**: S = 1/[(1−p)+p/s]
- **High power ≠ high consumption**: power × time matters
> Narration: Takeaway to the exam: MLPerf is the standard benchmark, with training, inference, and power. The G P U has thousands of cores and matrix parallelism, and the C P U has a few cores with low latency. The metrics are throughput, latency, time to target accuracy, and efficiency per watt. Energy is power times time, and Amdahl's law limits acceleration by the non-accelerable fraction. Greater power does not mean greater consumption: power per time matters.

## 07 - Generative Adversarial Networks (GAN)
*Spec:* `specs/Intelligent Systems - 07 - Generative Adversarial Networks (GAN).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Generative Adversarial Networks (GAN)
*Generator, discriminator and the minimax game*
<sub>Intelligent Systems · Topic 7</sub>
> Narration: In this video we see generative adversarial networks: the generator and the discriminator, the minimax game, training, equilibrium, typical problems such as mode collapse, and their applications.

### Architecture of a GAN
**z noise → generator → fake sample → Discrimination d → exit**
- **z noise**: z ~ N(0, I)
- **generator**: G creates G(z)
- **fake sample**: G(z)
- **Discrimination d**: Real or fake?
- **exit**: D(x) ∈ (0, 1)
*G tries to fool D · D tries to distinguish real samples x from fake ones G(z)*
> Narration: A G A N has two networks. The generator receives noise z and produces a false sample G of z. The discriminator receives real samples x and fake samples G from z, and gives the probability that they are real, a value between zero and one. The generator tries to fool the discriminator, and the discriminator tries to distinguish real samples from fake ones.

### The minimax game
- value function: `V(D, G) = E_x~p_data[ ln D(x) ] + E_z~p_z[ ln(1 − D(G(z))) ]` — D maximizes V (classifies well) G minimizes V (cheats)
- problem: `min_G max_D V(D, G)` — Zero sum game between two players
- Optimal discriminator: `D*(x) = p_data(x) / ( p_data(x) + p_g(x) )` — At equilibrium p_g = p_data → D* = 1/2 and V = −ln 4
> Narration: The value function is the expectation of the log of D of x over the real data, plus the expectation of the log of one minus D of G of z over the noise. The discriminator maximizes V by classifying well, and the generator minimizes it by deceiving. It is a zero-sum game: the minimum over G to the maximum over D. The optimal discriminator is p of the data over p of the data plus p of the generator. At equilibrium, the generator equals the true distribution, D is worth one half and V is worth minus ln of four.

### Alternate training
1. **Sample a batch of real data x and noise z**
2. **Update D: raise ln D(x) + ln(1 − D(G(z)))**
3. **Update G: lower ln(1 − D(G(z))) (or raise ln D(G(z)))**
4. **Repeat (sometimes k steps of D times 1 of G)**
5. **Balance: D ≈ 0.5 and realistic samples**
> Narration: Training is alternated. A batch of real and noise data is sampled. The discriminator is updated to raise the logarithm of D of x plus that of one minus D of G of z. The generator is updated, lowering the log of one minus D of G of z, or more used, raising the log of D of G of z, the non-saturating loss. It is repeated, sometimes with k steps of the discriminator and one of the generator. And equilibrium is reached with D close to zero point five and realistic samples.

### Numerical example of value function
| Situation | Calculation | Result |
|---|---|---|
| D(x) = 0.9 (real) · D(G(z)) = 0.2 | V = ln 0.9 + ln(1 − 0.2) = −0.105 − 0.223 | V ≈ −0.329 (D is going well) |
| Equilibrio: D = 0.5 | V = ln 0.5 + ln 0.5 | V = −ln 4 ≈ −1.386 |
| G loss (non-saturating), D(G(z)) = 0.2 | −ln 0.2 | 1.609 |
| After improving G: D(G(z)) = 0.5 | −ln 0.5 | 0.693 (lower) |
| Optimal D: p_data = 0.6, p_g = 0.2 | 0.6 / (0.6 + 0.2) | D* = 0.75 |

*Note:* G improves when D(G(z)) increases: the discriminator gets more and more wrong
> Narration: With D of At equilibrium, with D equal to zero point five, V is negative ln four, about negative one point three hundred eighty-six. The non-saturating loss of the generator, with D of G of z equal to zero point two, is minus ln of zero point two, one point six hundred nine; After improving, with zero point five, it drops to zero point six hundred ninety-three. And with p from the data zero point six and p from the generator zero point two, the optimal discriminator is zero point seventy-five.

### Problems and applications
**Issues**
- **Mode collapse**: G produces few varieties
- **Instability** of training (does not converge)
- **Fading gradient** if D is too good
- Difficult **to evaluate** (FID, Inception Score)
**Applications and improvements**
- **Image generation** (StyleGAN), **super-resolution**
- **Data augmentation**, image translation (CycleGAN)
- **cGAN**: label-conditioned generation
- **WGAN**, spectral normalization: more stable training
> Narration: The problems are mode collapse, where the generator produces few varieties, training instability, gradient vanishing if the discriminator is too good, and the difficulty of evaluating, with metrics like F I D. Applications include image generation with StyleGAN, super resolution, data augmentation, image translation with CycleGAN, and conditional generation with cGAN. Improvements like WGAN and spectral normalization give more stable training.

### Quiz: The discriminator of a GAN has the task of:
- a) Generate new samples from noise
- b) Compress the data
- c) Distinguish real samples from generated ones
- d) Calculate entropy
**Correct: c** — D classifies x real versus G(z) fake.

### Quiz: In the ideal equilibrium of a GAN, the discriminator gives:
- a) D = 0.5 for any sample
- b) D = 1 for the real ones
- c) D = 0 for false
- d) D = 2
**Correct: a** — With p_g = p_data, D* = 1/2 and V = −ln 4.

### Quiz: The 'mode collapse' consists of:
- a) The discriminator stops learning
- b) The loss is always zero
- c) Little data is used
- d) The generator produces only a few varieties of samples
**Correct: d** — G concentrates on few modes of the real distribution.

### Case study
**Prompt:** A GAN has p_data(x) = 0.6 and p_g(x) = 0.2 at a point x. (a) Calculate D*(x). (b) If D(x) = 0.8 in a real sample and D(G(z)) = 0.3 in a false one, calculate V. (c) What does it indicate that D(G(z)) rises from 0.3 to 0.5?
**Solution:**
- **D\*(x)** = 0.6 / (0.6 + 0.2) = **0.75**
- **V** = ln 0.8 + ln(1 − 0.3) = −0.223 − 0.357 ≈ **−0.580**
- D(G(z)): 0.3 → 0.5: the **generator improves** (deceives D more)
- G loss: −ln 0.3 = 1.204 → −ln 0.5 = **0.693** (low)
- **D = 0.5** at all x → equilibrium: p_g ≈ p_data

### Exam summary
- **G(z)** generates · **D(x)** distinguishes real/false
- **min_G max_D** [ln D(x) + ln(1 − D(G(z)))]
- **D\* = p_data/(p_data + p_g)** · equilibrium **D = ½**, V = −ln 4
- Issues: **mode crash**, **instability**
- Applications: images, **data augmentation**, cGAN, CycleGAN
> Narration: Takeaway to the exam: the generator creates samples from noise and the discriminator distinguishes real from fake. It is a minimax game on the log of D of x plus the log of one minus D of G of z. The optimal discriminator is p of the data between the sum, and in equilibrium D is worth one half and V minus ln of four. The problems are mode collapse and instability. And they apply to images, data augmentation, cGAN and CycleGAN.

## 08 - Transformers and reinforcement learning
*Spec:* `specs/Intelligent Systems - 08 - Transformers and reinforcement learning.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Transformers and reinforcement learning
*Attention, encoder and decoder architectures, MDP and Q-learning*
<sub>Intelligent Systems · Topic 8</sub>
> Narration: In this video we see two central themes of modern artificial intelligence: transformers, with the attention mechanism, and reinforcement learning, with Markov decision processes and Q learning.

### Attention and transformers
- Attention scaled by dot product: `Attention(Q, K, V) = softmax( Q·Kᵀ / √d_k ) · V` — Q: queries K: keys V: values √d_k stabilizes gradients
- Self-care and multi-head: `Self-attention: Q, K, V come from the same sequence` — Multi-head: h heads in parallel, concatenated and projected
- Positional coding: `PE(pos, 2i) = sin( pos / 10000^(2i/d) )   ·   PE(pos, 2i+1) = cos( … )` — It is added to the embeddings: the model does not have recurrence, it needs order
> Narration: The attention scaled by dot product is the softmax of Q times K transposed, between the root of d k, times V. Q are the queries, K the keys and V the values; Dividing by the root of d k stabilizes the gradients. In self-attention, Q, K and V come out of the same sequence, and in multi-head several attentions are made in parallel, which are concatenated and projected. Since the model does not have recurrence, the positional coding, with sines and cosines, is added to the embeddings to give the order.

### Attention example: d_k = 2, query q = (1, 0)
| Passed | Calculation | Result |
|---|---|---|
| Keys and values | k₁ = (1.0), k₂ = (0.1) · v₁ = (2.0), v₂ = (0.4) | — |
| Scores q·kᵢ / √2 | (1·1 + 0)/1.414 y (0)/1.414 | (0.707, 0) |
| softmax | e^0.707 = 2.028 and e^0 = 1 → sum 3.028 | pesos (0.670, 0.330) |
| exit | 0.670·(2,0) + 0.330·(0,4) | (1.340, 1.320) |

*Note:* The output is a weighted average of the values, with weights according to the query-key similarity
> Narration: With d k equal to two, query one, zero, keys one, zero and zero, one, and values two, zero and zero, four: the scores are one between one point four hundred fourteen and zero, that is zero point seven hundred seven and zero. The softmax gives weights of zero point six hundred seventy and zero point three hundred thirty. The output is zero point six hundred seventy times two, zero, plus zero point three hundred thirty times zero, four: one point three hundred forty and one point three hundred twenty. The output is a weighted average of the values, based on the similarity between the query and the key.

### Transformer Architectures
**Encoder only (BERT)**
- **Two-way** attention: see full context
- For **understanding**: classification, extraction
- Pre-training: **word masking** (MLM)
**Decoder only (GPT)**
- **causal** attention (masked): only see the past
- For **generation** of text, token by token
- Pretraining: **predict the next token**
> Narration: BERT uses only the encoder, with bidirectional attention: it sees the entire context. It is used for comprehension, classification and extraction, and is pre-trained by masking words. G P T uses only the decoder, with causal attention: it only sees the past. It is used to generate text token by token, and is pretrained by predicting the next token. The original Transformer combines encoder and decoder, for example for translation.

### Reinforcement Learning (RL): Elements of an MDP
| elements | symbol | Meaning |
|---|---|---|
| Estados · Acciones | S · A | Environmental situations · agent decisions |
| Transition | P(s′ \| s, a) | Probability of the next state |
| Reward | R(s, a) | Immediate signal |
| Descuento · Retorno | γ ∈ [0,1] · G = Σ γᵗ·rₜ | Weight of the future · accumulated reward |
| Politics · Value | π(a \| s) · V(s), Q(s, a) | How the agent acts · how good a state/action is |

*Note:* Return example: r = (1, 1, 1), γ = 0.9 → G = 1 + 0.9 + 0.81 = 2.71
> Narration: A Markov decision process has states and actions, the transition, which is the probability of the next state, the immediate reward, the gamma discount factor, and the return, which is the sum of the discounted rewards, and the policy along with the value functions V and Q. For example, with rewards one, one, one, and gamma of zero point nine, the return is one plus zero point nine plus zero point eighty-one: two point seventy-one.

### Q-learning and exploration
- Optimal Bellman equation: `Q*(s, a) = R + γ · max_a′ Q*(s′, a′)` — The value of acting now = reward + discounted value of the better future
- Q-learning update (off-policy): `Q(s,a) ← Q(s,a) + α · [ r + γ·max Q(s′,a′) − Q(s,a) ]` — [ … ] = temporal difference error (TD) · α: learning rate
- ε-greedy policy: `With prob. 1 − ε: best action · with prob. ε: random action` — Balances exploitation (the known) and exploration (testing)
> Narration: The optimal Bellman equation says that the value of acting now is the most gamma reward times the maximum value of the next state. The Q learning update adds to Q alpha times the temporal difference error: the reward plus gamma for the next best Q, minus the current Q. It's off policy. And the epsilon greedy policy chooses the best action with probability one minus epsilon, and a random action with probability epsilon, balancing exploitation and exploration.

### Numerical example of Q-learning and ε-greedy
| elements | Calculation | Result |
|---|---|---|
| Fact | Q = 0.5 · α = 0.2 · r = 1 · γ = 0.9 · max Q′ = 2 | — |
| Aim | r + γ·max Q′ = 1 + 0.9·2 | 2.8 |
| TD error | 2.8 − 0.5 | 2.3 |
| New Q | 0.5 + 0.2·2.3 | 0.96 |
| ε-greedy, ε = 0.1, 4 acciones | Best: 1 − 0.1 + 0.1/4 · others: 0.1/4 | 0.925 and 0.025 each |

*Note:* Q rises towards the target 2.8 (without arriving suddenly: α = 0.2)
> Narration: With Q equal to zero point five, alpha of zero point two, reward one, gamma of zero point nine, and next best Q equal to two: the goal is one plus zero point nine times two, two point eight. The time difference error is two point eight minus zero point five, two point three. The new Q is zero point five plus zero point two times two point three: zero point ninety-six. With epsilon of zero point one and four actions, the best action has probability zero point nine hundred twenty-five, and each of the others has probability zero point zero twenty-five.

### Quiz: In attention, dividing by √d_k serves to:
- a) Increase the number of heads
- b) Stabilize gradients by avoiding very large dot products
- c) Remove positional encoding
- d) Convert output to probability
**Correct: b** — Large knit products saturate the softmax; √d_k scales them.

### Quiz: GPT is an architecture:
- a) Encoder only, bidirectional
- b) Convolutional
- c) Recurring
- d) Decoder only, with causal attention
**Correct: d** — GPT generates token by token with masked attention.

### Quiz: The ε-greedy policy serves to:
- a) Balance exploration and exploitation
- b) Calculate the gradient
- c) Normalize the reward
- d) Reduce network size
**Correct: a** — With probability ε explore; with 1 − ε exploits the best action.

### Case study
**Prompt:** An agent has Q(s,a) = 1.0, receives r = 2, γ = 0.9, the best Q of the next state is 3 and α = 0.1. Calculate the new Q(s,a). Then, in attention with d_k = 2, what weights does the softmax give to the scores (1, 0)?
**Solution:**
- Objective = r + γ·max Q′ = 2 + 0.9·3 = **4.7**
- Error TD = 4.7 − 1.0 = **3.7**
- **New Q** = 1.0 + 0.1·3.7 = **1.37**
- Softmax(1, 0): e¹ = 2.718, e⁰ = 1 → sum 3.718
- **Pesos** = (0.731, 0.269)

### Exam summary
- **Attention = softmax(QKᵀ/√d_k)·V** · multi-head · **positional encoding**
- **BERT**: encoder, bidirectional · **GPT**: decoder, causal
- **MDP**: (S, A, P, R, γ) · return **G = Σ γᵗ·rₜ**
- **Q ← Q + α[r + γ·max Q′ − Q]** (TD)
- **ε-greedy**: explore vs exploit
> Narration: Takeaway to the exam: attention is the softmax of Q times K transposed between the root of d k, times V, with multiple heads and positional encoding. BERT is encoder-only and bidirectional, and G P T is decoder-only and causal. An M D P has states, actions, transition, reward and discount, and the return is the sum of discounted rewards. Q learning updates Q with the temporal difference error. And the epsilon greedy policy balances exploring and exploiting.

