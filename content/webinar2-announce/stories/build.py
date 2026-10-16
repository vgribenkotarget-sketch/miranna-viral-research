"""Сторис к анонсу вебинара 02 (день публикации коллаб-поста), 1080x1920.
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

S = {}
# 1 — узнавание + стикер-слайдер
S[1] = page(f"""
<div class="pad">{LOGO}
<h1>Сколько из этого <em>про вас?</em></h1>
</div>
<div class="col" style="position:absolute;left:80px;right:80px;top:640px">
 <div class="row"><i>✓</i>Сплю, но не высыпаюсь</div>
 <div class="row"><i>✓</i>Тревога без повода</div>
 <div class="row"><i>✓</i>Срываюсь на близких</div>
 <div class="row"><i>✓</i>Забываю слова посреди фразы</div>
 <div class="row"><i>✓</i>Анализы в норме, а сил нет</div>
</div>
<div class="hint" style="top:1420px">↓ отметьте на шкале</div>
""", "dark")

# 2 — квиз
S[2] = page(f"""
<div class="pad">{LOGO}
<h1>Угадаете? <em>Сколько женщин</em> сразу понимают, что это перименопауза?</h1>
<div class="sub">А не стресс, выгорание или «просто устала».</div>
</div>
<div class="hint" style="top:1500px">↓ выберите ответ</div>
""", "soft")

# 3 — ответ
S[3] = page(f"""
<div class="pad">{LOGO}
<div class="sub" style="margin-top:70px;font-size:48px;font-weight:700;color:#fff">Ответ:</div>
<div class="num" style="font-size:320px;margin-top:20px">14%</div>
<div class="sub" style="font-size:50px;line-height:1.25">Остальные <b style="color:#fff">82%</b> сначала списывают всё на стресс, выгорание или тревогу.</div>
<div class="sub" style="margin-top:40px">А многим врачи говорят: «Вы слишком молоды».</div>
</div>
""", "dark")

# 4 — это не про 50+
S[4] = page(f"""
<div class="pad">{LOGO}
<h1>Это не про <em>«после 50»</em></h1>
</div>
<div style="position:absolute;left:80px;right:80px;top:680px">
 <div class="num" style="font-size:300px;color:var(--blue)">55%</div>
 <div style="margin-top:20px;font-size:62px;font-weight:800">женщин 30–35 лет</div>
 <div class="sub">отмечают у себя менопаузоподобные симптомы: тревогу, раздражительность, проблемы со сном.</div>
 <div class="sub" style="margin-top:26px;font-weight:800;color:var(--ink)">В 36–40 лет — уже 64%.</div>
</div>
""", "soft")

# 5 — встреча с врачом + ссылка
S[5] = page(f"""
<div style="position:absolute;right:-110px;bottom:0;width:640px;height:1060px;border-radius:320px 320px 0 0;background:#fff;opacity:.12"></div>
<img src="cut-2w.png" style="position:absolute;right:-200px;bottom:0;height:1060px">
<div class="pad">{LOGO}
<h1 style="font-size:88px">Разберём это <em>с врачом-гинекологом</em></h1>
<div class="sub" style="width:560px">29 октября, 18:30 МСК<br>онлайн</div>
</div>
<div style="position:absolute;left:80px;top:1000px;width:400px">
 <div style="font-size:52px;font-weight:800;line-height:1.05">Валерия<br>Метальникова</div>
 <div style="margin-top:14px;font-size:32px;line-height:1.3;color:#E6ECFF">врач-гинеколог клиники доказательной медицины «Наше время»</div>
</div>
<div class="hint" style="top:1430px;left:80px;right:auto;width:400px;text-align:left;color:var(--lime);opacity:1;font-size:38px">↓ регистрация<br>по ссылке</div>
""", "blue")

# 6 — что разберём
S[6] = page(f"""
<div class="pad">{LOGO}
<h1>Что <em>разберём</em></h1>
</div>
<div class="col" style="position:absolute;left:80px;right:80px;top:560px">
 <div class="row"><i>1</i>Что делать уже сейчас, даже если ничего не беспокоит</div>
 <div class="row"><i>2</i>Что стоит за изменениями цикла, сна, настроения</div>
 <div class="row"><i>3</i>Какие анализы правда нужны</div>
 <div class="row"><i>4</i>МГТ без мифов: «рак?», «тромбозы?»</div>
 <div class="row"><i>5</i>Как подготовиться к приёму</div>
</div>
""", "soft")

# 7 — с чем уйдёте + ссылка
S[7] = page(f"""
<div class="pad">{LOGO}
<h1>С чем <em>уйдёте</em></h1>
</div>
<div class="col" style="position:absolute;left:80px;right:80px;top:560px">
 <div class="row"><i>→</i>Шаг для здоровья на эту неделю</div>
 <div class="row"><i>→</i>Список вопросов для врача</div>
 <div class="row"><i>→</i>Дневник цикла и симптомов</div>
 <div class="row"><i>→</i>Ответы врача в прямом эфире</div>
</div>
<div class="sub" style="position:absolute;left:80px;right:80px;top:1260px;font-weight:700;color:#fff">29 октября, 18:30 МСК · онлайн · запись всем участницам</div>
<div class="hint" style="top:1450px;color:#fff;opacity:1">↓ регистрация по ссылке</div>
""", "blue")

# 8 — вопрос врачу
S[8] = page(f"""
<div class="pad">{LOGO}
<h1>Какой вопрос <em>задали бы врачу?</em></h1>
<div class="sub">Про цикл, сон, анализы, МГТ — пишите. Самые частые Валерия разберёт на встрече.</div>
</div>
<div class="hint" style="top:1300px;color:#fff;opacity:1">↓ ваш вопрос</div>
""", "dark")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
