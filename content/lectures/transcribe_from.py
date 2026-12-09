"""Расшифровка части записи с позиции START (сек): python3.13 transcribe_from.py file.mp4 START out.txt. Таймкоды — от начала записи."""
import sys, subprocess, numpy as np
from faster_whisper import WhisperModel
f, start, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=4)
raw = subprocess.run(["ffmpeg","-v","error","-ss",str(start),"-i",f,"-ac","1","-ar","16000","-f","f32le","-"],capture_output=True).stdout
segs,_ = m.transcribe(np.frombuffer(raw,np.float32), language="ru", vad_filter=True, beam_size=1)
with open(out,"w") as fh:
    for s in segs:
        t=s.start+start; fh.write(f"[{int(t//60):02d}:{int(t%60):02d}] {s.text.strip()}\n"); fh.flush()
print("done",out,flush=True)
