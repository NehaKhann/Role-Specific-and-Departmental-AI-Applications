"""Record exact input, output and status for reproducible prototype verification."""
import json
import sys
from pathlib import Path
from fastapi.testclient import TestClient
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root/"application"))
from app import app, run_workflow
from ai import weights

def collect():
    tests={
      "lead":[dict(zip(("engagement","visits","fit","days_idle"),values))
        for values in ((82,12,91,3),(52,12,60,26),(20,1,35,50))],
      "sentiment":[{"feedback":value} for value in (
        "Excellent support. I love the dashboard and the team was very helpful.",
        "The update broke our exports. Support was slow and frustrating.",
        "The report arrived Tuesday. We forwarded it to finance.",
        "The team replied on Tuesday. They sent the updated report.",
        "We received the report and reviewed it yesterday.")],
      "studio":[{"channel":channel,"audience":"warehouse operations managers","brief":
         "Invite teams to a free 20-minute webinar on inventory reporting. It covers alert setup and cycle-count review. Ask readers to register."}
         for channel in ("Email","Landing page","Social update")],
      "rag":[{"question":value} for value in (
        "How many days after delivery can I return unopened hardware?",
        "How long does a password reset link remain valid?",
        "What is the orbital period of Neptune in Earth years?")],
    }
    target=dict(lead="scoring",sentiment="sentiment",studio="studio",rag="chatbot")
    evidence={group:[{"input":entry,"output":run_workflow(target[group],entry)} for entry in options]
              for group,options in tests.items()}
    assert all(row["output"]["text"] for row in evidence["studio"])
    assert all(row["output"]["generated"] for row in evidence["rag"][:2]),evidence["rag"]
    assert not evidence["rag"][2]["output"]["generated"],evidence["rag"][2]
    assert [r["output"]["label"] for r in evidence["sentiment"][:2]]==["Positive","Negative"]
    assert any(r["output"]["label"]=="Review needed" for r in evidence["sentiment"][2:])
    low,medium,high=[r["output"]["probability"] for r in reversed(evidence["lead"])]
    assert low<.25 and .35<medium<.65 and high>.75
    evidence["metrics"]={name:weights(name+"_model.json")["metrics"] for name in ("lead","sentiment")}
    tn,fp=evidence["metrics"]["lead"]["matrix"][0]
    fn,tp=evidence["metrics"]["lead"]["matrix"][1]
    evidence["metrics"]["lead"].update(precision=tp/(tp+fp),recall=tp/(tp+fn))
    evidence["editorial_example"]={
      "status":"Suggested editorial revisions for a human reviewer. Publication was not approved or performed.",
      "Email":"Subject: Free inventory reporting webinar. Join a free 20-minute session on inventory alerts and cycle-count review. Register to attend.",
      "Landing page":"Inventory reporting webinar. Learn about alert setup and cycle-count review in this free 20-minute session. Register to attend.",
      "Social update":"Free 20-minute webinar for warehouse operations managers: inventory alerts and cycle-count review. Register to attend.",
      "changes":"Preserve the approved audience, cost, duration and topics. Omit unapproved dates, URLs, contacts, affiliations and outcome claims."
    }
    with TestClient(app) as c:
        requests=[
          ("GET","/health",None),
          ("POST","/?module=scoring",tests["lead"][1]),
          ("POST","/?module=scoring",{"engagement":"900","visits":"8","fit":"60","days_idle":"26"}),
          ("POST","/?module=pipeline",{}),
        ]
        evidence["http"]=[]
        for method,url,form in requests:
            response=c.request(method,url,data=form)
            body=response.json() if "application/json" in response.headers["content-type"] else (
                "Estimated conversion likelihood" if response.status_code==200 and "Estimated conversion likelihood" in response.text
                else "Check that all fields contain valid values within the displayed limits." if response.status_code==422 else "")
            evidence["http"].append({"method":method,"path":url,"form":form,"status":response.status_code,
                "content_type":response.headers["content-type"],"excerpt":body})
    assert [r["status"] for r in evidence["http"]]==[200,200,422,405]
    (root/"data/batch02_evidence.json").write_text(json.dumps(evidence,indent=2,ensure_ascii=False)+"\n",encoding="utf8")
    print("Verified high/mid/low scores, three sentiment labels, three live formats, RAG sources and abstention, and HTTP statuses.")

if __name__=="__main__":
    collect()
