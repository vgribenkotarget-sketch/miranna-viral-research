"""Рилс 2 Валерии: «Я тут подумала…» — заметка iPhone по референсу Dd3lgUcO9K6.
Окно с видео (IMG_8977, печатает сбоку) закреплено сверху, текст печатается с курсором и уезжает под окно,
одно автоисправление. Звук берётся из любого видео/аудио (первые TOTAL с, затухание в конце).
Запуск: python3 build.py <IMG_8977.MOV> <аудио-источник> <ffmpeg>"""
import sys, subprocess, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC, REF, FF = sys.argv[1:4]
D = pathlib.Path(__file__).parent
W, H, FPS = 1080, 1920, 30
F = lambda w, s: ImageFont.truetype(f"/root/.fonts/GolosText-{w}.ttf", s)
BG, GOLD, INK, GREY = (241, 236, 233), (214, 168, 84), (28, 28, 30), (120, 116, 112)

TITLE = "Я тут подумала…"
BODY = ("…что хотела бы сказать каждой женщине в 30 как гинеколог.\n\n"
        "Перименопауза чаще всего начинается после 40, но может начаться и в 35.\n\n"
        "Но только 14% женщин узнают её по первым симптомам. Остальные списывают всё на стресс, детей, дедлайны и работу.\n\n"
        "Мне хочется, чтобы каждая знала об этом заранее. Не чтобы бояться, а чтобы уже сейчас делать небольшие шаги: "
        "беречь мышцы, кости и суставы, сон и нервную систему. И встретить этот этап подготовленной, "
        "а не разбираться с симптомами, когда уже тяжело.\n\n"
        "Даже если пока ничего не беспокоит, приходите 29 октября, поговорим. Знать заранее значит позаботиться о себе вовремя.")
TYPO = ("дедлайны", "дедлацны")          # набирается с опечаткой, всплывает «дедлайны ×», исправляется
TOTAL, T_START, T_END = 33.5, 0.8, 29.0  # набор с T_START до T_END, дальше пауза с мигающим курсором

# ── раскладка
FT, FB, FD = F(800, 56), F(500, 40), F(500, 30)
X0, MAXW, LH = 145, 830, 54
PANEL = (20, 280, 1060, 1040)
Y_DATE, Y_TITLE, Y_BODY = 1072, 1148, 1232
VIEW_BOTTOM = 1690

dd = ImageDraw.Draw(Image.new("RGB", (10, 10)))
def layout(text):
    """Раскладка уже набранного текста: список (строка, y) и позиция курсора."""
    lines, y = [], Y_BODY
    for para in text.split("\n"):
        line = ""
        for w in para.split(" "):
            t = (line + " " + w) if line else w
            if dd.textlength(t, font=FB) <= MAXW: line = t
            else: lines.append((line, y)); y += LH; line = w
        lines.append((line, y)); y += LH
    last, ly = lines[-1]
    return lines, (X0 + dd.textlength(last, font=FB), ly)

# ── расписание набора: (время, набранный текст, подсказка автоисправления или None)
full = TITLE + "\n" + BODY
events, t = [], 0.0
i = 0
typo_at = full.index(TYPO[0])
while i < len(full):
    if i == typo_at:
        for k in range(1, len(TYPO[1]) + 1):
            t += 1; events.append((t, full[:i] + TYPO[1][:k], None))
        t += 7; events.append((t, full[:i] + TYPO[1], TYPO[0]))      # подсказка висит
        t += 5; i += len(TYPO[0]); events.append((t, full[:i], None))
        continue
    c = full[i]; i += 1
    t += {"\n": 6, ".": 4, ",": 2.2, ":": 3, "…": 4}.get(c, 1)
    events.append((t, full[:i], None))
scale = (T_END - T_START) / t
events = [(T_START + a * scale, s, h) for a, s, h in events]

def state(tt):
    s, h = "", None
    for a, ss, hh in events:
        if a > tt: break
        s, h = ss, hh
    return s, h

# ── статичные слои
def ui_top():
    im = Image.new("RGBA", (W, 260), BG + (255,)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((140, 115, 940, 210), radius=46, fill=(236, 231, 228))
    d.line([(198, 140), (176, 162), (198, 184)], fill=GOLD, width=7, joint="curve")
    d.text((240, 140), "Заметки", font=F(500, 40), fill=GOLD)
    for k in range(3): d.ellipse((842 + k * 26, 154, 856 + k * 26, 168), fill=GOLD)
    return im
def ui_bottom():
    im = Image.new("RGBA", (W, 240), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for y in range(60):
        d.line([(0, y), (W, y)], fill=BG + (int(255 * y / 60),))
    d.rectangle((0, 60, W, 240), fill=BG + (255,))
    g = GOLD; y = 150
    d.ellipse((86, y - 22, 102, y - 6), outline=g, width=4); d.ellipse((86, y + 6, 102, y + 22), outline=g, width=4)
    d.line([(114, y - 14), (146, y - 14)], fill=g, width=4); d.line([(114, y + 14), (146, y + 14)], fill=g, width=4)
    d.rounded_rectangle((376, y - 34, 404, y + 30), radius=14, outline=g, width=4); d.line([(390, y - 18), (390, y + 16)], fill=g, width=4)
    d.ellipse((655, y - 26, 707, y + 26), outline=g, width=4); d.text((668, y - 22), "A", font=F(500, 36), fill=g)
    d.rounded_rectangle((945, y - 22, 1001, y + 22), radius=8, outline=g, width=4); d.ellipse((960, y - 12, 986, y + 14), outline=g, width=4)
    return im
TOP, BOT = ui_top(), ui_bottom()
COVER = Image.new("RGBA", (W, PANEL[3] + 60), BG + (255,)); _d = ImageDraw.Draw(COVER)
for y in range(60): _d.line([(0, PANEL[3] + y), (W, PANEL[3] + y)], fill=BG + (int(255 * (1 - y / 60)),))
pw, ph = PANEL[2] - PANEL[0], PANEL[3] - PANEL[1]
mask = Image.new("L", (pw, ph), 0); ImageDraw.Draw(mask).rounded_rectangle((14, 14, pw - 14, ph - 14), radius=40, fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(9))

# ── кадры видео: портрет 1080x1920, кадр «лицо + руки на клавиатуре», 22 с, дальше по кругу
CROP = (0, 190, 1080, 190 + round(1080 * ph / pw))
vid = subprocess.Popen([FF, "-loglevel", "error", "-stream_loop", "-1", "-i", SRC, "-t", str(TOTAL),
                        "-vf", f"fps={FPS},scale=1080:1920,crop={CROP[2]-CROP[0]}:{CROP[3]-CROP[1]}:0:{CROP[1]},scale={pw}:{ph},eq=saturation=0.85",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
enc = subprocess.Popen([FF, "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                        "-i", "-", "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p", str(D / "_video.mp4")], stdin=subprocess.PIPE)
scroll = 0.0
for n in range(int(TOTAL * FPS)):
    tt = n / FPS
    raw = vid.stdout.read(pw * ph * 3)
    frame = Image.frombytes("RGB", (pw, ph), raw)
    typed, hint = state(tt)
    title = typed.split("\n", 1)[0]; body = typed.split("\n", 1)[1] if "\n" in typed else None
    lines, cur = layout(body) if body is not None else ([], (X0 + dd.textlength(title, font=FT), Y_TITLE))
    target = max(0.0, cur[1] + LH + 20 - VIEW_BOTTOM)
    scroll += (target - scroll) * 0.18                       # плавная прокрутка, как в «Заметках»
    o = -round(scroll)
    im = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(im)
    d.rounded_rectangle((145, Y_DATE + o, 440, Y_DATE + 52 + o), radius=26, fill=(232, 227, 224))
    d.text((165, Y_DATE + 9 + o), "22 октября, 19:34", font=FD, fill=GREY)
    d.text((X0, Y_TITLE + o), title, font=FT, fill=INK)
    for s, y in lines: d.text((X0, y + o), s, font=FB, fill=INK)
    ch = 46 if body is None else 44
    if hint:                                                  # автоисправление: слово подсвечено + пилюля
        wlen = dd.textlength(TYPO[1], font=FB); x1 = cur[0] - wlen
        d.rectangle((x1 - 2, cur[1] + o + 2, cur[0] + 2, cur[1] + o + 50), fill=(246, 222, 160))
        d.text((x1, cur[1] + o), TYPO[1], font=FB, fill=INK)
        pt = TYPO[0] + "  ×"; pl = dd.textlength(pt, font=F(500, 34))
        d.rounded_rectangle((x1 - 14, cur[1] + o + 60, x1 + pl + 18, cur[1] + o + 112), radius=26, fill=(250, 247, 245), outline=(200, 195, 190), width=2)
        d.text((x1 + 2, cur[1] + o + 66), pt, font=F(500, 34), fill=INK)
    typing_now = any(abs(a - tt) < 0.25 for a, _, _ in events)
    if typing_now or (tt * 1.9) % 2 < 1.1:
        d.rectangle((cur[0] + 3, cur[1] + o + 4, cur[0] + 7, cur[1] + o + ch + 2), fill=GOLD)
    im.paste(COVER, (0, 0), COVER)                              # фон над текстом + плавный край под окном
    im.paste(frame, (PANEL[0], PANEL[1]), mask)                 # окно с видео закреплено
    im.paste(TOP, (0, 0)); im.paste(BOT, (0, H - 240), BOT)
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait(); vid.wait()

# ── звук: первые TOTAL с источника, затухание 1.5 с в конце
subprocess.run([FF, "-loglevel", "error", "-y", "-i", str(D / "_video.mp4"), "-i", REF, "-filter_complex",
                f"[1:a]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,afade=t=out:st={TOTAL - 1.5}:d=1.5[aout]",
                "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
                str(D / "reel2-note.mp4")], check=True)
(D / "_video.mp4").unlink(); print("ok")
