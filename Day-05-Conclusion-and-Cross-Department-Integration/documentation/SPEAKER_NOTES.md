# Day 5 final speaker notes

## 201 · Enterprise360 AI

One customer order. Four sources of evidence. One accountable decision.
Customer360 · Sales pipeline
SupplyChain IQ · Stock and fulfilment
TalentMatch AI · Workforce context
FinGuard AI · Budget and contract

## 202 · From a business problem to a verified decision

The presentation follows one order from its departmental handoffs to a reviewable management outcome.
Analyse · Find the information gaps
Design · Define the hub and its boundaries
Implement · Connect four read-only sources
Verify · Exercise decisions in Chrome and by API

## 203 · Day 1 · SupplyChain IQ

Inventory is one of four operating decisions supported by this application.
Demand forecasting · Estimate units needed
Inventory · Read 120 GLV-101 gloves on hand
Route optimisation · Plan within capacity constraints
Predictive maintenance · Flag unusual equipment readings

## 204 · Day 2 · TalentMatch AI

Human Resources contributes workforce context while people confirm case-specific staffing.
Talent operations · Résumé review, job drafting and onboarding
Training · Identify development needs
Verified API · Operations headcount and approved leave
Readiness limit · No shift assignment was confirmed

## 205 · Day 3 · Customer360 AI

A working AI prototype backed by synthetic file-based fixtures.
Four AI workflows · Lead scoring, sentiment, content generation and grounded support chat
Verified sales API · 12 accounts and 12 opportunities
Example · OP-201 was in Discovery
Boundary · The hub records the order itself

## 206 · Day 4 · FinGuard AI

Finance contributes a dated posted-expense budget balance.
Finance · Invoices, expenses and budgets
Legal · Contract review and findings
Compliance · Policies and exceptions
Verified API · MYR 12 available for December Operations

## 207 · Business Vision & Solution Strategy

For Business Leaders and Non-Technical Stakeholders
Follow the customer request across five decision owners.

## 208 · Why orders stall between departments

A promise made without current evidence can lead to rework and a revised delivery date.
Fragmented handoffs · Sales sends the order by email; teams return separate replies; the manager reconciles conflicting versions.
Shared case · One current revision; dated departmental evidence; visible blockers and named review owners.

## 209 · Who owns the information and the decision?

Each department supplies a fact. Management decides whether the full case may proceed.
OWNER · INPUT NEEDED · RESPONSIBILITY
Sales · Product, quantity, delivery date · Capture the request
Supply Chain · Item and recorded on-hand stock · Confirm fulfilment evidence
Human Resources · Case-specific staffing confirmation · Confirm assigned capacity
Finance / Legal · Budget period, cost and contract reference · Review financial and legal conditions
Management · Current case and all five readiness checks · Approve or reject the simulation

## 210 · A 100-glove order tests the whole process

E360-001 is the scenario reference. Canonical E360-004 repeats the order as a live-source case.
100 · GLV-101 safety gloves
MYR 12,000 · Order revenue
MYR 8,000 · Estimated cost
Fixture only · 120 gloves; 4 of 3 staff; MYR 10,000 budget. Contract starts pending.

## 211 · AS-IS · An order travels through separate inboxes

Manual handoffs make the manager reconstruct what each team knew when it replied.
Sales · Send order details · Chase missing information · Revise the promise
Supply and HR · Check stock separately · Wait for staffing reply · Send latest numbers
Finance and Legal · Check budget and contract · Request missing reference · Return decision conditions
Management · Collect replies · Resolve conflicts or wait · Decide when evidence aligns

## 212 · From operating gaps to design requirements

Every improvement pairs a business issue with a visible change in the hub.
CURRENT GAP · ENTERPRISE360 RESPONSE · WHY IT MATTERS
Repeated entry · One shared case and version · Less reconciliation across teams
Unclear evidence age · Endpoint, timestamp and revision · Review current facts
Missing or inconsistent facts · PASS, FAIL or UNKNOWN per gate · Missing information stays visible
Lost approval context · Decision and audit stored together · The next reviewer can reconstruct the decision

## 213 · One hub, four independently running applications

Four read-only business data connections returned real HTTP responses. The underlying records were synthetic.
Customer360 · Sales pipeline context
SupplyChain IQ · Stock by exact item
TalentMatch AI · Workforce aggregates
FinGuard AI · Monthly budget and contract context

## 214 · TO-BE · Evidence first, decision second

Work moves from Sales through Supply, HR, Finance and Legal to Management. Failed or unknown gates hold approval.
Sales / Supply · Save a versioned order · Read exact item stock · Flag shortages
HR / Finance · Read workforce context · Compare budget with cost · Flag missing staffing or budget
Legal · Open the contract reference · Record human review · Return unresolved conditions
Management · Read all five gates · All pass? Approve simulation · Otherwise hold or reject with reason

## 215 · Five gates govern approval

All five must pass on the current revision. Unknown is a stop condition until resolved.
Sales order · Required order details saved
Stock · On-hand quantity covers demand
Staffing · Assigned count confirmed for case
Budget · Posted balance covers cost
Contract · Human review recorded

## 216 · Who can do what?

Evidence, business rules, AI advice and human authority occupy separate roles.
ROLE · CONTRIBUTION · AUTHORITY
Source departments · Dated records and context · Own source data
Business rules · Calculate five readiness gates · Block on FAIL or UNKNOWN
AI assistant · Suggest a cited next action · Read-only advice
Contract reviewer · Record the legal review outcome · Review only the current revision
Manager · Review all gates and log reason · Approve or reject the simulation

## 217 · Measure decision quality in a future pilot

These are proposed indicators. The release measured integration and workflow behaviour.
Time · Intake to recorded decision
Completeness · Cases with all mandatory evidence
Rework · Cases reopened for missing facts
Traceability · Decisions with complete evidence and reason

## 218 · Solution Architecture & Engineering Strategy

For Architects, Engineers and Technical Stakeholders
From business constraints to verified software boundaries.

## 219 · Trace each requirement to code and a test

The requirements matrix links acceptance evidence to the component that enforces it.
NEED · COMPONENT / SOURCE · VERIFICATION
Preserve context · Case service and repository.py · Restart retained the approval
Trust source facts · integrations.py / read-only adapters · Four actual HTTP data responses
Enforce readiness · domain.py and service.py · Missing staffing and budget blocked approval
Retain human authority · SQLite decisions + audit · Duplicate, stale revision and rollback tests

## 220 · Choose a modular monolith

One local deployment with explicit code boundaries is enough for the verified use case.
Traditional monolith · ONE DEPLOYMENT · UI, rules and data tightly coupled; changes can affect unrelated code.
Modular monolith · ONE DEPLOYMENT · SELECTED · Routes, service, rules, adapters and storage separated in code; local calls.
Microservices · MULTIPLE DEPLOYMENTS · Independent services use remote calls; adds service identity and operational overhead.

## 221 · Enterprise architecture connects four layers

The hub owns case evidence and decisions. Departmental applications retain their source records.
Business · Sales, Supply, HR, Finance and Legal inform Management.
Application · Enterprise360 coordinates four independent departmental apps.
Data · Versioned cases, observations and audit in hub SQLite.
Technology · Loopback HTTP, browser, FastAPI, SQLite and local Ollama.

## 222 · System context · Operator, sources and local AI

The operator and reviewer use a browser. The loopback hub reads source APIs and requests optional Ollama advice.
Operator / reviewer · Browser, case and decisions
Departmental apps · Four separate source systems
Ollama · Local advice at 11434
Hub storage · Independent case database

## 223 · Actual solution architecture

Browser requests enter a single FastAPI process. The workflow service delegates validated reads and transactions.
Presentation · HTML, CSS and JavaScript → FastAPI JSON endpoints.
Application and rules · Case service coordinates revisions, readiness checks and decisions.
Adapters and AI · Read-only departmental HTTP calls. Optional Ollama summarises evidence.
Persistence · SQLite stores observations, gates, reviews, decisions and audit history.

## 224 · Application layers map to real files

Each layer has a distinct reason to change and can be verified separately.
LAYER · SOURCE · RESPONSIBILITY
Presentation / HTTP · static/workspace.js · main.py · Render workspace; validate API requests
Application · service.py · Coordinate create, assessment, review and decision
Domain · domain.py · Evaluate readiness and case state
Integration · integrations.py · Validate, normalise and label source replies
Persistence · repository.py · schema.sql · Manage constraints, transactions and snapshots

## 225 · Technology stack and trade-offs

The stack was selected for a synthetic, local Windows demonstration.
TECHNOLOGY · PURPOSE / WHY · LIMIT
FastAPI + Uvicorn · Validate JSON and serve one local application · Production hosting and identity remain future work
HTML, CSS, JavaScript · Render the workspace without another build service · Browser needs the running hub
SQLite · Atomic local audit and decision storage · Single local database, limited write concurrency
Ollama + Qwen 2.5 3B · Local cited decision support · Fallback if missing or invalid
Chrome + unittest + GitHub Actions · Exercise interactions and regressions · Local evidence has a different scope from CI

## 226 · Four business-data contracts, verified over HTTP

Each response supplies a bounded fact. Health responses alone do not establish business-data integration.
Customer360 · 3103 · /api/integrations/sales · 12 accounts, 12 opportunities. OP-201: Discovery. Context, not an order.
SupplyChain IQ · 8101 · /inventory?search=GLV-101 · GLV-101 stock: 120. Read-only snapshot, not a reservation.
TalentMatch AI · 3102 · /api/integrations/workforce?on=2026-12-18 · Operations headcount and leave aggregates. No shift confirmation.
FinGuard AI · 8104 · /api/records?period=2026-12 · Operations variance: 1,200 sen. Review still required for contracts.
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 227 · Data flow · Source facts become decision evidence

The hub validates and records every response with endpoint, time, hash and revision.
Four applications · HTTP facts or explicit errors
Adapters · Validate and normalise
Evidence store · SQLite records dated snapshots
Readiness rules · Evaluate five checks
Decision store · Save review and simulated outcome

## 228 · Six tables, one case record

A case can have zero or many records in each child table. The case foreign key points to exactly one case.
cases · PK case_id; revision; state
evidence · PK evidence_id; FK case_id; source
gates · PK gate_id; FK case_id; result
reviews · PK review_id; FK case_id; outcome
decisions · PK decision_id; FK case_id; outcome
audit_events · PK event_id; FK case_id; actor

## 229 · Physical schema and transaction integrity

Decision, case state and audit insert share one transaction. An injected audit failure rolled the writes back.
ENTITY / INDEX · IMPLEMENTED COLUMNS / KEY · CONTROL
cases · case_id TEXT; quantity INTEGER; order_sen INTEGER · Positive quantity; constrained state
evidence · case_id TEXT FK; revision INTEGER; payload_hash TEXT · Index evidence_case_revision
gates / reviews · case_id TEXT FK; revision INTEGER; result / outcome TEXT · Unique gate per case and revision; reviews revision index
decisions · idempotency_key TEXT; outcome TEXT; decided_at TEXT · Unique request key and case revision
audit_events · case_id TEXT FK; event_at TEXT; detail_json TEXT · Index audit_case_time

## 230 · How assessment and decision calls interact

The assessor verifies the submitted revision before committing an assessment. Approval follows a separate human request.
Browser · FastAPI / service · Source adapters · SQLite
1. POST assessment · Read requested revision · GET four data contracts · Read case
2. Receive gates · Normalise and evaluate · Return data / errors · Write new revision + evidence
3. POST human review · Verify revision and record outcome · No external write · Update contract gate
4. POST decision · 409 if blocked; otherwise commit · No external write · Write decision + state + audit

## 231 · Design patterns address concrete risks

Three lightweight boundaries reduce behavioural changes when sources or screens change.
PROBLEM · PATTERN / LOCATION · BENEFIT
Departments return different schemas · Adapter · integrations.py · Normalises stock, budget and workforce context
Browser and API must share rules · Service Layer · service.py · Consistent approval and revision behaviour
Multi-step decision must be atomic · Repository · repository.py · One transaction records state, decision and audit

## 232 · Ollama explains the next action; people decide

Live Qwen 2.5 3B selected an allowed action and cited a stored evidence ID. The verified fallback remains available.
Stored observations · Facts, gate results and evidence IDs
Prompt construction · Bounded action options and JSON output
Qwen 2.5 3B · Selects a permitted action
Citation validator · Checks identifiers against stored evidence
Human review · Controls approvals and decisions
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 233 · A decision belongs to one case revision

Reassessment creates a new evidence revision. Stale or duplicate decisions receive HTTP 409.
Draft · Create or edit case
Assessing · Fetch and evaluate
Needs review · Unknown / pending
Blocked · Any failed mandatory gate
Ready · All five pass
Approved · simulated · Human approval
Rejected · Human rejection

## 234 · Trust boundaries for the local demonstration

Loopback access and read-only source calls limit scope. Actor labels describe demonstration actions.
LOCAL BROWSER · Operator and reviewer enter fictional data.
HUB PROCESS · FastAPI validates inputs; checks revision and decision uniqueness.
LOCAL DATA / SERVICES · SQLite owns case records; source HTTP calls are read-only; Ollama can only advise.
FUTURE PRODUCTION · Authenticated roles, service credentials and audit monitoring.

## 235 · Source failure stays visible and stops unsafe approval

The error tests used controlled timeouts and malformed responses. The live case demonstrated business blockers.
Timeout · Record source error
Malformed reply · Reject schema
Service unavailable · Show unavailable badge
Missing fact · Gate remains UNKNOWN
Reassess · Retry explicitly
Decision · Hold approval until all required checks pass

## 236 · Build, verify and release in increments

The project used an incremental engineering workflow. Pytest is a possible future runner; the actual automation used Python unittest.
Design · VS Code and Codex; requirements and diagrams
Implement · Python; schema, adapters and case service
Verify · unittest, Chrome and live HTTP checks
Release · Git, private GitHub and GitHub Actions

## 237 · Verified deployment on one Windows host

All five websites returned HTTP 200. Four departmental business-data responses were verified over loopback HTTP.
SupplyChain IQ · 3100 web · 8101 API · SQLite
TalentMatch AI · 3102 web + API · SQLite
Customer360 AI · 3103 web + API · File-based fixtures
FinGuard AI · 3104 web · 8104 API · SQLite
Enterprise360 AI · 3105 web + API · SQLite
Ollama · 11434 local service · Qwen 2.5 3B
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 238 · The command centre shows what needs action

Dashboard counts come from stored cases. Select a case to inspect readiness and source status.
Case counts · Separate approved, blocked and draft cases
Case navigation · Open the current revision
Readiness · See PASS, FAIL and UNKNOWN
Integration centre · Check reachability; open the case for data observations
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 239 · Create the case before collecting evidence

The form records the order facts. Saving creates a draft and the assessment reads the selected sources.
Isolated fixture form · E360-003 enters the original GLV-101 order scenario
Selectable inputs · 100 units · MYR 12,000 revenue · MYR 8,000 cost
Required facts · Delivery date, contract reference and staffing requirement
Validation · Invalid quantities rejected; draft remains versioned
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 240 · Four sources returned real HTTP data

LIVE refers to transport. All four underlying applications contain synthetic data.
LIVE · Actual departmental response stored
FIXTURE · Operator selected a synthetic scenario
UNAVAILABLE · Request failed or response was rejected
Practical result · All four current adapters returned business context
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 241 · Canonical live E360-004 remained blocked

Successful retrieval gave enough evidence to identify the blockers.
Order and stock · PASS · 120 on hand for 100 units
Staffing · UNKNOWN · no confirmed assignment
Budget · FAIL · MYR 12 versus MYR 8,000
Contract · UNKNOWN before review; review cannot override other gates
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.
Canonical screenshot: evidence/panel/canonical-live-case.png. Isolated HTTP test used the E360-001 identifier.

## 242 · MYR 12 remains against an MYR 8,000 cost

December 2026 Operations figures came from the FinGuard posted-expense ledger.
58,389.65 · Allocation · MYR
58,377.65 · Posted expenses · MYR
12 · Available balance · MYR
8,000 · Estimated cost · MYR
7,988 · Shortfall · MYR
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 243 · A separate fixture can pass human approval

The canonical approved walkthrough is E360-001. This browser evidence is isolated fixture E360-003.
Fixture inputs · 120 gloves; four staff; MYR 10,000 available
Contract step · Human reviewer records a reason
Decision step · Manager approves the current revision
Outcome · APPROVED_SIMULATED; no external transaction
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.
The canonical approved fixture uses E360-001. Isolated browser approval used E360-003.

## 244 · The audit retained the decision after restart

The case history records events, actors, revision and the reason for the decision.
Created · Draft order entered
Assessed · Evidence stored on a new revision
Contract reviewed · Fictional reviewer recorded a reason
Approved simulated · Decision retained after server restart
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 245 · Test outcomes and skipped optional checks

Counts are actual test results. They describe execution outcomes rather than coverage percentages.
Enterprise360 · 10 · 0 · Approvals, validation, rollback and source failures
TalentMatch · 4 · 1 · Regression passed; optional live-model test skipped
Customer360 · 3 · 1 · Regression passed; optional live-model test skipped
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 246 · Five ways the release was verified

Each verification method answers a different question about the implementation.
METHOD · ACTUAL RESULT · WHAT IT ESTABLISHES
Real HTTP · Four departmental business responses · Adapters can retrieve and consume current synthetic records
Real Chrome · Create, assess, review, approve and view audit · A person can complete the fixture workflow
Live Ollama · Qwen returned allowed action and citation · Local model can advise from recorded facts
Deterministic fallback · Recorded evidence IDs and unresolved gates · UI stays useful without inference
Controlled fault tests · Timeout and malformed reply blocked approval · Failures stay visible without altering facts
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 247 · Engineering challenges and their resolution

The work added two small read-only routes and preserved the existing departmental applications.
ISSUE · RESOLUTION / VERIFIED EVIDENCE · BOUNDARY
Missing Day 2 and Day 3 data routes · Added workforce and sales endpoints; both returned HTTP data · Aggregates and fixtures only
Staffing versus aggregate context · Keep staffing UNKNOWN until case-specific confirmation · No shift scheduling feed
Pipeline versus order evidence · Retain prototype metrics; validate order inside the hub · No transactional CRM feed
Monetary semantics · Validate integer sen and subtract posted expenses · Balance excludes future commitments
Offline dependency constraints · Reused cached Jinja and multipart with installed Python · Pinned dependencies remain in source
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.

## 248 · Six professional competencies with evidence

The same order connects stakeholder analysis, architecture and implemented controls.
ROLE · PROJECT EVIDENCE · OUTCOME
Business Analyst · Stakeholder map and readiness requirements · Clear ownership and decisions
Enterprise Architect · Five-application context and data ownership · Boundaries between systems
Solution Architect · Modular monolith, API adapters, SQLite design · Verifiable local deployment
Software Engineer · Python implementation, tests and regression automation · Working and reproducible hub
Automation Engineer · Assessment, revision, reviews and audit · Controlled simulated workflow
AI Engineer · Grounded Ollama actions and fallback · Cited advice within human oversight

## 249 · Future roadmap · From demo to managed rollout

These changes are future work. Measure decision quality and operational risks before production deployment.
Secure · Authenticated roles, production service identity
Strengthen contracts · Case-specific shifts and durable sales interface
Operate · Monitoring, deployment runbooks and audit retention
Scale · Load tests, reliability targets and controlled rollout

## 250 · One evidence trail, one accountable decision

Enterprise360 connected four departmental applications. A live case stayed blocked; a separate fixture passed human review and simulated approval.
Customer360 · Synthetic sales context
SupplyChain IQ · Actual HTTP stock data
TalentMatch AI · Workforce facts, staffing unconfirmed
FinGuard AI · Actual HTTP budget data
