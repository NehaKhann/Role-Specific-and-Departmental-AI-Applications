# Day 5 Phase 2 speaker notes

## 201 - Enterprise360 AI

One customer order requires four departmental checks before a manager can commit to delivery.

Business analysis, solution architecture and a design-first engineering plan.

## 202 · From customer order to decision

The deck first explains why teams need a shared decision record, then describes how to build and test it.

Read the departmental recap, the business vision, the technical design and the evidence plan.

## 203 · Day 1 · SupplyChain IQ

Demand, inventory, routing and maintenance share one operating workspace.

The Day 5 adapter used the inventory API to verify 120 GLV-101 units on hand. A read does not reserve those units.

## 204 · Day 2 · TalentMatch AI

The HR application supports hiring, onboarding and training with synthetic records.

Day 5 treats HR health as reachability. Staffing readiness requires a confirmed case-specific count.

## 205 · Day 3 · Customer360 AI

This working AI prototype covers lead scoring, sentiment, content generation and support chat.

The records are file-based fixtures. Day 5 validates the order entered in its own case and does not claim a transactional CRM connection.

## 206 · Day 4 · FinGuard AI

The finance and compliance workspace supports invoices, budgets and contract review.

Day 5 reads the posted budget balance. Legal clearance still requires human review.

## 207 - Business Vision & Solution Strategy

For Business Leaders and Non-Technical Stakeholders.

Follow one customer order through sales, operations, staffing, finance and management.

## 208 · The cost of an unsupported promise

Sales may promise a date while stock, staffing or contract conditions are still unresolved.

Operations then reworks the plan, finance revisits costs, and the customer may receive a revised promise.

Design source: Enterprise360_Business_Vision/00_business_problem.png. The figure is a proposed view. The slide caption defines its intended use.

## 209 · Who owns each decision?

Sales owns the order details. Supply Chain verifies stock. Human Resources confirms staffing. Finance checks budget and Legal reviews the contract.

The manager receives the evidence and decides whether the simulated order can proceed.

Design source: Enterprise360_Business_Vision/01_business_capability.png. The figure is a proposed view. The slide caption defines its intended use.

## 210 · One realistic customer order

E360-001 asks for 100 GLV-101 safety gloves with MYR 12,000 revenue and MYR 8,000 estimated cost.

The example uses 120 units in stock, four people available for three places and MYR 10,000 available budget. The contract starts pending.

Design source: Enterprise360_Business_Vision/05_order_scenario.png. The figure is a proposed view. The slide caption defines its intended use.

## 211 · AS-IS · How teams work today

Sales emails an order summary and asks each team for a separate response. The manager assembles the replies before deciding.

A changed quantity can make earlier replies obsolete. The email thread may hide which version the manager approved.

Design source: Enterprise360_Business_Vision/02_as_is.png. The figure is a proposed view. The slide caption defines its intended use.

## 212 · Gap analysis · Why handoffs fail

A loose handoff leaves no common view of the order version, reviewer, facts or approval reason.

A shared case must show missing evidence explicitly and retain the reason for any hold or rejection.

Design source: Enterprise360_Business_Vision/04_gap_analysis.png. The figure is a proposed view. The slide caption defines its intended use.

## 213 · A central administration hub

Enterprise360 AI would give the manager one place to see the order, departmental evidence, readiness checks and decision history.

Sales, Supply Chain, HR and Finance retain ownership of their records. The hub owns the cross-department case.

Design source: Enterprise360_Business_Vision/07_central_admin_hub.png. The figure is a proposed view. The slide caption defines its intended use.

## 214 · TO-BE · The proposed business process

Sales records the request. Supply checks stock, HR confirms staffing, and Finance and Legal review budget and contract.

The manager approves or rejects the current case revision. Changes require a new readiness review.

Design source: Enterprise360_Business_Vision/03_to_be.png. The figure is a proposed view. The slide caption defines its intended use.

## 215 · What a manager needs to decide

The case must show complete order details, sufficient stock, staffing coverage, available budget and a recorded contract review.

A failed or unknown check stops approval. Rejection records the reason and keeps the evidence available.

## 216 · Human responsibility at the approval point

A designated reviewer attests to the contract and a manager confirms or rejects the current case revision.

The proposed simulated approval records the decision and reason. It cannot execute an order, payment or contract.

Design source: Enterprise360_Business_Vision/15_governance.png. The figure is a proposed view. The slide caption defines its intended use.

## 217 · How to measure business value

Compare time from intake to decision, missing evidence, reopened cases and the share of decisions with a complete audit trail.

Use equivalent case types and the same definitions before and after a pilot. These are proposed measures.

Design source: Enterprise360_Business_Vision/06_value_measurement.png. The figure is a proposed view. The slide caption defines its intended use.

## 218 - Solution Architecture & Engineering Strategy

For Architects, Engineers and Technical Stakeholders.

Design the smallest system that preserves evidence, makes decisions reviewable and tolerates missing services.

## 219 · Requirements and acceptance

Functional requirements cover cases, evidence, readiness checks and human decisions. Quality requirements cover traceability, validation and recoverability.

Each requirement has a planned test, for example a stale revision receives a conflict instead of a second decision.

Design source: Enterprise360_Technical_Architecture/14_traceability.png. The figure is a proposed view. The slide caption defines its intended use.

## 220 · Why a modular monolith?

One coupled deployable application keeps deployment simple but can tangle UI, domain rules and integrations.

Enterprise360 separates routes, services, adapters and storage inside one process. Independently deployed microservices would add network and operational overhead.

## 221 · Enterprise architecture

The hub owns case evidence and decisions. Each department remains the source of its own records.

Supply and Finance returned business data via HTTP. Sales and HR remain health-only adapters and were unavailable in the recorded live case.
The supplied design view remains a reference. The editable text describes verified behavior.

## 222 · System context

A local operator opens the command centre and provides synthetic order facts. The hub queries departmental sources via HTTP.

Contract reviewers and managers record decisions against the current revision. Optional Ollama can advise from stored case evidence.
The supplied design view remains a reference. The editable text describes verified behavior.

## 223 · Solution architecture

The browser calls FastAPI. The service coordinates case revisions and analysis over SQLite and read-only source adapters.

This modular monolith binds to loopback in the verified setup. Departmental apps run separately and keep their own storage.
The supplied design view remains a reference. The editable text describes verified behavior.

## 224 · Application layers and responsibilities

The browser renders the command centre using HTML, CSS and JavaScript. FastAPI validates its JSON requests.

service.py coordinates revisions and approvals. domain.py evaluates gates. integrations.py reads sources. repository.py owns transactions.

## 225 · Technology choices

FastAPI validates input, the browser renders the workspace, and SQLite stores cases and audits.

Native browser rendering uses no template-engine dependency. Local SQLite supports atomic decisions and keeps demo deployment simple.

## 226 · Verified departmental API contracts

GET 127.0.0.1:8101/inventory?search=GLV-101 → matching inventory row with stock 120.

GET 127.0.0.1:8104/api/records?period=2026-12 → Operations amount 5,838,965 sen; actual expense 5,837,765 sen; variance 1,200 sen.

## 227 · Evidence flow and source status

Each assessment stores an endpoint, timestamp, mode, normalised payload and SHA-256 payload hash.

LIVE describes HTTP retrieval. FIXTURE denotes a selected synthetic scenario. UNAVAILABLE preserves the failure and any missing facts remain unknown.
The supplied design view remains a reference. The editable text describes verified behavior.

## 228 · Entity–relationship diagram

SQLite stores each case and its evidence snapshots, gates, reviews, decisions and audit events.

Each child has a case foreign key. Revision identifies the assessment. The deployed SQL is application/schema.sql.
The supplied design view remains a reference. The editable text describes verified behavior.

## 229 · Physical schema and transactions

All six tables store text IDs. Quantities and monetary amounts use integers. SQLite enforces positive counts and decision uniqueness.

The decision, state change and audit insert share an immediate transaction. An injected audit failure rolled back the earlier changes.

## 230 · Sequence of an assessment

The browser posts the current case revision. The hub collects observations, confirms that the revision has not changed, and records a new assessment.

A separate request records the human contract review. Approval checks this same revision and refuses repeated decisions.
The supplied design view remains a reference. The editable text describes verified behavior.

## 231 · Patterns in the source code

The source adapter transforms inventory and budget replies. The repository handles transactions and snapshot queries.

The service layer applies the same decisions for a browser action and a direct API call. Mocked HTTP exceptions exercise real domain rules.
The supplied design view remains a reference. The editable text describes verified behavior.

## 232 · AI architecture and verified fallback

The assistant lists unresolved readiness checks and cites stored evidence. The verified run returned a labelled deterministic summary.

Optional Ollama can select a bounded review action and cite known evidence IDs. It cannot modify facts, gates or decisions.
The supplied design view remains a reference. The editable text describes verified behavior.

## 233 · Automation and case state

A case starts as a draft. Assessment produces needs review, blocked or ready. Human decisions record an approval or rejection.

Editing or reassessment creates a new revision. The confirmed workflow rejected a stale decision request.
The supplied design view remains a reference. The editable text describes verified behavior.

## 234 · Security and human governance

Tests ran on loopback with synthetic records. Departmental exchanges were read-only and actor labels were fictional.

A production rollout would require authenticated roles, protected service identities and authorisation checks for reviewers.
The supplied design view remains a reference. The editable text describes verified behavior.

## 235 · Failure handling and recovery

Source timeout or malformed JSON is recorded as unavailable. Missing evidence remains unknown and prevents approval.

Explicit reassessment retries the sources. Automated tests verified timeout, malformed response and duplicate decisions.
The supplied design view remains a reference. The editable text describes verified behavior.

## 236 · Five engineering increments

Built the schema, adapters, case service, browser workspace and evidence checks in that order. Git tracks the design and release.

Used local Python and Chrome for verification. VS Code and Codex supported development. GitHub Actions is a separate remote check.

## 237 · Verified local deployment

Enterprise360 served on 127.0.0.1:3105. Its SQLite database persisted after stopping and starting the API process.

Verified business sources were SupplyChain IQ on 8101 and FinGuard on 8104. Sales 3103 and HR 3102 were unavailable during the live case.

## 238 · Executive command centre

Counts are calculated from cases stored in SQLite. The test session contained a blocked live case and an approved fixture case.

Open a case to inspect its revision and business evidence.

## 239 · Readiness checks for E360-001

Enter GLV-101, 100 units, MYR 12,000 revenue and MYR 8,000 cost. Select the baseline fixture.

The approved fixture used 120 units, four people and MYR 10,000. Initially the contract had no recorded approval.

## 240 · Live supply and finance evidence

The live case retrieved 120 units for GLV-101 and December Operations budget evidence from FinGuard.

Sales and HR requests were unavailable. The evidence badges report HTTP transport separately from the synthetic data.

## 241 · When evidence stops an order

Live stock passed. Staffing remained unknown. Budget failed because MYR 12 was available against MYR 8,000 required.

The overall case remained blocked. A missing staffing count cannot be filled in from a workforce forecast.

## 242 · Why available budget matters

FinGuard reported an Operations allocation of MYR 58,389.65 and posted expenses of MYR 58,377.65 for December 2026.

The MYR 12 variance is a posted-expense balance. It does not represent cash, revenue, a reservation or a payment approval.

## 243 · Human review and management approval

Chrome exercised the fixture flow from creation through contract review to simulated approval.

The API refused approval while the contract was pending and refused a second decision on the same revision.

## 244 · Persistent audit history

After restarting the Enterprise360 server, the fixture case was still approved with one recorded decision.

The audit records the case revision, action, actor and reason. No external transaction was executed.

## 245 · Automated tests

Ten cases passed, covering success, rejection, low stock, budget shortfall, missing staffing, validation and stale updates.

Additional assertions verified duplicate handling, rollback, foreign keys, simulated side effects, timeout and malformed response.

## 246 · Actual verification vs test simulation

Two business-data connections were verified over real HTTP and the successful fixture workflow ran in Chrome.

Timeout and malformed response use controlled mocks. The AI release check verified deterministic fallback. Live Ollama remains unverified.

## 247 · Challenges resolved during integration

The Sales and HR health contracts were unsuitable for order or staffing data. Their adapters report reachability only.

FinGuard returns integer sen for monthly budget and expenses. The adapter verifies allocation minus posted expenses equals variance.

## 248 · Business value and engineering competencies

The manager can inspect evidence, stop a decision, record review and reopen the persisted history.

Business analysis defined ownership. Architecture bounded data flows. Engineering connected systems and tested the decision rules. Business improvements remain unmeasured.

## 249 · Roadmap from verified prototype

Next validate authenticated reviewers, wider source coverage and production security. Evaluate cycle time and incomplete decisions in a pilot.

A staffing feed would require case-specific capacity data. A sales feed would require a durable order interface.
The supplied design view remains a reference. The editable text describes verified behavior.

## 250 · A decision people can explain

Sales → Supply Chain → Human Resources → Finance, Legal and Compliance → Enterprise Decision Management.

Enterprise360 connected stock and budget evidence and verified a simulated decision with a persistent audit.
