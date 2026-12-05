---
name: boceto-a-animacion
description: Convierte bocetos dibujados a mano (fotos de papel o de tablet) en una animación de interfaz pulida (estilo app/UI motion design) y la exporta a video MP4 vertical u horizontal, opcionalmente mostrando el boceto original en una esquina. Gratis: HTML + GSAP + navegador + ffmpeg. Úsala cuando Henry diga "convierte mi boceto en animación", "anima este dibujo", "de boceto a UI", "haz un video de la app a partir de estos dibujos", "como los reels de Miles Holden", o mande fotos de bocetos de pantallas para animar.
---

# Boceto → animación de interfaz → video

Técnica vista en los reels de Miles Holden (app de traducción coreana, billetera tipo Apple Card):
bocetos a mano → Claude los convierte en una animación de UI de ~15 s → el boceto aparece al lado.

Archivos de esta skill:
- `plantillas/animacion.html`: plantilla con ejemplo (app de traducción, 5 escenas, 1080×1920).
- `plantillas/gsap.min.js`: GSAP 3.12.5 local (gratis), así no depende de internet.
- `scripts/render.mjs`: graba la animación cuadro por cuadro a MP4.

Para videos explicativos con voz y música (no interfaces), usa mejor `lemo-opuscar`.

## 1. Entender los bocetos
1. Pide las fotos de los bocetos (una por escena). Léelas con atención: qué pantalla es, qué elementos hay
   (botones, tarjetas, campos, chats, gráficos) y qué movimiento sugieren las flechas o notas.
2. Pregunta solo lo que falte: formato (vertical 1080×1920 para Reels/Shorts u horizontal 1920×1080),
   colores o marca, si el boceto original debe verse en la esquina, y duración (10–20 s).
3. Escribe un **guion de escenas** y muéstralo antes de programar:

| Escena | Boceto | Qué pasa en pantalla | Segundos |
|---|---|---|---|
| 1 | boceto1.jpg | Campo de texto se escribe solo "¿Esto pica?" | 0–3 |

## 2. Montar la carpeta del proyecto
En la carpeta del proyecto (por ejemplo `Desktop\SabiasQue\animaciones\<nombre>`):
1. Copia `plantillas/animacion.html`, `plantillas/gsap.min.js` y `scripts/render.mjs` de esta skill.
2. Copia las fotos de los bocetos como `boceto1.jpg`, `boceto2.jpg`… y ponlas en el `src` de las `<img class="boceto">`.
3. Solo la primera vez en esa carpeta: `npm i playwright-core` (no descarga navegadores; usa Edge de Windows).

## 3. Programar la animación (editar `animacion.html`)
- **Sección 1 (`:root`)**: tamaño y colores.
- **Sección 2 (escenas)**: un `<section class="escena">` por boceto, recreando su interfaz con HTML/CSS
  limpio y moderno (bordes redondeados, sombras suaves, formas brillantes, buena tipografía).
- **Sección 4 (timeline)**: los tiempos con GSAP. Ayudas: `entra()`, `sale()`, `escribir()` (texto letra por letra),
  `boceto()` (muestra el boceto en la esquina durante su escena).

Reglas para que el video salga bien:
- **Todo** movimiento va en `window.tl` (GSAP). Nada de animaciones/transiciones CSS, `setTimeout` ni `setInterval`:
  el grabador mueve la timeline cuadro por cuadro y esas no las captura.
- Fuentes del sistema (Segoe UI; coreano/japonés: Malgun Gothic / Yu Gothic) o archivos de fuente locales.
  Evita fuentes de internet: si tardan, la grabación espera.
- Movimientos con intención: entradas con `back.out`, transiciones de 0,3–0,9 s, una idea por escena.
- Textos en español salvo que el boceto diga otra cosa.

## 4. Revisar y grabar
1. Vista previa: abre `animacion.html` con doble clic (se reproduce sola en el navegador). Ajusta hasta que guste.
2. Grabar:
   ```bash
   node render.mjs animacion.html video.mp4 --fps 30
   ```
   Opciones: `--escala 2` (más nítido, tarda más). Si falla el navegador: `set NAVEGADOR=msedge` (CMD) o
   `$env:NAVEGADOR="msedge"` (PowerShell) y repetir.
3. Revisa el MP4. Para música de fondo:
   ```bash
   ffmpeg -i video.mp4 -i musica.mp3 -c:v copy -c:a aac -shortest video-con-musica.mp4
   ```

## Errores conocidos (resueltos)
- No devolver la timeline desde `page.evaluate` (es enorme y congela): el grabador ya lo evita.
- No cambiar el tamaño de la ventana después de cargar: el grabador abre la pestaña ya del tamaño final.
- "La página no expone window.tl": falta `window.tl = tl` o hay un error de JavaScript (ábrela en el navegador y mira la consola con F12).

## Guardar
Anota en el cerebro (skill `cerebro`) el proyecto y lo que funcionó, en la ficha del proyecto correspondiente.
