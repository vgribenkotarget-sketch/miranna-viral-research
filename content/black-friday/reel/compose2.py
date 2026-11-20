"""Монтаж v2 (по правкам 19.11): только видео, без вставок и плашек.
A: кадры 1–128 — три карточки с надписями (L «Отёки по утрам», M «Плюс 5 кг просто так», R «Либидо на нуле» — её вытягивает Вера).
Склейка (момент «переворота» вырезан) → C: кадры 160–241 — Вера читает и хохочет, в руках остаются «Плюс 5 кг» и «Отёки» (L за M).
Одна надпись в стиле личного рилса: «Подарки Вселенной после 30» — ниже карточек, не на лице.
python3.13 track2.py FR && python3.13 compose2.py FR OUT"""
import cv2, numpy as np, json, sys
from PIL import Image, ImageDraw, ImageFont
FR, OUT = sys.argv[1], sys.argv[2]
W, H = 1080, 1920; S = W / 716
T = json.load(open("tracks4.json"))
INK = (22, 28, 70)
TEXT = {"L": "Отёки\nпо утрам", "M": "Плюс\n5 кг\nпросто\nтак", "R": "Либидо\nна нуле"}


def font(path, size, wght=None):
    f = ImageFont.truetype(path, size)
    if wght:
        try: f.set_variation_by_axes([wght])
        except Exception: pass
    return f


def card_rgba(text, cw, ch):
    k = 4; im = Image.new("RGBA", (cw * k, ch * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    size = int(ch * k * 0.6)
    while True:
        f = font("fonts/Caveat.ttf", size, 500)
        bb = d.multiline_textbbox((0, 0), text, font=f, spacing=-size * 0.08, align="center")
        if bb[2] - bb[0] < cw * k * 0.94 and bb[3] - bb[1] < ch * k * 0.80: break
        size -= 4
    x = (cw * k - (bb[2] - bb[0])) / 2 - bb[0]; y = ch * k * 0.06 - bb[1]
    d.multiline_text((x, y), text, font=f, fill=INK + (240,), spacing=-size * 0.08, align="center")
    return im


def quad_mask(quad):
    m = np.zeros((H, W), np.float32); cv2.fillConvexPoly(m, np.int32(quad), 1.0)
    return cv2.GaussianBlur(m, (5, 5), 0)


PAPER = None
def paper_mask(frame):
    hsv = cv2.cvtColor(np.clip(frame, 0, 255).astype(np.uint8), cv2.COLOR_BGR2HSV)
    m = ((hsv[..., 1] < 50) & (hsv[..., 2] > 170)).astype(np.float32)
    return cv2.GaussianBlur(m, (7, 7), 0)


def warp_onto(frame, rgba, quad, occl=None):
    h, w = rgba.height, rgba.width
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    wp = cv2.warpPerspective(np.array(rgba).astype(np.float32), M, (W, H), flags=cv2.INTER_AREA)
    a = wp[..., 3:4] / 255.0
    if occl is not None: a = a * (1 - occl[..., None])
    if PAPER is not None: a = a * PAPER[..., None]
    frame[:] = frame * (1 - a) + wp[..., 2::-1] * a


def q(base, off): return [[(x + off[0]) * S, (y + off[1]) * S] for x, y in base]


def src(i): return cv2.resize(cv2.imread(f"{FR}/{i:04d}.png"), (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)


# одна надпись — как у обычного человека в Instagram: белая плашка, чёрный текст
CAP = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(CAP); f = font("fonts/Manrope-ExtraBold.ttf", 58)
txt = "Подарки Вселенной после 30"; bb = d.textbbox((0, 0), txt, font=f); tw, th = bb[2] - bb[0], bb[3] - bb[1]
y0 = 1440
d.rounded_rectangle([W / 2 - tw / 2 - 26, y0, W / 2 + tw / 2 + 26, y0 + th + 34], radius=14, fill=(255, 255, 255, 250))
d.text((W / 2 - tw / 2 - bb[0], y0 + 17 - bb[1]), txt, font=f, fill=(0, 0, 0))
CAP = np.array(CAP).astype(np.float32); CA = CAP[..., 3:4] / 255.0


def cap(fr): return fr * (1 - CA) + CAP[..., 2::-1] * CA


n = 0
def write(fr):
    global n; n += 1; cv2.imwrite(f"{OUT}/{n:04d}.png", np.clip(fr, 0, 255).astype(np.uint8))


cards = {"L": card_rgba(TEXT["L"], 300, 230), "M": card_rgba(TEXT["M"], 300, 380), "R": card_rgba(TEXT["R"], 300, 380)}
def sq(pts): return [[x * S, y * S] for x, y in pts]
for i in range(1, 129):
    fr = src(i); A = T["A"]; PAPER = paper_mask(fr)
    qm, qr = sq(A["M"][str(i)]), sq(A["R"][str(i)])
    warp_onto(fr, cards["L"], sq(A["L"][str(i)]), occl=quad_mask(qm) if i > 80 else None)
    warp_onto(fr, cards["M"], qm, occl=quad_mask(qr) if i > 80 else None)
    warp_onto(fr, cards["R"], qr)
    write(cap(fr))

cl = card_rgba(TEXT["L"], 300, 300)
for i in range(160, 242):
    fr = src(i); PAPER = paper_mask(fr); qm = sq(T["C"]["M"][str(i)])
    c0 = np.float32(T["C"]["M"]["160"]).mean(0); c1 = np.float32(T["C"]["M"][str(i)]).mean(0)
    off = (c1 - c0) + (np.float32([301, 703]) - np.float32([301, 703]))
    warp_onto(fr, cl, q([[252,737],[392,722],[404,858],[260,851]], off), occl=quad_mask(qm))
    warp_onto(fr, cards["M"], qm)
    last = fr.copy()
    write(cap(fr))

# E — переход к продукту: последний кадр размывается, поверх — текст в стиле обычного рилса
def lines_layer(lines, y_start):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); y = y_start
    for txt, size, fill, color in lines:
        f = font("fonts/Manrope-ExtraBold.ttf", size); bb = d.textbbox((0, 0), txt, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        d.rounded_rectangle([W / 2 - tw / 2 - 24, y, W / 2 + tw / 2 + 24, y + th + 30], radius=14, fill=fill)
        d.text((W / 2 - tw / 2 - bb[0], y + 15 - bb[1]), txt, font=f, fill=color); y += th + 30 + 10
    a = np.array(im).astype(np.float32); return a, a[..., 3:4] / 255.0
WH, BK, LIME = (255, 255, 255, 250), (0, 0, 0), (212, 255, 58, 255)
L1 = lines_layer([("Вселенная, спасибо,", 60, WH, BK), ("но я лучше возьму", 60, WH, BK)], 640)
L2 = lines_layer([("3 лекции от крутых врачей", 60, WH, BK), ("за 1000 ₽", 76, LIME, BK)], 820)
L3 = lines_layer([("потому что Чёрная пятница", 60, WH, BK)], 1050)
L4 = lines_layer([("ссылка в шапке", 46, (61, 106, 232, 245), (255, 255, 255))], 1190)
def put(fr, layer): a, al = layer; return fr * (1 - al) + a[..., 2::-1] * al
for t in range(84):
    sig = 28 * min(1, t / 8)
    fr = cv2.GaussianBlur(last, (0, 0), sig) if sig > 0 else last.copy()
    fr = fr * (1 - 0.15 * min(1, t / 8))  # чуть темнее, чтобы текст читался
    if t >= 6: fr = put(fr, L1)
    if t >= 22: fr = put(fr, L2)
    if t >= 40: fr = put(fr, L3)
    if t >= 52: fr = put(fr, L4)
    write(fr)
print("frames", n)
