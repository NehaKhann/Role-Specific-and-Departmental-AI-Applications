# Enterprise360 AI final panel demo guide

Open [Enterprise360 AI](http://127.0.0.1:3105/). The local demo requires no login. **Practice · example data** uses reproducible fictional departmental evidence. **Live · departmental applications** reads the running departmental APIs. **Unavailable** means a source did not respond or returned unusable evidence. A person's staffing confirmation and contract clearance are separate from either mode.

## Complete practice sequence

1. In **Business Scenarios**, find **Successful simulated business approval** and select **Start scenario**. Review the prefilled values, leave staffing blank, then select **Save business case**. Note the case reference and revision in **Workflow Tracker**.
2. Select **Assess readiness**. Stock passes with 120 on hand for 100 requested, and budget passes with MYR 10,000 available for an MYR 8,000 cost. Staffing and contract show **Unknown**, and approval is unavailable.
3. Select **Edit case or confirm staffing**. Enter 4 in **Staff confirmed for this order** and select **Save case changes**. The new draft needs its own assessment. Select **Assess readiness** and verify four staff against the requirement of three. Contract remains the outstanding check.
4. Select **AI Assistant** → **Summarise evidence**. This button sends the current stored facts and unresolved checks. There is no prompt field. The verified Ollama reply was “Review Contract. Ask Legal to record human contract review for this revision.” Finance, Legal and Compliance was cited. The assistant advises only, and any fallback is labelled.
5. Open **Approvals**. In **Contract and compliance review**, enter **Reviewer name or label** and **Reason**, choose **Reviewed and cleared** under **Review outcome**, and select **Record contract review**. The case becomes **Ready for approval**.
6. In **Management decision**, enter **Manager name or label** and **Reason**, choose **Approve (simulation)** under **Decision**, and select **Record decision**. **Audit History** shows **Approved (simulation)** and the recorded reason. Refresh to verify the selected case and decision persist. If you need to amend the case, use **Edit case or confirm staffing** and assess the new revision. Its predecessor stays in the history.

| Exact field | Copyable value |
|---|---|
| Product code | GLV-101 |
| Units requested | 100 |
| Order revenue (MYR) | 12000 |
| Estimated fulfilment cost (MYR) | 8000 |
| Requested delivery date | 2026-12-18 |
| Fictional contract reference | DEMO-C-001 |
| Staff required | 3 |
| Staff confirmed for this order | Blank initially, then 4 |
| Evidence mode | Practice · example data |
| Practice scenario | Missing workforce confirmation (prefilled by the named scenario) |
| Reviewer name or label | Demo contract reviewer |
| Reason (contract) | Synthetic contract and compliance checked. |
| Manager name or label | Demo operations manager |
| Reason (decision) | All current readiness checks passed. |

[Creation](../evidence/panel-workflow/04-fixture-order.png) · [Initial checks](../evidence/panel-workflow/06-fixture-missing-staff.png) · [Staffing edit](../evidence/panel-workflow/07-fixture-staff-confirmed.png) · [Reassessment](../evidence/panel-workflow/07a-fixture-reassessed.png) · [Ollama](../evidence/panel-workflow/08-fixture-ai.png) · [Contract review](../evidence/panel-workflow/09-fixture-contract-review.png) · [Management approval](../evidence/panel-workflow/10-fixture-management-approval.png) · [Final report](../evidence/panel-workflow/11-fixture-report.png) · [Audit](../evidence/panel-workflow/12-fixture-audit.png) · [After refresh](../evidence/panel-workflow/12a-approval-after-reload.png)

## Live comparison

Choose **New customer order fulfilment** → **Start scenario**, then **Save business case** → **Assess readiness**. Sales provides stored account and opportunity context, Supply Chain reports stock for the exact product, HR provides headcount and leave context, and Finance supplies the delivery month's available budget. The verified run retrieved all four over HTTP. Its budget was MYR 12 against MYR 8,000 required, a MYR 7,988 shortfall. HR reported 10 active staff and one approved leave, but assignment was unconfirmed. A contract reviewer can record clearance, but the manager cannot approve with unresolved gates. The test recorded a rejection. No external purchase, payment, shipment or staffing assignment is executed.

[Live sources](../evidence/panel-workflow/14-live-evidence.png) · [Live gates](../evidence/panel-workflow/15-live-readiness.png) · [Rejection](../evidence/panel-workflow/18-live-rejection-report.png)

## Two-minute panel version and backup

- **0:00–0:25:** Start the successful practice scenario. Save, assess and point out the missing staffing requirement.
- **0:25–0:55:** Confirm four staff, save, reassess and explain the stock and budget evidence.
- **0:55–1:20:** Request the AI summary and explain how its recommendation follows the unresolved contract gate.
- **1:20–2:00:** Record contract clearance and simulated approval, then show the audit trail.
- If Ollama is slow, open **Case Management → E360-001 → Open case → Audit History** on port 3105. This is an existing approved practice record. Use the linked verified Ollama screenshot for the AI portion. Avoid editing the backup or treating it as live evidence.

Readiness rules compare quantities, staffing and budget, and require a human contract decision before management approval. Generative AI summarises stored evidence. It cannot set gate results, clear contracts or approve orders.
See the [verification report](ENTERPRISE360_WORKFLOW_VERIFICATION.md) for measured timings, case IDs and live API results.
