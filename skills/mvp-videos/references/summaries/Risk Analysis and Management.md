<!-- hash: 784c015d5947 -->
# Risk analysis and management (summary)

## 01 - Introduction: governance as risk management and CIA
**Key concepts**
- Governance = risk management; all systems are subject to risk.
- DBIR (Verizon): incident = event that compromises an asset (it may not expose data); breach = data actually exposed.
- CIA triad: confidentiality (only those who should see it do; encryption, access control), integrity (real data; hashes, signatures, auditing), availability (accessible when needed). Each control protects at least one pillar.
- Nines: 99 % ≈ 3.65 days/year; 99.9 % ≈ 8.76 h; 99.99 % ≈ 52.6 min; 99.999 % ≈ 5.26 min (classic target).
- 2 days down per year ≈ 99.5 %.

**Rules applicable to the product**
- Show each user only the data required according to its sensitivity, with role-based access control.
- Encrypt sensitive data.
- Protect integrity with hashes or signatures and record every modification of critical data in an audit log.
- Set an availability target in nines and translate it into allowed minutes of downtime per year.
- Keep backups and a recovery plan (ransomware).
- Distinguish between incidents and breaches in the security log.

**Suggested artifacts**
- Table of nines vs. maximum annual downtime.
- Matrix of controls by CIA pillar.
- Case analysis (which pillar failed and which control is missing).

## 02 - Governance: mission, goals, objectives and types of policies
**Key concepts**
- Mission → goal → measurable objectives → policies → standards.
- CSR improves word of mouth (WOM).
- Types of policies: senior (management, legal responsibility), regulatory (laws and industry, mandatory, with auditors), advisory (recommendation, without consequences), informative (only informs).
- Policies change with the company; from an extensive standard, only the guidelines that apply to the line of business are followed.

**Rules applicable to the product**
- Define measurable objectives derived from the product's mission and goal.
- Classify each product policy as senior, regulatory, advisory or informative.
- Treat regulatory requirements as mandatory and auditable (e.g., data protection law).
- Write mandatory rules with "must"; recommendations ("passwords of 12 characters are recommended") are advisory and are not enforced.

**Suggested artifacts**
- Mission → goal → objectives chain.
- Policy classification table.

## 03 - Standards, baselines, guidelines, procedures and SLAs
**Key concepts**
- Hierarchy: policy (what, general rules) → standard (mandatory, e.g., ISO) → baseline (minimum, prerequisite) → guideline (recommended, not mandatory) → procedure (steps, mandatory; "algorithm").
- SLA: IT provider–client agreement; manages third parties; defines minimum performance and reaction times.
- Example metrics: 99.9 % monthly availability, response to critical incident ≤ 1 h, resolution ≤ 8 h, penalty (credit) if breached.

**Rules applicable to the product**
- Sign an SLA with each provider (hosting) with measurable availability, response time, resolution time and penalty.
- Define a minimum configuration baseline for each server.
- Document step-by-step procedures for critical operations (e.g., restoring the server).
- Separate what is mandatory (standards, procedures) from what is recommended (guidelines).

**Suggested artifacts**
- SLA metrics table.
- Restoration procedure.
- Baseline document.

## 04 - International standards and compliance: HIPAA, PCI DSS, COBIT, GDPR
**Key concepts**
- HIPAA (U.S. law): patient data; correct incorrect information, isolate the architecture, train staff, control disclosure.
- PCI DSS: credit cards; show only the last 4 digits; protect stored and in-transit data.
- COBIT (ISACA): IT governance framework; rates areas to decide what to improve.
- GDPR (EU): applies to any system with data of European citizens; cookie notices.
- SIEM: monitors everything and generates reports for auditing under the four frameworks.

**Rules applicable to the product**
- Never show the full card number: mask everything except the last 4 digits.
- Encrypt stored and in-transit card data.
- Isolate health data in independent infrastructure; do not mix it with normal data.
- If there are European users, comply with GDPR, including the cookie notice.
- Centralize monitoring and audit reports (SIEM).

**Suggested artifacts**
- Table of frameworks applicable by type of product data.

## 05 - Personnel security: hiring, agreements and dismissal
**Key concepts**
- Hiring: references, data (résumé, employment, ID), records (bank, military, civil service), tests (drugs, polygraph, psychometric).
- Agreements and NDAs upon joining and upon being promoted to a more sensitive position.
- Secure dismissal: exit interview, return of keys/badges/materials, escort, change passwords and remove access, notify colleagues.
- Unambiguous job description: technologies, experience, legal bases, penalties.

**Rules applicable to the product**
- Revoke all access (users, passwords, email, files) of a terminated user the same day, immediately.
- Allow disabling an account at the moment of notification, without leaving active sessions.

**Suggested artifacts**
- Secure dismissal checklist (offboarding).

## 06 - Roles, separation of duties and job rotation
**Key concepts**
- Owner: owner, ultimate responsible party, classifies assets and defines who has access.
- Custodian: regular backups and restoration, permissions and directories, creating users and assigning/denying permissions, secure infrastructure.
- User: end user who follows the policies.
- Separation of duties: one person initiates, another approves (cross-control); avoids fraud and single points of failure.
- Job rotation and mandatory vacations: reduce fraud and dependency.

**Rules applicable to the product**
- Assign an owner to each data set who defines who has access.
- Implement separation of duties in critical operations: the person who creates ≠ the person who approves ≠ the person who pays.
- Prevent the same user from initiating and approving the same critical transaction.
- Run regular backups and verify restoration.
- Manage user creation and the assignment or denial of permissions explicitly.

**Suggested artifacts**
- Owner/custodian/user role matrix.
- Dual control flow (initiates/approves).

## 07 - Risk concepts: threat, vulnerability, asset and protection
**Key concepts**
- Asset (resource, process or system with value), threat (natural or human), vulnerability (absence or weakness of protection), protection (reduces risk, not to zero).
- Tangible (hardware, servers, UPS, patents) vs. intangible (code, public image, access, privacy).
- Resource → process → product → system: each one is an asset; without value it is not an asset.
- Human threats: unauthorized access, errors, data injection, theft, malicious code.
- Vulnerability priority = impact cost · probability · frequency.
- Risk = threat × vulnerability × asset value.

**Rules applicable to the product**
- Inventory the product's assets (servers, code, data, access) and their value.
- Protect against data injection and unauthorized access.
- Associate each threat with the protection that covers it and detect threats without protection (e.g., antivirus does not cover physical loss: require a backup).

**Suggested artifacts**
- Asset / threat / vulnerability / protection table.
- Vulnerability priority score.

## 08 - Asset valuation and threat identification and prioritization
**Key concepts**
- Identification → analysis → protection.
- Valuation: initial (purchase, licenses, development, maintenance, support; the most common), organizational (acquire or recreate the information), external public (patents, proprietary code, reputation).
- Quantitative (software, probabilities) or qualitative (estimation) approach.
- Prioritize: top 3–5 assets → threats → consequences → frequency and probability → address high priority first, from medium upward; one at a time.
- Unlikely and very costly: decide with cost-benefit.

**Rules applicable to the product**
- Keep proprietary code and confidential information out of public view.
- Prioritize mitigations by severity, frequency and probability, addressing the high ones first.
- Limit the initial analysis to the 3–5 priority assets.

**Suggested artifacts**
- Asset valuation table.
- Threat prioritization table (severity, frequency, probability).

## 09 - Qualitative vs. quantitative analysis and risk treatment
**Key concepts**
- Qualitative: high/medium/low, fast, subjective; quantitative: money, requires data, allows cost-benefit.
- SLE = asset value × exposure factor; ALE = SLE × ARO.
- Value of a protection = ALE before − ALE after − annual cost; if > 0, it is worthwhile.
- Example: Q100,000 × 0.40 = Q40,000; ALE 20,000 → 4,000; 20,000 − 4,000 − 8,000 = Q8,000 → worthwhile.
- Treatment: reduction (encryption, antivirus), assignment (insurance), avoidance, acceptance. Residual risk never reaches zero.
- Costs tied to KPIs; internal audits help discover the ALE.

**Rules applicable to the product**
- Assign each recorded risk one of the four responses: reduce, assign, avoid or accept.
- Adopt a protection only if ALE before − ALE after − annual cost > 0.
- Document the accepted residual risk.

**Suggested artifacts**
- SLE / ALE / protection value calculation.
- Risk treatment matrix.

## Application to the MVP
1. Apply role-based access control and show only the necessary data (confidentiality).
2. Record every modification of critical data in an audit log and protect integrity with hashes or signatures.
3. Set an availability target (e.g., 99.9 % ≈ 8.76 h/year) and back it with verified backups and a recovery plan.
4. Separate duties in critical operations: the person who initiates cannot approve.
5. Immediately revoke all access and sessions of a terminated user.
6. If cards are processed, mask everything except the last 4 digits and encrypt at rest and in transit (PCI DSS); if there are European users, comply with GDPR.
7. Keep a risk register (asset, threat, vulnerability, protection) prioritized by severity, frequency and probability.
8. Justify each control with ALE before − ALE after − cost > 0 and assign a response (reduce, assign, avoid, accept).
9. Require SLAs with metrics and penalties from hosting providers.
