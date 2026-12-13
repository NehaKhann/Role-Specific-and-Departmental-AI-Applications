# Day 02 speaker notes

## 051. Artificial intelligence in Human Resources

Open with industry pressures: application volume, disconnected workflows and manual reviews. The film uses illustrative scenes and establishes the human decision boundary.

## 052. Day 2 roadmap

Introduce the four applications, the six technical methods and the order of the walkthrough. Architecture precedes the software evidence.

## 053. One decision changes the next HR step

A staffing requirement becomes a vacancy and a candidate record. The same recruitment decisions determine what reaches onboarding.

## 054. Where traditional HR gets stuck

Explain the cost of reviewing disconnected forms: a recruiter may repeat checks and a manager can lose a decision's rationale.

## 055. Exceptions still need human judgement

Use missing qualification evidence as an exception. The recruiter asks for clarification and records the response before advancing.

## 056. Four mandatory HR applications

Distinguish the job description draft, evidence-assisted screening, task generation and training recommendations as separate decisions.

## 057. From administrative work to decisions

Explain how role permission, dated tasks and audit event records make handoffs traceable.

## 058. Six technologies, six outputs

Group the six methods by output: extracted text, similarity, editable drafts, cited retrieval, aggregate forecasts and deterministic actions.

## 059. From an uploaded PDF to inspectable text

The uploaded PDF is text-based. Extraction yields source sentences, which can be inspected without trusting a model prediction.

## 060. What the similarity scores mean

Cosine similarity compares embeddings. A close vector does not certify experience and no score determines candidate status.

## 061. A role brief becomes an editable draft

The prompt specifies job-related skills and asks the model to avoid invented terms. The captured local draft was edited before saving.

## 062. A policy answer with an inspectable source

A question is embedded and compared with stored policy chunks. Source IDs validate reference use, but they do not prove every generated claim.

## 063. Holdout results for workforce planning

Explain chronological holdouts. At each cutoff the trend fits prior months only. Average the four absolute misses in people.

## 064. Rules generate the onboarding schedule

The task rules run after a stored offer decision. Database transactions preserve the employee, tasks and reminder records together.

## 065. Resume screening starts with source evidence

The application separates extracted words from an employment decision. A reviewer checks evidence and can request clarification.

## 066. A similarity score supports review

Point to the real direct and semantic passages side by side. A mismatch is a prompt to inspect the original resume.

## 067. Review the generated description before opening

Use the captured prompt inputs and draft response, then explain why opening a vacancy requires human review of the edited text.

## 068. Automatic reminders from a recorded start date

The scenario creates three tasks using the stored start date. Completion comes from workflow status and is visible in the task rows.

## 069. A real skills gap suggests a course

Explain the observed Python evidence and the SQL gap. The course recommendation is a catalogue lookup against missing skills.

## 070. Fairness, privacy and responsible AI

The prototype uses fictional records and limits permissions locally. Review practices and data quality must be evaluated before production.

## 071. Introducing TalentMatch AI

Define the problem as handoff integrity across staffing, recruitment, onboarding and development records.

## 072. Business and software requirements

Separate the workflow requirements from deployment constraints. Transactions, synthetic data and role checks support a controlled demonstration.

## 073. Fifteen connected HR modules

Trace the three departmental groups and identify which workflow produces each important record.

## 074. User roles and access permissions

The matrix is generated from the actual module permissions. Backend action checks are more restrictive than module access.

## 075. Complete system architecture

FastAPI uses SQLite for all stored HR decisions and loopback Ollama for local inference. The two services have separate failure modes.

## 076. Frontend, backend and HTTP responses

Explain the observed status codes. A health request is anonymous, software actions require a session, and a duplicate operation is rejected.

## 077. SQLite entity relationships

Follow the foreign keys from staffing plans to jobs, candidates and employees. Additional detail, policy, history and training entities are in the generated schema guide.

## 078. Six AI and automation pipelines

Identify precisely which pipelines call Qwen, which use embeddings, which fit a trend, and which execute only database rules.

## 079. The approved case becomes onboarding work

Track the same recorded IDs through the workflow and point out the offer approval and acceptance checkpoints.

## 080. TalentMatch AI product advertisement

This 90-second film follows an entirely separate product story with genuine browser recording frames and a distinct original score.

## 081. Executive HR dashboard

Open vacancies, applications, headcount and unfinished onboarding tasks are independent database counts. The case adds one application.

## 082. Workforce planning

The application shows 24 stored monthly observations. Read test errors separately from the next staffing estimate.

## 083. Jobs and vacancies

Show the newly opened synthetic vacancy and explain how the editable draft precedes publication.

## 084. Candidate application portal

The applicant sees their own submissions. The case uploads a text-based PDF and the saved application appears with its vacancy.

## 085. Applicant tracking system

The application extracts source text from digital PDFs. Literal matching finds explicit skill mentions, while semantic similarity locates related passages. A recruiter read the fictional Alex Morgan résumé and confirmed the qualification and two whole years of experience. Saving those details leaves the recruitment status alone. Record the human review separately.

## 086. Résumé screening and skills matching

Read the extracted evidence and similarity scores for individual requirements. Do not interpret cosine similarity as a probability.

## 087. Interview management

The interview is linked to the same candidate. The completed status is required before drafting an offer in this workflow.

## 088. Offer management

The manager approves the simulated offer and records acceptance. The software never sends an actual offer.

## 089. Employee onboarding

The hiring decision creates three dated onboarding tasks. The browser walkthrough completes one task; the other two remain visible.

## 090. Employee management

The employee record stores the department and human-confirmed Python skill. It is linked to the candidate via a foreign key.

## 091. Leave requests and decisions

The implementation records leave requests and decisions. Attendance punches, shift clocking and payroll calculations are outside its scope.

## 092. Performance management

A manager records a development goal and marks the performance record reviewed. The model does not rate the employee.

## 093. Learning and development

Timing is calculated against the local date and unit progress comes from stored assignment data. Look at overdue and completion together.

## 094. Workforce analytics

Recent audit entries show actor, action, area and record. Use those links to trace a decision back to operational data.

## 095. AI human resources policy assistant

The assistant cites the security onboarding passage. The source says seven days, and users can check the citation directly.

## 096. One verified case, six linked records

Follow the job, application, interview, offer, employee and task IDs from one completed Chromium workflow.

## 097. What the verification covered

Summarise the evidence types and distinguish deterministic process checks from local model verification.

## 098. Business value and operational decisions

Explain the operational value as clearer records and easier review. No time savings or hiring quality gains were measured.

## 099. Enterprise deployment and limitations

Production use would require identity integration, security and fairness review, observed outcomes and validation on approved data.

## 100. Four ways TalentMatch AI supports HR

Close with the four practical applications and name their human review points. Focus on evidence, workflow and decision responsibility.
