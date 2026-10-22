"""Рилс 4 Валерии: «Отправьте маме» — Нет/Да по референсу Dd3w8lEzgTj (звук audio_id 29038069869132547).
Склейки ровно по кадрам референса: «нет» — Валерия отмахивается (IMG_8978, 0–2.4 с), серо-холодный грейдинг;
«да» — улыбка и пальцы вверх (IMG_8978, 3.2–5.85 с), тёплый яркий; длинные «да» в замедлении.
Запуск: python3 build.py <IMG_8978.MOV> <ref.mp4> <ffmpeg>"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
SRC, REF, FF = sys.argv[1:4]
D = pathlib.Path(__file__).parent; O = D / "ov"; O.mkdir(exist_ok=True)
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
W, H, FPS = 1080, 1920, 30
HEAD = "Отправьте маме"

# (кадр начала, кадр конца в референсе, нет/да, текст)
SEG = [(0, 67, "no", "«гормоны = рак»"),
       (67, 138, "yes", "поговорить с врачом"),
       (138, 205, "no", "«климакс надо перетерпеть»"),
       (205, 305, "yes", "разобраться, что подходит|именно мне"),
       (305, 358, "no", "«у всех так, это возраст»"),
       (358, 497, "yes", "Правду про МГТ разберу|29 октября"),
       (497, 556, "no", "откладывать на потом"),
       (556, 604, "yes", "Приходите вместе с мамой.|Ссылка в шапке")]
CLIP = {"no": (0.0, 2.4), "yes": (3.2, 5.85)}
GRADE = {"no": "eq=saturation=0.35:brightness=-0.04:contrast=0.95,colorbalance=bs=0.08:bm=0.05",
         "yes": "eq=saturation=1.25:brightness=0.03:contrast=1.05,colorbalance=rs=0.05:rm=0.04"}

def emoji(ch, size):
    f = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
    im = Image.new("RGBA", (136, 128), (0, 0, 0, 0)); ImageDraw.Draw(im).text((0, 0), ch, font=f, embedded_color=True)
    return im.crop(im.getbbox()).resize((size, size), Image.LANCZOS)

def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out

def overlay(kind, text):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(800, 64); tw = d.textlength(HEAD, font=f); x = (W - tw - 78) / 2
    d.text((x, 270), HEAD, font=f, fill="white", stroke_width=4, stroke_fill=(0, 0, 0, 120))
    im.alpha_composite(emoji("👇", 64), (int(x + tw + 14), 278))
    f = F(800, 60); lines = [l for part in text.split('|') for l in wrap(d, part, f, 860)]; y = 1180 - len(lines) * 37
    lab = "НЕТ" if kind == "no" else "ДА"
    fl = F(800, 44); lw = d.textlength(lab, font=fl)
    d.rounded_rectangle(((W - lw) / 2 - 26, y - 92, (W + lw) / 2 + 26, y - 26), radius=33,
                        fill=(20, 21, 28, 200) if kind == "no" else (212, 255, 58, 235))
    d.text(((W - lw) / 2, y - 86), lab, font=fl, fill="white" if kind == "no" else "#14151C")
    for l in lines:
        w = d.textlength(l, font=f); d.text(((W - w) / 2, y), l, font=f, fill="white", stroke_width=4, stroke_fill=(0, 0, 0, 140)); y += 74
    return im

inputs, filt = ["-i", SRC], []
filt.append(f"[0:v]fps={FPS},scale={W}:{H},setsar=1,split={len(SEG)}" + "".join(f"[s{i}]" for i in range(len(SEG))))
for i, (a, b, kind, text) in enumerate(SEG):
    n = b - a; c0, c1 = CLIP[kind]; avail = c1 - c0
    dur = n / FPS
    if kind == "yes" and i == len(SEG) - 1: c0 = c1 - dur          # последний «да» короткий: берём сразу пальцы вверх
    speed = min(1.0, avail / dur) if not (kind == "yes" and i == len(SEG) - 1) else 1.0
    p = O / f"o{i}.png"; overlay(kind, text).save(p); inputs += ["-i", str(p)]
    filt.append(f"[s{i}]trim=start={c0}:end={c1},setpts=(PTS-STARTPTS)/{speed:.4f},fps={FPS},tpad=stop_mode=clone:stop=10,trim=end_frame={n},setpts=PTS-STARTPTS,{GRADE[kind]}[t{i}]")
    filt.append(f"[t{i}][{i + 1}:v]overlay=0:0[o{i}]")
filt.append("".join(f"[o{i}]" for i in range(len(SEG))) + f"concat=n={len(SEG)}:v=1:a=0,format=yuv420p[out]")
inputs += ["-i", REF]
cmd = [FF, "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-map", f"{len(SEG) + 1}:a",
       "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
       str(D / "reel4-mom.mp4")]
subprocess.run(cmd, check=True); print("ok")
