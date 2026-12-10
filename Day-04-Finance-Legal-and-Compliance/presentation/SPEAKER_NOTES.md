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

## 168 Nanonets Trail | Invoice-to-PO matching

Companies in the sample: Cortland Beverage Group Inc. and Vantage Label & Print LLC. Opened the Invoice to Purchase Order Match example, processed CBG-PO-20449 and VLP-88214, downloaded the structured CSV and reviewed the comparison. The genuine comparison shows all seven items matched financially at USD 32,160. The initial output marked the invoice PO number absent, while the original invoice says Your PO number CBG-PO-20449. Finance should manually verify document references before approving. A PO sets the agreed items, quantities and prices; the invoice requests payment. In two-way matching these documents are compared before authorised approval. No payment was made. Evidence: original-po-capture.png, extraction-capture.png, initial-comparison-capture.png and sample-invoice-01.pdf.

Official tool reference: https://trail.nanonets.com/
Copy-ready tested prompt: Match this invoice against the purchase order, perform a two-way comparison, and highlight any discrepancies in quantities, prices, or line items.

## 169 Nanonets Trail | Detecting overcharges

The recorded second-test analysis supplied with the experiment was: “Completed the two-way invoice-to-PO comparison. The PO reference and all seven line items are present, but the invoice exceeds the PO by $2,040: $840 from 1,000 extra carton units and $1,200 from the higher case-label unit price. Payment is recommended to be held for review pending approval or correction of these exceptions.” The comparison screenshot independently supports the two financial discrepancies and the hold recommendation. The modified invoice and the recorded analysis show the PO reference. No full second comparison export was available. Five of seven lines matched according to the experiment record. The increased carton quantity was 1,000 at USD 0.84. The unchanged case-label quantity was 240, with price USD 5 higher per roll. The hypothetical hold was not executed. Evidence: test-invoice-discrepancy.pdf and discrepancy-capture.png.

Official tool reference: https://trail.nanonets.com/

## 170 GO Review | Contract risk assessment

Workflow: upload the fictional supplier agreement; inspect the suggested type; correct Payment Plan Agreement to Manufacturing Supply Agreement; review findings; ask the assistant from the buyer perspective; refer proposed wording to legal counsel. The captured severity summary explicitly says neutral, so the 11 findings are not attributed to a buyer-specific rerun. Five intended risks were identified: unilateral price increase clause 2, daily penalty clause 3, unilateral termination clause 5, unlimited buyer liability clause 6 and confidentiality in the separate missing-provisions section as reported in the experiment brief. Additional checks concerned goods defects, inspection, intellectual property, delivery, warranties, dispute resolution and regulatory obligations. Missing-provisions capture was not supplied. Five of five in one fictional agreement is not a legal-accuracy measure. Evidence: classification-capture.png, risk-summary-capture.png and Sample_Supplier_Agreement.pdf.

Official tool reference: https://go.law/review/

## 171 GO Review | Negotiation assistance

Exact prompt:
I am the buyer. What are the five most important changes I should negotiate before signing this supplier agreement? Reference the original clauses, explain the financial and operational risks, and provide proposed replacement wording.

Complete generated response:
The five biggest points to focus on are clauses 2, 3, 5, and 6, because those drive most of the financial and operational risk identified in Findings 1, 2, 3, 6, 7, 8, 9, and 11.

First, clause 2 on pricing is a major issue because it lets the supplier raise prices at any time, without notice or consent, and even apply those increases to orders already accepted. That creates immediate budgeting risk and makes purchase orders unreliable, which is exactly the concern in Findings 1, 2, and 11. A cleaner replacement would be: “Supplier may change prices only by giving at least 30 days’ prior written notice to Buyer. Any price change will apply only to purchase orders issued after the effective date of the change. Prices in any purchase order already accepted by Supplier will remain fixed for that purchase order unless Buyer agrees otherwise in writing.”

Second, clause 3 on late payment is unusually harsh. A 5% per day penalty with no cap can become enormous very quickly, which is the issue flagged in Finding 3. A more balanced version would be: “Invoices are payable within 30 calendar days of receipt. Any overdue amount will accrue interest at the lesser of 1% per month or the maximum rate permitted by applicable law, calculated on a daily basis from the due date until paid.” That still gives the supplier protection for late payment, but avoids a punitive result.

Third, clause 5 on termination is very one-sided because the supplier can end the agreement immediately for any reason, while the buyer cannot terminate even if the supplier fails to perform. That creates serious supply-chain disruption risk and removes a basic remedy if deliveries fail, as noted in Findings 6 and 7. A more balanced replacement would be: “Either party may terminate this agreement for material breach by the other party if the breach is not cured within 30 days after written notice. Buyer may terminate immediately if Supplier becomes insolvent or repeatedly fails to deliver conforming goods on time. Either party may terminate for convenience on 60 days’ prior written notice, but termination will not affect any purchase order already accepted unless the parties agree otherwise in writing.”

Fourth, clause 6 on indemnity is extremely broad because it makes the buyer cover “all claims” including losses caused by the supplier’s own negligence. That can shift third-party claims and litigation costs onto the buyer even where the supplier caused the problem, which is the concern in Finding 8. A narrower replacement would be: “Each party will indemnify the other against third-party claims, losses, and expenses to the extent caused by the indemnifying party’s negligence, wilful misconduct, or breach of this agreement. Buyer will have no obligation to indemnify Supplier for claims arising from Supplier’s own negligence, misconduct, or breach.”

Fifth, clause 6 should also be revised on liability caps because it gives the buyer unlimited exposure while capping the supplier at MYR 100, which is effectively no real recovery if the supplier causes loss through delay, defects, or non-performance. That is the imbalance described in Finding 9. A more workable version would be: “Except for fraud, wilful misconduct, confidentiality breaches, and indemnity obligations expressly stated in this agreement, each party’s total liability arising out of this agreement will not exceed the total amounts paid or payable by Buyer under this agreement in the 12 months preceding the claim.” If you want to assess whether there should also be stronger quality remedies in clause 4, the review flags that too in Findings 4 and 5, but from the excerpt shown, the five points above are the most commercially significant.

Illustration only: MYR 10,000 × 5% = MYR 500 per day; 10 days = MYR 5,000 without compounding. A full month at 1% equals MYR 100, subject to applicable law. The assistant did not propose a standalone confidentiality clause. No contract was signed, legal review purchased or enforceability established. Evidence: go-review-conversation.json.

Official tool reference: https://go.law/review/

## 172 Prophet | Backtesting financial forecasts

Ran in Python on Google Colab: Prophet for the model, pandas for tables, NumPy for simulated data and arithmetic, Matplotlib for charts, scikit-learn for error metrics. The initial 36-month run (2023–2025, 24 training months) had a reported yearly-seasonality warning and automatically reduced candidate changepoints. The final notebook preserves the successful 60-month run; it does not contain the original warning log. Revised data: MYR 100,000 + MYR 2,500 per month + annual sine pattern with MYR 15,000 amplitude + normal noise with MYR 5,000 standard deviation, seed 42. The historical notebook chart has a stale title; only that title is cropped on the slide. The x-axis and executed table confirm 2021–2025. Training uses 48 months, holding out all 12 months of 2025. Daily and weekly components are disabled, yearly Fourier order is 3 and the model may change trend at up to 10 candidate points. Baseline uses 2024 values for their matching months. Prophet fit the intentionally planted trend and seasonality; the result is not general performance evidence. See screenshots 02–04 and the notebook.

Official tool reference: https://meta.github.io/prophet/

## 173 Prophet | Forecast and crisis simulation

The saved point forecasts and default 80% model-based uncertainty intervals are shown. The interval is not a guarantee; reruns may change bounds because uncertainty is simulated. January forecast MYR 248,982.53; at 70% the simulated revenue is MYR 174,287.77 and shortfall MYR 74,694.76. Lower estimate MYR 243,989.74. This hypothetical customer loss is not an observed event or financial loss. Prophet generates the estimate; a deterministic Python condition prints the warning. Managers may adjust spending and cash-flow plans after investigation. No deployed alert system, integration into FinGuard, or protection from unforeseeable disruptions was demonstrated. Results depend on historical quality and assumptions. See screenshots 06–08 and the notebook.

Official tool reference: https://meta.github.io/prophet/

## 174 PyOD | Finding unusual payments

Run FinGuard_AI_Financial_Anomaly_Detection.ipynb in Colab. PyOD Isolation Forest fit 1,000 normal synthetic transactions (seed 42, amount mean about MYR 500, standard deviation 150, floor 50; frequency 1–5 per 24 hours; hours 8–18 inclusive). One hundred trees isolate points using random feature splits. The 0.05 contamination parameter sets the model cutoff and is not fraud prevalence. In original seed-100 holdout there were TN87 FP3 FN5 TP5. Accuracy denominator includes 90 normals. Recall 5/10 and precision 5/8. F1 is the harmonic mean of precision and recall. The missed cases were frequency-only or timing-only, with scores below the cutoff. The evidence does not isolate each feature’s causal contribution. See the genuine metrics and missed_original.txt.

Official tool reference: https://pyod.readthedocs.io/

## 175 PyOD | Add rules, then test again

Rules were designed after inspecting the original dataset. Original AI-only TN87 FP3 FN5 TP5 became TN87 FP3 FN0 TP10. Original accuracy 97%, recall 100% for hybrid is not independent validation. The original three false alarms TEST-TX046, TEST-TX071 and TEST-TX075 stayed flagged because OR rules cannot cancel an existing model alert. Fresh seed-200 holdout: AI TN85 FP5 FN5 TP5; hybrid TN85 FP5 FN1 TP9. Accuracy 90%→94%, precision 50%→64.29%, recall 50%→90%, F1 50%→75%. FRESH-TX096 was MYR650, 12 payments, 4 PM, model score −0.0487 versus approximately zero cutoff. Neither rule triggered. It was deliberately labelled unusual under synthetic assumptions, not proven fraudulent. See false_alarms.txt, missed_fresh.txt and the final chart. Fresh normal generation excluded legitimate after-hours and high-frequency behaviour, so false alarm comparisons do not generalise.

Official tool reference: https://pyod.readthedocs.io/

## 176 Dify | Check a decision against policy

FinGuard AI - Compliance Monitor used the fictional Meridian Retail Example Sdn Bhd policy register. Configure High Quality indexing, Vector Search, 1024 maximum chunk length, then connect User Input to Knowledge Retrieval to LLM to Answer. Bind the retrieved policy context to the system prompt and question to the user input. Set Answer to the single LLM text output. GPT-5 was selected during setup; runtime execution metadata was not independently verified. The first attempt had duplicate LLM nodes and incorrect output references. Recreated a four-node Chatflow retaining the existing knowledge base. Diagram is conceptual because no final canvas screenshot or DSL export was supplied. Policy file in the package is reconstructed from supplied instructions. None of it is statutory law or integrated in FinGuard.

Official tool reference: https://dify.ai/

## 177 Dify | Four policy checks you can repeat

Exact provided prompts and outcomes are recorded on this slide and in LIVE_DEMO_PROMPTS.md. The four answers were appropriate to these fictional scenarios, but some specific IDs were omitted. Test 2 was initially expected to be compliant, yet registration had not been supplied; test 4 added it explicitly. Test 3 had missing receipt and department approval. Test 1 lacked required finance-manager approval. A real payment was never approved, blocked or processed. These four cases do not establish general compliance accuracy. The SYSTEM prompt as instructed and original evidence README are in the Dify folder.

Official tool reference: https://dify.ai/

## 178 Introducing FinGuard AI

The Financial Intelligence Terminal links document intake, finance posting, budgeting and exception review in one local application.

A single invoice approval can change departmental spend, executive reporting and the audit log.

## 179 Functional and non-functional requirements

Staff need document upload, reviewer decisions, forecast evaluation and searchable history.

Design constraints include loopback-only access, fictional MYR data, bounded uploads, persistent records and clear source references.

## 180 Application modules and business capabilities

Twelve workspaces share one backend and storage layer.

Operations use invoices, approvals and expenses. Legal uses contracts and findings. Planning, controls and audit read the same records.

## 181 FinGuard system architecture

Implemented architecture: HTML/CSS/JS frontend at 127.0.0.1:3104, FastAPI JSON API at 8104, SQLite business tables and document bytes, Ollama at 11434. pypdf parses digital documents; numpy estimates trends and scikit-learn scores anomalies. These run in the backend process. No SSO, external payments or five-tool integrations exist. Production identity and integration are future work.

## 182 Frontend, backend and REST API

The frontend uses accessible HTML, CSS and JavaScript. FastAPI validates JSON and multipart file requests.

A matched invoice approval records an expense. A repeated final submission returns HTTP 409 Conflict.
Official reference: https://fastapi.tiangolo.com/

## 183 Database entity relationship diagram

Foreign keys identify which stored records belong to a document, contract or policy.

The ledger separately enforces a unique source and record identifier to prevent a second financial posting.

## 184 From flagged item to human decision

The independent commercial tools use separate workspaces and fixtures. In FinGuard invoice duplicates and mismatches block approval. Higher amounts require a different second reviewer. Contract clause review and anomaly investigation create or update internal review state and audit. Consult DAY_04_ARCHITECTURE.md for invoice sequence, compliance decision flow and the actual schema.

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
Final batch retest: 3 unit tests and HTTP integration passed, including a restart and single posting. Chromium checked all 12 workspaces at desktop and 390 px. Local Ollama provided the contract and policy responses and expense categorisation. Windows OCR remained blocked.

## 199 Limitations, responsible AI and future roadmap

Production deployment would need identity, access control, external integrations, legal validation and representative evaluation data.

Verify an approved OCR runtime on this workstation. Evaluate models and controls on authorised representative cases.
All five independent tool experiments now have evidence. Deployment controls and representative testing remain future work.

## 200 Day 4 conclusion

Invoice processing links document evidence to a financial decision. Contract review directs attention to specific clauses.

Forecasts inform planning and policy exceptions guide investigations. People remain responsible for decisions.
