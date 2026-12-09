# Evidence and reproduction

- [Browser captures](../assets/images) cover all 15 modules and the local drafting evidence. The [synthetic PDF résumé](../assets/images/synthetic-resume.pdf) was uploaded during the browser scenario.
- [Embedded films](../assets/videos) include an illustrated 24-second opener and a 50-second product narrative with actual browser recordings. Illustrated HR scenes are illustrative. The [GIFs](../assets/gifs) accompany the résumé pipeline and onboarding slides.
- [Workforce evaluation data](../assets/charts/workforce.json) contains the values plotted in the native PowerPoint charts.
- [Browser workflow](../tests/browser-evidence.cjs) and [recording script](../tests/record-evidence.cjs) use an isolated server and Playwright. Do not use the default database for capture or testing.
- [Deck source](../presentation/source/build.py) builds the editable deck with python-pptx. [Media source](../presentation/source/media.py) uses Pillow and a local ffmpeg with H.264 support. [Slide renderer](../presentation/source/export-previews.cjs) uses an installed Artifact Tool runtime. [QA and PDF export](../presentation/source/quality.py) uses Pillow and ReportLab to build the static PDF and contact sheet from those renders.

Run the API suite with python -m unittest discover -s tests -v. Set TALENT_LIVE_TEST=1 only on a machine with the local Ollama models available. CI skips the opt-in live test when models are unavailable.
