# Enterprise360 AI architecture decisions

## Decision 01 · One deployable hub with explicit module boundaries

The business need is a reviewable order decision across departments. Use a modular monolith for Day 5 so one local process owns workflow state and one SQLite transaction can record a decision and its audit event. Separate HTTP routes, application services, business rules, source adapters and persistence. A single coupled code path would make missing-source tests harder. Independently deployed Day 5 services would add operational overhead for this local demonstration.

Proposed deployment is FastAPI and Jinja on 127.0.0.1:3105. SQLite owns the hub’s cases, observations and decisions. Each department retains its own records; the hub never writes to departmental databases. This is a design, with deployment and operation to be verified in the next phase.

## Decision 02 · Reuse read-only interfaces according to their semantics

| Sequence | Source inspected | Relevant route | What the planned adapter can establish | Evidence limits |
| --- | --- | --- | --- | --- |
| 1 | Customer360 AI `application/app.py` | GET /health | Whether the prototype service is reachable | The UI operates on synthetic file-based data. Health does not prove order completeness. Enter order facts in the hub. |
| 2 | SupplyChain IQ `application/backend/main.py` | GET /inventory | Read an inventory row matching the exact stock-keeping unit | Validate available stock semantics and freshness. A read does not reserve inventory. |
| 3 | TalentMatch AI `application/app.py` | GET /health | Whether the HR service is reachable | Requires case-specific capacity evidence. Do not infer shift availability from aggregate workforce predictions. |
| 4 | FinGuard AI `app.py` | GET /api/health and GET /api/records | Health and candidate budget or contract records | Validate currency, budget period and reference matching against actual HTTP data. A document finding cannot clear a legal gate. |
| 5 | Enterprise360 AI | Proposed /api/cases routes | Evaluate criteria and record a simulated human decision | This is a proposed hub contract. |

Persist source identity, endpoint, timestamp, data classification and payload hash. Distinguish LIVE transport, FIXTURE mode and UNAVAILABLE sources. LIVE responses from a demo can still contain synthetic data. Handle unsupported, malformed and timed-out reads as unknown unless a separate fixture case was explicitly selected.

## Decision 03 · Case revision and approvals

Keep the order sequence Sales → Supply Chain → Human Resources → Finance, Legal and Compliance → Enterprise Decision Management. Apply PASS, FAIL or UNKNOWN for order completeness, stock, staffing, budget and contract review. Require an explicit human contract review and a manager’s decision. Reassess edited cases and refuse decisions against stale revisions. Idempotency protects retries and a unique case/revision constraint supplies a final persistence check.

## Decision 04 · Optional AI summaries

Only include allowlisted synthetic facts and immutable evidence identifiers in a prompt. Allow Ollama to summarise, with a deterministic status explanation when unavailable. Keep suggested wording out of approval logic. If evidence is insufficient, identify the missing observations and abstain from a conclusion.

## Decision 05 · Proposed database and transaction boundaries

The [proposed schema](proposed_schema.sql) is derived from the supplied technical SQL. The case owns evidence, gates, reviews, decisions and audit events. Each child links to one case, and each case can have zero or many of each child. A revision distinguishes evidence snapshots. Evidence records include a proposed source endpoint field. The supplied ERD is a conceptual view and includes optional direct gate-to-evidence linking; the proposed SQL groups gates and evidence by case and revision instead. If per-gate evidence linking is needed, validate that links point to evidence from the same case and revision before documenting it as implemented. On approval, persist the decision, update case state and record the audit event in one transaction. Fetch departmental sources outside that transaction, then compare the revision before persisting evidence.

## Technical references

The [diagram mapping](DIAGRAM_MAPPING.md) identifies the supplied views used in slides. The technical package includes additional notation for the entity–relationship and sequence diagrams, state machine, failure paths and business process flows. Phase 2 will reconcile source and deployment diagrams against implemented code and test evidence.
