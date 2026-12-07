# SupplyChain IQ presenter notes

## 1. Industrial Intelligence: Supply Chain, Warehouse & Logistics

Main point — Four operating decisions across one supply chain

Discussion — Open with four decisions: how much stock to expect, how to deliver it, when to replenish and when to inspect equipment. Day 01 is one five-minute contribution to the 30-minute programme.

Panel cue — Reference slide. Open if the panel asks for detail on Industrial Intelligence: Supply Chain, Warehouse & Logistics.

Transition — Next, introduce Presentation Roadmap: Theory, Existing AI Tools and My Custom Software.

## 2. Presentation Roadmap: Theory, Existing AI Tools and My Custom Software

Main point — Follow the evidence from a business question to a working decision.

Discussion — Tell the panel which artefacts substantiate each claim. The route and scikit-learn independent slots remain pending.

Panel cue — Reference slide. Open if the panel asks for detail on Presentation Roadmap: Theory, Existing AI Tools and My Custom Software.

Transition — Next, introduce End-to-End Supply Chain Ecosystem.

## 3. End-to-End Supply Chain Ecosystem

Main point — Each handoff creates a record the next team can use.

Discussion — Follow a purchase order through receipt and pick completion to a shipment event and proof of delivery.

Panel cue — Reference slide. Open if the panel asks for detail on End-to-End Supply Chain Ecosystem.

Transition — Next, introduce Operational Challenges and Business Impact.

## 4. Operational Challenges and Business Impact

Main point — Forecast errors, route violations and failures spread across teams.

Discussion — Use glove demand, van capacity and a conveyor as examples of decisions that constrain downstream service.

Panel cue — Reference slide. Open if the panel asks for detail on Operational Challenges and Business Impact.

Transition — Next, introduce Traditional Supply Chain Management.

## 5. Traditional Supply Chain Management

Main point — Manual checks and fixed targets are easy to deploy and can lag changing conditions.

Discussion — Explain where simple baselines still work. Compare them with data-driven decisions under the same constraints.

Panel cue — Reference slide. Open if the panel asks for detail on Traditional Supply Chain Management.

Transition — Next, introduce AI Opportunity Map Across Departments.

## 6. AI Opportunity Map Across Departments

Main point — Assign a method and an owner to each decision.

Discussion — Rank opportunities by cost of the present decision and quality of evidence. Complementary supplier and warehouse analytics give operators context.

Panel cue — 00:00–00:35. Introduce one decision per mandatory topic, then move to the inventory control demonstration.

Transition — Next, introduce From Reactive to Predictive Operations.

## 7. From Reactive to Predictive Operations

Main point — An earlier signal creates room for a better decision.

Discussion — Contrast an alert after a shelf empties with an alert before the next receipt cutoff. Measure false alerts as well as warning lead time.

Panel cue — Reference slide. Open if the panel asks for detail on From Reactive to Predictive Operations.

Transition — Next, introduce Different Types of AI.

## 8. Different Types of AI

Main point — The type of output determines how it should be validated.

Discussion — Use numeric comparison for forecasts, route feasibility for optimisation, and cited factual consistency for generated outputs.

Panel cue — Reference slide. Open if the panel asks for detail on Different Types of AI.

Transition — Next, introduce Generative AI and AI Agents.

## 9. Generative AI and AI Agents

Main point — Limit model authority and validate its evidence.

Discussion — A language model predicts text. An agent can choose tools across steps; scoped permissions and review constrain what it can do. The standalone model has no authority to buy.

Panel cue — Reference slide. Open if the panel asks for detail on Generative AI and AI Agents.

Transition — Next, introduce Predictive Machine Learning.

## 10. Predictive Machine Learning

Main point — Historical features are evaluated against genuinely later outcomes.

Discussion — Distinguish supervised failure prediction from an Isolation Forest flag. Failure labels and matched cutoffs are essential.

Panel cue — Reference slide. Open if the panel asks for detail on Predictive Machine Learning.

Transition — Next, introduce Mathematical Optimisation and Intelligent Automation.

## 11. Mathematical Optimisation and Intelligent Automation

Main point — Choose between calculating a plan and coordinating an existing rule.

Discussion — Explain why a solver tests alternatives, while n8n follows a specified process. A human remains accountable for accepting the outcome.

Panel cue — Reference slide. Open if the panel asks for detail on Mathematical Optimisation and Intelligent Automation.

Transition — Next, introduce AI Demand Forecasting.

## 12. AI Demand Forecasting

Main point — Predict demand early enough to review replenishment.

Discussion — Demand forecasting is mandatory. Compare both models on the same held-out origins and retain the simpler method when it wins.

Panel cue — Reference slide. Open if the panel asks for detail on AI Demand Forecasting.

Transition — Next, introduce Forecasting Data Pipeline and Evaluation.

## 13. Forecasting Data Pipeline and Evaluation

Main point — Freeze the information available at each test origin.

Discussion — Discuss missing observations versus zero demand, rolling features, chronological splitting, MAE and limited confidence in a small synthetic evaluation.

Panel cue — Reference slide. Open if the panel asks for detail on Forecasting Data Pipeline and Evaluation.

Transition — Next, introduce Inventory Intelligence: Stockouts and Overstock.

Reference — https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html

## 14. Inventory Intelligence: Stockouts and Overstock

Main point — A stock level only becomes actionable when interpreted against demand and lead time.

Discussion — Traditional fixed min/max limits can miss demand changes. Separate physical stock coverage from inventory position used in the application.

Panel cue — Reference slide. Open if the panel asks for detail on Inventory Intelligence: Stockouts and Overstock.

Transition — Next, introduce Dynamic Reorder Points, Safety Stock and Replenishment.

## 15. Dynamic Reorder Points, Safety Stock and Replenishment

Main point — Use the trigger to decide when to review and the target to calculate quantity.

Discussion — These are the standalone workflow formulas; the application has a separate policy and dataset. Undefined coverage at zero demand remains null.

Panel cue — Reference slide. Open if the panel asks for detail on Dynamic Reorder Points, Safety Stock and Replenishment.

Transition — Next, introduce Intelligent Warehouse Management and Automation.

## 16. Intelligent Warehouse Management and Automation

Main point — Storage, picks and exceptions share a warehouse event trail.

Discussion — Warehouse management supports the four mandatory topics. Blue Yonder illustrates picking and fulfilment workflows.

Panel cue — Reference slide. Open if the panel asks for detail on Intelligent Warehouse Management and Automation.

Transition — Next, introduce Logistics and Vehicle Route Optimisation.

Reference — https://blueyonder.com/solutions/warehouse-management/warehouse-management-operations

## 17. Logistics and Vehicle Route Optimisation

Main point — A shorter delivery route still has to meet operational constraints.

Discussion — Contrast entry-order routing with a feasible alternative. Verify no stops were dropped before claiming improvement.

Panel cue — Reference slide. Open if the panel asks for detail on Logistics and Vehicle Route Optimisation.

Transition — Next, introduce Real-Time Logistics Visibility and Supplier Risk.

## 18. Real-Time Logistics Visibility and Supplier Risk

Main point — Missed events and unreliable inputs change planning decisions.

Discussion — The application uses simulated events. project44 and Oracle provide industry context for visibility and supplier data.

Panel cue — Reference slide. Open if the panel asks for detail on Real-Time Logistics Visibility and Supplier Risk.

Transition — Next, introduce Predictive Maintenance and Anomaly Detection.

Reference — https://www.project44.com/

## 19. Predictive Maintenance and Anomaly Detection

Main point — Condition readings can trigger an inspection earlier than a calendar schedule.

Discussion — Contrast rule checks, reactive service and anomaly scores. The model does not identify the root cause or replace the technician.

Panel cue — Reference slide. Open if the panel asks for detail on Predictive Maintenance and Anomaly Detection.

Transition — Next, introduce Resource Optimisation, Governance and Human Oversight.

Reference — https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data

## 20. Resource Optimisation, Governance and Human Oversight

Main point — Review decisions at the point where the consequence becomes material.

Discussion — Discuss which constraints are hard, who can approve a draft, and which operational metric should be tracked after intervention.

Panel cue — Reference slide. Open if the panel asks for detail on Resource Optimisation, Governance and Human Oversight.

Transition — Next, introduce n8n: Introduction, Capabilities and Business Use Cases.

## 21. n8n: Introduction, Capabilities and Business Use Cases

Main point — A workflow orchestrator connects inventory records, local inference and human review.

Discussion — n8n follows configured steps. The independent implementation uses a manual trigger and a local Wait form; the manager is not authenticated as an enterprise user.

Panel cue — Reference slide. Open if the panel asks for detail on n8n: Introduction, Capabilities and Business Use Cases.

Transition — Next, introduce Intelligent Inventory Replenishment Workflow Architecture.

Reference — https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/

## 22. Intelligent Inventory Replenishment Workflow Architecture

Main point — Deterministic stock maths and verified model context meet at a bounded approval step.

Discussion — The Merge joins stock classifications only. Approval and rejection are mutually exclusive and converge into one report without another waiting Merge. No reorder has its own no-order route.

Panel cue — Reference slide. Open if the panel asks for detail on Intelligent Inventory Replenishment Workflow Architecture.

Transition — Next, introduce Actual n8n Workflow Implementation.

## 23. Actual n8n Workflow Implementation

Main point — The installed workflow was backed up, updated in place and exported.

Discussion — Show the canonical JSON structure rendered as an editable diagram. It is not an editor screenshot. The local re-export confirmed the same inactive workflow ID and 21 nodes including four annotations.

Panel cue — Reference slide. Open if the panel asks for detail on Actual n8n Workflow Implementation.

Transition — Next, introduce Execution Results, Management Reporting and Human Approval.

## 24. Execution Results, Management Reporting and Human Approval

Main point — The standalone fixture recommends 435 units across three products.

Discussion — Baseline and both decisions passed isolated tests. Valid approval produces a SIM-PO with three original line items; rejection, expiry or invalid input produces no order. The completed workflow’s live form runs and screenshots were not verified.

Panel cue — 00:35–02:00. Explain the three standalone order quantities and show saved evidence or the tested local calculator. State which decision tests were isolated.

Transition — Next, introduce Ollama: Local LLM Capabilities and Enterprise Use Cases.

## 25. Ollama: Local LLM Capabilities and Enterprise Use Cases

Main point — A local runtime can generate operational analysis near the source data.

Discussion — Primary model is qwen2.5:3b; 1.5b is an installed backup but was not used for this recorded run. Demonstrate why local inference still needs a fact-checking layer.

Panel cue — Reference slide. Open if the panel asks for detail on Ollama: Local LLM Capabilities and Enterprise Use Cases.

Transition — Next, introduce Independent AI Supply Chain Analyst.

Reference — https://ollama.com/library/qwen2.5/tags

## 26. Independent AI Supply Chain Analyst

Main point — The actual model response was reconciled against the calculated inventory report.

Discussion — This native exhibit reproduces fields from the recorded JSON response. It is not a screenshot. The accepted output identified SKU-001 and SKU-003 as urgent; an earlier reply missed one and was rejected.

Panel cue — Reference slide. Open if the panel asks for detail on Independent AI Supply Chain Analyst.

Transition — Next, introduce Actual Ollama Inference and n8n REST API Integration.

## 27. Actual Ollama Inference and n8n REST API Integration

Main point — The model proposes a next step. Only verified facts enter the review report.

Discussion — The independent request used the same body as the workflow. A previous live n8n form reached the validated analysis step. End-to-end execution of both decisions on the revised workflow remains pending.

Panel cue — Reference slide. Open if the panel asks for detail on Actual Ollama Inference and n8n REST API Integration.

Transition — Next, introduce Google OR-Tools: Capabilities and Business Use Cases.

## 28. Google OR-Tools: Capabilities and Business Use Cases

Main point — A solver searches for a feasible plan that improves an explicit objective.

Discussion — Describe capacity and time dimensions. The independent tool implementation has not yet been supplied. Windows signing blocked the native module in the app host.

Panel cue — Reference slide. Open if the panel asks for detail on Google OR-Tools: Capabilities and Business Use Cases.

Transition — Next, introduce Independent Vehicle Routing Implementation.

Reference — https://developers.google.com/optimization/routing

## 29. Independent Vehicle Routing Implementation

Main point — Pending independent evidence. Define the input and verification protocol first.

Discussion — Use an approved runtime for native execution. Keep the notebook, solver status and reproducibility instructions with the evidence.

Panel cue — Reference slide. Open if the panel asks for detail on Independent Vehicle Routing Implementation.

Transition — Next, introduce Route Visualisation, Constraints and Optimisation Results.

## 30. Route Visualisation, Constraints and Optimisation Results

Main point — The app fallback provides a labelled comparison while the independent solver result is pending.

Discussion — These are verified app results for exact enumeration of three stops, not an independent OR-Tools result. Native Windows execution was blocked.

Panel cue — Reference slide. Open if the panel asks for detail on Route Visualisation, Constraints and Optimisation Results.

Transition — Next, introduce Scikit-learn: Capabilities and Business Use Cases.

## 31. Scikit-learn: Capabilities and Business Use Cases

Main point — A Python toolkit supports reproducible forecast and anomaly experiments.

Discussion — Explain data splits, features, reproducibility and the limitations of synthetic samples. Independent notebooks are pending.

Panel cue — Reference slide. Open if the panel asks for detail on Scikit-learn: Capabilities and Business Use Cases.

Transition — Next, introduce Demand Forecasting Implementation and Model Comparison.

## 32. Demand Forecasting Implementation and Model Comparison

Main point — The verified app baseline beat the app ML regressor in its four-origin synthetic check.

Discussion — Use the editable chart as a verified reference from the app. MAE is 6.61 versus 9.16 units. A live independent run, dataset and notebook have not yet been supplied.

Panel cue — 02:00–03:00. Compare the app MAE values using the same four held-out periods. Flag the independent notebook as pending.

Transition — Next, introduce Predictive Maintenance and Anomaly Detection Results.

## 33. Predictive Maintenance and Anomaly Detection Results

Main point — The app holdout shows why anomaly detection needs operator review.

Discussion — The app detected seven injected anomalies and produced six false alerts over 75 readings. This is a verified synthetic app experiment. Independent evidence is pending.

Panel cue — Reference slide. Open if the panel asks for detail on Predictive Maintenance and Anomaly Detection Results.

Transition — Next, introduce Commercial Enterprise AI Solutions.

## 34. Commercial Enterprise AI Solutions

Main point — Compare existing product capabilities before drawing integration conclusions.

Discussion — Present these as industry references, not personally implemented solutions. Official product links are in the references.

Panel cue — Reference slide. Open if the panel asks for detail on Commercial Enterprise AI Solutions.

Transition — Next, introduce Introducing My Custom Application: SupplyChain IQ.

Reference — https://www.sap.com/products/scm/integrated-business-planning.html

## 35. Introducing My Custom Application: SupplyChain IQ

Main point — My local application connects operational evidence to simulated decisions.

Discussion — The custom website is a separate implementation from the n8n and Ollama standalone workflow. Its data and verification status remain distinct.

Panel cue — Reference slide. Open if the panel asks for detail on Introducing My Custom Application: SupplyChain IQ.

Transition — Next, introduce Application Requirements and Ten-Module Overview.

## 36. Application Requirements and Ten-Module Overview

Main point — One website connects ten modules through a common service and database.

Discussion — Identify how the four mandatory topics are covered. The remaining modules add operational context without replacing the core demonstrations.

Panel cue — Reference slide. Open if the panel asks for detail on Application Requirements and Ten-Module Overview.

Transition — Next, introduce Complete System Architecture.

## 37. Complete System Architecture

Main point — Next.js proxies local REST to FastAPI. SQLite owns operational state.

Discussion — Use the editable diagram to distinguish local computation, the assistant boundary and pending full tool integration.

Panel cue — Reference slide. Open if the panel asks for detail on Complete System Architecture.

Transition — Next, introduce Frontend, Backend, REST API and Database Development.

## 38. Frontend, Backend, REST API and Database Development

Main point — A single API carries fixture state and keeps simulation decisions auditable.

Discussion — A single-user loopback demonstration is an explicit boundary. Real identity and production approval controls remain future work.

Panel cue — Reference slide. Open if the panel asks for detail on Frontend, Backend, REST API and Database Development.

Transition — Next, introduce Machine Learning and Supporting Tool Integration.

## 39. Machine Learning and Supporting Tool Integration

Main point — Implemented analytics and optional adapters have different validation states.

Discussion — The standalone runs do not prove website integration. The application serves offline scoped facts, and the n8n and Ollama end-to-end application integrations are pending.

Panel cue — Reference slide. Open if the panel asks for detail on Machine Learning and Supporting Tool Integration.

Transition — Next, introduce Executive Dashboard and Demand Forecasting.

## 40. Executive Dashboard and Demand Forecasting

Main point — Operational queues and a chronological forecast comparison share one local data source.

Discussion — Use the actual application captures. State the 6.61 versus 9.16 MAE comparison before moving to the policy baseline.

Panel cue — Reference slide. Open if the panel asks for detail on Executive Dashboard and Demand Forecasting.

Transition — Next, introduce Inventory Intelligence and Dynamic Reorder Calculations.

## 41. Inventory Intelligence and Dynamic Reorder Calculations

Main point — App policy treats the glove trigger and order-up-to target as different decisions.

Discussion — For the app, 120 on hand, 17.5 daily demand, eight days lead time and 60 safety units give trigger 200 and target 270. The app draft is 150, separate from the standalone 160.

Panel cue — Reference slide. Open if the panel asks for detail on Inventory Intelligence and Dynamic Reorder Calculations.

Transition — Next, introduce Replenishment Automation and Human Approval.

## 42. Replenishment Automation and Human Approval

Main point — SupplyChain IQ records a simulated approval against a named proposal revision.

Discussion — The application invalidates stale pending proposals on changes and never runs a real purchase. An n8n preview contract exists; live n8n delivery into this site is pending.

Panel cue — Reference slide. Open if the panel asks for detail on Replenishment Automation and Human Approval.

Transition — Next, introduce Warehouse Analytics and Supplier Performance.

## 43. Warehouse Analytics and Supplier Performance

Main point — Operating KPIs explain where an exception came from.

Discussion — Compare pick p90, storage load and receipt measures with their sample sizes. A supervisor or buyer decides whether to intervene.

Panel cue — Reference slide. Open if the panel asks for detail on Warehouse Analytics and Supplier Performance.

Transition — Next, introduce Route Optimisation and Logistics Visibility.

## 44. Route Optimisation and Logistics Visibility

Main point — Transport planning and shipment alerts use separate verified app exhibits.

Discussion — The route view compares 30 to 29 synthetic km under the exact fallback. The shipment view uses simulated event freshness; it is not live GPS.

Panel cue — 03:00–03:55. Show the app route and comparable synthetic distance. Identify the exact fallback and the blocked native host.

Transition — Next, introduce Predictive Maintenance and Equipment Monitoring.

## 45. Predictive Maintenance and Equipment Monitoring

Main point — The asset anomaly flag starts a technician’s investigation.

Discussion — Discuss seven detected injected anomalies and six false alerts across the synthetic holdout. Never imply a diagnosed failure or proven industrial accuracy.

Panel cue — 03:55–05:00. Point to the inspection alert and false alerts, summarise the four decisions and transition to the next department.

Transition — Next, introduce AI Operations Assistant.

## 46. AI Operations Assistant

Main point — The custom website retrieves source facts in offline mode today.

Discussion — The scoped record and missing-data response are verified. The local adapter exists but the standalone model evidence does not prove live website inference.

Panel cue — Reference slide. Open if the panel asks for detail on AI Operations Assistant.

Transition — Next, introduce End-to-End Application Demonstration.

## 47. End-to-End Application Demonstration

Main point — Follow gloves from app demand evidence to a simulated human-reviewed proposal.

Discussion — At 120 units show the 150-unit application draft. At 220 the application suppresses it. Use a disposable fixture if demonstrating live; otherwise use the verified captures.

Panel cue — Reference slide. Open if the panel asks for detail on End-to-End Application Demonstration.

Transition — Next, introduce Measuring Business Value and Verified Results.

## 48. Measuring Business Value and Verified Results

Main point — Report measured synthetic outcomes, then state what a real pilot would need.

Discussion — Do not claim ROI. Use matched comparison windows, service and inventory outcomes, and review the cost of false alarms.

Panel cue — Reference slide. Open if the panel asks for detail on Measuring Business Value and Verified Results.

Transition — Next, introduce Enterprise Implementation Roadmap, Security and Limitations.

## 49. Enterprise Implementation Roadmap, Security and Limitations

Main point — Separate verified local capabilities from the integration and security backlog.

Discussion — Use authenticated actors, approval expiry, traceable facts and private deployment. Native OR-Tools needs an approved runtime. Remaining independent inputs and app integration await Batch 02.

Panel cue — Reference slide. Open if the panel asks for detail on Enterprise Implementation Roadmap, Security and Limitations.

Transition — Next, introduce Conclusion: From AI Knowledge to Practical Implementation.

## 50. Conclusion: From AI Knowledge to Practical Implementation

Main point — A good decision links the business problem, verified evidence and accountable review.

Discussion — Recap forecasting, inventory control automation, routing and predictive maintenance. Transition to the next department at five minutes.

Panel cue — Reference slide. Open if the panel asks for detail on Conclusion: From AI Knowledge to Practical Implementation.

Transition — Invite panel questions.
