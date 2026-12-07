# Risk Analysis and Management

Videos: 9. Name in the specs: Risk Analysis and Management.

## 01 - Introduction- governance as risk management and CIA
*Spec:* `specs/Risk Analysis and Management - 01 - Introduction- governance as risk management and CIA.json` · Source: class slides

### Governance as risk management and the CIA triad
*Confidentiality, integrity and availability*
<sub>Risk Analysis and Management · Topic 1</sub>
> Narration: In this video we see why governance is a way to manage risks, what breach reports say, and the C I A triad: confidentiality, integrity and availability.

### Governance = risk management
- Applies to **all fields**: companies, UN, NGOs, governments
- All systems are **subject to risk**
- It is based on **good and bad management practices**
- Implication: ==there is a lot of work== to do
> Narration: Governance is a form of risk management. It applies to all fields: companies, the UN, non-governmental organizations and governments. All systems are subject to risk, and we learn from the good and bad practices of others. The implication is that there is a lot of work to do.

### DBIR Report (Verizon)
**Incident**
- Event that **compromises** an asset
- There may or may not be data exposure
- Reported as **verified incident**
**gap**
- **Breach**: the data was exposed
- It is the confirmed subset
- They are the ones that **did pass**
> Narration: The D B I R, Verizon's Data Breach Investigations Report, distinguishes between incidents and breaches. An incident is an event that compromises an asset, although data is not always exposed. A breach is when the data was exposed: it is what did happen.

### The CIA Triad
**Confidentiality → Integrity → Availability**
- **Confidentiality**: Only see who should
- **Integrity**: Real data
- **Availability**: Always accessible
*Each security control protects at least one of the three pillars*
> Narration: The C I A triad has three pillars. Confidentiality: only the data should be seen by those who should see it. Integrity: that the data is real and has not been altered. Availability: that the system is accessible when it is needed. Each security control protects at least one of the three.

### Confidentiality and integrity
| Pillar | Idea | Controls |
|---|---|---|
| Confidentiality | Show only the required data based on your sensitivity | Encryption, access control |
| Integrity | The data shown is the real one | Hashes, signatures, audit |

*Note:* Sensitivity depends on system priority
> Narration: Confidentiality consists of showing only the required data, according to its sensitivity, which depends on the priority of the system. It is protected with encryption and access control. Integrity guarantees that the data displayed by the system is real, and is protected with hashes, digital signatures and auditing.

### Availability: all nines
| Availability | Maximum fall per year |
|---|---|
| 99 % | ≈ 3.65 days |
| 99.9 % | ≈ 8.76 hours |
| 99.99 % | ≈ 52.6 minutes |
| 99.999 % | ≈ 5.26 minutes |

*Note:* Classic target: 99.999% (five nines)
> Narration: Availability is measured in nines. With ninety-nine percent, about three and a half days of fall per year are allowed. With three nines, about eight and a half hours. With four nines, about fifty-two minutes. And with five nines, the classic objective, just about five minutes a year.

### Quiz: Governance is described as a way of:
- a) Systems programming
- b) Risk management
- c) network design
- d) Accounting
**Correct: b** — Governance is risk management and applies to all fields.

### Quiz: Guaranteeing that the data displayed by the system is real is:
- a) Confidentiality
- b) Availability
- c) I do not repudiate
- d) Integrity
**Correct: d** — That is integrity: the data has not been altered.

### Quiz: A system with 99.999% availability can be down after approximately one year:
- a) 5 minutes
- b) 5 hours
- c) 5 days
- d) 52 minutes
**Correct: a** — Five nines equals about 5.26 minutes of fall per year.

### Case study
**Prompt:** A hospital allows any employee to view all patient records. Additionally, a doctor discovers that a dose was modified in a file without a record, and the system was down for 2 days due to ransomware. Identify which pillars of the CIA triad failed.
**Solution:**
- **Confidentiality**: everyone sees everything; lack of access control
- **Integrity**: dose altered without registration; audit missing
- **Availability**: 2 days down; ≈ 99.5% annually, far from 99.999%
- The **three** pillars failed
- Measures: roles, hashes and logs, backups and recovery plan

### Exam summary
- **Governance** = risk management
- **Incident** vs **gap** (DBIR)
- **C**confidentiality · **I**integrity · **A**availability
- Five nines ≈ **5 min** fall per year
- All systems are subject to risk
> Narration: Takeaway to the exam: Governance is risk management. An incident is not the same as a breach. The C I A triad is confidentiality, integrity and availability, and five nines is about five minutes of decline per year. All systems are subject to risk.

## 02 - Governance- mission, goals, objectives and types of policies
*Spec:* `specs/Risk Analysis and Management - 02 - Governance- mission, goals, objectives and types of policies.json` · Source: class slides

### Governance: mission, goals, objectives and policies
*The four types of policies*
<sub>Risk Analysis and Management · Topic 2</sub>
> Narration: In this video we see how governance starts from the mission, goals and objectives, and how organizations enforce them with policies: senior, regulatory, consultative and informative.

### From mission to action
**Mission → Goal → Goals → Policies → Standards**
- **Mission**: Reason for being
- **Goal**: Where to get there
- **Goals**: Measurable
- **Policies**: Internal rules
- **Standards**: How to comply
*The organization enforces compliance through policies and standards*
> Narration: Everything is part of the mission, the reason for being of the organization. From it comes the goal, where you want to go, and from the goal comes the measurable objectives. Internally, the organization enforces all of this through policies and standards.

### Corporate social responsibility
- **R S E** is important in goals
- Examples: helping the environment, social programs, scholarships
- Improves **word of mouth** (WOM, word of mouth)
- Helps **reduce our share** of incidents
> Narration: Corporate social responsibility is important in goals. It includes helping the environment or promoting social programs. It serves to improve word of mouth, W O M, and helps reduce our share of incidents.

### Types of policies
| guy | for whom | Compliance |
|---|---|---|
| Senior | Management and leadership | Legal liability |
| Regulatory | Laws and industry | Mandatory; there are auditors |
| Advisory | Recommendations | No consequences |
| Informative | Just informed | No requirements |

*Note:* Policies are not written in stone: they change
> Narration: The senior policy is designed for management and leadership, and binds legal responsibility. The regulations follow federal, state or industry laws, it is mandatory and there are auditors. The consultative, or advisory, are recommendations, and if they are not followed there are no consequences. The information only informs, without explicit requirements. Policies are not written in stone: they change with the company.

### real examples
**Regulatory**
- **Driver license**
- **Circulation card**
- There is always a **consequence**
- Behind there is a law
**Advisory**
- Recommendation: **if you follow it, you will do well**
- A warning, not an order
- If you do not comply **there is no audit**
- No consequences
> Narration: An example of regulatory policy is the driver's license or the circulation card: there is always a consequence, because behind it there is a law. On the other hand, an advisory policy is a recommendation: if you comply with it you will be fine, but if you don't, there will be no audit or consequence.

### Senior policy and standards
- Senior: management, legal responsibility if the team does not reach the goal
- Example: management policy to access what you need
- The **standards** define criteria for lower levels
- Ex.: **Scrum** and agile meetings
- **Only the guidelines** that apply to the line of business can be followed.
> Narration: The senior policy binds management's legal responsibility when the team does not reach the goal. Standards, on the other hand, define criteria for lower levels, for example Scrum and agile meetings. If a standard is one hundred pages long, only the guidelines that fit the line of business are followed.

### Quiz: A policy that follows laws and always has consequences if it is not followed is:
- a) Informative
- b) Advisory
- c) Regulatory
- d) Senior
**Correct: c** — It is the regulatory one: mandatory, with laws and auditors.

### Quiz: A policy that only gives recommendations and has no consequences is:
- a) Advisory
- b) Regulatory
- c) Senior
- d) standard
**Correct: a** — The advisory recommends; Failure to comply does not generate consequences.

### Quiz: What policy is designed for management and binds legal responsibility?
- a) Informative
- b) Advisory
- c) Regulatory
- d) Senior
**Correct: d** — Senior policy is directed to management and leadership.

### Case study
**Prompt:** A company publishes: "It is recommended to use 12-character passwords", "Every employee must comply with data protection law", "The manager is legally responsible if his area does not meet the goal" and "Welcome to the intranet". Classify each policy.
**Solution:**
- 12-character passwords: **Advisory** (recommended)
- Data protection law: **Regulatory** (law and auditors)
- Manager legally responds: **Senior**
- «Welcome to the intranet»: **Informative**
- Policies may change with the company

### Exam summary
- **Mission → goal → objectives**
- **policies and standards** are enforced
- **Senior**, **Regulatory**, **Advisory**, **Informative**
- Regulatory = law and auditors; Advisory = no consequence
- CSR improves word of mouth
> Narration: To take to the exam: from the mission come the goals and objectives, which are enforced with policies and standards. The four types are senior, regulatory, advisory and informative. The regulatory one has law and auditors, the advisory one has no consequence, and social responsibility improves word of mouth.

## 03 - Standards, baselines, guides, procedures and SLA
*Spec:* `specs/Risk Analysis and Management - 03 - Standards, baselines, guides, procedures and SLA.json` · Source: class slides

### Standards, baselines, guides, procedures and SLA
*The documents that bring policy into practice*
<sub>Risk Analysis and Management · Topic 3</sub>
> Narration: In this video we see the documents that translate a policy into practice: standards, baselines, guides and procedures, and the service level agreement, or S L A.

### Documentary hierarchy
**Policy → standard → Baseline → Guide → steps**
- **Policy**: General rules
- **standard**: Mandatory
- **Baseline**: Minimum
- **Guide**: Recommended
- **steps**: Procedure
*From the general and obligatory to the specific and operational*
> Narration: The policy establishes the general rules. The standard defines how to comply with it and is mandatory. The baseline is the minimum necessary. The guide is a recommendation. And the procedure details the steps. We go from the general and obligatory to the specific and operational.

### Comparison
| Document | What is | Mandatory? |
|---|---|---|
| standard | Publications or year books, such as ISO | Yeah |
| Baseline | Foundation and prerequisite of the standard | No |
| Guide | Preparation of the company; recommended | No |
| Procedure | Steps to comply with policy and standard | Yeah |

*Note:* If you follow the guide, you reach the objective, but it is not mandatory
> Narration: Standards are publications or books that have been around for years, like I S O, and are mandatory. The baseline is the foundation and prerequisite to meet a standard, and is not mandatory. The guide is prepared by companies, and if you follow it you reach the objective, but it is not mandatory, like a study guide. The procedure is the steps to comply with the policy and standard, and it is mandatory.

### Policy vs procedure
**Policy**
- **Reglas establecidas**
- They are like **user manuals**
- They say **what** should be done
- High level
**Procedure**
- **Algorithm**: sequence of steps
- Solve a specific problem
- Tells **how** to do it
- Low level and detailed
> Narration: The policy is established rules, like user manuals. It tells what needs to be done, at a high level. The procedure is an algorithm, a succession of steps to solve a specific problem. It tells how to do it, in great detail.

### SLA: service level agreement
- Agreement between **IT provider** and **customer**
- It is used to **manage third parties** who manage it for me
- Defines minimum **performance and reaction times**
- Risk example: **misuse of resources**
- It is measured with metrics such as **availability** and response time
> Narration: The S L A is an agreement between the IT provider and the client. It is used to manage third parties who manage it for me. You define performance and minimum reaction times. An example of the risk it covers is the misuse of resources. It is measured with metrics such as availability and response time.

### Example of SLA metrics
| Metrics | Commitment |
|---|---|
| Availability | 99.9% monthly |
| Critical incident response | Maximum 1 hour |
| Resolution | Maximum 8 hours |
| Penalty | Credit if defaulted |

*Note:* SLA turns expectations into measurable commitments
> Narration: A typical S L A sets an availability, for example ninety-nine point nine percent monthly, a maximum response time to a critical incident, a maximum resolution time, and a penalty, such as a credit, if not met. The S L A turns expectations into measurable commitments.

### Quiz: Mandatory documents that come from years-old publications, such as ISO, are:
- a) Guides
- b) Baselines
- c) Procedures
- d) Standards
**Correct: d** — The standards are consolidated and mandatory publications.

### Quiz: A recommended but NOT mandatory document, prepared by the company, is:
- a) Guide
- b) standard
- c) Procedure
- d) Regulatory policy
**Correct: a** — The guide is recommended, but not required.

### Quiz: An agreement between the IT provider and the customer that sets minimum service levels is:
- a) To baseline
- b) An SLA
- c) A senior politician
- d) A procedure
**Correct: b** — That's the S L A, or service level agreement.

### Case study
**Prompt:** A company hires a hosting provider. You want to ensure 99.9% availability, response to critical failures within 1 hour, and a manual step-by-step to restore the server. Additionally, it has a list of optional good practices. Indicate which document corresponds to each need.
**Solution:**
- Availability and response with the provider: **SLA**
- Step-by-step manual to restore: **Procedure**
- List of optional good practices: **Guide**
- Minimum server configuration: **Baseline**
- Mandatory criteria adopted (e.g. ISO): **Standard**

### Exam summary
- **Standard**: mandatory, publications such as ISO
- **Baseline**: minimum, prerequisite
- **Guide**: recommended, not mandatory
- **Procedure**: steps, algorithm
- **SLA**: supplier-customer agreement
> Narration: To take to the exam: the standard is mandatory, like I S O. The baseline is the minimum and prerequisite. The guide is recommended and not mandatory. The procedure is a succession of steps. And the S L A is the service level agreement between provider and customer.

## 04 - International standards and compliance- HIPAA, PCI DSS, COBIT, GDPR
*Spec:* `specs/Risk Analysis and Management - 04 - International standards and compliance- HIPAA, PCI DSS, COBIT, GDPR.json` · Source: class slides

### International standards and compliance
*HIPAA, PCI DSS, COBIT and GDPR*
<sub>Risk Analysis and Management · Topic 4</sub>
> Narration: In this video we see four compliance frameworks: H I P A A, P C I D S S, COBIT and G D P R. Each one affects different company objectives.

### Panorama
| Frame | What protects | Origin |
|---|---|---|
| HIPAA | Patient data | US Law |
| PCI DSS | Credit cards | payment industry |
| COBIT | IT Governance | ISACA |
| GDPR | Data of European citizens | European Union |

*Note:* Each one covers a different area of the company
> Narration: H I P A A is a United States law that protects patient data. P C I D S S is the payments industry standard for protecting credit cards. COBIT is ISACA's framework for technology governance. And G D P R is the law of the European Union to protect the data of its citizens. Each one covers a different area.

### HIPAA: patient data
1. **Correct incorrect information**
2. **Isolate the architecture that manages it**
3. **train workers**
4. **Control the disclosure of information**
5. **Train at all levels**
> Narration: H I P A A protects the personal data of hospital patients. The infrastructure that manages them must be independent: normal information is not mixed with that of the standard. It calls for correcting incorrect information, isolating the architecture, training workers on how to handle the information, controlling its dissemination, and training all employees at all levels. When, how and what is shared is crucial.

### PCI DSS: credit cards
**What is**
- **Payment Card Industry**
- Protects the **cardholder** and the beneficiary bank
- Guidelines that came from **HIPAA**
**Example**
- **Do not show** all card digits
- Show only the **last four**
- Protect data in storage and in transit
> Narration: P C I D S S, Payment Card Industry, protects both the cardholder and the beneficiary bank, with guidelines that came from H I P A A. A classic example is not showing all card digits, only the last four, and protecting data in storage and in transit.

### COBIT (ISACA)
- **ISACA** is an institute that provides practices to manage technology
- COBIT is a **framework** with good IT governance guidelines
- Allows you to **rate areas** of the company
- It is decided **what to improve** and what not
- Better administration → better **budget** the following year
> Narration: ISACA is an institute that provides practices to manage technology. COBIT is its framework, with good guidelines for IT governance. It allows you to qualify areas of the company and decide what to improve and what not. The better administration, the better budget can be invested the following year.

### GDPR and the role of the SIEM
- Law promoted by the **European Union**
- Applies to **any system** that handles data of European citizens
- It can be seen in the **cookies** of the websites
- The **SIEM** is the brain: it monitors everything and produces reports
- These reports help the **audit** of the four frameworks
> Narration: G D P R is a law promoted by the European Union. Any system that handles data from European citizens must follow its rules, and this is noted in the cookie notices. The S I E M is the brain of the network: it monitors everything and produces reports that help the audit of these four frameworks.

### Quiz: What framework protects the personal data of hospital patients?
- a) PCI DSS
- b) COBIT
- c) HIPAA
- d) GDPR
**Correct: c** — H I P A A protects patient data.

### Quiz: The payments industry standard for protecting credit cards is:
- a) PCI DSS
- b) HIPAA
- c) COBIT
- d) ISO 27001
**Correct: a** — It is P C I D S S, Payment Card Industry Data Security Standard.

### Quiz: A Guatemalan company handles data of European citizens. What rule should you follow?
- a) HIPAA
- b) COBIT
- c) PCI DSS
- d) GDPR
**Correct: d** — G D P R applies to any system that handles data of European citizens.

### Case study
**Prompt:** An online store stores complete card numbers, sells to customers in Spain and has a medical history module for your health insurance. Management wants to measure how well it manages its IT to decide budget. What frameworks apply?
**Solution:**
- Full cards visible: **PCI DSS** (show only last 4)
- Customers in Spain: **GDPR** (European data, cookies)
- Medical History: **HIPAA** (isolate architecture)
- Measure IT management: **COBIT** (rate areas)
- The **SIEM** helps monitor and generate audit reports

### Exam summary
- **HIPAA**: pacientes
- **PCI DSS**: credit cards
- **COBIT**: IT governance (ISACA)
- **GDPR**: European data
- **SIEM**: monitoring and audit reports
> Narration: To take to the exam: H I P A A protects patients, P C I D S S protects cards, COBIT is ISACA's IT governance framework, and G D P R protects data of European citizens. The S I E M monitors and generates reports for the audit.

## 05 - Personnel security- hiring, agreements and dismissal
*Spec:* `specs/Risk Analysis and Management - 05 - Personnel security- hiring, agreements and dismissal.json` · Source: class slides

### Staff Safety
*Hiring, employment agreements and dismissal*
<sub>Risk Analysis and Management · Topic 5</sub>
> Narration: In this video we see how personnel safety reduces risks when hiring, signing agreements and when firing someone.

### Why it matters
- In Guatemala there is **crime and money laundering**
- A personnel check may seem normal, but **reduces risk**
- **international standards** are a must
- Even first world countries sometimes **do not apply them**
- A risk position requires **more verification**
> Narration: Staff safety matters because there is crime and money laundering in Guatemala. To personnel check it may seem normal, but it reduces the risk. International standards are a must, although even first-world countries sometimes do not apply them, and a risk position requires more verification.

### Verifications when hiring
| Verification | What is reviewed |
|---|---|
| References | Professional, work and personal |
| Data | CV, past jobs, IPR of the person |
| Other records | Bank, military, civil service |
| Evidence | Drugs, polygraph, psychometrics |

*Note:* For a risk position, the last jobs must be related to risks
> Narration: When hiring, professional, work and personal references are verified. The data is verified: the resume, past jobs and that the D P I belongs to the person. Also other records, such as banking, military or civil service, and drugs, polygraph and psychometric tests. For a risk position, the last jobs must be related to risks.

### Work agreements
**When are they signed?**
- By **joining** the company
- Being **promoted** to a more sensitive position
- Incluyen **NDA**
- Detallan **consecuencias**
**What do they specify?**
- What **you must give**
- What **the company will give you**: benefits
- **NDA**: do not go to the competition or within a radius
- Possibility of changing jobs
> Narration: Agreements are signed upon joining the company and when promoted to a more sensitive position. They include the N D A and detail the consequences. They specify what you must give and what the company will give you, such as benefits. The N D A can prohibit going to the competition, even within a certain radius.

### Safe dismissal
1. **Exit interview**
2. **Return keys, badges and material**
3. **Security accompanies you to the exit**
4. **Change passwords and remove access**
5. **Notify colleagues**
> Narration: In a certain dismissal, an exit interview is carried out, crucial to find out what ails the employee. Return keys, badges, parking permits and all material. Someone from security accompanies him to leave the perimeter. Passwords are changed and access to systems, emails and files is completely removed. And colleagues are notified who is no longer a collaborator and who is new.

### Job Description
- Eliminates **ambiguity** and confusion of requirements
- Define **technologies**, time and experience required
- Includes **legal bases**: what actions apply if the work is wrong
- Indicates penalties for **negligent work**
- They are guides: **they avoid risks**
> Narration: A good job description removes ambiguity: it defines technologies, time and experience required. It includes legal bases, that is, what actions the employee is subject to if the work is bad, and the penalties for negligent work. They are guides because with them we avoid risks.

### Quiz: Which of these is NOT part of a safe dismissal?
- a) Return keys and badges
- b) Remove access to systems
- c) Leave your passwords active for a few days
- d) Accompany him outside the perimeter
**Correct: c** — Passwords should be disabled immediately.

### Quiz: An agreement that prevents the employee from leaving with the competition is a:
- a) SLA
- b) NDA
- c) DPI
- d) Baseline
**Correct: b** — The N D A, confidentiality agreement, can limit competing or going to the competition.

### Quiz: A well-crafted job description mainly serves to:
- a) Eliminate requirements ambiguity and risk
- b) Increase salary
- c) Replace the interview
- d) Avoid the NDA
**Correct: a** — Removes ambiguity and confusion from requirements.

### Case study
**Prompt:** A systems administrator is fired in the afternoon. The next day it is detected that he still enters the servers with his username, and it is discovered that he took his corporate laptop and a badge. He had gone to work with the competition. What went wrong and what should have been done?
**Solution:**
- Failed: **unrevoked accesses** on the same day
- Failed: **laptop and badge** were not recovered
- Should have: **disable username and passwords** when notifying
- Had to: **return material** and security escort
- Should have: **NDA** signed and exit interview

### Exam summary
- **Recruitment**: references, data, records, tests
- **Agreements** and **NDA** upon entry and promotion
- **Dismissal**: return everything, remove access, escort
- **Job Description** unambiguous
- All this **avoids risks**
> Narration: To take to the exam: when hiring, references, data, records and tests are verified. The agreements and N D A are signed upon entry and upon promotion. Upon dismissal, everything is returned, access is removed and the person is escorted. And the unambiguous job description avoids risks.

## 06 - Roles, separation of duties and job rotation
*Spec:* `specs/Risk Analysis and Management - 06 - Roles, separation of duties and job rotation.json` · Source: class slides

### Roles, separation of duties and job rotation
*Owner, custodian, user and personnel controls*
<sub>Risk Analysis and Management · Topic 6</sub>
> Narration: In this video we see the roles of information security, separation of duties and job rotation, three controls that reduce the risk of fraud and depending on a single person.

### Information roles
| Role | who | Responsibility |
|---|---|---|
| Owner | Information owner | Ultimate Responsible; classifies and defines who accesses |
| Custodian | technical guard | Maintains the functional asset: backups and permissions |
| User | End user | Use the system following the policies |

*Note:* With few staff, the same person can be the owner and guard
> Narration: The owner is the owner of the information. It is ultimately responsible for protecting it, classifying assets into levels and defining who can access it. You may have monetary liability if you do not comply. The custodian is the technical custodian: it maintains the functional asset, makes regular backups and restores data, and configures permissions and directories. The user is the end user. With few staff, the same person can be owner and guard.

### The guard in action
- Perform **regular backups** and restore data
- Check **directories and file permissions**
- Create **users** and assign or **deny permissions**
- Check **defects** in the tools
- Maintains classified documents in **secure infrastructure**
> Narration: The custodian performs regular backups and restores data when needed. Verify that directories and file permissions are properly implemented. Create users, assign specific permissions, and deny them in any application. Checks for defects in tools and maintains classified documents in a secure infrastructure.

### Separation of duties
**Critical task → Person → Person B → Result**
- **Critical task**: is divided
- **Person**: start
- **Person B**: Approve
- **Result**: Cross control
*Avoid waste, abuse of resources and fraud*
> Narration: In separation of duties, a critical task is divided among several people. One person starts, another approves, and the result is cross-checked. This prevents waste, abuse of resources and fraud. This reduces dependency on individuals and avoids single points of failure, something difficult in small companies.

### Job rotation
**Benefits**
- Reduce waste, abuse and **fraud**
- Reduces **dependence** on a single person
- Gives **training** and growth
- Reduces **monotony** and fatigue
**Requirements**
- Requires **separation of duties** done well
- Move key personnel to **other positions**
- Fraud is **harder** to hide
- Can be difficult in **small companies**
> Narration: Job rotation reduces waste, abuse and fraud, reduces dependence on a single person, provides training and growth, and reduces monotony and fatigue. It requires a well-done separation of duties, moves key personnel to other positions, makes it more difficult to hide fraud, and can be difficult in small companies.

### Quiz: Who is ultimately responsible for protecting the information and defines who can access it?
- a) Custodian
- b) User
- c) Auditor
- d) Owner
**Correct: d** — The owner, owner of the information, is ultimately responsible.

### Quiz: Making regular backups and assigning file permissions is the responsibility of:
- a) Custodian
- b) Owner
- c) User
- d) general manager
**Correct: a** — They are technical tasks of the custodian.

### Quiz: The separation of functions mainly seeks to avoid:
- a) Staff turnover
- b) Training
- c) Fraud and dependence on a single person
- d) Use of standards
**Correct: c** — You reduce fraud, abuse and single points of failure.

### Case study
**Prompt:** In a small business, a single accountant creates suppliers, approves invoices, and issues payments. No one else reviews and you have never taken a vacation. A payment to a false supplier is discovered. What principles were violated and what should be done?
**Solution:**
- **separation of duties** was violated
- One person concentrates **create, approve and pay**
- Single point of failure: **individual dependency**
- Apply **position rotation** and mandatory vacations
- Separate: who creates suppliers ≠ who approves ≠ who pays

### Exam summary
- **Owner**: owner, ultimate responsible
- **Custodian**: backups, permissions, infrastructure
- **User**: end user
- **Separation of duties**: avoid fraud
- **Rotation**: reduce dependency and fraud
> Narration: To take the exam: the owner is the ultimate responsible, the custodian maintains backups, permissions and infrastructure, and the user is the end user. Separation of duties prevents fraud, and job rotation reduces dependence on a single person.

## 07 - Risk concepts- threat, vulnerability, asset and protection
*Spec:* `specs/Risk Analysis and Management - 07 - Risk concepts- threat, vulnerability, asset and protection.json` · Source: class slides

### Risk concepts
*Threat, vulnerability, asset and protection*
<sub>Risk Analysis and Management · Topic 7</sub>
> Narration: In this video we see the four basic concepts of risk analysis: asset, threat, vulnerability and protection, and how they relate to each other.

### The four concepts
| concept | Definition |
|---|---|
| Asset | Resource, process or system with value |
| Threat | Natural or human circumstances with adverse impact |
| Vulnerability | Absence or weakness of protection |
| Protection | Countermeasure that reduces risk |

*Note:* Protection reduces risk, but does not take it to zero
> Narration: An asset is a resource, process or system with value to the organization. A hazard is any natural or man-made circumstance that can cause an adverse impact. A vulnerability is the absence or weakness of protection. And a protection is a countermeasure that reduces the risk, but does not take it to zero.

### Asset Types
**Tangibles**
- **Hardware**, RAM, CPU, servers, UPS
- Patents and purchased software
- Its value is reflected in **cost and money**
**Intangibles**
- **Code**, programs, public image
- Access and privacy
- Value = **competitive advantage**
> Narration: Tangible assets are hardware, memory, processors, servers and UPS, as well as patents and software. Its value is reflected in cost and money. The intangibles are the code, the programs, the public image, access and privacy. Its value is competitive advantage.

### What is an asset
**Resources → process → Product → System**
- **Resources**: Hardware
- **process**: Script or program
- **Product**: process set
- **System**: It encompasses everything
*Each one is a different asset; If it has no value to the organization, it is not an asset.*
> Narration: A resource is something like hardware. A process is a program or script with input and output. A product is a set of processes, and depends on the system, which encompasses everything. Each is a different asset, and if something has no value to the organization, it is not an asset.

### Threats
- **Natural**: earthquakes, hurricanes, storms
- **Man-made**: unauthorized access, errors, data injection
- Also: strikes, labor disputes, theft, **malicious code**
- Greater impact on the asset = **higher priority**
- Threats **can be mitigated**
> Narration: Threats can be natural, such as earthquakes, hurricanes, and storms, or man-made, such as unauthorized access, bugs, data injection, strikes, labor disputes, theft, and malicious code. The greater the impact on the asset, the higher the priority. And threats can be mitigated.

### Vulnerability and risk
- Priority of a vulnerability: `impact cost · probability · frequency` — With this you obtain a high or low score
- risk: `Risk = Threat × Vulnerability × Asset value` — Without protection, the risk skyrockets
> Narration: The priority of a vulnerability depends on the cost of the impact, probability and frequency, and with this a high or low score is obtained. Risk combines the threat, vulnerability and value of the asset. Without protection, the risk skyrockets.

### Quiz: The absence or weakness of a protection that allows a threat to materialize is:
- a) an asset
- b) A vulnerability
- c) A countermeasure
- d) policy
**Correct: b** — That is the definition of vulnerability.

### Quiz: What is an example of an intangible asset?
- a) to server
- b) A UPS
- c) The public image of the company
- d) to laptop
**Correct: c** — The public image is intangible: its value is competitive advantage.

### Quiz: A countermeasure that reduces the risk associated with a threat is:
- a) protection
- b) an asset
- c) A vulnerability
- d) an incident
**Correct: a** — Protection reduces the risk, but does not eliminate it completely.

### Case study
**Prompt:** A clinic stores its records on an unbacked server in a seismic zone. You have an updated antivirus. Identifies assets, threats, vulnerabilities and protection.
**Solution:**
- **Active**: server and files (tangible and intangible)
- **Threats**: earthquake (natural) and malicious code (human)
- **Vulnerability**: no support
- **Protection**: antivirus; covers malware, not the earthquake
- **High risk**: no protection against seismic threat

### Exam summary
- **Active**: resource, process or system with value
- **Threat**: natural or human, adverse impact
- **Vulnerability**: protection weakness
- **Protection**: you reduce risk, not to zero
- Tangible vs intangible
> Narration: Takeaway for the review: the asset has value, the threat is natural or human, the vulnerability is a protection weakness, and protection reduces risk without bringing it to zero. Assets can be tangible or intangible.

## 08 - Asset valuation and threat identification and prioritization
*Spec:* `specs/Risk Analysis and Management - 08 - Asset valuation and threat identification and prioritization.json` · Source: class slides

### Asset valuation and threat prioritization
*From identifying value to deciding what to protect first*
<sub>Risk Analysis and Management · Topic 8</sub>
> Narration: In this video we see how assets are valued, how threats are identified and how they are prioritized according to their severity, frequency and probability.

### Basis of risk management
**ID → Analysis → Protection**
- **ID**: Assets and risks
- **Analysis**: Value and threats
- **Protection**: Countermeasures
*Initial analysis identifies risks through asset evaluation*
> Narration: Risk management is based on three elements. First the identification of assets and risks. Then the analysis, of value and threats. And based on the analysis, protection is provided. The initial analysis identifies risks through asset evaluation.

### Asset Valuation
| Value type | What's included | Difficulty |
|---|---|---|
| Initial | Purchase, licenses, development, maintenance, support | The most common |
| Organizational | Cost of acquiring or recreating the information | Difficult; It is usually intangible |
| Public external | Patents, proprietary code, reputation | Very difficult to measure |

*Note:* The owner must not be visible to the public
> Narration: The initial value includes purchase, licenses, development, maintenance and support, and is the most common valuation. Organizational value is the cost of acquiring or recreating information, and it is difficult because it is usually intangible. External or public value includes patents, proprietary code, and reputation, and is very difficult to measure. These things should not be in public view.

### What is the purpose of valuing?
- Identify which **risks are highest**
- Allows for a **cost-benefit** analysis
- Management decisions are based on this analysis
- Impacts **acquisition of protections**
- **quantitative** (software, probabilities) or **qualitative** (estimation by abstraction) approach
> Narration: Valuing assets allows you to identify which risks are higher and perform a cost-benefit analysis. Management decisions are based on that analysis, and it affects the acquisition of protections. The approach can be quantitative, with software and probabilities, or qualitative, with estimates by abstraction.

### Prioritize threats
1. **Choose priority assets (top 3 or 5)**
2. **Define the threats of each one**
3. **Identify the consequences**
4. **Estimate frequency and probability**
5. **Address high priority ones first**
> Narration: First, the priority assets are chosen, the top three or five depending on resources. Then its threats are defined and the consequences are identified. Then it is estimated how frequent and how likely each threat is. And the high priority ones are attended to first; When they run out, we move on to the downgrades. It focuses one by one.

### Types of threats
**Natural**
- **Terremotos**
- **Huracanes**
- **Tormentas**
**human**
- **Unauthorized access**
- **Errors** and data injection
- **Strikes**, labor disputes, thefts
- **Malicious code**
> Narration: Natural hazards are earthquakes, hurricanes and storms. Humans affect systems technology: unauthorized access, errors, data injection, strikes, labor disputes, theft and malicious code.

### Severity, frequency and probability
- How **severe** will the impact be on the asset?
- How **frequent** is the threat?
- How **likely** is it to happen or not?
- First **high priority**, from **medium up**
- Unlikely and very expensive: it is **decided** whether to attend
> Narration: The question is how severe the impact on the asset will be, how frequent the threat is and how likely it is to happen. Priority is given from medium to high. If a threat is unlikely but very costly, a decision must be made whether to address it or not.

### Quiz: What is the most common asset valuation?
- a) Public external
- b) Organizational
- c) Initial: purchase, licenses, development and support
- d) None
**Correct: c** — The initial assessment includes purchase, licenses, development, maintenance and support.

### Quiz: The value of patents, proprietary code and reputation corresponds to the valuation:
- a) Initial
- b) Organizational
- c) Quantitative
- d) Public external
**Correct: d** — It is the external or public assessment, very difficult to measure.

### Quiz: A very frequent, very probable and high impact threat must:
- a) Take care first
- b) ignore each other
- c) Come to the end
- d) Always transfer
**Correct: a** — It is a high priority and is attended to first.

### Case study
**Prompt:** A company has three threats: A) server failure, frequent, probable and high impact; B) earthquake, rare, unlikely, very high impact; C) capture error, frequent, probable, low impact. There is only budget to attend to one now. Which one do you prioritize and why?
**Solution:**
- **A) Server failure**: high frequency, probability and impact
- B) Earthquake: very high impact but **unlikely**; It is decided with cost-benefit
- C) Capture error: frequent but **low impact**
- A is served first; then B or C depending on the analysis
- Focuses **one by one**

### Exam summary
- Identification → analysis → protection
- Value **initial**, **organizational**, **external public**
- **quantitative** vs **qualitative** analysis
- Prioritize: top 3-5 assets, severity, frequency, probability
- **natural** and **human** threats
> Narration: Takeaway to the exam: risk management goes from identification to analysis to protection. The value of an asset can be initial, organizational or external. The analysis can be quantitative or qualitative. The main assets are prioritized according to severity, frequency and probability. And the threats are natural or human.

## 09 - Qualitative vs quantitative analysis and risk treatment
*Spec:* `specs/Risk Analysis and Management - 09 - Qualitative vs quantitative analysis and risk treatment.json` · Source: class slides

### Qualitative vs quantitative analysis and risk treatment
*SLE, ARO, ALE and the four responses to risk*
<sub>Risk Analysis and Management · Topic 9</sub>
> Narration: In this video we compare qualitative analysis with quantitative analysis, we calculate the expected annual loss, and we see the four ways to treat a risk.

### Qualitative vs quantitative
**Qualitative**
- Use **abstraction** and estimates
- Scales: **high, medium, low**
- Fast and cheap
- Subjective
**Quantitative**
- Use **numbers and probabilities**
- Result in **money**
- Requires more data and software
- Allows **cost-benefit**
> Narration: Qualitative analysis uses abstraction and estimates, with scales of high, medium, and low. It's fast and cheap, but subjective. Quantitative uses numbers and probabilities, expresses the result in money, requires more data and software, and allows a cost-benefit analysis.

### Quantitative analysis
- Incident Loss (SLE): `SLE = Asset value × Exposure factor` — Exposure factor: % of the asset that is lost
- Expected Annual Loss (ALE): `ALE = SLE × ARO` — ARO = annual rate of occurrence
- Value of protection: `ALE before − ALE after − annual cost` — If it's positive, it's worth it
> Narration: The incident loss, S L E, is the value of the asset times the exposure factor, the percentage that is lost. The expected annual loss, A L E, is the S L E times the annual rate of occurrence, A R O. And the value of a protection is the A L E before, minus the A L E after, minus the annual cost of the protection. If it's positive, it's worth it.

### Risk treatment
| Answer | Idea | Example |
|---|---|---|
| Reduction | Apply controls to reduce risk | Encryption, antivirus |
| Assignment | Transfer the loss to a third party | Sure |
| Avoidance | Change the paradigm and don't expose yourself | Stop risky activity |
| Acceptance | Take the risk if it is unlikely | Low risk |

*Note:* Residual risk never reaches zero
> Narration: Reduction applies controls to lower risk, such as encryption or antivirus. Assignment transfers the loss to a third party, such as an insurer, and allows us to focus on the risks we can defend. Avoidance changes the paradigm to avoid exposing yourself. And acceptance assumes the risk when the probability is low. Residual risk never reaches zero.

### Costs and audits
- The cost is measured in **money**, linked to **KPIs**
- **Internal audits** help discover ALE sooner
- Other costs: **normal operations**, resource allocation
- Resources wasted due to **changes**
- Cost of **protection**, such as encryption
> Narration: The cost is measured in money and is linked to key indicators, the K P I. Internal audits help to discover the A L E before applying protection. They also count the costs of normal operations, resource allocation, resources wasted by changes, and the cost of protection, such as encryption.

### Quiz: The formula ALE = SLE × ARO calculates:
- a) The probability
- b) The expected annual loss
- c) The cost of insurance
- d) The exposure factor
**Correct: b** — The A L E is the expected annual loss.

### Quiz: Taking out insurance to transfer the potential loss is:
- a) Reduction
- b) Acceptance
- c) Assignment
- d) Avoidance
**Correct: c** — Transferring to a third party is assignment.

### Quiz: The analysis using estimates with high, medium and low scales is:
- a) Quantitative
- b) Probabilistic
- c) Finance
- d) Qualitative
**Correct: d** — It is qualitative analysis.

### Case study
**Prompt:** A server costs Q100,000. If it fails, 40% of its value is lost, and it fails on average once every two years. Protection costs Q8,000 a year and reduces the occurrence to eleven every ten years. Is protection appropriate?
**Solution:**
- **SLE** = 100,000 × 0.40 = **Q40,000**
- **ALE before** = 40,000 × 0.5 = **Q20,000**
- **ALE after** = 40,000 × 0.1 = **Q4,000**
- Value = 20,000 − 4,000 − 8,000 = **Q8,000**
- Positive: **protection is appropriate**

### Exam summary
- **Qualitative**: estimate; **quantitative**: money
- **SLE** = value × exposure factor
- **ALE** = SLE × ARO
- Reduction, allocation, avoidance, acceptance
- Protection is valid if **ALE before − after − cost > 0**
> Narration: To take to the exam: qualitative analysis estimates and quantitative analysis uses money. The S L E is the value times the exposure factor, and the A L E is the S L E times the A R O. The responses to risk are reduction, allocation, avoidance, and acceptance. And a protection is worth it if the A L E before minus the A L E after minus its cost is positive.

