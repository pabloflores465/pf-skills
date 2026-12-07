<!-- hash: 114759f28f52 -->
# Security — summary

## 01 - Introduction to information security and the CIA triad
**Key concepts**
- Security: that functionality is not affected and that nothing and no one is compromised in a data transaction or transfer. Reference: Verizon DBIR.
- CIA triad: Confidentiality (authorized parties only; controls: encryption, access control), Integrity (no unauthorized alteration; controls: hash, signatures, version control), Availability (accessible when needed; threats: DoS, ransomware, failures; controls: redundancy, backups, DRP).
- Data states: at rest at the source (disk encryption, access control), in transit (TLS, VPN), at rest at the destination (same controls as at the source).
- Security was added afterwards, not in the initial design; key questions: who (authentication), what and when (access control), process isolation.

**Rules for the product**
- Classify every product threat by CIA pillar and assign at least one control to each pillar.
- Encrypt sensitive data at rest (DB/disk) and in transit (TLS) along the entire path, including the destination.
- Design security from the start (authentication, access control and isolation), not as a later add-on.

**Suggested artifacts**
- Incident → CIA pillar → control table.
- Data flow diagram marking the three states (rest at source, transit, rest at destination) and their control.

## 02 - Security in software development and web attacks
**Key concepts**
- Distributed applications: software integrity (do not trust client data; the fake GPS case in Pokémon Go), data integrity (price/balance not modified), access control (expired session, password change, last login).
- Remote KVM management (iDRAC, iLO, IMM) reachable by IP: it must be protected and segmented.
- CVE (CVE-AAAA-NNNN, public identifier), CVSS (severity 0–10), 0-day (no patch); signature-based antivirus does not detect 0-days: heuristics, patches and monitoring. Pentesting = authorized testing.
- SQL Injection → parameterized queries, validation, least privilege. XSS (reflected, stored, DOM) → encode output, validate input, CSP. CSRF → anti-CSRF tokens, SameSite cookies.
- OWASP Top 10 (2021): A01 Broken Access Control, A02 Cryptographic Failures, A03 Injection, A04 Insecure Design, A05 Security Misconfiguration, A06 Vulnerable and Outdated Components, A07 Identification and Authentication Failures, A08 Software and Data Integrity Failures, A09 Security Logging and Monitoring Failures, A10 SSRF.

**Rules for the product**
- Every SQL query uses parameters (prepared statements); concatenating user input is forbidden.
- The app's DB user operates with least privilege.
- Encode all output that renders user content and define a CSP header.
- Every state-changing action in a web session requires an anti-CSRF token and cookies with SameSite.
- Validate all client data on the server (prices, balances, location); never trust the client.
- Sessions expire; log the last login and allow password changes.
- Review the product against the 10 OWASP 2021 categories before publishing; monitor dependency CVEs.

**Suggested artifacts**
- OWASP Top 10 checklist per feature.
- SQLi and stored XSS tests on login and forms (e.g. forum/comments).

## 03 - Access control
**Key concepts**
- Allow/deny a subject the use of an object: who, what and when; goal: reduce risk.
- Types: preventive, detective (logs, cameras), corrective (temporarily mitigates, e.g. locking a user), deterrent, recovery (backups; affects availability), compensating.
- AAA: identification, authentication, authorization (whitelist/blacklist, per user or role), auditing (accountability, legal evidence).
- Categories: administrative, technical (LDAP, encryption, firewalls), physical; SLA to require physical control from a provider.
- Factors: something I know, something I have, something I am; more factors = more security; SSO.
- Models: DAC (owner, rwx), MAC (classification labels), RBAC (roles), ABAC (attributes: user, resource, time, location). Linux r=4, w=2, x=1 (640 = rw-r-----, 750 = rwxr-x---).

**Rules for the product**
- Implement identification, authentication, authorization and auditing as separate services.
- Assign permissions by role (RBAC) or attributes (ABAC), never ad hoc user to user.
- Offer MFA (something I know + something I have) at least for privileged accounts.
- Log every relevant action in the audit trail with subject, object and time.
- On compromise, lock the account (corrective) and document the recovery control.

**Suggested artifacts**
- Role × resource × action matrix (RBAC).
- Table of controls by type (preventive, detective, corrective…) for the product.
- Octal permission calculation for files/servers.

## 04 - Network security I: OSI-TCP-IP and Wi-Fi (WEP-WPA2)
**Key concepts**
- OSI 7 layers ↔ TCP/IP 4 layers; ports at transport (layer 4), IP/ICMP at network (layer 3); the basis of troubleshooting.
- Packet: destination port (80, 443, 22…), TCP flags (SYN), TTL (hops; used by traceroute), ICMP (ping).
- Encryption is not mandatory in the base network → TLS, VPN, IPsec.
- WEP: RC4, 24-bit IV (2²⁴ = 16 777 216; at 1 000 pkt/s it is exhausted in ≈ 4,7 h), CRC-32: broken. WPA: RC4+TKIP, obsolete. WPA2 (802.11i): AES-CCMP, PSK or Enterprise 802.1X, 4-way handshake. WPA3: SAE, AES 128/192, resists offline dictionary attacks.
- Weaknesses: a weak PSK key falls to an offline dictionary; WPS with PIN; evil twin.

**Rules for the product**
- All application traffic travels encrypted (TLS); the network is never assumed to be secure.
- Environment networks: WPA3 or WPA2-AES with a long, unique key; WEP and WPS disabled; 802.1X in the enterprise.
- Segment the guest network and monitor for unauthorized access points.

**Suggested artifacts**
- Table of ports/services exposed per layer.
- IV exhaustion / key space calculation.

## 05 - Network security II: defense devices and attacks
**Key concepts**
- Topology: Internet → Router → Firewall/WAF/IPS → Reverse proxy/load balancer → Switch → servers (WebApps + RASP, DB); the SIEM receives logs from all of them; defense in depth.
- Firewall (iptables), NGFW (deep inspection, apps, IPS), forward proxy (hides the client), reverse proxy (masks technology, IP and DB version), load balancer (high availability).
- WAF (HTTP/HTTPS layer 7: SQLi, XSS), DBF (anomalous SQL queries), RASP (inside the app), IDS detects/IPS blocks, SIEM centralizes and correlates, anti-DDoS (Arbor).
- Attacks: DoS/DDoS (anti-DDoS, rate limits, balancing), IP spoofing (ingress/egress filtering BCP 38), MITM (TLS, DAI, VPN), dictionary and brute force (long keys, lockout, MFA). 26⁶ = 308 915 776 vs a 10 000-entry dictionary.

**Rules for the product**
- Publish the application behind a reverse proxy/load balancer; do not expose technology, IP or DB version.
- Place a WAF in front of the web app.
- Apply rate limits (rate limiting) on public and login endpoints.
- Lock the account after failed attempts and require long keys + MFA against dictionary/brute force.
- Send logs from all components to a central system (SIEM) with correlation.

**Suggested artifacts**
- Network diagram with the location of each defense device.
- Key space calculation (brute force vs dictionary).

## 06 - Cryptography and PKI
**Key concepts**
- Symmetric (AES, 3DES, ChaCha20; n(n−1)/2 keys), asymmetric (RSA, ECC, Diffie-Hellman; n pairs), hash (SHA-256; MD5 and SHA-1 broken), digital signature (private key signs, public key verifies; authenticity and non-repudiation). Kerckhoffs's principle.
- Hybrid TLS: server certificate → validation (chain, dates, domain) → session key (asymmetric/DH) → data with AES.
- PKI: CA signs, RA verifies identity, X.509, CRL/OCSP (revocation), root → intermediate → end-entity chain.
- Certificates: single, multiple (SAN), wildcard (*.domain, one level); DV/OV/EV validation. Key lifecycle: generate, distribute, store (HSM), rotate, revoke, destroy.
- Attacks: brute force (AES-256), dictionary/rainbow tables (salt + slow hash bcrypt), MITM (validate chain, HSTS), collision (no MD5/SHA-1), implementation (patches, proven libraries).

**Rules for the product**
- Passwords stored with a slow salted hash (bcrypt); never MD5/SHA-1 or plaintext.
- Use proven cryptographic libraries; do not invent algorithms or rely on hiding them.
- HTTPS with a valid CA certificate (SAN or wildcard depending on domains) and an HSTS header.
- Sensitive data encrypted with AES (preferably AES-256).
- Define a key/certificate rotation and revocation procedure; keep keys out of the code (HSM or secrets manager).

**Suggested artifacts**
- Certificate inventory (domains, type, expiry).
- Calculation of the number of symmetric vs asymmetric keys.
- TLS handshake diagram.

## 07 - Secure architecture and design: models and hardening
**Key concepts**
- Deployment: public cloud SaaS/PaaS (patching, SLA), private IaaS (exclusive use), hybrid (high availability), on-premises (responsible for everything); decision based on data, cost, compliance and control.
- Air gap: physically isolated (0 closed/1 open); rings 0 (critical) → 1 (data) → 2 (apps/users) → DMZ → Internet.
- Defense in depth: several layers, combining at least two controls; perimeter (firewall, WAF, IPS), network (segmentation, VLAN, DMZ), data (crypto, DBF), people (MFA, least privilege, auditing).
- Hardening: audit components, remove what is unnecessary, close ports (iptables), change factory credentials and remove leftover accounts, minimal permissions and patches.
- Case: close 23 (Telnet) and 3306 (DB), restrict 22 to management IPs, 80/443 with redirect to HTTPS.

**Rules for the product**
- Justify the deployment model (public/private/hybrid/on-premises) based on data, cost and compliance.
- The DB never exposed to the Internet (port 3306 publicly closed); SSH only from management IPs; HTTP redirects to HTTPS.
- No environment with default credentials; unused accounts removed.
- Public services in a DMZ separated from internal data.
- Combine at least two control layers for each exposed asset.

**Suggested artifacts**
- Ring/zone diagram with DMZ.
- Hardening checklist per server (ports, accounts, patches).

## 08 - Governance, policies and compliance
**Key concepts**
- Mission, goals (measurable and realistic), objectives (milestones); assets with value that depreciates; protect according to value.
- Policies: regulatory (mandatory with penalties), advisory, informative. Hierarchy: policy → standard → baseline → guideline (not mandatory) → procedure.
- SLA: sets a third party's minimum performance and response. CSR is not a standard.
- Frameworks: NIST SP 800-53 (controls), ISO/IEC 27001 (domains), HIPAA (health), PCI DSS (cards), GDPR (EU personal data), ITIL, COBIT.
- Risk: SLE = AV × EF; ALE = SLE × ARO; responses: mitigate, transfer, accept, avoid; a control is worth it if it costs less than the loss avoided (e.g. 100 000 × 0,4 = 40 000; × 0,5 = 20 000/year > 8 000 control).
- Classification: public, internal, confidential, restricted/secret; the data owner classifies.

**Rules for the product**
- Classify every product data item (public/internal/confidential/restricted) and apply encryption + strict control to restricted data.
- Identify the applicable regulations (PCI DSS if there are cards, GDPR if there is EU personal data, HIPAA if there is health data).
- Every third-party provider with an SLA setting minimum performance and response time.
- Justify each control with ALE: annual cost of the control < ALE avoided.

**Suggested artifacts**
- Data classification table.
- SLE/ALE calculation per main risk.
- Regulatory compliance matrix.

## 09 - Business continuity (BCP) and disaster recovery (DRP)
**Key concepts**
- BCP: the business keeps running (people, processes, technology); DRP: restore IT, part of the BCP, aims for 0 loss.
- RTO (maximum restoration time), RPO (maximum data loss in time = backup interval), MTD ≥ RTO + WRT.
- Hot sites (minutes/hours, high cost), warm (hours/days), cold (days/weeks, low); the lower the RTO, the higher the cost.
- Full/incremental/differential backups; 3-2-1 rule; snapshots; back up FW, proxy, SIEM, routers, WAF; automate with SNMP and a central console.
- HA without a single point of failure (costs double): active-active, active-passive, passive-passive; failover, failback, split brain.

**Rules for the product**
- Define numeric RTO and RPO for the product and verify that MTD ≥ RTO + WRT.
- Backup frequency ≤ defined RPO.
- Backups with the 3-2-1 rule (3 copies, 2 media, 1 off-site), automated.
- Eliminate single points of failure in critical components and define the HA mode and split-brain prevention.
- Document failover and failback procedures.

**Suggested artifacts**
- RTO/RPO/MTD table per service.
- Calculation of actual data loss on failure (e.g. backup 06:00, failure 10:00 → 4 h).
- HA diagram with failover.

## 10 - Research topics: Deep Web, Silk Road and Blockchain (source: general knowledge)
**Key concepts**
- Surface web, deep web (not indexed, requires access), dark web (.onion on Tor); deep ≠ dark.
- Tor: 3 layers; the guard knows the client's IP, the middle knows no one, the exit sees the destination.
- Silk Road (2011–2013): fell due to operational mistakes (real email, server IP leak), not because Tor was broken.
- Blockchain: transaction → validation → block with hash → proof of work → link to the previous one (immutable). Bitcoin (Nakamoto, 2008–2009), Ethereum (Buterin, 2015, smart contracts; The DAO 2016).
- Risks: private key/seed phrase phishing, 51 % attack, flaws in smart contracts, exchange hacks (Mt. Gox).

**Rules for the product**
- Avoid operational leaks: do not expose the server's source IP or link personal identities to the infrastructure.
- If blockchain is used: wait for several confirmations before treating a record as valid, audit the smart contracts and protect the private keys.

**Suggested artifacts**
- Blockchain risk analysis (control of computing power, confirmations).

## Application to the MVP
1. SQL queries always parameterized, DB user with least privilege and server-side validation of all client data (OWASP A03).
2. Passwords with a slow salted hash (bcrypt), MFA for privileged accounts, lockout after failed attempts and rate limiting on login.
3. TLS on all traffic with a valid certificate + HSTS; sensitive data encrypted at rest.
4. Role-based authorization (RBAC matrix) and an audit trail of relevant actions (OWASP A01, A09).
5. Output encoding + CSP against XSS; anti-CSRF tokens and SameSite cookies.
6. Deployment hardening: no default credentials, DB not exposed, only 80/443 public, app behind a reverse proxy/WAF.
7. Defined RTO and RPO, automatic 3-2-1 backups with frequency ≤ RPO and restore testing.
8. Data classification and verification of applicable regulations (GDPR, PCI DSS) before handling personal data or payments.
9. Dependency review against CVEs and the OWASP Top 10 2021 checklist before every release.
