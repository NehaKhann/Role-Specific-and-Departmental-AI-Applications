# Batch 03 final handover

## Final result

The application, independent implementation evidence and canonical presentation are ready for local review. The standalone n8n branches are verified from owner-supplied screenshots. The website-to-n8n workflow hand-off remains open and the final tagged release is on hold.

## Acceptance gates

| Gate | Status | Evidence |
|---|---|---|
| 1. Live standalone n8n approval and rejection | PASS | Owner executed both branches. Execution 30 created simulated order SIM-PO-30 for 435 units. The rejection contained a null order. Both used verified Qwen 2.5 3B, simulation mode and no external order. |
| 2. n8n edge cases and website integration | PARTIAL | Isolated harness passed changed demand, healthy inventory, zero demand, invalid approval, model fallback and decision branches. App tests cover the authenticated read-only feed, stale and duplicate decisions and audit persistence. A live authenticated workflow consumer and writeback are not verified. |
| 3. Native OR-Tools | PASS | Ubuntu CI application run 48063745803 passed the mandatory native solver check. Windows Code Integrity blocked native extensions locally; the website identifies the exact fallback. |
| 4. Fleet and customer order management | PASS | Backend and browser ran saved orders, persisted exclusion, feasibility and recovery selection. Synthetic distances omit road, traffic and cost effects. |
| 5. Website Ollama and fallback | PASS | Browser test opened a live website response. Backend tests check unsupported model sources and deterministic read-only fallback. The standalone workflow output is separately recorded. |
| 6. Predictive maintenance | PASS | Browser started the simulator, injected abnormal readings, stopped it and acknowledged the recorded alert. Backend tests cover persistence, invalid readings, deduplicated alerts and review transitions. Physical sensors remain proposed. |
| 7. Notebooks and evidence | PASS | Existing notebook code and outputs were preserved. Forecast and maintenance verifiers reproduced the exported metrics, and the routing verifier checked six visits, vehicle loads and fleet alternatives. External panel access was not tested. |
| 8. Ten website modules | PASS | Browser smoke navigated all ten modules and tested core edit, review, fleet, monitoring, assistant and mobile flows against a disposable database. |
| 9. Presentation | PASS | Canonical PowerPoint retains 50 editable slides and 50 notes. All pages rendered via Artifact Tool for visual review. The PDF contains the same renders. Desktop PowerPoint was unavailable for compatibility testing. |
| 10. Testing, documentation and GitHub | PASS | 15 local tests, 13 passed and 2 native Windows skips. Evidence verifiers and presentation validator passed. Verified changes are committed and pushed to the existing private main branch. The tagged release remains on hold for Gate 2. |

## Verified values and evidence locations

- Standalone workflow. SIM-INV-30 contains five products, of which three are low and two healthy. The draft is 160 gloves, 155 goggles and 120 vests. Approval created SIM-PO-30. Rejection retained the draft and recorded no order. [Workflow and evidence index](../demos/n8n/README.md)
- Forecast. Standalone mean absolute errors were 5.66, 6.11 and 8.65 units. The seven-day forecast totals 576.19 units before rounding, and its 277-unit suggested order comes from that scenario. The website’s baseline 6.61 beats its model 9.16 on a separate holdout. [Forecast notebook and exports](../demos/forecasting/README.md)
- Routes. The six-customer, 27-crate fixture measured 45.17 km versus 36.20 km using rounded display values. Adding a third vehicle gives 31.32 km, while replacing one gives 36.20 km. [Routing notebook and exports](../demos/route-optimisation/README.md)
- Maintenance. The independent holdout has 37 true negatives, three false positives, zero false negatives and ten true positives. Accuracy 94%, recall 100%, precision 76.92%, F1 86.96%. [Maintenance notebook and exports](../demos/predictive-maintenance/README.md)
- [Standalone Ollama call and website evidence](../demos/ollama/README.md)

## Remaining website-to-n8n verification

The standalone workflow begins with a manual synthetic inventory input. The website exposes a bearer-protected, read-only proposal feed. No authenticated workflow consumer connects those two paths in the verified configuration, and a read of the feed does not approve or alter the application database. The live n8n API returned HTTP 401 on an unauthenticated request. Browser access previously could not attach to the signed-in editor.

To verify the boundary with a disposable application database, create a simulated proposal in the app and call the feed endpoint with the configured bearer token using a private local test. Confirm the proposal ID and revision agree with the app. An authenticated n8n test workflow can read that endpoint using a stored credential and retain the returned identifiers. Complete the application decision through its existing approval interface, then inspect the application audit. Do not use the standalone fixture’s decision to infer website writeback. End-to-end workflow-driven writeback would require a separately verified implementation.

## Presentation and panel sequence

- Slides 1–20 retain the operating narrative and model distinctions with practical examples.
- Slides 21–24 use the live workflow canvas, approval form and sanitised output excerpts.
- Slides 25–34 distinguish local language-model validation, capacitated routing, forecast evaluation, anomaly detection and commercial examples.
- Slides 35–47 explain the website and include refreshed forecast, fleet, monitoring and assistant screenshots. Slides 40, 43 and 44 give decision captions.
- Slides 48–50 summarise verified outcomes and the proposed physical equipment pipeline.

[Canonical PowerPoint](../presentation/output/Day_01_SupplyChain_IQ.pptx) · [PDF](../presentation/output/Day_01_SupplyChain_IQ.pdf) · [Source and evidence manifest](VISUAL_ASSET_MANIFEST.md) · [Five-minute plan and offline fallback](PRESENTATION_SEQUENCE.md)

See [Windows startup and the ten-module guide](USER_WALKTHROUGH.md). The review archive is local, and repository visibility and history were preserved. No release tag was created.
