# Supporting tools integration milestone

## Independent route evidence

Imported the supplied [original notebook, charts and datasets](../demos/route-optimisation/README.md) into the existing demo directory. The two downloaded notebook copies were byte-identical. The source ZIP was unpacked and kept out of Git. The saved Colab cells and CSV verifier agree on all six customer visits, the 14/13-crate OR-Tools loads, 45.17 km manual, 36.20 km native, and 8.97 km saved. The saved notebook prints 19.85%. Its manual plan illustrates a feasible comparator. Colab was recorded in the notebook; the analysis did not re-execute its Colab cells.

## Application integration

- The route module retains its original GET route and adds a fleet panel with editable demand, capacity, statuses and shift. The new POST `/fleet-plans` compares assigned vehicles and limited single-spare add/replace permutations. `GET /fleet-plans/selection` retrieves the current saved simulation. The browser test selected and saved a replacement on a disposable database.
- In the three-stop app fixture, 9 crates exceed the 8 assigned capacity. The recovery alternatives each calculate 37 synthetic kilometres. Replacing an assigned vehicle uses two vehicles and 90% of assigned capacity; adding the spare assigns three, uses two and yields 64.29% utilisation. These figures are application-specific and unrelated to the separate Colab distances.
- The API uses native OR-Tools where loadable. On this Windows host Code Integrity blocks its extension. The bounded exact enumeration fallback remains functional. GitHub Ubuntu CI requires a passing native fleet test through `SCIQ_REQUIRE_NATIVE_ROUTING=1`; Windows tests correctly skip the restricted extension.
- The optional read-only n8n proposal feed uses `GET /integrations/n8n/feed/{proposal_id}` and a bearer token configured locally as `SCIQ_N8N_TOKEN` (at least 32 characters). The API tests cover disabled, unauthorized and accepted reads. No workflow was activated or changed to consume the feed. Configure an authenticated n8n HTTP Request through its credential store when the app is bound to loopback. The response includes a stable idempotency key and simulated event, independent of the standalone 435-unit fixture.
- The local `qwen2.5:3b` provider returned a live answer for the app's GLV-101 facts. Constrain Ollama to choosing a valid action and source IDs. Numeric inventory facts come from the website, so free-text numerical hallucinations cannot replace them. The first unrestricted response failed reconciliation and fell back safely. The [verified API result](../demos/ollama/website-assistant-execution.json) has 120 stock, 200 trigger and 150 suggested units. The independently recorded 435-unit workflow remains separate.

## Verification

| Check | Status |
|---|---|
| Notebook and route CSV evidence verifier | Passed |
| Backend suite on Windows | 11 passed, 2 native-OR-Tools skips |
| Frontend build and typecheck | Passed against installed modules with webpack. Default build runs in CI. |
| Browser smoke | Passed all ten modules, including saving a simulated fleet plan |
| Live Ollama | Standalone workflow-body request and website assistant API both passed |
| n8n workflow logic | Passed standalone 435-unit case, recalculation, fallback, both simulated decisions, no reorder and invalid input |
| n8n live workflow | Prior no-order observation retained. Revised workflow administrator form runs and standalone screenshot files remain unverified. Public API access requires authentication. |
| Presentation | 50 editable slides and notes, five-minute live sequence and canonical PDF |

## Limits

Synthetic approximate distance is not a road or operating-cost measure. The site has no full driver schedule, multi-trip routing or unrestricted fleet search. The standalone procurement and website selections are simulations. Standalone OR-Tools Colab evidence and the website native path have separate runtime evidence. Independent scikit-learn materials and the final consolidated Batch 02 integration are pending.

## Slides 21–30 evidence review

The existing Colab notebook and all ten imported ZIP entries matched the originals in Downloads byte for byte. The saved notebook reports 19.85% using full precision. Computing the reduction from the displayed distances (45.17 and 36.20 km) gives approximately 19.86%. Fleet recovery trades 4.88 km against one additional vehicle. The native notebook and Windows website have separate runtime evidence.

The n8n calculation and decision harness passed again. The workflow request was also replayed directly against local Ollama and passed numerical reconciliation. Slides identify the workflow diagram as a redraw of the export and the JSON excerpt as a record of actual inference. Current n8n editor and execution screenshots, and both final live form outcomes on the revised workflow, still require an authenticated run. Slides 31–33 remain reserved for independent scikit-learn evidence.
