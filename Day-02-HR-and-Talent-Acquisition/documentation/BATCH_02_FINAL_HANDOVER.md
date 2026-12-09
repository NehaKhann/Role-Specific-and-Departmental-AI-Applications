# Day 02 Batch 02 final handover

TalentMatch AI retains the local FastAPI, Jinja, SQLite and Ollama architecture. Batch 02 adds editable vacancy drafts and active employee work details, workflow guidance, and a visual comparison of historical forecast errors. Changes remain subject to server-side role checks and audit logging. The 15-module browser walkthrough uses synthetic records, and consequential hiring decisions stay with a human reviewer.

## Verification

- All four isolated Python tests passed with TALENT_LIVE_TEST=1. Coverage includes server roles, invalid credentials, form tokens, edit restrictions, duplicate operations, onboarding persistence, local Qwen generation, 384-dimensional embeddings, policy citations and abstention. The staffing evaluation returned 1.75 baseline mean absolute error versus 0.77 for the trend model. The next synthetic estimate was 61.125 people.
- Chromium passed the complete recruitment-to-onboarding scenario and the mobile width check at 390 pixels. A separate UI check edited an employee department and confirmed persistence after reload. Module screenshots are in [browser evidence](../assets/images).
- Verified Windows launch through START.cmd against an isolated database using the installed Python runtime and cached dependencies. The command launcher does not change execution policy.

## Presentation

The latest Day 1 PowerPoint remains the design reference. The Day 2 deck contains 50 editable slides and 50 speaker notes, numbered 051 through 100. Slides 071 to 079 place requirements, module planning, role permissions, system layers, the SQLite entity relationship diagram, AI pipelines and recruitment data flow before the product demonstration. The [full SQLite ERD](DATABASE_ERD.md) derives keys and cardinalities from the actual schema.

[PowerPoint](../presentation/output/Day_02_TalentMatch_AI.pptx) and [PDF](../presentation/output/Day_02_TalentMatch_AI.pdf). All slides were rendered and reviewed. The [contact sheet](../presentation/output/CONTACT_SHEET.jpg) covers all 50 slides. The PDF uses static poster frames and preserves the substantive diagrams and screenshots.

- Slide 051 embeds the 24-second HR Transformation film.
- Slide 080 embeds the 90-second TalentMatch AI product film.
- Both movies are Full HD H.264 with an original AAC score. Desktop PowerPoint autoplay and advancing video frames were observed on both slides. The AAC streams decoded with measurable signal, and the PowerPoint package requests sound. Speaker output and manual playback controls were not independently verified.
- Slide 057 embeds the 4-second silent loop. Nine GIFs appear on slides 059, 060, 061, 062, 063, 064, 066, 068 and 069. The [evidence manifest](EVIDENCE.md) gives their subjects and static alternatives.
- Office scenes are generated photographic illustrations with animated camera framing. Product material combines original browser recording frames with current synthetic evidence. The films do not claim measured productivity gains.

## Start on Windows

In Command Prompt, from the Day 2 folder, use START.cmd --install if dependencies are missing. Then run START.cmd --provision Administrator --email admin@example.test once and enter a local password. Run START.cmd, open http://127.0.0.1:3102, and stop with Ctrl+C from the launch terminal. For an existing Python runtime or an isolated database, set TALENT_PYTHON or TALENT_DB before starting. See [the walkthrough](USER_WALKTHROUGH.md).

## Remaining limitations

The prototype uses synthetic records. Scanned PDFs require separate transcription. Notifications remain simulated and policy evidence is curated. Workflows retain targeted editing and controlled transitions. The media workflow uses generated still photography and genuine browser frames, with no live-action footage. Human review remains necessary for all employment decisions.

[Private GitHub repository](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications)

## Release verification

The [verified implementation commit](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commit/15f58958095b8fc8d75d9b8a3127c5c70ed761bb) contains the application, presentation and evidence described above. Its three GitHub Actions workflows passed. [TalentMatch AI checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48219313543) [Application checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48219313477) [Presentation checks](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions/runs/48219313630).
