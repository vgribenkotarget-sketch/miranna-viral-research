"""Рилс 1 Валерии: «Может ли в этом возрасте начаться перименопауза?» (реакции по возрасту).
Структура и звук по референсу DeedG47Nlpb: смена возраста на каждой склейке (сетка референса ~0.633 с),
внутри группы одна и та же реакция разными дублями (нет → 50/50 → да), в финале Валерия говорит сама.
Исходник IMG_8974.MOV. Запуск: python3 build.py <IMG_8974.MOV> <ref.mp4> <ffmpeg>"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
SRC, REF, FF = sys.argv[1:4]
D = pathlib.Path(__file__).parent; O = D / "ov"; O.mkdir(exist_ok=True)
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
W, H = 1080, 1920
HEAD = "Может ли в этом возрасте начаться перименопауза?"

def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out

def centered(d, lines, font, y, lh, stroke=3):
    for l in lines:
        w = d.textlength(l, font=font)
        d.text(((W - w) / 2, y), l, font=font, fill="white", stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
        y += lh

def overlay(label=None, sub=None):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(800, 54); centered(d, wrap(d, HEAD, f, 860), f, 300, 66)
    if label:
        f = F(800, 66); centered(d, [label], f, 1250, 0, stroke=4)
    if sub:
        f = F(800, 52); centered(d, wrap(d, sub, f, 900), f, 1250, 64, stroke=4)
    return im

# сетка склеек из референса (кадры 19/19/19/20...), с
CUTS = [0, .633, 1.267, 1.9, 2.533, 3.2, 3.867, 4.533, 5.2, 5.867, 6.533, 7.2, 7.867]
# (подпись, начало дубля в исходнике): нет — скепсис, руки скрещены; 50/50 — «ну такое» рукой; да — разводит руками
TAKES = [("25 лет", 0.3), ("26 лет", 1.3), ("27 лет", 2.3), ("28 лет", 3.4),
         ("30 лет", 6.6), ("31 год", 8.3), ("32 года", 10.3), ("33 года", 12.5),
         ("35 лет", 19.2), ("37 лет", 20.4), ("40 лет", 21.6), ("42 года", 22.7)]
SPEECH = 27.0   # дальше Валерия говорит в камеру до ~34.9
SUBS = [("29 октября я разберу, что нужно знать до начала перименопаузы", SPEECH, 33.1),
        ("Ссылка в шапке профиля", 33.1, 35.0)]

segs = [(lab, ss, CUTS[i + 1] - CUTS[i]) for i, (lab, ss) in enumerate(TAKES)]
inputs, filt, labels = [], [], []
def add(i, ss, dur, png):
    inputs.extend(["-ss", str(ss), "-t", f"{dur:.3f}", "-i", SRC, "-i", str(png)])
    a, b = 2 * i, 2 * i + 1
    filt.append(f"[{a}:v]scale={W}:{H},fps=30,setsar=1,setpts=PTS-STARTPTS[v{i}];[v{i}][{b}:v]overlay=0:0,format=yuv420p[o{i}]")
    labels.append(f"[o{i}]")
for i, (lab, ss, dur) in enumerate(segs):
    p = O / f"n{i}.png"; overlay(label=lab).save(p); add(i, ss, dur, p)
for j, (txt, a0, a1) in enumerate(SUBS):
    p = O / f"s{j}.png"; overlay(sub=txt).save(p); add(len(segs) + j, a0, a1 - a0, p)
k = len(labels); T0 = CUTS[-1]
inputs += ["-i", REF, "-ss", str(SPEECH), "-t", str(SUBS[-1][2] - SPEECH), "-i", SRC]
filt.append("".join(labels) + f"concat=n={k}:v=1:a=0[out]")
# звук референса целиком на реакциях, под речью приглушён и затухает; голос Валерии поверх
filt.append(f"[{2*k}:a]volume='if(lt(t,{T0}),1,0.12)':eval=frame,afade=t=out:st=11.0:d=1.19[m]")
filt.append(f"[{2*k+1}:a]asetpts=PTS-STARTPTS,highpass=f=80,acompressor=threshold=0.1:ratio=4:attack=5:release=80:makeup=4,volume=1.6,adelay={int(T0*1000)}:all=1[vo]")
filt.append("[m][vo]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95[aout]")
cmd = [FF, "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-map", "[aout]",
       "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
       str(D / "reel1-reactions.mp4")]
subprocess.run(cmd, check=True); print("ok")
