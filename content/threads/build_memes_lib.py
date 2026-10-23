"""Общие функции мемов Threads: шрифт Golos Text, перенос строк, подпись сверху, водяной знак miranna.io."""
from PIL import Image, ImageDraw, ImageFont
import pathlib, textwrap
D = pathlib.Path(__file__).parent; I = D / "img"
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)

def wrap(draw, text, font, width):
    lines, line = [], ""
    for word in text.split():
        t = (line + " " + word).strip()
        if draw.textlength(t, font=font) <= width: line = t
        else: lines.append(line); line = word
    lines.append(line); return lines

def block(draw, xy, text, font, width, fill="#111", align="left", stroke=0, sfill="#000", lh=1.15):
    x, y = xy; ls = wrap(draw, text, font, width)
    for l in ls:
        w = draw.textlength(l, font=font)
        xx = x + (width - w) / 2 if align == "center" else x
        draw.text((xx, y), l, font=font, fill=fill, stroke_width=stroke, stroke_fill=sfill)
        y += font.size * lh
    return y

def mark(im):
    d = ImageDraw.Draw(im); f = F(500, max(16, im.width // 55))
    t = "miranna.io"; w = d.textlength(t, font=f)
    d.text((im.width - w - 14, im.height - f.size - 12), t, font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0))
    return im

def top_caption(im, text, size):
    """Белая плашка с подписью над картинкой, как в Twitter/Threads-мемах."""
    f = F(600, size); tmp = ImageDraw.Draw(im)
    lines = wrap(tmp, text, f, im.width - 60)
    h = int(len(lines) * size * 1.25 + 50)
    out = Image.new("RGB", (im.width, im.height + h), "white"); out.paste(im, (0, h))
    block(ImageDraw.Draw(out), (30, 25), text, f, im.width - 60, lh=1.25)
    return out

