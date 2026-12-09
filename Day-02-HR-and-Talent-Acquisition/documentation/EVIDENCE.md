# Day 02 Batch 02 evidence

## Browser and model tests

The isolated Chromium workflow covered the 15 application modules, uploading a synthetic PDF, generating a genuine Qwen draft, retrieving semantic evidence, recording a human review, creating an onboarding record and retrieving a cited policy answer. The script checked horizontal page fit at 390 pixels. View the 15 [module screenshots](../assets/images) and the additional local draft capture.

The five isolated Python tests passed with TALENT_LIVE_TEST=1. They exercised role restrictions, request tokens, editable draft vacancies, work-detail edits, duplicate and invalid transitions, persistence, live embedding and generation, policy citations and unsupported-question abstention. The stored workload evaluation compares 1.50 baseline mean absolute error with 1.05 from the trend model across four chronological synthetic holdouts. The next estimate is 53.26 people.

## Media inventory

| Slide | Media | Static reading |
|---|---|---|
| 051 | HR Transformation, 24 seconds, Full HD H.264 with original AAC score | An illustrated HR office and editable opening message |
| 057 | Silent 4-second office loop | The same poster and editable workflow |
| 059 | Resume pipeline GIF | Editable extraction pipeline |
| 060 | Embedding comparison GIF | Editable similarity flow |
| 061 | Local generation GIF | Editable drafting workflow |
| 062 | Policy retrieval GIF | Editable retrieval and citation steps |
| 063 | Workforce holdout GIF | Editable chart and error summary |
| 064 | Recruitment stages GIF | Editable automation workflow |
| 066 | Human review GIF | Genuine skills evidence capture |
| 068 | Onboarding flow GIF | Genuine task and reminder capture |
| 069 | Skills-gap GIF | Genuine training evidence capture |
| 080 | Product advertisement, 90 seconds, Full HD H.264 with original AAC score | An illustrated office and editable product summary |

The industry introduction uses unbranded illustrated documentary scenes. The product film uses a different fictional HR manager and genuine site screencast footage. The product views use actual Chromium screencast frames recorded during inputs, navigations and workflow decisions. The films have a locally synthesized original score with cues at scene cuts. The images, recordings and score do not represent measured productivity gains or live-action footage.

[Film generation source](../presentation/source/media.py) uses Pillow, NumPy and a local ffmpeg that supports H.264 and AAC. [Deck generation source](../presentation/source/build.py) uses python-pptx. [PDF and QA source](../presentation/source/quality.py) exports static poster alternatives and validates package structure.

## Final targeted presentation refinement

The enriched data was loaded into an isolated copy and the complete workflow was replayed in Chromium. [Browser evidence](../assets/charts/final-browser-evidence.json) includes the local job draft, direct extracted passages, advisory cosine scores and the cited Qwen policy answer. [Verified stored records](../assets/charts/final-workflow-records.json) trace staffing plan 8, vacancy 14, application 49, completed interview 34, accepted offer 21 and employee 53. The case created three onboarding tasks with one completed. The sanitized HTTP checks recorded 200 for health, 403 for an applicant requesting the employees view and 409 for a duplicate offer. The [fresh forecast capture](../assets/charts/workforce.json) uses the enriched 24-month series. Baseline mean absolute error was 1.50 people, trend error 1.05, and the next-month estimate 53.26 people. These are synthetic demonstration results.

The 24-second industry introduction uses three separate illustrative documentary scenes, no product branding or website views, and an original ambient score. The 90-second product advertisement combines a distinct illustrated HR-manager story with actual Chromium screencast frames recorded during inputs, navigations and workflow decisions, and a separately arranged rhythmic score. The same product illustration appears only in the product story and the retained ambient presentation loop.

To reproduce, provision synthetic administrator, applicant, recruiter and hiring manager accounts in a fresh isolated database, install the rich demonstration seed, and set TALENT_EVIDENCE_URL to that isolated server. Run [final browser capture](../tests/final-presentation-evidence.cjs) and [record validation](../tests/verify-presentation-evidence.py) with the corresponding isolated TALENT_DB. The capture reads a local-only password file that is excluded from Git. The recorded frames are intermediate files. The final MP4s and reusable capture and build sources are tracked.
