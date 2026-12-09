"use client";

import { useState } from "react";
import { Form, mutate, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Inventory } from "./model";

const columns = [
  ["Product", "The product name and stock-keeping unit, its unique inventory identifier."],
  ["Storage zone", "The warehouse area assigned to the product. Use it to locate stock and review space utilisation."],
  ["On-hand stock", "Units physically counted. Enter the corrected count and select Save. This is the only editable value in this table."],
  ["Inventory position", "Units available or expected after existing commitments. On-hand stock + incoming stock − backorders."],
  ["Stock coverage", "Estimated days the stock physically on hand can cover. On-hand stock ÷ average daily demand. With no recorded demand, coverage is unavailable."],
  ["Safety stock", "A configured buffer, in units, for unexpected demand or receipt delays. It is added to the reorder point and target stock."],
  ["Reorder point", "The level at which to consider replenishing. Average daily demand × lead time in days + safety stock, rounded up to a whole unit."],
  ["Target stock", "The desired inventory position after replenishment. Average daily demand × the greater of 12 days and lead time + safety stock, rounded up to a whole unit."],
  ["Recommended reorder quantity", "If inventory position is at or below the reorder point, take target stock − inventory position, with a minimum of zero. Otherwise the recommendation is zero."],
  ["Inventory risk", "The comparison of inventory position with the reorder point and target stock. Use the risk guide below to decide what to review."],
] as const;

const risks = [
  ["Shortage", "Inventory position ≤ reorder point.", "Check demand, incoming deliveries and backorders. Review any positive recommended quantity in Reorder Approvals."],
  ["Stable", "Reorder point < inventory position ≤ target stock.", "Continue monitoring demand and receipts. The current policy recommends zero units."],
  ["Excess", "Inventory position > target stock.", "Review incoming commitments and storage. Consider postponing replenishment. The current policy recommends zero units."],
] as const;

const formatCoverage = (coverage: number | null) => coverage === null ? "Unavailable" : coverage.toFixed(2) + " days";

export function InventoryView() {
  const [search, setSearch] = useState("");
  const [risk, setRisk] = useState("all");
  const [change, setChange] = useState<{before: Inventory; after: Inventory}>();
  const results = useResource<Inventory[]>(`/inventory?search=${encodeURIComponent(search)}&risk=${risk}`);

  return <div className="inventory-explainability">
    <Panel title="Inventory records">
      <div className="controls">
        <label>Search by product name or stock-keeping unit
          <input value={search} maxLength={80} onChange={event => setSearch(event.target.value)} />
        </label>
        <label>Inventory risk<select value={risk} onChange={event => setRisk(event.target.value)}>
          <option value="all">All risks</option>
          {risks.map(([value]) => <option key={value}>{value}</option>)}
        </select></label>
      </div>
      <Resource result={results}>{rows => <>
        <div className="inventory-record-table">
          <Table heads={columns.map(([name]) => name)} rows={rows.map(row => [
            <><strong>{row.name}</strong><br />{row.sku}</>,
            row.zone,
            <Form key={row.sku + row.revision} run={async fields => {
              const after = await mutate<Inventory>(`/inventory/${encodeURIComponent(row.sku)}`, {
                units: Number(fields.get("units")), revision: row.revision,
              }, "PATCH");
              setChange({before:row, after});
            }} done={results.refresh}>
              <input aria-label={"On hand for " + row.sku} name="units" type="number" min="0" max="1000000"
                step="1" defaultValue={row.stock} required />
              <button>Save</button>
            </Form>,
            row.position, formatCoverage(row.coverage), row.safety, row.reorder_point, row.target,
            row.suggested, <Tag value={row.risk} />,
          ])} />
        </div>
        {rows.length > 0 && <p className="inventory-scroll-hint">Scroll the inventory table horizontally to see all columns.</p>}
      </>}</Resource>
    </Panel>

    {change && <StockComparison before={change.before} after={change.after} />}

    <Panel title="How to read the table">
      <dl className="inventory-column-guide">{columns.map(([name, explanation]) =>
        <div key={name}><dt>{name}</dt><dd>{explanation}</dd></div>)}</dl>
      <p><strong>Average daily demand</strong> is the average of up to the latest 28 recorded daily demand values. <strong>Lead time</strong> is the configured number of days until incoming stock is expected to arrive. <strong>Backorders</strong> are outstanding commitments deducted from available inventory.</p>
    </Panel>

    <Panel title="Product calculation breakdowns">
      <p>Expand a product to see how the policy uses its stored quantities and demand records.</p>
      <Resource result={results}>{rows => rows.length ? rows.map(row =>
        <ProductCalculation key={row.sku} item={row} />) : <p>No products match the current filters.</p>}</Resource>
    </Panel>

    <Panel title="Inventory risk and management action">
      <p>Risk is based on inventory position. The shortage rule includes equality at the reorder point and still applies when demand is zero.</p>
      <Table heads={["Risk category", "Exact condition", "Management action"]}
        rows={risks.map(([name, condition, action]) => [<Tag value={name} />, condition, action])} />
    </Panel>

    <Panel title="From demand forecasting to reorder approvals">
      <ol className="inventory-process">
        <li><strong>Demand Forecasting.</strong> Compare historical forecasting accuracy and explore future planning horizons. Correcting a recorded demand value can change the recent average.</li>
        <li><strong>Inventory Intelligence.</strong> The policy uses the recent historical average and configured stock parameters. The selected Forecasting horizon and its machine learning prediction do not set the reorder quantity.</li>
        <li><strong>Reorder Approvals.</strong> Use eligible recommendations to create a proposal for human review. A stock change can make an existing proposal stale. Approval records a simulated decision.</li>
      </ol>
    </Panel>
  </div>;
}

function ProductCalculation({ item }: { item: Inventory }) {
  const rate = String(item.rate);
  const targetDays = Math.max(12, item.lead_days);
  return <details className="inventory-calculation">
    <summary>{item.name} ({item.sku})</summary>
    <Table heads={["Policy input", "Current value"]} rows={[
      ["On-hand stock", item.stock + " units"],
      ["Incoming stock", item.inbound + " units"],
      ["Backorders", item.backorders + " units"],
      ["Average daily demand", rate + " units per day"],
      ["Lead time", item.lead_days + " days"],
      ["Safety stock", item.safety + " units"],
    ]} />
    <ol className="inventory-process">
      <li><strong>Inventory position</strong> = {item.stock} + {item.inbound} − {item.backorders} = <strong>{item.position} units</strong>.</li>
      <li><strong>Stock coverage</strong> = {item.rate === 0 ? <>unavailable because average daily demand is zero.</> :
        <>{item.stock} ÷ {rate} = <strong>{formatCoverage(item.coverage)}</strong>.</>}</li>
      <li><strong>Reorder point</strong> = round up ({rate} × {item.lead_days} + {item.safety}) = <strong>{item.reorder_point} units</strong>.</li>
      <li><strong>Target stock</strong> = round up ({rate} × {targetDays} + {item.safety}) = <strong>{item.target} units</strong>.
        The policy uses {targetDays} days, the greater of 12 days and the {item.lead_days}-day lead time.</li>
      <li><strong>Recommended reorder quantity.</strong> {item.position <= item.reorder_point ?
        <>Position {item.position} is at or below {item.reorder_point}. Take the greater of zero and ({item.target} − {item.position}) = <strong>{item.suggested} units</strong>.</> :
        <>Position {item.position} exceeds {item.reorder_point}, so the policy recommends <strong>{item.suggested} units</strong>.</>}</li>
    </ol>
  </details>;
}

function StockComparison({before, after}: {before: Inventory; after: Inventory}) {
  return <Panel title="Stock update comparison">
    <p role="status">{after.name} ({after.sku}) · {before.stock === after.stock ? "The saved count was unchanged." : "Stock saved and inventory metrics recalculated."}</p>
    <Table heads={["Inventory metric", "Before save", "After save"]} rows={[
      ["On-hand stock", before.stock, after.stock],
      ["Inventory position", before.position, after.position],
      ["Stock coverage", formatCoverage(before.coverage), formatCoverage(after.coverage)],
      ["Safety stock", before.safety, after.safety],
      ["Reorder point", before.reorder_point, after.reorder_point],
      ["Target stock", before.target, after.target],
      ["Recommended reorder quantity", before.suggested, after.suggested],
      ["Inventory risk", <Tag value={before.risk} />, <Tag value={after.risk} />],
    ]} />
  </Panel>;
}
