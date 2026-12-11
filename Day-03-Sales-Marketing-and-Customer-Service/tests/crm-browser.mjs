// Verify the running hub in an installed Chromium browser. Uses Node 22+.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {mkdir, mkdtemp, writeFile} from "node:fs/promises";
import {tmpdir} from "node:os";
import {join} from "node:path";

const [browser, output, base = "http://127.0.0.1:3113"] = process.argv.slice(2);
const directory = await mkdtemp(join(tmpdir(), "customer360-browser-"));
const child = spawn(browser, ["--headless=new", "--disable-gpu", "--no-first-run",
  "--remote-debugging-port=9336", "--user-data-dir=" + directory, "about:blank"], {stdio:"ignore"});
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
let socket;
try {
  let targets;
  for (let i = 0; i < 30 && !targets; i++) {
    try { targets = await (await fetch("http://127.0.0.1:9336/json/list")).json(); }
    catch { await sleep(300); }
  }
  socket = new WebSocket(targets.find(t => t.type === "page").webSocketDebuggerUrl);
  await new Promise((resolve,reject) => {
    socket.addEventListener("open", resolve, {once:true});
    socket.addEventListener("error", reject, {once:true});
  });
  let id = 0;
  function send(method, params = {}) {
    const request = ++id;
    return new Promise((resolve,reject) => {
      function receive(event) {
        const message = JSON.parse(event.data);
        if (message.id !== request) return;
        socket.removeEventListener("message", receive);
        if (message.error) reject(Error(message.error.message));
        else resolve(message.result);
      }
      socket.addEventListener("message", receive);
      socket.send(JSON.stringify({id:request, method, params}));
    });
  }
  async function evaluate(expression) {
    const reply = await send("Runtime.evaluate",{expression,returnByValue:true,awaitPromise:true});
    if (reply.exceptionDetails) throw Error(reply.exceptionDetails.text);
    return reply.result.value;
  }
  async function wait(expression) {
    for (let i = 0; i < 240; i++) {
      if (await evaluate(expression)) return;
      await sleep(250);
    }
    throw Error("UI assertion timed out: " + expression);
  }
  await mkdir(output,{recursive:true});
  await send("Emulation.setDeviceMetricsOverride",{width:1440,height:1050,deviceScaleFactor:1,mobile:false});
  const click=selector=>evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
  const shot=async(name,selector)=>{
    if (selector) await evaluate(`document.querySelector(${JSON.stringify(selector)}).scrollIntoView()`);
    else await evaluate("scrollTo(0,0)");
    const {data}=await send("Page.captureScreenshot",{format:"png"});
    await writeFile(join(output,name+".png"),Buffer.from(data,"base64"));
  };
  async function open(module) {
    await send("Page.navigate",{url:base+"/?module="+module});
    await wait(`location.search === ${JSON.stringify("?module="+module)} && document.readyState==="complete" && !!document.querySelector("main h1")`);
  }
  async function submit(selector, values, button, expected) {
    const origin=await evaluate("performance.timeOrigin");
    await evaluate(`{
      const form=document.querySelector(${JSON.stringify(selector)});
      for(const [name,value] of Object.entries(${JSON.stringify(values)})){form.elements[name].value=value}
      const control=form.querySelector(${JSON.stringify(button)});
      if(!form.checkValidity())throw Error("Invalid input: "+[...form.elements].filter(el=>!el.validity?.valid).map(el=>el.name));
      control.click();
    }`);
    await wait(`performance.timeOrigin !== ${origin} && document.readyState==="complete" && !!document.querySelector(${JSON.stringify(expected)})`);
  }
  async function get(entity) {
    const response=await fetch(base+"/api/records/"+entity);
    assert.equal(response.status,200);
    return await response.json();
  }
  await open("dashboard");
  await shot("00-home");
  await open("crm");
  const accountName="Browser Demo Alder";
  await submit('form.record-form:has([value="accounts"])',{name:accountName,segment:"Growth",value:"25000",health:"Active",next_step:"Review demo order"},'[value="save"]','.notice');
  const account=(await get("accounts")).find(x=>x.name===accountName);
  assert.ok(account);
  await shot("16-account-created",".notice");
  await submit('form.record-form:has([value="contacts"])',{account_id:account.id,name:"Demo account contact",role:"Operations"},'[value="save"]','.notice');
  assert.ok((await get("contacts")).some(x=>x.account_id===account.id));
  await open("leads");
  await submit('form.record-form:has([value="leads"])',{account_id:account.id,channel:"Webinar",stage:"Qualified",engagement:92,visits:18,fit:91,days_idle:2},'[value="save"]','.notice');
  const lead=(await get("leads")).find(x=>x.account_id===account.id);
  assert.ok(JSON.parse(lead.score).probability>.8);
  const conversion=`form.linked-action:has([value="${lead.id}"])`;
  await evaluate(`document.querySelector(${JSON.stringify(conversion)}).closest("details").open=true`);
  await submit(conversion,{name:"Browser linked opportunity",value:4300,close_month:"2027-01"},'[value="convert"]','.notice');
  const opportunity=(await get("opportunities")).find(x=>x.lead_id===lead.id);
  assert.ok(opportunity);
  await send("Page.navigate",{url:`${base}/?module=pipeline&entity=opportunities&edit=${opportunity.id}`});
  await wait('document.querySelector(".record-form [name=record_id]")?.value==='+JSON.stringify(opportunity.id));
  await submit('form.record-form',{stage:"Proposal"},'[value="save"]','.notice');
  assert.equal((await get("opportunities")).find(x=>x.id===opportunity.id).stage,"Proposal");
  await shot("17-opportunity-proposal",".viz");
  await open("scoring");
  await submit(".lab form",{record_id:lead.id},"button","#result");
  assert.match(await evaluate('document.querySelector("#result").textContent'),/Estimated conversion/);
  await shot("18-live-score","#result");
  await open("campaigns");
  await submit('form.record-form',{name:"Browser demo webinar",channel:"Email",status:"Planned",impressions:0,clicks:0,conversions:0,spend:0},'[value="save"]','.notice');
  const campaign=(await get("campaigns")).find(x=>x.name==="Browser demo webinar");
  await open("studio");
  await submit(".lab form",{campaign_id:campaign.id,channel:"Email",audience:"warehouse operations managers",brief:"Invite teams to a free 20-minute inventory webinar covering alert setup and cycle-count review."},"button","#result");
  const draft=await evaluate('document.querySelector("details[open] textarea[name=body]")?.value');
  assert.ok(draft);
  await shot("19-ollama-draft","#result");
  await submit('details[open] form:has([name=body])',{body:draft+"\nReviewed for the fictional campaign.",status:"Reviewed"},'[value="edit_draft"]','.notice');
  await evaluate('document.querySelector("form:has([value=approve_campaign])").closest("details").open=true');
  await submit('form:has([value=approve_campaign])',{},'[value="approve_campaign"]','.notice');
  assert.equal((await get("campaigns")).find(x=>x.id===campaign.id).status,"Approved (simulation)");
  await shot("20-campaign-approved",".notice");
  await open("feedback");
  await submit("form.record-form",{account_id:account.id,channel:"Email",comment:"The update broke our exports. Support was slow and frustrating."},'[value="save"]','.notice');
  const feedback=(await get("feedback")).find(x=>x.account_id===account.id);
  assert.equal(JSON.parse(feedback.analysis).label,"Negative");
  const service=`form.linked-action:has([value="${feedback.id}"])`;
  await evaluate(`document.querySelector(${JSON.stringify(service)}).closest("details").open=true`);
  await submit(service,{issue:"Browser export issue"},'[value="ticket"]','.notice');
  const ticket=(await get("tickets")).find(x=>x.feedback_id===feedback.id);
  assert.ok(ticket);
  await send("Page.navigate",{url:`${base}/?module=tickets&entity=tickets&edit=${ticket.id}`});
  await wait('document.querySelector(".record-form [name=record_id]")?.value==='+JSON.stringify(ticket.id));
  await submit("form.record-form",{status:"Resolved",notes:"Checked a fictional workaround."},'[value="save"]','.notice');
  assert.equal((await get("tickets")).find(x=>x.id===ticket.id).status,"Resolved");
  await shot("21-resolved-ticket",".viz");
  await open("sentiment");
  await submit(".lab form",{record_id:feedback.id},"button","#result");
  assert.match(await evaluate('document.querySelector("#result").textContent'),/Negative/);
  await shot("22-stored-sentiment","#result");
  await open("chatbot");
  await submit(".lab form",{account_id:account.id,question:"How many days after delivery can I return unopened hardware?"},"button","#result");
  assert.match(await evaluate('document.querySelector("#result").textContent'),/\[CS-01\]/);
  await shot("23-cited-answer","#result");
  await open("chatbot");
  await submit(".lab form",{question:"What is the chemical composition of the farthest star?"},"button","#result");
  assert.match(await evaluate('document.querySelector("#result").textContent'),/specialist|citation validation/i);
  await evaluate('document.querySelector("form:has([value=escalate])").closest("details").open=true');
  await submit('form:has([value=escalate])',{},'[value="escalate"]','.notice');
  await shot("24-escalation",".notice");
  const routes=["dashboard","leads","scoring","pipeline","crm","forecast","campaigns","studio","segments","campaign-analytics","feedback","sentiment","tickets","chatbot","experience"];
  for(const [i,module] of routes.entries()){
    await open(module);
    assert.equal(await evaluate('document.querySelectorAll("nav a").length'),15);
    await shot(String(i+1).padStart(2,"0")+"-"+module);
  }
  await open("dashboard");
  await shot("25-audit","#audit");
  await send("Emulation.setDeviceMetricsOverride",{width:390,height:844,deviceScaleFactor:1,mobile:true});
  await open("crm");
  assert.ok(await evaluate("document.documentElement.scrollWidth <= 390"));
  await shot("26-mobile");
  const summary=await (await fetch(base+"/api/integrations/sales")).json();
  assert.equal(summary.account_count,13);
  assert.equal(summary.opportunity_count,13);
  await writeFile(join(output,"verified-workflows.json"),JSON.stringify({account,lead,opportunity,campaign,feedback,ticket,summary},null,2));
  console.log("PASS 15 modules, sales conversion and pipeline, real Ollama draft and review, sentiment to resolved ticket, cited answer and specialist escalation, mobile width.");
} finally {
  socket?.close();
  child.kill();
}
