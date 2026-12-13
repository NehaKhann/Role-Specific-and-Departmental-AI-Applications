"""Synthetic-data integration tests using an isolated SQLite database."""

import os
import tempfile
import unittest
from unittest.mock import patch

from fastapi.testclient import TestClient

from application.backend.analytics import DEMANDS, DISTANCES
from application.backend.db import database, initialise
from application.backend.main import app
from application.backend.providers import Assistant


class ApplicationTest(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ, {"SCIQ_DB_PATH": f"{folder}/test.sqlite", "SCIQ_OLLAMA_MODEL": ""}))
        self.client = self.enterContext(TestClient(app))

    def get(self, url):
        response = self.client.get(url)
        self.assertEqual(response.status_code, 200, response.text)
        return response.json()

    def item(self):
        return self.get("/inventory?search=GLV-101")[0]

    def proposal(self, sku="GLV-101", revision=0):
        return self.client.post("/proposals", json={"sku": sku, "revision": revision})

    def test_fixtures_idempotent_and_dashboard_data(self):
        initialise()
        with database() as db:
            self.assertEqual(db.execute("SELECT COUNT(*) FROM products").fetchone()[0], 4)
            self.assertEqual(db.execute("SELECT COUNT(*) FROM demand").fetchone()[0], 784)
        dashboard = self.get("/dashboard")
        self.assertEqual(len(dashboard["demand"]), 28)
        self.assertEqual(len(dashboard["shipments"]), 3)
        self.assertEqual(len(dashboard["suppliers"]), 3)
        self.assertEqual(len(dashboard["maintenance"]), 3)
        self.assertEqual(len(self.get("/warehouse")), 3)
        item = self.item()
        self.assertEqual((item["stock"], item["reorder_point"], item["target"], item["suggested"]),
                         (120, 200, 270, 150))
        self.assertEqual(self.get("/inventory?search=unmatched"), [])

    def test_forecast_reproducibility_and_shared_demand_edit(self):
        forecast = self.get("/forecast/GLV-101?horizon=12")
        self.assertEqual(forecast, self.get("/forecast/GLV-101?horizon=12"))
        self.assertEqual(forecast["forecast"]["baseline"], 210)
        self.assertEqual(len(forecast["evaluation"]), 4)
        for method in ("baseline", "ml"):
            errors = [abs(row[method] - row["actual"]) for row in forecast["evaluation"]]
            self.assertAlmostEqual(forecast["mae"][method], sum(errors)/4, delta=1e-10)
        self.assertEqual(self.get("/forecast/GLV-101?horizon=28")["horizon"], 28)
        self.assertEqual(self.client.get("/forecast/GLV-101?horizon=29").status_code, 422)
        previous = forecast["history"][-1]
        update = self.client.patch("/forecast/GLV-101/history", json={
            "day": previous["day"], "units": previous["units"] + 28, "revision": 0,
        })
        self.assertEqual(update.status_code, 200)
        corrected = self.get("/forecast/GLV-101")
        self.assertEqual(corrected["forecast"]["baseline"], 222)
        self.assertEqual((previous["day"], previous["units"]), ("2026-09-30", 17))
        self.assertEqual(corrected["history"][-1]["units"], 45)
        self.assertEqual((forecast["evaluation"][-1]["actual"], corrected["evaluation"][-1]["actual"]), (218, 246))
        self.assertAlmostEqual(abs(forecast["evaluation"][-1]["baseline"] - 218), 13.57, places=2)
        self.assertAlmostEqual(abs(corrected["evaluation"][-1]["baseline"] - 246), 41.57, places=2)
        for method, before, after in (("baseline", 6.61, 13.61), ("ml", 9.16, 16.16)):
            self.assertAlmostEqual(forecast["mae"][method], before, places=2)
            self.assertAlmostEqual(corrected["mae"][method], after, places=2)
            errors = [row[method] - row["actual"] for row in corrected["evaluation"]]
            self.assertAlmostEqual(corrected["rmse"][method], (sum(error**2 for error in errors) / 4)**.5, places=10)
        self.assertEqual(self.item()["suggested"], 162)

    def test_approval_idempotency_and_persistence(self):
        first = self.proposal()
        self.assertEqual(first.status_code, 201)
        proposal = first.json()
        self.assertEqual(proposal["id"], self.proposal().json()["id"])
        path = f"/proposals/{proposal['id']}/decision"
        decision = {"action": "approved", "reason": "Confirmed synthetic allocation"}
        self.assertEqual(self.client.post(path, json=decision).status_code, 200)
        self.assertEqual(self.client.post(path, json=decision).status_code, 409)
        initialise()
        state = self.get("/proposals")
        self.assertEqual([row["event"] for row in state["audit"]], ["approved", "created"])
        self.assertEqual(state["items"][0]["status"], "approved")
        self.assertEqual(self.item()["stock"], 120)
        self.assertEqual(self.get(f"/integrations/n8n/proposals/{proposal['id']}")["event"], "reorder.approved")

    def test_stock_validation_and_stale_decision(self):
        proposal_id = self.proposal().json()["id"]
        self.assertEqual(self.client.patch("/inventory/GLV-101", json={"units": -1, "revision": 0}).status_code, 422)
        self.assertEqual(self.client.patch("/inventory/GLV-101", json={"units": 220, "revision": 0}).status_code, 200)
        self.assertEqual(self.item()["suggested"], 0)
        self.assertEqual(self.proposal(revision=1).status_code, 409)
        self.assertEqual(self.client.patch("/inventory/GLV-101", json={"units": 130, "revision": 0}).status_code, 409)
        self.assertEqual(self.client.post(f"/proposals/{proposal_id}/decision",
                         json={"action": "rejected", "reason": "Outdated stock"}).status_code, 409)
        self.assertEqual(self.get("/proposals")["items"][0]["status"], "stale")

    def test_rejection_and_route_feasibility(self):
        proposal_id = self.proposal().json()["id"]
        self.assertEqual(self.client.post(f"/proposals/{proposal_id}/decision",
                         json={"action": "rejected", "reason": "Synthetic alternative"}).json()["status"], "rejected")
        route = self.get("/routes")
        self.assertEqual(route["status"], "feasible")
        self.assertEqual(sorted(route["route"][1:-1]), [1, 2, 3])
        self.assertEqual(route["route"][0], route["route"][-1])
        self.assertLessEqual(sum(DEMANDS[index] for index in route["route"]), 10)
        distance = sum(DISTANCES[a][b] for a, b in zip(route["route"], route["route"][1:]))
        self.assertEqual(route["distance_km"], distance)
        self.assertLessEqual(distance, route["baseline_km"])
        self.assertEqual(self.get("/routes?capacity=8")["status"], "no_solution")
        self.assertEqual(self.get("/routes?shift_minutes=70")["status"], "no_solution")

    def test_equipment_holdout_and_shipment_business_rules(self):
        results = self.get("/maintenance")
        self.assertEqual(len(results), 3)
        for row in results:
            self.assertEqual(row["test"]["samples"], 25)
            self.assertGreater(row["test"]["injected"], 0)
            self.assertLessEqual(row["test"]["true_positive"], row["test"]["injected"])
        url = "/shipments/SHP-410/events"
        event = {"status": "delivered", "at": "2026-10-01T13:00:00", "detail": "Synthetic arrival"}
        self.assertEqual(self.client.post(url, json={**event, "at": "2026-09-29T08:00:00"}).status_code, 409)
        self.assertEqual(self.client.post(url, json=event).status_code, 201)
        self.assertEqual(self.client.post(url, json=event).status_code, 409)
        shipment = next(row for row in self.get("/shipments") if row["id"] == "SHP-410")
        self.assertTrue(shipment["delayed"])
        self.assertEqual(shipment["events"][-1]["status"], "delivered")

    def test_native_ortools_required_for_solver_acceptance(self):
        try:
            from ortools.constraint_solver import pywrapcp
        except (ImportError, OSError) as error:
            self.skipTest(f"Native OR-Tools unavailable: {error}")
        self.assertTrue(hasattr(pywrapcp, "RoutingModel"))
        self.assertEqual(self.get("/routes")["engine"], "ortools")

    def test_assistant_reads_real_fixture_and_abstains(self):
        self.assertEqual(self.get("/assistant/status")["status"], "unavailable")
        client = self.client
        reply = client.post("/assistant", json={"question": "How many Industrial Safety Gloves?"}).json()
        self.assertEqual(reply["mode"], "offline_facts")
        self.assertEqual(reply["facts"][0]["stock"], self.item()["stock"])
        self.assertEqual(client.post("/assistant", json={"question": "How many unknown widgets?"}).json()["mode"],
                         "missing_data")

    def test_assistant_inventory_evidence_and_read_only_boundaries(self):
        client = self.client
        stock = self.item()
        evidence = client.post("/assistant", json={
            "question": "Explain the replenishment quantity step by step.", "sku": stock["sku"]
        }).json()
        self.assertEqual(evidence["facts"][0]["target"], stock["target"])
        self.assertEqual(evidence["facts"][0]["position"], stock["position"])
        self.assertIn(f"= {stock['suggested']} units", evidence["evidence"][0])

        for question, mode in (
            ("Can you approve and place the replenishment order automatically?", "advisory_boundary"),
            ("What is the exact market price of Industrial Safety Gloves next month?", "missing_data"),
        ):
            reply = client.post("/assistant", json={"question": question, "sku": stock["sku"]}).json()
            self.assertEqual(reply["mode"], mode)
            self.assertEqual(reply["facts"], [])
            self.assertTrue(reply["message"])

        equipment = client.post("/assistant", json={
            "question": "Which warehouse equipment requires maintenance inspection?"
        }).json()["facts"]
        self.assertTrue(equipment)
        self.assertTrue(all(row["id"].startswith("equipment:") and row["risk"] == "Inspect"
                            for row in equipment))

    def test_rejects_unsupported_model_source(self):
        class InvalidProvider:
            name = "fixture"

            def answer(self, question, records):
                return {"source_ids": ["invented"], "recommendation": "Invalid source"}

        self.assertEqual(Assistant(InvalidProvider()).answer("test", [{"id": "a"}])["mode"], "offline_facts")


if __name__ == "__main__":
    unittest.main()
