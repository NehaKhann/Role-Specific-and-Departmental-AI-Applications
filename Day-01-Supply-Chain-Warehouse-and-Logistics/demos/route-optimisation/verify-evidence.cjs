const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const read = name => fs.readFileSync(path.join(__dirname, name), 'utf8');
const notebook = JSON.parse(read('SupplyChain_IQ_Route_Optimization.ipynb'));
const output = notebook.cells.flatMap(cell => cell.outputs ?? [])
  .map(item => (item.text ?? []).join('')).join('\n');
const rows = name => read(name).trim().split(/\r?\n/).slice(1).map(line => line.split(','));

const customers = rows('08_customer_dataset.csv');
const matrix = rows('02_distance_matrix.csv').map(row => row.slice(1).map(Number));
const demand = customers.reduce((sum, row) => sum + Number(row[3]), 0);
const length = route => route.slice(1).reduce((sum, stop, i) => sum + matrix[route[i]][stop], 0);
const manual = [[0,1,2,5,0], [0,3,4,6,0]];
const savedSolver = [[0,2,6,5,0], [0,1,3,4,0]];
for (const routes of [manual, savedSolver]) {
  assert.deepEqual(routes.flatMap(route => route.slice(1,-1)).sort(), [1,2,3,4,5,6]);
  assert.ok(routes.every(route => route.reduce((sum, stop) => sum+Number(customers[stop][3]),0) <= 15));
}
const km = routes => routes.reduce((total, route) => total + length(route), 0);
assert.equal(demand,27);
assert.equal(km(manual).toFixed(2),'45.17');
assert.equal(km(savedSolver).toFixed(2),'36.20');
for (const term of ['Distance saved: 8.97 km','Distance reduction: 19.85%','Available capacity: 26 crates']) {
  assert.ok(output.includes(term),'Notebook output missing: '+term);
}
const fleet = rows('06_dynamic_fleet_results.csv');
assert.deepEqual(fleet.map(row => Number(row[5])),[31.32,31.32,36.2,36.2]);
assert.ok(rows('07_fleet_dataset.csv').some(row => row[0]==='V005' && row[2]==='Maintenance'));
console.log('Verified saved Colab output, all six customer visits, vehicle loads, CSV distance sums and four recovery options.');
