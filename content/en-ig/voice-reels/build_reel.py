"""Собирает аудио и конфиг рилса из саммари.
python3 build_reel.py reels/<id>.py  — файл описывает SRC (mp4 саммари), SEGS (секунды исходника), CHUNKS [(start_src, end_src, text)], остальное — поля VoiceCfg.
Пишет public/audio/<id>.wav (куски склеены с микрофейдами) и src/cfg/<id>.json (тайминги переведены во время ролика)."""
import sys, json, subprocess, pathlib, runpy
spec = runpy.run_path(sys.argv[1]); rid = pathlib.Path(sys.argv[1]).stem
segs = spec["SEGS"]
def m(t):
    acc = 0
    for s, e in segs:
        if s - 0.05 <= t <= e + 0.05: return round(acc + max(0, t - s), 2)
        acc += e - s
    raise SystemExit(f"time {t} not in segments")
parts = []
for i, (s, e) in enumerate(segs):
    p = f"/tmp/vr_{rid}_{i}.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(s), "-t", str(e - s), "-i", spec["SRC"], "-ac", "2", "-ar", "48000",
                    "-af", f"afade=t=in:d=0.04,afade=t=out:st={e - s - 0.06:.2f}:d=0.06", p], check=True)
    parts.append(p)
lst = f"/tmp/vr_{rid}.txt"; pathlib.Path(lst).write_text("".join(f"file '{p}'\n" for p in parts))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, f"public/audio/{rid}.wav"], check=True)
dur = round(sum(e - s for s, e in segs), 2)
cfg = {k: spec[k] for k in ("hook", "who", "book", "full", "initials", "reply", "num") }
cfg.update({k: spec[k] for k in ("set", "total", "next", "cover", "bin") if k in spec})
if "NOTES" in spec: cfg["notes"] = [[m(a), txt] for a, txt in spec["NOTES"]]
cfg.update(audio=f"audio/{rid}.wav", dur=dur, chunks=[[m(s), m(e), t] for s, e, t in spec["CHUNKS"]],
           cues=[dict(q, t=m(q["t"])) for q in spec["CUES"]])
pathlib.Path("src/cfg").mkdir(exist_ok=True); pathlib.Path(f"src/cfg/{rid}.json").write_text(json.dumps(cfg, ensure_ascii=False, indent=1))
print(rid, dur, "s")
