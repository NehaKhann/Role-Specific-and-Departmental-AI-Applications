# Application requirements

The following requirements are proposed for one local synthetic-data application. Operators include a planner, warehouse supervisor, dispatcher, maintenance lead, buyer and approver.

| Module | Workflow and acceptance evidence |
|---|---|
| Executive dashboard | Show dated KPIs and link each exception to its source. |
| Demand forecasting | Score an historical-average baseline and an ML regression model on identical future origins. Display MAE, bias and calibrated coverage where evidence permits. |
| Inventory intelligence | Reconcile movements to an as-of position and flag shortage or excess using explicit policy. |
| Reorder recommendations and approval automation | Recompute on changed historical demand or stock. Record simulated decisions with actor, revision and rationale. Reject stale and duplicate state transitions safely. |
| Warehouse intelligence | Summarise queue age, scan coverage and p90 cycle time by shift and zone. |
| Delivery route optimisation | Compare feasible plans under identical stop, capacity and time constraints. Surface timeouts and infeasibility. |
| Predictive maintenance | Show alert evidence, precision and actionable lead time. Send inspection candidates for review. |
| Supplier performance | Show OTIF, lead time, rejection rate and eligible counts with date ranges. |
| Logistics visibility | Reconcile simulated milestones and identify stale or out-of-order updates. |
| AI operations assistant | Answer with authorised data, source IDs and as-of times, separate recommendations, and abstain if information is missing. |

## Glove policy

Industrial Safety Gloves is synthetic. At an estimated 210 units over 12 days, the planning rate is 17.5 units/day. An eight-day lead time gives 140 expected units. Safety stock is 60, so reorder at position ≤ 200. The order-up-to target is 210 + 60 = 270. With 120 on hand, zero open receipts and zero backorders, position is 120. Assume unit lots and no minimum. Propose 150 units. Coverage is 120 ÷ 17.5 ≈ 6.9 days, shorter than lead time. Escalate the pre-receipt gap separately from approval. A change to 220 suppresses this draft under the same policy.

## Acceptance boundaries

Use one application and related synthetic records. Validate units, date cutoffs and missing values. Keep approval simulated and capture repeated callbacks, stale snapshots, invalid credentials, and rollback behaviour in integration tests. Test offline provider failure and absence of paid APIs.
