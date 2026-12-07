# Method: from the problem to an architecture that evolves

The architecture **is not given**. None of this method assumes SPA, Nginx, FastAPI, PostgreSQL, Docker or
microservices: each piece is chosen because the problem asks for it, and it says why (`porque`). The skill's example
(a distributor with Strangler Fig) teaches the **level of detail and the HTML principles**,
never which architecture to use.

## 1. Understand the problem (5 min)

1. **Problems** (3 to 6): each is a business sentence with its consequence ("changing a price
   stops dispatch"). They are numbered: the map marks them with badges and the timeline says when they
   open, advance and are resolved.
2. **Hard constraints:** deadline, "without stopping operations", regulation (GDPR, HIPAA, PCI), budget,
   team, legacy that cannot be touched, connectivity (sites without network, edge), volume and peaks.
3. **Quality attributes that decide** (2 or 3, not 10): availability, latency, consistency,
   scalability, security, cost, time-to-market, ease of change, operability, privacy.
   Each with the scenario that makes it matter ("at 7 a.m. 3,000 orders come in in 10 min"),
   taken from the case; if the case does not give the figure, it is not invented: say "morning peak".
4. **Actors and external systems:** who uses the system (roles) and what it integrates with (ERP, gateway,
   sensors, other equipment).

## 2. Choose the style (with variants)

**Real variants** are generated (subagents, `--variantes`, 3 by default), each with a
different style that could solve the case, and one is chosen with a criteria table. Catalog (not exhaustive):

| Style | When yes | When no |
|---|---|---|
| Modular monolith | Small team, still confusing domain, time-to-market | Parts with very different rates of change or scale |
| Microservices | Independent teams, parts that scale or change differently, deployment per service | Small team, no observability or mature CI/CD |
| Event-driven (pub-sub, event sourcing, CQRS) | Many consumers of a fact, temporal decoupling, auditing | Simple request-response flows, immediate strong consistency |
| Serverless / functions | Intermittent or peaky load, little state, pay per use | Long processes, strict cold latency, a lot of state |
| Strangler Fig over a legacy | Modernize without shutting down: facade + extraction by parts | Small system that can be replaced at once |
| Hexagonal / clean | Rich business rules that must survive the technology | CRUD without rules |
| Edge / IoT (fog) | Sites with poor connectivity, local latency, many devices | Everything centralized with a good network |
| Data platform (lakehouse, ETL/ELT, streaming) | Analytics, AI, many sources | Pure transactional |
| Mobile offline-first | Field users without a stable network | Desktop-only in an office |
| Multi-tenant SaaS | Many customers with isolation | A single customer |
| Mainframe / batch + APIs | Stable legacy core with new channels | Greenfield |

They can be **combined** (modular core + events + a couple of functions). The chosen variant and the
discarded ones appear in the "Estrategias" section with **why this one and not the others** (one line each).

## 3. Layers and components

- **Layers (zonas)** according to the chosen style, not a fixed template: e.g. "Channels · Edge · Domain ·
  Integration · Data · Platform · Operations", or "Devices · Gateway · Cloud · Analytics", or
  "Apps · Functions · Queues · Stores". Each layer has `detalle` (one line + short list).
- **Components (nodos):** one per clear responsibility. Each with `detalle` ("What it does": one line and
  a short list), `porque` (what problem it solves or what attribute it protects), correct type (`servicio`, `bd`,
  `cola`, `cliente`, `externo`, `dispositivo`…), and `legacy`, `existente`, `simulado` or `categoria` marks
  when they apply.
- **What can be simulated says SIMULADO**: every external system (gateway, ERP, a provider's POS, email and SMS,
  core banking, third-party APIs) and every physical device (sensors, readers, PLCs, POS, terminals) carries
  `"simulado": true`: that way it would be demonstrated without depending on it (mock or simulator). If it does not
  apply (Internet, the customer's browser), `"simulado": false` with its reason in `detalle`. The same for
  the equipment in the physical view that are devices or third-party services.
- **Links** with a short label of the real contract (`POST /pedidos`, `pedido_creado`, `gRPC`, `SQL`).
- **Boundaries:** the system, the solution, the externals, and those that explain something (Mobile app, Data
  platform). **Always two, in any architecture** (they are HTML principles, not technologies):
  - **Frontend** (title starting with "Frontend", e.g. "Frontend · app and plant screens"):
    surrounds what people use —web, mobile app, branch or plant screen, dashboard, kiosk, even
    an existing platform that changes its integration— and carries **all the flows** of the users with
    their alternatives and errors, the **screens** map, the **use cases** per actor and the **4 screen
    states**. If users have no screen (a batch process), the "frontend" is the interface
    with which it is operated or queried (dashboard, report, console).
  - **Backend** (title starting with "Backend"): surrounds what runs on the server side —API,
    services, functions, data processes— and carries the **endpoints or events** (route or topic, role, what it
    does, errors), the **sequence** of the main case and the **layers** (how a request travels).

## 4. Data: each store with its model, and its evolution

- **One global model** (all tables or collections) in the data layer and **one own model per
  store** (subset by areas or separate model): a relational database, a document one, a cache, a
  data lake, the legacy database.
- Each model states its **normal form** (`3FN`, `FNBC`, `1FN` in a document store with a reason,
  `sin verificar` when it is not documented) with a note that justifies it with real tables; a
  deliberate denormalization (read, CQRS, analytics) is stated as such.
- **Data over time** (`modelo_fases`): when a migration changes what lives in each
  store, each phase shows its model: tables that leave the legacy, new tables, schemas that
  expand and contract, a read projection that appears. Data migration patterns that are
  named only if they occur:
  - **expand/contract** (add a column or new table, write to both, migrate reads, remove the old one);
  - **outbox** and **CDC** (change data capture) to publish without double writes;
  - **dual write with reconciliation** (only with a process that compares and corrects);
  - **backfill** (historical load) and **parity verification**;
  - **anti-corruption layer** that translates the old model to the new one;
  - **database per service** (each datum with a single owner) and **read projections** (CQRS).
- Never two write owners of the same datum at the end; if there are in an intermediate phase, it is stated and
  marked as an open problem.

## 5. Flows

One per important use case (log in, the main action of each role, the operation that hurts the most today),
with its normal path and its **alternatives (amber) and errors (red)** taken from the interface's real
errors. Each step: what the user does, what happens in the system, endpoint or event, and the screen in its
state (loading, with data, empty, error). If there is a current system, its today's flow goes in its layer for
comparison.

## 6. Security, network and operation

- Controls **per layer** (not a separate section), each with its reference (`OWASP A01…A10`,
  defense in depth, segmentation, non-repudiation…) and status (`Diseñado` when it is not implemented).
- **Physical view always**: **each layer** carries its equipment and flips (⟲) to its physical network. On site:
  routers, switches, APs, firewalls, servers, terminals; in the cloud: VPC and subnets, load balancers,
  gateways (VPN, NAT, API), managed services; devices and remote sites (branches, plants) with
  their router or gateway. Also physical links with their medium, named network flows (those of the main use
  cases), VLSM and ACL. If the case does not give addresses or quantities, assumptions **marked
  as assumption** are used: the view is never omitted. A layer whose network you do not control (a third party, a SaaS) can
  carry `"sin_equipos": "<reason>"`; omitting the whole view requires `"sin_red_fisica": "<reason>"` in the map
  and a real reason (e.g. a library without its own deployment).
- **Container or operation** of each component when it contributes (image, port, healthcheck, scaling,
  function and its trigger, replicas).

## 7. Evolution by phases: thinking each part over time

Phases are the heart of the HTML. Before writing the map, fill the **part × phase matrix** in
`DISENO.md` (`—` does not exist · `+` appears · `~` changes · `×` is retired · `·` unchanged · `●` already exists today). It is a design tool: it does **not** go to the HTML as a table, it is translated into
`cambios`, `sub`, `migra`, `problemas` and `fases` of each part, which the detail shows as "Cómo cambia por fase":

| Part | Start | F1 | F2 | … | End |
|---|---|---|---|---|---|
| Facade | — | + | ~ (routes a % to prices) | … | · |

Rules:
- Labels `Start`, `F1`…`Fn`, `End`; titles "Fase N: <meta>". **Never "Ola"**, never months or dates
  that the case does not give.
- Each phase has **one goal** and changes few parts. First what enables (observability, facade,
  CI, starting data), then the lowest-risk and highest-pain pilot, at the end the most coupled.
- The order is set by **dependencies**: a part does not ship before what it depends on (A
  depends on B if A reads data that B writes).
- Each part that changes says **what changes** (`sub` per phase, `fases: {"F2": "…"}`), each migration is
  drawn (`migra`), each problem advances (`problemas` with status open, in progress, resolved) and each
  data model that changes has its `modelo_fases`.
- Agreements (SLA, OLA, contract, SLR) say in which phase they apply: `na` (not yet applicable), `med` (being
  measured: baseline) and `ok` (in force). Never "cumple la meta": nobody has measured it.
- A case without legacy also evolves: MVP → scale → regions, or pilot at one site → all sites.
- **Everything can change**, not only appear or disappear: the starting point can have other layers,
  other components and other boundaries than the end; a part can change its name, type, layer,
  technology, security controls or operation; a boundary can grow or shrink; a link
  can change protocol. All of that goes in `cambios` per phase (`fragmentos.md`), with its why in
  `fases`. The matrix in `DISENO.md` notes these changes in its cell ("~ moves to functions", "~ the
  system boundary includes the app").

## 8. Patterns

Only those the design has, with their roles (Strategy with its strategies, State with one class per
state, Circuit Breaker with its three states, Outbox with its table and its publisher). Each with a minimal
diagram (`cols` of boxes) and a sentence of why. If it only looks similar, use its real name.

## 9. Figures

No figure that the case does not give or that is not derived with a shown formula. Agreement goals yes (they are
design commitments), but marked as a goal. No KPI with invented per-phase values.
