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

## Windows launcher without PowerShell scripts

Run these commands from the Day 2 folder in Command Prompt. If the existing project dependencies are available in a Python environment, set TALENT_PYTHON to its executable. When installation is needed, the first command provisions the pinned dependencies.

~~~cmd
START.cmd --install
START.cmd --provision Administrator --email admin@example.test
START.cmd
~~~

Enter a new local password at the prompt. Open http://127.0.0.1:3102. Stop the foreground server with Ctrl+C. Set TALENT_DB before launch if you want a separate synthetic database. This launcher does not change Windows execution policy.

In Jobs and Vacancies, expand Edit stored details on a draft vacancy to revise its title, required skills and description before opening it. In Employee Management, the same control updates the department and confirmed work skills of an active synthetic employee. Each update appears in the audit. Opening a vacancy or deactivating an employee changes which edits are allowed.
## Rich synthetic walkthrough

From the Day 2 folder, use the same Python environment that runs the app:

~~~cmd
.venv\Scripts\python.exe application\demo_data.py
~~~

Set TALENT_DB to an isolated SQLite path to reproduce the catalogue independently. The installer creates a version marker in the same transaction as the new records. Repeating it preserves earlier records, accounts and edits. The data describes a fictional scenario anchored on 9 December 2026. Deadlines are compared with the current local date.

The seed adds 51 employee profiles, 12 vacancies, 48 candidates, 33 interviews, 20 offers, 36 onboarding tasks, 34 leave requests, 45 performance records, 78 training assignments, 12 courses and 24 monthly staffing observations. Role permissions apply throughout. The existing synthetic applicant account can see its demonstration submissions, and the Administrator can see all 15 modules.

In Learning and Development, search for Overdue, Upcoming, Required, a department or an employee. Use Compare skills and recommend courses to match missing documented skills to the stored course catalogue. The completion rate counts completed assignments divided by total assignments. Individual progress reflects stored completed units, with completed assignments displayed as 100 percent. Forecasting uses stored monthly observations, while the dashboard and analytics aggregate the current operational database.

## Attendance and leave

A manager or administrator can select an employee, click **Clock in**, and later click **Clock out**. Employees can record and see only the shifts belonging to their linked record. To provision a separate employee sign-in, find its record number in Employee Management and use the existing Python environment:

```powershell
python application/app.py --provision Employee --email attendance@example.test --employee-id 1
```

Enter the synthetic password at the prompt. Use an unused synthetic email and an active employee record. Clock-in requires an active employee, no open shift and no approved leave on the local date. Clock-out closes the existing shift. The server records UTC timestamps, and the workspace displays up to 100 recent shifts. Both actions write to the audit trail. The workflow does not calculate payroll.

## Correcting recruitment records

Use the [practical execution guide](../../Practical-Execution-Guides/TalentMatch_AI_Practical_Execution_Guide.pdf) for the seven-skill example, observed scores and exact workflow steps. Learning and Development can record agreed activities against an employee. It has no course-authoring interface. The verified Machine Learning gap had no matching catalogue course.

In **Jobs and Vacancies**, find the open vacancy and expand **Correct required skills**. Enter the individual skills separated by commas and select **Save corrected skills**. Future screening for linked applications uses the corrected criteria. Draft vacancies use **Edit stored details**.

In **Applicant Tracking System**, locate the application and choose **Confirm details**. Read the submitted résumé or obtain clarification first. Enter the verified qualification and whole years of experience and select **Save confirmed details**. Leave both unrecorded while either field is unclear. This does not change the recruitment status. Use **Record human review** to record your separate assessment. Pasted text and readable PDF uploads use the same review workflow.
