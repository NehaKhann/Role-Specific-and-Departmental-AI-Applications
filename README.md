# SupplyChain IQ

**Day 01 · Role-Specific & Departmental AI Applications**

SupplyChain IQ is a local educational supply-chain prototype. It explores four departmental decisions through independent tool experiments and a custom website built with Next.js, FastAPI and SQLite.

## Departmental business requirements and AI concepts

| Decision | Business question | Method |
|---|---|---|
| Demand forecasting | How much demand should a planner prepare for? | Chronological supervised evaluation, lag features and simple forecast baselines |
| Inventory control | When should a buyer review a replenishment proposal? | Deterministic inventory rules, workflow automation and human approval |
| Route optimisation | Can the available fleet serve all selected orders? | Capacitated vehicle routing, feasibility checks and recovery alternatives |
| Predictive maintenance | Which equipment readings warrant an inspection? | Unsupervised anomaly detection and technician review |

See the [departmental requirements](documentation/DAY_01_MANDATORY_REQUIREMENTS.md) and [glossary](documentation/GLOSSARY.md).

## Independent hands-on implementations

The notebooks contain saved code, outputs and charts. The supporting directories contain the extracted evidence from the original archives. Panel members can inspect these artifacts directly in GitHub. Colab links require access to the private repository and, where prompted, GitHub authorisation in Colab.

| Existing tool explored | Notebook or implementation | Recorded synthetic result |
|---|---|---|
| Google OR-Tools | [Routing notebook](demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/supplychain-iq/blob/main/demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb) · [Charts and reproduction](demos/route-optimisation/README.md) | 45.17 to 36.20 km. Adding a third vehicle gave 31.32 km. |
| scikit-learn forecasting | [Demand notebook](demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/supplychain-iq/blob/main/demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb) · [Charts and reproduction](demos/forecasting/README.md) | Random Forest MAE 5.66 and RMSE 7.16 units. The seven-day scenario yields a 277-unit draft. |
| scikit-learn maintenance | [Maintenance notebook](demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb) · [Open in Colab](https://colab.research.google.com/github/NehaKhann/supplychain-iq/blob/main/demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb) · [Charts and reproduction](demos/predictive-maintenance/README.md) | Isolation Forest detected 10 injected anomalies with 3 false positives, 37 true negatives and 94% accuracy. |
| n8n | [Workflow export](demos/n8n/inventory-replenishment.workflow.json) · [Workflow architecture and verification](demos/n8n/README.md) | The isolated five-product test calculated 435 units. The owner verified both live standalone decisions. Approval created SIM-PO-30 for 435 units and rejection created no order. |
| Ollama | [Local inference record](demos/ollama/ollama-execution.json) · [Inference reproduction](demos/ollama/README.md) | The workflow request replay verified Qwen 2.5 3B output against the calculated inventory. |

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

See the [architecture](documentation/TECHNICAL_ARCHITECTURE.md), [application requirements](documentation/APPLICATION_REQUIREMENTS.md), and [Batch 02 handover](documentation/BATCH_02_HANDOVER.md).

## Presentation

[Editable 50-slide PowerPoint](presentation/output/Day_01_SupplyChain_IQ.pptx) · [PDF handout](presentation/output/Day_01_SupplyChain_IQ.pdf) · [Presenter notes](presentation/notes/PRESENTER_NOTES.md) · [Five-minute panel sequence](documentation/PRESENTATION_SEQUENCE.md)

The deck distinguishes departmental theory, independent tool evidence and the custom website.

## Installation and reproduction

From the repository root, use Python 3.12, uv and Node.js 22 or later. Install from the lockfiles where network access is approved.

```powershell
uv sync --locked --python 3.12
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

```powershell
uv run --no-sync python -m unittest discover -s application/tests -v
python scripts/verify-sklearn-evidence.py
node demos/route-optimisation/verify-evidence.cjs
node demos/n8n/verify-workflow.cjs
npm test
```

To rebuild the deck after provisioning the root Node dependencies, run `npm run generate`. See the [presentation strategy](documentation/PRESENTATION_STRATEGY.md) for the canonical source and review procedure.

## Limitations and future work

The datasets and purchasing actions are simulated. Route distances exclude road conditions and costs. Native OR-Tools passes in Ubuntu CI. Tested Windows systems where the native extension is blocked use a labelled exact fallback for the small fixture. Website stock-policy evidence and independent Colab results use different data. Both standalone branches have live evidence. A live authenticated website workflow consumer and writeback remain unverified.

See [final verification and remaining gates](documentation/BATCH_03_FINAL_HANDOVER.md), the [Windows user walkthrough](documentation/USER_WALKTHROUGH.md), [references](documentation/REFERENCES.md) and the [proposed five-day portfolio convention](documentation/PORTFOLIO_STRUCTURE.md).
