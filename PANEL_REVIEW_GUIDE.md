# Panel review guide

**Neha Khan** · Software Engineering Graduate · Full-Stack Developer · Aspiring AI Engineer

Start with the [portfolio overview](README.md), then open the [250-slide PDF](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pdf) or the [editable master PowerPoint](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pptx). The [slide index](Final-Master-Presentation/MASTER_SLIDE_INDEX.md) and [feature-to-slide matrix](PORTFOLIO_FEATURE_TRACEABILITY.md) connect the business scope to the evidence.

| Application | Source | Technical view | Experiments and evidence | Example inputs |
| --- | --- | --- | --- | --- |
| [SupplyChain IQ](Day-01-Supply-Chain-Warehouse-and-Logistics/README.md) | [Code](Day-01-Supply-Chain-Warehouse-and-Logistics/application) | [Architecture](Day-01-Supply-Chain-Warehouse-and-Logistics/documentation/TECHNICAL_ARCHITECTURE.md) | [Evidence](Day-01-Supply-Chain-Warehouse-and-Logistics/demos) | [Prompts](Day-01-Supply-Chain-Warehouse-and-Logistics/documentation/LIVE_DEMO_PROMPTS.md) |
| [TalentMatch AI](Day-02-HR-and-Talent-Acquisition/README.md) | [Code](Day-02-HR-and-Talent-Acquisition/application) | [Architecture](Day-02-HR-and-Talent-Acquisition/documentation/ARCHITECTURE.md) | [Evidence](Day-02-HR-and-Talent-Acquisition/assets) | [Prompts](Day-02-HR-and-Talent-Acquisition/documentation/LIVE_DEMO_PROMPTS.md) |
| [Customer360 AI](Day-03-Sales-Marketing-and-Customer-Service/README.md) | [Code](Day-03-Sales-Marketing-and-Customer-Service/application) | [Architecture](Day-03-Sales-Marketing-and-Customer-Service/documentation/ARCHITECTURE.md) | [Evidence](Day-03-Sales-Marketing-and-Customer-Service/assets/full-crm-evidence) | [Prompts](Day-03-Sales-Marketing-and-Customer-Service/documentation/LIVE_DEMO_PROMPTS.md) |
| [FinGuard AI](Day-04-Finance-Legal-and-Compliance/README.md) | [Code](Day-04-Finance-Legal-and-Compliance/app.py) | [Architecture](Day-04-Finance-Legal-and-Compliance/documentation/ARCHITECTURE.md) | [Evidence](Day-04-Finance-Legal-and-Compliance/notebooks) | [Prompts](Day-04-Finance-Legal-and-Compliance/documentation/LIVE_DEMO_PROMPTS.md) |
| [Enterprise360 AI](Day-05-Conclusion-and-Cross-Department-Integration/README.md) | [Code](Day-05-Conclusion-and-Cross-Department-Integration/application) | [Architecture](Day-05-Conclusion-and-Cross-Department-Integration/documentation/IMPLEMENTED_ARCHITECTURE.md) | [Evidence](Day-05-Conclusion-and-Cross-Department-Integration/evidence) | [Prompts](Day-05-Conclusion-and-Cross-Department-Integration/documentation/LIVE_DEMO_PROMPTS.md) |

## What to inspect

- The root portfolio table links to each departmental PowerPoint and PDF. Download large PowerPoint and PDF files for offline viewing.
- Compare the [five Chrome workspaces](portfolio-verification/closure/side-by-side.jpg) and open the [workflow screenshots and execution reports](portfolio-verification/closure/).
- Review the [TalentMatch data model](Day-02-HR-and-Talent-Acquisition/documentation/DATABASE_ERD.md), [SupplyChain notebooks and workflow export](Day-01-Supply-Chain-Warehouse-and-Logistics/demos/), [FinGuard notebooks](Day-04-Finance-Legal-and-Compliance/notebooks/), and [Enterprise360 implemented integration](Day-05-Conclusion-and-Cross-Department-Integration/documentation/IMPLEMENTED_ARCHITECTURE.md).
- Use the [cinematic playback guide](Final-Master-Presentation/CINEMATIC_VIDEO_PLAYBACK_GUIDE.md). The [Day 4 standalone introduction](Day-04-Finance-Legal-and-Compliance/presentation/videos/FinGuard_AI_Cinematic_Introduction.mp4) is available for playback after slide 151.
- Consult the [closure test results](FINAL_PORTFOLIO_VERIFICATION_HANDOVER.md) and [panel audit](FINAL_PANEL_READINESS_REPORT.md) for completed checks and limits.

## Private repository access

Reviewers sign in with the GitHub account that accepted Neha's invitation. When their account details are available, Neha can open repository **Settings → Collaborators → Add people**, select the intended account and send the invitation. Personal-repository collaborators have contribution permissions, so confirm the recipient and permission implications before inviting. Repository privacy remains enabled. [GitHub invitation instructions](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/inviting-collaborators-to-a-personal-repository) · [Permission levels](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/repository-access-and-collaboration/permission-levels-for-a-personal-account-repository)

## Optional local walkthrough

Use the departmental setup instructions to prepare Python, Node.js, Ollama and the pinned dependencies. From the repository root on Windows, run `./START_PORTFOLIO.ps1` and use `./STOP_PORTFOLIO.ps1` to stop its processes. The sites bind to the local computer. Reviewers can inspect the decks, evidence and source through GitHub without starting the applications. Keep demonstration inputs synthetic and review consequential decisions manually.
