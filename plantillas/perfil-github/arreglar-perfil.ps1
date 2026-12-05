# Arregla el perfil de GitHub de Henry: descripciones, enlaces y temas de los repos,
# GitHub Pages del portafolio, README del perfil y datos del perfil.
# Uso (PowerShell):  powershell -ExecutionPolicy Bypass -File .\arreglar-perfil.ps1
# Necesita: gh instalado y con sesión iniciada (gh auth login).

$u = 'H1RodriguezQ'
$portafolio = 'https://h1rodriguezq.github.io/portafolio/'
$linkedin = 'https://www.linkedin.com/in/henry-rodr%C3%ADguez-95492b268/'

function Paso($texto) { Write-Host "`n==> $texto" -ForegroundColor Yellow }
function Bien($texto) { Write-Host "    OK  $texto" -ForegroundColor Green }
function Mal($texto)  { Write-Host "    !!  $texto" -ForegroundColor Red }

gh auth status *> $null
if ($LASTEXITCODE -ne 0) { Mal 'gh no tiene sesión. Ejecuta: gh auth login'; exit 1 }

# ---------- 1. Descripción, enlace y temas de cada repo ----------
Paso 'Descripciones, enlaces y temas de los repos'
$repos = @(
  @{ n='Apolo_Udes'; d='Control de acceso con código QR para las ceremonias de grado de la UDES · Flutter + Firebase · Proyecto de grado'; h='https://apolo-udes.web.app'; t=@('flutter','dart','firebase','firestore','qr-code') },
  @{ n='tauros-barberia-app'; d='Agendamiento de citas en línea para una barbería de Bucaramanga, con panel de administración'; h='https://tauros-barberia-app.vercel.app'; t=@('javascript','vercel','agendamiento','responsive') },
  @{ n='sismos-santander'; d='Riesgo sísmico de los municipios de Santander con datos del SGC, DANE y UNGRD · scikit-learn, XGBoost, aprendizaje por refuerzo y Streamlit'; h=''; t=@('python','machine-learning','xgboost','streamlit','reinforcement-learning') },
  @{ n='Ahorcado-capitales'; d='Juego del ahorcado con las 32 capitales de Colombia, por regiones y niveles'; h='https://ahorcadocapitales.vercel.app'; t=@('javascript','juego','colombia','vercel') },
  @{ n='TiendasGorras'; d='CAPS Store: tienda en línea de gorras con carrito, favoritos, filtros y checkout · HTML, CSS, JavaScript y Bootstrap 5'; h=($portafolio + 'caps-3d/index.html'); t=@('javascript','bootstrap5','ecommerce','threejs') },
  @{ n='crud-estudiantes'; d='App web para registrar, consultar, editar y eliminar estudiantes, con validación y localStorage'; h=''; t=@('javascript','crud','localstorage') },
  @{ n='newton-raphson'; d='Método numérico de Newton-Raphson en Python, con verificación gráfica en GeoGebra'; h=''; t=@('python','metodos-numericos','newton-raphson') },
  @{ n='portafolio'; d='Portafolio 3D de Henry Rodríguez Quintero: miles de partículas que cambian de forma al hacer scroll · Three.js'; h=$portafolio; t=@('portfolio','threejs','webgl','javascript') }
)
foreach ($r in $repos) {
  $args_ = @('repo','edit',"$u/$($r.n)",'--description',$r.d)
  if ($r.h) { $args_ += @('--homepage',$r.h) }
  foreach ($t in $r.t) { $args_ += @('--add-topic',$t) }
  gh @args_ *> $null
  if ($LASTEXITCODE -eq 0) { Bien $r.n } else { Mal "$($r.n) (¿existe el repo con ese nombre?)" }
}

# ---------- 2. GitHub Pages para el portafolio ----------
Paso 'GitHub Pages del portafolio'
gh api "repos/$u/portafolio/pages" *> $null
if ($LASTEXITCODE -eq 0) { Bien 'ya estaba activo' }
else {
  gh api -X POST "repos/$u/portafolio/pages" -f 'source[branch]=main' -f 'source[path]=/' *> $null
  if ($LASTEXITCODE -eq 0) { Bien "activado: $portafolio (tarda 1-2 min)" } else { Mal 'no se pudo; hazlo en Settings -> Pages -> main / (root)' }
}

# ---------- 3. README del perfil (repo especial con tu mismo nombre) ----------
Paso 'README del perfil'
gh repo view "$u/$u" *> $null
if ($LASTEXITCODE -ne 0) {
  gh repo create $u --public --description 'Perfil de Henry Rodríguez Quintero' *> $null
  if ($LASTEXITCODE -eq 0) { Bien "repo $u/$u creado" } else { Mal 'no se pudo crear el repo del perfil'; }
}
$tmp = Join-Path $env:TEMP 'readme-perfil.md'
Invoke-WebRequest 'https://raw.githubusercontent.com/H1RodriguezQ/SKILLS/main/plantillas/perfil-github/README.md' -OutFile $tmp -UseBasicParsing
$b64 = [Convert]::ToBase64String([IO.File]::ReadAllBytes($tmp))
$sha = gh api "repos/$u/$u/contents/README.md" --jq .sha 2>$null
$cargar = @('api','-X','PUT',"repos/$u/$u/contents/README.md",'-f','message=Perfil de GitHub','-f',"content=$b64")
if ($LASTEXITCODE -eq 0 -and $sha) { $cargar += @('-f',"sha=$sha") }
gh @cargar *> $null
if ($LASTEXITCODE -eq 0) { Bien "README publicado: https://github.com/$u" } else { Mal 'no se pudo subir el README' }

# ---------- 4. Nombre, bio, sitio, ubicación y LinkedIn ----------
Paso 'Datos del perfil (pide permiso extra la primera vez)'
gh auth refresh -h github.com -s user
gh api -X PATCH user -f name='Henry Rodríguez Quintero' -f bio='Ingeniero de Software (UDES) · Apps con Flutter y Firebase, sitios web y ciencia de datos' -f blog=$portafolio -f location='Bucaramanga, Colombia' *> $null
if ($LASTEXITCODE -eq 0) { Bien 'nombre, bio, sitio y ubicación' } else { Mal 'hazlo a mano en https://github.com/settings/profile' }
gh api -X POST user/social_accounts -f "account_urls[]=$linkedin" *> $null
if ($LASTEXITCODE -eq 0) { Bien 'LinkedIn agregado' } else { Mal 'agrega LinkedIn a mano en https://github.com/settings/profile' }

Paso 'Falta hacer a mano (GitHub no deja hacerlo por comando)'
Write-Host '    1. Zona horaria: https://github.com/settings/profile -> "Display current local time" -> (UTC-05:00) Bogota'
Write-Host '    2. En tu perfil -> Customize your pins: Apolo_Udes, portafolio, tauros-barberia-app, sismos-santander, Ahorcado-capitales, TiendasGorras'
Write-Host "`nListo. Abre https://github.com/$u" -ForegroundColor Cyan
