param([ValidateRange(1024,65535)][int]$Port=3102)
$ErrorActionPreference='Stop'
$listener=Get-NetTCPConnection -LocalAddress 127.0.0.1 -LocalPort $Port -State Listen -ErrorAction SilentlyContinue
if (!$listener) { Write-Host 'No TalentMatch AI listener found.'; exit }
$root=(Resolve-Path -LiteralPath $PSScriptRoot).Path
$process=Get-CimInstance Win32_Process -Filter "ProcessId=$($listener.OwningProcess)"
# An absolute app path distinguishes this server from other Python listeners.
$app=Join-Path $root 'application/app.py'
if (!$process -or $process.CommandLine -notmatch [regex]::Escape($app)) { throw "Refusing to stop an unrecognised listener on $Port." }
taskkill.exe /PID $listener.OwningProcess /F
exit $LASTEXITCODE
