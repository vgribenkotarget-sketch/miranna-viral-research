"""Рилс 1 Валерии: «Может ли в этом возрасте начаться перименопауза?» (реакции по возрасту).
Исходник IMG_8974.MOV, звук из референса Dd491mPz3-L. Запуск: python3 build.py <IMG_8974.MOV> <ref.mp4> <ffmpeg>"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
SRC, REF, FF = sys.argv[1:4]
D = pathlib.Path(__file__).parent; O = D / "ov"; O.mkdir(exist_ok=True)
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
UNB = lambda s: ImageFont.truetype(str(D.parent.parent / "webinar2-announce/stories5/fonts/Unbounded-800-cyrillic.woff2"), s) if False else F(800, s)
W, H = 1080, 1920
HEAD = "Может ли в этом возрасте начаться перименопауза?"

def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out

def centered(d, lines, font, y, lh, fill="white", stroke=0):
    for l in lines:
        w = d.textlength(l, font=font)
        d.text(((W - w) / 2, y), l, font=font, fill=fill, stroke_width=stroke, stroke_fill="black")
        y += lh
    return y

def overlay(num=None, final=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(800, 58); centered(d, wrap(d, HEAD, f, 900), f, 250, 70, stroke=3)
    if num is not None:
        f = F(800, 170); w = d.textlength(str(num), font=f)
        d.text(((W - w) / 2, 1080), str(num), font=f, fill="white", stroke_width=6, stroke_fill="black")
    if final:
        d.rounded_rectangle((70, 1180, 1010, 1560), radius=40, fill=(255, 255, 255, 235))
        f = F(800, 52); lines = wrap(d, final, f, 820)
        y = 1180 + (380 - len(lines) * 66) / 2
        for l in lines:
            w = d.textlength(l, font=f); d.text(((W - w) / 2, y), l, font=f, fill="#14151C"); y += 66
    return im

# (номер, начало в исходнике, длительность)
STEP = 1.1
SEG = [(25, 0.0), (26, 1.1), (27, 2.2), (28, 3.3),
       (30, 9.5), (31, 10.6), (32, 11.7), (33, 12.8),
       (35, 26.5), (37, 27.6), (40, 28.7), (42, 29.8)]
FINAL = ("29 октября разберу, что нужно знать до начала перименопаузы. Ссылка в шапке", 30.9, 18.62 - 13.2)

inputs, filt, labels = [], [], []
for i, (n, ss) in enumerate(SEG):
    p = O / f"n{i}.png"; overlay(num=n).save(p)
    inputs += ["-ss", str(ss), "-t", str(STEP), "-i", SRC, "-i", str(p)]
    a, b = 2 * i, 2 * i + 1
    filt.append(f"[{a}:v]scale={W}:{H},fps=30,setsar=1[v{i}];[v{i}][{b}:v]overlay=0:0,format=yuv420p[o{i}]")
    labels.append(f"[o{i}]")
k = len(SEG); p = O / "final.png"; overlay(final=FINAL[0]).save(p)
inputs += ["-ss", str(FINAL[1]), "-t", str(FINAL[2]), "-i", SRC, "-i", str(p)]
filt.append(f"[{2*k}:v]scale={W}:{H},fps=30,setsar=1[v{k}];[v{k}][{2*k+1}:v]overlay=0:0,format=yuv420p[o{k}]")
labels.append(f"[o{k}]")
inputs += ["-i", REF]
filt.append("".join(labels) + f"concat=n={k+1}:v=1:a=0[out]")
cmd = [FF, "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-map", f"{2*k+2}:a",
       "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
       str(D / "reel1-reactions.mp4")]
subprocess.run(cmd, check=True); print("ok")
