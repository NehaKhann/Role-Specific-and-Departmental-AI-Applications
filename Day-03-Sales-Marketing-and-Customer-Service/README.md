# Customer360 AI

Day 03 of the [departmental AI portfolio](../README.md) covers Sales, Marketing and Customer Service. Customer360 AI is a local interactive prototype across 15 modules. Its four working AI workflows are local content generation, pretrained sentiment classification, explainable lead scoring, and a support chatbot with semantic retrieval and citations.

- [Module guide](documentation/MODULES.md) and [architecture](documentation/ARCHITECTURE.md)
- [Presentation](presentation/output/Day_03_Customer360_AI.pptx), [PDF](presentation/output/Day_03_Customer360_AI.pdf), [contact sheet](presentation/output/CONTACT_SHEET.jpg) and [speaker notes](presentation/SPEAKER_NOTES.md)
- [Prototype screenshots and film artwork](assets/images), [embedded film sources](assets/videos) and [captured outputs](data/verified_demo.json)
- [Independent Apollo, HubSpot and Tidio evidence](documentation/commercial-ai-tools/README.md)
- [Batch 01 handover](documentation/BATCH_01_HANDOVER.md)

## Run locally

Use Python 3.12 with the pinned packages in requirements.txt. From this folder in Command Prompt:

~~~cmd
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
START.cmd
~~~

Open http://127.0.0.1:3103/. Override C360_PORT or C360_PYTHON to reuse another local runtime. Qwen 2.5 3B and all-minilm must be available in local Ollama for the two live AI workflows. The stored classification weights run locally without Ollama. No account is required because the server is a loopback-only prototype using fictional business records.

Run `python -m unittest discover -s tests -v`. Set C360_LIVE=1 for the two live Ollama checks. The browser capture script uses an isolated local server, a local Chromium executable and Playwright from an installed runtime. It writes screenshots and verified responses. Recordings and runtime caches stay outside Git.

For local capture, set C360_URL, C360_CHROMIUM and the installed Playwright module path. Run tests/browser.cjs to refresh the high-resolution screenshots and genuine browser recording frames. The presentation source uses the generated evidence, local PowerPoint tools and an installed ffmpeg with H.264 and AAC support. Set TALENT_FFMPEG to that ffmpeg path when running presentation/source/media.py opening product. Run presentation/source/build.py, then apply `presentation/source/commercial_tools.py input.pptx documentation/commercial-ai-tools output.pptx` to the generated deck before running export-previews.cjs and quality.py to verify the deck and produce the PDF.

- [Batch 02 handover](documentation/BATCH_02_HANDOVER.md) and [complete executed AI examples](data/batch02_evidence.json).
