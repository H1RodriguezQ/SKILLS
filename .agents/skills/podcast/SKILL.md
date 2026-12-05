---
name: podcast
description: Convierte un guion (Word/txt) y una nota de voz aprobada en un podcast terminado que no suena a IA. Entrega un MP3 con música real y pausas humanas, un video animado de diseño editorial y una portada, todo gratis en el PC. Úsala cuando Henry diga "haz el podcast", "créale el audio a este guion", "podcast de la semana X", "convierte este guion en podcast", o mande un .docx de guion junto con un audio de WhatsApp con la voz.
---

# Podcast (voz clonada + música + video animado)

Probado el 5 dic 2026 con "Decidir para crecer" (UNIMINUTO, Semana 7): 8:43 min, 48 partes de voz verificadas.
Ejemplo terminado: `~/Documents/Podcast/04_Episodios/` (mira `ep01/` si dudas de algo).

## Cuándo usarla
- Henry manda un guion (.docx o texto) para un podcast, con o sin nota de voz.
- Pide "el audio del podcast", "el video del podcast" o "que no suene a IA".

## Antes de empezar
- Lee `~/Documents/Podcast/ESTADO.md`. Cada episodio va en `~/Documents/Podcast/04_Episodios/<nombre>/`.
- **Voz**: debe estar APROBADA por la persona (Henry lo confirma). Necesitas su nota de voz (5–10 s) y su texto exacto: transcríbela con Whisper. Si no hay nota, usa la voz del canal (`voz_qwen/referencia_voz_sintetica.wav`).
- Herramientas (ya instaladas en el PC de Henry):
  - venv de voz: `~/Documents/SabiasQue/06_Automatizacion/voz_local/.venv/Scripts/python.exe` (Qwen3-TTS, CPU)
  - venv de Whisper: `~/Documents/SabiasQue/06_Automatizacion/alineacion_local/.venv/Scripts/python.exe` (con `HF_HUB_OFFLINE=1`)
  - Node: `~/Documents/Podcast/herramientas/`. Si falta, copia ahí `scripts/herramientas/*` y corre `npm i` (no descarga Chromium: usa el Chrome instalado).
- `S` = esta carpeta de la skill. `E` = carpeta del episodio.

## Pasos
1. **Preparar**: `mkdir E`, copia `S/scripts/plantilla_episodio/*.py` a `E`. Extrae el texto del .docx a `E/guion.txt` (zipfile + regex sobre `word/document.xml`, en UTF-8).
   Nota de voz → `ffmpeg -i nota.ogg -ar 24000 -ac 1 E/referencia_voz.wav`. Si Whisper falla con un .ogg (error `metadata_errors`), conviértela a WAV primero.
2. **Partir**: `python S/scripts/partir_guion.py E/guion.txt E/voz "primeras palabras que se dicen"`.
   Salta los títulos numerados, las líneas `[Música…]` y las referencias. Los nombres `B<bloque>_P<párrafo>_<n>` definen las pausas.
   Revisa los trozos de más de 40 palabras y pártelos a mano en una coma. Escribe `costo beneficio` sin guion.
3. **Demo primero**: genera UNA frase y mándasela a Henry para que apruebe la voz antes de hacer todo.
4. **Voz completa** (en segundo plano, ~2–5 min por trozo, pide mantener el PC despierto):
   `<venv voz> S/scripts/voz_podcast.py E/voz E/referencia_voz.wav "texto exacto de la nota"`
   Usa ICL completo (`x_vector_only_mode=False`): copia mejor el timbre que solo x-vector.
5. **Verificar**: `<venv whisper> S/scripts/verificar.py E/voz` → todo ≥85%. Si un trozo falla, genera 2 versiones y quédate con la mejor (añade un 2º argumento para ver lo que oyó Whisper).
   Nombres propios: pon un punto antes y después ("Mi nombre es X. Soy estudiante de Uniminuto") y escribe "Uniminuto", no "UNIMINUTO".
6. **Música**: descarga una pista Mixkit (licencia libre para podcast y educación) a `E/musica.mp3`. "Your Breath" #634 funcionó: `https://assets.mixkit.co/music/634/634.mp3`.
7. **Diseño**: edita en `E/diapositivas.py` los bloques marcados con `====`: datos del show y escenas (una por idea, con el primer trozo de voz donde aparece).
   - Estilo editorial, nada de plantilla de IA: papel #F1EBE0, tinta #14202E, acento #D9532B, Fraunces + Inter, rail lateral, números de bloque gigantes.
   - Anima **solo donde suma**: portada, aperturas de bloque, listas que se encienden con `serie()`, citas y mapa. Las escenas de apoyo van con `anim=False`.
   - Mapa de puntos (si hay tema internacional): `node ~/Documents/Podcast/herramientas/mapa_puntos.mjs E/mapa.svg`.
   - Deja libre la franja y=790–940: ahí va la onda de voz.
   - `python diapositivas.py` (~15 min). Para rehacer escenas sueltas: `python diapositivas.py 05_cita1 07_cita2`.
8. **Mezclar y video**: `python mezclar.py` (música en entrada, entre bloques y en cierre; pausas variables; -16 LUFS) y luego `python video.py`.
9. **Revisar sin oír**: saca cuadros en momentos clave (inicio de cada escena + 1–3 s) en una hoja de contacto. Revisa el sincronismo y que los textos no choquen con la onda. Mide `ebur128`: I ≈ -16 LUFS, pico < -1.5 dBFS.
10. **Entregar**: copia a `04_Episodios/<Nombre>.mp3/.mp4` y la portada, y haz la copia para el celular (`scale=1280:720, crf 32` → ~22 MB; el celular no recibe más de 30 MB).
    Dile a Henry 3–4 momentos exactos para escuchar con audífonos (entrada, primer puente, palabras raras, cierre). Actualiza `ESTADO.md`.

## Errores comunes
- `showwaves` sin `draw=full` → la onda sale invisible sobre el fondo claro.
- Una barra de progreso con overlay de x negativa pinta encima del rail: va en su propio lienzo.
- Un SVG con `width` fijo se desborda: ponle `svg{width:100%;height:auto}`.
- En el rail, dos textos verticales juntos se pegan: deja uno solo.
- No borres archivos de la carpeta del episodio sin mirarlos primero.
