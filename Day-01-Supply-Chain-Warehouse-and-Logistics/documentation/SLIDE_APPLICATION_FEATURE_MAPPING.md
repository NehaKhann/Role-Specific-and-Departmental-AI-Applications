# SupplyChain IQ feature evidence by slide

These are actual captures from the local custom application on a disposable synthetic database. They remain separate from the independent n8n and Ollama evidence on slides 21–27.

| Module | Interim slide | File under presentation/evidence |
|---|---:|---|
| Executive dashboard | 35, 40 | dashboard.png |
| Demand forecasting | 40 | forecasting.png |
| Inventory intelligence | 41 | inventory.png |
| Reorder recommendations and approvals | 42 | approvals.png |
| Warehouse intelligence | 43 | warehouse.png |
| Supplier performance | 43 | suppliers.png |
| Route optimisation | 44 | routing.png |
| Logistics visibility | 44 | shipments.png |
| Predictive maintenance | 45 | maintenance.png |
| AI operations assistant | 46 | assistant.png |

App approval is simulated, the route result uses exact enumeration, and the assistant shows verified offline facts. The native Windows OR-Tools restriction remains documented. The independent local model run does not establish live inference from the website.

`presentation/source/capture-evidence.cjs` reproduces captures and metrics using a disposable local database and installed Chromium. Use the [mandatory requirements traceability matrix](DAY_01_MANDATORY_REQUIREMENTS.md) for the four required topics.

Slide 47 reuses the forecast, approval, route and maintenance captures in a single demonstration sequence.
