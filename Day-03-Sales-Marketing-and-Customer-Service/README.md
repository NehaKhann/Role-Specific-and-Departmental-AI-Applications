# Customer360 AI

Customer360 AI is a local SQLite-backed customer relationship management application for sales, marketing and service. Its 15 workspaces share synthetic records. The four AI workflows score leads, classify feedback, draft marketing content and answer questions from approved support articles. Human reviewers record qualification, simulated campaign approval and service decisions.

## Run locally

Use Python 3.12 and the pinned dependencies in [requirements.txt](requirements.txt). From the departmental folder, run `START.cmd`. For an existing compatible Python environment, set `C360_PYTHON` before starting. Open http://127.0.0.1:3103/.

- Local Ollama provides `qwen2.5:3b` and `all-minilm`. Lead scoring and sentiment use the stored learned weights without Ollama.
- The application creates and seeds `runtime/customer360.sqlite3` on first use. Set `C360_DB` to select another file, `C360_PORT` for the local port and `C360_OLLAMA_URL` for the model service.
- Customer data is fictional. Campaign approval is simulated and sends no email. Specialist escalation adds a local record. This local demonstration has no sign-in and should stay on loopback.
- From the departmental folder run `python -m unittest discover -s tests -v`. Set `C360_LIVE=1` for the test that calls installed Ollama models. Browser evidence uses an isolated server and Chrome.

## Portfolio materials

- [Practical execution guide](../Practical-Execution-Guides/Customer360_AI_Practical_Execution_Guide.pdf) for the verified sales, marketing and service scenario.

- [Modules and walkthrough](documentation/MODULES.md), [architecture and API](documentation/ARCHITECTURE.md), [connected workflow evidence](assets/full-crm-evidence/verified-workflows.json)
- [PowerPoint](presentation/output/Day_03_Customer360_AI.pptx) and [PDF](presentation/output/Day_03_Customer360_AI.pdf)
- [Independent Apollo, HubSpot and Tidio evidence](documentation/commercial-ai-tools/README.md)
- [Earlier prototype development and original inference evidence](documentation/BATCH_02_HANDOVER.md)
- [Full application handover](../CUSTOMER360_FULL_APPLICATION_HANDOVER.md)
