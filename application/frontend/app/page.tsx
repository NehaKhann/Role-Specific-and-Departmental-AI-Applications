"use client";

import { useEffect, useState } from "react";
import { AssistantView, Logistics, Maintenance, Routing, Suppliers, Warehouse } from "./execution";
import { Executive, Reorders } from "./planning";

import { Forecasting } from "./forecasting";
import { InventoryView } from "./inventory";

const modules = [
  { title: "Executive dashboard", short: "Overview", description: "Stock exposure, fulfilment status and the decisions awaiting review.", View: Executive },
  { title: "Demand forecasting", short: "Forecasting", description: "Compare a historical average and machine-learning forecasts on the same held-out periods.", View: Forecasting },
  { title: "Inventory intelligence", short: "Inventory", description: "Check whether each product has enough stock to meet demand, understand why it is flagged, and review what to replenish before requesting approval.", View: InventoryView },
  { title: "Reorder recommendations", short: "Reorder approvals", description: "Review policy-based drafts and record a simulated approval or rejection.", View: Reorders },
  { title: "Warehouse intelligence", short: "Warehouse", description: "Compare storage and pick performance by zone.", View: Warehouse },
  { title: "Delivery route optimisation", short: "Route planning", description: "Solve a capacitated route using synthetic distances and a shift limit.", View: Routing },
  { title: "Predictive maintenance", short: "Maintenance", description: "Inspect anomalous sensor patterns and held-out synthetic validation.", View: Maintenance },
  { title: "Supplier performance", short: "Suppliers", description: "Compare delivery reliability, quality and lead-time exposure.", View: Suppliers },
  { title: "Logistics visibility", short: "Shipments", description: "Monitor simulated shipment milestones, exceptions and delivery delays.", View: Logistics },
  { title: "AI operations assistant", short: "Assistant", description: "Retrieve inventory facts and see when a configured provider contributes an inference.", View: AssistantView },
];

export default function Home() {
  const [active, setActive] = useState(0);
  useEffect(() => {
    const selectWalkthroughModule = () => {
      if (window.location.hash === "#forecasting") {
        setActive(modules.findIndex(module => module.View === Forecasting));
      } else if (window.location.hash === "#inventory") {
        setActive(modules.findIndex(module => module.View === InventoryView));
      }
    };
    selectWalkthroughModule();
    window.addEventListener("hashchange", selectWalkthroughModule);
    return () => window.removeEventListener("hashchange", selectWalkthroughModule);
  }, []);
  const { title, description, View } = modules[active];
  return <div className="shell">
    <aside className="sidebar">
      <div className="brand">SupplyChain IQ<small>Industrial Intelligence</small></div>
      <nav aria-label="Operations modules">{modules.map((module, index) =>
        <button key={module.short} aria-current={index === active ? "page" : undefined}
          onClick={() => { setActive(index); window.scrollTo({top: 0}); }}>{module.short}</button>)}</nav>
    </aside>
    <main className="workspace">
      <div className="topbar"><span className="status-label">Local workspace / Synthetic data</span>
        <a href="http://127.0.0.1:8101/docs" target="_blank" rel="noreferrer">API docs ↗</a></div>
      <header className="heading"><h1>{title}</h1><p>{description}</p></header>
      <View />
    </main>
  </div>;
}
