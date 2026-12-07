<!-- hash: 0504038f7e35 -->
# Collaboration and productivity software, team integration — summary

All the videos in this course were assembled from the syllabus, the case exam (and in 08 the final project) and general knowledge, without class slides (see INDICE.md).

## 01 - Fundamentals and types of collaboration software (source: general knowledge)
**Key concepts**
- Synchronous (video calls, real-time chat, immediate response, requires coinciding in schedule) vs. asynchronous (email, shared documents, boards, comments; ideal with different time zones).
- 5 categories: communication (Teams, Slack, Zoom), project management (Jira, Trello, Project), repository (SharePoint, OneDrive, Drive), automation (Power Automate, Zapier), analytics (Power BI, Looker Studio).
- Enterprise systems: ERP (finance and operations), CRM (customers and sales), HRMS (payroll and recruiting), LMS (courses, assignments, exams).
- Selection criteria: need and features, integration with what already exists, cost and licenses, security and compliance, learning curve and scalability. Justify with measurable benefits.

**Rules for the product**
- Every tool or external dependency is chosen with a matrix of the 5 criteria (need, integration, cost, security, scalability).
- Every choice is justified with at least one measurable benefit (time saved, errors reduced).
- If users are in different time zones, the main collaborative feature must be asynchronous (comments, statuses, notifications), not dependent on live presence.

**Artifacts**
- Tool selection matrix with the 5 criteria.
- Table of tools by category.

## 02 - Project management software, waterfall vs. agile (source: general knowledge)
**Key concepts**
- Waterfall: phases, detailed schedule, documented deliverables, compliance → MS Project (Gantt, dependencies, critical path, baselines).
- Agile: iterative deliveries, backlog, sprints, boards → Jira (Scrum/Kanban), Trello (simple Kanban), Miro (whiteboard, retrospectives).
- Hybrid: phases, milestones and baseline in Project + execution by sprints in Jira + Miro; milestones synchronized for compliance.
- Implementation: define needs → pilot with a small team → training → adoption and change management → measure benefits.

**Rules for the product**
- Maintain a prioritized backlog and work by sprints with a visible board.
- If there is a compliance area, keep milestones and baseline synchronized with sprint progress.
- Launch a pilot with a small group of users first, before the general deployment, with training and a defined benefit metric.

**Artifacts**
- Gantt chart with milestones and critical path.
- Backlog and sprint board.
- Pilot and adoption plan.

## 03 - CRM, customer relationship management (source: general knowledge)
**Key concepts**
- Spreadsheets: duplicates, no shared history, claims without follow-up, manual reports. CRM: single database without duplicates, 360° view, ticketing, automatic reports and traceability.
- Features: contacts and history, sales funnel, post-sale ticketing, automated marketing (segmented campaigns), omnichannel. Salesforce, HubSpot, Dynamics.
- KPIs: retention/churn (churn = lost / customers at the start), CSAT, NPS (% promoters − % detractors), resolution time, repurchase and CLV. E.g., 40/500 = 8 % churn, 92 % retention.

**Rules for the product**
- A single record per customer (deduplication) with the complete history of interactions.
- Every complaint generates a ticket with status, owner and measured resolution time.
- Instrument churn, CSAT and NPS with a defined formula and target.

**Artifacts**
- KPI table with formula and target.
- Churn and retention calculation.

## 04 - ERP, integration of finance and operations (source: general knowledge)
**Key concepts**
- Separate systems: duplicated data, stock errors, late payments, reports that do not match. ERP: single database, real-time inventory, connected purchasing and accounting, consolidated reports.
- Modules: inventory, purchasing, accounting/finance (AP, AR), sales (orders, invoicing), production. SAP, Oracle, Dynamics, Odoo.
- Benefits: fewer data-entry errors, on-time payments, reliable stock, savings on reports. Risks: cost, resistance to change, data migration with errors, excessive customization and vendor lock-in.
- Phases: analysis → configure → migrate → test → go-live (train and start up).

**Rules for the product**
- A single source of truth: a business event (e.g., a purchase) updates all affected modules (inventory and accounts payable) without re-entry.
- Every data migration is validated with tests before go-live.
- Avoid customization that creates vendor lock-in.
- Measure the % of stock errors and days of payment delay before and after.

**Artifacts**
- Module integration diagram over a single database.
- Migration and testing plan.
- Before/after metrics table.

## 05 - LMS and HRMS, education and human resources (source: general knowledge)
**Key concepts**
- LMS (Blackboard, Moodle, Canvas): courses and materials, attendance, assignments, online exams, immediate feedback, forums, analytics. Indicators: completion rate, average grades, participation, time on the platform.
- HRMS (Workday, BambooHR, SAP SuccessFactors): automated payroll, recruiting (ATS), employee record, performance, self-service (payslips, vacations, leaves).
- Benefits: less administrative work and faster feedback (LMS); fewer payroll errors, organized candidates, time savings, immediate employee access (HRMS).

**Rules for the product**
- Repetitive calculations (e.g., payroll) automated, without manual entry.
- Offer self-service so that users can check their own information without paperwork.
- Centralize the history of candidates/records so that information is not lost.
- Instrument usage indicators (completion, participation, time on the platform).

**Artifacts**
- Table of features vs. the problem they solve.
- Usage indicator dashboard.

## 06 - SharePoint as a repository and collaboration hub (source: general knowledge)
**Key concepts**
- Components: project site (objectives, members, vision), libraries (versions, permissions), lists (change log, tasks), wiki/manual (FAQs), views and dashboards.
- Library: files, version control (history and recovery), metadata, permissions by person or group. List: structured records, filtered views, can trigger an approval flow.
- Integrations: Teams → OneDrive → SharePoint → Power Automate → Power BI.

**Rules for the product**
- Product documents with version control and the ability to recover previous versions.
- Permissions by person or group on each repository.
- Structured change log with an approval flow.
- Collaborative documentation (manual and FAQ) maintained in a central repository.

**Artifacts**
- Site/repository structure (libraries, lists, permissions).
- Change log with approval.
- Progress dashboard.

## 07 - Forms, workflows and BPMN (source: general knowledge)
**Key concepts**
- Form (Forms, Google Forms) → trigger → approval (Power Automate, Zapier) → notification → record (list or database): less manual work, fewer errors, faster responses.
- BPMN (Business Process Model and Notation): events (start, intermediate, end), activities/tasks, gateways (exclusive XOR, parallel AND), sequence flows, pools and lanes (owners).
- Hospital admission example: start → registration → assignment → care → billing; lanes reception, doctor, billing; gateway "is a bed available?".
- BPMN makes waits, rework, handoffs and manual steps visible → bottlenecks; measure process time before and after.

**Rules for the product**
- Every request that requires approval follows the flow form → approval → notification to the requester → persistent record.
- Model the product's main processes in BPMN, with one lane per responsible role, before automating them.
- Measure process time before and after each automation.

**Artifacts**
- BPMN diagram of the main process with lanes and gateways.
- Approval workflow diagram.
- Before/after process time measurement.

## 08 - Digital office for remote teams (source: general knowledge)
**Key concepts**
- 5-layer ecosystem: communication, task management, repository, automation, analytics; the value lies in integrating them.
- Mandatory SharePoint: site with a home page, libraries with versions, change log with approval (Power Automate), manual and FAQ wiki, task tracking and dashboard in Power BI.
- Agile flow: backlog (Jira/Trello) → sprint (plan and daily in Teams) → delivery (SharePoint) → review (approval with flow) → metrics (Power BI); data without rework.
- 20-point rubric: structure, integration, SharePoint, documentation, presentation (4 each). Deliverables: ecosystem, site, PDF report with justification, presentation with flow simulation.

**Rules for the product**
- The MVP team defines one tool per layer (communication, tasks, repository, automation, analytics) integrated with one another.
- Each sprint delivery is versioned in the repository and goes through review with a recorded approval.
- Sprint metrics visible on a dashboard.
- Justify the design with two measurable benefits (less time searching for documents, fewer version errors, faster approvals).

**Artifacts**
- Tool ecosystem diagram.
- Tool justification report.
- Simulation of the backlog → metrics flow.

## Application to the MVP
The course is about selecting and integrating collaboration tools and enterprise systems, not about building software; it applies to the MVP mainly in how the team is organized and, if the product is of the CRM/ERP/LMS/HRMS type or has approval flows, in its functional requirements. All of its content is general knowledge.
1. Justify each tool or dependency with the 5-criteria matrix and at least one measurable benefit.
2. Work with a prioritized backlog and sprints; launch a pilot with few users first, with training and a success metric.
3. A single source of truth per entity (customer, product, inventory): no duplicates and automatic propagation between modules.
4. Approval flows as form → approval → notification → record, modeled beforehand in BPMN with lanes per role.
5. Instrument KPIs with formula and target (churn = lost/initial, NPS = % promoters − % detractors, CSAT, resolution time).
6. Documents and deliverables with version control, group permissions and a change log with approval.
7. Asynchronous collaboration by default (comments, statuses, notifications) if users are in different time zones.
8. Validate any data migration with tests before go-live, and measure process time and errors before and after.
