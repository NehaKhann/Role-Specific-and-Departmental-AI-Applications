# SupplyChain IQ

**Day 01 · Role-Specific & Departmental AI Applications**

SupplyChain IQ is a local educational supply-chain prototype. It explores four departmental decisions through independent tool experiments and a custom website built with Next.js, FastAPI and SQLite.

![SupplyChain IQ executive dashboard with synthetic operating queues](presentation/evidence/dashboard.png)

## Four departmental decisions

| Decision | Business question | Implementation and evidence |
|---|---|---|
| Demand forecasting | How much demand should a planner prepare for? | Chronological evaluation compares demand features and simple forecasts. [Website source](application/backend/analytics.py) ? [Notebook](demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb) |
| Inventory control | When should a buyer review a replenishment proposal? | Policy rules compute the draft and a human records the decision. [Website source](application/backend/operations.py) ? [n8n export](demos/n8n/inventory-replenishment.workflow.json) |
| Route optimisation | Can the available fleet serve all selected orders? | Capacitated routing checks feasibility and evaluates fleet alternatives. [Website source](application/backend/fleet.py) ? [Notebook](demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb) |
| Predictive maintenance | Which equipment readings warrant an inspection? | Isolation Forest flags unusual readings for a technician. [Website source](application/backend/monitoring.py) ? [Notebook](demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb) |

See the [departmental requirements](documentation/DAY_01_MANDATORY_REQUIREMENTS.md) and [glossary](documentation/GLOSSARY.md).

## Independent hands-on implementations

The notebooks contain saved code, outputs and charts. The supporting directories contain the extracted evidence from the original archives. Readers with repository access can inspect these artifacts in GitHub. Colab links require access to the private repository and, where prompted, GitHub authorisation in Colab.

| Existing tool explored | Notebook or implementation | Recorded synthetic result |
|---|---|---|
| Google OR-Tools | [Routing notebook](demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb) · [Charts and reproduction](demos/route-optimisation/README.md) | 45.17 to 36.20 synthetic km. A third vehicle gave 31.32 km. [Route comparison](demos/route-optimisation/03_manual_vs_optimized_routes.png) ? [Fleet results](demos/route-optimisation/06_dynamic_fleet_results.csv) |
| scikit-learn forecasting | [Demand notebook](demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb) · [Charts and reproduction](demos/forecasting/README.md) | Random Forest mean absolute error 5.66, seasonal naive 6.11, moving average 8.65. The seven-day scenario yields a 277-unit draft. [Metrics](demos/forecasting/08_model_comparison.csv) ? [Predictions](demos/forecasting/07_prediction_results.csv) ? [Chart](demos/forecasting/02_actual_vs_predicted.png) |
| scikit-learn maintenance | [Maintenance notebook](demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb) · [Charts and reproduction](demos/predictive-maintenance/README.md) | Isolation Forest detected 10 injected anomalies with 3 false positives, 37 true negatives and 94% accuracy. [Sensor data](demos/predictive-maintenance/05_testing_sensor_data.csv) ? [Confusion matrix](demos/predictive-maintenance/02_confusion_matrix.png) ? [Metrics](demos/predictive-maintenance/07_model_performance.csv) |
| n8n | [Workflow export](demos/n8n/inventory-replenishment.workflow.json) · [Workflow architecture and verification](demos/n8n/README.md) | The isolated five-product test calculated 435 units. The owner verified both live standalone decisions. Approval created SIM-PO-30 for 435 units and rejection created no order. [Manager form](presentation/evidence/n8n_manager_approval_form.png) ? [Live canvas](presentation/evidence/n8n_live_approval_workflow.png) ? [Approval](presentation/evidence/n8n_live_approval_final_report.png) ? [Rejection](presentation/evidence/n8n_live_rejection_final_report.png) |
| Ollama | [Local inference record](demos/ollama/ollama-execution.json) · [Inference reproduction](demos/ollama/README.md) | The workflow request replay verified Qwen 2.5 3B output against the calculated inventory. [Provider and read-only fallback](application/backend/providers.py) ? [Website inference](demos/ollama/website-assistant-execution.json) |

## Custom SupplyChain IQ website

The website uses a separate synthetic dataset. Its ten modules cover dashboard, demand forecasting, inventory intelligence, reorder approvals, warehouse, routing, maintenance, suppliers, shipments and assistant.

| Departmental application | Website evidence |
|---|---|
| Demand forecasting | [Actual against predicted demand](presentation/evidence/forecasting.png). The website’s holdout favoured the historical-average baseline. |
| Inventory control | [Inventory](presentation/evidence/inventory.png) and [simulated approval](presentation/evidence/approvals.png). The website scenario produced a 150-unit glove draft. |
| Route optimisation | [Fleet recovery](presentation/evidence/fleet-planner.png). Editable order selection, capacity and fleet availability are persisted. |
| Predictive maintenance | [Live synthetic monitoring](presentation/evidence/maintenance.png). The prototype scores readings and records technician review. |

Also see the [dashboard](presentation/evidence/dashboard.png), [actual live local assistant](presentation/evidence/assistant.png), and [complete visual manifest](documentation/VISUAL_ASSET_MANIFEST.md).

## System architecture

```mermaid
flowchart LR
  UI["Next.js · React"] -->|Loopback API| API["FastAPI"]
  API --> DB[("SQLite · records and audit")]
  API --> ML["scikit-learn · forecast and equipment scoring"]
  API --> ROUTE["OR-Tools · exact local fallback"]
  API --> GEN["Local Ollama · scoped answers"]
  API --> EVENT["Authenticated proposal feed"]
  EVENT -. "Full workflow hand-off pending" .-> N8N["n8n · human approval workflow"]
```

The stack uses TypeScript, React and Next.js for the interface, and Python, FastAPI and SQLite for the application and its data. See the [technical architecture](documentation/TECHNICAL_ARCHITECTURE.md).

## Presentation

[Editable 50-slide PowerPoint](presentation/output/Day_01_SupplyChain_IQ.pptx) · [PDF handout](presentation/output/Day_01_SupplyChain_IQ.pdf) · [Presenter notes](presentation/notes/PRESENTER_NOTES.md) · [Five-minute panel sequence](documentation/PRESENTATION_SEQUENCE.md)

The deck distinguishes departmental theory, independent tool evidence and the custom website.

## Installation and reproduction

From the Day 1 departmental folder, use Python 3.12, uv and Node.js 22 or later. Install from the lockfiles where network access is approved.

```powershell
uv sync --locked --python 3.12
npm.cmd ci --ignore-scripts --no-audit --no-fund
npm.cmd --prefix application/frontend ci --ignore-scripts --no-audit --no-fund
npm.cmd --prefix application/frontend run build
```

Start the API and website in separate terminals.

```powershell
# Terminal 1
$env:OMP_NUM_THREADS = '2'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101
# Terminal 2
npm.cmd --prefix application/frontend start
```

Open [the website](http://127.0.0.1:3100) or [API documentation](http://127.0.0.1:8101/docs). An optional local Ollama service with `SCIQ_OLLAMA_MODEL=qwen2.5:3b` enables live inference. Set `SCIQ_DB_PATH` before startup for an isolated database.

## Testing and validation

```powershell
uv run --no-sync python -m unittest discover -s application/tests -v
uv run --no-sync python scripts/verify-sklearn-evidence.py
node demos/route-optimisation/verify-evidence.cjs
node demos/n8n/verify-workflow.cjs
npm test
```

To rebuild the deck after provisioning the root Node dependencies, run `npm run generate`. See the [presentation strategy](documentation/PRESENTATION_STRATEGY.md) for the canonical source and review procedure.

The verified Batch 03 revision passed both GitHub checks. Windows ran 13 application tests successfully and skipped two native solver checks. Ubuntu CI ran the required native OR-Tools checks. [Application CI](https://github.com/NehaKhann/supplychain-iq/actions/runs/48067916895) ? [Presentation CI](https://github.com/NehaKhann/supplychain-iq/actions/runs/48067917030)

## Responsible use and limitations

The datasets and purchasing actions are simulated. Route distances exclude road conditions and costs. Native OR-Tools passes in Ubuntu CI. Tested Windows systems where the native extension is blocked use a labelled exact fallback for the small fixture. Website stock-policy evidence and independent Colab results use different data. The app records simulated review decisions and the assistant retrieves facts without approving orders. Both standalone branches have live evidence. A live authenticated website workflow consumer and writeback remain unverified.

## Repository navigation

| Location | Contents |
|---|---|
| [Application](application/) | Frontend, backend, schema and automated tests |
| [Hands-on evidence](demos/) | Notebooks, datasets, charts, workflow and inference outputs |
| [Presentation](presentation/) | Editable source, final files, notes and evidence |
| [Documentation](documentation/) | Technical architecture, [ten-module walkthrough](documentation/USER_WALKTHROUGH.md) and [audit](documentation/FINAL_GITHUB_AUDIT.md) |
- [Practical execution guide](../Practical-Execution-Guides/SupplyChain_IQ_Practical_Execution_Guide.pdf) for copyable Day 1 rehearsal scenarios.

The repository is private. The owner must grant access before panel members can open GitHub or its linked Colab notebooks.

For the latest website evidence and slide changes, see the [presentation synchronization report](documentation/PRESENTATION_SYNCHRONIZATION.md) and the [visual evidence manifest](documentation/VISUAL_ASSET_MANIFEST.md).

## Cinematic introduction

Play the [approved Day 1 cinematic introduction](presentation/videos/SupplyChain_IQ_Cinematic_Introduction.mp4) separately after slide 001, then continue on slide 002. The [production and playback notes](documentation/CINEMATIC_INTRODUCTION.md) document the eight source scenes, branding and original audio checks, and the route footage upscale.
