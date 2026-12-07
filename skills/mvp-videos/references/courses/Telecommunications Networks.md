# Telecommunications Networks

Videos: 12. Name in the specs: Telecommunications Networks.

## 01 - Fundamentals- telecommunications, organizations and OSI - TCP-IP models
*Spec:* `specs/Telecommunications Networks - 01 - Fundamentals- telecommunications, organizations and OSI - TCP-IP models.json` · Source: class slides

### Fundamentals: ==OSI== and TCP/IP
*Telecommunications · organisms · layers*
<sub>Telecommunications Networks · Topic 1</sub>
> Narration: Review of telecommunications networks. Topic one: foundations, organisms and the O S I and TCP I P models. Then, three exam-type questions and an applied case.

### What are telecommunications?
- Branch of technology that studies the **transmission of information**: voice, image, data
- Uses **cables**, **electromagnetic waves**, **infrared**, satellites
- A **network** = **hardware** (physical part) + **software** (logical part)
- The device stores information with **binary code** or **ASCII**
> Narration: Telecommunications is the branch of technology that studies the transmission of information: voice, image and data. They use cables, electromagnetic waves, infrared and satellites. A network is hardware, the physical part, plus software, the logical part. And the computers store the information with binary code or A S C I I.

### Organizations that regulate and standardize
| Bodysuit | What are you doing |
|---|---|
| **ITU** | International Telecommunication Union |
| **ISO** | International standardization (**OSI** model) |
| **IEEE** | Standards such as Ethernet and WLAN |
| **IETF** | Internet Protocols (RFC) |
| **ICANN / IANA** | Internet Assigned Names and Numbers |
| **ANSI · EIA/TIA** | US and wiring standards |
| **ARIN · ISOC** | Address registration · Internet Society |

*Note:* They are requested in the exam by acronym and function
> Narration: The main organizations. The I T U, International Telecommunications Union. The I S O, international standardization, creator of the O S I model. The I triple E, which defines Ethernet and wireless networks. The I E T F, Internet protocols. ICANN and IANA, assigned names and numbers. ANSI, EIA and TIA, United States and wiring standards. And ARIN and ISOC: the address registry and the Internet Society.

### OSI model: layers 1 to 4
| layer | unit | Key function |
|---|---|---|
| **1 Physics** | **Bits** | Medium, voltages, connectors **RJ45, V.35, RS232** |
| **2 Enlace** | **Tramas** | Media access, **MAC** addresses, detect errors |
| **3 Red** | **Paquetes** | **Routes** and logical addresses (**IP**), congestion |
| **4 Transporte** | **Segmentos** | End-to-end delivery, **relay**, order |

*Note:* Critical aspect of the physical layer: signal quality
> Narration: Layer one, physical, transmits bits over the medium: voltages, coding, and connectors such as R J forty-five, V thirty-five, and R S two hundred and thirty-two. Layer two, link, handles frames, media access, and M A C addresses, and detects errors. Layer three, network, establishes routes with logical addresses, such as IP, and controls congestion. And layer four, transportation, segments, ensures delivery, relays what was lost, and sorts.

### OSI model: layers 5 to 7
| layer | Key function | Examples |
|---|---|---|
| **5 Session** | **Establishes, controls and terminates** connections | Connection Oriented or Not Connection Oriented |
| **6 Presentation** | **Encoding, compression and encryption** | Representation formats |
| **7 Application** | **Services** that the user uses | Mail, file transfer, virtual terminal |

*Note:* Bottom-up mnemonics: Physics, Link, Network, Transport, Session, Presentation, Application
> Narration: Layer five, session, establishes, controls, and terminates connections, connection-oriented or non-connection-oriented. Layer six, presentation, does encoding, compression and encryption. And layer seven, application, offers the services that the user uses, such as mail, file transfer, and virtual terminal.

### TCP/IP vs OSI
**Application → Transportation → Internet → Network access**
- **Application**: OSI 5, 6 and 7
- **Transportation**: OSI 4: TCP and UDP
- **Internet**: OSI 3: IP
- **Network access**: OSI 1 and 2
*TCP/IP has 4 layers; OSI has 7. Both use layers and encapsulate data*
> Narration: TCP I P has four layers and O S I has seven. The TCP I P application layer groups together layers five, six and seven of O S I. Transport corresponds to layer four, with TCP and UDP. Internet corresponds to layer three, with I P. And network access groups layers one and two. Both use layers and encapsulate data.

### Quiz: Which OSI layer uses MAC addresses and handles frames?
- a) physics
- b) data link
- c) Grid
- d) Transportation
**Correct: b** — Link: frames, MAC and media access control.

### Quiz: The transport layer data unit is:
- a) Bit
- b) Package
- c) Plot
- d) Segment
**Correct: d** — Transport works with segments.

### Quiz: What organization created the OSI reference model?
- a) ISO
- b) IEEE
- c) IETF
- d) ARIN
**Correct: a** — OSI comes from ISO.

### Case study
**Prompt:** A user sends an email from their laptop (Wi-Fi) to a remote server. Describes what each OSI layer does. (1) Layer 7 and 6. (2) Layer 5 and 4. (3) Layer 3 and 2. (4) Layer 1. ==Solve.==
**Solution:**
- (1) **Application:** the mail program; **Presentation:** encodes, compresses and **encrypts** the message
- (2) **Session:** opens the connection; **Transportation:** divides it into **segments** and ensures delivery
- (3) **Network:** put source and destination **IP** and choose the route; **Link:** build **plots** with **MAC**
- (4) **Physics:** converts frames into radio (Wi-Fi) **bits/signal**

### Exam summary
- **Telecommunications:** voice, image and data transmission; network = hardware + software
- **Organizations:** ITU, ISO, IEEE, IETF, ICANN, IANA, ANSI, EIA/TIA, ARIN, ISOC
- **OSI:** Physical (bits), Link (frames/MAC), Network (packets/IP), Transport (segments), Session, Presentation, Application
- **TCP/IP:** 4 layers ↔ OSI 7 layers
> Narration: To take the exam. Telecommunications is the transmission of voice, image and data; The network is hardware plus software. Know the organizations: I T U, I S O, I triple E, I E T F, ICANN, IANA, ANSI, EIA and TIA, ARIN and ISOC. O S I has physics with bits, link with frames and M A C, network with packets and IP, transport with segments, session, presentation and application. And TCP I P has four layers that correspond to the seven of O S I.

## 02 - Hierarchical design of networks and equipment types
*Spec:* `specs/Telecommunications Networks - 02 - Hierarchical design of networks and equipment types.json` · Source: class slides

### ==hierarchical== design of networks and types of equipment
*Access · distribution · core · stackable · chassis · oversubscription*
<sub>Telecommunications Networks · Topic 2</sub>
> Narration: Review of telecommunications networks. Topic two: hierarchical design of networks and types of equipment. Then, three exam-type questions and an applied case.

### Topologies and design factors
- Topologies: **bus, star, ring, mesh**
- Factors: **interference**, **collisions**, **bandwidth**
- Also: **number of routes**, **redundancy**, **overload**, **scalability**
- The key question: **what capacity is needed at each network level?**
> Narration: The topologies are bus, star, ring and mesh. Design factors are interference, collisions, bandwidth, number of paths, redundancy, overhead, and scalability. The key question is what capacity is needed at each network level.

### Three-layer hierarchical model
| layer | Purpose | Features |
|---|---|---|
| **Acceso** | **Entry** of stations and servers to the network | Access control, **AAA**, filtering, **WLAN** |
| **Distribution** | **Border** between access and core | **Policies**, **broadcast** domains**, packet manipulation |
| **Core** | **High speed backbone** | **Highly available and redundant**; **does not manipulate traffic** |

*Note:* AAA = authentication, authorization and accounting
> Narration: The hierarchical model has three layers. The access layer is the entrance of stations and servers to the network; controls access, does authentication, authorization and accounting, filters traffic and covers wireless networks. The distribution layer is the boundary between access and core; applies policies, segments broadcast domains and manipulates packets. And the core, or core, is the high-speed backbone; it must be highly available and redundant, and does not manipulate traffic.

### Types of equipment
| guy | How is | Ideal use |
|---|---|---|
| **Standalone** | **independent** management; connects through **uplink ports** | **small** networks |
| **Stackable (apilable)** | **Stacks** with special cable; **a single management IP** | **High density** port access |
| **Chasis** | **Modular**: cards on a **backplane** | **Core** and large network distribution |

*Note:* Stackable: more equipment = more capacity · Chassis: scales by changing modules
> Narration: A standalone device has independent management and is connected through uplink ports; It works in small networks. A stackable or stackable is joined with a stacking wire and managed with a single I P; It is ideal for high port density access. And a chassis computer is modular: cards on a backplane; It is associated with the core and distribution of large networks. In the stackable you scale by adding equipment; on the chassis, changing modules.

### Oversubscription
- concept: `total possible capacity of access ports ÷ uplink capacity` — Relate what is available to what could be needed in the worst case
- Example: `24 ports × 1 Gbps = 24 Gbps over a 10 Gbps uplink → 2.4 : 1`
- Interpretation: `higher ratio → more risk of peak-hour congestion`
> Narration: Oversubscription relates the total possible capacity of the access ports to the uplink capacity. For example, twenty-four one-gigabit ports add up to twenty-four gigabits over an uplink of ten: a ratio of two point four to one. The higher the ratio, the greater the risk of congestion during peak hours.

### Steps to size a network
1. **1. Capacity requirements** — Users, devices, bandwidth and QoS
2. **2. Network type** — LAN, WAN or PAN
3. **3.Topology** — How devices are connected
4. **4. Equipment** — Switches, routers, firewall according to capacity
5. **5. Configure and test**
6. **6. Monitor and manage**
> Narration: Steps to size a network. One: identify capacity requirements, with users, devices, bandwidth and quality of service. Two: choose the type of network, L A N, W A N or P A N. Three: design the topology. Four: select the equipment, such as switches, routers and firewall. Five: configure and test. And six: monitor and manage.

### Quiz: Which layer of the hierarchical model is the high-speed backbone and does not handle traffic?
- a) Access
- b) Distribution
- c) Core
- d) Application
**Correct: c** — The core only transports at high speed, with redundancy.

### Quiz: A stackable device is characterized by:
- a) Be made up of cards on a backplane
- b) Manage yourself with a single IP even if there are several computers
- c) Be exclusive to the core
- d) Not having uplink ports
**Correct: b** — The stack is managed as a single logical unit.

### Quiz: At what layer is access controlled, authentication and wireless networks considered?
- a) Access
- b) Core
- c) Distribution
- d) Transportation
**Correct: a** — Access is the entry of users and devices into the network.

### Case study
**Prompt:** A building has 100 users: 10 high bandwidth, 50 moderate, and 40 low. A 48-port 1 Gbps access switch has 10 Gbps uplink. (1) What kind of equipment for access? (2) What is the oversubscription? (3) Which layer carries broadcast policies and domains? (4) What equipment for core? ==Solve.==
**Solution:**
- (1) **Stackable**: high port density, **single IP** management
- (2) **48 × 1 = 48 Gbps** over **10 Gbps** → **4.8 : 1**
- (3) The **distribution** layer
- (4) **chassis**, **modular** and **redundant** equipment

### Exam summary
- **Three layers:** access, distribution, core
- **Access:** input and control · **Distribution:** policies and broadcast · **Core:** high speed, without manipulating traffic
- **Standalone, stackable (single IP), chassis (modular, backplane)**
- **Oversubscription** = port capacity ÷ uplink capacity
> Narration: To take the exam. The model has three layers: access, distribution and core. Access is entry and control; distribution applies policies and segments broadcast; The core is high speed and does not manipulate traffic. The equipment is standalone, stackable with a single IP, and chassis, modular with backplane. And the oversubscription is the capacity of the ports divided by the capacity of the uplink.

## 03 - Sizing, traffic intensity and grade of service (QoS)
*Spec:* `specs/Telecommunications Networks - 03 - Sizing, traffic intensity and grade of service (QoS).json` · Source: class slides

### Sizing, ==traffic== and QoS
*Traffic intensity · grade of service · RF design*
<sub>Telecommunications Networks · Topic 3</sub>
> Narration: Review of telecommunications networks. Topic three: sizing, traffic intensity and grade of service, or Q or S. Then, three exam-type questions and an applied case.

### Traffic intensity
- Measures the **amount of traffic** passing through the network at a given time
- Units: **bps**, **Bps** (bytes per second) and **pps** (packets per second)
- It is measured with **traffic analyzers**, **monitoring software** or **equipment statistics** (routers and switches)
- Uses: **sizing**, **optimizing**, **billing for usage** and **congestion control**
> Narration: Traffic intensity measures the amount of traffic passing through the network at any given time. It is expressed in bits per second, bytes per second or packets per second. It is measured with traffic analyzers, monitoring software or router and switch statistics. And it serves to size, optimize, bill per use and control congestion.

### Traffic and capacity measurements
- Added traffic: `traffic = users × bandwidth per user` — Basis for sizing links
- Useful conversion: `1 Byte = 8 bits  →  100 Mbps = 12,5 MBps`
- Telephone traffic (Erlang): `A = λ × h` — λ = calls per hour · h = average duration (in hours)
> Narration: Aggregate traffic is users per bandwidth per user; It is the basis for sizing links. Remember that one byte is eight bits, so one hundred megabits per second is twelve point five megabytes per second. And in telephony, traffic in erlangs is A equal to lambda per h: calls per hour times average duration in hours.

### Sizing a network (class example)
1. **1. Capacity requirements** — 100 PCs; minimum 100 Mbps per device
2. **2. Network type** — LAN: few computers in one location
3. **3.Topology** — Star with a central switch
4. **4. Equipment** — 1 Gbps layer 3 switch, router and firewall
5. **5. Addressing** — One subnet per area starting at 168.90.5.0
6. **6. Test and monitor**
> Narration: Class example: one hundred computers. First, requirements: at least one hundred megabits per computer. Second, it is an L A N. Third, star topology with a central switch. Fourth, a one gigabit layer three switch, a router and a firewall. Fifth, addressing: one subnet per area starting at one hundred sixty-eight point ninety point five point zero. And sixth, test and monitor.

### Subnets by area
| Area | Teams | Subnet |
|---|---|---|
| **Engineering** | 30 | 168.90.5.0/24 |
| **Ventas** | 40 | 168.90.6.0/24 |
| **Human resources** | 30 | 168.90.7.0/24 |

*Note:* Each /24 supports 254 hosts – plenty of room to grow
> Narration: One subnet per area. Engineering, thirty computers, subnet one hundred sixty-eight point ninety point five point zero slash twenty-four. Sales, forty teams, point six. And human resources, thirty teams, point seven. Each twenty-four bar supports two hundred and fifty-four teams, so there is plenty of room to grow.

### Grade of Service (QoS)
**What is**
- **Quality of the service** that the user receives
- How **bandwidth, response time, availability, reliability and security** are applied
- **Prioritizes** voice and data in **real time**
**Requirements for voice (VoIP)**
- **Latencia baja**
- **Poco jitter**
- **Minimal packet loss**
- **Sufficient bandwidth** and **congestion control**
> Narration: The grade of service, Q or S, is the quality of the service that the user receives. Indicates how bandwidth, response time, availability, reliability and security are applied, and prioritizes voice and data in real time. For voice over IP, low latency, little jitter, minimal packet loss, sufficient bandwidth and congestion control are required.

### Radio Frequency (RF) Preliminary Design
1. **1. Requirements: capacity, coverage and quality**
2. **2. Choose the RF system**
3. **3. Topology: base stations, repeaters and accesses**
4. **4.Analyze interference**
5. **5. Plan frequencies and select equipment**
6. **6. Simulate before implementing**
> Narration: Preliminary radio frequency design. One: capacity, coverage and quality requirements. Two: choose the RF system. Three: defines the topology, with base stations, repeaters and access points. Four: analyze the interference. Five: plan frequencies and select equipment. And six: simulate before implementing.

### Quiz: One use of traffic intensity measurement is:
- a) Encrypt messages
- b) Bill for current network usage
- c) Assign MAC addresses
- d) Compile programs
**Correct: b** — It also serves to size, optimize and control congestion.

### Quiz: What is NOT a QoS requirement for voice over IP?
- a) Low latency
- b) Low packet loss
- c) little jitter
- d) High latency to save bandwidth
**Correct: d** — Voice demands low latency; High latency degrades conversation.

### Quiz: In preliminary RF design, analyzing “other wireless networks or devices” corresponds to:
- a) Plan frequencies
- b) Select teams
- c) Interference analysis
- d) Simulation
**Correct: c** — Its impact on the network is evaluated.

### Case study
**Prompt:** An office has 100 PCs that need 100 Mbps each, divided into 30, 40 and 30 per area. (1) Maximum aggregate traffic if all transmit at the same time. (2) How many /24 subnets and what advantage does it give? (3) What QoS metrics to monitor for video calls? (4) How to measure traffic intensity? ==Solve.==
**Solution:**
- (1) **100 × 100 Mbps = 10,000 Mbps = 10 Gbps** worst case
- (2) **3 /24 subnets**: organizes the network and makes it easier to **identify devices by area**
- (3) **Latency, jitter, packet loss and bandwidth**
- (4) **Traffic analyzers**, **monitoring software** or **statistics** of routers and switches

### Exam summary
- **Traffic intensity:** bps, Bps, pps; serves to size, optimize, bill and control
- **Size:** requirements → network type → topology → equipment → test → monitor
- **QoS:** bandwidth, latency, availability, reliability; voice priority
- **RF design:** requirements, system, topology, interference, frequencies, simulation
> Narration: To take the exam. Traffic intensity is measured in bits, bytes or packets per second, and is used for sizing, optimization, billing and control. Sizing is requirements, network type, topology, equipment, testing and monitoring. Q or S are bandwidth, latency, availability and reliability, with priority to voice. And R F design covers requirements, system, topology, interference, frequencies and simulation.

## 04 - PCM- sampling, quantization and coding
*Spec:* `specs/Telecommunications Networks - 04 - PCM- sampling, quantization and coding.json` · Source: class slides

### ==PCM==: sampling, quantization and coding
*Nyquist · levels · 64 kbps · DPCM · Delta · Sigma-Delta*
<sub>Telecommunications Networks · Topic 4</sub>
> Narration: Review of telecommunications networks. Topic four: P C M, pulse code modulation. Sampling, quantization and coding. Then, three exam-type questions and an applied case.

### What is PCM?
- **Pulse Code Modulation**: transmits audio **digitally**
- Converts the **analog** signal into a **digital number sequence**
- It is the **traditional** way to convert analog audio to digital
- Used in **telephony, radio broadcasting, digital TV, CD/DVD and medicine**
> Narration: P C M means pulse code modulation. Transmits audio digitally: converts the analog signal into a sequence of digital numbers. It is the traditional way of converting analog audio to digital, and is used in telephony, broadcasting, digital television, C D and D V D, and medicine.

### PCM stages
**Sampling → Quantize → Encode → Send → Recover**
- **Sampling**: Regular samples
- **Quantize**: Assign a level
- **Encode**: binary word
- **Send**: Channel or disk
- **Recover**: Decode
*Stages: sampling, quantization, encoding, transmission and reconstruction. The receiver does the reverse process*
> Narration: The stages of P C M are: sampling, which takes samples at regular intervals; quantization, which assigns a level of amplitude; encoding, which generates a binary word of fixed length; transmission or storage; and reconstruction, where the receiver decodes and interpolates back to the analog signal.

### Sampling and bitrate
- Nyquist-Shannon theorem: `fs ≥ 2 · fmax` — The sampling rate must be at least twice the maximum frequency
- Quantization levels: `niveles = 2^n` — n = bits per sample; more bits = more resolution, more data
- Bit rate: `R = fs × n` — Voice: 8,000 samples/s × 8 bits = 64 kbps
> Narration: Nyquist-Shannon theorem: The sampling frequency must be greater than or equal to twice the maximum frequency. The quantization levels are two to n, with n bits per sample: more bits give more resolution, but more data. And the bit rate is fs times n. In speech: eight thousand samples per second times eight bits is sixty-four kilobits per second.

### PCM Variants
| Variant | What it transmits | Features |
|---|---|---|
| **PCM** | The **full value** of each sample | Fixed word, p. e.g. 8 bits |
| **DPCM** | The **difference** between successive samples | **Less information** and less sensitive to noise |
| **Delta Modulation (DM)** | Only the **change** compared to the previous sample (**1 bit**) | You may suffer **big jump error** |
| **Sigma-Delta (Σ-Δ)** | **1 bit** at **high frequency**, then filtered | Digital audio, digital TV, Internet audio |

*Note:* More compression per sample = fewer bits to send
> Narration: P C M transmits the full value of each sample, in a fixed word. D P C M conveys the difference between successive samples: less information and less sensitivity to noise. Delta modulation transmits only the change from the previous sample, with one bit, and may suffer from large jump error. And Sigma Delta uses one bit at high frequency and then filters; It is used in digital audio, digital television, and Internet audio.

### PCM applications
**Communications**
- **Telephony:** digitizes the voice (**64 kbps**)
- **Broadcasting:** digital signal via satellite or terrestrial network
- **Digital television:** audio **PCM** + video **MPEG**
**Storage and health**
- **Audio recording:** CD, DVD, hard drives
- **Film and music:** analog audio in digital media
- **Medicine:** signs of heart and brain activity
> Narration: In communications: telephony, which digitizes voice at sixty-four kilobits; broadcasting, via satellite or terrestrial network; and digital television, with P C M audio and M P E G video. In storage and health: recording to C D, D V D and hard drives; cinema and music; and medicine, for signals of cardiac and brain activity.

### Quiz: According to Nyquist-Shannon, for a 4 kHz signal the minimum frequency sampling is:
- a) 2kHz
- b) 4kHz
- c) 8kHz
- d) 16kHz
**Correct: c** — fs ≥ 2 × fmax = 2 × 4 kHz = 8 kHz.

### Quiz: Which variant of PCM conveys the difference between successive samples?
- a) DPCM
- b) conventional PCM
- c) Sigma-Delta
- d) None
**Correct: a** — DPCM sends differences, reducing the information transmitted.

### Quiz: With n = 8 bits per sample, how many levels of quantization are there?
- a) 64
- b) 128
- c) 512
- d) 256
**Correct: d** — 2^8 = 256 niveles.

### Case study
**Prompt:** Telephone voice is digitized with fmax = 4 kHz and 8 bits per sample. (1) Minimum sampling rate? (2) How many levels of quantization? (3) Bit rate? (4) If you go to 12 bits, what changes? ==Solve.==
**Solution:**
- (1) **fs ≥ 2 × 4 kHz = 8 kHz** (8,000 samples/s)
- (2) **2^8 = 256 niveles**
- (3) **8 000 × 8 = 64 000 bps = 64 kbps**
- (4) **2^12 = 4096 levels**: more resolution, but **8000 × 12 = 96 kbps** (more data)

### Exam summary
- **PCM:** sampling → quantization → encoding → transmission → reconstruction
- **Nyquist:** fs ≥ 2·fmax · **levels = 2^n** · **R = fs × n**
- **Voice:** 8 kHz × 8 bits = **64 kbps**
- **Variants:** DPCM (differences), Delta (1 bit), Sigma-Delta (1 bit at high frequency)
> Narration: To take the exam. P C M is sampling, quantization, encoding, transmission and reconstruction. Nyquist: fs greater than or equal to two times fmax; the levels are two to n; and the rate is fs times n. In voice: eight kilohertz times eight bits, sixty-four kilobits. And the variants are D P C M, with differences; delta, with one bit; and Sigma Delta, with one bit at high frequency.

## 05 - ATM- cell switching
*Spec:* `specs/Telecommunications Networks - 05 - ATM- cell switching.json` · Source: class slides

### ==ATM==: cell switching
*53-byte cell VPI and VCI QoS 155–622 Mbps*
<sub>Telecommunications Networks · Topic 5</sub>
> Narration: Review of telecommunications networks. Topic five: A T M, asynchronous transfer mode, and cell switching. Then, three exam-type questions and an applied case.

### What is ATM?
- **Asynchronous Transfer Mode**: **packet switching** technology
- Splits data into **cells** of **fixed length** and sends them **independently and asynchronously**
- Transmits **data, voice and video** with predictable **quality of service**
- Combines the best of **packet networks** and **circuit switched networks**
> Narration: ATM means asynchronous transfer mode. It is a packet switching technology that divides data into fixed length cells and sends them independently and asynchronously. It transmits data, voice and video with predictable quality of service, combining the best of packet networks and circuit-switched networks.

### The ATM cell
- cell size: `53 bytes = 5 (header) + 48 (payload)` — fixed length
- What does the header have?: `VPI + VCI + control` — They determine the routing between nodes
- Header percentage: `5 / 53 ≈ 9,4 %` — Cost of using small cells
> Narration: The A T M cell measures fifty-three bytes: five header plus forty-eight payload. The header carries the V P I, the V C I and control data, which determines the routing between nodes. And the header is five in fifty-three, about nine point four percent: the cost of using small cells.

### Why 53 bytes?
**The problem**
- Before: **frames of different sizes**: **unpredictable** traffic
- Voice and video (**small packets**) mixed with data (**large packets**) generate **unacceptable delays**
- Solution: **cell-based networks**
**The commitment**
- **USA US** proposed **64 bytes**; **Europe**, **32**
- Acceptable delay in telephony: **24 ms**
- Average: **48 bytes** of user **+ 5** of header
> Narration: The problem: before the frames had different sizes and the traffic was unpredictable. Mixing small voice and video packets with large data packets created unacceptable delays. The solution: cell-based networks. The compromise: the United States proposed sixty-four bytes and Europe thirty-two. The acceptable delay in telephony is twenty-four milliseconds. A middle ground was agreed upon: forty-eight user bytes plus five header bytes.

### Virtual circuits and roads
| Identifier | Means | function |
|---|---|---|
| **VPI** | Virtual Path Identifier | Identifies the **virtual path** (group of circuits) |
| **VCI** | Virtual Channel Identifier | Identify the **virtual circuit** within the path |

*Note:* Switches use switching tables with VPI/VCI to route each cell
> Narration: The V P I identifies the virtual path, a group of circuits. The V C I identifies the virtual circuit within the path. Switches use switching tables with V P I and V C I to route each cell.

### How an ATM network works
**LAN source → ATM switch → ATM Network → Destination switch**
- **LAN source**: Data per digital line
- **ATM switch**: Fiber optic cells
- **ATM Network**: Interconnected switches
- **Destination switch**: Delivery to the LAN
*Point-to-point access · 155 to 622 Mbps · a typical switch connects 16 to 32 nodes*
> Narration: The data leaves the source L A N via a digital line to an ATM switch, which sends it in cells via fiber optics. They traverse the network of interconnected switches and reach the destination switch, which delivers them to the L A N. Access is point-to-point, the speed ranges from one hundred fifty-five to six hundred twenty-two megabits, and a typical switch connects sixteen to thirty-two nodes.

### Components and applications
| components | function |
|---|---|
| **Switch ATM** | Route the cells; multiple simultaneous connections |
| **NIC ATM** | Convert data to cells on the final computer |
| **Controlador ANIC** | Software that controls the flow between the equipment and the switch |
| **Management Server** | Monitor and manage the network |

*Note:* Applications: WAN, Internet access, video on demand, telephony, data. Today largely replaced by Ethernet and MPLS
> Narration: The A T M switch routes cells and handles multiple connections. The A T M network card converts data into cells at the end equipment. The A N I C controller is the software that controls the flow between the equipment and the switch. And management servers monitor and manage the network. It is used in wide area networks, Internet access, video on demand, telephony and data, although today it has been largely replaced by Ethernet and M P L S.

### Quiz: What is the size of an ATM cell?
- a) 32 bytes
- b) 48 bytes
- c) 64 bytes
- d) 53 bytes
**Correct: d** — 53 bytes: 5 header and 48 payload.

### Quiz: In ATM, routing between nodes is determined by:
- a) VPI and VCI
- b) MAC Addresses
- c) TCP ports
- d) Subnet masks
**Correct: a** — The VPI and VCI identifiers go in the header of each cell.

### Quiz: Why were small, fixed-size cells chosen?
- a) To use more header
- b) So that voice and video do not suffer delays due to large packets
- c) To remove switches
- d) Because Europe demanded it without an agreement
**Correct: b** — Small, fixed cells make traffic predictable.

### Case study
**Prompt:** An ATM link transmits 1,000 cells. (1) How many bytes of payload are sent? (2) How many header bytes? (3) What is the total transmitted? (4) What advantage does fixed length give to voice? ==Solve.==
**Solution:**
- (1) **1,000 × 48 = 48,000 bytes** payload
- (2) **1,000 × 5 = 5,000 bytes** header
- (3) **1,000 × 53 = 53,000 bytes** in total
- (4) **predictable transmission times**: voice **does not wait** behind large packets

### Exam summary
- **ATM:** fixed length **cell** switching
- **Cell = 53 bytes** (5 header + 48 payload)
- **VPI** (path) and **VCI** (circuit) route on the switches
- **155–622 Mbps**, predictable QoS; replaced by Ethernet and MPLS
> Narration: To take the exam. A T M switches cells of fixed length. The cell is fifty-three bytes: five header and forty-eight payload. The V P I, path, and the V C I, circuit, route on the switches. And it works between one hundred fifty-five and six hundred twenty-two megabits, with predictable quality of service; Today it is replaced by Ethernet and M P L S.

## 06 - Frame Relay- virtual circuits and DLCI
*Spec:* `specs/Telecommunications Networks - 06 - Frame Relay- virtual circuits and DLCI.json` · Source: class slides

### ==Frame Relay==: virtual circuits and DLCI
*PVC · SVC · frame · flag 7E · comparison with ATM*
<sub>Telecommunications Networks · Topic 6</sub>
> Narration: Review of telecommunications networks. Topic six: Frame Relay, virtual circuits and D L C I. Then, three exam-type questions and an applied case.

### What is Frame Relay?
- **Packet switching** technology that uses **frames**
- Connect **LAN** via **WAN** **cost-effectively**
- It is **dedicated connectionless**: frames **do not require a dedicated physical circuit**
- Supports from **kilobits** to **megabits** per second
> Narration: Frame Relay is a packet switching technology that uses frames. Connect local networks over wide area networks cost-effectively. The frames do not require a dedicated physical circuit, and support speeds from kilobits to megabits per second.

### Virtual Circuits (VC)
**what are they**
- **logical** connection between two **DTEs**
- **No direct electrical connection** end to end
- **They share bandwidth** between several users
- One site talks to any other site **without multiple dedicated lines**
**DLCI**
- **Data Link Connection Identifier**
- Identifies the **virtual circuit** at each hop
- Goes in the **address field** of the plot
- It has **local significance**
> Narration: A virtual circuit is a logical connection between two D T E. There is no direct end-to-end electrical connection, and bandwidth is shared between multiple users. Thus, one site talks to any other without multiple dedicated lines. The D L C I, data link connection identifier, identifies the virtual circuit at each hop. It goes in the frame address field and has local meaning.

### PVC vs SVC
| guy | How to establish | States |
|---|---|---|
| **PVC** (permanente) | **Preconfigured** by vendor | Only **IDLE** and **DATA TRANSFER** |
| **SVC** (conmutado) | **Dynamic**, with signaling messages | **CALL SETUP, DATA TRANSFER, IDLE, CALL TERMINATION** |

*Note:* In some publications, PVCs are called "private VCs"
> Narration: A P V C, permanent virtual circuit, is preconfigured by the provider and only operates in the idle and data transfer states. An S V C, switched virtual circuit, is established dynamically with signaling messages, and goes through call setup, data transfer, idle and call termination.

### How to build a Frame Relay frame
1. **1. Receive a network layer packet** — For example, IPv4
2. **2. Add the address with the DLCI**
3. **3. Add the checksum (FCS)**
4. **4. Add 7E flags at the beginning and end** — 01111110
5. **5. Pass the frame to the physical layer**
> Narration: How the plot is put together. One: receive a network layer packet, for example IP version four. Two: add the address field with the D L C I. Three: add the checksum. Four: add the indicators, or flags, seven E, in binary zero one one one one one one zero, at the beginning and at the end. And five: pass the plot to the physical layer.

### Frame Relay vs ATM
| Aspect | Frame Relay | ATM |
|---|---|---|
| **Unidad** | **Plot** of **variable length** | Fixed **53 byte** cell** |
| **Identificador** | **DLCI** | **VPI / VCI** |
| **Typical use** | **LAN** and branch interconnection | **Voice and video** with predictable QoS |
| **Retardo** | Variable | Predictable |

*Note:* FR Applications: VPN, Branch Office, Packet Telephony, Government and Military Networks, Factory Automation
> Narration: Frame Relay uses variable length frames; A T M uses fixed cells of fifty-three bytes. Frame Relay is identified with D L C I; A T M, with V P I and V C I. Frame Relay is used to interconnect L A N and branches; A T M, for voice and video with predictable quality of service. And the delay in Frame Relay is variable; in A T M, predictable. Frame Relay Applications: VPN, branch offices, packet telephony, government and military networks, and factory automation.

### Quiz: What does the DLCI identify in Frame Relay?
- a) A virtual circuit
- b) An IP address
- c) To TCP port
- d) A 53-byte cell
**Correct: a** — The DLCI identifies the virtual circuit at each hop.

### Quiz: A permanent virtual circuit (PVC) only operates in the states:
- a) CALL SETUP and CALL TERMINATION
- b) IDLE and DATA TRANSFER
- c) SETUP and IDLE
- d) DATA TRANSFER and TERMINATION
**Correct: b** — Being pre-configured, you do not need to establish or end the call.

### Quiz: The start and end flags of a Frame Relay frame are valid:
- a) 0xFF
- b) 0x00
- c) 0x7E
- d) 0x55
**Correct: c** — 7E in hexadecimal = 01111110 in binary.

### Case study
**Prompt:** A chain of stores connects 4 branches to the head office using Frame Relay. (1) What advantage does it give over dedicated lines? (2) PVC or SVC if links are fixed? (3) What does the address field carry? (4) What marks the beginning and end of each plot? ==Solve.==
**Solution:**
- (1) **Share bandwidth** and avoid **several dedicated physical lines**: it is more **cost-effective**
- (2) **PVC**: pre-configured by the provider and links are permanent
- (3) The **DLCI** that identifies the virtual circuit
- (4) The **flag 7E** (01111110)

### Exam summary
- **Frame Relay: **variable length** frames to join LAN over WAN
- **VC** logical; **DLCI** identifies the circuit at each hop
- **PVC:** preconfigured (IDLE, DATA TRANSFER) **SVC:** dynamic (4 states)
- **Frame:** flag 7E + address (DLCI) + data + FCS + flag 7E
> Narration: To take the exam. Frame Relay uses variable length frames to link L A N over W A N. The virtual circuit is logical and the D L C I identifies it at each hop. The P V C is preconfigured, with idle and data transfer; the S V C is dynamic, with four states. And the frame has flag seven E, address with D L C I, data, F C S and flag seven E.

## 07 - PDH and T1-E1 carriers
*Spec:* `specs/Telecommunications Networks - 07 - PDH and T1-E1 carriers.json` · Source: class slides

### ==PDH== and the T1/E1 carriers
*TDM 64 kbps channels 1.544 and 2.048 Mbps hierarchies*
<sub>Telecommunications Networks · Topic 7</sub>
> Narration: Review of telecommunications networks. Topic seven: P D H and the carriers T one and E one. Then, three exam-type questions and an applied case.

### What is PDH?
- **Plesiochronous Digital Hierarchy**: **plesiochronous** digital hierarchy, “almost synchronous”
- Multiplexes voice and data signals of **different speeds** into **a single channel**
- Uses **TDM** and **125 µs** frames (8,000 frames per second)
- It was born in the **60s** and was **replaced by SDH** since the 90s
> Narration: P D H stands for plesiochronous, or quasi-synchronous, digital hierarchy. Multiplexes voice and data signals of different speeds into a single channel. It uses time division multiplexing and frames of one hundred and twenty-five microseconds, or eight thousand frames per second. It was born in the sixties and was replaced by S D H since the nineties.

### T1 vs E1
**T1 (North America)**
- **24 channels** of **64 kbps** voice
- **+8 kbps** signaling
- **1,544 Mbps**
- **193-bit** frame
**E1 (rest of the world)**
- **30 channels** of 64 kbps voice
- **+ 2 channels** of 64 kbps (signaling and synchronization)
- **2,048 Mbps**
- **256-bit** frame
> Narration: T one, used in North America, has twenty-four sixty-four kilobit voice channels, plus eight kilobits of signaling: one point five hundred forty-four megabits. Its frame is one hundred ninety-three bits. One, used in the rest of the world, has thirty voice channels of sixty-four kilobits, plus two channels of sixty-four, for signaling and synchronization: two point zero forty-eight megabits. Its frame is two hundred and fifty-six bits.

### Calculation of the carriers
- Basic channel (DS0 / PDH-0): `64 kbps = 8 000 muestras/s × 8 bits`
- T1: `24 × 64 kbps + 8 kbps = 1 544 kbps` — 193 bits × 8,000 frames/s
- E1: `32 × 64 kbps = 2 048 kbps` — 256 bits × 8,000 frames/s
> Narration: The basic channel is sixty-four kilobits: eight thousand samples per second times eight bits. T one: twenty-four times sixty-four, plus eight, equals one thousand five hundred and forty-four kilobits; or one hundred ninety-three bits times eight thousand frames. E one: thirty-two times sixty-four, equal to two thousand forty-eight kilobits; or two hundred and fifty-six bits times eight thousand frames.

### PDH hierarchies
| level | American (DS) | European (E) |
|---|---|---|
| **0** | 64kbps | 64kbps |
| **1** | **1,544 Mbps** (24 × 64 kbps) | **2,048 Mbps** (E1) |
| **2** | **6,312 Mbps** (4 × level 1) | 8Mbps |
| **3** | **44,736 Mbps** (7 × level 2) | **34 Mbps** (E3) |
| **4** | **274,176 Mbps** (6 × level 3) | **139 Mbps** (E4) |

*Note:* Each level multiplexes several of the previous level
> Narration: The PDH hierarchies. Level zero: sixty-four kilobits in both. Level one: in the American one, one point five hundred forty-four megabits; in the European, two point zero forty-eight. Level two: six point three hundred twelve megabits, which are four of level one; in Europe, eight megabits. Level three: forty-four point seven hundred thirty-six, seven from level two; in Europe, thirty-four. And level four: two hundred seventy-four point one hundred seventy-six; in Europe, one hundred and thirty-nine.

### Problems and advantages of PDH
**Issues**
- **Jitter:** variation in the arrival of signals
- **Dimming:** loss of intensity; requires **repeaters**
- **Plesiochronous synchronization:** clocks **almost** equal
- Less flexible and **lower capacity** than SDH
**Advantages (TeleRed case)**
- **Reuse** existing infrastructure
- **Robust and reliable**
- Offers service levels: **E1 to E3 (34 Mbps) and T3 (45 Mbps)**
- Avoid the cost of migrating to **SDH or SONET**
> Narration: P D H problems: jitter, the variation in the arrival of signals; attenuation, which requires repeaters; plesiochronous synchronization, with almost equal clocks; and less flexibility and capacity than S D H. Advantages, according to the TeleRed case: it reuses the existing infrastructure, is robust and reliable, offers service levels from E one to E three and T three, and avoids the cost of migrating to S D H or SONET.

### Quiz: How many 64 kbps voice channels does an E1 carry?
- a) 24
- b) 30
- c) 32 voices
- d) 64
**Correct: b** — E1: 30 voice channels + 2 signaling and synchronization channels.

### Quiz: The speed of a T1 is:
- a) 2,048Mbps
- b) 6,312Mbps
- c) 34Mbps
- d) 1,544Mbps
**Correct: d** — 24 × 64 kbps + 8 kbps = 1 544 kbps.

### Quiz: The duration of the PDH frame is:
- a) 125 µs
- b) 125ms
- c) 64 µs
- d) 1ms
**Correct: a** — 125 µs = 8,000 frames per second.

### Case study
**Prompt:** TeleRed must carry 30 simultaneous calls between a central office and a branch in Guatemala (E1 standard). (1) Is an E1 enough? (2) How fast is the link? (3) What problem appears in long stretches and how is it solved? (4) If you grow to 120 voice channels, how many E1s do you need? ==Solve.==
**Solution:**
- (1) **Yes**: an E1 has **30 voice channels**
- (2) **2,048 Mbps** (32 × 64 kbps)
- (3) **Attenuation and jitter** → **repeaters** that regenerate the signal
- (4) **120 ÷ 30 = 4 E1** (or multiplex to a higher level)

### Exam summary
- **PDH:** TDM with **125 µs** frames; **plesiochronous** (almost synchronous)
- **T1:** 24 × 64 + 8 = **1.544 Mbps** · **E1:** 30 + 2 channels = **2.048 Mbps**
- **American hierarchy:** 1,544 → 6,312 → 44,736 → 274,176 Mbps
- **European:** 2 → 8 → **34** → **139 Mbps**; problems: **jitter and attenuation**
> Narration: To take the exam. P D H uses time division multiplexing with one hundred and twenty-five microsecond frames, and is plesiochronous. T one: twenty-four times sixty-four plus eight, one point five hundred forty-four megabits. E one: thirty plus two channels, two point zero forty-eight megabits. The American hierarchy goes from one point five to six point three, forty-four point seven and two hundred and seventy-four point one; the European, from two to eight, thirty-four and one hundred thirty-nine. And its problems are jitter and attenuation.

## 08 - SDH- Synchronous Digital Hierarchy
*Spec:* `specs/Telecommunications Networks - 08 - SDH- Synchronous Digital Hierarchy.json` · Source: class slides

### ==SDH==: synchronous digital hierarchy
*Synchrony · STM levels · protection · management*
<sub>Telecommunications Networks · Topic 8</sub>
> Narration: Review of telecommunications networks. Topic eight: S D H, synchronous digital hierarchy. Then, three exam-type questions and an applied case.

### What is SDH?
- **Synchronous Digital Hierarchy**: high-speed **optical** transmission
- All devices synchronize with **a single clock source**
- Based on **Synchronized TDM**; transports large volumes of data **reliably and efficiently**
- Compatible with **other transmission technologies**, including PDH
> Narration: S D H stands for synchronous digital hierarchy. It is a high speed optical transmission. All devices are synchronized with a single clock source. It is based on synchronized time division multiplexing and transports large volumes of data reliably and efficiently. It is compatible with other transmission technologies, including P D H.

### STM levels
| level | speed | Relationship |
|---|---|---|
| **STM-1** | **155 Mbps** (155,52) | Base level |
| **STM-4** | **622 Mbps** | 4 × STM-1 |
| **STM-16** | **2,5 Gbps** | 4 × STM-4 = 16 × STM-1 |
| **STM-64** | **10 Gbps** | 4 × STM-16 = 64 × STM-1 |

*Note:* STM = Synchronous Transport Module. Each level is a multiple of the previous one
> Narration: The levels are called S T M, synchronous transport module. S T M one: one hundred and fifty-five megabits, the base level. S T M four: six hundred twenty-two megabits, four times S T M one. S T M sixteen: two point five gigabits, four times S T M four. And S T M sixty-four: ten gigabits, four times S T M sixteen. Each level is a multiple of the previous one.

### SDH vs. PDH
| Aspect | PDH | SDH |
|---|---|---|
| **Synchronization** | **Plesiochrone**: almost equal clocks | **Synchronous**: a single clock |
| **Capacidad** | Limited | **Much greater** |
| **Error rate** | Relatively high | **Lower** |
| **Flexibilidad** | less flexible | **Dynamic configuration**, node ups and downs without interrupting |
| **Protection and management** | Limited | **Backup, fault management and real-time monitoring** |

*Note:* SDH gradually replaced PDH since the 90s
> Narration: In synchronization, P D H is plesiochronous, with nearly equal clocks; S D H is synchronous, with a single clock. In capacity, P D H is limited and S D H is much larger. The error rate is lower in S D H. In flexibility, S D H allows dynamic configuration and adding or removing nodes without interruption. And S D H offers backup, fault management and real-time monitoring. S D H gradually replaced P D H since the 1990s.

### SDH architecture layers
**physics → Transportation → Services**
- **physics**: Optical fiber; electrical to optical signal
- **Transportation**: Multiplexes streams into one high speed
- **Services**: Voice, data, video with QoS
*In the internal structure: containers (C) → virtual containers → multiplexing → line*
> Narration: The architecture has three layers. Physics uses fiber optics and converts the electrical signal into optical. The transport multiplexes several flows into one high-speed one, with a hierarchical structure. And the services sector offers voice, data and video with quality of service. In the internal structure, data is grouped into containers, then virtual containers, and then multiplexed and assembled at the line layer.

### SDH Applications
**Transportation**
- **Voice:** calls, video conference
- **Data:** databases, business applications, cloud
- **Transport networks:** interconnect nodes and switches
**Mobile and access networks**
- **Backhaul** of base stations **3G and 4G**
- **Access networks:** carry client traffic to the **core**
- Equipment: **multiplexers, demultiplexers and regenerators**
> Narration: In transportation, S D H carries voice, such as calls and video conferencing; data, such as databases, enterprise applications, and cloud; and serves as a transport network that interconnects nodes and switches. In mobile networks, it is used as backhaul for three G and four G base stations. In access networks, it carries client traffic to the core. The equipment is multiplexers, demultiplexers and regenerators.

### Quiz: What is the speed of an STM-1?
- a) 622Mbps
- b) 2.5Gbps
- c) 155Mbps
- d) 10Gbps
**Correct: c** — STM-1 = 155Mbps; is the base level of SDH.

### Quiz: What is the fundamental difference between SDH and PDH?
- a) SDH is synchronous with a single clock
- b) SDH uses only copper
- c) SDH has no levels
- d) SDH has lower capacity
**Correct: a** — SDH synchronizes all devices with a single clock source.

### Quiz: An STM-16 is equivalent to:
- a) 4 × STM-1
- b) 8 × STM-1
- c) 32 × STM-1
- d) 16 × STM-1
**Correct: d** — STM-n = n × 155 Mbps; STM-16 ≈ 2.5 Gbps.

### Case study
**Prompt:** A mobile operator carries the backhaul of 4 base stations with links of 100 Mbps each towards the core. (1) How much traffic does it add? (2) Is an STM-1 enough? (3) What advantage does SDH give for service continuity? (4) If you grow to 20 stations, what STM level is the minimum? ==Solve.==
**Solution:**
- (1) **4 × 100 = 400 Mbps**
- (2) **No**: 400 Mbps > 155 Mbps; **STM-4 (622 Mbps) is required**
- (3) **Backup and protection mechanisms** and **fault management**
- (4) **20 × 100 = 2000 Mbps** → **STM-16 (2.5 Gbps)**

### Exam summary
- **SDH:** **synchronous** optical transmission with **a single clock**
- **STM-1 155 Mbps · STM-4 622 Mbps · STM-16 2.5 Gbps · STM-64 10 Gbps **
- **Advantages over PDH:** capacity, fewer errors, **backup, fault management**
- **Uses:** voice and data transport, **3G/4G backhaul**, access and trunks
> Narration: To take the exam. S D H is synchronous optical transmission with a single clock. The levels are S T M one, one hundred fifty-five megabits; S T M four, six hundred and twenty-two; S T M sixteen, two point five gigabits; and S T M sixty-four, ten gigabits. Compared to P D H it offers more capacity, fewer errors, backup and fault management. And it is used in voice and data transport, three G and four G backhaul, access and trunks.

## 09 - DWDM – Dense Wavelength Multiplexing
*Spec:* `specs/Telecommunications Networks - 09 - DWDM – Dense Wavelength Multiplexing.json` · Source: class slides

### ==DWDM==: dense wavelength multiplexing
*Lambdas · channels · EDFA · OTN*
<sub>Telecommunications Networks · Topic 9</sub>
> Narration: Review of telecommunications networks. Topic nine: D W D M, dense wavelength multiplexing. Then, three exam-type questions and an applied case.

### Why DWDM?
**The problem**
- In **STM-64 (10 Gbps)** the bit width is **picoseconds**
- Above that speed the fiber **alters its transmission parameters**
- **disturbances** appear: decrease in amplitude and **distortion** of pulses
**The solution**
- Instead of speeding up a single channel, **send multiple wavelengths** over the same fiber
- Each wavelength (**lambda**, a “color”) carries an independent **channel**
- **capacity** is multiplied without laying more fiber
> Narration: The problem: in S T M sixty-four, at ten gigabits, the bit width is picoseconds. Above that speed the fiber alters its parameters and disturbances appear: lower pulse amplitude and distortion. The solution: Instead of speeding up a single channel, send multiple wavelengths over the same fiber. Each lambda, in color, carries an independent channel, and the capacity is multiplied without laying more fiber.

### What is DWDM?
- **Dense Wavelength Division Multiplexing**: very dense form of **WDM**
- Transmits **simultaneously** many signals of **different wavelengths** over **a single fiber**
- Each channel uses a different lambda, so they **do not interfere with each other**
- The receiver uses a **demultiplexer** that separates the lambdas
> Narration: D W D M stands for dense wavelength division multiplexing. It is a very dense form of W D M. It simultaneously transmits many signals of different wavelengths over a single fiber. Each channel uses a different lambda, so they don't interfere with each other. And the receiver uses a demultiplexer that separates the lambdas.

### Technical specifications
| parameters | Worth |
|---|---|
| **Wavelength range** | **1530 – 1625 nm** |
| **Number of channels** | Hasta **80 – 96** |
| **Channel spacing** | **0,8 a 0,4 nm** |
| **Speed per channel** | Hasta **100 Gbps** |

*Note:* Total capacity = number of channels × speed per channel
> Narration: The wavelength range is from one thousand five hundred thirty to one thousand six hundred twenty-five nanometers. Supports up to eighty to ninety-six channels. The channel spacing is zero point eight to zero point four nanometers. And the speed reaches up to one hundred gigabits per channel. Total capacity is the number of channels times the speed per channel.

### How a DWDM link works
**lasers → Multiplexor → Amplifier → Demultiplexer → Receiver**
- **lasers**: One lambda per channel
- **Multiplexor**: Combine in one fiber
- **Amplifier**: Strengthens all channels
- **Demultiplexer**: Separate the lambdas
- **Receiver**: Convert to data
*The amplification is optical: the signal is not converted to electrical*
> Narration: How a link works: one laser per channel, each with its lambda; the multiplexer combines everything into one fiber; amplifiers boost all channels at once; the demultiplexer separates the lambdas; and the receiver converts each one into data. The amplification is optical: the signal is not converted to electrical.

### Amplification and management
| elements | function |
|---|---|
| **EDFA** | **Erbium-doped fiber** amplifier |
| **SOA** | **semiconductor** optical amplifier |
| **Raman** | Amplifies **in the fiber itself** |
| **Filters and diffraction gratings** | **Multiplex and demultiplex** wavelengths |
| **Network management** | Measures **quality and power per channel** and adjusts lambda and power |

*Note:* DWDM-OTN: optical transport in high capacity networks
> Narration: E D F A is the erbium doped fiber amplifier. S O A is the semiconductor optical amplifier. Raman amplifies in the fiber itself. Interference filters and diffraction gratings multiplex and demultiplex wavelengths. And network management measures the quality and power of each channel, and adjusts lambda and power. D W D M with O T N is optical transport in high capacity networks.

### DWDM Applications
**Networks and data centers**
- **Long distance telecommunications trunks**
- **Interconnection of data centers** and buildings
- More **speed and reliability** between servers
**Media and science**
- **HD and UHD video** without quality loss
- **Cable and satellite television**
- **Science:** optical signals, for example in **LIGO**
> Narration: In networks and data centers: long-distance trunks, interconnection of data centers and buildings, with more speed and reliability between servers. In media and science: lossless HD and U HD video, cable and satellite television, and optical signals in scientific experiments, such as L I G O.

### Quiz: What distinguishes each channel in DWDM?
- a) Your IP address
- b) Your wavelength (lambda)
- c) Your cell size
- d) Your DLCI number
**Correct: b** — Each channel travels at a different lambda on the same fiber.

### Quiz: Which amplifier uses erbium doped fiber?
- a) Raman
- b) SOA
- c) electric regenerator
- d) EDFA
**Correct: d** — EDFA = Erbium-Doped Fiber Amplifier.

### Quiz: If a DWDM system has 40 100 Gbps channels, its total capacity is:
- a) 4Tbps
- b) 400Gbps
- c) 40Gbps
- d) 10Tbps
**Correct: a** — 40 × 100 Gbps = 4,000 Gbps = 4 Tbps.

### Case study
**Prompt:** An operator must carry 8 Tbps between two cities with a single fiber. (1) How many 100 Gbps channels do you need? (2) Does it fit in a 96 channel system? (3) Why are amplifiers required in a long span? (4) What advantage does DWDM give compared to laying more fibers? ==Solve.==
**Solution:**
- (1) **8,000 Gbps ÷ 100 Gbps = 80 channels**
- (2) **Yes**: 80 ≤ 96 channels
- (3) The optical signal **attenuates with distance**: **EDFA** or another amplifier reinforces it
- (4) **Multiply the capacity** of the existing fiber: **less cost and work**

### Exam summary
- **DWDM:** many **lambdas** on **a single fiber**, each one channel
- **1530–1625 nm**, up to **80–96 channels**, spacing **0.8–0.4 nm**, up to **100 Gbps** per channel
- **Capacity = channels × speed per channel**
- **EDFA/SOA/Raman** amplify without going electric; uses: trunks and data centers
> Narration: To take the exam. D W D M puts many lambdas on a single fiber, each like a channel. It operates between one thousand five hundred thirty and one thousand six hundred twenty-five nanometers, with up to eighty to ninety-six channels, spacing from zero point eight to zero point four nanometers, and up to one hundred gigabits per channel. Capacity is channels per speed per channel. And E D F A, S O A and Raman amplify without going electric; It is used in trunks and data centers.

## 10 - 1G and 2G- GSM, GPRS and EDGE
*Spec:* `specs/Telecommunications Networks - 10 - 1G and 2G- GSM, GPRS and EDGE.json` · Source: class slides

### ==1G and 2G==: GSM, GPRS and EDGE
*Analog to digital TDMA HLR and VLR handoff*
<sub>Telecommunications Networks · Topic 10</sub>
> Narration: Review of telecommunications networks. Topic ten: one G and two G, with G S M, G P R S and EDGE. Then, three exam-type questions and an applied case.

### From 1G to 2G
**1G (analog)**
- **analog** technology: **voice** only, no data
- **Inefficient** in bandwidth
- **Few simultaneous calls**
- **No security**; prone to interference
**2G GSM (digital, since 1990)**
- **Voice, SMS and data** (14.4 kbps)
- **Encryption** of information
- Allows **roaming** between countries
- More **efficiency** and quality
> Narration: The first generation was analog: voice only, no data. It was bandwidth inefficient, supported few simultaneous calls, had no security, and was prone to interference. The second generation, G S M, is digital and arrived in 1990. It integrates voice, text messages and data at fourteen point four kilobits, encrypts the information and allows roaming between countries.

### GSM Technical Specifications
| parameters | Worth |
|---|---|
| **Multiple access** | **TDMA** (and **FDMA** by carriers) |
| **Bandwidth per carrier** | **200 kHz** |
| **Users per carrier** | Up to **8** (time slots) |
| **Bandas** | **900 / 1800 MHz** (850 / 1900 in America) |
| **Seguridad** | Voice and message encryption; **SIM** |

*Note:* GSM = Global System for Mobile Communications. Typical modulation: GMSK
> Narration: Multiple access: T D M A, and F D M A by carriers. Bandwidth per carrier: two hundred kilohertz. Users per carrier: up to eight, in time slots. Bands: nine hundred and one thousand eight hundred megahertz, and eight hundred and fifty and one thousand nine hundred in America. And security: voice and message encryption, with the S I M card. G S M means global system for mobile communications; Its typical modulation is G M S K.

### Network subsystem logs
| Record | What does it store |
|---|---|
| **HLR** (Home Location Register) | **main** subscriber database: identity, services and partial location |
| **VLR** (Visitor Location Register) | **Temporary** information on mobile phones in the area of a **MSC** |
| **EIR** (Equipment Identity Register) | Data from **terminals**; prevents access of **stolen** equipment |
| **AuC** (Authentication Center) | **security** parameters; only in the AuC and the **SIM** |

*Note:* Memorize: HLR = home · VLR = visitor · EIR = equipment · AuC = authentication
> Narration: The H L R is the main subscriber database: identity, services and partial location. The V L R stores temporary information on mobile phones in the area of an M S C. The E I R stores terminal data and prevents access by stolen equipment. And the A u C saves the security parameters, which only resides there and in the S I M.

### GSM, GPRS and EDGE
| technology | What does it contribute? | speed |
|---|---|---|
| **GSM** | Voice and data via **circuit switching** | **14,4 kbps** |
| **GPRS (2.5G)** | General **packet** service via radio; "always connected", SMS, MMS and email | **56 – 114 kbps** |
| **EDGE (2.75G)** | **improved** data for GSM evolution; **bridge to 3G** | Greater than GPRS |

*Note:* GPRS sends about 30 SMS per minute; GSM, between 6 and 10
> Narration: G S M offers circuit-switched voice and data, at fourteen point four kilobits. G P R S, two point five G, is the general radio packet service: always connected, with S M S, M M S and mail, from fifty-six to one hundred and fourteen kilobits. And EDGE, two point seventy-five G, is enhanced data for the evolution of G S M, a bridge to three G. G P R S sends about thirty messages per minute; G S M, between six and ten.

### Handoff vs handover
**Handoff**
- Transfer a call or session **from one cell to another** on the **same network**
- No noticeable interruptions for the user
**Handover**
- **broader** concept
- Between **different technologies** (4G to 3G) or **networks of different operators**
- Includes **decisions** based on signal, load and QoS
> Narration: Handoff is transferring a call or session from one cell to another within the same network, without noticeable interruptions to the user. Handover is a broader concept: between different technologies, for example from four G to three G, or between networks of different operators, and includes decisions based on signal, load and quality of service.

### Quiz: How many users does a 200 kHz GSM carrier support?
- a) 2
- b) 4
- c) 16
- d) 8
**Correct: d** — TDMA: 8 time slots per carrier.

### Quiz: Which registry stores the main information of GSM subscribers?
- a) HLR
- b) VLR
- c) EIR
- d) AuC
**Correct: a** — The HLR is the main subscriber database.

### Quiz: GPRS is characterized by:
- a) be analog
- b) Packet switching with 56–114 kbps
- c) voice only
- d) Use ATM
**Correct: b** — GPRS is the general packet radio service (2.5G).

### Case study
**Prompt:** An operator has 10 200 kHz GSM carriers. (1) How many simultaneous users does it support? (2) How much bandwidth does it occupy in total? (3) A user crosses from one cell to another on the same network during a call: handoff or handover? (4) What element prevents access by a stolen cell phone? ==Solve.==
**Solution:**
- (1) **10 × 8 = 80 simultaneous users**
- (2) **10 × 200 kHz = 2 MHz**
- (3) **Handoff**: same network, cell to cell
- (4) The **EIR** (equipment identity record)

### Exam summary
- **1G** analogue, no security · **2G GSM** digital, encryption, roaming, SMS
- **GSM:** TDMA, **200 kHz**, **8 users**, 900/1800 MHz (850/1900 America)
- **HLR · VLR · EIR · AuC** (network subsystem registers)
- **GPRS 56–114 kbps** (2.5G) · **EDGE** (2.75G) · **Handoff** (same network) vs **handover** (wider)
> Narration: To take the exam. One G is analog and without security; two G G S M is digital, with encryption, roaming and S M S. G S M uses T D M A, two hundred kilohertz, eight users and bands of nine hundred and one thousand eight hundred, eight hundred fifty and one thousand nine hundred in America. The registers are H L R, V L R, E I R and A u C. G P R S ranges from fifty-six to one hundred and fourteen kilobits and EDGE is two point seventy-five G. And handoff is within the same network; handover is a broader concept.

## 11 - 3G UMTS- architecture and HSPA
*Spec:* `specs/Telecommunications Networks - 11 - 3G UMTS- architecture and HSPA.json` · Source: class slides

### ==3G UMTS==: architecture and HSPA
*WCDMA Node B RNC SGSN GGSN Iu interfaces*
<sub>Telecommunications Networks · Topic 11</sub>
> Narration: Review of telecommunications networks. Topic eleven: three G U M T S, their architecture and H S P A. Then, three exam-type questions and an applied case.

### 3G and UMTS
- **3G:** **multimedia** transfer, permanent connectivity and up to **7 times faster** than the standard telephone connection
- **UMTS** (Universal Mobile Telecommunications System): 3G standard defined by **3GPP**
- Speed up to **2 Mbps**; allows **video calls**
- More **stability and security** than 2G: authentication and encryption
> Narration: The third generation seeks to transfer multimedia, with permanent connectivity and up to seven times faster than the standard telephone connection. U M T S is the three G standard defined by 3 G P P, with speeds of up to two megabits, which allows video calls and offers more stability and security than two G, with authentication and encryption.

### Speed evolution
| technology | Yam | Approximate speed |
|---|---|---|
| **GSM** | 2G | 14.4kbps |
| **GPRS** | 2.5G | 56 – 114kbps |
| **UMTS** | 3G (WCDMA) | hasta **2 Mbps** |
| **HSDPA («H»)** | 3.5G, 3G+, Turbo3G | up to **14 Mbps** (download) |
| **HSPA+ («H+»)** | 3.75G | more than **14 Mbps**; up to 21Mbps |

*Note:* HSDPA = High Speed Downlink Packet Access
> Narration: G S M, two G, fourteen point four kilobits. G P R S, two point five G, fifty-six to one hundred and fourteen kilobits. U M T S, three G with W C D M A, up to two megabits. H S D P A, the H on the screen, known as three point five G, three G more or Turbo three G, up to fourteen megabits downstream. And H S P A more, the H more, with more than fourteen megabits, up to twenty-one.

### General architecture of UMTS
**UE → Node B → RNC → Core (CN)**
- **UE**: User equipment
- **Node B**: Base station (Uu interface)
- **RNC**: Node Bs multiple control
- **Core (CN)**: MSC, SGSN, GGSN
*UTRAN = Node B + RNC (access network) · Core in two domains: CS (circuits) and PS (packets)*
> Narration: The architecture goes from the user equipment, U E, to Node B, the base station, with the air interface U u. Node B connects to R N C, which controls multiple Node Bs. Then comes the core, with M S C, S G S N, and G G S N. The access network, U T R A N, is Node B plus R N C. And the core is divided into two domains: circuit switching and packet switching.

### UMTS network elements
| elements | function |
|---|---|
| **Node B** | Air interface: **transmits and receives** radio signals; **power control** |
| **RNC** | Controls several Node B: **access, handover and radio resources** |
| **MSC** | Switching center: **voice calls**, mobility and authentication |
| **SGSN** | **Packages**: mobility, authentication and outward routing |
| **GGSN** | **Gateway to the Internet**: routing and IP address assignment |

*Note:* CS Domain: MSC · PS Domain: SGSN and GGSN
> Narration: Node B handles the air interface: transmitting and receiving radio signals and controlling power. The R N C controls several Node B: access, handover and radio resources. The M S C is the voice switching center. The S G S N handles packets: mobility, authentication and routing. And the G G S N is the gateway to the Internet, with routing and IP address assignment. The circuit domain uses the M S C; the package one, the S G S N and the G G S N.

### Interfaces and protocols
| Interface | Join | protocol |
|---|---|---|
| **Uu** | UE ↔ Node B (**WCDMA**) | — |
| **Iub** | Node B ↔ RNC | **NBAP**, ALCAP |
| **Iur** | RNC ↔ RNC (**new**, no GSM equivalent; allows **soft handover**) | **RNSAP** |
| **Iu** (Iu-CS / Iu-PS) | RNC ↔ core (MSC/SGSN) | **RANAP** |

*Note:* Transport in the access network uses ATM
> Narration: The U u interface joins the user equipment with the Node B, through W C D M A. The I u b interface joins the Node B with the R N C, with the protocols N B A P and A L C A P. The I u r joins one R N C with another; It is new, with no equivalent in G S M, and allows soft handover, with the R N S A P protocol. And the I u unites the R N C with the core, M S C or S G S N, with R A N A P. Transport in the access network uses A T M.

### Quiz: What air interface does UMTS use between the UE and Node B?
- a) TDMA
- b) WCDMA
- c) pure FDMA
- d) OFDMA
**Correct: b** — The Uu interface is based on WCDMA.

### Quiz: Which element acts as a gateway to the Internet and assigns IP addresses?
- a) RNC
- b) SGSN
- c) MSC
- d) GGSN
**Correct: d** — The GGSN connects the UMTS network with external networks.

### Quiz: The Iur interface allows:
- a) Soft handover between different RNCs
- b) Connect Node B to the RNC
- c) Connect the core to the Internet
- d) Encrypt the SIM
**Correct: a** — Iur communicates RNC with RNC; Without it, there is only hard handover.

### Case study
**Prompt:** A user makes a video call in a car and moves from the area of one RNC to another area of a different RNC. (1) What interface allows soft handover? (2) What element controls handover? (3) Which element outputs your data to the Internet? (4) How long does it take to download a 28 MB file at 2 Mbps? ==Solve.==
**Solution:**
- (1) The **Iur** interface (RNC ↔ RNC)
- (2) El **RNC**
- (3) The **GGSN** (via the SGSN, packet domain)
- (4) **28 MB × 8 = 224 Mbit ÷ 2 Mbps = 112 s** (≈ 1 min 52 s)

### Exam summary
- **UMTS:** 3G with **WCDMA**, up to 2 Mbps; **HSDPA** up to 14 Mbps; **HSPA+** 21Mbps
- **UTRAN:** Node B + RNC · **Core:** MSC (circuits), SGSN and GGSN (packets)
- **Interfaces:** Uu, Iub, **Iur** (soft handover), Iu · **NBAP, ALCAP, RANAP, RNSAP**
- Transport in the access network: **ATM**
> Narration: To take the exam. U M T S is three G with W C D M A, up to two megabits; H S D P A reaches fourteen megabits and H S P A more, twenty-one. The U T R A N is Node B plus R N C, and the core has M S C for circuits, and S G S N and G G S N for packets. The interfaces are U u, I u b, I u r, which allows soft handover, and I u. The protocols are N B A P, A L C A P, R A N A P and R N S A P. And the transport in the access network is A T M.

## 12 - 4G LTE- OFDMA, MIMO and EPC core
*Spec:* `specs/Telecommunications Networks - 12 - 4G LTE- OFDMA, MIMO and EPC core.json` · Source: class slides

### ==4G LTE==: OFDMA, MIMO and EPC core
*eNodeB · MME · SGW · PGW · HSS · PCRF · IMS*
<sub>Telecommunications Networks · Topic 12</sub>
> Narration: Review of telecommunications networks. Topic twelve, the last one: four G L T E. O F D M A, M I M O and the core E P C. Then, three exam-type questions and an applied case.

### What is 4G LTE?
- **LTE** = **Long Term Evolution**: evolution of previous mobile networks, such as 3G
- According to **ITU**, a network is 4G if it reaches **100 Mbps in motion** and **1 Gbps at rest**
- **IP-based**: packet switching
- Between **5 and 10 times faster** than 3G; Typical speeds of **5 to 100 Mbps** downstream and **2 to 50 Mbps** upstream
> Narration: L T E stands for long-term evolution: it is the evolution of previous mobile networks, such as three G. According to the U I T, a network is four G if it reaches one hundred megabits in motion and one gigabit at rest. It is based on IP, with packet switching. It is five to ten times faster than three G, with typical speeds of five to one hundred megabits downstream and two to fifty megabits upstream.

### Techniques that improve efficiency
| Technique | What are you doing | Benefit |
|---|---|---|
| **OFDMA** | **Orthogonal subcarriers** per user | More **users** without interfering |
| **MIMO** | **Multiple antennas** (Tx and Rx) | Better **signal** and more speed |
| **QAM avanzada** | More symbols for **amplitude and phase** | More **bits per symbol** |
| **Resultado** | Higher **spectral efficiency** | More data and **lower latency** |

*Note:* OFDMA = Orthogonal Frequency Division Multiple Access MIMO = Multiple Input Multiple Output
> Narration: O F D M A divides the bandwidth into orthogonal subcarriers assigned to different users: more users without interfering and greater capacity. M I M O uses multiple transmit and receive antennas: better signal quality, less interference and more speed. Advanced Q A M uses more symbols with combinations of amplitude and phase: more bits per symbol. The result is greater spectral efficiency and lower latency.

### LTE architecture
**UE → eNodeB → EPC → External networks**
- **UE**: User terminal
- **eNodeB**: Base station (E-UTRAN)
- **EPC**: MME, SGW, PGW, HSS, PCRF
- **External networks**: Internet, IMS
*The eNodeB integrates access functions in a single point; EPC is the IP-based core*
> Narration: The architecture goes from the user terminal to the e Node B, the base station of the E UTRAN access network, then to the E P C core, which includes M M E, S G W, P G W, H S S and P C R F, and finally to external networks, such as the Internet and I M S. The e Node B integrates the access functions at a single point, and the E P C is the core based on I P.

### Elements of the EPC
| elements | function |
|---|---|
| **eNodeB** | Transmits IP packets, manages **radio resources**, **handover** and **power control**; choose the **MME** |
| **MME** | **Control plane**: signaling, **mobility**, authentication; **select SGW and PGW** |
| **SGW** | **Route user packets** and control handover between eNodeB |
| **PGW** | **Gateway** to external networks; **assigns IP addresses** |
| **HSS** | **Subscriber Database** (**HLR + AuC**): Authentication and Authorization |
| **PCRF** | **Policies, charging** and **QoS** control |

*Note:* HLR + AuC of 2G/3G are centralized in the HSS
> Narration: The e Node B transmits I P packets, manages radio resources, handover and power control, and chooses the M M E. The M M E is the control plane: signaling, mobility and authentication, and selects the S G W and the P G W. The S G W routes the user packets and controls the handover between e Node B. The P G W is the gateway to external networks and assigns I P addresses. The H S S is the subscriber database: it centralizes the H L R and the A u C. And the P C R F manages policies, pricing and quality of service.

### IMS and applications
**IMS (IP Multimedia Subsystem)**
- Platform that gives **intelligence** to the network
- Based on **SIP**; allows **VoLTE** (voice over LTE)
- **P-CSCF, I-CSCF, S-CSCF**
- **SBC** controls signaling with external networks
**4G applications**
- **HD/4K Streaming**, Video Conferencing, Online Gaming
- **M2M and IoT** in industry
- **Remote monitoring** and predictive maintenance
- **Logistics**, augmented and virtual reality; **5G** as successor
> Narration: The I M S is the platform that gives intelligence to the network. It is based on S I P and enables VoLTE, voice over L T E. It includes P C S C F, I C S C F and S C S C F, and the S B C controls signaling with external networks. Applications: H D and four K streaming, video conferencing and online gaming; M two M and I or T in industry; remote monitoring and predictive maintenance; and logistics, augmented and virtual reality. The successor is five G.

### Quiz: Which element of the EPC assigns IP addresses to terminals and outputs to external networks?
- a) MME
- b) SGW
- c) PGW
- d) HSS
**Correct: c** — The PGW is the gateway to other networks and assigns IPs.

### Quiz: MIMO consists of:
- a) Use multiple transmit and receive antennas
- b) Split time into slots
- c) Use a single 200 kHz carrier
- d) Use 53-byte cells
**Correct: a** — MIMO = Multiple Input Multiple Output.

### Quiz: LTE HSS centralizes the functions of:
- a) MSC and BSC
- b) RNC and Node B
- c) SGSN and GGSN
- d) HLR and AuC
**Correct: d** — HSS = HLR + AuC: Subscriber database and authentication.

### Case study
**Prompt:** A user calls over VoLTE, downloads a video, and moves between two eNodeBs. (1) What element does the SGW and PGW select? (2) Who controls the handover between eNodeBs at the user plane? (3) Which platform supports voice over LTE? (4) What technique allows multiple users to share bandwidth without interfering with each other? ==Solve.==
**Solution:**
- (1) The **MME** (control plane)
- (2) The **SGW** (also the eNodeB manages the radio handover)
- (3) The **IMS**, based on **SIP**, with the **SBC**
- (4) **OFDMA**: orthogonal subcarriers per user

### Exam summary
- **4G (ITU):** 100 Mbps moving and 1 Gbps at rest; **LTE** = evolution, IP based
- **OFDMA, MIMO and advanced QAM** → spectral efficiency and low latency
- **eNodeB + EPC:** **MME** (control), **SGW**, **PGW** (IP and egress), **HSS** (HLR+AuC), **PCRF** (policies)
- **IMS/SIP/SBC** for VoLTE · uses: streaming, IoT/M2M, industry 4.0 · successor: **5G**
> Narration: To take the exam. Four G, according to the U I T, is one hundred megabits in motion and one gigabit at rest; L T E is the evolution, based on I P. O F D M A, M I M O and advanced Q A M give spectral efficiency and low latency. The architecture is e Node B plus E P C: M M E for control, S G W, P G W for I P and output, H S S bringing together H L R and A u C, and P C R F for policies. The I M S with S I P and S B C gives VoLTE. It is used in streaming, I or T, M two M and industry four point zero, and the successor is five G.

