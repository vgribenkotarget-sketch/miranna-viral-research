"""Miranna Biohacking Club — webinar 02 announce carousel (6 cards, 1080x1350). Render with render.sh."""
import pathlib

HERE = pathlib.Path(__file__).parent
FONTS = (HERE / "fonts.css").read_text()

BASE = """
*{margin:0;padding:0;box-sizing:border-box}
:root{--ink:#14151C;--sub:#545766;--line:#E3E5EE;--blue:#3D6AE8;--blue-d:#2D55CF;--pale:#D6E2FC;--peri:#9BAEE5;--pink:#FDB8F6;--lime:#D4FF3A;--paper:#F7F6F3;--wine:#4A1518;--plum:#2E1F3D}
html,body{width:1080px;height:1350px}
body{font-family:'Golos Text',sans-serif;color:var(--ink);position:relative;overflow:hidden;-webkit-font-smoothing:antialiased}
.pad{position:absolute;inset:72px 72px 64px 72px;display:flex;flex-direction:column}
.brand{display:flex;align-items:center;justify-content:space-between;font-family:'JetBrains Mono',monospace;font-size:22px;letter-spacing:.2em;font-weight:500}
.brand .l{display:flex;align-items:center;gap:14px}
.brand img{width:52px;height:52px;border-radius:12px}
.pill{display:inline-flex;align-items:center;gap:12px;border-radius:999px;font-weight:600}
.num{font-family:'Unbounded',sans-serif;font-weight:800;letter-spacing:-.03em;line-height:.95}
.foot{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end;font-size:19px}
"""

def page(css, body, cls=""):
    return f"""<!doctype html><html lang="ru"><head><meta charset="utf-8"><style>{FONTS}{BASE}{css}</style></head><body class="{cls}">{body}</body></html>"""

def brand(n, color="var(--blue)", sep="var(--ink)"):
    return f"""<div class="brand" style="color:{color}"><div class="l"><img src="logo.png"><span>MIRANNA <b style="color:{sep};font-weight:500">·</b> БИОХАКИНГ-КЛУБ</span></div><span style="opacity:.7">{n}/7</span></div>"""

ICON = {
 "search": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5"/></svg>',
 "steps": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 18h5v-5h5V8h6"/><path d="M17 5l3 3-3 3"/></svg>',
 "loop": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 0 1-13.7 5.6"/><path d="M4 12A8 8 0 0 1 17.7 6.4"/><path d="M18 2.5v4.2h-4.2M6 21.5v-4.2h4.2"/></svg>',
 "check": '<svg width="34" height="34" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="4" width="14" height="17" rx="2.5"/><path d="M9 4.5V3h6v1.5"/><path d="M8.5 12.5l2.3 2.3 4.7-4.8"/></svg>',
 "cal": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linecap="round"><rect x="3.5" y="5" width="17" height="15.5" rx="3"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg>',
 "cam": '<svg width="40" height="40" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><rect x="3" y="6.5" width="12.5" height="11" rx="2.5"/><path d="M15.5 10.5l5-3v9l-5-3z"/></svg>',
 "chat": '<svg width="38" height="38" viewBox="0 0 24 24" fill="none" stroke="#14151C" stroke-width="2" stroke-linejoin="round"><path d="M4 5.5h16v10H10l-4.5 4v-4H4z"/></svg>',
}

# 1 — cover ---------------------------------------------------------------
C1 = page("""
body{background:linear-gradient(170deg,#F7F6F3 0%,#ECEAF9 50%,#DCE3FB 100%)}
.tag{margin-top:46px;background:var(--blue);color:#fff;font-size:27px;padding:14px 26px}
.tag i{width:12px;height:12px;border-radius:50%;background:var(--lime);display:block}
h1{margin-top:26px;font-weight:800;font-size:98px;line-height:.98;letter-spacing:-.035em;color:var(--ink)}
h1 em{font-style:normal;color:var(--blue)}
.sub{margin-top:22px;width:600px;font-size:37px;line-height:1.28;font-weight:500;color:#2A2C38}
.blob{position:absolute;right:-90px;bottom:-60px;width:640px;height:760px;border-radius:320px 320px 0 0;background:var(--blue)}
.ph{position:absolute;right:-60px;bottom:0;height:740px}
.left{position:absolute;left:72px;bottom:72px;width:430px;display:flex;flex-direction:column;gap:22px}
.date{display:flex;align-items:center;gap:16px;background:#fff;border-radius:24px;padding:20px 22px;box-shadow:0 14px 34px rgba(20,21,28,.10)}
.date b{display:block;font-size:35px;font-weight:800;white-space:nowrap}
.date span{font-size:25px;color:var(--sub);font-weight:500}
.date .ic{width:58px;height:58px;flex:none;border-radius:16px;background:var(--lime);display:grid;place-items:center}
.who b{display:block;font-size:50px;font-weight:800;line-height:1.02;letter-spacing:-.02em}
.who span{display:block;margin-top:12px;font-size:28px;line-height:1.35;color:var(--sub)}
.who span strong{color:var(--blue);font-weight:700}
.t1{position:absolute;right:540px;top:760px;width:74px;height:74px;border-radius:22px;background:var(--lime);transform:rotate(14deg)}
.t2{position:absolute;right:50px;top:640px;width:48px;height:48px;border-radius:15px;background:var(--pink);transform:rotate(-12deg)}
""", f"""
<div class="blob"></div><img class="ph" src="cut-2w.png">
<div class="t1"></div><div class="t2"></div>
<div class="pad">
{brand(1)}
<span class="pill tag" style="align-self:flex-start"><i></i>Онлайн-встреча с врачом · Вебинар 02</span>
<h1>Перименопауза:<br><em>что стоит знать<br>уже в 35</em></h1>
<div class="sub">Что делать заранее и когда рассматривать МГТ</div>
</div>
<div class="left">
<div class="who"><b>Валерия<br>Метальникова</b><span><strong>Врач-гинеколог</strong> клиники доказательной медицины «Наше время», Москва</span></div>
<div class="date"><div class="ic">{ICON['cal']}</div><div><b>29 октября, 18:30</b><span>по Москве · онлайн</span></div></div>
</div>
""")

# 2–3 — facts ------------------------------------------------------------
FCSS = """
body{background:#14151C;color:#fff}
h2{margin-top:56px;font-weight:800;font-size:62px;line-height:1.04;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--lime)}
.f{margin-top:28px;background:#1F2130;border:1px solid #2C2F42;border-radius:34px;padding:28px 36px}
.f .num{font-size:112px;color:var(--lime);white-space:nowrap}
.f .num small{font-family:'Golos Text',sans-serif;font-size:40px;font-weight:700;color:#C9CDE0;letter-spacing:0;margin-left:14px}
.f p{margin-top:14px;font-size:29px;line-height:1.36;color:#D9DBE5}
.f p b{color:#fff;font-weight:700}
.f .tg{margin-top:20px;display:inline-block;font-size:24px;font-weight:700;color:var(--ink);background:var(--lime);border-radius:999px;padding:10px 20px}
.end{margin-top:24px;font-size:29px;line-height:1.3;font-weight:700}
.end span{color:var(--peri);font-weight:500}
.src{margin-top:auto;font-size:19px;line-height:1.4;color:#7D8094}
"""
C2 = page(FCSS + """
.big{margin-top:auto;font-family:'Unbounded',sans-serif;font-weight:800;font-size:320px;line-height:.9;letter-spacing:-.05em;color:var(--lime)}
.who2{margin-top:10px;font-size:72px;font-weight:800;letter-spacing:-.02em}
.txt{margin-top:34px;font-size:42px;line-height:1.36;color:#D9DBE5;width:936px}
.txtend{margin-bottom:auto}
.txt b{color:#fff}
.bars{margin-top:46px;display:flex;flex-direction:column;gap:18px}
.bar{display:grid;grid-template-columns:200px 1fr 130px;align-items:center;gap:22px;font-size:31px;color:#C9CDE0}
.bar .t{height:26px;border-radius:13px;background:#2C2F42;overflow:hidden}
.bar .t i{display:block;height:100%;border-radius:13px;background:var(--lime)}
.bar b{font-family:'Unbounded',sans-serif;font-size:36px;color:#fff;text-align:right}
.src{margin-top:auto}
""", f"""
<div class="pad">
{brand(2, "var(--peri)", "#fff")}
<div class="big">55%</div>
<div class="who2">женщин 30–35 лет</div>
<div class="txt txtend">отмечают у себя менопаузоподобные симптомы средней или сильной выраженности: тревогу, раздражительность, проблемы со сном. <b style="white-space:nowrap">В 36–40 лет — уже 64%.</b></div>
<div class="src">Источник: UVA Health и Flo, npj Women's Health — около 4 400 женщин 30+, самооценка по шкале менопаузальных симптомов.</div>
</div>
""")
C2b = page(FCSS + """
.list{flex:1;display:flex;flex-direction:column;justify-content:center;gap:26px;margin:20px 0 30px}
.r{display:grid;grid-template-columns:350px 1fr;align-items:center;gap:26px;background:#1F2130;border:1px solid #2C2F42;border-radius:32px;padding:32px 34px}
.r .num{font-size:62px;color:var(--lime);white-space:nowrap}
.r p{font-size:35px;line-height:1.28;color:#D9DBE5}
.r p b{color:#fff}
.cta{background:var(--lime);color:var(--ink);border-radius:34px;padding:32px 36px;display:flex;align-items:center;gap:26px}
.cta b{display:block;font-size:42px;line-height:1.1;font-weight:800;letter-spacing:-.02em}
.cta span{display:block;margin-top:12px;font-size:30px;font-weight:600}
.cta .arr{flex:none;width:96px;height:96px;border-radius:50%;background:var(--ink);display:grid;place-items:center}
.src{margin-top:22px}
""", f"""
<div class="pad">
{brand(3, "var(--peri)", "#fff")}
<h2>И ещё три факта, <em>которые стоит знать заранее</em></h2>
<div class="list">
 <div class="r"><div class="num">в 2 раза</div><p>чаще <b>впервые появляется депрессия</b> на входе в перименопаузу</p></div>
 <div class="r"><div class="num">до 10%</div><p>костной массы можно потерять <b>за 5 лет после менопаузы</b></p></div>
 <div class="r"><div class="num">10 лет</div><p>после менопаузы — <b>«окно»</b>, когда польза МГТ обычно выше рисков</p></div>
</div>
<div class="cta"><div><b>Как с этим быть, что делать уже сейчас и когда говорить о МГТ — разберёт врач‑гинеколог</b><span>29 октября · листайте дальше</span></div><div class="arr"><svg width="46" height="46" viewBox="0 0 24 24" fill="none" stroke="#D4FF3A" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg></div></div>
<div class="src">Источники: Cohen et al., Arch Gen Psychiatry 2006; NIH NIAMS; позиция The Menopause Society по гормональной терапии, 2022.</div>
</div>
""")

# 3 — program -------------------------------------------------------------
C3 = page("""
body{background:linear-gradient(170deg,#EEF2FD 0%,#F7F6F3 60%)}
h2{margin-top:60px;font-weight:800;font-size:84px;line-height:1;letter-spacing:-.03em}
h2 em{font-style:normal;color:var(--blue)}
.list{margin-top:36px;display:flex;flex-direction:column}
.it{display:grid;grid-template-columns:84px 1fr;gap:20px;padding:30px 0;border-top:2px solid var(--line)}
.it:last-child{border-bottom:2px solid var(--line)}
.it .n{font-family:'Unbounded',sans-serif;font-weight:700;font-size:36px;color:var(--blue);padding-top:4px}
.it p{font-size:36px;line-height:1.28;color:#2A2C38}
.it p b{color:var(--ink);font-weight:700}
.qa{margin-top:auto;display:flex;align-items:center;gap:22px;background:var(--blue);color:#fff;border-radius:30px;padding:24px 32px}
.qa .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--lime);display:grid;place-items:center}
.qa p{font-size:33px;line-height:1.32;font-weight:600}
""", f"""
<div class="pad">
{brand(4)}
<h2>Что разберёт<br><em>врач на встрече</em></h2>
<div class="list">
 <div class="it"><div class="n">01</div><p><b>Что делать уже сейчас,</b> даже если ничего не беспокоит: мышцы, кости, самочувствие</p></div>
 <div class="it"><div class="n">02</div><p><b>Что стоит за изменениями</b> цикла, сна, приливами и необычными кровотечениями</p></div>
 <div class="it"><div class="n">03</div><p><b>Какие обследования правда помогают</b> и что может (и не может) показать АМГ</p></div>
 <div class="it"><div class="n">04</div><p><b>МГТ без мифов:</b> «рак?», «тромбозы?», кому подходит, альтернативы и ограничения</p></div>
 <div class="it"><div class="n">05</div><p><b>Как подготовиться к приёму</b> и какие вопросы задать врачу</p></div>
</div>
<div class="qa"><div class="ic">{ICON['chat']}</div><p>20 минут — на ваши вопросы. Врач ответит в эфире</p></div>
</div>
""")

# 4 — takeaways -----------------------------------------------------------
C4 = page("""
body{background:var(--blue);color:#fff}
h2{margin-top:60px;font-weight:800;font-size:92px;line-height:.98;letter-spacing:-.035em}
h2 em{font-style:normal;color:var(--lime)}
.lead{margin-top:24px;font-size:35px;line-height:1.34;color:#E3E9FF;width:920px}
.lead b{color:var(--lime);font-weight:700}
.grid{margin-top:36px;display:grid;grid-template-columns:1fr 1fr;gap:20px}
.c{background:#fff;color:var(--ink);border-radius:30px;padding:30px 30px 32px}
.c .ic{width:62px;height:62px;border-radius:18px;background:var(--lime);display:grid;place-items:center;margin-bottom:20px}
.c b{display:block;font-size:37px;line-height:1.12;font-weight:800;margin-bottom:10px;letter-spacing:-.01em}
.c p{font-size:30px;line-height:1.3;color:var(--sub)}
.keep{margin-top:auto;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:31px;font-weight:700;padding:20px 32px;border-radius:999px}
""", f"""
<div class="pad">
{brand(5, "#fff", "var(--lime)")}
<h2>С чем<br><em>уйдёте</em></h2>
<div class="lead">Без запугивания и без «после 35 всем нужны гормоны». Только <b>понятный план.</b></div>
<div class="grid">
 <div class="c"><div class="ic">{ICON['steps']}</div><b>Шаг на эту неделю</b><p>Одно посильное действие, которое можно начать сразу</p></div>
 <div class="c"><div class="ic">{ICON['chat']}</div><b>Вопросы для врача</b><p>Что обсудить на приёме и что уточнить про МГТ</p></div>
 <div class="c"><div class="ic">{ICON['search']}</div><b>Когда не откладывать</b><p>Какие изменения не стоит списывать на возраст</p></div>
 <div class="c"><div class="ic">{ICON['check']}</div><b>Дневник цикла и симптомов</b><p>Чтобы прийти на приём подготовленной</p></div>
</div>
<div class="keep">★ Всё это остаётся у вас после встречи</div>
</div>
""")

# 5 — speaker -------------------------------------------------------------
C5 = page("""
body{background:linear-gradient(170deg,#F7F3EE 0%,#EFEAF8 55%,#E2E8FB 100%);color:var(--ink)}
.arch{position:absolute;right:-60px;top:150px;width:520px;height:750px;border-radius:260px 260px 0 0;background:var(--blue)}
.phbox{position:absolute;right:0;top:0;width:620px;height:900px;overflow:hidden}
.photo{position:absolute;right:-150px;top:110px;height:1000px;filter:brightness(1.07) saturate(1.12) contrast(1.03)}
.t1{position:absolute;right:470px;top:200px;width:62px;height:62px;border-radius:18px;background:var(--lime);transform:rotate(14deg)}
.lbl{margin-top:60px;align-self:flex-start;background:var(--blue);color:#fff;font-size:28px;padding:13px 26px}
.name{margin-top:26px;font-weight:800;font-size:74px;line-height:.98;letter-spacing:-.03em}
.role{margin-top:16px;font-size:38px;color:var(--blue);font-weight:600}
.card{position:relative;margin-top:auto;background:#fff;color:var(--ink);border-radius:32px;padding:30px 36px;box-shadow:0 20px 50px rgba(20,21,28,.14)}
.card ul{list-style:none;display:flex;flex-direction:column;gap:16px}
.card li{position:relative;padding-left:32px;font-size:30px;line-height:1.28;color:#2A2C38}
.card li:before{content:'';position:absolute;left:0;top:14px;width:13px;height:13px;border-radius:50%;background:var(--blue)}
.card li b{color:var(--ink);font-weight:700}
.quote{position:relative;margin-top:20px;display:flex;gap:18px;align-items:center;background:var(--ink);color:#fff;border-radius:26px;padding:22px 28px;font-size:29px;line-height:1.3;font-weight:600}
.quote i{font-style:normal;font-size:34px}
""", f"""
<div class="arch"></div><div class="phbox"><img class="photo" src="cut-1.png"></div><div class="t1"></div>
<div class="pad">
{brand(6)}
<span class="pill lbl">Ведёт встречу</span>
<div class="name">Валерия<br>Метальникова</div>
<div class="role">Врач-гинеколог</div>
<div class="card"><ul>
 <li><b>Гинеколог клиники доказательной медицины</b> «Наше время», Москва</li>
 <li><b>Опыт:</b> роддом ГКБ № 52 и экстренная гинекология Первой градской больницы</li>
 <li><b>5 лет в просвещении,</b> блог «Врач маминой подруги»</li>
 <li><b>Учит врачей</b> в проекте «Гинеколог и Я»</li>
 <li><b>Доказательная медицина и диалог</b> — с учётом ваших ценностей и образа жизни</li>
</ul></div>
<div class="quote"><i>💡</i>Делает гинекологию понятнее и бережнее — без стыда и страха</div>
</div>
</div>
""")

# 6 — registration --------------------------------------------------------
C6 = page("""
body{background:var(--blue);color:#fff}
.lbl{margin-top:60px;align-self:flex-start;background:#fff;color:var(--blue);font-size:28px;padding:13px 26px}
h2{margin-top:30px;font-weight:800;font-size:92px;line-height:1.02;letter-spacing:-.03em}
.url{margin-top:26px;align-self:flex-start;background:var(--lime);color:var(--ink);font-family:'Unbounded',sans-serif;font-weight:800;font-size:76px;letter-spacing:-.02em;padding:22px 42px 28px;border-radius:999px;transform:rotate(-2deg)}
.info{margin-top:56px;display:flex;flex-direction:column;gap:18px;width:900px}
.i{display:flex;align-items:center;gap:22px;background:#fff;color:var(--ink);border-radius:26px;padding:18px 26px}
.i .ic{width:66px;height:66px;flex:none;border-radius:20px;background:var(--pale);display:grid;place-items:center;font-family:'Unbounded',sans-serif;font-weight:800;font-size:28px;color:var(--ink)}
.i b{font-size:36px;font-weight:800}
.i span{display:block;font-size:27px;color:var(--sub);margin-top:2px}
.bottom{margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end}
.wait{font-weight:800;font-size:76px;letter-spacing:-.02em}
.wait em{font-style:normal;color:var(--lime)}
.lim{font-size:27px;color:#DCE4FF;text-align:right;line-height:1.35}
.deco{position:absolute;right:-90px;top:600px;width:420px;height:420px;border-radius:120px;background:rgba(255,255,255,.08);transform:rotate(18deg)}
""", f"""
<div class="deco"></div>
<div class="pad">
{brand(7, "#fff", "var(--lime)")}
<span class="pill lbl">Как попасть</span>
<h2>Регистрация<br>на сайте</h2>
<div class="url">club.miranna.io</div>
<div class="info">
 <div class="i"><div class="ic">{ICON['cal']}</div><div><b>29 октября, 18:30 по Москве</b><span>Вебинар 02 Биохакинг-клуба Miranna</span></div></div>
 <div class="i"><div class="ic">{ICON['cam']}</div><div><b>Онлайн, 1 час</b><span>40 минут лекции и 20 минут ответов на вопросы · запись пришлём</span></div></div>
</div>
<div class="bottom"><div class="wait">Ждём <em>вас!</em></div><div class="lim">Ссылка —<br>в шапке профиля</div></div>
</div>
""")

# ── варианты карточки спикера --------------------------------------------
BIO = '''<ul class="bio">
 <li><b>Гинеколог клиники доказательной медицины</b> «Наше время», Москва</li>
 <li><b>Опыт:</b> роддом ГКБ № 52 и экстренная гинекология Первой градской больницы</li>
 <li><b>5 лет в просвещении,</b> блог «Врач маминой подруги»</li>
 <li><b>Учит врачей</b> в проекте «Гинеколог и Я»</li>
 <li><b>Доказательная медицина и диалог</b> — с учётом ваших ценностей и образа жизни</li>
</ul>'''
BIOCSS = """
.bio{list-style:none;display:flex;flex-direction:column;gap:14px}
.bio li{position:relative;padding-left:30px;font-size:29px;line-height:1.27}
.bio li:before{content:'';position:absolute;left:0;top:13px;width:12px;height:12px;border-radius:50%;background:var(--blue)}
.bio li b{font-weight:700}
"""
# A — editorial: фото на всю ширину сверху, белая панель снизу
VA = page(BIOCSS + """
body{background:#fff}
.hero{position:absolute;left:0;top:0;width:1080px;height:640px;background:url(ph1-wide-w.jpg) center 12%/cover;filter:brightness(1.05) saturate(1.08)}
.brandw{position:absolute;left:72px;right:72px;top:64px}
.panel{position:absolute;left:0;right:0;top:600px;bottom:0;background:#fff;border-radius:44px 44px 0 0;padding:44px 72px 56px;display:flex;flex-direction:column}
.lbl{position:absolute;left:72px;top:-28px;background:var(--lime);color:var(--ink);font-size:28px;font-weight:700;padding:13px 26px;border-radius:999px}
.name{font-weight:800;font-size:66px;line-height:1;letter-spacing:-.03em}
.role{margin-top:10px;font-size:34px;color:var(--blue);font-weight:600}
.bio{margin-top:26px}
.bio li{color:#2A2C38}
.q{margin-top:auto;font-size:28px;font-weight:600;color:var(--sub)}
""", f"""
<div class="hero"></div>
<div class="brandw"><div class="brand" style="color:#fff"><div class="l"><img src="logo.png"><span>MIRANNA</span></div><span style="opacity:.8">6/7</span></div></div>
<div class="panel"><span class="lbl">Ведёт встречу</span>
<div class="name">Валерия Метальникова</div><div class="role">Врач-гинеколог</div>
{BIO}
<div class="q">💡 Делает гинекологию понятнее и бережнее — без стыда и страха</div>
</div>
""")
# B — синий фон, фото в рамке-карточке
VB = page(BIOCSS + """
body{background:var(--blue);color:#fff}
.frame{position:absolute;right:72px;top:150px;width:400px;height:520px;border-radius:200px 200px 32px 32px;overflow:hidden;border:8px solid #fff;transform:rotate(3deg);box-shadow:0 30px 60px rgba(20,21,28,.25)}
.frame img{width:100%;height:100%;object-fit:cover;object-position:center 8%;filter:brightness(1.05) saturate(1.08)}
.lbl{margin-top:60px;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:28px;padding:13px 26px}
.name{margin-top:26px;font-weight:800;font-size:70px;line-height:.98;letter-spacing:-.03em;width:520px}
.role{margin-top:16px;font-size:36px;color:var(--lime);font-weight:600}
.card{margin-top:auto;background:#fff;color:var(--ink);border-radius:32px;padding:32px 36px}
.bio li{color:#2A2C38}
.q{margin-top:20px;font-size:28px;font-weight:600;color:#E3E9FF}
.t1{position:absolute;right:430px;top:600px;width:64px;height:64px;border-radius:18px;background:var(--lime);transform:rotate(14deg)}
""", f"""
<div class="frame"><img src="ph1-top.jpg"></div><div class="t1"></div>
<div class="pad">
{brand(6, "#fff", "var(--lime)")}
<span class="pill lbl">Ведёт встречу</span>
<div class="name">Валерия Метальникова</div><div class="role">Врач-гинеколог</div>
<div class="card">{BIO}</div>
<div class="q">💡 Делает гинекологию понятнее и бережнее — без стыда и страха</div>
</div>
""")
# C — вертикальный сплит: фото слева во всю высоту, текст справа
VC = page(BIOCSS + """
body{background:#F7F6F3}
.side{position:absolute;left:0;top:0;bottom:0;width:430px;background:url(photo-1.jpg) 38% 0/auto 1450px no-repeat;filter:brightness(1.05) saturate(1.08)}
.right{position:absolute;left:480px;right:64px;top:64px;bottom:64px;display:flex;flex-direction:column}
.right .brand{font-size:18px;letter-spacing:.14em}
.lbl{margin-top:56px;align-self:flex-start;background:var(--lime);color:var(--ink);font-size:26px;padding:12px 24px}
.name{margin-top:24px;font-weight:800;font-size:60px;line-height:1;letter-spacing:-.03em}
.role{margin-top:12px;font-size:32px;color:var(--blue);font-weight:600}
.bio{margin-top:34px;gap:20px}
.bio li{font-size:28px;color:#2A2C38}
.q{margin-top:auto;background:var(--blue);color:#fff;border-radius:26px;padding:22px 26px;font-size:27px;line-height:1.3;font-weight:600}
""", f"""
<div class="side"></div>
<div class="right">
{brand(6)}
<span class="pill lbl">Ведёт встречу</span>
<div class="name">Валерия<br>Метальникова</div><div class="role">Врач-гинеколог</div>
{BIO}
<div class="q">💡 Делает гинекологию понятнее и бережнее — без стыда и страха</div>
</div>
""")
for i, html in enumerate([C1, C2, C2b, C3, C4, VA, C6], 1):
    (HERE / f"card-{i}.html").write_text(html)
print("ok")

