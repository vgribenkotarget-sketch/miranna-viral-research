"""Сторис-игра «Правда или миф» к вебинару 02, 1080x1920.
Безопасные зоны: верх 250px и низ 340px не заняты важным текстом. Пустые места — под стикеры."""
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

# ── иллюстрации
CAKE = f"""<svg width="560" height="520" viewBox="0 0 280 260" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<rect x="40" y="140" width="200" height="100" rx="18" fill="{W}"/><path d="M40 178c25 18 50-18 75 0s50 18 75 0 25-18 50 0" stroke="{PINK}" stroke-width="10"/>
<rect x="70" y="80" width="140" height="60" rx="14" fill="{PINK}"/>
<path d="M115 80V48M165 80V48"/><path d="M115 40c-8-10 0-20 0-20s8 10 0 20zM165 40c-8-10 0-20 0-20s8 10 0 20z" fill="{LIME}"/>
<text x="140" y="218" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="46" fill="{INK}" stroke="none">50</text>
<path d="M20 30L260 250" stroke="{BLUE}" stroke-width="12"/></svg>"""
CYCLE = f"""<svg width="560" height="560" viewBox="0 0 280 280" fill="none" stroke="{W}" stroke-width="6" stroke-linecap="round">
<circle cx="140" cy="140" r="110" stroke-dasharray="2 22" stroke-width="14"/>
<circle cx="140" cy="140" r="78" fill="{W}" stroke="none"/>
<text x="140" y="132" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="34" fill="{BLUE}" stroke="none">28</text>
<text x="140" y="168" text-anchor="middle" font-family="Golos Text" font-weight="700" font-size="20" fill="{INK}" stroke="none">дней · как часы</text>
<circle cx="140" cy="30" r="16" fill="{LIME}" stroke="none"/></svg>"""
GRAPH = f"""<svg width="760" height="460" viewBox="0 0 380 230" fill="none" stroke-linecap="round" stroke-linejoin="round">
<path d="M20 20v190h340" stroke="{INK}" stroke-width="5"/>
<path d="M30 60C120 70 220 90 350 170" stroke="#A3A8BA" stroke-width="6" stroke-dasharray="4 12"/>
<path d="M30 60H200V160H350" stroke="{BLUE}" stroke-width="9"/>
<circle cx="200" cy="60" r="10" fill="{LIME}" stroke="{INK}" stroke-width="4"/>
<text x="210" y="45" font-family="Golos Text" font-weight="700" font-size="18" fill="{INK}">менопауза</text></svg>"""
PILLS = f"""<svg width="560" height="420" viewBox="0 0 280 210" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round">
<rect x="20" y="30" width="240" height="150" rx="24" fill="{W}"/>
<g fill="{PINK}"><circle cx="80" cy="80" r="22"/><circle cx="140" cy="80" r="22"/><circle cx="200" cy="80" r="22"/><circle cx="80" cy="135" r="22"/><circle cx="140" cy="135" r="22"/></g>
<circle cx="200" cy="135" r="22" fill="{W}" stroke-dasharray="6 6"/>
<text x="240" y="40" font-family="Unbounded" font-weight="800" font-size="56" fill="{BLUE}" stroke="none">?</text></svg>"""
GYM = f"""<svg width="520" height="460" viewBox="0 0 260 230" fill="none" stroke="{INK}" stroke-width="6" stroke-linejoin="round" stroke-linecap="round">
<path d="M90 92c-6-40 14-62 40-62s46 22 40 62" stroke-width="16"/>
<path d="M90 92c-6-40 14-62 40-62s46 22 40 62" stroke="{W}" stroke-width="5"/>
<circle cx="130" cy="145" r="72" fill="{BLUE}"/>
<text x="130" y="160" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="40" fill="{W}" stroke="none">30+</text>
<path d="M22 60l14 6M18 100h16M30 140l12-4M238 60l-14 6M242 100h-16M230 140l-12-4" stroke="{BLUE}" stroke-width="5"/></svg>"""
TARGET = f"""<svg width="420" height="420" viewBox="0 0 210 210" fill="none" stroke="{INK}" stroke-width="6">
<circle cx="105" cy="105" r="90" fill="{W}"/><circle cx="105" cy="105" r="62" fill="{PINK}"/><circle cx="105" cy="105" r="34" fill="{W}"/><circle cx="105" cy="105" r="12" fill="{BLUE}"/>
<path d="M105 105L190 20" stroke-width="7" stroke-linecap="round"/><path d="M175 15l18-2-2 18" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>"""
BUBBLES = f"""<svg width="620" height="440" viewBox="0 0 310 220" fill="none" stroke="{W}" stroke-width="5" stroke-linejoin="round">
<path d="M20 20h200a20 20 0 0 1 20 20v50a20 20 0 0 1-20 20H70l-30 26v-26H20a20 20 0 0 1-20-20V40a20 20 0 0 1 20-20z" fill="{BLUE}" transform="translate(5 0)"/>
<text x="125" y="73" text-anchor="middle" font-family="Golos Text" font-weight="800" font-size="24" fill="{W}" stroke="none">«а мне сказали…»</text>
<path d="M150 110h130a20 20 0 0 1 20 20v44a20 20 0 0 1-20 20h-20v24l-28-24h-82a20 20 0 0 1-20-20v-44a20 20 0 0 1 20-20z" fill="{LIME}" stroke="{INK}"/>
<text x="215" y="160" text-anchor="middle" font-family="Unbounded" font-weight="800" font-size="34" fill="{INK}" stroke="none">?</text></svg>"""
def ic(path): return f'<svg width="44" height="44" viewBox="0 0 24 24" fill="none" stroke="{INK}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{path}</svg>'
I_CAL = ic('<rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/>')
I_LOOP = ic('<circle cx="12" cy="12" r="8"/><path d="M12 4v3"/>')
I_GRAPH = ic('<path d="M4 6h8v8h8"/>')
I_PILL = ic('<rect x="4" y="8" width="16" height="8" rx="4"/><path d="M12 8v8"/>')
I_GYM = ic('<path d="M3 9v6M6 7v10M18 7v10M21 9v6M6 12h12"/>')

S = {}
S[1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">игра на 1 минуту</span>
<h1 style="font-size:116px">Правда или <em>миф?</em></h1>
<div class="sub" style="font-size:46px">5 утверждений о перименопаузе. Отвечайте в каждой сторис, в конце узнаете, сколько угадали.</div>
</div>
<div class="art" style="top:1040px"><div class="btns"><div style="background:var(--lime);color:var(--ink)">ПРАВДА</div><div style="background:var(--pink);color:var(--ink)">МИФ</div></div></div>
""", "dark")

ST = [
 ("Перименопауза начинается после 50", "soft", CAKE, "top:880px"),
 ("Пока цикл регулярный, перименопаузы нет", "blue", CYCLE, "top:860px"),
 ("Менопауза наступает плавно, организм меняется постепенно", "pinkbg", GRAPH, "top:900px"),
 ("Гормональная терапия подходит всем после 45", "lime", PILLS, "top:900px"),
 ("Силовые тренировки в 30+ помогают сохранить кости и мышцы к менопаузе", "soft", GYM, "top:930px"),
]
for i, (t, cls, art, pos) in enumerate(ST, 1):
    S[i + 1] = pg(f"""
<div class="pad">{LOGO}
<span class="pill" style="{'background:var(--ink);color:#fff' if cls=='lime' else ''}">правда или миф?</span>
<div class="n">{i}/5</div>
<div class="st">{t}</div>
</div>
<div class="art" style="{pos}">{art}</div>
""", cls)

S[7] = pg(f"""
<div class="pad">{LOGO}
<h1 style="margin-top:40px">Ответы</h1>
</div>
<div class="col" style="position:absolute;left:60px;right:60px;top:440px;gap:16px">
 <div class="ans"><div class="ic2">{I_CAL}</div><b class="m">МИФ</b><p><i>После 50?</i> Гормоны начинают меняться за 12–15 лет до менопаузы</p></div>
 <div class="ans"><div class="ic2">{I_LOOP}</div><b class="m">МИФ</b><p><i>Цикл регулярный?</i> Первыми часто меняются сон, настроение и энергия</p></div>
 <div class="ans"><div class="ic2">{I_GRAPH}</div><b class="m">МИФ</b><p><i>Плавно?</i> В момент менопаузы резко меняются 52 из 90 анализов</p></div>
 <div class="ans"><div class="ic2">{I_PILL}</div><b class="m">МИФ</b><p><i>Всем после 45?</i> Решение индивидуальное: есть показания и противопоказания</p></div>
 <div class="ans"><div class="ic2">{I_GYM}</div><b class="p">ПРАВДА</b><p><i>Силовые в 30+?</i> Да, это вклад в кости и мышцы на годы вперёд</p></div>
</div>
""", "dark")

DOTS = "".join(f'<i style="display:block;width:58px;height:58px;border-radius:50%;background:{LIME if k < 52 else "#2C2F42"}"></i>' for k in range(90))
S[8] = pg(f"""
<div class="pad">{LOGO}
<span class="pill">новое исследование · октябрь 2026</span>
<div style="margin-top:34px;font-size:40px;line-height:1.3;color:#C9CCDA">Учёные изучили <b style="color:#fff">300 млн анализов</b> больше <b style="color:#fff">1 млн женщин</b></div>
<div class="num" style="font-size:200px;margin-top:30px">52 из 90</div>
<div style="margin-top:16px;font-size:44px;font-weight:700;line-height:1.25">анализов крови резко меняются в момент менопаузы: кости, печень, почки, холестерин</div>
</div>
<div style="position:absolute;left:80px;right:80px;top:1160px;display:grid;grid-template-columns:repeat(15,58px);gap:6px">{DOTS}</div>
<div style="position:absolute;left:80px;right:80px;top:1580px;font-size:22px;color:#7D8094">Weizmann Institute, Nature Medicine, 12.10.2026. Исследование наблюдательное.</div>
""", "dark")

S[9] = pg(f"""
<div class="pad">{LOGO}
<h1>А гормоны начинают меняться <em>за 12–15 лет</em> до этого</h1>
<div class="sub">Поэтому к перименопаузе лучше готовиться заранее: сохранять мышцы и кости, следить за сном и вовремя говорить с врачом.</div>
</div>
<div class="art" style="top:1110px">{TARGET}</div>
""", "soft")

S[10] = pg(f"""
<div style="position:absolute;right:-110px;bottom:0;width:640px;height:1060px;border-radius:320px 320px 0 0;background:#fff;opacity:.12"></div>
<img src="cut-2w.png" style="position:absolute;right:-200px;bottom:0;height:1060px">
<div class="pad">{LOGO}
<h1 style="font-size:84px">Как готовиться, разберём <em>с врачом-гинекологом</em></h1>
<div class="sub" style="width:600px">29 октября, 18:30 МСК, онлайн</div>
</div>
<div style="position:absolute;left:80px;top:900px;width:400px">
 <div style="font-size:52px;font-weight:800;line-height:1.05">Валерия<br>Метальникова</div>
 <div style="margin-top:14px;font-size:30px;line-height:1.3;color:#E6ECFF">что делать заранее, какие анализы нужны, когда обсуждать МГТ</div>
</div>
<div class="hint" style="top:1360px;left:80px;right:auto;width:400px;text-align:left;color:var(--lime);opacity:1;font-size:38px">↓ регистрация<br>по ссылке</div>
""", "blue")

S[11] = pg(f"""
<div class="pad">{LOGO}
<h1>Какой миф о перименопаузе <em>слышали вы?</em></h1>
<div class="sub">Пишите, самые частые разберём на встрече.</div>
</div>
<div class="art" style="top:880px">{BUBBLES}</div>
""", "dark")

for i, h in S.items():
    (HERE / f"story-{i}.html").write_text(h)
