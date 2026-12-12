"""Run with python -m unittest discover -s tests -v from Day 5."""
from pathlib import Path
import sqlite3
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from application import integrations
from application.main import app
from application.repository import database


class WorkflowTest(unittest.TestCase):
    def setUp(self):
        temp = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict("os.environ", {"E360_DB_PATH": str(Path(temp)/"test.sqlite"), "E360_OLLAMA":"0"}))
        self.client = self.enterContext(TestClient(app))
        self.fields = dict(case_id="E360-001", sku="GLV-101", quantity=100, order_sen=1200000,
                           cost_sen=800000, requested_date="2026-12-18", contract_ref="DEMO",
                           required_staff=3, mode="FIXTURE")

    def create(self, **extra):
        response = self.client.post("/api/cases", json={**self.fields, **extra})
        self.assertEqual(response.status_code, 201, response.text)
        return response.json()

    def action(self, name, rev=2, **values):
        return self.client.post(f"/api/cases/E360-001/{name}", json={"revision":rev, **values})

    def assess(self):
        response = self.action("assess", rev=1)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def decide(self, outcome="APPROVED_SIMULATED", rev=2):
        return self.action("decision", rev, actor="Demo manager", reason="Reviewed record",
                           outcome=outcome, request_id="example")

    def test_approve_duplicate_and_persistence(self):
        self.create()
        self.assertEqual(self.assess()["case"]["state"], "NEEDS_REVIEW")
        self.assertEqual(self.decide().status_code, 409)
        self.assertEqual(self.action("reviews", actor="Demo legal", outcome="PASS", reason="Synthetic clause confirmed")
                         .json()["case"]["state"], "READY_FOR_APPROVAL")
        self.assertEqual(self.decide().json()["case"]["state"], "APPROVED_SIMULATED")
        self.assertEqual(self.decide().status_code, 409)
        with TestClient(app) as reopened:
            snap = reopened.get("/api/cases/E360-001").json()
            self.assertEqual(len(snap["decisions"]), 1)
            self.assertEqual(snap["audit_events"][0]["action"], "APPROVED_SIMULATED")

    def test_source_probe_uses_configured_customer_port(self):
        with patch.dict("os.environ", {"E360_CRM_PORT": "3113"}):
            with patch.object(integrations, "request_json", return_value={"status": "ok"}) as request:
                result = self.client.get("/api/sources")
        self.assertEqual(result.status_code, 200)
        checked = [call.args[0] for call in request.call_args_list]
        self.assertIn("http://127.0.0.1:3113/health", checked)
        self.assertNotIn("http://127.0.0.1:3103/health", checked)

    def test_system_health_distinguishes_reachability_and_model_readiness(self):
        def request(url):
            if url.endswith("/api/tags"):
                return {"models": []}
            if url.endswith("/healthz"):
                raise OSError("Unavailable")
            return {"status": "ok"}

        with patch.object(integrations, "request_json", side_effect=request):
            response = self.client.get("/api/system-health")
        self.assertEqual(response.status_code, 200)
        statuses = {item["source"]: item for item in response.json()}
        self.assertEqual(len(statuses), 6)
        self.assertEqual(statuses["Sales"]["mode"], "LIVE")
        self.assertFalse(statuses["Ollama"]["payload"]["model_installed"])
        self.assertEqual(statuses["n8n"]["mode"], "UNAVAILABLE")

    def test_reject(self):
        self.create()
        self.assess()
        self.assertEqual(self.decide("REJECTED").json()["case"]["state"], "REJECTED")

    def assert_gate(self, fixture, gate, expected):
        self.create(scenario=fixture)
        result = {g["gate_name"]:g["result"] for g in self.assess()["gates"]}
        self.assertEqual(result[gate], expected)
        self.assertEqual(self.decide().status_code, 409)

    def test_stock_short(self):
        self.assert_gate("stock_short", "Stock", "FAIL")

    def test_budget_short(self):
        self.assert_gate("budget_short", "Budget", "FAIL")

    def test_staff_missing(self):
        self.assert_gate("staff_missing", "Staffing", "UNKNOWN")

    def test_invalid_and_stale(self):
        self.assertEqual(self.client.post("/api/cases", json={**self.fields, "quantity":0}).status_code, 422)
        self.create()
        self.assess()
        update = {k:v for k,v in self.fields.items() if k != "case_id"}
        self.assertEqual(self.client.patch("/api/cases/E360-001", json={**update, "revision":2}).status_code, 200)
        self.assertEqual(self.decide().status_code, 409)

    def test_unavailable_timeout(self):
        self.create(mode="LIVE")
        with patch.object(integrations, "request_json", side_effect=TimeoutError) as http:
            snap = self.assess()
        self.assertEqual(http.call_count, 4)
        self.assertTrue(all(item["mode"] == "UNAVAILABLE" for item in snap["evidence"]))
        self.assertEqual(self.decide().status_code, 409)

    def test_malformed_response(self):
        self.create(mode="LIVE")
        with patch.object(integrations, "request_json", return_value={"invalid":1}):
            snap = self.assess()
        self.assertTrue(all(item["mode"] == "UNAVAILABLE" for item in snap["evidence"]))

    def test_practice_outage_blocks_approval_without_touching_sources(self):
        self.create()
        with patch.object(integrations, "request_json") as http:
            snap = self.action("assess", rev=1, simulate_inventory_outage=True).json()
            http.assert_not_called()
        stock = next(item for item in snap["evidence"] if item["source"] == "Supply Chain")
        self.assertEqual(stock["mode"], "UNAVAILABLE")
        self.assertIn("practice only", stock["error"])
        self.assertEqual(next(g["result"] for g in snap["gates"] if g["gate_name"] == "Stock"), "UNKNOWN")
        self.assertEqual(self.decide().status_code, 409)

    def test_live_cannot_simulate_source_outage(self):
        self.create(mode="LIVE")
        self.assertEqual(self.action("assess", rev=1, simulate_inventory_outage=True).status_code, 409)

    def test_assistant_fallback_no_external_writes(self):
        with patch.object(integrations, "request_json") as http:
            self.create()
            self.assess()
            data = self.client.get("/api/cases/E360-001/summary").json()
            self.assertEqual(data["mode"], "Deterministic")
            self.assertEqual(len(data["citations"]), 4)
            self.decide("REJECTED")
            http.assert_not_called()

    def test_transaction_rollback_and_foreign_keys(self):
        self.create()
        self.assess()
        with patch("application.service.audit", side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.decide("REJECTED")
        with database() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM decisions").fetchone()[0],0)
            self.assertEqual(db.execute("SELECT state FROM cases").fetchone()[0],"NEEDS_REVIEW")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("INSERT INTO audit_events VALUES ('x','missing',1,'x','x','x','{}')")


if __name__ == "__main__":
    unittest.main()
