"""Сторис к посту «Мы сравнили 5 трекеров» (1080x1920). Боли — из отзывов пользовательниц,
ответы — из гайда «Умные часы и кольца» (guide.pdf). Пустые места внизу — под стикеры Instagram.
Рендер: render.sh"""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#1A1B22;--sub:#55576A;--blue:#3D6AE8;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F8F7F5}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.slab{position:absolute;left:0;top:0;width:1080px;height:1060px;background:var(--pale);clip-path:polygon(0 0,88% 0,94% 78%,0 100%);border-radius:0 0 60px 0}
.pad{position:absolute;left:84px;right:84px;top:250px}
.k{display:inline-block;font-weight:600;font-size:32px;color:var(--blue);background:#fff;border-radius:999px;padding:12px 26px}
h1{margin-top:34px;font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-.03em}
h1 em{font-style:normal;color:var(--blue)}
.sub{margin-top:34px;font-size:40px;line-height:1.3;font-weight:500;color:#2C2E3A}
.sub b{font-weight:800}
.tiles{position:absolute;display:flex;gap:22px}
.tiles img{width:150px;height:150px;border-radius:30px;display:block}
.card{background:#fff;border-radius:36px;padding:38px 42px;font-size:36px;line-height:1.32;box-shadow:0 18px 40px rgba(26,27,34,.06)}
.card b{font-weight:800}
.row{display:flex;align-items:center;gap:28px;background:#fff;border-radius:32px;padding:20px 30px 20px 20px;margin-top:20px}
.row img{width:120px;height:120px;border-radius:24px;flex:none}
.row div{font-size:31px;line-height:1.28}
.row b{font-weight:800}
.hint{font-size:28px;color:var(--sub);font-weight:500}
"""


def page(body, extra=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}{extra}</style></head><body>{body}</body></html>"


def img(k):
    return f"img/{k}.png"


S = {}
ALL = "".join(f'<img src="{img(k)}">' for k in ("apple", "oura", "whoop", "galaxy", "fitbit"))

ALL_W = ALL.replace("<img ", "<img style='outline:4px solid #fff;outline-offset:-2px' ")

# Одна боль — «трекер правда видит мой цикл?» — и история в 7 сторис.

# 1 — крючок + опрос
S[1] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">вопрос дня</span>
  <h1>Трекер показывает <em>фазу вашего цикла.</em></h1>
  <div class="sub" style="font-size:52px;font-weight:700;margin-top:40px">А откуда он её знает?</div>
</div>
<div class="tiles" style="left:84px;top:1080px">{ALL}</div>
""")

# 2 — разгадка
S[2] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">ответ</span>
  <h1>Чаще всего — <em>из ваших же дат</em></h1>
  <div class="sub">Apple Watch, Galaxy Watch и Fitbit измеряют температуру и ведут календарь. Но фазу цикла они определяют <b>по датам, которые вы вводите сами</b>, а не по данным тела.</div>
</div>
<div class="tiles" style="left:84px;top:1180px"><img src="{img('apple')}"><img src="{img('galaxy')}"><img src="{img('fitbit')}"></div>
""")

# 3 — почему это важно
S[3] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">почему это важно</span>
  <h1>Тело живёт <em>не по календарю</em></h1>
  <div class="sub">Стресс, перелёт, болезнь, перемены после 40 — цикл сдвигается. Прогноз по прошлым датам этого не увидит и спокойно покажет «фазу», которая уже не совпадает с реальностью.</div>
</div>
""")

# 4 — викторина
S[4] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">угадаете?</span>
  <h1>Только один из пяти <em>видит цикл по телу.</em> Какой?</h1>
</div>
<div class="tiles" style="left:84px;top:1010px">{ALL}</div>
""")

# 5 — ответ
S[5] = page(f"""
<div class="slab" style="height:1000px"></div>
<div class="pad">
  <span class="k">правильный ответ</span>
  <h1><em>Oura Ring</em></h1>
  <div class="sub">Единственное из пяти устройств, у которого научно подтверждено: оно видит фазы цикла <b>по температуре кожи и ночному пульсу</b>.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1080px">
  <div class="row"><img src="{img('oura')}"><div>Oura — фазы цикла по данным тела</div></div>
  <div class="row"><img src="{img('whoop')}"><div>Whoop сам предупреждает: данные по циклу — <b>не для контрацепции и не для планирования беременности</b></div></div>
</div>
""")

# 6 — поворот: цикл — лишь один вопрос
S[6] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">но это не всё</span>
  <h1>Лучший для цикла — <em>не значит лучший</em> во всём</h1>
  <div class="sub">Тот же Oura плохо считает силовые, и у него обязательная подписка. Каждый трекер силён в своём — выбирать стоит под свою задачу.</div>
</div>
<div class="tiles" style="left:84px;top:1180px">{ALL}</div>
""")

# 7 — призыв
S[7] = page(f"""
<div style="position:absolute;inset:0;background:#7A9BFF"></div>
<div style="position:absolute;left:-80px;top:1180px;width:1300px;height:900px;background:var(--blue);border-radius:120px;transform:rotate(-8deg)"></div>
<div class="pad" style="color:#fff">
  <h1 style="font-size:74px">Мы разобрали <span style="color:var(--lime)">5 популярных трекеров</span></h1>
  <div style="margin-top:34px;font-size:38px;line-height:1.35;font-weight:500">По независимым исследованиям и отзывам тех, кто носил их больше года: что меряют точно, сколько стоят с подписками и какой выбрать под вашу цель.</div>
  <div style="margin-top:40px;font-size:40px;font-weight:800">Разбор — бесплатно в нашем Telegram-сообществе «Холодный душ»</div>
</div>
<div class="tiles" style="left:84px;top:1290px">{ALL_W}</div>
""")

for i, html in S.items():
    (HERE / f"story-{i}.html").write_text(html)
