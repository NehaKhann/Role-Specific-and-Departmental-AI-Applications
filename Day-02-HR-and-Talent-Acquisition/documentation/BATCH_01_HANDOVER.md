# Day 02 Batch 01 handover

**TalentMatch AI** is a local, synthetic HR and applicant tracking prototype for the second day of the five-day panel. Slides 051 through 100 contain all four mandatory applications and follow the order business context, AI methods, architecture, implementation and results. The 30-minute panel budget applies to the five days together.

## Application and verification

All 15 modules and their walkthrough actions are listed in [USER_WALKTHROUGH.md](USER_WALKTHROUGH.md). The verified recruitment scenario links a staffing requirement to a drafted vacancy, synthetic résumé upload, human review, interview, manager-approved simulated offer, employee creation and three onboarding tasks. Skills-gap review creates a training activity. The audit view identifies the recorded workflow operations. FastAPI, Jinja and SQLite reuse the preliminary package's stack. The architecture and permission boundaries are documented [here](ARCHITECTURE.md).

The isolated Python suite passed all four tests with live Ollama enabled. It tested stored workflows, authorization, request tokens, duplicate and invalid transitions, local model operations and the fallback boundary. The Chromium scenario exercised the stored recruitment flow, PDF extraction, skills evidence, training analysis, a cited policy response and a narrow viewport. It captured all 15 modules. The migrated Day 01 FastAPI regression suite also passed all 15 tests.

The Qwen model produced an editable local draft and grounded a security training answer with synthetic policy citation P01. The all-minilm model returned 384-dimensional embeddings. It ran on CPU for reliability. The policy assistant withheld an answer to an unsupported question. Aggregate chronological evaluation measured mean absolute error of 1.75 people for the last observation baseline and 0.77 for linear regression. The next synthetic staffing estimate was 61.125 people. These are prototype results on synthetic data.

## Presentation and evidence

[PowerPoint](../presentation/output/Day_02_TalentMatch_AI.pptx), [PDF](../presentation/output/Day_02_TalentMatch_AI.pdf), [contact sheet](../presentation/output/CONTACT_SHEET.jpg) and [evidence](EVIDENCE.md). The deck has 50 editable slides and 50 notes, numbered 051 to 100. Slide 051 contains the 24-second opening film. Slide 080 contains the 50-second product film. Slides 059 and 068 contain animated GIFs. The files and muted autoplay settings were checked inside the PowerPoint package. The PDF shows static poster frames. Desktop PowerPoint playback and manual control remain unverified.

## Startup and limitations

Use [the Windows setup instructions](USER_WALKTHROUGH.md). A direct Python launch on Windows and loopback HTTP/browser access were verified. The environment's PowerShell execution policy blocked direct script invocation. The prototype covers targeted record changes and synthetic leave requests. Full administrative CRUD, attendance time punches, scanned résumé OCR and live external notifications are outside the verified implementation. Policy retrieval uses curated synthetic sources. Production fairness, security and productivity outcomes were not evaluated.

## Repository

[Role-Specific-and-Departmental-AI-Applications](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications) is the renamed private repository. Implementation commit: 4ebaf14534ec8ffa0c8bfde4652f9e042993ac6a. GitHub Actions application, presentation and TalentMatch AI checks all passed on that commit.

Batch 02 review priorities are desktop PowerPoint playback, readability of the densest screenshots and the scope of any additional record editing required for the panel.

The latest [Day 1 PowerPoint](../../Day-01-Supply-Chain-Warehouse-and-Logistics/presentation/output/Day_01_SupplyChain_IQ.pptx) is the master design reference. Day 2 follows its exact slide dimensions, Georgia and Arial typography, graphite and ivory backgrounds, section headers, footer rule and right-aligned folios. Day 2 uses the required series-wide numbering, 051 through 100 out of 250. The deck retains both videos, both GIFs, editable charts and genuine captures. It adds a branched editable system diagram and fade transitions at section breaks. The updated deck and PDF were rendered and the media relationships were verified.
