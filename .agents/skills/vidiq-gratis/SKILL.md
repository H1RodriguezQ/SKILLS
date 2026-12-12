---
name: vidiq-gratis
description: Alternativa gratis a vidIQ con datos públicos de YouTube (sin cuenta ni claves): videos "outlier" de un canal o de la competencia, búsquedas reales del autocompletado de YouTube para palabras clave, ficha de un video (vistas, likes, etiquetas, hashtags) y transcripción de videos. Úsala cuando Henry diga "qué está funcionando en mi nicho", "outliers", "busca palabras clave", "qué busca la gente", "analiza este video", "analiza este canal", "transcribe este video", "vidIQ gratis", o cuando la skill youtube-agent necesite datos y vidIQ no alcance (plan Basic).
---

# vidIQ gratis

Programa: `scripts/yt_gratis.py` (junto a este archivo). Usa **yt-dlp** (lee datos públicos de YouTube)
y el **autocompletado de YouTube**. No pide cuenta, ni clave, ni pago.

## Cómo ejecutarlo
Con `uv` (ya instalado en HENRY-PC), sin instalar nada más:

```bash
uv run --with yt-dlp python "<ruta a esta skill>/scripts/yt_gratis.py" <comando> ...
```

En Windows la ruta global suele ser `%USERPROFILE%\.claude\skills\vidiq-gratis\scripts\yt_gratis.py`.

## Equivalencias con vidIQ

| vidIQ | Aquí | Comando |
|---|---|---|
| Outliers / "Outlier score" | Múltiplo de vistas contra la **mediana** del canal (⭐ = 3x o más) | `canal <url> [--shorts]` |
| Competidores / "Breakout videos" | Outliers de varios canales juntos, ordenados | `outliers <url1> <url2> ... [--shorts]` |
| Keyword ideas / "Related searches" | Búsquedas reales que la gente escribe (Colombia, español) | `palabras "<tema>" [--expandir]` |
| Video stats / tags | Vistas, likes, comentarios, likes por 100 vistas, etiquetas, hashtags | `video <url>` |
| (Transcripción) | Texto del video para estudiar el gancho y la estructura | `subtitulos <url> [--idioma es]` |

**No hay equivalente exacto de:** volumen de búsqueda en números, "keyword score" de competencia,
ni estadísticas privadas del canal (retención, CTR). Para lo privado: YouTube Studio → Estadísticas
(Henry puede pasar capturas). El orden del autocompletado sí indica qué es más buscado.

## Flujos

### 1. ¿Qué está funcionando en el nicho? (outliers)
1. Pide (o lee de `cerebro/proyectos/sabiasque-youtube/config.md`) 5 a 8 canales de la competencia.
   Si no hay, propone canales de datos curiosos/ciencia en español y confírmalos con Henry.
2. Ejecuta `outliers ... --shorts --n 30` (y sin `--shorts` si también hace videos largos).
3. Descarta outliers por noticias del momento o colaboraciones; quédate con los que se explican por el **formato**.
4. Para los 3 mejores, saca la transcripción (`subtitulos`) y anota: gancho de los primeros 3 s, estructura y cierre.
5. Escribe cada formato como plantilla con huecos («¿Qué pasaría si [algo cotidiano] fuera [extremo]?»)
   y propone 3 adaptaciones para el canal de Henry.
6. Nunca presentes un número inventado como medido; si algo es estimado, márcalo.

### 2. Palabras clave para un video
1. `palabras "<tema>" --expandir` con 2 o 3 formas de decir el tema.
2. Elige la frase que (a) aparece arriba en el autocompletado y (b) describe de verdad el video.
3. Úsala al inicio del título, en la primera línea de la descripción y en 2 o 3 hashtags.

### 3. Revisar un título antes de publicar (en vez de "title score")
Comprueba: menos de 60 caracteres; la palabra clave al inicio; promete una sorpresa o una pregunta;
números o contraste («El 90 % no sabe…», «Parece X pero es Y»); sin clickbait que el video no cumpla.
Compara con los títulos de los outliers del flujo 1.

### 4. Analizar un video o canal concreto
`video <url>` para la ficha y `canal <url> --shorts` para ver si ese video es outlier en su canal.

## Guardar
Guarda los hallazgos útiles en `cerebro/proyectos/sabiasque-youtube/memory/competitor-scans.md`
(fecha, canales, outliers, formatos) con la skill `cerebro`, para no repetir el análisis.

## Errores comunes
- Con `--shorts` tarda unos 15 s por canal: YouTube ya no da las vistas en la lista y se leen video por video (arreglado el 2026-12-12).
- "Falta yt-dlp": usa el comando con `uv run --with yt-dlp`.
- Un canal no carga: revisa la URL (`https://www.youtube.com/@nombre`); algunos canales ocultan las vistas.
- yt-dlp falla de repente: YouTube cambió algo; `uv` baja la última versión sola. Si persiste, reintenta otro día.
