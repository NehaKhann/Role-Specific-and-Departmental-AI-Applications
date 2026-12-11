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

## Presentation status

Targeted editable Day 3, Day 5 and master deck drafts were prepared using genuine screenshots. Published decks remain at their last verified revisions while desktop PowerPoint is unavailable. It shows an Office repair prompt before opening any document. Desktop open, visual inspection and matching PDF exports are required before replacing the published pairs.

Existing independent commercial AI evidence and original multimedia remain available.

## Application release

[Application release commit f52bd09c76307fd7ea8fe8eb3bce99d52053b649](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/f52bd09c76307fd7ea8fe8eb3bce99d52053b649). Local and remote main matched and repository visibility remained private. Application, Presentation, TalentMatch AI, Customer360 AI and Enterprise360 AI GitHub Actions checks passed for this commit.

Customer360 AI serves http://127.0.0.1:3103/. Enterprise360 AI serves http://127.0.0.1:3105/ and reopened the existing canonical database. Browser replay used separate databases.

FinGuard responded to its live API and participated in the cross-department replay. A standalone FinGuard test attempt could not import scikit-learn in the selected verification interpreter.
