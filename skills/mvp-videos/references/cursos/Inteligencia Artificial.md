# Inteligencia Artificial

Videos: 8. Nombre en las specs: Inteligencia Artificial.

## 01 - Introducción a la IA y algoritmos de búsqueda
*Spec:* `specs/Inteligencia Artificial - 01 - Introducción a la IA y algoritmos de búsqueda.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Introducción a la IA y algoritmos de búsqueda
*Agentes racionales, BFS, DFS, costo uniforme y A**
<sub>Inteligencia Artificial · Tema 1</sub>
> Narración: En este video vemos qué es la inteligencia artificial según Russell y Norvig, el concepto de agente racional, y los algoritmos de búsqueda: no informados e informados, con A estrella.

### Cuatro enfoques de la IA (Russell & Norvig)
|  | Como humano | Racionalmente |
|---|---|---|
| Pensar | Modelado cognitivo | Leyes del pensamiento (lógica) |
| Actuar | Prueba de Turing | Agente racional |

*Nota:* El enfoque dominante hoy: el agente racional, que actúa para maximizar su resultado esperado
> Narración: Russell y Norvig describen cuatro enfoques de la inteligencia artificial: pensar como humano, con el modelado cognitivo; actuar como humano, con la prueba de Turing; pensar racionalmente, con las leyes del pensamiento y la lógica; y actuar racionalmente, con el agente racional. Este último es el enfoque dominante hoy: un agente que actúa para maximizar su resultado esperado.

### Agente y entorno
**Entorno → Sensores → Agente → Actuadores**
- **Entorno**: Mundo del agente
- **Sensores**: Percepciones
- **Agente**: Decide
- **Actuadores**: Acciones
*Agente: función de las percepciones a las acciones · Medida de rendimiento + PEAS*
> Narración: Un agente percibe el entorno con sensores, decide, y actúa sobre él con actuadores. Es una función de las percepciones a las acciones. Se describe con la medida de rendimiento, el entorno, los actuadores y los sensores, el esquema P E A S.

### Propiedades del entorno
| Propiedad | Fácil | Difícil |
|---|---|---|
| Observabilidad | Totalmente observable | Parcialmente observable |
| Determinismo | Determinista | Estocástico |
| Episodios | Episódico | Secuencial |
| Dinamismo | Estático | Dinámico |
| Estados | Discreto | Continuo |

*Nota:* Ej.: el ajedrez es observable, determinista, secuencial, estático y discreto
> Narración: El entorno se clasifica según su observabilidad, si es totalmente o parcialmente observable; su determinismo, determinista o estocástico; si es episódico o secuencial; estático o dinámico; y discreto o continuo. El ajedrez es totalmente observable, determinista, secuencial, estático y discreto.

### Búsqueda no informada
| Algoritmo | Completo | Óptimo | Tiempo | Espacio |
|---|---|---|---|---|
| BFS (anchura) | Sí | Si costos iguales | O(b^d) | O(b^d) |
| DFS (profundidad) | No (ciclos o infinito) | No | O(b^m) | O(b·m) |
| Costo uniforme | Sí | Sí | ≈ O(b^d) | ≈ O(b^d) |

*Nota:* b: factor de ramificación · d: profundidad de la meta · m: profundidad máxima
> Narración: En la búsqueda no informada, la anchura, o B F S, es completa y óptima si los costos son iguales, pero usa tiempo y memoria de b a la d. La profundidad, o D F S, no es completa ni óptima, pero usa poca memoria: b por m. Y el costo uniforme expande siempre el nodo de menor costo acumulado, y es completo y óptimo. Con b de diez y d de cinco, B F S ya explora cerca de cien mil nodos.

### Búsqueda informada: A*
- Función de evaluación: `f(n) = g(n) + h(n)` — g: costo desde el inicio hasta n · h: estimación de n a la meta
- Heurística admisible: `h(n) ≤ h*(n)  (nunca sobreestima)` — Con h admisible, A* es óptimo (en grafos: h consistente)
- Casos extremos: `h = 0 → costo uniforme  ·  g = 0 → voraz` — A* combina costo recorrido y costo estimado
> Narración: A estrella expande el nodo con menor f de n, que es g de n más h de n: el costo desde el inicio más la estimación hasta la meta. Si la heurística es admisible, es decir, nunca sobreestima el costo real, A estrella es óptimo. Con h igual a cero se reduce a costo uniforme, y con g igual a cero, a búsqueda voraz.

### Ejemplo: grafo S → A, B → G
| Arista | Costo | Heurística h | Nodo |
|---|---|---|---|
| S → A | 2 | h(A) = 4 | f(A) = 2 + 4 = 6 |
| S → B | 3 | h(B) = 2 | f(B) = 3 + 2 = 5 |
| A → G | 5 | — | Ruta S-A-G = 7 |
| B → G | 2 | — | Ruta S-B-G = 5 (óptima) |

*Nota:* A* expande B primero (f = 5) y llega a G con costo 5; BFS podría devolver S-A-G (7)
> Narración: En el grafo del ejemplo, de S a A cuesta dos y de S a B cuesta tres. De A a G, cinco, y de B a G, dos. Con las heurísticas h de A igual a cuatro y h de B igual a dos, f de A es seis y f de B es cinco. A estrella expande B primero y llega a G con costo cinco, la ruta óptima. B F S, que ignora los costos, podría devolver S A G, de costo siete.

### Quiz: Una heurística admisible es la que:
- a) Nunca subestima el costo
- b) Nunca sobreestima el costo real
- c) Siempre es cero
- d) Siempre es mayor que g
**Correcta: b** — Admisible: h(n) ≤ costo real hasta la meta.

### Quiz: La función de evaluación de A* es:
- a) f(n) = g(n) + h(n)
- b) f(n) = h(n)
- c) f(n) = g(n) − h(n)
- d) f(n) = g(n) · h(n)
**Correcta: a** — A* suma el costo recorrido y el estimado.

### Quiz: ¿Qué algoritmo usa menos memoria?
- a) BFS
- b) Costo uniforme
- c) A*
- d) DFS
**Correcta: d** — DFS usa O(b·m): solo guarda un camino.

### Caso práctico
**Enunciado:** Con el grafo del ejemplo (S→A = 2, S→B = 3, A→G = 5, B→G = 2; h(A) = 4, h(B) = 2), indica el orden de expansión de A* y la ruta final. Luego calcula cuántos nodos explora BFS en el peor caso con b = 10 y d = 5.
**Solución:**
- Expande **S** → f(A) = 2 + 4 = **6**, f(B) = 3 + 2 = **5**
- Expande **B** (menor f) → G con g = 3 + 2 = **5**, f = 5
- G (f = 5) sale antes que A (f = 6): **ruta S-B-G, costo 5**
- **Óptima** porque h es admisible (h(A) = 4 ≤ 5; h(B) = 2 ≤ 2)
- BFS: 1 + b + … + b^d ≈ **10⁵ ≈ 111 111 nodos** (b = 10, d = 5)

### Resumen para el examen
- **4 enfoques** de IA; hoy: **agente racional**
- Entorno: observable, determinista, episódico, estático, discreto
- **BFS** completo · **DFS** poca memoria · **UCS** óptimo
- **A***: f = g + h, óptimo con **h admisible**
- Complejidad típica: **O(b^d)**
> Narración: Para llevar al examen: hay cuatro enfoques de la inteligencia artificial, y hoy domina el agente racional. El entorno se describe con observabilidad, determinismo, episodios, dinamismo y estados. B F S es completo, D F S usa poca memoria y el costo uniforme es óptimo. A estrella usa f igual a g más h y es óptimo con heurística admisible. La complejidad típica es b a la d.

## 02 - Mínimos cuadrados y regresión lineal-polinomial
*Spec:* `specs/Inteligencia Artificial - 02 - Mínimos cuadrados y regresión lineal-polinomial.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Mínimos cuadrados y regresión lineal y polinomial
*Ajustar modelos a datos minimizando el error*
<sub>Inteligencia Artificial · Tema 2</sub>
> Narración: En este video vemos el criterio de mínimos cuadrados, la regresión lineal simple y múltiple, y la regresión polinomial, con sus riesgos de sobreajuste.

### Criterio de mínimos cuadrados
- Modelo lineal: `ŷ = w₀ + w₁·x   ·   ŷ = Xw (forma matricial)` — w₀: intercepto · w₁: pendiente
- Función de costo (suma de errores al cuadrado): `J(w) = Σ (yᵢ − ŷᵢ)² = ‖y − Xw‖²` — Se elige w que minimiza J: el error cuadrático
- Ecuaciones normales: `w = (XᵀX)⁻¹ · Xᵀ · y` — Solución cerrada si XᵀX es invertible
> Narración: El modelo lineal es y sombrero igual a w cero más w uno por x, o en forma matricial, X por w. El criterio de mínimos cuadrados elige los pesos que minimizan la suma de los errores al cuadrado, J de w. Derivando e igualando a cero se obtienen las ecuaciones normales: w es la inversa de X transpuesta por X, por X transpuesta por y, siempre que esa matriz sea invertible.

### Regresión lineal simple: fórmulas
- Pendiente: `w₁ = Σ (xᵢ − x̄)(yᵢ − ȳ) / Σ (xᵢ − x̄)²` — Covarianza entre x y y, sobre la varianza de x
- Intercepto: `w₀ = ȳ − w₁ · x̄` — La recta pasa por el punto (x̄, ȳ)
- Bondad de ajuste: `R² = 1 − SSE / SST` — SSE = Σ(y − ŷ)² · SST = Σ(y − ȳ)² · R² cercano a 1 = buen ajuste
> Narración: En la regresión lineal simple, la pendiente es la suma de los productos de las desviaciones de x y de y, entre la suma de las desviaciones de x al cuadrado. El intercepto es la media de y menos la pendiente por la media de x, así que la recta pasa por el punto de las medias. La bondad de ajuste se mide con R cuadrado, uno menos S S E entre S S T: cerca de uno es un buen ajuste.

### Ejemplo: x = 1, 2, 3, 4  ·  y = 2, 3, 5, 6
| Paso | Cálculo | Resultado |
|---|---|---|
| Medias | x̄ = 2.5 · ȳ = 4 | — |
| Σ(x−x̄)(y−ȳ) | 3 + 0.5 + 0.5 + 3 | 7 |
| Σ(x−x̄)² | 2.25 + 0.25 + 0.25 + 2.25 | 5 |
| Pendiente e intercepto | w₁ = 7/5 · w₀ = 4 − 1.4·2.5 | w₁ = 1.4 · w₀ = 0.5 |
| Predicción en x = 5 | 0.5 + 1.4·5 | ŷ = 7.5 |

*Nota:* Recta ajustada: ŷ = 0.5 + 1.4x
> Narración: Con x igual a uno, dos, tres y cuatro, y con y igual a dos, tres, cinco y seis, las medias son dos punto cinco y cuatro. La suma de productos de desviaciones es siete, y la suma de desviaciones de x al cuadrado es cinco. La pendiente es siete entre cinco, uno punto cuatro, y el intercepto es cuatro menos uno punto cuatro por dos punto cinco, cero punto cinco. La recta es y sombrero igual a cero punto cinco más uno punto cuatro x, y en x igual a cinco predice siete punto cinco.

### Regresión polinomial
**Idea**
- Modelo: **ŷ = w₀ + w₁x + w₂x² + … + w_d·x^d**
- Sigue siendo **lineal en los parámetros w**
- Se arma con la matriz de **características [1, x, x², …]**
- Se resuelve con las mismas **ecuaciones normales**
**Riesgo**
- Grado **bajo**: subajuste (alto sesgo)
- Grado **alto**: **sobreajuste** (alta varianza)
- Con d = n − 1 pasa por todos los puntos pero **generaliza mal**
- Elegir el grado con **validación** o **regularización**
> Narración: La regresión polinomial ajusta un polinomio de grado d, pero sigue siendo lineal en los parámetros, porque se arma una matriz con las características uno, x, x cuadrado, y así hasta x a la d, y se resuelve con las mismas ecuaciones normales. El riesgo es el sobreajuste: un grado bajo subajusta, con alto sesgo, y un grado alto sobreajusta, con alta varianza. Con grado n menos uno pasa por todos los puntos, pero generaliza mal. El grado se elige con validación o regularización.

### Quiz: El criterio de mínimos cuadrados minimiza:
- a) La suma de los errores
- b) El error máximo
- c) La suma de los errores al cuadrado
- d) El número de parámetros
**Correcta: c** — Minimiza J = Σ(y − ŷ)².

### Quiz: En regresión lineal simple, el intercepto es:
- a) w₀ = ȳ − w₁·x̄
- b) w₀ = w₁ / x̄
- c) w₀ = x̄ − ȳ
- d) w₀ = Σy
**Correcta: a** — La recta pasa por (x̄, ȳ): w₀ = ȳ − w₁·x̄.

### Quiz: La regresión polinomial es:
- a) No lineal en los parámetros
- b) Imposible con ecuaciones normales
- c) Siempre mejor con grado alto
- d) Lineal en los parámetros
**Correcta: d** — Es lineal en w: solo cambian las características.

### Caso práctico
**Enunciado:** Con los datos x = 1, 2, 3, 4 y y = 2, 3, 5, 6, ya sabemos que ŷ = 0.5 + 1.4x. Calcula los residuos, el SSE y el R².
**Solución:**
- Predicciones: **1.9, 3.3, 4.7, 6.1**
- Residuos (y − ŷ): **0.1, −0.3, 0.3, −0.1**
- **SSE** = 0.01 + 0.09 + 0.09 + 0.01 = **0.20**
- **SST** = (−2)² + (−1)² + 1² + 2² = **10**
- **R² = 1 − 0.20/10 = 0.98** → ajuste muy bueno

### Resumen para el examen
- **Mínimos cuadrados**: minimizar **Σ(y − ŷ)²**
- **w = (XᵀX)⁻¹Xᵀy** (ecuaciones normales)
- **w₁ = Sxy/Sxx** · **w₀ = ȳ − w₁x̄**
- **R² = 1 − SSE/SST**
- Polinomial: **lineal en w**, cuidado con el **sobreajuste**
> Narración: Para llevar al examen: mínimos cuadrados minimiza la suma de los errores al cuadrado. Las ecuaciones normales dan w igual a la inversa de X transpuesta X, por X transpuesta y. La pendiente es S x y entre S x x, y el intercepto es la media de y menos la pendiente por la media de x. R cuadrado es uno menos S S E entre S S T. Y la regresión polinomial es lineal en los parámetros, pero hay que cuidar el sobreajuste.

## 03 - Regularización (Tikhonov - Ridge, Lasso)
*Spec:* `specs/Inteligencia Artificial - 03 - Regularización (Tikhonov - Ridge, Lasso).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Regularización: Tikhonov (Ridge) y Lasso
*Controlar la complejidad del modelo y evitar el sobreajuste*
<sub>Inteligencia Artificial · Tema 3</sub>
> Narración: En este video vemos la regularización: por qué se necesita, la regularización de Tikhonov, o Ridge, y Lasso, con sus efectos sobre los pesos y el sobreajuste.

### ¿Por qué regularizar?
- Muchos parámetros → **sobreajuste** (alta varianza)
- **Multicolinealidad**: XᵀX casi singular, pesos enormes e inestables
- Mal condicionamiento: pequeños cambios en los datos → **grandes cambios en w**
- Idea: **penalizar** los pesos grandes junto con el error
- Se paga un poco de **sesgo** para ganar mucha **menos varianza**
> Narración: Con muchos parámetros hay sobreajuste y alta varianza. Con multicolinealidad, la matriz X transpuesta X queda casi singular y los pesos salen enormes e inestables. El problema está mal condicionado: pequeños cambios en los datos producen grandes cambios en w. La idea es penalizar los pesos grandes junto con el error, pagando un poco de sesgo para ganar mucha menos varianza.

### Ridge (regularización de Tikhonov, penalización L2)
- Función de costo: `J(w) = ‖y − Xw‖² + λ · ‖w‖²` — λ ≥ 0 controla la fuerza de la penalización
- Solución cerrada: `w = (XᵀX + λI)⁻¹ · Xᵀ · y` — XᵀX + λI siempre es invertible para λ > 0
- Efecto de λ: `λ = 0 → mínimos cuadrados  ·  λ → ∞ → w → 0` — Reduce los pesos hacia 0, pero casi nunca exactamente a 0
> Narración: Ridge, o regularización de Tikhonov, suma al error cuadrático un término lambda por la norma al cuadrado de los pesos, penalización L dos. La solución cerrada es w igual a la inversa de X transpuesta X más lambda por la identidad, por X transpuesta y. Esa matriz siempre es invertible si lambda es positiva. Con lambda cero se recuperan los mínimos cuadrados, y con lambda muy grande los pesos tienden a cero, aunque casi nunca llegan a cero exacto.

### Lasso (penalización L1)
- Función de costo: `J(w) = ½‖y − Xw‖² + λ · ‖w‖₁ = ½‖y − Xw‖² + λ·Σ|wⱼ|` — No hay solución cerrada general: se resuelve con optimización
- Efecto: `Lleva pesos exactamente a 0 → modelo disperso` — Hace selección automática de características
- Elastic Net: `J = ½‖y − Xw‖² + λ₁‖w‖₁ + λ₂‖w‖²` — Combina L1 (dispersión) y L2 (estabilidad)
> Narración: Lasso usa la penalización L uno: la suma de los valores absolutos de los pesos. No tiene solución cerrada general y se resuelve con optimización. Su efecto es llevar pesos exactamente a cero, así que produce modelos dispersos y hace selección automática de características. Elastic Net combina L uno y L dos para tener dispersión y estabilidad.

### Ridge frente a Lasso
| Característica | Ridge (L2) | Lasso (L1) |
|---|---|---|
| Penalización | λ · Σ wⱼ² | λ · Σ \|wⱼ\| |
| Pesos | Se reducen, casi nunca son 0 | Muchos quedan en 0 (dispersión) |
| Selección de variables | No | Sí |
| Solución cerrada | Sí | No |
| Mejor con | Muchas variables correlacionadas | Pocas variables realmente importantes |

*Nota:* No se penaliza el intercepto w₀; las variables deben estandarizarse
> Narración: Ridge penaliza la suma de los pesos al cuadrado, reduce los pesos pero casi nunca los hace cero, no selecciona variables, y tiene solución cerrada. Funciona mejor con muchas variables correlacionadas. Lasso penaliza los valores absolutos, deja muchos pesos en cero, selecciona variables y no tiene solución cerrada. Funciona mejor cuando pocas variables son realmente importantes. En ambos no se penaliza el intercepto y conviene estandarizar las variables.

### Ejemplo con una variable (datos centrados): Sxy = 7, Sxx = 5
| λ | Ridge: w = Sxy / (Sxx + λ) | Lasso: w = max(Sxy − λ, 0) / Sxx |
|---|---|---|
| 0 | 7 / 5 = 1.40 | 7 / 5 = 1.40 |
| 1 | 7 / 6 ≈ 1.17 | 6 / 5 = 1.20 |
| 2 | 7 / 7 = 1.00 | 5 / 5 = 1.00 |
| 5 | 7 / 10 = 0.70 | 2 / 5 = 0.40 |
| 8 | 7 / 13 ≈ 0.54 | 0 / 5 = 0.00 |

*Nota:* Ridge encoge sin llegar a 0; Lasso llega exactamente a 0 cuando λ ≥ |Sxy|
> Narración: Con una variable centrada, con S x y igual a siete y S x x igual a cinco, el peso de mínimos cuadrados es uno punto cuatro. Con Ridge, el peso es siete entre cinco más lambda: con lambda cinco es cero punto siete, y con lambda ocho, cero punto cincuenta y cuatro. Con Lasso, el peso es el máximo entre siete menos lambda y cero, entre cinco: con lambda cinco es cero punto cuatro, y con lambda ocho es exactamente cero. Ridge encoge sin llegar a cero, y Lasso llega a cero cuando lambda alcanza el valor absoluto de S x y.

### Quiz: La regularización Ridge penaliza:
- a) La suma de |wⱼ|
- b) La suma de wⱼ² (norma L2)
- c) El número de datos
- d) El error máximo
**Correcta: b** — Ridge usa la norma L2: λ·Σwⱼ².

### Quiz: ¿Qué regularización puede llevar pesos exactamente a cero?
- a) Ridge (L2)
- b) Mínimos cuadrados
- c) Ninguna
- d) Lasso (L1)
**Correcta: d** — La penalización L1 genera modelos dispersos.

### Quiz: Si λ → ∞ en Ridge, los pesos:
- a) Tienden a 0
- b) Tienden a infinito
- c) Quedan igual que en mínimos cuadrados
- d) Se vuelven negativos
**Correcta: a** — Una penalización enorme fuerza w → 0.

### Caso práctico
**Enunciado:** Un modelo con 50 variables, muchas correlacionadas, sobreajusta. Con datos centrados, Sxy = 7 y Sxx = 5 para una variable. Calcula su peso con Ridge (λ = 5) y con Lasso (λ = 5), y elige el método según el objetivo.
**Solución:**
- **Ridge**: w = 7 / (5 + 5) = **0.70**
- **Lasso**: w = max(7 − 5, 0) / 5 = **0.40**
- Ambos **encogen** el peso respecto de mínimos cuadrados (**1.40**)
- Variables **correlacionadas**, todas útiles → **Ridge** (o Elastic Net)
- Objetivo **interpretar / seleccionar** pocas variables → **Lasso**

### Resumen para el examen
- Regularizar = **error + λ·penalización**
- **Ridge (L2)**: w = (XᵀX + λI)⁻¹Xᵀy, encoge pesos
- **Lasso (L1)**: pesos **exactamente 0**, selecciona variables
- **λ = 0** → mínimos cuadrados; **λ → ∞** → w → 0
- **Sesgo ↑, varianza ↓**: combate el sobreajuste
> Narración: Para llevar al examen: regularizar es sumar al error una penalización con lambda. Ridge usa la norma L dos, tiene solución cerrada y encoge los pesos. Lasso usa la norma L uno, lleva pesos exactamente a cero y selecciona variables. Con lambda cero se recuperan los mínimos cuadrados, y con lambda muy grande los pesos tienden a cero. Se sube un poco el sesgo para bajar la varianza y combatir el sobreajuste.

## 04 - Regresión logística, verosimilitud y clasificación
*Spec:* `specs/Inteligencia Artificial - 04 - Regresión logística, verosimilitud y clasificación.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Regresión logística, verosimilitud y clasificación
*Probabilidades, entropía cruzada y métricas de clasificación*
<sub>Inteligencia Artificial · Tema 4</sub>
> Narración: En este video vemos la regresión logística: la función sigmoide, la verosimilitud y la entropía cruzada, el entrenamiento con descenso de gradiente, y las métricas para evaluar un clasificador.

### El modelo logístico
- Función sigmoide: `σ(z) = 1 / (1 + e^(−z))` — Salida en (0, 1) · σ(0) = 0.5
- Probabilidad de la clase 1: `P(y = 1 | x) = σ(wᵀx) = 1 / (1 + e^(−wᵀx))` — z = wᵀx = w₀ + w₁x₁ + … (combinación lineal)
- Frontera de decisión: `wᵀx = 0  ↔  P = 0.5` — Se predice clase 1 si P ≥ 0.5 (umbral ajustable)
> Narración: La regresión logística usa la función sigmoide, uno entre uno más e a la menos z, que da una salida entre cero y uno. La probabilidad de la clase uno es la sigmoide de w transpuesta por x, una combinación lineal. La frontera de decisión es donde w transpuesta x es cero, o sea probabilidad cero punto cinco. Se predice la clase uno si la probabilidad es al menos cero punto cinco, aunque el umbral se puede ajustar.

### Verosimilitud y entropía cruzada
- Verosimilitud: `L(w) = Π pᵢ^yᵢ · (1 − pᵢ)^(1−yᵢ)` — Probabilidad de observar los datos con los parámetros w
- Log-verosimilitud negativa = entropía cruzada: `J(w) = − Σ [ yᵢ·ln pᵢ + (1 − yᵢ)·ln(1 − pᵢ) ]` — Maximizar L ≡ minimizar J
- Gradiente: `∇J = Xᵀ (p − y)  ·  w ← w − α·Xᵀ(p − y)` — Sin solución cerrada: descenso de gradiente (α: tasa de aprendizaje)
> Narración: La verosimilitud es el producto, sobre todos los datos, de p i a la y i por uno menos p i a la uno menos y i: la probabilidad de observar los datos con los parámetros w. Maximizar la verosimilitud equivale a minimizar su logaritmo negativo, que es la entropía cruzada. El gradiente es X transpuesta por p menos y, y como no hay solución cerrada, se entrena con descenso de gradiente: w se actualiza restando alfa por ese gradiente.

### Ejemplo: w₀ = −4, w₁ = 1 (z = x − 4)
| x | z | P(y=1) = σ(z) | Clase (umbral 0.5) |
|---|---|---|---|
| 3 | −1 | 0.269 | 0 |
| 4 | 0 | 0.500 | frontera |
| 5 | 1 | 0.731 | 1 |
| 7 | 3 | 0.953 | 1 |

*Nota:* Odds = P/(1−P) = e^z · la frontera está en x = 4
> Narración: Con w cero igual a menos cuatro y w uno igual a uno, z es x menos cuatro. Con x igual a tres, z es menos uno y la probabilidad es cero punto doscientos sesenta y nueve: clase cero. Con x igual a cuatro, z es cero y la probabilidad es cero punto cinco: la frontera. Con x igual a cinco, cero punto setecientos treinta y uno: clase uno. Y con siete, cero punto novecientos cincuenta y tres. Los odds son e a la z.

### Pérdida de un solo dato (entropía cruzada)
| Caso | p predicha | Pérdida −ln(·) |
|---|---|---|
| y = 1, p = 0.731 | Acierta con confianza | −ln(0.731) = 0.31 |
| y = 0, p = 0.731 | Se equivoca con confianza | −ln(0.269) = 1.31 |
| y = 1, p = 0.05 | Muy equivocado | −ln(0.05) = 3.00 |

*Nota:* La entropía cruzada castiga fuerte las predicciones seguras pero equivocadas
> Narración: La entropía cruzada castiga las predicciones seguras pero equivocadas. Si y es uno y p es cero punto setecientos treinta y uno, la pérdida es cero punto treinta y uno. Si y es cero con esa misma probabilidad, la pérdida sube a uno punto treinta y uno. Y si y es uno pero p es cero punto cero cinco, la pérdida es tres.

### Métricas de clasificación (matriz de confusión)
| Métrica | Fórmula | Ejemplo: TP 40, FP 10, FN 20, TN 130 |
|---|---|---|
| Exactitud | (TP + TN) / total | 170 / 200 = 0.85 |
| Precisión | TP / (TP + FP) | 40 / 50 = 0.80 |
| Sensibilidad (recall) | TP / (TP + FN) | 40 / 60 ≈ 0.67 |
| F1 | 2·P·R / (P + R) | ≈ 0.73 |

*Nota:* Con clases desbalanceadas, la exactitud engaña: usar precisión, recall y F1
> Narración: Con la matriz de confusión se calculan las métricas. La exactitud es aciertos entre total. La precisión es verdaderos positivos entre todos los predichos positivos. La sensibilidad, o recall, es verdaderos positivos entre todos los positivos reales. Y F uno es su media armónica. Con cuarenta verdaderos positivos, diez falsos positivos, veinte falsos negativos y ciento treinta verdaderos negativos: exactitud cero punto ochenta y cinco, precisión cero punto ochenta, recall cero punto sesenta y siete, y F uno cerca de cero punto setenta y tres. Con clases desbalanceadas, la exactitud engaña.

### Quiz: La salida de la función sigmoide está en el intervalo:
- a) (−∞, ∞)
- b) [−1, 1]
- c) (0, 1)
- d) [0, 100]
**Correcta: c** — σ(z) ∈ (0, 1): se interpreta como probabilidad.

### Quiz: Maximizar la verosimilitud en regresión logística equivale a:
- a) Minimizar la entropía cruzada
- b) Maximizar el error
- c) Minimizar el número de datos
- d) Hacer λ = 0
**Correcta: a** — La entropía cruzada es la log-verosimilitud negativa.

### Quiz: La precisión de un clasificador se calcula como:
- a) (TP + TN) / total
- b) TP / (TP + FN)
- c) FP / (FP + TN)
- d) TP / (TP + FP)
**Correcta: d** — Precisión = verdaderos positivos entre los predichos positivos.

### Caso práctico
**Enunciado:** Un modelo con z = x − 4 evalúa x = 5. Si la etiqueta real es y = 0, calcula P(y = 1), la clase predicha y la pérdida. Luego, con TP = 40, FP = 10, FN = 20 y TN = 130, calcula la exactitud, la precisión y el recall.
**Solución:**
- z = 5 − 4 = 1 → **P(y=1) = σ(1) = 1/(1 + e⁻¹) ≈ 0.731**
- Clase predicha (umbral 0.5): **1** → pero y real = 0: **error**
- Pérdida: −ln(1 − 0.731) = −ln(0.269) ≈ **1.31**
- **Exactitud** = (40 + 130)/200 = **0.85** · **Precisión** = 40/50 = **0.80**
- **Recall** = 40/60 ≈ **0.67**

### Resumen para el examen
- **σ(z) = 1/(1+e^(−z))** → probabilidad en (0, 1)
- **Frontera**: wᵀx = 0 (P = 0.5)
- **Entropía cruzada** = −log-verosimilitud
- **Descenso de gradiente**: w ← w − α·Xᵀ(p − y)
- **Precisión, recall, F1** con clases desbalanceadas
> Narración: Para llevar al examen: la sigmoide convierte z en una probabilidad entre cero y uno. La frontera de decisión es w transpuesta x igual a cero. La entropía cruzada es la log verosimilitud negativa, y se minimiza con descenso de gradiente. Y con clases desbalanceadas, hay que usar precisión, recall y F uno en lugar de solo la exactitud.

## 05 - Máquinas de soporte vectorial (SVM)
*Spec:* `specs/Inteligencia Artificial - 05 - Máquinas de soporte vectorial (SVM).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Máquinas de soporte vectorial (SVM)
*Margen máximo, vectores de soporte y kernels*
<sub>Inteligencia Artificial · Tema 5</sub>
> Narración: En este video vemos las máquinas de soporte vectorial: el hiperplano de margen máximo, los vectores de soporte, el margen blando con el parámetro C, y el truco del kernel.

### SVM lineal de margen duro
- Hiperplano y clasificación: `f(x) = wᵀx + b  ·  ŷ = signo(f(x))` — Frontera: f(x) = 0 · clases y ∈ {+1, −1}
- Margen: `margen = 2 / ‖w‖` — Las rectas f = +1 y f = −1 pasan por los puntos más cercanos
- Problema de optimización: `min ½‖w‖²   sujeto a   yᵢ(wᵀxᵢ + b) ≥ 1` — Maximizar el margen ≡ minimizar ‖w‖
> Narración: La SVM lineal clasifica con el signo de f de x, igual a w transpuesta x más b. La frontera es donde f vale cero, y las clases son más uno y menos uno. El margen es dos entre la norma de w: las rectas f igual a más uno y menos uno pasan por los puntos más cercanos. El problema es minimizar un medio de la norma de w al cuadrado, sujeto a que cada punto cumpla y i por f de x i, mayor o igual a uno. Maximizar el margen equivale a minimizar la norma de w.

### Vectores de soporte
- Son los puntos **sobre el margen** (yᵢ·f(xᵢ) = 1)
- Son los **más cercanos** a la frontera
- **Solo ellos** determinan el hiperplano
- Quitar otros puntos **no cambia** la solución
- En la forma dual: solo tienen **αᵢ > 0**
> Narración: Los vectores de soporte son los puntos sobre el margen, los más cercanos a la frontera. Solo ellos determinan el hiperplano: si se quitan otros puntos, la solución no cambia. En la forma dual, solo tienen multiplicador alfa mayor que cero.

### Margen blando y pérdida de bisagra (hinge)
- Margen blando: `min ½‖w‖² + C · Σ ξᵢ   con   yᵢ f(xᵢ) ≥ 1 − ξᵢ,  ξᵢ ≥ 0` — ξᵢ: holgura (violación del margen) · C: penalización
- Pérdida de bisagra: `ξᵢ = max(0, 1 − yᵢ · f(xᵢ))` — 0 si el punto está bien clasificado fuera del margen · > 1 si está mal clasificado
- Efecto de C: `C grande → margen estrecho, pocos errores   ·   C pequeño → margen amplio, más tolerancia` — C grande: riesgo de sobreajuste · C pequeño: riesgo de subajuste
> Narración: Con datos que no son perfectamente separables se usa margen blando: se añade una holgura ξ i para cada punto, penalizada con el parámetro C. La holgura es la pérdida de bisagra: el máximo entre cero y uno menos y i por f de x i. Es cero si el punto está bien clasificado fuera del margen, y mayor que uno si está mal clasificado. Un C grande da un margen estrecho y pocos errores, con riesgo de sobreajuste; un C pequeño da un margen amplio y más tolerancia, con riesgo de subajuste.

### El truco del kernel (datos no lineales)
| Kernel | Fórmula K(x, z) | Característica |
|---|---|---|
| Lineal | xᵀz | Frontera lineal |
| Polinomial | (xᵀz + c)^d | Curvas de grado d |
| RBF (gaussiano) | exp(−γ‖x − z‖²) | Fronteras muy flexibles; γ controla el alcance |

*Nota:* Ejemplo RBF: x = (0,0), z = (1,0), γ = 1 → K = e⁻¹ ≈ 0.37 · f(x) = Σ αᵢ yᵢ K(xᵢ, x) + b
> Narración: El truco del kernel permite separar datos no lineales sin calcular explícitamente el espacio de características: se reemplaza el producto punto por una función kernel K de x y z. El kernel lineal da una frontera lineal. El polinomial usa x transpuesta z más c, a la d, y da curvas de grado d. Y el R B F, o gaussiano, usa e a la menos gamma por la distancia al cuadrado, y da fronteras muy flexibles, con gamma controlando el alcance. Con x igual a cero cero, z igual a uno cero y gamma uno, K es e a la menos uno, cerca de cero punto treinta y siete.

### Ejemplo: w = (1, 1), b = −3 → frontera x₁ + x₂ = 3
| Punto | f(x) = x₁ + x₂ − 3 | Resultado |
|---|---|---|
| (2, 2) | 1 | Clase +1, **sobre el margen** (vector de soporte) |
| (1, 1) | −1 | Clase −1, **sobre el margen** (vector de soporte) |
| (3, 2) | 2 | Clase +1, fuera del margen |
| Margen | 2 / ‖w‖ = 2 / √2 | ≈ 1.414 |

*Nota:* Distancia de un punto a la frontera = |f(x)| / ‖w‖
> Narración: Con w igual a uno, uno y b igual a menos tres, la frontera es x uno más x dos igual a tres. El punto dos, dos da f igual a uno: clase más uno y sobre el margen, un vector de soporte. El punto uno, uno da f igual a menos uno: clase menos uno, también sobre el margen. El punto tres, dos da f igual a dos: clase más uno, fuera del margen. El margen es dos entre raíz de dos, cerca de uno punto cuatrocientos catorce.

### Quiz: El margen de una SVM lineal es:
- a) ‖w‖ / 2
- b) 2 / ‖w‖
- c) ‖w‖²
- d) 1 / b
**Correcta: b** — margen = 2/‖w‖: maximizar el margen es minimizar ‖w‖.

### Quiz: Los vectores de soporte son:
- a) Los puntos más alejados
- b) Todos los puntos de entrenamiento
- c) Los puntos mal etiquetados
- d) Los puntos sobre el margen, los más cercanos a la frontera
**Correcta: d** — Solo ellos determinan el hiperplano.

### Quiz: El truco del kernel permite:
- a) Separar datos no lineales sin calcular explícitamente el espacio de características
- b) Eliminar el parámetro C
- c) Hacer la SVM más lenta
- d) Usar solo datos lineales
**Correcta: a** — Se reemplaza el producto punto por K(x, z).

### Caso práctico
**Enunciado:** Con w = (1, 1) y b = −3, clasifica (3, 2) y (2, 0.5), calcula la distancia de (3, 2) a la frontera y la holgura de (2, 0.5) si su etiqueta real es +1.
**Solución:**
- (3, 2): f = 3 + 2 − 3 = **2** → **clase +1**
- Distancia = |f| / ‖w‖ = 2 / √2 ≈ **1.414** (fuera del margen)
- (2, 0.5): f = 2 + 0.5 − 3 = **−0.5** → predice **−1**
- Con y = +1: ξ = max(0, 1 − (+1)(−0.5)) = **1.5**
- **ξ > 1** → está **mal clasificado**; un C grande lo penalizaría fuertemente

### Resumen para el examen
- **f(x) = wᵀx + b** · margen **2/‖w‖**
- Min **½‖w‖²** con **yᵢ f(xᵢ) ≥ 1**
- **Vectores de soporte** definen el hiperplano
- Margen blando: **ξ = max(0, 1 − y f(x))**, parámetro **C**
- **Kernel** lineal, polinomial, **RBF**
> Narración: Para llevar al examen: la SVM clasifica con el signo de w transpuesta x más b, con margen dos entre la norma de w. Se minimiza un medio de la norma al cuadrado con la restricción y i por f de x i, mayor o igual a uno. Los vectores de soporte definen el hiperplano. En margen blando, la holgura es la pérdida de bisagra y C controla la penalización. Y con el truco del kernel, lineal, polinomial o R B F, se separan datos no lineales.

## 06 - Redes bayesianas e inferencia probabilística
*Spec:* `specs/Inteligencia Artificial - 06 - Redes bayesianas e inferencia probabilística.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Redes bayesianas e inferencia probabilística
*Razonar bajo incertidumbre con grafos y probabilidades*
<sub>Inteligencia Artificial · Tema 6</sub>
> Narración: En este video vemos las redes bayesianas: el teorema de Bayes, la estructura de grafo y tablas de probabilidad condicional, la independencia condicional, y la inferencia por enumeración con un ejemplo numérico.

### Bases de probabilidad
- Teorema de Bayes: `P(A | B) = P(B | A) · P(A) / P(B)` — posterior = verosimilitud × a priori / evidencia
- Probabilidad total: `P(B) = Σ P(B | Aᵢ) · P(Aᵢ)` — Aᵢ: eventos mutuamente excluyentes y exhaustivos
- Regla de la cadena: `P(x₁, …, xₙ) = Π P(xᵢ | x₁, …, xᵢ₋₁)` — Siempre válida; las redes bayesianas la simplifican
> Narración: El teorema de Bayes dice que la probabilidad de A dado B es la probabilidad de B dado A, por la de A, entre la de B: el posterior es la verosimilitud por el a priori, entre la evidencia. La probabilidad total suma sobre eventos excluyentes y exhaustivos. Y la regla de la cadena factoriza una conjunta como el producto de probabilidades condicionales. Las redes bayesianas simplifican esa factorización.

### Red bayesiana
- **Grafo dirigido acíclico (DAG)**: nodos = variables, flechas = influencia directa
- Cada nodo tiene una **tabla de probabilidad condicional (CPT)** dado sus padres
- **Factorización**: P(x₁,…,xₙ) = Π P(xᵢ | padres(xᵢ))
- Cada variable es **independiente de sus no descendientes** dados sus padres
- Ahorra parámetros: **O(n·2^k)** en lugar de **2ⁿ**
> Narración: Una red bayesiana es un grafo dirigido acíclico, donde los nodos son variables y las flechas indican influencia directa. Cada nodo tiene una tabla de probabilidad condicional dados sus padres. La conjunta se factoriza como el producto de la probabilidad de cada variable dados sus padres. Cada variable es independiente de sus no descendientes dados sus padres, y eso ahorra parámetros: n por dos a la k, con k padres, en lugar de dos a la n.

### Tres estructuras básicas
| Estructura | Forma | Independencia |
|---|---|---|
| Cadena | X → Y → Z | X ⊥ Z \| Y (observar Y bloquea el camino) |
| Bifurcación (causa común) | X ← Y → Z | X ⊥ Z \| Y |
| Colisionador (efecto común) | X → Y ← Z | X ⊥ Z, pero observar Y las hace dependientes |

*Nota:* Colisionador: 'explaining away' (explicar el efecto con una causa descarta la otra)
> Narración: Hay tres estructuras básicas. En la cadena, X a Y a Z, observar Y bloquea el camino. En la bifurcación, con causa común, también. En el colisionador, X a Y y Z a Y, X y Z son independientes, pero si se observa Y, o un descendiente, se vuelven dependientes. Es el efecto de explicar: explicar el efecto con una causa descarta la otra.

### Ejemplo: robo (B) → alarma (A) ← sismo (E)
| Variable | Probabilidad |
|---|---|
| P(B) · P(E) | 0.01 · 0.02 |
| P(A \| B, E) · P(A \| B, ¬E) | 0.95 · 0.94 |
| P(A \| ¬B, E) · P(A \| ¬B, ¬E) | 0.29 · 0.001 |
| Conjunta | P(B,E,A) = P(B)·P(E)·P(A \| B,E) |

*Nota:* Pregunta: si suena la alarma, ¿cuál es P(B | A)?
> Narración: En el ejemplo, un robo B y un sismo E causan la alarma A. La probabilidad de robo es cero punto cero uno, y la de sismo, cero punto cero dos. La alarma suena con probabilidad cero punto noventa y cinco si hay robo y sismo, cero punto noventa y cuatro con robo sin sismo, cero punto veintinueve con sismo sin robo, y cero punto cero cero uno sin ninguno. La conjunta es el producto de P de B, P de E y P de A dados B y E. La pregunta es: si suena la alarma, ¿cuál es la probabilidad de robo?

### Inferencia por enumeración
| Término | Cálculo | Valor |
|---|---|---|
| P(A, B) | 0.01·[0.02·0.95 + 0.98·0.94] | 0.009402 |
| P(A, ¬B) | 0.99·[0.02·0.29 + 0.98·0.001] | 0.006712 |
| P(A) | 0.009402 + 0.006712 | 0.016114 |
| P(B \| A) | 0.009402 / 0.016114 | ≈ 0.583 |

*Nota:* Normalizar: P(B | A) = P(A, B) / [P(A, B) + P(A, ¬B)]
> Narración: Por enumeración, se suma sobre las variables ocultas. P de A y B es cero punto cero uno por la suma sobre sismo: cero punto cero dos por cero punto noventa y cinco más cero punto noventa y ocho por cero punto noventa y cuatro, que da cero punto cero cero nueve cuatro cero dos. P de A y no B es cero punto noventa y nueve por cero punto cero dos por cero punto veintinueve, más cero punto noventa y ocho por cero punto cero cero uno, cero punto cero cero seis siete uno dos. La suma es cero punto cero uno seis uno uno cuatro, y la probabilidad de robo dada la alarma es cero punto cero cero nueve cuatro cero dos entre eso, cerca de cero punto cinco ochenta y tres.

### Quiz: La factorización de una red bayesiana es:
- a) P(x₁,…,xₙ) = Σ P(xᵢ)
- b) P(x₁,…,xₙ) = P(x₁)
- c) P(x₁,…,xₙ) = Π P(xᵢ | padres(xᵢ))
- d) P(x₁,…,xₙ) = Π P(xᵢ)² 
**Correcta: c** — La conjunta es el producto de cada variable dados sus padres.

### Quiz: El grafo de una red bayesiana es:
- a) Dirigido y acíclico (DAG)
- b) No dirigido y cíclico
- c) Siempre un árbol
- d) Completo y bidireccional
**Correcta: a** — Nodos = variables; flechas = influencia directa, sin ciclos.

### Quiz: En un colisionador X → Y ← Z, si se observa Y, entonces X y Z:
- a) Quedan independientes
- b) Se vuelven dependientes
- c) Desaparecen
- d) Se vuelven iguales
**Correcta: b** — Observar el efecto común hace dependientes a las causas.

### Caso práctico
**Enunciado:** Con la red del ejemplo, ya sabemos que P(B | A) ≈ 0.583. Si además se sabe que hubo un sismo (E = verdadero), calcula P(B | A, E) y explica el resultado.
**Solución:**
- P(A, B, E) = 0.01 · 0.02 · 0.95 = **0.00019**
- P(A, ¬B, E) = 0.99 · 0.02 · 0.29 = **0.005742**
- **P(B | A, E)** = 0.00019 / (0.00019 + 0.005742) ≈ **0.032**
- La probabilidad de robo **baja de 0.58 a 0.03**
- **Explaining away**: el sismo explica la alarma, descarta el robo

### Resumen para el examen
- **Bayes**: posterior = verosimilitud × a priori / evidencia
- Red bayesiana = **DAG + CPT**
- **P(x₁,…,xₙ) = Π P(xᵢ | padres)**
- Cadena, bifurcación y **colisionador (explaining away)**
- Inferencia: **enumeración** y normalización
> Narración: Para llevar al examen: el teorema de Bayes da el posterior como verosimilitud por a priori entre evidencia. Una red bayesiana es un grafo dirigido acíclico con tablas de probabilidad condicional, y la conjunta es el producto de cada variable dados sus padres. Hay tres estructuras, cadena, bifurcación y colisionador, con el efecto de explicar. Y la inferencia se hace por enumeración y normalización.

## 07 - Redes neuronales, entropía cruzada y aprendizaje profundo
*Spec:* `specs/Inteligencia Artificial - 07 - Redes neuronales, entropía cruzada y aprendizaje profundo.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Redes neuronales, entropía cruzada y aprendizaje profundo
*Neuronas, activaciones, retropropagación y deep learning*
<sub>Inteligencia Artificial · Tema 7</sub>
> Narración: En este video vemos las redes neuronales: la neurona artificial, las funciones de activación, la entropía y la entropía cruzada como función de pérdida, la retropropagación, y una introducción al aprendizaje profundo.

### La neurona artificial
- Combinación lineal: `z = Σ wⱼ·xⱼ + b = wᵀx + b` — w: pesos · b: sesgo (bias)
- Activación: `a = f(z)` — Sin activación no lineal, varias capas equivalen a una sola
- Red de varias capas (MLP): `a⁽ˡ⁾ = f( W⁽ˡ⁾ · a⁽ˡ⁻¹⁾ + b⁽ˡ⁾ )` — Capa de entrada → capas ocultas → capa de salida (propagación hacia adelante)
> Narración: La neurona artificial calcula una combinación lineal de las entradas con pesos más un sesgo, y aplica una función de activación. Sin activación no lineal, varias capas equivaldrían a una sola. En una red de varias capas, cada capa aplica su matriz de pesos y su sesgo a la salida de la capa anterior, y se aplica la activación: esa es la propagación hacia adelante.

### Funciones de activación
| Función | Fórmula | Rango / uso |
|---|---|---|
| Sigmoide | 1 / (1 + e^(−z)) | (0, 1) · salida binaria |
| Tanh | (e^z − e^(−z)) / (e^z + e^(−z)) | (−1, 1) · capas ocultas |
| ReLU | max(0, z) | [0, ∞) · la más usada en capas ocultas |
| Softmax | e^(zᵢ) / Σ e^(zⱼ) | Probabilidades que suman 1 · salida multiclase |

*Nota:* ReLU evita gran parte del desvanecimiento del gradiente de sigmoide y tanh
> Narración: La sigmoide da salida entre cero y uno y sirve para salida binaria. La tangente hiperbólica da valores entre menos uno y uno. ReLU es el máximo entre cero y z, y es la más usada en capas ocultas, porque evita gran parte del desvanecimiento del gradiente. Y softmax convierte los valores de salida en probabilidades que suman uno, para clasificación multiclase.

### Entropía y entropía cruzada
- Entropía de una distribución p: `H(p) = − Σ p(x) · log₂ p(x)` — Incertidumbre promedio · moneda justa: 1 bit
- Entropía cruzada entre p (real) y q (predicha): `H(p, q) = − Σ p(x) · log q(x)` — Con etiqueta one-hot: H = −log q(clase correcta)
- Binaria: `L = −[ y·ln(a) + (1 − y)·ln(1 − a) ]` — H(p, q) ≥ H(p) · la diferencia es la divergencia KL
> Narración: La entropía de una distribución mide la incertidumbre promedio: es menos la suma de p por logaritmo de p. Una moneda justa tiene un bit. La entropía cruzada entre la distribución real p y la predicha q es menos la suma de p por logaritmo de q. Con una etiqueta one hot, es menos el logaritmo de la probabilidad de la clase correcta. En el caso binario es menos y por ln de a, menos uno menos y por ln de uno menos a. La entropía cruzada es siempre mayor o igual a la entropía, y la diferencia es la divergencia K L.

### Entrenamiento: retropropagación
1. **Propagación hacia adelante: calcular la salida**
2. **Calcular la pérdida (entropía cruzada)**
3. **Retropropagar: gradientes con la regla de la cadena**
4. **Actualizar: w ← w − α · ∂L/∂w**
5. **Repetir por épocas (lotes / mini-lotes)**
> Narración: El entrenamiento tiene cinco pasos. Primero se calcula la salida con la propagación hacia adelante. Luego se calcula la pérdida, por ejemplo con entropía cruzada. Después, la retropropagación calcula los gradientes de la pérdida respecto a cada peso con la regla de la cadena. Los pesos se actualizan restando alfa por el gradiente. Y se repite por épocas, con lotes o mini lotes.

### Ejemplo numérico: x = (2, 1), w = (1, −2), b = 0.5
| Paso | Cálculo | Resultado |
|---|---|---|
| Combinación lineal | z = 1·2 + (−2)·1 + 0.5 | 0.5 |
| Activación | ReLU(0.5) · σ(0.5) | 0.5 · 0.622 |
| Salida sigmoide (y = 1) | a = σ(0.5) | 0.622 |
| Pérdida | −ln(0.622) | 0.474 |
| Gradiente (σ + entropía cruzada) | ∂L/∂w = (a − y)·x = −0.378·(2, 1) | (−0.756, −0.378) |
| Actualización (α = 0.1) | w − α·∇ | (1.076, −1.962) |

*Nota:* Con σ + entropía cruzada: ∂L/∂z = a − y
> Narración: Con x igual a dos, uno, w igual a uno, menos dos, y b igual a cero punto cinco, z es dos menos dos más cero punto cinco: cero punto cinco. ReLU da cero punto cinco y la sigmoide da cero punto seiscientos veintidós. Con la etiqueta uno, la pérdida es menos el logaritmo de cero punto seiscientos veintidós: cero punto cuatrocientos setenta y cuatro. Con sigmoide y entropía cruzada, el gradiente respecto a z es a menos y, menos cero punto trescientos setenta y ocho, así que el gradiente de w es menos cero punto setecientos cincuenta y seis, menos cero punto trescientos setenta y ocho. Con alfa de cero punto uno, los nuevos pesos son uno punto cero setenta y seis y menos uno punto novecientos sesenta y dos.

### Aprendizaje profundo (deep learning)
- **Muchas capas ocultas**: aprende representaciones jerárquicas
- **CNN**: imágenes (convoluciones) · **RNN/LSTM/Transformers**: secuencias
- Necesita **muchos datos** y cómputo (**GPU**)
- Riesgo de **sobreajuste**: **dropout**, regularización L2, parada temprana
- Frameworks: **TensorFlow**, **PyTorch** · optimizadores: SGD, Adam
> Narración: El aprendizaje profundo usa muchas capas ocultas para aprender representaciones jerárquicas. Las redes convolucionales, o C N N, sirven para imágenes, y las recurrentes, L S T M y transformers, para secuencias. Necesita muchos datos y cómputo, con G P U. Tiene riesgo de sobreajuste, que se combate con dropout, regularización L dos y parada temprana. Se implementa con TensorFlow o PyTorch y optimizadores como el descenso de gradiente estocástico y Adam.

### Quiz: ReLU(−3) es:
- a) −3
- b) 3
- c) 1
- d) 0
**Correcta: d** — ReLU(z) = max(0, z): para z negativo da 0.

### Quiz: Las salidas de softmax:
- a) Suman 1 y se interpretan como probabilidades
- b) Están entre −1 y 1
- c) No suman nada en particular
- d) Son siempre enteros
**Correcta: a** — Softmax normaliza las salidas a una distribución de probabilidad.

### Quiz: La retropropagación calcula los gradientes usando:
- a) La regla de L'Hôpital
- b) Solo el último peso
- c) La regla de la cadena
- d) El teorema de Bayes
**Correcta: c** — Aplica la regla de la cadena capa por capa, de salida a entrada.

### Caso práctico
**Enunciado:** Una red de 3 clases produce los valores de salida (logits) z = (2, 1, 0). Calcula las probabilidades con softmax y la entropía cruzada si la clase real es la primera. Además, calcula la entropía de una distribución (0.9, 0.1) en bits.
**Solución:**
- e² = 7.389 · e¹ = 2.718 · e⁰ = 1 → **suma = 11.107**
- **Softmax** = (7.389, 2.718, 1) / 11.107 = **(0.665, 0.245, 0.090)**
- Clase real 1 (one-hot): **H = −ln(0.665) ≈ 0.408**
- **H(0.9, 0.1)** = −0.9·log₂0.9 − 0.1·log₂0.1 = 0.137 + 0.332 ≈ **0.469 bits**
- Menos que 1 bit (moneda justa): **menos incertidumbre**

### Resumen para el examen
- **z = wᵀx + b**, **a = f(z)**: neurona
- Activaciones: **sigmoide, tanh, ReLU, softmax**
- **Entropía cruzada**: −Σ p·log q (−log de la clase correcta)
- **Retropropagación**: regla de la cadena + **w ← w − α·∇L**
- **Deep learning**: muchas capas, CNN/RNN, dropout
> Narración: Para llevar al examen: la neurona calcula z igual a w transpuesta x más b, y aplica una activación. Las activaciones principales son sigmoide, tangente hiperbólica, ReLU y softmax. La entropía cruzada es menos la suma de p por logaritmo de q. La retropropagación usa la regla de la cadena y actualiza los pesos con el gradiente. Y el aprendizaje profundo usa muchas capas, redes convolucionales y recurrentes, y técnicas como dropout contra el sobreajuste.

## 08 - Aprendizaje no supervisado: K-means y tipos de aprendizaje
*Spec:* `specs/Inteligencia Artificial - 08 - Aprendizaje no supervisado: K-means y tipos de aprendizaje.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Aprendizaje no supervisado: K-means y tipos de aprendizaje
*Agrupamiento, centroides y cómo elegir k*
<sub>Inteligencia Artificial · Tema 8</sub>
> Narración: En este video vemos los tipos de aprendizaje automático y el algoritmo de agrupamiento K means: sus pasos, su función objetivo y cómo elegir el número de grupos.

### Tipos de aprendizaje automático
| Tipo | Datos | Objetivo | Ejemplos |
|---|---|---|---|
| Supervisado | Con etiquetas (x, y) | Predecir y a partir de x | Regresión, clasificación, SVM |
| No supervisado | Sin etiquetas (solo x) | Descubrir estructura | K-means, reducción de dimensión |
| Semisupervisado | Pocas etiquetas + muchos datos sin etiqueta | Aprovechar ambos | Etiquetado parcial |
| Por refuerzo | Interacción: recompensas | Maximizar recompensa acumulada | Q-learning, robots, juegos |

*Nota:* Supervisado: aprende con un 'profesor' · No supervisado: no hay respuestas correctas
> Narración: El aprendizaje supervisado usa datos con etiquetas y busca predecir y a partir de x: regresión, clasificación, S V M. El no supervisado usa solo x y busca descubrir estructura: K means o reducción de dimensión. El semisupervisado combina pocas etiquetas con muchos datos sin etiqueta. Y el aprendizaje por refuerzo aprende de la interacción con un entorno, maximizando la recompensa acumulada, como Q learning.

### Algoritmo K-means
1. **Elegir k e inicializar k centroides**
2. **Asignar cada punto al centroide más cercano**
3. **Recalcular cada centroide como la media de sus puntos**
4. **Repetir 2 y 3 hasta que las asignaciones no cambien**
5. **Resultado: k grupos y sus centroides**
> Narración: K means tiene cinco pasos. Se elige k y se inicializan k centroides. Cada punto se asigna al centroide más cercano. Cada centroide se recalcula como la media de sus puntos. Se repiten la asignación y la actualización hasta que las asignaciones no cambien. El resultado son k grupos con sus centroides.

### K-means: función objetivo
- Distancia euclidiana: `d(x, μ) = ‖x − μ‖ = √( Σ (xⱼ − μⱼ)² )` — Asignación: cᵢ = argmin_k ‖xᵢ − μ_k‖
- Actualización del centroide: `μ_k = (1 / |C_k|) · Σ_{x ∈ C_k} x` — La media minimiza la suma de cuadrados dentro del grupo
- Función objetivo (inercia): `J = Σ_k Σ_{x ∈ C_k} ‖x − μ_k‖²` — Cada iteración no aumenta J: converge a un mínimo local
> Narración: La distancia es la euclidiana, y cada punto se asigna al centroide que minimiza esa distancia. El centroide se actualiza como la media de los puntos de su grupo, que minimiza la suma de cuadrados. La función objetivo, o inercia, es la suma de las distancias al cuadrado de cada punto a su centroide. Cada iteración no la aumenta, así que converge a un mínimo local.

### Ejemplo 1D: puntos 1, 2, 3, 10, 11, 12  ·  k = 2  ·  inicio μ₁ = 1, μ₂ = 10
| Paso | Resultado |
|---|---|
| Asignación | Grupo 1: {1, 2, 3} · Grupo 2: {10, 11, 12} |
| Actualización | μ₁ = (1+2+3)/3 = 2 · μ₂ = (10+11+12)/3 = 11 |
| Nueva asignación | Sin cambios → converge |
| J | (1² + 0² + 1²) + (1² + 0² + 1²) = 4 |

*Nota:* Si el inicio fuera distinto, podría quedar en un mínimo local peor
> Narración: Con los puntos uno, dos, tres, diez, once y doce, y k igual a dos, con centroides iniciales uno y diez, la asignación forma el grupo uno con uno, dos y tres, y el grupo dos con diez, once y doce. Los centroides pasan a dos y once. La nueva asignación no cambia, así que converge. La inercia es dos más dos, igual a cuatro. Con otro inicio podría quedar en un mínimo local peor.

### Elegir k y limitaciones
- **Método del codo**: graficar **J vs k** y buscar el punto donde la mejora se aplana
- **Silueta**: mide qué tan bien separado está cada punto de otros grupos
- **K-means++**: inicialización que **dispersa** los centroides y mejora el resultado
- Sensible a **escala** (normalizar variables) y a **valores atípicos**
- Supone **grupos esféricos** de tamaño similar; hay que **fijar k** de antemano
> Narración: Para elegir k se usa el método del codo, que grafica la inercia contra k y busca donde la mejora se aplana, o el coeficiente de silueta, que mide qué tan bien separado está cada punto de otros grupos. K means plus plus inicializa los centroides dispersos y mejora el resultado. El algoritmo es sensible a la escala, por lo que se normalizan las variables, y a valores atípicos. Supone grupos esféricos de tamaño similar, y hay que fijar k de antemano.

### Quiz: K-means es un algoritmo de aprendizaje:
- a) Supervisado
- b) No supervisado
- c) Por refuerzo
- d) Semisupervisado con etiquetas
**Correcta: b** — Agrupa datos sin etiquetas: aprendizaje no supervisado.

### Quiz: En K-means, el nuevo centroide de un grupo se calcula como:
- a) El punto más lejano
- b) El primer punto del grupo
- c) La mediana de k
- d) La media de los puntos del grupo
**Correcta: d** — μ_k = media de los puntos asignados al grupo k.

### Quiz: Un método común para elegir el número de grupos k es:
- a) El método del codo
- b) El teorema de Bayes
- c) La regla de la cadena
- d) El kernel RBF
**Correcta: a** — Se busca el codo en la curva de inercia contra k.

### Caso práctico
**Enunciado:** Puntos 2D: A(1, 1), B(2, 1), C(4, 3), D(5, 4). Con k = 2 y centroides iniciales μ₁ = (1, 1) y μ₂ = (5, 4), realiza una iteración de K-means: asigna, recalcula los centroides y calcula J.
**Solución:**
- A: d₁ = 0, d₂ = 5 → **grupo 1** · B: d₁ = 1, d₂ ≈ 4.24 → **grupo 1**
- C: d₁ ≈ 3.61, d₂ ≈ 1.41 → **grupo 2** · D: d₂ = 0 → **grupo 2**
- **μ₁** = ((1+2)/2, (1+1)/2) = **(1.5, 1)**
- **μ₂** = ((4+5)/2, (3+4)/2) = **(4.5, 3.5)**
- **J** = 0.25 + 0.25 + 0.5 + 0.5 = **1.5**

### Resumen para el examen
- **Supervisado**, **no supervisado**, **semisupervisado**, **por refuerzo**
- **K-means**: asignar al más cercano → **recalcular la media**
- **J = ΣΣ ‖x − μ_k‖²** (inercia), converge a mínimo local
- **Elegir k**: codo, silueta · **k-means++** para iniciar
- Sensible a **escala**, **atípicos**, grupos **esféricos**
> Narración: Para llevar al examen: hay aprendizaje supervisado, no supervisado, semisupervisado y por refuerzo. K means asigna cada punto al centroide más cercano y recalcula los centroides como la media. Minimiza la inercia, la suma de distancias al cuadrado, y converge a un mínimo local. Para elegir k se usan el codo y la silueta, y K means plus plus mejora la inicialización. Es sensible a la escala, a los atípicos y supone grupos esféricos.

