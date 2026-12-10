# Final website verification · 10 December 2026

All five applications responded with HTTP 200 during the walkthrough. Data sources remain synthetic. This is a local demonstration with read-only departmental integrations.

| Website | Verified response | Evidence |
| --- | --- | --- |
| [SupplyChain IQ](http://127.0.0.1:3100/) | Next.js frontend 200, backend on 8101 | Exact inventory row GLV-101 contained 120 units on hand |
| [TalentMatch AI](http://127.0.0.1:3102/login) | Login page 200, SQLite-backed workforce route responded | Operations returned zero active records and zero approved leave for 18 December in the isolated seed. This is capacity context only. |
| [Customer360 AI](http://127.0.0.1:3103/) | Web prototype 200 and sales fixture route responded | 12 accounts, 12 opportunities and OP-201 in Discovery |
| [FinGuard AI](http://127.0.0.1:3104/) | Frontend 200 and finance API on 8104 responded | December Operations balance was 1,200 sen against 800,000 sen needed |
| [Enterprise360 AI](http://127.0.0.1:3105/) | Command centre 200 and API persisted decisions | Four source observations, gate evaluation, human review and simulated decision |

## Verified API routes

| Source | HTTP request | How Enterprise360 uses it |
| --- | --- | --- |
| Customer360 | GET http://127.0.0.1:3103/api/integrations/sales | Stores counts and example opportunity as live prototype context. Order completeness uses the facts entered in the hub. |
| SupplyChain | GET http://127.0.0.1:8101/inventory?search=GLV-101 | Stores inventory for the exact item and compares 120 on hand with 100 requested. |
| TalentMatch | GET http://127.0.0.1:3102/api/integrations/workforce?on=2026-12-18 | Stores aggregate Operations active headcount and approved leave for that date. The dataset provides no shift assignment. Staffing stays unknown until manually confirmed for the case. |
| FinGuard | GET http://127.0.0.1:8104/api/records?period=2026-12 | Stores the Operations posted-expense balance. Human contract review remains mandatory. |

The minimal Day 2 endpoint exposes aggregates without employee identifiers. The Day 3 endpoint reuses the existing fictional pipeline and customer fixtures. Both remain separate from transactional order and shift records.

## Live case, fixture approval and AI

The isolated **live E360-001** captured all four HTTP business-data responses. Stock passed. Staffing stayed unknown. Budget failed at MYR 12 available against MYR 8,000 required. Contract began pending. After a human contract review, approval still returned HTTP 409. A manager rejected the case and the audit recorded the decision. The separate **fixture E360-003** used the explicitly selected baseline values and passed human review and simulated approval in Chrome. The canonical walkthrough preserves the prior approved E360-001 and adds live E360-004 for comparison.

The installed Qwen 2.5 3B model returned an allowed case action with a valid stored evidence ID. An example was “Ask Finance to reconcile the budget or revise the estimated cost.” The application produces the list of unresolved gates from rules and validates the model’s bounded action and citations. Ollama cannot write case data or approve. The existing deterministic fallback passed the automated check. See the [actual prompt and raw response](../evidence/final-verification/actual-ollama.json) and [live workflow JSON](../evidence/final-verification/actual-ecosystem.json).

## Tests and limitations

- Enterprise360 automated suite, 10 passed. Error cases included insufficient stock and budget, missing staffing and contract review, simulated source timeouts, malformed data, stale revisions and duplicate decisions.
- TalentMatch regression, four passed and the optional departmental live-model test was skipped. Customer360 regression, three passed and its optional live-model test was skipped. The new departmental HTTP paths were verified against their running apps.
- Chrome exercised the live case, evidence drilldowns, Ollama output, audit, case creation, approval controls and the successful fixture. The responsive smoke check passed at 390 pixels. The canonical hub restart preserved the existing approved case.
- The pinned Day 2 and Day 3 multipart package was absent from the offline resolver. The local verification reused cached Jinja 3.1.6 and multipart 0.0.32 with the installed Python runtime. The repository dependency pins were preserved. No model or package was downloaded.
- No external business orders, payments or contract actions were executed. The portfolio’s PowerPoint and PDF were preserved for the separate slide review.

Use the [walkthrough and startup commands](USER_WALKTHROUGH.md) and the [evidence manifest](FINAL_VERIFICATION_EVIDENCE.md). The commit and CI run links are provided with the release handover so they refer to the actual pushed revision.
