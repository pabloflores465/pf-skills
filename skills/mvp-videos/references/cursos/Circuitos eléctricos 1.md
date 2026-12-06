# Circuitos eléctricos 1

Videos: 8. Nombre en las specs: Circuitos eléctricos 1.

## 01 - Análisis sistemático, mallas, nudos y transformación triángulo-estrella
*Spec:* `specs/Circuitos eléctricos 1 - 01 - Análisis sistemático, mallas, nudos y transformación triángulo-estrella.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Análisis sistemático: mallas, nudos y transformación triángulo-estrella
*Leyes de Kirchhoff, método de mallas, método de nudos y Δ–Y*
<sub>Circuitos eléctricos 1 · Tema 1</sub>
> Narración: En este video repasamos las leyes de Kirchhoff, el método de las mallas, el método de los nudos y la transformación triángulo estrella.

### Leyes fundamentales
**Ley de Ohm y Kirchhoff**
- **Ohm**: V = I · R
- **KCL** (corrientes): la suma de corrientes en un nudo es **cero**
- **KVL** (voltajes): la suma de voltajes en una malla es **cero**
- Potencia: P = V · I = I² · R = V² / R
**Serie y paralelo**
- **Serie**: la misma corriente · R total = R₁ + R₂ + …
- **Paralelo**: el mismo voltaje · 1/R total = 1/R₁ + 1/R₂ + …
- **Divisor de voltaje**: V₁ = V · R₁ / (R₁ + R₂)
- **Divisor de corriente**: I₁ = I · R₂ / (R₁ + R₂)
> Narración: La ley de Ohm dice que el voltaje es corriente por resistencia. La ley de corrientes de Kirchhoff dice que la suma de corrientes en un nudo es cero, y la de voltajes, que la suma de voltajes en una malla es cero. La potencia es voltaje por corriente, o corriente al cuadrado por resistencia. En serie, la corriente es la misma y las resistencias se suman. En paralelo, el voltaje es el mismo y se suman los inversos. El divisor de voltaje reparte el voltaje en proporción a la resistencia, y el divisor de corriente, en proporción inversa.

### Método de mallas
1. **Identificar las **mallas** y asignar una corriente de malla (sentido horario)**
2. **Escribir **KVL** en cada malla**
3. **Las resistencias compartidas restan la corriente de la malla vecina**
4. **Resolver el **sistema de ecuaciones****
5. **Obtener voltajes, corrientes de rama y **potencias****
> Narración: En el método de mallas: primero, identificar las mallas y asignar una corriente de malla en sentido horario. Segundo, escribir la ley de voltajes en cada malla. Tercero, recordar que las resistencias compartidas restan la corriente de la malla vecina. Cuarto, resolver el sistema de ecuaciones. Y quinto, obtener voltajes, corrientes de rama y potencias.

### Ejemplo de mallas
- Datos: `Fuente 12 V · R₁ = 2 Ω · R₂ = 4 Ω (compartida) · R₃ = 6 Ω` — dos mallas; la segunda sin fuente
- Ecuaciones: `6·I₁ − 4·I₂ = 12 · −4·I₁ + 10·I₂ = 0` — (R₁ + R₂) y (R₂ + R₃) en la diagonal
- Solución: `I₁ = 2.73 A · I₂ = 1.09 A` — potencia de la fuente: 12 × 2.73 = 32.7 W
> Narración: Con una fuente de doce voltios, R uno de dos ohmios, R dos compartida de cuatro y R tres de seis. Las ecuaciones: seis I uno menos cuatro I dos igual a doce, y menos cuatro I uno más diez I dos igual a cero. Resolviendo, I uno es dos punto setenta y tres amperios e I dos, uno punto cero nueve. La fuente entrega treinta y dos punto siete vatios, igual a la suma de potencias de las tres resistencias.

### Método de nudos y transformación triángulo-estrella
**Método de nudos**
- Elegir un nudo de **referencia** (tierra)
- Escribir **KCL** en cada nudo restante
- Corrientes = (V nudo − V vecino) / R
- Resolver para los **voltajes de nudo**
- Conviene cuando hay **más mallas que nudos**
**Triángulo-estrella (Δ–Y)**
- Δ → Y: **R_Y = producto de las dos adyacentes / suma de las tres**
- Y → Δ: **R_Δ = (suma de productos de a dos) / resistencia opuesta**
- Si las tres son iguales: **R_Y = R_Δ / 3**
- Ej.: Δ de 10, 20 y 30 Ω → Y de **5, 3.33 y 10 Ω**
> Narración: En el método de nudos se elige un nudo de referencia, o tierra, se escribe la ley de corrientes en cada nudo restante, con corrientes iguales a la diferencia de voltajes entre la resistencia, y se resuelve para los voltajes de nudo. Conviene cuando hay más mallas que nudos. En la transformación triángulo estrella, cada resistencia de la estrella es el producto de las dos adyacentes de la delta, dividido entre la suma de las tres. Si las tres son iguales, la resistencia de la estrella es un tercio de la de la delta. Por ejemplo, una delta de diez, veinte y treinta ohmios da una estrella de cinco, tres punto treinta y tres y diez ohmios.

### Quiz: La ley de voltajes de Kirchhoff (KVL) establece que, en una malla, la suma de voltajes es:
- a) Igual a la corriente
- b) Igual a la potencia
- c) Cero
- d) Infinita
**Correcta: c** — Es conservación de energía en un lazo cerrado.

### Quiz: Una delta con tres resistencias de 30 Ω equivale a una estrella con:
- a) 10 Ω cada una
- b) 90 Ω cada una
- c) 15 Ω cada una
- d) 30 Ω cada una
**Correcta: a** — R_Y = R_Δ / 3 = 10 Ω.

### Quiz: El método de nudos aplica principalmente la ley de:
- a) Voltajes de Kirchhoff
- b) Corrientes de Kirchhoff
- c) Faraday
- d) Lenz
**Correcta: b** — Se escribe KCL en cada nudo.

### Caso práctico
**Enunciado:** Circuito de dos mallas: fuente de 12 V, R₁ = 2 Ω, R₂ = 4 Ω compartida y R₃ = 6 Ω. (a) Escribe las ecuaciones de malla. (b) Halla I₁ e I₂. (c) ¿Qué voltaje cae en R₂? (d) Comprueba el balance de potencia.
**Solución:**
- Malla 1: **6·I₁ − 4·I₂ = 12** · Malla 2: **−4·I₁ + 10·I₂ = 0**
- De la segunda: I₂ = 0.4·I₁ → 4.4·I₁ = 12 → **I₁ = 2.73 A**, **I₂ = 1.09 A**
- V en R₂ = 4 × (I₁ − I₂) = 4 × 1.64 = **6.55 V**
- Potencias: R₁ = **14.88 W**, R₂ = **10.71 W**, R₃ = **7.14 W** → total **32.73 W**
- La fuente entrega 12 × 2.73 = **32.73 W**: el balance **cuadra**

### Resumen para el examen
- **KCL**: corrientes en un nudo = 0 · **KVL**: voltajes en una malla = 0
- **Mallas**: KVL por malla; compartidas restan
- **Nudos**: KCL por nudo con referencia
- **Δ → Y**: producto de adyacentes / suma
- Igual valor: **R_Y = R_Δ / 3**
> Narración: Para llevar al examen: la ley de corrientes dice que en un nudo la suma es cero, y la de voltajes, que en una malla la suma es cero. Mallas aplica voltajes por malla, y las resistencias compartidas restan. Nudos aplica corrientes por nudo con un nudo de referencia. De delta a estrella, producto de adyacentes entre la suma. Y si son iguales, la estrella es la delta entre tres.

## 02 - Circuitos de primer orden RL y RC, constante de tiempo y función escalón
*Spec:* `specs/Circuitos eléctricos 1 - 02 - Circuitos de primer orden RL y RC, constante de tiempo y función escalón.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Circuitos de primer orden RL y RC
*Constante de tiempo, respuesta natural y respuesta al escalón*
<sub>Circuitos eléctricos 1 · Tema 2</sub>
> Narración: En este video vemos los circuitos de primer orden R L y R C: la constante de tiempo, la respuesta natural, la respuesta al escalón unitario y la respuesta natural más forzada.

### Elementos que almacenan energía
**Condensador (C)**
- Almacena energía en un **campo eléctrico**
- i = C · dv/dt
- El **voltaje no puede cambiar bruscamente**
- En CD estable se comporta como un **circuito abierto**
**Inductor (L)**
- Almacena energía en un **campo magnético**
- v = L · di/dt
- La **corriente no puede cambiar bruscamente**
- En CD estable se comporta como un **cortocircuito**
> Narración: El condensador almacena energía en un campo eléctrico. Su corriente es C por la derivada del voltaje, el voltaje no puede cambiar bruscamente, y en corriente directa estable se comporta como un circuito abierto. El inductor almacena energía en un campo magnético. Su voltaje es L por la derivada de la corriente, la corriente no puede cambiar bruscamente, y en corriente directa estable se comporta como un cortocircuito.

### Constante de tiempo y respuesta natural
- Constante de tiempo: `τ = R · C (circuito RC) · τ = L / R (circuito RL)` — en segundos
- Respuesta natural (sin fuente): `x(t) = x(0) · e^(−t / τ)` — decae al 36.8 % en t = τ
- Regla práctica: `a 5τ el circuito alcanza el estado estable` — 99.3 % del cambio completado
> Narración: La constante de tiempo es R por C en un circuito R C, y L entre R en un circuito R L. La respuesta natural, sin fuente, es el valor inicial por e a la menos t entre tau: decae al treinta y seis punto ocho por ciento en t igual a tau. Como regla práctica, a cinco tau el circuito alcanza el estado estable, con noventa y nueve punto tres por ciento del cambio completado.

### Respuesta al escalón unitario
- Forma general: `x(t) = x_final + (x_inicial − x_final) · e^(−t / τ)` — respuesta natural + respuesta forzada
- Carga de un RC desde 0: `v(t) = V · (1 − e^(−t / τ))` — tiende a V
- Corriente de un RL desde 0: `i(t) = (V / R) · (1 − e^(−t / τ))` — tiende a V / R
> Narración: La forma general de la respuesta al escalón es el valor final más la diferencia entre el inicial y el final, por e a la menos t entre tau. Es la suma de la respuesta natural y la forzada. En la carga de un R C desde cero, el voltaje es V por uno menos e a la menos t entre tau, y tiende a V. En un R L, la corriente es V entre R por uno menos e a la menos t entre tau, y tiende a V entre R.

### Valores clave de la exponencial
| Tiempo | Carga (% del final) | Descarga (% del inicial) |
|---|---|---|
| **1 τ** | 63.2 % | 36.8 % |
| **2 τ** | 86.5 % | 13.5 % |
| **3 τ** | 95.0 % | 5.0 % |
| **5 τ** | 99.3 % | 0.7 % |

*Nota:* Ejemplo: RC con τ = 1 s y 12 V → a 1 τ: 7.59 V · a 5 τ: 11.92 V
> Narración: Valores clave de la exponencial. En un tau, la carga llega al sesenta y tres punto dos por ciento y la descarga cae al treinta y seis punto ocho. En dos tau, ochenta y seis punto cinco y trece punto cinco. En tres tau, noventa y cinco y cinco. Y en cinco tau, noventa y nueve punto tres y cero punto siete. Por ejemplo, un R C con tau de un segundo y doce voltios llega a siete punto cincuenta y nueve voltios en un tau, y a once punto noventa y dos en cinco tau.

### Quiz: La constante de tiempo de un circuito RL es:
- a) R · L
- b) R / L
- c) L / R
- d) L · C
**Correcta: c** — τ = L / R; en un RC es τ = R · C.

### Quiz: Tras un tiempo igual a τ, un condensador que se carga alcanza aproximadamente:
- a) 63 % del voltaje final
- b) 37 % del voltaje final
- c) 100 % del voltaje final
- d) 10 % del voltaje final
**Correcta: a** — 1 − e⁻¹ = 0.632.

### Quiz: En un inductor, no puede cambiar bruscamente:
- a) El voltaje
- b) La resistencia
- c) La capacitancia
- d) La corriente
**Correcta: d** — Un cambio brusco de corriente implicaría voltaje infinito.

### Caso práctico
**Enunciado:** RC con R = 10 kΩ, C = 100 µF y fuente de 12 V (condensador inicialmente descargado). (a) Calcula τ. (b) ¿Cuánto vale v(t) a 1 s y a 5 s? (c) En un RL con L = 0.5 H y R = 100 Ω, calcula τ y la corriente final con 12 V. (d) ¿Cuánto vale i(t) en t = τ?
**Solución:**
- τ = R·C = 10 000 × 100×10⁻⁶ = **1 s**
- v(1 s) = 12 · (1 − e⁻¹) = **7.59 V** · v(5 s) = 12 · (1 − e⁻⁵) = **11.92 V**
- RL: τ = L / R = 0.5 / 100 = **5 ms** · i(∞) = 12 / 100 = **0.12 A**
- i(τ) = 0.12 · (1 − e⁻¹) = **75.9 mA**
- A 5τ (25 ms) la corriente ya alcanza el **99.3 %** de 0.12 A

### Resumen para el examen
- **τ = RC** · **τ = L / R**
- Natural: **x(0) · e^(−t/τ)**
- Escalón: **x_f + (x_0 − x_f) · e^(−t/τ)**
- **1 τ**: 63.2 % · **5 τ**: estado estable
- **C**: voltaje continuo · **L**: corriente continua
> Narración: Para llevar al examen: tau es R por C, o L entre R. La respuesta natural es el valor inicial por e a la menos t entre tau. La del escalón es el valor final más la diferencia por e a la menos t entre tau. En un tau se llega al sesenta y tres punto dos por ciento, y a cinco tau, al estado estable. El condensador mantiene continuo el voltaje y el inductor, la corriente.

## 03 - Circuitos de segundo orden RLC, sobreamortiguado, subamortiguado y crítico
*Spec:* `specs/Circuitos eléctricos 1 - 03 - Circuitos de segundo orden RLC, sobreamortiguado, subamortiguado y crítico.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Circuitos de segundo orden RLC
*Sobreamortiguado, críticamente amortiguado y subamortiguado*
<sub>Circuitos eléctricos 1 · Tema 3</sub>
> Narración: En este video vemos los circuitos de segundo orden R L C: la ecuación característica, el coeficiente de amortiguamiento, la frecuencia natural y los tres tipos de respuesta, con su analogía con el movimiento amortiguado.

### Parámetros del RLC serie
- Coeficiente de amortiguamiento: `α = R / (2L)` — en nepers por segundo
- Frecuencia natural no amortiguada: `ω₀ = 1 / √(L·C)` — en radianes por segundo
- Ecuación característica: `s² + 2α·s + ω₀² = 0` — raíces: s = −α ± √(α² − ω₀²)
> Narración: En un R L C serie, el coeficiente de amortiguamiento alfa es R entre dos L. La frecuencia natural no amortiguada omega cero es uno entre la raíz de L por C. La ecuación característica es s al cuadrado más dos alfa s más omega cero al cuadrado, igual a cero, y sus raíces son menos alfa más o menos la raíz de alfa cuadrado menos omega cero cuadrado.

### Tipos de respuesta natural
| Caso | Condición | Raíces | Forma de la respuesta |
|---|---|---|---|
| **Sobreamortiguado** | α > ω₀ | Reales distintas | Suma de dos exponenciales decrecientes |
| **Crítico** | α = ω₀ | Real doble | (A + B·t)·e^(−α·t) |
| **Subamortiguado** | α < ω₀ | Complejas conjugadas | e^(−α·t)·(A·cos ω_d·t + B·sen ω_d·t) |

*Nota:* ω_d = √(ω₀² − α²) es la frecuencia de oscilación amortiguada
> Narración: Los tipos de respuesta natural. Sobreamortiguado: alfa mayor que omega cero; raíces reales distintas; suma de dos exponenciales decrecientes. Crítico: alfa igual a omega cero; una raíz real doble; la respuesta es A más B t, por e a la menos alfa t. Y subamortiguado: alfa menor que omega cero; raíces complejas conjugadas; la respuesta oscila con e a la menos alfa t por coseno y seno de omega d t, donde omega d es la raíz de omega cero cuadrado menos alfa cuadrado.

### Analogía mecánica y circuito paralelo
**Analogía con el movimiento amortiguado**
- **Masa** ↔ inductancia **L**
- **Amortiguador** ↔ resistencia **R**
- **Resorte** ↔ inverso de la capacitancia (**1/C**)
- Subamortiguado = **oscilación que se apaga**; sobreamortiguado = **regreso lento sin oscilar**
**RLC paralelo (comparación)**
- α = **1 / (2·R·C)**
- ω₀ = **1 / √(L·C)** (igual que en serie)
- Mismas **tres condiciones** (α frente a ω₀)
- El **amortiguamiento crítico** da el regreso **más rápido sin oscilar**
> Narración: La analogía con el movimiento amortiguado: la masa corresponde a la inductancia, el amortiguador a la resistencia, y el resorte al inverso de la capacitancia. Subamortiguado es una oscilación que se apaga; sobreamortiguado, un regreso lento sin oscilar. En un R L C paralelo, alfa es uno entre dos R C, y omega cero es igual que en serie. Las tres condiciones son las mismas, alfa frente a omega cero. El amortiguamiento crítico da el regreso más rápido sin oscilar.

### Ejemplo numérico con L y C
- Frecuencia natural: `ω₀ = 1 / √(0.1 × 10×10⁻⁶) = 1000 rad/s` — R crítica = 2·√(L/C) = 200 Ω
- R = 40 Ω → subamortiguado: `α = 200 < 1000 · ω_d = √(1000² − 200²) = 979.8 rad/s` — oscila a ≈ 156 Hz y se apaga
- R = 400 Ω → sobreamortiguado: `α = 2000 > 1000 · s = −2000 ± 1732 = −268 y −3732 s⁻¹` — sin oscilación; dos constantes de tiempo
> Narración: Con L de cero punto uno henrios y C de diez microfaradios, omega cero es mil radianes por segundo, y la resistencia crítica es dos por la raíz de L entre C: doscientos ohmios. Con R de cuarenta ohmios, alfa es doscientos, menor que mil: subamortiguado, con omega d de novecientos setenta y nueve punto ocho radianes por segundo, unos ciento cincuenta y seis hertz. Con R de cuatrocientos ohmios, alfa es dos mil, mayor que mil: sobreamortiguado, con raíces menos dos mil más o menos mil setecientos treinta y dos, es decir menos doscientos sesenta y ocho y menos tres mil setecientos treinta y dos.

### Quiz: Si α > ω₀, el circuito RLC es:
- a) Subamortiguado
- b) Críticamente amortiguado
- c) Sobreamortiguado
- d) Oscilante sin pérdidas
**Correcta: c** — Las raíces son reales y distintas: sin oscilación.

### Quiz: La frecuencia natural de un RLC es:
- a) R / (2L)
- b) 1 / √(L·C)
- c) L / R
- d) R · C
**Correcta: b** — ω₀ = 1 / √(LC).

### Quiz: La respuesta que oscila con amplitud decreciente es:
- a) Sobreamortiguada
- b) Subamortiguada
- c) Crítica
- d) Forzada
**Correcta: b** — Raíces complejas conjugadas.

### Caso práctico
**Enunciado:** RLC serie con L = 0.1 H y C = 10 µF. (a) Calcula ω₀ y la resistencia crítica. (b) Con R = 40 Ω, ¿qué tipo de respuesta hay y cuánto vale ω_d? (c) Con R = 400 Ω, ¿qué tipo de respuesta y cuáles son las raíces? (d) ¿Con qué R se logra el regreso más rápido sin oscilar?
**Solución:**
- ω₀ = 1 / √(0.1 × 10⁻⁵) = **1000 rad/s** · R crítica = 2·√(0.1 / 10⁻⁵) = **200 Ω**
- R = 40 Ω → α = 200 < 1000: **subamortiguado**, ω_d = **979.8 rad/s**
- R = 400 Ω → α = 2000 > 1000: **sobreamortiguado**, raíces **−268 y −3732 s⁻¹**
- Regreso más rápido sin oscilar: **R = 200 Ω** (amortiguamiento crítico, α = ω₀)

### Resumen para el examen
- **α = R / 2L** · **ω₀ = 1 / √LC**
- **α > ω₀** sobreamortiguado · **α = ω₀** crítico · **α < ω₀** subamortiguado
- **ω_d = √(ω₀² − α²)**
- **R crítica = 2·√(L/C)** (serie)
- Analogía: masa ↔ L · amortiguador ↔ R · resorte ↔ 1/C
> Narración: Para llevar al examen: alfa es R entre dos L y omega cero es uno entre la raíz de L C. Alfa mayor que omega cero es sobreamortiguado, igual es crítico y menor es subamortiguado. Omega d es la raíz de omega cero cuadrado menos alfa cuadrado. La resistencia crítica es dos veces la raíz de L entre C. Y en la analogía mecánica, la masa es L, el amortiguador es R y el resorte es uno entre C.

## 04 - Corriente alterna, fasores, impedancia y admitancia
*Spec:* `specs/Circuitos eléctricos 1 - 04 - Corriente alterna, fasores, impedancia y admitancia.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Corriente alterna: fasores, impedancia y admitancia
*De la señal sinusoidal al fasor y a la ley de Ohm compleja*
<sub>Circuitos eléctricos 1 · Tema 4</sub>
> Narración: En este video vemos la excitación sinusoidal, la transformación fasorial, las relaciones fasoriales de R, L y C, y los conceptos de impedancia y admitancia complejas.

### Señal sinusoidal y fasor
- Señal en el tiempo: `v(t) = V_m · cos(ω·t + φ)` — ω = 2π·f en rad/s · φ = fase
- Fasor (valor máximo): `V = V_m ∠ φ` — un número complejo que resume amplitud y fase
- Ejemplo: `v(t) = 10·cos(1000·t + 30°) → V = 10 ∠ 30° V` — ω = 1000 rad/s → f = 159 Hz
> Narración: Una señal sinusoidal es V máximo por coseno de omega t más fase, con omega igual a dos pi f. Su fasor es un número complejo que resume amplitud y fase: V máximo con ángulo fi. Por ejemplo, diez coseno de mil t más treinta grados corresponde al fasor diez con ángulo de treinta grados, con omega de mil radianes por segundo, es decir ciento cincuenta y nueve hertz.

### Relaciones fasoriales de R, L y C
| Elemento | Relación fasorial | Fase entre V e I |
|---|---|---|
| **Resistor R** | V = R · I | V e I **en fase** |
| **Inductor L** | V = jωL · I | V **adelanta** a I 90° |
| **Condensador C** | V = I / (jωC) | V **atrasa** a I 90° |

*Nota:* Regla mnemotécnica: «ELI el ICE man» → en L el voltaje (E) adelanta a la corriente (I); en C la corriente adelanta al voltaje
> Narración: Las relaciones fasoriales. En el resistor, V igual a R por I, en fase. En el inductor, V igual a j omega L por I: el voltaje adelanta a la corriente noventa grados. En el condensador, V igual a I entre j omega C: el voltaje atrasa a la corriente noventa grados. Regla mnemotécnica: ELI el ICE man. En L, el voltaje adelanta a la corriente; en C, la corriente adelanta al voltaje.

### Impedancia y admitancia
| Concepto | Definición | Componentes |
|---|---|---|
| **Impedancia Z** | Z = V / I (ohmios) | Z = R + jX · X = reactancia |
| **Reactancias** | X_L = ω·L · X_C = 1 / (ω·C) | X = X_L − X_C |
| **Admitancia Y** | Y = 1 / Z (siemens) | Y = G + jB · G = conductancia · B = susceptancia |

*Nota:* Ley de Ohm fasorial: V = Z · I · Z en serie se suman · Y en paralelo se suman
> Narración: Impedancia y admitancia. La impedancia Z es V entre I, en ohmios; es R más j X, donde X es la reactancia. Las reactancias son X L igual a omega L, y X C igual a uno entre omega C; la reactancia neta es X L menos X C. La admitancia Y es uno entre Z, en siemens; es G más j B, con conductancia y susceptancia. La ley de Ohm fasorial es V igual a Z por I. Las impedancias en serie se suman, y las admitancias en paralelo se suman.

### Ejemplo: RLC serie a 1000 rad/s
- Reactancias: `X_L = 1000 × 0.06 = 60 Ω · X_C = 1 / (1000 × 25×10⁻⁶) = 40 Ω` — R = 30 Ω · neta = 60 − 40 = +20 Ω (inductiva)
- Impedancia: `Z = 30 + j20 = 36.06 ∠ 33.69° Ω` — la corriente se atrasa 33.69°
- Corriente con V = 120 ∠ 0° V: `I = 120 / Z = 3.33 ∠ −33.69° A` — Y = 1/Z = 0.0231 − j0.0154 S
> Narración: Con omega de mil radianes por segundo, R de treinta ohmios, L de sesenta milihenrios y C de veinticinco microfaradios. La reactancia inductiva es sesenta ohmios y la capacitiva, cuarenta, así que la neta es veinte ohmios, inductiva. La impedancia es treinta más j veinte, es decir treinta y seis punto cero seis con ángulo de treinta y tres punto sesenta y nueve grados. Con una fuente de ciento veinte voltios, la corriente es tres punto treinta y tres amperios con ángulo de menos treinta y tres punto sesenta y nueve grados. Y la admitancia es cero punto cero dos tres uno menos j cero punto cero uno cinco cuatro siemens.

### Quiz: En un inductor ideal, el voltaje respecto a la corriente:
- a) Está en fase
- b) Se atrasa 90°
- c) Se atrasa 180°
- d) Se adelanta 90°
**Correcta: d** — V = jωL·I: el voltaje adelanta 90°.

### Quiz: La impedancia de un condensador es:
- a) jωC
- b) 1 / (jωC)
- c) R + jωL
- d) ωC
**Correcta: b** — Z_C = 1 / (jωC) = −j / (ωC).

### Quiz: La admitancia Y se define como:
- a) V · I
- b) R + jX
- c) 1 / Z
- d) Z²
**Correcta: c** — Se mide en siemens (S).

### Caso práctico
**Enunciado:** Circuito serie a ω = 1000 rad/s con R = 30 Ω, L = 60 mH y C = 25 µF, alimentado por V = 120 ∠ 0° V. (a) Calcula X_L y X_C. (b) Halla la impedancia en forma rectangular y polar. (c) Calcula la corriente. (d) ¿Es el circuito inductivo o capacitivo y qué fase tiene la corriente?
**Solución:**
- X_L = ω·L = 1000 × 0.06 = **60 Ω** · X_C = 1/(ω·C) = **40 Ω**
- Z = 30 + j(60 − 40) = **30 + j20 Ω** = **36.06 ∠ 33.69° Ω**
- I = V / Z = 120 / 36.06 ∠ −33.69° = **3.33 ∠ −33.69° A**
- Reactancia neta **positiva** → circuito **inductivo**: la corriente se **atrasa** 33.69° respecto al voltaje
- Voltajes: V_R = **99.8 V**, V_L = **199.7 V**, V_C = **133.1 V** (V_L y V_C pueden superar a la fuente)

### Resumen para el examen
- **Fasor**: amplitud y fase de una señal sinusoidal
- **R** en fase · **L** V adelanta 90° · **C** V atrasa 90°
- **Z = R + jX** · **X = X_L − X_C**
- **Y = 1/Z = G + jB**
- **V = Z · I** (ley de Ohm fasorial)
> Narración: Para llevar al examen: el fasor resume amplitud y fase de una señal sinusoidal. En R, voltaje y corriente están en fase; en L, el voltaje adelanta noventa grados; en C, atrasa noventa grados. La impedancia es R más j X, con X igual a X L menos X C. La admitancia es uno entre Z. Y la ley de Ohm fasorial es V igual a Z por I.

## 05 - Potencia en régimen sinusoidal, activa, reactiva y aparente
*Spec:* `specs/Circuitos eléctricos 1 - 05 - Potencia en régimen sinusoidal, activa, reactiva y aparente.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Potencia en régimen sinusoidal
*Potencia activa, reactiva, aparente y factor de potencia*
<sub>Circuitos eléctricos 1 · Tema 5</sub>
> Narración: En este video vemos la potencia en régimen permanente sinusoidal: potencia activa, reactiva y aparente, el triángulo de potencias, el factor de potencia y su corrección.

### Los tres tipos de potencia
| Potencia | Fórmula | Unidad | Significado |
|---|---|---|---|
| **Activa P** | V·I·cos φ = I²·R | W | Potencia que realiza trabajo útil |
| **Reactiva Q** | V·I·sen φ = I²·X | var | Se intercambia con L y C, sin trabajo neto |
| **Aparente S** | V·I = √(P² + Q²) | VA | Potencia total entregada por la fuente |

*Nota:* Con valores eficaces (rms) · φ = ángulo de la impedancia · Potencia compleja: S = V · I* = P + jQ
> Narración: Los tres tipos de potencia, con valores eficaces. La potencia activa P es V por I por coseno de fi, o I cuadrado por R; se mide en vatios y es la que realiza trabajo útil. La reactiva Q es V por I por seno de fi, o I cuadrado por X; se mide en vares, se intercambia con inductores y condensadores y no produce trabajo neto. Y la aparente S es V por I, la raíz de P cuadrado más Q cuadrado, en voltamperios; es la potencia total entregada por la fuente. La potencia compleja es V por el conjugado de I, igual a P más j Q.

### Factor de potencia
**Definición**
- **fp = cos φ = P / S**
- Va de **0 a 1**
- **Atrasado** si la carga es **inductiva** (I atrasa a V)
- **Adelantado** si la carga es **capacitiva**
**Por qué importa y su corrección**
- Un **fp bajo** exige más **corriente** para la misma P
- Aumenta las **pérdidas** y el tamaño de los conductores
- Se corrige con un **condensador en paralelo** que aporta Q negativa
- **Q_C = Q_carga** para llevar el fp a **1**
> Narración: El factor de potencia es el coseno de fi, igual a P entre S. Va de cero a uno. Es atrasado si la carga es inductiva, porque la corriente atrasa al voltaje, y adelantado si la carga es capacitiva. Un factor de potencia bajo exige más corriente para la misma potencia activa, lo que aumenta las pérdidas y el tamaño de los conductores. Se corrige con un condensador en paralelo que aporta potencia reactiva negativa. Para llevar el factor de potencia a uno, la reactiva del condensador debe igualar la de la carga.

### Ejemplo: V = 120 V rms, Z = 30 + j20 Ω
- Corriente: `I = 120 / (30 + j20) = 3.33 ∠ −33.69° A` — |Z| = 36.06 Ω
- Potencias: `P = I²·R = 332.3 W · Q = I²·X = 221.5 var · S = 399.4 VA` — S = V·I = 120 × 3.328 = 399.4 VA
- Factor de potencia: `fp = P / S = cos 33.69° = 0.832 (atrasado)` — corrección a fp = 1: C = Q / (ω·V²) = 15.4 µF a 1000 rad/s
> Narración: Con ciento veinte voltios eficaces y Z de treinta más j veinte ohmios, la corriente es tres punto treinta y tres amperios con ángulo de menos treinta y tres punto sesenta y nueve. La potencia activa es corriente al cuadrado por R: trescientos treinta y dos punto tres vatios; la reactiva, doscientos veintiuno punto cinco vares; y la aparente, trescientos noventa y nueve punto cuatro voltamperios. El factor de potencia es P entre S: cero punto ochocientos treinta y dos, atrasado. Y para corregirlo a uno se necesita un condensador de Q entre omega V cuadrado: quince punto cuatro microfaradios a mil radianes por segundo.

### Quiz: La potencia que realiza trabajo útil es la:
- a) Reactiva
- b) Activa
- c) Aparente
- d) Compleja
**Correcta: b** — Se mide en vatios (W).

### Quiz: Si P = 800 W y S = 1000 VA, el factor de potencia es:
- a) 0.6
- b) 1.25
- c) 0.8
- d) 0.2
**Correcta: c** — fp = P / S = 0.8; además Q = 600 var.

### Quiz: Un condensador en paralelo con una carga inductiva sirve para:
- a) Aumentar la potencia reactiva
- b) Disminuir la tensión de la fuente
- c) Convertir CA en CD
- d) Mejorar (corregir) el factor de potencia
**Correcta: d** — Aporta Q capacitiva que compensa la inductiva.

### Caso práctico
**Enunciado:** Una carga con Z = 30 + j20 Ω se alimenta con 120 V rms. (a) Calcula P, Q y S. (b) ¿Cuál es el factor de potencia y es atrasado o adelantado? (c) ¿Qué potencia reactiva debe aportar un condensador para llevar el fp a 1? (d) Si P = 800 W y S = 1000 VA en otra carga, ¿cuánto vale Q?
**Solución:**
- I = 120 / 36.06 = **3.328 A** · P = I²·R = 11.08 × 30 = **332.3 W**
- Q = I²·X = 11.08 × 20 = **221.5 var** · S = V·I = **399.4 VA**
- fp = P / S = **0.832 atrasado** (carga inductiva)
- Condensador: debe aportar **Q_C = 221.5 var** → fp = 1; con ω = 1000 rad/s, **C = 15.4 µF**
- Otra carga: Q = √(S² − P²) = √(1000² − 800²) = **600 var** (fp = 0.8)

### Resumen para el examen
- **P** (W) trabajo útil · **Q** (var) intercambio · **S** (VA) total
- **S² = P² + Q²** · **S = V · I\***
- **fp = cos φ = P / S**
- Inductiva → **atrasado** · capacitiva → **adelantado**
- Corrección: **condensador en paralelo**, **Q_C = Q_carga**
> Narración: Para llevar al examen: P, en vatios, es el trabajo útil; Q, en vares, es el intercambio; y S, en voltamperios, es el total. S al cuadrado es P cuadrado más Q cuadrado. El factor de potencia es el coseno de fi, igual a P entre S. Inductiva es atrasado y capacitiva es adelantado. Y la corrección se hace con un condensador en paralelo que aporta la Q de la carga.

## 06 - Respuesta en frecuencia y resonancia RLC, factor de calidad
*Spec:* `specs/Circuitos eléctricos 1 - 06 - Respuesta en frecuencia y resonancia RLC, factor de calidad.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Respuesta en frecuencia y resonancia RLC
*Frecuencia de resonancia, factor de calidad y ancho de banda*
<sub>Circuitos eléctricos 1 · Tema 6</sub>
> Narración: En este video vemos la respuesta en frecuencia de un circuito resonante R L C: la frecuencia de resonancia, el factor de calidad, el ancho de banda y qué pasa con la corriente y los voltajes en resonancia.

### Resonancia en serie
**Qué ocurre en resonancia**
- **X_L = X_C**: las reactancias se cancelan
- La impedancia es **mínima**: Z = R
- La **corriente es máxima**: I = V / R
- El **voltaje y la corriente** están en **fase** (fp = 1)
**Frecuencia de resonancia**
- **ω₀ = 1 / √(L·C)**
- **f₀ = ω₀ / 2π**
- Depende solo de **L y C**, no de R
- Por debajo de f₀ el circuito es **capacitivo**; por encima, **inductivo**
> Narración: En resonancia serie, las reactancias inductiva y capacitiva son iguales y se cancelan. La impedancia es mínima, igual a R; la corriente es máxima, V entre R; y voltaje y corriente quedan en fase, con factor de potencia uno. La frecuencia de resonancia es omega cero igual a uno entre la raíz de L por C, y f cero es omega cero entre dos pi. Depende solo de L y C, no de R. Por debajo de f cero el circuito es capacitivo, y por encima, inductivo.

### Factor de calidad y ancho de banda
- Factor de calidad (serie): `Q = ω₀·L / R = 1 / (ω₀·R·C)` — qué tan selectivo es el circuito
- Ancho de banda: `BW = ω₂ − ω₁ = ω₀ / Q = R / L` — entre los puntos de media potencia
- Puntos de media potencia: `ω₁,₂ ≈ ω₀ ∓ BW / 2 · corriente = 70.7 % de la máxima` — a −3 dB
> Narración: El factor de calidad de un circuito serie es omega cero L entre R, o uno entre omega cero R C; indica qué tan selectivo es el circuito. El ancho de banda es omega dos menos omega uno, igual a omega cero entre Q, o R entre L, medido entre los puntos de media potencia. En esos puntos la corriente es setenta punto siete por ciento de la máxima, a menos tres decibelios. Un Q alto significa un ancho de banda estrecho.

### Circuito ideal vs circuito real
| Aspecto | Ideal | Real |
|---|---|---|
| **Resistencia** | R = 0 → Q infinito | R pequeña pero no nula (bobina, cables) |
| **Corriente en resonancia** | Infinita (teórica) | Limitada: I = V / R |
| **Voltajes en L y C** | Infinitos (teórico) | V_L = V_C = Q · V (sobretensión) |
| **Respuesta** | Pico infinitamente agudo | Curva con ancho de banda finito |

*Nota:* El factor de calidad Q también indica cuántas veces aparece el voltaje de la fuente en L y en C
> Narración: Circuito ideal frente a real. En el ideal, R es cero y Q infinito; en el real, hay una resistencia pequeña de la bobina y los cables. En resonancia, la corriente teórica es infinita en el ideal, y en el real queda limitada a V entre R. Los voltajes en L y C son infinitos en el ideal; en el real son iguales a Q por V, una sobretensión. Y la respuesta pasa de un pico infinitamente agudo a una curva con ancho de banda finito. El factor de calidad indica cuántas veces aparece el voltaje de la fuente en L y en C.

### Ejemplo: R = 20 Ω, L = 0.1 H, C = 10 microfaradios
- Resonancia: `ω₀ = 1 / √(0.1 × 10×10⁻⁶) = 1000 rad/s` — f₀ = 1000 / 2π = 159.2 Hz
- Q y ancho de banda: `Q = ω₀·L / R = 100 / 20 = 5 · BW = R / L = 200 rad/s` — ≈ 31.8 Hz · ω₁ ≈ 905 y ω₂ ≈ 1105 rad/s
- Con V = 10 V en resonancia: `I = V / R = 0.5 A · V_L = V_C = 100 × 0.5 = 50 V` — = Q · V: sobretensión de 5 veces
> Narración: Con R de veinte ohmios, L de cero punto uno henrios y C de diez microfaradios: omega cero es mil radianes por segundo, y f cero, ciento cincuenta y nueve punto dos hertz. Q es cien entre veinte: cinco, y el ancho de banda es R entre L: doscientos radianes por segundo, unos treinta y uno punto ocho hertz, con frecuencias de media potencia de novecientos cinco y mil ciento cinco. Con diez voltios en resonancia, la corriente es cero punto cinco amperios, y los voltajes en L y C son cincuenta voltios cada uno: Q por V, una sobretensión de cinco veces.

### Quiz: En un circuito RLC serie en resonancia:
- a) La impedancia es máxima
- b) La corriente es mínima
- c) Las reactancias se cancelan (X_L = X_C)
- d) El voltaje se adelanta 90°
**Correcta: c** — La impedancia es mínima (Z = R) y la corriente máxima.

### Quiz: El ancho de banda de un RLC serie es:
- a) ω₀ · Q
- b) R / L
- c) L / R
- d) 1 / (R·C)
**Correcta: b** — BW = ω₀ / Q = R / L.

### Quiz: Si aumenta el factor de calidad Q, el ancho de banda:
- a) Disminuye (más selectivo)
- b) Aumenta
- c) No cambia
- d) Se vuelve infinito
**Correcta: a** — BW = ω₀ / Q.

### Caso práctico
**Enunciado:** RLC serie con R = 20 Ω, L = 0.1 H y C = 10 µF, alimentado con 10 V. (a) Calcula ω₀ y f₀. (b) Calcula Q y el ancho de banda. (c) ¿Cuánto vale la corriente en resonancia? (d) ¿Cuál es el voltaje en el inductor en resonancia y qué significa?
**Solución:**
- ω₀ = 1 / √(L·C) = **1000 rad/s** · f₀ = 1000 / 2π = **159.2 Hz**
- Q = ω₀·L / R = 100 / 20 = **5** · BW = R / L = **200 rad/s** (≈ 31.8 Hz)
- En resonancia Z = R → I = 10 / 20 = **0.5 A**, en fase con V
- V_L = X_L · I = 100 × 0.5 = **50 V** = **Q · V**
- Significa una **sobretensión de 5 veces**: el inductor y el condensador soportan más que la fuente

### Resumen para el examen
- **Resonancia**: X_L = X_C · Z = R · I máxima · fp = 1
- **ω₀ = 1 / √(LC)** · **f₀ = ω₀ / 2π**
- **Q = ω₀L / R** · **BW = ω₀ / Q = R / L**
- **V_L = V_C = Q · V** en resonancia
- Q alto → **más selectivo**, ancho de banda **estrecho**
> Narración: Para llevar al examen: en resonancia, X L igual a X C, la impedancia es R, la corriente es máxima y el factor de potencia es uno. Omega cero es uno entre la raíz de L C. El factor de calidad es omega cero L entre R, y el ancho de banda es omega cero entre Q, o R entre L. Los voltajes en L y C valen Q por V. Y un Q alto significa un circuito más selectivo, con ancho de banda estrecho.

## 07 - Cuadripolos, redes de dos puertos y parámetros h y F
*Spec:* `specs/Circuitos eléctricos 1 - 07 - Cuadripolos, redes de dos puertos y parámetros h y F.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Cuadripolos: redes de dos puertos
*Parámetros z, y, h y ABCD (F), reciprocidad y asociación*
<sub>Circuitos eléctricos 1 · Tema 7</sub>
> Narración: En este video vemos los cuadripolos o redes de dos puertos: los parámetros de impedancia, admitancia, híbridos y de cascada, el teorema de reciprocidad y la asociación en serie, paralelo y cascada.

### Qué es un cuadripolo
**Red de dos puertos**
- Caja negra con **entrada (puerto 1)** y **salida (puerto 2)**
- Variables: **V₁, I₁, V₂, I₂** (corrientes entrando)
- Se describe por **parámetros**, sin conocer su interior
- Condición: la corriente que **entra** por un terminal **sale** por el otro del mismo puerto
**Reciprocidad y simetría**
- **Bilateral**: se comporta igual en ambos sentidos
- **Recíproca** (teorema de reciprocidad): **z₁₂ = z₂₁** · **y₁₂ = y₂₁** · **AD − BC = 1**
- **Simétrica**: se puede invertir sin cambiar nada: **z₁₁ = z₂₂** · **A = D**
- Las redes con **fuentes dependientes** pueden no ser recíprocas
> Narración: Un cuadripolo es una red de dos puertos: una entrada, el puerto uno, y una salida, el puerto dos. Sus variables son V uno, I uno, V dos e I dos, con las corrientes entrando. Se describe con parámetros, sin conocer su interior. Es bilateral si se comporta igual en ambos sentidos. Es recíproca, por el teorema de reciprocidad, si z doce es igual a z veintiuno, y A D menos B C es igual a uno. Es simétrica si se puede invertir sin cambiar nada, con z once igual a z veintidós y A igual a D. Las redes con fuentes dependientes pueden no ser recíprocas.

### Conjuntos de parámetros
| Parámetros | Ecuaciones | Se obtienen con |
|---|---|---|
| **z (impedancia)** | V₁ = z₁₁I₁ + z₁₂I₂ · V₂ = z₂₁I₁ + z₂₂I₂ | Puertos en circuito abierto |
| **y (admitancia)** | I₁ = y₁₁V₁ + y₁₂V₂ · I₂ = y₂₁V₁ + y₂₂V₂ | Puertos en cortocircuito |
| **h (híbridos)** | V₁ = h₁₁I₁ + h₁₂V₂ · I₂ = h₂₁I₁ + h₂₂V₂ | Entrada en corto, salida abierta (mixto) |
| **F o ABCD (cascada)** | V₁ = A·V₂ − B·I₂ · I₁ = C·V₂ − D·I₂ | Relaciona la entrada con la salida |

*Nota:* h se usa mucho en transistores · ABCD (F) es ideal para conectar redes en cascada
> Narración: Los conjuntos de parámetros. Los parámetros z, de impedancia: V uno y V dos en función de I uno e I dos; se obtienen con los puertos en circuito abierto. Los y, de admitancia: I uno e I dos en función de V uno y V dos; con los puertos en cortocircuito. Los h, híbridos: V uno e I dos en función de I uno y V dos; muy usados en transistores. Y los F o A B C D, de cascada: relacionan la entrada con la salida y son ideales para conectar redes en cascada.

### Asociación de cuadripolos
| Conexión | Qué se suma o multiplica | Parámetros a usar |
|---|---|---|
| **Serie** | Se **suman** las matrices | z |
| **Paralelo** | Se **suman** las matrices | y |
| **Cascada** | Se **multiplican** las matrices en orden | ABCD (F) |
| **Serie-paralelo** | Se **suman** | h |

*Nota:* Para la cascada el orden importa: de la entrada hacia la salida
> Narración: La asociación de cuadripolos. En serie se suman las matrices z. En paralelo se suman las matrices y. En cascada se multiplican las matrices A B C D, en orden de la entrada hacia la salida, y el orden importa. Y en serie paralelo se suman las matrices h.

### Ejemplo en cascada: resistor serie de 20 Ω y resistor paralelo de 10 Ω
- Matrices ABCD: `[1 20; 0 1] (serie) y [1 0; 0.1 1] (paralelo)` — paralelo: C = 1/R = 0.1 S
- Producto (cascada): `[1 20; 0 1] × [1 0; 0.1 1] = [3 20; 0.1 1]` — A = 3 · B = 20 Ω · C = 0.1 S · D = 1
- Verificación y conversión: `AD − BC = 3 − 2 = 1 → recíproca · z₁₁ = A/C = 30 Ω` — z₂₁ = 1/C = 10 Ω · z₂₂ = D/C = 10 Ω
> Narración: Un resistor serie de veinte ohmios seguido de un resistor paralelo de diez. Las matrices A B C D son uno, veinte, cero, uno para el serie, y uno, cero, cero punto uno, uno para el paralelo, donde C es uno entre R. El producto en cascada es tres, veinte, cero punto uno, uno. Verificamos: A D menos B C es tres menos dos, uno: es recíproca. Y convirtiendo: z once es A entre C, treinta ohmios; z veintiuno es uno entre C, diez ohmios; y z veintidós es D entre C, diez ohmios.

### Quiz: Para conectar cuadripolos en cascada conviene usar los parámetros:
- a) z
- b) y
- c) ABCD (F)
- d) Solo h
**Correcta: c** — Las matrices ABCD se multiplican en orden.

### Quiz: Una red recíproca cumple:
- a) A = D
- b) z₁₁ = z₂₂
- c) AD + BC = 1
- d) z₁₂ = z₂₁
**Correcta: d** — También y₁₂ = y₂₁ y AD − BC = 1.

### Quiz: Dos cuadripolos conectados en paralelo se resuelven sumando sus matrices:
- a) z
- b) y
- c) h
- d) ABCD
**Correcta: b** — En paralelo se suman las admitancias (y).

### Caso práctico
**Enunciado:** Un resistor serie de 20 Ω seguido de un resistor paralelo de 10 Ω forma un cuadripolo. (a) Escribe la matriz ABCD de cada uno. (b) Calcula la matriz de la cascada. (c) ¿Es recíproca? (d) Calcula z₁₁, z₂₁ y z₂₂. (e) Con una carga de 20 Ω, ¿cuánto vale V₂/V₁?
**Solución:**
- Serie 20 Ω: **[1 20; 0 1]** · Paralelo 10 Ω: **[1 0; 0.1 1]**
- Cascada: **[3 20; 0.1 1]** → A = 3, B = 20, C = 0.1, D = 1
- AD − BC = 3 × 1 − 20 × 0.1 = **1** → **es recíproca**
- z₁₁ = A/C = **30 Ω** · z₂₁ = 1/C = **10 Ω** · z₂₂ = D/C = **10 Ω**
- V₂/V₁ = 1 / (A + B/R_L) = 1 / (3 + 1) = **0.25**

### Resumen para el examen
- **Cuadripolo**: entrada y salida; V₁, I₁, V₂, I₂
- **z, y, h, ABCD** describen la red
- **Recíproca**: z₁₂ = z₂₁ · AD − BC = 1 · **simétrica**: A = D
- **Serie** suma z · **paralelo** suma y · **cascada** multiplica ABCD
- Cascada: el **orden** importa
> Narración: Para llevar al examen: un cuadripolo tiene entrada y salida, con V uno, I uno, V dos e I dos. Se describe con parámetros z, y, h y A B C D. Es recíproco si z doce es igual a z veintiuno, o A D menos B C es uno, y simétrico si A es igual a D. En serie se suman las z, en paralelo se suman las y, y en cascada se multiplican las A B C D, donde el orden importa.

## 08 - Decibelios, desacople de impedancias y máxima transferencia de potencia
*Spec:* `specs/Circuitos eléctricos 1 - 08 - Decibelios, desacople de impedancias y máxima transferencia de potencia.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Decibelios, desacople de impedancias y máxima transferencia de potencia
*Ganancia en dB, adaptación de impedancias y redes adaptadoras*
<sub>Circuitos eléctricos 1 · Tema 8</sub>
> Narración: En este video vemos las unidades de transmisión: neperio y decibelio, el decibelio como medida absoluta, el teorema de la máxima transferencia de potencia y la adaptación de impedancias con redes sencillas.

### Neperio y decibelio
- Decibelio (potencia): `G(dB) = 10 · log₁₀(P₂ / P₁)` — cada ×10 en potencia = +10 dB
- Decibelio (voltaje o corriente): `G(dB) = 20 · log₁₀(V₂ / V₁)` — con la misma impedancia: cada ×10 en voltaje = +20 dB
- Neperio y equivalencias: `1 Np = 8.686 dB · 1 dB = 0.115 Np` — pérdida = ganancia negativa
> Narración: El decibelio mide la ganancia en potencia como diez veces el logaritmo de P dos entre P uno, y en voltaje o corriente como veinte veces el logaritmo de V dos entre V uno, con la misma impedancia. Cada multiplicación por diez en potencia son diez decibelios, y por diez en voltaje, veinte. Un neperio equivale a ocho punto seiscientos ochenta y seis decibelios. Y una pérdida es una ganancia negativa.

### Valores de memoria
| Relación | En potencia | En voltaje |
|---|---|---|
| **×2** | +3 dB | +6 dB |
| **×10** | +10 dB | +20 dB |
| **×100** | +20 dB | +40 dB |
| **×½** | −3 dB | −6 dB |

*Nota:* Medidas absolutas: dBm = 10·log₁₀(P / 1 mW) → 1 mW = 0 dBm · 1 W = 30 dBm · dBW referido a 1 W
> Narración: Valores para memorizar. Duplicar la potencia da más tres decibelios, y duplicar el voltaje, más seis. Multiplicar por diez, más diez y más veinte. Por cien, más veinte y más cuarenta. Y reducir a la mitad, menos tres y menos seis. Como medida absoluta, el dBm es diez por el logaritmo de P entre un milivatio: un milivatio son cero dBm y un vatio, treinta dBm.

### Teorema de la máxima transferencia de potencia
**Enunciado**
- La fuente (**V_th, R_th**) entrega **potencia máxima** a la carga cuando **R_L = R_th**
- En CA: **Z_L = conjugada de Z_th** (conjugada)
- Potencia máxima: **P_max = V_th² / (4·R_th)**
- Con **R_L = R_th** el rendimiento es solo **50 %**
**Ejemplo: V_th = 12 V y R_th = 4 Ω**
- R_L = 2 Ω → P = **8 W** (rend. 33 %)
- **R_L = 4 Ω → P = 9 W** (máximo, 50 %)
- R_L = 8 Ω → P = **8 W** (rend. 67 %)
- R_L = 16 Ω → P = **5.76 W** (rend. 80 %)
> Narración: El teorema dice que la fuente, con su voltaje y resistencia de Thévenin, entrega la potencia máxima a la carga cuando la resistencia de carga es igual a la de Thévenin. En corriente alterna, la impedancia de carga debe ser la conjugada de la de Thévenin. La potencia máxima es V cuadrado entre cuatro R, y con la carga igual a la fuente el rendimiento es solo cincuenta por ciento. Por ejemplo, con doce voltios y cuatro ohmios: con carga de dos ohmios, la potencia es ocho vatios; con cuatro ohmios, nueve vatios, el máximo, con rendimiento de cincuenta por ciento; con ocho ohmios, ocho vatios; y con dieciséis ohmios, cinco punto setenta y seis vatios, con rendimiento de ochenta por ciento.

### Adaptación de impedancias
**Por qué adaptar**
- **Máxima potencia** hacia la carga (antenas, líneas, amplificadores)
- Evita **reflexiones** en líneas de transmisión
- **Redes adaptadoras sencillas**: sección L (un inductor y un condensador)
- La adaptación puede ser **selectiva**: solo a una frecuencia
**Sección L: de 50 Ω a 200 Ω**
- Q = √(R_alta / R_baja − 1) = √(200/50 − 1) = **1.73**
- Elemento en **serie** con la R baja: X = Q · 50 = **86.6 Ω**
- Elemento en **paralelo** con la R alta: X = 200 / Q = **115.5 Ω**
- Uno es **inductivo** y el otro **capacitivo** (resuena a la frecuencia deseada)
> Narración: Adaptar impedancias entrega máxima potencia a la carga, como en antenas, líneas y amplificadores, y evita reflexiones en líneas de transmisión. Se usan redes adaptadoras sencillas, como la sección L, con un inductor y un condensador, y la adaptación puede ser selectiva, solo a una frecuencia. Por ejemplo, para adaptar de cincuenta a doscientos ohmios: Q es la raíz de doscientos entre cincuenta menos uno, uno punto setenta y tres. El elemento en serie con la resistencia baja tiene reactancia de Q por cincuenta: ochenta y seis punto seis ohmios. El elemento en paralelo con la resistencia alta, de doscientos entre Q: ciento quince punto cinco. Uno es inductivo y el otro capacitivo.

### Quiz: Una ganancia de potencia de 100 veces equivale a:
- a) 10 dB
- b) 20 dB
- c) 40 dB
- d) 100 dB
**Correcta: b** — 10·log₁₀(100) = 20 dB.

### Quiz: Para máxima transferencia de potencia en CD, la resistencia de carga debe ser:
- a) Mucho menor que R_th
- b) Mucho mayor que R_th
- c) Igual a R_th
- d) Cero
**Correcta: c** — R_L = R_th; el rendimiento es 50 %.

### Quiz: 1 mW referido a 1 mW equivale a:
- a) 0 dBm
- b) 1 dBm
- c) 3 dBm
- d) 30 dBm
**Correcta: a** — dBm = 10·log₁₀(P / 1 mW) = 0.

### Caso práctico
**Enunciado:** (a) Un amplificador sube la señal de 0.5 V a 5 V sobre la misma impedancia: ¿cuántos dB de ganancia? (b) Una señal de 1 mW sale a 1 W: ¿ganancia y potencia de salida en dBm? (c) Una fuente de 12 V con R_th = 4 Ω: ¿qué R_L da la máxima potencia y cuánto vale? (d) ¿Qué rendimiento tiene en ese caso?
**Solución:**
- Voltaje: 20·log₁₀(5 / 0.5) = 20·log₁₀(10) = **20 dB**
- Potencia: 10·log₁₀(1 W / 1 mW) = 10·log₁₀(1000) = **30 dB** · salida = **30 dBm**
- Máxima potencia con **R_L = R_th = 4 Ω**: P_max = 12² / (4 × 4) = **9 W**
- Rendimiento = R_L / (R_L + R_th) = 4 / 8 = **50 %**
- Para más rendimiento se usa una R_L mayor, aunque se **pierda potencia entregada**

### Resumen para el examen
- **dB potencia = 10·log₁₀(P₂/P₁)** · **dB voltaje = 20·log₁₀(V₂/V₁)**
- **+3 dB** = ×2 potencia · **+10 dB** = ×10 · **1 Np = 8.686 dB**
- **dBm** referido a 1 mW (1 mW = 0 dBm; 1 W = 30 dBm)
- **Máxima transferencia**: R_L = R_th (CA: Z_L = conjugada de Z_th) · **rendimiento 50 %**
- **Redes adaptadoras**: sección L; Q = √(R_alta/R_baja − 1)
> Narración: Para llevar al examen: el decibelio en potencia es diez por el logaritmo del cociente, y en voltaje, veinte. Más tres decibelios es el doble de potencia, más diez es diez veces, y un neperio es ocho punto seiscientos ochenta y seis decibelios. El dBm se refiere a un milivatio. La máxima transferencia exige carga igual a la resistencia de Thévenin, con rendimiento de cincuenta por ciento. Y las redes adaptadoras, como la sección L, usan Q igual a la raíz de la resistencia alta entre la baja menos uno.

