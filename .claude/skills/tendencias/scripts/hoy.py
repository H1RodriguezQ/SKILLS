"""Lo que más busca la gente hoy en Google, gratis y sin cuenta. Uso: python hoy.py [PAIS=CO]"""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET

NS = {"ht": "https://trends.google.com/trending/rss"}


def leer(xml):
    filas = []
    for i in ET.fromstring(xml).iter("item"):
        trafico = i.findtext("ht:approx_traffic", "0", NS)
        filas.append((int(re.sub(r"\D", "", trafico) or 0), i.findtext("title", ""),
                      i.findtext("ht:news_item/ht:news_item_title", "", NS),
                      i.findtext("ht:news_item/ht:news_item_url", "", NS)))
    return sorted(filas, reverse=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    prueba = leer('<rss xmlns:ht="https://trends.google.com/trending/rss"><item><title>a</title><ht:approx_traffic>200+'
                  '</ht:approx_traffic></item><item><title>b</title><ht:approx_traffic>10,000+</ht:approx_traffic></item></rss>')
    assert [f[:2] for f in prueba] == [(10000, "b"), (200, "a")]
    pais = (sys.argv[1] if len(sys.argv) > 1 else "CO").upper()
    if not re.fullmatch(r"[A-Z]{2}", pais):
        sys.exit("El país va en dos letras: CO, MX, ES, US…")
    with urllib.request.urlopen(f"https://trends.google.com/trending/rss?geo={pais}", timeout=30) as r:
        for n, tema, noticia, url in leer(r.read()):
            print(f"{n:>7}+  {tema}" + (f"  →  {noticia}  {url}" if noticia else ""))
