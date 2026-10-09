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

# 1 — крючок + опрос
S[1] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">трекеры · честно</span>
  <h1>Носите трекер, но <em>не уверены,</em> можно ли ему верить?</h1>
  <div class="sub">Сон, стресс, цикл, калории — какие цифры правда что-то значат, а какие нет.</div>
</div>
<div class="tiles" style="left:84px;top:1080px">
  <img src="{img('apple')}"><img src="{img('oura')}"><img src="{img('whoop')}"><img src="{img('galaxy')}"><img src="{img('fitbit')}">
</div>
""")

# 2 — сон и стресс расходятся с самочувствием
S[2] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">знакомо?</span>
  <h1>Кольцо пишет: <em>«стресс высокий».</em> А вы спокойны</h1>
  <div class="sub">Это одна из самых частых жалоб тех, кто носит Oura больше года: оценка стресса <b>часто расходится</b> с тем, что чувствуешь.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1150px" class="card">
  В разборе — <b>что каждое устройство меряет точно, а где ошибается</b>. По независимым исследованиям, а не по рекламе.
</div>
""")

# 3 — цикл, викторина
S[3] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">тест на 5 секунд</span>
  <h1>Сколько из 5 трекеров <em>видят ваш цикл</em> по данным тела?</h1>
  <div class="sub">А не по датам, которые вы ввели в календарь сами.</div>
</div>
<div class="tiles" style="left:84px;top:1060px">
  <img src="{img('apple')}"><img src="{img('oura')}"><img src="{img('whoop')}"><img src="{img('galaxy')}"><img src="{img('fitbit')}">
</div>
""")

# 4 — подписки
S[4] = page(f"""
<div class="slab" style="height:900px"></div>
<div class="pad">
  <span class="k">о чём молчит ценник</span>
  <h1>Купили браслет — <em>а платить</em> только начинаете</h1>
</div>
<div style="position:absolute;left:84px;right:84px;top:860px">
  <div class="row"><img src="{img('whoop')}"><div><b>Whoop</b> — браслет $0, но подписка $200–360 в год</div></div>
  <div class="row"><img src="{img('oura')}"><div><b>Oura</b> — кольцо $349–499 и подписка $6 в месяц, без неё — только основные показатели</div></div>
  <div class="row"><img src="{img('fitbit')}"><div><b>Fitbit</b> — часть функций за $10 в месяц</div></div>
  <div class="hint" style="margin-top:22px">Цены ориентировочные, 2026. В России подписки Oura и Whoop оплачиваются только зарубежной картой.</div>
</div>
""")

# 5 — силовые и калории
S[5] = page(f"""
<div class="slab"></div>
<div class="pad">
  <span class="k">для тех, кто в зале</span>
  <h1>Час силовой, а трекер <em>почти не заметил</em></h1>
  <div class="sub"><b>Oura</b> плохо считает силовые и активный спорт, <b>Whoop</b> ошибается на интенсивных тренировках. А «сожжённые калории» у <b>Fitbit</b> систематически врут — не опирайтесь на них, если худеете.</div>
</div>
<div class="tiles" style="left:84px;top:1170px">
  <img src="{img('oura')}"><img src="{img('whoop')}"><img src="{img('fitbit')}">
</div>
""")

# 6 — купила и бросила → выбор под цель
S[6] = page(f"""
<div class="slab" style="height:820px"></div>
<div class="pad">
  <span class="k">купила и бросила</span>
  <h1>Через год трекер <em>лежит в ящике?</em></h1>
  <div class="sub">Обычно не потому, что он плохой, а потому, что выбран не под вашу задачу.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:900px">
  <div class="row"><img src="{img('oura')}"><div><b>Цикл, сон, восстановление</b> — Oura Ring</div></div>
  <div class="row"><img src="{img('apple')}"><div><b>Спорт и восстановление</b> — Whoop или Apple Watch</div></div>
  <div class="row"><img src="{img('galaxy')}"><div><b>Всё в одном</b> — Apple Watch на iPhone, Galaxy Watch на Android</div></div>
  <div class="row"><img src="{img('fitbit')}"><div><b>Минимальный бюджет</b> — Fitbit, но без веры в калории</div></div>
</div>
""")

# 7 — призыв
S[7] = page(f"""
<div style="position:absolute;inset:0;background:#7A9BFF"></div>
<div style="position:absolute;left:-80px;top:1180px;width:1300px;height:900px;background:var(--blue);border-radius:120px;transform:rotate(-8deg)"></div>
<div class="pad" style="color:#fff">
  <h1 style="font-size:76px">Полный разбор — <span style="color:var(--lime)">бесплатно</span> в «Холодном душе»</h1>
  <div style="margin-top:40px;font-size:36px;line-height:1.5;font-weight:500">
    ● сравнительная таблица всех пяти<br>
    ● что каждое меряет точно, а где ошибается<br>
    ● цены с учётом подписок<br>
    ● какой трекер под какую цель<br>
    ● ссылки на все исследования
  </div>
</div>
<div style="position:absolute;left:84px;top:1260px;color:#fff;font-size:34px;font-weight:600">Ссылка — по кнопке ниже 👇</div>
""")

for i, html in S.items():
    (HERE / f"story-{i}.html").write_text(html)
