"use strict";
const API = "http://127.0.0.1:8104/api";
const groups = {
  Overview: {overview:"Command centre",audit:"Audit trail"},
  Payables: {invoices:"Invoice processing",approval:"Approval queue",expenses:"Expenses"},
  Contracts: {contracts:"Contract reader",risks:"Risk register"},
  Planning: {forecast:"Financial forecast",budgets:"Budgets"},
  Controls: {compliance:"Compliance",anomalies:"Anomaly detection"},
  Assistant: {assistant:"Finance assistant"}
};
const labels = Object.assign({},...Object.values(groups));
const main = document.getElementById("main");
const period = document.getElementById("period");
const notice = document.getElementById("notice");
const money = cents => new Intl.NumberFormat("en-MY",{style:"currency",currency:"MYR"}).format(cents/100);
const pct = value => (100*value).toFixed(1)+"%";
const esc = value => String(value ?? "").replace(/[&<>"']/g,char => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"})[char]);
const state = {page:"overview",records:{},selection:{},horizon:4,department:"",annual:false,generation:0};
const explanations = {
 overview:"Compare posted revenue, spending and budget commitments for the selected month. Pending reviews and risks are counted across the workspace.",
 invoices:"Upload a fictional PDF or a scanned PNG/JPEG. Compare the original with extracted fields, correct them, and send the record to the approval queue.",
 approval:"Check the purchase order, approved supplier, arithmetic and duplicates. A final human approval posts one expense entry to the ledger.",
 expenses:"Record fictional operating expenses, assign a department and category, attach supporting evidence, and send for human review.",
 contracts:"Compare the original agreement with numbered passages and request an optional cited local model observation. Use the risk register to record a decision.",
 risks:"Review rule-based findings by severity. The cited passage shows what triggered the check. No finding establishes enforceability.",
 forecast:"Compare a fitted linear trend with the previous-month baseline on six chronological test months. The future operating result is projected revenue minus projected expenses.",
 budgets:"Compare approved spending against the stored limit. Positive variance means money remains. Edit a monthly budget or view the annual aggregate.",
 compliance:"Configure fictional internal controls and investigate exceptions. These checks do not determine statutory compliance.",
 anomalies:"Isolation Forest flags unusual combinations of amount, frequency, timing and repeats. An anomaly requires investigation and does not establish fraud.",
 audit:"Search recorded actions by actor, record or event. The history is persistent and does not provide tamper-proof guarantees.",
 assistant:"Ask about available financial records, forecasts, contracts or policies. Verify the supplied citations before using an answer."
};
const options = (values, selected) => values.map(x=>'<option '+(String(x)===String(selected)?"selected":"")+'>'+esc(x)+'</option>').join("");
const input = (label,name,value="",type="text") => '<label>'+esc(label)+'<input name="'+name+'" value="'+esc(value)+'" type="'+type+'" required></label>';
const dropdown = (label,name,values,selected) => '<label>'+esc(label)+'<select name="'+name+'">'+options(values,selected)+'</select></label>';
const pill = label => '<span class="pill '+(/Approved|Resolved|Pass/.test(label)?"good":/High|Rejected|Fail/.test(label)?"risk":"")+'">'+esc(label)+'</span>';
const surface = (title,body) => '<section class="surface"><h2>'+esc(title)+'</h2>'+body+'</section>';
const stats = rows => '<div class="band">'+rows.map(([key,val,note])=>'<div class="stat"><span>'+esc(key)+'</span><strong>'+esc(val)+'</strong><span>'+esc(note)+'</span></div>').join("")+'</div>';
function table(head, rows, searchable=false) {
  return (searchable?'<label>Filter rows <input type="search" data-filter placeholder="Type a value"></label>':'')+
    '<div class="scroll"><table><thead><tr>'+head.map(h=>'<th scope="col">'+esc(h)+'</th>').join("")+
    '</tr></thead><tbody>'+(rows.length?rows.map(r=>'<tr>'+r.map(c=>'<td>'+c+'</td>').join("")+'</tr>').join(""):'<tr><td colspan="'+head.length+'">No matching records.</td></tr>')+'</tbody></table></div>';
}
async function api(path,method="GET",data) {
  const response=await fetch(API+path,{method,headers:data instanceof FormData||data===undefined?{}:{"Content-Type":"application/json"},
    body:data instanceof FormData?data:data===undefined?undefined:JSON.stringify(data)});
  const result=await response.json();
  if(!response.ok) throw Error(typeof result.detail==="string"?result.detail:result.detail?.map(x=>x.msg).join("; ")||"Request failed.");
  return result;
}
function chart(series, caption) {
  const colors=["#168a78","#926725","#a73636"], width=820,height=245;
  const vals=series.flatMap(s=>s.values), lo=Math.min(...vals,0), hi=Math.max(...vals,1);
  const count=Math.max(...series.map(s=>s.values.length),2);
  const xpos=i=>60+i*730/(count-1), ypos=v=>205-(v-lo)*177/(hi-lo||1);
  const guides=Array.from({length:5},(_,i)=>{
    const v=lo+(hi-lo)*i/4,y=ypos(v);
    return '<path d="M60 '+y+' H790" stroke="#dce2eb"/><text x="2" y="'+(y+4)+'" font-size="13">'+esc((v/100000).toFixed(0))+'k</text>';
  }).join("");
  const lines=series.map((line,j)=>{
    const coords=line.values.map((v,i)=>xpos(i)+","+ypos(v)).join(" ");
    return '<polyline fill="none" stroke="'+colors[j]+'" stroke-width="3" points="'+coords+'"/>'+
      line.values.map((v,i)=>'<circle cx="'+xpos(i)+'" cy="'+ypos(v)+'" r="4" fill="'+colors[j]+'"><title>'+
      esc(line.name+' · '+(line.labels?.[i]||("Period "+(i+1)))+': '+money(v))+'</title></circle>').join("");
  }).join("");
  return '<svg class="metric-chart" viewBox="0 0 '+width+' '+height+'" role="img" aria-label="'+esc(caption)+'">'+guides+lines+
    series.map((s,i)=>'<text x="'+(65+i*245)+'" y="235" fill="'+colors[i]+'" font-size="15">'+esc(s.name)+'</text>').join("")+
    '</svg><p class="chart-note">'+esc(caption)+' Point labels show the exact value and reporting period.</p>';
}
function sectionLinks() {
  const active=Object.entries(groups).find(([,items])=>state.page in items)?.[0]||"Overview";
  document.getElementById("primary").innerHTML=Object.entries(groups).map(([name,items])=>
    '<a class="'+(active===name?"active":"")+'" href="#'+Object.keys(items)[0]+'">'+name+'</a>').join("");
  document.getElementById("secondary").innerHTML=Object.entries(groups[active]).map(([key,name])=>
    '<a '+(key===state.page?'class="active" aria-current="page"':'')+' href="#'+key+'">'+name+'</a>').join("");
}
async function render() {
  const generation=++state.generation;
  state.page=labels[location.hash.slice(1)]?location.hash.slice(1):"overview";
  sectionLinks();
  const header='<p class="eyebrow">Financial Intelligence Terminal</p><h1>'+labels[state.page]+'</h1><p class="intro">'+explanations[state.page]+'</p>';
  main.innerHTML=header+'<p>Loading records…</p>';
  try {
    const data=await api("/records?period="+encodeURIComponent(state.annual?period.value.slice(0,4):period.value));
    if(generation!==state.generation)return;
    state.records=data;
    const body=await screens[state.page]();
    if(generation===state.generation) main.innerHTML=header+body;
  } catch(e) { if(generation===state.generation)main.innerHTML=header+'<p class="surface" role="alert">'+esc(e.message)+'</p>'; }
}
const selectButton=(kind,id)=>'<button type="button" class="plain" data-select="'+kind+'" data-id="'+id+'">Open #'+id+'</button>';
const uploadForm=(kind,accept)=>'<form data-act="upload" data-kind="'+kind+'" class="controls"><label>Fictional document <input name="file" type="file" accept="'+accept+'" required></label><button>Upload and extract</button></form>';
const docUrl=id=>API+"/documents/"+id+"?download=true";
async function preview(id) {
  const data=await api("/documents/"+id);
  const original=data.mime==="application/pdf"?'<iframe title="Original PDF" class="document" src="'+docUrl(id)+'"></iframe>':
    data.mime.startsWith("image/")?'<img class="scan" alt="Original uploaded invoice scan" src="'+docUrl(id)+'">':
    '<p class="clause">'+esc(data.body).replace(/\n/g,"<br>")+'</p>';
  return surface(data.name,'<p>'+esc(data.method)+' · <a href="'+docUrl(id)+'" target="_blank" rel="noopener">Open original</a></p>'+original);
}
function review(entity,id,actions){
  return '<form data-act="review" data-entity="'+entity+'" data-id="'+id+'" class="controls">'+
    dropdown("Reviewer","actor",state.records.reviewers.slice(1))+dropdown("Decision","action",actions)+
    input("Reason","reason")+'<button>Record decision</button></form>';
}
function checks(item) {
  const fields=[["Unique supplier/number",!item.checks.duplicate],["Approved supplier",item.checks.supplier],
    ["Purchase order matches",item.checks.po],["Arithmetic matches",item.checks.arithmetic],["Required fields and dates",item.checks.required]];
  return table(["Control","Result"],fields.map(([label,v])=>[label,pill(v?"Pass":"Fail")]))+
    '<p class="chart-note">'+(item.checks.secondary?"A different reviewer must complete secondary approval.":"One reviewer is sufficient for this amount.")+'</p>';
}
function invoiceList() {
  return table(["Invoice","Supplier","Purchase order","Total","Status"],state.records.invoices.map(i=>
    [selectButton("invoice",i.id)+" "+esc(i.number),esc(i.supplier),esc(i.po),money(i.total),pill(i.status)]),true);
}
const current=(items,key)=>items.find(x=>x.id===state.selection[key])||items[0];
function resultBox(data) {
  return '<h3>'+esc(data.engine)+'</h3><p>'+esc(data.answer)+'</p>'+Object.entries(data.sources).map(([key,value])=>
    '<p class="clause"><b>'+esc(key)+'</b> '+esc(value)+'</p>').join("");
}
const screens = {
 overview() {
   const d=state.records, ledger=d.ledger.filter(x=>x.period===period.value);
   const total=kind=>ledger.find(x=>x.kind===kind)?.amount||0;
   const pending=d.invoices.filter(x=>["Pending","Second review"].includes(x.status));
   const months=[...new Set(d.ledger.filter(x=>x.period<=period.value).map(x=>x.period))].slice(-12);
   const variance=d.budgets.reduce((a,b)=>a+b.variance,0);
   return stats([["Revenue",money(total("Revenue")),"Posted income"],["Operating expenses",money(total("Expense")),"Posted expenditure"],
      ["Operating result",money(total("Revenue")-total("Expense")),"Revenue less expenses"],["Outstanding invoices",money(pending.reduce((a,b)=>a+b.total,0)),"Pending invoice values"],
      ["Pending approvals",pending.length+d.expenses.filter(x=>x.status==="Pending").length,"Invoices and expenses"],
      ["Budget remaining",money(variance),"Limit less posted spend"],["Open contract risks",d.findings.filter(x=>["Open","Escalated"].includes(x.status)).length,"Open and escalated"],
      ["Open compliance exceptions",d.exceptions.filter(x=>x.status!=="Resolved").length,"Across fictional policies"]])+
      surface("Posted monthly flows",chart(["Revenue","Expense"].map(kind=>({name:kind,labels:months,values:months.map(m=>d.ledger.find(x=>x.period===m&&x.kind===kind)?.amount||0)})),
        "MYR thousands · selected period and up to 11 earlier months."))+
      '<div class="split">'+surface("Action queue",'<p><a href="#approval">'+pending.length+' invoice reviews</a> · <a href="#compliance">Investigate compliance controls</a></p>')+
      surface("Recent activity",'<ol class="timeline">'+d.audit.slice(0,5).map(a=>'<li>'+esc(a.action+" · "+a.entity+" #"+a.record_id)+'</li>').join("")+'</ol>')+'</div>';
 },
 async invoices() {
   const d=state.records,item=current(d.invoices,"invoice");
   const list=surface("Intake and documents",uploadForm("invoice",".pdf,.png,.jpeg,.jpg")+invoiceList());
   if(!item)return list;
   const form=item.status==="Pending"?'<form data-act="invoice" data-id="'+item.id+'" class="form-grid">'+
     input("Invoice number","number",item.number)+dropdown("Supplier code","supplier",["",...d.suppliers.map(x=>x.code)],item.supplier)+
     dropdown("Order reference","po",["",...d.orders.map(x=>x.code)],item.po)+input("Invoice date","issued",item.issued,"date")+
     input("Due date","due",item.due,"date")+input("Currency","currency",item.currency)+
     dropdown("Department","department",Object.keys(d.departments),item.department)+input("Subtotal (cents)","subtotal",item.subtotal,"number")+
     input("Tax (cents)","tax",item.tax,"number")+input("Total (cents)","total",item.total,"number")+
     '<label>Line items (description | cents)<textarea name="lines" rows="4">'+esc(item.lines.map(l=>l.description+" | "+l.amount).join("\n"))+
     '</textarea></label><input type="hidden" name="revision" value="'+item.revision+'"><button>Save corrections</button></form>':'<p>'+pill(item.status)+'</p>';
   return list+'<div class="split">'+await preview(item.document_id)+surface("Extracted invoice #"+item.id,form+checks(item)+'<p><a href="#approval">Go to approval queue</a></p>')+'</div>';
 },
 approval() {
   const item=current(state.records.invoices,"invoice");
   return surface("Invoices awaiting decision or already reviewed",invoiceList())+(item?
      '<div class="split">'+surface("Controls for invoice #"+item.id,checks(item))+
      surface("Approval timeline",'<ol class="timeline">'+state.records.audit.filter(a=>a.entity==="Invoice"&&Number(a.record_id)===item.id)
        .map(a=>'<li>'+esc(a.ts+" · "+a.actor+" · "+a.action+" · "+a.detail)+'</li>').join("")+'</ol>'+
        (["Pending","Second review"].includes(item.status)?review("invoices",item.id,["Approve","Reject"]):pill(item.status)))+'</div>':"");
 },
 expenses() {
   const d=state.records,item=d.expenses.find(x=>x.id===state.selection.expense);
   const v=item||{}, categories=["Technology","Travel","Office","Professional services","Other"];
   const form='<form data-act="expense" data-id="'+(item?.id||"")+'" class="form-grid">'+input("Description","description",v.description)+
     dropdown("Department and cost centre","department",Object.keys(d.departments),v.department)+
     dropdown("Category","category",categories,v.category)+input("Amount in cents","total",v.total,"number")+
     input("Period","period",v.period||period.value,"month")+
     '<label>Supporting file (optional on submission)<input name="file" type="file" accept=".pdf,.png,.jpg,.txt"></label>'+
     '<button type="button" data-task="categorise" class="plain">Suggest category with AI</button><button>Save expense</button>'+
     '<button type="button" data-select="expense" data-id="0" class="plain">New expense</button></form>';
   return surface("Expense ledger",table(["Record","Description","Cost centre","Category","Amount","Status"],
      d.expenses.map(e=>[selectButton("expense",e.id),esc(e.description),esc(d.departments[e.department]),esc(e.category),money(e.total),pill(e.status)]),true))+
      '<div class="split">'+surface(item?"Edit expense #"+item.id:"Create expense",item&&item.status!=="Pending"?pill(item.status):form)+
      surface("Expense analytics and review",table(["Category","Approved amount"],categories.map(c=>[
        c,money(d.expenses.filter(e=>e.status==="Approved"&&e.category===c&&e.period===period.value).reduce((a,e)=>a+e.total,0))
      ]))+(item?.document_id?'<p><a href="'+docUrl(item.document_id)+'" target="_blank" rel="noopener">Supporting document</a></p>':"")+
        (item?.status==="Pending"?review("expenses",item.id,["Approve","Reject"]):""))+'</div>';
 },
 async contracts() {
   const list=state.records.contracts,item=current(list,"contract");
   const intake=surface("Contract intake",uploadForm("contract",".pdf,.txt")+table(["Record","Title","Parties","Expiry"],list.map(c=>
     [selectButton("contract",c.id),esc(c.title),esc(c.parties),esc(c.expires)]),true));
   if(!item)return intake;
   return intake+'<div class="split">'+await preview(item.document_id)+surface("Numbered source passages",
     item.clauses.map((c,i)=>'<p class="clause"><b>'+Number(i+1)+'</b> '+esc(c)+'</p>').join("")+
     '<button data-task="contract" data-id="'+item.id+'">Request cited AI observation</button><div id="answer" aria-live="polite"></div><p><a href="#risks">Open risk register</a></p>')+'</div>';
 },
 risks() {
   const data=state.records.findings;
   const item=current(data,"finding");
   return surface("Severity matrix",table(["Severity","Open","Escalated","Reviewed"],["High","Medium"].map(level=>[level,...[
     ["Open"],["Escalated"],["Dismissed","Acknowledged"]].map(statuses=>String(data.filter(x=>x.severity===level&&statuses.includes(x.status)).length))])))+
     '<div class="split">'+surface("Deterministic findings",table(["Record","Rule","Severity","Status"],data.map(f=>
       [selectButton("finding",f.id),esc(f.rule),pill(f.severity),pill(f.status)]),true))+
     (item?surface("Finding #"+item.id, '<p class="clause">'+esc(item.passage||"No matching clause found.")+'</p><p>'+esc(item.action)+'</p>'+
       review("findings",item.id,["Acknowledged","Dismissed","Escalated"])):"")+'</div>';
 },
 async forecast() {
   const f=await api("/forecast?horizon="+state.horizon+"&department="+encodeURIComponent(state.department));
   const last=f.history.map(x=>x.period);
   const values=f.series;
   return surface("Forecast controls",'<form data-act="forecast" class="controls">'+input("Months","horizon",state.horizon,"number")+
      dropdown("Department","department",["",...Object.keys(state.records.departments)],state.department)+'<button>Calculate</button></form>')+
      '<div class="split">'+surface("Recorded monthly history",chart(["revenue","expenses"].map(key=>({name:key,labels:last,values:f.history.map(x=>x[key])})),"MYR thousands · posted history."))+
      surface("Future estimates",chart(["revenue","expenses"].map(key=>({name:key,values:values[key].future.map(x=>x*100)})),
        "MYR thousands · future months, left to right.")+
        table(["Month ahead","Revenue","Expenses","Operating result"],f.operating.map((x,i)=>[i+1,money(values.revenue.future[i]*100),money(values.expenses.future[i]*100),money(x*100)])))+'</div>'+
      surface("Historical backtest · six later months",table(["Series","Baseline MAE","Trend MAE","Baseline RMSE","Trend RMSE"],Object.entries(values).map(([k,v])=>
        [k,money(v.baseline_mae*100),money(v.model_mae*100),money(v.baseline_rmse*100),money(v.model_rmse*100)]))+
        '<p class="chart-note">Mean absolute error (MAE) measures the usual miss. Root mean squared error (RMSE) gives larger misses more weight. Lower is better on the same holdout. Forecast confidence intervals are unavailable.</p>');
 },
 async budgets() {
   const d=state.records;
   const assessments=await Promise.all(d.budgets.map(b=>api("/forecast?horizon=1&department="+encodeURIComponent(b.department))));
   return surface("Budget position",'<button type="button" class="plain" data-task="annual">'+(state.annual?"View monthly":"View annual")+'</button>'+
     table(["Period","Department","Budget","Posted expenses","Budget remaining","Threshold","Next month vs reference budget"],
      d.budgets.map((b,i)=>[esc(b.period),esc(b.department),money(b.amount),money(b.actual),money(b.variance),
       state.annual?"Monthly thresholds apply":b.threshold+"%",pill(state.annual?"Monthly only":
       assessments[i].series.expenses.future[0]*100>b.amount?"Above budget":"Within budget")]),true)+
     '<p class="chart-note">The next-month estimate is compared with this selected reference budget. It does not establish overspending.</p>')+
     surface("Edit a monthly budget",'<form data-act="budget" class="form-grid">'+input("Budget month","period",period.value,"month")+
       dropdown("Department","department",Object.keys(d.departments))+input("Budget in cents","amount","","number")+
       input("Overspend tolerance (%)","threshold","5","number")+'<button>Save budget</button></form>');
 },
 compliance() {
   const d=state.records,item=current(d.exceptions,"exception");
   return surface("Policy register",'<button data-task="evaluate">Re-evaluate controls</button>'+table(["Policy","Description","Configuration"],
     d.policies.map(p=>[esc(p.code+" · "+p.title),esc(p.description),'<form class="controls" data-act="policy" data-id="'+p.code+'">'+
     input("Threshold","threshold",p.threshold,"number")+dropdown("Status","enabled",["Enabled","Disabled"],p.enabled?"Enabled":"Disabled")+'<button>Save</button></form>'])))+
     '<div class="split">'+surface("Exceptions and investigation queue",table(["Record","Source","Severity","Status"],
      d.exceptions.map(e=>[selectButton("exception",e.id),esc(e.policy+" · "+e.entity+" #"+e.record_id),pill(e.severity),pill(e.status)]),true))+
      (item?surface("Investigation #"+item.id,'<p>'+esc(item.detail)+'</p><p>'+esc(item.comment)+'</p>'+
      review("exceptions",item.id,["Investigating","Resolved"])):"")+'</div>';
 },
 async anomalies() {
   const a=await api("/anomalies");
   const selected=current(a.records,"anomaly");
   return stats([["Training examples",a.train,"Separate normal-data training set"],["Flagged correctly",a.tp,"Injected cases detected"],
     ["False alerts / missed",a.fp+" / "+a.fn,"False positives / false negatives"],
     ["Precision / recall",pct(a.precision)+" / "+pct(a.recall),"Correct flags / known anomalies detected"]])+
     surface("Holdout transactions",table(["Record","Amount","Hour","Transactions","Repeat","Score","Model flag","Review"],
      a.records.map(r=>[selectButton("anomaly",r.id),money(r.amount),r.hour,r.frequency,r.repeated?"Yes":"No",r.score,
      pill(r.flag?"High inquiry":"Within boundary"),pill(r.status)]),true))+
      (selected?surface("Review transaction #"+selected.id,'<p>Positive scores are beyond the model boundary. Check business context and evidence before resolving.</p>'+
      '<p>'+esc(selected.comment)+'</p>'+review("anomalies",selected.id,["Investigating","Resolved"])):"");
 },
 audit() {
   return surface("Stored actions",table(["Time (UTC)","Synthetic actor","Event","Record","Detail"],state.records.audit.map(a=>
     [esc(a.ts),esc(a.actor),esc(a.action),esc(a.entity+" #"+a.record_id),esc(a.detail)]),true));
 },
 assistant() {
   return '<div class="split">'+surface("Ask about the workspace",'<form data-act="assistant"><label>Question<br><textarea name="question" rows="5" cols="53" minlength="5" maxlength="500" required placeholder="What are the current budget variances?"></textarea></label><button>Retrieve and answer</button></form>')+
    surface("Answer and evidence",'<div id="answer" aria-live="polite"><p>Sources will appear here. Questions and excerpts stay local.</p></div>')+'</div>';
 }
};
async function execute(form) {
  const data=new FormData(form), v=Object.fromEntries(data), {act,id,entity,kind}=form.dataset;
  if(act==="upload"){const result=await api("/upload/"+kind,"POST",data);state.selection[kind]=result.id;return result.method+" · record #"+result.id;}
  if(act==="invoice"){
    v.lines=v.lines.split("\n").filter(x=>x.trim()).map(x=>{const [description,amount]=x.split("|");return {description:description.trim(),amount:Number(amount)};});
    for(const key of ["subtotal","tax","total","revision"])v[key]=Number(v[key]);
    await api("/invoices/"+id,"PUT",v);
  }
  if(act==="review"){const suffix=["invoices","expenses","findings"].includes(entity)?"/decision":"/review";
    return (await api("/"+entity+"/"+id+suffix,"POST",v)).status;}
  if(act==="expense"){
    let doc=state.records.expenses.find(x=>String(x.id)===id)?.document_id||null;
    if(v.file?.size){const payload=new FormData();payload.set("file",v.file);doc=(await api("/upload/expense","POST",payload)).document_id;}
    delete v.file; v.document_id=doc;v.total=Number(v.total);
    state.selection.expense=(await api("/expenses"+(id?"/"+id:""),id?"PUT":"POST",v)).id;
  }
  if(act==="forecast"){state.horizon=Math.max(1,Math.min(12,Number(v.horizon)));state.department=v.department;}
  if(act==="budget"){await api("/budgets","PUT",{...v,amount:Number(v.amount),threshold:Number(v.threshold)});}
  if(act==="policy"){await api("/policies/"+id,"PUT",{threshold:Number(v.threshold),enabled:v.enabled==="Enabled"});}
  if(act==="assistant"){document.getElementById("answer").innerHTML=resultBox(await api("/assistant","POST",v));return null;}
  return "Saved";
}
main.addEventListener("submit", async e=>{
  const form=e.target.closest("form[data-act]");
  if(!form)return;
  e.preventDefault();
  if(e.submitter)e.submitter.disabled=true;
  try{const message=await execute(form);notice.textContent=message||"";if(message)await render();}
  catch(error){notice.textContent=error.message;}
  finally{if(e.submitter)e.submitter.disabled=false;}
});
main.addEventListener("click",async e=>{
  const button=e.target.closest("button[data-select],button[data-task]");
  if(!button)return;
  const {select,task,id}=button.dataset;
  if(select){state.selection[select]=Number(id);return render();}
  button.disabled=true;
  try{
    if(task==="annual"){state.annual=!state.annual;await render();}
    if(task==="evaluate"){await api("/policies/evaluate","POST");notice.textContent="Policy scan complete.";await render();}
    if(task==="contract"){document.getElementById("answer").innerHTML=resultBox(await api("/contracts/"+id+"/analysis","POST"));}
    if(task==="categorise"){const form=button.closest("form");const data=await api("/expenses/categorise","POST",{question:form.elements.description.value});
      form.elements.category.value=data.category;notice.textContent=data.engine+" suggested "+data.category+". Review before saving.";}
  }catch(e){notice.textContent=e.message;}
  finally{button.disabled=false;}
});
main.addEventListener("input",e=>{
  if(e.target.matches("[data-filter]")){
    const term=e.target.value.toLowerCase();
    e.target.closest("section").querySelectorAll("tbody tr").forEach(row=>row.hidden=!row.textContent.toLowerCase().includes(term));
  }
});
document.getElementById("modules").innerHTML=options(Object.values(labels));
document.getElementById("command").addEventListener("change",e=>{
  const key=Object.keys(labels).find(id=>labels[id]===e.target.value);
  if(key){location.hash=key;e.target.value="";}
});
window.addEventListener("hashchange",()=>{state.annual=false;notice.textContent="";render();});
period.addEventListener("change",render);
render();
