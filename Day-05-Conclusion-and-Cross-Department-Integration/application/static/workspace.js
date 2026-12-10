"use strict";
const el = id => document.getElementById(id);
let snapshot;
let editing;
function node(tag, value, className) {
  const item = document.createElement(tag);
  item.textContent = value;
  if (className) item.className = className;
  return item;
}
async function request(path, method = "GET", body) {
  const response = await fetch(path, body ? {
    method, headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
  } : {method});
  const result = await response.json();
  if (!response.ok) {
    const detail = result.detail;
    throw new Error(Array.isArray(detail)
      ? detail.map(item => item.loc.join(".") + " · " + item.msg).join("; ")
      : detail || "Request failed.");
  }
  return result;
}
function run(action) {
  return async event => {
    event?.preventDefault();
    el("message").textContent = "";
    try { await action(event); }
    catch (error) { el("message").textContent = error.message; }
  };
}
function row(parent, label, detail, badge) {
  const item = node("div", "", "row");
  item.append(node("strong", label + " "));
  if (badge) item.append(node("span", badge, "badge"));
  if (detail) item.append(node("div", detail));
  parent.append(item);
  return item;
}
function clear(id) { el(id).replaceChildren(); }
function money(sen) {
  return new Intl.NumberFormat("en-MY", {style:"currency",currency:"MYR"}).format(sen / 100);
}
function casePath(suffix = "") { return "/api/cases/" + snapshot.case.case_id + suffix; }
async function dashboard() {
  const cases = await request("/api/cases");
  clear("metrics");
  clear("case-list");
  const metrics = [
    ["All cases", cases.length],
    ["Needs attention", cases.filter(c => ["NEEDS_REVIEW","BLOCKED"].includes(c.state)).length],
    ["Ready", cases.filter(c => c.state === "READY_FOR_APPROVAL").length],
    ["Simulated approvals", cases.filter(c => c.state === "APPROVED_SIMULATED").length]
  ];
  for (const [label, count] of metrics) {
    const tile = node("div", "", "metric");
    tile.append(node("strong", count), node("span", label));
    el("metrics").append(tile);
  }
  if (!cases.length) el("case-list").textContent = "No cases yet. Create a synthetic case to begin.";
  for (const c of cases) {
    const item = node("button", c.case_id + " · " + c.state.replaceAll("_", " "));
    item.onclick = run(async () => {
      show(await request("/api/cases/" + c.case_id));
      el("detail").scrollIntoView();
    });
    el("case-list").append(item);
  }
}
function show(data) {
  snapshot = data;
  const c = data.case;
  el("detail").hidden = false;
  el("title").textContent = c.case_id + " · " + c.state.replaceAll("_", " ");
  el("case-info").textContent = [c.mode, "Revision " + c.revision, c.quantity + " × " + c.sku, c.requested_date,
    "Revenue " + money(c.order_sen), "Cost " + money(c.cost_sen)].join(" | ");
  el("assistant").textContent = "";
  clear("gates"); clear("evidence"); clear("audit");
  if (!data.gates.length) el("gates").textContent = "No current assessment. Collect evidence to evaluate readiness.";
  for (const g of data.gates) row(el("gates"), g.gate_name, g.reason, g.result);
  for (const e of data.evidence) {
    const item = row(el("evidence"), e.source, e.observed_at + (e.endpoint ? " · " + e.endpoint : ""), e.mode);
    const details = node("details", "");
    details.append(node("summary", "View evidence " + e.evidence_id.slice(0,8)),
      node("pre", JSON.stringify(JSON.parse(e.payload_json), null, 2)),
      node("div", e.error ? "Source error · " + e.error : "SHA-256 · " + e.payload_hash));
    item.append(details);
  }
  for (const a of data.audit_events) {
    const detail = JSON.parse(a.detail_json);
    row(el("audit"), a.action.replaceAll("_"," "),
        [a.actor, "Revision " + a.revision, a.event_at, detail.reason].filter(Boolean).join(" · "));
  }
}
async function mutate(suffix, fields = {}) {
  show(await request(casePath(suffix), "POST", {revision:snapshot.case.revision, ...fields}));
  await dashboard();
}
el("case-form").onsubmit = run(async event => {
  const data = Object.fromEntries(new FormData(event.target));
  const {case_id,order,cost,...body} = data;
  body.order_sen = Math.round(Number(order) * 100);
  body.cost_sen = Math.round(Number(cost) * 100);
  body.quantity = Number(body.quantity);
  body.required_staff = Number(body.required_staff);
  body.available_staff = body.available_staff === "" ? null : Number(body.available_staff);
  show(await request(editing ? "/api/cases/" + editing.case_id : "/api/cases",
    editing ? "PATCH" : "POST", editing ? {...body,revision:editing.revision} : {...body,case_id}));
  editing = undefined;
  event.target.elements.case_id.readOnly = false;
  await dashboard();
  el("detail").scrollIntoView();
});
el("new-case").onclick = () => {
  editing = undefined;
  el("case-form").reset();
  el("case-form").elements.case_id.readOnly = false;
};
el("edit").onclick = () => {
  editing = snapshot.case;
  const form = el("case-form");
  form.parentElement.open = true;
  const values = {...editing, order:editing.order_sen/100,cost:editing.cost_sen/100};
  for (const input of form.elements) if (input.name in values) input.value = values[input.name] ?? "";
  form.elements.case_id.readOnly = true;
  form.scrollIntoView();
};
el("probe").onclick = run(async () => {
  clear("services");
  for (const s of await request("/api/sources")) {
    row(el("services"), s.source, s.endpoint + " · " + (s.error || "Health only"), s.mode);
  }
});
el("assess").onclick = run(() => mutate("/assess"));
el("summarise").onclick = run(async () => {
  const result = await request(casePath("/summary"));
  el("assistant").textContent = result.mode + " · " + result.summary + " "
    + result.citations.map(id => id.slice(0,8)).join(", ");
});
el("review").onsubmit = run(event => mutate("/reviews", Object.fromEntries(new FormData(event.target))));
el("decision").onsubmit = run(event => mutate("/decision", {
  ...Object.fromEntries(new FormData(event.target)), request_id:crypto.randomUUID()
}));
run(dashboard)();
