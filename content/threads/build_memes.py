"""Мемы для Threads (партия 1). Шрифт Golos Text, водяной знак miranna.io."""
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

# 1. Drake
im = Image.open(I / "30b1gx.jpg").convert("RGB"); d = ImageDraw.Draw(im)
block(d, (620, 200), "Изучать эндометриоз", F(800, 78), 540, align="center")
block(d, (620, 700), "Вычислять идеальную длину ресниц", F(800, 78), 540, align="center")
im = top_caption(im, "Наука:", 64); mark(im).save(D / "post01-drake.jpg", quality=92)

# 4. This is fine
im = Image.open(I / "wxica.jpg").convert("RGB").resize((1160, 564), Image.LANCZOS)
d = ImageDraw.Draw(im)
d.rounded_rectangle((745, 22, 1135, 160), radius=40, fill="white")
block(d, (765, 48), "Это просто стресс", F(800, 38), 350, align="center")
im = top_caption(im, "82% женщин, впервые заметивших у себя симптомы перименопаузы:", 46)
mark(im).save(D / "post04-thisisfine.jpg", quality=92)

# 6. Aliens guy
im = Image.open(I / "26am.jpg").convert("RGB").resize((1000, 872), Image.LANCZOS).crop((10, 0, 780, 872)); d = ImageDraw.Draw(im)
block(d, (15, 30), "Я НЕ ГОВОРЮ, ЧТО ЭТО СТРЕСС", F(800, 62), 740, fill="white", align="center", stroke=5)
block(d, (15, 690), "НО ЭТО СТРЕСС", F(800, 78), 740, fill="white", align="center", stroke=5)
im = top_caption(im, "Врач, терапевт и гугл на любую мою жалобу:", 46); mark(im).save(D / "post06-stress.jpg", quality=92)

# 7. Вера
im = Image.open(I / "vera-skeptic.png").convert("RGB").crop((0, 60, 720, 960)).resize((1000, 1250), Image.LANCZOS)
d = ImageDraw.Draw(im)
block(d, (50, 1000), "«Ну а что вы хотели, возраст»", F(800, 64), 900, fill="white", align="center", stroke=5)
im = top_caption(im, "Мне 35. Пришла к врачу с бессонницей. Слышу:", 46); mark(im).save(D / "post07-vera.jpg", quality=92)

# 8. Pigeon
im = Image.open(I / "1o00in.jpg").convert("RGB"); d = ImageDraw.Draw(im)
block(d, (150, 330), "Наука", F(800, 90), 500, fill="white", align="center", stroke=6)
block(d, (1060, 150), "Высота каблука", F(800, 70), 480, fill="white", align="center", stroke=6)
block(d, (100, 1180), "Это приоритетное исследование?", F(800, 86), 1390, fill="white", align="center", stroke=6)
mark(im).save(D / "post08-pigeon.jpg", quality=92)
# 11. Обложка гайда
W, H = 1080, 1350
im = Image.new("RGB", (W, H), "#3D6AE8"); d = ImageDraw.Draw(im)
logo = Image.open(D.parent / "webinar2-announce" / "logo.png").convert("RGBA").resize((96, 96)); im.paste(logo, (80, 90), logo)
d.text((196, 116), "MIRANNA · ХОЛОДНЫЙ ДУШ", font=F(600, 32), fill="white")
d.rounded_rectangle((80, 300, 470, 370), radius=35, fill="#D4FF3A"); d.text((112, 314), "гайд · выжимка", font=F(800, 34), fill="#14151C")
y = block(d, (80, 420), "Сколько белка на самом деле нужно женщинам", F(800, 100), 920, fill="white", lh=1.05)
block(d, (80, y + 40), "Что говорят исследования, без воды: нормы, порции и почему 0,8 г на кг — это только минимум", F(500, 44), 880, fill="#E6ECFF", lh=1.3)
d.rounded_rectangle((80, 1150, 1000, 1260), radius=30, fill="white")
d.text((120, 1180), "Читать в сообществе «Холодный душ» →", font=F(800, 40), fill="#14151C")
im.save(D / "post11-guide.jpg", quality=92)
print("ok")
