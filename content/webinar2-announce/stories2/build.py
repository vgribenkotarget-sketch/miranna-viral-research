"""Сторис-игра «Правда или миф» к вебинару 02, 1080x1920.
Безопасные зоны: верх 250px и низ 340px не заняты важным текстом. Пустые места — под стикеры."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--blue:#3D6AE8;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.dark{background:var(--ink);color:#fff} body.blue{background:var(--blue);color:#fff}
body.soft{background:linear-gradient(170deg,#F7F6F3 0%,#ECEAF9 50%,#DCE3FB 100%)}
.pad{position:absolute;left:80px;right:80px;top:230px}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.2em;color:var(--blue)}
.dark .brand,.blue .brand{color:#fff}
.brand img{width:54px;height:54px;border-radius:14px}
h1{margin-top:50px;font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-.035em}
h1 em{font-style:normal;color:var(--blue)} .dark h1 em,.blue h1 em{color:var(--lime)}
.sub{margin-top:34px;font-size:44px;line-height:1.3;font-weight:500;color:#2A2C38}
.dark .sub{color:#C9CCDA} .blue .sub{color:#E6ECFF}
.sub b{font-weight:800;color:inherit}
.hint{position:absolute;left:80px;right:80px;font-size:34px;font-weight:600;opacity:.75;text-align:center}
.row{display:flex;gap:26px;align-items:center;background:#fff;color:var(--ink);border-radius:32px;padding:30px 34px;font-size:42px;font-weight:600;line-height:1.2}
.row i{flex:none;width:60px;height:60px;border-radius:18px;background:var(--lime);display:grid;place-items:center;font-style:normal;font-family:'Unbounded',sans-serif;font-weight:800;font-size:28px}
.col{display:flex;flex-direction:column;gap:20px}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.05em;line-height:.9;color:var(--lime)}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>'
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"


CSS2 = """
.pill{display:inline-block;margin-top:56px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.14em;text-transform:uppercase;padding:14px 26px;border-radius:999px;background:var(--lime);color:var(--ink);font-weight:700}
.n{font-family:'Unbounded',sans-serif;font-weight:800;font-size:40px;opacity:.55;margin-top:40px}
.st{margin-top:24px;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.035em}
.ans{display:grid;grid-template-columns:170px 1fr;gap:22px;align-items:start;background:#fff;color:var(--ink);border-radius:30px;padding:24px 28px}
.ans b{font-family:'Unbounded',sans-serif;font-size:26px;font-weight:800;border-radius:16px;padding:10px 0;text-align:center}
.ans b.m{background:var(--pink)} .ans b.p{background:var(--lime)}
.ans p{font-size:33px;line-height:1.28}
.ans p i{font-style:normal;font-weight:800}
"""
def pg(b, cls=""):
    return page(b, cls).replace("</style>", CSS2 + "</style>", 1)

S = {}
S[1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">игра</span>
<h1 style="font-size:110px">Правда или <em>миф?</em></h1>
<div class="sub" style="font-size:48px">5 утверждений о перименопаузе. Отвечайте в каждой сторис — в конце покажем, сколько вы угадали.</div>
</div>
<div class="hint" style="top:1380px;color:#fff;opacity:1;font-size:40px">Листайте →</div>
""", "dark")

ST = [
 ("Перименопауза начинается после 50", "soft"),
 ("Пока цикл регулярный, перименопаузы нет", "blue"),
 ("Есть анализ, который точно покажет перименопаузу", "soft"),
 ("Гормональная терапия подходит всем после 45", "blue"),
 ("Силовые тренировки в 30+ помогают сохранить кости и мышцы к менопаузе", "soft"),
]
for i, (t, cls) in enumerate(ST, 1):
    S[i + 1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">правда или миф?</span>
<div class="n">{i}/5</div>
<div class="st">{t}</div>
</div>
<div class="hint" style="top:1420px;{'color:#fff;opacity:1' if cls=='blue' else ''}">↓ ваш ответ</div>
""", cls)

S[7] = pg(f"""
<div class="pad">{LOGO}
<h1 style="margin-top:44px">Ответы</h1>
</div>
<div class="col" style="position:absolute;left:70px;right:70px;top:470px;gap:18px">
 <div class="ans"><b class="m">МИФ</b><p><i>После 50?</i> Чаще всего начинается после 40, а может и в 35</p></div>
 <div class="ans"><b class="m">МИФ</b><p><i>Цикл регулярный?</i> Первыми часто меняются сон, настроение и энергия</p></div>
 <div class="ans"><b class="m">МИФ</b><p><i>Один анализ?</i> Гормоны колеблются, врач оценивает картину целиком</p></div>
 <div class="ans"><b class="m">МИФ</b><p><i>Всем после 45?</i> Решение индивидуальное: есть показания и противопоказания</p></div>
 <div class="ans"><b class="p">ПРАВДА</b><p><i>Силовые в 30+?</i> Да, это вклад в кости и мышцы на годы вперёд</p></div>
</div>
""", "dark")

S[8] = pg(f"""
<div class="pad">{LOGO}
<h1>Сколько <em>угадали?</em></h1>
<div class="sub">Даже если все пять — в перименопаузе много нюансов, о которых редко говорят на приёме.</div>
</div>
<div class="hint" style="top:1150px">↓ отметьте на шкале</div>
""", "soft")

S[9] = pg(f"""
<div style="position:absolute;right:-110px;bottom:0;width:640px;height:1060px;border-radius:320px 320px 0 0;background:#fff;opacity:.12"></div>
<img src="cut-2w.png" style="position:absolute;right:-200px;bottom:0;height:1060px">
<div class="pad">{LOGO}
<h1 style="font-size:84px">Разберём всё это <em>с врачом-гинекологом</em></h1>
<div class="sub" style="width:600px">29 октября, 18:30 МСК, онлайн</div>
</div>
<div style="position:absolute;left:80px;top:860px;width:400px">
 <div style="font-size:52px;font-weight:800;line-height:1.05">Валерия<br>Метальникова</div>
 <div style="margin-top:14px;font-size:30px;line-height:1.3;color:#E6ECFF">что делать заранее, какие анализы нужны, когда обсуждать МГТ</div>
</div>
<div class="hint" style="top:1340px;left:80px;right:auto;width:400px;text-align:left;color:var(--lime);opacity:1;font-size:38px">↓ регистрация<br>по ссылке</div>
""", "blue")

S[10] = pg(f"""
<div class="pad">{LOGO}
<h1>Какой миф о перименопаузе <em>слышали вы?</em></h1>
<div class="sub">Пишите — самые частые разберём на встрече.</div>
</div>
<div class="hint" style="top:1250px;color:#fff;opacity:1">↓ ваш ответ</div>
""", "dark")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
