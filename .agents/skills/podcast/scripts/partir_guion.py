"""Parte el guion en trozos de ~30-35 palabras (cortando en frases) para la voz local.
Uso: python partir_guion.py guion.txt carpeta_salida ["primeras palabras de lo que se dice"]
Nombres: B<bloque>_P<parrafo>_<trozo>.txt -> la mezcla usa el nombre para poner pausas más largas entre párrafos y bloques."""
import re, sys
from pathlib import Path

lineas = Path(sys.argv[1]).read_text(encoding="utf-8").splitlines()
out = Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
desde = sys.argv[3] if len(sys.argv) > 3 else None  # salta portada/datos del trabajo
inicio = next(i for i, l in enumerate(lineas) if l.startswith(desde)) if desde else 0
bloque, par = 1, 0
for l in lineas[inicio:]:
    l = l.strip()
    if l.startswith("REFERENCIAS"):
        break
    if not l or l.startswith("["):
        continue
    if re.match(r"^\d+\.\s", l):  # título de sección = nuevo bloque
        bloque += 1; par = 0
        continue
    par += 1
    frases = re.split(r"(?<=[.;:!?])\s+", l)
    trozos, cur = [], ""
    for f in frases:
        if cur and len((cur + " " + f).split()) > 35:
            trozos.append(cur); cur = f
        else:
            cur = (cur + " " + f).strip()
    trozos.append(cur)
    for k, t in enumerate(trozos, 1):
        (out / f"B{bloque}_P{par:02d}_{k}.txt").write_text(t, encoding="utf-8")
