# FinGuard AI · Batch 01 handover

## Deliverables

- [Local terminal](http://127.0.0.1:3104/) and [API documentation](http://127.0.0.1:8104/docs)
- [Editable Day 4 presentation](../presentation/output/Day_04_FinGuard_AI.pptx) and [50-page PDF](../presentation/output/Day_04_FinGuard_AI.pdf)
- [Detailed speaker notes](../presentation/SPEAKER_NOTES.md), [13 genuine browser screenshots](screenshots/), [user walkthrough](USER_WALKTHROUGH.md) and [architecture](ARCHITECTURE.md)
- [HTTP verification and live responses](TEST_EVIDENCE.json) and [Chromium evidence](BROWSER_EVIDENCE.json)

The Day 4 application implements twelve connected modules. FastAPI serves a browser terminal using the same SQLite records for document intake, invoice and expense approvals, contract review, financial forecasting, budgets, compliance, anomaly review, audit and cited assistance. The browser uses horizontal navigation and a split review layout. The presentation keeps the preceding portfolio palette, Georgia/Arial typography, 16:9 dimensions and continuous numbering, 151–200.

## Verified workflows

1. The Meridian digital PDF extracted FG-2401, order PO4401 and MYR 1,188.00. Saving a correction produced a revision and an audit event. A reviewer approved the invoice, Operations posted spend increased exactly MYR 1,188.00 and repeat approval returned HTTP 409. A duplicate problematic invoice failed approval and was rejected.
2. The MYR 8,500 sample required a distinct second reviewer. Reusing the first reviewer was rejected. An expense without supporting evidence could not be approved until a document was attached.
3. The supplier agreement generated a deterministic unlimited-liability finding. Escalation created a compliance exception. The case was investigated, resolved and persisted across service restart. A local Qwen observation cited the automatic-renewal passage independently of that deterministic flag.
4. The local assistant successfully retrieved and cited policy P01. It abstained on an unrelated astronomy question. The same Ollama runtime suggested the category Travel for a taxi expense.

Three unit tests passed. The real HTTP integration script passed extraction, validation, decision handling, policy evaluation, anomaly review, audit and restart persistence assertions. Chromium exercised the connected interfaces, all 12 modules at desktop size and all 12 at a 390-pixel viewport. Native PowerPoint rendered 50 slides with 50 corresponding PDF pages and speaker notes.

## Evaluation

| Synthetic comparison | Previous-month baseline | Linear trend |
|---|---:|---:|
| Revenue MAE | MYR 4,892.38 | MYR 3,182.14 |
| Revenue RMSE | MYR 6,249.21 | MYR 4,268.57 |
| Expense MAE | MYR 4,624.52 | MYR 2,954.44 |
| Expense RMSE | MYR 5,836.64 | MYR 3,873.57 |

The six historical holdouts are separate from the future projections. On 36 held-out transactions, Isolation Forest found 11 of 11 injected anomalies, with 25 correct normal classifications, zero false alerts and zero misses. Precision and recall were 100% on that simple synthetic split only. No real-world fraud or savings metrics were measured.

## Limitations and Batch 2

- Windows Application Control blocked the native OCR binding. The scanned sample and optional binding path are included. Scanned extraction could not be verified on this workstation. The digital PDF path passed.
- The preferred frontend and database toolkit were substituted with native browser code and SQLite’s driver. Forecasts use a NumPy trend instead of Prophet, and anomaly detection uses scikit-learn instead of PyOD. The model services use the installed Qwen 2.5 3B. Forecast intervals are unavailable.
- Synthetic reviewer labels exercise workflow decisions without production authentication. The local audit history does not protect against direct database edits. Citation IDs are checked, and reviewers must verify the model’s reasoning and factual claims.
- Slides 168–171 now show the independent Trail and GO Review experiments. [Evidence and limitations](commercial-ai-tools/README.md). The [Prophet Colab run](commercial-ai-tools/03-prophet/README.md) appears on slides 172–173. The final Day 4 batch documented PyOD and Dify on slides 174–177. See the [final handover](FINAL_HANDOVER.md).

Start from the canonical Day 04 directory using the [Windows commands](../README.md#windows-startup). The [Day 4 repository history](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/commits/main/Day-04-Finance-Legal-and-Compliance) and [GitHub Actions](https://github.com/NehaKhann/Role-Specific-and-Departmental-AI-Applications/actions) provide the current commit and CI state.
