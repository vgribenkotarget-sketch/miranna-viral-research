"""Сторис-квиз «Угадайте цифры» по исследованию Weizmann Institute (Nature Medicine, 12.10.2026), вебинар 02, 1080x1920.
Безопасные зоны: верх 230px и низ 340px не заняты важным текстом. Пустые места оставлены под стикеры."""
import pathlib
HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()
CSS = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--blue:#3D6AE8;--pale:#D6E2FC;--pink:#FDB8F6;--lime:#D4FF3A;--bg:#F5F7FD}
html,body{width:1080px;height:1920px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);background:var(--bg);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
body.dark{background:var(--ink);color:#fff} body.blue{background:var(--blue);color:#fff}
body.soft{background:linear-gradient(170deg,#F7F6F3 0%,#ECEAF9 50%,#DCE3FB 100%)}
.pad{position:absolute;left:80px;right:80px;top:230px}
.brand{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono',monospace;font-size:24px;letter-spacing:.2em;color:var(--blue)}
.dark .brand,.blue .brand{color:#fff}
.brand img{width:54px;height:54px;border-radius:14px}
h1{margin-top:50px;font-weight:800;font-size:96px;line-height:1.0;letter-spacing:-.035em}
h1 em{font-style:normal;color:var(--blue)} .dark h1 em,.blue h1 em{color:var(--lime)}
.sub{margin-top:34px;font-size:44px;line-height:1.3;font-weight:500;color:#2A2C38}
.dark .sub{color:#C9CCDA} .blue .sub{color:#E6ECFF}
.sub b{font-weight:800;color:inherit}
.hint{position:absolute;left:80px;right:80px;font-size:34px;font-weight:600;opacity:.75;text-align:center}
.row{display:flex;gap:26px;align-items:center;background:#fff;color:var(--ink);border-radius:32px;padding:30px 34px;font-size:42px;font-weight:600;line-height:1.2}
.row i{flex:none;width:60px;height:60px;border-radius:18px;background:var(--lime);display:grid;place-items:center;font-style:normal;font-family:'Unbounded',sans-serif;font-weight:800;font-size:28px}
.col{display:flex;flex-direction:column;gap:20px}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.05em;line-height:.9;color:var(--lime)}
"""
LOGO = '<div class="brand"><img src="logo.png"><span>MIRANNA · БИОХАКИНГ-КЛУБ</span></div>'
def page(body, cls=""):
    return f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><style>{FONTS}{CSS}</style></head><body class='{cls}'>{body}</body></html>"



CSS2 = """
.pill{display:inline-block;margin-top:48px;font-family:'JetBrains Mono',monospace;font-size:26px;letter-spacing:.14em;text-transform:uppercase;padding:14px 26px;border-radius:999px;background:var(--lime);color:var(--ink);font-weight:700}
.n{font-family:'Unbounded',sans-serif;font-weight:800;font-size:40px;opacity:.55;margin-top:34px}
.st{margin-top:20px;font-weight:800;font-size:86px;line-height:1.03;letter-spacing:-.035em}
.ans{display:grid;grid-template-columns:76px 170px 1fr;gap:18px;align-items:center;background:#fff;color:var(--ink);border-radius:30px;padding:20px 24px}
.ans .ic2{width:76px;height:76px;border-radius:20px;background:var(--bg);display:grid;place-items:center}
.ans b{font-family:'Unbounded',sans-serif;font-size:24px;font-weight:800;border-radius:14px;padding:10px 0;text-align:center}
.ans b.m{background:var(--pink)} .ans b.p{background:var(--lime)}
.ans p{font-size:30px;line-height:1.26}
.ans p i{font-style:normal;font-weight:800}
.art{position:absolute;left:0;right:0;display:flex;justify-content:center}
.btns{display:flex;gap:24px;justify-content:center}
.btns div{width:250px;height:250px;border-radius:60px;display:grid;place-items:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:44px}
body.lime{background:var(--lime)}
body.pinkbg{background:#FBE3F8}
"""
def pg(b, cls=""):
    return page(b, cls).replace("</style>", CSS2 + "</style>", 1)
INK, BLUE, LIME, PINK, W = "#14151C", "#3D6AE8", "#D4FF3A", "#FDB8F6", "#fff"
CSS2 += """
.q{display:flex;gap:16px;margin-top:40px}
.q span{flex:1;text-align:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:34px;padding:26px 0;border-radius:26px;background:#fff;color:var(--ink);border:4px solid var(--ink)}
.tile{background:#1F2130;border-radius:30px;padding:26px 20px;display:flex;flex-direction:column;align-items:center;gap:14px;font-size:30px;font-weight:700}
.src{position:absolute;left:80px;right:80px;font-size:24px;line-height:1.35;opacity:.6}
"""

# ── иллюстрации
TUBES = f"""<svg width="640" height="520" viewBox="0 0 320 260" fill="none" stroke="{W}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="20" y="150" width="210" height="26" rx="8" fill="#2C2F42"/>
<g><path d="M50 40v150a18 18 0 0 0 36 0V40" fill="#2C2F42"/><path d="M50 120h36v70a18 18 0 0 1-36 0z" fill="{LIME}" stroke="none"/><path d="M50 40v150a18 18 0 0 0 36 0V40M44 40h48"/></g>
<g><path d="M107 40v150a18 18 0 0 0 36 0V40" fill="#2C2F42"/><path d="M107 90h36v100a18 18 0 0 1-36 0z" fill="{PINK}" stroke="none"/><path d="M107 40v150a18 18 0 0 0 36 0V40M101 40h48"/></g>
<g><path d="M164 40v150a18 18 0 0 0 36 0V40" fill="#2C2F42"/><path d="M164 140h36v50a18 18 0 0 1-36 0z" fill="{BLUE}" stroke="none"/><path d="M164 40v150a18 18 0 0 0 36 0V40M158 40h48"/></g>
<circle cx="240" cy="160" r="46" fill="{INK}" stroke-width="9"/><path d="M272 194l34 34" stroke-width="14"/>
<text x="240" y="178" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="50" fill="{LIME}" stroke="none">?</text></svg>"""

def person(x, y, c):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{c}"/><path d="M{x-18} {y+40}a18 18 0 0 1 36 0z" fill="{c}"/>'
CROWD = '<svg width="900" height="330" viewBox="0 0 450 165">' + "".join(
    person(25 + 50 * c, 20 + 55 * r, LIME if (r, c) == (1, 4) else "#fff") for r in range(3) for c in range(9)) + "</svg>"

DROP = f"""<svg width="460" height="540" viewBox="0 0 230 270" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M115 15C80 70 35 115 35 165a80 80 0 0 0 160 0c0-50-45-95-80-150z" fill="{W}"/>
<path d="M50 175h35l14-32 20 60 16-42 10 14h35" stroke="{BLUE}" stroke-width="8"/>
<text x="115" y="100" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="30" fill="{INK}" stroke="none">90</text></svg>"""

HOURGLASS = f"""<svg width="420" height="560" viewBox="0 0 210 280" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round" stroke-linecap="round">
<path d="M30 20h150M30 260h150"/>
<path d="M45 20c0 70 60 85 60 120s-60 50-60 120h120c0-70-60-85-60-120s60-50 60-120z" fill="{W}"/>
<path d="M68 50h74c-8 30-37 45-37 60-0-15-29-30-37-60z" fill="{BLUE}" stroke="none"/>
<path d="M60 248c10-35 45-50 45-50s35 15 45 50z" fill="{PINK}" stroke="none"/>
<path d="M105 130v60" stroke="{BLUE}" stroke-width="5" stroke-dasharray="3 10"/></svg>"""

TIMELINE = f"""<svg width="920" height="420" viewBox="0 0 460 210" fill="none" stroke-linecap="round">
<path d="M30 100H430" stroke="{INK}" stroke-width="5"/>
<path d="M30 100H400" stroke="{BLUE}" stroke-width="12"/>
<circle cx="30" cy="100" r="16" fill="{LIME}" stroke="{INK}" stroke-width="5"/>
<circle cx="190" cy="100" r="16" fill="{PINK}" stroke="{INK}" stroke-width="5"/>
<circle cx="420" cy="100" r="20" fill="{INK}"/>
<g font-family="Golos Text" font-weight="800" fill="{INK}" font-size="22">
<text x="12" y="62">−15 лет</text>
<text x="12" y="146" font-size="19" font-weight="600">снижается</text><text x="12" y="168" font-size="19" font-weight="600">АМГ</text>
<text x="190" y="62" text-anchor="middle">−12 лет</text>
<text x="190" y="146" text-anchor="middle" font-size="19" font-weight="600">меняется</text><text x="190" y="168" text-anchor="middle" font-size="19" font-weight="600">эстрадиол</text>
<text x="440" y="62" text-anchor="end">менопауза</text>
<text x="230" y="204" text-anchor="middle" font-size="20" fill="{BLUE}">время, чтобы подготовиться</text></g></svg>"""

def ic(p, c=W): return f'<svg width="84" height="84" viewBox="0 0 48 48" fill="none" stroke="{c}" stroke-width="3.5" stroke-linecap="round" stroke-linejoin="round">{p}</svg>'
I_BONE = ic('<path d="M14 18l16 16"/><path d="M14 18a4 4 0 1 1-4-4 4 4 0 1 1 4-4 4 4 0 0 1 4 4l16 16a4 4 0 0 1 4 4 4 4 0 1 1-4 4 4 4 0 1 1-4 4 4 4 0 0 1-4-4L14 18z" stroke-width="0" fill="none"/><path d="M12 9a4 4 0 0 0-5 5 4 4 0 0 0 2 7 4 4 0 0 0 6-1l13 13a4 4 0 0 0 1 6 4 4 0 0 0 7-2 4 4 0 0 0 5-5 4 4 0 0 0-2-7 4 4 0 0 0-6 1L20 15a4 4 0 0 0-1-6 4 4 0 0 0-7 0z"/>', LIME)
I_LIVER = ic('<path d="M6 18c0-7 10-10 22-10 9 0 14 4 14 9 0 9-12 9-18 17-3 4-8 4-11 0C9 29 6 25 6 18z"/>', PINK)
I_KIDNEY = ic('<path d="M26 10c-9-5-19 2-19 14s10 19 19 14c4-2 3-7 0-9-3-2-3-7 0-10 3-2 4-7 0-9z"/><path d="M28 24h12"/>', "#8FB0FF")
I_CHOL = ic('<path d="M24 41S7 31 7 19a9 9 0 0 1 17-4 9 9 0 0 1 17 4c0 12-17 22-17 22z"/><path d="M14 22h6l3-5 4 10 3-5h4"/>', LIME)

BUBBLES = f"""<svg width="660" height="440" viewBox="0 0 330 220" fill="none" stroke="{W}" stroke-width="5" stroke-linejoin="round">
<path d="M20 20h220a20 20 0 0 1 20 20v50a20 20 0 0 1-20 20H70l-30 26v-26H20a20 20 0 0 1-20-20V40a20 20 0 0 1 20-20z" fill="{BLUE}" transform="translate(5 0)"/>
<text x="135" y="73" text-anchor="middle" font-family="Golos Text" font-weight="800" font-size="24" fill="{W}" stroke="none">«а это нормально?»</text>
<path d="M170 120h130a20 20 0 0 1 20 20v44a20 20 0 0 1-20 20h-20v14l-28-14h-82a20 20 0 0 1-20-20v-44a20 20 0 0 1 20-20z" fill="{LIME}" stroke="{INK}"/>
<text x="235" y="172" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="34" fill="{INK}" stroke="none">?</text></svg>"""

SRC = "Weizmann Institute, Nature Medicine, 12.10.2026. Исследование наблюдательное."
def qpage(n, cls, title, opts, art, art_top, pill_dark=False):
    pill = 'style="background:var(--ink);color:#fff"' if pill_dark else ''
    o = "".join(f"<span>{x}</span>" for x in opts)
    return pg(f"""
<div class="pad">{LOGO}
<span class="pill" {pill}>угадайте цифру · {n}/3</span>
<div class="st" style="margin-top:40px">{title}</div>
<div class="hint" style="position:static;margin-top:50px;text-align:left;font-size:38px">↓ выберите ответ в стикере</div>
</div>
<div class="art" style="top:{art_top}px">{art}</div>
""", cls)

S = {}
S[1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">новое исследование · октябрь 2026</span>
<h1 style="font-size:100px">Учёные 25 лет следили за анализами <em>женщин</em></h1>
<div class="sub">И нашли то, что меняет взгляд на менопаузу. Угадаете 3 цифры из исследования?</div>
</div>
<div class="art" style="top:1080px">{TUBES}</div>
""", "dark")

S[2] = qpage(1, "soft", "Сколько анализов крови изучили учёные?",
             ["300 тыс.", "30 млн", "300 млн"], TUBES.replace(f'stroke="{W}"', f'stroke="{INK}"').replace("#2C2F42", W).replace(f'fill="{INK}" stroke-width="9"', f'fill="{W}" stroke-width="9"').replace(f'fill="{LIME}" stroke="none">?', f'fill="{BLUE}" stroke="none">?'), 1150)

S[3] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">ответ</span>
<div class="num" style="font-size:160px;margin-top:40px;white-space:nowrap">300 млн</div>
<div class="sub" style="font-size:50px;font-weight:700;color:#fff">анализов крови больше <b style="color:var(--lime)">1 миллиона женщин</b></div>
<div class="sub">США и Израиль, данные с 1999 по 2024 год. Одно из самых масштабных исследований менопаузы.</div>
</div>
<div class="art" style="top:1260px">{CROWD}</div>
""", "blue")

S[4] = qpage(2, "pinkbg", "Из 90 показателей крови сколько резко меняются в момент менопаузы?",
             ["5", "20", "52"], DROP, 1120)

S[5] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">ответ</span>
<div class="num" style="font-size:170px;margin-top:36px">52 из 90</div>
<div style="margin-top:20px;font-size:46px;font-weight:700;line-height:1.25">меняются не постепенно, а резко, в момент менопаузы</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:820px;display:grid;grid-template-columns:repeat(15,1fr);gap:8px">{"".join(f'<i style="display:block;aspect-ratio:1;border-radius:50%;background:{LIME if k < 52 else "#2C2F42"}"></i>' for k in range(90))}</div>
<div style="position:absolute;left:80px;right:80px;top:1240px;display:grid;grid-template-columns:repeat(4,1fr);gap:16px">
 <div class="tile">{I_BONE}кости</div><div class="tile">{I_LIVER}печень</div><div class="tile">{I_KIDNEY}почки</div><div class="tile">{I_CHOL}холестерин</div>
</div>
<div class="src" style="top:1490px">{SRC}</div>
""", "dark")

S[6] = qpage(3, "lime", "За сколько лет до менопаузы начинают меняться гормоны?",
             ["1–2", "5", "12–15"], HOURGLASS, 1100, pill_dark=True)

S[7] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">ответ</span>
<h1 style="margin-top:40px">За <em>12–15 лет</em></h1>
<div class="sub">Задолго до первых заметных изменений. Поэтому к перименопаузе лучше готовиться заранее: беречь мышцы и кости, следить за сном и вовремя говорить с врачом.</div>
</div>
<div class="art" style="top:1080px">{TIMELINE}</div>
<div class="src" style="top:1600px;color:var(--ink)">{SRC}</div>
""", "soft")

S[8] = pg(f"""
<div style="position:absolute;right:-110px;bottom:0;width:640px;height:1060px;border-radius:320px 320px 0 0;background:#fff;opacity:.12"></div>
<img src="cut-2w.png" style="position:absolute;right:-200px;bottom:0;height:1060px">
<div class="pad">{LOGO}
<h1 style="font-size:84px">Что делать заранее, разберём <em>с врачом-гинекологом</em></h1>
<div class="sub" style="width:600px">29 октября, 18:30 МСК, онлайн</div>
</div>
<div style="position:absolute;left:80px;top:900px;width:400px">
 <div style="font-size:52px;font-weight:800;line-height:1.05">Валерия<br>Метальникова</div>
 <div style="margin-top:14px;font-size:30px;line-height:1.3;color:#E6ECFF">что делать заранее, какие анализы нужны, когда обсуждать МГТ</div>
</div>
<div class="hint" style="top:1360px;left:80px;right:auto;width:400px;text-align:left;color:var(--lime);opacity:1;font-size:38px">↓ регистрация<br>по ссылке</div>
""", "blue")

S[9] = pg(f"""
<div class="pad">{LOGO}
<h1>Что вы бы спросили <em>у гинеколога?</em></h1>
<div class="sub">Пишите вопрос, самые частые Валерия разберёт на встрече.</div>
</div>
<div class="art" style="top:880px">{BUBBLES}</div>
""", "dark")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
