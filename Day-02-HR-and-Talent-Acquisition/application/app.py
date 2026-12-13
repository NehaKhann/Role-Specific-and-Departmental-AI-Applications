"""TalentMatch AI local FastAPI workspace."""
from contextlib import asynccontextmanager
import argparse
import hmac
import os
from pathlib import Path

from fastapi import FastAPI, Request, HTTPException
from datetime import date
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from jinja2 import Environment, FileSystemLoader, select_autoescape
from starlette.concurrency import run_in_threadpool

from auth import can_view, digest, login, provision, require_user, ROLES
from actions import ACTIONS, TRANSITIONS, execute, field, get, number
from demo_views import learning_view, onboarding_checklist, recommended_courses, walkthrough_charts
from intelligence import extract_pdf, generate, policy_answer, semantic_evidence, skill_evidence, workforce_forecast
from storage import database, initialise
from workspace import PAGES, QUERIES, forms

BASE = Path(__file__).resolve().parent
templates = Environment(loader=FileSystemLoader(BASE/"templates"),autoescape=select_autoescape())


@asynccontextmanager
async def lifespan(_):
    initialise()
    yield


app=FastAPI(title="TalentMatch AI",lifespan=lifespan)
app.mount("/static",StaticFiles(directory=BASE/"static"),name="static")


def render(name,status=200,**context):
    return HTMLResponse(templates.get_template(name).render(**context),status_code=status)


@app.get("/health")
def health():
    return {"status":"ok","scope":"synthetic local demonstration"}


@app.get("/api/integrations/workforce")
def integration_workforce(on: date):
    """Expose aggregate Operations context without employee identifiers."""
    with database() as db:
        active, on_leave = db.execute(
            """SELECT count(*), count(CASE WHEN EXISTS (
                SELECT 1 FROM leave_requests AS leave
                WHERE leave.employee = employee.id AND leave.status = 'Approved'
                  AND leave.start <= ? AND leave.finish >= ?
            ) THEN 1 END)
            FROM employees AS employee
            WHERE employee.department = 'Operations' AND employee.status = 'Active'""",
            (on.isoformat(), on.isoformat()),
        ).fetchone()
    return {
        "synthetic": True, "department": "Operations", "date": on.isoformat(),
        "active_headcount": active, "on_approved_leave": on_leave,
        "case_staffing_confirmed": False,
    }


@app.get("/login")
def login_form():
    return render("login.html")


@app.post("/login")
async def sign_in(request:Request):
    origin=request.headers.get("origin")
    if origin and origin!=str(request.base_url).rstrip("/"):
        raise HTTPException(403,"Sign in from the local application.")
    form=await request.form()
    try:
        token=await run_in_threadpool(login,str(form.get("email","")).strip().lower(),str(form.get("password","")))
    except HTTPException as error:
        return render("login.html",error.status_code,error=error.detail)
    result=RedirectResponse("/",303)
    result.set_cookie("talent_session",token,httponly=True,samesite="strict",max_age=8*3600)
    return result


@app.post("/logout")
async def sign_out(request:Request):
    user,token=require_user(request)
    form=await request.form()
    verify_form(token,form)
    with database() as db:
        db.execute("DELETE FROM sessions WHERE token=? AND user_id=?",(digest(token),user["id"]))
    response=RedirectResponse("/login",303)
    response.delete_cookie("talent_session")
    return response


def verify_form(token, form):
    supplied=str(form.get("csrf",""))
    if not hmac.compare_digest(supplied.encode(),digest("form:"+token).encode()):
        raise HTTPException(403,"Reload the page before submitting.")


def get_view(db, user, module, query="", submitted=None, result=None, error=None, profile=None):
    staff=user["role"] in {"Administrator","Recruiter","Hiring manager"}
    allowed=lambda action: action in ACTIONS and user["role"] in ACTIONS[action][1]
    opts=lambda sql: db.execute(sql).fetchall()
    permitted = [key for key in PAGES if can_view(user,key)]
    rows, heads = [], []
    if module in QUERIES and (module != "leave" or staff):
        sql,labels=QUERIES[module]
        heads=labels.split("|")
        rows=[row for row in db.execute(sql) if not query or query.casefold() in " ".join(str(value) for value in row).casefold()]
    if module=="portal":
        heads=["Number","Vacancy","Status"]
        rows=db.execute("SELECT c.id,j.title,c.status FROM candidates c JOIN jobs j ON c.job_id=j.id WHERE c.owner=?",(user["id"],)).fetchall()
    candidate_profile=None
    if module=="applications" and profile is not None:
        if not allowed("candidate-details"):
            raise HTTPException(403,"Only recruiters and administrators can confirm candidate details.")
        candidate_profile=db.execute("""SELECT c.id,c.name,c.resume,d.qualification,d.years
            FROM candidates c LEFT JOIN candidate_details d ON d.candidate=c.id WHERE c.id=?""",
            (profile,)).fetchone()
        if candidate_profile is None:
            raise HTTPException(404,"Application not found.")
    candidates=opts("SELECT id,name FROM candidates ORDER BY id DESC") if staff else []
    if module=="skills" and staff:
        evidence_rows=db.execute("""SELECT c.id,c.name,j.title,j.skills,c.resume
            FROM candidates c JOIN jobs j ON j.id=c.job_id ORDER BY c.id DESC""").fetchall()
        candidates=[]
        for key,name,title,criteria,resume in evidence_rows:
            matches=skill_evidence(criteria,resume)
            found=sum(bool(passage) for _,passage in matches)
            candidates.append((key,f"{name} / {title} / {found} of {len(matches)} direct matches"))
    available=forms(module,
        opts("SELECT id,department FROM plans") if staff else [],
        opts("SELECT id,title FROM jobs WHERE status='Open'"),
        candidates,
        opts("SELECT id,name FROM employees WHERE status='Active'") if staff else [],
        opts("SELECT o.id,o.status||' offer for '||c.name FROM offers o JOIN candidates c ON c.id=o.candidate WHERE o.status IN ('Approved','Accepted') AND NOT EXISTS (SELECT 1 FROM employees e WHERE e.candidate=o.candidate)") if staff else [])
    aids={"match":"skills","gaps":"learning","ask":"assistant"}
    available=[entry for entry in available if allowed(entry[0]) or aids.get(entry[0])==module]
    status_actions=[(action, transitions) for action,(_,transitions) in TRANSITIONS.items()
                    if allowed(action) and ACTIONS[action][0]==module]
    counts=[]
    if staff and module in {"dashboard","analytics","onboarding"}:
        for title,table in (("Open vacancies","jobs WHERE status='Open'"),("Applications","candidates"),
                            ("Active employees","employees WHERE status='Active'"),("Open onboarding tasks","tasks WHERE status<>'Completed'")):
            counts.append((title,db.execute("SELECT COUNT(*) FROM "+table).fetchone()[0]))
        if module=="onboarding":
            counts.append(("Completed tasks",db.execute("SELECT COUNT(*) FROM tasks WHERE status='Completed'").fetchone()[0]))
    audit=db.execute("SELECT created,actor,action,entity,record FROM audit ORDER BY id DESC LIMIT 8").fetchall() if module=="analytics" and staff else []
    attendance_options, attendance_history = [], []
    if module=="leave":
        if staff:
            attendance_options = opts("""SELECT id,name FROM employees WHERE status='Active'
                OR EXISTS (SELECT 1 FROM attendance a WHERE a.employee=employees.id AND a.clock_out IS NULL)
                ORDER BY name""")
            attendance_history = opts("""SELECT e.name,a.clock_in,a.clock_out FROM attendance a
                JOIN employees e ON e.id=a.employee ORDER BY a.id DESC LIMIT 100""")
        else:
            attendance_options = db.execute("""SELECT e.id,e.name FROM employee_accounts ea
                JOIN employees e ON e.id=ea.employee WHERE ea.user_id=?""",(user["id"],)).fetchall()
            attendance_history = db.execute("""SELECT e.name,a.clock_in,a.clock_out FROM employee_accounts ea
                JOIN employees e ON e.id=ea.employee JOIN attendance a ON a.employee=e.id
                WHERE ea.user_id=? ORDER BY a.id DESC LIMIT 100""",(user["id"],)).fetchall()
    return dict(attendance_options=attendance_options,attendance_history=attendance_history,module=module,pages=PAGES,permitted=permitted,user=user,rows=rows,heads=heads,query=query,forms=available,
                charts=walkthrough_charts(db,module) if staff else (),
                onboarding_progress=onboarding_checklist(db) if module=="onboarding" and staff else (),
                training=learning_view(db,query) if module=="learning" and staff else None,
                policies=db.execute("SELECT code,title,text FROM hr_policies ORDER BY code").fetchall() if module=="assistant" else (),
                status_actions=status_actions,can_edit_job=allowed("job-edit"),
                can_edit_criteria=allowed("job-criteria"),can_edit_candidate=allowed("candidate-details"),
                candidate_profile=candidate_profile,
                can_edit_employee=allowed("employee-edit"),counts=counts,audit=audit,result=result,error=error,submitted=submitted or {},
                forecast=workforce_forecast() if module=="planning" else None)


async def assist(module, form):
    action=form.get("action")
    if action=="draft" and module=="jobs":
        title,skills=field(form,"title"),field(form,"skills")
        draft=await run_in_threadpool(generate,
          f"Draft a concise inclusive job description for {title}, requiring {skills}. Use job-related criteria. Do not invent pay, benefits or requirements.")
        return {"text":"Local Ollama draft" if draft else "Deterministic template. Local model unavailable.",
                "draft":draft or f"{title}\nResponsibilities: describe the work and expected outcomes.\nRequired skills: {skills}."}
    if action in {"interview-draft","onboarding-draft","communication"}:
        expected={"interview-draft":"interviews","onboarding-draft":"onboarding","communication":"assistant"}
        if expected[action]!=module:
            raise HTTPException(403,"Action unavailable in this module.")
        context=field(form,"context",1000)
        kind={"interview-draft":"structured job-related interview questions","onboarding-draft":"an onboarding message","communication":"an HR message"}[action]
        output=await run_in_threadpool(generate,f"Draft {kind} for this synthetic context: {context}. Do not invent facts or make employment decisions.")
        return {"text":"Local Ollama draft" if output else "Deterministic template. Local model unavailable.","draft":output or f"Draft {kind}: {context}. Confirm details before sending."}
    if action=="match" and module=="skills":
        with database() as db:
            candidate=get(db,"candidates",number(form,"candidate"))
            required=get(db,"jobs",candidate["job_id"])["skills"]
        literal=skill_evidence(required,candidate["resume"])
        suggested=await run_in_threadpool(semantic_evidence,required,candidate["resume"])
        return {"text":"Human review required. Similarity suggests passages; it does not measure qualification.",
          "literal":literal,"semantic":suggested,"show_semantic":True}
    if action=="gaps" and module=="learning":
        with database() as db:
            employee=get(db,"employees",number(form,"employee"))
        literal=skill_evidence(field(form,"required"),employee["skills"])
        with database() as db:
            courses=recommended_courses(db,literal)
        return {"text":"This comparison uses the human-confirmed employee skills record. A missing entry prompts a conversation with the employee. Résumé screening does not set training gaps.",
                "literal":literal,"courses":courses,"show_courses":True}
    if action=="ask" and module=="assistant":
        answer,sources=await run_in_threadpool(policy_answer,field(form,"question",500))
        return {"text":answer,"sources":sources}
    raise HTTPException(403,"This action is unavailable.")


@app.api_route("/",methods=["GET","POST"],response_class=HTMLResponse)
async def home(request:Request,module:str="",q:str="",profile:int|None=None):
    try:
        user,token=require_user(request)
    except HTTPException:
        if request.method=="GET":
            return RedirectResponse("/login",303)
        raise
    module=module or ("portal" if user["role"]=="Applicant" else "dashboard")
    if module not in PAGES or not can_view(user,module):
        raise HTTPException(403,"This module is unavailable for your role.")
    result=None
    error=None
    submitted={}
    status=200
    if request.method=="POST":
        async with request.form(max_files=1,max_fields=16,max_part_size=16000) as form:
            verify_form(token,form)
            submitted={k:v for k,v in form.items() if isinstance(v,str)}
            action=form.get("action")
            try:
                if action in ACTIONS:
                    if ACTIONS[action][0]!=module or user["role"] not in ACTIONS[action][1]:
                        raise HTTPException(403,"Action unavailable for this module or role.")
                    text=None
                    upload=form.get("pdf")
                    if action=="apply" and getattr(upload,"filename",""):
                        raw=await upload.read(2_000_001)
                        if len(raw)>2_000_000:
                            raise HTTPException(422,"Use a PDF or text upload of at most 2 MB.")
                        try:
                            if raw.startswith(b"%PDF"):
                                text=extract_pdf(raw)
                            elif upload.filename.lower().endswith(".txt"):
                                text=raw.decode("utf-8-sig").strip()[:12000]
                                if not text or "\x00" in text:
                                    raise ValueError("The text file has no readable content.")
                            else:
                                raise ValueError("Use a readable PDF or UTF-8 text file.")
                        except ValueError as exc:
                            raise HTTPException(422,str(exc)) from exc
                    with database() as db:
                        record=execute(db,user,form,text)
                    destination="/?module="+module+"&saved=1"
                    if action=="candidate-details":
                        destination+=f"&profile={record}"
                    return RedirectResponse(destination,303)
                result=await assist(module,form)
                if action=="draft":
                    submitted["description"]=result["draft"]
            except HTTPException as exc:
                error,status=exc.detail,exc.status_code
    with database() as db:
        data=get_view(db,user,module,q[:100],submitted,result,error,profile)
    return render("workspace.html",status,**data,csrf=digest("form:"+token),
                  saved=request.query_params.get("saved")=="1")


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--provision",choices=ROLES)
    parser.add_argument("--email")
    parser.add_argument("--employee-id", type=int, help="Link a new Employee account to an existing synthetic employee.")
    args=parser.parse_args()
    if args.provision:
        from getpass import getpass
        provision(args.provision,args.email or "",getpass("Synthetic account password: "),args.employee_id)
    else:
        import uvicorn
        uvicorn.run(app,host="127.0.0.1",port=int(os.getenv("TALENT_PORT","3102")))
