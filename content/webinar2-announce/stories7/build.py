"""Сторис «Осталось 3 дня» к вебинару 02 (дожим, 26.10), статичные 1080x1920, система stories5.
Структура: отсчёт → мем-узнавание → «для вас, если» → с чем уйдёте → врач → возражения → финальный призыв."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
INK, BLUE, LIME, PINK, W, PALE = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#fff", "#D6E2FC"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--blue:#3D6AE8;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD;--cream:#F4EEE4}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.dark{background:var(--ink);color:#fff} body.blue{background:var(--blue);color:#fff}
body.cream{background:var(--cream)} body.pinkbg{background:#FBE3F8} body.lime{background:var(--lime)}
body.soft{background:linear-gradient(170deg,#F7F6F3 0%,#ECEAF9 50%,#DCE3FB 100%)}
.abs{position:absolute}
.brand{position:absolute;left:80px;top:230px;display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.2em;color:var(--blue)}
.dark .brand,.blue .brand{color:#fff}
.brand img{width:54px;height:54px;border-radius:14px}
h1{font-weight:800;font-size:92px;line-height:1.0;letter-spacing:-.035em}
.hand{font-family:'Caveat',cursive;font-weight:600}
.serif{font-family:'Lora',serif;font-style:italic;font-weight:500}
.sub{font-size:44px;line-height:1.3;font-weight:500}
.sticker{filter:drop-shadow(7px 0 0 #fff) drop-shadow(-7px 0 0 #fff) drop-shadow(0 7px 0 #fff) drop-shadow(0 -7px 0 #fff) drop-shadow(0 18px 26px rgba(20,21,28,.28))}
.tape{position:absolute;width:190px;height:54px;background:rgba(255,250,225,.72);box-shadow:0 2px 6px rgba(0,0,0,.08)}
.chip{display:inline-flex;align-items:center;gap:14px;padding:16px 28px;border-radius:999px;font-weight:700;font-size:34px}
.pl{position:absolute;padding:26px 34px;border-radius:30px;font-weight:800;font-size:40px;line-height:1.12;box-shadow:0 14px 30px rgba(0,0,0,.28);white-space:nowrap}
.card{background:#fff;border-radius:34px;padding:34px 36px;box-shadow:0 16px 36px rgba(61,106,232,.14)}
.mark{background:linear-gradient(transparent 58%,var(--lime) 58%,var(--lime) 92%,transparent 92%);padding:0 6px}
@keyframes wob{0%,100%{transform:rotate(-7deg) scale(1)}50%{transform:rotate(5deg) scale(1.06)}}
@keyframes pop{0%{opacity:0;transform:var(--r) scale(.3)}70%{opacity:1;transform:var(--r) scale(1.08)}100%{opacity:1;transform:var(--r) scale(1)}}
@keyframes fall{0%{transform:translateY(-120px) rotate(0)}100%{transform:translateY(900px) rotate(540deg)}}
@keyframes draw{from{stroke-dashoffset:var(--len)}to{stroke-dashoffset:0}}
@keyframes blink{0%,100%{opacity:1}50%{opacity:.35}}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>'
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"

# ── рисованные элементы
def circle(w, h, color, sw=9, cls="", style=""):
    return (f'<svg class="abs {cls}" style="{style}" width="{w}" height="{h}" viewBox="0 0 200 100" preserveAspectRatio="none" fill="none">'
            f'<path d="M108 8C58 2 10 18 8 50s52 44 104 42 84-20 82-46S150 6 92 12" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')
def squiggle(w, color, style=""):
    return (f'<svg class="abs" style="{style}" width="{w}" height="40" viewBox="0 0 300 40" preserveAspectRatio="none" fill="none">'
            f'<path d="M4 26C40 6 60 36 96 18s58 14 92-4 62 16 108-2" stroke="{color}" stroke-width="9" stroke-linecap="round" vector-effect="non-scaling-stroke"/></svg>')
def arrow(color, style="", flip=False):
    t = ' transform="scale(-1,1) translate(-160,0)"' if flip else ""
    return (f'<svg class="abs" style="{style}" width="160" height="150" viewBox="0 0 160 150" fill="none"><g{t}>'
            f'<path d="M14 14c50 6 104 34 118 104" stroke="{color}" stroke-width="7" stroke-linecap="round"/>'
            f'<path d="M104 104l30 20 12-34" stroke="{color}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></g></svg>')


S = {}
CHECK = lambda t: (f'<div style="display:flex;gap:22px;align-items:flex-start"><span style="flex:none;width:52px;height:52px;border-radius:14px;background:var(--lime);display:grid;place-items:center;font-weight:800;font-size:34px">✓</span>'
                   f'<div style="font-size:38px;font-weight:600;line-height:1.25">{t}</div></div>')
# 1 — отсчёт
S[1] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <span class="chip" style="background:var(--lime);color:var(--ink)">⏳ осталось 3 дня</span>
 <h1 style="margin-top:36px;font-size:92px;color:#fff">Перименопауза или просто стресс?</h1>
 <div class="sub" style="margin-top:24px;color:#fff">29 октября в 18:30 спросим об этом врача-гинеколога. Онлайн, с ответами на ваши вопросы</div>
</div>
<div class="abs" style="left:80px;top:980px;font-family:Unbounded;font-weight:800;font-size:330px;line-height:.85;color:var(--lime);letter-spacing:-.04em">3</div>
<div class="abs" style="left:370px;top:1150px;font-family:Unbounded;font-weight:800;font-size:90px;line-height:1;color:#fff">дня</div>
<div class="hand abs" style="left:560px;top:1400px;font-size:52px;color:#fff;transform:rotate(-3deg)">поставьте напоминание ↓</div>
""", "blue")

# 2 — мем
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px"><h1 style="font-size:64px">Как мы обычно объясняем себе симптомы</h1></div>
<div class="abs" style="left:210px;top:520px;width:660px;background:#fff;padding:14px;box-shadow:0 22px 40px rgba(20,21,28,.22);transform:rotate(-1.5deg)">
 <img src="meme-brain.jpg" style="display:block;width:632px"></div>
<div class="abs" style="left:80px;right:80px;top:1480px;font-size:34px;font-weight:600;line-height:1.3">Сразу узнают перименопаузу только <b style="background:var(--lime);padding:0 8px;border-radius:6px">14% женщин</b>. Остальные годами перебирают версии</div>
""", "cream")

# 3 — для вас, если
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:88px">Встреча для вас, если</h1>
</div>
<div class="abs card" style="left:80px;right:80px;top:600px;display:flex;flex-direction:column;gap:28px;padding:40px 40px">
 {CHECK("сон стал поверхностным, а усталость не проходит после выходных")}
 {CHECK("раздражение и тревога появляются как будто без причины")}
 {CHECK("цикл стал другим, а в ответ слышите «это возраст» или «вам рано»")}
 {CHECK("хотите понять, что делать заранее, даже если пока ничего не беспокоит")}
 {CHECK("боитесь гормонов сами или за маму")}
</div>
<div class="hand abs" style="left:110px;top:1440px;font-size:56px;color:var(--blue);transform:rotate(-2deg)">хотя бы один пункт — приходите</div>
""", "soft")

# 4 — с чем уйдёте
def kit(icon, t, bg, x, y, r):
    return (f'<div class="abs sticker" style="left:{x}px;top:{y}px;width:430px;padding:30px 28px;border-radius:32px;background:{bg};transform:rotate({r}deg)">'
            f'<div style="font-size:70px;line-height:1">{icon}</div><div style="font-size:34px;font-weight:800;line-height:1.2;margin-top:12px;color:{INK}">{t}</div></div>')
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:90px">С чем вы уйдёте</h1>
</div>
{kit("📝", "список вопросов для врача, в том числе про МГТ", PINK, 80, 560, -3)}
{kit("📅", "дневник цикла и самочувствия", LIME, 560, 600, 3)}
{kit("👣", "один посильный шаг для здоровья уже на этой неделе", W, 80, 960, 2)}
{kit("💬", "ответ врача на ваш собственный вопрос", PALE, 560, 1000, -2)}
<div class="abs" style="left:80px;right:80px;top:1400px;font-size:36px;font-weight:600">40 минут разбора + 20 минут ваших вопросов. Запись получат все участницы</div>
""", "pinkbg")

# 5 — врач
S[5] = page(f"""
{LOGO}
<img class="abs sticker" src="cut-2w.png" style="right:-200px;top:520px;height:1000px">
<div class="abs" style="left:80px;top:340px;width:640px">
 <div class="hand" style="font-size:58px;color:var(--blue)">ведёт встречу</div>
 <h1 style="font-size:78px;margin-top:6px">Валерия Метальникова</h1>
 <div style="font-size:34px;font-weight:600;margin-top:16px;color:#545766">врач-гинеколог клиники доказательной медицины «Наше время», Москва</div>
</div>
<div class="abs card" style="left:80px;width:560px;top:820px;padding:30px 32px;display:flex;flex-direction:column;gap:14px;font-size:30px;font-weight:600;line-height:1.3">
 <div>• роддом ГКБ № 52 и экстренная гинекология Первой градской</div>
 <div>• 5 лет ведёт блог «Врач маминой подруги»</div>
 <div>• учит молодых врачей в проекте «Гинеколог и Я»</div>
</div>
<div class="abs" style="left:80px;width:600px;top:1260px;background:var(--ink);color:#fff;border-radius:30px;padding:30px 32px;transform:rotate(-1.5deg)">
 <div class="serif" style="font-size:40px;line-height:1.25">«Знать заранее — значит позаботиться о себе вовремя»</div>
</div>
""", "soft")

# 6 — возражения
def obj(q, a, bg, y):
    return (f'<div class="abs" style="left:80px;right:80px;top:{y}px"><div class="hand" style="font-size:50px;color:#fff;line-height:1">«{q}»</div>'
            f'<div style="margin-top:12px;background:{bg};color:{INK};border-radius:24px;padding:22px 28px;font-size:34px;font-weight:700;line-height:1.25">{a}</div></div>')
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px"><h1 style="font-size:84px;color:#fff">«Но…»</h1></div>
{obj("не успею к 18:30", "Запись придёт всем участницам, смотрите, когда удобно", LIME, 520)}
{obj("мне ещё рано", "Перименопауза может начаться уже в середине 30-х. Знать заранее проще, чем разбираться, когда тяжело", PINK, 760)}
{obj("неловко спрашивать при всех", "Вопрос можно задать в чате, а врач ответит, не называя ничьих имён", PALE, 1050)}
{obj("я всё читала в интернете", "А здесь врач ответит на ваш вопрос, а не на общий", "#fff", 1290)}
""", "dark")

# 7 — финальный призыв
S[7] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <h1 style="font-size:96px">Осталось 3&nbsp;дня</h1>
 <div class="sub" style="margin-top:22px">Мест ограниченное количество, чтобы врач успела ответить на вопросы</div>
</div>
<div class="abs card" style="left:80px;right:80px;top:740px;padding:34px 40px;transform:rotate(-1deg)">
 <div style="font-size:44px;font-weight:800">«Перименопауза: что стоит знать уже в 35»</div>
 <div style="font-size:32px;margin-top:14px;font-weight:600">29 октября · 18:30 МСК · онлайн · запись всем</div>
 <div style="font-size:30px;margin-top:8px;color:#545766">Встреча Биохакинг-клуба Miranna с врачом-гинекологом</div>
</div>
<div class="hand abs" style="left:90px;top:1110px;font-size:56px;color:var(--blue);transform:rotate(-2deg)">можно прийти вместе с мамой 💗</div>
{arrow(BLUE, "left:760px;top:1180px;transform:rotate(30deg)")}
""", "lime")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
