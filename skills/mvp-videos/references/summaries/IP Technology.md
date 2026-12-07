<!-- hash: c99582c256e4 -->
# IP Technology — summary

All the videos in this course are based on the syllabus and on general knowledge, with no class slides.

## 01 - Introduction to TCP/IP and layered protocols
(source: general knowledge)

**Key concepts**
- TCP/IP has 4 layers and OSI has 7. Equivalences: Application (= OSI application, presentation and session: HTTP, HTTPS, DNS, FTP, SMTP); Transport (TCP, UDP); Internet (= OSI network: IP, ICMP, ARP*); Network access (= link and physical: Ethernet, Wi-Fi). ARP is usually placed between Internet and network access.
- IP is a network-layer protocol, connectionless and best-effort. It is defined in RFC 791 (predecessor: RFC 760). RFCs are published by the IETF. IP guarantees neither delivery, nor order, nor the absence of duplicates; TCP takes care of that.
- Encapsulation: data (application) → TCP segment or UDP datagram (adds ports) → packet (adds IP) → frame (adds MAC) → bits.
- TCP: connection-oriented (3-way handshake), reliable (acknowledges, retransmits and orders), with flow and congestion control. It is used for the web, email and file transfers.
- UDP: connectionless, no acknowledgements, lower delay and a smaller header. It is used for DNS, voice, video and games.
- `MSS = MTU − cabecera IP (20) − cabecera TCP (20)`. With Ethernet: MTU 1 500 → MSS 1 460.

**Rules applicable to a software product**
- Choose the transport for each channel according to what it needs: TCP when delivery and order matter (API, files), UDP when latency matters more than loss (voice, video, short queries). Document the choice for each channel.
- Compute the number of segments for large sends with the MSS (MTU − 40 bytes), not with the MTU.

**Suggested artifacts**
- TCP/IP ↔ OSI table with the protocols the product uses.
- Encapsulation diagram (data → segment → packet → frame → bits).
- Calculation: 4 000 B ÷ 1 460 = 2,74 → 3 segments (1 460 + 1 460 + 1 080).

## 02 - Physical, IP and TCP layers; NIC and router
(source: general knowledge)

**Key concepts**
- The physical layer transmits bits over copper, fiber or radio. The NIC works between the physical layer and the link layer.
- The MAC address has 48 bits (6 bytes in hexadecimal, e.g. 00:1A:2B:3C:4D:5E). The first 24 bits are the OUI, which identifies the manufacturer.
- IPv4 header fields: Version (4 bits, value 4); TTL (8 bits, decreases by 1 per router and the packet is discarded when it reaches 0); Protocol (8 bits: 6 = TCP, 17 = UDP, 1 = ICMP); source and destination IP (32 bits each); fragmentation fields (identification, flags, offset) for when the MTU is exceeded. The minimum header is 20 bytes long.
- The router: (1) extracts the packet and reads the destination IP; (2) picks the longest prefix match from the routing table; (3) decrements the TTL and, if it reaches 0, discards the packet and sends ICMP; (4) forwards it in a new frame toward the MAC address of the next hop.
- 3-way handshake: SYN (client, with its initial sequence number) → SYN-ACK (server) → ACK (client).
- TCP uses sequence numbers and ACK, retransmission, flow control (window) and congestion control. The UDP header is 8 bytes long; UDP tolerates loss but not delay.
- Fragmentation: payload = 4 000 − 20 = 3 980 B; each fragment carries 1 480 B → 1 480 + 1 480 + 1 020 = 3 fragments.

**Rules applicable to a software product**
- When the product or its infrastructure defines routes, include a default route (0.0.0.0/0) and resolve with the longest prefix.
- Product connections that require reliable delivery use TCP. Anything delay-sensitive that tolerates loss uses UDP.

**Suggested artifacts**
- Sequence diagram of the SYN / SYN-ACK / ACK handshake.
- Routing table exercise: 10.5.4.3 → 10.0.0.0/8 (R2); 8.8.8.8 → 0.0.0.0/0 (ISP).
- TTL calculation (64 − 5 = 59) and fragment calculation.

## 03 - IP addressing and segmentation (subnetting)
(source: general knowledge)

**Key concepts**
- An IPv4 address has 32 bits in 4 octets, with a network part and a host part. The mask indicates the network bits (/24 = 255.255.255.0). CIDR notation: address/prefix.
- Formulas: usable hosts = `2^h − 2` (the network address and the broadcast address are subtracted); subnets = `2^n` (n = borrowed bits); block size = `256 − octeto de la máscara` (mask …192 → blocks of 64).
- Prefixes: /24 = 254 hosts, /25 = 126, /26 = 62, /27 = 30, /28 = 14, /30 = 2 (point-to-point link). Each extra prefix bit halves the number of addresses.
- Private addresses (RFC 1918): 10.0.0.0/8, 172.16.0.0/12 (172.16 to 172.31) and 192.168.0.0/16. They are not routed on the Internet and leave through NAT. Special addresses: 127.0.0.0/8 (loopback) and 169.254.0.0/16 (APIPA).
- VLSM: (1) sort the subnets from largest to smallest; (2) choose the smallest prefix that covers the hosts; (3) assign consecutive blocks without overlapping them; (4) compute the network, the usable range and the broadcast address of each one.

**Rules applicable to a software product**
- The deployment's internal networks use RFC 1918 ranges, and each subnet has a documented VLSM plan with no overlapping blocks.
- If the product validates or classifies IPs, treat exactly 10/8, 172.16/12 and 192.168/16 as private, and separately loopback (127/8) and APIPA (169.254/16).

**Suggested artifacts**
- Addressing table with the network, prefix, usable range and broadcast address of each subnet.
- VLSM calculation on 192.168.10.0/24: .0/25 (100 hosts), .128/26 (50), .192/27 (20), .224/30 (2). The 100-host subnet has the usable range .1–.126 and the broadcast address .127.

## 04 - IP network security: ACL, VLAN and VPN
(source: general knowledge)

**Key concepts**
- Standard ACL: filters only by source IP, is numbered 1–99 (and 1300–1999) and is placed close to the destination.
- Extended ACL: filters by source, destination, protocol and port, is numbered 100–199 (and 2000–2699) and is placed close to the source.
- How it works: it is evaluated from top to bottom and the first match wins; at the end there is an implicit deny (deny any); it is applied per interface and direction (in/out); it uses a wildcard mask (/24 → 0.0.0.255; a single host: `host`). The most specific rules go first.
- Example: `access-list 101 permit tcp 192.168.10.0 0.0.0.255 any eq 80` / `eq 443` and then `ip access-group 101 in`.
- VLAN: several logical networks on one physical switch, each with its own broadcast domain. Moving from one VLAN to another requires a router or a layer-3 switch. An access port carries one untagged VLAN; a trunk carries several. 802.1Q adds a 4-byte tag with a 12-bit VID → 4 094 usable VLANs.
- Site-to-site VPN: joins two networks with a permanent tunnel and requires nothing to be installed on the hosts. Remote-access VPN: a user connects on demand with a VPN client or from the browser. The tunnel provides confidentiality and integrity over a public network.

**Rules applicable to a software product**
- The deployment's network access rules (security groups or ACLs) end in deny all, and explicitly allow only the necessary ports (e.g. 80 and 443).
- Order filtering rules from most specific to most general, because the first match wins.
- Separate the segments (e.g. by function or environment) into different networks and control traffic between them with explicit rules.
- Remote administrative access to the infrastructure goes through a VPN, not through direct exposure.

**Suggested artifacts**
- ACL rule table with line, effect, interface and direction.
- VLAN and 802.1Q trunk diagram.
- Exercise: `deny tcp 192.168.10.0 0.0.0.255 host 10.0.0.5 eq 23` followed by `permit ip any any`, as an extended ACL on the Sales interface, in the in direction.

## 05 - Cryptography in networks, secure protocols and firewalls
(source: general knowledge)

**Key concepts**
- Security services: confidentiality (encryption), integrity (hash, HMAC), authentication (certificates, signatures, passwords) and non-repudiation (digital signature). They are complemented by availability.
- Symmetric encryption (AES): a single shared key, very fast, 128-bit blocks and 128, 192 or 256-bit keys. Its problem is distributing the key.
- Asymmetric encryption (RSA): a public/private key pair, slower; it is used to exchange keys and to sign. Data is encrypted with the recipient's public key. A signature is made with the private key and verified with the public key.
- Hash: a fixed-size digest, one-way and with an avalanche effect. SHA-256 produces 256 bits. MD5 and SHA-1 are no longer secure.
- Protocols: TLS/HTTPS on port 443 (authenticates the server with a certificate and negotiates a session key); SSH on 22 (replaces Telnet); IPsec at the network layer (AH = integrity and authentication; ESP = encryption and integrity; transport mode = protects only the payload; tunnel mode = encapsulates the whole packet and is the one VPNs use).
- Firewall: packet filtering (stateless, fast and limited); stateful (tracks each connection); proxy or application (inspects layer 7, more secure and slower). The DMZ is an intermediate zone for public servers. Typical layout: Internet → firewall → DMZ → firewall → internal network.
- Number of keys: symmetric = `n(n−1)/2` (10 people → 45); asymmetric = n pairs (10 pairs, 20 keys).

**Rules applicable to a software product**
- All external traffic goes over HTTPS/TLS on port 443 with a valid certificate. Do not expose plaintext protocols.
- Do not use MD5 or SHA-1 for integrity or security. Use SHA-256 or a stronger algorithm, and HMAC when the message needs to be authenticated.
- Encrypt bulk data with AES (128, 192 or 256-bit key). Reserve asymmetric encryption for key exchange and signatures.
- Remote administration of the servers is done over SSH (22). Telnet is forbidden.
- Public services go in a DMZ or in a separate public subnet, and the database and internal services are not reachable from the Internet.
- Actions that require non-repudiation carry a digital signature.

**Suggested artifacts**
- Table relating each security service to the mechanism that covers it in the product.
- Diagram Internet → firewall → DMZ → firewall → internal network.
- Key calculation with n(n−1)/2 versus n pairs.

## 06 - Common attacks on IP networks
(source: general knowledge)

**Key concepts**
- Sniffer: captures traffic with the NIC in promiscuous mode and exposes what travels in plaintext (HTTP, FTP, Telnet, SMTP). Wireshark and tcpdump are legitimate diagnostic tools. It is a passive attack and hard to detect.
- IP spoofing: forges the source IP. It is the basis of reflection DoS and works better over UDP than over TCP.
- ARP spoofing / MITM: ARP does not authenticate replies, so the attacker associates its MAC with the gateway IP and can read or modify traffic before forwarding it.
- DoS (a single source exhausts resources); DDoS (many sources, a botnet); SYN flood (fills the table of half-open connections); amplification or reflection (small queries to DNS or NTP with the victim's IP). `Factor de amplificación = tamaño de la respuesta ÷ tamaño de la consulta`.
- Countermeasures:
  - Sniffers: encrypt (TLS, SSH, IPsec), use switches instead of hubs, 802.1X.
  - IP spoofing: ingress and egress filtering (BCP 38), uRPF, anti-spoofing ACLs.
  - ARP spoofing / MITM: Dynamic ARP Inspection, DHCP snooping, VLANs, encryption.
  - DoS: SYN cookies, rate limits, anti-DDoS services.
  - Detection: the IDS detects and alerts; the IPS is inline and blocks.
  - In addition: segmentation, patches and least privilege.

**Rules applicable to a software product**
- No sensitive data travels in plaintext. Every channel (web, files, administration) is encrypted: HTTPS, SFTP, SSH.
- Public endpoints have rate limits per client or per IP, and the service sits behind anti-DDoS protection.
- Do not expose open DNS resolvers or UDP services that amplify responses.
- Apply least privilege and a patch policy to the product's servers.

**Suggested artifacts**
- Table threat → countermeasure applied to the product.
- Diagram of the ARP spoofing / MITM flow.
- Amplification calculation: 3 000 ÷ 60 = 50×; 10 Mbps × 50 = 500 Mbps.

## 07 - Network storage: SAN, iSCSI, NAS and RAID
(source: general knowledge)

**Key concepts**
- NAS: delivers files over the LAN with NFS or SMB/CIFS, and the device itself manages the file system. It is inexpensive and suitable for sharing documents.
- SAN: delivers blocks over a dedicated network (Fibre Channel or iSCSI), and the server creates its own file system. It offers high performance for databases and virtualization.
- iSCSI: SCSI commands over TCP/IP on port 3260. The initiator (server) accesses the target, which offers a LUN that looks like a local disk. It is less expensive than Fibre Channel.
- RAID with n disks of size S:

  | Level | Technique | Usable capacity | Tolerates |
  |---|---|---|---|
  | RAID 0 | striping | n·S | no failure |
  | RAID 1 | mirroring | S (with 2 disks) | 1 disk |
  | RAID 5 | parity | (n−1)·S, minimum 3 disks | 1 disk |
  | RAID 6 | dual parity | (n−2)·S, minimum 4 disks | 2 disks |
  | RAID 10 | mirrors + striping | n·S/2, minimum 4 disks | 1 per mirror |

- mdadm commands:
  - Create: `mdadm --create /dev/md0 --level=5 --raid-devices=3 /dev/sdb /dev/sdc /dev/sdd`.
  - Check the status: `cat /proc/mdstat` and `mdadm --detail /dev/md0`.
  - Format and mount: `mkfs.ext4 /dev/md0` and then `mount /dev/md0 /datos`.
  - Simulate a failure and replace the disk: `--fail`, `--remove` and `--add`.
- RAID is not a backup: it does not protect against deletions or ransomware. 3-2-1 rule: 3 copies, on 2 different media, 1 off-site. Encrypt the data and the backups, and verify their integrity with a hash.
- Continuity: high availability with redundant components. RPO = acceptable data loss, measured in time. RTO = maximum time to recover the service. Disaster recovery plan with periodic tests.

**Rules applicable to a software product**
- Database backups follow the 3-2-1 rule, with at least one copy off-site and, if possible, offline. Disk redundancy does not count as a backup.
- Encrypt the backups and verify their integrity with a hash.
- Define numeric RPO and RTO for the product, and test restoration periodically.
- Use block storage for the database and file storage for shared documents.

**Suggested artifacts**
- Table of RAID levels with their capacity and fault tolerance.
- Calculation with 4 disks of 2 TB: RAID 0 = 8 TB, RAID 5 = 6 TB, RAID 10 = 4 TB.
- 3-2-1 backup plan with its RPO and RTO.
- Test: simulate a disk failure with mdadm and restore a backup.

## 08 - Internet of Things (IoT)
(source: general knowledge)

**Key concepts**
- Architecture: devices (sensors that measure and actuators that act) → gateway (translates protocols and aggregates data) → network (Wi-Fi, cellular, LPWAN) → cloud (stores and analyzes) → application (dashboards and decisions).
- Access technologies:
  - Wi-Fi: about 100 m, high speed, high consumption.
  - BLE: 10–100 m, 1–2 Mbps, very low consumption.
  - Zigbee: 10–100 m in a mesh, 250 kbps, low consumption.
  - LoRaWAN: 2–15 km, 0,3–50 kbps, very low consumption.
  - NB-IoT: cellular coverage, tens of kbps, low consumption.
  - LPWANs offer long range, low speed and batteries that last for years.
- MQTT: publish/subscribe by topic through a broker. It runs over TCP on port 1883 (8883 with TLS), has QoS 0, 1 and 2 (at most once, at least once, exactly once) and a minimum header of 2 bytes.
- CoAP: REST model (GET, POST, PUT, DELETE) over UDP on port 5683, for very constrained devices. It supports resource observation and multicast.
- Challenges and mitigation:
  - Security: TLS, unique credentials, OTA updates, VLAN segmentation.
  - Energy: sleep mode, low duty cycle.
  - Scalability: cloud brokers, IPv6.
  - Interoperability: open standards and gateways.

**Rules applicable to a software product**
- If the product integrates devices, use MQTT with TLS (port 8883) and choose the QoS of each topic explicitly.
- Each device has unique credentials. Default passwords are not allowed.
- The product includes OTA firmware updates, and the devices sit in an isolated network segment.

**Suggested artifacts**
- Diagram devices → gateway → network → cloud → application.
- Comparison table of access technologies.
- Calculation with a 100 B message every 10 min: 144 messages per day = 14 400 B per day. The battery lasts 2 000 mAh ÷ 0,1 mA = 20 000 h ≈ 2,3 years.

## 09 - Virtualization, containers and cloud computing
(source: general knowledge)

**Key concepts**
- Type 1 hypervisor (bare-metal: ESXi, KVM, Xen, Hyper-V): installs on the hardware and gives better performance; it is used in production. Type 2 (VirtualBox, VMware Workstation): runs on a host OS; it is used for labs.
- A VM carries a complete OS, takes up GB, boots in minutes and offers strong isolation; dozens fit per server. A container shares the kernel, takes up MB, boots in seconds and isolates less (namespaces and cgroups); hundreds fit per server. Docker flow: Dockerfile → image → container. Kubernetes orchestrates the containers.
- Service models: IaaS (the customer manages OS, runtime, application and data; e.g. EC2), PaaS (manages application and data; e.g. Heroku, App Service, App Engine) and SaaS (use and configuration only).
- Cloud types: public, private, hybrid and community. Characteristics according to NIST: on-demand self-service, network access, pooled resources, rapid elasticity and measured service.
- High availability: redundancy, load balancer, failover cluster and replication across zones.
- Allowed annual downtime: 99 % = 3,65 days; 99,9 % = 8,76 h; 99,99 % = 52,6 min; 99,999 % = 5,26 min.

**Rules applicable to a software product**
- Package each service as a container image built from a versioned Dockerfile.
- If the team does not want to manage servers or OSs, deploy on PaaS.
- Set a numeric availability target (e.g. 99,9 % = 8,76 h of downtime per year) and design to meet it: redundancy, load balancer and failover.
- Replicate data across zones when the availability target requires it.

**Suggested artifacts**
- Comparison table VM versus container.
- IaaS/PaaS/SaaS table with what the customer manages in each case.
- Allowed downtime calculation: 0,1 % × 8 760 h = 8,76 h.
- Deployment diagram with load balancer and failover.

## 10 - Voice over IP (VoIP)
(source: general knowledge)

**Key concepts**
- Flow: voice → codec (digitizes and compresses) → RTP/UDP/IP → network → receiver (jitter buffer, decodes and plays back).
- SIP: text protocol similar to HTTP, on port 5060 (5061 with TLS). Messages: REGISTER, INVITE, ACK, BYE. Responses: 100 Trying, 180 Ringing, 200 OK. H.323 is the ITU-T suite, older and more complex.
- RTP carries voice over UDP with a sequence number and timestamp. RTCP reports loss and jitter. It uses dynamic ports (e.g. 10000–20000).
- Call: REGISTER → INVITE → 180 Ringing → 200 OK → ACK → RTP (one packet every 20 ms) → BYE → 200 OK.
- Codecs: G.711 (64 kbps, 160 B every 20 ms; 8 000 samples/s × 8 bits); G.729 (8 kbps, 20 B); G.722 (64 kbps, HD voice); Opus (6–510 kbps, variable).
- Bandwidth: `pps = 1 000 ms ÷ intervalo` (20 ms → 50 pps). Packet size = payload + 40 B (RTP 12 + UDP 8 + IP 20); Ethernet adds 18 B. Per call: G.711 = 80 kbps and G.729 = 24 kbps.
- QoS: one-way latency < 150 ms (ITU-T G.114), jitter < 30 ms, loss < 1 %, MOS between 4,0 and 4,5. Voice is marked with DSCP EF (46). As an IP PBX: Asterisk or FreePBX.

**Rules applicable to a software product**
- If the product carries voice or real-time traffic, the media goes over RTP/UDP, and signaling goes separately and encrypted (SIP with TLS on 5061).
- Define measurable real-time quality targets: one-way latency < 150 ms, jitter < 30 ms and loss < 1 %, and monitor them (RTCP).
- Size the bandwidth per call with payload + 40 B × 8 × pps.

**Suggested artifacts**
- Sequence diagram of a SIP call.
- Codec table.
- Calculation for 10 calls: G.711 = 800 kbps and G.729 = 240 kbps.
- QoS targets table.

## Application to the MVP
1. Require HTTPS/TLS (443) with a valid certificate on all external traffic and do not allow any plaintext channel (HTTP, FTP, Telnet). Administration is done only over SSH or VPN. (05, 06)
2. Use SHA-256 or a stronger algorithm for integrity (HMAC when authentication is needed) and AES to encrypt data. MD5 and SHA-1 are forbidden. (05)
3. The deployment's network rules end in «deny all» and open only the necessary ports. The database and internal services sit in a private network (RFC 1918), with no direct access from the Internet. (03, 04, 05)
4. Put rate limits on public endpoints and anti-DDoS protection in front of the service. (06)
5. Make 3-2-1 backups, encrypted and verified by hash. Define numeric RPO and RTO and test restoration. (07)
6. Set a measurable availability target (e.g. 99,9 % = 8,76 h of downtime per year) and add redundancy, load balancing and failover according to that target. (09)
7. Package the services in containers (versioned Dockerfile). If the team is small, deploy on PaaS. (09)
8. Choose and document the transport for each channel: TCP for data that needs reliable delivery, UDP only for real time that tolerates loss. (01, 02)
9. Only if the MVP integrates IoT or voice: MQTT over TLS (8883) with unique credentials and OTA for the devices, and voice QoS targets (< 150 ms, jitter < 30 ms, loss < 1 %). (08, 10)
