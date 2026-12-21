---
name: diseno-web-pro
description: Hace que las webs que crea Claude se vean profesionales y no genéricas, con el método "reglas + referencias + revisión propia". Crea un DESIGN.md con el sistema de diseño del proyecto, extrae el estilo de webs de referencia que le gustan a Henry, y antes de entregar revisa su propio trabajo con capturas en computador y celular, errores, scroll horizontal y accesibilidad (axe). Úsala al crear o rediseñar cualquier página o app web (portafolio, Tauros, Klipsale, landing pages), o cuando Henry diga "que se vea profesional", "mejora el diseño", "no quiero que parezca hecho con IA", "hazlo como esta web", "revisa el diseño".
---

# Diseño web profesional: reglas + referencias + revisión

Idea (reels de Migue Baena): no pedir "hazme una web bonita"; darle a Claude **reglas**, **referencias**
y **herramientas para comprobar su propio trabajo**.

Archivos de esta skill:
- `plantillas/DESIGN.md`: plantilla del sistema de diseño del proyecto.
- `scripts/extraer-estilo.mjs`: saca colores, tipografías, tamaños, radios, sombras y espaciados de una web de referencia.
- `scripts/revisar.mjs`: revisión automática (capturas computador/celular, errores, scroll horizontal, accesibilidad, imágenes, títulos).

Preparación (una vez por proyecto, en su carpeta): `npm i -D playwright-core axe-core`
(usa Edge de Windows; no descarga navegadores). Copia los dos scripts a una carpeta `herramientas/` del proyecto
o ejecútalos con la ruta completa de la skill.

## 1. Reglas: DESIGN.md
- Si el proyecto no tiene `DESIGN.md` en la raíz, créalo desde la plantilla **con Henry**: pregunta personalidad
  (3 palabras), público, referencias y lo que NO quiere. Si ya hay un sitio, extrae sus valores reales primero
  (`extraer-estilo.mjs` sobre el sitio publicado o local) y propón ordenarlos en tokens.
- Si existe, **léelo antes de tocar cualquier interfaz** y respétalo. Si algo pide romper una regla, pregunta.
- Pasa los tokens a variables CSS (`:root { --fondo: …; }`) y usa solo esas variables.

## 2. Referencias
1. Pide a Henry 1–3 webs que le gusten (o propón 3 del mismo rubro y que elija).
2. Por cada una: `node extraer-estilo.mjs <url> referencias/<nombre>.md` (guarda también una captura).
3. Mira la captura y la tabla; resume en el DESIGN.md **qué se toma** (paleta, ritmo, tipografía, tipo de
   animación) y qué no. **Inspiración, nunca copia**: nada de textos, logos, imágenes ni marca ajena.
4. ¿Faltan ideas, componentes, iconos o ilustraciones? Mira [recursos.md](recursos.md): sitios comprobados, con licencia
   y si sirven en HTML o solo en React.

## 3. Construir
- Mobile-first; contenido real (de las fichas del cerebro), nunca lorem ipsum ni datos inventados.
- Jerarquía clara: un h1, títulos en orden (h2 → h3, sin saltos), una acción principal por sección.
- Aplica la skill `frontend-design` si está disponible para la dirección estética.

## 4. Revisar su propio trabajo (obligatorio antes de decir "listo")
1. Sirve el sitio (`npx serve .` o `python -m http.server 8000`) y ejecuta:
   `node revisar.mjs http://localhost:8000 revision`
2. Corrige **todo lo ❌** del `revision/informe.md`.
3. **Mira las capturas** (`revision/computador.png`, `revision/celular.png`) contra el DESIGN.md, sección por sección:
   colores fuera de tokens, tamaños fuera de la escala, espacios desiguales, alineaciones, contraste, texto cortado.
4. Repite hasta que el informe esté en verde y las capturas cumplan. Muestra a Henry las capturas finales.
5. Opcional para rendimiento: `npx lighthouse <url> --view` (gratis, tarda ~1 min).

## 5. Guardar
- Anota en "Decisiones" del DESIGN.md los cambios de reglas, y en la ficha del proyecto del cerebro el estado.
- Commit y push del proyecto.

## Notas
- Si una web de referencia se queda en "Cargando…" (datos que no cargan), el extractor mide solo lo visible:
  usa otra página de ese sitio o una captura.
- Forzar navegador: `$env:NAVEGADOR="msedge"` (PowerShell) antes del comando.
