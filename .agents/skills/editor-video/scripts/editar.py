#!/usr/bin/env python3
"""Editor de video gratis: quita silencios, pone subtítulos y lo deja vertical.

Uso (Windows, con uv; descarga solo lo que falte la primera vez):
  uv run --with faster-whisper --with auto-editor python editar.py <comando> ...

Comandos:
  todo <entrada.mp4> [salida.mp4] [--vertical fondo|recorte|no] [--modelo small] [--margen 0.2]
        Hace todo: quita silencios → transcribe → subtítulos grandes → vertical 1080x1920.
  silencios <entrada.mp4> <salida.mp4> [--margen 0.2] [--umbral 4%]
        Corta los silencios (deja --margen segundos a cada lado de lo hablado).
  subtitulos <entrada.mp4> [--modelo small] [--idioma es] [--palabras 4]
        Crea <entrada>.srt con subtítulos cortos (máx. --palabras por línea, estilo Reels).
  quemar <entrada.mp4> <subs.srt> <salida.mp4>
        Pega los subtítulos en el video (letra grande, blanca con borde negro).
  vertical <entrada.mp4> <salida.mp4> [--modo fondo|recorte]
        1080x1920. fondo = video completo sobre fondo desenfocado; recorte = corta los lados.

Modelos de transcripción (se descargan una vez): tiny (rápido, menos exacto) · base · small (recomendado) · medium (lento).
Necesita ffmpeg en el PATH.
"""
import os, sys, subprocess, shutil, tempfile

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass


def opt(args, nombre, defecto, tipo=str):
    if nombre in args:
        i = args.index(nombre)
        if i + 1 < len(args):
            return tipo(args[i + 1])
    return defecto


def pos(args):
    out, saltar = [], False
    for a in args:
        if saltar:
            saltar = False
            continue
        if a.startswith("--"):
            saltar = True
            continue
        out.append(a)
    return out


def correr(cmd):
    print("→", " ".join(str(c) for c in cmd[:6]), "…" if len(cmd) > 6 else "")
    r = subprocess.run([str(c) for c in cmd])
    if r.returncode != 0:
        sys.exit(f"Falló: {cmd[0]} (código {r.returncode})")


def requiere_ffmpeg():
    if not shutil.which("ffmpeg"):
        sys.exit("No encontré ffmpeg en el PATH.")


# ---------- 1. Silencios ----------
def silencios(entrada, salida, margen=0.2, umbral="4%"):
    requiere_ffmpeg()
    exe = shutil.which("auto-editor")
    base = [exe] if exe else [sys.executable, "-m", "auto_editor"]
    correr(base + [entrada, "--margin", f"{margen}s", "--edit", f"audio:threshold={umbral}",
                   "-o", salida, "--no-open", "--progress", "none"])


# ---------- 2. Subtítulos ----------
def _tiempo(s):
    h, s = divmod(s, 3600); m, s = divmod(s, 60)
    return f"{int(h):02}:{int(m):02}:{int(s):02},{int(round((s % 1) * 1000)) % 1000:03}"


def subtitulos(entrada, modelo="small", idioma="es", palabras=4):
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        sys.exit("Falta faster-whisper. Usa:  uv run --with faster-whisper --with auto-editor python editar.py ...")
    print(f"Transcribiendo con el modelo '{modelo}' (la primera vez lo descarga)…")
    m = WhisperModel(modelo, device="cpu", compute_type="int8")
    # El audio lo decodifica ffmpeg (16 kHz mono) y se pasa ya listo: así no choca la versión de "av"
    # que necesita faster-whisper con la que instala auto-editor.
    import numpy as np
    crudo = subprocess.run(["ffmpeg", "-v", "error", "-i", entrada, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                           capture_output=True, check=True).stdout
    audio = np.frombuffer(crudo, np.int16).astype(np.float32) / 32768.0
    segs, _ = m.transcribe(audio, language=idioma, word_timestamps=True, vad_filter=True)
    todas = [w for s in segs for w in (s.words or [])]
    bloques, actual = [], []
    for w in todas:
        # Más de 20 letras se parte en dos renglones y tapa la imagen
        if actual and len("".join(x.word for x in actual + [w]).strip()) > 20:
            bloques.append(actual); actual = []
        actual.append(w)
        fin_frase = w.word.strip().endswith((".", "?", "!", ","))
        if len(actual) >= palabras or fin_frase:
            bloques.append(actual); actual = []
    if actual:
        bloques.append(actual)
    srt = os.path.splitext(entrada)[0] + ".srt"
    with open(srt, "w", encoding="utf-8") as f:
        for i, b in enumerate(bloques, 1):
            texto = "".join(w.word for w in b).strip()
            f.write(f"{i}\n{_tiempo(b[0].start)} --> {_tiempo(b[-1].end)}\n{texto}\n\n")
    print(f"Subtítulos: {srt} ({len(bloques)} bloques)")
    return srt


# ---------- 3. Quemar subtítulos ----------
def quemar(entrada, srt, salida, vertical=True):
    requiere_ffmpeg()
    # ffmpeg necesita la ruta del .srt escapada (en Windows, C\: …); copiarlo a una ruta simple lo evita
    tmp = tempfile.mkdtemp()
    simple = os.path.join(tmp, "subs.srt")
    shutil.copy(srt, simple)
    tam = 18 if vertical else 14  # tamaño relativo a la altura del video (ASS PlayResY=288)
    estilo = (f"FontName=Arial,FontSize={tam},Bold=1,PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
              "BorderStyle=1,Outline=3,Shadow=0,Alignment=2,MarginV=" + ("72" if vertical else "25"))
    ruta = simple.replace("\\", "/").replace(":", "\\:")
    correr(["ffmpeg", "-y", "-loglevel", "error", "-i", entrada, "-vf", f"subtitles='{ruta}':force_style='{estilo}'",
            "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-c:a", "copy", salida])
    shutil.rmtree(tmp, ignore_errors=True)


# ---------- 4. Vertical ----------
def vertical(entrada, salida, modo="fondo"):
    requiere_ffmpeg()
    if modo == "recorte":
        vf = "scale=-2:1920,crop=1080:1920"
    else:  # video completo encima de una copia desenfocada que llena la pantalla
        vf = ("split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:5,eq=brightness=-0.15[fondo];"
              "[b]scale=1080:-2[frente];[fondo][frente]overlay=(W-w)/2:(H-h)/2")
    correr(["ffmpeg", "-y", "-loglevel", "error", "-i", entrada, "-vf", vf, "-c:v", "libx264", "-crf", "20",
            "-preset", "medium", "-c:a", "aac", "-b:a", "160k", salida])


def duracion(archivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", archivo],
                       capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return 0.0


def todo(args):
    p = pos(args)
    entrada = p[0]
    salida = p[1] if len(p) > 1 else os.path.splitext(entrada)[0] + "-editado.mp4"
    modo = opt(args, "--vertical", "fondo")
    tmp = tempfile.mkdtemp()
    sin_sil = os.path.join(tmp, "1-sin-silencios.mp4")
    silencios(entrada, sin_sil, opt(args, "--margen", 0.2, float))
    base = sin_sil
    if modo != "no":
        vert = os.path.join(tmp, "2-vertical.mp4")
        vertical(sin_sil, vert, modo)
        base = vert
    srt = subtitulos(base, opt(args, "--modelo", "small"), opt(args, "--idioma", "es"), opt(args, "--palabras", 4, int))
    quemar(base, srt, salida, vertical=(modo != "no"))
    shutil.copy(srt, os.path.splitext(salida)[0] + ".srt")
    antes, despues = duracion(entrada), duracion(salida)
    print(f"\nListo: {salida}\nDuración: {antes:.1f} s → {despues:.1f} s (se quitaron {antes - despues:.1f} s de silencios)")
    shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] not in ("todo", "silencios", "subtitulos", "quemar", "vertical"):
        sys.exit(__doc__)
    c, r = a[0], a[1:]
    p = pos(r)
    if c == "todo":
        todo(r)
    elif c == "silencios":
        silencios(p[0], p[1], opt(r, "--margen", 0.2, float), opt(r, "--umbral", "4%"))
    elif c == "subtitulos":
        subtitulos(p[0], opt(r, "--modelo", "small"), opt(r, "--idioma", "es"), opt(r, "--palabras", 4, int))
    elif c == "quemar":
        quemar(p[0], p[1], p[2])
    elif c == "vertical":
        vertical(p[0], p[1], opt(r, "--modo", "fondo"))
