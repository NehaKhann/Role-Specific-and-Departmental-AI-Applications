// Run against a disposable synthetic database with two local application servers.
const assert = require("node:assert/strict");
const fs = require("node:fs/promises");
const path = require("node:path");
const { chromium } = require("playwright");

const base = process.env.SCIQ_BROWSER_URL ?? "http://127.0.0.1:3100";
const output = path.resolve(__dirname, "../../documentation/screenshots");

async function main() {
  await fs.mkdir(output, { recursive: true });
  const browser = await chromium.launch({
    executablePath: process.env.SCIQ_CHROMIUM,
    headless: true,
    args: ["--no-sandbox"],
  });
  const page = await browser.newPage({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on("pageerror", error => errors.push(error.message));
  try {
    await page.goto(base, { waitUntil: "domcontentloaded" });
    const smoke = [
      ["Overview", "Stock risks", "dashboard"],
      ["Forecasting", "Historical Forecasting Accuracy", "forecasting"],
      ["Inventory", "Inventory records", "inventory"],
      ["Reorder approvals", "Simulated approvals", "approvals"],
      ["Warehouse", "Zone performance", "warehouse"],
      ["Route planning", "Baseline and solver route", "routing"],
      ["Maintenance", "Historical Model Performance — Synthetic Testing", "maintenance"],
      ["Suppliers", "Supplier comparison", "suppliers"],
      ["Shipments", "Simulated shipment timelines", "shipments"],
      ["Assistant", "Ask about operations", "assistant"],
    ];
    for (const [label, heading, name] of smoke) {
      await page.getByRole("button", { name: label, exact: true }).click();
      await page.getByRole("heading", { name: heading, exact: true }).waitFor({ timeout: 60000 });
      await page.getByText("Loading records…", { exact: true }).first().waitFor({ state: "hidden", timeout: 60000 });
      assert.deepEqual(await page.locator('.notice.error[role="alert"]').allTextContents(), [], name);
      if (name === "forecasting") {
        await page.getByText("Lowest historical MAE").waitFor();
        await page.getByLabel("Display from").fill("2099-01-01");
        await page.getByText("No historical records in this display range.").waitFor();
        await page.getByLabel("Display from").fill("");
        await page.locator("section.panel").filter({
          has: page.getByRole("heading", {name: "Historical Forecasting Accuracy", exact: true}),
        }).screenshot({path: path.resolve(output, "../../presentation/evidence/forecasting.png")});
      }
      if (name === "routing") {
        await page.getByRole("button", { name: "Compare fleet alternatives" }).click();
        await page.getByText("Demand exceeds available capacity.", { exact: true }).waitFor();
        await page.getByLabel("Review a feasible plan").selectOption("Replace APP-01 with APP-03");
        await page.getByRole("button", { name: "Save simulated selection" }).click();
        await page.getByText("Latest simulated selection:", { exact: true }).waitFor();
        await page.getByRole("button", {name: "Add delivery order", exact: true}).click();
        await page.getByLabel("ORDER-1 location").fill("Temporary customer");
        await page.getByLabel("ORDER-1 include").uncheck();
        await page.getByRole("button", {name: "Compare fleet alternatives"}).click();
        await page.getByText("Fleet alternatives calculated.", {exact:true}).waitFor();
        const recreated = await page.request.get(base + "/api/fleet-plans/inputs");
        assert.equal((await recreated.json()).orders.at(-1).selected, false);
        const fleetPanel = page.locator("section").filter({
          has: page.getByRole("heading", { name: "Fleet recovery planner", exact: true }),
        });
        await fleetPanel.getByRole("table").filter({has: page.getByRole("columnheader", {name: "Unassigned crates"})})
          .screenshot({ path: path.resolve(output, "../../presentation/evidence/fleet-planner.png") });
      }
      if (name === "maintenance") {
        await page.getByLabel("Simulated scenario").selectOption("Multiple abnormalities");
        await page.getByRole("button", { name: "Start monitoring" }).click();
        await page.getByRole("heading", { name: /Alert .*open/ }).waitFor();
        await page.getByRole("button", { name: "Stop monitoring" }).click();
        await page.getByLabel("Inspection findings").fill("Synthetic conveyor inspected.");
        await page.getByRole("button", {name: "Save alert review"}).click();
        await page.getByRole("heading", { name: /Alert .*acknowledged/ }).waitFor();
        await page.locator("section.panel").filter({
          has: page.getByRole("heading", { name: "Live equipment monitoring", exact: true }),
        }).screenshot({path: path.resolve(output, "../../presentation/evidence/maintenance.png")});
      }
      if (name === "assistant") {
        await page.getByRole("button", { name: "Ask", exact: true }).click();
        if (process.env.SCIQ_BROWSER_LIVE_OLLAMA === "1") {
          const live = page.getByRole("heading", { name: "Live model response", exact: true });
          await live.waitFor({ timeout: 45000 });
          await live.locator("..").screenshot({path: path.resolve(output, "../../presentation/evidence/assistant.png")});
        } else {
          await page.getByText("Read-only facts retrieved directly", { exact: false }).waitFor();
        }
      }
      if (name === "dashboard" || name === "forecasting" || name === "routing"
          || name === "maintenance" || name === "assistant") {
        await page.screenshot({ path: path.join(output, name + ".png"), fullPage: true });
      }
      console.log("PASS browser module: " + label);
    }
    await page.getByRole("button", { name: "Inventory", exact: true }).click();
    const input = page.getByRole("spinbutton", { name: "On hand for GLV-101" });
    await input.fill("220");
    await input.locator("..").getByRole("button", { name: "Save", exact: true }).click();
    await page.getByRole("row").filter({ hasText: "GLV-101" }).getByText("Stable", { exact: true }).waitFor();
    await input.fill("120");
    await input.locator("..").getByRole("button", { name: "Save", exact: true }).click();
    await page.getByRole("row").filter({ hasText: "GLV-101" }).getByText("Shortage", { exact: true }).waitFor();
    await page.getByRole("button", { name: "Reorder approvals", exact: true }).click();
    const draft = page.getByRole("row").filter({ hasText: "Industrial Safety Gloves" });
    await draft.getByRole("button", { name: "Create proposal" }).click();
    const review = page.getByRole("row").filter({ hasText: "Industrial Safety Gloves" })
      .filter({ has: page.getByLabel("Reason", { exact: true }) });
    await review.getByLabel("Reason").fill("Verified for browser smoke test");
    await review.getByRole("button", { name: "Record decision" }).click();
    await page.getByText("approved", { exact: true }).first().waitFor();
    await page.screenshot({ path: path.join(output, "approvals.png"), fullPage: true });
    await page.setViewportSize({ width: 390, height: 844 });
    await page.getByRole("button", { name: "Overview", exact: true }).click();
    await page.getByRole("heading", { name: "Stock risks", exact: true }).waitFor();
    assert.equal(await page.evaluate(() => document.documentElement.scrollWidth), 390);
    await page.screenshot({ path: path.join(output, "dashboard-mobile.png"), fullPage: true });
    assert.deepEqual(errors, []);
    console.log("PASS stock edit, simulated approval, and mobile horizontal bounds");
  } finally {
    await browser.close();
  }
}

main().catch(error => {
  console.error(error);
  process.exitCode = 1;
});
