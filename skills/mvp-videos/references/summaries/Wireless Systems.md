<!-- hash: 64abfe11fc71 -->
# Wireless Systems — summary for the MVP

## 01 - Introduction to digital communications
(source: general knowledge)

**Key concepts**
- Chain: source → encoder → modulator → channel (noise and distortion) → demodulator → decoder.
- Wireless physical layer: modulation/demodulation, coding to detect and correct errors, synchronization (carrier, symbol, frame), detection in noise, band selection and propagation.
- `b = log2(M)`; `Rb = Rs·log2(M)` (Rs in baud); 1 Mbaud, M = 16 → 4 Mbps; 2 Mbaud, M = 8 → 6 Mbps.
- Shannon `C = B·log2(1 + SNR)` (linear SNR); `SNR(dB) = 10·log10(S/N)`; 10/20/30 dB = 10/100/1 000 times; 1 MHz, 30 dB → ≈ 10 Mbps; 2 MHz, 20 dB → ≈ 13,3 Mbps.
- If Rb < C, error-free transmission is possible.

**Rules applicable to a software product**
- Include coding to detect and correct errors in data transmitted over noisy channels.
- Convert dB to a linear scale before using formulas such as Shannon (`10^(dB/10)`) and test it with the cases 30 dB = 1 000.
- Verify that the requested rate does not exceed the channel capacity (`Rb < C`).

**Suggested artifacts**
- Diagram of the communication chain; calculation of Rb and C.

## 02 - Passband and baseband signals
(source: general knowledge)

**Key concepts**
- Baseband: spectrum at 0 Hz, information signal, easy to process digitally. Passband: around fc, modulated, assigned RF band, via antennas.
- Band `fc ± B/2`; equivalent baseband `−B/2 a +B/2`; narrow band `B ≪ fc`.
- `x(t) = Re{xb(t)·e^(j2πfct)}`, `xb = I + jQ`; `x(t) = I·cos(2πfct) − Q·sin(2πfct)`.
- Up-conversion (TX) and down-conversion (RX). E.g. Wi-Fi 2,4 GHz, 20 MHz → 2,390–2,410 GHz.

**Rules applicable to a software product**
- Process the signals in baseband (I/Q) in software and delegate the RF conversion to the hardware.

**Suggested artifacts**
- Up/down conversion diagram; calculation of the occupied band.

## 03 - Mapping bits to waveforms and PAM
(source: general knowledge)

**Key concepts**
- Bits → real symbols (0 → −A, 1 → +A) → pulses g(t) → shifted sum every T.
- PAM `x(t) = Σ an·g(t − nT)`; `Rs = 1/T`; M-PAM `log2(M)` bits (4-PAM: −3A, −A, +A, +3A → 2 bits).
- ISI from pulse overlap; Nyquist: a pulse that is zero at nT of the others; raised cosine `B = (1+α)/(2T)` (α = 0,25, 1 Mbaud → 0,625 MHz).
- `Es = promedio|an|²·Eg`; `Eb = Es/log2(M)`; binary Es = Eb = A²; 4-PAM Es = 5A², Eb = 2,5A².

**Rules applicable to a software product**
- If the product generates or processes digital signals, use a pulse that meets the Nyquist criterion (e.g. raised cosine) to avoid ISI.

**Suggested artifacts**
- PAM constellation; calculation of Es, Eb and bandwidth.

## 04 - Linear modulation techniques
(source: general knowledge)

**Key concepts**
- ASK (amplitude: OOK, 4-ASK), PSK (phase: BPSK, QPSK, 8-PSK), QAM (amplitude and phase: 16/64/256-QAM).
- Bits per symbol: BPSK 1, QPSK 2, 8-PSK 3, 16-QAM 4, 64-QAM 6, 256-QAM 8; 5 Mbaud → 10/20/30 Mbps (QPSK/16/64-QAM).
- Gray code: QPSK 00, 01, 11, 10 at 45°, 135°, 225°, 315°; neighbors differ by 1 bit.
- Larger minimum distance → more robustness; large M → more spectral efficiency, requires more SNR and has a higher BER; with low SNR, BPSK/QPSK is preferable.

**Rules applicable to a software product**
- Adapt the rate/quality to the channel state: with low quality, lower the order (less speed, more robustness).
- Encode adjacent values with Gray code when a neighbor error must affect only one bit.

**Suggested artifacts**
- Table of modulation vs bits per symbol and Rb; QPSK constellation with Gray.

## 05 - Detection in Gaussian noise
(source: general knowledge)

**Key concepts**
- AWGN: `Y = X + N`, N Gaussian with zero mean, density `N0/2`.
- MAP minimizes the probability of error; ML = MAP if equiprobable; in Gaussian noise it is equivalent to minimum distance.
- BPSK ±A: threshold at 0; error if the noise crosses the threshold.
- Matched filter `h(t) = g(T − t)`; max SNR `2E/N0`.
- `Pb = Q(√(2Eb/N0))`; Q(1) ≈ 0,159, Q(2) ≈ 0,0228, Q(3) ≈ 0,00135; Eb/N0 = 2 → 0,0228; 4,5 → 0,00135.

**Rules applicable to a software product**
- Implement minimum-distance decision (nearest point) when the symbols are equiprobable.
- Set the decision threshold at the midpoint between equiprobable symbols.

**Suggested artifacts**
- Calculation of Pb for several Eb/N0; threshold detector diagram.

## 06 - Guided propagation: reflection and transmission at interfaces
(source: general knowledge)

**Key concepts**
- Perfect conductor: Γ = −1, τ = 0, standing wave.
- `η = √(μ/ε)`; air η0 ≈ 377 Ω; dielectric `η0/√εr`; `Γ = (η2−η1)/(η2+η1)`; `τ = 1 + Γ`; reflected power `|Γ|²`.
- Γ = 0 if η1 = η2 (matching); Γ < 0 with phase inversion.
- Snell `n1·sinθ1 = n2·sinθ2`, `n = √εr`; `θc = arcsin(n2/n1)` if n1 > n2; total internal reflection → optical fiber.
- λ/4 layers allow matching. E.g. εr = 4 → η2 = 188,5 Ω, Γ = −0,333, τ = 0,667, 11,1 % reflected; 1,48/1,46 → θc ≈ 80,6°.

**Rules applicable to a software product**
- It does not apply directly to software; if a calculator is implemented, verify `τ = 1 + Γ` and that θc is computed only with n1 > n2.

**Suggested artifacts**
- Table of Γ cases; calculation of Γ, τ, reflected power and θc.

## 07 - Free-space propagation and path loss
(source: general knowledge)

**Key concepts**
- Isotropic: `S = Pt·Gt/(4πd²)`; doubling d → density /4 (−6 dB).
- Friis `Pr = Pt·Gt·Gr·(λ/4πd)²`; `Lfs = (4πd/λ)²`; Pr ∝ 1/d² and 1/f².
- `FSPL(dB) = 20log10(d km) + 20log10(f MHz) + 32,44`; doubling d or f → +6 dB; ×10 → +20 dB; 2,4 GHz: 0,1/1/2/10 km → 80/100/106/120 dB.
- Budget: `Pr(dBm) = Pt + Gt + Gr − Lfs − otras`; `Margen = Pr − sensibilidad` (positive + fading margin).
- `P(dBm) = 10log10(P mW)`; 1 mW = 0 dBm, 100 mW = 20 dBm, 1 W = 30 dBm.
- E.g. 900 MHz, 10 km: FSPL ≈ 111,5 dB, Pr = −66,5 dBm, margin 23,5 dB; at 20 km +6 dB.

**Rules applicable to a software product**
- If the product depends on a wireless link, compute the link budget and require a positive margin with a reserve for fading.
- Handle powers in dBm and losses in dB with explicit, tested conversions (1 W = 30 dBm).

**Suggested artifacts**
- FSPL vs distance table; link budget and margin calculation.

## 08 - Empirical and simplified propagation models
(source: general knowledge)

**Key concepts**
- Free space does not describe real environments; empirical models are fitted with field measurements; they are useful for planning coverage and budget.
- Log-distance `PL(d) = PL(d0) + 10·n·log10(d/d0) + Xσ`; Xσ Gaussian in dB (log-normal shadowing).
- n: free space 2; urban 2,7–3,5; urban with shadowing 3–5; indoor LOS 1,6–1,8; obstructed indoor 4–6; each decade costs 10·n dB.
- Okumura 150–1920 MHz (Tokyo); Hata 150–1500 MHz (urban, suburban, rural); COST-231 1500–2000 MHz.
- Multipath (phases and delays, ISI); fast fading (Rayleigh, Rice), shadowing (log-normal), path loss.
- E.g.: PL(1 m) = 40, n = 3 → 100 dB at 100 m; Pr = −80 dBm; +30 dB per decade; 90 % margin = 1,28σ ≈ 10 dB.

**Rules applicable to a software product**
- If the product plans coverage, calibrate the model with real measurements and choose n according to the environment.
- Reserve an explicit statistical margin for variability (e.g. 1,28σ for 90 % confidence).

**Suggested artifacts**
- Table of n by environment; calculation of PL, Pr and shadowing margin.

## Application to the MVP
The course covers the physical layer and radio propagation; it applies little to a typical software MVP, because those functions are handled by the hardware and the standards (Wi-Fi, LTE). It is relevant only if the product plans links, processes signals or depends on wireless connectivity. Transferable rules:
1. If the product depends on a wireless link, compute the link budget and require a positive margin with a reserve for fading (video 07).
2. Adapt the quality/rate to the connection state: with a weak signal, lower the order and prioritize robustness (video 04).
3. Add error detection and correction to data transmitted over noisy channels (video 01).
4. Make the dB ↔ linear and dBm ↔ mW conversions explicit and test them (videos 01, 07).
5. Verify that the required rate does not exceed the estimated channel capacity (Shannon, video 01).
6. Calibrate any coverage model with real measurements and reserve a statistical margin (1,28σ for 90 %) (video 08).
