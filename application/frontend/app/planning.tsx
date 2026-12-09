"use client";

import { Chart, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Dashboard } from "./model";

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

export { Reorders } from './reorders';
