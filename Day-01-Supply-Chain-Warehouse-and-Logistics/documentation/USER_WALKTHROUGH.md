# SupplyChain IQ user walkthrough

## Start on Windows

Open PowerShell at the repository root. Use Python 3.12, uv, Node.js 22 or later and the existing locked dependencies. If setup is required, first run the approved dependency commands in the root README.

```powershell
# Terminal 1
$env:OMP_NUM_THREADS = '2'
$env:SCIQ_DB_PATH = Join-Path $env:TEMP ('sciq-walkthrough-' + [guid]::NewGuid() + '.sqlite')
# Optional, with Ollama already running and the model installed.
$env:SCIQ_OLLAMA_MODEL = 'qwen2.5:3b'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101
```

```powershell
# Terminal 2
npm.cmd --prefix application/frontend run build
npm.cmd --prefix application/frontend start
```

Open [the website](http://127.0.0.1:3100) and [API documentation](http://127.0.0.1:8101/docs). The first run seeds a synthetic SQLite database at the chosen path. Reuse that path to see persisted changes after restart. A new path gives a clean scenario. Select modules from the website navigation. If an entire panel reports a request error, verify the API is listening and refresh.

## 1. Overview

Compare operational queues for shortages, pending reviews, deliveries and equipment alerts. This read-only dashboard aggregates SQLite-backed records via `GET /dashboard` and charts the trailing 28 days. Record a simulated reorder decision, return to Overview and compare the pending count. If the count differs from the sample, check which database is active. **Panel question:** How is a dashboard count tied to an operational action?

## 2. Forecasting

Open **Forecasting**, select **Industrial Safety Gloves**, and set the horizon to **12 days**. The forecast panel shows the period after the last recorded demand date and predicted total units. The timeline and historical accuracy panel show the earlier testing windows, absolute errors, mean absolute error (MAE) and root mean squared error (RMSE). Open the worked MAE calculation or use the chart date controls to inspect values. Lower historical error does not guarantee future accuracy.

**Correct a record on a disposable database.** In **Correct Historical Demand**, select **2026-09-30**. The fresh fixture shows **17 units**. Submit **45** using **Update Demand and Recalculate**. The final testing period total changes from **218 to 246**, baseline absolute error from **13.57 to 41.57**, baseline MAE from **6.61 to 13.61**, and model MAE from **9.16 to 16.16**. The before-and-after table also shows predictions, RMSE and differences. Some values may remain unchanged. Set the date back to **17** to restore the original demand value in the disposable fixture. Date filters in **Recorded Daily Demand** change the chart display only.

`GET /forecast/{sku}` returns the forecasts and historical scores. `PATCH /forecast/{sku}/history` updates an existing record and checks its revision. A stale edit requires a refresh. **Panel question:** Why does the application compare the trained model against a historical baseline?

[Forecast overview](screenshots/forecasting-explainability.png) ? [Historical testing and worked MAE](screenshots/forecasting-backtest.png)

## 3. Inventory

Open **Inventory** and search for **GLV-101** or Industrial Safety Gloves. The guide below the table explains every column and formula. Expand the gloves under **Product calculation breakdowns** to see the saved stock, incoming stock and backorders, the recent demand average, lead time and safety stock. For a fresh fixture, the on-hand count is **120**, the reorder point **200**, the target **270**, and the recommended quantity **150**. The risk guide lists the exact decision thresholds for Shortage, Stable and Excess.

On a disposable walkthrough database, save **220** in the glove row. Check the before-and-after panel for the change from Shortage to Stable and from a 150-unit recommendation to zero. Restore **120** when finished. If the Shortage filter hides the updated row, the comparison stays visible. On mobile, scroll the inventory table horizontally. `GET /inventory` returns all policy inputs and calculations. `PATCH /inventory/{sku}` validates the count and revision. Refresh after a stale-edit error.

Inventory uses up to 28 recorded daily demand values. The selected Forecasting horizon and model prediction do not set replenishment quantities. Review positive recommendations through Reorder Approvals and record simulated decisions there. **Panel question:** Why does physically available stock affect coverage while incoming stock and backorders affect the replenishment decision?

[Inventory page](screenshots/inventory-explainability.png) ? [Stock update comparison](screenshots/inventory-stock-comparison.png)

## 4. Reorder approvals

At 120 gloves, open Reorder approvals, create the 150-unit proposal, choose Approve or Reject, and enter a reason such as “Checked synthetic stock”. The decision and revision are recorded in SQLite audit rows. `GET /proposals`, `POST /proposals`, and `POST /proposals/{id}/decision` expose the operations. Change on-hand stock after creating another proposal to see the stale guard. Duplicate decisions are rejected. This is the app workflow. The separate n8n 435-unit simulation uses its own dataset. **Panel question:** Which record is authoritative, and what prevents stale approvals?

The recommendation compares the reorder point (when to review) with target stock (where to replenish). Worked examples and the bar comparison use live inventory records. Create proposal, choose a decision and record a nonblank reason. Verify Pending, Approved, Rejected and Stale in the table and review the matching audit record. The website records simulated decisions only. Standalone n8n approval and rejection are separately verified.

## 5. Warehouse

Open Warehouse to compare zone storage utilisation, on-time picks and the 90th percentile of pick duration. This read-only view derives zone metrics from item capacity and pick records through `GET /warehouse`. Change a stock quantity in Inventory and compare the affected zone. Variation is expected when the database already contains edits. **Panel question:** Why distinguish high utilisation from slow picking?

Use the capacity threshold and overcapacity units to assess storage. The on-time comparison uses stored pick flags and the 90th percentile uses the sorted duration at the rounded-up 90% rank. Update a disposable count in Inventory to see the zone utilisation change. If slow picks exceed the 25-minute rule, review work release and slotting first.

## 6. Route planning

Load the fleet recovery planner, enter the default order demands of 3, 2 and 4 crates, and compare two assigned 4-crate vehicles with a 6-crate spare. The assigned fleet is infeasible. Add or replace a vehicle in the comparison and save a feasible simulated selection. Change a quantity, coordinate or order selection and compare again. `GET /routes` is the baseline route demo. `GET/PUT /fleet-plans/inputs`, `POST /fleet-plans` and `GET /fleet-plans/selection` persist planning inputs and results. Maintenance vehicles are excluded. The app supports at most four orders and six vehicles. Windows may use labelled exact enumeration. **Panel question:** Why compare fleet count as well as synthetic kilometres?

Calculate the single-vehicle route with capacity 10 and shift 120, then use a 1-crate capacity or a 40-minute shift to test an infeasible result. Compare baseline and solver segment tables, distance and duration. In Fleet Recovery Planning, compare assigned, add-spare and replace-vehicle options. Expand a plan to see its trips and save a feasible simulated selection. Maintenance vehicles are excluded. The original single-vehicle matrix is fixed; edited fleet coordinates use rounded, scaled straight-line distances.

## 7. Maintenance

Choose the synthetic conveyor and Multiple abnormalities. Start monitoring, inspect the stored abnormal reading, stop monitoring and acknowledge the alert with a fictional finding. Review it through investigation and resolution. `GET /monitoring`, `PUT /monitoring/equipment/{asset}`, `POST /monitoring/equipment/{asset}/readings` and `POST /monitoring/alerts/{id}` persist state. Isolation Forest learns a baseline from synthetic readings. The simulator stops after a bounded run and suppresses multiple open alerts for the same asset. Register and activate an asset before submitting readings. **Panel question:** How does an anomaly justify inspection without confirming a fault?

The live simulator starts with CV-001. Register an active item, select Normal, start and stop, then try Multiple abnormalities. Look at timestamps, captured measurements, scores and classifications. Record a technician acknowledgement, investigation and resolution in order. Historical performance covers other assets with separate models. Use the confusion tables to compare false alerts and missed anomalies. The page describes a proposed physical installation; readings today are simulated.

## 8. Suppliers

Open Suppliers and compare sample count, on-time-in-full delivery, lead time, reject rate and composite risk. `GET /suppliers` aggregates SQLite receipt records. Compare two suppliers and identify the input that explains the larger risk score. The table is read-only and fixture sample sizes are small. **Panel question:** Why show sample size alongside the ranking?

## 9. Shipments

Open Shipments and choose a synthetic shipment with an open timeline. Add an Exception event with a later time than the last recorded event and a detail such as “Demo capacity delay”. Reopen the module to confirm persistence. `GET /shipments` and `POST /shipments/{id}/events` read and append milestones. If validation fails, check the event sequence and timestamp. No live tracking source is connected. **Panel question:** What observed event changed the shipment state or delay indicator?

The shipment summary counts latest milestones. Delay is measured against the simulated reference clock for open shipments and against the actual recorded delivery timestamp for completed shipments. Exceptions and delays can overlap. Review the worked timestamp comparison before adding a later simulated event. Delivery closes the timeline. Routes and shipment tracking remain separate, with no live carrier or vehicle feed.

## 10. Assistant

Ask “Why are Industrial Safety Gloves at risk of shortage?” after selecting that product. Then ask how the replenishment quantity is calculated and what a manager should do. Compare the answer and source record identifiers with the verified position, target and coverage calculations shown in the response. The application computes these figures using the existing Inventory Intelligence rules. The local model explains the question and provides advisory guidance. “Model listed by provider” reports that Ollama listed the configured model. “Live model response” means this request received a usable inference. “Application data fallback” means the application supplied its own facts without an accepted model answer. Use Reorder Recommendations for simulated human decisions. The assistant has no write access or future market pricing. Slide 046 shows an earlier genuine capture of the assistant; use the current website to demonstrate question-specific explanations.

For the authenticated n8n boundary and acceptance evidence, see the [final handover](BATCH_03_FINAL_HANDOVER.md).

## Routing engines and evidence

Check the solver label on the route or fleet output. This Windows laptop blocks the native OR-Tools binary through Application Control. The website can use its exact enumeration fallback for the bounded synthetic fixtures. Enumeration checks candidate routes against capacity and shift constraints before comparing feasible results. The independent notebook uses native OR-Tools and a separate distance matrix. Its 45.17 km manual route and 36.20 km optimised solution belong to the Colab case. Record the dataset and runtime solver together when reporting a result.
