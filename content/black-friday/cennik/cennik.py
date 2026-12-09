"""Сторис-анимация «Чёрная пятница — ценник» (20.11): крафтовый ценник на бечёвке покачивается, тень на стене движется.
На ценнике: штамп BLACK FRIDAY, «3 записи лекций врачей», зачёркнутое 2530 ₽, новая цена 1000 ₽ красным маркером в обводке.
Внизу — пунктирная капсула под стикер-ссылку. 1080x1920, 24 к/с, бесшовная петля 4,8 с (×2 = 9,6 с).
python3.13 cennik.py OUT && ffmpeg -framerate 24 -i OUT/%04d.png -c:v libx264 -pix_fmt yuv420p cennik.mp4"""
import sys, math, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
OUT = sys.argv[1]; W, H, FPS = 1080, 1920, 24
rng = np.random.default_rng(7)


def font(p, s, w=None):
    f = ImageFont.truetype(p, s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f


# ---------- фон: тёплая стена со светом сверху ----------
yy, xx = np.mgrid[0:H, 0:W]
light = np.clip(1 - (((xx - W / 2) / (W * 0.9)) ** 2 + ((yy - 650) / (H * 0.75)) ** 2), 0, 1)
bg = np.stack([236 + 14 * light, 226 + 16 * light, 212 + 18 * light], -1)
bg += rng.normal(0, 2.2, (H, W, 1))
BG = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(BG)
# место под стикер-ссылку
for x in range(250, 830, 26):
    pass
d.rounded_rectangle([250, 1590, 830, 1730], radius=70, outline=(150, 112, 70, 200), width=5)
BG_np = np.array(BG)
# пунктир: вырезаем промежутки
mask = np.zeros((H, W), np.uint8); cv2.rounded = None
seg = Image.new("L", (W, H), 0); ImageDraw.Draw(seg).rounded_rectangle([250, 1590, 830, 1730], radius=70, outline=255, width=5)
seg = np.array(seg); ang = (np.degrees(np.arctan2(yy - 1660, (xx - 540) / 3.5)) + 360) % 360
gap = ((ang // 6) % 2 == 1) & (seg > 0)
BG_np[gap] = np.array(Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert("RGBA"))[gap]
BG = Image.fromarray(BG_np)
d = ImageDraw.Draw(BG)
d.line([(540, 1470), (540, 1555)], fill=(150, 112, 70), width=7); d.line([(512, 1525), (540, 1558), (568, 1525)], fill=(150, 112, 70), width=7, joint="curve")
logo = Image.open("../stories/logo.png").convert("RGBA").resize((64, 64)); BG.alpha_composite(logo, (W - 144, 130))

# ---------- ценник (рисуем крупно, со шнурком) ----------
TW, TH = 680, 940
tag = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
shape = Image.new("L", (TW, TH), 0)
ImageDraw.Draw(shape).polygon([(TW / 2, 0), (TW, 170), (TW, TH), (0, TH), (0, 170)], fill=255)
shape = shape.filter(ImageFilter.GaussianBlur(1))
# крафт с волокнами
kr = np.zeros((TH, TW, 3), np.float32) + np.float32([214, 182, 137])
kr += rng.normal(0, 5, (TH, TW, 1))
fib = np.zeros((TH, TW), np.float32)
for _ in range(500):
    x0, y0 = rng.integers(0, TW), rng.integers(0, TH); L = rng.integers(8, 40); a = rng.random() * math.pi
    cv2.line(fib, (int(x0), int(y0)), (int(x0 + L * math.cos(a)), int(y0 + L * math.sin(a))), float(rng.choice([-1, 1])), 1)
kr += cv2.GaussianBlur(fib, (0, 0), .7)[..., None] * 14
edge = cv2.GaussianBlur((np.array(shape) > 128).astype(np.float32), (0, 0), 18)
kr *= (0.86 + 0.14 * edge)[..., None]
tag = Image.fromarray(np.clip(kr, 0, 255).astype(np.uint8)).convert("RGBA"); tag.putalpha(shape)
td = ImageDraw.Draw(tag)
# люверс
hx, hy = TW // 2, 150
for r, col in [(44, (120, 120, 126)), (38, (205, 205, 210)), (30, (140, 140, 146)), (24, (236, 226, 212))]:
    td.ellipse([hx - r, hy - r, hx + r, hy + r], fill=col + (255,))
# штамп BLACK FRIDAY (чернила с потёртостями)
st = Image.new("L", (TW, TH), 0); sd = ImageDraw.Draw(st)
sd.rounded_rectangle([110, 250, 570, 470], radius=18, outline=255, width=9)
sd.text((340, 360), "BLACK\nFRIDAY", font=font("Unbounded-800.ttf", 76), fill=255, anchor="mm", align="center", spacing=4)
st = st.rotate(-4, center=(340, 360), resample=Image.BICUBIC)
wear = (rng.random((TH, TW)) > 0.12).astype(np.float32); wear = cv2.GaussianBlur(wear, (0, 0), 0.8)
sa = (np.array(st).astype(np.float32) / 255 * wear * 0.92 * 255).astype(np.uint8)
ink = Image.new("RGBA", (TW, TH), (24, 22, 30, 255)); ink.putalpha(Image.fromarray(sa)); tag.alpha_composite(ink)
td = ImageDraw.Draw(tag)
td.multiline_text((TW / 2, 575), "3 записи лекций\nврачей", font=font("Manrope-ExtraBold.ttf", 54), fill=(40, 30, 20), anchor="mm", align="center", spacing=8)
# старая цена, зачёркнутая маркером
td.text((TW / 2, 700), "2530 ₽", font=font("Manrope-ExtraBold.ttf", 56), fill=(95, 75, 55), anchor="mm")
red = (206, 38, 38, 235)
td.line([(220, 712), (300, 700), (380, 706), (462, 694)], fill=red, width=9, joint="curve")
# новая цена от руки + обводка
td.text((TW / 2, 830), "1000 ₽", font=font("Caveat.ttf", 190, 700), fill=red, anchor="mm")
td.arc([110, 735, 575, 935], start=200, end=545, fill=red, width=8)

# шнурок к люверсу (входит в слой, качается вместе с ценником)
PIV = (540, -120)  # точка подвеса за кадром
TX, TY = 540 - TW // 2, 420   # положение ценника без поворота
layer = Image.new("RGBA", (W, H + 400), (0, 0, 0, 0))
ld = ImageDraw.Draw(layer)
for k, col in [(9, (120, 88, 52)), (5, (176, 138, 92))]:
    ld.line([(540, 0), (540, TY + hy + 120)], fill=col + (255,), width=k)
for yk in range(10, TY + hy + 120, 18):  # скрутка бечёвки
    ld.line([(536, yk), (544, yk + 9)], fill=(110, 80, 48, 200), width=2)
layer.alpha_composite(tag, (TX, TY + 120))
# бечёвка поверх ценника — продета в люверс
for k, col in [(9, (120, 88, 52)), (5, (176, 138, 92))]:
    ld.line([(540, TY + 100), (540, TY + 120 + hy - 6)], fill=col + (255,), width=k)
# сам узел у люверса
ld.ellipse([532, TY + hy + 108, 548, TY + hy + 128], fill=(120, 88, 52, 255))
SHIFT = 120  # слой начинается на 120 px выше кадра


def frame(t):
    ang = 5.5 * math.sin(2 * math.pi * t / 4.8)
    rot = layer.rotate(ang, center=(PIV[0], PIV[1] + SHIFT), resample=Image.BICUBIC)
    # тень на стене: смещённая, размытая, качается чуть с запаздыванием
    a2 = 5.5 * math.sin(2 * math.pi * (t - 0.12) / 4.8)
    sh = layer.rotate(a2, center=(PIV[0], PIV[1] + SHIFT), resample=Image.BILINEAR).getchannel("A")
    sh = sh.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.32))
    fr = BG.copy()
    shadow = Image.new("RGBA", layer.size, (60, 40, 20, 255)); shadow.putalpha(sh)
    fr.alpha_composite(shadow.crop((0, SHIFT, W, SHIFT + H)), (34, 38))
    fr.alpha_composite(rot.crop((0, SHIFT, W, SHIFT + H)))
    return fr.convert("RGB")


N = int(4.8 * FPS)
for i in range(N):
    frame(i / FPS).save(f"{OUT}/{i + 1:04d}.png")
frame(1.2).save("cennik.png")
print("ok", N)
