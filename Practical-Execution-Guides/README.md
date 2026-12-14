# Practical Application Execution Guides

Open a guide alongside its local website in Chrome. Copy the shaded inputs into the named fields, then compare the result with the guide's observed or expected output. The guides are for users, developers, reviewers and hiring panel members rehearsing with synthetic business data.

| Day | Department and application | Local website | Guide |
| --- | --- | --- | --- |
| 01 | Supply Chain, Warehouse & Logistics · SupplyChain IQ | [Open SupplyChain IQ](http://127.0.0.1:3100/) | [Practical execution PDF](SupplyChain_IQ_Practical_Execution_Guide.pdf) |
| 02 | HR & Talent Acquisition · TalentMatch AI | [Open TalentMatch AI](http://127.0.0.1:3102/login) | [Practical execution PDF](TalentMatch_AI_Practical_Execution_Guide.pdf) |
| 03 | Sales, Marketing & Customer Service · Customer360 AI | [Open Customer360 AI](http://127.0.0.1:3103/) | [Practical execution PDF](Customer360_AI_Practical_Execution_Guide.pdf) |
| 04 | Finance, Legal & Compliance · FinGuard AI | [Open FinGuard AI](http://127.0.0.1:3104/) | [Practical execution PDF](FinGuard_AI_Practical_Execution_Guide.pdf) · [Sample uploads](FinGuard-Sample-Inputs/README.md) |
| 05 | Conclusion & Cross-Department Integration · Enterprise360 AI | [Open Enterprise360 AI](http://127.0.0.1:3105/) | Forthcoming |

## Prepare the local environment

Use the [portfolio access guide](../PORTFOLIO_ACCESS_GUIDE.md#start-and-stop-on-windows) for Windows startup, shutdown, ports and service checks. The portfolio uses Python 3.12, installed departmental dependencies and a built Day 1 Next.js frontend. Local Ollama provides generation through Qwen and TalentMatch embeddings through all-minilm. The separate n8n editor is optional for these website scenarios. Follow the departmental instructions for [SupplyChain IQ](../Day-01-Supply-Chain-Warehouse-and-Logistics/README.md) and [TalentMatch AI](../Day-02-HR-and-Talent-Acquisition/documentation/USER_WALKTHROUGH.md) when setting up each application.

Use an isolated synthetic database for any rehearsal that changes records. SupplyChain IQ opens directly. TalentMatch requires a local synthetic account with the appropriate role. Obtain the password through the local-only handover or provision an account in the intended rehearsal database using the TalentMatch walkthrough. Keep credentials out of shared documents. Sign out between roles or use separate Chrome profiles.

## Recommended testing order

1. Check the two website URLs and Ollama availability. Download the PDF you plan to use, then open it beside the site.
2. Rehearse Day 1 first. Follow demand forecasting into the inventory calculation and simulated approval. Use the route, maintenance and logistics cases as follow-ups. Test the assistant's source references and response labels before the panel.
3. Rehearse Day 2 next. Create an isolated staffing request and vacancy, apply as a synthetic applicant, then switch to a recruiter and hiring manager for review, the offer and onboarding.
4. Rehearse Day 3 from account and lead through campaign review and service resolution. Continue with Day 4 invoice intake, approval, contract review and finance assistant. Add Day 5 when its guide arrives.

## Verification and limitations

- **SupplyChain IQ.** The guide preserves results from the isolated Chrome walkthrough and identifies optional practice that was not executed there. Page 8 reflects the subsequent Chrome verification of live assistant responses, unavailable pricing, the human approval boundary and labelled application-data fallback. Stock and forecast values depend on the selected synthetic database. The Windows routing example uses the verified exact-enumeration fallback. The optional 435-unit n8n case uses separate records.
- **TalentMatch AI.** The Technology case was verified in isolated Chrome. The PDF and pasted résumé each returned five explicit matches out of seven and the same displayed semantic scores. A recruiter confirmed qualification and experience. Similarity scores help locate passages. The course catalogue returned no Machine Learning match and has no course-authoring interface.
- **Customer360 AI.** Chrome verified the connected sales, marketing and service scenario with live drafting and cited retrieval. Assigned segments and the sales trend are illustrative.
- **FinGuard AI.** Chrome verified PDF intake, simulated approval, offline image OCR, contract observations, forecasting and cited policy retrieval. Optional high-value and escalation exercises are labelled as practice. Use the [existing synthetic samples](FinGuard-Sample-Inputs/README.md).
- The guides contain selectable text and fictional examples. Production results, external communications and real business decisions are outside the rehearsal scope.
