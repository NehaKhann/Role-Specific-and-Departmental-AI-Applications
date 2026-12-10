# Day 1 live demo prompts and synthetic inputs

Use these examples with the repository’s seeded records. Published captures reflect the recorded runs. The application and each standalone experiment use separate data.

## n8n and Ollama · slides 022–027

Start the existing local workflow manually. The five synthetic products return three flagged items and 435 units (gloves 160, goggles 155, vests 120). In the approval form, enter a fictional reviewer name and select **Approve**. In a separate run select **Reject** and enter the observed rejection comment.

```text
Replenishment rejected pending budget review.
```

The observed approval created SIM-PO-30. Rejection returned no purchase order. To test recalculation in isolation, change SKU-001 daily demand from 20 to 25. The glove recommendation changes from 160 to 220 and the total from 435 to 495.

The original n8n prompt prefix below is followed immediately by the workflow-generated source JSON. Copy the complete HTTP node expression from the workflow export for execution. The source JSON includes counts, calculated urgent item IDs, and each recommended stock-keeping unit’s quantity, coverage days and lead time.

```text
You are reviewing synthetic inventory. Copy the numeric facts exactly. Return one JSON object with keys totalProducts, lowStockProducts, healthyProducts, totalOrderQuantity, orders, urgentSkus and managementAction. orders is an array of {sku, quantity}; urgentSkus must be copied exactly from calculatedUrgentSkus. managementAction is one of "Review supplier lead times", "Prioritise urgent stock", or "Review replenishment with manager". Return no other prose. Source:
```

The standalone call used `qwen2.5:3b` in JSON mode. The accepted output matched quantities and urgent items SKU-001 and SKU-003. The rejected output omitted one urgent item, causing deterministic fallback. The authoritatively calculated order is unchanged by model prose. See the [workflow export](../demos/n8n/inventory-replenishment.workflow.json), [n8n reproduction](../demos/n8n/README.md), [accepted output](../demos/ollama/ollama-execution.json) and [rejected output](../demos/ollama/ollama-validation-rejected.json).

## Mathematical optimisation and scikit-learn · slides 028–033

These notebooks use structured inputs.

| Slide | Inputs | Expected evidence |
| --- | --- | --- |
| 029–030 | Depot, six customers, 27 crates, two vans with 15 crates each and the notebook distance matrix. Test overload and fleet recovery. | 11/16 crates infeasible. A feasible manual assignment is 45.17 km and the solver plan is 36.20 km. A third van gives 31.32 km. A replacement restores 36.20 km. |
| 032 | 180 synthetic demand days, 173 usable rows, earliest 138 for training and next 35 for testing. Run the seven-day forecast with 50 safety units and 350 on hand. | Random Forest produces 5.66 units mean absolute error and 7.16 root mean squared error. Forecast total 576.19, rounded up to 577 for a 277-unit order review. |
| 033 | Temperature, vibration and current. Train on 200 normal readings, then test 40 normal readings and 10 injected anomalies. | 37 correctly normal, three false alerts, no missed anomalies and ten correctly detected anomalies. Review false alerts before arranging maintenance. |

Notebook inputs, outputs and reproducibility instructions are in the [routing](../demos/route-optimisation/README.md), [forecasting](../demos/forecasting/README.md) and [maintenance](../demos/predictive-maintenance/README.md) folders.

## Website assistant · slide 046

In AI Operations Assistant, select GLV-101 and enter the existing example.

```text
Why are Industrial Safety Gloves flagged?
```

The live [website API response](../demos/ollama/website-assistant-execution.json) cites 120 units on hand, a 200-unit trigger and a 150-unit simulated recommendation for the website fixture. The analyst should review the stock record and proposal. The simulated standalone n8n approval uses different quantities and identifiers. See the [walkthrough](USER_WALKTHROUGH.md) for the remaining modules.
