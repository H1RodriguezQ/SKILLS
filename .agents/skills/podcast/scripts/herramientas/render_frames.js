// Captura cuadros de animaciones HTML con el Chrome instalado (tiempo congelado, cuadro por cuadro).
// Uso: node render_frames.js trabajos.json   [{html, carpeta, cuadros, w, h}]
const puppeteer = require('puppeteer-core');
const fs = require('fs'), path = require('path');
(async () => {
  const jobs = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
  const b = await puppeteer.launch({ executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: true });
  const p = await b.newPage();
  for (const j of jobs) {
    await p.setViewport({ width: j.w, height: j.h });
    await p.goto(require('url').pathToFileURL(j.html).href, { waitUntil: 'networkidle0' });
    await p.evaluate(() => document.fonts.ready);
    fs.mkdirSync(j.carpeta, { recursive: true });
    for (let f = 0; f < j.cuadros; f++) {
      await p.evaluate(ms => document.getAnimations().forEach(a => a.currentTime = ms), f * 1000 / 30);
      await p.screenshot({ path: path.join(j.carpeta, String(f).padStart(4, '0') + '.png') });
    }
    process.stdout.write('.');
  }
  await b.close();
  console.log(' listo');
})();
