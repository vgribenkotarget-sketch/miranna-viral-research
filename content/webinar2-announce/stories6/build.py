"""Сторис «Прочитали за вас: The Menopause Brain» к вебинару 02, 1080x1920. Та же система, что stories5.
Факты сверены с книгой (Lisa Mosconi, 2024): 40% жизни — с. 17; 75% — с. 19; 65% — с. 106; 30+ симптомов.
Слайды 1 и 2 анимированы (render.mjs -> mp4).
Верх 230px и низ 340px оставлены под интерфейс и стикеры Instagram."""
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


# книга: стилизованная обложка-конспект (не копия оригинальной обложки)
BRAIN = f"""<svg width="230" height="190" viewBox="0 0 120 100" fill="none" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round">
<path d="M58 14c-6-8-20-8-24 2-10-2-18 8-14 16-8 4-8 16 0 20-4 8 4 18 14 16 2 10 16 12 24 4z" fill="{PINK}"/>
<path d="M62 14c6-8 20-8 24 2 10-2 18 8 14 16 8 4 8 16 0 20 4 8-4 18-14 16-2 10-16 12-24 4z" fill="{PINK}"/>
<path d="M60 12v78M36 34c6 0 10 4 10 10M30 58c8-2 14 2 16 8M84 34c-6 0-10 4-10 10M90 58c-8-2-14 2-16 8"/></svg>"""
BOOK = f"""<div style="position:relative;width:440px;height:600px">
 <div style="position:absolute;left:22px;top:16px;width:420px;height:590px;border-radius:10px 22px 22px 10px;background:#E9E4F7"></div>
 <div style="position:absolute;inset:0;border-radius:8px 22px 22px 8px;background:{BLUE};color:#fff;padding:48px 40px;box-shadow:inset 18px 0 0 rgba(0,0,0,.14)">
  <div style="font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.18em;opacity:.85">LISA MOSCONI</div>
  <div style="font-family:Unbounded;font-weight:800;font-size:54px;line-height:1.02;margin-top:26px">THE<br>MENO&shy;PAUSE<br>BRAIN</div>
  <div style="position:absolute;left:100px;bottom:40px">{BRAIN}</div>
 </div></div>"""

S = {}
# 1 — обложка
S[1] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <span class="chip" style="background:var(--ink);color:#fff">🎧 прочитали за вас</span>
 <h1 style="margin-top:36px;font-size:82px"><span class="serif" style="font-weight:600;letter-spacing:0">«The Menopause Brain»</span></h1>
</div>
<div class="abs sticker" style="left:80px;top:700px;animation:wob 3s ease-in-out infinite">{BOOK}</div>
<div class="abs card" style="left:560px;right:70px;top:760px;transform:rotate(3deg);--r:rotate(3deg);animation:pop .6s cubic-bezier(.3,1.4,.5,1) .5s both;padding:30px 30px">
 <div style="font-weight:800;font-size:38px">Лиза Москони</div>
 <div style="font-size:28px;line-height:1.3;margin-top:10px;color:#545766">нейробиолог, директор Women’s Brain Initiative в Weill Cornell Medicine</div>
</div>
<div class="hand abs" style="left:560px;top:1150px;width:440px;font-size:62px;line-height:1.02;color:var(--blue);transform:rotate(-3deg)">3 факта, после которых на перименопаузу смотришь иначе</div>
{arrow(BLUE, "left:820px;top:1380px;transform:rotate(-20deg)")}
""", "soft")

# 2 — 30+ симптомов
SYM = [("приливы", PINK, 90, 820, -4), ("бессонница", LIME, 470, 790, 3), ("тревога", W, 760, 900, -6),
       ("туман в голове", BLUE, 120, 960, 2), ("забывчивость", PINK, 560, 1040, -3), ("ломота в суставах", W, 80, 1100, -2),
       ("сердцебиение", LIME, 600, 1180, 4), ("раздражительность", PINK, 130, 1240, 3)]
PL = "".join(
    f'<div class="pl" style="left:{x}px;top:{y}px;background:{bg};color:{INK if bg != BLUE else "#fff"};font-size:36px;padding:20px 28px;--r:rotate({r}deg);transform:rotate({r}deg);animation:pop .5s cubic-bezier(.3,1.4,.5,1) {0.3 + i * 0.22:.2f}s both">{t}</div>'
    for i, (t, bg, x, y, r) in enumerate(SYM))
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:80px;top:320px;display:flex;align-items:flex-end;gap:26px">
 <div style="font-family:Unbounded;font-weight:800;font-size:250px;line-height:.9;color:var(--lime);letter-spacing:-.04em">30+</div>
 <div style="font-size:54px;font-weight:800;padding-bottom:22px">симптомов</div>
</div>
<div class="hand abs" style="left:84px;top:600px;font-size:64px;color:#fff">и сотни сочетаний: у каждой свой набор</div>
{PL}
<div class="abs" style="left:80px;right:80px;top:1400px">
 <div class="sub" style="color:#fff">Поэтому перименопаузу так легко принять за <span style="background:var(--lime);color:var(--ink);padding:0 10px;border-radius:8px">стресс или усталость</span></div>
</div>
""", "dark")

# 3 — 75%: между специальностями
DOC = lambda t, bg, x, r: (f'<div class="abs sticker" style="left:{x}px;top:900px;transform:rotate({r}deg);width:320px;padding:30px 20px;border-radius:30px;background:{bg};text-align:center">'
                           f'<div style="font-size:84px;line-height:1">🩺</div><div style="font-weight:800;font-size:38px;color:{INK};margin-top:10px">{t}</div></div>')
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div style="font-family:Unbounded;font-weight:800;font-size:210px;line-height:.95;letter-spacing:-.04em">75%</div>
 <div class="sub" style="margin-top:20px;color:#fff;font-weight:600">женщин, которые идут к врачу с симптомами менопаузы, <b style="color:var(--lime)">уходят без лечения</b></div>
</div>
{DOC("гинеколог", W, 80, -5)}
{DOC("невролог", PALE, 680, 5)}
<div class="abs" style="left:430px;top:930px;width:220px;text-align:center">
 <div style="font-size:120px;line-height:1">🙋‍♀️</div>
 <div class="hand" style="font-size:52px;color:var(--lime);line-height:1">а она — между</div>
</div>
<div class="abs card" style="left:80px;right:80px;top:1250px;padding:30px 36px;color:var(--ink)">
 <div style="font-size:36px;line-height:1.3;font-weight:600">Москони объясняет: гинекологов почти не учат менопаузе, а неврологи ею не занимаются. Женщина остаётся <span class="mark">между специальностями</span>.</div>
</div>
""", "blue")

# 4 — 40% жизни
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div style="font-family:Unbounded;font-weight:800;font-size:210px;line-height:.95;letter-spacing:-.04em">40%</div>
 <h1 style="font-size:84px;margin-top:6px">жизни</h1>
 <div class="sub" style="margin-top:22px">Примерно столько женщина проживает после менопаузы</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1000px">
 <div style="display:flex;height:120px;border-radius:30px;overflow:hidden;border:6px solid var(--ink)">
  <div style="flex:60;background:#fff;display:grid;place-items:center;font-weight:800;font-size:34px">до</div>
  <div style="flex:40;background:var(--ink);color:var(--lime);display:grid;place-items:center;font-weight:800;font-size:34px">после менопаузы</div>
 </div>
 <div class="hand" style="font-size:60px;margin-top:22px;text-align:right">почти половина ↑</div>
</div>
<div class="abs card" style="left:80px;right:80px;top:1300px;padding:30px 36px;transform:rotate(-1deg)">
 <div style="font-size:40px;line-height:1.28;font-weight:600">Это не короткий эпизод, а <span class="mark">большая часть жизни</span>, к которой можно подготовиться</div>
</div>
""", "lime")

# 5 — 65% счастливее
SMILE = f'<svg width="300" height="300" viewBox="0 0 100 100" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"><circle cx="50" cy="50" r="44" fill="{LIME}"/><path d="M33 40v4M67 40v4"/><path d="M30 60c8 12 32 12 40 0"/></svg>'
S[5] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div class="hand" style="font-size:66px;color:var(--blue)">и хорошая новость</div>
 <div style="font-family:Unbounded;font-weight:800;font-size:210px;line-height:.95;letter-spacing:-.04em;margin-top:10px">65%</div>
 <div class="sub" style="margin-top:20px">женщин после менопаузы в британском исследовании сказали, что <b>счастливее, чем были до неё</b></div>
</div>
<div class="abs sticker" style="left:620px;top:1010px;transform:rotate(10deg)">{SMILE}</div>
<div class="hand abs" style="left:90px;top:1120px;width:500px;font-size:62px;line-height:1.05;transform:rotate(-3deg)">после — не значит хуже</div>
{squiggle(380, PINK, "left:90px;top:1270px;transform:rotate(-3deg)")}
""", "pinkbg")

# 6 — CTA
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:84px">Всё это можно обсудить с&nbsp;врачом <span class="serif" style="font-weight:600;letter-spacing:0;color:var(--blue)">вживую</span></h1>
</div>
<img class="abs sticker" src="cut-2w.png" style="right:-230px;top:640px;height:860px">
<div class="abs chip" style="left:80px;top:700px;background:var(--ink);color:#fff">29 октября · 18:30 МСК · онлайн</div>
<div class="abs" style="left:90px;top:820px;transform:rotate(-4deg);background:#fff;border-radius:24px;padding:20px 28px;box-shadow:0 12px 24px rgba(0,0,0,.14)">
 <div style="font-weight:800;font-size:36px">Валерия Метальникова</div>
 <div style="font-size:26px;margin-top:4px;color:#545766">врач‑гинеколог, клиника «Наше время»</div>
</div>
<div class="hand abs" style="left:90px;top:1000px;width:480px;font-size:60px;line-height:1.02;color:var(--blue);transform:rotate(-3deg)">а что спросили бы вы? ↓</div>
""", "soft")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
