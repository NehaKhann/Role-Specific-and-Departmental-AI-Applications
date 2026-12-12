const fs = require('node:fs');
const path = require('node:path');
const pptxgen = require('pptxgenjs');
const {layouts,palette} = require('./layouts.cjs');
const {screenshots,pairs,showcase,category,essential} = require('./refinement.cjs');

const root = path.resolve(__dirname, '../..');
const sources = {
  13: ['scikit-learn lagged features','https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html'],
  16: ['Blue Yonder Warehouse Management','https://blueyonder.com/solutions/warehouse-management/adapt-in-real-time/warehouse-management-operations'],
  18: ['project44','https://www.project44.com/'],
  19: ['IBM Maximo predictive maintenance','https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data'],
  21: ['n8n Wait node','https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/'],
  25: ['Ollama model tags','https://ollama.com/library/qwen2.5/tags'],
  28: ['Google OR-Tools vehicle routing','https://developers.google.com/optimization/routing'],
  23: ['n8n workflow export','https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/tree/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/n8n'],
  24: ['n8n live evidence index','https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/n8n/README.md'],
  30: ['Routing notebook','https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/route-optimisation/SupplyChain_IQ_Route_Optimization.ipynb'],
  32: ['Forecast notebook','https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/forecasting/SupplyChain_IQ_Demand_Forecasting.ipynb'],
  33: ['Maintenance notebook','https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-01-Supply-Chain-Warehouse-and-Logistics/demos/predictive-maintenance/SupplyChain_IQ_Predictive_Maintenance.ipynb'],
  34: ['SAP Integrated Business Planning','https://www.sap.com/products/scm/integrated-business-planning.html'],
};
const slides = fs.readFileSync(path.join(__dirname,'slides.txt'),'utf8').trim().split(/\r?\n/)
  .map((line,index)=>{
    const [title,takeaway,exhibit,layout,talk]=line.split('|');
    const n=index+1;
    if(!talk) throw new Error('Incomplete notes for slide '+n);
    return {n,title,takeaway,entries:exhibit.split('~'),layout,talk};
  });

const deck=new pptxgen();
deck.layout='LAYOUT_WIDE';
deck.title='Supply Chain, Warehouse & Logistics — Applying AI to Transform Operations';
deck.subject='Role-Specific & Departmental AI Applications / Day 01';
deck.author='SupplyChain IQ';
deck.lang='en-GB';
const {text,display,rect,rule,design}=layouts(deck);
const {graphite,ivory,lime,bronze,line,muted}=palette;
const notes=['# SupplyChain IQ presenter notes',''];
const manifest=['# Visual asset manifest','','PNG exhibits are original Colab exports, actual local application captures or clearly identified generated editorial images. Text, chart data, callouts and technical diagrams are editable PowerPoint objects. The tool integration map lists assets still pending.','',
  '| Slide | Title | Current visual | Current evidence or provenance | Reserved replacement |','|---|---|---|---|---|'];
const liveCues={
  6:'00:00–00:35. Introduce one decision per mandatory topic, then move to the inventory control demonstration.',
  24:'00:35–02:00. Explain the three standalone order quantities and show saved evidence or the tested local calculator. Show the two owner-observed JSON outcomes. The website feed is a separate boundary.',
  32:'02:00–03:00. Compare the three Colab holdout errors and explain the independent 277-unit inventory example.',
  44:'03:00–03:55. Show the actual runtime solver and save a feasible plan for the selected orders. Mention the independently verified Colab 45.17 to 36.20 km comparison separately.',
  45:'03:55–05:00. Point to the inspection alert and false alerts, summarise the four decisions and transition to the next department.',
};

function header(slide,item,dark) {
  const ink=dark?ivory:graphite, accent=dark?lime:bronze;
  slide.background={color:dark?graphite:ivory};
  rect(slide,.76,.43,.26,.052,accent);
  text(slide,'DAY 01 / '+category(item.n),1.16,.29,11.12,.35,
    {fontSize:11,bold:true,color:accent,charSpacing:1.5});
  if (![1,50].includes(item.n)) {
    const width=item.layout==='machinery'?6.70:11.79;
    display(slide,item.title,.76,.76,width,1.23,
      {fontSize:item.title.length>57?31:39,color:ink,objectName:'Title'});
    text(slide,item.takeaway,.79,2.09,width,.62,
      {fontSize:19,color:dark?'D9D5C9':muted,objectName:'Subtitle'});
  }
  rule(slide,.76,6.84,12.58,6.84,dark?'515753':line);
  const footer=screenshots[item.n]||pairs[item.n]||item.n===47?'SUPPLYCHAIN IQ / ACTUAL CAPTURE / SYNTHETIC DATA':
    [23,24,26,27].includes(item.n)?'STANDALONE IMPLEMENTATION / SYNTHETIC DATA':
    [29,30].includes(item.n)?'SAVED COLAB EXECUTION / SYNTHETIC DATA':
    [31,32,33].includes(item.n)?'SAVED COLAB EXECUTION / SYNTHETIC DATA':
    'SUPPLYCHAIN IQ / INDUSTRIAL INTELLIGENCE';
  text(slide,footer,.76,6.99,7.2,.24,{fontSize:10,color:accent,bold:true,charSpacing:.8});
  if(sources[item.n]){
    const [name,url]=sources[item.n];
    text(slide,name,8.12,6.99,3.37,.24,{fontSize:9,color:dark?ivory:muted,align:'right',hyperlink:{url}});
  }
  text(slide,String(item.n).padStart(2,'0')+' / 50',11.53,6.99,1.05,.24,
    {fontSize:10,bold:true,color:ink,align:'right'});
}
for (const item of slides) {
  const slide=deck.addSlide();
  const dark=[1,8,19,21,35,48,50].includes(item.n);
  const [style,draw]=design(item);
  header(slide,item,dark);
  draw(slide,item,dark);
  const next=slides[item.n];
  const paragraphs=[
    'Main point — '+item.takeaway,
    'Discussion — '+item.talk,
    'Panel cue — '+(liveCues[item.n]??'Reference slide. Open if the panel asks for detail on '+item.title+'.'),
    next?'Transition — Next, introduce '+next.title+'.':'Transition — Invite panel questions.',
  ];
  if(sources[item.n]) paragraphs.push('Reference — '+sources[item.n][1]);
  slide.addNotes(paragraphs.join('\n\n'));
  notes.push('## '+item.n+'. '+item.title,'',...paragraphs.flatMap(value=>[value,'']));
  const captures=screenshots[item.n]?[screenshots[item.n][0]]:
    (item.n===47?showcase:pairs[item.n])?.map(([name])=>name);
  const imageName=item.n===1?'warehouse-editorial':item.n===19?'conveyor-editorial':null;
  const provenance=captures?'Actual app captures: '+captures.map(name=>'presentation/evidence/'+name+'.png').join(', '):
    imageName?'Original generated industrial illustration: presentation/evidence/'+imageName+'.png':
    [32,33].includes(item.n)?'Supplied Colab charts and CSV evidence':
    [23,24].includes(item.n)?'Owner-supplied live standalone n8n screenshots, cropped and sanitised':
    [26,27].includes(item.n)?'Actual local Ollama API evidence':
    [29,30].includes(item.n)?'Saved Colab notebook and CSV evidence in demos/route-optimisation':'Native editable PowerPoint';
  const replacement=[23,24].includes(item.n)?'Website-to-n8n workflow hand-off unverified':'—';
  manifest.push('| '+[item.n,item.title,style,provenance,replacement].join(' | ')+' |');
}
function save(name,rows) {
  fs.writeFileSync(path.join(root,name),rows.join('\n').trimEnd()+'\n');
}
save('presentation/notes/PRESENTER_NOTES.md',notes);
save('documentation/VISUAL_ASSET_MANIFEST.md',manifest);
deck.writeFile({fileName:path.join(root,'presentation/output/Day_01_SupplyChain_IQ.pptx')})
  .catch(error=>{console.error(error);process.exitCode=1;});
