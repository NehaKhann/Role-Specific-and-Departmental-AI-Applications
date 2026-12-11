# Customer360 AI full application handover

## Application and integration

Customer360 AI uses FastAPI, Jinja and SQLite to operate 15 commercial workspaces. Account, contact, activity, lead, pipeline, campaign, feedback, support and knowledge records persist. Local lead scores and sentiment decisions are stored with model factors. Ollama drafts are editable and can be reviewed or approved in a simulated campaign. The policy chatbot stores questions, cited answers and specialist escalation. Campaigns never send messages and customer records are fictional.

- [Day 3 startup](Day-03-Sales-Marketing-and-Customer-Service/README.md), [module walkthrough](Day-03-Sales-Marketing-and-Customer-Service/documentation/MODULES.md), [architecture and API](Day-03-Sales-Marketing-and-Customer-Service/documentation/ARCHITECTURE.md)
- [Genuine Chrome workflow evidence](Day-03-Sales-Marketing-and-Customer-Service/assets/full-crm-evidence/)
- [Day 5 integration and verification](Day-05-Conclusion-and-Cross-Department-Integration/documentation/CRM_INTEGRATION.md)
- [Deployment readiness assessment](DEPLOYMENT_READINESS.md)

## Verification

- Seven Customer360 tests passed with live Ollama enabled. Twelve Enterprise360 regression tests passed.
- Chrome visited all 15 CRM modules and executed the sales, campaign, feedback and chatbot workflows. A linked USD 4,300 opportunity advanced to Proposal. A generated draft was edited and reviewed before simulated campaign approval. A negative feedback item created a linked support ticket and its resolution was saved. A supported chatbot question retrieved CS-01 and an unsupported question entered the specialist queue. A 390-pixel viewport had no horizontal page overflow.
- A separate process restarted the same isolated CRM database and retrieved the same 13 accounts and 13 opportunities.
- An isolated Enterprise360 Chrome run retrieved all four LIVE departmental feeds. Approving the separate FIXTURE case succeeded after human checks. The LIVE case remained blocked by budget and staffing, and the manager recorded rejection. The user-facing browser evidence carries synthetic records and shows the actual test outcomes.
- SupplyChain IQ, TalentMatch AI and FinGuard AI responded on their existing local frontend or service health endpoints. The integration replay read their business endpoints. The unaffected applications were not redeveloped.

## Presentation release

| Deliverable | Editable PowerPoint | PDF |
| --- | --- | --- |
| Day 3, slides 101–150 | [PowerPoint](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pptx) | [50 pages](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pdf) |
| Day 5, slides 201–250 | [PowerPoint](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pptx) | [50 pages](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pdf) |
| Master, slides 001–250 | [PowerPoint](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pptx) | [250 pages](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pdf) |

Day 3 now documents the SQLite-backed CRM, its database relationships, APIs and saved workflows with genuine Chrome captures. Day 5 shows the actual read-only CRM feed and distinguishes the approved practice case from the live case blocked by budget and staffing. Live refers to actual local API responses carrying synthetic business records. The master cover retains Neha Khan's professional profile and all five departmental topics and subtopics.

Desktop PowerPoint reopened all three staged decks and exported the matching PDFs. The earlier startup failure cleared after troubleshooting. The Quick Repair command returned an error and the underlying cause remains unconfirmed. All 100 departmental pages were rendered individually and visually reviewed. Slide numbers and speaker notes were checked across the 250-slide master. Three master-page renders differed from the departmental exports by a few pixels while retaining identical extracted text. Existing embedded video, audio and GIF payloads and external hyperlink targets matched the previous release. A fresh slideshow playback test with audible sound and live testing of external links remain unverified.

Previous published versions are retained in Git history. The staged drafts were preserved locally. Application source and deployment were outside this release.

Presentation artifact commit [eaa0db6de5b151a80116472ff980f4cb8cd278b8](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/eaa0db6de5b151a80116472ff980f4cb8cd278b8). GitHub confirmed that private main matched the local presentation commit after the push. GitHub accepted the 60.79 MiB master PDF and warned that it exceeds the recommended 50 MiB threshold.

## Application release

[Application release commit f52bd09c76307fd7ea8fe8eb3bce99d52053b649](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/f52bd09c76307fd7ea8fe8eb3bce99d52053b649). Local and remote main matched and repository visibility remained private. Application, Presentation, TalentMatch AI, Customer360 AI and Enterprise360 AI GitHub Actions checks passed for this commit.

Customer360 AI serves http://127.0.0.1:3103/. Enterprise360 AI serves http://127.0.0.1:3105/ and reopened the existing canonical database. Browser replay used separate databases.

FinGuard responded to its live API and participated in the cross-department replay. A standalone FinGuard test attempt could not import scikit-learn in the selected verification interpreter.
