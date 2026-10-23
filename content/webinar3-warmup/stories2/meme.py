"""Мем «Две кнопки» для выхода 2: подпись сверху, длинные варианты на табличках кнопок."""
import pathlib
from PIL import Image, ImageDraw, ImageFont
D = pathlib.Path(__file__).parent
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)

def wrap(d, text, font, width):
    out, line = [], ""
    for w in text.split():
        t = (line + " " + w).strip()
        if d.textlength(t, font=font) <= width: line = t
        else: out.append(line); line = w
    out.append(line); return out

def plate(im, text, cx, cy, size, width, angle):
    d = ImageDraw.Draw(im); f = F(800, size); lines = wrap(d, text, f, width); lh = size * 1.13
    tw = max(d.textlength(l, font=f) for l in lines)
    lay = Image.new("RGBA", (int(tw + 36), int(lh * len(lines) + 30)), (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.rounded_rectangle((0, 0, lay.width - 1, lay.height - 1), radius=14, fill=(255, 255, 255, 240), outline=(20, 21, 28), width=3)
    for i, l in enumerate(lines):
        w = ld.textlength(l, font=f); ld.text(((lay.width - w) / 2, 14 + i * lh), l, font=f, fill="#14151C")
    lay = lay.rotate(angle, expand=True, resample=Image.BICUBIC)
    im.alpha_composite(lay, (int(cx - lay.width / 2), int(cy - lay.height / 2)))

im = Image.open(D / "tpl-twobuttons.jpg").convert("RGBA").resize((900, 1362), Image.LANCZOS)
plate(im, "согласиться, перетерпеть и сохранить отношения", 250, 250, 30, 250, 12)
plate(im, "отказать, а потом оправдываться и чувствовать вину", 590, 165, 30, 250, 12)
im = im.crop((0, 0, 900, 1320))
f = F(800, 44); d = ImageDraw.Draw(im)
top = "Я в 23:40: измотанная, уставшая, в голове сто мыслей, затроганная. Партнёр намекает на секс:"
lines = wrap(d, top, f, 820); h = int(len(lines) * 54 + 50)
out = Image.new("RGB", (900, 1320 + h), "white"); out.paste(im.convert("RGB"), (0, h)); d = ImageDraw.Draw(out)
for i, l in enumerate(lines): d.text((40, 26 + i * 54), l, font=f, fill="#14151C")
out.save(D / "meme-twobuttons-2.jpg", quality=92); print(out.size)
