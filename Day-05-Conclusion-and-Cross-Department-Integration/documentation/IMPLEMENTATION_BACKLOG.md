# Implementation backlog and acceptance criteria

1. **Case and persistence.** Create and revise E360-001 from the planned fields. Verify strict quantity validation, integer sen, the SQLite foreign keys and persistence after restart.
2. **Departmental contracts.** Confirm the exact stock record and budget fields with local read-only HTTP calls. Health checks report service reachability. Confirm staffing from case-specific data and avoid converting forecast figures into staffing commitments.
3. **Gates and workflow.** Test 120 and 80 units against a request for 100. Test four and missing staffing against three required, and MYR 10,000 and MYR 6,000 available against MYR 8,000 required. Contract pending, a stale revision and failed source reads must prevent approval.
4. **Reviews and audit.** Record one simulated decision per revision. Test explicit rejection, duplicate submit and transaction rollback. Confirm no departmental writes or external side effects.
5. **Website and AI.** Verify the dashboard and case detail in a real browser. Test safe Ollama summaries and deterministic fallback. Verify both use current evidence and cannot affect gates.
6. **Release evidence.** Record browser captures and actual request/response traces for success, rejection and outage. Compare architecture documents with source and database structure, then update slides 238–247 with verified evidence.

No implementation task in this backlog is marked as passed based on Phase 1 design.
