// Verify the running hub in an installed Chromium browser. Uses Node 22+.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {mkdir, mkdtemp, writeFile} from "node:fs/promises";
import {tmpdir} from "node:os";
import {join} from "node:path";

const [browser, output, base = "http://127.0.0.1:3115"] = process.argv.slice(2);
const directory = await mkdtemp(join(tmpdir(), "enterprise360-browser-"));
const child = spawn(browser, ["--headless=new", "--disable-gpu", "--no-first-run",
  "--remote-debugging-port=9335", "--user-data-dir=" + directory, "about:blank"], {stdio:"ignore"});
const sleep = ms => new Promise(resolve => setTimeout(resolve, ms));
let socket;
try {
  let targets;
  for (let i = 0; i < 30 && !targets; i++) {
    try { targets = await (await fetch("http://127.0.0.1:9335/json/list")).json(); }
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
    for (let i = 0; i < 60; i++) {
      if (await evaluate(expression)) return;
      await sleep(250);
    }
    throw Error("UI assertion timed out: " + expression);
  }
  await mkdir(output,{recursive:true});
  await send("Emulation.setDeviceMetricsOverride",{width:1440,height:1050,deviceScaleFactor:1,mobile:false});
  await send("Page.navigate",{url:base+"/"});
  const visible = id => 'document.getElementById('+JSON.stringify(id)+')?.hidden === false';
  const txt = (id,text) => 'document.getElementById('+JSON.stringify(id)+')?.textContent.includes('+JSON.stringify(text)+')';
  await wait(visible("home"));
  const click = selector => evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
  async function page(id) {
    await click('#navigation a[href="#'+id+'"]');
    await wait(visible(id));
  }
  async function fill(form,values) {
    await evaluate(`for (const [key,value] of Object.entries(${JSON.stringify(values)}))
      document.querySelector(${JSON.stringify(form)}).elements[key].value=value`);
  }
  const screenshot = async (name,selector) => {
    if (selector) await evaluate(`document.querySelector(${JSON.stringify(selector)}).scrollIntoView()`);
    else await evaluate("scrollTo(0,0)");
    const image = await send("Page.captureScreenshot",{format:"png"});
    await writeFile(join(output,name + ".png"),Buffer.from(image.data,"base64"));
  };
  await screenshot("01-home");
  await page("command"); await screenshot("02-command-centre");
  await page("departments"); await click("#probe");
  await wait(txt("services","Reachable")); await page("guide");
  await page("cases"); await page("assistant"); await page("approvals");
  await page("workflow"); await page("audit"); await page("create");
  await page("scenarios");
  assert.equal(await evaluate('document.querySelectorAll("#scenario-list article").length'),7);
  await screenshot("03-scenarios");
  await click('[data-scenario="approval"]'); await wait(visible("create"));
  await screenshot("04-fixture-order");
  await fill("#case-form",{quantity:0}); await click("#save");
  assert.equal(await evaluate('document.querySelector("#case-form").checkValidity()'),false);
  await fill("#case-form",{quantity:100}); await click("#save");
  await wait(visible("workflow")); await wait(txt("title","Draft"));
  await screenshot("05-fixture-saved");
  await click("#assess"); await wait(txt("gates","Staffing"));
  await wait(txt("next-detail","Staffing"));
  await screenshot("06-fixture-missing-staff","#gates");
  await click("#edit"); await wait(visible("create"));
  await fill("#case-form",{available_staff:4}); await screenshot("07-fixture-staff-confirmed");
  await click("#save"); await wait(visible("workflow")); await click("#assess");
  await wait(txt("gates","4 available"));
  await page("assistant"); await click("#summarise");
  await wait(txt("assistant-result","Ollama")); await screenshot("08-fixture-ai");
  await page("approvals"); await fill("#review",{actor:"Demo contract reviewer",reason:"Synthetic contract and compliance checked."});
  await screenshot("09-fixture-contract-review"); await click("#review button");
  await wait(txt("message","Contract review recorded"));
  await fill("#decision",{actor:"Demo operations manager",outcome:"APPROVED_SIMULATED",reason:"All current readiness checks passed."});
  await screenshot("10-fixture-management-approval"); await click("#decision button");
  await wait(visible("audit")); await wait(txt("report","Approved (simulation)")); await screenshot("11-fixture-report");
  await screenshot("12-fixture-audit","#audit-list");
  const approvedCase = await evaluate('document.querySelector("#case-info").textContent');
  await send("Page.reload");
  await wait(txt("report","Approved (simulation)"));
  await wait(txt("case-info",approvedCase));
  await page("workflow");
  assert.equal(await evaluate('document.querySelector("#assess").disabled'), true);
  await page("home"); await page("scenarios");
  await click('[data-scenario="order"]'); await wait(visible("create")); await screenshot("13-live-order");
  await click("#save"); await wait(visible("workflow")); await click("#assess");
  await wait(txt("title","Blocked")); await wait(txt("gates","12.00 available"));
  assert.equal(await evaluate('document.querySelectorAll("#evidence .live").length'),4);
  await screenshot("14-live-evidence","#evidence");
  await screenshot("15-live-readiness","#gates");
  await page("assistant"); await click("#summarise"); await wait(txt("assistant-result","Ollama"));
  await screenshot("16-live-ai");
  await page("approvals"); await fill("#review",{actor:"Demo legal reviewer",reason:"Synthetic contract reviewed; financial gates remain open."});
  await click("#review button"); await wait(txt("message","Contract review recorded"));
  assert.equal(await evaluate('document.querySelector("#decision select").options[0].disabled'),true);
  await screenshot("17-live-blocked-approval");
  await page("workflow"); await click("#assess"); await wait(txt("case-info","Revision 3"));
  await page("approvals"); await fill("#decision",{actor:"Demo operations manager",outcome:"REJECTED",reason:"Budget shortfall and no confirmed staff."});
  await click("#decision button"); await wait(visible("audit")); await wait(txt("report","Rejected"));
  await screenshot("18-live-rejection-report"); await screenshot("19-live-audit","#audit-list");
  await page("scenarios"); await click('[data-scenario="outage"]'); await wait(visible("create"));
  await click("#save"); await wait(visible("workflow")); await click("#simulate-outage");
  await wait(txt("evidence","Simulated inventory outage")); await screenshot("20-practice-outage","#evidence");
  await page("home");
  await send("Emulation.setDeviceMetricsOverride",{width:390,height:844,deviceScaleFactor:1,mobile:true});
  assert.ok(await evaluate("document.documentElement.scrollWidth <= innerWidth"));
  await screenshot("21-mobile-home");
  console.log("PASS Chrome: 11 destinations, 7 scenarios, validation, assisted approval, 4 live feeds, blocked approval, rejection, practice outage and responsive width.");

} finally {
  socket?.close();
  child.kill();
}
