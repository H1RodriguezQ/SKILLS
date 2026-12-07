# Mide los FPS de Cities: Skylines II con PresentMon (Intel) y dice que ajustar.
# Uso: powershell -ExecutionPolicy Bypass -File rendimiento.ps1            -> espera el juego, mide hasta que se cierre y resume
#      powershell -ExecutionPolicy Bypass -File rendimiento.ps1 -Resumen   -> solo resume la ultima medicion
#      powershell -ExecutionPolicy Bypass -File rendimiento.ps1 -Csv x.csv -> resume ese archivo
param([switch]$Resumen, [string]$Csv, [int]$EsperarMin = 30)
$ErrorActionPreference = 'Stop'
$pm  = Get-ChildItem "$env:USERPROFILE\Herramientas\PresentMon\PresentMon-*-x64.exe" | Sort-Object Name | Select-Object -Last 1
$dir = "$env:USERPROFILE\Herramientas\PresentMon\sesiones"
New-Item -ItemType Directory -Force $dir | Out-Null

if (-not $Resumen -and -not $Csv) {
    if (-not $pm) { throw "Falta PresentMon en Herramientas\PresentMon" }
    $fin = (Get-Date).AddMinutes($EsperarMin)
    while (-not (Get-Process Cities2 -EA SilentlyContinue)) {
        if ((Get-Date) -gt $fin) { throw "El juego no se abrio en $EsperarMin min." }
        Start-Sleep 5
    }
    $Csv = "$dir\cs2-$(Get-Date -Format yyyyMMdd-HHmm).csv"
    # shortcut: sin admin no se puede filtrar por proceso; se graba todo y se filtra Cities2 al resumir
    # Stop-Process deja viva la sesion ETW; sin --stop_existing_session la siguiente medicion no arranca (3 dic)
    $p = Start-Process $pm.FullName -ArgumentList "--output_file `"$Csv`" --no_console_stats --session_name cs2medidor --stop_existing_session" -WindowStyle Hidden -PassThru
    while (Get-Process Cities2 -EA SilentlyContinue) { Start-Sleep 10 }
    Stop-Process $p.Id -EA SilentlyContinue
    Start-Sleep 2
    # PresentMon avisa por stderr y con 'Stop' PowerShell 5 lo vuelve error (4 dic)
    try { & $pm.FullName --session_name cs2medidor --terminate_existing_session 2>$null | Out-Null } catch {}
    if (-not (Test-Path $Csv)) { throw "PresentMon no grabo nada (sale con codigo $($p.ExitCode))." }
}
if (-not $Csv) { $Csv = (Get-ChildItem "$dir\cs2-*.csv" | Sort-Object LastWriteTime | Select-Object -Last 1).FullName }
if (-not $Csv -or -not (Test-Path $Csv)) { throw "No hay mediciones todavia." }

$f = Import-Csv $Csv | Where-Object { $_.Application -eq 'Cities2.exe' -and $_.MsBetweenPresents -ne 'NA' }
if ($f.Count -lt 30) { throw "Muy pocos cuadros medidos ($($f.Count)) en $Csv" }
$num = { param($c) $f | ForEach-Object { $v = $_.$c; if ($v -and $v -ne 'NA') { [double]$v } } }
$ms  = & $num 'MsBetweenPresents' | Sort-Object
$cpu = (& $num 'MsCPUBusy' | Measure-Object -Average).Average
$gpu = (& $num 'MsGPUBusy' | Measure-Object -Average).Average
$fps    = 1000 / ($ms | Measure-Object -Average).Average
$bajo1  = 1000 / ($ms[[int]($ms.Count * 0.99)])                       # el 1 % de cuadros mas lentos
$min    = [math]::Round((& $num 'TimeInMs' | Measure-Object -Maximum).Maximum / 60000, 1)
$freno  = if ($cpu -gt $gpu * 1.15) { 'CPU' } elseif ($gpu -gt $cpu * 1.15) { 'GPU' } else { 'ambos' }

"== $(Split-Path $Csv -Leaf) | $min min | $($ms.Count) cuadros"
"FPS medio: $([math]::Round($fps,1))  |  1 % mas lento: $([math]::Round($bajo1,1)) FPS"
"Procesador ocupado: $([math]::Round($cpu,1)) ms por cuadro  |  Grafica: $([math]::Round($gpu,1)) ms  ->  frena: $freno"
$rec = switch ($true) {
    { $freno -eq 'CPU' -and $gpu -gt 40 } { 'Van lentos LOS DOS: la grafica sola no pasa de 25 FPS. Perfil rapido (optimizar.ps1 sin -Cine) + velocidad 1-2 + menos mods.'; break }
    { $freno -eq 'CPU' }                { 'Frena el PROCESADOR (simulacion y mods): bajar graficos casi no ayuda. Jugar a velocidad 1-2, menos mods, cerrar programas.'; break }
    { $fps -lt 25 }                     { 'Frena la GRAFICA y va lento: usar el perfil rapido (optimizar.ps1 sin -Cine).'; break }
    { $fps -gt 40 -and $bajo1 -gt 25 }  { 'Sobra fuerza grafica: se puede subir calidad (optimizar.ps1 -Cine).'; break }
    default                             { 'Equilibrado: dejar como esta.' }
}
"Recomendacion: $rec"
