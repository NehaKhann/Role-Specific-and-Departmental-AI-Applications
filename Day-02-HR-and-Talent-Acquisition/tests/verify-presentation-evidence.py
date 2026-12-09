"""Verify stored IDs and sanitised HTTP examples from the isolated browser case."""
import json
import os
from pathlib import Path
import sys

import httpx

root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"application"))
from intelligence import workforce_forecast
from storage import database

def main():
    assets=root/"assets/charts"
    evidence=json.loads((assets/"final-browser-evidence.json").read_text())
    draft=workforce_forecast()
    (assets/"workforce.json").write_text(json.dumps({"periods":draft[0],"mae":draft[1],"estimate":draft[2]},indent=2)+"\n")
    candidate=evidence["candidate"]
    with database() as db:
        job=db.execute("SELECT plan_id FROM jobs WHERE id=?",(evidence["job"],)).fetchone()
        link=db.execute("SELECT job_id,status FROM candidates WHERE id=?",(candidate,)).fetchone()
        assert tuple(link)==(evidence["job"],"Human reviewed")
        interview=db.execute("SELECT id,status FROM interviews WHERE candidate=?",(candidate,)).fetchone()
        offer=db.execute("SELECT id,status FROM offers WHERE candidate=?",(candidate,)).fetchone()
        employee=db.execute("SELECT id,department,skills FROM employees WHERE candidate=?",(candidate,)).fetchone()
        tasks=db.execute("SELECT title,due,status FROM tasks WHERE employee=? ORDER BY due",(employee[0],)).fetchall()
        assert offer[0]==evidence["offer"] and employee[0]==evidence["employee"]
        assert interview["status"]=="Completed" and offer["status"]=="Accepted"
        assert len(tasks)==3 and sum(row["status"]=="Completed" for row in tasks)==1
    password=json.loads((root/".evidence-session.local").read_text())["password"]
    url=os.environ.get("TALENT_EVIDENCE_URL","http://127.0.0.1:3109")
    with httpx.Client(base_url=url) as client:
        assert client.post("/login",data={"email":"applicant@example.test","password":password}).status_code==303
        blocked=client.get("/?module=employees")
        assert blocked.status_code==403
        assert client.post("/login",data={"email":"manager@example.test","password":password}).status_code==303
        import re
        csrf=re.search(r'name="csrf" value="([^"]+)',client.get("/?module=offers").text).group(1)
        duplicate=client.post("/?module=offers",data={
            "csrf":csrf,"action":"offer","candidate":candidate,"terms":"Duplicate synthetic case validation"
        })
        assert duplicate.status_code==409
    payload={"plan":job[0],"interview":list(interview),"offer":list(offer),"employee":list(employee),
             "tasks":[list(row) for row in tasks],"http":{"blocked":blocked.status_code,"duplicate":duplicate.status_code}}
    (assets/"final-workflow-records.json").write_text(json.dumps(payload,indent=2)+"\n")
    print("Verified persisted recruitment IDs, tasks, 403 and 409.")

if __name__=="__main__":
    main()
