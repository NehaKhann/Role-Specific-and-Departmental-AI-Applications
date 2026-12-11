import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from application.backend.main import app
from application.backend.fleet import compare_fleet, FleetRequest


FLEET = {
    "demands": [3, 2, 4], "shift_minutes": 120,
    "fleet": [
        {"id": "A", "capacity": 4, "status": "assigned"},
        {"id": "B", "capacity": 4, "status": "assigned"},
        {"id": "C", "capacity": 6, "status": "available"},
        {"id": "M", "capacity": 999, "status": "maintenance"},
    ],
}


class SupportingToolsTest(unittest.TestCase):
    def setUp(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ, {"SCIQ_DB_PATH": str(Path(folder) / "demo.sqlite")}))
        self.client = self.enterContext(TestClient(app))

    def test_persisted_delivery_orders_drive_route_calculation(self):
        orders = [
            {"id": "D1", "name": "Test delivery", "x": 45, "y": 70, "demand": 3, "selected": True},
            {"id": "D2", "name": "Excluded shipment", "x": 40, "y": 70, "demand": 90, "selected": False},
        ]
        inputs = {**FLEET, "orders": orders}
        self.assertEqual(self.client.put("/fleet-plans/inputs", json=inputs).status_code, 200)
        saved = self.client.get("/fleet-plans/inputs").json()
        plan = self.client.post("/fleet-plans", json=saved).json()["plans"][0]
        self.assertEqual((plan["status"], plan["demand"], plan["unassigned_demand"]), ("feasible", 3, 0))
        self.assertIn("Test delivery", plan["trips"][0]["stops"])
        self.assertNotIn("Excluded shipment", plan["trips"][0]["stops"])
        orders[0]["demand"] = 7
        self.assertEqual(self.client.put("/fleet-plans/inputs", json=inputs).status_code, 200)
        saved = self.client.get("/fleet-plans/inputs").json()
        alternative = self.client.post("/fleet-plans", json=saved).json()["plans"][0]
        self.assertNotEqual(alternative["status"], "feasible")
        self.assertEqual(alternative["unassigned_demand"], 7)

    def test_fleet_plan_recovery_and_simulated_selection(self):
        results = self.client.post("/fleet-plans", json=FLEET).json()
        self.assertEqual(results["plans"][0]["status"], "infeasible")
        self.assertIsNone(results["selected"])
        alternatives = [plan for plan in results["plans"] if plan["status"] == "feasible"]
        self.assertTrue(alternatives)
        for plan in alternatives:
            self.assertEqual(sum(trip["load"] for trip in plan["trips"]), 9)
            self.assertTrue(all(trip["vehicle"] != "M" and trip["load"] <= trip["capacity"] for trip in plan["trips"]))
            self.assertAlmostEqual(plan["capacity_utilisation"], round(900 / plan["capacity"], 2))
        chosen = alternatives[0]["id"]
        saved = self.client.post("/fleet-plans", json={**FLEET, "select": chosen})
        self.assertEqual(saved.status_code, 200)
        persisted = self.client.get("/fleet-plans/selection").json()
        self.assertEqual(persisted["plan"]["id"], chosen)
        self.assertTrue(persisted["simulated"])
        self.assertEqual(self.client.post("/fleet-plans", json={**FLEET, "select": "Assigned fleet"}).status_code, 409)

    def test_demand_changes_and_invalid_values(self):
        self.assertEqual(self.client.post("/fleet-plans", json={**FLEET, "demands": [-1, 2, 4]}).status_code, 422)
        self.assertEqual(self.client.post("/fleet-plans", json={**FLEET, "fleet": [FLEET["fleet"][0]] * 2}).status_code, 422)
        self.assertEqual(self.client.post("/fleet-plans", json={**FLEET, "demands": [0, 0, 0]}).json()["plans"][0]["status"], "no_demand")

    def test_native_solver_when_supported(self):
        try:
            from ortools.constraint_solver import pywrapcp
        except (ImportError, OSError):
            if os.environ.get("SCIQ_REQUIRE_NATIVE_ROUTING") == "1":
                self.fail("Native OR-Tools is required for this job.")
            self.skipTest("Native OR-Tools unavailable on this host.")
        self.assertTrue(hasattr(pywrapcp, "RoutingModel"))
        plans = compare_fleet(FleetRequest.model_validate(FLEET))
        self.assertTrue(any(plan.get("engine") == "ortools" and plan["status"] == "feasible" for plan in plans))

    def test_n8n_feed_requires_opt_in_and_bearer(self):
        with patch.dict(os.environ, {"SCIQ_N8N_TOKEN": ""}):
            self.assertEqual(self.client.get("/integrations/n8n/feed/1").status_code, 503)
        token = "t" * 36
        with patch.dict(os.environ, {"SCIQ_N8N_TOKEN": token}):
            self.assertEqual(self.client.get("/integrations/n8n/feed/1").status_code, 401)
            response = self.client.post("/proposals", json={"sku": "GLV-101", "revision": 0})
            self.assertEqual(response.status_code, 201)
            path = "/integrations/n8n/feed/" + str(response.json()["id"])
            event = self.client.get(path, headers={"Authorization": "Bearer " + token})
            self.assertEqual(event.status_code, 200)
            self.assertEqual(event.json()["delivery"], "authenticated_pull")
            self.assertTrue(event.json()["simulated"])
