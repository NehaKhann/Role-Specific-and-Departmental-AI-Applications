"""Five commercial workspaces and four hands-on AI services."""
from collections import Counter
import json
import sqlite3
import os
from pathlib import Path
from urllib.error import URLError

from fastapi import FastAPI, Form, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from starlette.concurrency import run_in_threadpool

from guides import GUIDES
from ai import draft, lead, sentiment, support, weights
from store import FIELDS, audit, find, insert, new_key, rows, save, transaction, workflow

ROOT=Path(__file__).resolve().parent
app=FastAPI(title="Customer360 AI")
app.mount("/static",StaticFiles(directory=ROOT/"static"),name="static")
templates=Jinja2Templates(directory=ROOT/"templates")
templates.env.filters["probability"]=lambda value:f'{json.loads(value)["probability"]:.1%}'
templates.env.filters["analysis_label"]=lambda value:json.loads(value)["label"]
templates.env.filters["answer_text"]=lambda value:json.loads(value)["text"]

MODULES={
 "dashboard":("Executive Business Dashboard","Executive overview","Track opportunity value, campaign activity and service backlog from one view."),
 "leads":("Lead Management","Sales","Review engagement, source and activity before assigning a follow-up."),
 "scoring":("AI Lead Scoring","Sales","Estimate synthetic conversion likelihood and inspect the factors behind the score."),
 "pipeline":("Sales Pipeline","Sales","Review the value and stage of opportunities and record stage changes."),
 "crm":("Customer Relationship Management","Sales","Track account value, renewal risk and the next appropriate conversation."),
 "forecast":("Sales Forecasting","Sales","Compare a simple next-period trend with historical booked revenue."),
 "campaigns":("Marketing Campaign Management","Marketing","Review scheduled campaigns and record approval or pause decisions."),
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

def records(module,db):
    PIPE=rows(db,"SELECT o.id,a.name,o.stage,o.value,o.close_month FROM opportunities o JOIN accounts a ON a.id=o.account_id ORDER BY o.id")
    CAMPAIGNS=rows(db,"SELECT name,channel,status,impressions,clicks,conversions,spend FROM campaigns ORDER BY name")
    CUSTOMERS=rows(db,"SELECT id,name,segment,value,health,next_step FROM accounts ORDER BY name")
    LEADS=rows(db,"SELECT l.id,a.name,l.channel,l.stage,l.engagement,l.visits,l.fit,l.days_idle FROM leads l JOIN accounts a ON a.id=l.account_id ORDER BY l.id")
    FEEDBACK=[(*r[:4],json.loads(r[4])["label"] if r[4] else "Awaiting analysis") for r in rows(db,"SELECT f.id,a.name,f.channel,f.comment,f.analysis FROM feedback f JOIN accounts a ON a.id=f.account_id")]
    TICKETS=rows(db,"SELECT t.id,a.name,t.issue,t.status,t.priority,t.age FROM tickets t JOIN accounts a ON a.id=t.account_id")
    POLICIES=rows(db,"SELECT id,title,body FROM articles ORDER BY id")
    SALES=rows(db,"SELECT period,revenue FROM sales ORDER BY period")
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
        history=[v for _,v in SALES]
        prediction=0
        if len(history)>=2:
            midpoint=(len(history)-1)/2
            average=sum(history)/len(history)
            slope=sum((i-midpoint)*(v-average) for i,v in enumerate(history))/sum((i-midpoint)**2 for i in range(len(history)))
            prediction=average+slope*(len(history)-midpoint)
        values=[("Latest observed",money(history[-1]) if history else 'No observations'),("Next-month trend",money(prediction) if len(history)>=2 else 'Need two observations'),("Observed months",len(SALES))]
        chart_title="Booked revenue by month (USD thousands)"
        chart=[(period,round(revenue/1000,2)) for period,revenue in SALES]
        tables=[table("Period|Booked revenue USD",[(month,money(n*1000)) for month,n in chart],"Historical observations")]
    elif module in ("campaigns","studio","campaign-analytics"):
        total_clicks=sum(r[4] for r in CAMPAIGNS);conversions=sum(r[5] for r in CAMPAIGNS)
        values=[("Impressions",sum(r[3] for r in CAMPAIGNS)),("Clicks",total_clicks),("Click-to-conversion",f"{100*conversions/total_clicks if total_clicks else 0:.1f}%")]
        chart_title="Conversions by campaign";chart=[(r[0],r[5]) for r in CAMPAIGNS]
        tables=[table("Campaign|Channel|Status|Impressions|Clicks|Conversions|Spend|Cost per conversion",
                [(*r[:6],money(r[6]),money(r[6]/r[5]) if r[5] else "No conversions") for r in CAMPAIGNS],"Campaign register")]
    elif module in ("feedback","sentiment","experience"):
        chart_title="Feedback by stored sentiment";chart=counts(FEEDBACK,4)
        resolution=sum(r[3]=="Resolved" for r in TICKETS)/len(TICKETS) if TICKETS else 0
        values=[("Feedback items",len(FEEDBACK)),("Resolved ticket share",f"{100*resolution:.0f}%"),
                ("Open high or critical",sum(r[3]!="Resolved" and r[4] in ("High","Critical") for r in TICKETS))]
        tables=[table("Feedback ID|Account|Channel|Comment|Stored sentiment",FEEDBACK,"Voice of customer")]
    elif module=="tickets":
        chart_title="Ticket count by status";chart=counts(TICKETS,3)
        values=[("Tickets",len(TICKETS)),("Escalated",sum(r[3]=="Escalated" for r in TICKETS)),
                ("Oldest unresolved",f"{max((r[5] for r in TICKETS if r[3]!='Resolved'),default=0)} hours")]
        tables=[table("Ticket|Account|Issue|Status|Priority|Hours open",TICKETS,"Support queue")]
    else:
        chart_title="Open workload by ticket status";chart=counts(TICKETS,3)
        values=[("Policy articles",len(POLICIES)),("Inference","Local"),("External actions","None")]
        tables=[table("Source|Topic|Synthetic policy excerpt",POLICIES,"Support knowledge base")]
    return values,chart,chart_title,tables,LEADS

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
    raise ValueError("This workspace does not offer a model action.")

@app.get("/health")
def health():
    return {"status":"ok","service":"customer360","local":True}


@app.get("/api/integrations/sales")
def integration_sales():
    """Supply read-only sales context from one database snapshot."""
    with transaction() as db:
        if not db.in_transaction:
            db.execute("BEGIN")
        accounts=db.execute("SELECT count(*) FROM accounts").fetchone()[0]
        stages=dict(rows(db,"SELECT stage,count(*) FROM opportunities GROUP BY stage"))
        example=db.execute("SELECT id AS opportunity_id, account_id, stage FROM opportunities ORDER BY id LIMIT 1").fetchone()
        return {"synthetic":True,"source":"crm_sqlite","account_count":accounts,
                "opportunity_count":sum(stages.values()),"stages":stages,"example":dict(example) if example else None}

ENTITY_MAP={
    "dashboard":("activities",), "leads":("leads",), "scoring":("leads",),
    "pipeline":("opportunities",), "crm":("accounts","contacts","activities"), "forecast":("sales",),
    "campaigns":("campaigns",), "studio":("drafts",), "segments":("accounts",),
    "campaign-analytics":("campaigns",), "feedback":("feedback",), "sentiment":("feedback",),
    "tickets":("tickets",), "chatbot":("articles","conversations"), "experience":("feedback","tickets"),
}

def model_action(module,form):
    if module=="chatbot":
        question=text(form,"question",500)
        with transaction() as db:
            articles=rows(db,"SELECT id,title,body FROM articles ORDER BY id")
        result=support(question,articles)
        with transaction(write=True) as db:
            account=form.get("account_id") or None
            if account:
                find(db,"accounts",account)
            key=new_key(db,"conversations")
            state="Answered" if result["generated"] else "Needs specialist"
            insert(db,"conversations",dict(id=key,account_id=account,question=question,result=json.dumps(result),status=state))
            audit(db,"conversations",key,state,"Stored question, response and retrieved citations.")
        return result
    result=run_workflow(module,form)
    selected=form.get("record_id")
    if module in ("scoring","sentiment") and selected:
        entity="leads" if module=="scoring" else "feedback"
        with transaction(write=True) as db:
            row=find(db,entity,selected)
            if module=="scoring":
                result=lead([row[k] for k in ("engagement","visits","fit","days_idle")])
                db.execute("UPDATE leads SET score=? WHERE id=?",(json.dumps(result),selected))
            else:
                result=sentiment(row["comment"])
                db.execute("UPDATE feedback SET analysis=? WHERE id=?",(json.dumps(result),selected))
            audit(db,entity,selected,"AI analysis saved","Recomputed from the stored record.")
    if module=="studio" and form.get("campaign_id"):
        with transaction(write=True) as db:
            campaign=find(db,"campaigns",form["campaign_id"])
            key=new_key(db,"drafts")
            insert(db,"drafts",dict(id=key,campaign_id=campaign["id"],channel=form["channel"],prompt=result["prompt"],body=result["text"]))
            audit(db,"drafts",key,"Generated",f"Local Ollama draft for {campaign['id']}.")
            result["record_id"]=key
    return result

@app.api_route("/",methods=["GET","POST"],response_class=HTMLResponse)
async def page(request:Request,module:str="dashboard"):
    if module not in MODULES:
        raise HTTPException(404,"Module not found")
    result=None; error=None; notice=None; form={}; status=200
    if request.method=="POST":
        require_local_origin(request)
        form=dict(await request.form())
        action=form.get("action")
        try:
            if action:
                key=await run_in_threadpool(persist,action,form,module)
                notice=f"Saved {key}. The change is recorded in Audit history."
            elif module in WORKING:
                result=await run_in_threadpool(model_action,module,form)
            else:
                raise HTTPException(405,"Select an available record action.")
        except (ValueError,KeyError) as exc:
            status=422; error=str(exc)
        except sqlite3.IntegrityError:
            status=409; error="This operation duplicates an existing record or references a record that cannot be removed."
        except (URLError,TimeoutError):
            status=503; error="Local Ollama could not respond. Verify both models and retry."
    model_path={"sentiment":"sentiment_model.json","scoring":"lead_model.json"}.get(module)
    metrics=weights(model_path)["metrics"] if model_path else None
    with transaction() as db:
        measures,chart,chart_title,tables,leads=records(module,db)
        workspace={entity:[dict(row) for row in db.execute(f"SELECT * FROM {entity} ORDER BY rowid DESC")] for entity in ENTITY_MAP[module]}
        accounts=rows(db,"SELECT id,name FROM accounts ORDER BY name")
        campaigns=rows(db,"SELECT id,name FROM campaigns ORDER BY name")
        edit=None
        entity=request.query_params.get("entity","")
        key=request.query_params.get("edit","")
        if entity in workspace and key:
            try:
                edit=find(db,entity,key)
            except ValueError as exc:
                status=404; error=str(exc)
        history=rows(db,"SELECT created_at,entity,record_id,action,details FROM audit ORDER BY id DESC LIMIT 20")
    return templates.TemplateResponse(request,"workspace.html",dict(module=module,modules=MODULES,
        guide=GUIDES[module],working=module in WORKING,result=result,error=error,notice=notice,form=form,measures=measures,chart=chart,
        chart_title=chart_title,tables=tables,leads=leads,metrics=metrics,workspace=workspace,
        fields=FIELDS,accounts=accounts,campaigns=campaigns,edit=edit,edit_entity=entity,history=history),status_code=status)

def persist(action,form,module):
    with transaction(write=True) as db:
        if action in ("save","delete"):
            entity=form.get("entity")
            if entity not in ENTITY_MAP[module] or entity not in FIELDS:
                raise ValueError("This record type is unavailable here.")
            key=form.get("record_id","")
            if action=="delete":
                find(db,entity,key)
                db.execute(f"DELETE FROM {entity} WHERE id=?",(key,))
                audit(db,entity,key,"Deleted","Removed local record.")
                return key
            return save(db,entity,form,key)
        allowed={"leads":{"convert"},"scoring":{"convert"},"feedback":{"ticket"},"sentiment":{"ticket"},
                 "studio":{"edit_draft","approve_campaign"},"chatbot":{"escalate"}}
        if action not in allowed.get(module,set()):
            raise ValueError("This action is unavailable in this module.")
        return workflow(db,action,form)

def require_local_origin(request):
    source=request.headers.get("origin")
    if source and source!=str(request.base_url).rstrip("/"):
        raise HTTPException(403,"Cross-origin submissions are disabled.")

@app.get("/api/records/{entity}")
def list_records(entity:str):
    if entity not in FIELDS:
        raise HTTPException(404,"Unknown record type.")
    with transaction() as db:
        return [dict(row) for row in db.execute(f"SELECT * FROM {entity} ORDER BY rowid DESC")]

@app.post("/api/records/{entity}",status_code=201)
def create_record(request:Request,entity:str,values:dict):
    return change_record(request,entity,"",values)

@app.put("/api/records/{entity}/{record_id}")
def replace_record(request:Request,entity:str,record_id:str,values:dict):
    return change_record(request,entity,record_id,values)

@app.delete("/api/records/{entity}/{record_id}",status_code=204)
def delete_record(request:Request,entity:str,record_id:str):
    change_record(request,entity,record_id,None)

def change_record(request,entity,key,values):
    require_local_origin(request)
    if entity not in FIELDS:
        raise HTTPException(404,"Unknown record type.")
    try:
        with transaction(write=True) as db:
            if key:
                try:
                    find(db,entity,key)
                except ValueError as exc:
                    raise HTTPException(404,str(exc)) from exc
            if values is None:
                db.execute(f"DELETE FROM {entity} WHERE id=?",(key,))
                audit(db,entity,key,"Deleted","Removed local record.")
                return None
            return find(db,entity,save(db,entity,values,key))
    except ValueError as exc:
        raise HTTPException(422,str(exc)) from exc
    except sqlite3.IntegrityError as exc:
        raise HTTPException(409,"Duplicate or linked record.") from exc

if __name__=="__main__":
    import uvicorn
    uvicorn.run(app,host=os.environ.get("C360_HOST","127.0.0.1"),port=int(os.environ.get("C360_PORT","3103")))
