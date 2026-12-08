"use client";

import { EquipmentMonitoring } from "./monitoring";

import { useEffect, useRef, useState } from "react";
import { Chart, display, Form, mutate, Panel, percentage, Resource, Table, Tag, useResource } from "./common";
import type { AssistantAnswer, Equipment, ProviderStatus, Route, Shipment, Supplier, WarehouseZone } from "./model";
import { FleetPlanner } from "./fleet";

export function Warehouse() {
  const data = useResource<WarehouseZone[]>("/warehouse");
  return <Resource result={data}>{rows => <>
    <Panel title="Zone performance"><Table heads={["Zone", "Units / capacity", "Utilisation", "Picks", "On time", "p90 pick", "Action"]}
      rows={rows.map(row => [row.name, `${row.stock} / ${row.capacity}`, percentage(row.utilisation), row.picks, percentage(row.on_time),
        row.p90 === null ? "—" : row.p90 + " min", row.recommendation])} /></Panel>
    <Panel title="Inventory distribution"><Table heads={["Zone", "SKU", "Product", "On hand"]}
      rows={rows.flatMap(row => row.products.map(product => [row.name, product.sku, product.name, product.stock]))} /></Panel>
  </>}</Resource>;
}

function RouteMap({ data }: { data: Route }) {
  const ref = useRef<HTMLCanvasElement>(null);
  useEffect(() => {
    const canvas = ref.current;
    const ctx = canvas?.getContext("2d");
    if (!canvas || !ctx) return;
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    ctx.fillStyle = "#f0ebdf"; ctx.fillRect(0, 0, canvas.width, canvas.height);
    const x = (value: number) => value * 6 + 15;
    const y = (value: number) => value * 3;
    for (const [index, path] of [data.baseline, data.route].entries()) {
      ctx.beginPath(); ctx.strokeStyle = index ? "#587522" : "#a05d37";
      ctx.lineWidth = 3; ctx.setLineDash(index ? [] : [8, 5]);
      path.forEach((point, step) => {
        const location = data.locations[point];
        if (step === 0) ctx.moveTo(x(location.x), y(location.y));
        else ctx.lineTo(x(location.x), y(location.y));
      });
      ctx.stroke();
    }
    for (const point of data.locations) {
      ctx.beginPath(); ctx.fillStyle = "#191d20"; ctx.arc(x(point.x), y(point.y), 5, 0, 2 * Math.PI); ctx.fill();
      ctx.font = "16px Arial"; ctx.fillText(point.name, x(point.x) + 9, y(point.y) - 9);
    }
  }, [data]);
  return <figure><canvas ref={ref} width={690} height={280} role="img" aria-label="Schematic routes connecting depot and delivery locations" />
    <figcaption className="legend"><span><i style={{ background:"#a05d37" }} />Baseline</span><span><i style={{background:"#587522"}} />Solver route</span></figcaption>
  </figure>;
}

export function Routing() {
  const [limits, setLimits] = useState({ capacity: 10, shift: 120 });
  const data = useResource<Route>(`/routes?capacity=${limits.capacity}&shift_minutes=${limits.shift}`);
  return <>
    <Panel title="Fleet constraints"><Form run={async fields => setLimits({
      capacity: Number(fields.get("capacity")), shift: Number(fields.get("shift")),
    })} success="Route request updated.">
      <label>Vehicle capacity in crates<input name="capacity" type="number" min="1" max="999" required defaultValue="10" /></label>
      <label>Shift limit in minutes<input name="shift" type="number" min="1" max="720" required defaultValue="120" /></label>
      <button>Calculate routes</button>
    </Form><p>One vehicle, three mandatory stops, five service minutes per stop and two travel minutes per synthetic kilometre.</p></Panel>
    <Resource result={data}>{route => <>
      <Panel title="Baseline and solver route"><RouteMap data={route} />
        {route.engine === "enumeration" && <p className="notice" role="status">{route.detail} Exact enumeration checks all sequences for this three-stop fixture.</p>}
        {route.status === "no_solution" && <p className="notice error" role="status">No route found within the configured limits.</p>}
        <p><strong>Baseline:</strong> {route.baseline.map(i => route.locations[i].name).join(" → ")} · {route.baseline_km} km · {route.baseline_minutes} min{route.baseline_feasible ? "" : " · Violates active constraints"}</p>
        {route.route.length > 0 && <p><strong>Solver:</strong> {route.route.map(i => route.locations[i].name).join(" → ")} · {route.distance_km} km · {route.minutes} min</p>}
      </Panel>
      <Panel title="Synthetic distance matrix"><Table heads={["From / to", ...route.locations.map(location => location.name), "Crates"]}
        rows={route.distance_matrix.map((row, index) => [route.locations[index].name, ...row, route.demands[index]])} /></Panel>
    </>}</Resource>
    <FleetPlanner />
  </>;
}

export function Maintenance() {
  const data = useResource<Equipment[]>("/maintenance");
  return <><EquipmentMonitoring /><Resource result={data}>{rows => <>
    <Panel title="Equipment monitoring"><Table heads={["Asset", "State", "Latest vibration", "Latest temperature", "Action"]}
      rows={rows.map(row => [row.asset, <Tag value={row.risk} />, row.readings.at(-1)?.vibration + " mm/s",
        row.readings.at(-1)?.temperature + " °C", row.recommendation])} /></Panel>
    <Panel title="Synthetic holdout checks"><Table heads={["Asset", "Days", "Injected anomalies", "Detected", "False alerts", "Precision", "Recall"]}
      rows={rows.map(row => [row.asset, row.test.samples, row.test.injected, row.test.true_positive,
        row.test.false_positive, percentage(row.test.precision), percentage(row.test.recall)])} />
      <p>Isolation Forest learns from 45 earlier days per asset and scores 25 later days.</p>
    </Panel>
    {rows.map(row => <Panel key={row.asset} title={row.asset + " vibration"}><Chart label={row.asset + " holdout vibration"}
      series={[{ name: "Vibration (mm/s)", colour: "#965a37", values: row.readings.map(reading => reading.vibration) }]} /></Panel>)}
  </>}</Resource></>;
}

export function Suppliers() {
  const data = useResource<Supplier[]>("/suppliers");
  return <Panel title="Supplier comparison"><Resource result={data}>{rows => <Table
    heads={["Supplier", "Receipt lines", "On time in full", "Mean lead time", "Rejection rate", "Risk / 100"]}
    rows={rows.map(row => [row.supplier, row.samples, percentage(row.otif),
      row.lead_days.toFixed(1) + " days", percentage(row.reject_rate), row.risk])} />}</Resource>
    <p>Risk weights OTIF shortfall at 65%, rejected-unit rate relative to 10% at 25%, and mean lead-time excess above six days at 10%. Each component is capped at 100%.</p>
  </Panel>;
}

export function Logistics() {
  const data = useResource<Shipment[]>("/shipments");
  return <Resource result={data}>{rows => <Panel title="Simulated shipment timelines"><div className="records">
    {rows.length === 0 && <p>No shipment records.</p>}
    {rows.map(row => <article key={row.id}>
      <h3>{row.id} · {row.destination}</h3>
      <Tag value={row.status} /> {row.delayed && <Tag value="Delayed" />}
      <p>Promised {row.promised.replace("T", " ")} · simulated clock {row.as_of.replace("T", " ")}</p>
      <ol>{row.events.map(event => <li key={event.at}>{event.at.replace("T", " ")} · {display(event.status)} · {event.detail}</li>)}</ol>
      {row.status !== "delivered" && <Form run={fields => mutate(`/shipments/${row.id}/events`, {
        status: String(fields.get("status")), detail: String(fields.get("detail")), at: String(fields.get("at")),
      })} done={data.refresh}>
        <label>Event<select name="status"><option value="in_transit">In transit</option><option value="exception">Exception</option><option value="delivered">Delivered</option></select></label>
        <label>Simulated event time<input name="at" type="datetime-local" required /></label>
        <label>Detail<input name="detail" maxLength={200} minLength={3} required /></label>
        <button>Add event</button>
      </Form>}
    </article>)}
  </div></Panel>}</Resource>;
}

export function AssistantView() {
  const status = useResource<ProviderStatus>("/assistant/status");
  const catalog = useResource<{sku: string; name: string}[]>("/inventory");
  const [answer, setAnswer] = useState<AssistantAnswer>();
  return <>
    <Panel title="Ask about operations">
      <Resource result={status}>{provider => <p>Model provider: {provider.provider ?? "Unavailable"} · {display(provider.status)}</p>}</Resource>
      <Form run={async fields => {
        setAnswer(undefined);
        setAnswer(await mutate<AssistantAnswer>("/assistant", {
          question: String(fields.get("question")), sku: fields.get("sku") || null,
        }));
      }} success="Record lookup complete.">
        <label>Question<input className="question" name="question" required minLength={3} maxLength={500}
          list="operations-suggestions" defaultValue="Why are Industrial Safety Gloves flagged?" />
          <datalist id="operations-suggestions">
            {["Which products are at risk of running out?", "What is our current warehouse utilisation?",
              "Which deliveries require attention?", "Which vehicles are available?",
              "Which equipment requires inspection?", "Which suppliers have performance risks?"]
              .map(question => <option key={question} value={question} />)}
          </datalist></label>
        <Resource result={catalog}>{rows => <label>Optional SKU scope<select name="sku">
          <option value="">Use question to find a product</option>
          {rows.map(row => <option key={row.sku} value={row.sku}>{row.name}</option>)}
        </select></label>}</Resource>
        <button>Ask</button>
      </Form>
    </Panel>
    {answer && <Panel title={answer.mode === "live_inference" ? "Live model response" : "Application data"}>
      {answer.mode === "missing_data" ? <p>No matching operational records. Try a suggested question or an exact product name.</p> :
        <Table heads={["Source record", "Name", "Application facts"]}
          rows={answer.facts.map(({id, name, ...fields}) => [id, name,
            Object.entries(fields).filter(([key]) => key !== "sku").map(([key, value]) =>
              key.replaceAll("_", " ") + ": " + (value ?? "unavailable")).join(" · ")])} />}
      {answer.mode === "offline_facts" && <p>Read-only facts retrieved directly from the application. No model inference was used.</p>}
      {answer.recommendation && <p><strong>Model recommendation for review:</strong> {answer.recommendation}</p>}
    </Panel>}
  </>;
}
