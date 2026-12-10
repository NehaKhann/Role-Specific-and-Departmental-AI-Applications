# Enterprise360 AI business user guide

Open [Enterprise360 AI](http://127.0.0.1:3105/). The workspace helps an operations manager decide whether an order can move forward by collecting sales information, stock, workforce context and budget in a single case. Contract reviewers and managers record their own decisions. Use fictional information. The application records a simulated outcome and does not place orders, pay invoices or sign contracts.

For live cases, start the four departmental services using the [local startup instructions](USER_WALKTHROUGH.md). Practice cases work on the hub alone. Ollama is optional. The assistant uses a labelled deterministic fallback without it.

## Find your way around

| Destination | What you can do |
| --- | --- |
| Home | Learn what the hub does and start a scenario |
| Command Centre | Check case counts and open the case register |
| Create Business Case | Enter or load a fictional customer order |
| Business Scenarios | Choose a live order or a guided practice exercise |
| Case Management | Open a saved order by title, status and reference |
| Departmental Applications | Open the source apps or check their reachability |
| Workflow Tracker | Assess readiness, inspect evidence and edit staffing |
| Approvals | Record contract review, approval or rejection |
| AI Assistant | Ask for the next step using the current case evidence |
| Audit History | Read the case report, decisions and chronological events |
| User Guide | Find the workflow instructions and the technical documentation link |

## Enter the order

From **Home**, select **Start a business scenario**. Choose **Successful simulated business approval** for a practice run, or **New customer order fulfilment** for live evidence. Select **Start scenario** to load the example. You can also use **Create Business Case → Load example data**.

| Field | Copyable example | Business purpose |
| --- | --- | --- |
| Product code | `GLV-101` | Identifies safety gloves in the stock system |
| Units requested | `100` | Quantity the case needs |
| Order revenue (MYR) | `12000` | What the customer would pay |
| Estimated fulfilment cost (MYR) | `8000` | Compared with the available budget |
| Requested delivery date | `2026-12-18` | Sets the proposed date and budget period |
| Fictional contract reference | `DEMO-C-001` | Gives the human reviewer a reference for this case |
| Staff required | `3` | Number needed to fulfil this order |
| Staff confirmed for this order | Leave blank initially | Enter an authorised case-specific count after confirming the assignment |
| Evidence mode | Practice or Live | Selects an example or actual HTTP retrieval from synthetic source systems |

Select **Save business case**. A draft appears in Workflow Tracker with a generated reference. Input errors appear on the form or in the status message.

## Complete the successful practice case

1. **Assess readiness.** Open the Workflow Tracker and select **Assess readiness**. The example shows 120 gloves and MYR 10,000 available. Staffing and contract need attention.
2. **Confirm staff.** Select **Edit case or confirm staffing**, enter `4` as the authorised practice count, then **Save case changes** and **Assess readiness** again. Staffing passes. The case tracks the new revision.
3. **Ask for guidance.** Open **AI Assistant → Summarise evidence**. Read the labelled Ollama or deterministic response and the names of the cited sources. The assistant cannot change checks or record a decision.
4. **Review the contract.** Open **Approvals**. Enter a fictional reviewer such as `Demo contract reviewer`, select **Reviewed and cleared**, enter `Synthetic contract and compliance checked.`, then select **Record contract review**.
5. **Record simulated approval.** When all five readiness checks pass, enter `Demo operations manager`, select **Approve (simulation)** and enter `All current readiness checks passed.`. Select **Record decision**.
6. **Read the report.** Audit History opens with the final decision, current checks, reviewer labels and chronological events. Reopen the case later from Case Management to see the persisted report.

## Complete the blocked live order

1. From Business Scenarios, start **New customer order fulfilment**, save it and assess readiness. Each **Live HTTP** observation came from the named departmental app. The source systems use synthetic data.
2. Read the five checks. In the verified run, the hub saved the order, stock passed at 120 for 100 required, staffing stayed unknown, the contract was pending, and budget failed at MYR 12 available against MYR 8,000 required.
3. Open AI Assistant and select **Summarise evidence**. Review the next action and supporting source. Use **Approvals** to record a contract review if appropriate. The approve option stays disabled while any mandatory check fails or is unknown.
4. Return to Workflow Tracker and select **Assess readiness** to retry. This produces a new revision and invalidates the prior review for the current decision. If the blockers remain, open Approvals, select **Reject**, give a reason and record the decision.
5. Open Audit History for the outcome and timeline. A live evidence connection does not itself grant approval.

## Try exceptions or recover

- **Insufficient inventory**, **Insufficient budget**, **Missing workforce confirmation** and **Pending contract review** start with different practice inputs. Select **Assess readiness** and read the highlighted check. Clear only evidence gaps you can actually resolve.
- **Departmental service unavailability** preloads a practice case. Select **Assess with practice outage** in Workflow Tracker. The Supply Chain source is labelled unavailable and stock is unknown. Select **Assess readiness** to recover using normal practice data.
- If a live app is unreachable, open **Departmental Applications → Check application availability**. Start only the affected service, then reassess. Reachability alone does not establish case readiness.
- If a case opens with an older revision after using another tab, re-open it in Case Management before attempting a decision. The backend rejects stale or repeated decisions.
