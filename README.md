# Role-Specific & Departmental AI Applications

**Neha Khan** · Software Engineering Graduate · Full-Stack Developer · Aspiring AI Engineer

This five-department portfolio traces business problems from requirements and architecture through software implementation, applied AI, testing and human review. It contains 250 reference slides and five applications built with synthetic business data.

- [Editable master PowerPoint](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pptx) and [master PDF](Final-Master-Presentation/Role_Specific_and_Departmental_AI_Applications_250_Slides.pdf)
- [Slide index](Final-Master-Presentation/MASTER_SLIDE_INDEX.md), [handover](Final-Master-Presentation/MASTER_PRESENTATION_HANDOVER.md) and [verification](Final-Master-Presentation/MASTER_PRESENTATION_VERIFICATION.md)
- [Cinematic introduction playback guide](Final-Master-Presentation/CINEMATIC_VIDEO_PLAYBACK_GUIDE.md)

| Slides | Department and application | Portfolio scope | Departmental materials |
| --- | --- | --- | --- |
| 001–050 | Supply Chain, Warehouse & Logistics · **SupplyChain IQ** | Demand forecasting, route optimisation, inventory control automation and predictive maintenance | [Project](Day-01-Supply-Chain-Warehouse-and-Logistics/README.md) · [PowerPoint](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pptx) · [PDF](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pdf) |
| 051–100 | HR & Talent Acquisition · **TalentMatch AI** | Résumé screening, job description drafting, onboarding automation and training needs analysis | [Project](Day-02-HR-and-Talent-Acquisition/README.md) · [PowerPoint](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pptx) · [PDF](Day-02-HR-and-Talent-Acquisition/presentation/output/Day_02_TalentMatch_AI.pdf) · [Cinematic introduction](Day-02-HR-and-Talent-Acquisition/presentation/videos/TalentMatch_AI_Cinematic_Introduction.mp4) |
| 101–150 | Sales, Marketing & Customer Service · **Customer360 AI** | Content generation, sentiment analysis, lead scoring and chatbots in a database-backed CRM | [Project](Day-03-Sales-Marketing-and-Customer-Service/README.md) · [PowerPoint](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pptx) · [PDF](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/Day_03_Customer360_AI.pdf) |
| 151–200 | Finance, Legal & Compliance · **FinGuard AI** | Invoice processing, contract review, financial forecasting and compliance monitoring | [Project](Day-04-Finance-Legal-and-Compliance/README.md) · [PowerPoint](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pptx) · [PDF](Day-04-Finance-Legal-and-Compliance/presentation/output/Day_04_FinGuard_AI.pdf) |
| 201–250 | Conclusion & Cross-Department Integration · **Enterprise360 AI** | Business analysis, enterprise and solution architecture, software engineering, intelligent automation and integrated AI decision support | [Project](Day-05-Conclusion-and-Cross-Department-Integration/README.md) · [PowerPoint](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pptx) · [PDF](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/Day_05_Enterprise360_AI.pdf) · [Cinematic introduction](Day-05-Conclusion-and-Cross-Department-Integration/presentation/videos/Enterprise360_AI_Cinematic_Introduction.mp4) |

## Standalone cinematic introductions

- [SupplyChain IQ](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/videos/SupplyChain_IQ_Cinematic_Introduction.mp4)
- [TalentMatch AI](Day-02-HR-and-Talent-Acquisition/presentation/videos/TalentMatch_AI_Cinematic_Introduction.mp4)
- [Customer360 AI](Day-03-Sales-Marketing-and-Customer-Service/presentation/videos/Customer360_AI_Cinematic_Introduction.mp4)
- [FinGuard AI](Day-04-Finance-Legal-and-Compliance/presentation/videos/FinGuard_AI_Cinematic_Introduction.mp4)
- [Enterprise360 AI](Day-05-Conclusion-and-Cross-Department-Integration/presentation/videos/Enterprise360_AI_Cinematic_Introduction.mp4)

## Start the panel review

[Panel review guide](PANEL_REVIEW_GUIDE.md) · [Final panel audit](FINAL_PANEL_READINESS_REPORT.md) · [Feature-to-slide matrix](PORTFOLIO_FEATURE_TRACEABILITY.md)

![Five application interfaces captured in Chrome](portfolio-verification/closure/side-by-side.jpg)

## Practical Application Walkthroughs

Use these step-by-step guides to reproduce the demonstrated business scenarios with copyable synthetic inputs and check the observed results.

- [Practical execution guide index](Practical-Execution-Guides/README.md)
- [SupplyChain IQ practical execution guide](Practical-Execution-Guides/SupplyChain_IQ_Practical_Execution_Guide.pdf)
- [TalentMatch AI practical execution guide](Practical-Execution-Guides/TalentMatch_AI_Practical_Execution_Guide.pdf)
- [Customer360 AI practical execution guide](Practical-Execution-Guides/Customer360_AI_Practical_Execution_Guide.pdf)
- [FinGuard AI practical execution guide](Practical-Execution-Guides/FinGuard_AI_Practical_Execution_Guide.pdf) and [sample uploads](Practical-Execution-Guides/FinGuard-Sample-Inputs/README.md)

## Application walkthroughs and evidence

- SupplyChain IQ [user walkthrough](Day-01-Supply-Chain-Warehouse-and-Logistics/documentation/USER_WALKTHROUGH.md)
- TalentMatch AI [user walkthrough](Day-02-HR-and-Talent-Acquisition/documentation/USER_WALKTHROUGH.md)
- Customer360 AI [implementation and verification](Day-03-Sales-Marketing-and-Customer-Service/documentation/BATCH_02_HANDOVER.md)
- FinGuard AI [user walkthrough](Day-04-Finance-Legal-and-Compliance/documentation/USER_WALKTHROUGH.md)
- Enterprise360 AI [business user guide](Day-05-Conclusion-and-Cross-Department-Integration/documentation/ENTERPRISE360_USER_GUIDE.md)

- [Customer360 full application handover](CUSTOMER360_FULL_APPLICATION_HANDOVER.md)


## How the applications work together

Enterprise360 reads the four departmental HTTP APIs, records the evidence against a case revision and applies readiness rules. Ollama helps explain the evidence. A human records the final simulated decision. An unavailable source remains marked unavailable. [Implemented architecture](Day-05-Conclusion-and-Cross-Department-Integration/documentation/IMPLEMENTED_ARCHITECTURE.md)

The portfolio uses Python, FastAPI and SQLite. SupplyChain also uses Next.js and TypeScript. The demos include local Ollama generation and embeddings, scikit-learn models, OR-Tools with an explicitly labelled enumeration fallback, offline Tesseract.js OCR and standalone n8n automation.

## Windows startup and verification

Run [START_PORTFOLIO.ps1](START_PORTFOLIO.ps1) from the repository root, then use [STOP_PORTFOLIO.ps1](STOP_PORTFOLIO.ps1) to stop the application processes. Setup and ports are in the [local handover](FINAL_PORTFOLIO_VERIFICATION_HANDOVER.md). Applications use loopback and the GitHub repository is private.

Verified evidence includes a 435-unit simulated n8n approval, a CRM campaign draft generated by Ollama, saved TalentMatch attendance, a scanned MYR 1,188.00 invoice, and separate successful practice and blocked live-source Enterprise360 cases. Human decisions remain authoritative and business records are synthetic. Review the [verification handover](FINAL_PORTFOLIO_VERIFICATION_HANDOVER.md) for CI and limitations.
