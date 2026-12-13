# Feature-to-slide traceability

The evidence uses fictional business records. A Chrome capture confirms the interface shown. Workflow and model outcomes are listed separately where verified. Earlier screenshot names are relative to [the verification evidence directory](portfolio-verification/evidence/). New closure evidence uses repository-relative links.

| Day | Workspace | Business problem and implemented mechanism | Current verification | Screenshot | Slide | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Executive dashboard | Review operational exposure using persisted stock, shipment and proposal aggregates | Chrome opened the module | supply-1.png | 035 | Synthetic operations |
| 1 | Demand forecasting | Compare moving-average and trained historical forecasts before planning stock | Chrome and demand regression | supply-2.png | 040 | Historical errors do not measure future accuracy |
| 1 | Inventory intelligence | Compare stock position, lead time and policy thresholds per product | Chrome and stock validation regression | supply-3.png | 041 | Stock snapshots do not reserve stock |
| 1 | Reorder approvals | Calculate reorder proposals and record a human decision | Chrome and rejection/stale decision regression | supply-4.png | 042 | No purchase order is sent |
| 1 | Warehouse | Compare zone capacity and picking records | Chrome module capture | supply-5.png | 043 | Rule-based guidance |
| 1 | Route planning | Compare feasible routes under capacity and shift limits | Exact enumeration returned 29 km versus baseline 30 km on Windows | [Fallback screenshot](portfolio-verification/closure/routing-fallback.png) | 030, 044 | The separate native OR-Tools notebook uses a different distance matrix. |
| 1 | Maintenance | Flag unusual conveyor readings for a technician | Chrome and monitoring regression | supply-7.png | 045 | Simulated sensors |
| 1 | Suppliers | Compare delivery and quality records | Chrome module capture | supply-8.png | 043 | Historical sample records |
| 1 | Shipments | Track delivery milestones and exceptions | Chrome module capture | supply-9.png | 044 | Simulated tracking |
| 1 | Operations assistant | Retrieve scoped operational facts, optionally with Ollama | Chrome module capture and live API response with Ollama | supply-10.png | 046 | Recommendations require manager review |
| 1 | Standalone n8n | Dynamic reorder calculations and an interactive manager decision | Both Wait forms passed with verified Qwen; 435-unit approval and rejection with no order | [Final reports](portfolio-verification/closure/n8n-terminal-reports.json) | 021–024 | Standalone only. Simulated order. |
| 2 | Executive dashboard | Compare staffing and recruitment totals from SQLite | Chrome desktop and mobile | talent-1.png | 081 | Synthetic HR records |
| 2 | Workforce planning | Compare a forecast with observed staffing and save demand | Linked Chrome journey | talent-2.png | 082 | Aggregate synthetic forecast |
| 2 | Jobs and vacancies | Draft editable role text with local Ollama and obtain human review | Chrome workflow and live Qwen | talent-3.png | 083 | Human reviews draft |
| 2 | Candidate portal | Store role-specific résumé submissions and validate file format | Chrome PDF upload | talent/assets/images/04-portal.png | 084 | Synthetic applicants only |
| 2 | Applicant tracking | Review recorded evidence and choose the next recruitment step | Linked Chrome journey | talent-5.png | 085 | Human review |
| 2 | Résumé and skills | Extract text and compare cosine similarity with job criteria | Chrome and live all-minilm | talent/assets/images/06-skills.png | 086 | Advisory only |
| 2 | Interviews | Schedule interviews and record completion | Linked Chrome journey | talent-7.png | 087 | No external calendar invitation |
| 2 | Offers | Record human approval and simulated acceptance | Linked Chrome journey | talent-8.png | 088 | No real hiring decision |
| 2 | Onboarding | Generate and track assigned onboarding tasks | Linked Chrome journey | talent-9.png | 089 | Simulated notifications |
| 2 | Employees | Create an employee from an approved offer | Linked Chrome journey | talent-10.png | 090 | Synthetic employee records |
| 2 | Attendance and leave | Persist clock-in and clock-out, or submit and review planned leave | Linked employee Chrome check and six-test suite | [Closed shift](portfolio-verification/closure/attendance-closed.png) | 091 | UTC timestamps. Role-scoped attendance and human leave decisions. No payroll. |
| 2 | Performance | Record feedback and development goals in SQLite | Chrome module and regression checks | talent-12.png | 092 | Human-authored feedback |
| 2 | Learning | Compare documented skills and retrieve suitable stored courses | Chrome skills-gap workflow | talent-13.png | 093 | Manager confirms training |
| 2 | Workforce analytics | Aggregate stored recruitment and onboarding stages | Chrome module capture | talent-14.png | 094 | Descriptive counts |
| 2 | HR assistant | Retrieve policy evidence and generate a cited answer | Chrome and live model checks | talent/assets/images/15-assistant.png | 095 | Abstains when policy evidence is weak |
| 3 | Executive dashboard | Compare stored commercial queues. SQLite aggregation | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/01-dashboard.png) | 135 | Synthetic business records |
| 3 | Lead management | Track next actions for saved leads. Persistent records | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/02-leads.png) | 136 | Synthetic business records |
| 3 | Lead scoring | Prioritise lead follow-up. Trained logistic classifier | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/03-scoring.png) | 137 | Synthetic business records |
| 3 | Sales pipeline | Move opportunities between stages. Persistent opportunity and audit | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/04-pipeline.png) | 138 | Synthetic business records |
| 3 | CRM | Track accounts, contacts and activities. SQLite relationships | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/05-crm.png) | 139 | Synthetic business records |
| 3 | Sales forecasting | Estimate bookings from a historical trend. Deterministic trend projection | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/06-forecast.png) | 140 | Synthetic business records |
| 3 | Campaign management | Review campaigns and record approvals. Persistent simulated workflow | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/07-campaigns.png) | 141 | Synthetic business records |
| 3 | Content studio | Draft editable copy from approved facts. Local Ollama generation | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/08-studio.png) | 142 | Synthetic business records |
| 3 | Segmentation | Group accounts for outreach. Predefined categories | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/09-segments.png) | 143 | Synthetic business records |
| 3 | Campaign analytics | Compare conversion and spend. Deterministic aggregation | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/10-campaign-analytics.png) | 144 | Synthetic business records |
| 3 | Feedback | Connect a comment to a follow-up. Persistent records | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/11-feedback.png) | 145 | Synthetic business records |
| 3 | Sentiment | Classify wording and flag uncertainty. Trained text classifier | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/12-sentiment.png) | 146 | Synthetic business records |
| 3 | Support tickets | Record a linked investigation and resolution. Persistent workflow | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/13-tickets.png) | 147 | Synthetic business records |
| 3 | Support chatbot | Answer known questions and escalate unknowns. Embeddings, retrieval and Ollama | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/14-chatbot.png) | 148 | Synthetic business records |
| 3 | Customer experience | Review ticket and feedback totals. SQLite aggregation | Chrome visited workspace, linked workflows recorded separately | [Current CRM capture](portfolio-verification/closure/customer/15-experience.png) | 149 | Synthetic business records |
| 4 | Command centre | Monitor budget, spend and review counts. SQLite aggregation | Chrome desktop and mobile workspace checks | finance/overview.png | 185 | Synthetic finance records |
| 4 | Invoice processing | Extract digital PDF fields or read a scanned image using native OCR or offline Tesseract.js | Chrome scanned FG-2401, PO4401 and MYR 1,188.00 | [Actual scanned invoice](portfolio-verification/closure/invoice-scan.png) | 159, 186 | One known English image verified. Image-only PDFs require image pages. |
| 4 | Approval queue | Match purchase orders and record an approval. Validation rules and SQLite | Chrome desktop and mobile workspace checks | finance/approval.png | 187 | Synthetic finance records |
| 4 | Expenses | Submit and categorise fictional spend. Stored records and local Ollama when available | Chrome desktop and mobile workspace checks | finance/expenses.png | 188 | Synthetic finance records |
| 4 | Contract reader | Inspect clauses and retrieve risk context. Document text and rules | Chrome desktop and mobile workspace checks | finance/contracts.png | 189 | Synthetic finance records |
| 4 | Risk register | Track contract findings through human review. Persistent status | Chrome desktop and mobile workspace checks | finance/risks.png | 190 | Synthetic finance records |
| 4 | Financial forecast | Compare forecast scenarios. Implemented time-series calculations | Chrome desktop and mobile workspace checks | finance/forecast.png | 191 | Synthetic finance records |
| 4 | Budgets | Review spend against allocations. Stored budget arithmetic | Chrome desktop and mobile workspace checks | finance/budgets.png | 192 | Synthetic finance records |
| 4 | Compliance | Investigate policy exceptions. Deterministic rules and status | Chrome desktop and mobile workspace checks | finance/compliance.png | 193 | Synthetic finance records |
| 4 | Anomalies | Identify unusual transactions. Statistical model | Chrome desktop and mobile workspace checks | finance/anomalies.png | 194 | Synthetic finance records |
| 4 | Audit trail | Trace who reviewed and changed records. Persistent audit events | Chrome desktop and mobile workspace checks | finance/audit.png | 195 | Synthetic finance records |
| 4 | Finance assistant | Answer grounded questions and abstain when unsupported. Policy retrieval and local Ollama | Chrome desktop and mobile workspace checks | finance/assistant.png | 196 | Synthetic finance records |
| 5 | Home | Explain the cross-department order process | Chrome workflow passed | enterprise/01-home.png | 238 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Command Centre | Find and resume stored cases | Chrome workflow passed | enterprise/02-command-centre.png | 238 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Create Case | Validate and store order inputs | Chrome workflow passed | enterprise/05-fixture-saved.png | 239 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Scenarios | Choose a practice or live scenario | Chrome workflow passed | enterprise/03-scenarios.png | 238 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Case Management | Reopen a case and its latest revision | Chrome workflow passed | enterprise/02-command-centre.png | 239 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Departmental Applications | Open the four local apps and inspect API availability | Chrome workflow passed | enterprise-services.png | 226, 237, 238 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Workflow Tracker | Assess an order and record evidence and readiness gates | Chrome workflow passed | enterprise/15-live-readiness.png | 240–242 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Approvals | Record contract review and simulated management decision | Chrome workflow passed | enterprise/10-fixture-management-approval.png | 244,246 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | AI Assistant | Retrieve grounded advice from the current case evidence | Chrome workflow passed | enterprise/16-live-ai.png | 243 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | Audit History | Read the persisted decision and its supporting checks | Chrome workflow passed | enterprise/19-live-audit.png | 245 | Live HTTP carries synthetic data. The human makes the decision. |
| 5 | User Guide | Explain the sequence and next actions | Chrome workflow passed | enterprise/01-home.png | 238–246 | Live HTTP carries synthetic data. The human makes the decision. |
