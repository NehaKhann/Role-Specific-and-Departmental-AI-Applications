# Day 02 Batch 02 final handover

TalentMatch AI retains the local FastAPI, Jinja, SQLite and Ollama architecture. Batch 02 adds editable vacancy drafts and active employee work details, workflow guidance, and a visual comparison of historical forecast errors. Changes remain subject to server-side role checks and audit logging. The 15-module browser walkthrough uses synthetic records, and consequential hiring decisions stay with a human reviewer.

## Verification

- All five isolated Python tests passed with TALENT_LIVE_TEST=1. Coverage includes server roles, invalid credentials, form tokens, edit restrictions, duplicate operations, onboarding persistence, local Qwen generation, 384-dimensional embeddings, policy citations and abstention. The final enriched staffing evaluation returned 1.50 baseline mean absolute error versus 1.05 for the trend model. The next synthetic estimate was 53.26 people.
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

## Final presentation refinement and release evidence

Slide 051 is a 24-second unbranded industry introduction, with generic documentary illustrations and a separate original ambient score. Slide 080 is a 90-second TalentMatch AI product advertisement, with genuine interactive Chromium screencast footage, a different visual story and its own original score. [Final media and verification manifest](EVIDENCE.md).

The updated slides use the enriched dataset and a separately isolated linked workflow. The browser case stored staffing requirement 8, vacancy 14, application 49, completed interview 34, accepted offer 21 and employee 53. Three dated onboarding tasks were created and one was completed. [Browser outputs](../assets/charts/final-browser-evidence.json) [Linked database records and HTTP results](../assets/charts/final-workflow-records.json).

Slides 059 to 069 include actual extraction, cosine similarities, draft text and policy citations. The staffing chart uses 24 stored months and four holdouts. Slide 096 shows the connected recruitment case. Slide 097 summarizes the six verified technologies and software checks. Slide 100 closes with the four mandatory applications. Five automated tests passed with live inference enabled. The PDF and contact sheet contain all 50 slides in the Day 1 master style. This update changes presentation and reusable evidence files only.

Desktop PowerPoint advanced through the distinct films on slides 051 and 080. The product film replayed through the manual media control bar. The final package was checked against both specific embedded video files. Both AAC tracks decoded with measurable audio. Physical speaker output was not independently monitored.
