# Sistemas Inteligentes

Videos: 8. Nombre en las specs: Sistemas Inteligentes.

## 01 - Sistemas inteligentes: clasificación y representación del conocimiento
*Spec:* `specs/Sistemas Inteligentes - 01 - Sistemas inteligentes: clasificación y representación del conocimiento.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Sistemas inteligentes: clasificación y representación del conocimiento
*Tipos de sistemas, formas de representar el conocimiento y sistemas basados en reglas*
<sub>Sistemas Inteligentes · Tema 1</sub>
> Narración: En este video vemos qué caracteriza a un sistema inteligente, cómo se clasifican, las formas de representar el conocimiento, y cómo funciona un sistema basado en reglas con encadenamiento hacia adelante y hacia atrás.

### Características de un sistema inteligente
- **Aprende** de la experiencia o de los datos
- **Razona**: infiere conclusiones a partir del conocimiento
- **Se adapta** a entornos cambiantes
- Maneja **incertidumbre** e información incompleta
- Resuelve problemas donde los métodos tradicionales **no dan resultados en tiempos razonables**
> Narración: Un sistema inteligente aprende de la experiencia o de los datos, razona e infiere conclusiones a partir del conocimiento, y se adapta a entornos cambiantes. También maneja incertidumbre e información incompleta, y resuelve problemas donde los métodos tradicionales no dan resultados en tiempos razonables.

### Clasificación de sistemas inteligentes
| Tipo | Idea | Ejemplos |
|---|---|---|
| Simbólicos | Reglas y lógica explícitas | Sistemas expertos |
| Conexionistas | Aprenden de datos | Redes neuronales, SVM |
| Evolutivos | Selección, cruce, mutación | Algoritmos genéticos |
| Difusos | Grados de verdad 0–1 | Control difuso |
| Híbridos | Combinan enfoques | Neuro-difuso |

*Nota:* Distinción clave: simbólico (conocimiento explícito) vs conexionista (conocimiento en pesos aprendidos)
> Narración: Los sistemas basados en conocimiento, o simbólicos, usan reglas y lógica explícitas, como los sistemas expertos. Los conexionistas aprenden de datos con redes de unidades simples: redes neuronales, S V M y aprendizaje profundo. Los evolutivos optimizan con selección, cruce y mutación, como los algoritmos genéticos. Los difusos razonan con grados de verdad entre cero y uno. Y los híbridos combinan enfoques, como los neuro difusos. La distinción clave es simbólico, con conocimiento explícito, frente a conexionista, con conocimiento en pesos aprendidos.

### Representación del conocimiento
| Forma | Descripción | Ejemplo |
|---|---|---|
| Reglas de producción | IF condición THEN acción/conclusión | IF fiebre AND tos THEN gripe |
| Lógica | Proposicional y de primer orden | ∀x Humano(x) → Mortal(x) |
| Redes semánticas | Nodos (conceptos) y arcos (relaciones) | Canario —es-un→ Ave —tiene→ Alas |
| Marcos (frames) | Objetos con ranuras y herencia | Marco 'Ave': vuela = sí, patas = 2 |
| Ontologías | Conceptos y relaciones formales de un dominio | Taxonomías médicas |

*Nota:* Buena representación: expresiva, inferible, eficiente y mantenible
> Narración: Las reglas de producción tienen la forma si condición entonces conclusión. La lógica puede ser proposicional o de primer orden. Las redes semánticas usan nodos para conceptos y arcos para relaciones, por ejemplo canario es un ave, y el ave tiene alas. Los marcos, o frames, son objetos con ranuras y herencia. Y las ontologías definen formalmente conceptos y relaciones de un dominio. Una buena representación debe ser expresiva, inferible, eficiente y mantenible.

### Arquitectura de un sistema basado en reglas
**Base de reglas → Memoria de trabajo → Motor de inferencia → Explicación → Usuario**
- **Base de reglas**: Conocimiento IF-THEN
- **Memoria de trabajo**: Hechos actuales
- **Motor de inferencia**: Razona
- **Explicación**: ¿Por qué?
- **Usuario**: Interfaz
*El motor de inferencia combina las reglas con los hechos para derivar conclusiones nuevas*
> Narración: Un sistema basado en reglas tiene una base de conocimiento con reglas si entonces, una memoria de trabajo con los hechos actuales, un motor de inferencia que razona, un módulo de explicación que dice por qué se llegó a una conclusión, y una interfaz de usuario. El motor de inferencia combina las reglas con los hechos para derivar conclusiones nuevas.

### Encadenamiento hacia adelante y hacia atrás
**Hacia adelante**
- Guiado por los **datos** (data-driven)
- Parte de los **hechos** y aplica reglas
- Se detiene al no haber **reglas aplicables**
- Útil para **monitoreo y diagnóstico**
**Hacia atrás**
- Guiado por la **meta** (goal-driven)
- Parte de la **hipótesis** y busca sus premisas
- Pregunta solo lo **necesario**
- Útil para **verificar** una conclusión concreta
> Narración: En el encadenamiento hacia adelante, guiado por los datos, se parte de los hechos y se aplican las reglas cuyas condiciones se cumplen, hasta que no haya más reglas aplicables. Es útil para monitoreo y diagnóstico. En el encadenamiento hacia atrás, guiado por la meta, se parte de la hipótesis y se buscan las premisas que la sustentan, preguntando solo lo necesario. Es útil para verificar una conclusión concreta.

### Quiz: El encadenamiento hacia adelante es un razonamiento guiado por:
- a) La meta
- b) El usuario
- c) Los datos (hechos)
- d) El azar
**Correcta: c** — Parte de los hechos y deriva conclusiones nuevas.

### Quiz: Los dos componentes centrales de un sistema experto basado en reglas son:
- a) Base de conocimiento y motor de inferencia
- b) Base de datos y compilador
- c) Red neuronal y GPU
- d) Sensor y actuador
**Correcta: a** — Reglas (conocimiento) + mecanismo que las aplica (inferencia).

### Quiz: Una representación con nodos (conceptos) y arcos (relaciones) es una:
- a) Regla de producción
- b) Base de datos relacional
- c) Ontología binaria
- d) Red semántica
**Correcta: d** — Las redes semánticas representan conceptos y sus relaciones.

### Caso práctico
**Enunciado:** Reglas: R1: A ∧ B → C · R2: C → D · R3: D ∧ E → F. Hechos iniciales: A, B, E. (a) Aplica encadenamiento hacia adelante. (b) Verifica la meta F con encadenamiento hacia atrás.
**Solución:**
- **Adelante**: R1 se dispara (A, B) → **C**
- R2 se dispara (C) → **D** · R3 se dispara (D, E) → **F**
- Hechos finales: **A, B, E, C, D, F**
- **Atrás**: meta F ← R3 necesita **D** y **E**
- E es hecho ✓ · D ← R2 necesita **C** ← R1 necesita **A, B** (hechos ✓) → **F verificada**

### Resumen para el examen
- Sistema inteligente: **aprende, razona, se adapta**
- Tipos: **simbólicos, conexionistas, evolutivos, difusos, híbridos**
- Representación: **reglas, lógica, redes semánticas, marcos, ontologías**
- SBR = **base de conocimiento + motor de inferencia**
- **Adelante** (datos) vs **atrás** (meta)
> Narración: Para llevar al examen: un sistema inteligente aprende, razona y se adapta. Se clasifican en simbólicos, conexionistas, evolutivos, difusos e híbridos. El conocimiento se representa con reglas, lógica, redes semánticas, marcos y ontologías. Un sistema basado en reglas tiene base de conocimiento y motor de inferencia. Y el encadenamiento puede ser hacia adelante, guiado por los datos, o hacia atrás, guiado por la meta.

## 02 - Máquinas de soporte vectorial (SVM)
*Spec:* `specs/Sistemas Inteligentes - 02 - Máquinas de soporte vectorial (SVM).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Máquinas de soporte vectorial (SVM)
*Forma dual, kernels, margen blando y clasificación multiclase*
<sub>Sistemas Inteligentes · Tema 2</sub>
> Narración: En este video repasamos las máquinas de soporte vectorial desde la perspectiva de los sistemas inteligentes: el margen máximo, la forma dual con vectores de soporte, el margen blando, los kernels, y cómo extenderlas a varias clases.

### Margen máximo: forma primal y forma dual
- Primal (margen duro): `min ½‖w‖²   sujeto a   yᵢ(wᵀxᵢ + b) ≥ 1` — Margen = 2/‖w‖ · y ∈ {+1, −1}
- Dual: `max Σαᵢ − ½ ΣΣ αᵢαⱼ yᵢyⱼ (xᵢᵀxⱼ)   con αᵢ ≥ 0,  Σαᵢyᵢ = 0` — Los datos aparecen solo como productos punto: permite usar kernels
- Recuperar el modelo: `w = Σ αᵢ yᵢ xᵢ   ·   f(x) = Σ αᵢ yᵢ (xᵢᵀx) + b` — Vectores de soporte: los xᵢ con αᵢ > 0
> Narración: En la forma primal, se minimiza un medio de la norma de w al cuadrado con la restricción y i por w transpuesta x i más b, mayor o igual a uno. El margen es dos entre la norma de w. En la forma dual se maximiza la suma de los alfa menos un medio de la doble suma de alfa i alfa j y i y j por el producto punto de x i y x j, con alfa mayor o igual a cero y la suma de alfa por y igual a cero. Los datos aparecen solo como productos punto, lo que permite usar kernels. El modelo se recupera con w igual a la suma de alfa i y i x i, y los vectores de soporte son los puntos con alfa mayor que cero.

### Ejemplo 1D: x = 1 (y = −1)  ·  x = 3 (y = +1)
| Elemento | Cálculo | Resultado |
|---|---|---|
| Restricción dual | α₁·(−1) + α₂·(+1) = 0 | α₁ = α₂ = α |
| Pesos | w = α(+1)(3) + α(−1)(1) = 2α | w = 2α |
| Margen (ambos puntos activos) | y(wx + b) = 1 → w·3 + b = 1 y w·1 + b = −1 | w = 1, α = 0.5 |
| Sesgo | b = 1 − w·3 | b = −2 |
| Frontera y margen | f(x) = x − 2 = 0 · margen = 2/\|w\| | x = 2 · margen = 2 |

*Nota:* Ambos puntos son vectores de soporte (α > 0)
> Narración: Con un punto en x igual a uno de clase menos uno y otro en x igual a tres de clase más uno: la restricción dual obliga a que alfa uno sea igual a alfa dos, llamémoslo alfa. Entonces w es dos alfa. Como ambos puntos están sobre el margen, w por tres más b es uno y w por uno más b es menos uno: w vale uno, así que alfa es cero punto cinco. El sesgo es uno menos tres, menos dos. La frontera es x igual a dos, y el margen es dos. Ambos puntos son vectores de soporte.

### Margen blando y kernels
| Concepto | Fórmula / idea | Efecto |
|---|---|---|
| Margen blando | min ½‖w‖² + C·Σξᵢ  (ξᵢ = max(0, 1 − yᵢf(xᵢ))) | C grande: margen estrecho; C pequeño: margen amplio |
| Kernel polinomial | K(x,z) = (xᵀz + c)^d | Curvas de grado d |
| Kernel RBF | K(x,z) = exp(−γ‖x − z‖²) | γ grande: frontera muy local (sobreajuste) |
| Ejemplo | K(x,z) = (xᵀz + 1)², x = (1,2), z = (3,1) | xᵀz = 5 → K = 36 |

*Nota:* Se eligen C, γ y el kernel con validación cruzada (búsqueda en rejilla)
> Narración: El margen blando minimiza un medio de la norma al cuadrado más C por la suma de holguras, donde la holgura es la pérdida de bisagra. Un C grande da un margen estrecho, y uno pequeño, un margen amplio. El kernel polinomial es x transpuesta z más c, a la d, y da curvas de grado d. El R B F es e a la menos gamma por la distancia al cuadrado, y con gamma grande la frontera es muy local, con riesgo de sobreajuste. Por ejemplo, con el polinomial de grado dos, x igual a uno, dos y z igual a tres, uno, el producto punto es cinco y K es treinta y seis. Se eligen C, gamma y el kernel con validación cruzada.

### SVM multiclase (k clases)
| Estrategia | Clasificadores | Decisión | Con k = 4 / k = 5 |
|---|---|---|---|
| Uno contra todos (OvR) | k (clase i vs el resto) | La clase con mayor f(x) | 4 / 5 |
| Uno contra uno (OvO) | k(k − 1)/2 (una por cada par) | Votación mayoritaria | 6 / 10 |

*Nota:* OvR: más desbalanceado · OvO: más clasificadores, cada uno con menos datos
> Narración: Una SVM es binaria, así que para k clases hay dos estrategias. Uno contra todos entrena k clasificadores, cada clase contra el resto, y gana la clase con mayor valor de f de x. Uno contra uno entrena k por k menos uno entre dos clasificadores, uno por cada par de clases, y decide por votación mayoritaria. Con cuatro clases son cuatro u seis clasificadores, y con cinco clases, cinco o diez. Uno contra todos es más desbalanceado, y uno contra uno usa más clasificadores, pero cada uno con menos datos.

### Quiz: Con la estrategia uno-contra-uno y 5 clases se entrenan:
- a) 5 clasificadores
- b) 10 clasificadores
- c) 20 clasificadores
- d) 4 clasificadores
**Correcta: b** — k(k − 1)/2 = 5·4/2 = 10.

### Quiz: En la forma dual, los vectores de soporte son los puntos con:
- a) Todos los puntos
- b) α = 0
- c) Los mal clasificados
- d) αᵢ > 0
**Correcta: d** — Solo los αᵢ > 0 contribuyen a w = Σαᵢyᵢxᵢ.

### Quiz: Un C muy grande en el margen blando produce:
- a) Margen estrecho y riesgo de sobreajuste
- b) Margen muy amplio
- c) Ningún vector de soporte
- d) Frontera siempre lineal
**Correcta: a** — C grande penaliza mucho las violaciones: margen estrecho.

### Caso práctico
**Enunciado:** Un sistema clasifica 4 tipos de fallas con SVM. (a) ¿Cuántos clasificadores binarios necesita con OvR y con OvO? (b) Con el ejemplo 1D (x = 1 es −1 y x = 3 es +1), clasifica x = 2.6 y calcula el margen.
**Solución:**
- **OvR**: k = **4** clasificadores · **OvO**: 4·3/2 = **6**
- Modelo del ejemplo: **f(x) = x − 2**
- f(2.6) = **0.6** > 0 → **clase +1**
- |f| < 1 → está **dentro del margen** (entre x = 1 y x = 3)
- Margen = 2/‖w‖ = **2**; distancia a la frontera = 0.6

### Resumen para el examen
- **Primal**: min ½‖w‖² · **Dual**: solo productos punto → **kernels**
- **w = Σαᵢyᵢxᵢ**; soporte: **αᵢ > 0**
- **C** (margen blando) y **γ** (RBF) con **validación cruzada**
- **OvR**: k clasificadores · **OvO**: k(k−1)/2
- Margen = **2/‖w‖**
> Narración: Para llevar al examen: en la forma primal se minimiza un medio de la norma de w al cuadrado, y en la dual los datos aparecen solo como productos punto, lo que permite usar kernels. El vector w es la suma de alfa i y i x i, y los vectores de soporte tienen alfa mayor que cero. C y gamma se eligen con validación cruzada. Para varias clases, uno contra todos usa k clasificadores y uno contra uno usa k por k menos uno entre dos. Y el margen es dos entre la norma de w.

## 03 - Máquina de Boltzmann y modelos basados en energía
*Spec:* `specs/Sistemas Inteligentes - 03 - Máquina de Boltzmann y modelos basados en energía.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Máquina de Boltzmann y modelos basados en energía
*Energía, temperatura, RBM y divergencia contrastiva*
<sub>Sistemas Inteligentes · Tema 3</sub>
> Narración: En este video vemos la máquina de Boltzmann y los modelos basados en energía: la función de energía, la distribución de Boltzmann, la máquina restringida de Boltzmann, su entrenamiento con divergencia contrastiva, y su relación con las redes de Hopfield.

### Modelos basados en energía
- Energía de una configuración s (unidades binarias): `E(s) = − Σ_{i<j} wᵢⱼ sᵢ sⱼ − Σ bᵢ sᵢ` — Configuraciones de baja energía = más probables
- Distribución de Boltzmann: `P(s) = e^(−E(s)/T) / Z` — T: temperatura · Z = Σ e^(−E/T): función de partición (normaliza)
- Activación estocástica de la unidad i: `P(sᵢ = 1) = σ(ΔEᵢ / T) = 1 / (1 + e^(−ΔEᵢ/T))` — ΔEᵢ: diferencia de energía entre sᵢ = 0 y sᵢ = 1
> Narración: Un modelo basado en energía asigna una energía a cada configuración: menos la suma de los pesos por los productos de las unidades, menos los sesgos por las unidades. Las configuraciones de baja energía son más probables. La distribución de Boltzmann dice que la probabilidad es e a la menos la energía entre T, dividida entre Z, la función de partición que normaliza. Cada unidad se activa de forma estocástica con la sigmoide de la diferencia de energía entre T.

### Efecto de la temperatura (ΔE = 2)
| Temperatura T | P(unidad = 1) = σ(2 / T) | Comportamiento |
|---|---|---|
| T → ∞ | → 0.5 | Totalmente aleatorio |
| T = 2 | σ(1) = 0.731 | Muy exploratorio |
| T = 1 | σ(2) = 0.881 | Moderado |
| T → 0 | → 1 | Determinista (como Hopfield) |

*Nota:* Recocido simulado: empezar con T alta y enfriar para escapar de mínimos locales
> Narración: La temperatura controla la aleatoriedad. Con T muy grande, la probabilidad tiende a cero punto cinco: totalmente aleatorio. Con T igual a dos y diferencia de energía de dos, la probabilidad es la sigmoide de uno, cero punto setecientos treinta y uno. Con T igual a uno, cero punto ochocientos ochenta y uno. Y con T tendiendo a cero, la unidad se vuelve determinista, como en una red de Hopfield. El recocido simulado empieza con temperatura alta y enfría, para escapar de mínimos locales.

### Hopfield, Boltzmann y RBM
**Hopfield**
- Unidades binarias **deterministas**
- Minimiza la **energía** (memoria asociativa)
- Puede quedar atrapada en **mínimos locales**
- Sin unidades ocultas ni temperatura
**Boltzmann / RBM**
- Unidades **estocásticas** con temperatura
- Unidades **visibles y ocultas**
- **RBM**: bipartita, **sin conexiones dentro de una capa**
- Aprende una **distribución de probabilidad**
> Narración: La red de Hopfield usa unidades binarias deterministas, minimiza la energía como memoria asociativa, y puede quedar atrapada en mínimos locales. No tiene unidades ocultas ni temperatura. La máquina de Boltzmann usa unidades estocásticas con temperatura, con unidades visibles y ocultas. La máquina restringida, o R B M, es bipartita: no tiene conexiones dentro de una misma capa. Aprende una distribución de probabilidad.

### Máquina restringida de Boltzmann (RBM)
- Energía: `E(v, h) = − aᵀv − bᵀh − vᵀ W h` — v: visibles · h: ocultas · a, b: sesgos · W: pesos visible–oculta
- Probabilidad conjunta: `P(v, h) = e^(−E(v,h)) / Z` — P(v) = Σₕ P(v, h) (marginal)
- Condicionales factorizan (por no haber conexiones intra-capa): `P(hⱼ = 1 | v) = σ(bⱼ + Σᵢ vᵢ Wᵢⱼ)   ·   P(vᵢ = 1 | h) = σ(aᵢ + Σⱼ Wᵢⱼ hⱼ)` — Permite muestreo de Gibbs por bloques: eficiente
> Narración: En la R B M, la energía es menos a transpuesta v, menos b transpuesta h, menos v transpuesta por W por h. La probabilidad conjunta es e a la menos la energía, entre Z, y la marginal se obtiene sumando sobre las ocultas. Como no hay conexiones dentro de una capa, las condicionales factorizan: la probabilidad de que una oculta valga uno, dado v, es la sigmoide de b j más la suma de v i por W i j, y de forma análoga para las visibles. Eso permite un muestreo de Gibbs por bloques, muy eficiente.

### Entrenamiento: divergencia contrastiva (CD-1)
1. **Fase positiva: tomar v (dato) y muestrear h ~ P(h | v)**
2. **Fase negativa: reconstruir v′ ~ P(v | h) y luego h′ ~ P(h | v′)**
3. **Calcular ⟨v hᵀ⟩ en datos y ⟨v′ h′ᵀ⟩ en reconstrucción**
4. **Actualizar: ΔW = ε ( ⟨v hᵀ⟩_datos − ⟨v′ h′ᵀ⟩_recon )**
5. **Repetir por lotes; apilar RBM para redes profundas (DBN)**
> Narración: El entrenamiento con divergencia contrastiva tiene cinco pasos. En la fase positiva se toma un dato v y se muestrea h dado v. En la fase negativa se reconstruye v prima a partir de h, y luego h prima. Se calculan las correlaciones en los datos y en la reconstrucción, y se actualizan los pesos con epsilon por la diferencia entre ambas. Se repite por lotes, y se pueden apilar R B M para formar redes profundas de creencia.

### Ejemplo RBM: 2 visibles, 1 oculta · a = (0, 0) · b = −0.5 · W = (1, 1)
| Cálculo | Resultado |
|---|---|
| P(h = 1 \| v = (1,1)) = σ(−0.5 + 2) | σ(1.5) = 0.818 |
| P(h = 1 \| v = (1,0)) = σ(−0.5 + 1) | σ(0.5) = 0.622 |
| P(h = 1 \| v = (0,0)) = σ(−0.5) | σ(−0.5) = 0.378 |
| E(v=(1,1), h=1) = −b − 2 | 0.5 − 2 = −1.5 → e^(1.5) = 4.48 |
| Z = 4 + (0.607 + 2·1.649 + 4.482) | ≈ 12.39 → P(v=(1,1), h=1) ≈ 0.362 |

*Nota:* Más visibles activas empujan a h = 1 y reducen su energía
> Narración: En el ejemplo de la R B M, con dos visibles, una oculta, a igual a cero, b igual a menos cero punto cinco y W igual a uno, uno: con v igual a uno, uno, la probabilidad de h igual a uno es la sigmoide de uno punto cinco, cero punto ochocientos dieciocho. Con v igual a uno, cero, la sigmoide de cero punto cinco, cero punto seiscientos veintidós. Con v igual a cero, cero, la sigmoide de menos cero punto cinco, cero punto trescientos setenta y ocho. La energía de v igual a uno, uno con h igual a uno es menos uno punto cinco, y e a la uno punto cinco es cuatro punto cuarenta y ocho. Sumando todas las configuraciones, Z es unos doce punto treinta y nueve, y la probabilidad conjunta es cerca de cero punto trescientos sesenta y dos.

### Quiz: En una RBM, la restricción consiste en que:
- a) No hay unidades ocultas
- b) Todas las unidades se conectan entre sí
- c) No hay conexiones dentro de la misma capa
- d) Las unidades son continuas
**Correcta: c** — Solo hay conexiones visible–oculta: grafo bipartito.

### Quiz: En P(s) = e^(−E(s)/T) / Z, la constante Z es:
- a) La función de partición (normalización)
- b) La temperatura
- c) La energía mínima
- d) El número de unidades
**Correcta: a** — Z suma e^(−E/T) sobre todas las configuraciones.

### Quiz: Cuando T → 0, una unidad de Boltzmann se comporta de forma:
- a) Totalmente aleatoria
- b) Con probabilidad 0.5
- c) Independiente de la energía
- d) Determinista
**Correcta: d** — Con T → 0, σ(ΔE/T) tiende a 0 o 1.

### Caso práctico
**Enunciado:** Con la RBM del ejemplo (a = (0,0), b = −0.5, W = (1,1)) y v = (1, 0): calcula P(h = 1 | v). Luego, para una unidad con ΔE = 2 y T = 1, calcula P(unidad = 1) y di qué pasa si T baja a 0.1.
**Solución:**
- **P(h = 1 | v = (1,0))** = σ(b + v₁W₁ + v₂W₂) = σ(−0.5 + 1 + 0) = σ(0.5) ≈ **0.622**
- Unidad con **ΔE = 2, T = 1**: P = σ(2) = 1/(1 + e⁻²) ≈ **0.881**
- Con **T = 0.1**: P = σ(20) ≈ **1.000**
- Menor T → comportamiento **casi determinista**
- Mayor T → más **exploración** (útil para escapar de mínimos locales)

### Resumen para el examen
- **P(s) = e^(−E/T)/Z**: baja energía = más probable
- **Boltzmann**: unidades estocásticas · **Hopfield**: deterministas
- **RBM**: bipartita, condicionales **σ(·)** factorizan
- **CD-1**: ΔW = ε(⟨vhᵀ⟩_datos − ⟨v′h′ᵀ⟩_recon)
- **T alta** explora · **T → 0** determinista (recocido)
> Narración: Para llevar al examen: la probabilidad de una configuración es e a la menos E entre T, sobre Z, y las de baja energía son más probables. Boltzmann usa unidades estocásticas, y Hopfield, deterministas. La R B M es bipartita y sus condicionales son sigmoides que factorizan. La divergencia contrastiva actualiza los pesos con la diferencia entre las correlaciones en los datos y en la reconstrucción. Y una temperatura alta explora, mientras que con temperatura cero es determinista.

## 04 - Entropía, entropía cruzada y correlación cruzada
*Spec:* `specs/Sistemas Inteligentes - 04 - Entropía, entropía cruzada y correlación cruzada.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Entropía, entropía cruzada y correlación cruzada
*Medir información, comparar distribuciones y comparar señales*
<sub>Sistemas Inteligentes · Tema 4</sub>
> Narración: En este video vemos la entropía de Shannon, la entropía cruzada y la divergencia K L para comparar distribuciones, y la correlación cruzada para comparar señales, que es la base de las convoluciones en las redes neuronales convolucionales.

### Entropía de Shannon
- Definición (en bits): `H(X) = − Σ p(x) · log₂ p(x)` — Incertidumbre promedio · mide la información esperada por símbolo
- Propiedades: `0 ≤ H(X) ≤ log₂ n` — Mínimo (0) si un resultado es seguro · máximo si es uniforme
- Información de un evento: `I(x) = − log₂ p(x)` — Eventos raros aportan más información (sorpresa)
> Narración: La entropía de Shannon es menos la suma de p de x por logaritmo en base dos de p de x, y se mide en bits. Es la incertidumbre promedio o la información esperada por símbolo. Está entre cero y logaritmo de n: cero si un resultado es seguro, y máxima si la distribución es uniforme. La información de un evento es menos el logaritmo de su probabilidad: los eventos raros aportan más información.

### Ejemplos de entropía
| Distribución p | Cálculo | H (bits) |
|---|---|---|
| (1, 0, 0) | Resultado seguro | 0 |
| (0.5, 0.25, 0.25) | 0.5·1 + 0.25·2 + 0.25·2 | 1.5 |
| Uniforme de 4 símbolos | 4 · (¼ · 2) | 2 |
| Moneda justa (0.5, 0.5) | 2 · (½ · 1) | 1 |
| Moneda sesgada (0.9, 0.1) | 0.137 + 0.332 | ≈ 0.469 |

*Nota:* Más uniforme → más incertidumbre → mayor entropía
> Narración: Un resultado seguro tiene entropía cero. Con cero punto cinco, cero punto veinticinco y cero punto veinticinco, la entropía es cero punto cinco por uno, más dos veces cero punto veinticinco por dos: uno punto cinco bits. Una distribución uniforme de cuatro símbolos tiene dos bits. Una moneda justa, un bit. Y una moneda sesgada con cero punto nueve y cero punto uno, cerca de cero punto cuatrocientos sesenta y nueve bits. Mientras más uniforme, mayor entropía.

### Entropía cruzada y divergencia KL
- Entropía cruzada (p real, q modelo): `H(p, q) = − Σ p(x) · log₂ q(x)` — Bits promedio si se codifica con q datos que siguen p
- Divergencia de Kullback–Leibler: `D_KL(p ‖ q) = H(p, q) − H(p) = Σ p · log₂(p / q)` — ≥ 0 · = 0 solo si p = q · no es simétrica
- Pérdida en clasificación: `L = − Σ yₖ · log q_k   (etiqueta one-hot)` — Minimizar la entropía cruzada ≡ minimizar D_KL ≡ máxima verosimilitud
> Narración: La entropía cruzada entre la distribución real p y el modelo q es menos la suma de p por logaritmo de q: los bits promedio al codificar con q datos que siguen p. La divergencia de Kullback Leibler es la entropía cruzada menos la entropía de p. Siempre es mayor o igual a cero, es cero solo si p es igual a q, y no es simétrica. En clasificación, la pérdida es menos la suma de la etiqueta por el logaritmo de la predicción. Minimizarla equivale a minimizar la divergencia K L y a la máxima verosimilitud.

### Ejemplo: p = (0.5, 0.25, 0.25)  ·  q = (0.25, 0.25, 0.5)
| Magnitud | Cálculo | Valor (bits) |
|---|---|---|
| H(p) | 0.5·1 + 0.25·2 + 0.25·2 | 1.5 |
| H(p, q) | 0.5·2 + 0.25·2 + 0.25·1 | 1.75 |
| D_KL(p ‖ q) | H(p, q) − H(p) | 0.25 |
| D_KL(q ‖ p) | 0.25·(−1) + 0.25·0 + 0.5·(+1) | 0.25 (coincide aquí) |

*Nota:* En general D_KL(p‖q) ≠ D_KL(q‖p)
> Narración: Con p igual a cero punto cinco, cero punto veinticinco, cero punto veinticinco, y q igual a cero punto veinticinco, cero punto veinticinco, cero punto cinco: la entropía de p es uno punto cinco bits. La entropía cruzada es cero punto cinco por dos, más cero punto veinticinco por dos, más cero punto veinticinco por uno: uno punto setenta y cinco. La divergencia K L es la diferencia, cero punto veinticinco bits. En general la divergencia no es simétrica.

### Correlación cruzada de señales
- Correlación cruzada discreta: `r_xy[k] = Σₙ x[n] · y[n + k]` — Similitud entre x y y desplazada k muestras
- Retardo estimado: `k* = argmax_k r_xy[k]` — El pico indica cuánto está retrasada y respecto a x
- Convolución vs correlación: `(x ∗ y)[k] = Σ x[n]·y[k − n]   ·   correlación = convolución sin invertir y` — En las CNN, la 'convolución' es en realidad correlación cruzada
> Narración: La correlación cruzada discreta es la suma de x de n por y de n más k: mide la similitud entre x y y desplazada k muestras. El retardo estimado es el valor de k donde la correlación tiene su pico. La convolución es igual, pero invirtiendo una de las señales. En las redes convolucionales, lo que se llama convolución es en realidad correlación cruzada, con un núcleo que desliza sobre la entrada.

### Ejemplo: x = [1, 2, 3, 0]  ·  y = [0, 1, 2, 3] (y[n] = x[n−1])
| Retardo k | Cálculo r_xy[k] | Valor |
|---|---|---|
| 0 | 1·0 + 2·1 + 3·2 + 0·3 | 8 |
| 1 | 1·1 + 2·2 + 3·3 + 0·0 | 14 (pico) |
| 2 | 1·2 + 2·3 | 8 |

*Nota:* Pico en k = 1: la señal y está retrasada 1 muestra respecto a x
> Narración: Con x igual a uno, dos, tres, cero, y y igual a x retrasada una muestra, cero, uno, dos, tres: con retardo cero, la correlación es dos más seis, ocho. Con retardo uno, uno más cuatro más nueve, catorce: el pico. Con retardo dos, dos más seis, ocho. El pico en k igual a uno indica que y está retrasada una muestra respecto a x.

### Quiz: La entropía de una moneda justa es:
- a) 0 bits
- b) 1 bit
- c) 2 bits
- d) 0.5 bits
**Correcta: b** — H = −2·(½·log₂½) = 1 bit.

### Quiz: La divergencia KL D_KL(p‖q) cumple:
- a) Siempre es negativa
- b) Es simétrica
- c) Vale H(p) + H(q)
- d) ≥ 0 y es 0 solo si p = q
**Correcta: d** — D_KL(p‖q) = H(p,q) − H(p) ≥ 0, con igualdad si p = q.

### Quiz: En las redes convolucionales (CNN), la operación llamada 'convolución' es realmente:
- a) Correlación cruzada
- b) Transformada de Fourier
- c) Una derivada
- d) Una normalización
**Correcta: a** — El núcleo se desliza sin invertirse: correlación cruzada.

### Caso práctico
**Enunciado:** p = (0.5, 0.5) es la distribución real de una moneda y un modelo predice q = (0.9, 0.1). Calcula H(p), la entropía cruzada H(p, q) y D_KL(p‖q). Luego, con x = [1, 2, 3, 0] e y = [0, 1, 2, 3], determina el retardo.
**Solución:**
- **H(p)** = 1 bit
- **H(p, q)** = −[0.5·log₂0.9 + 0.5·log₂0.1] = 0.5·0.152 + 0.5·3.322 ≈ **1.737 bits**
- **D_KL(p‖q)** = 1.737 − 1 ≈ **0.737 bits** (el modelo está mal calibrado)
- Correlación: r[0] = 8, **r[1] = 14**, r[2] = 8
- **Retardo = 1 muestra** (pico de la correlación)

### Resumen para el examen
- **H(X) = −Σ p·log₂ p**: máxima si es uniforme
- **H(p, q) = −Σ p·log q** · **D_KL = H(p, q) − H(p) ≥ 0**
- Entropía cruzada = **pérdida** de clasificación
- **r_xy[k] = Σ x[n]·y[n+k]**: pico = retardo
- CNN: **'convolución' = correlación cruzada**
> Narración: Para llevar al examen: la entropía de Shannon es menos la suma de p por logaritmo de p, y es máxima si la distribución es uniforme. La entropía cruzada es menos la suma de p por logaritmo de q, y la divergencia K L es esa entropía cruzada menos la entropía de p, siempre mayor o igual a cero. La entropía cruzada se usa como pérdida en clasificación. La correlación cruzada mide similitud entre señales, y su pico indica el retardo. Y en las C N N, la convolución es en realidad correlación cruzada.

## 05 - Redes recurrentes: predicción y generación de texto
*Spec:* `specs/Sistemas Inteligentes - 05 - Redes recurrentes: predicción y generación de texto.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Redes recurrentes: predicción y generación de texto
*RNN, LSTM, series de tiempo y muestreo con temperatura*
<sub>Sistemas Inteligentes · Tema 5</sub>
> Narración: En este video vemos las redes neuronales recurrentes: cómo procesan secuencias con un estado oculto, el problema del gradiente que se desvanece y las compuertas de las L S T M, y sus aplicaciones en predicción de series de tiempo y generación de texto.

### La red recurrente (RNN)
- Estado oculto: `hₜ = tanh( Wₓ·xₜ + W_h·hₜ₋₁ + b )` — Los mismos pesos en todos los pasos de tiempo (se comparten)
- Salida: `yₜ = W_y·hₜ + c` — Predicción en cada paso o solo en el último
- Entrenamiento: `BPTT: retropropagación a través del tiempo` — Se 'desenrolla' la red en T pasos y se aplica la regla de la cadena
> Narración: En una red recurrente, el estado oculto h t es la tangente hiperbólica de W x por x t, más W h por el estado anterior, más un sesgo. Los mismos pesos se comparten en todos los pasos de tiempo. La salida es W y por h t más c, en cada paso o solo en el último. Se entrena con retropropagación a través del tiempo: se desenrolla la red en T pasos y se aplica la regla de la cadena.

### Ejemplo: h₀ = 0  ·  hₜ = tanh(0.5·xₜ + 0.8·hₜ₋₁)  ·  x = (1, −1)
| Paso t | Cálculo | hₜ |
|---|---|---|
| 1 | tanh(0.5·1 + 0.8·0) = tanh(0.5) | 0.462 |
| 2 | tanh(0.5·(−1) + 0.8·0.462) = tanh(−0.130) | −0.129 |

*Nota:* El estado h resume la historia de la secuencia
> Narración: Con h cero igual a cero y la regla h t igual a la tangente hiperbólica de cero punto cinco por x t más cero punto ocho por h anterior, y la secuencia uno, menos uno: en el paso uno, h uno es la tangente hiperbólica de cero punto cinco, cero punto cuatrocientos sesenta y dos. En el paso dos, es la tangente hiperbólica de menos cero punto cinco más cero punto ocho por cero punto cuatrocientos sesenta y dos, o sea de menos cero punto trece: menos cero punto ciento veintinueve. El estado h resume la historia de la secuencia.

### Gradiente que se desvanece o explota
**Problema**
- El gradiente atraviesa **T pasos**: producto de T factores
- Factor **< 1** → **se desvanece**: 0.8^10 ≈ 0.11 · 0.8^50 ≈ 1.4·10⁻⁵
- Factor **> 1** → **explota**: 1.2^50 ≈ 9100
- No aprende **dependencias largas**
**Soluciones**
- **LSTM** y **GRU**: compuertas que controlan el flujo
- **Recorte de gradiente** (clipping) contra la explosión
- Inicialización adecuada, **ReLU**, conexiones residuales
- **Transformers**: atención en lugar de recurrencia
> Narración: El gradiente atraviesa T pasos, como un producto de T factores. Si el factor es menor que uno, se desvanece: cero punto ocho a la diez es cerca de cero punto once, y a la cincuenta, uno punto cuatro por diez a la menos cinco. Si es mayor que uno, explota: uno punto dos a la cincuenta es cerca de nueve mil cien. Así la red no aprende dependencias largas. Las soluciones son las L S T M y las G R U, con compuertas, el recorte de gradiente contra la explosión, y los transformers, con atención en lugar de recurrencia.

### LSTM: compuertas
- Compuertas (σ ∈ (0,1)): `fₜ = σ(·)  olvido  ·  iₜ = σ(·)  entrada  ·  oₜ = σ(·)  salida` — Cada una = σ(W·[hₜ₋₁, xₜ] + b)
- Celda de memoria: `cₜ = fₜ ⊙ cₜ₋₁ + iₜ ⊙ gₜ     (gₜ = tanh(·), candidato)` — Si fₜ ≈ 1: la memoria pasa casi intacta → gradiente estable
- Estado oculto: `hₜ = oₜ ⊙ tanh(cₜ)` — GRU: 2 compuertas (actualización y reinicio), sin celda separada
> Narración: La L S T M tiene tres compuertas con sigmoide: olvido, entrada y salida. La celda de memoria es la compuerta de olvido por la celda anterior, más la de entrada por el candidato. Si la compuerta de olvido es cercana a uno, la memoria pasa casi intacta y el gradiente es estable. El estado oculto es la compuerta de salida por la tangente hiperbólica de la celda. La G R U simplifica con dos compuertas, actualización y reinicio, sin celda separada.

### Aplicaciones: predicción y generación de texto
| Tarea | Entrada → salida | Pérdida |
|---|---|---|
| Predicción de series de tiempo | Ventana (x_{t−k}, …, x_{t−1}) → x_t | Error cuadrático medio (MSE) |
| Generación de texto | Texto previo → distribución del siguiente token (softmax) | Entropía cruzada |
| Generación paso a paso | Se muestrea un token y se vuelve a alimentar | — |

*Nota:* Muestreo con temperatura: pᵢ = exp(zᵢ / T) / Σ exp(zⱼ / T)
> Narración: En la predicción de series de tiempo, una ventana de valores pasados predice el siguiente, con error cuadrático medio. En la generación de texto, el texto previo produce una distribución sobre el siguiente token con softmax, con entropía cruzada. Se genera paso a paso: se muestrea un token y se vuelve a alimentar a la red. El muestreo con temperatura divide los valores de salida entre T antes de aplicar el softmax.

### Temperatura al generar texto: logits z = (2, 1, 0)
| T | Probabilidades (softmax(z / T)) | Efecto |
|---|---|---|
| 0.5 | (0.867, 0.117, 0.016) | Casi determinista, repetitivo |
| 1 | (0.665, 0.245, 0.090) | Distribución original |
| 2 | (0.506, 0.307, 0.186) | Más diverso y arriesgado |

*Nota:* T → 0: siempre el más probable (greedy) · T grande: casi uniforme
> Narración: Con valores de salida dos, uno, cero: con temperatura cero punto cinco, las probabilidades son cero punto ochocientos sesenta y siete, cero punto ciento diecisiete y cero punto cero dieciséis: casi determinista y repetitivo. Con temperatura uno, la distribución original: cero punto seiscientos sesenta y cinco, cero punto doscientos cuarenta y cinco y cero punto noventa. Y con temperatura dos, cero punto quinientos seis, cero punto trescientos siete y cero punto ciento ochenta y seis: más diverso y arriesgado.

### Quiz: ¿Qué mecanismo de la LSTM combate el desvanecimiento del gradiente?
- a) El sesgo
- b) La normalización de lotes
- c) Las compuertas y la celda de memoria
- d) La función de pérdida
**Correcta: c** — La celda con compuerta de olvido ≈ 1 conserva el gradiente.

### Quiz: Al bajar la temperatura T en la generación de texto, el muestreo se vuelve:
- a) Más determinista
- b) Más aleatorio
- c) Uniforme
- d) Imposible
**Correcta: a** — T baja acentúa el token más probable.

### Quiz: Una característica clave de una RNN es que:
- a) Usa un núcleo de convolución
- b) Solo funciona con imágenes
- c) No tiene estado
- d) Comparte los mismos pesos en todos los pasos de tiempo
**Correcta: d** — Los mismos pesos se aplican a cada paso de la secuencia.

### Caso práctico
**Enunciado:** Una RNN escalar usa h_t = tanh(0.5·x_t + 0.8·h_{t−1}) con h₀ = 0. Calcula h₁ y h₂ para x = (2, 1). Luego, para logits z = (2, 1, 0), calcula las probabilidades con T = 0.5 y decide si es mejor T = 0.5 o T = 2 para generar texto creativo.
**Solución:**
- **h₁** = tanh(0.5·2 + 0) = tanh(1) ≈ **0.762**
- **h₂** = tanh(0.5·1 + 0.8·0.762) = tanh(1.110) ≈ **0.804**
- z/T con T = 0.5: (4, 2, 0) → e: (54.60, 7.389, 1), suma 62.99
- **Probabilidades** ≈ **(0.867, 0.117, 0.016)** → casi determinista
- Texto **creativo**: **T = 2** (más diverso); T = 0.5 para respuestas **precisas**

### Resumen para el examen
- **hₜ = tanh(Wₓxₜ + W_h hₜ₋₁ + b)**: pesos compartidos
- **BPTT**; gradiente **se desvanece o explota**
- **LSTM**: compuertas **f, i, o** y celda **cₜ** · **GRU**
- Predicción: ventana → siguiente · texto: **softmax** por token
- **Temperatura**: T baja = determinista, T alta = diverso
> Narración: Para llevar al examen: la red recurrente calcula h t con tangente hiperbólica y pesos compartidos, y se entrena con retropropagación a través del tiempo, donde el gradiente puede desvanecerse o explotar. La L S T M usa compuertas de olvido, entrada y salida y una celda de memoria, y la G R U es una versión simplificada. Se usan para predecir series de tiempo y generar texto con softmax por token. Y la temperatura controla la diversidad: baja es determinista y alta es diversa.

## 06 - Desempeño en IA: MLPerf, GPU y energía
*Spec:* `specs/Sistemas Inteligentes - 06 - Desempeño en IA: MLPerf, GPU y energía.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Desempeño en IA: MLPerf, GPU y energía
*Cómo medir y comparar sistemas de aprendizaje automático*
<sub>Sistemas Inteligentes · Tema 6</sub>
> Narración: En este video vemos cómo se mide el desempeño de los sistemas de inteligencia artificial: el benchmark MLPerf, por qué las G P U aceleran el aprendizaje automático, y cómo comparar velocidad, costo y consumo de energía.

### MLPerf (MLCommons): benchmark estándar de IA
| Parte | Qué mide | Métrica principal |
|---|---|---|
| Entrenamiento | Entrenar un modelo hasta una precisión objetivo | Tiempo hasta la precisión (time-to-train) |
| Inferencia | Servir predicciones con un modelo ya entrenado | Latencia, rendimiento (consultas/s) |
| Potencia / energía | Consumo medido durante la ejecución | Energía por tarea, eficiencia por watt |

*Nota:* Reglas comunes, modelos y conjuntos de datos fijos → comparaciones justas entre hardware
> Narración: MLPerf, de MLCommons, es el benchmark estándar de inteligencia artificial. En entrenamiento mide el tiempo para entrenar un modelo hasta una precisión objetivo. En inferencia mide la latencia y el rendimiento en consultas por segundo con un modelo ya entrenado. Y en potencia mide el consumo de energía por tarea y la eficiencia por watt. Usa reglas comunes, modelos y conjuntos de datos fijos, para comparaciones justas entre hardware.

### CPU frente a GPU
**CPU**
- **Pocos núcleos** potentes (decenas)
- Optimizada para **latencia** y control complejo
- Buena en **lógica secuencial**
- Menor ancho de banda de memoria
**GPU**
- **Miles de núcleos** simples
- Optimizada para **rendimiento paralelo**
- Excelente en **multiplicación de matrices** (base de las redes neuronales)
- Alto ancho de banda de memoria; **tensor cores**
> Narración: La C P U tiene pocos núcleos potentes, está optimizada para baja latencia y control complejo, y es buena en lógica secuencial, con menor ancho de banda de memoria. La G P U tiene miles de núcleos simples y está optimizada para rendimiento paralelo. Es excelente para la multiplicación de matrices, la base de las redes neuronales, con alto ancho de banda de memoria y tensor cores.

### Aceleradores y métricas de desempeño
- **TPU / NPU / ASIC**: hardware especializado en operaciones de redes neuronales
- **Rendimiento (throughput)**: muestras o consultas por segundo
- **Latencia**: tiempo de respuesta de una consulta (ms), clave en tiempo real
- **Tiempo hasta precisión objetivo**: entrenamiento completo
- **Eficiencia energética**: muestras por segundo por watt · **energía = potencia × tiempo**
> Narración: Los aceleradores como T P U, N P U y A S I C son hardware especializado en operaciones de redes neuronales. Las métricas principales son el rendimiento, muestras o consultas por segundo; la latencia, el tiempo de respuesta de una consulta, clave en tiempo real; el tiempo hasta la precisión objetivo en entrenamiento; y la eficiencia energética, muestras por segundo por watt. La energía es la potencia por el tiempo.

### Fórmulas para comparar sistemas
- Aceleración (speedup): `S = T_base / T_nuevo` — Cuántas veces más rápido es el nuevo sistema
- Ley de Amdahl: `S = 1 / [ (1 − p) + p / s ]` — p: fracción acelerable · s: aceleración de esa fracción · el resto limita
- Energía, eficiencia y costo: `E = P · t   ·   η = rendimiento / P   ·   costo = E · tarifa` — E en kWh si P en kW y t en horas
> Narración: La aceleración es el tiempo base entre el tiempo nuevo. La ley de Amdahl dice que la aceleración total es uno entre uno menos p, más p entre s, donde p es la fracción acelerable y s su aceleración: la parte no acelerable limita el resultado. La energía es la potencia por el tiempo, la eficiencia es el rendimiento entre la potencia, y el costo es la energía por la tarifa.

### Ejemplo: entrenar el mismo modelo hasta la misma precisión
| Métrica | GPU | Clúster de CPU | Comparación |
|---|---|---|---|
| Potencia | 400 W | 200 W | GPU consume más potencia |
| Tiempo | 2 h | 20 h | Aceleración S = 20/2 = 10× |
| Energía E = P·t | 0.4 kW · 2 h = 0.8 kWh | 0.2 kW · 20 h = 4 kWh | CPU gasta 5× más energía |
| Costo (0.15 USD/kWh) | 0.12 USD | 0.60 USD | 5× más barato en GPU |
| Inferencia (img/s por W) | 10 000 / 400 = 25 | 500 / 200 = 2.5 | GPU 10× más eficiente |

*Nota:* Mayor potencia instantánea ≠ mayor consumo total: importa potencia × tiempo
> Narración: Para entrenar el mismo modelo hasta la misma precisión, la G P U consume cuatrocientos watts durante dos horas, y el clúster de C P U, doscientos watts durante veinte horas. La aceleración es veinte entre dos, diez veces. La energía de la G P U es cero punto cuatro kilowatts por dos horas, cero punto ocho kilowatts hora, y la de la C P U, cero punto dos por veinte, cuatro kilowatts hora: cinco veces más. A quince centavos de dólar por kilowatt hora, cuesta doce centavos frente a sesenta. En inferencia, la G P U procesa diez mil imágenes por segundo con cuatrocientos watts, veinticinco por watt, y la C P U, quinientas con doscientos, dos punto cinco: diez veces más eficiente. Mayor potencia instantánea no significa mayor consumo total.

### Quiz: MLPerf es:
- a) Un lenguaje de programación
- b) Un benchmark estándar para medir el desempeño de IA
- c) Un tipo de GPU
- d) Un framework de redes neuronales
**Correcta: b** — MLPerf (MLCommons) estandariza benchmarks de entrenamiento e inferencia.

### Quiz: ¿Por qué las GPU aceleran el entrenamiento de redes neuronales?
- a) Tienen menos memoria
- b) Consumen siempre menos potencia
- c) Solo ejecutan lógica secuencial
- d) Ofrecen paralelismo masivo para operaciones matriciales
**Correcta: d** — Miles de núcleos hacen multiplicaciones de matrices en paralelo.

### Quiz: La energía consumida se calcula como:
- a) E = P · t
- b) E = P / t
- c) E = P + t
- d) E = t / P²
**Correcta: a** — Energía = potencia × tiempo (kWh).

### Caso práctico
**Enunciado:** Un servidor de inferencia procesa 6 000 consultas/s a 300 W; otro procesa 1 500 consultas/s a 100 W. Calcula la eficiencia (consultas/s por W) de cada uno. Además, con Amdahl, ¿qué aceleración total se logra si el 90 % del programa se acelera 10×?
**Solución:**
- Servidor 1: **6 000 / 300 = 20 consultas/s por W**
- Servidor 2: **1 500 / 100 = 15 consultas/s por W**
- El servidor 1 es **más eficiente**, aunque consuma más potencia
- Amdahl: S = 1 / [(1 − 0.9) + 0.9/10] = 1 / (0.1 + 0.09) = **5.26×**
- El **10 % no acelerable** limita la mejora (máximo 10×)

### Resumen para el examen
- **MLPerf**: benchmark estándar (**entrenamiento**, **inferencia**, **energía**)
- **GPU**: miles de núcleos, **paralelismo matricial** · **CPU**: pocos, baja latencia
- Métricas: **throughput**, **latencia**, **time-to-train**, **eficiencia por W**
- **E = P · t** · **Amdahl**: S = 1/[(1−p)+p/s]
- **Potencia alta ≠ consumo alto**: importa potencia × tiempo
> Narración: Para llevar al examen: MLPerf es el benchmark estándar, con entrenamiento, inferencia y energía. La G P U tiene miles de núcleos y paralelismo matricial, y la C P U pocos núcleos con baja latencia. Las métricas son rendimiento, latencia, tiempo hasta la precisión objetivo y eficiencia por watt. La energía es potencia por tiempo, y la ley de Amdahl limita la aceleración por la fracción no acelerable. Mayor potencia no significa mayor consumo: importa potencia por tiempo.

## 07 - Redes generativas adversarias (GAN)
*Spec:* `specs/Sistemas Inteligentes - 07 - Redes generativas adversarias (GAN).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Redes generativas adversarias (GAN)
*Generador, discriminador y el juego minimax*
<sub>Sistemas Inteligentes · Tema 7</sub>
> Narración: En este video vemos las redes generativas adversarias: el generador y el discriminador, el juego minimax, el entrenamiento, el equilibrio, los problemas típicos como el colapso de modo, y sus aplicaciones.

### Arquitectura de una GAN
**Ruido z → Generador → Muestra falsa → Discrim. D → Salida**
- **Ruido z**: z ~ N(0, I)
- **Generador**: G crea G(z)
- **Muestra falsa**: G(z)
- **Discrim. D**: ¿Real o falso?
- **Salida**: D(x) ∈ (0, 1)
*G intenta engañar a D · D intenta distinguir muestras reales x de falsas G(z)*
> Narración: Una G A N tiene dos redes. El generador recibe ruido z y produce una muestra falsa G de z. El discriminador recibe muestras reales x y falsas G de z, y da la probabilidad de que sean reales, un valor entre cero y uno. El generador intenta engañar al discriminador, y el discriminador intenta distinguir las muestras reales de las falsas.

### El juego minimax
- Función de valor: `V(D, G) = E_x~p_data[ ln D(x) ] + E_z~p_z[ ln(1 − D(G(z))) ]` — D maximiza V (clasifica bien) · G minimiza V (engaña)
- Problema: `min_G max_D V(D, G)` — Juego de suma cero entre dos jugadores
- Discriminador óptimo: `D*(x) = p_data(x) / ( p_data(x) + p_g(x) )` — En el equilibrio p_g = p_data → D* = 1/2 y V = −ln 4
> Narración: La función de valor es la esperanza del logaritmo de D de x sobre los datos reales, más la esperanza del logaritmo de uno menos D de G de z sobre el ruido. El discriminador maximiza V clasificando bien, y el generador la minimiza engañando. Es un juego de suma cero: el mínimo sobre G del máximo sobre D. El discriminador óptimo es p de los datos entre p de los datos más p del generador. En el equilibrio, el generador iguala la distribución real, D vale un medio y V vale menos ln de cuatro.

### Entrenamiento alternado
1. **Muestrear un lote de datos reales x y ruido z**
2. **Actualizar D: subir ln D(x) + ln(1 − D(G(z)))**
3. **Actualizar G: bajar ln(1 − D(G(z))) (o subir ln D(G(z)))**
4. **Repetir (a veces k pasos de D por 1 de G)**
5. **Equilibrio: D ≈ 0.5 y muestras realistas**
> Narración: El entrenamiento es alternado. Se muestrea un lote de datos reales y de ruido. Se actualiza el discriminador para subir el logaritmo de D de x más el de uno menos D de G de z. Se actualiza el generador, bajando el logaritmo de uno menos D de G de z, o más usado, subiendo el logaritmo de D de G de z, la pérdida no saturante. Se repite, a veces con k pasos del discriminador por uno del generador. Y se llega al equilibrio con D cerca de cero punto cinco y muestras realistas.

### Ejemplo numérico de la función de valor
| Situación | Cálculo | Resultado |
|---|---|---|
| D(x) = 0.9 (real) · D(G(z)) = 0.2 | V = ln 0.9 + ln(1 − 0.2) = −0.105 − 0.223 | V ≈ −0.329 (D va bien) |
| Equilibrio: D = 0.5 | V = ln 0.5 + ln 0.5 | V = −ln 4 ≈ −1.386 |
| Pérdida de G (no saturante), D(G(z)) = 0.2 | −ln 0.2 | 1.609 |
| Tras mejorar G: D(G(z)) = 0.5 | −ln 0.5 | 0.693 (menor) |
| D óptimo: p_data = 0.6, p_g = 0.2 | 0.6 / (0.6 + 0.2) | D* = 0.75 |

*Nota:* G mejora cuando D(G(z)) sube: el discriminador cada vez se equivoca más
> Narración: Con D de x igual a cero punto nueve para datos reales y D de G de z igual a cero punto dos para falsos, V es ln de cero punto nueve más ln de cero punto ocho: cerca de menos cero punto trescientos veintinueve, el discriminador va bien. En el equilibrio, con D igual a cero punto cinco, V es menos ln de cuatro, cerca de menos uno punto trescientos ochenta y seis. La pérdida no saturante del generador, con D de G de z igual a cero punto dos, es menos ln de cero punto dos, uno punto seiscientos nueve; tras mejorar, con cero punto cinco, baja a cero punto seiscientos noventa y tres. Y con p de los datos de cero punto seis y p del generador de cero punto dos, el discriminador óptimo es cero punto setenta y cinco.

### Problemas y aplicaciones
**Problemas**
- **Colapso de modo**: G produce pocas variedades
- **Inestabilidad** del entrenamiento (no converge)
- **Gradiente que se desvanece** si D es demasiado bueno
- Difícil **evaluar** (FID, Inception Score)
**Aplicaciones y mejoras**
- **Generación de imágenes** (StyleGAN), **super-resolución**
- **Aumento de datos**, traducción de imagen (CycleGAN)
- **cGAN**: generación condicionada por etiqueta
- **WGAN**, normalización espectral: entrenamiento más estable
> Narración: Los problemas son el colapso de modo, donde el generador produce pocas variedades, la inestabilidad del entrenamiento, el gradiente que se desvanece si el discriminador es demasiado bueno, y la dificultad de evaluar, con métricas como F I D. Las aplicaciones incluyen generación de imágenes con StyleGAN, súper resolución, aumento de datos, traducción de imágenes con CycleGAN, y generación condicionada con cGAN. Las mejoras como WGAN y la normalización espectral dan un entrenamiento más estable.

### Quiz: El discriminador de una GAN tiene como tarea:
- a) Generar muestras nuevas a partir de ruido
- b) Comprimir los datos
- c) Distinguir muestras reales de generadas
- d) Calcular la entropía
**Correcta: c** — D clasifica x real frente a G(z) falso.

### Quiz: En el equilibrio ideal de una GAN, el discriminador da:
- a) D = 0.5 para cualquier muestra
- b) D = 1 para las reales
- c) D = 0 para las falsas
- d) D = 2
**Correcta: a** — Con p_g = p_data, D* = 1/2 y V = −ln 4.

### Quiz: El 'colapso de modo' consiste en que:
- a) El discriminador deja de aprender
- b) La pérdida es siempre cero
- c) Se usan pocos datos
- d) El generador produce solo unas pocas variedades de muestras
**Correcta: d** — G se concentra en pocos modos de la distribución real.

### Caso práctico
**Enunciado:** Una GAN tiene p_data(x) = 0.6 y p_g(x) = 0.2 en un punto x. (a) Calcula D*(x). (b) Si D(x) = 0.8 en una muestra real y D(G(z)) = 0.3 en una falsa, calcula V. (c) ¿Qué indica que D(G(z)) suba de 0.3 a 0.5?
**Solución:**
- **D\*(x)** = 0.6 / (0.6 + 0.2) = **0.75**
- **V** = ln 0.8 + ln(1 − 0.3) = −0.223 − 0.357 ≈ **−0.580**
- D(G(z)): 0.3 → 0.5: el **generador mejora** (engaña más a D)
- Pérdida de G: −ln 0.3 = 1.204 → −ln 0.5 = **0.693** (baja)
- **D = 0.5** en todo x → equilibrio: p_g ≈ p_data

### Resumen para el examen
- **G(z)** genera · **D(x)** distingue real/falso
- **min_G max_D** [ln D(x) + ln(1 − D(G(z)))]
- **D\* = p_data/(p_data + p_g)** · equilibrio **D = ½**, V = −ln 4
- Problemas: **colapso de modo**, **inestabilidad**
- Aplicaciones: imágenes, **aumento de datos**, cGAN, CycleGAN
> Narración: Para llevar al examen: el generador crea muestras a partir de ruido y el discriminador distingue lo real de lo falso. Es un juego minimax sobre el logaritmo de D de x más el logaritmo de uno menos D de G de z. El discriminador óptimo es p de los datos entre la suma, y en el equilibrio D vale un medio y V menos ln de cuatro. Los problemas son el colapso de modo y la inestabilidad. Y se aplican a imágenes, aumento de datos, cGAN y CycleGAN.

## 08 - Transformers y aprendizaje por refuerzo
*Spec:* `specs/Sistemas Inteligentes - 08 - Transformers y aprendizaje por refuerzo.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Transformers y aprendizaje por refuerzo
*Atención, arquitecturas encoder y decoder, MDP y Q-learning*
<sub>Sistemas Inteligentes · Tema 8</sub>
> Narración: En este video vemos dos temas centrales de la inteligencia artificial moderna: los transformers, con el mecanismo de atención, y el aprendizaje por refuerzo, con los procesos de decisión de Markov y Q learning.

### Atención y transformers
- Atención escalada por producto punto: `Attention(Q, K, V) = softmax( Q·Kᵀ / √d_k ) · V` — Q: consultas · K: claves · V: valores · √d_k estabiliza los gradientes
- Autoatención y multi-cabeza: `Self-attention: Q, K, V salen de la misma secuencia` — Multi-head: h cabezas en paralelo, concatenadas y proyectadas
- Codificación posicional: `PE(pos, 2i) = sin( pos / 10000^(2i/d) )   ·   PE(pos, 2i+1) = cos( … )` — Se suma a los embeddings: el modelo no tiene recurrencia, necesita el orden
> Narración: La atención escalada por producto punto es el softmax de Q por K transpuesta, entre la raíz de d k, por V. Q son las consultas, K las claves y V los valores; dividir entre la raíz de d k estabiliza los gradientes. En la autoatención, Q, K y V salen de la misma secuencia, y en la multi cabeza se hacen varias atenciones en paralelo, que se concatenan y proyectan. Como el modelo no tiene recurrencia, la codificación posicional, con senos y cosenos, se suma a los embeddings para dar el orden.

### Ejemplo de atención: d_k = 2, consulta q = (1, 0)
| Paso | Cálculo | Resultado |
|---|---|---|
| Claves y valores | k₁ = (1,0), k₂ = (0,1) · v₁ = (2,0), v₂ = (0,4) | — |
| Puntajes q·kᵢ / √2 | (1·1 + 0)/1.414 y (0)/1.414 | (0.707, 0) |
| Softmax | e^0.707 = 2.028 y e^0 = 1 → suma 3.028 | pesos (0.670, 0.330) |
| Salida | 0.670·(2,0) + 0.330·(0,4) | (1.340, 1.320) |

*Nota:* La salida es un promedio ponderado de los valores, con pesos según la similitud consulta–clave
> Narración: Con d k igual a dos, consulta uno, cero, claves uno, cero y cero, uno, y valores dos, cero y cero, cuatro: los puntajes son uno entre uno punto cuatrocientos catorce y cero, o sea cero punto setecientos siete y cero. El softmax da pesos de cero punto seiscientos setenta y cero punto trescientos treinta. La salida es cero punto seiscientos setenta por dos, cero, más cero punto trescientos treinta por cero, cuatro: uno punto trescientos cuarenta y uno punto trescientos veinte. La salida es un promedio ponderado de los valores, según la similitud entre la consulta y la clave.

### Arquitecturas de Transformer
**Solo encoder (BERT)**
- Atención **bidireccional**: ve todo el contexto
- Para **comprensión**: clasificación, extracción
- Preentrenamiento: **enmascarar palabras** (MLM)
**Solo decoder (GPT)**
- Atención **causal** (enmascarada): solo ve el pasado
- Para **generación** de texto, token a token
- Preentrenamiento: **predecir el siguiente token**
> Narración: BERT usa solo el codificador, con atención bidireccional: ve todo el contexto. Sirve para comprensión, clasificación y extracción, y se preentrena enmascarando palabras. G P T usa solo el decodificador, con atención causal: solo ve el pasado. Sirve para generar texto token a token, y se preentrena prediciendo el siguiente token. El Transformer original combina codificador y decodificador, por ejemplo para traducción.

### Aprendizaje por refuerzo (RL): elementos de un MDP
| Elemento | Símbolo | Significado |
|---|---|---|
| Estados · Acciones | S · A | Situaciones del entorno · decisiones del agente |
| Transición | P(s′ \| s, a) | Probabilidad del siguiente estado |
| Recompensa | R(s, a) | Señal inmediata |
| Descuento · Retorno | γ ∈ [0,1] · G = Σ γᵗ·rₜ | Peso del futuro · recompensa acumulada |
| Política · Valor | π(a \| s) · V(s), Q(s, a) | Cómo actúa el agente · qué tan bueno es un estado/acción |

*Nota:* Ejemplo de retorno: r = (1, 1, 1), γ = 0.9 → G = 1 + 0.9 + 0.81 = 2.71
> Narración: Un proceso de decisión de Markov tiene estados y acciones, la transición, que es la probabilidad del siguiente estado, la recompensa inmediata, el factor de descuento gamma y el retorno, que es la suma de las recompensas descontadas, y la política junto con las funciones de valor V y Q. Por ejemplo, con recompensas uno, uno, uno y gamma de cero punto nueve, el retorno es uno más cero punto nueve más cero punto ochenta y uno: dos punto setenta y uno.

### Q-learning y exploración
- Ecuación de Bellman óptima: `Q*(s, a) = R + γ · max_a′ Q*(s′, a′)` — El valor de actuar ahora = recompensa + valor descontado del mejor futuro
- Actualización Q-learning (off-policy): `Q(s,a) ← Q(s,a) + α · [ r + γ·max Q(s′,a′) − Q(s,a) ]` — [ … ] = error de diferencia temporal (TD) · α: tasa de aprendizaje
- Política ε-greedy: `Con prob. 1 − ε: la mejor acción · con prob. ε: acción aleatoria` — Equilibra explotación (lo conocido) y exploración (probar)
> Narración: La ecuación de Bellman óptima dice que el valor de actuar ahora es la recompensa más gamma por el máximo valor del siguiente estado. La actualización de Q learning suma a Q alfa por el error de diferencia temporal: la recompensa más gamma por el mejor Q siguiente, menos el Q actual. Es off policy. Y la política épsilon greedy elige la mejor acción con probabilidad uno menos épsilon, y una acción aleatoria con probabilidad épsilon, equilibrando explotación y exploración.

### Ejemplo numérico de Q-learning y ε-greedy
| Elemento | Cálculo | Resultado |
|---|---|---|
| Dato | Q = 0.5 · α = 0.2 · r = 1 · γ = 0.9 · max Q′ = 2 | — |
| Objetivo | r + γ·max Q′ = 1 + 0.9·2 | 2.8 |
| Error TD | 2.8 − 0.5 | 2.3 |
| Nuevo Q | 0.5 + 0.2·2.3 | 0.96 |
| ε-greedy, ε = 0.1, 4 acciones | Mejor: 1 − 0.1 + 0.1/4 · otras: 0.1/4 | 0.925 y 0.025 c/u |

*Nota:* Q sube hacia el objetivo 2.8 (sin llegar de golpe: α = 0.2)
> Narración: Con Q igual a cero punto cinco, alfa de cero punto dos, recompensa uno, gamma de cero punto nueve y el mejor Q siguiente igual a dos: el objetivo es uno más cero punto nueve por dos, dos punto ocho. El error de diferencia temporal es dos punto ocho menos cero punto cinco, dos punto tres. El nuevo Q es cero punto cinco más cero punto dos por dos punto tres: cero punto noventa y seis. Con épsilon de cero punto uno y cuatro acciones, la mejor acción tiene probabilidad cero punto novecientos veinticinco, y cada una de las otras, cero punto cero veinticinco.

### Quiz: En la atención, dividir entre √d_k sirve para:
- a) Aumentar el número de cabezas
- b) Estabilizar los gradientes al evitar productos punto muy grandes
- c) Eliminar la codificación posicional
- d) Convertir la salida en probabilidad
**Correcta: b** — Productos punto grandes saturan el softmax; √d_k los escala.

### Quiz: GPT es una arquitectura:
- a) Solo encoder, bidireccional
- b) Convolucional
- c) Recurrente
- d) Solo decoder, con atención causal
**Correcta: d** — GPT genera token a token con atención enmascarada.

### Quiz: La política ε-greedy sirve para:
- a) Equilibrar exploración y explotación
- b) Calcular el gradiente
- c) Normalizar la recompensa
- d) Reducir el tamaño de la red
**Correcta: a** — Con probabilidad ε explora; con 1 − ε explota la mejor acción.

### Caso práctico
**Enunciado:** Un agente tiene Q(s,a) = 1.0, recibe r = 2, γ = 0.9, el mejor Q del siguiente estado es 3 y α = 0.1. Calcula el nuevo Q(s,a). Luego, en la atención con d_k = 2, ¿qué pesos da el softmax a los puntajes (1, 0)?
**Solución:**
- Objetivo = r + γ·max Q′ = 2 + 0.9·3 = **4.7**
- Error TD = 4.7 − 1.0 = **3.7**
- **Q nuevo** = 1.0 + 0.1·3.7 = **1.37**
- Softmax(1, 0): e¹ = 2.718, e⁰ = 1 → suma 3.718
- **Pesos** = (0.731, 0.269)

### Resumen para el examen
- **Attention = softmax(QKᵀ/√d_k)·V** · multi-cabeza · **codificación posicional**
- **BERT**: encoder, bidireccional · **GPT**: decoder, causal
- **MDP**: (S, A, P, R, γ) · retorno **G = Σ γᵗ·rₜ**
- **Q ← Q + α[r + γ·max Q′ − Q]** (TD)
- **ε-greedy**: explorar vs explotar
> Narración: Para llevar al examen: la atención es el softmax de Q por K transpuesta entre la raíz de d k, por V, con varias cabezas y codificación posicional. BERT es solo codificador y bidireccional, y G P T es solo decodificador y causal. Un M D P tiene estados, acciones, transición, recompensa y descuento, y el retorno es la suma de recompensas descontadas. Q learning actualiza Q con el error de diferencia temporal. Y la política épsilon greedy equilibra explorar y explotar.

