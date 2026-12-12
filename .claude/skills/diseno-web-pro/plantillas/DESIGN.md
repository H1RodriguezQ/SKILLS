# DESIGN.md — <Nombre del proyecto>

> Reglas de diseño de este proyecto. Claude las lee ANTES de tocar la interfaz y revisa contra ellas DESPUÉS.
> Cambiar una regla = decisión de Henry (anótala abajo con fecha).

## 1. Personalidad
- En 3 palabras: <ej.: elegante, cálido, confiable>
- Para quién: <público>
- Referencias (inspiración, no copia): <url1>, <url2>  → ver `referencias/`
- NO se parece a: <ej.: plantillas genéricas de IA con degradado morado y emojis>

## 2. Color (tokens; usar SIEMPRE variables CSS, nunca colores sueltos)
| Token | Valor | Uso |
|---|---|---|
| `--fondo` | #… | fondo principal |
| `--superficie` | #… | tarjetas, paneles |
| `--texto` | #… | texto principal (contraste ≥ 4.5:1 con el fondo) |
| `--suave` | #… | texto secundario (contraste ≥ 4.5:1) |
| `--acento` | #… | botones principales, enlaces, detalles (máx. ~10 % de la pantalla) |
| `--borde` | #… | bordes y divisores |
| Modo oscuro | sí/no | si sí, cada token con su versión oscura |

## 3. Tipografía
- Títulos: <fuente> · Texto: <fuente> · Código/datos: <fuente> (máx. 2–3 familias)
- Escala (px): 12 · 14 · 16 (texto base) · 20 · 24 · 32 · 48 · 64 — nada fuera de la escala
- Interlineado: texto 1.6 · títulos 1.1 · largo de línea máx. ~70 caracteres

## 4. Espacio y forma
- Escala de espacios (px): 4 · 8 · 12 · 16 · 24 · 32 · 48 · 64 · 96
- Radios: <ej.: 8 px controles, 16 px tarjetas, 999 px pastillas>
- Sombras: <máx. 2 niveles; describirlas>
- Ancho máximo del contenido: <ej.: 1120 px> · márgenes laterales en celular: 16 px

## 5. Componentes (cómo se ven y se comportan)
- Botón principal / secundario: <descripción, estados hover, focus visible, deshabilitado>
- Tarjeta, campo de formulario, navegación, pie de página: <…>

## 6. Movimiento
- Duraciones: 150–250 ms (micro), 400–700 ms (entradas). Curva: <ease-out / power3.out>
- Qué se anima: <entradas al hacer scroll, hover>. Qué NO: <nada que retrase el contenido>
- Siempre respetar `prefers-reduced-motion`.

## 7. Prohibido
- Degradados morado-azul genéricos, emojis como iconos, sombras exageradas, texto gris claro sobre blanco
- Más de un acento de color, más de 3 tipografías, tamaños fuera de la escala
- Lorem ipsum o datos inventados (logros, clientes, cifras)

## 8. Definición de "terminado"
- [ ] `revisar.mjs` en verde (computador y celular): sin errores, sin scroll horizontal, accesibilidad sin fallos
- [ ] Capturas revisadas contra este archivo, sección por sección
- [ ] Funciona en celular de 390 px y en computador de 1440 px
- [ ] Imágenes optimizadas (< 300 KB) y con `alt`

## Decisiones
- AAAA-MM-DD <decisión y por qué>
