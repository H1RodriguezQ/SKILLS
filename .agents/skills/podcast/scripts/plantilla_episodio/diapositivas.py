"""Genera las imágenes del video (1920x1080) y la portada (1080x1080) con HTML + Chrome headless.
Uso: python diapositivas.py   -> crea slides/<id>.png y portada.png
ESCENAS: (id, primer trozo de voz donde aparece). La mezcla usa esa lista para cambiar de imagen."""
import subprocess
from pathlib import Path

AQUI = Path(__file__).parent
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

# ==== DATOS DEL EPISODIO (cambiar) ====
SHOW = "Gobernanza y toma de decisiones"
EP = "Semana 7"
AUTOR = "Nombre del autor"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,600;9..144,800&family=Inter:wght@400;500;700&display=block');
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14202E;--paper:#F1EBE0;--acc:#D9532B;--mute:#8A8276;--line:#D8CFC0}
body{width:1920px;height:1080px;background:var(--paper);color:var(--ink);font-family:Inter,sans-serif;position:relative;overflow:hidden}
body:after{content:"";position:absolute;inset:0;opacity:.18;pointer-events:none;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3'/%3E%3C/filter%3E%3Crect width='300' height='300' filter='url(%23n)' opacity='.55'/%3E%3C/svg%3E")}
.rail{position:absolute;left:0;top:0;bottom:0;width:120px;background:var(--ink);color:var(--paper);display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:56px 0}
.rail .v{writing-mode:vertical-rl;transform:rotate(180deg);font:500 18px Inter;letter-spacing:.3em;text-transform:uppercase;opacity:.75}
.rail .dot{width:14px;height:14px;border-radius:50%;background:var(--acc)}
.main{position:absolute;left:220px;right:140px;top:120px;bottom:200px}
.kick{font:700 22px Inter;letter-spacing:.25em;text-transform:uppercase;color:var(--acc);margin-bottom:28px}
h1{font:800 112px/1.02 Fraunces,serif;letter-spacing:-.02em}
h2{font:700 84px/1.05 Fraunces,serif;letter-spacing:-.015em;margin-bottom:56px}
p.lead{font:400 40px/1.4 Fraunces,serif;color:#3a4654;max-width:1300px;margin-top:40px}
.num{font:800 220px/1 Fraunces,serif;color:var(--acc);position:absolute;right:0;top:-40px;opacity:.95}
.grid{display:grid;gap:28px}
.card{border-top:3px solid var(--ink);padding-top:22px;transition:none}
.card b{display:block;font:700 22px Inter;letter-spacing:.2em;color:var(--mute);margin-bottom:14px}
.card h3{font:600 46px/1.1 Fraunces,serif}
.card p{font:400 26px/1.45 Inter;color:#4a5562;margin-top:14px}
.off{opacity:.28}
.on{border-top-color:var(--acc)} .on b{color:var(--acc)}
.quote{font:600 88px/1.12 Fraunces,serif;letter-spacing:-.015em;max-width:1450px}
.quote:before{content:"“";display:block;font:800 220px/0.6 Fraunces,serif;color:var(--acc);margin-bottom:10px}
.who{font:500 26px Inter;color:var(--mute);margin-top:44px;letter-spacing:.06em}
.chips{display:flex;flex-wrap:wrap;gap:18px;margin-top:20px}
.chip{border:2px solid var(--ink);border-radius:999px;padding:16px 30px;font:500 30px Inter}
.chip.a{background:var(--ink);color:var(--paper)}
.foot{position:absolute;left:220px;right:140px;bottom:56px;display:flex;justify-content:space-between;font:500 20px Inter;color:var(--mute);letter-spacing:.12em;text-transform:uppercase}
.refs p{font:400 24px/1.5 Inter;color:#4a5562;margin-bottom:16px;max-width:1500px}
.w{display:inline-block}
@keyframes up{from{opacity:0;transform:translateY(34px)}to{opacity:1;transform:none}}
@keyframes pop{from{opacity:0;transform:scale(.82)}to{opacity:1;transform:none}}
@keyframes slideL{from{opacity:0;transform:translateX(90px)}to{opacity:.95;transform:none}}
@keyframes line{from{transform:scaleX(0)}to{transform:scaleX(1)}}
.mapa{position:absolute;right:-20px;top:170px;width:1040px} .mapa svg{width:100%;height:auto;display:block}
.mapa .land circle{fill:#14202E;opacity:.17}
.mapa .core{fill:#D9532B} .mapa .ring{fill:none;stroke:#D9532B;stroke-width:2.5}
.mapa .pin circle{transform-box:fill-box;transform-origin:center}
@keyframes fade{from{opacity:0}to{opacity:1}}
@keyframes ring{from{opacity:.9;transform:scale(1)}to{opacity:0;transform:scale(3.2)}}
@keyframes toOff{from{opacity:1}to{opacity:.28}}
@keyframes toOn{from{opacity:.28;border-top-color:#9a9389}to{opacity:1;border-top-color:#D9532B}}
@keyframes toOnB{from{border-top-color:#14202E}to{border-top-color:#D9532B}}
"""

# Animación de entrada: el renderizador congela el tiempo y fija cada cuadro (document.getAnimations().currentTime)
ANIM_JS = """<script>
const E='cubic-bezier(.2,.7,.2,1)', B=document.body;
const go=(el,k,d,dur=.75)=>{el.style.animation=`${k} ${dur}s ${E} ${d}s both`};
if(B.dataset.cont===undefined){
  let d=.05;
  document.querySelectorAll('.kick').forEach(e=>go(e,'up',d));
  document.querySelectorAll('.num').forEach(e=>go(e,'slideL',.15,1));
  document.querySelectorAll('h1,h2,.quote,.t').forEach(h=>{
    const walk=n=>[...n.childNodes].forEach(c=>{
      if(c.nodeType===3){const f=document.createDocumentFragment();
        c.textContent.split(/(\\s+)/).forEach(p=>{if(!p.trim()){f.append(p);return}
          const s=document.createElement('span');s.className='w';s.textContent=p;d+=.07;go(s,'up',d,.8);f.append(s)});
        c.replaceWith(f)} else if(c.nodeName!=='BR') walk(c)});
    walk(h);});
  d+=.15;
  document.querySelectorAll('.lead,.s').forEach(e=>{go(e,'up',d);d+=.12});
  document.querySelectorAll('.card').forEach(e=>{go(e,'up',d);d+=.13});
  document.querySelectorAll('.chip').forEach(e=>{go(e,'pop',d,.55);d+=.09});
  document.querySelectorAll('.refs p').forEach(e=>{go(e,'up',d);d+=.1});
  document.querySelectorAll('.who,.b').forEach(e=>go(e,'up',d+.1));
  document.querySelectorAll('.mapa .land').forEach(e=>go(e,'fade',.3,1.3));
  document.querySelectorAll('.mapa .pin').forEach((g,i)=>{go(g.querySelector('.core'),'pop',1+i*.16,.5);go(g.querySelector('.ring'),'ring',1.15+i*.16,1.3)});
  document.querySelectorAll('.c,.c2').forEach((e,i)=>go(e,'pop',.1+i*.15,1.2));
}else if(B.dataset.cont==='x'){
  document.querySelectorAll('.card.off').forEach(e=>go(e,'toOff',0,.6));
  document.querySelectorAll('.card.on').forEach(e=>go(e,'toOnB',0,.6));
}else{
  document.querySelectorAll('.card.was').forEach(e=>go(e,'toOff',0,.6));
  document.querySelectorAll('.card.on').forEach(e=>go(e,'toOn',.1,.6));
}
document.getAnimations().forEach(a=>a.pause());
</script>"""


def pagina(cuerpo, seccion="", w=1920, h=1080, rail=True, cont=None, anim=True):
    r = f'<div class="rail"><div class="dot"></div><div class="v">{SHOW} · {EP}</div><div></div></div>' if rail else ""
    foot = f'<div class="foot"><span>Decidir para crecer</span><span>{seccion}</span></div>' if rail else ""
    attr = "" if cont is None else f' data-cont="{cont}"'
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}body{{width:{w}px;height:{h}px}}</style></head><body{attr}>{r}<div class="main">{cuerpo}</div>{foot}{ANIM_JS if anim else ""}</body></html>'


def tarjetas(items, activo=None, cols=None, prev=None):
    cols = cols or len(items)
    html = "".join(
        f'<div class="card {"on" if activo == i else ("off" if activo is not None else "")}{" was" if prev == i and activo is not None else ""}"><b>0{i+1}</b><h3>{t}</h3>{f"<p>{d}</p>" if d else ""}</div>'
        for i, (t, d) in enumerate(items))
    return f'<div class="grid" style="grid-template-columns:repeat({cols},1fr)">{html}</div>'


DIFIC = [("Diversidad de opciones", "¿Sucursales propias o alianzas con empresas locales?"),
         ("Entorno internacional complejo", "Cada país tiene sus propias leyes, costumbres y economía."),
         ("Evaluación de riesgos", "Anticipar pérdidas antes de que comprometan la expansión.")]
METOD = [("Costo–beneficio", "Lo que se invierte frente a lo que se gana."),
         ("Análisis FODA", "Fortalezas, oportunidades, debilidades y amenazas."),
         ("Consenso", "La alta dirección decide en conjunto."),
         ("Escenarios", "¿Qué pasa si cambian los costos, las leyes o la competencia?")]
PASOS = [("Elegir mercados", "Demanda, competencia, regulación y estabilidad."),
         ("FODA", "Capacidades internas y factores externos."),
         ("Escenarios y costos", "Sucursal propia vs. alianza estratégica."),
         ("Decisión en consenso", "Resultados ante la alta dirección.")]


def quote(texto, seccion):
    return pagina(f'<div style="position:absolute;top:44%;transform:translateY(-50%)"><div class="quote">{texto}</div><div class="who">— {AUTOR}</div></div>', seccion)


ESCENAS = []  # (id, html, primer trozo)


def esc(id_, html, trozo):
    ESCENAS.append((id_, html, trozo))


def serie(pre, pasos, cabeza, items, cols, seccion):
    """Misma lámina en varios estados: la primera entra animada, las siguientes solo animan el cambio de tarjeta."""
    prev = None
    for k, (i, tr) in enumerate(pasos):
        cont = None if k == 0 else ("x" if prev is None else prev)
        esc(f"{pre}_{'x' if i is None else i}", pagina(cabeza + tarjetas(items, i, cols, prev), seccion, cont=cont), tr)
        prev = i


# ==== ESCENAS DEL EPISODIO (reescribir con el guion nuevo; esto es el ejemplo de Semana 7) ====
# esc(id, html, primer_trozo)  ·  serie(...) para listas que se encienden  ·  anim=False para escenas quietas
esc("00_portada", pagina(f'<div class="kick">Podcast · {SHOW}</div><h1>Decidir<br>para crecer.</h1><p class="lead">Estrategias de expansión internacional en Sata Data</p><div class="who" style="margin-top:70px">{AUTOR} · UNIMINUTO</div>', "Episodio"), None)
esc("01_intro", pagina('<div class="kick">Introducción</div><h2>¿Cómo elegir la mejor estrategia cuando todo cambia?</h2><div class="chips"><span class="chip">Cambios</span><span class="chip">Inversiones</span><span class="chip">Nuevos desafíos</span></div>', "Introducción", anim=False), "B1_P01_1")
esc("02_caso", pagina('<div class="mapa">' + (AQUI / "mapa.svg").read_text(encoding="utf-8") + '</div><div style="position:relative;max-width:560px"><div class="kick">El caso</div><h1>Sata Data</h1><p class="lead">Fabricante de productos tecnológicos ante el reto de llegar a nuevos mercados internacionales.</p></div>', "Introducción"), "B1_P03_1")
esc("03_contexto", pagina('<div class="num">01</div><div class="kick">La situación</div><h2>Crecer no es solo encontrar mercados.</h2><p class="lead" style="margin-top:0">Hay que evaluar cada territorio:</p><div class="chips"><span class="chip a">Económico</span><span class="chip a">Cultural</span><span class="chip a">Político</span><span class="chip a">Legal</span></div>', "01 · La situación"), "B2_P01_1")
serie("04_dific", [(None, "B2_P03_1"), (0, "B2_P04_1"), (1, "B2_P05_1"), (2, "B2_P06_1")],
      '<div class="kick">La situación</div><h2>Tres dificultades</h2>', DIFIC, None, "01 · La situación")
esc("05_cita1", quote("Una decisión empresarial no debe tomarse solo por intuición.", "01 · La situación"), "B2_P07_1")
serie("06_metod", [(None, "B3_P01_1"), (0, "B3_P02_1"), (1, "B3_P03_1"), (2, "B3_P04_1"), (3, "B3_P05_1")],
      '<div class="num">02</div><div class="kick">Metodologías</div><h2>Cuatro formas de decidir</h2>', METOD, 2, "02 · Metodologías")
esc("07_cita2", quote("Ninguna metodología debe usarse de manera aislada.", "02 · Metodologías"), "B3_P06_1")
serie("08_proceso", [(None, "B4_P01_1"), (0, "B4_P02_1"), (1, "B4_P03_1"), (2, "B4_P04_1"), (3, "B4_P05_1")],
      '<div class="num">03</div><div class="kick">La recomendación</div><h2>Un proceso combinado</h2>', PASOS, None, "03 · Recomendación")
esc("09_roles", pagina('<div class="kick">La alta dirección</div><h2>Cada área ve un riesgo distinto</h2>' + tarjetas([("Finanzas", "Recursos y rentabilidad."), ("Comercial", "Clientes, demanda y competencia."), ("Operaciones", "Logística y producción."), ("Jurídica", "Requisitos legales de cada país.")]), "03 · Recomendación", anim=False), "B4_P06_1")
esc("10_kpis", pagina('<div class="kick">Seguimiento</div><h2>¿Está funcionando?</h2><div class="chips"><span class="chip a">Retorno de la inversión</span><span class="chip">Ventas internacionales</span><span class="chip">Costos operativos</span><span class="chip">Participación de mercado</span><span class="chip">Objetivos comerciales</span></div>', "03 · Recomendación", anim=False), "B4_P08_1")
esc("11_reflexion", pagina('<div class="num">04</div><div class="kick">Reflexión</div><h2>Análisis, participación y seguimiento.</h2><p class="lead">Buenos productos no bastan si no se estudia el mercado al que se quiere entrar.</p>', "04 · Reflexión"), "B5_P01_1")
esc("12_cita3", quote("No se trata de entrar rápido a muchos países, sino a los que permitan competir y quedarse.", "04 · Reflexión"), "B5_P03_1")
esc("13_conclusion", pagina('<div class="kick">Conclusión</div><h2>Una base sólida para decidir</h2><div class="chips"><span class="chip a">FODA</span><span class="chip a">Escenarios</span><span class="chip a">Costo–beneficio</span><span class="chip a">Alta dirección</span></div><p class="lead">Menos incertidumbre, mejores estrategias de expansión.</p>', "Conclusión", anim=False), "B6_P01_1")
esc("14_cita4", quote("Las mejores decisiones no son las más rápidas, sino las que se construyen con información y responsabilidad compartida.", "Conclusión"), "B6_P03_1")
esc("15_cierre", pagina('<div class="kick">Gracias por escuchar</div><h2 style="margin-bottom:40px">Referencias</h2><div class="refs">'
    '<p>Cañas, S., Macías, J. y García, V. (2022). Variables de medición del desempeño para la toma de decisiones en organizaciones deportivas. <i>Entramado</i>, 9(1), 1-14.</p>'
    '<p>Ningrayati, L., Rifai, M. y Suhada, S. (2023). Core model of information technology governance system design in local government. <i>Telkomnika</i>, 21(4), 750-759.</p>'
    '<p>Paño, P., Rébola, R. y Suárez, M. (2019). <i>Procesos y metodologías participativas</i> (pp. 18-39). CLACSO–UDELAR.</p>'
    '<p>UNIMINUTO. (2026). Metodologías para la toma de decisiones en la empresa Sata Data. Caso de estudio.</p></div>'
    f'<div class="who">{AUTOR} · Curso · Docente</div>', "Cierre"), "B6_P04_1")

PORTADA = f"""<!doctype html><html><head><meta charset="utf-8"><style>{CSS}
body{{width:1080px;height:1080px;background:var(--ink);color:var(--paper)}}
.k{{position:absolute;left:90px;top:90px;font:700 24px Inter;letter-spacing:.28em;color:var(--acc);text-transform:uppercase}}
.t{{position:absolute;left:84px;top:300px;font:800 168px/.95 Fraunces,serif;letter-spacing:-.03em}}
.t i{{color:var(--acc);font-style:normal}}
.s{{position:absolute;left:90px;bottom:150px;font:400 36px/1.35 Fraunces,serif;max-width:800px;opacity:.85}}
.b{{position:absolute;left:90px;bottom:90px;font:500 22px Inter;letter-spacing:.14em;text-transform:uppercase;opacity:.6}}
.c{{position:absolute;right:-180px;top:-180px;width:620px;height:620px;border-radius:50%;border:3px solid var(--acc);opacity:.9}}
.c2{{position:absolute;right:-60px;top:-60px;width:380px;height:380px;border-radius:50%;background:var(--acc)}}
</style></head><body><div class="c"></div><div class="c2"></div><div class="k">Podcast · {EP}</div>
<div class="t">Decidir<br>para<br><i>crecer.</i></div><div class="s">Estrategias de expansión internacional en Sata&nbsp;Data</div>
<div class="b">{SHOW}</div></body></html>"""


def cuadros(html):
    if "ANIM" not in html and "<script>" not in html:
        return 1  # escena quieta
    return 24 if "data-cont=" in html else 80  # cambio de tarjeta 0.8 s; entrada completa 2.7 s


if __name__ == "__main__":
    import json, shutil
    import sys
    solo = set(sys.argv[1:])
    hdir, fdir, sdir = AQUI / "html", AQUI / "frames", AQUI / "slides"
    for d in (hdir, fdir, sdir):
        if not solo:
            shutil.rmtree(d, ignore_errors=True)
        d.mkdir(exist_ok=True)
    jobs = []
    for id_, html, _ in ESCENAS:
        if solo and id_ not in solo:
            continue
        shutil.rmtree(fdir / id_, ignore_errors=True)
        (hdir / f"{id_}.html").write_text(html, encoding="utf-8")
        jobs.append({"html": str(hdir / f"{id_}.html"), "carpeta": str(fdir / id_), "cuadros": cuadros(html), "w": 1920, "h": 1080})
    (hdir / "portada.html").write_text(PORTADA, encoding="utf-8")
    jobs.append({"html": str(hdir / "portada.html"), "carpeta": str(fdir / "portada"), "cuadros": 1, "w": 1080, "h": 1080})
    (AQUI / "trabajos.json").write_text(json.dumps(jobs), encoding="utf-8")
    subprocess.run(["node", str(Path.home() / "Documents" / "Podcast" / "herramientas" / "render_frames.js"), str(AQUI / "trabajos.json")], check=True)
    for id_, _, _ in [e for e in ESCENAS if not solo or e[0] in solo]:  # último cuadro = imagen fija de la escena
        shutil.copy(sorted((fdir / id_).glob("*.png"))[-1], sdir / f"{id_}.png")
    shutil.copy(fdir / "portada" / "0000.png", AQUI / "portada.png")
    (AQUI / "trabajos.json").unlink()
    print(len(ESCENAS), "escenas + portada")
