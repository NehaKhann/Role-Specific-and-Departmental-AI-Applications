// Use the local application and a fresh disposable synthetic database.
const assert = require('node:assert/strict');
const fs = require('node:fs/promises');
const path = require('node:path');
const { chromium } = require('playwright');

const root = path.resolve(__dirname, '../..');
const imageFolder = path.join(root, 'presentation', 'evidence');
const captureList = [
  ['Overview', 'Stock risks', 'dashboard', 'header.heading'],
  ['Forecasting', 'Actual and predicted demand', 'forecasting'],
  ['Inventory', 'Inventory records', 'inventory'],
  ['Reorder approvals', 'Simulated approvals', 'approvals'],
  ['Warehouse', 'Zone performance', 'warehouse'],
  ['Route planning', 'Baseline and solver route', 'routing'],
  ['Maintenance', 'Equipment monitoring', 'maintenance'],
  ['Suppliers', 'Supplier comparison', 'suppliers'],
  ['Shipments', 'Simulated shipment timelines', 'shipments'],
  ['Assistant', 'Application data', 'assistant'],
];

async function main() {
  await fs.mkdir(imageFolder, { recursive: true });
  const browser = await chromium.launch({ executablePath: process.env.SCIQ_CHROMIUM,
    args: ['--no-sandbox'] });
  try {
    const page = await browser.newPage({ viewport: { width: 1260, height: 900 }, deviceScaleFactor: 1 });
    const url = process.env.SCIQ_BROWSER_URL ?? 'http://127.0.0.1:3100';
    await page.goto(url);
    const json = async (service, body) => {
      const response = body ? await page.request.post(url + '/api' + service, { data: body }) :
        await page.request.get(url + '/api' + service);
      assert.ok(response.ok(), service + ' returned ' + response.status());
      return response.json();
    };
    const paths = { forecast: '/forecast/GLV-101', inventory: '/inventory?search=GLV-101',
      routes: '/routes', maintenance: '/maintenance', supplier: '/suppliers', warehouse: '/warehouse',
      shipments: '/shipments' };
    const evidence = {};
    for (const [key, endpoint] of Object.entries(paths)) {
      evidence[key] = await json(endpoint);
    }
    evidence.maintenance = evidence.maintenance.map(({ asset, risk, test }) => ({ asset, risk, test }));
    delete evidence.forecast.history;
    evidence.inventory = evidence.inventory[0];
    if ((await json('/proposals')).items.length) throw new Error('Capture requires an unused disposable database.');
    for (const [module, heading, filename] of captureList) {
      if (filename === 'approvals') {
        const proposal = await json('/proposals', { sku: evidence.inventory.sku, revision: evidence.inventory.revision });
        await json('/proposals/' + proposal.id + '/decision', {
          action: 'approved', reason: 'Reviewed 6.86-day coverage against 8-day lead time',
        });
      }
      await page.getByRole('button', { name: module, exact: true }).click();
      if (filename === 'assistant') await page.getByRole('button', { name: 'Ask', exact: true }).click();
      const anchor = page.getByRole('heading', { name: heading, exact: true });
      await anchor.waitFor({ timeout: 30000 });
      await page.getByText('Loading records…', { exact: true }).first().waitFor({ state: 'hidden' });
      const target = filename === 'dashboard' || filename === 'shipments'
        ? page.locator('main.workspace') : anchor.locator('..');
      await target.screenshot({ path: path.join(imageFolder, filename + '.png'), animations: 'disabled' });
      console.log('Captured ' + module);
    }
    await fs.writeFile(path.join(imageFolder, 'synthetic-results.json'), JSON.stringify(evidence, null, 2) + '\n');
  } finally {
    await browser.close();
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
