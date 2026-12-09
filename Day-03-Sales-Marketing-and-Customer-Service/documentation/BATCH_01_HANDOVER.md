# Day 03 Batch 01 handover

Customer360 AI is a local Sales, Marketing and Customer Service prototype with 15 documented modules. Four provide working inference. The remaining 11 show synthetic records, charts and interactive filters or simulation previews. The prototype uses FastAPI, Jinja, local fixtures and portable model weights. No transactional database, actual messaging, refunds or ticket changes are implemented.

## Verified outcomes

- The lead classifier scored the browser case at 99.1 percent synthetic conversion likelihood. On 120 held-out synthetic observations, it recorded 80.0 percent accuracy versus the 52.5 percent majority baseline, with ROC area 0.874. The score does not measure a real lead's likelihood.
- The pretrained sentiment classifier achieved 83.6 percent accuracy across 596 deduplicated UCI benchmark holdouts. The synthetic export complaint was classified negative at 30.3 percent positive probability. The review band is an application rule for uncertain scores.
- Local Qwen produced an editable webinar invitation. The output added an unapproved contact placeholder, demonstrating why the human review step matters. The captured prompt and complete response are in data/verified_demo.json.
- The chatbot cited CS-01 for the 30-calendar-day unopened-hardware policy. The actual cosine score was 0.87 for CS-01 and 0.36 for CS-05. The app validates citation identifiers, while a person verifies policy interpretation.
- Four automated tests passed with live inference enabled. Chromium loaded all 15 modules, ran the four AI forms and checked the 390-pixel layout. [Test results](TEST_RESULTS.txt) and [browser evidence](../data/verified_demo.json).

## Presentation and media

The [editable PowerPoint](../presentation/output/Day_03_Customer360_AI.pptx) has 50 slides and matching notes, numbered 101 through 150 in the Day 1 visual theme. The [PDF](../presentation/output/Day_03_Customer360_AI.pdf) uses still poster frames, and the [contact sheet](../presentation/output/CONTACT_SHEET.jpg) covers all slides.

Slides 121 through 126 reserve two editable layouts each for Salesforce Einstein, Jasper and Zendesk AI. Commercial-tool findings and evidence will be supplied by the owner.

Slide 101 contains a distinct 24-second unbranded industry intro. Slide 134 contains a 90-second product film with genuine interactive browser recordings. Both use distinct original instrumental scores. Illustrative business scenes use generated still photography with camera motion. The deck embeds each film with autoplay and manual controls.

## Handoff

Open http://127.0.0.1:3103/. See [startup instructions](../README.md), [module guide](MODULES.md) and [implemented architecture and proposed database](ARCHITECTURE.md). The [private repository](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications) contains the source, model weights, synthetic fixtures and release artifacts.

The PowerPoint package verification confirmed each film is embedded on the intended slide, with manual controls, autoplay and non-muted audio settings. Both H.264 films are 1920 by 1080 and both AAC scores decoded with measurable audio. Desktop PowerPoint playback itself was not exercised in this batch.
