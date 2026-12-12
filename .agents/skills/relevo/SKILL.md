---
name: relevo
description: Guarda un resumen del trabajo actual para seguir en otro chat o en otra IA sin perder nada. Úsala cuando Henry diga "relevo", "me queda poco límite", "se me acaba el límite", "pasa esto a otro chat", "resume para seguir después", "quiero seguir en Gemini/ChatGPT", o cuando un chat ya esté muy largo y cambie de tema.
---

# Relevo: pasar el trabajo a otro chat

Se usa **antes** de llegar al límite; después Claude ya no puede responder. Sé rápido: usa lo que
ya está en la conversación. Solo verifica el estado de git si hubo cambios en un repo.

## Pasos
1. Mira la carpeta `~/Desktop/Claude/cerebro/chats/`. Si ya hay un archivo del tema, léelo y
   actualízalo; si no, crea `<tema>.md`. No toques los de otros temas.
2. Escribe con este formato, máximo unas 40 líneas:

   ```markdown
   # <Tema>: relevo del AAAA-MM-DD HH:MM

   **Objetivo:** <qué quiere lograr Henry>
   **Carpeta:** <ruta completa del proyecto>

   ## Hecho
   ## Decisiones (y por qué)
   ## Archivos tocados
   ## No funcionó (no repetir)
   ## Sigue
   1. <próximo paso exacto, con comando o archivo>
   ## Sin verificar
   ```
3. Separa lo comprobado de lo que falta probar. Si algo falló, dilo.
4. Enlaza los archivos por ruta completa; no copies su contenido.
5. Dale a Henry un bloque listo para pegar, según a dónde vaya:
   - **Otro chat de Claude:** `Lee C:\Users\PC HENRY\Desktop\Claude\cerebro\chats\<tema>.md y sigue
     desde "Sigue". Comprueba el estado actual antes de cambiar algo.`
   - **Otra IA (Gemini, ChatGPT):** no puede leer el PC, así que pega el resumen completo y solo el
     código imprescindible. Quita nombres de clientes, correos, teléfonos y rutas personales.

## Reglas
- Nunca escribas contraseñas, tokens, claves ni datos personales de terceros.
- No hagas commit de `cerebro/chats/`: puede tener temas privados (postulaciones, clientes).
- Si Henry sigue en el mismo tema y en el mismo chat, no hace falta relevo: recomienda `/compact`.
