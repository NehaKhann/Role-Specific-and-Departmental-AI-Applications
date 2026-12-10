# Enterprise360 AI · Cross-department decision management

Enterprise360 AI records a synthetic customer order, compares departmental evidence against five readiness gates, and persists a simulated management decision. It is a local FastAPI modular monolith with a native browser interface and SQLite.

## Windows setup

From this departmental folder, use Python 3.12. With an already provisioned compatible runtime, skip installation and substitute that interpreter for `.venv\Scripts\python.exe`.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn application.main:app --host 127.0.0.1 --port 3105
```

Open [the command centre](http://127.0.0.1:3105/) or [API documentation](http://127.0.0.1:3105/docs). Run from the Day 5 folder. A first startup creates the SQLite file under `runtime`. Set `E360_DB_PATH` before startup to use a different database. Use only fictional data. Keep the server on loopback. Press Ctrl+C in the server terminal to stop it.

## Departmental services

Fixture mode does not require services. For live assessment start each source in its own terminal from its departmental folder after installing its existing requirements.

| Department | Startup command | Checked endpoint |
| --- | --- | --- |
| SupplyChain IQ | `uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101` | GET /inventory |
| TalentMatch AI | `.\START.ps1` or run `uvicorn app:app --app-dir application --host 127.0.0.1 --port 3102` from its prepared environment | GET /api/integrations/workforce |
| Customer360 AI | `.\START.cmd` | GET /api/integrations/sales |
| FinGuard AI | `.\.venv\Scripts\python.exe start.py` | GET /api/records |
| Optional Ollama | `ollama list`, then `ollama serve` if stopped. Set `$env:E360_OLLAMA='1'` before starting Day 5. | POST /api/generate with installed qwen2.5:3b |

## Verification and deliverables

Install `requirements-test.txt` in the Day 5 environment for the automated tests. Run `python -m unittest discover -s tests -v`. With a fresh hub database and Chromium, run `node tests/browser.mjs "C:/Program Files/Google/Chrome/Application/chrome.exe" evidence-local`. This smoke test creates E360-001 in the running hub and expects a blank fixture namespace.

- [Final website verification](documentation/FINAL_WEBSITE_VERIFICATION.md)
- [Final presentation handover](documentation/FINAL_PRESENTATION_HANDOVER.md)
- [Phase 2 handover](documentation/PHASE_02_HANDOVER.md)
- [Walkthrough](documentation/USER_WALKTHROUGH.md)
- [Synthetic inputs and AI prompt](documentation/LIVE_DEMO_PROMPTS.md)
- [Implemented architecture, API and database](documentation/IMPLEMENTED_ARCHITECTURE.md)
- [Integration verification matrix](documentation/INTEGRATION_MATRIX.md)
- [Test report](documentation/TEST_REPORT.md)
- [Evidence manifest](documentation/EVIDENCE_MANIFEST.md)
- [Editable PowerPoint](presentation/output/Day_05_Enterprise360_AI.pptx) and [PDF](presentation/output/Day_05_Enterprise360_AI.pdf)

[Back to the portfolio](../README.md)
