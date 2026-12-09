"""Рилс-тренд «Я сказала им, что боюсь потерять кое-что важное» с Верой (25.11.2026).
Тайминги сняты с референса (IMG_0697.MOV): первое фото 0–5.33 с, далее 10 кадров на бит, конец 12.13 с.
Звук добавляется в Instagram. python3.13 build.py -> vazhnoe.mp4"""
import subprocess, pathlib, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = pathlib.Path(__file__).parent; G = D / "gen"; OUT = D / "frames"; OUT.mkdir(exist_ok=True)
W, H = 1080, 1920
FONT = "/home/user/miranna-viral-research/content/black-friday/stories-obmen/fonts/"
def font(sz):
    for f in ["/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]:
        return ImageFont.truetype(f, sz)
rng = np.random.default_rng(1)
def grain(im, amt=7):
    a = np.asarray(im).astype(np.int16); a += rng.normal(0, amt, a.shape[:2])[..., None].astype(np.int16)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
def cover(im, w, h, cy=0.5):
    s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy); return im.crop((x, y, x + w, y + h))
def text_block(d, lines, y, sz, fill, shadow=None):
    f = font(sz)
    for ln in lines:
        if ln:
            tw = d.textlength(ln, font=f)
            if shadow: d.text(((W - tw) / 2 + 2, y + 2), ln, font=f, fill=shadow)
            d.text(((W - tw) / 2, y), ln, font=f, fill=fill)
        y += int(sz * 1.35)
# 1) первое фото
hero = cover(Image.open(G / "10-hero-v2.png").convert("RGB"), W, H, 0.45)
d = ImageDraw.Draw(hero)
text_block(d, ["я сказала им, что боюсь после 35", "потерять кое-что важное", "", "они спросили: «что?", "красоту? молодость?»"], 1150, 40, (255, 255, 255), (0, 0, 0, 120))
grain(hero, 5).save(OUT / "00.png")
# 2) нарезка
CAP = "«себя и свою энергию»"
slides = [("14-car", "box"), ("16-picnic", "box"), ("21-pottery-side", "box"), ("13-jump", "full"), ("04-pier", "box"),
          ("23-karaoke-side", "box"), ("22-bike-side", "box"), ("06-mountain", "full"), ("12-party", "box")]
for i, (n, mode) in enumerate(slides, 1):
    src = Image.open(G / f"{n}.png").convert("RGB")
    if mode == "full":
        fr = cover(src, W, H, 0.4); d = ImageDraw.Draw(fr)
        text_block(d, [CAP], 1420, 36, (255, 255, 255), (0, 0, 0))
    else:
        fr = Image.new("RGB", (W, H), (8, 8, 8)); ph = cover(src, W, 810); fr.paste(ph, (0, 520)); d = ImageDraw.Draw(fr)
        text_block(d, [CAP], 1372, 36, (255, 255, 255))
    grain(fr, 6).save(OUT / f"{i:02d}.png")
# тайминги по второму референсу (ref2.mp4, ролик тренда со звуком): склейки по кадрам 130,144,159,181,213,244,274,314,363 при 30 к/с
cuts = [0, 4.333, 4.800, 5.300, 6.033, 7.100, 8.133, 9.133, 10.467, 12.100, 12.745]
lst = OUT / "list.txt"
with open(lst, "w") as fh:
    for i in range(len(cuts) - 1):
        fh.write(f"file '{OUT}/{i:02d}.png'\nduration {cuts[i+1]-cuts[i]:.3f}\n")
    fh.write(f"file '{OUT}/{len(cuts)-2:02d}.png'\n")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-vf", "fps=30,format=yuv420p",
                "-c:v", "libx264", "-crf", "17", str(D / "vazhnoe.mp4")], check=True)
print("ok")
