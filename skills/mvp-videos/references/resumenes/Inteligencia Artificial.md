<!-- hash: bd27e68bb4b1 -->
# Inteligencia Artificial — resumen

## 01 - Introducción a la IA y algoritmos de búsqueda (fuente: conocimiento general)
**Conceptos clave**
- 4 enfoques (Russell & Norvig): pensar como humano (modelado cognitivo), actuar como humano (prueba de Turing), pensar racionalmente (lógica), actuar racionalmente (agente racional, dominante: maximiza el resultado esperado).
- Agente: entorno → sensores → decide → actuadores; función de percepciones a acciones; descrito con PEAS (medida de rendimiento, entorno, actuadores, sensores).
- Entorno: totalmente/parcialmente observable, determinista/estocástico, episódico/secuencial, estático/dinámico, discreto/continuo (ajedrez: observable, determinista, secuencial, estático, discreto).
- BFS: completo, óptimo si costos iguales, O(b^d) tiempo y espacio (b = 10, d = 5 → ≈ 111 111 nodos). DFS: no completo ni óptimo, O(b^m) tiempo, O(b·m) espacio. Costo uniforme: completo y óptimo.
- A*: f(n) = g(n) + h(n); óptimo con h admisible (h ≤ h*; en grafos, consistente). h = 0 → costo uniforme; g = 0 → voraz.
- Ejemplo: S→A 2, S→B 3, A→G 5, B→G 2, h(A) 4, h(B) 2 → A* da S-B-G costo 5; BFS podría dar S-A-G costo 7.

**Reglas aplicables a un producto de software**
- Para rutas con costos distintos, usar costo uniforme o A* en lugar de BFS.
- Usar en A* solo heurísticas admisibles (nunca sobreestimar) y, en grafos, consistentes; documentar por qué lo son.
- Usar DFS cuando la memoria sea la restricción y no se requiera optimalidad, con control de ciclos.
- Describir cualquier agente del producto con PEAS y clasificar su entorno con las 5 propiedades.

**Artefactos sugeridos**
- Tabla PEAS; tabla comparativa de algoritmos de búsqueda; traza de expansión de A* con f = g + h; cálculo de nodos de BFS.

## 02 - Mínimos cuadrados y regresión lineal-polinomial (fuente: conocimiento general)
**Conceptos clave**
- ŷ = w₀ + w₁x = Xw; J(w) = Σ(y − ŷ)² = ‖y − Xw‖²; ecuaciones normales w = (XᵀX)⁻¹Xᵀy si XᵀX es invertible.
- w₁ = Σ(x − x̄)(y − ȳ) / Σ(x − x̄)²; w₀ = ȳ − w₁x̄ (pasa por (x̄, ȳ)); R² = 1 − SSE/SST.
- Ejemplo x = 1..4, y = 2, 3, 5, 6: ŷ = 0.5 + 1.4x; ŷ(5) = 7.5; SSE = 0.20, SST = 10, R² = 0.98.
- Polinomial: lineal en w con características [1, x, x², …]; grado bajo → subajuste (sesgo), alto → sobreajuste (varianza); d = n − 1 interpola pero generaliza mal; elegir grado con validación o regularización.

**Reglas aplicables a un producto de software**
- Reportar R² (y SSE) de todo modelo de regresión que se despliegue.
- Elegir el grado polinomial con validación o regularización, nunca solo por el ajuste en entrenamiento.
- Verificar que XᵀX sea invertible antes de usar la solución cerrada.
- Probar la implementación con el caso del curso (w₀ = 0.5, w₁ = 1.4, R² = 0.98).

**Artefactos sugeridos**
- Tabla de cálculo paso a paso; cálculo de residuos, SSE y R²; gráfica de ajuste por grado.

## 03 - Regularización (Tikhonov - Ridge, Lasso) (fuente: conocimiento general)
**Conceptos clave**
- Motivos: sobreajuste, multicolinealidad (XᵀX casi singular), mal condicionamiento; se acepta más sesgo por menos varianza.
- Ridge (L2): J = ‖y − Xw‖² + λ‖w‖²; w = (XᵀX + λI)⁻¹Xᵀy (invertible si λ > 0); λ = 0 → MCO; λ → ∞ → w → 0; casi nunca exactamente 0.
- Lasso (L1): J = ½‖y − Xw‖² + λΣ|wⱼ|; sin solución cerrada; pesos exactamente 0 → selección de variables.
- Elastic Net: λ₁‖w‖₁ + λ₂‖w‖².
- Ridge mejor con muchas variables correlacionadas; Lasso con pocas importantes. No penalizar w₀; estandarizar variables.
- Ejemplo Sxy = 7, Sxx = 5: Ridge w = 7/(5 + λ) (λ = 5 → 0.70); Lasso w = max(7 − λ, 0)/5 (λ = 5 → 0.40; λ = 8 → 0).

**Reglas aplicables a un producto de software**
- Estandarizar las variables antes de aplicar Ridge o Lasso y excluir el intercepto de la penalización.
- Usar Ridge (o Elastic Net) con variables correlacionadas y Lasso cuando se requiera seleccionar variables o interpretar.
- Exponer λ como hiperparámetro configurable y elegirlo por validación.

**Artefactos sugeridos**
- Tabla de pesos vs λ para Ridge y Lasso; tabla comparativa Ridge/Lasso.

## 04 - Regresión logística, verosimilitud y clasificación (fuente: conocimiento general)
**Conceptos clave**
- σ(z) = 1/(1 + e^(−z)) ∈ (0, 1), σ(0) = 0.5; P(y = 1|x) = σ(wᵀx); frontera wᵀx = 0; umbral 0.5 ajustable; odds = e^z.
- L(w) = Π pᵢ^yᵢ(1 − pᵢ)^(1−yᵢ); entropía cruzada J = −Σ[y ln p + (1 − y) ln(1 − p)]; ∇J = Xᵀ(p − y); w ← w − α·Xᵀ(p − y) (sin solución cerrada).
- Ejemplo z = x − 4: x = 3 → 0.269; x = 5 → 0.731; x = 7 → 0.953. Pérdidas: 0.31 (acierto), 1.31 (error seguro), 3.00 (p = 0.05 con y = 1).
- Métricas: exactitud (TP + TN)/total; precisión TP/(TP + FP); recall TP/(TP + FN); F1 = 2PR/(P + R). TP 40, FP 10, FN 20, TN 130 → 0.85, 0.80, 0.67, 0.73.
- Con clases desbalanceadas la exactitud engaña.

**Reglas aplicables a un producto de software**
- Reportar precisión, recall y F1 (no solo exactitud) para todo clasificador, en especial con clases desbalanceadas.
- Hacer el umbral de decisión configurable, con 0.5 como valor por defecto.
- Probar métricas con la matriz del curso (0.85 / 0.80 / 0.67 / 0.73).

**Artefactos sugeridos**
- Matriz de confusión y tabla de métricas; tabla de probabilidades por x; cálculo de pérdida.

## 05 - Máquinas de soporte vectorial (SVM) (fuente: conocimiento general)
**Conceptos clave**
- f(x) = wᵀx + b; ŷ = signo(f); margen = 2/‖w‖; min ½‖w‖² s.a. yᵢ(wᵀxᵢ + b) ≥ 1.
- Vectores de soporte: puntos con yᵢf(xᵢ) = 1; solo ellos definen el hiperplano; en la dual αᵢ > 0.
- Margen blando: min ½‖w‖² + CΣξᵢ; hinge ξ = max(0, 1 − y f(x)); ξ > 1 → mal clasificado. C grande → margen estrecho (sobreajuste); C pequeño → margen amplio (subajuste).
- Kernels: lineal xᵀz; polinomial (xᵀz + c)^d; RBF exp(−γ‖x − z‖²) (x = (0,0), z = (1,0), γ = 1 → 0.37).
- Ejemplo w = (1, 1), b = −3: (2, 2) y (1, 1) vectores de soporte; margen ≈ 1.414; distancia = |f|/‖w‖; (2, 0.5) con y = +1 → ξ = 1.5.

**Reglas aplicables a un producto de software**
- Tratar C (y γ en RBF) como hiperparámetros ajustados por validación, vigilando sobreajuste con C grande.
- Usar kernel lineal si los datos son linealmente separables y RBF/polinomial solo si no lo son.

**Artefactos sugeridos**
- Tabla de clasificación de puntos con f(x); cálculo de margen y holgura; tabla de kernels.

## 06 - Redes bayesianas e inferencia probabilística (fuente: conocimiento general)
**Conceptos clave**
- Bayes: P(A|B) = P(B|A)P(A)/P(B); probabilidad total; regla de la cadena.
- Red bayesiana: DAG + CPT por nodo; P(x₁..xₙ) = Π P(xᵢ|padres); independiente de no descendientes dados los padres; O(n·2^k) parámetros en vez de 2ⁿ.
- Estructuras: cadena y bifurcación (observar Y bloquea); colisionador (observar Y vuelve dependientes a X y Z: explaining away).
- Ejemplo robo/sismo/alarma: P(B) 0.01, P(E) 0.02, P(A|B,E) 0.95, P(A|B,¬E) 0.94, P(A|¬B,E) 0.29, P(A|¬B,¬E) 0.001 → P(A) = 0.016114; P(B|A) ≈ 0.583; P(B|A,E) ≈ 0.032.
- Inferencia por enumeración y normalización.

**Reglas aplicables a un producto de software**
- Modelar dependencias probabilísticas como grafo dirigido acíclico; validar que no haya ciclos.
- Asegurar que cada CPT sume 1 por cada combinación de padres.
- Probar la inferencia con el caso del curso (P(B|A) ≈ 0.583; P(B|A,E) ≈ 0.032).

**Artefactos sugeridos**
- Diagrama DAG con CPT; tabla de inferencia por enumeración.

## 07 - Redes neuronales, entropía cruzada y aprendizaje profundo (fuente: conocimiento general)
**Conceptos clave**
- Neurona: z = wᵀx + b, a = f(z); sin activación no lineal varias capas equivalen a una. MLP: a⁽ˡ⁾ = f(W⁽ˡ⁾a⁽ˡ⁻¹⁾ + b⁽ˡ⁾).
- Activaciones: sigmoide (0, 1) salida binaria; tanh (−1, 1); ReLU max(0, z) la más usada en ocultas (evita desvanecimiento del gradiente); softmax (suma 1) multiclase.
- Entropía H(p) = −Σ p log₂ p (moneda justa 1 bit; (0.9, 0.1) ≈ 0.469 bits); entropía cruzada H(p, q) = −Σ p log q; one-hot → −log q(correcta); H(p, q) ≥ H(p), diferencia = KL.
- Entrenamiento: forward → pérdida → retropropagación (regla de la cadena) → w ← w − α∂L/∂w → épocas con lotes/mini-lotes. Con σ + entropía cruzada ∂L/∂z = a − y.
- Ejemplo x = (2, 1), w = (1, −2), b = 0.5: z = 0.5, σ = 0.622, pérdida 0.474, gradiente (−0.756, −0.378), w nuevo (1.076, −1.962) con α = 0.1. Softmax de (2, 1, 0) = (0.665, 0.245, 0.090), pérdida 0.408.
- Deep learning: muchas capas; CNN (imágenes), RNN/LSTM/Transformers (secuencias); muchos datos y GPU; contra sobreajuste: dropout, L2, parada temprana; TensorFlow, PyTorch; SGD, Adam.

**Reglas aplicables a un producto de software**
- Usar softmax + entropía cruzada para salida multiclase y sigmoide + entropía cruzada binaria para salida binaria.
- Usar ReLU en capas ocultas por defecto.
- Aplicar al menos una técnica contra sobreajuste (dropout, L2 o parada temprana) en todo modelo profundo.

**Artefactos sugeridos**
- Cálculo de un paso de forward/backward; cálculo de softmax y pérdida; tabla de activaciones.

## 08 - Aprendizaje no supervisado: K-means y tipos de aprendizaje (fuente: conocimiento general)
**Conceptos clave**
- Tipos: supervisado (etiquetas; regresión, clasificación, SVM), no supervisado (estructura; K-means, reducción de dimensión), semisupervisado, por refuerzo (recompensa acumulada; Q-learning).
- K-means: elegir k e inicializar → asignar al centroide más cercano (euclidiana) → recalcular media → repetir hasta que no cambien asignaciones.
- Inercia J = ΣΣ‖x − μ_k‖²; no aumenta por iteración; converge a mínimo local.
- Ejemplo 1D 1, 2, 3, 10, 11, 12 → μ = 2 y 11, J = 4. Ejemplo 2D → μ₁ (1.5, 1), μ₂ (4.5, 3.5), J = 1.5.
- Elegir k: codo (J vs k), silueta; K-means++ para inicializar. Sensible a escala (normalizar) y atípicos; supone grupos esféricos; k fijo.

**Reglas aplicables a un producto de software**
- Normalizar variables antes de K-means y tratar valores atípicos.
- Inicializar con K-means++ y elegir k con método del codo o silueta, documentando la elección.
- Detener la iteración cuando las asignaciones no cambien.

**Artefactos sugeridos**
- Gráfica del codo (J vs k); traza de una iteración de K-means; tabla de tipos de aprendizaje.

## Aplicación al MVP
Todo el curso proviene de conocimiento general (sin diapositivas); verificar con el catedrático. Aplica si el MVP incluye funciones de IA/ML o búsqueda.
1. Evaluar todo clasificador con matriz de confusión, precisión, recall y F1, no solo exactitud (video 04).
2. Separar datos de validación para elegir hiperparámetros (grado polinomial, λ, C, γ, k) y no seleccionar por ajuste en entrenamiento (videos 02, 03, 05, 08).
3. Estandarizar/normalizar variables antes de regularizar o agrupar (videos 03 y 08).
4. Aplicar defensas contra sobreajuste: regularización L2/L1, dropout o parada temprana (videos 03 y 07).
5. Para rutas u optimización con costos, usar A* con heurística admisible o costo uniforme, no BFS (video 01).
6. Hacer configurable el umbral de decisión de clasificadores (por defecto 0.5) (video 04).
7. Elegir la función de salida y pérdida acorde al problema: sigmoide/entropía cruzada binaria, softmax/entropía cruzada multiclase (video 07).
8. Incluir pruebas unitarias con los casos numéricos del curso (regresión R² = 0.98, métricas 0.85/0.80/0.67, P(B|A) ≈ 0.583, K-means J = 4) (videos 02, 04, 06, 08).
