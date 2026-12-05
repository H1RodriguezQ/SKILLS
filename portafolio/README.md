<div align="center">

<img src="docs/banner.webp" alt="Portafolio de Henry Rodríguez Quintero: una esfera de partículas doradas junto al título «Construyo apps que la gente de verdad usa»" width="100%">

# Henry Rodríguez Quintero

**Ingeniero de Software · Bucaramanga, Colombia**

Un portafolio en 3D donde miles de partículas cambian de forma según el proyecto que estás viendo.

![HTML5](https://img.shields.io/badge/HTML5-07080d?style=for-the-badge&logo=html5&logoColor=e0b25a)
![CSS3](https://img.shields.io/badge/CSS3-07080d?style=for-the-badge&logo=css&logoColor=e0b25a)
![JavaScript](https://img.shields.io/badge/JavaScript-07080d?style=for-the-badge&logo=javascript&logoColor=e0b25a)
![Three.js](https://img.shields.io/badge/Three.js-07080d?style=for-the-badge&logo=threedotjs&logoColor=e0b25a)
![Vercel](https://img.shields.io/badge/Vercel-07080d?style=for-the-badge&logo=vercel&logoColor=e0b25a)

[Proyectos](#-los-proyectos) · [Cómo funciona](#-cómo-funciona) · [Verlo en tu PC](#-verlo-en-tu-pc) · [Publicar](#-publicarlo-gratis-en-vercel)

</div>

---

## ✦ Mira cómo se transforma

<div align="center">
<img src="docs/demo.webp" alt="Recorrido del sitio: al hacer scroll las partículas pasan de esfera a código QR, poste de barbería, onda sísmica, globo, gorra, galaxia y el nombre HENRY" width="100%">
</div>

Mueve el mouse y las partículas se apartan. Baja con el scroll y se deshacen en un remolino para formar la figura del siguiente proyecto. Cada sección cambia también el color del sitio.

## ✦ Las 8 formas

<table>
  <tr>
    <td align="center" width="25%"><img src="docs/formas/inicio.webp" alt="Esfera de partículas doradas"><br><b>Esfera</b><br><sub>Inicio</sub></td>
    <td align="center" width="25%"><img src="docs/formas/apolo.webp" alt="Código QR de partículas"><br><b>Código QR</b><br><sub>Apolo UDES</sub></td>
    <td align="center" width="25%"><img src="docs/formas/tauros.webp" alt="Poste de barbería rojo, blanco y azul"><br><b>Poste de barbería</b><br><sub>Tauros Barbería</sub></td>
    <td align="center" width="25%"><img src="docs/formas/sismos.webp" alt="Onda sísmica naranja"><br><b>Onda sísmica</b><br><sub>Riesgo sísmico</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="docs/formas/ahorcado.webp" alt="Globo terráqueo con puntos dorados"><br><b>Globo con capitales</b><br><sub>El Ahorcado</sub></td>
    <td align="center"><img src="docs/formas/caps.webp" alt="Gorra de seis paneles"><br><b>Gorra</b><br><sub>CAPS Store</sub></td>
    <td align="center"><img src="docs/formas/mas.webp" alt="Galaxia espiral"><br><b>Galaxia</b><br><sub>Habilidades</sub></td>
    <td align="center"><img src="docs/formas/contacto.webp" alt="La palabra HENRY hecha de partículas"><br><b>HENRY</b><br><sub>Contacto</sub></td>
  </tr>
</table>

Ninguna figura es un modelo 3D descargado: todas se calculan con código (fórmulas para la esfera, la onda y la galaxia; una cuadrícula para el QR; un texto dibujado y muestreado para el nombre).

## ✦ Los proyectos

| | Proyecto | Qué es | Tecnologías | Enlaces |
|:-:|---|---|---|---|
| 01 | **Apolo UDES** | Control de acceso con QR para las ceremonias de grado de la UDES | Flutter · Firebase · Apps Script · CI | [Sitio](https://apolo-udes.web.app) · [Código](https://github.com/H1RodriguezQ/Apolo_Udes) |
| 02 | **Tauros Barbería** | Agendamiento de citas en línea con panel de administración | JavaScript · Vercel | [Sitio](https://tauros-barberia-app.vercel.app) · [Código](https://github.com/H1RodriguezQ/tauros-barberia-app) |
| 03 | **Riesgo sísmico de Santander** | Clasifica el riesgo de cada municipio con datos del SGC, DANE y UNGRD | Python · scikit-learn · XGBoost · Streamlit | [Código](https://github.com/H1RodriguezQ/sismos-santander) |
| 04 | **El Ahorcado de las capitales** | Juego con las 32 capitales de Colombia, por regiones y niveles | JavaScript · Vercel | [Jugar](https://ahorcadocapitales.vercel.app) · [Código](https://github.com/H1RodriguezQ/Ahorcado-capitales) |
| 05 | **CAPS Store** | Tienda de gorras con página de producto en 3D | Three.js · GSAP | [3D](caps-3d/) · [Código](https://github.com/H1RodriguezQ/TiendasGorras) |
| 06 | **Newton-Raphson** y **CRUD Estudiantes** | Métodos numéricos y una app web de registro | Python · JavaScript | [Newton](https://github.com/H1RodriguezQ/newton-raphson) · [CRUD](https://github.com/H1RodriguezQ/crud-estudiantes) |

## ✦ Cómo funciona

```mermaid
flowchart LR
    A[Scroll de la página] --> B[Etapa<br/>0 = inicio · 1 = Apolo · …]
    B --> C[Mezcla la figura actual<br/>con la siguiente]
    M[Mouse] --> D[Aparta las partículas<br/>cercanas]
    C --> E[9.000 partículas<br/>Three.js]
    D --> E
    E --> F[Pantalla a ~60 fps]
```

- **Una sola escena fija** detrás del texto: un `<canvas>` con Three.js y un sombreador propio que dibuja cada partícula como un punto de luz suave.
- **La posición del scroll** se convierte en una *etapa*. Entre dos secciones, cada partícula viaja de su lugar en una figura a su lugar en la siguiente, con un remolino a mitad de camino. Mientras lees una sección, la figura se queda quieta.
- **La figura se ubica del lado contrario al texto**; en el celular va arriba y el texto abajo, en tarjetas con fondo desenfocado.
- **Sin librerías extra**: solo Three.js desde un CDN. Las fuentes son de Google Fonts (Syne, Fraunces y Space Grotesk).

### Pensado para todos

- ♿ Respeta `prefers-reduced-motion`: sin remolinos ni giros, la figura cambia de una vez.
- 📱 Menos partículas en el celular (4.200) y sin scroll horizontal a 390 px.
- 🛟 Si el navegador no tiene 3D o falla el JavaScript, el contenido se lee igual.
- ⌨️ Enlace para saltar al contenido y borde visible al navegar con el teclado.
- 🪶 Capturas en WebP (≈80 KB en total).

## ✦ Verlo en tu PC

**Opción rápida:** abre la carpeta `portafolio` y haz doble clic en `index.html`. Necesita internet (carga Three.js y las fuentes).

**Con servidor local** (PowerShell, desde la carpeta del repo):

```powershell
cd portafolio
python -m http.server 8000
```

Abre <http://localhost:8000>, baja despacio y mueve el mouse. Para detenerlo: `Ctrl + C`.

> Si la página sale negra: espera 2 segundos (los textos aparecen con una animación) y revisa que estés en la carpeta `portafolio`, la que tiene `index.html`.

## ✦ Publicarlo gratis en Vercel

1. Entra a [vercel.com](https://vercel.com) con tu cuenta de GitHub (plan Hobby, gratis).
2. **Add New → Project** e importa el repositorio.
3. Si el sitio está dentro de una carpeta (como `portafolio/` en SKILLS), en **Root Directory** elige esa carpeta. Si el repositorio es solo el portafolio, déjalo como está.
4. **Framework Preset:** `Other`. Sin comando de build. **Deploy**.

## ✦ Estructura

```
portafolio/
├── index.html        ← el portafolio 3D (HTML, CSS y JS en un solo archivo)
├── caps-3d/          ← página de producto 3D de CAPS Store (Three.js + GSAP)
├── img/              ← capturas de los proyectos (WebP)
└── docs/             ← imágenes de este README (banner, recorrido, figuras)
```

---

<div align="center">

**¿Construimos algo juntos?**

[![GitHub](https://img.shields.io/badge/GitHub-H1RodriguezQ-07080d?style=for-the-badge&logo=github&logoColor=e0b25a)](https://github.com/H1RodriguezQ)

<sub>Hecho a mano con Three.js · Bucaramanga, 2026</sub>

</div>
