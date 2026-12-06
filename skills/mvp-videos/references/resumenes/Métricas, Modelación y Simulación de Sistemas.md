<!-- hash: cf1562ecb071 -->
# Métricas, Modelación y Simulación de Sistemas — resumen

## 01 - Sistemas: entidades, atributos y estado
**Conceptos clave**
- Simulación como metodología (construir un modelo por ordenador que se refina) y como técnica (correspondencia sistema real ↔ modelo; experimentar sobre un modelo dinámico). Sirve para decidir, evaluar rendimiento antes de construir y estimar impacto de cambios.
- Sistema (Puleo): entidades con atributos, relaciones entre sí, en un ambiente, según un objetivo; entradas, procesos, salidas. Enfoque sistémico: holístico, no reduccionista.
- Entidad: objeto de interés (concreta o abstracta). Atributo: propiedad (estructural o funcional). Relación: interna/externa, recíproca/unidireccional, red input/output. Estado: entidades y atributos en un instante.
- Interesa la dinámica: cambios de estado en el tiempo causados por eventos.
- Banco: cliente (tipo de trámite, tiempo de llegada), cajero (ocupado/libre, velocidad), cola (número esperando); eventos: llegada y fin de servicio.

**Reglas aplicables a un producto de software**
- Modelar el dominio identificando entidades, sus atributos y relaciones antes de diseñar datos.
- Definir explícitamente el estado del sistema y los eventos que lo cambian.
- Evaluar el rendimiento de cambios en un modelo o entorno de prueba, no directamente sobre producción.

**Artefactos sugeridos**
- Tabla entidad → atributos; descripción de un estado y lista de eventos que lo cambian.

## 02 - Modelado y construcción del modelo conceptual
**Conceptos clave**
- Modelo conceptual: representación lógica, aproximada y simplificada; luego se traduce a modelo ejecutable; se revisa y refina.
- 5 pasos: entidades y atributos → reglas → interacciones lógicas → verificación (reglas válidas respecto al real) → aleatoriedad.
- Variables ocultas (p. ej. distinta afluencia o carga entre periodos experimentales) hacen no comparables los resultados.
- No experimentar en el sistema real si: no existe, costo elevado, perjuicio o incomodidad, tiempo irrealizable, peligro, variables inaccesibles o fuera de rango.
- Ejemplos: taller (grupos de máquinas, 3 tipos de piezas, secuencias, cola si no hay máquina libre, tiempos aleatorios); pizzería (pedido, horno, cola; primer horno libre).

**Reglas aplicables a un producto de software**
- Al comparar dos estrategias (p. ej. A/B), ejecutarlas en el mismo periodo y con la misma carga para evitar variables ocultas.
- Verificar que las reglas implementadas representan el comportamiento real antes de usar el modelo para decidir.
- Representar explícitamente la aleatoriedad (tiempos variables) en los modelos de capacidad.

**Artefactos sugeridos**
- Modelo conceptual con entidades, atributos y reglas; tabla de razones para no experimentar en real.

## 03 - Tipos de modelos
**Conceptos clave**
- Modelos: mental (experiencia, intuición), verbal (palabras, manual), físico (a escala, maqueta), matemático (analítico o por simulación). Finalidad de la simulación: comprobar o responder una hipótesis.
- Determinista (todas las entradas conocidas; citas con tiempos fijos) vs estocástico (alguna entrada aleatoria; parqueo) → múltiples experimentos y estadística.
- Estático (un instante o sin tiempo) vs dinámico (evoluciona en el tiempo; caso típico de la simulación).

**Reglas aplicables a un producto de software**
- En modelos estocásticos (p. ej. pruebas de carga con llegadas aleatorias), ejecutar varias réplicas y reportar estadísticas, no una sola corrida.
- Formular la hipótesis a responder antes de construir una simulación.

**Artefactos sugeridos**
- Tabla de clasificación de modelos; clasificación de un caso (estocástico/dinámico).

## 04 - Simulación: concepto, ventajas y pasos de un estudio
**Conceptos clave**
- Simulación: desarrollo lógico-matemático que imita un proceso real en el tiempo; genera historia artificial; dos pasos básicos: desarrollo del modelo (validado) y experimentación.
- Ventajas: modificable rápido, más barato que cambiar el real, fácil de comprender, sistemas complejos, a veces único medio. Desventajas: costoso y lento de desarrollar/validar, muchas corridas, difícil de aceptar, no siempre óptimo, falso sentido de seguridad.
- 12 pasos: definición del problema; planificación (recursos); definición del sistema; formulación conceptual (componentes, variables, interacciones); diseño preliminar del experimento (entradas/salidas); datos de entrada; traducción a lenguaje de simulación; verificación y validación; diseño experimental final (réplicas); experimentación; análisis e interpretación; implementación y documentación.

**Reglas aplicables a un producto de software**
- Verificar y validar todo modelo o simulación antes de experimentar con él.
- Documentar el modelo y sus resultados al cerrar el estudio.
- No tratar una simulación como garantía: contrastarla con datos reales (falso sentido de seguridad).

**Artefactos sugeridos**
- Plan de estudio de simulación con los 12 pasos; tabla de ventajas/desventajas.

## 05 - Teoría de colas I: llegadas Poisson y exponencial
**Conceptos clave**
- Sistema de colas: llegadas a una unidad de servicio, espera si el servidor está ocupado; red de colas (nodos = grupos de máquinas, arcos = itinerarios). Elementos: población fuente (finita/infinita), proceso de llegadas (determinista o aleatorio), cola, servidor.
- Poisson (discreta): número de llegadas en T, P(n) = e^(−λT)(λT)^n / n!. Exponencial (continua): tiempo entre llegadas, media 1/λ.
- Taller: 50 trabajos en 8 h → λ = 6,25/h; 1/λ = 0,16 h ≈ 9,6 min. Ventanilla 12/h → 5 min.

**Reglas aplicables a un producto de software**
- Medir la tasa de llegada λ (solicitudes por unidad de tiempo) del sistema y derivar el tiempo medio entre llegadas 1/λ.
- Modelar llegadas aleatorias de usuarios/solicitudes como Poisson con tiempos entre llegadas exponenciales, salvo que los datos indiquen otra cosa.

**Artefactos sugeridos**
- Cálculo de λ y 1/λ; cálculo de P(n) con Poisson.

## 06 - Teoría de colas II: notación de Kendall y M-M-1
**Conceptos clave**
- Kendall A/B/s/K/N/D: llegadas, servicio (M markoviana, D determinista, G general), servidores, capacidad, población, disciplina (FIFO, LIFO, prioridad). M/M/1: Poisson, exponencial, 1 servidor, K y N infinitas, FIFO.
- ρ = λ/μ (M/M/s: λ/(sμ)); estable si ρ < 1; si ρ ≥ 1 la cola crece sin límite.
- M/M/1: L = ρ/(1 − ρ); Lq = ρ²/(1 − ρ); W = 1/(μ − λ); Wq = ρ/(μ − λ); Little: L = λW, Lq = λWq.
- Cajero: λ = 7,5/h, μ = 12/h, ρ = 0,625, Lq ≈ 1,04, Wq ≈ 8,3 min, P(n ≥ 2) = ρ² ≈ 0,39. Ventanilla: λ = 10, μ = 15 → ρ ≈ 0,67, L = 2, W = 12 min; λ = 15 → ρ = 1 inestable.

**Reglas aplicables a un producto de software**
- Dimensionar servidores/workers para que la utilización ρ = λ/(s·μ) sea < 1 con la carga pico esperada; alertar al acercarse a 1.
- Estimar tiempos de espera con W = 1/(μ − λ) y Wq = ρ/(μ − λ) y contrastarlos con el objetivo de latencia.
- Declarar la disciplina de la cola de trabajos (FIFO, LIFO o prioridad) explícitamente.
- Usar la ley de Little (L = λW) para verificar la coherencia de métricas de cola observadas.

**Artefactos sugeridos**
- Notación de Kendall del sistema; cálculo de ρ, L, Lq, W, Wq; prueba de inestabilidad con ρ ≥ 1.

## 07 - Metodología de simulación y diseño experimental
**Conceptos clave**
- 6 etapas: formulación (preguntas, hipótesis, resultados; variables modificables y rangos), modelo matemático, programa (diagrama de flujo, datos de entrada y condiciones iniciales, generación de datos), validación, diseño experimental, análisis.
- Variables endógenas (controlables o estimables) vs exógenas (fuera de control, aleatorias o tendencias); modelo ni muy simple ni muy complejo.
- Validación: datos históricos y exactitud de proyección; prueba y error; proposición predictiva con grado de verdad; criterios de tiempo significativos para no atribuir al azar.
- Diseño experimental: factor (se manipula) y respuesta (se mide); controlado/observado; cuantitativo/cualitativo; convergencia estocástica (puede ser lenta → Montecarlo); exceso de factores (p. ej. 1.500 combinaciones) → efectos principales; respuestas múltiples → varios experimentos.

**Reglas aplicables a un producto de software**
- En todo experimento (p. ej. de rendimiento o de producto), definir factor, niveles y respuesta medible antes de ejecutarlo.
- Validar modelos de pronóstico contra datos históricos y medir la exactitud de proyección.
- Definir una duración mínima significativa del experimento para no atribuir resultados al azar.
- Con muchas combinaciones de factores, analizar solo efectos principales.

**Artefactos sugeridos**
- Tabla factor/niveles/respuesta; diagrama de flujo del programa; comparación simulado vs histórico.

## 08 - Simulación con Arena
**Conceptos clave**
- Arena: orientada al proceso (experiencia de la entidad), sobre SIMAN; módulos de diagrama de flujo y de datos (hoja de cálculo). Paneles: Basic Process, Reports, Navigate, Advanced Process, Advanced Transfer, Blocks and Elements.
- Entidades dinámicas (se crean, circulan, salen) con atributos (tiempo de llegada, prioridad, color).
- Módulos: Create (tiempo entre llegadas), Process (captura/libera recursos), Dispose (fin, estadísticas), Assign, Decide (condición o probabilidad), Record. Datos: Schedule, Failure, Statistics.
- Célula productiva: torno NORM(3,1), taladro TRIA(2;3;4,5) con operador, rectificadora NORM(3,5;1,5) min; llegadas EXPO(3,5) min; 50 horas.

**Reglas aplicables a un producto de software**
- Si se simula un flujo, modelarlo como Create → Process (con recursos) → Decide → Dispose, con distribuciones explícitas por etapa.
- Registrar estadísticas al salir cada entidad (tiempo en sistema, costos).

**Artefactos sugeridos**
- Diagrama de flujo de módulos Arena; tabla de distribuciones por estación.

## 09 - Patrones aleatorios, números aleatorios y algoritmos de simulación discreta (fuente: conocimiento general)
**Conceptos clave**
- Distribuciones: exponencial (continua, media 1/λ), normal (μ, σ), binomial (éxitos en n ensayos, p), Poisson (llegadas en intervalo), geométrica (ensayos hasta el primer éxito).
- Identificar patrones: recoger datos → histograma → proponer distribución y estimar parámetros → bondad de ajuste (chi-cuadrado, Kolmogorov-Smirnov) → datos de entrada.
- Pseudoaleatorios: determinista y reproducible con semilla; congruencial lineal X(n+1) = (a·X(n) + c) mod m; u = X/m ∈ (0, 1); uniformes e independientes.
- Transformada inversa: exponencial x = −ln(1 − u)/λ (λ = 0,5, u = 0,63 → 2 min).
- Eventos discretos: inicializar (reloj 0, estado, eventos) → tomar evento de menor tiempo → avanzar el reloj a ese tiempo → ejecutar y programar nuevos eventos → repetir y reportar.
- Lenguajes por eventos (control total, más trabajo) vs por procesos (Arena); comunes: reloj, lista de eventos, números aleatorios, estadísticas.

**Reglas aplicables a un producto de software**
- Fijar y registrar la semilla de todo generador pseudoaleatorio usado en simulaciones o pruebas para que sean reproducibles.
- Ajustar la distribución de entrada a datos reales con histograma y prueba de bondad de ajuste (chi-cuadrado o K-S) antes de usarla.
- En simuladores de eventos discretos, usar una lista de eventos ordenada por tiempo y avanzar el reloj al próximo evento, no en pasos fijos.

**Artefactos sugeridos**
- Histograma con prueba de bondad de ajuste; cálculo por transformada inversa; diagrama del algoritmo de eventos discretos.

## 10 - Econometría y modelos econométricos (fuente: conocimiento general)
**Conceptos clave**
- Econometría: economía + matemática + estadística para estimar relaciones; pronosticar y evaluar políticas; relacionada con la simulación.
- Y = β0 + β1X + ε; β1 = cambio esperado en Y por unidad de X; mínimos cuadrados minimiza Σ(Yi − β0 − β1Xi)²; R² ∈ [0, 1] = proporción de variación explicada.
- Supuestos: linealidad; errores con media cero, varianza constante, independientes y normales; sin multicolinealidad fuerte.
- Ejemplos: Ventas = 20 + 3·Publicidad → con 10, 50 mil; R² = 0,85. Ventas = 40 + 2·Visitas → con 15, Q70.000; R² = 0,60 → 40 % por otros factores. El modelo estimado puede ser entrada de una simulación.

**Reglas aplicables a un producto de software**
- Reportar R² junto con todo pronóstico basado en regresión e indicar la proporción no explicada.
- Comprobar los supuestos clásicos (linealidad, errores, multicolinealidad) antes de usar la regresión para decidir.

**Artefactos sugeridos**
- Modelo estimado con interpretación de β1, pronóstico y R².

## Aplicación al MVP
1. Dimensionar la capacidad del backend con teoría de colas: medir λ y μ y exigir ρ = λ/(s·μ) < 1 en el pico, con alerta antes de llegar a 1 (video 06).
2. Estimar latencia de colas de trabajos con W y Wq de M/M/1 y validar con la ley de Little sobre métricas observadas (video 06).
3. Diseñar pruebas de carga con llegadas Poisson/exponenciales, varias réplicas y estadísticas, no una corrida única (videos 03, 05).
4. En experimentos A/B o de rendimiento, comparar variantes en el mismo periodo y carga para evitar variables ocultas; definir factor, respuesta y duración mínima (videos 02, 07).
5. Modelar el dominio con entidades, atributos, estado y eventos que lo cambian antes del diseño de datos (videos 01, 02).
6. Fijar y registrar semillas de generadores aleatorios en simulaciones y pruebas (video 09).
7. Ajustar distribuciones de entrada a datos reales con bondad de ajuste (chi-cuadrado o K-S) antes de usarlas (video 09).
8. Verificar y validar cualquier modelo o pronóstico contra datos históricos antes de decidir con él, y documentarlo (videos 04, 07, 10).
