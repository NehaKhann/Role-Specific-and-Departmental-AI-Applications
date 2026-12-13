import os
from datetime import date
import re
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"application"))
from fastapi.testclient import TestClient
from app import app
from auth import provision
from intelligence import embeddings, generate, policy_answer, workforce_forecast
from storage import database
from workspace import PAGES

PASSWORD="test-only-local-password"

class TalentTest(unittest.TestCase):
    def setUp(self):
        folder=self.enterContext(tempfile.TemporaryDirectory())
        self.enterContext(patch.dict(os.environ,{"TALENT_DB":str(Path(folder)/"test.sqlite")}))
        self.client=self.enterContext(TestClient(app))
        for name,role in (("admin","Administrator"),("person","Applicant"),("recruiter","Recruiter"),
                          ("manager","Hiring manager"),("employee","Employee")):
            provision(role,name+"@example.test",PASSWORD)

    def sign_in(self,name):
        response=self.client.post("/login",data={"email":name+"@example.test","password":PASSWORD},follow_redirects=False)
        self.assertEqual(response.status_code,303)
        self.assertIn("httponly",response.headers["set-cookie"].lower())

    def send(self,module,action,expected=303,files=None,**data):
        page=self.client.get("/",params={"module":module})
        token=re.search(r'name="csrf" value="([^"]+)',page.text).group(1)
        response=self.client.post("/",params={"module":module},data={"csrf":token,"action":action,**data},
                                  files=files,follow_redirects=False)
        self.assertEqual(response.status_code,expected,response.text[:300])
        return response

    def test_pages_and_roles(self):
        self.assertEqual(self.client.get("/",follow_redirects=False).status_code,303)
        self.assertEqual(self.client.post("/login",data={"email":"admin@example.test","password":"wrong"}).status_code,401)
        self.sign_in("admin")
        for name in PAGES:
            self.assertEqual(self.client.get("/",params={"module":name}).status_code,200,name)
        self.assertEqual(self.client.post("/?module=jobs",data={"action":"job"}).status_code,403)
        self.sign_in("person")
        self.assertEqual(self.client.get("/?module=employees").status_code,403)
        self.sign_in("employee")
        self.assertEqual(self.client.get("/?module=applications").status_code,403)

    def test_attendance_permissions_validation_and_persistence(self):
        provision("Employee","linked@example.test",PASSWORD,employee_id=1)
        self.sign_in("linked")
        self.send("leave","clock-out",employee="1",expected=409)
        self.send("leave","clock-in",employee="2",expected=403)
        self.send("leave","clock-in",employee="1")
        self.send("leave","clock-in",employee="1",expected=409)
        self.assertIn("Open",self.client.get("/?module=leave").text)
        self.send("leave","clock-out",employee="1")
        self.send("leave","clock-out",employee="1",expected=409)
        with TestClient(app):
            with database() as db:
                shift=db.execute("SELECT clock_in,clock_out FROM attendance").fetchone()
                self.assertTrue(shift["clock_out"] >= shift["clock_in"])
                self.assertEqual(db.execute("SELECT COUNT(*) FROM audit WHERE entity='attendance'").fetchone()[0],2)
                today=date.today().isoformat()
                db.execute("INSERT INTO leave_requests(employee,start,finish,status) VALUES (1,?,?,'Approved')",(today,today))
        self.send("leave","clock-in",employee="1",expected=409)
        self.sign_in("employee")
        self.assertNotIn("Synthetic Employee 01",self.client.get("/?module=leave").text)
        self.send("leave","clock-in",employee="1",expected=403)
        self.sign_in("manager")
        self.assertIn("Closed",self.client.get("/?module=leave").text)

    def test_recruitment_onboarding_and_records(self):
        self.sign_in("admin")
        self.send("planning","plan",department="Planning",positions="2",rationale="Synthetic demand")
        self.send("jobs","job",plan="2",title="Test Analyst",skills="Python, SQL",description="Reviewed duties")
        self.send("jobs","job-edit",id="2",title="Updated Analyst",skills="Python, SQL",description="Updated duties")
        self.assertIn("Updated Analyst",self.client.get("/?module=jobs").text)
        self.send("jobs","job-status",id="2",status="Open")
        self.send("jobs","job-edit",id="2",title="Blocked",skills="Python",description="Blocked",expected=409)
        self.sign_in("person")
        self.send("portal","apply",name="Synthetic Candidate",job="2",files={"pdf":("bad.pdf",b"bad","application/pdf")},expected=422)
        self.send("portal","apply",name="Synthetic Candidate",job="2",files={"pdf":("sample.txt",b"Python reports; SQL validation.","text/plain")})
        self.send("portal","apply",name="Synthetic Candidate",job="2",resume="Duplicate",expected=409)
        self.sign_in("recruiter")
        self.send("interviews","interview",candidate="1",meeting="2027-01-12",interviewer="Synthetic Reviewer",expected=409)
        self.send("applications","review",id="1",review_note="Checked job skills in synthetic evidence.")
        self.send("interviews","interview",candidate="1",meeting="2027-01-12",interviewer="Synthetic Reviewer")
        self.send("interviews","interview-status",id="1",status="Completed")
        self.send("offers","offer",candidate="1",terms="Synthetic draft")
        self.send("offers","offer-status",id="1",status="Approved",expected=403)
        self.sign_in("manager")
        self.send("offers","offer-status",id="1",status="Approved")
        self.send("employees","employee",offer="1",department="Planning",start="2027-02-01",skills="Python")
        self.send("employees","employee",offer="1",department="Planning",start="2027-02-01",skills="Python",expected=409)
        self.send("employees","employee-edit",id="2",department="Operations",skills="Python, reporting")
        self.assertIn("Operations",self.client.get("/?module=employees").text)
        self.send("onboarding","task",id="1",status="Completed",expected=409)
        self.send("onboarding","task",id="1",status="In progress")
        self.send("onboarding","task",id="1",status="Completed")
        self.send("leave","leave",employee="2",start="2027-03-02",finish="2027-03-01",expected=422)
        self.send("leave","leave",employee="2",start="2027-03-01",finish="2027-03-02")
        self.send("leave","leave-status",id="1",status="Approved")
        self.send("performance","performance",employee="2",feedback="Human review",goal="Improve reporting practice")
        self.send("learning","learning",employee="2",skill="SQL",activity="Synthetic database training")
        with database() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM tasks").fetchone()[0],3)
            self.assertEqual(db.execute("SELECT count(*) FROM notifications").fetchone()[0],3)
            self.assertEqual(db.execute("SELECT status FROM tasks WHERE id=1").fetchone()[0],"Completed")
            self.assertGreaterEqual(db.execute("SELECT count(*) FROM audit").fetchone()[0],15)

    def test_recruiter_can_confirm_details_and_correct_open_criteria(self):
        self.sign_in("person")
        self.send("portal","apply",name="Synthetic applicant",job="1",resume="Python and REST APIs")
        self.assertEqual(self.client.get("/?module=applications&profile=1").status_code,403)
        self.sign_in("manager")
        self.assertEqual(self.client.get("/?module=applications&profile=1").status_code,403)
        self.send("applications","candidate-details",id="1",qualification="Degree",years="2",expected=403)
        self.sign_in("recruiter")
        profile=self.client.get("/?module=applications&profile=1")
        self.assertIn("Python and REST APIs",profile.text)
        self.send("applications","candidate-details",id="1",qualification="Degree",years="",expected=422)
        self.send("applications","candidate-details",id="1",qualification="Degree",years="2")
        self.send("jobs","job-criteria",id="1",skills="Python, REST APIs, Git")
        with database() as db:
            self.assertEqual(tuple(db.execute("SELECT qualification,years FROM candidate_details WHERE candidate=1").fetchone()),("Degree",2))
            self.assertEqual(db.execute("SELECT status FROM candidates WHERE id=1").fetchone()[0],"Submitted")
            self.assertEqual(tuple(db.execute("SELECT title,skills,status FROM jobs WHERE id=1").fetchone()),("Operations Analyst","Python, REST APIs, Git","Open"))
            self.assertEqual(db.execute("SELECT COUNT(*) FROM audit WHERE action IN ('job-criteria','candidate-details')").fetchone()[0],2)

    def test_baseline_and_fallback(self):
        evaluations,errors,estimate,_=workforce_forecast()
        self.assertEqual(len(evaluations),4)
        self.assertTrue(all(error>=0 for error in errors))
        self.assertGreater(estimate,0)
        self.sign_in("admin")
        with patch("app.generate",return_value=None):
            answer=self.send("jobs","draft",expected=200,title="Analyst",skills="Python")
            self.assertIn("Deterministic template",answer.text)

    def test_rich_demo_preserves_records_and_drives_views(self):
        from demo_data import install_demo
        provision("Applicant","applicant@example.test",PASSWORD)
        with database() as db:
            db.execute("UPDATE employees SET department='Preserved department' WHERE id=1")
        self.assertTrue(install_demo())
        self.assertFalse(install_demo())
        with database() as db:
            self.assertEqual(db.execute("SELECT count(*) FROM employee_details").fetchone()[0],51)
            self.assertEqual(db.execute("SELECT count(*) FROM candidate_details").fetchone()[0],48)
            self.assertEqual(db.execute("SELECT count(*) FROM jobs").fetchone()[0],13)
            self.assertEqual(db.execute("SELECT count(*) FROM courses").fetchone()[0],12)
            self.assertEqual(db.execute("SELECT department FROM employees WHERE id=1").fetchone()[0],"Preserved department")
            self.assertEqual(db.execute("PRAGMA foreign_key_check").fetchall(),[])
            states={row[0] for row in db.execute("SELECT DISTINCT status FROM offers")}
            self.assertTrue({"Pending review","Accepted","Approved","Rejected"} <= states)
            self.assertEqual(len(workforce_forecast()[3]),24)
        self.sign_in("applicant")
        self.assertIn("Workforce Analyst",self.client.get("/?module=portal").text)
        self.sign_in("admin")
        for name in PAGES:
            self.assertEqual(self.client.get("/?module="+name).status_code,200,name)
        from datetime import date
        with patch("demo_views.date") as clock:
            clock.today.return_value=date(2026,12,9)
            training=self.client.get("/?module=learning&q=overdue").text
        self.assertIn("Learning progress and priorities",training)
        self.assertIn('class="training-timing overdue"',training)
        self.assertNotIn('class="training-timing completed"',training)
        result=self.send("learning","gaps",expected=200,employee="1",required="SQL")
        self.assertIn("Recommended catalogue courses",result.text)
        self.assertIn("SQL Foundations",result.text)

    def test_live_models_when_requested(self):
        if os.getenv("TALENT_LIVE_TEST")!="1":
            self.skipTest("Live model suite explicitly opt-in")
        vectors=embeddings(["Information security training","Summer beach forecast"])
        self.assertIsNotNone(vectors)
        self.assertGreater(len(vectors[0]),32)
        self.assertTrue(generate("Reply in one sentence about synthetic recruitment."))
        answer,sources=policy_answer("When must a new hire finish security training?")
        self.assertIn("Local model",answer)
        self.assertIn("P01",{source[0] for source in sources})
        answer,sources=policy_answer("What is the orbital period of Neptune?")
        self.assertFalse(sources)

if __name__=="__main__":
    unittest.main()
