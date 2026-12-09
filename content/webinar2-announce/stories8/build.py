"""Вебинар 02, сторис 28.10 (эфир завтра): «Завтра, 18:30». 1080x1920, система stories3.
Факты — из лекции Валерии (слайды 15, 17, 18, 20); темы — из её презентации, без раскрытия ответов."""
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
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA</span></div>'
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
# 1 — завтра
S[1] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="chip" style="background:var(--lime);color:var(--ink)">Встреча №02 · онлайн</div>
 <h1 style="font-size:150px;color:#fff;margin-top:34px">Завтра<br><span style="color:var(--lime)">18:30</span></h1>
 <div class="sub" style="color:#fff;margin-top:30px;width:560px">Перименопауза: что стоит знать уже в&nbsp;35</div>
</div>
<img class="abs" src="cut-2w.png" style="right:-170px;bottom:330px;height:900px">
<div class="abs" style="left:80px;top:1200px;font-size:32px;line-height:1.35;color:#fff;width:420px"><b>Валерия Метальникова</b><br>врач-гинеколог,<br>клиника «Наше время»</div>
""", "blue")

# 2 — 70%
TOMORROW = '<div class="abs" style="left:80px;right:80px;top:{top}px;background:var(--lime);color:var(--ink);border-radius:30px;padding:30px 36px;font-size:40px;font-weight:800;line-height:1.2">{txt}</div>'
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:360px;color:#fff">
 <div style="font-family:Unbounded;font-weight:800;font-size:220px;line-height:1;color:var(--lime)">70%</div>
 <div style="font-size:50px;font-weight:700;line-height:1.22;margin-top:24px">женщин в&nbsp;переходном периоде чувствуют боли в&nbsp;суставах, мышцах и&nbsp;костях</div>
 <div style="font-size:44px;line-height:1.3;margin-top:40px;color:#C9CDE0">Это не&nbsp;старость. Не&nbsp;лень. И&nbsp;не&nbsp;три разные проблемы.</div>
</div>
{TOMORROW.format(top=1180, txt="Завтра Валерия разберёт, что с&nbsp;этим делать →")}
""", "dark")

# 3 — «не чувствую себя прежней»
def sym(t):
    return f'<span class="chip" style="background:#fff;color:var(--ink);font-size:36px;margin:0 14px 16px 0;box-shadow:0 8px 20px rgba(61,106,232,.12)">{t}</span>'
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="hand" style="font-size:96px;line-height:1;color:var(--blue)">«Я как будто не&nbsp;я»</div>
 <div style="font-size:44px;font-weight:700;line-height:1.25;margin-top:30px"><span style="font-family:Unbounded;font-weight:800;font-size:64px">63%</span> женщин в&nbsp;перименопаузе не&nbsp;чувствуют себя прежними половину времени или больше</div>
 <div style="font-size:34px;font-weight:600;margin:46px 0 20px;color:#545766">Что беспокоит сильнее всего:</div>
 <div style="display:flex;flex-wrap:wrap">{sym("усталость")}{sym("подавленность")}{sym("раздражительность")}{sym("трудно сосредоточиться")}{sym("«туман в голове»")}</div>
</div>
{TOMORROW.format(top=1330, txt="Завтра Валерия объяснит, откуда это берётся →")}
<div class="abs" style="left:80px;right:80px;top:1530px;font-size:22px;color:#6B6F80">Опрос 2406 женщин, Menopause, 2024</div>
""", "soft")

# 3b — «просто тревожность»
S[3.5] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:84px">«Это просто стресс»</h1>
 <div class="sub" style="margin-top:20px;font-size:40px">Так думали многие — пока не&nbsp;узнали, что это перименопауза</div>
</div>
<div class="abs" style="left:80px;right:80px;top:780px;display:flex;gap:26px">
 <div class="card" style="flex:1;padding:36px 30px"><div style="font-family:Unbounded;font-weight:800;font-size:96px;line-height:1;color:var(--blue)">49%</div><div style="font-size:34px;font-weight:700;line-height:1.25;margin-top:14px">считали, что у&nbsp;них обычная тревожность</div></div>
 <div class="card" style="flex:1;padding:36px 30px"><div style="font-family:Unbounded;font-weight:800;font-size:96px;line-height:1;color:var(--blue)">39%</div><div style="font-size:34px;font-weight:700;line-height:1.25;margin-top:14px">— что это отдельная депрессия</div></div>
</div>
<div class="abs" style="left:80px;right:80px;top:1120px;font-size:38px;line-height:1.3;font-weight:600">А&nbsp;74% жили с&nbsp;симптомами полгода и&nbsp;дольше, прежде чем заподозрить перименопаузу.</div>
{TOMORROW.format(top=1310, txt="Завтра Валерия разберёт, как отличить одно от&nbsp;другого →")}
<div class="abs" style="left:80px;right:80px;top:1530px;font-size:22px;color:#6B6F80">Опрос LifeStance Health</div>
""", "pinkbg")

# 4 — о чём поговорим
def item(t):
    return f'<div style="display:flex;gap:22px;align-items:flex-start;margin-top:26px"><span style="flex:none;width:22px;height:22px;border-radius:7px;background:var(--lime);margin-top:16px"></span><span style="font-size:42px;line-height:1.28;font-weight:600">{t}</span></div>'
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px;color:#fff">
 <h1 style="font-size:84px">Завтра Валерия разберёт</h1>
 {item("почему силовые в&nbsp;35 — это не&nbsp;про фигуру")}
 {item("что новые исследования 2026 года говорят о&nbsp;МГТ, раке груди и&nbsp;тромбозах")}
 {item("как гормональная контрацепция влияет на&nbsp;АМГ")}
 {item("почему МГТ не&nbsp;всегда подходит в&nbsp;ранней перименопаузе")}
 {item("какой вопрос стоит задать маме")}
</div>
""", "dark")

# 6 — запись
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <h1 style="font-size:96px">Не&nbsp;успеваете к&nbsp;18:30?</h1>
 <div class="card" style="margin-top:44px;font-size:44px;line-height:1.3;font-weight:600">Запись придёт на&nbsp;почту всем участницам и&nbsp;останется у&nbsp;вас.<br><br>Посмотрите, когда будет удобно.</div>
</div>
{arrow(BLUE, "left:740px;top:1040px;transform:rotate(40deg)")}
""", "soft")

for n, k in enumerate(sorted(S), 1):
    (HERE / f"story-{n}.html").write_text(S[k])
