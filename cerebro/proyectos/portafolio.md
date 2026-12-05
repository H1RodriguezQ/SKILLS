# Portafolio

- **Repo:** https://github.com/H1RodriguezQ/portafolio (creado 2026-12-05 por Henry con `gh repo create` desde su PC). Queda una copia vieja en SKILLS/portafolio/ hasta publicar; luego se borra. Chat dedicado: sesión "Portafolio de Henry".
- **Tipo:** sitio personal estático (HTML/CSS/JS), para hoja de vida y postulaciones
- **Tecnologías:** HTML, CSS, JavaScript; Three.js 0.160 + GSAP 3.12.5 ScrollTrigger (página 3D)
- **Estado:** hecho y probado en navegador (sin errores, sin scroll horizontal en celular); falta publicar en Vercel

## Qué es
- `index.html` (desde 2026-12-05): portafolio 3D "partículas que se transforman". Canvas fijo de Three.js con 9.000 partículas (4.200 en celular) que siguen el mouse y cambian de forma con el scroll: esfera → QR (Apolo) → poste de barbería (Tauros) → onda sísmica (Sismos) → globo con capitales (Ahorcado) → gorra (CAPS) → galaxia (habilidades) → texto HENRY (contacto). Cada sección cambia el color de acento. Fuentes Syne + Fraunces itálica + Space Grotesk. Solo modo oscuro.
- `caps-3d/`: página de producto 3D de CAPS Store: gorra hecha con formas en Three.js (6 paneles, visera curva, ojales, logo) que gira, cambia de vista y de color al hacer scroll. Idea tomada de "Web 3D con scroll" (herramientas-ia.md). Gratis, sin modelos ni créditos.

## Decisiones y notas
- 2026-11-15 Hecho con Fable 5.2 disponible (promo hasta el 16). Henry eligió portafolio + página 3D.
- No se inventaron datos: Tauros se etiqueta "Aplicación web" (no se sabe si es cliente real). Contacto solo con GitHub hasta que Henry dé correo y LinkedIn.
- Respeta `prefers-reduced-motion`. Scripts de GSAP con integridad SRI.
- PENDIENTE: crear repo vacío `portafolio`, subir, importar en Vercel; agregar correo/LinkedIn; enlazar el portafolio desde la hoja de vida (`hoja-de-vida`).
- 2026-12-05 Henry no quiso la versión anterior (tarjetas planas): pidió algo 3D "genial" como los videos de Facebook (Web 3D con scroll, Buzzy con animaciones que siguen el mouse). Se rehízo `index.html` como experiencia 3D; la versión vieja queda en el historial de git (commit d2a4115).
- 2026-12-05 Cómo funciona: cada figura es un arreglo de puntos generado por código (sin modelos ni créditos); la posición de scroll se convierte en una "etapa" (centro de cada sección) y se mezclan dos figuras con un remolino en la transición; la figura se queda quieta mientras se lee (smoothstep 0,2–0,8). El texto HENRY se muestrea de un canvas (ajustar tamaño de letra para que no se corte). Sin GSAP en la portada.
- 2026-12-05 Celular: la figura arriba y el texto en tarjetas con desenfoque. Movimiento reducido: sin intro, sin giro, sin remolino ni mouse (cambio directo de figura). Sin WebGL: fondo con degradado y el contenido se lee igual.
- 2026-12-05 Capturas pasadas a WebP 960 px (de ~350 KB a ~80 KB). Probado en Playwright: 1366 px y 390 px, sin errores, sin scroll horizontal, ~60 fps.

- 2026-12-05 Henry dijo que en local "no se veía nada". Causa probable: los textos empiezan invisibles (animación de aparición) y dependían del JavaScript. Arreglo: se ocultan solo si `<html>` tiene la clase `js` + seguro de 2 s. Abrir con doble clic en `index.html` (file://) también funciona (probado).
- 2026-12-05 README rehecho con banner, recorrido animado (`docs/demo.webp`, WebP animado de 2,9 MB: el GIF pesaba 19 MB), galería de las 8 figuras, tabla de proyectos, diagrama mermaid y pasos de local/Vercel. Las imágenes se generan con Playwright (video del recorrido → ffmpeg libwebp, 640 px, 12 fps, calidad 40).
- 2026-12-05 Sitio 3D + README pasados al repo `H1RodriguezQ/portafolio` (commit 126c876). Desde ahora se trabaja AHÍ; `SKILLS/portafolio` es una copia vieja que se borra cuando el sitio esté publicado. README con botón "Ver en vivo" → https://h1rodriguezq.github.io/portafolio/ (funciona cuando Henry active GitHub Pages: Settings → Pages → main/root; activarlo desde la sesión fue bloqueado por permisos).
- 2026-12-05 El "no se ve nada" en local era porque `git pull` en Desktop\Claude fallaba por cambios sin guardar en cerebro/INDICE.md y perfil.md → la carpeta portafolio/ no existía en su PC. Solución: git stash / pull / stash pop.
- 2026-12-05 Enlaces internos siempre a `.../index.html` explícito (no a la carpeta): con doble clic (file://) un enlace a `caps-3d/` abre la lista de archivos en vez de la página.
- 2026-12-05 Agregado Klipsale (sección 06, "en desarrollo", sin enlaces: no hay repo público ni WhatsApp conectado aún). Figura: burbuja de chat con check verde. Acento #4d7bff.
- 2026-12-05 Habilidades = "viaje por 5 galaxias": intro (#mas) + 5 secciones `data-lado="fondo"` `data-sub="mas"` (Lenguajes, Móvil y web, Datos e IA, Nube y backend, Calidad y seguridad), cada una galaxia distinta a todo el ancho + campo de estrellas que solo aparece ahí. Cada habilidad es un botón que dice en qué proyecto se usó (mapa en PROYECTOS) y marca ese punto en el índice. Solo habilidades confirmadas en fichas/CV.
- 2026-12-05 Truco: las galaxias guardan su inclinación aparte (f.rx/rz) y se inclinan DESPUÉS del giro; si se hornea la inclinación y luego se gira en Y, quedan de canto (raya).
- 2026-12-05 "← Portafolio" en la gorra 3D vuelve a `../index.html#caps` (Henry no quería volver al inicio).
- 2026-12-05 Sismos animado: superficie plana + onda calculada por cuadro (amp·sin(d·5,2 − t·3,4)·e^(−0,62d)) a lo largo del 'arriba' rotado; crestas se encienden en rojo; temblor del grupo con réplicas cada ~7 s. Datos por punto (f.d, f.amort) se barajan junto con las posiciones. Quieto con movimiento reducido.
- 2026-12-05 Henry CONFIRMÓ publicar el correo de su cuenta de Gmail en Contacto y en su perfil de GitHub. En el sitio se arma con JS (data-u/data-d) para que no quede literal en el HTML; botones "Escríbeme" (mailto con asunto) y "Copiar correo". LinkedIn: dijo que lo pasa; pendiente el enlace.
- 2026-12-05 README del perfil de GitHub listo en `plantillas/perfil-github/README.md` (repo especial H1RodriguezQ/H1RodriguezQ; lo crea Henry desde su PC con gh porque las sesiones en la nube no crean repos públicos). Imágenes tomadas del repo portafolio por raw.githubusercontent.
- 2026-12-05 LinkedIn de Henry: linkedin.com/in/henry-rodr%C3%ADguez-95492b268 (agregado en Contacto y READMEs).
- 2026-12-05 GitHub NO deja cambiar ajustes de repos ni del usuario desde la nube (descripciones, temas, Pages, bio). Se hizo `plantillas/perfil-github/arreglar-perfil.ps1`: Henry lo corre en su PC con gh y pone descripciones/enlaces/temas a los 8 repos, activa Pages del portafolio, crea el repo del perfil con su README y llena nombre, bio, sitio, ubicación y LinkedIn. A mano: zona horaria (estaba en UTC-12, debe ser Bogotá UTC-5) y repos fijados.
- 2026-12-05 mailto no abre nada en Windows sin app de correo → se agregó 'abrir en Gmail' (mail.google.com/mail/?view=cm&fs=1&to=…&su=…) armado con JS.
- 2026-12-05 Ahorcado: el globo ahora es un mapamundi real (máscara de tierra 240x120 a 1,5° de world-atlas/Natural Earth, embebida en base64) + Colombia (máscara 0,2°) con la bandera por latitud: amarillo >4,15°, azul >−0,05°, rojo abajo. Colombia de frente (lon +74°), puntos de tierra repartidos por cos(lat), sin Antártida, cara trasera al 12% para que no se vea al revés.
