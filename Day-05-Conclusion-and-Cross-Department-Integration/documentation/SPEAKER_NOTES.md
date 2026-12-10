# Enterprise360 AI final speaker notes

## 201 · Enterprise360 AI

One customer order. Four sources of evidence. One accountable decision.
Customer360 · Sales pipeline
SupplyChain IQ · Stock and fulfilment
TalentMatch AI · Workforce context
FinGuard AI · Budget and contract
Follow a fictional customer order through four departments to a management decision.

## 202 · How an order becomes a management decision

The presentation follows one order from its departmental handoffs to a reviewable management outcome.
Analyse · Find the information gaps
Design · Define the hub and its boundaries
Implement · Connect four read-only sources
Verify · Exercise decisions in Chrome and by API
Start with the business problem, see how the software connects the departments, then follow a verified order walkthrough.

## 203 · Can the warehouse supply the requested gloves?

Inventory is one of four operating decisions supported by this application.
Demand forecasting · Estimate units needed
Inventory · Read 120 GLV-101 gloves on hand
Route optimisation · Plan within capacity constraints
Predictive maintenance · Flag unusual equipment readings
SupplyChain IQ reports units recorded on hand. Managers use that figure to check fulfilment and inspect shortages.

## 204 · Who can staff the order?

Human Resources contributes workforce context while people confirm case-specific staffing.
Talent operations · Résumé review, job drafting and onboarding
Training · Identify development needs
Verified API · Operations headcount and approved leave
Readiness limit · No shift assignment was confirmed
TalentMatch reports workforce and leave context. A coordinator confirms the people assigned to this specific order.

## 205 · What do we know about the customer and sale?

A working AI prototype backed by synthetic file-based fixtures.
Four AI workflows · Lead scoring, sentiment, content generation and grounded support chat
Verified sales API · 12 accounts and 12 opportunities
Example · OP-201 was in Discovery
Boundary · The hub records the order itself
Customer360 supplies synthetic prospect and pipeline context. The operator records the actual demo order in Enterprise360.

## 206 · Can Finance fund the order?

Finance contributes a dated posted-expense budget balance.
Finance · Invoices, expenses and budgets
Legal · Contract review and findings
Compliance · Policies and exceptions
Verified API · MYR 12 available for December Operations
FinGuard reports the posted budget balance for the requested month. A reviewer separately clears the contract.

## 207 · Business Vision & Solution Strategy

For Business Leaders and Non-Technical Stakeholders
Follow the customer request across five decision owners.

## 208 · Why customer orders stall between departments

A promise made without current evidence can lead to rework and a revised delivery date.
Fragmented handoffs · Sales sends the order by email; teams return separate replies; the manager reconciles conflicting versions.
Shared case · One current revision; dated departmental evidence; visible blockers and named review owners.
Sales needs a reliable delivery commitment. When teams reply separately, missing facts and conflicting versions delay the decision.

## 209 · Who checks the order before management decides?

Each department supplies a fact. Management decides whether the full case may proceed.
OWNER · INPUT NEEDED · RESPONSIBILITY
Sales · Product, quantity, delivery date · Capture the request
Supply Chain · Item and recorded on-hand stock · Confirm fulfilment evidence
Human Resources · Case-specific staffing confirmation · Confirm assigned capacity
Finance / Legal · Budget period, cost and contract reference · Review financial and legal conditions
Management · Current case and all five readiness checks · Approve or reject the simulation
Each team owns a different fact about the order. Management decides after hearing from all five decision areas.

## 210 · The example order: 100 safety gloves

E360-001 is the scenario reference. Canonical E360-004 repeats the order as a live-source case.
100 · GLV-101 safety gloves
MYR 12,000 · Order revenue
MYR 8,000 · Estimated cost
Fixture only · 120 gloves; 4 of 3 staff; MYR 10,000 budget. Contract starts pending.
A fictional customer needs GLV-101 gloves. Revenue is MYR 12,000 and fulfilment costs MYR 8,000. The example below uses practice values.

## 211 · Before the hub: teams chase replies in separate inboxes

Manual handoffs make the manager reconstruct what each team knew when it replied.
Sales · Send order details · Chase missing information · Revise the promise
Supply and HR · Check stock separately · Wait for staffing reply · Send latest numbers
Finance and Legal · Check budget and contract · Request missing reference · Return decision conditions
Management · Collect replies · Resolve conflicts or wait · Decide when evidence aligns
The manager must piece together stock, staffing, budget and contract information before promising delivery.

## 212 · Which information gaps must the hub close?

Every improvement pairs a business issue with a visible change in the hub.
CURRENT GAP · ENTERPRISE360 RESPONSE · WHY IT MATTERS
Repeated entry · One shared case and version · Less reconciliation across teams
Unclear evidence age · Endpoint, timestamp and revision · Review current facts
Missing or inconsistent facts · PASS, FAIL or UNKNOWN per gate · Missing information stays visible
Lost approval context · Decision and audit stored together · The next reviewer can reconstruct the decision
The hub keeps one version of the order, identifies missing facts and records why management decided.

## 213 · Where each department contributes to the order

Four read-only business data connections returned real HTTP responses. The underlying records were synthetic.
Customer360 · Sales pipeline context
SupplyChain IQ · Stock by exact item
TalentMatch AI · Workforce aggregates
FinGuard AI · Monthly budget and contract context
The hub collects four read-only responses. Each department keeps its own records and the hub stores the evidence for this order.

## 214 · With the hub: gather evidence before deciding

Work moves from Sales through Supply, HR, Finance and Legal to Management. Failed or unknown gates hold approval.
Sales / Supply · Save a versioned order · Read exact item stock · Flag shortages
HR / Finance · Read workforce context · Compare budget with cost · Flag missing staffing or budget
Legal · Open the contract reference · Record human review · Return unresolved conditions
Management · Read all five gates · All pass? Approve simulation · Otherwise hold or reject with reason
The operator enters the order, checks supply and workforce, then sends the budget and contract to review. If a check fails, resolve it or reject.

## 215 · What needs to pass before approval?

All five must pass on the current revision. Unknown is a stop condition until resolved.
Sales order · Required order details saved
Stock · On-hand quantity covers demand
Staffing · Assigned count confirmed for case
Budget · Posted balance covers cost
Contract · Human review recorded
Five checks answer whether the company can meet the order. A failed or unconfirmed check prevents approval.

## 216 · Who provides advice, review and approval?

Evidence, business rules, AI advice and human authority occupy separate roles.
ROLE · CONTRIBUTION · AUTHORITY
Source departments · Dated records and context · Own source data
Business rules · Calculate five readiness gates · Block on FAIL or UNKNOWN
AI assistant · Suggest a cited next action · Read-only advice
Contract reviewer · Record the legal review outcome · Review only the current revision
Manager · Review all gates and log reason · Approve or reject the simulation
Source teams provide facts, the software checks them, the assistant suggests an action, and people record the decision.

## 217 · How to measure whether decisions improve

These are proposed indicators. The release measured integration and workflow behaviour.
Time · Intake to recorded decision
Completeness · Cases with all mandatory evidence
Rework · Cases reopened for missing facts
Traceability · Decisions with complete evidence and reason
In a future pilot, compare matched cases before and after using the hub. Fault checks completed in this release are separate from business benefits.

## 218 · Solution Architecture & Engineering Strategy

For Architects, Engineers and Technical Stakeholders
From business constraints to verified software boundaries.

## 219 · How business needs become testable software

The requirements matrix links acceptance evidence to the component that enforces it.
NEED · COMPONENT / SOURCE · VERIFICATION
Preserve context · Case service and repository.py · Restart retained the approval
Trust source facts · integrations.py / read-only adapters · Four actual HTTP data responses
Enforce readiness · domain.py and service.py · Missing staffing and budget blocked approval
Retain human authority · SQLite decisions + audit · Duplicate, stale revision and rollback tests
Trace four management needs to the code that supports them and the test that checks the behaviour.

## 220 · Why one application with separated responsibilities?

One local deployment with explicit code boundaries is enough for the verified use case.
Traditional monolith · ONE DEPLOYMENT · UI, rules and data tightly coupled; changes can affect unrelated code.
Modular monolith · ONE DEPLOYMENT · SELECTED · Routes, service, rules, adapters and storage separated in code; local calls.
Microservices · MULTIPLE DEPLOYMENTS · Independent services use remote calls; adds service identity and operational overhead.
One deployable hub keeps local setup simple. Its interface, case rules, connections and storage are separated in code for testing.

## 221 · How business duties map to the software

The hub owns case evidence and decisions. Departmental applications retain their source records.
Business · Sales, Supply, HR, Finance and Legal inform Management.
Application · Enterprise360 coordinates four independent departmental apps.
Data · Versioned cases, observations and audit in hub SQLite.
Technology · Loopback HTTP, browser, FastAPI, SQLite and local Ollama.
Business assigns duties, applications share facts, data records the decision and technology runs the workflow.

## 222 · Who interacts with the hub and what leaves it?

The operator and reviewer use a browser. The loopback hub reads source APIs and requests optional Ollama advice.
Operator / reviewer · Browser, case and decisions
Departmental apps · Four separate source systems
Ollama · Local advice at 11434
Hub storage · Independent case database
People use the browser. The hub reads departmental facts, stores the order evidence locally and optionally asks Ollama for advice.

## 223 · How the website turns an entered order into a decision

Browser requests enter a single FastAPI process. The workflow service delegates validated reads and transactions.
Presentation · HTML, CSS and JavaScript → FastAPI JSON endpoints.
Application and rules · Case service coordinates revisions, readiness checks and decisions.
Adapters and AI · Read-only departmental HTTP calls. Optional Ollama summarises evidence.
Persistence · SQLite stores observations, gates, reviews, decisions and audit history.
The browser sends the order to the server. The server checks facts and uses one local database to save the outcome.

## 224 · Where each application responsibility lives

Each layer has a distinct reason to change and can be verified separately.
LAYER · SOURCE · RESPONSIBILITY
Presentation / HTTP · static/workspace.js · main.py · Render workspace; validate API requests
Application · service.py · Coordinate create, assessment, review and decision
Domain · domain.py · Evaluate readiness and case state
Integration · integrations.py · Validate, normalise and label source replies
Persistence · repository.py · schema.sql · Manage constraints, transactions and snapshots
The browser collects inputs, the API validates them, application services coordinate checks, and the database preserves the result.

## 225 · Which tools run the website and why?

The stack was selected for a synthetic, local Windows demonstration.
TECHNOLOGY · PURPOSE / WHY · LIMIT
FastAPI + Uvicorn · Validate JSON and serve one local application · Production hosting and identity remain future work
HTML, CSS, JavaScript · Render the workspace without another build service · Browser needs the running hub
SQLite · Atomic local audit and decision storage · Single local database, limited write concurrency
Ollama + Qwen 2.5 3B · Local cited decision support · Fallback if missing or invalid
Chrome + unittest + GitHub Actions · Exercise interactions and regressions · Local evidence has a different scope from CI
A browser, Python server and local database are enough for this prototype. Tests verify the workflow and AI remains optional.

## 226 · What each departmental API returns

Each response supplies a bounded fact. Health responses alone do not establish business-data integration.
Customer360 · 3103 · /api/integrations/sales · 12 accounts, 12 opportunities. OP-201: Discovery. Context, not an order.
SupplyChain IQ · 8101 · /inventory?search=GLV-101 · GLV-101 stock: 120. Read-only snapshot, not a reservation.
TalentMatch AI · 3102 · /api/integrations/workforce?on=2026-12-18 · Operations headcount and leave aggregates. No shift confirmation.
FinGuard AI · 8104 · /api/records?period=2026-12 · Operations variance: 1,200 sen. Review still required for contracts.
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.
An API is a defined way for one application to ask another for data. Each reply answers a bounded question about this order.

## 227 · How an external fact becomes decision evidence

The hub validates and records every response with endpoint, time, hash and revision.
Four applications · HTTP facts or explicit errors
Adapters · Validate and normalise
Evidence store · SQLite records dated snapshots
Readiness rules · Evaluate five checks
Decision store · Save review and simulated outcome
The hub records where the fact came from, when it was read and which order revision it belongs to.

## 228 · How the database connects evidence to an order

A case can have zero or many records in each child table. The case foreign key points to exactly one case.
cases · PK case_id; revision; state
evidence · PK evidence_id; FK case_id; source
gates · PK gate_id; FK case_id; result
reviews · PK review_id; FK case_id; outcome
decisions · PK decision_id; FK case_id; outcome
audit_events · PK event_id; FK case_id; actor
Each order case can have several observations, checks, reviews, decisions and audit events. A case identifier ties them together.

## 229 · How the database keeps the decision consistent

Decision, case state and audit insert share one transaction. An injected audit failure rolled the writes back.
ENTITY / INDEX · IMPLEMENTED COLUMNS / KEY · CONTROL
cases · case_id TEXT; quantity INTEGER; order_sen INTEGER · Positive quantity; constrained state
evidence · case_id TEXT FK; revision INTEGER; payload_hash TEXT · Index evidence_case_revision
gates / reviews · case_id TEXT FK; revision INTEGER; result / outcome TEXT · Unique gate per case and revision; reviews revision index
decisions · idempotency_key TEXT; outcome TEXT; decided_at TEXT · Unique request key and case revision
audit_events · case_id TEXT FK; event_at TEXT; detail_json TEXT · Index audit_case_time
A database transaction saves the decision, case status and audit entry together. If any write fails, it rolls back the group.

## 230 · What happens when the operator clicks Assess or Decide?

The assessor verifies the submitted revision before committing an assessment. Approval follows a separate human request.
Browser · FastAPI / service · Source adapters · SQLite
1. POST assessment · Read requested revision · GET four data contracts · Read case
2. Receive gates · Normalise and evaluate · Return data / errors · Write new revision + evidence
3. POST human review · Verify revision and record outcome · No external write · Update contract gate
4. POST decision · 409 if blocked; otherwise commit · No external write · Write decision + state + audit
The browser sends a request, the hub records verified source facts, then a separate human decision request uses that revision.

## 231 · How the code handles different departmental replies

Three lightweight boundaries reduce behavioural changes when sources or screens change.
PROBLEM · PATTERN / LOCATION · BENEFIT
Departments return different schemas · Adapter · integrations.py · Normalises stock, budget and workforce context
Browser and API must share rules · Service Layer · service.py · Consistent approval and revision behaviour
Multi-step decision must be atomic · Repository · repository.py · One transaction records state, decision and audit
Adapters convert differing replies to usable facts, workflow services share approval rules and repositories manage saved records.

## 232 · How the assistant suggests a next action

Live Qwen 2.5 3B selected an allowed action and cited a stored evidence ID. The verified fallback remains available.
Stored observations · Facts, gate results and evidence IDs
Prompt construction · Bounded action options and JSON output
Qwen 2.5 3B · Selects a permitted action
Citation validator · Checks identifiers against stored evidence
Human review · Controls approvals and decisions
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.
The model reads the saved facts and selects an allowed action. The hub checks the citation and a human keeps decision authority.

## 233 · How edits and reassessment affect a decision

Reassessment creates a new evidence revision. Stale or duplicate decisions receive HTTP 409.
Draft · Create or edit case
Assessing · Fetch and evaluate
Needs review · Unknown / pending
Blocked · Any failed mandatory gate
Ready · All five pass
Approved · simulated · Human approval
Rejected · Human rejection
Each assessment creates a new version of the evidence. A reviewer must act on that version, and an older or repeated decision is refused.

## 234 · What the local security boundary protects

Loopback access and read-only source calls limit scope. Actor labels describe demonstration actions.
LOCAL BROWSER · Operator and reviewer enter fictional data.
HUB PROCESS · FastAPI validates inputs; checks revision and decision uniqueness.
LOCAL DATA / SERVICES · SQLite owns case records; source HTTP calls are read-only; Ollama can only advise.
FUTURE PRODUCTION · Authenticated roles, service credentials and audit monitoring.
The browser and services run on this Windows machine. Read-only connections protect source records. Authenticated production roles are future work.

## 235 · What the hub does when a source fails

The error tests used controlled timeouts and malformed responses. The live case demonstrated business blockers.
Timeout · Record source error
Malformed reply · Reject schema
Service unavailable · Show unavailable badge
Missing fact · Gate remains UNKNOWN
Reassess · Retry explicitly
Decision · Hold approval until all required checks pass
A missing response becomes an unavailable observation. A mandatory check stays unknown or failed, so management must reassess or reject.

## 236 · How the team built and tested the workflow

The project used an incremental engineering workflow. Pytest is a possible future runner; the actual automation used Python unittest.
Design · VS Code and Codex; requirements and diagrams
Implement · Python; schema, adapters and case service
Verify · unittest, Chrome and live HTTP checks
Release · Git, private GitHub and GitHub Actions
The work moved from business design and implementation to local browser evidence and GitHub checks. Python unittest ran the automated tests.

## 237 · Where the five applications run locally

All five websites returned HTTP 200. Four departmental business-data responses were verified over loopback HTTP.
SupplyChain IQ · 3100 web · 8101 API · SQLite
TalentMatch AI · 3102 web + API · SQLite
Customer360 AI · 3103 web + API · File-based fixtures
FinGuard AI · 3104 web · 8104 API · SQLite
Enterprise360 AI · 3105 web + API · SQLite
Ollama · 11434 local service · Qwen 2.5 3B
Evidence: documentation/FINAL_WEBSITE_VERIFICATION.md and evidence/final-verification.
The five websites and Ollama run independently on localhost. The hub uses four departmental data routes and its own case database.

## 238 · Start on Home and choose a business scenario

Enterprise360 brings four departmental sources into one order review for operations managers.
Start a business scenario · Choose a live order or a practice outcome from seven examples.
Command Centre · See the workload and open Case Management to resume a saved order.
Follow the left navigation · Workflow Tracker → AI Assistant → Approvals → Audit History.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 239 · Create the customer order before checking readiness

Select Successful simulated business approval in Business Scenarios. Start Scenario loads a fictional order.
Enter the example · GLV-101 safety gloves · 100 units.
Separate revenue and cost · MYR 12,000 customer value · MYR 8,000 fulfilment cost.
Save business case · The hub validates the inputs, assigns a reference and opens Workflow Tracker.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 240 · Check sales context and stock for the order

Select Assess readiness. In the live scenario, the hub reads real departmental interfaces using synthetic records.
Sales · Customer360 AI · 12 accounts and 12 opportunities. OP-201 is in Discovery. The order details are entered in the hub.
Stock · SupplyChain IQ · 120 GLV-101 gloves are on hand for the 100-unit request. Stock passes.
Read the badge · Live HTTP means the application replied. Practice data is separately labelled.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 241 · Can the company fulfil an order for 100 safety gloves?

The order is worth MYR 12,000 and costs MYR 8,000 to fulfil. Staffing, budget and contract must also be checked.
Staffing needs human confirmation · TalentMatch headcount and leave are context. No person had confirmed three staff for this case.
Finance shows a shortfall · MYR 12 is available against MYR 8,000 required. The shortfall is MYR 7,988.
Review contract terms · A human can record the contract review, but it cannot clear missing staff or budget.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 242 · Resolve a missing staffing check before approval

In the practice case, the initial assessment has stock and budget evidence but no confirmed staff for this order.
Read the checks · Pass is sufficient evidence. Fail is a shortfall. Unknown means a required fact is missing.
Confirm staffing · Select Edit case or confirm staffing and enter 4 after a human confirms the assignment.
Save changes and reassess · The case gets a new revision. Recheck stock, staffing and budget before review.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 243 · Ask the assistant what to do next

Open AI Assistant and select Summarise evidence. It uses the current order checks and names the supporting source.
Verified next action · Live Ollama advised asking Finance to reconcile the budget or revise the estimated cost.
Read the cited source · The recommendation referred to Finance, Legal and Compliance evidence.
Keep the human decision · The assistant cannot change records or approve. A labelled deterministic answer is used if Ollama is unavailable.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 244 · Complete contract review and simulated approval

Return to the separate practice order. With 120 gloves, four staff and MYR 10,000 available, contract review is the final check.
Record contract review · Enter a fictional reviewer, select Reviewed and cleared, give a reason and record the review.
Check that approval is available · Every required check must pass on this case revision.
Record a human decision · Enter the manager label and reason, then select Approve (simulation) and Record decision.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 245 · Read the final case report and audit trail

Audit History opens after a decision. The practice order shows an approved simulation and its recorded checks.
Review the outcome · The report shows Approved (simulation), the manager and the decision reason.
Check the chronology · Find creation, assessment, staffing confirmation, contract review and final decision.
Reopen it later · Both case decisions persisted after restart. No external order or payment was made.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 246 · Hold the live order when budget or staffing is unresolved

The live order could not proceed even though the stock check passed and a person reviewed the contract.
Approval stays disabled · Missing staffing and the MYR 7,988 shortfall still block approval.
Reassess before deciding · Retry after new evidence. The new revision needs its own review before any approval.
Reject with a reason if still blocked · The browser test recorded a rejection, budget and staffing reasons, and the audit timeline.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 247 · What the walkthrough and tests proved

The release was checked through real browser actions, real departmental responses and controlled failure tests.
Automated rules · 12 tests passed, including outage simulation, stale revisions, duplicate decisions and rollback · The website cannot bypass mandatory checks.
Real Chrome · 11 navigation destinations, 7 scenarios, fixture approval, live rejection, mobile-width check · A manager can follow the workflow without API tools.
Business-data APIs and AI · Four live departmental responses, live cited Ollama advice and fallback tests · The slides distinguish real transport from practice examples.
Review and restart · Two decisions returned after restart; loading now disables competing actions · Reviewers can recover the decision history and avoid acting while assessment is in flight.
Browser evidence and exact clicks: documentation/USABILITY_EVIDENCE.md and ENTERPRISE360_USER_GUIDE.md.

## 248 · What the project demonstrates across six roles

The same order connects stakeholder analysis, architecture and implemented controls.
ROLE · PROJECT EVIDENCE · OUTCOME
Business Analyst · Stakeholder map and readiness requirements · Clear ownership and decisions
Enterprise Architect · Five-application context and data ownership · Boundaries between systems
Solution Architect · Modular monolith, API adapters, SQLite design · Verifiable local deployment
Software Engineer · Python implementation, tests and regression automation · Working and reproducible hub
Automation Engineer · Assessment, revision, reviews and audit · Controlled simulated workflow
AI Engineer · Grounded Ollama actions and fallback · Cited advice within human oversight
The same order shows how stakeholder analysis, enterprise design, code, automation and grounded AI connect to inspectable evidence.

## 249 · What would change before production?

These changes are future work. Measure decision quality and operational risks before production deployment.
Secure · Authenticated roles, production service identity
Strengthen contracts · Case-specific shifts and durable sales interface
Operate · Monitoring, deployment runbooks and audit retention
Scale · Load tests, reliability targets and controlled rollout
A future pilot would add authenticated roles, stronger source contracts and deployment controls, then measure reliability and decision quality.

## 250 · One order. One reviewable decision.

Enterprise360 connected four departmental applications. A live case stayed blocked; a separate fixture passed human review and simulated approval.
Customer360 · Synthetic sales context
SupplyChain IQ · Actual HTTP stock data
TalentMatch AI · Workforce facts, staffing unconfirmed
FinGuard AI · Actual HTTP budget data
Four departments returned facts. A live case was held for budget and staffing, while a separate practice case passed human review.
