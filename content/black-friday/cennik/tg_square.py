"""Квадратная картинка 1080x1080 для поста «Холодный душ» про Чёрную пятницу: крафтовый ценник (из cennik.py) + врачи пака.
python3.13 tg_square.py"""
import math, numpy as np
from PIL import Image, ImageDraw, ImageFilter
import _tag_lib as L   # строит фон BG (здесь не используется) и ценник tag
W = H = 1080
bg = Image.new("RGB", (W, H), (240, 230, 216))
yy, xx = np.mgrid[0:H, 0:W]
light = np.clip(1 - (((xx - 330) / 900) ** 2 + ((yy - 380) / 900) ** 2), 0, 1)
arr = np.stack([232 + 18 * light, 220 + 20 * light, 204 + 22 * light], -1) + np.random.default_rng(1).normal(0, 2, (H, W, 1))
bg = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(bg)
# бечёвка + ценник, чуть повёрнут
K = 0.78
tag = L.tag.resize((int(L.TW * K), int(L.TH * K)), Image.LANCZOS)
lay = Image.new("RGBA", (W, H + 300))
ld = ImageDraw.Draw(lay); cx = 345; ty = 110
for k, col in [(9, (120, 88, 52)), (5, (176, 138, 92))]:
    ld.line([(cx, 0), (cx, ty + int(L.hy * K) + 300)], fill=col + (255,), width=k)
lay.alpha_composite(tag, (cx - tag.width // 2, ty + 300))
for k, col in [(9, (120, 88, 52)), (5, (176, 138, 92))]:
    ld.line([(cx, ty + 280), (cx, ty + 300 + int(L.hy * K) - 4)], fill=col + (255,), width=k)
lay = lay.rotate(-5, center=(cx, 0), resample=Image.BICUBIC).crop((0, 300, W, H + 300))
sh = lay.getchannel("A").filter(ImageFilter.GaussianBlur(20)).point(lambda v: int(v * .3))
shadow = Image.new("RGBA", (W, H), (60, 40, 20, 255)); shadow.putalpha(sh)
bg.alpha_composite(shadow, (30, 34)); bg.alpha_composite(lay)
# справа — врачи пака
f1 = L.font("Manrope-ExtraBold.ttf", 46); f2 = L.font("Manrope-ExtraBold.ttf", 32)
d = ImageDraw.Draw(bg)
d.text((640, 150), "Записи лекций", font=f1, fill=(40, 30, 20)); d.text((640, 205), "с врачами", font=f1, fill=(40, 30, 20))
docs = [("sokolova.jpg", "Эндокринолог"), ("valeria.jpg", "Гинеколог"), ("angelina.jpg", "Сексолог")]
for i, (ph, role) in enumerate(docs):
    y = 320 + i * 205
    im = Image.open(f"../stories/{ph}").convert("RGB"); s = min(im.size)
    im = im.crop(((im.width - s) // 2, 0, (im.width - s) // 2 + s, s)).resize((140, 140), Image.LANCZOS)
    m = Image.new("L", (140, 140), 0); ImageDraw.Draw(m).ellipse([0, 0, 139, 139], fill=255)
    ring = Image.new("RGBA", (152, 152), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([0, 0, 151, 151], fill=(255, 255, 255, 255))
    bg.alpha_composite(ring, (634, y - 6)); bg.paste(im, (640, y), m)
    d.text((800, y + 70), role, font=f2, fill=(40, 30, 20), anchor="lm")
d.rounded_rectangle([640, 950, 990, 1020], radius=35, fill=(206, 38, 38))
d.text((815, 985), "до 30 ноября", font=L.font("Manrope-ExtraBold.ttf", 36), fill=(255, 255, 255), anchor="mm")
logo = Image.open("../stories/logo.png").convert("RGBA").resize((60, 60)); bg.alpha_composite(logo, (W - 100, 40))
bg.convert("RGB").save("holoddush-bf.png")
print("ok")
