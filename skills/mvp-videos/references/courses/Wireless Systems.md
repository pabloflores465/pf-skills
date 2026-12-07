# Wireless Systems

Videos: 8. Name in the specs: Wireless Systems.

## 01 - Introduction to digital communications
*Spec:* `specs/Wireless Systems - 01 - Introduction to digital communications.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Introduction to ==digital communications==
*System model · baud · Shannon capacity*
<sub>Wireless Systems · Topic 1</sub>
> Narration: Review of wireless systems. Topic one: introduction to digital communications. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Model of a digital communication system
**Fountain → Encode → Modular → channel → Receiver**
- **Fountain**: Generate information
- **Encode**: Convert to bits
- **Modular**: Bits to waves
- **channel**: Medium with noise
- **Receiver**: Demodulate and decode
*Complete chain: source, encoder, modulator, channel, demodulator and decoder. Channel adds noise and distortion*
> Narration: The model of a digital communication system: the source generates the information; the encoder converts it into bits; the modulator converts the bits into waves; the channel is the middle, with noise; the demodulator converts the waves into symbols; and the decoder recovers the message. The channel adds noise and distortion, and the receiver must decide what was transmitted.

### Wireless Physical Layer Features
- **Modulation and demodulation** of the signal
- **Encoding** to detect and correct errors
- **Synchronization** of carrier, symbol and frame
- **Signal detection** in the presence of **noise**
- Choose **frequency band** and consider **propagation**
> Narration: The functions of the wireless physical layer are: modulation and demodulation; coding to detect and correct errors; carrier, symbol and frame synchronization; signal detection in the presence of noise; and choose the frequency band considering the propagation.

### Bit rate and symbol rate
- Bits per symbol: `b = log2(M)` — M = number of symbols in the constellation
- Bit rate: `Rb = Rs · log2(M)` — Rs = symbol rate in baud
- Example: `Rs = 1 Mbaud, M = 16 → Rb = 1 × 4 = 4 Mbps`
> Narration: The bits per symbol are log base two of M, where M is the number of symbols in the constellation. The bit rate is Rb equal to Rs per log base two of M, with Rs in baud. For example, one megabaud with M equal to sixteen gives Rb equal to one times four, four megabits per second.

### Shannon capacity
- Channel capacity: `C = B · log2(1 + SNR)` — B in Hz; SNR on linear scale; C to bps
- SNR in decibels: `SNR(dB) = 10 · log10(S / N)` — 30 dB = 1,000 times · 20 dB = 100 times · 10 dB = 10 times
- Example: `B = 1 MHz, SNR = 30 dB → C ≈ 1 M × log2(1001) ≈ 10 Mbps`
> Narration: The Shannon capacity is C equal to B times log base two of one plus S N R, with B in hertz, S N R in linear scale, and C in bits per second. The S N R in decibels is ten times log ten of S times N: thirty decibels are a thousand times, twenty are a hundred times, and ten are ten times. For example, with one megahertz and thirty decibels, the capacity is about ten megabits per second.

### Quiz: If Rs = 2 Mbaud and a constellation of M = 8 symbols is used, the bit rate is:
- a) 2Mbps
- b) 4Mbps
- c) 6Mbps
- d) 16Mbps
**Correct: c** — Rb = 2 × log2(8) = 2 × 3 = 6 Mbps.

### Quiz: An SNR of 30 dB is equivalent to a linear relationship of:
- a) 30
- b) 300
- c) 1 000
- d) 3 000
**Correct: c** — 30 dB = 10^(30/10) = 1 000.

### Quiz: Which system block converts bits into waves for the channel?
- a) Demodulator
- b) Source encoder
- c) Modulator
- d) Decoder
**Correct: c** — The modulator maps bits to waves.

### Case study
**Prompt:** A wireless link uses B = 2 MHz and SNR = 20 dB. (1) What linear SNR is it? (2) Approximate Shannon capacity. (3) How many bits per symbol with M = 16? (4) If Rs = 1 Mbaud with M = 16, what is Rb and how does it compare to C? ==Solve.==
**Solution:**
- (1) **10^(20/10) = 100**
- (2) **C = 2 M × log2(101) ≈ 2 M × 6.66 ≈ 13.3 Mbps**
- (3) **log2(16) = 4 bits** per symbol
- (4) **Rb = 1 × 4 = 4 Mbps**, less than **C ≈ 13.3 Mbps**: error-free transmission possible

### Exam summary
- **Chain:** source → encoder → modulator → channel → demodulator → decoder
- **Rb = Rs · log2(M)**; Rs in baud
- **Shannon:** C = B log2(1 + SNR)
- **SNR(dB) = 10·log10(S/N)**; 30 dB = 1,000
> Narration: To take the exam. The chain is source, encoder, modulator, channel, demodulator and decoder. Rb is Rs per log base two of M, with Rs in baud. Shannon: C equals B times log base two of one plus S N R. And the S N R in decibels is ten log ten of S over N; Thirty decibels are a thousand times.

## 02 - Bandpass and baseband signals
*Spec:* `specs/Wireless Systems - 02 - Bandpass and baseband signals.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Signals ==pass-band== and base-band
*Carrier bandwidth I/Q conversion*
<sub>Wireless Systems · Topic 2</sub>
> Narration: Review of wireless systems. Topic two: pass-band and baseband signals. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Baseband vs bandpass
**Baseband**
- Spectrum **around 0 Hz**
- It is the **information** signal, before modulating
- Easily processed **digitally**
- Does not **radiate** well through the air
**band pass**
- Spectrum **around the carrier fc**
- It is the **modulated** signal, ready for the channel
- Use an assigned **RF band**
- It is transmitted by **antennas**
> Narration: The baseband signal has its spectrum around zero hertz. It is the information signal, before modulation, it is easily digitally processed and does not radiate well through the air. The band-pass signal has its spectrum around the carrier f c. It is the modulated signal, ready for the channel, uses an assigned radio frequency band and is transmitted by antennas.

### Bandwidth
- Band-pass signal band: `de fc − B/2 a fc + B/2` — B = signal bandwidth around the carrier
- Equivalent baseband: `de −B/2 a +B/2` — The spectrum moves to zero hertz
- Rule of thumb: `B ≪ fc` — Narrow band: the width is much smaller than the carrier
> Narration: The band of a bandpass signal goes from f c minus B half to f c plus B half, where B is the bandwidth around the carrier. The equivalent baseband goes from minus half B to plus half B: the spectrum moves to zero hertz. And the rule of thumb is that B is much smaller than f c: narrow band.

### Baseband representation (I/Q)
- True bandpass signal: `x(t) = Re{ xb(t) · e^(j2π fc t) }` — xb(t) = complex envelope (base-band)
- Components: `xb(t) = I(t) + j·Q(t)` — I = in phase · Q = in quadrature
- Form in cosines: `x(t) = I(t)·cos(2π fc t) − Q(t)·sin(2π fc t)`
> Narration: The real bandpass signal is x of t equal to the real part of x b of t times e to the power of j two pi f c t, where x b is the baseband complex envelope. This envelope is decomposed into I of t plus j Q of t: I is the in-phase component and Q the quadrature component. In cosine form, x of t is I times the cos of two pi f c t, minus Q times the sin of two pi f c t.

### Up and down conversion
**Baseband → Up-conversion → RF Channel → Down-conversion → Baseband**
- **Baseband**: Digital I(t) and Q(t)
- **Up-conversion**: Mixture with the fc carrier
- **RF Channel**: Antenna and propagation
- **Down-conversion**: Transfer fc to 0 Hz
- **Baseband**: I and Q are recovered
*Transmitter: baseband → bandpass · Receiver: bandpass → baseband*
> Narration: The upward conversion, or up conversion, mixes the baseband, with I and Q, with the carrier f c to take it to radio frequency. It then travels down the canal. At the receiver, down conversion translates f c to zero hertz and I and Q are recovered. The transmitter goes from baseband to passband; the receiver, from pass-band to base-band.

### Quiz: A band-pass signal has its spectrum concentrated around:
- a) 0Hz
- b) The carrier frequency fc
- c) Infinite
- d) Sampling frequency
**Correct: b** — Band-pass = spectrum around fc.

### Quiz: In the I/Q representation, the Q component is:
- a) The amplitude envelope
- b) The phase component
- c) The carrier
- d) The quadrature component
**Correct: d** — I = in phase; Q = quadrature (90° out of phase).

### Quiz: Down-conversion at the receiver:
- a) Transfers the fc signal to baseband
- b) Amplifies the carrier
- c) Raise the frequency to RF
- d) Encrypt the information
**Correct: a** — It takes the spectrum from fc to zero hertz.

### Case study
**Prompt:** A Wi-Fi system uses fc = 2.4 GHz and a signal of B = 20 MHz. (1) What frequencies does the bandpass signal fall between? (2) What is the range of its equivalent baseband? (3) Does B ≪ fc hold? (4) What does down-conversion do at the receiver? ==Solve.==
**Solution:**
- (1) **2.4 GHz ± 10 MHz** → **2.390 GHz to 2.410 GHz**
- (2) **−10 MHz to +10 MHz**, centered at **0 Hz**
- (3) **Yes**: 20 MHz ≪ 2 400 MHz (less than 1%)
- (4) **Transfers the 2.4 GHz signal to baseband**, recovering I and Q

### Exam summary
- **Base-band:** around 0 Hz · **band-pass:** around fc
- **Band:** fc ± B/2 · narrow band: **B ≪ fc**
- **x(t) = Re{xb(t)·e^(j2πfct)}** with **xb = I + jQ**
- **Up-conversion** (TX) and **down-conversion** (RX)
> Narration: To take the exam. Baseband is around zero hertz; bandpass, around f c. The f c band is roughly half B, and the narrow band meets B much smaller than f c. x of t is the real part of x b times e to the power of j two pi f c t, with x b equal to I plus j Q. And the upconversion is done at the transmitter and the downconversion is done at the receiver.

## 03 - Bit-to-Wave Mapping and PAM
*Spec:* `specs/Wireless Systems - 03 - Bit-to-Wave Mapping and PAM.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Mapping bits to waves and ==PAM==
*Symbols · shaping pulse · ISI · constellations*
<sub>Wireless Systems · Topic 3</sub>
> Narration: Review of wireless systems. Topic Three: Bit-to-Wave Mapping and Pulse Width Modulation, P A M. This video is based on the course syllabus, without lecture slides. Then, three exam-type questions and an applied case.

### From bits to waves
1. **1. Bits** — Binary information sequence
2. **2. Real numbers (symbols)** — Example: 0 → −A, 1 → +A
3. **3. Press** — Each symbol multiplies a pulse g(t)
4. **4. Sum of shifted pulses** — One every T seconds: wave x(t)
> Narration: From bits to waves. One: start from a binary sequence. Two: the bits are mapped to real numbers, the symbols; for example, zero to minus A and one to plus A. Three: each symbol multiplies a pulse g of t. And four: the displaced pulses are added, one every T seconds, and the wave x of t is obtained.

### Press Amplitude Modulation (PAM)
- PAM signal: `x(t) = Σ an · g(t − nT)` — an = symbols · g(t) = shaping pulse · T = symbol period
- Symbol rate: `Rs = 1 / T baudios`
- M-PAM: `M levels → log2(M) bits per symbol` — Ex.: 4-PAM with levels −3A, −A, +A, +3A → 2 bits
> Narration: The signal P A M is x of t equals the sum of a n times g of t minus n T, where a n are the symbols, g of t is the shaping pulse, and T is the symbol period. The symbol rate is Rs equal to one over T, in baud. With M levels, logs are transmitted in base two of M bits per symbol; For example, four P A M, with levels minus three A, minus A, plus A, and plus three A, transmits two bits.

### Conforming pulse and ISI
**Intersymbol interference (ISI)**
- Pulses from **neighboring symbols overlap**
- At the sampling instant there is **contribution from other symbols**
- Causes **decision errors**
**Nyquist criterion**
- A pulse **without ISI** is worth **0 at the instants nT** of the other symbols
- Example: **raised cosine** with decay factor **α**
- Bandwidth of baseband: **(1 + α) / (2T)**
> Narration: Interference between symbols, I S I, occurs when the pulses of neighboring symbols overlap: at the sampling instant there is a contribution from other symbols and decision errors occur. The Nyquist criterion requires a pulse without I S I, which is zero at times n T of the other symbols. An example is raised cosine, with decay factor alpha, and baseband bandwidth one plus alpha between two T.

### Constellation and energy
- Constellation: `points representing the symbols on the plane` — PAM: points on a line (real axis)
- Energy per symbol: `Es = average of |an|² · Eg` — Eg = pulse energy
- Energy per bit: `Eb = Es / log2(M)` — Binary ±A: Es = Eb = A² · 4-PAM (±A, ±3A): Es = 5A², Eb = 2.5A²
> Narration: The constellation is the points that represent the symbols on the plane; in P A M they are on a line, the real axis. The energy per symbol is the average of an n squared times the pulse energy. And the energy per bit is Es between log base two of M. In binary, with plus minus A, Es and Eb are worth A square. In four P A M, with levels plus minus A and plus minus three A, Es is five A squared and Eb is two point five A squared.

### Quiz: At x(t) = Σ an·g(t − nT), g(t) is:
- a) channel noise
- b) The carrier
- c) The shaping pulse
- d) Sampling frequency
**Correct: c** — g(t) is the pulse that forms the wave of each symbol.

### Quiz: With 8-PAM, how many bits does each symbol carry?
- a) 2
- b) 3
- c) 4
- d) 8
**Correct: b** — log2(8) = 3 bits per symbol.

### Quiz: Intersymbol interference (ISI) occurs when:
- a) Pulses from neighboring symbols overlap
- b) The carrier is very big
- c) There is no noise
- d) M = 2
**Correct: a** — The overlapping of pulses contaminates the instant sampling.

### Case study
**Prompt:** A 4-PAM system with levels ±A and ±3A transmits Rs = 1 Mbaud with raised cosine α = 0.25. (1) How many bits per symbol and what is Rb? (2) Is Is = 5A²? Calculate Eb. (3) Baseband bandwidth? (4) What does raised cosine prevent? ==Solve.==
**Solution:**
- (1) **log2(4) = 2 bits** per symbol → **Rb = 2 Mbps**
- (2) **Es = (A² + 9A² + A² + 9A²)/4 = 5A²**; **Eb = 5A²/2 = 2.5A²**
- (3) **B = (1 + 0.25) / (2T) = 1.25 × 1 M / 2 = 0.625 MHz**
- (4) **ISI** (intersymbol interference)

### Exam summary
- **Bits → real symbols → pulses → x(t)**
- **PAM: x(t) = Σ an·g(t − nT)**; **Rs = 1/T**; **log2(M)** bits per symbol
- **ISI** due to overlap; **Nyquist / raised cosine** avoids it; **B = (1+α)/(2T)**
- **Es** and **Eb = Es / log2(M)**; constellation in the plane
> Narration: To take the exam. The bits are mapped to real symbols, then to pulses, and x is formed from t. P A M is x of t equal to the sum of a n times g of t minus n T; Rs is one over T and there are log base two of M bits per symbol. The I S I comes from overlap; the Nyquist criterion and the raised cosine avoid it, with bandwidth one plus alpha between two T. And Eb is Es between log base two of M.

## 04 - Linear modulation techniques
*Spec:* `specs/Wireless Systems - 04 - Linear modulation techniques.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==linear modulation techniques==
*ASK · PSK · QAM · constellations · Gray code*
<sub>Wireless Systems · Topic 4</sub>
> Narration: Review of wireless systems. Topic four: linear modulation techniques. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Linear Modulation Families
| Technique | What varies | Examples |
|---|---|---|
| **ASK** | The **amplitude** of the carrier | 2-ASK (OOK), 4-ASK |
| **PSK** | The carrier **phase** | **BPSK**, **QPSK**, 8-PSK |
| **QAM** | **Amplitude and phase** at the same time | **16-QAM**, **64-QAM**, 256-QAM |

*Note:* They can all be seen as a mapping of bits to points (I, Q) of a constellation
> Narration: ASK varies the carrier amplitude; for example, two A S K, or O O K, and four A S K. PSK varies the phase: B P S K, Q P S K and eight P S K. And Q A M varies amplitude and phase at the same time: sixteen Q A M, sixty-four Q A M and two hundred and fifty-six Q A M. They are all seen as a mapping of bits to points I, Q of a constellation.

### Bits per symbol
| Modulation | M (symbols) | Bits per symbol = log2(M) |
|---|---|---|
| **BPSK** | 2 | **1** |
| **QPSK** | 4 | **2** |
| **8-PSK** | 8 | **3** |
| **16-QAM** | 16 | **4** |
| **64-QAM** | 64 | **6** |
| **256-QAM** | 256 | **8** |

*Note:* Rb = Rs · log2(M): equal to Rs, more bits per symbol = more speed
> Narration: The bits per symbol are log base two of M. B P S K, with two symbols, transmits one bit. Q P S K, four symbols, two bits. Eight P S K, three bits. Sixteen Q A M, four bits. Sixty-four Q A M, six bits. And two hundred fifty-six Q A M, eight bits. At the same Rs, more bits per symbol means more speed.

### QPSK example with Gray code
1. **Bit pairs** — 00, 01, 11, 10
2. **Assigned phases** — 45°, 135°, 225°, 315°
3. **Gray Code** — Neighboring symbols differ by a single bit
4. **advantage** — An error to a neighboring symbol produces only 1 bit error
> Narration: Example of Q P S K with Gray code. The bit pairs are zero zero, zero one, one one and one zero. They are assigned to the phases of forty-five, one hundred thirty-five, two hundred twenty-five and three hundred fifteen degrees. With Gray code, neighboring symbols differ by a single bit. The advantage: an error to a neighboring symbol produces only one bit error.

### Constellation, minimum distance and commitment
**Minimum distance**
- It is the **shortest separation** between two points in the constellation
- **Greater distance** → more **noise robustness**
- With more symbols and **same power**, the points are **closer together**
**Efficiency vs power**
- **Large M** (64-QAM): more **bits per symbol** and higher **spectral efficiency**
- But it requires **higher SNR** and has **higher BER**
- **M small** (BPSK): robust, but **less speed**
> Narration: The minimum distance is the shortest separation between two points in the constellation. The greater the distance, the more robustness to noise. With more symbols and the same power, the points are closer together. The commitment: with large M, such as sixty-four Q A M, there are more bits per symbol and greater spectral efficiency, but higher S N R is required and there is greater B E R. With small M, such as B P S K, it is robust, but with less speed.

### Quiz: How many bits per symbol does 16-QAM transmit?
- a) 2
- b) 3
- c) 4
- d) 8
**Correct: c** — log2(16) = 4 bits per symbol.

### Quiz: What modulation varies amplitude and phase at the same time?
- a) ASK
- b) QAM
- c) BPSK
- d) FSK
**Correct: b** — QAM combines amplitude and phase.

### Quiz: The advantage of Gray code is that:
- a) Double the speed
- b) Eliminate noise
- c) Neighboring symbols differ by a single bit
- d) Cut bandwidth in half
**Correct: c** — An error to a neighbor causes only 1 bit error.

### Case study
**Prompt:** One link uses Rs = 5 Mbaud. (1) Rb with QPSK. (2) Rb with 16-QAM. (3) Rb with 64-QAM. (4) If the SNR of the channel drops too much, what modulation is appropriate and why? ==Solve.==
**Solution:**
- (1) **5 × 2 = 10 Mbps**
- (2) **5 × 4 = 20 Mbps**
- (3) **5 × 6 = 30 Mbps**
- (4) A **low order** (**BPSK/QPSK**): greater **minimum distance**, more robust to noise, although **less speed**

### Exam summary
- **ASK** (amplitude) · **PSK** (phase) · **QAM** (amplitude and phase)
- **Bits per symbol = log2(M)**; **Rb = Rs·log2(M)**
- Large **minimum distance** = more robust to noise
- **Large M:** more speed, more SNR and BER · **Gray:** neighbors differ by 1 bit
> Narration: To take the exam. A S K varies the amplitude, P S K the phase and Q A M both. The bits per symbol are log base two of M, and Rb is Rs times log base two of M. A large minimum distance gives more robustness to noise. With a large M there is more speed, but more S N R is required and there is more B E R. And in Gray code the neighbors differ by one bit.

## 05 - Detection in Gaussian noise
*Spec:* `specs/Wireless Systems - 05 - Detection in Gaussian noise.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Detection== in Gaussian noise
*AWGN · MAP and ML · adapted filter · error probability*
<sub>Wireless Systems · Topic 5</sub>
> Narration: Review of wireless systems. Topic five: detection in Gaussian noise. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### AWGN Channel
- **AWGN:** **white, Gaussian and additive noise**
- Model: **Y = X + N**, with zero-mean Gaussian **N**
- **Power spectral density: N0/2** (bilateral)
- White = **all frequencies** with the same noise power
> Narration: Channel A W G N has white, Gaussian and additive noise. The model is Y equal to X plus N, with Gaussian N of mean zero. Its power spectral density is N zero over two, bilateral. And white means that all frequencies have the same noise power.

### Optimal decision rule
**MAP (maximum a posteriori)**
- Choose the **most likely symbol given what you received**
- Use the **a priori probabilities** of the symbols
- It is the rule that **minimizes the probability of error**
**ML (maximum likelihood)**
- Same as MAP when symbols are **equiprobable**
- In Gaussian noise it is equivalent to **minimum distance**
- It is decided by the **closest constellation point**
> Narration: The M A P rule, maximum a posteriori, chooses the most probable symbol given what is received. Use a priori probabilities and minimize the probability of error. The rule M L, maximum likelihood, coincides with M A P when the symbols are equiprobable. In Gaussian noise it is equivalent to minimum distance: it is decided by the closest point of the constellation.

### BPSK detection (±A) with threshold decision
1. **1. +A or −A is transmitted** — With equal probability
2. **2. The channel adds noise N** — Y = ±A + N
3. **3. Decision threshold at 0** — Midpoint between symbols
4. **4. If Y > 0 decide +A; if Y < 0 decide −A** — There is an error if the noise crosses the threshold
> Narration: Detection of B P S K with plus minus A. One: plus A or minus A is transmitted with equal probability. Two: the channel adds noise, Y equals plus minus A plus N. Three: the decision threshold is at zero, the midpoint between the symbols. And four: if Y is greater than zero, more A is decided; if it is less, minus A. There is an error if the noise crosses the threshold.

### Matched filter
- Also called **receiver interface filter**
- Its impulse response is the **pulse reversed in time: h(t) = g(T − t)**
- **Maximizes SNR** at **sampling instant**
- Maximum SNR at output: **2E / N0** (E = pulse energy)
> Narration: The matched filter, also called interface filter, has as its impulse response the pulse reversed in time: h of t equals g of T minus t. Maximizes the S N R at the sampling instant. And the maximum S N R at the output is two E over N zero, where E is the energy of the pulse.

### Probability of error
- Q function: `Q(x) = P(N(0,1) > x)` — Q(1) ≈ 0,159 · Q(2) ≈ 0,0228 · Q(3) ≈ 0,00135
- BPSK/binary PAM: `Pb = Q( √(2 Eb / N0) )` — Eb = energy per bit · N0/2 = noise density
- Key idea: `higher Eb/N0 → fewer errors` — Coherent bandpass detection gives the same result
> Narration: The Q function is the probability that a standard Gaussian exceeds x: Q of one, near zero point one hundred fifty-nine; Q of two, zero point zero two hundred twenty-eight; Q of three, zero point zero zero one hundred thirty-five. For B P S K, Pb is Q root of two Eb between N zero. The key idea: more Eb between zero N, fewer errors. Coherent bandpass detection gives the same result.

### Quiz: With equiprobable symbols in Gaussian noise, the ML rule is equivalent to:
- a) Choose the furthest symbol
- b) Decide at random
- c) Decide by minimum distance
- d) Ignore threshold
**Correct: c** — The nearest constellation point is chosen.

### Quiz: The matched filter maximizes:
- a) The SNR at the sampling time
- b) Bandwidth
- c) noise power
- d) The number of symbols
**Correct: a** — Maximizes SNR by sampling the filter output.

### Quiz: The error probability of BPSK in AWGN is:
- a) Q(√(Eb/N0))
- b) Q(2Eb/N0)
- c) Q(√(2Eb/N0))
- d) 1 − Q(Eb/N0)
**Correct: c** — Pb = Q(√(2Eb/N0)).

### Case study
**Prompt:** A BPSK link in the AWGN channel has Eb/N0 = 2 (≈ 3 dB). (1) Calculate the argument of Q. (2) Approximate Pb. (3) If Eb/N0 rises to 4.5, what is the new Pb? (4) What threshold does the detector use with equiprobable ±A? ==Solve.==
**Solution:**
- (1) **√(2 × 2) = √4 = 2**
- (2) **Pb = Q(2) ≈ 0,0228** (≈ 2,3 %)
- (3) **√(2 × 4,5) = √9 = 3** → **Pb = Q(3) ≈ 0,00135**
- (4) **Threshold at 0** (midpoint between −A and +A)

### Exam summary
- **AWGN:** Y = X + N; density **N0/2**
- **MAP** (minimum error) = **ML** if equiprobable = **minimum distance**
- **Adapted filter:** h(t) = g(T − t); Max SNR = **2E/N0**
- **BPSK:** Pb = Q(√(2Eb/N0)); more Eb/N0, fewer errors
> Narration: To take the exam. In A W G N, Y is X plus N, with zero density N between two. M A P minimizes the error, and is equal to M L if the symbols are equiprobable, which is equivalent to minimum distance. The adapted filter is g of T minus t, with S N R maximum two E between N zero. And in B P S K, Pb is Q of the root of two Eb between N zero: the more Eb between N zero, the fewer errors.

## 06 - Guided Propagation- Reflection and Transmission at Interfaces
*Spec:* `specs/Wireless Systems - 06 - Guided Propagation- Reflection and Transmission at Interfaces.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Propagation ==guided==: reflection and transmission
*Perfect conductor · dielectrics · Snell · total internal reflection*
<sub>Wireless Systems · Topic 6</sub>
> Narration: Review of wireless systems. Topic six: guided propagation, reflection and transmission in interfaces. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Normal incidence in a perfect conductor
- The wave **does not penetrate** the perfect conductor
- **Total reflection:** reflection coefficient **Γ = −1**
- **Null transmission:** τ = 0
- Incident + reflected wave form a **standing wave** (electric field nodes on the surface)
> Narration: In a perfect conductor, the wave does not penetrate. There is total reflection: the reflection coefficient is minus one. The transmission is null. And the incident wave plus the reflected wave form a standing wave, with electric field nodes on the surface.

### Normal incidence in a dielectric without losses
- intrinsic impedance: `η = √(μ / ε)` — In air: η0 ≈ 377 Ω · in a dielectric: η = η0 / √εr
- Reflection coefficient: `Γ = (η2 − η1) / (η2 + η1)`
- Transmission coefficient: `τ = 1 + Γ = 2η2 / (η2 + η1)` — Potencia reflejada = |Γ|²
> Narration: The intrinsic impedance is eta equal to the root of mu over epsilon. In air it is worth about three hundred and seventy-seven ohms; In a dielectric, eta zero between root epsilon r. The reflection coefficient is gamma equal to eta two minus eta one, between eta two plus eta one. The transmission one is tau equal to one plus gamma, or two eta two between eta two plus eta one. And the reflected power is gamma squared.

### Particular cases of Γ
| Situation | Γ | Meaning |
|---|---|---|
| **η2 = η1** (mismo medio) | **0** | Without reflection: **adaptation** |
| **η2 → 0** (conductor perfecto) | **−1** | **Total reflection**, with phase inversion |
| **η2 > η1** | **positivo** | Reflection **without** phase inversion |
| **η2 < η1** (e.g. air → glass) | **negativo** | Reflection **with** phase inversion |

*Note:* τ = 1 + Γ is always satisfied for the electric field
> Narration: If eta two is equal to eta one, it is the same medium: gamma is zero, there is no reflection, there is adaptation. If eta two tends to zero, it is a perfect conductor: gamma is minus one, total reflection with phase inversion. If eta two is greater than eta one, gamma is positive and there is no phase inversion. And if eta two is less than eta one, for example from air to glass, gamma is negative, with phase inversion. Tau is always equal to one plus gamma.

### Snell's law and total internal reflection
- Snell's Law: `n1 · sin θ1 = n2 · sin θ2` — n = √εr = refractive index · angles measured with respect to the normal
- Critical angle (only if n1 > n2): `θc = arcsin( n2 / n1 )`
- Total internal reflection: `θ1 > θc → all the energy is reflected` — Optical fiber principle (n1 core > n2 sheath)
> Narration: Snell's law says n one times sine theta one is equal to n two times sine theta two, with n equal to the root of epsilon r, and the angles measured with respect to the normal. The critical angle, only if n one is greater than n two, is theta c equal to arcsine of n two over n one. And if theta one exceeds theta c there is total internal reflection: all the energy is reflected. It is the principle of optical fiber, with a core of index n one greater than the sheath n two.

### Multiple dielectric interfaces
**Medium 1 → Interface 1–2 → Medium 2 → Interface 2–3 → Medium 3**
- **Medium 1**: Incident wave
- **Interface 1–2**: Part is reflected, part is transmitted
- **Medium 2**: middle layer
- **Interface 2–3**: New reflection and transmission
- **Medium 3**: transmitted wave
*Multiple reflections combine; with λ/4 layers adaptation can be achieved*
> Narration: With multiple dielectric interfaces, the wave incident on medium one reaches the first interface: some is reflected and some is transmitted. In the middle layer, the wave reaches the second interface, with new reflection and transmission, and reaches middle three. Multiple reflections combine; with quarter wavelength layers adaptation can be achieved.

### Quiz: At normal incidence on a perfect conductor, the reflection coefficient is:
- a) 0
- b) +1
- c) −1
- d) 0,5
**Correct: c** — Total reflection with phase inversion: Γ = −1.

### Quiz: Total internal reflection occurs when:
- a) n1 < n2 and any angle
- b) n1 > n2 and θ1 > θc
- c) n1 = n2
- d) θ1 = 0°
**Correct: b** — It is necessary to go from a denser medium to a less dense one and overcome the critical angle.

### Quiz: If η1 = η2, the reflection coefficient Γ is:
- a) 0
- b) −1
- c) 1
- d) 2
**Correct: a** — Same medium or same impedances: there is no reflection.

### Case study
**Prompt:** A wave normally falls from air (η1 = 377 Ω) on a dielectric with εr = 4. (1) What is η2? (2) Calculate Γ and τ. (3) What percentage of the power is reflected? (4) If light goes from n1 = 1.48 (core) to n2 = 1.46 (shell), what is θc? ==Solve.==
**Solution:**
- (1) **η2 = 377 / √4 = 188,5 Ω**
- (2) **Γ = (188,5 − 377)/(188,5 + 377) = −0,333**; **τ = 1 + Γ = 0,667**
- (3) **|Γ|² = 0.111 → 11.1 %** of the power
- (4) **θc = arcsin(1.46/1.48) = arcsin(0.9865) ≈ 80.6°**

### Exam summary
- **Perfect conductor:** **Γ = −1**, τ = 0, standing wave
- **Dielectric:** **Γ = (η2 − η1)/(η2 + η1)**, **τ = 1 + Γ**, **η = √(μ/ε)**
- **Snell:** n1 sin θ1 = n2 sin θ2
- **Total internal reflection:** **θc = arcsin(n2/n1)** with n1 > n2 → optical fiber
> Narration: To take the exam. In the perfect conductor, gamma is minus one, tau is zero, and there is a standing wave. In a dielectric, gamma is eta two minus eta one over eta two plus eta one, tau is one plus gamma, and eta is root of mu over epsilon. Snell: n one sine theta one equals n two sine theta two. And the total internal reflection occurs with theta c equal to arcsine of n two divided by n one, with n one greater than n two: it is the principle of optical fiber.

## 07 - Free propagation and free space loss
*Spec:* `specs/Wireless Systems - 07 - Free propagation and free space loss.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==free== propagation and loss in free space
*Power density Friis FSPL link budget*
<sub>Wireless Systems · Topic 7</sub>
> Narration: Review of wireless systems. Topic seven: free propagation and loss in free space. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Propagation of waves in free space
- An **isotropic antenna** radiates **equally in all directions**: **spherical** wavefront
- The power is distributed over a **sphere of area 4πd²**
- **Power density: S = Pt·Gt / (4π d²)**
- By **doubling the distance**, the density drops **4 times (−6 dB)**
> Narration: An isotropic antenna radiates equally in all directions: the wave front is spherical. The power is distributed over a sphere of area four pi d square. The power density is S equals Pt times Gt over four pi d squared. And by doubling the distance, the density drops four times, that is, six decibels.

### Friis equation
- Received power: `Pr = Pt · Gt · Gr · ( λ / 4πd )²` — Pt = transmitted power · Gt, Gr = antenna gains (linear) · λ = c/f
- Loss in free space (linear): `Lfs = ( 4πd / λ )²` — Pr = Pt·Gt·Gr / Lfs
- Dependence: `Pr ∝ 1/d² y Pr ∝ 1/f²` — The higher the frequency, the greater the loss (with the same antenna gain)
> Narration: The Friis equation: Pr equals Pt times Gt times Gr times lambda over four pi d, squared. Pt is the transmitted power, Gt and Gr are the linear antenna gains, and lambda is c divided by f. The free space loss, linearly, is four pi d times lambda, squared, and Pr is Pt Gt Gr times that loss. Pr is proportional to one over d squared and one over f squared: the higher the frequency, the greater the loss.

### FSPL in decibels
- practical formula: `FSPL(dB) = 20·log10(d km) + 20·log10(f MHz) + 32,44` — d to kilometers · f to megahertz
- 6 dB rule: `doubling d (or f) → +6 dB loss` — Multiply by 10 → +20 dB
- Example: `f = 2 400 MHz, d = 1 km → 0 + 67,6 + 32,44 ≈ 100 dB`
> Narration: The free space loss in decibels is twenty log ten of d in kilometers, plus twenty log ten of f in megahertz, plus thirty-two point forty-four. Six-decibel rule: Doubling the distance or frequency adds six decibels of loss; multiplying by ten equals twenty. Example: two thousand four hundred megahertz to one kilometer equals zero, plus sixty-seven point six, plus thirty-two point forty-four: about one hundred decibels.

### Example: FSPL at 2.4 GHz based on distance
| Distance | 20 log10(d km) | total FSPL |
|---|---|---|
| **0,1 km** | −20 dB | **80 dB** |
| **1 km** | 0 dB | **100 dB** |
| **2 km** | +6 dB | **106 dB** |
| **10 km** | +20 dB | **120 dB** |

*Note:* Every time the distance is doubled, 6 dB is added
> Narration: Example at two point four gigahertz. At zero point one kilometer, the loss is eighty decibels. One kilometer away, one hundred. Two kilometers away, one hundred and six. And ten kilometers away, one hundred and twenty. Each time the distance is doubled, six decibels are added.

### Link quote
- Received power: `Pr(dBm) = Pt + Gt + Gr − Lfs − other losses` — Pt in dBm; dBi gains; losses in dB
- Link Margin: `Margen = Pr − sensibilidad del receptor` — It must be positive; margin for fades is added
- Conversion: `P(dBm) = 10·log10( P en mW )` — 1 mW = 0 dBm · 100 mW = 20 dBm · 1 W = 30 dBm
> Narration: The link budget: Pr in dBm is Pt, plus Gt, plus Gr, minus free space loss, minus other losses. The link margin is Pr minus the receiver sensitivity; must be positive, and margin for fading is added. And the conversion is P in dBm equals ten log ten of the power in milliwatts: one milliwatt is zero dBm, one hundred milliwatts is twenty, and one watt is thirty.

### Quiz: If the free space distance is doubled, the loss (FSPL):
- a) Increase 3 dB
- b) Increase 6 dB
- c) Increase 12 dB
- d) Doesn't change
**Correct: b** — FSPL ∝ 20·log10(d): doubling d adds 6 dB.

### Quiz: The Friis equation relates Pr with:
- a) Just the distance
- b) Pt, antenna gains, λ and d
- c) Just the frequency
- d) Modulation
**Correct: b** — Pr = Pt·Gt·Gr·(λ/4πd)².

### Quiz: A power of 1 W is equivalent to:
- a) 0 dBm
- b) 10 dBm
- c) 20 dBm
- d) 30 dBm
**Correct: d** — 1 W = 1,000 mW → 10 log10(1000) = 30 dBm.

### Case study
**Prompt:** A radio link at 900 MHz and 10 km uses Pt = 30 dBm, Gt = 12 dBi, Gr = 3 dBi and sensitivity of −90 dBm. (1) Calculate FSPL. (2) Pr. (3) Link margin. (4) How much does the FSPL change if the distance increases to 20 km? ==Solve.==
**Solution:**
- (1) **FSPL = 20 log10(10) + 20 log10(900) + 32.44 = 20 + 59.08 + 32.44 ≈ 111.5 dB**
- (2) **Pr = 30 + 12 + 3 − 111,5 = −66,5 dBm**
- (3) **Margin = −66.5 − (−90) = 23.5 dB** (positive: link closes)
- (4) **+6 dB** → FSPL ≈ **117.5 dB** (headroom drops to 17.5 dB)

### Exam summary
- **Friis:** Pr = Pt·Gt·Gr·(λ/4πd)²
- **FSPL(dB) = 20log10(d km) + 20log10(f MHz) + 32.44**
- **Double d or f → +6 dB**; ×10 → +20 dB
- **Pr(dBm) = Pt + Gt + Gr − losses**; margin = Pr − sensitivity
> Narration: To take the exam. Friis: Pr is Pt Gt Gr times lambda over four pi d squared. The F S P L is twenty log ten of d in kilometers plus twenty log ten of f in megahertz plus thirty-two point forty-four. Doubling the distance or frequency adds six decibels. And in the link budget, Pr is Pt plus Gt plus Gr minus losses, with margin equal to Pr minus the sensitivity.

## 08 - Empirical and simplified propagation models
*Spec:* `specs/Wireless Systems - 08 - Empirical and simplified propagation models.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==empirical== and simplified propagation models
*Log-distance · shading · Okumura–Hata · COST-231 · fading*
<sub>Wireless Systems · Topic 8</sub>
> Narration: Review of wireless systems. Topic eight, the last: empirical and simplified propagation models. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Why empirical models?
- **Free space** does not describe a real environment with **buildings, trees and walls** well.
- **Empirical** models are fitted with **field measurements**
- **Simplified** capture the essentials with few parameters
- They are used to **plan coverage** and calculate the **link budget**
> Narration: Free space does not describe a real environment well, with buildings, trees and walls. Empirical models are fitted with field measurements. The simplified ones capture the essentials with few parameters. And they are used to plan coverage and calculate the link budget.

### Simplified log-distance model
- Path loss: `PL(d) = PL(d0) + 10 · n · log10( d / d0 )` — d0 = reference distance (e.g. 1 m or 100 m) n = loss exponent
- Reference: `PL(d0) = FSPL a la distancia d0` — It is calculated with Friis or measured
- With shading: `PL(d) = PL(d0) + 10·n·log10(d/d0) + Xσ` — Gaussian Xσ in dB, mean 0, deviation σ: log-normal shading
> Narration: The simplified log distance model: PL of d is PL of d zero, plus ten times n times log ten of d over d zero, where d zero is the reference distance and n is the loss exponent. The reference is the free space loss at d zero. And with shading, X sigma is added, a Gaussian in decibels, with zero mean and sigma deviation: it is the log normal shading.

### Loss exponent n depending on the environment
| Atmosphere | typical |
|---|---|
| **Espacio libre** | **2** |
| **Urbano (macroceldas)** | **2,7 – 3,5** |
| **Urban with shading** | **3 – 5** |
| **Interior with direct view** | **1,6 – 1,8** |
| **Interior with obstructions** | **4 – 6** |

*Note:* The larger n, the faster the signal decays with distance: each decade costs 10 n dB
> Narration: The exponent n depends on the environment. In free space it is worth two. In urban areas with macrocells, from two point seven to three point five. In urban areas with shading, three to five. Indoors with direct vision, from one point six to one point eight. And indoors with obstructions, four to six. The higher n, the faster the signal decays: each decade of distance costs ten times n decibels.

### Classic empirical models
| model | Frequency range | Features |
|---|---|---|
| **Okumura** | **150 – 1920 MHz** | Based on **measurements in Tokyo**; curves and correction factors |
| **Hata** | **150 – 1500 MHz** | **Formulas** derived from Okumura; **urban, suburban and rural** |
| **COST-231 (Extended Hata)** | **1500 – 2000 MHz** | Extends Hata to **higher bands** (e.g. 1800 MHz) |

*Note:* They depend on f, d, height of the base and mobile antenna, and the type of environment
> Narration: The Okumura model, from 150 to 1920 megahertz, is based on measurements in Tokyo, with curves and correction factors. The Hata model, from one hundred fifty to one thousand five hundred megahertz, are formulas derived from Okumura, for urban, suburban and rural environments. And COST two thirty-one, from fifteen hundred to two thousand megahertz, extends Hata to higher bands, like eighteen hundred megahertz. They depend on the frequency, distance, antenna heights and type of environment.

### Multipath and fading
**Multipath**
- The signal arrives through **several paths** (reflection, diffraction, dispersion)
- The replicas are added with **different phases and delays**
- May produce **constructive or destructive interference**
- Causes **ISI** due to delay dispersion
**fading**
- **Fast fading** (small scale): variations in distances of **fractions of λ** (**Rayleigh**, **Rice**)
- **Shading** (large scale): large obstacles; **log-normal**
- **Path loss**: average trend with distance
> Narration: Multipath: the signal arrives through several paths, through reflection, diffraction and dispersion. The aftershocks add with different phases and delays, and can produce constructive or destructive interference. Furthermore, delay dispersion causes I S I. Fading: Fast, small-scale fading varies in fractions of the wavelength, with Rayleigh and Rice models. Shadowing, on a large scale, is due to large obstacles and is log normal. And the path loss is the average trend with distance.

### Quiz: In the log-distance model, the free space loss exponent is:
- a) 1
- b) 2
- c) 3
- d) 4
**Correct: b** — In free space n = 2 (20 log10 d).

### Quiz: Shadowing is typically modeled as:
- a) A variable log-normal (Gaussian in dB)
- b) a sinusoidal signal
- c) An impulsive noise
- d) a constant
**Correct: a** — Xσ ~ N(0, σ²) in dB.

### Quiz: The COST-231 model is an extension of:
- a) fries
- b) Snell
- c) Hata
- d) Shannon
**Correct: c** — COST-231 extends Hata to 1500–2000 MHz.

### Case study
**Prompt:** At 2.4 GHz Wi-Fi link uses PL(d0 = 1 m) = 40 dB, n = 3, and σ = 8 dB. Pt = 20 dBm, 0 dBi antennas. (1) PL a d = 100 m. (2) Median Pr. (3) How much does PL change if d goes from 100 m to 1,000 m? (4) With 90% confidence (1.28σ), what margin for shading is reserved? ==Solve.==
**Solution:**
- (1) **PL = 40 + 10·3·log10(100) = 40 + 60 = 100 dB**
- (2) **Pr = 20 + 0 + 0 − 100 = −80 dBm**
- (3) One more decade: **+10 n = +30 dB** → PL = **130 dB**
- (4) **1.28 × 8 ≈ 10 dB** shading margin

### Exam summary
- **Log-distance:** PL(d) = PL(d0) + 10·n·log10(d/d0) (+ Xσ)
- **n:** 2 in free space; 3–5 in urban; major with obstructions
- **Empirical:** Okumura, Hata (urban/suburban/rural), COST-231
- **Multipath, shading and fading** limit the wireless link
> Narration: To take the exam. Log distance: PL of d is PL of d zero plus ten n log ten of d between d zero, plus X sigma if there is shading. n is worth two in free space and three to five in urban, and is higher with obstructions. The empirical models are Okumura, Hata for urban, suburban and rural, and COST two thirty-one. And multipath, shadowing and fading limit the wireless link.

