"""Монтаж рилса «Чёрная пятница — вселенная после 30» из vera-bf-3cards-flip-raw.mp4 (кадры в папке FR).
A: кадры 1–84 — три карточки с надписями (трекинг из tracks.json) + верхний хук.
B: открытка-раскрытие «Тебе досталось: Либидо на нуле» (1,6 с).
C: кадры 150–241 — Вера хохочет + «Сюрприз: остальные тоже твои».
D: финальная плашка пака (2,6 с).
python3.13 track.py FR && python3.13 compose.py FR OUT_DIR && ffmpeg ... (см. build.sh)"""
import cv2, numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
FR, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920
S = W / 716
CAV, UNB, MAN = "fonts/Caveat.ttf", "fonts/Unbounded-800.ttf", "fonts/Manrope-ExtraBold.ttf"
INK = (28, 36, 82)
T = json.load(open("tracks.json"))
TEXTS = {"L": "Отёки\nпо утрам", "M": "Либидо\nна нуле", "R": "Плюс 5 кг\nпросто так"}


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def card_text_rgba(text, cw, ch):
    """Надпись маркером на прозрачном холсте размером карточки (cw x ch, в 4x)."""
    k = 4; im = Image.new("RGBA", (cw * k, ch * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    size = int(ch * k * 0.42)
    while True:
        f = font(CAV, size, 700)
        bb = d.multiline_textbbox((0, 0), text, font=f, spacing=-size * 0.05, align="center")
        if bb[2] - bb[0] < cw * k * 0.90 and bb[3] - bb[1] < ch * k * 0.70: break
        size -= 4
    x = (cw * k - (bb[2] - bb[0])) / 2 - bb[0]; y = ch * k * 0.08 - bb[1]
    d.multiline_text((x, y), text, font=f, fill=INK + (235,), spacing=-size * 0.05, align="center")
    return im


def warp_onto(frame, rgba, quad):
    """Наложить rgba (прямоугольник) на четырёхугольник quad (tl,tr,br,bl) кадра frame (BGR, float)."""
    h, w = rgba.height, rgba.width
    src = np.float32([[0, 0], [w, 0], [w, h], [0, h]])
    M = cv2.getPerspectiveTransform(src, np.float32(quad))
    arr = np.array(rgba).astype(np.float32)
    wp = cv2.warpPerspective(arr, M, (frame.shape[1], frame.shape[0]), flags=cv2.INTER_AREA)
    a = wp[..., 3:4] / 255.0
    frame[:] = frame * (1 - a) + wp[..., 2::-1] * a  # RGBA -> BGR


def text_box(img, text, fnt, cx, y, pad=(34, 22), fill=(255, 255, 255, 240), color=(20, 21, 28), radius=28, maxw=940):
    d = ImageDraw.Draw(img)
    bb = d.multiline_textbbox((0, 0), text, font=fnt, align="center", spacing=8)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x0 = cx - tw / 2 - pad[0]; y0 = y
    d.rounded_rectangle([x0, y0, x0 + tw + 2 * pad[0], y0 + th + 2 * pad[1]], radius=radius, fill=fill)
    d.multiline_text((cx - tw / 2 - bb[0], y0 + pad[1] - bb[1]), text, font=fnt, fill=color, align="center", spacing=8)
    return y0 + th + 2 * pad[1]


def overlay(frame_bgr, ov):
    a = np.array(ov).astype(np.float32); al = a[..., 3:4] / 255.0
    return frame_bgr * (1 - al) + a[..., 2::-1] * al


def src(i):
    f = cv2.imread(f"{FR}/{i:04d}.png")
    return cv2.resize(f, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)


# --- верхние надписи ---
HOOK = Image.new("RGBA", (W, H)); y = text_box(HOOK, "После 30 вселенная\nдарит подарок 🎁".replace("🎁", ""), font(MAN, 62), W // 2, 170)
text_box(HOOK, "Выбирай вслепую", font(MAN, 50), W // 2, y + 18, fill=(61, 106, 232, 245), color=(255, 255, 255))
SURPR = Image.new("RGBA", (W, H)); y = text_box(SURPR, "Сюрприз:", font(MAN, 56), W // 2, 170, fill=(212, 255, 58, 250))
text_box(SURPR, "остальные тоже твои", font(MAN, 62), W // 2, y + 14)

n = 0
def write(fr):
    global n; n += 1
    cv2.imwrite(f"{OUT}/{n:04d}.png", np.clip(fr, 0, 255).astype(np.uint8))

# A
cards = {k: card_text_rgba(TEXTS[k], 300, 300 if k != "L" else 230) for k in TEXTS}
for i in range(1, 85):
    fr = src(i)
    for k, q in T["Aquads"].items():
        dx, dy = T["A"][k][str(i)]
        qq = [[(x + dx) * S, (y + dy) * S] for x, y in q]
        warp_onto(fr, cards[k], qq)
    write(overlay(fr, HOOK))

# B — открытка
bg = Image.new("RGB", (W, H), (246, 241, 234)); d = ImageDraw.Draw(bg)
d.text((W / 2, 520), "Тебе досталось:", font=font(MAN, 64), fill=(20, 21, 28), anchor="mm")
card = Image.new("RGBA", (760, 600), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
dc.rounded_rectangle([20, 20, 740, 580], radius=24, fill=(255, 255, 255, 255))
f = font(CAV, 170, 700)
dc.multiline_text((380, 300), "Либидо\nна нуле", font=f, fill=INK, anchor="mm", align="center", spacing=-10)
shadow = Image.new("RGBA", card.size, (0, 0, 0, 0)); ImageDraw.Draw(shadow).rounded_rectangle([34, 40, 754, 600], radius=24, fill=(0, 0, 0, 60))
for t in range(38):
    p = min(1, t / 8); ang = -4 * p; sc = 0.6 + 0.4 * (1 - (1 - p) ** 3)
    fr = bg.copy().convert("RGBA")
    c2 = Image.alpha_composite(shadow, card).resize((int(760 * sc), int(600 * sc))).rotate(ang, expand=True, resample=Image.BICUBIC)
    fr.alpha_composite(c2, (int(W / 2 - c2.width / 2), int(1050 - c2.height / 2)))
    if t > 14:
        ImageDraw.Draw(fr).text((W / 2, 1520), "🎉".replace("🎉", "ура?.."), font=font(CAV, 110, 700), fill=(61, 106, 232), anchor="mm")
    write(cv2.cvtColor(np.array(fr.convert("RGB")), cv2.COLOR_RGB2BGR).astype(np.float32))

# C
front = card_text_rgba("Плюс\n5 кг\nпросто\nтак", 300, 400)
for i in range(150, 242):
    fr = src(i)
    dx, dy = T["C"]["F"][str(i)]
    warp_onto(fr, front, [[(x + dx) * S, (y + dy) * S] for x, y in T["Cquads"]["F"]])
    write(overlay(fr, SURPR))

# D — плашка
bg = Image.new("RGB", (W, H), (246, 241, 234)); d = ImageDraw.Draw(bg)
d.text((W / 2, 520), "Хорошая новость:", font=font(MAN, 64), fill=(61, 106, 232), anchor="mm")
d.multiline_text((W / 2, 700), "с этим можно\nразобраться", font=font(UNB, 96), fill=(20, 21, 28), anchor="mm", align="center", spacing=10)
d.multiline_text((W / 2, 1000), "3 лекции врачей:\nвес, перименопауза, желание", font=font(MAN, 58), fill=(42, 44, 56), anchor="mm", align="center", spacing=14)
d.rounded_rectangle([170, 1180, 910, 1340], radius=40, fill=(212, 255, 58))
d.text((W / 2, 1260), "1000 ₽ до 30.11", font=font(UNB, 66), fill=(20, 21, 28), anchor="mm")
d.text((W / 2, 1450), "Чёрная пятница · ссылка в шапке", font=font(MAN, 50), fill=(42, 44, 56), anchor="mm")
logo = Image.open("../stories/logo.png").convert("RGBA").resize((96, 96)) if __import__("os").path.exists("../stories/logo.png") else None
if logo: bg.paste(logo, (W // 2 - 48, 300), logo)
plate = cv2.cvtColor(np.array(bg), cv2.COLOR_RGB2BGR).astype(np.float32)
for t in range(62):
    write(plate)
print("frames", n)
