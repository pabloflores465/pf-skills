# Robótica y Automatización de Procesos

Videos: 8. Nombre en las specs: Robótica y Automatización de Procesos.

## 01 - Transformaciones homogéneas y cinemática directa (DH)
*Spec:* `specs/Robótica y Automatización de Procesos - 01 - Transformaciones homogéneas y cinemática directa (DH).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Transformaciones homogéneas y cinemática directa (DH)
*De las variables articulares a la pose del efector final*
<sub>Robótica · Tema 1</sub>
> Narración: En este video vemos las matrices de rotación, las transformaciones homogéneas, y la notación de Denavit Hartenberg para calcular la cinemática directa de un brazo robótico.

### Rotaciones
- Rotación 2D (ángulo θ): `R(θ) = [[cosθ, −senθ], [senθ, cosθ]]` — Gira un vector en sentido antihorario
- Rotación 3D alrededor de z: `R_z(θ) = [[cosθ, −senθ, 0], [senθ, cosθ, 0], [0, 0, 1]]` — Análogas R_x(θ) y R_y(θ)
- Propiedades: `R⁻¹ = Rᵀ  ·  det(R) = +1` — Matrices ortogonales: no cambian longitudes ni ángulos
> Narración: La matriz de rotación en dos dimensiones tiene coseno y menos seno en la primera fila, y seno y coseno en la segunda. En tres dimensiones, la rotación alrededor de z añade un uno en la diagonal. Las matrices de rotación son ortogonales: su inversa es su transpuesta y su determinante es uno, así que no cambian longitudes ni ángulos.

### Transformación homogénea 4×4
- Estructura: `T = [[R, p], [0 0 0, 1]]` — R: rotación 3×3 · p: traslación 3×1
- Aplicación a un punto: `[x′ y′ z′ 1]ᵀ = T · [x y z 1]ᵀ` — Equivale a x′ = R·x + p
- Cadena de eslabones: `T₀ₙ = T₀₁ · T₁₂ · … · T₍ₙ₋₁₎ₙ` — El orden importa: el producto no es conmutativo
> Narración: La transformación homogénea es una matriz de cuatro por cuatro con la rotación arriba a la izquierda, la traslación a la derecha y una fila de ceros y un uno. Al aplicarla a un punto, se obtiene R por el punto más p. Para un robot con varios eslabones se multiplican las transformaciones en cadena, y el orden importa porque el producto no es conmutativo.

### Parámetros de Denavit–Hartenberg
| Parámetro | Significado | Se mide |
|---|---|---|
| θᵢ | Ángulo articular | Giro alrededor de z_(i−1) |
| dᵢ | Desplazamiento del eslabón | Traslación a lo largo de z_(i−1) |
| aᵢ | Longitud del eslabón | Traslación a lo largo de x_i |
| αᵢ | Torsión del eslabón | Giro alrededor de x_i |

*Nota:* Articulación de revolución: θ es variable · prismática: d es variable
> Narración: La notación de Denavit Hartenberg describe cada eslabón con cuatro parámetros. Theta es el ángulo articular, el giro alrededor de z. D es el desplazamiento a lo largo de z. A es la longitud del eslabón, a lo largo de x. Y alfa es la torsión, el giro alrededor de x. En una articulación de revolución la variable es theta, y en una prismática la variable es d.

### Cinemática directa con DH
1. **Asignar ejes z a cada articulación**
2. **Asignar ejes x y orígenes de cada marco**
3. **Llenar la tabla DH (θ, d, a, α)**
4. **Calcular A_i = Rot_z(θ)·Trans_z(d)·Trans_x(a)·Rot_x(α)**
5. **Multiplicar T₀ₙ = A₁·A₂·…·Aₙ: pose del efector final**
> Narración: Primero se asignan los ejes z a cada articulación. Luego los ejes x y los orígenes de cada marco, y se llena la tabla con los cuatro parámetros de cada eslabón. Para cada uno se calcula la matriz A i, como rotación en z por theta, traslación en z por d, traslación en x por a y rotación en x por alfa. Y se multiplican todas: el resultado da la posición y orientación del efector final.

### Ejemplo: brazo plano de 2 articulaciones (l₁ = 1 m, l₂ = 0.5 m)
| Resultado | Fórmula |
|---|---|
| x del efector | l₁·cosθ₁ + l₂·cos(θ₁ + θ₂) |
| y del efector | l₁·senθ₁ + l₂·sen(θ₁ + θ₂) |
| Orientación | φ = θ₁ + θ₂ |
| θ₁ = 30°, θ₂ = 60° | x ≈ 0.866 m · y = 1.0 m |

*Nota:* Cinemática directa: variables articulares → pose del efector
> Narración: En un brazo plano de dos articulaciones, con eslabones de uno y medio metro, la posición del efector es x igual a l uno coseno theta uno, más l dos coseno de theta uno más theta dos, y y igual a l uno seno theta uno más l dos seno de la suma. La orientación es theta uno más theta dos. Con treinta y sesenta grados salen x de cero punto ochocientos sesenta y seis metros y y de un metro.

### Quiz: El determinante de una matriz de rotación es:
- a) 0
- b) −1
- c) +1
- d) Depende del ángulo
**Correcta: c** — Las matrices de rotación propias tienen det(R) = +1.

### Quiz: La inversa de una matriz de rotación es:
- a) Su transpuesta
- b) Su opuesta
- c) Ella misma
- d) Su determinante
**Correcta: a** — R⁻¹ = Rᵀ, por ser ortogonal.

### Quiz: En DH, el parámetro que representa la longitud del eslabón es:
- a) θ
- b) d
- c) α
- d) a
**Correcta: d** — aᵢ es la longitud del eslabón, medida a lo largo de x.

### Caso práctico
**Enunciado:** Un brazo plano tiene l₁ = 1 m y l₂ = 0.5 m, con θ₁ = 30° y θ₂ = 60°. Calcula la posición del efector final y su orientación. Luego aplica una rotación de 90° en z con traslación p = (2, 1, 0) al punto (1, 0, 0).
**Solución:**
- **x** = 1·cos30° + 0.5·cos90° = 0.866 + 0 = **0.866 m**
- **y** = 1·sen30° + 0.5·sen90° = 0.5 + 0.5 = **1.0 m**
- **Orientación** φ = 30° + 60° = **90°**
- Punto: R_z(90°)·(1,0,0) = **(0, 1, 0)**
- Más traslación: (0,1,0) + (2,1,0) = **(2, 2, 0)**

### Resumen para el examen
- **R⁻¹ = Rᵀ** y **det R = +1**
- **T = [[R, p],[0, 1]]**; cadena **T₀ₙ = T₀₁·T₁₂·…**
- DH: **θ, d, a, α**
- **Cinemática directa**: articulaciones → pose del efector
- Brazo 2R: **x = l₁cosθ₁ + l₂cos(θ₁+θ₂)**
> Narración: Para llevar al examen: las rotaciones cumplen R inversa igual a R transpuesta y determinante uno. La transformación homogénea combina rotación y traslación, y las cadenas se multiplican en orden. Los cuatro parámetros de Denavit Hartenberg son theta, d, a y alfa. La cinemática directa lleva de las variables articulares a la pose del efector final.

## 02 - Cinemática inversa, Jacobiano y robots móviles
*Spec:* `specs/Robótica y Automatización de Procesos - 02 - Cinemática inversa, Jacobiano y robots móviles.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Cinemática inversa, Jacobiano y robots móviles
*De la posición deseada a los ángulos, y de los ángulos a las velocidades*
<sub>Robótica · Tema 2</sub>
> Narración: En este video vemos la cinemática inversa de un brazo, la matriz Jacobiana que relaciona velocidades articulares con velocidades del efector, y la cinemática de robots móviles.

### Directa e inversa
**Cinemática directa**
- **Entrada**: ángulos articulares
- **Salida**: posición y orientación del efector
- Solución **única**
- Se resuelve multiplicando matrices
**Cinemática inversa**
- **Entrada**: pose deseada del efector
- **Salida**: ángulos articulares
- Puede haber **varias soluciones o ninguna**
- Métodos **analíticos** y **numéricos**
> Narración: La cinemática directa parte de los ángulos articulares y da la pose del efector, con una solución única. La cinemática inversa parte de la pose deseada y busca los ángulos. Puede tener varias soluciones o ninguna, y se resuelve con métodos analíticos o numéricos.

### Cinemática inversa del brazo plano 2R
- Segunda articulación: `cosθ₂ = (x² + y² − l₁² − l₂²) / (2·l₁·l₂)` — Alcanzable solo si −1 ≤ cosθ₂ ≤ 1 · θ₂ = ± arccos(·)
- Primera articulación: `θ₁ = atan2(y, x) − atan2(l₂·senθ₂, l₁ + l₂·cosθ₂)` — Dos soluciones: codo abajo (θ₂ > 0) y codo arriba (θ₂ < 0)
- Espacio de trabajo: `|l₁ − l₂| ≤ √(x² + y²) ≤ l₁ + l₂` — Fuera de este anillo no hay solución
> Narración: Para el brazo plano de dos articulaciones, el coseno de theta dos es x cuadrado más y cuadrado menos l uno cuadrado menos l dos cuadrado, entre dos l uno l dos. Solo es alcanzable si está entre menos uno y uno. Theta uno es el arco tangente de y entre x, menos el arco tangente de l dos seno theta dos entre l uno más l dos coseno theta dos. Hay dos soluciones, codo abajo y codo arriba. Y el espacio de trabajo es un anillo entre la diferencia y la suma de los eslabones.

### Jacobiano
- Relación de velocidades: `v = J(q) · q̇` — v: velocidad del efector · q̇: velocidades articulares
- Jacobiano del brazo 2R: `J = [[−l₁s₁ − l₂s₁₂, −l₂s₁₂], [l₁c₁ + l₂c₁₂, l₂c₁₂]]` — s₁₂ = sen(θ₁ + θ₂) · c₁₂ = cos(θ₁ + θ₂)
- Singularidades: `det J = l₁·l₂·senθ₂ = 0  →  θ₂ = 0 o π` — Brazo extendido o plegado: se pierde un grado de libertad
> Narración: El Jacobiano relaciona las velocidades articulares con la velocidad del efector: v es J por q punto. Para el brazo de dos articulaciones tiene la forma de la pantalla, con senos y cosenos de theta uno y de la suma. Su determinante es l uno por l dos por seno de theta dos. Las singularidades ocurren cuando es cero, o sea con theta dos igual a cero o pi: el brazo extendido o plegado, donde se pierde un grado de libertad.

### Robot móvil de tracción diferencial
| Variable | Fórmula | Con v_R = 0.6, v_L = 0.4 m/s, L = 0.5 m |
|---|---|---|
| Velocidad lineal | v = (v_R + v_L) / 2 | 0.5 m/s |
| Velocidad angular | ω = (v_R − v_L) / L | 0.4 rad/s |
| Modelo | ẋ = v·cosφ · ẏ = v·senφ · φ̇ = ω | Avanza y gira a la izquierda |

*Nota:* Radio de giro R = v/ω · mismas velocidades → línea recta
> Narración: En un robot de tracción diferencial, la velocidad lineal es el promedio de las velocidades de las ruedas, y la angular es la diferencia entre la derecha y la izquierda, entre la distancia L entre ruedas. El modelo es x punto igual a v coseno phi, y punto igual a v seno phi, y phi punto igual a omega. Con zero punto seis y cero punto cuatro metros por segundo y L de cero punto cinco, v es cero punto cinco y omega cero punto cuatro radianes por segundo. Si las ruedas van igual, avanza en línea recta.

### Holonómicos y no holonómicos
**Holonómico**
- Se puede mover **en cualquier dirección** instantáneamente
- Ej.: ruedas **omnidireccionales o mecanum**
- Grados de libertad controlables = grados de libertad totales
**No holonómico**
- **Restricciones** en la velocidad (no se mueve de lado)
- Ej.: **tracción diferencial**, auto
- Requiere **maniobras** para llegar a cualquier pose
> Narración: Un robot holonómico puede moverse instantáneamente en cualquier dirección, por ejemplo con ruedas omnidireccionales. Un robot no holonómico, como el de tracción diferencial o un auto, tiene restricciones en la velocidad: no se mueve de lado, y necesita maniobras para llegar a cualquier pose.

### Quiz: La cinemática inversa de un brazo 2R suele tener:
- a) Una única solución siempre
- b) Hasta dos soluciones (codo arriba y abajo)
- c) Infinitas soluciones siempre
- d) Ninguna solución
**Correcta: b** — Hay dos configuraciones: codo arriba y codo abajo.

### Quiz: Un robot está en una singularidad cuando:
- a) La velocidad es cero
- b) Los eslabones son iguales
- c) El efector no se mueve
- d) det(J) = 0
**Correcta: d** — Con det(J) = 0 se pierde un grado de libertad.

### Quiz: La velocidad lineal de un robot diferencial es:
- a) (v_R + v_L) / 2
- b) v_R − v_L
- c) (v_R − v_L) / L
- d) v_R · v_L
**Correcta: a** — v es el promedio de las velocidades de las ruedas.

### Caso práctico
**Enunciado:** Un brazo plano 2R con l₁ = l₂ = 1 m debe llegar al punto (1, 1). Halla θ₁ y θ₂ para codo abajo y codo arriba, y verifica si hay singularidad.
**Solución:**
- cosθ₂ = (1 + 1 − 1 − 1) / 2 = **0** → θ₂ = **±90°**
- **Codo abajo**: θ₂ = +90° → θ₁ = 45° − atan2(1, 1) = 45° − 45° = **0°**
- **Codo arriba**: θ₂ = −90° → θ₁ = 45° − atan2(−1, 1) = 45° + 45° = **90°**
- Verificación codo abajo: x = 1 + 0 = 1 · y = 0 + 1 = 1 ✓
- det J = l₁l₂senθ₂ = ±1 ≠ 0 → **sin singularidad**

### Resumen para el examen
- **Inversa**: pose → ángulos; **varias soluciones**
- 2R: **cosθ₂ = (x²+y²−l₁²−l₂²)/(2l₁l₂)**
- **v = J·q̇**; singularidad cuando **det J = 0**
- Diferencial: **v = (v_R+v_L)/2**, **ω = (v_R−v_L)/L**
- **Holonómico** vs **no holonómico**
> Narración: Para llevar al examen: la cinemática inversa parte de la pose y busca los ángulos, con varias soluciones posibles. En el brazo de dos articulaciones, el coseno de theta dos sale de la ley de cosenos. El Jacobiano relaciona velocidades y hay singularidad cuando su determinante es cero. En un robot diferencial, v es el promedio de las ruedas y omega su diferencia entre L. Y los robots pueden ser holonómicos o no holonómicos.

## 03 - Sistemas embebidos y fundamentos de control
*Spec:* `specs/Robótica y Automatización de Procesos - 03 - Sistemas embebidos y fundamentos de control.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Sistemas embebidos y fundamentos de control
*Microcontroladores, PLC, FPGA, lazo abierto y cerrado*
<sub>Robótica · Tema 3</sub>
> Narración: En este video vemos los sistemas embebidos, microcontroladores, P L C y F P G A, y los fundamentos de control: lazo abierto y cerrado, funciones de transferencia y diagramas de bloques.

### Plataformas embebidas
| Plataforma | Qué es | Uso típico |
|---|---|---|
| Microcontrolador | CPU + memoria + periféricos en un chip | Arduino, STM32, ESP32: robots y prototipos |
| PLC | Controlador industrial robusto, E/S de 24 V | Automatización de planta (lógica ladder) |
| FPGA | Lógica reconfigurable en hardware | Procesamiento paralelo y alta velocidad |

*Nota:* Un sistema embebido es un computador dedicado a una función específica
> Narración: Un sistema embebido es un computador dedicado a una función específica. El microcontrolador integra procesador, memoria y periféricos en un chip, como Arduino, S T M treinta y dos o E S P treinta y dos, y se usa en robots y prototipos. El P L C es un controlador industrial robusto con entradas y salidas de veinticuatro volts, programado en lógica ladder. Y la F P G A es lógica reconfigurable en hardware, ideal para procesamiento paralelo y alta velocidad.

### Lazo abierto y lazo cerrado
**Lazo abierto**
- **No mide** la salida
- Sin retroalimentación
- Simple y barato
- Sensible a **perturbaciones**
- Ej.: tostadora con temporizador
**Lazo cerrado**
- **Mide** la salida y la compara con la referencia
- **Retroalimentación**: e = r − y
- Corrige **perturbaciones**
- Riesgo de inestabilidad
- Ej.: horno con termostato
> Narración: En lazo abierto no se mide la salida: es simple y barato, pero sensible a perturbaciones, como una tostadora con temporizador. En lazo cerrado se mide la salida y se compara con la referencia: el error es referencia menos salida. Corrige perturbaciones, pero puede volverse inestable. Un ejemplo es un horno con termostato.

### Funciones de transferencia y diagramas de bloques
- Función de transferencia: `G(s) = Y(s) / U(s)` — Salida entre entrada, condiciones iniciales cero
- Bloques en serie: `G = G₁ · G₂` — En paralelo: G = G₁ + G₂
- Lazo cerrado (realimentación negativa): `T(s) = G / (1 + G·H)` — Con H = 1 (unitaria): T = G / (1 + G)
> Narración: La función de transferencia es salida entre entrada. En un diagrama de bloques, los bloques en serie se multiplican y en paralelo se suman. Y con realimentación negativa, la función de lazo cerrado es G entre uno más G por H, y con realimentación unitaria, G entre uno más G.

### Ejemplo: motor DC, G(s) = 10 / (s + 2)
| Característica | Lazo abierto | Lazo cerrado (H = 1) |
|---|---|---|
| Función | 10 / (s + 2) | 10 / (s + 12) |
| Polo | s = −2 (τ = 0.5 s) | s = −12 (τ ≈ 0.083 s) |
| Ganancia en DC | 5 | 10/12 ≈ 0.83 |
| Error ante escalón | — | 1 − 0.83 ≈ 0.17 (1/(1+5)) |

*Nota:* El lazo cerrado es más rápido, pero queda error en estado estable (se corrige con control I/PID)
> Narración: Para un motor con G de s igual a diez entre s más dos, el polo en lazo abierto está en menos dos, con tau de cero punto cinco segundos, y la ganancia en corriente directa es cinco. En lazo cerrado con realimentación unitaria, la función es diez entre s más doce: el polo está en menos doce, mucho más rápido, pero la ganancia es cero punto ochenta y tres. Queda un error ante el escalón de uno entre uno más cinco, cerca de diecisiete por ciento, que se corrige con acción integral o un P I D.

### Mini-proyecto: control de posición de un motor DC
1. **Leer la posición con un encoder**
2. **Calcular el error e = referencia − posición**
3. **Aplicar la ley de control (ej. P: u = K·e)**
4. **Generar PWM hacia el driver del motor**
5. **Repetir a periodo de muestreo fijo**
> Narración: En un mini-proyecto de control de posición de un motor, primero se lee la posición con un encoder. Se calcula el error como referencia menos posición, se aplica la ley de control, por ejemplo proporcional, u igual a K por e, y se genera una señal P W M hacia el driver del motor. Todo esto se repite con un período de muestreo fijo.

### Quiz: Un horno con termostato que mide la temperatura y corrige es un sistema de lazo:
- a) Abierto
- b) Sin retroalimentación
- c) Manual
- d) Cerrado
**Correcta: d** — Mide la salida y la compara con la referencia: lazo cerrado.

### Quiz: Con realimentación negativa unitaria, la función de lazo cerrado es:
- a) G / (1 + G)
- b) G / (1 − G)
- c) G · (1 + G)
- d) 1 / G
**Correcta: a** — T(s) = G / (1 + G·H) con H = 1.

### Quiz: ¿Qué dispositivo está diseñado para entornos industriales con lógica ladder?
- a) Protoboard
- b) Servomotor
- c) PLC
- d) LED
**Correcta: c** — El PLC es el controlador industrial robusto programado en ladder.

### Caso práctico
**Enunciado:** Un motor tiene G(s) = 10 / (s + 2). Se cierra el lazo con realimentación unitaria. Calcula la función de lazo cerrado, su constante de tiempo y el error en estado estable ante un escalón unitario.
**Solución:**
- **T(s) = G/(1+G) = [10/(s+2)] / [1 + 10/(s+2)] = 10/(s+12)**
- Polo en **s = −12** → **τ = 1/12 ≈ 0.083 s**
- Ganancia en DC: **T(0) = 10/12 ≈ 0.833**
- Error ante escalón: **e_ss = 1 − 0.833 ≈ 0.167**
- Equivale a **1/(1 + K_p)** con **K_p = G(0) = 5** → 1/6 ✓

### Resumen para el examen
- **Microcontrolador**, **PLC**, **FPGA**
- **Lazo abierto**: sin medir · **lazo cerrado**: con realimentación
- **G = Y/U**; serie ×, paralelo +
- **T = G/(1+GH)**
- Error de estado estable: **1/(1+K_p)**
> Narración: Para llevar al examen: microcontroladores, P L C y F P G A son plataformas embebidas. El lazo abierto no mide la salida y el cerrado sí, con realimentación. En diagramas de bloques, la serie se multiplica y el paralelo se suma. El lazo cerrado es G entre uno más G por H, y el error de estado estable ante un escalón es uno entre uno más K p.

## 04 - Dinámica de robots y control PID
*Spec:* `specs/Robótica y Automatización de Procesos - 04 - Dinámica de robots y control PID.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Dinámica de robots y control PID
*Euler–Lagrange, PID y sintonía de Ziegler–Nichols*
<sub>Robótica · Tema 4</sub>
> Narración: En este video vemos la dinámica de un robot con la formulación de Euler Lagrange, el control P I D y cómo sintonizarlo con el método de Ziegler Nichols.

### Dinámica: formulación de Euler–Lagrange
- Lagrangiano: `L = K − P` — K: energía cinética · P: energía potencial
- Ecuación de Euler–Lagrange: `d/dt (∂L/∂q̇ᵢ) − ∂L/∂qᵢ = τᵢ` — τᵢ: par o fuerza en la articulación i
- Forma estándar del manipulador: `M(q)·q̈ + C(q, q̇)·q̇ + g(q) = τ` — M: inercia · C: Coriolis y centrífuga · g: gravedad
> Narración: La formulación de Euler Lagrange parte del lagrangiano, la energía cinética menos la potencial. La ecuación dice que la derivada del lagrangiano respecto a la velocidad, menos su derivada respecto a la posición, es igual al par en la articulación. Se obtiene la forma estándar: M de q por la aceleración, más Coriolis y centrífuga, más gravedad, igual al par.

### Control PID
- Ley de control: `u(t) = K_p·e(t) + K_i·∫e dt + K_d·de/dt` — e = referencia − salida
- Forma con tiempos: `u = K_p [ e + (1/T_i)∫e dt + T_d·de/dt ]` — K_i = K_p/T_i · K_d = K_p·T_d
- En Laplace: `C(s) = K_p + K_i/s + K_d·s` — PD: sin integral · PI: sin derivativo
> Narración: La ley de control P I D suma tres términos: proporcional al error, proporcional a su integral, y proporcional a su derivada. También se escribe con tiempos integral y derivativo: K i es K p entre T i, y K d es K p por T d. En Laplace es K p más K i entre s más K d por s. Si se omite la integral es un P D, y sin derivada un P I.

### Efecto de cada ganancia
| Ganancia | Efecto principal | Riesgo |
|---|---|---|
| K_p ↑ | Respuesta más rápida, menor error | Sobreimpulso, inestabilidad |
| K_i ↑ | Elimina el error en estado estable | Sobreimpulso, saturación (windup) |
| K_d ↑ | Amortigua y reduce el sobreimpulso | Amplifica el ruido |

*Nota:* P → rapidez · I → exactitud · D → estabilidad
> Narración: Subir K p da una respuesta más rápida y menor error, pero puede provocar sobreimpulso e inestabilidad. Subir K i elimina el error en estado estable, con riesgo de sobreimpulso y de saturación de la integral, o windup. Subir K d amortigua y reduce el sobreimpulso, pero amplifica el ruido. En resumen: P da rapidez, I da exactitud y D da estabilidad.

### Ziegler–Nichols (lazo cerrado, ganancia crítica K_u y periodo T_u)
| Controlador | K_p | T_i | T_d |
|---|---|---|---|
| P | 0.5·K_u | — | — |
| PI | 0.45·K_u | T_u / 1.2 | — |
| PID | 0.6·K_u | T_u / 2 | T_u / 8 |

*Nota:* Se sube K_p (solo P) hasta oscilación sostenida: ese es K_u, y su periodo T_u
> Narración: En el método de Ziegler Nichols se usa solo la acción proporcional y se sube K p hasta obtener una oscilación sostenida: esa es la ganancia crítica K u, con periodo T u. Para un P, K p es cero punto cinco K u. Para un P I, cero punto cuarenta y cinco K u y T i igual a T u entre uno punto dos. Y para un P I D, K p es cero punto seis K u, T i es T u entre dos y T d es T u entre ocho.

### Control de un manipulador
1. **Modelar la dinámica: M q̈ + C q̇ + g = τ**
2. **Compensar la gravedad: τ = g(q) + u**
3. **Aplicar PID/PD articular sobre el error de posición**
4. **Sintonizar (Ziegler–Nichols u otro método)**
5. **Simular en MATLAB/Simulink o Python y validar**
> Narración: Para controlar un manipulador, se modela la dinámica, se compensa la gravedad sumando g de q al par, se aplica un P I D o un P D articular sobre el error de posición, se sintoniza con Ziegler Nichols u otro método, y se simula en MATLAB, Simulink o Python antes de validar.

### Quiz: ¿Qué efecto principal tiene la acción integral (K_i)?
- a) Reduce el ruido
- b) Elimina el error en estado estable
- c) Amortigua las oscilaciones
- d) Acelera la derivada
**Correcta: b** — El término integral elimina el error en estado estable.

### Quiz: La acción derivativa (K_d) sirve principalmente para:
- a) Eliminar el error estacionario
- b) Aumentar la ganancia en DC
- c) Compensar gravedad
- d) Amortiguar y reducir el sobreimpulso
**Correcta: d** — Anticipa la tendencia del error: amortigua.

### Quiz: El lagrangiano de un sistema mecánico es:
- a) L = K − P
- b) L = K + P
- c) L = K · P
- d) L = P − K
**Correcta: a** — L = energía cinética menos energía potencial.

### Caso práctico
**Enunciado:** Con solo acción proporcional, un motor oscila de forma sostenida con K_u = 10 y T_u = 2 s. Calcula K_p, T_i, T_d, K_i y K_d de un PID de Ziegler–Nichols.
**Solución:**
- **K_p** = 0.6 · K_u = 0.6 · 10 = **6**
- **T_i** = T_u / 2 = **1 s** → **K_i** = K_p / T_i = **6**
- **T_d** = T_u / 8 = **0.25 s** → **K_d** = K_p · T_d = **1.5**
- Ley: **u = 6·e + 6·∫e dt + 1.5·de/dt**
- Después se **afina** a mano: Z–N suele dar sobreimpulso alto

### Resumen para el examen
- **L = K − P** → **M q̈ + C q̇ + g = τ**
- **PID**: u = K_p e + K_i ∫e + K_d ė
- **P** rapidez · **I** exactitud · **D** estabilidad
- **Z–N PID**: K_p = 0.6K_u, T_i = T_u/2, T_d = T_u/8
- **Windup** de la integral y ruido en D
> Narración: Para llevar al examen: el lagrangiano es energía cinética menos potencial, y da la dinámica M q doble punto más C q punto más g igual a tau. El P I D suma proporcional, integral y derivativo: P da rapidez, I exactitud y D estabilidad. En Ziegler Nichols para P I D, K p es cero punto seis K u, T i es T u entre dos y T d es T u entre ocho. Hay que cuidar el windup de la integral y el ruido en la derivativa.

## 05 - Control robusto, adaptativo y planeación de rutas
*Spec:* `specs/Robótica y Automatización de Procesos - 05 - Control robusto, adaptativo y planeación de rutas.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Control robusto, adaptativo y planeación de rutas
*Incertidumbre, MRAC, RRT y PRM*
<sub>Robótica · Tema 5</sub>
> Narración: En este video vemos el control robusto y el adaptativo para enfrentar incertidumbre, y los algoritmos de planeación de trayectorias R R T y P R M para robots móviles.

### Robusto vs adaptativo
**Control robusto**
- **Un solo controlador fijo** diseñado para toda una **banda de incertidumbre**
- Garantiza estabilidad y desempeño **en el peor caso**
- Ej.: **modos deslizantes**, **H∞**
- Puede ser **conservador**
**Control adaptativo**
- El controlador **ajusta sus parámetros en línea**
- Estima la planta mientras opera
- Ej.: **MRAC**, regla del MIT
- Más complejo; requiere **excitación** y análisis de estabilidad
> Narración: El control robusto usa un solo controlador fijo, diseñado para una banda de incertidumbre, y garantiza estabilidad y desempeño en el peor caso. Por ejemplo, modos deslizantes o H infinito. Puede ser conservador. El control adaptativo ajusta sus parámetros en línea y estima la planta mientras opera. Por ejemplo, el M R A C y la regla del M I T. Es más complejo y requiere análisis de estabilidad.

### MRAC: control adaptativo con modelo de referencia
**Referencia r → Controlador → Planta → Modelo → Adaptación**
- **Referencia r**: Entrada
- **Controlador**: θ ajustable
- **Planta**: Incierta
- **Modelo**: Respuesta deseada y_m
- **Adaptación**: dθ/dt = −γ·e·y_m
*El error e = y − y_m alimenta la ley de adaptación que ajusta los parámetros*
> Narración: En el M R A C, la referencia entra al controlador con parámetros ajustables, que actúa sobre una planta incierta. Un modelo de referencia define la respuesta deseada. El error entre la salida de la planta y la del modelo alimenta la ley de adaptación, por ejemplo la regla del M I T: la derivada del parámetro es menos gamma por el error por la salida del modelo. Así se ajustan los parámetros hasta que la planta se comporta como el modelo.

### RRT: Rapidly-exploring Random Tree
1. **Muestrear un punto aleatorio q_rand en el espacio libre**
2. **Hallar el nodo más cercano del árbol q_near**
3. **Avanzar un paso δ hacia q_rand: q_new**
4. **Si el tramo no choca, agregar q_new al árbol**
5. **Repetir hasta alcanzar la meta**
> Narración: El R R T muestrea un punto aleatorio, busca el nodo más cercano del árbol, avanza un paso delta hacia el punto para obtener q nuevo, y si el tramo no choca con obstáculos lo agrega al árbol. Se repite hasta alcanzar la meta. Es eficiente en espacios de alta dimensión, pero no es óptimo.

### RRT frente a PRM
| Característica | RRT | PRM |
|---|---|---|
| Idea | Árbol que crece desde el inicio | Grafo (mapa de ruta) de nodos libres |
| Fases | Una sola consulta | Aprendizaje + consulta |
| Mejor para | Una consulta, entorno cambiante | Muchas consultas, entorno estático |
| Búsqueda final | Seguir el árbol hasta la meta | A* o Dijkstra en el grafo |
| Óptimo | No (RRT* sí, asintóticamente) | No (PRM* sí, asintóticamente) |

*Nota:* Ambos son probabilísticamente completos
> Narración: El R R T construye un árbol que crece desde el inicio, es de una sola consulta, y sirve para entornos cambiantes. El P R M tiene dos fases: aprendizaje, donde se muestrea y se conecta un grafo de nodos libres, y consulta, donde se conecta inicio y meta y se busca con A estrella o Dijkstra. Es mejor con muchas consultas en un entorno estático. Ninguno es óptimo, aunque R R T estrella y P R M estrella lo son asintóticamente, y ambos son probabilísticamente completos.

### Cuándo usar cada técnica
- Masa de carga **desconocida o variable** → **adaptativo**
- Perturbaciones y errores de modelo **acotados** → **robusto**
- Mapa estático, **muchas consultas** → **PRM**
- Una consulta, **alta dimensión** o entorno dinámico → **RRT**
- Combinar: **planeación** global + **control** local robusto
> Narración: Si la masa de la carga es desconocida o variable, conviene el control adaptativo. Si hay perturbaciones y errores de modelo acotados, el robusto. Con un mapa estático y muchas consultas, P R M. Con una sola consulta, alta dimensión o un entorno dinámico, R R T. Y en la práctica se combina planeación global con control local robusto.

### Quiz: RRT significa:
- a) Robot Routing Tool
- b) Random Route Table
- c) Rapidly-exploring Random Tree
- d) Real-time Robot Trajectory
**Correcta: c** — Rapidly-exploring Random Tree: árbol aleatorio de exploración rápida.

### Quiz: Las dos fases de PRM son:
- a) Aprendizaje (mapa de ruta) y consulta
- b) Muestreo y borrado
- c) Control y adaptación
- d) Simulación y calibración
**Correcta: a** — Primero se construye el grafo y luego se consulta con inicio y meta.

### Quiz: El control adaptativo se caracteriza por:
- a) Un controlador fijo para el peor caso
- b) No usar sensores
- c) Eliminar el modelo
- d) Ajustar sus parámetros en línea
**Correcta: d** — El controlador adaptativo ajusta parámetros mientras opera.

### Caso práctico
**Enunciado:** Un robot manipulador recoge cargas de masa desconocida y cambiante, y su base móvil debe llegar a una meta en un almacén con obstáculos. Elige técnicas de control y de planeación. Además, en un RRT con paso δ = 0.5 m, el nodo más cercano es (2, 0) y la muestra es (2, 4): ¿cuál es q_new?
**Solución:**
- Masa desconocida y variable → **control adaptativo (MRAC)**
- Alternativa: **robusto** si la masa varía en un rango acotado
- Almacén estático y varias entregas → **PRM** (consultas repetidas)
- Entorno cambiante o consulta única → **RRT**
- RRT: dirección = (0, 4)/4 = (0, 1) → **q_new = (2, 0) + 0.5·(0, 1) = (2, 0.5)**

### Resumen para el examen
- **Robusto**: controlador fijo para un rango de incertidumbre
- **Adaptativo**: ajusta parámetros en línea (**MRAC**)
- **RRT**: árbol, una consulta, alta dimensión
- **PRM**: grafo, aprendizaje + consulta
- Planeación **global** + control **local**
> Narración: Para llevar al examen: el control robusto usa un controlador fijo para un rango de incertidumbre, y el adaptativo ajusta parámetros en línea, como el M R A C. El R R T crece un árbol y sirve para una consulta y alta dimensión. El P R M construye un grafo con una fase de aprendizaje y otra de consulta. Y se combina planeación global con control local.

## 06 - Sensores avanzados y fusión sensorial (Kalman, SLAM)
*Spec:* `specs/Robótica y Automatización de Procesos - 06 - Sensores avanzados y fusión sensorial (Kalman, SLAM).json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Sensores avanzados y fusión sensorial (Kalman, SLAM)
*LIDAR, cámaras, IMU, GPS y cómo combinarlos*
<sub>Robótica · Tema 6</sub>
> Narración: En este video vemos los sensores avanzados de un robot, cómo se combinan con el filtro de Kalman, y qué es el S L A M, localización y mapeo simultáneos.

### Sensores en robótica
| Sensor | Mide | Ventaja | Limitación |
|---|---|---|---|
| LIDAR | Distancias con láser (2D/3D) | Mapas precisos | Costo; superficies reflectantes |
| Cámara RGB | Color y textura | Mucha información, barata | Sin profundidad directa |
| Cámara estéreo | Profundidad por disparidad | Profundidad pasiva | Calibración; poca textura |
| IMU | Aceleración y giro | Alta frecuencia | Deriva con el tiempo |
| GPS | Posición global | Sin deriva | Solo exteriores; error de metros |

*Nota:* Ningún sensor es perfecto: se combinan por fusión sensorial
> Narración: El LIDAR mide distancias con láser y da mapas precisos, pero es caro. La cámara R G B da color y textura, pero no profundidad directa. La estéreo obtiene profundidad por disparidad, y exige calibración. La I M U mide aceleración y giro con alta frecuencia, pero tiene deriva. Y el G P S da posición global sin deriva, pero solo en exteriores y con error de metros. Ningún sensor es perfecto, por eso se combinan.

### Profundidad con cámara estéreo
- Profundidad por disparidad: `Z = f · B / d` — f: focal (px) · B: línea base (m) · d: disparidad (px)
- Ejemplo: `Z = 700 · 0.12 / 20 = 4.2 m` — A mayor disparidad, menor distancia
- Fusión sensorial: `Kalman · partículas · complementario` — Combina sensores ruidosos para estimar mejor el estado
> Narración: En una cámara estéreo, la profundidad Z es la focal por la línea base entre la disparidad. Con focal de setecientos píxeles, línea base de doce centímetros y disparidad de veinte píxeles, Z es cuatro punto dos metros. A mayor disparidad, menor distancia. Y la fusión sensorial combina sensores ruidosos con filtros de Kalman, de partículas o complementarios.

### Filtro de Kalman (1 dimensión)
- Predicción: `x̂⁻ = x̂ · P⁻ = P + Q` — Q: ruido del proceso (incertidumbre del modelo)
- Ganancia de Kalman: `K = P⁻ / (P⁻ + R)` — R: ruido de la medición · 0 ≤ K ≤ 1
- Corrección: `x̂ = x̂⁻ + K·(z − x̂⁻) · P = (1 − K)·P⁻` — z: medición · (z − x̂⁻): innovación
> Narración: El filtro de Kalman predice y corrige. En la predicción, el estado se mantiene y la incertidumbre P sube con el ruido del proceso Q. La ganancia de Kalman es P menos entre P menos más R, con R el ruido de la medición. En la corrección, el estado se actualiza sumando K por la innovación, que es la medición menos la predicción, y la incertidumbre baja a uno menos K por P menos.

### Ejemplo numérico de Kalman
| Paso | Cálculo | Resultado |
|---|---|---|
| Estado previo | x̂ = 10, P = 4, Q = 1, R = 5 | — |
| Predicción | P⁻ = 4 + 1 | 5 |
| Ganancia | K = 5 / (5 + 5) | 0.5 |
| Corrección (z = 12) | x̂ = 10 + 0.5·(12 − 10) | 11 |
| Incertidumbre | P = (1 − 0.5)·5 | 2.5 |

*Nota:* La incertidumbre baja de 5 a 2.5 tras incorporar la medición
> Narración: Con estado previo diez, P de cuatro, Q de uno y R de cinco: la predicción da P de cinco, la ganancia es cinco entre diez, cero punto cinco. Con una medición de doce, el estado corregido es diez más cero punto cinco por dos, once. Y la incertidumbre baja de cinco a dos punto cinco.

### SLAM
- **S**imultaneous **L**ocalization **A**nd **M**apping
- El robot **construye el mapa** y **se localiza** en él al mismo tiempo
- Variantes: **EKF-SLAM**, **FastSLAM** (partículas), **graph-SLAM**
- **Cierre de lazo** (loop closure): reconocer un lugar ya visitado reduce el error
- En ROS: **gmapping**, **Cartographer** con LIDAR
> Narración: S L A M significa localización y mapeo simultáneos: el robot construye el mapa y se localiza en él al mismo tiempo. Hay variantes como E K F S L A M, Fast S L A M con partículas, y graph S L A M. El cierre de lazo, reconocer un lugar ya visitado, reduce el error acumulado. En R O S se usan paquetes como gmapping y Cartographer con LIDAR.

### Quiz: En una cámara estéreo, la profundidad se calcula con:
- a) Z = d / (f·B)
- b) Z = f + B + d
- c) Z = f·d / B
- d) Z = f·B / d
**Correcta: d** — Z = f·B/d: focal por línea base entre disparidad.

### Quiz: Si el ruido de medición R es muy grande, la ganancia de Kalman K tiende a:
- a) 0: se confía en la predicción
- b) 1: se confía en la medición
- c) ∞
- d) Q
**Correcta: a** — K = P⁻/(P⁻ + R) → 0 cuando R es grande.

### Quiz: SLAM significa:
- a) Sensor Link and Mapping
- b) Servo Logic and Motion
- c) Simultaneous Localization and Mapping
- d) Simple Laser Arrangement Model
**Correcta: c** — Localización y mapeo simultáneos.

### Caso práctico
**Enunciado:** Un robot estima su posición con x̂ = 8 m y P = 3 m². El modelo añade Q = 1 m², y un sensor mide z = 9 m con R = 4 m². Calcula la nueva estimación y su incertidumbre. ¿Qué sensores usarías para exteriores y para interiores?
**Solución:**
- Predicción: **P⁻ = 3 + 1 = 4**; x̂⁻ = 8
- **K = 4 / (4 + 4) = 0.5**
- **x̂ = 8 + 0.5·(9 − 8) = 8.5 m**
- **P = (1 − 0.5)·4 = 2 m²**
- Exteriores: **GPS + IMU**; interiores: **LIDAR + IMU** (SLAM)

### Resumen para el examen
- **LIDAR**, **cámaras**, **IMU**, **GPS**: ninguno es perfecto
- Estéreo: **Z = f·B/d**
- **Kalman**: predicción + corrección con **K = P⁻/(P⁻+R)**
- **SLAM**: mapear y localizar a la vez
- **Cierre de lazo** reduce el error
> Narración: Para llevar al examen: LIDAR, cámaras, I M U y G P S tienen ventajas y límites. La profundidad estéreo es focal por línea base entre disparidad. El filtro de Kalman predice y corrige con la ganancia P menos entre P menos más R. S L A M mapea y localiza a la vez, y el cierre de lazo reduce el error.

## 07 - Visión por computadora e IA aplicada a robótica
*Spec:* `specs/Robótica y Automatización de Procesos - 07 - Visión por computadora e IA aplicada a robótica.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Visión por computadora e IA aplicada a robótica
*OpenCV, detección de objetos, redes neuronales y Q-learning*
<sub>Robótica · Tema 7</sub>
> Narración: En este video vemos los fundamentos del procesamiento de imágenes con OpenCV, un pipeline de detección de objetos, y la inteligencia artificial aplicada a robótica: aprendizaje supervisado, redes neuronales y Q learning.

### Procesamiento de imágenes
| Etapa | Técnica | Resultado |
|---|---|---|
| Filtrado | Promedio, Gaussiano, mediana | Reduce el ruido |
| Bordes | Sobel, Canny | Contornos de los objetos |
| Segmentación | Umbral, color HSV, Otsu | Separa objeto y fondo |
| Características | Esquinas (Harris), ORB, SIFT | Puntos para reconocer y seguir |

*Nota:* Una imagen es una matriz de píxeles; los filtros son convoluciones con un núcleo
> Narración: Una imagen es una matriz de píxeles, y los filtros son convoluciones con un núcleo. El filtrado reduce el ruido, con promedio, gaussiano o mediana. Los bordes se detectan con Sobel o Canny. La segmentación separa el objeto del fondo con umbrales, color en H S V u Otsu. Y las características, como esquinas de Harris, O R B o S I F T, dan puntos para reconocer y seguir objetos.

### Pipeline de detección de objetos con OpenCV
1. **Capturar el cuadro de la cámara**
2. **Preprocesar: gris + desenfoque**
3. **Segmentar: umbral o bordes (Canny)**
4. **Hallar contornos y filtrar por área**
5. **Dibujar caja y enviar la posición al control**
> Narración: El pipeline sencillo de detección con OpenCV captura un cuadro de la cámara, lo preprocesa a escala de grises con desenfoque, lo segmenta con umbral o con bordes de Canny, halla contornos y filtra por área, y finalmente dibuja una caja y envía la posición del objeto al sistema de control.

### Ejemplo: filtro de promedio 3×3
| Vecindad de píxeles | Cálculo | Resultado |
|---|---|---|
| 10  20  30 / 40  50  60 / 70  80  90 | (10+20+…+90) / 9 | Nuevo píxel central = 50 |
| Núcleo de promedio | Cada peso = 1/9 | Suaviza la imagen |
| Núcleo de Sobel (horizontal) | [−1 0 1; −2 0 2; −1 0 1] | Resalta bordes verticales |

*Nota:* Convolución: se desliza el núcleo sobre toda la imagen
> Narración: Con una vecindad tres por tres con valores de diez a noventa, el filtro de promedio calcula la suma entre nueve y da cincuenta como nuevo píxel central. Cada peso del núcleo es un noveno, y suaviza la imagen. El núcleo de Sobel horizontal tiene menos uno, cero y uno, con dobles pesos al centro, y resalta bordes verticales. La convolución desliza el núcleo sobre toda la imagen.

### Aprendizaje automático
**Supervisado**
- Datos **con etiquetas**
- Aprende entrada → salida
- Ej.: **clasificar** objetos, regresión
- Redes neuronales (CNN)
**No supervisado**
- Datos **sin etiquetas**
- Busca **estructura**
- Ej.: **agrupamiento** (k-means), reducción de dimensión
- Útil para explorar datos de sensores
> Narración: El aprendizaje supervisado usa datos con etiquetas y aprende la relación entre entrada y salida, por ejemplo para clasificar objetos, con redes neuronales convolucionales. El no supervisado usa datos sin etiquetas y busca estructura, como el agrupamiento con k means. Es útil para explorar datos de sensores.

### IA en robótica: Q-learning (refuerzo)
- Actualización de Q: `Q(s,a) ← Q(s,a) + α·[ r + γ·max Q(s′,a′) − Q(s,a) ]` — α: tasa de aprendizaje · γ: factor de descuento · r: recompensa
- Ejemplo numérico: `Q = 0.5 + 0.1·[1 + 0.9·2 − 0.5] = 0.73` — α = 0.1, γ = 0.9, r = 1, max Q′ = 2
- Frameworks: `TensorFlow · PyTorch · scikit-learn · OpenCV` — Aplicaciones: navegación autónoma, control inteligente, reconocimiento de patrones
> Narración: En Q learning, el valor Q de un estado y acción se actualiza sumando alfa por la recompensa más gamma por el mejor Q siguiente, menos el Q actual. Con alfa de cero punto uno, gamma de cero punto nueve, recompensa uno y mejor Q siguiente dos, Q pasa de cero punto cinco a cero punto setenta y tres. Se implementa con frameworks como TensorFlow y PyTorch, y sirve para navegación autónoma, control inteligente y reconocimiento de patrones.

### Quiz: ¿Qué técnica detecta bordes en una imagen?
- a) Promedio
- b) Sobel
- c) Umbral binario
- d) Histograma de color
**Correcta: b** — Sobel (y Canny) detectan bordes.

### Quiz: Q-learning es un ejemplo de aprendizaje:
- a) Supervisado
- b) No supervisado
- c) Por clustering
- d) Por refuerzo
**Correcta: d** — Aprende de recompensas por interacción con el entorno.

### Quiz: OpenCV es:
- a) Una biblioteca de visión por computadora
- b) Un tipo de sensor
- c) Un controlador PLC
- d) Un protocolo industrial
**Correcta: a** — OpenCV es la biblioteca de visión por computadora más usada.

### Caso práctico
**Enunciado:** Un robot clasificador debe detectar piezas rojas en una banda y moverse hacia ellas. Describe un pipeline con OpenCV y calcula la actualización de Q-learning con Q = 1.0, α = 0.2, γ = 0.8, r = 2 y max Q′ = 3.
**Solución:**
- Capturar cuadro → convertir a **HSV** y desenfocar
- **Segmentar rojo** con umbral de color (inRange)
- Hallar **contornos**, filtrar por área, calcular el **centroide**
- Enviar el centroide al **control** para orientar el robot
- **Q = 1.0 + 0.2·[2 + 0.8·3 − 1.0] = 1.0 + 0.2·3.4 = 1.68**

### Resumen para el examen
- Imagen = **matriz**; filtros = **convolución**
- **Sobel/Canny** bordes · **umbral/HSV** segmentación
- Pipeline: **capturar → preprocesar → segmentar → contornos**
- **Supervisado** (etiquetas) vs **no supervisado**
- **Q-learning**: refuerzo con **Q ← Q + α[r + γ·maxQ′ − Q]**
> Narración: Para llevar al examen: una imagen es una matriz y los filtros son convoluciones. Sobel y Canny detectan bordes, y el umbral o el color H S V segmentan. El pipeline es capturar, preprocesar, segmentar y hallar contornos. El aprendizaje supervisado usa etiquetas y el no supervisado no. Y Q learning es aprendizaje por refuerzo con la regla de actualización de Q.

## 08 - Automatización industrial: PLC, SCADA, IIoT y cobots
*Spec:* `specs/Robótica y Automatización de Procesos - 08 - Automatización industrial: PLC, SCADA, IIoT y cobots.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Automatización industrial: PLC, SCADA, IIoT y cobots
*Control de planta, conectividad y seguridad*
<sub>Robótica · Tema 8</sub>
> Narración: En este video vemos la automatización industrial: el P L C y su ciclo de scan, el sistema SCADA, el internet industrial de las cosas, la ciberseguridad, y los robots colaborativos con sus normas de seguridad.

### Ciclo de scan de un PLC
**Leer entradas → Ejecutar programa → Escribir salidas → Comunicación**
- **Leer entradas**: Sensores
- **Ejecutar programa**: Lógica
- **Escribir salidas**: Actuadores
- **Comunicación**: Y diagnóstico
*El ciclo se repite continuamente; el tiempo de scan suele ser de pocos milisegundos*
> Narración: El P L C ejecuta un ciclo de scan continuamente. Primero lee las entradas de los sensores, luego ejecuta el programa de lógica, después escribe las salidas hacia los actuadores, y finalmente atiende la comunicación y el diagnóstico. El tiempo de scan suele ser de pocos milisegundos.

### Lenguajes de programación IEC 61131-3
| Lenguaje | Tipo | Uso típico |
|---|---|---|
| Ladder (LD) | Gráfico, tipo diagrama de relés | Lógica de control discreto |
| Diagrama de bloques (FBD) | Gráfico, bloques conectados | Control continuo, PID |
| Texto estructurado (ST) | Texto, tipo Pascal | Algoritmos y cálculos |
| SFC | Gráfico de pasos y transiciones | Secuencias y procesos por etapas |

*Nota:* También existe la Lista de instrucciones (IL), ya en desuso
> Narración: La norma I E C seis uno uno tres uno tres define los lenguajes de programación de un P L C. Ladder es gráfico, como un diagrama de relés, y se usa para lógica discreta. El diagrama de bloques funcionales sirve para control continuo, como el P I D. El texto estructurado, parecido a Pascal, sirve para algoritmos. Y el S F C describe secuencias por etapas y transiciones. También existe la lista de instrucciones, ya en desuso.

### Ejemplo en Ladder: arranque y paro de un motor (auto-retención)
- **Start**: contacto normalmente **abierto** (NO)
- **Stop**: contacto normalmente **cerrado** (NC), en serie
- **Contacto de sello** del motor en **paralelo** con Start
- La **bobina** del motor energiza y se **mantiene** sola
- Al pulsar **Stop** se abre el circuito y se apaga
> Narración: En un arranque y paro de motor en ladder, el botón Start es un contacto normalmente abierto y el Stop es normalmente cerrado, en serie. Un contacto de sello del propio motor va en paralelo con Start. Al pulsar Start, la bobina se energiza y se mantiene sola, por auto retención. Al pulsar Stop se abre el circuito y el motor se apaga.

### Niveles de la automatización (pirámide)
| Nivel | Equipos | Función |
|---|---|---|
| Campo | Sensores y actuadores | Medir y actuar sobre el proceso |
| Control | PLC y RTU | Ejecutar la lógica en tiempo real |
| Supervisión | SCADA y HMI | Monitorear, alarmas, histórico |
| Empresa | MES y ERP | Producción, calidad y negocio |

*Nota:* SCADA: Supervisory Control And Data Acquisition · HMI: interfaz hombre–máquina
> Narración: La automatización se organiza en niveles. En el campo están los sensores y actuadores. En el nivel de control, los P L C y R T U ejecutan la lógica en tiempo real. En supervisión, el S C A D A y la H M I permiten monitorear, ver alarmas e históricos. Y en el nivel de empresa, los sistemas M E S y E R P gestionan producción, calidad y negocio. S C A D A significa control de supervisión y adquisición de datos.

### IIoT y ciberseguridad industrial
- **IIoT**: sensores y máquinas conectados a **edge y nube**
- Protocolos: **Modbus**, **Profinet**, **OPC UA**, **MQTT** (publish/subscribe ligero)
- Más conectividad → **más superficie de ataque**
- Norma de ciberseguridad: **IEC 62443**
- Defensa: **segmentación** (modelo Purdue), **DMZ**, parches, control de acceso
> Narración: El internet industrial de las cosas conecta sensores y máquinas con el edge y la nube, usando protocolos como Modbus, Profinet, O P C U A y M Q T T, un protocolo ligero de publicación y suscripción. Más conectividad significa más superficie de ataque. La norma de ciberseguridad industrial es la I E C sesenta y dos cuatro cuatro tres. La defensa incluye segmentación según el modelo Purdue, zonas desmilitarizadas, parches y control de acceso.

### Robots colaborativos (cobots): ISO 10218 e ISO/TS 15066
| Modo de colaboración | Idea |
|---|---|
| Paro monitoreado de seguridad | El robot se detiene si entra una persona; reanuda al salir |
| Guiado manual | La persona mueve el robot con la mano |
| Monitoreo de velocidad y separación | Reduce la velocidad según la distancia a la persona |
| Limitación de potencia y fuerza | Contacto permitido con fuerzas por debajo de límites de dolor/lesión |

*Nota:* Antes de operar: análisis de riesgos y validación de la celda colaborativa
> Narración: Los cobots comparten espacio con personas y se rigen por las normas I S O diez mil dieciocho e I S O T S quince mil sesenta y seis. Hay cuatro modos de colaboración: paro monitoreado de seguridad, donde el robot se detiene si entra una persona; guiado manual, donde la persona mueve el robot; monitoreo de velocidad y separación, que reduce la velocidad según la distancia; y limitación de potencia y fuerza, que permite el contacto con fuerzas por debajo de límites de lesión. Antes de operar se hace un análisis de riesgos y una validación de la celda.

### Quiz: El orden correcto del ciclo de scan de un PLC es:
- a) Escribir salidas → ejecutar → leer entradas
- b) Ejecutar → leer entradas → escribir salidas
- c) Leer entradas → ejecutar programa → escribir salidas
- d) Leer salidas → escribir entradas → ejecutar
**Correcta: c** — Primero se leen las entradas, luego se ejecuta la lógica y al final se escriben las salidas.

### Quiz: ¿Qué protocolo ligero de publicación/suscripción es muy usado en IIoT?
- a) MQTT
- b) HTTP/FTP
- c) USB
- d) HDMI
**Correcta: a** — MQTT es el protocolo publish/subscribe ligero típico de IIoT.

### Quiz: La norma de ciberseguridad para sistemas de automatización industrial es:
- a) ISO 9001
- b) IEC 61131
- c) ISO 14001
- d) IEC 62443
**Correcta: d** — IEC 62443 define la ciberseguridad de sistemas de control industrial.

### Caso práctico
**Enunciado:** En una celda colaborativa, una persona se acerca a 1.6 m/s y el cobot se mueve a 0.25 m/s. El tiempo de reacción más el de frenado es de 0.3 s. Calcula la distancia de protección mínima (sin márgenes adicionales). Además, indica qué contactos usarías en ladder para arrancar y parar un motor.
**Solución:**
- Distancia ≈ **(v_persona + v_robot) · (T_reacción + T_frenado)**
- = (1.6 + 0.25) · 0.3 = **0.555 m** (más márgenes de seguridad)
- Modo aplicado: **monitoreo de velocidad y separación**
- Ladder: **Start NO** en paralelo con **contacto de sello**, en serie con **Stop NC**
- La **bobina** del motor mantiene el circuito por auto-retención

### Resumen para el examen
- **Scan del PLC**: leer → ejecutar → escribir
- **IEC 61131-3**: LD, FBD, ST, SFC
- **SCADA/HMI** supervisan; **PLC/RTU** controlan
- **IIoT**: OPC UA, MQTT · ciberseguridad **IEC 62443**
- **Cobots**: ISO 10218 / ISO/TS 15066, 4 modos
> Narración: Para llevar al examen: el P L C lee entradas, ejecuta el programa y escribe salidas. La norma I E C seis uno uno tres uno tres define los lenguajes ladder, bloques, texto estructurado y S F C. El S C A D A y la H M I supervisan, y los P L C y R T U controlan. En IIoT se usan O P C U A y M Q T T, con ciberseguridad según la I E C sesenta y dos cuatro cuatro tres. Y los cobots siguen la I S O diez mil dieciocho y la I S O T S quince mil sesenta y seis, con cuatro modos de colaboración.

