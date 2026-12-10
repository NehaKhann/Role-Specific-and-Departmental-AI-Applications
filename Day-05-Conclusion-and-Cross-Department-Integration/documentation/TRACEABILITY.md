# Requirements traceability

All implementation tests are planned for the next phase. The route names in this matrix are proposed hub interfaces, except where an existing source route is identified in the architecture decisions.

| Problem / requirement | Proposed design and technology | Module and contract or entity | Acceptance test | Evidence status | Slides |
| --- | --- | --- | --- | --- | --- |
| Lost or incomplete requests · R01 | FastAPI validation and SQLite case model | Cases, POST /api/cases, PATCH /api/cases/{id} | E360-001 persists after restart. Non-positive quantity is rejected. | Design | 210, 219, 228–229, 239 |
| Records scattered across systems · R02 | Read-only HTTP adapters with evidence snapshots | Sources and evidence, POST /api/cases/{id}/assess | Verify actual endpoints, distinguish health from business records and label transport and data separately. | Routes inspected | 221–227, 240–242 |
| Unproven readiness · R03 | Deterministic gates for order, stock, staffing, budget and contract | Gate service and gates table | 80 stock blocks a 100-unit order. Missing staffing stays unknown. Contract remains pending before review. | Design | 214–216, 233, 241–243 |
| Decisions disconnected from evidence · R04 | Revision validation, human review and atomic SQLite writes | Reviews, decisions, audit events | Current passing case can be approved. Reject stale, duplicate and unauthorised transitions. | Design | 216, 229–230, 243–244 |
| Failures hidden by defaults · R05 | Timeouts, validated source data and explicit retry | Adapters and evidence provenance | Timeout and malformed response block approval when mandatory evidence is missing. | Design | 227, 235, 245, 247 |
| Managers lack a shared view · R06 | Jinja views of stored case and decision data | Dashboard, case detail and case audit | Compare visible counts and timelines to database records, including empty states. | Design | 213, 238, 244 |
| Model output may misstate facts · R07 | Optional Ollama summaries with evidence references and deterministic fallback | Grounded summary service | Incorrect evidence identifiers or insufficient context cannot alter gates or decisions. | Design | 232, 246 |
| Unverified outcomes · R08 | Unit, integration, persistence and browser checks | Tests and evidence manifest | Capture actual results for normal, exception and retry paths. Record failures and skips. | Design | 236, 245–247 |
