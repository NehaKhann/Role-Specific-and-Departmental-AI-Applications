# Enterprise360 usability verification

The browser walkthrough used an isolated SQLite database, the local Ollama service and the four running departmental APIs. The canonical application database is preserved.

The successful practice case and the blocked live case use separate case IDs. In practice, the operator confirmed four staff, reassessed, asked Ollama for guidance, recorded a human contract review, approved the simulation and inspected the audit. In the live run, all four source observations arrived over HTTP. The budget was MYR 12 available against MYR 8,000 required and staffing was unconfirmed. The management approval option stayed disabled. A reassessment preserved the blockers, and the manager recorded a rejection.

The automated suite contains 12 tests, including fixture-only outage simulation and refusal to simulate an outage for a live case. Existing validation, approval, rejection, stale revisions, fallback, timeout, malformed evidence and transaction checks were exercised.

Chrome navigated all 11 destinations, found seven scenarios, verified quantity validation, exercised both journeys and the practice outage, and checked a 390-pixel viewport. The browser evidence is in execution order in [the usability evidence manifest](USABILITY_EVIDENCE.md).

After restarting the isolated hub, E360-001 remained APPROVED_SIMULATED and E360-002 remained REJECTED. The canonical hub was restarted separately and kept its existing approved fixture. Practice outage E360-003 is exercise evidence only. The captured API snapshots use isolated case references.

To reproduce browser acceptance, start an isolated hub on port 3115 with a fresh `E360_DB_PATH`, `E360_OLLAMA=1` and all four departmental APIs running. From Day 5 run:

```powershell
node tests/browser-usability.mjs 'C:/Program Files/Google/Chrome/Application/chrome.exe' evidence-local 'http://127.0.0.1:3115'
```

This test creates three cases and expects the verified synthetic stock and December budget datasets. It should never target the personal walkthrough database.
