"use client";

import { useState } from "react";
import { formatNumber, Form, mutate, Panel, Resource, Table, useResource } from "./common";

const customers = [
  {id:"NORTH", name:"North hub", x:31, y:23, selected:true},
  {id:"HARBOUR", name:"Harbour centre", x:75, y:64, selected:true},
  {id:"SERVICE", name:"Service depot", x:48, y:82, selected:true},
];
type Vehicle = { id: string; capacity: number; status: string };
type Order = typeof customers[number] & {demand: number};
type Inputs = { demands: number[]; orders?: Order[] | null; shift_minutes: number; fleet: Vehicle[] };
type Candidate = {
  id: string; status: string; reason?: string; engine?: string; assigned_vehicles: number;
  vehicles_used?: number; unassigned_demand: number; capacity: number; capacity_utilisation: number | null; distance_km?: number;
  trips?: { vehicle: string; stops: string[]; load: number; capacity: number; minutes: number; distance_km: number }[];
};
type Saved = { plan: Candidate; selected_at: string };
type Comparison = { plans: Candidate[]; selected: Saved | null };

export function FleetPlanner() {
  const inputs = useResource<Inputs>("/fleet-plans/inputs");
  return <Resource result={inputs}>{initial => <FleetForm initial={initial} />}</Resource>;
}

function FleetForm({initial}: {initial: Inputs}) {
  const [fleet, setFleet] = useState(initial.fleet);
  const [orders, setOrders] = useState<Order[]>(initial.orders ?? customers.map((customer, index) => ({
    ...customer, demand: initial.demands[index],
  })));
  const [identifier, setIdentifier] = useState("");
  const [error, setError] = useState("");
  const [snapshot, setSnapshot] = useState<{ inputs: Inputs; result: Comparison }>();
  const saved = useResource<Saved | null>("/fleet-plans/selection");
  const [view, setView] = useState("");
  const preview = snapshot?.result.plans.find(plan => plan.id === view);

  return <>
    <Panel title="Fleet recovery planner">
      <p>Select deliveries and compare the assigned fleet against adding one spare or swapping one assigned vehicle for a spare. The planner covers up to four orders and six vehicles and excludes maintenance vehicles. Routes use synthetic kilometres, two travel minutes per kilometre and five service minutes per visited stop. Live traffic, road networks, delivery time windows and monetary costs are outside this model.</p>
      <p>Include selects an order for planning. Name identifies the stop, demand is its crate load, and horizontal/vertical coordinates place it on the simulated map. Add creates a draft row. Remove drops the row when you compare; clearing Include retains the order for later. Compare saves the inputs and calculates alternatives.</p>
      <p>Vehicle identifiers distinguish vehicles. Capacity is the crate limit. Assigned vehicles start in the baseline, available vehicles can be evaluated as spares, and maintenance vehicles are excluded. Add vehicle creates a draft; Remove drops it from the next comparison. Shift minutes sets the maximum travel plus service time per vehicle.</p>
      <Form run={async fields => {
        const inputs: Inputs = {
          demands: initial.demands,
          orders: orders.map(order => ({
            id: order.id, selected: fields.has(order.id + "-selected"),
            name: String(fields.get(order.id + "-name")), demand: Number(fields.get(order.id + "-demand")),
            x: Number(fields.get(order.id + "-x")), y: Number(fields.get(order.id + "-y")),
          })),
          shift_minutes: Number(fields.get("fleet-shift")),
          fleet: fleet.map(vehicle => ({
            id: vehicle.id, capacity: Number(fields.get(vehicle.id + "-capacity")),
            status: String(fields.get(vehicle.id + "-status")),
          })),
        };
        const stored = await mutate<Inputs>("/fleet-plans/inputs", inputs, "PUT");
        const result = await mutate<Comparison>("/fleet-plans", stored);
        setSnapshot({ inputs, result });
        setView(result.plans.find(plan => plan.status === "feasible")?.id ?? "");
      }} success="Fleet alternatives calculated.">
        <Table heads={["Include", "Delivery location", "Demand (crates)", "Synthetic x", "Synthetic y", "Order"]} rows={orders.map(order => [
          <input key={order.id} aria-label={order.id + " include"} type="checkbox" name={order.id + "-selected"} defaultChecked={order.selected} />,
          <input key={order.id} aria-label={order.id + " location"} name={order.id + "-name"} defaultValue={order.name} maxLength={45} required />,
          ...(["demand","x","y"] as const).map(field => <input key={order.id} aria-label={order.id + " " + field} name={order.id + "-" + field}
            defaultValue={order[field]} type="number" min="0" max={field === "demand" ? "999" : "100"} required />),
          <button type="button" onClick={() => setOrders(orders.filter(row => row.id !== order.id))}>Remove {order.id}</button>,
        ])} />
        <button type="button" disabled={orders.length >= 4} onClick={() => {
          const id = ["ORDER-1", "ORDER-2", "ORDER-3", "ORDER-4"].find(candidate => orders.every(row => row.id !== candidate));
          if (id) setOrders([...orders, {id, name:"New delivery", x:50, y:50, demand:1, selected:true}]);
        }}>Add delivery order</button>
        <label>Shift minutes <input type="number" name="fleet-shift" defaultValue={initial.shift_minutes} min="1" max="720" required /></label>
        <Table heads={["Vehicle", "Capacity (crates)", "Availability", "Remove"]} rows={fleet.map(vehicle => [
          vehicle.id,
          <input aria-label={vehicle.id + " capacity"} name={vehicle.id + "-capacity"} type="number" defaultValue={vehicle.capacity} min="1" max="999" required />,
          <select aria-label={vehicle.id + " availability"} name={vehicle.id + "-status"} defaultValue={vehicle.status}>
            <option value="assigned">Assigned</option><option value="available">Available spare</option><option value="maintenance">Maintenance</option>
          </select>,
          <button type="button" disabled={fleet.length === 1}
            onClick={() => setFleet(fleet.filter(row => row.id !== vehicle.id))}>Remove {vehicle.id}</button>,
        ])} />
        <label>New vehicle ID <input value={identifier} maxLength={16} onChange={event => setIdentifier(event.target.value.toUpperCase())} /></label>
        <button type="button" disabled={fleet.length >= 6} onClick={() => {
          if (!/^[A-Z0-9-]{1,16}$/.test(identifier) || fleet.some(row => row.id === identifier)) {
            setError("Enter a unique vehicle ID using letters, numbers or hyphens.");
            return;
          }
          setFleet([...fleet, {id: identifier, capacity: 5, status: "available"}]);
          setIdentifier("");
          setError("");
        }}>Add vehicle</button>
        {error && <p role="alert">{error}</p>}
        <button>Compare fleet alternatives</button>
      </Form>
      {snapshot && <FleetSummary inputs={snapshot.inputs} />}
      {snapshot && <p>Plan names identify the assigned fleet, a spare added, or an assigned vehicle replaced. Assigned / used counts all considered vehicles and those actually routed. Utilisation divides selected demand by plan capacity. Distance adds vehicle trips. Unassigned crates are demand left unserved, including all selected demand when no complete result is available. Engine identifies the runtime solver when one was called.</p>}
      {snapshot && <Table heads={["Plan", "Result", "Assigned / used", "Capacity utilisation", "Synthetic km", "Unassigned crates", "Engine"]}
        rows={snapshot.result.plans.map(plan => [
          plan.id, plan.reason ?? plan.status, plan.assigned_vehicles + " / " + (plan.vehicles_used ?? "—"),
          plan.capacity_utilisation === null ? "—" : formatNumber(plan.capacity_utilisation) + "%",
          plan.distance_km ?? "—", plan.unassigned_demand, plan.engine === "enumeration" ? "Exact fallback" : plan.engine ?? "—",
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
        <p>Select a feasible option and save it as a simulated dispatch decision. A shorter route can still need more vehicles or have a higher operating cost.</p>
      </Form>}
      {snapshot?.result.plans.map(plan=><details key={plan.id} className="decision-note">
        <summary>{plan.id}: {plan.status==="feasible"?"feasible":plan.reason??plan.status}</summary>
        {plan.trips && <Table heads={["Vehicle assignment","Delivery sequence","Load (crates)","Capacity (crates)","Utilisation","Synthetic km","Travel and service (minutes)"]}
          rows={plan.trips.map(trip=>[trip.vehicle,trip.stops.join(" > "),trip.load,trip.capacity,
            formatNumber(trip.load/trip.capacity*100)+"%",trip.distance_km,trip.minutes])}/>}
        <p>{plan.trips ? "Routes return to the depot. Compare time, load and vehicle count alongside distance." : "No trip assignments were returned."} Unassigned demand: {plan.unassigned_demand} crates.</p>
      </details>)}
      {preview?.trips && <Table heads={["Vehicle", "Visiting sequence", "Load", "Synthetic km", "Minutes"]}
        rows={preview.trips.map(trip => [trip.vehicle, trip.stops.join(" → "), trip.load + " / " + trip.capacity,
          trip.distance_km, trip.minutes])} />}
      <Resource result={saved}>{selection => selection && <p role="status">
        <strong>Latest simulated selection:</strong> {selection.plan.id} · {selection.plan.distance_km} synthetic km · {selection.selected_at}
      </p>}</Resource>
    </Panel>
  </>;
}

function FleetSummary({inputs}: {inputs: Inputs}) {
  const demand=inputs.orders?.reduce((sum,order)=>sum+(order.selected?order.demand:0),0) ?? inputs.demands.reduce((a,b)=>a+b,0);
  const capacity=(status:string)=>inputs.fleet.filter(vehicle=>vehicle.status===status).reduce((sum,vehicle)=>sum+vehicle.capacity,0);
  const assigned=capacity("assigned");
  const maintenance=inputs.fleet.filter(vehicle=>vehicle.status==="maintenance").length;
  return <p className="decision-note">Selected demand: {demand} crates. Assigned capacity: {assigned} crates. Available spare capacity: {capacity("available")} crates.
    Maintenance vehicles excluded: {maintenance}. Assigned capacity {assigned<demand?"shortage":"surplus"}: {Math.abs(assigned-demand)} crates.</p>;
}
