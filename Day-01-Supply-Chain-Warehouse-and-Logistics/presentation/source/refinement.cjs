const evidence = require('../evidence/synthetic-results.json');
const standalone = require('../../demos/ollama/ollama-execution.json');
const workflow = require('../../demos/n8n/inventory-replenishment.workflow.json');

const screenshots = {
  35:['dashboard','One operating view','The custom website combines stock risks, approval status, delivery exceptions and equipment alerts.','Synthetic application data. The independent automation uses a separate inventory fixture.'],
  41:['inventory','120 on hand','120 divided by 17.5 units per day gives 6.86 days of coverage. Lead-time demand plus safety stock gives a 200-unit trigger.','Position = 120 + 0 incoming - 0 backorders. Target = 17.5 x 12 + 60 = 270. Draft = 270 - 120 = 150.'],
  42:['approvals','150-unit draft','A reviewer approves or rejects 150 units against the current stock revision.','Changes can stale pending proposals. A repeat decision is blocked. The website sends no real orders.'],
  45:['maintenance','Alert acknowledged','The simulator sent a reading to the backend for storage and Isolation Forest scoring.','The technician recorded findings before resolving or managing the alert.'],
  46:['assistant','Live local inference','The model chooses a review action. Source records supply the quantities and conditions.','Unavailable or invalid inference falls back to labelled database facts.'],
};
const pairs = {
  40:[['dashboard','Executive dashboard'],['forecasting','Demand Forecasting']],
  43:[['warehouse','Warehouse intelligence'],['suppliers','Supplier performance']],
  44:[['fleet-planner','Fleet recovery · native OR-Tools'],['shipments','Logistics visibility · simulated']],
};
const showcase = [
  ['forecast-correction','Correct and reforecast'],['approvals','Review inventory'],
  ['routing','Plan the route'],['maintenance','Inspect equipment'],
];
function category(n) {
  if(n<=7) return '01 / BUSINESS AND OPERATIONAL THEORY';
  if(n<=20) return '02 / AI CONCEPTS AND APPLICATIONS';
  if(n<=34) return '03 / INDEPENDENT TOOLS AND EVIDENCE';
  if(n<=47) return '04 / MY CUSTOM SOFTWARE DEVELOPMENT';
  return '05 / BUSINESS VALUE AND CONCLUSION';
}
const essential = new Set([6,24,32,44,45]);
module.exports={evidence,standalone,workflow,screenshots,pairs,showcase,category,essential};
