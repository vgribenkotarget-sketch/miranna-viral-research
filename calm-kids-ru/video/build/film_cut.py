"""Монтаж «как в фильме»: восьмёрка говорящий/слушающий, план 1-3 с, реплика может уходить на реакцию.
Видео-дорожка: список планов (файл, вход, длина). Звук: реплики ставятся на свои места по времени.
Субтитры: по 1-3 слова, тайминг слов — faster-whisper.
Запуск: python3 film_cut.py <сцена> (сцены описаны в SCENES)."""
import subprocess, sys, json, pathlib, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont

V = pathlib.Path(__file__).resolve().parents[1]
FILM, REP, OUT = V / "klipy" / "film", V / "repliki" / "fast", V / "montazh"
OUT.mkdir(exist_ok=True)
W, H, FPS = 1080, 1920, 25
FB = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
FR = "/usr/share/fonts/opentype/inter/Inter-Medium.otf"
TMP = pathlib.Path(tempfile.mkdtemp())

# план: (файл в klipy/film, с какой секунды взять, сколько секунд)
# реплика: (wav в repliki/fast, время старта на таймлайне)
SCENES = {
 "2": {
  "shots": [("2.1.mp4", 0.0, 2.85), ("r-mama-slushaet.mp4", 0.2, 1.65), ("2.2.mp4", 0.0, 2.45),
            ("r-babushka.mp4", 0.0, 1.3), ("r-ruka.mp4", 0.3, 1.5), ("2.4.mp4", 0.0, 1.75), ("r-babushka.mp4", 1.4, 1.3)],
  "lines": [("2.1-babushka", 0.0), ("2.2-mama", 4.5), ("2.4-muzh", 9.75)],
 },
}

def words(wav):
    cache = TMP.parent / "whisper_cache.json"
    c = json.loads(cache.read_text()) if cache.exists() else {}
    if wav not in c:
        from faster_whisper import WhisperModel
        a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(REP / f"{wav}.wav"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                                         capture_output=True).stdout, np.int16).astype(np.float32) / 32768
        segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(a, language="ru", word_timestamps=True)
        c[wav] = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
        cache.write_text(json.dumps(c, ensure_ascii=False))
    return c[wav]

def chunks(ws):
    """1-3 слова, рвём на знаках препинания и паузах."""
    out, cur = [], []
    for i, (t, a, b) in enumerate(ws):
        cur.append((t, a, b))
        nxt = ws[i + 1][1] if i + 1 < len(ws) else None
        if len(cur) == 3 or t[-1] in ".,!?…—" or (nxt is not None and nxt - b > 0.15) or len(" ".join(x[0] for x in cur)) > 14:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return [(" ".join(x[0] for x in c).upper(), c[0][1], c[-1][2]) for c in out]

def sub_png(text, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if text:
        f = ImageFont.truetype(FB, 64)
        d.text((W // 2, int(H * 0.70)), text, font=f, fill="white", anchor="mm", stroke_width=6, stroke_fill="black")
    fd = ImageFont.truetype(FR, 22)
    for k, ln in enumerate(["Иллюстративная история. Создано с помощью ИИ.", "Программа не заменяет консультацию специалиста."]):
        d.text((W // 2, int(H * 0.70) + 70 + k * 28), ln, font=fd, fill=(255, 255, 255, 190), anchor="mm", stroke_width=2, stroke_fill=(0, 0, 0, 160))
    im.save(path)

def build(name):
    sc = SCENES[name]
    # видео
    parts = []
    for i, (f, a, d) in enumerate(sc["shots"]):
        p = TMP / f"v{i:02d}.mp4"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", str(FILM / f),
                        "-vf", f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},setsar=1,fps={FPS}",
                        "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", str(p)], check=True)
        parts.append(p)
    total = sum(d for _, _, d in sc["shots"])
    (TMP / "l.txt").write_text("".join(f"file '{p}'\n" for p in parts))
    vid = TMP / "video.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(TMP / "l.txt"), "-c", "copy", str(vid)], check=True)
    # звук
    ins, flt = [], []
    for k, (wav, t) in enumerate(sc["lines"]):
        ins += ["-i", str(REP / f"{wav}.wav")]; ms = int(t * 1000)
        flt.append(f"[{k+1}:a]aresample=48000,adelay={ms}:all=1[a{k}]")
    mix = "".join(f"[a{k}]" for k in range(len(sc["lines"]))) + f"amix=inputs={len(sc['lines'])}:normalize=0,apad[am]"
    # субтитры
    subs = []
    for wav, t in sc["lines"]:
        subs += [(txt, t + a, t + b) for txt, a, b in chunks(words(wav))]
    sub_png("", TMP / "s_base.png")
    ins += ["-loop", "1", "-i", str(TMP / "s_base.png")]; base_idx = len(sc["lines"]) + 1
    vf = f"[0:v][{base_idx}:v]overlay=0:0:shortest=1[v0]"; last = "v0"
    for j, (txt, a, b) in enumerate(subs):
        b2 = subs[j + 1][1] if j + 1 < len(subs) and subs[j + 1][1] - b < 0.3 else b + 0.15
        p = TMP / f"s{j:03d}.png"; sub_png(txt, p); ins += ["-loop", "1", "-i", str(p)]
        vf += f";[{last}][{base_idx + 1 + j}:v]overlay=0:0:shortest=1:enable='between(t,{a:.2f},{b2:.2f})'[w{j}]"; last = f"w{j}"
    out = OUT / f"film-scena-{name}.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(vid)] + ins + ["-filter_complex", ";".join(flt) + ";" + mix + ";" + vf,
                    "-map", f"[{last}]", "-map", "[am]", "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out)], check=True)
    print(out, round(total, 2))

if __name__ == "__main__":
    for n in sys.argv[1:] or SCENES: build(n)
