"""Сторис-анимация «Чёрная пятница» (неон): сначала мигая загорается белая надпись «Чёрная пятница»,
затем под ней яркий неон «−60%» и «на все записи лекций». 1080x1920, 24 к/с, 6 с. Внизу — место под стикер-ссылку.
python3.13 neon.py OUT_DIR && ffmpeg -framerate 24 -i OUT/%04d.png ... neon-bf.mp4"""
import sys, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; W, H, FPS = 1080, 1920, 24


def font(p, s, w=None):
    f = ImageFont.truetype(p, s)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f


def mask_text(text, fnt, cx, cy, outline=0):
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    if outline:
        d.text((cx, cy), text, font=fnt, fill=255, anchor="mm", stroke_width=outline, stroke_fill=255)
        inner = Image.new("L", (W, H), 0); ImageDraw.Draw(inner).text((cx, cy), text, font=fnt, fill=255, anchor="mm")
        inner = cv2.erode(np.array(inner), np.ones((3, 3), np.uint8), iterations=max(1, outline // 3))
        return np.clip(np.array(im).astype(np.float32) - inner, 0, 255) / 255
    d.text((cx, cy), text, font=fnt, fill=255, anchor="mm")
    return np.array(im).astype(np.float32) / 255


def neon(m, color, core=(255, 255, 255)):
    """Слои неона: широкое свечение, среднее, сама трубка (почти белая)."""
    c = np.float32(color)[None, None, ::-1] / 255; k = np.float32(core)[None, None, ::-1] / 255
    g1 = cv2.GaussianBlur(m, (0, 0), 45)[..., None] * 1.6
    g2 = cv2.GaussianBlur(m, (0, 0), 14)[..., None] * 1.4
    g3 = cv2.GaussianBlur(m, (0, 0), 4)[..., None] * 1.2
    tube = cv2.GaussianBlur(m, (0, 0), 1.2)[..., None]
    return np.clip(g1 * c * 0.9 + g2 * c + g3 * (c * 0.6 + k * 0.4) + tube * k, 0, 1.6)


# фон: тёмная кирпичная стена с виньеткой
rng = np.random.default_rng(3)
bg = np.full((H, W, 3), 0.035, np.float32)
for y in range(0, H, 84):
    off = 0 if (y // 84) % 2 == 0 else 95
    for x in range(-off, W, 190):
        tone = 0.05 + rng.random() * 0.018
        cv2.rectangle(bg, (x + 4, y + 4), (x + 186, y + 80), (tone * 0.95, tone, tone * 1.15), -1)
bg += rng.normal(0, 0.008, bg.shape).astype(np.float32)
yy, xx = np.mgrid[0:H, 0:W]; vig = 1.25 - 1.1 * (((xx - W / 2) / W) ** 2 * 2.2 + ((yy - H * 0.45) / H) ** 2 * 2.6)
bg *= np.clip(vig, 0.35, 1)[..., None]

M1 = np.maximum(mask_text("BLACK", font("LiberationSans-Regular.ttf", 200), W // 2, 640),
                mask_text("FRIDAY", font("LiberationSans-Regular.ttf", 200), W // 2, 830))
M2 = mask_text("−60%", font("Unbounded-800.ttf", 230), W // 2, 1110, outline=9)
M3 = mask_text("на все записи лекций", font("Manrope-ExtraBold.ttf", 76), W // 2, 1290)
N1 = neon(M1, (215, 225, 255))
# место под стикер-ссылку: неоновая рамка + рукописное «забрать лекции тут ↓»
_r = Image.new("L", (W, H), 0); ImageDraw.Draw(_r).rounded_rectangle([230, 1560, 850, 1700], radius=70, outline=255, width=7)
M4 = np.maximum(np.array(_r).astype(np.float32) / 255,
                mask_text("забрать лекции тут", font("LiberationSans-Regular.ttf", 64), W // 2 - 30, 1475))
_a = Image.new("L", (W, H), 0); _d = ImageDraw.Draw(_a)
_d.line([(845, 1445), (845, 1515)], fill=255, width=6); _d.line([(820, 1490), (845, 1518), (870, 1490)], fill=255, width=6, joint="curve")
M4 = np.maximum(M4, np.array(_a).astype(np.float32) / 255)
N4 = neon(M4, (215, 225, 255))
# крепёж: три тёмные планки и свисающий провод (как у настоящей вывески)
for yb in (600, 730, 860):
    cv2.rectangle(bg, (150, yb), (930, yb + 9), (0.012, 0.012, 0.014), -1)
    cv2.line(bg, (150, yb), (930, yb), (0.09, 0.09, 0.1), 1)
pts = np.int32([[318, 900], [300, 1000], [292, 1200], [296, 1500], [290, 1920]])
cv2.polylines(bg, [pts], False, (0.16, 0.16, 0.17), 3, cv2.LINE_AA)
cv2.polylines(bg, [np.int32([[880, 900], [905, 960], [915, 990]])], False, (0.16, 0.16, 0.17), 3, cv2.LINE_AA)
N2 = neon(M2, (255, 40, 170))
N3 = neon(M3, (255, 40, 170))


def flick(t, start, pattern):
    """Мигание при включении: pattern — список (длительность, вкл)."""
    if t < start: return 0.0
    acc = start
    for dur, on in pattern:
        if t < acc + dur: return on
        acc += dur
    return 1.0 - 0.04 * (np.sin(t * 37) > 0.97)  # лёгкое «гудение» трубки


P = [(0.08, 1), (0.10, 0), (0.06, 1), (0.18, 0), (0.05, .6), (0.08, 0), (0.12, 1), (0.05, .3)]
for i in range(int(6 * FPS)):
    t = i / FPS
    a1, a2, a3, a4 = flick(t, 0.5, P), flick(t, 1.9, P), flick(t, 2.5, P[:4]), flick(t, 3.2, P[:5])
    fr = bg * (1 + 0.5 * a1 * cv2.GaussianBlur(M1, (0, 0), 120)[..., None] * 6) + N1 * a1 + N2 * a2 + N3 * a3 + N4 * a4
    fr = np.clip(fr, 0, 1)
    cv2.imwrite(f"{OUT}/{i + 1:04d}.png", (fr * 255).astype(np.uint8))
print("ok")
