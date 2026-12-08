"use client";

import { useState } from "react";
import { Chart, Form, mutate, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Approvals, Dashboard, Inventory } from "./model";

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
