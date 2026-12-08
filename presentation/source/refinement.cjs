const evidence = require('../evidence/synthetic-results.json');
const standalone = require('../../demos/ollama/ollama-execution.json');
const workflow = require('../../demos/n8n/inventory-replenishment.workflow.json');

const screenshots = {
  35:['dashboard','One operating view','The custom website combines stock risks, approval status, delivery exceptions and equipment alerts.','Synthetic application data. The independent automation uses a separate inventory fixture.'],
  41:['inventory','120 on hand','The GLV-101 application record shows 6.86 days of coverage and a 200-unit trigger.','The application target is 270, producing a 150-unit draft in this fixture.'],
  42:['approvals','150-unit draft','The existing site logs a simulated decision against a versioned proposal.','This capture is from the website and provides separate evidence from the standalone workflow.'],
  45:['maintenance','Alert acknowledged','The simulator sent a reading to the backend for storage and Isolation Forest scoring.','The technician recorded findings before resolving or managing the alert.'],
  46:['assistant','Live local inference','The model chooses a review action. Source records supply the quantities and conditions.','Unavailable or invalid inference falls back to labelled database facts.'],
};
const pairs = {
  40:[['dashboard','Executive dashboard'],['forecasting','Demand Forecasting']],
  43:[['warehouse','Warehouse intelligence'],['suppliers','Supplier performance']],
  44:[['fleet-planner','Fleet recovery · exact fallback'],['shipments','Logistics visibility · simulated']],
};
const showcase = [
  ['forecasting','Forecast demand'],['approvals','Review inventory'],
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
