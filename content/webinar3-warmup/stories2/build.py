"""Прогрев к вебинару 03, выход 2 (статичные сторис по сценарию заказчицы): анонс + просьба о честности, мем «Две кнопки».
1080x1920, система stories5/stories1."""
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



CONF = "".join(
    f'<i class="abs" style="left:{x}px;top:{y}px;width:{s}px;height:{s*1.6:.0f}px;border-radius:6px;background:{c};transform:rotate({r}deg)"></i>'
    for x, y, s, c, r in [(860, 300, 22, PINK, 20), (960, 420, 18, BLUE, -30), (90, 1620, 24, LIME, 40), (820, 1660, 18, PINK, -15),
                          (980, 1180, 22, LIME, 10), (60, 1250, 16, BLUE, 60), (700, 260, 16, LIME, -40), (930, 1600, 20, BLUE, 25)])
S = {}
# 1 — анонс и честность
S[1] = page(f"""
{CONF}
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <span class="chip" style="background:var(--ink);color:#fff">🎉 новости клуба</span>
 <h1 style="margin-top:36px;font-size:90px">Ура, третья встреча клуба готова!</h1>
 <div class="sub" style="margin-top:26px">Тема деликатная )</div>
</div>
<div class="abs card" style="left:80px;right:80px;top:900px;padding:40px 44px;transform:rotate(-1.5deg)">
 <div class="hand" style="font-size:60px;color:var(--blue);line-height:1">о чём попросим вас</div>
 <div style="font-size:52px;font-weight:800;margin-top:14px">Максимальной честности</div>
 <div style="font-size:36px;line-height:1.35;margin-top:18px;font-weight:500">Без стыда и неловкости. Мы перечитали исследования: почти всё, о чём неудобно говорить вслух, <span class="mark">объясняется наукой</span>, а не тем, что с вами что-то не так.</div>
</div>
<div class="hand abs" style="left:110px;top:1470px;font-size:58px;transform:rotate(-2deg)">здесь можно говорить как есть 🤍</div>
""", "soft")

# 2 — мем
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:190px;top:320px;width:700px;background:#fff;padding:18px;box-shadow:0 22px 40px rgba(20,21,28,.22);transform:rotate(-1.5deg)">
 <img src="meme-twobuttons-2.jpg" style="display:block;width:664px"></div>
<div class="tape" style="left:445px;top:302px;transform:rotate(-5deg)"></div>
""", "cream")

# 3 — анонс спикера-сексолога + место под опрос
BUBBLES = f"""<svg width="420" height="300" viewBox="0 0 210 150" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round" stroke-linecap="round">
<path d="M18 22h104a14 14 0 0 1 14 14v40a14 14 0 0 1-14 14H58l-24 20v-20H18A14 14 0 0 1 4 76V36a14 14 0 0 1 14-14z" fill="{PINK}"/>
<path d="M150 56h42a14 14 0 0 1 14 14v34a14 14 0 0 1-14 14h-8v18l-20-18h-14a14 14 0 0 1-14-14V70" fill="{LIME}"/>
<circle cx="44" cy="56" r="6" fill="{INK}"/><circle cx="70" cy="56" r="6" fill="{INK}"/><circle cx="96" cy="56" r="6" fill="{INK}"/>
</svg>"""
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <div class="hand" style="font-size:64px;color:var(--lime)">и ещё новость</div>
 <h1 style="font-size:100px;margin-top:12px;color:#fff">Третья встреча будет с&nbsp;<span style="color:var(--pink)">сексологом</span></h1>
</div>
<div class="abs sticker" style="left:560px;top:820px;transform:rotate(6deg)">{BUBBLES}</div>
<div class="abs" style="left:80px;top:1180px">
 <div style="font-family:Unbounded;font-weight:800;font-size:84px;color:#fff">Что думаете?</div>
</div>
""", "blue")

# 4 — почему сексолог
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <div class="hand" style="font-size:62px;color:var(--blue)">почему именно сексолог?</div>
 <h1 style="font-size:84px;margin-top:10px">Потому что желание — это не только гормоны</h1>
</div>
<div class="abs card" style="left:80px;right:80px;top:820px;padding:36px 40px;transform:rotate(-1deg)">
 <div style="font-size:36px;line-height:1.35;font-weight:500">Психолог-сексолог Карен Герни («Mind The Gap») пишет: желание — не влечение, которое просто «есть» или «нет». Оно зависит от <span class="mark">усталости, отношений, привычных сценариев</span> и от того, сколько места в голове занимают дела.</div>
</div>
<div class="abs" style="left:80px;right:80px;top:1300px;display:flex;flex-wrap:wrap;gap:16px">
 <span class="chip" style="background:var(--pink)">усталость</span><span class="chip" style="background:var(--lime)">обиды</span>
 <span class="chip" style="background:#fff">тело после родов</span><span class="chip" style="background:var(--pale)">«надо» вместо «хочу»</span>
</div>
""", "cream")

# 5 — зарисовка «объятия без продолжения»
S[5] = page(f"""
{LOGO}
<div class="abs" style="left:60px;right:60px;top:320px;height:1000px;border-radius:40px;overflow:hidden;box-shadow:0 18px 40px rgba(20,21,28,.18)">
 <img src="illo-hug.png" style="position:absolute;left:0;top:-120px;width:960px"></div>
<div class="abs" style="left:80px;right:80px;top:1360px">
 <h1 style="font-size:66px">Когда избегаешь даже объятий: вдруг он решит, что это намёк</h1>
</div>
""", "pinkbg")

# 6 — разрыв в оргазмах
def bar(y, label, pct, col):
    return (f'<div class="abs" style="left:80px;right:80px;top:{y}px"><div style="display:flex;justify-content:space-between;font-size:36px;font-weight:700;color:#fff"><span>{label}</span><span>{pct}%</span></div>'
            f'<div style="margin-top:14px;height:70px;border-radius:20px;background:rgba(255,255,255,.12)"><div style="width:{pct}%;height:100%;border-radius:20px;background:{col}"></div></div></div>')
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:78px;color:#fff">Дело не в «сложном» женском теле</h1>
</div>
{bar(640, "Наедине с собой: женщины", 95, LIME)}
{bar(820, "В паре с мужчиной: мужчины", 95, PALE)}
{bar(1000, "В паре с мужчиной: женщины", 65, PINK)}
<div class="abs" style="left:80px;right:80px;top:1220px;font-size:36px;line-height:1.35;color:#fff;font-weight:500">Наедине с собой женщины приходят к оргазму так же легко, как мужчины. Разница появляется в паре — значит, дело в том, <b style="color:var(--lime)">как устроен секс</b>, а не в нас.</div>
<div class="abs" style="left:80px;right:80px;top:1520px;font-size:23px;color:rgba(255,255,255,.55)">Обычно или всегда доходят до оргазма. Данные исследований из книги Карен Герни «Mind The Gap»</div>
""", "dark")

# 7 — какая история ваша (опрос добавит SMM)
S[7] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <div class="hand" style="font-size:62px;color:var(--blue)">честно-честно</div>
 <h1 style="font-size:100px;margin-top:10px">Какая история ваша?</h1>
</div>
<div class="abs pl" style="left:90px;top:760px;background:var(--pink);transform:rotate(-3deg)">желания почти нет</div>
<div class="abs pl" style="left:330px;top:900px;background:var(--lime);transform:rotate(2deg)">удовольствия мало</div>
<div class="abs pl" style="left:130px;top:1040px;background:#fff;transform:rotate(-1deg)">не получается об этом поговорить</div>
""", "soft")

# 8 — вопрос сексологу + тизер
S[8] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <h1 style="font-size:88px">Что бы вы спросили у&nbsp;сексолога?</h1>
 <div class="sub" style="margin-top:24px">Соберём ваши вопросы и разберём самые частые на встрече. Имена не публикуем</div>
</div>
{arrow(BLUE, "left:760px;top:900px;transform:rotate(40deg)")}
<div class="hand abs" style="left:90px;top:1460px;font-size:56px;color:var(--blue);transform:rotate(-2deg)">скоро расскажем, кто она и когда встреча 👀</div>
""", "lime")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
