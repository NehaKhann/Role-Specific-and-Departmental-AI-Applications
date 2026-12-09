# Day 02 Batch 02 evidence

## Browser and model tests

The isolated Chromium workflow covered the 15 application modules, uploading a synthetic PDF, generating a genuine Qwen draft, retrieving semantic evidence, recording a human review, creating an onboarding record and retrieving a cited policy answer. The script checked horizontal page fit at 390 pixels. View the 15 [module screenshots](../assets/images) and the additional local draft capture.

The four isolated Python tests passed with TALENT_LIVE_TEST=1. They exercised role restrictions, request tokens, editable draft vacancies, work-detail edits, duplicate and invalid transitions, persistence, live embedding and generation, policy citations and unsupported-question abstention. The stored workload evaluation compares 1.75 baseline mean absolute error with 0.77 from the trend model across four chronological synthetic holdouts. The next estimate is 61.125 people.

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

The office scenes use generated photographs of a fictional person with animated camera framing. The product views use actual Chromium captures and recording frames, including page movement and recorded workflow states. The films have a locally synthesized original score with cues at scene cuts. The images, recordings and score do not represent measured productivity gains or live-action footage.

[Film generation source](../presentation/source/media.py) uses Pillow, NumPy and a local ffmpeg that supports H.264 and AAC. [Deck generation source](../presentation/source/build.py) uses python-pptx. [PDF and QA source](../presentation/source/quality.py) exports static poster alternatives and validates package structure.
