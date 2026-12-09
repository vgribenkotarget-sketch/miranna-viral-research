"""Мемы для выхода 1: «Две кнопки» (хук) и Drake (отвечающее желание). Шаблоны imgflip, подписи Golos."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
F = lambda s: ImageFont.truetype("/root/.fonts/GolosText-800.ttf", s)

def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out

def label(d, text, cx, cy, size, width, angle=0, im=None, fill="black", bg=None):
    f = F(size); lines = wrap(d, text, f, width); lh = size * 1.12
    tw = max(d.textlength(l, font=f) for l in lines); th = lh * len(lines)
    lay = Image.new("RGBA", (int(tw + 30), int(th + 24)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    if bg: ld.rounded_rectangle((0, 0, lay.width - 1, lay.height - 1), radius=12, fill=bg)
    for i, l in enumerate(lines):
        w = ld.textlength(l, font=f); ld.text(((lay.width - w) / 2, 10 + i * lh), l, font=f, fill=fill)
    lay = lay.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

# Две кнопки
im = Image.open(D / "tpl-twobuttons.jpg").convert("RGBA"); im = im.resize((900, 1362), Image.LANCZOS); d = ImageDraw.Draw(im)
label(d, "я его люблю", 280, 215, 40, 230, angle=12, im=im, bg=(255, 255, 255, 235))
label(d, "секса не хочется", 600, 175, 40, 230, angle=12, im=im, bg=(255, 255, 255, 235))
label(d, "я в 23:40", 450, 1240, 54, 700, im=im, fill="white", bg=(20, 21, 28, 210))
im.crop((0, 0, 900, 1320)).convert("RGB").save(D / "meme-twobuttons.jpg", quality=92)

# Drake
im = Image.open(D / "tpl-drake.jpg").convert("RGBA"); W, H = im.size; d = ImageDraw.Draw(im)
d.rectangle((W // 2, 0, W, H), fill="white")
for text, cy in [("желание вспыхивает само, как в кино", H * 0.25), ("сначала плед, чай и\u00a0обнимашки, а\u00a0там и желание подтянется", H * 0.75)]:
    f = F(int(W * 0.05)); lines = wrap(d, text, f, W * 0.44); lh = f.size * 1.15; y = cy - lh * len(lines) / 2
    for l in lines:
        w = d.textlength(l, font=f); d.text((W * 0.75 - w / 2, y), l, font=f, fill="black"); y += lh
im.convert("RGB").save(D / "meme-drake.jpg", quality=92)
print("ok", W, H)
