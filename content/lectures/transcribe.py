"""Расшифровка записей лекций (faster-whisper small, int8, CPU). Пишет transcripts/<имя>.txt с таймкодами [мм:сс].
python3.13 transcribe.py src/w01-sokolova.mp4 ..."""
import sys, subprocess, numpy as np, pathlib
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
for f in sys.argv[1:]:
    p = pathlib.Path(f); out = pathlib.Path("transcripts") / (p.stem + ".txt")
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
    a = np.frombuffer(raw, np.float32)
    segs, _ = m.transcribe(a, language="ru", vad_filter=True, beam_size=1)
    with open(out, "w") as fh:
        for s in segs:
            fh.write(f"[{int(s.start // 60):02d}:{int(s.start % 60):02d}] {s.text.strip()}\n"); fh.flush()
    print("done", out, flush=True)
