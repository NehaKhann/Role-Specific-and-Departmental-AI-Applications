const path = require('node:path');
const fs = require('node:fs');
const { evidence, screenshots, standalone, workflow, pairs: capturePairs, showcase } = require('./refinement.cjs');

const palette = { graphite:'191D20', slate:'303638', ivory:'F5F0E6', paper:'FFFCF5',
  copper:'B77950', bronze:'854C2C', lime:'C3DD78', green:'617B2C', muted:'5A584E', line:'D9D0C1' };
const media = name => path.join(__dirname, '../evidence', name + '.png');
const colabAsset = name => path.join(__dirname, '../../demos/route-optimisation', name);
const websiteAI = require('../../demos/ollama/website-assistant-execution.json');
function picture(file,x,y,w,h,topCrop=false) {
  const png=fs.readFileSync(file);
  const ratio=png.readUInt32BE(16)/png.readUInt32BE(20);
  if(topCrop && w/ratio>h) return {x,y,w,h:w/ratio,sizing:{type:'crop',w,h,x:0,y:0}};
  const width=Math.min(w,h*ratio), height=width/ratio;
  return {x:x+(w-width)/2,y:y+(h-height)/2,w:width,h:height};
}
const { graphite, slate, ivory, copper, bronze, lime, green, muted, line, paper } = palette;

function layouts(deck) {
  const S = deck.ShapeType;
  const text = (s,value,x,y,w,h,opts={}) => s.addText(value,{ x,y,w,h,fontFace:'Arial',fontSize:17,
    margin:0,valign:'mid',color:graphite,breakLine:false,...opts });
  const display = (s,value,x,y,w,h,opts={}) => text(s,value,x,y,w,h,{fontFace:'Georgia',fontSize:34,...opts});
  const rect = (s,x,y,w,h,fill) => s.addShape(S.rect,{x,y,w,h,line:{transparency:100},fill:{color:fill}});
  const outline = (s,x,y,w,h,stroke) => s.addShape(S.rect,{x,y,w,h,fill:{color:ivory,transparency:100},line:{color:stroke,width:1.4}});
  const rule = (s,x1,y1,x2,y2,color=line,width=1,arrow=false) => {
    s.addShape(S.line,{x:Math.min(x1,x2),y:Math.min(y1,y2),w:Math.abs(x2-x1),h:Math.abs(y2-y1),
      flipV:(x2-x1)*(y2-y1)<0,line:{color,width,...(arrow ? (x2>=x1 && (x2!==x1 || y2>=y1) ?
        {endArrowType:'triangle'} : {beginArrowType:'triangle'}) : {})}});
  };
  const dot = (s,x,y,size,color) => s.addShape(S.ellipse,{x:x-size/2,y:y-size/2,w:size,h:size,
    line:{transparency:100},fill:{color}});
  const pairs = item => item.entries.map(entry => {
    const [key,value] = entry.split('=');
    return [key, value];
  });

  function bands(s,item,dark) {
    const ink=dark?ivory:graphite, detail=dark?'D9D5C9':muted, divider=dark?'515753':line;
    const entries=pairs(item), height=Math.min(1.07,3.60/entries.length);
    entries.forEach(([key,value],i)=>{
      const y=2.88+i*height;
      rule(s,.82,y,12.50,y,divider);
      rect(s,.82,y+.15,.046,height-.30,dark?lime:copper);
      text(s,key,1.00,y+.08,3.05,height-.16,{color:ink,fontSize:18,bold:true});
      text(s,value,4.13,y+.08,8.08,height-.16,{color:detail,fontSize:18});
    });
  }
  function panels(s,item,dark) {
    const entries=pairs(item), ink=dark?ivory:graphite;
    const width=11.75/entries.length;
    entries.forEach(([key,value],i)=>{
      const x=.77+i*width;
      rule(s,x,3.10,x+width-.22,3.10,dark?lime:copper,2);
      display(s,key,x,3.35,width-.24,1.10,{color:ink,fontSize:entries.length>3?24:29});
      text(s,value,x,4.62,width-.32,1.35,{color:dark?'D9D5C9':muted,fontSize:entries.length>3?16:19,valign:'top'});
    });
  }
  function spine(s,item,dark) {
    const ink=dark?ivory:graphite, accent=dark?lime:bronze;
    const step=11.52/item.entries.length;
    rule(s,1.02,4.45,12.11,4.45,dark?'9DA495':copper,1.7,true);
    item.entries.forEach((stage,i)=>{
      const x=.76+i*step;
      const y=i%2?4.73:3.18;
      dot(s,x+.40,4.45,.19,accent);
      rule(s,x+.40,4.45,x+.40,i%2?4.73:4.22,accent);
      text(s,stage,x,y,step-.11,1.04,{color:ink,fontSize:17,bold:true,valign:i%2?'top':'bottom'});
    });
  }
  function ladder(s,item,dark) {
    const ink=dark?ivory:graphite;
    item.entries.forEach((stage,i)=>{
      const x=.82+i*2.22,y=3.10+i*.49;
      rule(s,x,y+1.12,x+2.10,y+1.12,dark?lime:copper,1.4);
      if (i<item.entries.length-1) rule(s,x+2.10,y+1.12,x+2.22,y+1.61,dark?lime:copper);
      text(s,stage,x,y,2.04,1.05,{color:ink,fontSize:17,bold:true,valign:'bottom'});
    });
  }
  function imageSlide(s,item,name) {
    const supplied=fs.existsSync(media(name));
    if (supplied) s.addImage({path:media(name),...picture(media(name),7.83,.82,4.77,5.84,true),
      altText:'Generated editorial industrial illustration'});
    else rect(s,7.83,.82,4.77,5.84,slate);
    if (item.n===1) {
      display(s,item.title,.77,1.03,6.73,2.48,{color:ivory,fontSize:47,objectName:'Title'});
      text(s,item.takeaway,.80,3.67,6.55,.90,{color:'D9D5C9',fontSize:21});
    }
    const entries=item.entries.map(entry=>entry.split('=')[0]);
    const base=item.n===1?4.54:3.42;
    entries.forEach((entry,i)=>{
      const y=base+i*(item.n===1?.51:.57);
      rect(s,.80,y+.24,.17,.028,lime);
      text(s,entry,1.12,y,6.21,.51,{color:ivory,fontSize:18,bold:i===0});
    });
  }
  function handoffs(s,item) {
    const roles=['Purchase Order due date','Shipment ID','Receipt scan','Location and lot','Pick and pack','Dispatch event','Proof of delivery'];
    const step=1.69;
    rule(s,1.35,4.51,12.10,4.51,copper,1.65,true);
    item.entries.forEach((stage,i)=>{
      const x=.78+i*step;
      const color=i===6?green:bronze;
      const ix=x+.26, iy=3.36;
      if(i===1||i===5) {
        outline(s,ix,iy+.05,.57,.31,color);
        outline(s,ix+.57,iy+.16,.22,.20,color);
        dot(s,ix+.18,iy+.40,.13,color); dot(s,ix+.65,iy+.40,.13,color);
      } else if(i===0||i===2||i===6) {
        rule(s,ix,iy+.16,ix+.365,iy-.01,color);
        rule(s,ix+.365,iy-.01,ix+.73,iy+.16,color);
        outline(s,ix,iy+.16,.73,.38,color);
        outline(s,ix+.28,iy+.28,.18,.25,color);
      } else {
        outline(s,ix,iy+.05,.74,.49,color);
        rule(s,ix,iy+.29,ix+.74,iy+.29,color);
        rule(s,ix+.37,iy+.05,ix+.37,iy+.54,color);
      }
      dot(s,x+.67,4.51,.14,color);
      text(s,stage,x,4.76,1.52,.54,{fontSize:14,bold:true,align:'center'});
      text(s,roles[i],x,5.37,1.52,.48,{fontSize:12,align:'center',color:muted});
    });
    text(s,'One identifier chain connects the physical handoffs to the operational record.',.81,6.20,11.68,.35,
      {color:bronze,fontSize:15,bold:true});
  }
  function screenshot(s,item) {
    const [name,kpi,explanation,limit]=screenshots[item.n];
    const location=media(name);
    const frameX=.77, frameY=2.87, frameWidth=8.28, frameHeight=3.72;
    const cropped=['routing','dashboard','shipments','forecasting','inventory'].includes(name);
    rect(s,frameX,frameY,frameWidth,frameHeight,paper);
    outline(s,frameX,frameY,frameWidth,frameHeight,line);
    const wideBand=['approvals','assistant','suppliers','warehouse','maintenance'].includes(name);
    const croppedHeight={dashboard:2.53,forecasting:3.36,inventory:2.31};
    const geometry=picture(location,.81,wideBand?3.14:2.91,8.20,wideBand?2.48:croppedHeight[name]??3.64,cropped);
    s.addImage({path:location,...geometry,altText:'Actual SupplyChain IQ ' + name + ' module on synthetic data'});
    if (wideBand) {
      rule(s,1.10,5.74,8.70,5.74,copper,1.25);
      text(s,'SupplyChain IQ  /  verified module capture',1.10,5.88,7.58,.38,{color:bronze,bold:true,fontSize:14});
    }
    if(name==='inventory') {
      text(s,'GLV-101 highlight / 120 on hand, 6.86 days and 200-unit trigger',1.02,5.76,7.65,.41,
        {fontSize:14,bold:true,color:bronze});
    }
    if(name==='dashboard') {
      text(s,'Four decision queues calculated from the current synthetic records',1.02,5.82,7.60,.46,
        {fontSize:14,bold:true,color:bronze});
    }
    const dark=item.n===35;
    text(s,'MY SOFTWARE IMPLEMENTATION',9.38,2.89,3.15,.42,{fontSize:10,color:dark?lime:bronze,bold:true,charSpacing:1.3});
    display(s,kpi,9.38,3.40,3.12,1.02,{fontSize:25,color:dark?ivory:graphite});
    text(s,explanation,9.38,4.49,3.13,.93,{fontSize:15,color:dark?ivory:graphite,valign:'top'});
    text(s,limit,9.38,5.54,3.13,1.08,{fontSize:14,color:dark?'D9D5C9':muted,valign:'top'});
  }
  function independentChart(s,folder,name,alt) {
    const file=path.join(__dirname,'../../demos',folder,name+'.png');
    s.addImage({path:file,...picture(file,.75,2.88,7.54,3.68),altText:alt});
  }
  function forecast(s) {
    independentChart(s,'forecasting','02_actual_vs_predicted','Saved Colab holdout chart of actual and predicted glove demand');
    const file=path.join(__dirname,'../../demos/forecasting/08_model_comparison.csv');
    const scores=fs.readFileSync(file,'utf8').trim().split(/\r?\n/).slice(1)
      .map(row=>row.split(',').slice(1).map(Number));
    const labels=['Random Forest','Seasonal Naive','Moving Avg'];
    const series=['MAE','RMSE'].map((name,i)=>({name,labels,values:scores.map(row=>Number(row[i].toFixed(2)))}));
    s.addChart(deck.ChartType.bar,series,{x:8.37,y:2.92,w:4.14,h:2.47,catAxisLabelFontSize:10,
      valAxisLabelFontSize:10,chartColors:[bronze,green],showLegend:true,legendPos:'b',legendFontSize:10,
      showValue:true,dataLabelPosition:'outEnd',dataLabelFormatCode:'0.00',dataLabelFormatCodeToSource:false,
      dataLabelColor:graphite,dataLabelFontSize:9,valAxisMaxVal:13});
    text(s,'576.19 units forecast over 7 days',8.43,5.54,4.0,.36,{fontSize:16,bold:true,color:bronze});
    text(s,'577 rounded up + 50 safety stock − 350 on hand = 277 units to review',8.43,6.00,4.05,.42,{fontSize:13});
  }
  function maintenance(s) {
    independentChart(s,'predictive-maintenance','03_anomaly_Vibration_mm_s','Saved Colab chart of conveyor vibration and detected anomalies');
    const metadata=require('../../demos/predictive-maintenance/13_model_metadata.json');
    const m=metadata.confusion_matrix, stats=metadata.performance;
    rect(s,8.43,2.94,4.05,3.54,graphite);
    text(s,'50 HELD-OUT SENSOR READINGS',8.66,3.17,3.59,.37,{fontSize:13,color:lime,bold:true});
    text(s,'Actual / predicted     Normal    Abnormal',8.66,3.74,3.61,.36,{fontSize:12,color:ivory,bold:true});
    text(s,`Normal                          ${m.true_negatives}              ${m.false_positives}\nAbnormal                     ${m.false_negatives}              ${m.true_positives}`,8.66,4.16,3.59,.74,{fontSize:14,color:ivory});
    text(s,`Accuracy ${(100*stats.accuracy).toFixed(0)}%   •   Recall ${(100*stats.recall).toFixed(0)}%\nPrecision ${(100*stats.precision).toFixed(2)}%   •   F1 ${(100*stats.f1_score).toFixed(2)}%`,8.66,5.46,3.59,.64,{fontSize:14,color:lime});
  }
  function equations(s,item) {
    const d=evidence.inventory;
    const labels=item.n===22 ?
      [['Rate','210 ÷ 12',d.rate+' units/day'],['Reorder point','17.5 × 8 + 60',d.reorder_point+' units'],['Target stock','17.5 × 12 + 60',d.target+' units']] :
      [['Current stock','270 − 120',d.suggested+' units'],['Edited stock','220 > 200','No draft'],['Coverage','120 ÷ 17.5',d.coverage+' days']];
    labels.forEach(([label,math,value],i)=>{
      const x=.80+i*4.02;
      rule(s,x,3.12,x+3.65,3.12,copper,2.1);
      text(s,label,x,3.30,3.66,.53,{fontSize:17,bold:true,color:bronze});
      display(s,value,x,3.99,3.73,.86,{fontSize:33});
      text(s,math,x,5.03,3.66,.47,{fontSize:20,color:muted});
    });
    text(s,item.n===22?'Hold 60 units of safety stock. Lead time is eight days.':
      'Six to seven days of stock may not bridge the full eight-day lead time.',.81,6.03,11.70,.49,
      {fontSize:17,color:bronze,bold:true});
  }
  function architecture(s) {
    const blocks=[
      [.80,3.05,3.32,1.22,'Next.js / React','UI + same-origin proxy',slate],
      [5.02,3.05,3.28,1.22,'FastAPI','REST, validation and review',graphite],
      [9.22,3.05,3.26,1.22,'SQLite','Fixtures, decisions and audit',slate],
    ];
    for (const [x,y,w,h,label,detail,fill] of blocks) {
      rect(s,x,y,w,h,fill);
      text(s,label,x+.19,y+.12,w-.36,.45,{fontSize:19,color:lime,bold:true});
      text(s,detail,x+.19,y+.62,w-.36,.38,{fontSize:14,color:ivory});
    }
    rule(s,4.12,3.64,5.02,3.64,bronze,1.6,true);
    rule(s,8.30,3.64,9.22,3.64,bronze,1.6,true);
    rule(s,6.65,4.27,6.65,4.78,bronze,1.6);
    rule(s,2.47,4.78,10.86,4.78,bronze,1.25);
    const lower=[
      [.80,'Compute services','Forecast / anomaly / fleet planning\nNative or exact fallback'],
      [5.02,'Assistant','Live local Ollama verified\nScoped facts and offline fallback'],
      [9.22,'n8n boundary','Bearer-protected feed tested\nWorkflow consumption pending'],
    ];
    lower.forEach(([x,label,detail])=>{
      rule(s,x+1.64,4.78,x+1.64,5.05,bronze,1.25,true);
      outline(s,x,5.05,3.27,1.40,copper);
      text(s,label,x+.16,5.18,2.94,.38,{fontSize:16,bold:true,color:bronze});
      text(s,detail,x+.16,5.63,2.94,.60,{fontSize:13});
    });
  }
  function colabMatrix(s) {
    const rows=fs.readFileSync(colabAsset('02_distance_matrix.csv'),'utf8').trim().split(/\r?\n/).map(row=>row.split(','));
    const shades=['F2E8D6','EDD6BC','D3A984','B77950','844929'];
    rows.forEach((row,j)=>row.forEach((value,i)=>{
      const x=.82+i*.89, y=2.89+j*.43;
      if(i&&j) {
        const shade=Math.min(4,Math.floor(Number(value)/2));
        rect(s,x,y,.87,.41,shades[shade]);
        text(s,Number(value).toFixed(1),x,y,.87,.40,{align:'center',fontSize:13,color:shade>=3?ivory:graphite});
      } else text(s,value==='Warehouse'?'Depot':value,x,y,.87,.40,{align:'center',fontSize:12,bold:true});
    }));
    text(s,'Colab fixture · straight-line km',.84,6.38,6.96,.26,{fontSize:12,bold:true,color:bronze});
    const steps=[
      ['Demand','6 customers · 27 crates'],
      ['Geographic grouping','11 / 16 crates · one overload'],
      ['Manual reassignment','13 / 14 crates · 45.17 km'],
      ['OR-Tools search','14 / 13 crates · all six served'],
    ];
    steps.forEach(([label,detail],i)=>{
      const y=2.97+i*.86;
      rule(s,8.20,y,12.49,y,line);
      text(s,label,8.20,y+.06,4.28,.31,{fontSize:14,bold:true,color:bronze});
      text(s,detail,8.20,y+.39,4.29,.37,{fontSize:17});
    });
  }
  function colabResults(s) {
    const file=colabAsset('03_manual_vs_optimized_routes.png');
    s.addImage({path:file,...picture(file,.74,2.87,7.49,3.67),
      altText:'Actual notebook manual and native OR-Tools route comparison'});
    text(s,'8.97 km saved',8.50,2.95,4.04,.56,{fontSize:28,bold:true,color:bronze});
    text(s,'≈19.86% using displayed distances',8.51,3.55,3.99,.54,{fontSize:16});
    rule(s,8.49,4.25,12.48,4.25,line);
    text(s,'Recovery when 26 crates cannot serve 27',8.51,4.35,3.96,.50,{fontSize:15,bold:true});
    text(s,'Add V003 or V004\n3 vehicles · 31.32 km',8.51,4.92,4.02,.60,{fontSize:15});
    text(s,'Replace V001 or V002 with V004\n2 vehicles · 36.20 km',8.51,5.52,3.98,.62,{fontSize:15});
    text(s,'Adding saves 4.88 km but uses one more vehicle.',8.51,6.26,4.01,.32,{fontSize:11.5,bold:true,color:bronze});
  }
  function websiteInference(s) {
    const fact=websiteAI.facts[0];
    const file=media('assistant');
    s.addImage({path:file,...picture(file,.80,3.03,7.75,2.4),
      altText:'Actual SupplyChain IQ assistant module with live local inference on synthetic data'});
    text(s,'Actual browser capture · live local model response',.82,5.63,7.55,.41,{fontSize:15,bold:true,color:bronze});
    rect(s,8.87,2.90,3.62,3.63,graphite);
    text(s,'LIVE API CHECK',9.03,3.14,3.31,.36,{fontSize:15,bold:true,color:lime});
    text(s,fact.sku+' · Ollama',9.03,3.58,3.25,.50,{fontSize:20,color:ivory});
    text(s,'Stock '+fact.stock+' · trigger '+fact.trigger+'\nSuggested '+fact.suggested_units+' units',9.03,4.18,3.10,.63,{fontSize:15,color:ivory});
    text(s,websiteAI.recommendation,9.03,5.06,3.19,1.10,{fontSize:14,color:ivory,valign:'top'});
  }
  function pipelines(s,item) {
    const lanes=pairs(item);
    lanes.forEach(([label,detail],i)=>{
      const y=2.95+i*.89;
      rect(s,.80,y,2.10,.65,i%2?slate:graphite);
      text(s,label,.97,y+.06,1.78,.50,{color:lime,fontSize:16,bold:true});
      rule(s,2.90,y+.33,3.45,y+.33,bronze,1.3,true);
      text(s,detail,3.56,y+.04,8.72,.56,{fontSize:17});
    });
  }
  function pairedCapture(s,item) {
    capturePairs[item.n].forEach(([name,label],i)=>{
      const x=.78+i*6.02;
      rect(s,x,2.87,5.75,3.68,paper);
      text(s,label,x+.14,2.98,5.47,.39,{fontSize:16,bold:true,color:bronze});
      rule(s,x+.15,3.42,x+5.59,3.42,copper);
      const file=media(name);
      s.addImage({path:file,...picture(file,x+.14,3.53,5.45,2.36,
        ['dashboard','shipments','routing','forecasting'].includes(name)),
        altText:'Actual SupplyChain IQ '+name+' module on synthetic data'});
      const captions={
        dashboard:'Stock risks, pending reviews, shipment alerts and equipment alerts guide the next action.',
        forecasting:'Compare errors on periods with actuals. Future forecast errors wait for recorded demand.',
        warehouse:'Utilisation = on-hand stock divided by capacity. The line marks 100%.',
        suppliers:'Risk combines on-time in-full shortfall (65%), rejects (25%) and lead-time excess (10%).',
        'fleet-planner':'Nine crates exceed the eight assigned. Add or replace a vehicle to restore feasibility.',
        shipments:'Delivery at 14:26 versus 16:00 promised means 1 hour 34 minutes early.',
      };
      if(captions[name]) text(s,captions[name],x+.14,5.95,5.4,.42,{fontSize:12,bold:true,color:bronze});
    });
  }
  function beforeAfter(s) {
    const formulas=[
      ['Reorder point','ceil(daily demand × lead time + safety stock)'],
      ['Target stock','ceil(daily demand × (lead time + review period) + safety stock)'],
      ['Stock coverage','On-hand stock ÷ daily demand, when demand is positive'],
      ['Replenishment','For low stock, order max(0, target stock − on-hand stock)'],
    ];
    formulas.forEach(([label,formula],i)=>{
      const y=2.94+i*.77;
      rule(s,.82,y,7.57,y,line);
      text(s,label,.82,y+.08,6.64,.27,{fontSize:14,color:bronze,bold:true});
      text(s,formula,.82,y+.36,6.70,.32,{fontSize:15});
    });
    rect(s,7.86,2.93,4.65,3.54,graphite);
    text(s,'GLOVE DEMAND TEST',8.10,3.16,4.04,.32,{fontSize:14,color:lime,bold:true});
    display(s,'160 → 220 units',8.10,3.57,4.04,.62,{fontSize:28,color:ivory});
    text(s,'Daily demand  20 → 25 units\nReorder point  180 → 215 units\nCoverage  6.0 → 4.8 days\nAll products  435 → 495 units',8.10,4.49,3.99,1.54,{fontSize:15,color:ivory});
  }
  function ollamaArchitecture(s) {
    const steps=[
      ['Inventory report','Calculated counts, quantities and urgency'],
      ['Local REST endpoint','Ollama runs Qwen 2.5 3B on the same host'],
      ['Validated JSON','Accepted advice enters the approval report'],
    ];
    steps.forEach(([label,body],i)=>{
      const x=.82+4.04*i;
      rect(s,x,3.15,3.60,1.52,i===1?graphite:paper);
      text(s,label,x+.16,3.35,3.26,.36,{fontSize:17,bold:true,color:i===1?lime:bronze});
      text(s,body,x+.16,3.83,3.26,.63,{fontSize:15,color:i===1?ivory:graphite});
      if(i<2) rule(s,x+3.60,3.9,x+4.01,3.9,copper,1.7,true);
    });
    rule(s,.82,5.21,12.50,5.21,line);
    text(s,'BUSINESS APPLICATIONS',.82,5.38,11.6,.32,{fontSize:14,bold:true,color:bronze});
    text(s,'Prioritise shortages, draft management summaries and triage delivery exceptions.',.82,5.84,11.6,.44,{fontSize:19});
  }
  function capture(s,name,x,y,w,h,alt) {
    const file=media(name);
    s.addImage({path:file,...picture(file,x,y,w,h),altText:alt});
  }
  function technicalFlow(s) {
    capture(s,'n8n_live_approval_workflow',.8,2.83,11.7,2.81,'Owner-captured live n8n approval workflow');
    const stages=[
      ['Inventory maths','Calculate trigger, target and coverage.'],
      ['Stock risk','Separate healthy and low stock.'],
      ['Local Ollama','Check model output against stock facts.'],
      ['Human decision','Approve or reject the simulated draft.'],
    ];
    stages.forEach(([title,detail],i)=>{
      const x=.82+2.96*i;
      text(s,title,x,5.77,2.8,.25,{fontSize:14,bold:true,color:bronze});
      text(s,detail,x,6.09,2.77,.48,{fontSize:13,valign:'top'});
    });
  }
  function n8nResult(s) {
    capture(s,'n8n_live_approval_final_report',.78,3.05,2.84,3.54,'Sanitised live approved JSON report');
    capture(s,'n8n_manager_approval_form',4.24,2.94,1.9,3.65,'Sanitised live human review form');
    capture(s,'n8n_live_rejection_final_report',7.16,3.31,2.58,2.05,'Sanitised live rejected JSON report');
    text(s,'APPROVED · SIM-PO-30',.78,2.77,3.5,.23,{fontSize:13,bold:true,color:bronze});
    text(s,'HUMAN REVIEW',4.18,2.77,2.1,.24,{fontSize:13,bold:true,color:bronze});
    text(s,'REJECTED · NO ORDER',7.16,2.77,3.9,.26,{fontSize:13,bold:true,color:bronze});
    text(s,'435 units approved',9.92,3.11,2.52,.47,{fontSize:18,bold:true});
    text(s,'160 gloves\n155 goggles\n120 vests',9.92,3.75,2.52,1.01,{fontSize:15});
    text(s,'Both runs were simulated. No external order was sent.',7.16,5.65,5.17,.67,{fontSize:17,bold:true});
  }
  function physicalMonitoring(s) {
    const stages=['Equipment','Sensors','IIoT gateway','API','Database','Model inference','Dashboard','Alert','Technician investigation'];
    stages.forEach((stage,i)=>{
      const column=i%3;
      const x=.79+(Math.floor(i/3)%2?2-column:column)*4.04,y=2.89+Math.floor(i/3)*.94;
      rule(s,x,y,x+3.54,y,copper,1.4);
      text(s,(i+1)+'. '+stage,x,y+.13,3.63,.55,{fontSize:18,bold:true});
      if(column<2) {
        if(Math.floor(i/3)%2) rule(s,x-.12,y+.40,x-.43,y+.40,copper,1.7,true);
        else rule(s,x+3.53,y+.40,x+3.89,y+.40,copper,1.7,true);
      } else if(i<8) rule(s,x+.11,y+.64,x+.11,y+.89,copper,1.7,true);
    });
    text(s,'Proposed Industrial Internet of Things (IIoT) deployment. Today the website generates simulated readings and persists alerts for review.',.82,5.90,11.7,.51,{fontSize:15,color:muted});
  }
  function modelOutput(s) {
    const parsed=JSON.parse(standalone.output);
    const excerpt=[
      '{',
      '  "totalProducts": '+parsed.totalProducts+', "lowStockProducts": '+parsed.lowStockProducts+',',
      '  "healthyProducts": '+parsed.healthyProducts+', "totalOrderQuantity": '+parsed.totalOrderQuantity+',',
      '  "orders": [',
      ...parsed.orders.map(({sku,quantity},i)=>'    '+JSON.stringify({sku,quantity})+(i===parsed.orders.length-1?'':',')),
      '  ],',
      '  "urgentSkus": '+JSON.stringify(parsed.urgentSkus)+',',
      '  "managementAction": '+JSON.stringify(parsed.managementAction),
      '}',
    ].join('\n');
    rect(s,.78,2.90,8.12,3.64,graphite);
    text(s,excerpt,1.00,3.08,7.65,3.18,{fontFace:'Consolas',fontSize:15,color:ivory,valign:'top'});
    text(s,standalone.model,9.19,3.12,3.26,.49,{fontSize:23,color:bronze,bold:true});
    text(s,'Actual saved response\nPowerShell → local Ollama API',9.19,3.83,3.23,.73,{fontSize:17});
    text(s,'Reconciled counts, order quantities and urgent SKUs. An earlier response was rejected.',9.19,4.84,3.23,1.31,{fontSize:16,color:muted});
  }
  function rest(s,item,dark) {
    spine(s,item,dark);
    rect(s,.79,5.89,11.78,.65,graphite);
    text(s,'POST  /api/generate    { model: "qwen2.5:3b", stream: false, format: "json", prompt: evidence }',
      .96,6.02,11.40,.37,{fontFace:'Consolas',fontSize:13,color:lime});
  }
  function appDemo(s) {
    const metrics=[
      ['17 to 45 units','Baseline forecast 210 to 222; MAE 6.61 to 13.61'],['150 units','App simulated draft'],
      ['30 → 29 km','Native OR-Tools; 75 to 73 min'],['Alert acknowledged','Technician records findings'],
    ];
    showcase.forEach(([name,label],i)=>{
      const x=.80+(i%2)*6.00, y=2.87+Math.floor(i/2)*1.86;
      rect(s,x,y,5.75,1.72,paper);
      text(s,label,x+.13,y+.08,5.43,.27,{fontSize:13,color:bronze,bold:true});
      const file=media(name);
      s.addImage({path:file,...picture(file,x+.13,y+.40,3.22,1.22),
        altText:'Actual SupplyChain IQ '+name+' module on synthetic data'});
      text(s,metrics[i][0],x+3.45,y+.49,2.18,.37,{fontSize:16,bold:true,color:bronze});
      text(s,metrics[i][1],x+3.45,y+.92,2.18,.58,{fontSize:12,color:muted,valign:'top'});
    });
  }
  function closing(s,item) {
    display(s,item.title,.78,1.04,11.55,2.26,{fontSize:48,color:ivory,objectName:'Title'});
    text(s,item.takeaway,.83,3.57,11.46,.56,{fontSize:20,color:'D9D5C9'});
    const cols=[['Theory','Choose a method for the decision.'],['Independent tools','Verify the experiment and explain its limits.'],
      ['My software','Move from scoped evidence to a reviewed decision.']];
    cols.forEach(([title,detail],i)=>{
      const x=.84+i*4.02;
      rule(s,x,4.56,x+3.66,4.56,lime,1.4);
      display(s,title,x,4.76,3.65,.55,{color:ivory,fontSize:23});
      text(s,detail,x,5.49,3.65,.83,{fontSize:17,color:'D9D5C9',valign:'top'});
    });
  }
  function assistant(s) {
    const nodes=[
      [.80,3.62,2.70,'Question','SKU or product name'],
      [4.03,3.62,3.40,'FastAPI lookup','Scope record and source ID'],
      [8.20,3.02,4.30,'Offline facts','Verified read-only response'],
      [8.20,4.99,4.30,'Local Ollama adapter','Validate source IDs; live website run verified'],
    ];
    nodes.forEach(([x,y,w,title,copy],i)=>{
      if(i<3) rect(s,x,y,w,1.16,i===2?graphite:'E9E0D1');
      else outline(s,x,y,w,1.16,copper);
      text(s,title,x+.15,y+.10,w-.30,.40,{fontSize:18,bold:true,color:i===2?lime:graphite});
      text(s,copy,x+.15,y+.58,w-.30,.42,{fontSize:14,color:i===2?ivory:muted});
    });
    rule(s,3.50,4.20,4.03,4.20,bronze,1.3,true);
    rule(s,7.43,4.20,7.78,4.20,bronze,1.3);
    rule(s,7.78,3.60,7.78,5.57,bronze,1.3);
    rule(s,7.78,3.60,8.20,3.60,bronze,1.3,true);
    rule(s,7.78,5.57,8.20,5.57,bronze,1.3,true);
    text(s,'No matched record → report missing data',.82,5.77,6.50,.54,{fontSize:17,bold:true,color:bronze});
  }
  function transition(s,item) {
    const entries=pairs(item);
    display(s,'SupplyChain IQ',.84,3.04,5.08,1.10,{fontSize:42,color:lime});
    text(s,'One local application\nTen connected modules',.87,4.22,4.5,1.00,{fontSize:20,color:ivory});
    entries.forEach(([label,detail],i)=>{
      const y=2.90+i*.87;
      rule(s,6.06,y,12.55,y,'515753');
      text(s,label,6.07,y+.10,1.24,.61,{fontSize:15,color:lime,bold:true});
      text(s,detail,7.34,y+.08,5.15,.66,{fontSize:15,color:ivory});
    });
  }
  const exhibits={
    cover:['Industrial editorial image',(s,i)=>imageSlide(s,i,'warehouse-editorial')],
    machinery:['Conveyor editorial detail',(s,i)=>imageSlide(s,i,'conveyor-editorial')],
    handoffs:['Native illustrated handoff map',handoffs], workflow:['Editable stock calculations and demand sensitivity',beforeAfter],
    ollamaarchitecture:['Editable local REST architecture',ollamaArchitecture],
    n8ngraph:['Editable exported workflow exhibit',technicalFlow], n8nresult:['Standalone evidence and approval paths',n8nResult],
    model:['Recorded API response excerpt',modelOutput], rest:['REST request and validation path',rest],
    forecast:['Saved holdout chart and editable Colab metrics',forecast], maintenance:['Saved vibration chart and editable Colab confusion matrix',maintenance],
    transition:['Application section transition',transition], architecture:['Editable systems architecture',architecture],
    pipelines:['Parallel processing lanes',pipelines], close:['Editorial close',closing],
    panels:['Editorial comparison columns',panels], ladder:['Stepped sequence',ladder],
    spine:['Connected decision timeline',spine], bands:['Ruled evidence rows',bands],
    dual:['Two actual application captures',pairedCapture], screenshot:['Annotated actual application capture',screenshot],
    appdemo:['Four-application-screen evidence sequence',appDemo],
    colabmatrix:['Editable Colab distance heatmap and capacity comparison',colabMatrix],
    colabresults:['Recorded Colab route chart and recovery choices',colabResults],
    physicalmonitoring:['Proposed equipment-to-technician architecture',physicalMonitoring],
    websiteai:['Actual live UI capture and verified provider result',websiteInference],
  };
  function design(item) {
    if (!exhibits[item.layout]) throw new Error('Unknown layout: '+item.layout);
    return exhibits[item.layout];
  }
  return {text,display,rect,rule,design};
}
module.exports={layouts,palette};
