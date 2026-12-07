---
name: editor-video
description: Edita videos gratis en el PC de Henry con repos libres de GitHub (auto-editor, faster-whisper, ffmpeg): quita silencios y pausas, transcribe y pone subtítulos grandes estilo Reels en español, y convierte el video a vertical 1080x1920 (fondo desenfocado o recorte). Úsala cuando Henry diga "edita este video", "quítale los silencios", "ponle subtítulos", "transcribe el video", "hazlo vertical", "déjalo para Reels/Shorts/TikTok", o mande un video grabado hablando.
---

# Editor de video gratis

Programa: `scripts/editar.py`. Herramientas (todas gratis, código abierto):
**auto-editor** (corta silencios), **faster-whisper** (transcribe en el PC, sin internet tras la 1.ª vez),
**ffmpeg** (ya instalado en HENRY-PC) y **uv** (ya instalado) para no instalar nada a mano.

## Uso rápido (lo normal)
En PowerShell, en la carpeta del video:

```bash
uv run --with faster-whisper --with auto-editor python "$env:USERPROFILE\.claude\skills\editor-video\scripts\editar.py" todo mi-video.mp4
```

Deja `mi-video-editado.mp4` (vertical, sin silencios, con subtítulos) y `mi-video-editado.srt`.
La primera vez descarga auto-editor, faster-whisper y el modelo de voz (~500 MB con `small`); luego es rápido.

Opciones de `todo`:
- `--vertical fondo` (por defecto: video completo sobre fondo desenfocado) · `recorte` (llena la pantalla cortando los lados; mejor si la persona está al centro) · `no` (deja el formato original).
- `--modelo small` (por defecto, buena precisión en español) · `base`/`tiny` (más rápido, se equivoca más con nombres propios) · `medium` (más exacto, lento).
- `--margen 0.2` segundos que se dejan antes y después de cada frase (súbelo a 0.3–0.4 si corta palabras).

## Pasos sueltos
| Quiero… | Comando (después de `uv run --with faster-whisper --with auto-editor python editar.py`) |
|---|---|
| Solo quitar silencios | `silencios entrada.mp4 salida.mp4 [--margen 0.2]` |
| Solo el archivo de subtítulos | `subtitulos entrada.mp4 [--modelo small] [--palabras 4]` |
| Pegar un .srt ya corregido | `quemar entrada.mp4 subs.srt salida.mp4` |
| Solo pasarlo a vertical | `vertical entrada.mp4 salida.mp4 [--modo fondo\|recorte]` |

## Flujo recomendado con Claude
1. `todo` con `--modelo small`.
2. **Revisar el .srt**: corregir nombres propios y palabras mal entendidas (por ejemplo "Chicamocha", "UDES", marcas). Claude lee el .srt, propone correcciones y Henry confirma.
3. Si hubo correcciones, volver a pegar: `quemar` sobre el video vertical sin subtítulos (usar los pasos sueltos: `silencios` → `vertical` → `quemar` con el .srt corregido).
4. Revisar 3–4 cuadros con ffmpeg (`ffmpeg -ss 5 -i video.mp4 -frames:v 1 cuadro.png`) antes de entregar.

## Combina con
- `vidiq-gratis`: ideas y títulos para el video.
- `lemo-opuscar` y `boceto-a-animacion`: videos hechos con código (sin grabarte).
- Música de fondo: `ffmpeg -i video.mp4 -i musica.mp3 -filter_complex "[1:a]volume=0.12[m];[0:a][m]amix=inputs=2:duration=first" -c:v copy salida.mp4`

## Notas
- faster-whisper y auto-editor piden versiones distintas de la librería `av`; por eso el audio para transcribir
  lo decodifica ffmpeg (ya resuelto en el script).
- Más repos útiles (no incluidos): Demucs (separar voz y música), rembg (quitar fondo), Real-ESRGAN (mejorar resolución), PySceneDetect (cortes de escena), LosslessCut (cortar a mano sin perder calidad).
