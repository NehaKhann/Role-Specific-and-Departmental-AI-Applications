# SupplyChain IQ presenter notes

## 1. Industrial Intelligence — From Operations to Autonomous Decisions

Main point — Supply Chain, Warehouse & Logistics — Applying AI to Transform Operations

Discussion — Open with the glove stock decision: a planner needs to know whether to act today. Define autonomy as bounded handling of routine signals, with explicit authority for commitments.

Panel cue — Start by naming the three strands. Say which evidence comes from the app and which tool results are still to be supplied.

Panel Q&A — How autonomous is the concept? Forecasts and drafts can run automatically, while procurement approval stays with an authorised person.

Transition — Next, introduce Business Context — Why Supply Chain Efficiency Matters.

## 2. Business Context — Why Supply Chain Efficiency Matters

Main point — Service, working capital and operational capacity compete for the same resources.

Discussion — Use gloves to explain why excess stock can coexist with stockouts at a different site. Compare choices at SKU-site level and review customer service and inventory together.

Panel cue — Ask whether the panel would carry more gloves or accept a longer lead time. Return to the service and capital trade-off.

Panel Q&A — What is the first business outcome? Lower avoidable shortage exposure at comparable inventory investment.

Transition — Next, introduce End-to-End Supply Chain.

## 3. End-to-End Supply Chain

Main point — Each handoff creates a record the next team can use.

Discussion — Walk an order line from supplier confirmation to proof of delivery. Link PO line, receipt, lot, pick and shipment event with stable identifiers and event timestamps.

Panel cue — Follow one purchase order and identify where the next team can check the last handoff.

Panel Q&A — Where do returns fit? Add a reverse flow and reconcile condition before returning stock to availability.

Transition — Next, introduce Where Operations Break Down.

## 4. Where Operations Break Down

Main point — Exceptions become expensive when teams discover them after the action window closes.

Discussion — Describe how a missing scan and a late supplier confirmation can produce the same dashboard symptom. Assign ownership and record freshness before escalating.

Panel cue — Ask the panel what evidence distinguishes a missing receiving scan from a genuinely delayed supplier.

Panel Q&A — Can AI fix missing records? A reconciliation workflow and explicit missing-data state are required.

Transition — Next, introduce Cost of Poor Operational Decisions.

## 5. Cost of Poor Operational Decisions

Main point — Compare the cost of intervention with the cost of waiting.

Discussion — Illustrate a cost ledger per incident: avoid double-counting a lost sale and a backorder for the same unit. Label assumptions and keep customer impact visible.

Panel cue — Use a single missed order and separate rush freight from delayed revenue and additional stock.

Panel Q&A — How would you quantify impact? Compare like periods and capture expediting, holding and downtime costs separately.

Transition — Next, introduce AI Opportunity Map.

## 6. AI Opportunity Map

Main point — Choose the method by the decision and the evidence available.

Discussion — Map all seven topics to operational decisions. Warehouse analysis may only need SQL, while routing uses an optimisation solver and the assistant uses a language model.

Panel cue — Point to the technique that changes each decision. Item availability also needs conventional analytics.

Panel Q&A — Why use multiple techniques? Their outputs, failure modes and validation methods differ.

Transition — Next, introduce From Reactive to Predictive Operations.

## 7. From Reactive to Predictive Operations

Main point — Use earlier signals to give the decision owner time to respond.

Discussion — Contrast a phone call after a shelf empties with a lead-time shortage alert. Review the alert queue daily and record whether a shortage actually followed.

Panel cue — Compare an alert arriving with enough lead time and the same alert arriving after the shelf is empty.

Panel Q&A — How do you avoid alert fatigue? Track precision and snooze or group repeated alerts by SKU-site.

Transition — Next, introduce Not All AI Is the Same.

## 8. Not All AI Is the Same

Main point — Matching the tool to the task makes the output testable.

Discussion — Ask the panel to classify a reorder approval. The recommendation uses inventory policy and may consume an ML forecast, while notifying and waiting are workflow automation.

Panel cue — Use a forecast, a feasible route, a SQL summary and a workflow notification to anchor the vocabulary.

Panel Q&A — Does a rule count as ML? A deterministic threshold executes policy and can be tested without training.

Transition — Next, introduce Generative AI in Supply Chains.

## 9. Generative AI in Supply Chains

Main point — An assistant explains records the operator is authorised to see.

Discussion — Ask why gloves are flagged. The app supplies SKU/site, as-of timestamp, forecast version and policy fields. Require explicit missing-data responses and validate returned record references.

Panel cue — Use a dated glove record as context. An independent Ollama capture will replace the explanatory exhibit when verified.

Panel Q&A — Why not ask the model to calculate stock? The application computes authoritative quantities deterministically.

Transition — Next, introduce Predictive Machine Learning.

## 10. Predictive Machine Learning

Main point — A trained model estimates a future quantity or event from available features.

Discussion — Explain the difference between a label and a feature. A failure flag after the prediction cutoff is a label and cannot become an input feature.

Panel cue — Show features before the cutoff and labels after it. The independent notebook can show exactly where those windows fall.

Panel Q&A — What if labels are rare? Use the appropriate metrics and retain an anomaly or rule baseline.

Transition — Next, introduce Optimisation Algorithms.

## 11. Optimisation Algorithms

Main point — The solver searches for a plan that respects constraints and improves a defined objective.

Discussion — Describe objective trade-offs such as mileage versus unserved stops. Set a solve time limit and report feasibility and any skipped stops.

Panel cue — Name a hard constraint before describing the objective. A shorter route outside the shift is infeasible.

Panel Q&A — Can you guarantee global optimality? A feasible incumbent within a time limit is the practical target.

Transition — Next, introduce Intelligent Workflow Automation.

## 12. Intelligent Workflow Automation

Main point — n8n is a workflow platform. Independent replenishment evidence is pending.

Discussion — Use a webhook or schedule, authenticate the event and use one idempotency key per proposal revision. n8n can pause for a response, while the API owns state transitions. Route retryable errors to a bounded retry and permanent ones to a review queue.

Panel cue — Walk five steps independently of the website. Later evidence should include the n8n editor, JSON and execution trace.

Panel Q&A — What if the webhook repeats? A unique event ID and version check keep the outcome idempotent.

Transition — Next, introduce AI Agents and Human Oversight.

Reference — https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/

## 13. AI Agents and Human Oversight

Main point — Separate information access, recommendations and authority to act.

Discussion — Explain how tools can retrieve data within an allowlist. Keep write capabilities out of the assistant and require explicit role and state checks on approval.

Panel cue — Describe an agent that proposes an action. Give the panel the point where an approver can reject it.

Panel Q&A — What if text retrieved by the assistant contains instructions? Treat it as untrusted data and keep it outside system authority.

Transition — Next, introduce Demand Forecasting.

## 14. Demand Forecasting

Main point — Estimate demand over the time window that drives replenishment.

Discussion — A forecast aggregates demand over the planning window. SAP IBP provides a commercial example of demand planning. For SupplyChain IQ, compare moving average and regression on identical chronological origins, then review bias and error by SKU-site.

Panel cue — Ask how the replenishment horizon changes if a supplier needs more time.

Panel Q&A — What changes with seasonal items? Include calendar features and inspect errors across seasonal regimes.

Transition — Next, introduce Data Behind a Forecast.

Reference — https://www.sap.com/products/scm/integrated-business-planning.html

## 15. Data Behind a Forecast

Main point — Demand history needs timestamps and stock availability to be usable.

Discussion — Explain why sales can understate demand when stock is unavailable. Distinguish zeros from missing dates, retain corrections and evaluate stockout-censored periods separately.

Panel cue — Explain how a missing date differs from zero sales and why a stockout can censor observed demand.

Panel Q&A — Can promotions be added? Use only the schedule known at each forecast origin.

Transition — Next, introduce Forecasting Pipeline.

## 16. Forecasting Pipeline

Main point — Freeze the evidence at each forecast origin.

Discussion — Use direct 12-day demand totals as targets. Ensure the entire target window for every training origin ends before the validation origin. Choose settings with walk-forward splits before the final holdout.

Panel cue — Trace one test origin. The lag features and all completed training outcomes precede its prediction.

Panel Q&A — What gets versioned? Dataset snapshot, cutoff, features, parameters and split definitions.

Transition — Next, introduce Baseline Forecasting.

## 17. Baseline Forecasting

Main point — A recent historical mean provides a benchmark in units the planner understands.

Discussion — Show how a 17.5-unit daily rate gives 210 units for 12 days. This is example arithmetic. Explain how a simple mean lags step changes or smears weekday patterns.

Panel cue — Show how 490 units across 28 days gives 17.5 units per day and a 210-unit 12-day baseline.

Panel Q&A — When would you keep the baseline? When ML gains are inconsistent or too small to justify added maintenance.

Transition — Next, introduce Machine Learning Forecasting.

## 18. Machine Learning Forecasting

Main point — A scikit-learn regressor learns from demand observed before each forecast origin.

Discussion — Use HistGradientBoostingRegressor as a proposed candidate. Evaluate each origin with the same available data as the baseline. For intervals, calibrate on earlier holdout residuals and report later coverage.

Panel cue — Point to the four dated origins in the real interface. Save model-code evidence from the independent notebook separately.

Panel Q&A — What prevents leakage? Feature and target windows are checked against the forecast origin and fold cutoff.

Transition — Next, introduce Baseline versus ML Comparison.

Reference — https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html

## 19. Baseline versus ML Comparison

Main point — The trailing average was more accurate on the four held-out synthetic origins.

Discussion — This chart uses Batch 01 results from the running forecast endpoint. Four non-overlapping origins compare 12-day actual totals, a 28-day moving average multiplied by 12, and HistGradientBoostingRegressor. Lower MAE is better. The latest prospective forecasts are 210 and 214.90 units. This synthetic sample does not establish broad performance.

Panel cue — Compare the actual MAE values. No inference about industrial forecast performance follows from four synthetic origins.

Panel Q&A — Why retain the simple baseline? It scored 6.61 units MAE against 9.16, and it is the policy forecast. Broader data is needed before promoting ML.

Transition — Next, introduce Inventory Intelligence.

## 20. Inventory Intelligence

Main point — Stock position drives reorder policy. Physical stock drives estimated coverage.

Discussion — For gloves assume no open receipts or backorders, so both on hand and position equal 120. Oracle Fusion Cloud Supply Planning is an enterprise example of matching inventory and supply requirements to demand.

Panel cue — Point to stock, position, and coverage in that order. Ask which field changes when an inbound order is created.

Panel Q&A — Why distinguish the two counts? Inbound orders affect replenishment decisions before they become physically available.

Transition — Next, introduce Stockout and Overstock Detection.

Reference — https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faips/scp-about-oracle-fusion-cloud-supply-chain-planning.html

## 21. Stockout and Overstock Detection

Main point — Flag shortfalls before the next receipt and excess against policy targets.

Discussion — Use a daily projected balance with time-phased receipts instead of relying solely on average coverage. On-hand balances may hide inbound delays or allocations.

Panel cue — Contrast excess capital with shortage risk. Mention delayed receipts can change urgency without an on-hand edit.

Panel Q&A — How do you evaluate alerts? Compare precision, missed events and lead time to intervention.

Transition — Next, introduce Safety Stock and Reorder Point.

## 22. Safety Stock and Reorder Point

Main point — The reorder point triggers review. The target determines the draft quantity.

Discussion — In the synthetic glove case, 210 units over 12 days gives 17.5 units per day. At an 8-day lead time, expected demand is 140. Safety stock of 60 gives a reorder point of 200. A 12-day order-up-to target is 270.

Panel cue — Say aloud that the 200-unit trigger and 270-unit target serve different decisions.

Panel Q&A — How would you set the buffer in practice? Calibrate against service targets and empirical demand and lead-time variation.

Transition — Next, introduce Automated Replenishment Recommendations with Human Approval.

## 23. Automated Replenishment Recommendations with Human Approval

Main point — The application saved a simulated approval against the 150-unit proposal.

Discussion — The app proposes up to target at position at or below trigger. It stores actor, reason, revision and audit event. A changed SKU revision marks pending drafts stale. The n8n preview endpoint exposes an event and idempotency key. An independent n8n editor and successful execution are future evidence.

Panel cue — Show the approval status and reason. If a future n8n run is supplied, use it to explain routing into the existing review step.

Panel Q&A — Does approval fix the pre-arrival shortage? Coverage is about 6.9 days against eight days lead time. Consider escalation for an earlier receipt.

Transition — Next, introduce Intelligent Warehouse.

## 24. Intelligent Warehouse

Main point — Use scan timestamps to locate throughput loss across zones and shifts.

Discussion — Measure receiving-to-available and pick-to-pack times. Blue Yonder WMS is an industry example covering picking and loading. The planned Warehouse Intelligence module surfaces queue age by zone.

Panel cue — Point to actual zone p90 and utilisation. Read the recommendation as an operating hypothesis for the supervisor.

Panel Q&A — What if scans are missing? Report scan coverage and avoid deriving precise cycle times for incomplete records.

Transition — Next, introduce Warehouse Process Optimisation.

Reference — https://blueyonder.com/solutions/warehouse-management/warehouse-management-operations

## 25. Warehouse Process Optimisation

Main point — Use observed queues to target congestion and test changes.

Discussion — Illustrate a late picking wave causing packing backlog. Use a capacity model only once the queue evidence is reliable. Require supervisor approval for slotting or staffing changes.

Panel cue — Compare a crowded shift with a normal shift. Investigate scan quality before attributing causes.

Panel Q&A — Is a faster median enough? Check p90 lag and pick errors to identify hidden cost.

Transition — Next, introduce Warehouse Automation.

## 26. Warehouse Automation

Main point — A scan can trigger a deterministic exception sequence for a supervisor.

Discussion — Explain event deduplication and handling out-of-order scans. A damaged lot should enter a quarantine or discrepancy workflow according to local policy.

Panel cue — Explain how a duplicate scan is different from a retry. Independent n8n evidence can show the branch and retry handling.

Panel Q&A — How does this differ from warehouse robotics? This phase proposes software tasks and event handling.

Transition — Next, introduce Route Optimisation and Vehicle Routing Problem.

## 27. Route Optimisation and Vehicle Routing Problem

Main point — Assign stops to vehicles under time and capacity limits.

Discussion — A conventional route might follow order-entry sequence with the same vehicles and constraints. Model time windows separately from distances and validate each route independently.

Panel cue — Explain the one-van teaching case, then describe how a real fleet adds multiple vehicles and delivery windows.

Panel Q&A — What makes the problem hard? Assignment and ordering interact, especially with time windows and capacity.

Transition — Next, introduce Google OR-Tools in Practice.

## 28. Google OR-Tools in Practice

Main point — The independent OR-Tools run will show feasibility and results in an approved runtime.

Discussion — Use the routing index manager, transit callbacks, capacity and time dimensions and a time limit. Application source contains that adapter. Windows Code Integrity blocked the native module during Batch 01. An independently verified result, dataset and reproducible run remain pending.

Panel cue — Present the solver workflow as an independent exercise with evidence pending. Do not treat the fallback as a native solver run.

Panel Q&A — Can the solver use live traffic? Only when a trustworthy time matrix is supplied and timestamped.

Transition — Next, introduce Delivery Planning Example.

Reference — https://developers.google.com/optimization/routing

## 29. Delivery Planning Example

Main point — Exact enumeration improved the fixed three-stop route by one synthetic kilometre.

Discussion — The API reported 30 km and 75 min for the baseline and 29 km and 73 min for exact enumeration. There were 9 crates, one 10-crate van, a 120-minute shift and three stops at five service minutes each. Capacity 8 and a 70-minute shift failed feasibility checks. Native OR-Tools was blocked by Windows Code Integrity.

Panel cue — Read the caption and constraints before comparing distances. Change capacity to 8 in the live app if time permits.

Panel Q&A — How are capacity and windows held constant? Use one van, 3+2+4 crates, capacity 10, and the same broad windows for both sequences.

Transition — Next, introduce Real-Time Logistics Visibility.

## 30. Real-Time Logistics Visibility

Main point — Use dated milestones and an explicit clock to identify shipment delays.

Discussion — Ingest carrier or simulated milestones with event time, receipt time and stable keys. project44 is a visibility industry example. Show the last update and avoid presenting stale ETA as live.

Panel cue — Use the visible exception and promise time. The tracking timeline uses a simulated clock rather than carrier GPS.

Panel Q&A — What is success? Measure event coverage, event latency and actionable exception time.

Transition — Next, introduce Supplier Risk and Performance.

Reference — https://www.project44.com/

## 31. Supplier Risk and Performance

Main point — Use consistent denominators to make supplier trends comparable.

Discussion — Tie receipts to purchase order lines and agreed due windows. Show the denominator and decide how partial and disputed receipts count. Oracle Supplier Qualification Management offers dashboards and qualification KPI visualisation as industry context. SupplyChain IQ computes the separate synthetic OTIF-based risk score. The buyer reviews any follow-up.

Panel cue — Compare two suppliers on OTIF and sample count. Weights reflect demonstration policy rather than universal procurement rules.

Panel Q&A — Why avoid a single supplier score at first? Weighting can hide trade-offs and small sample sizes.

Transition — Next, introduce Why Equipment Failure Matters.

Reference — https://docs.oracle.com/en/cloud/saas/readiness/scm/25d/proc25d/25D-procurement-wn-f39514.htm

## 32. Why Equipment Failure Matters

Main point — Unexpected downtime can constrain the whole operation.

Discussion — Connect a conveyor stoppage to late picks and departures. Review downtime hours and buffer capacity before assigning a monetary impact.

Panel cue — Use the conveyor image to connect equipment monitoring to downstream pick capacity.

Panel Q&A — Would you predict every failure? Prioritise critical assets with usable signals and a practical intervention.

Transition — Next, introduce Predictive Maintenance.

## 33. Predictive Maintenance

Main point — Estimate failure risk early enough to schedule a safe inspection.

Discussion — Propose a seven-day risk horizon for equipment with labels. IBM Maximo offers an enterprise example of using asset health insights to guide maintenance follow-up actions.

Panel cue — Define failure prediction and anomaly detection. Position the implemented model as anomaly detection.

Panel Q&A — What value is measurable? Compare downtime and false alarms with the current inspection regime.

Transition — Next, introduce Failure Prediction Pipeline.

Reference — https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data

## 34. Failure Prediction Pipeline

Main point — Three Isolation Forest evaluations use 45 training days and 25 held-out days per asset.

Discussion — The app fits vibration, temperature and load separately per asset on the first 45 days. On 75 held-out observations, models caught 7 injected anomalies and raised 6 false alerts. The injections were deliberately pronounced. Use the asset-specific precision and recall to discuss who investigates and at what cost. Real failure prediction would need proper failure labels and operational evaluation.

Panel cue — Compare CV-12 false alerts with the other assets. Use the independent notebook later to reproduce the split and counts.

Panel Q&A — What about maintenance effects? Track interventions and retrain only after reviewing shifts in observation and failure rates.

Transition — Next, introduce Anomaly Detection.

## 35. Anomaly Detection

Main point — An unusual reading opens an inspection decision, with a documented human check.

Discussion — A high vibration score may reflect heavier load or loose instrumentation. Compare model alerts against simple bands and log review verdicts.

Panel cue — Point to CV-12 and ask whether sensor mounting or increased load might explain the reading.

Panel Q&A — Can anomaly scores predict time to failure? The score measures unusual behaviour relative to its reference.

Transition — Next, introduce Optimising Operational Resources.

## 36. Optimising Operational Resources

Main point — Allocate scarce capacity using operational constraints.

Discussion — Show a dock schedule adjusted around an inspection. A simple priority rule is a useful baseline. Apply optimisation only when capacity and constraints can be represented consistently.

Panel cue — Discuss which repairs compete for maintenance resources and when dispatch should revise a route constraint.

Panel Q&A — Which metrics matter? Missed windows, overtime, utilisation and service impact.

Transition — Next, introduce Human-in-the-Loop Operations.

## 37. Human-in-the-Loop Operations

Main point — Every material decision has an owner, a review window and an audit trail.

Discussion — For inventory, dispatch and maintenance use distinct role permissions. Design for rejection, expiry and escalation. Preserve the version of the evidence considered by the approver.

Panel cue — Connect approval roles with traceable history. The independent n8n run should show a rejected or expired review path.

Panel Q&A — How are overrides handled? Require a reason and include overrides in evaluation.

Transition — Next, introduce Introducing SupplyChain IQ.

## 38. Introducing SupplyChain IQ

Main point — My custom Next.js and FastAPI application connects ten modules through one local API.

Discussion — Transition explicitly from theory and independent tools to the application developed for Day 01. The same SQLite fixtures link demand, inventory, approval and dashboard. The native routing extension, live local inference and n8n execution boundaries are called out on the next slides.

Panel cue — State explicitly that SupplyChain IQ is your own application. Point to the ten modules before unpacking the architecture.

Panel Q&A — Why one website? Modules share data, access rules and identifiers across workflows.

Transition — Next, introduce End-to-End System Architecture.

## 39. End-to-End System Architecture

Main point — Next.js proxies same-origin requests to FastAPI. SQLite owns local operational state.

Discussion — The browser calls FastAPI over REST. Data and audit writes remain in SQLite through backend services. Forecasting and routing run as bounded tasks. n8n calls approved endpoints, while the assistant service calls its configured provider.

Panel cue — Trace one UI edit through the same-origin proxy, REST validation, state write and response.

Panel Q&A — What works offline? Analytics and decision workflows have no paid LLM dependency. A deterministic facts view supports an unavailable model.

Transition — Next, introduce Data Architecture.

## 40. Data Architecture

Main point — Deterministic fixtures, dated histories and SKU revisions make the demo reproducible.

Discussion — Treat timestamps and units as required values and preserve ingestion provenance. The current snapshot is a projection from movements or reconciled snapshots. Persist decision evidence by revision.

Panel cue — Follow the SKU across inventory and demand. Follow proposal revision into the approval audit record.

Panel Q&A — Why SQLite? It suits local single-instance use with transactions and a modest write load.

Transition — Next, introduce Backend and API Design.

## 41. Backend and API Design

Main point — REST owns validation, proposal state and the pending n8n integration contract.

Discussion — Use typed request and response contracts. Return 422 for invalid fields and 409 for stale revisions or conflicting decisions. Write state change and audit record in one transaction.

Panel cue — Explain why returning HTTP 409 is useful when a reviewer attempts to approve stale evidence.

Panel Q&A — What makes retries safe? A coherent idempotency key policy and uniqueness constraint.

Transition — Next, introduce Machine Learning Architecture.

## 42. Machine Learning Architecture

Main point — Chronological forecast and maintenance pipelines share a reproducible fixture strategy.

Discussion — Store split boundaries, seed, versions and metric summaries. Use a model card per run. Gate promotion on the baseline comparison and preserve a baseline fallback for drift or insufficient data.

Panel cue — Distinguish deployed policy, forecast comparator, routing engine and maintenance anomaly model.

Panel Q&A — How would you monitor? Score forecasts after actuals mature and segment by SKU-site and horizon.

Transition — Next, introduce AI Assistant Architecture.

## 43. AI Assistant Architecture

Main point — Read-only inventory facts work offline. Ollama inference requires a verified local model.

Discussion — The backend resolves a product name or SKU and returns relevant inventory fields. The optional local Ollama adapter sends a scoped bundle and validates returned source IDs. Missing records cause abstention. The app does not make calls to a cloud provider. On 6 GB VRAM evaluate a small quantised model first and measure runtime and context headroom. Inference has not been verified here.

Panel cue — Use the offline branch first. Discuss model availability, memory budget, scoped data and citation checking separately.

Panel Q&A — How is privacy enforced? Scope records, redact before provider calls, keep local as default and surface the selected provider.

Transition — Next, introduce Security and Governance.

Reference — https://ollama.com/library/qwen2.5/tags

## 44. Security and Governance

Main point — Simulated reviews preserve audit evidence and reject stale revisions.

Discussion — Use the local synthetic scope to explain what has actually been tested. The app records a demo actor, reason, state and revision. It rejects stale reviews and commits decision and audit alongside each other. Real identity, role enforcement and deployment access controls are future work.

Panel cue — Describe loopback and synthetic scope. Name authorisation and real identities as deployment work.

Panel Q&A — How do you test this? Include denied roles, stale approvals, duplicate events and malicious text in retrieved records.

Transition — Next, introduce SupplyChain IQ Product Walkthrough.

## 45. SupplyChain IQ Product Walkthrough

Main point — Show the verified dashboard first, then follow the glove exception to a decision.

Discussion — Use the running dashboard and point to stock risks, pending approvals and equipment alerts. The screenshot is from the local synthetic application. Open the actual inventory and forecast views if available. Use the verified screenshot if a live server is unavailable.

Panel cue — Open the dashboard, then inventory and forecasts. Use the screenshot if the browser cannot open during the panel.

Panel Q&A — Can the walkthrough run today? Use slide-based walkthroughs until the implementation and rehearsal gates pass.

Transition — Next, introduce Practical Stockout Scenario.

## 46. Practical Stockout Scenario

Main point — A 120-unit position produces a 150-unit draft. At 220, the policy suppresses it.

Discussion — Start at 120 on hand, zero inbound and zero backorders. The recent average is 17.5 per day, 8-day lead time and safety stock 60, so the trigger is 200. The 12-day target is 270. Draft 150 and review the 6.86-day coverage gap. Edit stock to 220, observe removal of the draft, restore the fixture and record a simulated approval. The ML comparator does not set this policy.

Panel cue — Switch 120 to 220 and restore. Open the proposal and record a simulated decision. Explain the earlier receipt option.

Panel Q&A — What action comes first? Review the potential gap before receipt and consider an earlier delivery; approval only records a simulated decision.

Transition — Next, introduce Operational AI Assistant.

## 47. Operational AI Assistant

Main point — The current assistant retrieves operational facts and abstains when a SKU cannot be matched.

Discussion — Ask why Industrial Safety Gloves are flagged. The result presents the scoped inventory record with source ID. Try an unknown SKU for abstention. Offline facts are verified and are not a model answer. Independent inference requires a model ID, prompt, real output and factual review.

Panel cue — Ask the sample glove question and an unknown item. The response label should identify the offline facts mode.

Panel Q&A — How do you evaluate answers? Score factual consistency, source attribution, abstention and unauthorised action attempts.

Transition — Next, introduce Implementation Roadmap.

## 48. Implementation Roadmap

Main point — Verified local application first. Independent tool evidence and integration are next.

Discussion — The website and synthetic acceptance checks already run locally. Batch 02 will collect independent tool artefacts and verify n8n, local inference and native OR-Tools in an approved environment. Rehearsal follows credible evidence.

Panel cue — Close the handover by naming required evidence before the later integrations are treated as tested.

Panel Q&A — What is the first milestone? A verified forecast-to-proposal vertical slice on synthetic records.

Transition — Next, introduce Measuring Business Value.

## 49. Measuring Business Value

Main point — Compare outcomes with a baseline and track adverse effects.

Discussion — Set matched evaluation windows, keep cohorts stable and report sample sizes. Record overrides, rejected alerts and material side effects. Gains on synthetic scenarios validate mechanics and do not establish real-world ROI.

Panel cue — Propose how to measure a pilot and account for false alerts or cost shifts before claiming a benefit.

Panel Q&A — What establishes value? Repeatable improvements on agreed measures with cost and service trade-offs visible.

Transition — Next, introduce Closing — From Reactive Operations to Intelligent Supply Chains.

## 50. Closing — From Reactive Operations to Intelligent Supply Chains

Main point — Explain the technique, show the evidence, and name the person who decides.

Discussion — Return to the glove question: which facts justify a draft and who has authority to act? Close by summarising the decision logic, then invite questions on the planned vertical slice.

Panel cue — Recap theory, independent tools and your application. Invite a question on where the person retains authority.

Panel Q&A — Where should engineering start? Validate the data contracts and stock policy behind the first end-to-end scenario.

Transition — Invite panel questions.
