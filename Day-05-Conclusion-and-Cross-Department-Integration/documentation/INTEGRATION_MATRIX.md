# Verified integration matrix

All business records are synthetic. LIVE denotes successful HTTP retrieval. Results below were recorded on 10 December 2026 in live case E360-002.

| Step | Application and route | Result | Effect on readiness |
| --- | --- | --- | --- |
| 1 | Customer360 AI, 3103 GET /health | UNAVAILABLE during the test | Hub validates the entered order fields. The file-based prototype has no transactional order feed. |
| 2 | SupplyChain IQ, 8101 GET /inventory?search=GLV-101 | LIVE. 120 units on hand for exact SKU GLV-101. | Passed against 100 requested. This is a stock snapshot, not a reservation. |
| 3 | TalentMatch AI, 3102 GET /health | UNAVAILABLE during the test | Staffing is UNKNOWN. A health result or aggregate forecast cannot establish availability for a case. |
| 4 | FinGuard AI, 8104 GET /api/records?period=2026-12 | LIVE. Operations allocation 5,838,965 sen, posted expense 5,837,765 sen, variance 1,200 sen. | MYR 12 available against MYR 8,000 required, so Budget FAIL. No matching contract reference and explicit human review remains mandatory. |
| 5 | Enterprise360 AI, 3105 POST /api/cases/E360-002/assess | Live-source assessment written locally | BLOCKED. The separate fixture case E360-001 passed after human review. |

The monthly Operations balance is a nominal posted-expense measure. It has no information about future commitments and does not authorise a payment. Optional Ollama inference was not exercised in this release; the deterministic fallback was verified.
