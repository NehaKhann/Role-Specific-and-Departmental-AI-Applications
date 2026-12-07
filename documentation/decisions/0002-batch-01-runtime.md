# ADR 0002 / Batch 01 runtime and review boundaries

Status: accepted for Batch 01, subject to the native routing blocker.

- Use a single Next.js app and a central FastAPI API. Next proxies same-origin /api requests to the local API. Services are bound to 127.0.0.1 on 3100 and 8101. Existing workspaces and service ports remain separate.
- For the initial database, use idempotent schema creation and a deterministic seed. Inventory and demand changes increment one SKU revision. A write transaction records review state and its audit event together. Repeat draft generation at the same revision returns the existing proposal. No simulated approval changes physical stock.
- Use a 12-day trailing-average policy for proposals at the SKU's current revision. The separately adjustable forecast comparison can run on 1–28 days. This keeps exploratory model settings from changing approved business policy.
- Include a native OR-Tools adapter and an exact permutation-based fallback for just the fixed three-stop fixture. Surface the chosen engine. The Windows signing restriction is a host prerequisite for verifying native OR-Tools.
- Use Canvas as the permitted chart-library equivalent to avoid extra chart dependencies. Pair route and forecast charts with text or tables.
- Keep assistant context read-only and bound to a named or selected SKU. The cloud provider contract accepts adapters, with no cloud adapter or paid network calls enabled. n8n receives a previewable event contract, with delivery and authentication reserved for Batch 02.
- Keep local demo actors in the audit trail. Real user identity, role separation and enterprise deployment are future security work.
