# Levanta todo el sistema con Docker en Windows (o en macOS/Linux con PowerShell 7) y dice como entrar.
# Equivalente a ./start.sh. Compatible con Windows PowerShell 5.1 (sin &&, ??, ?: ni ternarios).
#
#   .\start.ps1            construye y levanta todo, espera a que este sano y muestra URLs, usuarios y claves
#   .\start.ps1 -Abrir     ademas abre la aplicacion en el navegador
#   .\start.ps1 -Rapido    no reconstruye las imagenes (mas rapido si no cambiaste codigo)
#   .\start.ps1 -Estado    solo muestra como entrar y el estado de cada servicio
#   .\start.ps1 -Probar    corre las pruebas y el humo DENTRO de Docker (perfil "pruebas")
#   .\start.ps1 -Detener   detiene todo (los datos se conservan; para borrarlos: docker compose down -v)
#
# Si Windows bloquea el script: powershell -ExecutionPolicy Bypass -File .\start.ps1   (o doble clic en start.cmd)
[CmdletBinding()]
param([switch]$Abrir, [switch]$Rapido, [switch]$Estado, [switch]$Probar, [switch]$Detener)

$ErrorActionPreference = 'Stop'
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }
Set-Location -LiteralPath $PSScriptRoot

function Ok([string]$m)   { Write-Host "  OK  $m" -ForegroundColor Green }
function Paso([string]$m) { Write-Host "  ->  $m" -ForegroundColor Cyan }
function Mal([string]$m)  { Write-Host "  X   $m" -ForegroundColor Red; exit 1 }

# docker compose devuelve texto por stderr aunque funcione: no dejar que eso detenga el script
function Compose {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    & docker compose @args | Out-Host
    $code = $LASTEXITCODE; $ErrorActionPreference = $prev
    return $code
}
function ComposeSalida {
    $prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
    $out = & docker compose @args 2>$null
    $ErrorActionPreference = $prev
    return ($out -join "`n")
}
function LeerJsonVarios([string]$texto) {
    # docker compose ps --format json: un arreglo (versiones viejas) o un objeto por linea (nuevas)
    $t = $texto.Trim()
    if (-not $t) { return @() }
    if ($t.StartsWith('[')) { $arr = $t | ConvertFrom-Json; return @($arr | ForEach-Object { $_ }) }
    $r = @()
    foreach ($l in ($t -split "`r?`n")) { if ($l.Trim()) { $r += ($l | ConvertFrom-Json) } }
    return $r
}

# 0. Docker presente, corriendo y con contenedores Linux
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) { Mal 'Falta Docker: instala Docker Desktop (https://www.docker.com/products/docker-desktop/).' }
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
$os = & docker info --format '{{.OSType}}' 2>$null; $codigo = $LASTEXITCODE
$ErrorActionPreference = $prev
if ($codigo -ne 0) { Mal 'Docker no esta corriendo: abre Docker Desktop, espera a que diga "Engine running" y vuelve a intentar.' }
if ("$os".Trim() -ne 'linux') { Mal 'Docker Desktop esta en modo "Windows containers": clic derecho en el icono de Docker > "Switch to Linux containers".' }
$prev = $ErrorActionPreference; $ErrorActionPreference = 'Continue'
& docker compose version *> $null; $codigo = $LASTEXITCODE
$ErrorActionPreference = $prev
if ($codigo -ne 0) { Mal 'Falta docker compose v2 (viene con Docker Desktop actualizado).' }

if ($Detener) {
    Paso 'Deteniendo...'
    if ((Compose down) -eq 0) { Ok 'Detenido (los datos se conservan).' }
    exit 0
}

if ($Probar) {
    Paso 'Corriendo pruebas y humo dentro de Docker (perfil pruebas)'
    $c = Compose --profile pruebas run --rm --build pruebas
    if ($c -eq 0) { Ok 'Pruebas y humo en verde' } else { Mal "Fallaron las pruebas (codigo $c). Detalle arriba." }
    exit 0
}

if (-not $Estado) {
    # 1. .env: claves de la demo 123456; los secretos de maquina se generan al azar
    if (-not (Test-Path '.env')) {
        Paso 'Creando .env'
        if (Test-Path '.env.example') {
            $rng = New-Object System.Security.Cryptography.RNGCryptoServiceProvider
            $lineas = foreach ($l in (Get-Content -LiteralPath '.env.example' -Encoding UTF8)) {
                if ($l -match '^\s*([A-Za-z_][A-Za-z0-9_]*)\s*=\s*(.*)$') {
                    $k = $Matches[1]; $v = $Matches[2].Trim()
                    $esSecreto = $k -match '(SECRET|SECRETO|TOKEN|KEY|LLAVE)' -and $k -notmatch 'DEMO_CLAVE|POSTGRES_PASSWORD'
                    $vacio = (-not $v) -or ($v -match '^(cambiar|CAMBIAR|changeme|<.*>|generar|GENERAR)')
                    if ($esSecreto -and $vacio) {
                        $b = New-Object byte[] 32; $rng.GetBytes($b)
                        "$k=" + (($b | ForEach-Object { $_.ToString('x2') }) -join '')
                    } else { $l }
                } else { $l }
            }
            # sin BOM y con LF, igual que el .env que genera start.sh en macOS
            $texto = ($lineas -join "`n") + "`n"
            [System.IO.File]::WriteAllText((Join-Path $PSScriptRoot '.env'), $texto, (New-Object System.Text.UTF8Encoding($false)))
            Ok '.env listo'
        } else { Paso 'Sin .env.example: se usan los valores del compose' }
    }
    # 2. levantar (el frontend se compila DENTRO de Docker: no hace falta Node en Windows)
    Paso 'Levantando los servicios (la primera vez tarda unos minutos)'
    if ($Rapido) { $c = Compose up -d } else { $c = Compose up -d --build }
    if ($c -ne 0) { Mal 'Fallo docker compose up. Si dice "port is already allocated" o "access permissions", cambia el puerto en .env (WEB_PUERTO) y vuelve a intentar.' }
    # 3. esperar a que todo este sano (maximo 3 minutos)
    Paso 'Esperando a que todos los servicios esten sanos'
    $pendientes = 1
    for ($i = 0; $i -lt 90; $i++) {
        $svc = @(LeerJsonVarios (ComposeSalida ps --format json))
        $pendientes = @($svc | Where-Object { $_.State -ne 'running' -or ($_.Health -and $_.Health -ne 'healthy') }).Count
        if ($svc.Count -gt 0 -and $pendientes -eq 0) { break }
        Start-Sleep -Seconds 2
    }
    if ($pendientes -eq 0) { Ok 'Todo sano' } else { Paso "Aun hay $pendientes servicio(s) arrancando: revisa con docker compose ps" }
}

# 4. como entrar
$cfg = ComposeSalida config --format json | ConvertFrom-Json
$puerto = $null; $envs = @{}
foreach ($s in $cfg.services.PSObject.Properties) {
    foreach ($p in @($s.Value.ports)) { if ($p -and $p.published -and -not $puerto) { $puerto = "$($p.published)" } }
    if ($s.Value.environment) { foreach ($e in $s.Value.environment.PSObject.Properties) { $envs[$e.Name] = "$($e.Value)" } }
}
if ($puerto) { $url = "http://localhost:$puerto" } else { $url = '(sin puerto publicado)' }
$clave = '123456'; if ($envs.ContainsKey('DEMO_CLAVE')) { $clave = $envs['DEMO_CLAVE'] }
$cfgTexto = $cfg | ConvertTo-Json -Depth 20 -Compress
Write-Host ''
Write-Host "  Abre $url" -ForegroundColor White
foreach ($par in @(@('/sim/', 'panel del simulador'), @('/grafana/', 'Grafana'), @('/health', 'salud'), @('/metrics', 'metricas'))) {
    $ruta = $par[0]
    if ($puerto -and ($ruta -eq '/health' -or $ruta -eq '/metrics' -or $cfgTexto.Contains($ruta.Trim('/')))) {
        Write-Host ('  {0,-20} {1}{2}' -f $par[1], $url, $ruta)
    }
}
if (Test-Path 'usuarios-demo.json') {
    Write-Host ''; Write-Host "  Usuarios (clave $clave):"
    $lista = Get-Content -LiteralPath 'usuarios-demo.json' -Raw -Encoding UTF8 | ConvertFrom-Json
    foreach ($u in $lista) {
        Write-Host ('    {0,-36} {1}' -f $u.usuario, $u.rol)
    }
}
foreach ($t in @(@('GF_SECURITY_ADMIN_USER', 'GF_SECURITY_ADMIN_PASSWORD', 'Grafana'), @('POSTGRES_USER', 'POSTGRES_PASSWORD', 'PostgreSQL'), @('RABBITMQ_DEFAULT_USER', 'RABBITMQ_DEFAULT_PASS', 'RabbitMQ'))) {
    if ($envs.ContainsKey($t[1])) {
        $usr = '-'; if ($envs.ContainsKey($t[0])) { $usr = $envs[$t[0]] }
        Write-Host ('  {0,-20} {1} / {2}' -f $t[2], $usr, $envs[$t[1]])
    }
}
Write-Host ''
Write-Host '  Detener: .\start.ps1 -Detener  -  Estado: .\start.ps1 -Estado  -  Pruebas: .\start.ps1 -Probar  -  Detalle: README.md'
Write-Host ''
if ($Estado) { [void](Compose ps --format 'table {{.Service}}\t{{.Status}}\t{{.Ports}}') }
if ($Abrir -and $puerto) { Start-Process $url }
exit 0
