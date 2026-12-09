"use client";

import { Chart, formatNumber, Panel, Resource, Table, Tag, useResource } from "./common";
import type { Equipment } from "./model";
import { EquipmentMonitoring } from "./monitoring";

export function Maintenance() {
  const data=useResource<Equipment[]>("/maintenance");
  return <>
    <Panel title="Predictive maintenance and anomaly detection">
      <p>Spot unusual equipment readings early so a technician can investigate before scheduling maintenance. Isolation Forest uses random splits of sensor measurements. Unusual combinations tend to be isolated in fewer splits than common patterns.</p>
      <p className="decision-note"><strong>Real-world design:</strong> Equipment and sensors → data collection → database → trained model → anomaly result → dashboard → technician review.</p>
      <p>Here the browser supplies synthetic readings for live equipment, initially CV-001. The server trains a separate model from the supplied 200-row normal conveyor dataset on first use and caches it. Inference scores incoming readings with that model. It does not retrain on each reading. The historical CV-12, DM-07 and FL-04 exercises use separate sensor histories and a separate model per asset.</p>
      <p>There are no physical sensors attached. An anomaly is an inspection cue, and neither failure dates nor remaining useful life are validated here. Qualified personnel investigate recommendations.</p>
    </Panel>
    <EquipmentMonitoring />
    <Resource result={data}>{rows=><>
      <Panel title="Historical equipment monitoring">
        <p>Asset identifies the historical equipment. State is based on the latest test reading. Inspect means the model flagged it; Monitor means continue the scheduled inspection plan. Latest vibration and temperature are recorded sensor values. Inspection guidance is a suggested human check.</p>
        <Table heads={["Historical asset","Review state","Latest vibration","Latest temperature","Inspection guidance"]} rows={rows.map(row=>[
          row.asset,<Tag value={row.risk}/>,formatNumber(row.readings.at(-1)!.vibration)+" millimetres per second",
          formatNumber(row.readings.at(-1)!.temperature)+" degrees Celsius",row.recommendation,
        ])}/>
      </Panel>
      <Panel title="Historical Model Performance — Synthetic Testing">
        <p>Each asset trains on its first 45 days and tests on the following {rows[0]?.test.samples ?? 25} stored days in this fixture.
          Injected anomalies are known simulated abnormalities. A detected anomaly is a correctly flagged abnormal reading.
          False alerts flag normal readings, and missed anomalies leave injected abnormalities unflagged.</p>
        <p>Precision = correctly flagged anomalies ÷ all flagged readings. Recall = correctly flagged anomalies ÷ all injected anomalies.
          A zero denominator makes the metric unavailable. Even 100% recall can coexist with false alerts and does not establish performance on real equipment.</p>
        {rows.map(({asset,test})=>{
          const tp=test.true_positive, fp=test.false_positive, fn=test.injected-tp, tn=test.samples-test.injected-fp;
          return <section key={asset} className="decision-note">
            <h3>{asset}: {test.samples} testing days, {test.injected} injected anomalies</h3>
            <Table heads={["Known synthetic condition","Flagged by model","Not flagged by model"]}
              rows={[["Injected anomaly",tp+" detected (true positives)",fn+" missed (false negatives)"],
                ["Normal reading",fp+" false alerts (false positives)",tn+" correctly unflagged (true negatives)"]]}/>
            <p>Precision: {tp} ÷ {tp+fp}{tp+fp ? " = "+formatNumber(tp/(tp+fp)*100)+"%" : " (unavailable)"}.
              Recall: {tp} ÷ {test.injected}{test.injected ? " = "+formatNumber(tp/test.injected*100)+"%" : " (unavailable)"}.</p>
          </section>;
        })}
      </Panel>
      {rows.map(row=><Panel key={row.asset} title={row.asset+" historical sensor trends"}>
        <p>Dates identify held-out readings. Red markers are model flags. Use the date control to inspect the predicted and injected states and anomaly score. The historical dataset records vibration, temperature and operating load, with no electrical current measurement.</p>
        <div className="split">
          {([["vibration","Vibration","Millimetres per second"],["temperature","Temperature","Degrees Celsius"],["load","Operating load","Stored fixture load units"]] as const).map(([key,name,units])=>
            <div key={key}><h3>{name}</h3><Chart label={row.asset+" "+name} axisLabel={units}
              pointLabels={row.readings.map(r=>r.day+" | "+(r.anomaly?"Flagged":"Normal")+" | "+(r.injected?"Injected anomaly":"No injected anomaly")+" | score "+formatNumber(r.score))}
              flaggedPoints={row.readings.map(r=>r.anomaly)}
              series={[{name,colour:"#965a37",values:row.readings.map(r=>r[key])}]}/></div>)}
        </div>
      </Panel>)}
    </>}</Resource>
  </>;
}
