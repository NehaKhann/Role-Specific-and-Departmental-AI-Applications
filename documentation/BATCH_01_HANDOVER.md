# SupplyChain IQ / Batch 01 handover

## Executive summary

Levels 1–3 were completed. Level 4 delivered the integrated local site and verified all ten browser views. Native OR-Tools execution remains blocked by Windows Code Integrity. The application reports that condition and uses exact enumeration on the fixed three-stop fixture. Full Batch 01 acceptance remains open on the native-solver gate.

The application uses reproducible synthetic data. The reference deck retains its illustrative figures and proposal-era narration. The results below came from the running Batch 01 application.

## Module status

| Module | Result |
|---|---|
| Executive dashboard | Verified. Combines live SQLite aggregates for inventory, approval queue, demand, shipments, suppliers and equipment. |
| Demand forecasting | Verified. Configurable 1–28-day horizon, historic demand edits, chronological backtests and actual-versus-predicted chart. |
| Inventory intelligence | Verified. SKU/risk filtering, saved on-hand edits, baseline-driven risk, coverage, safety stock and trigger. |
| Reorder recommendations | Verified. Create, approve, reject and audit simulated decisions. Stale drafts are invalidated when the related SKU changes. n8n event preview is implemented. |
| Warehouse intelligence | Verified. Shared inventory by zone, utilisation, on-time pick fraction and p90 pick duration from synthetic records. |
| Route optimisation | Fallback verified, native execution blocked. OR-Tools is implemented as the first-choice adapter. The route view identifies its active engine. |
| Predictive maintenance | Verified. Actual per-asset Isolation Forest scoring and labelled synthetic holdout evaluation. |
| Supplier performance | Verified. Receipt-line OTIF, mean lead time, rejected-unit rate and explained risk score. |
| Logistics visibility | Verified. Simulated event recording, milestone histories and overdue flags. |
| AI operations assistant | Verified offline facts, source validation and abstention. Ollama adapter and cloud-provider interface are present. Live inference remains unavailable here. |

## Contents

- `application/backend` has FastAPI endpoints, SQLite initialisation, operations and compute services.
- `application/frontend` has the Next.js and Tailwind app and npm lock.
- `application/tests` holds backend integration and browser smoke checks.
- `presentation` contains source, notes, previews, PPTX and PDF.
- `documentation` contains [test results](BATCH_01_TEST_REPORT.md), [screenshots](screenshots), design decisions and requirements.
- `review/SupplyChain_IQ_Batch_01_Review.zip` is the local sanitised review copy.

## Install and start

Run from the repository root with Python 3.12, uv, and Node.js 22 or later.

```powershell
uv sync --locked --python 3.12
npm.cmd --prefix application/frontend ci --ignore-scripts --no-audit --no-fund
npm.cmd --prefix application/frontend run build
```

Start these in separate PowerShell terminals from the same repository root.

```powershell
# API terminal
$env:OMP_NUM_THREADS = '2'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101

# Frontend terminal
npm.cmd --prefix application/frontend start
```

The app is at [127.0.0.1:3100](http://127.0.0.1:3100) and interactive API documentation is at [127.0.0.1:8101/docs](http://127.0.0.1:8101/docs). First startup initialises the database at `application/data/supplychain_iq.db`. To initialise ahead of startup, run `uv run --no-sync python -m application.backend.db`. Set `SCIQ_DB_PATH` to a new disposable file before starting the API for a fresh demonstration.

## Tests and measured results

```powershell
$env:OMP_NUM_THREADS = '2'
uv run --no-sync python -m unittest discover -s application/tests -v
npm.cmd --prefix application/frontend run build
npm.cmd --prefix application/frontend run typecheck
npm.cmd test
```

Backend tests recorded 8 passes and 1 native-solver skip. Both frontend checks passed. A separate Playwright run with installed Chromium verified all ten desktop views, the glove stock edit and approval, assistant offline facts, and dashboard width at 390 pixels. The browser runner needs an available Playwright package and Chromium executable, set by `SCIQ_CHROMIUM`. Run `node application/tests/browser-smoke.cjs` against a fresh disposable DB and the running services. The case writes synthetic approval records and screenshots.

### Forecasting and replenishment

With four non-overlapping, chronological 12-day origins, the 28-day historical-average baseline achieved **6.61 units MAE** and the scikit-learn regressor **9.16**. At the final origin, baseline forecast was 210 units and ML 214.90. The historical-average baseline was more accurate in this fixture. This small evaluation does not establish general performance.

Reorder policy uses the 12-day baseline regardless of the forecast view's exploratory horizon. The daily rate is 17.5, lead time eight days and buffer 60. Reorder point is 200 and target 270. At 120 on hand and no inbound or backorders, the recommendation is 150 and estimated coverage 6.86 days. Moving on-hand stock to 220 suppresses the recommendation. Increasing the final historical observation by 28 units produces a 222-unit baseline and 162-unit draft at 120 stock.

### Route and equipment

The default fixture used 9 crates, a 10-crate vehicle and a 120-minute shift. Exact enumeration found 29 synthetic km and 73 minutes versus 30 km and 75 minutes for the conventional route. The feasibility checks also rejected capacity 8 and a 70-minute shift. These are fallback results.

| Asset | Holdout days | Injected | Detected | False alerts | Precision | Recall |
|---|---:|---:|---:|---:|---:|---:|
| Conveyor CV-12 | 25 | 3 | 3 | 4 | 0.429 | 1.000 |
| Dock motor DM-07 | 25 | 2 | 2 | 1 | 0.667 | 1.000 |
| Forklift FL-04 | 25 | 2 | 2 | 1 | 0.667 | 1.000 |

The equipment model fitted the first 45 days for each asset. The injections were deliberately pronounced and this run does not validate industrial failure prediction.

## Architecture and security

See [ADR 0002](decisions/0002-batch-01-runtime.md). FastAPI owns simulation state and writes decisions and audit events atomically. A source revision prevents a stale decision. SQLite and the API are local; there is no authentication or real actor provisioning for this demo. Keep both services on loopback. The assistant has no write tool, cloud credentials or enabled cloud adapter. Any eventual live model recommendation needs human review. Model citations are accepted only if they reference supplied record IDs. Programme documentation and data fixtures use synthetic business records.

## Known limitations, blocked and pending work

- Native OR-Tools 9.15.6755 installed successfully. Windows Code Integrity event 3033 blocked its native extension because it did not meet the Enterprise signing level. Completing acceptance requires a policy-approved runtime or an approved environment where the native extension loads, followed by the native smoke test.
- Ollama was unavailable in this environment. Batch 02 can verify an approved installed model, test provider failure scenarios and implement authenticated n8n delivery. The application currently has a local Ollama adapter and a previewable n8n contract.
- The workflow is a single-user simulation. Any rollout beyond loopback requires a new security review, authorisation, identity controls and realistic data validation.
- External deck review, custom media, integration of application evidence into slides, full QA and rehearsal remain pending. Actual screenshots were captured here to support that later review. No release or external publication was created.

## Presentation and Git

The validator confirmed exactly 50 editable slides, 50 embedded notes, the chart workbook, synthetic captions, and a continuous 30-minute selection of 18 slides. All 50 slide previews were rendered and visually reviewed during deck production, with the corrected architecture slide rechecked. Desktop PowerPoint's rendering engine was unavailable. The PDF is a 50-page raster handout matched to the slide renders.

Local commits include `c41b53d` for the initial deck and repository, `665434a` for the integrated application, and a documentation commit for the handover and screenshot evidence. No remote was configured. The distribution omits Git metadata, installed dependencies, local databases, model weights, real environment files and caches.
