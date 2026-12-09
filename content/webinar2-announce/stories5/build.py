"""Сторис «Подарите встречу» к вебинару 02, 1080x1920.
Рамка бренда (цвета, Golos/Unbounded, логотип) + стикеры с белой обводкой, скотч, полароид,
рукописные пометки (Caveat), курсив (Lora). Слайды 1 и 3 анимированы (render.mjs -> mp4).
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

GIFT = f"""<svg width="560" height="560" viewBox="0 0 280 280" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="40" y="120" width="200" height="140" rx="14" fill="{LIME}"/>
<rect x="28" y="88" width="224" height="46" rx="12" fill="{LIME}"/>
<rect x="122" y="88" width="36" height="172" fill="{PINK}"/>
<path d="M140 88c-24-46-78-50-74-18 3 22 52 20 74 18zM140 88c24-46 78-50 74-18-3 22-52 20-74 18z" fill="{PINK}"/>
<circle cx="140" cy="86" r="12" fill="{PINK}"/></svg>"""
TAG = """<div class="abs" style="left:640px;top:1410px;transform:rotate(9deg);background:#fff;border:6px solid #14151C;border-radius:22px 22px 22px 22px;padding:22px 30px 22px 54px;box-shadow:0 14px 26px rgba(0,0,0,.18)">
<i style="position:absolute;left:18px;top:50%;width:18px;height:18px;margin-top:-9px;border-radius:50%;border:5px solid #14151C"></i>
<div class="hand" style="font-size:58px;line-height:1">для мамы 💗</div>
<div style="font-size:26px;font-weight:700;margin-top:6px">29 октября · онлайн</div></div>"""

CONF = "".join(
    f'<i class="abs" style="left:{x}px;top:-60px;width:{s}px;height:{s*1.6:.0f}px;border-radius:6px;background:{c};animation:fall {d}s linear {dl}s infinite"></i>'
    for x, s, c, d, dl in [(90, 22, PINK, 3.2, 0), (230, 18, BLUE, 2.8, .6), (380, 24, LIME, 3.6, 1.1), (520, 16, PINK, 2.6, .3),
                           (700, 22, BLUE, 3.0, 1.4), (860, 20, LIME, 3.4, .8), (980, 18, PINK, 2.9, 1.9), (160, 16, LIME, 3.1, 2.2),
                           (620, 18, PINK, 3.3, 2.5), (930, 24, BLUE, 2.7, .1)])

S = {}
# 1 — подарок
S[1] = page(f"""
<div class="abs" style="inset:0;overflow:hidden;top:600px">{CONF}</div>
{LOGO}
<div class="abs" style="left:80px;right:80px;top:340px">
 <span class="chip" style="background:var(--ink);color:#fff">🎁 идея подарка</span>
 <h1 style="margin-top:40px;font-size:86px">Подарите <span style="position:relative;display:inline-block">маме{circle(250, 120, PINK, 9, style="left:-16px;top:-12px;width:calc(100% + 32px)")}</span> час с врачом‑гинекологом</h1>
 <div class="serif" style="font-size:56px;margin-top:26px;color:var(--blue)">доказательной медицины</div>
 <div class="card" style="margin-top:44px;display:flex;gap:24px;align-items:center;padding:28px 32px;transform:rotate(-1.5deg)">
  <img src="logo.png" style="flex:none;width:84px;height:84px;border-radius:22px">
  <div><div style="font-weight:800;font-size:36px">Встреча № 02 Биохакинг‑клуба Miranna</div>
  <div style="font-size:29px;margin-top:6px;color:#545766">Одна тема, один врач и ваши вопросы в прямом эфире</div></div>
 </div>
</div>
<div class="abs sticker" style="left:150px;top:1080px;animation:wob 2.4s ease-in-out infinite">{GIFT}</div>
{TAG}
""", "soft")

# 2 — бабушки
S[2] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:84px">Наши бабушки проходили это <span class="serif" style="font-weight:600;letter-spacing:0">молча</span> и&nbsp;терпели</h1>
</div>
<div class="abs" style="left:110px;top:680px;width:500px;transform:rotate(-5deg);background:#fff;padding:24px 24px 96px;box-shadow:0 22px 40px rgba(60,40,20,.25)">
 <img src="vintage-1958.jpg" style="display:block;width:452px;height:500px;object-fit:cover;object-position:center 20%;filter:sepia(.55) contrast(1.05)">
 <div class="hand abs" style="left:28px;bottom:22px;font-size:44px;color:#3a332c">1958 · «терпи, это возраст»</div>
</div>
<div class="tape" style="left:270px;top:655px;transform:rotate(-8deg)"></div>
<div class="abs" style="left:650px;top:900px;width:360px;transform:rotate(4deg)">
 <div class="hand" style="font-size:64px;line-height:1.05;color:var(--blue)">а теперь можно иначе</div>
</div>
{arrow(BLUE, "left:700px;top:1100px;transform:rotate(80deg)")}
<div class="abs card" style="left:80px;right:80px;top:1400px;padding:34px 40px">
 <div style="font-size:40px;line-height:1.28;font-weight:600">Понимать, что происходит с телом, и <span class="mark">спокойно обсудить это с врачом</span>. Неважно, начинается это у мамы только сейчас или идёт уже не первый год.</div>
</div>
""", "cream")

# 3 — мифы
MYTHS = [("Гормоны вызывают рак груди?", PINK, INK, 80, 690, -3),
         ("А тромбозы?", LIME, INK, 560, 825, 5),
         ("От гормонов поправляются?", "#fff", INK, 110, 960, 2),
         ("Если начать, потом не слезешь?", BLUE, "#fff", 200, 1095, -3),
         ("Если менопауза давно, уже поздно?", PINK, INK, 90, 1230, 3),
         ("Фитоэстрогены — то же самое,<br>только безопаснее?", LIME, INK, 160, 1365, -2)]
PL = "".join(
    f'<div class="pl" style="left:{x}px;top:{y}px;background:{bg};color:{fg};--r:rotate({r}deg);transform:rotate({r}deg);animation:pop .55s cubic-bezier(.3,1.4,.5,1) {0.35 + i * 0.35:.2f}s both">{t}</div>'
    for i, (t, bg, fg, x, y, r) in enumerate(MYTHS))
S[3] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:96px">Разберём <span style="color:var(--lime)">эти мифы</span></h1>
</div>
{PL}
<div class="abs" style="left:80px;right:80px;top:1585px;display:flex;align-items:center;gap:22px">
 <span class="hand" style="font-size:66px;color:var(--lime);animation:blink 1.6s ease-in-out 2.6s infinite">честно и по исследованиям</span>
</div>
""", "dark")

# 4 — симптомы
def badge(svg, label, x, y, r, bg):
    return (f'<div class="abs sticker" style="left:{x}px;top:{y}px;transform:rotate({r}deg);width:270px;height:270px;border-radius:50%;background:{bg};display:grid;place-items:center">'
            f'<div style="text-align:center">{svg}<div style="font-weight:800;font-size:34px;margin-top:6px;color:{INK}">{label}</div></div></div>')
FLAME = f'<svg width="110" height="110" viewBox="0 0 48 48" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"><path d="M24 44c-9 0-15-6-15-14 0-9 8-13 9-22 6 4 8 9 7 14 3-2 4-5 4-8 5 4 10 10 10 16 0 8-6 14-15 14z" fill="{PINK}"/></svg>'
MOON = f'<svg width="110" height="110" viewBox="0 0 48 48" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"><path d="M34 34A16 16 0 0 1 18 8a16 16 0 1 0 22 22 16 16 0 0 1-6 4z" fill="{PALE}"/><path d="M36 10v6M33 13h6" stroke-linecap="round"/></svg>'
DROP = f'<svg width="110" height="110" viewBox="0 0 48 48" fill="none" stroke="{INK}" stroke-width="3.5" stroke-linejoin="round"><path d="M24 5C18 15 11 22 11 30a13 13 0 0 0 26 0c0-8-7-15-13-25z" fill="{PINK}"/></svg>'
S[4] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="hand" style="font-size:64px;color:var(--lime)">а ещё на встрече:</div>
 <h1 style="font-size:84px;margin-top:10px">Приливы, бессонница, необычные кровотечения</h1>
</div>
{badge(FLAME, "приливы", 90, 900, -6, W)}
{badge(MOON, "сон", 410, 840, 5, LIME)}
{badge(DROP, "кровотечения", 720, 920, -3, W)}
<div class="abs" style="left:80px;right:80px;top:1290px">
 <div class="sub" style="color:#fff">Что может за ними стоять и <b style="color:var(--lime)">когда не стоит откладывать визит к&nbsp;врачу</b></div>
</div>
""", "blue")

# 5 — МГТ
def row(n, t, bg):
    return (f'<div class="card" style="display:flex;gap:28px;align-items:center;padding:30px 34px">'
            f'<div style="flex:none;width:86px;height:86px;border-radius:24px;background:{bg};display:grid;place-items:center;font-family:Unbounded;font-weight:800;font-size:38px">{n}</div>'
            f'<div style="font-size:40px;font-weight:700;line-height:1.2">{t}</div></div>')
S[5] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:78px">Менопаузальная гормональная терапия</h1>
 <div style="display:flex;align-items:center;gap:20px;margin-top:22px">
  <span class="chip" style="background:var(--ink);color:#fff;font-family:Unbounded;font-size:38px">МГТ</span>
  <span class="serif" style="font-size:62px;color:var(--blue)">по‑взрослому</span>
 </div>
</div>
<div class="abs" style="left:80px;right:80px;top:870px;display:flex;flex-direction:column;gap:22px">
 {row("01", "Когда её стоит обсудить с врачом", LIME)}
 {row("02", "Чем системная терапия отличается от местной", PINK)}
 {row("03", "Какие есть альтернативы и ограничения", PALE)}
</div>
<div class="hand abs" style="left:560px;top:1440px;font-size:58px;color:var(--blue);transform:rotate(-4deg)">без «всем подряд»</div>
{squiggle(330, BLUE, "left:560px;top:1505px;transform:rotate(-4deg)")}
""", "pinkbg")

# 6 — кости, мышцы, обследования
BONE = f'<svg width="300" height="150" viewBox="0 0 200 100" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round"><path d="M42 30a16 16 0 1 0-12 26 16 16 0 1 0 22 18l96 0a16 16 0 1 0 22-18 16 16 0 1 0-12-26 16 16 0 0 0-22 12H64a16 16 0 0 0-22-12z" fill="#fff"/></svg>'
BELL = f'<svg width="230" height="250" viewBox="0 0 230 250" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"><path d="M70 92c-6-44 16-70 45-70s51 26 45 70" stroke-width="20"/><path d="M70 92c-6-44 16-70 45-70s51 26 45 70" stroke="#fff" stroke-width="6"/><circle cx="115" cy="160" r="78" fill="{BLUE}"/><text x="115" y="176" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="40" fill="#fff" stroke="none">кг</text></svg>'
S[6] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <div class="hand" style="font-size:64px">и то, что важно уже сейчас:</div>
 <h1 style="font-size:84px;margin-top:10px">Как сохранить кости и&nbsp;мышцы</h1>
</div>
<div class="abs sticker" style="left:120px;top:780px;transform:rotate(-12deg)">{BONE}</div>
<div class="abs sticker" style="left:640px;top:720px;transform:rotate(8deg)">{BELL}</div>
<div class="abs card" style="left:80px;right:80px;top:1130px">
 <div style="font-size:42px;font-weight:800">Какие обследования правда нужны</div>
 <div style="display:flex;flex-direction:column;gap:14px;margin-top:22px;font-size:38px;font-weight:600">
  <div><span style="color:#C0392B;font-weight:800">✗</span> <s style="text-decoration-thickness:4px;color:#7B7E8C">сдать всё подряд «на гормоны»</s></div>
  <div><span style="color:#1E7A4A;font-weight:800">✓</span> только то, что нужно именно ей</div>
 </div>
</div>
""", "lime")

# 7 — как подарить
STEP = lambda n, t: (f'<div style="display:flex;gap:22px;align-items:center"><div style="flex:none;width:70px;height:70px;border-radius:50%;background:var(--lime);display:grid;place-items:center;font-family:Unbounded;font-weight:800;font-size:32px">{n}</div>'
                     f'<div style="font-size:38px;font-weight:700;line-height:1.2">{t}</div></div>')
S[7] = page(f"""
{LOGO}
<div class="abs" style="left:80px;right:80px;top:330px">
 <h1 style="font-size:96px">Как подарить</h1>
</div>
<div class="abs" style="left:80px;width:560px;top:520px;display:flex;flex-direction:column;gap:30px">
 {STEP(1, "Оплатите участие")}
 {STEP(2, "Перешлите ей ссылку на Zoom из письма")}
 {STEP(3, "Запись тоже останется у неё")}
</div>
<img class="abs sticker" src="cut-2w.png" style="right:-230px;top:700px;height:860px">
<div class="abs" style="left:90px;top:1070px;transform:rotate(-5deg);background:#fff;border-radius:24px;padding:20px 28px;box-shadow:0 12px 24px rgba(0,0,0,.14)">
 <div style="font-weight:800;font-size:36px">Валерия Метальникова</div>
 <div style="font-size:26px;margin-top:4px;color:#545766">врач‑гинеколог, клиника «Наше время»</div>
</div>
<div class="hand abs" style="left:90px;top:1240px;width:480px;font-size:68px;line-height:1;color:var(--blue);transform:rotate(-3deg)">или приходите<br>вместе 💗</div>
<div class="abs chip" style="left:80px;top:1440px;background:var(--ink);color:#fff">29 октября · 18:30 МСК</div>
""", "soft")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
