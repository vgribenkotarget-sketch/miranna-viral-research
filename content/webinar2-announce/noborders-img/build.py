"""Картинка для посева в t.me/noborders_forwomen в стиле канала (по их карточкам «Гранты», «Мероприятие», «Стипендия»):
1080x1080, ровный серый фон, фиолетовый кистевой заголовок (Comforter Brush), подзаголовок Arial-подобным шрифтом,
крупная ч/б фигура с мягкой тенью, обрезанная низом кадра, розовая пометка + чёрная петля-стрелка,
белая звезда-бейдж с датой, оранжевые волнистые линии по углам (как в «Мероприятии»)."""
import pathlib, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
D = pathlib.Path(__file__).parent
S = 2160  # рисуем в 2x
BG, PURPLE, PINK, INK, ORANGE = (227, 226, 222), (82, 67, 168), (230, 132, 200), (17, 17, 17), (240, 96, 66)
BRUSH = lambda s: ImageFont.truetype(str(D / "ComforterBrush.ttf"), s)
SANS = lambda s: ImageFont.truetype("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf", s)
BOLD = lambda s: ImageFont.truetype(str(D / "Montserrat-800.ttf"), s)

im = Image.new("RGB", (S, S), BG); d = ImageDraw.Draw(im)

def squiggle(pts_fn, width, n=400):
    pts = [pts_fn(i / n) for i in range(n + 1)]
    d.line(pts, fill=ORANGE, width=width, joint="curve")
# оранжевые волны: правый верх и левый низ, уходят за край
squiggle(lambda t: (1900 + 330 * t + 90 * math.sin(t * 9), -60 + 260 * t + 120 * math.cos(t * 9)), 26)
squiggle(lambda t: (-80 + 520 * t + 110 * math.sin(t * 11), 1560 + 700 * t + 140 * math.cos(t * 11)), 26)

def center(text, font, y, fill, stroke=0):
    w = d.textlength(text, font=font); d.text(((S - w) / 2, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=fill)
center("Мероприятие", BRUSH(360), 50, PURPLE, stroke=3)
center("о перименопаузе от Биохакинг-клуба Miranna", SANS(72), 520, INK)

# Валерия: вырезка без белой обводки, контрастный ч/б, мягкая тень вправо-вниз, обрезана низом кадра
cut = Image.open(D.parent / "stories5/cut-2w.png").convert("RGBA")
a = cut.getchannel("A").filter(ImageFilter.MinFilter(25)).filter(ImageFilter.GaussianBlur(1.2))
g = ImageEnhance.Contrast(ImageOps.grayscale(cut.convert("RGB"))).enhance(1.25)
g = ImageEnhance.Brightness(g).enhance(0.97).convert("RGBA"); g.putalpha(a)
h = 1900; w = round(cut.width * h / cut.height); g = g.resize((w, h), Image.LANCZOS)
x, y = (S - w) // 2 - 60, 700
sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sh.paste((60, 60, 60, 110), (x + 30, y + 26), g.getchannel("A"))
sh = sh.filter(ImageFilter.GaussianBlur(26)); im.paste(sh, (0, 0), sh); im.paste(g, (x, y), g)
d = ImageDraw.Draw(im)

# розовая пометка справа + чёрная петля-стрелка
for i, t in enumerate(["ведёт врач-гинеколог", "Валерия Метальникова"]):
    f = BOLD(52); tw = d.textlength(t, font=f); cx = 1700
    d.text((cx - tw / 2 + 3, 760 + i * 74 + 4), t, font=f, fill=(190, 160, 180))
    d.text((cx - tw / 2, 760 + i * 74), t, font=f, fill=PINK)
# петля-стрелка как у них: хвост с петлёй справа, наконечник влево-вверх
pts = []
for k in range(161):
    t = k / 160
    bx, by = 1800 - 190 * t, 990 - 20 * t
    if 0.15 < t < 0.55:
        u = (t - 0.15) / 0.4 * 2 * math.pi; bx += 34 * math.sin(u); by += -34 * (1 - math.cos(u))
    pts.append((bx, by))
d.line(pts, fill=INK, width=6, joint="curve")
ex, ey = pts[-1]; d.line([(ex + 16, ey - 30), (ex, ey), (ex + 32, ey + 10)], fill=INK, width=6, joint="curve")

# белая звезда-бейдж с датой
cx, cy, R, r, N = 1760, 1720, 250, 205, 14
star = [(cx + (R if k % 2 == 0 else r) * math.cos(math.pi * k / N), cy + (R if k % 2 == 0 else r) * math.sin(math.pi * k / N)) for k in range(2 * N)]
d.polygon(star, fill="white")
for i, t in enumerate(["29 октября", "18:30 МСК", "онлайн"]):
    f = BOLD(58 if i < 2 else 46); tw = d.textlength(t, font=f); d.text((cx - tw / 2, cy - 110 + i * 76 + (10 if i == 2 else 0)), t, font=f, fill=PINK)

im.resize((1080, 1080), Image.LANCZOS).save(D / "noborders-1080.png")
im.resize((800, 800), Image.LANCZOS).save(D / "noborders.png")
print("ok")
