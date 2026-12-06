# Sistemas Inalámbricos

Videos: 8. Nombre en las specs: Sistemas Inalámbricos.

## 01 - Introducción a las comunicaciones digitales
*Spec:* `specs/Sistemas Inalámbricos - 01 - Introducción a las comunicaciones digitales.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Introducción a las ==comunicaciones digitales==
*Modelo del sistema · baudios · capacidad de Shannon*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema uno: introducción a las comunicaciones digitales. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Modelo de un sistema de comunicación digital
**Fuente → Codificar → Modular → Canal → Receptor**
- **Fuente**: Genera información
- **Codificar**: Convierte a bits
- **Modular**: Bits a ondas
- **Canal**: Medio con ruido
- **Receptor**: Demodula y decodifica
*Cadena completa: fuente, codificador, modulador, canal, demodulador y decodificador. El canal agrega ruido y distorsión*
> Narración: El modelo de un sistema de comunicación digital: la fuente genera la información; el codificador la convierte en bits; el modulador convierte los bits en ondas; el canal es el medio, con ruido; el demodulador convierte las ondas en símbolos; y el decodificador recupera el mensaje. El canal agrega ruido y distorsión, y el receptor debe decidir qué se transmitió.

### Funciones de la capa física inalámbrica
- **Modulación y demodulación** de la señal
- **Codificación** para detectar y corregir errores
- **Sincronización** de portadora, símbolo y trama
- **Detección** de la señal en presencia de **ruido**
- Elegir la **banda de frecuencia** y considerar la **propagación**
> Narración: Las funciones de la capa física inalámbrica son: modulación y demodulación; codificación para detectar y corregir errores; sincronización de portadora, símbolo y trama; detección de la señal en presencia de ruido; y elegir la banda de frecuencia considerando la propagación.

### Bit rate y symbol rate
- Bits por símbolo: `b = log2(M)` — M = número de símbolos de la constelación
- Velocidad de bits: `Rb = Rs · log2(M)` — Rs = velocidad de símbolos en baudios
- Ejemplo: `Rs = 1 Mbaud, M = 16 → Rb = 1 × 4 = 4 Mbps`
> Narración: Los bits por símbolo son log en base dos de M, donde M es el número de símbolos de la constelación. La velocidad de bits es Rb igual a Rs por log en base dos de M, con Rs en baudios. Por ejemplo, un megabaudio con M igual a dieciséis da Rb igual a uno por cuatro, cuatro megabits por segundo.

### Capacidad de Shannon
- Capacidad del canal: `C = B · log2(1 + SNR)` — B en Hz; SNR en escala lineal; C en bps
- SNR en decibelios: `SNR(dB) = 10 · log10(S / N)` — 30 dB = 1 000 veces · 20 dB = 100 veces · 10 dB = 10 veces
- Ejemplo: `B = 1 MHz, SNR = 30 dB → C ≈ 1 M × log2(1001) ≈ 10 Mbps`
> Narración: La capacidad de Shannon es C igual a B por log en base dos de uno más S N R, con B en hertz, la S N R en escala lineal, y C en bits por segundo. La S N R en decibelios es diez por log diez de S entre N: treinta decibelios son mil veces, veinte son cien veces y diez son diez veces. Por ejemplo, con un megahertz y treinta decibelios, la capacidad es cerca de diez megabits por segundo.

### Quiz: Si Rs = 2 Mbaud y se usa una constelación de M = 8 símbolos, la velocidad de bits es:
- a) 2 Mbps
- b) 4 Mbps
- c) 6 Mbps
- d) 16 Mbps
**Correcta: c** — Rb = 2 × log2(8) = 2 × 3 = 6 Mbps.

### Quiz: Un SNR de 30 dB equivale a una relación lineal de:
- a) 30
- b) 300
- c) 1 000
- d) 3 000
**Correcta: c** — 30 dB = 10^(30/10) = 1 000.

### Quiz: ¿Qué bloque del sistema convierte bits en ondas para el canal?
- a) Demodulador
- b) Codificador de fuente
- c) Modulador
- d) Decodificador
**Correcta: c** — El modulador mapea bits a ondas.

### Caso práctico
**Enunciado:** Un enlace inalámbrico usa B = 2 MHz y SNR = 20 dB. (1) ¿Qué SNR lineal es? (2) Capacidad de Shannon aproximada. (3) ¿Cuántos bits por símbolo con M = 16? (4) Si Rs = 1 Mbaud con M = 16, ¿cuál es Rb y cómo se compara con C? ==Resuelva.==
**Solución:**
- (1) **10^(20/10) = 100**
- (2) **C = 2 M × log2(101) ≈ 2 M × 6,66 ≈ 13,3 Mbps**
- (3) **log2(16) = 4 bits** por símbolo
- (4) **Rb = 1 × 4 = 4 Mbps**, menor que **C ≈ 13,3 Mbps**: es posible transmitir sin errores

### Resumen para el examen
- **Cadena:** fuente → codificador → modulador → canal → demodulador → decodificador
- **Rb = Rs · log2(M)**; Rs en baudios
- **Shannon:** C = B·log2(1 + SNR)
- **SNR(dB) = 10·log10(S/N)**; 30 dB = 1 000
> Narración: Para llevar al examen. La cadena es fuente, codificador, modulador, canal, demodulador y decodificador. Rb es Rs por log en base dos de M, con Rs en baudios. Shannon: C igual a B por log en base dos de uno más S N R. Y la S N R en decibelios es diez log diez de S entre N; treinta decibelios son mil veces.

## 02 - Señales pasa-banda y banda-base
*Spec:* `specs/Sistemas Inalámbricos - 02 - Señales pasa-banda y banda-base.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Señales ==pasa-banda== y banda-base
*Portadora · ancho de banda · I/Q · conversión*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema dos: señales pasa-banda y banda-base. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Banda-base vs pasa-banda
**Banda-base**
- Espectro **alrededor de 0 Hz**
- Es la señal **de información**, antes de modular
- Se procesa **digitalmente** con facilidad
- No se **irradia** bien por el aire
**Pasa-banda**
- Espectro **alrededor de la portadora fc**
- Es la señal **modulada**, lista para el canal
- Usa una **banda de RF** asignada
- Se transmite por **antenas**
> Narración: La señal en banda base tiene su espectro alrededor de cero hertz. Es la señal de información, antes de modular, se procesa digitalmente con facilidad y no se irradia bien por el aire. La señal pasa-banda tiene su espectro alrededor de la portadora f c. Es la señal modulada, lista para el canal, usa una banda de radiofrecuencia asignada y se transmite por antenas.

### Ancho de banda
- Banda de la señal pasa-banda: `de fc − B/2 a fc + B/2` — B = ancho de banda de la señal alrededor de la portadora
- Banda-base equivalente: `de −B/2 a +B/2` — El espectro se traslada a cero hertz
- Regla práctica: `B ≪ fc` — Banda angosta: el ancho es mucho menor que la portadora
> Narración: La banda de una señal pasa-banda va de f c menos B medios a f c más B medios, donde B es el ancho de banda alrededor de la portadora. La banda-base equivalente va de menos B medios a más B medios: el espectro se traslada a cero hertz. Y la regla práctica es que B es mucho menor que f c: banda angosta.

### Representación en banda base (I/Q)
- Señal pasa-banda real: `x(t) = Re{ xb(t) · e^(j2π fc t) }` — xb(t) = envolvente compleja (banda-base)
- Componentes: `xb(t) = I(t) + j·Q(t)` — I = en fase · Q = en cuadratura
- Forma en cosenos: `x(t) = I(t)·cos(2π fc t) − Q(t)·sen(2π fc t)`
> Narración: La señal pasa-banda real es x de t igual a la parte real de x b de t por e elevado a j dos pi f c t, donde x b es la envolvente compleja en banda base. Esa envolvente se descompone en I de t más j Q de t: I es la componente en fase y Q la componente en cuadratura. En forma de cosenos, x de t es I por coseno de dos pi f c t, menos Q por seno de dos pi f c t.

### Conversión ascendente y descendente
**Banda-base → Up-conversion → Canal RF → Down-conversion → Banda-base**
- **Banda-base**: I(t) y Q(t) digitales
- **Up-conversion**: Mezcla con la portadora fc
- **Canal RF**: Antena y propagación
- **Down-conversion**: Traslada fc a 0 Hz
- **Banda-base**: Se recupera I y Q
*Transmisor: banda-base → pasa-banda · Receptor: pasa-banda → banda-base*
> Narración: La conversión ascendente, o up conversion, mezcla la banda-base, con I y Q, con la portadora f c para llevarla a radiofrecuencia. Luego viaja por el canal. En el receptor, la conversión descendente, o down conversion, traslada f c a cero hertz y se recuperan I y Q. El transmisor pasa de banda-base a pasa-banda; el receptor, de pasa-banda a banda-base.

### Quiz: Una señal pasa-banda tiene su espectro concentrado alrededor de:
- a) 0 Hz
- b) La frecuencia de la portadora fc
- c) Infinito
- d) La frecuencia de muestreo
**Correcta: b** — Pasa-banda = espectro alrededor de fc.

### Quiz: En la representación I/Q, la componente Q es:
- a) La envolvente de amplitud
- b) La componente en fase
- c) La portadora
- d) La componente en cuadratura
**Correcta: d** — I = en fase; Q = en cuadratura (desfasada 90°).

### Quiz: La conversión descendente (down-conversion) en el receptor:
- a) Traslada la señal de fc a banda-base
- b) Amplifica la portadora
- c) Sube la frecuencia a RF
- d) Cifra la información
**Correcta: a** — Lleva el espectro desde fc hasta cero hertz.

### Caso práctico
**Enunciado:** Un sistema Wi-Fi usa fc = 2,4 GHz y una señal de B = 20 MHz. (1) ¿Entre qué frecuencias está la señal pasa-banda? (2) ¿Qué rango tiene su banda-base equivalente? (3) ¿Se cumple B ≪ fc? (4) ¿Qué hace la down-conversion en el receptor? ==Resuelva.==
**Solución:**
- (1) **2,4 GHz ± 10 MHz** → de **2,390 GHz a 2,410 GHz**
- (2) **−10 MHz a +10 MHz**, centrada en **0 Hz**
- (3) **Sí**: 20 MHz ≪ 2 400 MHz (menos del 1 %)
- (4) **Traslada la señal de 2,4 GHz a banda-base**, recuperando I y Q

### Resumen para el examen
- **Banda-base:** alrededor de 0 Hz · **pasa-banda:** alrededor de fc
- **Banda:** fc ± B/2 · banda angosta: **B ≪ fc**
- **x(t) = Re{xb(t)·e^(j2πfct)}** con **xb = I + jQ**
- **Up-conversion** (TX) y **down-conversion** (RX)
> Narración: Para llevar al examen. Banda-base es alrededor de cero hertz; pasa-banda, alrededor de f c. La banda es f c más o menos B medios, y la banda angosta cumple B mucho menor que f c. x de t es la parte real de x b por e elevado a j dos pi f c t, con x b igual a I más j Q. Y la conversión ascendente se hace en el transmisor y la descendente en el receptor.

## 03 - Mapeo de bits a ondas y PAM
*Spec:* `specs/Sistemas Inalámbricos - 03 - Mapeo de bits a ondas y PAM.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Mapeo de bits a ondas y ==PAM==
*Símbolos · pulso conformador · ISI · constelaciones*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema tres: mapeo de bits a ondas y modulación por amplitud de pulso, P A M. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### De bits a ondas
1. **1. Bits** — Secuencia binaria de información
2. **2. Números reales (símbolos)** — Ejemplo: 0 → −A, 1 → +A
3. **3. Pulsos** — Cada símbolo multiplica un pulso g(t)
4. **4. Suma de pulsos desplazados** — Una cada T segundos: onda x(t)
> Narración: De bits a ondas. Uno: se parte de una secuencia binaria. Dos: los bits se mapean a números reales, los símbolos; por ejemplo, cero a menos A y uno a más A. Tres: cada símbolo multiplica un pulso g de t. Y cuatro: se suman los pulsos desplazados, uno cada T segundos, y se obtiene la onda x de t.

### Modulación por amplitud de pulso (PAM)
- Señal PAM: `x(t) = Σ an · g(t − nT)` — an = símbolos · g(t) = pulso conformador · T = periodo de símbolo
- Velocidad de símbolos: `Rs = 1 / T baudios`
- M-PAM: `M niveles → log2(M) bits por símbolo` — Ej.: 4-PAM con niveles −3A, −A, +A, +3A → 2 bits
> Narración: La señal P A M es x de t igual a la suma de a n por g de t menos n T, donde a n son los símbolos, g de t es el pulso conformador y T es el periodo de símbolo. La velocidad de símbolos es Rs igual a uno entre T, en baudios. Con M niveles se transmiten log en base dos de M bits por símbolo; por ejemplo, cuatro P A M, con niveles menos tres A, menos A, más A y más tres A, transmite dos bits.

### Pulso conformador e ISI
**Interferencia entre símbolos (ISI)**
- Los pulsos de **símbolos vecinos se solapan**
- En el instante de muestreo hay **contribución de otros símbolos**
- Causa **errores de decisión**
**Criterio de Nyquist**
- Un pulso **sin ISI** vale **0 en los instantes nT** de los demás símbolos
- Ejemplo: **coseno alzado** con factor de caída **α**
- Ancho de banda de banda-base: **(1 + α) / (2T)**
> Narración: La interferencia entre símbolos, I S I, ocurre cuando los pulsos de símbolos vecinos se solapan: en el instante de muestreo hay contribución de otros símbolos y se producen errores de decisión. El criterio de Nyquist pide un pulso sin I S I, que valga cero en los instantes n T de los demás símbolos. Un ejemplo es el coseno alzado, con factor de caída alfa, y ancho de banda de banda-base uno más alfa entre dos T.

### Constelación y energía
- Constelación: `puntos que representan los símbolos en el plano` — PAM: puntos sobre una recta (eje real)
- Energía por símbolo: `Es = promedio de |an|² · Eg` — Eg = energía del pulso
- Energía por bit: `Eb = Es / log2(M)` — Binario ±A: Es = Eb = A²  ·  4-PAM (±A, ±3A): Es = 5A², Eb = 2,5A²
> Narración: La constelación son los puntos que representan los símbolos en el plano; en P A M están sobre una recta, el eje real. La energía por símbolo es el promedio de a n al cuadrado, por la energía del pulso. Y la energía por bit es Es entre log en base dos de M. En binario, con más menos A, Es y Eb valen A cuadrada. En cuatro P A M, con niveles más menos A y más menos tres A, Es es cinco A cuadrada y Eb, dos coma cinco A cuadrada.

### Quiz: En x(t) = Σ an·g(t − nT), g(t) es:
- a) El ruido del canal
- b) La portadora
- c) El pulso conformador
- d) La frecuencia de muestreo
**Correcta: c** — g(t) es el pulso que forma la onda de cada símbolo.

### Quiz: Con 8-PAM, ¿cuántos bits transporta cada símbolo?
- a) 2
- b) 3
- c) 4
- d) 8
**Correcta: b** — log2(8) = 3 bits por símbolo.

### Quiz: La interferencia entre símbolos (ISI) se produce cuando:
- a) Los pulsos de símbolos vecinos se solapan
- b) La portadora es muy grande
- c) No hay ruido
- d) M = 2
**Correcta: a** — El solapamiento de pulsos contamina el instante de muestreo.

### Caso práctico
**Enunciado:** Un sistema 4-PAM con niveles ±A y ±3A transmite Rs = 1 Mbaud con coseno alzado α = 0,25. (1) ¿Cuántos bits por símbolo y cuál es Rb? (2) ¿Es Es = 5A²? Calcule Eb. (3) ¿Ancho de banda de banda-base? (4) ¿Qué evita el coseno alzado? ==Resuelva.==
**Solución:**
- (1) **log2(4) = 2 bits** por símbolo → **Rb = 2 Mbps**
- (2) **Es = (A² + 9A² + A² + 9A²)/4 = 5A²**; **Eb = 5A²/2 = 2,5A²**
- (3) **B = (1 + 0,25) / (2T) = 1,25 × 1 M / 2 = 0,625 MHz**
- (4) La **ISI** (interferencia entre símbolos)

### Resumen para el examen
- **Bits → símbolos reales → pulsos → x(t)**
- **PAM: x(t) = Σ an·g(t − nT)**; **Rs = 1/T**; **log2(M)** bits por símbolo
- **ISI** por solapamiento; **Nyquist / coseno alzado** la evita; **B = (1+α)/(2T)**
- **Es** y **Eb = Es / log2(M)**; constelación en el plano
> Narración: Para llevar al examen. Los bits se mapean a símbolos reales, luego a pulsos, y se forma x de t. P A M es x de t igual a la suma de a n por g de t menos n T; Rs es uno entre T y hay log en base dos de M bits por símbolo. La I S I viene del solapamiento; el criterio de Nyquist y el coseno alzado la evitan, con ancho de banda uno más alfa entre dos T. Y Eb es Es entre log en base dos de M.

## 04 - Técnicas de modulación lineal
*Spec:* `specs/Sistemas Inalámbricos - 04 - Técnicas de modulación lineal.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Técnicas de ==modulación lineal==
*ASK · PSK · QAM · constelaciones · código Gray*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema cuatro: técnicas de modulación lineal. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Familias de modulación lineal
| Técnica | Qué varía | Ejemplos |
|---|---|---|
| **ASK** | La **amplitud** de la portadora | 2-ASK (OOK), 4-ASK |
| **PSK** | La **fase** de la portadora | **BPSK**, **QPSK**, 8-PSK |
| **QAM** | **Amplitud y fase** a la vez | **16-QAM**, **64-QAM**, 256-QAM |

*Nota:* Todas se pueden ver como un mapeo de bits a puntos (I, Q) de una constelación
> Narración: ASK varía la amplitud de la portadora; por ejemplo, dos A S K, o O O K, y cuatro A S K. PSK varía la fase: B P S K, Q P S K y ocho P S K. Y Q A M varía amplitud y fase a la vez: dieciséis Q A M, sesenta y cuatro Q A M y doscientos cincuenta y seis Q A M. Todas se ven como un mapeo de bits a puntos I, Q de una constelación.

### Bits por símbolo
| Modulación | M (símbolos) | Bits por símbolo = log2(M) |
|---|---|---|
| **BPSK** | 2 | **1** |
| **QPSK** | 4 | **2** |
| **8-PSK** | 8 | **3** |
| **16-QAM** | 16 | **4** |
| **64-QAM** | 64 | **6** |
| **256-QAM** | 256 | **8** |

*Nota:* Rb = Rs · log2(M): a igual Rs, más bits por símbolo = más velocidad
> Narración: Los bits por símbolo son log en base dos de M. B P S K, con dos símbolos, transmite un bit. Q P S K, cuatro símbolos, dos bits. Ocho P S K, tres bits. Dieciséis Q A M, cuatro bits. Sesenta y cuatro Q A M, seis bits. Y doscientos cincuenta y seis Q A M, ocho bits. Con el mismo Rs, más bits por símbolo significa más velocidad.

### Ejemplo QPSK con código Gray
1. **Pares de bits** — 00, 01, 11, 10
2. **Fases asignadas** — 45°, 135°, 225°, 315°
3. **Código Gray** — Símbolos vecinos difieren en un solo bit
4. **Ventaja** — Un error a un símbolo vecino produce solo 1 bit erróneo
> Narración: Ejemplo de Q P S K con código Gray. Los pares de bits son cero cero, cero uno, uno uno y uno cero. Se asignan a las fases de cuarenta y cinco, ciento treinta y cinco, doscientos veinticinco y trescientos quince grados. Con código Gray, los símbolos vecinos difieren en un solo bit. La ventaja: un error hacia un símbolo vecino produce solo un bit erróneo.

### Constelación, distancia mínima y compromiso
**Distancia mínima**
- Es la **separación más corta** entre dos puntos de la constelación
- **Mayor distancia** → más **robustez al ruido**
- Con más símbolos y **misma potencia**, los puntos quedan **más juntos**
**Eficiencia vs potencia**
- **M grande** (64-QAM): más **bits por símbolo** y mayor **eficiencia espectral**
- Pero exige **mayor SNR** y tiene **mayor BER**
- **M pequeño** (BPSK): robusto, pero **menos velocidad**
> Narración: La distancia mínima es la separación más corta entre dos puntos de la constelación. A mayor distancia, más robustez al ruido. Con más símbolos y la misma potencia, los puntos quedan más juntos. El compromiso: con M grande, como sesenta y cuatro Q A M, hay más bits por símbolo y mayor eficiencia espectral, pero se exige mayor S N R y hay mayor B E R. Con M pequeño, como B P S K, es robusto, pero con menos velocidad.

### Quiz: ¿Cuántos bits por símbolo transmite 16-QAM?
- a) 2
- b) 3
- c) 4
- d) 8
**Correcta: c** — log2(16) = 4 bits por símbolo.

### Quiz: ¿Qué modulación varía amplitud y fase a la vez?
- a) ASK
- b) QAM
- c) BPSK
- d) FSK
**Correcta: b** — QAM combina amplitud y fase.

### Quiz: La ventaja del código Gray es que:
- a) Aumenta la velocidad al doble
- b) Elimina el ruido
- c) Símbolos vecinos difieren en un solo bit
- d) Reduce el ancho de banda a la mitad
**Correcta: c** — Un error a un vecino causa solo 1 bit erróneo.

### Caso práctico
**Enunciado:** Un enlace usa Rs = 5 Mbaud. (1) Rb con QPSK. (2) Rb con 16-QAM. (3) Rb con 64-QAM. (4) Si la SNR del canal baja mucho, ¿qué modulación conviene y por qué? ==Resuelva.==
**Solución:**
- (1) **5 × 2 = 10 Mbps**
- (2) **5 × 4 = 20 Mbps**
- (3) **5 × 6 = 30 Mbps**
- (4) Una de **orden bajo** (**BPSK/QPSK**): mayor **distancia mínima**, más robusta al ruido, aunque **menos velocidad**

### Resumen para el examen
- **ASK** (amplitud) · **PSK** (fase) · **QAM** (amplitud y fase)
- **Bits por símbolo = log2(M)**; **Rb = Rs·log2(M)**
- **Distancia mínima** grande = más robusta al ruido
- **M grande:** más velocidad, más SNR y BER · **Gray:** vecinos difieren en 1 bit
> Narración: Para llevar al examen. A S K varía la amplitud, P S K la fase y Q A M ambas. Los bits por símbolo son log en base dos de M, y Rb es Rs por log en base dos de M. Una distancia mínima grande da más robustez al ruido. Con M grande hay más velocidad, pero se exige más S N R y hay más B E R. Y en código Gray los vecinos difieren en un bit.

## 05 - Detección en ruido gaussiano
*Spec:* `specs/Sistemas Inalámbricos - 05 - Detección en ruido gaussiano.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### ==Detección== en ruido gaussiano
*AWGN · MAP y ML · filtro adaptado · probabilidad de error*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema cinco: detección en ruido gaussiano. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Canal AWGN
- **AWGN:** ruido **blanco, gaussiano y aditivo**
- Modelo: **Y = X + N**, con **N** gaussiano de media cero
- **Densidad espectral de potencia: N0/2** (bilateral)
- Blanco = **todas las frecuencias** con la misma potencia de ruido
> Narración: El canal A W G N tiene ruido blanco, gaussiano y aditivo. El modelo es Y igual a X más N, con N gaussiano de media cero. Su densidad espectral de potencia es N cero entre dos, bilateral. Y blanco significa que todas las frecuencias tienen la misma potencia de ruido.

### Regla de decisión óptima
**MAP (máxima a posteriori)**
- Elige el **símbolo más probable dado lo recibido**
- Usa las **probabilidades a priori** de los símbolos
- Es la regla que **minimiza la probabilidad de error**
**ML (máxima verosimilitud)**
- Igual que MAP cuando los símbolos son **equiprobables**
- En ruido gaussiano equivale a **distancia mínima**
- Se decide por el **punto de la constelación más cercano**
> Narración: La regla M A P, máxima a posteriori, elige el símbolo más probable dado lo recibido. Usa las probabilidades a priori y minimiza la probabilidad de error. La regla M L, máxima verosimilitud, coincide con M A P cuando los símbolos son equiprobables. En ruido gaussiano equivale a distancia mínima: se decide por el punto de la constelación más cercano.

### Detección de BPSK (±A) con decisión por umbral
1. **1. Se transmite +A o −A** — Con igual probabilidad
2. **2. El canal suma ruido N** — Y = ±A + N
3. **3. Umbral de decisión en 0** — Punto medio entre los símbolos
4. **4. Si Y > 0 decide +A; si Y < 0 decide −A** — Hay error si el ruido cruza el umbral
> Narración: Detección de B P S K con más menos A. Uno: se transmite más A o menos A con igual probabilidad. Dos: el canal suma ruido, Y igual a más menos A más N. Tres: el umbral de decisión está en cero, punto medio entre los símbolos. Y cuatro: si Y es mayor que cero se decide más A; si es menor, menos A. Hay error si el ruido cruza el umbral.

### Filtro adaptado (matched filter)
- También llamado **filtro de interfaz** del receptor
- Su respuesta al impulso es el **pulso invertido en el tiempo: h(t) = g(T − t)**
- **Maximiza la SNR** en el **instante de muestreo**
- SNR máxima a la salida: **2E / N0** (E = energía del pulso)
> Narración: El filtro adaptado, también llamado filtro de interfaz, tiene como respuesta al impulso el pulso invertido en el tiempo: h de t igual a g de T menos t. Maximiza la S N R en el instante de muestreo. Y la S N R máxima a la salida es dos E entre N cero, donde E es la energía del pulso.

### Probabilidad de error
- Función Q: `Q(x) = P(N(0,1) > x)` — Q(1) ≈ 0,159 · Q(2) ≈ 0,0228 · Q(3) ≈ 0,00135
- BPSK / PAM binaria: `Pb = Q( √(2 Eb / N0) )` — Eb = energía por bit · N0/2 = densidad de ruido
- Idea clave: `más Eb/N0 → menos errores` — La detección pasa-banda coherente da el mismo resultado
> Narración: La función Q es la probabilidad de que una gaussiana estándar supere x: Q de uno, cerca de cero coma ciento cincuenta y nueve; Q de dos, cero coma cero doscientos veintiocho; Q de tres, cero coma cero cero ciento treinta y cinco. Para B P S K, Pb es Q de raíz de dos Eb entre N cero. La idea clave: más Eb entre N cero, menos errores. La detección pasa-banda coherente da el mismo resultado.

### Quiz: Con símbolos equiprobables en ruido gaussiano, la regla ML equivale a:
- a) Elegir el símbolo más lejano
- b) Decidir al azar
- c) Decidir por distancia mínima
- d) Ignorar el umbral
**Correcta: c** — Se elige el punto de la constelación más cercano.

### Quiz: El filtro adaptado (matched filter) maximiza:
- a) La SNR en el instante de muestreo
- b) El ancho de banda
- c) La potencia de ruido
- d) El número de símbolos
**Correcta: a** — Maximiza la SNR al muestrear la salida del filtro.

### Quiz: La probabilidad de error de BPSK en AWGN es:
- a) Q(√(Eb/N0))
- b) Q(2Eb/N0)
- c) Q(√(2Eb/N0))
- d) 1 − Q(Eb/N0)
**Correcta: c** — Pb = Q(√(2Eb/N0)).

### Caso práctico
**Enunciado:** Un enlace BPSK en canal AWGN tiene Eb/N0 = 2 (≈ 3 dB). (1) Calcule el argumento de Q. (2) Pb aproximada. (3) Si Eb/N0 sube a 4,5, ¿cuál es el nuevo Pb? (4) ¿Qué umbral usa el detector con ±A equiprobables? ==Resuelva.==
**Solución:**
- (1) **√(2 × 2) = √4 = 2**
- (2) **Pb = Q(2) ≈ 0,0228** (≈ 2,3 %)
- (3) **√(2 × 4,5) = √9 = 3** → **Pb = Q(3) ≈ 0,00135**
- (4) **Umbral en 0** (punto medio entre −A y +A)

### Resumen para el examen
- **AWGN:** Y = X + N; densidad **N0/2**
- **MAP** (mínimo error) = **ML** si equiprobables = **distancia mínima**
- **Filtro adaptado:** h(t) = g(T − t); SNR máx = **2E/N0**
- **BPSK:** Pb = Q(√(2Eb/N0)); más Eb/N0, menos errores
> Narración: Para llevar al examen. En A W G N, Y es X más N, con densidad N cero entre dos. M A P minimiza el error, y es igual a M L si los símbolos son equiprobables, que equivale a distancia mínima. El filtro adaptado es g de T menos t, con S N R máxima dos E entre N cero. Y en B P S K, Pb es Q de raíz de dos Eb entre N cero: a más Eb entre N cero, menos errores.

## 06 - Propagación guiada: reflexión y transmisión en interfaces
*Spec:* `specs/Sistemas Inalámbricos - 06 - Propagación guiada: reflexión y transmisión en interfaces.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Propagación ==guiada==: reflexión y transmisión
*Conductor perfecto · dieléctricos · Snell · reflexión interna total*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema seis: propagación guiada, reflexión y transmisión en interfaces. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Incidencia normal en un conductor perfecto
- La onda **no penetra** en el conductor perfecto
- **Reflexión total:** coeficiente de reflexión **Γ = −1**
- **Transmisión nula:** τ = 0
- Onda incidente + reflejada forman una **onda estacionaria** (nodos de campo eléctrico en la superficie)
> Narración: En un conductor perfecto, la onda no penetra. Hay reflexión total: el coeficiente de reflexión es menos uno. La transmisión es nula. Y la onda incidente más la reflejada forman una onda estacionaria, con nodos de campo eléctrico en la superficie.

### Incidencia normal en un dieléctrico sin pérdidas
- Impedancia intrínseca: `η = √(μ / ε)` — En el aire: η0 ≈ 377 Ω · en un dieléctrico: η = η0 / √εr
- Coeficiente de reflexión: `Γ = (η2 − η1) / (η2 + η1)`
- Coeficiente de transmisión: `τ = 1 + Γ = 2η2 / (η2 + η1)` — Potencia reflejada = |Γ|²
> Narración: La impedancia intrínseca es eta igual a raíz de mu entre épsilon. En el aire vale unos trescientos setenta y siete ohmios; en un dieléctrico, eta cero entre raíz de épsilon r. El coeficiente de reflexión es gamma igual a eta dos menos eta uno, entre eta dos más eta uno. El de transmisión es tau igual a uno más gamma, o dos eta dos entre eta dos más eta uno. Y la potencia reflejada es gamma al cuadrado.

### Casos particulares de Γ
| Situación | Γ | Significado |
|---|---|---|
| **η2 = η1** (mismo medio) | **0** | Sin reflexión: **adaptación** |
| **η2 → 0** (conductor perfecto) | **−1** | **Reflexión total**, con inversión de fase |
| **η2 > η1** | **positivo** | Reflexión **sin** inversión de fase |
| **η2 < η1** (p. ej. aire → vidrio) | **negativo** | Reflexión **con** inversión de fase |

*Nota:* Siempre se cumple τ = 1 + Γ para el campo eléctrico
> Narración: Si eta dos es igual a eta uno, es el mismo medio: gamma es cero, no hay reflexión, hay adaptación. Si eta dos tiende a cero, es un conductor perfecto: gamma es menos uno, reflexión total con inversión de fase. Si eta dos es mayor que eta uno, gamma es positivo y no hay inversión de fase. Y si eta dos es menor que eta uno, por ejemplo de aire a vidrio, gamma es negativo, con inversión de fase. Siempre se cumple tau igual a uno más gamma.

### Ley de Snell y reflexión interna total
- Ley de Snell: `n1 · sen θ1 = n2 · sen θ2` — n = √εr = índice de refracción · ángulos medidos respecto a la normal
- Ángulo crítico (solo si n1 > n2): `θc = arcsen( n2 / n1 )`
- Reflexión interna total: `θ1 > θc → toda la energía se refleja` — Principio de la fibra óptica (núcleo n1 > envoltura n2)
> Narración: La ley de Snell dice n uno por seno de theta uno es igual a n dos por seno de theta dos, con n igual a raíz de épsilon r, y los ángulos medidos respecto a la normal. El ángulo crítico, solo si n uno es mayor que n dos, es theta c igual a arcoseno de n dos entre n uno. Y si theta uno supera theta c hay reflexión interna total: toda la energía se refleja. Es el principio de la fibra óptica, con núcleo de índice n uno mayor que la envoltura n dos.

### Múltiples interfaces dieléctricas
**Medio 1 → Interfaz 1–2 → Medio 2 → Interfaz 2–3 → Medio 3**
- **Medio 1**: Onda incidente
- **Interfaz 1–2**: Parte se refleja, parte se transmite
- **Medio 2**: Capa intermedia
- **Interfaz 2–3**: Nueva reflexión y transmisión
- **Medio 3**: Onda transmitida
*Las reflexiones múltiples se combinan; con capas de λ/4 se puede lograr adaptación*
> Narración: Con múltiples interfaces dieléctricas, la onda incidente en el medio uno llega a la primera interfaz: parte se refleja y parte se transmite. En la capa intermedia, la onda llega a la segunda interfaz, con nueva reflexión y transmisión, y llega al medio tres. Las reflexiones múltiples se combinan; con capas de un cuarto de longitud de onda se puede lograr adaptación.

### Quiz: En incidencia normal sobre un conductor perfecto, el coeficiente de reflexión es:
- a) 0
- b) +1
- c) −1
- d) 0,5
**Correcta: c** — Reflexión total con inversión de fase: Γ = −1.

### Quiz: La reflexión interna total ocurre cuando:
- a) n1 < n2 y cualquier ángulo
- b) n1 > n2 y θ1 > θc
- c) n1 = n2
- d) θ1 = 0°
**Correcta: b** — Se requiere pasar de un medio más denso a uno menos denso y superar el ángulo crítico.

### Quiz: Si η1 = η2, el coeficiente de reflexión Γ vale:
- a) 0
- b) −1
- c) 1
- d) 2
**Correcta: a** — Mismo medio o impedancias iguales: no hay reflexión.

### Caso práctico
**Enunciado:** Una onda incide normalmente desde el aire (η1 = 377 Ω) sobre un dieléctrico con εr = 4. (1) ¿Cuánto vale η2? (2) Calcule Γ y τ. (3) ¿Qué porcentaje de la potencia se refleja? (4) Si la luz pasa de n1 = 1,48 (núcleo) a n2 = 1,46 (envoltura), ¿cuál es θc? ==Resuelva.==
**Solución:**
- (1) **η2 = 377 / √4 = 188,5 Ω**
- (2) **Γ = (188,5 − 377)/(188,5 + 377) = −0,333**; **τ = 1 + Γ = 0,667**
- (3) **|Γ|² = 0,111 → 11,1 %** de la potencia
- (4) **θc = arcsen(1,46/1,48) = arcsen(0,9865) ≈ 80,6°**

### Resumen para el examen
- **Conductor perfecto:** **Γ = −1**, τ = 0, onda estacionaria
- **Dieléctrico:** **Γ = (η2 − η1)/(η2 + η1)**, **τ = 1 + Γ**, **η = √(μ/ε)**
- **Snell:** n1·sen θ1 = n2·sen θ2
- **Reflexión interna total:** **θc = arcsen(n2/n1)** con n1 > n2 → fibra óptica
> Narración: Para llevar al examen. En el conductor perfecto, gamma es menos uno, tau es cero y hay onda estacionaria. En un dieléctrico, gamma es eta dos menos eta uno entre eta dos más eta uno, tau es uno más gamma, y eta es raíz de mu entre épsilon. Snell: n uno seno theta uno igual a n dos seno theta dos. Y la reflexión interna total ocurre con theta c igual a arcoseno de n dos entre n uno, con n uno mayor que n dos: es el principio de la fibra óptica.

## 07 - Propagación libre y pérdida en el espacio libre
*Spec:* `specs/Sistemas Inalámbricos - 07 - Propagación libre y pérdida en el espacio libre.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Propagación ==libre== y pérdida en el espacio libre
*Densidad de potencia · Friis · FSPL · presupuesto de enlace*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema siete: propagación libre y pérdida en el espacio libre. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### Propagación de ondas en el espacio libre
- Una **antena isotrópica** irradia **igual en todas direcciones**: frente de onda **esférico**
- La potencia se reparte sobre una **esfera de área 4πd²**
- **Densidad de potencia: S = Pt·Gt / (4π d²)**
- Al **duplicar la distancia**, la densidad baja **4 veces (−6 dB)**
> Narración: Una antena isotrópica irradia igual en todas direcciones: el frente de onda es esférico. La potencia se reparte sobre una esfera de área cuatro pi d cuadrada. La densidad de potencia es S igual a Pt por Gt entre cuatro pi d cuadrada. Y al duplicar la distancia, la densidad baja cuatro veces, es decir, seis decibelios.

### Ecuación de Friis
- Potencia recibida: `Pr = Pt · Gt · Gr · ( λ / 4πd )²` — Pt = potencia transmitida · Gt, Gr = ganancias de antena (lineales) · λ = c/f
- Pérdida en espacio libre (lineal): `Lfs = ( 4πd / λ )²` — Pr = Pt·Gt·Gr / Lfs
- Dependencia: `Pr ∝ 1/d² y Pr ∝ 1/f²` — A mayor frecuencia, mayor pérdida (a igual ganancia de antena)
> Narración: La ecuación de Friis: Pr igual a Pt por Gt por Gr por lambda entre cuatro pi d, al cuadrado. Pt es la potencia transmitida, Gt y Gr las ganancias de antena en lineal, y lambda es c entre f. La pérdida en espacio libre, en lineal, es cuatro pi d entre lambda, al cuadrado, y Pr es Pt Gt Gr entre esa pérdida. Pr es proporcional a uno entre d cuadrada y a uno entre f cuadrada: a mayor frecuencia, mayor pérdida.

### FSPL en decibelios
- Fórmula práctica: `FSPL(dB) = 20·log10(d km) + 20·log10(f MHz) + 32,44` — d en kilómetros · f en megahertz
- Regla de los 6 dB: `duplicar d (o f) → +6 dB de pérdida` — Multiplicar por 10 → +20 dB
- Ejemplo: `f = 2 400 MHz, d = 1 km → 0 + 67,6 + 32,44 ≈ 100 dB`
> Narración: La pérdida en espacio libre en decibelios es veinte log diez de d en kilómetros, más veinte log diez de f en megahertz, más treinta y dos coma cuarenta y cuatro. Regla de los seis decibelios: duplicar la distancia o la frecuencia suma seis decibelios de pérdida; multiplicar por diez suma veinte. Ejemplo: dos mil cuatrocientos megahertz a un kilómetro dan cero, más sesenta y siete coma seis, más treinta y dos coma cuarenta y cuatro: unos cien decibelios.

### Ejemplo: FSPL a 2,4 GHz según la distancia
| Distancia | 20·log10(d km) | FSPL total |
|---|---|---|
| **0,1 km** | −20 dB | **80 dB** |
| **1 km** | 0 dB | **100 dB** |
| **2 km** | +6 dB | **106 dB** |
| **10 km** | +20 dB | **120 dB** |

*Nota:* Cada vez que se duplica la distancia, se suman 6 dB
> Narración: Ejemplo a dos coma cuatro gigahertz. A cero coma uno kilómetros, la pérdida es de ochenta decibelios. A un kilómetro, cien. A dos kilómetros, ciento seis. Y a diez kilómetros, ciento veinte. Cada vez que se duplica la distancia, se suman seis decibelios.

### Presupuesto de enlace
- Potencia recibida: `Pr(dBm) = Pt + Gt + Gr − Lfs − otras pérdidas` — Pt en dBm; ganancias en dBi; pérdidas en dB
- Margen del enlace: `Margen = Pr − sensibilidad del receptor` — Debe ser positivo; se añade margen para desvanecimientos
- Conversión: `P(dBm) = 10·log10( P en mW )` — 1 mW = 0 dBm · 100 mW = 20 dBm · 1 W = 30 dBm
> Narración: El presupuesto de enlace: Pr en dBm es Pt, más Gt, más Gr, menos la pérdida en espacio libre, menos otras pérdidas. El margen del enlace es Pr menos la sensibilidad del receptor; debe ser positivo, y se añade margen para desvanecimientos. Y la conversión es P en dBm igual a diez log diez de la potencia en milivatios: un milivatio son cero dBm, cien milivatios son veinte y un vatio son treinta.

### Quiz: Si se duplica la distancia en espacio libre, la pérdida (FSPL):
- a) Aumenta 3 dB
- b) Aumenta 6 dB
- c) Aumenta 12 dB
- d) No cambia
**Correcta: b** — FSPL ∝ 20·log10(d): duplicar d suma 6 dB.

### Quiz: La ecuación de Friis relaciona Pr con:
- a) Solo la distancia
- b) Pt, ganancias de antena, λ y d
- c) Solo la frecuencia
- d) La modulación
**Correcta: b** — Pr = Pt·Gt·Gr·(λ/4πd)².

### Quiz: Una potencia de 1 W equivale a:
- a) 0 dBm
- b) 10 dBm
- c) 20 dBm
- d) 30 dBm
**Correcta: d** — 1 W = 1 000 mW → 10·log10(1000) = 30 dBm.

### Caso práctico
**Enunciado:** Un radioenlace a 900 MHz y 10 km usa Pt = 30 dBm, Gt = 12 dBi, Gr = 3 dBi y sensibilidad de −90 dBm. (1) Calcule FSPL. (2) Pr. (3) Margen del enlace. (4) ¿Cuánto cambia la FSPL si la distancia sube a 20 km? ==Resuelva.==
**Solución:**
- (1) **FSPL = 20·log10(10) + 20·log10(900) + 32,44 = 20 + 59,08 + 32,44 ≈ 111,5 dB**
- (2) **Pr = 30 + 12 + 3 − 111,5 = −66,5 dBm**
- (3) **Margen = −66,5 − (−90) = 23,5 dB** (positivo: el enlace cierra)
- (4) **+6 dB** → FSPL ≈ **117,5 dB** (el margen baja a 17,5 dB)

### Resumen para el examen
- **Friis:** Pr = Pt·Gt·Gr·(λ/4πd)²
- **FSPL(dB) = 20log10(d km) + 20log10(f MHz) + 32,44**
- **Duplicar d o f → +6 dB**; ×10 → +20 dB
- **Pr(dBm) = Pt + Gt + Gr − pérdidas**; margen = Pr − sensibilidad
> Narración: Para llevar al examen. Friis: Pr es Pt Gt Gr por lambda entre cuatro pi d al cuadrado. La F S P L es veinte log diez de d en kilómetros más veinte log diez de f en megahertz más treinta y dos coma cuarenta y cuatro. Duplicar la distancia o la frecuencia suma seis decibelios. Y en el presupuesto de enlace, Pr es Pt más Gt más Gr menos pérdidas, con margen igual a Pr menos la sensibilidad.

## 08 - Modelos empíricos y simplificados de propagación
*Spec:* `specs/Sistemas Inalámbricos - 08 - Modelos empíricos y simplificados de propagación.json` · **Aviso:** Basado en el programa del curso y en conocimiento general (sin diapositivas de clase)

### Modelos ==empíricos== y simplificados de propagación
*Log-distancia · sombreado · Okumura–Hata · COST-231 · fading*
<sub>Repaso privados · Sistemas Inalámbricos</sub>
> Narración: Repaso de sistemas inalámbricos. Tema ocho, el último: modelos empíricos y simplificados de propagación. Este video se basa en el programa del curso, sin diapositivas de clase. Después, tres preguntas tipo examen y un caso aplicado.

### ¿Por qué modelos empíricos?
- El **espacio libre** no describe bien un entorno real con **edificios, árboles y paredes**
- Los modelos **empíricos** se ajustan con **mediciones** de campo
- Los **simplificados** capturan lo esencial con pocos parámetros
- Sirven para **planificar cobertura** y calcular el **presupuesto de enlace**
> Narración: El espacio libre no describe bien un entorno real, con edificios, árboles y paredes. Los modelos empíricos se ajustan con mediciones de campo. Los simplificados capturan lo esencial con pocos parámetros. Y sirven para planificar la cobertura y calcular el presupuesto de enlace.

### Modelo simplificado de log-distancia
- Pérdida de trayecto: `PL(d) = PL(d0) + 10 · n · log10( d / d0 )` — d0 = distancia de referencia (p. ej. 1 m o 100 m) · n = exponente de pérdida
- Referencia: `PL(d0) = FSPL a la distancia d0` — Se calcula con Friis o se mide
- Con sombreado: `PL(d) = PL(d0) + 10·n·log10(d/d0) + Xσ` — Xσ gaussiana en dB, media 0, desviación σ: sombreado log-normal
> Narración: El modelo simplificado de log distancia: PL de d es PL de d cero, más diez por n por log diez de d entre d cero, donde d cero es la distancia de referencia y n el exponente de pérdida. La referencia es la pérdida en espacio libre a d cero. Y con sombreado se suma X sigma, una gaussiana en decibelios, de media cero y desviación sigma: es el sombreado log normal.

### Exponente de pérdida n según el ambiente
| Ambiente | n típico |
|---|---|
| **Espacio libre** | **2** |
| **Urbano (macroceldas)** | **2,7 – 3,5** |
| **Urbano con sombreado** | **3 – 5** |
| **Interior con visión directa** | **1,6 – 1,8** |
| **Interior con obstrucciones** | **4 – 6** |

*Nota:* A mayor n, la señal cae más rápido con la distancia: cada década cuesta 10·n dB
> Narración: El exponente n depende del ambiente. En espacio libre vale dos. En urbano con macroceldas, de dos coma siete a tres coma cinco. En urbano con sombreado, de tres a cinco. En interior con visión directa, de uno coma seis a uno coma ocho. Y en interior con obstrucciones, de cuatro a seis. A mayor n, la señal cae más rápido: cada década de distancia cuesta diez por n decibelios.

### Modelos empíricos clásicos
| Modelo | Rango de frecuencia | Característica |
|---|---|---|
| **Okumura** | **150 – 1920 MHz** | Basado en **mediciones en Tokio**; curvas y factores de corrección |
| **Hata** | **150 – 1500 MHz** | **Fórmulas** derivadas de Okumura; **urbano, suburbano y rural** |
| **COST-231 (Hata extendido)** | **1500 – 2000 MHz** | Extiende Hata a **bandas más altas** (p. ej. 1800 MHz) |

*Nota:* Dependen de f, d, altura de la antena base y de la móvil, y del tipo de entorno
> Narración: El modelo Okumura, de ciento cincuenta a mil novecientos veinte megahertz, se basa en mediciones en Tokio, con curvas y factores de corrección. El modelo Hata, de ciento cincuenta a mil quinientos megahertz, son fórmulas derivadas de Okumura, para entornos urbano, suburbano y rural. Y COST dos treinta y uno, de mil quinientos a dos mil megahertz, extiende Hata a bandas más altas, como mil ochocientos megahertz. Dependen de la frecuencia, la distancia, las alturas de las antenas y el tipo de entorno.

### Multitrayecto y desvanecimiento (fading)
**Multitrayecto**
- La señal llega por **varios caminos** (reflexión, difracción, dispersión)
- Las réplicas se suman con **distintas fases y retardos**
- Puede producir **interferencia constructiva o destructiva**
- Origina **ISI** por la dispersión de retardos
**Desvanecimiento (fading)**
- **Fading rápido** (a pequeña escala): variaciones en distancias de **fracciones de λ** (**Rayleigh**, **Rice**)
- **Sombreado** (a gran escala): obstáculos grandes; **log-normal**
- **Pérdida de trayecto**: tendencia media con la distancia
> Narración: Multitrayecto: la señal llega por varios caminos, por reflexión, difracción y dispersión. Las réplicas se suman con distintas fases y retardos, y pueden producir interferencia constructiva o destructiva. Además, la dispersión de retardos origina I S I. Desvanecimiento: el fading rápido, a pequeña escala, varía en fracciones de la longitud de onda, con modelos Rayleigh y Rice. El sombreado, a gran escala, se debe a obstáculos grandes y es log normal. Y la pérdida de trayecto es la tendencia media con la distancia.

### Quiz: En el modelo log-distancia, el exponente de pérdida en espacio libre es:
- a) 1
- b) 2
- c) 3
- d) 4
**Correcta: b** — En espacio libre n = 2 (20·log10 d).

### Quiz: El sombreado (shadowing) se modela típicamente como:
- a) Una variable log-normal (gaussiana en dB)
- b) Una señal senoidal
- c) Un ruido impulsivo
- d) Una constante
**Correcta: a** — Xσ ~ N(0, σ²) en dB.

### Quiz: El modelo COST-231 es una extensión de:
- a) Friis
- b) Snell
- c) Hata
- d) Shannon
**Correcta: c** — COST-231 extiende Hata a 1500–2000 MHz.

### Caso práctico
**Enunciado:** Un enlace Wi-Fi a 2,4 GHz usa PL(d0 = 1 m) = 40 dB, n = 3 y σ = 8 dB. Pt = 20 dBm, antenas de 0 dBi. (1) PL a d = 100 m. (2) Pr mediana. (3) ¿Cuánto cambia PL si d pasa de 100 m a 1 000 m? (4) Con 90 % de confianza (1,28σ), ¿qué margen por sombreado se reserva? ==Resuelva.==
**Solución:**
- (1) **PL = 40 + 10·3·log10(100) = 40 + 60 = 100 dB**
- (2) **Pr = 20 + 0 + 0 − 100 = −80 dBm**
- (3) Una década más: **+10·n = +30 dB** → PL = **130 dB**
- (4) **1,28 × 8 ≈ 10 dB** de margen por sombreado

### Resumen para el examen
- **Log-distancia:** PL(d) = PL(d0) + 10·n·log10(d/d0) (+ Xσ)
- **n:** 2 en espacio libre; 3–5 en urbano; mayor con obstrucciones
- **Empíricos:** Okumura, Hata (urbano/suburbano/rural), COST-231
- **Multitrayecto, sombreado y fading** limitan el enlace inalámbrico
> Narración: Para llevar al examen. Log distancia: PL de d es PL de d cero más diez n log diez de d entre d cero, más X sigma si hay sombreado. n vale dos en espacio libre y de tres a cinco en urbano, y es mayor con obstrucciones. Los modelos empíricos son Okumura, Hata para urbano, suburbano y rural, y COST dos treinta y uno. Y el multitrayecto, el sombreado y el fading limitan el enlace inalámbrico.

