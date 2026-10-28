"""Прогрев к вебинару 03, 28.10 вечер (до анонса: без имени, даты и цены). Стиль «блокнот»: бумага, скотч, рукописные пометки, рисованные педали.
Источники: dual control model — Bancroft & Janssen, 2000 (популярно: Э. Нагоски «Как хочет женщина»); Karen Gurney «Mind The Gap» (Miranna Brain) — Natsal-3 (с. 37–38), The Eve Appeal (с. 66)."""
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

S = {}
# 1 — газ и тормоз
S[1] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <h1 style="font-size:88px">У&nbsp;желания есть <span style="background:var(--lime);padding:0 10px">газ</span> и&nbsp;<span style="background:var(--pink);padding:0 10px">тормоз</span></h1>
</div>
{pedal(150, 560, 230, 300, "#D4FF3A", -4, "газ · SES")}
{pedal(560, 540, 380, 240, "#FDB8F6", 3, "тормоз · SIS")}
<div class="stk" style="left:560px;top:500px;background:#fff;transform:rotate(-6deg)">дедлайн</div>
<div class="stk" style="left:800px;top:580px;background:#fff;transform:rotate(5deg)">посуда</div>
<div class="stk" style="left:600px;top:660px;background:var(--ink);color:#fff;transform:rotate(3deg)">«а вдруг услышат»</div>
<div class="stk" style="left:760px;top:740px;background:#fff;transform:rotate(-4deg)">не выспалась</div>
<div class="stk" style="left:540px;top:820px;background:#fff;transform:rotate(6deg)">мысли о&nbsp;животе</div>
<div class="note" style="left:80px;right:80px;top:1150px;padding:30px 38px;border-radius:24px;transform:rotate(-1deg)">
 <div style="font-size:36px;line-height:1.35;font-weight:600">Так устроена модель двойного контроля. <b>SES</b> замечает всё, что возбуждает. <b>SIS</b> — всё, из-за чего «лучше не&nbsp;сейчас».</div>
 <div class="hw" style="font-size:54px;color:var(--blue);margin-top:14px">часто дело не&nbsp;в&nbsp;слабом газе, а&nbsp;в&nbsp;зажатом тормозе</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1560px;font-size:36px;font-weight:800;color:var(--ink)">Что у&nbsp;вас чаще жмёт на&nbsp;тормоз? ↓</div>
<div class="abs" style="left:80px;right:80px;top:1780px;font-size:22px;color:#6B6F80">Bancroft &amp; Janssen, 2000; Эмили Нагоски, «Как хочет женщина»</div>
""")

# 2 — 51%
S[2] = ppage(f"""
{LOGO}
<div class="note" style="left:90px;right:90px;top:360px;padding:60px 50px 50px;border-radius:8px;transform:rotate(-2deg)">
 <div class="tape" style="left:50%;top:-24px;margin-left:-95px;transform:rotate(3deg)"></div>
 <div style="font-family:Unbounded;font-weight:800;font-size:230px;line-height:1">51%</div>
 {circle(560, 300, "#E5484D", 10, "", "left:10px;top:20px")}
 <div style="font-size:46px;font-weight:700;line-height:1.25;margin-top:28px">женщин за&nbsp;последний год хотя&nbsp;бы 3&nbsp;месяца подряд сталкивались со&nbsp;сложностями в&nbsp;сексе</div>
</div>
<div class="hw abs" style="left:640px;top:330px;font-size:64px;color:#E5484D;transform:rotate(8deg)">каждая вторая</div>
<div class="abs" style="left:90px;right:90px;top:1180px">
 <div style="font-size:34px;font-weight:600;color:#545766;margin-bottom:18px">Чаще всего:</div>
 <div style="display:flex;flex-wrap:wrap;gap:14px">
  <span class="chip" style="background:var(--pink)">нет интереса · 34%</span>
  <span class="chip" style="background:#fff">трудно с&nbsp;оргазмом · 16%</span>
  <span class="chip" style="background:#fff">сухость · 13%</span>
  <span class="chip" style="background:#fff">мало удовольствия · 12%</span>
 </div>
</div>
<div class="abs" style="left:90px;right:90px;top:1560px;font-size:22px;color:#6B6F80">Natsal-3, опрос 15&nbsp;000 человек 16–74 лет, Великобритания. Из книги Карен Герни «Mind The Gap»</div>
""")

# 3 — 60%: «карта»
MAP = """<svg class="abs" style="left:110px;top:640px" width="860" height="560" viewBox="0 0 860 560" fill="none">
 <rect x="10" y="10" width="840" height="540" rx="26" fill="#fff" stroke="#14151C" stroke-width="6" stroke-dasharray="2 0"/>
 <path d="M80 440C180 300 260 470 380 330S600 200 700 300" stroke="#3D6AE8" stroke-width="8" stroke-dasharray="4 22" stroke-linecap="round"/>
 <path d="M690 270l40 40M730 270l-40 40" stroke="#E5484D" stroke-width="12" stroke-linecap="round"/>
 <circle cx="90" cy="440" r="18" fill="#14151C"/>
 <text x="120" y="500" font-family="Caveat" font-weight="600" font-size="52" fill="#14151C">вы здесь</text>
 <text x="560" y="230" font-family="Caveat" font-weight="600" font-size="52" fill="#E5484D">вульва?</text>
 <text x="300" y="150" font-family="Caveat" font-weight="600" font-size="90" fill="#3D6AE8">?</text>
 <text x="470" y="470" font-family="Caveat" font-weight="600" font-size="70" fill="#3D6AE8">?</text>
</svg>"""
S[3] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <div style="font-family:Unbounded;font-weight:800;font-size:150px;line-height:1">60%</div>
 <div style="font-size:44px;font-weight:700;line-height:1.25;margin-top:16px">женщин не&nbsp;смогли показать на&nbsp;схеме вульву. 44% — влагалище</div>
</div>
{MAP}
<div class="hw abs" style="left:80px;right:80px;top:1250px;font-size:60px;line-height:1.1;color:var(--blue)">сложно говорить о&nbsp;своём удовольствии, когда даже слов для тела не&nbsp;хватает</div>
<div class="abs" style="left:80px;right:80px;top:1560px;font-size:22px;color:#6B6F80">Опрос The Eve Appeal, Великобритания. Из книги Карен Герни «Mind The Gap»</div>
""")

# 4 — скоро встреча
S[4] = ppage(f"""
{LOGO}
<div class="note" style="left:90px;right:90px;top:420px;padding:70px 56px 60px;border-radius:8px;transform:rotate(1.5deg);background:var(--lime)">
 <div class="tape" style="left:60px;top:-24px;transform:rotate(-8deg)"></div>
 <div class="tape" style="right:60px;top:-24px;transform:rotate(7deg)"></div>
 <div class="hw" style="font-size:66px;color:var(--ink)">скоро в&nbsp;клубе</div>
 <h1 style="font-size:92px;margin-top:10px">Встреча с&nbsp;врачом-сексологом</h1>
 <div style="font-size:40px;line-height:1.32;font-weight:500;margin-top:30px">Про газ и&nbsp;тормоз, удовольствие и&nbsp;то, как говорить об&nbsp;этом дома. Без «просто купите бельё».</div>
</div>
<div class="hw abs" style="left:110px;right:90px;top:1300px;font-size:64px;color:var(--blue);transform:rotate(-2deg)">дату и&nbsp;имя спикера расскажем совсем скоро 👀</div>
""")

for n, k in enumerate(sorted(S), 1):
    (HERE / f"story-{n}.html").write_text(S[k])
