"""Arma el video 1920x1080: imágenes cambiando con la voz + onda de audio naranja + barra de progreso.
Necesita episodio.mp3 y tiempos.json (de mezclar.py) y slides/ (de diapositivas.py)."""
import json, subprocess
from pathlib import Path
from diapositivas import ESCENAS

AQUI = Path(__file__).parent
T = json.load(open(AQUI / "tiempos.json", encoding="utf-8"))
D = T["duracion"]

inicios = []
for id_, _, trozo in ESCENAS:
    if trozo is None or trozo in T["trozos"]:
        inicios.append((id_, 0.0 if trozo is None else max(T["trozos"][trozo] - 0.25, 0)))
lista = AQUI / "escenas.txt"
with open(lista, "w", encoding="utf-8") as f:
    for i, (id_, a) in enumerate(inicios):
        z = inicios[i + 1][1] if i + 1 < len(inicios) else D
        cuadros = sorted((AQUI / "frames" / id_).glob("*.png"))
        n = max(1, min(len(cuadros), int((z - a) * 30) - 1))
        for c in cuadros[:n - 1]:  # entrada animada a 30 fps
            f.write(f"file 'frames/{id_}/{c.name}'\nduration {1/30:.5f}\n")
        f.write(f"file 'frames/{id_}/{cuadros[n - 1].name}'\nduration {z - a - (n - 1) / 30:.3f}\n")  # y se queda quieta
    f.write(f"file 'frames/{inicios[-1][0]}/{cuadros[n - 1].name}'\n")

W = 1580  # ancho útil (de x=220 a x=1800)
filtro = (f"[0:v]fps=30,format=yuv420p[bg];"
          f"[1:a]aformat=channel_layouts=mono,showwaves=s={W}x150:mode=cline:rate=30:colors=0xD9532B:scale=sqrt:draw=full,format=rgba[w];"
          f"[bg][w]overlay=220:790[v1];"
          f"color=c=0xD8CFC0:s={W}x4:r=30[track];color=c=0xD9532B:s={W}x4:r=30[bar];"
          f"[track][bar]overlay=x='-{W}+{W}*t/{D}':y=0[prog];"
          f"[v1][prog]overlay=220:968[v]")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lista), "-i", str(AQUI / "episodio.mp3"),
                "-filter_complex", filtro, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
                "-c:a", "aac", "-b:a", "192k", "-t", str(D), "-movflags", "+faststart", str(AQUI / "episodio_video.mp4")], check=True)
lista.unlink()
print("episodio_video.mp4 listo")
