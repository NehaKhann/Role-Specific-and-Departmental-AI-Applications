# Day 5 demo inputs and grounded Ollama prompt

## Canonical walkthrough

Open [Enterprise360 AI](http://127.0.0.1:3105/). Use canonical **E360-004** for the blocked live-source case and canonical **E360-001** for the preserved approved fixture. The separate isolated HTTP test used E360-001 and the successful isolated browser fixture used E360-003. The case IDs do not carry across databases.

Selectable case inputs are visible on slides 210 and 239.

```text
Stock-keeping unit: GLV-101 — safety gloves
Quantity: 100
Order revenue: MYR 12,000
Estimated cost: MYR 8,000
Requested date: 18 December 2026
Required staffing: 3
Contract reference: DEMO-C-001
```

For a separate baseline **FIXTURE** case, choose 120 units on hand, four staff available and MYR 10,000 available budget. In the tested workflow, the fixture case first needed human contract review and then management approval. The approval is simulated.

In **LIVE** mode, stock retrieval returned 120 and passed. Staffing remained unknown. The Finance balance was MYR 12 against MYR 8,000 required. A recorded contract review in the isolated live case did not override its budget or staffing blockers.

## Actual model prompt and response

From the case page select **Summarise evidence**. The hub sends a structured request whose prompt starts with the selectable text below, followed by JSON containing the option list, stored evidence and gate results.

```text
Choose one next action for the recorded failed or unknown checks. Use only the supplied facts. Cite evidence IDs and return JSON with action and citations.
```

One verified Qwen 2.5 3B action was “Ask Finance to reconcile the budget or revise the estimated cost.” The hub validated the action and evidence citation. It supplies deterministic guidance when inference is unavailable or invalid. See the [exact request, raw output and validated response](../evidence/final-verification/actual-ollama.json).
