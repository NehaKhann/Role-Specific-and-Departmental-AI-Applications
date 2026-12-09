"use client";

import { useEffect, useState } from "react";
import { Chart, formatNumber, Form, mutate, Panel, Resource, Table, useResource } from "./common";

const scenarios = {
  Normal: { temperature: 60, vibration: 2.5, current: 10 },
  "High temperature": { temperature: 79, vibration: 2.5, current: 10 },
  "Excess vibration": { temperature: 60, vibration: 6.1, current: 10 },
  "Abnormal current": { temperature: 60, vibration: 2.5, current: 17 },
  "Multiple abnormalities": { temperature: 79, vibration: 6.1, current: 17 },
};
type Scenario = keyof typeof scenarios;
type Monitoring = {
  equipment: {id: string; name: string; active: number}[];
  readings: {id: number; asset: string; at: string; temperature: number; vibration: number;
    current: number; score: number; abnormal: number}[];
  alerts: {id: number; asset: string; status: string; recommendation: string; findings: string | null}[];
};

export function EquipmentMonitoring() {
  const records = useResource<Monitoring>("/monitoring");
  const { refresh } = records;
  const [asset, setAsset] = useState("CV-001");
  const [scenario, setScenario] = useState<Scenario>("Normal");
  const [interval, setIntervalMs] = useState(2500);
  const [running, setRunning] = useState(false);
  const [message, setMessage] = useState("");
  // A stable ref lets the bounded timer update results without restarting on every render.
  const [reload] = useState(() => refresh);
  useEffect(() => {
    if (!running) return;
    let stopped = false;
    let timer: ReturnType<typeof setTimeout>;
    let count = 0;
    async function tick() {
      try {
        await mutate("/monitoring/equipment/" + encodeURIComponent(asset) + "/readings", scenarios[scenario]);
        if (stopped) return;
        reload();
        if (++count === 12) {
          setMessage("Simulation stopped after 12 stored readings.");
          setRunning(false);
        } else {
          timer = setTimeout(tick, interval);
        }
      } catch (error) {
        if (stopped) return;
        setMessage(error instanceof Error ? error.message : "Simulation could not store a reading.");
        setRunning(false);
      }
    }
    void tick();
    return () => { stopped = true; clearTimeout(timer); };
  }, [running, asset, scenario, interval, reload]);

  return <Panel title="Live equipment monitoring">
    <p>Synthetic conveyor sensors. Each reading is stored and scored by Isolation Forest before the dashboard updates.</p>
    <p>Register equipment with a unique identifier (uppercase letters, digits or hyphens) and a name. Active equipment can receive simulated readings; inactive equipment cannot. Save equipment registers an identifier or updates its name and availability.</p>
    <Form run={async fields => {
      const id = String(fields.get("asset")).trim().toUpperCase();
      await mutate("/monitoring/equipment/" + encodeURIComponent(id), {
        name: String(fields.get("name")), active: fields.get("state") === "active",
      }, "PUT");
      setAsset(id);
      refresh();
    }}>
      <label>Equipment ID <input name="asset" defaultValue="CV-001" required maxLength={24} /></label>
      <label>Equipment name <input name="name" defaultValue="Synthetic conveyor" required maxLength={80} /></label>
      <label>Availability <select name="state"><option value="active">Active</option><option value="inactive">Inactive</option></select></label>
      <button disabled={running}>Save equipment</button>
    </Form>
    <Resource result={records}>{data => {
      const latest = data.readings.filter(reading => reading.asset === asset);
      const trend = latest.slice(0, 20).reverse();
      return <>
        <fieldset disabled={running}>
          <label>Monitored equipment <select value={asset} onChange={event => setAsset(event.target.value)}>
            {data.equipment.map(item => <option key={item.id} value={item.id} disabled={!item.active}>{item.name} ({item.id}){item.active ? "" : " · inactive"}</option>)}
          </select></label>
          <label>Simulated scenario <select value={scenario} onChange={event => setScenario(event.target.value as Scenario)}>
            {(Object.keys(scenarios) as Scenario[]).map(key => <option key={key}>{key}</option>)}
          </select></label>
          <label>Reading interval <select value={interval} onChange={event => setIntervalMs(Number(event.target.value))}>
            <option value={2500}>2.5 seconds</option><option value={5000}>5 seconds</option><option value={10000}>10 seconds</option>
          </select></label>
          <button disabled={!data.equipment.some(item => item.active && item.id === asset)}
            onClick={() => { setMessage(""); setRunning(true); }}>Start monitoring</button>
        </fieldset>
        <p>Select an active asset, a normal or abnormal synthetic scenario, and the interval between readings. Start runs up to 12 readings. Stop prevents new requests; an already submitted reading may finish.</p>
        <p>Timestamp is the time stored in Coordinated Universal Time. Temperature measures heat, vibration measures movement, and current measures electrical draw. The anomaly score reverses the model's decision function; positive scores indicate stronger abnormal signals. Classification uses the model prediction. It is not a diagnosis.</p>
        {!latest.length && <p>No readings for this asset. Start monitoring to generate synthetic records.</p>}
        {trend.length > 0 && <div className="split">
          {([["temperature","Temperature","Degrees Celsius"],["vibration","Vibration","Millimetres per second"],["current","Electrical current","Amperes"]] as const).map(([key,label,units])=>
            <div key={key}><h3>{label}</h3><Chart label={label+" among recent stored readings"} axisLabel={units}
              pointLabels={trend.map(r=>r.at+" | "+(r.abnormal?"Flagged":"Normal")+" | score "+formatNumber(r.score))}
              flaggedPoints={trend.map(r=>Boolean(r.abnormal))}
              series={[{name:label,colour:"#965a37",values:trend.map(r=>r[key])}]}/></div>)}
        </div>}
        <Table heads={["Timestamp (UTC)", "Temperature (degrees Celsius)", "Vibration (millimetres per second)", "Current (amperes)", "Anomaly score", "Model classification"]}
          rows={latest.slice(0,5).map(row=>[row.at,formatNumber(row.temperature),formatNumber(row.vibration),formatNumber(row.current),formatNumber(row.score),row.abnormal?"Abnormal":"Normal"])}
          empty="No stored readings for the selected equipment." />
        <h3>Maintenance alert management</h3>
        <p>Abnormal predictions can open one unresolved alert per asset. Further readings are stored without duplicating that alert. Acknowledge to accept review, investigate to record follow-up, and resolve to close it. You may resolve after acknowledgement or investigation. Save alert review records the selected status and nonblank findings. A resolved alert cannot be reopened.</p>
        <p>The alert suggests inspecting sensors whose readings differ from normal training means by at least three standard deviations. If none meets that rule, inspect the combined pattern and check the sensors.</p>
        {!data.alerts.some(alert=>alert.asset===asset) && <p>No stored alerts for this asset.</p>}
        {data.alerts.filter(alert => alert.asset === asset).map(alert => <section key={alert.id}>
          <h3>Alert {alert.id} · {alert.status}</h3><p>{alert.recommendation}</p>
          {alert.findings && <p>Inspection findings: {alert.findings}</p>}
          {alert.status !== "resolved" && <Form run={async fields => {
            await mutate("/monitoring/alerts/" + alert.id, {
              status: String(fields.get("review")), findings: String(fields.get("findings")),
            });
            refresh();
          }}>
            <label>Inspection findings <input name="findings" required minLength={3} maxLength={300} /></label>
            <label>Update alert <select name="review">
              {alert.status === "open" ? <option value="acknowledged">Acknowledge</option> : <>
                {alert.status === "acknowledged" && <option value="investigating">Investigate</option>}
                <option value="resolved">Resolve</option>
              </>}
            </select></label><button>Save alert review</button>
          </Form>}
        </section>)}
      </>;
    }}</Resource>
    {running && <button onClick={() => { setRunning(false); setMessage("Simulation stopped."); }}>Stop monitoring</button>}
    <p role="status">{running ? "Monitoring simulated readings." : message}</p>
  </Panel>;
}
