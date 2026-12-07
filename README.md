# SupplyChain IQ

**Industrial Intelligence / Day 01**

AI-powered supply chain intelligence platform integrating predictive machine learning, mathematical optimisation, workflow automation and local generative AI.

SupplyChain IQ explores how a planner can act on demand, stock and operational signals before a disruption becomes a missed delivery. It is the Day 1 flagship for *Role-Specific & Departmental AI Applications*.

## Status

The editable 50-slide reference deck and panel runbook are available. Application, integrations and live demos are planned. The deck uses synthetic worked examples and reports no measured business improvement.

## Planned capabilities

| Area | Modules |
|---|---|
| Planning | Executive dashboard, demand forecasting, inventory intelligence |
| Execution | Reorder recommendations and approval automation, warehouse intelligence, delivery route optimisation |
| Monitoring | Predictive maintenance, supplier performance, logistics visibility |
| Assistance | AI operations assistant |

The proposed local stack uses Next.js, React, TypeScript, Tailwind CSS and Recharts, with REST to FastAPI and SQLite. pandas and NumPy prepare data, scikit-learn estimates demand and equipment risk, OR-Tools plans routes, n8n coordinates review, and a provider interface supports Ollama or an optional cloud LLM.

## Generate the presentation

Use Node.js 22 and npm. With the declared dependencies already available locally, run:

```text
npm run generate
npm test
```

For a fresh setup, run `npm ci` when network access is approved. Deck generation and validation work offline after setup. With Artifact Tool and Python with ReportLab available locally, optionally run `node presentation/source/export-previews.cjs` and `python presentation/source/export-handout.py`. The handout preserves the rendered slide appearance as a raster PDF. Python 3.12 is planned for the backend. Application setup will be documented when implemented.

| Location | Contents |
|---|---|
| presentation/source | Slide content, layout builder and structural validation |
| presentation/output | Editable PowerPoint and PDF if rendered |
| presentation/notes | Markdown speaker notes |
| presentation/previews | Local slide renders when supported |
| documentation | Requirements, architecture, references, decisions and QA |
| application, demos, assets | Reserved for future work |

## Evaluation and governance

Use synthetic data, chronological forecast tests, a moving-average baseline, independent route feasibility checks and human review for procurement. The assistant must cite scoped records and explicitly indicate missing data. Test invalid inputs, retries, stale decisions, permissions and persistence before a live demo.

## Application screenshots

Pending verified application screens.

## Demonstration videos

Pending implementation, rehearsal and approval to share.

## Project documentation

- [Strategy](documentation/PROJECT_STRATEGY.md) and [checklist](documentation/PROJECT_CHECKLIST.md)
- [Requirements](documentation/APPLICATION_REQUIREMENTS.md) and [architecture](documentation/TECHNICAL_ARCHITECTURE.md)
- [Panel sequence](documentation/PRESENTATION_SEQUENCE.md) and [presenter notes](presentation/notes/PRESENTER_NOTES.md)
- [Visual manifest](documentation/VISUAL_ASSET_MANIFEST.md), [QA](documentation/QUALITY_ASSURANCE.md) and [references](documentation/REFERENCES.md)

## Licence and author

No project licence has been granted. MIT is proposed for first-party code subject to author approval. Check third-party model and media terms before redistribution. Author credit can be added when supplied.
