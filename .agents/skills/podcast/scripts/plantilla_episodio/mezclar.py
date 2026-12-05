"""Mezcla el episodio: voz (voz/*.wav) + musica.mp3 en entrada, transiciones y cierre.
Saca: episodio.mp3 (audio final) y tiempos.json (inicio de cada trozo, para el video).
Pausas con variación para que no suene a máquina: dentro de párrafo 0.30-0.50 s, entre párrafos 0.75-1.0 s,
entre bloques una cortinilla de música de ~4 s."""
import json, random, subprocess
from pathlib import Path
import numpy as np

AQUI = Path(__file__).parent
VOZ = AQUI / "voz"
MUSICA = AQUI / "musica.mp3"  # Mixkit (licencia libre para podcast/educación)
SR = 44100
random.seed(7)


def leer(path, filtros=None):
    cmd = ["ffmpeg", "-v", "error", "-i", str(path)] + (["-af", filtros] if filtros else []) + ["-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def recortar(x, umbral=0.012, margen=0.06):
    idx = np.where(np.abs(x) > umbral)[0]
    if not len(idx):
        return x
    m = int(margen * SR)
    return x[max(idx[0] - m, 0): idx[-1] + m]


def rms(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-9)


# voz "de micrófono": quita graves de sobra, un poco de presencia, compresión suave
CADENA = "highpass=f=85,equalizer=f=220:t=q:w=1:g=-2,equalizer=f=3500:t=q:w=1.2:g=2.5,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120"

trozos = sorted(VOZ.glob("B*_P*_*.wav"), key=lambda p: (p.stem.split("_")[0], int(p.stem.split("_")[1][1:]), int(p.stem.split("_")[2])))
assert trozos, "No hay voz generada"
musica = leer(MUSICA)

INTRO = 14.0  # segundos de música sola antes de la primera palabra
partes, tiempos, env = [], {}, []  # env: (inicio, fin) de cada cortinilla de música
t = INTRO
partes.append(np.zeros(int(INTRO * SR), np.float32))
env.append(("intro", 0.0, INTRO))
anterior = None
for p in trozos:
    b, par, _ = p.stem.split("_")
    if anterior:
        if b != anterior[0]:
            pausa = 4.2
            env.append(("puente", t + 0.3, t + pausa - 0.3))
        elif par != anterior[1]:
            pausa = random.uniform(0.75, 1.0)
        else:
            pausa = random.uniform(0.30, 0.50)
        partes.append(np.zeros(int(pausa * SR), np.float32)); t += pausa
    x = recortar(leer(p, CADENA))
    x *= 0.12 / rms(x)  # igualar volumen entre trozos
    tiempos[p.stem] = round(t, 3)
    partes.append(x); t += len(x) / SR
    anterior = (b, par)
FIN_VOZ = t
OUTRO = 16.0
partes.append(np.zeros(int(OUTRO * SR), np.float32))
env.append(("outro", FIN_VOZ + 0.6, FIN_VOZ + OUTRO))
voz = np.concatenate(partes)
N = len(voz)

# música: alta en entrada/cortinillas/cierre, casi desaparece bajo la voz
musica = musica * (0.12 / rms(musica[: SR * 30]))
pista = np.zeros(N, np.float32)
ganancia = np.full(N, 0.0, np.float32)
offset_puente = 60.0  # cada cortinilla usa otro pedazo de la canción
for tipo, a, z in env:
    ia, iz = int(a * SR), min(int(z * SR), N)
    if tipo == "intro":
        src = 0.0
    elif tipo == "outro":
        src = len(musica) / SR - (z - a) - 2
    else:
        src = offset_puente; offset_puente += 25
    trozo = musica[int(src * SR): int(src * SR) + (iz - ia)]
    pista[ia: ia + len(trozo)] = trozo
    g = np.ones(iz - ia, np.float32) * 1.1
    sube, baja = int(0.8 * SR), int((2.5 if tipo != "puente" else 1.4) * SR)
    if tipo != "intro":
        g[:sube] *= np.linspace(0, 1, sube)
    g[-baja:] *= np.linspace(1, 0, baja) ** 1.5
    ganancia[ia:iz] = g
# la intro sigue muy suave bajo las primeras frases y se va
cola = int(10 * SR); ia = int(INTRO * SR)
pista[ia: ia + cola] = musica[ia: ia + cola]
ganancia[ia - int(2 * SR): ia] = np.linspace(1.1, 0.12, int(2 * SR))
ganancia[ia: ia + cola] = np.linspace(0.12, 0, cola)

mezcla = voz + pista * ganancia
wav = AQUI / "mezcla_tmp.f32"
mezcla.astype(np.float32).tofile(wav)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", str(wav),
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-ac", "2", "-b:a", "192k",
                str(AQUI / "episodio.mp3")], check=True)
wav.unlink()
json.dump({"duracion": round(N / SR, 3), "fin_voz": round(FIN_VOZ, 3), "trozos": tiempos},
          open(AQUI / "tiempos.json", "w", encoding="utf-8"), indent=1)
print(f"episodio.mp3: {N / SR / 60:.1f} min, {len(trozos)} trozos de voz")
