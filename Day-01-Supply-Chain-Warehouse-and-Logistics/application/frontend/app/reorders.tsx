"use client";

import { DecisionBars } from "./decision-bars";
import { formatNumber, Form, mutate, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Approvals, Inventory } from "./model";

export function Reorders() {
  const items = useResource<Inventory[]>("/inventory?risk=Shortage");
  const approvals = useResource<Approvals>("/proposals");
  return <>
    <Panel title="Policy recommendations">
      <p>Review potential shortages before committing stock or budget. Human review checks that the recorded demand, receipts and order quantity still make business sense. All decisions are simulated. No real purchase orders are sent.</p>
      <p><strong>Reorder point</strong> is when to review stock. Round up average daily demand × lead time + safety stock. <strong>Target stock</strong> is how much position to restore. Round up average daily demand × the greater of 12 days and lead time + safety stock.</p>
      <p><strong>Inventory position</strong> is on-hand units + incoming units − backorders. If position is at or below the reorder point, the draft quantity is the greater of zero and target minus position. A positive draft appears here.</p>
      <p>The table identifies the product, its calculated position, trigger, target and suggested units. Create proposal saves the suggested quantity and source revision for human review.</p>
      <Resource result={items}>{rows => {
        const eligible=rows.filter(row=>row.suggested>0);
        return <>
          <Table heads={["Product","Inventory position (units)","Reorder point (units)","Target stock (units)","Recommended reorder (units)","Create a proposal"]}
            rows={eligible.map(row=>[row.name,row.position,row.reorder_point,row.target,row.suggested,
              <Form run={()=>mutate("/proposals",{sku:row.sku,revision:row.revision})} done={approvals.refresh} success="Proposal record available.">
                <button>Create proposal</button>
              </Form>])} empty="No reorder quantities meet the current policy." />
          {eligible.map(row=><section className="decision-note" key={row.sku}>
            <h3>{row.name}</h3>
            <DecisionBars suffix=" units" rows={[{label:"Inventory position",value:row.position},
              {label:"Reorder point",value:row.reorder_point},{label:"Target stock",value:row.target}]} />
            <p>{row.stock} on hand + {row.inbound} incoming − {row.backorders} backordered = {row.position} units.
              At {formatNumber(row.rate)} units per day, the reorder point is rounded up from demand × {row.lead_days} days + {row.safety} safety units.
              Target uses {Math.max(12,row.lead_days)} days and the same safety stock. Position {row.position} is at or below {row.reorder_point}, so {row.target} − {row.position} gives {row.suggested} units to review.</p>
          </section>)}
        </>;
      }}</Resource>
    </Panel>
    <Panel title="How a proposal is reviewed">
      <p className="decision-note"><strong>Stock recommendation → Create proposal → Pending human review → Approve or Reject → Record in audit trail</strong></p>
      <p><strong>Pending:</strong> waiting for review. <strong>Approved:</strong> simulated acceptance. <strong>Rejected:</strong> the reviewer declined the proposal.
        <strong> Stale:</strong> stock or demand changed while review was pending. Recheck the latest recommendation and create a new proposal if eligible.</p>
      <p>The same product, source revision and policy horizon reuse the existing proposal. A decision requires a current pending proposal, an approval or rejection choice, and a reason of 3–200 characters containing nonblank text. The system rejects repeat decisions and stale revisions.</p>
      <p>Demand Forecasting evaluates historical models. Inventory Intelligence uses the average of up to 28 recent demand records to compute stock policy. The website stores its proposals and decisions locally. The separate n8n workflow has verified standalone approval and rejection evidence. The website feed is read-only and tested at the application interface; an end-to-end n8n workflow hand-off or writeback is unverified.</p>
    </Panel>
    <Resource result={approvals}>{data=><>
      <Panel title="Simulated approvals">
        <p>Proposal number identifies the saved record. Product and proposed units show what would be replenished. Status shows its review stage. For a pending proposal, choose a decision, enter why, and use Record decision to save the outcome.</p>
        <Table heads={["Proposal number","Product","Proposed quantity (units)","Review status","Decision and reason"]} rows={data.items.map(row=>[
          "#"+row.id,row.name,row.quantity,<Tag value={row.status}/>,row.status==="pending" ?
          <Form key={row.id} run={fields=>mutate(`/proposals/${row.id}/decision`,{
            action:String(fields.get("action")),reason:String(fields.get("reason")),
          })} done={approvals.refresh}>
            <label>Decision<select name="action"><option value="approved">Approve</option><option value="rejected">Reject</option></select></label>
            <label>Reason<input name="reason" required minLength={3} maxLength={200}/></label><button>Record decision</button>
          </Form>:"Review closed",
        ])} empty="Create a proposal to begin review." />
      </Panel>
      <Panel title="Audit trail">
        <p>Coordinated Universal Time shows when the event was recorded. Proposal number links it to stock review. Event identifies creation, approval, rejection or staleness. Recorded by names the simulated planner, approver or system. Reason explains why the event occurred.</p>
        <Table heads={["Recorded time (UTC)","Proposal number","Event","Recorded by","Reason"]}
          rows={data.audit.map(row=>[row.at,"#"+row.proposal_id,row.event,row.actor,row.reason])}/>
      </Panel>
    </>}</Resource>
  </>;
}
