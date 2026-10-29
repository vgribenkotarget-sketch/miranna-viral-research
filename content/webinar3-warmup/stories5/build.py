"""Прогрев к вебинару 03, 29.10 (нативно, без даты и имени). Стиль «блокнот», как stories4.
Источники: Frederick et al., 2018 (Arch Sex Behav 47:273–288), 52 588 взрослых США; Graham et al., 2017 (BMJ Open, Natsal-3).
Маскировка для Instagram: латинские e/a в «сeкс», «оргaзм»."""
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





PAPER = """
body.paper{background:#F6F1E7;background-image:radial-gradient(rgba(20,21,28,.06) 1.2px,transparent 1.2px);background-size:34px 34px}
.note{position:absolute;background:#fff;box-shadow:0 18px 40px rgba(20,21,28,.12)}
.hw{font-family:'Caveat',cursive;font-weight:600}
.stk{position:absolute;padding:14px 24px;border-radius:16px;font-weight:700;font-size:30px;box-shadow:0 6px 0 rgba(20,21,28,.12);white-space:nowrap}
"""
def ppage(body):
    return page(f"<style>{PAPER}</style>" + body, "paper")

def pedal(x, y, w, h, fill, rot, label):
    # рисованная педаль: скруглённая пластина с рифлением + ножка
    ribs = ''.join(f'<path d="M{24} {30+i*26}h{w-48}" stroke="rgba(20,21,28,.28)" stroke-width="6" stroke-linecap="round"/>' for i in range(int((h-50)/26)))
    return (f'<svg class="abs" style="left:{x}px;top:{y}px;transform:rotate({rot}deg)" width="{w}" height="{h+170}" viewBox="0 0 {w} {h+170}">'
            f'<rect x="{w/2-16}" y="{h-10}" width="32" height="170" rx="12" fill="#14151C"/>'
            f'<rect x="6" y="6" width="{w-12}" height="{h-12}" rx="34" fill="{fill}" stroke="#14151C" stroke-width="8"/>{ribs}</svg>'
            f'<div class="hw abs" style="left:{x}px;width:{w}px;top:{y+h+180}px;text-align:center;font-size:62px;transform:rotate({rot}deg)">{label}</div>')

# маскировка: латинские e / a
SEKSU, SEKSE, SEKSOLOG, ORG = "с\u0065ксу", "с\u0065ксе", "с\u0065ксолог", "орг\u0061зм"

S = {}
# 1 — шок: разрыв в оргазмах
def bar(label, pct, color, top, note=""):
    w = int(660 * pct / 100)
    return (f'<div class="abs" style="left:80px;right:80px;top:{top}px">'
            f'<div style="font-size:36px;font-weight:700;margin-bottom:14px">{label}</div>'
            f'<div style="position:relative;height:120px">'
            f'<div style="position:absolute;left:0;top:0;width:{w}px;height:120px;border-radius:22px;background:{color};border:6px solid var(--ink)"></div>'
            f'<div style="position:absolute;left:{w + 24}px;top:14px;font-family:Unbounded;font-weight:800;font-size:76px">{pct}%</div></div>{note}</div>')
S[1] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <h1 style="font-size:84px">Кто чаще испытывает {ORG} во&nbsp;время близости?</h1>
</div>
{bar("мужчины-гетеро", 95, "#fff", 640)}
{bar("женщины-лесбиянки", 86, "var(--lime)", 880)}
{bar("женщины-гетеро", 65, "var(--pink)", 1120)}
{circle(300, 150, "#3D6AE8", 8, "", "left:500px;top:1162px")}
<div class="hw abs" style="left:80px;right:80px;top:1400px;font-size:70px;line-height:1.05;color:var(--blue);transform:rotate(-1.5deg)">значит, дело не&nbsp;в&nbsp;«женской физиологии»</div>
<div class="abs" style="left:80px;right:80px;top:1610px;font-size:34px;font-weight:800">А&nbsp;в&nbsp;чём тогда? →</div>
<div class="abs" style="left:80px;right:80px;top:1760px;font-size:22px;color:#6B6F80">Доля тех, у&nbsp;кого {ORG} «обычно или всегда». Frederick et&nbsp;al., 2018, 52&nbsp;588 взрослых, США</div>
""")

# 2 — что отличало тех, у кого чаще
S[2] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <h1 style="font-size:80px">Женщины, у&nbsp;которых {ORG} бывает чаще, отмечали:</h1>
</div>
<div class="abs" style="left:80px;right:80px;top:700px;height:560px">
 <div class="stk" style="left:0;top:0;background:#fff;transform:rotate(-3deg);font-size:38px">близость длится дольше</div>
 <div class="stk" style="left:380px;top:110px;background:var(--lime);transform:rotate(3deg);font-size:38px">больше ласк</div>
 <div class="stk" style="left:20px;top:220px;background:#fff;transform:rotate(2deg);font-size:38px">просят о&nbsp;том, чего хочется</div>
 <div class="stk" style="left:300px;top:330px;background:var(--pink);transform:rotate(-2deg);font-size:38px">пробуют новое</div>
 <div class="stk" style="left:0;top:440px;background:#fff;transform:rotate(-1deg);font-size:38px">говорят о&nbsp;любви во&nbsp;время близости</div>
</div>
<div class="note" style="left:80px;right:80px;top:1320px;padding:34px 40px;border-radius:24px;transform:rotate(-1deg)">
 <div class="hw" style="font-size:64px;line-height:1.05;color:var(--blue)">не&nbsp;«повезло с&nbsp;телом», а&nbsp;условия и&nbsp;разговор</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1760px;font-size:22px;color:#6B6F80">Frederick et&nbsp;al., 2018</div>
""")

# 3 — с чем связана потеря интереса
def row(t, top, bg="#fff", rot=0):
    return f'<div class="note" style="left:80px;right:80px;top:{top}px;padding:26px 34px;border-radius:20px;background:{bg};transform:rotate({rot}deg);font-size:38px;font-weight:700;line-height:1.25">{t}</div>'
S[3] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div style="font-family:Unbounded;font-weight:800;font-size:150px;line-height:1">1&nbsp;из&nbsp;3</div>
 <div style="font-size:42px;font-weight:700;line-height:1.25;margin-top:20px">женщин хотя бы 3&nbsp;месяца в&nbsp;году не&nbsp;чувствуют интереса к&nbsp;{SEKSU}</div>
</div>
<div class="hw abs" style="left:80px;right:80px;top:760px;font-size:58px;color:var(--blue)">и&nbsp;сильнее всего это связано с&nbsp;тем, что происходит в&nbsp;паре:</div>
{row("у&nbsp;партнёров разный уровень интереса к&nbsp;" + SEKSU, 900, "var(--lime)", -1)}
{row("разные предпочтения в&nbsp;близости", 1060, "#fff", 1)}
{row("трудно говорить о&nbsp;" + SEKSE, 1220, "var(--pink)", -1)}
{row("нет эмоциональной близости", 1380, "#fff", 1)}
<div class="abs" style="left:80px;right:80px;top:1760px;font-size:22px;color:#6B6F80">Graham et&nbsp;al., 2017, Natsal-3: 6&nbsp;669 женщин, Великобритания</div>
""")

# 4 — опрос
S[4] = ppage(f"""
{LOGO}
<div class="note" style="left:90px;right:90px;top:520px;padding:64px 54px;border-radius:10px;transform:rotate(-1.5deg)">
 <div class="tape" style="left:70px;top:-24px;transform:rotate(-7deg)"></div>
 <h1 style="font-size:86px">Легко сказать партнёру, что вам нравится?</h1>
 <div class="hw" style="font-size:56px;color:var(--blue);margin-top:24px">честно, анонимно ↓</div>
</div>
<div class="abs" style="left:90px;right:90px;top:1080px;height:330px;border:5px dashed rgba(20,21,28,.25);border-radius:30px;display:grid;place-items:center;font-size:28px;color:#9AA0B0">место для стикера-опроса</div>
""")

# 5 — намёк на встречу
S[5] = ppage(f"""
{LOGO}
<div class="note" style="left:90px;right:90px;top:460px;padding:70px 56px 60px;border-radius:8px;transform:rotate(1.5deg);background:var(--lime)">
 <div class="tape" style="left:60px;top:-24px;transform:rotate(-8deg)"></div>
 <div class="tape" style="right:60px;top:-24px;transform:rotate(7deg)"></div>
 <div class="hw" style="font-size:66px">скоро в&nbsp;клубе</div>
 <h1 style="font-size:88px;margin-top:10px">Разберём это с&nbsp;врачом-{SEKSOLOG}ом</h1>
 <div style="font-size:40px;line-height:1.32;font-weight:500;margin-top:30px">Почему уходит интерес к&nbsp;{SEKSU}, как устроены удовольствие и&nbsp;{ORG} и&nbsp;как говорить об&nbsp;этом с&nbsp;партнёром.</div>
</div>
<div class="hw abs" style="left:110px;right:90px;top:1330px;font-size:64px;color:var(--blue);transform:rotate(-2deg)">подробности совсем скоро — не&nbsp;пропустите 🔔</div>
""")

for n, k in enumerate(sorted(S), 1):
    (HERE / f"story-{n}.html").write_text(S[k])
