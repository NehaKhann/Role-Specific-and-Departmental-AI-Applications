# Final portfolio verification handover

Verification date 11 December 2026. The public deployment phase is cancelled. All five applications were launched concurrently on loopback with isolated synthetic SQLite databases. The private GitHub repository remains the delivery source.

## Local websites and verification

| Application | Local website | Verified in this pass | Open limitation |
| --- | --- | --- | --- |
| SupplyChain IQ | [3100](http://127.0.0.1:3100/) | API 8101, all 10 modules opened in Chrome, one 390 px width check, 13 regression tests passed | One native solver test failed and one skipped because of Windows Application Control. Genuine enumeration still passed fallback tests. The website assistant returned live Ollama inference for GLV-101. The standalone n8n export passed approval/rejection branch replay and actual Ollama reconciliation. The interactive n8n server was unavailable. |
| TalentMatch AI | [3102](http://127.0.0.1:3102/) | 15 modules at desktop and mobile, 5 tests including live Qwen and embeddings, linked Chrome workflow with vacancy 14, applicant 49, approved offer 21 and employee 53 | The Attendance and Leave workspace manages leave. Time-clock attendance is unimplemented. |
| Customer360 AI | [3103](http://127.0.0.1:3103/) | Current SQLite CRM, 15 Chrome workspaces, 7 tests with live Ollama, opportunity conversion, reviewed campaign draft, resolved support ticket, cited reply and unsupported-question escalation | Forecast trend and preset segmentation are deterministic. No communications are sent. |
| FinGuard AI | [3104](http://127.0.0.1:3104/) | API 8104, 12 Chrome modules and narrow layouts, 3 tests and HTTP workflow/restart checks. Contract, assistant and expense paths returned Ollama output. | Digital PDF extraction works. Uploading the scanned MYR 1,188.00 invoice returned HTTP 422. A direct WinRT import was blocked by Application Control. No extraction value could be verified for the scan. |
| Enterprise360 AI | [3105](http://127.0.0.1:3105/) | 13 tests, 11 Chrome destinations, 7 scenario options, 4 working links and reachability checks, successful practice approval, blocked live case, human rejection, and real source outage | Workforce aggregates give context. A person must confirm case staffing and review the contract. |

## Corrections and visual identity

TalentMatch now uses a light violet People and Talent workspace with top-level navigation, softer workforce metrics and readable tables. Chrome found a mobile skills selector wider than the viewport. Constraining the form grid resolved the overflow across all 15 workspaces. SupplyChain retains the industrial operations dashboard, Customer360 the CRM account and pipeline workspaces, FinGuard its navy financial terminal, and Enterprise360 its evidence and decision-gate structure. A further comparative visual redesign of the CRM was outside the verified changes in this release.

Enterprise360's reachability check now uses the same configured CRM port as its business-data adapter. Its four existing departmental links were reused and verified. Windows virtual-environment launchers spawned child listeners, so the consolidated shutdown script now records and validates those listeners before stopping them.

## Startup and shutdown

From repository root in Windows PowerShell, run `.START_PORTFOLIO.ps1` and `.STOP_PORTFOLIO.ps1`. Startup checks the installed Python 3.12 environment, existing Day 1 virtual environment, the built Next.js app, model IDs and API readiness. It keeps already-running services and uses only loopback ports. Logs and the owned process register go to `%LOCALAPPDATA%PanelPortfolio` unless overridden. For an isolated synthetic run, use `.START_PORTFOLIO.ps1 -SyntheticDataDirectory <directory> -StateDirectory <directory>` and pass the same state directory to shutdown. An empty TalentMatch demonstration database needs the existing synthetic account provisioning and catalogue seed documented in the Day 2 user guide.

For individual commands, see the respective departmental README through the root navigation. Ollama normally starts through the launcher if absent. The required installed models are `qwen2.5:3b` and `all-minilm:latest`. Use `ollama list` to inspect availability. For the separate n8n demonstration, start the installed n8n with `n8n start`, open `http://127.0.0.1:5678`, and use the existing workflow and instructions in Day 1's n8n evidence folder. n8n is independent of the five-site launcher. No new runtime or dependency was downloaded.

## Persistence and integration

The shutdown check confirmed all seven application listeners stopped. Restarting with the same five test databases retained Enterprise360's approved practice case and rejected live case. FinGuard's HTTP replay separately reopened a database and recovered the approved invoice, resolved compliance exception and extraction audit. The CRM browser workflow persisted a USD 4,300 opportunity at Proposal and read its data through the CRM adapter.

Enterprise360 read four actual local APIs. The CRM response identified the SQLite-backed source, inventory reported 120 gloves for an order of 100, and the HR source returned headcount and leave context with no case assignment. The presentation Chrome replay had MYR 12 available against MYR 8,000 after the isolated finance exercise adjusted the example budget. A separate initial-seed API run had MYR 1,200 available. Both remained blocked on budget and case staffing. The successful practice case used MYR 10,000 and human-confirmed staffing and contract review. Stopping the isolated inventory API produced an explicit UNAVAILABLE source during a LIVE assessment. No fixture was substituted. Decisions were simulated.

## Evidence and presentation package

- [Module and feature traceability](PORTFOLIO_FEATURE_TRACEABILITY.md)
- [Chrome screenshots and verification records](portfolio-verification/evidence/)
- [Day 1 PowerPoint and PDF](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/)
- [Day 2 PowerPoint and PDF](Day-02-HR-and-Talent-Acquisition/presentation/output/)
- [Day 3 PowerPoint and PDF](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/)
- [Day 4 PowerPoint and PDF](Day-04-Finance-Legal-and-Compliance/presentation/output/)
- [Day 5 PowerPoint and PDF](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/)
- [Master PowerPoint and PDF](Final-Master-Presentation/)

All six PDFs were exported by desktop PowerPoint. Each departmental deck and PDF has 50 slides or pages. The master has 250, numbered 001–250, with Neha Khan's profile and departmental topics on slide 001. The exports were rendered and numbering and note presence were checked. The updated TalentMatch and Enterprise360 slide imagery uses recorded Chrome evidence. Genuine workflow notes, individual commercial experiments and existing embedded multimedia were retained. Multimedia playback was not reverified in this pass. A complete per-slide visual sign-off and action-by-action coverage cannot be claimed for the entire portfolio.

Standalone introductions retained in the private repository are [Day 1](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/videos/SupplyChain_IQ_Cinematic_Introduction.mp4), [Day 2](Day-02-HR-and-Talent-Acquisition/presentation/videos/TalentMatch_AI_Cinematic_Introduction.mp4) and [Day 5](Day-05-Conclusion-and-Cross-Department-Integration/presentation/videos/Enterprise360_AI_Cinematic_Introduction.mp4). Day 3's tracked [opening film](Day-03-Sales-Marketing-and-Customer-Service/assets/videos/opening.mp4) remains present, along with the untracked local separate export in its presentation/videos folder. This verification did not locate a canonical Day 4 introduction. No video was regenerated or republished.

## Release status

The five applications are working local portfolio applications. Scanned-image OCR, attendance clock-in coverage, interactive n8n approval-form retesting and the Day 4 introduction are unresolved. Historical deployment planning does not apply to the local release. Private main was verified at [release b3c5c931dcf40c01746628fc045738b5364f9733](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/b3c5c931dcf40c01746628fc045738b5364f9733). CI at handover: Application checks (success), Customer360 AI checks (success), Enterprise360 AI checks (success), Presentation checks (success), TalentMatch AI checks (success).
