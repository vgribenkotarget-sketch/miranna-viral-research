"""Прогрев к вебинару 03 (желание в паре), выход 1: тема, без анонса. 1080x1920, система stories5.
Источники: PRESIDE (Shifren et al., 2008, 31 581 женщина); модель Басон (2000);
Harris, Gormezano, van Anders, Archives of Sexual Behavior, 2022 (677 + 396 женщин с детьми, корреляция).
Слайды 1 и 5 анимированы (render.mjs -> mp4).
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


HEARTBAT = f"""<svg width="420" height="300" viewBox="0 0 210 150" fill="none" stroke="{INK}" stroke-width="5" stroke-linejoin="round">
<rect x="8" y="22" width="176" height="106" rx="22" fill="#fff"/><rect x="184" y="56" width="18" height="38" rx="6" fill="{INK}"/>
<rect x="22" y="36" width="30" height="78" rx="10" fill="{PINK}" stroke="none" style="animation:blink 1.1s ease-in-out infinite"/>
<path d="M118 108c-30-20-46-34-46-52 0-12 9-20 20-20 10 0 18 7 26 16 8-9 16-16 26-16 11 0 20 8 20 20 0 18-16 32-46 52z" fill="{PINK}"/>
</svg>"""
S = {}
# 1 — хук
S[1] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <span class="chip" style="background:var(--ink);color:#fff">💬 поговорим честно</span>
 <h1 style="margin-top:40px;font-size:96px">Любите, но&nbsp;секса <span style="position:relative;display:inline-block">не&nbsp;хочется?{squiggle(470, PINK, "left:0;bottom:-26px;width:100%")}</span></h1>
</div>
<div class="abs sticker" style="left:330px;top:860px;transform:rotate(-6deg);animation:wob 2.6s ease-in-out infinite">{HEARTBAT}</div>
<div class="hand abs" style="left:110px;top:1210px;font-size:66px;line-height:1.05;color:var(--blue);transform:rotate(-3deg)">спойлер: с вами всё в порядке</div>
<div class="hand abs" style="left:600px;top:1360px;font-size:52px;color:#545766;transform:rotate(3deg)">голосуйте ↓</div>
""", "soft")

# 2 — 4 из 10 и 1 из 10
def dots(n_on, color):
    return "".join(f'<i style="display:inline-block;width:62px;height:62px;border-radius:50%;margin:0 8px;background:{color if k < n_on else "rgba(255,255,255,.14)"}"></i>' for k in range(10))
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div style="font-family:Unbounded;font-weight:800;font-size:150px;line-height:.95;color:var(--lime);letter-spacing:-.03em">4 из 10</div>
 <div class="sub" style="color:#fff;margin-top:16px">женщин отмечают у себя низкое желание</div>
 <div style="margin-top:30px">{dots(4, LIME)}</div>
 <div style="font-family:Unbounded;font-weight:800;font-size:150px;line-height:.95;color:var(--pink);letter-spacing:-.03em;margin-top:90px">1 из 10</div>
 <div class="sub" style="color:#fff;margin-top:16px">переживает из-за этого</div>
 <div style="margin-top:30px">{dots(1, PINK)}</div>
</div>
<div class="hand abs" style="left:80px;right:80px;top:1340px;font-size:58px;line-height:1.08;color:#fff">низкое желание — не всегда проблема. Проблема — когда из-за него плохо</div>
<div class="abs" style="left:80px;top:1530px;font-size:24px;color:rgba(255,255,255,.55)">Исследование PRESIDE, больше 31 000 женщин, 2008</div>
""", "dark")

# 3 — отвечающее желание
def flow(label, a, b, bg, fg):
    return (f'<div style="margin-top:26px"><div class="hand" style="font-size:52px;color:{fg}">{label}</div>'
            f'<div style="display:flex;align-items:center;gap:22px;margin-top:10px">'
            f'<div class="pl" style="position:static;background:{bg};color:{INK};box-shadow:none">{a}</div>'
            f'<div style="font-size:70px;font-weight:800;color:#fff">→</div>'
            f'<div class="pl" style="position:static;background:#fff;color:{INK};box-shadow:none">{b}</div></div></div>')
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:84px">В кино желание вспыхивает само</h1>
 <div class="sub" style="margin-top:24px;color:#fff">А у многих женщин оно устроено иначе</div>
</div>
<div class="abs" style="left:80px;right:80px;top:760px">
 {flow("как в кино:", "желание", "близость", PALE, "#fff")}
 {flow("как часто бывает в жизни:", "близость", "желание", LIME, "var(--lime)")}
</div>
<div class="abs card" style="left:80px;right:80px;top:1230px;padding:30px 36px;color:var(--ink)">
 <div style="font-size:37px;line-height:1.3;font-weight:600">Врач и исследовательница Розмари Басон описала это ещё в 2000 году: желание может появляться <span class="mark">уже в процессе</span> — от прикосновений, тепла, расслабления. И это вариант нормы.</div>
</div>
""", "blue")

# 4 — опрос
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <div class="hand" style="font-size:66px;color:var(--blue)">интересно узнать</div>
 <h1 style="font-size:100px;margin-top:10px">А как у&nbsp;вас чаще?</h1>
</div>
<div class="abs pl" style="left:90px;top:780px;background:var(--pink);transform:rotate(-3deg)">желание приходит само</div>
<div class="abs pl" style="left:300px;top:930px;background:var(--lime);transform:rotate(3deg)">появляется уже в процессе</div>
<div class="abs pl" style="left:140px;top:1080px;background:#fff;transform:rotate(-2deg)">по-разному</div>
{arrow(BLUE, "left:760px;top:1150px;transform:rotate(30deg)")}
<div class="hand abs" style="left:520px;top:1330px;font-size:52px;color:#545766">опрос здесь ↓</div>
""", "cream")

# 5 — ментальная нагрузка
TODO = ["купить молоко", "записать ребёнка к врачу", "подарок свекрови", "оплатить кружок", "что на ужин?", "носки на зиму", "позвонить маме"]
TD = "".join(
    f'<div style="display:flex;gap:18px;align-items:center;font-size:34px;font-weight:600;animation:pop .45s cubic-bezier(.3,1.4,.5,1) {0.3 + i * 0.3:.2f}s both;--r:rotate(0deg)">'
    f'<span style="flex:none;width:38px;height:38px;border-radius:10px;border:4px solid {INK}"></span>{t}</div>' for i, t in enumerate(TODO))
S[5] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:82px">Сложно хотеть, когда в&nbsp;голове список из&nbsp;40&nbsp;дел</h1>
</div>
<div class="abs card" style="left:120px;width:600px;top:720px;transform:rotate(-2deg);display:flex;flex-direction:column;gap:14px;padding:30px 34px">
 <div class="hand" style="font-size:48px;color:var(--blue)">не забыть:</div>{TD}
</div>
<div class="abs sticker" style="left:740px;top:820px;width:230px;height:230px;border-radius:50%;background:{PINK};display:grid;place-items:center;transform:rotate(8deg)">
 <div style="text-align:center;font-weight:800;font-size:34px;line-height:1.1">и ещё<br>33 пункта</div></div>
<div class="abs" style="left:80px;right:80px;top:1290px">
 <div style="font-size:36px;line-height:1.3;font-weight:600">В исследовании 2022 года (больше 1 000 мам) чем больше домашних дел было на женщине, тем ниже было её желание к партнёру. Она начинала видеть в нём ещё одного, о ком нужно заботиться.</div>
 <div class="hand" style="font-size:50px;margin-top:16px">это про роли, а не про лень</div>
</div>
""", "lime")

# 6 — вопрос + тизер
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:88px">Желанию нужны условия, а&nbsp;не&nbsp;сила воли</h1>
 <div class="sub" style="margin-top:26px">Если желания стало меньше, это не значит, что с вами или с отношениями что-то не так</div>
</div>
<div class="abs card" style="left:80px;right:80px;top:900px;padding:34px 40px;transform:rotate(-1.5deg)">
 <div style="font-size:42px;font-weight:800">Что больше всего мешает хотеть?</div>
 <div style="font-size:30px;color:#545766;margin-top:10px">усталость, обиды, тело после родов, «нет сил на разговор»… напишите, прочитаем каждый ответ</div>
</div>
{arrow(BLUE, "left:780px;top:1110px;transform:rotate(40deg)")}
<div class="hand abs" style="left:90px;top:1440px;font-size:58px;color:var(--blue);transform:rotate(-2deg)">скоро разберём это со специалистом 👀</div>
""", "pinkbg")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
