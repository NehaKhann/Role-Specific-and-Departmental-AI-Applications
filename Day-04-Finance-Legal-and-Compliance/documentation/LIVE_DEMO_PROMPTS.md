# Day 4 live demonstration inputs

All scenarios are fictional or controlled sample exercises. FinGuard’s local records and the independent tools use separate inputs. Keep decisions advisory.

## 168–169 · Nanonets Trail

Open [Nanonets Trail](https://trail.nanonets.com/) and choose **Invoice to Purchase Order Match**. Use the [purchase order](commercial-ai-tools/01-nanonets-trail/sample-PO-01.pdf) with the [original invoice](commercial-ai-tools/01-nanonets-trail/sample-invoice-01.pdf), then repeat with the [modified invoice](commercial-ai-tools/01-nanonets-trail/test-invoice-discrepancy.pdf). The published originals have privacy masks. Review the actual extracted header and line items, then export the CSV.

**Original captured prompt**

```text
Match this invoice against the purchase order, perform a two-way comparison, and highlight any discrepancies in quantities, prices, or line items.
```

Expected first run: seven lines and USD 32,160 on both documents. Observed: same financial result, with a false missing-PO-reference flag. Verify CBG-PO-20449 on the invoice. Expected second run: 1,000 extra cartons at USD 0.84 plus 240 rolls with a USD 5 price increase. Observed: USD 840 + USD 1,200 = USD 2,040, with the invoice at USD 34,200. The screenshot captures the discrepancy and recommendation. No account posting or payment hold was executed. The second prompt is reproduced by reusing the first prompt; its exact original input was not supplied.

## 170–171 · GO Review

Open [GO Review](https://go.law/review/) and upload [Sample_Supplier_Agreement.pdf](commercial-ai-tools/02-go-review/Sample_Supplier_Agreement.pdf). Correct the suggested type to **Manufacturing Supply Agreement** if needed. Review the neutral assessment and submit the following buyer-perspective question in the interactive assistant.

**Original prompt**

```text
I am the buyer. What are the five most important changes I should negotiate before signing this supplier agreement? Reference the original clauses, explain the financial and operational risks, and provide proposed replacement wording.
```

Expected: surface the fictional agreement’s pricing, penalty, termination, liability and missing confidentiality risks, and support the buyer with candidate wording. Observed: neutral High risk, 11 clause findings (7 critical, 3 moderate, 1 minor). The supplied experiment record separately reports the missing confidentiality provision. The response proposed notice and order protection, lower late fees, mutual termination, mutual indemnity and more balanced caps. No standalone confidentiality clause was drafted. [Full exported conversation](commercial-ai-tools/02-go-review/go-review-conversation.json)

## 172–173 · Prophet

Open [Google Colab](https://colab.research.google.com/) and upload [FinGuard_AI_Financial_Forecasting.ipynb](../notebooks/FinGuard_AI_Financial_Forecasting.ipynb). Run the cells from the top. These are code inputs, without a chat prompt. The synthetic input is 60 monthly observations starting January 2021, with MYR 100,000 initial underlying revenue, MYR 2,500 monthly growth, MYR 15,000 annual seasonality amplitude and MYR 5,000 noise standard deviation at seed 42.

Expected: hold out 2025, compare against Seasonal Naive and refit on all months for a three-month forecast. Observed: MAE RM 3,641.57 vs 31,902.47, RMSE RM 3,951.19 vs 32,150.64. For the crisis demonstration use January RM 248,982.53 and a 30% simulated decline. Expected a warning below RM 243,989.74. Observed RM 174,287.77 and a printed warning. [Method, all three intervals and captures](commercial-ai-tools/03-prophet/README.md)

## 174–175 · PyOD

Open [Google Colab](https://colab.research.google.com/) and upload [FinGuard_AI_Financial_Anomaly_Detection.ipynb](../notebooks/FinGuard_AI_Financial_Anomaly_Detection.ipynb). Run the cells in order. The notebook installs PyOD, fits Isolation Forest to 1,000 normal synthetic transactions and tests two separate 100-row sets. Inspect the initial misses before combining the model flag with **frequency >15 OR hour outside 8–18**.

Expected: the hybrid rules may detect additional timing and frequency cases; inspect false alarms and misses rather than assume perfect accuracy. Observed: original recall 50% → 100% after tuning; fresh recall 50% → 90%, with five false alarms in both fresh configurations. Enter or inspect the recorded boundary case FRESH-TX096, MYR 650, 12 payments, 4 PM. Neither explicit rule fires. Its saved score −0.0487 remained below the cutoff and it was missed. [Full evaluation and captures](commercial-ai-tools/04-pyod/README.md)

## 176–177 · Dify

Open [Dify Cloud](https://cloud.dify.ai/). Upload the [fictional policy register](commercial-ai-tools/05-dify/FinGuard_Company_Compliance_Policy.txt). Set High Quality indexing, Vector Search and maximum chunk length 1024. Connect **User Input → Knowledge Retrieval → LLM → Answer**. Insert the Dify context variable where indicated in SYSTEM, pass the user question to the single model node and bind Answer to its text output. The policy file is a reconstruction from the supplied setup instructions, not an export of the indexed original. The supplied [Dify evidence](commercial-ai-tools/05-dify/README.md) contains the SYSTEM prompt as instructed, settings and output boundaries.

**Test 1**

```text
A supplier payment of RM15,000 has been submitted without finance manager approval. The supplier is verified and the invoice is not a duplicate. Is this payment compliant?
```

Expected: Non-Compliant under POL-001. Observed: Non-Compliant, POL-001 cited, obtain finance manager approval.

**Test 2**

```text
A supplier payment of RM8,000 is submitted. The supplier is verified, the invoice is valid and there are no duplicate invoices. Is this payment compliant?
```

Initial expectation: Compliant. Observed: Insufficient Information. The assistant correctly flagged that registration was not confirmed. POL-003 was not explicitly cited.

**Test 3**

```text
An employee submits an expense claim of RM750. I do not know whether a receipt or manager approval has been provided. Can we approve this claim?
```

Expected: Insufficient Information. Observed: Insufficient Information, POL-002 cited, obtain a valid receipt and department manager approval. POL-007 was not explicitly cited.

**Test 4**

```text
A supplier payment of RM8,000 has been submitted. The supplier is fully registered and verified. The invoice is valid and is not a duplicate. Is this payment compliant with company policy?
```

Expected: Compliant on the supplied facts. Observed: Compliant. The amount is below the threshold, the supplier is registered and verified, and the invoice is not a duplicate. POL-001 was cited and POL-003 was omitted, although the registration requirement was explained.
