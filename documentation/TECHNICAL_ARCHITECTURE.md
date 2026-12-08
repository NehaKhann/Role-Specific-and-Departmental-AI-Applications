# Technical architecture

Slides 38–44 present the initial architecture proposal. The Batch 01 implementation and its differences are recorded in [ADR 0002](decisions/0002-batch-01-runtime.md). The running API exposes its actual routes at http://127.0.0.1:8101/docs. The future endpoints and roles below remain the architectural roadmap.

```mermaid
flowchart LR
  UI[Next.js / React / TypeScript] <-->|REST| API[FastAPI]
  API <--> DB[(SQLite)]
  API --> ML[pandas / NumPy / scikit-learn]
  API --> ROUTE[OR-Tools]
  API <-->|Authenticated review events| N8N[n8n]
  API --> PROVIDER[LLM provider interface]
  PROVIDER --> OLLAMA[Ollama]
  PROVIDER --> CLOUD[Optional cloud LLM]
  PROVIDER --> FACTS[Deterministic facts fallback]
```

Use Tailwind CSS and Recharts for the interface. Bound compute jobs, version results and present their freshness. Cloud inference requires opt-in and allows only scoped data. The core decision workflow remains available without paid inference.

## Data and REST contracts

Use SKU/site keys for demand and inventory, PO line keys for supplier performance, stop and shipment keys for routing and visibility, and asset keys for maintenance. Persist event and ingestion times, units, as-of snapshots, source revision and audit actor. Use foreign keys and transactional updates.

| Proposed endpoint | Contract |
|---|---|
| GET /inventory | Return available stock, position, units and as-of timestamp. |
| POST /forecast-runs | Validate SKU/site and cutoff, return run ID and status. |
| POST /route-runs | Validate nodes, matrix, demands and constraints, return job ID. |
| POST /reorder-proposals/{id}/decisions | Require role, revision, rationale and idempotency key. |
| POST /assistant/answers | Scope reads by actor and return facts, recommendations, source IDs and provider status. |

Use 422 for invalid input, 403 for insufficient privilege and 409 for conflicting or stale decisions. Record decision and audit event together. A development n8n workflow authenticates to the API, retries transient failures with a bounded policy and leaves permanent failures for operator review.

## Methods and evaluation

Forecast direct 12-day totals with a trailing 28-day mean baseline and proposed HistGradientBoostingRegressor. Use lagged history and shifted rolling means with known calendar drivers. Score MAE and bias on common origins with training label windows ending before validation. Calibrate intervals on earlier residuals and check coverage on later data. The slide chart is arithmetic using hand-authored values.

Route distances and times can be directed. Use demands, vehicle capacities, service time and time windows. Compare costs under equivalent coverage and verify every assignment and cumulative quantity independently. For equipment, compare rules and Isolation Forest for anomalies, then use a supervised horizon only where event labels support it. Track false alarms, lead time and review outcome.

## Local inference plan

Inspect installed model inventory, RAM, VRAM, disk and Docker before an install. Native Windows Ollama can reuse an existing host installation and avoids a container image transfer. Docker may align with a containerised stack if the image, persistent model volume and GPU passthrough are already available. Measure operation with a suitable installed model first. If none is available and transfer is approved, start with quantised Qwen2.5 1.5B, listed at about 986 MB, and evaluate 3B, listed at 1.9 GB, only if quality and memory allow. Start with 2K–4K context and measure KV cache, latency and GPU headroom. The 6 GB capacity alone does not establish a practical context limit. Use the deterministic facts view when inference is unavailable.

Verify factual IDs and quantities against retrieved records. Bound payloads, time out provider calls and fail closed on inaccessible or missing records. Keep the assistant read-only.

## Supporting tools milestone

The milestone records the verified Colab routing evidence, website fleet simulation, scoped live Ollama inference, and remaining authenticated n8n verification. [Milestone record](SUPPORTING_TOOLS_MILESTONE.md).
