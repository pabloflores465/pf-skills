<!-- hash: ae5859c0b658 -->
# Circuitos eléctricos 1 — resumen

Todos los videos de este curso se basan en el programa y conocimiento general (sin diapositivas de clase). Las reglas «aplicables a software» solo valen si el producto calcula o simula circuitos; para un producto de software genérico no aplican.

## 01 - Análisis sistemático, mallas, nudos y transformación triángulo-estrella (fuente: conocimiento general)
**Conceptos clave**
- Ohm: V = I·R. KCL: suma de corrientes en un nudo = 0. KVL: suma de voltajes en una malla = 0.
- Potencia: P = V·I = I²·R = V²/R.
- Serie: R_total = R₁ + R₂ + …; paralelo: 1/R_total = 1/R₁ + 1/R₂ + …
- Divisor de voltaje V₁ = V·R₁/(R₁+R₂); divisor de corriente I₁ = I·R₂/(R₁+R₂).
- Mallas: corriente de malla horaria, KVL por malla, resistencias compartidas restan la corriente vecina, resolver sistema.
- Nudos: nudo de referencia (tierra), KCL por nudo, I = (V_nudo − V_vecino)/R; conviene con más mallas que nudos.
- Δ→Y: R_Y = producto de adyacentes / suma de las tres; Y→Δ: R_Δ = suma de productos de a dos / opuesta; iguales: R_Y = R_Δ/3 (Δ 10, 20, 30 Ω → Y 5, 3.33, 10 Ω).
- Ejemplo: 12 V, R₁ = 2 Ω, R₂ = 4 Ω compartida, R₃ = 6 Ω → 6I₁ − 4I₂ = 12, −4I₁ + 10I₂ = 0 → I₁ = 2.73 A, I₂ = 1.09 A; V_R₂ = 6.55 V; potencias 14.88 + 10.71 + 7.14 = 32.73 W = potencia de la fuente.

**Reglas aplicables al producto**
- No aplica a software genérico (contenido de análisis eléctrico).
- Si el producto resuelve circuitos: verificar cada solución con el balance de potencia (potencia entregada = suma de potencias disipadas) y con KCL/KVL.

**Artefactos**
- Sistema de ecuaciones de malla/nudo y su solución.
- Cálculo del balance de potencia.

## 02 - Circuitos de primer orden RL y RC, constante de tiempo y función escalón (fuente: conocimiento general)
**Conceptos clave**
- Condensador: i = C·dv/dt; el voltaje no cambia bruscamente; en CD estable = circuito abierto.
- Inductor: v = L·di/dt; la corriente no cambia bruscamente; en CD estable = cortocircuito.
- τ = R·C (RC); τ = L/R (RL).
- Natural: x(t) = x(0)·e^(−t/τ). Escalón: x(t) = x_final + (x_inicial − x_final)·e^(−t/τ).
- Carga RC: v(t) = V·(1 − e^(−t/τ)); RL: i(t) = (V/R)·(1 − e^(−t/τ)).
- Tabla: 1τ 63.2 % / 36.8 %; 2τ 86.5 % / 13.5 %; 3τ 95.0 % / 5.0 %; 5τ 99.3 % / 0.7 % (estado estable a 5τ).
- Ejemplo: R = 10 kΩ, C = 100 µF, 12 V → τ = 1 s, v(1 s) = 7.59 V, v(5 s) = 11.92 V; RL L = 0.5 H, R = 100 Ω → τ = 5 ms, i(∞) = 0.12 A, i(τ) = 75.9 mA.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto modela transitorios: considerar el estado estable alcanzado a 5τ (99.3 %).

**Artefactos**
- Cálculo de τ y de v(t)/i(t) en instantes dados.
- Gráfica de carga/descarga exponencial.

## 03 - Circuitos de segundo orden RLC, sobreamortiguado, subamortiguado y crítico (fuente: conocimiento general)
**Conceptos clave**
- RLC serie: α = R/(2L) (Np/s); ω₀ = 1/√(L·C) (rad/s); s² + 2α·s + ω₀² = 0; s = −α ± √(α² − ω₀²).
- α > ω₀ sobreamortiguado (dos exponenciales); α = ω₀ crítico ((A + B·t)·e^(−αt)); α < ω₀ subamortiguado (e^(−αt)·(A·cos ω_d t + B·sen ω_d t)), ω_d = √(ω₀² − α²).
- RLC paralelo: α = 1/(2RC), mismo ω₀.
- Analogía: masa ↔ L, amortiguador ↔ R, resorte ↔ 1/C; crítico = regreso más rápido sin oscilar.
- R crítica (serie) = 2·√(L/C). Ejemplo L = 0.1 H, C = 10 µF: ω₀ = 1000 rad/s, R crítica = 200 Ω; R = 40 Ω → ω_d = 979.8 rad/s (≈ 156 Hz); R = 400 Ω → raíces −268 y −3732 s⁻¹.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto clasifica respuestas RLC: decidir el tipo comparando α con ω₀.

**Artefactos**
- Cálculo de α, ω₀, ω_d, raíces y R crítica.
- Gráficas de las tres respuestas.

## 04 - Corriente alterna, fasores, impedancia y admitancia (fuente: conocimiento general)
**Conceptos clave**
- v(t) = V_m·cos(ωt + φ), ω = 2πf; fasor V = V_m∠φ (ej. 10·cos(1000t + 30°) → 10∠30° V, f = 159 Hz).
- R: V = R·I en fase; L: V = jωL·I, V adelanta 90°; C: V = I/(jωC), V atrasa 90° («ELI el ICE man»).
- Z = V/I = R + jX; X_L = ωL, X_C = 1/(ωC), X = X_L − X_C; Y = 1/Z = G + jB (siemens).
- V = Z·I; impedancias en serie se suman; admitancias en paralelo se suman.
- Ejemplo ω = 1000 rad/s, R = 30 Ω, L = 60 mH, C = 25 µF, V = 120∠0°: X_L = 60 Ω, X_C = 40 Ω, Z = 30 + j20 = 36.06∠33.69° Ω, I = 3.33∠−33.69° A, Y = 0.0231 − j0.0154 S; V_R = 99.8 V, V_L = 199.7 V, V_C = 133.1 V (inductivo).

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula CA: operar con números complejos (forma rectangular y polar) y reportar magnitud y ángulo.

**Artefactos**
- Cálculo de reactancias, impedancia, corriente y admitancia.
- Diagrama fasorial.

## 05 - Potencia en régimen sinusoidal, activa, reactiva y aparente (fuente: conocimiento general)
**Conceptos clave**
- P = V·I·cos φ = I²R (W); Q = V·I·sen φ = I²X (var); S = V·I = √(P² + Q²) (VA); S = V·I* = P + jQ (valores rms).
- fp = cos φ = P/S (0 a 1); atrasado si inductiva, adelantado si capacitiva.
- fp bajo → más corriente, más pérdidas y conductores mayores; se corrige con condensador en paralelo con Q_C = Q_carga para fp = 1; C = Q/(ω·V²).
- Ejemplo 120 V rms, Z = 30 + j20 Ω: I = 3.328 A, P = 332.3 W, Q = 221.5 var, S = 399.4 VA, fp = 0.832 atrasado, C = 15.4 µF a 1000 rad/s. Otra carga: P = 800 W, S = 1000 VA → Q = 600 var, fp = 0.8.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto calcula potencias: verificar S² = P² + Q² en cada resultado.

**Artefactos**
- Triángulo de potencias.
- Cálculo del condensador de corrección.

## 06 - Respuesta en frecuencia y resonancia RLC, factor de calidad (fuente: conocimiento general)
**Conceptos clave**
- Resonancia serie: X_L = X_C, Z = R mínima, I = V/R máxima, fp = 1; ω₀ = 1/√(LC), f₀ = ω₀/2π (no depende de R); bajo f₀ capacitivo, sobre f₀ inductivo.
- Q = ω₀L/R = 1/(ω₀RC); BW = ω₂ − ω₁ = ω₀/Q = R/L; media potencia: corriente al 70.7 % (−3 dB). Q alto → BW estrecho.
- Real vs ideal: corriente limitada a V/R; V_L = V_C = Q·V (sobretensión).
- Ejemplo R = 20 Ω, L = 0.1 H, C = 10 µF, 10 V: ω₀ = 1000 rad/s, f₀ = 159.2 Hz, Q = 5, BW = 200 rad/s (≈ 31.8 Hz), ω₁ ≈ 905, ω₂ ≈ 1105 rad/s, I = 0.5 A, V_L = V_C = 50 V.

**Reglas aplicables al producto**
- No aplica a software genérico.

**Artefactos**
- Curva de respuesta en frecuencia con ω₀ y ancho de banda.
- Cálculo de Q, BW y sobretensión.

## 07 - Cuadripolos, redes de dos puertos y parámetros h y F (fuente: conocimiento general)
**Conceptos clave**
- Cuadripolo: caja negra con puertos 1 y 2; variables V₁, I₁, V₂, I₂ (corrientes entrando).
- Recíproca: z₁₂ = z₂₁, y₁₂ = y₂₁, AD − BC = 1; simétrica: z₁₁ = z₂₂, A = D; con fuentes dependientes puede no ser recíproca.
- Parámetros: z (circuito abierto), y (cortocircuito), h (mixto; transistores), ABCD/F (cascada): V₁ = A·V₂ − B·I₂, I₁ = C·V₂ − D·I₂.
- Asociación: serie suma z; paralelo suma y; cascada multiplica ABCD en orden (entrada → salida); serie-paralelo suma h.
- Ejemplo: serie 20 Ω [1 20; 0 1] × paralelo 10 Ω [1 0; 0.1 1] = [3 20; 0.1 1]; AD − BC = 1; z₁₁ = 30 Ω, z₂₁ = 10 Ω, z₂₂ = 10 Ω; con R_L = 20 Ω, V₂/V₁ = 1/(A + B/R_L) = 0.25.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto combina cuadripolos: multiplicar matrices ABCD respetando el orden y comprobar AD − BC = 1 en redes pasivas recíprocas.

**Artefactos**
- Matrices ABCD y su producto.
- Conversión ABCD → z.

## 08 - Decibelios, desacople de impedancias y máxima transferencia de potencia (fuente: conocimiento general)
**Conceptos clave**
- dB potencia = 10·log₁₀(P₂/P₁); dB voltaje = 20·log₁₀(V₂/V₁) (misma impedancia); 1 Np = 8.686 dB; 1 dB = 0.115 Np.
- ×2: +3 dB (P) / +6 dB (V); ×10: +10 / +20; ×100: +20 / +40; ×½: −3 / −6.
- dBm = 10·log₁₀(P/1 mW): 1 mW = 0 dBm, 1 W = 30 dBm; dBW referido a 1 W.
- Máxima transferencia: R_L = R_th (CA: Z_L = Z_th conjugada); P_max = V_th²/(4R_th); rendimiento 50 %. Ejemplo 12 V, 4 Ω: R_L 2 Ω → 8 W (33 %), 4 Ω → 9 W (50 %), 8 Ω → 8 W (67 %), 16 Ω → 5.76 W (80 %).
- Adaptación: máxima potencia y sin reflexiones; sección L; Q = √(R_alta/R_baja − 1); 50 → 200 Ω: Q = 1.73, X_serie = 86.6 Ω, X_paralelo = 115.5 Ω; selectiva a una frecuencia.

**Reglas aplicables al producto**
- No aplica a software genérico.
- Si el producto convierte unidades: usar 10·log para potencia y 20·log para voltaje/corriente, y referir dBm a 1 mW.

**Artefactos**
- Tabla de valores de dB.
- Cálculo de máxima transferencia y de la red L.

## Aplicación al MVP
- El curso no aplica a un producto de software genérico: trata análisis de circuitos eléctricos (Kirchhoff, transitorios, fasores, potencia, resonancia, cuadripolos, dB), sin contenido sobre arquitectura, datos, seguridad ni procesos de software. Además, todo el curso proviene del programa y de conocimiento general, no de diapositivas de clase.
- Solo si el MVP es una herramienta de cálculo o simulación eléctrica, en orden de prioridad:
  1. Validar cada resultado con invariantes físicos como pruebas automáticas: balance de potencia, KCL/KVL y S² = P² + Q².
  2. Usar los casos resueltos del curso como casos de prueba con valores esperados (p. ej. I₁ = 2.73 A, τ = 1 s → 7.59 V, Z = 36.06∠33.69° Ω, P_max = 9 W).
  3. Manejar números complejos con salida en forma rectangular y polar.
  4. Clasificar respuestas RLC comparando α con ω₀ y declarar el estado estable a 5τ.
  5. Aplicar las fórmulas de dB correctas (10·log potencia, 20·log voltaje; dBm referido a 1 mW).
