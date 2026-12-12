// Extrae el sistema de diseño de una web de referencia (la parte "dale referencias").
// Uso:  node extraer-estilo.mjs <url> [salida.md]
// Saca: colores más usados (texto, fondos, bordes), tipografías, escala de tamaños de letra,
// radios de borde, sombras, espaciados frecuentes, ancho máximo del contenido y una captura.
// Necesita: `npm i playwright-core` en la carpeta donde se ejecuta.
import fs from 'node:fs';
import path from 'node:path';
import { createRequire } from 'node:module';

const [url, salidaArg] = process.argv.slice(2);
if (!url) { console.error('Uso: node extraer-estilo.mjs <url> [salida.md]'); process.exit(2); }
const require = createRequire(path.join(process.cwd(), 'x.js'));
let chromium;
try { ({ chromium } = require('playwright-core')); } catch { try { ({ chromium } = require('playwright')); } catch { console.error('Falta playwright-core:  npm i playwright-core'); process.exit(1); } }

let nav;
for (const channel of process.env.NAVEGADOR ? [process.env.NAVEGADOR] : [undefined, 'msedge', 'chrome']) {
  try { nav = await chromium.launch(channel ? { channel } : {}); break; } catch {}
}
if (!nav) { console.error('No encontré Edge, Chrome ni Chromium.'); process.exit(1); }
const p = await nav.newPage({ viewport: { width: 1440, height: 900 } });
await p.goto(url, { waitUntil: 'networkidle', timeout: 60000 }).catch(() => p.goto(url, { waitUntil: 'load', timeout: 60000 }));
// Esperar a que el contenido deje de cambiar (pantallas de "Cargando…"): máximo 15 s
for (let i = 0, antes = -1, quietos = 0; i < 30 && quietos < 4; i++) {
  const ahora = await p.evaluate(() => document.querySelectorAll('body *').length + document.body.innerText.length);
  quietos = ahora === antes ? quietos + 1 : 0; antes = ahora;
  await p.waitForTimeout(500);
}
// Recorrer la página: muchas webs cargan o animan su contenido al hacer scroll
await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) { scrollTo(0, y); await new Promise(r => setTimeout(r, 150)); } scrollTo(0, 0); });
await p.waitForTimeout(1500);
const host = new URL(url).hostname.replace(/^www\./, '');
const captura = path.resolve(`referencia-${host}.png`);
await p.screenshot({ path: captura });

const d = await p.evaluate(() => {
  const cuenta = (m, k, peso = 1) => { if (k) m.set(k, (m.get(k) || 0) + peso); };
  const top = (m, n) => [...m.entries()].sort((a, b) => b[1] - a[1]).slice(0, n).map(([k, v]) => ({ k, v }));
  const hex = c => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const [r, g, b, a = 1] = m[1].split(/[ ,/]+/).map(Number); if (a < 0.1) return null;
    return '#' + [r, g, b].map(x => Math.round(x).toString(16).padStart(2, '0')).join('') + (a < 1 ? ` (${Math.round(a * 100)}%)` : ''); };
  const texto = new Map(), fondo = new Map(), borde = new Map(), fuentes = new Map(), tamanos = new Map(), radios = new Map(), sombras = new Map(), espacios = new Map();
  const visibles = [...document.querySelectorAll('body *')].filter(el => { const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; }).slice(0, 4000);
  for (const el of visibles) {
    const s = getComputedStyle(el), r = el.getBoundingClientRect(), area = Math.min(r.width * r.height, 500000);
    const tieneTexto = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
    if (tieneTexto) { cuenta(texto, hex(s.color), el.textContent.trim().length); cuenta(fuentes, s.fontFamily.split(',')[0].replace(/["']/g, '').trim()); cuenta(tamanos, `${Math.round(parseFloat(s.fontSize))}px / ${s.fontWeight}`); }
    cuenta(fondo, hex(s.backgroundColor), area / 1000);
    if (parseFloat(s.borderTopWidth) > 0) cuenta(borde, hex(s.borderTopColor));
    if (parseFloat(s.borderTopLeftRadius) > 0) cuenta(radios, s.borderTopLeftRadius);
    if (s.boxShadow !== 'none') cuenta(sombras, s.boxShadow.slice(0, 120));
    for (const prop of ['paddingTop', 'paddingLeft', 'marginBottom', 'gap', 'rowGap']) { const v = parseFloat(s[prop]); if (v >= 4 && v <= 160) cuenta(espacios, `${Math.round(v)}px`); }
  }
  const anchos = [...document.querySelectorAll('main *, section *, body > *')].map(el => getComputedStyle(el).maxWidth).filter(v => v.endsWith('px'));
  return {
    titulo: document.title, texto: top(texto, 6), fondo: top(fondo, 6), borde: top(borde, 4), fuentes: top(fuentes, 4),
    tamanos: top(tamanos, 10), radios: top(radios, 5), sombras: top(sombras, 4), espacios: top(espacios, 8),
    anchoMax: [...new Set(anchos)].slice(0, 4),
    animaciones: [...document.querySelectorAll('*')].filter(el => getComputedStyle(el).transitionDuration !== '0s').length,
  };
});
await nav.close();

const lista = (arr, fmt = x => `\`${x.k}\``) => arr.length ? arr.map(fmt).join(', ') : '—';
const md = `# Estilo de referencia: ${host}

Fuente: ${url} · Título: ${d.titulo}
Captura: ${captura}

| Elemento | Valores más usados (de más a menos) |
|---|---|
| Colores de texto | ${lista(d.texto)} |
| Colores de fondo | ${lista(d.fondo)} |
| Colores de borde | ${lista(d.borde)} |
| Tipografías | ${lista(d.fuentes)} |
| Tamaños de letra / peso | ${lista(d.tamanos)} |
| Radios de borde | ${lista(d.radios)} |
| Sombras | ${lista(d.sombras, x => '`' + x.k + '`')} |
| Espaciados frecuentes | ${lista(d.espacios)} |
| Ancho máximo del contenido | ${d.anchoMax.map(x => '`' + x + '`').join(', ') || '—'} |
| Elementos con transición | ${d.animaciones} |

> Usa esto como **inspiración** para el DESIGN.md del proyecto (paleta, escala, ritmo), no para copiar la web:
> no copies textos, logos, imágenes ni la marca de la referencia.
`;
const salida = path.resolve(salidaArg || `referencia-${host}.md`);
fs.writeFileSync(salida, md);
console.log(md);
