# Day 02 slide manifest

| Slide | Title | Evidence or layout |
|---|---|---|
| 051 | Artificial intelligence in Human Resources | video: opening |
| 052 | Day 2 roadmap | flow: Business problem > AI methods > Architecture > Website > Evidence |
| 053 | One decision changes the next HR step | bands: Staffing pressure=Workload growth creates a documented staffing requirement./Evidence review=A candidate submits evidence and a recruiter records what needs clarification./Handoff=A recorded hiring outcome drives the start date, onboarding tasks and later training. |
| 054 | Where traditional HR gets stuck | compare: Before: Manually compare resumes, reconcile spreadsheets and chase overdue induction tasks./With AI assistance: Extract source text, draft editable materials and surface skills gaps. Workflow rules assign and track tasks. |
| 055 | Exceptions still need human judgement | bands: Missing skill evidence=Ask for clarification and review the original resume./Cancelled interview=Record the status and arrange a new human review outside the cancelled appointment./Declined offer=Record rejection. Employee creation requires an eligible approved or accepted offer. |
| 056 | Four mandatory HR applications | four: Resume screening=Inspect extracted evidence before assessing criteria./Job descriptions=Draft from a vacancy brief, then edit and approve./Onboarding=Create timed tasks after a recorded hiring decision./Training needs=Compare confirmed skills with role expectations and review course recommendations. |
| 057 | From administrative work to decisions | flow: Staffing request > Evidence review > Human decision > Task tracking |
| 058 | Six technologies, six outputs | bands: Language processing and embeddings=Natural language processing extracts source evidence. Embeddings retrieve related passages and expose similarity scores./Generation and retrieval=Local Qwen drafts text. Policy retrieval grounds answers in cited stored passages./Prediction and automation=Linear regression estimates staffing. State rules create onboarding tasks from an approved decision. |
| 059 | From an uploaded PDF to inspectable text | bands: Input=Application #49 contains the uploaded text-based PDF./Processing=Extract page text and search for job-related phrases./Output and decision=Python: built recurring operations reports. Review the original passage. Scanned PDFs need transcription. |
| 060 | What the similarity scores mean | bands: Input=Vacancy requirements include Python, SQL and reporting./Observed scores=Python 0.47 / SQL 0.49 / reporting 0.61./Interpretation=Higher similarity means related vector direction. Review the evidence before drawing a conclusion. |
| 061 | A role brief becomes an editable draft | bands: Inputs=Role: Synthetic Portfolio Reporting Analyst. Skills: Python, SQL and reporting./Prompt=Draft a concise inclusive description with these job-related skills. Do not invent terms./Actual draft excerpt=Synthetic Portfolio Reporting Analyst Job Overview: The Synthetic Portfolio Reporting Analyst is responsible for developing and maintaining sophisticated reporting tools and... |
| 062 | A policy answer with an inspectable source | bands: Question=When must new hires complete security training?/Retrieved passage=P01 specifies seven days for new hires./Actual model response=[P01] Security onboarding: New hires must complete security training within seven days. |
| 063 | Holdout results for workforce planning | chart: Stored 24-month staffing series |
| 064 | Rules generate the onboarding schedule | bands: Condition=Offer #21 reached Accepted after a completed interview./Database output=Employee #53 received 3 onboarding tasks./Control=Duplicate employees are blocked. Rules set task dates without model inference. |
| 065 | Resume screening starts with source evidence | image: 06-skills |
| 066 | A similarity score supports review | image: 06-skills |
| 067 | Review the generated description before opening | image: 16-local-draft |
| 068 | Automatic reminders from a recorded start date | image: 09-onboarding |
| 069 | A real skills gap suggests a course | image: 17-training-gap |
| 070 | Fairness, privacy and responsible AI | compare: Model role: retrieve evidence, draft language and report aggregate results./Human role: check the source, decide and document the reasons. |
| 071 | Introducing TalentMatch AI | compare: Business objective: Give HR a shared view of evidence and the next action./Design scope: Local synthetic data, editable drafts, role checks and reversible test runs. |
| 072 | Business and software requirements | compare: Functional: shortlist evidence, draft, human approval, onboarding and learning./Operational: local execution, role restrictions, synthetic data and traceable changes. |
| 073 | Fifteen connected HR modules | compare: Plan and recruit: Dashboard, Planning, Jobs, Portal, Applications, Skills, Interviews, Offers./Operate and develop: Onboarding, Employees, Leave, Performance, Learning, Analytics, Assistant. |
| 074 | User roles and access permissions | matrix: Role map derived from application/auth.py. |
| 075 | Complete system architecture | flow: Browser > FastAPI and role checks > SQLite and audit > Local Ollama when requested |
| 076 | Frontend, backend and HTTP responses | bands: GET /health=200 OK with synthetic local demonstration scope./Employees request=GET /?module=employees returns 403 Forbidden for the applicant./Duplicate offer=POST /?module=offers returns 409 Conflict for candidate #49. |
| 077 | SQLite entity relationships | erd: Extended demonstration tables are included in the generated schema guide. |
| 078 | Six AI and automation pipelines | pipelines: Document processing, embeddings, generation, retrieval, forecasting and automation. |
| 079 | The approved case becomes onboarding work | bands: Recruitment=Vacancy #14 > application #49 > completed interview #34./Human decision=Offer #21 is Accepted. The role check allows the manager to approve and record acceptance./Transaction=Employee #53 and 3 dated tasks were stored. Repeated creation is rejected. |
| 080 | TalentMatch AI product advertisement | video: product |
| 081 | Executive HR dashboard | image: 01-dashboard |
| 082 | Workforce planning | image: 02-planning |
| 083 | Jobs and vacancies | image: 03-jobs |
| 084 | Candidate application portal | image: 04-portal |
| 085 | Applicant tracking system | [Chrome capture of the saved human confirmation](../assets/images/talent-085-confirm-details.png) |
| 086 | Résumé screening and skills matching | image: 06-skills |
| 087 | Interview management | image: 07-interviews |
| 088 | Offer management | image: 08-offers |
| 089 | Employee onboarding | image: 09-onboarding |
| 090 | Employee management | image: 10-employees |
| 091 | Leave requests and decisions | image: 11-leave |
| 092 | Performance management | image: 12-performance |
| 093 | Learning and development | image: 13-learning |
| 094 | Workforce analytics | image: 14-analytics |
| 095 | AI human resources policy assistant | image: 15-assistant |
| 096 | One verified case, six linked records | bands: Plan and application=Staffing requirement #8, vacancy #14 and candidate #49./Interview and offer=Interview #34 is Completed. Offer #21 is Accepted./Employee and tasks=Employee #53 has 3 tasks. 1 was completed in this walkthrough. |
| 097 | What the verification covered | bands: Document processing, embeddings, generation=PDF text extraction, real similarity scores and a human-edited Qwen draft./Retrieval, forecasting and automation=P01 cited, 1.50 baseline versus 1.05 trend mean absolute error, and three stored onboarding tasks./Software and workflow=Five automated tests with live inference enabled, browser checks across 15 modules and persisted linked recruitment records. |
| 098 | Business value and operational decisions | compare: Review conditions: check what is known before acting./Measure in deployment: time, data quality, false matches and user outcomes. No productivity claims were measured here. |
| 099 | Enterprise deployment and limitations | compare: Today: local synthetic workspace, human decisions and bounded automation./Before deployment: organisational controls, load testing, fairness review and incident response. |
| 100 | Four ways TalentMatch AI supports HR | four: Screen resumes=Inspect PDF evidence and compare job-related skills./Draft job descriptions=Generate a vacancy draft, then review and edit it./Automate onboarding=Create dated tasks from a verified hiring decision./Identify training needs=Compare confirmed skills with role expectations and inspect course options. |
