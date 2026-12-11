# Final portfolio verification handover

All five applications are working local portfolio applications within the verified synthetic demonstration scope. Public deployment remains cancelled. This revision builds on [486b30f](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/486b30ffb9e494e944a96245348702741e3b8ea9).

| Application | Local website | Closure result |
| --- | --- | --- |
| SupplyChain IQ | [3100](http://127.0.0.1:3100/) | 13 regression passes and 2 native-only skips. The Windows application used exact enumeration and returned 29 synthetic km versus a 30 km baseline, with 73 versus 75 minutes. Windows Application Control blocks the native extension. The separate Colab experiment uses native OR-Tools and its own 45.17 km versus 36.20 km example. |
| TalentMatch AI | [3102](http://127.0.0.1:3102/) | Six tests passed, including local model and attendance tests. Chrome verified clock-in, clock-out, saved history after reload, employee record scoping and narrow layout. A read-only check after restart found one closed shift and two audit rows. Duplicate or missing punches, another employee's record and clock-in on approved leave are rejected. |
| Customer360 AI | [3103](http://127.0.0.1:3103/) | Seven tests passed. Chrome verified all 15 redesigned CRM workspaces, sales conversion, genuine Ollama generation, reviewed drafts, sentiment-linked support, cited answers and human escalation. Forecast trend and predefined segments remain conventional calculations. |
| FinGuard AI | [3104](http://127.0.0.1:3104/) | Four tests passed, including a real OCR regression. Chrome uploaded the sample PNG and matched FG-2401, PO4401 and MYR 1,188.00. Windows blocked the original WinRT binding. A genuine offline Tesseract.js English fallback handled the scan, with no security-policy changes. Digital PDFs still use their embedded text. Image-only PDFs require exported image pages. |
| Enterprise360 AI | [3105](http://127.0.0.1:3105/) | 13 tests passed. Chrome replayed all four current local APIs, an approved practice case, a blocked live case and rejection. Stopping the isolated inventory API produced UNAVAILABLE without substitution. The captured case persisted after restart, and the source probe recovered. |

## Interactive automation and visual verification

The isolated authenticated n8n editor executed both manager decisions through the signed Wait form. Execution 1 generated SIM-PO-1 for 435 units. Execution 2 rejected the recommendation and retained a null order. Both terminal reports used live qwen2.5:3b, reconciled the authoritative inventory values and recorded that no external order was sent. This is a standalone workflow.

Chrome showed five distinct workspaces. SupplyChain retains an ivory and graphite industrial console. TalentMatch has a light violet top-navigation layout. Customer360 now uses a blue CRM with grouped navigation for Sales, Marketing and Customer Service. FinGuard retains its navy terminal and split document view. Enterprise360 uses an evidence-led home and decision gates. See the [side-by-side Chrome capture](portfolio-verification/closure/side-by-side.jpg).

## Startup and persistence

Run `.START_PORTFOLIO.ps1` and `.STOP_PORTFOLIO.ps1` from the repository root. Shutdown now tolerates the Windows launcher exiting as its child listener stops, while respecting the owned process manifest. The stopped-state test closed seven application listeners and reopened all five websites with existing dependencies and synthetic databases. The test did not reboot Windows. Ollama remained available locally with `qwen2.5:3b` and `all-minilm:latest`. The standalone n8n proof used a cached runtime and a separate local profile. Individual setup is documented in the departmental READMEs.

For FinGuard on another installation, run `npm.cmd ci --prefix ocr-runtime --ignore-scripts` from Day 4 once to install the pinned offline OCR engine and English model. For TalentMatch, follow the [attendance walkthrough](Day-02-HR-and-Talent-Acquisition/documentation/USER_WALKTHROUGH.md#attendance-and-leave) to provision an employee account linked to an existing synthetic employee. Managers can record shifts on behalf of employees with their existing role.

## Presentations and playback

- [Updated traceability matrix](PORTFOLIO_FEATURE_TRACEABILITY.md) and [closure evidence](portfolio-verification/closure/)
- [Day 1](Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/), [Day 2](Day-02-HR-and-Talent-Acquisition/presentation/output/), [Day 3](Day-03-Sales-Marketing-and-Customer-Service/presentation/output/), [Day 4](Day-04-Finance-Legal-and-Compliance/presentation/output/) and [Day 5](Day-05-Conclusion-and-Cross-Department-Integration/presentation/output/)
- [Master PowerPoint and PDF](Final-Master-Presentation/)

Desktop PowerPoint exported five 50-page PDFs and the 250-page master. Slide numbers and note presence were checked for every slide. All 250 master pages were individually rendered and compared with the baseline. Substantial differences were restricted to the 23 intended slide positions. The page check found no glyphs outside the page bounds. Changed pages received a visual review. The overall cover and embedded media payloads were preserved. All 37 external hyperlink relationships matched the baseline. External destination availability and a complete slide-by-slide manual visual sign-off remain unverified.

Chrome decoded video and audio from the separate Day 1, 2, 3 and 5 introductions. The Day 3 separate file is present locally under its existing double-extension filename. No canonical Day 4 introduction was found in Downloads, Desktop, Documents, Videos or the checked OneDrive paths. No replacement was generated. Chrome also decoded all five embedded MP4 payloads, with audio on four and silent ambient media on one. Some direct PowerPoint player calls returned E_FAIL, so complete in-slide playback and audibility through physical speakers remain unverified.

## GitHub release

Private main was verified after publishing the [closure release e6e09b46a4a191c9793531812720ca361e35f08a](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/e6e09b46a4a191c9793531812720ca361e35f08a). All five workflows passed for that commit. GitHub accepted the 62.31 MiB master PDF with a size recommendation warning.

- [Application checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48818547995)
- [Customer360 AI checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48818548043)
- [Enterprise360 AI checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48818548648)
- [Presentation checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48818547912)
- [TalentMatch AI checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48818548492)
