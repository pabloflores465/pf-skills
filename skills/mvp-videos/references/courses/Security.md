# Security

Videos: 10. Name in the specs: Security.

## 01 - Introduction to information security and the CIA triad
*Spec:* `specs/Security - 01 - Introduction to information security and the CIA triad.json` · Source: class slides

### Introduction to security and the ==CIA triad==
*Confidentiality · Integrity · Availability · data states*
<sub>Security · Topic 1</sub>
> Narration: Security review. Topic one: introduction to information security and the C I A triad. Then, three exam-style questions and an applied case.

### What is information security?
- That **functionality is not affected** and that **no one and nothing is compromised** in a **transaction or data transfer**
- Applies to **every field**: banking, health, government, education, industry
- It relies on reports such as the **Verizon Data Breach Investigations Report (DBIR)**, which shows incidents in **all areas**
- Implication: **a lot of work and a shortage of technicians and professionals**
> Narration: Information security seeks to keep functionality from being affected and to ensure that no one and nothing is compromised in a transaction or data transfer. It applies to every field: banking, health, government, education and industry. It relies on reports such as the Verizon Data Breach Investigations Report, which shows incidents in all areas. And the implication is that there is a lot of work and a shortage of technicians and professionals.

### The CIA triad
| Pillar | What it guarantees | Typical threat | Typical control |
|---|---|---|---|
| **Confidentiality** | Only **authorized** parties access the information | Data leak, espionage | **Encryption**, access control |
| **Integrity** | The information **is not altered** without authorization | Modification of data or software | **Hash**, signatures, version control |
| **Availability** | Systems and data **are accessible** when needed | DoS, ransomware, failures | **Redundancy**, backups, DRP |

*Note:* CIA = Confidentiality, Integrity, Availability
> Narration: Confidentiality guarantees that only authorized parties access the information; the threat is a data leak or espionage; the typical control is encryption and access control. Integrity guarantees that the information is not altered without authorization; the threat is modification of data or software; the control is hashes, signatures and version control. And availability guarantees that systems and data are accessible when needed; the threat is D or S, ransomware or failures; the control is redundancy, backups and the recovery plan.

### Data states: where security must exist
1. **1. At rest (source)** — Stored on disk or in a database: disk encryption and access control
2. **2. In transit** — Traveling over the network to the destination: TLS, VPN
3. **3. At rest at the destination** — Stored again at the destination: same controls as at the source
> Narration: Data states. One: at rest at the source, stored on disk or in a database; protected with disk encryption and access control. Two: in transit, traveling over the network to the destination; protected with T L S and V P N. And three: at rest at the destination, stored again; with the same controls as at the source. Security must cover all three states.

### Why security is hard
**System evolution**
- **Mainframe:** it was never expected to be **interconnected**
- **Client–server:** the client requests and the server responds
- **Large network and Internet:** the attack surface grows
- Security was added **afterwards**, not in the initial design
**Key questions: who, when, to whom?**
- **Authentication:** answers **who** it is
- **Access control:** what it **can do** and **when**
- **Process isolation:** prevents one from affecting another
- Applies to **software integrity**, **data integrity** and **access control**
> Narration: In system evolution, the mainframe was never expected to interconnect. In client–server, the client requests and the server responds. With large networks and the Internet, the attack surface grows. And security was added afterwards, not in the initial design. The key questions are who, when and to whom. Authentication answers who it is. Access control defines what it can do and when. Process isolation prevents one from affecting another. And all of this applies to software integrity, data integrity and access control.

### Course projects
- **Project 1:** simple attack on a default web page: **dynamic SQL injection**
- **Project 2:** **manual spoofing**
- **Project 3:** **Wi-Fi cracking** (WEP/WPA)
- Always in **authorized laboratory environments**: it is **offensive security for defensive purposes**
> Narration: The course projects. Project one: a simple attack on a default web page, with dynamic S Q L injection. Project two: manual spoofing. And project three: Wi Fi cracking, W E P and W P A. Always in authorized laboratory environments: it is offensive security for defensive purposes.

### Quiz: An attacker modifies the amount of a bank transfer while it travels over the network. Which CIA pill is violated?
- a) Confidentiality
- b) Availability
- c) Authenticity
- d) Integrity
**Correct: d** — The information was altered without authorization: integrity.

### Quiz: A denial-of-service (DoS) attack primarily affects:
- a) Availability
- b) Confidentiality
- c) Integrity
- d) Non-repudiation
**Correct: a** — It prevents users from accessing the service.

### Quiz: Which of these is NOT a data state that must be protected?
- a) At rest at the source
- b) In transit
- c) At rest at the destination
- d) In colors
**Correct: c** — The states are: at rest (source), in transit and at rest at the destination.

### Case study
**Prompt:** Classify each incident by CIA pill: (1) an employee reads salaries without permission; (2) an attacker changes the price of a product in the database; (3) ransomware encrypts the servers and the store cannot open; (4) in what state is an email while it travels over the Internet and how is it protected? ==Solve.==
**Solution:**
- (1) **Confidentiality**: unauthorized access to information
- (2) **Integrity**: data altered without authorization
- (3) **Availability**: the service is not accessible
- (4) **In transit**: protected with **TLS/VPN** (encryption)

### Exam summary
- **Security:** functionality is not affected and nothing and no one is compromised
- **CIA:** Confidentiality · Integrity · Availability
- **Data states:** at rest (source) · in transit · at rest (destination)
- **Projects:** SQL injection, manual spoofing, Wi-Fi cracking
> Narration: For the exam. Security seeks to keep functionality from being affected and to ensure that nothing and no one is compromised. The C I A triad is confidentiality, integrity and availability. Data must be protected at rest at the source, in transit and at rest at the destination. And the projects are S Q L injection, manual spoofing and Wi Fi cracking.

## 02 - Software development security and web attacks
*Spec:* `specs/Security - 02 - Software development security and web attacks.json` · Source: class slides

### Security in ==software development== and web attacks
*Integrity · CVE and 0-day · SQL Injection · XSS · CSRF · OWASP Top 10*
<sub>Security · Topic 2</sub>
> Narration: Security review. Topic two: security in software development and web attacks. Then, three exam-style questions and an applied case.

### Distributed applications: what to protect
| Aspect | What it means | Example |
|---|---|---|
| **Software integrity** | The program **is not altered** and does not trust client data | A **fake GPS** fools the app (Pokémon Go case) |
| **Data integrity** | Data **stays correct and up to date** | A price or balance **modified** without authorization |
| **Access control** | Only those who **should** access, and **when they should** | **Expired session**, password change, last login |

*Note:* Evolution: mainframe → client–server → large networks: each step adds more attack points
> Narration: In distributed applications, three aspects must be protected. Software integrity: the program is not altered and does not trust client data; for example, a fake G P S that fools the app, as in the Pokémon Go case. Data integrity: data stays correct and up to date; for example, a price or balance modified without authorization. And access control: only those who should access, and when they should; for example, the expired session, the password change and the last login. From mainframe to client–server and to large networks, each step adds more attack points.

### Operating system and remote management
**What an OS does**
- **Processes:** start, run and finish
- **Memory:** allocates **CPU, memory and attention** to each process
- **Interrupts and drivers:** connect software with hardware
- **Interface:** **GUI** (graphical) or **CLI** (command line)
**Isolation and KVM**
- **Process isolation:** one process must not affect another
- **KVM / remote management** (iDRAC, iLO, IMM): controls the server **without a local GUI or CLI**
- Accessed over **IP**: it must be **protected and segmented**
- **Authentication:** answers the first question: **who?**
> Narration: An operating system manages processes, which start, run and finish; memory, allocating C P U, memory and attention to each process; interrupts and drivers, which connect software with hardware; and the interface, graphical or command line. Process isolation prevents one process from affecting another. K V M remote management, such as i D R A C, i L O and I M M, controls the server without a local interface; it is accessed over I P, so it must be protected and segmented. And authentication answers the first question: who.

### Vulnerabilities, CVE and 0-day
| concept | Definition |
|---|---|
| **Vulnerability** | **Weakness** that can be exploited |
| **CVE / CVSS** | **Public identifier** (CVE-AAAA-NNNN) / **severity from 0 to 10** |
| **Antivirus** | Detects known malware by **signature**, and by **heuristics** |
| **0-day** | Exploits a flaw **without a patch** (0 days to fix) |
| **Pentesting** | **Authorized** penetration test |

*Note:* A signature-based antivirus does NOT detect a 0-day: heuristics, patches and monitoring are needed
> Narration: A vulnerability is a weakness in software, hardware or configuration that can be exploited. The C V E is a public identifier for a vulnerability, with the format C V E, year, number. The C V S S is a severity score from zero to ten. Antivirus detects known malware by its signature, and also uses heuristics and behavior. A zero-day attack exploits a vulnerability without a patch: the vendor had zero days to fix it. And pentesting is an authorized penetration test to find flaws before an attacker does. A signature-based antivirus does not detect a zero-day: heuristics, patches and monitoring are needed.

### Classic web attacks and their defense
| attack | How it works | main defense |
|---|---|---|
| **SQL Injection** | User data is **concatenated** into a SQL query and alters its logic | **Parameterized queries**, validation and **least privilege** |
| **XSS** (Cross-Site Scripting) | A **malicious script** runs in **another victim's browser** (reflected, stored or DOM) | **Encode output**, validate input and **CSP** |
| **CSRF** | Forces the victim's **authenticated browser** to send an **unwanted action** | **Anti-CSRF tokens** and **SameSite** cookies |

*Note:* All three originate in trusting data that is not validated or in sessions that are not verified
> Narration: In SQL Injection, user data is concatenated into a S Q L query and alters its logic. The main defense: parameterized queries, validation and least privilege. In X S S, a malicious script runs in another victim's browser; it can be reflected, stored or D O M. The defense: encode output, validate input and C S P. And in C S R F, the victim's authenticated browser is forced to send an unwanted action. The defense: anti-C S R F tokens and SameSite cookies. All three originate in trusting data that is not validated or in sessions that are not verified.

### OWASP Top 10 (2021 edition)
**A01 – A05**
- **A01** Broken access control
- **A02** Cryptographic failures
- **A03** Injection (SQL, commands…)
- **A04** Insecure design
- **A05** Security misconfiguration
**A06 – A10**
- **A06** Vulnerable and outdated components
- **A07** Identification and authentication failures
- **A08** Software and data integrity failures
- **A09** Logging and monitoring failures
- **A10** SSRF (server-side request forgery)
> Narration: OWASP Top 10, twenty twenty-one edition. A zero one: broken access control. A zero two: cryptographic failures. A zero three: injection. A zero four: insecure design. A zero five: security misconfiguration. A zero six: vulnerable and outdated components. A zero seven: identification and authentication failures. A zero eight: software and data integrity failures. A zero nine: logging and monitoring failures. And A ten: S S R F, server-side request forgery.

### Quiz: The most effective defense against SQL injection is:
- a) Hiding the form
- b) Using parameterized queries (prepared statements)
- c) Changing the page color
- d) Increasing the password length
**Correct: b** — They separate the SQL code from user data.

### Quiz: A zero-day (0-day) attack is one that:
- a) Lasts zero seconds
- b) Only happens on the zero day of the month
- c) Use only antivirus
- d) Exploits a vulnerability with no available patch
**Correct: d** — The vendor does not yet have a published fix.

### Quiz: In a stored XSS, the malicious script:
- a) It is saved on the site and runs in other users' browsers
- b) Runs only on the server
- c) Delete the database
- d) Encrypt the disk
**Correct: a** — It affects every user who views the stored content.

### Case study
**Prompt:** An app builds its query like this: SELECT … WHERE user='«text»' AND password='«text»', pasting whatever the user types. In addition, the forum stores comments without filtering and shows them to everyone. (1) What vulnerability does the login have? (2) Which CIA pill does it compromise? (3) How is it fixed? (4) What attack does the forum allow and how is it prevented? ==Solve.==
**Solution:**
- (1) **SQL Injection** (input concatenated into the query)
- (2) **Confidentiality** (unauthorized access) and data **integrity**
- (3) **Parameterized queries**, input validation and **least privilege** on the DB
- (4) **Stored XSS** → **encode output**, filter input and use **CSP**

### Exam summary
- **Integrity** of software and data + **access control** in distributed applications
- **CVE** = identifier · **CVSS** 0–10 · **0-day** = no patch
- **SQLi** (parameterized queries) · **XSS** (encode output, CSP) · **CSRF** (tokens, SameSite)
- **OWASP Top 10:** A01 Broken access control, A02 Crypto, A03 Injection…
> Narration: For the exam. Software and data integrity, and access control, in distributed applications. C V E is the identifier, C V S S ranges from zero to ten, and a zero-day has no patch. S Q L Injection is prevented with parameterized queries; X S S, by encoding output and with C S P; and C S R F, with tokens and SameSite. And in the OWASP Top 10: A zero one, broken access control; A zero two, cryptography; To zero three, injection.

## 03 - Access control
*Spec:* `specs/Security - 03 - Access control.json` · Source: class slides

### ==Access control==
*Types · AAA services · categories · factors · DAC, MAC and RBAC models*
<sub>Security · Topic 3</sub>
> Narration: Security review. Topic three: access control. Then, three exam-style questions and an applied case.

### What is access control?
- The ability to **allow or deny** the use of an **object** (resource or system) to a **subject** (user, process, service)
- Answers **who**, **what** and **when** (**who, what, when**); here the **when** matters most
- It can be applied by **object** or by **activity**
- Its goal is to **reduce risk**
> Narration: Access control is the ability to allow or deny the use of an object, such as a resource or system, to a subject, which can be a user, a process or a service. It answers who, what and when; here the when matters most. It can be applied by object or by activity. And its goal is to reduce risk.

### Types of access control (by function)
| Type | What it does |
|---|---|
| **Preventive** | **Prevents** the incident (roles, restrictions) |
| **Detective** | **Detects** the suspicious (logs, cameras) |
| **Corrective** | **Remediates**; mitigates **temporarily** |
| **Deterrent** | **Discourages** the attacker (warnings) |
| **Recovery** | **Restors**; takes time (affects **availability**) |
| **Compensating** | **Alternative path** to the same end |

*Note:* All seek to reduce risk; the corrective one only temporarily mitigates
> Narration: The types of access control by function. The preventive one prevents the incident: roles and restrictions. The detective one detects suspicious behavior: logs, alerts and cameras. The corrective one remediates the violation and only mitigates temporarily: for example, blocking a user. The deterrent one discourages the attacker: warnings and sanctions. The recovery one restores systems or data; it takes time and affects availability: backups. And the compensating one offers an alternative path to the same end, and reduces recovery time.

### Access control services (AAA)
1. **1. Identification** — The subject states who it is (user)
2. **2. Authentication** — It proves it is who it claims to be (password, token, biometrics)
3. **3. Authorization** — Permissions are granted by user or role (whitelist / blacklist)
4. **4. Auditing (accountability)** — Actions are recorded: responsibility and legal evidence
> Narration: Access control services, A A A. One: identification; the subject states who it is. Two: authentication; it proves it is who it claims to be, with a password, token or biometrics. Three: authorization; Permissions are granted by user or role, with whitelists or blacklists. And four: auditing or accountability; actions are recorded, to provide responsibility and legal evidence.

### Control categories and authentication factors
**Categories**
- **Administrative:** policies, **account** management, **logs** and records
- **Technical:** **authentication (LDAP)**, encryption, firewalls
- **Physical:** doors, locks, guards, fences
- With **SLAs**, a provider can be required to provide physical control
**Authentication factors**
- **Something I know:** password or PIN (**1 factor**)
- **Something I have:** token, card, phone (**2 factors**)
- **Something I am:** fingerprint, face (**3 factors**)
- **More factors = more security** · **SSO**: a single authentication for several systems
> Narration: The control categories. Administrative: policies, account management, logs and records. Technical: authentication, with L D A P, encryption and firewalls. Physical: doors, locks, guards and fences. With S L A, a provider can be required to provide physical control. The authentication factors. Something I know: password or P I N, one factor. Something I have: token, card or phone, two factors. Something I am: fingerprint or face, three factors. More factors means more security. And S S O allows a single authentication for several systems.

### Access control models
| model | Who decides | Key idea |
|---|---|---|
| **DAC** (discretionary) | The **owner** of the object | Grants permissions to users or groups (**rwx**) |
| **MAC** (mandatory) | The **system** (central policies) | **Classification labels** (secret, confidential…) |
| **RBAC** (role-based) | The **organization** | Permissions by **role** (e.g. finance, administrator) |
| **ABAC** (attribute-based) | A **dynamic policy** | User, resource, time, location |

*Note:* Linux: r = 4, w = 2, x = 1 · example 640 → owner rw-, group r--, others ---. Directory: Active Directory and LDAP
> Narration: In the D A C model, discretionary, the owner of the object decides and grants permissions to users or groups, with read, write and execute. In M A C, mandatory, the system decides with central policies and classification labels. In R B A C, role-based, the organization grants permissions by role, such as finance or administrator. And in A B A C, attribute-based, a dynamic policy uses user, resource, time and location. In Linux, r is four, w is two and x is one; for example, six hundred forty is owner read and write, group read and others nothing. And the directories are Active Directory and L D A P.

### Quiz: A fingerprint is an authentication factor of the type:
- a) Something I know
- b) Something I have
- c) Something I am
- d) Something I wrote
**Correct: c** — Biometrics are inherent to the person: something I am.

### Quiz: In the RBAC model, permissions are assigned according to:
- a) The user's role
- b) The time of day only
- c) The password
- d) The file name
**Correct: a** — Permissions are grouped by role and assigned to users.

### Quiz: A sign reading "authorized personnel only" is a control of type:
- a) Corrective
- b) Detective
- c) Recovery
- d) Deterrent
**Correct: d** — It seeks to discourage the attacker.

### Case study
**Prompt:** A bank requires a password and a code on the phone to log in. (1) How many factors and of what type? (2) A file has permissions 750: what can each one do? (3) A camera in the vault, what type of control is it? (4) After an attack, the compromised account is blocked: what type? ==Solve.==
**Solution:**
- (1) **2 factors**: **something I know** (password) + **something I have** (phone)
- (2) **750 = rwxr-x---**: owner **rwx**, group **r-x**, others **nothing**
- (3) **Detective** (and also **deterrent**), **physical** category
- (4) **Corrective**: it temporarily mitigates the violation

### Exam summary
- **Access control:** allow or deny a subject the use of an object (who, what, when)
- **Types:** preventive, detective, corrective, deterrent, recovery, compensating
- **AAA:** identification, authentication, authorization, auditing · **3 factors:** know, have, am
- **Models:** DAC (owner) · MAC (system) · RBAC (roles) · ABAC (attributes)
> Narration: For the exam. Access control allows or denies a subject the use of an object: who, what and when. The types are preventive, detective, corrective, deterrent, recovery and compensating. A A A is identification, authentication, authorization and auditing, and the three factors are something I know, something I have and something I am. And the models are D A C, by the owner; M A C, by the system; R B A C, by roles; and A B A C, by attributes.

## 04 - Network security I - OSI TCP-IP and Wi-Fi (WEP WPA2)
*Spec:* `specs/Security - 04 - Network security I - OSI TCP-IP and Wi-Fi (WEP WPA2).json` · Source: class slides

### Network security I: ==OSI, TCP/IP== and Wi-Fi
*Layers · ports and flags · ICMP and TTL · WEP, WPA2 and WPA3*
<sub>Security · Topic 4</sub>
> Narration: Security review. Topic four: network security, part one: O S I and TCP I P models, and Wi Fi with W E P and W P A two. Then, three exam-style questions and an applied case.

### OSI model and its equivalence with TCP/IP
| OSI layer | PDU | Example | TCP/IP |
|---|---|---|---|
| **7 Application** | Data | HTTP, DNS | Application |
| **6 Presentation** | Data | Encryption, format | Application |
| **5 Session** | Data | sessions | Application |
| **4 Transport** | Segment | TCP, UDP (ports) | Transportation |
| **3 Network** | Packet | IP, ICMP | Internet |
| **2 Data link** | Frame | Ethernet, MAC | Network access |
| **1 Physical** | bits | Cable, radio | Network access |

*Note:* The most used protocol is TCP/IP · Layers 6 and 7: abstractions, not understandable to a person · Basis for troubleshooting
> Narration: O S I model and its equivalence with TCP I P. Layer seven, application: data, with H T T P and D N S. Layer six, presentation: encryption and format. Layer five, session. These three are the application layer of TCP I P. Layer four, transport: segments, with TCP and U D P and ports. Layer three, network: packets, with I P and I C M P; in TCP I P it is Internet. Layer two, data link: frames, with Ethernet and M A C. And layer one, physical: bits, over cable or radio. The last two are network access in TCP I P. The most used protocol is TCP I P; layers six and seven are abstractions; and the model is the basis of troubleshooting.

### What is inside a packet
**Fields observed**
- **Destination port:** identifies the **service** (80, 443, 22…)
- **TCP flags:** **SYN** starts the conversation; each flag is **0** (inactive) or **1** (active)
- **TTL:** number of **hops** the packet can take
- **ICMP:** control messages; **ping** is the simplest
**Key security ideas**
- **Packets can be sent unencrypted**: encryption **is not mandatory** on the base network
- That is why **TLS, VPN, IPsec** are used for protection
- **Traceroute** uses **TTL** to discover each hop on the route
- **Capture** tools show these fields
> Narration: Inside a packet we observe: the destination port, which identifies the service; the TCP flags, where S Y N starts the conversation and each flag is zero or one; the T T L, the number of hops the packet can take; and I C M P, control messages, where ping is the simplest. Key security ideas: packets can be sent unencrypted, because encryption is not mandatory on the base network; that is why T L S, V P N and I P sec are used. Traceroute uses the T T L to discover each hop on the route. And capture tools show these fields.

### Wi-Fi security: from WEP to WPA3
| protocol | Encryption | Status |
|---|---|---|
| **WEP** | **RC4** with **24-bit IV**, CRC-32 integrity | **Broken**: do not use |
| **WPA** | **RC4 + TKIP** (temporary WEP patch) | **Obsolete** |
| **WPA2** (802.11i) | **AES-CCMP**; **Personal (PSK)** or **Enterprise (802.1X)** | **Current standard**, secure with a strong key |
| **WPA3** | **SAE** (replaces PSK), 128- or 192-bit AES | **More secure**: protects against offline dictionary attacks |

*Note:* WPA2 uses a 4-way handshake to derive the session keys
> Narration: Wi Fi security, from W E P to W P A three. W E P uses R C four with a twenty-four-bit I V and C R C thirty-two integrity; it is broken: it must not be used. W P A uses R C four with T K I P, a temporary W E P patch; it is obsolete. W P A two, the eight hundred two point eleven i standard, uses A E S C C M P, in Personal mode, with a shared key, or Enterprise, with eight hundred two point one X; it is the current standard, secure with a strong key. And W P A three uses S A E, which replaces the shared key, and one-hundred-twenty-eight- or one-hundred-ninety-two-bit A E S; it is more secure, because it protects against offline dictionary attacks. W P A two uses a four-way handshake to derive the session keys.

### Why they fail and how to defend
**Known weaknesses**
- **WEP:** the **24-bit IV** (16 777 216 values) **repeats**; with enough traffic the **key can be recovered**
- **WPA2-PSK:** if the handshake is captured, a **weak key** falls to an **offline dictionary attack**
- **WPS with PIN** makes the key easier to guess
- A **fake access point** (evil twin) fools users
**Defense measures**
- Use **WPA3**, or **WPA2-AES** with a **long, unique key**
- **Disable WPS** and WEP
- **WPA2-Enterprise (802.1X)** in companies
- **Segment** the guest network, update the firmware and **monitor** unauthorized access points
> Narration: The known weaknesses. In W E P, the twenty-four-bit I V, with sixteen million seven hundred seventy-seven thousand two hundred sixteen values, repeats, and with enough traffic the key can be recovered. In W P A two with a shared key, if the handshake is captured, a weak key falls to an offline dictionary attack. W P S with P I N makes the key easier to guess. And a fake access point, evil twin, fools users. The defense measures. Use W P A three, or W P A two with A E S and a long, unique key. Disable W P S and W E P. Use W P A two Enterprise, with eight hundred two point one X, in companies. And segment the guest network, update the firmware and monitor unauthorized access points.

### Quiz: At which layer of the OSI model are TCP/UDP ports handled?
- a) physical
- b) Data link
- c) Transportation
- d) network
**Correct: c** — The transport layer uses ports and segments.

### Quiz: The main weakness of WEP is:
- a) It uses AES-256
- b) It encrypts nothing
- c) It only works at 2.4 GHz
- d) A 24-bit IV that repeats
**Correct: d** — IV reuse allows the key to be recovered.

### Quiz: WPA2 protects data with the encryption:
- a) AES-CCMP
- b) RC4 with a 24-bit IV
- c) ROT13
- d) None
**Correct: a** — WPA2 uses AES in CCMP mode.

### Case study
**Prompt:** Coffee uses Wi-Fi with WEP. An access point generates 1,000 packets per second. (1) How many IV values exist? (2) In how long are they exhausted (and repeated)? (3) Why is WPA2-PSK with “12345678” still weak? (4) Two measures to improve it. ==Solve.==
**Solution:**
- (1) **2²⁴ = 16 777 216** values
- (2) **16 777 216 ÷ 1 000 ≈ 16 777 s ≈ 4.7 hours**
- (3) It is in **dictionaries**: it falls to an **offline dictionary attack** after capturing the handshake
- (4) **WPA3 or WPA2-AES with a long, unique key**; **disable WPS** (and WEP)

### Exam summary
- **OSI 7 layers** ↔ **TCP/IP 4 layers** · ports at **transport**, TTL and ICMP at **network**
- **Encryption is not mandatory** on the base network → TLS, VPN, IPsec
- **WEP** broken (24-bit IV) · **WPA2** AES-CCMP · **WPA3** SAE
- **Defense:** long, unique key, WPA3, no WPS, 802.1X, segmentation
> Narration: For the exam. O S I has seven layers and TCP I P four; ports are at transport, and T T L and I C M P at network. Encryption is not mandatory on the base network, which is why T L S, V P N and I P sec are used. W E P is broken because of its twenty-four-bit I V; W P A two uses A E S C C M P; and W P A three uses S A E. And the defense: a long, unique key, W P A three, no W P S, with eight hundred two point one X and segmentation.

## 05 - Network security II - defense devices and attacks
*Spec:* `specs/Security - 05 - Network security II - defense devices and attacks.json` · Source: class slides

### Network security II: ==defense== and attacks
*Firewall · proxy · WAF · SIEM · DoS/DDoS · spoofing · MITM · dictionary*
<sub>Security · Topic 5</sub>
> Narration: Security review. Topic five: network security, part two: defense devices and attacks. Then, three exam-style questions and an applied case.

### Where the devices are located
**Internet → Router → Firewall/WAF/IPS → Reverse proxy / load balancer → Switch → servers**
- **Internet**: Origin of the traffic
- **Router**: First border
- **Firewall/WAF/IPS**: Filtering and inspection
- **Reverse proxy / load balancer**: Hides and distributes
- **Switch → servers**: Web apps (+RASP), DB, PCs
*SIEM receives logs from all · defense in depth: several layers, not just one*
> Narration: Where the devices are located. Traffic comes from the Internet and reaches the router, the first border. Then it passes through the firewall, the W A F and the I P S, which filter and inspect. After that, a reverse proxy or load balancer, which hides and distributes. And a switch leads to the servers: web applications, with R A S P, the database and the P C s. The S I E M receives logs from all of them. It is defense in depth: several layers, not just one.

### Network devices
| Device | function |
|---|---|
| **Firewall** (iptables, Windows Firewall) | Analyzes **packet by packet** and decides **what passes and what does not** |
| **NGFW** (next-generation firewall) | Firewall + **deep inspection**, **application** control and **IPS** |
| **Forward proxy** | Represents the **client** toward the Internet: filters and **hides the user** |
| **Reverse proxy** | Represents the **server**: **masks the technology**, the **IP** and the **DB version** |
| **Load balancer** | Distributes traffic among servers: **high availability** |

*Note:* Forward proxy: protects the one going out · Reverse proxy: protects the server (the app developer sees it)
> Narration: The firewall, such as iptables or Windows Firewall, analyzes packet by packet and decides what passes and what does not. The N G F W, next-generation firewall, adds deep inspection, application control and I P S. The forward proxy represents the client toward the Internet: it filters and hides the user. The reverse proxy represents the server: it masks the technology, the I P and the database version. And the load balancer distributes traffic among servers, to provide high availability.

### Application and monitoring devices
| Device | function |
|---|---|
| **WAF** (Web Application Firewall) | Inspects **HTTP/HTTPS (layer 7)**: blocks **SQLi, XSS**… |
| **DBF** (Database Firewall) | Monitors and blocks anomalous **SQL queries** to the DB |
| **RASP** | Runs **inside the application**: analyzes its **execution** to detect attacks |
| **IDS / IPS** | **IDS detects and alerts**; **IPS is inline and blocks** |
| **SIEM** | **Centralizes and correlates logs** and alerts from all devices |
| **Anti-DDoS** (e.g. Arbor) | **Absorbs or filters** traffic from volumetric attacks |

*Note:* Each one covers a different layer: none replaces the others
> Narration: The W A F inspects H T T P and H T T P S, layer seven, and blocks S Q L i, X S S and more. The D B F monitors and blocks anomalous S Q L queries to the database. The R A S P runs inside the application and analyzes its execution to detect attacks. The I D S detects and alerts; the I P S is inline and blocks. The S I E M centralizes and correlates the logs and alerts from all devices. And the anti D D o S, such as Arbor, absorbs or filters traffic from volumetric attacks. Each one covers a different layer: none replaces the others.

### Network attacks and their countermeasure
| attack | How it works | Countermeasure |
|---|---|---|
| **DoS / DDoS** | One source or **many (botnet)** saturate the service | **Anti-DDoS**, rate limits, balancing |
| **IP spoofing** | **Falsifies the source IP** | **Ingress/egress filtering** (BCP 38) |
| **MITM** | The attacker **places itself in the middle** and reads or alters | **Encryption** (TLS), DAI, VPN |
| **Dictionary** | Tries **likely words** from a list | **Long keys**, lockout, MFA |
| **Brute force** | Tries **all combinations** | **Length**, lockout, MFA |

*Note:* Dictionary: short, fast list · Brute force: exhaustive and slow
> Narration: In a D o S or D D o S, one source or many, a botnet, saturate the service; the countermeasure is anti D D or S, rate limits and balancing. In I P spoofing, the source I P is falsified; it is fought with ingress and egress filtering. In M I T M, the attacker places itself in the middle and reads or alters; it is fought with encryption, D A I and V P N. In the dictionary attack, likely words from a list are tried; it is fought with long keys, lockout and M F A. And in brute force, all combinations are tried; it is fought with length, lockout and M F A. The dictionary is a short, fast list; Brute force is exhaustive and slow.

### Quiz: Which device inspects HTTP/HTTPS and blocks SQL Injection and XSS?
- a) switch
- b) Router
- c) WAF
- d) load balancer
**Correct: c** — The WAF protects web applications at layer 7.

### Quiz: A benefit of the reverse proxy is:
- a) It increases the user's bandwidth
- b) It eliminates the need for a firewall
- c) It encrypts the Wi-Fi password
- d) Masking the server's technology, IP and DB version
**Correct: d** — The client only sees the proxy, not the backend.

### Quiz: Which tool centralizes and correlates the logs from several devices?
- a) SIEM
- b) NAT
- c) DHCP
- d) RASP
**Correct: a** — The SIEM gathers and correlates security events.

### Case study
**Prompt:** An online store wants to protect its website. (1) Which device hides the DB version and distributes the load? (2) Which one blocks SQLi over HTTP? (3) Which one correlates the logs from everything? (4) A 6-letter lowercase key: how many brute-force combinations (26⁶) versus a dictionary of 10,000 words? ==Solve.==
**Solution:**
- (1) **Reverse proxy** (with a **load balancer**)
- (2) **WAF** (and **DBF** for SQL queries to the DB)
- (3) **SIEM**
- (4) **26⁶ = 308 915 776** vs **10 000**: the dictionary is ≈ **30 000 times** smaller → use **long** keys

### Exam summary
- **Firewall/NGFW** (packets, apps) · **WAF** (HTTP, layer 7) · **DBF** (SQL) · **RASP** (inside the app)
- **Forward proxy** protects the client · **Reverse proxy** protects the server · **Load balancer** distributes
- **IDS** detects · **IPS** blocks · **SIEM** correlates logs
- **DoS/DDoS, spoofing, MITM, dictionary, brute force** and their countermeasures
> Narration: For the exam. The firewall and the N G F W filter packets and applications; the W A F, H T T P at layer seven; the D B F, S Q L; and the R A S P, inside the app. The forward proxy protects the client, the reverse proxy the server, and the load balancer distributes the load. The I D S detects, the I P S blocks and the S I E M correlates logs. And the attacks are D o S, D D o S, spoofing, M I T M, dictionary and brute force, each with its countermeasure.

## 06 - Cryptography and PKI
*Spec:* `specs/Security - 06 - Cryptography and PKI.json` · Source: class slides

### ==Cryptography== and PKI
*Symmetric · asymmetric · hash · CA and RA · certificates · attacks*
<sub>Security · Topic 6</sub>
> Narration: Security review. Topic six: cryptography and P K I. Then, three exam-style questions and an applied case.

### Families of cryptographic algorithms
| Family | Key | Examples | Use |
|---|---|---|---|
| **Symmetric** | **A single** shared key | AES, 3DES, ChaCha20 | **Encrypt data** (fast) |
| **Asymmetric** | **Pair**: public and private | RSA, ECC, Diffie-Hellman | **Keys, signatures** |
| **Hash** | **No key** (one-way) | SHA-256 (MD5 and SHA-1 broken) | **Integrity**, passwords |
| **Digital signature** | Private signs, **public verifies** | RSA, ECDSA | **Authenticity and non-repudiation** |

*Note:* Kerckhoffs' principle: security must lie in the key, not in hiding the algorithm
> Narration: The symmetric family uses a single shared key; examples are A E S, triple D E S and ChaCha twenty; it serves to encrypt data quickly. The asymmetric family uses a key pair, public and private; examples are R S A, E C C and Diffie Hellman; it serves for keys and signatures. The hash uses no key, it is one-way; examples are S H A two hundred fifty-six, and M D five and S H A one are already broken; it serves for integrity and passwords. And the digital signature: the private key signs and the public key verifies; it provides authenticity and non-repudiation. According to Kerckhoffs' principle, security must lie in the key, not in hiding the algorithm.

### Symmetric vs asymmetric
**Symmetric**
- **Same key** encrypts and decrypts
- **Very fast**: ideal for large volumes
- Problem: **sharing the key** securely
- With **n** people: **n(n − 1)/2** keys
**Asymmetrical**
- **Public** (shared) and **private** (kept)
- **Slower**: uses heavy mathematics
- Solves **key distribution** and **signatures**
- With **n** people: **n pairs** of keys
> Narration: In symmetric encryption, the same key encrypts and decrypts. It is very fast, ideal for large volumes. Its problem is sharing the key securely. With n people, n times n minus one over two keys are needed. In asymmetric encryption there is a public key, which is shared, and a private key, which is kept. It is slower. It solves key distribution and signatures. With n people, n key pairs are needed.

### Hybrid encryption (how TLS works)
1. **1. The server presents its certificate** — With its public key, signed by a CA
2. **2. The client validates the certificate** — Chain of trust, dates, domain
3. **3. A session key is agreed** — With asymmetric encryption or Diffie-Hellman
4. **4. The data travels encrypted** — With symmetric encryption (AES) using that session key
> Narration: Hybrid encryption, how T L S works. One: the server presents its certificate, with its public key, signed by a C A. Two: the client validates the certificate: chain of trust, dates and domain. Three: a session key is agreed, with asymmetric encryption or Diffie Hellman. And four: the data travels encrypted with symmetric encryption, A E S, using that session key.

### PKI: public key infrastructure
| components | function |
|---|---|
| **CA** (Certificate Authority) | **Signs the certificates**: it is the trusted entity |
| **RA** (Registration Authority) | **Verifies the identity** of the applicant before the CA signs |
| **X.509 certificate** | Binds **identity + public key**, with **issuer, validity and signature** |
| **CRL / OCSP** | Indicate which certificates have been **revoked** |
| **Chain of trust** | **Root → intermediate → end certificate**; the root is in the system store |

*Note:* If the CA is trusted, the browser trusts the certificates it signs
> Narration: The C A, certificate authority, signs the certificates: it is the trusted entity. The R A, registration authority, verifies the applicant's identity before the C A signs. The X five hundred nine certificate binds identity and public key, with issuer, validity and signature. C R L and O C S P indicate which certificates have been revoked. And the chain of trust goes from the root to the intermediate and to the end certificate; the root is in the system store. If the C A is trusted, the browser trusts the certificates it signs.

### Certificate types by domain (DNS)
| Type | Covers | Example |
|---|---|---|
| **Single** (one domain) | **A single** DNS name | www.tienda.com |
| **Multiple** (SAN) | **Several** different names in one certificate | Shop.com, api.shop.com, other.net |
| **Wildcard** | **All subdomains** of one level | *.tienda.com |

*Note:* Validation: DV (domain) OV (organization) EV (extended validation) Key management: generate, distribute, store (HSM), rotate, revoke, destroy
> Narration: The single certificate covers a single D N S name, such as www dot store dot com. The multiple one, S A N, covers several different names in one certificate. And the wildcard covers all subdomains of one level, such as asterisk dot Tienda dot com. Validation can be D V, domain; O V, organization; or E V, extended validation. And key management includes generating, distributing, storing, in an H S M, rotating, revoking and destroying.

### Methods of attacking cryptography
| attack | Idea | Defense |
|---|---|---|
| **Brute force** | Try **all keys** | **Long keys** (AES-256) |
| **Dictionary / rainbow tables** | Compare **hashes** of common keys | **Salt** and slow hash (bcrypt) |
| **MITM** | Fake certificate to intercept | **Validate the chain**, HSTS |
| **Hash collision** | Two messages with the **same hash** | Do not use **MD5/SHA-1** |
| **Implementation** | Flaws in the **software**, not in the algorithm | **Patches**, proven libraries |

*Note:* The algorithm is almost never broken: the key, the implementation or the person is attacked
> Narration: In brute force, all keys are tried; the defense is long keys, such as A E S two hundred fifty-six. In dictionary and rainbow tables, hashes of common keys are compared; the defense is salt and a slow hash such as bcrypt. In M I T M, a fake certificate is used to intercept; the defense is validating the chain and H S T S. In a hash collision, two messages have the same hash; M D five and S H A one must not be used. And in implementation attacks, the flaws are in the software, not in the algorithm; the defense is patches and proven libraries. The algorithm is almost never broken: the key, the implementation or the person is attacked.

### Quiz: To verify a digital signature, the following is used:
- a) The recipient's private key
- b) The signer's public key
- c) A shared symmetric key
- d) The password hash
**Correct: b** — It is signed with the private key and verified with the signer's public key.

### Quiz: A wildcard certificate such as *.tienda.com covers:
- a) All subdomains of one level of Tienda.com
- b) A single domain
- c) Any domain on the Internet
- d) Only the server's IP
**Correct: a** — For example: api.tienda.com, mail.tienda.com, www.tienda.com.

### Quiz: In a PKI, who signs the certificates?
- a) The R.A.
- b) The end user
- c) The browser
- d) The C.A.
**Correct: d** — The CA signs; the RA verifies the identity beforehand.

### Case study
**Prompt:** A company of 20 people wants encrypted communications among all of them. Its site uses www.tienda.com, api.tienda.com and mail.tienda.com. (1) How many symmetric keys would be needed among all of them? (2) And asymmetric pairs? (3) Which certificate is suitable for the three names? (4) Who verifies the identity and who signs? ==Solve.==
**Solution:**
- (1) **n(n − 1)/2 = 20 × 19 / 2 = 190 keys**
- (2) **20 pairs** (one public and one private per person)
- (3) **Wildcard** *.tienda.com (or **multiple/SAN** with the three names)
- (4) The **RA verifies** the identity and the **CA signs** the certificate

### Exam summary
- **Symmetric** (AES, one key) · **asymmetric** (RSA, pair) · **hash** (SHA-256) · **signature** (private signs, public verifies)
- **Hybrid TLS:** asymmetric for the session key, symmetric for the data
- **PKI:** **CA signs**, **RA verifies**, X.509 certificate, CRL/OCSP, chain of trust
- **Certificates:** single, multiple (SAN), wildcard · **Attacks:** brute force, dictionary, MITM, collision
> Narration: For the exam. Symmetric, such as A E S, with one key; asymmetric, such as R S A, with a pair; hash, such as S H A two hundred fifty-six; and signature, where the private key signs and the public key verifies. T L S is hybrid: asymmetric for the session key and symmetric for the data. In the P K I, the C A signs and the R A verifies, with an X five hundred nine certificate, C R L and O C S P, and a chain of trust. Certificates can be single, multiple or wildcard. And the attacks are brute force, dictionary, M I T M and collision.

## 07 - Secure architecture and design - models and hardening
*Spec:* `specs/Security - 07 - Secure architecture and design - models and hardening.json` · Source: class slides

### Architecture and ==secure design==: models and hardening
*Cloud · private · hybrid · on-premise · air gap · rings · defense in depth*
<sub>Security · Topic 7</sub>
> Narration: Security review. Topic seven: secure architecture and design: models and hardening. Then, three exam-style questions and an applied case.

### Deployment and security models
| model | Idea | Advantages / responsibility |
|---|---|---|
| **Public cloud** (SaaS, PaaS) | Services from a provider | **Maintenance, patching, SLA**, easy to configure |
| **Private cloud** (IaaS) | **Owned or dedicated infrastructure**: servers, CPU, VLAN | **Exclusive use**; every access **justified and authorized** |
| **Hybrid** | **Public + private/on-premise** connected | **High availability**; responds with a local service |
| **On-premise** | Everything in **your own facilities** | **I do not depend on anyone**, but I am **responsible for everything** |

*Note:* The decision depends on data, cost, compliance and the required control
> Narration: The public cloud, with S a a S and P a a S, offers services from a provider; Advantages: maintenance, patching and S L A, and it is easy to configure. The private cloud, with I a a S, is owned or dedicated infrastructure, with servers, C P U and V LAN; it has exclusive use, and every access must be justified and authorized. The hybrid one combines public and private or on-premise; it provides high availability and can respond with a local service. And the on-premise one has everything in its own facilities: I do not depend on anyone, but I am responsible for everything. The decision depends on data, cost, compliance and the required control.

### Closed and open systems: air gap
**Closed vs open**
- **Closed (0):** does not interact with the external environment
- **Open (1):** can interact at a distance (network)
- **Air-gapped:** **physically isolated** from any external network
- It is **binary**: either there is a connection, or there is not
**Where it is used**
- **Critical** infrastructure worldwide
- **Military**, **industrial (SCADA)** and energy systems
- The **closer to ring 0**, the more **isolated**
- Cost: **hard to update** and to operate
> Narration: A closed system, zero, does not interact with the external environment; an open one, one, can interact at a distance, over the network. Air gapped means physically isolated from any external network. It is binary: either there is a connection, or there is not. It is used in critical infrastructure worldwide: military, industrial, S C A D A and energy systems. The closer to ring zero, the more isolated. And its cost is that it is hard to update and to operate.

### Protection rings and zones
**Ring 0 → Ring 1 → Ring 2 → DMZ → Internet**
- **Ring 0**: Critical: isolated (air gap)
- **Ring 1**: Internal data and servers
- **Ring 2**: Applications and users
- **DMZ**: Exposed public services
- **Internet**: Untrusted
*The infrastructure is cataloged and assigned a ring according to its priority; the DMZ is the exposed intermediate zone*
> Narration: Protection rings and zones. Ring zero: the critical, isolated with air gap. Ring one: internal data and servers. Ring two: applications and users. The D M Z: exposed public services. And the Internet: untrusted. The infrastructure and each resource are cataloged, and a ring is assigned according to their priority. The D M Z is the exposed intermediate zone.

### Defense in depth
**principle**
- **Several layers** of defense: if one fails, another protects
- **Prioritize** the infrastructure **most exposed to attacks**
- **The more defenseless, the more defenses** are put in place
- **Combine at least two** controls
**Typical layers**
- **Perimeter:** firewall, WAF, IPS
- **Network:** segmentation, VLAN, DMZ
- **Data:** **cryptography**, **DBF**
- **People and processes:** MFA, least privilege, auditing
> Narration: Defense in depth uses several layers of defense: if one fails, another protects. The infrastructure most exposed to attacks is prioritized: the more defenseless, the more defenses are put in place. And at least two controls are combined. The typical layers: perimeter, with firewall, W A F and I P S; network, with segmentation, V LAN and D M Z; data, with cryptography and D B F; and people and processes, with M F A, least privilege and auditing.

### Hardening: strengthening a system
1. **1. Audit the components** — What software, services and ports exist
2. **2. Remove or stop what is unnecessary** — Fewer components = smaller attack surface
3. **3. Close ports** — Only the necessary ones (e.g. with iptables)
4. **4. Credentials and accounts** — Change the factory ones; remove leftover accounts
5. **5. Permissions and patches** — Groups with least privilege; updates up to date
> Narration: Hardening, strengthening a system. One: audit the components: what software, services and ports exist. Two: remove or stop what is unnecessary; fewer components, smaller attack surface. Three: close ports, leaving only the necessary ones, for example with iptables. Four: change the factory credentials and remove leftover accounts. And five: assign permissions by groups with least privilege and keep patches up to date.

### Quiz: An “air-gapped” system is one that:
- a) It is in the public cloud
- b) It is physically isolated from external networks
- c) Use only Wi-Fi
- d) Has many inline firewalls
**Correct: b** — It has no connection to external networks: it is a closed system.

### Quiz: Which of these actions is NOT part of hardening?
- a) Closing unnecessary ports
- b) Applying security patches
- c) Removing accounts that are not used
- d) Keeping the default credentials
**Correct: d** — Factory credentials are a known vulnerability.

### Quiz: Defense in depth consists of:
- a) Combining several layers of defense
- b) Using a single very powerful firewall
- c) Hiding the encryption algorithm
- d) Shutting down the servers at night
**Correct: a** — If one layer fails, another keeps protecting.

### Case study
**Prompt:** A clinic sets up a new server (admin/admin) with ports 23 (Telnet), 22 (SSH), 80, 443 and 3306 (database) open; it should only offer an appointment website and store medical records. (1) Which deployment model is suitable for medical records with high availability and control? (2) Which ports would you close or restrict? (3) What would you do with the admin/admin account? (4) Which layers would you combine? ==Solve.==
**Solution:**
- (1) **Hybrid**: sensitive data in **private/on-premise** + public web with high availability
- (2) **Close 23** (Telnet) and **3306** (DB); **restrict 22** to manage IPs; **leave 80/443** (with a redirect to HTTPS)
- (3) **Change the credential** and **delete or rename** the default account; **MFA**
- (4) **Firewall + WAF + encryption + DBF**, **segmentation** (DMZ for the web) and **patches**

### Exam summary
- **Models:** public cloud (SaaS/PaaS) · private (IaaS) · hybrid · on-premise
- **Air gap:** isolated from external networks (0 closed / 1 open) · **rings** + **DMZ**
- **Defense in depth:** several combined layers (firewall, encryption, DBF)
- **Hardening:** audit, remove what is unnecessary, close ports, change credentials, permissions and patches
> Narration: For the exam. The models are public cloud, with S a a S and P a a S; private, with I a a S; hybrid; and on-premise. The air gap is isolation from external networks; zero is closed and one is open; and there are protection rings and D M Z. Defense in depth combines several layers, such as firewall, encryption and D B F. And hardening consists of auditing, removing what is unnecessary, closing ports, changing credentials, adjusting permissions and applying patches.

## 08 - Governance, policies and compliance
*Spec:* `specs/Security - 08 - Governance, policies and compliance.json` · Source: class slides

### ==Governance==, policies and compliance
*Mission and goals · policy types · SLA · NIST/ISO · risk · data classification*
<sub>Security · Topic 8</sub>
> Narration: Security review. Topic eight: governance, policies and compliance. Then, three exam-style questions and an applied case.

### Governance: aligning security with the organization
**Mission, goals and objectives**
- **Mission:** the **reason for being** of the organization
- **Goals:** what is expected to be achieved in the **medium term**; they must be **measurable and realistic**
- **Objectives:** **milestones**, short goals or expected results
- Security **helps achieve them**; they can **change**
**Assets and value**
- Every asset has a **value** for the organization
- The value **decays over time** (**depreciation**)
- It is protected **according to its value**: more value, more control
- Basis for **risk analysis**
> Narration: The mission is the reason for being of the organization. Goals are what is expected to be achieved in the medium term; they must be measurable and realistic. Objectives are milestones, short goals or expected results. Security helps achieve them, and they can change. Every asset has a value for the organization, and that value decays over time, that is, it depreciates. It is protected according to its value: more value, more control. And it is the basis of risk analysis.

### Policy types
| Type | What it does | Example |
|---|---|---|
| **Regulatory** | **Mandatory**; non-compliance carries a **penalty** | VPN use, allowed protocols, spam blocking, **no parking in reverse** |
| **Advisory** | **Prevents or warns** about the **consequences** of not following good practices | Notice: “misuse may be sanctioned” |
| **Informative** | **Informs**, without warning or obligating | **Fire extinguisher** with instructions, **emergency exit** |

*Note:* Exam question: «no parking in reverse» → regulatory policy
> Narration: A regulatory policy is mandatory, and non-compliance carries a penalty; for example, V P N use, allowed protocols, spam blocking, or no parking in reverse. An advisory policy prevents or warns about the consequences of not following good practices. And an informative policy reports, without warning or obliging; for example, a fire extinguisher with instructions or an emergency exit. Exam question: no parking in reverse is a regulatory policy.

### Hierarchy of security documents
| Document | Nature | Description |
|---|---|---|
| **Policy** | **Mandatory**, high level | Statement from management: what must be done |
| **Standard** | **Mandatory** | **High-level** requirements that must be met |
| **Baseline** | **Minimum required** | Basis and **prerequisites** for meeting the standards |
| **Guideline** | **Not mandatory** | Recommended **good practices** |
| **Procedure** | **Operational** | **Steps** (like an algorithm) to implement |

*Note:* From general to specific: policy → standard → baseline → guideline → procedure
> Narration: The policy is mandatory and high level: management's statement of what must be done. The standard is mandatory: high-level requirements that must be met. The baseline is the minimum required: the basis and prerequisites for meeting the standards. The guideline is not mandatory: they are recommended good practices. And the procedure is operational: the steps, like an algorithm, to implement. It goes from general to specific.

### Third parties: outsourcing, SLA and identity
- **Outsourcing:** **hiring other companies** for tasks or personnel
- **SLA (Service Level Agreement):** agreement with third parties that sets the **minimum performance and reaction** of the service (networks, systems, applications, security)
- **CSR** (corporate social responsibility) **is not a standard**: it is **good practice**
- **Identity management:** invoicing, **purchase order** and authorization must exist to **access resources**
> Narration: Outsourcing is hiring other companies for tasks or personnel. The S L A, service level agreement, is the agreement with third parties that sets the minimum performance and reaction of the service, whether networks, systems, applications or security. C S R, corporate social responsibility, is not a standard: it is good practice. And in identity management, invoicing, the purchase order and authorization must exist to access resources.

### Compliance frameworks and regulations
| Framework | scope |
|---|---|
| **NIST** (e.g. SP 800-53) | **Controls** framework (managed by **controls**) |
| **ISO/IEC 27001** | **Domains** framework: NIST's “twin” |
| **HIPAA** | **Health data** (U.S.) |
| **PCI DSS** | **Payment cards** |
| **GDPR** | **Personal data** in the EU |
| **ITIL** | **IT service management** |
| **COBIT** | **IT governance and management** |

*Note:* NIST and ISO are complementary control frameworks: NIST organizes by controls; ISO, by domains
> Narration: N I S T is a controls framework. I S O twenty-seven thousand one is a domains framework, and it is the twin of N I S T. H I P A A protects health data in the United States. P C I D S S, payment cards. G D P R, personal data of the European Union. I T I L, I T service management. And C O B I T, I T governance and management. N I S T and I S O are complementary control frameworks: N I S T organizes by controls; I S O, by domains.

### Quantitative risk analysis
- Loss per incident (SLE): `SLE = AV × EF` — AV = asset value · EF = exposure factor (% lost)
- Expected annual loss (ALE): `ALE = SLE × ARO` — ARO = annual rate of occurrence (times per year)
- Risk responses: `mitigar · transferir (seguro) · aceptar · evitar` — A control is worthwhile if it costs less than the loss it prevents
> Narration: The loss per incident, S L E, is the asset value times the exposure factor, the percentage that is lost. The expected annual loss, A L E, is the S L E times the annual rate of occurrence, the times per year. And the risk responses are mitigated, transferred, with insurance, accepted or avoided. A control is worthwhile if it costs less than the loss it prevents.

### Information classification
| level | Example | Control |
|---|---|---|
| **Public** | Website, brochures | No restrictions |
| **Internal** | Memos, directories | Staff only |
| **Confidential** | Contracts, payroll | Access on a need-to-know basis |
| **Restricted / secret** | Trade secrets, medical records | Encryption + strict control |

*Note:* Military: unclassified → confidential → secret → top secret · The data owner classifies it; the level defines who accesses it and how it is protected
> Narration: Public information, such as a website or brochures, has no restriction. Internal information, such as memos and directories, is for staff only. Confidential information, such as contracts and payroll, has access on a need-to-know basis. And restricted or secret information, such as trade secrets and medical records, requires encryption and strict control. In the military sphere: unclassified, confidential, secret and top secret. The data owner classes it, and the level defines who accesses it and how it is protected.

### Quiz: “No parking in reverse” is a policy of type:
- a) Informative
- b) Advisory
- c) Regulatory
- d) guideline
**Correct: c** — It is mandatory and non-compliance is penalized: regulatory.

### Quiz: An SLA is:
- a) An agreement with third parties that sets minimum performance and reaction
- b) An encryption standard
- c) An informative policy
- d) A type of firewall
**Correct: a** — It defines the agreed minimum service levels.

### Quiz: The expected annual loss (ALE) is calculated as:
- a) AV + EF
- b) SLE ÷ ARO
- c) AV − SLE
- d) SLE × ARO
**Correct: d** — ALE = SLE × ARO.

### Case study
**Prompt:** A server is worth US$100,000; an incident destroys 40 % and occurs 0.5 times per year. (1) Calculate SLE. (2) Calculate ALE. (3) Is a control worth US$8 000 per year that eliminates the risk worthwhile? (4) What type of policy is “employees must use VPN outside the office” and which framework governs card payments? ==Solve.==
**Solution:**
- (1) **SLE = 100 000 × 0.40 = US$40 000**
- (2) **ALE = 40,000 × 0.5 = US$20,000** per year
- (3) **Yes**: the control costs **8 000** and prevents **20 000** of expected annual loss
- (4) **Regulatory** (mandatory); **PCI DSS** for payment cards

### Exam summary
- **Mission** (reason for being) · measurable **goals** · **objectives** (milestones)
- **Policies:** regulatory (mandatory) · advisory (warns) · informative · **Standard > baseline > guideline > procedure**
- **SLA** with third parties · **NIST** (controls) and **ISO 27001** (domains) · HIPAA, PCI DSS, GDPR, ITIL, COBIT
- **Risk:** SLE = AV×EF · ALE = SLE×ARO · **classification:** public, internal, confidential, restricted
> Narration: For the exam. Mission is the reason for being; goals are measurable; objectives are milestones. Policies can be regulatory, mandatory; advisory, which warns; or informative. And the hierarchy is standard, baseline, guideline and procedure. The S L A is with third parties; N I S T is about controls and I S O twenty-seven thousand one about domains; and also H I P A A, P C I D S S, G D P R, I T I L and C O B I T. On risk: S L E is A V times E F, and A L E is S L E times A R O. And information is classified as public, internal, confidential and restricted.

## 09 - Business continuity (BCP) and disaster recovery (DRP)
*Spec:* `specs/Security - 09 - Business continuity (BCP) and disaster recovery (DRP).json` · Source: class slides

### Business continuity and disaster recovery
*BCP, DRP and high availability*
<sub>Security · Topic 9</sub>
> Narration: In this video we review business continuity, B C P, disaster recovery, D R P, and high availability, with failover, failback and split brain.

### BCP vs DRP
**BCP**
- **Business continuity**
- Keep critical processes operating during an incident
- Broad view: people, processes and technology
- Responds to any event
**DRP**
- **Disaster recovery**
- Restore IT systems after the disaster
- Aims for ==0 data loss==
- It is part of the B C P
> Narration: The B C P is the plan so that the business keeps operating during any incident, and it includes people, processes and technology. The D R P is the technical part: restoring systems after a disaster, aiming for zero data loss. The D R P is part of the B C P.

### Recovery metrics
- RTO: `Maximum time to restore service` — Recovery Time Objective · how long can it be down?
- RPO: `Maximum acceptable data loss (in time)` — Recovery Point Objective · defines how often backups are made
- MTD: `MTD ≥ RTO + WRT` — Maximum Tolerable Downtime · WRT = time to verify and resume
> Narration: The R T O is the maximum time to restore the service. The R P O is the maximum acceptable data loss, measured in time, and it defines how often backups are made. The M T D is the maximum tolerable downtime, and it must be greater than or equal to the R T O plus the time to verify and summarize.

### Alternate sites
| Site | Equipment | Data | Recovery | Cost |
|---|---|---|---|---|
| Hot | full | Almost real time | Minutes or hours | High |
| Warm | Partial | Recent backups | Hours or days | Medium |
| Cold | Space only | None | Days or weeks | Low |

*Note:* The lower the RTO, the higher the cost
> Narration: A hot site has full equipment and almost real-time data, recovers in minutes and is the most expensive. The warm one has partial equipment and recent backups. The cold one only offers space and takes days or weeks, but costs little. The lower the R T O, the higher the cost.

### Backups and automation
- **Full, incremental, differential**
- **3-2-1 rule**: 3 copies, 2 media, 1 off-site
- Virtual **snapshots** to roll back quickly
- Back up FW, proxy, SIEM, routers, switches, WAF
- **SNMP** and a central console: automatic backups with push
> Narration: There are full, incremental and differential backups. The three, two, one rule calls for three copies, on two media, one off-site. Virtual snapshots allow a quick rollback. Firewall, proxy, S I E M, routers, switches and W A F are also backed up; each has its own interface, so it is automated with S N M P and a central console that pushes, instead of going one by one.

### High availability (HA)
| mode | operation | Licensing |
|---|---|---|
| Active-active | Both nodes work | Both are paid for |
| Active-passive | One waits; it receives config and queue | Shared |
| Passive-passive | They do not know each other's config | manual start |

*Note:* HA = no single point of failure · costs double
> Narration: High availability means having no single point of failure, and it costs double. In active-active, both nodes work and both licenses are paid for. In active-passive, one waits and, if the active one fails, it receives the configuration and the queue; the ping confirms that the network card is alive. In passive-passive, the nodes do not know each other's configuration and it is started manually.

### Failover, failback and split brain
1. **The active node fails**
2. **Failover: the role moves to the other node**
3. **The primary node is repaired**
4. **Failback: the role returns to the primary**
5. **Split brain: both believe they are active**
> Narration: If the active node fails, failover occurs: the role moves to the other node. When the primary is repaired, failback returns the role to it. The worst scenario is split brain, where both nodes believe they are active and share resources.

### Quiz: A plan that defines the maximum time to restore a service is measured with:
- a) RPO
- b) RTO
- c) Network MTD
- d) SNMP
**Correct: b** — The R T O is the target recovery time for the service.

### Quiz: If a backup is made every 4 hours, what is being defined?
- a) A 4-hour RTO
- b) A cold site
- c) An RPO of up to 4 hours
- d) Failback
**Correct: c** — The R P O is the maximum data loss over time, equal to the backup interval.

### Quiz: Both nodes believe they are active and share resources. This is called:
- a) Failover
- b) Failback
- c) Active-active
- d) split brain
**Correct: d** — It is split brain, the most dangerous scenario in a cluster.

### Case study
**Prompt:** A bank backs up its database every 6 hours. Its RTO is 2 hours and the primary server fails at 10:00. The last backup was at 06:00. The alternate site is hot.
**Solution:**
- **Current RPO**: 4 hours of data lost (06:00 to 10:00)
- The backup every 6 h allows up to **6 h** of loss: RPO = 6 h
- **RTO**: the service must be back before **12:00**
- Hot site: meets the 2 h RTO
- To reduce loss: more frequent backups or replication

### Exam summary
- **BCP** = the business keeps going; **DRP** = restore IT
- **RTO** recovery time · **RPO** data loss
- Sites: hot, warm, cold
- **HA**: active-active, active-passive, passive-passive
- **Failover**, **failback**, **split brain**
> Narration: For the exam: B C P keeps the business going and D R P restores IT. R T O is recovery time and R P O is data loss. There are hot, warm and cold places. High availability can be active-active, active-passive or passive-passive, with failover, failback and the risk of split brain.

## 10 - Research topics - Deep Web, Silk Road and Blockchain
*Spec:* `specs/Security - 10 - Research topics - Deep Web, Silk Road and Blockchain.json` · **Note:** Based on the course research guides and general knowledge

### Deep Web, Silk Road and Blockchain
*Anonymity, hidden markets and distributed ledgers*
<sub>Security · Topic 10</sub>
> Narration: In this video we review the three research topics of the course: the Deep Web and Tor, the Silk Road case, and Blockchain technology with its security risks.

### Layers of the Internet
| layer | What it is | Example |
|---|---|---|
| Surface web | Indexed by search engines | Wikipedia, news |
| Deep web | Not indexed; requires access | Email, banking, intranets |
| dark web | Hidden networks with special software | .onion sites on Tor |

*Note:* Deep web is not the same as dark web
> Narration: The surface web is what search engines index. The deep web is everything that is not indexed and requires credentials, such as email or online banking. The dark web is part of the deep web, accessible with special software, such as the point onion sites of Tor. Deep web is not the same as dark web.

### Tor: onion routing
**client → guard → Middle → exit → Destination**
- **client**: Encrypts in 3 layers
- **guard**: Know your IP
- **Middle**: Knows no one
- **exit**: Sees the destination
- **Destination**: Sees the exit's IP
*Each node removes one layer of encryption and only knows the previous and the next one*
> Narration: Tor encrypts the message in three layers, like an onion. The entry node knows your I P address. The middle node knows neither the origin nor the destination. The exit node sees the destination, and the destination only sees the I P of the exit node. Each node removes one layer and only knows the previous one and the next one.

### Silk Road (2011–2013)
- Black market on Tor, payments in **Bitcoin**
- Founded by **Ross Ulbricht** (“Dread Pirate Roberts”)
- It used **escrow** and seller reputation
- Shut down by the **FBI in October 2013**
- Sentenced to life in prison in 2015
> Narration: Silk Road was a black market on Tor that operated from 2011 to 2013 and accepted payments in Bitcoin. Ross Ulbricht created it, known as Dread Pirate Roberts. It used an escrow system and seller reputation. The F B I shut it down in October 2013 and Ulbricht was sentenced to life in prison in 2015.

### How they found him
| Mistake | Consequence |
|---|---|
| I have posted with his real email on a forum | I have linked his identity to the site |
| Technical question with the same email | He was connected to the site's code |
| Leak of the server's IP | The infrastructure was located |
| Purchases with his identity | The money flow was traced |

*Note:* The failure was operational, not in Tor's encryption
> Narration: Ulbricht was not discovered by breaking Tor. He posted with his real email on a forum, asked a technical question with the same email, there was a leak of the server's I P and the money flow was traced. The failure was operational, not in Tor's encryption.

### How Blockchain works
1. **A transaction is created**
2. **The nodes validate it**
3. **It is grouped into a block with a hash**
4. **Mining: proof of work**
5. **The block is linked to the previous one**
> Narration: A transaction is created and the nodes validate it. Then it is grouped into a block with a hash. Through proof of work, miners compete to close it, and finally the block is linked to the previous one through its hash, which makes the record immutable.

### Bitcoin vs Ethereum
**Bitcoin**
- Created by **Satoshi Nakamoto** (2008–2009)
- Decentralized digital currency
- Proof of work
- No banking intermediaries
**Ethereum**
- Proposed by **Vitalik Buterin** (2015)
- Supports **smart contracts**
- Code that runs by itself
- The DAO attack in 2016
> Narration: Bitcoin was created by Satoshi Nakamoto between 2008 and 2009: a decentralized digital currency, with proof of work and no banks. Ethereum was proposed by Vitalik Buterin in 2015 and supports smart contracts, code that runs by itself. In 2016 it suffered the attack on The DAO, due to a flaw in the contract code.

### Risks and hacks
| attack | Description |
|---|---|
| Phishing | Steals the seed phrase or private key |
| 51% attack | Control the majority of the computing power |
| Smart contract flaw | Code error exploited (The DAO) |
| exchange hack | Theft of custodial funds (Mt. Gox) |

*Note:* Whoever has the private key controls the funds
> Narration: The most common attacks are phishing to steal the private key, the fifty-one percent attack, code flaws in smart contracts and hacking of exchanges, such as Mt. Gox. Whoever has the private key controls the funds.

### Quiz: The part of the Internet not indexed by search engines, such as email or online banking, is called:
- a) dark web
- b) Deep web
- c) Surface web
- d) Tor network
**Correct: b** — It is the deep web; the dark web is only a part of it.

### Quiz: In Tor, which node knows the client's real IP address?
- a) exit
- b) Middle
- c) guard
- d) Destination
**Correct: c** — The entry node, or guard, is the only one that knows the client's I P.

### Quiz: How was the Silk Road administrator identified?
- a) They broke Tor's encryption
- b) Bitcoin flaw
- c) A virus in the browser
- d) Through operational mistakes such as using his real email
**Correct: d** — It was due to operational mistakes, not to compromising Tor.

### Case study
**Prompt:** A company wants to register contracts so that no one can alter them afterwards. It uses a blockchain where an attacker controls 55% of the computing power. What risk exists and what should the company do?
**Solution:**
- **Risk**: **51% attack**, it can rewrite recent blocks
- It could double-spend or reverse transactions
- Mitigate: a larger and more decentralized network
- Wait for more **confirmations** before accepting a record as valid
- Audit the smart contracts and protect the private keys

### Exam summary
- **Deep web** ≠ **dark web**
- **Tor**: 3 layers, guard, middle, exit
- **Silk Road**: brought down by operational mistakes
- **Blockchain**: blocks linked by hash
- Risks: phishing, 51%, smart contracts
> Narration: For the exam: the deep web is not the dark web. Tor uses three layers with guard, middle and exit nodes. Silk Road fell due to operational mistakes. Blockchain links blocks through hashes, and its risks are phishing, the fifty-one percent attack and flaws in smart contracts.

