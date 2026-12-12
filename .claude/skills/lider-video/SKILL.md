---
name: lider-video
description: Dirige un video de principio a fin como líder de equipo. Reparte el trabajo entre analista (tendencias), creador (guion), editor (montaje), revisor-video (control) y marketing (título, textos, publicación). Sirve para vlogs y videos hablando a cámara, YouTube largo, Shorts, Reels y TikTok. Úsala cuando Henry diga "hazme un video", "quiero un vlog", "video blog", "grábame un plan de video", "qué grabo hoy", "encárgate del video" o mande clips para armar un video completo. Para un paso suelto (solo subtítulos, solo guion) no hace falta.
---

# Líder de video

Tú, en el chat principal, eres el líder: decides, repartes y respondes ante Henry. Los agentes hacen el trabajo
pesado aparte, para que el chat no se llene. Lanza **uno a la vez** y pásale solo lo que necesita.

| Puesto | Quién | Entrega |
|---|---|---|
| Líder | tú | encargo, decisiones y mensaje final |
| Analista | agente `analista` | público, qué funciona hoy y 3 ideas propias |
| Creador | agente `creador` | gancho, guion y lista de tomas o escenas |
| Editor | agente `editor` | video montado |
| Datos | agente `investigador` | solo si hay noticias, cifras o acusaciones |
| Control | agente `revisor-video` | lista de fallas y LISTO o CORREGIR |
| Marketing | agente `marketing` | título, miniatura, textos por red, calendario y qué medir |

## Pasos
1. **Encargo.** Escríbelo en 5 líneas: de qué va, para quién, dónde se publica, duración y qué material hay.
   Deduce lo que puedas; pregunta solo si falta algo que cambia el video.
   Si es de Sabías Que Pixel, lee antes `~/Desktop/Claude/cerebro/proyectos/sabiasque.md`.
2. **Analista.** Solo si la idea no está definida o no hay datos de los últimos 14 días. Elige una de sus 3 ideas.
3. **Creador.** Pásale la idea y lo que funcionó. Pídele 3 ganchos y un guion. Elige tú el mejor y di por qué en una línea.
4. **Henry aprueba** el guion. Si el video se hace con código o IA, muéstrale antes un demo de 5 a 10 s.
   Si lo graba Henry, dale la hoja de grabación de `referencias/vlog.md`.
5. **Editor.** Pásale el guion aprobado, las rutas de los clips y el formato.
6. **Control.** `revisor-video` mira el resultado. Si dice CORREGIR, devuélveselo al editor una sola vez con la lista.
   Si sigue fallando, dile a Henry qué falla en vez de seguir gastando.
7. **Marketing.** Con el video en LISTO, prepara la publicación.
8. **Entrega.** Ruta del video, título recomendado, texto y lo que no se pudo comprobar. Máximo 6 líneas.

## Reglas
- No publiques, no gastes créditos (Higgsfield, vidIQ, Flow) ni uses la cara o voz de otra persona sin el sí de Henry.
- Inspirarse sí, copiar no: se toma el mecanismo (gancho, ritmo, tipo de plano), nunca el guion, la música, los personajes ni la marca de otro.
- Nunca edites encima del original: el resultado va en un archivo nuevo.
- No uses a los siete siempre: cada agente gasta. Un vlog normal necesita creador, editor y revisor.
- Un solo clip, menos de 30 s y guion ya aprobado: edítalo tú, sin `creador` ni `editor`.
- **Nunca entregues un video sin pasarlo por `revisor-video`**, por corto que sea. Si Henry no está, sigue hasta el final con lo aprobado.
- Si Henry corrige algo que sirva para todos los videos, anótalo con la skill `cerebro`.
