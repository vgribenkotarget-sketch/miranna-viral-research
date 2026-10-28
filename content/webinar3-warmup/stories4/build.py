"""Прогрев к вебинару 03, 28.10 вечер (до анонса: без имени, даты и цены). Стиль «блокнот»: бумага, скотч, рукописные пометки, рисованные педали.
Источники: dual control model — Bancroft & Janssen, 2000 (популярно: Э. Нагоски «Как хочет женщина»); Karen Gurney «Mind The Gap» (Miranna Brain) — отвечающее желание и «adequate triggers», критерии DSM-5 без нормы частоты (с. 47–48); ~90% новых родителей (с. 250)."""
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

# 2 — два сценария желания
def scen(title, sub, txt, bg, rot, top):
    return (f'<div class="note" style="left:90px;right:90px;top:{top}px;padding:40px 44px;border-radius:24px;background:{bg};transform:rotate({rot}deg)">'
            f'<div style="font-size:46px;font-weight:800">{title}</div>'
            f'<div class="hw" style="font-size:46px;color:var(--blue);margin-top:4px">{sub}</div>'
            f'<div style="font-size:34px;line-height:1.35;margin-top:10px">{txt}</div></div>')
S[2] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:320px">
 <h1 style="font-size:84px">Как хочет женщина: два сценария</h1>
 <div class="sub" style="margin-top:18px;font-size:38px">И&nbsp;оба нормальные</div>
</div>
{scen("Спонтанное", "«как в кино»", "Желание приходит само, ещё до&nbsp;близости.", "#fff", -1.5, 680)}
{scen("Отвечающее", "«аппетит приходит во время еды»", "Желание появляется в&nbsp;процессе: от&nbsp;прикосновений, настроения, обстановки.", "var(--lime)", 1.2, 960)}
<div class="abs" style="left:90px;right:90px;top:1290px;font-size:34px;line-height:1.35;font-weight:600">У&nbsp;многих женщин в&nbsp;долгих отношениях чаще срабатывает второй. Ачаще срабатывает второй. Поэтому во&nbsp;врачебных критерияхnbsp;вочаще срабатывает второй. Поэтому во&nbsp;врачебных критерияхnbsp;врачебных критериях больше нет «нормы» частоты желания — важно, откликается ли оно на&nbsp;подходящие условия.</div>
<div class="hw abs" style="left:90px;right:90px;top:1500px;font-size:56px;color:var(--blue);transform:rotate(-1deg)">не&nbsp;приходит само — не&nbsp;поломка, а&nbsp;другой сценарий</div>
<div class="abs" style="left:90px;right:90px;top:1700px;font-size:22px;color:#6B6F80">Basson, 2000; Карен Герни «Mind The Gap»; Эмили Нагоски «Как хочет женщина»</div>
""")

# 3 — молодые родители
MOON = """<svg class="abs" style="left:760px;top:300px" width="220" height="220" viewBox="0 0 220 220" fill="none">
 <path d="M150 40a80 80 0 1 0 40 120A66 66 0 0 1 150 40z" fill="#FDB8F6" stroke="#14151C" stroke-width="7" stroke-linejoin="round"/>
 <text x="40" y="70" font-family="Caveat" font-weight="600" font-size="54" fill="#3D6AE8">z</text>
 <text x="12" y="120" font-family="Caveat" font-weight="600" font-size="40" fill="#3D6AE8">z</text></svg>"""
S[3] = ppage(f"""
{LOGO}
{MOON}
<div class="abs" style="left:80px;right:320px;top:330px">
 <div style="font-family:Unbounded;font-weight:800;font-size:170px;line-height:1">90%</div>
</div>
<div class="abs" style="left:80px;right:80px;top:540px;font-size:44px;font-weight:700;line-height:1.25">пар в&nbsp;первый год после рождения ребёнка замечают, что с&nbsp;сексом что-то поменялось</div>
<div class="abs" style="left:80px;right:80px;top:820px">
 <div class="hw" style="font-size:56px;color:var(--ink);margin-bottom:22px">и&nbsp;понятно почему:</div>
 <div style="position:relative;height:330px">
  <div class="stk" style="left:0;top:0;background:#fff;transform:rotate(-4deg)">недосып</div>
  <div class="stk" style="left:250px;top:10px;background:var(--lime);transform:rotate(3deg)">больше дел по&nbsp;дому</div>
  <div class="stk" style="left:30px;top:100px;background:#fff;transform:rotate(2deg)">меньше времени вдвоём</div>
  <div class="stk" style="left:480px;top:110px;background:var(--pink);transform:rotate(-3deg)">тело изменилось</div>
  <div class="stk" style="left:120px;top:200px;background:#fff;transform:rotate(-2deg)">голова занята другим</div>
 </div>
</div>
<div class="note" style="left:80px;right:80px;top:1220px;padding:34px 40px;border-radius:24px;transform:rotate(1deg)">
 <div style="font-size:38px;line-height:1.35;font-weight:600">Психолог-сексолог Карен Герни называет это обычным этапом жизни пары, а&nbsp;не&nbsp;поломкой. Близость в&nbsp;этот период просто выглядит иначе.</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1600px;font-size:22px;color:#6B6F80">Из книги Карен Герни «Mind The Gap»</div>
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
