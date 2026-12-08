// Run against a disposable, seeded database. The stock count is restored in finally.
const assert = require("node:assert/strict");
const path = require("node:path");
const { chromium } = require("playwright");

const base = process.env.SCIQ_BROWSER_URL;
if (!base || process.env.SCIQ_DISPOSABLE_DB !== "1") {
  throw new Error("Set SCIQ_BROWSER_URL and confirm a disposable database with SCIQ_DISPOSABLE_DB=1.");
}
const inventory = base + "/api/inventory";
const stock = inventory + "/GLV-101";
const findGloves = async page => {
  const response = await page.request.get(inventory + "?search=GLV-101");
  assert.ok(response.ok());
  return (await response.json())[0];
};

async function main() {
  const browser = await chromium.launch({executablePath:process.env.SCIQ_CHROMIUM,headless:true});
  const page = await browser.newPage({viewport:{width:1440,height:950}});
  const initial = await findGloves(page);
  assert.equal(initial.stock,120);
  try {
    await page.goto(base + "/#inventory");
    await page.getByRole("heading",{name:"Inventory records",exact:true}).waitFor();
    await page.getByRole("heading",{name:"How to read the table",exact:true}).waitFor();
    const breakdown = page.locator("details.inventory-calculation").filter({hasText:"GLV-101"});
    await breakdown.locator("summary").click();
    for (const [label, value] of [
      ["On-hand stock",120], ["Incoming stock",initial.inbound], ["Backorders",initial.backorders],
      ["Average daily demand",17.5], ["Lead time",8], ["Safety stock",60],
    ]) {
      assert.match(await breakdown.getByRole("row").filter({hasText:label}).textContent(),new RegExp(String(value)));
    }
    const breakdownText = await breakdown.textContent();
    assert.match(breakdownText,/120.*6\.86 days/);
    assert.match(breakdownText,/17\.5.*8.*60.*200 units/);
    assert.match(breakdownText,/17\.5.*12.*60.*270 units/);
    assert.match(breakdownText,/150 units/);
    const materials = page.locator("section.panel").filter({
      has:page.getByRole("heading",{name:"Inventory risk and management action",exact:true}),
    });
    for (const risk of ["Shortage","Stable","Excess"]) {
      assert.equal(await materials.getByRole("row").filter({hasText:risk}).count(),1);
    }
    const output = process.env.SCIQ_INVENTORY_SCREENSHOTS;
    if(output) await page.screenshot({path:path.join(output,"inventory-explainability.png"),fullPage:true});

    const filters = page.locator(".inventory-explainability .controls");
    await filters.getByRole("combobox").selectOption("Shortage");
    const input = page.getByRole("spinbutton",{name:"On hand for GLV-101",exact:true});
    await input.fill("220");
    await input.locator("..").getByRole("button",{name:"Save",exact:true}).click();
    const comparison = page.locator("section.panel").filter({
      has:page.getByRole("heading",{name:"Stock update comparison",exact:true}),
    });
    await comparison.getByRole("heading").waitFor();
    assert.deepEqual(await comparison.getByRole("row").filter({hasText:"On-hand stock"}).getByRole("cell").allTextContents(),
      ["On-hand stock","120","220"]);
    assert.deepEqual(await comparison.getByRole("row").filter({hasText:"Recommended reorder quantity"}).getByRole("cell").allTextContents(),
      ["Recommended reorder quantity","150","0"]);
    assert.deepEqual(await comparison.getByRole("row").filter({hasText:"Inventory risk"}).getByRole("cell").allTextContents(),
      ["Inventory risk","Shortage","Stable"]);
    await input.waitFor({state:"detached"});
    assert.equal((await findGloves(page)).stock,220);
    if(output) await comparison.screenshot({path:path.join(output,"inventory-stock-comparison.png")});
    await filters.getByRole("combobox").selectOption("all");
    await page.setViewportSize({width:390,height:844});
    await input.waitFor();
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth),true);
    assert.equal(await page.locator(".inventory-record-table .table-scroll").evaluate(el=>el.scrollWidth > el.clientWidth),true);
    console.log("Passed inventory browser checks: stored inputs, calculations, risk guidance, persistence, filtered save comparison and mobile scrolling.");
  } finally {
    const updated = await findGloves(page);
    if(updated.stock === 220) {
      const restored = await page.request.patch(stock,{data:{units:initial.stock,revision:updated.revision}});
      assert.ok(restored.ok());
      assert.equal((await findGloves(page)).stock,initial.stock);
    }
    await browser.close();
  }
}

main().catch(error=>{console.error(error);process.exitCode=1;});
