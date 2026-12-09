// Run against a disposable synthetic database. The test restores the edited demand value.
const assert = require("node:assert/strict");
const path = require("node:path");
const { chromium } = require("playwright");

const base = process.env.SCIQ_BROWSER_URL;
if (!base || process.env.SCIQ_DISPOSABLE_DB !== "1") {
  throw new Error("Set SCIQ_BROWSER_URL and confirm a disposable database with SCIQ_DISPOSABLE_DB=1.");
}
const format = new Intl.NumberFormat("en-US", {maximumFractionDigits:2}).format;
const history = base + "/api/forecast/GLV-101/history";
const forecast = (product, horizon) => base + "/api/forecast/" + product + "?horizon=" + horizon;

async function main() {
  const browser = await chromium.launch({ executablePath: process.env.SCIQ_CHROMIUM, headless: true });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 } });
  const date = "2026-09-30";
  const initial = await (await page.request.get(forecast("GLV-101", 12))).json();
  assert.equal(initial.history.at(-1).units, 17);
  try {
    await page.goto(base + "/#forecasting");
    await page.getByRole("heading", {name:"Future Demand Forecast", exact:true}).waitFor();
    assert.ok(await page.getByText("2026-10-01 to 2026-10-12", {exact:true}).count());
    const accuracy = page.locator("section.panel").filter({
      has:page.getByRole("heading", {name:"Historical Forecasting Accuracy",exact:true}),
    });
    const editor = page.locator("section.panel").filter({
      has:page.getByRole("heading", {name:"Correct Historical Demand",exact:true}),
    });
    assert.deepEqual(await accuracy.getByRole("columnheader").allTextContents(), [
      "Testing Period Start","Testing Period End","Actual Demand","Moving Average Prediction",
      "Baseline Absolute Error","ML Prediction","ML Absolute Error",
    ]);
    await accuracy.getByText("Work through the current MAE calculation", {exact:true}).click();
    await page.getByLabel("Historical record date").fill("2026-09-29");
    assert.match(await editor.locator("output").textContent(), new RegExp(String(initial.history.at(-2).units)));
    await page.getByLabel("Historical record date").fill(date);
    await editor.getByLabel("Corrected actual demand").fill("45");
    await editor.getByRole("button", {name:"Update Demand and Recalculate"}).click();
    await editor.getByRole("heading", {name:/Before and after/}).waitFor();
    const after = await (await page.request.get(forecast("GLV-101", 12))).json();
    assert.equal(after.history.at(-1).units, 45);
    assert.match(await accuracy.getByRole("row").filter({hasText:"2026-09-19"}).textContent(), /246.*41\.57/);
    assert.deepEqual(await accuracy.getByRole("row").filter({hasText:"MAE"}).getByRole("cell").allTextContents(),
      ["MAE","","","","13.61","","16.16"]);
    for (const metric of ["forecast","mae","rmse"]) {
      for (const [key,label] of [["baseline","Historical average"],["ml","Machine learning (ML)"]]) {
        const row = editor.getByRole("row").filter({hasText:label+" · "+(metric==="forecast"?"future forecast":"historical "+metric.toUpperCase())});
        assert.deepEqual((await row.getByRole("cell").allTextContents()).slice(1,3),
          [format(initial[metric][key]),format(after[metric][key])]);
      }
    }
    const invalid = await page.request.patch(history, {data:{day:date,units:-1,revision:after.revision}});
    assert.equal(invalid.status(), 422);
    const output = process.env.SCIQ_FORECAST_SCREENSHOTS;
    if (output) {
      await page.screenshot({path:path.join(output,"forecasting-explainability.png"), fullPage:true});
      await accuracy.screenshot({path:path.join(output,"forecasting-backtest.png")});
    }
    await page.getByLabel("Forecast horizon in days").selectOption("7");
    await page.getByText("2026-10-01 to 2026-10-07", {exact:true}).first().waitFor();
    await Promise.all([
      page.waitForResponse(response=>response.url().includes("/forecast/HLM-204?horizon=7")),
      page.getByRole("combobox").first().selectOption("HLM-204"),
    ]);
    await accuracy.getByRole("row").filter({hasText:"MAE"}).waitFor();
    await page.setViewportSize({width:390,height:844});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth <= innerWidth), true);
    console.log("Passed production browser verification: dates, corrections, MAE, RMSE, persistence, input validation, product/horizon and mobile.");
  } finally {
    const current = await (await page.request.get(forecast("GLV-101", 12))).json();
    if (current.history.at(-1).units === 45) {
      const restored = await page.request.patch(history,{data:{day:date,units:17,revision:current.revision}});
      assert.equal(restored.ok(),true);
      assert.equal((await (await page.request.get(forecast("GLV-101",12))).json()).history.at(-1).units,17);
    }
    await browser.close();
  }
}
main().catch(error=>{ console.error(error); process.exitCode=1; });
