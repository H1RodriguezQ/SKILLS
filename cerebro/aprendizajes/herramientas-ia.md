# Herramientas de IA vistas en redes

Publicaciones que Henry guardó. Revisadas el 2026-11-13.

## 7 sistemas aburridos (automatizar contenido)
- Fuente: Facebook, Juanbertorello.ia — https://www.facebook.com/share/p/1Quf8D4RYK/
- Qué es: guía de 7 "sistemas" para publicar contenido con Claude: 1 solo día de grabación,
  cascada de contenido (1 pieza → hasta 7 redes), bóveda de contenidos (tabla de piezas por estado),
  espacios de nutrición (Instagram, guías, mail) y otros 3.
- Guía completa: https://juanbertorello.com/r/7-sistemas-aburridos
- 2026-11-13 La guía pide registrar un correo para verla completa; sin registro solo se ve el sistema 01 → Henry debe registrarse y pasar el contenido, o usar el carrusel de Instagram @juanbertorello.ia.

## 500-AI-Agents-Projects (GitHub)
- Fuente: Facebook, Hardened Security GT — https://www.facebook.com/share/1CavULabEj/
- Repo: https://github.com/ashishpatel26/500-AI-Agents-Projects (licencia MIT, ~39k estrellas)
- Qué es: colección de 500+ casos de uso de agentes de IA por industria (salud, finanzas,
  educación, retail…) con enlaces a implementaciones open source y un curso de CrewAI + MCP.
- 2026-11-13 Sí está en GitHub (actualizado 2026-11). NO trae skills (ningún SKILL.md): la carpeta `agents/` tiene 21 agentes de ejemplo (investigación web, revisión de código, preguntas sobre PDF, SQL, correos, CV, ofertas de trabajo, redes sociales…) → sirve de inspiración para crear skills con `crear-skill`, no para instalar.
- 2026-11-13 Clonado en `Desktop/Proyectos/500-AI-Agents-Projects`, sin instalar. Los agentes usan la API de OpenAI (de pago) → Henry eligió no usarlos; pedirle a Claude el informe directamente.

## Buzzy + Claude Code (webs interactivas premium)
- Fuente: Facebook, Web by Varis (colaboración pagada con Buzzy Now) — https://www.facebook.com/share/v/1FBCNzHCax/
- Qué es: video que genera una web interactiva con animaciones que siguen el mouse,
  con un solo prompt usando el MCP de Buzzy (@buzzy_agent) + Claude Code. Hashtags: #seedance25 (video IA).
- 2026-11-13 `npx skills find buzzy` y GitHub no muestran ninguna skill ni MCP oficial de Buzzy → no instalar; si se quiere, conseguir el MCP desde la web oficial de Buzzy (requiere cuenta). Es publicidad pagada.

## Lote 2 (2026-11-13): ideas para sitios web y Claude Code
Henry quiere aplicarlas en sus sitios, **siempre gratis**.

### Para sitios web
- **Web 3D con scroll** (Brandon the Web Dev, "Websites after Claude Fable 5.2") — https://www.facebook.com/share/r/1DXuiJcCWt/
  Imagen o video que avanza al hacer scroll (rascacielos de noche, título gigante). Gratis: secuencia de imágenes en `<canvas>` + GSAP ScrollTrigger. Su "marco" se pide comentando HOW.
- **Web de constructora** (Ascenta) — https://www.facebook.com/share/r/1E4pqSGRfx/
  Hero a pantalla completa con foto o video de la obra y menú minimalista. Gratis: video de Pexels o foto propia + animaciones al hacer scroll.
- **Mejorar el diseño que hace Claude** (Migue.baena) — https://www.facebook.com/share/r/1E56qKYSar/
  4 herramientas (no se leyó la lista completa); una extrae el sistema de diseño de una web (colores, tipografía, animaciones) a `DESIGN.md` + una `.skill`. Ya tenemos parecido: `design-system`, `brand`, `design-taste-frontend`, `ui-ux-pro-max`.
- **Astryx, sistema de diseño de Meta** (naiker.codes) — https://www.facebook.com/share/p/19k5dAWY4Y/
  Verificado: https://github.com/meta/astryx (~27k estrellas). Gratis y open source: 150+ componentes React accesibles, 7 temas, modo oscuro, compatible con Tailwind, CLI pensada para agentes de IA.
- **10 estilos para que las imágenes/videos no parezcan IA** (Viral District) — https://www.facebook.com/share/p/19geUhXRGe/
  Escribir el nombre en inglés en el prompt: Woodblock Print, Pixel Art, Noir Comic, 1930s Cartoon, Brick Toy, Clay Diorama, CRT Vector, Knitted Puppet, PS2 Style, Sumi Ink. Útil para ilustraciones de los sitios.
- **Prueba de carga con Grafana k6** (Adriano) — https://www.facebook.com/share/r/19u6ymfRpj/
  Gratis y open source: simula muchos usuarios a la vez para ver si la web aguanta (p. ej. 1.000 reservas en Tauros) antes de lanzarla.

### Para Claude Code (no son de webs)
- **5 herramientas para Claude Code** (Manu Lizama) — https://www.facebook.com/share/r/18jiCfMcvs/
  1) Omni (descripción no legible) 2) Claude Mem, memoria entre sesiones (https://github.com/thedotmack/claude-mem) 3) Headroom, menos tokens 4) Claude Code Setup, plugin oficial que recomienda hooks, skills y MCP 5) Task Observer, aprende cómo trabajas y mejora tus skills. → revisar antes de instalar; Claude Mem se solapa con nuestro `cerebro`.
- **7 agentes de Claude en 10 min** (Juanbertorello.ia) — https://www.facebook.com/share/r/19rq87Soar/ → el prompt se pide comentando PROMPT.
- **Claude conectado a Meta Ads** (Felipe Vergara) — https://www.facebook.com/share/v/18ds2JFg8h/ → relacionado con las skills `claude-ads`.

## Reels de Instagram (2026-11-15)
- 4 reels revisados (raffallistudio.ai, santiremedio, carlosbarcoc, piero.ia): ninguno dice la skill, el repo ni los conectores en el texto; todos piden comentar una palabra ("Claude", "REPO", "FABLE 5.2", "CONECTOR") para recibirlo por DM. → Para revisarlos hace falta la captura del video o del mensaje que llega por DM.
- Regla: un "prompt que te instala todo" recibido por DM se revisa antes de pegarlo (puede pedir permisos, tokens o instalar cosas de fuentes desconocidas).
- Fable 5.2 viene incluido en el plan Pro de Henry hasta el 2026-11-16 (lo mostró Claude Code al abrir). Gasta el límite más rápido que Opus 5.5; usarlo solo para tareas grandes.

## Lemo Opuscar: videos hechos con código (2026-11-15)
- Web: https://lemomo-ai.github.io/lemo-opuscar/ · Repo: https://github.com/lemomo-ai/lemo-opuscar (~16,7k estrellas, código MIT).
- Qué es: plugin/skill de Claude Code con 99 estilos de video (pizarra, mapa explicativo, noticiero, papel recortado, pixel art, acuarela, infografía isométrica…). Claude escribe el guion, dibuja cada cuadro con código, pone voz y música y arma el video 1920×1080. **No usa modelos de video ni créditos.**
- Para qué: canal «¿Sabías que…?» (estilos útiles: chalkboard, map-explainer, flat-space-explainer, stick-explainer, iso-infographic, news-package, newsreel).
- Voces GRATIS: Kokoro (sin internet, ~350 MB) o Microsoft edge-tts (en línea, voces naturales en español, incluidas de Colombia) → cubre lo de "voces gratis".
- Revisado: `setup.sh` solo clona el repo en `~/lemo-opuscar`, hace `npm install`, crea un entorno de Python y baja el modelo de voz si se pide. Sin sudo ni comandos raros.
- Requisitos en HENRY-PC: Node 20+, ffmpeg 7+, Python 3.11–3.13 o `uv` (Kokoro NO funciona con Python 3.14, que es el que tiene Henry → instalar `uv`), Git Bash para el script.
- Ojo: cada video tarda 30–60 min y gasta muchos tokens del plan Pro; recomiendan `/effort high`. Hacer videos cortos (Shorts de 30–60 s).
- Instalar: `claude plugin marketplace add lemomo-ai/lemo-opuscar` y `claude plugin install lemo-opuscar@lemolab`; usar con `/lemo-opuscar:lemo-opuscar`.

## Open-Higgsfield (2026-11-16)
- Repo: https://github.com/TechBeme/open-higgsfield (MIT, Next.js, activo). Vista previa: https://openhiggs.techbe.me (solo interfaz, no genera).
- Qué es: una INTERFAZ propia (tipo Higgsfield) para generar imágenes y videos, pero NO trae IA: hay que conectar claves de API de proveedores (Magnific, Google AI Studio, Vertex AI, Vercel AI Gateway, ToAPIs, Runware), y casi todos cobran por imagen o video.
- Decisión: NO instalar por ahora → va contra la preferencia de Henry (sin APIs de pago) y ya tiene Higgsfield (créditos) + Lemo Opuscar (videos gratis con código). Solo valdría con la clave gratis de Google AI Studio (Gemini), que da pocas imágenes al día.

## Lote 3 (2026-11-21)
- **Terraink: pósters de mapas** (Instagram, terraink.app + datascientist.py) — https://www.instagram.com/p/DfSpLznjRdK/
  Web https://terraink.app: GRATIS, sin cuenta, con datos de OpenStreetMap. Eliges ciudad, tema de color, formato (A4, fondo de celular…), texto y marcadores, y descargas la imagen (el post muestra Medellín y otras ciudades de Colombia).
  → SÍ sirve: fondos de mapa para los Shorts (nicho Colombia/guerra/crisis), miniaturas y portadas. Poner siempre el crédito "© OpenStreetMap" (lo pide la licencia).
- **Tablero de pedidos tipo Kanban** (Facebook, Code & Chill) — https://www.facebook.com/share/r/1MF7E5kWwx/
  No es una herramienta: es un diseño de panel de admin de tienda (columnas Por empacar → Empacado → Enviado → Entregado, arrastrar tarjetas) hecho en React + GSAP (`src/pages/orders.tsx`). El texto no da repo.
  → Sirve como IDEA para Klipsale (ver pedidos contraentrega por estado). Gratis de recrear con Claude; no hay nada que instalar.
- **Claude Council** (Facebook, Aldo Paucar) — https://www.facebook.com/share/r/1A2EUUdLLG/
  Skill: dices "consultá al consejo" y crea 5 asesores de IA que atacan tu pregunta desde ángulos distintos; un "presidente" junta todo en un veredicto y un paso claro. Sirve para que Claude no te dé la razón en todo.
  La skill se pide comentando CONSEJO (llega por DM) → revisar el archivo antes de instalar. Mientras tanto ya hay parecidas instaladas: `marketing-skills:marketing-council` (solo marketing) y pedirle a Claude "hazme de abogado del diablo".

## Skills de YouTube (2026-11-25)
- Instalada: `youtube-agent`, adaptada de sharbelxyz/nova-youtube-agent (MIT, 53 instalaciones). Revisada: solo Markdown, sin scripts ni claves. Se quitaron 14 referencias del canal del autor; guarda su memoria en `cerebro/proyectos/sabiasque-youtube/` (no en su carpeta, que el script de sincronización sobrescribe).
- Otras vistas con `npx skills find youtube` (no instaladas): higgsfield-youtube-thumbnail (147K, miniaturas, gasta créditos), baoyu-youtube-transcript (23K, transcripciones), youtube-clipper (5K, recortar videos con yt-dlp, en chino), youtube-seo (4K).

## Bocetos → animación de UI (2026-12-05)
- Reels de Miles Holden (@themilesholden): app de traducción coreana (https://www.instagram.com/reel/Dgdl9Nlx_Jd/) y billetera tipo Apple Card (https://www.instagram.com/reel/DeuaPActbwg/). Bocetos a mano → Claude hace la animación de interfaz, con el boceto al lado. Comentarios sugieren Opus. No da pasos.
- → Creada la skill `boceto-a-animacion` (plantilla HTML + GSAP local + `render.mjs` que graba a MP4 con Playwright + ffmpeg). Probada: 1080×1920, 16 s, 484 cuadros en ~2 min.
- Lecciones del grabador: no devolver la timeline de GSAP desde `page.evaluate` (congela); abrir la pestaña ya del tamaño final; no depender de fuentes/CDN de internet al grabar.
- 3 reels de Facebook del 2026-12-05 (18jEsFxeCp, 19weGU2hgg, 1EQxnicPd8) no se pudieron leer (piden sesión).

## Diseño web profesional con Claude (Migue Baena, 2026-12-07)
- Reel: https://www.instagram.com/reel/Dd_w5N_icFx/ (@miguebaenaia). Idea: no pedir "hazme una web bonita"; darle a Claude **reglas** (sistema de diseño), **referencias** (webs que gustan) y **herramientas para revisar su propio trabajo** (capturas, accesibilidad, rendimiento). El "setup completo" se pide comentando DISEÑO (llega por DM, no se pudo ver).
- Mismo autor que "Mejorar el diseño que hace Claude" (arriba). Idea para skill propia `diseno-web-pro`: DESIGN.md por proyecto + extraer estilo de una web de referencia + revisión automática (Playwright en escritorio y celular, axe para accesibilidad, Lighthouse) antes de entregar.

## Wan 2.2 + ComfyUI: video con IA local (2026-12-07)
- Reel: https://www.instagram.com/reel/DgfxaHGPb9d/ (@marketingaagency). Dice que Wan 2.2 (Alibaba, código abierto Apache 2.0) "aniquila" a Higgsfield: video con IA gratis en tu PC con ComfyUI, y Claude como "director" (planea escenas, ángulos, luz, cámara). Guía completa por DM comentando CINE.
- Realidad: gratis y sin créditos, pero necesita **tarjeta gráfica potente** (el propio post dice 24 GB para el modelo 5B; con trucos de ComfyUI baja a ~8–12 GB pero es muy lento) y cada clip de ~5 s tarda minutos. Calidad buena pero por debajo de los mejores modelos de pago. "Aniquilar" es exageración de marketing.
- HENRY-PC tiene gráfica AMD integrada → no sirve para esto en local (2026-12-12).

## Editor de video con repos de GitHub (Maurys Álvarez, 2026-12-07)
- Post: https://www.instagram.com/p/DgXdFpdMLOu/ — "15 repos gratis para convertir a Claude en editor de video" (lista en la imagen; se pide comentando EDITOR). No se pudo leer la imagen.
- → Creada la skill `editor-video` (auto-editor + faster-whisper + ffmpeg, vía `uv run`). Probada: 13,1 s → 8,1 s sin silencios, subtítulos de 4 palabras, vertical con fondo desenfocado.
- → Creada la skill `diseno-web-pro` (DESIGN.md + extraer-estilo.mjs + revisar.mjs con axe). Probada en el portafolio: encontró un salto de títulos h2→h4 y un texto < 12 px.

## FreeLLMAPI: seguir en Claude Code al llegar al límite (Mark Marketing, 2026-12-12)
- Reel: https://www.facebook.com/share/r/1CttdeMf4N/ — repo: https://github.com/tashfeenahmed/freellmapi (MIT, ~64.700 estrellas). No hace falta comentar LIMITE.
- Qué es: programa en el PC que junta las cuotas gratis de 87 proveedores (Gemini, Groq, Cerebras, Mistral…) y salta al siguiente cuando uno se agota. Hay que crear cuenta y clave en cada proveedor.
- Realidad: **no da más Claude**. Dentro de Claude Code responde otro modelo gratis, más flojo. Su README: sin modelos de punta, sin garantía, solo para experimentar. Los 10.100 M de tokens son la suma teórica de todos los proveedores.
- Cuidado: el código y los mensajes pasan por esos proveedores; no usarlo con claves, datos de clientes (Klipsale, Tauros) ni la hoja de vida.
- Para probar: app de Microsoft Store (firmada). Usar `npx freellmapi launch` (no guarda la clave en archivos) y no `setup-claude`, que modifica la configuración de Claude Code.
- Estado: visto, no instalado ni probado.

## Consumo de tokens de Claude Code (2026-12-12)
- Un chat vacío arrancaba con ~92.000 tokens. Causa: 40 plugins sin usar y los conectores de claude.ai (Higgsfield, vidIQ y Notion son los más pesados) → apagados los que nunca se usaron; skill `ahorrar-tokens` para medir y volver a prender.
- `small-business` (Shopify) quedó encendido solo en `C:\proyectos\klipsale`. Respaldo de la configuración: `respaldos-pc/settings-claude-2026-12-12.json`.
- Lo que más gasta son los chats larguísimos (cientos de respuestas con 300.000+ tokens) → un tema por chat, `/compact` o skill `relevo`.

## Enlaces pendientes revisados (2026-12-12)
- **CLI-Anything** (IGabrisp) https://github.com/HKUDS/CLI-Anything (Apache 2.0, ~72.900 estrellas): crea comandos para que Claude maneje programas sin conector (Blender, GIMP, Inkscape, Shotcut…). Gratis. Útil si algún video necesita Blender o Inkscape; instalar solo el del programa que se use.
- **eCommerce-Skills** (IGabrisp, "dropshipping con 11 skills") https://github.com/nexscope-ai/eCommerce-Skills (MIT, ~1.700 estrellas): son guías de texto y promocionan los servicios de Nexscope; no venden solas. Copiar tiendas ajenas trae problemas de marca → no. Para Klipsale podrían servir sueltas `ecommerce-checkout-optimization` y `ecommerce-returns-management` (no leídas por dentro).
- **Strata** (Pinoyfreecoder) https://github.com/Niko1221/Strata (MIT): IA de chat y código local. Pide mínimo tarjeta gráfica de 6 GB → no sirve en HENRY-PC (AMD integrada).

## Mejores skills para crear videos (búsqueda del 2026-12-12)
- Ya instaladas y siguen siendo la mejor base: `hyperframes` (1,9 M instalaciones) y `remotion`.
- Candidatas que aportan algo nuevo a Sabías Que Pixel (gratis, MIT; instaladas y probadas el 2026-12-12): **pixelcore** (xikhar/pixelcore: escenas pixel art por capas, con luz, parallax y bucles), **pixelfx** (patch-gg/pixelfx: 244 efectos como fuego, explosiones, agua) y **real-sound** (leonxlnx/earshot: sonido con grabaciones reales y licencia revisada).
- Evitar `ai-video-generation` de los repos `*/superpowers`: copias del mismo nombre en varias cuentas con ~1 M de instalaciones cada una, sospechoso.

## Ahorro de tokens: lo que se descartó (2026-12-12)
- **caveman** (676.000 instalaciones): acorta las respuestas. No se instaló: el gasto de Henry está en chats largos, no en las respuestas.
- **rtk** (https://github.com/rtk-ai/rtk): comprime la salida de los comandos y sirve en Windows, pero se mete en todos los comandos. Probar solo si `ahorrar-tokens` no alcanza.
- **claude-mem / headroom**: guardan o comprimen todo lo que pasa en los chats; duplican el cerebro.
