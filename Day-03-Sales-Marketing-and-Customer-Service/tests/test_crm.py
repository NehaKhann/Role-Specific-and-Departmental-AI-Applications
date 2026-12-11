"""Regression checks for persisted CRM workflows, using isolated databases."""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"application"))
from app import app


class CRMWorkflowTest(unittest.TestCase):
    def setUp(self):
        self.directory=tempfile.TemporaryDirectory()
        self.addCleanup(self.directory.cleanup)
        environment=patch.dict(os.environ,{"C360_DB":str(Path(self.directory.name)/"workflow.sqlite3")})
        environment.start()
        self.addCleanup(environment.stop)
        self.client=TestClient(app)
        self.addCleanup(self.client.close)

    def api(self,entity):
        return f"/api/records/{entity}"

    def create(self,entity,**values):
        response=self.client.post(self.api(entity),json=values)
        self.assertEqual(response.status_code,201,response.text)
        return response.json()

    def action(self,module,action,**values):
        return self.client.post("/",params={"module":module},data=dict(action=action,**values))

    def test_sales_persistence_and_guards(self):
        account=self.create("accounts",name="Demo account",segment="Growth",value=2000,health="Active",next_step="Review requirements")
        key=account["id"]
        contact=self.create("contacts",account_id=key,name="Demo contact",role="Buyer")
        self.assertEqual(self.client.delete(self.api("accounts")+"/"+key).status_code,409)
        self.assertEqual(self.client.delete(self.api("contacts")+"/"+contact["id"]).status_code,204)
        lead=self.create("leads",account_id=key,channel="Webinar",stage="Discovery",engagement=92,visits=18,fit=91,days_idle=2)
        self.assertGreater(json.loads(lead["score"])["probability"],.8)
        case=dict(record_id=lead["id"],name="Demo opportunity",value="4300",close_month="2027-01")
        self.assertEqual(self.action("leads","convert",**case).status_code,422)
        new=dict(account_id=key,channel="Webinar",stage="Qualified",engagement=92,visits=18,fit=91,days_idle=2)
        self.assertEqual(self.client.put(self.api("leads")+"/"+lead["id"],json=new).status_code,200)
        self.assertEqual(self.action("leads","convert",**case).status_code,200)
        self.assertEqual(self.action("leads","convert",**case).status_code,409)
        with TestClient(app) as reopened:
            self.assertEqual(reopened.get("/api/integrations/sales").json()["opportunity_count"],13)
            self.assertEqual(reopened.get("/api/integrations/sales").json()["source"],"crm_sqlite")
            self.assertIn("Converted",reopened.get("/").text)
        self.assertEqual(self.client.post(self.api("accounts"),json={},headers={"origin":"https://example.com"}).status_code,403)

    def test_feedback_to_resolved_ticket(self):
        row=self.create("feedback",account_id="C-301",channel="Email",comment="Support was slow and frustrating. The update broke our exports.")
        self.assertEqual(json.loads(row["analysis"])["label"],"Negative")
        self.assertEqual(self.action("feedback","ticket",record_id=row["id"],issue="Demo export failure").status_code,200)
        self.assertEqual(self.action("feedback","ticket",record_id=row["id"],issue="Duplicate").status_code,409)
        ticket=next(r for r in self.client.get(self.api("tickets")).json() if r["feedback_id"]==row["id"])
        updated=dict(account_id="C-301",issue=ticket["issue"],status="Resolved",priority="High",notes="Verified the synthetic workaround.")
        self.assertEqual(self.client.put(self.api("tickets")+"/"+ticket["id"],json=updated).status_code,200)
        self.assertIn("Demo export failure",self.client.get("/?module=experience").text)

    def test_marketing_and_chat_persistence_with_stubbed_io(self):
        campaign=self.create("campaigns",name="Demo webinar",channel="Email",status="Planned",impressions=0,clicks=0,conversions=0,spend=0)
        with patch("app.draft",return_value={"text":"Draft for review","prompt":"Approved facts"}):
            reply=self.client.post("/?module=studio",data={"channel":"Email","audience":"Demo users","brief":"Inventory webinar","campaign_id":campaign["id"]})
        self.assertIn("Draft for review",reply.text)
        from store import transaction
        with transaction() as db:
            key=db.execute("SELECT id FROM drafts WHERE campaign_id=?",(campaign["id"],)).fetchone()[0]
        self.assertEqual(self.action("studio","approve_campaign",record_id=key).status_code,422)
        self.assertEqual(self.action("studio","edit_draft",record_id=key,body="Reviewed invitation",status="Reviewed").status_code,200)
        self.assertEqual(self.action("studio","approve_campaign",record_id=key).status_code,200)
        self.assertEqual(self.action("studio","approve_campaign",record_id=key).status_code,422)
        with patch("app.support",return_value={"text":"Ask a specialist.","sources":[],"generated":False}):
            self.assertEqual(self.client.post("/?module=chatbot",data={"question":"Uncovered question"}).status_code,200)
        with transaction() as db:
            key=db.execute("SELECT id FROM conversations").fetchone()[0]
        self.assertEqual(self.action("chatbot","escalate",record_id=key).status_code,200)
        self.assertIn("Escalated",self.client.get("/?module=chatbot").text)

if __name__=="__main__":
    unittest.main()
