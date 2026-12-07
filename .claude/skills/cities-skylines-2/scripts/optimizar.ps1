# Deja Cities: Skylines II en graficos rapidos para el PC de Henry
# (Ryzen 7 7735HS + Radeon 680M integrada, 4 GB de video compartido, 20 GB RAM).
# Uso:  powershell -ExecutionPolicy Bypass -File optimizar.ps1            -> aplica
#       powershell -ExecutionPolicy Bypass -File optimizar.ps1 -Restaurar -> vuelve a la copia anterior
#       powershell -ExecutionPolicy Bypass -File optimizar.ps1 -Cine      -> perfil cine (se ve mejor, menos FPS)
#       powershell -ExecutionPolicy Bypass -File optimizar.ps1 -Medio     -> intermedio (TAA + resolucion automatica)
param([switch]$Restaurar, [switch]$Cine, [switch]$Medio, [string]$Archivo)  # -Archivo: solo para probar sobre una copia
$ErrorActionPreference = 'Stop'

$file = if ($Archivo) { $Archivo } else { "$env:USERPROFILE\AppData\LocalLow\Colossal Order\Cities Skylines II\Settings.coc" }
$dir  = Split-Path $file
if (-not (Test-Path $file)) { throw "No encuentro $file. Abre el juego una vez y cierralo." }
# El juego reescribe Settings.coc al cerrarse: si esta abierto, nuestros cambios se pierden.
if (-not $Archivo -and (Get-Process Cities2 -ErrorAction SilentlyContinue)) { throw "Cierra Cities: Skylines II primero y vuelve a correr esto." }

if ($Restaurar) {
    $bak = Get-ChildItem "$dir\Settings.coc.bak-*" | Sort-Object LastWriteTime -Descending | Select-Object -First 1
    if (-not $bak) { throw "No hay copia de seguridad para restaurar." }
    Copy-Item $bak.FullName $file -Force
    "Restaurado desde $($bak.Name)"; return
}

Copy-Item $file "$file.bak-$(Get-Date -Format yyyyMMdd-HHmmss)"
$txt = [IO.File]::ReadAllText($file)

# Cambia "clave": valor dentro del bloque { ... "@type": "Game.Settings.<tipo>" }
function Set-Val([string]$tipo, [string]$clave, [string]$valor) {
    $bloque = '\{[^{}]*?"@type": "Game\.Settings\.' + $tipo + '"'
    $m = [regex]::Match($script:txt, $bloque)
    if (-not $m.Success) { Write-Warning "No esta el bloque $tipo (se omite)"; return }
    $nuevo = [regex]::Replace($m.Value, '("' + $clave + '": )[^,\r\n]+', '${1}' + $valor)
    $script:txt = $script:txt.Remove($m.Index, $m.Length).Insert($m.Index, $nuevo)
}

# Lo que mas FPS cuesta en una grafica integrada -> apagado
Set-Val 'VolumetricsQualitySettings'   'enabled' 'false'
Set-Val 'SSAOQualitySettings'          'enabled' 'false'
Set-Val 'SSRQualitySettings'           'enabled' 'false'
Set-Val 'SSGIQualitySettings'          'enabled' 'false'
Set-Val 'DepthOfFieldQualitySettings'  'enabled' 'false'
Set-Val 'MotionBlurQualitySettings'    'enabled' 'false'
Set-Val 'FogQualitySettings'           'enabled' 'false'
Set-Val 'CloudsQualitySettings'        'volumetricCloudsEnabled' 'false'
Set-Val 'CloudsQualitySettings'        'distanceCloudsEnabled' 'false'
# Bordes: FXAA es el antialias mas barato; sin MSAA en contornos
Set-Val 'AntiAliasingQualitySettings'  'antiAliasingMethod' '"FXAA"'
Set-Val 'AntiAliasingQualitySettings'  'outlinesMSAA' '"None"'
# Resolucion dinamica con FSR 1 a 50 %: la mayor ganancia de FPS
Set-Val 'DynamicResolutionScaleSettings' 'enabled' 'true'
Set-Val 'DynamicResolutionScaleSettings' 'upscaleFilter' '"EdgeAdaptiveScaling"'
Set-Val 'DynamicResolutionScaleSettings' 'minScale' '0.5'
# Sombras bajas (sin ellas la ciudad se ve plana)
Set-Val 'ShadowsQualitySettings'       'directionalShadowResolution' '512'
Set-Val 'ShadowsQualitySettings'       'terrainCastShadows' 'false'
# Menos detalle a lo lejos y menos luces: alivia los 4 GB de video
Set-Val 'LevelOfDetailQualitySettings' 'levelOfDetail' '0.25'
Set-Val 'LevelOfDetailQualitySettings' 'maxLightCount' '512'
Set-Val 'LevelOfDetailQualitySettings' 'meshMemoryBudget' '512'
Set-Val 'LevelOfDetailQualitySettings' 'lodCrossFade' 'false'
Set-Val 'TextureQualitySettings'       'mipbias' '2'
Set-Val 'WaterQualitySettings'         'waterflow' 'false'

if ($Medio) {
    # Perfil medio: el rapido + lo que mas quita grano (TAA) + resolucion automatica. 3 dic: Cine daba GPU 136 ms/cuadro en Hedley.
    Set-Val 'AntiAliasingQualitySettings'  'antiAliasingMethod' '"TAA"'
    Set-Val 'DynamicResolutionScaleSettings' 'isAdaptive' 'true'             # sube/baja la resolucion segun FPS
    Set-Val 'ShadowsQualitySettings'       'directionalShadowResolution' '1024'
    Set-Val 'LevelOfDetailQualitySettings' 'levelOfDetail' '0.4'
    Set-Val 'LevelOfDetailQualitySettings' 'maxLightCount' '1024'
    Set-Val 'TextureQualitySettings'       'mipbias' '1'
}
if ($Cine) {
    # Perfil cine: menos grano y mas profundidad, a costa de FPS. Memoria de mallas moderada (la RAM ya va justa).
    Set-Val 'AntiAliasingQualitySettings'  'antiAliasingMethod' '"TAA"'      # quita el parpadeo de arboles y bordes
    Set-Val 'DynamicResolutionScaleSettings' 'minScale' '0.75'               # 50 % = imagen granulada
    Set-Val 'SSAOQualitySettings'          'enabled' 'true'                  # sombra de contacto: volumen en edificios
    Set-Val 'FogQualitySettings'           'enabled' 'true'                  # bruma a lo lejos
    Set-Val 'CloudsQualitySettings'        'distanceCloudsEnabled' 'true'
    Set-Val 'ShadowsQualitySettings'       'directionalShadowResolution' '2048'
    Set-Val 'ShadowsQualitySettings'       'terrainCastShadows' 'true'
    Set-Val 'LevelOfDetailQualitySettings' 'levelOfDetail' '0.6'
    Set-Val 'LevelOfDetailQualitySettings' 'maxLightCount' '2048'          # luces de noche
    Set-Val 'LevelOfDetailQualitySettings' 'meshMemoryBudget' '1024'
    Set-Val 'LevelOfDetailQualitySettings' 'lodCrossFade' 'true'
    Set-Val 'TextureQualitySettings'       'mipbias' '0'                     # texturas nitidas
    Set-Val 'WaterQualitySettings'         'waterflow' 'true'
}

[IO.File]::WriteAllText($file, $txt, (New-Object Text.UTF8Encoding $false))

# Comprobacion: los valores clave quedaron escritos
$check = [IO.File]::ReadAllText($file)
$apagados = if ($Cine) { 'SSR','Volumetrics','DepthOfField','MotionBlur' } else { 'SSAO','SSR','Volumetrics','DepthOfField','MotionBlur' }
if (($Cine -or $Medio) -and $check -notmatch '"antiAliasingMethod": "TAA"') { throw "Fallo el perfil; usa -Restaurar" }
foreach ($t in $apagados) {
    if ($check -notmatch ('"enabled": false,[^{}]*?"@type": "Game\.Settings\.' + $t)) { throw "Fallo al apagar $t; usa -Restaurar" }
}
"Listo. Graficos $(if ($Cine) { 'cine' } elseif ($Medio) { 'intermedios' } else { 'rapidos' }) aplicados. Copia de seguridad guardada junto a Settings.coc."
