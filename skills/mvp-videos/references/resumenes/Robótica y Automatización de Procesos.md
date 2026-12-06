<!-- hash: 6d0a1b58e40f -->
# Robótica y Automatización de Procesos — resumen para MVP

## 01 - Transformaciones homogéneas y cinemática directa (DH)
(fuente: conocimiento general)

**Conceptos clave**
- Rotación 2D `R(θ) = [[cosθ, −senθ], [senθ, cosθ]]`; 3D `R_z(θ)` con 1 en la diagonal; `R⁻¹ = Rᵀ`, `det(R) = +1`.
- Transformación homogénea `T = [[R, p], [0 0 0, 1]]`; `x′ = R·x + p`; cadena `T₀ₙ = T₀₁·T₁₂·…` (no conmutativa).
- DH: θ (giro en z), d (traslación en z), a (longitud en x), α (torsión en x); revolución → θ variable, prismática → d variable.
- `A_i = Rot_z(θ)·Trans_z(d)·Trans_x(a)·Rot_x(α)`; `T₀ₙ = A₁·…·Aₙ`.
- Brazo 2R: `x = l₁cosθ₁ + l₂cos(θ₁+θ₂)`, `y = l₁senθ₁ + l₂sen(θ₁+θ₂)`, `φ = θ₁+θ₂`; l₁ = 1, l₂ = 0.5, 30°/60° → (0.866, 1.0), φ = 90°.

**Reglas aplicables a un producto de software**
- Si el software compone transformaciones, multiplícalas en el orden definido (el producto no es conmutativo) y pruébalo.
- Valida que las matrices de rotación cumplan `det = +1` y `R⁻¹ = Rᵀ` dentro de una tolerancia.

**Artefactos sugeridos**
- Tabla DH (θ, d, a, α) por eslabón; cálculo de la pose del efector; prueba con el caso (1,0,0) → (2,2,0).

## 02 - Cinemática inversa, Jacobiano y robots móviles
(fuente: conocimiento general)

**Conceptos clave**
- Directa: solución única. Inversa: varias soluciones o ninguna; métodos analíticos y numéricos.
- 2R: `cosθ₂ = (x²+y²−l₁²−l₂²)/(2l₁l₂)` alcanzable si −1 ≤ cosθ₂ ≤ 1; `θ₁ = atan2(y,x) − atan2(l₂senθ₂, l₁+l₂cosθ₂)`; codo abajo/arriba; espacio de trabajo `|l₁−l₂| ≤ √(x²+y²) ≤ l₁+l₂`.
- Jacobiano `v = J(q)·q̇`; `det J = l₁l₂senθ₂`; singular en θ₂ = 0 o π.
- Tracción diferencial: `v = (v_R+v_L)/2`, `ω = (v_R−v_L)/L`; 0.6/0.4/0.5 → 0.5 m/s, 0.4 rad/s; radio `R = v/ω`.
- Holonómico (omnidireccional, mecanum) vs no holonómico (diferencial, auto).

**Reglas aplicables a un producto de software**
- Antes de resolver una inversa, verifica que el objetivo esté dentro del espacio de trabajo; si no, devuelve "sin solución" explícitamente.
- Devuelve todas las soluciones válidas (codo arriba y abajo) y documenta el criterio de elección.
- Detecta singularidades (`det J = 0`) y evítalas o repórtalas.

**Artefactos sugeridos**
- Cálculo de cinemática inversa para (1,1) con l₁ = l₂ = 1 (θ = 0°/90° y 90°/−90°) como caso de prueba.

## 03 - Sistemas embebidos y fundamentos de control
(fuente: conocimiento general)

**Conceptos clave**
- Plataformas: microcontrolador (Arduino, STM32, ESP32), PLC (E/S 24 V, ladder), FPGA (lógica reconfigurable, paralelo).
- Lazo abierto (no mide la salida, sensible a perturbaciones) vs cerrado (`e = r − y`, corrige perturbaciones, riesgo de inestabilidad).
- `G(s) = Y/U`; serie `G₁·G₂`; paralelo `G₁+G₂`; lazo cerrado `T = G/(1+GH)`; unitaria `G/(1+G)`.
- Motor `10/(s+2)` → lazo cerrado `10/(s+12)`, τ ≈ 0.083 s, ganancia 0.83, error escalón `1/(1+K_p)` ≈ 0.17.
- Control de posición: encoder → error → ley (P: `u = K·e`) → PWM → repetir a periodo de muestreo fijo.

**Reglas aplicables a un producto de software**
- Implementa los bucles de control con periodo de muestreo fijo.
- Usa retroalimentación (medir salida y comparar con la referencia) cuando haya perturbaciones.

**Artefactos sugeridos**
- Diagrama de bloques del lazo; cálculo de T(s), τ y error en estado estable.

## 04 - Dinámica de robots y control PID
(fuente: conocimiento general)

**Conceptos clave**
- `L = K − P`; Euler–Lagrange `d/dt(∂L/∂q̇) − ∂L/∂q = τ`; `M(q)q̈ + C(q,q̇)q̇ + g(q) = τ`.
- PID `u = K_p e + K_i ∫e + K_d de/dt`; `K_i = K_p/T_i`, `K_d = K_p·T_d`; `C(s) = K_p + K_i/s + K_d s`.
- K_p ↑ rapidez (sobreimpulso); K_i ↑ elimina error estacionario (windup); K_d ↑ amortigua (amplifica ruido).
- Ziegler–Nichols: P `0.5K_u`; PI `0.45K_u`, `T_u/1.2`; PID `0.6K_u`, `T_u/2`, `T_u/8`. Ej.: K_u = 10, T_u = 2 → K_p = 6, K_i = 6, K_d = 1.5.
- Manipulador: modelar → compensar gravedad `τ = g(q) + u` → PID/PD → sintonizar → simular (MATLAB/Simulink o Python).

**Reglas aplicables a un producto de software**
- Si el software implementa un PID, incluye protección anti-windup de la integral y filtrado del término derivativo.
- Simula y valida el controlador antes de desplegarlo.
- Parametriza las ganancias (K_p, K_i, K_d) como configuración, no como constantes en código.

**Artefactos sugeridos**
- Tabla de sintonía Ziegler–Nichols y cálculo de ganancias; simulación de respuesta.

## 05 - Control robusto, adaptativo y planeación de rutas
(fuente: conocimiento general)

**Conceptos clave**
- Robusto: controlador fijo para una banda de incertidumbre, peor caso (modos deslizantes, H∞); puede ser conservador.
- Adaptativo: ajusta parámetros en línea (MRAC, regla del MIT `dθ/dt = −γ·e·y_m`, `e = y − y_m`).
- RRT: muestrear q_rand → q_near → avanzar δ → agregar si no choca → repetir; eficiente en alta dimensión, no óptimo.
- PRM: aprendizaje (grafo) + consulta (A* o Dijkstra); muchas consultas, entorno estático. RRT*/PRM* óptimos asintóticamente; ambos probabilísticamente completos.
- Ej.: q_near (2,0), q_rand (2,4), δ = 0.5 → q_new (2, 0.5).

**Reglas aplicables a un producto de software**
- Para rutas en mapas estáticos con muchas consultas, precalcula un grafo y consulta con A* o Dijkstra.
- Para entornos cambiantes o consultas únicas, usa planeación por muestreo (RRT).
- Verifica colisión de cada tramo antes de aceptarlo en la ruta.
- Combina planeación global con control local.

**Artefactos sugeridos**
- Tabla comparativa RRT vs PRM; cálculo de q_new.

## 06 - Sensores avanzados y fusión sensorial (Kalman, SLAM)
(fuente: conocimiento general)

**Conceptos clave**
- LIDAR (preciso, costoso), cámara RGB (sin profundidad), estéreo (calibración), IMU (deriva), GPS (solo exteriores, error de metros).
- Estéreo `Z = f·B/d`; 700·0.12/20 = 4.2 m.
- Kalman 1D: `P⁻ = P + Q`; `K = P⁻/(P⁻+R)`; `x̂ = x̂⁻ + K(z − x̂⁻)`; `P = (1−K)P⁻`; ej. 10, P = 4, Q = 1, R = 5, z = 12 → 11, P = 2.5. R grande → K → 0.
- SLAM: mapear y localizar a la vez; EKF-SLAM, FastSLAM, graph-SLAM; cierre de lazo reduce error; ROS: gmapping, Cartographer.

**Reglas aplicables a un producto de software**
- Combina fuentes de datos ruidosas ponderándolas por su incertidumbre (filtro de Kalman) en lugar de confiar en una sola.
- Modela y almacena la incertidumbre junto con cada estimación.
- Usa GPS + IMU en exteriores y LIDAR + IMU en interiores.

**Artefactos sugeridos**
- Tabla de cálculo paso a paso del filtro de Kalman; tabla comparativa de sensores.

## 07 - Visión por computadora e IA aplicada a robótica
(fuente: conocimiento general)

**Conceptos clave**
- Imagen = matriz de píxeles; filtros = convolución con núcleo. Filtrado (promedio, gaussiano, mediana), bordes (Sobel, Canny), segmentación (umbral, HSV, Otsu), características (Harris, ORB, SIFT).
- Pipeline OpenCV: capturar → gris + desenfoque → umbral o Canny → contornos filtrados por área → caja y posición al control.
- Promedio 3×3 (10…90) → 50; Sobel horizontal `[−1 0 1; −2 0 2; −1 0 1]`.
- Supervisado (etiquetas, CNN) vs no supervisado (k-means).
- Q-learning `Q ← Q + α[r + γ·maxQ′ − Q]`; 0.5 → 0.73; 1.0 → 1.68. Frameworks: TensorFlow, PyTorch, scikit-learn, OpenCV.

**Reglas aplicables a un producto de software**
- Estructura la detección como pipeline de etapas separadas (captura, preproceso, segmentación, contornos, salida) para probar cada una.
- Filtra detecciones por un umbral de área explícito y configurable.
- Usa aprendizaje supervisado solo con datos etiquetados.

**Artefactos sugeridos**
- Diagrama del pipeline; cálculo de convolución 3×3; cálculo de actualización Q.

## 08 - Automatización industrial: PLC, SCADA, IIoT y cobots
(fuente: conocimiento general)

**Conceptos clave**
- Ciclo de scan: leer entradas → ejecutar programa → escribir salidas → comunicación y diagnóstico (pocos ms).
- IEC 61131-3: Ladder (LD), FBD, Texto estructurado (ST), SFC; IL en desuso.
- Ladder arranque/paro: Start NO en paralelo con contacto de sello, en serie con Stop NC; auto-retención.
- Pirámide: campo (sensores/actuadores) → control (PLC, RTU) → supervisión (SCADA, HMI: alarmas, histórico) → empresa (MES, ERP).
- IIoT: edge y nube; Modbus, Profinet, OPC UA, MQTT (publish/subscribe); más superficie de ataque; IEC 62443; segmentación (modelo Purdue), DMZ, parches, control de acceso.
- Cobots: ISO 10218, ISO/TS 15066; paro monitoreado, guiado manual, monitoreo de velocidad y separación, limitación de potencia y fuerza; análisis de riesgos previo. Distancia ≈ (v_persona + v_robot)·(T_reacción + T_frenado) = 0.555 m.

**Reglas aplicables a un producto de software**
- Si el producto integra equipos industriales o IoT, usa MQTT u OPC UA y segmenta la red (DMZ entre planta y nube).
- Aplica la norma IEC 62443: control de acceso, parches y segmentación para todo componente conectado a control industrial.
- Separa los niveles: el software de supervisión/negocio (SCADA, MES, ERP) no ejecuta la lógica de control en tiempo real.
- Registra alarmas e histórico en la capa de supervisión.
- Exige análisis de riesgos antes de operar cualquier función que actúe físicamente cerca de personas.

**Artefactos sugeridos**
- Diagrama de la pirámide de automatización; diagrama ladder; cálculo de distancia de protección.

## Aplicación al MVP
El curso es principalmente de hardware y control físico; aplica a un MVP de software solo si integra dispositivos, IoT, rutas o visión. Las reglas transferibles son:
1. Segmenta la red y aplica control de acceso y parches a todo componente conectado (IEC 62443, DMZ) (video 08).
2. Usa MQTT (publish/subscribe) u OPC UA para integrar dispositivos/IoT (video 08).
3. Separa supervisión (alarmas, histórico, HMI) de la lógica de control en tiempo real (video 08).
4. Para rutas: grafo precalculado + A*/Dijkstra en mapas estáticos; RRT en entornos cambiantes; verifica colisión por tramo (video 05).
5. Fusiona fuentes de datos ruidosas ponderando por incertidumbre (Kalman) y guarda la incertidumbre con cada estimación (video 06).
6. Estructura la visión por computadora como pipeline de etapas probables por separado, con umbrales configurables (video 07).
7. Ejecuta bucles de control con periodo de muestreo fijo, ganancias configurables, anti-windup, y simula antes de desplegar (videos 03–04).
8. Valida entradas geométricas (espacio de trabajo, singularidades) y devuelve "sin solución" explícitamente (video 02).
