"""Картинка для посева в t.me/noborders_forwomen в стиле канала: 800x800, светло-серый фон с пастельными пятнами,
фиолетовый рукописный заголовок, ч/б фигура, белый кружок с датой, розовые дудлы. Рендер в 1600 и уменьшение."""
import pathlib
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageEnhance
D = pathlib.Path(__file__).parent
S = 1600
BG, PURPLE, PINK, INK = (227, 226, 222), (91, 69, 194), (232, 80, 140), (20, 20, 22)
G = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
SCRIPT = ImageFont.truetype(str(D / "MarckScript.ttf"), 300)

im = Image.new("RGB", (S, S), BG)
# пастельные пятна
blobs = Image.new("RGBA", (S, S), (0, 0, 0, 0)); b = ImageDraw.Draw(blobs)
b.ellipse((-260, 820, 420, 1500), fill=(246, 196, 214, 150)); b.ellipse((1180, 380, 1820, 1000), fill=(250, 214, 190, 140))
b.ellipse((1100, -200, 1700, 260), fill=(214, 206, 246, 120))
im.paste(blobs.filter(ImageFilter.GaussianBlur(120)), (0, 0), blobs.filter(ImageFilter.GaussianBlur(120)))
d = ImageDraw.Draw(im)

def center(text, font, y, fill, stroke=0):
    w = d.textlength(text, font=font); d.text(((S - w) / 2, y), text, font=font, fill=fill, stroke_width=stroke, stroke_fill=fill)
sz = 300
while ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength("Мероприятие", font=ImageFont.truetype(str(D / "MarckScript.ttf"), sz)) > 1180: sz -= 4
SCRIPT = ImageFont.truetype(str(D / "MarckScript.ttf"), sz)
center("Мероприятие", SCRIPT, 50, PURPLE, stroke=4)
center("в Биохакинг-клубе Miranna: встреча с врачом о перименопаузе", G(500, 46), 345, INK)

# Валерия: вырезка без белой обводки, ч/б
cut = Image.open(D.parent / "stories5/cut-2w.png").convert("RGBA")
a = cut.getchannel("A").filter(ImageFilter.MinFilter(25)).filter(ImageFilter.GaussianBlur(1.2))
gray = ImageEnhance.Contrast(ImageOps.grayscale(cut.convert("RGB"))).enhance(1.12).convert("RGBA"); gray.putalpha(a)
h = 1180; w = round(cut.width * h / cut.height); gray = gray.resize((w, h), Image.LANCZOS)
x, y = (S - w) // 2 + 40, S - h + 30
sh = Image.new("RGBA", (S, S), (0, 0, 0, 0)); sh.paste((0, 0, 0, 70), (x + 14, y + 18), gray.getchannel("A"))
im.paste(sh.filter(ImageFilter.GaussianBlur(22)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
im.paste(gray, (x, y), gray)

# белый кружок с датой
cx, cy, r = 1290, 1060, 150
d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="white")
for i, (t, f) in enumerate([("29 октября", G(800, 48)), ("18:30 МСК", G(800, 48)), ("онлайн", G(600, 36))]):
    w = d.textlength(t, font=f); d.text((cx - w / 2, cy - 82 + i * 60 + (8 if i == 2 else 0)), t, font=f, fill=PINK)

# розовая пометка слева + стрелка
for i, t in enumerate(["ведёт", "врач-гинеколог", "Валерия", "Метальникова"]):
    w = d.textlength(t, font=G(800, 40)); d.text((300 - w / 2, 640 + i * 46), t, font=G(800, 40), fill=PINK)
pts = [(220 + t * 1.6, 920 + 40 * __import__("math").sin(t / 22)) for t in range(0, 120, 4)]
d.line(pts, fill=INK, width=5, joint="curve"); ex, ey = pts[-1]
d.line([(ex - 26, ey - 22), (ex, ey), (ex - 30, ey + 14)], fill=INK, width=5, joint="curve")

# дудлы: цветочки и сердечки
def flower(x, y, r, col):
    for k in range(5):
        import math
        a_ = k * 2 * math.pi / 5; px, py = x + r * 0.9 * math.cos(a_), y + r * 0.9 * math.sin(a_)
        d.ellipse((px - r * 0.6, py - r * 0.6, px + r * 0.6, py + r * 0.6), fill=col)
    d.ellipse((x - r * 0.35, y - r * 0.35, x + r * 0.35, y + r * 0.35), fill=(255, 236, 244))
def heart(x, y, s, col):
    d.ellipse((x - s, y - s, x, y), fill=col); d.ellipse((x, y - s, x + s, y), fill=col); d.polygon([(x - s, y - s / 2), (x + s, y - s / 2), (x, y + s)], fill=col)
flower(60, 1480, 80, (246, 186, 210)); flower(1500, 1500, 60, (246, 186, 210)); flower(1530, 90, 46, (240, 160, 196))
heart(1200, 1330, 30, PINK); heart(200, 1100, 22, PINK)
d.line([(1440, 760), (1440, 900)], fill=PINK, width=4)
for k in range(6): d.line([(1430, 770 + k * 25), (1450, 770 + k * 25)], fill=PINK, width=3)

im.resize((800, 800), Image.LANCZOS).save(D / "noborders.png")
im.resize((1080, 1080), Image.LANCZOS).save(D / "noborders-1080.png")
print("ok")
