"use client";

import { DecisionBars } from "./decision-bars";
import { formatNumber, Panel, Resource, Table, useResource } from "./common";
import type { WarehouseZone } from "./model";

export function Warehouse() {
  const data = useResource<WarehouseZone[]>("/warehouse");
  return <Resource result={data}>{rows => <>
    <Panel title="Zone performance">
      <p>Find storage pressure and slow picking so managers can move stock, review product placement or adjust when work is released.</p>
      <Table heads={["Warehouse zone","Stock on hand","Storage capacity","Utilisation","Excess units","Picking records",
        "On-time picking","90th percentile picking duration","Suggested management action"]}
        rows={rows.map(row=>[row.name,formatNumber(row.stock),formatNumber(row.capacity),formatNumber(100*row.stock/row.capacity)+"%",
          Math.max(0,row.stock-row.capacity),row.picks,row.on_time===null?"Unavailable":formatNumber(row.on_time*100)+"%",
          row.p90===null?"Unavailable":row.p90+" minutes",row.recommendation])} />
      <p>A zone is a storage area. Stock on hand sums the units of its products. Capacity is its configured unit limit. Utilisation = stock ÷ capacity × 100. Excess units = the greater of zero and stock minus capacity.</p>
      <p>Picking records count stored jobs to retrieve goods. On-time picking = on-time records ÷ all picking records × 100. The synthetic fixture flags jobs taking 24 minutes or less as on time. For the 90th percentile, sort durations and choose the value at rank 90% of the count, rounded up. There is no date filter. The calculations use all stored synthetic records.</p>
    </Panel>
    <Panel title="Storage and picking comparisons">
      <p>The vertical marker shows 100% capacity. Bars beyond it indicate more stock than the configured limit.</p>
      <DecisionBars rows={rows.map(row=>({label:"Zone "+row.name,value:100*row.stock/row.capacity,warning:row.stock>row.capacity}))}
        threshold={100} suffix="%" />
      <h3>On-time picking by zone</h3>
      <p>Compare the share of picks flagged on time. Check the sample count before prioritising an investigation.</p>
      <DecisionBars rows={rows.filter(row=>row.on_time!==null).map(row=>({label:"Zone "+row.name,value:row.on_time!*100}))} threshold={100} suffix="%" />
      {rows.map(row=><p key={row.name}>Zone {row.name}: {row.stock} ÷ {row.capacity} × 100 = {formatNumber(row.stock/row.capacity*100)}% utilisation.
        {row.stock>row.capacity && <strong> {row.stock-row.capacity} units above capacity.</strong>}
        {row.on_time!==null && <> {Math.round(row.on_time*row.picks)} of {row.picks} stored picks were on time (percentage rounded by the application).</>}
        {row.p90!==null && <> Sorted pick number {Math.ceil(row.picks*.9)} took {row.p90} minutes.</>}</p>)}
      <p><strong>Management rules:</strong> When the 90th percentile exceeds 25 minutes, review pick-wave release (when batches of work are issued) and slotting (where products are stored). Otherwise, at 85% utilisation or higher, review storage allocation. Otherwise, maintain the current allocation. These recommendations are rules applied to synthetic records.</p>
    </Panel>
    <Panel title="Inventory distribution">
      <p>Warehouse zone shows where each product is assigned. Stock-keeping unit is its unique identifier. Product is its name, and on-hand units are the recorded physical count. Changing a count in Inventory Intelligence changes the zone total and utilisation.</p>
      <Table heads={["Warehouse zone","Stock-keeping unit","Product","On-hand units"]}
        rows={rows.flatMap(row=>row.products.map(product=>[row.name,product.sku,product.name,formatNumber(product.stock)]))} />
    </Panel>
  </>}</Resource>;
}
