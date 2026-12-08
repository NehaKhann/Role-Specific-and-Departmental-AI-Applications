# Batch 02 handover

## Verified application changes

Demand Forecasting keeps its chronological holdout, reproducible baseline, model comparison and editable demand history. It now exposes root mean squared error, the lowest-error method and a date filter for the displayed history. The existing inventory policy remains a separate operational rule that uses lead time, safety stock, incoming stock and backorders.

Fleet Planning saves capacity, demand and availability from the fleet form in SQLite. The form can add and remove vehicles within the six-vehicle cap. It persists up to four selected or excluded delivery orders with editable coordinates and quantities, recalculates a synthetic distance matrix, reports unassigned demand when a plan fails, evaluates available spares, and saves a feasible simulated selection. The original three-stop inputs retain their original matrix for reproducibility.

Equipment Monitoring registers or updates assets, validates and scores simulated readings with a freshly trained Isolation Forest, stores scores and readings, and permits one open alert per asset. The browser simulator caps a run at 12 readings. Technician acknowledgement, investigation and resolution write persistent review records.

The Operations Assistant retrieves source records from inventory, warehouse, suppliers, fleet, delivery and maintenance views. The provider chooses a prevalidated action. Application records populate the displayed facts. Cloud is an optional adapter boundary. The browser test captured live local inference and the backend suite verified deterministic fallback.

Inventory, executive dashboard, approvals, warehouse, suppliers and shipments retain their existing workflows. The browser test visited every module and exercised stock edits, simulated approval, fleet selection, live equipment review, live assistant inference and mobile layout.

## Independent evidence and slide mapping

| Slides | Evidence |
|---|---|
| 21–24 | Tracked n8n export, calculated 435 units, isolated decision tests |
| 25–27 | Local Ollama response, numerical reconciliation and explanatory integration diagram |
| 28–30 | Original Colab and charts, 45.17 to 36.20 km, 31.32 km add and 36.20 km replacement |
| 31–32 | Original forecasting Colab and exports, Random Forest 5.66 MAE and 7.16 RMSE, seven-day total 576.19 and 277-unit draft |
| 33 | Original maintenance Colab, 37 true negatives, 3 false positives, 0 false negatives, 10 true positives, 94% accuracy |
| 35–44 | Custom app architecture and captures, including fleet selection and separate 150-unit glove draft |
| 45–47 | Actual simulated reading with acknowledged alert and live local assistant inference |

The three notebooks preserve original code and saved outputs, with added Markdown interpretation and reproduction notes. The maintenance notebook uses its canonical filename. The 36 extracted evidence files matched their programme-folder ZIP entries. The archive's serialized model was excluded and never opened. Review the [glossary](GLOSSARY.md), [references](REFERENCES.md) and [timed five-minute sequence](PRESENTATION_SEQUENCE.md).

## Acceptance gates

| Gate | Status | Evidence and outstanding work |
|---|---|---|
| 1. n8n | BLOCKED | Public API returned 401. Local editor automation could not attach because the browser host and Windows input pipe were unavailable. Isolated tests passed. Actual approval, rejection, screenshots and end-to-end app triggering/writeback are outstanding. |
| 2. OR-Tools | PASS | Previous Ubuntu Actions run 47982714601 passed required native application tests. Local Windows Code Integrity blocked the extension. Colab evidence and Windows exact fallback are separately labelled. |
| 3. Dynamic fleet | PASS | Persistent vehicle and order edits, adjustable locations and quantities, order selection, route recalculation, failed-plan unassigned demand, spare recovery and simulated manager selection. The small fixture solves whole plans and caps the search at four orders and six vehicles. |
| 4. Ollama | PASS | Browser captured actual Qwen 2.5 3B website inference. Test suite exercised unsupported record references and offline handling. No autonomous write or approval is available. |
| 5. Maintenance | PASS | Database-backed equipment and live synthetic sensor scoring, deduplicated alerts and persistent acknowledgement. Historical trend chart currently displays temperature. |
| 6. Independent evidence | PARTIAL | Both scikit-learn packages and routing evidence reconciled. Revised live n8n evidence remains outstanding. |
| 7. Visuals | PARTIAL | Canonical deck uses original Colab graphs, editable charts and diagrams, and actual site browser captures. Authenticated n8n screenshots remain outstanding. |
| 8. Presentation | PASS | Canonical 50-slide PowerPoint and PDF, 50 notes and full contact sheet. Rendered through the local Artifact Tool, visually inspected, and PDF checked against the slide PNGs. |
| 9. Website | PARTIAL | All ten modules passed the browser smoke. Local backend suite passed 13 tests with two native Windows skips. Integrated n8n workflow and broader user acceptance scenarios remain open. |
| 10. Repository | PASS | Existing private repository, documented source, original evidence, reproducible tests and canonical presentation files. |

No real purchase orders are configured. Routes use synthetic distances and do not measure operational savings. The maintenance model does not estimate remaining equipment lifespan. Future Batch 03 release verification and rehearsal are separate.

## Start locally

From the canonical repository with installed dependencies, run these commands in separate PowerShell terminals. Start the existing local Ollama service separately for live inference, using the installed qwen2.5:3b model.

```powershell
$env:OMP_NUM_THREADS = '2'
$env:SCIQ_OLLAMA_MODEL = 'qwen2.5:3b'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101
```

```powershell
npm.cmd --prefix application/frontend run build
npm.cmd --prefix application/frontend start
```

Open http://127.0.0.1:3100. To run without a local model, leave the model environment variable unset and use the labelled read-only facts response.

```powershell
uv run --no-sync python -m unittest discover -s application/tests -v
python scripts/verify-sklearn-evidence.py
node demos/route-optimisation/verify-evidence.cjs
node demos/n8n/verify-workflow.cjs
npm test
```

## Superseding evidence

The [Batch 03 final handover](BATCH_03_FINAL_HANDOVER.md) records the owner’s subsequent live standalone n8n tests and the remaining website hand-off gate.
