# Final panel technical reference

All application records and case inputs in the demonstrations are synthetic. The sentiment classifier is trained on a separately attributed public review dataset. Saved metrics describe their recorded evaluations.

## SupplyChain IQ

- Next.js and React relay to FastAPI. SQLite persists operational records. HistGradientBoostingRegressor uses lag, historical-average and calendar features. Historical windows train only on earlier observations. GLV-101 at 12 days recorded app MAE 6.61 baseline versus 9.16 model. Isolation Forest scores sensor observations.
- Bounded Windows exact enumeration applies when native OR-Tools cannot load. The standalone native Colab result was 45.17 versus 36.20 synthetic kilometres. The standalone n8n approval simulated 435 units. The separate inventory example uses 120 on hand, a 200-unit reorder point and a 150-unit draft. Local Ollama is advisory and buyer approval remains human.
- Reproduce with GLV-101 and horizon 12. Open the Inventory Intelligence example for the current revision. [Backend algorithms](Day-01-Supply-Chain-Warehouse-and-Logistics/application/backend/analytics.py) · [Walkthrough](Day-01-Supply-Chain-Warehouse-and-Logistics/documentation/USER_WALKTHROUGH.md) · [Independent experiments](Day-01-Supply-Chain-Warehouse-and-Logistics/demos)

## TalentMatch AI

- Jinja, FastAPI and SQLite handle role-restricted hiring records. pypdf reads digital résumé text. Literal skill matches and all-minilm cosine similarity surface source evidence. Local Qwen generates drafts and answers from retrieved policy passages with citations. A recruiter confirms candidate details.
- The linear regression trend was evaluated on four chronological holdouts from the synthetic staffing series. MAE 1.50 baseline versus 1.05 trend. The next estimate was 53.26 people. Fixed rules create onboarding tasks after human decisions.
- Open recorded application #49 and offer #21 in the verified synthetic scenario. Ask “When must new hires complete security training?” The recorded answer cited P01 for seven days. [Implementation](Day-02-HR-and-Talent-Acquisition/application/intelligence.py) · [Evidence](Day-02-HR-and-Talent-Acquisition/documentation/EVIDENCE.md)

## Customer360 AI

- FastAPI serves browser forms, and SQLite persists leads, campaigns and service records. Standardised lead signals feed logistic regression. A 360-example synthetic training set and 120-example holdout gave 80.0% accuracy and 0.874 ROC-AUC. Binary sentiment uses TF-IDF and logistic regression on UCI Sentiment Labelled Sentences, CC BY 4.0. The 596-example holdout gave 83.6% accuracy. The 40–60% band indicates human review.
- Local Qwen drafts content. all-minilm ranking retains up to two policy passages at cosine similarity 0.35 or higher. Citation checks and abstention bound answers. Sales extrapolation and account group labels are deterministic. Apollo, HubSpot and Tidio trials are separate.
- Lead example: engagement 82, visits 12, fit 91, idle days 3 produced 99.1%. Ask “How many days after delivery can I return unopened hardware?” The saved response cited CS-01 and 30 calendar days. [Training](Day-03-Sales-Marketing-and-Customer-Service/application/train.py) · [Retrieval](Day-03-Sales-Marketing-and-Customer-Service/application/ai.py) · [Saved examples](Day-03-Sales-Marketing-and-Customer-Service/data/batch02_evidence.json)

## FinGuard AI

- HTML, CSS and JavaScript use a FastAPI backend and SQLite. Digital PDFs use pypdf. Scanned images can use offline Tesseract.js where the Windows native engine is restricted. Local Qwen uses quoted source passages for advisory responses. Deterministic match, duplicate and policy checks precede human review.
- The website trend was tested on six chronological periods. Revenue MAE was MYR 4,892.38 versus 3,182.14, and expenses were MYR 4,624.52 versus 2,954.44. Isolation Forest on 36 synthetic test records gave 11 true positives, 25 true negatives and zero errors on that split. Prophet and PyOD are independent notebook tests. Nanonets, GO Review and Dify are separate experiments.
- Scan FG-2401 and check order PO4401, MYR 1,100 subtotal and MYR 88 tax. The total is MYR 1,188. The human posts a simulated ledger entry after review. [OCR](Day-04-Finance-Legal-and-Compliance/ocr.py) · [Intelligence](Day-04-Finance-Legal-and-Compliance/intelligence.py) · [Handover](Day-04-Finance-Legal-and-Compliance/documentation/FINAL_HANDOVER.md)

## Enterprise360 AI

- HTML, CSS and JavaScript call FastAPI. SQLite stores revisioned cases, evidence and audited decisions. Read-only adapters reach Customer360 sales, SupplyChain inventory, TalentMatch workforce and FinGuard financial records. Rules evaluate sales, stock, staffing, budget and contract. Local Qwen 2.5 3B recommends an action from stored evidence with a labelled deterministic fallback.
- Example: 100 GLV-101 gloves, MYR 12,000 order, MYR 8,000 fulfilment, three staff required. In the recorded live case 120 gloves passed, staffing was unconfirmed and MYR 12 available left a MYR 7,988 gap. The practice scenario uses separately labelled fixture evidence and a simulated approval. No external orders or payments occur.
- [Adapters and assistant](Day-05-Conclusion-and-Cross-Department-Integration/application/integrations.py) · [SQLite schema](Day-05-Conclusion-and-Cross-Department-Integration/application/schema.sql) · [Reproducible walkthrough evidence](Day-05-Conclusion-and-Cross-Department-Integration/documentation/USABILITY_EVIDENCE.md)

Production use would require authorised real data, representative performance testing, stronger identity and access controls, privacy and retention review, monitoring, and accountable approvals. These exercises support local demonstration and technical discussion.
