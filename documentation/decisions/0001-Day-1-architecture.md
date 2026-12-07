# ADR 0001 / Local-first application architecture

Status: proposed. This decision record applies to the future application.

| Decision | Rationale and trade-off |
|---|---|
| Next.js with FastAPI | A typed React UI pairs with Python modelling libraries through explicit REST contracts. Two runtimes require coordinated versioning. |
| SQLite initially | A single-file transactional database reduces local setup. Reassess when concurrent writes or multi-instance deployment become a requirement. |
| Baseline plus ML | A moving-average benchmark exposes whether extra model complexity earns its cost on matched future periods. |
| OR-Tools | A solver represents capacity and time explicitly. Report feasible incumbents, time limits and constraints. |
| Ollama provider | Local inference supports privacy and avoids an API subscription. Model quality, latency and memory are acceptance gates. |
| n8n orchestration | Trigger and wait steps make handoffs visible. FastAPI retains authoritative state and idempotency. |
| Procurement approval | Human review addresses stale data, exceptions and accountability. Record simulated decisions only. |
