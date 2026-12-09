# Local Ollama analysis evidence

The [recorded live response](ollama-execution.json) came from PowerShell Invoke-RestMethod calling the installed Ollama instance over `POST http://127.0.0.1:11434/api/generate` using `qwen2.5:3b`. The request used the same standalone counts and reconciliation fields as the n8n HTTP node, with `stream: false`, JSON mode and a 45-second client timeout. Use [the workflow test](../n8n/verify-workflow.cjs) with `--live-ollama` to reproduce it.

The input contains authoritative counts, each SKU and draft quantity, stock coverage, lead time and calculated urgency IDs. The response includes counts, order lines, urgent IDs and a selected management action. The application logic accepts only a reconciled result. The [earlier rejected response](ollama-validation-rejected.json) kept the quantities correct but omitted one urgent SKU. The verifier used deterministic fallback and preserved the original facts.

The API evidence is from the standalone exercise. It does not demonstrate live inference inside SupplyChain IQ. The 1.5B backup was installed but was not used for the recorded response. No model files or credentials are tracked.
