<!-- hash: fa0b7d9f64c9 -->
# Telecommunications Networks — summary for MVP

## 01 - Fundamentals: telecommunications, standards bodies and the OSI - TCP-IP models

**Key concepts**
- Telecommunications: transmission of voice, image and data; network = hardware + software; data in binary or ASCII.
- Standards bodies: ITU, ISO (OSI model), IEEE (Ethernet, WLAN), IETF (Internet protocols, RFC), ICANN/IANA (names and numbers), ANSI and EIA/TIA (cabling), ARIN (address registry), ISOC.
- OSI: 1 Physical (bits; RJ45, V.35, RS232), 2 Data link (frames, MAC, error detection), 3 Network (packets, IP, routes, congestion), 4 Transport (segments, retransmission, ordering), 5 Session (establishes/controls/terminates connections), 6 Presentation (encoding, compression, encryption), 7 Application (email, file transfer, virtual terminal).
- TCP/IP, 4 layers: Application (OSI 5–7), Transport (OSI 4: TCP and UDP), Internet (OSI 3: IP), Network access (OSI 1–2).

**Rules applicable to a software product**
- Encrypt messages before sending them (a presentation-layer function).
- Explicitly manage the connection lifecycle: establish, control and terminate.
- Use a transport with guaranteed, ordered delivery (TCP) when data cannot be lost; document where UDP is used.
- Base integration protocols on published standards (IETF RFCs, IEEE).

**Suggested artifacts**
- OSI ↔ TCP/IP mapping table with the product's technology at each layer.
- Diagram of the path of a request (e.g. an email) layer by layer.

## 02 - Hierarchical network design and equipment types

**Key concepts**
- Topologies: bus, star, ring, mesh. Factors: interference, collisions, bandwidth, routes, redundancy, overhead, scalability.
- Three layers: Access (entry point, access control, AAA = authentication, authorization and accounting, filtering, WLAN); Distribution (policies, broadcast domains); Core (backbone, highly available and redundant, does not manipulate traffic).
- Equipment: standalone (small networks, uplink), stackable (single management IP, high density), chassis (modular, backplane, core).
- Oversubscription = total access-port capacity ÷ uplink capacity; 24 × 1 Gbps / 10 Gbps = 2,4 : 1; 48 × 1 / 10 = 4,8 : 1; higher ratio → more congestion at peak.
- Steps: requirements → network type (LAN/WAN/PAN) → topology → equipment → configure and test → monitor.

**Rules applicable to a software product**
- Apply AAA (authentication, authorization and accounting/logging) at the system entry point.
- Apply policies at an intermediate layer and keep the core free of manipulation logic, redundant and highly available.
- Calculate the oversubscription ratio between ingress capacity and egress link capacity and document the accepted threshold.
- Include "monitor and manage" as a mandatory step after deployment.

**Suggested artifacts**
- Three-tier architecture diagram (access, distribution, core).
- Oversubscription calculation.

## 03 - Dimensioning, traffic intensity and grade of service (QoS)

**Key concepts**
- Traffic intensity in bps, Bps, pps; measured with analyzers, monitoring software or equipment statistics; uses: dimensioning, optimization, usage-based billing, congestion control.
- `tráfico = usuarios × ancho de banda por usuario`; `1 Byte = 8 bits` → 100 Mbps = 12,5 MBps; Erlang `A = λ × h`.
- Example: 100 PCs × 100 Mbps = 10 Gbps worst case; star LAN, 1 Gbps layer-3 switch, router and firewall.
- Subnet per area: 168.90.5.0/24, .6.0/24, .7.0/24; each /24 supports 254 hosts.
- QoS: bandwidth, response time, availability, reliability, security; priority for voice and real time. VoIP: low latency, low jitter, minimal packet loss, sufficient bandwidth, congestion control.
- RF design: requirements (capacity, coverage, quality) → system → topology → interference → frequencies and equipment → simulate before implementing.

**Rules applicable to a software product**
- Size capacity with `usuarios × ancho de banda por usuario` in the worst case and document the calculation.
- Measure traffic intensity (requests or packets per second) with continuous monitoring; use it for dimensioning and, where applicable, for usage-based billing.
- Define QoS with measurable target metrics: latency, jitter, loss, availability.
- Prioritize real-time traffic (voice, video calls) over deferrable traffic.
- Segment by area/group with room to grow (e.g. /24 = 254 hosts).
- Simulate or test the load before implementing.
- Convert units explicitly (bits vs bytes, factor 8) in calculations and in the UI.

**Suggested artifacts**
- Aggregate traffic calculation and subnet table per area.
- QoS metrics table with targets.

## 04 - PCM: sampling, quantization and encoding

**Key concepts**
- Stages: sampling → quantization → encoding → transmission/storage → reconstruction.
- Nyquist-Shannon `fs ≥ 2·fmax`; levels `2^n`; rate `R = fs × n`; voice: 8 000 × 8 = 64 kbps; 12 bits → 4 096 levels, 96 kbps.
- Variants: PCM (full value), DPCM (differences), Delta (1 bit, large-step error), Sigma-Delta (1 bit at high frequency with filtering).
- Applications: telephony, radio broadcasting, digital TV (PCM audio + MPEG video), CD/DVD, medicine.

**Rules applicable to a software product**
- If the product captures audio or signals, sample at `fs ≥ 2·fmax`.
- Calculate and document the bit rate `R = fs × n` to estimate storage and bandwidth.
- Choose the resolution (bits per sample) balancing resolution against data volume.

**Suggested artifacts**
- Calculation of minimum fs, levels and bit rate.

## 05 - ATM: cell switching

**Key concepts**
- Fixed-length cells sent asynchronously; data, voice and video with predictable QoS.
- Cell 53 bytes = 5 header + 48 payload; overhead 5/53 ≈ 9,4 %; header with VPI + VCI + control.
- 53 bytes: compromise between 64 (United States) and 32 (Europe); acceptable delay in telephony 24 ms.
- VPI = virtual path, VCI = virtual circuit; switches with switching tables.
- 155–622 Mbps; typical switch 16–32 nodes; components: switch, NIC, ANIC controller, management server; today replaced by Ethernet and MPLS.

**Rules applicable to a software product**
- Use fixed, small-size units for latency-sensitive traffic so it does not wait behind large loads.
- Calculate the header overhead (header / total size) of the protocol messages.

**Suggested artifacts**
- Payload, header and total calculation for N cells (e.g. 1 000 → 48 000 / 5 000 / 53 000 bytes).

## 06 - Frame Relay: virtual circuits and DLCI

**Key concepts**
- Packet switching with variable-length frames; connects LANs over a WAN cost-effectively without a dedicated physical circuit.
- Virtual circuit: logical connection between two DTEs, shared bandwidth; DLCI identifies the VC at each hop, in the address field, with local significance.
- PVC: preconfigured, IDLE and DATA TRANSFER states. SVC: dynamic, CALL SETUP, DATA TRANSFER, IDLE, CALL TERMINATION.
- Frame: flag 7E (01111110) + address (DLCI) + data + FCS (checksum) + flag 7E.
- vs ATM: variable frame vs fixed cell; DLCI vs VPI/VCI; variable vs predictable delay.

**Rules applicable to a software product**
- Model connections/sessions as an explicit state machine (setup, transfer, idle, termination).
- Include a checksum in every message and delimit it unambiguously.
- Use preconfigured (permanent) connections for fixed links and dynamic ones for on-demand links.

**Suggested artifacts**
- PVC/SVC state diagram; frame structure diagram.

## 07 - PDH and the T1-E1 carriers

**Key concepts**
- PDH plesiochronous ("almost synchronous"), TDM, 125 µs frames (8 000 frames/s); 1960s, replaced by SDH from the 1990s.
- DS0 = 64 kbps = 8 000 × 8. T1 = 24 × 64 + 8 = 1 544 kbps (193-bit frame). E1 = 32 × 64 = 2 048 kbps (30 voice + 2 signaling/synchronization; 256-bit frame).
- American hierarchy: 1,544 → 6,312 → 44,736 → 274,176 Mbps; European: 2,048 → 8 → 34 → 139 Mbps.
- Problems: jitter, attenuation (repeaters), nearly equal clocks, less capacity. Advantages: reuses infrastructure, robust.
- E.g.: 120 channels ÷ 30 = 4 E1.

**Rules applicable to a software product**
- Calculate the number of capacity units needed with `demanda ÷ capacidad por unidad`, rounding up.
- Evaluate reusing existing infrastructure against the cost of migrating.

**Suggested artifacts**
- Hierarchy table and calculation of required carriers.

## 08 - SDH: synchronous digital hierarchy

**Key concepts**
- Synchronous optical transmission with a single clock source; synchronized TDM; compatible with PDH.
- STM-1 155 Mbps (155,52), STM-4 622 Mbps, STM-16 2,5 Gbps, STM-64 10 Gbps.
- Compared with PDH: more capacity, lower error rate, dynamic configuration (adding and removing nodes without interruption), backup, fault management and real-time supervision.
- Layers: physical → transport → services; containers → virtual containers → multiplexing → line.
- Uses: voice, data, cloud, 3G/4G backhaul, access. E.g.: 4 × 100 = 400 Mbps → STM-4; 20 × 100 = 2 000 Mbps → STM-16.

**Rules applicable to a software product**
- Synchronize all nodes with a single clock source.
- Allow adding or removing nodes without interrupting service.
- Include backup mechanisms, fault management and real-time supervision.
- Choose the lowest capacity level that exceeds the calculated aggregate demand.

**Suggested artifacts**
- Aggregate demand calculation and STM level selection.

## 09 - DWDM: dense wavelength division multiplexing

**Key concepts**
- Above 10 Gbps (STM-64) the fiber distorts the pulses; instead of speeding up one channel, several lambdas are sent over the same fiber.
- 1530–1625 nm; 80–96 channels; spacing 0,8–0,4 nm; up to 100 Gbps per channel; `capacidad = canales × velocidad por canal` (40 × 100 Gbps = 4 Tbps; 8 Tbps → 80 channels ≤ 96).
- Link: lasers → multiplexer → amplifier → demultiplexer → receiver; optical amplification EDFA, SOA, Raman.
- Network management: measures quality and power per channel and adjusts.
- Uses: trunks, data center interconnection, HD/UHD video, LIGO.

**Rules applicable to a software product**
- Scale horizontally with independent parallel channels instead of speeding up a single one.
- Calculate `capacidad = canales × capacidad por canal` and verify that demand fits within the maximum number of channels.
- Monitor quality per channel and adjust individually.

**Suggested artifacts**
- DWDM link diagram; calculation of required channels.

## 10 - 1G and 2G: GSM, GPRS and EDGE

**Key concepts**
- 1G analog, voice only, no security. 2G GSM digital (since 1990): voice, SMS, 14,4 kbps data, encryption, roaming.
- GSM: TDMA (+ FDMA), 200 kHz per carrier, 8 users per carrier, 900/1800 MHz (850/1900 in the Americas), SIM, GMSK.
- Registers: HLR (subscribers), VLR (temporary per MSC), EIR (terminals; blocks stolen ones), AuC (security; only in AuC and SIM).
- GPRS (2.5G) packets 56–114 kbps, ~30 SMS/min vs 6–10 GSM; EDGE (2.75G) bridge to 3G.
- Handoff (cell to cell, same network) vs handover (between technologies or operators, decided by signal, load and QoS).
- E.g.: 10 carriers → 80 users, 2 MHz.

**Rules applicable to a software product**
- Keep a device registry and block access for devices reported stolen (like the EIR).
- Store security parameters only on the authentication server and on the user's device.
- Separate the master user registry (permanent) from the temporary session/location registry.
- Transfer sessions between nodes without noticeable interruption for the user.

**Suggested artifacts**
- HLR/VLR/EIR/AuC registry table; calculation of concurrent users and bandwidth.

## 11 - 3G UMTS: architecture and HSPA

**Key concepts**
- UMTS (3GPP), WCDMA, up to 2 Mbps; HSDPA up to 14 Mbps; HSPA+ up to 21 Mbps; authentication and encryption.
- Architecture: UE → Node B → RNC → core (MSC; SGSN; GGSN). UTRAN = Node B + RNC; CS and PS domains.
- GGSN: gateway to the Internet and IP assignment; SGSN: packets, mobility, authentication; RNC: access, handover, resources.
- Interfaces: Uu (WCDMA), Iub (NBAP, ALCAP), Iur (RNSAP, soft handover; without it only hard handover), Iu (RANAP); access transport over ATM.
- E.g.: 28 MB × 8 = 224 Mbit ÷ 2 Mbps = 112 s.

**Rules applicable to a software product**
- Define each interface between components with an explicit name and protocol.
- Allow direct communication between peer controllers to transfer sessions without interruption (soft handover).
- Calculate transfer times with `tamaño (MB) × 8 ÷ velocidad (Mbps)` to set UX expectations.

**Suggested artifacts**
- UE → Node B → RNC → core architecture diagram with interfaces.
- Download time calculation.

## 12 - 4G LTE: OFDMA, MIMO and the EPC core

**Key concepts**
- 4G according to ITU: 100 Mbps while moving, 1 Gbps at rest; IP-based LTE; 5–100 Mbps downlink, 2–50 Mbps uplink.
- OFDMA (orthogonal subcarriers), MIMO (multiple antennas), advanced QAM → spectral efficiency, lower latency.
- EPC: MME (control plane, mobility, authentication; selects SGW and PGW), SGW (routes user packets), PGW (exit to external networks, assigns IP), HSS (centralized HLR + AuC), PCRF (policies, charging, QoS).
- SIP-based IMS; VoLTE; P-CSCF, I-CSCF, S-CSCF; SBC controls signaling with external networks.
- Uses: streaming, IoT/M2M, remote monitoring, predictive maintenance; 5G successor.

**Rules applicable to a software product**
- Separate the control plane (signaling, authentication) from the data plane (content routing).
- Centralize identity and authentication in a single subscriber service.
- Implement policies, charging and QoS in a dedicated component.
- Control signaling with external systems in a border component (like the SBC).

**Suggested artifacts**
- UE → eNodeB → EPC → external networks architecture diagram.
- Responsibility table by component.

## Application to the MVP
The course covers telecommunications infrastructure; it applies to the MVP in dimensioning, QoS and architecture principles, not in implementing operator protocols.
1. Define QoS/SLA with measurable target metrics: latency, jitter, loss, availability (video 03).
2. Apply AAA (authentication, authorization, accounting) at the entry point (video 02).
3. Encrypt data in transit (presentation layer, video 01).
4. Size with `usuarios × ancho de banda por usuario` in the worst case and calculate oversubscription (videos 02–03).
5. Continuously monitor traffic intensity (req/s, bps) and use it for dimensioning and usage-based billing (video 03).
6. Separate the control plane and the data plane; centralize identity in a single service (video 12).
7. Design the core as redundant, without business logic, and with fault management and real-time supervision (videos 02, 08).
8. Model sessions as an explicit state machine and add a checksum to messages (video 06).
9. Keep a device registry with blocking of stolen devices (video 10).
10. Test or simulate the load before deploying (video 03).
