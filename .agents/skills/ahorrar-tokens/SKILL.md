---
name: ahorrar-tokens
description: Baja el consumo de tokens de Claude Code. Mide qué chats gastan más, encuentra plugins y conectores encendidos que Henry no usa y los apaga (se pueden volver a prender). Úsala cuando diga "gasto muchos tokens", "se me acaba rápido el límite", "ahorra tokens", "baja el consumo", "modo ahorro", "optimiza Claude", o "apaga/prende Higgsfield, vidIQ, Notion…".
---

# Ahorrar tokens

En cada respuesta Claude vuelve a leer toda la conversación. Por eso el gasto es, más o menos,
**tamaño del chat × número de respuestas**. Se ataca por dos lados: arrancar liviano y no alargar chats.

Script: `~/.claude/skills/ahorrar-tokens/scripts/ahorro.py` (solo Python, no gasta tokens).

## 1. Medir
`python ~/.claude/skills/ahorrar-tokens/scripts/ahorro.py`

Muestra los chats que más gastan, con cuánto arrancaron, y los plugins y conectores encendidos con sus usos.

## 2. Apagar lo que no se usa
- Plugin: `claude plugin disable <id>` · volver: `claude plugin enable <id>`
- Conector de claude.ai: `python …/ahorro.py apagar "Higgsfield"` · volver: `… prender "Higgsfield"`
- Antes de apagar, busca el nombre en `~/Desktop/Claude/cerebro/proyectos/`. Lo que sí se usa no se
  apaga sin preguntar. Dile a Henry qué apagaste y cómo volverlo a prender.
- Los cambios se ven completos al abrir un chat nuevo. El aviso "blocked by enterprise policy" sale por
  este ajuste (`deniedMcpServers`), no por una empresa.
- Si un plugin solo sirve en un proyecto, apágalo en general y préndelo en
  `<proyecto>/.claude/settings.local.json` con `enabledPlugins`.

## 3. Modo ahorro (mientras trabajas)
- Busca con Grep y lee solo las líneas necesarias; no releas archivos que ya están en el chat.
- Recorta salidas largas (`head`, `tail`, filtros). Evita capturas si el texto de la página basta.
- Agrupa comandos independientes en una sola respuesta.
- Un agente gasta tokens aparte, pero no llena el chat principal. Úsalo solo si evita leer muchas
  páginas, archivos o imágenes; para algo corto, hazlo directo. Uno a la vez:
  `Explore` (haiku, buscar en el código) · `investigador` (sonnet, internet) · `implementer` (sonnet,
  escribir un plan ya decidido) · `revisor-video` (sonnet, mirar un video) · `revisor` (opus, trabajo delicado).
- Al crear un agente, pon siempre la línea `tools:` solo con lo que usa. Medido el 2026-12-12: el arranque
  de cada agente bajó de unos 62.000 a 27.000 tokens.
- Responde corto y no repitas código que ya está en el archivo.

## 4. Hábitos para recordarle a Henry
- Un tema por chat. Tema nuevo, chat nuevo (`/clear`); si hay que llevar contexto, usa la skill `relevo`.
- Los chats se resumen solos al llegar a 200.000 tokens: `CLAUDE_CODE_AUTO_COMPACT_WINDOW` en `env` de
  `~/.claude/settings.json` (mínimo 100000). Henry prefiere no perder detalles: no bajarlo sin preguntarle.
- `/compact` cuando el chat se alargue y siga en el mismo tema. `/context` muestra qué lo llena.
- Sonnet (`/model`) para tareas sencillas; Opus para lo difícil.
- Juntar los pedidos en un solo mensaje.

## Comprobar
Abre un chat nuevo, escribe algo corto y vuelve a medir: la columna "arranque" debe bajar.
Referencia del 2026-12-12 (chat vacío): de unos 92.000 tokens a menos de 70.000. Varía algunos miles
según qué conectores alcancen a conectar.
