"use strict";

const el = id => document.getElementById(id);
const form = el("case-form");
const scenarios = [
  ["order", "New customer order fulfilment", "LIVE", "baseline",
    "Can the business meet a new order for 100 safety gloves?",
    "Sales, Supply Chain, HR and Finance provide context. Check the actual readiness results before making a commitment."],
  ["approval", "Successful simulated business approval", "FIXTURE", "staff_missing",
    "Practise a complete approval with 120 gloves and MYR 10,000 available.",
    "Confirm four staff in the case, reassess, record the contract review and approve when all checks pass."],
  ["stock", "Insufficient inventory", "FIXTURE", "stock_short",
    "The order needs 100 gloves and the warehouse has 80.",
    "Assess readiness. Supply Chain shows a stock shortfall. Hold or reject the order and record why."],
  ["budget", "Insufficient budget", "FIXTURE", "budget_short",
    "The order costs MYR 8,000 to fulfil with MYR 6,000 available.",
    "Assess readiness. Finance shows the budget shortfall. Contract review does not override it."],
  ["staff", "Missing workforce confirmation", "FIXTURE", "staff_missing",
    "Three staff are required and no assignment has been confirmed.",
    "Assess readiness. Staffing remains unknown until a person confirms the case-specific count and reassesses."],
  ["contract", "Pending contract review", "FIXTURE", "baseline",
    "Stock, staffing and budget are sufficient, but the contract has not been reviewed.",
    "Assess readiness. Open Approvals and record the contract outcome. Approval requires every check to pass."],
  ["outage", "Departmental service unavailability", "FIXTURE", "baseline",
    "Practise a Supply Chain outage without interrupting a running department.",
    "Save the case and select Assess with practice outage. Stock stays unknown; retry normal assessment to recover."]
];
const statusName = {
  DRAFT:"Draft", NEEDS_REVIEW:"Needs review", BLOCKED:"Blocked",
  READY_FOR_APPROVAL:"Ready for approval", APPROVED_SIMULATED:"Approved (simulation)", REJECTED:"Rejected"
};
const sourceName = {LIVE:"Live HTTP", FIXTURE:"Practice data", UNAVAILABLE:"Unavailable"};
const gateName = {PASS:"Pass", FAIL:"Fail", UNKNOWN:"Unknown"};
const activeCaseKey = "enterprise360.activeCase";
let cases = [];
let snapshot;
let editing;
let selectedScenario;
let assistantResult;
let working = false;

function node(tag, value, className) {
  const item = document.createElement(tag);
  item.textContent = value;
  if (className) item.className = className;
  return item;
}
function notice(message, error = false) {
  const status = el("message");
  status.textContent = message;
  status.hidden = !message;
  status.classList.toggle("warning", error);
  if (error) status.scrollIntoView({block:"nearest"});
}
async function request(path, method = "GET", body) {
  const response = await fetch(path, body ? {
    method, headers: {"Content-Type":"application/json"}, body: JSON.stringify(body)
  } : {method});
  const result = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = result?.detail;
    throw new Error(Array.isArray(detail)
      ? detail.map(item => item.loc.at(-1).replaceAll("_"," ") + " · " + item.msg).join("; ")
      : detail || "Request failed (HTTP " + response.status + "). Please try again.");
  }
  if (!result) throw new Error("The server returned an unreadable response. Refresh and reopen the case.");
  return result;
}
function run(action, busyText, exclusive = false) {
  return async event => {
    event?.preventDefault();
    if (exclusive && working) return;
    const formValues = event?.currentTarget instanceof HTMLFormElement
      ? Object.fromEntries(new FormData(event.currentTarget)) : undefined;
    if (exclusive) {
      working = true;
      syncControls();
    }
    const button = event?.submitter || event?.currentTarget;
    if (button instanceof HTMLButtonElement) button.disabled = true;
    notice(busyText || "");
    try { await action(formValues); if (busyText) notice(""); }
    catch (error) { notice(error.message, true); }
    finally {
      if (exclusive) working = false;
      if (button instanceof HTMLButtonElement) button.disabled = false;
      syncControls();
    }
  };
}
function cardRow(parent, label, detail, status, style = "", tag = "div") {
  const item = node(tag,"","row");
  item.append(node("strong",label + " "));
  if (status) item.append(node("span",status,"badge " + style));
  if (detail) item.append(node("p",detail));
  parent.append(item);
  return item;
}
const money = sen => new Intl.NumberFormat("en-MY",{style:"currency",currency:"MYR"}).format(sen/100);
const casePath = suffix => "/api/cases/"+snapshot.case.case_id+(suffix || "");
const product = c => c.sku === "GLV-101" ? "Safety gloves" : c.sku;
function caseTitle(c) {
  const exception = {stock_short:"Inventory shortfall",budget_short:"Budget shortfall",staff_missing:"Workforce review"}[c.scenario];
  return (exception || "Customer order") + " · " + product(c);
}
function go(page) {
  if (location.hash === "#" + page) return;
  location.hash = page;
}
function router() {
  const page = location.hash.slice(1) || "home";
  if (!document.querySelector('[data-page][id="' + CSS.escape(page) + '"]')) return;
  for (const section of document.querySelectorAll("[data-page]")) section.hidden = section.id !== page;
  for (const link of el("navigation").querySelectorAll("a")) {
    if (link.hash === "#" + page) link.setAttribute("aria-current","page");
    else link.removeAttribute("aria-current");
  }
  window.scrollTo(0,0);
  el("main").focus({preventScroll:true});
}
window.addEventListener("hashchange",router);
function drawScenarios() {
  for (const scenario of scenarios) {
    const [key,title,mode,,problem,outcome] = scenario;
    const card = node("article","","scenario");
    const start = node("button","Start scenario");
    start.dataset.scenario = key;
    start.onclick = () => loadExample(scenario);
    card.append(node("span",sourceName[mode],"badge " + mode.toLowerCase()),node("h2",title),
      node("p",problem),node("p",outcome),node("small","Example: GLV-101 · 100 units · MYR 8,000 cost. Sales → Supply Chain → HR → Finance and Legal."),
      start);
    el("scenario-list").append(card);
  }
}
function loadExample(scenario = scenarios[1]) {
  editing = undefined;
  selectedScenario = scenario[0];
  const [,title,mode,fixture] = scenario;
  const values = {sku:"GLV-101",quantity:100,order:12000,cost:8000,requested_date:"2026-12-18",
    contract_ref:"DEMO-C-001",required_staff:3,available_staff:"",mode,scenario:fixture};
  for (const [field,value] of Object.entries(values)) form.elements[field].value=value;
  el("form-title").textContent = title;
  el("form-note").textContent = "Review the fictional order for the demo customer, then save to begin the assessment.";
  el("save").textContent = "Save business case";
  syncMode();
  go("create");
  if (!el("create").hidden) form.elements.sku.focus();
}
function resetForm() {
  form.reset();
  editing = selectedScenario = undefined;
  el("form-title").textContent = "Create Business Case";
  el("form-note").textContent = "Enter a fictional order. A case reference is assigned automatically when you save.";
  el("save").textContent = "Save business case";
  syncMode();
}
function syncMode() {
  el("scenario-field").hidden = form.elements.mode.value === "LIVE" || Boolean(selectedScenario);
}
async function dashboard() {
  cases = await request("/api/cases");
  const metrics = [
    ["All cases",cases.length],
    ["Needs attention",cases.filter(c=>["NEEDS_REVIEW","BLOCKED"].includes(c.state)).length],
    ["Ready for approval",cases.filter(c=>c.state==="READY_FOR_APPROVAL").length],
    ["Simulated approvals",cases.filter(c=>c.state==="APPROVED_SIMULATED").length]
  ];
  el("metrics").replaceChildren();
  for (const [label,count] of metrics) {
    const tile = node("div","","metric");
    tile.append(node("strong",count),node("span",label));
    el("metrics").append(tile);
  }
  el("case-list").replaceChildren();
  if (!cases.length) el("case-list").textContent = "No cases yet. Start a business scenario or create an order.";
  for (const c of cases) {
    const card = node("article","","scenario");
    const open = node("button","Open case");
    open.dataset.caseId=c.case_id;
    open.onclick=run(async()=>{
      selectedScenario=undefined;
      show(await request("/api/cases/"+c.case_id));
      go("workflow");
    });
    card.append(node("span",statusName[c.state] || c.state,"badge "+c.state.toLowerCase()),
      node("h2",caseTitle(c)),node("p",c.quantity+" units · "+money(c.cost_sen)+" estimated cost"),
      node("small",c.case_id+" · "+sourceName[c.mode]+" · delivery "+c.requested_date),open);
    el("case-list").append(card);
  }
}
function evidenceDescription(source,p) {
  if (source === "Sales") return p.account_count === undefined
    ? "Order fields recorded in the hub."
    : p.account_count+" stored CRM accounts and "+p.opportunity_count+" opportunities. "+(p.example ? p.example.opportunity_id+" is in "+p.example.stage+". " : "")+"Read-only sales context.";
  if (source === "Supply Chain") return p.on_hand === undefined ? "No stock quantity returned." : p.on_hand+" units of "+p.sku+" on hand. No stock reserved.";
  if (source === "Human Resources") return p.active_headcount === undefined
    ? (p.available_staff === undefined ? "No staffing count returned." : p.available_staff+" staff in the practice example.")
    : p.active_headcount+" active staff in "+p.department+"; "+p.on_approved_leave+" on approved leave. Confirm the case assignment separately.";
  return p.available_sen === undefined ? "No budget balance for the selected period." : money(p.available_sen)+" available. Contract review requires a person.";
}
function gateReason(g) {
  if (g.gate_name === "Budget") {
    const values=g.reason.match(/^([\d,]+) available \/ ([\d,]+) required \(MYR sen\)/);
    if (values) return money(Number(values[1].replaceAll(",","")))+" available versus "+money(Number(values[2].replaceAll(",","")))+" required.";
  }
  return g.reason;
}
function show(data) {
  if (snapshot?.case.case_id!==data.case.case_id || snapshot?.case.revision!==data.case.revision) {
    el("review").reset();
    el("decision").reset();
  }
  const keepAdvice = snapshot?.case.case_id===data.case.case_id &&
    snapshot.case.revision===data.case.revision &&
    JSON.stringify(snapshot.gates)===JSON.stringify(data.gates);
  snapshot = data;
  sessionStorage.setItem(activeCaseKey, data.case.case_id);
  if (!keepAdvice) {
    assistantResult = undefined;
    el("assistant-result").replaceChildren();
  }
  const c = data.case;
  el("workflow-empty").hidden = true;
  el("detail").hidden = false;
  el("title").textContent = caseTitle(c)+" · "+(statusName[c.state] || c.state);
  el("case-info").textContent = [c.case_id,"Revision "+c.revision,sourceName[c.mode],c.quantity+" units", "Delivery "+c.requested_date,
    "Revenue "+money(c.order_sen),"Cost "+money(c.cost_sen)].join(" · ");
  for (const p of document.querySelectorAll("[data-case-context]")) p.textContent = el("title").textContent+" · "+c.case_id;
  for (const id of ["gates","evidence","audit-list","report"]) el(id).replaceChildren();
  if (!data.gates.length) el("gates").textContent = "Assess readiness to evaluate this revision of the case.";
  for (const g of data.gates) cardRow(el("gates"),g.gate_name,gateReason(g),gateName[g.result],g.result.toLowerCase());
  if (!data.evidence.length) el("evidence").textContent = "No evidence collected for this revision.";
  for (const item of data.evidence) {
    const payload=JSON.parse(item.payload_json);
    const row=cardRow(el("evidence"),item.source,item.mode==="UNAVAILABLE"
      ? (item.error?.includes("practice only") ? "Simulated inventory outage in this practice case." : "Source could not provide usable evidence.")
      : evidenceDescription(item.source,payload),sourceName[item.mode],item.mode.toLowerCase());
    const details=node("details","");
    details.append(node("summary","Technical source details"),node("p",item.observed_at+" · "+(item.endpoint || "Practice-only evidence")),
      node("pre",JSON.stringify(payload,null,2)),node("small","Evidence "+item.evidence_id+" · "+(item.error || "SHA-256 "+item.payload_hash)));
    row.append(details);
  }
  for (const a of [...data.audit_events].reverse()) {
    const detail=JSON.parse(a.detail_json);
    const titles={CREATED:"Case created",EDITED:"Case updated",ASSESSED:"Evidence assessed",
      CONTRACT_REVIEWED:"Contract reviewed",APPROVED_SIMULATED:"Simulated approval",REJECTED:"Rejection recorded"};
    cardRow(el("audit-list"),titles[a.action] || a.action.replaceAll("_"," "),
      [a.actor,new Date(a.event_at).toLocaleString(),"Revision "+a.revision,detail.reason].filter(Boolean).join(" · "),"Completed","pass","li");
  }
  const currentDecision=data.decisions.find(record=>record.revision===c.revision);
  cardRow(el("report"),statusName[c.state] || c.state,currentDecision
    ? currentDecision.actor+" · "+currentDecision.reason : "There is no final decision for this revision.");
  for (const g of data.gates) cardRow(el("report"),g.gate_name,gateReason(g),gateName[g.result],g.result.toLowerCase());
  nextStep();
  drawTracker();
  syncControls();
}
function nextStep() {
  const c=snapshot.case;
  const unresolved=snapshot.gates.filter(g=>g.result!=="PASS").map(g=>g.gate_name);
  const [title,detail]=!snapshot.gates.length
    ? ["Assess this order","Collect departmental evidence before recording any review or decision."]
    : c.state==="READY_FOR_APPROVAL"
      ? ["Ready for a human management decision","Review the evidence and record a simulated approval or rejection."]
      : ["APPROVED_SIMULATED","REJECTED"].includes(c.state)
        ? ["Decision recorded","Open Audit History to see the decision reason and prior steps. To amend the order, edit the case first."]
        : ["Resolve the outstanding checks",unresolved.join(", ")+". Confirm staffing or review the contract as applicable. Reject if the business cannot proceed."];
  el("next-action").textContent=title;
  el("next-detail").textContent=selectedScenario==="outage"&&!snapshot.gates.length
    ? "Select Assess with practice outage to see how an unavailable stock source blocks a practice case."
    : detail;
}
function drawTracker() {
  const {case:c,evidence,gates,reviews,decisions}=snapshot;
  const gate=name=>gates.find(g=>g.gate_name===name)?.result;
  const source=name=>evidence.find(e=>e.source===name);
  const transport=name=>!source(name)?"Pending":source(name).mode==="UNAVAILABLE"?"Blocked":"Completed";
  const check=name=>({PASS:"Completed",FAIL:"Failed",UNKNOWN:"Blocked"})[gate(name)] || "Pending";
  const final=decisions.find(d=>d.revision===c.revision);
  const entries=[
    ["Create the customer order","Completed","Review the quantity, cost and requested date."],
    ["Retrieve sales context",transport("Sales"),"Customer360 supplies pipeline context; the order lives in this case."],
    ["Verify inventory",check("Stock"),"Compare the exact product’s stock with units requested."],
    ["Retrieve workforce context",transport("Human Resources"),"Headcount and leave are context rather than assignments."],
    ["Confirm staff for this order",c.available_staff===null?"Pending":"Completed",
      c.available_staff===null?"Use Edit case or confirm staffing after human confirmation.":c.available_staff+" staff recorded for this case."],
    ["Verify budget",check("Budget"),"Compare available budget with the estimated fulfilment cost."],
    ["Record contract review",reviews.length ? check("Contract") : "Pending","Open Approvals and enter the reviewer’s outcome and reason."],
    ["Get AI decision support",assistantResult?"Completed":"Pending","Open AI Assistant for a cited next action."],
    ["Resolve checks or request approval",["READY_FOR_APPROVAL","APPROVED_SIMULATED"].includes(c.state)?"Completed":gates.length?"Blocked":"Pending","Every mandatory check must pass for approval."],
    ["Record simulated decision",final?"Completed":"Pending","A manager records approval or rejection and the reason."],
    ["Read the case report and audit",final?"Completed":"Pending","Open Audit History for the full record."]
  ];
  el("tracker").replaceChildren();
  entries.forEach(([name,stage,detail],index)=>{
    const entry=cardRow(el("tracker"),(index+1)+" · "+name,detail,stage,stage.toLowerCase(),"li");
    const page=({6:"approvals",7:"assistant",8:"approvals",9:"approvals",10:"audit"})[index];
    if (page) {
      const link=node("a",({approvals:"Open approvals",assistant:"Open AI Assistant",audit:"View report"})[page]);
      link.href="#"+page;
      entry.append(link);
    }
  });
}
function syncControls() {
  const closed=snapshot && ["APPROVED_SIMULATED","REJECTED"].includes(snapshot.case.state);
  const assessed=Boolean(snapshot?.gates.length);
  const canApprove=snapshot?.case.state==="READY_FOR_APPROVAL";
  const canReview=assessed&&!closed&&!snapshot.reviews.length;
  el("review-help").textContent=canReview?"Record human review of this case revision.":"Assess an open case first. Each revision permits one contract review.";
  el("decision-help").textContent=canApprove?"All mandatory readiness checks passed. Review the evidence before deciding."
    : "Approval requires every readiness check to pass. An assessed case can be rejected with a reason.";
  for (const field of el("review").elements) field.disabled=!canReview||working;
  for (const field of el("decision").elements) field.disabled=!assessed||closed||working;
  const selector=el("decision").elements.outcome;
  selector.options[0].disabled=!canApprove;
  if (!canApprove) selector.value="REJECTED";
  el("summarise").disabled=!assessed;
  for (const id of ["assess","simulate-outage"]) el(id).disabled=working || !snapshot || closed;
  for (const id of ["edit","save"]) el(id).disabled=working;
  el("simulate-outage").hidden=snapshot?.case.mode!=="FIXTURE";
}
async function mutate(suffix,fields={}) {
  show(await request(casePath(suffix),"POST",{revision:snapshot.case.revision,...fields}));
  await dashboard();
}
form.onsubmit=run(async data=>{
  const {order,cost,...body}=data;
  body.order_sen=Math.round(Number(order)*100);
  body.cost_sen=Math.round(Number(cost)*100);
  body.quantity=Number(body.quantity);
  body.required_staff=Number(body.required_staff);
  body.available_staff=body.available_staff==="" ? null : Number(body.available_staff);
  if (body.mode==="LIVE") body.scenario="baseline";
  const nextId="E360-"+String(Math.max(0,...cases.map(c=>Number(c.case_id.slice(5))))+1).padStart(3,"0");
  const result=await request(editing ? "/api/cases/"+editing.case_id : "/api/cases",
    editing?"PATCH":"POST",editing?{...body,revision:editing.revision}:{...body,case_id:nextId});
  editing=undefined;
  show(result);
  go("workflow");
  await dashboard();
},"Saving case…",true);
el("load-example").onclick=()=>loadExample();
el("new-case").onclick=resetForm;
form.elements.mode.onchange=syncMode;
el("edit").onclick=()=>{
  editing=snapshot.case;
  const values={...editing,order:editing.order_sen/100,cost:editing.cost_sen/100};
  for (const input of form.elements) if (input.name in values) input.value=values[input.name] ?? "";
  el("form-title").textContent="Edit business case or confirm staffing";
  el("form-note").textContent="Saving an edit opens a new revision. Reassess before recording a decision.";
  el("save").textContent="Save case changes";
  syncMode();
  go("create");
};
el("probe").onclick=run(async()=>{
  el("services").replaceChildren();
  for (const s of await request("/api/system-health")) {
    let detail = "API responded. Run a case assessment to check order evidence.";
    let status = "Reachable";
    if (s.error) {
      status = "Unavailable";
      detail = s.source === "n8n"
        ? "Standalone automation service did not respond on port 5678. Case assessment can still run."
        : "The local service failed its status check. Check that it is running, then retry.";
    } else if (s.source === "Ollama") {
      status = !s.payload.model_installed ? "Model missing" : !s.payload.assistant_enabled ? "Assistant disabled" : "Model available";
      detail = s.payload.model + " is " + (s.payload.model_installed ? "installed" : "missing")
        + ". This check does not run inference.";
    } else if (s.source === "n8n") {
      detail = "Standalone automation service responded. This does not execute a workflow.";
    }
    cardRow(el("services"),s.source,detail,status,
      ["Reachable","Model available"].includes(status) ? "pass" : "unavailable");
  }
},"Checking local service availability…");
el("assess").onclick=run(()=>mutate("/assess"),"Collecting and evaluating evidence…",true);
el("simulate-outage").onclick=run(()=>mutate("/assess",{simulate_inventory_outage:true}),"Assessing a simulated inventory outage…",true);
el("summarise").onclick=run(async()=>{
  const result=await request(casePath("/summary"));
  assistantResult=result;
  const sources=snapshot.evidence.filter(e=>result.citations.includes(e.evidence_id)).map(e=>e.source);
  el("assistant-result").replaceChildren(node("span",result.mode,"badge"),node("p",result.summary),
    node("p",sources.length?"Evidence cited: "+sources.join(", "):"No source evidence cited."));
  drawTracker();
},"Preparing advice from stored evidence…");
el("review").onsubmit=run(async fields=>{
  await mutate("/reviews",fields);
  notice("Contract review recorded for the current revision.");
},null,true);
el("decision").onsubmit=run(async fields=>{
  await mutate("/decision",{...fields,request_id:crypto.randomUUID()});
  go("audit");
},null,true);
drawScenarios();
syncControls();
router();
run(async () => {
  const caseId = sessionStorage.getItem(activeCaseKey);
  if (caseId) show(await request("/api/cases/" + encodeURIComponent(caseId)));
  await dashboard();
}, "Loading the current case and case register…")();
