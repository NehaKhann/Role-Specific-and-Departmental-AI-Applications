# Day 01 final release

Presentation-ready for offline review. The separately generated Google Flow cinematic introduction is pending at `presentation/videos/SupplyChain_IQ_Cinematic_Introduction.mp4`. Play it separately at slide 001 when available.

- [Editable PowerPoint](../presentation/output/Day_01_SupplyChain_IQ.pptx)
- [Offline PDF](../presentation/output/Day_01_SupplyChain_IQ.pdf)
- [Copy-ready prompts and inputs](LIVE_DEMO_PROMPTS.md)
- [Presenter notes](../presentation/notes/PRESENTER_NOTES.md)
- [Application walkthrough](USER_WALKTHROUGH.md)
- [Standalone evidence index](../demos/README.md)

## Release checks

The release preserves the 50-slide industrial theme and series numbering 001–050. PowerPoint exported all 50 pages. Every page was rendered for layout review. The PowerPoint package retains the original media and contains notes for 50 slides. Slide 024 adds copyable approval inputs, 027 adds the exact prompt prefix, 029 and 033 call out structured test inputs, 037 clarifies the n8n boundary, 038 shows implemented SQLite relationships, and 046 adds the website question.

The n8n workflow verifier passed baseline and changed demand, stock-risk branches, invalid inputs, fallback and simulated decisions. The routing verifier reconciled saved notebook distances, capacity, all six visits and four recovery options. The forecasting and maintenance values come from their saved Colab runs. The standalone and website Ollama evidence is retained as recorded. This release checks existing evidence and does not rerun model training or require the website.

| Topic | Key reference slides | Evidence boundary |
| --- | --- | --- |
| Demand forecasting | 012–013, 032, 040 | Colab uses a standalone Random Forest. The website compares its own baseline and gradient-boosted results on separate data. |
| Inventory control automation | 014–015, 021–027, 040–041 | Standalone 435-unit approval and separate website 150-unit glove example. Website feed is read-only. Live n8n consumption and writeback are future work. |
| Route optimisation | 017, 028–030, 044 | Saved native OR-Tools Colab evidence, with the small-fixture exact fallback on the Windows website. Straight-line distances are synthetic. |
| Predictive maintenance | 019, 033, 045 | Standalone held-out injection test differs from website simulations. An alert calls for an inspection. |

## Optional local application

From the Day 1 folder on a configured installation, use two PowerShell terminals. To start with a new synthetic fixture, set an unused demo database path in the API terminal. Keep the existing database available separately.

```powershell
# API terminal
$env:SCIQ_DB_PATH = Join-Path $env:TEMP 'sciq-day01-final-demo.sqlite3'
$env:OMP_NUM_THREADS = '2'
$env:SCIQ_OLLAMA_MODEL = 'qwen2.5:3b'
uv run --no-sync python -m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101

# Website terminal
npm.cmd --prefix application/frontend start
```

Open the [website](http://127.0.0.1:3100/) or [local API documentation](http://127.0.0.1:8101/docs). For live inference, check the installed model with `ollama list` and start `ollama serve` if its local service is down. The application offers a record-based fallback. See the [installation instructions](../README.md#installation-and-reproduction) if a build or dependency setup is needed.

The prior PPTX and PDF are retained locally under `Downloads/Day-01-SupplyChain-IQ-pre-final-QA/` and in repository history.
