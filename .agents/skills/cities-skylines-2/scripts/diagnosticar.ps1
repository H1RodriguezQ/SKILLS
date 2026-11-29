# Resume los errores de la ultima partida de Cities: Skylines II, agrupados por mod/asset culpable.
# Uso: powershell -ExecutionPolicy Bypass -File diagnosticar.ps1 [-Anterior]
param([switch]$Anterior)
$dir = "$env:USERPROFILE\AppData\LocalLow\Colossal Order\Cities Skylines II"
$log = if ($Anterior) { "$dir\Player-prev.log" } else { "$dir\Player.log" }
if (-not (Test-Path $log)) { throw "No encuentro $log" }
$l = Get-Content $log

$ver = ($l | Select-String 'Game version:' | Select-Object -First 1).Line
$mapa = (Select-String "$dir\Logs\SceneFlow.log" -Pattern "Starting game from '([^(]+)" -EA SilentlyContinue | Select-Object -Last 1 | ForEach-Object { $_.Matches[0].Groups[1].Value })
$mods = (Select-String "$dir\Logs\Modding.log" -Pattern '^\s+- .* v[\d\.]+ \(\d+\)' -EA SilentlyContinue | Select-Object -Expand Line -Unique).Count
"== $ver | Mapa: $(if (-not $Anterior -and "$mapa".Trim(" '")) { "$mapa".Trim(" '") } else { '?' }) | Mods cargados: $(if ($Anterior) { '?' } else { $mods })"
# Mods que piden otra version del juego = el juego esta desactualizado (causa de muchos errores en cadena)
$l | Select-String 'Supported version is ([\d\.]+f\d)' | Select-Object -First 1 | ForEach-Object {
    "!! Hay mods hechos para la version $($_.Matches.Groups[1].Value). Actualiza el juego primero." }
# El mapa/partida se guardo en una version mas nueva: carga plano y revienta en PostDeserialize
$l | Select-String 'Unknown format tag: (\w+)' | Select-Object -First 1 | ForEach-Object {
    "!! El mapa o partida se hizo en una version mas nueva del juego ($($_.Matches.Groups[1].Value)). Sale plano: usa otro mapa." }

$cerroBien = [bool]($l | Select-String 'ALLOC_TYPETREE' | Select-Object -First 1)
$abierto = -not $Anterior -and (Get-Process Cities2 -ErrorAction SilentlyContinue)
if (-not $cerroBien -and -not $abierto) { "!! El registro se corta de golpe: el juego se colgo o se cerro mal ($($l.Count) lineas). Sin errores NO significa que cargo bien." }
if ($l | Select-String 'Could not resolve host' -Quiet) { "!! Hubo fallos de internet (DNS) en esta partida." }

$res = for ($i = 0; $i -lt $l.Count; $i++) {
    if ($l[$i] -notmatch '\[(CRITICAL|ERROR)\]') { continue }
    $nivel = $Matches[1]
    $bloque = ($l[$i..([Math]::Min($i + 15, $l.Count - 1))]) -join "`n"
    # Culpable: asset roto, o el primer namespace de la traza que no es del juego/Unity/.NET
    if ($l[$i] -match 'initializing prefab: ([^(]+)') { $culpable = "Asset: $($Matches[1].Trim())" }
    elseif ($bloque -match '(?m)^\s+at (?!Game\.|Unity|System\.|Colossal\.|Mono\.)([A-Za-z_][\w]*)\.') { $culpable = "Mod: $($Matches[1])" }
    elseif ($l[$i] -match '^\[([^\]]+)\] \[') { $culpable = "Mod: $($Matches[1])" }
    else { $culpable = 'Desconocido' }
    $msg = ($l[$i] -replace '^.*?\[(CRITICAL|ERROR)\]\s*', '')
    [pscustomobject]@{ Nivel = $nivel; Culpable = $culpable; Mensaje = $msg.Substring(0, [Math]::Min(150, $msg.Length)) }
}

if (-not $res) { "No hay [ERROR] ni [CRITICAL] en el registro. $(if (-not $cerroBien) { 'No confirma que funcione bien.' })"; return }
$res | Group-Object Nivel, Culpable | Sort-Object @{ e = { $_.Group[0].Nivel -eq 'CRITICAL' }; Descending = $true }, @{ e = 'Count'; Descending = $true } |
    ForEach-Object { [pscustomobject]@{ Nivel = $_.Group[0].Nivel; Veces = $_.Count; Culpable = $_.Group[0].Culpable; Ejemplo = $_.Group[0].Mensaje } } |
    Format-Table -AutoSize -Wrap | Out-String -Width 220
"CRITICAL = rompe la partida (desactivar ese mod).  ERROR de Asset = ese edificio no aparece, no es grave."
