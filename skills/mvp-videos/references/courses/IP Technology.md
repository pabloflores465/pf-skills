# IP Technology

Videos: 10. Name in the specs: IP Technology.

## 01 - Introduction to TCP-IP and layered protocols
*Spec:* `specs/IP Technology - 01 - Introduction to TCP-IP and layered protocols.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Introduction to ==TCP/IP== and layered protocols
*4 layers · encapsulation · RFC 791 · protocols*
<sub>IP Technology · Topic 1</sub>
> Narration: Review of I P technology. Topic one: introduction to TCP I P and layered protocols. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### TCP/IP vs OSI model
| TCP/IP (4 layers) | OSI (7 layers) | Representative protocols |
|---|---|---|
| **Application** | Application, presentation and session | **HTTP, HTTPS, DNS, FTP, SMTP** |
| **Transporte** | Transportation | **TCP, UDP** |
| **Internet** | Grid | **IP, ICMP, ARP*** |
| **Network access** | Link and physics | **Ethernet, Wi-Fi** |

*Note:* *ARP is usually located between the Internet and network access
> Narration: In TCP I P, the application layer groups together the application, presentation, and session layers of O S I; Its protocols are H T T P, H T T P S, D N S, F T P and S M T P. The transport layer corresponds to the O S I transport layer, with TCP and UDP. The Internet layer corresponds to the network layer, with I P, I C M P and A R P. And the network access layer groups link and physical, with Ethernet and Wi Fi. A R P is usually located between the Internet and network access.

### IP Fundamentals
- **IP (Internet Protocol)**: **network layer**, connectionless and **best effort** protocol
- Defined in **RFC 791** (RFC 760 is its predecessor)
- **RFCs** are published by the **IETF**
- **Does not guarantee** delivery, order or absence of duplicates: that is resolved by **TCP**
> Narration: I P, the Internet Protocol, is network layer, connectionless, and best effort. It is defined in the R F C seven hundred ninety-one; seven hundred and sixty is its antecedent. The R F C are published by the I E T F. And I P does not guarantee delivery, order or absence of duplicates: that is resolved by TCP.

### Data encapsulation
1. **1. Application: data** — The user's message
2. **2. Transport: segment (TCP) or datagram (UDP)** — Add ports
3. **3. Internet: package** — Add IP addresses
4. **4. Network access: plot** — Add MAC addresses
5. **5. Physics: bits** — Sign in the middle
> Narration: Data encapsulation. In application, the user's message is the data. In transport, a segment is formed, with TCP, or a datagram, with U D P, by adding the ports. On the Internet, the packet is formed, with I P addresses. In network access, the frame, with M A C addresses. And in the physical layer they are bits that travel through the medium.

### TCP vs UDP
**TCP**
- **Connection Oriented** (3-Step Greeting)
- **Reliable:** confirm, relay and order
- Control of **flow and congestion**
- Web, mail, file transfer
**UDP**
- **Offline**
- **Untrusted:** no confirmations
- **Lower delay** and less header
- DNS, voice, video, games
> Narration: TCP is connection-oriented, with a three-step handshake. It is reliable: confirms, relays and orders, and controls flow and congestion. It is used in web, mail and file transfer. U D P is connectionless and unreliable, without confirmations, but with lower delay and less header. It is used in D N S, voice, video and games.

### Quiz: How many layers does the TCP/IP model have?
- a) 3
- b) 4
- c) 5
- d) 7
**Correct: b** — TCP/IP has 4 layers; OSI has 7.

### Quiz: The data unit (PDU) of the Internet layer is the:
- a) Segment
- b) Plot
- c) Bit
- d) Package
**Correct: d** — The Internet works with IP packets.

### Quiz: What protocol uses connection, confirmations and retransmission?
- a) TCP
- b) UDP
- c) IP
- d) ICMP
**Correct: a** — TCP is reliable and connection-oriented.

### Case study
**Prompt:** A server sends 4,000 bytes of data via TCP over Ethernet (MTU 1,500 bytes; IP and TCP headers each 20 bytes). (1) What is the MSS? (2) How many segments are needed? (3) What does each layer carry when encapsulating? (4) What protocol would a DNS query use and why? ==Solve.==
**Solution:**
- (1) **MSS = 1 500 − 20 − 20 = 1 460 bytes**
- (2) **4 000 ÷ 1 460 = 2,74 → 3 segmentos** (1 460 + 1 460 + 1 080)
- (3) **Transport:** ports · **Internet:** source and destination IP · **Access:** MAC · **Physics:** bits
- (4) **UDP**: short query; **shorter delay** and connectionless

### Exam summary
- **TCP/IP:** application, transport, Internet, network access (4 layers)
- **Encapsulation:** data → segment → packet → frame → bits
- **IP** (RFC 791): connectionless, best effort · **TCP** reliable · **UDP** fast
- **MSS = MTU − IP and TCP headers**
> Narration: To take the exam. TCP I P has four layers: application, transport, Internet and network access. Encapsulation goes from data to segment, packet, frame and bits. I P, from R F C seven hundred and ninety-one, is offline and best effort; TCP is reliable and U D P is fast. And the M S S is the M T U minus the IP and TCP headers.

## 02 - Physical, IP and TCP layers; NIC and router
*Spec:* `specs/IP Technology - 02 - Physical, IP and TCP layers; NIC and router.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Layers ==physical, IP and TCP==; NIC and router
*MAC TTL fragmentation 3-way handshake*
<sub>IP Technology · Topic 2</sub>
> Narration: Review of I P technology. Topic two: the physical layers, I P and TCP, with the network card and the router. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Physical layer and network card (NIC)
- The **physical layer** transmits **bits** over the medium: copper, fiber or radio
- The **NIC** connects the equipment to the network and works between **physical and link**
- The **MAC address** is **48 bits** (6 bytes, in hexadecimal): e.g. **00:1A:2B:3C:4D:5E**
- The first **24 bits** identify the **manufacturer (OUI)**
> Narration: The physical layer transmits bits over the medium: copper, fiber, or radio. The N I C, network card, connects the equipment to the network and works between the physical and link layers. The M A C address is forty-eight bits, six bytes in hexadecimal, and the first twenty-four bits identify the manufacturer, the O U I.

### IP layer: key fields of the IPv4 header
| field | Size | function |
|---|---|---|
| **Version** | 4 bits | IPv4 = 4 |
| **TTL** | 8 bits | **Lifetime**: drop 1 per router; When it reaches 0 it is discarded |
| **Protocolo** | 8 bits | What's inside: **6 = TCP**, **17 = UDP**, **1 = ICMP** |
| **Source/Destination IP** | 32 bits each | **logical** addresses |
| **Fragmentation** | Identification, flags and displacement | Split if packet exceeds **MTU** |

*Note:* The minimum header is 20 bytes
> Narration: I P header key fields version four. The version, four bits. The T T L, eight bits, goes down one in each router and, when it reaches zero, it is discarded. The protocol indicates what is inside: six is TCP, seventeen is U D P and one is I C M P. The source and destination IP addresses have thirty-two bits each. And fragmentation splits the packet if it exceeds M T U. The minimum header is twenty bytes.

### Router: hop-by-hop routing
1. **1. Receive the frame and extract the packet** — Read the destination IP
2. **2. Search the route table** — Choose the longest prefix match
3. **3. Decrease the TTL** — If it reaches 0, discard and send ICMP
4. **4. Forward through the output interface** — New frame with next hop MAC
> Narration: The router does hop-by-hop routing. One: receive the frame, extract the packet and read the destination IP. Two: Search the route table and choose the longest prefix match. Three: decrease the T T L; if it reaches zero, it discards and sends an I C M P message. And four: forwards through the exit interface, with a new frame with the M A C of the next hop.

### TCP: three-way handshake
1. **1. Client → Server: SYN** — Request connection with your initial sequence number
2. **2. Server → Client: SYN-ACK** — Accept and send your own sequence number
3. **3. Client → Server: ACK** — Confirm; the connection is established
> Narration: The TCP three-way handshake. One: the client sends Y Y N, requesting connection, with its initial sequence number. Two: The server responds Y Y N A C K: accepts and sends its own sequence number. And three: the client sends A C K, and the connection is established.

### What TCP provides and when to use UDP
**TCP (trusted)**
- **Sequence and ACK numbers**: order and delivery
- **Retransmission** of missed segments
- **Flow** (window) and **congestion** control
- For web, email, files
**UDP (fast)**
- **No connection** or confirmations
- **Lower delay** and only **8 bytes** header
- Tolerates **losses**; the delay is worse
- For **voice, video**, DNS, games
> Narration: TCP uses sequence numbers and confirmations to guarantee order and delivery, retransmits what was lost, and controls flow, windowing, and congestion. It is used for web, mail and files. U D P has no connection or confirmations, with less delay and a header of only eight bytes. Tolerates losses, but not delay. It is used in voice, video, D N S and games.

### Quiz: The MAC address has a size of:
- a) 32 bit
- b) 48 bit
- c) 64 bit
- d) 128 bit
**Correct: b** — MAC = 48 bits (6 bytes).

### Quiz: What is the correct order of TCP 3-way handshake?
- a) ACK, SYN, SYN-ACK
- b) SYN, ACK, SYN-ACK
- c) SYN-ACK, SYN, ACK
- d) SYN, SYN-ACK, ACK
**Correct: d** — SYN client → SYN-ACK server → ACK client.

### Quiz: When the TTL of a packet reaches 0, the router:
- a) Forwards it with higher priority
- b) It discards it and can send an ICMP
- c) It fragments it
- d) Convert it to UDP
**Correct: b** — TTL avoids infinite routing loops.

### Case study
**Prompt:** Route table of a router: 192.168.1.0/24 → LAN; 10.0.0.0/8 → R2; 0.0.0.0/0 → ISP. (1) Where does a packet go to 10.5.4.3? (2) And one at 8.8.8.8? (3) A packet with TTL 64 goes through 5 routers: what TTL does it have at the end? (4) An IP packet of 4,000 bytes (20 header) and MTU 1,500: how many fragments? ==Solve.==
**Solution:**
- (1) **10.0.0.0/8 → R2** (matches prefix)
- (2) **0.0.0.0/0 → ISP** (default route)
- (3) **64 − 5 = 59**
- (4) Payload **3 980 B**; each fragment carries **1,480 B** → **1,480 + 1,480 + 1,020 = 3 fragments**

### Exam summary
- **NIC** and **48-bit MAC** (OUI = manufacturer)
- **IP:** TTL goes down 1 per hop; protocol 6 = TCP, 17 = UDP; fragments according to **MTU**
- **Router:** longest prefix, TTL−1, forwards on the outgoing interface
- **TCP:** SYN → SYN-ACK → ACK, retransmit and control flow · **UDP:** fast, no guarantees
> Narration: To take the exam. The N I C has a forty-eight-bit M A C, whose O U I identifies the manufacturer. In I P, the T T L goes down one per hop, protocol six is TCP and seventeen U D P, and is fragmented based on the M T U. The router chooses the longest prefix, subtracts one from the T T L, and forwards on the outgoing interface. And TCP does S Y N, S Y N A C K and A C K, retransmit and control the flow; U D P is fast, without guarantees.

## 03 - IP addressing and segmentation (subnetting)
*Spec:* `specs/IP Technology - 03 - IP addressing and segmentation (subnetting).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### IP addressing and ==segmentation==
*Mask · CIDR · subnetting · VLSM · RFC 1918*
<sub>IP Technology · Topic 3</sub>
> Narration: Review of I P technology. Topic three: I P addressing and segmentation, or subnetting. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### IPv4 address and mask
- An IPv4 has **32 bits**: 4 octets in decimal (e.g. **192.168.10.37**)
- It has a **network** part and a **host** part.
- The **mask** marks how many bits are network: **/24 = 255.255.255.0**
- **CIDR** notation: **address/prefix** (e.g. 192.168.10.0/24)
> Narration: A version four IP address has thirty-two bits, written as four octets in decimal; for example, one hundred ninety-two point one hundred sixty-eight point ten point thirty-seven. It has a network part and a host part. The mask marks how many network bits are: bar twenty-four is two hundred fifty-five point two hundred fifty-five point two hundred fifty-five point zero. And the notation C I D R is address bar prefix.

### Subnet calculation
- Hosts per subnet: `2^h − 2` — h = host bits · network address and broadcast address are subtracted
- Obtained subnets: `2^n` — n = bits loaned to the host part
- block size: `256 − mask octet value` — Ex.: mask …192 → blocks of 64
> Narration: The hosts per subnet are two to the power of h minus two, where h are the host bits; the network address and the broadcast address are subtracted. The subnets obtained are two to the power of n, where n are the bits provided to the host part. And the block size is two hundred and fifty-six minus the mask octet value; For example, with a mask ending in one hundred ninety-two, the blocks are sixty-four.

### Most used prefixes
| Prefix | mask | Directions | Helpful hosts |
|---|---|---|---|
| **/24** | 255.255.255.0 | 256 | **254** |
| **/25** | 255.255.255.128 | 128 | **126** |
| **/26** | 255.255.255.192 | 64 | **62** |
| **/27** | 255.255.255.224 | 32 | **30** |
| **/28** | 255.255.255.240 | 16 | **14** |
| **/30** | 255.255.255.252 | 4 | **2** (point to point link) |

*Note:* Each additional bit of prefix halves the number of addresses
> Narration: The most used prefixes. Bar twenty-four: two hundred fifty-six addresses and two hundred fifty-four hosts. Bar twenty-five: one hundred twenty-eight and one hundred twenty-six. Bar twenty-six: sixty-four and sixty-two. Bar twenty-seven: thirty-two and thirty. Bar twenty-eight: sixteen and fourteen. And slash thirty: four addresses and two hosts, for point-to-point links. Each more bit of prefix halves the addresses.

### Private addresses (RFC 1918)
| block | Range | Historical class |
|---|---|---|
| **10.0.0.0/8** | 10.0.0.0 – 10.255.255.255 | A |
| **172.16.0.0/12** | 172.16.0.0 – 172.31.255.255 | B |
| **192.168.0.0/16** | 192.168.0.0 – 192.168.255.255 | C |

*Note:* They are not routed on the Internet: NAT is used to exit. Specials: 127.0.0.0/8 (loopback) and 169.254.0.0/16 (APIPA)
> Narration: The private addresses of the R F C one thousand nine hundred and eighteen are three: ten dot zero dot zero dot zero slash eight; one hundred seventy-two point sixteen bar twelve, which goes from sixteen to thirty-one; and one hundred ninety-two point one hundred sixty-eight bar sixteen. They are not routed on the Internet, so N A T is used to exit. Specials: one hundred twenty-seven slash eight is loopback, and one hundred sixty-nine point two hundred fifty-four slash sixteen is A P I P A.

### How to segment with VLSM
1. **1. Sort the subnets from largest to smallest** — Depending on the number of hosts required
2. **2. Choose the minimum prefix** — Smallest 2^h − 2 that covers the hosts
3. **3. Assign consecutive blocks** — Without overlapping, starting with the largest
4. **4. Calculate network, useful range and broadcast** — For each subnet
> Narration: How to segment with V L S M. One: order the subnets from largest to smallest, according to the required hosts. Two: Choose the minimum prefix whose two to the power of h minus two covers the hosts. Three: assign consecutive blocks, without overlapping, starting with the largest. And four: calculate the network, the useful range and the broadcast of each subnet.

### Quiz: How many useful hosts does a /27 subnet have?
- a) 14
- b) 62
- c) 30
- d) 32
**Correct: c** — 2^5 − 2 = 30 useful hosts.

### Quiz: Which of these addresses is private according to RFC 1918?
- a) 172.20.5.5
- b) 172.32.1.1
- c) 192.169.1.1
- d) 11.0.0.1
**Correct: a** — 172.16.0.0/12 covers 172.16 to 172.31.

### Quiz: The mask 255.255.255.192 is equivalent to the prefix:
- a) /24
- b) /25
- c) /27
- d) /26
**Correct: d** — 192 = 11000000 → 2 more bits about /24 → /26.

### Case study
**Prompt:** With the 192.168.10.0/24 network, subnets are needed for 100, 50, 20 and 2 hosts (link between routers). (1) What prefix for each one? (2) Allocate the blocks with VLSM. (3) Give the useful range and broadcast of the 100 hosts. (4) What is the network of 192.168.10.130/26? ==Solve.==
**Solution:**
- (1) 100 → **/25** (126) · 50 → **/26** (62) · 20 → **/27** (30) · 2 → **/30** (2)
- (2) **.0/25** · **.128/26** · **.192/27** · **.224/30** (all in 192.168.10.x)
- (3) **192.168.10.1 – .126**; broadcast **192.168.10.127**
- (4) Bloques de 64 → **192.168.10.128/26**

### Exam summary
- **IPv4:** 32 bits · **mask/CIDR** (/24 = 255.255.255.0)
- **Hosts = 2^h − 2** · **subnets = 2^n** · block = 256 − mask octet
- **Privadas (RFC 1918):** 10/8, 172.16/12, 192.168/16
- **VLSM:** from highest to lowest, consecutive blocks without overlapping
> Narration: To take the exam. I P v four is thirty-two bits, with mask and C I D R notation. The hosts are two to the power of h minus two, the subnets are two to the power of n, and the block is two hundred and fifty-six minus the octet of the mask. The private ones are ten bar eight, one hundred seventy-two point sixteen bar twelve and one hundred ninety-two point one hundred sixty-eight bar sixteen. And in V L S M it is assigned from highest to lowest, with consecutive blocks without overlapping.

## 04 - Security in IP networks- ACL, VLAN and VPN
*Spec:* `specs/IP Technology - 04 - Security in IP networks- ACL, VLAN and VPN.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Security in IP networks: ==ACL, VLAN and VPN==
*Traffic filtering · logical segmentation · tunnels*
<sub>IP Technology · Topic 4</sub>
> Narration: I P technology review. Topic four: security in I P networks with A C L, V LAN and V P N. This video is based on the course program, without class slides. Then, three exam-type questions and an applied case.

### Access Control Lists (ACLs)
**Standard ACL**
- Filter only by **source IP**
- Numbering **1–99** (and 1300–1999)
- It is placed **close to the destination**
- Simple, but not very granular
**extended ACL**
- Filter by **origin, destination, protocol and port**
- Numbering **100–199** (and 2000–2699)
- It is placed **close to the origin**
- **granular** traffic control
> Narration: The standard A C L filters only by source I P, numbered from one to ninety-nine, and placed near the destination. It's simple, but not very granular. The extended A C L filters by origin, destination, protocol, and port, numbered from one hundred to one hundred and ninety-nine, and is placed near the origin. Gives granular control of traffic.

### Rules of operation of an ACL
- It is evaluated **top down**; **first match** applies
- At the end there is an **implicit deny** (deny any): what is not allowed is **blocked**
- It is applied by **interface and direction** (**in** or **out**)
- Use **wildcard mask** (reverse): **/24 → 0.0.0.255**; to computer: **host**
> Narration: An A C L is evaluated from top to bottom and the first match is applied. At the end there is an implicit deny: what is not allowed is blocked. It is applied per interface and in one direction, input or output. And it uses a wildcard mask, the reverse: a bar twenty-four is zero dot zero dot zero dot two hundred and fifty-five, and a single team is indicated by the word host.

### Extended ACL Example (Cisco Style)
| line | effect |
|---|---|
| access-list 101 **permit tcp** 192.168.10.0 0.0.0.255 any **eq 80** | Allows **HTTP** from network 192.168.10.0/24 |
| access-list 101 **permit tcp** 192.168.10.0 0.0.0.255 any **eq 443** | Allow **HTTPS** from that network |
| *(deny ip any any implicit)* | Everything else is **locked** |
| interface g0/0 → **ip access-group 101 in** | **Applies** to the interface, input direction |

*Note:* Important order: most specific rules first
> Narration: Example of extended A C L. The first line allows H T T P, port eighty, from the network one hundred ninety two point one hundred sixty eight point ten point zero slash twenty four. The second allows H T T P S, port four hundred and forty-three. Everything else is blocked by the implicit deny. And it is applied in the interface with ip access group one hundred and one in. Order matters: the most specific rules go first.

### VLAN: logical segmentation
**What is a VLAN?**
- Splits **a physical switch** into **several logical networks**
- Each VLAN is its own **broadcast domain**
- Improves **security** and **performance**
- Between VLANs **routing** is needed (router or layer 3 switch)
**802.1Q and trunking**
- **Access port:** one VLAN, untagged
- **Trunk port:** multiple VLANs on a link
- **802.1Q** inserts a **4-byte tag**
- **12-bit VID** → **4,094** Usable VLANs
> Narration: A LAN V divides a physical switch into several logical networks. Each LAN V is its own broadcast domain, improving security and performance, and between LAN Vs routing is needed, with a router or a layer three switch. With 802 point 1 Q: An access port belongs to a LAN V, untagged; A trunk port carries multiple LAN Vs on one link. 802 dot 1 Q inserts a four-byte tag, with a twelve-bit V I D: four thousand ninety-four usable LAN Vs.

### VPN: virtual private network
| guy | Join | Characteristics |
|---|---|---|
| **Site-to-site** | **Two networks** (site to site), between routers or firewalls | **permanent** tunnel; users **do not install** anything |
| **Acceso remoto** | **A user** with their equipment on the company network | Tunnel **on demand** with **VPN client** or browser |

*Note:* The tunnel encapsulates the traffic and protects it (confidentiality and integrity) over a public network
> Narration: The V P N, virtual private network, can be site to site, which joins two networks from headquarters to headquarters, between routers or firewalls, with a permanent tunnel and without users installing anything. Or remote access, which joins a user to the company network, with an on-demand tunnel, with a VPN client or a browser. The tunnel encapsulates the traffic and protects it, with confidentiality and integrity, over a public network.

### Quiz: A standard ACL filters traffic based on:
- a) destination IP
- b) IP source
- c) TCP port
- d) Application protocol
**Correct: b** — The standard only considers the source IP.

### Quiz: If no rules in an ACL match a packet, this is:
- a) Permitted
- b) Forwarded via another route
- c) Blocked by implicit deny
- d) Fragmented
**Correct: c** — Every ACL ends with an implicit deny.

### Quiz: What standard labels frames to carry multiple VLANs over a trunk?
- a) 802.3
- b) 802.11
- c) 802.1Q
- d) 802.1X
**Correct: c** — 802.1Q adds the VLAN tag.

### Case study
**Prompt:** There are two VLANs: Sales (192.168.10.0/24) and Systems (192.168.20.0/24). Telnet (TCP 23) from Sales to server 10.0.0.5 should be blocked and the rest allowed. (1) What wildcard does 192.168.10.0/24 use? (2) Write the ACL. (3) Where is it placed? (4) How many VLANs does the 12-bit VID support? ==Solve.==
**Solution:**
- (1) **0.0.0.255**
- (2) **deny tcp 192.168.10.0 0.0.0.255 host 10.0.0.5 eq 23** → **permit ip any any**
- (3) **Extended, near origin** (Sales VLAN interface, in direction)
- (4) **2¹² = 4 096** valores → **4 094** utilizables

### Exam summary
- **ACL:** standard (source) vs extended (source, destination, port) · **implicit deny**
- **Wildcard** = reverse mask (/24 → 0.0.0.255)
- **VLAN:** logical broadcast domain · **802.1Q** trunk · VID 12 bits
- **VPN:** site-to-site vs remote access, with tunnels
> Narration: To take the exam. A C Ls can be standard, per origin, or extended, per origin, destination, and port, and end with an implicit deny. The wildcard is the reverse mask. A LAN V is a logical broadcast domain, with trunk 802 point 1 Q and twelve-bit V I D. And the V P N can be site to site or remote access, with tunnels.

## 05 - Cryptography in networks, secure protocols and firewalls
*Spec:* `specs/IP Technology - 05 - Cryptography in networks, secure protocols and firewalls.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Cryptography== in networks, secure protocols and firewalls
*AES · RSA · hash · TLS · SSH · IPsec · firewall · DMZ*
<sub>IP Technology · Topic 5</sub>
> Narration: Technology review I P. Topic five: cryptography in networks, secure protocols and firewalls. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Security services
| Service | What guarantees | Typical mechanism |
|---|---|---|
| **Confidencialidad** | Only the recipient **reads** the message | **Cifrado** |
| **Integridad** | The message was **not altered** | **Hash**, HMAC |
| **Authentication** | **Who is** the issuer is verified | **Certificates**, signature, passwords |
| **No repudio** | The sender **cannot deny** having sent | **Firma digital** |

*Note:* They are complemented by availability (the service remains accessible)
> Narration: Confidentiality ensures that only the recipient reads the message, with encryption. Integrity, that the message was not altered, with hash or H M A C. Authentication verifies who the sender is, with certificates, signatures or passwords. And non-repudiation prevents the issuer from denying having sent, with a digital signature. They are complemented by availability.

### Symmetric vs asymmetric encryption
**Symmetric (AES)**
- **A single shared key** to encrypt and decrypt
- **Very fast**: suitable for large volumes
- **AES:** **128-bit** blocks, **128, 192 or 256-bit keys**
- Problem: **distribute key** securely
**Asymmetric (RSA)**
- **Key pair:** **public** and **private**
- **Slower**: used for **keys and signatures**
- Encrypt with the recipient's **public** → only he decrypts with his **private**
- **Signature:** it is signed with the **private**, it is verified with the **public**
> Narration: Symmetric encryption, like A E S, uses a single shared key to encrypt and decrypt. It is very fast and is suitable for large volumes. A E S works with blocks of one hundred and twenty-eight bits and keys of one hundred twenty-eight, one hundred ninety-two or two hundred and fifty-six bits. Your problem is distributing the key securely. Asymmetric, like R S A, uses a pair of keys, public and private. It is slower, and is used for keys and signatures. It is encrypted with the recipient's public and only he decrypts with his private. And to sign, you sign with the private one and verify it with the public one.

### Hash and integrity
- A **hash** function converts any message into a **fixed size digest**
- It is **one-way**: it cannot be reversed
- A minor change to the message produces a **completely different hash**
- **SHA-256** → **256-bit** summary; **MD5** and **SHA-1** are no longer safe
> Narration: A hash function converts any message into a fixed-size digest. It is one-way: it cannot be reversed. A minor change to the message produces a completely different hash. S H A two hundred and fifty-six gives a summary of two hundred and fifty-six bits; M D five and S H A one are no longer safe.

### Secure protocols
| protocol | Capa / puerto | function |
|---|---|---|
| **TLS / HTTPS** | Transport-application · **443** | Encrypt the website: **authenticates the server** with **certificate** and negotiates a **session key** |
| **SSH** | Application · **22** | **Secure Remote Access** (replaces Telnet) |
| **IPsec** | **network** layer | **AH:** integrity and authentication · **ESP:** encryption + integrity |

*Note:* IPsec – transport mode: protects only the payload · tunnel mode: encapsulates the entire packet (VPN)
> Narration: T L S, in H T T P S, uses port four hundred and forty-three: it encrypts the web, authenticates the server with a certificate and negotiates a session key. S S H, port twenty-two, is secure remote access and replaces Telnet. I P sec works at the network layer: A H gives integrity and authentication; E S P gives encryption more integrity. In transport mode it protects only the payload; In tunnel mode it encapsulates the entire packet, and is the one used by VPNs.

### Firewall and DMZ
| guy | How to filter | Features |
|---|---|---|
| **Packet filtering** | By **IP, port and protocol** (stateless) | Fast, but **limited** |
| **Stateful** | Track the **status of each connection** | Allow legitimate responses automatically |
| **Proxy / application** | Inspect the **content (layer 7)** | Safer, **slower** |
| **DMZ** | **intermediate** zone for public servers (web, mail) | If a server goes down, the **internal network is still protected** |

*Note:* Typically: Internet → firewall → DMZ → firewall → internal network
> Narration: Packet filtering decides by I P, port and protocol, stateless: it is fast, but limited. Stateful tracks the state of each connection and allows legitimate responses automatically. The proxy, or application, inspects the content at layer seven: it is more secure, but slower. And the D M Z is an intermediate zone for public servers, such as web and email: if a server goes down, the internal network is still protected. Typical: Internet, firewall, D M Z, firewall and internal network.

### Quiz: Which algorithm is symmetric?
- a) RSA
- b) SHA-256
- c) Diffie Hellman
- d) AES
**Correct: d** — AES uses a single shared key.

### Quiz: To digitally sign a message, the sender uses:
- a) Your private key
- b) Your public key
- c) The receiver's public key
- d) a symmetric key
**Correct: a** — It is signed with the private one and verified with the public one.

### Quiz: Which IPsec mode encapsulates the entire original packet (typical for VPN)?
- a) tunnel mode
- b) Transport mode
- c) AH mode
- d) Hash mode
**Correct: a** — Tunnel mode creates a new IP header and protects the entire packet.

### Case study
**Prompt:** A company with 10 employees wants encryption between all peers. (1) How many symmetric keys are needed? (2) And how many asymmetric keys (pairs)? (3) Which protocol to use to manage a remote server, and which for a site-to-site VPN? (4) Where to locate the public web server? ==Solve.==
**Solution:**
- (1) **n(n − 1)/2 = 10 × 9 / 2 = 45 keys**
- (2) **n = 10 pairs** (20 keys: one public and one private per person)
- (3) **SSH** for administration · **IPsec in tunnel mode** for site-to-site VPN
- (4) In the **DMZ**, isolated from the internal network

### Exam summary
- **Services:** confidentiality, integrity, authentication, non-repudiation
- **AES** (symmetric, fast) · **RSA** (asymmetric, keys and signatures) · **SHA-256** (hash)
- **TLS/HTTPS 443 · SSH 22 · IPsec** (AH, ESP; transport and tunnel)
- **Firewall:** packets, stateful, proxy · **DMZ** for public servers
> Narration: To take the exam. The services are confidentiality, integrity, authentication and non-repudiation. A E S is symmetrical and fast; R S A is asymmetric, for keys and signatures; S H A two hundred fifty-six is hash. T L S, in H T T P S, uses port four hundred and forty-three; S S H, the twenty-second; and I P sec has A H and E S P, with transport and tunnel modes. And the firewall can be packet, stateful or proxy, with D M Z for public servers.

## 06 - Common attacks on IP networks
*Spec:* `specs/IP Technology - 06 - Common attacks on IP networks.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Attacks== common on IP networks
*Sniffers · spoofing · MITM · DoS/DDoS · countermeasures*
<sub>IP Technology · Topic 6</sub>
> Narration: I P technology review. Topic six: common attacks on I P networks and how to defend yourself. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Trackers (sniffers) and IP spoofing
**Sniffer (traffic capture)**
- **Captures packets** passing through the network (NIC in **promiscuous mode**)
- Exposes data **in the clear**: **HTTP, FTP, Telnet, SMTP**
- Legitimate diagnostic tools: **Wireshark, tcpdump**
- **passive** attack: difficult to detect
**IP spoofing**
- **The source IP** of the packet is forged
- Hides the attacker or **impersonates another team**
- Basis of **DoS attacks by reflection**
- Works better over **UDP** than over TCP (which requires the handshake)
> Narration: A sniffer captures packets passing over the network, with the card in promiscuous mode. It exposes data in the clear, such as H T T P, F T P, Telnet, and S M T P. Its tools are legitimate for diagnostics, such as Wireshark and tcpdump. It is a passive attack, difficult to detect. In IP spoofing, the source IP of the packet is forged. Hides the attacker or passes him off as another team. It is the basis of D or S reflection attacks, and works better over U D P than over TCP, which requires the handshake.

### ARP spoofing and man-in-the-middle (MITM) attack
1. **1. ARP does not authenticate responses** — Any computer can announce "this IP is my MAC"
2. **2. The attacker sends fake ARP responses** — Associate your MAC with the gateway IP
3. **3. Victims send their traffic to the attacker** — This is placed in the middle of the communication
4. **4. The attacker reads or modifies and forwards** — The victim hardly notices the change
> Narration: ARP spoofing and man-in-the-middle attack. One: ARP does not authenticate responses; Any computer can announce that an IP is its M A C. Two: the attacker sends fake ARP responses and associates its M A C with the IP of the gateway. Three: Victims send their traffic to the attacker, who places himself in the middle. And four: the attacker reads or modifies the traffic and forwards it, and the victim hardly notices the change.

### Denial of Service (DoS/DDoS) Attacks
| stroke | How it works | effect |
|---|---|---|
| **DoS** | Single origin **exhausts resources** or bandwidth | The service stops responding |
| **DDoS** | **Many coordinated origins** (**botnet**) | Much harder to block |
| **SYN flood** | Sends **many SYNs without completing** the 3-way handshake | The **semi-open connections** table is filled |
| **Amplification / reflection** | Small query with **false source IP (the victim)** to **DNS or NTP** servers | The **big response** floods the victim |

*Note:* Amplification factor = response size ÷ query size
> Narration: In a D or S, a single source exhausts resources or bandwidth and the service stops responding. In a D D or S there are many coordinated sources, a botnet, and it is much more difficult to block. In an S Y N flood, many S Y Ns are sent without completing the three-way handshake and the half-open connections table is filled. And in amplification or reflection, a small query with fake source I P, that of the victim, is sent to D N S or N T P servers, and the large response floods the victim. The amplification factor is the size of the response divided by that of the query.

### Countermeasures
| Threat | Countermeasure |
|---|---|
| **Sniffers** | **Encrypt** (TLS, SSH, IPsec); switches instead of hubs; **802.1X** |
| **IP spoofing** | **Ingress and egress filtering** (BCP 38), **uRPF**, ACL anti-spoofing |
| **ARP spoofing / MITM** | **Dynamic ARP Inspection**, **DHCP snooping**, VLAN, encryption |
| **DoS / SYN flood** | **SYN cookies**, **rate limits**, anti-DDoS services |
| **Detection** | **IDS** (detect and alert) **IPS** (online, **block**) |

*Note:* Plus: segmentation (VLAN, DMZ), patching and least privilege
> Narration: Countermeasures. For sniffers: encrypt, with T L S, S S H and I P sec, use switches instead of hubs and 802 point 1 For ARP spoofing: Dynamic ARP Inspection, D H C P snooping, V LAN and encryption. For D o S and S Y N flood: S Y N cookies, rate limits and anti D D o S services. And for detection: the I D S detects and alerts; the I P S is online and blocking. Plus: segmentation, patching, and least privilege.

### Quiz: A SYN flood attack seeks:
- a) Steal passwords
- b) Encrypt traffic
- c) Exhausting resources with semi-open connections
- d) Impersonate MAC
**Correct: c** — Fills the connections table without completing the greeting.

### Quiz: The best defense against a sniffer on a network that uses HTTP, FTP and Telnet is:
- a) Encrypt traffic (HTTPS, SFTP, SSH)
- b) Increase bandwidth
- c) Change the color of the cables
- d) Use more hubs
**Correct: a** — If the content is encrypted, the capture does not reveal data.

### Quiz: ARP spoofing allows the attacker to:
- a) Increase TTL
- b) Remove the firewall
- c) Change subnet mask
- d) Putting yourself in the middle of communication (MITM)
**Correct: d** — Associate your MAC with the IP of another computer.

### Case study
**Prompt:** An attacker sends 60-byte DNS queries with a fake source IP (the victim's); Each response is 3,000 bytes long. Generates 10 Mbps of queries. (1) Amplification factor? (2) Traffic received by the victim? (3) Why do you need to spoof IP? (4) Two countermeasures. ==Solve.==
**Solution:**
- (1) **3 000 ÷ 60 = 50×**
- (2) **10 Mbps × 50 = 500 Mbps**
- (3) So that the server **responds to the victim**, not the attacker
- (4) **Anti-spoofing filtering (BCP 38)** and **rate limiting / closing open resolvers**

### Exam summary
- **Sniffer:** captures clear traffic → **encrypt**
- **IP spoofing:** falsifies the origin → **ingress/egress filtering**
- **ARP spoofing/MITM:** Fake MAC → **DAI, DHCP snooping**
- **DoS/DDoS/SYN flood/amplification** → **SYN cookies, rate limits** · **IDS** detects, **IPS** blocks
> Narration: To take the exam. The sniffer captures traffic in the clear: it is combated by encryption. I P spoofing falsifies the origin: it is combated with ingress and egress filtering. ARP spoofing and M I T M use a false M A C: they are combated with D A I and D H C P snooping. D or S, D D or S, S Y N flood and amplification attacks are combated with S Y N cookies and rate limits. And the I D S detects; the I P S blocks.

## 07 - Network storage- SAN, iSCSI, NAS and RAID
*Spec:* `specs/IP Technology - 07 - Network storage- SAN, iSCSI, NAS and RAID.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Network storage: ==SAN, iSCSI, NAS and RAID==
*Blocks vs files · RAID levels · service continuity*
<sub>IP Technology · Topic 7</sub>
> Narration: Technology Review I P. Topic Seven: Network Storage, with S A N, i S C S I, N A S, and R A I D. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### NAS vs SAN
**NAS (Network Attached Storage)**
- Deliver **files** over the **LAN** (Ethernet/IP)
- Protocols: **NFS** (Linux/Unix) and **SMB/CIFS** (Windows)
- The **device manages** the file system
- **Easy and economical**; ideal for sharing documents
**SAN (Storage Area Network)**
- Deliver **blocks** (raw disks) over a **dedicated network**
- Technologies: **Fibre Channel** or **iSCSI**
- The **server** creates its own file system
- **High performance**; databases and virtualization
> Narration: The N A S delivers files over the L A N. It uses the N F S protocols, for Linux and Unix, and S M B or C I F S, for Windows. The device manages the file system. It is easy and economical, ideal for sharing documents. The S A N delivers blocks, that is, raw disks, over a dedicated network, with Fiber Channel or i S C S I. The server creates its own file system. Offers high performance: databases and virtualization.

### iSCSI: SCSI over TCP/IP
**Initiator → IP Network → target → LUN**
- **Initiator**: Server requesting the disk
- **IP Network**: Ethernet, TCP port 3260
- **target**: Storage offered by LUN
- **LUN**: It looks like local disk
*Advantage: uses existing Ethernet/IP infrastructure, cheaper than Fiber Channel*
> Narration: i S C S I transports S C S I commands over TCP I P. The initiator is the server that requests the disk. The IP network uses Ethernet and TCP port 3260. The target is storage, which offers logical drives, L U N. And the L U N is seen as a local disk. Your advantage: uses existing Ethernet and IP infrastructure, cheaper than Fiber Channel.

### RAID levels
| level | Technique | Useful capacity (n S disks) | Tolerated |
|---|---|---|---|
| **RAID 0** | **Striping** (distributes data) | **n × S** | **No** errors |
| **RAID 1** | **Espejo** (copia) | **S** (with 2 discs) | **1** disco |
| **RAID 5** | **Paridad distribuida** | **(n − 1) × S** (min. 3) | **1** disco |
| **RAID 6** | **Doble paridad** | **(n − 2) × S** (min. 4) | **2** discos |
| **RAID 10** | **Espejos + striping** | **n × S / 2** (min. 4) | **1** for each mirror |

*Note:* RAID 0 = performance RAID 1 = redundancy RAID 5 = balance
> Narration: RAID zero uses striping, spreads data: n-by-S capacity, and is not fault tolerant. RAID one is a mirror: S capacity with two disks, and tolerates one disk. RAID five uses distributed parity: capacity n minus one per S, with a minimum of three disks, and tolerates one disk. RAID six uses double parity: n minus two times S, and supports two disks. And RAID ten combines mirrors with striping: n by S between two, with a minimum of four disks, and tolerates one for each mirror. RAID zero is performance, RAID one is redundancy and RAID five is balance.

### Software RAID in GNU/Linux (mdadm)
| Task | Example command |
|---|---|
| **Create** a RAID 5 with 3 disks | `mdadm --create /dev/md0 --level=5 --raid-devices=3 /dev/sdb /dev/sdc /dev/sdd` |
| **See status** | `cat /proc/mdstat` · `mdadm --detail /dev/md0` |
| **Format and mount** | `mkfs.ext4 /dev/md0` → `mount /dev/md0 /data` |
| **Simulate a fault** and replace | `mdadm /dev/md0 --fail /dev/sdc` → `--remove` → `--add /dev/sde` |

*Note:* Course task 4: RAID storage with GNU/Linux
> Narration: Software RAID in GNU Linux, with m d a d m. To create a RAID five with three disks, use mdadm create, with level equal to five and the devices. To view the status, cat slash proc slash m d stat or mdadm detail. Then it is formatted with mkfs and mounted. And to simulate a failure, use fail, then remove and add with the replacement disk. It is task four of the course.

### Security, integrity and continuity of service
**Data protection**
- **RAID is not a backup**: protects against disk failure, not deletions or ransomware
- **3-2-1 Rule:** **3** copies, on **2** different media, **1** offsite
- **Encryption** of data and backups
- Access control and **integrity verification** (hash)
**Service continuity**
- **High Availability (HA):** **redundant** components (sources, routes, nodes)
- **RPO:** acceptable data loss (time)
- **RTO:** maximum time to **recover service**
- **Disaster recovery plan** and periodic testing
> Narration: RAID is not a backup: it protects against disk failure, not deletions or ransomware. The three two one rule: three copies, on two different media, one off site. Plus, data encryption and backups, access control, and hashing integrity verification. For continuity: high availability with redundant components such as sources, routes and nodes. The R P O is the acceptable data loss, in time. The R T O is the maximum time to recover service. And a disaster recovery plan, with periodic testing.

### Quiz: What is the main difference between NAS and SAN?
- a) NAS delivers files; SAN delivers blocks
- b) NAS uses only Fiber Channel
- c) SAN does not use network
- d) NAS delivers blocks; SAN delivers files
**Correct: a** — NAS = file level; SAN = block level.

### Quiz: With 5 1TB drives in RAID 5, the usable capacity is:
- a) 5 TB
- b) 3 TB
- c) 2,5 TB
- d) 4 TB
**Correct: d** — (n − 1) × S = 4 × 1 TB = 4 TB.

### Quiz: What RAID level distributes data without any redundancy?
- a) RAID 1
- b) RAID 0
- c) RAID 5
- d) RAID 10
**Correct: b** — RAID 0 is pure striping: more speed, no fault tolerance.

### Case study
**Prompt:** A company has 4 2 TB disks. (1) Usable capacity with RAID 0, RAID 5 and RAID 10. (2) Which one tolerates a failed disk without losing data? (3) What protocol and components would you use to offer the disk over the existing IP network? (4) Is RAID enough to protect against ransomware? ==Solve.==
**Solution:**
- (1) **RAID 0:** 4 × 2 = **8 TB** · **RAID 5:** 3 × 2 = **6 TB** · **RAID 10:** 4 × 2 / 2 = **4 TB**
- (2) **RAID 5** and **RAID 10** (RAID 0 tolerates neither)
- (3) **iSCSI**: server **initiator** and storage **target** with a **LUN**
- (4) **No**: **3-2-1 backup** required, ideally **offline**

### Exam summary
- **NAS:** files (NFS/SMB) · **SAN:** blocks, dedicated network (FC/iSCSI)
- **iSCSI:** SCSI over TCP/IP · initiator ↔ target · LUN
- **RAID 0** n·S · **RAID 1** S · **RAID 5** (n−1)·S · **RAID 10** n·S/2
- **RAID ≠ backup** (3-2-1) · HA, RPO and RTO
> Narration: To take the exam. N A S delivers files, with N F S and S M B; S A N delivers blocks, over a dedicated network, with Fiber Channel or i S C S I. i S C S I is S C S I over TCP I P, with initiator, target and L U N. RAID zero gives n for S; RAID one, S; RAID five, n minus one times S; and RAID ten, n by S between two. And RAID is not a backup: use the three two one rule, and think about high availability, R P O and R T O.

## 08 - Internet of Things (IoT)
*Spec:* `specs/IP Technology - 08 - Internet of Things (IoT).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Internet of Things ==Things (IoT)==
*Architecture · access technologies · MQTT and CoAP · challenges*
<sub>IP Technology · Topic 8</sub>
> Narration: Technology review I P. Topic eight: Internet of Things, I or T. This video is based on the course program, without class slides. Then, three exam-type questions and an applied case.

### Basic IoT Architecture
**Devices → Gateway → Grid → Cloud → Application**
- **Devices**: Sensors and actuators
- **Gateway**: Translate protocols and add
- **Grid**: Wi-Fi, cellular, LPWAN
- **Cloud**: Store and analyze
- **Application**: Panels and decisions
*Sensor: measures (temperature, humidity) Actuator: acts (valve, relay, motor)*
> Narration: The basic I or T architecture: the devices, with sensors and actuators; the gateway, which translates protocols and aggregates data; the network, which can be Wi Fi, cellular or L P W A N; the cloud, which stores and analyzes; and the application, with panels and decisions. The sensor measures, for example, temperature or humidity; The actuator acts, for example a valve, a relay or a motor.

### Common communication technologies
| technology | scope | speed | Consumption |
|---|---|---|---|
| **Wi-Fi** | ~100m | High (Mbps) | High |
| **BLE** | 10–100m | 1–2Mbps | **Very low** |
| **Zigbee** | 10–100 m (**malla**) | 250kbps | **Bajo** |
| **LoRaWAN** | **2–15 km** | 0.3–50kbps | **Very low** |
| **NB-IoT** | Cobertura **celular** | tens of kbps | **Bajo** |

*Note:* LPWAN (LoRaWAN, NB-IoT): long range, low speed, years of batteries. Uses: Wi-Fi cameras BLE wearables Zigbee home automation LoRaWAN agriculture NB-IoT meters
> Narration: Wi Fi: range of about one hundred meters, high speed, high consumption; It is used for cameras and home automation with power. B L E, Bluetooth low energy: ten to one hundred meters, one to two megabits, very low energy; for wearable devices and beacons. Zigbee, based on eight hundred two point fifteen point four: mesh topology, two hundred and fifty kilobits, low consumption; for lighting and sensors at home. LoRaWAN: range of kilometers, from zero point three to fifty kilobits, very low consumption; for agriculture and smart cities. Y N B I or T: cellular coverage, licensed spectrum, low consumption; for meters and tracking. L P W A N means long range, low speed, and years old batteries.

### Lightweight application protocols
**MQTT (publish/subscribe)**
- Use a central **broker**; clients **publish** and **subscribe** to **topics**
- Runs over **TCP**: port **1883** (**8883** with TLS)
- **QoS 0, 1 and 2** (at most once, at least once, exactly once)
- Minimum header of **2 bytes**; ideal for unstable networks
**CoAP (Constrained Application Protocol)**
- Model **client/server** type **REST** (GET, POST, PUT, DELETE)
- Runs over **UDP**: port **5683**
- Designed for **very limited devices**
- Supports **resource observation** and **multicast**
> Narration: MQTT uses a central broker: clients publish and subscribe to topics. It runs on TCP, port 1883, or 8883 with T L S. It has three levels of quality of service: zero, at most once; one, at least eleven; and two, exactly once. Its minimum header is two bytes; It is ideal for unstable networks. CoAP uses a REST-type client-server model, with GET, POST, PUT and DELETE. It runs on U D P, port five thousand six hundred and eighty-three. It is designed for very limited devices, and supports resource observation and multicast.

### IoT challenges
| challenge | problem | Mitigation |
|---|---|---|
| **Seguridad** | Default passwords, unpatched firmware, unencrypted traffic | **TLS**, unique credentials, **OTA updates**, **segmentation** (VLAN) |
| **Energy** | limited batteries | **Sleep Mode**, **Low Duty Cycle**, LPWAN |
| **Escalabilidad** | Thousands or millions of devices | **Brokers** and platforms in the **cloud**, IPv6 |
| **Interoperabilidad** | Multiple manufacturers and protocols | **Open **standards** and **gateways** |

*Note:* Course project: IoT integration into a resource management system
> Narration: I or T challenges. Security: default passwords, unpatched firmware and unencrypted traffic; it is mitigated with T L S, unique credentials, O T A updates, and segmentation. Power: limited batteries; mitigated by sleep mode, low duty cycle, and L P W A N. Scalability: thousands or millions of devices; with brokers and cloud platforms, and I P v six. And interoperability: multiple manufacturers; with open standards and gateways. The course project integrates I or T into a resource management system.

### Quiz: In MQTT, messages are exchanged via:
- a) A broker, through publication and subscription to topics
- b) A direct point to point connection
- c) To DNS server
- d) A stateless router
**Correct: a** — The broker receives what is published and distributes it to the subscribers.

### Quiz: For agricultural sensors dispersed over 5 km, with battery and little data, it is advisable to:
- a) Wi-Fi
- b) ethernet
- c) Classic Bluetooth
- d) LoRaWAN
**Correct: d** — LoRaWAN: long range, low consumption and low speed.

### Quiz: CoAP is characterized by using:
- a) TCP and publish/subscribe
- b) UDP and a REST type model
- c) ICMP
- d) SMTP
**Correct: b** — CoAP runs over UDP, port 5683, with GET/POST/PUT/DELETE.

### Case study
**Prompt:** A farm installs humidity sensors that send 100 bytes every 10 minutes; Each sensor has a 2,000 mAh battery and consumes an average of 0.1 mA. (1) How many messages per day? (2) How many bytes per day? (3) How long does the battery last? (4) What network technology and protocol do you suggest? ==Solve.==
**Solution:**
- (1) **24 × 6 = 144 messages** per day
- (2) **144 × 100 = 14,400 bytes** (≈ 14 KB) per day
- (3) **2,000 mAh ÷ 0.1 mA = 20,000 h ≈ 833 days ≈ 2.3 years**
- (4) **LoRaWAN** (long range, low power) and **MQTT** (lightweight, pub/sub)

### Exam summary
- **Architecture:** devices → gateway → network → cloud → application
- **Technologies:** Wi-Fi, BLE, Zigbee, **LoRaWAN**, **NB-IoT** (LPWAN: long range, low consumption)
- **MQTT** (TCP, pub/sub, broker, QoS 0/1/2) **CoAP** (UDP, REST type)
- **Challenges:** security, energy, scalability and interoperability
> Narration: To take the exam. The architecture is devices, gateway, network, cloud and application. The technologies are Wi Fi, B L E, Zigbee, LoRaWAN and N B I o T; The L P W A N give long range and low consumption. MQTT uses TCP with publish and subscribe, broker and quality of service zero, one and two; CoAP uses U D P with REST type model. And the challenges are security, energy, scalability and interoperability.

## 09 - Virtualization, containers and cloud computing
*Spec:* `specs/IP Technology - 09 - Virtualization, containers and cloud computing.json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### ==Virtualization==, containers and cloud
*Hypervisors · Docker · IaaS/PaaS/SaaS · cloud types · high availability*
<sub>IP Technology · Topic 9</sub>
> Narration: Technology review I P. Topic nine: virtualization, containers and cloud computing. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### Hypervisors: type 1 vs type 2
**Type 1 (bare-metal)**
- Installs **directly on the hardware**
- **Better performance and insulation**
- Examples: **VMware ESXi, KVM, Xen, Hyper-V**
- Use: **data centers** and production
**Type 2 (hosted)**
- Runs **on a host operating system**
- **More layers** → lower performance
- Examples: **VirtualBox, VMware Workstation**
- Use: **desktop, laboratory and tests**
> Narration: The type one, bare metal, hypervisor is installed directly on the hardware. Gives better performance and insulation. Examples: VMware E S X i, K V M, Xen and Hyper V. Used in data centers and production. Type two, hosted, runs on a host operating system. It has more layers, so less performance. Examples: VirtualBox and VMware Workstation. It is used in desktop, laboratory and testing.

### Virtual machines vs containers (Docker)
| Aspect | virtual machine | Container |
|---|---|---|
| **Operating system** | **Full guest OS** per VM | **Share host kernel** |
| **Size** | **Gigabytes** | **Megabytes** |
| **Arranque** | **Minutos** | **Segundos** |
| **Aislamiento** | **Strong** (virtual hardware) | **Minor** (namespaces and cgroups) |
| **Densidad** | Tens per server | **Hundreds** per server |

*Note:* Docker: Dockerfile → image → container Kubernetes orchestrates containers
> Narration: In a virtual machine, each has a complete guest operating system; the container shares the host kernel. The virtual machine weighs gigabytes and the container weighs megabytes. The virtual machine boots in minutes and the container in seconds. The isolation is strong in the virtual machine, due to the virtual hardware, and less in the container, which uses namespaces and cgroups. And the density: dozens of virtual machines per server, versus hundreds of containers. In Docker, a Dockerfile builds an image, and the image runs as a container. Kubernetes orchestrates containers.

### Cloud service models
| model | What it offers | Examples | The client manages |
|---|---|---|---|
| **IaaS** | **Infrastructure**: virtual servers, network, storage | AWS EC2, Azure VMs, Google Compute | **OS, runtime, application and data** |
| **PaaS** | **Platform** to develop and deploy | Heroku, Azure App Service, App Engine | **Application and data** |
| **SaaS** | **Software** ready to use | Gmail, Microsoft 365, Salesforce | **Use and configuration only** |

*Note:* From IaaS to SaaS the client manages less and less
> Narration: I a a S offers infrastructure: virtual servers, network and storage; for example A W S E C two, Azure V Ms. The client manages the operating system, runtime, application, and data. P a a S offers a platform to develop and deploy, such as Heroku or Azure App Service; the client manages the application and data. Y S a a S offers ready-to-use software, such as Gmail, Microsoft 365 or Salesforce; the client only uses and configures. From I to S to S to S, the client manages less and less.

### Cloud types and characteristics
| guy | Description |
|---|---|
| **Public** | From one provider, **shared among many clients** (AWS, Azure, GCP) |
| **Privada** | **Exclusive to an organization**, on-premises or hosted |
| **Hybrid** | **Public + private** connected; data and loads move between both |
| **Comunitaria** | Shared by **several organizations** with common interests |

*Note:* Features (NIST): On-demand self-service, network access, pooled resources, fast elasticity, and metered service
> Narration: Public cloud is from one provider and shared among many customers, such as A W S, Azure, and G C P. Private is exclusive to an organization, on-premises or hosted. The hybrid combines public and private, connected, and the loads move between both. And the community is shared by several organizations with common interests. According to the N I S T, the characteristics are on-demand self-service, network access, pooled resources, rapid elasticity, and metered service.

### High availability in distributed systems
**Techniques**
- **Redundancy** of servers, sources and links
- **Load balancer** that distributes traffic
- **Cluster and failover** (automatic switchover)
- **Replication** of data between sites or zones
**Availability and annual drop**
- **99%** → 3.65 days per year
- **99.9%** → **8.76 hours** per year
- **99.99%** → **52.6 minutes** per year
- **99.999%** → **5.26 minutes** per year
> Narration: High availability techniques are: redundancy of servers, sources and links; a load balancer that distributes traffic; a cluster with failover, that is, automatic switching; and data replication between sites or zones. Availability and annual decline: ninety-nine percent is three point sixty-five days a year; ninety-nine point nine, eight point seventy-six hours; ninety-nine point ninety-nine, fifty-two point six minutes; and ninety-nine point ninety-nine ninety-nine, five point twenty-six minutes.

### Quiz: Which of these is a type 1 (bare-metal) hypervisor?
- a) VirtualBox
- b) VMware Workstation
- c) Docker
- d) KVM
**Correct: d** — KVM (like ESXi, Xen and Hyper-V) runs directly on the hardware.

### Quiz: Containers differ from VMs because:
- a) They include a complete OS each
- b) They share the kernel of the host system
- c) They are always safer
- d) They only work in the cloud
**Correct: b** — That's why they are lighter and start in seconds.

### Quiz: Microsoft 365 or Gmail are examples of the model:
- a) IaaS
- b) PaaS
- c) SaaS
- d) DaaS
**Correct: c** — SaaS: software ready to be used by the customer.

### Case study
**Prompt:** A company wants to deploy 20 microservices and just upload their code without managing servers or OS. Your service must have 99.9% availability. (1) Which hypervisor would a vendor use in their data center? (2) Virtual machines or containers for microservices? (3) Which service model fits? (4) How many hours of downtime per year does 99.9% allow? ==Solve.==
**Solution:**
- (1) **Type 1 (bare-metal)**: KVM, ESXi or Xen
- (2) **Containers** (Docker), orchestrated with **Kubernetes**: light and fast
- (3) **PaaS**: only the **application and data** are managed
- (4) **0.1% × 8,760 h = 8.76 hours** per year

### Exam summary
- **Hypervisor type 1** (on hardware) · **type 2** (on an OS)
- **Container:** shares kernel, MB, seconds · **VM:** full OS, GB, minutes
- **IaaS** (infrastructure) · **PaaS** (platform) · **SaaS** (software)
- **Cloud:** public, private, hybrid, community · **HA:** redundancy, balancing, failover
> Narration: To take the exam. Hypervisor type one runs on hardware and type two runs on an operating system. The container shares the kernel, weighs megabytes, and boots in seconds; The virtual machine has a full operating system, weighs gigabytes, and boots in minutes. I a a S is infrastructure, P a a S platform and S a a S software. The cloud can be public, private, hybrid or community. And high availability uses redundancy, balancing and failover.

## 10 - Voice over IP (VoIP)
*Spec:* `specs/IP Technology - 10 - Voice over IP (VoIP).json` · **Note:** Based on course syllabus and general knowledge (no class slides)

### Voice over IP (==VoIP==)
*RTP/UDP · SIP · codecs · QoS · IP PBX*
<sub>IP Technology · Topic 10</sub>
> Narration: I P technology review. Topic ten, the last: voice over I P, or VoIP. This video is based on the course syllabus, without class slides. Then, three exam-type questions and an applied case.

### VoIP Principle
**Voice → Codec → Packaging → IP Network → Receiver**
- **Voice**: analog microphone signal
- **Codec**: Digitize and compress
- **Packaging**: RTP / UDP / IP
- **IP Network**: Package transport
- **Receiver**: Buffer, decode and play
*Voice travels in RTP packets over UDP; signaling (SIP) establishes the call*
> Narration: The principle of VoIP. The voice is the analog signal from the microphone. The codec digitizes and compresses it. It is then packetized with R T P, U D P and I P. The I P network carries the packets. And the receiver uses a buffer, decodes and plays. Voice travels in R T P packets over U D P; signaling, with S I P, establishes the call.

### Signaling and media transportation
**Signaling: SIP and H.323**
- **SIP** (Session Initiation Protocol): **text**, type HTTP; port **5060** (UDP/TCP), **5061** with TLS
- Messages: **REGISTER**, **INVITE**, **ACK**, **BYE**
- Responses: **100 Trying**, **180 Ringing**, **200 OK**
- **H.323**: **ITU-T** suite, older and more complex
**Media: RTP/RTCP**
- **RTP** (Real-time Transport Protocol) carries the **voice** over **UDP**
- Add **sequence number** and **time stamp**
- **RTCP** reports **quality** (loss, jitter)
- **dynamic** ports (e.g. 10000–20000)
> Narration: S I P, Session Initiation Protocol, is a text protocol, similar to H T T P, with port five thousand sixty, and five thousand sixty-one with T L S. Its messages are REGISTER, INVITE, ACK and BYE. The answers: one hundred Trying, one hundred eighty Ringing and two hundred O K. H three hundred and twenty-three is a suite of the older and more complex I T U T. R T P carries the voice over U D P. Adds sequence number and timestamp. R T C P reports the quality, with loss and jitter. And use dynamic ports, for example from ten thousand to twenty thousand.

### Basic SIP call
1. **1. REGISTER** — Phone registers to server/PBX
2. **2. INVITE → 180 Ringing → 200 OK** — Caller invites; destiny rings and answers
3. **3. ACK** — Confirm; RTP flow opens in both directions
4. **4. Conversation (RTP)** — Voice packets every 20 ms
5. **5. BYE → 200 OK** — Anyone ends the call
> Narration: A basic S I P call. One: R E G I S T E R; the phone registers to the server or P B X. Two: I N V I T E; The caller invites, the destination rings, with one hundred and eighty Ringing, and answers, with two hundred O K. Three: A C K, which confirms, and the R T P flow is opened in both directions. Four: the conversation, with voice packets every twenty milliseconds. And five: B Y E, with two hundred O K, and anyone ends the call.

### Voice codecs
| Codec | speed | Quality | Payload every 20 ms |
|---|---|---|---|
| **G.711** (PCM, µ-law/A-law) | **64 kbps** | High (telephone quality) | **160 bytes** |
| **G.729** | **8 kbps** | Good, with compression | **20 bytes** |
| **G.722** | 64kbps | Broadband (HD voice) | 160 bytes |
| **Opus** | 6–510 kbps (variable) | Very tall, adaptable | Variable |

*Note:* G.711 = 8,000 samples/s × 8 bits = 64 kbps (PCM)
> Narration: G point seven hundred eleven, P C M with mu law or A law: sixty-four kilobits, high quality, telephone quality, with one hundred and sixty bytes every twenty milliseconds. G point seven hundred and twenty-nine: eight kilobits, good quality with compression, with twenty bytes. G point seven hundred and twenty-two: sixty-four kilobits, broadband, HD voice D. Y Opus: six to five hundred and ten kilobits, variable, very high quality and adaptable. G seven hundred eleven is eight thousand samples per second times eight bits: sixty-four kilobits.

### Bandwidth per call
- Packets per second: `pps = 1 000 ms ÷ packetization interval` — 20 ms → 50 packets per second
- Size per package: `payload + 12 (RTP) + 8 (UDP) + 20 (IP) = payload + 40 bytes` — Ethernet adds 18 more bytes
- Bandwidth (IP layer): `G.711: 200 B × 8 × 50 = 80 kbps · G.729: 60 B × 8 × 50 = 24 kbps`
> Narration: Packets per second is one thousand milliseconds between the packetization interval: with twenty milliseconds, fifty packets per second. The size per packet is the payload plus twelve of R T P, eight of U D P and twenty of I P: payload plus forty bytes; Ethernet adds eighteen more. And the bandwidth at the I P layer: with G seven hundred eleven, two hundred bytes by eight by fifty, eighty kilobits; with G seven hundred twenty-nine, sixty bytes times eight times fifty, twenty-four kilobits.

### QoS for voice and IP PBX
| parameters | Recommended goal |
|---|---|
| **Latency (one way)** | **< 150 ms** (ITU-T G.114) |
| **Jitter** | **< 30 ms** (compensated with a *jitter buffer*) |
| **Packet Loss** | **< 1 %** |
| **Perceived quality (MOS)** | **4.0 – 4.5** good (scale of 1 to 5) |
| **PBX IP** | **Asterisk / FreePBX**: software switchboard; extensions, SIP trunks, IVR, queues |

*Note:* The voice is marked with DSCP EF (46) and prioritized in the network (QoS)
> Narration: For voice quality of service: latency in a direction of less than one hundred and fifty milliseconds, according to I T U T G point one hundred and fourteen. Jitter less than thirty milliseconds, which is compensated by a jitter buffer. Packet loss less than one percent. Perceived quality, M O S, from four to four point five, on a scale of one to five. And the P B X I P, like Asterisk or FreePBX, is a PBX software, with extensions, S I P trunks, I V R and queues. The voice is marked with D S C P E F, forty-six, and is prioritized on the network.

### Quiz: What protocol is used for signaling (establishing and terminating calls) in VoIP?
- a) SIP
- b) RTP
- c) DNS
- d) ICMP
**Correct: a** — SIP (INVITE, BYE…) establishes and ends sessions; RTP calls the shots.

### Quiz: The G.711 codec generates a speed of:
- a) 8kbps
- b) 16kbps
- c) 32kbps
- d) 64kbps
**Correct: d** — 8,000 samples/s × 8 bits = 64 kbps.

### Quiz: The maximum recommended one-way latency for voice is:
- a) 50ms
- b) 150ms
- c) 500ms
- d) 1s
**Correct: b** — ITU-T G.114: less than 150 ms one way.

### Case study
**Prompt:** An office will have 10 simultaneous calls with 20 ms packetization. (1) How many bytes is a G.711 packet at the IP layer? (2) Bandwidth per call? (3) Total of 10 calls with G.711 and with G.729 (60 B per packet)? (4) What protocols establish the call and transport the voice? ==Solve.==
**Solution:**
- (1) **160 + 40 = 200 bytes** per packet (RTP 12 + UDP 8 + IP 20)
- (2) **200 × 8 × 50 pps = 80 kbps** per call
- (3) **G.711: 10 × 80 = 800 kbps** · **G.729: 10 × (60 × 8 × 50 = 24 kbps) = 240 kbps**
- (4) **SIP** (INVITE, 200 OK, ACK, BYE) set; **RTP over UDP** carries voice

### Exam summary
- **VoIP:** digitized voice → **RTP/UDP/IP** packets; **SIP** (5060) or H.323 signaling
- **G.711 = 64 kbps** (160 B/20 ms) · **G.729 = 8 kbps** (20 B/20 ms)
- **Packet** = payload + **40 B** (RTP+UDP+IP) · G.711 ≈ **80 kbps** per call
- **QoS:** latency **< 150 ms**, jitter **< 30 ms**, loss **< 1%** · **PBX IP:** Asterisk/FreePBX
> Narration: To take the exam. VoIP digitizes voice and sends it in R T P, U D P and I P packets, with S I P signaling, port five thousand sixty, or H three hundred twenty three. G seven hundred eleven is sixty-four kilobits, and G seven hundred twenty-nine is eight. A packet is the payload plus forty bytes; G seven hundred eleven uses about eighty kilobits per call. And the quality of service requires latency less than one hundred and fifty milliseconds, jitter less than thirty, and loss less than one percent. The P B X I P can be Asterisk or FreePBX.

