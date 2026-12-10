// Verify the running hub in an installed Chromium browser. Uses Node 22+.
import assert from "node:assert/strict";
import {spawn} from "node:child_process";
import {mkdir, mkdtemp, writeFile} from "node:fs/promises";
import {tmpdir} from "node:os";
import {join} from "node:path";

const [browser, output] = process.argv.slice(2);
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
  await send("Emulation.setDeviceMetricsOverride",{width:1440,height:1080,deviceScaleFactor:1,mobile:false});
  await send("Page.navigate",{url:"http://127.0.0.1:3105/"});
  await wait('document.querySelector("#case-form") && document.querySelector(".metric")');
  const click = selector => evaluate(`document.querySelector(${JSON.stringify(selector)}).click()`);
  const screenshot = async name => {
    const image = await send("Page.captureScreenshot",{format:"png"});
    await writeFile(join(output,name + ".png"),Buffer.from(image.data,"base64"));
  };
  if (process.argv.includes("--capture-existing")) {
    await evaluate('Array.from(document.querySelectorAll("#case-list button")).find(b => b.textContent.startsWith("E360-002")).click()');
    await wait('document.querySelector("#title").textContent.includes("BLOCKED")');
    await evaluate('document.querySelector("#title").scrollIntoView()');
    await screenshot("browser-live-case");
    await evaluate('document.querySelector("#evidence").scrollIntoView()');
    await screenshot("browser-integration-evidence");
    console.log("PASS Chromium: persisted live case and evidence visible.");
  } else {
  await click("#cases summary");
  await click("#case-form button");
  await wait('document.querySelector("#title").textContent.includes("DRAFT")');
  await click("#assess");
  await wait('document.querySelector("#title").textContent.includes("NEEDS REVIEW")');
  await evaluate('document.querySelector("#gates").scrollIntoView()');
  await screenshot("browser-readiness");
  await evaluate(`for (const [id, actor, reason] of [
      ["review","Demo legal reviewer","Synthetic terms checked"],
      ["decision","Demo operations manager","All current checks passed"]
    ]) {
      const form = document.getElementById(id);
      form.elements.actor.value = actor;
      form.elements.reason.value = reason;
    }`);
  await click("#review button");
  await wait('document.querySelector("#title").textContent.includes("READY FOR APPROVAL")');
  await click("#decision button");
  await wait('document.querySelector("#title").textContent.includes("APPROVED SIMULATED")');
  await evaluate('document.querySelector("#audit").scrollIntoView({block:"end"})');
  await screenshot("browser-approval-audit");
  await evaluate("scrollTo(0,0)");
  await screenshot("browser-command-centre");
  await send("Emulation.setDeviceMetricsOverride",{width:390,height:844,deviceScaleFactor:1,mobile:true});
  assert.ok(await evaluate("document.documentElement.scrollWidth <= innerWidth"));
  console.log("PASS Chromium: created fixture, assessed, recorded human review, approved, audited, responsive width.");
  }
} finally {
  socket?.close();
  child.kill();
}
