# Start TalentMatch AI

From this directory in PowerShell, with Python 3.12 available, provision a local synthetic administrator and then start the server.

```powershell
.\START.ps1 -Install -AccountRole Administrator -Email admin@example.test
.\START.ps1
```

Set a new local password at the prompt. Provision a separate Recruiter, Hiring manager, Employee or Applicant by substituting that role and a different example.test address. Open http://127.0.0.1:3102. Stop with Ctrl+C in the launch terminal or run .\STOP.ps1 for this port. The installation switch installs the pinned requirements. Set -Port and -Database to use a separate listener and SQLite file. If execution policy blocks the scripts, use an approved terminal policy or invoke Python explicitly from this directory using the commands below.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe application/app.py --provision Administrator --email admin@example.test
.\.venv\Scripts\python.exe application/app.py
```

Have local Ollama running with qwen2.5:3b and all-minilm when using local generation and semantic retrieval. Use the settings in [.env.example](../.env.example) as PowerShell environment variables to override defaults. When local inference is unavailable the site labels templates and withholds unsupported policy answers. Do not enter personal details or real HR records.

| Module | Try this and interpret the result |
|---|---|
| Executive HR Dashboard | Compare open vacancies, stored applications, active employees and incomplete onboarding. These are current record counts. |
| Workforce Planning | Create a staffing requirement. Compare historical average absolute errors and treat the next estimate as a planning input. |
| Jobs and Vacancies | Link a vacancy to the requirement, run the local draft action, edit the text and open the vacancy after review. |
| Candidate Portal | Submit synthetic résumé text or a text-based PDF to an open vacancy. The browser rejects invalid or repeated submissions. |
| Applicant Tracking | Search applications and enter human review notes before advancing. |
| Résumé Screening | Compare job requirements with extracted passages. Read the direct evidence separately from semantic suggestions and verify gaps manually. |
| Interviews | Schedule a reviewed application, consult suggested interview questions and record completion. |
| Offers | Create a simulated offer after interview completion. Use a manager or administrator account to approve or withdraw it. |
| Onboarding | Create the employee from an approved offer, then view the generated tasks and their due dates. Assignments and reminder records are local and simulated. |
| Employees | Review active synthetic employees and record confirmed skills before assessing development needs. |
| Attendance and Leave | Submit a date range and review the simulated approval. There is no time-clock integration. |
| Performance | Save a human-authored development goal and mark the review complete. |
| Learning and Development | Compare required skills with confirmed evidence, agree an appropriate learning activity and save it. |
| Workforce Analytics | Inspect aggregate counts and audit entries. Entries associate an actor, operation and stored record. |
| HR Assistant | Ask when new hires must finish security training. Review the cited policy passages. Try a question about Neptune to see abstention. |
