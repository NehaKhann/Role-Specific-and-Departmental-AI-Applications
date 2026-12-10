# Day 5 final presentation handover

The redesigned Enterprise360 AI presentation uses the portfolio’s graphite, ivory, copper and accent-green theme. It includes 50 editable PowerPoint slides, numbered 201–250, and an equivalent 50-page PowerPoint-exported PDF. The audience dividers remain on 207 and 218. Native shapes and connectors carry the diagrams, swimlanes, comparison graphics and data relationships. Website images are genuine browser captures and remain raster images.

- [Final PowerPoint](../presentation/output/Day_05_Enterprise360_AI.pptx)
- [Matching PDF](../presentation/output/Day_05_Enterprise360_AI.pdf)
- [Speaker notes](SPEAKER_NOTES.md)
- [Diagram-to-slide mapping](DIAGRAM_MAPPING.md)
- [Selectable demo inputs and model prompt](LIVE_DEMO_PROMPTS.md)
- [Final slide-by-slide QA](SLIDE_QUALITY_REVIEW.md)
- [Actual website and integration verification](FINAL_WEBSITE_VERIFICATION.md)

## Evidence distinctions

All five websites returned HTTP 200. All four departmental business-data adapters returned synthetic facts over real HTTP. Canonical E360-004 remained blocked with staffing unknown and MYR 12 available against an MYR 8,000 cost. Canonical E360-001 is the separately approved fixture. The isolated approval screenshot on slide 243 shows E360-003 and is identified as such. Qwen 2.5 3B returned a cited allowed action. The rules and human reviewers retain decision authority.

Ten Enterprise360 tests passed. TalentMatch had four passes and one optional model test skipped. Customer360 had three passes and one optional model test skipped. Chrome and restart verification were completed. This presentation work reused those results and captured two canonical case views without changing records. Application code and the other four presentations were preserved.

## Reproduce the presentation

The native PowerPoint generator and editable text source are under `presentation/source`. The baseline is the immediately preceding Day 5 deck available in repository history at commit `477c996`. Run the generator with the Day 5 directory, a scratch output directory and the baseline PPTX. It uses python-pptx and Pillow and reads the original departmental evidence. Export the reviewed PowerPoint from desktop PowerPoint for the PDF.
