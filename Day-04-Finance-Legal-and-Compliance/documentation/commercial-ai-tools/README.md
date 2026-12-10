# Day 4 independent tool evidence

Both exercises used sample or fictional records in separate tool workspaces. Neither experiment was integrated into FinGuard.

## Nanonets Trail

Finance staff compare supplier invoices with buyer-issued purchase orders (POs) to catch quantity and price differences before approving payment. Trail was selected to extract structured fields and test an invoice-to-PO comparison. Open the matching example, process both documents, inspect fields, export the CSV and compare the output against the tendered documents.

- Original inputs: [purchase order CBG-PO-20449](01-nanonets-trail/sample-PO-01.pdf) and [invoice VLP-88214](01-nanonets-trail/sample-invoice-01.pdf). These are masked copies of the supplied original documents. The buyer was Cortland Beverage Group Inc. and the supplier Vantage Label & Print LLC.
- [Initial prompt capture](01-nanonets-trail/initial-prompt-capture.png): “Match this invoice against the purchase order, perform a two-way comparison, and highlight any discrepancies in quantities, prices, or line items.”
- [Original PO capture](01-nanonets-trail/original-po-capture.png), [structured extraction](01-nanonets-trail/extraction-capture.png) and [masked CSV export](01-nanonets-trail/trail-extraction.csv).
- [First comparison](01-nanonets-trail/initial-comparison-capture.png) and [all seven matched lines](01-nanonets-trail/matched-lines-capture.png). Expected financial difference USD 0; both documents show USD 32,160, and Trail reports seven matching lines. Its initial claim that the invoice lacked a PO reference was contradicted by “Your PO number CBG-PO-20449” on the original invoice.
- [Modified invoice](01-nanonets-trail/test-invoice-discrepancy.pdf) and [second comparison](01-nanonets-trail/discrepancy-capture.png). Expected and observed financial difference USD 2,040. The screenshot verifies the two discrepancies and the recommended hold. The experiment record reports the other five lines matched and the PO reference was correctly identified. The captured result is an exceptions view, so there is no independent second-pass screenshot of the remaining five lines or the extracted PO reference.

| Controlled change | Purchase order | Modified invoice | Difference |
|---|---|---|---:|
| Carton, 12 pack, litho laminated | 12,000 × USD 0.84 = USD 10,080 | 13,000 × USD 0.84 = USD 10,920 | USD 840 |
| Case label, thermal transfer, 4 × 6 in | 240 × USD 18.50 = USD 4,440 | 240 × USD 23.50 = USD 5,640 | USD 1,200 |
| Total | USD 32,160 | USD 34,200 | USD 2,040 |

The line total is quantity × unit price. The subtotal adds line totals and the document total includes applicable taxes and charges. The modified subtotal and total are both USD 34,200. Finance should verify document references manually, investigate disputes with the supplier and require authorised approval before release. No payment was made or held, and no savings were measured.

[Nanonets Trail](https://trail.nanonets.com/)

## GO Review by GO LAW

Procurement needs to identify commercial and legal exposures before signing a supplier agreement. GO Review was selected after LegalOn registration was blocked by a business email requirement. The [fictional supplier agreement](02-go-review/Sample_Supplier_Agreement.pdf) tests known pricing, penalty, termination, liability and confidentiality issues.

1. Upload the agreement and check the [suggested classification](02-go-review/classification-capture.png). The first suggestion was Payment Plan Agreement. The user corrected it to Manufacturing Supply Agreement so the review uses criteria relevant to the supply of goods.
2. Read the [risk summary](02-go-review/risk-summary-capture.png). The screenshot shows the initial neutral view: High overall risk, 11 clause findings, 7 critical, 3 moderate and 1 minor. These counts do not include the separate missing-provisions section.
3. Compare the findings against the five planted risks. Unilateral pricing, the 5% daily penalty, unfair termination and unlimited buyer liability are discussed in the review summary or saved response. The experiment record says missing confidentiality was flagged separately. A dedicated capture of missing provisions and a complete risk-report export were not supplied.
4. Ask from the buyer perspective. The [masked conversation export](02-go-review/go-review-conversation.json) contains the exact prompt and full response. The five negotiation priorities cover pricing, late payment, mutual termination, indemnity and liability caps. Confidentiality appeared as an exception to the suggested cap and did not receive a standalone draft.

At MYR 10,000, the original daily penalty gives MYR 500 per day or MYR 5,000 after ten days without compounding. The proposed 1% monthly rate gives MYR 100 for a full month, subject to applicable law. This arithmetic is illustrative. The review is one fictional exercise and does not establish general legal accuracy or enforceability. No contract was signed or lawyer review purchased.

[GO Review](https://go.law/review/)

## Evidence handling

Screenshots are genuine crops. The PO, original invoice and CSV omit contact or remittance fields. The conversation export omits its account-specific review identifier while preserving both turns. The operator's supplied experiment record contains the exact second Trail response quoted in the slide notes. A raw export of that response was not supplied.

## Prophet

The standalone Prophet evaluation, forecast and crisis simulation are documented with the [original Colab notebook and eight captures](03-prophet/README.md).

## PyOD and Dify

- [PyOD notebook results and captures](04-pyod/README.md)
- [Dify policy, configuration, prompts and captures](05-dify/README.md)
- [File-by-file evidence manifest](EVIDENCE_MANIFEST.md)
