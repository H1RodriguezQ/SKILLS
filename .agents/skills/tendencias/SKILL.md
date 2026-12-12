---
name: tendencias
description: Averigua qué está en tendencia, qué consume la gente según su edad y qué estilos visuales le gustan, y lo convierte en ideas propias de video (inspirarse, no copiar). Úsala cuando Henry diga "tendencias", "qué está pegando", "qué le gusta a la gente", "qué ven los jóvenes", "qué visuales funcionan", "ideas que enganchen", "que le guste a todo el público" o mande un video de ejemplo para adaptar.
---

# Tendencias: ver, entender y crear lo nuestro

## 1. Para quién
Lee `referencias/edades.md` (qué ve cada edad, con fuentes). Elige un público principal.
Para **todo el público**, no intentes meterle algo de cada edad a la fuerza. Usa estas tres capas:
- **Base que entiende cualquiera, sin sonido:** un problema visible y una emoción común (susto, antojo, ternura, injusticia, curiosidad, llegar tarde, plata, familia).
- **Ritmo:** algo cambia en la imagen cada 2 o 3 segundos, con texto grande y frases cortas. Nada de jerga que una abuela o un niño no entiendan.
- **Un detalle de cariño:** un objeto, sonido o lugar que una edad reconozca (por ejemplo, un teléfono fijo), sin que entenderlo sea obligatorio.

Prueba: ¿lo entienden sin explicación una persona de 12 y una de 65 años? Si no, se simplifica.
Ningún video engancha a todo el mundo: dilo así y no lo prometas.

## 2. Qué está pegando hoy (gratis)
| Pregunta | Comando |
|---|---|
| Qué busca Colombia hoy | `python ~/.claude/skills/tendencias/scripts/hoy.py CO` (también MX, ES, US…) |
| Qué video superó lo normal en su canal | skill `vidiq-gratis`: `outliers <canal1> <canal2> … --shorts` |
| Qué escribe la gente en YouTube | skill `vidiq-gratis`: `palabras "<tema>"` |
| Cómo arranca ese video | skill `vidiq-gratis`: `subtitulos <url>` |

Mide por **veces sobre la mediana del canal**, no por vistas: un canal grande siempre tiene muchas.
TikTok e Instagram no dan estos datos gratis. Pídele a Henry 2 o 3 enlaces o capturas de lo que le salió, o dilo.
Las búsquedas de Google suelen ser fútbol y farándula: úsalas solo si caben en el canal.

## 3. Sacar el mecanismo
De cada ejemplo bueno, anota en una línea: gancho (primer segundo), tensión (qué quiero saber), ritmo (cada cuánto cambia),
visual (plano, color, estilo), sonido y final. Busca lo que se repite en **3 ejemplos de canales distintos**; uno solo puede ser suerte.

## 4. Volverlo nuestro
Conserva el mecanismo y cambia al menos **tres** de estas cosas: tema, lugar (Colombia), personaje, estilo visual, final.
- Prohibido: copiar el guion, usar sus clips, su música sin licencia, su personaje o su marca.
- Prueba: si se ponen los dos videos juntos y parece una copia, se cambia más.

## 5. Entregar
Tres ideas con: gancho, por qué funcionaría (dato y enlace), qué tiene de nuestro y qué tan fácil es hacerla. Recomienda una.
Separa lo medido de la opinión. Guarda el análisis con fecha usando la skill `cerebro`; después de 14 días ya es viejo.
