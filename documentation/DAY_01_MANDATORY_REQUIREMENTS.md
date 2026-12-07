# Day 01 mandatory requirements traceability

The original departmental brief is **Supply Chain, Warehouse & Logistics: Demand forecasting, route optimization, inventory control automation, and predictive maintenance.** These four topics each require visible theory, independent tool evidence, custom application evidence and an explicit live speaking slot. Supplier performance, warehouse analytics, logistics visibility and the AI operations assistant support the four topics.

Theory bands below are provisional within Part 2. Independent tool ranges are fixed. The final custom software slide numbers within 35–47 await the consolidated slide plan. The [existing deck coverage matrix](DAY_01_TOPIC_COVERAGE_MATRIX.md) describes Batch 01.5 only.

| Mandatory subtopic | Revised theory slots and comparative question | Independent tool evidence to validate | Custom application and source | Current app test and exhibit evidence | Live coverage |
|---|---|---|---|---|---|
| Demand forecasting | 8–10. Compare fixed or historical-average planning with chronological ML evaluation. Explain horizons, leakage, MAE and planner review. | scikit-learn, 31–33. Forecast notebook, chronological split, synthetic inputs, benchmark, actual predictions and verified metrics. | Demand Forecasting. [analytics.py](../application/backend/analytics.py) `evaluate_forecast`, [planning.tsx](../application/frontend/app/planning.tsx) `Forecasting`. | [Tests](../application/tests/test_application.py) cover forecast reproducibility and demand edits. [App capture](../presentation/evidence/forecasting.png). Baseline MAE 6.61 and ML MAE 9.16 units on the app fixture. | 00:25–01:30. Explain baseline versus ML and link forecast to stock decisions. |
| Route optimization | 11–13. Compare a fixed route with constrained search. Explain objective, distance/time matrix, load, shift bounds and operational feasibility. | Google OR-Tools, 28–30. Native solver inputs, approved runtime, execution output, map, benchmark and feasibility checks. | Route Optimisation. [analytics.py](../application/backend/analytics.py) `solve_route`, [execution.tsx](../application/frontend/app/execution.tsx) `Routing`. | [Tests](../application/tests/test_application.py) cover route feasibility and native availability. [App capture](../presentation/evidence/routing.png). The 30-to-29 km app result is exact enumeration. Native Windows execution remains blocked. | 02:35–03:25. Show one route comparison and the active engine. |
| Inventory control automation | 14–16. Compare manual or fixed thresholds with forecast-based reorder points, safety stock, exception reporting and human approval. | n8n, 21–24, and Ollama, 25–27. Exported replenishment workflow, dynamic thresholds, report, approval branch, API trace and verified grounded Ollama output. | Inventory Intelligence and Replenishment Automation. [operations.py](../application/backend/operations.py) `inventory` and `proposals`, [main.py](../application/backend/main.py) for REST and review, [planning.tsx](../application/frontend/app/planning.tsx) `InventoryView` and `Reorders`. | [Tests](../application/tests/test_application.py) cover approval persistence, idempotency and stale decisions. [Inventory](../presentation/evidence/inventory.png) and [approval](../presentation/evidence/approvals.png) captures. The approval is simulated. n8n delivery and live inference remain pending. | 01:30–02:35. Show the glove case from trigger to the 150-unit simulated draft and review. |
| Predictive maintenance | 17–19. Compare calendar-based inspection and reactive repairs with condition monitoring. Explain anomaly scoring, holdout evaluation, false alerts and technician sign-off. | scikit-learn, 31–33. Independent anomaly notebook, holdout design, detections, false alerts and operating limitations. | Predictive Maintenance. [analytics.py](../application/backend/analytics.py) `equipment_score`, [execution.tsx](../application/frontend/app/execution.tsx) `Maintenance`. | [Tests](../application/tests/test_application.py) cover the equipment holdout. [App capture](../presentation/evidence/maintenance.png). Seven injected anomalies detected and six false alerts across 75 app holdout readings. | 03:25–04:15. Show an alert, false-alert cost and the inspection decision. |

For **each row**, check the final deliverables for all nine items:

1. Business problem and operational context.
2. Traditional approach and its limitations.
3. Relevant AI techniques and theory.
4. Existing tool capabilities.
5. Independently implemented practical workflow.
6. Actual screenshots or notebook evidence and verified results.
7. SupplyChain IQ implementation.
8. Technical architecture and workflow.
9. Business benefits, limitations and human oversight.

Use the [application test report](BATCH_01_TEST_REPORT.md) for app evidence and the [Batch 02 integration plan](BATCH_02_TOOL_INTEGRATION_MAP.md) for independent evidence intake. The presenter will supply the independent materials. All four independent evidence checks remain pending until then. Replace provisional slide numbers with verified locations after the consolidated slide plan is approved.
