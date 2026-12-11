param(
    [string]$Python = "$env:LOCALAPPDATA/Programs/Python/Python312/python.exe",
    [string]$StateDirectory = "$env:LOCALAPPDATA/PanelPortfolio",
    [string]$SyntheticDataDirectory
)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$days = @(Get-ChildItem -LiteralPath $root -Directory -Filter 'Day-*' | Sort-Object Name)
if ($days.Count -ne 5) { throw 'Run this script from the portfolio repository root.' }
$day1 = $days[0].FullName
$venv = Join-Path $day1 '.venv/Scripts/python.exe'
$frontend = Join-Path $day1 'application/frontend'
foreach ($path in @($Python,$venv,"$frontend/.next/BUILD_ID","$frontend/node_modules/next/dist/bin/next")) {
    if (!(Test-Path -LiteralPath $path)) { throw "Missing $path. Follow the individual setup instructions before starting the portfolio." }
}
$node = (Get-Command node.exe -ErrorAction Stop).Source
New-Item -ItemType Directory -Path $StateDirectory -Force | Out-Null
$manifest = Join-Path $StateDirectory 'processes.json'
if ($SyntheticDataDirectory) {
    New-Item -ItemType Directory -Path $SyntheticDataDirectory -Force | Out-Null
    $data = (Resolve-Path -LiteralPath $SyntheticDataDirectory).Path
    $env:SCIQ_DB_PATH = Join-Path $data 'supplychain.sqlite'
    $env:TALENT_DB = Join-Path $data 'talentmatch.sqlite'
    $env:C360_DB = Join-Path $data 'customer360.sqlite'
    $env:FG_DATABASE = Join-Path $data 'finguard.sqlite'
    $env:E360_DB_PATH = Join-Path $data 'enterprise360.sqlite'
}
$env:PYTHONDONTWRITEBYTECODE = '1'
$env:SCIQ_OLLAMA_MODEL = 'qwen2.5:3b'
$env:E360_OLLAMA = '1'
$owned = @()
if (Test-Path -LiteralPath $manifest) {
    $owned = @((Get-Content -Raw -LiteralPath $manifest | ConvertFrom-Json).Entries | Where-Object {
        $p = Get-Process -Id $_.Id -ErrorAction SilentlyContinue
        $p -and $p.StartTime.ToUniversalTime().Ticks.ToString() -eq $_.Started
    })
}
function Read-Local([string]$Url) {
    try { Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 3 } catch { $null }
}
function Start-Local($item) {
    $address = [uri]$item.Url
    $listener = @(Get-NetTCPConnection -LocalPort $address.Port -State Listen -ErrorAction SilentlyContinue)
    if ($listener.Count) {
        if (!(Read-Local $item.Url)) { throw "Port $($address.Port) is occupied or the service is unhealthy." }
        Write-Host "$($item.Name) already responding at $($item.Url)"
        return
    }
    $env:PYTHONPATH = $item.Dependencies
    $process = Start-Process -FilePath $item.Exe -ArgumentList $item.Args -WorkingDirectory $item.Dir -WindowStyle Hidden -PassThru -RedirectStandardOutput (Join-Path $StateDirectory "$($item.Name).log") -RedirectStandardError (Join-Path $StateDirectory "$($item.Name).err")
    $script:owned += [PSCustomObject]@{ Id=$process.Id; Started=$process.StartTime.ToUniversalTime().Ticks.ToString(); Name=$item.Name }
    ConvertTo-Json -InputObject @{ Entries = @($script:owned) } | Set-Content -LiteralPath $manifest
    for ($attempt=0; $attempt -lt 25; $attempt++) {
        if (Read-Local $item.Url) {
            $connection = Get-NetTCPConnection -LocalPort $address.Port -State Listen | Select-Object -First 1
            if ($connection.OwningProcess -ne $process.Id) {
                $server = Get-CimInstance Win32_Process -Filter "ProcessId=$($connection.OwningProcess)"
                if ($server.ParentProcessId -ne $process.Id) { throw "Unexpected process owns port $($address.Port)." }
                $child = Get-Process -Id $server.ProcessId
                $script:owned += [PSCustomObject]@{ Id=$child.Id; Started=$child.StartTime.ToUniversalTime().Ticks.ToString(); Name="$($item.Name) listener" }
                ConvertTo-Json -InputObject @{ Entries = @($script:owned) } | Set-Content -LiteralPath $manifest
            }
            Write-Host "$($item.Name) responding at $($item.Url)"
            return
        }
        if ($process.HasExited) { break }
        Start-Sleep -Milliseconds 500
    }
    throw "$($item.Name) did not become ready. See $StateDirectory for logs."
}
if (!(Read-Local 'http://127.0.0.1:11434/api/tags')) {
    $ollama = (Get-Command ollama.exe -ErrorAction Stop).Source
    Start-Local @{Name='ollama';Exe=$ollama;Args='serve';Dir=$root;Url='http://127.0.0.1:11434/api/tags'}
}
$tags = (Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 5).models.name
foreach ($model in 'qwen2.5:3b','all-minilm:latest') {
    if ($model -notin $tags) { throw "Ollama model $model is unavailable." }
}
$globalSite = Join-Path (Split-Path -Parent $Python) 'Lib/site-packages'
$venvSite = Join-Path $day1 '.venv/Lib/site-packages'
foreach ($service in @(
    @{Name='supply-api';Exe=$venv;Args='-m uvicorn application.backend.main:app --host 127.0.0.1 --port 8101';Dir=$day1;Url='http://127.0.0.1:8101/health'},
    @{Name='supply-web';Exe=$node;Args='node_modules/next/dist/bin/next start --hostname 127.0.0.1 --port 3100';Dir=$frontend;Url='http://127.0.0.1:3100/'},
    @{Name='talent';Exe=$venv;Args='-m uvicorn app:app --app-dir application --host 127.0.0.1 --port 3102';Dir=$days[1].FullName;Dependencies=(Join-Path $days[1].FullName '.deps');Url='http://127.0.0.1:3102/health'},
    @{Name='customer';Exe=$Python;Args='-m uvicorn app:app --app-dir application --host 127.0.0.1 --port 3103';Dir=$days[2].FullName;Url='http://127.0.0.1:3103/health'},
    @{Name='finance-api';Exe=$venv;Args='-m uvicorn app:app --host 127.0.0.1 --port 8104';Dir=$days[3].FullName;Dependencies="$venvSite;$globalSite";Url='http://127.0.0.1:8104/api/health'},
    @{Name='finance-web';Exe=$Python;Args='-m http.server 3104 --bind 127.0.0.1 --directory web';Dir=$days[3].FullName;Url='http://127.0.0.1:3104/'},
    @{Name='enterprise';Exe=$venv;Args='-m uvicorn application.main:app --host 127.0.0.1 --port 3105';Dir=$days[4].FullName;Url='http://127.0.0.1:3105/health'}
)) { Start-Local $service }

Write-Host 'Local websites: http://127.0.0.1:3100/  http://127.0.0.1:3102/  http://127.0.0.1:3103/  http://127.0.0.1:3104/  http://127.0.0.1:3105/'
