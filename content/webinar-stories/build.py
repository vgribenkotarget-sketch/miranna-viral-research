"""Сторис Miranna к вебинару 8 октября (сегодняшний прогрев), 1080x1920. Рендер: render.sh.
Верх ~250px и низ ~280px не заняты текстом: там интерфейс Instagram. Пустые зоны — под стикеры."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased;background:linear-gradient(165deg,#E4EBFD 0%,#EEF1FB 45%,#F7F6F3 100%)}
.pad{position:absolute;left:84px;right:84px;top:250px;bottom:280px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.24em;font-weight:500;color:var(--blue)}
.brand img{width:48px;height:48px;border-radius:13px}
.chip{align-self:flex-start;display:inline-flex;align-items:center;gap:12px;border-radius:999px;font-weight:600;font-size:28px;padding:14px 28px;background:var(--blue);color:#fff}
.chip i{width:13px;height:13px;border-radius:50%;background:var(--lime);display:block}
h1{font-weight:800;letter-spacing:-.035em;line-height:1}
h1 em{font-style:normal;color:var(--blue)}
.sub{font-size:38px;line-height:1.32;font-weight:500;color:#2A2C38}
.tile{position:absolute;border-radius:28px}
"""

def page(css, body):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body>{body}</body></html>"""

BRAND = '<div class="brand"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>'

# 1 — «Уже завтра» + место под обратный отсчёт и ссылку
S1 = page("""
.cap{position:absolute;right:-60px;top:620px;width:520px;height:760px;border-radius:260px;overflow:hidden;background:#5a1418;box-shadow:0 30px 80px rgba(20,21,28,.18)}
.cap img{position:absolute;left:-210px;top:-10px;height:840px}
h1{margin-top:34px;font-size:120px}
.sub{margin-top:30px;width:470px}
.who{position:absolute;left:84px;top:1130px;width:430px}
.who b{display:block;font-size:40px;font-weight:800;letter-spacing:-.015em}
.who span{display:block;margin-top:10px;font-size:25px;line-height:1.35;color:var(--sub)}
""", f"""
<div class="tile" style="right:420px;top:1330px;width:84px;height:84px;background:var(--lime);transform:rotate(12deg)"></div>
<div class="tile" style="right:70px;top:560px;width:54px;height:54px;border-radius:18px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="cap"><img src="sokolova-src.png"></div>
<div class="pad">
{BRAND}
<span class="chip" style="margin-top:56px"><i></i>Завтра · 18:00 МСК</span>
<h1>Уже<br><em>завтра</em></h1>
<div class="sub">Спокойный разговор с врачом о том, почему вес встал после 30</div>
</div>
<div class="who"><b>Евгения Соколова</b><span>врач-эндокринолог, главный врач «Клиники Фомина»</span></div>
""")

# 2 — опрос
S2 = page("""
h1{margin-top:80px;font-size:92px}
.sub{margin-top:40px}
.soft{margin-top:44px;background:#fff;border-radius:30px;padding:34px 38px;font-size:32px;line-height:1.4;box-shadow:0 10px 30px rgba(61,106,232,.10)}
.soft b{color:var(--blue-d)}
""", f"""
<div class="tile" style="right:-30px;top:330px;width:150px;height:150px;background:var(--blue);transform:rotate(14deg)"></div>
<div class="tile" style="right:140px;top:300px;width:60px;height:60px;border-radius:18px;background:var(--lime);transform:rotate(-8deg)"></div>
<div class="pad">
{BRAND}
<h1>Стараетесь,<br>а вес <em>стоит<br>на месте?</em></h1>
<div class="soft">С вами всё в порядке. Это <b>не про силу воли</b>: у плато бывают понятные причины, о которых просто мало кто рассказывает.</div>
</div>
""")

# 3 — вопрос врачу
S3 = page("""
body{background:var(--blue);color:#fff}
.brand{color:#fff}
h1{margin-top:80px;font-size:90px}
h1 em{color:var(--lime)}
.sub{margin-top:36px;color:#E6ECFF}
.ph{position:absolute;right:84px;top:250px;width:150px;height:150px;border-radius:50%;overflow:hidden;border:6px solid var(--lime)}
.ph img{position:absolute;left:-46px;top:-6px;height:220px}
""", f"""
<div class="tile" style="left:-50px;bottom:520px;width:200px;height:200px;background:rgba(255,255,255,.08);transform:rotate(18deg)"></div>
<div class="ph"><img src="sokolova-src.png"></div>
<div class="pad">
{BRAND}
<h1>Есть вопрос <em>к врачу</em> про вес?</h1>
<div class="sub">Напишите его здесь. Евгения Соколова ответит на эфире — вашего имени мы не покажем, только сам вопрос.</div>
</div>
""")

# 4 — программа + место под ссылку
S4 = page("""
h1{margin-top:60px;font-size:84px}
.list{margin-top:44px;display:flex;flex-direction:column;gap:18px}
.it{display:flex;gap:22px;align-items:flex-start;background:#fff;border-radius:28px;padding:28px 30px;box-shadow:0 10px 30px rgba(61,106,232,.08)}
.it .n{flex:none;width:52px;height:52px;border-radius:16px;background:var(--lime);display:grid;place-items:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:24px}
.it span{font-size:31px;line-height:1.3;font-weight:500}
.meta{margin-top:36px;display:flex;gap:14px;flex-wrap:wrap}
.meta span{background:var(--blue);color:#fff;font-weight:700;font-size:28px;padding:14px 26px;border-radius:999px}
""", f"""
<div class="tile" style="right:-40px;top:330px;width:130px;height:130px;background:var(--pink);transform:rotate(12deg)"></div>
<div class="pad">
{BRAND}
<h1>Что разберём<br><em>завтра</em></h1>
<div class="list">
<div class="it"><div class="n">1</div><span>Что кроме калорий удерживает вес</span></div>
<div class="it"><div class="n">2</div><span>С чего начинает врач, когда вес встал</span></div>
<div class="it"><div class="n">3</div><span>Силовые после 30: сколько и как начать</span></div>
<div class="it"><div class="n">4</div><span>Два реальных случая из практики</span></div>
</div>
<div class="meta"><span>Zoom · 45 минут</span><span>850 ₽</span></div>
</div>
""")

for i, html in enumerate([S1, S2, S3, S4], 1):
    (HERE / f"story-{i}.html").write_text(html)
