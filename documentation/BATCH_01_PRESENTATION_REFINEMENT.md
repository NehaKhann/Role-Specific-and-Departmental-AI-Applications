# Batch 01.5 presentation refinement

## Summary

The 50-slide editable PowerPoint now progresses through operational theory, independent tool practice and the custom SupplyChain IQ implementation. Editable illustrated handoffs, process timelines, a native forecast chart, formulas, architecture lanes, two industrial images and actual screenshots replace the prior largely repetitive exhibit pattern.

- [Slide-by-slide changes](BATCH_01_PRESENTATION_SLIDE_CHANGES.md) lists all 50 slides.
- [Topic coverage matrix](DAY_01_TOPIC_COVERAGE_MATRIX.md) maps the original requirements, including limitations and commercial examples.
- [Application feature mapping](SLIDE_APPLICATION_FEATURE_MAPPING.md) identifies actual captures on slides 18, 20, 23, 24, 29, 30, 31, 35, 45 and 47.
- [Batch 02 integration map](BATCH_02_TOOL_INTEGRATION_MAP.md) records target slides and the independent evidence required for n8n, Ollama, OR-Tools and scikit-learn.

## Results shown

- Forecasting. Four chronological 12-day origins. Historical average MAE 6.61 units and ML MAE 9.16. Current 12-day estimates are 210 and 214.90 units.
- Glove policy. 120 on hand, 17.5 daily units, eight-day lead time, 60-unit buffer, 200-unit trigger, 270-unit target, 150-unit draft and 6.86 days of coverage. At 220 units there is no draft. Baseline demand drives the rule.
- Routing. Exact enumeration found 29 synthetic km and 73 minutes, versus 30 km and 75 minutes. Windows Code Integrity blocked native OR-Tools.
- Maintenance. 45 days training and 25 holdout days per asset. Seven deliberately injected anomalies detected across 75 holdout readings and six false alerts. The asset-level exhibit includes precision and recall.
- Automation and assistant. Screens show an actual simulated approval and an offline factual response. The n8n event preview and Ollama adapter are present. Independent workflows, n8n delivery and live model output await evidence.

## Architecture

Slide 39 depicts same-origin Next.js/React, FastAPI, SQLite and the local services. Slides 40–44 show deterministic ingestion and revisions, the edit-to-approval API, forecasting and maintenance pipelines, the fallback routing boundary, scoped facts and the pending Ollama branch. Role authentication and n8n delivery remain future deployment or integration work.

## Original image provenance

Built-in image generation produced `presentation/evidence/warehouse-editorial.png` for slide 1, prompted as a portrait editorial warehouse aisle photograph with copper pallet racks, orderly ivory cartons and graphite ceiling. It produced `presentation/evidence/conveyor-editorial.png` for slide 32, prompted as a close-up of warehouse conveyor rollers and a guarded motor with restrained copper and graphite tones. These are illustrative scenes. All ten software exhibits came from local Chromium captures of the application.

## Rebuild and review

With the locked deck dependencies installed, run `npm run generate` and `npm test`. The capture generator uses a fresh disposable synthetic database and local Chromium; the retained PNGs and JSON support deck regeneration without starting the app. The PDF is a rendered raster handout. Desktop PowerPoint rendering and the independent tool runs remain unverified. See [quality assurance](QUALITY_ASSURANCE.md) for executed checks. Batch 02 awaits the consolidated prompt and evidence.
