# Day 01 mandatory requirements traceability

The original departmental brief is **Supply Chain, Warehouse & Logistics: Demand forecasting, route optimization, inventory control automation, and predictive maintenance.** These four topics each require visible theory, independent tool evidence, custom application evidence and an explicit live speaking slot. Supplier performance, warehouse analytics, logistics visibility and the AI operations assistant support the four topics.

The interim deck now has fixed theory, independent-tool and custom implementation references. The [existing deck coverage matrix](DAY_01_TOPIC_COVERAGE_MATRIX.md) describes Batch 01.5 only.

| Mandatory subtopic | Revised theory slots and comparative question | Independent tool evidence to validate | Custom application and source | Current app test and exhibit evidence | Live coverage |
|---|---|---|---|---|---|
| Demand forecasting | 12–13. Compare fixed or historical-average planning with chronological ML evaluation. Explain horizons, leakage, MAE and planner review. | scikit-learn, 31–33. Forecast notebook, chronological split, synthetic inputs, benchmark, actual predictions and verified metrics. | Demand Forecasting (40). [analytics.py](../application/backend/analytics.py) `evaluate_forecast`, [planning.tsx](../application/frontend/app/planning.tsx) `Forecasting`. | [Tests](../application/tests/test_application.py) cover forecast reproducibility and demand edits. [App capture](../presentation/evidence/forecasting.png). Baseline MAE 6.61 and ML MAE 9.16 units on the app fixture. | 02:00–03:00 on slide 32. Explain baseline versus ML and link forecast to stock decisions. |
| Route optimization | 17. Compare a fixed route with constrained search. Explain objective, distance/time matrix, load, shift bounds and operational feasibility. | Google OR-Tools, 28–30. [Colab notebook, datasets and checks](../demos/route-optimisation/README.md) verify the saved 45.17 to 36.20 km comparison and fleet recovery. | Route Optimisation (44). [analytics.py](../application/backend/analytics.py) `solve_route`, [execution.tsx](../application/frontend/app/execution.tsx) `Routing`. | [Tests](../application/tests/test_supporting_tools.py) cover feasibility and saved simulation. [Fleet planner capture](../presentation/evidence/fleet-planner.png). Windows uses exact enumeration when native loading is blocked. | 03:00–03:55 on slide 44. Show one route comparison and the active engine. |
| Inventory control automation | 14–15. Compare manual or fixed thresholds with forecast-based reorder points, safety stock, exception reporting and human approval. | n8n, 21–24, and Ollama, 25–27. Exported replenishment workflow, dynamic thresholds, report, approval branch, API trace and verified grounded Ollama output. | Inventory Intelligence and Replenishment Automation (41–42, 47). [operations.py](../application/backend/operations.py) `inventory` and `proposals`, [main.py](../application/backend/main.py) for REST and review, [planning.tsx](../application/frontend/app/planning.tsx) `InventoryView` and `Reorders`. | [Tests](../application/tests/test_application.py) cover approval persistence, idempotency and stale decisions. [Inventory](../presentation/evidence/inventory.png) and [approval](../presentation/evidence/approvals.png) captures. The approval is simulated. The optional n8n feed was API-tested. Live scoped Ollama inference passed. Workflow consumption remains pending. | 00:35–02:00 on slide 24. Present the standalone 435-unit result and decision evidence; retain the 150-unit app draft on slide 42 as reference. |
| Predictive maintenance | 19. Compare calendar-based inspection and reactive repairs with condition monitoring. Explain anomaly scoring, holdout evaluation, false alerts and technician sign-off. | scikit-learn, 31–33. Independent anomaly notebook, holdout design, detections, false alerts and operating limitations. | Predictive Maintenance (45). [analytics.py](../application/backend/analytics.py) `equipment_score`, [execution.tsx](../application/frontend/app/execution.tsx) `Maintenance`. | [Tests](../application/tests/test_application.py) cover the equipment holdout. [App capture](../presentation/evidence/maintenance.png). Seven injected anomalies detected and six false alerts across 75 app holdout readings. | 03:55–05:00 on slide 45. Show an alert, false-alert cost and the inspection decision. |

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

Use the [application test report](BATCH_01_TEST_REPORT.md) for app evidence and the [Batch 02 integration plan](BATCH_02_TOOL_INTEGRATION_MAP.md) for independent evidence intake. The presenter will supply the independent materials. The interim deck includes standalone n8n and Ollama evidence. The supplied independent OR-Tools results have been reconciled. Revised live n8n form branches and screenshots, n8n consumption of the app feed and independent scikit-learn evidence remain pending.

In the master deck, slide 47 connects forecast, inventory review, routing and equipment decisions using app captures. Slide 24 keeps the independent 435-unit result separate from the app policy, and slide 26 uses the verified PowerShell REST response.

## Supporting tools milestone

The milestone records the verified Colab routing evidence, website fleet simulation, scoped live Ollama inference, and remaining authenticated n8n verification. [Milestone record](SUPPORTING_TOOLS_MILESTONE.md).
