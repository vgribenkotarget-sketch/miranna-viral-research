"""Черновой монтаж рилса «Эволюция героинь GTA» (20.11.2026). Источники — src/ и covers/ (в .gitignore, чужой контент).
1080x1920, 30 к/с. Быстрые склейки 0,4–0,8 с, лёгкий наезд камеры, вспышка на склейке, год крупно, реплики — субтитрами.
Кадр с Верой — заглушка (генерация не делалась). Кадры со шприцем/«стероидами» из lucia-gym.mp4 не используются.
python3.13 montage.py OUT && ffmpeg -framerate 30 -i OUT/%05d.png -c:v libx264 -pix_fmt yuv420p draft.mp4"""
import sys, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
OUT = sys.argv[1]; W, H, FPS = 1080, 1920, 30
UNB, MAN = "fonts/Unbounded-800.ttf", "fonts/Manrope-ExtraBold.ttf"
caps = {}


def cap_video(name):
    if name not in caps: caps[name] = cv2.VideoCapture(f"src/{name}")
    return caps[name]


def grab(name, t):
    c = cap_video(name); c.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, f = c.read(); return f


def img(path):
    im = Image.open(path).convert("RGB"); return cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)


def fill(src, cx=None, box=None, zoom=1.0):
    """Кадр 9:16. cx — центр по x для широких источников (обрезка), box — вырезать область и вписать на размытый фон."""
    if box is not None:
        x0, y0, x1, y1 = box; src = src[y0:y1, x0:x1]
        h, w = src.shape[:2]; s = min(W / w, H * 0.62 / h) * zoom
        fg = cv2.resize(src, (int(w * s), int(h * s)), interpolation=cv2.INTER_CUBIC)
        bg = cv2.GaussianBlur(cv2.resize(src, (W, H)), (0, 0), 40) * 0.55
        if fg.shape[1] > W: o = (fg.shape[1] - W) // 2; fg = fg[:, o:o + W]
        if fg.shape[0] > H: o = (fg.shape[0] - H) // 2; fg = fg[o:o + H]
        y = max((H - fg.shape[0]) // 2 - 60, 0); x = (W - fg.shape[1]) // 2
        bg[y:y + fg.shape[0], x:x + fg.shape[1]] = fg
        return bg.astype(np.float32)
    h, w = src.shape[:2]
    ch = h / zoom; cw = ch * W / H
    if cw > w: cw = w; ch = cw * H / W
    cx = w / 2 if cx is None else cx
    x0 = int(np.clip(cx - cw / 2, 0, w - cw)); y0 = int((h - ch) / 2)
    return cv2.resize(src[y0:y0 + int(ch), x0:x0 + int(cw)], (W, H), interpolation=cv2.INTER_CUBIC).astype(np.float32)


SUBS = False  # субтитры — после озвучки
def text_layer(year=None, cap=None, tag=None):
    if not SUBS: cap = None
    L = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(L)
    if year:
        f = ImageFont.truetype(UNB, 170 if len(year) <= 4 else 120)
        d.text((W / 2, 1180), year, font=f, fill=(255, 255, 255), anchor="mm", stroke_width=10, stroke_fill=(20, 10, 40))
    if tag:
        f = ImageFont.truetype(MAN, 52); bb = d.textbbox((W / 2, 1310), tag, font=f, anchor="mm")
        d.rounded_rectangle([bb[0] - 22, bb[1] - 14, bb[2] + 22, bb[3] + 14], radius=14, fill=(255, 64, 170, 245))
        d.text((W / 2, 1310), tag, font=f, fill=(255, 255, 255), anchor="mm")
    if cap:
        f = ImageFont.truetype(MAN, 48); y = 1440
        for line in cap.split("\n"):
            bb = d.textbbox((W / 2, y), line, font=f, anchor="mm")
            d.rounded_rectangle([bb[0] - 20, bb[1] - 12, bb[2] + 20, bb[3] + 12], radius=12, fill=(255, 255, 255, 245))
            d.text((W / 2, y), line, font=f, fill=(0, 0, 0), anchor="mm"); y += 82
    a = np.array(L).astype(np.float32); return a[..., 2::-1], a[..., 3:4] / 255


n = 0
def emit(fr):
    global n; n += 1; cv2.imwrite(f"{OUT}/{n:05d}.png", np.clip(fr, 0, 255).astype(np.uint8))


def shot(get, dur, year=None, cap=None, tag=None, z0=1.0, z1=1.08, flash=True):
    """get(t, zoom) -> кадр 1080x1920; dur в секундах."""
    rgb, al = text_layer(year, cap, tag); N = max(1, int(round(dur * FPS)))
    for i in range(N):
        p = i / max(N - 1, 1); fr = get(i / FPS, z0 + (z1 - z0) * p)
        if flash and i < 2: fr = fr + (255 - fr) * (0.6 if i == 0 else 0.25)
        emit(fr * (1 - al) + rgb * al)


def vid(name, t0, cx=None, box=None):
    k = 1.16 if name.startswith("gta6-") else 1.0  # у трейлеров кинорамка — убираем чёрные полосы
    return lambda t, z: fill(grab(name, t0 + t), cx=cx, box=box, zoom=z * k)


def still(path, cx=None, box=None):
    s = img(path); return lambda t, z: fill(s, cx=cx, box=box, zoom=z)


# 1 — Вера (заглушка)
ph = np.full((H, W, 3), 60, np.uint8)
cv2.putText(ph, "VERA: SELFIE, SHOCK", (120, 900), cv2.FONT_HERSHEY_SIMPLEX, 2.2, (230, 230, 230), 5)
phf = ph.astype(np.float32)
shot(lambda t, z: phf, 3.0, cap="Я в шоке: даже героиня GTA\nдоказывает, что сила и мышцы —\nновая роскошь. Смотрите", flash=False)

# 2 — Лусия: официальные трейлеры + зал
C1 = "Это Лусия — героиня GTA 6.\nЕё тело в игре меняется от того,\nкак она тренируется и ест"
for get, d in [(vid("gta6-launch.mp4", 25.6, cx=380), .6), (vid("gta6-trailer2.mp4", 64.6, cx=506), .6),
               (vid("gta6-launch.mp4", 40.2, cx=706), .5), (vid("lucia-gym.mp4", 181, cx=693), .6),
               (vid("lucia-gym.mp4", 189, cx=693), .5), (vid("lucia-gym.mp4", 329.5, cx=270), .6),
               (vid("lucia-gym.mp4", 337.5, cx=480), .5), (vid("lucia-gym.mp4", 344.5, cx=587), .6),
               (vid("gta6-trailer2.mp4", 79.6, cx=400), .5), (vid("lucia-gym.mp4", 511.5, cx=450), .9)]:
    shot(get, d, year="2026", tag="GTA VI · Лусия", cap=C1)

# 3 — 1997
G1 = "src/../covers/gta1-1997.jpg"
C2 = "В 1997-м девушку можно было выбрать.\nНо это была просто картинка:\nни голоса, ни истории"
shot(still(G1, cx=650), .8, year="1997", cap=C2)
g1 = grab("gta1-8chars.mp4", 25)
for box in [(205, 320, 350, 565), (370, 320, 515, 565), (40, 592, 185, 838), (535, 592, 680, 838)]:
    shot(lambda t, z, b=box: fill(g1, box=b, zoom=z), .55, year="1997", cap=C2)

# 4 — 2000
shot(still("covers/gta2-1999.png"), 1.4, year="2000", tag="GTA 2 · версия для Game Boy",
     cap="В 2000-м — последние героини.\nДальше — 26 лет пауза")

# 5 — 3D-эра
C3 = "Дальше девушки — только\nподружки и фон"
shot(still("covers/gta3-2001.png"), .8, year="2001", cap=C3)
for t in (6.3, 10.3, 22.3, 24.3):
    shot(vid("protagonists.mp4", t, box=(0, 60, 720, 700)), .5, year="2001–2008", cap=C3)

# 6 — 2013
C4 = "В GTA 5 — три главных героя.\nДевушек — ноль"
shot(still("covers/gta5-2013.webp", cx=470), .9, year="2013", cap=C4)
for t in (34.6, 41.0, 45.0):
    shot(vid("protagonists.mp4", t, box=(0, 60, 720, 700)), .5, year="2013", cap=C4)

# 7 — 2026
C5 = "И вот Лусия: своя история,\nсвой голос — и штанга"
shot(still("covers/gta6-2026.jpg"), .9, year="2026", cap=C5)
shot(vid("lucia-gym.mp4", 182, cx=693), .8, year="2026", cap=C5)
shot(vid("lucia-gym.mp4", 512, cx=450), 1.4, year="2026", cap=C5, z1=1.15)
print("frames", n, "sec", n / FPS)
