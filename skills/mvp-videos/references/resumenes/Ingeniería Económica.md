<!-- hash: a6b2a647bde2 -->
# Ingeniería Económica — resumen

## 01 - Qué es la ingeniería económica: costo de oportunidad y decisiones
**Conceptos clave**
- Economía = asignación de recursos escasos. Ingeniería económica = principios económicos aplicados a ingeniería: formular, estimar y evaluar resultados cuando hay alternativas para un propósito.
- Costo de oportunidad = valor de la segunda mejor opción (A Q600 vs B Q450 → costo de oportunidad de A = Q450; si se elige C sin ganancia, es Q600).
- Curvas de indiferencia: misma satisfacción; convexas al origen; pendiente negativa; no se cruzan (transitividad); insaciabilidad (la más lejana al origen).
- Aversión a la pérdida: las pérdidas duelen el doble; decidir con números y comparar todas las alternativas.
- Proceso: entender el problema → reunir información y definir alternativas → estimar flujos y elegir criterios → evaluar con análisis de sensibilidad → elegir, implementar y vigilar.

**Reglas aplicables a un producto de software**
- Toda decisión de inversión del producto (construir, comprar, contratar) compara al menos dos alternativas más la de no hacer nada, con flujos estimados en números.
- Registrar el costo de oportunidad (segunda mejor opción) junto con la alternativa elegida.
- Incluir análisis de sensibilidad antes de decidir y vigilar resultados tras implementar.

**Artefactos sugeridos**
- Tabla de alternativas con ganancia y costo de oportunidad; diagrama del proceso de decisión en 5 pasos.

## 02 - La tasa de interés: componentes y riesgos
**Conceptos clave**
- i = (Y − X) / X (Q10,000 → Q10,700: 7 %).
- r = k* + π + Ri + Rl + Rv: libre de riesgo (deudor más seguro, EE. UU.), inflación esperada, incumplimiento, liquidez, vencimiento. Más inflación, riesgo o plazo → más tasa.
- Ejemplo: 2 + 4 + 1 + 0.5 + 1.5 = 9 %; con π = 6 % → 11 %. Garantía fácil de vender reduce riesgo de liquidez (e incumplimiento).
- Política monetaria: menos liquidez → más tasa; tasa líder del banco central. Ejemplo de clase: tasa ≈ 6 %, inflación ≈ 9 % en Guatemala.

**Reglas aplicables a un producto de software**
- Si el producto calcula tasas, componer la tasa como suma explícita de k*, π, Ri, Rl y Rv, cada componente configurable.
- Probar el cálculo con los casos del curso: 9 % y 11 %.

**Artefactos sugeridos**
- Tabla de componentes de la tasa y su efecto; cálculo de tasa por componentes.

## 03 - Interés simple vs compuesto, tasa nominal vs efectiva y capitalización continua
**Conceptos clave**
- Simple: F = P(1 + n·i) (lineal). Compuesto: F = P(1 + i)^n (exponencial). Q1,000 al 10 %: años 1-3 simple 1,100/1,200/1,300; compuesto 1,100/1,210/1,331.
- Nominal r (TPA) no capitaliza; efectiva i (RPA) sí, normalmente anual.
- i por periodo = r/m; i_a = (1 + r/m)^m − 1. 18 % semanal: 0.346 % → 19.68 %. 12 % mensual: 1 % → 12.68 %; Q10,000 → Q11,268.25.
- Continua: F = P·e^(rt); i_a = e^r − 1.
- Regla del 69 (o 72): años para duplicar ≈ 69 / tasa % (10 % → ≈ 7 años; 12 % → ≈ 5.75).

**Reglas aplicables a un producto de software**
- Mostrar al usuario la tasa efectiva anual junto a la nominal en cualquier producto financiero, calculada con i_a = (1 + r/m)^m − 1.
- Etiquetar si el interés es simple o compuesto y el número de capitalizaciones m.
- Probar con los valores del curso: 12 % mensual → 12.68 %; 18 % semanal → 19.68 %.

**Artefactos sugeridos**
- Tabla simple vs compuesto; cálculo de tasa efectiva; pruebas con valores de referencia.

## 04 - Factores de pago único: F-P y P-F
**Conceptos clave**
- Diagrama de flujo: P en periodo 0, F en periodo n.
- (F/P, i, n) = (1 + i)^n; (P/F, i, n) = 1/(1 + i)^n (inverso).
- Ejemplos: 5,000 al 8 % 5 años → Q7,346.64 (factor 1.4693); F 10,000 al 6 % 4 años → P Q7,920.94 (0.7921); Q15 al 1 % semanal → Q15.15; 20,000 al 7 % 6 años → Q30,014.60; 50,000 al 5 % 10 años → P Q30,695.66.
- Más n o i → mayor F y menor P. Excel: VF y VA.

**Reglas aplicables a un producto de software**
- Implementar F/P y P/F como funciones puras y verificar que P/F × F/P = 1.
- Probar con los ejemplos del curso (Q7,346.64; Q7,920.94; Q30,014.60; Q30,695.66).

**Artefactos sugeridos**
- Diagrama de flujo de efectivo de cantidad única; tabla de ejemplos numéricos.

## 05 - Series uniformes: P-A, A-P, F-A, A-F
**Conceptos clave**
- A = pago uniforme al final de cada periodo durante n periodos.
- P/A = [(1 + i)^n − 1] / [i(1 + i)^n]; A/P (recuperación de capital, cuota de préstamo) = inverso.
- F/A = [(1 + i)^n − 1] / i; A/F (fondo de amortización) = i / [(1 + i)^n − 1].
- Ejemplos: 500 × 5 años al 8 % → P Q1,996.36 (3.9927); préstamo 50,000, 5 años, 10 % → A Q13,189.87 (0.26380), total ≈ Q65,949, intereses ≈ Q15,949; 1,000 × 10 años al 6 % → F Q13,180.79 (13.1808); meta 100,000 en 8 años al 5 % → A Q10,472.18 (0.10472).

**Reglas aplicables a un producto de software**
- Calcular la cuota de un préstamo con A/P y mostrar total pagado e intereses totales.
- Asumir pagos al final de cada periodo salvo que se indique lo contrario, y documentarlo.
- Probar con los 4 ejemplos resueltos del curso.

**Artefactos sugeridos**
- Tabla de los cuatro factores; cálculo de cuota, total e intereses.

## 06 - Gradiente aritmético: P-G y A-G
**Conceptos clave**
- Flujo que cambia una cantidad constante G desde el periodo 2: b, b+G, …, b+(n−1)G. Serie total = base b (anualidad) + gradiente.
- P/G = [(1 + i)^n − i·n − 1] / [i²(1 + i)^n]; A/G = 1/i − n / [(1 + i)^n − 1].
- P_t = b(P/A) + G(P/G) creciente; − si decreciente.
- Ejemplo: b = 10,000, G = 1,000, i = 1 % mensual, n = 12: P_b Q112,551 (11.2551), P_g Q60,567 (60.5667), P_t Q173,117; A = 10,000 + 5,382 = Q15,382 (A/G 5.3815).
- Mantenimiento b = 2,000, G = 500, 5 años, 10 %: P_t Q11,012.47.

**Reglas aplicables a un producto de software**
- Proyectar flujos crecientes en cantidad fija como base + gradiente, nunca solo con la base.
- Restar el gradiente cuando el flujo decrece.

**Artefactos sugeridos**
- Tabla de descomposición b + kG; cálculo de P_t y equivalente anual.

## 07 - Gradiente geométrico
**Conceptos clave**
- Flujo que cambia un porcentaje g: A₁(1 + g)^(k). 10,000 al 10 % mensual → mes 3 Q12,100, mes 12 ≈ 28,531.
- i ≠ g: P = A₁[1 − ((1 + g)/(1 + i))^n] / (i − g). i = g: P = n·A₁/(1 + i) (12 × 10,000 / 1.10 = Q109,090.91).
- i = 2 %, g = 10 %, n = 12 → P = Q184,328.67.
- Ingresos y gastos con g distinto se calculan por separado: VP neto = P ingresos − P gastos (el neto no es geométrico). Caso: ingresos 1,000,000 a 4 % y gastos 800,000 a 6 %, 10 años, 10 % → Q7,155,029 − Q6,191,014 = Q964,015; flujo constante 500,000 → Q3,072,284 (gana).

**Reglas aplicables a un producto de software**
- Manejar el caso i = g con su fórmula especial (la general divide entre cero).
- Proyectar ingresos y gastos con tasas de crecimiento propias por separado; no aplicar un único g al flujo neto.

**Artefactos sugeridos**
- Presupuesto con ingresos y gastos separados; cálculo de VP neto; prueba del caso i = g.

## 08 - TMAR-WACC y valor presente de alternativas con vidas iguales
**Conceptos clave**
- Independientes: aceptar todos con VP ≥ 0 (restricción: presupuesto). Mutuamente excluyentes: elegir uno, el de mayor VP.
- Activo = Pasivo + Capital; WACC = Σ(peso × costo): 40 % deuda al 10 % + 60 % capital al 15 % = 13 % → TMAR.
- VP = costo inicial + operación(P/A) + salvamento(P/F); elegir el mayor (menos negativo). Considerar no hacer nada.
- Luces (10 %, 5 años): LED −5,787.52; halógenas −5,936.23; xenón −6,127.45 → LED. Máquinas (12 %, 4 años): A −26,569.98, B −27,397.04 → A.

**Reglas aplicables a un producto de software**
- Fijar la TMAR del proyecto a partir del WACC antes de evaluar alternativas.
- Evaluar alternativas excluyentes de igual vida con VP e incluir siempre la opción de no hacer nada.

**Artefactos sugeridos**
- Diagrama de flujo por alternativa; tabla de VP comparados; cálculo de WACC.

## 09 - Vidas diferentes (MCM), costo capitalizado y periodo de recuperación
**Conceptos clave**
- Vidas diferentes: repetir cada alternativa hasta el MCM (3 y 2 → 6) y comparar VP. Apartamentos al 8 %: A −32,102.52, B −43,631.09 → A.
- Vida infinita: P = A/i; CC = costos únicos + A_total/i; costo periódico a anual con A/F. Puente (6 %): A ≈ 52.7 M, B ≈ 40.8 M → B. Tanque: CC = Q10,688,921.
- Payback = inversión / ahorro periódico (40,000 / 2,500 = 16 meses); solo orientación: ignora flujos posteriores y valor del dinero; si la vida (14 meses) < payback, no recupera.

**Reglas aplicables a un producto de software**
- Comparar alternativas de distinta vida (p. ej. licencias de 2 y 3 años) solo sobre el MCM o con valor anual, nunca con VP directo.
- No elegir entre alternativas usando solo el payback; usarlo como dato complementario.
- Convertir costos periódicos recurrentes a anual con A/F antes de sumarlos.

**Artefactos sugeridos**
- Diagrama con repeticiones hasta el MCM; cálculo de costo capitalizado; cálculo de payback.

## 10 - Tasa interna de retorno (TIR) y análisis incremental
**Conceptos clave**
- TIR: tasa con Σ flujo_t / (1 + TIR)^t = 0. Un proyecto: TIR ≥ TMAR → aceptar.
- Múltiples TIR: regla de los signos (k cambios → hasta k TIR; ejemplo de clase 6 cambios, TIR ≈ 6 % y ≈ 53 %); Norstrom: flujo acumulado que empieza negativo y cambia de signo una vez → TIR única; si no, usar VP.
- Incremental: ordenar por inversión, validar la menor (TIR ≥ TMAR), flujo mayor − menor, TIR incremental ≥ TMAR → elegir la mayor.
- Ejemplo TMAR 10 %: A 15.24 %, B 13.82 %, B − A 12.38 % → B (VP B 1,987 > A 1,372). Caso TMAR 15 %: X 16.37 %, Y 14.96 %, incremental 12.59 % → X.

**Reglas aplicables a un producto de software**
- No elegir entre alternativas excluyentes por la TIR individual más alta; aplicar análisis incremental o VP.
- Antes de reportar una TIR, contar cambios de signo y aplicar Norstrom; si no hay TIR única, reportar VP.

**Artefactos sugeridos**
- Tabla de TIR individual e incremental; verificación de cambios de signo.

## 11 - Análisis de reemplazo y vida útil económica
**Conceptos clave**
- Motivos: rendimiento disminuido, requisitos alterados, obsolescencia. Defensor (actual) vs retador (mejor reemplazo). Costo inicial del defensor = valor comercial actual + mejoras; excluir costos hundidos.
- VUE: n con VA de costos mínimo. CRC_n = (P − S_n)(A/P, i, n) + S_n·i; COA_n = [Σ C_t/(1 + i)^t](A/P, i, n); VA_n = CRC_n + COA_n.
- Ejemplo P = $13,000, 10 %: VA 7,800 / 6,276.19 / 6,132.33 / 6,556.30 / 6,579.84 → VUE = 3 años.
- Caso: defensor Q7,612.69 vs retador Q5,399.10 → reemplazar; los Q30,000 originales son costo hundido.

**Reglas aplicables a un producto de software**
- Al decidir reemplazar un componente o sistema existente, valorar el actual a su valor de mercado actual y excluir lo ya invertido (costo hundido).
- Comparar defensor y retador por VA de costos con costos actuales y elegir el menor.

**Artefactos sugeridos**
- Tabla de VA por año para hallar la VUE; comparación defensor-retador.

## 12 - Proyecto: presupuesto y viabilidad de un negocio
**Conceptos clave**
- 4 secciones: modelo de negocio (propuesta de valor, mercado, canales, relaciones); estimación de costos (inversión, variables, fijos); demanda y precio (clientes × tarifa); decisión de viabilidad (VP, TIR, recuperación con TMAR). Evaluación 20 puntos (presentación, realismo, Excel, relación con propuesta de valor, 5 c/u); grupos de 3-4.
- Gastos: inversión (al inicio), fijos (no cambian con la demanda; frecuencia, monto, modalidad), variables (dependen de clientes; identificar la variable); costo hundido fuera.
- Parque VR: inversión 760,040; variables 65,000; fijos 241,390.26; ingresos Q14,750/día = Q442,500/mes; utilidad Q136,109.74/mes; payback 5.6 meses; VP 36 meses al 1 % Q3,337,885; equilibrio ≈ 1,918 clientes/mes.
- Cafetería: ingresos Q31,500, variables Q12,600, utilidad Q9,900, payback 12.1 meses, VP 24 meses al 1 % = Q90,310 → viable.
- Viable si VP ≥ 0 o TIR ≥ TMAR; payback solo como guía; mostrar supuestos.

**Reglas aplicables a un producto de software**
- Acompañar el MVP de un business case con las 4 secciones: modelo de negocio, costos, demanda × precio, viabilidad.
- Clasificar cada costo como inversión, fijo o variable, e indicar de qué variable depende cada variable.
- Declarar la viabilidad con VP ≥ 0 a la TMAR sobre un horizonte explícito; payback solo como guía.
- Hacer explícitos todos los supuestos (clientes/día, tarifas, periodicidad de gastos).

**Artefactos sugeridos**
- Hoja de Excel ordenada con presupuesto, ingresos, utilidad, payback, VP, TIR y punto de equilibrio.

## Aplicación al MVP
1. Elaborar el business case del MVP con las 4 secciones del proyecto y decidir viabilidad con VP ≥ 0 a la TMAR en un horizonte explícito (video 12).
2. Clasificar costos del MVP (infraestructura, licencias, personal) en inversión, fijos y variables, indicando de qué depende cada variable (p. ej. usuarios activos) (video 12).
3. Fijar la TMAR con el WACC y evaluar decisiones de construir/comprar con VP, incluida la opción de no hacer nada (video 08).
4. Comparar servicios con contratos de distinta duración sobre el MCM o con valor anual; no usar payback como único criterio (video 09).
5. Proyectar ingresos y costos con tasas de crecimiento separadas (gradiente geométrico), manejando el caso i = g (video 07).
6. Elegir entre alternativas excluyentes con análisis incremental, no con la TIR individual más alta; verificar unicidad de la TIR (video 10).
7. En decisiones de reemplazo de componentes, ignorar costos hundidos y comparar VA de costos actuales (video 11).
8. Si el MVP incluye funciones financieras: implementar factores F/P, P/F, P/A, A/P, F/A, A/F, P/G, A/G y gradiente geométrico como funciones puras con pruebas sobre los valores del curso (videos 04-07).
9. Si el MVP muestra tasas: mostrar la efectiva anual junto a la nominal, indicando simple/compuesto y m (video 03).
