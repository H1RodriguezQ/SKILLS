---
name: cities-skylines-2
description: Hace que Cities Skylines 2 (CS2) corra rápido en el PC de Henry y diagnostica sus errores. Úsala cuando Henry diga "cities skylines va lento", "se traba", "pocos FPS", "optimiza el juego", "que corra bien", "el mapa sale plano", "qué error tira el juego", "se cierra / crashea", "no carga la partida", o mencione mods de CS2.
---

# Cities: Skylines II — rápido y sin errores

PC de Henry: Ryzen 7 7735HS con **Radeon 680M integrada** (10 GB de video segun el juego, compartidos con la RAM), 20 GB de RAM, SSD.
Es una gráfica integrada: el juego nunca va a ir en "Alto". La meta realista es 25–40 FPS en ciudad pequeña/media.

Carpeta del juego (datos): `%USERPROFILE%\AppData\LocalLow\Colossal Order\Cities Skylines II\`
- `Settings.coc` → configuración gráfica (texto, se puede editar con el juego **cerrado**)
- `Player.log` → registro de la última partida (`Player-prev.log` = la anterior)
- `Logs\` → registros de cada mod (`Modding.log` lista los mods cargados)

## 1. Si pide que corra mejor
1. Verifica que el juego esté cerrado: `Get-Process Cities2 -EA SilentlyContinue`. Si está abierto, pídele que lo cierre (el juego sobrescribe la configuración al salir).
2. Aplica la configuración rápida (hace copia de seguridad sola):
   ```powershell
   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Desktop\Claude\.claude\skills\cities-skylines-2\scripts\optimizar.ps1"
   ```
   Apaga: niebla volumétrica, SSAO, reflejos, SSGI, desenfoque de profundidad y de movimiento, nubes, flujo del agua, MSAA de contornos. Deja FXAA, resolución dinámica FSR al 50 %, sombras 512, detalle 0.25, máx. 512 luces.
   Para deshacer: el mismo comando con `-Restaurar`.
3. Dile a Henry estos pasos que tiene que hacer él (no se pueden por script):
   - **Portátil enchufado** y Windows en modo **Máximo rendimiento** (Configuración → Sistema → Energía). Ojo: este PC tenía "Mejor eficiencia" al estar enchufado (`ActiveOverlayAcPowerScheme` = 961cc777…). `powercfg /overlaysetactive ded574b5-45a0-4f42-8737-46345c09c238` solo cambia la fuente actual (batería o cargador). Inicio de Windows aligerado el 3 dic; detalles y cómo revertir en `Desktop\Claude\respaldos-pc\LEEME.txt`.
   - **Cerrar todo** antes de jugar: navegador, Claude, Discord. Con 180+ mods el juego se come la RAM.
   - En el juego: Opciones → Gráficos → **Limitar FPS a 30** y **VSync apagado**. Un límite estable se siente mejor que saltos de 20 a 45.
   - Jugar en **Ventana sin bordes / Pantalla completa** a la resolución nativa (1920×1200); la resolución dinámica ya baja la carga.
4. **Mods = lo que más pesa.** Mira cuántos hay:
   ```powershell
   (Select-String "$env:USERPROFILE\AppData\LocalLow\Colossal Order\Cities Skylines II\Logs\Modding.log" -Pattern '^\s+- .* v[\d\.]+ \(\d+\)' | Select -Expand Line -Unique).Count
   ```
   Si son más de ~80, recomiéndale crear un **playset** liviano en Paradox Mods solo con lo que usa de verdad (mapas y edificios de assets pesan mucho más que los mods de herramientas). Nunca borres mods tú: él decide cuáles quita.
5. **Si pide que se vea mejor / "cine" / realista** (imagen granulada): mismo comando con `-Cine`. Pone TAA (en esta versión el valor es `"TAA"`), resolución mínima 75 %, SSAO, bruma, sombras 2048, mipbias 0. Cuesta FPS y algo de RAM; para volver al rápido, correr sin `-Cine`. Para fotos/videos: Modo foto del juego (profundidad de campo, hora del día).
6. **Medir FPS y ajustar con datos** (lo que Henry llama "IA que aprende"): `scripts\rendimiento.ps1` espera el juego, graba con PresentMon (Intel, firmado, en `Herramientas\PresentMon`, funciona sin admin) hasta que se cierra y resume FPS medio, el 1 % más lento y si frena CPU o GPU, con recomendación. Lánzalo en segundo plano antes de que juegue; `-Resumen` relee la última sesión. Si frena CPU, no subas ni bajes gráficos: el problema son la simulación y los mods. Compara sesiones antes de cambiar el perfil.
   - Arranque: `SceneFlow.log` → `GameManager initialized! (N ms)` = tiempo hasta el menú. 3 dic 2026: 622 778 ms (10,4 min) con 164 mods; en el menú, 10 FPS limitado por CPU.
   - Resolución dinámica automática = `"isAdaptive": true` en `DynamicResolutionScaleSettings` (en el menú: Escala de resolución dinámica → Automática).
   - 4 dic 2026, perfil Medio + 152 mods: 32 FPS medio, frena CPU. **Se colgó por RAM** (juego 14,3 GB, 0,4 GB libres → "no responde" → escritorio). Los mods activos pesan 30 GB; 5 packs de región = 21 GB, pero a Henry le gustan: no proponer quitarlos. RAM: 8 + 16 GB DDR5-5600.
8. **RAM ("que la RAM sea inteligente"):** `scripts\modo-juego.ps1` en segundo plano antes de jugar: al abrir el juego cierra Chrome/Edge/ChatGPT/Spotify, y si quedan < 1,5 GB libres vacía la memoria de los otros programas (`EmptyWorkingSet`, el juego no se toca); pita si aun así baja de 0,7 GB (= guardar ya). `-Probar` libera una vez (probado: +2,1 GB). Claude abierto usa ~4,5 GB.
7. Si sigue lento con ciudad grande: es la CPU simulando (no la gráfica). Bajar la velocidad del juego a ▶ o ▶▶ ayuda más que cualquier gráfico.

## 2. Si pide "qué error tira" / el mapa sale raro / se cierra / pega un error
0. **Primero corre el diagnóstico automático** (agrupa errores por mod culpable, CRITICAL arriba, y avisa si el juego está desactualizado para los mods). `-Anterior` revisa la partida de antes:
   ```powershell
   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Desktop\Claude\.claude\skills\cities-skylines-2\scripts\diagnosticar.ps1"
   ```
   Si sale "Hay mods hechos para la versión X": esa es la causa raíz; los demás errores suelen ser en cadena.
   Si Henry pega un error a mano, busca en la traza el primer nombre que no sea `Game.`, `Unity`, `System.`, `Colossal.` → ese es el mod.
1. Si hace falta más detalle, busca errores en el último registro:
   ```powershell
   $p="$env:USERPROFILE\AppData\LocalLow\Colossal Order\Cities Skylines II\Player.log"
   Select-String $p -Pattern '\[CRITICAL\]|\[ERROR\]|Exception' | Select -Last 40 | % { $_.Line.Substring(0,[Math]::Min(260,$_.Line.Length)) }
   ```
2. Los `[CRITICAL]` son los que rompen la partida. En la traza busca el nombre del mod (p. ej. `Better_Bulldozer.Systems...`) — ese es el culpable.
3. Qué mapa o partida cargó: `Select-String "$env:USERPROFILE\AppData\LocalLow\Colossal Order\Cities Skylines II\Logs\SceneFlow.log" -Pattern 'Starting game from'`
4. `[ERROR] Error when initializing prefab: <nombre>` = un edificio/asset roto: solo no aparece, no es grave.
5. Explícale en palabras simples qué mod falla y por qué.
6. Para desactivarlo tú (juego cerrado): busca su número entre paréntesis en `Logs\Modding.log` y corre
   ```powershell
   powershell -ExecutionPolicy Bypass -File "$env:USERPROFILE\Desktop\Claude\.claude\skills\cities-skylines-2\scripts\mods.ps1" -Ids 80095,94394
   ```
   (`-Activar` para revertir; deja copia `playset_config.json.bak-*`). Si dice "no está en el playset activo", ese mod entra como dependencia de otro: hay que quitar el mod que lo pide o hacerlo desde el menú Playset.
   Luego que abra el juego y corre `diagnosticar.ps1` para confirmar.

## Errores conocidos en este PC (nov–dic 2026)
- **Se queda en "CARGANDO…" para siempre (6 dic):** los mods se actualizaron solos para la **1.6.4** y en la 1.6.0 ya fallan librerías base: `ExtraLib` (`UIAssetCategoryMerge`), `RoadBuilder` (`CarTypes`), `ExtraDetailingTools` (rompe la interfaz: `selected-info-panel-tabs.tsx was not found`), Traffic y Lumina. El juego sigue vivo (BigCityPerformance.log muestra ~15 fps y velocidad 0) pero la pantalla de carga nunca pasa. Con el juego en 1.6.0 cada actualización de mods rompe más. Salida práctica: **playset nuevo vacío** (Paradox Mods → Playsets → crear) y agregar solo assets/mapas antiguos; desactivar mods sueltos no alcanza porque la nube los reactiva.
- **Mapa plano = mapa hecho en una versión más nueva.** `Unknown format tag: SignatureBuildingOnMarket` (u otro "Unknown format tag") en `EntityDeserializer`/`LoadGameSystem` = el mapa o la partida se guardó en la 1.6.2 y la 1.6.0 no sabe leerlo → carga sin relieve ni agua. Pasó con **Monte De Garla** (mod 167069). Va seguido de `[CRITICAL] ... Deserialize->PostDeserialize ... NullReferenceException ... ContextFormat.Has` en `AreaResourceSystem`: es la misma causa, no un mod. Solución: usar mapas del juego base o mapas publicados antes de la 1.6.2. Ningún ajuste ni mod lo arregla.
- **Sincronización con la nube:** el juego compara `modifiedAt` del playset (`playset_config.json`) con `lastSyncedAt` (`playset_sync.json`); si no es más nuevo, baja la versión de la nube y revierte. `mods.ps1` ya pone `modifiedAt` = ahora (arreglado 24 nov). Tras usarlo, confirma con `Modding.log` después de abrir el juego; si se revirtió igual, hacerlo desde el menú Playset.
- **Causa raíz:** el juego instalado es la **1.6.0f1** (copia en `Documents\2026A\...`, no se actualiza sola) y los mods de Paradox Mods ya piden la **1.6.2f1**. Por eso fallan en cadena. Solución de fondo: tener el juego en la versión actual (la copia oficial de Steam se actualiza sola). No ayudes a conseguir copias no oficiales.
- **Mapa plano, sin relieve ni agua:** `Traffic v0.2.13` no carga en la 1.6.0 (`Error loading assembly Traffic`) → `Better Bulldozer` revienta (`Unknown Type: Traffic.Components.ModifiedConnections`) y corta la carga del mapa. Mientras el juego siga en 1.6.0: desactivar **Traffic (80095)**. Hecho el 24 nov 2026 junto con **Lumina (94394)**. **Better Bulldozer (75250)** no está en el playset (entra como dependencia), así que sigue cargando; sin Traffic no debería fallar.
- **Sin árboles + ventana roja `CompleteRenderingSystem` / `UpdateWorkingSetMipBias` repetida:** se cambió la **calidad de texturas dentro de la partida** → el juego recarga las texturas virtuales y revienta porque falta un archivo temporal de `Extra Airport Network (168073)` en `%TEMP%\Colossal Order`. Solución: cerrar el juego del todo y volver a abrir. Cambiar texturas solo desde el menú principal y reiniciar. Si sigue, desactivar Extra Airport Network.
- **Se cierra solo sin ventana de error:** `Player.log` termina de golpe (sin `Crash!!!` ni estadísticas de memoria) y Windows no registra nada en el Visor de eventos. Pasó el 24 nov con el mapa Hedley 7 a los ~11 min. Lo más probable es que se quedara sin memoria (180 mods + Claude/navegador abiertos). Revisa: `Select-String Player.log 'Crash!!!|out of memory'` y `Get-WinEvent` del sistema (IDs 2004 = memoria, 4101 = gráfica). Solución: cerrar todo lo demás, menos mods y guardar seguido. Autoguardado activado cada 5 min el 24 nov (`Settings.coc` → `"autoSave": true`, `"autoSaveInterval": "FiveMinutes"`; valores válidos: OneMinute, TwoMinutes, FiveMinutes, TenMinutes).
- **"Cities2.exe no responde" (29 nov):** evento 1002 (AppHang). Se colgo arrancando, antes de cargar mods, con la red cambiando (eventos 4004) y DNS fallando. Internet es sospechoso, no causa probada. La partida del 27 nov es otro caso: iba a 5-6 FPS y el registro se corta, sin error; memoria tampoco probada.
- `Unknown prefab ID: FakePrefab:Traffic.FakePrefab` = la partida se guardó con Traffic activo; inofensivo.
- `Lumina` dice "Unsupported game version": desactivarlo hasta tener la 1.6.2.
- `Shibuya 109` (`ArgumentNullException ... key` en `IsUnlockable`): asset roto, solo no aparece. Quitarlo de suscripciones si molesta.
- `SimpleModCheckerPlus` (`ArgumentNullException ... path` en `ModCheckup.cs`): el verificador de mods no encuentra la ruta de un mod. Inofensivo; se puede desactivar.
- `JPSLEDVideoWall` (`TypeLoadException SettingsOverrides`): incompatible con la versión del juego, no rompe nada.

## Errores comunes
- Editar `Settings.coc` con el juego abierto → se pierde al cerrar.
- Subir la memoria de video en la BIOS: con 24 GB totales y tantos mods, le quita RAM al juego. No lo recomiendes.
- Prometer 60 FPS: con gráfica integrada no es realista.
