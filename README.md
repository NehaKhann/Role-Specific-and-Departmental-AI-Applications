# SupplyChain IQ

**Industrial Intelligence / Day 01**

AI-powered supply chain intelligence platform integrating predictive machine learning, mathematical optimisation, workflow automation and local generative AI.

SupplyChain IQ explores how a planner can act on demand, stock and operational signals before a disruption becomes a missed delivery. It is the Day 1 flagship for *Role-Specific & Departmental AI Applications*.

## Status

The refined editable 50-slide deck includes actual captures from all ten local modules and verified synthetic forecast, inventory, route and maintenance evidence. The panel runbook separates technical theory, independent tool practice and the custom SupplyChain IQ application. Windows signing policy blocked native OR-Tools on the tested host. The route view identifies its exact three-stop enumeration fallback. The independent n8n workflow and recorded local Ollama response appear in the interim deck. Final live form-branch checks and full website integration are pending.

## Application modules

| Area | Modules |
|---|---|
| Planning | Executive dashboard, demand forecasting, inventory intelligence |
| Execution | Reorder recommendations and approval automation, warehouse intelligence, delivery route optimisation |
| Monitoring | Predictive maintenance, supplier performance, logistics visibility |
| Assistance | AI operations assistant |

The local stack uses Next.js, React, TypeScript, Tailwind CSS and Canvas charts, with REST to FastAPI and SQLite. pandas and NumPy prepare data, scikit-learn estimates demand and monitors equipment, and the route service selects native OR-Tools when loadable. An event contract is ready for n8n. The assistant has an Ollama adapter, provider interface and an offline read-only view.

## Architecture and panel demonstration

```mermaid
flowchart LR
  UI["Next.js · React"] -->|Local REST| API["FastAPI"]
  API --> DB[("SQLite · synthetic data")]
  API --> ML["scikit-learn · forecast and anomalies"]
  API --> ROUTE["OR-Tools adapter · exact fixture fallback"]
  API --> FACTS["Read-only facts · Ollama adapter"]
  API --> EVENTS["Simulated approval audit · n8n event preview"]
```

Follow the Industrial Safety Gloves exception from a dated forecast and stock-risk calculation to a reviewed 150-unit simulated draft. Then inspect the route footprint and ask the assistant to explain the source facts.

| Verified synthetic evaluation | Result |
|---|---|
| Forecasting | Four 12-day held-out origins. Historical-average MAE 6.61 units; ML MAE 9.16. |
| Routing | Exact enumeration reduced the fixed three-stop route from 30 to 29 synthetic km and 75 to 73 minutes. Native OR-Tools execution remains blocked on the tested Windows host. |
| Maintenance | Isolation Forest detected seven injected anomalies with six false alerts across 75 holdout readings. |

[Editable PowerPoint](presentation/output/Day_01_SupplyChain_IQ.pptx) · [PDF handout](presentation/output/Day_01_SupplyChain_IQ.pdf) · [Refinement handover](documentation/BATCH_01_PRESENTATION_REFINEMENT.md) · [Independent tool evidence plan](demos/README.md)

## Run the application

From the repository root, use Python 3.12, uv and Node.js 22 or later. Provision the locked dependencies with approved network access.

```powershell
uv sync --locked --python 3.12
npm.cmd --prefix application/frontend ci --ignore-scripts --no-audit --no-fund
npm.cmd --prefix application/frontend run build
```

Start the API and frontend in separate terminals from the repository root.

```powershell
# Terminal 1
$env:OMP_NUM_THREADS = '2'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101
# Terminal 2
npm.cmd --prefix application/frontend start
```

Open [the application](http://127.0.0.1:3100) or [the API docs](http://127.0.0.1:8101/docs). The API seeds the default database on first run. Set `SCIQ_DB_PATH` before startup to use a separate database. Keep both services on loopback. A configured `SCIQ_OLLAMA_MODEL` enables attempts against a locally running Ollama, and the UI identifies whether inference was used.

## Generate the presentation

Use Node.js 22 and npm. With the declared dependencies already available locally, run:

```text
npm run generate
npm test
```

For a fresh deck setup, run `npm ci` in the repository root when network access is approved. Deck generation and validation work offline after setup. With Artifact Tool and Python with ReportLab available locally, optionally run `node presentation/source/export-previews.cjs` and `python presentation/source/export-handout.py`. The handout preserves the rendered slide appearance as a raster PDF.

| Location | Contents |
|---|---|
| presentation/source | Slide content, layout builder and structural validation |
| presentation/output | Canonical editable PowerPoint and matching PDF handout |
| presentation/notes | Markdown speaker notes |
| presentation/previews | Local slide renders when supported |
| documentation | Requirements, architecture, references, decisions and QA |
| application | FastAPI backend, Next.js frontend, local data path and tests |
| demos, assets | Reserved for supporting tools and later visual production |

## Evaluation and governance

Use synthetic data, chronological forecast tests, a moving-average baseline, independent route feasibility checks and human review for procurement. The assistant must cite scoped records and explicitly indicate missing data. Test invalid inputs, retries, stale decisions, permissions and persistence before a live demo.

## Application screenshots

See the [dashboard](documentation/screenshots/dashboard.png), [forecast comparison](documentation/screenshots/forecasting.png) and [recorded approval](documentation/screenshots/approvals.png) from the local synthetic run.

## Demonstration videos

Pending implementation, rehearsal and approval to share.

## Project documentation

- [Strategy](documentation/PROJECT_STRATEGY.md) and [checklist](documentation/PROJECT_CHECKLIST.md)
- [Requirements](documentation/APPLICATION_REQUIREMENTS.md) and [architecture](documentation/TECHNICAL_ARCHITECTURE.md)
- [Canonical presentation strategy](documentation/PRESENTATION_STRATEGY.md) and [five-minute Day 01 live sequence](documentation/PRESENTATION_SEQUENCE.md) and [presenter notes](presentation/notes/PRESENTER_NOTES.md)
- [Visual manifest](documentation/VISUAL_ASSET_MANIFEST.md), [QA](documentation/QUALITY_ASSURANCE.md) and [references](documentation/REFERENCES.md)
- [Batch 01 handover](documentation/BATCH_01_HANDOVER.md)

## Licence and author

No project licence has been granted. MIT is proposed for first-party code subject to author approval. Check third-party model and media terms before redistribution. Author credit can be added when supplied.

## Supporting tools milestone

The milestone records the verified Colab routing evidence, website fleet simulation, scoped live Ollama inference, and remaining authenticated n8n verification. [Milestone record](documentation/SUPPORTING_TOOLS_MILESTONE.md).

## Batch 02 evidence and verification

See the [Batch 02 handover](documentation/BATCH_02_HANDOVER.md) for the current integration gates, startup, tests and live demonstration. The [glossary](documentation/GLOSSARY.md) explains the terms used in the app and presentation.
