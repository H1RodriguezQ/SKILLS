# "RAM inteligente" para Cities: Skylines II: espera el juego, cierra lo que sobra y, si la RAM se acaba,
# saca de la memoria a los demas programas (Claude, Windows...) para que el juego no se cuelgue.
# Uso: powershell -ExecutionPolicy Bypass -File modo-juego.ps1            -> espera el juego (hasta 24 h) y lo cuida hasta que se cierre
#      powershell -ExecutionPolicy Bypass -File modo-juego.ps1 -Probar    -> solo libera RAM una vez y dice cuanto
param([switch]$Probar, [int]$EsperarMin = 1440, [double]$MinimoGB = 1.5,
      [string[]]$Cerrar = @('chrome', 'msedge', 'ChatGPT', 'Spotify'))
$ErrorActionPreference = 'Stop'
Add-Type -Namespace W -Name Psapi -MemberDefinition '[DllImport("psapi.dll")] public static extern bool EmptyWorkingSet(IntPtr h);'

function Libre { [math]::Round((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory / 1MB, 2) }
# Pasa al disco la memoria que los otros programas no estan usando; se recupera sola si la piden. Al juego no lo toca.
function Liberar {
    $antes = Libre
    foreach ($p in Get-Process | Where-Object { $_.ProcessName -ne 'Cities2' -and $_.Id -ne $PID }) {
        try { [void][W.Psapi]::EmptyWorkingSet($p.Handle) } catch {}   # los de sistema no dejan: se saltan
    }
    "$(Get-Date -Format HH:mm:ss) RAM libre: $antes GB -> $(Libre) GB"
}

if ($Probar) { Liberar; return }

$fin = (Get-Date).AddMinutes($EsperarMin)
while (-not (Get-Process Cities2 -EA SilentlyContinue)) {
    if ((Get-Date) -gt $fin) { "El juego no se abrio en $EsperarMin min."; return }
    Start-Sleep 5
}
# Cierra con aviso normal (como darle a la X): Chrome recupera sus pestanas al abrirlo de nuevo.
foreach ($n in $Cerrar) { Get-Process $n -EA SilentlyContinue | ForEach-Object { [void]$_.CloseMainWindow() } }
Start-Sleep 8
Get-Process $Cerrar -EA SilentlyContinue | Stop-Process -Force -EA SilentlyContinue   # los que quedan en segundo plano
"$(Get-Date -Format HH:mm:ss) Juego abierto: cerrados $($Cerrar -join ', ')"
Liberar

$veces = 0
while (Get-Process Cities2 -EA SilentlyContinue) {
    if ((Libre) -lt $MinimoGB) {
        Liberar; $veces++
        if ((Libre) -lt 0.7) { [Console]::Beep(880, 300); [Console]::Beep(660, 300) }   # aun sin RAM: guarda la partida ya
    }
    Start-Sleep 15
}
"$(Get-Date -Format HH:mm:ss) Juego cerrado. Libere RAM $veces veces."
