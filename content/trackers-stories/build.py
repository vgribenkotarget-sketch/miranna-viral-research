"""Серия сторис «Тренировки и умные часы» к посту о 5 трекерах (1080x1920), стиль Miranna.
Одна история: можно ли верить часам на тренировке. Факты — из гайда «Умные часы и кольца» (guide.pdf).
Пустые зоны внизу — под стикеры Instagram. Рендер: render.sh"""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD;--soft:#EEF3FF}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.dark{background:var(--ink);color:#fff}
.pad{position:absolute;left:84px;right:84px;top:250px}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:21px;letter-spacing:.24em;font-weight:500;color:var(--blue)}
.dark .brand{color:var(--lime)}
.brand img{width:46px;height:46px;border-radius:13px}
h1{margin-top:40px;font-weight:800;font-size:80px;line-height:1.03;letter-spacing:-.03em}
h1 em{font-style:normal;color:var(--blue)}
.dark h1 em{color:var(--lime)}
.sub{margin-top:30px;font-size:37px;line-height:1.32;font-weight:500;color:#2A2C38}
.dark .sub{color:#C9CCDA}
.sub b{font-weight:800;color:var(--ink)}
.dark .sub b{color:#fff}
.tile{position:absolute;border-radius:30px}
.dev{background:#fff;border-radius:34px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;padding:20px 14px 18px}
.dev img{max-width:88%;max-height:68%;object-fit:contain;margin:auto}
.dev span{font-size:24px;font-weight:700;color:var(--ink);text-align:center;line-height:1.15}
.row5{position:absolute;left:84px;right:84px;display:grid;grid-template-columns:repeat(5,1fr);gap:14px}
.row5 .dev{height:200px}
.card{display:flex;gap:30px;align-items:center;background:#fff;border-radius:36px;padding:28px 34px 28px 28px}
.card .ph{flex:none;width:220px;height:220px;border-radius:28px;background:var(--soft);display:grid;place-items:center}
.card .ph img{max-width:82%;max-height:82%;object-fit:contain}
.card .t{font-size:33px;line-height:1.3}
.card .t b{display:block;font-size:36px;font-weight:800;margin-bottom:8px}
.lbl{display:inline-block;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.14em;font-weight:500;background:var(--lime);color:var(--ink);padding:8px 16px;border-radius:999px;margin-bottom:12px}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · ХОЛОДНЫЙ ДУШ</span></div>'
DEV = {"apple": "Apple Watch", "galaxy": "Galaxy Watch", "oura": "кольцо Oura", "whoop": "браслет Whoop", "fitbit": "браслет Fitbit"}


def page(body, dark=False):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{'dark' if dark else ''}'>{body}</body></html>"


def row5(top):
    cells = "".join(f'<div class="dev"><img src="cut/{k}.png"><span>{v}</span></div>' for k, v in DEV.items())
    return f'<div class="row5" style="top:{top}px">{cells}</div>'


def card(k, title, text, tag=""):
    tg = f'<span class="lbl">{tag}</span>' if tag else ""
    return f'<div class="card"><div class="ph"><img src="cut/{k}.png"></div><div class="t">{tg}<b>{title}</b>{text}</div></div>'


S = {}

# 1 — крючок: экран тренировки + опрос
S[1] = page(f"""
<div class="tile" style="right:-40px;top:300px;width:150px;height:150px;background:var(--blue);transform:rotate(14deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Тренировка закончилась. <em>Часы говорят:</em></h1>
  <div style="margin-top:44px;width:600px;background:#000;border:3px solid #2C2F42;border-radius:70px;padding:44px 50px">
    <div style="font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.14em;color:#8A8EA0">АКТИВНЫЕ КАЛОРИИ</div>
    <div style="margin-top:10px;font-family:'Unbounded',sans-serif;font-weight:800;font-size:120px;color:var(--lime);letter-spacing:-.03em">650<span style="font-size:44px;color:#fff"> ккал</span></div>
  </div>
  <div class="sub" style="font-size:44px;font-weight:700;color:#fff">Можно ли этому верить?</div>
</div>
""", dark=True)

# 2 — калории
S[2] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Калории — <em>самая ненадёжная</em> цифра на запястье</h1>
  <div class="sub">По независимым исследованиям, браслет Fitbit систематически <b>завышает или занижает</b> «сожжённые калории».</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1060px">
  {card("fitbit", "Если худеете", "не планируйте еду по этой цифре: она может разойтись с реальностью в любую сторону.")}
</div>
""")

# 3 — силовые
S[3] = page(f"""
<div class="pad">
  {LOGO}
  <h1>На силовой <em>ещё сложнее</em></h1>
  <div class="sub">Штанга, гантели, интервалы — то, где ошибаются даже дорогие устройства.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:820px;display:flex;flex-direction:column;gap:22px">
  {card("oura", "Кольцо Oura", "плохо считает силовые и активный спорт. Его сильная сторона — сон.")}
  {card("whoop", "Браслет Whoop", "точность падает на силовых и интенсивных тренировках.")}
</div>
""")

# 4 — викторина
S[4] = page(f"""
<div class="tile" style="left:-50px;top:1500px;width:200px;height:200px;background:var(--blue);transform:rotate(18deg)"></div>
<div class="pad">
  {LOGO}
  <h1>Чьи часы на тренировке <em>ближе всего к медицинскому</em> оборудованию?</h1>
</div>
<div style="position:absolute;left:84px;right:84px;top:900px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
  <div class="dev" style="height:430px"><img src="cut/apple.png"><span style="font-size:32px">Apple Watch</span></div>
  <div class="dev" style="height:430px"><img src="cut/galaxy.png"><span style="font-size:32px">Galaxy Watch</span></div>
</div>
""", dark=True)

# 5 — ответ
S[5] = page(f"""
<div class="pad">
  {LOGO}
  <h1><em>Galaxy Watch</em> — но с оговоркой</h1>
  <div class="sub">По пульсу, ЭКГ и составу тела точность близка к клинике. Но исследование небольшое: <b>28 участников</b>, половина — женщины.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:1000px;display:flex;flex-direction:column;gap:22px">
  {card("galaxy", "Galaxy Watch", "точно на тренировке, но держит меньше суток.", "ОТВЕТ")}
  {card("apple", "Apple Watch", "тренировки считает хорошо, есть ЭКГ. Пульс — с разбросом до 7 ударов в минуту.")}
</div>
""")

# 6 — что выбрать для спорта
S[6] = page(f"""
<div class="pad">
  {LOGO}
  <h1>Так что надеть <em>в зал?</em></h1>
  <div class="sub">Не «лучшее в мире», а то, что подходит вашей задаче.</div>
</div>
<div style="position:absolute;left:84px;right:84px;top:820px;display:flex;flex-direction:column;gap:22px">
  {card("apple", "Тренировки и ЭКГ", "Apple Watch на iPhone или Galaxy Watch на Android")}
  {card("whoop", "Нагрузка и восстановление", "браслет Whoop — но на силовых он ошибается")}
  {card("oura", "Сон и цикл, а не зал", "кольцо Oura")}
</div>
<div style="position:absolute;left:84px;right:84px;top:1690px;font-size:26px;color:var(--sub)">Ни одно из этих устройств не медицинский прибор: они показывают тренды, а не ставят диагноз.</div>
""")

# 7 — призыв
S[7] = page(f"""
<div style="position:absolute;inset:0;background:var(--blue)"></div>
<div class="tile" style="right:-30px;top:280px;width:170px;height:170px;background:var(--lime);transform:rotate(14deg)"></div>
<div class="tile" style="right:150px;top:250px;width:66px;height:66px;background:var(--pink);transform:rotate(-10deg)"></div>
<div class="pad" style="color:#fff">
  <div class="brand" style="color:#fff"><img src="logo.png"><span>MIRANNA · ХОЛОДНЫЙ ДУШ</span></div>
  <h1 style="color:#fff">Мы разобрали <span style="color:var(--lime)">5 популярных</span> умных часов, колец и браслетов</h1>
  <div class="sub" style="color:#E6ECFF">По независимым исследованиям и отзывам тех, кто носил их больше года: что меряют точно, сколько стоят с подписками и что выбрать под вашу цель.</div>
  <div style="margin-top:34px;font-size:40px;font-weight:800">Разбор — бесплатно в нашем Telegram-сообществе «Холодный душ»</div>
</div>
{row5(1330)}
""")

for i, html in S.items():
    (HERE / f"story-{i}.html").write_text(html)
