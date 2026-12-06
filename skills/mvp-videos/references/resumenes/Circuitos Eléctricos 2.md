<!-- hash: 4b3def6c86a2 -->
# Circuitos Eléctricos 2 — resumen

Los videos 01, 05, 06, 07, 09, 10 y 12 se basan en el programa y conocimiento general (sin diapositivas de clase). Las reglas «aplicables a software» solo valen si el producto calcula, simula o mide sistemas eléctricos; para un producto de software genérico no aplican, salvo la lógica booleana del video 01.

## 01 - Lógica digital: mux, demux, flip-flops, contadores y mapas de Karnaugh (fuente: conocimiento general)
**Conceptos clave**
- MUX 2ⁿ:1: n líneas de selección eligen una de 2ⁿ entradas (4:1 usa 2; 8:1 usa 3). DEMUX 1:2ⁿ hace lo inverso.
- Flip-flops: SR Q⁺ = S + R'Q (S = R = 1 prohibido); D Q⁺ = D; JK Q⁺ = JQ' + K'Q (J = K = 1 conmuta); T Q⁺ = T ⊕ Q.
- Contadores: asíncrono (ripple) vs síncrono (mismo reloj, más rápido, sin retardos acumulados); 2ⁿ ≥ N (3 FF → módulo 8; 4 FF → módulo 16; módulo 10 → 4 FF).
- Tabla de verdad → filas con salida 1 → mintérminos → suma de productos (SOP) → Karnaugh.
- Karnaugh 4 variables en orden Gray 00, 01, 11, 10; grupos de 1, 2, 4, 8 o 16 celdas; bordes adyacentes. Ejemplo: mintérminos 0–3 y 8–11 → F = B'.

**Reglas aplicables al producto**
- Para condiciones booleanas con 3 o más variables, escribir la tabla de verdad completa y simplificar la expresión (SOP/Karnaugh) antes de codificarla.
- Probar cada combinación de entradas de la tabla de verdad (prueba exhaustiva de la condición).
- Excluir explícitamente las combinaciones prohibidas (análogo a S = R = 1).
- Para un contador de N estados, dimensionar n bits con 2ⁿ ≥ N.

**Artefactos**
- Tabla de verdad y mapa de Karnaugh.
- Prueba parametrizada con todas las combinaciones de entrada.

## 02 - Sistemas trifásicos: generador y conexiones Y y Δ
**Conceptos clave**
- Generador y carga en Y o Δ; carga balanceada o desbalanceada; secuencia positiva abc o negativa cba; neutro solo si hay estrella.
- Y (sec. +): Van = V∠0°, Vbn = V∠−120°, Vcn = V∠120°; suma = 0; V_LL = √3·V_LN (120 V → 208 V); I_L = I_F.
- Voltajes de línea con 120 V de fase: Vab = 208∠30°, Vbc = 208∠−90°, Vca = 208∠150°; en sec. + V_LN atrasa 30° a V_LL, en sec. − adelanta.
- Δ: V_L = V_F; I_L = √3·I_F (sec. +: I_L atrasa 30°); sin neutro.
- Caso: Y 120 V → Δ resistiva 30 Ω: V_LL = 208 V, I_F = 6.93 A, I_L = 12 A.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula trifásica: aplicar √3 según la conexión (Y en voltaje, Δ en corriente) y registrar la secuencia de fases.

**Artefactos**
- Diagrama fasorial de fase y de línea.
- Cálculo de V_L, I_F, I_L.

## 03 - Cargas trifásicas balanceadas, potencia y corrección del factor de potencia
**Conceptos clave**
- Balanceada en Y: impedancias iguales, I_N = 0, reducción a monofásico; Z_Y = Z_Δ/3 (30 Ω Δ → 10 Ω Y).
- P_T = 3·V_F·I_F·cos θ = √3·V_L·I_L·cos θ (W); Q_T = √3·V_L·I_L·sen θ (VAR); S_T = √3·V_L·I_L (VA); Fp = cos θ = P_T/S_T.
- Ejemplo Y, Z = 30∠45° Ω, V_L = 208 V: V_F = 120 V, I = 4 A, P por fase = 339.4 W, P_T ≈ 1019 W.
- Vatímetros: dos (W_T = W_A + W_C; 3 hilos; balanceada o no) o tres (uno por fase; 4 hilos).
- Corrección de Fp: Q_nuevo = P·tan θ_nuevo; Q_C = Q_ant − Q_nuevo; Q_C por fase = Q_C/3; X_C = V_F²/Q_C1; C = 1/(ω·X_C).
- Caso: 100 kW, Fp 0.8 → 0.95 en atraso: Q_ant = 75 kVAR, Q_nuevo ≈ 32.9 kVAR, Q_C ≈ 42.1 kVAR (≈ 14 kVAR por fase).

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto dimensiona corrección de Fp: seguir los 5 pasos y reportar Q_C total y por fase.

**Artefactos**
- Cálculo de potencia trifásica.
- Cálculo de capacitores de corrección.

## 04 - Cargas trifásicas desbalanceadas
**Conceptos clave**
- Desbalance: impedancias distintas, corrientes no iguales ni a 120°, I_N ≠ 0 en Y con neutro; resolver fase por fase; potencia total = suma de fases.
- Δ: I_AB = V_AB/Z_AB, etc.; líneas por Kirchhoff: I_A = I_AB − I_CA, I_B = I_BC − I_AB, I_C = I_CA − I_BC (no cumplen √3).
- Y 4 hilos: I_A = V_AN/Z_A …; I_N = I_A + I_B + I_C (fasorial); P_T, Q_T por fase; S_T = √(P² + Q²).
- Y 3 hilos: desplazamiento del neutro V_on = (V_AN·Y_A + V_BN·Y_B + V_CN·Y_C)/(Y_A + Y_B + Y_C); V_Ao = V_AN − V_on; I_A = V_Ao·Y_A; I_A + I_B + I_C = 0.
- Ejemplo 4 hilos, 120 V, 10/20/20 Ω: 12∠0°, 6∠−120°, 6∠120° A; I_N = 6∠0° A; P_T = 2880 W. Caso 3 hilos: V_on = 30∠0° V, V_Ao = 90 V, I_A = 9 A.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula cargas desbalanceadas: resolver fase por fase y verificar I_A + I_B + I_C = 0 en sistemas de 3 hilos.

**Artefactos**
- Tabla fase / Z / I / P.
- Cálculo del desplazamiento del neutro.

## 05 - Transitorios de primer orden: circuitos RL y RC (fuente: conocimiento general)
**Conceptos clave**
- Capacitor: w_C = ½Cv², v_C no salta, i_C = C·dv/dt, abierto en DC estable. Inductor: w_L = ½Li², i_L no salta, v_L = L·di/dt, corto en DC estable.
- τ_RC = R·C; τ_RL = L/R; estable a ≈ 5τ (99.3 %); a 1τ, 63.2 % del cambio.
- x(t) = x(∞) + [x(0⁺) − x(∞)]·e^(−t/τ) = forzada + natural.
- Método: condición inicial, valor final, τ con R equivalente, escribir x(t), derivar demás variables.
- Ejemplo RC 12 V, 2 kΩ, 100 µF: τ = 0.2 s; 7.58 V (1τ), 11.40 V (3τ), 11.92 V (5τ). Caso RL 20 V, 10 Ω, 0.5 H: τ = 0.05 s, i(t) = 2(1 − e^(−20t)) A, i(τ) ≈ 1.26 A, estable a ≈ 0.25 s.

**Reglas aplicables al producto**
- No aplica a software genérico.

**Artefactos**
- Cálculo de τ y tabla de v_C(t)/i_L(t).
- Gráfica de la respuesta completa.

## 06 - Circuitos RLC de segundo orden (fuente: conocimiento general)
**Conceptos clave**
- Dos elementos de energía (L y C), ecuación de segundo orden, dos condiciones iniciales v_C(0⁺) e i_L(0⁺); dualidad serie ↔ paralelo.
- Serie: s² + (R/L)s + 1/(LC) = 0; α = R/(2L) (paralelo: 1/(2RC)); ω₀ = 1/√(LC); s = −α ± √(α² − ω₀²).
- α > ω₀ sobreamortiguada (A₁e^(s₁t) + A₂e^(s₂t)); α = ω₀ crítica ((A₁ + A₂t)e^(−αt)); α < ω₀ subamortiguada (oscila, ω_d = √(ω₀² − α²)).
- Caso R = 40 Ω, L = 0.1 H, C = 1 mF: α = 200 s⁻¹, ω₀ = 100 rad/s, sobreamortiguada, s₁ ≈ −26.8, s₂ ≈ −373.2; R crítica = 2√(L/C) = 20 Ω.

**Reglas aplicables al producto**
- No aplica a software genérico.

**Artefactos**
- Cálculo de α, ω₀, raíces y R crítica.

## 07 - Transformada de Laplace y el circuito transformado (fuente: conocimiento general)
**Conceptos clave**
- F(s) = ∫₀^∞ f(t)·e^(−st) dt, s = σ + jω; L{f′} = sF(s) − f(0); L{∫f} = F(s)/s; lineal.
- Pares: δ → 1; u → 1/s; t → 1/s²; e^(−at) → 1/(s + a); sen ωt → ω/(s² + ω²); cos ωt → s/(s² + ω²).
- Circuito en s: R → R; L → sL con fuente L·i(0) en serie; C → 1/(sC) con fuente v(0)/s en serie.
- Método: condiciones iniciales → circuito en s → Kirchhoff (álgebra) → fracciones parciales → inversa.
- Caso RL 10 Ω, 0.5 H, 20 V: I(s) = 40/[s(s + 20)] = 2/s − 2/(s + 20) → i(t) = 2(1 − e^(−20t)) A (coincide con el método clásico, τ = 0.05 s).

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto resuelve con Laplace: validar contra el método clásico en un caso conocido (p. ej. el RL de τ = 0.05 s).

**Artefactos**
- Tabla de pares de transformadas.
- Desarrollo en fracciones parciales.

## 08 - Función de transferencia, polos, ceros y estabilidad
**Conceptos clave**
- H(s) = Y(s)/X(s) con condiciones iniciales cero = K(s − z₁)…/(s − p₁)…; h(t) = L⁻¹{H(s)}.
- Ceros: raíces de N(s), no definen estabilidad. Polos: raíces de D(s), definen respuesta libre y estabilidad; orden = grado de D(s).
- Respuesta por polo: real negativo decae; complejo con Re < 0 oscila y decae; origen constante (marginal); imaginario puro oscila sin decaer; semiplano derecho crece (inestable).
- Estable: todos los polos con Re < 0; marginal: simples en jω y ninguno a la derecha; inestable: alguno a la derecha o repetidos en jω.
- Ejemplos: (s + 2)/[(s + 1)(s − 3)] inestable; 10(s + 3)/[(s + 1)(s² + 2s + 5)]: orden 3, cero −3, polos −1 y −1 ± 2j, estable, H(0) = 6.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto analiza sistemas: declarar estable solo si todos los polos tienen Re < 0; un solo polo en el semiplano derecho = inestable.

**Artefactos**
- Diagrama de polos y ceros.
- Cálculo de H(0) y clasificación de estabilidad.

## 09 - Diagramas de Bode y filtros pasivos (fuente: conocimiento general)
**Conceptos clave**
- H(jω) = |H|∠φ; |H|_dB = 20·log₁₀|H|; eje en décadas.
- Corte: |H| = |H|_max/√2 (−3 dB); RC: ω_c = 1/(RC); RL: ω_c = R/L.
- Bode asintótico: polo −20 dB/década y fase 0° → −90° (−45° en ω_c); cero +20 dB/década y 0° → +90°; constante 20 log K; polo en el origen −20 dB/década y −90°; pendientes se suman.
- Filtros pasivos (solo R, L, C, no amplifican): pasabajas (salida en C), pasaaltas (salida en R con C en serie), pasabanda (RLC serie, salida en R), rechazabanda (salida en L + C).
- Pasabajas RC H = 1/(1 + sRC); pasaaltas H = sRC/(1 + sRC); pasabanda: ω₀ = 1/√(LC), Q = ω₀L/R, BW = R/L, Q = ω₀/BW.
- Caso R = 1 kΩ, C = 1 µF: ω_c = 1000 rad/s, f_c ≈ 159 Hz; a 10 000 rad/s |H| ≈ 0.0995 (≈ −20 dB), fase ≈ −84.3°.

**Reglas aplicables al producto**
- No aplica a software genérico.

**Artefactos**
- Diagrama de Bode (magnitud y fase).
- Cálculo de ω_c y respuesta a una frecuencia dada.

## 10 - Redes de dos puertos: parámetros z y y (fuente: conocimiento general)
**Conceptos clave**
- Dos puertos: V₁, I₁, V₂, I₂ (corrientes entrando); parámetros z, y, h y ABCD.
- z: V₁ = z₁₁I₁ + z₁₂I₂, V₂ = z₂₁I₁ + z₂₂I₂; se miden con el puerto opuesto abierto (I = 0).
- y: I₁ = y₁₁V₁ + y₁₂V₂, I₂ = y₂₁V₁ + y₂₂V₂; se miden con el puerto opuesto en corto (V = 0); [y] = [z]⁻¹.
- Recíproca: z₁₂ = z₂₁ (sin fuentes dependientes); simétrica: z₁₁ = z₂₂. Pueden no existir z o y.
- Caso red T (2, 3, 4 Ω): z₁₁ = 6 Ω, z₂₂ = 7 Ω, z₁₂ = z₂₁ = 4 Ω, det = 26; y₁₁ = 0.269 S, y₂₂ = 0.231 S, y₁₂ = y₂₁ = −0.154 S.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto convierte z ↔ y: obtener [y] como inversa de [z] y manejar el caso en que no existe (determinante cero).

**Artefactos**
- Matrices z y y de la red.

## 11 - Amplificadores operacionales
**Conceptos clave**
- Ideal vs real: ganancia ∞ vs ≈ 200 000; Z_in ∞ vs ≈ 10¹² Ω (FET); Z_out 0 vs baja (máx. 5–25 mA); BW ∞ vs pocos MHz. Entradas inversora (−) y no inversora (+).
- Sin realimentación V_out = A(V⁺ − V⁻) satura; realimentación negativa estabiliza; positiva lleva a los rieles.
- Reglas de oro: entradas sin corriente; V⁺ = V⁻.
- Inversor −(R₂/R₁)·V_in (tierra virtual); no inversor (1 + R₂/R₁)·V_in (seguidor = 1); sumador −R_f(V₁/R₁ + V₂/R₂); restador (R₂/R₁)(V⁺ − V⁻); integrador −(1/RC)∫V_in dt (pasabajas); diferenciador −RC·dV_in/dt (pasaaltas, amplifica ruido).
- Método: verificar realimentación negativa, V⁺ = V⁻, I = 0, nodos en entrada inversora, despejar y revisar saturación ±V_cc.
- Caso R₁ = 2 kΩ, R₂ = 10 kΩ, ±12 V: ganancia −5; 0.5 V → −2.5 V; 3 V → −15 V calculado pero satura en ≈ −12 V; no inversor ×6 → +3 V.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula salidas de op-amp: recortar el resultado a ±V_cc (saturación) en lugar de devolver el valor lineal.

**Artefactos**
- Cálculo de ganancia y salida con verificación de saturación.

## 12 - Series y transformada de Fourier, armónicos y THD (fuente: conocimiento general)
**Conceptos clave**
- Serie: f(t) = a₀ + Σ[aₙ cos(nω₀t) + bₙ sen(nω₀t)], ω₀ = 2π/T, a₀ = promedio; forma cₙ cos(nω₀t + φₙ), cₙ = √(aₙ² + bₙ²), φₙ = −arctan(bₙ/aₙ); aₙ, bₙ = (2/T)∫ sobre un período.
- Simetrías: par → solo cosenos y a₀; impar → solo senos; media onda → solo armónicos impares.
- Onda cuadrada amplitud A: armónicos impares 4A/(nπ); A = 10 V: 12.73, 4.24, 2.55, 1.82 V (n = 1, 3, 5, 7).
- V_rms = √(a₀² + Σcₙ²/2); THD = √(V₂² + V₃² + …)/V₁ (senoide pura 0 %); respuesta por superposición con Z(jnω₀).
- Serie (periódica, espectro discreto) vs transformada F(ω) = ∫f(t)e^(−jωt) dt (no periódica, continuo, límite T → ∞).
- Caso: THD con armónicos 1, 3, 5, 7 ≈ 5.27/12.73 ≈ 41 % (infinitos armónicos ≈ 48 %).

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula THD: indicar cuántos armónicos se incluyeron, porque el resultado cambia (41 % con 4 términos vs ≈ 48 % con infinitos).

**Artefactos**
- Tabla de armónicos y espectro.
- Cálculo de V_rms y THD.

## Aplicación al MVP
- El curso no aplica a un producto de software genérico: trata trifásica, transitorios, Laplace, estabilidad, filtros, cuadripolos, op-amps y Fourier, sin contenido de arquitectura, datos, seguridad ni procesos de software. La única parte transferible es la lógica booleana del video 01.
- En orden de prioridad:
  1. (Cualquier MVP) Para reglas de negocio con varias condiciones booleanas, escribir la tabla de verdad, simplificarla (SOP/Karnaugh) y cubrir todas las combinaciones con una prueba parametrizada.
  2. (Cualquier MVP) Excluir y probar las combinaciones de entrada prohibidas o inválidas.
  3. (Solo MVP de cálculo eléctrico) Usar los casos resueltos como pruebas con valores esperados (p. ej. 120 V → 208 V, Q_C ≈ 42.1 kVAR, V_on = 30 V, H(0) = 6, THD ≈ 41 %).
  4. (Solo MVP de cálculo eléctrico) Verificar invariantes: suma de corrientes = 0 en 3 hilos, S² = P² + Q², estabilidad solo con todos los polos en Re < 0.
  5. (Solo MVP de cálculo eléctrico) Modelar límites físicos: saturación del op-amp en ±V_cc y número de armónicos usado en el THD.
