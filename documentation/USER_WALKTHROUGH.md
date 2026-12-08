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

Select Industrial Safety Gloves and a 12-day horizon. Compare actual demand against the historical average and model holdouts. Change the display dates, then edit the last historical day by one unit on a disposable fixture. The chart and forecast should recalculate with the stored revision. `GET /forecast/{sku}` and `PATCH /forecast/{sku}/history` read and update the demand history. The default app fixture’s baseline MAE is 6.61 against 9.16 for the model. A stale edit needs a refresh. A missing display period shows an empty-range message. **Panel question:** Why use the lower-error baseline in the stock policy?

## 3. Inventory

Search for `GLV-101` and compare Shortage with All. Change on-hand stock from 120 to 220 and save. The draft shortage disappears at 220 in the baseline fixture. Restore 120 before the approvals demo. `GET /inventory` calculates coverage and replenishment from stored demand and stock. `PATCH /inventory/{sku}` validates nonnegative units and the revision. Refresh if another edit predated yours. **Panel question:** How do the 200-unit trigger and 270-unit target serve different decisions?

## 4. Reorder approvals

At 120 gloves, open Reorder approvals, create the 150-unit proposal, choose Approve or Reject, and enter a reason such as “Checked synthetic stock”. The decision and revision are recorded in SQLite audit rows. `GET /proposals`, `POST /proposals`, and `POST /proposals/{id}/decision` expose the operations. Change on-hand stock after creating another proposal to see the stale guard. Duplicate decisions are rejected. This is the app workflow. The separate n8n 435-unit simulation uses its own dataset. **Panel question:** Which record is authoritative, and what prevents stale approvals?

## 5. Warehouse

Open Warehouse to compare zone storage utilisation, on-time picks and the 90th percentile of pick duration. This read-only view derives zone metrics from item capacity and pick records through `GET /warehouse`. Change a stock quantity in Inventory and compare the affected zone. Variation is expected when the database already contains edits. **Panel question:** Why distinguish high utilisation from slow picking?

## 6. Route planning

Load the fleet recovery planner, enter the default order demands of 3, 2 and 4 crates, and compare two assigned 4-crate vehicles with a 6-crate spare. The assigned fleet is infeasible. Add or replace a vehicle in the comparison and save a feasible simulated selection. Change a quantity, coordinate or order selection and compare again. `GET /routes` is the baseline route demo. `GET/PUT /fleet-plans/inputs`, `POST /fleet-plans` and `GET /fleet-plans/selection` persist planning inputs and results. Maintenance vehicles are excluded. The app supports at most four orders and six vehicles. Windows may use labelled exact enumeration. **Panel question:** Why compare fleet count as well as synthetic kilometres?

## 7. Maintenance

Choose the synthetic conveyor and Multiple abnormalities. Start monitoring, inspect the stored abnormal reading, stop monitoring and acknowledge the alert with a fictional finding. Review it through investigation and resolution. `GET /monitoring`, `PUT /monitoring/equipment/{asset}`, `POST /monitoring/equipment/{asset}/readings` and `POST /monitoring/alerts/{id}` persist state. Isolation Forest learns a baseline from synthetic readings. The simulator stops after a bounded run and suppresses multiple open alerts for the same asset. Register and activate an asset before submitting readings. **Panel question:** How does an anomaly justify inspection without confirming a fault?

## 8. Suppliers

Open Suppliers and compare sample count, on-time-in-full delivery, lead time, reject rate and composite risk. `GET /suppliers` aggregates SQLite receipt records. Compare two suppliers and identify the input that explains the larger risk score. The table is read-only and fixture sample sizes are small. **Panel question:** Why show sample size alongside the ranking?

## 9. Shipments

Open Shipments and choose a synthetic shipment with an open timeline. Add an Exception event with a later time than the last recorded event and a detail such as “Demo capacity delay”. Reopen the module to confirm persistence. `GET /shipments` and `POST /shipments/{id}/events` read and append milestones. If validation fails, check the event sequence and timestamp. No live tracking source is connected. **Panel question:** What observed event changed the shipment state or delay indicator?

## 10. Assistant

Ask “Why are Industrial Safety Gloves flagged?” with the optional glove stock-keeping unit selected. Verify the 120 on-hand units and 200-unit trigger against Inventory in a fresh fixture. Ask an unsupported question to check that the response avoids unsupported facts. `GET /assistant/status` and `POST /assistant` expose the state and grounded response. Without a configured local model the response is labelled application data. The model selects a review action; operational quantities come from records. **Panel question:** How does the assistant remain useful when the local model is unavailable?

For the authenticated n8n boundary and acceptance evidence, see the [final handover](BATCH_03_FINAL_HANDOVER.md).
