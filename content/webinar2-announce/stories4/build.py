"""Сторис на 20.10: вопрос дня «Говорили ли вы с гинекологом о перименопаузе?» → данные Gallup → вопросы врачу → вебинар 02. 1080x1920."""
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

CSS2 += """
.bar{margin-top:26px}
.bar .t{display:flex;justify-content:space-between;align-items:baseline;font-size:38px;font-weight:700}
.bar .t b{font-family:'Unbounded',sans-serif;font-size:56px}
.bar .tr{margin-top:14px;height:44px;border-radius:22px;background:#2C2F42;overflow:hidden}
.bar .tr i{display:block;height:100%;border-radius:22px}
"""
CLIP = f"""<svg width="560" height="600" viewBox="0 0 280 300" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="40" y="40" width="170" height="230" rx="20" fill="{W}"/>
<rect x="85" y="25" width="80" height="36" rx="12" fill="{BLUE}"/>
<path d="M70 110h20M70 160h20M70 210h20" stroke="{BLUE}" stroke-width="8"/>
<path d="M105 110h75M105 160h60M105 210h70" stroke="#B9BDCC"/>
<path d="M175 150h85a16 16 0 0 1 16 16v44a16 16 0 0 1-16 16h-20l-22 20v-20h-43a16 16 0 0 1-16-16v-44a16 16 0 0 1 16-16z" fill="{LIME}" transform="translate(-20 0)"/>
<text x="198" y="205" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="40" fill="{INK}" stroke="none">?</text></svg>"""
SILENT = f"""<svg width="560" height="480" viewBox="0 0 280 240" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M40 30h200a24 24 0 0 1 24 24v90a24 24 0 0 1-24 24H110l-44 40v-40H40a24 24 0 0 1-24-24V54a24 24 0 0 1 24-24z" fill="{W}"/>
<circle cx="95" cy="100" r="12" fill="{INK}"/><circle cx="140" cy="100" r="12" fill="{INK}"/><circle cx="185" cy="100" r="12" fill="{INK}"/>
<rect x="196" y="150" width="64" height="54" rx="12" fill="{PINK}"/><path d="M210 150v-14a18 18 0 0 1 36 0v14"/><circle cx="228" cy="176" r="6" fill="{INK}"/></svg>"""
ENVELOPE = f"""<svg width="600" height="460" viewBox="0 0 300 230" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="70" y="20" width="160" height="120" rx="14" fill="{W}"/>
<text x="150" y="95" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="56" fill="{BLUE}" stroke="none">?</text>
<path d="M30 90l120 80 120-80v120a12 12 0 0 1-12 12H42a12 12 0 0 1-12-12z" fill="{PINK}"/>
<path d="M30 210l90-60M270 210l-90-60"/>
<text x="40" y="60" font-family="Unbounded" font-weight="800" font-size="30" fill="{INK}" stroke="none">?</text>
<text x="246" y="52" font-family="Unbounded" font-weight="800" font-size="24" fill="{INK}" stroke="none">?</text></svg>"""

S = {}
S[1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">вопрос дня</span>
<h1 style="font-size:100px">Вы хоть раз говорили <em>с гинекологом</em> о перименопаузе?</h1>
<div class="hint" style="position:static;margin-top:44px;text-align:left;font-size:38px">↓ ответьте в опросе</div>
</div>
<div class="art" style="top:1130px">{CLIP}</div>
""", "soft")

def bar(label, v, c):
    return f'<div class="bar"><div class="t"><span>{label}</span><b style="color:{c}">{v}%</b></div><div class="tr"><i style="width:{v}%;background:{c}"></i></div></div>'
S[2] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">а вот как у других</span>
<div class="num" style="font-size:250px;margin-top:40px">27%</div>
<div style="margin-top:20px;font-size:50px;font-weight:700;line-height:1.2">женщин 35–44 лет хоть раз обсуждали с врачом менопаузу</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1010px">
 {bar("уже замечали симптомы", 40, LIME)}
 {bar("говорили с врачом", 27, PINK)}
 {bar("хорошо понимают, что такое менопауза", 16, "#8FB0FF")}
</div>
<div class="src" style="top:1490px;color:#fff">Женщины 35–44 лет. Gallup‑Pivotal Women's Health Survey, США, июль 2026, 3 845 женщин.</div>
""", "dark")

S[3] = pg(f"""
<div class="pad">{LOGO}
<span class="pill" style="background:var(--ink);color:#fff">честно</span>
<h1>Что мешает <em>спросить?</em></h1>
<div class="sub">Выберите, что ближе. Анонимно.</div>
</div>
<div class="art" style="top:1150px">{SILENT}</div>
""", "pinkbg")

S[4] = pg(f"""
<div class="pad">{LOGO}
<span class="pill" style="background:var(--ink);color:#fff">задайте вопрос</span>
<h1>Спросите то, что давно <em style="color:var(--blue)">хотели</em></h1>
<div class="sub">Соберём ваши вопросы, самые частые разберёт врач‑гинеколог 29 октября.</div>
</div>
<div class="art" style="top:1150px">{ENVELOPE}</div>
""", "lime")

S[5] = pg(f"""
<div style="position:absolute;right:-110px;bottom:0;width:640px;height:1060px;border-radius:320px 320px 0 0;background:#fff;opacity:.12"></div>
<img src="cut-2w.png" style="position:absolute;right:-200px;bottom:0;height:1060px">
<div class="pad">{LOGO}
<h1 style="font-size:84px">О чём говорить с врачом <em>уже в 35</em></h1>
<div class="sub" style="width:620px">Разберём на встрече 29 октября, 18:30 МСК, онлайн</div>
</div>
<div style="position:absolute;left:80px;top:930px;width:400px">
 <div style="font-size:52px;font-weight:800;line-height:1.05">Валерия<br>Метальникова</div>
 <div style="margin-top:14px;font-size:30px;line-height:1.3;color:#E6ECFF">врач‑гинеколог, клиника доказательной медицины «Наше время»</div>
</div>
<div class="hint" style="top:1360px;left:80px;right:auto;width:400px;text-align:left;color:var(--lime);opacity:1;font-size:38px">↓ регистрация<br>по ссылке</div>
""", "blue")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
