const fs = require('node:fs');
const path = require('node:path');
const pptxgen = require('pptxgenjs');
const {layouts,palette} = require('./layouts.cjs');
const {screenshots,changes,category,cues,toolDestinations} = require('./refinement.cjs');

const root = path.resolve(__dirname, '../..');
const sources = {
  12: ['n8n Wait node','https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.wait/'],
  14: ['SAP Integrated Business Planning','https://www.sap.com/products/scm/integrated-business-planning.html'],
  18: ['scikit-learn lagged features','https://scikit-learn.org/1.8/auto_examples/applications/plot_time_series_lagged_features.html'],
  20: ['Oracle Fusion Cloud Supply Chain Planning','https://docs.oracle.com/en/cloud/saas/supply-chain-and-manufacturing/25d/faips/scp-about-oracle-fusion-cloud-supply-chain-planning.html'],
  24: ['Blue Yonder Warehouse Management','https://blueyonder.com/solutions/warehouse-management/warehouse-management-operations'],
  28: ['Google OR-Tools vehicle routing','https://developers.google.com/optimization/routing'],
  30: ['project44','https://www.project44.com/'],
  31: ['Oracle Supplier Qualification Management','https://docs.oracle.com/en/cloud/saas/readiness/scm/25d/proc25d/25D-procurement-wn-f39514.htm'],
  33: ['IBM Maximo predictive maintenance','https://www.ibm.com/docs/en/ma-pmis?topic=analyzing-predictive-maintenance-data'],
  43: ['Ollama model tags','https://ollama.com/library/qwen2.5/tags'],
};
const slides = fs.readFileSync(path.join(__dirname,'slides.txt'),'utf8').trim().split(/\r?\n/)
  .map((line,index)=>{
    const [title,takeaway,exhibit,layout,talk,question]=line.split('|');
    const n=index+1;
    if(!question || !cues[index]) throw new Error('Incomplete notes for slide '+n);
    return {n,title,takeaway,entries:exhibit.split('~'),layout,talk,question,...changes[n]};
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
const manifest=['# Visual asset manifest','','PNG exhibits are actual local application captures or clearly identified generated editorial images. Text, chart data, callouts and technical diagrams are editable PowerPoint objects. The tool integration map lists assets still pending.','',
  '| Slide | Title | Current visual | Current evidence or provenance | Reserved replacement |','|---|---|---|---|---|'];
const changeLog=['# Batch 01.5 slide-by-slide changes','','| Slide | Topic | Treatment |','|---|---|---|'];

function header(slide,item,dark) {
  const ink=dark?ivory:graphite, accent=dark?lime:bronze;
  slide.background={color:dark?graphite:ivory};
  rect(slide,.76,.43,.26,.052,accent);
  text(slide,'DAY 01 / '+category(item.n).toUpperCase(),1.16,.29,11.12,.35,
    {fontSize:11,bold:true,color:accent,charSpacing:1.5});
  if (![1,50].includes(item.n)) {
    const width=item.n===32?6.70:11.79;
    display(slide,item.title,.76,.76,width,1.23,
      {fontSize:item.title.length>57?31:39,color:ink,objectName:'Title'});
    text(slide,item.takeaway,.79,2.09,width,.62,
      {fontSize:19,color:dark?'D9D5C9':muted,objectName:'Subtitle'});
  }
  rule(slide,.76,6.84,12.58,6.84,dark?'515753':line);
  const synthetic=[19,22,29,34,46].includes(item.n);
  const footer=screenshots[item.n]?'SUPPLYCHAIN IQ / ACTUAL CAPTURE / SYNTHETIC DATA':
    synthetic?'SUPPLYCHAIN IQ / VERIFIED SYNTHETIC EXAMPLE':'SUPPLYCHAIN IQ / INDUSTRIAL INTELLIGENCE';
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
  const dark=[1,8,12,14,28,32,38,50].includes(item.n);
  const [style,draw]=design(item);
  header(slide,item,dark);
  draw(slide,item,dark);
  const next=slides[item.n];
  const paragraphs=[
    'Main point — '+item.takeaway,
    'Discussion — '+item.talk,
    'Panel cue — '+cues[item.n-1],
    'Panel Q&A — '+item.question,
    next?'Transition — Next, introduce '+next.title+'.':'Transition — Invite panel questions.',
  ];
  if(sources[item.n]) paragraphs.push('Reference — '+sources[item.n][1]);
  slide.addNotes(paragraphs.join('\n\n'));
  notes.push('## '+item.n+'. '+item.title,'',...paragraphs.flatMap(value=>[value,'']));
  const exhibit=screenshots[item.n]?.[0];
  const imageName=item.n===1?'warehouse-editorial':item.n===32?'conveyor-editorial':null;
  const provenance=exhibit?'Actual app capture: presentation/evidence/'+exhibit+'.png':
    imageName?'Original generated industrial illustration: presentation/evidence/'+imageName+'.png':
    [19,22,34,46].includes(item.n)?'Native exhibit using Batch 01 API evidence':'Native editable PowerPoint';
  const replacement=toolDestinations[item.n]?'Future verified '+toolDestinations[item.n]+' evidence. See Batch 02 map.':'—';
  manifest.push('| '+[item.n,item.title,style,provenance,replacement].join(' | ')+' |');
  changeLog.push('| '+[item.n,item.title,style+(exhibit?' / '+exhibit:toolDestinations[item.n]?' / '+toolDestinations[item.n]+' mapping':'')].join(' | ')+' |');
}
function save(name,rows) {
  fs.writeFileSync(path.join(root,name),rows.join('\n').trimEnd()+'\n');
}
save('presentation/notes/PRESENTER_NOTES.md',notes);
save('documentation/VISUAL_ASSET_MANIFEST.md',manifest);
save('documentation/BATCH_01_PRESENTATION_SLIDE_CHANGES.md',changeLog);
deck.writeFile({fileName:path.join(root,'presentation/output/Day_01_SupplyChain_IQ.pptx')})
  .catch(error=>{console.error(error);process.exitCode=1;});
