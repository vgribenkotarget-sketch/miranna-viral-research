"""Рилс 1 Валерии: «Может ли в этом возрасте начаться перименопауза?» (реакции по возрасту).
Структура по референсу DeedG47Nlpb: на каждый возраст склейка, внутри группы повторяется ОДИН и тот же
короткий кусок реакции (нет → 50/50 → да), на каждую склейку жёсткий «бум» (синтезирован, пока нет нужного звука).
В финале Валерия говорит сама. Исходник IMG_8974.MOV. Запуск: python3 build.py <IMG_8974.MOV> <ffmpeg>"""
import sys, subprocess, pathlib
from PIL import Image, ImageDraw, ImageFont
SRC, FF = sys.argv[1:3]
import numpy as np, wave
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

CLIP = 0.6   # длина куска реакции = шаг склейки
NO, MID, YES = 3.6, 10.6, 21.95   # один и тот же кусок на всю группу
TAKES = [("25 лет", NO), ("26 лет", NO), ("27 лет", NO), ("28 лет", NO),
         ("30 лет", MID), ("31 год", MID), ("32 года", MID), ("33 года", MID),
         ("35 лет", YES), ("37 лет", YES), ("40 лет", YES), ("42 года", YES)]
CUTS = [i * CLIP for i in range(len(TAKES) + 1)]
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
# «бум» на каждую склейку: 808-удар (свип 150→42 Гц) + щелчок + перегруз
SR = 44100
def boom():
    t = np.arange(int(SR * 0.55)) / SR
    f = 42 + 108 * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    x = np.sin(ph) * np.exp(-t * 6.5) + 0.5 * np.random.default_rng(1).standard_normal(len(t)) * np.exp(-t * 90)
    return np.tanh(2.6 * x) * 0.9
total = T0 + SUBS[-1][2] - SPEECH
track = np.zeros(int(SR * total) + SR); bm = boom()
for c in CUTS[:-1] + [T0]:
    i = int(c * SR); track[i:i + len(bm)] += bm
track = np.clip(track, -1, 1); wp = O / "booms.wav"
with wave.open(str(wp), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((track * 32000).astype(np.int16).tobytes())
inputs += ["-i", str(wp), "-ss", str(SPEECH), "-t", str(SUBS[-1][2] - SPEECH), "-i", SRC]
filt.append("".join(labels) + f"concat=n={k}:v=1:a=0[out]")
filt.append(f"[{2*k}:a]volume=0.9[m]")
filt.append(f"[{2*k+1}:a]asetpts=PTS-STARTPTS,highpass=f=80,acompressor=threshold=0.1:ratio=4:attack=5:release=80:makeup=4,volume=1.6,adelay={int(T0*1000)}:all=1[vo]")
filt.append("[m][vo]amix=inputs=2:duration=shortest:normalize=0,alimiter=limit=0.95[aout]")
cmd = [FF, "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-map", "[aout]",
       "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
       str(D / "reel1-reactions.mp4")]
subprocess.run(cmd, check=True); print("ok")
