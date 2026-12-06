<!-- hash: 4b981c1910e7 -->
# Curso Libre Configuración 2 (Análisis de datos) — resumen

Todos los videos de este curso tienen aviso en INDICE.md: guion basado en el programa del curso y conocimiento general, sin diapositivas de clase.

## 01 - Probabilidad, conjuntos y combinatoria
(fuente: conocimiento general)

**Conceptos clave**
- Conjuntos: unión A ∪ B, intersección A ∩ B, complemento Aᶜ, diferencia A \ B; De Morgan: (A ∪ B)ᶜ = Aᶜ ∩ Bᶜ, (A ∩ B)ᶜ = Aᶜ ∪ Bᶜ. Eventos = conjuntos de resultados; Ω = espacio muestral.
- Axiomas de Kolmogorov: P(A) ≥ 0, P(Ω) = 1, aditividad para disjuntos; de ahí 0 ≤ P(A) ≤ 1 y P(Aᶜ) = 1 − P(A).
- Regla de la suma: P(A ∪ B) = P(A) + P(B) − P(A ∩ B). Equiprobable: favorables/posibles (suma 7 con dos dados = 6/36).
- Condicional: P(A|B) = P(A ∩ B)/P(B), con P(B) > 0; independencia: P(A ∩ B) = P(A)·P(B).
- Bayes: P(A|B) = P(B|A)·P(A)/P(B), con P(B) por probabilidad total. Ejemplo de filtro de spam: a priori 0.30, P(palabra|spam) = 0.6, P(palabra|no spam) = 0.1 → P(palabra) = 0.25 → posterior 0.72.
- Combinatoria: nPr = n!/(n−r)! (importa el orden), nCr = n!/(r!(n−r)!), nCr = nPr/r!, con repetición nʳ, 2ⁿ subconjuntos. Ejemplo: 5P3 = 60, 5C3 = 10.

**Reglas para un producto de software**
- Calcula P(A ∪ B) restando la intersección; no sumes probabilidades de eventos que no sean disjuntos.
- Trata dos eventos como independientes solo si P(A ∩ B) = P(A)·P(B) se cumple en los datos.
- Un clasificador bayesiano (p. ej., un filtro de spam) debe calcular el posterior con probabilidad total en el denominador y partir de un a priori explícito.
- Elige permutaciones cuando el orden importa (puestos distintos) y combinaciones cuando no (comités).

**Artefactos sugeridos**
- Tabla de operaciones de conjuntos con De Morgan.
- Cálculo Bayes del filtro de spam (a priori → posterior).
- Tabla de combinatoria con n = 5, r = 3; caso práctico 8C3 = 56, 8P3 = 336, P = 21/56 = 0.375.

## 02 - Variables aleatorias y distribuciones
(fuente: conocimiento general)

**Conceptos clave**
- Discreta: PMF p(x) = P(X = x); continua: PDF f(x) ≥ 0, ∫f = 1, P(X = x) = 0; CDF F(x) = P(X ≤ x), no decreciente, de 0 a 1.
- E[X] = Σ x·p(x); E[aX + b] = aE[X] + b; Var(X) = E[X²] − (E[X])²; Var(aX + b) = a²Var(X); la varianza de una suma solo suma si X e Y son independientes.
- Distribuciones (media; varianza): Bernoulli(p) p; p(1−p) · Binomial(n,p) np; np(1−p) · Poisson(λ) λ; λ · Normal(μ,σ²) μ; σ² · Exponencial(λ) 1/λ; 1/λ².
- Binomial P(X=k) = C(n,k)pᵏ(1−p)ⁿ⁻ᵏ; Poisson P(X=k) = e^(−λ)λᵏ/k!; estandarización Z = (X − μ)/σ; regla 68-95-99.7.
- Ejemplos: Bin(10, 0.3) P(X=3) ≈ 0.267; Poisson(4) P(X=2) ≈ 0.147; N(100,15²) P(X<115) ≈ 0.841.

**Reglas para un producto de software**
- Modela las peticiones por segundo como Poisson(λ) y el tiempo entre eventos como exponencial con media 1/λ.
- Expresa los objetivos de latencia como probabilidad de superar un umbral: z = (umbral − μ)/σ y P = 1 − Φ(z) (con μ = 200 ms, σ = 40 ms, P(latencia > 280 ms) ≈ 2.3 %).
- No sumes varianzas de métricas que no sean independientes.

**Artefactos sugeridos**
- Tabla de distribuciones comunes con media y varianza.
- Cálculo de E[X], Var y σ para una PMF dada (2.1; 0.49; 0.7).
- Cálculo del caso práctico: Poisson de peticiones y cola de latencia normal.

## 03 - Teorema del límite central y números pseudoaleatorios
(fuente: conocimiento general)

**Conceptos clave**
- TLC: X₁…Xₙ i.i.d. con varianza finita → X̄ ≈ N(μ, σ²/n); error estándar EE = σ/√n (cuadruplicar n reduce el error a la mitad); regla práctica n ≥ 30 (más si la distribución es muy asimétrica).
- LGN: X̄ₙ → μ (a qué valor converge); TLC: forma y dispersión de X̄ (sirve para intervalos de confianza y pruebas de hipótesis).
- IC 95 %: x̄ ± 1.96·EE (ejemplo 50 ± 1.96·2 = (46.08, 53.92)).
- PRNG: determinista, semilla (misma semilla → misma secuencia), periodo enorme, calidad = uniformidad, independencia aparente y pasar baterías de pruebas.
- LCG: X_{n+1} = (a·Xₙ + c) mod m, U = Xₙ/m; periodo ≤ m, patrones visibles.
- Mersenne Twister MT19937: estado de 624 palabras de 32 bits, periodo 2^19937 − 1, NO es criptográficamente seguro; para criptografía se usa un CSPRNG.
- Transformada inversa X = F⁻¹(U); exponencial X = −ln(1 − U)/λ; Box–Muller Z = √(−2 ln U₁)·cos(2πU₂).

**Reglas para un producto de software**
- Usa un CSPRNG (nunca Mersenne Twister ni LCG) para tokens, contraseñas, claves o cualquier valor de seguridad.
- Fija y registra la semilla en experimentos, simulaciones y pruebas para que sean reproducibles.
- Reporta métricas promediadas (p. ej., tiempo de carga) con su error estándar σ/√n y usa n ≥ 30 muestras antes de aplicar la aproximación normal.

**Artefactos sugeridos**
- Tabla comparativa LGN vs TLC.
- Cálculo del caso de tiempos de carga: μ = 3 s, σ = 1.2 s, n = 64 → EE = 0.15, P(X̄ > 3.3) ≈ 0.0228.
- Traza del LCG (a = 5, c = 3, m = 16, X₀ = 7 → 6, 1, 8, 11) y transformación exponencial (≈ 0.235).

## 04 - Regresión lineal simple y múltiple (supuestos)
(fuente: conocimiento general)

**Conceptos clave**
- Simple: Y = β₀ + β₁X + ε, ε ~ N(0, σ²); β₁ = Cov(X,Y)/Var(X), β₀ = Ȳ − β₁X̄.
- Múltiple: β̂ = (XᵀX)⁻¹Xᵀy; β_j = cambio esperado en Y por unidad de X_j con las demás fijas.
- R² = 1 − SSE/SST (nunca baja al agregar variables); R²_aj = 1 − (1 − R²)(n − 1)/(n − p − 1).
- Supuestos LINE + sin multicolinealidad: linealidad (residuos vs ajustados), independencia (Durbin–Watson ≈ 2), normalidad (Q–Q), homocedasticidad (Breusch–Pagan), multicolinealidad (VIF > 5–10; VIF = 1/(1 − R_j²)).
- Residuos en forma de embudo = heterocedasticidad; remedios: log(Y), mínimos cuadrados ponderados, errores robustos.

**Reglas para un producto de software**
- Todo modelo de regresión que entre en producción debe venir con diagnóstico documentado de los supuestos (residuos, Q–Q, Durbin–Watson, VIF).
- Compara modelos con R² ajustado, no con R².
- Marca como multicolineal y revisa todo predictor con VIF > 5–10.

**Artefactos sugeridos**
- Tabla de supuestos con su prueba de revisión.
- Gráfico de residuos vs ajustados y gráfico Q–Q.
- Cálculo de predicción y residuo (ŷ = 64, e = −4) y de R²_aj (≈ 0.763) y VIF (= 10).

## 05 - Regularización L1 y L2
(fuente: conocimiento general)

**Conceptos clave**
- Ridge (L2): min ‖y − Xβ‖² + λΣβⱼ², β̂ = (XᵀX + λI)⁻¹Xᵀy; encoge, casi nunca da ceros; prior gaussiano; región círculo.
- Lasso (L1): min ½‖y − Xβ‖² + λΣ|βⱼ|; lleva coeficientes exactamente a 0 (selección de variables); prior de Laplace; región rombo con esquinas en los ejes.
- Elastic Net: mezcla L1 y L2 con α; útil con predictores correlacionados.
- Una variable centrada: Ridge Sxy/(Sxx + λ); Lasso max(Sxy − λ, 0)/Sxx (con Sxy = 12, Sxx = 8, λ = 8: 0.75 y 0.50).
- p > n o multicolinealidad → regularizar.

**Reglas para un producto de software**
- Estandariza los predictores (media 0, desviación 1) antes de regularizar.
- No penalices el intercepto β₀.
- Elige λ con una rejilla en escala logarítmica y validación cruzada k-fold; aplica la regla de 1 error estándar.
- Con más predictores que observaciones, usa Lasso (pocas variables relevantes) o Elastic Net (predictores correlacionados).

**Artefactos sugeridos**
- Tabla de coeficientes Ridge vs Lasso para λ = 0, 2, 4, 8, 12.
- Diagrama geométrico círculo vs rombo.
- Curva de error de validación cruzada vs λ.

## 06 - Regresión logística y métricas de clasificación
(fuente: conocimiento general)

**Conceptos clave**
- P(Y=1|x) = 1/(1 + e^−(β₀ + Σβⱼxⱼ)); umbral por defecto 0.5; logit ln[p/(1−p)] lineal; razón de odds OR = e^β (e^0.7 ≈ 2.01).
- Matriz de confusión: exactitud (TP+TN)/n, precisión TP/(TP+FP), recall TP/(TP+FN), especificidad TN/(TN+FP), F1 = 2PR/(P+R), FPR = 1 − especificidad.
- Ejemplo TP 60, FP 20, FN 15, TN 105: exactitud 0.825, precisión 0.75, recall 0.80, especificidad 0.84, F1 ≈ 0.774.
- Subir el umbral → más precisión, menos recall; bajarlo → lo contrario.
- ROC: TPR vs FPR; AUC 0.5 = azar, 1 = perfecto; AUC = P(puntaje de un positivo > el de un negativo).

**Reglas para un producto de software**
- Elige el umbral de decisión según el costo de los errores y documéntalo; en fraude o salud prioriza recall.
- No evalúes un clasificador solo con exactitud; con clases desbalanceadas reporta precisión–recall y F1.
- Reporta la matriz de confusión y el AUC de todo clasificador desplegado.

**Artefactos sugeridos**
- Matriz de confusión con todas las métricas calculadas.
- Curva ROC con AUC y curva precisión–recall.
- Tabla logit → p → odds (z = −2 + 0.7x); cálculo de AUC por pares (3 de 4 = 0.75).

## 07 - Validación cruzada y k-means
(fuente: conocimiento general)

**Conceptos clave**
- k-fold: k bloques, entrenar con k−1, validar con 1, repetir k veces; cada observación valida una sola vez; CV_k = (1/k)ΣErrorᵢ; EE ≈ s/√k.
- Costo de rejilla = combinaciones × k (4 valores de λ × 5 bloques = 20 ajustes).
- Variantes: k = 5 o 10 (uso general), estratificada (clases desbalanceadas), LOOCV (k = n, pocos datos, costoso), series de tiempo (entrenar con el pasado, validar con el futuro).
- Fuga de datos: p. ej., normalizar con datos que luego se usan para validar; preprocesar dentro de cada bloque.
- k-means: k centroides (k-means++), asignar al más cercano, recalcular medias, repetir; minimiza J = ΣΣ‖x − μ_k‖².
- Elegir k: método del codo (caídas 60, 20, 3, 2 → codo en k = 3); silueta s = (b − a)/max(a, b): cerca de 1 bien agrupado, cerca de 0 frontera, negativa mal asignado.

**Reglas para un producto de software**
- Ajusta todo preprocesamiento (normalización, imputación) solo con los datos de entrenamiento de cada bloque.
- Usa el conjunto de prueba final una sola vez, al terminar la selección del modelo.
- Con datos temporales, valida siempre con datos posteriores a los de entrenamiento.
- Usa validación estratificada en clasificación desbalanceada.
- Reporta el error de CV como media ± EE (p. ej., 5.0 ± 0.35).

**Artefactos sugeridos**
- Tabla de MSE por bloque con media, s y EE.
- Gráfico del codo (inercia vs k) y cálculo de silueta.
- Traza de k-means sobre los puntos 1, 2, 6, 7 (centroides 1.5 y 6.5, J = 1.0).

## 08 - Factorización de matrices y PCA
(fuente: conocimiento general)

**Conceptos clave**
- LU (A = LU): resolver Ax = b y determinante; factorizar una vez y reutilizar para muchos b.
- QR (A = QR, QᵀQ = I, R triangular superior): mínimos cuadrados estables; Gram–Schmidt.
- Autodescomposición A = VΛV⁻¹ (base de PCA); SVD A = UΣVᵀ (PCA, compresión, recomendación).
- PCA: centrar/estandarizar → C = XᵀX/(n − 1) → valores y vectores propios → ordenar (PC₁ = mayor λ) → Z = XW.
- Varianza explicada λ_k/Σλ_j; conservar hasta ≈ 80–95 % acumulado o por el codo del scree plot.
- Relación SVD: λ_k = σ_k²/(n − 1); en la práctica PCA se calcula con SVD (más estable).
- Ejemplo C = [[3,1],[1,3]]: λ = 4 y 2, PC₁ explica 66.7 %.

**Reglas para un producto de software**
- Centra y estandariza las variables antes de aplicar PCA.
- Calcula PCA con SVD, no invirtiendo matrices directamente.
- Fija el número de componentes por un umbral de varianza acumulada explícito (p. ej., ≥ 90 %).
- Para resolver muchos sistemas con la misma matriz, factoriza una vez (LU) y reutiliza.

**Artefactos sugeridos**
- Cálculo LU y QR paso a paso.
- Scree plot con varianza explicada acumulada.
- Tabla de valores propios, vectores propios y proyección.

## Aplicación al MVP
El curso es de estadística y ciencia de datos; aplica al MVP solo si el producto genera números aleatorios, mide rendimiento o incluye modelos predictivos. Por prioridad:
1. Genera tokens, contraseñas y claves con un CSPRNG; nunca uses Mersenne Twister ni LCG para seguridad.
2. Define los objetivos de latencia como probabilidad de cola (P(latencia > umbral)) y modela la carga de peticiones como Poisson(λ).
3. Reporta las métricas de rendimiento promediadas con su error estándar σ/√n y al menos 30 muestras.
4. Fija y registra las semillas en pruebas, simulaciones y experimentos para que sean reproducibles.
5. Si hay un clasificador: umbral elegido por costo de errores, con matriz de confusión, precisión, recall, F1 y AUC; nunca solo exactitud con clases desbalanceadas.
6. Evita la fuga de datos: preprocesa dentro de cada bloque de CV, usa el conjunto de prueba una sola vez y valida con datos futuros en series temporales.
7. Si hay regresión: estandariza, regulariza (λ por CV) y documenta el diagnóstico de supuestos (residuos, VIF).
8. Si hay segmentación de usuarios: k-means con k elegido por codo y silueta; reduce la dimensión con PCA calculado por SVD.
