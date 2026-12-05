# Portafolio de Henry Rodríguez Quintero

Sitio estático (HTML, CSS y JavaScript, sin compilar).

- `index.html`: portafolio en 3D. Miles de partículas (Three.js, sin modelos) siguen el mouse y, al hacer scroll, cambian de forma según el proyecto: esfera → QR (Apolo) → poste de barbería (Tauros) → onda sísmica → globo (Ahorcado) → gorra (CAPS) → galaxia (habilidades) → «HENRY» (contacto).
- `caps-3d/`: página de producto en 3D de CAPS Store (Three.js + GSAP ScrollTrigger). La gorra está hecha con formas en código, sin modelos ni imágenes externas.
- `img/`: capturas en WebP (960 px) + `apolo-invitacion.jpg` para la vista previa al compartir.

## Ver en local
```bash
python -m http.server 8000
```
y abrir http://localhost:8000

## Publicar
Importar este repositorio en Vercel (Add New → Project). No necesita configuración: es un sitio estático.

## Pendiente
- Agregar correo y LinkedIn en la sección de contacto.
