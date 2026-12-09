# Quality assurance

## Automated checks

Run npm run generate followed by npm test from the repository root. The validator opens the PPTX ZIP with CRC verification, checks the 16:9 slide size, verifies slide count, order, exact source titles, numbering, shape bounds, native editability and all 50 note sections. It confirms the native chart and embedded workbook, synthetic captions, module and tool coverage, 50 matching Markdown note headings and manifest rows, and 18 unique selected slides in a continuous 30-minute schedule.

The deck was built with the installed Node 24.17.0, PptxGenJS 4.0.1 and JSZip 3.10.1. The CI configuration targets Node 22. GitHub-hosted execution is pending. No package installation or model download was needed for the local run.

## Visual inspection

Artifact Tool rendered 50 slide PNGs at 1280 × 720. A visual pass covered all slides using contact sheets, including title wraps, exhibit labels, chart rendering and footer numbering. The system architecture connector was corrected to route integrations through the API, and slide 39 was rendered again and inspected at full size. The Microsoft PowerPoint automation interface was unavailable in the execution session, so desktop PowerPoint rendering remains unverified.

A raster PDF handout was generated from the rendered slide PNGs after the direct PDF exporter reported a missing Helvetica mapping. PDFium rendered all 50 PDF pages and verified a pixel-for-pixel match to their source previews. Selectable text and editability are available in the PowerPoint and Markdown source artifacts.

## Technical and content verification

The seven operational topics, ten modules and four supporting tools are represented. Official references support the stated product capabilities. The chart compares hand-authored synthetic values on four common origins, with arithmetic MAE of 10 and 8 units. The route example compares worked distances of 30 and 29 km. Neither example reports executed model or solver results. The glove draft uses a 12-day forecast, eight-day lead time, 60-unit buffer and 270-unit target, giving a 150-unit draft at 120 on hand. Application behaviour and live demos require later validation.

## Repository and security

Track editable PowerPoint, package lock, source, notes and documentation. Track the current PDF handout alongside the editable PowerPoint. Keep generated preview images, large videos, review ZIPs and generated caches out of Git. Ignore real environment files, credential and key files, local databases, dependencies, IDE artefacts and model weights. The environment template contains local defaults and empty credential placeholders.

## Batch 01 review

Re-ran the deck validator and confirmed the 50 slide previews. Reviewed the operating decision sequence from signal through business rules and human review, checked historical cutoff descriptions and measured-versus-illustrative labels, and retained the editable initial deck. The cached visual review covered title wraps, density, hierarchy and overlap. A prior correction aligns the architecture diagram with the API-owned integration design. The 30-minute sequence remains a rehearsal plan. Use the handover for separately measured synthetic application results, which differ from the deck's hand-authored forecast figures.

## Batch 01.5 verification

- Rebuilt and ran the deck validator. It checked titles and numbering, categories, 50 notes with panel cues, shape bounds, native chart workbook, ten screenshot objects, cited synthetic quantities, module and tool names, and the continuous 18-slide 30-minute sequence.
- Captured all ten software views with Chromium from the existing local application and a disposable database. No website rebuild was required. Retrieved the retained forecast, route, stock and maintenance values from the API. Verified references against official product descriptions.
- Rendered all 50 slides to PNG. Inspected each slide individually and the full contact sheet. Reviewed the forecast chart, crop boundaries, coverage callouts, photo compositions, architecture paths, and titles and footer labels. Fixed the governance identity wording, compute pipeline composition and screenshot crops, then re-rendered and inspected the final slides.
- Rendered all 50 handout pages with PDFium and matched each page pixel for pixel to its slide PNG. The PDF is a raster export. PowerPoint desktop rendering remains unverified. PNG captures and original imagery are raster while the surrounding deck text, chart data and diagrams remain editable.
- The native solver remains blocked and no independent tool run was performed. The reviewed outputs identify the exact enumeration route, simulated approval and offline assistant facts by provenance.

## Day 01 interim deck

The interim source rebuilt without changing the application. Structural validation passed the 50-slide five-part sequence, 50 note and manifest sections, editable chart and diagrams, ten actual app captures, and five selected slides in a continuous five-minute plan. Reviewed all 50 thumbnails in rendered contact sheets. Checked dedicated standalone evidence, pending tool labels and application screen crops. Adjusted cover spacing after review. The handout was rasterised from the actual slides and matched all 50 PNG renders. Desktop PowerPoint rendering remains unverified.

n8n evidence derives from the actual workflow export and isolated tests. The verified Ollama output is the saved loopback response. No dedicated standalone screenshot files were available for incorporation. The revised n8n live approval and rejection results remain pending. No independent native OR-Tools or scikit-learn results were added.

## Fixed master update

The master update preserved 50 slides and the exact part ranges, with four standalone n8n and three Ollama slides. The authoring check retains ten distinct actual app screenshots, with dashboard and workflow views reused on slides 35 and 47. The PowerShell Ollama response was verified for counts, quantities and urgent IDs. Deck, notes, caption provenance and timing checks passed. Dedicated standalone editor and inference screenshot files were unavailable; the deck uses editable exhibits from the exported workflow and saved API response. Revised live n8n branch results are still pending.

## Supporting tools milestone

The milestone records the verified Colab routing evidence, website fleet simulation, scoped live Ollama inference, and remaining authenticated n8n verification. [Milestone record](SUPPORTING_TOOLS_MILESTONE.md).
