const assert=require("node:assert/strict");
const {chromium}=require("playwright");
(async()=>{
 const base=process.env.SCIQ_BROWSER_URL;
 assert.ok(base && process.env.SCIQ_DISPOSABLE_DB==="1");
 const browser=await chromium.launch({executablePath:process.env.SCIQ_CHROMIUM,headless:true});
 try{
  const page=await browser.newPage({viewport:{width:1440,height:960}});
  await page.goto(base);
  await page.getByRole("button",{name:"Shipments",exact:true}).click();
  const row410=page.locator("article").filter({hasText:"SHP-410"});
  const row411=page.locator("article").filter({hasText:"SHP-411"});
  await row410.getByText(/Overdue by 1 day, 20 hours/).waitFor();
  await row411.getByText(/Time remaining: 4 hours/).waitFor();
  await page.getByText(/Delivered early by 1 hour, 34 minutes/).waitFor();
  const endpoint=base+"/api/shipments/SHP-411/events";
  for(const [at,status] of [["2026-09-30T15:00:00",409],["2026-10-01T16:00:00Z",422]]){
   assert.equal((await page.request.post(endpoint,{data:{status:"delivered",detail:"Synthetic test",at}})).status(),status);
  }
  await row411.getByLabel("Shipment milestone").selectOption("delivered");
  await row411.getByLabel("Simulated event date and time").fill("2026-10-01T17:30");
  await row411.getByLabel("Milestone note").fill("Synthetic proof of delivery");
  await row411.getByRole("button",{name:"Add event"}).click();
  await row411.getByText(/Delivered late by 1 hour, 30 minutes/).waitFor();
  assert.equal(await row411.getByRole("listitem").count(),3);
  assert.equal((await page.request.post(endpoint,{data:{status:"exception",detail:"Synthetic test",at:"2026-10-01T18:00:00"}})).status(),409);
  await page.reload();
  await page.getByRole("button",{name:"Shipments",exact:true}).click();
  await row411.getByText(/Delivered late by 1 hour, 30 minutes/).waitFor();
  const output=process.env.SCIQ_OPERATIONS_SCREENSHOTS;
  if(output) await row411.screenshot({path:require("node:path").join(output,"logistics-manager-guide.png")});
  await page.setViewportSize({width:390,height:844});
  assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  console.log("Passed shipment clock arithmetic, event validation, persistence, closure and mobile.");
 }finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
