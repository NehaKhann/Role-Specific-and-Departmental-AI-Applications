"""Targeted final exhibits and presenter notes built from captured workflow evidence."""
import json
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[2]
DATA=ROOT/"assets/charts"

def artifact(name):
    return json.loads((DATA/name).read_text(encoding="utf-8-sig"))

def clipped(text,max_chars):
    value=re.sub(r"\s+"," ",text.replace("**","")).strip()
    if len(value)<=max_chars:
        return value
    return value[:max_chars].rsplit(" ",1)[0]+"..."

NOTES = (
    "Open with industry pressures: application volume, disconnected workflows and manual reviews. The film uses illustrative scenes and establishes the human decision boundary.",
    "Introduce the four applications, the six technical methods and the order of the walkthrough. Architecture precedes the software evidence.",
    "A staffing requirement becomes a vacancy and a candidate record. The same recruitment decisions determine what reaches onboarding.",
    "Explain the cost of reviewing disconnected forms: a recruiter may repeat checks and a manager can lose a decision's rationale.",
    "Use missing qualification evidence as an exception. The recruiter asks for clarification and records the response before advancing.",
    "Distinguish the job description draft, evidence-assisted screening, task generation and training recommendations as separate decisions.",
    "Explain how role permission, dated tasks and audit event records make handoffs traceable.",
    "Group the six methods by output: extracted text, similarity, editable drafts, cited retrieval, aggregate forecasts and deterministic actions.",
    "The uploaded PDF is text-based. Extraction yields source sentences, which can be inspected without trusting a model prediction.",
    "Cosine similarity compares embeddings. A close vector does not certify experience and no score determines candidate status.",
    "The prompt specifies job-related skills and asks the model to avoid invented terms. The captured local draft was edited before saving.",
    "A question is embedded and compared with stored policy chunks. Source IDs validate reference use, but they do not prove every generated claim.",
    "Explain chronological holdouts. At each cutoff the trend fits prior months only. Average the four absolute misses in people.",
    "The task rules run after a stored offer decision. Database transactions preserve the employee, tasks and reminder records together.",
    "The application separates extracted words from an employment decision. A reviewer checks evidence and can request clarification.",
    "Point to the real direct and semantic passages side by side. A mismatch is a prompt to inspect the original resume.",
    "Use the captured prompt inputs and draft response, then explain why opening a vacancy requires human review of the edited text.",
    "The scenario creates three tasks using the stored start date. Completion comes from workflow status and is visible in the task rows.",
    "Explain the observed Python evidence and the SQL gap. The course recommendation is a catalogue lookup against missing skills.",
    "The prototype uses fictional records and limits permissions locally. Review practices and data quality must be evaluated before production.",
    "Define the problem as handoff integrity across staffing, recruitment, onboarding and development records.",
    "Separate the workflow requirements from deployment constraints. Transactions, synthetic data and role checks support a controlled demonstration.",
    "Trace the three departmental groups and identify which workflow produces each important record.",
    "The matrix is generated from the actual module permissions. Backend action checks are more restrictive than module access.",
    "FastAPI uses SQLite for all stored HR decisions and loopback Ollama for local inference. The two services have separate failure modes.",
    "Explain the observed status codes. A health request is anonymous, software actions require a session, and a duplicate operation is rejected.",
    "Follow the foreign keys from staffing plans to jobs, candidates and employees. Additional detail, policy, history and training entities are in the generated schema guide.",
    "Identify precisely which pipelines call Qwen, which use embeddings, which fit a trend, and which execute only database rules.",
    "Track the same recorded IDs through the workflow and point out the offer approval and acceptance checkpoints.",
    "This 90-second film follows an entirely separate product story with genuine browser recording frames and a distinct original score.",
    "Open vacancies, applications, headcount and unfinished onboarding tasks are independent database counts. The case adds one application.",
    "The application shows 24 stored monthly observations. Read test errors separately from the next staffing estimate.",
    "Show the newly opened synthetic vacancy and explain how the editable draft precedes publication.",
    "The applicant sees their own submissions. The case uploads a text-based PDF and the saved application appears with its vacancy.",
    "The application extracts source text from digital PDFs. Literal matching finds explicit skills and semantic similarity retrieves related passages. A recruiter confirmed the synthetic qualification and two years of experience. Record human review separately.",
    "Read the extracted evidence and similarity scores for individual requirements. Do not interpret cosine similarity as a probability.",
    "The interview is linked to the same candidate. The completed status is required before drafting an offer in this workflow.",
    "The manager approves the simulated offer and records acceptance. The software never sends an actual offer.",
    "The hiring decision creates three dated onboarding tasks. The browser walkthrough completes one task; the other two remain visible.",
    "The employee record stores the department and human-confirmed Python skill. It is linked to the candidate via a foreign key.",
    "The implementation records leave requests and decisions. Attendance punches, shift clocking and payroll calculations are outside its scope.",
    "A manager records a development goal and marks the performance record reviewed. The model does not rate the employee.",
    "Timing is calculated against the local date and unit progress comes from stored assignment data. Look at overdue and completion together.",
    "Recent audit entries show actor, action, area and record. Use those links to trace a decision back to operational data.",
    "The assistant cites the security onboarding passage. The source says seven days, and users can check the citation directly.",
    "Follow the job, application, interview, offer, employee and task IDs from one completed Chromium workflow.",
    "Summarise the evidence types and distinguish deterministic process checks from local model verification.",
    "Explain the operational value as clearer records and easier review. No time savings or hiring quality gains were measured.",
    "Production use would require identity integration, security and fairness review, observed outcomes and validation on approved data.",
    "Close with the four practical applications and name their human review points. Focus on evidence, workflow and decision responsibility.",
)

def final_content(slides):
    e=artifact("final-browser-evidence.json")
    derived=artifact("final-workflow-records.json")
    forecasts=artifact("workforce.json")
    offer=derived["offer"]
    emp=derived["employee"]
    candidate=e["candidate"]
    forecast_mae=forecasts["mae"]
    policy_response=clipped(e["policy"].split("Retrieved passages",1)[0].split("evidence:",1)[-1],135)
    score=" / ".join(f"{row[0]} {row[1]}" for row in e["skills"][1])
    hint={}

    def update(n,title,caption,kind,data):
        slides[n-51]=[title,caption,kind,data]

    update(51,"Artificial intelligence in Human Resources","Recruitment volume, manual screening and disconnected HR records create pressure across the industry.","video","opening")
    update(53,"One decision changes the next HR step","Recruitment, onboarding and development share a chain of business decisions.","bands","Staffing pressure=Workload growth creates a documented staffing requirement.|Evidence review=A candidate submits evidence and a recruiter records what needs clarification.|Handoff=A recorded hiring outcome drives the start date, onboarding tasks and later training.")
    update(54,"Where traditional HR gets stuck","Disconnected tools make it harder to track evidence, handoffs and follow-up.","compare","Before: Manually compare resumes, reconcile spreadsheets and chase overdue induction tasks.|With AI assistance: Extract source text, draft editable materials and surface skills gaps. Workflow rules assign and track tasks.")
    update(55,"Exceptions still need human judgement","A cancelled interview, missing evidence or declined offer changes the next action.","bands","Missing skill evidence=Ask for clarification and review the original resume.|Cancelled interview=Record the status and arrange a new human review outside the cancelled appointment.|Declined offer=Record rejection. Employee creation requires an eligible approved or accepted offer.")
    update(56,"Four mandatory HR applications","Each application takes an input and helps a person make or record a decision.","four","Resume screening=Inspect extracted evidence before assessing criteria.|Job descriptions=Draft from a vacancy brief, then edit and approve.|Onboarding=Create timed tasks after a recorded hiring decision.|Training needs=Compare confirmed skills with role expectations and review course recommendations.")
    update(57,"From administrative work to decisions","A workforce request becomes a vacancy, an evidence review and a tracked staffing outcome.","flow","Staffing request > Evidence review > Human decision > Task tracking")
    update(58,"Six technologies, six outputs","Some pipelines use models. Onboarding uses deterministic workflow rules.","bands","Language processing and embeddings=Natural language processing extracts source evidence. Embeddings retrieve related passages and expose similarity scores.|Generation and retrieval=Local Qwen drafts text. Policy retrieval grounds answers in cited stored passages.|Prediction and automation=Linear regression estimates staffing. State rules create onboarding tasks from an approved decision.")
    update(59,"From an uploaded PDF to inspectable text","The applicant uploaded a synthetic text-based PDF in the verified browser workflow.","bands",f'Input=Application #{candidate} contains the uploaded text-based PDF.|Processing=Extract page text and search for job-related phrases.|Output and decision={clipped(e["skills"][0][0][1],93)} Review the original passage. Scanned PDFs need transcription.')
    update(60,"What the similarity scores mean","The model compares requirement and passage embeddings with cosine similarity.","bands",f'Input=Vacancy requirements include Python, SQL and reporting.|Observed scores={score}.|Interpretation=Higher similarity means related vector direction. Review the evidence before drawing a conclusion.')
    update(61,"A role brief becomes an editable draft","Qwen generated a draft from the verified vacancy brief. A person reviewed the text before opening the vacancy.","bands",f'Inputs=Role: Synthetic Portfolio Reporting Analyst. Skills: Python, SQL and reporting.|Prompt=Draft a concise inclusive description with these job-related skills. Do not invent terms.|Actual draft excerpt={clipped(e["draft"],180)}')
    update(62,"A policy answer with an inspectable source","The verified assistant response retrieved and cited a stored synthetic onboarding policy.","bands",f"Question=When must new hires complete security training?|Retrieved passage=P01 specifies seven days for new hires.|Actual model response={policy_response}")
    update(63,"Holdout results for workforce planning","Each model uses only earlier months. Compare average absolute misses across the last four observed months.","chart","Stored 24-month staffing series")
    update(64,"Rules generate the onboarding schedule","A recorded human decision triggers a SQLite transaction that creates the employee, tasks and simulated reminders.","bands",f'Condition=Offer #{offer[0]} reached {offer[1]} after a completed interview.|Database output=Employee #{emp[0]} received {len(derived["tasks"])} onboarding tasks.|Control=Duplicate employees are blocked. Rules set task dates without model inference.')
    update(65,"Resume screening starts with source evidence","Text extracted from the case PDF appears next to the vacancy requirements.","image","06-skills")
    update(66,"A similarity score supports review","Compare the actual passage with the job criterion. Record a human review before the application advances.","image","06-skills")
    update(67,"Review the generated description before opening","The draft is editable. The stored job text includes a human revision from the demonstration.","image","16-local-draft")
    update(68,"Automatic reminders from a recorded start date","The scenario creates dated tasks and local reminder records from the approved recruitment workflow.","image","09-onboarding")
    update(69,"A real skills gap suggests a course","The scenario compares confirmed Python evidence with a role expectation for Python and SQL.","image","17-training-gap")
    update(76,"Frontend, backend and HTTP responses","The browser submits HTML forms to FastAPI. Session checks, role permissions and validation run on the server.","bands",f'GET /health={e["health"]["status"]} OK with {e["health"]["body"]["scope"]} scope.|Employees request=GET /?module=employees returns {derived["http"]["blocked"]} Forbidden for the applicant.|Duplicate offer=POST /?module=offers returns {derived["http"]["duplicate"]} Conflict for candidate #{candidate}.')
    update(77,"SQLite entity relationships","Core recruitment and workforce tables show the actual primary keys, foreign keys and cardinalities.","erd","Extended demonstration tables are included in the generated schema guide.")
    update(79,"The approved case becomes onboarding work","The recruitment record remains linked to the employee and the tasks created by the transaction.","bands",f'Recruitment=Vacancy #{e["job"]} > application #{candidate} > completed interview #{derived["interview"][0]}.|Human decision=Offer #{offer[0]} is {offer[1]}. The role check allows the manager to approve and record acceptance.|Transaction=Employee #{emp[0]} and {len(derived["tasks"])} dated tasks were stored. Repeated creation is rejected.')
    update(80,"TalentMatch AI product advertisement","A separate product film follows a real synthetic workflow from job drafting to onboarding and development.","video","product")
    update(91,"Leave requests and decisions","The site records synthetic leave dates and human decisions. Attendance clocking is outside the implementation.","image","11-leave")
    update(96,"One verified case, six linked records","This Chromium walkthrough follows the same application from a staffing request to an employee and onboarding tasks.","bands",f'Plan and application=Staffing requirement #{derived["plan"]}, vacancy #{e["job"]} and candidate #{candidate}.|Interview and offer=Interview #{derived["interview"][0]} is {derived["interview"][1]}. Offer #{offer[0]} is {offer[1]}.|Employee and tasks=Employee #{emp[0]} has {len(derived["tasks"])} tasks. {sum(x[2]=="Completed" for x in derived["tasks"])} was completed in this walkthrough.')
    update(97,"What the verification covered","The demonstration used an isolated synthetic database and actual local inference.","bands",f'Document processing, embeddings, generation=PDF text extraction, real similarity scores and a human-edited Qwen draft.|Retrieval, forecasting and automation=P01 cited, {forecast_mae[0]:.2f} baseline versus {forecast_mae[1]:.2f} trend mean absolute error, and three stored onboarding tasks.|Software and workflow=Five automated tests with live inference enabled, browser checks across 15 modules and persisted linked recruitment records.')
    update(100,"Four ways TalentMatch AI supports HR","Use evidence, apply the relevant workflow and keep consequential decisions accountable to people.","four","Screen resumes=Inspect PDF evidence and compare job-related skills.|Draft job descriptions=Generate a vacancy draft, then review and edit it.|Automate onboarding=Create dated tasks from a verified hiring decision.|Identify training needs=Compare confirmed skills with role expectations and inspect course options.")

    hint.update({
      65:("PDF evidence",e["skills"][0][0][1]),
      66:("Observed similarity",score+". Use these values to locate related evidence for the human reviewer."),
      67:("Actual Qwen excerpt",clipped(e["draft"],160)),
      68:("Verified task dates"," / ".join(x[0]+" "+x[1] for x in derived["tasks"])),
      69:("Observed course match","Python was documented. SQL was a gap, so the catalogue returned SQL Foundations."),
      81:("Live synthetic counts","52 employees and 13 vacancies across all statuses, plus 48 candidates before the linked case."),
      82:("Historical error",f"Baseline {forecast_mae[0]:.2f}, trend {forecast_mae[1]:.2f} people across four holdouts."),
      83:("Reviewed draft opened",f"Vacancy #{e['job']} links to workforce requirement #{derived['plan']}. Human review precedes opening."),
      84:("Own submission",f"The applicant sees their application #{candidate} for vacancy #{e['job']}."),
      85:("Human confirmation","A recruiter confirmed Alex Morgan’s software engineering degree and two years of experience. Saving these details leaves the recruitment status unchanged."),
      86:("Compare actual passages",score+". Similarity is advisory and does not update hiring status."),
      87:("Completed interview",f"The form shows how to schedule an interview. In the separate saved case, completed interview #{derived['interview'][0]} links to application #{candidate}."),
      88:("Accepted offer",f"Offer #{offer[0]} was approved and then marked {offer[1].lower()} by the human manager."),
      89:("Task schedule"," / ".join(x[0]+" "+x[1] for x in derived["tasks"])),
      90:("Linked employee",f"The form shows another eligible offer. The linked walkthrough created employee #{emp[0]} with confirmed Python skills."),
      91:("Two days requested","1 to 2 March 2027. The manager approved the submitted synthetic leave request."),
      92:("Human review","The manager recorded a goal to complete a SQL validation exercise and moved the record to Reviewed."),
      93:("16 of 78 complete","The seeded catalogue has 12 courses. At capture, 28 assignments were overdue and 34 upcoming."),
      94:("Trace the decision",f"The audit records actor, action, area and ID. Follow recent interactions for candidate #{candidate}."),
      95:("P01 / security onboarding","The policy requires security training within seven days. Inspect the cited source before acting."),
    })
    return hint
