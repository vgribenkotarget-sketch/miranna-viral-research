"""Мемы и карточка для Threads, партия 2. Использует функции партии 1 (Golos, водяной знак miranna.io)."""
import pathlib
from PIL import Image, ImageDraw
from build_memes_lib import F, block, mark, top_caption
D = pathlib.Path(__file__).parent; I = D / "img"; O = D / "batch-02"; O.mkdir(exist_ok=True)

# 1. Сауна — Surprised Pikachu (верхняя белая часть шаблона под текст)
im = Image.open(I / "2kbn1e.jpg").convert("RGB"); W, H = im.size; d = ImageDraw.Draw(im)
y = block(d, (70, 60), "Исследование: сауна снижает риск болезней лёгких на 41%", F(800, 96), W - 140)
y = block(d, (70, y + 30), "Участники: только финские мужчины 42–61 лет", F(600, 86), W - 140)
block(d, (70, y + 30), "Я, женщина 34 лет:", F(600, 86), W - 140)
mark(im).save(O / "01-sauna-pikachu.jpg", quality=92)

# 4. Браслеты — Change my mind
im = Image.open(I / "24y43o.jpg").convert("RGB"); im = im.resize((im.width * 3, im.height * 3), Image.LANCZOS); d = ImageDraw.Draw(im)
block(d, (700, 650), "Калории в фитнес-браслете — художественная литература", F(800, 44), 560, align="center")
mark(im).save(O / "04-bracelet-changemymind.jpg", quality=92)

# 5. Мысли во время секса — Distracted boyfriend
im = Image.open(I / "1ur9b0.jpg").convert("RGB"); d = ImageDraw.Draw(im)
def lab(cx, cy, text, w=300, size=40):
    f = F(800, size); lines = []
    from build_memes_lib import wrap
    lines = wrap(d, text, f, w); h = len(lines) * size * 1.15
    y = cy - h / 2
    for l in lines:
        tw = d.textlength(l, font=f); d.text((cx - tw / 2, y), l, font=f, fill="white", stroke_width=5, stroke_fill="black"); y += size * 1.15
lab(255, 470, "момент")
lab(700, 560, "мой мозг")
lab(985, 640, "«а я записала ребёнка к врачу?»", w=330)
im = top_caption(im, "92% людей во время секса думают о постороннем. Я:", 46)
mark(im).save(O / "05-thoughts-distracted.jpg", quality=92)

# 7. Карточка: исследования ЭД vs ПМС
W, H = 1080, 1080; im = Image.new("RGB", (W, H), "#14151C"); d = ImageDraw.Draw(im)
block(d, (80, 80), "Угадайте, чему наука уделяет больше внимания", F(800, 60), 920, fill="white")
def bar(y, label, sub, frac, col):
    d.text((80, y), label, font=F(800, 46), fill="white")
    d.text((80, y + 60), sub, font=F(500, 34), fill=(190, 192, 205))
    d.rounded_rectangle((80, y + 120, 80 + int(920 * frac), y + 200), radius=20, fill=col)
bar(330, "Эректильная дисфункция", "у 19% мужчин", 1.0, "#D4FF3A")
bar(600, "Предменструальные симптомы", "до 90% женщин", 0.2, "#FDB8F6")
d.text((80 + int(920 * 0.2) + 24, 742), "исследований в 5 раз меньше", font=F(800, 34), fill="#FDB8F6")
block(d, (80, 930), "Доктор Хейзел Уоллес, «Not Just a Period»", F(500, 30), 920, fill=(150, 152, 165))
mark(im).save(O / "07-research-gap.jpg", quality=92)

# 9. Вебинар 02 — Woman yelling at cat, подписи на белой плашке сверху в две колонки
im = Image.open(I / "345v97.jpg").convert("RGB").resize((1360, 876), Image.LANCZOS)
out = Image.new("RGB", (1360, 876 + 230), "white"); out.paste(im, (0, 230)); d = ImageDraw.Draw(out)
block(d, (30, 30), "«Вам 38, какая перименопауза, это стресс»", F(800, 46), 620, align="center")
block(d, (710, 30), "Я, проснувшаяся в 3:40 и злящаяся на звук жевания", F(800, 46), 620, align="center")
mark(out).save(O / "09-webinar02-cat.jpg", quality=92)
print("ok")
