# Herramientas gratis

## Voces (texto a voz) gratis
- Video recomendado: https://www.youtube.com/watch?v=PsmPTFPmjJI
  (compartido por Henry; explica cómo tener voces gratis).
- Pendiente: anotar aquí qué herramienta usa el video y los pasos, una vez probado.

## Skills
- `find-skills` de vercel-labs: https://skills.sh/vercel-labs/skills/find-skills
  Instalación: `npx skills add https://github.com/vercel-labs/skills --skill find-skills`

## GitHub CLI (gh)
- 2026-12-05 Instalado en HENRY-PC (desde https://cli.github.com, porque no hay winget) y con sesión iniciada (`gh auth login`). Crear repos: `gh repo create <nombre> --public`. Las sesiones de Claude en la nube NO pueden crear repos (GitHub lo bloquea); eso se hace desde el PC.

## Quitar fondo de fotos de personas (local, sin subir nada)
- 2026-12-20 `rembg` con modelo `u2net_human_seg` (Henry lo instaló; corre en el PC, las fotos no salen). Solo color (umbral de fondo) falla → usar el modelo.
- 2026-12-20 Bordes en escalera (nariz, pelo): calcular la máscara pequeña (375×500) pero recortar a 1200 px con alfa suave: subir bilineal, desenfoque gaussiano σ=2, umbral 0.6 con contraste ×2.5.
- 2026-12-20 Cerrar huecos solo en manchas < 2 % de la imagen; un cierre sin límite rellena pelo y ropa. Quitar píxeles de pared blanca pegados al borde.

## PDF sin librerías extra
- 2026-12-20 Sin reportlab/fpdf: armar páginas A4 con PIL (1240×1754 a 150 dpi, fuentes de `C:/Windows/Fonts`) y guardar con `save_all=True, append_images=[...]`. Revisar cada página como PNG antes de enviar.
