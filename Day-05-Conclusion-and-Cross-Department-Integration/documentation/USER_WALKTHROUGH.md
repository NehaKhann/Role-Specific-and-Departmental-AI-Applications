# Enterprise360 AI user walkthrough

## URLs and local startup

Open separate PowerShell terminals from the canonical portfolio folder. Run the next commands from the indicated departmental roots. Use each project’s existing dependency instructions if its environment has yet to be prepared.

| Website | Folder | PowerShell command |
| --- | --- | --- |
| [SupplyChain IQ](http://127.0.0.1:3100/) | Day 1 | API terminal: `$env:OMP_NUM_THREADS='2'; uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101`. Web terminal: `npm.cmd --prefix application/frontend start`. |
| [TalentMatch AI](http://127.0.0.1:3102/login) | Day 2 | `& .\.venv\Scripts\python.exe -m uvicorn app:app --app-dir application --host 127.0.0.1 --port 3102`. For a separate synthetic database, set `$env:TALENT_DB` before startup. |
| [Customer360 AI](http://127.0.0.1:3103/) | Day 3 | `.\START.cmd` or `& .\.venv\Scripts\python.exe -m uvicorn app:app --app-dir application --host 127.0.0.1 --port 3103`. |
| [FinGuard AI](http://127.0.0.1:3104/) | Day 4 | `& .\.venv\Scripts\python.exe start.py`. This starts the API on 8104 and the frontend on 3104. |
| [Enterprise360 AI](http://127.0.0.1:3105/) | Day 5 | `$env:E360_OLLAMA='1'; & .\.venv\Scripts\python.exe -m uvicorn application.main:app --host 127.0.0.1 --port 3105`. Keep the same `E360_DB_PATH` to reopen an existing walkthrough. |

In an Ollama terminal, check `ollama list` and run `ollama serve` if stopped. Enterprise360 uses `qwen2.5:3b` when enabled. Day 2 and Day 3 also use the locally installed `all-minilm` embedding model for their relevant features. If a port responds, reuse the service. If it is occupied by another app, identify that app before changing any process.

## Guided business workflows

Use the [business user guide](ENTERPRISE360_USER_GUIDE.md) for the new Home, Business Scenarios, Workflow Tracker, Approvals and Audit History views.
