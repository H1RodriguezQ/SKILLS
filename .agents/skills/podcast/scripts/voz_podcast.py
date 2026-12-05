"""Voz del podcast: Qwen3-TTS local clonando una voz aprobada (nota de voz de 5-10 s).
Uso: <venv voz_local>/python.exe voz_podcast.py carpeta referencia.wav "texto exacto de la referencia"
-> cada .txt sin .wav se convierte en .wav (modelo cargado una vez)."""
import sys, time
from pathlib import Path
VOZ_LOCAL = Path(r"C:\Users\PC HENRY\Documents\SabiasQue\06_Automatizacion\voz_local")
sys.path.insert(0, str(VOZ_LOCAL))
import numpy as np, soundfile as sf
from generar_voz_local import modelo

REF, REF_TEXTO = Path(sys.argv[2]), sys.argv[3]

for txt in sorted(Path(sys.argv[1]).glob("*.txt")):
    wav = txt.with_suffix(".wav")
    if wav.exists():
        continue
    t0 = time.time()
    # ICL completo (no solo x-vector): copia mejor timbre y acento de la referencia
    w, sr = modelo().generate_voice_clone(text=txt.read_text(encoding="utf-8").strip(), language="Spanish",
                                         ref_audio=str(REF), ref_text=REF_TEXTO, x_vector_only_mode=False)
    sf.write(str(wav), np.asarray(w[0], dtype=np.float32), sr)
    print(f"{wav.name}: {len(w[0])/sr:.1f} s de voz en {time.time()-t0:.0f} s", flush=True)
print("lote listo")
