<!-- hash: e836ecb6c74c -->
# Sistemas Inalámbricos — resumen para MVP

## 01 - Introducción a las comunicaciones digitales
(fuente: conocimiento general)

**Conceptos clave**
- Cadena: fuente → codificador → modulador → canal (ruido y distorsión) → demodulador → decodificador.
- Capa física inalámbrica: modulación/demodulación, codificación para detectar y corregir errores, sincronización (portadora, símbolo, trama), detección en ruido, elección de banda y propagación.
- `b = log2(M)`; `Rb = Rs·log2(M)` (Rs en baudios); 1 Mbaud, M = 16 → 4 Mbps; 2 Mbaud, M = 8 → 6 Mbps.
- Shannon `C = B·log2(1 + SNR)` (SNR lineal); `SNR(dB) = 10·log10(S/N)`; 10/20/30 dB = 10/100/1 000 veces; 1 MHz, 30 dB → ≈ 10 Mbps; 2 MHz, 20 dB → ≈ 13,3 Mbps.
- Si Rb < C es posible transmitir sin errores.

**Reglas aplicables a un producto de software**
- Incluye codificación para detectar y corregir errores en los datos transmitidos por canales ruidosos.
- Convierte dB a escala lineal antes de usar fórmulas como Shannon (`10^(dB/10)`) y pruébalo con los casos 30 dB = 1 000.
- Verifica que la tasa solicitada no supere la capacidad del canal (`Rb < C`).

**Artefactos sugeridos**
- Diagrama de la cadena de comunicación; cálculo de Rb y C.

## 02 - Señales pasa-banda y banda-base
(fuente: conocimiento general)

**Conceptos clave**
- Banda-base: espectro en 0 Hz, señal de información, fácil de procesar digitalmente. Pasa-banda: alrededor de fc, modulada, banda de RF asignada, por antenas.
- Banda `fc ± B/2`; banda-base equivalente `−B/2 a +B/2`; banda angosta `B ≪ fc`.
- `x(t) = Re{xb(t)·e^(j2πfct)}`, `xb = I + jQ`; `x(t) = I·cos(2πfct) − Q·sen(2πfct)`.
- Up-conversion (TX) y down-conversion (RX). Ej. Wi-Fi 2,4 GHz, 20 MHz → 2,390–2,410 GHz.

**Reglas aplicables a un producto de software**
- Procesa las señales en banda-base (I/Q) en software y delega la conversión a RF al hardware.

**Artefactos sugeridos**
- Diagrama de conversión ascendente/descendente; cálculo de la banda ocupada.

## 03 - Mapeo de bits a ondas y PAM
(fuente: conocimiento general)

**Conceptos clave**
- Bits → símbolos reales (0 → −A, 1 → +A) → pulsos g(t) → suma desplazada cada T.
- PAM `x(t) = Σ an·g(t − nT)`; `Rs = 1/T`; M-PAM `log2(M)` bits (4-PAM: −3A, −A, +A, +3A → 2 bits).
- ISI por solapamiento de pulsos; Nyquist: pulso nulo en nT de los demás; coseno alzado `B = (1+α)/(2T)` (α = 0,25, 1 Mbaud → 0,625 MHz).
- `Es = promedio|an|²·Eg`; `Eb = Es/log2(M)`; binario Es = Eb = A²; 4-PAM Es = 5A², Eb = 2,5A².

**Reglas aplicables a un producto de software**
- Si el producto genera o procesa señales digitales, usa un pulso que cumpla el criterio de Nyquist (p. ej. coseno alzado) para evitar ISI.

**Artefactos sugeridos**
- Constelación PAM; cálculo de Es, Eb y ancho de banda.

## 04 - Técnicas de modulación lineal
(fuente: conocimiento general)

**Conceptos clave**
- ASK (amplitud: OOK, 4-ASK), PSK (fase: BPSK, QPSK, 8-PSK), QAM (amplitud y fase: 16/64/256-QAM).
- Bits por símbolo: BPSK 1, QPSK 2, 8-PSK 3, 16-QAM 4, 64-QAM 6, 256-QAM 8; 5 Mbaud → 10/20/30 Mbps (QPSK/16/64-QAM).
- Código Gray: QPSK 00, 01, 11, 10 a 45°, 135°, 225°, 315°; vecinos difieren en 1 bit.
- Distancia mínima mayor → más robustez; M grande → más eficiencia espectral, exige más SNR y tiene más BER; con SNR baja conviene BPSK/QPSK.

**Reglas aplicables a un producto de software**
- Adapta la tasa/calidad al estado del canal: con calidad baja, baja el orden (menos velocidad, más robustez).
- Codifica valores adyacentes con código Gray cuando un error de vecino deba afectar un solo bit.

**Artefactos sugeridos**
- Tabla de modulación vs bits por símbolo y Rb; constelación QPSK con Gray.

## 05 - Detección en ruido gaussiano
(fuente: conocimiento general)

**Conceptos clave**
- AWGN: `Y = X + N`, N gaussiano de media cero, densidad `N0/2`.
- MAP minimiza la probabilidad de error; ML = MAP si equiprobables; en gaussiano equivale a distancia mínima.
- BPSK ±A: umbral en 0; error si el ruido cruza el umbral.
- Filtro adaptado `h(t) = g(T − t)`; SNR máx `2E/N0`.
- `Pb = Q(√(2Eb/N0))`; Q(1) ≈ 0,159, Q(2) ≈ 0,0228, Q(3) ≈ 0,00135; Eb/N0 = 2 → 0,0228; 4,5 → 0,00135.

**Reglas aplicables a un producto de software**
- Implementa la decisión por distancia mínima (punto más cercano) cuando los símbolos sean equiprobables.
- Fija el umbral de decisión en el punto medio entre símbolos equiprobables.

**Artefactos sugeridos**
- Cálculo de Pb para varios Eb/N0; diagrama del detector por umbral.

## 06 - Propagación guiada: reflexión y transmisión en interfaces
(fuente: conocimiento general)

**Conceptos clave**
- Conductor perfecto: Γ = −1, τ = 0, onda estacionaria.
- `η = √(μ/ε)`; aire η0 ≈ 377 Ω; dieléctrico `η0/√εr`; `Γ = (η2−η1)/(η2+η1)`; `τ = 1 + Γ`; potencia reflejada `|Γ|²`.
- Γ = 0 si η1 = η2 (adaptación); Γ < 0 con inversión de fase.
- Snell `n1·senθ1 = n2·senθ2`, `n = √εr`; `θc = arcsen(n2/n1)` si n1 > n2; reflexión interna total → fibra óptica.
- Capas de λ/4 permiten adaptación. Ej. εr = 4 → η2 = 188,5 Ω, Γ = −0,333, τ = 0,667, 11,1 % reflejado; 1,48/1,46 → θc ≈ 80,6°.

**Reglas aplicables a un producto de software**
- No aplica directamente a software; si se implementa una calculadora, verifica `τ = 1 + Γ` y que θc solo se calcule con n1 > n2.

**Artefactos sugeridos**
- Tabla de casos de Γ; cálculo de Γ, τ, potencia reflejada y θc.

## 07 - Propagación libre y pérdida en el espacio libre
(fuente: conocimiento general)

**Conceptos clave**
- Isotrópica: `S = Pt·Gt/(4πd²)`; duplicar d → densidad /4 (−6 dB).
- Friis `Pr = Pt·Gt·Gr·(λ/4πd)²`; `Lfs = (4πd/λ)²`; Pr ∝ 1/d² y 1/f².
- `FSPL(dB) = 20log10(d km) + 20log10(f MHz) + 32,44`; duplicar d o f → +6 dB; ×10 → +20 dB; 2,4 GHz: 0,1/1/2/10 km → 80/100/106/120 dB.
- Presupuesto: `Pr(dBm) = Pt + Gt + Gr − Lfs − otras`; `Margen = Pr − sensibilidad` (positivo + margen de desvanecimiento).
- `P(dBm) = 10log10(P mW)`; 1 mW = 0 dBm, 100 mW = 20 dBm, 1 W = 30 dBm.
- Ej. 900 MHz, 10 km: FSPL ≈ 111,5 dB, Pr = −66,5 dBm, margen 23,5 dB; a 20 km +6 dB.

**Reglas aplicables a un producto de software**
- Si el producto depende de un enlace inalámbrico, calcula el presupuesto de enlace y exige margen positivo con reserva para desvanecimientos.
- Maneja potencias en dBm y pérdidas en dB con conversiones explícitas y probadas (1 W = 30 dBm).

**Artefactos sugeridos**
- Tabla FSPL vs distancia; cálculo de presupuesto y margen de enlace.

## 08 - Modelos empíricos y simplificados de propagación
(fuente: conocimiento general)

**Conceptos clave**
- El espacio libre no describe entornos reales; los modelos empíricos se ajustan con mediciones de campo; sirven para planificar cobertura y presupuesto.
- Log-distancia `PL(d) = PL(d0) + 10·n·log10(d/d0) + Xσ`; Xσ gaussiana en dB (sombreado log-normal).
- n: espacio libre 2; urbano 2,7–3,5; urbano con sombreado 3–5; interior LOS 1,6–1,8; interior obstruido 4–6; cada década cuesta 10·n dB.
- Okumura 150–1920 MHz (Tokio); Hata 150–1500 MHz (urbano, suburbano, rural); COST-231 1500–2000 MHz.
- Multitrayecto (fases y retardos, ISI); fading rápido (Rayleigh, Rice), sombreado (log-normal), pérdida de trayecto.
- Ej.: PL(1 m) = 40, n = 3 → 100 dB a 100 m; Pr = −80 dBm; +30 dB por década; margen 90 % = 1,28σ ≈ 10 dB.

**Reglas aplicables a un producto de software**
- Si el producto planifica cobertura, calibra el modelo con mediciones reales y elige n según el ambiente.
- Reserva un margen estadístico explícito para la variabilidad (p. ej. 1,28σ para 90 % de confianza).

**Artefactos sugeridos**
- Tabla de n por ambiente; cálculo de PL, Pr y margen por sombreado.

## Aplicación al MVP
El curso es de capa física y propagación de radio; aplica poco a un MVP de software típico, porque esas funciones las resuelven el hardware y los estándares (Wi-Fi, LTE). Solo es relevante si el producto planifica enlaces, procesa señales o depende de conectividad inalámbrica. Reglas transferibles:
1. Si el producto depende de un enlace inalámbrico, calcula el presupuesto de enlace y exige margen positivo con reserva para desvanecimiento (video 07).
2. Adapta la calidad/tasa al estado de la conexión: con señal baja, baja el orden y prioriza robustez (video 04).
3. Agrega detección y corrección de errores a los datos transmitidos por canales ruidosos (video 01).
4. Haz explícitas y prueba las conversiones dB ↔ lineal y dBm ↔ mW (videos 01, 07).
5. Verifica que la tasa requerida no supere la capacidad estimada del canal (Shannon, video 01).
6. Calibra con mediciones reales cualquier modelo de cobertura y reserva un margen estadístico (1,28σ para 90 %) (video 08).
