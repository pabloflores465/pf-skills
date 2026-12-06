# Curso Libre Configuración 2

Videos: 8. Nombre en las specs: Análisis de datos. Prefijo de archivo: Análisis de datos.

## 01 - Probabilidad, conjuntos y combinatoria
*Spec:* `specs/Análisis de datos - 01 - Probabilidad, conjuntos y combinatoria.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Probabilidad, conjuntos y combinatoria
*El fundamento teórico de la ciencia de datos*
<sub>Análisis de datos · Tema 1</sub>
> Narración: En este video vemos los fundamentos teóricos de la ciencia de datos: la teoría de conjuntos, los axiomas de la probabilidad, la probabilidad condicional y el teorema de Bayes, y la combinatoria con permutaciones y combinaciones.

### Teoría de conjuntos
| Operación | Notación | Significado |
|---|---|---|
| Unión | A ∪ B | Elementos en A, en B o en ambos |
| Intersección | A ∩ B | Elementos en A y en B |
| Complemento | Aᶜ | Elementos fuera de A |
| Diferencia | A \ B | En A pero no en B |
| De Morgan | (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ | (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ |

*Nota:* Eventos = conjuntos de resultados; Ω es el espacio muestral
> Narración: La unión contiene los elementos que están en A, en B o en ambos. La intersección, los que están en ambos. El complemento, los que están fuera de A. La diferencia, los que están en A pero no en B. Las leyes de De Morgan dicen que el complemento de una unión es la intersección de los complementos, y el complemento de una intersección es la unión de los complementos. Los eventos son conjuntos de resultados, y omega es el espacio muestral.

### Axiomas y reglas de probabilidad
- Axiomas de Kolmogorov: `P(A) ≥ 0  ·  P(Ω) = 1  ·  P(A ∪ B) = P(A) + P(B) si A ∩ B = ∅` — De ellos se deduce: 0 ≤ P(A) ≤ 1 y P(Aᶜ) = 1 − P(A)
- Regla de la suma: `P(A ∪ B) = P(A) + P(B) − P(A ∩ B)` — Se resta la intersección para no contarla dos veces
- Equiprobable: `P(A) = casos favorables / casos posibles` — Ej.: suma 7 con dos dados: 6/36 = 1/6
> Narración: Los axiomas de Kolmogorov dicen que la probabilidad es no negativa, que la del espacio muestral es uno, y que para eventos disjuntos la probabilidad de la unión es la suma. De ahí se deduce que la probabilidad está entre cero y uno y que la del complemento es uno menos la del evento. La regla de la suma es P de A más P de B menos P de la intersección, para no contarla dos veces. Y en espacios equiprobables, es casos favorables entre casos posibles: la suma siete con dos dados es seis entre treinta y seis, un sexto.

### Probabilidad condicional, independencia y Bayes
- Probabilidad condicional: `P(A | B) = P(A ∩ B) / P(B)    (P(B) > 0)` — Regla del producto: P(A ∩ B) = P(A | B) · P(B)
- Independencia: `P(A ∩ B) = P(A) · P(B)   ⇔   P(A | B) = P(A)` — Saber B no cambia la probabilidad de A
- Teorema de Bayes: `P(A | B) = P(B | A) · P(A) / P(B)` — P(B) = P(B | A)P(A) + P(B | Aᶜ)P(Aᶜ) (probabilidad total)
> Narración: La probabilidad condicional de A dado B es la probabilidad de la intersección entre la de B, y de ahí sale la regla del producto. Dos eventos son independientes si la probabilidad de la intersección es el producto de las probabilidades, es decir, saber B no cambia la probabilidad de A. El teorema de Bayes dice que P de A dado B es P de B dado A por P de A, entre P de B, donde P de B se calcula con la probabilidad total.

### Ejemplos de probabilidad
| Problema | Cálculo | Resultado |
|---|---|---|
| Carta: corazón o figura (J, Q, K) | 13/52 + 12/52 − 3/52 | 22/52 ≈ 0.423 |
| Filtro de spam: P(spam) = 0.3, P(palabra \| spam) = 0.6, P(palabra \| no spam) = 0.1 | P(palabra) = 0.6·0.3 + 0.1·0.7 = 0.25 | — |
| P(spam \| palabra) (Bayes) | 0.6·0.3 / 0.25 = 0.18 / 0.25 | 0.72 |
| Dos monedas: ambas cara | 1/2 · 1/2 (independientes) | 0.25 |

*Nota:* Bayes actualiza la probabilidad a priori (0.30) con la evidencia: posterior 0.72
> Narración: Al sacar una carta, la probabilidad de corazón o figura es trece cincuentaidosavos más doce cincuentaidosavos menos tres cincuentaidosavos, veintidós cincuentaidosavos, cerca de cero punto cuatrocientos veintitrés. En un filtro de spam con probabilidad de spam de cero punto tres, probabilidad de la palabra dado spam de cero punto seis, y dado no spam de cero punto uno, la probabilidad de la palabra es cero punto veinticinco. Por Bayes, la probabilidad de spam dada la palabra es cero punto dieciocho entre cero punto veinticinco: cero punto setenta y dos. Y dos monedas independientes dan dos caras con probabilidad un cuarto. Bayes actualiza el a priori de cero punto treinta al posterior de cero punto setenta y dos.

### Combinatoria
| Concepto | Fórmula | Ejemplo (n = 5, r = 3) |
|---|---|---|
| Factorial | n! = n·(n−1)·…·1 | 5! = 120 |
| Permutaciones (importa el orden) | nPr = n! / (n − r)! | 5P3 = 60 |
| Combinaciones (no importa el orden) | nCr = n! / ( r!(n − r)! ) | 5C3 = 10 |
| Relación | nCr = nPr / r! | 10 = 60 / 6 |
| Con repetición (orden) | nʳ | 5³ = 125 |

*Nota:* nCr = nC(n−r) · número de subconjuntos de un conjunto de n elementos: 2ⁿ
> Narración: El factorial de n es el producto de n por todos los enteros menores. Las permutaciones, cuando importa el orden, son n factorial entre n menos r factorial: cinco permutaciones de tres son sesenta. Las combinaciones, cuando no importa el orden, son n factorial entre r factorial por n menos r factorial: cinco combinaciones de tres son diez. Se relacionan: nCr es nPr entre r factorial, diez igual a sesenta entre seis. Con repetición y orden, son n a la r: cinco al cubo, ciento veinticinco. Y un conjunto de n elementos tiene dos a la n subconjuntos.

### Quiz: La regla de la suma de probabilidades es:
- a) P(A ∪ B) = P(A) + P(B)
- b) P(A ∪ B) = P(A) + P(B) − P(A ∩ B)
- c) P(A ∪ B) = P(A)·P(B)
- d) P(A ∪ B) = P(A) − P(B)
**Correcta: b** — Se resta la intersección para no contarla dos veces.

### Quiz: ¿Cuánto vale 5C2 (combinaciones de 5 elementos tomados de 2 en 2)?
- a) 20
- b) 5
- c) 25
- d) 10
**Correcta: d** — 5C2 = 5! / (2!·3!) = 10.

### Quiz: Los eventos A y B son independientes si:
- a) P(A ∩ B) = P(A)·P(B)
- b) P(A ∩ B) = 0
- c) P(A ∪ B) = 1
- d) P(A) = P(B)
**Correcta: a** — Independencia: la probabilidad conjunta es el producto.

### Caso práctico
**Enunciado:** Un equipo de analítica tiene 8 personas. (a) ¿De cuántas formas se escoge un comité de 3? (b) ¿Y de cuántas se asignan 3 puestos distintos (líder, analista, ingeniero)? (c) Si el comité de 3 se escoge al azar, ¿cuál es la probabilidad de que incluya a una persona dada?
**Solución:**
- Comité (orden no importa): **8C3** = 8·7·6 / 3! = **56**
- Puestos distintos (orden importa): **8P3** = 8·7·6 = **336**
- Relación: 336 / 3! = **56** ✓
- Comités con la persona dada: **7C2** = **21**
- **P** = 21 / 56 = **0.375** (= 3/8)

### Resumen para el examen
- **Conjuntos**: ∪, ∩, complemento, **De Morgan**
- **P(A ∪ B) = P(A) + P(B) − P(A ∩ B)**
- **P(A | B) = P(A ∩ B)/P(B)** · independencia: **P(A ∩ B) = P(A)P(B)**
- **Bayes**: P(A | B) = P(B | A)P(A)/P(B)
- **nPr = n!/(n−r)!** · **nCr = n!/(r!(n−r)!)**
> Narración: Para llevar al examen: las operaciones de conjuntos son unión, intersección y complemento, con las leyes de De Morgan. La regla de la suma resta la intersección. La probabilidad condicional es la intersección entre la de B, y la independencia es que la intersección sea el producto. Bayes actualiza el a priori con la evidencia. Y en combinatoria, las permutaciones son n factorial entre n menos r factorial, y las combinaciones dividen además entre r factorial.

## 02 - Variables aleatorias y distribuciones
*Spec:* `specs/Análisis de datos - 02 - Variables aleatorias y distribuciones.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Variables aleatorias y distribuciones
*Esperanza, varianza y las distribuciones más comunes*
<sub>Análisis de datos · Tema 2</sub>
> Narración: En este video vemos las variables aleatorias discretas y continuas, la esperanza y la varianza, y las distribuciones más usadas en ciencia de datos: Bernoulli, binomial, Poisson, uniforme, normal y exponencial.

### Variable aleatoria: discreta y continua
|  | Discreta | Continua |
|---|---|---|
| Valores | Contables (0, 1, 2, …) | Un intervalo de números reales |
| Función de probabilidad | PMF: p(x) = P(X = x) | PDF: f(x) ≥ 0, ∫ f = 1 |
| Probabilidad de un valor | P(X = x) = p(x) | P(X = x) = 0 (solo hay probabilidad en intervalos) |
| Probabilidad de un intervalo | Σ p(x) | ∫ₐᵇ f(x) dx |
| Función acumulada (CDF) | F(x) = P(X ≤ x) = Σ p | F(x) = ∫ f hasta x |

*Nota:* La CDF siempre es no decreciente, con F(−∞) = 0 y F(+∞) = 1
> Narración: Una variable aleatoria discreta toma valores contables y se describe con una función de masa de probabilidad, p de x igual a P de X igual a x. Una continua toma valores en un intervalo y se describe con una función de densidad, mayor o igual a cero, con integral uno. En una continua, la probabilidad de un valor exacto es cero: solo hay probabilidad en intervalos, dada por la integral de la densidad. La función acumulada, F de x igual a P de X menor o igual a x, siempre es no decreciente, de cero a uno.

### Esperanza y varianza
- Esperanza (media): `E[X] = Σ x·p(x)   ·   E[X] = ∫ x·f(x) dx` — Linealidad: E[aX + b] = a·E[X] + b
- Varianza y desviación estándar: `Var(X) = E[(X − μ)²] = E[X²] − (E[X])²   ·   σ = √Var(X)` — Var(aX + b) = a²·Var(X)
- Suma de independientes: `E[X + Y] = E[X] + E[Y]  ·  Var(X + Y) = Var(X) + Var(Y)` — La esperanza siempre suma; la varianza solo si X e Y son independientes
> Narración: La esperanza es la suma de x por p de x, en el caso discreto, o la integral de x por la densidad. Es lineal: la esperanza de a X más b es a por la esperanza de X, más b. La varianza es la esperanza de X menos mu, al cuadrado, que es igual a la esperanza de X cuadrado menos la esperanza de X al cuadrado. La desviación estándar es su raíz, y la varianza de a X más b es a cuadrado por la varianza. La esperanza de una suma siempre suma, pero la varianza solo suma si las variables son independientes.

### Ejemplo: X toma 1, 2, 3 con probabilidades 0.2, 0.5, 0.3
| Cálculo | Resultado |
|---|---|
| E[X] = 1·0.2 + 2·0.5 + 3·0.3 | 2.1 |
| E[X²] = 1·0.2 + 4·0.5 + 9·0.3 | 4.9 |
| Var(X) = E[X²] − (E[X])² = 4.9 − 2.1² | 0.49 |
| σ = √0.49 | 0.7 |

*Nota:* Las probabilidades suman 1: 0.2 + 0.5 + 0.3
> Narración: Con X igual a uno, dos y tres, con probabilidades cero punto dos, cero punto cinco y cero punto tres: la esperanza es cero punto dos más uno más cero punto nueve, dos punto uno. La esperanza de X cuadrado es cero punto dos, más dos, más dos punto siete, cuatro punto nueve. La varianza es cuatro punto nueve menos dos punto uno al cuadrado: cero punto cuarenta y nueve. Y la desviación estándar es cero punto siete.

### Distribuciones comunes
| Distribución | Modelo | Media | Varianza |
|---|---|---|---|
| Bernoulli(p) | Éxito o fracaso | p | p(1 − p) |
| Binomial(n, p) | Éxitos en n ensayos | np | np(1 − p) |
| Poisson(λ) | Eventos por intervalo | λ | λ |
| Normal(μ, σ²) | Mediciones, sumas | μ | σ² |
| Exponencial(λ) | Tiempo entre eventos | 1/λ | 1/λ² |

*Nota:* Binomial: P(X = k) = C(n,k)·pᵏ·(1 − p)ⁿ⁻ᵏ · Poisson: P(X = k) = e^(−λ)·λᵏ / k!
> Narración: La Bernoulli modela un ensayo de éxito o fracaso, con media p y varianza p por uno menos p. La binomial cuenta éxitos en n ensayos, con media n p y varianza n p por uno menos p. La de Poisson cuenta eventos en un intervalo con tasa lambda, y su media y su varianza son lambda. La normal modela mediciones y errores, y por el teorema del límite central, sumas de variables. Y la exponencial modela el tiempo entre eventos de Poisson, con media uno entre lambda.

### Cálculos típicos
| Problema | Cálculo | Resultado |
|---|---|---|
| X ~ Bin(10, 0.3): P(X = 3) | C(10,3)·0.3³·0.7⁷ = 120·0.027·0.0824 | ≈ 0.267 |
| Bin(10, 0.3): media y desviación | np = 3 · √(10·0.3·0.7) = √2.1 | 3 · 1.45 |
| X ~ Poisson(4): P(X = 2) | e⁻⁴·4² / 2! = 0.0183·8 | ≈ 0.147 |
| X ~ N(100, 15²): P(X < 115) | z = (115 − 100)/15 = 1 → Φ(1) | ≈ 0.841 |
| N(100, 15²): P(85 < X < 115) | Φ(1) − Φ(−1) | ≈ 0.683 (regla 68-95-99.7) |

*Nota:* Estandarización: Z = (X − μ)/σ ~ N(0, 1)
> Narración: Con una binomial de diez ensayos y probabilidad cero punto tres, la probabilidad de tres éxitos es diez combinaciones tres por cero punto tres al cubo por cero punto siete a la séptima: cerca de cero punto doscientos sesenta y siete. La media es tres y la desviación es raíz de dos punto uno, uno punto cuarenta y cinco. Con una Poisson de lambda cuatro, la probabilidad de dos eventos es e a la menos cuatro por dieciséis entre dos: cero punto ciento cuarenta y siete. Con una normal de media cien y desviación quince, la probabilidad de ser menor que ciento quince es fi de uno, cerca de cero punto ochocientos cuarenta y uno, y entre ochenta y cinco y ciento quince, cerca de cero punto seiscientos ochenta y tres: la regla sesenta y ocho, noventa y cinco, noventa y nueve punto siete. Se estandariza con Z igual a X menos mu entre sigma.

### Quiz: La varianza de una variable aleatoria se puede calcular como:
- a) E[X] − E[X²]
- b) E[X]²
- c) E[X²] − (E[X])²
- d) √E[X]
**Correcta: c** — Var(X) = E[X²] − (E[X])².

### Quiz: Para una variable de Poisson(λ), se cumple que:
- a) Media = varianza = λ
- b) Media = λ y varianza = λ²
- c) Media = 1/λ
- d) Varianza = λ(1 − λ)
**Correcta: a** — En la Poisson, la media y la varianza coinciden: λ.

### Quiz: En una distribución normal, aproximadamente qué porcentaje de datos cae a ±1σ de la media?
- a) 50 %
- b) 95 %
- c) 99.7 %
- d) 68 %
**Correcta: d** — Regla 68-95-99.7: ±1σ ≈ 68 %, ±2σ ≈ 95 %, ±3σ ≈ 99.7 %.

### Caso práctico
**Enunciado:** Un sistema recibe en promedio 4 peticiones por segundo (Poisson). Además, la latencia de respuesta sigue N(μ = 200 ms, σ = 40 ms). Calcula: (a) P(X = 2) peticiones en un segundo; (b) la probabilidad de que la latencia supere 280 ms.
**Solución:**
- **(a)** P(X = 2) = e⁻⁴·4² / 2! = 0.0183·16 / 2 ≈ **0.147**
- **(b)** z = (280 − 200) / 40 = **2**
- P(Z > 2) = 1 − Φ(2) = 1 − 0.9772 ≈ **0.0228**
- Solo ≈ **2.3 %** de las respuestas superan 280 ms
- Regla empírica: ≈ 95 % entre 120 y 280 ms (±2σ)

### Resumen para el examen
- **PMF/PDF/CDF**: discreta vs continua
- **E[X]** · **Var = E[X²] − (E[X])²**
- **Binomial**: np, np(1−p) · **Poisson**: λ, λ
- **Normal**: Z = (X − μ)/σ · **68-95-99.7**
- **Exponencial**: tiempo entre eventos, media 1/λ
> Narración: Para llevar al examen: la masa, la densidad y la acumulada describen variables discretas y continuas. La esperanza es la media, y la varianza es la esperanza de X cuadrado menos la esperanza al cuadrado. La binomial tiene media n p y varianza n p por uno menos p, y la Poisson tiene media y varianza lambda. La normal se estandariza con Z igual a X menos mu entre sigma, y sigue la regla sesenta y ocho, noventa y cinco, noventa y nueve punto siete. Y la exponencial modela el tiempo entre eventos, con media uno entre lambda.

## 03 - Teorema del límite central y números pseudoaleatorios
*Spec:* `specs/Análisis de datos - 03 - Teorema del límite central y números pseudoaleatorios.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Teorema del límite central y números pseudoaleatorios
*Por qué el promedio es normal y cómo se simula el azar*
<sub>Análisis de datos · Tema 3</sub>
> Narración: En este video vemos el teorema del límite central y su utilidad en estadística, la ley de los grandes números, y cómo las computadoras simulan el azar con generadores pseudoaleatorios como el Mersenne Twister.

### Teorema del límite central (TLC)
- Enunciado: `X₁, …, Xₙ i.i.d. con media μ y varianza σ²   →   X̄ ≈ N( μ, σ²/n )` — Para n grande, sin importar la distribución original (con varianza finita)
- Error estándar de la media: `EE = σ / √n` — Cuadruplicar n reduce el error a la mitad
- Estandarización: `Z = ( X̄ − μ ) / ( σ / √n )  ~  N(0, 1)` — Regla práctica: n ≥ 30 (más si la distribución es muy asimétrica)
> Narración: El teorema del límite central dice que si tomamos n variables independientes e idénticamente distribuidas, con media mu y varianza sigma cuadrado, el promedio es aproximadamente normal, con media mu y varianza sigma cuadrado entre n, para n grande y sin importar la distribución original, mientras tenga varianza finita. El error estándar de la media es sigma entre raíz de n: cuadruplicar n reduce el error a la mitad. Se estandariza con Z igual a X barra menos mu entre sigma sobre raíz de n. Como regla práctica, n mayor o igual a treinta.

### Ley de los grandes números y TLC
|  | Ley de los grandes números | Teorema del límite central |
|---|---|---|
| Dice que | X̄ₙ → μ cuando n → ∞ | La distribución de X̄ₙ → normal |
| Habla de | El valor al que converge el promedio | La forma y dispersión de la distribución del promedio |
| Utilidad | Estimar la media con muchos datos | Intervalos de confianza y pruebas de hipótesis |

*Nota:* LGN: el promedio se acerca a μ · TLC: cuánto y cómo se dispersa alrededor de μ
> Narración: La ley de los grandes números dice que el promedio converge a mu cuando n crece; habla del valor al que converge. El teorema del límite central dice que la distribución del promedio converge a una normal; habla de su forma y su dispersión. La primera sirve para estimar la media con muchos datos, y el segundo para construir intervalos de confianza y pruebas de hipótesis.

### Ejemplo: media 50, desviación 20, muestra de 100
| Pregunta | Cálculo | Resultado |
|---|---|---|
| Error estándar | 20 / √100 | 2 |
| Distribución de X̄ | N(50, 2²) | media 50, desviación 2 |
| P(X̄ > 54) | z = (54 − 50)/2 = 2 → 1 − Φ(2) | ≈ 0.0228 |
| Intervalo del 95 % para μ (con x̄ = 50) | 50 ± 1.96·2 | (46.08, 53.92) |
| Dado de 6 caras: μ = 3.5, σ = 1.71, n = 50 | EE = 1.71/√50 | ≈ 0.242 |

*Nota:* El promedio de 100 datos casi nunca se aleja más de 4 unidades (±2 EE) de la media
> Narración: Con una población de media cincuenta, desviación veinte y una muestra de cien, el error estándar es veinte entre raíz de cien: dos. La media muestral es aproximadamente normal con media cincuenta y desviación dos. La probabilidad de que supere cincuenta y cuatro es uno menos fi de dos, cerca de cero punto cero doscientos veintiocho. El intervalo del noventa y cinco por ciento es cincuenta más o menos uno punto noventa y seis por dos: de cuarenta y seis punto cero ocho a cincuenta y tres punto noventa y dos. Y para un dado de seis caras, con media tres punto cinco y desviación uno punto setenta y uno, con n igual a cincuenta, el error estándar es cerca de cero punto doscientos cuarenta y dos.

### Números pseudoaleatorios
- Una computadora es **determinista**: genera secuencias que **parecen** aleatorias
- Un **PRNG** parte de una **semilla** (seed): misma semilla → **misma secuencia**
- **Periodo**: longitud antes de repetirse; debe ser enorme
- Calidad: **uniformidad**, **independencia aparente**, pasa baterías de pruebas estadísticas
- Reproducibilidad: fijar la semilla en experimentos y proyectos
> Narración: Una computadora es determinista: genera secuencias que parecen aleatorias. Un generador de números pseudoaleatorios parte de una semilla: la misma semilla produce la misma secuencia. El periodo es la longitud antes de repetirse, y debe ser enorme. La calidad se mide por la uniformidad, la independencia aparente y que pase baterías de pruebas estadísticas. Y para la reproducibilidad, se fija la semilla en los experimentos.

### Generadores: congruencial lineal y Mersenne Twister
| Generador | Fórmula / idea | Característica |
|---|---|---|
| Congruencial lineal (LCG) | X_{n+1} = (a·Xₙ + c) mod m  ·  U = Xₙ/m | Simple y rápido; periodo ≤ m; patrones visibles |
| Ejemplo LCG: a = 5, c = 3, m = 16, X₀ = 7 | X₁ = 38 mod 16 = 6 · X₂ = 33 mod 16 = 1 · X₃ = 8 · X₄ = 43 mod 16 = 11 | U₁ = 6/16 = 0.375 |
| Mersenne Twister (MT19937) | Estado de 624 palabras de 32 bits, recurrencia lineal y 'templado' | Periodo 2^19937 − 1; muy buena uniformidad; NO es criptográficamente seguro |

*Nota:* Para criptografía se usan generadores seguros (CSPRNG), no Mersenne Twister
> Narración: El generador congruencial lineal calcula X siguiente como a por X n más c, módulo m, y la uniforme es X n entre m. Es simple y rápido, pero con periodo de a lo más m y patrones visibles. Por ejemplo, con a igual a cinco, c igual a tres, m igual a dieciséis y X cero igual a siete: X uno es treinta y ocho módulo dieciséis, seis; X dos es treinta y tres módulo dieciséis, uno; X tres es ocho; y X cuatro es cuarenta y tres módulo dieciséis, once. La primera uniforme es seis entre dieciséis, cero punto trescientos setenta y cinco. El Mersenne Twister, M T diecinueve mil novecientos treinta y siete, tiene un estado de seiscientas veinticuatro palabras de treinta y dos bits, periodo dos a la diecinueve mil novecientos treinta y siete menos uno y muy buena uniformidad, pero no es criptográficamente seguro.

### De uniformes a otras distribuciones
- Transformada inversa: `X = F⁻¹(U),  U ~ U(0,1)` — Exponencial(λ): X = −ln(1 − U) / λ
- Ejemplo exponencial: `λ = 2, U = 0.375  →  X = −ln(0.625) / 2 = 0.470 / 2 ≈ 0.235` — Generar muchos X y su media ≈ 1/λ = 0.5 (ley de los grandes números)
- Box–Muller (normal): `Z = √(−2 ln U₁) · cos(2π U₂)   ~ N(0, 1)` — Ej.: U₁ = 0.5, U₂ = 0 → Z = √(−2 ln 0.5) = √1.386 ≈ 1.177
> Narración: A partir de uniformes se generan otras distribuciones. Con la transformada inversa, X es la inversa de la función acumulada evaluada en U. Para la exponencial, X es menos ln de uno menos U, entre lambda: con lambda dos y U de cero punto trescientos setenta y cinco, X es menos ln de cero punto seiscientos veinticinco entre dos, cerca de cero punto doscientos treinta y cinco. Si generamos muchos, su media se acerca a uno entre lambda, cero punto cinco, por la ley de los grandes números. Y con Box Muller, Z es la raíz de menos dos ln de U uno, por coseno de dos pi U dos, que es normal estándar.

### Quiz: El error estándar de la media de n datos con desviación σ es:
- a) σ · √n
- b) σ / √n
- c) σ / n
- d) σ²
**Correcta: b** — EE = σ/√n.

### Quiz: El periodo del generador Mersenne Twister MT19937 es:
- a) 2³²
- b) 10⁶
- c) 624
- d) 2^19937 − 1
**Correcta: d** — Un periodo enorme: 2^19937 − 1.

### Quiz: Un generador pseudoaleatorio inicializado con la misma semilla:
- a) Produce siempre la misma secuencia
- b) Produce una secuencia distinta cada vez
- c) Se vuelve criptográficamente seguro
- d) No tiene periodo
**Correcta: a** — Es determinista: misma semilla, misma secuencia.

### Caso práctico
**Enunciado:** Los tiempos de carga de una página tienen μ = 3 s y σ = 1.2 s (no normales). Se miden 64 cargas. (a) ¿Cuál es la distribución aproximada del promedio? (b) ¿P(X̄ > 3.3)? (c) Con un LCG a = 5, c = 3, m = 16 y X₀ = 7, da la 1.ª uniforme y su transformación exponencial con λ = 2.
**Solución:**
- **EE** = 1.2 / √64 = 1.2 / 8 = **0.15** → **X̄ ≈ N(3, 0.15²)** (TLC, n = 64 ≥ 30)
- z = (3.3 − 3) / 0.15 = **2** → **P ≈ 1 − 0.9772 = 0.0228**
- LCG: X₁ = (5·7 + 3) mod 16 = 38 mod 16 = **6** → **U₁ = 6/16 = 0.375**
- Exponencial: X = −ln(1 − 0.375)/2 = −ln(0.625)/2 ≈ **0.235**
- Sin importar la forma de los datos, **el promedio es ≈ normal**

### Resumen para el examen
- **TLC**: X̄ ≈ N(μ, σ²/n) · **EE = σ/√n**
- **LGN**: X̄ → μ · TLC: forma de la distribución
- **PRNG**: determinista, **semilla**, **periodo**
- **LCG**: X_{n+1} = (aXₙ + c) mod m · **MT19937**: periodo 2^19937 − 1
- **Transformada inversa**: X = F⁻¹(U); Box–Muller para normales
> Narración: Para llevar al examen: el teorema del límite central dice que el promedio es aproximadamente normal, con error estándar sigma entre raíz de n. La ley de los grandes números dice que el promedio converge a mu. Un generador pseudoaleatorio es determinista, con semilla y periodo. El congruencial lineal usa a por X n más c módulo m, y el Mersenne Twister tiene periodo dos a la diecinueve mil novecientos treinta y siete menos uno. Y con la transformada inversa y Box Muller se obtienen otras distribuciones a partir de uniformes.

## 04 - Regresión lineal simple y múltiple (supuestos)
*Spec:* `specs/Análisis de datos - 04 - Regresión lineal simple y múltiple (supuestos).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Regresión lineal simple y múltiple: supuestos
*Modelo, estimación, diagnóstico y validación de supuestos*
<sub>Análisis de datos · Tema 4</sub>
> Narración: En este video vemos el modelo de regresión lineal simple y múltiple, cómo se estiman los coeficientes, y los supuestos que hay que validar para que las conclusiones sean confiables.

### El modelo de regresión
- Regresión simple: `Y = β₀ + β₁·X + ε     ε ~ N(0, σ²)` — β₁ = Cov(X, Y) / Var(X) · β₀ = Ȳ − β₁·X̄
- Regresión múltiple: `Y = β₀ + β₁X₁ + … + β_pX_p + ε      β̂ = (XᵀX)⁻¹ Xᵀ y` — β_j: cambio esperado en Y por unidad de X_j, con las demás fijas
- Bondad de ajuste: `R² = 1 − SSE/SST   ·   R²_aj = 1 − (1 − R²)(n − 1)/(n − p − 1)` — R² nunca baja al agregar variables; R²_aj las penaliza
> Narración: El modelo de regresión simple es Y igual a beta cero más beta uno por X más un error normal con media cero y varianza sigma cuadrado. Beta uno es la covarianza entre X y Y sobre la varianza de X. En la regresión múltiple se estima beta con X transpuesta X inversa por X transpuesta y, y cada beta es el cambio esperado en Y por unidad de esa variable, con las demás fijas. R cuadrado mide la bondad de ajuste y nunca baja al agregar variables, por eso se usa el R cuadrado ajustado, que las penaliza.

### Supuestos del modelo
| Supuesto | Significa | Revisión |
|---|---|---|
| Linealidad | E[Y \| X] lineal | Residuos vs ajustados |
| Independencia | Errores no correlacionados | Durbin–Watson ≈ 2 |
| Normalidad | Errores normales | Gráfico Q–Q |
| Homocedasticidad | Varianza constante | Breusch–Pagan |
| Sin multicolinealidad | Predictores poco correlacionados | VIF > 5–10 |

*Nota:* Memoria: LINE = Linealidad, Independencia, Normalidad, Equal variance
> Narración: Los supuestos son cinco. Linealidad: la esperanza de Y es lineal en los parámetros, se revisa con residuos contra ajustados. Independencia: errores no correlacionados, con el estadístico de Durbin Watson cercano a dos. Normalidad de los errores, con el gráfico Q Q. Homocedasticidad: varianza de errores constante, con residuos contra ajustados o la prueba de Breusch Pagan. Y ausencia de multicolinealidad, con el factor de inflación de varianza, V I F, que alarma por encima de cinco o diez. Una regla de memoria es LINE.

### Ejemplos numéricos
| Concepto | Cálculo | Resultado |
|---|---|---|
| Predicción: ŷ = 10 + 2x₁ − 3x₂ | x₁ = 4, x₂ = 1 → 10 + 8 − 3 | ŷ = 15 |
| Residuo si y real = 17 | e = y − ŷ = 17 − 15 | e = 2 |
| R² ajustado: n = 20, p = 3, R² = 0.80 | 1 − 0.20·19/16 | ≈ 0.763 |
| VIF de X_j si R_j² = 0.90 | 1 / (1 − 0.90) | 10 (multicolinealidad) |

*Nota:* R_j² viene de regresar X_j contra los demás predictores
> Narración: Con el modelo y sombrero igual a diez más dos x uno menos tres x dos, y x uno igual a cuatro y x dos igual a uno, la predicción es diez más ocho menos tres: quince. Si el valor real es diecisiete, el residuo es dos. Con n igual a veinte, p igual a tres y R cuadrado de cero punto ochenta, el R cuadrado ajustado es uno menos cero punto veinte por diecinueve entre dieciséis, cerca de cero punto setecientos sesenta y tres. Y si la R cuadrado de regresar una variable contra las demás es cero punto noventa, su V I F es uno entre cero punto diez: diez, señal de multicolinealidad.

### Quiz: La homocedasticidad significa que:
- a) Los errores son normales
- b) Los predictores son independientes
- c) La varianza de los errores es constante
- d) La relación es lineal
**Correcta: c** — Homocedasticidad = varianza constante de los errores.

### Quiz: Un VIF muy alto en un predictor indica:
- a) Multicolinealidad
- b) Errores no normales
- c) Autocorrelación
- d) Falta de linealidad
**Correcta: a** — El predictor está muy explicado por los demás.

### Quiz: El R² ajustado, a diferencia de R²:
- a) Siempre vale 1
- b) Es mayor que R²
- c) No depende de n
- d) Penaliza el agregar variables poco útiles
**Correcta: d** — Incluye un castigo por el número de predictores.

### Caso práctico
**Enunciado:** Un modelo de precios tiene ŷ = 20 + 5x₁ − 2x₂ (x₁: área, x₂: antigüedad). Una casa tiene x₁ = 10 y x₂ = 3 y un precio real de 60. El gráfico de residuos contra ajustados muestra forma de embudo. Calcula la predicción y el residuo, e identifica el supuesto violado.
**Solución:**
- **ŷ** = 20 + 5·10 − 2·3 = 20 + 50 − 6 = **64**
- **Residuo** = 60 − 64 = **−4** (el modelo sobrestima)
- Forma de **embudo**: la dispersión crece con ŷ
- Supuesto violado: **homocedasticidad**
- Remedios: transformar Y (log), mínimos cuadrados ponderados, errores robustos

### Resumen para el examen
- **Y = β₀ + β₁X + ε** · múltiple: **β̂ = (XᵀX)⁻¹Xᵀy**
- **R²** nunca baja; **R²_aj** penaliza variables
- Supuestos **LINE** + **sin multicolinealidad**
- Diagnóstico: **residuos**, **Q–Q**, **Durbin–Watson**, **VIF**
- **Embudo** en residuos = heterocedasticidad
> Narración: Para llevar al examen: el modelo es Y igual a beta cero más beta uno X más error, y en el caso múltiple beta se estima con X transpuesta X inversa por X transpuesta y. R cuadrado nunca baja y el ajustado penaliza variables. Los supuestos son linealidad, independencia, normalidad y varianza constante, más ausencia de multicolinealidad. Se diagnostican con residuos, Q Q, Durbin Watson y V I F. Y un embudo en los residuos indica heterocedasticidad.

## 05 - Regularización L1 y L2
*Spec:* `specs/Análisis de datos - 05 - Regularización L1 y L2.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Regularización L1 y L2
*Ridge, Lasso y cómo elegir la penalización*
<sub>Análisis de datos · Tema 5</sub>
> Narración: En este video vemos la regularización L uno y L dos en regresión: por qué se necesita, qué hacen Ridge y Lasso con los coeficientes, la intuición geométrica, y cómo elegir la penalización con validación cruzada.

### Ridge (L2) y Lasso (L1)
- Ridge (L2): `min ‖y − Xβ‖² + λ · Σ βⱼ²      β̂ = (XᵀX + λI)⁻¹ Xᵀ y` — Encoge todos los coeficientes; casi nunca los lleva a 0
- Lasso (L1): `min ½‖y − Xβ‖² + λ · Σ |βⱼ|` — Lleva coeficientes exactamente a 0: selección de variables
- Elastic Net: `min ½‖y − Xβ‖² + λ [ α·Σ|βⱼ| + (1 − α)/2 · Σ βⱼ² ]` — Mezcla L1 y L2: útil con predictores correlacionados
> Narración: Ridge, o L dos, minimiza el error cuadrático más lambda por la suma de los coeficientes al cuadrado, con solución cerrada: X transpuesta X más lambda por la identidad, invertida. Encoge todos los coeficientes, pero casi nunca los lleva a cero. Lasso, o L uno, suma lambda por los valores absolutos, y lleva coeficientes exactamente a cero: hace selección de variables. Elastic Net mezcla ambos y es útil con predictores correlacionados.

### Geometría y enfoque bayesiano
**L2 (Ridge)**
- Región de restricción: **círculo** (β₁² + β₂² ≤ t)
- La solución toca el borde sin favorecer los ejes
- Equivale a un **prior gaussiano** sobre β
- Coeficientes pequeños pero **distintos de cero**
**L1 (Lasso)**
- Región de restricción: **rombo** (|β₁| + |β₂| ≤ t)
- Las **esquinas** están sobre los ejes → coeficientes en **0**
- Equivale a un **prior de Laplace** sobre β
- Modelo **disperso** e interpretable
> Narración: Con L dos, la región de restricción es un círculo: la solución toca el borde sin favorecer los ejes. Equivale a un prior gaussiano, y deja coeficientes pequeños pero distintos de cero. Con L uno, la región es un rombo, y sus esquinas están sobre los ejes, así que algunos coeficientes quedan en cero. Equivale a un prior de Laplace, y da modelos dispersos e interpretables.

### Ejemplo con una variable (datos centrados): Sxy = 12, Sxx = 8
| λ | Ridge: Sxy / (Sxx + λ) | Lasso: max(Sxy − λ, 0) / Sxx |
|---|---|---|
| 0 | 12 / 8 = 1.50 | 12 / 8 = 1.50 |
| 2 | 12 / 10 = 1.20 | 10 / 8 = 1.25 |
| 4 | 12 / 12 = 1.00 | 8 / 8 = 1.00 |
| 8 | 12 / 16 = 0.75 | 4 / 8 = 0.50 |
| 12 | 12 / 20 = 0.60 | 0 / 8 = 0.00 |

*Nota:* Ridge reduce de forma suave; Lasso resta una constante y llega a 0
> Narración: Con una variable centrada, S x y igual a doce y S x x igual a ocho, sin penalización el coeficiente es uno punto cinco. Con Ridge, el coeficiente es doce entre ocho más lambda: con lambda cuatro vale uno, con ocho, cero punto setenta y cinco, y con doce, cero punto sesenta. Con Lasso, es el máximo entre doce menos lambda y cero, entre ocho: con lambda cuatro vale uno, con ocho, cero punto cinco, y con doce, exactamente cero. Ridge reduce de forma suave, y Lasso resta una constante y llega a cero.

### Cómo elegir λ y aplicar la regularización
1. **Estandarizar los predictores (media 0, desviación 1)**
2. **No penalizar el intercepto β₀**
3. **Probar una rejilla de valores de λ (escala logarítmica)**
4. **Validación cruzada k-fold: elegir el λ de menor error**
5. **Regla de 1 error estándar: λ más simple dentro de 1 EE del mínimo**
> Narración: Para aplicar la regularización: primero se estandarizan los predictores, porque la penalización depende de la escala. No se penaliza el intercepto. Se prueba una rejilla de valores de lambda en escala logarítmica. Con validación cruzada de k bloques se elige el lambda de menor error. Y con la regla de un error estándar se escoge el lambda más simple dentro de un error estándar del mínimo.

### Quiz: ¿Por qué Lasso puede llevar coeficientes exactamente a cero?
- a) Porque usa un prior gaussiano
- b) Porque su región de restricción (rombo) tiene esquinas sobre los ejes
- c) Porque no tiene parámetro λ
- d) Porque ignora el error
**Correcta: b** — Las esquinas del rombo caen sobre los ejes: coeficientes en 0.

### Quiz: Antes de aplicar regularización conviene:
- a) Eliminar el intercepto
- b) Usar solo una variable
- c) Aumentar n
- d) Estandarizar los predictores
**Correcta: d** — La penalización depende de la escala de cada variable.

### Quiz: El valor de λ se elige normalmente mediante:
- a) Validación cruzada
- b) El valor de R²
- c) El orden de las columnas
- d) La mediana de Y
**Correcta: a** — Se escoge el λ con menor error de validación cruzada.

### Caso práctico
**Enunciado:** Un modelo tiene 200 predictores, n = 150 observaciones, muchos correlacionados, y se espera que solo ~10 sean relevantes. ¿Qué método usarías y por qué? Además, con Sxy = 12 y Sxx = 8, calcula el coeficiente Ridge con λ = 8 y el de Lasso con λ = 8.
**Solución:**
- **p = 200 > n = 150**: mínimos cuadrados no tiene solución única
- Pocas variables relevantes → **Lasso** (selecciona); correlacionadas → **Elastic Net**
- **Ridge** (λ = 8): 12 / (8 + 8) = **0.75**
- **Lasso** (λ = 8): (12 − 8) / 8 = **0.50**
- Elegir λ con **validación cruzada** y predictores **estandarizados**

### Resumen para el examen
- **Ridge (L2)**: λΣβ², encoge; prior gaussiano
- **Lasso (L1)**: λΣ|β|, ceros; prior de Laplace
- **Elastic Net**: mezcla de L1 y L2
- **Estandarizar**, no penalizar β₀, **λ por validación cruzada**
- **p > n** o multicolinealidad → regularizar
> Narración: Para llevar al examen: Ridge usa L dos, encoge coeficientes y equivale a un prior gaussiano. Lasso usa L uno, produce ceros y equivale a un prior de Laplace. Elastic Net mezcla ambos. Se estandarizan los predictores, no se penaliza el intercepto, y lambda se elige por validación cruzada. Y cuando hay más predictores que observaciones o multicolinealidad, conviene regularizar.

## 06 - Regresión logística y métricas de clasificación
*Spec:* `specs/Análisis de datos - 06 - Regresión logística y métricas de clasificación.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Regresión logística y métricas de clasificación
*Odds, curva ROC y cómo evaluar un clasificador*
<sub>Análisis de datos · Tema 6</sub>
> Narración: En este video vemos la regresión logística y cómo interpretar sus coeficientes con odds y razones de momios, y las métricas para evaluar un clasificador: matriz de confusión, precisión, recall, F uno, y la curva R O C con su área.

### Regresión logística y odds
- Modelo: `P(Y = 1 | x) = 1 / (1 + e^−(β₀ + β₁x₁ + … + β_px_p))` — Probabilidad entre 0 y 1; la clase se decide con un umbral (0.5 por defecto)
- Log-odds (logit) lineal: `ln[ p / (1 − p) ] = β₀ + β₁x₁ + … + β_px_p` — odds = p / (1 − p)
- Razón de odds: `OR_j = e^(β_j)` — Al subir X_j una unidad, los odds se multiplican por e^(β_j)
> Narración: La regresión logística da la probabilidad de la clase uno como uno entre uno más e a la menos la combinación lineal. La clase se decide con un umbral, normalmente cero punto cinco. El logaritmo de los odds, o logit, es lineal en los predictores, donde los odds son p entre uno menos p. La razón de odds de cada variable es e a la beta: al subir X j una unidad, los odds se multiplican por e a la beta j.

### Ejemplo: logit z = −2 + 0.7·x
| x | z | p = 1 / (1 + e^−z) | Odds = e^z |
|---|---|---|---|
| 1 | −1.3 | 0.214 | 0.27 |
| 3 | 0.1 | 0.525 | 1.11 |
| 5 | 1.5 | 0.818 | 4.48 |

*Nota:* OR = e^0.7 ≈ 2.01: cada unidad de x duplica aproximadamente los odds
> Narración: Con logit z igual a menos dos más cero punto siete por x: con x igual a uno, z es menos uno punto tres, la probabilidad es cero punto doscientos catorce y los odds, cero punto veintisiete. Con x igual a tres, z es cero punto uno, la probabilidad cero punto quinientos veinticinco y los odds uno punto once. Con x igual a cinco, z es uno punto cinco, probabilidad cero punto ochocientos dieciocho y odds cuatro punto cuarenta y ocho. La razón de odds es e a la cero punto siete, cerca de dos: cada unidad de x duplica aproximadamente los odds.

### Matriz de confusión y métricas (n = 200)
| Métrica | Fórmula | TP 60 · FP 20 · FN 15 · TN 105 |
|---|---|---|
| Exactitud | (TP + TN) / n | 165 / 200 = 0.825 |
| Precisión | TP / (TP + FP) | 60 / 80 = 0.75 |
| Recall (sensibilidad, TPR) | TP / (TP + FN) | 60 / 75 = 0.80 |
| Especificidad (TNR) | TN / (TN + FP) | 105 / 125 = 0.84 |
| F1 | 2·P·R / (P + R) | 2·0.75·0.80 / 1.55 ≈ 0.774 |

*Nota:* FPR = 1 − especificidad = 20 / 125 = 0.16
> Narración: Con sesenta verdaderos positivos, veinte falsos positivos, quince falsos negativos y ciento cinco verdaderos negativos, sobre doscientos casos: la exactitud es ciento sesenta y cinco entre doscientos, cero punto ochocientos veinticinco. La precisión es sesenta entre ochenta: cero punto setenta y cinco. El recall, o sensibilidad, es sesenta entre setenta y cinco: cero punto ochenta. La especificidad es ciento cinco entre ciento veinticinco: cero punto ochenta y cuatro. Y F uno es dos por cero punto setenta y cinco por cero punto ochenta, entre uno punto cincuenta y cinco: cerca de cero punto setecientos setenta y cuatro. La tasa de falsos positivos es veinte entre ciento veinticinco: cero punto dieciséis.

### Umbral y curva ROC
**Umbral de decisión**
- **Subirlo**: más **precisión**, menos **recall**
- **Bajarlo**: más **recall**, menos **precisión**
- Se elige según el **costo de los errores**
- Ej.: fraude/enfermedad → priorizar **recall**
**Curva ROC y AUC**
- Curva **TPR vs FPR** al variar el umbral
- **AUC = 0.5**: azar · **AUC = 1**: perfecto
- AUC = P(puntaje de un positivo > el de un negativo)
- Con clases **desbalanceadas**: usar también **precisión–recall**
> Narración: Subir el umbral da más precisión y menos recall, y bajarlo, lo contrario. Se elige según el costo de los errores: en fraude o enfermedad se prioriza el recall. La curva R O C grafica la tasa de verdaderos positivos contra la de falsos positivos al variar el umbral. Un A U C de cero punto cinco es azar y uno es perfecto. Equivale a la probabilidad de que un positivo tenga mayor puntaje que un negativo. Con clases desbalanceadas, conviene mirar también la curva de precisión contra recall.

### Quiz: En regresión logística, la razón de odds de una variable con coeficiente β es:
- a) β
- b) ln β
- c) e^β
- d) 1 / β
**Correcta: c** — OR = e^β.

### Quiz: Un clasificador con AUC = 0.5 se comporta como:
- a) Un clasificador aleatorio
- b) Un clasificador perfecto
- c) Uno con 50 % de precisión siempre
- d) Uno que siempre acierta la clase positiva
**Correcta: a** — AUC 0.5 = sin capacidad de discriminar.

### Quiz: Si se sube el umbral de decisión de 0.5 a 0.8:
- a) El recall sube y la precisión baja
- b) Ambas métricas suben siempre
- c) No cambia nada
- d) Suele subir la precisión y bajar el recall
**Correcta: d** — Se predicen menos positivos, pero más seguros.

### Caso práctico
**Enunciado:** Un modelo logístico tiene logit z = −2 + 0.7x. Un cliente con x = 4: calcula p y la clase con umbral 0.5. Además, con puntajes positivos (0.9, 0.6) y negativos (0.7, 0.2), calcula el AUC por pares.
**Solución:**
- z = −2 + 0.7·4 = **0.8** → **p = 1/(1 + e^−0.8) ≈ 0.690**
- Odds = e^0.8 ≈ **2.23** · clase con umbral 0.5: **1 (positivo)**
- Pares (positivo, negativo): 0.9>0.7 ✓, 0.9>0.2 ✓, 0.6>0.7 ✗, 0.6>0.2 ✓
- Aciertos = **3 de 4** → **AUC = 0.75**
- Con umbral 0.8 el cliente (p = 0.69) pasaría a **clase 0**

### Resumen para el examen
- **logit = ln(p/(1−p)) = β₀ + β₁x₁ + …** · **OR = e^β**
- **Precisión**, **recall**, **F1**, exactitud, especificidad
- **Umbral ↑**: precisión ↑, recall ↓
- **ROC**: TPR vs FPR · **AUC** 0.5 azar, 1 perfecto
- Clases desbalanceadas: **PR**, F1, no solo exactitud
> Narración: Para llevar al examen: el logit es lineal en los predictores y la razón de odds es e a la beta. Las métricas principales son precisión, recall, F uno, exactitud y especificidad. Subir el umbral sube la precisión y baja el recall. La curva R O C grafica la tasa de verdaderos positivos contra la de falsos positivos, y el A U C es cero punto cinco para el azar y uno para lo perfecto. Y con clases desbalanceadas hay que usar también precisión contra recall y F uno.

## 07 - Validación cruzada y k-means
*Spec:* `specs/Análisis de datos - 07 - Validación cruzada y k-means.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Validación cruzada y k-means
*Evaluar y afinar modelos, y agrupar datos sin etiquetas*
<sub>Análisis de datos · Tema 7</sub>
> Narración: En este video vemos la validación cruzada para estimar el desempeño de un modelo y ajustar hiperparámetros, y el algoritmo de agrupamiento k means con sus criterios para elegir el número de grupos.

### Validación cruzada k-fold
- Procedimiento: `Partir los datos en k bloques · entrenar con k − 1 · validar con 1 · repetir k veces` — Cada observación se usa para validar exactamente una vez
- Estimación del error: `CV_k = (1/k) · Σ Errorᵢ     EE ≈ s / √k` — s: desviación entre los errores de los bloques
- Costo: `Búsqueda en rejilla: (# combinaciones) × k entrenamientos` — Ej.: 4 valores de λ × 5 bloques = 20 ajustes
> Narración: En la validación cruzada de k bloques, se parten los datos en k partes, se entrena con k menos uno, se valida con uno y se repite k veces. Cada observación se usa para validar exactamente una vez. El error estimado es el promedio de los errores de los k bloques, con error estándar cercano a s entre raíz de k. El costo de una búsqueda en rejilla es el número de combinaciones por k: cuatro valores de lambda por cinco bloques son veinte ajustes.

### Variantes y buenas prácticas
| Variante / práctica | Idea | Cuándo |
|---|---|---|
| k-fold (k = 5 o 10) | k bloques; buen balance sesgo–varianza | Uso general |
| Estratificada | Mantiene la proporción de clases | Clasificación desbalanceada |
| Leave-one-out (LOOCV) | k = n: n modelos | Pocos datos; costoso |
| Series de tiempo | Entrenar con el pasado, validar con el futuro | Datos temporales |
| Evitar fuga de datos | Preprocesar dentro de cada bloque | Siempre |

*Nota:* Conjunto de prueba final: se toca una sola vez, al terminar la selección
> Narración: La validación k fold con k de cinco o diez da un buen balance entre sesgo y varianza. La estratificada mantiene la proporción de clases, útil con clasificación desbalanceada. Leave one out usa k igual a n, con n modelos: es costosa y se usa con pocos datos. Con series de tiempo se entrena con el pasado y se valida con el futuro. Y siempre hay que evitar la fuga de datos, preprocesando dentro de cada bloque. El conjunto de prueba final se toca una sola vez.

### Ejemplo: n = 100, k = 5 (bloques de 20, entrenamiento con 80)
| Bloque | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| MSE | 4.0 | 5.0 | 4.5 | 5.5 | 6.0 |
| Desviación vs media | −1.0 | 0 | −0.5 | +0.5 | +1.0 |

*Nota:* Media = 5.0 · s = √(2.5/4) ≈ 0.79 · EE ≈ 0.79/√5 ≈ 0.35 → MSE_CV ≈ 5.0 ± 0.35
> Narración: Con n igual a cien y k igual a cinco, cada bloque tiene veinte observaciones y se entrena con ochenta. Los errores cuadráticos medios de los cinco bloques son cuatro, cinco, cuatro punto cinco, cinco punto cinco y seis. La media es cinco, y las desviaciones son menos uno, cero, menos cero punto cinco, cero punto cinco y uno. La desviación estándar es la raíz de dos punto cinco entre cuatro, cerca de cero punto setenta y nueve, y el error estándar es cero punto setenta y nueve entre raíz de cinco, cerca de cero punto treinta y cinco. Entonces el error de validación cruzada es cerca de cinco, más o menos cero punto treinta y cinco.

### Algoritmo k-means (clustering)
1. **Elegir k e inicializar k centroides (k-means++)**
2. **Asignar cada punto al centroide más cercano**
3. **Recalcular cada centroide como la media de su grupo**
4. **Repetir hasta que las asignaciones no cambien**
5. **Minimiza la inercia J = ΣΣ ‖x − μ_k‖²**
> Narración: K means elige k, inicializa k centroides, preferiblemente con k means plus plus, asigna cada punto al centroide más cercano, recalcula cada centroide como la media de su grupo, y repite hasta que las asignaciones no cambien. Minimiza la inercia: la suma de las distancias al cuadrado de cada punto a su centroide.

### Ejemplo y criterios para elegir k
| Concepto | Cálculo | Resultado |
|---|---|---|
| Puntos 1, 2, 6, 7 · k = 2 · μ = (1, 7) | Asignación: {1, 2} y {6, 7} | μ = 1.5 y 6.5 |
| Inercia | 0.25 + 0.25 + 0.25 + 0.25 | J = 1.0 |
| Método del codo: J(k) = 100, 40, 20, 17, 15 | Caídas: 60, 20, 3, 2 | Codo en k = 3 |
| Silueta: a = 1, b = 3 | s = (b − a) / max(a, b) = 2/3 | s ≈ 0.67 (buen grupo) |

*Nota:* Silueta: cerca de 1 = bien agrupado · cerca de 0 = en la frontera · negativa = mal asignado
> Narración: Con los puntos uno, dos, seis y siete, k igual a dos y centroides iniciales uno y siete: la asignación forma los grupos uno y dos, y seis y siete, y los centroides pasan a uno punto cinco y seis punto cinco. La inercia es cuatro veces cero punto veinticinco: uno. Con el método del codo, si la inercia para k de uno a cinco es cien, cuarenta, veinte, diecisiete y quince, las caídas son sesenta, veinte, tres y dos, así que el codo está en k igual a tres. La silueta es b menos a entre el máximo de a y b: con a igual a uno y b igual a tres, dos tercios, cerca de cero punto sesenta y siete, un buen grupo.

### Quiz: En la validación cruzada k-fold, cada observación se usa para validar:
- a) Ninguna vez
- b) Exactamente una vez
- c) k veces
- d) Solo en el último bloque
**Correcta: b** — Cada bloque sirve de validación una sola vez.

### Quiz: Una fuga de datos (data leakage) ocurre, por ejemplo, cuando:
- a) Se separa antes de preprocesar
- b) Se entrena con más datos
- c) Se usa validación cruzada
- d) Se calcula la normalización con datos que luego se usan para validar
**Correcta: d** — El preprocesamiento debe ajustarse solo con los datos de entrenamiento de cada bloque.

### Quiz: El método del codo para elegir k busca:
- a) El k donde la reducción de la inercia se aplana
- b) El k con mayor inercia
- c) El k igual a n
- d) El k con silueta negativa
**Correcta: a** — El codo marca cuándo más grupos ya no mejoran mucho.

### Caso práctico
**Enunciado:** Un modelo se evalúa con 5-fold: MSE = 3, 4, 5, 4, 4. Calcula el MSE de validación cruzada y su error estándar aproximado. Luego agrupa los puntos 1, 2, 6, 7 con k = 2 y μ iniciales (2, 6): ¿cuáles son los grupos y la inercia?
**Solución:**
- **MSE_CV** = (3 + 4 + 5 + 4 + 4) / 5 = **4.0**
- Desviaciones: −1, 0, +1, 0, 0 → Σ² = 2 → s = √(2/4) ≈ **0.71**
- **EE** ≈ 0.71 / √5 ≈ **0.32** → **4.0 ± 0.32**
- k-means: 1, 2 → centroide 2 · 6, 7 → centroide 6 → grupos **{1, 2}** y **{6, 7}**
- Nuevos centroides **1.5** y **6.5** · **J = 4·0.25 = 1.0**

### Resumen para el examen
- **k-fold**: entrenar con k−1, validar con 1; **CV = media de los k errores**
- **Estratificada**, **LOOCV**, series de tiempo; evitar **fuga de datos**
- **Rejilla**: combinaciones × k ajustes; prueba final **una sola vez**
- **k-means**: asignar → media → repetir; minimiza **J = ΣΣ‖x−μ‖²**
- **k**: **codo** e **índice de silueta** s = (b−a)/max(a,b)
> Narración: Para llevar al examen: la validación cruzada de k bloques entrena con k menos uno, valida con uno, y el error es el promedio de los k errores. Hay variantes estratificada, leave one out y para series de tiempo, y hay que evitar la fuga de datos. La búsqueda en rejilla cuesta combinaciones por k ajustes, y la prueba final se usa una sola vez. K means asigna, recalcula medias y repite, minimizando la inercia. Y para elegir k se usan el codo y la silueta, b menos a entre el máximo de a y b.

## 08 - Factorización de matrices y PCA
*Spec:* `specs/Análisis de datos - 08 - Factorización de matrices y PCA.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Factorización de matrices y PCA
*LU, QR y análisis de componentes principales*
<sub>Análisis de datos · Tema 8</sub>
> Narración: En este video vemos la factorización de matrices, L U y Q R, y el análisis de componentes principales, o P C A: cómo se deriva a partir de la matriz de covarianza, cómo se interpreta y cuántos componentes conservar.

### Factorización de matrices
| Factorización | Forma | Uso principal |
|---|---|---|
| LU | A = L·U | Resolver Ax = b; determinante |
| QR | A = Q·R (Q ortogonal) | Mínimos cuadrados estables |
| Autodescomp. | A = V·Λ·V⁻¹ | PCA (covarianza) |
| SVD | A = U·Σ·Vᵀ | PCA, compresión, recomendación |

*Nota:* Descomponer una matriz en factores simples facilita calcular, resolver y reducir dimensión
> Narración: La factorización L U escribe A como una matriz triangular inferior por una triangular superior: sirve para resolver sistemas rápido y calcular determinantes. La Q R escribe A como una matriz ortogonal por una triangular superior: da mínimos cuadrados estables. La autodescomposición escribe A como V por lambda por V inversa, y en matrices simétricas V es ortogonal: base de P C A. Y la S V D escribe A como U por sigma por V transpuesta: sirve para P C A, compresión y sistemas de recomendación.

### Ejemplo LU: A = [[2, 1], [4, 3]], b = (3, 7)
| Paso | Cálculo | Resultado |
|---|---|---|
| Eliminación: factor 4/2 | L = [[1, 0], [2, 1]]  ·  U = [[2, 1], [0, 1]] | A = L·U ✓ |
| Sustitución hacia adelante: L·y = b | y₁ = 3 · y₂ = 7 − 2·3 | y = (3, 1) |
| Sustitución hacia atrás: U·x = y | x₂ = 1 · 2x₁ + 1 = 3 | x = (1, 1) |
| Determinante | det A = 2·1 | 2 |

*Nota:* Factorizar una vez y reutilizar L y U para muchos vectores b
> Narración: Para A igual a dos, uno, cuatro, tres, y b igual a tres, siete: la eliminación con factor cuatro entre dos da L igual a uno, cero, dos, uno, y U igual a dos, uno, cero, uno. La sustitución hacia adelante resuelve L por y igual a b: y uno es tres, y dos es siete menos dos por tres, uno. La sustitución hacia atrás resuelve U por x igual a y: x dos es uno, y dos x uno más uno es tres, así que x uno es uno. El determinante es dos por uno, dos. Se factoriza una vez y se reutilizan L y U para muchos vectores b.

### Ejemplo QR por Gram–Schmidt: columnas a₁ = (3, 4), a₂ = (1, 2)
| Paso | Cálculo | Resultado |
|---|---|---|
| q₁ = a₁ / ‖a₁‖ | ‖a₁‖ = 5 | q₁ = (0.6, 0.8), r₁₁ = 5 |
| r₁₂ = q₁ · a₂ | 0.6·1 + 0.8·2 | 2.2 |
| u₂ = a₂ − r₁₂·q₁ | (1, 2) − 2.2·(0.6, 0.8) = (−0.32, 0.24) | ‖u₂‖ = 0.4 = r₂₂ |
| q₂ = u₂ / ‖u₂‖ | (−0.32, 0.24) / 0.4 | q₂ = (−0.8, 0.6) |
| Resultado | R = [[5, 2.2], [0, 0.4]] | Q = [q₁ q₂], QᵀQ = I |

*Nota:* Q tiene columnas ortonormales; R es triangular superior
> Narración: En la Q R por Gram Schmidt, con columnas tres, cuatro y uno, dos: q uno es a uno entre su norma, cinco, así que q uno es cero punto seis, cero punto ocho. El producto de q uno con a dos es cero punto seis más uno punto seis, dos punto dos. Se resta esa componente de a dos: queda menos cero punto treinta y dos, cero punto veinticuatro, de norma cero punto cuatro. Normalizando, q dos es menos cero punto ocho, cero punto seis. Entonces R es cinco, dos punto dos, cero, cero punto cuatro, y Q tiene columnas ortonormales.

### PCA: análisis de componentes principales
1. **Centrar (y estandarizar) las variables**
2. **Calcular la matriz de covarianza C = XᵀX/(n − 1)**
3. **Hallar valores y vectores propios de C**
4. **Ordenar por valor propio: PC₁ = mayor varianza**
5. **Proyectar: Z = X·W (columnas de W = vectores propios elegidos)**
> Narración: El P C A tiene cinco pasos. Se centran, y casi siempre se estandarizan, las variables. Se calcula la matriz de covarianza, X transpuesta X entre n menos uno. Se hallan sus valores y vectores propios. Se ordenan por valor propio: el primer componente tiene la mayor varianza. Y se proyectan los datos con Z igual a X por W, donde las columnas de W son los vectores propios elegidos.

### Derivación e interpretación
- Idea: `max_w Var(Xw) = wᵀ C w   sujeto a   ‖w‖ = 1   →   C w = λ w` — La dirección de máxima varianza es el vector propio de mayor valor propio
- Varianza explicada: `VE_k = λ_k / Σ λ_j      acumulada: Σ_{i≤k} λ_i / Σ λ_j` — Conservar componentes hasta ≈ 80–95 % acumulado, o por el codo del scree plot
- Relación con SVD: `X = U Σ Vᵀ   →   λ_k = σ_k² / (n − 1);  V = vectores propios` — En la práctica PCA se calcula con SVD (más estable)
> Narración: La derivación busca la dirección w de norma uno que maximice la varianza de X por w, que es w transpuesta C w. La solución cumple C w igual a lambda w: el vector propio con mayor valor propio. La varianza explicada de cada componente es su valor propio entre la suma de todos, y se conservan componentes hasta cerca de ochenta a noventa y cinco por ciento acumulado, o por el codo del gráfico de sedimentación. Y en la práctica el P C A se calcula con la S V D, donde lambda es sigma cuadrado entre n menos uno y V contiene los vectores propios.

### Ejemplo PCA: C = [[3, 1], [1, 3]]
| Cálculo | Resultado |
|---|---|
| Valores propios: det(C − λI) = (3 − λ)² − 1 = 0 | λ₁ = 4, λ₂ = 2 |
| Vectores propios (normalizados) | v₁ = (1, 1)/√2 · v₂ = (1, −1)/√2 |
| Varianza explicada | PC₁: 4/6 = 66.7 % · PC₂: 33.3 % |
| Proyección de x = (2, 0) sobre PC₁: (2·1 + 0·1)/√2 | z₁ ≈ 1.414 |
| Reconstrucción solo con PC₁: z₁·v₁ | (1, 1) |

*Nota:* Reducir de 2 a 1 dimensión conserva 66.7 % de la varianza
> Narración: Con la matriz de covarianza tres, uno, uno, tres: el determinante de C menos lambda I es tres menos lambda, al cuadrado, menos uno, igual a cero, con valores propios cuatro y dos. Los vectores propios normalizados son uno, uno entre raíz de dos, y uno, menos uno entre raíz de dos. La varianza explicada del primer componente es cuatro entre seis, sesenta y seis punto siete por ciento, y la del segundo, treinta y tres punto tres. El punto centrado dos, cero se proyecta sobre el primer componente en dos por uno más cero, entre raíz de dos: uno punto cuatrocientos catorce. Reconstruyendo con solo ese componente se obtiene uno, uno. Reducir de dos a una dimensión conserva sesenta y seis punto siete por ciento de la varianza.

### Quiz: La primera componente principal (PC₁) corresponde a:
- a) El vector propio de menor valor propio
- b) La media de los datos
- c) El vector propio de mayor valor propio de la matriz de covarianza
- d) La primera variable original
**Correcta: c** — PC₁ es la dirección de máxima varianza.

### Quiz: La factorización LU se usa principalmente para:
- a) Resolver sistemas lineales de forma eficiente
- b) Calcular la media
- c) Agrupar datos
- d) Normalizar variables
**Correcta: a** — Se factoriza una vez y se resuelven muchos sistemas Ax = b.

### Quiz: En la factorización QR:
- a) Q es triangular y R es ortogonal
- b) Q es diagonal
- c) R es la inversa de Q
- d) Q tiene columnas ortonormales y R es triangular superior
**Correcta: d** — A = Q·R con QᵀQ = I y R triangular superior.

### Caso práctico
**Enunciado:** Una matriz de covarianza es C = [[3, 1], [1, 3]]. (a) Halla la varianza explicada acumulada de PC₁. (b) ¿Cuántos componentes conservar para ≥ 90 %? (c) Resuelve con LU el sistema 2x₁ + x₂ = 3, 4x₁ + 3x₂ = 7.
**Solución:**
- Valores propios **λ₁ = 4, λ₂ = 2** · suma = **6**
- **PC₁**: 4/6 = **66.7 %** (acumulada)
- ≥ 90 % → hacen falta **2 componentes** (PC₁ + PC₂ = 100 %)
- LU: L = [[1,0],[2,1]], U = [[2,1],[0,1]] → L·y = (3, 7) → **y = (3, 1)**
- U·x = y → x₂ = 1, 2x₁ + 1 = 3 → **x = (1, 1)**

### Resumen para el examen
- **LU**: A = LU · **QR**: A = QR (Q ortogonal)
- **PCA**: centrar → covarianza → **valores/vectores propios** → proyectar
- **PC₁** = vector propio de **mayor λ**; **VE = λₖ/Σλ**
- **SVD**: λ = σ²/(n − 1); así se calcula en la práctica
- Conservar componentes por **varianza acumulada** (≈ 90 %) o **codo**
> Narración: Para llevar al examen: A igual a L U y A igual a Q R son factorizaciones, con Q ortogonal. El P C A centra los datos, calcula la covarianza, halla valores y vectores propios y proyecta. El primer componente es el vector propio de mayor valor propio, y la varianza explicada es lambda k entre la suma. En la práctica se calcula con S V D, donde lambda es sigma cuadrado entre n menos uno. Y se conservan componentes por varianza acumulada, cerca de noventa por ciento, o por el codo.

