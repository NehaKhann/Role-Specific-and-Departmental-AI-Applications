"use client";

import { useState } from "react";
import { Chart, Form, mutate, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Approvals, Dashboard, Forecast, Inventory } from "./model";

export function Executive() {
  const data = useResource<Dashboard>("/dashboard");
  return <Resource result={data}>{snapshot => {
    const risks = snapshot.inventory.filter(row => row.risk === "Shortage");
    const alerts = snapshot.shipments.filter(row => row.alert);
    const metrics = [
      [risks.length, "Stock risks"], [snapshot.pending, "Pending approvals"],
      [alerts.length, "Shipment alerts"], [snapshot.maintenance.filter(row => row.risk === "Inspect").length, "Equipment to inspect"],
    ];
    return <>
      <div className="metrics">{metrics.map(([value, label]) => <div key={label} className="metric"><strong>{value}</strong>{label}</div>)}</div>
      <Panel title="Recent demand"><Chart label="Aggregate daily demand over the most recent 28 days" series={[
        { name: "Units / day", colour: "#965a37", values: snapshot.demand.map(row => row.units) },
      ]} /><p>{snapshot.demand[0]?.day} to {snapshot.demand.at(-1)?.day}</p></Panel>
      <div className="split">
        <Panel title="Stock risks"><Table heads={["Item", "Position", "Trigger"]} rows={risks.map(row => [row.name, row.position, row.reorder_point])} /></Panel>
        <Panel title="Shipment status"><Table heads={["Shipment", "Status", "Delay"]} rows={snapshot.shipments.map(row => [row.id, <Tag value={row.status} />, row.delayed ? "Delayed" : "—"])} /></Panel>
        <Panel title="Supplier risk"><Table heads={["Supplier", "Score / 100"]} rows={snapshot.suppliers.map(row => [row.supplier, row.risk])} /></Panel>
        <Panel title="Equipment health"><Table heads={["Asset", "State"]} rows={snapshot.maintenance.map(row => [row.asset, <Tag value={row.risk} />])} /></Panel>
      </div>
    </>;
  }}</Resource>;
}

export function Forecasting() {
  const items = useResource<Inventory[]>("/inventory");
  const [sku, setSku] = useState("GLV-101");
  const [horizon, setHorizon] = useState(12);
  const [from, setFrom] = useState("");
  const [through, setThrough] = useState("");
  const forecast = useResource<Forecast>(`/forecast/${encodeURIComponent(sku)}?horizon=${horizon}`);
  return <>
    <Panel title="Forecast settings"><div className="controls">
      <Resource result={items}>{rows => <label>Product<select value={sku} onChange={event => setSku(event.target.value)}>
        {rows.map(row => <option key={row.sku} value={row.sku}>{row.name}</option>)}
      </select></label>}</Resource>
      <label>Forecast horizon in days<select value={horizon} onChange={event => setHorizon(Number(event.target.value))}>
        {Array.from({ length: 28 }, (_, index) => <option key={index}>{index + 1}</option>)}
      </select></label>
    </div></Panel>
    <Resource result={forecast}>{data => {
      const visible = data.history.filter(row => (!from || row.day >= from) && (!through || row.day <= through));
      return <>
      <div className="metrics">
        {[["Baseline forecast", data.forecast.baseline], ["ML forecast", data.forecast.ml],
          ["Baseline MAE", data.mae.baseline], ["ML MAE", data.mae.ml]].map(([label, value]) =>
          <div className="metric" key={label}><strong>{value}</strong>{label} · units</div>)}
      </div>
      <Panel title="Actual and predicted demand">
        <Chart label="Actual demand totals and model forecasts at four held-out origins" series={[
          { name: "Actual", colour: "#202426", values: data.evaluation.map(row => row.actual) },
          { name: "Moving average", colour: "#965a37", values: data.evaluation.map(row => row.baseline) },
          { name: "ML prediction", colour: "#5e771c", values: data.evaluation.map(row => row.ml) },
        ]} />
        <Table heads={["Origin", "Actual", "Moving average", "ML prediction"]} rows={data.evaluation.map(row => [row.day, row.actual, row.baseline, row.ml])} />
        <p>{data.training_rule} Lowest holdout mean absolute error: {data.preferred_by_mae === "baseline" ? "historical average" : "machine learning comparator"}.
          Root mean squared error: {data.rmse.baseline} baseline and {data.rmse.ml} model units.</p>
        <p>Four synthetic holdouts give a limited estimate. Inventory policy uses the 12-day historical average, with safety stock, incoming stock and backorders.</p>
      </Panel>
      <Panel title="Historical demand">
        <label>Display from <input type="date" value={from} onChange={event => setFrom(event.target.value)} /></label>
        <label>Display through <input type="date" value={through} onChange={event => setThrough(event.target.value)} /></label>
        {visible.length ? <Chart label="Daily historical demand" series={[{ name: "Units / day", colour: "#965a37", values: visible.map(row => row.units) }]} /> : <p>No historical records in this display range.</p>}
        <p>{data.history.at(0)?.day} to {data.history.at(-1)?.day}</p>
        <Form key={data.sku + data.revision} run={fields => mutate(`/forecast/${data.sku}/history`, {
          day: String(fields.get("day")), units: Number(fields.get("units")), revision: data.revision,
        }, "PATCH")} done={forecast.refresh} success="Demand updated. Recalculating forecasts.">
          <label>Historical date<input name="day" type="date" required min={data.history[0]?.day} max={data.history.at(-1)?.day} defaultValue={data.history.at(-1)?.day} /></label>
          <label>Units<input name="units" type="number" min="0" max="1000000" step="1" required defaultValue={data.history.at(-1)?.units} /></label>
          <button>Update demand</button>
        </Form>
      </Panel>
    </>;
    }}</Resource>
  </>;
}

export function InventoryView() {
  const [search, setSearch] = useState("");
  const [risk, setRisk] = useState("all");
  const results = useResource<Inventory[]>(`/inventory?search=${encodeURIComponent(search)}&risk=${risk}`);
  return <Panel title="Inventory records">
    <div className="controls mb-4">
      <label>Search SKU or product<input value={search} maxLength={80} onChange={event => setSearch(event.target.value)} /></label>
      <label>Risk<select value={risk} onChange={event => setRisk(event.target.value)}>
        {["all", "Shortage", "Stable", "Excess"].map(value => <option key={value}>{value}</option>)}
      </select></label>
    </div>
    <Resource result={results}>{rows => <Table heads={["Product", "Zone", "On hand", "Position", "Coverage", "Safety", "Trigger", "Risk"]}
      rows={rows.map(row => [<><strong>{row.sku}</strong><br />{row.name}</>, row.zone,
        <Form key={row.sku + row.revision} run={fields => mutate(`/inventory/${row.sku}`, {
          units: Number(fields.get("units")), revision: row.revision,
        }, "PATCH")} done={results.refresh}>
          <input aria-label={"On hand for " + row.sku} name="units" type="number" min="0" max="1000000" step="1" defaultValue={row.stock} required className="w-24" />
          <button>Save</button>
        </Form>, row.position, row.coverage === null ? "—" : row.coverage + " days", row.safety, row.reorder_point, <Tag value={row.risk} />])} />}</Resource>
  </Panel>;
}

export function Reorders() {
  const items = useResource<Inventory[]>("/inventory?risk=Shortage");
  const approvals = useResource<Approvals>("/proposals");
  return <>
    <Panel title="Policy recommendations"><Resource result={items}>{rows => <Table
      heads={["Item", "Position", "Trigger", "Target", "Draft units", "Action"]}
      rows={rows.filter(row => row.suggested > 0).map(row => [row.name, row.position, row.reorder_point, row.target, row.suggested,
        <Form run={() => mutate("/proposals", { sku: row.sku, revision: row.revision })} done={approvals.refresh} success="Proposal record available.">
          <button>Create proposal</button>
        </Form>])} empty="No reorder quantities meet the current policy." />}</Resource></Panel>
    <Resource result={approvals}>{data => <>
      <Panel title="Simulated approvals"><Table heads={["Proposal", "Product", "Units", "Status", "Review"]} rows={data.items.map(row => [
        "#" + row.id, row.name, row.quantity, <Tag value={row.status} />, row.status === "pending"
          ? <Form key={row.id} run={fields => mutate(`/proposals/${row.id}/decision`, {
            action: String(fields.get("action")), reason: String(fields.get("reason")),
          })} done={approvals.refresh}>
            <label>Decision<select name="action"><option value="approved">Approve</option><option value="rejected">Reject</option></select></label>
            <label>Reason<input name="reason" required minLength={3} maxLength={200} /></label><button>Record decision</button>
          </Form> : "—",
      ])} empty="Create a proposal to begin review." /></Panel>
      <Panel title="Audit trail"><Table heads={["UTC time", "Proposal", "Event", "Actor", "Reason"]}
        rows={data.audit.map(row => [row.at, "#" + row.proposal_id, row.event, row.actor, row.reason])} /></Panel>
    </>}</Resource>
  </>;
}
