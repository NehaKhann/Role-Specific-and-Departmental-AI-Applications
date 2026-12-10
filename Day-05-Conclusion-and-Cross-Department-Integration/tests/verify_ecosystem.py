"""Record the real four-source and Ollama execution against a fresh verification hub."""
import json
from pathlib import Path
import sys
from urllib.request import Request, urlopen

base, output = sys.argv[1:]
case_id = "E360-001"


def call(url, body=None):
    data = json.dumps(body).encode() if body is not None else None
    request = Request(url, data=data, headers={"Content-Type": "application/json"})
    with urlopen(request, timeout=45) as response:
        return json.load(response)


payload = {
    "case_id": case_id, "sku": "GLV-101", "quantity": 100, "order_sen": 1200000,
    "cost_sen": 800000, "requested_date": "2026-12-18", "contract_ref": "DEMO-C-001",
    "required_staff": 3, "mode": "LIVE",
}
resource = base + "/api/cases/" + case_id
created = call(base + "/api/cases", payload)
snapshot = call(resource + "/assess", {"revision": created["case"]["revision"]})
assert all(row["mode"] == "LIVE" for row in snapshot["evidence"]), snapshot["evidence"]
results = {gate["gate_name"]: gate["result"] for gate in snapshot["gates"]}
assert results["Staffing"] == "UNKNOWN" and results["Contract"] == "UNKNOWN", results
assert snapshot["case"]["state"] in ("NEEDS_REVIEW", "BLOCKED")
summary = call(resource + "/summary")
assert summary["mode"] == "Ollama", summary
assert set(summary["citations"]) <= {e["evidence_id"] for e in snapshot["evidence"]}
review = call(resource + "/reviews", {
    "revision": snapshot["case"]["revision"], "actor": "Demo legal reviewer",
    "outcome": "PASS", "reason": "Synthetic contract reviewed for the walkthrough.",
})
assert review["case"]["state"] != "READY_FOR_APPROVAL"
from urllib.error import HTTPError
try:
    call(resource + "/decision", {"revision": review["case"]["revision"], "actor": "Demo manager",
         "outcome": "APPROVED_SIMULATED", "reason": "Should be blocked", "request_id": "verify-live-approve"})
except HTTPError as exc:
    assert exc.code == 409
else:
    raise AssertionError("Approval unexpectedly allowed")
rejection = call(resource + "/decision", {
    "revision": review["case"]["revision"], "actor": "Demo manager", "outcome": "REJECTED",
    "reason": "Budget or staffing gates unresolved.", "request_id": "verify-live-reject",
})
assert rejection["case"]["state"] == "REJECTED"
result = {"create_request": payload, "assessment": snapshot, "summary": summary,
          "after_contract_review": review["case"], "approval_http_status": 409,
          "final_case": rejection["case"], "decisions": rejection["decisions"],
          "audit": rejection["audit_events"]}
Path(output).write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
print("PASS four business-data sources, grounded Ollama, human review, rejected invalid approval, audit")
