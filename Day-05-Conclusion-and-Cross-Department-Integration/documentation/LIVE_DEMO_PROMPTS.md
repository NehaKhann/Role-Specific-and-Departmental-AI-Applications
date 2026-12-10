# Copyable synthetic demonstration inputs

```json
{"case_id":"E360-001","sku":"GLV-101","quantity":100,"order_sen":1200000,"cost_sen":800000,"requested_date":"2026-12-18","contract_ref":"DEMO-C-001","required_staff":3,"mode":"FIXTURE","scenario":"baseline"}
```

Expected fixture input is 120 units on hand, four staff and MYR 10,000 available. Use Demo legal reviewer with reason “Synthetic terms checked”, then Demo operations manager with reason “All current checks passed”. Test insufficient stock, insufficient budget and missing staffing in separate fixture cases. A live case uses real local API responses and may block.

Optional assistant prompt starts with the exact following text followed by JSON containing action options, evidence IDs, normalised facts and gates.

```text
Choose exactly one action and cite evidence IDs. Return JSON with action and citations.
```

Live Ollama is optional. The release verified the deterministic summary with evidence citations.
