// Use a disposable database. This exercises simulated decisions and equipment only.
const assert=require("node:assert/strict");
const path=require("node:path");
const {chromium}=require("playwright");
const base=process.env.SCIQ_BROWSER_URL;
if(!base||process.env.SCIQ_DISPOSABLE_DB!=="1") throw new Error("Disposable database confirmation required.");

async function main(){
  const browser=await chromium.launch({executablePath:process.env.SCIQ_CHROMIUM,headless:true});
  try {
    const page=await browser.newPage({viewport:{width:1440,height:960}});
    await page.goto(base);
    const select=name=>page.getByRole("button",{name,exact:true}).click();
    const api=async (endpoint,options)=>page.request.fetch(base+"/api"+endpoint, options);
    const json=async endpoint=>(await api(endpoint)).json();
    const save=async (heading,name)=>{
      const output=process.env.SCIQ_OPERATIONS_SCREENSHOTS;
      if(output) await page.locator("section.panel").filter({
        has:page.getByRole("heading",{name:heading,exact:true}),
      }).screenshot({path:path.join(output,name+".png")});
    };

    await select("Forecasting");
    await page.getByRole("heading",{name:"Future Demand Forecast",exact:true}).waitFor();
    await save("Future Demand Forecast","forecasting-manager-guide");
    for(const width of [1440,900,390]){
      await page.setViewportSize({width,height:960});
      assert.ok(await page.locator(".metric").evaluateAll(cards=>cards.every(card=>card.scrollWidth<=card.clientWidth)));
      assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
    }
    await page.setViewportSize({width:1440,height:960});

    await select("Reorder approvals");
    await page.getByRole("button",{name:"Create proposal",exact:true}).first().click();
    const pending=page.getByRole("row").filter({has:page.getByRole("button",{name:"Record decision",exact:true})});
    await pending.getByRole("combobox").selectOption("rejected");
    await pending.getByLabel("Reason").fill("Synthetic budget review");
    await pending.getByRole("button",{name:"Record decision"}).click();
    await page.getByRole("cell",{name:"rejected",exact:true}).first().waitFor();
    const rejected=(await json("/proposals")).items.find(row=>row.status==="rejected");
    assert.ok(rejected);
    assert.equal((await api("/proposals/"+rejected.id+"/decision",{method:"POST",data:{action:"approved",reason:"Repeated"}})).status(),409);
    await save("Policy recommendations","reorders-manager-guide");

    await select("Warehouse");
    await page.getByRole("heading",{name:"Storage and picking comparisons"}).waitFor();
    const before=(await json("/warehouse")).find(row=>row.name==="A");
    const gloves=(await json("/inventory?search=GLV-101"))[0];
    assert.ok((await api("/inventory/GLV-101",{method:"PATCH",data:{units:gloves.stock+before.capacity,revision:gloves.revision}})).ok());
    await select("Overview"); await select("Warehouse");
    await page.getByText(/units above capacity/).first().waitFor();
    await save("Storage and picking comparisons","warehouse-manager-guide");

    await select("Route planning");
    await page.getByRole("heading",{name:"Baseline sequence",exact:true}).waitFor();
    await save("Baseline and solver route","routing-manager-guide");
    for(const [capacity,shift] of [[1,120],[10,40]]){
      await page.getByLabel("Vehicle capacity in crates").fill(String(capacity));
      await page.getByLabel("Shift limit in minutes").fill(String(shift));
      await page.getByRole("button",{name:"Calculate routes"}).click();
      await page.getByText(/No route found within/).waitFor();
      assert.equal((await json(`/routes?capacity=${capacity}&shift_minutes=${shift}`)).status,"no_solution");
    }
    await page.getByRole("button",{name:"Compare fleet alternatives"}).click();
    await page.getByText(/Assigned capacity shortage/).waitFor();
    await page.getByLabel("Review a feasible plan").selectOption("Replace APP-01 with APP-03");
    await page.getByRole("button",{name:"Save simulated selection"}).click();
    await page.getByText("Latest simulated selection:",{exact:true}).waitFor();
    const plan=(await json("/fleet-plans/selection")).plan;
    assert.equal(plan.unassigned_demand,0);
    assert.ok(plan.trips.every(trip=>trip.vehicle!=="APP-04"));

    await select("Maintenance");
    await save("Historical Model Performance — Synthetic Testing","maintenance-model-performance");
    await page.getByLabel("Equipment ID").fill("CV-TEST");
    await page.getByLabel("Equipment name").fill("Synthetic test conveyor");
    await page.getByRole("button",{name:"Save equipment"}).click();
    await page.getByLabel("Monitored equipment").selectOption("CV-TEST");
    for(const scenario of ["Normal","Multiple abnormalities","Multiple abnormalities"]){
      await page.getByLabel("Simulated scenario").selectOption(scenario);
      await Promise.all([
        page.waitForResponse(r=>r.url().endsWith("/CV-TEST/readings")&&r.request().method()==="POST"&&r.status()===201),
        page.getByRole("button",{name:"Start monitoring"}).click(),
      ]);
      await page.getByRole("button",{name:"Stop monitoring"}).click();
    }
    const snapshot=await json("/monitoring");
    assert.ok(snapshot.readings.some(row=>row.asset==="CV-TEST"&&!row.abnormal));
    assert.ok(snapshot.readings.some(row=>row.asset==="CV-TEST"&&row.abnormal));
    assert.equal(snapshot.alerts.filter(row=>row.asset==="CV-TEST").length,1);
    for(const status of ["acknowledged","investigating","resolved"]){
      await page.getByLabel("Inspection findings").fill("Synthetic inspection notes");
      await page.getByLabel("Update alert").selectOption(status);
      await page.getByRole("button",{name:"Save alert review"}).click();
      await page.getByRole("heading",{name:new RegExp("Alert .*"+status)}).waitFor();
    }
    assert.ok((await json("/monitoring")).alerts.some(row=>row.asset==="CV-TEST"&&row.status==="resolved"));
    await save("Live equipment monitoring","maintenance-live-guide");
    console.log("Passed operations walkthrough: responsive forecasting, rejection and duplicate guard, warehouse overcapacity, routes, fleet save, sensor registration, monitoring and alert lifecycle.");
  } finally {await browser.close();}
}
main().catch(error=>{console.error(error);process.exitCode=1;});
