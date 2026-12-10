# Day 5 Phase 1 speaker notes

## 201 · Enterprise360 AI

One customer order requires four departmental checks before a manager can commit to delivery.

Business analysis, solution architecture and a design-first engineering plan.

## 202 · From customer order to decision

The deck first explains why teams need a shared decision record, then describes how to build and test it.

Read the departmental recap, the business vision, the technical design and the evidence plan.

## 203 · Day 1 · SupplyChain IQ

The supply chain application estimates demand, flags replenishment, plans routes and detects unusual equipment readings.

For the Day 5 case, the relevant question is stock availability for the exact item. A forecast does not reserve stock.

## 204 · Day 2 · TalentMatch AI

The HR application supports résumé review, job drafting, onboarding and training needs analysis using synthetic records.

A workforce forecast informs planning. Readiness for a promised date requires a supervisor to confirm available people.

## 205 · Day 3 · Customer360 AI

The functional prototype demonstrates lead scoring, sentiment analysis, content generation and grounded support chat.

It uses synthetic file-based fixtures. Its health endpoint can report service availability. Order completeness needs separate evidence.

## 206 · Day 4 · FinGuard AI

The finance application demonstrates invoice, expense, contract and compliance review workflows.

The proposed Day 5 connection would read scoped budget and contract records. Budget approval and legal sign-off remain human decisions.

## 207 · Business Vision & Solution Strategy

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

## 218 · Solution Architecture & Engineering Strategy

For Architects, Engineers and Technical Stakeholders.

Design the smallest system that preserves evidence, makes decisions reviewable and tolerates missing services.

## 219 · Requirements and acceptance

Functional requirements cover cases, evidence, readiness checks and human decisions. Quality requirements cover traceability, validation and recoverability.

Each requirement has a planned test, for example a stale revision receives a conflict instead of a second decision.

Design source: Enterprise360_Technical_Architecture/14_traceability.png. The figure is a proposed view. The slide caption defines its intended use.

## 220 · Why a modular monolith?

A traditional monolith can couple UI, data and rules. A modular monolith separates responsibilities inside one deployable application. Microservices deploy those responsibilities independently.

One Day 5 process keeps local setup simple. Existing departmental apps remain independent systems reached via HTTP.

## 221 · Enterprise architecture

The enterprise view assigns an owner to sales, stock, staffing, finance and the final decision.

The hub coordinates across boundaries and retains its own evidence. Departmental applications continue serving their original workflows.

Design source: Enterprise360_Technical_Architecture/05_enterprise_architecture.png. The figure is a proposed view. The slide caption defines its intended use.

## 222 · System context

People enter or review a case in Enterprise360 AI. The hub requests available departmental records through read-only interfaces.

Local Ollama is an optional text-generation dependency. Missing services remain visible to the reviewer.

Design source: Enterprise360_Technical_Architecture/04_context.png. The figure is a proposed view. The slide caption defines its intended use.

## 223 · Solution architecture

The interface submits a case to the application layer. The case workflow obtains evidence, evaluates readiness and stores decision history.

Separate adapters isolate departmental schema changes from the case rules. The hub is one deployment.

Design source: Enterprise360_Technical_Architecture/06_solution_architecture.png. The figure is a proposed view. The slide caption defines its intended use.

## 224 · Application layers and responsibilities

Templates collect and show data. Routes validate HTTP requests. Use cases enforce workflow rules. Adapters and repositories handle external reads and local storage.

Putting rules in the use-case layer lets UI and API requests share the same checks.

Design source: Enterprise360_Technical_Architecture/21_application_layers.png. The figure is a proposed view. The slide caption defines its intended use.

## 225 · Technology choices

FastAPI validates web requests, Jinja renders HTML on the server, and SQLite stores the hub’s case records.

Loopback deployment and local storage suit the demo. Multi-user access, enterprise identity and high availability need separate design.

Design source: Enterprise360_Technical_Architecture/22_technology_decisions.png. The figure is a proposed view. The slide caption defines its intended use.

## 226 · Departmental web API contracts

A REST API is an HTTP interface for working with resources. Use existing read-only routes after verifying their response schemas.

Supply has GET /inventory. Sales and HR have GET /health only for readiness. Finance exposes GET /api/records. A health check supplies no gate data.

## 227 · Data movement and source status

A case revision triggers departmental reads. Store their source, time, hash and payload with the case, then evaluate each gate.

LIVE describes transport, FIXTURE describes an explicit example and UNAVAILABLE preserves an error. A live synthetic service still returns synthetic data.

Design source: Enterprise360_Technical_Architecture/07_data_flow.png. The figure is a proposed view. The slide caption defines its intended use.

## 228 · Entity–relationship diagram

A case owns many evidence, gate, review, decision and audit records. A revision distinguishes the facts and reviews used for one decision.

Primary keys identify rows. Foreign keys bind child records to a case. The accompanying SQL lists actual proposed fields and constraints.

Design source: Enterprise360_Technical_Architecture/16_erd.png. The figure is a proposed view. The slide caption defines its intended use.

## 229 · Physical database design

Proposed SQLite tables use TEXT identifiers and INTEGER sen for monetary amounts. A foreign key joins each linked record to its case.

A unique case-and-revision decision prevents duplicates. The decision and its audit event belong in one transaction.

## 230 · Sequence of a proposed assessment

The browser sends an assessment request. The hub reads departmental services, stores evidence, calculates readiness and sends the result back.

The manager then submits a separate decision request tied to that revision. A failed read leads to an unknown gate.

Design source: Enterprise360_Technical_Architecture/17_sequence.png. The figure is a proposed view. The slide caption defines its intended use.

## 231 · Patterns that isolate change

An Adapter converts departmental responses to hub facts. A Repository handles persistence. A Service owns the order workflow.

These boundaries let a test substitute a source failure while exercising real decision rules and SQLite transactions.

Design source: Enterprise360_Technical_Architecture/19_patterns.png. The figure is a proposed view. The slide caption defines its intended use.

## 232 · AI architecture and its boundary

Ollama may summarise recorded evidence. Pass only the needed synthetic facts and require evidence identifiers in the result.

Rules and reviewers decide. With sparse evidence or Ollama unavailable, the summary abstains or uses a labelled deterministic explanation.

Design source: Enterprise360_Technical_Architecture/08_ai_architecture.png. The figure is a proposed view. The slide caption defines its intended use.

## 233 · Automation and case state

Rules check the evidence and move an assessed case to review, blocked or ready. The final transition follows a manager decision.

Edits or a refreshed assessment require the readiness checks and reviews to be applied to the new revision.

Design source: Enterprise360_Technical_Architecture/12_state.png. The figure is a proposed view. The slide caption defines its intended use.

## 234 · Security and human governance

Keep the prototype on loopback and use read-only integrations. Avoid secrets, personal data and write access to departmental systems.

Demonstration actor labels describe the workflow. Production requires authenticated roles, managed credentials and permission testing.

Design source: Enterprise360_Technical_Architecture/10_security.png. The figure is a proposed view. The slide caption defines its intended use.

## 235 · Failure handling and recovery

If a source times out, returns invalid data or gives an old revision, record the error and show what cannot be assessed.

A reviewer can retry explicitly. Missing evidence remains unknown and approval stays blocked.

Design source: Enterprise360_Technical_Architecture/11_exception.png. The figure is a proposed view. The slide caption defines its intended use.

## 236 · Incremental engineering and toolchain

Deliver the case model, then adapters, then reviews and finally the evidence interface in small testable increments.

Use Visual Studio Code to inspect and run code, Codex to assist, Git for reviewed changes, and GitHub Actions for repeatable checks.

Design source: Enterprise360_Technical_Architecture/20_delivery_toolchain.png. The figure is a proposed view. The slide caption defines its intended use.

## 237 · Deployment and engineering risks

The proposed hub runs on 127.0.0.1:3105 with local SQLite. Departmental services run independently on their existing ports.

Port conflicts, changing source schemas and gaps in staffing evidence are expected risks. Verify reachability and test adverse cases.

Design source: Enterprise360_Technical_Architecture/09_deployment.png. The figure is a proposed view. The slide caption defines its intended use.

## 238 · Planned website · Executive dashboard

The dashboard is designed to show counts of stored cases, source health, open exceptions and simulated decisions.

Acceptance requires counts derived from persisted records and an explicit empty state. Phase 1 contains design evidence.

## 239 · Planned website · Create a case

Enter E360-001, GLV-101, quantity 100, order value MYR 12,000, estimated cost MYR 8,000, a delivery date and a fictional contract reference.

Acceptance requires validation for invalid quantities and a reload showing the same saved case. Inputs shown here are synthetic.

## 240 · Planned integration · Sales and stock

The hub plans to capture order facts in the case, check Customer360 service health and read the exact stock-keeping unit via SupplyChain IQ inventory.

Acceptance requires a real HTTP capture for stock and a clear distinction between Sales service health and sales order data.

## 241 · Planned integration · Staffing

TalentMatch health can indicate that the app is reachable. Case-level staffing readiness needs a separately recorded staffing count.

Test whether four available staff cover a requirement of three. Missing dated staffing evidence should leave the check unknown.

## 242 · Planned integration · Budget and contract

FinGuard exposes records for investigation. Phase 2 must verify the currency, period and field semantics before deriving a budget check.

In fixture mode, compare MYR 10,000 available with MYR 8,000 needed. Contract approval still requires explicit human review.

## 243 · Planned website · Review and decision

The manager would review the current revision, its five gates and the contract attestation before approving or rejecting.

Test stale revisions, missing review and repeated submits. A successful approval changes only the synthetic hub case.

## 244 · Planned website · Evidence and audit

Capture the source, retrieval time, revision and payload hash. A reviewer should be able to see which evidence supported a decision.

Verify after restart that the current case, prior evidence and recorded decision remain accessible.

## 245 · Planned testing · Success and failure

Test the ordinary approval path and failures for low stock, budget shortfall, no staffing, timeout and malformed input.

Keep mocked HTTP tests separate from tests against real departmental applications and browser interactions.

Design source: Enterprise360_Technical_Architecture/24_testing_strategy.png. The figure is a proposed view. The slide caption defines its intended use.

## 246 · Planned verification · Release evidence

Collect actual screenshots, request and response examples, database constraints and GitHub Actions outcomes after development.

Each increment needs demonstrable acceptance criteria and recorded results before release.

Design source: Enterprise360_Technical_Architecture/18_lifecycle.png. The figure is a proposed view. The slide caption defines its intended use.

## 247 · Engineering risks and open decisions

Case-level staffing data, financial field semantics, and adapter behaviour during outages are the main verification risks.

Resolve them with contract tests, explicit source labels and reviewer controls. Day 3 remains a prototype.

Design source: Enterprise360_Technical_Architecture/25_engineering_risks.png. The figure is a proposed view. The slide caption defines its intended use.

## 248 · Value and competencies demonstrated

The business analysis defines ownership and outcomes. The architecture defines boundaries and evidence. The engineering plan links rules, tests and deployment.

The design makes decision quality measurable through completeness, time to decision and evidence coverage. A pilot would establish any improvement.

## 249 · Roadmap from prototype to enterprise

First validate local integration and exception scenarios. Then consider authenticated roles, operational monitoring and production data controls.

A later pilot should assess performance and security before any enterprise system receives write access.

Design source: Enterprise360_Technical_Architecture/13_roadmap.png. The figure is a proposed view. The slide caption defines its intended use.

## 250 · A decision people can explain

Follow Sales → Supply Chain → Human Resources → Finance, Legal and Compliance → Enterprise Decision Management.

Enterprise360 AI proposes one place to see the facts, understand what is missing and record who made the simulated decision.
