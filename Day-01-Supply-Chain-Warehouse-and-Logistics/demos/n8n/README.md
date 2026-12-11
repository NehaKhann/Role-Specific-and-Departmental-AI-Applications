# Standalone intelligent inventory replenishment

Use the [importable workflow](inventory-replenishment.workflow.json) as a portable export. The actual local workflow was backed up and updated in place using the installed n8n CLI. A supported re-export confirmed the original owner project and workflow ID, inactive state, and 21 nodes including four sticky notes. Runtime backups remain local.

The five synthetic products, formulas, and policy inputs live in the Inventory Data and Dynamic Inventory Calculation nodes. The baseline returns 5 products, 3 low-stock, 2 healthy, and 435 recommended units (gloves 160, goggles 155, vests 120). Raising glove daily demand from 20 to 25 in an isolated fixture gives trigger 215, target 340, coverage 4.8 days and glove reorder 220, for a total of 495 units. Those values do not replace the custom application’s separate inventory policy and data.

## Reproduce

- If the workflow already exists, use its existing editor entry. Import only for a fresh test instance. Leave workflow activation off for this manual local demonstration.
- Ensure the installed Ollama instance is reachable from n8n at `http://127.0.0.1:11434` and has `qwen2.5:3b`. The URL assumes n8n and Ollama run on the same Windows host.
- From this directory run `node verify-workflow.cjs` for isolated calculations, branching and report checks. Use `node verify-workflow.cjs --live-ollama` for the same request and numeric validation against Ollama. The latter writes a local evidence JSON in this directory. Review its diff before committing it.
- For live end-to-end acceptance, execute manually and verify the Wait form opens. Use a fictional manager name, submit **Approve**, and confirm a 435-unit simulated order in Final Execution Report. Repeat with **Reject** and confirm a null order. Use the signed local resume URL only in the editor session.

```mermaid
flowchart LR
  D[Inventory inputs and calculations] --> R{Stock risk}
  R --> L[Recommendations]
  R --> H[Healthy stock]
  L --> C[Consolidate and summarise]
  H --> C
  C --> N{Any reorder?}
  N -->|No| F[Final Execution Report]
  N -->|Yes| O[Local Ollama POST and reconciliation]
  O --> W[Wait for human review]
  W --> A{Valid approval?}
  A -->|Yes| P[Simulated purchase order]
  A -->|Reject or invalid| Z[No order]
  P --> F
  Z --> F
```

## Verification boundary

The isolated tests passed baseline, demand edit, all-healthy and all-low inputs, zero daily demand, validation, model fallback, approval, rejection and final report checks. A live local Ollama request matching the workflow body passed numerical reconciliation. The project owner verified both revised standalone branches in Batch 03. Execution 30 produced SIM-INV-30 and SIM-PO-30 for 435 units. A separate rejection run returned no simulated order and the comment “Replenishment rejected pending budget review.” Both show verified Qwen 2.5 3B and no external order. The signed Wait form is a local demonstration and does not authenticate an enterprise manager. No real supplier or order endpoint is configured.

Full website integration remains future work. Reuse the app's proposal-event boundary and case identifiers, reconcile its separate calculation policy, validate authentication and revision checks, and require explicit review before any simulated writeback.

## Owner-observed live evidence

The following screenshots were cropped and the reviewer name was masked where present.

- [Approval form](../../presentation/evidence/n8n_manager_approval_form.png)
- [Approval canvas](../../presentation/evidence/n8n_live_approval_workflow.png)
- [Inventory calculation report](../../presentation/evidence/n8n_live_approval_inventory_report.png)
- [Approved JSON](../../presentation/evidence/n8n_live_approval_final_report.png)
- [Rejected JSON](../../presentation/evidence/n8n_live_rejection_final_report.png)

The approval and rejection screenshots are from the standalone workflow. See the [final handover](../../documentation/BATCH_03_FINAL_HANDOVER.md) for website feed verification.

## Local closure replay

An isolated, authenticated n8n 2.50.8 profile executed the repository workflow in Chrome. The signed Wait form accepted both synthetic manager decisions. Execution 1 produced SIM-INV-1 and a 435-unit SIM-PO-1. Execution 2 produced SIM-INV-2 with a null order. Both used live qwen2.5:3b, passed numerical reconciliation and reported no external order.

[Two execution reports](../../../portfolio-verification/closure/n8n-terminal-reports.json)
