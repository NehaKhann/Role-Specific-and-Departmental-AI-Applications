# SupplyChain IQ presenter notes

## 1. Industrial Intelligence — From Operations to Autonomous Decisions

Main point — Supply Chain, Warehouse & Logistics — Applying AI to Transform Operations

Discussion — Open with the glove stock decision: a planner needs to know whether to act today. Define autonomy as bounded handling of routine signals, with explicit authority for commitments.

Panel Q&A — How autonomous is the concept? Forecasts and drafts can run automatically, while procurement approval stays with an authorised person.

Transition — Next, introduce The Business Context: Why Supply Chain Efficiency Matters.

## 2. The Business Context: Why Supply Chain Efficiency Matters

Main point — Service, working capital and operational capacity compete for the same resources.

Discussion — Use gloves to explain why excess stock can coexist with stockouts at a different site. Compare choices at SKU-site level and review customer service and inventory together.

Panel Q&A — What is the first business outcome? Lower avoidable shortage exposure at comparable inventory investment.

Transition — Next, introduce End-to-End Supply Chain: Suppliers to Customer.

## 3. End-to-End Supply Chain: Suppliers to Customer

Main point — Each handoff creates a record the next team can use.

Discussion — Walk an order line from supplier confirmation to proof of delivery. Link PO line, receipt, lot, pick and shipment event with stable identifiers and event timestamps.

Panel Q&A — Where do returns fit? Add a reverse flow and reconcile condition before returning stock to availability.

Transition — Next, introduce Where Operations Break Down.

## 4. Where Operations Break Down

Main point — Exceptions become expensive when teams discover them after the action window closes.

Discussion — Describe how a missing scan and a late supplier confirmation can produce the same dashboard symptom. Assign ownership and record freshness before escalating.

Panel Q&A — Can AI fix missing records? A reconciliation workflow and explicit missing-data state are required.

Transition — Next, introduce The Cost of Poor Decisions.

## 5. The Cost of Poor Decisions

Main point — Compare the cost of intervention with the cost of waiting.

Discussion — Illustrate a cost ledger per incident: avoid double-counting a lost sale and a backorder for the same unit. Label assumptions and keep customer impact visible.

Panel Q&A — How would you quantify impact? Compare like periods and capture expediting, holding and downtime costs separately.

Transition — Next, introduce The AI Opportunity Map.

## 6. The AI Opportunity Map

Main point — Choose the method by the decision and the evidence available.

Discussion — Map all seven topics to operational decisions. Warehouse analysis may only need SQL, while routing uses an optimisation solver and the assistant uses a language model.

Panel Q&A — Why use multiple techniques? Their outputs, failure modes and validation methods differ.

Transition — Next, introduce From Reactive to Predictive Operations.

## 7. From Reactive to Predictive Operations

Main point — Use earlier signals to give the decision owner time to respond.

Discussion — Contrast a phone call after a shelf empties with a lead-time shortage alert. Review the alert queue daily and record whether a shortage actually followed.

Panel Q&A — How do you avoid alert fatigue? Track precision and snooze or group repeated alerts by SKU-site.

Transition — Next, introduce Not All AI Is the Same.

## 8. Not All AI Is the Same

Main point — Matching the tool to the task makes the output testable.

Discussion — Ask the panel to classify a reorder approval. The recommendation uses inventory policy and may consume an ML forecast, while notifying and waiting are workflow automation.

Panel Q&A — Does a rule count as ML? A deterministic threshold executes policy and can be tested without training.

Transition — Next, introduce Generative AI in Supply Chains.

## 9. Generative AI in Supply Chains

Main point — An assistant explains records the operator is authorised to see.

Discussion — Ask why gloves are flagged. The app supplies SKU/site, as-of timestamp, forecast version and policy fields. Require explicit missing-data responses and validate returned record references.

Panel Q&A — Why not ask the model to calculate stock? The application computes authoritative quantities deterministically.

Transition — Next, introduce Predictive Machine Learning.

## 10. Predictive Machine Learning

Main point — A trained model estimates a future quantity or event from available features.

Discussion — Explain the difference between a label and a feature. A failure flag after the prediction cutoff is a label and cannot become an input feature.

Panel Q&A — What if labels are rare? Use the appropriate metrics and retain an anomaly or rule baseline.

Transition — Next, introduce Optimisation Algorithms.

## 11. Optimisation Algorithms

Main point — The solver searches for a plan that respects constraints and improves a defined objective.

Discussion — Describe objective trade-offs such as mileage versus unserved stops. Set a solve time limit and report feasibility and any skipped stops.

Panel Q&A — Can you guarantee global optimality? A feasible incumbent within a time limit is the practical target.

Transition — Next, introduce Intelligent Workflow Automation.

## 12. Intelligent Workflow Automation

Main point — n8n coordinates events, review and outcomes.

Discussion — Use a webhook or schedule, authenticate the event and use one idempotency key per proposal revision. n8n can pause for a response, while the API owns state transitions. Route retryable errors to a bounded retry and permanent ones to a review queue.

Panel Q&A — What if the webhook repeats? A unique event ID and version check keep the outcome idempotent.

Transition — Next, introduce AI Agents and Human Oversight.

Reference — https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/

## 13. AI Agents and Human Oversight

Main point — Separate information access, recommendations and authority to act.

Discussion — Explain how tools can retrieve data within an allowlist. Keep write capabilities out of the assistant and require explicit role and state checks on approval.

Panel Q&A — What if text retrieved by the assistant contains instructions? Treat it as untrusted data and keep it outside system authority.

Transition — Next, introduce Demand Forecasting.

## 14. Demand Forecasting

Main point — Estimate demand over the time window that drives replenishment.

Discussion — A forecast aggregates demand over the planning window. SAP IBP provides a commercial example of demand planning. For SupplyChain IQ, compare moving average and regression on identical chronological origins, then review bias and error by SKU-site.

Panel Q&A — What changes with seasonal items? Include calendar features and inspect errors across seasonal regimes.

Transition — Next, introduce The Data Behind a Forecast.

Reference — https://www.sap.com/products/scm/integrated-business-planning.html

## 15. The Data Behind a Forecast

Main point — Demand history needs timestamps and stock availability to be usable.

Discussion — Explain why sales can understate demand when stock is unavailable. Distinguish zeros from missing dates, retain corrections and evaluate stockout-censored periods separately.

Panel Q&A — Can promotions be added? Use only the schedule known at each forecast origin.

Transition — Next, introduce Forecasting Pipeline.

## 16. Forecasting Pipeline

Main point — Freeze the evidence at each forecast origin.

Discussion — Use direct 12-day demand totals as targets. Ensure the entire target window for every training origin ends before the validation origin. Choose settings with walk-forward splits before the final holdout.

Panel Q&A — What gets versioned? Dataset snapshot, cutoff, features, parameters and split definitions.

Transition — Next, introduce Baseline Forecasting.

## 17. Baseline Forecasting

Main point — A recent historical mean provides a benchmark in units the planner understands.

Discussion — Show how a 17.5-unit daily rate gives 210 units for 12 days. This is example arithmetic. Explain how a simple mean lags step changes or smears weekday patterns.

Panel Q&A — When would you keep the baseline? When ML gains are inconsistent or too small to justify added maintenance.

Transition — Next, introduce Machine Learning Forecasting.

## 18. Machine Learning Forecasting

Main point — A scikit-learn regressor can use demand history and known calendar signals.

Discussion — Use HistGradientBoostingRegressor as a proposed candidate. Evaluate each origin with the same available data as the baseline. For intervals, calibrate on earlier holdout residuals and report later coverage.

Panel Q&A — What prevents leakage? Feature and target windows are checked against the forecast origin and fold cutoff.

Transition — Next, introduce Baseline vs ML Comparison.

Reference — https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html

## 19. Baseline vs ML Comparison

Main point — Use the same origins and scoring rule for both forecasts.

Discussion — This hand-authored comparison contains four synthetic 12-day totals sampled at spaced origins. Baseline absolute errors are 8, 18, 8 and 6 units (MAE 10). ML-labelled estimates give errors of 4, 6, 14 and 8 (MAE 8). These values were chosen to show a mixed result and are not outputs of fitted models.

Panel Q&A — Does this justify deployment? No. Require reproducible backtests, signed bias, segment results and interval coverage.

Transition — Next, introduce Inventory Intelligence.

## 20. Inventory Intelligence

Main point — Use inventory position for ordering and on-hand stock for coverage.

Discussion — For gloves assume no open receipts or backorders, so both on hand and position equal 120. Oracle Fusion Cloud Supply Planning is an enterprise example of matching inventory and supply requirements to demand.

Panel Q&A — Why distinguish the two counts? Inbound orders affect replenishment decisions before they become physically available.

Transition — Next, introduce Stockout and Overstock Detection.

Reference — https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faips/scp-about-oracle-fusion-cloud-supply-chain-planning.html

## 21. Stockout and Overstock Detection

Main point — Flag shortfalls before the next receipt and excess against policy targets.

Discussion — Use a daily projected balance with time-phased receipts instead of relying solely on average coverage. On-hand balances may hide inbound delays or allocations.

Panel Q&A — How do you evaluate alerts? Compare precision, missed events and lead time to intervention.

Transition — Next, introduce Safety Stock and Reorder Point.

## 22. Safety Stock and Reorder Point

Main point — Keep enough position to cover lead-time demand plus a buffer.

Discussion — In the synthetic glove case, 210 units over 12 days gives 17.5 units per day. At an 8-day lead time, expected demand is 140. Safety stock of 60 gives a reorder point of 200. A 12-day order-up-to target is 270.

Panel Q&A — How would you set the buffer in practice? Calibrate against service targets and empirical demand and lead-time variation.

Transition — Next, introduce Automated Reorder Recommendation with Human Approval.

## 23. Automated Reorder Recommendation with Human Approval

Main point — Generate a proposal when inventory position crosses the reorder point.

Discussion — Define reorder at or below 200 and order up to 270. At 120, propose 150 units with lot size one and no minimum. A stale proposal must be recalculated if stock or policy changes. An approved record remains simulated.

Panel Q&A — Does approval fix the pre-arrival shortage? Coverage is about 6.9 days against eight days lead time. Consider escalation for an earlier receipt.

Transition — Next, introduce The Intelligent Warehouse.

## 24. The Intelligent Warehouse

Main point — Use scan timestamps to locate throughput loss across zones and shifts.

Discussion — Measure receiving-to-available and pick-to-pack times. Blue Yonder WMS is an industry example covering picking and loading. The planned Warehouse Intelligence module surfaces queue age by zone.

Panel Q&A — What if scans are missing? Report scan coverage and avoid deriving precise cycle times for incomplete records.

Transition — Next, introduce Warehouse Process Optimisation.

Reference — https://blueyonder.com/solutions/warehouse-management/warehouse-management-operations

## 25. Warehouse Process Optimisation

Main point — Use observed queues to target congestion and test changes.

Discussion — Illustrate a late picking wave causing packing backlog. Use a capacity model only once the queue evidence is reliable. Require supervisor approval for slotting or staffing changes.

Panel Q&A — Is a faster median enough? Check p90 lag and pick errors to identify hidden cost.

Transition — Next, introduce Warehouse Automation.

## 26. Warehouse Automation

Main point — Trigger controlled operational tasks from validated events.

Discussion — Explain event deduplication and handling out-of-order scans. A damaged lot should enter a quarantine or discrepancy workflow according to local policy.

Panel Q&A — How does this differ from warehouse robotics? This phase proposes software tasks and event handling.

Transition — Next, introduce Route Optimisation and the Vehicle Routing Problem.

## 27. Route Optimisation and the Vehicle Routing Problem

Main point — Assign stops to vehicles under time and capacity limits.

Discussion — A conventional route might follow order-entry sequence with the same vehicles and constraints. Model time windows separately from distances and validate each route independently.

Panel Q&A — What makes the problem hard? Assignment and ordering interact, especially with time windows and capacity.

Transition — Next, introduce Google OR-Tools in Practice.

## 28. Google OR-Tools in Practice

Main point — Encode operational limits as dimensions and inspect feasibility after solving.

Discussion — Use RoutingIndexManager and RoutingModel. Define travel cost using the matrix callback, capacity using a demand callback and time with travel plus service minutes. Set limits, surface infeasibility and avoid quiet stop dropping.

Panel Q&A — Can the solver use live traffic? Only when a trustworthy time matrix is supplied and timestamped.

Transition — Next, introduce Delivery Planning Example.

Reference — https://developers.google.com/optimization/routing

## 29. Delivery Planning Example

Main point — Compare two feasible sequences on the same synthetic distance matrix.

Discussion — A symmetric illustrative matrix has depot-to-A/B/C distances 6/9/7 km and A–B, A–C, B–C distances 8/5/9. Baseline D–A–B–C–D totals 30 km. Candidate D–B–A–C–D totals 29 km. The best enumerated sequence is 29 km, tied with D–A–C–B–D and their reverses. Distances are worked arithmetic and no solver result is claimed.

Panel Q&A — How are capacity and windows held constant? Use one van, 3+2+4 crates, capacity 10, and the same broad windows for both sequences.

Transition — Next, introduce Real-Time Logistics Visibility.

## 30. Real-Time Logistics Visibility

Main point — Handle shipment events as a dated timeline with explicit freshness.

Discussion — Ingest carrier or simulated milestones with event time, receipt time and stable keys. project44 is a visibility industry example. Show the last update and avoid presenting stale ETA as live.

Panel Q&A — What is success? Measure event coverage, event latency and actionable exception time.

Transition — Next, introduce Supplier Risk and Performance.

Reference — https://www.project44.com/

## 31. Supplier Risk and Performance

Main point — Use consistent denominators to make supplier trends comparable.

Discussion — Tie receipts to purchase order lines and agreed due windows. Show sample size, exclusions and partial receipts. The buyer reviews change recommendations using the scorecard and context.

Panel Q&A — Why avoid a single supplier score at first? Weighting can hide trade-offs and small sample sizes.

Transition — Next, introduce Why Equipment Failure Matters.

## 32. Why Equipment Failure Matters

Main point — Unexpected downtime can constrain the whole operation.

Discussion — Connect a conveyor stoppage to late picks and departures. Review downtime hours and buffer capacity before assigning a monetary impact.

Panel Q&A — Would you predict every failure? Prioritise critical assets with usable signals and a practical intervention.

Transition — Next, introduce Predictive Maintenance.

## 33. Predictive Maintenance

Main point — Estimate failure risk early enough to schedule a safe inspection.

Discussion — Propose a seven-day risk horizon for equipment with labels. IBM Maximo offers an enterprise example of using asset health insights to guide maintenance follow-up actions.

Panel Q&A — What value is measurable? Compare downtime and false alarms with the current inspection regime.

Transition — Next, introduce Failure Prediction Pipeline.

Reference — https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data

## 34. Failure Prediction Pipeline

Main point — Time-aligned asset histories support defensible warning thresholds.

Discussion — Create rolling vibration and temperature summaries before cutoff. Split chronologically and evaluate generalisation on held-out assets when coverage allows. Report precision-recall and median actionable lead time.

Panel Q&A — What about maintenance effects? Track interventions and retrain only after reviewing shifts in observation and failure rates.

Transition — Next, introduce Anomaly Detection.

## 35. Anomaly Detection

Main point — An unusual sensor pattern flags an inspection candidate.

Discussion — A high vibration score may reflect heavier load or loose instrumentation. Compare model alerts against simple bands and log review verdicts.

Panel Q&A — Can anomaly scores predict time to failure? The score measures unusual behaviour relative to its reference.

Transition — Next, introduce Optimising Operational Resources.

## 36. Optimising Operational Resources

Main point — Allocate scarce capacity using operational constraints.

Discussion — Show a dock schedule adjusted around an inspection. A simple priority rule is a useful baseline. Apply optimisation only when capacity and constraints can be represented consistently.

Panel Q&A — Which metrics matter? Missed windows, overtime, utilisation and service impact.

Transition — Next, introduce Human-in-the-Loop Operations.

## 37. Human-in-the-Loop Operations

Main point — Every material decision has an owner, a review window and an audit trail.

Discussion — For inventory, dispatch and maintenance use distinct role permissions. Design for rejection, expiry and escalation. Preserve the version of the evidence considered by the approver.

Panel Q&A — How are overrides handled? Require a reason and include overrides in evaluation.

Transition — Next, introduce Introducing SupplyChain IQ.

## 38. Introducing SupplyChain IQ

Main point — One planned application connects planning, operations and oversight.

Discussion — Describe the shared operational dataset and how each module contributes to one case study. Product screens, integrations and metrics are future work.

Panel Q&A — Why one website? Modules share data, access rules and identifiers across workflows.

Transition — Next, introduce End-to-End System Architecture.

## 39. End-to-End System Architecture

Main point — A shared REST API owns operational data and decision state.

Discussion — The browser calls FastAPI over REST. Data and audit writes remain in SQLite through backend services. Forecasting and routing run as bounded tasks. n8n calls approved endpoints, while the assistant service calls its configured provider.

Panel Q&A — What works offline? Analytics and decision workflows have no paid LLM dependency. A deterministic facts view supports an unavailable model.

Transition — Next, introduce Data Architecture.

## 40. Data Architecture

Main point — Version snapshots and join operational records using stable identifiers.

Discussion — Treat timestamps and units as required values and preserve ingestion provenance. The current snapshot is a projection from movements or reconciled snapshots. Persist decision evidence by revision.

Panel Q&A — Why SQLite? It suits local single-instance use with transactions and a modest write load.

Transition — Next, introduce Backend and API Design.

## 41. Backend and API Design

Main point — Validate inputs at boundaries and make approval safe to retry.

Discussion — Use typed request and response contracts. Return 422 for invalid fields and 409 for stale revisions or conflicting decisions. Write state change and audit record in one transaction.

Panel Q&A — What makes retries safe? A coherent idempotency key policy and uniqueness constraint.

Transition — Next, introduce Machine Learning Architecture.

## 42. Machine Learning Architecture

Main point — Make the inputs, cutoffs and method reproducible.

Discussion — Store split boundaries, seed, versions and metric summaries. Use a model card per run. Gate promotion on the baseline comparison and preserve a baseline fallback for drift or insufficient data.

Panel Q&A — How would you monitor? Score forecasts after actuals mature and segment by SKU-site and horizon.

Transition — Next, introduce AI Assistant Architecture.

## 43. AI Assistant Architecture

Main point — Ground local or cloud inference in the same scoped record bundle.

Discussion — Use a provider interface with Ollama as the local route, cloud opt-in and a deterministic facts fallback. Try an installed model first. On 6 GB VRAM, consider quantised Qwen2.5 1.5B first and 3B only after measuring headroom. Start at a modest context such as 2K–4K and monitor latency and VRAM. Weights, runtime and KV cache all consume memory.

Panel Q&A — How is privacy enforced? Scope records, redact before provider calls, keep local as default and surface the selected provider.

Transition — Next, introduce Security and Governance.

Reference — https://ollama.com/library/qwen2.5/tags

## 44. Security and Governance

Main point — Keep authority and provenance enforceable at the API boundary.

Discussion — Use least-privilege service credentials and avoid exposing n8n callbacks publicly by default. Reject cross-role reads and writes. Use append-style audit records with a documented retention policy.

Panel Q&A — How do you test this? Include denied roles, stale approvals, duplicate events and malicious text in retrieved records.

Transition — Next, introduce SupplyChain IQ Product Walkthrough.

## 45. SupplyChain IQ Product Walkthrough

Main point — Planned demo: one operational exception connects three teams.

Discussion — Describe the future interface sequence using the editable process map. Begin at glove stock risk, pivot to delivery and warehouse constraints, then review an equipment alert. Use shared SKU-site and shipment identifiers.

Panel Q&A — Can the walkthrough run today? Use slide-based walkthroughs until the implementation and rehearsal gates pass.

Transition — Next, introduce Practical Stockout Scenario.

## 46. Practical Stockout Scenario

Main point — Synthetic example: 120 gloves on hand, a 200-unit trigger and a 150-unit proposal.

Discussion — Walk 210 units over 12 days, 17.5 daily, 8-day lead time, 60 safety stock, reorder point 200, and target 270. 270 minus 120 gives 150. At 120 divided by 17.5, estimated coverage is 6.9 days. Changing stock to 220 puts position above the trigger and suppresses the recommendation.

Panel Q&A — What action comes first? Review the potential gap before receipt and consider an earlier delivery; approval only records a simulated decision.

Transition — Next, introduce Operational AI Assistant.

## 47. Operational AI Assistant

Main point — Planned demo: explain a risk using dated facts, then present review options.

Discussion — Have the operator compare the model explanation with structured inputs. Ask about a missing SKU and expect an explicit missing-data response. Mention that cloud inference is optional and the model cannot approve a proposal.

Panel Q&A — How do you evaluate answers? Score factual consistency, source attribution, abstention and unauthorised action attempts.

Transition — Next, introduce Implementation Roadmap.

## 48. Implementation Roadmap

Main point — Build the operational model first, then validate each integration on synthetic scenarios.

Discussion — Sequence future work around one vertical slice, then reuse shared contracts. Gate each stage on tests, documented limitations and repeatable demo data.

Panel Q&A — What is the first milestone? A verified forecast-to-proposal vertical slice on synthetic records.

Transition — Next, introduce Measuring Business Value.

## 49. Measuring Business Value

Main point — Compare outcomes with a baseline and track adverse effects.

Discussion — Set matched evaluation windows, keep cohorts stable and report sample sizes. Record overrides, rejected alerts and material side effects. Gains on synthetic scenarios validate mechanics and do not establish real-world ROI.

Panel Q&A — What establishes value? Repeatable improvements on agreed measures with cost and service trade-offs visible.

Transition — Next, introduce Closing: From Reactive Operations to Intelligent Supply Chains.

## 50. Closing: From Reactive Operations to Intelligent Supply Chains

Main point — SupplyChain IQ proposes a traceable path from operational signal to accountable decision.

Discussion — Return to the glove question: which facts justify a draft and who has authority to act? Close by summarising the decision logic, then invite questions on the planned vertical slice.

Panel Q&A — Where should engineering start? Validate the data contracts and stock policy behind the first end-to-end scenario.

Transition — Invite panel questions.
