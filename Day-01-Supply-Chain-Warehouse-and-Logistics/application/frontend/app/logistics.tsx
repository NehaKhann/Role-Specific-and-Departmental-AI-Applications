"use client";

import { Form, mutate, Panel, Resource, Tag, useResource } from "./common";
import type { Shipment } from "./model";

const statuses = [
  ["awaiting_dispatch", "Awaiting dispatch"], ["dispatched", "Dispatched"],
  ["in_transit", "In transit"], ["exception", "Exception"], ["delivered", "Delivered"],
] as const;
const label = (status: string) => statuses.find(([code]) => code === status)?.[1] ?? status;
const stamp = (value: string) => value.replace("T", " ");
const clock = (value: string) => Date.parse(value + "Z");

function duration(milliseconds: number) {
  const seconds = Math.floor(Math.abs(milliseconds) / 1000);
  const parts: [number, string][] = [[Math.floor(seconds / 86400), "day"],
    [Math.floor(seconds / 3600) % 24, "hour"], [Math.floor(seconds / 60) % 60, "minute"], [seconds % 60, "second"]];
  return parts.filter(([value]) => value).map(([value, unit]) => value + " " + unit + (value === 1 ? "" : "s")).join(", ") || "0 minutes";
}

export function Logistics() {
  const data = useResource<Shipment[]>("/shipments");
  return <>
    <Panel title="Shipment monitoring and exceptions">
      <p>Logistics visibility helps a manager track milestones, spot missed delivery commitments and decide what to investigate. All records are simulated. Route Optimisation plans sequences; Logistics Visibility records shipment events separately. There is no automated hand-off, carrier feed, live vehicle location or estimated arrival prediction.</p>
      <p>Shipment status is the latest recorded milestone. An exception is a recorded disruption. A delay is a clock comparison with the promised delivery deadline. A shipment can be both delayed and in exception, so those counts can overlap.</p>
      <p>The simulated reference clock is the later of the fixture clock and the latest event across all shipments. It does not follow your computer clock. An open shipment is compared with this reference clock. A delivered shipment is compared with its own delivery timestamp. Delivery exactly at the deadline is on time.</p>
      <p><strong>Suggested manager actions:</strong> Investigate an exception and record follow-up. Escalate an overdue open shipment and confirm its next milestone. For a completed delivery, reconcile the proof of delivery and review any late outcome. These are guidance; the application only calculates and records shipment status and delay.</p>
    </Panel>
    <Resource result={data}>{rows => <>
      <Panel title="Shipment summary">
        <div className="metrics">
          <div className="metric"><strong>{rows.length}</strong>Total shipments</div>
          {statuses.filter(([key]) => key !== "awaiting_dispatch").map(([key, name]) =>
            <div className="metric" key={key}><strong>{rows.filter(row => row.status === key).length}</strong>{name}</div>)}
          <div className="metric"><strong>{rows.filter(row => row.delayed).length}</strong>Delayed</div>
        </div>
        <p>The milestone cards count current statuses. Total also includes any shipment awaiting its first event. Delayed includes open overdue shipments and completed late deliveries.</p>
      </Panel>
      <Panel title="Simulated shipment timelines"><div className="records">
        {!rows.length && <p>No shipment records.</p>}
        {rows.map(row => {
          const delivered = row.status === "delivered";
          const latest = row.events.at(-1);
          const compared = delivered && latest ? latest.at : row.as_of;
          const difference = clock(compared) - clock(row.promised);
          const timing = delivered
            ? difference > 0 ? "Delivered late by " + duration(difference) : difference < 0 ? "Delivered early by " + duration(difference) : "Delivered exactly on time"
            : difference > 0 ? "Overdue by " + duration(difference) : "Time remaining: " + duration(difference);
          return <article key={row.id}>
            <h3>{row.id} · {row.destination}</h3>
            <Tag value={label(row.status)} /> {row.delayed && <Tag value="Delayed" />}
            <p><strong>Promised delivery:</strong> {stamp(row.promised)}. <strong>Simulated reference clock:</strong> {stamp(row.as_of)}.</p>
            <p><strong>{timing}.</strong> {delivered ? difference > 0 ? "On-time delivery: no." : "On-time delivery: yes." : "On-time delivery is assessed once completed."}</p>
            <p className="decision-note">Calculation: {delivered ? "delivery timestamp" : "reference clock"} ({stamp(compared)}) {difference < 0 ? "precedes" : difference === 0 ? "equals" : "follows"} the deadline ({stamp(row.promised)}){difference ? " by " + duration(difference) : ""}.</p>
            <h4>Milestones, earliest first</h4>
            {row.events.length ? <ol className="shipment-milestones">{row.events.map(event => <li key={event.at}>
              <time dateTime={event.at}>{stamp(event.at)}</time> <strong>{label(event.status)}</strong><p>{event.detail}</p>
            </li>)}</ol> : <p>No milestones recorded.</p>}
            {delivered ? <p>Delivery closes the shipment. No further milestones can be added.</p> : <>
              <p>Use In transit for movement, Exception for a disruption, and Delivered to close the shipment. Enter a simulated local time strictly after its latest milestone and a brief note (3–200 characters). Add event stores the record in the database, updates the timeline and recalculates the current status and delays.</p>
              <Form run={fields => mutate(`/shipments/${row.id}/events`, {
                status: String(fields.get("status")), detail: String(fields.get("detail")), at: String(fields.get("at")),
              })} done={data.refresh}>
                <label>Shipment milestone<select name="status"><option value="in_transit">In transit</option><option value="exception">Exception</option><option value="delivered">Delivered</option></select></label>
                <label>Simulated event date and time<input name="at" type="datetime-local" step="1" required /></label>
                <label>Milestone note<input name="detail" minLength={3} maxLength={200} required /></label>
                <button>Add event</button>
              </Form>
            </>}
          </article>;
        })}
      </div></Panel>
    </>}</Resource>
  </>;
}
