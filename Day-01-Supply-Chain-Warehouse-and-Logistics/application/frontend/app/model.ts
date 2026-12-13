export type Inventory = {
  sku: string; name: string; zone: string; stock: number; position: number; rate: number;
  inbound: number; backorders: number; coverage: number | null; risk: string; safety: number; lead_days: number; reorder_point: number;
  target: number; suggested: number; revision: number;
};
export type Forecast = {
  sku: string; revision: number; horizon: number; as_of: string;
  history: { day: string; units: number }[];
  evaluation: { day: string; baseline: number; ml: number; actual: number }[];
  forecast: { baseline: number; ml: number };
  mae: { baseline: number; ml: number }; rmse: { baseline: number; ml: number };
  preferred_by_mae: "baseline" | "ml"; training_rule: string;
};
export type Approval = {
  id: number; sku: string; name: string; quantity: number; status: string; revision: number;
};
export type Approvals = {
  items: Approval[];
  audit: { id: number; proposal_id: number; event: string; actor: string; reason: string; at: string }[];
};
export type WarehouseZone = {
  name: string; capacity: number; stock: number; utilisation: number; picks: number;
  p90: number | null; on_time: number | null; recommendation: string;
  products: { sku: string; name: string; stock: number }[];
};
export type Route = {
  baseline: number[]; baseline_km: number; baseline_minutes: number; baseline_feasible: boolean;
  route: number[]; distance_km?: number; minutes?: number; status: string; engine: string; detail: string;
  locations: { name: string; x: number; y: number }[]; distance_matrix: number[][]; demands: number[];
};
export type Equipment = {
  asset: string; risk: string; recommendation: string;
  test: { samples: number; injected: number; true_positive: number; false_positive: number;
    precision: number | null; recall: number | null };
  readings: { day: string; vibration: number; temperature: number; load: number; score: number; injected: number; anomaly: boolean }[];
};
export type Supplier = {
  supplier: string; samples: number; otif: number; lead_days: number; reject_rate: number; risk: number;
};
export type Shipment = {
  id: string; destination: string; promised: string; status: string; delayed: boolean; alert: boolean; as_of: string;
  events: { status: string; detail: string; at: string }[];
};
export type Dashboard = {
  as_of: string; inventory: Inventory[]; shipments: Shipment[]; suppliers: Supplier[];
  maintenance: Pick<Equipment, "asset" | "risk">[]; pending: number; demand: Forecast["history"];
};
export type AssistantAnswer = {
  mode: string; provider?: string; recommendation: string | null;
  message?: string; evidence?: string[]; source_ids?: string[];
  facts: { id: string; name: string; [key: string]: string | number | boolean | null }[];
};
export type ProviderStatus = { provider: string | null; model: string | null; status: string; cloud: string };
