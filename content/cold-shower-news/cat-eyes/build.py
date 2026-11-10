"""Сторис-новость (отвлечённая тема): «После операции на мозге он видит глаза своей кошки на лицах людей».
Стиль «кабинет окулиста»: таблица для проверки зрения, крупные буквы, нарисованное лицо с кошачьими глазами.
Источник: Duchaine B., Mello Guarini A., Nosker J. «Forty years after poodle-face palinopsia: Human-to-cat and cat-to-human
facial feature transfer». Cortex, 2026, DOI 10.1016/j.cortex.2026.10.003; пересказ Medical Xpress (Dartmouth), 09.11.2026.
Один пациент: Карл, 28 лет, два года назад удалили часть правой височной доли. Утром первой часто видит кошку Луну
(серая полосатая); в некоторые дни после этого на лицах людей видит её миндалевидные глаза, большие зрачки и полоски —
весь день. Если первым видит человека — человеческие глаза появляются и у кошки. Состояние — прозопометаморфопсия (ПМО).
1986, Cortex: женщина после инсульта увидела пуделя у пассажира на коленях — и потом его морду у всех в автобусе.
Лаборатории Дюшейна написали больше 250 человек с искажениями лиц."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, RED, CREAM, AMBER = "#15161B", "#E23B2E", "#FBF8F1", "#F2B632"
CSS = f"""*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px}}
body{{font-family:'Golos Text',sans-serif;color:{INK};background:{CREAM};position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}}
.chart{{position:absolute;left:0;right:0;text-align:center;font-family:'Unbounded';font-weight:800;color:rgba(21,22,27,.07);line-height:1.15}}
.wrap{{position:absolute;left:80px;right:80px;top:250px}}
.lab{{font-family:'JetBrains Mono',monospace;font-size:28px;letter-spacing:.14em;text-transform:uppercase;color:{RED}}}
.h{{font-family:'Unbounded';font-weight:700;letter-spacing:-.03em;line-height:1.05}}
.t{{font-size:44px;line-height:1.35;font-weight:600}}
.s{{font-size:38px;line-height:1.4;font-weight:500;color:#3B3D46}}
.emo{{font-family:'Noto Color Emoji'}}
.hand{{font-family:'Caveat',cursive;font-weight:600;line-height:1;color:{RED}}}
.card{{background:#fff;border-radius:36px;padding:40px 44px;box-shadow:0 16px 40px rgba(0,0,0,.07)}}
.logo{{position:absolute;right:80px;top:120px;width:64px;height:64px;border-radius:16px}}
.src{{position:absolute;left:80px;right:80px;bottom:80px;font-family:'JetBrains Mono',monospace;font-size:22px;color:#8F8A80}}
"""
LOGO = '<img class="logo" src="logo.png">'
SRC = '<div class="src">Cortex, 2026 · Dartmouth College · один описанный случай</div>'
CHART = "".join(f'<div style="font-size:{s}px">{t}</div>' for s, t in
                [(260, "Ш Б"), (190, "М Н К"), (140, "Ы М Б Ш"), (100, "Б Ы Н К М"), (74, "И Н Ш М К Ы"), (56, "Н К И Б М Ш Ы")])


def cat_eye(cx, cy, look=0):
    return (f'<g transform="translate({cx},{cy})"><path d="M-95 0 Q0 -78 95 0 Q0 78 -95 0Z" fill="{AMBER}" stroke="{INK}" stroke-width="8"/>'
            f'<ellipse cx="{look}" cy="0" rx="17" ry="52" fill="{INK}"/><circle cx="{look - 22}" cy="-20" r="9" fill="#fff"/></g>')


def face(scale=1.0):
    stripes = "".join(f'<path d="M{x} 70 q{d} 40 0 85" stroke="#8C8C8C" stroke-width="16" fill="none" stroke-linecap="round"/>'
                      for x, d in [(250, -14), (300, 0), (350, 14)])
    return f"""<svg width="{600 * scale}" height="{700 * scale}" viewBox="0 0 600 700">
 <path d="M300 30 C470 30 540 170 540 330 C540 520 430 670 300 670 C170 670 60 520 60 330 C60 170 130 30 300 30Z" fill="#F6D9C4" stroke="{INK}" stroke-width="9"/>
 <path d="M70 300 C60 120 180 20 300 22 C420 20 545 120 530 300 C500 180 430 120 300 120 C170 120 100 180 70 300Z" fill="#6B4A36"/>
 {stripes}
 {cat_eye(195, 330, 6)}{cat_eye(405, 330, 6)}
 <path d="M300 370 L285 455 Q300 468 318 455" fill="none" stroke="{INK}" stroke-width="8" stroke-linecap="round"/>
 <path d="M235 540 Q300 585 365 540" fill="none" stroke="{INK}" stroke-width="9" stroke-linecap="round"/>
</svg>"""


def page(body, chart=True):
    bg = f'<div class="chart" style="top:180px">{CHART}</div>' if chart else ""
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body>{bg}{body}{LOGO}</body></html>"


S = {}
S[1] = page(f"""<div style="position:absolute;left:0;right:0;bottom:0;height:1180px;background:url(face-cat.png) center 30%/cover"></div>
<div style="position:absolute;left:0;right:0;top:700px;height:260px;background:linear-gradient({CREAM},rgba(251,248,241,0))"></div>
<div class="wrap" style="top:200px">
 <div class="lab">Реальный случай · ноябрь 2026</div>
 <div class="h" style="font-size:80px;margin-top:22px">После операции на мозге он видит <span style="color:{RED}">глаза своей кошки</span> на лицах людей</div>
</div>
<div style="position:absolute;right:60px;bottom:260px;background:rgba(21,22,27,.65);color:#fff;font-family:'JetBrains Mono',monospace;font-size:22px;padding:8px 16px;border-radius:10px">иллюстрация</div>
<div class="hand" style="position:absolute;left:80px;bottom:150px;font-size:72px;color:#fff;text-shadow:0 2px 12px rgba(0,0,0,.6);transform:rotate(-4deg)">как это? →</div>""", chart=False)

S[2] = page(f"""<div class="wrap">
 <div class="lab">Как это выглядит</div>
 <div class="h" style="font-size:72px;margin-top:22px">Утром он первой видит кошку Луну <span class="emo">🐈</span></div>
 <div class="card" style="margin-top:56px"><div class="t">И в некоторые дни после этого у всех людей, которых он встречает, — её миндалевидные глаза, огромные зрачки и полоски.</div><div class="s" style="margin-top:18px">До конца дня.</div></div>
 <div class="card" style="margin-top:30px"><div class="t">А если первым увидит человека — человеческие глаза появляются у кошки.</div></div>
 <div class="hand" style="font-size:70px;margin-top:56px;transform:rotate(-3deg)">но почему? →</div>
</div>{SRC}""")

S[3] = page(f"""<div class="wrap">
 <div class="lab">Что происходит</div>
 <div class="h" style="font-size:76px;margin-top:22px">Мозг собирает лица из деталей</div>
 <div class="t" style="margin-top:44px">Случай Карла показывает: отдельные детали лица мозг может достать из памяти и «приклеить» к тому, что вы видите сейчас.</div>
 <div class="card" style="margin-top:50px"><div class="lab" style="color:#8F8A80">Он не один</div><div class="t" style="margin-top:14px">В 1986 году женщина увидела пуделя на коленях у пассажира — а потом его морду у всех в автобусе <span class="emo">🐩</span></div><div class="s" style="margin-top:18px">Учёным, которые изучают такие искажения лиц, написали больше 250 человек.</div></div>
</div>{SRC}""")

S[4] = page(f"""<div class="wrap" style="top:300px">
 <div class="lab">Представьте</div>
 <div class="h" style="font-size:94px;margin-top:22px">Чьи глаза вы бы видели у всех весь день?</div>
 <div style="margin-top:60px;font-size:150px" class="emo">👀</div>
</div>""")

for n, h in S.items():
    (HERE / f"story-{n}.html").write_text(h)
