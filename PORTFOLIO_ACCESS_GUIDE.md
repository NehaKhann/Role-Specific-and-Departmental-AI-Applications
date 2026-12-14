# Portfolio access guide

[Enterprise360 AI](http://127.0.0.1:3105/) is the main entry point. Open **Departmental Applications** to launch the four departmental websites in separate tabs. Use **Check service availability** on the same page to inspect connectivity.

## Local websites and APIs

These addresses work on the Windows computer running the portfolio. Public deployment remains cancelled.

| Application | Website | API base port | API reference | Health | Login |
| --- | --- | --- | --- | --- | --- |
| SupplyChain IQ | [Website](http://127.0.0.1:3100/) | [8101](http://127.0.0.1:8101/) | [Swagger](http://127.0.0.1:8101/docs) · [OpenAPI JSON](http://127.0.0.1:8101/openapi.json) | [Health](http://127.0.0.1:8101/health) | No |
| TalentMatch AI | [Website](http://127.0.0.1:3102/login) | [3102](http://127.0.0.1:3102/) | [Swagger](http://127.0.0.1:3102/docs) · [OpenAPI JSON](http://127.0.0.1:3102/openapi.json) | [Health](http://127.0.0.1:3102/health) | Yes |
| Customer360 AI | [Website](http://127.0.0.1:3103/) | [3103](http://127.0.0.1:3103/) | [Swagger](http://127.0.0.1:3103/docs) · [OpenAPI JSON](http://127.0.0.1:3103/openapi.json) | [Health](http://127.0.0.1:3103/health) | No |
| FinGuard AI | [Website](http://127.0.0.1:3104/) | [8104](http://127.0.0.1:8104/) | [Swagger](http://127.0.0.1:8104/docs) · [OpenAPI JSON](http://127.0.0.1:8104/openapi.json) | [Health](http://127.0.0.1:8104/api/health) | No |
| Enterprise360 AI | [Website](http://127.0.0.1:3105/) | [3105](http://127.0.0.1:3105/) | [Swagger](http://127.0.0.1:3105/docs) · [OpenAPI JSON](http://127.0.0.1:3105/openapi.json) | [Health](http://127.0.0.1:3105/health) | No |

The API base identifies the server origin. Use the health or Swagger links for a concrete route. Some TalentMatch endpoints require an authenticated session even though its API reference is visible.

## Panel access and roles

SupplyChain IQ, Customer360 AI, FinGuard AI and Enterprise360 AI open directly and have no application sign-in, demo credentials or account roles to switch. Use the default workspace in each. Enterprise360 case approvals are simulated business actions.

TalentMatch AI uses synthetic accounts, server-side role checks and password-backed sessions. Use **Administrator** for the full module walkthrough, **Recruiter** for recruiting, **Hiring manager** for workforce and decision workflows, **Employee** for self-service or **Applicant** for the application portal. Switch roles by signing out and signing in to the corresponding account. Use the password provisioned for the selected local database. Obtain it through the local-only handover or provision a synthetic account using the departmental setup instructions. Synthetic account names do not imply production identities.

| TalentMatch role | Local synthetic email |
| --- | --- |
| Administrator | `admin@example.test` |
| Recruiter | `recruiter@example.test` |
| Hiring manager | `manager@example.test` |
| Employee | `employee@example.test` |
| Applicant | `applicant@example.test` |

## Local services

| Service | Address | Check |
| --- | --- | --- |
| Ollama | [Local API](http://127.0.0.1:11434/) | [Installed models](http://127.0.0.1:11434/api/tags). Startup requires `qwen2.5:3b` and `all-minilm:latest`. |
| n8n | [Local editor](http://127.0.0.1:5678/) | [Health](http://127.0.0.1:5678/healthz). Start separately for the standalone automation walkthrough. Use the owner account for the active local profile. |
| Enterprise360 monitor | [Departmental Applications](http://127.0.0.1:3105/#departments) | [System-health API](http://127.0.0.1:3105/api/system-health). Reachability is distinct from successful model inference. |

The applications use local data files, including SQLite databases, and require no separate database listener. Keep demonstration inputs synthetic.

For copyable synthetic inputs, role-specific steps and verified outcomes, open the [Day 1–4 practical application guides](Practical-Execution-Guides/README.md). FinGuard practice uses the [document samples](Practical-Execution-Guides/FinGuard-Sample-Inputs/README.md).

## Start and stop on Windows

From the repository root in PowerShell:

```powershell
./START_PORTFOLIO.ps1
./STOP_PORTFOLIO.ps1
```

Prepare Python 3.12, Node.js, the departmental Python dependencies, the Day 1 virtual environment and built Next.js frontend, and the local Ollama executable and models. Follow the [departmental setup links](README.md) for environment details and FinGuard’s optional scanned-document OCR setup. A previously installed native n8n can be started separately with `n8n start` using its established profile. The shutdown script stops only processes recorded as owned by portfolio startup. It leaves separately started services alone. Startup logs are under `%LOCALAPPDATA%\PanelPortfolio` by default. If startup fails, inspect the relevant `.err` log and check whether a conflicting service already owns the port.

After Windows starts, run the startup command, open the main website in Chrome, click through all four departmental links, and check the health endpoints above. Use the installed model list to verify model availability.

## Verification on 13 December 2026

All five websites ran concurrently following startup from a stopped application state. The first startup attempt timed out waiting for Ollama. Retrying after Ollama initialised succeeded. Chrome opened all four links from Enterprise360 AI and the five Swagger, OpenAPI and health routes returned HTTP 200. Both required Ollama models were listed. n8n did not respond and is not started by the portfolio script. Chrome attempted a sign-in for each existing TalentMatch role, but the locally available evidence passwords did not match those accounts. A full Windows reboot was not performed.

## Private GitHub and panel files

The [private repository](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications) requires an authorised GitHub account. These files can be reviewed independently of the local websites.

- [Panel review guide](PANEL_REVIEW_GUIDE.md)
- [Master PowerPoint](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pptx) and [master PDF](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pdf)

| Department | Editable deck | PDF |
| --- | --- | --- |
| 01 · SupplyChain IQ | [PowerPoint](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pptx) | [PDF](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pdf) |
| 02 · TalentMatch AI | [PowerPoint](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pptx) | [PDF](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pdf) |
| 03 · Customer360 AI | [PowerPoint](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pptx) | [PDF](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pdf) |
| 04 · FinGuard AI | [PowerPoint](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pptx) | [PDF](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pdf) |
| 05 · Enterprise360 AI | [PowerPoint](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pptx) | [PDF](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pdf) |
