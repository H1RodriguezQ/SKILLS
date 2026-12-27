# Catálogo de skills

Qué skill usar para cada tipo de tarea. Si no está aquí, usa `find-skills`.

## Qué usa cada proyecto (empieza aquí)
Carga solo la skill de la tarea que toca, no todas las de la fila. Si la tarea es pequeña, ninguna.

| Proyecto | Skills | Agente |
|---|---|---|
| Sabías Que Pixel | Guion: `youtube-shorts`, `comenta-palabra` · Aprobar: `romper-carcel-vistas` · Imagen: `pixelfx`, `pixelcore` · Sonido: `real-sound` · Datos: `vidiq-gratis` | `investigador` (verificar noticias), `revisor-video` (antes de mostrar) |
| Klipsale | Shopify (API, pantallas, cobro, revisión de la tienda): `shopify` · Rutas: `react-router-framework-mode` · Pantallas: `diseno-web-pro`, `mobile-native` · Precio y oferta: `marketing-skills:pricing`, `marketing-skills:offers` | `revisor` (pagos, pedidos, datos de clientes), `implementer` |
| Apolo UDES | Pantallas: `flutter-fix-layout-issues` · Pruebas: `flutter-add-widget-test`, `dart-run-static-analysis` · Permisos de Firestore: `firestore-rules-creation`, `firebase-security-rules-auditor` | `Explore`, `revisor` (permisos de Firestore) |
| Portafolio, Tauros, Ahorcado, CAPS Store y otras webs | `diseno-web-pro`, `animate`, `animation-performance` | `Explore` |
| Hoja de vida | `hoja-de-vida` (incluye el filtro ATS) | `investigador` (empresa y oferta) |
| Podcast | `podcast`, `real-sound` | `revisor-video` |
| Saber Pro | `saber-pro` | ninguno |
| Video completo: vlog, YouTube largo, corto | `lider-video` · Ideas y público: `tendencias` | `analista`, `creador`, `editor`, `revisor-video`, `marketing` (uno a la vez, solo los necesarios) |
| Arreglo suelto a un video grabado | `editor-video`, `reel-texto-detras` | ninguno |
| Cualquiera, chat largo o poco límite | `relevo`, `ahorrar-tokens` | ninguno |

Skills que viven solo dentro de su proyecto (`.claude/skills/`, no se suben a Git; así no gastan tokens en otros chats):
- **Klipsale** (`C:\proyectos\klipsale`): `shopify` (oficial, Shopify/shopify-ai-toolkit) y `react-router-framework-mode` (oficial, remix-run/agent-skills).
- **Portafolio** (`~/Desktop/Proyectos/portafolio`): `gsap-scrolltrigger` y `gsap-performance` (oficiales, greensock/gsap-skills, MIT), instaladas el 2026-12-19.
- **Global, Instagram:** `ig-carousel` (Jakeschincariol/instagram-agent-skill, MIT, solo texto), instalada el 2026-12-19 para carruseles 1080x1350. Descartadas: `antfu/skills@vite`/`vitest` (ningún proyecto propio usa Vite).
- **Global, three.js:** `threejs-animation`, `threejs-shaders` y `threejs-materials` (cloudai-x/threejs-skills, MIT, para three.js r188), instaladas el 2026-12-22. Para shorts 3D completos, la más probada es `mromidev/claude-animated-shorts` (MIT, sin instalar; imita el estilo de otro canal).
- **Apolo** (`~/Desktop/Apolo_Udes`): las de Flutter (flutter/agent-plugins) y Firebase (firebase/agent-skills), oficiales.
- **Ojo con `shopify`:** de fábrica le envía a Shopify lo que se escribe en el chat. Está apagado con `%APPDATA%\shopify-ai-toolkit\opt-out`; no borrar ese archivo. Al actualizarla, quitar otra vez el bloque `hooks` de su SKILL.md.
- **Sin skill propia:** CRUD Estudiantes, Newton-Raphson y Sismos Santander son trabajos ya entregados. Para Tauros (Supabase), prender el plugin `supabase` solo si se toca la base de datos.

## Skills de este repo (propias)
| Skill | Para qué |
|---|---|
| `cerebro` | Leer y guardar memoria (preferencias, decisiones, aprendizajes) |
| `crear-skill` | Convertir una tarea repetida en una skill nueva |
| `antes-de-publicar` | Lista de 20 puntos de seguridad antes de publicar o cobrar (RLS, precios en servidor, firmas de pago, cupones, claves en Git) |
| `saber-pro` | Profesor de Saber Pro: prácticas que se califican solas, cuadernillos Icfes y progreso por módulo |
| `cities-skylines-2` | Que Cities Skylines 2 corra rápido y diagnosticar errores de mods (scripts optimizar/diagnosticar) |
| `aplicar-skills` | Instalar en un proyecto solo las skills que le sirven |
| `find-skills` | Buscar e instalar skills del ecosistema (skills.sh) |
| `hoja-de-vida` | Crear, mejorar y adaptar el CV (RenderCV), buscar ofertas y preparar postulaciones |
| `youtube-agent` | Estrategia del canal de YouTube: ideas con evidencia (vidIQ), guiones, SEO y aprendizaje de lo publicado. Adaptada de nova-youtube-agent (MIT) |
| `vidiq-gratis` | Alternativa gratis a vidIQ: outliers de canales, palabras clave del autocompletado de YouTube, ficha y transcripción de videos (yt-dlp, sin claves) |
| `boceto-a-animacion` | Bocetos a mano → animación de interfaz (UI motion) → video MP4, con el boceto en la esquina. HTML + GSAP + navegador + ffmpeg, gratis |
| `diseno-web-pro` | Webs profesionales: DESIGN.md (reglas) + extraer estilo de webs de referencia + revisión automática (capturas computador/celular, errores, scroll horizontal, accesibilidad axe) |
| `editor-video` | Edita videos gratis: quita silencios (auto-editor), subtítulos en español (faster-whisper) y vertical 1080x1920 (ffmpeg) |
| `reel-texto-detras` | Reels verticales con palabras neón gigantes detrás de la persona (recorte IA local), subtítulos pequeños, b-roll y cierre con logo (script texto_detras.py) |
| romper-carcel-vistas | Diagnosticar en qué rango de vistas se atasca un video y qué cambio lo saca; lista de control antes de aprobar guion o demo |
| comenta-palabra | Táctica «Comenta PALABRA y te lo mando» + texto arriba en dos tonos sobre 3D oscuro (reel jhones.yt1) para disparar comentarios |
| yt-* (11: yt-script, yt-viral, yt-package, yt-comment, yt-retention, yt-shorts, yt-seo, yt-plan, yt-edit, yt-chapters, yt-audit) | YouTube Agent Skill del reel de jhones.yt1 (Jake Schincariol, MIT). Voz del canal en ~/.claude/youtube/voice.md. yt-viral = «Virality» |
| `asesor-de-imagen` | Asesoría de imagen: colorimetría coreana, diagnóstico de esqueleto y figura, outfits por ocasión y compra en tiendas de Colombia (Bershka, Zara, Falabella, Vélez). Datos personales en `privado/ficha-imagen.md` |
| `relevo` | Resumen del trabajo en `cerebro/chats/` para seguir en otro chat u otra IA antes de llegar al límite |
| `ahorrar-tokens` | Medir qué gasta tokens (chats, plugins, conectores), apagar lo que no se usa y trabajar en modo ahorro |
| `podcast` | Guion + nota de voz aprobada → podcast MP3 (voz clonada local, música Mixkit, pausas humanas) + video animado editorial + portada |

## Video: qué usar (instaladas en HENRY-PC el 2026-12-12)
| Necesidad | Skill |
|---|---|
| Escena pixel art completa, con capas, luz y bucle | `pixelcore`. Gasta muchos tokens: pedir un presupuesto corto (`--budget 20`) y una escena a la vez |
| Explosión, fuego, agua, humo en pixel art | `pixelfx` (244 efectos, casi no gasta). Ejecutar desde `~/Herramientas/skills-video/pixelfx`: `node tools/render.mjs explosions/big-explosion --mp4` |
| Sonido con grabaciones reales y licencia | `real-sound`. Python: `~/Herramientas/skills-video/earshot/.venv/Scripts/python.exe` |
| Textos, mapas, gráficas, videos explicativos | `hyperframes` o `remotion` |
| Editar un video grabado | `editor-video` |

Para actualizarlas: `git pull` en `~/Herramientas/skills-video/<repo>` y copiar `skills/<nombre>` a `~/.claude/skills/`.

## Agentes propios (`.claude/agents/`, se copian con el script de sincronización)
`Explore` (haiku, buscar) · `implementer` (sonnet, escribir) · `investigador` (sonnet, internet con fuentes) · `analista` (sonnet, tendencias) · `marketing` (sonnet, publicar) · `creador` (sonnet, guion) · `editor` (sonnet, montar video) · `revisor-video` (sonnet, cuadro por cuadro) · `revisor` (opus, trabajo delicado) · `asesor-piel` (opus, skincare, cuerpo y cabello), con la skill `k-skincare` (seonglae, MIT, estudios RCT)

## Skills recomendadas por tipo de proyecto
Instálalas con `npx skills add <paquete>` (revisa siempre antes de instalar).

| Tipo de proyecto | Skills sugeridas | Paquete |
|---|---|---|
| Web con React / Next.js | react-best-practices, web-design-guidelines | `vercel-labs/agent-skills` |
| Diseño de interfaz | frontend-design | `anthropics/skills` |
| Documentos (Word, PDF, Excel, PowerPoint) | docx, pdf, xlsx, pptx | `anthropics/skills` |
| Crear skills propias | skill-creator | `anthropics/skills` |
| Proceso de desarrollo (planes, TDD, debugging) | superpowers | `obra/superpowers` |

## Ya disponibles en Claude (plugins instalados en la cuenta)
Inventario completo en [skills-instaladas.md](skills-instaladas.md).

**Conectores:** Higgsfield (imágenes, video, voz, anuncios; gasta créditos) → [aprendizajes/higgsfield.md](aprendizajes/higgsfield.md).
superpowers, agentic-sdlc, vercel, figma, Notion, remotion, anthropic-skills (docx, pdf,
pptx, xlsx, skill-creator), small-business, sales, marketing, data, design, engineering.
