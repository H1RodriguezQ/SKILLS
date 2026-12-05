// Convierte una animación HTML (GSAP) en un video MP4, cuadro por cuadro.
// Uso:  node render.mjs <animacion.html> <salida.mp4> [--fps 30] [--escala 1]
//
// La página debe exponer `window.tl` (una timeline de GSAP) y tener un #lienzo
// con el tamaño final (por ejemplo 1080x1920). Aquí la timeline se pausa y se
// mueve al tiempo exacto de cada cuadro, así el video sale fluido aunque el PC sea lento.
// Necesita: Node 20+, ffmpeg en el PATH y `npm i playwright-core` (usa Edge o Chrome
// ya instalados; no descarga navegadores).
import { spawn } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import path from 'node:path';

const args = process.argv.slice(2);
const opt = (n, d) => { const i = args.indexOf(n); return i >= 0 ? Number(args[i + 1]) : d; };
const [entrada, salida] = args.filter((a, i) => !a.startsWith('--') && !['--fps', '--escala'].includes(args[i - 1]));
if (!entrada || !salida) { console.error('Uso: node render.mjs <animacion.html> <salida.mp4> [--fps 30] [--escala 1]'); process.exit(2); }
const FPS = opt('--fps', 30), ESCALA = opt('--escala', 1);

let chromium;
try { ({ chromium } = await import('playwright-core')); }
catch { try { ({ chromium } = await import('playwright')); } catch { console.error('Falta playwright-core. Instálalo en la carpeta del proyecto:  npm i playwright-core'); process.exit(1); } }

// Primero el Chromium de Playwright (si está instalado); si no, Edge (viene con Windows) o Chrome.
// Se puede forzar con la variable NAVEGADOR=msedge | chrome.
async function abrir() {
  const orden = process.env.NAVEGADOR ? [process.env.NAVEGADOR] : [undefined, 'msedge', 'chrome'];
  for (const channel of orden) {
    try { return await chromium.launch(channel ? { channel } : {}); } catch { /* probar el siguiente */ }
  }
  console.error('No encontré Edge, Chrome ni Chromium para grabar.'); process.exit(1);
}

const navegador = await abrir();
const url = pathToFileURL(path.resolve(entrada)).href + '?render=1';
const errores = [];

// Abre la animación y espera a que exista la timeline (revisa cada 200 ms, máximo 30 s)
async function cargar(opciones) {
  const p = await navegador.newPage(opciones);
  p.on('pageerror', e => errores.push(e.message));
  await p.goto(url, { waitUntil: 'domcontentloaded' });
  for (let i = 0; !(await p.evaluate(() => !!window.tl)); i++) {
    if (i > 150) { console.error('La página no expone window.tl (la timeline de GSAP).', errores.join(' | ')); process.exit(1); }
    await new Promise(r => setTimeout(r, 200));
  }
  // Si la página usa fuentes de internet y una se demora, no esperar para siempre
  await p.evaluate(() => Promise.race([document.fonts.ready, new Promise(r => setTimeout(r, 15000))]));
  return p;
}

// 1) Medir el lienzo y la duración. 2) Abrir otra pestaña YA del tamaño final
// (cambiar el tamaño de la ventana después de cargar congela algunos navegadores).
const medir = await cargar();
const { ancho, alto, duracion } = await medir.evaluate(() => {
  const l = document.getElementById('lienzo');
  return { ancho: l.offsetWidth, alto: l.offsetHeight, duracion: window.tl.duration() };
});
await medir.close();
const pagina = await cargar({ viewport: { width: ancho, height: alto }, deviceScaleFactor: ESCALA });
const total = Math.ceil(duracion * FPS);
console.log(`Grabando ${ancho * ESCALA}x${alto * ESCALA}, ${duracion.toFixed(1)} s, ${total} cuadros a ${FPS} fps…`);

const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
  '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', '18', '-movflags', '+faststart', salida], { stdio: ['pipe', 'inherit', 'inherit'] });
ff.on('error', () => { console.error('No encontré ffmpeg en el PATH.'); process.exit(1); });

const lienzo = pagina.locator('#lienzo');
for (let i = 0; i < total; i++) {
  await pagina.evaluate(t => { window.tl.seek(t, false); }, i / FPS); // sin devolver la timeline (es enorme y congela la grabación)
  const png = await lienzo.screenshot({ type: 'png', animations: 'disabled', timeout: 60000 });
  if (!ff.stdin.write(png)) await new Promise(r => ff.stdin.once('drain', r));
  if (i % FPS === 0) process.stdout.write(`\r${Math.round((i / total) * 100)} %`);
}
ff.stdin.end();
await new Promise(r => ff.on('close', r));
await navegador.close();
console.log(`\r100 % → ${salida}`);
if (errores.length) console.warn('Avisos de la página:', errores.join(' | '));
