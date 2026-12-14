# FinGuard AI

Day 04 of the departmental AI portfolio covers invoice processing, contract review, financial forecasting and compliance monitoring. The Financial Intelligence Terminal is a local full-stack application using fictional Malaysian ringgit (MYR) records. It does not send emails or execute payments.

- [Practical execution guide](../Practical-Execution-Guides/FinGuard_AI_Practical_Execution_Guide.pdf) and [synthetic sample uploads](../Practical-Execution-Guides/FinGuard-Sample-Inputs/README.md)
- [Walkthrough, metrics and workflow](documentation/USER_WALKTHROUGH.md)
- [Architecture, evaluation and source references](documentation/ARCHITECTURE.md)
- [Batch 01 handover](documentation/BATCH_01_HANDOVER.md)
- [HTTP workflow and AI evidence](documentation/TEST_EVIDENCE.json) and [browser verification](documentation/BROWSER_EVIDENCE.json)
- [Editable PowerPoint](presentation/output/Day_04_FinGuard_AI.pptx) and [PDF](presentation/output/Day_04_FinGuard_AI.pdf)

- [Prophet forecasting notebook](notebooks/FinGuard_AI_Financial_Forecasting.ipynb) | [Open in Colab (private GitHub access required)](https://colab.research.google.com/github/NehaKhann/Role-Specific-and-Departmental-AI-Applications/blob/main/Day-04-Finance-Legal-and-Compliance/notebooks/FinGuard_AI_Financial_Forecasting.ipynb) | [Experiment and manual upload instructions](documentation/commercial-ai-tools/03-prophet/README.md)

- [Final implementation handover](documentation/FINAL_HANDOVER.md)
- [Evidence manifest](documentation/commercial-ai-tools/EVIDENCE_MANIFEST.md) and [copy-ready live prompts](documentation/LIVE_DEMO_PROMPTS.md)
- [PyOD notebook with saved outputs](notebooks/FinGuard_AI_Financial_Anomaly_Detection.ipynb)
- [Implemented architecture, ERD and decision diagrams](documentation/DAY_04_ARCHITECTURE.md)

## Windows startup

Run from the Day 04 folder in PowerShell. Use Python 3.12 and an Ollama instance with the Qwen 2.5 3B model already available. Setup installs the explicitly pinned local dependency set from your configured package index when you choose to run it.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe start.py
```

Open [the website](http://127.0.0.1:3104/) or [FastAPI documentation](http://127.0.0.1:8104/docs). Stop both services with Ctrl+C. The script checks both ports before launching. It does not install or launch Ollama. When reusing a prepared Python environment, run `python start.py` directly.

The first launch creates `runtime/finguard.sqlite3` and seeds the three departments, supplier records, purchase orders, policies, budgets, monthly history and transactions. Set `FG_DATABASE` to an absolute alternate path for a separate demo. Existing data is preserved on restart. Upload the documents in [samples](samples) to populate the invoice and contract workspaces.

FinGuard uses Windows OCR when the native runtime is available. On this workstation Application Control blocks that binding, so FinGuard falls back to the offline Tesseract.js English engine. With Node.js installed, provision the pinned runtime once from this folder using `npm.cmd ci --prefix ocr-runtime --ignore-scripts`. Both the engine and language data load from local packages during extraction. Image-only PDFs still need separately exported PNG or JPEG pages. Review extracted values before approving any synthetic invoice.

## Verification commands

```powershell
python -m unittest discover -s tests -p 'test_*.py'
python tests/integration.py
node tests/browser.cjs
```

The integration script starts an isolated API on port 8114, uses a temporary SQLite file, writes the captured results into the documentation folder and restarts that isolated service to verify persistence. The Playwright script expects the website and API on 3104 and 8104. It writes synthetic walkthrough records to whichever database that local instance is using, so give the services a fresh `FG_DATABASE` when repeating the browser walkthrough. Install Playwright separately if it is unavailable. Use `FG_CHROMIUM` to select an installed Chromium or Edge executable.

Regenerate the synthetic samples with `python generate_samples.py` using Pillow and ReportLab. Rebuild the slide source with `python presentation/build.py` using python-pptx and Pillow, then export to PDF in PowerPoint. The generator reads the saved test evidence and captured browser screenshots.

### Cinematic introduction

Play the [FinGuard AI cinematic introduction](presentation/videos/FinGuard_AI_Cinematic_Introduction.mp4) separately after slide 151. The MP4 runs for 55.5 seconds at 1280 × 720. Chrome confirmed video playback and audio decoding.
