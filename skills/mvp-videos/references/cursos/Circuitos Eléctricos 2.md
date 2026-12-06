# Circuitos Eléctricos 2

Videos: 12. Nombre en las specs: Circuitos Eléctricos 2.

## 01 - Lógica digital: mux, demux, flip-flops, contadores y mapas de Karnaugh
*Spec:* `specs/Circuitos Eléctricos 2 - 01 - Lógica digital: mux, demux, flip-flops, contadores y mapas de Karnaugh.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Lógica digital: mux, flip-flops y Karnaugh
*Multiplexores, flip-flops, contadores y simplificación*
<sub>Circuitos 2 · Tema 1</sub>
> Narración: En este video repasamos la lógica digital: multiplexores y demultiplexores, flip-flops, contadores, y la simplificación de funciones con mapas de Karnaugh.

### Multiplexor y demultiplexor
**MUX**
- **2^{n}:1**: n líneas de selección
- Elige **una de 2^{n} entradas**
- Una sola salida
- 4:1 usa **2** líneas; 8:1 usa **3**
**DEMUX**
- **1:2^{n}**: una entrada
- Envía la entrada a **una de 2^{n} salidas**
- Las líneas de selección eligen la salida
- Hace lo inverso del MUX
> Narración: Un multiplexor de dos a la n a uno tiene n líneas de selección y elige una de dos a la n entradas para llevarla a una única salida. Un cuatro a uno usa dos líneas y un ocho a uno usa tres. Un demultiplexor hace lo inverso: toma una entrada y la envía a una de dos a la n salidas, según las líneas de selección.

### Flip-flops
| Tipo | Ecuación | Nota |
|---|---|---|
| SR | Q^{+} = S + R'Q | S = R = 1 prohibido |
| D | Q^{+} = D | Copia la entrada |
| JK | Q^{+} = JQ' + K'Q | J = K = 1: conmuta |
| T | Q^{+} = T ⊕ Q | T = 1: conmuta |

*Nota:* Q^{+} es el estado siguiente, tras el pulso de reloj
> Narración: Los flip-flops guardan un bit. El S R tiene la combinación prohibida con S y R en uno. El D copia su entrada: Q siguiente es igual a D. El J K es el más general: Q siguiente es J por Q negado, más K negado por Q, y con J y K en uno conmuta. El T conmuta cuando T es uno: Q siguiente es T o exclusivo Q.

### Contadores
- **Asíncrono (ripple)**: la salida de un FF activa el reloj del siguiente
- **Síncrono**: todos los FF comparten **el mismo reloj**
- Para contar N estados: **2^{n} ≥ N**
- 3 flip-flops → módulo **8**; 4 flip-flops → módulo **16**
- El síncrono es **más rápido** y evita retardos acumulados
> Narración: En un contador asíncrono, la salida de un flip-flop activa el reloj del siguiente. En uno síncrono, todos comparten el mismo reloj. Para contar N estados se necesitan n flip-flops con dos a la n mayor o igual a N: tres flip-flops dan módulo ocho, y cuatro dan módulo dieciséis. El síncrono es más rápido porque evita retardos acumulados.

### De la tabla de verdad a la ecuación
1. **Tabla de verdad de la salida**
2. **Tomar las filas donde la salida es 1**
3. **Escribir cada mintérmino (producto)**
4. **Sumar los mintérminos: forma SOP**
5. **Simplificar con Karnaugh**
> Narración: Se parte de la tabla de verdad de cada salida. Se toman las filas donde la salida es uno, se escribe un producto por cada una, llamado mintérmino, y se suman: eso es la forma suma de productos. Después se simplifica con un mapa de Karnaugh.

### Mapa de Karnaugh de 4 variables
| AB \ CD | 00 | 01 | 11 | 10 |
|---|---|---|---|---|
| 00 | m0 | m1 | m3 | m2 |
| 01 | m4 | m5 | m7 | m6 |
| 11 | m12 | m13 | m15 | m14 |
| 10 | m8 | m9 | m11 | m10 |

*Nota:* Orden Gray: 00, 01, 11, 10. Agrupar 1, 2, 4, 8 o 16 celdas adyacentes
> Narración: El mapa de Karnaugh de cuatro variables ordena filas y columnas en código Gray: cero cero, cero uno, uno uno, uno cero, de modo que celdas vecinas cambian solo un bit. Se agrupan unos adyacentes en potencias de dos: uno, dos, cuatro, ocho o dieciséis. Mientras más grande el grupo, más variables se eliminan. Los bordes también son adyacentes.

### Quiz: ¿Cuántas líneas de selección necesita un multiplexor 8:1?
- a) 2
- b) 4
- c) 3
- d) 8
**Correcta: c** — 2^{3} = 8, así que se necesitan 3 líneas.

### Quiz: En un flip-flop JK con J = K = 1, la salida:
- a) Conmuta en cada pulso
- b) Se pone en 0
- c) Se pone en 1
- d) Queda prohibida
**Correcta: a** — Con J y K en uno, el flip-flop conmuta.

### Quiz: ¿Cuál es el orden correcto de las columnas de un mapa de Karnaugh?
- a) 00, 01, 10, 11
- b) 00, 11, 01, 10
- c) 01, 00, 10, 11
- d) 00, 01, 11, 10
**Correcta: d** — Se usa código Gray: 00, 01, 11, 10.

### Caso práctico
**Enunciado:** Una salida F(A,B,C,D) vale 1 en los mintérminos 0, 1, 2, 3, 8, 9, 10 y 11. Simplifica F con un mapa de Karnaugh y dibuja cuántos flip-flops se necesitan para un contador módulo 10.
**Solución:**
- Los 1 llenan las filas **AB = 00** y **AB = 10**
- Forman un **grupo de 8** (bordes adyacentes)
- En el grupo solo **B = 0** es constante
- **F = B'**
- Contador módulo 10: **2^{4} = 16 ≥ 10 → 4 flip-flops**

### Resumen para el examen
- **MUX** 2^{n}:1 y **DEMUX** 1:2^{n}
- **D**: Q^{+} = D · **JK**: JQ' + K'Q · **T**: T ⊕ Q
- **2^{n} ≥ N** para contadores
- Tabla de verdad → **SOP** → Karnaugh
- Orden **Gray** y grupos de potencias de 2
> Narración: Para llevar al examen: multiplexor dos a la n a uno y demultiplexor uno a dos a la n. El D, el J K y el T tienen sus ecuaciones. Un contador necesita dos a la n mayor o igual a N. Y de la tabla de verdad se obtiene la suma de productos, que se simplifica con Karnaugh, usando orden Gray y grupos de potencias de dos.

## 02 - Sistemas trifásicos: generador y conexiones Y y Δ
*Spec:* `specs/Circuitos Eléctricos 2 - 02 - Sistemas trifásicos: generador y conexiones Y y Δ.json` · Fuente: diapositivas de clase

### Sistemas trifásicos: generador y conexiones Y y Δ
*Voltajes y corrientes de línea y de fase*
<sub>Circuitos 2 · Tema 2</sub>
> Narración: En este video vemos el generador trifásico y sus dos conexiones, estrella y delta, con las relaciones entre voltajes y corrientes de línea y de fase.

### Panorama de un sistema trifásico
| Elemento | Opciones |
|---|---|
| Generador | Estrella (Y) o Delta (Δ) |
| Carga | Estrella (Y) o Delta (Δ) |
| Balance | Balanceada o desbalanceada |
| Secuencia | Positiva abc o negativa cba |

*Nota:* El neutro solo existe si la fuente o la carga están en estrella
> Narración: Un sistema trifásico tiene un generador y una carga. Cada uno puede estar conectado en estrella o en delta. La carga puede ser balanceada o desbalanceada, y la secuencia puede ser positiva, a b c, o negativa, c b a. El neutro solo existe si la fuente o la carga están en estrella.

### Generador en estrella (Y)
- Voltajes de fase (sec. +): `Van = V∠0° · Vbn = V∠−120° · Vcn = V∠120°` — Desfasados 120° entre sí; Van + Vbn + Vcn = 0
- Voltaje de línea: `V_LL = √3 · V_LN` — Con V_LN = 120 V: V_LL = 208 V
- Corriente: `I_L = I_F` — La línea y la fase llevan la misma corriente
> Narración: En el generador en estrella, los voltajes de fase de secuencia positiva son V con ángulo cero, menos ciento veinte y ciento veinte grados. Están desfasados ciento veinte grados entre sí y su suma es cero. El voltaje de línea es raíz de tres por el voltaje de fase: con ciento veinte volts de fase salen doscientos ocho volts de línea. Y la corriente de línea es igual a la corriente de fase.

### Voltajes de línea (sec. +, 120 V de fase)
| Fase | Línea a línea |
|---|---|
| Van = 120∠0° | Vab = 208∠30° |
| Vbn = 120∠−120° | Vbc = 208∠−90° |
| Vcn = 120∠120° | Vca = 208∠150° |

*Nota:* En sec. +, V_LN atrasa 30° a su V_LL; en sec. −, adelanta 30°
> Narración: En secuencia positiva, el voltaje de línea a línea Vab vale doscientos ocho con ángulo treinta grados, Vbc con menos noventa, y Vca con ciento cincuenta. En secuencia positiva el voltaje de fase atrasa treinta grados a su voltaje de línea, y en secuencia negativa lo adelanta.

### Conexión en delta (Δ)
- Voltajes: `V_L = V_F` — Solo hay voltajes línea a línea, desfasados 120°
- Corrientes: `I_L = √3 · I_F` — En sec. +, I_L atrasa 30° a su I_F
- Neutro: `No existe` — Solo hay neutro en estrella
> Narración: En delta, el voltaje de línea es igual al de fase y solo hay voltajes línea a línea, desfasados ciento veinte grados. La corriente de línea es raíz de tres por la de fase y, en secuencia positiva, la de línea atrasa treinta grados a la de fase. En delta no existe neutro.

### Y frente a Δ
**Estrella Y**
- **V_LL = √3 V_F**
- **I_L = I_F**
- Tiene **neutro**
- Dos voltajes: línea-neutro y línea-línea
**Delta Δ**
- **V_L = V_F**
- **I_L = √3 I_F**
- **Sin neutro**
- Solo voltajes línea a línea
> Narración: En estrella el voltaje de línea es raíz de tres por el de fase, la corriente de línea es igual a la de fase, y hay neutro, con dos tipos de voltaje. En delta el voltaje es igual, la corriente de línea es raíz de tres por la de fase, y no hay neutro.

### Quiz: Un generador en Y tiene V_LN = 120 V. ¿Cuánto vale V_LL?
- a) 120 V
- b) 208 V
- c) 240 V
- d) 360 V
**Correcta: b** — V_LL = √3 × 120 ≈ 208 V.

### Quiz: En una conexión Δ, la relación entre corriente de línea y de fase es:
- a) I_L = I_F
- b) I_L = I_F / √3
- c) I_L = 3 I_F
- d) I_L = √3 I_F
**Correcta: d** — En delta la corriente de línea es √3 veces la de fase.

### Quiz: En un sistema trifásico balanceado, la suma de los tres voltajes de fase es:
- a) Cero
- b) 3 V
- c) √3 V
- d) V
**Correcta: a** — Desfasados 120° entre sí, su suma fasorial es cero.

### Caso práctico
**Enunciado:** Un generador en Y entrega 120 V de fase (secuencia +) a una carga balanceada en Δ de 30 Ω por fase (resistiva). Calcula el voltaje de línea, la corriente de fase y la corriente de línea.
**Solución:**
- **V_LL** = √3 × 120 ≈ **208 V**
- En la carga Δ: **V_F = V_L = 208 V**
- **I_F** = 208 / 30 ≈ **6.93 A**
- **I_L** = √3 × 6.93 ≈ **12 A**
- Sin neutro en Δ; la fuente Y sí lo tiene

### Resumen para el examen
- **Y**: V_LL = √3 V_F · I_L = I_F · con neutro
- **Δ**: V_L = V_F · I_L = √3 I_F · sin neutro
- Fases desfasadas **120°**; suma = 0
- Sec. + (abc) y sec. − (cba)
- 120 V de fase → **208 V** de línea
> Narración: Para llevar al examen: en estrella el voltaje de línea es raíz de tres por el de fase, la corriente es la misma y hay neutro. En delta el voltaje es el mismo, la corriente de línea es raíz de tres por la de fase y no hay neutro. Las fases están desfasadas ciento veinte grados y suman cero. Y ciento veinte volts de fase equivalen a doscientos ocho de línea.

## 03 - Cargas trifásicas balanceadas, potencia y corrección del factor de potencia
*Spec:* `specs/Circuitos Eléctricos 2 - 03 - Cargas trifásicas balanceadas, potencia y corrección del factor de potencia.json` · Fuente: diapositivas de clase

### Cargas balanceadas, potencia y factor de potencia
*Potencia trifásica, vatímetros y corrección con capacitores*
<sub>Circuitos 2 · Tema 3</sub>
> Narración: En este video vemos las cargas trifásicas balanceadas, el cálculo de la potencia trifásica, la medición con vatímetros y cómo corregir el factor de potencia con capacitores.

### Carga balanceada en estrella
- **Z_AN = Z_BN = Z_CN**: mismas impedancias
- Corriente de neutro **I_N = 0**
- **I_A = V_AN / Z_AN**, desfasadas 120° entre sí
- Se puede **reducir a monofásico**: una fase con neutro
- Un delta equivale a una Y con **Z_Y = Z_Δ / 3**
> Narración: En una carga balanceada en estrella las tres impedancias son iguales, la corriente de neutro es cero, y cada corriente de línea es el voltaje de fase entre la impedancia, desfasadas ciento veinte grados. Se puede reducir a un circuito monofásico, con una fase y neutro, y un delta equivale a una estrella con impedancia igual a la del delta entre tres.

### Potencia trifásica
- Potencia activa: `P_T = 3 V_F I_F cosθ = √3 V_L I_L cosθ` — θ = ángulo de la impedancia · en W
- Potencia reactiva: `Q_T = √3 V_L I_L senθ` — en VAR
- Aparente y factor de potencia: `S_T = √3 V_L I_L · Fp = cosθ = P_T / S_T` — en VA
> Narración: La potencia activa trifásica es tres veces el voltaje de fase por la corriente de fase por el coseno de theta, que es igual a raíz de tres por el voltaje de línea, por la corriente de línea, por coseno de theta. La reactiva usa el seno, y la aparente es raíz de tres por V L por I L. El factor de potencia es el coseno de theta, la potencia activa entre la aparente.

### Ejemplo: Y balanceada, Z = 30∠45° Ω, V_L = 208 V
| Cálculo | Resultado |
|---|---|
| V_F = 208 / √3 | 120 V |
| I = 120 / 30 | 4 A |
| P por fase = 120 · 4 · cos 45° | 339.4 W |
| P_T = 3 × 339.4 | ≈ 1019 W |

*Nota:* También: P_T = √3 · 208 · 4 · cos 45° ≈ 1019 W
> Narración: Con una carga en estrella de treinta ohms a cuarenta y cinco grados y doscientos ocho volts de línea, el voltaje de fase es ciento veinte volts y la corriente es cuatro amperes. La potencia por fase es ciento veinte por cuatro por coseno de cuarenta y cinco, trescientos treinta y nueve punto cuatro watts. La total es tres veces eso, unos mil diecinueve watts, el mismo resultado de la fórmula con voltaje de línea.

### Medición con vatímetros
**Dos vatímetros**
- Referencia en una línea (ej. B)
- **W_T = W_A + W_C**
- Sirve con cargas **balanceadas o no**
- Sin neutro: 3 hilos
**Tres vatímetros**
- Uno por **cada fase**
- **W_T = W_A + W_B + W_C**
- También sirve **desbalanceada**
- Con neutro: 4 hilos
> Narración: Con el método de dos vatímetros, se toma una línea como referencia y la potencia total es la suma de las dos lecturas. Sirve con cargas balanceadas o no, sin neutro. Con tres vatímetros se mide una por cada fase y se suman. También sirve con cargas desbalanceadas, en sistemas con neutro.

### Mejorar el factor de potencia
1. **Calcular P, Q y el ángulo actuales**
2. **Fijar el nuevo Fp: Q_nuevo = P · tan θ_nuevo**
3. **Capacitores: Q_C = Q_ant − Q_nuevo**
4. **Dividir entre 3: Q_C por fase**
5. **X_C = V_F² / Q_C1  y  C = 1 / (ω X_C)**
> Narración: Para mejorar el factor de potencia, se calculan primero la potencia activa, la reactiva y el ángulo actuales. Luego se fija el nuevo factor de potencia, con Q nuevo igual a P por la tangente del nuevo ángulo. Los capacitores aportan Q C igual a Q anterior menos Q nuevo, se divide entre tres para cada fase, y se calcula la reactancia capacitiva y la capacitancia.

### Quiz: La potencia activa trifásica de una carga balanceada es:
- a) √3 V_L I_L senθ
- b) 3 V_L I_L
- c) √3 V_L I_L cosθ
- d) V_L I_L cosθ
**Correcta: c** — P_T = √3 · V_L · I_L · cosθ.

### Quiz: Una carga en Δ de 30 Ω por fase equivale a una Y de:
- a) 10 Ω
- b) 30 Ω
- c) 90 Ω
- d) 3 Ω
**Correcta: a** — Z_Y = Z_Δ / 3 = 10 Ω.

### Quiz: Para corregir el factor de potencia de una carga inductiva se agregan:
- a) Inductores en serie
- b) Capacitores en paralelo
- c) Resistencias
- d) Más carga inductiva
**Correcta: b** — Los capacitores aportan reactiva y compensan la inductiva.

### Caso práctico
**Enunciado:** Una planta trifásica consume P = 100 kW con Fp = 0.8 en atraso. Se quiere subir el Fp a 0.95 en atraso con capacitores. Calcula la potencia reactiva que deben aportar los capacitores.
**Solución:**
- Fp = 0.8 → θ = 36.87° → **Q_ant = 100 · tan 36.87° = 75 kVAR**
- Fp nuevo = 0.95 → θ = 18.19° → **Q_nuevo = 100 · tan 18.19° ≈ 32.9 kVAR**
- **Q_C = 75 − 32.9 ≈ 42.1 kVAR**
- Por fase: Q_C1 ≈ 14 kVAR
- Con V_F: X_C = V_F² / Q_C1 y C = 1 / (ω X_C)

### Resumen para el examen
- Balanceada: **I_N = 0**, reducción a monofásico
- **P_T = √3 V_L I_L cosθ**
- **Z_Y = Z_Δ / 3**
- Vatímetros: **dos o tres**
- Corregir Fp: **Q_C = Q_ant − Q_nuevo**
> Narración: Para llevar al examen: en una carga balanceada la corriente de neutro es cero y se reduce a monofásico. La potencia activa es raíz de tres por V L por I L por coseno de theta. Un delta equivale a una estrella con impedancia entre tres. Se miden con dos o tres vatímetros. Y para corregir el factor de potencia, los capacitores aportan Q anterior menos Q nuevo.

## 04 - Cargas trifásicas desbalanceadas
*Spec:* `specs/Circuitos Eléctricos 2 - 04 - Cargas trifásicas desbalanceadas.json` · Fuente: diapositivas de clase

### Cargas trifásicas desbalanceadas
*Delta, estrella de 4 hilos y estrella de 3 hilos*
<sub>Circuitos 2 · Tema 4</sub>
> Narración: En este video vemos las cargas trifásicas desbalanceadas: delta, estrella de cuatro hilos y estrella de tres hilos con desplazamiento del neutro.

### ¿Qué cambia al desbalancear?
- Las impedancias de fase **ya no son iguales**
- Las corrientes **no son iguales** ni quedan a 120°
- En Y, **I_N ≠ 0** (con neutro conectado)
- No sirve la reducción a monofásico: se resuelve **fase por fase**
- La potencia total es la **suma de las tres fases**
> Narración: En una carga desbalanceada las impedancias de fase ya no son iguales, así que las corrientes tampoco lo son ni quedan a ciento veinte grados. En estrella con neutro, la corriente de neutro ya no es cero. No sirve la reducción a monofásico: se resuelve fase por fase, y la potencia total es la suma de las tres fases.

### Carga desbalanceada en delta
- Corrientes de fase: `I_AB = V_AB / Z_AB · I_BC = V_BC / Z_BC · I_CA = V_CA / Z_CA` — Cada fase ve directamente el voltaje de línea
- Corrientes de línea (Kirchhoff): `I_A = I_AB − I_CA · I_B = I_BC − I_AB · I_C = I_CA − I_BC` — Ya no cumplen I_L = √3 I_F
- Potencia total: `P_T = P_AB + P_BC + P_CA` — Cada P = V · I · cosθ de su fase
> Narración: En delta, cada fase ve directamente el voltaje de línea, así que la corriente de fase es el voltaje entre la impedancia de esa fase. Las corrientes de línea se obtienen por Kirchhoff: I A es I A B menos I C A, y así con las demás. Ya no cumplen la relación de raíz de tres. La potencia total es la suma de la potencia de cada fase.

### Estrella desbalanceada de 4 hilos
- Corrientes de línea: `I_A = V_AN / Z_A · I_B = V_BN / Z_B · I_C = V_CN / Z_C` — El neutro mantiene los voltajes de fase fijos
- Corriente de neutro: `I_N = I_A + I_B + I_C` — Suma fasorial; ≠ 0 si hay desbalance
- Potencia: `P_T = P_AN + P_BN + P_CN` — Q_T = Q_A + Q_B + Q_C · S_T = √(P² + Q²)
> Narración: En estrella de cuatro hilos el neutro mantiene fijos los voltajes de fase, así que cada corriente es el voltaje de fase entre su impedancia. La corriente de neutro es la suma fasorial de las tres corrientes, y no es cero si hay desbalance. La potencia es la suma por fase, tanto la activa como la reactiva.

### Estrella desbalanceada de 3 hilos
- Admitancias: `Y = 1 / Z` — Más cómodo para sumar ramas
- Desplazamiento del neutro: `V_on = (V_AN·Y_A + V_BN·Y_B + V_CN·Y_C) / (Y_A + Y_B + Y_C)` — Sin neutro, el centro de la carga se desplaza
- Voltajes reales en la carga: `V_Ao = V_AN − V_on  ·  I_A = V_Ao · Y_A` — Se cumple I_A + I_B + I_C = 0
> Narración: En estrella de tres hilos no hay neutro que fije el centro de la carga, así que este se desplaza. Con admitancias, el voltaje de desplazamiento del neutro es la suma de cada voltaje de fase por su admitancia, entre la suma de admitancias. Los voltajes reales en la carga son el voltaje de fase menos ese desplazamiento, y la corriente de cada fase es ese voltaje por su admitancia. Siempre se cumple que las tres corrientes suman cero.

### Ejemplo Y de 4 hilos: 120 V de fase, sec. +
| Fase | Z | I |
|---|---|---|
| A | 10 Ω | 12∠0° A |
| B | 20 Ω | 6∠−120° A |
| C | 20 Ω | 6∠120° A |
| Neutro | — | I_N = 6∠0° A |

*Nota:* P_T = 1440 + 720 + 720 = 2880 W
> Narración: Con una carga de cuatro hilos de ciento veinte volts de fase, resistencias de diez, veinte y veinte ohms, las corrientes son doce, seis y seis amperes. Las dos de seis amperes a más y menos ciento veinte grados suman menos seis, así que la corriente de neutro es doce menos seis, igual a seis amperes. La potencia total es mil cuatrocientos cuarenta más setecientos veinte más setecientos veinte, dos mil ochocientos ochenta watts.

### Quiz: En una estrella desbalanceada de 4 hilos, la corriente de neutro es:
- a) Siempre cero
- b) La corriente mayor
- c) El promedio
- d) La suma fasorial I_A + I_B + I_C
**Correcta: d** — I_N es la suma fasorial de las corrientes de línea.

### Quiz: En una estrella de 3 hilos desbalanceada, V_on se llama:
- a) Voltaje de desplazamiento del neutro
- b) Voltaje de línea
- c) Voltaje de fase
- d) Voltaje de referencia
**Correcta: a** — Es el desplazamiento del neutro.

### Quiz: En una carga Δ desbalanceada, la corriente de línea I_A vale:
- a) √3 I_AB
- b) I_AB − I_CA
- c) I_AB + I_BC
- d) I_AB
**Correcta: b** — Por Kirchhoff en el nodo A: I_A = I_AB − I_CA.

### Caso práctico
**Enunciado:** Una carga en Y de 3 hilos tiene Z_A = 10 Ω, Z_B = Z_C = 20 Ω (resistivas), alimentada con 120 V de fase, secuencia positiva. Calcula el desplazamiento del neutro V_on y la corriente I_A.
**Solución:**
- Admitancias: **Y_A = 0.1 S**, **Y_B = Y_C = 0.05 S**
- V_BN·Y_B + V_CN·Y_C = 0.05 · (−120) = **−6**
- Numerador = 12 − 6 = 6; denominador = 0.2
- **V_on = 6 / 0.2 = 30 V ∠0°**
- **V_Ao = 120 − 30 = 90 V** → **I_A = 90 · 0.1 = 9 A**

### Resumen para el examen
- Desbalanceada: **resolver fase por fase**
- **Δ**: I_A = I_AB − I_CA (Kirchhoff)
- **Y 4 hilos**: I_N = I_A + I_B + I_C ≠ 0
- **Y 3 hilos**: **V_on** = ΣV·Y / ΣY
- P_T, Q_T = **suma de las fases**
> Narración: Para llevar al examen: en cargas desbalanceadas se resuelve fase por fase. En delta, las corrientes de línea salen por Kirchhoff. En estrella de cuatro hilos, la corriente de neutro es la suma fasorial. En estrella de tres hilos se calcula el desplazamiento del neutro con admitancias. Y las potencias totales son la suma de las fases.

## 05 - Transitorios de primer orden: circuitos RL y RC
*Spec:* `specs/Circuitos Eléctricos 2 - 05 - Transitorios de primer orden: circuitos RL y RC.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Transitorios de primer orden: circuitos RL y RC
*Constante de tiempo, respuesta natural y forzada*
<sub>Circuitos 2 · Tema 5</sub>
> Narración: En este video vemos los transitorios de primer orden en circuitos R L y R C: el almacenamiento de energía, la constante de tiempo y la respuesta completa.

### Capacitor e inductor
**Capacitor**
- Energía: **w_C = ½ C v²**
- **v_C no cambia** instantáneamente
- **i_C = C · dv/dt**
- En DC estable: **circuito abierto**
**Inductor**
- Energía: **w_L = ½ L i²**
- **i_L no cambia** instantáneamente
- **v_L = L · di/dt**
- En DC estable: **cortocircuito**
> Narración: El capacitor almacena energía en un campo eléctrico: un medio C V cuadrado. Su voltaje no puede cambiar instantáneamente, y la corriente es C por la derivada del voltaje. En corriente directa estable se comporta como circuito abierto. El inductor almacena energía en un campo magnético: un medio L I cuadrado. Su corriente no puede cambiar instantáneamente, y el voltaje es L por la derivada de la corriente. En corriente directa estable se comporta como cortocircuito.

### Constante de tiempo τ
| Circuito | Constante de tiempo | Variable continua |
|---|---|---|
| RC | τ = R · C | v_C(t) |
| RL | τ = L / R | i_L(t) |

*Nota:* Tras ≈ 5τ el circuito llega al régimen estable (≈ 99.3 %)
> Narración: La constante de tiempo de un circuito R C es R por C, y la de un circuito R L es L entre R. La variable que no puede saltar es el voltaje del capacitor o la corriente del inductor. Después de unas cinco constantes de tiempo el circuito llega al régimen estable, cerca del noventa y nueve por ciento.

### Respuesta completa
- Forma general: `x(t) = x(∞) + [x(0^{+}) − x(∞)] · e^{−t/τ}` — x(∞) = valor final · x(0⁺) = valor inicial justo tras conmutar
- Descomposición: `x(t) = respuesta forzada + respuesta natural` — Forzada: la fuente · Natural: decae con e^(−t/τ)
- Tras t = τ: `63.2 % del cambio total` — A los 5τ: 99.3 %
> Narración: La respuesta completa es el valor final más la diferencia entre el valor inicial y el final, multiplicada por e a la menos t entre tau. Se puede ver como la suma de la respuesta forzada, que depende de la fuente, y la respuesta natural, que decae exponencialmente. Después de una constante de tiempo se ha recorrido el sesenta y tres por ciento del cambio, y a las cinco, el noventa y nueve por ciento.

### Método para resolver un transitorio
1. **Hallar la condición inicial v_C(0⁺) o i_L(0⁺)**
2. **Hallar el valor final x(∞) con el estado estable**
3. **Calcular τ con la resistencia equivalente**
4. **Escribir x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ)**
5. **Obtener las demás variables con v=L·di/dt o i=C·dv/dt**
> Narración: Primero se halla la condición inicial, el voltaje del capacitor o la corriente del inductor justo antes de conmutar, porque se conserva. Segundo, el valor final con el estado estable. Tercero, la constante de tiempo con la resistencia equivalente vista por el elemento. Cuarto se escribe la respuesta general. Y por último se obtienen las demás variables con las relaciones de derivada.

### Ejemplo RC: 12 V, 2 kΩ y 100 microfaradios
| Tiempo | v_C(t) = 12(1 − e^(−t/0.2)) |
|---|---|
| τ = RC = 0.2 s | — |
| t = 0.2 s (1τ) | 7.58 V |
| t = 0.6 s (3τ) | 11.40 V |
| t = 1 s (5τ) | 11.92 V |

*Nota:* Carga: v_C(0⁺) = 0, v_C(∞) = 12 V
> Narración: Si cargamos un capacitor de cien microfarads con doce volts a través de dos kiloohms, tau es cero punto dos segundos. El voltaje es doce por uno menos e a la menos t entre cero punto dos. A una constante de tiempo vale siete punto cincuenta y ocho volts, a tres, once punto cuatro, y a cinco, once punto noventa y dos volts.

### Quiz: La constante de tiempo de un circuito RC es:
- a) L / R
- b) R · C
- c) R / C
- d) 1 / (R · C)
**Correcta: b** — Para un circuito R C, τ = R · C.

### Quiz: ¿Qué variable no puede cambiar instantáneamente en un inductor?
- a) Su voltaje
- b) La resistencia
- c) La potencia
- d) Su corriente
**Correcta: d** — La corriente del inductor es continua; el voltaje sí puede saltar.

### Quiz: Tras t = 5τ, la respuesta alcanza aproximadamente:
- a) 99.3 % del valor final
- b) 63.2 % del valor final
- c) 50 %
- d) 100 % exacto
**Correcta: a** — Con e^(−5) ≈ 0.0067, queda cerca de 99.3 %.

### Caso práctico
**Enunciado:** En un circuito RL serie, V = 20 V, R = 10 Ω y L = 0.5 H. El interruptor se cierra en t = 0 con corriente inicial cero. Halla τ, i(t) y la corriente a t = τ.
**Solución:**
- **τ = L/R = 0.5 / 10 = 0.05 s**
- **i(0⁺) = 0** (el inductor conserva su corriente)
- **i(∞) = V/R = 20 / 10 = 2 A**
- **i(t) = 2(1 − e^(−20t)) A**
- A t = τ: **i = 2(1 − 0.368) ≈ 1.26 A**; régimen estable a ≈ **0.25 s**

### Resumen para el examen
- **w_C = ½Cv²**, **w_L = ½Li²**
- **v_C** e **i_L** no saltan
- **τ_RC = RC** · **τ_RL = L/R**
- **x(t) = x(∞) + [x(0⁺) − x(∞)]e^(−t/τ)**
- Estable a ≈ **5τ**
> Narración: Para llevar al examen: la energía del capacitor es un medio C V cuadrado, y la del inductor un medio L I cuadrado. El voltaje del capacitor y la corriente del inductor no saltan. Tau es R C en un circuito R C, y L entre R en un R L. La respuesta completa es el valor final más la diferencia inicial por la exponencial, y el régimen estable llega a unas cinco constantes de tiempo.

## 06 - Circuitos RLC de segundo orden
*Spec:* `specs/Circuitos Eléctricos 2 - 06 - Circuitos RLC de segundo orden.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Circuitos RLC de segundo orden
*Respuesta natural: sobreamortiguada, crítica y subamortiguada*
<sub>Circuitos 2 · Tema 6</sub>
> Narración: En este video vemos los circuitos R L C de segundo orden: su ecuación característica y los tres tipos de respuesta natural, según el amortiguamiento.

### Circuitos de doble energía
- Tienen **dos elementos que almacenan energía**: L y C
- La ecuación diferencial es de **segundo orden**
- Respuesta total = **forzada + natural**
- Dos condiciones iniciales: **v_C(0⁺)** e **i_L(0⁺)**
- Existe la **dualidad** serie ↔ paralelo
> Narración: Los circuitos R L C tienen dos elementos que almacenan energía, la bobina y el capacitor, así que la ecuación diferencial es de segundo orden. La respuesta total es la suma de la forzada y la natural. Se necesitan dos condiciones iniciales: el voltaje del capacitor y la corriente del inductor. Y existe la dualidad entre el circuito serie y el paralelo.

### Parámetros del RLC serie
- Ecuación característica: `s² + (R/L)·s + 1/(LC) = 0` — Sus raíces s₁ y s₂ determinan la respuesta
- Coeficiente de amortiguamiento: `α = R / (2L)` — En paralelo: α = 1 / (2RC)
- Frecuencia natural: `ω₀ = 1 / √(LC)` — Raíces: s = −α ± √(α² − ω₀²)
> Narración: La ecuación característica del R L C serie es s cuadrado más R entre L por s, más uno entre L C, igual a cero. El coeficiente de amortiguamiento alfa es R entre dos L, y en paralelo es uno entre dos R C. La frecuencia natural omega cero es uno entre raíz de L C. Las raíces son menos alfa, más o menos la raíz de alfa cuadrado menos omega cero cuadrado.

### Tres tipos de respuesta
| Caso | Condición | Raíces | Respuesta |
|---|---|---|---|
| Sobreamortiguada | α > ω₀ | Reales distintas | A₁e^(s₁t) + A₂e^(s₂t) |
| Crítica | α = ω₀ | Real doble | (A₁ + A₂t)e^(−αt) |
| Subamortiguada | α < ω₀ | Complejas | e^(−αt)(A cos ω_d t + B sen ω_d t) |

*Nota:* ω_d = √(ω₀² − α²) · solo la subamortiguada oscila
> Narración: Si alfa es mayor que omega cero, la respuesta es sobreamortiguada: dos raíces reales distintas y dos exponenciales decrecientes. Si son iguales, es críticamente amortiguada, con una raíz real doble. Y si alfa es menor, es subamortiguada: raíces complejas y una oscilación que decae, con frecuencia omega d igual a la raíz de omega cero cuadrado menos alfa cuadrado. Solo la subamortiguada oscila.

### Cómo resolver un RLC
1. **Calcular α y ω₀**
2. **Comparar para saber el caso de amortiguamiento**
3. **Obtener las raíces de la ecuación característica**
4. **Respuesta total = forzada + natural**
5. **Hallar constantes con v_C(0⁺) e i_L(0⁺)**
> Narración: Primero se calculan alfa y omega cero. Se comparan para saber el caso de amortiguamiento y se obtienen las raíces de la ecuación característica. La respuesta total es la forzada más la natural, y finalmente se hallan las constantes con las dos condiciones iniciales, el voltaje del capacitor y la corriente del inductor.

### Quiz: Si α < ω₀ en un RLC, la respuesta es:
- a) Sobreamortiguada
- b) Críticamente amortiguada
- c) Subamortiguada (oscilatoria)
- d) Inestable
**Correcta: c** — Con α < ω₀ las raíces son complejas y la respuesta oscila.

### Quiz: La frecuencia natural de un RLC serie es:
- a) 1 / √(LC)
- b) R / 2L
- c) √(LC)
- d) 1 / (RC)
**Correcta: a** — ω₀ = 1 / √(LC).

### Quiz: Un RLC serie con L = 0.1 H y C = 1 mF es críticamente amortiguado con R igual a:
- a) 10 Ω
- b) 40 Ω
- c) 5 Ω
- d) 20 Ω
**Correcta: d** — R_crítica = 2√(L/C) = 2 · 10 = 20 Ω.

### Caso práctico
**Enunciado:** Un RLC serie tiene R = 40 Ω, L = 0.1 H y C = 1 mF. Determina α, ω₀, el tipo de respuesta y las raíces.
**Solución:**
- **α = R / 2L = 40 / 0.2 = 200 s⁻¹**
- **ω₀ = 1/√(LC) = 1/√(10⁻⁴) = 100 rad/s**
- **α > ω₀** → respuesta **sobreamortiguada**
- s = −200 ± √(200² − 100²) = −200 ± 173.2
- **s₁ ≈ −26.8** y **s₂ ≈ −373.2**; R crítica = **20 Ω**

### Resumen para el examen
- RLC = **segundo orden**, 2 condiciones iniciales
- **α = R/2L** · **ω₀ = 1/√(LC)**
- **α > ω₀**: sobre · **α = ω₀**: crítica · **α < ω₀**: sub
- Solo la **subamortiguada** oscila, con **ω_d**
- Total = **forzada + natural**
> Narración: Para llevar al examen: el R L C es de segundo orden y necesita dos condiciones iniciales. Alfa es R entre dos L y omega cero es uno entre raíz de L C. Si alfa es mayor, es sobreamortiguada; si es igual, crítica; y si es menor, subamortiguada, la única que oscila con omega d. La respuesta total es la forzada más la natural.

## 07 - Transformada de Laplace y el circuito transformado
*Spec:* `specs/Circuitos Eléctricos 2 - 07 - Transformada de Laplace y el circuito transformado.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Transformada de Laplace y el circuito transformado
*Pasar de ecuaciones diferenciales a álgebra*
<sub>Circuitos 2 · Tema 7</sub>
> Narración: En este video vemos la transformada de Laplace y cómo se usa para resolver circuitos: se transforma el circuito al dominio s, se resuelve con álgebra y se regresa al tiempo.

### Definición y propiedades
- Transformada de Laplace: `F(s) = ∫₀^∞ f(t) · e^(−st) dt` — s = σ + jω · convierte el tiempo en frecuencia compleja
- Derivada: `L{ f′(t) } = s·F(s) − f(0)` — Aquí entran las condiciones iniciales
- Integral: `L{ ∫f dt } = F(s) / s` — Linealidad: L{a·f + b·g} = a·F + b·G
> Narración: La transformada de Laplace es la integral de cero a infinito de f de t por e a la menos s t. La transformada de una derivada es s por F de s menos f de cero, y ahí entran las condiciones iniciales. La de una integral es F de s entre s. Y es lineal.

### Pares básicos
| f(t) | F(s) |
|---|---|
| δ(t) impulso | 1 |
| u(t) escalón | 1 / s |
| t rampa | 1 / s² |
| e^(−at) | 1 / (s + a) |
| sen ωt | ω / (s² + ω²) |
| cos ωt | s / (s² + ω²) |

*Nota:* Apréndelos: casi todos los problemas usan estos pares
> Narración: Los pares básicos: el impulso se transforma en uno. El escalón en uno entre s. La rampa en uno entre s cuadrado. La exponencial e a la menos a t en uno entre s más a. El seno en omega entre s cuadrado más omega cuadrado, y el coseno en s entre s cuadrado más omega cuadrado.

### El circuito transformado
| Elemento | En el dominio s | Fuente por condición inicial |
|---|---|---|
| Resistor R | R | Ninguna |
| Inductor L | sL | Fuente L·i(0) en serie |
| Capacitor C | 1 / (sC) | Fuente v(0)/s en serie |

*Nota:* Si las condiciones iniciales son cero, solo queda la impedancia
> Narración: En el circuito transformado, el resistor sigue siendo R. El inductor se vuelve una impedancia s L, con una fuente L por i de cero en serie. El capacitor se vuelve uno entre s C, con una fuente v de cero entre s en serie. Si las condiciones iniciales son cero, solo queda la impedancia.

### Cómo resolver con Laplace
1. **Hallar condiciones iniciales i_L(0⁻) y v_C(0⁻)**
2. **Dibujar el circuito transformado en s**
3. **Resolver con leyes de Kirchhoff (álgebra)**
4. **Descomponer en fracciones parciales**
5. **Transformada inversa: obtener f(t)**
> Narración: Primero se hallan las condiciones iniciales. Luego se dibuja el circuito transformado en el dominio s y se resuelve con las leyes de Kirchhoff, usando solo álgebra. Después se descompone en fracciones parciales y, con la transformada inversa y la tabla de pares, se obtiene la respuesta en el tiempo.

### Ventajas
**Método clásico**
- Resolver **ecuación diferencial**
- Constantes por **condiciones iniciales**
- Largo en orden 2 o más
- Hay que sumar forzada + natural
**Laplace**
- Solo **álgebra**
- Condiciones iniciales **ya incluidas**
- Da la respuesta **total** de una vez
- Sirve para DC, AC y otras excitaciones
> Narración: El método clásico exige resolver la ecuación diferencial, hallar constantes con las condiciones iniciales, y sumar la respuesta forzada con la natural. Con Laplace solo hay álgebra, las condiciones iniciales ya están incluidas, da la respuesta total de una vez, y sirve para corriente directa, alterna y otras excitaciones.

### Quiz: La transformada de Laplace del escalón unitario u(t) es:
- a) 1
- b) 1 / s
- c) 1 / s²
- d) s
**Correcta: b** — L{u(t)} = 1/s.

### Quiz: Un inductor con i(0) = 0 se representa en el dominio s como:
- a) 1 / (sL)
- b) L / s
- c) sC
- d) Una impedancia sL
**Correcta: d** — El inductor es una impedancia sL.

### Quiz: La transformada de la derivada f′(t) es:
- a) s·F(s) − f(0)
- b) F(s) / s
- c) s·F(s) + f(0)
- d) F(s) − f(0)
**Correcta: a** — L{f′} = sF(s) − f(0).

### Caso práctico
**Enunciado:** Un circuito RL serie (R = 10 Ω, L = 0.5 H) se conecta a un escalón de 20 V con i(0) = 0. Usa Laplace para hallar i(t).
**Solución:**
- Fuente: **V(s) = 20 / s**; impedancia: **Z(s) = 10 + 0.5s**
- **I(s) = V(s) / Z(s) = 20 / [s(10 + 0.5s)] = 40 / [s(s + 20)]**
- Fracciones parciales: **I(s) = 2/s − 2/(s + 20)**
- Inversa: **i(t) = 2 − 2e^(−20t) = 2(1 − e^(−20t)) A**
- Coincide con el método clásico: **τ = 0.05 s**

### Resumen para el examen
- **F(s) = ∫₀^∞ f(t)e^(−st) dt**
- **L{f′} = sF(s) − f(0)**
- Pares: **u → 1/s**, **e^(−at) → 1/(s+a)**
- **L → sL**, **C → 1/(sC)** con fuentes de condiciones iniciales
- Transformar → álgebra → **fracciones parciales** → inversa
> Narración: Para llevar al examen: la transformada de Laplace es la integral de f por e a la menos s t. La de una derivada es s F de s menos f de cero. El escalón es uno entre s y la exponencial es uno entre s más a. El inductor es s L y el capacitor uno entre s C, con fuentes por las condiciones iniciales. Y el proceso es transformar, resolver con álgebra, fracciones parciales e inversa.

## 08 - Función de transferencia, polos, ceros y estabilidad
*Spec:* `specs/Circuitos Eléctricos 2 - 08 - Función de transferencia, polos, ceros y estabilidad.json` · Fuente: diapositivas de clase

### Función de transferencia, polos, ceros y estabilidad
*Cómo la ubicación de los polos define la respuesta*
<sub>Circuitos 2 · Tema 8</sub>
> Narración: En este video vemos la función de transferencia, cómo se obtienen sus polos y ceros, y cómo la ubicación de los polos determina la estabilidad del sistema.

### Función de transferencia
- Definición: `H(s) = Y(s) / X(s)` — Salida entre entrada, con condiciones iniciales en cero
- Forma general: `H(s) = N(s) / D(s) = K (s − z₁)(s − z₂)… / (s − p₁)(s − p₂)…` — z = ceros · p = polos
- Respuesta al impulso: `h(t) = L⁻¹{ H(s) }` — Con entrada δ(t): Y(s) = H(s)
> Narración: La función de transferencia es la salida entre la entrada en el dominio s, con condiciones iniciales cero. Se escribe como un numerador entre un denominador. Las raíces del numerador son los ceros y las del denominador son los polos. Y la respuesta al impulso es la transformada inversa de H de s.

### Polos y ceros
**Ceros**
- Raíces del **numerador N(s)**
- Hacen **H(s) = 0**
- Moldean la respuesta
- No definen la estabilidad
**Polos**
- Raíces del **denominador D(s)**
- Hacen **H(s) → ∞**
- Definen **la respuesta libre**
- Determinan la **estabilidad**
> Narración: Los ceros son las raíces del numerador: hacen que H de s sea cero. Moldean la respuesta pero no definen la estabilidad. Los polos son las raíces del denominador: hacen que H de s tienda a infinito. Definen la respuesta libre y determinan la estabilidad. El orden del sistema es el grado del denominador.

### Respuesta libre según el polo
| Polo | Respuesta en el tiempo | Comportamiento |
|---|---|---|
| Real negativo (−a) | e^(−at) | Decae |
| Complejo (−σ ± jω) | e^(−σt) cos(ωt + φ) | Oscila y decae |
| Origen (0) | Constante | Marginal |
| Imaginario (± jω) | Senoidal | Oscila sin decaer |
| Semiplano derecho (+a) | e^(+at) | Crece: inestable |

*Nota:* Un polo en el semiplano derecho basta para inestabilidad
> Narración: Un polo real negativo da una exponencial que decae. Un par complejo con parte real negativa da una oscilación que decae. Un polo en el origen da una constante, y un par imaginario puro una oscilación sostenida: ambos son marginales. Un polo en el semiplano derecho da una exponencial creciente: el sistema es inestable. Con uno solo basta.

### Criterio de estabilidad
| Tipo de sistema | Polos |
|---|---|
| Estable (estrictamente) | Todos en el semiplano izquierdo (Re < 0) |
| Marginalmente estable | Simples sobre el eje jω; ninguno en el derecho |
| Inestable | Algún polo en el semiplano derecho, o polos repetidos en jω |

*Nota:* Estable: la respuesta al impulso tiende a cero con t → ∞
> Narración: Un sistema es estable si todos sus polos están en el semiplano izquierdo. Es marginalmente estable si tiene polos simples sobre el eje j omega y ninguno en el derecho. Y es inestable si algún polo está en el semiplano derecho, o si hay polos repetidos sobre el eje imaginario. Estable significa que la respuesta al impulso tiende a cero.

### Cómo analizar H(s)
1. **Factorizar numerador y denominador**
2. **Raíces del numerador = ceros**
3. **Raíces del denominador = polos**
4. **Orden = grado del denominador**
5. **Ubicar los polos: ¿están en Re < 0?**
> Narración: Primero se factorizan numerador y denominador. Las raíces del numerador son los ceros y las del denominador son los polos. El orden es el grado del denominador. Y finalmente se ubican los polos: si todos tienen parte real negativa, el sistema es estable.

### Quiz: Los polos de H(s) son las raíces de:
- a) El numerador
- b) La derivada
- c) El denominador
- d) La entrada
**Correcta: c** — Los polos son las raíces del denominador D(s).

### Quiz: Un sistema es estable si todos sus polos están:
- a) En el semiplano izquierdo
- b) En el semiplano derecho
- c) En el origen
- d) Repetidos sobre jω
**Correcta: a** — Estabilidad exige Re(p) < 0 para todos los polos.

### Quiz: H(s) = (s + 2) / [(s + 1)(s − 3)] es:
- a) Estable
- b) Marginalmente estable
- c) Críticamente amortiguado
- d) Inestable
**Correcta: d** — Tiene un polo en s = +3, en el semiplano derecho.

### Caso práctico
**Enunciado:** Dada H(s) = 10(s + 3) / [(s + 1)(s² + 2s + 5)], determina el orden, los ceros, los polos, la estabilidad y la ganancia en DC H(0).
**Solución:**
- **Orden 3** (grado del denominador: 1 + 2)
- **Cero**: s = −3
- **Polos**: s = −1 y s² + 2s + 5 = 0 → **s = −1 ± 2j**
- Todos con **Re = −1 < 0** → **sistema estable**
- **H(0) = 10 · 3 / (1 · 5) = 6**

### Resumen para el examen
- **H(s) = Y/X** = N(s)/D(s)
- **Ceros**: raíces de N · **Polos**: raíces de D
- **Orden** = grado de D(s)
- **Estable**: todos los polos con Re < 0
- Polo en el **semiplano derecho** = inestable
> Narración: Para llevar al examen: la función de transferencia es salida entre entrada, numerador entre denominador. Los ceros son las raíces del numerador y los polos las del denominador. El orden es el grado del denominador. Es estable si todos los polos tienen parte real negativa, y con un polo en el semiplano derecho es inestable.

## 09 - Diagramas de Bode y filtros pasivos
*Spec:* `specs/Circuitos Eléctricos 2 - 09 - Diagramas de Bode y filtros pasivos.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Diagramas de Bode y filtros pasivos
*Respuesta en frecuencia: magnitud, fase y frecuencia de corte*
<sub>Circuitos 2 · Tema 9</sub>
> Narración: En este video vemos los diagramas de Bode y los filtros pasivos: cómo se grafica la respuesta en frecuencia, qué es la frecuencia de corte, y los cuatro tipos de filtro.

### Respuesta en frecuencia
- Se evalúa H(s) en s = jω: `H(jω) = |H(jω)| ∠ φ(ω)` — Magnitud y fase en función de la frecuencia
- Magnitud en decibeles: `|H|_dB = 20 · log₁₀ |H(jω)|` — Eje horizontal en escala logarítmica (década)
- Frecuencia de corte: `|H(jω_c)| = |H|_max / √2   (−3 dB)` — RC: ω_c = 1/(RC) · RL: ω_c = R/L
> Narración: La respuesta en frecuencia se obtiene evaluando H de s en s igual a j omega: da una magnitud y una fase en función de la frecuencia. La magnitud se expresa en decibeles, veinte por el logaritmo, con el eje horizontal en escala logarítmica. La frecuencia de corte es donde la magnitud cae a uno entre raíz de dos de su máximo, o sea menos tres decibeles. En un R C vale uno entre R C, y en un R L, R entre L.

### Reglas de Bode (aproximación asintótica)
| Elemento | Magnitud | Fase |
|---|---|---|
| Polo en ω_c | 0 dB hasta ω_c y luego −20 dB/década | 0° → −90° (−45° en ω_c) |
| Cero en ω_c | 0 dB hasta ω_c y luego +20 dB/década | 0° → +90° (+45° en ω_c) |
| Constante K | 20 log K (recta horizontal) | 0° |
| Polo en el origen (1/s) | −20 dB/década por todo el eje | −90° |

*Nota:* Con varios polos y ceros, las pendientes se suman
> Narración: Un polo en la frecuencia de corte mantiene cero decibeles hasta ahí y luego baja veinte decibeles por década; la fase va de cero a menos noventa grados, con menos cuarenta y cinco en la frecuencia de corte. Un cero hace lo contrario: sube veinte decibeles por década y la fase va a más noventa. Una constante es una recta horizontal de veinte log K. Y con varios polos y ceros, las pendientes se suman.

### Los cuatro filtros pasivos
| Filtro | Pasa | Ejemplo con R, C |
|---|---|---|
| Pasabajas | Frecuencias bajas | Salida en el capacitor |
| Pasaaltas | Frecuencias altas | Salida en el resistor (con C en serie) |
| Pasabanda | Una banda alrededor de ω₀ | RLC serie, salida en R |
| Rechazabanda | Todo menos una banda | RLC serie, salida en L + C |

*Nota:* Pasivos: solo R, L y C; no amplifican
> Narración: El pasabajas deja pasar las frecuencias bajas, por ejemplo con la salida en el capacitor. El pasaaltas deja pasar las altas, con la salida en el resistor y el capacitor en serie. El pasabanda deja pasar una banda alrededor de omega cero, con un R L C serie y la salida en el resistor. Y el rechazabanda deja pasar todo menos una banda. Son pasivos: usan solo R, L y C, y no amplifican.

### Filtros de primer orden y pasabanda
- Pasabajas RC: `H(s) = 1 / (1 + sRC)` — Ganancia 1 en DC; cae −20 dB/década tras ω_c
- Pasaaltas RC: `H(s) = sRC / (1 + sRC)` — Ganancia 0 en DC; llega a 1 en alta frecuencia
- Pasabanda RLC serie: `ω₀ = 1/√(LC) · Q = ω₀L/R · BW = R/L` — BW = ancho de banda en rad/s; Q = ω₀ / BW
> Narración: El pasabajas R C tiene H de s igual a uno entre uno más s R C: ganancia uno en corriente directa, y cae veinte decibeles por década después de la frecuencia de corte. El pasaaltas tiene s R C en el numerador: ganancia cero en corriente directa y uno en alta frecuencia. En un pasabanda R L C serie, la frecuencia central es uno entre raíz de L C, el factor de calidad es omega cero L entre R, y el ancho de banda es R entre L.

### Quiz: En la frecuencia de corte de un filtro de primer orden, la ganancia es:
- a) 0 dB
- b) −3 dB
- c) −20 dB
- d) −6 dB
**Correcta: b** — En ω_c la magnitud vale 1/√2, es decir −3 dB.

### Quiz: Un filtro RC con la salida tomada en el capacitor es:
- a) Pasabajas
- b) Pasaaltas
- c) Pasabanda
- d) Rechazabanda
**Correcta: a** — Deja pasar las bajas y atenúa las altas: pasabajas.

### Quiz: Tras un polo, la pendiente de la magnitud en un diagrama de Bode es:
- a) +20 dB/década
- b) −40 dB/década
- c) 0 dB/década
- d) −20 dB/década
**Correcta: d** — Cada polo aporta −20 dB por década.

### Caso práctico
**Enunciado:** Un filtro RC pasabajas tiene R = 1 kΩ y C = 1 microfaradio. Halla ω_c, f_c, y la magnitud y fase a ω = 10 000 rad/s.
**Solución:**
- **ω_c = 1/(RC) = 1 / (1000 · 10⁻⁶) = 1000 rad/s**
- **f_c = ω_c / 2π ≈ 159 Hz**
- A ω = 10 000: ω/ω_c = 10 → **|H| = 1/√(1 + 100) ≈ 0.0995**
- **|H|_dB = 20 log(0.0995) ≈ −20 dB** (una década sobre ω_c)
- **Fase = −arctan(10) ≈ −84.3°**

### Resumen para el examen
- **H(jω)**: magnitud en **dB = 20 log|H|** y fase
- **ω_c**: ganancia **−3 dB**; RC → 1/(RC)
- Polo: **−20 dB/década**, fase 0° → −90°
- Cero: **+20 dB/década**, fase 0° → +90°
- Filtros: **pasabajas, pasaaltas, pasabanda, rechazabanda**
> Narración: Para llevar al examen: la respuesta en frecuencia es H de j omega, con magnitud en decibeles y fase. En la frecuencia de corte la ganancia es menos tres decibeles. Un polo baja veinte decibeles por década y lleva la fase de cero a menos noventa; un cero hace lo contrario. Y los filtros son pasabajas, pasaaltas, pasabanda y rechazabanda.

## 10 - Redes de dos puertos: parámetros z y y
*Spec:* `specs/Circuitos Eléctricos 2 - 10 - Redes de dos puertos: parámetros z y y.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Redes de dos puertos: parámetros z y y
*Impedancia a circuito abierto, admitancia a cortocircuito*
<sub>Circuitos 2 · Tema 10</sub>
> Narración: En este video vemos las redes de dos puertos y dos de sus descripciones: los parámetros z, de impedancia, y los parámetros y, de admitancia.

### ¿Qué es un dos puertos?
- Red con **dos pares de terminales**: puerto 1 (entrada) y puerto 2 (salida)
- Variables: **V₁, I₁, V₂, I₂** (corrientes entrando al puerto)
- Solo importa la relación **entre los puertos**, no el interior
- Se describe con una **matriz de parámetros**
- Hay parámetros **z, y, h y de transmisión (ABCD)**
> Narración: Una red de dos puertos tiene dos pares de terminales: el puerto uno, de entrada, y el puerto dos, de salida. Las variables son los voltajes V uno y V dos, y las corrientes I uno e I dos, entrando a cada puerto. Solo importa la relación entre los puertos, no el interior, y se describe con una matriz de parámetros. Hay parámetros z, y, h y de transmisión.

### Parámetros z (impedancia)
- Ecuaciones: `V₁ = z₁₁·I₁ + z₁₂·I₂   ·   V₂ = z₂₁·I₁ + z₂₂·I₂` — Las corrientes son las variables independientes
- Cómo se miden (circuito abierto): `z₁₁ = V₁/I₁ |I₂=0  ·  z₂₁ = V₂/I₁ |I₂=0` — z₂₂ = V₂/I₂ |I₁=0  ·  z₁₂ = V₁/I₂ |I₁=0
- Casos especiales: `Recíproca: z₁₂ = z₂₁  ·  Simétrica: z₁₁ = z₂₂` — Sin fuentes dependientes → recíproca
> Narración: En los parámetros z, los voltajes dependen de las corrientes: V uno es z once I uno más z doce I dos, y V dos es z veintiuno I uno más z veintidós I dos. Se miden con un puerto en circuito abierto: z once es V uno entre I uno con I dos igual a cero. La red es recíproca si z doce es igual a z veintiuno, y simétrica si además z once es igual a z veintidós.

### Parámetros y (admitancia)
- Ecuaciones: `I₁ = y₁₁·V₁ + y₁₂·V₂   ·   I₂ = y₂₁·V₁ + y₂₂·V₂` — Los voltajes son las variables independientes
- Cómo se miden (cortocircuito): `y₁₁ = I₁/V₁ |V₂=0  ·  y₂₁ = I₂/V₁ |V₂=0` — y₂₂ = I₂/V₂ |V₁=0  ·  y₁₂ = I₁/V₂ |V₁=0
- Relación con z: `[y] = [z]⁻¹` — Recíproca: y₁₂ = y₂₁ · Simétrica: y₁₁ = y₂₂
> Narración: En los parámetros y, las corrientes dependen de los voltajes: I uno es y once V uno más y doce V dos, e I dos es y veintiuno V uno más y veintidós V dos. Se miden con un puerto en cortocircuito: y once es I uno entre V uno con V dos igual a cero. La matriz y es la inversa de la matriz z. La red es recíproca si y doce es igual a y veintiuno.

### z frente a y
| Parámetros | Ecuaciones | Condición de medición |
|---|---|---|
| z (impedancia) | V = [z]·I | Puerto opuesto en circuito abierto (I = 0) |
| y (admitancia) | I = [y]·V | Puerto opuesto en cortocircuito (V = 0) |

*Nota:* No todos los dos puertos tienen z o y: pueden no existir
> Narración: Los parámetros z relacionan voltajes con corrientes y se miden con el otro puerto en circuito abierto. Los parámetros y relacionan corrientes con voltajes y se miden con el otro puerto en cortocircuito. No todos los dos puertos tienen parámetros z o y: pueden no existir.

### Quiz: Para medir z₁₁ se debe dejar el puerto 2:
- a) En cortocircuito (V₂ = 0)
- b) En circuito abierto (I₂ = 0)
- c) Con I₁ = 0
- d) Con V₁ = 0
**Correcta: b** — z₁₁ = V₁/I₁ con I₂ = 0, es decir, el puerto 2 abierto.

### Quiz: Si z₁₂ = z₂₁, la red es:
- a) Simétrica
- b) Activa
- c) Sin pérdidas
- d) Recíproca
**Correcta: d** — Esa igualdad define una red recíproca.

### Quiz: La relación entre las matrices de parámetros y y z es:
- a) [y] = [z]⁻¹
- b) [y] = [z]ᵀ
- c) [y] = −[z]
- d) [y] = [z]
**Correcta: a** — La matriz y es la inversa de la matriz z.

### Caso práctico
**Enunciado:** Una red en T tiene Z_a = 2 Ω en serie en el puerto 1, Z_b = 3 Ω en serie en el puerto 2 y Z_c = 4 Ω en derivación. Halla los parámetros z y los parámetros y.
**Solución:**
- **z₁₁** = Z_a + Z_c = **6 Ω** · **z₂₂** = Z_b + Z_c = **7 Ω**
- **z₁₂ = z₂₁ = Z_c = 4 Ω** → red recíproca
- det[z] = 6·7 − 4·4 = **26**
- **y₁₁** = z₂₂/det = **0.269 S** · **y₂₂** = z₁₁/det = **0.231 S**
- **y₁₂ = y₂₁** = −z₁₂/det = **−0.154 S**

### Resumen para el examen
- Dos puertos: **V₁, I₁, V₂, I₂**
- **z**: V = [z]I, medición con puerto **abierto**
- **y**: I = [y]V, medición con puerto en **corto**
- **[y] = [z]⁻¹**
- **Recíproca**: z₁₂ = z₂₁; **simétrica**: z₁₁ = z₂₂
> Narración: Para llevar al examen: un dos puertos se describe con V uno, I uno, V dos e I dos. Los parámetros z se miden con el puerto opuesto abierto y los parámetros y con el puerto opuesto en cortocircuito. La matriz y es la inversa de la z. Y la red es recíproca si z doce es igual a z veintiuno, y simétrica si z once es igual a z veintidós.

## 11 - Amplificadores operacionales
*Spec:* `specs/Circuitos Eléctricos 2 - 11 - Amplificadores operacionales.json` · Fuente: diapositivas de clase

### Amplificadores operacionales
*Reglas de oro, configuraciones básicas, integrador y derivador*
<sub>Circuitos 2 · Tema 11</sub>
> Narración: En este video vemos los amplificadores operacionales: el amplificador ideal, sus reglas de oro con realimentación negativa, y las configuraciones básicas.

### El amplificador operacional ideal
| Característica | Ideal | Real |
|---|---|---|
| Ganancia de voltaje | Infinita | ≈ 200 000 |
| Impedancia de entrada | Infinita (no entra corriente) | ≈ 10^12 Ω (FET) |
| Impedancia de salida | Cero | Baja; máx. 5–25 mA |
| Ancho de banda | Infinito | Unos pocos MHz |

*Nota:* Dos entradas: inversora (−) y no inversora (+); una salida; alimentación V+ y V−
> Narración: El operacional ideal tiene ganancia infinita, impedancia de entrada infinita, de modo que no entra corriente, impedancia de salida cero y ancho de banda infinito. En la realidad la ganancia ronda doscientos mil, la entrada tiene unos diez a la doce ohms en tipos de FET, y el ancho de banda es de unos pocos megahertz. Tiene dos entradas, inversora y no inversora, y una salida.

### Realimentación y reglas de oro
- Sin realimentación: **V_out = A · (V⁺ − V⁻)** → satura casi siempre
- **Realimentación negativa** → estabilidad
- **Regla 1**: las entradas **no absorben corriente**
- **Regla 2**: la salida hace **V⁺ = V⁻** (diferencia cero)
- **Realimentación positiva** → se va a los rieles de alimentación
> Narración: Sin realimentación, la salida es la ganancia por la diferencia entre las entradas, así que casi siempre satura. Con realimentación negativa el circuito se estabiliza, y se cumplen dos reglas de oro: las entradas no absorben corriente, y la salida hace lo necesario para que la diferencia entre ambas entradas sea cero. La realimentación positiva, en cambio, lleva la salida a los rieles de alimentación.

### Amplificadores básicos
- Inversor: `V_out = −(R₂ / R₁) · V_in` — La entrada − es una tierra virtual; la ganancia es negativa
- No inversor: `V_out = (1 + R₂ / R₁) · V_in` — Ganancia ≥ 1 y positiva · seguidor: ganancia 1
- Sumador inversor: `V_out = −R_f · (V₁/R₁ + V₂/R₂)` — Si R₁ = R₂ = R_f: V_out = −(V₁ + V₂)
> Narración: En el inversor la entrada negativa es una tierra virtual y la salida es menos R dos entre R uno por la entrada. En el no inversor la ganancia es uno más R dos entre R uno, siempre positiva, y si se conecta la salida a la entrada negativa se obtiene un seguidor con ganancia uno. El sumador inversor suma las corrientes de cada entrada y da menos R f por la suma de cada voltaje entre su resistencia.

### Diferenciador e integrador
- Restador (diferencial): `V_out = (R₂ / R₁) · (V⁺ − V⁻)` — Con divisores R₁–R₂ iguales en ambas entradas
- Integrador (pasabajas): `V_out = −(1 / RC) · ∫ V_in dt` — Capacitor en la realimentación
- Diferenciador (pasaaltas): `V_out = −RC · dV_in / dt` — Capacitor en la entrada; amplifica el ruido de alta frecuencia
> Narración: El restador da la ganancia R dos entre R uno por la diferencia entre las entradas. El integrador, con un capacitor en la realimentación, da menos uno entre R C por la integral de la entrada, y se comporta como un pasabajas. El diferenciador, con el capacitor en la entrada, da menos R C por la derivada de la entrada, y actúa como un pasaaltas que amplifica el ruido de alta frecuencia.

### Cómo analizar un circuito con op-amp
1. **Verificar que haya realimentación negativa**
2. **Aplicar V⁺ = V⁻ (tierra virtual si V⁺ = 0)**
3. **Aplicar I⁺ = I⁻ = 0 (no entra corriente)**
4. **Escribir ley de nodos en la entrada inversora**
5. **Despejar V_out y revisar saturación (±V_cc)**
> Narración: Primero se verifica que haya realimentación negativa. Luego se aplica que el voltaje de las dos entradas es igual, con tierra virtual si la positiva está a tierra. Después se aplica que no entra corriente a las entradas, se escribe la ley de nodos en la entrada inversora, y se despeja la salida, revisando que no sature en el voltaje de alimentación.

### Quiz: La ganancia del amplificador inversor es:
- a) −R₂ / R₁
- b) 1 + R₂ / R₁
- c) R₂ / R₁
- d) −R₁ / R₂
**Correcta: a** — V_out = −(R₂/R₁)·V_in.

### Quiz: La ganancia del amplificador no inversor es:
- a) −R₂ / R₁
- b) R₂ / R₁
- c) 1 + R₂ / R₁
- d) 1 − R₂ / R₁
**Correcta: c** — V_out = (1 + R₂/R₁)·V_in.

### Quiz: Con realimentación negativa, la diferencia V⁺ − V⁻ del op-amp ideal es:
- a) V_cc
- b) Infinita
- c) 200 000 V
- d) 0 V
**Correcta: d** — La salida se ajusta hasta que V⁺ = V⁻.

### Caso práctico
**Enunciado:** Un amplificador inversor con R₁ = 2 kΩ y R₂ = 10 kΩ está alimentado con ±12 V. Calcula V_out para V_in = 0.5 V y para V_in = 3 V, y la salida de un no inversor con las mismas resistencias para V_in = 0.5 V.
**Solución:**
- Ganancia inversora: **−R₂/R₁ = −10k/2k = −5**
- V_in = 0.5 V → **V_out = −2.5 V**
- V_in = 3 V → −15 V calculados, pero **satura en ≈ −12 V**
- No inversor: ganancia **1 + 5 = 6** → **V_out = +3 V**
- El inversor invierte; el no inversor conserva el signo

### Resumen para el examen
- Ideal: **ganancia ∞**, **Z_in ∞**, **Z_out 0**
- Reglas de oro: **I = 0** y **V⁺ = V⁻**
- Inversor **−R₂/R₁** · No inversor **1 + R₂/R₁**
- Sumador, restador, **integrador**, **diferenciador**
- Revisar **saturación** en ±V_cc
> Narración: Para llevar al examen: el operacional ideal tiene ganancia infinita, impedancia de entrada infinita e impedancia de salida cero. Las reglas de oro son corriente cero en las entradas y V más igual a V menos. El inversor tiene ganancia menos R dos entre R uno, y el no inversor uno más R dos entre R uno. Existen el sumador, el restador, el integrador y el diferenciador, y hay que revisar la saturación en el voltaje de alimentación.

## 12 - Series y transformada de Fourier, armónicos y THD
*Spec:* `specs/Circuitos Eléctricos 2 - 12 - Series y transformada de Fourier, armónicos y THD.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Series y transformada de Fourier, armónicos y THD
*Formas de onda no senoidales y su espectro*
<sub>Circuitos 2 · Tema 12</sub>
> Narración: En este video vemos la serie de Fourier, que descompone una señal periódica en armónicos, la transformada de Fourier para señales no periódicas, y la distorsión armónica total, T H D.

### Serie de Fourier
- Forma trigonométrica: `f(t) = a₀ + Σ [ aₙ cos(nω₀t) + bₙ sen(nω₀t) ]` — ω₀ = 2π/T · a₀ = valor promedio (componente DC)
- Forma amplitud–fase: `f(t) = a₀ + Σ cₙ cos(nω₀t + φₙ)` — cₙ = √(aₙ² + bₙ²) · φₙ = −arctan(bₙ/aₙ)
- Coeficientes: `aₙ = (2/T)∫ f cos(nω₀t) dt  ·  bₙ = (2/T)∫ f sen(nω₀t) dt` — Integración sobre un período
> Narración: Toda señal periódica se descompone en una constante, el valor promedio, más una suma de cosenos y senos de frecuencias múltiplos de la fundamental omega cero. También se escribe como una suma de cosenos con amplitud c n y fase phi n. Los coeficientes se obtienen integrando la señal por el coseno o el seno sobre un período.

### Simetrías que simplifican
| Simetría | Condición | Qué contiene la serie |
|---|---|---|
| Par | f(−t) = f(t) | Solo cosenos (bₙ = 0) y a₀ |
| Impar | f(−t) = −f(t) | Solo senos (aₙ = 0, a₀ = 0) |
| Media onda | f(t + T/2) = −f(t) | Solo armónicos impares |

*Nota:* Detectar la simetría ahorra calcular coeficientes
> Narración: Si la señal es par, solo tiene cosenos y la constante. Si es impar, solo tiene senos y no tiene constante. Y si tiene simetría de media onda, solo contiene armónicos impares. Detectar la simetría ahorra calcular muchos coeficientes.

### Ejemplo: onda cuadrada de amplitud A (impar, media onda)
| Armónico | Amplitud | Con A = 10 V |
|---|---|---|
| 1 (fundamental) | 4A/π | 12.73 V |
| 3 | 4A/(3π) | 4.24 V |
| 5 | 4A/(5π) | 2.55 V |
| 7 | 4A/(7π) | 1.82 V |

*Nota:* Solo armónicos impares: la amplitud baja como 1/n
> Narración: Una onda cuadrada de amplitud A es impar y de media onda, así que solo tiene senos de armónicos impares. La amplitud de cada uno es cuatro A entre n pi. Con A de diez volts, la fundamental es doce punto setenta y tres, el tercero cuatro punto veinticuatro, el quinto dos punto cincuenta y cinco, y el séptimo uno punto ochenta y dos volts. La amplitud baja como uno entre n.

### Valor RMS, THD y respuesta de un circuito
- Valor RMS: `V_rms = √( a₀² + Σ cₙ²/2 )` — Con cₙ como amplitudes pico
- Distorsión armónica total: `THD = √( V₂² + V₃² + … ) / V₁` — V₁ = fundamental · Senoidal pura: THD = 0 %
- Respuesta de un circuito: `Superposición: se resuelve cada armónico con Z(jnω₀)` — Salida = suma de las respuestas en el tiempo
> Narración: El valor R M S es la raíz de la constante al cuadrado más la suma de los c n cuadrado entre dos. La distorsión armónica total es la raíz de la suma de los cuadrados de los armónicos superiores, entre la fundamental; una senoide pura tiene cero por ciento. Y para hallar la respuesta de un circuito se usa superposición: se resuelve cada armónico con la impedancia a n omega cero, y se suman las respuestas en el tiempo.

### Serie vs transformada
**Serie de Fourier**
- Para señales **periódicas**
- Espectro **discreto**: líneas en nω₀
- Coeficientes aₙ, bₙ o cₙ
- Suma de armónicos
**Transformada de Fourier**
- Para señales **no periódicas**
- Espectro **continuo**
- **F(ω) = ∫ f(t)·e^(−jωt) dt**
- Se obtiene como límite con T → ∞
> Narración: La serie de Fourier sirve para señales periódicas, tiene espectro discreto, con líneas en los múltiplos de omega cero, y es una suma de armónicos. La transformada de Fourier sirve para señales no periódicas, tiene espectro continuo, y es la integral de f de t por e a la menos j omega t. Se obtiene como el límite cuando el período tiende a infinito.

### Quiz: Una función par contiene en su serie de Fourier:
- a) Solo senos
- b) Solo cosenos y la constante
- c) Solo armónicos impares
- d) Solo fase
**Correcta: b** — Para f(−t) = f(t), bₙ = 0: quedan a₀ y los cosenos.

### Quiz: Una señal con simetría de media onda contiene:
- a) Armónicos pares
- b) Todos los armónicos
- c) Ninguno
- d) Solo armónicos impares
**Correcta: d** — La simetría de media onda elimina los armónicos pares.

### Quiz: La THD de una señal senoidal pura es:
- a) 0 %
- b) 100 %
- c) 50 %
- d) Infinita
**Correcta: a** — No tiene armónicos superiores, así que THD = 0 %.

### Caso práctico
**Enunciado:** Una onda cuadrada de 10 V de amplitud se aproxima con sus primeros cuatro armónicos (1, 3, 5 y 7). Calcula su THD con esos términos.
**Solución:**
- V₁ = 4·10/π ≈ **12.73 V**
- V₃ ≈ **4.24 V** · V₅ ≈ **2.55 V** · V₇ ≈ **1.82 V**
- Suma de cuadrados: 4.24² + 2.55² + 1.82² ≈ 18.0 + 6.5 + 3.3 = **27.8**
- √27.8 ≈ **5.27 V**
- **THD ≈ 5.27 / 12.73 ≈ 41 %** (con infinitos armónicos: ≈ 48 %)

### Resumen para el examen
- **Serie de Fourier**: a₀ + Σ(aₙ cos + bₙ sen) para señales periódicas
- **Par** → cosenos · **impar** → senos · **media onda** → impares
- **V_rms = √(a₀² + Σcₙ²/2)**
- **THD = √(ΣVₙ²)/V₁** (n ≥ 2)
- **Transformada**: para señales no periódicas, espectro continuo
> Narración: Para llevar al examen: la serie de Fourier descompone una señal periódica en constante, cosenos y senos. Par significa cosenos, impar senos, y media onda solo armónicos impares. El valor R M S es la raíz de a cero cuadrado más la suma de c n cuadrado entre dos. El T H D es la raíz de la suma de los armónicos superiores al cuadrado entre la fundamental. Y la transformada de Fourier sirve para señales no periódicas, con espectro continuo.

