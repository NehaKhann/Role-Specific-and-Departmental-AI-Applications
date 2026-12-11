param([string]$StateDirectory = "$env:LOCALAPPDATA/PanelPortfolio")
$ErrorActionPreference = 'Stop'
$manifest = Join-Path $StateDirectory 'processes.json'
if (!(Test-Path -LiteralPath $manifest)) { return }
$owned = @((Get-Content -Raw -LiteralPath $manifest | ConvertFrom-Json).Entries)
[array]::Reverse($owned)
foreach ($entry in $owned) {
    $process = Get-Process -Id $entry.Id -ErrorAction SilentlyContinue
    if ($process -and $process.StartTime.ToUniversalTime().Ticks.ToString() -eq $entry.Started) {
        try { Stop-Process -Id $entry.Id -ErrorAction Stop }
        catch { if ($_.FullyQualifiedErrorId -notlike "NoProcessFoundForGivenId,*") { throw } }
        Wait-Process -Id $entry.Id -Timeout 6 -ErrorAction SilentlyContinue
        Write-Host "Stopped $($entry.Name)"
    }
}
Remove-Item -LiteralPath $manifest
