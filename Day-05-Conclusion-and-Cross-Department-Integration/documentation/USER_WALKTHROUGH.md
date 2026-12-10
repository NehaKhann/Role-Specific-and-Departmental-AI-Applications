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

## Guided case

In Enterprise360 open existing **E360-004** for live evidence, or create a unique new case with product GLV-101, 100 units, MYR 12,000 order value, MYR 8,000 estimated cost, delivery on 18 December 2026, three people required and reference DEMO-C-001.

1. Select **LIVE**, save and **Collect and assess evidence**. The expected order is Sales, Supply Chain, Human Resources, Finance and Legal, then the decision. Open each observation to inspect its actual endpoint and response.
2. The recorded live run found 120 units, MYR 12 of Operations budget, unknown assigned staffing and pending contract review. The zero Operations headcount in the test database describes persisted aggregate records, not assigned shift coverage. Confirm case-specific staffing through a human if you have it.
3. Select **Summarise evidence**. The rules identify failed and unknown checks. Ollama selects a case-relevant action and cites stored evidence. If unavailable, the label reports **Deterministic**. The exact prompt and response are available in the [Ollama evidence](../evidence/final-verification/actual-ollama.json).
4. Record a human contract review with a fictional reviewer. The unresolved staffing and budget still block approval. A manager can reject the case and record the reason.
5. For a successful simulation, create a separate **FIXTURE** case. Use the baseline 120 stock, four staff and MYR 10,000. After contract review, approve and inspect the audit. The isolated live case E360-001 and offline fixture E360-003 have separate evidence.

Test alternate fixtures for 80 units, MYR 6,000 budget and missing staffing. Keep live and fixture evidence separate. If a service becomes unavailable, inspect the endpoint and error under **Evidence**, restart only the affected service, then reassess. If Ollama falls back, verify `ollama list`, port 11434 and the `E360_OLLAMA` setting in the hub process before retrying.
