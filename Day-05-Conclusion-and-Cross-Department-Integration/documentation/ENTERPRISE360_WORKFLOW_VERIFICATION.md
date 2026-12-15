# Enterprise360 AI workflow verification

## Incident and fix

On the original site (port 3105), E360-008 was a revision 1 Practice draft with blank confirmed staffing, no evidence, gates, review or decision, and a single CREATED event. The displayed Pending steps agreed with the stored record. E360-009 had the identical order inputs, four staff saved, a contract review and approval at revision 3, then two further assessments. Its current revision 5 needs contract review. The audit establishes where those actions were stored. It cannot reconstruct every browser click from the earlier session.

The browser kept the active case only in JavaScript memory and lost it on refresh. Reopening a similarly titled case could lead to working on the wrong record. Separately, Assess readiness remained available after a decision, and each successful reassessment created a fresh revision without carrying forward its prior decision or contract clearance. The browser now restores the last selected case within the same tab by fetching its current server revision, disables assessment on closed cases, and gives a clearer HTTP error when a response cannot be parsed. An intentional edit still opens a draft, which may be assessed normally. Server checks, evidence modes and approval rules are intact. E360-008 and E360-009 were inspected read-only.

## Test results

- Fourteen Day 5 unittest cases passed. These cover stale revisions, approval and duplicate prevention, persistence, rejection, blockers, malformed and unavailable evidence, and transaction rollback.
- Chrome drove the complete workflow on port 3115 using a separate SQLite database. Practice case **E360-010** moved through draft, initial evaluation, staffing edit, reassessment, genuine Ollama summary, human clearance and **APPROVED_SIMULATED** at revision 4. A refresh restored the same case and report. Editing it opened a new draft, and reassessment at revision 6 required fresh clearance. The revision 4 approval remained in the audit history.
- Live case **E360-011** retrieved four LIVE records, was blocked, and was subsequently rejected. The independent practice outage produced an UNAVAILABLE stock source without stopping a department.
- The automated browser took approximately 0.29 s to display initial gates, 1.41 s from the post-staffing gate to the displayed Ollama result including navigation, and 3.54 s from initial assessment through the approval screenshot. These are automation timings, excluding speaker explanation and human typing.
- The main site on port 3105 served the patched browser asset and reported qwen2.5:3b installed and enabled. E360-001 is an existing approved practice backup on that port. The isolated verification IDs are separate and may overlap with unrelated IDs on port 3105.

| Live source | Endpoint queried | Observed result |
|---|---|---|
| Customer360 AI | http://127.0.0.1:3103/api/integrations/sales | 12 accounts and 12 opportunities. OP-201 was in Discovery. |
| SupplyChain IQ | http://127.0.0.1:8101/inventory?search=GLV-101 | 120 units on hand. No reservation. |
| TalentMatch AI | http://127.0.0.1:3102/api/integrations/workforce?on=2026-12-18 | 10 active Operations staff and one on approved leave. Case assignment still required. |
| FinGuard AI | http://127.0.0.1:8104/api/records?period=2026-12 | MYR 12 available against MYR 8,000 required. Human contract review is separate. |

All demonstration records are synthetic. LIVE describes the transport to a running local application. Snapshot values can change. A refresh restores the persisted case, gates, approvals and audit. The advisory AI response remains transient and can be requested again while the case has an assessment.

See the [panel demo guide](ENTERPRISE360_FINAL_PANEL_DEMO_GUIDE.md) and the [Chrome screenshots](../evidence/panel-workflow/).