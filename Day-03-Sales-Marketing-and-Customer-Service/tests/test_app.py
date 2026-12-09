import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"application"))
from app import MODULES, app
from ai import lead, sentiment, draft, support, weights

class Customer360Test(unittest.TestCase):
    def test_modules_and_server_validation(self):
        with TestClient(app) as client:
            for key in MODULES:
                self.assertEqual(client.get("/",params={"module":key}).status_code,200,key)
            self.assertEqual(client.get("/?module=unknown").status_code,404)
            self.assertEqual(client.post("/?module=scoring",data={"engagement":"900","visits":"8","fit":"80","days_idle":"2"}).status_code,422)
            self.assertEqual(client.post("/?module=pipeline").status_code,405)

    def test_model_outputs(self):
        self.assertGreater(lead([92,18,91,2])["probability"],lead([28,1,35,31])["probability"])
        self.assertEqual(sum(map(sum,weights("lead_model.json")["metrics"]["matrix"])),120)
        self.assertEqual(sentiment("Support was slow and frustrating. The update broke our exports.")["label"],"Negative")
        self.assertEqual(sentiment("qzxqzvvv")["label"],"Review needed")
        self.assertGreater(weights("sentiment_model.json")["metrics"]["test_size"],550)

    def test_citation_rejection(self):
        vectors=[[1,0]]+[[1,0]]+[[0,1]]*5
        with patch("ai.embed",return_value=vectors),patch("ai.ollama",return_value={"response":"Unsupported [CS-99]"}):
            self.assertFalse(support("Can I return hardware?")["generated"])

    @unittest.skipUnless(os.environ.get("C360_LIVE")=="1","Local Ollama opt-in")
    def test_ollama_drafting_and_retrieval(self):
        generated=draft("Email","warehouse managers","Invite staff to an inventory webinar.")
        self.assertTrue(generated["text"])
        answer=support("How many days after delivery can I return unopened hardware?")
        self.assertTrue(answer["generated"])
        self.assertIn("[CS-01]",answer["text"])

if __name__=="__main__":
    unittest.main()
