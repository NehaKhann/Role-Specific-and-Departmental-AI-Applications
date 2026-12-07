# SupplyChain IQ feature evidence by slide

The exhibits are captures from the local Batch 01 application serving a freshly seeded disposable synthetic SQLite database. They are placed near the relevant concept. Each slide identifies the image as the custom software implementation.

| Module | Exhibit slide | Evidence file under presentation/evidence | Related explanation |
|---|---:|---|---|
| Executive dashboard | 45 | dashboard.png | 38, 39, 49 |
| Demand forecasting | 18 | forecasting.png | 14–17, 19, 42 |
| Inventory intelligence | 20 | inventory.png | 21, 22, 46 |
| Reorder recommendations and approvals | 23 | approvals.png | 22, 37, 41, 46 |
| Warehouse intelligence | 24 | warehouse.png | 25, 26, 36 |
| Route optimisation | 29 | routing.png | 11, 27, 28, 42 |
| Predictive maintenance | 35 | maintenance.png | 32–34, 37, 42 |
| Supplier performance | 31 | suppliers.png | 30, 36, 40, 49 |
| Logistics visibility | 30 | shipments.png | 24, 36, 39, 45 |
| AI operations assistant | 47 | assistant.png | 9, 13, 43, 44 |

All ten are actual UI captures with synthetic business records. The approval is simulated, routing result is exact enumeration and the assistant shows offline facts. Native OR-Tools, Ollama and n8n verification are independent future evidence slots.

`presentation/source/capture-evidence.cjs` reproduces the captures and measured inputs. Use installed Playwright and Chromium and a fresh disposable database with both local services running. The script records a simulated approval and refuses to do so when existing proposals are present.
