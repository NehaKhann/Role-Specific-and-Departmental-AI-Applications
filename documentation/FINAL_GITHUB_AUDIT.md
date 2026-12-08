# Final GitHub audit

## Repository and review status

- Repository [NehaKhann/supplychain-iq](https://github.com/NehaKhann/supplychain-iq), private, with default branch `main`.
- Verified implementation commit [cc8a3b4bd41537d25037e6b32474814cb9616360](https://github.com/NehaKhann/supplychain-iq/commit/cc8a3b4bd41537d25037e6b32474814cb9616360). The audit revision changes documentation and ignore rules. Its exact hash is available in [main history](https://github.com/NehaKhann/supplychain-iq/commits/main/) or from `git log -1 --format=%H -- documentation/FINAL_GITHUB_AUDIT.md`.
- The audit changes were pushed and the checked-out branch was compared with fetched and server-reported `main`. Local raw evidence and superseded archives were moved outside the checkout to leave a clean working tree.
- The content is ready for independent panel review. Panel accounts must receive approved access to this private repository. External access and Colab launch were not tested. No collaborators were invited.
- No GitHub release or repository tag existed at audit. The tagged release remains on hold while the website-to-n8n workflow consumer and writeback are unverified.

## Files and navigation

| Area | Audit outcome |
|---|---|
| [Root README](../README.md) | Panel-oriented overview, four business requirements, dashboard image, ten modules, architecture, methods, primary evidence links, startup and testing. |
| [Application](../application/) | Tracked Next.js frontend, FastAPI routes, SQLite schema and synthetic initialisation, forecasting and anomaly models, OR-Tools adapter, Ollama adapter and tests. Python and Node dependency manifests and lockfiles are tracked. |
| [Hands-on implementations](../demos/) | Three canonical Colab notebooks with preserved outputs, original chart and dataset exports, canonical n8n workflow and independently recorded Ollama output. |
| [Presentation](../presentation/) | One final PPTX and matching PDF, 50 editable slides and 50 presenter-note sections, retained generation source and evidence manifest. Desktop PowerPoint rendering was unavailable. Batch 03 used Artifact Tool and checked the PDF against the slide renders. |
| [User walkthrough](USER_WALKTHROUGH.md) | Windows commands and local URLs, navigation, inputs, expected results, APIs, troubleshooting and boundaries for all ten modules. |
| [Handover](BATCH_03_FINAL_HANDOVER.md) | Evidence provenance, acceptance gates and limitations. Historical batch reports remain in documentation for traceability and are omitted from the panel landing page. |

No tracked presentation copies, review archives, runtime databases, model weights or installed dependency directories were found. The original untracked n8n screenshots and two older local review ZIPs were moved to an owner-local archive outside the repository. Sanitised copies remain in presentation evidence. Distinct historical application screenshots remain available for traceability. The single Batch 03 review archive remains local.

## Verification

- The Windows backend suite ran 15 tests, with 13 passes and two native OR-Tools skips due to Windows Code Integrity. The committed engine supports a labelled exact fallback. Mandatory native integration passed on Ubuntu in [application CI](https://github.com/NehaKhann/supplychain-iq/actions/runs/48067916895).
- The verification scripts passed for standalone forecast and maintenance metrics, route distances and feasibility, and isolated n8n decisions and fallback. The last verified disposable browser run exercised all ten modules on the same implementation revision, including live Ollama.
- [Presentation CI](https://github.com/NehaKhann/supplychain-iq/actions/runs/48067917030) passed, and the local validator rechecked all 50 slides and notes. README and walkthrough relative links resolve.
- The owner’s standalone n8n approval produced SIM-PO-30 for 435 units and rejection produced no order. The website uses separately stored app data and exposes a read-only proposal feed. Its live n8n consumer and writeback remain open.
- The usual uv cache folder was inaccessible in the managed test environment. Pointing `UV_CACHE_DIR` to a writable local directory allowed the documented `uv run --no-sync` commands to execute against existing dependencies.

## Security and privacy

The audited local refs contained 15 commits before housekeeping. Text in those revisions was scanned for common private-key and token patterns, credential assignments, signed form URLs and personal webmail addresses. Tracked and historical paths were checked for private environment files, databases, model weights, logs and archive formats. No matching secret or disallowed tracked artifact was identified by those checks. This was a targeted scan, with no claim about revoked credentials or every possible encoded value. The owner-supplied standalone screenshots have a separate, reviewed sanitised copy with the reviewer name covered. Raw versions stay local, and the ignore rules cover the two original intake locations.
