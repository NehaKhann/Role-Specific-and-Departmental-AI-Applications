param(
 [string]$PythonPath,
 [string]$AdditionalPackages,
 [ValidateRange(1024,65535)][int]$Port=3102,
 [string]$Database,
 [switch]$Install,
 [ValidateSet('Administrator','Recruiter','Hiring manager','Employee','Applicant')][string]$AccountRole,
 [string]$Email
)
$ErrorActionPreference='Stop'
Set-Location -LiteralPath $PSScriptRoot
if (!$PythonPath) {
 $PythonPath=Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
 if (!(Test-Path -LiteralPath $PythonPath)) {
  if (!$Install) { throw 'Run START.ps1 -Install to provision dependencies, or provide -PythonPath.' }
  if (Get-Command py -ErrorAction SilentlyContinue) { py -3.12 -m venv .venv }
  elseif (Get-Command uv -ErrorAction SilentlyContinue) { uv venv --python 3.12 --no-python-downloads .venv }
  else { throw 'Python 3.12 and a local Python launcher are required.' }
  if ($LASTEXITCODE) { exit $LASTEXITCODE }
 }
}
if ($AdditionalPackages) { $env:PYTHONPATH=$AdditionalPackages }
if ($Install) {
 if (Get-Command uv -ErrorAction SilentlyContinue) { uv pip install --python $PythonPath -r requirements.txt }
 else { & $PythonPath -m pip install -r requirements.txt }
 if ($LASTEXITCODE) { exit $LASTEXITCODE }
}
if ($Database) { $env:TALENT_DB=$Database }
$env:TALENT_PORT="$Port"
if ($AccountRole) {
 if (!$Email) { throw 'Specify a synthetic -Email address under example.test.' }
 & $PythonPath (Join-Path $PSScriptRoot "application/app.py") --provision $AccountRole --email $Email
 exit $LASTEXITCODE
}
if (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue) { throw "Port $Port already has a listener." }
try { $models=(Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 3).models.name; Write-Host "Local Ollama models: $models" }
catch { Write-Host 'Local Ollama unavailable. Drafting uses labelled templates and semantic policy answers are withheld.' }
Write-Host "TalentMatch AI: http://127.0.0.1:$Port. Press Ctrl+C to stop."
& $PythonPath (Join-Path $PSScriptRoot "application/app.py")
exit $LASTEXITCODE
