# Day 4 final implementation handover

FinGuard AI was retested in an isolated copy of the existing application with a synthetic database on loopback ports 3104 and 8104. No website source code changed. The portfolio presentation remains 50 editable slides numbered 151–200.

## Deliverables

- [PowerPoint](../presentation/output/Day_04_FinGuard_AI.pptx) and [PDF](../presentation/output/Day_04_FinGuard_AI.pdf)
- [Evidence index](commercial-ai-tools/EVIDENCE_MANIFEST.md), [copy-ready demonstrations](LIVE_DEMO_PROMPTS.md) and [architecture diagrams](DAY_04_ARCHITECTURE.md)
- [Prophet notebook](../notebooks/FinGuard_AI_Financial_Forecasting.ipynb) and [PyOD notebook](../notebooks/FinGuard_AI_Financial_Anomaly_Detection.ipynb) with saved outputs
- [HTTP and live model evidence](TEST_EVIDENCE.json), [Chromium verification](BROWSER_EVIDENCE.json) and [browser captures](screenshots/)

## Verified integrated website workflows

- Three backend unit tests and JavaScript syntax check passed. The HTTP test exercised digital extraction, corrected fields, exact purchase-order match, duplicate and invalid invoice blocks, rejection, two-reviewer approval, exactly-once MYR 1,188 posting, expenses, budgets, contract finding escalation, compliance checks, anomaly review, audit writes and restart persistence.
- Chromium visited all twelve modules at desktop and 390-pixel widths. It uploaded and approved a digital invoice, saved an expense, uploaded a contract, changed the forecast horizon and verified policy retrieval and abstention. Screenshots were captured from this live run.
- After starting the installed Ollama service, the final integration run captured a cited contract observation, a cited P01 answer and expense categorisation. The first run before service startup returned the documented source-only or manual fallbacks.
- Windows Application Control blocked scanned-image OCR. Digital PDF extraction passed. The application uses synthetic reviewer labels and binds to loopback. It has no production identity layer or external payment integration.

## Independent evidence

| Tool | Demonstrated outcome |
|---|---|
| Nanonets Trail | Initial seven-line match at USD 32,160 and an incorrect PO-reference flag. The modified invoice showed USD 2,040 in discrepancies. A payment hold was recommended only. |
| GO Review | Neutral High risk with 11 clause findings, plus a separate buyer-perspective negotiation answer. The experiment record reports missing confidentiality separately. There was no signed agreement or legal approval. |
| Prophet | Synthetic holdout MAE RM 3,641.57 vs RM 31,902.47 and a documented three-month forecast. The 30% decline was hypothetical and a Python rule printed the warning. |
| PyOD | Fresh hybrid recall improved from 50% to 90% with five false alarms in each model configuration and one remaining miss. The hybrid was tuned on the original dataset. |
| Dify | Four policy-grounded assessments matched the supplied scenarios. Some relevant IDs were omitted. The final workflow canvas, DSL, provider execution metadata, and original indexed-file export were unavailable. |

The standalone experiments were reviewed against the supplied captures, notebook outputs and exports. They were not rerun in third-party accounts in this batch. FinGuard neither calls these tools nor enforces any real payment or statutory determination.

## Presentation quality checks

Desktop PowerPoint exported all 50 pages. Inspected every slide from the PDF renders and reviewed the new tool results, cropped citations and architecture details at full size. Verified folios, populated speaker notes, exact editable prompts and preservation of original media files. The archived captures retain readable full-resolution evidence for fields that are small on the slides.

## Startup on Windows

From the Day 4 folder in PowerShell, using Python 3.12 and the already installed Ollama server with Qwen 2.5 3B:

```powershell
python -m venv .venv
& ./.venv/Scripts/python.exe -m pip install -r requirements.txt
& ./.venv/Scripts/python.exe start.py
```

The browser uses [3104](http://127.0.0.1:3104/) and the API uses [8104](http://127.0.0.1:8104/docs). The startup script starts only FinGuard. Run `ollama serve` separately if the installed service is down. For an isolated demonstration, set `$env:FG_DATABASE` to a fresh absolute path before startup. A prepared environment can run `python start.py` directly.
