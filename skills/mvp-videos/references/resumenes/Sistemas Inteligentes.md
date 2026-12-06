<!-- hash: 6e31ef9adc0f -->
# Sistemas Inteligentes — resumen

Todos los videos de este curso se armaron con el programa y conocimiento general, sin diapositivas de clase (ver INDICE.md).

## 01 - Sistemas inteligentes: clasificación y representación del conocimiento (fuente: conocimiento general)
**Conceptos clave**
- Un sistema inteligente aprende, razona, se adapta, maneja incertidumbre y resuelve problemas donde los métodos tradicionales no dan resultado en tiempo razonable.
- Tipos: simbólicos (reglas, sistemas expertos), conexionistas (redes neuronales, SVM), evolutivos (selección, cruce, mutación), difusos (verdad 0–1), híbridos (neuro-difuso).
- Representación: reglas de producción (IF–THEN), lógica proposicional y de primer orden, redes semánticas, marcos (frames) con herencia, ontologías. Buena representación: expresiva, inferible, eficiente, mantenible.
- Sistema basado en reglas: base de reglas + memoria de trabajo + motor de inferencia + módulo de explicación + interfaz.
- Encadenamiento hacia adelante (data-driven: monitoreo, diagnóstico) vs hacia atrás (goal-driven: verificar una conclusión, pregunta solo lo necesario).

**Reglas para el producto**
- Si el producto aplica reglas de negocio automáticas, separarlas en una base de reglas declarativa (IF–THEN) distinta del motor que las evalúa.
- Toda decisión automática basada en reglas incluye una explicación de qué reglas se dispararon.
- Usar encadenamiento hacia adelante para alertas/monitoreo y hacia atrás para validar una hipótesis concreta.

**Artefactos**
- Diagrama de arquitectura del sistema basado en reglas.
- Traza de inferencia (como el caso R1–R3 con hechos A, B, E → F).

## 02 - Máquinas de soporte vectorial (SVM) (fuente: conocimiento general)
**Conceptos clave**
- Primal: min ½‖w‖² s.a. yᵢ(wᵀxᵢ + b) ≥ 1; margen = 2/‖w‖.
- Dual: max Σαᵢ − ½ΣΣαᵢαⱼyᵢyⱼ(xᵢᵀxⱼ), αᵢ ≥ 0, Σαᵢyᵢ = 0; w = Σαᵢyᵢxᵢ; vectores de soporte con αᵢ > 0.
- Ejemplo 1D (x=1 → −1, x=3 → +1): w = 1, α = 0.5, b = −2, frontera x = 2, margen 2.
- Margen blando: min ½‖w‖² + CΣξᵢ (bisagra); C grande = margen estrecho/sobreajuste.
- Kernels: polinomial (xᵀz + c)^d; RBF exp(−γ‖x − z‖²), γ grande = frontera local. C, γ y kernel por validación cruzada (búsqueda en rejilla).
- Multiclase: OvR k clasificadores; OvO k(k−1)/2 con votación (k=4 → 4/6; k=5 → 5/10).

**Reglas para el producto**
- Hiperparámetros de cualquier modelo de clasificación (C, γ, kernel) elegidos por validación cruzada, no a mano.
- Documentar la estrategia multiclase usada y el número de clasificadores resultante.

**Artefactos**
- Tabla de búsqueda en rejilla con métricas de validación cruzada.
- Cálculo de número de clasificadores OvR/OvO.

## 03 - Máquina de Boltzmann y modelos basados en energía (fuente: conocimiento general)
**Conceptos clave**
- E(s) = −Σwᵢⱼsᵢsⱼ − Σbᵢsᵢ; P(s) = e^(−E/T)/Z, Z función de partición; P(sᵢ=1) = σ(ΔEᵢ/T).
- Temperatura (ΔE = 2): T→∞ → 0.5; T=2 → 0.731; T=1 → 0.881; T→0 → determinista. Recocido simulado: T alta y enfriar.
- Hopfield (determinista, memoria asociativa, mínimos locales) vs Boltzmann/RBM (estocásticas, visibles y ocultas; RBM bipartita sin conexiones intra-capa).
- RBM: E(v,h) = −aᵀv − bᵀh − vᵀWh; P(hⱼ=1|v) = σ(bⱼ + ΣvᵢWᵢⱼ); muestreo de Gibbs por bloques.
- CD-1: ΔW = ε(⟨vhᵀ⟩datos − ⟨v′h′ᵀ⟩recon); apilar RBM → DBN.

**Reglas para el producto**
- No aplica directamente a un producto de software general; solo si se implementan modelos generativos u optimización estocástica, documentar el parámetro de temperatura y su calendario de enfriamiento.

**Artefactos**
- Tabla de probabilidad de activación vs temperatura.
- Cálculo de Z y probabilidades conjuntas de una RBM pequeña.

## 04 - Entropía, entropía cruzada y correlación cruzada (fuente: conocimiento general)
**Conceptos clave**
- H(X) = −Σp log₂p (bits); 0 ≤ H ≤ log₂n; I(x) = −log₂p(x). Ejemplos: (0.5,0.25,0.25) = 1.5; uniforme de 4 = 2; moneda justa = 1; (0.9,0.1) ≈ 0.469.
- H(p,q) = −Σp log₂q; D_KL(p‖q) = H(p,q) − H(p) ≥ 0, = 0 solo si p = q, no simétrica.
- Pérdida de clasificación = entropía cruzada (−Σyₖ log qₖ); minimizarla ≡ minimizar KL ≡ máxima verosimilitud.
- Correlación cruzada r_xy[k] = Σx[n]y[n+k]; retardo = argmax; en CNN la "convolución" es correlación cruzada.

**Reglas para el producto**
- Si el producto incluye un clasificador, usar entropía cruzada como pérdida y reportar calibración (p. ej. KL entre distribución real y predicha).
- Para alinear señales o series con desfase, estimar el retardo con el pico de la correlación cruzada.

**Artefactos**
- Cálculo de H, H(p,q) y D_KL para validar la calibración de un modelo.
- Tabla de correlación por retardo.

## 05 - Redes recurrentes: predicción y generación de texto (fuente: conocimiento general)
**Conceptos clave**
- RNN: hₜ = tanh(Wₓxₜ + W_hhₜ₋₁ + b), pesos compartidos; BPTT.
- Gradiente se desvanece (0.8^50 ≈ 1.4·10⁻⁵) o explota (1.2^50 ≈ 9100). Soluciones: LSTM/GRU, recorte de gradiente, ReLU, residuales, transformers.
- LSTM: compuertas f, i, o; cₜ = fₜ⊙cₜ₋₁ + iₜ⊙gₜ; hₜ = oₜ⊙tanh(cₜ). GRU: 2 compuertas.
- Series de tiempo: ventana → siguiente, MSE. Texto: softmax por token, entropía cruzada, generación autoregresiva.
- Temperatura: pᵢ = exp(zᵢ/T)/Σexp(zⱼ/T); z=(2,1,0): T=0.5 → (0.867,0.117,0.016); T=1 → (0.665,0.245,0.090); T=2 → (0.506,0.307,0.186).

**Reglas para el producto**
- Si el producto genera texto, la temperatura es un parámetro configurable: baja para respuestas precisas, alta para contenido creativo.
- Modelos de pronóstico se entrenan con ventanas de valores pasados y se evalúan con MSE.
- Aplicar recorte de gradiente al entrenar modelos recurrentes.

**Artefactos**
- Cálculo paso a paso del estado oculto.
- Tabla de probabilidades por temperatura.

## 06 - Desempeño en IA: MLPerf, GPU y energía (fuente: conocimiento general)
**Conceptos clave**
- MLPerf (MLCommons): entrenamiento (time-to-train), inferencia (latencia, consultas/s), potencia (energía por tarea, eficiencia por W); reglas, modelos y datos fijos.
- CPU: pocos núcleos, latencia, lógica secuencial. GPU: miles de núcleos, paralelismo matricial, ancho de banda, tensor cores. TPU/NPU/ASIC.
- Métricas: throughput, latencia (ms), tiempo hasta precisión objetivo, eficiencia (muestras/s por W).
- Speedup S = T_base/T_nuevo; Amdahl S = 1/[(1 − p) + p/s]; E = P·t; η = rendimiento/P; costo = E·tarifa.
- Ejemplo: GPU 400 W·2 h = 0.8 kWh (0.12 USD) vs CPU 200 W·20 h = 4 kWh (0.60 USD) a 0.15 USD/kWh. Amdahl p = 0.9, s = 10 → 5.26×.

**Reglas para el producto**
- Toda funcionalidad de inferencia declara objetivos medibles de latencia (ms) y throughput (consultas/s).
- Comparar opciones de hardware/servicio por energía total (P × t) y costo por tarea, no por potencia instantánea.
- Antes de optimizar, estimar con Amdahl la ganancia máxima según la fracción acelerable.

**Artefactos**
- Tabla comparativa de hardware: potencia, tiempo, energía, costo, eficiencia por W.
- Cálculo de Amdahl de la optimización propuesta.

## 07 - Redes generativas adversarias (GAN) (fuente: conocimiento general)
**Conceptos clave**
- Generador G(z), z ~ N(0, I); discriminador D(x) ∈ (0,1).
- V(D,G) = E[ln D(x)] + E[ln(1 − D(G(z)))]; min_G max_D V; D* = p_data/(p_data + p_g); equilibrio D = ½, V = −ln 4 ≈ −1.386.
- Entrenamiento alternado (k pasos de D por 1 de G); pérdida no saturante −ln D(G(z)).
- Problemas: colapso de modo, inestabilidad, gradiente que se desvanece, evaluación (FID, Inception Score). Mejoras: WGAN, normalización espectral. Aplicaciones: StyleGAN, súper-resolución, aumento de datos, CycleGAN, cGAN.

**Reglas para el producto**
- Si se generan datos sintéticos (p. ej. aumento de datos), evaluar su calidad con una métrica declarada (FID) y vigilar colapso de modo (diversidad de muestras).

**Artefactos**
- Cálculo de V y D* para estados del entrenamiento.

## 08 - Transformers y aprendizaje por refuerzo (fuente: conocimiento general)
**Conceptos clave**
- Attention(Q,K,V) = softmax(QKᵀ/√d_k)·V; autoatención; multi-cabeza; codificación posicional sin/cos con 10000^(2i/d).
- Ejemplo d_k = 2: pesos (0.670, 0.330), salida (1.340, 1.320).
- BERT: solo encoder, bidireccional, MLM, comprensión. GPT: solo decoder, causal, siguiente token, generación. Original: encoder-decoder (traducción).
- MDP (S, A, P, R, γ); retorno G = Σγᵗrₜ (r=(1,1,1), γ=0.9 → 2.71); política π, V, Q.
- Bellman: Q* = R + γ max Q*(s′,a′). Q-learning: Q ← Q + α[r + γ max Q′ − Q] (off-policy, error TD). ε-greedy (ε = 0.1, 4 acciones → 0.925 / 0.025).

**Reglas para el producto**
- Elegir arquitectura según la tarea: encoder (tipo BERT) para clasificación/extracción; decoder (tipo GPT) para generación.
- Si el producto aprende de recompensas (p. ej. recomendaciones), incluir exploración explícita (ε configurable) y registrar recompensa acumulada.

**Artefactos**
- Cálculo de pesos de atención para un ejemplo pequeño.
- Tabla de actualización de Q y probabilidades ε-greedy.

## Aplicación al MVP
El curso es sobre fundamentos de IA (modelos, fórmulas y ejemplos numéricos), no sobre construir productos; aplica al MVP solo si este incluye funciones de IA o automatización de decisiones, y todo su contenido es de conocimiento general, no de diapositivas de clase. En ese caso:
1. Para decisiones automáticas basadas en reglas, mantener una base de reglas declarativa separada del motor, con explicación de qué reglas se dispararon.
2. Elegir el enfoque por tarea: reglas (simbólico) cuando el conocimiento es explícito; modelo aprendido (conexionista) cuando hay datos; encoder para clasificar/extraer, decoder para generar.
3. Declarar objetivos medibles de latencia (ms) y throughput (consultas/s) para cada endpoint de inferencia.
4. Comparar costo de cómputo por energía total y costo por tarea (E = P·t, costo = E·tarifa), y estimar con Amdahl antes de optimizar.
5. Hiperparámetros por validación cruzada, con pérdida de entropía cruzada para clasificadores y medición de calibración.
6. Exponer la temperatura de generación como parámetro configurable (baja = preciso, alta = creativo).
7. Si hay aprendizaje por recompensa, exploración ε configurable y registro de recompensa acumulada.
