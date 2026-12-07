<!-- hash: 1f5b2e258add -->
# Human Factor — summary

## 01 - The person, dignity and the company as a community (source: general knowledge)
**Key concepts**
- Person: a rational and free being, with intelligence and will; a subject, not a mere resource; individual and social.
- Dignity: inherent and essential value (not accidental: it does not depend on wealth, health or position); it is respected in workers, employers, customers and suppliers.
- What protects it: equal access without discrimination, safety (life and integrity), respectful treatment free of harassment, freedom to work. What offends it: humiliating or discriminatory treatment, violence, wage or condition discrimination, lack of safety, harassment.
- The dignity of work resides in the person, not in the type of work. Good work integrates salary, schedule and relationships; first requirement of the Decalogue of Good Work: protect dignity.
- Company = community of people (they coexist up to 3/4 of their time); participation and collaboration, common interests; productivity raises real wages and profits.
- Sincere and reciprocal information → trust → solidarity; the leader seeks the common good and stays informed of reality.

**Rules applicable to a software product**
- Do not discriminate by personal attributes in business rules that assign salary, access or conditions: same position, same rule.
- Define a safety protocol for operational teams (e.g. support) before putting them into operation.
- Communicate decisions and criteria (e.g. salary) transparently to the team.

**Suggested artifacts**
- Case analysis: table situation → violated dignity principle → proposal.

## 02 - Evolution of the human factor and department functions (source: general knowledge)
**Key concepts**
- Evolution: personnel administration → HR administration → HR management (the 1980s) → talent and human capital → intellectual capital.
- Personnel administration: reactive ("post mortem"), routine and bureaucratic (payroll, discipline, absenteeism), without strategic vision, "police" image. HR management: strategic, it plans, selects, trains, motivates, addresses climate, communication and participation.
- 7 functions: employment (plan, recruit, select, onboard); personnel administration (contracts, payroll, vacations, leaves, time control); labor relations (conflicts, negotiation, equality, safety); compensation (salaries, incentives, performance evaluation); work climate (satisfaction surveys); disciplinary (warnings, sanctions, dismissals); development (continuous training, career plan, analysis of results).
- HR software automates "paperwork" and candidate management. A positive climate increases productivity.

**Rules applicable to a software product**
- If the product manages personnel, cover the 7 functions as modules or explicitly declare which ones are out of scope.
- Automate administrative management (contracts, payroll, vacations, leaves, time control) and candidate management.
- Include periodic measurement of work climate through surveys.

**Suggested artifacts**
- Table of the 7 functions with what each one includes; diagnosis of a company's evolutionary stage.

## 03 - Staffing, planning, recruitment and selection (source: general knowledge)
**Key concepts**
- Process: planning → profile (job design and description) → recruit → select → onboarding; then evaluation and training.
- Recruitment = attracting (internal/external sources, online) → candidate pool. Selection = choosing (tests and interview, comparison with the profile) → selected person.
- Hard skills: technical and measurable (programming, configuring networks). Soft skills: interpersonal (communication, leadership, teamwork).
- STAR interview: Situation, Task, Action, Result.
- 5 C's of talent risk (KPMG, COVID-19 context): workforce capabilities, cost, connectivity, required capacity, compliance.

**Rules applicable to a software product**
- Model the hiring flow with ordered states: planning → profile → recruitment → selection → onboarding.
- Distinguish in the data model the candidate pool (recruitment) from the chosen candidate (selection), and compare candidates against the job profile.
- Record hard skills and soft skills separately in the job profile.

**Suggested artifacts**
- Staffing process diagram; job profile with hard/soft skills; STAR interview question; table of the 5 C's.

## 04 - Hiring, labor laws and onboarding (source: general knowledge)
**Key concepts**
- Employment contract: position, salary, working hours; it complies with the Labor Code. Types: indefinite term, fixed term, part-time (Decree 89-2019, ILO Convention 175).
- Personnel policies: internal rules that complement the law without contradicting it; they are communicated during onboarding.
- Guatemalan benefits (verify validity): aguinaldo = 1 salary (December-January); bono 14 = 1 salary (July); vacation 15 working days after 1 continuous year; IGSS employee 4.83% and employer 10.67%; severance = 1 month per year if the dismissal is unjustified; daytime shift 8 h per day / 48 per week; overtime +50%. Pro-rated if the year was not completed.
- Example: salary Q6,000, 3 years → severance Q18,000; IGSS employee Q289.80; employer Q640.20.
- Onboarding: welcome (culture, mission, vision, values), manual, team and tools; it works remotely; it reduces early turnover.
- KPIs: turnover = departures / average employees × 100; absenteeism = absence / scheduled; time to hire = days from vacancy to onboarding; climate = survey.

**Rules applicable to a software product**
- Parameterize legal percentages and amounts (IGSS 4.83% / 10.67%, overtime surcharge 50%, vacation days) in configuration, not fixed in the code, because they change with the law.
- Calculate aguinaldo and bono 14 as 1 monthly salary, pro-rated if the period was not completed.
- Calculate severance as salary × years of service only for unjustified dismissal.
- Validate that the daytime shift does not exceed 8 h per day / 48 per week and flag the excess as overtime.
- Implement the KPIs with the exact formulas from the course (turnover, absenteeism, time to hire) and test them with the case 100 employees / 10 departures = 10%.

**Suggested artifacts**
- Benefits table; settlement calculation (aguinaldo, bono 14, severance, IGSS); KPI formulas with tests.

## 05 - Leadership, motivation and supervision (source: general knowledge)
**Key concepts**
- A manager plans and administers; a boss commands by virtue of the position; a leader influences and inspires. An effective leader uses resources well; a responsible person is accountable.
- Styles: autocratic, democratic, laissez-faire, transformational, situational; none is best in all cases.
- Intrinsic motivation (achievement, interest, meaning) vs extrinsic (salary, rewards, recognition). Theories: Maslow (5 needs), Herzberg (hygiene and motivators), McClelland (achievement, power, affiliation), Vroom (expectations).
- Supervision = "looking from above": inspecting what was delegated according to the plan and supporting; it improves productivity, profitability and development. Characteristics: sociological, cooperative, creative, technical and scientific, productive.

**Rules applicable to a software product**
- Make the criteria for reviewing work explicit (e.g. for tickets) and give feedback in private.
- Include mechanisms for recognizing achievements in addition to control.

**Suggested artifacts**
- Manager/boss/leader and styles table; case analysis with hygiene factors and motivators.

## 06 - Performance, training and new digital capabilities (source: general knowledge)
**Key concepts**
- Performance evaluation: achievement of objectives and competencies; basis for training, development and compensation.
- 360°: boss, peers, subordinates, customers and self-assessment; complete and less biased view.
- Cycle: evaluate → needs diagnosis → training plan → execute (courses, practice, mentoring) → career plan; continuous.
- Upskilling = improving in the current role; reskilling = skills for a new role; shared company-employee responsibility.
- WEF: fourth industrial revolution (IoT, big data, AI, robotics); today 71% of processes by people; in 2025 technology would do 52% (people 48%).
- Key skills: problem solving, creativity, soft skills, technological.

**Rules applicable to a software product**
- If performance is evaluated, support the five 360° sources (boss, peers, subordinates, customers, self-assessment).
- Link each detected gap to a training plan and measure again after executing it.

**Suggested artifacts**
- Diagram of the evaluation → career cycle; training plan; calculation 100 − 52 = 48%.

## 07 - Teamwork, communication, power and authority (source: general knowledge)
**Key concepts**
- Group: shares information, objectives and individual results (sum). Team: complementary skills, shared responsibility, common objective (synergy).
- High-performance team (trust, clear goals, mutual support); self-directed (decides how and who); empowerment (authority, resources and responsibility); the leader facilitates and removes obstacles.
- Formal/informal communication, vertical (downward/upward)/horizontal; assertive: clarity and respect, neither passive nor aggressive, active listening.
- Authority: formal right by virtue of the position, with limits on functions. Power: capacity to influence, it can exist without a position; sources: legitimate, reward, coercion, expert, referent.

**Rules applicable to a software product**
- Define for the development team a common objective and shared responsibility for the result, with brief coordination meetings.
- Delegate to the team the decisions about how to organize the work (empowerment).

**Suggested artifacts**
- Group vs team table; analysis of sources of power in a case.

## 08 - Well-done work, organizational culture and ethics in decisions (source: general knowledge)
**Key concepts**
- Well-done work: excellence, meaning, order and detail, it benefits others; work is a means of self-improvement, not an end.
- Work-family balance: planning, schedule limits, flexibility and well-managed remote work, personal productivity.
- Culture: mission, vision, values ("DNA"); the founder creates it; it is transmitted through onboarding, example, stories and recognition.
- Decision: problem → alternatives → evaluate (costs, benefits, values) → decide and communicate → review. Contrast perception with data. Ethics = values before particular economic interests.

**Rules applicable to a software product**
- Do not release a version with a known security defect to meet a date; evaluate alternatives (delay, patch, negotiate the deadline).
- Document the relevant decisions with alternatives, evaluation and later review of results.
- Avoid sustained night shifts as a delivery plan (risk of burnout and turnover).

**Suggested artifacts**
- Diagram of the ethical decision process; mission, vision and values statement.

## Application to the MVP
The course deals with people management, not software engineering; it applies only if the MVP manages personnel or as a team standard. Priorities:
1. Do not release with known security defects; record the decision and the alternatives evaluated (video 08).
2. If there is payroll or HR: parameterize Guatemalan legal rates (IGSS 4.83%/10.67%, overtime +50%, 15 vacation days) and verify them against current law (video 04).
3. Calculate aguinaldo, bono 14 and severance with the course rules and tests with the case Q6,000 × 3 years = Q18,000 (video 04).
4. Implement people KPIs with the exact formulas: turnover, absenteeism, time to hire (video 04).
5. Model the hiring flow planning → profile → recruitment → selection → onboarding, with hard/soft skills in the profile (video 03).
6. Apply rules without discrimination: same position, same salary conditions (video 01).
7. Offer work climate surveys and 360° evaluation if the scope includes performance (videos 02 and 06).
8. For the MVP team: common objective, explicit review criteria and private feedback (videos 05 and 07).
