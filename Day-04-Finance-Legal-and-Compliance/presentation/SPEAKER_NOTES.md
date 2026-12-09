# Day 04 speaker notes

## 151 The future of financial and legal operations

Day 4 connects document review, financial planning and internal controls through verified local workflows.

Invoice processing, contract review, financial forecasting and compliance monitoring share the same synthetic records.

## 152 Presentation roadmap

Start with departmental decisions before reviewing the technology, planned external experiments and working application.

Business problems and methods → independent tool plans → implementation and results → limitations.

## 153 Finance, legal and compliance ecosystem

Suppliers submit invoices, legal reviewers interpret contract terms and finance teams post approved expenses.

Compliance uses the same records to investigate internal policy exceptions and trace decisions.

## 154 Major departmental business challenges

A duplicate invoice, an overlooked renewal notice and a weak forecast can each cause avoidable costs.

Staff need source documents, known approval thresholds and a clear owner for each exception.

## 155 Traditional manual workflows

Finance staff retype invoice totals into spreadsheets. Legal staff search contracts manually and follow due dates by email.

The time spent transferring data competes with checking whether the transaction or clause is acceptable.

## 156 AI opportunities across the department

Extraction turns document text into editable fields. Language models assist with source review and forecasting estimates future values.

Use deterministic controls when a rule must be enforced. A person approves the action.

## 157 From reactive to intelligent operations

Instead of discovering errors after posting or expiry, surface warnings while there is time to act.

A duplicate flag can stop the proposed posting. A renewal alert can send the underlying clause to a reviewer.

## 158 AI technologies in finance and legal operations

Optical character recognition converts an image to text. Document parsing extracts fields from text. A language model can write a plain-language explanation.

Trend forecasting and anomaly detection estimate patterns from historical data. Rules still enforce explicit policies.

## 159 Optical character recognition and document processing

A digital PDF provides embedded text. A scan requires optical character recognition (OCR) before fields can be parsed.

FinGuard verified extraction from a digital invoice. Scanned-image execution is blocked on this machine by Windows Application Control.
Official reference: https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine

## 160 Natural language processing for contract review

Natural language processing lets software work with written documents. FinGuard splits text into numbered passages and checks phrases against known risk patterns.

The supplier agreement’s unlimited-liability passage triggered a high-severity review. A person should read the full context.

## 161 Generative AI for financial and legal analysis

The local Qwen model writes an observation based on supplied contract text or selected records.

A cited phrase can guide review. The wording still needs human verification and has no authority to approve transactions or decide enforceability.
Official reference: https://docs.ollama.com/api/introduction

## 162 Grounded AI and retrieval-augmented generation

Retrieval-augmented generation (RAG) selects sources before asking a model to compose an answer.

FinGuard uses deterministic topic and record-ID retrieval, then prompts the local model and checks returned citations. Document text is treated as data.

## 163 Predictive financial forecasting

An analyst needs a baseline before trusting a model. Use the previous month as one estimate and compare it with a fitted trend.

Repeat this on six later months using only earlier data. Then refit to all observed months for the separate future estimate.

Revenue MAE MYR 4,892.38 baseline vs 3,182.14 trend. Expense MAE MYR 4,624.52 vs 2,954.44. Isolation Forest: 11 true positives, 0 false positives, 0 false negatives, 25 true negatives.

## 164 Financial anomaly detection

An unsupervised Isolation Forest learns how easily observations separate from usual transactions.

Review amount, time, frequency and repeated activity. A model flag asks for investigation and does not prove fraud.

Revenue MAE MYR 4,892.38 baseline vs 3,182.14 trend. Expense MAE MYR 4,624.52 vs 2,954.44. Isolation Forest: 11 true positives, 0 false positives, 0 false negatives, 25 true negatives.

## 165 Intelligent invoice processing workflow

The uploaded invoice becomes editable fields and then a validation checklist.

A reviewer confirms the purchase order, supplier and arithmetic before the ledger accepts a single expense entry.

## 166 Contract review and risk assessment workflow

The contract is extracted into numbered passages. Policy patterns raise findings and the local model can add a cited observation.

A reviewer acknowledges, dismisses or escalates a finding. Escalation creates a compliance case and an audit entry.

## 167 Compliance monitoring and responsible AI governance

A synthetic company policy decides when a transaction or document needs review.

The model can explain a source. The rule engine and human decision govern the recorded workflow. Real legal compliance needs separate review.

## 168 Nanonets for invoice extraction

Planned experiment. Test whether a document extraction service returns supplier, order, tax and total from a fictional invoice.

Compare each extracted field with the original, including deliberate arithmetic and format issues. Tool access and execution remain pending.
Official reference: https://docs.nanonets.com/docs/nanonets-overview

## 169 Nanonets hands-on results

Evidence pending. Reserve space for the uploaded fictional invoice and source comparison.

Report field-level correctness, corrections and limits only after execution.

## 170 LegalOn for contract review

Planned experiment. Compare a synthetic supplier agreement against a legal review playbook.

Capture which clause is highlighted, the proposed action and the rationale. Tool access and execution remain pending.
Official reference: https://www.legalontech.com/

## 171 LegalOn hands-on results

Evidence pending. Reserve space for the clause excerpt, test setup and recommendation.

Compare the output with the exact agreement clause before describing any outcome.

## 172 Prophet forecasting methodology

Prophet is a forecasting library that can model trend and seasonal patterns in timestamped observations.

A separate experiment would compare held-out monthly errors with a simple baseline. FinGuard uses a linear trend in this batch.
Official reference: https://meta.github.io/prophet/docs/quick_start.html

## 173 Prophet hands-on results

Evidence pending. Reserve space for a chronological split, forecast chart and error comparison.

Any result must specify dataset, horizon and error units. No standalone Prophet run is claimed.

## 174 PyOD anomaly detection methodology

PyOD provides outlier detectors for identifying unusual observations in tabular data.

A separate experiment would test known injected cases on a holdout. FinGuard currently uses scikit-learn Isolation Forest.
Official reference: https://pyod.readthedocs.io/en/latest/

## 175 PyOD hands-on results

Evidence pending. Reserve space for chosen detector, split, scores and labelled outcomes.

Record false alerts and missed anomalies alongside detections.

## 176 Dify AI compliance workflow

Planned experiment. Supply fictional policy documents and test a workflow that routes unfamiliar questions to review.

Record sources and the response boundary. FinGuard does not call Dify.
Official reference: https://docs.dify.ai/en/home

## 177 Dify hands-on results

Evidence pending. Reserve space for policy retrieval, a supported answer and an unsupported question.

Capture the actual workflow and handoff behaviour when the experiment is run.

## 178 Introducing FinGuard AI

The Financial Intelligence Terminal links document intake, finance posting, budgeting and exception review in one local application.

A single invoice approval can change departmental spend, executive reporting and the audit log.

## 179 Functional and non-functional requirements

Staff need document upload, reviewer decisions, forecast evaluation and searchable history.

Design constraints include loopback-only access, fictional MYR data, bounded uploads, persistent records and clear source references.

## 180 Application modules and business capabilities

Twelve workspaces share one backend and storage layer.

Operations use invoices, approvals and expenses. Legal uses contracts and findings. Planning, controls and audit read the same records.

## 181 System architecture

The browser calls a local FastAPI server. SQLite stores documents, records and decisions; local model services read only a controlled source selection.

No payment, email, bank or commercial-tool integration exists.

## 182 Frontend, backend and REST API

The frontend uses accessible HTML, CSS and JavaScript. FastAPI validates JSON and multipart file requests.

A matched invoice approval records an expense. A repeated final submission returns HTTP 409 Conflict.
Official reference: https://fastapi.tiangolo.com/

## 183 Database entity relationship diagram

Foreign keys identify which stored records belong to a document, contract or policy.

The ledger separately enforces a unique source and record identifier to prevent a second financial posting.

## 184 AI services and end-to-end data flow

Extraction, rules, forecasting, anomaly scoring and cited generation perform separate jobs.

Structured control results, cited model output and human decisions remain identifiable throughout the workflow.

## 185 Executive financial command centre

Choose a reporting month to see posted totals, budget remaining, pending approvals and control alerts.

Operating result equals posted revenue minus expenses. Use the action queue to open the relevant review workspace.

## 186 Intelligent invoice processing

The digital supplier invoice yielded number FG-2401, order PO4401 and MYR 1,188.00.

Compare the source with editable fields before saving corrections. Scanned OCR remains blocked on this host.

## 187 Invoice validation and approval

Check supported fields, unique invoice number, arithmetic, approved supplier and matching order.

The approval posts one expense. A repeated final approval returns conflict. A larger invoice requires a distinct second reviewer.

## 188 Expense management

Record a department and cost centre, category, amount and supporting document. A human can change a suggested AI category.

An unsupported expense can be saved for review. An enabled attachment policy prevents approval until evidence is attached.

## 189 Intelligent contract review

Open the agreement beside numbered passages, parties and expiry.

A local Ollama observation cited the actual automatic-renewal passage. Review all clauses before acting.

## 190 Contract risk analysis

The rule engine flags selected wording such as unlimited liability and renewal. Read the supporting passage and suggested review action.

A reviewer escalated the unlimited-liability finding into a tracked compliance case.

## 191 Financial forecasting

Select the department and future horizon. Separate recorded history, future estimates and historical errors.

The trend beat the previous-month baseline on this synthetic split. This is not a validation on actual business activity.

Revenue MAE MYR 4,892.38 baseline vs 3,182.14 trend. Expense MAE MYR 4,624.52 vs 2,954.44. Isolation Forest: 11 true positives, 0 false positives, 0 false negatives, 25 true negatives.

## 192 Budget management

Budget remaining equals the limit less posted expense. Forecast risk compares a next-month expense estimate with the selected monthly reference budget.

A posted invoice raises actual spend. Thresholds are applied as percentages above budget.

## 193 Compliance monitoring

Enabled internal policies raise an exception when a defined condition matches.

Use reasoned investigation and resolution to track a disposition. The controls are fictional policy, not statutory requirements.

## 194 Financial anomaly detection

A separate group of 90 ordinary records trained the model. The model was scored on 36 held-out synthetic transactions.

The generated examples are easily separable. Use the scores for investigation and avoid treating the metrics as real fraud performance.
Official reference: https://scikit-learn.org/stable/modules/generated/sklearn.ensemble.IsolationForest.html

Revenue MAE MYR 4,892.38 baseline vs 3,182.14 trend. Expense MAE MYR 4,624.52 vs 2,954.44. Isolation Forest: 11 true positives, 0 false positives, 0 false negatives, 25 true negatives.

## 195 Audit trail

The log records timestamps, synthetic actors, record identifiers and decisions.

Use the search field to trace a correction or approval. SQLite persistence does not make the log tamper-proof.

## 196 AI finance and compliance assistant

The assistant retrieves relevant stored facts and asks Qwen to provide a cited explanation.

Unsupported questions abstain or show sources without a model answer. The assistant has no authority to write records.

## 197 Integrated end-to-end business demonstration

A matched Meridian invoice was approved and posted MYR 1,188.00 in Operations. The budget remaining and financial view changed.

A contract finding was escalated, investigated and resolved. The invoice, case and audit records survived service restart.

## 198 Verified technical results and business value

The tests exercised digital extraction, duplicate blocking, approval controls, financial posting, policy evaluation and cited local responses.

Browser checks visited every module at desktop and mobile sizes. Forecast and anomaly scores were measured on fictional records only.

Revenue MAE MYR 4,892.38 baseline vs 3,182.14 trend. Expense MAE MYR 4,624.52 vs 2,954.44. Isolation Forest: 11 true positives, 0 false positives, 0 false negatives, 25 true negatives.

## 199 Limitations, responsible AI and future roadmap

Production deployment would need identity, access control, external integrations, legal validation and representative evaluation data.

Verify an approved OCR runtime on this workstation. Add missing tool experiment evidence in Batch 2.

## 200 Day 4 conclusion

Invoice processing links document evidence to a financial decision. Contract review directs attention to specific clauses.

Forecasts inform planning and policy exceptions guide investigations. People remain responsible for decisions.
