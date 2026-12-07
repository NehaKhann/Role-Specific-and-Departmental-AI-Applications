# 30-minute Day 01 panel sequence

> Historical Batch 01.5 deck-validation baseline. For the final Day 01 five-minute live plan and revised section ranges, use [Canonical presentation strategy](PRESENTATION_STRATEGY.md).

The core selects 18 of the 50 slides. Explain the concepts, give independent tool practice an explicit slot, then transition to the custom software. Reserve the other slides for questions.

| Clock | Slides | Segment | Presenter action |
|---|---|---|---|
| 00:00–05:00 | 1, 3, 8 | Business context and theory | Follow the supplier-to-customer chain, distinguish AI and computation, and ask what makes a route feasible. |
| 05:00–10:00 | 12, 16, 19, 28 | Demo 1 / independent tool evidence slot | Present an approved, independently verified n8n or OR-Tools run if supplied. Current fallback is an exhibit-led walkthrough of the inputs, constraints, expected evidence and validation, followed by the separate verified app forecast chart. Keep the provenance of each explicit. |
| 10:00–14:00 | 22, 38, 39 | Policy and custom software | Explain the trigger versus target, then show where the custom UI, API, state and integrations sit. |
| 14:00–22:00 | 45, 46, 23 | Demo 2 / glove stock and approval | Open the local dashboard, check the forecast evidence, change on-hand stock to 220 and confirm suppression. Restore a fresh fixture to 120, create the 150-unit proposal and record a simulated approval. Explain the pre-receipt coverage gap. |
| 22:00–27:00 | 34, 43, 47 | Demo 3 / factual assistant | Compare injected anomalies and false alerts, then ask the assistant about gloves and an unknown SKU. Show the verified offline facts and missing-data response. Use a verified independent Ollama run only when available. |
| 27:00–30:00 | 49, 50 | Measurement, close and questions | Use one minute to name operational comparison measures, then take two minutes of questions. |

Allow for transitions inside each window. If time is tight, summarise slide 3 in a sentence. Use a disposable scenario database for the live approval, and use the captured slides if either local service is unavailable. Keep independent executions distinct from the SupplyChain IQ software demonstrations.
