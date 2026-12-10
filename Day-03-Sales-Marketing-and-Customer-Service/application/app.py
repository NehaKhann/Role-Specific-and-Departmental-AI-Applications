"""Five commercial workspaces and four hands-on AI services."""
from collections import Counter
from datetime import date
import os
from pathlib import Path
from urllib.error import URLError

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sklearn.linear_model import LinearRegression
from starlette.concurrency import run_in_threadpool

from guides import GUIDES
from ai import draft, lead, sentiment, support, weights
from data import CAMPAIGNS, CUSTOMERS, FEATURE_LABELS, FEEDBACK, LEADS, PIPE, POLICIES, SALES, TICKETS

ROOT=Path(__file__).resolve().parent
app=FastAPI(title="Customer360 AI")
app.mount("/static",StaticFiles(directory=ROOT/"static"),name="static")
templates=Jinja2Templates(directory=ROOT/"templates")

MODULES={
 "dashboard":("Executive Business Dashboard","Executive overview","Track opportunity value, campaign activity and service backlog from one view."),
 "leads":("Lead Management","Sales","Review engagement, source and activity before assigning a follow-up."),
 "scoring":("AI Lead Scoring","Sales","Estimate synthetic conversion likelihood and inspect the factors behind the score."),
 "pipeline":("Sales Pipeline","Sales","Review the value and stage of opportunities and rehearse stage changes."),
 "crm":("Customer Relationship Management","Sales","Track account value, renewal risk and the next appropriate conversation."),
 "forecast":("Sales Forecasting","Sales","Compare a simple next-period trend with historical booked revenue."),
 "campaigns":("Marketing Campaign Management","Marketing","Review scheduled campaigns and rehearse approval or pause decisions."),
 "studio":("AI Content Generation Studio","Marketing","Turn an approved brief into an editable draft with the local model."),
 "segments":("Customer Segmentation","Marketing","Compare account groups and plan an audience-specific next action."),
 "campaign-analytics":("Campaign Performance Analytics","Marketing","Compare campaign outcomes with spend using the recorded funnel."),
 "feedback":("Customer Feedback Management","Customer experience","Review comments from chat, email and surveys before escalating themes."),
 "sentiment":("AI Sentiment Analysis","Customer experience","Classify English feedback and inspect which tokens influenced the score."),
 "tickets":("Support Ticket Management","Customer experience","Triage issues by status, priority and time open."),
 "chatbot":("Intelligent Customer Service Chatbot","Customer experience","Retrieve synthetic support policies and inspect a cited answer."),
 "experience":("Customer Experience Analytics","Customer experience","Identify open issues and review patterns in customer feedback."),
}
WORKING={"scoring","studio","sentiment","chatbot"}

def money(v):
    return f"${v:,.0f}"

def counts(rows,index):
    return sorted(Counter(row[index] for row in rows).items())

def table(cols,rows,title="Records"):
    return (title,cols.split("|"),rows)

def records(module):
    values=[]; chart=[]; chart_title="Activity"; tables=[]
    if module in ("dashboard","pipeline"):
        nonterminal=[row for row in PIPE if row[2] not in ("Won","Lost")]
        values=[("Open pipeline",money(sum(row[3] for row in nonterminal))),("Live campaigns",sum(r[2]=="Active" for r in CAMPAIGNS)),
                ("Unresolved tickets",sum(r[3]!="Resolved" for r in TICKETS))]
        chart_title="Opportunity value by stage"
        chart=[(stage,sum(r[3] for r in PIPE if r[2]==stage)//1000) for stage in dict.fromkeys(r[2] for r in PIPE)]
        tables=[table("Opportunity|Account|Stage|Value (USD)|Close month",
                      [(key,name,stage,money(v),month) for key,name,stage,v,month in PIPE],"Opportunity register")]
    elif module in ("leads","scoring"):
        values=[("Leads",len(LEADS)),("Acquisition channels",len(counts(LEADS,2))),("Review before action","Human")]
        chart_title="Lead count by channel"; chart=counts(LEADS,2)
        tables=[table("Lead|Account|Channel|Stage|Engagement /100|Visits|Fit /100|Days idle",LEADS,"Lead signals")]
    elif module in ("crm","segments"):
        chart_title="Accounts by segment"; chart=counts(CUSTOMERS,2)
        values=[("Accounts",len(CUSTOMERS)),("Account value",money(sum(r[3] for r in CUSTOMERS))),("At risk",sum(r[4]=="At risk" for r in CUSTOMERS))]
        tables=[table("Account ID|Company|Assigned segment|Account value|Health signal|Next step",
                      [(a,b,c,money(d),e,f) for a,b,c,d,e,f in CUSTOMERS],"Account register")]
    elif module=="forecast":
        prediction=LinearRegression().fit([[i] for i in range(len(SALES))],SALES).predict([[len(SALES)]])[0]
        values=[("Latest observed",money(SALES[-1]*1000)),("Next-month trend",money(prediction*1000)),("Observed months",len(SALES))]
        chart_title="Booked revenue by month (USD thousands)"
        chart=[(date(2026,i+1,1).strftime("%b"),n) for i,n in enumerate(SALES)]
        tables=[table("Period|Booked revenue USD",[(month,money(n*1000)) for month,n in chart],"Historical observations")]
    elif module in ("campaigns","studio","campaign-analytics"):
        total_clicks=sum(r[4] for r in CAMPAIGNS);conversions=sum(r[5] for r in CAMPAIGNS)
        values=[("Impressions",sum(r[3] for r in CAMPAIGNS)),("Clicks",total_clicks),("Click-to-conversion",f"{100*conversions/total_clicks:.1f}%")]
        chart_title="Conversions by campaign";chart=[(r[0],r[5]) for r in CAMPAIGNS]
        tables=[table("Campaign|Channel|Status|Impressions|Clicks|Conversions|Spend|Cost per conversion",
                [(*r[:6],money(r[6]),money(r[6]/r[5]) if r[5] else "No conversions") for r in CAMPAIGNS],"Campaign register")]
    elif module in ("feedback","sentiment","experience"):
        chart_title="Feedback by reviewer label";chart=counts(FEEDBACK,4)
        resolution=sum(r[3]=="Resolved" for r in TICKETS)/len(TICKETS)
        values=[("Feedback items",len(FEEDBACK)),("Resolved ticket share",f"{100*resolution:.0f}%"),
                ("Open high or critical",sum(r[3]!="Resolved" and r[4] in ("High","Critical") for r in TICKETS))]
        tables=[table("Feedback ID|Account|Channel|Comment|Reviewer label",FEEDBACK,"Voice of customer")]
    elif module=="tickets":
        chart_title="Ticket count by status";chart=counts(TICKETS,3)
        values=[("Tickets",len(TICKETS)),("Escalated",sum(r[3]=="Escalated" for r in TICKETS)),
                ("Oldest unresolved",f"{max(r[5] for r in TICKETS if r[3]!='Resolved')} hours")]
        tables=[table("Ticket|Account|Issue|Status|Priority|Hours open",TICKETS,"Support queue")]
    else:
        chart_title="Open workload by ticket status";chart=counts(TICKETS,3)
        values=[("Policy articles",len(POLICIES)),("Inference","Local"),("External actions","None")]
        tables=[table("Source|Topic|Synthetic policy excerpt",[(code,title,body) for code,(title,body) in POLICIES.items()],"Support knowledge base")]
    return values,chart,chart_title,tables

def text(form,name,max_length):
    value=str(form.get(name,"")).strip()
    if not value or len(value)>max_length:
        raise ValueError(f"{name.replace('_',' ').capitalize()} requires 1 to {max_length} characters.")
    return value

def run_workflow(module,form):
    if module=="scoring":
        bounds=(100,100,100,365)
        values=[int(form[k]) for k in ("engagement","visits","fit","days_idle")]
        if not all(0<=v<=limit for v,limit in zip(values,bounds)):
            raise ValueError("Enter values within the given field limits.")
        return lead(values)
    if module=="sentiment":
        return sentiment(text(form,"feedback",1000))
    if module=="studio":
        return draft(text(form,"channel",40),text(form,"audience",120),text(form,"brief",700))
    if module=="chatbot":
        return support(text(form,"question",500))
    raise ValueError("This workspace is an interactive prototype without a model action.")

@app.get("/health")
def health():
    return {"status":"ok","service":"customer360","local":True}


@app.get("/api/integrations/sales")
def integration_sales():
    """Provide commercial context from the existing immutable synthetic fixtures."""
    accounts = {name: account_id for account_id, name, *_ in CUSTOMERS}
    return {
        "synthetic": True,
        "source": "prototype_fixtures",
        "account_count": len(CUSTOMERS),
        "opportunity_count": len(PIPE),
        "stages": dict(Counter(stage for _, _, stage, _, _ in PIPE)),
        "example": {
            "opportunity_id": PIPE[0][0],
            "account_id": accounts[PIPE[0][1]],
            "stage": PIPE[0][2],
        },
    }

@app.api_route("/",methods=["GET","POST"],response_class=HTMLResponse)
async def page(request:Request,module:str="dashboard"):
    if module not in MODULES:
        raise HTTPException(404,"Module not found")
    result=None; error=None; form={}; status=200
    if request.method=="POST":
        if module not in WORKING:
            raise HTTPException(405,"This prototype does not accept submissions")
        form=dict(await request.form())
        try:
            result=await run_in_threadpool(run_workflow,module,form)
        except (ValueError,KeyError):
            status=422; error="Check that all fields contain valid values within the displayed limits."
        except (URLError,TimeoutError):
            status=503; error="Local Ollama could not respond. Verify both models and retry."
    measures,chart,chart_title,tables=records(module)
    model_path={"sentiment":"sentiment_model.json","scoring":"lead_model.json"}.get(module)
    model_metrics=weights(model_path)["metrics"] if model_path else None
    return templates.TemplateResponse(request,"workspace.html",dict(module=module,modules=MODULES,
        guide=GUIDES[module],working=module in WORKING,result=result,error=error,form=form,measures=measures,chart=chart,
        chart_title=chart_title,tables=tables,leads=LEADS,metrics=model_metrics),status_code=status)

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host="127.0.0.1",port=int(os.environ.get("C360_PORT","3103")))
