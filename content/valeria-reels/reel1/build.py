"""Рилс 1 Валерии: «Может ли в этом возрасте начаться перименопауза?» (реакции по возрасту).
Структура по референсу DeedG47Nlpb: на каждый возраст склейка, внутри группы повторяется ОДИН и тот же
кусок реакции (нет → 50/50 → да). Склейки стоят ровно в долю бита 100 BPM (0.6 с = 18 кадров),
на каждую — удар (808 + клэп), под всем синтезированный бит; в финале Валерия говорит сама, бит тихо под голосом.
Исходники IMG_8974.MOV (нет, 50/50, финал) и IMG_8978.MOV («да»: улыбка и два больших пальца).
Запуск: python3 build.py <IMG_8974.MOV> <IMG_8978.MOV> <ffmpeg>"""
import sys, subprocess, pathlib, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
SRC, SRC_YES, FF = sys.argv[1:4]
D = pathlib.Path(__file__).parent; O = D / "ov"; O.mkdir(exist_ok=True)
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
W, H, FPS = 1080, 1920, 30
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

BEAT = 0.6; NF = round(BEAT * FPS)   # 18 кадров на возраст
NO, MID, YES = (0, 3.6), (0, 10.6), (1, 5.2)   # (исходник, с): хмурится и отмахивается; качает ладонью; улыбка + два пальца вверх
TAKES = [("25 лет", NO), ("26 лет", NO), ("27 лет", NO), ("28 лет", NO),
         ("30 лет", MID), ("31 год", MID), ("32 года", MID), ("33 года", MID),
         ("35 лет", YES), ("37 лет", YES), ("40 лет", YES), ("42 года", YES)]
SPEECH = 27.0   # дальше Валерия говорит в камеру до ~34.9
SUBS = [("29 октября я разберу, что нужно знать до начала перименопаузы", SPEECH, 33.1),
        ("Ссылка в шапке профиля", 33.1, 35.0)]
T0 = len(TAKES) * BEAT
TOTAL = T0 + SUBS[-1][2] - SPEECH

# ── видео: один вход, нарезка по кадрам (у исходника с iPhone плавающий fps, -ss/-t давали 15 кадров вместо 18)
segs = [(lab, src, round(ss * FPS), NF) for lab, (src, ss) in TAKES] + [(txt, 0, round(a * FPS), round((b - a) * FPS)) for txt, a, b in SUBS]
nsrc = [sum(1 for sg in segs if sg[1] == k) for k in (0, 1)]
filt = [f"[{k}:v]fps={FPS},scale={W}:{H},setsar=1,split={nsrc[k]}" + "".join(f"[s{i}]" for i, sg in enumerate(segs) if sg[1] == k) for k in (0, 1)]
inputs = ["-i", SRC, "-i", SRC_YES]
for i, (txt, _, f0, n) in enumerate(segs):
    filt.append(f"[s{i}]trim=start_frame={f0}:end_frame={f0 + n},setpts=PTS-STARTPTS[t{i}]")
filt.append("".join(f"[t{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=0[c0]")
# подписи накладываются на уже склеенную дорожку по номерам кадров, тайминг склеек не трогают
start = 0
for i, (txt, _, f0, n) in enumerate(segs):
    p = O / f"o{i}.png"; (overlay(label=txt) if i < len(TAKES) else overlay(sub=txt)).save(p)
    inputs += ["-i", str(p)]
    filt.append(f"[c{i}][{i + 2}:v]overlay=0:0:enable='between(n,{start},{start + n - 1})'[c{i + 1}]")
    start += n
filt.append(f"[c{len(segs)}]format=yuv420p[out]")

# ── звук: бит 100 BPM, удар на каждую склейку
SR = 44100; rng = np.random.default_rng(7)
def env(n, k): return np.exp(-np.arange(n) / SR * k)
def kick():   # 808 со свипом, перегруз
    t = np.arange(int(SR * .5)) / SR; f = 45 + 140 * np.exp(-t * 32)
    return np.tanh(2.4 * np.sin(2 * np.pi * np.cumsum(f) / SR) * env(len(t), 6))
def clap():   # три коротких шумовых всплеска + хвост, полоса 1–3 кГц
    n = int(SR * .25); x = np.zeros(n)
    for o in (0, .011, .022): i = int(o * SR); x[i:] += rng.standard_normal(n - i) * env(n - i, 60 if o < .02 else 14)
    X = np.fft.rfft(x); fr = np.fft.rfftfreq(n, 1 / SR); X[(fr < 900) | (fr > 4000)] *= .15
    return np.fft.irfft(X, n) * .5
def hat(open_=False):
    n = int(SR * (.12 if open_ else .04)); x = rng.standard_normal(n)
    X = np.fft.rfft(x); X[np.fft.rfftfreq(n, 1 / SR) < 7000] = 0
    return np.fft.irfft(X, n) * env(n, 25 if open_ else 90) * .35
def riser(dur):  # шумовой «вжух» к смене группы
    n = int(SR * dur); x = rng.standard_normal(n); X = np.fft.rfft(x); X[np.fft.rfftfreq(n, 1 / SR) < 2500] *= .2
    return np.fft.irfft(X, n) * np.linspace(0, 1, n) ** 2.5 * .35
def note(freq, dur, kind="pad"):
    t = np.arange(int(SR * dur)) / SR
    if kind == "pad":   # три расстроенных пилы, мягкая атака
        x = sum(2 * ((t * freq * d) % 1) - 1 for d in (1, 1.006, .994)) / 3
        X = np.fft.rfft(x); X[np.fft.rfftfreq(len(x), 1 / SR) > 1400] = 0; x = np.fft.irfft(X, len(x))
        return x * np.minimum(1, t / .08) * np.minimum(1, (dur - t) / .1) * .12
    return np.sin(2 * np.pi * freq * t) * np.minimum(1, (dur - t) / .05) * env(len(t), 1.5) * .5  # саб-бас

mus = np.zeros(int(SR * (TOTAL + 1))); hits = np.zeros_like(mus)
def put(buf, x, at):
    i = int(at * SR); j = min(len(buf), i + len(x)); buf[i:j] += x[:j - i]
CHORDS = [(220, 261.6, 329.6), (174.6, 220, 261.6), (196, 246.9, 293.7), (164.8, 207.7, 246.9)]  # Am F G E
BASS = [55, 43.65, 49, 41.2]
bars = int(np.ceil(TOTAL / (4 * BEAT)))
for b in range(bars):
    t0 = b * 4 * BEAT; c = b % 4
    for fq in CHORDS[c]: put(mus, note(fq, 4 * BEAT), t0)
    put(mus, note(BASS[c], 4 * BEAT, "bass"), t0)
    for e in range(8): put(mus, hat(open_=(e % 4 == 3)), t0 + e * BEAT / 2)
    if t0 >= T0:   # под речью: только клэп на 2 и 4
        for q in (1, 3): put(mus, clap() * .5, t0 + q * BEAT)
for i in range(len(TAKES)):     # удар на каждую склейку
    put(hits, kick(), i * BEAT); put(hits, clap(), i * BEAT)
    if i % 4 == 3: put(hits, riser(BEAT), i * BEAT)   # «вжух» перед сменой реакции
put(hits, kick() * 1.2, T0)
duck = np.where(np.arange(len(mus)) / SR < T0, 1.0, .35)   # под голосом бит тише
mix = mus * duck + hits * .9
fade = np.clip((TOTAL - np.arange(len(mix)) / SR) / 1.2, 0, 1); mix *= fade
mix = np.tanh(mix * 1.1) * .9
wp = O / "beat.wav"
with wave.open(str(wp), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32000).astype(np.int16).tobytes())

n = len(segs) + 2
inputs += ["-i", str(wp), "-ss", str(SPEECH), "-t", str(SUBS[-1][2] - SPEECH), "-i", SRC]
filt.append(f"[{n}:a]volume=0.85[m]")
filt.append(f"[{n + 1}:a]asetpts=PTS-STARTPTS,highpass=f=80,acompressor=threshold=0.1:ratio=4:attack=5:release=80:makeup=4,volume=1.7,adelay={int(T0 * 1000)}:all=1[vo]")
filt.append(f"[m][vo]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95,atrim=0:{TOTAL:.3f}[aout]")
cmd = [FF, "-loglevel", "error", "-y", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-map", "[aout]",
       "-r", str(FPS), "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
       str(D / "reel1-reactions.mp4")]
subprocess.run(cmd, check=True); print("ok")
