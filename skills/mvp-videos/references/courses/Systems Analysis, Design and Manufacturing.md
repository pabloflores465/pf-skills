# Systems Analysis, Design and Manufacturing

Videos: 12. Name in the specs: Systems Analysis, Design and Manufacturing.

## 01 - Systems, software life cycle and project concepts
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 01 - Systems, software life cycle and project concepts.json` · Source: class slides

### Systems, the software ==life cycle== and projects
*Phases, traditional vs. agile, stakeholders and retrospective · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 1</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: what a system is, the software life cycle, the difference between the traditional and agile approaches, what a project is, stakeholders and the retrospective. Then, three exam-style questions and an applied case.

### What is a system?
- RAE: a set of things related to one another **in an orderly way** that contribute to a given object
- **Computer system** = hardware + software + people
- **Hardware:** electronic components · **Software:** programs and procedures · **People:** end users
*The class cartoon: what the client explained is almost never what they really needed.*
> Narration: According to the Royal Academy, a system is a set of things that, related to one another in an orderly way, contribute to a given object. A computer system is a set of hardware, software and people. Hardware is the electronic components, software is the programs and the procedures to use them, and people are the end users. Remember the class cartoon: what the client explained is almost never what they really needed. That is why you analyze before building.

### Software development life cycle (ISO/IEC 12207): 6 processes
| process | What is done | Output |
|---|---|---|
| 1 · Analysis | Requirements, feasibility, risks and quality | Requirements documentation |
| 2 · Design | Internal structure and architecture | Diagrams and technical documentation |
| 3 · Implementation | The code is developed and integrated | Code and technical documentation |
| 4 · Integration | Components are combined into the final product | Integrated product parts |
| 5 · Testing | Validate that it does not fail and meets quality | Tested product and reports |
| 6 · Delivery | Final delivery, with customer acceptance | Product in production |
> Narration: The software development life cycle has six well-defined processes, and the I S O I E C twelve thousand two hundred seven standards seeks to standardize their quality. Analysis is the initial step: requirements are met, and feasibility, risk and quality analysis is done. Its result is the documentation. In design, architects define the internal structure and the architecture, and produce diagrams. In implementation the code is developed. In integration the components are combined into the final product. In testing, the team validates that it does not fail and meets the quality defined in analysis. And in delivery, the product goes to production, with customer acceptance.

### Traditional vs. agile approach
**Traditional · Waterfall**
- One phase ends before the next begins
- Everything is planned at the start
- The client sees the product at the end
- Changing a requirement is expensive
**Agile**
- Short, frequent deliveries
- The client participates throughout the project
- It adapts to changes
*Both go through the same activities; what changes is how and when they repeat.*
> Narration: In the traditional approach, or waterfall, phases are sequential: one ends before the next begins. Everything is planned at the start, the client sees the product at the end, and changing a requirement is expensive. In the agile approach, development is iterative and incremental: there are short, frequent deliveries, the client participates throughout the project, and the team adapts to changes. Both go through the same activities; what changes is how and when they repeat.

### What is a project?
| Source | A project is… |
|---|---|
| PMBOK | A temporary effort to create a unique product, service or result |
| ICB (IPMA) | An operation limited in time and cost to produce defined deliverables |
| PRINCE2 | A temporary organization created to deliver products based on a business case |

*Note:* What they have in common: it is **temporary** and delivers a **unique** result.
> Narration: A project, according to the P M B O K, is a temporary effort carried out to create a unique product, service or result. According to the I C B, from I P M A, it is an operation limited in time and cost to produce defined deliverables. And according to PRINCE two, it is a temporary organization created to deliver products based on a business case. What they have in common is that it is temporary and delivers a unique result.

### Stakeholders: power/interest matrix
| Power / Interest | Low interest | High interest |
|---|---|---|
| High power | Keep satisfied | Manage closely |
| Low power | Monitor | Keep informed |

*Note:* **Stakeholder:** anyone who can affect, be affected by, or perceive themselves to be affected by a project decision, activity or result.
> Narration: A stakeholder is an individual, group or organization that can affect, be affected by, or perceive itself to be affected by a project decision, activity or result. All of them are recorded and prioritized with the power–interest matrix. High power and high interest: manage closely. High power and low interest: keep satisfied. Low power and high interest: stay informed. And low power and low interest: just monitor.

### Retrospective: learning as a team
- **What went well**
- **What needs improvement**
- **What was learned**
- **Problems** that arose or may block progress
*Result: improvement actions, best practices, team agreements and impediments to escalation.*
> Narration: The retrospective is a meeting to improve productivity and product quality, team motivation and interaction among members. The team analyzes what went well, what needs improvement, what was learned, and what problems arose or may block progress. The result is improvement actions, best practices, team agreements, and impediments that must be escalated.

### Quiz: A team delivers everything once at the end, and if the client changes a requirement, doing it is very expensive. Which approach does this describe?
- a) Agile and incremental
- b) Evolutionary prototyping
- c) Retrospective
- d) Traditional (waterfall)
**Correct: d** — Sequential phases and delivery at the end: traditional (waterfall) approach.

### Quiz: The general manager decides the budget but is barely involved; the warehouse manager is very involved but does not decide. How does the matrix classify them?
- a) Manager: keep satisfied · Warehouse: keep informed
- b) Manager: manage closely · Warehouse: monitor
- c) Both: manage closely
- d) Both: monitor
**Correct: a** — High power and low interest = stay satisfied. Low power and high interest = keep informed.

### Quiz: The modules have already been combined into the final product and cases are now run to validate that it does not fail and meets the defined quality. Which process is this?
- a) Design
- b) Integration
- c) Testing
- d) Delivery
**Correct: c** — Validating that it does not fail and meets the quality defined in analysis is the testing process.

### Case study
**Prompt:** A university requests an enrollment system. The director only said “I want it fast”; the team programmed without meeting anyone else, and on delivery, coordination rejected the system: it does not cover summer courses or online payment. ==Diagnose what failed and how to avoid it.==
**Solution:**
- The **analysis** failed: requirements were not met with the stakeholders
- Identify the stakeholders and prioritize them with the **power/interest matrix**
- Document each requirement: stakeholder, description, category, priority and **acceptance criterion**
- Short **agile** deliveries, so the client validates before the end
- Close each iteration with a **retrospective** and improvement actions

### Exam summary
- **Computer system** = hardware + software + people
- **Life cycle (ISO/IEC 12207):** analysis → design → implementation → integration → testing → delivery
- **Traditional** = sequential · **agile** = iterative and incremental
- **Project:** a **temporary** effort with a **unique** result · stakeholders: power/interest matrix
- **Retrospective:** what worked, what to improve, what was learned, impediments
> Narration: For the exam: a computer system is hardware, software and people. The development life cycle has six processes: analysis, design, implementation, integration, testing and delivery. The traditional approach is sequential, and agile is iterative and incremental. A project is a temporary effort with a unique result, and stakeholders are prioritized with the power–interest matrix. And the retrospective reviews what worked, what to improve, what was learned and what impediments there are.

## 02 - Requirements elicitation and prioritization (techniques, MoSCoW, QFT)
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 02 - Requirements elicitation and prioritization (techniques, MoSCoW, QFT).json` · Source: class slides

### ==Requirements==: gather and prioritize
*Elicitation techniques · MoSCoW · QFT · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 2</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: requirements. We will look at what a good requirement is, the techniques to elicit them, how to prioritize them with the MoSCoW method, and the question formulation technique. Then, three exam-style questions and an applied case.

### What is a requirement?
- SWEBOK: **a property the software must exhibit** to solve a real-world problem
- **Functional:** what the system must do · **Non-functional:** quality, organizational or legal constraints
- A good requirement: clear, necessary, complete, verifiable, consistent, prioritized, modifiable, feasible and correct
*Class phrase: project success depends on the care taken to capture and manage requirements.*
> Narration: According to the S W E B O K, a requirement is a property the software must exhibit to solve a real-world problem. They are classified as functional, which state what the system must do, and non-functional, which are constraints. A good requirement is clear, necessary, complete, verifiable, consistent, prioritized, modifiable, feasible and correct. And the class phrase sums it up: project success depends on the care taken to capture and manage requirements.

### Techniques for eliciting requirements
| Technique | How it is used | Keep in mind |
|---|---|---|
| Interviews | Individual or group, planned | The first ones give an overview; the next ones, detail |
| Surveys and questionnaires | Remote users or users with little participation | They give quick statistics and relative priorities |
| Facilitated sessions and JAD | A large group with a common purpose | In JAD, no one leaves until everything is agreed and documented |
| Prototypes | A partial implementation iterated with the client | Useful when requirements are unclear |
| Observation | Watch how real processes work | First-hand information, but slower |
> Narration: The main elicitation techniques are five. Interviews, individual or group, which must be planned: the first ones give an overview and the next ones seek detail. Surveys and questionnaires serve remote users or users with little participation, and give quick statistics. Facilitated sessions bring together a large group; In a J A D session, the group does not leave until everything is agreed and documented. Prototypes are a partial implementation iterated with the client, and they help when requirements are unclear. And observation gives first-hand information, although it is slower.

### The minimum collected per requirement
| field | Example: REST authentication |
|---|---|
| Stakeholder | Product Owner |
| Description | The system must authenticate and manage users through REST services |
| Category | Functional |
| Priority | Must have |
| Acceptance criteria | Each user has a password · unauthenticated users cannot access anything · authenticated users can only place orders and view the catalog |
> Narration: For each requirement, at least five pieces of data must be collected: the stakeholder, the description, the category, the priority and the acceptance criteria. The class example is an authentication module through REST services. Each user has a password, unauthenticated users cannot access anything, and authenticated users can only place orders and view the catalog. Those are the acceptance criteria.

### Requirements prioritization
**What for?**
**Factors**
- **Value** to the user
- **Cost** of implementing it
- **Risk** of developing it
- **Learning** the team gains
- **Dependencies** on other requirements
> Narration: Requirements are prioritized so that the most important features reach the client first, and the client starts receiving value from the beginning. The factors are the value to the user, the cost of implementing it, the risk of developing it, the learning the team gains, and the dependencies on other requirements.

### MoSCoW method
| Category | Meaning | Example: sales system |
|---|---|---|
| Must have | Essential: without this the product is useless | Register the sale |
| Should have | Important, but there is a temporary alternative | Email the invoice |
| Could have | Desirable if there is time and budget left | Dark mode for the interface |
| Would / Won't have | Out of this delivery; perhaps in another | Fingerprint login |
> Narration: The MoSCoW method is a prioritization technique based on value. Although all requirements may seem important, the ones that add the most value must be highlighted. Must have is essential, without which the product is useless. Should have is important, but there is a temporary alternative. Could have is desirable, if there is time and budget left. And would have is out of this delivery, and may be done in another.

### QFT: Question Formulation Technique (6 steps)
| step | What is done |
|---|---|
| 1 · Question focus | A stimulus: a topic, image, phrase or situation that triggers questions |
| 2 · Produce questions | Write them all down, without discussing, judging or answering |
| 3 · Improve the questions | Classify them as open or closed and practice switching between the two |
| 4 · Prioritize | Choose the highest-priority ones and justify why |
| 5 · Next steps | Turn them into actions (action items) |
| 6 · Reflection | What was learned and how to use it: a kind of retrospective |
> Narration: The question formulation technique, or Q F T, is a six-step process that makes it easier to ask many questions during requirements discovery. First, the question focus: a stimulus such as a topic or a situation. Second, produce questions: they are all written down, without discussing, judging or answering. Third, improve: they are classified as open or closed and the team practices switching types. Fourth, prioritize the most important ones and justify why. Fifth, next steps: turn them into actions. And sixth, reflection on what was learned, a kind of retrospective.

### QFT, class example: app to manage a condominium
**Closed question**
**Open question**
*Switching types: “How do you divide the condominium into sectors?” ⇄ “Do you have the condominium divided into sectors?” Priority goes to what changes the design or greatly expands the scope.*
> Narration: The class example is an application to manage a condominium, with fees, amenities, purposes and notifications by sector. A closed question is answered with yes or no, for example, whether residents will have access to the application. An open one asks for clarification, for example, what kind of reports they expect to generate. A question can be changed from one type to the other, and priority goes to the ones that change the design structure or greatly expand the scope.

### Quiz: Requirements must be collected from 200 remote branches, with users who will provide minor input, and quick statistics are wanted. Which technique is appropriate?
- a) direct observation
- b) A JAD session
- c) Surveys or questionnaires
- d) Prototypes
**Correct: c** — Questionnaires serve remote users and give quick statistics.

### Quiz: In a sales system, “register the sale” is essential, “email the invoice” is important but can be manual at first, and “dark mode” is desirable. How are they classified in MoSCoW, in that order?
- a) Must · Should · Could
- b) Should · Must · Won't
- c) Must Could Should
- d) Could · Should · Must
**Correct: a** — Essential = Must · important with an alternative = Should · desirable = Could.

### Quiz: In the QFT technique, the team writes down all the questions that come to mind without discussing, judging or answering them. Which step is this?
- a) The question focus
- b) Produce questions
- c) Improve the questions
- d) Prioritize the questions
**Correct: b** — Step 2: produce questions, without discussing, judging or answering.

### Case study
**Prompt:** A condominium wants an app for fees, amenity rentals and purposes, with notifications by sector. The administrator only said “I want something that saves me time.” ==Define how you would elicit and prioritize the requirements.==
**Solution:**
- **QFT:** focus = “the administrator wastes a lot of time on fees, amenities and purposes”; produces 10 or more questions
- Elicit: **interview** the administrator, **survey** the residents, **observation** of a payment and a **prototype** of screens
- Prioritize questions: first those that change the design (web or mobile?, banking connection?, resident access?)
- Document: stakeholder, description, category, priority and **acceptance criteria**
- **MoSCoW:** Must register payments · Should notifications by sector · Could reports · Won't (for now) automatic purposes

### Exam summary
- **Requirement** (SWEBOK): a property the software must exhibit; functional and non-functional
- **Techniques:** interviews, surveys, facilitated sessions/JAD, prototypes, observation
- Minimum per requirement: **stakeholder, description, category, priority, acceptance criteria**
- Prioritize by **value, cost, risk, learning and dependencies** · **MoSCoW**: Must, Should, Could, Would
- **QFT:** focus → produce → improve → prioritize → next steps → reflection
> Narration: For the exam: a requirement is a property the software must exhibit, functional or non-functional. The elicitation techniques are interviews, surveys, facilitated sessions, prototypes and observation. Each requirement carries stakeholder, description, category, priority and acceptance criteria. Prioritization is by value, cost, risk, learning and dependencies, and with MoSCoW: must, should, could and would. And the Q F T technique has six steps: focus, produce, improve, prioritize, next steps and reflection.

## 03 - Requirements classification and documentation + mind maps
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 03 - Requirements classification and documentation + mind maps.json` · Source: class slides

### Classify and ==document== requirements
*User and system · functional and non-functional · requirements document · mind maps*
<sub>Systems Analysis, Design and Manufacturing · Topic 3</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: requirements classification and documentation, and mind maps. We will look at user and system requirements, functional and non-functional, the requirements document and how to rely on a mind map. Then, three exam-style questions and an applied case.

### User requirements vs. system requirements
**User**
- Statements in natural language, tables and diagrams
- Any user understands them
- They include operational constraints
**System**
- More detail: functions, services and constraints
- They are the basis for designing the system
- They can be incorporated into the contract
- They are divided into functional and non-functional
> Narration: Requirements are classified, first, into user and system requirements. User requirements are statements, in natural language, tables and diagrams, of the services expected from the system and the constraints under which it must operate. Any user understands them. System requirements are more detailed specifications, and they are the basis for designing the system. They can be incorporated into the contract, and they are divided into functional and non-functional.

### Functional vs. non-functional
**Functional**
- An interaction of the system with its environment in response to a stimulus
- Also what it must NOT do
- Independent of the implementation
**Non-functional**
- Reliability, response time, storage
- They can be **more critical** than functional ones
- Conflicts between them are frequent
*If non-functional requirements are not met, the system may be useless. Example of a conflict: a space robot needs few chips because of weight, but low-power chips, which may be more numerous.*
> Narration: Functional requirements describe what the system must do in response to a given stimulus, and even what it must not do. Non-functional requirements define properties and constraints, such as reliability, response time and storage. Note: they can be more critical than functional ones, because if they are not met, the system may be useless. Conflicts between them are common. In the class example, a space robot needs a few chips to reduce weight, but low-power chips, which may be more numerous.

### Classification of non-functional requirements
| Type | They originate in | Examples |
|---|---|---|
| Product | How the final product must behave | Usability, efficiency, performance, space, reliability, portability |
| Organizational | Organizational policies and procedures | Standards, methodology, delivery, implementation |
| external | Factors outside the system and its development | Interoperability, legal, privacy, security, ethical |
> Narration: Non-functional requirements are classified into three types. Product requirements specify how the final product must behave: usability, efficiency, performance, space, reliability and portability. Organizational requirements are a consequence of the organization's policies and procedures, such as standards, methodology and delivery. And external requirements arise from factors outside the system and its development: interoperability, legal requirements, privacy and ethical requirements.

### Verifiable and domain requirements
**Verifiable non-functional**
**Domain**
> Narration: One problem with non-functional requirements is that they are sometimes hard to verify. A goal such as making the system easy to use becomes verifiable with a measure: after two hours of training, operators use all the functions, and errors are reduced by half. Domain requirements are derived from the application domain. For example, for privacy, credit card numbers must not be stored. If they are not satisfied, the system may not work.

### The requirements document
- It is the **official** statement of what is required from the developers
- It includes the **user** requirements and the specification of the **system** ones
- It states **WHAT** the system must do, not **HOW**: it is not a design document
*IEEE standard: introduction · table of contents · general description · specific requirements · appendices.*
> Narration: The requirements document is the official statement of what is required from the developers. It includes both the user requirements and the specification of the system ones. It is not a design document: it must state what the system must do, not how to do it. The I E E E standard defines a generic structure: introduction, table of contents, general description, specific requirements and appendices.

### Mind map: organizing the project's ideas
**Central idea → Secondary ideas → Subtopics**
- **Central idea**: the main concept in the center
- **Secondary ideas**: the topics, joined by branches with a keyword
- **Subtopics**: as many layers as needed
*It is used for brainstorming and to map a project in its early phases. Tools: XMind, MindMeister, Lucidchart and OmniGraffle.*
> Narration: A mind map is a way of taking notes that captures ideas in a non-linear diagram. It has a central main idea, supported by secondary ideas, and as many layers of subtopics as needed. Branches connect the ideas, and they usually carry a keyword that explains the connection. It is used for brainstorming and to start mapping a project in its early phases. It can be done with X Mind, Mind Meister, Lucidchart or Omni Graffle.

### Quiz: “The system must respond to any query in less than 2 seconds with 500 concurrent users.” What type of requirement is this?
- a) Non-functional product requirement (performance)
- b) Functional
- c) Non-functional organizational
- d) User requirement, without constraints
**Correct: a** — Response time under load is a product property: non-functional performance.

### Quiz: A requirement says “the system must be easy to use”. How does it become verifiable?
- a) By adding the word “very”
- b) By drawing it in a diagram
- c) By turning it into a functional requirement
- d) With a measure: 2 hours of training and half the errors
**Correct: d** — A verifiable non-functional requirement is expressed with a measurable value.

### Quiz: A developer proposes including the class diagram and the database engine in the requirements document. Is that correct?
- a) Yes: the requirements document is the design one
- b) No: it states WHAT the system must do, not HOW
- c) Yes, as long as it follows the IEEE standard
- d) No: it must only include non-functional requirements
**Correct: b** — The requirements document is not a design document: it states WHAT, not HOW.

### Case study
**Prompt:** A clinic requests an appointments system and receives: (1) “patients schedule appointments online”, (2) “the system must be fast”, (3) “card numbers are not stored”, (4) “it must follow the clinic's security policy”. ==Classify them and make (2) verifiable.==
**Solution:**
- (1) **Functional**: what the system must do
- (2) **Non-functional product** (performance): as stated, it is not verifiable
- (3) **Domain / external** requirement (privacy): it restricts what is stored
- (4) **Non-functional organizational**: it comes from the clinic's policies
- Fix (2): “with 50 simultaneous users, each appointment search responds in less than 2 seconds”

### Exam summary
- **User:** natural language, any user understands it · **System:** detailed, basis of the design
- **Functional:** what it does · **Non-functional:** properties and constraints, they can be more critical
- Non-functional: **product**, **organizational** and **external** · they must be **verifiable**
- **Requirements document:** WHAT, not HOW · IEEE structure
- **Mind map:** central idea → topics → subtopics, with branches and keywords
> Narration: For the exam: user requirements are written in natural language, and system requirements are detailed and are the basis of the design. Functional ones state what the system does, and non-functional ones are properties and constraints, which can be more critical. They are classified as product, organizational and external, and they must be verifiable. The requirements document states what, not how, and follows the I E E E structure. And the mind map organizes ideas from a central idea.

## 04 - Methodologies- Waterfall, Scrum, XP and others (APF, PRINCE2, PRISM)
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 04 - Methodologies- Waterfall, Scrum, XP and others (APF, PRINCE2, PRISM).json` · Source: class slides

### Project ==methodologies==: Scrum, XP and more
*Traditional and agile · Agile Manifesto · roles and events · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 4</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: project methodologies. We will look at the traditional approach, the Agile Manifesto, Scrum, Extreme Programming and others such as APF, PRINCE2 and PRISM. Then, three exam-style questions and an applied case.

### What is a project methodology?
- Models to **initiate, plan, execute, control and close** a team's work
- They provide **structure**, tools, techniques and standards, and improve collaboration
- **Traditional (waterfall):** sequential; it is governed by the **PMI** with its **PMBOK** book
*Opposite the traditional one are the agile methodologies, which are based on the Agile Manifesto.*
> Narration: Project methodologies are models to initiate, plan, execute, control and close a team's work. They organize the project into a structure, provide tools, techniques and standards, and improve collaboration. The traditional methodology, or waterfall, is sequential, and it is governed by the P M I through the P M B O K book. Opposite it are the agile methodologies, which are based on the Agile Manifesto.

### Agile Manifesto: more value is placed on…
| More value is placed on | Than |
|---|---|
| Individuals and interactions | Processes and tools |
| Working software | Extensive documentation |
| Customer collaboration | Contract negotiation |
| Responding to change | Following a plan |

*Note:* The elements on the right are also valued, but **the ones on the left more**.
> Narration: The Agile Manifesto values individuals and their interactions more than processes and tools. It values working software more than extensive documentation. It values customer collaboration more than contract negotiation, and responding to change more than following a plan. Although the elements on the right are valued, the ones on the left are valued more.

### Scrum: roles, artifacts and events
| elements | Content |
|---|---|
| Roles | Product Owner · Scrum Master · Developers (self-organizing and cross-functional) |
| Artifacts | Product Backlog · Sprint Backlog · Increment · Definition of Done · user stories |
| Events | Sprint (1 to 4 weeks) · Planning · Daily · Refinement · Review · Retrospective |
| Pros and cons | New work is tested and fixed easily · the departure of a member can be fatal and the scope grows easily |
> Narration: Scrum is an agile methodology whose premise is productivity. It has three roles: the Product Owner, the Scrum Master, and the Developers, who are self-organizing and cross-functional. Scrum does not recognize titles: everyone is a developer. Its artifacts are the Product Backlog, the Sprint Backlog, the increment, the definition of done, and user stories. The events are the sprint, from one to four weeks, and the planning, daily, refinement, review and retrospective meetings. As an advantage, new work is tested and fixed easily. As a disadvantage, the departure of a member can be fatal, and it is easy to expand the scope.

### Scrum events within each Sprint
1. **Sprint Planning** — the team chooses the stories it commits to complete and generates the Sprint Backlog
2. **Daily** — 15 minutes at most, same place and time: inspect the Sprint Backlog and remove impediments
3. **Refinement** — the Product Owner clarifies doubts and the team estimates the stories
4. **Sprint Review** — the completed stories are presented and the Product Owner approves them
5. **Retrospective** — what worked, what to improve, what was learned: improving actions
> Narration: In sprint planning, the team takes the prioritized list, chooses the user stories it commits to complete, and generates the sprint backlog and the sprint goal. The daily last fifteen minutes at most, at the same time and in the same place: the sprint backlog is inspected, the plan is adapted and impediments are removed. In refinement, the product owner clarifies doubts and the team estimates the stories. In the sprint review, the team presents what was completed and the product owner approves it. And in the retrospective, the team analyzed what worked, what to improve and what was learned, to derive improvement actions.

### Extreme Programming (XP): Kent Beck, 1- to 3-week iterations
| XP process | Practices |
|---|---|
| Planning | User stories with story points; if they exceed 3 weeks they are split; project velocity |
| Design | Simple (KIS), CRC cards, spikes (prototypes to reduce risk) and refactoring |
| Coding | Unit tests before the code, pair programming and continuous integration |
| Testing | Daily, automated regression; acceptance tests derived from the stories |
> Narration: Extreme Programming, or X P, was proposed by Kent Beck, with iterations of one to three weeks. It has four processes. In planning, user stories are created with story points; if one exceeds three weeks, it is split. After the first delivery, the project velocity is calculated. In design, the principle of keeping it simple, K I S, is followed, with C R C cards, spikes, which are prototypes to reduce risks, and refactoring. In coding, unit tests are written before the code, pairs program together and integration is continuous. And in testing, regression tests are run daily and automatically, and acceptance tests derived from the stories are performed.

### Other methodologies
| Methodology | Premise | Drawback |
|---|---|---|
| APF Adaptive Project Framework | Learn from experience: the goal is known but not the path; the scope changes at each stage | Delays and budget increases |
| PRINCE2 | Projects in controlled environments, with business justification; the board owns the project | Lots of documentation; it is hard to adapt to changes |
| PRISM | Learn to be green: planning with sustainable environmental measures | It fails if sustainability is not a priority at all levels |
> Narration: The A P F, Adaptive Project Framework, seeks to learn from experience. It is good when the goal is known but not how to get there, and stakeholders can change the scope at the start of each stage. Its drawback is delays and budget increases. PRINCE2 is for projects in controlled environments: it requires business justification, and the project belongs to a board responsible for success. It generates a lot of documentation, but it is hard to adapt to changes. PRISM seeks to learn to be green: it incorporates sustainable environmental measures into planning. It reduces costs and improves reputation, but it does not work if sustainability is not a priority at all levels.

### Quiz: A team meets every day for 15 minutes, at the same time and place, to inspect the Sprint Backlog and remove impediments. Which Scrum event is this?
- a) Sprint Review
- b) Daily Scrum
- c) Refinement
- d) Sprint Planning
**Correct: b** — The Daily lasts at most 15 minutes and reviews the Sprint Backlog and impediments.

### Quiz: A team wants to write unit tests first, program in pairs and integrate the code continuously. Which methodology does this describe?
- a) Scrum
- b) PRINCE2
- c) APF
- d) Extreme Programming (XP)
**Correct: d** — Tests before the code, pair programming and continuous integration are XP practices.

### Quiz: A public entity needs a project in a controlled environment, with business justification and a board responsible for success. Which methodology fits?
- a) Scrum
- b) XP
- c) PRINCE2
- d) PRISM
**Correct: c** — PRINCE2: controlled environments, business case and a board that owns the project.

### Case study
**Prompt:** A delivery startup develops an app: requirements change every week, the product owner is available daily and they want to deliver value every 2 weeks. A corporate client, by contrast, demands a fixed scope, deadline and budget. ==Recommend a methodology for each case and define roles and events for the startup.==
**Solution:**
- Startup: **Scrum** (changing requirements and short deliveries) · corporate client with a fixed scope: **traditional / PMBOK**
- Roles: **Product Owner**, **Scrum Master** and self-organizing **Developers**
- **2-week** sprints: Planning → 15-min Daily → Review → Retrospective
- **Refinement** of the Product Backlog: prioritized and estimated user stories
- **Definition of Done:** a story is finished only if it is tested and approved by the Product Owner

### Exam summary
- **Traditional (waterfall):** sequential, PMI and PMBOK · **agile:** Agile Manifesto, responds to change
- **Scrum:** Product Owner, Scrum Master, Developers · 1- to 4-week sprints · 15-min Daily
- **XP:** stories and story points, KIS, CRC, spikes, tests before the code, pair programming
- **APF:** changing scope · **PRINCE2:** controlled, documented environment · **PRISM:** sustainable
- Choose according to how **stable** the requirements, the client and the contract are
> Narration: For the exam: the traditional methodology is sequential, and it is governed by the P M I with the P M B O K, while agile ones respond to change, according to the Agile Manifesto. Scrum has three roles, sprints of one to four weeks and a fifteen-minute daily. X P uses stories, story points, simple design, tests before the code and pair programming. A P F allows a changing scope, PRINCE two is for controlled and documented environments, and PRISM is sustainable. And it is chosen according to how stable the requirements, the client and the contract are.

## 05 - UML diagrams
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 05 - UML diagrams.json` · Source: class slides

### ==UML== diagrams: modeling the system
*Use cases · classes · objects · states · components · deployment · sequence · collaboration*
<sub>Systems Analysis, Design and Manufacturing · Topic 5</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: U M L diagrams, the unified modeling language. It is a graphical language to visualize, construct and document a system. We will look at use case, class, object, state, component, deployment, sequence and collaboration diagrams. Then, three exam-style questions and an applied case.

### Use case diagram: requirements from the user's perspective
**elements**
- **Actors:** users or other systems
- **Use cases:** the behavior in response to an actor's stimulus; they are named with a verb phrase
- System boundaries and associations
**Each case is documented with**
- Name and description
- **Requirements:** what it must provide
- **Constraints:** how it must NOT behave
- **Pre- and post-**conditions
*It is the simplest and most effective model for modeling requirements from the user's perspective.*
> Narration: The use case diagram is the simplest and most effective model for modeling requirements from the user's perspective. It is made up of actors, which represent users or other systems, and use cases, which represent the system's behavior in response to an actor's stimulus. Each case is named with a verb phrase. Each use case is documented with name and description, requirements, which are what it must provide, constraints, which are how it must not behave, and pre- and post-conditions.

### Class diagram: multiplicity
| symbol | Meaning |
|---|---|
| 1 | Exactly one instance |
| 0..1 | Zero or one |
| * | Many |
| 0..* | Zero to many |
| 1..* | One to many |

*Note:* A class has a **name, attributes and methods**; an **interface** needs at least one class that implements it. The **object** diagram shows instances of those classes at a given moment.
> Narration: The class diagram visualizes the relationships between the system's classes. Each class has a name, attributes and methods. An interface defines general methods and must have at least one class that implements it. And packages organize classes into namespaces. Multiplicity indicates how many instances are linked: one, zero or one, many, zero to many, and one to many. For example, a person can have several cars, but a car cannot have several owners. The object diagram, in turn, shows instances of the classes at a given moment.

### Types of relationships in the class diagram
| Relationship | How it is drawn | Meaning |
|---|---|---|
| Bidirectional association | Continuous line | Both classes know the relationship exists |
| Unidirectional association | Line with an arrow | Only one class knows the relationship |
| Aggregation | empty diamond | The part can survive without the whole |
| Composition | Filled diamond | The part's life cycle depends on the whole |
| Inheritance | Arrow with an empty triangle | The subclass inherits from the superclass |
| Tripartite | Dashed line to an association class | An association between two classes creates an instance of a third |
> Narration: Associations can be bidirectional, when both classes know the relationship exists, or unidirectional, when only one knows it and it is drawn with an arrow. Aggregation is drawn with an empty diamond: the part can survive without the whole. Composition, with a filled diamond, is stronger: the part's life cycle depends on the whole. Inheritance relates a subclass to its superclass. And the tripartite association creates an instance of a third class from an association between two.

### State diagram: the life cycle of an object (example: order)
**Created → Shipping → Delivered → Closed**
- **Created**: state after creating the order
- **Shipping**: after the request shipment transition
- **Delivered**: after confirm arrival
- **Closed**: final state
*From Created you can also go to **Cancelled** with canceled order. Each transition has a **trigger [guard] / effect**; it can return to the same state (recursive) and states can be composite.*
> Narration: The state diagram shows the behavior of a single object: the sequence of events it goes through during its life. It has an initial state, intermediate states and a final state. In the order example, it goes from created to shipping with request shipment, then to delivered with confirmed arrival, and ends in closed. From created it can also go to canceled with canceled order. Transitions are drawn with arrows and can have a trigger, a guard and an effect. A transition can return to the same state, and composite states include diagrams inside a state.

### Components and deployment
**component diagram**
- A higher abstraction than a class: a component is implemented with one or more classes
- **Required interfaces** (assembly connector)
- Components with **ports**
**Deployment diagram**
- The runtime configuration
- **Physical nodes** and communication associations
- Which component instances run on each node
> Narration: The component diagram shows all the parts that make up the software. It has a higher level of abstraction than the class diagram, because a component is implemented with one or more classes. It includes required interfaces, with assembly connectors, and components with ports. The deployment diagram models the runtime configuration, with physical nodes and the communication associations between them. It is important to specify which component instances run on each node.

### Sequence diagram: the messages
| Message | What it is |
|---|---|
| Synchronous | The sender sends the message and waits for a return |
| Asynchronous | The sender sends it and continues immediately with the next one |
| return | The expected response after a synchronous call |
| Reflective | An object sends a message to itself |
| Lost / found | The destination is unknown / the origin is unknown (uncommon) |

*Note:* **Actors** and **lifelines** participate. The **collaboration** diagram shows the same messages as links between objects.
> Narration: The sequence diagram models the interaction between objects, in the order in which it occurs. Actors, which are roles of users or other systems, and lifelines, which represent each participant, take part. A synchronous message waits for a return message, and an asynchronous one continues immediately. The return is the expected response. A reflective message is when an object writes to itself. Lost and found messages are uncommon. And the collaboration diagram shows the same messages, but as links between objects.

### Quiz: A diagram shows Order and OrderLine: if the order is deleted, its lines cease to exist. Which UML relationship corresponds?
- a) Composition (filled diamond)
- b) Aggregation (empty diamond)
- c) Unidirectional association
- d) Inheritance
**Correct: a** — The part's life cycle depends on the whole: composition, filled diamond.

### Quiz: A person can have several cars, but each car has only one owner. Which multiplicity corresponds?
- a) Person 0..* · Car 0..*
- b) Person 1 · Car 1
- c) Person 1 · Car 0..*
- d) Person 0..1 · Car 1..*
**Correct: c** — Each car is related to one person (1); each person, to zero or many cars (0..*).

### Quiz: You want to show, in order, how the login message travels between the user, the app and the server, with the expected response. Which diagram do you use?
- a) class
- b) State
- c) components
- d) sequence
**Correct: d** — Messages between participants over time, with a return: sequence diagram.

### Case study
**Prompt:** A hospital models its appointments module: the patient requests an appointment, the receptionist confirms it and the system notifies. An appointment can be Requested, Confirmed, Attended or Cancelled. A patient has many appointments. ==Indicate which UML diagrams you would use and what each one would show.==
**Solution:**
- **Use cases:** actors Patient and Receptionist; cases “Request appointment” and “Confirm appointment”
- **Classes:** Patient 1 — 0..* Appointment, with attributes and methods for each class
- **States** of Appointment: Requested → Confirmed → Attended, or Canceled
- **Sequence:** Patient → App → Server → Receptionist, with synchronous messages and return
- **Deployment:** server and mobile nodes, with the components that run on each one

### Exam summary
- **UML:** graphical language to visualize, construct and document systems
- **Use cases:** actors and cases (verb phrase) · **classes:** name, attributes, methods, multiplicity
- **Aggregation** = empty diamond (the part survives) · **composition** = filled diamond (depends on the whole)
- **States:** one object and its transitions · **components / deployment:** parts and physical nodes
- **Sequence:** messages over time (synchronous waits for a return) · **collaboration:** links
> Narration: For the exam: U M L is a graphical language to visualize, construct and document systems. The use case has actors and cases with a verb phrase, and the class diagram has name, attributes, methods and multiplicity. Aggregation is an empty diamond, and composition a filled diamond. The state diagram follows one object; the component and deployment diagrams show parts and physical nodes. And the sequence diagram shows messages over time, where the synchronous one waits for a return, and the collaboration diagram shows them as links.

## 06 - Software estimation- traditional and agile methods
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 06 - Software estimation- traditional and agile methods.json` · Source: class slides

### Software ==estimation==: traditional and agile
*Historical, consensus, experts · T-shirt sizes · Planning Poker · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 6</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: estimation software. We will look at what estimating is, traditional methods, and the agile methods of T-shirt sizes and Planning Poker. Then, three exam-style questions and an applied case.

### What is estimating?
- Establishing the value of a **future event**: it is not necessarily the real value
- That is why **what is assumed** when estimating is written down
- A software project requires **experience** and **clarity in the requirements**
*Estimating serves planning: without a reasonable estimate, work cannot be coordinated.*
> Narration: Estimating is establishing the value of a future event. That indicates that it will not be exactly the real value, and that is why it is important to write down what is assumed at the time of estimating. Estimating a software project requires experience and clarity in the requirements.

### Traditional estimation methods
| method | How it works |
|---|---|
| Historical | It assumes that the project is similar to past projects and takes the current estimate from those |
| Group consensus | A group is consulted; each person estimates with the known information and the average is taken |
| Expert judgment | Those who know the topic best are consulted: it is the most used form |
> Narration: The most used traditional methods are three. The historical one assumes that the project is similar to past projects, and takes the current estimate from those. Group consensus consults a group, where each person estimates with the known information, and the average is taken. And expert judgment consults the people who know the topic best, and it is the most used form.

### Traditional estimation vs. agile estimation
**Traditional**
- Historical, consensus and expert judgment
- It seeks to get close to a concrete value
- More numerical precision
**Agile**
- It estimates complete functions, not tasks
- Fast and with a low learning curve
- It must be converted to points for velocity
- It can lose precision
> Narration: In agile estimation, complete functions or features are estimated, not tasks. It is fast and has a low learning curve. In exchange, estimates must be converted to points to calculate the team's velocity, and in some teams it can lose precision.

### Agile: T-shirt size method
| Size | Story points |
|---|---|
| XS | 0 – 1 |
| S | 2 – 3 |
| M | 5 – 8 |
| L | 13 – 20 |
| XL | 40 |
| XXL | 100 – ∞ |

*Note:* It estimates the **relative size** of complete functions, without associating absolute time. To track the team's **velocity**, the sizes must be converted to story points with this table.
> Narration: In the T-shirt size method, the team estimates complete functions according to their relative size: X S, S, M, L, X L and X X L, without associating absolute time. By eliminating numerical precision, the team thinks more abstractly about effort. But it requires additional effort: the sizes must be converted to story points with a conversion table, to be able to track the team's estimated velocity. X S is worth zero to one, S two to three, M five to eight, L thirteen to twenty, X L forty, and X X L one hundred to infinity.

### Agile: Planning Poker, the cards
| cards | Interpretation |
|---|---|
| 1, 2, 3 | Small tasks |
| 5, 8, 13 | Medium tasks |
| 20, 40 | Long or large tasks |
| 100 | Very long task |
| ∞ | Task too large |
| ? | No idea what it involves or how big it is |

*Note:* It uses the **modified Fibonacci** sequence: the larger the size, **the greater the uncertainty**.
> Narration: In Planning Poker, all the people committed to development give their opinion to estimate the effort of each user story in a sprint. The modified Fibonacci sequence is used, because the larger the size, the greater the uncertainty. The cards one, two and three are for small tasks. Five, eight and thirteen, for medium ones. Twenty and forty, for large tasks. One hundred, for a very long task. Infinity, for one that is too large. And the question mark means that there is no idea what the task involves.

### Planning Poker step by step
1. **Prepare** — gather the team and establish the unit of measure
2. **Understand** — read the user stories and ask questions to clarify requirements, acceptance criteria and scenarios
3. **Vote** — everyone estimates the complexity of each story with their cards
4. **Discuss** — the minimum and the maximum are explained and criteria are unified
5. **Vote again** — the team estimates again until it converges
> Narration: The steps are: gather the team and establish the unit of measure; read the user stories and ask questions to clarify requirements, acceptance criteria and scenarios. Then, everyone estimates the complexity of each story with their cards. The discussion is based on the minimum and the maximum, and criteria are unified. And the team estimates again.

### Quiz: A team assumes that its new app will be similar to three it has already delivered and takes the current estimates from those projects. Which method does it use?
- a) Expert judgment
- b) Group consensus
- c) Historical
- d) Planning Poker
**Correct: c** — It relies on similar past projects: historical method.

### Quiz: A team estimates complete functions as “M” or “XL”, without assigning hours. What method is it and what must it do to calculate its velocity?
- a) Planning Poker; convert to hours
- b) T-shirt sizes; convert to story points with a table
- c) Historical; average the projects
- d) Consensus; repeat the vote
**Correct: b** — T-shirt sizes: relative size; it is converted to story points to track velocity.

### Quiz: In Planning Poker, most show 5 and 8, but one person shows 40. What is done?
- a) Discuss the minimum and the maximum, unify criteria and vote again
- b) Average the votes and move on
- c) Discard the vote of 40
- d) Move the story to the end without discussing it
**Correct: a** — The extremes are discussed, criteria are unified and the team votes again.

### Case study
**Prompt:** A team of 5 people must estimate 4 stories for its sprint: login, PDF report, integration with a payment gateway and changing the color of a button. There is little time and a new developer. ==Propose the method, the values and what to do if the votes differ a lot.==
**Solution:**
- **T-shirt sizes** to sort quickly: button = XS, login = S, PDF report = M, payment gateway = L
- Convert to **story points** with the table: XS 1, S 3, M 8, L 20
- Refine with **Planning Poker**, reading each story and clarifying the acceptance criteria
- Very different votes (for example 3 and 20): they explain **minimum and maximum**, clarify doubts and **vote again**
- Document the **assumptions** and calculate **velocity** with the completed points

### Exam summary
- **Estimating** = the value of a future event; **assumptions** are documented
- **Traditional:** historical · group consensus · expert judgment (the most used)
- **T-shirt sizes:** XS, S, M, L, XL, XXL → story points with a conversion table
- **Planning Poker:** modified Fibonacci (1, 2, 3, 5, 8, 13, 20, 40, 100, ∞, ?)
- Different votes: **discuss the minimum and maximum** and vote again
> Narration: For the exam: estimating is establishing the value of a future event, and assumptions are documented. The traditional methods are historical, group consensus and expert judgment, which is the most used. T-shirt sizes are converted to story points with a table. Planning Poker uses the modified Fibonacci sequence, and when the votes are different, the minimum and the maximum are discussed and the team votes again.

## 07 - Planning - WBS, CPM critical path, PERT and Gantt
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 07 - Planning - WBS, CPM critical path, PERT and Gantt.json` · Source: class slides

### ==Planning== projects: WBS, CPM, PERT and Gantt
*Critical path, slack and schedule · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 7</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: project planning. We will look at the work breakdown structure, the critical path method, PERT, the Gantt chart and agile planning. Then three exam-style questions and an applied case.

### Planning: the action program to achieve the objectives (based on consensus)
1. **1 · Define the activities** — with the WBS, the project is divided into manageable parts
2. **2 · Order the activities** — identify the dependencies between them
3. **3 · Assign resources and estimate the duration** — who does each activity and how long it takes
4. **4 · Calculate the schedule** — when each activity must be done
> Narration: Planning means producing the action program to achieve previously defined objectives. It is what allows all parties to coordinate, and that is why it must be based on consensus. There are four traditional steps. First, define the activities. Second, order them and identify the dependencies between them. Third, assign resources to the activities and estimate their duration. And fourth, calculate the schedule: when each activity has to be done.

### Defining activities: the WBS
**WBS**
- You divide the project into small, manageable parts
- Allows gaining a higher level of detail
- It is the basis for defining the activities
**Types of activities**
- **Discrete:** interrelated tasks with a well-defined start and end
- **Continuous:** tasks without a well-established start or end
> Narration: Activities are defined with the WBS, the work breakdown structure, which divides the project into small, manageable parts to gain a higher level of detail. Activities can be discrete, when they have a well-defined start and end, or continuous, when they do not have a well-established start or end.

### CPM: critical path method
**Activities → Graph → Slack → critical path**
- **Activities**: identify them and relate the predecessors
- **Graph**: build it and define times and costs
- **Slack**: slack = late − early
- **critical path**: the activities with slack 0
*The duration of the **critical path** is the duration of the project: any delay on it delays the final date, because there is no slack.*
> Narration: CPM allows scheduling the execution and control of projects and establishing the critical path. Its steps are identifying the activities, establishing the relationship between them, building a graph, defining costs and times, determining the slack and determining the critical path. Slack is the difference between the late time and the early time of an activity. The critical path is made up of the activities with zero slack, and its duration determines the duration of the whole project. Any delay on it affects the completion date.

### CPM, class example: producing a textbook
| Activity | A | B | C | D | E | F | G | H | I | J |
|---|---|---|---|---|---|---|---|---|---|---|
| Slack | 0 | 1 | 7 | 5 | 0 | 0 | 0 | 5 | 0 | 0 |

*Note:* The **critical path is A-E-F-G-I-J**: the activities with slack 0. You must ensure there are no delays on it; B, C, D and H have margin.
> Narration: In the class example, a publisher has a contract with an author to publish a textbook, and the critical path must be found. The slack table shows zero for activities A, E, F, G, I and J. That is why the critical path is A, E, F, G, I, J, and you must make sure it has no delays. The other activities have margin, from one to seven.

### PERT: probabilistic method
- Expected time (mean): `t_{e} = (a + 4m + b) / 6` — a = optimistic time · m = most likely time · b = pessimistic time
- Activity variance: `σ^{2} = ((b − a) / 6)^{2}` — Measures uncertainty: it grows when optimistic and pessimistic are far apart
*PERT assumes that the duration of each activity is a **random variable**, which is why it uses three estimates.*
> Narration: PERT is a probabilistic method: it assumes that the duration of an activity is a random variable, and therefore takes three time estimates. The optimistic time, a, is the duration under the most favorable conditions. The pessimistic time, b, under the worst conditions. And the most likely time, m, is the most probable value of the duration. The expected time is a plus four times m plus b, all divided by six. And the variance is b minus a, divided by six, squared.

### Gantt and responsibility matrix
**Gantt chart**
- Shows the tasks that are done in parallel
- Shows the dependencies between tasks
- Slack can be left at the end
**Responsibility matrix**
- Each task has an assigned resource or talent
- Resources = materials · talent = people
- No one should be overallocated
*Network-based scheduling: CPM/PERT and ROY. Bar-based: Gantt.*
> Narration: The Gantt chart provides a date-based schedule, shows the tasks that can be done in parallel, and shows the dependencies between tasks. The responsibility matrix assigns each task a resource or a talent: resources are materials, and talent is people. They must not be overallocated. Scheduling can be based on networks, such as CPM, PERT and ROY, or bars on bars, such as Gantt.

### Agile planning
- **Sprint Planning** before starting each sprint, with the list of **prioritized** stories
- The **Sprint Backlog** and the sprint goal are defined
- The team **commits** to completing the stories within the sprint time
- Each member **self-assigns** tasks estimated jointly by the team
*The sprint duration must be defined in advance.*
> Narration: In agile planning, a session is held before each sprint, called sprint planning. Given a list of prioritized stories, the team defines the stories to be done, which forms the sprint backlog, commits to completing them within the sprint time, and sets the goal. Each team member self-assigns the tasks, previously estimated together. And the sprint duration must be established in advance.

### Quiz: Activity C has slack 7 and activity E has slack 0. What can be concluded?
- a) C is on the critical path
- b) E can be delayed 7 units without affecting the project
- c) Both are critical
- d) And it is critical; C can be delayed 7 units without affecting the end
**Correct: d** — Slack 0 = critical path; slack 7 = margin of 7 units without delaying the project.

### Quiz: An activity has an optimistic time of 4 days, most likely 6 and pessimistic 14. What is its expected time in PERT?
- a) 7 days
- b) 8 days
- c) 6 days
- d) 9 days
**Correct: a** — te = (4 + 4·6 + 14) / 6 = 42 / 6 = 7 days.

### Quiz: You want a date-based schedule that shows which tasks can be done in parallel and their dependencies. Which technique do you use?
- a) Planning Poker
- b) PERT
- c) Gantt chart
- d) Responsibility matrix
**Correct: c** — Gantt: bar schedule by dates, with parallelism and dependencies.

### Case study
**Prompt:** An inventory project has 5 activities: A analyze (2 weeks), B design (3, depends on A), C program (5, depends on B), D prepare the server (4, depends on A) and E test (2, depends on C and D). ==Find the critical path, the slack and how you would show the plan.==
**Solution:**
- Paths: **A-B-C-E** = 2 + 3 + 5 + 2 = **12 weeks** · A-D-E = 2 + 4 + 2 = 8 weeks
- **Critical path: A-B-C-E**; the project lasts **12 weeks**
- Slack: A, B, C and E = **0** · D = **4** weeks (it can be delayed without affecting the end)
- Show it in a **Gantt chart**: D in parallel with B and C, with its slack at the end
- Assign owners in the **responsibility matrix**, without overallocating anyone

### Exam summary
- **Planning:** define activities (WBS) → order them → assign resources and estimate → calculate
- **CPM:** slack = late − early · **critical path** = slack 0 = project duration
- **PERT:** te = (a + 4m + b) / 6 · probabilistic, with three estimates
- **Gantt:** bars by dates, parallelism and dependencies · **responsibility matrix**
- **Agile:** Sprint Planning → Sprint Backlog, commitment and self-assignment
> Narration: To take to the exam: you plan by defining activities with the WBS, ordering them, assigning resources and calculating the schedule. In CPM, slack is late minus early, and the critical path is the activities with zero slack: its duration is the project's duration. PERT calculates the expected time as a plus four m plus b, divided by six. Gantt shows bars by dates, with parallelism and dependencies. And in agile, sprint planning defines the sprint backlog with commitment and self-assignment. Good luck in your private exam!

## 08 - Risk management - analysis, matrices and response strategies
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 08 - Risk management - analysis, matrices and response strategies.json` · Source: class slides

### Risk ==management==: analyzing and responding
*Identification · matrices · strategies · transfer · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 8</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: risk management. We will look at what a risk is, how risks are identified and analyzed, risk matrices, response strategies and ways to transfer risk. Then three exam-style questions and an applied case.

### What is a risk?
- The **probability** that an event or condition with the potential to cause harm occurs
- **Risk = P(x) × Severity**: magnitude of the damage in a hazardous situation
- **Hazard:** event or condition that can cause harm · **Probability:** likelihood that it materializes
- **Risk register:** document that certifies that the hazards were identified
*Reliability: probability that a project develops according to plan.*
> Narration: A risk is the probability that an event or condition with the potential to cause harm occurs. It is measured with the formula: risk equals probability times severity, which is the magnitude of the damage in a hazardous situation. A hazard is any event or condition that can harm a project. Probability measures the likelihood that it materializes. The risk register is the document that certifies that the hazards were identified. And reliability is the probability that a project develops according to plan.

### Categories and aspects of risks
**Categories**
- **Known:** identified by carefully analyzing the plan and the project
- **Predictable:** inferred from the history of previous projects
- **Unpredictable:** hard to anticipate
**Aspects**
- Operational
- Finance
- Security
- Reputation
> Narration: Risks are classified into three categories. Known risks are identified by carefully analyzing the project plan and the project. Predictable risks are identified from the history of previous projects. And unpredictable risks are hard to anticipate. Furthermore, a single risk can involve different aspects: operational, financial, security, reputation, and others.

### Risk management: an iterative process
**Identify → Analyze → Prioritize → Reply**
- **Identify**: what could put the project at risk?
- **Analyze**: probability, severity and risk profile
- **Prioritize**: impact/severity matrix
- **Reply**: strategy and contingency plan
*It is applied **throughout the whole project**: whenever there is information about a risk, it is analyzed and prioritized. It is documented in the **risk management plan**.*
> Narration: Risk management is an iterative process that is applied throughout the whole project. Whenever there is information about a risk, it must be analyzed and priorities set. You identify what could put the project at risk, analyze probability and severity, prioritize with the impact and severity matrix, and define the response with its contingency plan. Everything is documented in the risk management plan.

### Risk identification: the most used methods
| method | What it consists of |
|---|---|
| History of similar projects | Reviews the risks that already occurred in previous projects |
| Brainstorming and expert judgment | The team and the experts propose the possible hazards |
| Analysis by phase | Risks are reviewed during execution, phase by phase |

*Note:* Risks are listed in a **risk matrix** with their probability of occurrence.
> Narration: Risk identification answers the question: what could put the project at risk? The most used methods are the history of similar projects, brainstorming and expert judgment, and analysis by phase during project execution. Risks are listed in a risk matrix, and their probability of occurrence is established.

### Risk analysis
| Tools | What it is for |
|---|---|
| Risk profile | Shows, for each decision alternative, the possible outcomes with their probabilities |
| Severity | Magnitude of the consequences: how serious could the possible damage be? |
| Impact/severity matrix | Crosses probability and impact to prioritize risks |

*Note:* The risk profile helps to **identify relevant hazards, set priorities, establish policies, choose safety standards** and define the strategy.
> Narration: Risk analysis helps recognize the difference between the expected value of a decision alternative and the actual outcome. The risk profile shows, for each alternative, the possible outcomes together with their probabilities. Severity is the magnitude of the consequences of a hazardous situation: how serious could the possible damage be? And the impact and severity matrix crosses probability with impact to prioritize risks.

### Risk response strategies
| Strategy | What it does | Example |
|---|---|---|
| Accept | The risk is accepted because it is very small | A one-day delay in a task with no impact |
| Transfer | Another party is sought | Take out insurance or contract a responsible provider |
| Avoid | Reduces the probability that the risk arises | Choose a technology the team already masters |
| Mitigate | You reduce the impact if it occurs | Daily database backups |

*Note:* Depending on the strategy, a **contingency plan** is prepared in case the risk occurs.
> Narration: There are four response strategies. Accept the risk, if it is very small. Transfer it, seeking another party. Avoid it, reducing the probability that it arises. And mitigate it, reducing its impact. For example, taking out insurance is transferring, choosing a technology the team masters is avoiding, and making daily backups is mitigating. Depending on the strategy, a contingency must be prepared in case the risk occurs.

### Ways to transfer a risk
| Form | What it involves |
|---|---|
| Hedging | Reduces exposure to risk in exchange for giving up upside potential |
| Insurance | A premium is paid to reduce potential loss; upside potential is kept |
| Diversification | Investing in a set of investments to reduce exposure to risk |
> Narration: There are three ways to transfer a risk. Hedging reduces exposure to risk, in exchange for giving up upside potential. Insurance involves paying a premium to reduce potential loss, and unlike hedging, upside potential is kept. And diversification is investing in a set of investments to reduce exposure to risk.

### Quiz: A server failure risk has probability 0.3 and severity 8. What is the risk according to the class formula?
- a) 8.3
- b) 2.4
- c) 0.38
- d) 24
**Correct: b** — Risk = probability × severity = 0.3 × 8 = 2.4.

### Quiz: A company pays a premium for insurance that covers losses if its site goes down, and keeps its upside potential. What form of transfer is it?
- a) Hedging
- b) Diversification
- c) Acceptance
- d) Insurance
**Correct: d** — Paying a premium to reduce the loss and preserve the gain: insurance.

### Quiz: The team will make daily backups so that, if the server fails, data loss is minimal. What response strategy is it?
- a) Mitigate the impact
- b) Eliminate the probability
- c) Accept the risk
- d) Transfer the risk
**Correct: a** — The backup does not prevent the failure, but reduces its impact: mitigate.

### Case study
**Prompt:** A company develops a hospital appointment system in 6 months. The lead may resign, the test server is shared and sometimes fails, and the hospital may change the scope. ==Build a matrix with 3 risks (probability, severity, strategy) and a contingency plan.==
**Solution:**
- **Lead resignation:** 0.3 × 8 = **2.4** → **mitigate** (document and prepare a stand-in)
- **Shared server failure:** 0.5 × 5 = **2.5** → **avoid** (own server) or **transfer** (cloud provider)
- **Scope change:** 0.6 × 7 = **4.2** → **mitigate** with change control and agile deliveries
- Priority: first the **scope change (4.2)**, then the server and the lead
- **Contingency** for the scope change: reserve of time and budget and renegotiate the scope

### Exam summary
- **Risk = probability × severity** · hazard, risk register and reliability
- Categories: **known, predictable, unpredictable** · aspects: operational, financial, security, reputation
- Identify: **history, brainstorming/experts, analysis by phase** → risk matrix
- Strategies: **accept, transfer, avoid, mitigate** + contingency plan
- Transfer: **hedging**, **insurance** (premium), **diversification**
> Narration: To take the exam: risk is probability times severity. Risks can be known, predictable or unpredictable. They are identified with history, brainstorming and expert judgment, and analysis by phase, and listed in a matrix. The strategies are accept, transfer, avoid and mitigate, with a contingency plan. And risk is transferred with hedging, insurance or diversification. Good luck in your private exam!

## 09 - GoF design patterns - creational, structural and behavioral
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 09 - GoF design patterns - creational, structural and behavioral.json` · Source: class slides

### GoF ==design== patterns
*Creational · structural · behavioral · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 9</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: design patterns from the Gang of Four, known as GoF. We will look at the three groups: creational, structural and behavioral, with their most important patterns. Then three exam-style questions and an applied case.

### What is a design pattern?
- **Pattern:** a model that is taken to reproduce an equal or similar element
- **Design pattern:** a strategy that offers a **solution to a problem**, with a structural scheme
- **Gang of Four** (Gamma, Helm, Johnson, Vlissides, 1994): **23 patterns**
- Three groups: **creation**, **structure** and **behavior**
*They rely on the single responsibility and open/closed principles. Frequent drawback: more classes and interfaces, more complexity.*
> Narration: A pattern is a model that is taken to reproduce another equal or similar element. A design pattern is a strategy that offers solutions to problems, and is expressed with a structural scheme for building a system. The GoF patterns were defined by Gamma, Helm, Johnson and Vlissides in nineteen ninety-four. There are twenty-three, in three groups according to the nature of the problem: creation, structure and behavior. They rely on the single responsibility and open/closed principles. And their most frequent drawback is that they add classes and interfaces, and therefore complexity.

### Creational patterns: how objects are created
| pattern | What it does |
|---|---|
| Factory Method | You define an interface for creating an object and lets subclasses decide what to instantiate |
| Abstract Factory | Creates families of related objects without specifying their concrete classes |
| Builder | Separates the construction of an object from its representation |
| Prototype | Creates a duplicate object, a clone of another |
| Singleton | Ensures that a class has a single instance |
> Narration: Creational patterns deal with the mechanisms of object creation, to create them in a controlled way. Factory Method defines an interface for creating an object, and lets subclasses decide which class to instantiate. Abstract Factory creates families of related objects, without specifying their concrete classes, and guarantees that the products of a factory are compatible. The builder separates the construction of an object from its representation. The prototype creates a duplicate object, a clone. And the singleton ensures that a class has a single instance.

### Singleton: a single instance
**Pros**
- Certainty that the class has a single instance
- A global access point to it
- It is initialized only the first time (lazy initialization)
**Cons**
- The **multiple threads** problem must be solved
- It violates the **single responsibility** principle: the pattern solves two problems
*Typical problem: the application needs one, and only one, instance of an object with slow initialization and global access.*
> Narration: The singleton is used when the application needs one, and only one, instance of an object, with global access and slow initialization. It ensures a single instance, provides a global access point, and is initialized only the first time. But the multiple threads problem must be solved, and it also violates the single responsibility principle, because the pattern solves two problems.

### Structural patterns: how entities relate
| pattern | What it does |
|---|---|
| Adapter | Converts the interface of a class into another one that the client expects |
| Bridge | Separates the abstraction of an object from its implementation |
| Composite | Tree of simple and composite objects treated uniformly (e.g. directories) |
| Decorator | Adds responsibilities to objects dynamically |
| facade | A single class that simplifies a complete complex subsystem |
| Flyweight | Minimizes memory by sharing data between similar objects |
| Proxy | A substitute object that references another object |
> Narration: Structural patterns make design easier, by identifying a simple way to relate entities. The adapter converts the interface of a class into another one that the client expects. The bridge separates the abstraction from its implementation. The composite forms a tree of simple and composite objects, which are treated uniformly, like directories. The decorator adds responsibilities to objects dynamically. The facade is a single class that simplifies a complex subsystem, although it can become an all-powerful object. Flyweight minimizes memory use by sharing data. And the proxy is a substitute object that references another.

### Adapter: its four components
**client → Target interface → Adapter → Adapt**
- **client**: use the target interface
- **Target interface**: the operations the client expectations
- **Adapter**: implements the target and wraps the adaptee
- **Adapt**: existing class with an incompatible interface
*Very useful for integrating **third-party libraries or legacy code**. Drawback: it adds new interfaces and classes, and sometimes it is simpler to change the service class.*
> Narration: The adapter acts as a bridge between two classes that could not communicate because they have incompatible interfaces. It is very useful for incorporating third-party libraries or legacy code. It has four components: the client, which uses the target interface; the target interface, with the operations the client expects; the adaptee, which is the existing class with the incompatible interface; and the adapter, which implements the target and internally uses the adaptee. Its drawback is that it increases complexity.

### Behavioral patterns: communication and responsibilities
| pattern | What it does |
|---|---|
| Chain of Responsibility | Passes a request along a chain of objects |
| command | Encapsulates a request as an object and passes it to the invoker |
| Iterator | Traverses a collection sequentially without knowing its structure |
| Observer | Automatically notifies dependents when the subject changes |
| State | Changes an object's behavior when its internal state changes |
| Strategy | Chooses an algorithm from a family at runtime |

*Note:* Also: **Interpreter**, **Mediator**, **Memento**, **Visitor** and **Template Method**: 11 in total.
> Narration: Behavioral patterns deal with communication and responsibilities between objects. There are eleven. The chain of responsibility passes a request along a chain of objects. The command encapsulates a request as an object. The iterator traverses a collection sequentially without knowing its structure. The observer automatically notifies dependents when the subject changes. The state changes an object's behavior when its internal state changes. And the strategy chooses an algorithm from a family at runtime. The other five are interpreter, mediator, memento, visitor and template method.

### Observer versus Strategy
**Observer**
- A subject publishes its changes and the observers update themselves
- Open/closed: new subscribers without touching the notifier
- Drawback: subscribers are notified in random order
**Strategy**
- The client chooses an algorithm from a family at runtime
- Replaces inheritance with composition
- Drawback: not worth it with few algorithms that rarely change
> Narration: In the observer, a subject object publishes the changes of its state, and the observers that depend on it are notified automatically. It allows adding subscribers without touching the notifier, but subscribers are notified in random order. In the strategy, the client chooses an algorithm from a family, at runtime. It allows replacing inheritance with composition, but if there are few algorithms that hardly change, it complicates the program unnecessarily.

### Quiz: An app needs exactly one instance of the configuration manager, accessible from all the code. Which pattern is suitable?
- a) Factory Method
- b) Adapter
- c) Singleton
- d) Observer
**Correct: c** — A single instance with global access: Singleton (creational).

### Quiz: A third-party payments library whose interface does not match the one the system expects must be integrated, without modifying it. Which pattern do you use?
- a) Adapter
- b) facade
- c) Strategy
- d) Prototype
**Correct: a** — Adapter: wraps the incompatible class with the interface the client expects.

### Quiz: A sales system must calculate discounts with different algorithms (by season, by customer) and choose them at runtime. Which pattern is suitable?
- a) Singleton
- b) Composite
- c) Observer
- d) Strategy
**Correct: d** — Interchangeable algorithms at runtime: Strategy (behavioral).

### Case study
**Prompt:** An online store needs: (1) notify subscribed customers by email and push when a product is back in stock, (2) integrate a shipping service with an incompatible API, (3) choose payment by card, transfer or wallet depending on the customer, (4) a single instance of the log registry. ==Assign the GoF pattern and its category to each need.==
**Solution:**
- (1) **Observer** (behavioral): subscribed customers are notified automatically
- (2) **Adapter** (structural): wraps the service API with the expected interface
- (3) **Strategy** (behavioral): the payment algorithm is swapped at runtime
- (4) **Singleton** (creational): a single instance with global access; beware of threads
- Common risk: more classes and interfaces = more complexity; apply only if the problem justifies it

### Exam summary
- **GoF:** 23 patterns in 3 groups: **creation**, **structure**, **behavior**
- **Creational:** Factory Method, Abstract Factory, Builder, Prototype, **Singleton**
- **Structural:** **Adapter**, Bridge, Composite, Decorator, Facade, Flyweight, Proxy
- **Behavioral:** Chain, Command, Iterator, **Observer**, State, **Strategy**, Visitor…
- Common drawback: **more classes and interfaces = more complexity**
> Narration: To take to the exam: there are twenty-three patterns in three groups. Creational ones include Factory Method, Abstract Factory, Builder, Prototype and Singleton. Structural ones include Adapter, Bridge, Composite, Decorator, Facade, Flyweight and Proxy. And behavioral ones include Chain of Responsibility, Command, Iterator, Observer, State, Strategy and Visitor. The common drawback is that more classes and interfaces mean more complexity. Good luck in your private exam!

## 10 - Architecture patterns - layers, pipes and filters, client-server and MVC
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 10 - Architecture patterns - layers, pipes and filters, client-server and MVC.json` · Source: class slides

### ==Architecture== patterns
*Layers · pipes and filters · client-server · MVC · 3 questions and an applied case*
<sub>Systems Analysis, Design and Manufacturing · Topic 10</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: architectural patterns. We will look at layers, pipes and filters, client-server and M V C, as well as master-slave and service-oriented. Then three exam-style questions and an applied case.

### Architecture pattern versus design pattern
- An **architecture pattern** organizes the **global structure** of the system
- It defines **components** and how they **communicate**
- A GoF design pattern solves a **local** problem of classes and objects
- Choosing it well makes **maintenance, scalability and testing** easier
*The patterns in the syllabus: layers, pipes and filters, client-server, MVC, master-slave and service-oriented.*
> Narration: An architectural pattern organizes the global structure of the system. It defines its components and how they communicate. In contrast, a design pattern, such as those from the Gang of Four, solves a local problem between classes and objects. Choosing the architecture well makes maintenance, scalability and testing easier.

### Layered architecture
**Presentation → Business → Data**
- **Presentation**: interface with the user
- **Business**: domain rules and logic
- **Data**: access and storage
*Each layer is a **level of abstraction**: it is understood **without the others**, it minimizes dependencies and standardizes services. Drawback: separating the layers poorly.*
> Narration: In layered architecture, each layer is a level of abstraction. A layer only uses the services of the layer below. The classic example: presentation, business and data. Its advantages: each layer is understood without the others, dependencies are minimized and services are standardized. The risk is separating the layers poorly, mixing responsibilities.

### Pipes and filters
**Input data → Filter 1 → Filter 2 → Output**
- **Input data**: source
- **Filter 1**: transforms
- **Filter 2**: transforms
- **Output**: final result
***Filters** = components that transform; **pipes** = connections through which data travels. E.g.: compilers, **E T L** pipelines, Unix commands with `|`.*
> Narration: In pipes and filters, data flows and is transformed successively. The filters are the components that transform the data, and the pipes are the connections through which it travels. It is easy to detect errors and perform maintenance, because each filter does only one thing. Examples: compilers, E T L pipelines and Unix commands chained with the vertical bar.

### Client-server
**client → protocol → server**
- **client**: requests to service
- **protocol**: defined communication rules
- **server**: provides the service
*It is the basis of **the Internet**. It evolves into **N-layer** architectures.*
> Narration: In client-server there is a defined communication protocol. The server provides the services and the client requests them. It is the basis of the Internet, and evolves toward N-layer architectures.

### MVC: Model, View, Controller
| components | Responsibility |
|---|---|
| model | Data and domain rules |
| View | What interacts with the user |
| Controller | Receives the input, decides and joins model and view: the brain |

*Note:* It separates **interface**, **data** and **control logic** so that one can change without affecting the others.
> Narration: M V C divides the application into three. The model contains the data and the domain rules. The view is what interacts with the user. And the controller receives the input, decides and joins model and view; it is the brain. This way the interface can be changed without touching the data or the logic.

### Master-slave and service-oriented
**Master-slave**
- The slave process parts in parallel
- The master **combines** the results
- E.g.: database replicas
**Service-oriented**
- Reusable services with a defined interface
- They communicate over the network
- It is expanded in Systems Architecture
> Narration: In master-slave, a master distributes the work to several slaves and combines the results. An example is database replicas. In service-oriented architecture, the system is made up of independent and reusable services, with a defined interface, that communicates over the network.

### Quiz: In a compiler, data passes through lexical analysis, syntax analysis and code generation, each stage transforming the output of the previous one. Which pattern is it?
- a) Layers
- b) Pipes and filters
- c) Client-server
- d) M V C
**Correct: b** — Successive transformations of a data flow: pipes and filters.

### Quiz: In MVC, which component receives the user input and joins the model with the view?
- a) View
- b) model
- c) server
- d) Controller
**Correct: d** — The controller receives the input, decides and joins model and view.

### Quiz: A system is divided into presentation, business logic and data access, each level using only the one below. Which pattern is it?
- a) Master-slave
- b) Pipes and filters
- c) Layers
- d) Observer
**Correct: c** — Stacked levels of abstraction: layered architecture.

### Case study
**Prompt:** A university builds an enrollment portal: (1) a browser that requests pages from a central server, (2) separate screens, enrollment rules and database into three levels, (3) web screens that must not modify the data directly, (4) process the grades report every night with chained cleaning and conversion steps. ==Assign the pattern to each need.==
**Solution:**
- (1) **Client-server**: the browser requests, the server provides
- (2) **Layers**: presentation, business and data
- (3) **M V C**: the controller mediates between view and model
- (4) **Pipes and filters**: chained cleaning and conversion, like an E T L
- A real architecture **combines** several patterns

### Exam summary
- **Layers:** levels of abstraction; presentation, business, data
- **Pipes and filters:** filters transform, pipes connect (E T L, compilers)
- **Client-server:** the server provides, the client requests; basis of the Internet
- **M V C:** model = data, view = user, controller = brain
- **Master-slave** and **service-oriented** complete the syllabus
> Narration: To take the exam. Layers: levels of abstraction, such as presentation, business and data. Pipes and filters: filters transform and pipes connect. Client-server: the server provides and the client requests. M V C: model is the data, view is the user and controller is the brain. And master-slave and service-oriented complete the syllabus.

## 11 - Software testing - unit, smoke, functional, regression, integration and security
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 11 - Software testing - unit, smoke, functional, regression, integration and security.json` · Source: class slides

### ==Software== testing
*Unit · smoke · functional · regression · integration · security*
<sub>Systems Analysis, Design and Manufacturing · Topic 11</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: software testing. We will look at unit, smoke, functional, regression, integration and security tests. Then three exam-style questions and an applied case.

### What is software testing?
- They help **ensure the quality** of the software at the different stages
- They certify that the functionalities expected by the **stakeholders** work
- Each type of test has its **moment** and its **form**
- Typical order: **unit → smoke → functional → regression → integration**; **security** testing runs throughout the cycle
> Narration: Software testing helps ensure the quality of the software at the different stages, and certify that the functionalities expected by the stakeholders work properly. Each type of test has its moment and its form. The typical order is: unit, smoke, functional, regression and integration. Security testing is applied throughout the cycle.

### Unit tests
**what they are**
- **First level**: they test individual units of code
- They are written by the **development team**
- **Automated** in the pipeline, before installing on the servers
- Useful when doing **refactor**
**Test-first**
- Thinking about the test **improves the design** of the functionality
- **Requirements are translated into tests**
- It guarantees compliance with all requirements
> Narration: Unit tests are the first level: they test individual units of code. They are written by the development team, automated in the pipeline to always run before installing on the servers, and they are very useful when doing refactor. The goal is to follow the test first principle: write the test before the functionality. This way the design improvements and requirements are translated into tests.

### Smoke testing
1. **New build** — a new compilation (build) arrives
2. **Key subset** — QA runs the cases for the most important functions
3. **If it fails** — testing stops and a new build is requested
4. **If it passes** — functional testing continues
*They cover the main functions, **never in depth**. They expose integration problems early. They are automated if builds are frequent.*
> Narration: Smoke testing is a quick review of the key functions of a compilation. If the new compilation fails, testing stops and a new build is requested. If it passes, functional testing continues. It covers the main functions, but never in depth. If the application is badly damaged, detailed testing would be a waste of time.

### Regression testing: four approaches
| approach | What it does |
|---|---|
| Retest everything | All cases are re-executed; the most **costly** |
| Selection | Only the cases affected by the module's code change |
| Prioritization | High-priority ones first: criticality, impact and frequency of use |
| Hybrid | Selection + prioritization: only the selected ones, by priority |

*Note:* They verify that a **change** (improvement, fix or new development) **does not break** what already worked. They are usually **automated**.
> Narration: Regression verifies that a code change does not affect existing functionality. Previous cases are re-executed. There are four approaches: retest everything, which is the most costly; selection, only the cases affected by the change; prioritization, high-priority ones first according to criticality, impact and frequency of use; and hybrid, which combines selection and prioritization. They are usually automated and reviewed every sprint.

### Integration testing: order of the tests
| approach | How it is tested |
|---|---|
| Top Down | First the higher-level modules, then the lower ones |
| Bottom Up | First the lower-level ones; the higher ones are simulated |
| Hybrid | Combination, according to the system's priorities |
| big Bang | All or almost all units are tested at once |

*Note:* Second level, after unit tests. They look for defects in **interfaces** and **interactions** between components. Passing unit tests **does not guarantee** that the whole works.
> Narration: Integration testing combines individual units and tests them as a group. It is the second level, after unit tests, and it looks for defects in interfaces and in the interactions between components. The approaches are: top down, bottom up, hybrid and big bang, where everything is tested at once. Even if unit tests pass, the system can fail when integrated.

### security testing
- They ensure the **information** and the **access according to the user's role**
- **Access:** several accounts with different roles; each role sees **only its modules, screens and menus**
- **Data:** each user sees only their data; data **encrypted** in the sensitive DB and in transit
- Also validated: SQL Injection, cross site scripting, session management and third-party services
*Security standards are defined **at the start** of the project and tested **throughout the cycle**.*
> Narration: Security testing ensures the information and the access according to the user's role. In access, several accounts with different roles are tested, and each role must see only its own modules, screens and menus. In information protection, each user sees only their data, and sensitive data, such as passwords and cards, is encrypted in the database and in transit. SQL injection, cross site scripting, session management and third-party services are also validated.

### Quiz: After receiving a new build, QA quickly runs a subset of key cases; if it fails, the rest of the tests stop. What test is it?
- a) regression
- b) Integration
- c) Smoke
- d) unit
**Correct: c** — Quick review of key functions that decide whether the build is stable: smoke testing.

### Quiz: After fixing a bug, previous cases are run again to confirm that what already worked was not damaged. What test is it?
- a) regression
- b) Security
- c) unit
- d) big Bang
**Correct: a** — Verifies that a change does not affect existing functionality: regression.

### Quiz: All unit tests passed, but the system fails when the modules are combined. Which test level would detect those interface defects?
- a) unit
- b) Smoke
- c) Security
- d) Integration
**Correct: d** — Integration tests expose defects in interfaces and interactions between components.

### Case study
**Prompt:** A team delivers a build of the sales app. (1) First they verify in minutes that login and sales registration work, (2) they fix a bug in discounts and want to confirm that nothing else was damaged, prioritizing the most critical, (3) a salesperson manages to see the administration menu, (4) the developer validates each calculation function before uploading the code. ==Identify the type of test for each situation.==
**Solution:**
- (1) **Smoke**: quick subset of the build's key functions
- (2) **Regression** with **prioritization**: critical ones first
- (3) **Security** failure (role-based access control): the problem is recorded
- (4) **Unit**: individual units, automated in the pipeline
- After unit tests comes **integration** between components

### Exam summary
- **Unit:** individual unit, written by the developer, test-first
- **Smoke:** quick review of the build; if it fails, everything stops
- **Regression:** a change must not break what exists; 4 approaches
- **Integration:** interfaces between components; top-down, bottom-up, hybrid, big bang
- **Security:** roles, encryption and access; throughout the cycle
> Narration: To take the exam. Unit: an individual unit, written by the developer, with test first. Smoke: quick review of the build; If it fails, everything stops. Regression: a change must not break what exists, with four approaches. Integration: interfaces between components, with top down, bottom up, hybrid and big bang. And security: roles, encryption and access, throughout the cycle.

## 12 - Software documentation and technical debt
*Spec:* `specs/Systems Analysis, Design and Manufacturing - 12 - Software documentation and technical debt.json` · Source: class slides

### Documentation and ==technical debt==
*Technical documentation · user manuals · technical debt · 3 questions and a case*
<sub>Systems Analysis, Design and Manufacturing · Topic 12</sub>
> Narration: Review of systems analysis, design and manufacturing. Topic: software documentation and technical debt. We will look at the two types of documentation, how they are produced, and what technical debt is and how it is paid. Then three exam-style questions and an applied case.

### Two branches of documentation
**Technical**
- Specifications and **architecture**
- Database and **UML** diagrams
- Project structure, classes, functions and variables
**End user**
- **Manuals** for use
- Reference or step-by-step guide
- Simple language, without internal details
*All documentation must be **specific, concise and relevant**.*
> Narration: There are two branches of documentation. The technical one, aimed at developers and QA, includes specifications, architecture, database, U M L diagrams, project structure, classes, functions and variables. The end-user one is the manuals for whoever uses the system. All documentation must be specific, concise and relevant.

### Technical documentation: three decisions
1. **1. What to include** — architecture, DB, UML, project structure
2. **2. What goes in the code** — comments and generated documentation: Javadoc, DocFX, PHP Documentor
3. **3. What tool to use** — Word or Google Docs, Confluence, RoboHelp, LaTeX, Markdown
> Narration: Three decisions are made for technical documentation. First, what to include: architecture, database, U M L and project structure. Second, what goes inside the code, such as comments, with tools such as Javadoc in Java, DocFX in C sharp and PHP Documentor. And third, what tool to use: Word or Google Docs, Confluence, RoboHelp, LaTeX or Markdown.

### Documentation for the end user
| elements | What is defined |
|---|---|
| objective | What the document is for |
| Users | Who will use it and their technical level |
| Format | Reference manual: each function or button. User guide: one task step by step |
| Presentation | Printed, PDF or help, online |
| Tools | What it is produced with |
> Narration: For the end user, the objective, the users, the format, the presentation and the tool are defined. In the format, a reference manual describes each function or button, while a user guide explains how to do a task step by step. The presentation can be printed, in P D For help, or online.

### Technical debt
- **Future extra work** for choosing an easy solution in the short term instead of the best global one
- It is also called **design debt**
- It is paid with **refactoring**
- **Causes:** delivery pressure (time to market), poor code review, little testing and lack of knowledge
*It is not always bad, but it **must be paid**.*
> Narration: Technical debt is the future extra work for choosing an easy solution in the short term, instead of the best global solution. It is also called design debt, and it is paid with refactoring. Its causes are delivery pressure, or time to market, poor code review, little testing and lack of knowledge. It is not always bad, but it must be paid.

### If the debt is not paid
**Consequences**
- **Low quality** of the software
- More **production failures**
- More **QA** cycles
- **Slower** development
**How to manage it**
- **Make it visible**: register it
- **Prioritize it** with the value/effort matrix
- Use a **technical debt tree**
- Pay it with **refactoring**
> Narration: If the debt is not paid, quality drops, there are more production failures, more QA cycles and development becomes slower. To manage it, it must be made visible, prioritized with a value versus effort matrix, using a technical debt tree and paid with refactoring.

### Quiz: A manual that describes each button and function of the system, one by one, is:
- a) User guide
- b) Reference manual
- c) Technical documentation
- d) Javadoc
**Correct: b** — The reference manual describes each function or button; The guide explains tasks step by step.

### Quiz: Due to the pressure to deliver fast, a team skips tests and reviews, knowing that it will have to fix it later. What is generated?
- a) Refactoring
- b) Technical documentation
- c) A user manual
- d) Technical debt
**Correct: d** — Choosing the easy solution today in exchange for future extra work is technical debt.

### Quiz: What practice is used to pay technical debt?
- a) Deliver faster
- b) Refactoring
- c) Eliminate the tests
- d) Remove the documentation
**Correct: b** — Technical debt is paid with refactoring.

### Case study
**Prompt:** A team delivered a pharmacy system in record time. Today it takes weeks to add functions, there are production failures and nobody understands the code. (1) What problem did they accumulate? (2) Name two probable causes. (3) What technical documentation was missing? (4) How would they prioritize it and pay it? ==Solve.==
**Solution:**
- (1) **Technical debt**: easy solutions that charge interest later
- (2) Causes: **delivery pressure** and **little testing or poor code review**
- (3) **Technical documentation** was missing: architecture, DB, UML and comments or Javadoc
- (4) **Make it visible**, prioritize with the **value/effort matrix** and pay it with **refactoring**
- If it is not paid: lower quality, more failures and slow development

### Exam summary
- **Documentation:** technical (developers, QA) and end user
- **Technical:** what to include, what goes in the code (Javadoc), what tool
- **User:** reference manual (each function) or guide (step by step)
- **Technical debt:** future extra work for shortcuts; it is paid with refactoring
- Prioritize with the **value/effort matrix**; if it is not paid, quality drops
> Narration: To take the exam. Documentation can be technical, for developers and QA, or end user. The technical one defines what to include, what goes in the code, such as Javadoc, and what tool to use. The user one is a reference manual, with each function, or a guide, step by step. Technical debt is future extra work for taking shortcuts, it is paid with refactoring and prioritized with the value versus effort matrix. If it is not paid, quality drops.

