"use client";

import { useState } from "react";
import { api, Chart, formatNumber, Form, mutate, Panel, Resource, Table, useResource } from "./common";
import type { Forecast, Inventory } from "./model";

const format = formatNumber;
const methods = [
  { key: "baseline", label: "Historical average" },
  { key: "ml", label: "Machine learning (ML)" },
] as const;

function offsetDay(day: string, offset: number) {
  const date = new Date(day + "T00:00:00Z");
  date.setUTCDate(date.getUTCDate() + offset);
  return date.toISOString().slice(0, 10);
}

export function Forecasting() {
  const items = useResource<Inventory[]>("/inventory");
  const [sku, setSku] = useState("GLV-101");
  const [horizon, setHorizon] = useState(12);
  return <>
    <Panel title="Forecast settings">
      <div className="controls">
        <Resource result={items}>{rows => <label>Product<select value={sku} onChange={event => setSku(event.target.value)}>
          {rows.map(row => <option key={row.sku} value={row.sku}>{row.name}</option>)}
        </select></label>}</Resource>
        <label>Forecast horizon in days<select value={horizon} onChange={event => setHorizon(Number(event.target.value))}>
          {Array.from({ length: 28 }, (_, index) => <option key={index}>{index + 1}</option>)}
        </select></label>
      </div>
      <p>Choose a product to use its own demand history. Set the horizon to match your planning window. Each forecast and each historical testing period covers that many days.</p>
    </Panel>
    <ForecastResults key={sku + ":" + horizon} sku={sku} horizon={horizon} />
  </>;
}

function ForecastResults({sku, horizon}: {sku: string; horizon: number}) {
  const path = `/forecast/${encodeURIComponent(sku)}?horizon=${horizon}`;
  const forecast = useResource<Forecast>(path);
  const [updated, setUpdated] = useState<Forecast>();
  const [date, setDate] = useState<string>();
  const [from, setFrom] = useState("");
  const [through, setThrough] = useState("");
  const [correction, setCorrection] = useState<{
    date: string; original: number; corrected: number; before: Forecast;
  }>();
  const [reloadError, setReloadError] = useState("");

  async function readCorrectedForecast() {
    try {
      setUpdated(await api<Forecast>(path));
      setReloadError("");
    } catch {
      setReloadError("Demand was saved. The updated forecast could not be loaded.");
    }
  }

  return <div className="forecast-explainability"><Resource result={forecast}>{original => {
    const data = updated ?? original;
    const firstDate = data.history[0].day;
    const lastDate = data.history.at(-1)!.day;
    const start = offsetDay(lastDate, 1);
    const end = offsetDay(lastDate, data.horizon);
    const selected = data.history.find(row => row.day === date);
    const record = selected ?? data.history.at(-1)!;
    const visible = data.history.filter(row => (!from || row.day >= from) && (!through || row.day <= through));
    const tests = data.evaluation.map(row => ({
      ...row, end: offsetDay(row.day, data.horizon - 1),
      baselineError: Math.abs(row.actual - row.baseline), mlError: Math.abs(row.actual - row.ml),
    }));
    const firstTest = tests[0].day;
    const preferred = methods.find(method => method.key === data.preferred_by_mae)!;

    return <>
      <Panel title="Future Demand Forecast">
        <p><strong>{start} to {end}</strong> · {data.horizon} days · Predicted total units</p>
        <div className="metrics">{methods.map(({key, label}) =>
          <div className="metric" key={key}><strong>{format(data.forecast[key])}</strong>{label} prediction</div>)}</div>
        <p>Actual future demand is unknown. Prediction errors become available only after actual demand has been recorded.</p>
        <div className="decision-note">
          <p><strong>Historical average (moving average).</strong> Average the last 28 days available at the prediction date, then multiply by the horizon.</p>
          <p><strong>Machine learning (ML).</strong> A histogram gradient boosting regression model uses recent demand, demand a week earlier, and 7-day and 28-day averages to predict the period total.</p>
          <p>For this product, the baseline uses {data.history.slice(-28).reduce((sum, row) => sum + row.units, 0)} units across the latest 28 days. Divide by 28, then multiply by {data.horizon} days to get {format(data.forecast.baseline)} forecast units. Use both totals to assess stock needs over the planned period.</p>
        </div>
      </Panel>
      <Panel title="Forecasting Timeline">
        <ol className="forecast-timeline">
          <li><strong>First training window</strong><span>{firstDate} to {offsetDay(firstTest, -1)}</span></li>
          <li><strong>Historical testing periods</strong><span>{firstTest} to {tests.at(-1)!.end}</span></li>
          <li><strong>Last recorded demand</strong><span>{lastDate}</span></li>
          <li><strong>Future forecast</strong><span>{start} to {end}</span></li>
        </ol>
        <div className="decision-note">
          <p>Training data are earlier demand records used to learn patterns and calculate the moving average. Testing data are the actual demand totals recorded during each later test period.</p>
          <p>Backtesting simulates a forecast at each previous start date, using only information available before that date. The model training window expands for later periods. Earlier testing outcomes can be used for later training once they are known.</p>
        </div>
      </Panel>
      <Panel title="Historical Forecasting Accuracy">
        <p>{tests.length} historical testing periods of {data.horizon} days each. Lower errors indicate better historical accuracy and provide no guarantee of future performance.</p>
        <div className="metrics">{methods.map(({key, label}) =>
          <div className="metric" key={key}>
            <strong>{format(data.mae[key])}</strong>{label} MAE · units
            <p>RMSE {format(data.rmse[key])} units</p>
            {preferred.key === key && <span className="tag">Lowest historical MAE</span>}
          </div>)}</div>
        <p>Mean absolute error (MAE) is the average size of a miss. Root mean squared error (RMSE) gives larger misses more weight. Review both before selecting a planning estimate. A recent average can win when demand is stable, history is limited or a more complex model learns patterns that do not repeat.</p>
        <h3>Historical backtest: actual and predicted totals</h3>
        <p>Compare the actual line with both predictions across the same dates. The gap shows the size of the miss. Use the date control for exact values.</p>
        <Chart label="Actual and predicted totals for historical testing periods"
          pointLabels={tests.map(row => row.day + " to " + row.end)} axisLabel="Units per testing period"
          series={[
            {name:"Actual demand",colour:"#202426",values:tests.map(row => row.actual)},
            {name:"Moving average prediction",colour:"#965a37",values:tests.map(row => row.baseline)},
            {name:"ML prediction",colour:"#5e771c",values:tests.map(row => row.ml)},
          ]} />
        <Table heads={["Testing Period Start", "Testing Period End", "Actual Demand", "Moving Average Prediction",
          "Baseline Absolute Error", "ML Prediction", "ML Absolute Error"]}
          rows={[
            ...tests.map(row => [row.day, row.end, format(row.actual), format(row.baseline), format(row.baselineError),
              format(row.ml), format(row.mlError)]),
            [<strong>MAE</strong>, "", "", "", <strong>{format(data.mae.baseline)}</strong>,
              "", <strong>{format(data.mae.ml)}</strong>],
          ]} />
        <p>Start and end identify the testing dates. Actual Demand totals the recorded units. Moving Average Prediction and ML Prediction show each method's estimated total. Their error columns show the difference in units, ignoring direction. The final row averages each error column.</p>
        <p>In the first period, the baseline compared {format(tests[0].actual)} actual units with {format(tests[0].baseline)} predicted units, an absolute error of {format(tests[0].baselineError)} units.</p>
        <p>Absolute Error = |Actual Demand − Predicted Demand|</p>
        <p>MAE = Sum of Absolute Errors ÷ Number of Testing Periods</p>
        <p>RMSE = Square Root of the Mean Squared Errors</p>
        <details><summary>Work through the current MAE calculation</summary>
          {methods.map(({key,label}) => <p key={key}>{label}: ({tests.map(row =>
            format(key === "baseline" ? row.baselineError : row.mlError)).join(" + ")}) ÷ {tests.length} = {format(data.mae[key])} units.</p>)}
          <p>Intermediate values here are rounded to two decimals for display. The calculation uses the full precision of each error.</p>
        </details>
        <p>Inventory Intelligence uses the recent 28-day average and its own stock policy. Changing the forecast horizon or choosing a model here does not set the replenishment quantity.</p>
      </Panel>
      <Panel title="Recorded Daily Demand">
        <p>Display from and Display through limit the dates shown. Each plotted value is recorded daily demand in units. Scan for unusual demand before reviewing the predictions. These controls only change the chart view.</p>
        <div className="controls">
          <label>Display from <input type="date" value={from} onChange={event => setFrom(event.target.value)} /></label>
          <label>Display through <input type="date" value={through} onChange={event => setThrough(event.target.value)} /></label>
        </div>
        {visible.length ? <Chart label="Recorded demand by date" axisLabel="Units per day"
          pointLabels={visible.map(row => row.day)} series={[
            {name:"Actual demand",colour:"#965a37",values:visible.map(row => row.units)},
          ]} /> : <p>No historical records in this display range.</p>}
      </Panel>
      <Panel title="Correct Historical Demand">
        <p>Select a recorded date to see its existing actual demand. Enter the corrected whole-unit count and select Update Demand and Recalculate to save it and recompute forecasts and historical errors. Use this for a verified recording correction.</p>
        <Form run={async fields => {
          const corrected = Number(fields.get("units"));
          await mutate(`/forecast/${encodeURIComponent(sku)}/history`, {
            day: record.day, units: corrected, revision: data.revision,
          }, "PATCH");
          setCorrection({date:record.day, original:record.units, corrected, before:data});
          await readCorrectedForecast();
        }} success={reloadError ? "Demand saved." : "Demand saved. Future forecasts and historical accuracy metrics recalculated."}>
          <label>Historical record date
            <input type="date" value={date ?? record.day} onChange={event => setDate(event.target.value)}
              min={firstDate} max={lastDate} required />
          </label>
          <label>Existing actual demand <output>{record.units} units</output></label>
          <label>Corrected actual demand
            <input key={record.day + ":" + data.revision} name="units" type="number" min="0" max="1000000" step="1"
              required defaultValue={record.units} />
          </label>
          <button disabled={Boolean(reloadError)}>Update Demand and Recalculate</button>
        </Form>
        {reloadError && <p role="alert">{reloadError} <button onClick={readCorrectedForecast}>Retry forecast</button></p>}
        {correction && !reloadError && updated && <>
          <h3>Before and after · {correction.date}</h3>
          <Table heads={["Measure", "Previous", "Updated", "Change (units)"]} rows={[
            changeRow("Actual demand on corrected date", correction.original, correction.corrected),
            ...(["forecast", "mae", "rmse"] as const).flatMap(metric => methods.map(({key,label}) =>
              changeRow(`${label} · ${metric === "forecast" ? "future forecast" : "historical " + metric.toUpperCase()}`,
                correction.before[metric][key], updated[metric][key]))),
          ]} />
          <p>Previous and Updated are the values immediately before and after the save. Change is Updated minus Previous, before display rounding. Some measures may stay the same.</p>
        </>}
      </Panel>
    </>;
  }}</Resource></div>;
}

function changeRow(label: string, before: number, after: number) {
  const change = format(after - before);
  return [label, format(before), format(after), after > before && change !== "0" ? "+" + change : change.replace(/^-0$/, "0")];
}
