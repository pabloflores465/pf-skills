# Free Configuration Course 2

Videos: 8. Name in the specs: Data Analysis. File prefix: Data Analysis.

## 01 - Probability, sets and combinatorics
*Spec:* `specs/Data Analysis - 01 - Probability, sets and combinatorics.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Probability, sets and combinatorics
*The theoretical foundation of data science*
<sub>Data Analysis · Topic 1</sub>
> Narration: In this video we see the theoretical foundations of data science: set theory, the axioms of probability, conditional probability and Bayes' theorem, and combinatorics with permutations and combinations.

### set theory
| operation | Notation | Meaning |
|---|---|---|
| Union | A ∪ B | Elements in A, B or both |
| intersection | A ∩ B | Elements in A and B |
| Complement | Aᶜ | Elements outside A |
| Difference | A \ B | In A but not in B |
| Morgan | (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ | (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ |

*Note:* Events = result sets; Ω is the sample space
> Narration: The union contains the elements that are in A, B, or both. The intersection, those who are in both. The complement, those that are outside A. The difference, those that are in A but not in B. De Morgan's laws say that the complement of a union is the intersection of the complements, and the complement of an intersection is the union of the complements. Events are sets of results, and omega is the sample space.

### Axioms and rules of probability
- Kolmogorov axioms: `P(A) ≥ 0  ·  P(Ω) = 1  ·  P(A ∪ B) = P(A) + P(B) si A ∩ B = ∅` — From them we deduce: 0 ≤ P(A) ≤ 1 and P(Aᶜ) = 1 − P(A)
- sum rule: `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)` — The intersection is subtracted so as not to count it twice
- Equiprobable: `P(A) = favorable cases / possible cases` — Ex.: add 7 with two dice: 6/36 = 1/6
> Narration: The Kolmogorov axioms say that the probability is non-negative, that the probability of the sample space is one, and that for disjoint events the probability of the union is the sum. From this it follows that the probability is between zero and one and that the probability of the complement is one minus that of the event. The addition rule is P of A plus P of B minus P of the intersection, so as not to count it twice. And in equiprobable spaces, it is favorable cases among possible cases: the sum seven with two dice is six among thirty-six, one sixth.

### Conditional probability, independence and Bayes
- Conditional probability: `P(A | B) = P(A ∩ B) / P(B)    (P(B) > 0)` — Product rule: P(A ∩ B) = P(A | B) · P(B)
- independence: `P(A ∩ B) = P(A) · P(B)   ⇔   P(A | B) = P(A)` — Knowing B does not change the probability of A
- Bayes theorem: `P(A | B) = P(B | A) · P(A) / P(B)` — P(B) = P(B | A)P(A) + P(B | Aᶜ)P(Aᶜ) (total probability)
> Narration: The conditional probability of A given B is the probability of the intersection between that of B, and from there comes the product rule. Two events are independent if the probability of the intersection is the product of the probabilities, that is, knowing B does not change the probability of A. Bayes' theorem says that P of A given B is P of B given A times P of A, between P of B, where P of B is calculated with the total probability.

### Examples of probability
| problem | Calculation | Result |
|---|---|---|
| Card: heart or figure (J, Q, K) | 13/52 + 12/52 − 3/52 | 22/52 ≈ 0.423 |
| Spam filter: P(spam) = 0.3, P(word \| spam) = 0.6, P(word \| non-spam) = 0.1 | P(palabra) = 0.6·0.3 + 0.1·0.7 = 0.25 | — |
| P(spam \| word) (Bayes) | 0.6·0.3 / 0.25 = 0.18 / 0.25 | 0.72 |
| Two coins: both heads | 1/2 · 1/2 (independientes) | 0.25 |

*Note:* Bayes updates the prior probability (0.30) with the evidence: posterior 0.72
> Narration: When drawing a card, the probability of heart or face is thirteen fifty-seconds plus twelve fifty-seconds minus three fifty-seconds, twenty-two fifty-seconds, close to zero point four hundred and twenty-three. In a spam filter with spam probability of zero point three, word probability given spam of zero point six, and given non-spam of zero point one, the word probability is zero point twenty-five. By Bayes, the probability of spam given the word is zero point eighteen divided by zero point twenty-five: zero point seventy-two. And two independent coins give two heads with probability one quarter. Bayes updates the a priori of zero point thirty to the posterior of zero point seventy-two.

### Combinatorics
| concept | Formula | Example (n = 5, r = 3) |
|---|---|---|
| Factorial | n! = n·(n−1)·…·1 | 5! = 120 |
| Permutations (order matters) | nPr = n! / (n − r)! | 5P3 = 60 |
| Combinations (order does not matter) | nCr = n! / ( r!(n − r)! ) | 5C3 = 10 |
| Relationship | nCr = nPr / r! | 10 = 60 / 6 |
| With repetition (order) | nʳ | 5³ = 125 |

*Note:* nCr = nC(n−r) · number of subsets of a set of n elements: 2ⁿ
> Narration: The factorial of n is the product of n and all the minor integers. Permutations, when order matters, are n factorial over n minus r factorial: five permutations of three are sixty. The combinations, when the order does not matter, are n factorial divided by r factorial times n minus r factorial: five combinations of three are ten. They are related: nCr is nPr divided by r factorial, ten equals sixty divided by six. With repetition and order, they are n to r: five cubed, one hundred and twenty-five. And a set of n elements has two to the nth subsets.

### Quiz: The sum of probabilities rule is:
- a) P(A ∪ B) = P(A) + P(B)
- b) P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
- c) P(A ∪ B) = P(A)·P(B)
- d) P(A ∪ B) = P(A) − P(B)
**Correct: b** — The intersection is subtracted so as not to count it twice.

### Quiz: How much is 5C2 (combinations of 5 elements taken 2 at a time) worth?
- a) 20
- b) 5
- c) 25
- d) 10
**Correct: d** — 5C2 = 5! / (2!·3!) = 10.

### Quiz: Events A and B are independent if:
- a) P(A ∩ B) = P(A)·P(B)
- b) P(A ∩ B) = 0
- c) P(A ∪ B) = 1
- d) P(A) = P(B)
**Correct: a** — Independence: the joint probability is the product.

### Case study
**Prompt:** An analytics team has 8 people. (a) In how many ways is a committee of 3 chosen? (b) And how many are assigned 3 different positions (leader, analyst, engineer)? (c) If the committee of 3 is chosen at random, what is the probability that it includes a given person?
**Solution:**
- Committee (order does not matter): **8C3** = 8·7·6 / 3! = **56**
- Different positions (order matters): **8P3** = 8·7·6 = **336**
- Ratio: 336/3! = **56** ✓
- Committees with the given person: **7C2** = **21**
- **P** = 21 / 56 = **0.375** (= 3/8)

### Exam summary
- **Sets**: ∪, ∩, complement, **Morgan's**
- **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)**
- **P(A | B) = P(A ∩ B)/P(B)** · independence: **P(A ∩ B) = P(A)P(B)**
- **Bayes**: P(A | B) = P(B | A)P(A)/P(B)
- **nPr = n!/(n−r)!** · **nCr = n!/(r!(n−r)!)**
> Narration: To take to the exam: set operations are union, intersection and complement, with De Morgan's laws. The addition rule subtracts the intersection. The conditional probability is the intersection between that of B, and independence is that the intersection is the product. Bayes updates the a priori with the evidence. And in combinatorics, permutations are n factorial by n minus r factorial, and combinations further divide by r factorial.

## 02 - Random variables and distributions
*Spec:* `specs/Data Analysis - 02 - Random variables and distributions.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Random variables and distributions
*Expectancy, variance and the most common distributions*
<sub>Data Analysis · Topic 2</sub>
> Narration: In this video we see discrete and continuous random variables, expectation and variance, and the most used distributions in data science: Bernoulli, binomial, Poisson, uniform, normal and exponential.

### Random variable: discrete and continuous
|  | Discreet | Continue |
|---|---|---|
| Values | Countable (0, 1, 2, …) | An interval of real numbers |
| Probability function | PMF: p(x) = P(X = x) | PDF: f(x) ≥ 0, ∫ f = 1 |
| Probability of a value | P(X = x) = p(x) | P(X = x) = 0 (there is only probability in intervals) |
| Probability of an interval | Σ p(x) | ∫ₐᵇ f(x) dx |
| Cumulative function (CDF) | F(x) = P(X ≤ x) = Σ p | F(x) = ∫ f to x |

*Note:* The CDF is always non-decreasing, with F(−∞) = 0 and F(+∞) = 1
> Narration: A discrete random variable takes countable values and is described by a probability mass function, p of x equals P of X equals x. A continuum takes values on an interval and is described by a density function, greater than or equal to zero, with integral one. In a continuum, the probability of an exact value is zero: there is only probability in intervals, given by the integral of the density. The cumulative function, F of x equal to P of X less than or equal to x, is always non-decreasing, from zero to one.

### Expectancy and variance
- Hope (medium): `E[X] = Σ x·p(x)   ·   E[X] = ∫ x·f(x) dx` — Linearity: E[aX + b] = a·E[X] + b
- Variance and standard deviation: `Var(X) = E[(X − μ)²] = E[X²] − (E[X])²   ·   σ = √Var(X)` — Var(aX + b) = a²·Var(X)
- Sum of independents: `E[X + Y] = E[X] + E[Y]  ·  Var(X + Y) = Var(X) + Var(Y)` — Hope always adds up; the variance only if X and Y are independent
> Narration: The expectation is the sum of x times p of x, in the discrete case, or the integral of x times the density. It is linear: the expectation of a X plus b is a times the expectation of X, plus b. The variance is the expectation of X minus mu, squared, which is equal to the expectation of X squared minus the expectation of X squared. The standard deviation is its root, and the variance of a X plus b is squared times the variance. The expectation of a sum always adds, but the variance only adds if the variables are independent.

### Example:
| Calculation | Result |
|---|---|
| E[X] = 1·0.2 + 2·0.5 + 3·0.3 | 2.1 |
| E[X²] = 1·0.2 + 4·0.5 + 9·0.3 | 4.9 |
| Var(X) = E[X²] − (E[X])² = 4.9 − 2.1² | 0.49 |
| σ = √0.49 | 0.7 |

*Note:* The probabilities add up to 1: 0.2 + 0.5 + 0.3
> Narration: With X equal to one, two and three, with probabilities zero point two, zero point five and zero point three: the hope is zero point two plus one plus zero point nine, two point one. The expectation of X squared is zero point two, plus two, plus two point seven, four point nine. The variance is four point nine minus two point one squared: zero point forty-nine. And the standard deviation is zero point seven.

### Common distributions
| Distribution | model | Average | Variance |
|---|---|---|---|
| Bernoulli | Success or failure | p | p(1 − p) |
| Binomial(n, p) | Successes in n trials | n.p. | np(1 − p) |
| Poisson(λ) | Events by interval | λ | λ |
| Normal(μ, σ²) | Measurements, sums | μ | σ² |
| Exponential(λ) | Time between events | 1/λ | 1/λ² |

*Note:* Binomial: P(X = k) = C(n,k)·pᵏ·(1 − p)ⁿ⁻ᵏ · Poisson: P(X = k) = e^(−λ)·λᵏ / k!
> Narration: Bernoulli models a success or failure trial, with mean p and variance p times one minus p. The binomial counts successes in n trials, with mean n p and variance n p times one minus p. The Poisson counts events in an interval with a lambda rate, and its mean and variance are lambda. The normal models measurements and errors, and by the central limit theorem, sums of variables. And the exponential models the time between Poisson events, with mean one over lambda.

### Typical calculations
| problem | Calculation | Result |
|---|---|---|
| X ~ Bin(10, 0.3): P(X = 3) | C(10,3)·0.3³·0.7⁷ = 120·0.027·0.0824 | ≈ 0.267 |
| Bin(10, 0.3): mean and deviation | np = 3 · √(10·0.3·0.7) = √2.1 | 3 · 1.45 |
| X ~ Poisson(4): P(X = 2) | e⁻⁴·4² / 2! = 0.0183·8 | ≈ 0.147 |
| X ~ N(100, 15²): P(X < 115) | z = (115 − 100)/15 = 1 → Φ(1) | ≈ 0.841 |
| N(100, 15²): P(85 < X < 115) | Φ(1) − Φ(−1) | ≈ 0.683 (68-95-99.7 rule) |

*Note:* Standardization: Z = (X − μ)/σ ~ N(0, 1)
> Narration: With a binomial of ten trials and probability zero point three, the probability of three successes is ten combinations three times zero point three cubed times zero point seven to the seventh: about zero point two hundred and sixty-seven. The mean is three and the deviation is the root of two point one, one point forty-five. With a Poisson of lambda four, the probability of two events is e to the minus four times sixteen over two: zero point one hundred forty-seven. With a normal of mean one hundred and deviation fifteen, the probability of being less than one hundred fifteen is fi one, close to zero point eight hundred forty-one, and between eighty-five and one hundred fifteen, close to zero point six hundred eighty-three: the rule sixty-eight, ninety-five, ninety-nine point seven. It is standardized with Z equal to X minus mu between sigma.

### Quiz: The variance of a random variable can be calculated as:
- a) E[X] − E[X²]
- b) E[X]²
- c) E[X²] − (E[X])²
- d) √E[X]
**Correct: c** — Var(X) = E[X²] − (E[X])².

### Quiz: For a Poisson variable(λ), it holds that:
- a) Media = varianza = λ
- b) Mean = λ and variance = λ²
- c) Media = 1/λ
- d) Varianza = λ(1 − λ)
**Correct: a** — In Poisson, the mean and variance coincide: λ.

### Quiz: In a normal distribution, approximately what percentage of the data falls within ±1σ of the mean?
- a) 50 %
- b) 95 %
- c) 99.7 %
- d) 68 %
**Correct: d** — Rule 68-95-99.7: ±1σ ≈ 68%, ±2σ ≈ 95%, ±3σ ≈ 99.7%.

### Case study
**Prompt:** A system receives on average 4 requests per second (Poisson). Furthermore, the response latency follows N(μ = 200 ms, σ = 40 ms). Calculate: (a) P(X = 2) requests in one second; (b) the probability that the latency exceeds 280 ms.
**Solution:**
- **(a)** P(X = 2) = e⁻⁴·4² / 2! = 0.0183·16 / 2 ≈ **0.147**
- **(b)** z = (280 − 200) / 40 = **2**
- P(Z > 2) = 1 − Φ(2) = 1 − 0.9772 ≈ **0.0228**
- Only ≈ **2.3%** of responses exceed 280 ms
- Rule of thumb: ≈ 95% between 120 and 280 ms (±2σ)

### Exam summary
- **PMF/PDF/CDF**: discrete vs continuous
- **E[X]** · **Var = E[X²] − (E[X])²**
- **Binomial**: np, np(1−p) · **Poisson**: λ, λ
- **Normal**: Z = (X − μ)/σ · **68-95-99.7**
- **Exponential**: time between events, average 1/λ
> Narration: Takeaway for the exam: mass, density, and cumulative describe discrete and continuous variables. The expectation is the mean, and the variance is the expectation of X squared minus the expectation squared. The binomial has mean n p and variance n p times one minus p, and the Poisson has mean and variance lambda. The normal is standardized with Z equal to X minus mu between sigma, and follows the rule sixty-eight, ninety-five, ninety-nine point seven. And the exponential models the time between events, with mean one divided by lambda.

## 03 - Central limit theorem and pseudorandom numbers
*Spec:* `specs/Data Analysis - 03 - Central limit theorem and pseudorandom numbers.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Central limit theorem and pseudorandom numbers
*Why the average is normal and how chance is simulated*
<sub>Data Analysis · Topic 3</sub>
> Narration: In this video we see the central limit theorem and its usefulness in statistics, the law of large numbers, and how computers simulate chance with pseudorandom generators like the Mersenne Twister.

### Central limit theorem (CLT)
- Statement: `X₁, …, Xₙ i.i.d. with mean μ and variance σ²   →   X̄ ≈ N( μ, σ²/n )` — For large n, regardless of the original distribution (with finite variance)
- standard error of the mean: `EE = σ / √n` — Quadrupling n reduces the error by half
- Standardization: `Z = ( X̄ − μ ) / ( σ / √n )  ~  N(0, 1)` — Rule of thumb: n ≥ 30 (more if the distribution is very asymmetric)
> Narration: The central limit theorem says that if we take n independently and identically distributed variables, with mean mu and variance sigma squared, the average is approximately normal, with mean mu and variance sigma squared between n, for large n and regardless of the original distribution, as long as it has finite variance. The standard error of the mean is sigma over root n: quadrupling n reduces the error by half. It is standardized with Z equal to X bar minus mu between sigma over root of n. As a rule of thumb, n greater than or equal to thirty.

### Law of large numbers and TLC
|  | Law of large numbers | central limit theorem |
|---|---|---|
| He says that | X̄ₙ → μ when n → ∞ | The distribution of X̄ₙ → normal |
| Talk about | The value to which the average converges | The shape and dispersion of the average distribution |
| utility | Estimate the mean with a lot of data | Confidence intervals and hypothesis testing |

*Note:* LGN: the average is close to μ TLC: how much and how it spreads around μ
> Narration: The law of large numbers says that the average converges to mu as n increases; talks about the value to which it converges. The central limit theorem says that the average distribution converges to a normal one; speaks of its shape and its dispersion. The first is used to estimate the mean with a lot of data, and the second is used to construct confidence intervals and hypothesis tests.

### Example: mean 50, deviation 20, sample of 100
| Ask | Calculation | Result |
|---|---|---|
| standard error | 20 / √100 | 2 |
| Distribution of X̄ | N(50, 2²) | mean 50, deviation 2 |
| P(X̄ > 54) | z = (54 − 50)/2 = 2 → 1 − Φ(2) | ≈ 0.0228 |
| 95% interval for μ (with x̄ = 50) | 50 ± 1.96·2 | (46.08, 53.92) |
| 6-sided dice: μ = 3.5, σ = 1.71, n = 50 | EE = 1.71/√50 | ≈ 0.242 |

*Note:* The average of 100 data is almost never more than 4 units (±2 SE) away from the mean
> Narration: With a population of mean fifty, deviation twenty and a sample of one hundred, the standard error is twenty over the root of one hundred: two. The sample mean is approximately normal with mean fifty and deviation two. The probability of it exceeding fifty-four is one minus fi of two, close to zero point zero two hundred twenty-eight. The ninety-five percent interval is fifty plus or minus one point ninety-six times two: from forty-six point zero eight to fifty-three point ninety-two. And for a six-sided die, with mean three point five and deviation one point seventy-one, with n equal to fifty, the standard error is close to zero point two hundred forty-two.

### Pseudorandom numbers
- A computer is **deterministic**: it generates sequences that **appear** random
- A **PRNG** starts from a **seed** (seed): same seed → **same sequence**
- **Period**: length before repeating; must be huge
- Quality: **uniformity**, **apparent independence**, passes batteries of statistical tests
- Reproducibility: setting the seed in experiments and projects
> Narration: A computer is deterministic: it generates sequences that appear random. A pseudorandom number generator starts from a seed: the same seed produces the same sequence. The period is the length before repeating, and it must be enormous. Quality is measured by uniformity, apparent independence, and passing batteries of statistical tests. And for reproducibility, the seed is fixed in the experiments.

### Generators: linear congruential and Mersenne Twister
| generator | Formula/idea | Features |
|---|---|---|
| Linear Congruent (LCG) | X_{n+1} = (a·Xₙ + c) mod m · U = Xₙ/m | Simple and fast; period ≤ m; visible patterns |
| LCG example: a = 5, c = 3, m = 16, X₀ = 7 | X₁ = 38 mod 16 = 6 · X₂ = 33 mod 16 = 1 · X₃ = 8 · | U₁ = 6/16 = 0.375 |
| Mersenne Twister (MT19937) | 624 32-bit word state, linear recurrence and 'tempering' | Period 2^19937 − 1; very good uniformity; It is NOT cryptographically secure |

*Note:* Secure generators (CSPRNG) are used for cryptography, not Mersenne Twister
> Narration: The linear congruent generator computes X next as a times X n plus c, modulo m, and the smooth is X n over m. It is simple and fast, but with a period of at most m and visible patterns. For example, with a equals five, c equals three, m equals sixteen, and X zero equals seven: X three is eight; and X four is forty-three modulo sixteen, eleven. The first uniform is six times sixteen, zero point three hundred and seventy-five. The Mersenne Twister, M T nineteen thousand nine hundred thirty-seven, has a state of six hundred twenty-four thirty-two bit words, period two to nineteen thousand nine hundred thirty-seven minus one and very good uniformity, but is not cryptographically secure.

### From uniforms to other distributions
- Inverse transformation: `X = F⁻¹(U),  U ~ U(0,1)` — Exponential(λ): X = −ln(1 − U) / λ
- exponential example: `λ = 2, U = 0.375  →  X = −ln(0.625) / 2 = 0.470 / 2 ≈ 0.235` — Generate many X and their mean ≈ 1/λ = 0.5 (law of large numbers)
- Box–Muller (normal): `Z = √(−2 ln U₁) · cos(2π U₂)   ~ N(0, 1)` — Ex.: U₁ = 0.5, U₂ = 0 → Z = √(−2 ln 0.5) = √1.386 ≈ 1.177
> Narration: Other distributions are generated from uniforms. With the inverse transform, X is the inverse of the cumulative function evaluated at U. For the exponential, If we generate many, their average approaches one in lambda, zero point five, due to the law of large numbers. And with Box Muller, Z is the root of negative two ln of U one, times cosine of two pi U two, which is standard normal.

### Quiz: The standard error of the mean of n data with deviation σ is:
- a) σ · √n
- b) σ / √n
- c) σ / n
- d) σ²
**Correct: b** — EE = σ/√n.

### Quiz: The period of the Mersenne Twister MT19937 generator is:
- a) 2³²
- b) 10⁶
- c) 624
- d) 2^19937 − 1
**Correct: d** — A huge period: 2^19937 − 1.

### Quiz: A pseudorandom generator initialized with the same seed:
- a) Always produce the same sequence
- b) Produces a different sequence each time
- c) Becomes cryptographically secure
- d) you have not period
**Correct: a** — It is deterministic: same seed, same sequence.

### Case study
**Prompt:** Page loading times have μ = 3 s and σ = 1.2 s (not normal). 64 charges are measured. (a) What is the approximate distribution of the mean? (b) P(X̄ > 3.3)? (c) With a LCG a = 5, c = 3, m = 16 and X₀ = 7, give the 1st uniform and its exponential transformation with λ = 2.
**Solution:**
- **EE** = 1.2 / √64 = 1.2 / 8 = **0.15** → **X̄ ≈ N(3, 0.15²)** (TLC, n = 64 ≥ 30)
- z = (3.3 − 3) / 0.15 = **2** → **P ≈ 1 − 0.9772 = 0.0228**
- LCG:
- Exponential:
- Regardless of the shape of the data, **the average is ≈ normal**

### Exam summary
- **TLC**: X̄ ≈ N(μ, σ²/n) · **EE = σ/√n**
- **LGN**: X̄ → μ · TLC: shape of the distribution
- **PRNG**: deterministic, **seed**, **period**
- **LCG**: X_{n+1} = (aXₙ + c) mod m · **MT19937**: period 2^19937 − 1
- **Inverse transform**: X = F⁻¹(U); Box–Muller for normals
> Narration: To take to the exam: the central limit theorem says that the average is approximately normal, with standard error sigma between roots of n. The law of large numbers says that the average converges to mu. A pseudorandom generator is deterministic, with seed and period. The linear congruential uses a times X n plus c modulo m, and the Mersenne Twister has period two to nineteen thousand nine hundred thirty-seven minus one. And with the inverse transform and Box Muller, other distributions are obtained from uniforms.

## 04 - Simple and multiple linear regression (assumptions)
*Spec:* `specs/Data Analysis - 04 - Simple and multiple linear regression (assumptions).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Simple and multiple linear regression: assumptions
*Model, estimation, diagnosis and validation of assumptions*
<sub>Data Analysis · Topic 4</sub>
> Narration: In this video we see the simple and multiple linear regression model, how the coefficients are estimated, and the assumptions that must be validated for the conclusions to be reliable.

### The regression model
- simple regression: `Y = β₀ + β₁·X + ε     ε ~ N(0, σ²)` — β₁ = Cov(X, Y) / Var(X) · β₀ = Ȳ − β₁·X̄
- Multiple regression: `Y = β₀ + β₁X₁ + … + β_pX_p + ε      β̂ = (XᵀX)⁻¹ Xᵀ y` — β_j: expected change in Y per unit of X_j, with the others fixed
- Goodness of fit: `R² = 1 − SSE/SST   ·   R²_aj = 1 − (1 − R²)(n − 1)/(n − p − 1)` — R² never goes down when adding variables; R²_aj penalizes them
> Narration: The simple regression model is Y equals zero beta plus beta one times X plus a normal error with zero mean and sigma squared variance. Beta one is the covariance between X and Y over the variance of X. In multiple regression, beta is estimated with R squared measures the goodness of fit and never decreases when adding variables, which is why the adjusted R squared is used, which penalizes them.

### Model assumptions
| Supposed | Means | Revision |
|---|---|---|
| Linearity | E[Y \| X] linear | Residual vs adjusted |
| independence | Uncorrelated errors | Durbin–Watson ≈ 2 |
| Normal | Normal errors | Q–Q graph |
| Homoscedasticity | constant variance | Breusch–Pagan |
| No multicollinearity | Poorly correlated predictors | VIF > 5–10 |

*Note:* Memory: LINE = Linearity, Independence, Normality, Equal variance
> Narration: The assumptions are five. Linearity: the expectation of Y is linear in the parameters, it is checked with adjusted residuals. Independence: uncorrelated errors, with the Durbin Watson statistics close to two. Normality of errors, with the Q Q graph. Homoscedasticity: constant error variance, with adjusted residuals or the Breusch Pagan test. And absence of multicollinearity, with the variance inflation factor, V I F, which alarms above five or ten. A memory rule is LINE.

### Numerical examples
| concept | Calculation | Result |
|---|---|---|
| Prediction: ŷ = 10 + 2x₁ − 3x₂ | x₁ = 4, x₂ = 1 → 10 + 8 − 3 | ŷ = 15 |
| Residue if and real = 17 | e = y − ŷ = 17 − 15 | e = 2 |
| Adjusted R²: n = 20, p = 3, R² = 0.80 | 1 − 0.20·19/16 | ≈ 0.763 |
| VIF of X_j if R_j² = 0.90 | 1 / (1 − 0.90) | 10 (multicollinearity) |

*Note:* R_j² comes from returning X_j against the other predictors
> Narration: With the model and hat equal to ten plus two x one minus three x two, and x one equal to four and x two equal to one, the prediction is ten plus eight minus three: fifteen. If the real value is seventeen, the remainder is two. With n equal to twenty, p equal to three, and R squared zero point eighty, the adjusted R squared is one minus zero point twenty times nineteen times sixteen, close to zero point seven hundred sixty-three. And if the R square of regressing one variable against the others is zero point ninety, its V I F is one out of zero point ten: ten, a sign of multicollinearity.

### Quiz: Homoscedasticity means that:
- a) Errors are normal
- b) The predictors are independent
- c) The variance of the errors is constant
- d) The relationship is linear
**Correct: c** — Homoscedasticity = constant error variance.

### Quiz: A very high VIF in a predictor indicates:
- a) Multicollinearity
- b) Non-normal errors
- c) Autocorrelation
- d) Non-linearity
**Correct: a** — The predictor is highly explained by the others.

### Quiz: The adjusted R², as opposed to R²:
- a) Always worth 1
- b) It is greater than R²
- c) It does not depend on
- d) Penalizes adding unuseful variables
**Correct: d** — It includes a penalty for the number of predictors.

### Case study
**Prompt:** A pricing model has ŷ = 20 + 5x₁ − 2x₂ (x₁: area, x₂: age). A house has x₁ = 10 and x₂ = 3 and a real price of 60. The plot of residuals versus fitted shows a funnel shape. Calculate the prediction and the residual, and identify the violated assumption.
**Solution:**
- **ŷ** = 20 + 5·10 − 2·3 = 20 + 50 − 6 = **64**
- **Residual** = 60 − 64 = **−4** (the model overestimates)
- **funnel** shape: dispersion increases with ŷ
- Assumption violated: **homoscedasticity**
- Remedies: Y(log) transform, weighted least squares, robust errors

### Exam summary
- **Y = β₀ + β₁X + ε** · multiple: **β̂ = (XᵀX)⁻¹Xᵀy**
- **R²** never goes down; **R²_aj** penalizes variables
- **LINE** + **no multicollinearity** assumptions
- Diagnosis: **residues**, **Q–Q**, **Durbin–Watson**, **VIF**
- **Funnel** in residuals = heteroscedasticity
> Narration: To take to the exam: the model is Y equal to beta zero plus beta one X plus error, and in the multiple case beta is estimated with X transposed X inverse by X transposed y. R squared never goes down and the one adjusted penalizes variables. The assumptions are linearity, independence, normality and constant variance, plus absence of multicollinearity. They are diagnosed with residuals, Q Q, Durbin Watson and V I F. And a funnel in the residuals indicates heteroskedasticity.

## 05 - L1 and L2 regularization
*Spec:* `specs/Data Analysis - 05 - L1 and L2 regularization.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### L1 and L2 regularization
*Ridge, Lasso and how to choose the penalty*
<sub>Data Analysis · Topic 5</sub>
> Narration: In this video we look at L one and L two regularization in regression: why it is needed, what Ridge and Lasso do with the coefficients, geometric intuition, and how to choose the penalty with cross validation.

### Ridge (L2) and Lasso (L1)
- Ridge (L2): `min ‖y − Xβ‖² + λ · Σ βⱼ²      β̂ = (XᵀX + λI)⁻¹ Xᵀ y` — Shrink all coefficients; it almost never takes them to 0
- Lasso (L1): `min ½‖y − Xβ‖² + λ · Σ |βⱼ|` — Take coefficients exactly to 0: variable selection
- Elastic Net: `min ½‖y − Xβ‖² + λ [ α·Σ|βⱼ| + (1 − α)/2 · Σ βⱼ² ]` — L1 and L2 mix: useful with correlated predictors
> Narration: Ridge, or L two, minimizes the squared error plus lambda times the sum of the squared coefficients, with a closed solution: X transposed X plus lambda times the identity, inverted. It shrinks all the coefficients, but almost never takes them to zero. Lasso, or L one, adds lambda times the absolute values, and takes coefficients exactly to zero: it does variable selection. Elastic Net mixes both and is useful with correlated predictors.

### Geometry and Bayesian approach
**L2 (Ridge)**
- Constraint region: **circle** (β₁² + β₂² ≤ t)
- The solution touches the edge without favoring the axes
- It is equivalent to a **Gaussian prior** over β
- Small but **non-zero** coefficients
**L1 (Lasso)**
- Constraint region: **diamond** (|β₁| + |β₂| ≤ t)
- The **corners** are on the axes → coefficients at **0**
- It is equivalent to a **Laplace prior** over β
- **disperse** and interpretable model
> Narration: With L two, the constraint region is a circle: the solution touches the edge without favoring the axes. It is equivalent to a Gaussian prior, and leaves coefficients small but non-zero. With L one, the region is a rhombus, and its corners are on the axes, so some coefficients remain zero. It is equivalent to a Laplace prior, and gives dispersed and interpretable models.

### Example with one variable (centered data): Sxy = 12, Sxx = 8
| λ | Ridge: Sxy / (Sxx + λ) | Lasso: max(Sxy − λ, 0) / Sxx |
|---|---|---|
| 0 | 12 / 8 = 1.50 | 12 / 8 = 1.50 |
| 2 | 12 / 10 = 1.20 | 10 / 8 = 1.25 |
| 4 | 12 / 12 = 1.00 | 8 / 8 = 1.00 |
| 8 | 12 / 16 = 0.75 | 4 / 8 = 0.50 |
| 12 | 12 / 20 = 0.60 | 0 / 8 = 0.00 |

*Note:* Ridge reduces smoothly; Lasso subtracts a constant and reaches 0
> Narration: With a centered variable, S x y equal to twelve and S x x equal to eight, without penalty the coefficient is one point five. With Ridge, the coefficient is twelve over eight plus lambda: with lambda four it is equal to one, with eight, zero point seventy-five, and with twelve, zero point sixty. With Lasso, it is the maximum between twelve minus lambda and zero, between eight: with lambda four it is equal to one, with eight, zero point five, and with twelve, exactly zero. Ridge reduces smoothly, and Lasso subtracts to constant and reaches zero.

### How to choose λ and apply regularization
1. **Standardize the predictors (mean 0, deviation 1)**
2. **Do not penalize the intercept β₀**
3. **Test a grid of λ values (logarithmic scale)**
4. **K-fold cross-validation: choosing the λ with the smallest error**
5. **1 standard error rule: simplest λ within 1 SE of the minimum**
> Narration: To apply regularization: first the predictors are standardized, because the penalty depends on the scale. The interception is not penalized. A grid of lambda values on a logarithmic scale is tested. With cross validation of k blocks, the lambda with the lowest error is chosen. And with the one standard error rule, the simplest lambda within one standard error of the minimum is chosen.

### Quiz: Why can Lasso take coefficients exactly to zero?
- a) Because it uses a Gaussian prior
- b) Because its constraint region (rhombus) has corners on the axes
- c) Because it has no parameter λ
- d) Because you ignore the error
**Correct: b** — The corners of the rhombus fall on the axes: coefficients at 0.

### Quiz: Before applying regularization it is advisable:
- a) Delete the intercept
- b) Use only one variable
- c) Increase n
- d) Standardize predictors
**Correct: d** — The penalty depends on the scale of each variable.

### Quiz: The value of λ is usually chosen by:
- a) Cross validation
- b) The value of R²
- c) The order of the columns
- d) The median of Y
**Correct: a** — The λ with the lowest cross-validation error is chosen.

### Case study
**Prompt:** A model has 200 predictors, n = 150 observations, many correlated, and only ~10 are expected to be relevant. What method would you use and why? Furthermore, with Sxy = 12 and Sxx = 8, calculate the Ridge coefficient with λ = 8 and the Lasso coefficient with λ = 8.
**Solution:**
- **p = 200 > n = 150**: least squares has no unique solution
- Few relevant variables → **Lasso** (select); correlated → **Elastic Net**
- **Ridge** (λ = 8): 12 / (8 + 8) = **0.75**
- **Lasso** (λ = 8): (12 − 8) / 8 = **0.50**
- Choosing λ with **cross-validation** and **standardized** predictors

### Exam summary
- **Ridge (L2)**: λΣβ², shrink; Gaussian prior
- **Lasso (L1)**: λΣ|β|, zeros; Prior of Laplace
- **Elastic Net**: mix of L1 and L2
- **Standardize**, do not penalize β₀, **λ for cross-validation**
- **p > n** or multicollinearity → regularize
> Narration: To take to the exam: Ridge uses L two, shrinks coefficients and is equivalent to a Gaussian prior. Lasso uses L one, produces zeros and is equivalent to a Laplace prior. Elastic Net mixes both. The predictors are standardized, the intercept is not penalized, and lambda is chosen by cross-validation. And when there are more predictors than observations or multicollinearity, it is advisable to regularize.

## 06 - Logistic regression and classification metrics
*Spec:* `specs/Data Analysis - 06 - Logistic regression and classification metrics.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Logistic regression and classification metrics
*Odds, ROC curve and how to evaluate a classifier*
<sub>Data Analysis · Topic 6</sub>
> Narration: In this video we see logistic regression and how to interpret its coefficients with odds and odds ratios, and the metrics to evaluate a classifier: confusion matrix, precision, recall, F one, and the R O C curve with its area.

### Logistic regression and odds
- model: `P(Y = 1 | x) = 1 / (1 + e^−(β₀ + β₁x₁ + … + β_px_p))` — Probability between 0 and 1; the class is decided with a threshold (0.5 by default)
- Linear log-odds (logit): `ln[ p / (1 − p) ] = β₀ + β₁x₁ + … + β_px_p` — odds = p / (1 − p)
- odds ratio: `OR_j = e^(β_j)` — By increasing X_j one unit, the odds are multiplied by e^(β_j)
> Narration: Logistic regression gives the probability of class one as one over one plus e to the minus linear combination. The class is decided with a threshold, usually zero point five. The logarithm of the odds, or logit, is linear in the predictors, where the odds are p divided by one minus p. The odds ratio of each variable is e to beta: by increasing X j by one unit, the odds are multiplied by e to beta j.

### Example: logit z = −2 + 0.7 x
| x | z | p = 1 / (1 + e^−z) | Odds = e^z |
|---|---|---|---|
| 1 | −1.3 | 0.214 | 0.27 |
| 3 | 0.1 | 0.525 | 1.11 |
| 5 | 1.5 | 0.818 | 4.48 |

*Note:* OR = e^0.7 ≈ 2.01: each unit of x approximately doubles the odds
> Narration: With logit z equal to minus two plus zero point seven times x: with x equal to one, z is minus one point three, the probability is zero point two hundred fourteen and the odds are zero point twenty-seven. With x equal to three, z is zero point one, the probability zero point five hundred twenty-five and the odds one point eleven. With x equal to five, z is one point five, probability zero point eight hundred eighteen and odds four point forty-eight. The odds ratio is e to zero point seven, close to two: each unit of x approximately doubles the odds.

### Confusion matrix and metrics (n = 200)
| Metrics | Formula | TP 60 · FP 20 · FN 15 · TN 105 |
|---|---|---|
| Accuracy | (TP + TN) / n | 165 / 200 = 0.825 |
| Precision | TP / (TP + FP) | 60 / 80 = 0.75 |
| Recall (sensitivity, TPR) | TP / (TP + FN) | 60 / 75 = 0.80 |
| Specificity (TNR) | TN / (TN + FP) | 105 / 125 = 0.84 |
| F1 | 2·P·R / (P + R) | 2·0.75·0.80 / 1.55 ≈ 0.774 |

*Note:* FPR = 1 − especificidad = 20 / 125 = 0.16
> Narration: With sixty true positives, twenty false positives, fifteen false negatives and one hundred and five true negatives, out of two hundred cases: the accuracy is one hundred sixty-five out of two hundred, zero point eight hundred twenty-five. The precision is sixty out of eighty: zero point seventy-five. The recall, or sensitivity, is sixty over seventy-five: zero point eighty. The specificity is one hundred five out of one hundred twenty-five: zero point eighty-four. And F one is two times zero point seventy-five times zero point eighty, between one point fifty-five: about zero point seven hundred seventy-four. The false positive rate is twenty in one hundred and twenty-five: zero point sixteen.

### Threshold and ROC curve
**Decision threshold**
- **Upload**: more **accuracy**, less **recall**
- **Lower it**: more **recall**, less **accuracy**
- It is chosen according to the **cost of errors**
- Ex.: fraud/illness → prioritize **recall**
**ROC curve and AUC**
- **TPR vs FPR** curve when varying the threshold
- **AUC = 0.5**: chance · **AUC = 1**: perfect
- AUC = P(score of a positive > that of a negative)
- With **unbalanced** classes: also use **precision–recall**
> Narration: Raising the threshold gives more precision and less recall, and lowering it gives the opposite. It is chosen according to the cost of errors: in fraud or illness, recall is prioritized. The R O C curve plots the rate of true positives against the rate of false positives when varying the threshold. An A U C of zero point five is random and one is perfect. It is equivalent to the probability that a positive has a higher score than a negative. With unbalanced classes, it is also worth looking at the precision versus recall curve.

### Quiz: In logistic regression, the odds ratio of a variable with coefficient β is:
- a) β
- b) ln β
- c) e^β
- d) 1 / β
**Correct: c** — OR = e^β.

### Quiz: A classifier with AUC = 0.5 behaves like:
- a) A random classifier
- b) A perfect classifier
- c) One with 50% accuracy always
- d) One who always gets the positive kind right
**Correct: a** — AUC 0.5 = no ability to discriminate.

### Quiz: If the decision threshold is raised from 0.5 to 0.8:
- a) Recall goes up and precision goes down
- b) Both metrics always go up
- c) It doesn't change anything
- d) Precision usually increases and recall decreases
**Correct: d** — Less positive predictions are made, but more certain.

### Case study
**Prompt:** A logistic model has logit z = −2 + 0.7x. A client with x = 4: calculates p and the class with threshold 0.5. Additionally, with positive (0.9, 0.6) and negative (0.7, 0.2) scores, it calculates the pairwise AUC.
**Solution:**
- z = −2 + 0.7·4 = **0.8** → **p = 1/(1 + e^−0.8) ≈ 0.690**
- Odds = e^0.8 ≈ **2.23** · class with threshold 0.5: **1 (positive)**
- Pairs (positive, negative): 0.9>0.7 ✓, 0.9>0.2 ✓, 0.6>0.7 ✗, 0.6>0.2 ✓
- Hits = **3 of 4** → **AUC = 0.75**
- With threshold 0.8 the client (p = 0.69) would move to **class 0**

### Exam summary
- **logit = ln(p/(1−p)) = β₀ + β₁x₁ + …** · **OR = e^β**
- **Precision**, **recall**, **F1**, accuracy, specificity
- **Threshold ↑**: precision ↑, recall ↓
- **ROC**: TPR vs FPR · **AUC** 0.5 chance, 1 perfect
- Unbalanced classes: **PR**, F1, not just accuracy
> Narration: To take to the exam: the logit is linear in the predictors and the odds ratio is e to beta. The main metrics are precision, recall, F one, accuracy and specificity. Raising the threshold increases precision and lowers recall. The R O C curve plots the rate of true positives against the rate of false positives, and the A U C is zero point five for chance and one for perfect. And with unbalanced classes you must also use precision against recall and F one.

## 07 - Cross validation and k-means
*Spec:* `specs/Data Analysis - 07 - Cross validation and k-means.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Cross validation and k-means
*Evaluate and tune models, and group data without labels*
<sub>Data Analysis · Topic 7</sub>
> Narration: In this video we see cross validation to estimate the performance of a model and adjust hyperparameters, and the k means clustering algorithm with its criteria to choose the number of groups.

### K-fold cross validation
- Procedure: `Split the data into k blocks · train with k − 1 · validate with 1 · repeat k times` — Each observation is used to validate exactly once
- error estimate: `CV_k = (1/k) · Σ Errorᵢ     EE ≈ s / √k` — s: deviation between block errors
- Cost: `Grid search: (# combinations) × k trainings` — Ex: 4 λ values × 5 blocks = 20 settings
> Narration: In k-block cross-validation, the data is divided into k parts, trained with k minus one, validated with one, and repeated k times. Each observation is used to validate exactly once. The estimated error is the average of the errors of the k blocks, with a standard error close to s between the root of k. The cost of a grid search is the number of combinations times k: four lambda values times five blocks is twenty fits.

### Variants and good practices
| Variant / practice | Idea | When |
|---|---|---|
| k-fold (k = 5 or 10) | k blocks; good bias-variance balance | general use |
| Layered | Maintains class proportion | Unbalanced classification |
| Leave-one-out (LOOCV) | k = n: n models | Few data; expensive |
| time series | Train with the past, validate with the future | Temporary data |
| Avoid data leaks | Preprocess within each block | Always |

*Note:* Final test set: touched once, at the end of the selection
> Narration: K-fold validation with k of five or ten gives a good balance between bias and variance. The stratified maintains the proportion of classes, useful with unbalanced classification. Leave one out uses k equal to n, with n models: it is expensive and used with little data. With time series you train with the past and validate it with the future. And data leakage must always be avoided by preprocessing within each block. The final test set is played only once.

### Example: n = 100, k = 5 (blocks of 20, training with 80)
| block | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| MSE | 4.0 | 5.0 | 4.5 | 5.5 | 6.0 |
| Deviation vs mean | −1.0 | 0 | −0.5 | +0.5 | +1.0 |

*Note:* Mean = 5.0 · s = √(2.5/4) ≈ 0.79 · EE ≈ 0.79/√5 ≈ 0.35 → MSE_CV ≈ 5.0 ± 0.35
> Narration: With n equal to one hundred and k equal to five, each block has twenty observations and is trained with eighty. The root mean square errors of the five blocks are four, five, four point five, five point five, and six. The mean is five, and the deviations are minus one, zero, minus zero point five, zero point five and one. The standard deviation is the root of two point five over four, near zero point seventy-nine, and the standard error is zero point seventy-nine over root five, near zero point thirty-five. So the cross-validation error is about five, plus or minus zero point thirty-five.

### K-means algorithm (clustering)
1. **Choose k and initialize k centroids (k-means++)**
2. **Assign each point to the nearest centroid**
3. **Recalculate each centroid as the mean of its group**
4. **Repeat until assignments do not change**
5. **Minimizes the inertia J = ΣΣ ‖x − μ_k‖²**
> Narration: K means chooses k, initializes k centroids, preferably with k means plus plus, assigns each point to the nearest centroid, recalculates each centroid as the mean of its group, and repeats until the assignments do not change. Minimizes inertia: the sum of the squared distances of each point to its centroid.

### Example and criteria for choosing k
| concept | Calculation | Result |
|---|---|---|
| Puntos 1, 2, 6, 7 · k = 2 · μ = (1, 7) | Assignment: {1, 2} and {6, 7} | μ = 1.5 y 6.5 |
| Inertia | 0.25 + 0.25 + 0.25 + 0.25 | J = 1.0 |
| Elbow method: J(k) = 100, 40, 20, 17, 15 | Falls: 60, 20, 3, 2 | Elbow at k = 3 |
| Silhouette: a = 1, b = 3 | s = (b − a) / max(a, b) = 2/3 | s ≈ 0.67 (good group) |

*Note:* Silhouette: close to 1 = well grouped · close to 0 = on the border · negative = poorly assigned
> Narration: With points one, two, six and seven, k equal to two and initial centroids one and seven: the assignment forms groups one and two, and six and seven, and the centroids become one point five and six point five. Inertia is four times zero point twenty-five: one. With the elbow method, if the inertia for k from one to five is one hundred, forty, twenty, seventeen, and fifteen, the falls are sixty, twenty, three, and two, so the elbow is at k equals three. The silhouette is b minus a between the maximum of a and b: with a equal to one and b equal to three, two thirds, near zero point sixty-seven, a good group.

### Quiz: In k-fold cross validation, each observation is used to validate:
- a) Never once
- b) exactly once
- c) k times
- d) Only in the last block
**Correct: b** — Each block serves as validation only once.

### Quiz: A data leak occurs, for example, when:
- a) Separates before preprocessing
- b) Trains with more data
- c) Cross validation is used
- d) Normalization is calculated with data that is then used to validate
**Correct: d** — Preprocessing should be fine-tuned only with the training data of each block.

### Quiz: The elbow method for choosing k looks for:
- a) The k where the reduction in inertia flattens out
- b) The k with the greatest inertia
- c) k equals n
- d) The k with negative silhouette
**Correct: a** — The elbow marks when more groups no longer improve much.

### Case study
**Prompt:** A model is evaluated with 5-fold: MSE = 3, 4, 5, 4, 4. Calculate the cross-validation MSE and its approximate standard error. Then group the points 1, 2, 6, 7 with k = 2 and initial μ (2, 6): what are the groups and the inertia?
**Solution:**
- **MSE_CV** = (3 + 4 + 5 + 4 + 4) / 5 = **4.0**
- Desviaciones: −1, 0, +1, 0, 0 → Σ² = 2 → s = √(2/4) ≈ **0.71**
- **EE** ≈ 0.71 / √5 ≈ **0.32** → **4.0 ± 0.32**
- k-means: 1, 2 → centroid 2 · 6, 7 → centroid 6 → groups **{1, 2}** and **{6, 7}**
- New centroids **1.5** and **6.5** · **J = 4·0.25 = 1.0**

### Exam summary
- **k-fold**: train with k−1, validate with 1; **CV = average of the k errors**
- **Stratified**, **LOOCV**, time series; avoid **data leak**
- **Grid**: combinations × k settings; final test **one time only**
- **k-means**: assign → mean → repeat; minimizes **J = ΣΣ‖x−μ‖²**
- **k**: **elbow** and **silhouette index** s = (b−a)/max(a,b)
> Narration: Takeaway: k-block cross-validation trains with k minus one, validates with one, and the error is the average of the k errors. There are stratified, leave one out and time series variants, and data leakage must be avoided. The grid search costs combinations per k fits, and the final test is used only once. K means assigns, recalculates averages and repeats, minimizing inertia. And to choose k, the elbow and the silhouette are used, b minus a between the maximum of a and b.

## 08 - Matrix factorization and PCA
*Spec:* `specs/Data Analysis - 08 - Matrix factorization and PCA.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Matrix factorization and PCA
*LU, QR and principal component analysis*
<sub>Data Analysis · Topic 8</sub>
> Narration: In this video we look at matrix factorization, L U and Q R, and principal component analysis, or P C A: how it is derived from the covariance matrix, how it is interpreted, and how many components to keep.

### Matrix factorization
| Factoring | shape | Main use |
|---|---|---|
| LU | A = L·U | Solve Ax = b; determinant |
| QR | A = Q·R (Q orthogonal) | Stable least squares |
| Autodecomp. | A = V·Λ·V⁻¹ | PCA (covariance) |
| SVD | A = U·Σ·Vᵀ | PCA, compression, recommendation |

*Note:* Decomposing a matrix into simple factors makes it easier to calculate, solve and reduce dimension
> Narration: L U factorization writes A as a lower triangular matrix by an upper triangular matrix: it is used to solve systems quickly and calculate determinants. The Q R writes A as an orthogonal matrix by an upper triangular one: it gives stable least squares. The self-decomposition writes A as V times lambda times inverse V, and in symmetric matrices V is orthogonal: basis of P C A. And the S V D writes A as U times sigma times V transposed: it is used for P C A, compression and recommendation systems.

### LU example: A = [[2, 1], [4, 3]], b = (3, 7)
| Passed | Calculation | Result |
|---|---|---|
| Elimination: factor 4/2 | L = [[1, 0], [2, 1]]  ·  U = [[2, 1], [0, 1]] | A = L·U ✓ |
| Forward substitution: L·y = b | y₁ = 3 · y₂ = 7 − 2·3 | y = (3, 1) |
| Backward substitution: U x = y | x₂ = 1 · 2x₁ + 1 = 3 | x = (1, 1) |
| Determinant | det A = 2·1 | 2 |

*Note:* Factor once and reuse L and U for many vectors b
> Narration: For A equals two, one, four, three, and b equals three, seven: elimination with a factor of four between two gives L equals one, zero, two, one, and U equals two, one, zero, one. Forward substitution solves L times y equals b: and one is three, and two is seven minus two times three, one. Backward substitution solves U for x equals y: x two is one, and two x one plus one is three, so x one is one. The determinant is two times one, two. Factor once and reuse L and U for many vectors b.

### Gram–Schmidt QR example: columns a₁ = (3, 4), a₂ = (1, 2)
| Passed | Calculation | Result |
|---|---|---|
| q₁ = a₁ / ‖a₁‖ | ‖a₁‖ = 5 | q₁ = (0.6, 0.8), r₁₁ = 5 |
| r₁₂ = q₁ · a₂ | 0.6·1 + 0.8·2 | 2.2 |
| u₂ = a₂ − r₁₂·q₁ | (1, 2) − 2.2·(0.6, 0.8) = (−0.32, 0.24) | ‖u₂‖ = 0.4 = r₂₂ |
| q₂ = u₂ / ‖u₂‖ | (−0.32, 0.24) / 0.4 | q₂ = (−0.8, 0.6) |
| Result | R = [[5, 2.2], [0, 0.4]] | Q = [q₁ q₂], QᵀQ = I |

*Note:* Q has orthonormal columns; R is upper triangular
> Narration: In the Q R by Gram Schmidt, with columns three, four and one, two: q one is to one between its norm, five, so q one is zero point six, zero point eight. The product of q one with a two is zero point six plus one point six, two point two. This component is subtracted by two: there remains minus zero point thirty-two, zero point twenty-four, of the norm zero point four. Normalizing, q two is minus zero point eight, zero point six. So R is five, two point two, zero, zero point four, and Q has orthonormal columns.

### PCA: principal component analysis
1. **Center (and standardize) variables**
2. **Calculate the covariance matrix C = XᵀX/(n − 1)**
3. **Find values and eigenvectors of C**
4. **Sort by eigenvalue: PC₁ = greatest variance**
5. **Project: Z = X·W (columns of W = chosen eigenvectors)**
> Narration: The P C A has five steps. Variables are focused, and almost always standardized. The covariance matrix, X transposed X between n minus one, is calculated. Their values and eigenvectors are found. They are ordered by eigenvalue: the first component has the greatest variance. And the data is projected with Z equal to X times W, where the columns of W are the chosen eigenvectors.

### Derivation and interpretation
- Idea: `max_w Var(Xw) = wᵀ C w   sujeto a   ‖w‖ = 1   →   C w = λ w` — The direction of maximum variance is the eigenvector with the largest eigenvalue
- Explained variance: `VE_k = λ_k / Σ λ_j      acumulada: Σ_{i≤k} λ_i / Σ λ_j` — Keep components up to ≈ 80–95% cumulative, or by the elbow of the scree plot
- Relationship with SVD: `X = U Σ Vᵀ   →   λ_k = σ_k² / (n − 1);  V = vectores propios` — In practice PCA is calculated with SVD (more stable)
> Narration: The derivation searches for the direction w of norm one that maximizes the variance of X by w, which is w transposed C w. The solution satisfies C w equal to lambda w: the eigenvector with the largest eigenvalue. The explained variance of each component is its eigenvalue among the sum of all, and components are retained up to about eighty to ninety-five percent cumulatively, or by the elbow of the scree plot. And in practice the P C A is calculated with the S V D, where lambda is sigma squared between n minus one and V contains the eigenvectors.

### PCA example: C = [[3, 1], [1, 3]]
| Calculation | Result |
|---|---|
| Eigenvalues: det(C − λI) = (3 − λ)² − 1 = 0 | λ₁ = 4, λ₂ = 2 |
| Eigenvectors (normalized) | v₁ = (1, 1)/√2 · v₂ = (1, −1)/√2 |
| Explained variance | PC₁: 4/6 = 66.7 % · PC₂: 33.3 % |
| Projection of x = (2, 0) onto PC₁: (2·1 + 0·1)/√2 | z₁ ≈ 1.414 |
| Reconstruction with PC₁ only: z₁·v₁ | (1, 1) |

*Note:* Reducing from 2 to 1 dimension preserves 66.7% of the variance
> Narration: With the covariance matrix three, one, one, three: the determinant of C minus lambda I is three minus lambda, squared, minus one, equals zero, with eigenvalues four and two. The normalized eigenvectors are one, one over root two, and one, minus one over root two. The explained variance of the first component is four out of six, sixty-six point seven percent, and that of the second, thirty-three point three. The centered point two, zero is projected onto the first component in two times one plus zero, between root two: one point four hundred fourteen. Rebuilding with just that component gives you one, one. Reducing from two to one dimension preserves sixty-six point seven percent of the variance.

### Quiz: The first principal component (PC₁) corresponds to:
- a) The eigenvector with the smallest eigenvalue
- b) The meaning of the data
- c) The eigenvector with the largest eigenvalue of the covariance matrix
- d) The first original variable
**Correct: c** — PC₁ is the direction of maximum variance.

### Quiz: LU factorization is mainly used for:
- a) Solve linear systems efficiently
- b) Calculate the mean
- c) Group data
- d) Normalize variables
**Correct: a** — Factor once and solve many systems Ax = b.

### Quiz: In QR factorization:
- a) Q is triangular and R is orthogonal
- b) Q is diagonal
- c) R is the inverse of Q
- d) Q has orthonormal columns and R is upper triangular
**Correct: d** — A = Q·R with QᵀQ = I and R upper triangular.

### Case study
**Prompt:** A covariance matrix is C = [[3, 1], [1, 3]]. (a) Find the cumulative explained variance of PC₁. (b) How many components to keep for ≥ 90%? (c) Solve with LU the system 2x₁ + x₂ = 3, 4x₁ + 3x₂ = 7.
**Solution:**
- Eigenvalues **λ₁ = 4, λ₂ = 2** · sum = **6**
- **PC₁**: 4/6 = **66.7 %** (acumulada)
- ≥ 90% → **2 components** are required (PC₁ + PC₂ = 100%)
- LU: L = [[1,0],[2,1]], U = [[2,1],[0,1]] → L·y = (3, 7) → **y = (3, 1)**
- U x = y → x₂ = 1, 2x₁ + 1 = 3 → **x = (1, 1)**

### Exam summary
- **LU**: A = LU · **QR**: A = QR (Q orthogonal)
- **PCA**: center → covariance → **eigenvalues/vectors** → project
- **PC₁** = eigenvector of **largest λ**; **VE = λₖ/Σλ**
- **SVD**: λ = σ²/(n − 1); This is how it is calculated in practice
- Keep components by **cumulative variance** (≈ 90%) or **elbow**
> Narration: Takeaway for the exam: A equals L U and A equals Q R are factorizations, with Q orthogonal. The P C A centers the data, calculates the covariance, finds values and eigenvectors, and projects. The first component is the eigenvector with the largest eigenvalue, and the explained variance is lambda k divided by the sum. In practice it is calculated with S V D, where lambda is sigma squared over n minus one. And components are preserved by accumulated variance, about ninety percent, or by the elbow.

