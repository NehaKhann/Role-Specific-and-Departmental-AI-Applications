const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const { chromium } = require("playwright");
const origin = process.env.FG_FRONTEND || "http://127.0.0.1:3104";
const pages = {
  overview:"Command centre",invoices:"Invoice processing",approval:"Approval queue",expenses:"Expenses",
  contracts:"Contract reader",risks:"Risk register",forecast:"Financial forecast",budgets:"Budgets",
  compliance:"Compliance",anomalies:"Anomaly detection",audit:"Audit trail",assistant:"Finance assistant"
};

(async()=>{
  await fs.mkdir("documentation/screenshots",{recursive:true});
  const browser=await chromium.launch({headless:true,executablePath:process.env.FG_CHROMIUM});
  try {
    const page=await browser.newPage({viewport:{width:1440,height:970},deviceScaleFactor:1});
    const errors=[];
    page.on("pageerror",e=>errors.push(e.message));
    const evidence={modules:[],mobile:[],checks:[]};
    async function visit(key){
      await page.goto(origin+"/#"+key);
      await page.getByRole("heading",{name:pages[key],exact:true}).waitFor();
      await page.locator("main .surface").first().waitFor();
    }
    await visit("invoices");
    let rows=await page.locator("tbody button").count();
    if(!rows){
      await page.locator('input[type="file"]').setInputFiles("samples/meridian-invoice.pdf");
      await page.getByRole("button",{name:"Upload and extract"}).click();
      await page.getByRole("heading",{name:/Extracted invoice/}).waitFor();
      evidence.checks.push("Uploaded the sample digital invoice through the browser.");
    }
    assert.equal(await page.locator('input[name="total"]').inputValue(),"118800");
    await page.screenshot({path:"documentation/screenshots/invoice-extraction.png"});
    await visit("approval");
    if(await page.locator('form[data-entity="invoices"]').count()){
      await page.getByLabel("Reason",{exact:true}).fill("Browser review verified the matched order.");
      await page.getByRole("button",{name:"Record decision"}).click();
      await page.getByText("Approved",{exact:true}).first().waitFor();
      evidence.checks.push("Approved the matched invoice through the browser.");
    }
    await visit("expenses");
    if(!await page.locator("tbody button").count()){
      await page.getByLabel("Description",{exact:true}).fill("Office supplies for synthetic branch");
      await page.getByLabel("Amount in cents").fill("4500");
      await page.getByRole("button",{name:"Save expense"}).click();
      await page.getByText("Office supplies for synthetic branch",{exact:true}).waitFor();
      evidence.checks.push("Stored a pending expense and triggered its attachment policy.");
    }
    await visit("contracts");
    if(!await page.locator("tbody button").count()){
      await page.locator('input[type="file"]').setInputFiles("samples/supplier-agreement.pdf");
      await page.getByRole("button",{name:"Upload and extract"}).click();
      await page.getByRole("heading",{name:"Numbered source passages"}).waitFor();
      evidence.checks.push("Uploaded a supplier agreement and inspected numbered passages.");
    }
    await visit("risks");
    await page.getByText("Unlimited liability",{exact:true}).first().waitFor();
    await visit("forecast");
    await page.getByLabel("Months",{exact:true}).fill("3");
    await page.getByRole("button",{name:"Calculate"}).click();
    await page.getByRole("heading",{name:"Future estimates"}).waitFor();
    assert.equal(await page.locator("table").first().locator("tbody tr").count(),3);
    evidence.checks.push("Changed the forecast horizon from four to three months.");
    for(const key of Object.keys(pages)){
      await visit(key);
      if(key==="contracts"){
        await page.getByRole("button",{name:"Request cited AI observation"}).click();
        await page.locator("#answer h3").waitFor({timeout:90000});
        evidence.checks.push("The browser showed the contract analysis response and its source status.");
      }
      if(key==="assistant"){
        await page.getByLabel("Question",{exact:true}).fill("What is the mass of Neptune?");
        await page.getByRole("button",{name:"Retrieve and answer"}).click();
        await page.getByText("No relevant records were found for that question.").waitFor();
        evidence.checks.push("Unsupported assistant question abstained in the browser.");
        await page.getByLabel("Question",{exact:true}).fill("What does policy P01 say about invoice approval?");
        await page.getByRole("button",{name:"Retrieve and answer"}).click();
        await page.locator("#answer .clause").getByText("P01",{exact:true}).waitFor({timeout:90000});
        evidence.checks.push("The browser displayed the P01 source for a supported question.");
      }
      await page.screenshot({path:"documentation/screenshots/"+key+".png"});
      evidence.modules.push(key);
    }
    await page.setViewportSize({width:390,height:844});
    for(const key of Object.keys(pages)){
      await visit(key);
      const width=await page.evaluate(()=>document.documentElement.scrollWidth);
      assert.ok(width<=390,`Horizontal page overflow on ${key}: ${width}`);
      evidence.mobile.push(key);
    }
    assert.deepEqual(errors,[]);
    await fs.writeFile("documentation/BROWSER_EVIDENCE.json",JSON.stringify(evidence,null,2));
    console.log("Chromium verified 12 modules, 12 narrow layouts and connected interactions.");
  } finally{await browser.close();}
})().catch(error=>{console.error(error);process.exitCode=1;});
