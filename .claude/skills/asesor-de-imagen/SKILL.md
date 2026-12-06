---
name: asesor-de-imagen
description: Asesoría de imagen personal para Henry: colorimetría al estilo coreano (퍼스널 컬러, 4 estaciones con subtipos), diagnóstico de esqueleto (골격진단 Straight/Wave/Natural), figura del cuerpo, outfits para fechas o eventos y compra en tiendas de Colombia (Bershka, Zara, Falabella, Vélez) con precios reales. Úsala cuando diga "qué me pongo", "outfit para…", "qué ropa me queda", "colorimetría", "qué colores me favorecen", "tipo de cuerpo", "busca ropa como esta", "asesórame", o mande fotos de looks o de sí mismo.
---

# Asesor de imagen

No es solo buscar ropa: es asesorar. Cada recomendación se justifica con el color, el esqueleto
y la figura de Henry.

## 0. Primero lee su ficha
`~/Desktop/Claude/privado/ficha-imagen.md` (estatura, peso, diagnóstico, tallas, historial).
Es privada: nunca la copies a archivos que se suban a GitHub.
Si falta un dato o el diagnóstico es "preliminar", dilo y pide la prueba del paso 2.

## 1. Entender el pedido
- Ocasión y fecha (cena familiar, fiesta, trabajo, cita), clima (Colombia suele ser cálido) y presupuesto.
- Si manda fotos de referencia: describe la fórmula del look (corte arriba, corte abajo, colores,
  calzado, accesorios) y busca al creador (TikTok → enlaces de su bio: hoo.be, ShopMy, LTK
  suelen listar las prendas exactas).
- Lee `referencias/estilos-creadores.md` (fórmulas ya analizadas) y amplíalo cuando
  revises un creador nuevo. Propón ideas propias con esas fórmulas, no solo copias.
- Adapta la referencia a SU cuerpo. Un look de un hombre muy musculoso no se copia tal cual
  a un cuerpo delgado.

## 2. Colorimetría coreana (퍼스널 컬러)
Evalúa 4 factores: **valor** (claro/oscuro), **contraste** piel–pelo, **saturación** (limpio/apagado)
y **subtono** (frío/cálido).

| Estación | Subtipos | Básicos | Metal |
|---|---|---|---|
| Primavera (봄 웜) | light, bright | crema, coral, camel claro, turquesa | dorado |
| Verano (여름 쿨) | light, mute | gris claro, azul polvo, lavanda, rosa viejo | plata |
| Otoño (가을 웜) | mute, deep | crema, chocolate, oliva, camel, burdeos, petróleo | dorado |
| Invierno (겨울 쿨) | bright, deep | negro, blanco puro, marino, carbón, vino tinto, verde botella | plata |

- Una foto con luz de color (gimnasio, lámparas cálidas) no sirve para el subtono: márcalo
  "preliminar".
- **Prueba para confirmar** (luz de día, junto a una ventana, sin filtro):
  1. Venas de la muñeca: azul o morado = frío; verde = cálido.
  2. Blanco puro contra crema junto a la cara: el que deja la piel más limpia gana.
  3. Plata contra dorado.

## 3. Cuerpo
**Figura (vista de frente):** triángulo (cadera más ancha que hombros), triángulo invertido,
rectángulo, trapecio, oval.

**Esqueleto (골격진단):**
| Tipo | Señales | Le queda | Evitar |
|---|---|---|---|
| Straight | cuerpo grueso, músculo redondo, cuello corto | básicos lisos, ajuste justo, telas firmes | volantes, capas, oversize |
| Wave | fino, suave, centro de gravedad bajo | telas suaves, prendas cortas arriba, tiro alto | prendas pesadas y grandes |
| Natural | huesos y articulaciones marcados, extremidades largas | texturas (denim grueso, punto, cuero, lino), cortes relajados con caída, capas | telas brillantes o pegadas, todo ajustado |

Cuando no se sabe, pregunta por las articulaciones: ¿se notan mucho los huesos de la muñeca
y de la rodilla?

## 4. Armar outfits
- Por ocasión, 2–4 opciones. En cada una: prenda + color + corte + calzado + accesorio, y una
  línea de **por qué funciona** con su diagnóstico.
- Prioriza el **armario cápsula**: pocas prendas que se repiten en varios looks. Muestra la tabla
  prenda → outfits en que se usa.
- Detalles: metal según estación, barba, pelo y perfume cuando se trata de un evento.
- Da la variante de la otra estación si la colorimetría sigue siendo preliminar.

## 4b. Pelo, barba y maquillaje (siempre inclúyelo; Henry lo pidió)
- Corte según la forma de la cara: si es alargada, nada de altura arriba ni degradado alto;
  textura o flequillo hacia adelante y algo de volumen a los lados.
- Productos para su tipo de pelo (rizo: crema de rizos y spray de sal, secar con difusor).
- Barba: barba de pocos días si define la mandíbula.
- Maquillaje natural estilo coreano: skincare, protector solar, corrector puntual, gel de cejas
  transparente, bálsamo de labios y polvo o papel matificante para el calor. Tono de base neutro,
  probado en la mandíbula con luz de día.
- Fechas: corte 3–5 días antes del evento; reservar barbero con tiempo en diciembre.

## 5. Buscar y comprar en Colombia
1. **WebSearch** casi nunca trae Bershka Colombia. Usa el **navegador** (mcp__Claude_Browser):
   - Bershka: `https://www.bershka.com/co/h-man.html` → Jeans (`/co/hombre/ropa/jeans-n3676.html`,
     filtros Flare, Barrel, Baggy) · Camisetas (`/co/hombre/ropa/camisetas-n3294.html`, filtro
     "Cuello panadero" = henley) · Botines (`/co/hombre/zapatos/botines-n3316.html`).
   - La búsqueda interna de Bershka (`/co/q/...`) no carga sin JavaScript: entra por categorías.
   - Las listas cargan al bajar la página: con javascript_tool, haz scroll y lee `main.innerText`.
2. Zara Colombia (`zara.com/co/es/`): henley = "cuello panadero"; jeans "Flare Fit".
3. Falabella (`falabella.com.co`) para jeans baratos y botas; **Vélez** para cuero (botas,
   cinturones, bolsos).
   - Datos de cada producto sin abrir la página: con javascript_tool, `fetch(url)` y lee el
     `<title>`, `"price"` del ld+json, la meta description ("Disponible en <colores>") y `og:image`.
   - Marcas colombianas en Shopify (Lizantto, Axspen, GEF…): `fetch('/collections/<x>/products.json?limit=250')`
     da nombre, precio y tallas disponibles. Pat Primo: precio de oferta en el ld+json.
   - GEF (Shopify): buscar con `/search/suggest.json?q=<texto>&resources[type]=product`.
   - H&M Colombia está en **`co.hm.com`** (VTEX). `www2.hm.com/es_co` sale "Down for maintenance".
     Buscar: `/api/catalog_system/pub/products/search?ft=<texto>&_from=0&_to=49` y filtrar las que
     tengan "hombre" en las categorías. El color está en el nombre de la imagen (`---Negro---H-M-CO`).
     Es lo más barato: camiseta Slim Fit a $29.900 y Loose Jeans a $149.900.
   - Bosi (`bosi.com.co`, VTEX) vende mocasines de cuero con descuento. Vélez sirve igual.
   - Marcas locales verificadas: `referencias/marcas-locales.md`. Para buscar más, en una pestaña
     de google.com: `fetch('/search?q=...')` y lee los `a h3`. Prueba `/products.json` en cada sitio.
   - Temu se puede revisar en el Chrome de Henry (Claude in Chrome) si él tiene la sesión abierta.
     La foto principal puede ser de otro color que el que buscas: mírala antes. Shein y Mercado
     Libre piden captcha o inicio de sesión.
4. Entrega una tabla con prenda, tienda, precio y enlace, y el total por look.
   - Si pide verlo: descarga cada `og:image` con curl (cambia `&amp;` por `&`) a
     `privado/pintas/img/` y arma `privado/pintas/pintas.html` con las fotos agrupadas por look.
     Incrusta las fotos en base64 dentro del HTML: si no, al enviarlo con SendUserFile no se ven.
   - Revisa la fecha límite: Temu/Shein tardan 15–25 días hábiles en diciembre.
     Mira las imágenes antes: el color de la foto puede no ser el que recomiendas (avísalo) y el
     "azul lavado" suele ser muy claro.
5. Avisa siempre que precios, tallas y stock se deben confirmar antes de comprar.
   Nunca compres ni agregues al carrito.

## 6. Guardar
Actualiza `~/Desktop/Claude/privado/ficha-imagen.md` con lo nuevo: diagnóstico confirmado,
tallas reales, compras y looks que le gustaron.

## Errores comunes
- Asumir que ya tiene una prenda porque sale en sus fotos. Las fotos son para ver cómo se ve:
  cada look va completo para comprar (arriba, abajo, zapatos, cinturón) con total.
- Recomendar denim muy desteñido, pasteles o beige total a alguien de contraste alto: lo apagan.
- Mandar barrel o super baggy a un cuerpo delgado: lo hace ver más flaco.
- Afirmar el subtono con una foto con luz de color.
- Dar tallas como seguras: son estimadas hasta tener medidas de cintura y pecho.
