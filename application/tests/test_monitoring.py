import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

from application.backend.main import app


class MonitoringTest(unittest.TestCase):
    def test_live_readings_and_review(self):
        folder = self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ, {"SCIQ_DB_PATH": str(Path(folder) / "test.sqlite")}))
        client = self.enterContext(TestClient(app))
        path = "/monitoring/equipment/CV-T"
        self.assertEqual(client.put(path, json={"name": "Test conveyor", "active": True}).status_code, 200)
        readings = path + "/readings"
        self.assertEqual(client.post(readings, json={"temperature": 900, "vibration": 2.5, "current": 10}).status_code, 422)
        normal = client.post(readings, json={"temperature": 60, "vibration": 2.5, "current": 10})
        self.assertEqual(normal.status_code, 201)
        self.assertFalse(normal.json()["abnormal"])
        payload = {"temperature": 79, "vibration": 6.1, "current": 17}
        self.assertTrue(client.post(readings, json=payload).json()["abnormal"])
        self.assertEqual(client.post(readings, json=payload).status_code, 201)
        result = client.get("/monitoring").json()
        self.assertEqual(len(result["readings"]), 3)
        self.assertEqual(len(result["alerts"]), 1)
        alert_path = "/monitoring/alerts/" + str(result["alerts"][0]["id"])
        self.assertEqual(client.post(alert_path, json={"status": "resolved", "findings": "Inspected"}).status_code, 409)
        for status in ("acknowledged", "investigating", "resolved"):
            self.assertEqual(client.post(alert_path, json={"status": status, "findings": "Inspected"}).status_code, 200)
        self.assertEqual(client.put(path, json={"name": "Test conveyor", "active": False}).status_code, 200)
        self.assertEqual(client.post(readings, json=payload).status_code, 409)
