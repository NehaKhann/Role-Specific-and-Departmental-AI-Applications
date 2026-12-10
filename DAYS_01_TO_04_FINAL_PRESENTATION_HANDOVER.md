# Days 01–04 final presentation handover

The four editable decks contain 50 slides each. Their matching PDF exports cover folios 001–200 of the 250-slide programme.

| Day | Editable PowerPoint | Matching PDF |
| --- | --- | --- |
| 01 | [SupplyChain IQ](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pptx) | [PDF](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pdf) |
| 02 | [TalentMatch AI](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pptx) | [PDF](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pdf) |
| 03 | [Customer360 AI](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pptx) | [PDF](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pdf) |
| 04 | [FinGuard AI](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pptx) | [PDF](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pdf) |

## Changes and evidence reviewed

- **Day 01.** Clarified how to move from demand forecasts to inventory review and reorder approval. Distinguished the standalone 435-unit replenishment experiment from the application result and explained the Windows route-solver fallback. Checked the saved n8n and Ollama outputs and the route, forecasting and maintenance notebook evidence. The 45.17 km and 36.20 km routes use synthetic distances. [Hands-on demonstrations](Day-01-Supply-Chain-Warehouse-and-Logistics/demos)
- **Day 02.** Made the workforce estimate actionable as an aggregate planning input and clarified the linked recruitment and onboarding example. Cross-checked the 1.50 versus 1.05 aggregate forecast error and the linked vacancy, candidate application, interview, offer, employee and onboarding records against saved browser evidence. [Browser evidence](Day-02-HR-and-Talent-Acquisition/assets/charts/final-browser-evidence.json)
- **Day 03.** Clarified the lead, sentiment and chatbot decisions and separated the four working AI capabilities from synthetic records, prototype interactions and proposed software. Retained the genuine Apollo, HubSpot Breeze and Tidio exploration evidence. [Verified demonstration data](Day-03-Sales-Marketing-and-Customer-Service/data/verified_demo.json)
- **Day 04.** Replaced repeated text layouts with editable process flows and diagrams, including the browser-to-database architecture and selected data relationships on slides 181 and 183. Clarified the invoice-to-approval and audit journey. The FinGuard invoice and forecast are distinct from independently saved Nanonets, GO Review, Prophet, PyOD and Dify exercises. [Tool evidence manifest](Day-04-Finance-Legal-and-Compliance/documentation/commercial-ai-tools/EVIDENCE_MANIFEST.md)

## Selectable demonstration inputs

- [Day 01 prompts and inputs](Day-01-Supply-Chain-Warehouse-and-Logistics/documentation/LIVE_DEMO_PROMPTS.md)
- [Day 02 prompts and inputs](Day-02-HR-and-Talent-Acquisition/documentation/LIVE_DEMO_PROMPTS.md)
- [Day 03 prompts and inputs](Day-03-Sales-Marketing-and-Customer-Service/documentation/LIVE_DEMO_PROMPTS.md)
- [Day 04 prompts and inputs](Day-04-Finance-Legal-and-Compliance/documentation/LIVE_DEMO_PROMPTS.md)

## Release verification and limits

- PowerPoint exported all four PDFs. All 200 final pages were rendered at 1280 × 720 and compared with the baseline renders. The visual review used contact sheets and selected individual full-resolution slides, including the revised architecture and data diagrams. The [slide audit](DAYS_01_TO_04_SLIDE_AUDIT.md) records the disposition for every folio.
- Verified each PDF folio and the count of editable PowerPoint slides. Speaker notes XML and embedded media payloads matched the baseline across all four decks. The original media payload counts were 29, 32, 34 and 36. Desktop playback and audio were outside this verification. The separately managed cinematic introductions remain external.
- Screenshot claims were checked against saved evidence. Some existing interface screenshots are cropped to the relevant control or chart. Application services and independent experiments were not rerun for this presentation audit.
- The baseline presentations are recoverable from commit `7be68dc58592c17fcfd062a4787e434850a80bcf`. The release revision is recorded in the Git history of this handover. [Repository Actions](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions)

The initial audited deck export was published in commit `1c6e30012ff40801b8659f89562d4127e37298f9`. Its Presentation, Application, TalentMatch AI and Customer360 AI workflows passed. The subsequent visual proof fixed a caption collision on slide 035 and removed unrelated chart wording on slide 148. Both corrected slides were inspected at 1280 × 720 in desktop PowerPoint.
