# Local panel finishing and freeze

## Service readiness

In Enterprise360, open **Departmental Applications**, then select **Check service availability**. The monitor makes read-only loopback requests to four departmental health APIs, Ollama model tags and n8n health on port 5678. Ollama reports whether the configured Qwen 2.5 3B model is installed and whether the Enterprise360 assistant is enabled. Access business evidence by assessing a case. This action neither runs inference nor executes an n8n workflow.

The Chrome capture shows four reachable departmental APIs, the Ollama model available and n8n unavailable at probe time. The n8n workflow has separate verified approval and rejection evidence.

[Monitor screenshot](portfolio-verification/finishing/system-health.png) · [Interactive n8n reports](portfolio-verification/closure/n8n-terminal-reports.json)

## Start a fresh demonstration without deleting records

Save any work and close open forms. From the repository root stop the normal stack with `./STOP_PORTFOLIO.ps1`. Choose a new unused directory for the demonstration and confirm the printed location before launch. Existing databases stay in place.

```powershell
$demo = Join-Path $env:LOCALAPPDATA ("PanelPortfolio-Sandbox-" + (Get-Date -Format yyyyMMdd-HHmmss))
if (Test-Path -LiteralPath $demo) { throw "Choose an unused sandbox location." }
Write-Host "Fresh demonstration data: $demo"
if ((Read-Host "Type START to confirm") -ceq "START") {
    ./START_PORTFOLIO.ps1 -StateDirectory "$demo/processes" -SyntheticDataDirectory "$demo/data"
}
```

Stop that run with `./STOP_PORTFOLIO.ps1 -StateDirectory "$demo/processes"`. Start normally with `./START_PORTFOLIO.ps1` to reopen the original records. The isolated TalentMatch database requires synthetic account provisioning and the optional rich seed documented in its [walkthrough](Day-02-HR-and-Talent-Acquisition/documentation/USER_WALKTHROUGH.md). No deletion action is exposed in the applications.

## Review scope and decisions

The products use distinct wordmarks, navigation and visual treatments. A dedicated browser favicon set remains outstanding. The five departmental prompt documents remain the sources for guided examples, sample inputs and expected evidence. The stack retains separate per-application configuration, FastAPI OpenAPI routes, Windows process logs and scoped simulated records. No logging or exception-handling overhaul was introduced. Customer360 reuses its existing submission handler to give AI requests a specific processing message.

[Application visual comparison](portfolio-verification/closure/side-by-side.jpg) · [Review guide and demo prompts](PANEL_REVIEW_GUIDE.md) · [Prior verification and limitations](FINAL_PORTFOLIO_VERIFICATION_HANDOVER.md)

The existing presentations cover technology rationale, alternative architectures, HTTP requests, tests and production constraints. Slide 142 now describes pending feedback on the draft request. Slide 237 documents the health monitor. Preserve the frozen application and slide baseline after this scoped release. Outstanding manual panel-audit items remain tracked independently.
