const assert = require('node:assert/strict');
const { readFileSync, writeFileSync } = require('node:fs');
const path = require('node:path');

const workflow = JSON.parse(readFileSync(path.join(__dirname, 'inventory-replenishment.workflow.json'), 'utf8'));
const nodes = Object.fromEntries(workflow.nodes.map(node => [node.name, node]));
const expectedReportFields = ['totalProducts', 'lowStockProducts', 'healthyProducts', 'totalOrderQuantity'];
const values = items => items.map(item => item.json);
const input = items => ({ all: () => items, first: () => items[0] });

function code(name, items = [], preceding = {}) {
  return new Function('$input', '$', '$execution', nodes[name].parameters.jsCode)(
    input(items), key => input(preceding[key]), { id: 'NODE-TEST' },
  );
}
function check(name, row) {
  const expression = nodes[name].parameters.conditions.conditions[0].leftValue;
  return new Function('$json', 'return (' + expression.slice(3, -2) + ');')(row);
}
function report(edit = row => row) {
  let data = code('Inventory Data').map(item => ({ json: edit(item.json) }));
  data = code('Dynamic Inventory Calculation', data);
  const isRisk = item => check('Stock Risk Detection', item.json);
  const low = code('Replenishment Recommendations', data.filter(isRisk));
  const healthy = code('Healthy Stock', data.filter(item => !isRisk(item)));
  assert.ok(low.length && healthy.length, 'Each merge input receives its own marker.');
  return code('Management Summary', [...low, ...healthy]);
}
function prepare(response, summary) {
  return code('Prepare Approval Report', [{ json: response }], { 'Management Summary': summary });
}
function result(form, prepared) {
  const output = check('Approval Decision', form) ? 0 : 1;
  const route = workflow.connections['Approval Decision'].main[output][0].node;
  const decision = code(route, [{ json: form }], { 'Prepare Approval Report': prepared });
  return code('Final Execution Report', decision)[0].json;
}

async function main() {
  const summary = report();
  const truth = summary[0].json;
  assert.deepEqual(expectedReportFields.map(key => truth[key]), [5, 3, 2, 435]);
  assert.deepEqual(truth.recommendations.map(row => row.orderQuantity), [160, 155, 120]);
  assert.equal(check('Any Reorder Required?', truth), true);
  const changed = report(row => row.sku === 'SKU-001' ? { ...row, dailyDemand: 25 } : row)[0].json;
  const glove = changed.recommendations.find(row => row.sku === 'SKU-001');
  assert.deepEqual([glove.reorderPoint, glove.targetStock, glove.daysOfStockRemaining, glove.orderQuantity], [215, 340, 4.8, 220]);
  assert.equal(changed.totalOrderQuantity, 495);
  const healthy = report(row => ({ ...row, stock: 1000 }))[0].json;
  assert.equal(check('Any Reorder Required?', healthy), false);
  const noReorder = code('Final Execution Report', code('Record No Reorder Needed', [{json:healthy}]))[0].json;
  assert.equal(noReorder.finalExecutionStatus, 'NO_REORDER');
  assert.equal(noReorder.simulatedPurchaseOrder, null);
  assert.equal(report(row=>({...row, stock:0}))[0].json.lowStockProducts, 5);
  assert.equal(report(row=>({...row, dailyDemand:0, stock:0}))[0].json.inventory[0].daysOfStockRemaining, null);
  assert.throws(()=>report(row=>({...row, dailyDemand:-1})), /Invalid/);
  const fallback = prepare({ error: 'timeout (test fixture)' }, summary);
  assert.equal(fallback[0].json.aiStatus, 'DETERMINISTIC_FALLBACK');
  const forged = prepare({ model: 'qwen2.5:3b', response: JSON.stringify({
    ...truth, orders: [{ sku: 'SKU-001', quantity: 999 }], urgentSkus: [],
  }) }, summary);
  assert.equal(forged[0].json.aiStatus, 'DETERMINISTIC_FALLBACK');
  const approved = result({ Decision:'Approve', 'Manager Name':'Demo Manager', Comments:'Fictional review' }, fallback);
  assert.equal(approved.finalExecutionStatus, 'APPROVED_SIMULATED');
  assert.equal(approved.simulatedPurchaseOrder.totalQuantity, 435);
  assert.equal(approved.comments, 'Fictional review');
  assert.equal(approved.externalOrderSent, false);
  const rejected = result({ Decision:'Reject', 'Manager Name':'Demo Manager' }, fallback);
  assert.equal(rejected.finalExecutionStatus, 'REJECTED');
  assert.equal(rejected.simulatedPurchaseOrder, null);
  assert.equal(result({}, fallback).finalExecutionStatus, 'EXPIRED_OR_INVALID');
  assert.equal(result({ Decision:'Approve' }, fallback).finalExecutionStatus, 'EXPIRED_OR_INVALID');
  assert.throws(() => code('Approved Replenishment', [{ json: {} }],
    { 'Prepare Approval Report': fallback }), /Valid human simulation approval/);
  console.log('PASS baseline, 20→25 recalculation, all-healthy and all-low cases, zero demand, invalid inputs, fallback, approval, rejection and final report checks.');

  if (process.argv.includes('--live-ollama')) {
    const request = nodes['Ollama AI Analysis'].parameters;
    const body = new Function('$json', 'return (' + request.jsonBody.slice(3, -2) + ');')(truth);
    const response = await fetch(request.url, {
      method:'POST', headers:{'Content-Type':'application/json'}, body, signal:AbortSignal.timeout(45000)
    });
    assert.ok(response.ok, 'Ollama HTTP ' + response.status);
    const reply = await response.json();
    const verified = prepare(reply, summary)[0].json;
    writeFileSync(path.join(__dirname,'ollama-execution.json'), JSON.stringify({
      endpoint:request.url, model:reply.model, output:reply.response,
      validation:verified.aiStatus, authoritative: Object.fromEntries(expectedReportFields.map(key => [key, truth[key]])),
      urgentSkus:verified.urgentSkus, durationMs:Math.round(reply.total_duration / 1e6),
    },null,2)+'\n');
    assert.equal(verified.aiStatus, 'VERIFIED', 'The actual Ollama response failed reconciliation (see captured result).');
    console.log('PASS live Ollama response reconciled with authoritative inventory.');
  }
}

main().catch(error => { console.error(error); process.exitCode = 1; });
