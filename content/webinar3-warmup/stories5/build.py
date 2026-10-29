"""Прогрев к вебинару 03, 29.10 (нативно, без даты и имени). Стиль «блокнот», как stories4.
Источники: Loewenstein et al., 2015 (J Econ Behav Organ) — 64 пары, удвоить секс на 3 мес.; Muise, Schimmack, Impett, 2016 (SPPS) — 30 000+ американцев;
Harris, Gormezano, van Anders, 2022 (Arch Sex Behav) — быт и желание, N=677+396.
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
SEKS, SEKSOM, SEKSOLOG = "с\u0065кс", "с\u0065ксом", "с\u0065ксолог"

S = {}
# 1 — ШОК: удвоили секс — захотелось меньше (тёмный фон, крупно)
S[1] = page(f"""
<div class="brand"><img src="logo.png"><span>MIRANNA</span></div>
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="hand" style="font-size:62px;color:var(--lime)">эксперимент, 2015</div>
 <h1 style="font-size:90px;margin-top:14px">Супружеским парам велели заниматься {SEKSOM} в&nbsp;2&nbsp;раза чаще</h1>
</div>
<div class="abs" style="left:80px;top:900px;font-family:Unbounded;font-weight:800;font-size:210px;line-height:1;color:var(--lime)">×2</div>
<svg class="abs" style="left:560px;top:880px" width="380" height="300" viewBox="0 0 380 300" fill="none">
 <path d="M20 40 C120 40 170 120 210 170 S300 250 330 250" stroke="#FDB8F6" stroke-width="16" stroke-linecap="round"/>
 <path d="M280 200 L340 255 L262 270" stroke="#FDB8F6" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/>
</svg>
<div class="abs" style="left:80px;right:80px;top:1230px">
 <div style="font-size:52px;font-weight:800;line-height:1.15">Через 3&nbsp;месяца им стало <span style="background:var(--pink);color:var(--ink);padding:0 10px">хотеться меньше</span>.</div>
 <div style="font-size:40px;line-height:1.3;margin-top:24px;color:#D6E2FC">И&nbsp;{SEKS} стал нравиться меньше, а&nbsp;счастья не&nbsp;прибавилось.</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1660px;font-size:36px;font-weight:800">Почему так? →</div>
<div class="abs" style="left:80px;right:80px;top:1780px;font-size:22px;color:#8E93A6">Loewenstein et&nbsp;al., 2015: 64 пары, 35–65 лет, США</div>
""", "dark")

# 2 — объяснение
S[2] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:86px">Когда {SEKS} становится заданием, его хочется меньше</h1>
</div>
<div class="note" style="left:80px;right:80px;top:760px;padding:40px 44px;border-radius:24px;transform:rotate(-1deg)">
 <div style="font-size:40px;line-height:1.35;font-weight:600">Исследователи объяснили это просто: пары занимались {SEKSOM} не&nbsp;потому, что захотели, а&nbsp;потому, что «так надо».</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1130px;height:300px">
 <div class="stk" style="left:0;top:0;background:#fff;transform:rotate(-3deg);font-size:38px">«надо, а&nbsp;то обидится»</div>
 <div class="stk" style="left:300px;top:100px;background:var(--pink);transform:rotate(3deg);font-size:38px">«давно не&nbsp;было»</div>
 <div class="stk" style="left:30px;top:200px;background:#fff;transform:rotate(2deg);font-size:38px">«по&nbsp;расписанию»</div>
</div>
<div class="hw abs" style="left:80px;right:80px;top:1470px;font-size:66px;line-height:1.05;color:var(--blue);transform:rotate(-1.5deg)">ощущение «надо» — сильный тормоз</div>
<div class="abs" style="left:80px;right:80px;top:1780px;font-size:22px;color:#6B6F80">Loewenstein et&nbsp;al., 2015</div>
""")

# 3 — быт и «ещё один ребёнок»
S[3] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:84px">Чем больше быта на&nbsp;женщине, тем меньше она хочет партнёра</h1>
</div>
<div class="note" style="left:80px;right:80px;top:820px;padding:40px 44px;border-radius:24px;transform:rotate(1deg);background:var(--lime)">
 <div class="tape" style="left:50px;top:-24px;transform:rotate(-7deg)"></div>
 <div style="font-size:40px;line-height:1.35;font-weight:700">Ключевое звено — ощущение, что партнёр стал «ещё одним ребёнком», о&nbsp;котором надо заботиться.</div>
</div>
<div class="hw abs" style="left:80px;right:80px;top:1220px;font-size:62px;line-height:1.08;color:var(--blue);transform:rotate(-1deg)">трудно хотеть того, за&nbsp;кем убираешь носки</div>
<div class="abs" style="left:80px;right:80px;top:1780px;font-size:22px;color:#6B6F80">Harris, Gormezano, van&nbsp;Anders, 2022: два исследования, 1&nbsp;073 женщины с&nbsp;детьми</div>
""")

# 4 — квиз про «норму»
S[4] = ppage(f"""
{LOGO}
<div class="note" style="left:90px;right:90px;top:460px;padding:60px 54px;border-radius:10px;transform:rotate(-1.5deg)">
 <div class="tape" style="left:70px;top:-24px;transform:rotate(-7deg)"></div>
 <h1 style="font-size:80px">Сколько раз в&nbsp;неделю — «норма» для пары?</h1>
 <div class="hw" style="font-size:54px;color:var(--blue);margin-top:20px">угадайте ↓ ответ в&nbsp;следующей</div>
</div>
<div class="abs" style="left:90px;right:90px;top:1040px;height:420px;border:5px dashed rgba(20,21,28,.25);border-radius:30px;display:grid;place-items:center;font-size:28px;color:#9AA0B0">место для стикера-викторины</div>
""")

# 5 — ответ + намёк на встречу
S[5] = ppage(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="hw" style="font-size:62px;color:var(--blue)">ответ:</div>
 <h1 style="font-size:96px;margin-top:6px">Нормы нет</h1>
 <div style="font-size:38px;line-height:1.35;margin-top:24px;font-weight:500">В&nbsp;исследовании 30&nbsp;000+ американцев пары счастливее, когда {SEKS} есть примерно раз в&nbsp;неделю. Но&nbsp;чаще — уже не&nbsp;счастливее. Важнее, нравится ли вам тот {SEKS}, который есть.</div>
</div>
<div class="note" style="left:90px;right:90px;top:1060px;padding:56px 50px 50px;border-radius:8px;transform:rotate(1.5deg);background:var(--lime)">
 <div class="tape" style="left:60px;top:-24px;transform:rotate(-8deg)"></div>
 <div class="hw" style="font-size:60px">скоро в&nbsp;клубе</div>
 <div style="font-weight:800;font-size:64px;line-height:1.05;margin-top:8px">Разберём с&nbsp;врачом-{SEKSOLOG}ом, как убрать из&nbsp;близости «надо»</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1780px;font-size:22px;color:#6B6F80">Muise, Schimmack, Impett, 2016; в&nbsp;DSM-5 нет нормы частоты</div>
""")

for n, k in enumerate(sorted(S), 1):
    (HERE / f"story-{n}.html").write_text(S[k])
