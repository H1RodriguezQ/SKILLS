// Revisión automática de una web antes de entregarla (la parte "que Claude revise su propio trabajo").
// Uso:  node revisar.mjs <url o archivo.html> [carpeta-salida]
//   Ej.: node revisar.mjs http://localhost:8000   |   node revisar.mjs index.html
// Necesita: Node 20+ y, en la carpeta donde se ejecuta, `npm i playwright-core axe-core`
// (usa Edge o Chrome ya instalados; no descarga navegadores).
//
// Qué revisa, en computador (1440x900) y celular (390x844):
//   - Capturas de pantalla completas → para mirarlas y comparar con el DESIGN.md
//   - Errores de JavaScript y recursos que no cargan (404)
//   - Scroll horizontal (algo se sale de la pantalla)
//   - Accesibilidad con axe-core (contraste, textos alternativos, etiquetas, orden de títulos…)
//   - Imágenes sin alt, imágenes muy pesadas, textos con letra menor a 12 px
//   - Tiempo de carga aproximado
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
import { createRequire } from 'node:module';

const [objetivo, salidaArg] = process.argv.slice(2);
if (!objetivo) { console.error('Uso: node revisar.mjs <url o archivo.html> [carpeta-salida]'); process.exit(2); }
const url = /^https?:\/\//.test(objetivo) ? objetivo : pathToFileURL(path.resolve(objetivo)).href;
const salida = path.resolve(salidaArg || 'revision');
fs.mkdirSync(salida, { recursive: true });

const require = createRequire(path.join(process.cwd(), 'x.js'));
let chromium, axeFuente;
try { ({ chromium } = require('playwright-core')); } catch { try { ({ chromium } = require('playwright')); } catch { console.error('Falta playwright-core:  npm i playwright-core axe-core'); process.exit(1); } }
try { axeFuente = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8'); } catch { console.warn('(Sin axe-core: se omite la revisión de accesibilidad. Instálalo con  npm i axe-core)'); }

async function abrir() {
  const orden = process.env.NAVEGADOR ? [process.env.NAVEGADOR] : [undefined, 'msedge', 'chrome'];
  for (const channel of orden) { try { return await chromium.launch(channel ? { channel } : {}); } catch {} }
  console.error('No encontré Edge, Chrome ni Chromium.'); process.exit(1);
}

const navegador = await abrir();
const vistas = [
  { nombre: 'computador', viewport: { width: 1440, height: 900 } },
  { nombre: 'celular', viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2 },
];
const informe = [];

for (const v of vistas) {
  const ctx = await navegador.newContext({ viewport: v.viewport, isMobile: v.isMobile, hasTouch: v.hasTouch, deviceScaleFactor: v.deviceScaleFactor || 1 });
  const p = await ctx.newPage();
  const errores = [], fallidos = [];
  p.on('pageerror', e => errores.push(e.message.split('\n')[0]));
  p.on('console', m => { if (m.type() === 'error') errores.push(m.text().slice(0, 200)); });
  p.on('response', r => { if (r.status() >= 400) fallidos.push(`${r.status()} ${r.url().slice(0, 120)}`); });
  const t0 = Date.now();
  await p.goto(url, { waitUntil: 'load', timeout: 60000 }).catch(e => errores.push('No cargó: ' + e.message.split('\n')[0]));
  const carga = ((Date.now() - t0) / 1000).toFixed(1);
  // Bajar hasta el final para que se activen las animaciones al hacer scroll y las imágenes diferidas
  await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight / 2) { scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); });
  await p.waitForTimeout(800);
  await p.screenshot({ path: path.join(salida, `${v.nombre}.png`), fullPage: true });

  const datos = await p.evaluate(() => {
    const doc = document.documentElement;
    const desborde = doc.scrollWidth > innerWidth + 1;
    const culpables = desborde ? [...document.querySelectorAll('body *')].filter(el => el.getBoundingClientRect().right > innerWidth + 1)
      .slice(0, 5).map(el => el.tagName.toLowerCase() + (el.id ? '#' + el.id : '') + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : '')) : [];
    const sinAlt = [...document.images].filter(i => !i.hasAttribute('alt')).map(i => i.src.split('/').pop()).slice(0, 10);
    const pequenos = [...document.querySelectorAll('p, li, a, span, button, label')].filter(el => el.textContent.trim() && parseFloat(getComputedStyle(el).fontSize) < 12).length;
    const pesadas = performance.getEntriesByType('resource').filter(r => r.initiatorType === 'img' && r.transferSize > 300000)
      .map(r => `${r.name.split('/').pop()} (${Math.round(r.transferSize / 1024)} KB)`);
    const titulos = [...document.querySelectorAll('h1,h2,h3,h4')].map(h => h.tagName).join(' ');
    return { desborde, culpables, sinAlt, pequenos, pesadas, h1: document.querySelectorAll('h1').length, titulos, title: document.title, desc: !!document.querySelector('meta[name="description"]') };
  });

  let a11y = null;
  if (axeFuente) {
    await p.addScriptTag({ content: axeFuente });
    a11y = await p.evaluate(async () => (await window.axe.run(document, { resultTypes: ['violations'] })).violations
      .map(x => ({ id: x.id, impacto: x.impact, ayuda: x.help, casos: x.nodes.length, ejemplo: x.nodes[0]?.target?.join(' ') })));
  }
  informe.push({ vista: v.nombre, carga, errores, fallidos, ...datos, a11y });
  await ctx.close();
}
await navegador.close();

// Informe en Markdown (para leerlo Claude y Henry)
const L = [`# Revisión de ${objetivo}`, '', `Capturas: ${salida}${path.sep}computador.png y celular.png`, ''];
let problemas = 0;
for (const r of informe) {
  L.push(`## ${r.vista} (cargó en ${r.carga} s)`);
  const item = (ok, txt) => { if (!ok) problemas++; L.push(`- ${ok ? '✅' : '❌'} ${txt}`); };
  item(!r.errores.length, r.errores.length ? `Errores de JavaScript: ${r.errores.join(' | ')}` : 'Sin errores de JavaScript');
  item(!r.fallidos.length, r.fallidos.length ? `Recursos que fallan: ${r.fallidos.join(' | ')}` : 'Todos los recursos cargan');
  item(!r.desborde, r.desborde ? `Scroll horizontal: se salen de la pantalla ${r.culpables.join(', ')}` : 'Sin scroll horizontal');
  item(!r.sinAlt.length, r.sinAlt.length ? `Imágenes sin alt: ${r.sinAlt.join(', ')}` : 'Todas las imágenes tienen alt');
  item(!r.pesadas.length, r.pesadas.length ? `Imágenes pesadas (>300 KB): ${r.pesadas.join(', ')}` : 'Imágenes livianas');
  item(r.pequenos === 0, r.pequenos ? `${r.pequenos} textos con letra menor a 12 px` : 'Tamaños de letra legibles');
  item(r.h1 === 1, `Títulos h1: ${r.h1} (debe haber 1). Orden: ${r.titulos || '—'}`);
  item(!!r.title && r.desc, `Título de la pestaña: "${r.title || 'FALTA'}" · meta description: ${r.desc ? 'sí' : 'FALTA'}`);
  if (r.a11y) {
    if (!r.a11y.length) L.push('- ✅ Accesibilidad (axe): sin problemas');
    for (const x of r.a11y) { problemas++; L.push(`- ❌ Accesibilidad [${x.impacto}] ${x.ayuda} (${x.casos} casos, ej.: \`${x.ejemplo}\`)`); }
  }
  L.push('');
}
L.push(problemas ? `**${problemas} problemas por corregir.** Revisa también las capturas contra el DESIGN.md.` : '**Todo en verde.** Falta la revisión visual de las capturas contra el DESIGN.md.');
fs.writeFileSync(path.join(salida, 'informe.md'), L.join('\n'));
console.log(L.join('\n'));
