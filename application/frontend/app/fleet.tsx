"use client";

import { useState } from "react";
import { Form, mutate, Panel, Resource, Table, useResource } from "./common";

const customers = ["North hub", "Harbour centre", "Service depot"];
const fleet = [
  { id: "APP-01", capacity: 4, status: "assigned" },
  { id: "APP-02", capacity: 4, status: "assigned" },
  { id: "APP-03", capacity: 6, status: "available" },
  { id: "APP-04", capacity: 9, status: "maintenance" },
];

type Inputs = { demands: number[]; shift_minutes: number; fleet: typeof fleet };
type Candidate = {
  id: string; status: string; reason?: string; engine?: string; assigned_vehicles: number;
  vehicles_used?: number; capacity: number; capacity_utilisation: number | null; distance_km?: number;
  trips?: { vehicle: string; stops: string[]; load: number; capacity: number; minutes: number; distance_km: number }[];
};
type Saved = { plan: Candidate; selected_at: string };
type Comparison = { plans: Candidate[]; selected: Saved | null };

export function FleetPlanner() {
  const [snapshot, setSnapshot] = useState<{ inputs: Inputs; result: Comparison }>();
  const saved = useResource<Saved | null>("/fleet-plans/selection");
  const [view, setView] = useState("");
  const preview = snapshot?.result.plans.find(plan => plan.id === view);

  return <>
    <Panel title="Fleet recovery planner">
      <p>Edit synthetic demand and vehicle availability. Maintenance vehicles are excluded from every proposed plan.</p>
      <Form run={async fields => {
        const inputs: Inputs = {
          demands: customers.map((_, i) => Number(fields.get("demand-" + i))),
          shift_minutes: Number(fields.get("fleet-shift")),
          fleet: fleet.map(vehicle => ({
            id: vehicle.id, capacity: Number(fields.get(vehicle.id + "-capacity")),
            status: String(fields.get(vehicle.id + "-status")),
          })),
        };
        const result = await mutate<Comparison>("/fleet-plans", inputs);
        setSnapshot({ inputs, result });
        setView(result.plans.find(plan => plan.status === "feasible")?.id ?? "");
      }} success="Fleet alternatives calculated.">
        {customers.map((customer, i) => <label key={customer}>{customer} demand
          <input type="number" name={"demand-" + i} defaultValue={[3, 2, 4][i]} min="0" max="999" required />
        </label>)}
        <label>Shift minutes <input type="number" name="fleet-shift" defaultValue="120" min="1" max="720" required /></label>
        <Table heads={["Vehicle", "Capacity (crates)", "Availability"]} rows={fleet.map(vehicle => [
          vehicle.id,
          <input aria-label={vehicle.id + " capacity"} name={vehicle.id + "-capacity"} type="number" defaultValue={vehicle.capacity} min="1" max="999" required />,
          <select aria-label={vehicle.id + " availability"} name={vehicle.id + "-status"} defaultValue={vehicle.status}>
            <option value="assigned">Assigned</option><option value="available">Available spare</option><option value="maintenance">Maintenance</option>
          </select>,
        ])} />
        <button>Compare fleet alternatives</button>
      </Form>
      {snapshot && <Table heads={["Plan", "Result", "Assigned / used", "Capacity utilisation", "Synthetic km", "Engine"]}
        rows={snapshot.result.plans.map(plan => [
          plan.id, plan.reason ?? plan.status, plan.assigned_vehicles + " / " + (plan.vehicles_used ?? "—"),
          plan.capacity_utilisation === null ? "—" : plan.capacity_utilisation + "%",
          plan.distance_km ?? "—", plan.engine === "enumeration" ? "Exact fallback" : plan.engine ?? "—",
        ])} />}
      {snapshot?.result.plans.some(plan => plan.status === "feasible") && <Form
        run={async () => {
          const result = await mutate<Comparison>("/fleet-plans", { ...snapshot.inputs, select: view });
          setSnapshot({ inputs: snapshot.inputs, result });
          saved.refresh();
        }} success="Simulated fleet selection saved.">
        <label>Review a feasible plan
          <select value={view} onChange={event => setView(event.target.value)}>
            {snapshot.result.plans.filter(plan => plan.status === "feasible").map(plan =>
              <option key={plan.id}>{plan.id}</option>)}
          </select>
        </label>
        <button>Save simulated selection</button>
      </Form>}
      {preview?.trips && <Table heads={["Vehicle", "Visiting sequence", "Load", "Synthetic km", "Minutes"]}
        rows={preview.trips.map(trip => [trip.vehicle, trip.stops.join(" → "), trip.load + " / " + trip.capacity,
          trip.distance_km, trip.minutes])} />}
      <Resource result={saved}>{selection => selection && <p role="status">
        <strong>Latest simulated selection:</strong> {selection.plan.id} · {selection.plan.distance_km} synthetic km · {selection.selected_at}
      </p>}</Resource>
    </Panel>
  </>;
}
