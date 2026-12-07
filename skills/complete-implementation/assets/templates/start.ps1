# Brings up the whole system with Docker on Windows (or on macOS/Linux with PowerShell 7) and shows how to get in.
# Equivalent to ./start.sh. Compatible with Windows PowerShell 5.1 (no &&, ??, ?: or ternaries).
#
#   .\start.ps1            builds and starts everything, waits until healthy and shows URLs, users and passwords
#   .\start.ps1 -Open     also opens the application in the browser
#   .\start.ps1 -Fast    does not rebuild the images (faster if you did not change code)
#   .\start.ps1 -Status    only shows how to get in and the state of each service
#   .\start.ps1 -Test    runs the tests and the smoke check INSIDE Docker (profile "tests")
#   .\start.ps1 -Stop   stops everything (data is kept; to delete it: docker compose down -v)
#
# If Windows blocks the script: powershell -ExecutionPolicy Bypass -File .\start.ps1   (or double-click start.cmd)
[CmdletBinding()]
param([switch]$Open, [switch]$Fast, [switch]$Status, [switch]$Test, [switch]$Stop)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }
Set-Location -LiteralPath $PSScriptRoot

function Ok([string]$m)   { Write-Host "  OK  $m" -ForegroundColor Green }
function Step([string]$m) { Write-Host "  ->  $m" -ForegroundColor Cyan }
function Fail([string]$m)  { Write-Host "  X   $m" -ForegroundColor Red; exit 1 }

# docker compose writes to stderr even when it succeeds: do not let that stop the script
function Compose {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    & docker compose @args | Out-Host
    $code = $LASTEXITCODE; $ErrorActionPreference = $prev
    return $code
}
function ComposeOutput {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    $out = & docker compose @args 2>$null
    $ErrorActionPreference = $prev
    return ($out -join "`n")
}
function ReadJsonMany([string]$text) {
    # docker compose ps --format json: an array (older versions) or one object per line (newer ones)
    $t = $text.Trim()
    if (-not $t) { return @() }
    if ($t.StartsWith('[')) { $arr = $t | ConvertFrom-Json; return @($arr | ForEach-Object { $_ }) }
    $r = @()
    foreach ($l in ($t -split "`r?`n")) { if ($l.Trim()) { $r += ($l | ConvertFrom-Json) } }
    return $r
}

# 0. Docker present, running and with Linux containers
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { Fail 'Docker is missing: install Docker Desktop (https://www.docker.com/products/docker-desktop/).' }
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
$os = & docker info --format '{{.OSType}}' 2>$null; $code = $LASTEXITCODE
$ErrorActionPreference = $prev
if ($code -ne 0) { Fail 'Docker is not running: open Docker Desktop, wait until it says "Engine running" and try again.' }
if ("$os".Trim() -ne 'linux') { Fail 'Docker Desktop is in "Windows containers" mode: right-click the Docker icon > "Switch to Linux containers".' }
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
& docker compose version *> $null; $code = $LASTEXITCODE
$ErrorActionPreference = $prev
if ($code -ne 0) { Fail 'docker compose v2 is missing (it ships with an up-to-date Docker Desktop).' }

if ($Stop) {
    Step 'Stopping...'
    if ((Compose down) -eq 0) { Ok 'Stopped (data is kept).' }
    exit 0
}

if ($Test) {
    Step 'Running tests and smoke check inside Docker (profile tests)'
    $c = Compose --profile tests run --rm --build tests
    if ($c -eq 0) { Ok 'Tests and smoke check passed' } else { Fail "Tests failed (code $c). Details above." }
    exit 0
}

if (-not $Status) {
    # 1. .env: demo passwords 123456; machine secrets are generated at random
    if (-not (Test-Path '.env')) {
        Step 'Creating .env'
        if (Test-Path '.env.example') {
            $rng = New-Object System.Security.Cryptography.RNGCryptoServiceProvider
            $lines = foreach ($l in (Get-Content -LiteralPath '.env.example' -Encoding UTF8)) {
                if ($l -match '^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$') {
                    $k = $Matches[1]; $v = $Matches[2].Trim()
                    $isSecret = $k -match '(SECRET|SECRETO|TOKEN|KEY|LLAVE)' -and $k -notmatch 'DEMO_PASSWORD|POSTGRES_PASSWORD'
                    $isEmpty = (-not $v) -or ($v -match '^(cambiar|CAMBIAR|changeme|<.*>|generar|GENERAR)')
                    if ($isSecret -and $isEmpty) {
                        $b = New-Object byte[] 32; $rng.GetBytes($b)
                        "$k=" + (($b | ForEach-Object { $_.ToString('x2') }) -join '')
                    } else { $l }
                } else { $l }
            }
            # no BOM and with LF, same as the .env that start.sh generates on macOS
            $text = ($lines -join "`n") + "`n"
            [System.IO.File]::WriteAllText((Join-Path $PSScriptRoot '.env'), $text, (New-Object System.Text.UTF8Encoding($false)))
            Ok '.env ready'
        } else { Step 'No .env.example: using the compose values' }
    }
    # 2. start (the frontend is built INSIDE Docker: Node is not needed on Windows)
    Step 'Starting the services (the first time takes a few minutes)'
    if ($Fast) { $c = Compose up -d } else { $c = Compose up -d --build }
    if ($c -ne 0) { Fail 'docker compose up failed. If it says "port is already allocated" or "access permissions", change the port in .env (WEB_PORT) and try again.' }
    # 3. wait until everything is healthy (at most 3 minutes)
    Step 'Waiting for all services to be healthy'
    $pending = 1
    for ($i = 0; $i -lt 90; $i++) {
        $svc = @(ReadJsonMany (ComposeOutput ps --format json))
        $pending = @($svc | Where-Object { $_.State -ne 'running' -or ($_.Health -and $_.Health -ne 'healthy') }).Count
        if ($svc.Count -gt 0 -and $pending -eq 0) { break }
        Start-Sleep -Seconds 2
    }
    if ($pending -eq 0) { Ok 'Everything healthy' } else { Step "There are still $pending service(s) starting: check with docker compose ps" }
}

# 4. how to get in
$cfg = ComposeOutput config --format json | ConvertFrom-Json
$port = $null; $envs = @{}
foreach ($s in $cfg.services.PSObject.Properties) {
    foreach ($p in @($s.Value.ports)) { if ($p -and $p.published -and -not $port) { $port = "$($p.published)" } }
    if ($s.Value.environment) { foreach ($e in $s.Value.environment.PSObject.Properties) { $envs[$e.Name] = "$($e.Value)" } }
}
if ($port) { $url = "http://localhost:$port" } else { $url = '(no published port)' }
$password = '123456'; if ($envs.ContainsKey('DEMO_PASSWORD')) { $password = $envs['DEMO_PASSWORD'] }
$cfgText = $cfg | ConvertTo-Json -Depth 20 -Compress
Write-Host ''
Write-Host "  Open $url" -ForegroundColor White
foreach ($item in @(@('/sim/', 'simulator panel'), @('/grafana/', 'Grafana'), @('/health', 'health'), @('/metrics', 'metrics'))) {
    $path = $item[0]
    if ($port -and ($path -eq '/health' -or $path -eq '/metrics' -or $cfgText.Contains($path.Trim('/')))) {
        Write-Host ('  {0,-20} {1}{2}' -f $item[1], $url, $path)
    }
}
if (Test-Path 'demo-users.json') {
    Write-Host ''; Write-Host "  Users (password $password):"
    $userList = Get-Content -LiteralPath 'demo-users.json' -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($u in $userList) {
        Write-Host ('    {0,-36} {1}' -f $u.username, $u.role)
    }
}
foreach ($t in @(@('GF_SECURITY_ADMIN_USER', 'GF_SECURITY_ADMIN_PASSWORD', 'Grafana'), @('POSTGRES_USER', 'POSTGRES_PASSWORD', 'PostgreSQL'), @('RABBITMQ_DEFAULT_USER', 'RABBITMQ_DEFAULT_PASS', 'RabbitMQ'))) {
    if ($envs.ContainsKey($t[1])) {
        $user = '-'; if ($envs.ContainsKey($t[0])) { $user = $envs[$t[0]] }
        Write-Host ('  {0,-20} {1} / {2}' -f $t[2], $user, $envs[$t[1]])
    }
}
Write-Host ''
Write-Host '  Stop: .\start.ps1 -Stop  -  Status: .\start.ps1 -Status  -  Tests: .\start.ps1 -Test  -  Details: README.md'
Write-Host ''
if ($Status) { [void](Compose ps --format 'table {{.Service}}\t{{.Status}}\t{{.Ports}}') }
if ($Open -and $port) { Start-Process $url }
exit 0
