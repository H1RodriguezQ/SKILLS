// Mapa mundial de puntos (SVG) a partir de Natural Earth 110m. Uso: node mapa_puntos.mjs salida.svg
import fs from 'fs';
import { feature } from 'topojson-client';
import { geoEqualEarth, geoContains } from 'd3-geo';
const world = JSON.parse(fs.readFileSync(new URL('./node_modules/world-atlas/land-110m.json', import.meta.url)));
const land = feature(world, world.objects.land);
const W = 1500, H = 730, paso = 13;
const proj = geoEqualEarth().fitSize([W, H], { type: 'Sphere' });
let dots = '';
for (let y = paso / 2; y < H; y += paso) for (let x = paso / 2; x < W; x += paso) {
  const ll = proj.invert([x, y]);
  if (ll && ll[1] > -58 && geoContains(land, ll)) dots += `<circle cx="${x.toFixed(1)}" cy="${y.toFixed(1)}" r="3.1"/>`;
}
// mercados de ejemplo para la animación (sin origen: el caso no dice el país de Sata Data)
const mercados = [[-99, 19], [-47, -23], [-3, 40], [10, 51], [77, 20], [114, 22], [139, 35], [151, -33]];
const pins = mercados.map(([lo, la], i) => { const [x, y] = proj([lo, la]); return `<g class="pin" style="--i:${i}"><circle class="ring" cx="${x}" cy="${y}" r="9"/><circle class="core" cx="${x}" cy="${y}" r="9"/></g>`; }).join('');
fs.writeFileSync(process.argv[2], `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><g class="land">${dots}</g>${pins}</svg>`);
console.log('mapa listo');
