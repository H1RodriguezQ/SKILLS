"""Compara cada .wav con su .txt usando Whisper local. Marca los trozos con menos de 85% de palabras iguales.
Uso: <venv alineacion_local>/python.exe verificar.py carpeta"""
import difflib, re, subprocess, sys
from pathlib import Path
import numpy as np
from faster_whisper import WhisperModel

A = Path(r"C:\Users\PC HENRY\Documents\SabiasQue\06_Automatizacion\alineacion_local")
m = WhisperModel("base", device="cpu", compute_type="int8", download_root=str(A / "modelos"))
norm = lambda s: re.sub(r"[^a-záéíóúñü ]", " ", s.lower()).split()
malos = []
for wav in sorted(Path(sys.argv[1]).glob("*.wav")):
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", str(wav), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    oido = " ".join(s.text for s in m.transcribe(np.frombuffer(pcm, np.float32), language="es")[0])
    r = difflib.SequenceMatcher(None, norm(wav.with_suffix(".txt").read_text(encoding="utf-8")), norm(oido)).ratio()
    ver = r < 0.85 or len(sys.argv) > 2  # 2º argumento: mostrar siempre lo que oyó
    print(f"{wav.stem}: {r:.0%}" + ("  <-- REVISAR" if r < 0.85 else "") + (" | " + oido if ver else ""), flush=True)
    if r < 0.85:
        malos.append(wav.stem)
print("REVISAR:", malos or "ninguno")
