"use client";

import { useState } from "react";
import { formatNumber, Form, mutate, Panel, percentage, Resource, Table, useResource } from "./common";
import type { AssistantAnswer, ProviderStatus, Supplier } from "./model";

export { Warehouse } from "./warehouse";

export { Routing } from "./routing";

export { Maintenance } from "./maintenance";

export function Suppliers() {
  const data = useResource<Supplier[]>("/suppliers");
  return <Panel title="Supplier comparison"><Resource result={data}>{rows => <Table
    heads={["Supplier", "Receipt lines", "On time in full", "Mean lead time", "Rejection rate", "Risk / 100"]}
    rows={rows.map(row => [row.supplier, row.samples, percentage(row.otif),
      formatNumber(row.lead_days) + " days", percentage(row.reject_rate), formatNumber(row.risk)])} />}</Resource>
    <p>Risk weights OTIF shortfall at 65%, rejected-unit rate relative to 10% at 25%, and mean lead-time excess above six days at 10%. Each component is capped at 100%.</p>
  </Panel>;
}

export { Logistics } from "./logistics";

export function AssistantView() {
  const status = useResource<ProviderStatus>("/assistant/status");
  const catalog = useResource<{sku: string; name: string}[]>("/inventory");
  const [answer, setAnswer] = useState<AssistantAnswer>();
  return <>
    <Panel title="Ask about operations">
      <Resource result={status}>{provider => <p>Model provider: {provider.provider ?? "not configured"}{provider.model && " (" + provider.model + ")"} · {provider.status === "available" ? "model listed by provider" : "unavailable"}</p>}</Resource>
      <Form run={async fields => {
        setAnswer(undefined);
        setAnswer(await mutate<AssistantAnswer>("/assistant", {
          question: String(fields.get("question")), sku: fields.get("sku") || null,
        }));
        status.refresh();
      }} success="Record lookup complete.">
        <label>Question<input className="question" name="question" required minLength={3} maxLength={500}
          list="operations-suggestions" defaultValue="Why are Industrial Safety Gloves flagged?" />
          <datalist id="operations-suggestions">
            {["Which products are at risk of running out?", "What is our current warehouse utilisation?",
              "Which deliveries require attention?", "Which vehicles are available?",
              "Which equipment requires inspection?", "Which suppliers have performance risks?"]
              .map(question => <option key={question} value={question} />)}
          </datalist></label>
        <Resource result={catalog}>{rows => <label>Optional SKU scope<select name="sku">
          <option value="">Use question to find a product</option>
          {rows.map(row => <option key={row.sku} value={row.sku}>{row.name}</option>)}
        </select></label>}</Resource>
        <button>Ask</button>
      </Form>
    </Panel>
    {answer && <Panel title={answer.mode === "live_inference" ? "Live model response" :
      answer.mode === "offline_facts" ? "Application data fallback" : "Assistant guidance"}>
      {answer.message && <p>{answer.message}</p>}
      {answer.mode === "missing_data" && !answer.message && <p>No matching operational records. Try a suggested question or an exact product name.</p>}
      {answer.recommendation && <p><strong>Answer for review:</strong> {answer.recommendation}</p>}
      {!!answer.source_ids?.length && <p>Model citations: {answer.source_ids.join(", ")}</p>}
      {answer.evidence?.map(evidence => <p key={evidence}>{evidence}</p>)}
      {!!answer.facts.length &&
        <Table heads={["Source record", "Name", "Application facts"]}
          rows={answer.facts.map(({id, name, ...fields}) => [id, name,
            Object.entries(fields).filter(([key]) => key !== "sku").map(([key, value]) =>
              key.replaceAll("_", " ") + ": " + (typeof value === "number" ? formatNumber(value) : value ?? "unavailable")).join(" · ")])} />}
      {answer.mode === "offline_facts" && <p>Read-only facts retrieved directly from the application. No model inference was used.</p>}
    </Panel>}
  </>;
}
